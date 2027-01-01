---
title: How to export UK food hygiene ratings to CSV
description: Export Food Standards Agency hygiene ratings for restaurants, cafes, takeaways and shops by town, postcode area or local authority, with rating filters, using a ready-made Apify task or Python.
---

# How to export UK food hygiene ratings to CSV

*Disclosure: this guide is published by Ledgerline Data, which maintains the UK Food Hygiene Ratings Scraper used below.*

The Food Standards Agency (FSA) publishes food hygiene ratings for food businesses across England, Wales and Northern Ireland through the Food Hygiene Rating Scheme (FHRS). Scotland uses the separate Food Hygiene Information Scheme. The ratings are public, but the FSA website is built for looking up one business or one area at a time. If you need a spreadsheet of every rated restaurant in a town, or only the premises rated 2 or lower, an export is quicker.

This guide shows three ways to get that export: a ready-made task with no code, the Actor input form, and a short Python script.

## What the export contains

Each row is one commercial food establishment, with fields such as the business name, address, business type, rating, rating date, local authority and a link to the FSA record. The Actor focuses on commercial premises such as restaurants, cafes, pubs, takeaways, hotels and food shops. Schools, care premises, hospitals and mobile caterers are excluded.

The data is organisation-level. The Actor does not collect email addresses or telephone numbers.

## 1. No code: start from a ready-made example

These public task pages open with the input already filled in. Sign in to Apify, review the input and run it.

- [Export Brighton restaurant hygiene ratings](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/examples/export-brighton-restaurant-hygiene-ratings) exports restaurants, cafes and canteens in Brighton.
- [Find food businesses with lower hygiene ratings](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/examples/find-food-businesses-lower-hygiene-ratings) exports Manchester commercial food businesses with a published numeric rating of 2 or lower.

After the run finishes, open the dataset and choose **Export** to download CSV, Excel or JSON.

## 2. Use the input form

Open [UK Food Hygiene Ratings Scraper – FSA Register](https://apify.com/ledgerlinehq/uk-food-hygiene-leads) and set:

| Field | What it does |
| --- | --- |
| `address` | Town, city or postcode area, for example `Brighton`, `Manchester` or `BS1` |
| `localAuthority` | Optional local authority name, for example `Brighton and Hove` |
| `name` | Optional business name filter, for example `Pizza` |
| `businessType` | Optional commercial establishment type |
| `minRating` / `maxRating` | Rating range. `maxRating` 0–4 keeps numerically rated premises at or below that rating; 5 includes all ratings |
| `maxResults` | Maximum number of establishments. You are charged only for establishments returned |

Example input for highly rated cafes and restaurants in one area:

```json
{
  "address": "Brighton",
  "businessType": "1",
  "minRating": 4,
  "maxRating": 5,
  "maxResults": 100
}
```

Start with a small `maxResults` to check the filters, then raise it.

## 3. Use Python

The repository script [`run_actor.py`](../run_actor.py) needs Python 3.9 or later and no extra packages.

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py food-hygiene
```

Edit [`examples/food-hygiene.json`](../examples/food-hygiene.json) to change the town, business type or rating range. The results are saved to `output/` as CSV.

## Keeping the export current

Ratings change when premises are reinspected. If you need a fresh list regularly, save your input as an Apify task and attach a schedule, for example weekly. Compare the new export with the previous one by the FSA establishment ID to see new premises and changed ratings.

## How much does it cost?

Check the [Actor's Pricing tab](https://apify.com/ledgerlinehq/uk-food-hygiene-leads/pricing). The Actor uses pay-per-event pricing: $0.003 for each food establishment saved to the dataset, plus an Actor start event of $0.00005 per GB of memory (minimum one start event). Apify platform usage is included. For example, 500 establishments cost about $1.50 plus the start event.

## Frequently asked questions

### Does this cover Scotland?

The Food Hygiene Rating Scheme covers England, Wales and Northern Ireland. Scotland's Food Hygiene Information Scheme is separate and is not included.

### Can I get ratings for a whole local authority?

Yes. Use `localAuthority`, or a town or postcode area in `address`, and set `maxResults` high enough for the area.

### Is this an official FSA service?

No. Ledgerline Data is independent and is not affiliated with the Food Standards Agency. Each row links back to the FSA record so you can check it.

Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). This guide was prepared with AI assistance.
