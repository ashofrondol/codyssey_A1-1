# A1-1 : 쇼핑몰에서 누가 자주 오고 많이 사는지 분석해서 단골 찾기

> 분야: AI/SW 심화 · 데이터 분석 · 학습시간: 60시간 · 필수

## 목차

1. [프로젝트 개요](#프로젝트-개요) · [데이터 설명](#데이터-설명)
2. [주요 분석 결과](#주요-분석-결과): 세그먼트별 고객 수와 매출
3. [비즈니스 인사이트](#비즈니스-인사이트): 3가지, 각각 근거·실행·검증
4. [결과 요약](#결과-요약): 명세 기준 통과 여부와 해석 · [명세에서 확인할 점](#명세에서-확인할-점)
5. [공부용 문서](#공부용-문서): 개념을 파트별로
6. [실행 증거](#실행-증거-노트북과-결과-파일) · [최종 결과물](#최종-결과물) · [프로젝트 구조](#프로젝트-구조)
7. [개발 환경과 제약 사항](#개발-환경과-제약-사항) · [실행 방법](#실행-방법)

## 프로젝트 개요

이커머스(온라인 쇼핑몰) 플랫폼의 상품·거래 데이터를 분석해서, 어떤 고객이 자주 오고 많이 사는지 찾아내는 미션이다. 데이터에는 상품명(텍스트), 가격(수치), 카테고리(범주), 등록일(날짜), 상품 이미지(배열)처럼 형태가 다른 데이터가 섞여 있는데, 이런 데이터를 **멀티 모달 데이터**(여러 형태가 섞인 데이터)라고 한다. NumPy의 **벡터 연산**(반복문 없이 배열 전체를 한 번에 계산하는 방식)으로 이미지를 숫자로 바꾸고, Pandas로 **EDA**(탐색적 데이터 분석, 데이터를 요약하고 그려 보며 특징을 파악하는 일)와 통계 분석을 한다. 마지막으로 **RFM 분석**(Recency 최근성, Frequency 빈도, Monetary 금액으로 고객을 나누는 기법)으로 고객을 세분화하고 비즈니스 전략을 제안한다. 여기서 익히는 전처리와 특성 공학은 이후 컴퓨터 비전, 자연어 처리, 머신러닝 미션의 기반이 된다.

**핵심 과제** (명세의 "반드시 수행하는 핵심 과제")

1. 멀티 모달 데이터(수치 + 텍스트 + 이미지 배열)를 NumPy 벡터 연산으로 통합 처리하는 파이프라인을 Class로 구축한다.
2. IQR 이상치 탐지, 그룹별 결측치 대치, 6종 시각화를 포함한 완전한 탐색적 데이터 분석(EDA)을 수행한다.
3. RFM 분석으로 고객을 4개 이상 세그먼트로 분류하고, 데이터 근거에 기반한 비즈니스 전략을 제안한다.

### 이 문서를 읽는 법

- **결과만 보려면**: [데이터 설명](#데이터-설명) → [주요 분석 결과](#주요-분석-결과) → [비즈니스 인사이트](#비즈니스-인사이트)
- **처음 공부하는 사람, 비전공자**: [0. 큰 그림](docs/01_big_picture.md#데이터-분석은-ai의-어디에-있나)에서 흐름과 역사를 보고, [수학·통계 준비](docs/02_statistics.md)에서 숫자 예시로 개념을 익힌 뒤, [개념 설명](docs/04_preprocessing.md)에서 "왜 이렇게 했나"를 이 과제의 실제 수치로 확인한다. 모르는 말은 [용어 사전](docs/08_glossary_references.md#용어-사전)에서 찾는다.
- **공식만 모아 보려면**: 02\~06 문서 뒤쪽의 "기초 풀이"를 본다. 공부하는 방법과 추천 순서는 [큰 그림과 공부 순서](docs/01_big_picture.md)에 있다.
- 개념 설명용 그림은 `docs/figures/`(가상 데이터), 과제 실행 결과 그림은 `outputs/`(실제 데이터)에 있다.
- **원 논문 발췌**: 이 과제에서 쓴 방법이 처음 나온 논문은, 그 방법을 처음 설명하는 자리에 **"이 방법은 어디서 왔나"** 로 붙였다. **원문에서 직접 확인한 문장만** 짧게 옮겼다. 따옴표 안은 원문 그대로(영어)이고 괄호 안은 쪽 번호다. 오래된 논문은 스캔본이라 수식 기호는 원문 표기를 그대로 두었다. 원문을 구하지 못한 자료는 인용 없이 요약만 적고 **원문 확인 못 함**으로 표시했다. 어느 논문이 어디에 있는지는 [원 논문 발췌가 있는 곳](docs/08_glossary_references.md#원-논문-발췌가-있는-곳)에 모았다.

## 데이터 설명

| 데이터 | 규모 | 주요 컬럼 | 출처·라이선스 |
|---|---|---|---|
| 거래 데이터 `online_retail_II.csv` | 1,067,371행 × 8열, 2009-12-01 \~ 2011-12-09 | `Invoice`, `StockCode`, `Description`(상품명), `Quantity`, `InvoiceDate`, `Price`, `Customer ID`, `Country` | [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii). Chen, D. (2012). https://doi.org/10.24432/C5CG6D. CC BY 4.0 |
| 상품 데이터 `products.csv` + 이미지 | 2,000개 × 11열 + 이미지 2,000장 (대부분 80×60) | `gender`, `masterCategory`, `articleType`, `baseColour`, `season`, `year`, `usage`, `productDisplayName`(상품명), `image_path` | [Fashion Product Images (Small)](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small), MIT. [Hugging Face 미러](https://huggingface.co/datasets/ashraq/fashion-product-images-small)에서 표본 추출 |

- **데이터 유형**: 수치형(`Quantity`, `Price`, `year`), 범주형(`Country`, `masterCategory` 등), 날짜형(`InvoiceDate`), 텍스트(상품명 두 종류), 이미지(배열) 5가지.
- **두 데이터의 관계**: 서로 다른 회사의 데이터라 상품이 연결되지 않는다. 거래 데이터로 고객·매출·RFM을 분석하고, 상품 데이터로 멀티 모달 피처 엔지니어링을 한다.
- **RFM 거래 컬럼**: `customer_id` = `Customer ID`, `order_date` = `InvoiceDate`, `amount` = `Quantity × Price`. Recency 기준일은 마지막 거래일(2011-12-09) 다음 날인 2011-12-10이다.
- **전처리 요약** (기준과 근거는 [개념 설명 1-1](docs/04_preprocessing.md#1-1-전처리-기준-무엇을-빼고-무엇을-남기나))
  - 모든 열이 같은 완전 중복 34,335행을 지웠다. 대부분(22,844행)은 원본 엑셀의 두 시트가 2010년 12월 1\~9일을 겹쳐 담아 생긴 것이다.
  - 배송비·수수료·회계 조정 같은 비상품 코드 26종(5,801행)을 뺐다.
  - 남은 1,027,235행 중 취소 주문(`Invoice`가 C로 시작) 17,915행과 단가 0 이하 5,963행은 판매 분석에서 뺐다.
  - RFM 금액은 취소를 뺀 **순 구매 금액**으로 계산했다. 취소 금액은 고객 번호가 있는 구매의 4.2%다.
  - 고객 번호 결측 22.7%는 RFM에서만 제외했다.
- 열 하나하나의 뜻은 [컬럼 사전](docs/07_dataset_spec.md#컬럼-사전-각-열은-무엇을-뜻하나)에 있다.

## 주요 분석 결과

![RFM 세그먼트](outputs/rfm_segments_bar.png)

| 세그먼트 | 고객 수 (비중) | 평균 Recency | 평균 주문 수 | 평균 순 구매 금액 | 매출 비중 |
|---|---|---|---|---|---|
| VIP | 1,274명 (21.8%) | 19일 | 17.1회 | 8,869파운드 | **69.1%** |
| Loyal | 1,399명 (24.0%) | 70일 | 5.4회 | 1,839파운드 | 15.7% |
| Potential | 380명 (6.5%) | 105일 | 1.4회 | 529파운드 | 1.2% |
| New | 446명 (7.6%) | 27일 | 1.5회 | 540파운드 | 1.5% |
| At Risk | 826명 (14.2%) | 366일 | 5.0회 | 1,740파운드 | 8.8% |
| Churned | 1,507명 (25.8%) | 456일 | 1.3회 | 405파운드 | 3.7% |

세그먼트 규칙(R, F, M은 고객 순위를 5등분한 1\~5점): VIP는 R·F·M 모두 4 이상, Loyal은 R·F 3 이상, New는 R 4 이상이면서 F 2 이하, At Risk는 R 2 이하이면서 F 3 이상, Churned는 R·F 모두 2 이하, 나머지는 Potential.

- 거래 한 줄의 금액은 중앙값 10.08파운드, 평균 19.58파운드다. 대량 도매 주문이 평균을 끌어올리는 오른쪽으로 긴 분포다.
- 주문 빈도와 금액은 순위 상관(Spearman) 0.86으로 강하게 함께 움직인다.
- 매출은 두 해 모두 11월이 최고다(2011년 11월 145만 파운드). 2011년 1\~11월 매출의 40.5%가 9\~11월에 나왔다.

![월별 매출](outputs/monthly_revenue.png)

## 비즈니스 인사이트

**인사이트 1. 매출의 69%가 고객 22%(VIP)에게서 나온다**

- (근거) VIP 1,274명(전체의 21.8%)이 순 매출의 69.1%(1,130만 파운드)를 냈다. 상위 1% 고객만으로도 매출의 31.1%다(위 세그먼트별 매출 비중 막대그래프).
- (실행) VIP 대상 → 대량 구매 할인 단가, 전담 담당자, 신상품 선공개 같은 전용 혜택 → VIP 이탈을 막는다. VIP 1명이 떠나면 평균 8,869파운드(2년 순 구매 금액)를 잃는다.
- (검증) VIP 중 도매업체와 개인 고객이 얼마나 섞여 있는지 알 수 있는 고객 유형 데이터가 추가로 필요하다. 도매업체라면 할인보다 결제 조건이나 배송 혜택이 더 효과적일 수 있다.

**인사이트 2. 단골이었다가 1년 가까이 오지 않는 At Risk 고객이 826명 있다**

- (근거) At Risk 826명(14.2%)은 2년간 평균 5.0번 주문했지만, 평균 366일 동안 구매가 없다. 이 고객들의 순 구매 금액 합은 144만 파운드(매출의 8.8%)다(노트북 7장 세그먼트 표, R × F 히트맵).
- (실행) At Risk 대상 → 과거 구매 상품의 재입고·신상품 안내와 복귀 쿠폰 발송 → 이 중 10%(약 83명)만 돌아와도, 평균 순 구매 금액 1,740파운드 수준의 고객을 되찾는다.
- (검증) 반증 가능성: 도매 고객이 폐업했거나 거래처를 바꾼 것이라면 쿠폰은 효과가 없다. 이탈 사유를 알려면 고객 설문이나 경쟁사 가격 데이터가 필요하다.

**인사이트 3. 매출은 9\~11월에 몰리고, 12월 첫 구매 고객의 재구매율은 조금 낮다**

- (근거) 2011년 1\~11월 매출의 40.5%가 9\~11월에 나왔고, 11월 매출은 2월의 2.86배다(위 월별 매출 라인차트). 2010년 12월에 처음 산 76명의 2011년 1\~6월 재구매율은 월평균 7.9%다(아래 코호트 히트맵). 같은 기간 2010년 9\~11월 코호트는 9.8\~11.4%였다. 조금 낮지만 76명뿐이라 우연일 수 있다. 다른 달 코호트의 1\~6개월 뒤 평균 19.6%에는 성수기가 섞여 있어 바로 비교할 수 없다.
- (실행) 11\~12월 첫 구매 고객 대상 → 첫 구매 후 30일 안에 1월용 재구매 쿠폰과 비시즌 상품 안내 발송 → 이 코호트의 재구매율을 직전 코호트 수준(약 10\~11%)으로 끌어올린다. 재고와 광고는 9월 이전에 준비한다.
- (검증) 12월 첫 구매 고객이 선물을 한 번 사는 개인 고객인지는 알 수 없어, 고객 유형 데이터가 추가로 필요하다. 또 12월 코호트는 2010년 한 번만 관측했으므로(2011년 12월은 9일까지만 있음) 매년 반복되는 현상인지 다음 해 데이터로 확인해야 한다.

![코호트 재구매율](outputs/bonus_cohort_heatmap.png)

## 결과 요약

| 항목 | 명세 기준 | 결과 | 통과 |
|---|---|---|---|
| 데이터 건수 | 최소 1,000건 이상 | 거래 1,067,371행, 상품 2,000개 | ✅ |
| 컬럼 수 | 8개 이상 | 거래 8열, 상품 11열 (+ 파생 피처) | ✅ |
| 데이터 유형 수 | 수치형, 범주형, 날짜형, 이미지(배열) 중 최소 3가지 이상 | 4가지 모두 (+ 텍스트) | ✅ |
| `DataAnalyzer` 필수 메서드 | 최소 4개 (`load_data`, `handle_missing_values`, `detect_outliers`, `calculate_rfm`) | 4개 (`handle_missing()` 별칭 포함) + `treat_outliers`, `add_image_features`, `add_text_features`, `summary_stats`, `correlations`, `scale`, `cohort_retention` 등 | ✅ |
| 노트북 실행 | 오류 없이 실행 | 코드 셀 56개 순서대로 실행, 에러 0개 ([outputs/run_log.txt](outputs/run_log.txt)) | ✅ |
| 전처리 기준 | (명세에 없음, 추가) | 완전 중복 34,335행 삭제, 비상품 코드 26종 5,801행 제외, 근거는 [개념 설명 1-1](docs/04_preprocessing.md#1-1-전처리-기준-무엇을-빼고-무엇을-남기나) | ✅ |
| 그룹별 결측치 대치 로직 | 1가지 이상 | `Description`을 `StockCode`별 최빈값으로 3,882칸 대치 (`group_mean`, `group_median`도 지원). 그룹 대치의 분산 축소·그룹 차이 과장을 `Price` 실험으로 확인 | ✅ |
| 이미지 피처 | 반복문 없이 배열 연산 | `images.mean(axis=(1, 2))`, 반복문 결과와 차이 0.0, 반복문보다 약 4배·순수 파이썬보다 약 21배 빠름 | ✅ |
| 상관계수 분석 | 최소 2쌍 이상 | 5쌍 (Pearson·Spearman) | ✅ |
| 스케일링 | (명세에 없음, 추가) | `scale()`로 표준화·Min-Max·로버스트·로그 비교. 꼬리가 긴 RFM에는 로그 → 표준화가 R·F·M을 33 : 33 : 33로 고르게 반영 | ✅ |
| 차트 유형 | 6가지 유형 각각 1개 이상 | 히스토그램, 박스플롯, 막대그래프, 히트맵, 산점도, 라인차트 모두 (제목·축 레이블 포함) | ✅ |
| RFM 세그먼트 수 | 최소 4개 그룹 | 6개 (VIP, Loyal, Potential, New, At Risk, Churned) | ✅ |
| README 비즈니스 인사이트 | 3가지 이상, 각각 근거·실행·검증 포함 | 3가지 | ✅ |
| 보너스 | 이미지 고급 피처, 코호트, 인터랙티브 | 3가지 모두 | ✅ |

**명세에서 해석이 필요했던 부분과 처리 방법**

- **이미지 읽기와 Pillow**: `plt.imread()`로 파일을 배열로 읽기만 하고, 흑백 변환·크기 맞추기·통계는 모두 NumPy로 했다. 코드에서 Pillow를 직접 import하지 않았다([개발 환경과 제약 사항](#개발-환경과-제약-사항)의 "Pillow 사용 기준").
- **코호트의 가입 월**: 가입일 컬럼이 없어 첫 구매 월을 가입 월로 봤다. 데이터가 2009년 12월에 시작하므로 2009-12 코호트에는 그 전부터의 기존 고객이 섞여 재구매율이 높게 나온다.
- **Spearman 상관**: pandas의 Spearman은 허용 라이브러리가 아닌 SciPy가 필요해서, 순위로 바꾼 뒤 Pearson을 계산하는 방식으로 직접 구현했다.

## 명세에서 확인할 점

- **이미지 데이터가 필수인지**: 기능 요구 사항 1은 데이터 유형을 "수치형, 범주형, 날짜형, 이미지(배열) 중 최소 3가지 이상"이라고 해서 이미지가 없어도 되는 것처럼 읽힌다. 그러나 핵심 과제는 "멀티 모달 데이터(수치 + 텍스트 + 이미지 배열)"를 처리한다고 하고, 기능 요구 사항 3은 각 이미지의 평균과 표준편차를 컬럼으로 추가하라고 한다. 실제로는 이미지 배열이 있어야 요구 사항을 모두 채울 수 있다. 또 텍스트(상품명)는 피처 엔지니어링에서 필수인데 데이터 유형 목록에는 없다.
- **데이터 건수·컬럼 수가 어느 데이터에 적용되는지**: 미션 소개는 "상품 데이터"를 분석한다고 하고, RFM에는 `customer_id`, `order_date`, `amount`를 가진 "거래 데이터"가 필요하다. "최소 1,000건 이상, 8개 이상의 컬럼" 기준이 상품 데이터, 거래 데이터, 둘을 합친 데이터 중 어디에 적용되는지 명세에 나와 있지 않다.
- **`imread()`의 출처**: OpenCV, Pillow 등 이미지 처리 전용 라이브러리는 금지인데, 허용 범위에서는 "`imread()` 사용 가능"이라고만 적혀 있다. 허용 라이브러리 중에서는 Matplotlib의 `imread()`로 보이지만 명세가 어느 라이브러리의 함수인지 밝히지 않았다. 게다가 Matplotlib 3.11의 `imread()`는 내부적으로 Pillow를 써서 이미지를 읽으므로, "Pillow 금지"가 직접 import만 금지하는 것인지 확인이 필요하다.
- **코호트 분석의 가입 월**: 보너스 2는 "가입 월별" 재구매율을 요구하지만, 필수 컬럼에는 가입일이 없다. 가입일 컬럼이 없으면 첫 구매월로 대신할 수 있는지 명세에 나와 있지 않다.

## 공부용 문서

개념의 원리, 손계산 예시, 원 논문 발췌와 계보는 파트별 문서로 나눴다. 처음이면 번호 순서대로 읽는다.

| 파트 | 무엇을 알 수 있나 |
|---|---|
| [큰 그림과 공부 순서](docs/01_big_picture.md) | 데이터 분석의 흐름 7단계, 도구의 역사, 추천 학습 순서, 공부하는 방법 |
| [수학·통계 준비 1\~5: 대표값, 퍼짐, 상관](docs/02_statistics.md) | 평균·중앙값, 표준편차, 사분위수·IQR, 로그, Pearson·Spearman 상관. 손계산 예시 |
| [수학·통계 준비 6\~11: 배열, 스케일링, 인코딩](docs/03_arrays_scaling.md) | 이미지 배열, 축과 벡터 연산, 분위수 점수, 스케일링, 왜도, 인코딩, 자주 쓰는 함수 |
| [개념 설명 1\~5: 데이터를 고치고 숫자로 바꾸기](docs/04_preprocessing.md) | 전처리 기준, 결측치, 이상치, 피처 엔지니어링, 상관, 스케일링을 왜 그렇게 했나 |
| [개념 설명 6: 시각화](docs/05_visualization.md) | 그래프 고르기, Anscombe, 시각화의 역사 |
| [개념 설명 7\~8: RFM과 코호트](docs/06_rfm_cohort.md) | RFM 점수와 세그먼트 규칙, 코호트, 머신러닝으로 확장, 고객 세분화 계보 |
| [데이터 사전과 명세 체크리스트](docs/07_dataset_spec.md) | 컬럼 사전, 데이터셋 후보 비교, 할 일 체크리스트, 보너스, 명세의 결과 예시 |
| [용어 사전과 참고 자료](docs/08_glossary_references.md) | 용어 사전, 출처, 원 논문 발췌 위치와 확인 여부 |

## 실행 증거: 노트북과 결과 파일

노트북은 **실행한 상태 그대로**(출력과 그림 포함) 저장했다. GitHub에서 [notebooks/analysis_report.ipynb](notebooks/analysis_report.ipynb)를 열면 실행 결과를 바로 볼 수 있다.

- **실행 기록**: [outputs/run_log.txt](outputs/run_log.txt)
  - 실행 명령, 시작·끝 시각, 라이브러리 버전
  - 코드 셀 56개가 1번부터 56번까지 순서대로 실행됐고, **에러 출력 0개**, 노트북 안 그림 11장
- **노트북 안에서 바로 확인할 수 있는 표**:
  - 데이터 shape와 dtypes (`info()`, 1-1절)
  - 피처를 만든 뒤의 상위 행 (4-1, 4-2절)
  - `summary_stats`, `correlations` 결과 (6-1절, 8절)
  - 세그먼트별 요약 (7절)

**6종 차트와 결과 파일** (모든 차트에 제목과 축 레이블이 있다)

| 차트 유형 | 파일 | 무엇을 그렸나 | 노트북 절 |
|---|---|---|---|
| 히스토그램 | [histograms.png](outputs/histograms.png) | 거래 금액(로그), 이미지 밝기 평균·표준편차의 분포 | 6-1 |
| 박스플롯 | [outlier_before_after.png](outputs/outlier_before_after.png) | 거래 금액의 이상치 처리 전후 (+ 히스토그램) | 5-2 |
| 막대그래프 | [rfm_segments_bar.png](outputs/rfm_segments_bar.png), [product_scatter_bar.png](outputs/product_scatter_bar.png) | 세그먼트별 고객 수·매출 비중, 상품 카테고리 빈도 | 7, 8 |
| 히트맵 | [correlation_heatmaps.png](outputs/correlation_heatmaps.png), [rfm_heatmap_scatter.png](outputs/rfm_heatmap_scatter.png) | 상관행렬, R × F 점수별 고객 수 | 8, 7 |
| 산점도 | [rfm_heatmap_scatter.png](outputs/rfm_heatmap_scatter.png), [product_scatter_bar.png](outputs/product_scatter_bar.png) | 빈도 × 금액(세그먼트 색), 이미지 밝기 평균 × 표준편차 | 7, 8 |
| 라인차트 | [monthly_revenue.png](outputs/monthly_revenue.png) | 월별 매출과 고객 수 | 6-2 |
| 막대그래프 + 히스토그램 | [scaling_methods.png](outputs/scaling_methods.png) | 스케일링 방법별로 R·F·M이 고객 간 거리에서 차지하는 비중, Monetary 분포 | 8-1 |
| (그 밖) | [image_feature_examples.png](outputs/image_feature_examples.png), [bonus_image_features.png](outputs/bonus_image_features.png), [bonus_cohort_heatmap.png](outputs/bonus_cohort_heatmap.png), [rfm_interactive.html](outputs/rfm_interactive.html) | 이미지 피처 예시, 보너스 1·2·3 | 4-1, 10 |

**이상치 처리 전후 박스플롯** (5-2절)

- 왼쪽 박스플롯: 처리 전에는 경계(38.06파운드) 위로 점이 168,469파운드까지 이어진다. 처리 후(clip)에는 모든 값이 경계 안에 있다.
- 오른쪽 히스토그램: 잘라 붙인 값이 경계에 모여 막대 하나가 솟았다. clip이 행은 남기고 값만 당긴다는 뜻이다.

![이상치 처리 전후](outputs/outlier_before_after.png)

## 최종 결과물

GitHub 레포지토리 URL로 제출한다.

| 결과물 | 경로 | 포함할 내용 | 상태 |
|---|---|---|---|
| 데이터 분석 파이프라인 모듈 | `src/pipeline.py` | 원본 데이터를 입력받아 전처리, 피처 엔지니어링, 요약 통계를 수행하는 Python Class. 절차 지향 스크립트가 아닌 객체 지향(OOP) 구조 | ✅ |
| 분석 리포트 노트북 | `notebooks/analysis_report.ipynb` | 전처리 결과 시각화, 통계 분석, RFM 기반 고객 세분화 결과. 주요 분석 단계마다 마크다운 설명 | ✅ |
| README.md | `README.md` | 프로젝트 개요, 데이터 설명, 비즈니스 인사이트 3가지 이상, 실행 방법 | ✅ |

## 프로젝트 구조

```
codyssey_A1-1/
├── src/
│   ├── pipeline.py              # DataAnalyzer 클래스: 로드, 결측치·이상치, 이미지·텍스트 피처, 통계, RFM, 코호트
│   └── plot_style.py            # 그림 공통 설정 (한글 글꼴, outputs/ 저장)
├── notebooks/
│   └── analysis_report.ipynb    # 분석 리포트: EDA, 통계, 6종 시각화, RFM 세분화, 인사이트, 보너스
├── scripts/
│   └── download_data.py         # 데이터 내려받기 (표준 라이브러리만 사용)
├── outputs/                     # 노트북이 저장한 그림 11장 + 인터랙티브 차트(rfm_interactive.html) + 실행 기록(run_log.txt)
├── data/                        # 원본 데이터. 용량과 라이선스 때문에 git에서 제외
├── docs/                        # 01 ~ 08 공부용 문서
│   └── figures/                 # 공부용 문서의 개념 그림과 생성 스크립트 (가상 데이터)
│                                #   make_figures.py: fig01 ~ fig07, make_lineage.py: fig08 고객 세분화 계보
├── setup.sh                     # 준비 스크립트 (source ./setup.sh)
├── pyproject.toml, uv.lock      # uv 프로젝트 설정
└── README.md
```

## 개발 환경과 제약 사항

**개발 환경**

- Python 3.8 이상
- 허용 라이브러리: NumPy, Pandas, Matplotlib, Seaborn
- 보너스 과제 3에 한하여 Plotly 사용을 예외적으로 허용한다.

**금지 사항**

- OpenCV, Pillow 등 이미지 처리 전용 라이브러리 사용 금지. NumPy 배열 연산으로 직접 구현한다.
- Scikit-learn, NLTK 등 머신러닝/자연어처리 라이브러리 사용 금지.
- 자동 EDA 라이브러리(pandas-profiling, sweetviz 등) 사용 금지.

**이미지 처리 허용 범위**

- 이미지 입력/변환: `imread()` 사용 가능. 반환되는 NumPy 배열을 직접 조작한다.
- 저장/복구: CSV에 배열이 문자열로 저장되는 경우 `fromstring()` 또는 `ast.literal_eval()`로 복구한다.
- 리사이즈: NumPy 슬라이싱(`arr[::n, ::n]`)으로 단순 다운샘플링을 수행한다.

**Pillow 사용 기준 (명세 해석)**

Matplotlib 3.11의 `plt.imread()`는 PNG를 포함한 모든 이미지 파일을 내부적으로 Pillow로 디코딩한다. 그래서 "Pillow가 쓰였느냐"가 아니라 **Pillow로 무엇을 하느냐**로 판단한다. 명세가 막으려는 것은 이미지를 다루는 계산을 라이브러리에 맡기는 것이다("NumPy 배열 연산으로 직접 구현한다", "반환되는 NumPy 배열을 직접 조작한다"). 파일을 숫자 배열로 바꾸는 입구까지만 라이브러리를 쓰고, 그 뒤의 계산은 모두 NumPy로 한다.

| 쓰임 | 예 | 판단 |
|---|---|---|
| 파일 → 배열 디코딩 (Matplotlib을 통해) | `plt.imread(path)` | 허용으로 본다. 명세가 직접 허용한 함수이고, Pillow는 압축을 푸는 데만 쓰인다 |
| 파일 → 배열 디코딩 (Pillow 직접 호출) | `np.array(Image.open(path))` | 회색 지대. 하는 일은 같지만 금지 라이브러리를 직접 `import`하므로 쓰지 않는다 |
| 크기 바꾸기 | `Image.resize()`, `thumbnail()` | 금지. NumPy 슬라이싱 `arr[::n, ::n]`으로 한다 |
| 흑백 변환, 자르기 | `convert('L')`, `crop()` | 금지. `img[..., :3] @ [0.299, 0.587, 0.114]`, `img[y1:y2, x1:x2]`로 한다 |
| 필터, 통계 | `ImageFilter`, `ImageStat` | 금지. 평균·표준편차는 `np.mean`, `np.std`로 직접 계산한다 |

지키는 방법:

- 이미지 읽기는 `plt.imread()`만 쓰고, 다운샘플링·흑백 변환·통계는 모두 NumPy로 한다.
- 코드에 Pillow를 직접 쓰지 않았는지 `grep -rn "PIL" src notebooks`로 확인한다(아무것도 나오지 않아야 한다).
- 리포트에 근거를 한 줄 남긴다. 예: "이미지는 명세가 허용한 `plt.imread()`로만 읽었다. 이 함수는 내부적으로 Pillow로 파일을 디코딩하지만, 코드에서 Pillow를 직접 import하거나 그 처리 기능을 쓰지 않았다."
- `plt.imread()`는 PNG를 0\~1 실수(float)로, JPG 등 다른 형식은 정수(보통 0\~255의 uint8)로 돌려준다. 형식이 섞이면 평균·표준편차 피처의 단위가 달라지므로 하나로 맞춘다(예: JPG 배열을 255로 나누기).
- 가장 확실한 것은 운영진 확인이다([명세에서 확인할 점](#명세에서-확인할-점) 참고).

**데이터셋 조건**

- Kaggle, AI Hub 등에서 이커머스/상품 관련 데이터를 수집하거나 제공된 샘플을 사용한다.
- 이미지 데이터는 NumPy 배열 형태로 변환하여 사용한다.
- 공개 라이선스(CC-BY, MIT 등) 데이터를 우선 사용하고, 출처를 반드시 명시한다.

## 실행 방법

**1. 환경 준비** ([uv](https://docs.astral.sh/uv/) 사용. 분석은 Python 3.13에서 확인했다)

**한 번에 준비하기 (Mac의 zsh·bash)**: 저장소 맨 위 폴더에서 실행한다.

```bash
source ./setup.sh
```

[setup.sh](setup.sh)는 [CabinMacSetupFile](https://github.com/Rara-rookie/CabinMacSetupFile)을 `~/.cache/codyssey`에 클론하고, 그 안의 `uv.sh`로 [uv](https://docs.astral.sh/uv/)를 활성화한 뒤 `uv sync --locked`로 라이브러리를 설치한다. uv가 없으면 관리자 권한 없이 `~/.local/bin`에 설치한다. Python은 `.python-version`에 적힌 버전을 uv가 받는다. 터미널 설정을 바꾸므로 `bash`가 아니라 `source`로 실행한다. 준비가 끝나면 이 문서의 `uv run ...` 명령을 그대로 쓴다. 새 터미널을 열어 `uv`를 찾지 못하면 같은 명령을 다시 실행한다.

`uv.sh`는 Python 3.12와 그 pip도 준비하고, 현재 터미널에 바탕 화면으로 가는 별칭 `d`를 만든다. 잠시 꺼 둔 `python`·`pip` 별칭은 `source ./setup.sh off`로 되돌린다.

uv가 이미 있으면 아래 명령만 실행해도 된다.

```bash
uv sync
```

**Ubuntu 24.04 LTS (OrbStack 등 리눅스)**: 시스템 패키지와 uv를 먼저 설치하고 `uv sync --locked`를 쓴다. `fonts-nanum`은 그림의 한글(NanumGothic), `libgomp1`은 병렬 계산용이다. Jupyter는 `uv run jupyter lab --no-browser --ip 0.0.0.0`로 띄우고 Mac 브라우저에서 화면에 나온 주소를 연다.

```bash
sudo apt-get update && sudo apt-get install -y git curl ca-certificates fontconfig fonts-nanum libgomp1
```

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh && source ~/.local/bin/env && uv sync --locked
```

**OrbStack으로 자동 시연 (Mac)**: [OrbStack](https://orbstack.dev/download)을 설치하고 앱을 한 번 실행해 두면, 이 폴더에서 아래 한 줄로 Ubuntu 24.04 LTS 머신 `codyssey`를 만들고(처음 한 번), 이 저장소를 머신 안 `~/codyssey/` 아래로 복사해 위의 설치와 시연을 차례로 한다. Mac 쪽 파일은 바꾸지 않고, 끝나면 머신 안 결과 폴더를 Finder로 연다(`~/OrbStack/codyssey/home/<사용자>/codyssey/codyssey_A1-1`). 이 저장소를 만든 Mac에서 설치를 뺀 시연 시간은 노트북 실행 약 1분이었다(데이터 받기는 이번에 약 12분 걸렸다. 서버가 요청을 잠시 막으면 기다렸다가 다시 받는다). `--full`은 나머지 실험까지 전체를 다시 만든다. `--serve`를 붙이면 시연 뒤 Jupyter Lab를 띄우고 Mac 브라우저로 `http://localhost:8888`을 연다(끝내려면 Ctrl+C).

```bash
bash scripts/orbstack_demo.sh
```

시연 단계 ([scripts/orbstack_demo.sh](scripts/orbstack_demo.sh)):

1. 데이터 받기
2. 분석 노트북을 처음부터 실행 (그림 → outputs/)

설치되는 패키지는 과제 허용 라이브러리 NumPy, Pandas, Matplotlib, Seaborn과, 보너스 3 전용 Plotly다. Jupyter와 nbconvert는 노트북 실행용 개발 도구다.

**2. 데이터 내려받기** (data/ 에 저장, 약 150MB)

```bash
uv run python scripts/download_data.py
```

- UCI Online Retail II zip을 받아 엑셀을 CSV로 바꾼다. 허용 라이브러리 밖의 `openpyxl`을 쓰지 않으려고, 엑셀 파일(XML을 zip으로 묶은 형식)을 표준 라이브러리 `zipfile`과 XML 파서로 직접 읽는다.
- Fashion Product Images (Small)는 원본 Kaggle이 로그인이 필요해서, 같은 데이터의 Hugging Face 미러에서 상품 2,000개(시드 42로 고른 20묶음)와 이미지를 받는다. 서버가 잠시 막으면(503) 기다렸다가 다시 시도하며, 이미 받은 이미지는 건너뛴다.

**3. 분석 노트북 실행**

```bash
cd notebooks && uv run jupyter nbconvert --to notebook --execute --inplace analysis_report.ipynb
```

또는 `uv run jupyter lab`으로 열어 위에서부터 실행한다. 그림은 `outputs/`에 저장된다. 이 저장소에 올린 노트북은 이 명령으로 실행한 결과이고, 실행 기록은 [outputs/run_log.txt](outputs/run_log.txt)에 있다(약 40초).

**4. 공부용 문서의 개념 그림 다시 만들기** (선택, 데이터 없이 실행된다)

```bash
uv run python docs/figures/make_figures.py
```
