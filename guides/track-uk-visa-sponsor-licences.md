---
title: How to track new UK visa sponsor licences automatically
description: Monitor the UK register of licensed sponsors for newly added, removed and changed employers by city and visa route, with no code or Python.
---

# How to track new UK visa sponsor licences automatically

*Disclosure: this guide is published by Ledgerline Data, which maintains the UK Visa Sponsor Register Scraper used below.*

The Home Office publishes a [register of licensed sponsors for workers](https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers) on GOV.UK. It lists organisations licensed to sponsor workers on Worker and Temporary Worker routes, usually as a CSV file that replaces the previous version. The current file tells you who is listed today. To find out who was added or removed, you need to keep an earlier copy and compare the two.

This guide sets up a weekday monitor for one city and one visa route. It is aimed at recruiters, HR teams and immigration advisers who want a review list. It is not immigration advice.

## The manual option

If you only check the register occasionally, download two versions of the CSV and compare them in a spreadsheet. GOV.UK also offers a **Get emails about this page** option, which tells you that the page changed but does not list the individual employers. For a repeating comparison, keep the older file and save each new download under its own date.

## 1. Search the current sponsor register

Open [UK Visa Sponsor Register Scraper – Licensed Sponsors](https://apify.com/ledgerlinehq/uk-visa-sponsor-register). You need an Apify account, but no government API key.

Start with a small search:

```json
{
  "mode": "search",
  "town": "Manchester",
  "route": "Skilled Worker",
  "maxResults": 5
}
```

A test run on 29 December 2026 returned this row:

```json
{
  "organisationName": "GLOBAL FACILITY MANAGEMENT MCR LIMITED",
  "town": "Manchester",
  "county": null,
  "typeAndRating": "Worker (A rating)",
  "rating": "A rating",
  "route": "Skilled Worker",
  "changeType": "current",
  "previousTypeAndRating": null,
  "registerDate": "2026-12-29",
  "sourceUrl": "https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers"
}
```

The filters are case-insensitive substring matches. You can combine `keyword` (organisation name), `town`, `county`, `route` and `rating`. An organisation can appear more than once if it is licensed for several routes.

## 2. Create a baseline for change tracking

Switch the mode to `changes` and give the monitor its own ID:

```json
{
  "mode": "changes",
  "keyword": "",
  "town": "Manchester",
  "county": "",
  "route": "Skilled Worker",
  "rating": "",
  "monitorId": "manchester-skilled-worker",
  "maxResults": 5000
}
```

The first run saves a baseline and returns no rows. That empty result is expected. Later runs with the same `monitorId` return three kinds of change:

| `changeType` | Meaning |
| --- | --- |
| `added` | The organisation, town and route combination was not in the previous snapshot |
| `removed` | That combination was in the previous snapshot and is absent now |
| `changed` | The published type, rating or county differs; `previousTypeAndRating` shows the earlier type and rating |

The monitor can only report differences from the moment you create the baseline. It does not reconstruct earlier history.

## 3. Choose filters carefully

Keep the filters for a monitor ID unchanged. If you want to watch a different city or route, create a new monitor ID.

For change tracking, it is usually best to **leave the rating filter empty**. Filters are applied to the row being reported. If an employer drops from an A rating to a B rating, a filter for `A rating` would not return that change. Review the ratings in the exported results instead.

Use a high `maxResults` for monitoring. If the limit cuts a run short, the saved snapshot is not updated, and the next run can return some of the same changes again. Running the same monitor twice at the same time is also best avoided: wait for one run to finish before starting the next.

## 4. Schedule weekday checks

1. Save the monitoring input as an Apify task.
2. Create an Apify schedule for that task, for example Monday to Friday in the late afternoon, in the Europe/London time zone.
3. Download each dataset as CSV or Excel, or connect the task to another system through Apify integrations or a webhook that fires when a run succeeds.

Save the datasets you want to keep. Apify's default run storage is subject to retention periods, so export a copy to your own storage if you need a longer history.

## 5. Run the same monitor with Python

The repository script [`run_actor.py`](../run_actor.py) runs the Actor and writes a CSV file. It requires Python 3.9 or later and no additional packages.

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py sponsor-search
python3 run_actor.py sponsor-changes
```

The first `sponsor-changes` run creates the baseline. Run it again after the register has been updated to export changes. Edit `examples/sponsor-changes.json` for a different location. Choose either the Python script or an Apify schedule for a given monitor: both consume the same saved comparison, so alternating between them splits the changes across the two outputs.

## How to read the results

**Added** means the entry appeared on the published register since your previous snapshot. The employer may still not be recruiting, and a particular vacancy may not offer sponsorship. Check the job advertisement.

**Removed** means the entry is no longer in the published file. Check the current GOV.UK register before drawing a conclusion or contacting anyone. The comparison itself does not explain why an entry disappeared.

**A renamed or relocated employer** appears as a removed row and an added row, because each entry is identified by organisation name, town and route. Compare similar names in the same export before treating these as separate events.

Some sponsors are sole traders. This Actor does not collect email addresses or telephone numbers. If you use the data for recruitment administration or marketing, follow UK GDPR, and follow PECR before sending electronic marketing.

By default the Actor covers the workers register. To include the separate student sponsor register, set `"registers": ["workers", "students"]` or `"registers": ["students"]`.

## How much does it cost?

Check the [Actor's Pricing tab](https://apify.com/ledgerlinehq/uk-visa-sponsor-register/pricing). This Actor uses pay-per-event pricing: $0.002 for each licensed sponsor row saved to the dataset in search mode; $0.008 for each added, removed or changed sponsor saved to the dataset in changes mode. Each Actor also charges an Actor start event of $0.00005 per GB of memory, with a minimum of one start event. Apify platform usage is included in these prices and is not charged separately to the user. Set a result limit and a maximum charge per run to control spending.

## Frequently asked questions

### Why is my first monitoring run empty?

The first run in changes mode saves the current register as a baseline. Run the same monitor again later to see differences.

### How often is the UK visa sponsor register updated?

GOV.UK usually republishes it on working days. One daily run is enough for most teams.

### Does a new sponsor licence mean the company is hiring?

No. The register shows that an organisation is licensed to sponsor workers on a given route. Look at the organisation's current vacancies to see whether it is hiring sponsored candidates.

[Check the current register with UK Visa Sponsor Register Scraper](https://apify.com/ledgerlinehq/uk-visa-sponsor-register), then save a baseline to start tracking changes.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Ledgerline Data is independent and is not affiliated with the UK Government. This guide was prepared with AI assistance.
