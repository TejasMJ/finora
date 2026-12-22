import math


def simulate_financial_scenario(
    df,
    revenue_growth=0.10,
    cost_reduction=0.05,
    discount_rate=None
):
    gross_sales = df["Gross Sales"].sum()
    historical_discounts = df["Discounts"].sum()
    historical_sales = df["Sales"].sum()
    historical_cogs = df["COGS"].sum()
    historical_profit = df["Profit"].sum()

    historical_discount_rate = (
        historical_discounts / gross_sales
        if gross_sales else 0
    )

    if discount_rate is None:
        discount_rate = historical_discount_rate

    if not math.isfinite(revenue_growth) or not 0 <= revenue_growth <= 1:
        raise ValueError("Revenue growth must be between 0 and 1.")

    if not math.isfinite(cost_reduction) or not 0 <= cost_reduction <= 1:
        raise ValueError("Cost reduction must be between 0 and 1.")

    if not math.isfinite(discount_rate) or not 0 <= discount_rate <= 1:
        raise ValueError("Discount rate must be between 0 and 1.")

    projected_gross_sales = gross_sales * (1 + revenue_growth)
    projected_discounts = projected_gross_sales * discount_rate
    projected_sales = projected_gross_sales - projected_discounts

    # Assume gross sales growth reflects proportional volume growth.
    projected_cogs = (
        historical_cogs
        * (1 + revenue_growth)
        * (1 - cost_reduction)
    )

    projected_profit = projected_sales - projected_cogs

    projected_margin = (
        projected_profit / projected_sales * 100
        if projected_sales else 0
    )

    historical_margin = (
        historical_profit / historical_sales * 100
        if historical_sales else 0
    )

    return {
        "baseline": {
            "sales": round(historical_sales, 2),
            "cogs": round(historical_cogs, 2),
            "profit": round(historical_profit, 2),
            "profit_margin": round(historical_margin, 2)
        },
        "scenario": {
            "gross_sales": round(projected_gross_sales, 2),
            "discounts": round(projected_discounts, 2),
            "sales": round(projected_sales, 2),
            "cogs": round(projected_cogs, 2),
            "profit": round(projected_profit, 2),
            "profit_margin": round(projected_margin, 2)
        },
        "impact": {
            "additional_profit": round(
                projected_profit - historical_profit, 2
            ),
            "sales_change": round(
                projected_sales - historical_sales, 2
            ),
            "margin_change": round(
                projected_margin - historical_margin, 2
            )
        },
        "assumptions": {
            "revenue_growth": revenue_growth * 100,
            "cost_reduction": cost_reduction * 100,
            "discount_rate": discount_rate * 100
        }
    }


def compare_financial_scenarios(df):
    scenario_definitions = {
        "Conservative": {
            "revenue_growth": 0.05,
            "cost_reduction": 0.02,
            "discount_rate": 0.05
        },
        "Moderate": {
            "revenue_growth": 0.10,
            "cost_reduction": 0.05,
            "discount_rate": None
        },
        "Aggressive": {
            "revenue_growth": 0.20,
            "cost_reduction": 0.10,
            "discount_rate": 0.05
        }
    }

    comparisons = {}

    for name, assumptions in scenario_definitions.items():
        comparisons[name] = simulate_financial_scenario(
            df,
            **assumptions
        )

    return comparisons