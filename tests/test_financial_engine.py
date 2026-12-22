import pytest

from app.financial_engine import (
    load_financial_data,
    calculate_financial_kpis
)


@pytest.fixture
def financial_data():
    return load_financial_data()


def test_dataset_loads(financial_data):
    assert len(financial_data) == 700
    assert financial_data["Date"].notna().all()


def test_historical_financial_totals(financial_data):
    kpis = calculate_financial_kpis(financial_data)

    assert kpis["gross_sales"] == pytest.approx(127931598.50)
    assert kpis["total_sales"] == pytest.approx(118726350.26)
    assert kpis["total_cogs"] == pytest.approx(101832648.00)
    assert kpis["total_profit"] == pytest.approx(16893702.26)
    assert kpis["total_discounts"] == pytest.approx(9205248.24)


def test_financial_ratios(financial_data):
    kpis = calculate_financial_kpis(financial_data)

    assert kpis["profit_margin"] == pytest.approx(14.23)
    assert kpis["discount_rate"] == pytest.approx(7.20)


def test_financial_reconciliation(financial_data):
    kpis = calculate_financial_kpis(financial_data)

    assert kpis["total_sales"] == pytest.approx(
        kpis["gross_sales"] - kpis["total_discounts"],
        abs=0.02
    )

    assert kpis["total_profit"] == pytest.approx(
        kpis["total_sales"] - kpis["total_cogs"],
        abs=0.02
    )