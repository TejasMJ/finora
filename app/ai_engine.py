
import os
import pandas as pd

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)


def get_groq_client():
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to your .env file."
        )

    return Groq(api_key=GROQ_API_KEY)


def prepare_financial_context(df):
    if df.empty:
        raise ValueError("No financial records available for analysis.")

    total_sales = df["Sales"].sum()
    total_cogs = df["COGS"].sum()
    total_profit = df["Profit"].sum()
    gross_sales = df["Gross Sales"].sum()
    total_discounts = df["Discounts"].sum()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    discount_rate = (
        total_discounts / gross_sales * 100
        if gross_sales else 0
    )

    segment_performance = (
        df.groupby("Segment")
        .agg(
            Sales=("Sales", "sum"),
            COGS=("COGS", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    segment_performance["Profit Margin (%)"] = (
        segment_performance["Profit"]
        / segment_performance["Sales"].replace(0, float("nan"))
        * 100
    )

    country_performance = (
        df.groupby("Country")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    product_performance = (
        df.groupby("Product")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
        .sort_values("Profit")
    )

    discount_performance = (
        df.groupby("Discount Band")
        .agg(
            Sales=("Sales", "sum"),
            Discounts=("Discounts", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    return f"""
FINANCIAL PERFORMANCE SUMMARY

Total Revenue: ${total_sales:,.2f}
Total COGS: ${total_cogs:,.2f}
Total Profit: ${total_profit:,.2f}
Gross Sales: ${gross_sales:,.2f}
Total Discounts: ${total_discounts:,.2f}
Profit Margin: {profit_margin:.2f}%
Discount Rate: {discount_rate:.2f}%
Units Sold: {df["Units Sold"].sum():,.0f}
Number of Records: {len(df)}

SEGMENT PERFORMANCE
{segment_performance.to_string(index=False)}

COUNTRY PERFORMANCE
{country_performance.to_string(index=False)}

PRODUCT PERFORMANCE
{product_performance.to_string(index=False)}

DISCOUNT PERFORMANCE
{discount_performance.to_string(index=False)}
"""


def generate_financial_insights(df):
    client = get_groq_client()
    context = prepare_financial_context(df)

    prompt = f"""
You are Finora, an enterprise financial intelligence assistant.

Analyze the following actual financial dataset.

{context}

Generate a structured executive financial analysis containing:

1. Executive Summary
2. Revenue and Profitability Analysis
3. Segment Performance
4. Country Performance
5. Product Performance
6. Discount Strategy Analysis
7. Key Business Risks
8. Actionable Business Recommendations

Requirements:
- Use the supplied financial figures.
- Identify positive and negative performance.
- Highlight loss-making segments or products where applicable.
- Explain business implications.
- Provide practical, data-supported recommendations.
- Never invent figures or claim unsupported causation.
- Distinguish observations from assumptions.
- Use professional and concise business language.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a professional financial data analyst."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=2500
    )

    return response.choices[0].message.content


def answer_financial_question(df, question):
    if not question or not question.strip():
        raise ValueError("Please enter a financial question.")

    client = get_groq_client()
    context = prepare_financial_context(df)

    prompt = f"""
You are Finora, an AI-powered financial decision intelligence assistant.

Use the following financial data to answer the user's question.

{context}

USER QUESTION:
{question}

Instructions:
- Answer directly and professionally.
- Use actual figures from the supplied context.
- Explain relevant calculations and business implications.
- Do not invent missing information.
- If the data cannot answer the question, clearly explain the limitation.
- Provide actionable recommendations when supported by the data.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are an expert financial analytics consultant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1500
    )

    return response.choices[0].message.content