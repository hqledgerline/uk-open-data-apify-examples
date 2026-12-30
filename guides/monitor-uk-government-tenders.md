---
title: How to monitor new UK government tenders automatically
description: Set up a daily export of UK tenders and awards from Contracts Finder and Find a Tender, avoid duplicate notices, and know which official tender portals to check.
---

# How to monitor new UK government tenders automatically

*Disclosure: this guide is published by Ledgerline Data, which maintains the UK Tenders Scraper used below.*

A useful tender monitor does three things: it collects recent notices, removes the ones your team has already seen, and leaves each opportunity with a link back to the original notice. This guide shows how to build that for Contracts Finder and Find a Tender, first without code and then with a short Python script.

Before choosing a tool, check which portals matter to you. Since the Procurement Act 2023 came into force on 24 February 2025, [Find a Tender](https://www.gov.uk/find-tender) has been the UK's Central Digital Platform for regulated public procurement notices. You can create a free saved search there and receive email alerts. See the government's [guide to the Central Digital Platform](https://www.gov.uk/government/publications/procurement-act-2023-short-guides/buyers-and-suppliers-how-to-use-the-central-digital-platform-the-enhanced-find-a-tender-service-html). Devolved administrations also run their own portals, such as Public Contracts Scotland and Sell2Wales.

The workflow below searches **Contracts Finder and Find a Tender together**. It is useful when you need structured tender data in a spreadsheet or pipeline. Devolved portals such as Public Contracts Scotland and Sell2Wales are not included, so keep checking any that matter to your sector or region.

## 1. Decide what counts as a relevant notice

Write down a short triage rule before collecting anything. For example:

- Which services or products do you supply, and which words do buyers use for them?
- Which standard CPV (Common Procurement Vocabulary) categories apply? For example, 72000000 covers IT services.
- What contract size can you realistically deliver?
- How many days do you need to prepare a bid?

Use three notice stages for different jobs:

| Stage | What it is useful for |
| --- | --- |
| `planning` | Spotting a possible purchase early |
| `tender` | Building the current bid shortlist |
| `award` | Seeing which buyers bought what, from which supplier, and when the contract ends |

## 2. Run a small tender search

Open [UK Tenders Scraper – Contracts Finder & Find a Tender](https://apify.com/ledgerlinehq/uk-public-contracts-intel) on Apify. You need an Apify account to run it, but no government API key.

Start with a broad search of 25 notices so you can see the language buyers use:

```json
{
  "sources": ["contracts-finder", "find-a-tender"],
  "mode": "search",
  "stages": ["planning", "tender"],
  "keyword": "",
  "minValueGbp": 0,
  "maxResults": 25
}
```

`sources` accepts `contracts-finder`, `find-a-tender` or both. Leave it out to search both.

Then narrow it down. This example looks for training opportunities:

```json
{
  "sources": ["contracts-finder", "find-a-tender"],
  "mode": "search",
  "stages": ["planning", "tender"],
  "keyword": "training",
  "minValueGbp": 0,
  "maxResults": 100
}
```

You can also narrow a search with `buyer`, `cpv` (a CPV code or category text), `region` (buyer region or locality) and `publishedAfter` (YYYY-MM-DD).

The keyword is a single case-insensitive match against the title, description, buyer and CPV category. It is often better to run two or three separate searches for synonyms than to guess one perfect term.

Leave `minValueGbp` at 0 for the first few runs. A minimum-value filter drops notices with no published value and notices in currencies other than GBP, which can hide relevant opportunities.

Here is an award notice returned by a test run on 29 December 2026:

```json
{
  "ocid": "ocds-b5fd17-eaeb5947-e3c2-4820-952a-89ad1bcf9e63",
  "noticeId": "59b2b330-d356-482a-9061-be8ce904fbec-925613",
  "publishedDate": "2026-12-29T15:43:38Z",
  "stage": "award",
  "title": "L3 Heavy Vehicle Service and Maintenance Technician",
  "description": "Heavy Vehicle Service and Maintenance Technician, 1 apprentice",
  "buyerName": "HAMPSHIRE COUNTY COUNCIL",
  "suppliers": ["Paragon"],
  "valueAmount": 20000,
  "currency": "GBP",
  "cpv": "80000000 Education and training services",
  "tenderDeadline": "2026-09-18T17:00:00+01:00",
  "contractStartDate": "2026-09-21T00:00:00+01:00",
  "contractExpiryDate": "2029-11-09T23:59:59Z",
  "sourceUrl": "https://www.contractsfinder.service.gov.uk/Notice/59b2b330-d356-482a-9061-be8ce904fbec-925613"
}
```

## 3. Schedule a daily run without code

1. Save your input as an Apify task, for example "Training tenders – daily".
2. Attach the task to an Apify schedule that runs every morning, using the Europe/London time zone.
3. Download each run's dataset as CSV or Excel, or use the task's Integrations tab to pass results to another tool.
4. Review the results and open `sourceUrl` for anything that looks relevant.

A second task with `stages` set to `["award"]` can run once a week. Collecting those award notices over time gives you a list of contracts to sort by `contractExpiryDate`. Treat an expiry date as a prompt to check the buyer, not as a promise that the contract will be retendered.

## 4. Remove duplicates with a small Python script

In `search` mode the Actor removes duplicate release IDs within a run, but it does not remember notices between runs, so daily searches overlap. The Actor also has a `new` mode that remembers notices for a `monitorId` and returns only notices not seen before; its first run saves a baseline and returns no rows. The local approach below is useful when you want your own copy of the history.

The repository example [`run_actor.py`](../run_actor.py) handles this locally. It needs Python 3.9 or later and uses only the standard library. Create an API token in Apify Console and keep it in an environment variable:

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py local-tenders
```

Edit `examples/local-tenders.json` to change the filters. To run it repeatedly from the same machine:

```bash
python3 run_actor.py local-tenders --repeat-every-hours 24
```

Alternatively, call the script once a day from cron. Keep the `output/` folder between runs: it stores the notice IDs already exported.

The script deduplicates by `noticeId`. An updated notice has its own notice ID but can share the original procurement's `ocid`, so it still appears for review. In your tracking sheet, keep one row per opportunity using `ocid`, and retain the individual notice links if you need an audit trail.

This local deduplication only reduces what you read. Every run still retrieves the results from Apify, so keep the input filters and `maxResults` sensible.

## 5. Check coverage and limits

- Each run scans a limited number of recent notices and returns at most 500 records. A narrow keyword can return fewer results than requested.
- If a run returns exactly your `maxResults` value, there may have been more matches. Raise the limit and compare.
- Published dates can refer to an updated notice. Always check `tenderDeadline` before adding an opportunity to the current shortlist.
- The output omits procurement contacts and email addresses. Supplier names remain, and some suppliers are sole traders. Keep only what you need and follow UK GDPR if the data identifies a person.
- Read the original notice before making a bid decision. Deadlines and requirements can change.

## How much does it cost?

Check the [Actor's Pricing tab](https://apify.com/ledgerlinehq/uk-public-contracts-intel/pricing) before scheduling. This Actor uses pay-per-event pricing: $0.005 for each UK public contract or tender notice saved to the dataset. Each Actor also charges an Actor start event of $0.00005 per GB of memory, with a minimum of one start event. Apify platform usage is included in these prices and is not charged separately to the user. Set a result limit and a maximum charge per run to control spending.

## Frequently asked questions

### Can I monitor UK government tenders without any automation tool?

Yes. Use saved searches and email alerts on Find a Tender, and check Contracts Finder and the relevant devolved portals. Automation is most useful when you need a reusable spreadsheet or want to feed notices into another system.

### Does this Actor cover every UK public tender?

No. It covers recent notices from Contracts Finder and Find a Tender. Combine it with any portals specific to your sector or region, such as Public Contracts Scotland or Sell2Wales.

### How can I find contracts that are about to expire?

Run a separate search for award notices, save the results over time, and sort by `contractExpiryDate`. Check the original notice and the buyer's current publications before relying on the date.

[Try a small search with UK Tenders Scraper](https://apify.com/ledgerlinehq/uk-public-contracts-intel). If you need another procurement source added, open an issue on the Actor's page.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Ledgerline Data is independent and is not affiliated with the UK Government. This guide was prepared with AI assistance.
