from analysis import summarize_by_symbol
from importers import load_all_trades
from report import build_monthly_report


def make(date, side, qty, price, fee=0, symbol="005930",
         name="삼성전자", broker="kiwoom"):
    return {"broker": broker, "date": date, "symbol": symbol, "name": name,
            "side": side, "qty": qty, "price": price, "fee": fee}


def test_import_all_brokers():
    trades = load_all_trades()
    assert len(trades) == 8
    assert {t["broker"] for t in trades} == {"kiwoom", "mirae", "samsung"}
    samsung_buy = next(t for t in trades
                       if t["broker"] == "samsung" and t["side"] == "BUY")
    assert samsung_buy["price"] == 71500


def test_summary_realized_pnl():
    trades = [
        make("2025-03-03", "BUY", 10, 72000, 250),
        make("2025-03-06", "BUY", 10, 71500, 980, broker="samsung"),
        make("2025-03-10", "BUY", 20, 70000, 480),
        make("2025-03-20", "SELL", 15, 75000, 520),
    ]
    row = summarize_by_symbol(trades)[0]
    assert row["realized_pnl"] == 61875   # (75000 - 70875) * 15
    assert row["holding_qty"] == 25
    assert row["fees"] == 2230


def test_monthly_report():
    trades = [
        make("2025-03-03", "BUY", 10, 72000, 250),
        make("2025-03-20", "SELL", 15, 75000, 520),
        make("2025-04-02", "BUY", 8, 200000, 550,
             symbol="035420", name="NAVER", broker="mirae"),
    ]
    assert build_monthly_report(trades) == [
        {"month": "2025-03", "broker": "kiwoom", "trade_count": 2,
         "buy_amount": 720000, "sell_amount": 1125000, "fees": 770},
        {"month": "2025-04", "broker": "mirae", "trade_count": 1,
         "buy_amount": 1600000, "sell_amount": 0, "fees": 550},
    ]
