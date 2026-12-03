# Changelog

## [5.18.0] - 2026-11-24

### New Methods (58)

- `query_fixed_borrow_penalty_interest`
- `cancel_fixed_borrow_order`
- `get_lp_order_list`
- `get_lp_pay_token_list`
- `get_lp_pay_token_price`
- `get_lp_pool_info`
- `get_lp_pool_list`
- `get_lp_position_list`
- `execute_lp_redeem`
- `execute_lp_stake`
- `execute_prediction_buy`
- `get_prediction_engine_status`
- `get_prediction_event_detail`
- `get_prediction_order_book`
- `get_prediction_order_estimate`
- `get_prediction_order_list`
- `get_prediction_pay_token_list`
- `get_prediction_portfolio_summary`
- `get_prediction_position_history`
- `get_prediction_position_list`
- `get_prediction_price_history`
- `execute_prediction_sell`
- `get_prediction_side_market_list`
- `get_prediction_group_stage_detail`
- `get_prediction_match_list`
- `get_prediction_timeline_stages`
- `get_prediction_token_price`
- `get_asset_detail`
- `get_alpha_asset_list`
- `get_biz_token_details`
- `get_biz_token_list`
- `get_biz_token_price_list`
- `get_alpha_order_list`
- `get_pay_token_list`
- `execute_purchase`
- `get_trade_quote`
- `execute_alpha_redeem`
- `get_ec_order_history`
- `get_ec_active_orders`
- `get_ec_position_info`
- `get_ec_settlements`
- `get_ec_trade_history`
- `get_ec_instruments_info`
- `get_ec_orderbook`
- `submit_ec_quote`
- `cancel_ec_quote`
- `cancel_all_ec_quotes`
- `get_referral_campaign_rewards`
- `get_referral_commission_records`
- `get_referral_user_identity_profile`
- `get_referral_user_invitations`
- `get_launchpool_project_list`
- `get_launchpool_user_activity_log`
- `get_launchpool_user_current_staking`
- `get_launchpool_user_history`
- `get_puzzle_project_list`
- `get_token_splash_project_list`
- `get_token_splash_user_activity_params`

### New Endpoint Keys (58)

- `SpotMarginTrade.QUERY_FIXED_BORROW_PENALTY_INTEREST`
- `SpotMarginTrade.CANCEL_FIXED_BORROW_ORDER`
- `Alpha.GET_LP_ORDER_LIST`
- `Alpha.GET_LP_PAY_TOKEN_LIST`
- `Alpha.GET_LP_PAY_TOKEN_PRICE`
- `Alpha.GET_LP_POOL_INFO`
- `Alpha.GET_LP_POOL_LIST`
- `Alpha.GET_LP_POSITION_LIST`
- `Alpha.EXECUTE_LP_REDEEM`
- `Alpha.EXECUTE_LP_STAKE`
- `Alpha.EXECUTE_PREDICTION_BUY`
- `Alpha.GET_PREDICTION_ENGINE_STATUS`
- `Alpha.GET_PREDICTION_EVENT_DETAIL`
- `Alpha.GET_PREDICTION_ORDER_BOOK`
- `Alpha.GET_PREDICTION_ORDER_ESTIMATE`
- `Alpha.GET_PREDICTION_ORDER_LIST`
- `Alpha.GET_PREDICTION_PAY_TOKEN_LIST`
- `Alpha.GET_PREDICTION_PORTFOLIO_SUMMARY`
- `Alpha.GET_PREDICTION_POSITION_HISTORY`
- `Alpha.GET_PREDICTION_POSITION_LIST`
- `Alpha.GET_PREDICTION_PRICE_HISTORY`
- `Alpha.EXECUTE_PREDICTION_SELL`
- `Alpha.GET_PREDICTION_SIDE_MARKET_LIST`
- `Alpha.GET_PREDICTION_GROUP_STAGE_DETAIL`
- `Alpha.GET_PREDICTION_MATCH_LIST`
- `Alpha.GET_PREDICTION_TIMELINE_STAGES`
- `Alpha.GET_PREDICTION_TOKEN_PRICE`
- `Alpha.GET_ASSET_DETAIL`
- `Alpha.GET_ASSET_LIST`
- `Alpha.GET_BIZ_TOKEN_DETAILS`
- `Alpha.GET_BIZ_TOKEN_LIST`
- `Alpha.GET_BIZ_TOKEN_PRICE_LIST`
- `Alpha.GET_ORDER_LIST`
- `Alpha.GET_PAY_TOKEN_LIST`
- `Alpha.EXECUTE_PURCHASE`
- `Alpha.GET_TRADE_QUOTE`
- `Alpha.EXECUTE_REDEEM`
- `Event.GET_EC_ORDER_HISTORY`
- `Event.GET_EC_ACTIVE_ORDERS`
- `Event.GET_EC_POSITION_INFO`
- `Event.GET_EC_SETTLEMENTS`
- `Event.GET_EC_TRADE_HISTORY`
- `Event.GET_EC_INSTRUMENTS_INFO`
- `Event.GET_EC_ORDERBOOK`
- `Event.SUBMIT_EC_QUOTE`
- `Event.CANCEL_EC_QUOTE`
- `Event.CANCEL_ALL_EC_QUOTES`
- `Referral.GET_REFERRAL_CAMPAIGN_REWARDS`
- `Referral.GET_REFERRAL_COMMISSION_RECORDS`
- `Referral.GET_REFERRAL_USER_IDENTITY_PROFILE`
- `Referral.GET_REFERRAL_USER_INVITATIONS`
- `SpotX.GET_LAUNCHPOOL_PROJECT_LIST`
- `SpotX.GET_LAUNCHPOOL_USER_ACTIVITY_LOG`
- `SpotX.GET_LAUNCHPOOL_USER_CURRENT_STAKING`
- `SpotX.GET_LAUNCHPOOL_USER_HISTORY`
- `SpotX.GET_PUZZLE_PROJECT_LIST`
- `SpotX.GET_TOKEN_SPLASH_PROJECT_LIST`
- `SpotX.GET_TOKEN_SPLASH_USER_ACTIVITY_PARAMS`

### Removed

- **Breaking change:** Removed the `RWAHTTP` and `RWA` SDK interfaces for
  `/v5/rwa/stocks/*`, which are temporarily not supported.

## [5.17.2] - 2026-10-13

### New Methods (20)

- `get_option_asset_info`
- `get_pay_info`
- `get_trade_info_for_analysis`
- `get_portfolio_margin`
- `get_total_members_assets`
- `list_earn_auto_savings`
- `edit_earn_auto_savings`
- `ins_loan_coin_delta_amount`
- `ins_loan_delay_liq_status`
- `get_position_symbol_info`
- `query_fixed_available_inventory`
- `account_fixed_borrow`
- `query_fixed_borrow_contracts`
- `query_fixed_borrow_orders`
- `query_fixed_borrow_market`
- `renew_fixed_borrow`
- `get_spot_margin_trade_flexible_available_inventory`
- `query_borrow_liability`
- `get_spread_max_qty`
- `query_referral_code`

### New Endpoint Keys (20)

- `Account.GET_OPTION_ASSET_INFO`
- `Account.GET_PAY_INFO`
- `Account.GET_TRADE_INFO_FOR_ANALYSIS`
- `Asset.GET_PORTFOLIO_MARGIN`
- `Asset.GET_TOTAL_MEMBERS_ASSETS`
- `Earn.LIST_EARN_AUTO_SAVINGS`
- `Earn.EDIT_EARN_AUTO_SAVINGS`
- `InstitutionalLoan.INS_LOAN_COIN_DELTA_AMOUNT`
- `InstitutionalLoan.INS_LOAN_DELAY_LIQ_STATUS`
- `Position.GET_POSITION_SYMBOL_INFO`
- `SpotMarginTrade.QUERY_FIXED_AVAILABLE_INVENTORY`
- `SpotMarginTrade.ACCOUNT_FIXED_BORROW`
- `SpotMarginTrade.QUERY_FIXED_BORROW_CONTRACTS`
- `SpotMarginTrade.QUERY_FIXED_BORROW_ORDERS`
- `SpotMarginTrade.QUERY_FIXED_BORROW_MARKET`
- `SpotMarginTrade.RENEW_FIXED_BORROW`
- `SpotMarginTrade.GET_SPOT_MARGIN_TRADE_FLEXIBLE_AVAILABLE_INVENTORY`
- `SpotMarginTrade.QUERY_BORROW_LIABILITY`
- `Spread.GET_SPREAD_MAX_QTY`
- `User.QUERY_REFERRAL_CODE`

### Fixed

- Serialize GET list parameters as repeated query keys so signatures match the
  transmitted URL.
- Correct new endpoint documentation links and parameter descriptions.

## [5.17.1] - 2026-09-30

### New Methods (40)

- `get_option_base_coins`
- `get_crypto_loan_fixed_available_inventory`
- `get_crypto_loan_flexible_available_inventory`
- `close_dca_bot`
- `create_dca_bot`
- `close_combo_bot`
- `create_combo_bot`
- `get_combo_detail`
- `get_combo_limit`
- `close_f_grid_bot`
- `create_f_grid_bot`
- `get_f_grid_detail`
- `validate_f_grid_input`
- `batch_create_tax_reports`
- `batch_query_tax_reports`
- `close_f_mart_bot`
- `create_f_mart_bot`
- `get_f_mart_detail`
- `get_f_mart_limit`
- `close_grid_bot`
- `create_grid_bot`
- `query_grid_detail`
- `validate_grid_input`
- `get_convert_detail`
- `get_convert_list`
- `submit_convert`
- `get_multiplier_list`
- `get_market_session`
- `place_stocks_order`
- `cancel_stocks_order`
- `get_stocks_order_detail`
- `get_stocks_positions`
- `create_strategy`
- `create_chase_order_strategy`
- `create_twap_strategy`
- `create_iceberg_strategy`
- `create_pov_strategy`
- `query_strategy_list`
- `query_strategy_order_list`
- `stop_strategy`

### New Endpoint Keys (37)

- `Market.GET_OPTION_BASE_COINS`
- `CryptoLoan.GET_CRYPTO_LOAN_FIXED_AVAILABLE_INVENTORY`
- `CryptoLoan.GET_CRYPTO_LOAN_FLEXIBLE_AVAILABLE_INVENTORY`
- `DCA.CLOSE_DCA_BOT`
- `DCA.CREATE_DCA_BOT`
- `FComboBot.CLOSE_COMBO_BOT`
- `FComboBot.CREATE_COMBO_BOT`
- `FComboBot.GET_COMBO_DETAIL`
- `FComboBot.GET_COMBO_LIMIT`
- `FGridBot.CLOSE_F_GRID_BOT`
- `FGridBot.CREATE_F_GRID_BOT`
- `FGridBot.GET_F_GRID_DETAIL`
- `FGridBot.VALIDATE_F_GRID_INPUT`
- `FHT.BATCH_CREATE_TAX_REPORTS`
- `FHT.BATCH_QUERY_TAX_REPORTS`
- `FMartingaleBot.CLOSE_F_MART_BOT`
- `FMartingaleBot.CREATE_F_MART_BOT`
- `FMartingaleBot.GET_F_MART_DETAIL`
- `FMartingaleBot.GET_F_MART_LIMIT`
- `Grid.CLOSE_GRID_BOT`
- `Grid.CREATE_GRID_BOT`
- `Grid.QUERY_GRID_DETAIL`
- `Grid.VALIDATE_GRID_INPUT`
- `RWA.GET_CONVERT_DETAIL`
- `RWA.GET_CONVERT_LIST`
- `RWA.SUBMIT_CONVERT`
- `RWA.GET_MULTIPLIER_LIST`
- `RWA.GET_MARKET_SESSION`
- `RWA.PLACE_STOCKS_ORDER`
- `RWA.CANCEL_STOCKS_ORDER`
- `RWA.GET_STOCKS_ORDER_DETAIL`
- `RWA.GET_STOCKS_POSITIONS`
- `Strategy.CREATE_STRATEGY`
- `Strategy.CREATE_CHASE_ORDER_STRATEGY`
- `Strategy.QUERY_STRATEGY_LIST`
- `Strategy.QUERY_STRATEGY_ORDER_LIST`
- `Strategy.STOP_STRATEGY`


## [5.18.0] - 2026-07-14

### Added
- **Experimental** `pybit.asyncio` subpackage: async HTTP client (`AsyncHTTP`)
  covering the full v5 REST surface via aiohttp, and an async WebSocket
  client (`AsyncWebsocketClient`) covering the full public / private /
  system-status stream surface (`orderbook_stream`, `ticker_stream`,
  `kline_stream`, `wallet_stream`, `position_stream`, `system_status_stream`,
  …) via the `websockets` library.
  Signing logic is reused from the sync path via `RequestBuilder`, so
  signatures are byte-identical.

  Basic usage:

  ```python
  from pybit.asyncio.unified_trading import AsyncHTTP

  async with AsyncHTTP(testnet=True, api_key="...", api_secret="...") as client:
      resp = await client.get_orderbook(category="linear", symbol="BTCUSDT")
  ```

  The async surface is experimental; class names, method signatures, and
  module layout may change in the next minor release. Pin the version if you
  need stability.

  Optional async dependencies (install with `pip install "pybit[async]"`;
  sync-only users are **not** affected):
  - `aiohttp>=3.10.11,<4`
  - `websockets>=12,<16`

  Importing `pybit.asyncio` without the extras installed raises a single
  `ImportError` with the `pip install "pybit[async]"` hint, rather than a
  cryptic `ModuleNotFoundError` deep inside the package.

  Optional (proxy support only, install with `pip install "pybit[proxy]"`):
  - `websockets_proxy>=0.1.3,<1`

  Notable async-vs-sync differences to be aware of:
  - Pull model instead of callback model: `await ws.recv()` returns each frame.
  - Terminal frame contract: shutdown emits a single sentinel with
    `type="terminal"` and a `reason` code (`"max_reconnect"`,
    `"auth_failed"`, or `"user_close"`). Consumers should treat any
    frame with `type=="terminal"` as "stream is done — stop calling
    `recv()`".
  - `record_request_time=True` returns `(payload, timedelta)`; matches sync.
  - `AsyncHTTP.init_client()` must run inside a running event loop (it creates
    the aiohttp `ClientSession`). Construction is loop-free; the recommended
    lifecycle is `async with AsyncHTTP(...) as client:`.
  - The async logger uses `NullHandler` — configure logging in your app.
  - No binary/multipart upload path yet (`AsyncP2PHTTP.upload_chat_file` raises
    `NotImplementedError` with a clear message).
  - No order-placement-over-WS: `WebSocketTrading` and `WebsocketSpreadTrading`
    are sync-only in this release.

  WebSocket typed stream factories on `AsyncWebsocketClient`:
  - Private (require `channel_type="private"`): `position_stream`,
    `order_stream`, `execution_stream`, `fast_execution_stream`,
    `wallet_stream`, `greek_stream`, `spread_order_stream`,
    `spread_execution_stream`.
  - Public (require `channel_type` in `linear` / `inverse` / `spot` /
    `option`): `orderbook_stream`, `rpi_orderbook_stream`, `trade_stream`,
    `ticker_stream`, `kline_stream`, `all_liquidation_stream`,
    `lt_kline_stream`, `lt_ticker_stream`, `lt_nav_stream`,
    `insurance_pool_stream`, `price_limit_stream`.
  - System (`channel_type="misc/status"`): `system_status_stream`.
  - Raw shortcuts (accept full topic strings, chunk spot to
    `SPOT_MAX_CONNECTION_ARGS`): `spot_kline_stream`, `futures_kline_stream`.
  - `user_futures_stream` / `user_spot_stream` are kept as compatibility
    aliases from the initial release; `order_stream` supersedes both.

  Endpoints not yet implemented on the async client:
  - `AsyncP2PHTTP.upload_chat_file` (multipart uploads; use the sync client)
  - `WebSocketTrading` (place / amend / cancel over WS; use the sync client)
  - `WebsocketSpreadTrading` (spread trading over WS; use the sync client)

  Extra HTTP hooks (undocumented in `README`, listed here for completeness):
  - `proxy=` — proxy URL forwarded to `aiohttp` per-request and to
    `websockets_proxy` for the WS client (extras: `pip install pybit[proxy]`).
  - `trace_configs=` — list of `aiohttp.TraceConfig` for latency/telemetry
    observers; passed straight into `ClientSession`.

### Changed
- `SpreadHTTP` public methods gained a `spread_` prefix to avoid namespace
  collisions with sibling HTTP mixins under `unified_trading.HTTP`
  (e.g. `get_trade_history` → `spread_get_trade_history`). This is a
  breaking rename for callers of the affected methods; update call sites
  when upgrading.

### Fixed
- Sync client: `recv_window` bump on `retCode == 10002` now propagates to
  subsequent retries via `_RetryableRequestError` (was silently discarded
  by a local variable, so the retry hit the same skew and failed again).
- Sync client: `X-Bapi-Limit-Reset-Timestamp` is now optional in the
  10006 rate-limit path; when absent, falls back to a ~2s delay
  (previously raised `KeyError` on responses that omit the header).
- Sync client: response error code is now read from `retCode` with a
  fallback to legacy `ret_code`, and `retMsg` / `ret_msg` are treated
  symmetrically — legacy P2P/OTC shapes are no longer silently returned
  as "success" when they carry a non-zero legacy code.
- Sync client: `_log_request` now redacts `X-BAPI-API-KEY` and
  `X-BAPI-SIGN` before writing to the debug log (parity with async).
- `AssetHTTP.get_fiat_balance` / `get_fiat_reference_price` removed:
  these were duplicates of `FiatHTTP` methods hitting the same URLs and
  were only reachable via MRO ordering — behavior is unchanged for
  callers who continue to use the aggregated `unified_trading.HTTP`.

## [5.17.0] - 2026-07-08

### Changed
- `WebSocketTrading.place_order` / `amend_order` / `cancel_order` and the
  three `*_batch_order` variants now accept an optional `error_callback`
  parameter. When provided, it is invoked for responses with
  `retCode != 0` (previously such frames were logged at `error` and
  silently dropped, so the success `callback` never saw them). When
  omitted, error frames are logged at `warning` and dropped — preserving
  the previous default behavior. User callbacks are now wrapped in
  `try/except` so an exception inside a callback no longer tears down
  the WS read thread. Frames whose `reqId` has no registered callback
  (stray / duplicate / post-restart) are logged at `warning` and dropped
  instead of raising `KeyError` on the read thread.

  Migration: to observe order errors, pass `error_callback=` alongside
  `callback=`:

  ```python
  ws.place_order(callback=on_ack, error_callback=on_err, ...)
  ```

### New Methods (64)
- `get_affiliate_sub_list()`
- `add_liquidity()`
- `add_margin()`
- `claim_liquidity_interest()`
- `get_advance_earn_order()`
- `get_advance_earn_position()`
- `get_advance_earn_product()`
- `get_advance_earn_product_extra_info()`
- `get_double_win_leverage()`
- `get_earn_apr_history()`
- `get_fixed_term_order()`
- `get_fixed_term_position()`
- `get_fixed_term_product()`
- `get_hold_to_earn_product()`
- `get_hold_to_earn_yield_history()`
- `get_liquidity_mining_liquidation_records()`
- `get_liquidity_mining_orders()`
- `get_liquidity_mining_positions()`
- `get_liquidity_mining_products()`
- `get_liquidity_mining_yield_records()`
- `get_rwa_nav_chart()`
- `get_rwa_order_list()`
- `get_rwa_position_list()`
- `get_rwa_product_list()`
- `get_smart_leverage_redeem_est_amount_list()`
- `get_token_daily_yield()`
- `get_token_historical_apr()`
- `get_token_hourly_yield()`
- `get_token_order_list()`
- `get_token_position()`
- `get_token_product()`
- `list_earn_coupons()`
- `modify_earn_position()`
- `place_advance_earn_order()`
- `place_fixed_term_order()`
- `place_rwa_order()`
- `place_token_order()`
- `pwm_asset_trend()`
- `pwm_claim()`
- `pwm_create_custom_plan()`
- `pwm_fund_nav()`
- `pwm_fund_transfer()`
- `pwm_get_new_plan_detail()`
- `pwm_get_plan_detail()`
- `pwm_inst_create_fund()`
- `pwm_inst_create_investment_plan()`
- `pwm_inst_create_sub_account()`
- `pwm_inst_get_investment_plans()`
- `pwm_inst_list_funds()`
- `pwm_inst_list_orders()`
- `pwm_inst_manage_investment_plan()`
- `pwm_inst_manage_order()`
- `pwm_inst_settle_profit()`
- `pwm_invest_more()`
- `pwm_list_investment_plans()`
- `pwm_list_order()`
- `pwm_list_product_cards()`
- `pwm_query_fund_transfer_result()`
- `pwm_redeem()`
- `pwm_subscribe()`
- `redeem_fixed_term()`
- `reinvest_liquidity()`
- `remove_liquidity()`
- `set_fixed_term_auto_invest()`

## [5.16.1] - 2026-07-07
- *Release:* Add autoRelease

## [5.16.0] - 2026-04-18

### Added
- *New group:* P2P HTTP endpoints
  - `get_account_information()`
  - `get_ads_list()`
  - `get_ad_details()`
  - `update_ad()`
  - `remove_ad()`
  - `get_orders()`
  - `get_pending_orders()`
  - `get_counterparty_info()`
  - `get_order_details()`
  - `release_assets()`
  - `mark_as_paid()`
  - `get_chat_messages()`
  - `upload_chat_file()`
  - `send_chat_message()`
  - `post_new_ad()`
  - `get_online_ads()`
  - `get_user_payment_types()`
  - `query_chat_session_list()`
  - `send_message()`
  - `get_message_list()`


## [5.15.0] - 2026-03-27

Formally release changes from the pre-releases: 5.15.0rc1, 5.15.0rc2.

In addition:

### Fixed
- HTTP retry logic for retriable Bybit API errors, so that retryable `retCode`s now perform another request instead of raising `Exception: Retryable error occurred, retrying...`
- HTTP retry logic for `retCode` `10002`, so that the expanded `recv_window` is carried into the next retry attempt
- WebSocket `exit()` so that it cancels the scheduled custom ping and does not raise `WebSocketConnectionClosedException` after shutdown
- WebSocket connect and exit loops so that they do not busy-wait on socket state changes


## [5.15.0rc2] - 2026-03-18

### Added
- Account HTTP endpoint `set_delta_mode()`
- Asset HTTP endpoints
  - `get_asset_overview()`
  - `get_funding_acc_history()`
- Fiat convert HTTP endpoints
  - `get_fiat_balance()`
  - `get_fiat_trading_pair_list()`
  - `get_fiat_convert_history()`
  - `request_a_quote_fiat_convert()`
  - `get_fiat_reference_price()`
  - `confirm_a_quote_fiat_convert()`
  - `get_fiat_convert_status()`
- Broker HTTP endpoints
  - `get_broker_all_rate_limits()`
  - `get_broker_rate_limit_cap()`
  - `set_broker_rate_limit()`
- Crypto Loan HTTP endpoint `get_max_loan_amount_new_crypto_loan()`
- Position HTTP endpoint `confirm_new_risk_limit()`
- Spot Margin Trading HTTP endpoint `spot_margin_trade_get_currency_data()`
- User HTTP endpoints
  - `sign_agreement()`
  - `get_friend_referrals()`

### Changed
- Account HTTP endpoint `set_no_convert_repay()` to `manual_no_convert_repay()`, to match the API's current semantics
- Account HTTP endpoint `get_instruments_info()` to `get_account_instruments_info()`, to avoid ambiguity with other product groups
- Account HTTP endpoint `set_hedging_mode()` so that its arg is `setHedgingMode` with values `ON` or `OFF`
- Spread Trading HTTP endpoint names to be prefixed with `spread_`, to avoid clashing with the unified trading methods


## [5.15.0rc1] - 2026-03-14

### Changed
- Dropped Python 3.6 to 3.9 support, as these versions have reached EOL
- `pybit` now requires Python 3.10 or higher


## [5.14.0] - 2026-02-06

Formally release changes from the pre-releases: 5.14.0rc0, 5.14.0rc1, 5.14.0rc2.

In addition:

### Added
- Account HTTP endpoints
- Earn HTTP endpoints
- *New group:* Fiat HTTP endpoints
- Institutional Loan HTTP endpoints
- Market HTTP endpoints
- *New group:* RFQ HTTP endpoints
- Spot Margin Trading HTTP endpoints
- User HTTP endpoints

### Changed
- HTTP endpoint `set_limit_price_action()` so that you cannot pass any args, as this endpoint doesn't support any request parameters


## [5.14.0rc2] - 2026-01-12

### Added
- HTTP endpoints
  - `get_auto_repay_mode()`
  - `set_auto_repay_mode()`


## [5.14.0rc1] - 2026-01-09

### Added
- System WebSocket stream: `system_status_stream` (which uses a new channel type: `channel_type="misc/status"`)

### Fixed
- WebSocket `insurance_pool_stream` subscription
- WebSockets `insurance_pool_stream`, `price_limit_stream` to validate `channel_type` so that the correct WebSocket URL is used to connect


## [5.14.0rc0] - 2025-12-31

### Added
- Asset HTTP endpoints for small balance (dust) conversion
- Exchange Broker HTTP endpoints 
- Affiliate HTTP endpoint `get_affiliate_user_list()`
- Crypto Loan (New) HTTP endpoints
- HTTP endpoint `get_price_limit()`
- Position HTTP endpoints: `move_position()`, `get_move_position_history()`, `get_closed_options_positions()`
- `get_tiered_collateral_ratio()`, which is more detailed than existing `get_collateral_info()`
- Trading HTTP endpoint: `pre_check_order()` for checking margin before placing an order
- `get_system_status()` HTTP endpoint
- Public market WebSocket streams `rpi_orderbook_stream`, `insurance_pool_stream`, `price_limit_stream`

### Deprecated
- Crypto Loan (Old) HTTP endpoints


## [5.13.0] - 2025-11-05

### Added
- HTTP API: `get_withdrawal_address_list`, `get_exchange_entity_list` endpoints
- WebSocket API: `unsubscribe` function, to unsubscribe from topics whilst keeping the same connection. See the [example file](https://github.com/bybit-exchange/pybit/blob/master/examples/websocket_unsubscribe_example.py) for usage.

### Fixed
- WebSocket API: `tld` arg is now applied to the private WebSocket connection (ie, `channel_type="private"`)
- WebSocket API: `fast_execution_stream` topic throwing exception upon subscription


## [5.12.0] - 2025-09-29

### Added
- [API Rate limit](https://bybit-exchange.github.io/docs/v5/rate-limit) HTTP endpoints. *Note that these are only useful to Institutional users.* 
- Support for API URLs for the EU and Kazakhstan


## [5.11.0] - 2025-05-26

### Added
- [Spread Trading](https://bybit-exchange.github.io/docs/v5/spread/market/instrument) HTTP API methods and WebSockets. See the [example file](https://github.com/bybit-exchange/pybit/blob/master/examples/websocket_http_example_spread_trading_quickstart.py) for implementation. 


## [5.10.1] - 2025-04-08

### Fixed
- HTTP args `retry_codes` and `ignore_codes`


## [5.10.0] - 2025-03-13

### Added
- `all_liquidation_stream` WebSocket topic.
- Batch WebSocket order methods: `place_batch_order`, `amend_batch_order`, `cancel_batch_order`
- HTTP API methods for [Convert](https://bybit-exchange.github.io/docs/v5/asset/convert/guideline), [Earn](https://bybit-exchange.github.io/docs/v5/earn/product-info), and [Crypto Loan](https://bybit-exchange.github.io/docs/v5/crypto-loan/collateral-coin).

### Changed
- Renamed the arg `callback_function` in the WebSocket class to `_callback_function` as it's intended to be private and is not useful to the user. This is not the `callback_function` arg you pass when subscribing to a WebSocket topic. ([https://github.com/bybit-exchange/pybit/issues/270](#270))
- Allow passing `None` as a value to an HTTP request, which results in the parameter being removed the final request sent.

### Deprecated
- `liquidation_stream` WebSocket topic.


## [5.9.0] - 2025-01-27

Thanks goes to [Kamsby](https://github.com/Kamsby), [kolya5544](https://github.com/kolya5544), and [LordGhostX](https://github.com/LordGhostX) for contributing to this release.

### Added
- Add `fast_execution_stream` WebSocket
- Add `tld` arg to WebSocket. TLD stands for top-level domain.
- Add `delete_sub_uid` and `get_all_sub_api_keys` – user-related HTTP endpoints
- Add `spot_margin_trade_get_historical_interest_rate` – a spot margin HTTP endpoint
- Add `add_or_reduce_margin` – a position HTTP endpoint
- Add `get_transferable_amount` – an account-related HTTP endpoint to complement `get_wallet_balance`
- Add `get_exchange_broker_earnings` (see Deprecated)

### Deprecated
- `get_broker_earnings` HTTP endpoint. Instead use `get_exchange_broker_earnings`.

### Removed
- All modules under the `legacy` subpackage. All these APIs are offline by this point and their functionality is covered by the V5 API / Unified Trading Account.


## [5.8.0] - 2024-06-26
### Added
- [WebSocket Trading](https://bybit-exchange.github.io/docs/v5/websocket/trade/guideline) support
- Add `get_contract_transaction_log`


## [5.7.0] - 2024-04-11
### Added
- [Demo Trading](https://bybit-exchange.github.io/docs/v5/demo) support 
- Add methods for the [Institutional Loan](https://bybit-exchange.github.io/docs/v5/otc/margin-product-info) endpoints
- Add [Account](https://bybit-exchange.github.io/docs/v5/account/wallet-balance) methods `repay_liability()`, `set_collateral_coin()`, `batch_set_collateral_coin()`
- `tld` arg for users in The Netherlands and Hong Kong for `HTTP` sessions

### Fixed
- Options WebSocket failing to maintain connection (https://github.com/bybit-exchange/pybit/issues/164)


## [5.6.1] - 2023-10-09
### Changed
- Improved the IP rate limit error message to indicate that an HTTP status code 403 may also mean that the IP address was identified as being from the USA – all requests from USA IPs are [banned](https://t.me/BybitAPI/180420) by Bybit.


## [5.6.0] - 2023-09-28
### Added
- Add RSA authentication for HTTP and WebSocket (choose "Self-generated API Keys" when [creating](https://testnet.bybit.com/app/user/api-management) an API key)
  - To use it, pass `rsa_authentication=True` along with your `api_key` and `api_secret`
    - Your `api_key` is given to you after inputting your public key (RSA) into Bybit's API management system
    - Your `api_secret` is the private key (RSA) you generate
  - Learn more [here](https://www.bybit.com/en-US/help-center/bybitHC_Article?id=000001923&language=en_US)
  - See examples files: [HTTP](https://github.com/bybit-exchange/pybit/blob/master/examples/http_example_rsa_authentication.py) and [WebSocket](https://github.com/bybit-exchange/pybit/blob/master/examples/websocket_example_rsa_authentication.py)
- Add the `HTTP` method `get_server_time()`
- Add `HTTP` methods for spot margin trading
- Add `HTTP` method `get_long_short_ratio()`
- Add optional `private_auth_expire` arg for WebSocket (https://github.com/bybit-exchange/pybit/pull/154)

### Deprecated
- The `HTTP` method `enable_universal_transfer_for_sub_uid()`

### Fixed
- Improve `close_position` logic

## [5.5.0] - 2023-07-17
### Added
- `helpers.py` which includes the `Helpers` class and the `close_position` method, which can be imported and employed like so:
```python
from pybit.helpers import Helpers
my_helper = Helpers(session)  # your HTTP session object (eg, from pybit.unified_trading import HTTP)
print(my_helper.close_position(category="linear", symbol="BTCUSDT"))
```

## [5.4.0] - 2023-06-23
### Added
- The following new endpoints to `unified_trading`:
  - `get_broker_earnings`
  - `get_announcement`
  - `get_pre_upgrade_order_history`
  - `get_pre_upgrade_trade_history`
  - `get_pre_upgrade_closed_pnl`
  - `get_pre_upgrade_transaction_log`
  - `get_pre_upgrade_option_delivery_record`
  - `get_pre_upgrade_usdc_session_settlement`
  - `get_affiliate_user_info`
  - `get_uid_wallet_type`


## [5.3.0] - 2023-05-19
### Added
- Multiple symbol support for WebSocket topics (pass `symbol` as a list)
- Extra logging (log response headers) when passing `log_requests=True`
- Argument `return_response_headers` for `HTTP` to allow returning the response headers to the user

### Modified
- Add response headers to exceptions

### Fixed
- Update PyPI package's python version so that only =>3.9 is supported to prevent the error: `TypeError: 'type' object is not subscriptable`
- Fix API rate limit handling
- Remove unnecessary `print` statements in two methods


## [5.2.0] - 2023-04-18
### Added
- New asset endpoints: `set_deposit_account()`, `get_internal_deposit_records()`, `get_withdrawable_amount()`

### Fixed
- Ensure that `legacy` submodule is packaged by `setup.py`
- Fix non-UTA (normal account) spot margin trading endpoints
- Fix wrong request method for `set_dcp()`


## [5.1.1] - 2023-04-06
### Added
- HTTP endpoints to the `copy_trading` module

### Modified
- Docstrings in the `copy_trading` module to make it easier to find the API documentation for reference
- Example files

### Fixed
- `ticker_stream` method in the `unified_trading` module, which was subscribing to the wrong WebSocket topic


## [5.0.0] - 2023-04-03
This version upgrades pybit to Bybit's [version 5 (v5) APIs](https://bybit-exchange.github.io/docs/v5/intro). It supports both [Unified Trading Accounts](https://www.bybit.com/en-US/help-center/s/article/Introduction-to-Bybit-Unified-Trading-Account) (UTA) and non-UTA accounts. Bybit is not expected to develop any more major API versions in the future, so Bybit's v5 API (and subsequently, pybit's 5.0.0) is expected to be supported in the long-term.

See the [examples folder](https://github.com/bybit-exchange/pybit/tree/master/examples) for examples on how to interact with the latest modules.

### Added
- Bybit's v5 HTTP and WebSocket APIs in the `unified_trading` module. See what markets All-In-One V5 API supports in the [upgrade guide](https://bybit-exchange.github.io/docs/v5/upgrade-guide).

### Modified
- Non-v5 modules like `copy_trading`, `usdc_options`, and `usdc_perpetuals` to continue to work from a `legacy` subpackage. Import like so: `from pybit.legacy.copy_trading import HTTP
`. These modules are maintained because they are currently not supported by the v5 API; see the [upgrade guide](https://bybit-exchange.github.io/docs/v5/upgrade-guide).

### Removed
- Various legacy modules which have been superseded by the v5 API via the `unified_trading` module

### Fixed
- Tests for V5 endpoints


## [3.0.0rc5] - 2023-02-02
### Added
- `copy_trading` module for the [Copy Trading](https://bybit-exchange.github.io/docs/copy_trading/) HTTP API and WebSocket

### Modified
- `requirements.txt` to require the latest version of `websocket-client`: `1.5.0`.
  - If you are facing any problems with the WebSocket, ensure you upgrade to the right version of the dependency and try again. Upgrade like so: `python -m pip install -r requirements.txt`
- WebSocket pings (again)


## [3.0.0rc4] - 2023-01-31
### Modified
- How WebSocket pings are sent in an effort to keep connections open longer

## [3.0.0rc3] - 2023-01-27
### Fixed
- Failure to resubscribe to private spot topics when reconnecting WebSocket

### Modified
- WebSocket error handling

## [3.0.0rc2] - 2023-01-05
### Fixed
- Failure to pass request parameters in certain methods


## [3.0.0rc1] - 2023-01-04
### Fixed
- Wrong endpoint paths in `spot`

### Modified
- Refactored WebSocket's `test` arg to `testnet`
- Hardcoded WebSocket arguments into the child class the user accesses – meaning the user can easily see them, and IDEs should autocomplete them
  - (For v3 WebSockets only: `contract`, `unified_margin`, `spot`)


## [3.0.0rc0] - 2022-12-28
This version upgrades pybit to Bybit's version 3 (v3) APIs. Some old API modules are maintained due to lack of or only partial support in v3. Method names have been improved and conform to an intuitive standard.

Future modules will be removed as Bybit's APIs are further unified so that they may be accessible from just one or two modules which should generally be divided by account type (eg, unified margin) rather than by market type (eg USDT perpetual).

This is a pre-release, as indicated by the `rc` (release candidate) in the version number. Future versions may have breaking changes. An imminent major version of the Bybit API will introduce major changes before these v3 APIs make it to the production version.

### Added
- Bybit's main v3 HTTP and WebSocket APIs:
  - `contract` – inverse perpetuals, inverse futures, USDT perpetuals, and USDC options
  - `unified_margin` – USDT perpetuals and USDC options

### Modified
- `spot` to use v3 HTTP API and WebSocket APIs
- `account_asset` to use v3 HTTP API

### Removed
- `usdt_perpetual` because it is now accessible via `contract` and `unified_margin`


## [2.4.1rc0] - 2022-10-07
### Modified
- `is_connected()` and the WebSocket reconnection logic. 


## [2.4.1] - 2022-10-07
- See below release candidates for further changes.

### Fixed
- Wrong endpoint path in `usdc_perpetual.py`
- Wrong endpoint path in `account_asset.py`


## [2.4.0rc1] - 2022-09-20
### Fixed
- USDC API's timestamp parameter


## [2.4.0rc0] - 2022-09-15
### Modified
- The way in which the WebSocket handles errors, improving general usage and debugging (tracebacks) as well as clearly defining under which errors should the WebSocket attempt reconnection.

### Fixed
- USDC API's timestamp parameter to avoid the occasional ret_msg: error sign!


## [2.4.0] - 2022-07-26
### Added
- `HTTP` methods for account asset's [universal transfer API](https://bybit-exchange.github.io/docs/account_asset/#t-enableuniversaltransfer)

### Fixed
- USDC API to use the user's set `recv_window`

### Modified
- Did some internal code reorganisation


## [2.3.1] - 2022-07-20
### Modified
- The `ping_interval` to 20 seconds to ensure WebSocket connection stability

## [2.3.0] - 2022-06-24
### Added
- `HTTP` methods for the spot API's [Leveraged Token](https://bybit-exchange.github.io/docs/spot/#t-ltinfos) and [Cross Margin](https://bybit-exchange.github.io/docs/spot/#t-crossmargintrading) endpoints
- `agentSource` parameter when sending requests to place spot orders, which uses the `referral_id` argument, so that affiliates can track orders


## [2.2.3] - 2022-06-22
- There was a packaging problem with the previous version. There are no changes compared with 2.2.2.


## [2.2.2] - 2022-06-22 [YANKED]
- See below release candidates for further changes. TLDR: Improved WebSocket stability and reconnection logic.

### Added
- `retries` argument so that users specify how many times the WebSocket tries to reconnect upon disconnection
  - The default is `10`. To retry forever, set it to `0`. pybit will wait 1 second between each retry.

### Modified
- Improved the logging around WebSocket disconnection


## [2.2.2rc2] - 2022-06-15
### Added
- WebSocket topic resubscription so that when a WebSocket connection is dropped and then reconnected it should resume pushing the same data as before. Essentially, completes the expected functionality of reconnecting to the WebSocket.

### Modified
- `is_connected()` function to work with modules that utilise >1 WebSocket connections


## [2.2.2rc1] - 2022-06-10
### Added
- `is_connected()` function to `WebSocket` class so that you can check if your WebSocket connection is alive

### Fixed
- Bug where, upon WebSocket disconnection, pybit rapidly tries to re-establish the connection, which results in being banned by the CDN for malicious activity

## [2.2.2rc0] - 2022-06-10
### Modified
- Improved HTTP error handling and logging to ease troubleshooting

## [2.2.1] - 2022-06-07
### Modified
- `usdt_perpetual` -> `get_risk_limit()` to not require authentication

### Fixed
- `usdt_perpetual` -> `add_reduce_margin()` to use the correct request method

## [2.2.0] - 2022-05-25
### Added
- USDC options `WebSocket` and `HTTP` classes
- Deposit/withdrawal endpoints to `account_asset` module

## [2.1.2] - 2022-05-05
### Fixed
- Initiating a WebSocket object without an `api_key` or `api_secret` for objects that create multiple WebSocket connections
- Error thrown when processing WebSocket orderbook

## [2.1.1] - 2022-04-30
### Added  
- USDC perpetual `WebSocket` and `HTTP` classes
- USDT perpetual `extended_user_trade_records()` method

### Modified
- Expose all WebSocket arguments to users (fixing the previous "wonky and unintuitive" implementation by simplifying the inheritance design)
- See below release candidates for details.

## [2.1.1rc0] - 2022-04-14
### Modified
- Added arg (`trace_logging`) to enable websocket-client's trace logging, which reveals extra debug information regarding the websocket connection, including the raw sent & received messages
  - Note: the code implementation is a little wonky and unintuitive, and will be refined as much as possible before the proper release - although the functionality will remain the same.

## [2.1.0] - 2022-04-08
### Fixed
- The processing of `instrument_info` WebSocket messages so that the user receive a `"type": "snapshot"` every time, rather than having to do their own delta/snapshot processing 
- Fix `AttributeError: '_FuturesWebSocketManager' object has no attribute 'endpoint'` when attempting reconnect


## [2.0.1] - 2022-03-17
### Added
- `record_request_time` arg to `HTTP` classes which, if true, returns the response dictionary in a tuple with the request elapsed time - as recorded by `requests`

### Changed
- `websocket_example.py` to demonstrate callbacks clearly
- the license to reflect the transition to bybit-exchange

### Fixed
- `JSONDecodeError` when trying to subscribe to a spot private WebSocket stream

## [2.0.0] - 2022-03-09
### Added
- New modules for each API as part of a restructuring effort: `inverse_perpetual.py`, `usdt_perpetual.py`, `spot.py`, and more
  - see the [README](https://github.com/bybit-exchange/pybit/blob/master/README.md) for how to import these new modules 
  - `HTTP` and `WebSocket` classes within each applicable module
  - These classes use inheritance to reflect the structure of the Bybit APIs - due to the division of endpoints along the lines of different market types
  - This means that different classes can share their common endpoints, such as `api_key_info()`, whilst keeping their distinctive endpoints like `get_active_order()` separate
  
### Changed
- `WebSocket` functionality to use callbacks instead of polling
  - This means that instead of polling `ws.fetch()` for your latest WebSocket messages, you can now simply define a function (`my_callback_function`), and pass this as an argument upon subscribing to your chosen topic
    - see the [example file](https://github.com/bybit-exchange/pybit/blob/master/examples/websocket_example.py) for more information
  - This also removes the need to remember topic names and JSON formats, as you now directly call a class method to subscribe
  - There is also a `custom_topic_stream` method which can be used if a new WebSocket topic has been released by Bybit, but it's not been added to `pybit` yet
- `HTTP` classes will now instantiate a new HTTP session for each API (Spot (`spot.HTTP`), Account Asset (`account_asset.HTTP`), etc)
  - this is due to the restructuring of `pybit` to use class inheritance
- Generally, the restructuring has allowed a great amount of segregation of the internal code to occur, which will allow for easier future development
  
### Removed
- The `WebSocket` class from the `__init__.py` file, which was imported like so: `from pybit import WebSocket`
  - This is because of the aforementioned functionality changes, which also have the potential to improve performance (as a core no longer needs to be occupied polling `ws.fetch()`)
- However, the `HTTP` class was not removed from `__init__.py` in an effort to provide a unified alternative
  - Despite this, we would recommend preferring the market-specific modules

## [1.3.6] - 2022-02-28
### Changed
- Added `query_trading_fee_rate()`

## [1.3.5] - 2022-01-12
### Changed
- `position_mode_switch()` to support USDT perp: `/private/linear/position/switch-mode`


## [1.3.4] - 2021-12-30
### Added
- `endpoint` arg to `get_active_order()`

### Fixed
- A WebSocket test case, by raising an exception instead of logging

## [1.3.3] - 2021-12-24
- Improve `get_risk_limit()`
  - Fixed: call this endpoint without authentication
  - Supported `endpoint` argument for `my_position()`, allowing the user to call this method without supplying a symbol
    - `symbol` is not a required parameter for these endpoints, but pybit typically relies on it for deciding which endpoint to call

## [1.3.2] - 2021-11-05
- Enabled WebSocket `fetch()` to handle multiple position sides from linear perp symbols
- Fixed `fetch()` for private spot WebSocket
- Supported `endpoint` argument for `my_position()`, allowing the user to call this method without supplying a symbol
  - `symbol` is not a required parameter for these endpoints, but pybit typically relies on it for deciding which endpoint to call
- See below release candidates for details.

## [1.3.2rc2] - 2021-11-03
### Modified
- Alter the spot endpoint paths used for `get_active_order()` and `query_active_order()`

## [1.3.2rc1] - 2021-10-25
### Modified
- Fixed failure to load subscriptions when provided in as JSON strings

## [1.3.2rc0] - 2021-10-19
### Modified
- Fixed the spot auth WebSocket to ensure subscriptions are not required

## [1.3.1] - 2021-10-07
### Modified
- Fixed methods like `query_symbol()` (which have no API parameters) not working following the spot update

## [1.3.0] - 2021-09-24
### Added
- Implemented the Spot API in `HTTP`
- Implemented the Account Asset API in `HTTP`
- Implemented the Spot WebSocket in `WebSocket`

## [1.2.1] - 2021-07-15
### Removed
- Removed `position_mode_switch()` as the endpoint has not been released to mainnet yet

## [1.2.0] - 2021-07-09

### Added

- Added new `HTTP` methods for new endpoints
- Added new paths for existing methods

### Modified

- Fixed some old paths

### Deprecated

- `is_linear` argument in `get_risk_limit()`

## [1.1.19] - 2021-06-15

### Added

- Added some logic to decide if there is 'order_book' in order book snapshot push for WebSocket

## [1.1.18] - 2020-03-23

### Added

- Added `ignore_codes` argument to `HTTP` for status codes to not raise any errors on.

## [1.1.17] - 2020-03-21

### Modified

- Removed extra suffix definition block in `place_conditional_order`.
- Changed logger functionality so that it won't overwrite user's preferred logging settings.
- Fixed wrong number of arguments error inside WebSocket `on_message`, `on_close`, `on_open`, `on_error`.

## [1.1.16] - 2020-03-21

### Modified

- Fixed typo errors on endpoint urls.

## [1.1.15] - 2020-03-21

### Added

- Added support for futures endpoints on `HTTP` (using `isdigit` to detect futures symbols).

### Modified

- Using `get` method for `dict` for symbol check instead of calling by key.
- `endpoint` on `HTTP` will now default to https://api.bybit.com if no argument.
- `retry_codes` is now user-definable in the `HTTP` arguments.
- All logging is now on `DEBUG` level—user will need to manually set `logging_level` to `DEBUG`.
- Added attempted request to `FailedRequestError` and `InvalidRequestError` for improved error logging.

## [1.1.14] - 2020-02-06

### Modified

- Fixed unexpected `tuple` generation for status codes on `InvalidRequestError` and
  `FailedRequestError`.
- Fixed how `Websocket` handles incoming `orderBook` data due to Bybit's topic naming changes.

## [1.1.13] - 2020-02-01

### Modified

- `requests` will use `JSONDecodeError` from `simplejson` if it is available—`pybit` will now do the same to prevent
  errors.
- Fixed a bug where `HTTP` retry would crash on rate limit reached due to undefined variable.
- Improved `InvalidRequestError` and `FailedRequestError` to include error codes and times.

## [1.1.12] - 2020-01-20

### Modified

- `WebSocket` will now temporarily differentiate between inverse and linear endpoints for the 'order' topic
  since incoming data has differing keys.

## [1.1.11] - 2020-01-12

### Added

- `WebSocket` now has `purge_on_fetch` (defaults to `True`), which allows the user to keep data between fetches.

### Modified

- Fixed a bug on 'stop_order' for `WebSocket` that would prevent data from being appended due to deprecation 
  of `stop_order_id`.

## [1.1.10] - 2020-01-08

- See release candidates for details.

## [1.1.10rc0] - 2020-01-05

### Modified

- Rewrote if-condition on `_on_message` in `WebSocket` class to check for linear or non-linear position data.

## [1.1.9] - 2020-12-20

### Modified

- Added ability to handle `from` using `from_time` and `from_id` arguments since `from` is a
  reserved keyword.
- Removed `ignore_retries_for` from `HTTP`. `pybit` now uses a standard list of non-critical errors that can
  be retried.
- Added argument `retry_delay` for `HTTP`—allows user to add a custom retry delay for each retry.

## [1.1.8] - 2020-11-21

- See release candidates for details.

## [1.1.8rc4] - 2020-11-14

### Modified

- Fixed raise error missing argument for `FailedRequestError` upon max retries.
- Modified API endpoints to saistfy requirements for upcoming endpoint deprecation,
  see the [API Documentation](https://bybit-exchange.github.io/docs/inverse/#t-introduction)
  for more info.
- Updated `WebSocket` class to properly handle `candle` from USDT perpetual streams.
- Updated `WebSocket` class to return a copy of the collected data, preventing establishing
  a reference.
- Updated `WebSocket` class to properly handle linear (USDT) orderbook data.
- Performance improvements.

## [1.1.8rc3] - 2020-11-12

### Modified

- Changed `ignore_retries_for` default argument to be empty tuple to prevent error.

## [1.1.8rc2] - 2020-10-27

### Added

- Added `ignore_retries_for` argument to `HTTP` `auth` method, allowing the user
  to choose which error codes should NOT be retried.

## [1.1.8rc1] - 2020-10-27

### Added

- `FailedRequestError` and `InvalidRequestError` now have `message` and `status_code`
  attributes.

## [1.1.8rc0] - 2020-10-27

### Added

- Will now catch and handle `requests.exceptions.ConnectionError`.

## [1.1.7] - 2020-10-21

### Added

- Added `recv_window` error handler to `HTTP` `auth` method.
- Will now catch and handle `requests.exceptions.SSLError`.

## [1.1.6] - 2020-10-09

### Modified

- Added `recv_window` argument to `HTTP` class.

## [1.1.5] - 2020-09-30

### Modified

- Improved error handling.
- Added `max_retries` argument to `HTTP` class.

## [1.1.4] - 2020-09-17

### Modified

- Added `FailedRequestError` to differentiate between failed requests and
  invalid requests.
- Fixed `exit` method on `WebSocket` to now properly handle the closing of the socket.

## [1.1.3] - 2020-09-12

### Modified

- Increased expires time for WebSocket authentication to a full second.

## [1.1.2] - 2020-09-12

### Modified

- Add option to handle timeout on request submission.

## [1.1.1] - 2020-09-11

### Modified

- Fixed trailing decimal zero to prevent auth signature errors.

## [1.1.0] - 2020-09-08

### Added

- New `HTTP` methods.
- New argument for `HTTP` class to log each outgoing request.
- New argument for `WebSocket` class to attempt restart after an error is
  detected.

### Modified

- Mass simplification of all methods—each method now takes a series keyword
  arguments rather than a set number of required pre-defined arguments. This
  makes the library future-proof and prevents breaking on significant updates 
  to the REST API endpoints. This, however, requires the user to study the
  API documentation and know which arguments are required for each endpoint. 
- One new exception has been added—`InvalidRequestError`. This exception will be
  raised if Bybit returns with an error, or if `requests` is unable to complete
  the request.
- Inverse and Linear endpoints are now handled accordingly by differentiating
  from the symbol argument.
- Updated existing `HTTP` method names to follow the same naming procedure as 
  listed in the Bybit API documentation.
- Reformatting of code to follow PEP-8 standards.
- New docstring format.


## [1.0.2] - 2020-04-05

### Added

- Various logging features added to both HTTP and WebSocket classes.

### Modified

- Extensive WebSocket class updates.
  - Modified the WebSocketApp to send a heartbeat packet every 30 seconds,
    with a timeout of 10 seconds. These settings can be modified using the
    'ping_interval' and 'ping_timeout' arguments of the WebSocket
    constructor.
  - User no longer needs to manage the incoming stream; `pybit` does all the
  work (insert, update, delete).
  - Modified `ws.ping()` for ease of use; simply use the function to send
  heartbeat packets. When something happens to the connection, Python will
  raise an `Exception` which the end-user can catch and handle.
- Redundancy updates to the HTTP class.
- Modified the HTTP class to use an endpoint argument, allowing users to
  take advantage of the USDT endpoints.

## [1.0.1] - 2020-04-03

### Modified

- The setup.py file has been fixed to correctly install the pybit package.

## [1.0.0] - 2020-04-03

### Added

- The `pybit` module.
- MANIFEST, README, LICENSE, and CHANGELOG files.
