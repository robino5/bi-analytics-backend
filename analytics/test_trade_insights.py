from types import SimpleNamespace
from unittest.mock import patch

from django.http import HttpResponse
from django.test import SimpleTestCase
from rest_framework.test import APIRequestFactory, force_authenticate

from analytics.views.trade_insights import get_marketScripNettingRiskAnalysisCsv


class MarketScripNettingRiskCsvTests(SimpleTestCase):
    def test_authenticated_non_management_user_can_download_csv(self):
        request = APIRequestFactory().get(
            "/api/v1/dashboards/market-scrip-netting-risk-analysis-csv/"
        )
        force_authenticate(
            request,
            user=SimpleNamespace(
                is_authenticated=True,
                is_staff=False,
                is_admin=lambda: False,
                is_management=False,
            ),
        )
        row = SimpleNamespace(
            Branch_code=1,
            branch_name="Dhaka",
            investor_code="INV-1",
            investor_name="Investor One",
            buy_amount=10.5,
            sale_amount=5.0,
            buy_sale_net_amount=5.5,
            sale_buy_net_amount=-5.5,
            trader_name="Trader One",
            acc_type="Cash",
            opening_bal=100.0,
            increment_of_loan=0.0,
            total_company=2,
        )
        csv_response = HttpResponse("csv", content_type="text/csv")

        with (
            patch("analytics.views.trade_insights.Session") as session_class,
            patch(
                "analytics.views.trade_insights.generate_csv",
                return_value=csv_response,
            ) as generate_csv,
        ):
            session_class.return_value.__enter__.return_value.execute.return_value.scalars.return_value = [
                row
            ]
            response = get_marketScripNettingRiskAnalysisCsv(request)

        self.assertIs(response, csv_response)
        self.assertEqual(response["Content-Type"], "text/csv")
        data, headers, filename = generate_csv.call_args.args
        self.assertEqual(
            headers,
            [
                "Branch Code",
                "Branch Name",
                "Investor Code",
                "Investor Name",
                "Buy Amount",
                "Sale Amount",
                "Buy-Sale Net Amount",
                "Sale-Buy Net Amount",
                "Trader Name",
                "Account Type",
                "Opening Balance",
                "Increment of Loan",
                "Total Company",
            ],
        )
        self.assertEqual(
            data,
            [
                {
                    "Branch Code": 1,
                    "Branch Name": "Dhaka",
                    "Investor Code": "INV-1",
                    "Investor Name": "Investor One",
                    "Buy Amount": 10.5,
                    "Sale Amount": 5.0,
                    "Buy-Sale Net Amount": 5.5,
                    "Sale-Buy Net Amount": -5.5,
                    "Trader Name": "Trader One",
                    "Account Type": "Cash",
                    "Opening Balance": 100.0,
                    "Increment of Loan": 0.0,
                    "Total Company": 2,
                }
            ],
        )
        self.assertTrue(filename.startswith("market_scrip_netting_risk_analysis-"))
