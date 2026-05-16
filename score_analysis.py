import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams["font.family"] = ["Yu Gothic", "Meiryo", "MS Gothic"]

# CSV読み込み
df = pd.read_csv("課題3.csv")

# ── 1. 円グラフ：所属ごとの参加者数 ──────────────────────────
affiliation_counts = df["所属"].value_counts()

fig1, ax1 = plt.subplots(figsize=(7, 7))
ax1.pie(
    affiliation_counts,
    labels=affiliation_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    counterclock=False,
)
ax1.set_title("所属ごとの参加者数の割合", fontsize=14, pad=16)
fig1.tight_layout()
fig1.savefig("pie_chart.png", dpi=150)
plt.close(fig1)

# ── 2. 棒グラフ：所属ごとの平均・最高・最低スコア ────────────
score_stats = df.groupby("所属")["スコア"].agg(
    平均スコア="mean", 最高点="max", 最低点="min"
)

x = range(len(score_stats))
width = 0.25
labels = score_stats.index.tolist()

fig2, ax2 = plt.subplots(figsize=(9, 6))
bars1 = ax2.bar([i - width for i in x], score_stats["平均スコア"], width, label="平均スコア", color="steelblue")
bars2 = ax2.bar(list(x),               score_stats["最高点"],    width, label="最高点",    color="coral")
bars3 = ax2.bar([i + width for i in x], score_stats["最低点"],    width, label="最低点",    color="mediumseagreen")

for bars in (bars1, bars2, bars3):
    for bar in bars:
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{bar.get_height():.1f}",
            ha="center", va="bottom", fontsize=8,
        )

ax2.set_xticks(list(x))
ax2.set_xticklabels(labels)
ax2.set_xlabel("所属", fontsize=12)
ax2.set_ylabel("スコア", fontsize=12)
ax2.set_title("所属ごとのスコア（平均・最高・最低）", fontsize=14)
ax2.set_ylim(0, 110)
ax2.legend()
fig2.tight_layout()
fig2.savefig("bar_chart.png", dpi=150)
plt.close(fig2)

# ── 3. ヒストグラム：全参加者のスコア分布 ────────────────────
fig3, ax3 = plt.subplots(figsize=(8, 5))
ax3.hist(df["スコア"], bins=10, color="mediumpurple", edgecolor="white", linewidth=0.8)
ax3.set_xlabel("スコア", fontsize=12)
ax3.set_ylabel("人数", fontsize=12)
ax3.set_title("全参加者のスコア分布", fontsize=14)
ax3.set_xticks(range(60, 101, 5))
fig3.tight_layout()
fig3.savefig("histogram.png", dpi=150)
plt.close(fig3)

print("グラフを保存しました: pie_chart.png / bar_chart.png / histogram.png")
