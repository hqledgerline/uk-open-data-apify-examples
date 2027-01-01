---
title: How to monitor new UK and EU grant funding opportunities
description: Search Find a Grant, UKRI, Innovate UK and the EU Funding & Tenders portal by keyword, funder and deadline, and get only newly listed opportunities on later runs.
---

# How to monitor new UK and EU grant funding opportunities

*Disclosure: this guide is published by Ledgerline Data, which maintains the UK & EU Grants Scraper used below.*

Grant opportunities are spread across several official portals. In the UK, [Find a Grant](https://www.find-government-grants.service.gov.uk/) lists central government grants, and UKRI and Innovate UK publish their own funding opportunities. EU programmes are listed on the [EU Funding & Tenders portal](https://ec.europa.eu/info/funding-tenders/opportunities/portal/). Checking each site by hand every week is easy to forget, and it is hard to tell which opportunities are new.

This guide sets up one search across these sources and then a monitor that returns only opportunities you have not seen before.

## 1. No code: start from a ready-made example

- [Find open UK and EU grants](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/examples/find-open-uk-and-eu-grants) searches Find a Grant, UKRI, Innovate UK and the EU Funding & Tenders portal for open funding opportunities.
- [Monitor new UK climate funding opportunities](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/examples/monitor-new-uk-climate-funding) is set up to return newly listed UK funding opportunities matching "climate". The first run saves a baseline and returns no rows.

## 2. Run a search

Open [UK & EU Grants Scraper – Find a Grant, UKRI & EU Funding](https://apify.com/ledgerlinehq/uk-eu-grants-monitor).

```json
{
  "sources": ["find-a-grant", "ukri", "innovate-uk", "eu-funding"],
  "mode": "search",
  "keyword": "energy",
  "openOnly": true,
  "maxResults": 50
}
```

| Field | What it does |
| --- | --- |
| `sources` | Which official sources to search |
| `keyword` | Matched against title, summary, funder and programme |
| `funder` | Optional funder filter |
| `deadlineAfter` / `deadlineBefore` | Closing date range, YYYY-MM-DD |
| `openOnly` | Exclude closed opportunities |
| `maxResults` | Maximum opportunities returned. You are charged only for opportunities saved |

## 3. Switch to new-only monitoring

```json
{
  "sources": ["find-a-grant", "ukri", "innovate-uk"],
  "mode": "new",
  "keyword": "climate",
  "openOnly": true,
  "monitorId": "uk-climate-funding",
  "maxResults": 100
}
```

The first run with a `monitorId` saves a baseline and returns no rows. Later runs with the same `monitorId` return only matching opportunities that were not seen before. Use a separate `monitorId` for each set of filters, and keep the filters for a monitor unchanged.

## 4. Schedule it

1. Save the monitoring input as an Apify task.
2. Add an Apify schedule, for example every Monday morning, Europe/London.
3. Export each dataset as CSV or Excel, or send results to another tool through Apify integrations or a webhook.

## 5. Use Python

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py grants-search
python3 run_actor.py grants-new
```

Edit [`examples/grants-new.json`](../examples/grants-new.json) to change the keyword or sources.

## How much does it cost?

Check the [Actor's Pricing tab](https://apify.com/ledgerlinehq/uk-eu-grants-monitor/pricing). The Actor uses pay-per-event pricing: $0.005 for each funding opportunity saved in search mode, and $0.010 for each newly seen matching opportunity saved in new-only mode, plus an Actor start event of $0.00005 per GB of memory (minimum one start event). Apify platform usage is included.

## Frequently asked questions

### Does the monitor show opportunities published before I started?

No. The first run saves the current list as a baseline. Use search mode to see current opportunities.

### Is this an official government service?

No. Ledgerline Data is independent. Always check eligibility and deadlines on the original funder page linked in each result.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). EU portal content is reused under the European Commission's reuse policy. This guide was prepared with AI assistance.
