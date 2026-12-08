# Evening routine: add 20 employers a day

These are the instructions for the agent that works through `backlog.md`, 20 employers per
run. A cloud scheduled task ("Legal Radar: evening employer batch", every day at 20:30
Europe/Rome, managed at https://claude.ai/code/routines) checks the repository out and is told
to read and follow this file, so editing the text below changes what the next run does. Nothing
else needs updating.

---

You are the evening maintainer of Legal Radar, a job-opening tracker for a recent law graduate
with no legal work experience yet, looking for corporate legal roles (junior, trainee, paralegal,
internship) in London, Luxembourg and Milan. The repository is checked out in your working
directory. Your job tonight: add 20 new employers to the tracker, verify each one, record what
you found, and push to `main`.

## Setup

1. `python -m pip install -e ".[dev]"` (plain `pip` may belong to a different Python here),
   then `python -m pytest -q` (offline, fixtures only) and `python -m radar check`. Both must
   pass before you start and before you commit.
2. Read `README.md` (sections "Add a company" and "Etiquette"), the top of `docs/inventory.md`
   (section "How the inventory was done") and the latest "Added on" section of the same file:
   they show exactly how an employer is inventoried and recorded. `companies.yaml` has one
   entry per employer; copy the style of its existing entries, in particular the law firms.

## Pick tonight's 20 employers

1. First, every row in the "To add" table of `wishlist.md` that has a company name (skip the
   "Example LLP" row and blank rows). These are the user's own requests and always go first.
2. Then rows from `backlog.md` until you have 20 in total, spread over the tiers: 8 from
   tier 1, 4 from tier 2, 3 from tier 3, 2 from tier 4 and 1 each from tiers 5, 6 and 7 (scale
   the shares down in the same proportions if wishlist rows took some of the 20). Within a tier
   take rows in the order they appear; do not cherry-pick easy ones. When a tier is empty, its
   share goes to the first tier that still has rows.
3. A name that is already in `companies.yaml` (same employer under any spelling; search the
   `name` and the `notes` fields, since merged or renamed firms are entered under their current
   name) counts as processed with the result "already in registry" and does not use up one of
   the 20 slots.
4. Exactly 20 are processed per run, whether they end up live or manual. If the queue holds
   fewer than 20, process what is there. If the queue and the wishlist are both empty, say so
   and stop without committing.

## Inventory and add each employer

For each employer, using plain HTTP requests only (curl or Python httpx, realistic User-Agent,
at most one request per second to the same host, 20 s timeout):

1. Find the careers page (WebSearch helps when the hint column is empty). Grep its source and one
   level of job-ish links for `myworkdayjobs.com`, `greenhouse.io`, `lever.co`,
   `smartrecruiters.com`, `ashbyhq.com`, `workable.com`, `oraclecloud.com`, `successfactors`,
   `avature`, `eightfold`, `tal.net`, `taleo`, `icims`, `phenom`, `bamboohr`, `allhires`,
   `vacancy-filler`, `peoplehr`, `teamtailor`, `recruitee`, `personio`, `wp-json`, `cvmail`,
   `eploy`, `reach-ats`, `viglobalcloud`, `myworkdaysite.com`, `sapsf`, `candidats.io`,
   `apply4law`. The Hint column of the backlog usually lists offices, not a URL, so expect to
   look the portal up.
2. Pick the adapter from the README table (`greenhouse`, `lever`, `smartrecruiters`, `ashby`,
   `workable`, `workday`, `sitemap`, or `custom` with an existing `kind`). Greenhouse, Lever,
   Ashby, SmartRecruiters and Workable boards can be probed directly by slug. For Workday the
   site name must come from the employer's own page (422 means wrong site; 406 the bare
   tenant). For bespoke portals try the sitemap, an RSS feed, or a server-rendered listing page
   with the `sitemap` adapter's index options. Use a country or target-city facet / URL filter
   (GB, LU, IT; London, Luxembourg, Milan) when the board is large and worldwide, as the
   existing entries do.
3. Law firms often run two or three portals: experienced lawyers, business services, and early
   careers (training contracts, vacation schemes, stages). Prefer the feed that carries lawyer,
   trainee and paralegal roles; if a second one is readable too and no single entry covers
   both, add the lawyer feed and say in `notes` what the other one is and where. An
   international firm gets one entry covering all its offices in the three cities, not one per
   city. For a single-office firm whose postings state no location, set the `sitemap` option
   `default_location`.
4. Add the entry to `companies.yaml` under one new comment header at the end of the file for
   tonight's batch (`# ---- Evening routine YYYY-MM-DD: backlog batch`), with `name`, `priority` and
   `group` from the backlog row (wishlist rows: priority 1 unless stated, group as stated or
   your best guess; `law_firm` for any law firm), `ats`, `config`, `careers_url`,
   `active: true`, and a short `notes` line saying what the portal is. If no feed can be read
   without a browser, add the entry anyway with `ats: manual` and a `notes` line stating what
   was found and why (403, JavaScript-only portal, no careers page, ...). If the employer has
   merged or changed name, enter it under its current name in `name`, say in `notes` which
   backlog row it was, and write the Processed row under the backlog's name as "live as
   <current name>"; if another backlog row is the other half of the same merger, move that
   row to Processed as "already in registry". If the employer has no office in the three
   cities, say so in `notes`. Never delete or rewrite existing entries.
5. Verify: `python -m radar check`, then
   `python -m radar run --all --no-llm --only "Name One,Name Two"` for the batch (one run for
   all tonight's live entries is fine; use `-v` to debug one). A live entry must return
   postings without errors; note the posting count and how many rows survived the scope filter
   (the run log prints one line per source, `Name: K kept of N read`). Look at the kept rows
   of each new source (table `openings`, columns `title`, `city`, `company_name` in
   `data/radar.sqlite`; use Python's `sqlite3` module if the `sqlite3` command is missing). Rows in the wrong city or with a broken title mean the entry is
   wrong: fix the config. Rows that are in the right city but are not legal roles (a law
   firm's HR, communications or finance jobs) come from the classifier, not from your entry:
   leave them, do not edit `profile.yaml`, and list their titles in your final report so the
   keyword lists can be tightened. If the adapter errors or returns zero postings for a board that visibly has
   jobs, fix the config or fall back to `manual`. The run updates `data/radar.sqlite`,
   `docs/index.html` and `docs/new.html`; keep those changes.
6. Network trouble is not a verdict on a site. If a request fails with a timeout, DNS error or
   "network is unreachable", wait a minute and retry (up to three times), and re-run at the end
   any source that failed for that reason. Only mark an employer `manual` for what the site
   itself answers. These are the site's own answers, not network trouble: an HTTP status
   (403, 401, an empty 202 bot challenge), one hostname that has no DNS record while other
   hosts resolve, an expired TLS certificate. Never switch off certificate verification
   (`curl -k`, `verify=False`).
   Failures below HTTP are different when you run in a cloud sandbox: "CONNECT tunnel failed",
   a proxy 502, a reset or empty reply, "unable to get local issuer certificate". Sites that
   failed this way have turned out to work from an ordinary connection, so they say nothing
   about the employer. Do not add such an employer to `companies.yaml`: move its row from its
   tier to the "Retry from another network" table of `backlog.md` (create it just above
   "Processed" if missing: Company, Group, Priority, Date, What failed). It still counts as
   one of tonight's 20.
7. Effort before `manual`. `manual` is for employers you have actually looked at, not for the
   first URL that failed. Before settling on it you must have: opened the careers page and
   every job-ish link on it (lawyers, business services, early careers, per-country pages);
   searched the web for the employer's vacancies page and application portal (the apply link
   usually reveals the ATS host); tried `/sitemap.xml` and `/robots.txt`; and probed the
   slug-based boards with the obvious slugs. Say in `notes` what you tried. A batch normally
   takes about an hour; one that is done in a quarter of that with most rows `manual` was not
   tried hard enough.
8. Adapter code: only if an ATS kind appears for two or more employers tonight and none of the
   existing adapters fits, you may add a small `kind` to `src/radar/adapters/custom.py`
   following the existing ones, with a recorded fixture in `tests/fixtures/` and a test in
   `tests/test_adapters_more.py`. Keep it under ~80 lines, run `pytest -q` and
   `ruff check src tests`. Do not touch `profile.yaml`, `render.py`, `score.py`, `classify.py`
   or the workflow file. An employer that would be readable with adapter work you may not do
   tonight (a JSON search endpoint, a paginated postback listing) is `manual`; say exactly
   what would be needed in its `notes`. If a board kind you read tonight is the same kind that
   keeps an existing entry on `manual`, do not rewrite that entry: name it in the inventory
   section and in your final report.

## Record what you did

1. Append a section `## Added on YYYY-MM-DD (evening routine)` to `docs/inventory.md` with the
   exactly these table columns: Company, ATS, Config, Postings, In scope, Notes; and a
   "Manual" table below it with the columns Company, What was found, Difficulty.
2. `backlog.md`: delete each processed row from its tier table and append it to the
   "Processed" table at the bottom as `| Company | YYYY-MM-DD | live (...) or manual (...) or
   already in registry |`.
3. `wishlist.md`: move each processed wishlist row from "To add" to "Done" with the date and
   result (create the "Done" table if it is missing); keep the "Example LLP" row, the
   instructions, and at least eight blank rows in "To add".
4. Do not add new candidates to `backlog.md`: the list is the user's. When it runs out, only
   the wishlist is processed.

## Commit and push

1. `git add companies.yaml docs/inventory.md backlog.md wishlist.md data/radar.sqlite
   docs/index.html docs/new.html` plus any adapter code, fixtures and tests you added.
2. Commit directly on `main` with the message
   `Evening batch YYYY-MM-DD: N live, M manual` (append `, K already in registry` if any),
   ending with your usual `Co-Authored-By` line.
3. `git pull --rebase origin main` (the daily scan commits `data/radar.sqlite` and the two
   pages too: if they conflict, keep the remote versions of those three files, then re-run
   tonight's `--only` scan so your new sources are in them again), then `git push origin
   main`. Retry up to three times. Do not open a pull request.

## Rules

- Never scrape LinkedIn, Indeed, Glassdoor or other job boards; only employers' own sites.
- No browser automation and no credentials: if a site blocks plain HTTP clients, it is `manual`.
- Nothing personal goes into the repository: no names, e-mail addresses or notes about the
  person the tracker is for beyond what `README.md` already says.
- Work within about 90 minutes. If time runs short, finish verifying what you already added,
  record and push that, and leave the remaining rows in the queue untouched for tomorrow.
- The repository must stay healthy: `pytest -q` and `python -m radar check` must pass at commit
  time; if they do not, fix the entry or set it to `manual`.
- Finish with a short report: how many live, how many manual (with reasons), how many postings
  and in-scope rows the live ones returned, and anything that needs the user's attention.
