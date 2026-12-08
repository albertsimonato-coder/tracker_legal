# Legal Radar wishlist

Companies to add to the tracker. Fill one table row per company; only the name is required.
When a batch is ready, tell Claude "add the companies in wishlist.md" and it will find each
careers portal, add the entry to `companies.yaml`, test it live, and push.

How to fill the columns:

- **Company**: the name as you would say it (e.g. "Arendt & Medernach").
- **Careers URL**: the page where their jobs are listed, if you have it. Optional; a blank
  cell means "find it for me".
- **Priority**: `1` = scanned every day, `2` = scanned on Mondays. Default `1`.
- **Group**: `law_firm` for a law firm (this also tells the classifier that "Associate" or
  "Trainee" there is a legal role); otherwise one of `bank`, `boutique`, `asset_manager`,
  `commodities`, `exchange`, `prop_trading`, `advisory`, `corporate`.
- **Notes**: anything useful ("only the Luxembourg office", "training contracts open in
  October", "same portal as X"). Optional.

Rows under "Done" have already been added; move or leave them, they are ignored on the next run.

## To add

| Company | Careers URL | Priority | Group | Notes |
|---|---|---|---|---|
| Example LLP | https://careers.example.com/ | 1 | law_firm | delete this example row |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

## Remove or pause

| Company | Action (`remove` or `pause`) | Why |
|---|---|---|
|  |  |  |

## Done

| Company | Added on | Result |
|---|---|---|
|  |  |  |
