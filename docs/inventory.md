# Source inventory

Which applicant tracking system each employer uses, and how it was verified. The banks, funds,
trading houses and advisers below were inventoried for the finance tracker this project started
from (their legal teams are what matters here); the posting counts are whole-board totals on
the day of the inventory, not legal roles. Law firms and other legal employers are in the
sections dated 2026-12-08 at the end.

Live inventory taken on 2026-10-23 with plain HTTP requests (no browser). "Live" means the
adapter was verified end to end against the real endpoint; the posting count is what the
endpoint reported that day.

## Live sources (55)

| Company | ATS | Config | Postings | Notes |
|---|---|---|---|---|
| Bank of America | workday | `ghr` / wd1 / `Lateral-EMEA` | 74 | US lateral site is `Lateral-US` (~2000). Campus roles are on campus.bankofamerica.com, not Workday. |
| Barclays | workday | `barclays` / wd3 / `External_Career_Site_Barclays` | 717 | |
| BP Trading | workday | `bpinternational` / wd3 / `bpCareers` | 292 | Whole-of-BP board. |
| Citi | workday | `citi` / wd5 / `2` | 2000 (capped) | Workday stops counting at 2000; add `applied_facets` by country if this becomes a problem. |
| Deutsche Bank | workday | `db` / wd3 / `DBWebsite` | 1145 | |
| Euronext | workday | `hrhub` / wd3 / `Euronext_Career_Page` | 150 | Shared tenant. |
| Flow Traders | greenhouse | board `flowtraders` | 47 | Fixture source for the tests. |
| Gunvor | workday | `gunvor` / wd3 / `Gunvor_Careers` | 35 | Rebranding to Centalion. Fixture source for the tests. |
| IMC | greenhouse | board `imc` | 168 | |
| Jane Street | greenhouse | board `janestreet` | 220 | |
| Julius Baer | workday | `juliusbaer` / wd3 / `External` | 179 | |
| Lombard Odier | workday | `lombardodier` / wd3 / `Lombard_Odier_Careers` | 65 | |
| LSEG | workday | `lseg` / wd3 / `Careers` | 670 | |
| Man Group | greenhouse | board `mangroup` | 61 | |
| Moelis | workday | `moelis` / wd1 / `Experienced-Hires` | 36 | Campus hiring is on moelis-careers.tal.net. |
| Optiver | greenhouse | board `optiverus` | 169 | The `optiver` board exists but is empty. |
| PJT Partners | workday | `pjtpartners` / wd1 / `Careers` | 55 | |
| Point72 | greenhouse | board `point72` | 212 | |
| Shell Trading | workday | `shell` / wd3 / `ShellCareers` | 139 | |
| TP ICAP | workday | `tp` / wd107 / `TP-ICAP` | 110 | |
| Trafigura | workday | `trafigura` / wd3 / `TrafiguraCareerSite` | 71 | |
| Vitol | smartrecruiters | company `Vitol` | 35 | |
| Mediobanca | custom (`intervieweb`) | feed discovered from mediobanca.com/it/lavora-con-noi/posizioni-aperte.html | 23 | In-recruiting (Intervieweb) JSON feed; Milan, Madrid, Paris, London roles. |
| Intesa Sanpaolo | sitemap (RSS) | jobs.intesasanpaolo.com/sitemap.xml (an RSS feed) | 322 | SuccessFactors; title, link and location straight from the feed, no page fetches. |
| UniCredit | sitemap (paginated index) | careers.unicredit.eu/en_GB/jobsuche/SearchJobs/?jobOffset=N | ~560 | BeeSite portal; 15 per page, JSON-LD on job pages, backfilled 150 per run. |
| Banca Sella | workday | `sellagroup` / wd3 / `ID01` | 38 | Found via join.sellagroup.eu. |
| Macquarie Group | sitemap (listing only) | recruitment.macquarie.com/en_US/careers/SearchJobs | ~580 | Avature; title, office, date, category read from the listing pages (`fetch_pages: false`), job pages never opened. |
| Pemberton Asset Management | ashby | board `pemberton` | 3 | |
| Fasanara Capital | workable | account `fasanara` | 8 | |
| MUFG | workday | `mufgub` / wd3 / `MUFG-Careers` + `Country` facet | 68 | Global board ~680. |
| TD Securities | workday | `td` / wd3 / `TD_Bank_Careers` + `jobFamilyGroup` (TD Securities) + country facet | 10 | Whole-of-TD board ~1800. |
| Standard Chartered | sitemap | jobs.standardchartered.com/sitemap.xml, city-prefixed URLs only | ~40 of 1200 | SuccessFactors; JSON-LD on job pages. |
| Wells Fargo | sitemap (job XML feed) | wellsfargojobs.com/en/jobs/xml/ | ~1600 (11 in scope) | One 15 MB request per run. |
| Onyx Capital Group | workable | account `onyx-capital-group` | 7 | Graduate Trader / Graduate Quant Analyst roles. |
| Trading 212 | ashby | board `trading212` | 53 | Mostly Sofia; London roles classified by rules. |
| Glencore | custom (`glencore`) | JSON API behind glencore.com/en/careers/jobs | 353 | Workday feed re-published by Glencore's own site. |
| Nomura | sitemap | careers.nomura.com/sitemap.xml, 507 job pages | 507 | SuccessFactors; no JSON-LD, title/location from page metadata. Campus on nomuracampus.tal.net stays manual. |
| Société Générale | sitemap | careers.societegenerale.com/sitemap.xml | ~660 | JSON-LD on every job page, includes 2027 programmes. |
| Marex | sitemap (index page) | marex.com/careers/career-opportunities | 85 | Server-rendered listing; title/location from meta description. |
| Cargill | sitemap | careers.cargill.com/sitemap.xml | ~1300 | JSON-LD; worldwide, backfilled 150 pages per run. |
| Eurex / Deutsche Börse | sitemap | careers.deutsche-boerse.com/sitemap.xml | 181 | JSON-LD; covers Clearstream. |
| Jump Trading | greenhouse | board `jumptrading` | 95 | Added 2026-10-23. |
| Qube Research & Technologies | greenhouse | board `quberesearchandtechnologies` | 194 | Added 2026-10-23. London/Paris heavy, 2027 graduate roles. |
| Squarepoint Capital | greenhouse | board `squarepointcapital` | 92 | Added 2026-10-23. |
| DRW | greenhouse | board `drweng` | 163 | Added 2026-10-23. |
| Tower Research Capital | greenhouse | board `towerresearchcapital` | 101 | Added 2026-10-23. |
| Virtu Financial | greenhouse | board `virtu` | 48 | Added 2026-10-23. |
| Akuna Capital | greenhouse | board `akunacapital` | 39 | Added 2026-10-23. |
| Mako | greenhouse | board `mako` | 4 | Added 2026-10-23. |
| GSA Capital | greenhouse | board `gsacapital` | 13 | Added 2026-10-23. |
| Schonfeld | greenhouse | board `schonfeld` | 68 | Added 2026-10-23. |
| AQR | greenhouse | board `aqr` | 57 | Added 2026-10-23. |
| TransMarket Group | greenhouse | board `transmarketgroup` | 18 | Added 2026-10-23. |
| Keyrock | ashby | board `keyrock` | 8 | Added 2026-10-23. |
| Quadrature Capital | greenhouse | board `quadraturecapital` | 3 | Added 2026-10-23. |

## Identified, adapter not built yet (set `active: false`)

| Company | ATS | Plan |
|---|---|---|
| EY | SAP SuccessFactors (careers.ey.com) | 9,000+ job pages worldwide without JSON-LD; needs a title/URL filter before it is worth crawling. |
| Pictet | Old-style SuccessFactors portal (career012.successfactors.eu, company `banquepict`), JavaScript only | Needs browser |
| ExxonMobil | SAP SuccessFactors (jobs.exxonmobil.com) | Sitemap empty. |

## Manual (blocked, bespoke, or portal not identified)

| Company | What was found | Difficulty |
|---|---|---|
| UBS | jobs.ubs.com and ubs.com/careers return 403 to non-browser clients | Needs browser |
| Jefferies | Both experienced and campus hiring run on jefferies.tal.net (the Workday tenant is not used publicly) | Medium: tal.net board scrape |
| HSBC | mycareer.hsbc.com (Avature); per-locale sitemaps exist but list no job pages | Hard |
| Goldman Sachs | higher.gs.com, bespoke JS portal | Hard |
| JPMorgan | Oracle Recruiting Cloud (jpmc.fa.oraclecloud.com) | Medium: Oracle has a JSON API, could be a later adapter |
| Morgan Stanley | Eightfold | Medium: Eightfold has a JSON API |
| Millennium | Eightfold (mlp.eightfold.ai) | Medium |
| BNP Paribas, BGL BNP Paribas | group.bnpparibas returns 403; BGL careers URLs 404 | Needs browser |
| Natixis CIB | recrutement.natixis.com is a JavaScript app with no feed or sitemap | Needs browser |
| Crédit Agricole CIB | Talentsoft/Cegid (jobs.ca-cib.com) | Medium: try sitemap |
| Banca Monte dei Paschi di Siena | Taleo career section (lavoraconnoi.mps.it); the list is loaded by Taleo's internal joblist.ajax POST, ~20 openings | Medium: replicate the AJAX call |
| EIB, EIF | PeopleSoft eRecruitment | Hard |
| Banque de Luxembourg | Portal not identified | Unknown |
| Peel Hunt, Citadel, Citadel Securities, StoneX | 403 to non-browser clients (Citadel's job pages are also blocked; their sitemap only lists articles) | Needs browser |
| Bregal Milestone | No careers page on the site | n/a |
| ADM, Centerview, Rothschild & Co | JS-rendered careers pages, ATS not visible in the source; sitemaps hold no job pages | Unknown |
| Dare, Vela Trading, Mercuria | Connection/TLS errors from this client | Retry from GitHub runner |
| Louis Dreyfus | `ldc.wd3.myworkdayjobs.com` answers 401 on guessed sites | Medium |
| Evercore | `evercore.wd1.myworkdayjobs.com` answers 401; campus on tal.net | Medium |
| Houlihan Lokey | `hl.wd1` / `External` answers but lists one role; main site unknown | Medium |
| Lazard | Oracle Recruiting Cloud (professionals) + lazard-careers.tal.net (campus) | Medium |
| Perella Weinberg | tal.net job board | Medium |
| ICE | iCIMS/Jibe front end (careers.ice.com); sitemap.xml answers AccessDenied | Medium |
| TotalEnergies Trading | Avature | Hard |

## How the inventory was done

1. Guessed Greenhouse boards straight against `boards-api.greenhouse.io`.
2. Fetched each careers page (and one level of job-ish links) and grepped the source for
   `myworkdayjobs.com`, `greenhouse.io`, `lever.co`, `smartrecruiters.com`, `ashbyhq.com`,
   `oraclecloud.com`, `successfactors`, `avature`, `eightfold`, `tal.net`, `taleo`, `workable`.
3. For every Workday hit, called the CXS `jobs` endpoint to confirm it answers 200 with a
   `jobPostings` array. Workday returns 422 for a wrong site name and 406 for the bare tenant
   root, so a site name must come from the employer's own page.

## Added on 2026-10-23 (second phase)

- Adapters: Lever, SmartRecruiters, Ashby, Workable, sitemap + JSON-LD (with HTML index pages
  and a metadata fallback), and a `custom` adapter for Glencore's JSON API.
- Lever: none of the seed or extra finance employers probed use Lever; the test fixture is a
  generic public board (Palantir) so the adapter stays covered.
- The extra employers were found by probing public Greenhouse/Ashby boards for market makers,
  prop shops and quant funds with London or European desks. Remove any you do not want from
  `companies.yaml`.

## Added on 2026-10-23 (Italian banks)

Mediobanca, Intesa Sanpaolo, UniCredit and Banca Sella are live (see table). Monte dei Paschi
stays manual (Taleo). New adapter features for them: RSS feeds (`rss_url`), offset-paginated
listing pages (`index_url_pattern`), and the `intervieweb` custom kind.

## Added on 2026-10-25 (wishlist batch)

Live check with plain HTTP requests; "in scope" = rows kept after the profile scope filter on
the day of adding (GB/IT/LU/CH/FR/IE, no experienced, no summer internships).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| PIMCO | workday | `pimco` / wd1 / `pimco-careers` | 182 | 7 | |
| Blackstone | workday | `blackstone` / wd1 / `Blackstone_Careers` | 147 | 5 | Experienced hires. |
| Blackstone Campus | workday | `blackstone` / wd1 / `Blackstone_Campus_Careers` | 26 | 2 | Internships / analyst programmes. |
| BlackRock | workday | `blackrock` / wd1 / `BlackRock_Professional` | 291 | 10 | Campus hiring is on careers.blackrock.com (Radancy), not on this board. |
| Apollo | workday | `athene` / wd5 / `apollo_careers` | 54 | 9 | Shared Athene tenant. |
| The Carlyle Group | workday | `carlyle` / wd1 / `Carlyle` | 72 | 5 | |
| Ardian | workday | `ardian` / wd103 / `ardiancareers` | 67 | 5 | Many stages (summer-type internships) dropped by scope. |
| Castleton Commodities International | workday | `osv-cci` / wd1 / `ccicareers`, `cxs_tenant: osv_cci` | 12 | 3 | The API path uses an underscore while the host uses a hyphen. |
| ICE | custom `jibe` | host careers.ice.com | 341 | 9 | iCIMS Jibe: `/api/jobs` only answers after the `/jobs` page set the session cookie. |
| Susquehanna (SIG) | custom `jibe` | host careers.sig.com | 286 | 54 | Dublin office. |
| RBC | custom `phenom` | jobs.rbc.com, en_ca/ca, country filter | 26 | 8 | Phenom `/widgets` refineSearch API, countries filtered server-side. |
| Brevan Howard | custom `phenom` | careers.brevanhoward.com, en_gb/gb | 27 | 1 | |
| Mizuho EMEA | sitemap | careers.mizuhoemea.com/sitemap.xml | 32 | 6 | SuccessFactors. Mizuho Americas is Workday `mizuho` / wd1 / `MizuhoAmericas` (119), out of geography. |
| ExxonMobil | sitemap (rss_url) | jobs.exxonmobil.com/sitemap.xml | 508 | 27 | The file is a Google-Jobs RSS feed (6 MB); priority 2. |
| Capgemini | custom `capgemini` | wp-json/llm/v1/jobs, 8 country codes | ~600 | 0 | Almost everything is IT and dropped by scope; priority 2. |
| Chevron | manual | careers.chevron.com (Eightfold) | | | Eightfold JSON API answers 404 for this tenant. |
| Capula | manual | careers.capula.com (Hireserve) | | | AWS WAF browser challenge. |

## Added on 2026-10-26 (wishlist batch: banks, boutiques, valuation firms, fund administrators)

Inventory with plain HTTP requests (no browser available that day). "Postings" is what the
source returned; "In scope" is what survived the country / function / employment-type filter.
Three new custom kinds were added for this batch: `bamboohr`, `oracle` (Oracle HCM Cloud
recruiting sites) and `wordpress` (jobs published as a WordPress post type over the REST API).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Lloyds Banking Group | workday | `lbg` / wd3 / `LBG_Careers` | 70 | 18 | Experienced hires only; campus programmes are elsewhere. |
| Santander CIB | workday | `santander` / wd3 / `SantanderCareers` | 1078 | 487 | Group-wide board (retail, all countries); 6 London rows. |
| BBVA | workday | `bbva` / wd3 / `BBVA` | 618 | 396 | Mostly Mexico and Spain; unknown-country rows are kept by the scope rule. |
| ING | sitemap | careers.ing.com/sitemap.xml, target-city `/en/job/<city>/` URLs | ~700 (9 in target cities) | 9 | Radancy; JSON-LD with datePosted. |
| Nordea | sitemap | careers.nordea.com/sitemap.xml, target cities + the four Nordic head offices | 159 (38 opened) | 0 | SuccessFactors; no London role today. The head-office cities keep the pattern matching something, otherwise the adapter reports an error. |
| Koch Minerals & Trading | sitemap (listing only) | koch.avature.net SearchJobs/Minerals, `fetch_pages: false` | 8 | 0 | Wishlist name "Koch Supply & Trading". London roles today are trade support, middle office and IT, all dropped by the function filter. |
| LionTree | greenhouse | board `liontree` | 3 | 0 | US roles only today. |
| Guggenheim Securities | workday | `guggenheim` / wd1 / `Guggenheim_Partners` | 5 | 1 | US board; Guggenheim Investments is `guggenheiminvestment` / wd5 / `External` (24). |
| Panmure Liberum | custom `bamboohr` | subdomain `panmure` | 3 | 2 | Incl. the entry-level expression of interest. No posting date. |
| Kroll | sitemap | careers.kroll.com/en/sitemap.xml, target-city `/en/job/<city>/` URLs | 350 (34 in target cities) | 8 | Valuation / portfolio-valuation analyst roles in London, Milan, Paris, Luxembourg. JSON-LD without datePosted (backfilled over the next runs). |
| BDO | sitemap | careers.bdo.co.uk/sitemap.xml, London URLs only | 199 (91 London) | 4 so far | Radancy; 60 pages per run, the rest follows tomorrow. |
| Forvis Mazars | workday | `forvismazarsuk` / wd107 / `FM_1`, locale en-GB | 188 | 43 | UK board; treasury advisory, valuations, deals. |
| S&P Global | workday | `spgi` / wd5 / `SPGI_Careers` | 321 | 33 | Wishlist name "S&P Global Portfolio Valuations"; whole group. |
| Lincoln International | greenhouse | board `lincolninternational` | 5 | 5 | M&A analyst/associate roles; apply links go to lincolninternational.com/greenhouse/. |
| Aztec Group | workday | `aztecgroup` / wd103 / `External` | 28 | 10 | |
| Langham Hall | sitemap (listing only) | langhamhall.com/apply/current-vacancies, `fetch_pages: false` | 7 | 0 | Hong Kong, Singapore, New York today. No posting date. |
| Alter Domus | sitemap | careers.alterdomus.com/sitemap.xml, target-city URLs | 221 (37 in target cities) | 7 | Radancy; JSON-LD. |
| IQ-EQ | custom `wordpress` | iqeq.com/careers/wp-json/wp/v2, type `vacancy`, taxonomies `vacancy_location` / `department` | 110 | 4 | Location is country-level (United Kingdom, Luxembourg...), so the city stays empty. |
| Apex Group | workday | `theapexgroup` / wd3 / `apexgroupcareers` | 1085 | 11 | |
| Citco | custom `oracle` | host fa-euxc-saasfaprod1.fa.ocs.oraclecloud.com, site `CX_1` | 536 | 20 | Dublin and London fund-services roles; some requisitions have no location. |
| Ocorian | sitemap | ocorian.com/sitemap.xml, `/job/` URLs | 53 | 2 | Drupal; JSON-LD. |
| JTC | custom `wordpress` | jtcgroup.com/wp-json/wp/v2, type `job`, taxonomies `location` / `job_department` | 56 | 9 | Office names like "Jersey - St Helier" are not target cities; applications go to a Cornerstone portal. |

Manual (no feed reachable without a browser):

| Company | What was found | Difficulty |
|---|---|---|
| ENEL | Avature portal; the SearchJobs page is an empty client-rendered shell, no sitemap, no feed. | Needs a browser or the Avature XHR endpoint. |
| NatWest Markets | jobs.natwestgroup.com answers 403 to every non-browser request. | Bot protection. |
| Rabobank | rabobank.jobs answered 403 "Tijdelijk niet beschikbaar" all day. | Retry the inventory. |
| Alvarez & Marsal | alvarezandmarsal.com answers 403; no Workday/iCIMS tenant found by guessing. | Needs a browser to see the job-search XHR. |
| Grant Thornton (UK) | Job pages carry JSON-LD but are not in the sitemap; the job search is a JavaScript app with no visible API. | Needs a browser. |
| RSM UK | AEM site, job search rendered client-side. | Needs a browser. |
| Crowe UK | crowe.com answers 403. | Bot protection. |
| Valuation Research Corporation | ADP Workforce Now portal. | JavaScript only; tiny London office. |
| Robey Warshaw, Zaoui & Co, Ondra Partners | No careers page or job feed (Robey Warshaw and Ondra sites did not answer). | Headhunter-driven hiring. |

## Added on 2026-12-08: law firms and legal employers

Inventoried with plain HTTP requests on 2026-12-08. "Postings" is everything the source listed
that day (all offices, all job families); "Kept" is what passed the legal / three-city filter
on the verification run, before later tuning of the filter.

### London-centred international firms

| Firm | ATS | Config | Postings | Kept | Notes |
|---|---|---|---|---|---|
| Clifford Chance | sitemap | jobs.cliffordchance.com/vacanciessitemap.xml, `/job/` URLs | 182 | 25 | Attrax site, JSON-LD on job pages. UK trainee / vacation-scheme applications are on a separate portal, not covered. |
| Linklaters | workday | `linklaters` / wd3 / `Linklaters` | 196 | 23 | One site for lawyers and business teams. UK training contracts are on apply.candidats.io, not covered. |
| A&O Shearman | sitemap | careers.aoshearman.com/sitemap.xml, `/en/job/` URLs | 243 | 38 | Radancy TalentBrew, JSON-LD; early careers included. |
| Freshfields | workday | `freshfields` / wd3 / `FBD_101` | 181 | 28 | UK trainee programme is on freshfields.app.candidats.io, not covered. |
| Herbert Smith Freehills Kramer | custom `phenom` | host careers.hsfkramer.com, `en_global` / `global` | 110 | 7 | Includes the Graduates category. |
| Hogan Lovells | workday | `hoganlovells` / wd3 / `Search` | 234 | 37 | Now Hogan Lovells Cadwalader (hlc.com). UK graduate recruitment is on a separate site. |
| Norton Rose Fulbright | workday | `nrf` / wd3 / `External` | 110 | 7 | |
| Baker McKenzie | sitemap (listing only) | Avature, careers.bakermckenzie.com, 6 per page, `fetch_pages: false` | 192 | 20 | Title, city and function from the listing. |
| CMS (UK) | workday | `cmno` / wd3 / `CMS_Career_Site` | 56 | 13 | UK LLP only; CMS Italy and Luxembourg recruit separately. |
| Simmons & Simmons | workday | `simmonssimmons` / wd3 / `SimmonsSimmonsExternal` | 75 | 37 | Many rows are Simmons Adaptive interim lawyers. |
| Macfarlanes | sitemap | macfarlanes.com/sitemap.xml, `/join-us/vacancies/` pages | 13 | 6 | No location on the page: `default_location: London`. Trainee recruitment is separate. |
| Dentons | sitemap | careers.dentons.com/sitemap.xml, `/job/` URLs | 113 | 11 | SuccessFactors. A Workable board (`dentons-europe`) lists the same Italian roles; left out to avoid duplicates. |

Manual (no feed reachable with plain HTTP):

| Firm | What was found |
|---|---|
| Slaughter and May | engage\|ats (Havas People) portal; job links are button data attributes, paging is JavaScript, no sitemap. |
| Ashurst | Now Ashurst Perkins Coie. Non-US vacancies are on cvMail; the linked Workday site lists US offices only. |
| DLA Piper | Bespoke site over SuccessFactors; pages after the first load through a JSON POST, no sitemap, no JSON-LD. |
| White & Case | whitecase.com answers 403 to non-browser clients; portal not identified. |
| Latham & Watkins | iCIMS classic portals, one per region (not Jibe). |
| Travers Smith | cvMail. |
| Kirkland & Ellis | UK vacancies on cvMail; graduates on ukgraduate.kirkland.com. |
| Skadden | JavaScript list linking straight to Flo Recruit / AllHires forms. |

### Luxembourg and Milan firms, corporate services

| Employer | ATS | Config | Postings | Kept | Notes |
|---|---|---|---|---|---|
| Arendt & Medernach | sitemap | Workday siteMap.xml (`arendt` / wd3 / `Jobopportunities`) + JSON-LD | 64 | 26 | Law firm plus Arendt Investor Services. |
| Elvinger Hoss Prussen | sitemap (listing only) | elvingerhoss.lu/join-us/opportunities | 9 | 5 | Title, category and office from the listing. No posting date. |
| Loyens & Loeff | custom `wordpress` | loyensloeffcareers.com, type `vacancy-lux` | 9 | 9 | Luxembourg post type only. |
| Bonn Steichen & Partners (BSP) | sitemap (listing only) | bsp.lu/lu/careers | 4 | 3 | Single office. No posting date. |
| Ogier | sitemap | careers.ogier.com/sitemap.xml (Pinpoint, JSON-LD) | 38 | 2 | Mostly Cayman / Jersey / Guernsey / BVI / Hong Kong. Luxembourg rows have the country but no city. |
| Stibbe | sitemap (listing only) | stibbe.com/careers/luxembourg/vacancies | 1 | 0 | Luxembourg vacancies only. |
| Legance | sitemap (listing only) | legance.com/join-our-team (3 pages) | 9 | 7 | Office from the card. No posting date. |
| PedersoliGattai | sitemap (listing only) | pglex.it/lavora-con-noi | 7 | 7 | The office is only on the detail page: unknown location on every row. |
| Gatti Pavesi Bianchi Ludovici | sitemap (`rss_url`) | gpblex.it/en/job/feed/ | 2 | 2 | No office in the feed: unknown location. |
| ADVANT Nctm | sitemap (listing only) | advant-nctm.com/lavora-con-noi/posizioni-aperte | 7 | 6 | Unknown location on every row; no posting date. |
| Vistra | sitemap (`rss_url`) | careers.vistra.com RSS with a Luxembourg / London / Milan keyword filter | 9 | 0 | Feed capped at about 20 items. |
| TMF Group | sitemap | Avature keyword pages for the three cities + job pages, `location_regex` | 12 | 2 | |

Manual:

| Firm | What was found |
|---|---|
| NautaDutilh | Job list comes from an XHR endpoint that needs an `X-Requested-With` header; the sitemap is a stale copy. |
| Maples Group | Symphony Talent portal behind a Cloudflare challenge (403). |
| BonelliErede | Legacy portal with standing application channels only, no per-job pages. |
| Chiomenti | SuccessFactors legacy portal; its XML feed has no links or locations. |
| Gianni & Origoni | No job list; the recruiting page only gives e-mail addresses. |

Already in the registry from the finance tracker and relevant here: Alter Domus, IQ-EQ, Apex
Group, Aztec Group, Citco, Ocorian, JTC, European Investment Bank (manual).

## Added on 2026-12-08 (evening routine)

First run of the evening routine (`docs/routine-add-employers.md`): 20 rows from `backlog.md`
(8 / 4 / 3 / 2 / 1 / 1 / 1 over tiers 1 to 7; `wishlist.md` was empty). Inventoried with plain
HTTP requests. "Postings" is everything the source listed that day (all offices, all job
families); "In scope" is what passed the legal / three-city filter on the verification run.
13 live, 7 manual; the live sources listed 564 postings, 71 in scope.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Addleshaw Goddard | sitemap | joinus.addleshawgoddard.com/sitemap.xml, `/jobs/` pages | 60 | 13 | JSON-LD on job pages. Training contracts / placement schemes are on earlycareers.addleshawgoddard.com (no job feed), though the two scheme postings on the main site were read. |
| Eversheds Sutherland | sitemap | esi-vacancies.eversheds-sutherland.com/sitemap.xml, `/job/` URLs | 52 | 9 | SuccessFactors site of Eversheds Sutherland (International); London and Luxembourg rows. |
| Pinsent Masons | custom `oracle` | host ehpy.fa.em5.oraclecloud.com, site `CX_1001` | 49 | 7 | Oracle HCM Cloud; lawyers, Vario and business operations. |
| Bird & Bird | sitemap (listing only) | cvMail board fsr.cvmailuk.com/twobirds, `fetch_pages: false` | 19 | 10 | Title, practice group and office from the job-board table (London, Milan, Rome, Dublin, Hong Kong). No posting date; links carry a per-request token. |
| Winston Taylor (backlog row "Taylor Wessing") | sitemap | careers.winstontaylor-emea.com/sitemap.xml, `/job/` URLs | 13 | 5 | Taylor Wessing's UK offices are now Winston Taylor (with Winston & Strawn); SuccessFactors. Also covers the backlog row "Winston & Strawn". |
| Stephenson Harwood | sitemap (paginated index) | iCIMS hub stephenson-careers-shlegal.icims.com/jobs/search?pr=N&in_iframe=1 | 31 | 5 | iCIMS classic: server-rendered with `in_iframe=1`, JSON-LD on job pages. |
| AKD | sitemap (listing only) | Recruitee: careers.akd.eu/sitemap.xml for the URLs + /api/offers/ JSON read by regex | 21 | 2 | Two Luxembourg roles, the rest Netherlands / Brussels. No posting date. |
| Van Campen Liem | sitemap (listing only) | vancampenliem.com/vacancies/ | 7 | 1 | Office from the post category (Amsterdam / Luxembourg). No posting date. |
| Molitor Avocats à la Cour | sitemap (index page) | molitorlegal.lu/careers/ + job pages, `default_location: Luxembourg` | 3 | 3 | No JSON-LD, no posting date. |
| Pirola Pennuto Zei & Associati | sitemap (listing only) | careers.gruppopirola.com/job-offers/ | 31 | 9 | Office is the last part of the title. Four of the nine kept rows are tax trainee / associate roles. No posting date. |
| CSC (backlog row "CSC (formerly Intertrust)") | custom `oracle` | host hczw.fa.us2.oraclecloud.com, site `CX_1001` | 194 | 3 | Worldwide board; three Luxembourg legal / corporate-secretarial roles. |
| Waystone | custom `bamboohr` | subdomain `waystone` | 72 | 4 | Luxembourg (Senningerberg) legal and corporate-secretarial roles. No posting date. |
| Financial Conduct Authority | workday | `fca` / wd3 / `FCA_Careers` | 12 | 0 | No legal role open on the day (supervision, policy, data roles). |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Osborne Clarke | Eploy portal (careers.osborneclarke.com, ~30 roles in live-jobs.xml, JSON-LD on job pages). The JSON-LD location is the London head office on every job, Bristol and Reading roles included; the true office is in the page title and in the listing, which pages through ASP.NET postbacks (first 12 only). | Easy: an option to take the location from the page title. |
| Charles Russell Speechlys | Vacancies are pages of the firm's own site (/en/careers/current-roles/), which answers 403 (Cloudflare) to plain HTTP clients; applications go to Reach ATS. | Hard (needs a browser). |
| Kleyr Grasso | Openings are expandable blocks with an inline form on kleyrgrasso.com/careers/ (7 blocks): no per-job URL, no feed. | Medium: needs a listing reader that works without job links. |
| Grimaldi Alliance | grimaldialliance.com presents a TLS certificate that expired on 2026-05-15; grimaldilex.com timed out on every attempt. ATS not identified. | Unknown; retry when the certificate is renewed. |
| Carnelutti Law Firm | No job list: a form for unsolicited applications and an e-mail address. | Not possible. |
| CVC Capital Partners | No job list on cvc.com (Working at CVC page only; /careers/ is a 404). A dormant Workable account exists for CVC Credit Partners, not linked from the site. | Not possible today. |
| Amazon | amazon.jobs is a JavaScript app over a public JSON endpoint (search.json: 15 legal roles in London and Luxembourg on the day). No adapter reads it. | Easy: a small custom kind for search.json. |

Seen on the way and not acted on: the cvMail and iCIMS classic boards read above are the
same kinds that keep Travers Smith, Kirkland & Ellis, Ashurst and Latham & Watkins on
`manual`; the same kind of `sitemap` config may work for them (not tried).

## Added on 2026-12-08 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Mishcon de Reya | sitemap (listing only) | cvMail board fsr.cvmailuk.com/mishcon, table read by regex | 42 | 15 | London / Cambridge / Oxford / Hong Kong. Kept rows include non-legal ones (see report). No posting date. |
| Mayer Brown | sitemap (paginated index) | iCIMS classic globalcareers-mayerbrown.icims.com, `in_iframe=1` | 53 | 4 | Worldwide board; London roles kept. Same recipe as Stephenson Harwood. |
| Squire Patton Boggs | sitemap (listing only) | cvMail board fsr.cvmailuk.com/spb; columns are office then practice | 30 | 0 | Mostly US roles; the one London role is a legal secretary. |
| Sidley Austin | workday | `sidley` / wd501 / `intl` | 12 | 1 | London and Asia; one London role kept (Legal Cashier). North America is on sidleycareers.com, not covered. |
| EQT | greenhouse | board `eqtpartners` (EU Greenhouse) | 18 | 0 | Stockholm, London, Warsaw ...; no legal role in the three cities that day. |
| Bank of England | custom `oracle` | host eoff.fa.em1.ukg.oraclecloud.com, site `CX_1001` | 17 | 0 | Bank and PRA; no legal role in scope that day. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Fieldfisher | fieldfisher.com answers 403 to plain HTTP clients. | Hard (needs a browser). |
| Bryan Cave Leighton Paisner (BCLP) | viRecruit self-apply portal (bclplaw-careers.viglobalcloud.com): ASP.NET grid with `__doPostBack` rows, no per-job URL. Same kind as the US portal noted for Winston Taylor. | Medium: needs a postback-capable listing reader. |
| Reed Smith | careers.reedsmith.com answers an empty HTTP 202 (bot challenge). | Hard (needs a browser). |
| Jones Day | Positions pages with no job list or ATS link in the served HTML. | Unknown. |
| DSM Avocats à la Cour | TLS certificate chain of dsm.legal does not verify; roles also posted as PDFs on barreau.lu. | Retry when the certificate is fixed. |
| Wildgen | wildgen.lu unreachable (connection reset / proxy 502) on every attempt. | Unknown; retry later. |
| Luther (Luxembourg) | German job portal jobs.luther-lawfirm.com; listing answers 401. | Hard. |
| GSK Stockmann (Luxembourg) | No careers page or job list on gsk-lux.com. | Not possible today. |
| LCA Studio Legale | Spontaneous-application form only. | Not possible. |
| Orsingher Ortu | orsingher.com closes the connection (HTTP/2 error, empty reply on HTTP/1.1). | Unknown; retry later. |
| Portolano Cavallo | Selection description and form, no job list. | Not possible. |
| Carne Group | Nuxt (JavaScript) careers page, no ATS link, no sitemap. | Hard (needs a browser). |
| Universal Investment Luxembourg | No job portal found; careers URLs redirect to a country picker. | Unknown. |
| ArcelorMittal | corporate.arcelormittal.com answers 403. | Hard (needs a browser). |

FundRock was already covered: its careers page lists Apex Group vacancies, and Apex Group is in the registry (Workday).

Seen on the way and not acted on: the cvMail and iCIMS classic boards read tonight are the same kinds that keep Travers Smith, Kirkland & Ellis, Ashurst and Latham & Watkins on `manual`; the same sitemap recipes (Bird & Bird, Mishcon, Stephenson Harwood, Mayer Brown) may work for them.

## Added on 2026-12-08 (evening routine, second batch)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Simpson Thacher & Bartlett | workday | `stblaw` / wd1 / `careers` | 58 | 0 | Board held US roles only that day (New York, Houston, Chicago ...). UK trainee schemes: ukearlycareers.stblaw.com, no job list. |
| Brucher Thieltgen & Partners | sitemap (listing only) | btplawyers.lu/en/join-us, offer grid with PDF announcements | 4 | 4 | Four avocat roles. No location in the listing, so city is unknown; no posting date. |
| Trustmoore | sitemap (listing + JSON-LD) | Teamtailor board careers.trustmoore.com/jobs | 14 | 1 | Worldwide board; the Luxembourg Junior Fund Legal Officer is kept. jobs.rss was tried first and gives no usable location. |
| Permira | greenhouse | board `permiraexternalprivate` (EU host) | 8 | 0 | Madrid, London and Luxembourg finance and operations roles, no legal role that day. |
| SES | sitemap | SuccessFactors sitemap, job URLs starting Betzdorf / Luxembourg / London / Milan | 56 | 0 | Associate Legal Counsel (Betzdorf) is dropped because "Betzdorf" is not mapped to Luxembourg in normalize.py. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Weil Gotshal & Manges | London Workday site (wd1.myworkdaysite.com/recruiting/weil/weillondon): API total 0 and empty siteMap.xml on the day; the sitemap adapter errors on an empty sitemap. | Easy once a vacancy exists (sitemap entry is ready in the notes). |
| Sullivan & Cromwell | Flo Recruit app (florecruit.com/v2/app/sullcrom/jobs), JavaScript, API answers 401. | Hard. |
| Davis Polk & Wardwell | davispolk.com answers 403; applications by e-mail per the careers text. | Hard (needs a browser). |
| Cleary Gottlieb Steen & Hamilton | No job list or ATS on clearygottlieb.com or its sitemap; e-mail applications. | Not possible. |
| Debevoise & Plimpton | viRecruit self-apply form (lr.debevoise.com/selfapply), no list. | Not possible. |
| Paul, Weiss | Flo Recruit (lawyers) and Taleo career section paulweiss.taleo.net (business professionals, search by POST). | Medium for Taleo: needs an adapter. |
| Milbank | AllHires apply4law.com/milbank lists vacation-scheme deadlines only. | Medium: index options on that page could read it. |
| CASTEGNARO-Ius Laboris Luxembourg | One static vacancy page (/en/jobdescription/), no list, no ATS. | Not possible as a feed. |
| Vandenbulke | vdblaw.com careers page is text only. | Not possible. |
| Giovannelli e Associati | galaw.it: CV by e-mail. | Not possible. |
| Molinari Agostinelli | molinarilex.it: CV by e-mail. | Not possible. |
| Cappelli RCCD | crccdlex.com: application form only. | Not possible. |
| Gen II Fund Services | UKG Pro Recruiting board (recruiting.ultipro.com/GEN1035GENFU), POST JSON search behind JavaScript. | Medium: a small custom kind. |
| Competition and Markets Authority | Civil Service Jobs (session CGI search); gov.uk page has no list. | Hard. |

Not entered: Bonn & Schmitt (bonnschmitt.net resets TLS connections from the sandbox; moved to "Retry from another network" in `backlog.md`). Elvinger Dessoy Marx: no firm of that name exists in the sources checked; Elvinger Hoss Prussen is already in the registry.

Seen on the way and not acted on: Flo Recruit (Sullivan & Cromwell, Paul Weiss, and Skadden already on manual) and Taleo are boards several firms use; a Flo Recruit or Taleo adapter would unlock more than one entry.

## Added on 2026-12-09 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Ropes & Gray | sitemap | iCIMS sitemap careers-ropesgray.icims.com/sitemap.xml | 43 | 0 | Worldwide, mostly US roles. ropesgray.com itself answers 403. |
| Goodwin | workday | `goodwinprocter` / wd5 / `External_Careers` | 34 | 0 | One London role (AML Analyst) is not a legal role. |
| Proskauer | custom (`oracle`) | dfa.fa.us1.oraclecloud.com / `CX_1` | 28 | 0 | US roles only that day. |
| RTL Group | sitemap | Bertelsmann SuccessFactors sitemap, RTL URLs starting Luxembourg / London / Milan | 5 | 0 | Payroll, IT and internship roles, none legal. |
| CMS Luxembourg | sitemap (index page) | cms.law/en/lux/cms-job-opportunities, `default_location: Luxembourg` | 10 | 9 | Associates, managing associates and legal interns; separate from CMS (UK). |
| Hawksford | sitemap (index page) | hawksford.com/career-opportunities | 33 | 0 | Worldwide; job pages have no structured location (only the title/description say the city). |
| ZEDRA | sitemap | zedra.com/careers-sitemap.xml (vacancies at the site root) | 5 | 0 | Only fund-administration roles listed that day; the legal counsel pages seen in search return not-found. |
| Apax Partners | lever | company `apax` | 0 | 0 | Board exists but is empty; apax.com says no opportunities. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Gibson Dunn | viRecruit self-apply grid (selfapplygibsondunn.viglobalcloud.com), postback buttons, no job URLs. | Medium: postback-capable listing reader (same kind as Debevoise, BCLP, Dechert). |
| Dechert | Lawyer pages list nothing; business-services roles on viRecruit grids (FilterREID 5 and 10). | Medium (viRecruit). |
| Willkie Farr & Gallagher | Careers pages list no vacancies; e-mail contacts and application form. | Not possible. |
| Paul Hastings | Site answers 429 to every plain request. | Hard (needs a browser). |
| Akin | Site answers 403 to plain requests. | Hard (needs a browser). |
| CM Law (backlog: Collin Maréchal) | Spontaneous-application form only. | Not possible. |
| Gitti and Partners | No careers page on grplex.com. | Not possible. |
| Russo De Rosa Associati | No careers page on rdra.it. | Not possible. |

Not entered (moved to "Retry from another network" in `backlog.md`): Zeidler Legal Services (TLS handshake failure), Thewes & Reuter (connection reset), Greco Vitali Associati (proxy 502), Government Legal Department (tmpuk.avature.net, proxy 502).

Seen on the way and not acted on: viRecruit grids now hold Gibson Dunn, Dechert, Debevoise and BCLP on `manual`; one postback-capable adapter would unlock all four. Ropes & Gray, Proskauer's Flo Recruit (London trainees) and Akin/Paul Hastings (bot walls) cover early careers that no feed reads.

## Added on 2026-12-10 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| King & Spalding | workday | `kslaw` / wd1 / `careers` | 34 | 1 | One London legal practice assistant role. UK training contracts are on Flo Recruit, not covered. |
| Orrick | sitemap | talent.orrick.com/sitemap.xml, job pages with JSON-LD | 82 | 1 | Worldwide; one Milan legal intern role in scope. |
| McDermott Will & Schulte | workday | `mwe` / wd5 / `mwe_careers` | 46 | 1 | One London attorney role in scope. |
| Cinven | sitemap | cinven.pinpointhq.com/sitemap.xml (Pinpoint) | 1 | 0 | Only a Frankfurt internship today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Cooley | Candid ATS (cooley.app.candidats.io), React single-page app, no list or sitemap. | Hard (JavaScript app). |
| Covington & Burling | Candid ATS (cov.appx.candidats.io), same kind as Cooley. | Hard (JavaScript app); the same ATS also serves Freshfields and Osborne Clarke trainee applications. |
| Morrison Foerster | careers.mofo.com is a Next.js site, sitemap lists no job pages. | Hard (needs a browser). |
| Fried Frank | Flo Recruit apply links only (same kind as Sullivan & Cromwell, Paul Weiss, Skadden). | Hard (session-based API). |
| Cravath, Swaine & Moore | No vacancy list, e-mail applications. | Not possible. |
| Schiltz & Schiltz | No careers page; notices on the Luxembourg Bar's site. | Not possible. |
| Lutgen + Associés | No careers page; notices on the Luxembourg Bar's site. | Not possible. |
| Kaufhold & Réveillaud | No careers page; notices on the Luxembourg Bar's site. | Not possible. |
| Turk & Prum | No careers page; notices on the Luxembourg Bar's site. | Not possible. |
| CMS Italy | cms.law/en/ita/cms-job-opportunities has no vacancy pages today. | Easy once vacancies appear (same layout as CMS Luxembourg). |
| Deloitte Legal Italy | Avature portal deloittecm.avature.net (~440 jobs); listing has no location, job pages no JSON-LD. | Medium: Avature listing option to read the location from the job page. |
| Saltgate | WordPress careers page, no vacancy list. | Not possible. |
| Suntera Global | HiBob careers site (sunteragroup.careers.hibob.com), JavaScript. | Medium (HiBob adapter). |
| Ferrero | SuccessFactors job search (career5.successfactors.eu, ferreroint), JavaScript, no sitemap. | Hard. |

Not entered (moved to "Retry from another network" in `backlog.md`): Pavia e Ansaldo (connection reset on every attempt), Serious Fraud Office (TLS handshake failure).

Already in registry: Cadwalader, Wickersham & Taft (now Hogan Lovells Cadwalader, entered as Hogan Lovells).

Seen on the way: Candid (candidats.io) is the trainee/early-careers ATS of Cooley and Covington tonight and of Freshfields and Osborne Clarke earlier, so one adapter for it would help only if it exposes a JSON API; the Orrick internal iCIMS answers "not on a trusted network".

## Added on 2026-12-11 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Greenberg Traurig | workday | `gtlaw` / wd1 / `GTLAW` | 275 | 6 | London associate roles (energy, employment, sports) plus one knowledge lawyer. |
| Morgan Lewis | workday | `morganlewis` / wd5 / `morganlewis` | 50 | 0 | No London or Milan role today; lateral applications also on viRecruitSelfApply / apply4law (not covered). |
| Gowling WLG | oracle | `ehjc.fa.em2.oraclecloud.com` / CX_17 | 25 | 2 | London only (CDI Associate, Principal Associate - Pensions). |
| EY Studio Legale Tributario | sitemap | careers.ey.com/sitemap.xml, Milan slugs with Legal/Law/Tax | 8 | 3 | Milan legal intern, law consultant, spontaneous application. |
| KPMG Studio Associato | sitemap | careers.kpmg.it/sitemap.xml, Milan slugs with Legal/Law/Tax | 6 | 3 | Milan M&A and labour legal consultants. |
| Financial Ombudsman Service | workday | `financialombudsman` / wd3 / `FinancialOmbudsmanService` | 8 | 0 | London; no legal role today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| K&L Gates | Yello Enterprise job board (klgates.recsolu.com), JavaScript, no sitemap. | Hard (needs a browser). |
| Clyde & Co | careers.clydeco.com serves a Cloudflare challenge (403) on every page; only sitemap.xml readable. | Hard (blocked). |
| Watson Farley & Williams | WordPress REST API (`job` type, ~30 posts) readable but no office field, so no city. | Medium: wordpress kind would need a per-post office. |
| HFW | 403 on every page including sitemaps; careers.hfw.com has no DNS. | Hard (blocked). |
| Withers | Server-rendered listing at witherscareers.com (~48 jobs); office only in the listing line, not on job pages (malformed JSON-LD). | Medium: sitemap listing-line location option. |
| Chevalier & Sciales | Site did not answer; no careers page found. | Not possible. |
| Felten & Associés | No careers page; PDF notices on the Luxembourg Bar's site. | Not possible. |
| Bonnard Lawson (Luxembourg) | Static careers page with e-mail addresses only. | Not possible. |
| Lex Thielen & Associés | No careers page. | Not possible. |
| PwC TLS Avvocati e Commercialisti | pwc.com/it 403 to plain clients. | Hard (blocked). |
| Belasko | All vacancies inline on one page, no per-job URL. | Medium (custom page parser). |
| Praxis | Teamtailor jobs widget with public API key. | Medium (Teamtailor adapter). |
| BC Partners | No careers page. | Not possible. |
| Millicom | JavaScript page; Workday tenant `millicom` exists on wd3 but site name not found (422 on guesses, then 429). | Medium once the site name is known. |

Seen on the way: Teamtailor (Praxis) and Yello (K&L Gates) each appeared once. Non-legal titles to watch: "CDI Associate" (Gowling) may not be a lawyer role.

## Added on 2026-12-12 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Forsters | sitemap | vacancy-sitemap.xml, `/vacancy/<slug>` pages, default_location London | 7 | 5 | London associate roles; assistant and AI engineer roles filtered. |
| Howard Kennedy | sitemap | Tribepad list jobs.howardkennedy.com/jobs/search, default_location London | 4 | 0 | Only non-legal roles today (conflicts analyst, legal cashier, legal PA, finance manager). |
| Corient (backlog row Stonehage Fleming) | workday | `ci` / wd3 / `CORIENT_EXTERNAL_CAREER-SITE` | 123 | 0 | Stonehage Fleming is now part of Corient; no London or Luxembourg legal role today. |
| Eurofins | smartrecruiters | `Eurofins` | 2723 | 0 | Worldwide board; no in-scope legal role today. |
| Ofcom | workday | `ofcom` / wd3 / `Ofcom_Careers` | 10 | 0 | London; no legal role today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Burges Salmon | jobs-sitemap.xml lists /jobs/<slug> pages with no JSON-LD and no office; wp-json behind Cloudflare. | Medium (office parser). |
| Bristows | AllHires portal; site returns 403 on sitemaps and wp-json. | Hard (AllHires + blocked). |
| Farrer & Co | 403 on every page. | Hard (blocked). |
| Lewis Silkin | AllHires React app; titles not in the HTML (23 listed openings). | Medium: AllHires adapter (also Bristows, Skadden, Milbank). |
| RPC | Incapsula bot challenge on the careers pages. | Hard (blocked). |
| DAC Beachcroft | apply.dacbeachcroft.com sitemap and jobs.rss readable, but no city in JSON-LD; office only in RSS content:encoded. | Easy-medium: RSS location from content. |
| Equiom | Teamtailor jobs.rss readable; office only in tt:locations. | Easy: Teamtailor RSS location (would also unblock Praxis). |
| Linari Law | No careers page. | Not possible. |
| Unalome Legal | No careers page. | Not possible. |
| Strelia (Luxembourg) | Graduate-events page, no vacancies. | Not possible. |
| Tiberghien Luxembourg | Cloudflare challenge (403). | Hard (blocked). |
| Andersen Italy | Only Andersen Tax US iCIMS Jibe portal (US postings). | Not possible. |
| Maisto e Associati | Spontaneous applications by e-mail. | Not possible. |
| Di Tanno Associati | Spontaneous application form only. | Not possible. |
| Bridgepoint | JavaScript challenge on bridgepointgroup.com. | Hard (blocked). |

Seen on the way: AllHires (Lewis Silkin, Bristows) and Teamtailor RSS (Equiom, Praxis) each appeared twice; neither has an adapter. ATOZ Tax Advisers (tier 2 row 5) was probed but not entered, since it is not one of tonight's 20; its atoz.lu/careers list is readable with the sitemap adapter (5 Luxembourg tax associate roles).

## Added on 2026-12-13 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| TLT | sitemap | apply.tlt.com/sitemap.xml, `/vacancies/<id>/` pages (JSON-LD office) | 50 | 13 | London paralegal, apprenticeship and lawyer roles, many contract lawyers; one "Virtual Open Evening" event page is kept as a row. |
| Wedlake Bell | sitemap | careers.wedlakebell.com sitemap (Teamtailor), default_location London | 5 | 3 | London associates and a trade mark attorney. |
| Russell-Cooke | sitemap | careers.russell-cooke.co.uk sitemap (`/job/<id>`), default_location London | 9 | 5 | London associates and a solicitor apprentice. |
| Kingsley Napley | sitemap | index page /careers/current-vacancies/, default_location London | 15 | 3 | London regulatory and restructuring roles; one title carries a "Vacancy" prefix. |
| ATOZ Tax Advisers | sitemap | index page atoz.lu/careers, default_location Luxembourg | 7 | 5 | Luxembourg tax associates; titles carry a site suffix. |
| Trowers & Hamlins | sitemap | trowers.pinpointhq.com sitemap (`/postings/<uuid>`, JSON-LD office) | 30 | 5 | London associate roles; Manchester, Birmingham, Exeter and Gulf rows filtered. |
| DWF | custom jibe | apply.dwfgroup.com | 113 | 11 | London claims and corporate lawyer roles. |
| Computershare | custom oracle | fa-evdq-saasfaprod1.fa.ocs.oraclecloud.com / computersharecareers | 89 | 1 | Worldwide board; one London company secretary role. |
| Aperam | custom oracle | hdhy.fa.em3.oraclecloud.com / AperamCareerSite | 47 | 0 | No Luxembourg legal role today. |
| ICG (Intermediate Capital Group) | workday | `icg` / wd3 / `External_Careers` | 15 | 0 | No legal role in scope today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Kennedys | careers.kennedyslaw.com answers an empty 202 AWS WAF challenge on every page. | Hard (blocked). |
| Womble Bond Dickinson | jobs.wbd-uk.com, same platform and challenge as Kennedys. | Hard (blocked). |
| Irwin Mitchell | careers.irwinmitchell.com, same platform and challenge as Kennedys. | Hard (blocked). |
| Shoosmiths | 406 Not Acceptable on every plain request, robots.txt included. | Hard (blocked). |
| Penningtons Manches Cooper | iCIMS sitemap lists jobs, but pages carry JSON-LD only with `?in_iframe=1`. | Easy-medium: iCIMS kind or URL-suffix option in the sitemap adapter. |
| Facchini Rossi Michelutti | frmtax.it/carriera_eng, CV submission only. | Not possible. |
| Biscozzi Nobili Piazza | Now Biscozzi Nobili & Partners (sbnp.it); CV upload form only. | Not possible. |
| Tremonti Romagnoli Piccardi e Associati | No careers page. | Not possible. |
| Amicorp | WordPress job pages without JSON-LD or structured office. | Medium (location parser). |
| Ofgem | Civil Service Jobs session-based search portal. | Hard. |

Seen on the way: Oracle HCM appeared twice (Computershare, Aperam) and works with the existing kind; Kennedys, Womble Bond Dickinson and Irwin Mitchell share one WAF-protected platform. Non-legal rows to watch: TLT "Virtual Open Evening" event.

## Added on 2026-12-14 (evening routine)

Tier 2 (Luxembourg law firms) is empty, so its four slots went to tier 1. The wishlist had no rows.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Fladgate | sitemap | index page fladgate.com/careers, default_location London | 10 | 5 | London funds, fund finance and knowledge lawyers; one "Senior Legal Technologist" is a non-legal-ish row. |
| Bates Wells | sitemap | bateswells.pinpointhq.com sitemap (`/postings/<uuid>`, JSON-LD) | 5 | 3 | London solicitors; same Pinpoint platform as Trowers & Hamlins. |
| Baker Botts | custom virecruit | viRecruit list, offices London/Luxembourg/Milan | 14 | 0 | New `virecruit` kind; board lists only US offices today. |
| Duane Morris | custom virecruit | selfapply.duanemorris.com | 31 | 0 | Same kind; no London roles today. |
| Faegre Drinker | custom virecruit | apply.faegredrinker.com | 22 | 0 | Same kind; US roles only today. UK graduate recruitment is on a separate AllHires page (not read). |
| Rödl & Partner Italy | sitemap | jobs.roedl.com sitemap, pattern keeps Milan/London/Luxembourg | 7 | 3 | SuccessFactors; Milan avvocato, labour-consultant trainee and audit intern rows. |
| Equiniti | workday | `equiniti` / wd3 / `Opportunities` | 74 | 2 | London company secretarial roles. Workday answered 429 on some retries, fine on others. |
| 3i | workday | `3i` / wd103 / `Intern_Career` | 5 | 0 | Only the internship site is linked from 3i.com. |
| Tenaris | sitemap | recruitment.tenaris.com sitemap (SuccessFactors) | 234 | 0 | Worldwide board; no Luxembourg or Milan legal role today. |
| EBRD | sitemap (rss_url) | jobs.ebrd.com/sitemap.xml is an RSS feed | 24 | 1 | London "Principal, Counsel". |

The `virecruit` kind reads viRecruit SelfApply listings (server-rendered, no per-job URL; posting URL is the list plus a fragment). Its `offices` option keeps only London/Luxembourg/Milan vacancies, because rows with an unknown office would otherwise pass the scope filter. Fixture `custom_virecruit_bakerbotts.json`, two tests.

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Harbottle & Lewis | 403 on every page except home and robots.txt. | Hard (blocked). |
| Boodle Hatfield | AllHires portal. | Medium: AllHires adapter (also Lewis Silkin, Bristows). |
| Vinson & Elkins | viRecruit portal behind a Cloudflare challenge. | Hard (blocked); the virecruit kind would read it otherwise. |
| Arnold & Porter | Client-side list; sitemap and robots 403. | Hard. |
| Katten | Flo Recruit Next.js app, empty HTML shell. | Medium-hard (JSON API unknown). |
| Haynes Boone | viRecruit portal but no list rendered to plain clients. | Easy once a list URL works (virecruit kind). |
| Crowell & Moring | 403 on every page. | Hard (blocked). |
| RP Legal & Tax | JavaScript-only recruitment page. | Hard. |
| Toffoletto De Luca Tamajo | CV by e-mail only. | Not possible. |
| Prism Cosec | Expired TLS certificate. | Not possible until the site fixes it. |

Seen on the way: viRecruit appeared for five firms (Baker Botts, Duane Morris, Faegre Drinker, Haynes Boone, Vinson & Elkins). Non-legal rows to watch: Rödl "Stage Audit" and "Praticante consulente del lavoro", Fladgate "Senior Legal Technologist".

## Added on 2026-12-15 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Wilson Sonsini | sitemap | careers.wsgr.com/office/london/ index page, default_location London | 3 | 1 | WordPress; REST type `opening` has no office field, so the London office page is harvested. London Corporate Associate (UK qualified). |
| Bracewell | custom virecruit | bracewellselfapply.viglobalcloud.com REID 3 and 6 | 0 | 0 | Board lists only Dallas/Houston roles today. |
| Brown Rudnick | custom virecruit | brownrudnickcareers.viglobalcloud.com REID 2 and 6 | 2 | 2 | London Litigation Associate and 2027 Trainee Solicitor cohort. |
| Dorsey & Whitney | custom virecruit | recruiting.dorsey.com REID 2 and 3 | 0 | 0 | 43 roles on the board, none in London, Luxembourg or Milan today. |
| McGuireWoods | sitemap | ukcareers-mcguirewoods.icims.com, in_iframe=1 search pages | 1 | 0 | UK iCIMS board; one staff role. Trainee intake closed 31 Oct 2026. |
| Holland & Knight | workday | `hklaw` / wd1 / `Holland_Knight_Legal_External_Career_Site` | 46 | 0 | Mostly US roles; Workday answered 429 intermittently. |
| Law Debenture | custom bamboohr | `lawdeb` | 15 | 0 | London corporate trust and company secretarial; none legal today. |
| Wilmington Trust | workday | `mtb` / wd5 / `WTExternal` | 69 | 0 | M&T group board, US-centric. |
| KKR | greenhouse | `stage` | 123 | 0 | Worldwide; the London legal role seen in search was no longer on the board. |
| CSSF | sitemap | careers.cssf.lu `wp-sitemap-posts-offer-1.xml`, default_location Luxembourg | 39 | 7 | Seven legal expert / intern rows (legal and economist mix). |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Steptoe | Static page "no open positions"; no ATS. | Not possible until a feed exists. |
| Curtis, Mallet-Prevost, Colt & Mosle | Micron Lawcruit portal rejects plain clients. | Hard (blocked). |
| WilmerHale | Same Micron Lawcruit portal. | Hard (blocked). |
| Sheppard Mullin | Vercel bot challenge (429). | Hard (blocked). |
| Pillsbury | Incapsula bot challenge. | Hard (blocked). |
| Hunton Andrews Kurth | UltiPro job board loaded by JSON POST. | Medium: UltiPro adapter. |
| Trifirò & Partners | Careers page has no vacancy list, e-mail contact. | Not possible. |
| Ichino Brugnatelli e Associati | No careers page; /careers drops the connection. | Not possible. |

Not added (retry from another network, see `backlog.md`): LEXELLENT (lexellent.com is a parked redirect, lexellent.it resets the connection) and Rakuten Europe (proxy 502). Intelsat was already in the registry as SES; its note says Betzdorf is not mapped to Luxembourg by `normalize.py`, so its Associate Legal Counsel row is out of scope (needs the owner's attention).

Seen on the way: viRecruit appeared again (Bracewell, Brown Rudnick, Dorsey); Micron Lawcruit appeared for Curtis and WilmerHale (both blocked to plain clients). Non-legal rows: none among the kept rows; the CSSF "Economist / legal expert" rows are mixed roles.

## Added on 2026-12-16 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Alston & Bird | workday | `alston` / wd1 / `ExternalCareer` | 28 | 0 | Staff roles, mostly US. Lawyer roles sit on a second site `DiscoveryAttorneyProfessionalCareer` (not covered); Workday answered 429 intermittently. |
| Walkers | sitemap | careers.walkersglobal.com sitemap, pattern London/Luxembourg | 11 | 3 | London Associate/Senior Associate (Corporate, Finance) and a Knowledge Lawyer. |
| Mourant | workday | `mourant` / wd103 / `mourantcareers` | 28 | 0 | Jersey, Guernsey, Cayman, Mauritius roles today. |
| Bedell Cristin | sitemap | bedellcristin.pinpointhq.com sitemap | 13 | 0 | Pinpoint; offshore roles today. |
| GLAS (Global Loan Agency Services) | sitemap | glas-agency.pinpointhq.com sitemap | 26 | 1 | Legal Advisor, Milan. |
| Northern Trust | workday | `ntrs` / wd1 / `northerntrust` | 609 | 1 | Assistant General Counsel, HR Legal, London. |
| Advent International | workday | `adventinternational` / wd12 / `AdventCareers` | 0 | 0 | Board is empty today. |
| Samsonite | custom oracle | `ekkf.fa.em2.oraclecloud.com` / CX_1 | 203 | 0 | No Luxembourg role today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Troutman Pepper Locke | viRecruit portal read by the virecruit kind (70 roles) but no office per role; US roles came through with an empty city, so set to manual. | Medium: office needed from the list. |
| Cahill Gordon & Reindel | Flo Recruit JavaScript app. | Hard (session API). |
| Mintz | viRecruit portal returns HTTP 500 to plain clients. | Retry later. |
| Quinn Emanuel | No vacancy list, e-mail applications. | Not possible. |
| Carey Olsen | Server-rendered list and sitemap exist, but no office per vacancy. | Medium: adapter reading the body. |
| Harneys | Salesforce fRecruit table, Visualforce postback pagination. | Medium: postback reader. |
| Appleby | HTTP 403 on every page. | Hard (blocked). |
| Conyers | PDF job descriptions only; Cayman and Hong Kong roles. | Not possible. |
| Trevisan & Cuonzo | Text-only careers page. | Not possible. |
| La Scala Società tra Avvocati | Text-only careers page. | Not possible. |
| LS Lexjus Sinacta | Text-only careers page. | Not possible. |
| Court of Justice of the European Union | Applications on EU CV Online / EPSO. | Not possible. |

Seen on the way: Pinpoint appeared twice (Bedell Cristin, GLAS) and works with the sitemap adapter; viRecruit again (Troutman, Mintz) and Flo Recruit again (Cahill, like Skadden). Non-legal rows among the kept ones: none.

## Added on 2026-12-17 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows). Two rows were already in the registry and did not use a slot: Legalitax (its site now redirects to RP Legal & Tax) and Zitiello Associati (integrated into ADVANT Nctm on 2024-07-01); the next tier 3 rows took their places.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Collas Crill | sitemap | index_urls www.collascrill.com/life-and-careers/, Pinpoint job pages | 15 | 0 | Pinpoint sitemap lists only the home page and /jobs is JavaScript, so links are harvested from the firm's careers page; offices (Jersey, Guernsey, Cayman) come from JSON-LD. No London legal role today. |
| Collyer Bristow | sitemap | careers-sitemap.xml, default_location London | 1 | 1 | Private Wealth Associate. |
| Payne Hicks Beach | sitemap | vacancy-sitemap.xml, default_location London | 2 | 1 | Employment Senior Associate; the other posting is out of scope. |
| Keystone Law | sitemap | job-vacancies-sitemap.xml, default_location London | 13 | 11 | Pages state no office, so all get London; two of them are Isle of Man roles (titles say so). |
| State Street | workday | `statestreet` / wd1 / `Global` | 940 | 0 | 34 London postings, none legal today. Workday answered 429 several times, the adapter retried. |
| BNY | custom oracle | `eofe.fa.us2.oraclecloud.com` / BNY-Careers | 1084 | 0 | Legal roles today are in Manchester only; 50 London postings, none legal. |
| TPG | greenhouse | `tpgcareers` | 10 | 0 | US roles only today. |
| Shurgard | sitemap | shurgard.jobs list, UK filter page, index_item_regex | 3 | 0 | Luxembourg shows 0 openings; legal team sits in Brussels. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Hill Dickinson | Hireful portal; 24 job pages in sitemap but no JSON-LD, no meta description; office only in the body text. | Medium: body-location option in the sitemap adapter. |
| Weightmans | apply.weightmans.com, 64 vacancy pages with JSON-LD but empty jobLocation; office only in title or body. | Medium: same. |
| Edwin Coe | Cloudflare challenge (403) on every page except robots.txt. | Hard (blocked). |
| Wiggin | cvMail job board. | Medium: cvMail reader (also Ashurst, Travers Smith). |
| Sheridans | Networx portal, list loaded by JavaScript, no sitemap. | Hard. |
| Druces | Static page, no vacancies today. | Re-check later. |
| gunnercooke | Consultant model, no vacancy list. | Not possible. |
| Browne Jacobson | brownejacobsoncareers.com: robots.txt disallows all, Angular app. | Not possible. |
| Tonucci & Partners | Text page and contact form. | Not possible. |
| Lexia | Page links one LinkedIn post only. | Not possible. |
| Annunziata & Conso | E-mail applications only. | Not possible. |
| European Court of Auditors | Gestmax portal (e-candidatures.gestmax.fr), no open positions today. | Medium: Gestmax reader. |

Seen on the way: cvMail again (Wiggin) and a Networx portal again (Sheridans, like Macfarlanes, which is read from the firm's own site). Non-legal rows among the kept ones: none noticed (Keystone's "Healthcare Legal Assistant" is a legal-support role).

## Added on 2026-12-18 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows). Three rows could not be reached from the sandbox (Dickson Minto, Lawrence Stephens, 5Lex) and went to the "Retry from another network" table of `backlog.md`, not into `companies.yaml`.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Freeths | workday | `freeths` / wd107 / `Freeths_External` | 57 | 2 | Found via the myworkdaysite.com link on the careers page; London roles only count (two kept). Early careers on freeths.connectr.co.uk, not read. |
| Winckworth Sherwood | workable | account `winckworth-sherwood-llp` | 1 | 1 | Trainee Solicitor (2029), London. Firm's site is now wslaw.co.uk. |
| Blake Morgan | sitemap | careers.blakemorgan.co.uk/live-jobs.xml, office from page title | 12 | 0 | Eploy; no JSON-LD, office parsed from "<role> in <city> - Blake Morgan". Today's roles are Cardiff, Reading, Southampton and Manchester, none London. |
| Bain Capital | workday | `baincapital` / wd1 / `External_Public` | 27 | 0 | Workday answered 429 several times, the adapter retried. No legal role in London, Luxembourg or Milan today. |
| European Stability Mechanism | custom oracle | `ebuz.fa.em2.oraclecloud.com` / CX | 4 | 1 | Experienced Legal Counsel, Luxembourg. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Mills & Reeve | Eploy portal (millsandreeve.earcu.com) gives an empty 202 challenge on every path; own sitemap has no vacancies. | Hard (blocked). |
| Shepherd and Wedderburn | Incapsula wall on pages and wp-json; vacancies-sitemap.xml lists 4 slugs only. | Hard (blocked). |
| Michelmores | Candid (candidats.io) React app; JSON API api-prod.candidats.io/vantage. | Medium: Candid adapter (also Cooley, Covington, Freshfields and Osborne Clarke trainee portals). |
| Marriott Harrison | Text page, trainee site mhtrainee.com, no vacancy list. | Not possible. |
| Spencer West | Lateral partner / consultant pages only. | Not possible. |
| Fox Williams | HiBob careers site; /api/job-ad with header `companyidentifier: foxwilliamsllp` returns JSON (single London office). | Medium: HiBob adapter kind. |
| Birketts | 403 on every page incl. sitemap.xml. | Hard (blocked). |
| Atrigna & Partners | Wix site, no careers page. | Not possible. |
| Fivers | 5rs.it "Lavora con noi": spontaneous applications only. | Not possible. |
| CACEIS | Jobs on groupecreditagricole.jobs (brand 136), in maintenance; AJAX list. | Medium: re-check later. |
| Brown Brothers Harriman | No portal link on bbh.com; presumed bbh.wd1.myworkdayjobs.com answers 429 to every request, so site name unknown. | Re-check from another network. |
| Aroundtown | karriere.aroundtown.de, list loaded by jobsearch-jajax0.php, no sitemap. | Medium: JSON/AJAX reader. |

Seen on the way: Candid (Michelmores) again and an Eploy portal behind a bot challenge (Mills & Reeve, like Kennedys); HiBob and Candid each appeared once tonight, so no adapter was written. Non-legal rows among the kept ones: none noticed.

## Added on 2026-12-19 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows). Two rows could not be reached from the sandbox (connection reset on every attempt) and went to the "Retry from another network" table of `backlog.md` without an entry: Belvedere Inzaghi & Partners (bip-legal.com) and CPI Property Group (cpipg.com).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Devonshires | sitemap | `sitemaps-1-section-vacancies-1-sitemap.xml`, `default_location` London | 24 | 18 | No JSON-LD; titles from the page title. Kept: associates, solicitors, paralegals, a partner, a legal engineer. Recruitment Administrator and Legal Cashier dropped by the classifier. |
| Joelson | sitemap | careers.joelsonlaw.com sitemap (Teamtailor), `/jobs/\d+`, `default_location` London | 3 | 3 | Employment and Property Litigation Senior Associates, Summer Vacation Scheme 2027. joelson.com is an unrelated company. |
| Banque Internationale à Luxembourg (BIL) | sitemap | stayforacareer.com `bil_careers-sitemap.xml`, `default_location` Luxembourg | 64 | 0 | Mostly private-banking and IT roles. Read over two runs (`max_new_pages` caps the first). |
| European Public Prosecutor's Office | sitemap | vacancies list `index_urls`, pages `/careers/vacancies/<slug>_en`, `default_location` Luxembourg | 2 | 0 | Head of Operations Department and Operational Analyst, neither legal. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Gateley | Eploy portal (careers.gateleyplc.com, `live-jobs.xml` with 36 vacancy pages on gateleyweb.eploy.net); no JSON-LD and the office is only in the page title ("<role> in <city> \| Gateley plc"), which the sitemap adapter's fallback does not read (it uses the meta description). A first scan kept two rows with no office, so the entry was set to manual and those rows removed. | Medium: a title-location option in the sitemap adapter (also needed by Blake Morgan). |
| Bevan Brittan | candidats.io app and unsupported cvMail board. | Medium. |
| Knights | Four generic role pages, no list. | Not possible. |
| Seddons GSC | CV form only. | Not possible. |
| Teacher Stern | 403 on every path. | Hard (blocked). |
| Cripps | Dayforce candidate portal (Next.js app). | Hard. |
| Stewarts | Vacancy sub-pages list nothing today. | Re-check later. |
| Signature Litigation | Personio `/xml` feed with four general applications only. | Medium: Personio reader once real roles appear. |
| Enyo Law | E-mail applications, placeholder block. | Not possible. |
| Maurice Turnor Gardner | 403 on every path; AllHires for trainees. | Hard (blocked). |
| Galbiati Sacchi e Associati | Spontaneous-application form. | Not possible. |
| Caiazzo Donnini Pappalardo & Associati (CDP) | No careers page; the partners left in 2025. | Not possible. |
| Spuerkeess (BCEE) | Cornerstone OnDemand site, API needs a session token. | Hard. |
| Warburg Pincus | Cloudflare challenge. | Hard (blocked). |

Seen on the way: Eploy again (Gateley), Teamtailor again (Joelson, like Trustmoore), candidats.io again (Bevan Brittan, like Michelmores), Cornerstone (new), Dayforce (new), Personio (new). Non-legal rows among the kept ones: none noticed (Devonshires' "Legal Engineer" is a legal-tech role at a law firm, kept by the classifier). Two earlier retry rows turned out reachable tonight from this sandbox (Dickson Minto: dicksonminto.com careers page and AllHires portal; Lawrence Stephens: lawrencestephens.com) but were already processed on 2026-12-18 and left alone.

## Added on 2026-12-20 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows). Two rows could not be reached from the sandbox (connection reset or proxy 502 on every attempt, also after retries) and went to the "Retry from another network" table of `backlog.md` without an entry: Goodman Derrick (goodmanderrick.co.uk) and Giliberti Triscornia e Associati (giliberti-triscornia.it).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Lee & Thompson | sitemap | `job-vacancy-sitemap.xml`, `location_regex: "^()"` so `default_location` London applies | 1 | 1 | Dispute Resolution Associate, London. No JobPosting JSON-LD; the page title gives the role and the meta description is not a location, hence the empty-match `location_regex`. |
| Garrigues | workday | `garrigues` / wd103 / `Garrigues_Talento` | 44 | 0 | Found via the myworkdayjobs.com link on garrigues.com. Madrid, Lisbon, Latin America, Poland; nothing in London, Luxembourg or Milan today. Workday answered 429 several times, the adapter retried. |
| Uría Menéndez | workday | `uria` / wd3 / `Uria_External_Career_Site` | 8 | 0 | Found via uria.com/es/talento. Lisbon and Madrid only today. 429s retried. |
| Quintet Private Bank | sitemap | careers.quintet.com `sitemap.xml`, paths `KBL_Luxembourg` and `BrownShipley` | 16 | 0 | SuccessFactors site; 11 Luxembourg and 1 London role read, all banking, IT or operations (Depositary Specialist, Compliance Analytics & Reporting Specialist and similar, none classed as legal). |
| Banque Raiffeisen | sitemap | allaboutyourcareer.raiffeisen.lu sitemap, `/fr/<slug>-mfx`, `default_location` Luxembourg | 19 | 0 | Drupal site, one page per vacancy. Compliance, risk and banking roles, no legal role today. |
| Subsea 7 | sitemap | careers.subsea7.com sitemap filtered by URL to London, Luxembourg, Milan | 2 | 0 | SuccessFactors; only two London (Sutton) roles, HR Data Analyst and a pipelines engineer. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Simkins | No vacancy list or ATS, careers@ address only. | Not possible. |
| Ashfords | CIPHR iRecruit portal answers HTTP 500 to plain clients. | Hard; re-check from another network. |
| RWK Goodman | AllHires React app, empty HTML shell, API not exposed. | Medium: AllHires adapter (also Broadfield, Milbank). |
| HCR Law (Harrison Clark Rickerbys) | Eploy live-jobs.xml with 34 pages; main office in JSON-LD jobLocation, all offices only in a `skills` tag. A first scan kept Worcester, Leamington Spa and Cardiff roles with no city, so the entry was made manual and the rows removed. | Medium: sitemap option to read the office tag (also Gateley, Blake Morgan). |
| Broadfield (BDB Pitmans) | AllHires React app, empty shell. | Medium: AllHires adapter. |
| Simons Muirhead Burton | smb.london answers Akamai 'Access Denied' (403) to plain clients. | Hard (blocked). |
| Gide Loyrette Nouel | No ATS or vacancy list on gide.com. | Not possible. |
| Cuatrecasas | Cornerstone OnDemand career site, session token needed. | Hard (same as Spuerkeess). |
| Cocuzza & Associati | Spontaneous-application form. | Not possible. |
| De Berti Jacchia Franchini Forlani | Applications by e-mail only. | Not possible. |
| Hg | No careers page (404), no ATS link. | Not possible. |
| European Parliament (Luxembourg secretariat) | Gestmax traineeship portal, 0 offers outside May and October windows. | Re-check when offers open. |

Seen on the way: AllHires twice (RWK Goodman, Broadfield, like Milbank), Eploy again (HCR, like Blake Morgan and Gateley), Cornerstone again (Cuatrecasas, like Spuerkeess), SuccessFactors three times (Quintet, Subsea 7, plus Pérez-Llorca's sapsf portal seen, not in tonight's rows); no new adapter was written since none of these has a reading adapter that fits within the rules. Non-legal rows among the kept ones: none noticed.

## Added on 2026-12-21 (evening routine)

Wishlist empty; tier 2 empty, so tier 1 took its share (12 rows). Two rows could not be reached from the sandbox (connection reset or proxy 502 on every attempt, also after retries over several minutes) and went to the "Retry from another network" table of `backlog.md` without an entry: Ughi e Nunziante (ughi-nunziante.it) and PAI Partners (pai-partners.com).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| De Brauw Blackstone Westbroek | sitemap | `/vacancies` as index page, pattern `/vacancies/<slug>` | 12 | 0 | Next.js site without sitemap.xml; vacancy pages carry JobPosting JSON-LD. All Amsterdam or Brussels today. |
| Houthoff | sitemap | werkenbij.houthoff.com `vacancies-sitemap.xml`, `default_location` Amsterdam | 22 | 0 | WordPress careers site, no JSON-LD and no stated location. Support-staff roles sit on a separate Recruitee board. |
| Noerr | workday | `noerr` / wd3 / `Careers_Legal_Tax_Advisory` | 67 | 0 | Sites for lawyers and business professionals; only the first is read. Workday answered 429 several times, the adapter retried. German offices only today. |
| Hengeler Mueller | workday | `hengeler` / wd502 / `HM-Careers-Legal` | 64 | 0 | A second site (`HM-Careers-Business-Professionals`) is not read. German roles only today. |
| Arthur Cox | sitemap | arthurcox.pinpointhq.com `sitemap.xml`, `/postings/` | 13 | 0 | Pinpoint ATS, same pattern as Cinven and Ogier. Dublin roles today. |
| A&L Goodbody | sitemap | `sitemap.xml`, `/careers/legalprofessionals/<slug>`, `default_location` Dublin | 25 | 0 | No JSON-LD and no stated location, so a London or Belfast role would not be recognised as such. |
| Mason Hayes & Curran | sitemap | HireHive board front page as index, pattern `hirehive.com/<slug>-<6 chars>` | 22 | 1 | One London role (Senior Associate, Debt Capital Markets); the rest Dublin. `/api/v1/jobs` is public JSON but the sitemap adapter cannot take job URLs from JSON. |
| McCann FitzGerald | sitemap | `/careers/jobs` as index page, `default_location` Dublin | 3 | 0 | No JSON-LD and no stated location; graduate programmes not read. |
| Unilever | workday | `unilever` / wd3 / `Unilever_Experienced_Professionals`, `search_text` legal | 32 | 0 | Worldwide board narrowed by search text; early-careers site not read. Workday rate-limited this host for several minutes after repeated probes. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Pérez-Llorca | SuccessFactors legacy portal (career55.sapsf.eu, company perezllorc), JavaScript-rendered, no sitemap. | Hard (same family as Chiomenti, Ferrero). |
| Wikborg Rein | wr.no/karriere describes student programmes only; no vacancy list or ATS link. wikborgrein.com answered 502. | Not possible today. |
| Matheson | Programme pages only, e-mail applications, no job pages in the sitemap. | Not possible. |
| William Fry | Volcanic site (careers.williamfry.com); `/job/sitemap.xml` empty today, listing JavaScript-only. | Easy once jobs are published: sitemap entry. The sitemap adapter errors on an empty sitemap. |
| SZA Studio Legale | No careers page (404s), none in the sitemap. | Not possible. |
| Nunziante Magrone | No careers page (404s), no job type in wp-json. | Not possible. |
| Edmond de Rothschild (Europe) | Careers page shows no list; only a JobTeaser company link (third-party board, not read). | Hard. |
| Luxembourg Stock Exchange | One opening shown as a block on the careers page, mail application. | Not possible (like Kleyr Grasso). |
| European Commission (EPSO and Blue Book traineeships) | EU Careers search is a browser form; no per-job sitemap; traineeships by application window. | Hard. |

Seen on the way: Workday for three employers (Noerr, Hengeler, Unilever), all read by the existing adapter; SuccessFactors again (Pérez-Llorca, like Chiomenti and Ferrero); no new adapter was written. A HireHive adapter would let Mason Hayes & Curran use its JSON feed (only Mason Hayes uses it so far). Non-legal rows among the kept ones: none noticed (the single kept row is a legal Senior Associate).

## Added on 2026-12-22 (evening routine)

Wishlist empty; tier 2 is empty, so its share and the one row missing from tier 1 went to tier 3 (8 rows). Six Milan rows could not be reached from the sandbox (connection reset, proxy 502, empty reply or TLS handshake failure on every attempt, also after three retries a minute apart) and went to the "Retry from another network" table in `backlog.md` without an entry. No kept rows anywhere tonight: every new live source is outside the three cities today, so no non-legal rows were seen either.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| MinterEllison | sitemap | careers.minterellison.com `sitemap.xml`, `/job/`, `url_location_regex` city prefix | 45 | 0 | SuccessFactors career site; every role is Australian today. A London role would be picked up. |
| Blakes (Blake Cassels & Graydon) | sitemap | joinblakes.com `googlesitemap.xml`, `/jobs/<slug>/` | 33 | 0 | Careers site has its own domain; JobPosting JSON-LD. Canadian roles only today. |
| FE fundinfo (backlog row Fundsquare) | workable | `fe-fundinfo` | 14 | 0 | Fundsquare was acquired by FE fundinfo; fundsquare.net/careers redirects to its careers page. Group-wide board. |
| Partners Group | sitemap | open-positions page as `index_urls`, pattern `job-details/<id>`, `location_regex` on the "Location:" line | 26 | 0 | Own site, no JSON-LD, no job sitemap. Baar and other offices today. |
| Diageo | workday | `diageo` / wd3 / `Diageo_Careers`, `search_text` legal | 27 | 0 | Worldwide board narrowed by search text. Workday answered 429 twice, the adapter retried. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Schjødt | Careers page lists vacancies (Oslo, Stockholm, Copenhagen) with HR Manager forms; London is only an open application. | Hard (HR Manager has no adapter); nothing in London anyway. |
| King & Wood Mallesons | kingandwood.com answers 403 to plain clients on every page; no other portal found. | Not possible. |
| Fasken | fasken.com answers 403 on every URL; no portal found. | Not possible. |
| Stikeman Elliott | UltiPro portal (recruiting.ultipro.ca), JavaScript; careers pages only for Canadian cities. | Hard; no London page. |
| McCarthy Tétrault | mccarthy.ca answers 429 on every URL, retried over about 15 minutes. | Not possible today; recheck. |
| Macchi di Cellere Gangemi | Squarespace site without a careers page. | Not possible. |
| BLF Studio Legale | WordPress; "Lavora con noi" asks for a CV by e-mail, no list. | Not possible. |
| Flex Legal | Recruitee board (jobs.flex.legal) with no offers today; the sitemap adapter errors on an empty sitemap. | Easy once offers appear: AKD-style entry. |
| EFTA Court | JavaScript single-page site; vacancies announced on it, one via Randstad. | Hard. |

Seen on the way: Workday again (Diageo) and a second Recruitee board (Flex Legal; AKD is the first) read with the JSON-regex trick, which fails when the board is empty. No new adapter was written.

## Added on 2026-12-23 (evening routine)

Wishlist empty; tiers 1 and 2 are empty, so their shares went to tier 4 (all 10 rows), tier 5 (six rows) and tiers 3, 6, 7 (one row beyond tier 3's two). Workday answered 429 repeatedly from the sandbox; the adapter retried and all sources came through. Non-legal rows noticed among the kept ones: Thomson Reuters "Practice Innovation Advisor, AI & Legal Transformation", "Implementation Consultant - Legal AI Solutions", "AI Sales Specialist - Legal", "Legal Engineer, AI Adoption", "Senior Legal Engineer, CoCounsel FDE"; Factor "Senior Manager, Legal Engineer" (London, Luxembourg); Brookfield "Administrative Assistant (CoSec)" (Luxembourg). Obelisk Support rows are mostly "Remote" (UK interim assignments).

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Lawyers On Demand (LOD) | greenhouse | `consilio-lod` | 0 | 0 | Now part of Consilio; lodlaw.com links this board, empty today. |
| Axiom | greenhouse | `axiom` | 18 | 0 | Axiom's own staff roles (Chicago, Belfast); lawyer assignments are on axiomlaw.com only. |
| Factor | lever | `factor` | 10 | 2 | |
| Epiq | workday | `epiqsystems` / wd503 / `Epiq_Careers`, search `legal` | 68 | 0 | |
| Obelisk Support | sitemap | `jobs-sitemap1.xml`, `default_location` London | 11 | 9 | JSON-LD; location mostly Remote. |
| Thomson Reuters | workday | `thomsonreuters` / wd5 / `External_Career_Site`, search `legal` | 603 | 11 | London Practical Law editors and counsel. |
| LexisNexis | workday | `relx` / wd3 / `LexisNexisLegal`, search `legal` | 184 | 0 | |
| Wolters Kluwer | workday | `wk` / wd3 / `External`, search `legal` | 176 | 1 | Junior Legal Counsel, Milan. |
| Oaktree | workday | `brookfield` / wd5 / `oaktree` | 43 | 0 | Brookfield tenant. |
| Brookfield | workday | `brookfield` / wd5 / `brookfield`, search `legal` | 65 | 1 | |
| GSK | custom (phenom) | `jobs.gsk.com` gb/en | 866 | 0 | No UK, Luxembourg or Milan legal role today. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Studio Legale Sutti | Recruitment pages without vacancy list or ATS; studiolegale.sutti.com has a certificate mismatch. | Not possible. |
| ArbLit | Contact form only. | Not possible. |
| Elevate | Careers pages without a readable feed; REST API has no job type. | Hard. |
| Integreon | ASP.NET postback listing (careers.integreon.com). | Hard (paginated postback adapter). |
| Ares Management | aresmgmt.com answers 403 to plain clients; Workday guesses 406. | Not possible. |
| Investindustrial | No careers page. | Not possible. |
| Astorg | Pinpoint board empty today (sitemap adapter errors when empty); site 429. | Easy once offers appear. |
| Eurazeo | Cornerstone (csod) JavaScript portal. | Hard. |
| Banque centrale du Luxembourg | Static job-openings page, none listed, e-mail applications. | Not possible. |

Seen on the way: a second Pinpoint board (Astorg, besides Arthur Cox) left manual because it is empty. No new adapter was written.

## Added on 2026-12-24 (evening routine)

Wishlist empty; tiers 1 to 4 are empty, so their shares went to tier 5 (18 rows), plus one row each from tiers 6 and 7. Columbia Threadneedle and AXA Investment Managers could not be reached from the sandbox (no connection / proxy 502 on every attempt over several minutes) and went to "Retry from another network" in `backlog.md` without an entry. Kept rows were all legal roles (Legal Counsel, Senior Legal Counsel, International Legal Lead, Corporate Counsel, économiste / juriste); no non-legal rows noticed.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Schroders | custom (oracle) | `ekbq.fa.em2.oraclecloud.com` / `CX_2` | 47 | 1 | Legal Counsel, London. |
| abrdn (Aberdeen) | workday | `abrdn` / wd3 / `abrdn`, search `legal` | 11 | 0 | |
| M&G | workday | `mgpru` / wd3 / `mandgprudential`, search `legal` | 16 | 1 | Legal Counsel (Regulatory), London. |
| Fidelity International | workday | `fil` / wd3 / `001`, search `legal` | 19 | 0 | A second portal, fidelityinternational.tal.net, is not read. |
| Invesco | workday | `invesco` / wd1 / `IVZ`, search `legal` | 52 | 1 | Workday answered 429 four times, the adapter retried. |
| T. Rowe Price | workday | `troweprice` / wd5 / `TRowePriceInternational`, search `legal` | 9 | 0 | International (non-US) site only. |
| Legal & General | sitemap | `careers.legalandgeneral.com/vacanciessitemap.xml`, `/job/...-jid-<id>` | 27 | 2 | Attrax site; two Senior Legal Counsel roles, London. |
| Janus Henderson | sitemap | `jobs.janushenderson.com/sitemap.xml`, city from URL | 87 | 1 | SuccessFactors site. |
| Franklin Templeton | custom (phenom) | `careers.franklintempleton.com`, country filter UK/LU/IT | 13 | 2 | |
| Allianz Global Investors | custom (phenom) | `careers.allianz.com`, country filter UK/LU/IT | 119 | 0 | Group-wide Allianz site; also covers the backlog's Allianz rows. |
| DWS | workday | `db` / wd3 / `DWSWebsite`, GB/IT/LU/CH/FR/IE facet | 9 | 0 | Site on the Deutsche Bank tenant. |
| Haleon | sitemap | `careers.haleon.com/careers/sitemap.xml?domain=haleon.com` | 100 of ~225 read | 0 | Eightfold; job pages have JSON-LD. `max_new_pages` 100, so the rest is read over the next runs. |
| Commissariat aux Assurances | sitemap | `index_urls` caa.lu/fr/recrutement, `default_location` Luxembourg | 3 | 1 | Économiste / juriste. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Tikehau Capital | Talentview board (tikehau-capital-career.talentview.io), Vue single-page app; job sitemap only as .gz on S3, no server-rendered JSON-LD. | Hard (Talentview JSON API adapter). |
| Antin Infrastructure Partners | Teamtailor board antininfrastructurepartners-1655458195.teamtailor.com, empty today. | Easy once offers appear (Trustmoore-style entry). |
| Jupiter Asset Management | No sitemap, no careers link or ATS in the served pages. | Not possible. |
| Ninety One | ninetyone.com answers 403 on every page. | Not possible. |
| Amundi | jobs.amundi.com (Talentsoft) answers a waiting-room page on every path. | Not possible. |

Seen on the way: a second Eightfold site (Haleon) whose JSON API refuses access but whose sitemap pages carry JSON-LD; the existing `manual` Eightfold entries were not rewritten. Vanguard (next in tier 5) is a WordPress site on the m-cloud JSON API; it was probed but not entered, since it is not one of tonight's 20. No new adapter was written.

## Added on 2026-12-25 (evening routine)

Wishlist empty; tiers 1 to 4 are empty, so their shares went to tier 5 (19 rows, Santander UK being already in the registry), plus one row each from tiers 6 and 7.

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Capital Group | workday | `capgroup` / wd1 / `capitalgroupcareers`, search `legal` | 35 | 0 | Legal roles seen are US-based. |
| Wellington Management | workday | `wellington` / wd5 / `External`, search `legal` | 24 | 0 | Counsel roles seen are Boston. |
| Monzo | greenhouse | `monzo` | 63 | 0 | |
| Wise | smartrecruiters | `wise` | 265 | 2 | Senior Legal Counsel (Corporate); Senior Company Secretarial Assistant, both London. The Greenhouse board `wise` is an unrelated US firm. |
| BT Group | sitemap | `jobs.bt.com/sitemap.xml`, city from URL | 148 | 0 | SuccessFactors (jobs2web) site. |
| Commerzbank | sitemap | `jobs.commerzbank.com/sitemap.xml`, `ac=jobad` pages | 150 of ~370 read | 0 | JSON-LD on job pages; `max_new_pages` 150, the rest is read over the next runs. |

Manual:

| Company | What was found | Difficulty |
|---|---|---|
| Vanguard | WordPress front end; job list comes from a JSON API (m-cloud / Radancy). | Medium (JSON adapter). |
| Neuberger Berman | nb.com answers 429 on every path; ads seen elsewhere point to Workable but its API also answered 429 from the sandbox. | Retry later; probably Easy (Workable account). |
| Candriam | jobs.candriam.com (Talentsoft): 17 offers, server-rendered list, no location in list or job pages (facet only; Luxembourg facet 119 has 2). | Medium (facet-aware listing). |
| Carmignac | JavaScript redirect stub. | Not possible. |
| Generali Investments | Links gogenerali.com, a JavaScript app. | Hard. |
| Anima | No careers page or sitemap found. | Not possible. |
| Azimut | Descriptive careers page only. | Not possible. |
| Kairos | No careers page found. | Not possible. |
| Investec | 403 on vacancies page and sitemap. | Not possible. |
| Close Brothers | JavaScript Salesforce page, sitemap 401. | Hard. |
| Revolut | 403 on careers page and sitemap. | Not possible. |
| Banco BPM | Lavora con noi links only LinkedIn and a CV form. | Not possible. |
| Banca Mediolanum | 403 on lavora-con-noi. | Not possible. |
| Luxembourg Chamber of Commerce | No vacancy list. | Not possible. |

Already in registry: Santander UK (the Santander group Workday board `SantanderCareers` is read by the Santander CIB entry).

## Added on 2026-12-26 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Checkout.com | ashby | board `checkout.com` | 133 | 6 | Worldwide board. |
| Stripe | greenhouse | board `stripe` | 721 | 0 | Worldwide board. |
| PayPal | sitemap | Eightfold sitemap, URL pattern London/Luxembourg/Milan | 19 | 0 | JSON API not authorised; job pages read. |
| Lloyd's of London | workday | `lloyds` / wd3 / `Lloyds-of-London` | 9 | 0 | Corporation of Lloyd's. |
| Marsh McLennan | custom phenom | careers.marsh.com, country filter UK/LU/IT | 192 | 3 |  |
| WTW | sitemap | careers.wtwco.com sitemap, URL pattern London/Luxembourg/Milan | 47 | 0 |  |
| Howden | workday | `hyperiongrp` / wd3 / `hyperion_external` | 288 | 2 | Hyperion group board. |
| Hiscox | workday | `hiscox` / wd3 / `Hiscox_External_Site` | 99 | 1 |  |

### Manual

| Company | What was found | Difficulty |
|---|---|---|
| FinecoBank | only a LinkedIn link, no own job list | No feed exists |
| Banca Generali | no careers page found | No feed exists |
| illimity Bank | illimity.com answers 403 | Blocked (403) |
| Crédit Agricole Italia | no careers page or job list found | No feed found |
| Cassa Depositi e Prestiti | Radware bot captcha | Blocked (bot captcha) |
| Nexi | site resets connection, no readable job list | Unreachable from here; retry from another network |
| Bitstamp | Incapsula bot wall, no ATS found | Blocked (bot wall) |
| Beazley | no job list, careers.beazley.com resets connection | No job list found |
| Aviva | careers.aviva.co.uk answers 403 | Blocked (403) |
| Aon | JavaScript app, no readable feed | Needs a bespoke adapter (JavaScript app) |
| Vodafone | WordPress careers site, wp-sitemap answers 403 | Blocked (403 on wp-sitemap) |
| ALFI | no careers page found | No vacancies page |

## Added on 2026-12-27 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Phoenix Group | custom oracle | `fa-enor-saasfaprod1` / site CX | 18 | 0 | Standard Life / Phoenix Oracle HCM. |
| Prudential | workday | `prudential` / wd3 / `prudential`, search legal | 42 | 0 | Prudential plc, not M&G. |
| AIG | workday | `aig` / wd1 / `aig`, search legal | 368 | 0 |  |
| Chubb | custom oracle | `fa-ewgu-saasfaprod1` / site CX_2001 | 750 | 0 | Worldwide board. |
| Tokio Marine HCC | workday | `tmhcc` / wd108 / `External` | 119 | 0 |  |
| Cboe Europe | custom phenom | careers.cboe.com, US locale | 85 | 0 | Cboe Global Markets board. |
| Swiss Re | sitemap | SuccessFactors sitemap, URL pattern London/Luxembourg/Milan | 18 | 1 | Kept row: Legal Counsel, London. |
| Sky | workday | `sky` / wd3 / `sky_careers`, search legal | 3 | 0 |  |

### Manual

| Company | What was found | Difficulty |
|---|---|---|
| Zurich Insurance | zurich.com/careers answers only an Incapsula bot-challenge stub (212 bytes) to plain HTTP clients; careers host jobs.zurich.com gives a proxy 502 from here, so no feed was seen. | Blocked (Incapsula bot wall) |
| Generali | generali.com answers the careers and job-search paths with a malformed reply (duplicate Transfer-Encoding headers) or 404; the group portal gogenerali.com is a JavaScript app (see Generali Investments). Milan roles are posted there only. | JavaScript portal, no readable feed |
| Lombard International Assurance | lombardinternational.com serves an expired TLS certificate (verification not disabled); lombard-international.com resets the connection, so no job list was read. | Blocked (expired certificate) |
| Foyer | groupe.foyer.lu lists ~10 vacancy pages (/fr/jobs/postes-vacants/<id>) but they have no JSON-LD and every page carries the same og:title; the real title is only in an h1, so the sitemap adapter would need a title selector option. | Needs adapter work (title in h1) |
| Swiss Life (Luxembourg) | swisslife.com and swisslife.lu answer 403 to plain HTTP clients. | Blocked (403) |
| Euroclear | euroclear.com answers 403 (careers page and sitemap.xml). | Blocked (403) |
| Tradeweb | Careers page has no job list or ATS link; sitemap.xml has no job pages; no Greenhouse, Lever or SmartRecruiters board under the obvious slugs and no Workday site found. | No feed found |
| MarketAxess | Current-openings page renders its list client-side (no ATS link in the HTML); no Greenhouse, Lever or SmartRecruiters board under the obvious slugs; sitemap.xml has no job pages. | JavaScript listing, no readable feed |
| Bloomberg | bloomberg.com/company/careers and careers.bloomberg.com answer 403 to plain HTTP clients. | Blocked (403) |
| ABBL | The careers pages are advice for jobseekers in Luxembourg finance; no ABBL vacancies list or ATS link found. | No vacancies page |

Also: Allianz was already in the registry (Allianz Global Investors entry reads the whole group's Phenom site). AXA XL and Cardif Lux Vie were moved to the retry table of `backlog.md` (connection reset / proxy 502 from the sandbox).

## Added on 2026-12-28 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Moody's | sitemap | careers.moodys.com sitemap, URL pattern London/Milan/Luxembourg | 57 | 0 | Radancy/TMP site. |
| Eni | custom oracle | `fa-evkm-saasfaprod1` / site CX_1004 | 105 | 2 | Kept rows: Legal Counsel (London), Expert Assistenza Legale M&A (Milan). |
| Prysmian | workday | `prysmiangroup` / wd3 / `Careers`, search legal | 34 | 0 |  |
| Accenture | workday | `accenture` / wd103 / `AccentureCareers`, search legal | 1996 | 0 | Worldwide board; adapter read cap is 2000. |
| JLL | workday | `jll` / wd1 / `jllcareers`, search legal | 2000 | 0 | Worldwide board; adapter read cap is 2000. |
| Fitch Ratings | sitemap | careers.fitch.group sitemap, URL pattern London/Milan/Luxembourg | 35 | 0 | SuccessFactors. |
| Snam | sitemap | wd103.myworkdaysite.com/recruiting/snam/Carriere siteMap.xml | 61 | 0 | Workday via sitemap, mostly Milan area. |
| Italgas | sitemap | carriere.italgas.it sitemap, URL pattern Milano | 5 | 0 | SuccessFactors. |
| Pirelli | sitemap | jobs.pirelli.com sitemap, URL pattern Milan/Milano | 49 | 0 | SuccessFactors; Corporate Affairs internships exist but do not carry "legal" in the title. |

### Manual

| Company | What was found | Difficulty |
|---|---|---|
| A2A | Oracle HCM site hdeh.fa.em3.oraclecloud.com (CX_1) answers 403 "Blocked by WAF4SaaS" to the public REST API. | Blocked (WAF 403) |
| Microsoft | careers.microsoft.com redirects to the Eightfold site apply.careers.microsoft.com; its /api/pcsx/search JSON answers plain HTTP but needs a new adapter (single employer tonight), and its sitemap URLs carry no city or title. | Needs adapter work (Eightfold pcsx JSON) |
| Google | google.com/about/careers/applications is a JavaScript app (job data embedded in a 1 MB script payload, no JSON-LD or feed); no ATS host or sitemap of jobs found. | JavaScript portal, no readable feed |
| Meta | metacareers.com answers 400 to plain HTTP clients (including /sitemap.xml); jobs load through a GraphQL app. | Blocked (400) / JavaScript GraphQL app |
| Burberry | burberryplc.com answers 403 (careers page and sitemap.xml); careers.burberry.com gives no connection. | Blocked (403) |
| CBRE | careers.cbre.com answers an empty 202 bot challenge (also /sitemap.xml); www.cbre.com/careers answers 403. | Blocked (bot challenge) |
| Saipem | saipem.com/en/careers answers 403 and the join-our-company page has no ATS link or job list; sitemap.xml is a Drupal index of site pages only. | Blocked (403), no job list |
| Consob | Public-sector regulator: staff are hired through public competitions (concorsi) announced as PDFs on consob.it and applied for via the InPA portal; no job list or feed, and Consob is based in Rome with a Milan office. | No vacancies feed (concorsi via InPA) |

Also: RELX was already in the registry (LexisNexis entry). MSCI (careers.msci.com is an Algolia JS search and its iCIMS hosts give proxy 502), Plenitude (proxy 502) and Edison (TLS issuer error) were moved to the retry table of `backlog.md`. Eni and Pirelli-style Oracle/SuccessFactors boards are the same kinds as existing entries; Foyer-style and Eightfold pcsx JSON (Microsoft) would need adapter work.

## Added on 2026-12-29 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Prada | sitemap | jobs.1913group.com sitemap, URL pattern Milano/Milan/London | 52 | 0 | SuccessFactors; jobs.pradagroup.com redirects to the 1913 Group site. |
| EssilorLuxottica | sitemap (RSS) | careers.essilorluxottica.com/sitemap.xml (a Google-Jobs RSS feed) | 3787 | 0 | SuccessFactors; worldwide feed, one request. |
| Recordati | sitemap | careers.recordati.com sitemap, URL pattern Milano/Milan/London | 14 | 1 | SuccessFactors. Kept row: Intellectual Property Counsel, Milan. |
| Bracco | workday | `bracco` / wd103 / `BraccoCareers`, search legal | 19 | 0 | |
| Avolta | sitemap | careers.avoltaworld.com sitemap, all job URLs | 265 | 0 | SuccessFactors; no city in URLs, 150 pages read per run (the rest on the next run). |
| Webuild | sitemap | jobs.webuildgroup.com sitemap, URL pattern Milano/Milan/Rho/London | 40 | 0 | SuccessFactors. |
| Mondadori | oracle | `eizj.fa.em2.oraclecloud.com` / site CX | 8 | 0 | |
| Amplifon | oracle | `efuf.fa.em2.oraclecloud.com` / site CX_1 | 688 | 0 | Worldwide board. |
| Fastweb + Vodafone | workday | `swisscom` / wd103 / `FWVFJOBExternal`, search legal | 20 | 0 | Found via the Fastweb lavora-con-noi page. |

### Manual

| Company | What was found | Difficulty |
|---|---|---|
| Giorgio Armani | Careers links lead to a CareerPuck JS app (armani.careerpuck.com) and a SuccessFactors login page; careers.armani.com does not resolve. | JavaScript portal, no readable feed |
| Moncler | moncler.com careers page answers 403; group.moncler.com does not resolve. | Blocked (403) |
| Kering | careers.kering.com is Eightfold; sitemap 404; needs the pcsx JSON adapter (same as Microsoft). | Needs adapter work (Eightfold pcsx JSON) |
| LVMH | lvmh.com job-offers page is a JavaScript app, no ATS host; careers.lvmh.com gives proxy 502. | JavaScript portal, no readable feed |
| Campari Group | camparigroup.com answers 403. | Blocked (403) |
| MFE-MediaForEurope | SuccessFactors site lists only 4 Spanish jobs; Italian site renders no list. | No feed for Italy |
| RCS MediaGroup | No careers link on the home page; /lavora-con-noi/ is 404. | No careers page found |
| TIM | Application form only; no job list or ATS link; careers host does not resolve. | No vacancies list |
| WindTre | Radware bot-challenge redirect. | Blocked (bot challenge) |
| Banca d'Italia | Hires lawyers through public competitions (notices, online application); no feed. | No vacancies feed (concorsi) |

Also: Esselunga was moved to the retry table of `backlog.md` (no connection from the sandbox). The tier 1 to 5 queues and the wishlist were empty, so tier 6 took 19 rows and tier 7 one. Kering is the same Eightfold kind as Microsoft (manual since last night).

## Added on 2026-12-30 (evening routine)

| Company | ATS | Config | Postings | In scope | Notes |
|---|---|---|---|---|---|
| Deloitte UK | sitemap (listing pages) | apply.deloitte.co.uk Avature, keyword searches lawyer / solicitor / paralegal / counsel / legal | 58 | 13 | Title, city, service line and date read from the listing. Includes Deloitte Legal. |
| PwC UK | custom phenom | `jobs.pwc.co.uk`, en_gb / uk | 352 | 3 | Whole board read. Kept: Legal Tax Disputes Director, Legal Transformation - Manager, Litigation Manager. |
| Deloitte Luxembourg | sitemap | jobs.deloitte.lu sitemap, default location Luxembourg | 85 | 2 | SuccessFactors. |
| KPMG Luxembourg | sitemap | careers.kpmg.lu sitemap, default location Luxembourg | 66 | 2 | SuccessFactors. Kept: Corporate M&A Lawyer, Paralegal Assistant. |
| KPMG UK | sitemap (listing pages) | kpmgcareers.co.uk search/vacancies, ?searchText= keywords | 30 | 2 | Server-rendered search, 6 per page. Both kept rows say "Multiple locations", so the city stays empty. |
| SEA Aeroporti di Milano | sitemap | app.ncoreplat.com sitemap filtered to slug sea-milan-airports, default location Milan | 10 | 0 | Ncore recruiting platform; no legal vacancy tonight. |

### Manual

| Company | What was found | Difficulty |
|---|---|---|
| Coima | Work-with-us pages with an HR e-mail and an "Open positions" link; no ATS host in the source, no sitemap. | No readable feed |
| Camera Arbitrale di Milano | WordPress content page: stage instructions (PDF) and one non-legal collaboration call; no job list. | No vacancies feed |
| Assogestioni | No careers page found (likely paths 404, sitemaps list none). | No careers page found |
| PwC Luxembourg | pwc.lu and pwc.com/lu answer 403 on every path; job hosts do not resolve. | Blocked (403) |

Also: the tier 1 to 5 queues and the wishlist were empty, so only the 10 rows left in tiers 6 and 7 were processed. Non-legal titles kept by the classifier: Deloitte UK "Director, Legal Sector Strategy", "Assistant Director, Legal Strategy", "Manager, Contracting Operations, Deloitte Legal", "Manager, Legal Management Consulting"; PwC UK "Litigation Manager" (arguable). No new adapter was needed.
