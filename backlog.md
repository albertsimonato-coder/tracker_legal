# Legal Radar employer backlog

The queue the evening routine works through: 500 employers that hire for legal roles in
London, Luxembourg or Milan and are not in the tracker yet. Every evening the routine takes 20
rows (after any rows you left in `wishlist.md`), finds each employer's careers portal, adds it
to `companies.yaml`, scans it once, and moves the row to the "Processed" table at the bottom.

The 20 are spread over the tiers so that every city moves forward each evening: 8 from tier 1,
4 from tier 2, 3 from tier 3, 2 from tier 4 and 1 each from tiers 5, 6 and 7, always the first
rows of the tier. When a tier is empty its share goes to the first tier that still has rows.

You can edit this file freely: add rows, delete rows you do not want, reorder, or move a row to
the top of its tier to get it added tonight. `wishlist.md` still works and is always processed
first.

Columns: **Company** as you would say it; **Group** `law_firm` for a law firm (there "Associate"
or "Trainee" counts as a legal role), otherwise one of `bank`, `boutique`, `asset_manager`,
`commodities`, `exchange`, `prop_trading`, `advisory`, `corporate`; **Priority** `1` = scanned
daily, `2` = Mondays; **Hint** an optional careers URL or note. Leave a row's Hint empty to let
the routine find the portal.

The list was drawn up from general knowledge of the three markets on 2026-12-08, not from a
ranking: a firm may have merged, changed name or closed an office since. The routine records
what it actually finds.

## Tier 1: London law firms

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 2: Luxembourg law firms

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 3: Milan law firms

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 4: corporate services, fund administration, custody, legal services

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 5: in-house legal teams in financial services

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 6: in-house legal teams at corporates

| Company | Group | Priority | Hint |
|---|---|---|---|

## Tier 7: regulators, institutions, Big Four legal arms

| Company | Group | Priority | Hint |
|---|---|---|---|

## Retry from another network

Rows whose site could not be reached from the sandbox (connection reset, proxy error). They say nothing about the employer.

| Company | Group | Priority | Date | What failed |
|---|---|---|---|---|
| Bonn & Schmitt | law_firm | 1 | 2026-12-08 | bonnschmitt.net (found via Chambers) resets the TLS connection on every attempt; no careers page seen |
| Zeidler Legal Services | law_firm | 1 | 2026-12-09 | zeidlerlegalservices.com: TLS handshake failure on every attempt; no page seen |
| Thewes & Reuter | law_firm | 1 | 2026-12-09 | thewes-reuter.lu resets the connection on every attempt; a barreau.lu notice gives carrieres@ address only |
| Greco Vitali Associati | law_firm | 1 | 2026-12-09 | grecovitali.com: proxy 502 on every attempt |
| Government Legal Department | corporate | 2 | 2026-12-09 | tmpuk.avature.net (Avature portal linked from gov.uk) gives proxy 502; gov.uk page itself has no list |
| Pavia e Ansaldo | law_firm | 1 | 2026-12-10 | connection reset by peer on every request (paviaeansaldo.it) |
| Serious Fraud Office | corporate | 2 | 2026-12-10 | TLS handshake failure (sfo.gov.uk) |
| LEXELLENT | law_firm | 1 | 2026-12-15 | lexellent.com redirects to a /lander page; lexellent.it resets the connection on the home page |
| Rakuten Europe | corporate | 2 | 2026-12-15 | rakuten.lu and rakuten-europe.com give proxy 502 on every attempt |
| Dickson Minto | law_firm | 1 | 2026-12-18 | dickson-minto.com: proxy 502 (CONNECT tunnel failed) on every attempt |
| Lawrence Stephens | law_firm | 1 | 2026-12-18 | lawrencestephens.com: server disconnects without a reply on every attempt |
| 5Lex | law_firm | 1 | 2026-12-18 | 5lex.it: TLS 'unable to get local issuer certificate' from the sandbox |
| Belvedere Inzaghi & Partners (BIP) | law_firm | 1 | 2026-12-19 | bip-legal.com resets the connection on every attempt (also www and the old studiolegalebelvedere.com address) |
| CPI Property Group | corporate | 2 | 2026-12-19 | cpipg.com resets the connection on every attempt |
| Goodman Derrick | law_firm | 1 | 2026-12-20 | goodmanderrick.co.uk resets the connection on every attempt (retried over a minute) |
| Giliberti Triscornia e Associati | law_firm | 1 | 2026-12-20 | giliberti-triscornia.it: proxy 502 on every attempt (also without www) |
| Ughi e Nunziante | law_firm | 1 | 2026-12-21 | ughi-nunziante.it: proxy 502 on every attempt (retried over several minutes) |
| PAI Partners | asset_manager | 2 | 2026-12-21 | pai-partners.com resets the connection on every attempt (also /careers/) |
| Rucellai & Raffaelli | law_firm | 1 | 2026-12-22 | rucellai-raffaelli.it: proxy 502 on every attempt |
| Negri-Clementi | law_firm | 1 | 2026-12-22 | negri-clementi.it resets the connection on every attempt |
| Mondini Bonora Ginevra | law_firm | 1 | 2026-12-22 | mondinibonoraginevra.it: proxy 502 on every attempt |
| CBA Studio Legale e Tributario | law_firm | 1 | 2026-12-22 | cbalex.com: server disconnects without a reply on every attempt |
| Gim Legal | law_firm | 1 | 2026-12-22 | gimlegal.com: server disconnects without a reply on every attempt |
| Loconte & Partners | law_firm | 1 | 2026-12-22 | loconte.it: TLS handshake failure on every attempt |
| Columbia Threadneedle | asset_manager | 2 | 2026-12-24 | jobs.ameriprise.com (careers portal) gives no connection from the sandbox on every attempt; columbiathreadneedle.com itself has no careers page |
| AXA Investment Managers | asset_manager | 2 | 2026-12-24 | careers.axa-im.com: proxy 502 on every attempt over several minutes; axa-im.com now redirects to bnpparibas-am.com (BNP Paribas AM) |
| AXA XL | corporate | 2 | 2026-12-27 | careers.axa.com resets the connection and axaxl.com/careers answers 404; no job list seen |
| Cardif Lux Vie | corporate | 2 | 2026-12-27 | cardif.lu gives proxy 502 on every attempt; cardifluxvie.lu has no careers link |
| MSCI | corporate | 2 | 2026-12-28 | careers.msci.com is a JavaScript (Algolia) search; its iCIMS hosts (globalcareers-msci.icims.com etc.) give proxy 502 on every attempt |
| Plenitude | corporate | 2 | 2026-12-28 | plenitude.com and careers.plenitude.com give proxy 502 on every attempt |
| Edison | corporate | 2 | 2026-12-28 | edison.it and edison.join-us.it fail with TLS 'unable to get local issuer certificate' from the sandbox |
| Esselunga | corporate | 2 | 2026-12-29 | esselunga.it (and /it-it/lavora-con-noi.html) gives no connection / proxy failure on every attempt |

## Processed

Rows the routine has handled. "live" means the source is scanned; "manual" means the entry
exists in `companies.yaml` but no feed could be read (with the reason), and "already in
registry" means it was there before.

| Company | Added on | Result |
|---|---|---|
| Addleshaw Goddard | 2026-12-08 | live (sitemap, 60 postings, 13 in scope) |
| Eversheds Sutherland | 2026-12-08 | live (sitemap / SuccessFactors, 52 postings, 9 in scope) |
| Pinsent Masons | 2026-12-08 | live (custom oracle, 49 postings, 7 in scope) |
| Bird & Bird | 2026-12-08 | live (sitemap over the cvMail board, 19 postings, 10 in scope) |
| Taylor Wessing | 2026-12-08 | live as Winston Taylor, the UK firm's new name (sitemap / SuccessFactors, 13 postings, 5 in scope) |
| Osborne Clarke | 2026-12-08 | manual (Eploy portal: job pages give the London head office as location for every role, listing pages by postback) |
| Stephenson Harwood | 2026-12-08 | live (sitemap over the iCIMS hub, 31 postings, 5 in scope) |
| Charles Russell Speechlys | 2026-12-08 | manual (site answers 403 to plain HTTP clients) |
| AKD | 2026-12-08 | live (sitemap + Recruitee JSON, 21 postings, 2 in scope) |
| Van Campen Liem | 2026-12-08 | live (sitemap listing, 7 postings, 1 in scope) |
| Molitor Avocats à la Cour | 2026-12-08 | live (sitemap index page, 3 postings, 3 in scope) |
| Kleyr Grasso | 2026-12-08 | manual (openings are blocks on one page, no per-job URL or feed) |
| Grimaldi Alliance | 2026-12-08 | manual (expired TLS certificate on grimaldialliance.com, grimaldilex.com timed out) |
| Pirola Pennuto Zei & Associati | 2026-12-08 | live (sitemap listing, 31 postings, 9 in scope) |
| Carnelutti Law Firm | 2026-12-08 | manual (no job list, application form and e-mail only) |
| CSC (formerly Intertrust) | 2026-12-08 | live as CSC (custom oracle, 194 postings, 3 in scope) |
| Waystone | 2026-12-08 | live (custom bamboohr, 72 postings, 4 in scope) |
| CVC Capital Partners | 2026-12-08 | manual (no job list or ATS on cvc.com) |
| Amazon | 2026-12-08 | manual (JSON search endpoint only, no adapter reads it) |
| Financial Conduct Authority | 2026-12-08 | live (workday, 12 postings, 0 in scope) |
| Winston & Strawn | 2026-12-08 | already in registry (Winston Taylor, the firm formed with Taylor Wessing's UK offices) |
| Fieldfisher | 2026-12-08 | manual (fieldfisher.com answers 403 to plain HTTP clients) |
| Mishcon de Reya | 2026-12-08 | live (sitemap over the cvMail board, 42 postings, 15 in scope) |
| Bryan Cave Leighton Paisner (BCLP) | 2026-12-08 | manual (viRecruit portal, rows are postbacks without job URLs) |
| Mayer Brown | 2026-12-08 | live (sitemap over the iCIMS board, 53 postings, 4 in scope) |
| Reed Smith | 2026-12-08 | manual (careers.reedsmith.com answers an empty 202 bot challenge) |
| Jones Day | 2026-12-08 | manual (no job list or ATS link in the served pages) |
| Squire Patton Boggs | 2026-12-08 | live (sitemap over the cvMail board, 30 postings, 0 in scope) |
| Sidley Austin | 2026-12-08 | live (workday, 12 postings, 1 in scope) |
| DSM Avocats à la Cour | 2026-12-08 | manual (TLS certificate chain does not verify) |
| Wildgen | 2026-12-08 | manual (site unreachable: connection reset / proxy 502) |
| Luther (Luxembourg) | 2026-12-08 | manual (German job portal, listing answers 401) |
| GSK Stockmann (Luxembourg) | 2026-12-08 | manual (no careers page or job list found) |
| LCA Studio Legale | 2026-12-08 | manual (spontaneous-application form only) |
| Orsingher Ortu | 2026-12-08 | manual (server closes connections: HTTP/2 error, empty reply) |
| Portolano Cavallo | 2026-12-08 | manual (no job list, form only) |
| Carne Group | 2026-12-08 | manual (JavaScript-only careers page) |
| FundRock | 2026-12-08 | already in registry (careers page lists Apex Group's vacancies; covered by the Apex Group entry) |
| Universal Investment Luxembourg | 2026-12-08 | manual (no job portal found without a browser) |
| EQT | 2026-12-08 | live (greenhouse board eqtpartners, 18 postings, 0 in scope) |
| ArcelorMittal | 2026-12-08 | manual (corporate.arcelormittal.com answers 403) |
| Bank of England | 2026-12-08 | live (custom oracle, 17 postings, 0 in scope) |
| Weil, Gotshal & Manges | 2026-12-08 | manual (London Workday site weillondon is empty today and its sitemap matches nothing; entered as Weil Gotshal & Manges) |
| Simpson Thacher & Bartlett | 2026-12-08 | live (workday stblaw/wd1/careers, 58 postings, 0 in scope: all US) |
| Sullivan & Cromwell | 2026-12-08 | manual (Flo Recruit JavaScript app, API needs a session) |
| Davis Polk & Wardwell | 2026-12-08 | manual (davispolk.com answers 403) |
| Cleary Gottlieb Steen & Hamilton | 2026-12-08 | manual (no job list or ATS, applications by e-mail) |
| Debevoise & Plimpton | 2026-12-08 | manual (viRecruit self-apply form, no job list) |
| Paul, Weiss | 2026-12-08 | manual (Flo Recruit app plus Taleo career section loaded by POST) |
| Milbank | 2026-12-08 | manual (AllHires page lists only vacation-scheme deadlines, no job URLs) |
| Brucher Thieltgen & Partners | 2026-12-08 | live (sitemap listing over btplawyers.lu/en/join-us, 4 postings, 4 in scope) |
| Elvinger Dessoy Marx | 2026-12-08 | already in registry (no firm of this name found; most likely Elvinger Hoss Prussen, which is in the registry) |
| CASTEGNARO-Ius Laboris Luxembourg | 2026-12-08 | manual (text-only career page, one static vacancy page, no list) |
| Vandenbulke | 2026-12-08 | manual (vdblaw.com careers page has no vacancies or ATS) |
| Giovannelli e Associati | 2026-12-08 | manual (e-mail applications only) |
| Molinari Agostinelli | 2026-12-08 | manual (e-mail applications only) |
| Cappelli RCCD | 2026-12-08 | manual (spontaneous application form only) |
| Gen II Fund Services | 2026-12-08 | manual (UKG Pro Recruiting job board, needs a custom adapter) |
| Trustmoore | 2026-12-08 | live (sitemap over the Teamtailor board, 14 postings, 1 in scope) |
| Permira | 2026-12-08 | live (greenhouse permiraexternalprivate, 8 postings, 0 in scope) |
| SES | 2026-12-08 | live (sitemap / SuccessFactors, 56 postings read, 0 in scope: Betzdorf is not mapped to Luxembourg) |
| Competition and Markets Authority | 2026-12-08 | manual (Civil Service Jobs, session-based search) |
| Ropes & Gray | 2026-12-09 | live (sitemap over the iCIMS board, 43 postings, 0 in scope) |
| Gibson Dunn | 2026-12-09 | manual (viRecruit self-apply grid, no job URLs) |
| Dechert | 2026-12-09 | manual (no job list; business roles on viRecruit postback grids) |
| Goodwin | 2026-12-09 | live (workday goodwinprocter, 34 postings, 0 in scope) |
| Proskauer | 2026-12-09 | live (custom oracle, 28 postings, 0 in scope) |
| Willkie Farr & Gallagher | 2026-12-09 | manual (no vacancy list, e-mail applications) |
| Paul Hastings | 2026-12-09 | manual (site answers 429 to plain clients) |
| Akin | 2026-12-09 | manual (site answers 403 to plain clients) |
| CMS Luxembourg | 2026-12-09 | live (sitemap over the vacancy index page, 10 postings, 9 in scope) |
| Collin Maréchal (CM Law) | 2026-12-09 | manual (spontaneous-application form only) |
| Gitti and Partners | 2026-12-09 | manual (no careers page, e-mail applications) |
| Russo De Rosa Associati | 2026-12-09 | manual (no careers page, e-mail applications) |
| Zedra | 2026-12-09 | live as ZEDRA (sitemap over careers-sitemap.xml, 5 postings, 0 in scope) |
| Hawksford | 2026-12-09 | live (sitemap over the vacancy index page, 33 postings, 0 in scope) |
| Apax Partners | 2026-12-09 | live (lever apax, board empty today, 0 postings) |
| RTL Group | 2026-12-09 | live (sitemap over the Bertelsmann SuccessFactors site, 5 postings, 0 in scope) |
| King & Spalding | 2026-12-10 | live (workday, 34 postings, 1 in scope) |
| Cooley | 2026-12-10 | manual (Candid ATS single-page app) |
| Orrick | 2026-12-10 | live (sitemap, 82 postings, 1 in scope) |
| Covington & Burling | 2026-12-10 | manual (Candid ATS single-page app) |
| Morrison Foerster | 2026-12-10 | manual (JavaScript site, no job list) |
| McDermott Will & Schulte | 2026-12-10 | live (workday, 46 postings, 1 in scope) |
| Fried Frank | 2026-12-10 | manual (Flo Recruit links only) |
| Cadwalader, Wickersham & Taft | 2026-12-10 | already in registry (merged into Hogan Lovells Cadwalader, entered as Hogan Lovells) |
| Cravath, Swaine & Moore | 2026-12-10 | manual (no vacancies listed, e-mail applications) |
| Schiltz & Schiltz | 2026-12-10 | manual (no careers page) |
| Lutgen + Associés | 2026-12-10 | manual (no careers page) |
| Kaufhold & Réveillaud | 2026-12-10 | manual (no careers page) |
| Turk & Prum | 2026-12-10 | manual (no careers page) |
| CMS Italy (Adonnino Ascoli & Cavasola Scamoni) | 2026-12-10 | manual (cms.law/en/ita lists no vacancies) |
| Deloitte Legal Italy | 2026-12-10 | manual (Avature listing without location) |
| Saltgate | 2026-12-10 | manual (no vacancy list) |
| Suntera Global | 2026-12-10 | manual (HiBob JavaScript app) |
| Cinven | 2026-12-10 | live (sitemap on Pinpoint, 1 posting, 0 in scope) |
| Ferrero | 2026-12-10 | manual (SuccessFactors JavaScript search) |
| K&L Gates | 2026-12-11 | manual (Yello JavaScript job board, no sitemap) |
| Greenberg Traurig | 2026-12-11 | live (workday, 275 read, 6 kept) |
| Morgan Lewis | 2026-12-11 | live (workday, 50 read, 0 in scope today) |
| Clyde & Co | 2026-12-11 | manual (careers.clydeco.com 403 Cloudflare challenge) |
| Gowling WLG | 2026-12-11 | live (Oracle HCM, 25 read, 2 kept) |
| Watson Farley & Williams | 2026-12-11 | manual (WordPress API has no office field) |
| HFW (Holman Fenwick Willan) | 2026-12-11 | manual (403 on every page) |
| Withers | 2026-12-11 | manual (office only in listing line) |
| Chevalier & Sciales | 2026-12-11 | manual (site unreachable, no careers page) |
| Felten & Associés | 2026-12-11 | manual (no careers page, Bar notices) |
| Bonnard Lawson (Luxembourg) | 2026-12-11 | manual (e-mail only, no vacancy list) |
| Lex Thielen & Associés | 2026-12-11 | manual (no careers page) |
| PwC TLS Avvocati e Commercialisti | 2026-12-11 | manual (403 on pwc.com/it) |
| EY Studio Legale Tributario | 2026-12-11 | live (careers.ey.com sitemap, 8 read, 3 kept) |
| KPMG Studio Associato | 2026-12-11 | live (careers.kpmg.it sitemap, 6 read, 3 kept) |
| Belasko | 2026-12-11 | manual (all vacancies inline on one page) |
| Praxis | 2026-12-11 | manual (Teamtailor widget, no adapter) |
| BC Partners | 2026-12-11 | manual (no careers page) |
| Millicom | 2026-12-11 | manual (JavaScript page; Workday site name not found) |
| Financial Ombudsman Service | 2026-12-11 | live (workday, 8 read, 0 in scope today) |
| Burges Salmon | 2026-12-12 | manual (no office on job pages) |
| Bristows | 2026-12-12 | manual (AllHires, 403) |
| Farrer & Co | 2026-12-12 | manual (403) |
| Forsters | 2026-12-12 | live (sitemap, 7 postings, 5 in scope) |
| Howard Kennedy | 2026-12-12 | live (sitemap on Tribepad list, 4 postings, 0 in scope) |
| Lewis Silkin | 2026-12-12 | manual (AllHires) |
| RPC | 2026-12-12 | manual (bot challenge) |
| DAC Beachcroft | 2026-12-12 | manual (no city in postings) |
| Linari Law | 2026-12-12 | manual (no careers page) |
| Unalome Legal | 2026-12-12 | manual (no careers page) |
| Strelia (Luxembourg) | 2026-12-12 | manual (no vacancy list) |
| Tiberghien Luxembourg | 2026-12-12 | manual (403) |
| Andersen Italy | 2026-12-12 | manual (no Italian feed) |
| Maisto e Associati | 2026-12-12 | manual (spontaneous applications only) |
| Di Tanno Associati | 2026-12-12 | manual (spontaneous applications only) |
| Equiom | 2026-12-12 | manual (Teamtailor RSS without city) |
| Stonehage Fleming | 2026-12-12 | live as Corient (Workday, 123 postings, 0 in scope) |
| Bridgepoint | 2026-12-12 | manual (JavaScript challenge) |
| Eurofins | 2026-12-12 | live (SmartRecruiters, 2723 postings, 0 in scope) |
| Ofcom | 2026-12-12 | live (Workday, 10 postings, 0 in scope) |
| Kennedys | 2026-12-13 | manual (AWS WAF 202 challenge) |
| DWF | 2026-12-13 | live (iCIMS Jibe, 113 read, 11 kept) |
| Womble Bond Dickinson | 2026-12-13 | manual (AWS WAF 202 challenge) |
| Shoosmiths | 2026-12-13 | manual (406 on every request) |
| Irwin Mitchell | 2026-12-13 | manual (AWS WAF 202 challenge) |
| TLT | 2026-12-13 | live (sitemap on apply.tlt.com, 50 read, 13 kept) |
| Trowers & Hamlins | 2026-12-13 | live (Pinpoint sitemap, 30 read, 5 kept) |
| Penningtons Manches Cooper | 2026-12-13 | manual (iCIMS job pages need ?in_iframe=1) |
| Wedlake Bell | 2026-12-13 | live (Teamtailor sitemap, 5 read, 3 kept) |
| Russell-Cooke | 2026-12-13 | live (Talos 360 sitemap, 9 read, 5 kept) |
| Kingsley Napley | 2026-12-13 | live (sitemap with index page, 15 read, 3 kept) |
| ATOZ Tax Advisers | 2026-12-13 | live (sitemap with index page, 7 read, 5 kept) |
| Facchini Rossi Michelutti | 2026-12-13 | manual (CV page only) |
| Biscozzi Nobili Piazza | 2026-12-13 | manual (renamed Biscozzi Nobili & Partners; CV form only) |
| Tremonti Romagnoli Piccardi e Associati | 2026-12-13 | manual (no careers page) |
| Amicorp | 2026-12-13 | manual (no structured city on job pages) |
| Computershare | 2026-12-13 | live (Oracle HCM, 89 read, 1 kept) |
| ICG (Intermediate Capital Group) | 2026-12-13 | live (workday, 15 read, 0 in scope today) |
| Aperam | 2026-12-13 | live (Oracle HCM, 47 read, 0 in scope today) |
| Ofgem | 2026-12-13 | manual (Civil Service Jobs search portal) |
| Fladgate | 2026-12-14 | live (sitemap index page, 10 postings, 5 in scope) |
| Harbottle & Lewis | 2026-12-14 | manual (site answers 403 to plain HTTP clients) |
| Bates Wells | 2026-12-14 | live (sitemap over Pinpoint, 5 postings, 3 in scope) |
| Boodle Hatfield | 2026-12-14 | manual (AllHires portal, no adapter) |
| Baker Botts | 2026-12-14 | live (custom virecruit, 14 postings read, 0 in scope: US offices only today) |
| Vinson & Elkins | 2026-12-14 | manual (viRecruit portal behind a Cloudflare challenge) |
| Arnold & Porter | 2026-12-14 | manual (client-side list, sitemap 403) |
| Faegre Drinker | 2026-12-14 | live (custom virecruit, 22 postings read, 0 in scope: US offices only today) |
| Katten | 2026-12-14 | manual (Flo Recruit JavaScript app) |
| Haynes Boone | 2026-12-14 | manual (viRecruit portal shows no list) |
| Duane Morris | 2026-12-14 | live (custom virecruit, 31 postings read, 0 in scope: no London office roles today) |
| Crowell & Moring | 2026-12-14 | manual (site answers 403) |
| RP Legal & Tax | 2026-12-14 | manual (JavaScript-only recruitment page) |
| Rödl & Partner Italy | 2026-12-14 | live (sitemap / SuccessFactors, 7 postings, 3 in scope) |
| Toffoletto De Luca Tamajo | 2026-12-14 | manual (CV by e-mail only) |
| Equiniti | 2026-12-14 | live (workday, 74 postings, 2 in scope) |
| Prism Cosec | 2026-12-14 | manual (expired TLS certificate) |
| 3i | 2026-12-14 | live (workday Intern_Career, 5 postings, 0 in scope) |
| Tenaris | 2026-12-14 | live (sitemap / SuccessFactors, 234 postings, 0 in scope) |
| EBRD | 2026-12-14 | live (sitemap.xml is an RSS feed, 24 postings, 1 in scope) |
| Steptoe | 2026-12-15 | manual (no ATS; static page says no open positions) |
| Wilson Sonsini | 2026-12-15 | live (sitemap, London office page, 3 postings, 1 in scope) |
| Bracewell | 2026-12-15 | live (virecruit, 0 London/Luxembourg/Milan postings today) |
| Curtis, Mallet-Prevost, Colt & Mosle | 2026-12-15 | manual (Micron Lawcruit portal rejects plain clients) |
| Brown Rudnick | 2026-12-15 | live (virecruit, 2 postings, 2 in scope) |
| McGuireWoods | 2026-12-15 | live (sitemap / iCIMS, 1 posting, 0 in scope) |
| Holland & Knight | 2026-12-15 | live (workday Holland_Knight_Legal_External_Career_Site, 46 postings, 0 in scope) |
| Sheppard Mullin | 2026-12-15 | manual (Vercel bot challenge, 429) |
| Dorsey & Whitney | 2026-12-15 | live (virecruit, 43 postings on board, 0 in the three cities) |
| WilmerHale | 2026-12-15 | manual (Micron Lawcruit portal rejects plain clients) |
| Hunton Andrews Kurth | 2026-12-15 | manual (UltiPro JSON search, adapter needed) |
| Pillsbury | 2026-12-15 | manual (Incapsula bot challenge) |
| Trifirò & Partners | 2026-12-15 | manual (careers page has no vacancy list) |
| Ichino Brugnatelli e Associati | 2026-12-15 | manual (no careers page; connection dropped on /careers) |
| Law Debenture | 2026-12-15 | live (bamboohr, 15 postings, 0 in scope) |
| Wilmington Trust | 2026-12-15 | live (workday WTExternal, 69 postings, 0 in scope) |
| KKR | 2026-12-15 | live (greenhouse stage, 123 postings, 0 in scope) |
| Intelsat | 2026-12-15 | already in registry (as SES) |
| CSSF | 2026-12-15 | live (sitemap, 39 postings, 7 in scope) |
| Troutman Pepper Locke | 2026-12-16 | manual (viRecruit portal gives no office per role) |
| Cahill Gordon & Reindel | 2026-12-16 | manual (Flo Recruit JavaScript app) |
| Alston & Bird | 2026-12-16 | live (workday, 28 postings, 0 in scope) |
| Mintz | 2026-12-16 | manual (viRecruit portal answers HTTP 500) |
| Quinn Emanuel | 2026-12-16 | manual (no vacancy list) |
| Walkers | 2026-12-16 | live (sitemap, 11 postings, 3 in scope) |
| Carey Olsen | 2026-12-16 | manual (no office per vacancy) |
| Mourant | 2026-12-16 | live (workday, 28 postings, 0 in scope) |
| Harneys | 2026-12-16 | manual (Salesforce postback pagination) |
| Appleby | 2026-12-16 | manual (HTTP 403) |
| Conyers | 2026-12-16 | manual (PDF ads only) |
| Bedell Cristin | 2026-12-16 | live (sitemap / Pinpoint, 13 postings, 0 in scope) |
| Trevisan & Cuonzo | 2026-12-16 | manual (text-only careers page) |
| La Scala Società tra Avvocati | 2026-12-16 | manual (text-only careers page) |
| LS Lexjus Sinacta | 2026-12-16 | manual (text-only careers page) |
| GLAS (Global Loan Agency Services) | 2026-12-16 | live (sitemap / Pinpoint, 26 postings, 1 in scope) |
| Northern Trust | 2026-12-16 | live (workday, 609 postings, 1 in scope) |
| Advent International | 2026-12-16 | live (workday, board empty today) |
| Samsonite | 2026-12-16 | live (custom oracle, 203 postings, 0 in scope) |
| Court of Justice of the European Union | 2026-12-16 | manual (EU CV Online) |
| Collas Crill | 2026-12-17 | live (sitemap / Pinpoint, 15 postings, 0 in scope) |
| Collyer Bristow | 2026-12-17 | live (sitemap, 1 posting, 1 in scope) |
| Payne Hicks Beach | 2026-12-17 | live (sitemap, 2 postings, 1 in scope) |
| Wiggin | 2026-12-17 | manual (cvMail job board) |
| Sheridans | 2026-12-17 | manual (Networx portal loaded by JavaScript, no vacancy list) |
| Druces | 2026-12-17 | manual (no vacancies listed, static page) |
| Edwin Coe | 2026-12-17 | manual (Cloudflare 403) |
| Keystone Law | 2026-12-17 | live (sitemap, 13 postings, 11 in scope) |
| gunnercooke | 2026-12-17 | manual (no vacancy list) |
| Hill Dickinson | 2026-12-17 | manual (office not readable from job pages) |
| Weightmans | 2026-12-17 | manual (no office per vacancy) |
| Browne Jacobson | 2026-12-17 | manual (portal disallows crawlers, JavaScript) |
| Legalitax | 2026-12-17 | already in registry (now RP Legal & Tax) |
| Tonucci & Partners | 2026-12-17 | manual (text-only recruiting page) |
| Lexia | 2026-12-17 | manual (LinkedIn post only) |
| Zitiello Associati | 2026-12-17 | already in registry (integrated into ADVANT Nctm on 2024-07-01) |
| Annunziata & Conso | 2026-12-17 | manual (e-mail applications only) |
| State Street | 2026-12-17 | live (workday, 940 postings, 0 in scope) |
| BNY | 2026-12-17 | live (custom oracle, 1084 postings, 0 in scope) |
| TPG | 2026-12-17 | live (greenhouse, 10 postings, 0 in scope) |
| Shurgard | 2026-12-17 | live (sitemap, UK list, 3 postings, 0 in scope) |
| European Court of Auditors | 2026-12-17 | manual (Gestmax portal, no open positions) |
| Mills & Reeve | 2026-12-18 | manual (Eploy portal, 202 bot challenge) |
| Freeths | 2026-12-18 | live (workday wd107, 57 postings, 2 in scope) |
| Shepherd and Wedderburn | 2026-12-18 | manual (Incapsula bot wall) |
| Michelmores | 2026-12-18 | manual (Candid JSON API, needs adapter) |
| Marriott Harrison | 2026-12-18 | manual (no vacancy list) |
| Spencer West | 2026-12-18 | manual (lateral/consultant pages only) |
| Fox Williams | 2026-12-18 | manual (HiBob JSON API, needs adapter) |
| Blake Morgan | 2026-12-18 | live (sitemap, Eploy live-jobs.xml, 12 postings, 0 in scope: no London role today) |
| Birketts | 2026-12-18 | manual (403) |
| Winckworth Sherwood | 2026-12-18 | live (workable, 1 posting, 1 in scope) |
| Atrigna & Partners | 2026-12-18 | manual (no careers page) |
| Fivers Studio Legale e Tributario | 2026-12-18 | manual (spontaneous applications only) |
| Brown Brothers Harriman | 2026-12-18 | manual (Workday host answers 429, site name not found) |
| CACEIS | 2026-12-18 | manual (group portal in maintenance) |
| Bain Capital | 2026-12-18 | live (workday, 27 postings, 0 in scope) |
| Aroundtown | 2026-12-18 | manual (AJAX list, no sitemap) |
| European Stability Mechanism | 2026-12-18 | live (custom oracle, 4 postings, 1 in scope) |
| Devonshires | 2026-12-19 | live (sitemap over the firm's vacancies sitemap, 24 postings, 18 in scope) |
| Bevan Brittan | 2026-12-19 | manual (candidats.io JavaScript app plus unsupported cvMail board) |
| Gateley | 2026-12-19 | manual (Eploy portal: office appears only in the page title, no location the sitemap adapter can read) |
| Knights | 2026-12-19 | manual (four generic role pages, no vacancy list) |
| Seddons GSC | 2026-12-19 | manual (CV form only, no vacancy list) |
| Teacher Stern | 2026-12-19 | manual (site answers 403 to plain HTTP clients) |
| Joelson | 2026-12-19 | live (sitemap over the Teamtailor board, 3 postings, 3 in scope) |
| Cripps | 2026-12-19 | manual (Dayforce candidate portal, JavaScript app) |
| Stewarts | 2026-12-19 | manual (vacancy sub-pages list nothing, no ATS) |
| Signature Litigation | 2026-12-19 | manual (Personio feed holds only four general applications) |
| Enyo Law | 2026-12-19 | manual (e-mail applications, placeholder vacancy block) |
| Maurice Turnor Gardner | 2026-12-19 | manual (site answers 403 to plain HTTP clients) |
| Galbiati Sacchi e Associati | 2026-12-19 | manual (spontaneous-application form only) |
| Caiazzo Donnini Pappalardo & Associati (CDP) | 2026-12-19 | manual (no careers page; the partners moved to other firms in 2025) |
| Banque Internationale à Luxembourg (BIL) | 2026-12-19 | live (sitemap over stayforacareer.com, 64 postings, 0 in scope) |
| Spuerkeess (BCEE) | 2026-12-19 | manual (Cornerstone OnDemand JavaScript site, API needs a session) |
| Warburg Pincus | 2026-12-19 | manual (Cloudflare challenge, 403) |
| European Public Prosecutor's Office | 2026-12-19 | live (sitemap over the vacancy list, 2 postings, 0 in scope) |
| Simkins | 2026-12-20 | manual (no vacancy list or ATS, e-mail only) |
| Ashfords | 2026-12-20 | manual (CIPHR iRecruit portal answers HTTP 500) |
| RWK Goodman | 2026-12-20 | manual (AllHires React app, no readable list) |
| HCR Law (Harrison Clark Rickerbys) | 2026-12-20 | manual (Eploy feed, offices only in a tag so rows could not be placed) |
| Broadfield | 2026-12-20 | manual (AllHires React app; broadfieldlaw.com) |
| Lee & Thompson | 2026-12-20 | live (sitemap, 1 posting, 1 in scope) |
| Simons Muirhead Burton | 2026-12-20 | manual (smb.london answers 403 Access Denied) |
| Gide Loyrette Nouel | 2026-12-20 | manual (no ATS or vacancy list) |
| Cuatrecasas | 2026-12-20 | manual (Cornerstone OnDemand, session token needed) |
| Garrigues | 2026-12-20 | live (workday, 44 postings, 0 in scope) |
| Uría Menéndez | 2026-12-20 | live (workday, 8 postings, 0 in scope) |
| Cocuzza & Associati | 2026-12-20 | manual (spontaneous-application form only) |
| De Berti Jacchia Franchini Forlani | 2026-12-20 | manual (e-mail applications only) |
| Quintet Private Bank | 2026-12-20 | live (sitemap over SuccessFactors, 16 postings, 0 in scope) |
| Banque Raiffeisen | 2026-12-20 | live (sitemap listing, 19 postings, 0 in scope) |
| Hg | 2026-12-20 | manual (no careers page) |
| Subsea 7 | 2026-12-20 | live (sitemap over SuccessFactors, 2 postings, 0 in scope) |
| European Parliament (Luxembourg secretariat) | 2026-12-20 | manual (Gestmax traineeship portal, no offers outside May/October) |
| De Brauw Blackstone Westbroek | 2026-12-21 | live (sitemap over the vacancies page, 12 postings, 0 in scope) |
| Houthoff | 2026-12-21 | live (sitemap, 22 postings, 0 in scope) |
| Noerr | 2026-12-21 | live (workday, 67 postings, 0 in scope) |
| Hengeler Mueller | 2026-12-21 | live (workday, 64 postings, 0 in scope) |
| Arthur Cox | 2026-12-21 | live (sitemap over Pinpoint, 13 postings, 0 in scope) |
| A&L Goodbody | 2026-12-21 | live (sitemap, 25 postings, 0 in scope) |
| Mason Hayes & Curran | 2026-12-21 | live (sitemap over the HireHive board, 22 postings, 1 in scope) |
| McCann FitzGerald | 2026-12-21 | live (sitemap over the jobs page, 3 postings, 0 in scope) |
| Unilever | 2026-12-21 | live (workday, search "legal", 32 postings, 0 in scope) |
| Pérez-Llorca | 2026-12-21 | manual (SuccessFactors portal rendered by JavaScript) |
| Wikborg Rein | 2026-12-21 | manual (no vacancy list or ATS link on wr.no) |
| Matheson | 2026-12-21 | manual (no vacancy list, e-mail applications) |
| William Fry | 2026-12-21 | manual (Volcanic site, job sitemap empty, listing JavaScript-only) |
| SZA Studio Legale | 2026-12-21 | manual (no careers page) |
| Nunziante Magrone | 2026-12-21 | manual (no careers page) |
| Edmond de Rothschild (Europe) | 2026-12-21 | manual (JavaScript careers page, only a JobTeaser link) |
| Luxembourg Stock Exchange | 2026-12-21 | manual (openings are blocks on one page, mail application) |
| European Commission (EPSO and Blue Book traineeships) | 2026-12-21 | manual (EU Careers search is a browser form, no per-job feed) |
| MinterEllison | 2026-12-22 | live (sitemap over the SuccessFactors job sitemap, 45 postings, 0 in scope: all Australian today) |
| Blake, Cassels & Graydon | 2026-12-22 | live (sitemap over joinblakes.com, 33 postings, 0 in scope: all Canadian today) |
| Fundsquare | 2026-12-22 | live as FE fundinfo, which acquired it (Workable, 14 postings, 0 in scope) |
| Partners Group | 2026-12-22 | live (sitemap with the open-positions page as index, 26 postings, 0 in scope: Baar and other offices) |
| Diageo | 2026-12-22 | live (workday, search text legal, 27 postings, 0 in scope) |
| Schjødt | 2026-12-22 | manual (London only as open application; vacancies go to HR Manager forms) |
| King & Wood Mallesons | 2026-12-22 | manual (site answers 403) |
| Fasken | 2026-12-22 | manual (site answers 403) |
| Stikeman Elliott | 2026-12-22 | manual (UltiPro portal, no London careers page) |
| McCarthy Tétrault | 2026-12-22 | manual (site answers 429 to plain clients) |
| Macchi di Cellere Gangemi | 2026-12-22 | manual (no careers page) |
| BLF Studio Legale | 2026-12-22 | manual (CV by e-mail, no vacancy list) |
| Flex Legal | 2026-12-22 | manual (Recruitee board empty today; sitemap adapter errors on no jobs) |
| EFTA Court | 2026-12-22 | manual (JavaScript single-page site, no feed) |
| Studio Legale Sutti | 2026-12-23 | manual (no vacancy list or ATS; recruitment pages only) |
| ArbLit | 2026-12-23 | manual (contact form, no vacancy list) |
| Lawyers On Demand (LOD) | 2026-12-23 | live (greenhouse consilio-lod, 0 postings today, board empty) |
| Axiom | 2026-12-23 | live (greenhouse, 18 postings, 0 in scope) |
| Elevate | 2026-12-23 | manual (no feed or vacancy list readable) |
| Factor | 2026-12-23 | live (lever, 10 postings, 2 in scope) |
| Epiq | 2026-12-23 | live (workday, search legal, 68 postings, 0 in scope) |
| Integreon | 2026-12-23 | manual (ASP.NET postback listing, needs adapter) |
| Obelisk Support | 2026-12-23 | live (sitemap over jobs-sitemap1.xml, 11 postings, 9 in scope) |
| Thomson Reuters | 2026-12-23 | live (workday, search legal, 603 postings, 11 in scope) |
| LexisNexis | 2026-12-23 | live (workday relx, search legal, 184 postings, 0 in scope) |
| Wolters Kluwer | 2026-12-23 | live (workday, search legal, 176 postings, 1 in scope) |
| Ares Management | 2026-12-23 | manual (aresmgmt.com answers 403) |
| Oaktree | 2026-12-23 | live (workday brookfield/oaktree, 43 postings, 0 in scope) |
| Brookfield | 2026-12-23 | live (workday, search legal, 65 postings, 1 in scope) |
| Investindustrial | 2026-12-23 | manual (no careers page) |
| Astorg | 2026-12-23 | manual (Pinpoint board empty today; site 429) |
| Eurazeo | 2026-12-23 | manual (Cornerstone JavaScript portal) |
| GSK | 2026-12-23 | live (phenom, 866 postings, 0 in scope) |
| Banque centrale du Luxembourg | 2026-12-23 | manual (static job-openings page, none listed) |
| Tikehau Capital | 2026-12-24 | manual (Talentview single-page app, job sitemap only as .gz on S3) |
| Antin Infrastructure Partners | 2026-12-24 | manual (Teamtailor board empty today) |
| Schroders | 2026-12-24 | live (custom oracle, 47 postings, 1 in scope) |
| abrdn (Aberdeen) | 2026-12-24 | live (workday abrdn, 11 postings, 0 in scope) |
| Legal & General | 2026-12-24 | live (sitemap over the Attrax vacancies sitemap, 27 postings, 2 in scope) |
| M&G | 2026-12-24 | live (workday mgpru, 16 postings, 1 in scope) |
| Fidelity International | 2026-12-24 | live (workday fil, 19 postings, 0 in scope) |
| Invesco | 2026-12-24 | live (workday, 52 postings, 1 in scope) |
| Janus Henderson | 2026-12-24 | live (sitemap over SuccessFactors, 87 postings, 1 in scope) |
| Jupiter Asset Management | 2026-12-24 | manual (no sitemap, no careers link or ATS found) |
| Ninety One | 2026-12-24 | manual (site answers 403 to plain HTTP clients) |
| Amundi | 2026-12-24 | manual (Talentsoft waiting-room page on every path) |
| Allianz Global Investors | 2026-12-24 | live (custom phenom on careers.allianz.com, UK/LU/IT filter, 119 postings, 0 in scope) |
| DWS | 2026-12-24 | live (workday DWSWebsite on the db tenant, 9 postings, 0 in scope) |
| Franklin Templeton | 2026-12-24 | live (custom phenom, UK/LU/IT filter, 13 postings, 2 in scope) |
| T. Rowe Price | 2026-12-24 | live (workday TRowePriceInternational, 9 postings, 0 in scope) |
| Haleon | 2026-12-24 | live (sitemap over Eightfold JSON-LD pages, first 100 of ~225 read, 0 in scope so far) |
| Commissariat aux Assurances | 2026-12-24 | live (sitemap over the Postes vacants page, 3 postings, 1 in scope) |
| Vanguard | 2026-12-25 | manual (WordPress front end, job list from a JSON API) |
| Capital Group | 2026-12-25 | live (workday, 35 postings, 0 in scope) |
| Wellington Management | 2026-12-25 | live (workday, 24 postings, 0 in scope) |
| Neuberger Berman | 2026-12-25 | manual (nb.com and Workable answer 429) |
| Candriam | 2026-12-25 | manual (jobs.candriam.com lists 17 offers but gives no location) |
| Carmignac | 2026-12-25 | manual (JavaScript redirect stub) |
| Generali Investments | 2026-12-25 | manual (gogenerali.com JavaScript app) |
| Anima | 2026-12-25 | manual (no careers page or job list found) |
| Azimut | 2026-12-25 | manual (descriptive careers page, no job list) |
| Kairos | 2026-12-25 | manual (no careers page found) |
| Investec | 2026-12-25 | manual (investec.com answers 403) |
| Close Brothers | 2026-12-25 | manual (JavaScript Salesforce page, sitemap 401) |
| Santander UK | 2026-12-25 | already in registry (Santander group Workday board, covered by Santander CIB) |
| Commerzbank | 2026-12-25 | live (sitemap, 150 of ~370 read, 0 in scope) |
| Monzo | 2026-12-25 | live (greenhouse, 63 postings, 0 in scope) |
| Revolut | 2026-12-25 | manual (revolut.com answers 403) |
| Wise | 2026-12-25 | live (smartrecruiters, 265 postings, 2 in scope) |
| Banco BPM | 2026-12-25 | manual (only a LinkedIn link, no own job list) |
| Banca Mediolanum | 2026-12-25 | manual (bancamediolanum.it answers 403) |
| BT Group | 2026-12-25 | live (sitemap, 148 postings, 0 in scope) |
| Luxembourg Chamber of Commerce | 2026-12-25 | manual (no vacancy list or ATS) |
| Checkout.com | 2026-12-26 | live (ashby checkout.com, 133 postings, 6 in scope) |
| Stripe | 2026-12-26 | live (greenhouse stripe, 721 postings, 0 in scope) |
| PayPal | 2026-12-26 | live (sitemap over Eightfold, London/Luxembourg/Milan URLs only, 19 postings, 0 in scope) |
| Lloyd's of London | 2026-12-26 | live (workday lloyds, 9 postings, 0 in scope) |
| Marsh McLennan | 2026-12-26 | live (custom phenom, UK/LU/IT filter, 192 postings, 3 in scope) |
| WTW | 2026-12-26 | live (sitemap, London/Luxembourg/Milan URLs only, 47 postings, 0 in scope) |
| Howden | 2026-12-26 | live (workday hyperiongrp, 288 postings, 2 in scope) |
| Hiscox | 2026-12-26 | live (workday hiscox, 99 postings, 1 in scope) |
| FinecoBank | 2026-12-26 | manual (only a LinkedIn link, no own job list) |
| Banca Generali | 2026-12-26 | manual (no careers page found) |
| illimity Bank | 2026-12-26 | manual (illimity.com answers 403) |
| Crédit Agricole Italia | 2026-12-26 | manual (no careers page or job list found) |
| Cassa Depositi e Prestiti | 2026-12-26 | manual (Radware bot captcha) |
| Nexi | 2026-12-26 | manual (site resets connection, no readable job list) |
| Bitstamp | 2026-12-26 | manual (Incapsula bot wall, no ATS found) |
| Beazley | 2026-12-26 | manual (no job list, careers.beazley.com resets connection) |
| Aviva | 2026-12-26 | manual (careers.aviva.co.uk answers 403) |
| Aon | 2026-12-26 | manual (JavaScript app, no readable feed) |
| Vodafone | 2026-12-26 | manual (WordPress careers site, wp-sitemap answers 403) |
| ALFI | 2026-12-26 | manual (no careers page found) |
| Phoenix Group | 2026-12-27 | live (custom oracle, 18 read, 0 in scope) |
| Prudential | 2026-12-27 | live (workday, 42 read, 0 in scope) |
| Allianz | 2026-12-27 | already in registry (Allianz Global Investors entry) |
| AXA XL | 2026-12-27 | moved to retry table |
| Zurich Insurance | 2026-12-27 | manual (blocked (incapsula bot wall)) |
| Swiss Re | 2026-12-27 | live (sitemap, 18 read, 1 in scope) |
| Generali | 2026-12-27 | manual (javascript portal, no readable feed) |
| AIG | 2026-12-27 | live (workday, 368 read, 0 in scope) |
| Chubb | 2026-12-27 | live (custom oracle, 750 read, 0 in scope) |
| Tokio Marine HCC | 2026-12-27 | live (workday, 119 read, 0 in scope) |
| Lombard International Assurance | 2026-12-27 | manual (blocked (expired certificate)) |
| Foyer | 2026-12-27 | manual (needs adapter work (title in h1)) |
| Swiss Life (Luxembourg) | 2026-12-27 | manual (blocked (403)) |
| Cardif Lux Vie | 2026-12-27 | moved to retry table |
| Cboe Europe | 2026-12-27 | live (custom phenom, 85 read, 0 in scope) |
| Euroclear | 2026-12-27 | manual (blocked (403)) |
| Tradeweb | 2026-12-27 | manual (no feed found) |
| MarketAxess | 2026-12-27 | manual (javascript listing, no readable feed) |
| Bloomberg | 2026-12-27 | manual (blocked (403)) |
| Sky | 2026-12-27 | live (workday, 3 read, 0 in scope) |
| ABBL | 2026-12-27 | manual (no vacancies page) |
| Moody's | 2026-12-28 | live (sitemap, 57 read, 0 in scope) |
| Fitch Ratings | 2026-12-28 | live (sitemap, 35 read, 0 in scope) |
| RELX | 2026-12-28 | already in registry (LexisNexis) |
| Burberry | 2026-12-28 | manual (blocked (403)) |
| CBRE | 2026-12-28 | manual (blocked (bot challenge)) |
| JLL | 2026-12-28 | live (workday, 2000 read, 0 in scope) |
| Google | 2026-12-28 | manual (JavaScript portal, no readable feed) |
| Meta | 2026-12-28 | manual (blocked (400) / JavaScript app) |
| Microsoft | 2026-12-28 | manual (needs Eightfold pcsx adapter) |
| Accenture | 2026-12-28 | live (workday, 1996 read, 0 in scope) |
| Eni | 2026-12-28 | live (oracle, 105 read, 2 in scope) |
| A2A | 2026-12-28 | manual (WAF 403 on Oracle API) |
| Snam | 2026-12-28 | live (sitemap, 61 read, 0 in scope) |
| Saipem | 2026-12-28 | manual (blocked (403)) |
| Italgas | 2026-12-28 | live (sitemap, 5 read, 0 in scope) |
| Pirelli | 2026-12-28 | live (sitemap, 49 read, 0 in scope) |
| Prysmian | 2026-12-28 | live (workday, 34 read, 0 in scope) |
| Consob | 2026-12-28 | manual (no vacancies feed; concorsi via InPA) |
| MSCI | 2026-12-28 | moved to retry table (site unreachable from sandbox) |
| Plenitude | 2026-12-28 | moved to retry table (site unreachable from sandbox) |
| Edison | 2026-12-28 | moved to retry table (site unreachable from sandbox) |
| Prada | 2026-12-29 | live (sitemap, 52 read, 0 kept) |
| Giorgio Armani | 2026-12-29 | manual (CareerPuck JS app, SuccessFactors login only) |
| EssilorLuxottica | 2026-12-29 | live (RSS feed, 3787 read, 0 kept) |
| Moncler | 2026-12-29 | manual (403) |
| Kering | 2026-12-29 | manual (Eightfold, needs adapter) |
| LVMH | 2026-12-29 | manual (JS page, no feed) |
| Campari Group | 2026-12-29 | manual (403) |
| MFE-MediaForEurope (Mediaset) | 2026-12-29 | manual (no Italian job list; Spanish SuccessFactors site only) |
| RCS MediaGroup | 2026-12-29 | manual (no careers page found) |
| Mondadori | 2026-12-29 | live (Oracle HCM, 8 read, 0 kept) |
| TIM | 2026-12-29 | manual (application form, no job list) |
| Fastweb + Vodafone | 2026-12-29 | live (Workday swisscom/FWVFJOBExternal, 20 read, 0 kept) |
| WindTre | 2026-12-29 | manual (Radware bot challenge) |
| Amplifon | 2026-12-29 | live (Oracle HCM, 688 read, 0 kept) |
| Recordati | 2026-12-29 | live (sitemap, 14 read, 1 kept) |
| Bracco | 2026-12-29 | live (Workday, 19 read, 0 kept) |
| Avolta (Autogrill) | 2026-12-29 | live as Avolta (sitemap, 265 read, 0 kept so far; 150 pages per run) |
| Webuild | 2026-12-29 | live (sitemap, 40 read, 0 kept) |
| Banca d'Italia | 2026-12-29 | manual (public competitions, no feed) |
| Esselunga | 2026-12-29 | moved to retry table (site unreachable from sandbox) |
| SEA Aeroporti di Milano | 2026-12-30 | live (sitemap over the Ncore platform, 10 postings, 0 in scope) |
| Coima | 2026-12-30 | manual (no ATS or job list, HR e-mail only) |
| Camera Arbitrale di Milano | 2026-12-30 | manual (content page, no job list) |
| Assogestioni | 2026-12-30 | manual (no careers page found) |
| Deloitte UK | 2026-12-30 | live (sitemap over the Avature search pages, 58 postings, 13 in scope) |
| PwC UK | 2026-12-30 | live (custom phenom, 352 postings, 3 in scope) |
| KPMG UK | 2026-12-30 | live (sitemap over the vacancy search pages, 30 postings, 2 in scope) |
| Deloitte Luxembourg | 2026-12-30 | live (sitemap, 85 postings, 2 in scope) |
| PwC Luxembourg | 2026-12-30 | manual (pwc.lu answers 403) |
| KPMG Luxembourg | 2026-12-30 | live (sitemap, 66 postings, 2 in scope) |
