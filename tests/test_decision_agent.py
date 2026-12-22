import pytest

from app.financial_engine import load_financial_data
from app.decision_agent import (
    analyze_financial_performance,
    analyze_segment_performance,
    analyze_product_performance,
    simulate_scenario,
    compare_scenarios,
    get_agent_tools,
    execute_agent_tool
)


@pytest.fixture
def df():
    return load_financial_data()


def test_agent_defines_five_tools():
    tools = get_agent_tools()
    assert len(tools) == 5


def test_financial_performance_tool(df):
    result = analyze_financial_performance(df)

    assert result["total_sales"] > 0
    assert result["total_profit"] > 0
    assert result["total_records"] == 700


def test_segment_analysis_tool(df):
    result = analyze_segment_performance(df)

    assert len(result) == df["Segment"].nunique()
    assert all("Profit Margin (%)" in row for row in result)


def test_product_analysis_tool(df):
    result = analyze_product_performance(df)

    assert len(result["highest_profit_products"]) == 5
    assert len(result["lowest_profit_products"]) == 5


def test_scenario_simulation_tool(df):
    result = simulate_scenario(
        df,
        revenue_growth=10,
        cost_reduction=5
    )

    assert result["scenario"]["profit"] > 0
    assert result["scenario"]["cogs"] > result["baseline"]["cogs"]


def test_scenario_comparison_tool(df):
    result = compare_scenarios(df)

    assert set(result) == {
        "Conservative",
        "Moderate",
        "Aggressive"
    }


def test_tool_execution(df):
    result = execute_agent_tool(
        df,
        "analyze_financial_performance",
        {}
    )

    assert result["total_records"] == 700


def test_unknown_tool_rejected(df):
    with pytest.raises(ValueError):
        execute_agent_tool(df, "unknown_tool", {})


def test_empty_question_rejected(df):
    from app.decision_agent import run_decision_agent

    with pytest.raises(ValueError):
        run_decision_agent(df, "")


def test_empty_dataframe_rejected(df):
    from app.decision_agent import run_decision_agent

    with pytest.raises(ValueError):
        run_decision_agent(df.iloc[0:0], "Analyze profitability")