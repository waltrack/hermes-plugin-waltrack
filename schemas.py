"""Tool schemas (what the model reads) and how each tool maps to the API."""

# name: (description, JSON schema of the arguments, "METHOD /path" ("/path" alone is a GET), {argument: API parameter}, fixed parameters)
TOOLS = {
    'waltrack_search_walmart': (
        "Search walmart.com (sponsored results included) to find a product's item ID. Free, up to 30 searches per hour.",
        {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search keywords."
                }
            },
            "required": [
                "query"
            ]
        },
        '/search',
        {'query': 'query'},
        {},
    ),
    'waltrack_price_history': (
        'Price history of a Walmart product: every price Waltrack has read for this item ID, oldest first, with the lowest, highest and average over the period (90 days by default). Free, up to 600 reads per hour; the free plan reads the last 30 days. Empty when nobody tracks the product yet: waltrack_track_product starts the history.',
        {
            "type": "object",
            "properties": {
                "item_id": {
                    "type": "string",
                    "description": "Walmart item ID (the number at the end of a walmart.com/ip/ link)."
                },
                "days": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 730,
                    "description": "History period in days. Default: 90. The free plan reads the last 30."
                }
            },
            "required": [
                "item_id"
            ]
        },
        '/history',
        {'item_id': 'item_id', 'days': 'days'},
        {},
    ),
    'waltrack_track_product': (
        'Add a Walmart product to the watchlist (by item ID, walmart.com link or walmrt.us short link) so Waltrack checks its price on a schedule and emails on drops, restocks, or when it reaches a target price. Each check costs 1 credit (about 30 credits a month when checked daily). Each alert email costs credits too (20 on the free plan, 10 with a pack or Starter, 3 on Pro, 1 on Business); on the free plan only the first 5 products with an alert send emails. The first check runs within seconds; set wait to get its result in the answer.',
        {
            "type": "object",
            "properties": {
                "product": {
                    "type": "string",
                    "description": "Item ID (17835006350), walmart.com product link or walmrt.us short link."
                },
                "target_price": {
                    "type": "number",
                    "description": "Email the account owner when the price goes at or below this amount."
                },
                "interval_minutes": {
                    "type": "integer",
                    "enum": [
                        5,
                        30,
                        60,
                        360,
                        720,
                        1440
                    ],
                    "description": "Minutes between two price checks: 1440 (daily, default), 720, 360, 60, 30 or 5. Faster than daily needs a credit pack or a paid plan: 60 with a pack or Starter, 30 with Pro, 5 with Business."
                },
                "wait": {
                    "type": "boolean",
                    "description": "Answer once the first check is done (up to 45 seconds)."
                }
            },
            "required": [
                "product"
            ]
        },
        'POST /products',
        {'product': 'product', 'target_price': 'target_price', 'interval_minutes': 'interval_minutes', 'wait': 'wait'},
        {},
    ),
    'waltrack_list_tracked': (
        "List the products on the Waltrack watchlist, newest first, with each one's current price, stock, target and recent price trend. Filter by item ID to know whether a product is tracked, or with filter: drops, target, out_of_stock, attention, paused. Free.",
        {
            "type": "object",
            "properties": {
                "item_id": {
                    "type": "string",
                    "description": "Only this item ID."
                },
                "filter": {
                    "type": "string",
                    "enum": [
                        "all",
                        "drops",
                        "target",
                        "out_of_stock",
                        "attention",
                        "paused"
                    ],
                    "description": "Which products: all (default), drops (cheaper than when added), target (at or below the target price), out_of_stock (no offer at the last check), attention (last check failed) or paused."
                },
                "page": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Page number. Default: 1."
                },
                "limit": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 100,
                    "description": "Products per page. Default: 20."
                }
            },
            "required": []
        },
        '/products',
        {'item_id': 'item_id', 'filter': 'filter', 'page': 'page', 'limit': 'limit'},
        {},
    ),
    'waltrack_tracked_product': (
        'Get one tracked product: its latest state (price, stock, target price, check interval, last error) and every price read over the period (90 days by default), including reads made before it was added. Free.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from waltrack_track_product or waltrack_list_tracked."
                },
                "days": {
                    "type": "integer",
                    "minimum": 1,
                    "maximum": 730,
                    "description": "History period in days. Default: 90. The free plan reads the last 30."
                }
            },
            "required": [
                "product_id"
            ]
        },
        '/products/{id}',
        {'product_id': 'id', 'days': 'days'},
        {},
    ),
    'waltrack_update_tracking': (
        'Change how a tracked product is watched: target price (or remove it), email on price drops and restocks, check interval, or pause and resume checks (a paused product uses no credits). Send only what changes. Free.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from waltrack_track_product or waltrack_list_tracked."
                },
                "target_price": {
                    "type": "number",
                    "description": "Email the account owner when the price goes at or below this amount."
                },
                "alert_on_drop": {
                    "type": "boolean",
                    "description": "Email when the price drops or the product is back in stock."
                },
                "interval_minutes": {
                    "type": "integer",
                    "enum": [
                        5,
                        30,
                        60,
                        360,
                        720,
                        1440
                    ],
                    "description": "Minutes between two price checks: 1440 (daily, default), 720, 360, 60, 30 or 5. Faster than daily needs a credit pack or a paid plan: 60 with a pack or Starter, 30 with Pro, 5 with Business."
                },
                "paused": {
                    "type": "boolean",
                    "description": "true stops the checks for now; false resumes them."
                },
                "remove_target_price": {
                    "type": "boolean",
                    "description": "true removes the target price."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'PATCH /products/{id}',
        {'product_id': 'id', 'target_price': 'target_price', 'alert_on_drop': 'alert_on_drop', 'interval_minutes': 'interval_minutes', 'paused': 'paused', 'remove_target_price': 'remove_target_price'},
        {},
    ),
    'waltrack_check_now': (
        "Check a tracked product's price right away instead of waiting for its schedule. Costs 1 credit, at most once every 5 minutes (earlier calls return the product unchanged). A paused product must be resumed first. Set wait to get the new price in the answer.",
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from waltrack_track_product or waltrack_list_tracked."
                },
                "wait": {
                    "type": "boolean",
                    "description": "Answer once the check is done (up to 45 seconds)."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'POST /products/{id}/check',
        {'product_id': 'id', 'wait': 'query:wait'},
        {},
    ),
    'waltrack_stop_tracking': (
        'Remove a product from the watchlist, with its price history. Free. Ask the user before calling it.',
        {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "product_id of a tracked product, from waltrack_track_product or waltrack_list_tracked."
                }
            },
            "required": [
                "product_id"
            ]
        },
        'DELETE /products/{id}',
        {'product_id': 'id'},
        {},
    ),
    'waltrack_account': (
        'Your Waltrack account: plan, credits left (monthly allowance and packs), how many products you track and the credits they use each month, the credits each alert email costs, the days of history you can read and, on the free plan (200 API requests a month), the requests left this month. Free and not counted as a request.',
        {
            "type": "object",
            "properties": {},
            "required": []
        },
        '/account',
        {},
        {},
    ),
}
