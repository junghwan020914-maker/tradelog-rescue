# 🏖️ 노휴가 과장의 휴가를 지켜라

> **GitHub Copilot Free + GitHub Codespaces + Copilot Space** 핸즈온 랩

| 항목 | 내용 |
|---|---|
| 소요 시간 | **40분** |
| 난이도 | 입문 ~ 초급 (Python 기초를 읽을 수 있으면 충분) |
| 준비물 | GitHub 계정, 웹 브라우저(태블릿 OK), 키보드 연결 권장 |
| 사용 도구 | GitHub Copilot Free, GitHub Codespaces, Copilot Space |
| 결과물 | 3개의 문제(버그 2 + 미구현 1)가 해결되어 **테스트 3개 통과 + 웹 화면 3개 정상 동작** |

---

## 📖 시나리오

> **금요일 오후 4시. 나트랑 해변.**
>
> 노휴가 과장은 3년 만의 휴가를 즐기고 있습니다. 가방에는 **태블릿 한 대**뿐입니다. 그때 회사에서 문자가 옵니다.
>
> *"과장님, 죄송합니다. 김불만 팀장님과 안나가 님이 **어제 같이 퇴사**했습니다. 두 분이 **비밀리에 진행하던 프로젝트**가 있었는데, 이제 알았습니다. 고객이 **월요일 아침에 회사로 오셔서 핵심 기능 시연**을 보기로 했습니다. 인수인계 문서는… 거의 없습니다. 이 프로젝트를 아는 사람은 이제 아무도 없습니다."*
>
> 노휴가 과장은 이 프로젝트를 **오늘 처음 들었습니다.**

### 프로젝트 정보 (알려진 것의 전부)

- 고객사 요구: **여러 증권사를 이용해 매매하는 투자자**가 모든 매매기록을 **일관된 형식으로 저장·분석·보고**하는 웹사이트 (프로젝트명: **TradeLog**)
- 증권사마다 CSV 형식이 다르다 (키움 / 미래에셋 / 삼성 3개 사의 샘플 데이터)
- 시연 핵심 기능 3가지: ① 통합 거래 내역 ② 종목별 손익 분석 ③ 월별·증권사별 보고서
- 알려진 문제: **버그 2개, 미구현 기능 1개**

### 🎯 미션

월요일 시연 전까지 **프로젝트를 파악하고, 3가지 문제를 해결해 3개 화면이 모두 동작**하게 만드세요. 도구는 **태블릿 브라우저 + GitHub** 뿐입니다. 로컬 설치는 없습니다.

---

## 🗺️ 실습 흐름과 시간 배분

| 단계 | 내용 | 시간 | 주로 쓰는 도구 |
|---|---|---|---|
| **Step 0** | 작전 개시: Codespaces 열기 & Copilot 확인 | 3분 | Codespaces |
| **Step 1** | 정찰: Copilot Space로 낯선 프로젝트 파악하기 | 7분 | **Copilot Space** |
| **Step 2** | 현장 확인: 앱 실행 & 테스트로 증상 확인 | 4분 | Codespaces |
| **Step 3** | 미션 1: 🐞 버그 #1 — 화면이 열리지 않는다 | 6분 | Copilot Chat |
| **Step 4** | 미션 2: 🐞 버그 #2 — 손익 숫자가 이상하다 | 6분 | Copilot Chat |
| **Step 5** | 미션 3: 🚧 미구현 기능 — 월별 보고서 만들기 | 10분 | Copilot Chat |
| **Step 6** | 작전 종료: 최종 검증 & 저장 | 4분 | Codespaces |
| | **합계** | **40분** | |

### 💡 알아두면 좋은 점 (꼭 읽어주세요)

- **Copilot Free는 채팅 횟수에 한도가 있습니다.** (공식 문서 기준 월 약 50회 수준의 프리미엄 요청, 코드 자동완성 월 2,000회. 정책은 바뀔 수 있으니 [Copilot 플랜 문서](https://docs.github.com/en/copilot/get-started/plans)를 확인하세요.) Copilot Space에 보내는 질문도 채팅 한도를 사용합니다. 이 랩은 **총 12~15회 질문**이면 끝나도록 설계했으니, **한 번에 구체적으로 질문**하세요.
- **Codespaces 무료 사용량**도 월 한도가 있습니다. 실습이 끝나면 꼭 **Codespace를 중지**하세요. (Step 6 참고)
- 화면 구성(메뉴 위치, 버튼 이름)은 GitHub 업데이트로 조금 달라질 수 있습니다.
- 🆘 막히면 각 단계의 **"막혔나요?"** 접기 영역에 힌트와 정답이 있습니다. 먼저 Copilot과 시도하고, 5분 넘게 막히면 열어보세요.

---

## Step 0. 작전 개시 (3분)

### 0-1. Copilot Free 활성화 확인

1. 브라우저에서 <https://github.com/settings/copilot> 에 접속합니다.
2. **Copilot Free**가 활성화되어 있는지 확인합니다. 아니라면 **"Start using Copilot Free"** 를 눌러 활성화합니다.

### 0-2. 프로젝트 가져오기

아래 **TradeLog 템플릿 저장소**로 이동합니다.

> 🔗 **<https://github.com/dokyunkim-gl/tradelog-rescue>**

1. 저장소 우측 상단 **`Use this template` → `Create a new repository`** 를 누릅니다.
2. Repository name은 `tradelog-rescue`, 공개 범위는 **Private** 을 권장합니다. **`Create repository`** 를 누릅니다.

> 💡 `Use this template` 버튼이 없다면 **Fork** 를 사용해도 됩니다. (GitHub 로그인 상태에서 열어야 버튼이 보입니다.)

### 0-3. Codespaces 열기

1. 내 저장소 화면에서 초록색 **`<> Code`** 버튼 → **`Codespaces`** 탭 → **`Create codespace on main`** 을 누릅니다.
2. 1~2분 기다리면 브라우저 안에 VS Code가 열립니다. 하단 터미널에서 패키지 설치(`pip install -r requirements.txt`)가 자동으로 진행됩니다.

> 📱 **태블릿 팁**: 가로 모드로 사용하고, 화면이 좁으면 좌측 탐색기 아이콘(📁)으로 파일 목록을 열고 닫으세요. 터미널은 `` Ctrl + ` `` (외부 키보드가 없다면 상단 메뉴 `≡` → `Terminal` → `New Terminal`)로 엽니다.

### 0-4. Copilot Chat 확인

1. 우측 상단(또는 하단 상태 표시줄)의 **Copilot 아이콘**을 클릭해 **Chat 패널**을 엽니다.
2. GitHub 로그인/권한 요청이 나오면 허용합니다.
3. 입력창에 `안녕` 이라고 보내 응답이 오면 준비 완료입니다. (※ 한도를 아끼려면 이 확인은 생략하고 Step 3에서 처음 써도 좋습니다.)

✅ **체크포인트**: 브라우저에서 VS Code가 열렸고, 좌측에 `app.py`, `importers.py`, `analysis.py`, `report.py`, `data/`, `tests/` 가 보인다.

---

## Step 1. 정찰: Copilot Space로 낯선 프로젝트 파악하기 (7분)

김불만 팀장은 문서를 남기지 않았습니다. 코드를 한 줄씩 읽을 시간도 없습니다. **Copilot Space** 에 프로젝트 자료를 모아두고 **"이 프로젝트를 아는 동료"처럼 질문**해 봅시다.

> **Copilot Space란?** 저장소 코드, 파일, 문서, 직접 쓴 지침(instructions) 등을 **하나의 맥락(context)으로 묶어두고** 그 맥락에 근거해 Copilot과 대화하는 공간입니다. 팀원이 바뀌어도 "프로젝트를 아는 Copilot"을 공유할 수 있어 인수인계에 유용합니다.

### 1-1. Space 만들기

1. **새 브라우저 탭**에서 <https://github.com/copilot/spaces> 로 이동합니다.
2. **`Create space`** 를 누릅니다.
3. 다음과 같이 입력합니다.
   - **Name**: `TradeLog Handover`
   - **Owner**: 내 계정
   - **Description**: `김불만 팀장이 남기고 간 증권 매매기록 통합 프로젝트 파악용`

### 1-2. 자료(context) 추가하기

1. Space 화면의 **`+ Add sources`**를 누릅니다.
2. **Repository** 를 선택해 방금 만든 `tradelog-rescue` 저장소를 추가합니다.
   - 저장소 전체를 추가하는 것이 가장 간단합니다.
   - (선택) 파일만 고르려면 `README.md`, `NOTES.txt`, `app.py`, `importers.py`, `analysis.py`, `report.py`, `tests/test_tradelog.py` 를 추가하세요.

### 1-3. 지침(Instructions) 작성하기

**Instructions** 입력란에 아래 내용을 붙여넣고 저장합니다. 이 지침은 Space의 모든 답변에 적용됩니다.

```text
당신은 TradeLog 프로젝트의 인수인계를 돕는 시니어 개발자입니다.
- 프로젝트는 여러 증권사의 매매기록 CSV를 하나의 공통 형식으로 합쳐 저장·분석·보고하는 Flask 웹앱입니다.
- 답변은 한국어로, 비개발자 임원에게 설명하듯 쉽고 짧게 작성하세요.
- 코드를 언급할 때는 항상 파일명과 함수명을 함께 알려주세요.
- 추측이 아니라 저장소에 있는 코드와 파일에 근거해서만 답하세요. 모르면 모른다고 하세요.
```

### 1-4. 질문으로 프로젝트 파악하기

Space의 채팅창에서 아래 질문을 **순서대로** 해봅니다. (총 3~4회)

**질문 ① 전체 구조 파악**

```text
이 프로젝트가 무엇을 하는 프로젝트인지 3문장으로 요약하고,
파일별 역할을 표로 정리해줘. 데이터가 CSV에서 화면까지 흘러가는 순서도 알려줘.
```

**질문 ② 시연 핵심 기능과 현재 상태**

```text
고객에게 시연해야 할 핵심 기능이 무엇이고, 각각 지금 구현 상태가 어떤지 알려줘.
완성된 것 / 일부만 된 것 / 아직 안 된 것으로 구분해줘.
```

**질문 ③ 위험 요소 찾기**

```text
시연 전에 가장 먼저 확인해야 할 위험 요소를 코드 기준으로 3가지만 꼽아줘.
특히 증권사별 CSV 형식 차이로 문제가 생길 수 있는 부분과, 숫자 계산이 틀릴 수 있는 부분을 봐줘.
```

### 1-5. 나만의 "작전 메모" 작성

Space의 답변을 읽고 아래 메모를 노트(또는 Codespaces의 새 파일: operation-memo.md)에 채워보세요. 이 메모가 이후 단계의 나침반입니다.

```text
[작전 메모]
- 시연 핵심 기능 3가지:
- 이미 동작하는 것:
- 의심되는 곳 (파일/함수):
```

✅ **체크포인트**: "시연 기능 3가지 중 하나가 아직 구현되지 않았다"는 사실과 의심 위치 1곳 이상을 메모했다.

<details>
<summary>🆘 막혔나요? (Space에 자료가 안 보이거나 답변이 엉뚱할 때)</summary>

- Space에 저장소가 제대로 추가되었는지 **Context 목록**을 확인하세요. Private 저장소는 접근 권한 허용이 필요할 수 있습니다.
- Space 기능이 보이지 않는다면 계정/조직 정책 또는 UI 변경 때문일 수 있습니다. 이 경우 Codespaces의 Copilot Chat에서 `@workspace 이 프로젝트의 구조를 설명해줘` 로 대체할 수 있습니다.
- 답변이 일반론으로 흐르면 질문에 **파일명**을 넣어 구체화하세요. (예: `importers.py 의 역할을 설명해줘`)

</details>

---

## Step 2. 현장 확인: 앱 실행 & 테스트로 증상 확인 (4분)

Space가 알려준 내용을 **직접 눈으로 확인**합니다. 이제 Codespaces 탭으로 돌아갑니다.

### 2-1. 테스트 실행 — 현재 상태 진단

Codespaces 터미널에서 실행합니다.

```bash
python -m pytest -q
```

예상 결과: **테스트 3개가 모두 실패**합니다. (`3 failed`) 실패 메시지를 훑어보고, 어떤 오류들이 나오는지 눈에 담아두세요.

| 테스트 | 의미 |
|---|---|
| `test_import_all_brokers` | 3개 증권사 CSV가 정상적으로 합쳐지는가 |
| `test_summary_realized_pnl` | 종목별 실현손익이 정확히 계산되는가 |
| `test_monthly_report` | 월별·증권사별 보고서가 만들어지는가 |

### 2-2. 웹 앱 실행

```bash
python -m flask --app app run --debug
```

1. 우측 하단에 **"Your application running on port 5000 is available"** 알림이 뜨면 **`Open in Browser`** 를 누릅니다. (알림이 없다면 하단 **`PORTS`** 탭 → 5000번 포트의 🌐 아이콘 클릭)
2. 화면의 3개 섹션을 확인하세요.

| 화면 | 현재 증상 |
|---|---|
| 1. 전체 거래 내역 | ⚠️ 불러오기 실패 |
| 2. 종목별 손익 | ⚠️ 불러오기 실패 |
| 3. 월별 보고서 | ⚠️ 불러오기 실패 |

> 앱은 계속 실행해 둡니다. 코드를 고치면 `--debug` 덕분에 **자동으로 다시 로드**됩니다. 테스트는 **새 터미널 탭**(터미널 우측 `+`)에서 실행하세요.

✅ **체크포인트**: 테스트 3개 실패, 웹 화면 3개 섹션 모두 오류를 직접 확인했다.

---

## Step 3. 미션 1: 🐞 버그 #1 — 화면이 열리지 않는다 (6분)

가장 급한 불부터 끕니다. 거래 내역 화면부터 살려야 시연이 시작됩니다.

### 3-1. 오류 메시지 확보

새 터미널 탭에서 오류의 정체를 직접 확인합니다.

```bash
python -c "from importers import load_all_trades; load_all_trades()"
```

마지막 줄에 `ValueError: could not convert string to float: '71,500'` 와 비슷한 메시지가 나옵니다. **이 오류 메시지 전체**(Traceback 포함)를 복사해 둡니다.

### 3-2. Copilot에게 원인 묻기

Copilot Chat 패널에서 질문합니다. `#file:` 로 파일을 지정하면 Copilot이 해당 파일을 읽습니다.

```text
#file:importers.py #file:data/samsung.csv
load_all_trades()를 실행하면 아래 오류가 나. 원인이 뭐고 어떻게 고쳐야 해?
원인을 먼저 설명하고, 수정한 코드는 최소한으로만 보여줘.

[여기에 복사한 오류 메시지 붙여넣기]
```

### 3-3. 수정 적용

1. Copilot이 Agent 모드에서 제안한 수정을 수락합니다.
2. 반영 전에 **무엇이 바뀌는지 diff를 읽어보세요.** (AI가 제안한 코드는 항상 검토합니다.)

### 3-4. 검증

```bash
python -m pytest -q tests/test_tradelog.py::test_import_all_brokers
```

그리고 브라우저의 TradeLog 탭을 새로고침합니다. **"1. 전체 거래 내역"** 에 8건이 표시되면 성공입니다.

✅ **체크포인트**: `test_import_all_brokers` 통과, 웹 화면 1번 섹션에 8건의 거래가 보인다.

<details>
<summary>🆘 막혔나요? 힌트와 정답</summary>

**힌트 1**: `data/samsung.csv` 를 열어보세요. 다른 증권사 파일과 다른 점이 있나요? (단가 컬럼을 보세요)

**힌트 2**: `importers.py` 의 `_to_number` 함수를 보세요. `"71,500"` 같은 문자열을 `float()` 에 넣으면 어떻게 될까요?

**정답**: 삼성증권 CSV는 숫자에 천 단위 쉼표(`71,500`)가 들어 있는데, `_to_number` 가 쉼표를 제거하지 않아 `float()` 변환이 실패합니다.

```python
def _to_number(text):
    return float(str(text).replace(",", "").strip())
```

</details>

---

## Step 4. 미션 2: 🐞 버그 #2 — 손익 숫자가 이상하다 (6분)

화면은 열렸습니다. 그런데 **"2. 종목별 손익"** 의 숫자를 믿어도 될까요? 고객은 **숫자에 민감한 투자자**입니다. 한 번이라도 틀리면 신뢰를 잃습니다.

### 4-1. 손으로 정답 계산하기 (2분)

삼성전자(005930)의 거래 4건으로 **정답을 직접 계산**해 봅니다.

| 날짜 | 증권사 | 구분 | 수량 | 단가 |
|---|---|---|---|---|
| 03-03 | 키움 | 매수 | 10 | 72,000 |
| 03-06 | 삼성 | 매수 | 10 | 71,500 |
| 03-10 | 키움 | 매수 | 20 | 70,000 |
| 03-20 | 키움 | 매도 | 15 | 75,000 |

- **평균 매수 단가** = (총 매수금액) ÷ (총 매수 수량) = ?
- **실현 손익** = (매도 단가 − 평균 매수 단가) × 매도 수량 = ?

> 계산해 보셨나요? 정답은 아래 힌트 영역에서 확인할 수 있습니다. 먼저 **웹 화면의 삼성전자 실현손익**과 비교해 보세요.

### 4-2. 테스트로 증상 확인

```bash
python -m pytest -q tests/test_tradelog.py::test_summary_realized_pnl
```

기대값과 실제값이 **다르다**는 메시지가 나옵니다. 이 메시지를 복사하세요.

### 4-3. Copilot에게 계산 로직 검토 요청

```text
#file:analysis.py #file:tests/test_tradelog.py
test_summary_realized_pnl 이 실패해. 종목별 실현손익 계산이 이동평균(가중평균) 매수단가 방식이어야 하는데
summarize_by_symbol 함수의 평균 단가 계산이 맞는지 검토해줘.
틀렸다면 왜 틀린 숫자가 나오는지 예시 숫자로 설명하고, 고친 코드를 보여줘.

[여기에 복사한 테스트 실패 메시지 붙여넣기]
```

### 4-4. 수정 적용 및 검증

1. 제안된 코드를 반영합니다. 이때 **"매도 후에도 남은 수량의 평균 단가가 올바르게 유지되는가"** 도 함께 확인하세요.
2. 검증합니다.

```bash
python -m pytest -q
```

`2 passed, 1 failed` (남은 1개는 미구현 기능) 이면 성공입니다. 브라우저 새로고침 후 삼성전자 실현손익이 **61,875** 인지 확인하세요.

✅ **체크포인트**: `test_summary_realized_pnl` 통과, 화면의 삼성전자 실현손익 = 61,875원.

<details>
<summary>🆘 막혔나요? 힌트와 정답</summary>

**정답 계산**: 총 매수금액 = 720,000 + 715,000 + 1,400,000 = 2,835,000원, 총 매수수량 = 40주 → 평균 단가 **70,875원**. 실현손익 = (75,000 − 70,875) × 15 = **61,875원**.

**원인**: `analysis.py` 가 평균 단가를 `sum(가격들) / 매수 횟수` 로 계산합니다. 즉 **수량을 무시한 단순 평균**(71,166.67원)이라 결과가 57,500원으로 틀립니다. 수량 가중 평균을 써야 합니다.

**수정 방향**: 매수 시 `buy_cost`(보유 원가 합계)와 `holding_qty` 를 함께 누적하고, 매도 시 `avg_cost = buy_cost / holding_qty` 로 계산한 뒤 매도분만큼 원가를 차감합니다.

```python
def summarize_by_symbol(trades):
    book = {}
    for t in sorted(trades, key=lambda x: x["date"]):
        s = book.setdefault(t["symbol"], {
            "symbol": t["symbol"], "name": t["name"],
            "buy_cost": 0.0, "holding_qty": 0,
            "realized_pnl": 0.0, "fees": 0.0,
        })
        s["fees"] += t["fee"]
        if t["side"] == "BUY":
            s["buy_cost"] += t["qty"] * t["price"]
            s["holding_qty"] += t["qty"]
        else:
            avg_cost = s["buy_cost"] / s["holding_qty"]
            s["realized_pnl"] += (t["price"] - avg_cost) * t["qty"]
            s["buy_cost"] -= avg_cost * t["qty"]
            s["holding_qty"] -= t["qty"]
    result = []
    for s in sorted(book.values(), key=lambda x: x["symbol"]):
        result.append({
            "symbol": s["symbol"], "name": s["name"],
            "holding_qty": s["holding_qty"],
            "realized_pnl": round(s["realized_pnl"], 2),
            "fees": round(s["fees"], 2),
        })
    return result
```

</details>

---

## Step 5. 미션 3: 🚧 미구현 기능 — 월별 보고서 만들기 (10분)

마지막이자 가장 큰 미션입니다. 김불만 팀장은 **"월별·증권사별 보고서"** 를 시연 핵심으로 잡았지만 구현하지 못하고 떠났습니다. 화면(HTML)과 API 경로는 이미 있고, **계산 함수만 비어 있습니다.**

### 5-1. 현황 파악 (2분)

1. `report.py` 를 열어 `build_monthly_report` 함수와 주석을 읽습니다.
2. `NOTES.txt` 를 열어 팀장이 남긴 메모를 읽습니다.
3. `tests/test_tradelog.py` 의 `test_monthly_report` 에서 **기대하는 출력 형태**를 확인합니다.

> 💡 이것이 **"테스트가 곧 명세서"** 인 상황입니다. 요구사항을 설명해 줄 사람이 없을 때 테스트는 가장 믿을 만한 문서입니다.

### 5-2. Copilot에게 구현 요청 (3분)

```text
#file:report.py #file:tests/test_tradelog.py #file:NOTES.txt
report.py 의 build_monthly_report(trades)를 구현해줘.
- 입력: importers.py 가 만드는 공통 거래 dict 리스트 (키: broker, date, symbol, name, side, qty, price, fee)
- 출력: (월, 증권사)별로 묶은 dict 리스트. 키는 month(YYYY-MM), broker, trade_count, buy_amount, sell_amount, fees
- 금액은 qty * price 로 계산하고, BUY는 buy_amount, SELL은 sell_amount에 더해줘
- 결과는 month, broker 순으로 정렬
- tests/test_tradelog.py 의 test_monthly_report 를 통과해야 해
표준 라이브러리만 사용하고, 코드는 짧고 읽기 쉽게 작성해줘.
```

### 5-3. 반영 & 검증 (3분)

1. 제안 코드를 `report.py` 의 `build_monthly_report` 에 반영하고, 기존의 `raise NotImplementedError(...)` 줄은 **삭제**합니다.
2. 검증합니다.

```bash
python -m pytest -q
```

**`3 passed`** 가 나오면 코드 쪽 미션 완료입니다.

### 5-4. 실제 데이터로 눈으로 확인 (2분)

브라우저를 새로고침하여 **"3. 월별 보고서"** 가 아래와 같이 나오는지 확인합니다. (모두 2025-03)

| 월 | 증권사 | 거래 수 | 매수금액 | 매도금액 | 수수료 |
|---|---|---|---|---|---|
| 2025-03 | kiwoom | 4 | 3,020,000 | 1,125,000 | 1,560 |
| 2025-03 | mirae | 2 | 1,600,000 | 1,680,000 | 1,130 |
| 2025-03 | samsung | 2 | 715,000 | 370,000 | 1,620 |

✅ **체크포인트**: `3 passed`, 화면 3번 섹션의 표가 위 표와 일치한다.

<details>
<summary>🆘 막혔나요? 힌트와 정답</summary>

**힌트**: `(월, 증권사)` 를 키로 하는 딕셔너리에 값을 누적한 뒤, 키를 정렬해서 리스트로 만드세요. 월은 날짜 문자열의 앞 7글자(`"2025-03-20"[:7]`)입니다.

**정답 예시**

```python
from collections import defaultdict


def build_monthly_report(trades):
    groups = defaultdict(lambda: {
        "trade_count": 0, "buy_amount": 0, "sell_amount": 0, "fees": 0,
    })
    for t in trades:
        g = groups[(t["date"][:7], t["broker"])]
        g["trade_count"] += 1
        amount = t["qty"] * t["price"]
        if t["side"] == "BUY":
            g["buy_amount"] += amount
        else:
            g["sell_amount"] += amount
        g["fees"] += t["fee"]
    return [
        {"month": month, "broker": broker, **groups[(month, broker)]}
        for (month, broker) in sorted(groups)
    ]
```

화면에 표가 안 나온다면 `app.py` 에서 `/api/report/monthly` 가 `build_monthly_report` 를 호출하는지, 브라우저 개발자 도구/터미널의 Flask 로그에 오류가 없는지 확인하세요.

</details>

---

## Step 6. 작전 종료: 최종 검증 & 저장 (4분)

### 6-1. 최종 점검 체크리스트

```bash
python -m pytest -v
```

| 확인 항목 | 기준 | 완료 |
|---|---|---|
| 테스트 | `3 passed` | ☐ |
| 화면 ① 전체 거래 내역 | 8건 표시 (키움 4 / 미래에셋 2 / 삼성 2) | ☐ |
| 화면 ② 종목별 손익 | 삼성전자 61,875 / 네이버 80,000 / SK하이닉스 10,000 | ☐ |
| 화면 ③ 월별 보고서 | 3개 행, Step 5-4 표와 일치 | ☐ |

### 6-2. GitHub에 저장 (Commit & Push)

1. 좌측 **Source Control**(가지 모양 아이콘)을 엽니다.
2. 변경된 파일 3개(`importers.py`, `analysis.py`, `report.py`)를 확인합니다.
3. 변경 사항을 모두 스테이징 합니다.
4. 메시지 입력란에 아래와 같이 적고 **커밋** → **변경 내용 동기화** 를 누릅니다.

```text
fix: 쉼표 숫자 파싱, 가중평균 손익 계산 수정 / feat: 월별 증권사별 보고서 구현
```

### 6-3. Codespace 정리 (무료 사용량 아끼기)

1. <https://github.com/codespaces> 로 이동합니다.
2. 사용한 Codespace 오른쪽 `···` → **`Stop codespace`** 를 누릅니다. (실습 후 더 쓰지 않을 것이라면 `Delete`)

### 6-4. 📲 노휴가 과장의 최종 보고 (선택)

회사에 보낼 한 줄 보고를 Copilot Space에서 만들어 봅시다. (Chat 한도가 남았다면)

```text
이 프로젝트의 오늘 수정 내역(쉼표 숫자 파싱 버그, 평균단가 계산 버그, 월별 보고서 구현)을
비개발자 임원이 읽을 수 있게 5줄 이내로 요약하고, 월요일 시연 전 남은 위험 요소 2가지를 덧붙여줘.
```

🎉 **미션 클리어!** 노휴가 과장은 다시 해변으로 돌아갑니다.

---

## 🧠 회고: 오늘 배운 것

1. **Copilot Space**: 낯선 프로젝트를 "아는 동료"에게 묻듯 파악할 수 있다. 자료와 지침을 한 번 설정하면 팀이 함께 재사용한다.
2. **Codespaces**: 태블릿 브라우저만으로 설치 없이 개발·실행·테스트·커밋까지 가능하다.
3. **Copilot Chat 활용 패턴**: 오류 메시지 + 관련 파일(`#file:`) + 기대 동작을 함께 주면 한 번에 정확한 답을 얻는다. (Free 한도를 아끼는 방법이기도 하다)
4. **테스트는 명세서**: 인수인계 문서가 없을 때 테스트가 요구사항을 알려주고, AI의 수정이 맞는지 판별해 준다.
5. **AI의 제안은 반드시 검토**: 손으로 정답을 계산해 본 것(Step 4)이 AI 결과를 검증하는 가장 확실한 방법이었다.

### 토론 질문

- Copilot이 제안한 코드가 테스트는 통과하지만 **엉뚱한 방식**으로 동작한다면 어떻게 알아챌 수 있을까요?
- 이런 인수인계 상황을 **미리 방지**하려면 Space를 어떻게 활용할 수 있을까요?

### 🚀 확장 과제 (시간이 남는다면)

- 보고서 화면에 **월별 합계 행** 추가하기
- 4번째 증권사 CSV 형식을 추가하고 `BROKERS` 설정만으로 동작시키기
- 매도 수량이 보유 수량을 초과할 때(데이터 오류) 명확한 오류 메시지를 내도록 방어 코드 추가하기
- 수수료를 반영한 **순손익(net P&L)** 계산 추가하기

---

## 🛠️ 문제 해결 (Troubleshooting)

| 증상 | 해결 방법 |
|---|---|
| Copilot Chat 아이콘이 보이지 않음 | 확장 탭에서 `GitHub Copilot Chat` 설치 여부 확인 후 Codespace 새로고침. <https://github.com/settings/copilot> 에서 Free 활성화 확인 |
| "한도에 도달했습니다" 메시지 | Copilot Free 월 한도 소진. 이 랩의 모든 단계에는 **힌트/정답 접기 영역**이 있으니 그것으로 계속 진행 가능 |
| 앱 포트 알림이 안 뜸 | 하단 `PORTS` 탭에서 5000번 포트 확인. 없으면 `flask --app app run --debug` 재실행 |
| `ModuleNotFoundError: flask` | `pip install -r requirements.txt` 실행 |
| `python -m pytest` 에서 import 오류 | 터미널 위치가 저장소 루트(`/workspaces/tradelog-rescue`)인지 확인 |
| 코드를 고쳤는데 화면이 그대로 | 브라우저 새로고침, Flask가 중지됐다면 재실행 |
| Space에 저장소가 추가되지 않음 | Private 저장소 접근 권한 허용 여부 확인, 안 되면 `Add files` 로 개별 파일 추가 |

---

## 부록. 참고 자료

- [GitHub Copilot 플랜 비교](https://docs.github.com/en/copilot/get-started/plans)
- [Copilot 사용량 한도](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/usage-limits)
- [GitHub Codespaces 문서](https://docs.github.com/en/codespaces)
- [Copilot Spaces 문서](https://docs.github.com/en/copilot/using-github-copilot/copilot-spaces)

> ⚠️ Copilot 요금제·한도와 UI는 자주 바뀝니다. 실습 직전에 위 문서와 실제 화면을 한 번 확인하세요.
