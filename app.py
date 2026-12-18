from flask import Flask, jsonify, render_template

from analysis import summarize_by_symbol
from importers import load_all_trades
from report import build_monthly_report

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/trades")
def api_trades():
    return jsonify(load_all_trades())


@app.get("/api/summary")
def api_summary():
    return jsonify(summarize_by_symbol(load_all_trades()))


@app.get("/api/report/monthly")
def api_monthly_report():
    return jsonify(build_monthly_report(load_all_trades()))
