from datetime import datetime
from .base import BaseModel, TradingDateModel,PushDateModel

__all__ = [
    "BoardTurnOver",
    "BoardTurnOverBreakdown",
    "MarketShareLBSL",
    "ATBMarketShareSME",
    "CompanyWiseSaleableStock",
    "InvestorWiseSaleableStock",
    "CompanyWiseSaleableStockPercentage",
    "DateWiseTopTenTurnover",
    "DateWiseTopTenInternetTurnover",
    "BlockMarketShare"
]


class BoardTurnOver(PushDateModel):
    board: str
    turnover: float
    dse_percentage: float
    lbsl_turnover: float
    lbsl_percentage: float


class BoardTurnOverBreakdown(BoardTurnOver):
    pass


class MarketShareLBSL(TradingDateModel):
    lbsl_buy_of_dse: float | None = None
    lbsl_sale_of_dse: float | None = None
    lbsl_total_of_dse: float | None = None
    dse_market_turnover: float | None = None
    lbsl_share_of_dse: float | None = None
    lbsl_buy_of_cse: float | None = None
    lbsl_sale_of_cse: float | None = None
    lbsl_total_of_cse: float | None = None
    cse_market_turnover: float | None = None
    lbsl_share_of_cse: float | None = None
    lbsl_total_turnover: float | None = None
    exch_total_market: float | None = None
    lbsl_market_all: float | None = None
    foreign: float | None = None
    net_income: float | None = None
    script_netting_to: float | None = None


class ATBMarketShareSME(TradingDateModel):
    dse_sme_turnover: float | None = None
    dse_atb_turnover: float | None = None
    dse_gsec_turnover: float | None = None
    dse_block_turnover: float | None = None
    sme_percent: float | None = None
    atb_percent: float | None = None
    cse_sme_turnover: float | None = None
    cse_atb_turnover: float | None = None
    cse_gsec_turnover: float | None = None
    cse_block_turnover: float | None = None
    cse_sme_percent: float | None = None
    cse_atb_percent: float | None = None


class CompanyWiseSaleableStock(BaseModel):
    company_name: str
    stock_available: int
    gsec_flag:int


class InvestorWiseSaleableStock(BaseModel):
    company_name: str
    branch_name: str
    investor_code: str
    client_name: str
    rm_name: str
    stock_available: int


class CompanyWiseSaleableStockPercentage(BaseModel):
    company_name: str
    branch_name: str
    stock_available: int
    stock_available_percentage: float

class DateWiseTopTenTurnover(BaseModel):
    trade_date: datetime
    turnover: float

class DateWiseTopTenInternetTurnover(BaseModel):
    trade_date: datetime
    turnover: float

class BlockMarketShare(BaseModel):

    dse_bl_market_percentage: float
    cse_bl_market_percentage: float




