from .base import BaseModel, BranchInfoBaseModel
from datetime import datetime

__all__ = ["RMWiseClientDetail",
           "InvestroLiveNetTradeRMWise",
           "LiveInvestorTopSaleRMWise",
           "LiveInvestorTopBuyRMWise",
           "BranchWiseNonePerformClient",
           "RMOffMarket",
           "RMAuction",
           "RMCashCodesNegativeBalance"
           ]


class RMWiseClientDetail(BranchInfoBaseModel):
    trader_id: str
    investor_code: str
    join_holder_name: str
    tpv: float
    cv: float
    int_amount: float
    available_cash_balance: float
    loan_balance: float
    equity: float
    exposure_on_equity: float
    daily_turnover: float
    weekly_turnover: float
    fortnightly_turnover: float
    monthly_turnover: float


class InvestroLiveNetTradeRMWise(BranchInfoBaseModel):
    branch_code: int
    branch_name: str
    trader_id: str
    investor_code: str
    join_holder_name: str
    investor_type:str
    mobile:str
    email:str
    buy: float
    sell: float
    net: float
    ledger_balance: float
    turnover: float


class LiveInvestorTopBuyRMWise(BaseModel):
    branch_code: int
    branch_name: str
    rm_name: str
    investor_code: str
    investor_name: str
    turnover: float
    client_type: str

class LiveInvestorTopSaleRMWise(BaseModel):
    branch_code: int
    branch_name: str
    rm_name: str
    investor_code: str
    investor_name: str
    turnover: float
    client_type: str

class BranchWiseNonePerformClient(BaseModel):
    branch_code: int
    branch_name:str
    rm_name: str 
    investor_code: str 
    investor_name: str 
    available_balance: float 
    mobile: str | None
    email: str | None
class RMOffMarket(BaseModel):
    region_name: str
    branch_code: int
    branch_name: str
    rm_name: str
    off_market_fund: float
    off_market_income: float
    year: int
class RMAuction(BaseModel):
    region_name: str
    branch_code: int
    branch_name: str
    rm_name: str
    auction_fund: float
    auction_income: float
    year: int

class RMCashCodesNegativeBalance(BaseModel):
    branch_code: int
    branch_name: str
    investor_code: str
    investor_name: str
    ledger_balance: float
    equity: float
    exposure_on_all: float
    rm_name: str
    last_trading_day: datetime

    
