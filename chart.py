# chart.py
# Generates a professional-grade Seaborn boxplot for customer spending.
# Author email for repository README: 22f3000284@ds.study.iitm.ac.in
#
# How to run:
#   python chart.py
#
# Output:
#   chart.png (512x512 pixels)

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---- Styling (Seaborn best practices) ----
sns.set_style("whitegrid")
sns.set_context("talk")

# ---- Synthetic, realistic customer spending data ----
rng = np.random.default_rng(7)

segments = [
    ("Budget",   {"mean": 2.8, "sigma": 0.45, "n": 250}),
    ("Value",    {"mean": 3.2, "sigma": 0.40, "n": 240}),
    ("Premium",  {"mean": 3.6, "sigma": 0.38, "n": 230}),
    ("Luxury",   {"mean": 4.0, "sigma": 0.35, "n": 220}),
]

rows = []
import pandas as pd
for seg, cfg in segments:
    base = rng.lognormal(mean=cfg["mean"], sigma=cfg["sigma"], size=cfg["n"])
    outliers = rng.lognormal(mean=cfg["mean"] + 0.8, sigma=0.5, size=max(2, cfg["n"]//30))
    spend = np.concatenate([base, outliers])
    rows.append(pd.DataFrame({"Segment": seg, "MonthlySpend": spend}))

df = pd.concat(rows, ignore_index=True)
df["MonthlySpend"] = df["MonthlySpend"].clip(0, df["MonthlySpend"].quantile(0.995))

plt.figure(figsize=(8, 8))
ax = sns.boxplot(
    data=df,
    x="Segment",
    y="MonthlySpend",
    palette="Set2",
    width=0.6,
    fliersize=3,
    linewidth=1.5
)

ax.set_title("Monthly Customer Spending by Segment", pad=14)
ax.set_xlabel("Customer Segment")
ax.set_ylabel("Monthly Spend (USD)")

ymax = float(np.ceil(df["MonthlySpend"].max() / 20.0) * 20.0)
ax.set_ylim(0, ymax)

plt.savefig("chart.png", dpi=64, bbox_inches="tight")
plt.close()
