# Finora 💹
### AI-Powered Financial Analysis & Decision Intelligence Platform

Finora is an AI-powered financial analysis and decision intelligence project focused on transforming historical financial data into actionable business insights, financial performance analysis, and strategic scenario evaluations.

The project combines financial data analytics, deterministic financial modeling, interactive dashboards, scenario simulation, and Large Language Model (LLM) integration to develop an intelligent financial decision-support platform.

It uses Python and Pandas for financial data processing, Plotly for interactive visualizations, Flask for application development, and the Groq API for AI-powered financial insights and agent-based analysis.

The platform enables users to explore financial performance, investigate revenue and profitability trends, simulate business scenarios, compare financial strategies, and interact with an AI financial decision agent capable of selecting and executing analytical tools to support its responses with numerical evidence.

---

## 🌟 Key Features

- Financial dataset understanding and exploration.
- Data cleaning, preparation, and feature engineering.
- Comprehensive financial KPI calculation.
- Revenue, COGS, discounts, and profitability analysis.
- Segment-level financial performance analysis.
- Country-level financial performance analysis.
- Product-level revenue and profitability analysis.
- Discount performance analysis.
- Monthly financial performance visualization.
- Interactive financial dashboard.
- Dynamic filtering by year, country, and business segment.
- Custom financial scenario simulation.
- Revenue growth and cost reduction modeling.
- Discount rate sensitivity through scenario assumptions.
- Conservative, moderate, and aggressive scenario comparison.
- Projected revenue, COGS, profit, and profit margin calculations.
- AI-generated executive financial insights.
- Natural language financial question answering.
- AI-powered financial decision agent.
- Function calling and analytical tool execution.
- Evidence-based financial recommendations.
- Automated application and financial engine testing.
- Flask-based web application with interactive interfaces.

---

## 🗂️ Project Structure

```text
Finora/
│
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── financial_engine.py
│   ├── scenario_engine.py
│   ├── ai_engine.py
│   ├── decision_agent.py
│   └── database.py
│
├── data/
│   ├── raw/
│   │
│   └── processed/
│       └── financial_sample_processed.csv
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_eda.ipynb
│   ├── 03_data_preparation.ipynb
│   ├── 04_financial_analysis.ipynb
│   ├── 05_scenario_simulation.ipynb
│   ├── 06_business_intelligence.ipynb
│   └── 07_financial_reporting.ipynb
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── dashboard.html
│   ├── scenarios.html
│   ├── insights.html
│   └── agent.html
│
├── tests/
│   ├── test_financial_engine.py
│   ├── test_scenario_engine.py
│   ├── test_routes.py
│   ├── test_decision_agent.py
│   └── test_agent_routes.py
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── run.py
└── LICENSE
```

---

## 🏗️ Project Architecture

```text
                 Microsoft Financial Sample
                            |
                            v
                  Data Understanding
                            |
                            v
                    Exploratory Analysis
                            |
                            v
                   Data Preparation
                            |
                            v
                 Feature Engineering
                            |
                            v
                  Processed Financial Data
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
       Financial Engine  Scenario Engine  AI Engine
             |              |              |
             v              v              v
       Financial KPIs   Scenario Models  AI Insights
             |              |              |
             +--------------+--------------+
                            |
                            v
                  Financial Intelligence
                            |
             +--------------+--------------+
             |                             |
             v                             v
      Flask Web Application          Decision Agent
             |                             |
             v                             v
      Interactive Dashboard         Groq LLM Integration
             |                             |
             v                             v
      Scenario Analysis              Tool Selection
             |                             |
             v                             v
       AI Insights Page             Tool Execution
             |                             |
             +--------------+--------------+
                            |
                            v
                 Financial Recommendations
                            |
                            v
                    Business Decisions
```

---

## 📊 Dataset Overview

**Dataset:** Microsoft Financial Sample Dataset

The project uses Microsoft's Financial Sample dataset, containing historical sales and financial information across different business segments, countries, and products.

The dataset provides a foundation for financial performance analysis, profitability assessment, and business scenario simulation.

### Dataset Characteristics

| Metric | Value |
|---|---:|
| Total Records | 700 |
| Original Columns | 16 |
| Processed Columns | 19 |
| Financial Reporting Years | 2013 and 2014 |
| Business Segments | 5 |
| Countries | 5 |
| Products | 6 |
| Discount Categories | 4, including No Discount |

### Financial Data Attributes

The dataset contains the following major financial dimensions:

| Category | Attributes |
|---|---|
| Business Dimensions | Segment, Country, Product |
| Discount Information | Discount Band, Discounts |
| Sales Information | Units Sold, Sale Price, Gross Sales, Sales |
| Cost Information | Manufacturing Price, COGS |
| Financial Performance | Profit |
| Time Information | Date, Month Number, Month Name, Year |

### Processed Features

The data preparation workflow standardized the original columns and introduced additional financial indicators.

| Feature | Description |
|---|---|
| Profit Margin (%) | Profit relative to net sales |
| Discount Rate (%) | Discounts relative to gross sales |
| COGS Ratio (%) | Cost of goods sold relative to net sales |

The processed dataset contains 19 columns and is stored at:

`data/processed/financial_sample_processed.csv`

### Data Preparation Considerations

- Standardized column names, including removing the leading whitespace from the original Sales column.
- Handled missing Discount Band values by assigning No Discount where the discount amount was zero.
- Retained outliers rather than removing potentially meaningful financial observations.
- Converted and standardized date-related attributes.
- Created additional financial ratios for profitability and cost analysis.

**Data limitation:** The dataset contains only September to December 2013 and the full year of 2014. Therefore, annual comparisons between these years are not like-for-like.

The dataset represents sample financial data and should not be interpreted as audited corporate financial statements.

---

## ⚙️ Financial Data Analysis

The financial analysis component establishes the numerical foundation of Finora.

It uses Pandas and NumPy to calculate financial indicators, aggregate business performance, and examine profitability across different business dimensions.

### Financial KPI Development

The financial engine calculates the following indicators:

| KPI | Calculation |
|---|---|
| Total Revenue | Sum of Sales |
| Total COGS | Sum of COGS |
| Total Profit | Sum of Profit |
| Gross Sales | Sum of Gross Sales |
| Total Discounts | Sum of Discounts |
| Profit Margin (%) | Total Profit / Total Sales × 100 |
| COGS Ratio (%) | Total COGS / Total Sales × 100 |
| Discount Rate (%) | Total Discounts / Gross Sales × 100 |
| Units Sold | Sum of Units Sold |
| Total Records | Number of financial records |

### Historical Financial Performance

The processed dataset produces the following historical financial results:

| Financial Metric | Value |
|---|---:|
| Gross Sales | $127,931,598.50 |
| Net Sales | $118,726,350.26 |
| Total Discounts | $9,205,248.24 |
| Total COGS | $101,832,648.00 |
| Total Profit | $16,893,702.26 |
| Profit Margin | 14.23% |
| Discount Rate | 7.20% |
| Units Sold | 1,125,806 |
| Financial Records | 700 |

These indicators provide the baseline for subsequent financial analysis and scenario simulation.

### Business Performance Analysis

The project examines financial performance across multiple dimensions:

- Segment-level revenue and profitability.
- Country-level revenue and profit contribution.
- Product-level sales and profit performance.
- Discount band performance.
- Monthly revenue and profit trends.
- Financial efficiency through profitability and cost ratios.

---

## 📈 Exploratory Data Analysis

The exploratory analysis investigates financial distributions, relationships, and business performance patterns.

### Univariate Analysis

Examines individual financial variables and their distributions.

- Revenue and profit distributions.
- Units sold distribution.
- COGS and discount distributions.
- Profit margin and discount rate distributions.
- Business segment and product frequencies.

### Bivariate Analysis

Examines relationships between financial variables and business dimensions.

- Revenue versus profit.
- Revenue versus COGS.
- Discounts versus profitability.
- Segment-level financial comparisons.
- Country-level revenue and profit comparisons.
- Product-level financial performance.

### Multivariate Analysis

Investigates interactions across multiple financial dimensions.

- Segment and country profitability.
- Product and discount performance.
- Revenue, COGS, and profit relationships.
- Financial performance across business dimensions.

The analysis combines numerical summaries, statistical measures, and visualizations to identify meaningful financial patterns and business insights.

---

## 🧮 Financial Scenario Simulation

The scenario engine enables users to evaluate hypothetical financial strategies by modifying revenue growth, cost reduction, and discount assumptions.

Unlike static financial reporting, scenario simulation estimates how changes in business assumptions may affect future financial performance.

### Scenario Parameters

| Parameter | Description |
|---|---|
| Revenue Growth | Percentage increase in gross sales |
| Cost Reduction | Percentage reduction in volume-adjusted COGS |
| Discount Rate | Discount percentage applied to projected gross sales |

### Scenario Calculation Methodology

The simulation follows a deterministic financial modeling approach.

**Projected Gross Sales**

```text
Projected Gross Sales =
Historical Gross Sales × (1 + Revenue Growth)
```

**Projected Discounts**

```text
Projected Discounts =
Projected Gross Sales × Discount Rate
```

**Projected Net Sales**

```text
Projected Net Sales =
Projected Gross Sales - Projected Discounts
```

**Projected COGS**

```text
Projected COGS =
Historical COGS
× (1 + Revenue Growth)
× (1 - Cost Reduction)
```

**Projected Profit**

```text
Projected Profit =
Projected Net Sales - Projected COGS
```

**Projected Profit Margin**

```text
Projected Profit Margin =
(Projected Profit / Projected Net Sales) × 100
```

The model assumes that revenue growth represents proportional sales volume growth at unchanged unit costs. COGS therefore increases with volume before the assumed cost reduction is applied.

The model does not independently estimate demand, price elasticity, product mix changes, or additional capacity requirements.

### Predefined Financial Scenarios

Finora includes three predefined financial scenarios.

| Parameter | Conservative | Moderate | Aggressive |
|---|---:|---:|---:|
| Revenue Growth | 5% | 10% | 20% |
| COGS Reduction | 2% | 5% | 10% |
| Discount Rate | 5% | Historical | 5% |

### Scenario Comparison Results

| Scenario | Projected Sales | Projected COGS | Projected Profit | Profit Margin |
|---|---:|---:|---:|---:|
| Conservative | $127.61M | $104.79M | $22.83M | 17.89% |
| Moderate | $130.60M | $106.42M | $24.18M | 18.52% |
| Aggressive | $145.84M | $109.98M | $35.86M | 24.59% |

The aggressive scenario generates the highest projected profit under the specified assumptions. However, it also requires stronger revenue growth and greater cost efficiency improvements.

These results are hypothetical projections, not guaranteed financial outcomes.

---

## 📊 Interactive Financial Dashboard

Finora provides an interactive financial dashboard developed using Flask and Plotly.

The dashboard presents key financial indicators and visualizations through a centralized interface.

### Dashboard Components

**Financial KPI Cards**

- Total Revenue.
- Total Profit.
- Total COGS.
- Profit Margin.
- Total Discounts.
- Units Sold.

**Financial Visualizations**

- Monthly Revenue and Profit Trends.
- Financial Performance by Segment.
- Revenue by Country.
- Revenue by Product.
- Sales and Profit by Discount Band.

### Interactive Filtering

Users can dynamically filter financial information using:

| Filter | Purpose |
|---|---|
| Year | Analyze financial performance by reporting year |
| Country | Examine individual country performance |
| Segment | Investigate specific business segments |

The dashboard recalculates financial KPIs and visualizations using the selected dataset filters.

---

## 🤖 AI-Powered Financial Intelligence

Finora integrates the Groq API to provide natural language financial analysis and business-oriented insights.

The AI component works alongside deterministic financial calculations to interpret numerical evidence and generate structured responses.

### AI Insights

The AI Insights module supports two primary capabilities.

**Executive Financial Analysis**

Generates financial summaries and business insights based on the processed financial dataset.

**Financial Question Answering**

Allows users to ask natural language questions about financial performance.

Example questions include:

- Which product generates the highest profit?
- Which business segment has the highest profit margin?
- What factors contribute to differences in segment profitability?
- Which countries contribute most to total revenue?
- How does discount performance relate to profitability?

The AI uses prepared financial context to generate responses grounded in the available dataset.

---

## 🧠 AI Financial Decision Agent

Finora includes an AI-powered decision agent that extends conventional question answering through function calling and analytical tool execution.

Instead of relying entirely on the language model to interpret financial figures, the agent can select and execute predefined Python functions to retrieve numerical evidence.

### Available Analytical Tools

| Tool | Functionality |
|---|---|
| Financial Performance Analysis | Retrieves overall financial KPIs |
| Segment Performance Analysis | Compares revenue, profit, and margins across segments |
| Product Performance Analysis | Identifies the highest-profit and lowest-profit products |
| Scenario Simulation | Evaluates custom financial assumptions |
| Scenario Comparison | Compares conservative, moderate, and aggressive scenarios |

### Agent Workflow

1. Receive a natural language financial question.
2. Interpret the user's analytical requirements.
3. Select the appropriate financial tools.
4. Execute the selected Python functions.
5. Retrieve structured numerical results.
6. Provide the tool outputs to the language model.
7. Generate an evidence-based financial response.
8. Present analysis, recommendations, risks, and assumptions.

### Agent Response Structure

The decision agent uses a structured response format:

1. Direct Answer.
2. Financial Evidence.
3. Analysis.
4. Recommended Actions.
5. Risks and Assumptions.

### Agent Reliability Considerations

- Financial figures are retrieved through Python analytical functions.
- The agent is instructed not to invent numerical results.
- Historical observations are distinguished from projected results.
- Scenario assumptions are explicitly considered.
- Analytical tool execution is limited to predefined functions.
- The agent operates with a maximum tool-call limit to control execution.

The decision agent combines deterministic financial analysis with LLM-based reasoning to support business-oriented financial decision-making.

---

## 🧪 Testing & Validation

Finora includes an automated testing framework using Pytest.

The tests validate financial calculations, scenario modeling, application routes, analytical tools, and decision agent integration.

### Testing Coverage

| Test Module | Validation Area |
|---|---|
| `test_financial_engine.py` | Dataset loading, KPI calculations, financial ratios, and reconciliation |
| `test_scenario_engine.py` | Scenario calculations, assumptions, and input validation |
| `test_routes.py` | Flask application routes |
| `test_decision_agent.py` | Agent tool definitions, analytical functions, and tool execution |
| `test_agent_routes.py` | Agent page, question submission, response handling, and error handling |

### Automated Testing Results

| Component | Tests Passed |
|---|---:|
| Financial Engine | 4 |
| Scenario Engine | 13 |
| Application Routes | 4 |
| Decision Agent | 10 |
| Agent Routes | 4 |
| **Total** | **35** |

**Final Automated Test Result: 35 Passed**

### Live AI Validation

The live AI Decision Agent was also tested using representative financial questions covering:

- Segment profitability analysis.
- Custom financial scenario simulation.
- Conservative, moderate, and aggressive scenario comparison.

The agent successfully executed analytical tools and generated structured responses containing numerical evidence and business recommendations.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly |
| Financial Modeling | Python, Pandas |
| Web Framework | Flask |
| Frontend | HTML5, CSS3, JavaScript |
| LLM Integration | Groq API |
| Language Model | openai/gpt-oss-120b |
| AI Agent | Function Calling, Tool Execution |
| Environment Management | Python Virtual Environment, python-dotenv |
| Testing | Pytest |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

---

## 🚀 Installation & Usage

### Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Finora
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root and configure your Groq API credentials.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Keep API credentials private and ensure `.env` is excluded from version control.

### Prepare the Dataset

Place the original financial dataset in the appropriate raw data directory.

Ensure the processed dataset is available at:

```text
data/processed/financial_sample_processed.csv
```

### Run the Flask Application

```bash
python run.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

### Run Automated Tests

Execute the complete test suite using:

```bash
python -m pytest tests/ -v
```

---

## 📌 Project Highlights

- Developed an end-to-end financial analysis and decision intelligence platform.
- Processed 700 historical financial records.
- Expanded the original 16-column dataset into 19 processed financial attributes.
- Developed a reusable financial KPI calculation engine.
- Implemented segment, country, product, and discount-level financial analysis.
- Built interactive dashboards with dynamic financial filtering.
- Developed a deterministic financial scenario simulation engine.
- Implemented conservative, moderate, and aggressive financial scenarios.
- Integrated Groq-powered AI financial insights.
- Developed an AI decision agent with five predefined analytical tools.
- Implemented function calling and Python-based financial tool execution.
- Integrated the analytical components into a Flask web application.
- Achieved 35 passing automated tests.
- Successfully validated the live AI agent using representative financial scenarios.

---

## ⚠️ Limitations & Future Enhancements

### Current Limitations

- The underlying dataset is a sample financial dataset rather than audited corporate financial statements.
- Historical coverage is limited to 2013 and 2014.
- Annual comparisons are affected by incomplete 2013 coverage.
- Scenario projections rely on predefined assumptions rather than predictive forecasting models.
- Revenue growth is modeled as proportional volume growth at unchanged unit costs.
- Cost reductions are applied uniformly to volume-adjusted COGS.
- The platform does not independently model demand elasticity, working capital, cash flow, or capital expenditure.
- AI-generated recommendations depend on the quality and completeness of the available financial context.
- Live AI functionality depends on Groq API availability and usage limits.

### Future Enhancements

- Financial forecasting using statistical and machine learning models.
- Advanced scenario optimization.
- Sensitivity analysis across multiple financial assumptions.
- Cash flow and working capital analysis.
- Budgeting and financial planning capabilities.
- Financial anomaly detection.
- Advanced financial risk assessment.
- Persistent conversation history for the AI agent.
- More sophisticated multi-step financial decision workflows.
- Exportable financial reports and executive summaries.

---

## 👨‍💻 Author

**Tejas Jadhav**

- GitHub: [@TejasMJ](https://github.com/TejasMJ)
- LinkedIn: [Tejas Jadhav](https://www.linkedin.com/in/tejas-m-jadhav/)
