from db import BaseOrm
from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

__all__ = [
    "MarketSpotDataInvestorDrillDownORM",
    "MarketZGroupDataInvestorDrillDownORM",
    "MarketNegativeEquityHoldingScripAnalysisORM",
    "MarketNegativeEquityHoldingInvestorWiseAnalysisORM",
    "MarketScripNettingRiskAnalysisORM",
    "MarketSNDrilldownPLAnalysisORM"
]


class MarketSpotDataInvestorDrillDownORM(BaseOrm):
    __tablename__ = "BI_trd_Market_Spot_data_Analysis_investor_Drilldown"

    symbol: Mapped[str] = mapped_column("company_S_Name", String(100), primary_key=True)
    investor_code: Mapped[str] = mapped_column("investor_code", String(20), primary_key=True)
    investor_name: Mapped[str] = mapped_column("f_name", String(100))
    account_type: Mapped[str] = mapped_column("acc_Type", String(50))
    current_balance: Mapped[float] = mapped_column("cur_balance", Numeric(34, 2))
    ledger_balance: Mapped[float] = mapped_column("ledger_balance", Numeric(34, 2))
    spot_buy_qty: Mapped[float] = mapped_column("Spot_buy_qty", Numeric(34, 2))
    spot_buy_amount: Mapped[float] = mapped_column("Spot_buy_amount", Numeric(34, 2))
    cash_deposit: Mapped[float] = mapped_column("cash_deposit", Numeric(34, 2))
    non_cash_deposit: Mapped[float] = mapped_column("Non_cash_deposit", Numeric(34, 2))
    used_excess_lbsl_fund: Mapped[float] = mapped_column("Used_Excess_Lbsl_fund", Numeric(34, 2))
    fund_using_level: Mapped[str] = mapped_column("FUND_USING_LEVEL", String(15))
    rm_branch: Mapped[str] = mapped_column("RM Branch", String(50))
    rm_name: Mapped[str] = mapped_column("RM Name", String(200))
    spot_sell_qty: Mapped[float] = mapped_column("spot_sell_qty", Numeric(34, 2))
    spot_sell_amount: Mapped[float] = mapped_column("spot_sell_amount", Numeric(34, 2))
    non_spot_sell_qty: Mapped[float] = mapped_column("non_spot_sell_qty", Numeric(34, 2))
    non_spot_sell_amount: Mapped[float] = mapped_column("non_spot_sell_amount", Numeric(34, 2))

class MarketZGroupDataInvestorDrillDownORM(BaseOrm):
    __tablename__ = "BI_trd_Market_Z_group_data_Analysis_investor_Drilldown"

    symbol: Mapped[str] = mapped_column("company_S_Name", String(100), primary_key=True)
    investor_code: Mapped[str] = mapped_column("investor_code", String(20), primary_key=True)
    investor_name: Mapped[str] = mapped_column("f_name", String(100))
    account_type: Mapped[str] = mapped_column("acc_Type", String(50))
    current_balance: Mapped[float] = mapped_column("cur_balance", Numeric(34, 2))
    ledger_balance: Mapped[float] = mapped_column("ledger_balance", Numeric(34, 2))
    z_buy_qty: Mapped[float] = mapped_column("Z_buy_qty", Numeric(34, 2))
    z_buy_amount: Mapped[float] = mapped_column("Z_buy_amount", Numeric(34, 2))
    cash_deposit: Mapped[float] = mapped_column("cash_deposit", Numeric(34, 2))
    non_cash_deposit: Mapped[float] = mapped_column("Non_cash_deposit", Numeric(34, 2))
    used_excess_lbsl_fund: Mapped[float] = mapped_column("Used_Excess_Lbsl_fund", Numeric(34, 2))
    fund_using_level: Mapped[str] = mapped_column("FUND_USING_LEVEL", String(15))
    rm_branch: Mapped[str] = mapped_column("RM Branch", String(50))
    rm_name: Mapped[str] = mapped_column("RM Name", String(200))

class MarketNegativeEquityHoldingScripAnalysisORM(BaseOrm):
    __tablename__ = "BI_trd_Market_NegativeEquity_Holding_Scrip_Analysis"

    company_name: Mapped[str] = mapped_column("company_F_Name", String(100))
    company_code: Mapped[str] = mapped_column("company_Code", String(100), primary_key=True)
    free_qty: Mapped[float] = mapped_column("free_qty", Numeric(34, 2))
    lock_qty: Mapped[float] = mapped_column("lock_qty", Numeric(34, 2))
    total_investor: Mapped[int] = mapped_column("total_investor", Integer)
    avg_price: Mapped[float] = mapped_column("avg_price", Numeric(34, 2))
    ltp: Mapped[str] = mapped_column("ltp", String(100))
    market_value: Mapped[float] = mapped_column("market_value", Numeric(34, 2))
    last_week_price: Mapped[float] = mapped_column("Last_week_price", Numeric(34, 2))

class MarketNegativeEquityHoldingInvestorWiseAnalysisORM(BaseOrm):
    __tablename__ = "BI_trd_Market_NegativeEquity_Holding_InvestorWise_Analysis"

    branch_name: Mapped[str] = mapped_column("branch_name", String(100))
    investor_code: Mapped[str] = mapped_column("investor_code", String(20), primary_key=True)
    investor_name: Mapped[str] = mapped_column("f_Join_Holder_Name", String(70))
    ledger_balance: Mapped[float] = mapped_column("Ledger_balance", Numeric(34, 2))
    rm_name: Mapped[str] = mapped_column("RM_NAME", String(100))
    company_name: Mapped[str] = mapped_column("com_S_Name", String(20))
    free_qty: Mapped[float] = mapped_column("free_Qty", Numeric(34, 2))
    lock_qty: Mapped[float] = mapped_column("lock_qty", Numeric(34, 2))
    cost_price: Mapped[float] = mapped_column("cost_price", Numeric(34, 2))
    cost_value: Mapped[float] = mapped_column("cost_value", Numeric(34, 2))
    market_price: Mapped[float] = mapped_column("market_price", String(20))
    market_value: Mapped[float] = mapped_column("market_value", Numeric(34, 2))
    profit_loss_percentage: Mapped[float] = mapped_column("profit/loss_percentage", Numeric(34, 2))
    profit_loss: Mapped[float] = mapped_column("profit/loss", Numeric(34, 2))

class MarketScripNettingRiskAnalysisORM(BaseOrm):
    __tablename__ = "BI_trd_Market_Scrip_Netting_Risk_Analysis"

    Branch_code: Mapped[int] = mapped_column("Branch_code", Integer)
    branch_name: Mapped[str] = mapped_column("branch_Name", String(100))
    investor_code: Mapped[str] = mapped_column("investor_code", String(20), primary_key=True)
    investor_name: Mapped[str] = mapped_column("f_join_holder_name", String(70))
    buy_amount: Mapped[float] = mapped_column("Buy_amount", Numeric(34, 2))
    sale_amount: Mapped[float] = mapped_column("Sale_amount", Numeric(34, 2))
    buy_sale_net_amount: Mapped[float] = mapped_column("Buy_Sale_Net_amount", Numeric(34, 2))
    sale_buy_net_amount: Mapped[float] = mapped_column("Sale_Buy_Net_amount", Numeric(34, 2))
    trader_name: Mapped[str] = mapped_column("trader_name", String(100))
    acc_type: Mapped[str] = mapped_column("acc_type", String(50))
    opening_bal: Mapped[float] = mapped_column("opening_bal", Numeric(34, 2))
    increment_of_loan: Mapped[float] = mapped_column("increment_of_loan", Numeric(34, 2))
    total_company: Mapped[int] = mapped_column("total_company", Integer)

class MarketSNDrilldownPLAnalysisORM(BaseOrm):
    __tablename__ = "BI_trd_Market_SN_Drilldown_PL_Analysis"

    investor_code: Mapped[str] = mapped_column("investor code", String(10), primary_key=True)
    company_name: Mapped[str] = mapped_column("company Name", String(100),primary_key=True)
    exchange: Mapped[str] = mapped_column("exchange", String(10),primary_key=True)
    matured_qty: Mapped[int] = mapped_column("Matured_qty", Integer)
    buy_qty: Mapped[int] = mapped_column("buy_qty", Integer)
    sell_qty: Mapped[int] = mapped_column("sell_qty", Integer)
    netted_qty: Mapped[int] = mapped_column("netted_qty", Integer)
    leftover_pay_qty : Mapped[int] = mapped_column("Leftover_pay_qty", Integer)
    leftover_Recv_qty: Mapped[int] = mapped_column("Leftover_Recv_qty", Integer)
    buy_amount: Mapped[float] = mapped_column("buy_amount", Numeric(38, 6))
    sell_amount: Mapped[float] = mapped_column("sell_amount", Numeric(38, 6))
    buy_avg_price: Mapped[float] = mapped_column("buy_avg_price", Numeric(38, 6))
    sale_avg_price: Mapped[float] = mapped_column("sale_avg_price", Numeric(38, 6))
    net_gain_loss: Mapped[float] = mapped_column("Net_gain_loss", Numeric(18, 2))


