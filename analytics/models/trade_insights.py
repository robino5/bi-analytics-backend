from .base import BaseModel 

__all__ = [
    "MarketSpotDataInvestorDrillDown",
    "MarketZGroupDataInvestorDrillDown",
    "MarketNegativeEquityHoldingScripAnalysis",
    "MarketNegativeEquityHoldingInvestorWiseAnalysis",
    "MarketScripNettingRiskAnalysis",
    "MarketSNDrilldownPLAnalysis"
]

class MarketSpotDataInvestorDrillDown(BaseModel):
    symbol: str
    investor_code: str
    investor_name: str
    account_type: str
    current_balance: float
    ledger_balance: float
    spot_buy_qty: float
    spot_buy_amount: float
    cash_deposit: float
    non_cash_deposit: float
    used_excess_lbsl_fund: float
    fund_using_level: str
    rm_branch: str
    rm_name: str
    spot_sell_qty: float
    spot_sell_amount: float
    non_spot_sell_qty: float
    non_spot_sell_amount: float
    
class MarketZGroupDataInvestorDrillDown(BaseModel):
    symbol: str
    investor_code: str
    investor_name: str
    account_type: str
    current_balance: float
    ledger_balance: float
    z_buy_qty: float
    z_buy_amount: float
    cash_deposit: float
    non_cash_deposit: float
    used_excess_lbsl_fund: float
    fund_using_level: str
    rm_branch: str
    rm_name: str

class MarketNegativeEquityHoldingScripAnalysis(BaseModel):
    company_name: str
    company_code: str
    free_qty: float
    lock_qty: float
    total_investor: int
    avg_price: float
    ltp: str
    market_value: float
    last_week_price: float

class MarketNegativeEquityHoldingInvestorWiseAnalysis(BaseModel):
    branch_name: str
    investor_code: str
    investor_name: str
    ledger_balance: float
    rm_name: str
    company_name: str
    free_qty: float
    lock_qty: float
    cost_price: float
    cost_value: float
    market_price: float
    market_value: float
    profit_loss_percentage: float
    profit_loss: float


class MarketScripNettingRiskAnalysis(BaseModel):
    Branch_code: int
    branch_name: str
    investor_code: str
    investor_name: str
    buy_amount: float
    sale_amount: float
    buy_sale_net_amount: float
    sale_buy_net_amount: float
    trader_name: str
    acc_type: str
    opening_bal: float
    increment_of_loan: float
    total_company: int

class MarketSNDrilldownPLAnalysis(BaseModel):
    investor_code: str
    company_name: str
    exchange: str
    matured_qty: int
    buy_qty: int
    sell_qty: int
    netted_qty: int
    leftover_pay_qty : int
    leftover_Recv_qty: int
    buy_amount: float
    sell_amount: float
    buy_avg_price: float
    sale_avg_price: float
    net_gain_loss: float
