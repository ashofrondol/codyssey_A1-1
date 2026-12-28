# 용어 사전과 참고 자료

모르는 말의 뜻, 쓴 자료의 출처, 원 논문 발췌가 어느 문서에 있는지와 원문 확인 여부를 알 수 있다.

[← 이전: 데이터 사전과 명세 체크리스트](07_dataset_spec.md) · [README](../README.md)

## 목차

- [용어 사전](#용어-사전)
- [참고 자료](#참고-자료)
  - [원 논문 발췌가 있는 곳](#원-논문-발췌가-있는-곳)
  - [원문을 확인하지 못한 자료](#원문을-확인하지-못한-자료)

## 용어 사전

| 용어 | 쉬운 설명 | 나오는 곳 |
|---|---|---|
| EDA (탐색적 데이터 분석) | 가설을 세우기 전에 데이터를 요약하고 그려 보며 특징을 찾는 일 | 할 일 1, 개념 설명 1 |
| 멀티 모달 데이터 | 숫자, 글, 범주, 날짜, 이미지처럼 형태가 다른 데이터가 섞인 것 | 프로젝트 개요 |
| 수치형 / 범주형 / 날짜형 | 계산할 수 있는 숫자 / 종류를 나타내는 이름표 / 시각 | 데이터 설명 |
| 결측치 | 비어 있는 값. pandas에서는 `NaN`, `<NA>` | 개념 설명 2 |
| MCAR / MAR / MNAR | 값이 빈 이유에 따른 결측의 세 종류: 완전 우연 / 관측된 다른 값과 관련 / 그 값 자체와 관련 | 개념 설명 2 |
| 대치 (imputation) | 결측치를 다른 값으로 채우는 것 | 할 일 4 |
| 그룹별 대치 | 같은 그룹(예: 같은 상품 코드)의 통계값으로 채우는 것. `groupby` + `transform` | 할 일 4 |
| 최빈값 (mode) | 가장 많이 나온 값 | 개념 설명 2 |
| 이상치 (outlier) | 다른 값들과 동떨어진 드문 값. 틀린 값이라는 뜻은 아니다 | 개념 설명 3 |
| 규칙 위반 | 데이터의 뜻으로 볼 때 그 기록이 될 수 없는 행 (중복, 비상품 코드, 취소, 단가 0). 통계적 이상치와 구분해 먼저 정리한다 | 개념 설명 1-1 |
| 완전 중복 | 모든 열의 값이 같은 행 | 개념 설명 1-1 |
| z-score | (값 − 평균) ÷ 표준편차. 평균에서 표준편차 몇 배만큼 떨어졌나. 꼬리가 긴 데이터에서는 기준 자체가 극단값에 오염된다 | 개념 설명 3 |
| 사분위수 (Q1, Q3) | 크기순으로 세운 데이터의 25%, 75% 지점 | 수학·통계 준비 3 |
| IQR (사분위 범위) | Q3 − Q1. 가운데 50%가 퍼진 폭 | 수학·통계 준비 3 |
| clip | 경계 밖 값을 경계값으로 당겨 붙이는 것. 행은 남는다 | 개념 설명 3 |
| 평균 / 중앙값 | 모두 더해 나눈 값 / 줄 세운 가운데 값 | 수학·통계 준비 1 |
| 분산 / 표준편차 | 평균에서 떨어진 정도의 제곱 평균 / 그 제곱근 | 수학·통계 준비 2 |
| 꼬리가 긴 분포 (right-skewed) | 큰 값 쪽으로 길게 늘어진 분포. 평균 > 중앙값 | 수학·통계 준비 1 |
| 로그 축 | 10배마다 같은 간격으로 그리는 축 | 수학·통계 준비 4 |
| 상관계수 | 두 변수가 함께 움직이는 정도. −1 \~ 1 | 수학·통계 준비 5 |
| Pearson / Spearman | 직선에 얼마나 가까운지 / 한 방향으로 함께 움직이는지(순위로 계산). Spearman은 순위로 바꾸는 단계가 스케일링이라 로그 같은 변환에도 값이 그대로다 | 수학·통계 준비 5, 개념 설명 5-1 |
| 공분산 | 평균과의 차이를 서로 곱해 평균 낸 값. +면 함께, −면 반대로 움직인다. 단위에 따라 크기가 바뀐다 | 수학·통계 준비 5 |
| 단조 관계 | 한쪽이 커질 때 다른 쪽이 한 방향으로만 커지는(또는 작아지는) 관계. 곡선이어도 된다 | 수학·통계 준비 5 |
| 교란 변수 (confounder) | 두 변수에 함께 영향을 줘서 상관을 만드는 숨은 요인. 예: 도매업체 → 빈도와 금액 | 수학·통계 준비 5 |
| 피처 (feature) | 분석이나 모델에 쓰는 숫자 열 | 개념 설명 4 |
| 피처 엔지니어링 | 원래 데이터에서 피처를 만들어 내는 일 | 할 일 3 |
| 픽셀 | 이미지를 이루는 작은 칸 하나. 밝기 숫자 하나(흑백) 또는 셋(RGB) | 수학·통계 준비 6 |
| 흑백 가중치 (BT.601) | 밝기 = 0.299R + 0.587G + 0.114B. 사람 눈이 초록을 가장 밝게, 파랑을 가장 어둡게 느끼는 것을 반영한 TV·영상 표준 비율 | 수학·통계 준비 6 |
| 벡터 연산 (vectorization) | 반복문 없이 배열 전체를 한 번에 계산하는 것 | 수학·통계 준비 7 |
| 축 (axis) | 배열의 방향. (2000, 80, 60)이면 0번 축은 이미지 순서 | 수학·통계 준비 7 |
| 엣지 (edge) | 밝기가 갑자기 바뀌는 곳. 물체의 윤곽 | 개념 설명 4 |
| RFM | 최근성(Recency), 빈도(Frequency), 금액(Monetary)으로 고객을 나누는 방법 | 개념 설명 7 |
| 분위수 / 5분위 | 데이터를 같은 개수로 나누는 지점 / 5등분 | 수학·통계 준비 8 |
| 세그먼트 | 비슷한 고객끼리 묶은 집단 | 할 일 7 |
| 순 구매 금액 | 구매 금액 − 취소 금액 | 개념 설명 7 |
| 파레토 법칙 | 결과의 대부분이 소수의 원인에서 나온다는 경험칙 (80/20) | 개념 설명 7 |
| 코호트 | 같은 시기에 같은 경험(여기서는 첫 구매)을 한 집단 | 개념 설명 8 |
| 재구매율 (retention rate) | 코호트 중 k개월 뒤에도 산 고객의 비율 | 개념 설명 8 |
| 왼쪽 잘림 (left censoring) | 데이터 시작 전의 이력을 볼 수 없어 생기는 왜곡 | 개념 설명 8 |
| 인터랙티브 차트 | 마우스를 올리거나 확대할 수 있는 차트 (Plotly) | 보너스 3 |
| 앤스컴 콰르텟 | 요약 통계는 같은데 모양이 전혀 다른 네 데이터. 그려 봐야 하는 이유 | 개념 설명 6 |
| 교차표 | 두 범주의 조합마다 개수를 센 표. 히트맵으로 그리기 좋다 | 개념 설명 6 |
| A/B 테스트 | 대상을 무작위로 둘로 나눠 한쪽에만 처치(쿠폰 등)를 하고 결과를 비교하는 실험 | 배경과 역사, 비즈니스 인사이트 |
| 스케일링 (정규화) | 단위가 다른 값을 같은 눈금으로 바꾸는 것. (값 − 중심) ÷ 폭 | 수학·통계 준비 9, 개념 설명 5-1 |
| 표준화 / Min-Max / 로버스트 | 평균·표준편차 기준 / 최솟값·최댓값 기준(0 \~ 1) / 중앙값·IQR 기준 | 수학·통계 준비 9 |
| 유클리드 거리 | 차이를 제곱해 더하고 제곱근. 피타고라스 정리를 여러 방향으로 늘린 것 | 수학·통계 준비 9 |
| 분산 축소 | 대치한 값이 모두 대표값이라 데이터가 실제보다 덜 퍼져 보이는 현상 | 개념 설명 2 |
| 연속 메모리 | 같은 타입의 숫자가 빈틈없이 한 줄로 놓인 배치. CPU가 한 번에 여러 개를 가져온다 | 수학·통계 준비 7 |
| SIMD | 명령 하나로 여러 숫자를 동시에 계산하는 CPU 기능 | 수학·통계 준비 7 |
| 병목 | 전체 속도를 정하는 가장 느린 단계 | 개념 설명 4 |
| 배치 처리 | 데이터를 일정한 묶음씩 나눠 처리하는 것 | 개념 설명 4 |
| 타깃 (target) | 모델이 맞히려는 값. 여기서는 이탈 여부 `churn` | 다음 단계: 머신러닝으로 확장 |
| 데이터 누수 | 예측 시점에는 알 수 없는 정보(미래 거래)가 피처에 섞이는 것 | 다음 단계: 머신러닝으로 확장 |
| 로그 변환 | 값 자체를 log(1 + 값)으로 바꾸는 것. "10배 차이"를 "1칸 차이"로 만들어 긴 꼬리를 줄인다. 눈금만 바꾸는 로그 축과 다르다 | 수학·통계 준비 4 |
| 히스토그램 | 값의 범위를 같은 폭의 구간으로 나눠 구간마다 개수를 막대로 세운 그림 | 수학·통계 준비 10 |
| 왜도 (skewness) | 분포가 한쪽으로 치우친 정도. z-score를 세제곱해 평균 낸 값. 대칭이면 0, 오른쪽 꼬리가 길면 + | 수학·통계 준비 10 |
| 정규분포 | 가운데가 볼록한 종 모양 분포의 이름. 표준화나 정규화를 해도 데이터가 정규분포가 되지는 않는다 | 수학·통계 준비 2, 9 |
| 명목형 / 순서형 | 순서가 없는 범주(나라, 카테고리) / 순서는 있는 범주(RFM 1 \~ 5점) | 수학·통계 준비 11 |
| 인코딩 (레이블 / 원-핫) | 범주를 숫자로 바꾸는 것. 번호 붙이기 / 범주마다 0·1 열 만들기 | 수학·통계 준비 11 |
| product moment (곱의 합) | 두 변수의 "평균과의 차이"를 곱해 더한 값. Pearson 상관계수의 분자라서 Pearson 상관을 product-moment correlation이라 부른다 | 수학·통계 준비 5 (Pearson 1896) |

## 참고 자료

- 과제 명세: Codyssey 과제 원문 (저장소에 올리지 않음)

**사용한 데이터**

- Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D (CC BY 4.0)
- Param Aggarwal, [Fashion Product Images (Small)](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small), Kaggle (MIT). 이 과제에서는 [Hugging Face 미러 `ashraq/fashion-product-images-small`](https://huggingface.co/datasets/ashraq/fashion-product-images-small)에서 표본을 받았다.
- 그 밖의 후보와 라이선스: [데이터셋 후보](07_dataset_spec.md#데이터셋-후보)

원 논문 발췌가 어느 문서에 있는지와 원문 확인 여부는 이 문서 끝의 [원 논문 발췌가 있는 곳](#원-논문-발췌가-있는-곳)에 모았다.

**배경과 역사 출처**

- John W. Tukey, *Exploratory Data Analysis* (Addison-Wesley, 1977). 박스플롯과 1.5 × IQR 경계. [Wolfram MathWorld: Box-and-Whisker Plot](https://mathworld.wolfram.com/Box-and-WhiskerPlot.html)
- John W. Tukey, *Exploratory Data Analysis*, Limited Preliminary Edition, Vol. I (Addison-Wesley, 저작권 표기 1970). 1.5 × IQR이 정해진 과정. [Internet Archive 스캔본](https://archive.org/details/tukey-eda-preliminary)
- Karl Pearson, "Mathematical Contributions to the Theory of Evolution. III. Regression, Heredity, and Panmixia", *Philosophical Transactions of the Royal Society of London, Series A* 187 (1896), 253–318. https://doi.org/10.1098/rsta.1896.0007 · [Internet Archive 스캔본](https://archive.org/details/philtrans00702488)
- Charles Spearman, "The Proof and Measurement of Association between Two Things", *The American Journal of Psychology* 15 (1904), 72–101. *International Journal of Epidemiology* 39(5) (2010), 1137–1150 재수록. [재수록본 PDF](https://gwern.net/doc/psychology/1904-spearman.pdf)
- Pareto 원리와 Juran: [Wikipedia: Pareto principle](https://en.wikipedia.org/wiki/Pareto_principle), [J. M. Juran, "The Non-Pareto Principle" (1974)](https://www.juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf)
- Norman B. Ryder, "The Cohort as a Concept in the Study of Social Change", *American Sociological Review* 30(6) (1965), 843–861. [재수록본 정보](https://ideas.repec.org/h/spr/sprchp/978-1-4613-8536-3_2.html)
- Donald B. Rubin, "Inference and Missing Data", *Biometrika* 63(3) (1976), 581–592. https://doi.org/10.2307/2335739 · 1975년 보고서판 초록: [ETS RB-75-14](https://www.ets.org/research/policy_research_reports/publications/report/1975/hrri.html). 결측 분류 해설: [Stef van Buuren, *Flexible Imputation of Missing Data*, 1.2절](https://stefvanbuuren.name/fimd/sec-MCAR.html)
- RFM의 역사: Arthur M. Hughes, *Strategic Database Marketing* (1994); Bult & Wansbeek, "Optimal Selection for Direct Mail", *Marketing Science* 14(4) (1995), 378–394. https://doi.org/10.1287/mksc.14.4.378. 기원에 대한 정리: [DMA: RFM modelling](https://dma.org.uk/article/use-rfm-modelling-to-generate-successful-customer-segments)
- 고객 세분화 계보: J. MacQueen, "Some Methods for Classification and Analysis of Multivariate Observations", *Proc. Fifth Berkeley Symposium on Mathematical Statistics and Probability* Vol. 1 (1967), 281–297. [강의 자료 보관 스캔본](https://www.cs.cmu.edu/~bhiksha/courses/mlsp.fall2010/class14/macqueen.pdf) · D. C. Schmittlein, D. G. Morrison, R. Colombo, "Counting Your Customers", *Management Science* 33(1) (1987), 1–24. https://doi.org/10.1287/mnsc.33.1.1 · P. S. Fader, B. G. S. Hardie, K. L. Lee, "'Counting Your Customers' the Easy Way", *Marketing Science* 24(2) (2005), 275–284. https://doi.org/10.1287/mksc.1040.0098 · [저자 공개 PDF](http://www.brucehardie.com/papers/018/fader_et_al_mksc_05.pdf) · P. S. Fader, B. G. S. Hardie, K. L. Lee, "RFM and CLV: Using Iso-Value Curves for Customer Base Analysis", *Journal of Marketing Research* 42(4) (2005), 415–430. https://doi.org/10.1509/jmkr.2005.42.4.415 · [작업 논문 PDF](http://www.brucehardie.com/papers/rfm_clv_2005-02-16.pdf) · D. Chen, S. L. Sain, K. Guo (2012), *Journal of Database Marketing & Customer Strategy Management* 19(3), 197–208. https://doi.org/10.1057/dbm.2012.17 · B. P. Chamberlain 외, "Customer Lifetime Value Prediction Using Embeddings", KDD 2017. [arXiv:1703.02596](https://arxiv.org/abs/1703.02596) · X. Wang, T. Liu, J. Miao, "A Deep Probabilistic Model for Customer Lifetime Value Prediction" (2019). [arXiv:1912.07753](https://arxiv.org/abs/1912.07753)
- NumPy 1.0 발표 (2006): [NumPy 1.0 release announcement](https://mail.python.org/pipermail/python-list/2006-October/369969.html), [History of NumPy](https://numpy.org/history/)
- pandas의 시작: [Wes McKinney, About](https://wesmckinney.com/about.html)
- 무작위 배정 실험: Ronald A. Fisher, *The Design of Experiments* (Oliver and Boyd, 1935)
- CRISP-DM: [Wikipedia: Cross-industry standard process for data mining](https://en.wikipedia.org/wiki/Cross-industry_standard_process_for_data_mining)

**시각화의 역사 출처**

- Michael Friendly & Daniel J. Denis, [Milestones in the history of thematic cartography, statistical graphics, and data visualization](http://www.datavis.ca/milestones/). Playfair, Herschel, Snow, Nightingale, Minard, Loua, Galton, Pearson의 연대
- F. J. Anscombe, "Graphs in Statistical Analysis", *The American Statistician* 27(1) (1973), 17–21. https://doi.org/10.1080/00031305.1973.10478966 · [Wikipedia: Anscombe's quartet](https://en.wikipedia.org/wiki/Anscombe%27s_quartet)
- William S. Cleveland & Robert McGill, "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods", *Journal of the American Statistical Association* 79(387) (1984), 531–554. https://doi.org/10.1080/01621459.1984.10478080
- Edward R. Tufte, *The Visual Display of Quantitative Information* (Graphics Press, 1983)
- Leland Wilkinson, *The Grammar of Graphics* (Springer, 1999)
- Matplotlib의 시작: [Matplotlib: History](https://matplotlib.org/stable/project/history.html)

### 원 논문 발췌가 있는 곳

원 논문 발췌는 그 방법을 처음 설명하는 자리에 두었다. 아래 표는 어느 논문이 어디에 있는지와 원문을 확인했는지를 모은 것이다.

| 자료 (발췌로 가기) | 이 과제에서 쓴 곳 | 원문 확인 |
|---|---|---|
| [Pearson (1896)](02_statistics.md#pearson-1896-상관계수를-곱의-합으로-정하다) | Pearson 상관계수 (수학·통계 준비 5) | 확인 (스캔본) |
| [Spearman (1904)](02_statistics.md#spearman-1904-값-대신-순위로-잰다) | Spearman 순위 상관 직접 구현 (수학·통계 준비 5) | 확인 (2010년 재수록본) |
| [Anscombe (1973)](05_visualization.md#anscombe-1973-계산과-그림을-함께-본다) | 그래프로 확인 (개념 설명 6), 이상치 정체 확인 (개념 설명 3), 로그 변환 (수학·통계 준비 4) | 확인 (스캔본) |
| [Tukey (1971 예비판, 1977)](02_statistics.md#tukey-1971-예비판-15배는-1배와-2배-사이에서-나왔다) | 박스플롯, 1.5 × IQR (수학·통계 준비 3) | 1971 예비판만 확인 |
| [MacQueen (1967)](06_rfm_cohort.md#7-1-고객-세분화-계보-이-과제의-방법은-어디쯤인가) | 계보 비교: k-means 군집 (이 과제에서는 쓰지 않음, 개념 설명 7-1) | 확인 (강의 자료로 올라온 스캔본) |
| [Fader·Hardie·Lee (2005), BG/NBD](06_rfm_cohort.md#7-1-고객-세분화-계보-이-과제의-방법은-어디쯤인가) | 계보 비교: 확률 모형, CDNOW 성적표 (개념 설명 7-1) | 확인 (저자 공개 출판본 PDF) |
| [Fader·Hardie·Lee (2005), RFM and CLV](06_rfm_cohort.md#7-1-고객-세분화-계보-이-과제의-방법은-어디쯤인가) | 계보 비교: R·F·M으로 미래 가치 예측 (개념 설명 7-1) | 확인 (저자 공개 작업 논문 2005년 2월판) |
| [Chamberlain 외 (2017)](06_rfm_cohort.md#7-2-규칙-점수의-한계를-푸는-후속-방법-확률-모형과-딥러닝) | 후속 방법: 지도학습 + 임베딩 (개념 설명 7-2) | 확인 (arXiv) |
| [Wang 외 (2019)](06_rfm_cohort.md#7-2-규칙-점수의-한계를-푸는-후속-방법-확률-모형과-딥러닝) | 후속 방법: 심층 신경망 + ZILN (개념 설명 7-2) | 확인 (arXiv) |
| [그 밖의 자료](#원문을-확인하지-못한-자료) | 결측 분류, 코호트, RFM, 그래프 읽기 순서, Pareto/NBD, Online Retail 소개 논문 | 원문 확인 못 함 |

### 원문을 확인하지 못한 자료

아래 자료는 무료 원문을 구하지 못해 **원문 확인 못 함**이다. 인용 없이 이 과제와의 관계만 각 문서의 해당 자리에 적었다.

| 자료 | 무엇에 관한 것인가 | 확인한 범위 | 설명한 곳 |
|---|---|---|---|
| Rubin (1976), "Inference and Missing Data" | 결측 분류 (MCAR, MAR, MNAR) | 원문 확인 못 함. 1975년 ETS 보고서 초록만 확인 | [개념 설명 2](04_preprocessing.md#2-결측치-왜-비었는지부터-생각한다) |
| Cleveland & McGill (1984), "Graphical Perception" | 그래프를 정확하게 읽는 순서 | 원문 확인 못 함 | [개념 설명 6](05_visualization.md#6-시각화-질문에-맞는-그래프-고르기) |
| Hughes (1994); Bult & Wansbeek (1995) | RFM 5단계 점수, 우편 발송 대상 고르기 | 원문 확인 못 함 | [개념 설명 7](06_rfm_cohort.md#7-rfm-누가-단골인가) |
| Chen, Sain, Guo (2012) | Online Retail 데이터 소개, RFM + k-means | 서지만 확인 (UCI 데이터 페이지), 본문 확인 못 함 | [개념 설명 7-1 ②](06_rfm_cohort.md#7-1-고객-세분화-계보-이-과제의-방법은-어디쯤인가) |
| Schmittlein, Morrison, Colombo (1987), "Counting Your Customers" | Pareto/NBD 원 논문 | 원문 확인 못 함. 내용은 Fader·Hardie·Lee (2005)의 요약을 따름 | [개념 설명 7-1 ③](06_rfm_cohort.md#7-1-고객-세분화-계보-이-과제의-방법은-어디쯤인가) |
| Ryder (1965), "The Cohort as a Concept in the Study of Social Change" | 코호트 | 원문 확인 못 함 | [개념 설명 8](06_rfm_cohort.md#8-코호트-시간이-지나도-다시-오는가) |
| Tukey (1977), *Exploratory Data Analysis* | 박스플롯, 1.5 × IQR (책) | 원문 확인 못 함. 1971 예비판만 확인 | [수학·통계 준비 3](02_statistics.md#tukey-1971-예비판-15배는-1배와-2배-사이에서-나왔다) |

---

[← 이전: 데이터 사전과 명세 체크리스트](07_dataset_spec.md) · [README](../README.md)
