
import os
import re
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



def clean_markdown(text):
    # Normalize escaped Markdown characters
    text = re.sub(r"\\([*_#|~`])", r"\1", text)

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Fix excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()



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

    segment_performance["Profit Contribution (%)"] = (
        segment_performance["Profit"]
        / total_profit * 100
        if total_profit else 0
    )

    country_performance = (
        df.groupby("Country")
        .agg(
            Sales=("Sales", "sum"),
            COGS=("COGS", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    product_performance = (
        df.groupby("Product")
        .agg(
            Sales=("Sales", "sum"),
            COGS=("COGS", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
        .sort_values("Profit", ascending=False)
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
{segment_performance.round(2).to_string(index=False)}

COUNTRY PERFORMANCE
{country_performance.round(2).to_string(index=False)}

PRODUCT PERFORMANCE
{product_performance.round(2).to_string(index=False)}

DISCOUNT PERFORMANCE
{discount_performance.round(2).to_string(index=False)}
"""


def generate_financial_insights(df):
    client = get_groq_client()
    context = prepare_financial_context(df)

    prompt = f"""
You are Finora, an enterprise financial intelligence assistant.

Analyze the following financial dataset.

{context}

Generate a professional executive financial analysis with these sections:

1. Executive Summary
2. Revenue and Profitability Analysis
3. Segment Performance
4. Country Performance
5. Product Performance
6. Discount Strategy Analysis
7. Key Business Risks
8. Actionable Business Recommendations

STRICT ANALYTICAL REQUIREMENTS:

- Use only figures provided in the financial context.
- Do not invent figures, business activities, products, customers, or
  operational details.
- Identify the highest and lowest performing segments using actual
  calculated figures.
- Identify loss-making areas only when the supplied figures confirm them.
- Explain the difference between revenue contribution and profit
  contribution where relevant.
- Do not assume that high margins prove pricing power or operational
  efficiency.
- Do not claim that one factor caused another unless the dataset
  establishes that relationship.
- Recommendations must directly follow from observed financial
  performance.
- If a recommendation requires additional information, explicitly
  identify it as a suggestion requiring further investigation.
- Distinguish observed findings from interpretations and assumptions.
- Avoid generic recommendations that could apply to any business.
- Do not recommend certifications, contracts, products, or operational
  changes unless supported by the available data.

FORMATTING REQUIREMENTS:

- Use proper Markdown headings.
- Use standard Markdown bold formatting.
- Format financial tables as valid Markdown tables.
- Put each table row on a separate line.
- Format currency consistently with two decimal places.
- Use percentages with two decimal places.
- Keep the analysis concise and business-focused.
- Do not escape Markdown characters with backslashes.
- Do not put the entire response inside a code block.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a rigorous financial data analyst. "
                    "Accuracy and evidence-based reasoning take priority "
                    "over generating extensive recommendations."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=3000
    )

    return clean_markdown(response.choices[0].message.content)


def answer_financial_question(df, question):
    if not question or not question.strip():
        raise ValueError("Please enter a financial question.")

    client = get_groq_client()
    context = prepare_financial_context(df)

    prompt = f"""
You are Finora, an AI-powered financial decision intelligence assistant.

Use the following actual financial dataset to answer the user's question.

{context}

USER QUESTION:
{question}

ANALYTICAL REQUIREMENTS:

- Answer the question directly.
- Use actual figures from the supplied financial context.
- Explain relevant calculations where appropriate.
- Do not invent missing figures or information.
- Do not make unsupported causal claims.
- Clearly distinguish observed facts from interpretations.
- If the dataset cannot answer the question, explain why.
- Provide practical recommendations only when supported by the data.
- Identify additional information needed when a question requires
  information outside the dataset.

FORMATTING REQUIREMENTS:

- Use readable Markdown headings and bullet points where appropriate.
- Use proper bold formatting without escaping characters.
- Use valid Markdown tables when comparing multiple items.
- Format currency with two decimal places.
- Format percentages with two decimal places.
- Keep the response concise and professional.
- Do not put the entire response inside a code block.
"""

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional financial analytics "
                    "consultant. Never fabricate financial information."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=2000
    )

    return clean_markdown(response.choices[0].message.content)
