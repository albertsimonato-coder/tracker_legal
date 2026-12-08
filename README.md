# Legal Radar

Daily monitor of **legal job openings in London, Luxembourg and Milan**, pulled straight from
employers' own career sites (never from aggregators): law firms and the in-house legal teams of
banks, funds and corporates. Every posting is normalised, deduplicated, checked to be a legal
role, classified by level and practice area, scored against your profile, stored forever in
SQLite and rendered as two static pages:

- `docs/index.html`: every opening ever seen (open and closed).
- `docs/new.html`: only the new ones (new in the last N days, or new since the last run).

It runs for free on GitHub Actions and publishes through GitHub Pages.

## What is covered

- **Law firms** (`group: law_firm`): Clifford Chance, Linklaters, A&O Shearman, Freshfields,
  Herbert Smith Freehills Kramer, Hogan Lovells, Norton Rose Fulbright, Baker McKenzie, CMS (UK),
  Simmons & Simmons, Macfarlanes, Dentons; in Luxembourg Arendt & Medernach, Elvinger Hoss
  Prussen, Loyens & Loeff, BSP, Ogier, Stibbe; in Milan Legance, PedersoliGattai, Gatti Pavesi
  Bianchi Ludovici, ADVANT Nctm.
- **In-house legal teams** of about 95 banks, asset managers, trading houses, exchanges,
  advisers and corporate-services groups (Citco, Alter Domus, Apex, TMF, Vistra ...), inherited
  from the finance tracker this project started from.
- **Not covered** because their portals cannot be read without a browser (kept in
  `companies.yaml` as `ats: manual`, with a note): Slaughter and May, Ashurst, DLA Piper, White
  & Case, Latham & Watkins, Travers Smith, Kirkland & Ellis, Skadden, NautaDutilh, Maples,
  BonelliErede, Chiomenti, Gianni & Origoni. UK training-contract and vacation-scheme
  applications often sit on a separate portal (Apply4Law, candidats.io, cvMail) that is not
  read either. `docs/inventory.md` has the details per employer.

## Layout

```
companies.yaml            employer registry (ATS + config per employer)
profile.yaml              what counts as a legal role, the three cities, keyword lists, score weights
src/radar/                the package (adapters/, normalize, store, classify, score, render, runner)
tests/                    pytest, fixtures/ holds one recorded real response per adapter
docs/                     generated pages + inventory.md (which ATS each employer uses)
data/radar.sqlite         the database, committed by the Actions run
.github/workflows/scan.yml
```

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest                                  # offline, fixtures only
python -m radar check                   # validate companies.yaml / profile.yaml
python -m radar run --all               # scan every active source, update DB, render pages
python -m radar run --tier daily        # what the scheduler runs (priority 1; priority 2 on Mondays)
python -m radar run --all --only "Optiver,Gunvor"   # a subset, by name or slug
python -m radar run --all --dry-run     # fixtures instead of live sites
python -m radar rescore                 # re-classify and re-score the stored openings after a profile.yaml change
python -m radar render                  # re-render pages from the DB without scanning
open docs/index.html
```

If `python -m radar` says `No module named radar` on macOS with Python 3.13, the editable
install's `.pth` file got the hidden flag and Python skips it; fix with
`chflags nohidden .venv/lib/python3.13/site-packages/__editable__*.pth`.

Flags: `--db`, `--companies`, `--profile`, `--docs` override paths; `--workers N` sets how many
employers are fetched at the same time (default 8, `1` = one after another); `--no-llm` skips
the Claude pass; `--no-render` skips the pages; `-v` for debug logging.

Set `ANTHROPIC_API_KEY` (and `pip install anthropic`) to enable the optional Claude pass. It
only runs on legal rows the keyword rules left without a level or a practice area, uses the
cheapest current model, asks for strict JSON, and caches the answer by dedup key in the database
so each opening is classified once. Without the key the pass is skipped silently.

## Add a company

1. Open the employer's careers page and find the ATS. Hints: `myworkdayjobs.com` means
   Workday; `boards.greenhouse.io` / `job-boards.greenhouse.io` means Greenhouse;
   `jobs.lever.co` Lever; `smartrecruiters.com` SmartRecruiters; `jobs.ashbyhq.com` Ashby.
   Bespoke portals: try `sitemap`, otherwise `manual`.
2. Add an entry to `companies.yaml`:

   ```yaml
   - name: Example Bank
     priority: 1            # 1 = daily, 2 = Mondays
     group: law_firm        # law_firm | bank | boutique | asset_manager | commodities | exchange | prop_trading | advisory | corporate
     ats: workday
     config:                # adapter-specific, see below
       tenant: example
       wd: wd3
       site: External
     careers_url: https://careers.example.com/   # human page, used as fallback link
     active: true
   ```

   Adapter config keys:

   | ats | keys |
   |---|---|
   | greenhouse | `board` (the slug in `boards.greenhouse.io/<board>`) |
   | workday | `tenant`, `wd` (wd1..wd5, wd107, ...), `site`, optional `locale` (default `en-US`), optional `applied_facets`, `search_text` |
   | lever | `company` |
   | smartrecruiters | `company` |
   | ashby | `board` |
   | workable | `account` (the slug in `apply.workable.com/<account>/`) |
   | sitemap | `job_url_pattern` (regex); optional `sitemap_url` (or `none`), `rss_url` (a job RSS feed, read directly), `index_urls` (HTML listing pages to harvest links from), `index_url_pattern` + `index_step` (offset-paginated listing), `max_new_pages` (default 50), `title_strip`, `location_regex`, `default_location`, `ignore_department` |
   | custom | `kind` (bespoke JSON APIs kept in `adapters/custom.py`: `glencore`, `intervieweb`, `jibe` (iCIMS Jibe sites), `phenom` (Phenom People sites), `capgemini`, `bamboohr` (`subdomain`), `oracle` (Oracle HCM sites: `host`, `site`), `wordpress` (REST API: `base`, `type`, optional `location_taxonomy`, `department_taxonomy`)) |
   | manual | none; the entry is kept for the record and skipped |

   The sitemap adapter reads each job page once: it diffs the URLs it finds against the ones
   already stored and the ones it has already read and found out of scope (kept in the
   `skipped_urls` table, forgotten whenever the scope or the legal keywords in `profile.yaml`
   change), fetches only the new ones (up to `max_new_pages` per run) and parses the
   schema.org `JobPosting` JSON-LD. Pages without JSON-LD fall back to the page title and
   meta description (good enough for SuccessFactors sites such as Nomura).

   For Workday the site name is in the URL after the locale:
   `https://<tenant>.<wd>.myworkdayjobs.com/en-US/<site>/job/...`. A wrong site answers 422.
3. `python -m radar check`, then `python -m radar run --all --only "Example Bank"`.
4. Note what you found in `docs/inventory.md`.

`group: law_firm` is more than a label: at a law firm a fee-earner title carries no legal word
("Corporate Associate", "Trainee"), so for those employers such titles count as legal roles,
while business-services jobs (marketing, HR, IT) are still dropped. At every other employer the
title or the department has to say "legal" in some form.

`wishlist.md` is a plain table for employers you would like added; fill it in and ask for them
to be added. `backlog.md` is the longer queue: 500 employers that hire for legal roles in the
three cities (law firms first, then corporate-services groups, financial institutions,
corporates and regulators). The routine in `docs/routine-add-employers.md` works through it 20
at a time: it finds each careers portal, adds the entry, scans it once and records the result.

## How open / closed / new works

Every posting is reduced to a `dedup_key = sha1(company_slug | normalised_title | city)`.
The normalised title is lowercased with requisition ids, years, `(m/f/d)` and bracketed junk
removed; the city comes from an alias map (`London, GB`, `United Kingdom - London`, `Londra`
all become `London`, country `GB`). Two requisitions with the same title in the same city
collapse into one row.

Each row keeps `first_seen`, `last_seen`, `first_run_id`, `status`, `missing_runs` and `reopened`:

- **Seen again**: `last_seen` is refreshed, `missing_runs` reset to 0.
- **Absent** from a *successful* scan of its source: `missing_runs` += 1. A failed source
  (HTTP error, parse error) never counts as a miss, so an outage cannot close anything.
- **Closed**: after two consecutive misses `status` becomes `closed`. The row stays in the
  database and on the "all" page, greyed out. Nothing is ever deleted.
- **Reappeared**: a closed row seen again goes back to `open`, `reopened` += 1, and keeps its
  original `first_seen`. It is never counted as new again.
- **New** = `status = open`, `reopened = 0`, and `first_seen` within `new_window_days`
  (profile.yaml, default 7). "New since last run" = first seen by the latest completed run.

Classification is rule-based, with every keyword list in `profile.yaml`:

- **Is it a legal role?** (`legal_rules`) The title has to contain a legal word (legal, counsel,
  lawyer, solicitor, paralegal, company secretary, juriste, avvocato, affari legali ...), or the
  posting has to sit in a purely legal department. Look-alikes are removed first, so a "Legal
  Entity Controller" is not legal, and neither is a compliance officer in a "Legal & Compliance"
  department. Everything that is not legal is dropped by the scope filter.
- **Level** (`employment_type_rules`): trainee (training contract, praticante, avocat
  stagiaire), internship (vacation scheme, stage), paralegal, junior, counsel / associate,
  senior. Rule order is priority, a junior word next to a senior one is senior ("Senior Legal
  Analyst"), and a PQE range in the title overrides: NQ-1 junior, 2-5 counsel, 6+ senior.
- **Practice area** (`function_rules`): corporate / M&A, banking & finance, funds, governance
  / company secretarial, commercial, regulatory, disputes, employment, tax, IP / tech / data,
  real estate, or general. Single words are matched on the title and the department only;
  multi-word phrases also on the description snippet.

The optional Claude pass refines what the rules left undecided. The fit score (0-100) is a
weighted sum of city, level, practice area, keyword hits and recency (20/25/30/10/15 by default,
recency halving every 14 days so fresh postings rank first); the breakdown is stored and shown
on hover over the score. The weights are set for a recent graduate with no legal work
experience yet: junior, trainee and paralegal roles in corporate / M&A, funds and banking &
finance rank first, internships below them, and roles that ask for years of qualified practice
last. Change `employment_types` and `functions` in `profile.yaml` to taste, then run
`python -m radar rescore` to apply the change to the stored openings without a new scan.

## Saved applications checklist

Every row on both pages has a **Save** button (on a phone, swipe the row to the right). Saved
openings appear under the **Saved** tab as a checklist with a status (to apply, applied,
interview, offer, rejected, dropped), a deadline and free-text notes. The list lives in the
browser's localStorage, so it survives every re-render and keeps a snapshot of openings that are
later closed. It is per device: **Copy sync link** produces a URL that imports the list when
opened on another device (computer to phone and back); **Copy as Markdown** covers notes apps, **Export to Excel** writes a
real `.xlsx` workbook (no library, built in the page) to the browser's download folder, and
**Export JSON / Import** are for backups.

The openings tables have their own **Export to Excel** button: it writes the rows currently
shown (search, filters and sort applied), optionally only the first N, to a workbook in the
browser's download folder.

## Posting dates

`posted_at` is the employer's own date and comes from the source whenever it exists (API
fields, JSON-LD, SuccessFactors' `datePosted` meta, a `posted_regex` over the page text, the
Workday job-detail endpoint when the list hides it). Where a source has none at all, the row
keeps `first_seen`, the moment the scanner first saw it; that is also the rule for what counts
as **new**, so a posting that appears today is new today whatever its stated date. Undated rows
are re-checked a few per run, so a newly added employer fills in over the following days.

## Scope and the morning digest

`profile.yaml` has a `scope` block: only legal roles in London, Luxembourg or Milan are stored.
A posting in another country or another recognised city (Manchester, Rome, New York ...) is
dropped, and so is one that names a place the alias map in `normalize.py` does not know
("Austin, Texas", "St Helier"): the three target cities are always recognised, so an unknown
place is somewhere else. A posting with no location at all, a vague one ("2 Locations"), or
only the country ("United Kingdom") is kept and shown with its raw location, better safe than
sorry. When a posting
lists several locations, a target city wins ("New York; London" is London). To add a city, add
it to `scope.cities` and `cities` (and its country to `scope.countries`); to drop a level, list
it in `exclude_employment_types`. Turn the whole filter off with `enabled: false`. Rows stored
before a scope change are not deleted; the scanner simply stops seeing them, so they close
after two runs. The large Workday boards also carry a country facet in `companies.yaml`
(`applied_facets`) so the request itself is smaller.

`python -m radar digest --html d.html --text d.txt --subject d.subject` writes an email body
with the best openings new since the last run (`digest.max_items` / `digest.min_fit` in the
profile). The workflow sends it after each run through Gmail when three repository secrets
exist: `MAIL_USERNAME` (the Gmail address that sends), `MAIL_PASSWORD` (a Google "app password"
for that account, not the normal password) and `MAIL_TO` (who receives it; a secret because the
repository is public). Without the secrets the step is skipped. The digest is also posted as a
GitHub issue labelled `digest` on every run that has news (anyone watching the repository gets
it by email from GitHub), so email is optional: a wrong Gmail secret (`535 Username and Password not accepted`) is logged
but no longer fails the run. To fix it, turn on 2-Step Verification on the sending Google
account, create an app password at myaccount.google.com/apppasswords and paste the 16-character
value (spaces removed) into the `MAIL_PASSWORD` secret.

## Scheduler

`.github/workflows/scan.yml` runs at 06:17 UTC daily and on demand (`workflow_dispatch`, with
a `tier` input). It installs, runs the offline tests, runs `python -m radar run --tier daily`,
and commits `data/radar.sqlite`, `docs/index.html` and `docs/new.html` if they changed.

Setup once: push the repo, enable GitHub Pages from the `docs/` folder on the default branch,
and (optionally) add `ANTHROPIC_API_KEY` as a repository secret.

## Etiquette

Employers are fetched in parallel (8 at a time), but never more than one request per second
to the same host; the database is written from one thread only. Realistic User-Agent, 20 s
timeout, three retries with backoff on 429/5xx. A source that fails is logged in the `source_health` table and shown on
the page; the run continues. LinkedIn, Indeed and eFinancialCareers are never scraped.
