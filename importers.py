"""증권사별 체결내역 CSV를 공통 포맷으로 변환한다."""
import csv
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

# 증권사별 CSV 컬럼명과 날짜 형식 설정
BROKERS = {
    "kiwoom": {
        "file": "kiwoom.csv", "date_fmt": "%Y-%m-%d",
        "date_col": "체결일자", "symbol_col": "종목코드", "name_col": "종목명",
        "side_col": "구분", "qty_col": "체결수량", "price_col": "체결단가",
        "fee_col": "수수료",
    },
    "mirae": {
        "file": "mirae.csv", "date_fmt": "%Y%m%d",
        "date_col": "date", "symbol_col": "ticker", "name_col": "name",
        "side_col": "type", "qty_col": "qty", "price_col": "price",
        "fee_col": "fee",
    },
    "samsung": {
        "file": "samsung.csv", "date_fmt": "%Y.%m.%d",
        "date_col": "거래일", "symbol_col": "종목번호", "name_col": "종목",
        "side_col": "매매", "qty_col": "수량", "price_col": "단가",
        "fee_col": "수수료",
    },
}

SIDE_MAP = {"매수": "BUY", "매도": "SELL", "BUY": "BUY", "SELL": "SELL"}


def _to_number(text):
    return float(text.replace(",", ""))


def load_broker(broker):
    """한 증권사의 CSV를 읽어 공통 포맷 dict 리스트로 반환한다."""
    cfg = BROKERS[broker]
    trades = []
    with open(DATA_DIR / cfg["file"], encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            date = datetime.strptime(row[cfg["date_col"]], cfg["date_fmt"])
            trades.append({
                "broker": broker,
                "date": date.strftime("%Y-%m-%d"),
                "symbol": row[cfg["symbol_col"]],
                "name": row[cfg["name_col"]],
                "side": SIDE_MAP[row[cfg["side_col"]]],
                "qty": int(_to_number(row[cfg["qty_col"]])),
                "price": _to_number(row[cfg["price_col"]]),
                "fee": _to_number(row[cfg["fee_col"]]),
            })
    return trades


def load_all_trades():
    """모든 증권사의 거래를 날짜순으로 합쳐서 반환한다."""
    all_trades = []
    for broker in BROKERS:
        all_trades.extend(load_broker(broker))
    return sorted(all_trades, key=lambda t: t["date"])
