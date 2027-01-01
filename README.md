# UK Open Data Examples for Apify: UK Tenders, Visa Sponsors, Food Hygiene, Grants and Tech Stack

Runnable examples for exporting **UK government tenders** (Contracts Finder and Find a Tender), the **UK visa sponsor register**, **FSA food hygiene ratings**, **UK and EU grants**, and **website technology stacks** to CSV, or for using the same data from an AI assistant through MCP.

These examples are published by [Ledgerline Data](https://apify.com/ledgerlinehq) and call its Actors on Apify. Every Actor can also be run from its Apify page without writing code, and the results download as CSV, Excel or JSON.

| Data | What you can do | Actor | Example |
| --- | --- | --- | --- |
| UK public tenders and awards | Search Contracts Finder and Find a Tender by keyword, buyer, CPV, region, stage, publication date and value, or return only notices not seen before | [UK Tenders Scraper – Contracts Finder & Find a Tender](https://apify.com/ledgerlinehq/uk-public-contracts-intel) | `local-tenders`, `new-tenders`, `contract-awards` |
| UK visa sponsors | Search the GOV.UK worker and student sponsor registers and track additions, removals and rating changes | [UK Visa Sponsor Register Scraper – Licensed Sponsors](https://apify.com/ledgerlinehq/uk-visa-sponsor-register) | `sponsor-search`, `sponsor-changes` |
| Food hygiene ratings | Export Food Standards Agency ratings for commercial premises by town, postcode area, local authority, business type and rating range | [UK Food Hygiene Ratings Scraper – FSA Register](https://apify.com/ledgerlinehq/uk-food-hygiene-leads) | `food-hygiene` |
| Website technology | Detect CMS, ecommerce, analytics, CDN, hosting and email providers for company domains, with versions, evidence and confidence | [Tech Stack Detector – Wappalyzer & BuiltWith Alternative](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp) | `tech-stack` |
| UK and EU funding | Search Find a Grant, UKRI, Innovate UK and the EU Funding & Tenders portal by keyword, funder and deadline, or return only new opportunities | [UK & EU Grants Scraper – Find a Grant, UKRI & EU Funding](https://apify.com/ledgerlinehq/uk-eu-grants-monitor) | `grants-search`, `grants-new` |

## Guides

- [How to monitor new UK government tenders automatically](guides/monitor-uk-government-tenders.md)
- [How to track new UK visa sponsor licences automatically](guides/track-uk-visa-sponsor-licences.md)
- [How to export UK food hygiene ratings to CSV](guides/export-uk-food-hygiene-ratings.md)
- [How to check the technology stack of a list of company websites](guides/check-website-technology-stack.md)
- [How to monitor new UK and EU grant funding opportunities](guides/monitor-uk-eu-grants.md)

## Ready-made examples on Apify (no code)

Each of these public task pages opens with the input filled in. Sign in to Apify, review the input and run it, then export the results as CSV, Excel or JSON.

| Task | Actor |
| --- | --- |
| [Find recent UK government tenders](https://apify.com/ledgerlinehq/uk-public-contracts-intel/examples/find-recent-uk-government-tenders) | UK Tenders Scraper |
| [Export UK public contract awards](https://apify.com/ledgerlinehq/uk-public-contracts-intel/examples/export-uk-public-contract-awards) | UK Tenders Scraper |
| [Find Manchester Skilled Worker sponsors](https://apify.com/ledgerlinehq/uk-visa-sponsor-register/examples/find-manchester-skilled-worker-sponsors) | UK Visa Sponsor Register Scraper |
| [Monitor UK visa sponsor register changes](https://apify.com/ledgerlinehq/uk-visa-sponsor-register/examples/monitor-uk-visa-sponsor-register-changes) | UK Visa Sponsor Register Scraper |
| [Export Brighton restaurant hygiene ratings](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/examples/export-brighton-restaurant-hygiene-ratings) | UK Food Hygiene Ratings Scraper |
| [Find food businesses with lower hygiene ratings](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/examples/find-food-businesses-lower-hygiene-ratings) | UK Food Hygiene Ratings Scraper |
| [Detect website technologies for company domains](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/examples/detect-website-technologies-company-domains) | Tech Stack Detector |
| [Check company email providers in bulk](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/examples/check-company-email-providers-in-bulk) | Tech Stack Detector |
| [Find open UK and EU grants](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/examples/find-open-uk-and-eu-grants) | UK & EU Grants Scraper |
| [Monitor new UK climate funding opportunities](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/examples/monitor-new-uk-climate-funding) | UK & EU Grants Scraper |

## Quick start

1. Install Python 3.9 or later. The script uses only the standard library.
2. Download or clone this repository and open its folder in a terminal.
3. Create an API token in [Apify Console](https://console.apify.com/settings/integrations) and set it in your shell.

macOS and Linux:

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py tech-stack --show-input
python3 run_actor.py tech-stack
```

Windows PowerShell:

```powershell
$env:APIFY_TOKEN="your-token"
python run_actor.py tech-stack
```

Results are saved to `output/` as CSV files. Change the JSON files in `examples/` to change the input. If an example file exists, the script uses it instead of the built-in preset. Run `python3 run_actor.py --help` to list every example.

## Example workflows

### Daily tender shortlist

```bash
python3 run_actor.py new-tenders
```

`new-tenders` uses the Actor's monitor mode. The first run for a `monitorId` saves a baseline and returns no rows; later runs return only notices that were not seen before for that monitor ID. Use a separate `monitorId` for each set of filters.

If you prefer to search every time and remove duplicates on your own computer:

```bash
python3 run_actor.py local-tenders --repeat-every-hours 24
```

The script remembers exported tender `noticeId` values and skips duplicates on later runs. This affects only the local CSV; each run still retrieves data from Apify. Keep `output/` between runs to preserve this history.

Filter by buyer, CPV code or region by adding fields to `examples/local-tenders.json`, for example `"cpv": "72000000"`, `"buyer": "council"` or `"publishedAfter": "2026-12-01"`.

### Sponsor and grant monitoring

```bash
python3 run_actor.py sponsor-changes
python3 run_actor.py grants-new
```

The first monitoring run stores a baseline in your Apify account and returns no rows. Run the same command later to get changes or new opportunities. Use a separate `monitorId` for each set of filters, and keep one schedule per monitor. To include the student sponsor register, add `"registers": ["workers", "students"]` to `examples/sponsor-search.json` or `examples/sponsor-changes.json`.

### Company technology research

Put organisation domains in `examples/tech-stack.json`:

```json
{
  "domains": ["monzo.com", "octopus.energy"],
  "timeoutMs": 10000,
  "renderJs": false,
  "checkDns": true,
  "includeEvidence": true,
  "outputMode": "full"
}
```

Set `"renderJs": true` to load each homepage in a browser so technologies added by JavaScript can be detected. Use `"outputMode": "summary"` for a compact row per domain.

### Food hygiene ratings

`examples/food-hygiene.json` searches commercial premises in Brighton. Add `"localAuthority"` or `"minRating"` to narrow the results, for example `"minRating": 4` for premises rated 4 or 5.

### Cloud scheduling

Use an Apify task and schedule if you do not want to leave a computer running. The Actor pages also describe the available output fields and every input option.

## Connect an AI assistant through MCP

These tools are available through Apify's hosted MCP server. Add this configuration to a client that supports remote HTTP MCP servers:

```json
{
  "mcpServers": {
    "ledgerline": {
      "url": "https://mcp.apify.com?tools=ledgerlinehq/uk-public-contracts-intel,ledgerlinehq/uk-visa-sponsor-register,ledgerlinehq/uk-food-hygiene-leads,ledgerlinehq/b2b-domain-intel-mcp,ledgerlinehq/uk-eu-grants-monitor,storage"
    }
  }
}
```

Sign in through Apify when your client prompts you. Some clients use a different configuration format; see the [Apify MCP documentation](https://docs.apify.com/integrations/mcp). Remove any tools you do not need from the URL. The registry metadata for this endpoint is in [`server.json`](server.json).

Example prompts:

- "Find recent UK government tenders from Contracts Finder and Find a Tender mentioning training."
- "Find five licensed Skilled Worker sponsors in Manchester."
- "Which website technologies and email providers are used by monzo.com and octopus.energy?"
- "Find open UK and EU grants about climate."

## Coverage and costs

- UK Tenders Scraper covers recent notices from Contracts Finder and Find a Tender. It does not cover every UK procurement portal; devolved portals such as Public Contracts Scotland and Sell2Wales are separate.
- The visa sponsor Actor covers the worker register by default and can include the student sponsor register.
- Technology detection uses public homepage content, response headers and DNS, and may not detect every technology.
- Runs use the Apify account whose token you provide. See Pricing below for the current charges.

## Pricing

Since 30 December 2026, these Actors have used pay-per-event pricing. The links lead to each Actor's Pricing tab, which shows the current prices.

| Actor | Pay-per-event pricing (USD) |
| --- | --- |
| [UK Tenders Scraper](https://apify.com/ledgerlinehq/uk-public-contracts-intel/pricing) | Contract Notice Extracted: $0.005 per event |
| [UK Visa Sponsor Register Scraper](https://apify.com/ledgerlinehq/uk-visa-sponsor-register/pricing) | Sponsor Record: $0.002 per event<br>Sponsor Change: $0.008 per event |
| [UK Food Hygiene Ratings Scraper](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/pricing) | Food Establishment Extracted: $0.003 per event |
| [UK & EU Grants Scraper](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/pricing) | Grant Opportunity: $0.005 per event<br>New Grant Opportunity: $0.010 per event |
| [Tech Stack Detector](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/pricing) | Domain Enriched: $0.002 per event |

Each Actor also charges an Actor start event of $0.00005 per GB of memory, with a minimum of one start event. Apify platform usage is included in these prices and is not charged separately to the user. Set a result limit and a maximum charge per run to control spending.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| `APIFY_TOKEN` is missing or the API returns 401 | Set a valid token in the same terminal session and try again. |
| The first monitoring run returns no rows | This is the baseline. Run again later with the same `monitorId`. |
| A narrow tender search returns few rows | Remove the keyword or minimum value for a broader search. Each run scans a limited number of recent notices. |
| A tender search says no new rows | Either monitor mode found nothing new, or the script has already exported those notices. Saved outputs and deduplication state are in `output/`. |
| A run fails | Open the run ID printed in the error or the Runs page in Apify Console. Include the run ID, but never your token, in a bug report. |

## Privacy and data sources

The Actors are designed to avoid contact details and personal social profiles. Some records, such as sole traders or small food businesses, can still relate to individuals. If you process such data, follow UK GDPR and applicable marketing rules.

Government data used by these Actors is attributed to its official source on each Actor page. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). See each source for the licence that applies to EU data. Ledgerline Data is independent and is not affiliated with Apify, the UK Government, the Food Standards Agency or the European Union.

## Contributing

Issues and pull requests that fix an example or add a useful workflow are welcome. For a problem with the data itself, use the Issues tab on the relevant Actor. Do not include tokens or personal data.

## Licence

The example code in this repository is released under the MIT License. See [LICENSE](LICENSE). Data returned by the Actors remains subject to the licences of its original sources.
