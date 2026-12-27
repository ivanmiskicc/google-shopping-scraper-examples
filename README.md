# Google Shopping Scraper API & Price Tracker: Python, JavaScript, n8n and MCP examples

Extract live product prices, discounts, merchants, ratings, review counts, delivery info, product IDs and optional
multi-seller offers with direct checkout URLs from Google Shopping for any keyword, EAN/UPC/GTIN barcode, country or
city. No Google API key, no login, no proxies to manage.

These examples call [Google Shopping Scraper API & Price Tracker](https://apify.com/miskic/google-shopping-scraper) on
Apify, which costs **$0.35 per 1,000 products** on Starter (vs $1.50–$5.00 on top Google Shopping scrapers), plus
**$0.001 per search** and optional multi-seller offers (`includeSellers`, $1.50/1K enriched products). The free Apify
plan ($5/month credit) is enough to run every example below.

## What you get

One row per Google Shopping product listing:

| Field | Example |
|---|---|
| `productId` / `gpcid` | `"13131270424901590914"` / `"7828364965549902649"` |
| `title` / `position` | `"Beats Studio Pro Wireless Headphones"` / `1` |
| `price` / `priceValue` / `currency` | `"$219.95"` / `219.95` / `"USD"` |
| `originalPrice` / `discount` / `onSale` | `"$350"` / `"37% OFF"` / `true` |
| `merchant` / `multipleSources` | `"HSN"` / `true` |
| `rating` / `reviewsCount` | `4.6` / `22000` |
| `delivery` / `extensions` | `"Free delivery"` / `["30-day returns"]` |
| `sellerCount` / `lowestSellerPrice` / `sellers` | Populated when `includeSellers: true` (direct checkout URLs) |
| `changeType` / `changedFields` / `changes` | Populated when `onlyPriceChanges: true` (`before`/`after` price diffs) |

Real sample rows (standard search + multi-seller comparison) are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python](python/run.py): scrapes US wireless headphones under $250 with 4+ stars and writes `products.csv`.
   - [JavaScript](javascript/run.mjs): runs a scheduled price tracker (`onlyPriceChanges: true`) and prints price drops as JSON.
   - [n8n](n8n/workflow.json): daily Google Shopping price drop alert workflow. Import with **Workflows → Import from file**.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
```

### JavaScript

```bash
npm install apify-client
APIFY_TOKEN=your_token node javascript/run.mjs
```

### Any language, one HTTP call

```bash
curl -X POST "https://api.apify.com/v2/acts/miskic~google-shopping-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "queries": ["wireless headphones"],
    "country": "us",
    "maxResults": 40,
    "maxPrice": 250,
    "minRating": 4.0
  }'
```

### AI agents (MCP)

Connect Claude, ChatGPT, Cursor or any MCP client directly to this Actor:

```text
https://mcp.apify.com?tools=miskic/google-shopping-scraper
```

## Input

| Field | What it does | Example |
|---|---|---|
| `queries` | Product keywords, SKU/model numbers or EAN/UPC/GTIN barcodes | `["sony wh-1000xm5", "0194253408345"]` |
| `startUrls` | Optional Google Shopping search URLs (drop-in compatible) | `[{"url": "https://www.google.com/search?tbm=shop&q=coffee+maker"}]` |
| `country` | Two-letter ISO country code (`us`, `gb`, `de`, `fr`, `ca`, `au`…) | `"us"` |
| `language` / `location` | Storefront language and optional city/region | `"en"` / `"Austin, Texas"` |
| `maxResults` | Max products per query (1–400; 80 on Free) | `80` |
| `sortBy` | `relevance`, `price_asc`, `price_desc`, `rating_desc` | `"price_asc"` |
| `minPrice` / `maxPrice` | Numeric price bounds in storefront currency ($0 filtered rows) | `50` / `250` |
| `onSale` / `freeShipping` / `freeReturns` / `smallBusiness` | Listing filters ($0 for dropped rows) | `true` |
| `minRating` / `stores` / `excludeMerchants` | Minimum rating, store allowlist and merchant denylist | `4.2` / `["Best Buy"]` / `["eBay"]` |
| `includeSellers` | Paid add-on ($1.50/1K): fetch all competing sellers & direct store URLs | `true` |
| `onlyPriceChanges` / `minChangePercent` / `monitorName` | Return only new products or price changes above threshold (`before`/`after`) | `true` / `5` / `"headphones-us-daily"` |

## Use cases

- **Automated repricing & MAP monitoring:** run daily with `onlyPriceChanges: true` to catch competitor discounts immediately.
- **Multi-retailer arbitrage:** enable `includeSellers: true` to compare Best Buy, Walmart, Target and specialty stores with direct checkout URLs.
- **Barcode & SKU enrichment:** look up EAN/UPC/GTIN codes directly in `queries` across US and EU storefronts.

## FAQ

**Can I migrate from `automation-lab/google-shopping-scraper` or `epctex/google-shopping-scraper` without rewriting my input?**
Yes — `queries`, `startUrls`, `country`, `countryCode`, `maxResults`, `maxItemsPerQuery`, `maxItems`, `minPrice`,
`maxPrice`, `onSale`, `freeShipping`, `includeSellers` and `includeComparisonPrices` work as drop-in replacements. See
the [migration guide](https://ivanmiskicc.github.io/switch-from-google-shopping-scraper.html).

**Do filtered-out rows cost anything?** No — products dropped by price, sale, shipping, rating, merchant exclusion or
`onlyPriceChanges` are not pushed to the dataset and cost $0.

## Links

- [Google Shopping Scraper API on Apify](https://apify.com/miskic/google-shopping-scraper)
- [Migration guide from other Google Shopping scrapers](https://ivanmiskicc.github.io/switch-from-google-shopping-scraper.html)
- [Amazon Reviews Scraper examples](https://github.com/ivanmiskicc/amazon-reviews-scraper-examples)
- [Google News Scraper examples](https://github.com/ivanmiskicc/google-news-scraper-examples)
- [Telegram Channel Scraper examples](https://github.com/ivanmiskicc/telegram-channel-scraper-examples)
- [All scrapers & docs](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
