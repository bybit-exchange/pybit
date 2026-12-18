from enum import Enum


class SpotMarginTrade(str, Enum):
    # UTA endpoints
    TOGGLE_MARGIN_TRADE = "/v5/spot-margin-trade/switch-mode"
    SET_LEVERAGE = "/v5/spot-margin-trade/set-leverage"
    VIP_MARGIN_DATA = "/v5/spot-margin-trade/data"
    STATUS_AND_LEVERAGE = "/v5/spot-margin-trade/state"
    HISTORICAL_INTEREST = "/v5/spot-margin-trade/interest-rate-history"
    GET_TIERED_COLLATERAL_RATIO = "/v5/spot-margin-trade/collateral"
    GET_AUTO_REPAY_MODE = "/v5/spot-margin-trade/get-auto-repay-mode"
    SET_AUTO_REPAY_MODE = "/v5/spot-margin-trade/set-auto-repay-mode"
    # normal mode (non-UTA) endpoints
    NORMAL_GET_VIP_MARGIN_DATA = "/v5/spot-cross-margin-trade/data"
    NORMAL_GET_MARGIN_COIN_INFO = "/v5/spot-cross-margin-trade/pledge-token"
    NORMAL_GET_BORROWABLE_COIN_INFO = "/v5/spot-cross-margin-trade/borrow-token"
    NORMAL_GET_INTEREST_QUOTA = "/v5/spot-cross-margin-trade/loan-info"
    NORMAL_GET_LOAN_ACCOUNT_INFO = "/v5/spot-cross-margin-trade/account"
    NORMAL_BORROW = "/v5/spot-cross-margin-trade/loan"
    NORMAL_REPAY = "/v5/spot-cross-margin-trade/repay"
    NORMAL_GET_BORROW_ORDER_DETAIL = "/v5/spot-cross-margin-trade/orders"
    NORMAL_GET_REPAYMENT_ORDER_DETAIL = "/v5/spot-cross-margin-trade/repay-history"
    NORMAL_TOGGLE_MARGIN_TRADE = "/v5/spot-cross-margin-trade/switch"
    # Additional UTA endpoints
    GET_MAX_BORROWABLE = "/v5/spot-margin-trade/max-borrowable"
    GET_POSITION_TIERS = "/v5/spot-margin-trade/position-tiers"
    GET_COIN_STATE = "/v5/spot-margin-trade/coinstate"
    GET_REPAYMENT_AVAILABLE_AMOUNT = "/v5/spot-margin-trade/repayment-available-amount"
    GET_CURRENCY_DATA = "/v5/spot-margin-trade/currency-data"

    QUERY_FIXED_AVAILABLE_INVENTORY = "/v5/spot-margin-trade/fixed-available-inventory"
    ACCOUNT_FIXED_BORROW = "/v5/spot-margin-trade/fixedborrow"
    QUERY_FIXED_BORROW_CONTRACTS = "/v5/spot-margin-trade/fixedborrow-contract-info"
    QUERY_FIXED_BORROW_ORDERS = "/v5/spot-margin-trade/fixedborrow-order-info"
    QUERY_FIXED_BORROW_MARKET = "/v5/spot-margin-trade/fixedborrow-order-quote"
    RENEW_FIXED_BORROW = "/v5/spot-margin-trade/fixedborrow-renew"
    GET_SPOT_MARGIN_TRADE_FLEXIBLE_AVAILABLE_INVENTORY = "/v5/spot-margin-trade/flexible-available-inventory"
    QUERY_BORROW_LIABILITY = "/v5/spot-margin-trade/liability"
    QUERY_FIXED_BORROW_PENALTY_INTEREST = "/v5/spot-margin-trade/fixedborrow-interest-accrued"
    CANCEL_FIXED_BORROW_ORDER = "/v5/spot-margin-trade/fixedborrow-order-cancel"

    GET_TRADE_AUTO_REPAY = "/v5/spot-margin-trade/get-trade-auto-repay"
    SET_TRADE_AUTO_REPAY = "/v5/spot-margin-trade/set-trade-auto-repay"

    def __str__(self) -> str:
        return self.value
