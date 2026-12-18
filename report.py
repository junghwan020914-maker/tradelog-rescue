"""월별·증권사별 매매 보고서."""


def build_monthly_report(trades):
    """(월, 증권사)별 매매 요약을 반환한다.

    반환 형식: [{"month": "2025-03", "broker": "kiwoom",
                 "trade_count": 4, "buy_amount": 3020000,
                 "sell_amount": 1125000, "fees": 1560}, ...]
    """
    grouped = {}
    for trade in trades:
        month = trade["date"][:7]
        key = (month, trade["broker"])
        row = grouped.setdefault(key, {
            "month": month, "broker": trade["broker"], "trade_count": 0,
            "buy_amount": 0, "sell_amount": 0, "fees": 0,
        })
        row["trade_count"] += 1
        if trade["side"] == "BUY":
            row["buy_amount"] += trade["qty"] * trade["price"]
        elif trade["side"] == "SELL":
            row["sell_amount"] += trade["qty"] * trade["price"]
        else:
            raise ValueError(f"Unknown trade side: {trade['side']}")
        row["fees"] += trade["fee"]

    return [grouped[key] for key in sorted(grouped)]
