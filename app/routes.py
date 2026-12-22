
from flask import Blueprint, render_template, request
import pandas as pd
import plotly.express as px

from app.financial_engine import (
    load_financial_data,
    calculate_financial_kpis
)

from app.scenario_engine import (
    simulate_financial_scenario,
    compare_financial_scenarios
)

from app.ai_engine import (
    generate_financial_insights,
    answer_financial_question
)

from app.decision_agent import run_decision_agent


main = Blueprint("main", __name__)


@main.route("/")
def home():
    return render_template("index.html")


@main.route("/dashboard")
def dashboard():
    df = load_financial_data()

    selected_year = request.args.get("year", "All")
    selected_country = request.args.get("country", "All")
    selected_segment = request.args.get("segment", "All")

    filtered_df = df.copy()

    if selected_year != "All":
        filtered_df = filtered_df[
            filtered_df["Year"] == int(selected_year)
        ]

    if selected_country != "All":
        filtered_df = filtered_df[
            filtered_df["Country"] == selected_country
        ]

    if selected_segment != "All":
        filtered_df = filtered_df[
            filtered_df["Segment"] == selected_segment
        ]

    kpis = calculate_financial_kpis(filtered_df)

    monthly = (
        filtered_df.groupby("Date", as_index=False)
        .agg({"Sales": "sum", "Profit": "sum"})
        .sort_values("Date")
    )

    segment = (
        filtered_df.groupby("Segment", as_index=False)
        .agg({"Sales": "sum", "Profit": "sum"})
    )

    country = (
        filtered_df.groupby("Country", as_index=False)
        .agg({"Sales": "sum", "Profit": "sum"})
        .sort_values("Sales", ascending=False)
    )

    product = (
        filtered_df.groupby("Product", as_index=False)
        .agg({"Sales": "sum", "Profit": "sum"})
        .sort_values("Sales", ascending=False)
    )

    discount = (
        filtered_df.groupby("Discount Band", as_index=False)
        .agg({"Sales": "sum", "Profit": "sum", "Discounts": "sum"})
    )

    charts = {
        "monthly": px.line(
            monthly,
            x="Date",
            y=["Sales", "Profit"],
            title="Monthly Revenue and Profit",
            markers=True
        ).to_html(full_html=False, include_plotlyjs="cdn"),

        "segment": px.bar(
            segment,
            x="Segment",
            y=["Sales", "Profit"],
            barmode="group",
            title="Financial Performance by Segment"
        ).to_html(full_html=False, include_plotlyjs=False),

        "country": px.bar(
            country,
            x="Country",
            y="Sales",
            title="Revenue by Country"
        ).to_html(full_html=False, include_plotlyjs=False),

        "product": px.bar(
            product,
            x="Product",
            y="Sales",
            title="Revenue by Product"
        ).to_html(full_html=False, include_plotlyjs=False),

        "discount": px.bar(
            discount,
            x="Discount Band",
            y=["Sales", "Profit"],
            barmode="group",
            title="Sales and Profit by Discount Band"
        ).to_html(full_html=False, include_plotlyjs=False)
    }

    return render_template(
        "dashboard.html",
        kpis=kpis,
        charts=charts,
        years=sorted(df["Year"].dropna().unique().tolist()),
        countries=sorted(df["Country"].dropna().unique().tolist()),
        segments=sorted(df["Segment"].dropna().unique().tolist()),
        selected_year=selected_year,
        selected_country=selected_country,
        selected_segment=selected_segment
    )


@main.route("/scenarios", methods=["GET", "POST"])
def scenarios():
    df = load_financial_data()

    revenue_growth = request.values.get(
        "revenue_growth", 10, type=float
    )

    cost_reduction = request.values.get(
        "cost_reduction", 5, type=float
    )

    discount_rate = request.values.get(
        "discount_rate", None, type=float
    )

    results = None
    comparisons = None
    comparison_chart = None
    error = None

    try:
        results = simulate_financial_scenario(
            df,
            revenue_growth=revenue_growth / 100,
            cost_reduction=cost_reduction / 100,
            discount_rate=(
                discount_rate / 100
                if discount_rate is not None
                else None
            )
        )

        comparisons = compare_financial_scenarios(df)

        comparison_data = []

        for name, result in comparisons.items():
            comparison_data.append({
                "Scenario": name,
                "Projected Profit": result["scenario"]["profit"],
                "Projected Revenue": result["scenario"]["sales"]
            })

        comparison_df = pd.DataFrame(comparison_data)

        comparison_chart = px.bar(
            comparison_df,
            x="Scenario",
            y=["Projected Profit", "Projected Revenue"],
            barmode="group",
            title="Financial Scenario Comparison"
        ).to_html(
            full_html=False,
            include_plotlyjs="cdn"
        )

    except ValueError as exc:
        error = str(exc)

    return render_template(
        "scenarios.html",
        results=results,
        comparisons=comparisons,
        comparison_chart=comparison_chart,
        error=error,
        revenue_growth=revenue_growth,
        cost_reduction=cost_reduction,
        discount_rate=discount_rate
    )


@main.route("/insights", methods=["GET", "POST"])
def insights():
    df = load_financial_data()

    generated_insights = None
    answer = None
    question = ""
    error = None

    if request.method == "POST":
        action = request.form.get("action")

        try:
            if action == "generate":
                generated_insights = generate_financial_insights(df)

            elif action == "ask":
                question = request.form.get(
                    "question", ""
                ).strip()

                answer = answer_financial_question(
                    df,
                    question
                )

        except Exception as exc:
            error = str(exc)

    return render_template(
        "insights.html",
        generated_insights=generated_insights,
        answer=answer,
        question=question,
        error=error
    )


@main.route("/agent", methods=["GET", "POST"])
def agent():
    question = ""
    answer = None
    error = None

    if request.method == "POST":
        question = request.form.get("question", "").strip()

        if not question:
            error = "Please enter a financial question."

        else:
            try:
                df = load_financial_data()

                answer = run_decision_agent(
                    df,
                    question
                )

            except Exception as exc:
                error = str(exc)

    return render_template(
        "agent.html",
        question=question,
        answer=answer,
        error=error
    )
