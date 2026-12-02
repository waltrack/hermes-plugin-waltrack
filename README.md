# Waltrack for Hermes Agent

Walmart prices for [Hermes Agent](https://hermes-agent.nousresearch.com), through the [Waltrack](https://www.waltrack.dev) API.

- **Find a product** on walmart.com and get its item ID.
- **Know if a price is good**: the product's price history with its lowest, highest and average price.
- **Watch prices for you**: add products to a watchlist, set a target price, and Waltrack checks them on a schedule and emails you when the price drops or the product is back in stock. Hermes can add, adjust, check and remove them in conversation.

Store: walmart.com.

## Contents

- [Install](#install)
- [How it works](#how-it-works)
- [Tools](#tools)
- [Is this a good price?](#is-this-a-good-price)
- [The watchlist](#the-watchlist)
- [Example prompts](#example-prompts)
- [Credits and errors](#credits-and-errors)
- [What it does on your machine](#what-it-does-on-your-machine)

## Install

```sh
hermes plugins install waltrack
```

Hermes asks for `WALTRACK_API_KEY` during the install. Create a key in the [Waltrack dashboard](https://www.waltrack.dev/app).

Answer yes to `Enable 'waltrack' now?`, or run `hermes plugins enable waltrack` later. The tools join the `waltrack` toolset, which is on by default; turn it on or off in `hermes tools` like any other toolset. They stay hidden from the model until the API key is set.

## How it works

Each tool is one HTTPS call to `https://www.waltrack.dev/api/v1`, authenticated with your key. Waltrack reads prices from Walmart on a schedule and keeps every price it reads. Because that history is shared, a product someone else already tracks comes with months of prices the day you look at it.

```
Hermes  ──tool call──▶  plugin  ──/api/v1/...──▶  waltrack.dev  ──scheduled checks──▶  Walmart
        ◀──JSON──────          ◀──JSON──────────            ──email alerts──▶  you
```

Most tools only read what Waltrack already knows and are free. Each price check of a tracked product (scheduled, or `waltrack_check_now`) costs 1 credit.

## Tools

| Tool | What it does | Input | Credits |
|---|---|---|---|
| `waltrack_search_walmart` | Search walmart.com (sponsored results included) to find a product's item ID. Up to 30 searches per hour. | `query` | free |
| `waltrack_price_history` | Every price Waltrack has read for the item ID over the period (90 days by default), with the lowest, highest and average. Up to 600 reads per hour. | `item_id` | free |
| `waltrack_track_product` | Adds a product to the watchlist by item ID, walmart.com link or walmrt.us short link, with an optional target price and check interval. | `product` | 1 per check |
| `waltrack_list_tracked` | The watchlist with current prices and trends. Filters: `drops`, `target`, `out_of_stock`, `attention`, `paused`. | none | free |
| `waltrack_tracked_product` | One tracked product: price, stock, target, check interval, last error and full price history. | `product_id` | free |
| `waltrack_update_tracking` | Changes the target price, drop and restock alerts, check interval, or pauses and resumes checks. | `product_id` | free |
| `waltrack_check_now` | Checks the price right away, at most once every 5 minutes. | `product_id` | 1 |
| `waltrack_stop_tracking` | Removes the product and its price history from the watchlist. | `product_id` | free |
| `waltrack_account` | Plan, credits left, tracked products and their monthly credit use, alert email cost, readable history, requests left on the free plan. | none | free |

## Is this a good price?

Ask Hermes and it combines two free calls:

1. `waltrack_search_walmart` finds the item ID if you gave a name.
2. `waltrack_price_history` shows where today's price sits between the lowest, highest and average of the last months.

When the product has no history yet, `waltrack_track_product` starts one.

## The watchlist

- **Adding:** `waltrack_track_product` adds a product by item ID, walmart.com link or walmrt.us short link. The first check runs within seconds; `wait: true` returns its result in the same answer.
- **Alerts:** with `target_price`, Waltrack emails the account owner when the price reaches it. With `alert_on_drop`, it emails on every drop and when the product is back in stock. Each alert email costs credits (20 on the free plan, 10 with a pack or Starter, 3 on Pro, 1 on Business); on the free plan, only the first 5 products with an alert send emails.
- **Interval:** `interval_minutes` is 1440 (daily) by default. Faster checks need a credit pack or a paid plan: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
- **Cost:** each check costs 1 credit, so a product checked daily uses about 30 credits a month. Failed checks are refunded. `paused: true` stops the checks and the cost without losing the history.
- **Removing:** `waltrack_stop_tracking` deletes the product and its history; its description tells the model to ask you first.

## Example prompts

- "Is $169 a good price for AirPods Pro on Walmart right now?"
- "Show me the price history of Walmart item 17835006350 over the last 90 days."
- "Track this link and tell me when it drops under $150: https://www.walmart.com/ip/…"
- "Which products on my watchlist are cheaper than when I added them?"
- "Pause all my out-of-stock products."
- "How many Waltrack credits do I have left?"

## Credits and errors

- Searching, history, the watchlist and the account are free. Price checks cost 1 credit each, alert emails a few. The cost is in each tool's description, so the model knows it before it calls. The free plan includes 200 API requests a month and reads the last 30 days of history; a plan or a credit pack lifts both. Plans and prices: [waltrack.dev/pricing](https://www.waltrack.dev/pricing).
- Errors come back to the model as `{"error": "Waltrack: <message>"}` with the API's own message (invalid key, no credits left, rate limit), so it can fix the input instead of stopping. When a scheduled check fails, the reason is in the product's `last_error`.
- Calls time out after 60 seconds.

## What it does on your machine

- **Network:** calls `https://www.waltrack.dev/api/v1` only, with your `WALTRACK_API_KEY`, and refuses a redirect to any other address, so the key never leaves that host. Some calls use credits on your Waltrack account.
- **Credentials:** reads the key only through Hermes's secret scope. It stores nothing.
- **Nothing else:** no files written, no processes started, no telemetry, no self-update. Standard library only, no dependencies.

## Development

```sh
python -m pytest
```

The tests mock the network and run without Hermes installed.

## Contact

- Source: https://github.com/waltrack/hermes-plugin-waltrack
- Waltrack: https://www.waltrack.dev
- Issues: https://github.com/waltrack/hermes-plugin-waltrack/issues

## License

MIT

Walmart® is a registered trademark of Walmart Apollo, LLC. Waltrack is not affiliated with, endorsed or sponsored by Walmart.
