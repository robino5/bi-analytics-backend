from http import HTTPMethod
from datetime import datetime
from django.http import HttpResponse
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from sqlalchemy import  select
from sqlalchemy.orm import Session
from drf_spectacular.utils import  extend_schema


from core.metadata.openapi import OpenApiTags
from core.permissions import IsManagementUser
from core.renderer import CustomRenderer
from db import engine

from ..models import (
MarketSpotDataInvestorDrillDown,
MarketZGroupDataInvestorDrillDown,
MarketNegativeEquityHoldingScripAnalysis,
MarketNegativeEquityHoldingInvestorWiseAnalysis,
MarketScripNettingRiskAnalysis,
MarketSNDrilldownPLAnalysis
)
from ..orm import (
   MarketSpotDataInvestorDrillDownORM,
   MarketZGroupDataInvestorDrillDownORM,
   MarketNegativeEquityHoldingScripAnalysisORM,
   MarketNegativeEquityHoldingInvestorWiseAnalysisORM,
   MarketScripNettingRiskAnalysisORM,
   MarketSNDrilldownPLAnalysisORM
)
from .utils import generate_csv

__all__ = [
  "get_marketSpotDataInvestorDrillDown",
  "get_marketSpotDataInvestorDrillDowncsv",
  "get_marketZGroupDataInvestorDrillDown",
  "get_marketZGroupDataInvestorDrillDowncsv",
  "get_marketNegativeEquityHoldingScripAnalysis",
  "get_marketNegativeEquityHoldingInvestorWiseAnalysis",
  "get_marketScripNettingRiskAnalysis",
  "get_marketScripNettingRiskAnalysisCsv",
  "get_marketSNDrilldownPLAnalysis"
]

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketSpotDataInvestorDrillDown(request: Request) -> Response:
    """fetch market spot data for investor drilldown"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketSpotDataInvestorDrillDownORM)
        ).scalars()

        results = [MarketSpotDataInvestorDrillDown.model_validate(row).model_dump() for row in qs]

    return Response(results)


@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([AllowAny])
def get_marketSpotDataInvestorDrillDowncsv(request: Request) -> Response:
    """fetch market spot data for investor drilldown as CSV"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketSpotDataInvestorDrillDownORM)
        ).scalars()

        results = [MarketSpotDataInvestorDrillDown.model_validate(row).model_dump() for row in qs]

        header_mapping = {
            "symbol": "Symbol",
            "investor_code": "Investor Code",
            "investor_name": "Investor Name",
            "account_type": "Account Type",
            "current_balance": "Current Balance",
            "ledger_balance": "Ledger Balance",
            "spot_buy_qty": "Spot Buy Quantity",
            "spot_buy_amount": "Spot Buy Amount",
            "cash_deposit": "Cash Deposit",
            "non_cash_deposit": "Non-Cash Deposit",
            "used_excess_lbsl_fund": "Used Excess LBSL Fund",
            "fund_using_level": "Fund Using Level",
            "rm_branch": "RM Branch",
            "rm_name": "RM Name",
        }
        remapped_results = [
            {header: row.get(field) for field, header in header_mapping.items()}
            for row in results
        ]
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"market_spot_investor_drilldown-{timestamp}"
        return generate_csv(remapped_results, list(header_mapping.values()), filename)

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketZGroupDataInvestorDrillDown(request: Request) -> Response:
    """fetch market Z-group data for investor drilldown"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketZGroupDataInvestorDrillDownORM)
        ).scalars()

        results = [MarketZGroupDataInvestorDrillDown.model_validate(row).model_dump() for row in qs]

    return Response(results)

    

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([AllowAny])
def get_marketZGroupDataInvestorDrillDowncsv(request: Request) -> Response:
    """fetch market Z-group data for investor drilldown as CSV"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketZGroupDataInvestorDrillDownORM)
        ).scalars()

        results = [MarketZGroupDataInvestorDrillDown.model_validate(row).model_dump() for row in qs]

        header_mapping = {
            "symbol": "Symbol",
            "investor_code": "Investor Code",
            "investor_name": "Investor Name",
            "account_type": "Account Type",
            "current_balance": "Current Balance",
            "ledger_balance": "Ledger Balance",
            "z_buy_qty": "Z Buy Quantity",
            "z_buy_amount": "Z Buy Amount",
            "cash_deposit": "Cash Deposit",
            "non_cash_deposit": "Non-Cash Deposit",
            "used_excess_lbsl_fund": "Used Excess LBSL Fund",
            "fund_using_level": "Fund Using Level",
            "rm_branch": "RM Branch",
            "rm_name": "RM Name",
        }
        remapped_results = [
            {header: row.get(field) for field, header in header_mapping.items()}
            for row in results
        ]
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"market_zgroup_investor_drilldown-{timestamp}"
        return generate_csv(remapped_results, list(header_mapping.values()), filename)

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketNegativeEquityHoldingScripAnalysis(request: Request) -> Response:
    """fetch market negative equity holding scrip analysis"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketNegativeEquityHoldingScripAnalysisORM)
        ).scalars()

        results = [MarketNegativeEquityHoldingScripAnalysis.model_validate(row).model_dump() for row in qs]

    return Response(results)

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketNegativeEquityHoldingScripAnalysis(request: Request) -> Response:
    """fetch market negative equity holding scrip analysis"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketNegativeEquityHoldingScripAnalysisORM)
        ).scalars()

        results = [MarketNegativeEquityHoldingScripAnalysis.model_validate(row).model_dump() for row in qs]

    return Response(results)



@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS],
                  parameters=[
                       OpenApiParameter(
                           "company_name",
                           OpenApiTypes.STR,
                           OpenApiParameter.QUERY,
                           required=False,
                           description="get results with specific company",
                       ),
                   ],)
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketNegativeEquityHoldingInvestorWiseAnalysis(request: Request) -> Response:
    """fetch market negative equity holding investor-wise analysis"""
    request.accepted_renderer = CustomRenderer()
    company_name = (
        request.query_params.get("company_name")
        or request.query_params.get("comapany_name")
    )

    with Session(engine) as session:
        query = select(MarketNegativeEquityHoldingInvestorWiseAnalysisORM)

        if company_name and company_name.strip():
            query = query.where(
                MarketNegativeEquityHoldingInvestorWiseAnalysisORM.company_name.ilike(
                    f"%{company_name.strip()}%"
                )
            )

        rows = session.execute(query).scalars()
        results = [
            MarketNegativeEquityHoldingInvestorWiseAnalysis.model_validate(row).model_dump()
            for row in rows
        ]

    return Response(results)

@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketScripNettingRiskAnalysis(request: Request) -> Response:
    """fetch market scrip netting risk analysis"""
    request.accepted_renderer = CustomRenderer()

    with Session(engine) as session:
        qs = session.execute(
            select(MarketScripNettingRiskAnalysisORM)
        ).scalars()

        results = [MarketScripNettingRiskAnalysis.model_validate(row).model_dump() for row in qs]

    return Response(results)


@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS])
@api_view([HTTPMethod.GET])
@permission_classes([AllowAny])
def get_marketScripNettingRiskAnalysisCsv(request: Request) -> HttpResponse:
    """Download market scrip netting risk analysis as CSV."""
    with Session(engine) as session:
        rows = session.execute(
            select(MarketScripNettingRiskAnalysisORM)
        ).scalars()

        results = [
            MarketScripNettingRiskAnalysis.model_validate(row).model_dump()
            for row in rows
        ]

    header_mapping = {
        "Branch_code": "Branch Code",
        "branch_name": "Branch Name",
        "investor_code": "Investor Code",
        "investor_name": "Investor Name",
        "buy_amount": "Buy Amount",
        "sale_amount": "Sale Amount",
        "buy_sale_net_amount": "Buy-Sale Net Amount",
        "sale_buy_net_amount": "Sale-Buy Net Amount",
        "trader_name": "Trader Name",
        "acc_type": "Account Type",
        "opening_bal": "Opening Balance",
        "increment_of_loan": "Increment of Loan",
        "total_company": "Total Company",
    }
    remapped_results = [
        {header: row.get(field) for field, header in header_mapping.items()}
        for row in results
    ]
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"market_scrip_netting_risk_analysis-{timestamp}"
    return generate_csv(remapped_results, list(header_mapping.values()), filename)


@extend_schema(tags=[OpenApiTags.TRADE_INSIGHTS],
               parameters=[
                            OpenApiParameter(
                            "investor_code",
                            OpenApiTypes.STR,
                            OpenApiParameter.QUERY,
                            required=False,
                            description="get results with specific company",
                               ),
                                  ],)
@api_view([HTTPMethod.GET])
@permission_classes([IsAuthenticated, IsManagementUser])
def get_marketSNDrilldownPLAnalysis(request: Request) -> Response:
    """fetch market SN drilldown P/L analysis"""
    request.accepted_renderer = CustomRenderer()
    has_investor_code = (request.query_params.get("investor_code"))       

    with Session(engine) as session:
        qs = select(MarketSNDrilldownPLAnalysisORM)

        if has_investor_code:
            qs = qs.filter(MarketSNDrilldownPLAnalysisORM.investor_code == has_investor_code)   

        
        rows = session.execute(qs).scalars()

        results = [
            MarketSNDrilldownPLAnalysis.model_validate(row).model_dump()
            for row in rows
        ]

    return Response(results)
