---
title: How to check the technology stack of a list of company websites
description: Detect the CMS, ecommerce platform, analytics, CDN, hosting and email provider for a list of company domains, in bulk, with evidence for each detection. No-code task or Python.
---

# How to check the technology stack of a list of company websites

*Disclosure: this guide is published by Ledgerline Data, which maintains the Tech Stack Detector used below.*

Knowing which technologies a company's website uses helps with market research, partner targeting and migration planning. For example, an agency that builds Shopify stores may want to know which prospects use a different ecommerce platform, and an IT team may want to see which email provider an organisation uses.

This guide shows how to look up the technology stack of one domain or a list of domains, and how to read the results.

## What is detected

For each domain, the Actor loads the public homepage and checks response headers, HTML, scripts and meta tags. With DNS checks enabled, it also reads MX, TXT, NS and SOA records to identify email providers, hosting and domain-verification signals. Results can include:

- CMS, such as WordPress or Drupal
- Ecommerce platforms, such as Shopify or WooCommerce
- Analytics and tag managers
- CDN and hosting providers
- Email provider, such as Google Workspace or Microsoft 365, and whether SPF is present
- Versions where the site exposes them, plus the evidence behind each detection and a confidence score

Only public homepages and public DNS records are used. The Actor does not collect email addresses or telephone numbers.

## 1. No code: start from a ready-made example

- [Detect website technologies for company domains](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/examples/detect-website-technologies-company-domains) looks up homepage technologies, email providers and SPF presence for a list of company domains.
- [Check company email providers in bulk](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/examples/check-company-email-providers-in-bulk) identifies whether organisations use Google Workspace, Microsoft 365 or another email provider.

Open a task, replace the sample domains with your own list, run it, and export the dataset as CSV or Excel.

## 2. Prepare the domain list

Use one domain per line or per spreadsheet row, for example:

```text
monzo.com
octopus.energy
```

Full URLs are accepted, but only the homepage is analysed. Remove duplicates before a large run.

## 3. Choose options

Open [Tech Stack Detector – Wappalyzer & BuiltWith Alternative](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp).

| Field | When to change it |
| --- | --- |
| `domains` | Your list of domains |
| `renderJs` | Set `true` if sites add technologies with JavaScript. Slower and uses more memory |
| `checkDns` | Keep `true` to include email provider and hosting signals from DNS |
| `includeEvidence` | Keep `true` if you want to see why each technology was detected |
| `minConfidence` | Default 50. Lower-confidence findings are kept separately in `lowConfidenceTechnologies` |
| `outputMode` | `full` for evidence, versions and categories; `summary` for one compact row per domain |
| `maxConcurrency` | How many domains to analyse at once |

```json
{
  "domains": ["monzo.com", "octopus.energy"],
  "renderJs": false,
  "checkDns": true,
  "includeEvidence": true,
  "outputMode": "summary"
}
```

## 4. Use Python

```bash
export APIFY_TOKEN="your-token"
python3 run_actor.py tech-stack
```

Edit [`examples/tech-stack.json`](../examples/tech-stack.json) to use your own domains. Results are saved to `output/` as CSV.

## 5. Use it from an AI assistant

The Actor is available through Apify's hosted MCP server. See the [MCP setup in the README](../README.md#connect-an-ai-assistant-through-mcp). Example prompt: "Which website technologies and email providers are used by monzo.com and octopus.energy?"

## How to read the results

- A missing technology does not prove a site does not use it. Some technologies leave no visible signal on the homepage.
- Check the evidence field before relying on a detection in a report.
- Dead domains, sites that block automated requests and invalid domains return an error row and are not charged as enriched domains.

## How much does it cost?

Check the [Actor's Pricing tab](https://apify.com/ledgerlinehq/b2b-domain-intel-mcp/pricing). Since 1 January 2027 the Actor uses pay-per-event pricing: $0.002 for each domain whose public homepage was successfully analysed, plus an Actor start event of $0.00005 per GB of memory (minimum one start event). Apify platform usage is included. For example, 1,000 domains cost about $2.00 plus the start event.

## Frequently asked questions

### Is this a replacement for Wappalyzer or BuiltWith?

It covers similar ground: detecting technologies from a website and DNS. It is an independent tool and is not affiliated with Wappalyzer or BuiltWith.

### Can I check thousands of domains in one run?

Yes, up to 5,000 domains per run. Set a maximum charge per run in Apify to control spending.

This guide was prepared with AI assistance.
