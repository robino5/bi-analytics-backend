from sqlalchemy import Integer, Numeric, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from db import BaseOrm

__all__ = [
    "MarginLoanAllocationUsageOrm",
    "ExposureControllingManagementOrm",
    "RMWiseNetTradeOrm",
    "RedZoneInvestorOrm",
    "YellowZoneInvestorOrm",
    "NegativeEquityInvestorOrm",
    "RMWiseExposureControllingManagementOrm"
]


class BaseInvestor(BaseOrm):
    """Base Investor Type Model class with common attributes for Red, Yellow & Negative Equity Clients"""

    __abstract__ = True

    investor_code: Mapped[str] = mapped_column(
        "investor_code", String(50), primary_key=True
    )
    branch_code: Mapped[int] = mapped_column("branch_code", Integer, primary_key=True)
    investor_name: Mapped[str] = mapped_column(
        "investor_name", String(255), nullable=False
    )
    ledger_balance: Mapped[float] = mapped_column(
        "Ledger_balance", Numeric(34, 2), nullable=False
    )
    rm_name: Mapped[str] = mapped_column("RM_NAME", String(50), nullable=False)
    exposure: Mapped[float] = mapped_column("Exposure", Numeric(34,2), nullable=False)
    equity: Mapped[float] = mapped_column("Equity", Numeric(34,2), nullable=False)
    loan_ratio: Mapped[str] = mapped_column("loan ratio", String(20), nullable=False)


class MarginLoanAllocationUsageOrm(BaseOrm):
    __tablename__ = "BI_trd_Margin_Loan_Allocation_Uses"
    branch_code: Mapped[int] = mapped_column("branch_Code", Integer, primary_key=True)
    branch_name: Mapped[str] = mapped_column("branch_Name", String(255), nullable=False)
    col2: Mapped[str] = mapped_column("col2", String(88), nullable=False)
    col1: Mapped[float] = mapped_column("col1", Numeric(34, 2), nullable=False)


class ExposureControllingManagementOrm(BaseOrm):
    __tablename__ = "BI_trd_Exposure_Controlling_Management"

    branch_code: Mapped[int] = mapped_column("branch_Code", Integer, primary_key=True)
    branch_name: Mapped[str] = mapped_column("branch_Name", String(255), nullable=False)
    exposure_type: Mapped[str] = mapped_column("Exposure", String(88), nullable=False)
    investors_count: Mapped[int] = mapped_column("Exposure_no_investors", Numeric(10, 4), nullable=False)
    loan_amount: Mapped[float] = mapped_column( "Loan_amount", Numeric(34, 2), nullable=False)



class RMWiseNetTradeOrm(BaseOrm):
    __tablename__ = "BI_trd_RM_Investors_NetTrade"

    branch_code: Mapped[int] = mapped_column("branch_Code", Integer, primary_key=True)
    branch_name: Mapped[str] = mapped_column("branch_Name", String(255), nullable=False)
    investor_code: Mapped[str] = mapped_column(
        "investor_code", String(50), nullable=False
    )
    opening_balance: Mapped[float] = mapped_column(
        "Opening_balance", Numeric(34, 2), nullable=False
    )
    ending_balance: Mapped[float] = mapped_column(
        "Ending_balance", Numeric(34, 2), nullable=False
    )
    net_buysell: Mapped[float] = mapped_column(
        "Net_buy_sell", Numeric(34, 2), nullable=False
    )
    rm_name: Mapped[str] = mapped_column("RM_NAME", String(50), nullable=False)


class RedZoneInvestorOrm(BaseInvestor):
    __tablename__ = "BI_trd_RM_Investors_Red_zone"

    marginable_exposure: Mapped[float] = mapped_column("marginable_exposure", Numeric(34,2), nullable=False)
    marginable_equity: Mapped[float] = mapped_column("marginable_equity", Numeric(34,2), nullable=False)
    marginable_loan_ratio: Mapped[str] = mapped_column("marginable_loan_ratio", String(20), nullable=False)
    stock_value: Mapped[float] = mapped_column("stock_value", Numeric(34,2), nullable=False)
    last_trading_dt: Mapped[DateTime] = mapped_column("last_trading_dt", DateTime)
    acc_type: Mapped[str] = mapped_column("acc_type", String(10), nullable=False)
    branch_name: Mapped[str] = mapped_column("branch_name", String(30), nullable=False)

class YellowZoneInvestorOrm(BaseInvestor):
    __tablename__ = "BI_trd_RM_Investors_Yellow_zone"

    marginable_exposure: Mapped[float] = mapped_column("marginable_exposure", Numeric(34,2), nullable=False)
    marginable_equity: Mapped[float] = mapped_column("marginable_equity", Numeric(34,2), nullable=False)
    marginable_loan_ratio: Mapped[str] = mapped_column("marginable_loan_ratio", String(20), nullable=False)
    stock_value: Mapped[float] = mapped_column("stock_value", Numeric(34,2), nullable=False)
    last_trading_dt: Mapped[DateTime] = mapped_column("last_trading_dt", DateTime)
    acc_type: Mapped[str] = mapped_column("acc_type", String(10), nullable=False)
    branch_name: Mapped[str] = mapped_column("branch_name", String(30), nullable=False)


class NegativeEquityInvestorOrm(BaseInvestor):
    __tablename__ = "BI_trd_Branch_NegativeEquity_codes"

class RMWiseExposureControllingManagementOrm(BaseOrm):
    __tablename__ = "BI_trd_RMWise_Exposure_Controlling_Management"

    branch_code: Mapped[int] = mapped_column("branch_Code", Integer, primary_key=True)
    branch_name: Mapped[str] = mapped_column("branch_Name", String(255), nullable=False)
    exposure_type: Mapped[str] = mapped_column("Exposure", String(88), nullable=False)
    investors_count: Mapped[int] = mapped_column("Exposure_no_investors", Numeric(10, 4), nullable=False)
    loan_amount: Mapped[float] = mapped_column( "Loan_amount", Numeric(34, 2), nullable=False)
    rm_id: Mapped[str] = mapped_column("RM_id", String(50), nullable=False)
