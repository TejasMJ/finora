import pytest

from app.financial_engine import load_financial_data
from app.scenario_engine import (
    simulate_financial_scenario,
    compare_financial_scenarios
)


@pytest.fixture
def financial_data():
    return load_financial_data()


def test_baseline_scenario(financial_data):
    result = simulate_financial_scenario(
        financial_data,
        revenue_growth=0,
        cost_reduction=0
    )

    assert result["impact"]["additional_profit"] == pytest.approx(
        0, abs=0.02
    )
    assert result["impact"]["sales_change"] == pytest.approx(
        0, abs=0.02
    )
    assert result["impact"]["margin_change"] == pytest.approx(
        0, abs=0.02
    )


def test_moderate_scenario(financial_data):
    result = simulate_financial_scenario(
        financial_data,
        revenue_growth=0.10,
        cost_reduction=0.05
    )

    assert result["scenario"]["sales"] == pytest.approx(
        130598985.29, abs=0.02
    )
    assert result["scenario"]["cogs"] == pytest.approx(
        106415117.16, abs=0.02
    )
    assert result["scenario"]["profit"] == pytest.approx(
        24183868.13, abs=0.02
    )
    assert result["scenario"]["profit_margin"] == pytest.approx(
        18.52
    )


def test_scenario_reconciliation(financial_data):
    result = simulate_financial_scenario(financial_data)
    scenario = result["scenario"]

    assert scenario["sales"] == pytest.approx(
        scenario["gross_sales"] - scenario["discounts"],
        abs=0.02
    )
    assert scenario["profit"] == pytest.approx(
        scenario["sales"] - scenario["cogs"],
        abs=0.02
    )


def test_predefined_scenarios(financial_data):
    results = compare_financial_scenarios(financial_data)

    assert set(results) == {
        "Conservative",
        "Moderate",
        "Aggressive"
    }

    for result in results.values():
        assumptions = result["assumptions"]

        expected_cogs = (
            result["baseline"]["cogs"]
            * (1 + assumptions["revenue_growth"] / 100)
            * (1 - assumptions["cost_reduction"] / 100)
        )

        assert result["scenario"]["cogs"] == pytest.approx(
            expected_cogs, abs=0.02
        )


@pytest.mark.parametrize(
    "assumptions",
    [
        {"revenue_growth": -0.1},
        {"revenue_growth": 1.1},
        {"cost_reduction": -0.1},
        {"cost_reduction": 1.1},
        {"discount_rate": -0.1},
        {"discount_rate": 1.1},
        {"revenue_growth": float("nan")},
        {"cost_reduction": float("inf")},
        {"discount_rate": float("nan")}
    ]
)
def test_invalid_scenario_assumptions(financial_data, assumptions):
    with pytest.raises(ValueError):
        simulate_financial_scenario(
            financial_data,
            **assumptions
        )