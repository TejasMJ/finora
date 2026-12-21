
from flask import Blueprint, render_template

from app.financial_engine import (
    load_financial_data,
    calculate_financial_kpis
)

main = Blueprint("main", __name__)


@main.route("/")
def home():
    return render_template("index.html")


@main.route("/dashboard")
def dashboard():
    df = load_financial_data()
    kpis = calculate_financial_kpis(df)

    return render_template("dashboard.html", kpis=kpis)


@main.route("/scenarios")
def scenarios():
    return render_template("scenarios.html")


@main.route("/insights")
def insights():
    return render_template("insights.html")
