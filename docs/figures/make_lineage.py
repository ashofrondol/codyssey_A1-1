"""docs/06_rfm_cohort.md "고객 세분화 계보" 그림을 만든다.

데이터를 쓰지 않는 연표 그림이다. 연도와 이름은 docs/06_rfm_cohort.md의 관련 논문에서
원문이나 서지로 확인한 것만 넣었다. 이 과제의 방법은 굵은 글씨와 빨간 테두리로 표시한다.

실행:
    uv run python docs/figures/make_lineage.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent
_installed = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams.update({
    "font.family": next((f for f in ("Apple SD Gothic Neo", "AppleGothic", "NanumGothic", "Malgun Gothic") if f in _installed), "DejaVu Sans"),
    "axes.unicode_minus": False,
    "figure.dpi": 120,
})
BLUE, RED, GREEN, ORANGE, GRAY, PURPLE = "#378ADD", "#E24B4A", "#1D9E75", "#BA7517", "#888780", "#7F77DD"

# 갈래(위 → 아래): 이름, y 위치, 색
LANES = [
    ("① 규칙·점수", 3.0, ORANGE),
    ("② 군집", 2.0, GREEN),
    ("③ 확률 모형\n(BTYD)", 1.0, BLUE),
    ("④ 지도학습·\n딥러닝", 0.0, PURPLE),
]

# (키, 칸 번호, y 위치, 글, 갈래 색, 이 과제인가, 점선인가)
# 칸 번호는 갈래 안에서 왼쪽 → 오른쪽이 시간 순이 되도록 정했다. 연도는 상자 안에 적었다.
NODES = [
    ("rfm", 1, 3.0, "1994 ~ 1995\nRFM 5단계 점수\n(Hughes; Bult & Wansbeek)", ORANGE, False, False),
    ("task", 4, 3.0, "이 과제\nRFM 5분위 + 규칙 6개\n→ VIP·At Risk 등", RED, True, False),
    ("kmeans", 0, 2.0, "1967\nk-means\n(MacQueen)", GREEN, False, False),
    ("chen", 2, 2.0, "2012\nRFM + k-means\n(Chen 외, Online Retail)", GREEN, False, False),
    ("pnbd", 1, 1.0, "1987\nPareto/NBD\n(Schmittlein 외)", BLUE, False, False),
    ("bgnbd", 2, 1.0, "2005\nBG/NBD\n(Fader·Hardie·Lee)", BLUE, False, False),
    ("isoval", 3, 1.0, "2005\nR·F·M → 미래 가치(CLV)\n(Fader·Hardie·Lee)", BLUE, False, False),
    ("asos", 2, 0.0, "2017\n랜덤 포레스트 + 임베딩\n(Chamberlain 외, ASOS)", PURPLE, False, False),
    ("ziln", 3, 0.0, "2019\n심층 신경망 + ZILN 손실\n(Wang 외, Google)", PURPLE, False, False),
    ("churn", 4, 0.0, "이 과제 9-1절\n이탈 예측용 피처 표\n(모델은 다음 과제)", RED, True, True),
]

ARROWS = [  # (시작, 끝, 설명, 곡률)
    ("rfm", "task", "", 0),
    ("kmeans", "chen", "", 0),
    ("pnbd", "bgnbd", "계산을\n쉽게", 0),
    ("bgnbd", "isoval", "", 0),
    ("asos", "ziln", "", 0),
    ("rfm", "chen", "RFM을\n군집의 입력으로", 0),
    ("task", "churn", "같은 R·F·M을\n피처로", 0),
]

W, H, GAP, X0 = 2.6, 0.66, 0.6, 1.6


def col_x(c):
    return X0 + c * (W + GAP) + W / 2


def main():
    fig, ax = plt.subplots(figsize=(14, 7.4))
    right = col_x(4) + W / 2 + 0.2
    for name, y, c in LANES:
        ax.add_patch(FancyBboxPatch((0.05, y - 0.46), right - 0.05, 0.92, boxstyle="square,pad=0",
                                    facecolor=c, alpha=0.07, lw=0))
        ax.text(0.8, y, name, ha="center", va="center", fontsize=11.5, fontweight="bold", color=c)

    pos = {}
    for key, col, y, text, c, is_task, dashed in NODES:
        x = col_x(col)
        pos[key] = (x, y)
        ax.add_patch(FancyBboxPatch(
            (x - W / 2, y - H / 2), W, H, boxstyle="round,pad=0.02,rounding_size=0.08",
            facecolor="#FCEBEB" if is_task else "white", edgecolor=c,
            linewidth=3.0 if is_task else 1.5, linestyle="--" if dashed else "-", zorder=3))
        ax.text(x, y, text, ha="center", va="center", fontsize=9.6, zorder=4, linespacing=1.35,
                fontweight="bold" if is_task else "normal", color="#A32D2D" if is_task else "#2C2C2A")

    base = dict(arrowstyle="-|>", color="#5F5E5A", lw=1.3, mutation_scale=13, shrinkA=2, shrinkB=2)
    for a, b, label, rad in ARROWS:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        style = dict(base)
        if ya == yb:
            start, end = (xa + W / 2, ya), (xb - W / 2, yb)
        else:
            start, end = (xa + (W / 4 if xb > xa else 0), ya - H / 2), (xb - (W / 4 if xb > xa else 0), yb + H / 2)
            if a == "rfm":
                style["linestyle"] = (0, (3, 2))
        ax.annotate("", xy=end, xytext=start, arrowprops=style, zorder=2)
        if label:
            mx, my = (start[0] + end[0]) / 2, (start[1] + end[1]) / 2
            if ya == yb:
                ax.text(mx, my + 0.2, label, fontsize=8.6, color="#5F5E5A", ha="center", va="bottom")
            else:
                ax.text(mx + 0.12, my, label, fontsize=8.6, color="#5F5E5A", ha="left", va="center", zorder=5,
                        bbox=dict(facecolor="white", edgecolor="none", pad=0.8, alpha=0.9))

    # RFM → R·F·M으로 미래 가치(CLV): ② 군집 상자를 피해 상자 사이 빈칸으로 돌아간다.
    (xa, ya), (xb, yb) = pos["rfm"], pos["isoval"]
    xg = col_x(2) + W / 2 + GAP / 2
    path_x = [xa + W / 2 - 0.2, xa + W / 2 - 0.2, xg, xg, xb - W / 4]
    path_y = [ya - H / 2 - 0.02, 2.5, 2.5, 1.5, 1.5]
    ax.plot(path_x, path_y, color="#5F5E5A", lw=1.3, linestyle=(0, (3, 2)), zorder=2)
    ax.annotate("", xy=(xb - W / 4, yb + H / 2 + 0.02), xytext=(xb - W / 4, 1.5),
                arrowprops=dict(base, linestyle=(0, (3, 2)), shrinkA=0), zorder=2)
    ax.text(xg + 0.1, 2.0, "R·F·M만 넣어\n미래를 예측", fontsize=8.6, color="#5F5E5A", ha="left", va="center",
            zorder=5, bbox=dict(facecolor="white", edgecolor="none", pad=0.8, alpha=0.9))

    ax.set_xlim(0, right + 0.05)
    ax.set_ylim(-0.55, 3.55)
    ax.axis("off")
    ax.set_title("고객 세분화 계보: 규칙 점수 → 군집 → 확률 모형 → 지도학습·딥러닝\n"
                 "빨간 굵은 상자가 이 과제의 위치 (갈래 안에서 왼쪽 → 오른쪽이 시간 순, 연도는 상자 안)",
                 fontsize=12.5, pad=12)
    fig.savefig(OUT / "fig08_segmentation_lineage.png", bbox_inches="tight")
    plt.close(fig)
    print("saved fig08_segmentation_lineage")


if __name__ == "__main__":
    main()
