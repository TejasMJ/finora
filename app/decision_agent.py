
import json

from app.ai_engine import (
    get_groq_client,
    GROQ_MODEL,
    clean_markdown,
    prepare_financial_context
)

from app.financial_engine import (
    calculate_financial_kpis
)

from app.scenario_engine import (
    simulate_financial_scenario,
    compare_financial_scenarios
)


MAX_TOOL_CALLS = 6


def analyze_financial_performance(df):
    """Analyze overall financial performance."""
    return calculate_financial_kpis(df)


def analyze_segment_performance(df):
    """Compare financial performance across business segments."""
    result = (
        df.groupby("Segment")
        .agg(
            Revenue=("Sales", "sum"),
            COGS=("COGS", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    result["Profit Margin (%)"] = (
        result["Profit"]
        / result["Revenue"].replace(0, float("nan"))
        * 100
    )

    result["Profit Contribution (%)"] = (
        result["Profit"] / result["Profit"].sum() * 100
        if result["Profit"].sum() else 0
    )

    return result.round(2).to_dict(orient="records")


def analyze_product_performance(df):
    """Identify the strongest and weakest products by profit."""
    result = (
        df.groupby("Product")
        .agg(
            Revenue=("Sales", "sum"),
            COGS=("COGS", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    return {
        "highest_profit_products": (
            result.head(5).round(2).to_dict(orient="records")
        ),
        "lowest_profit_products": (
            result.tail(5).round(2).to_dict(orient="records")
        )
    }


def simulate_scenario(
    df,
    revenue_growth=10,
    cost_reduction=5,
    discount_rate=None
):
    """Simulate a custom financial scenario."""

    return simulate_financial_scenario(
        df,
        revenue_growth=revenue_growth / 100,
        cost_reduction=cost_reduction / 100,
        discount_rate=(
            discount_rate / 100
            if discount_rate is not None
            else None
        )
    )


def compare_scenarios(df):
    """Compare conservative, moderate and aggressive scenarios."""
    return compare_financial_scenarios(df)


def get_agent_tools():
    """Define the tools available to the AI agent."""

    return [
        {
            "type": "function",
            "function": {
                "name": "analyze_financial_performance",
                "description": (
                    "Retrieve overall financial KPIs including "
                    "revenue, profit, COGS, margins and discounts."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "analyze_segment_performance",
                "description": (
                    "Analyze revenue, profit, margins and profit "
                    "contribution across business segments."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "analyze_product_performance",
                "description": (
                    "Identify the five highest-profit and "
                    "five lowest-profit products."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "simulate_scenario",
                "description": (
                    "Simulate a custom financial scenario. "
                    "All percentages must be between 0 and 100. "
                    "Use this when the user asks what-if questions."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "revenue_growth": {
                            "type": "number",
                            "description": (
                                "Revenue growth percentage."
                            )
                        },
                        "cost_reduction": {
                            "type": "number",
                            "description": (
                                "COGS reduction percentage."
                            )
                        },
                        "discount_rate": {
                            "type": ["number", "null"],
                            "description": (
                                "Discount rate percentage. "
                                "Use null to retain historical rate."
                            )
                        }
                    },
                    "required": [
                        "revenue_growth",
                        "cost_reduction",
                        "discount_rate"
                    ]
                }
            }
        },
        {
            "type": "function",
            "function": {
                "name": "compare_scenarios",
                "description": (
                    "Compare the predefined conservative, "
                    "moderate and aggressive financial scenarios."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }
    ]


def execute_agent_tool(df, tool_name, arguments):
    """Execute an approved financial tool."""

    tool_functions = {
        "analyze_financial_performance": (
            analyze_financial_performance
        ),
        "analyze_segment_performance": (
            analyze_segment_performance
        ),
        "analyze_product_performance": (
            analyze_product_performance
        ),
        "simulate_scenario": simulate_scenario,
        "compare_scenarios": compare_scenarios
    }

    if tool_name not in tool_functions:
        raise ValueError(f"Unknown agent tool: {tool_name}")

    function = tool_functions[tool_name]

    if tool_name in {
        "analyze_financial_performance",
        "analyze_segment_performance",
        "analyze_product_performance",
        "compare_scenarios"
    }:
        return function(df)

    return function(df, **arguments)


def run_decision_agent(df, question):
    """Run the Finora AI financial decision agent."""

    if df.empty:
        raise ValueError("No financial records available.")

    if not question or not question.strip():
        raise ValueError("Please enter a financial question.")

    client = get_groq_client()

    tools = get_agent_tools()

    messages = [
        {
            "role": "system",
            "content": """
You are Finora, an AI financial decision intelligence agent.

Your responsibility is to analyze financial questions,
select appropriate financial tools, evaluate numerical results,
and provide evidence-based business recommendations.

TOOL USAGE:
- Use financial tools whenever numerical analysis is required.
- You may call multiple tools when a question requires them.
- Use scenario simulation for what-if questions.
- Use scenario comparison when evaluating predefined strategies.
- Never invent tool results or financial figures.

ANALYTICAL RULES:
- Use only the supplied dataset and tool outputs.
- Distinguish historical results from projected results.
- Explain the assumptions behind scenario projections.
- Identify risks and limitations.
- Do not claim causation without supporting evidence.
- Never describe projections as guaranteed outcomes.
- If information is insufficient, say so clearly.

RESPONSE FORMAT:
1. Direct Answer
2. Financial Evidence
3. Analysis
4. Recommended Actions
5. Risks and Assumptions

Be concise, professional and financially rigorous.
"""
        },
        {
            "role": "user",
            "content": (
                f"Financial context:\n"
                f"{prepare_financial_context(df)}\n\n"
                f"User question:\n{question.strip()}"
            )
        }
    ]

    tool_calls_made = 0

    while tool_calls_made < MAX_TOOL_CALLS:

        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            temperature=0.2,
            max_tokens=2500
        )

        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            return clean_markdown(
                assistant_message.content or
                "The agent could not generate a response."
            )

        messages.append({
            "role": "assistant",
            "content": assistant_message.content,
            "tool_calls": [
                tool_call.model_dump(exclude_none=True)
                for tool_call in assistant_message.tool_calls
            ]
        })

        for tool_call in assistant_message.tool_calls:

            if tool_calls_made >= MAX_TOOL_CALLS:
                break

            tool_name = tool_call.function.name

            try:
                arguments = json.loads(
                    tool_call.function.arguments or "{}"
                )

                result = execute_agent_tool(
                    df,
                    tool_name,
                    arguments
                )

                tool_result = {
                    "success": True,
                    "result": result
                }

            except (ValueError, TypeError, KeyError) as exc:
                tool_result = {
                    "success": False,
                    "error": str(exc)
                }

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(
                    tool_result,
                    default=str
                )
            })

            tool_calls_made += 1

    messages.append({
        "role": "system",
        "content": (
            "The tool-call limit has been reached. "
            "Provide the best possible answer using only "
            "the financial evidence already available. "
            "Do not request additional tools."
        )
    })

    final_response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.2,
        max_tokens=2500
    )

    return clean_markdown(
        final_response.choices[0].message.content or
        "The agent could not generate a final response."
    )
