import itertools
import pandas as pd
from scipy.stats import kruskal, wilcoxon

# ==========================================

pv2_sae = {
    "1min":  [6.51, 1.63, 1.79, 1.80, 7.61],
    "5min":  [2.56, 2.77, 4.51, 12.03, 7.02],
    "10min": [6.25, 24.66, 1.96, 1.94, 13.34],
    "15min": [3.92, 0.32, 0.50, 0.53, 4.31]
}

pv_sae = {
    "1min":  [6.03, 4.32, 5.10, 1.75, 4.55],
    "5min":  [1.92, 2.38, 2.07, 2.36, 8.90],
    "10min": [4.09, 1.97, 9.48, 2.55, 0.13],
    "15min": [2.93, 1.78, 4.78, 1.26, 1.10]
}

# ==========================================
# Summary statistics
# ==========================================

print("=" * 60)
print("Summary Statistics")
print("=" * 60)

summary = []

for resolution, values in pv_sae.items():
    summary.append({
        "Resolution": resolution,
        "Mean": round(pd.Series(values).mean(), 4),
        "SD": round(pd.Series(values).std(ddof=1), 4)
    })

summary_df = pd.DataFrame(summary)
print(summary_df)

# ==========================================
# Kruskal-Wallis Test
# ==========================================

print("\n" + "=" * 60)
print("Kruskal-Wallis Test")
print("=" * 60)

h_stat, p_value = kruskal(*pv_sae.values())

print(f"H statistic = {h_stat:.4f}")
print(f"p-value     = {p_value:.6f}")

if p_value < 0.05:
    print("Result: Significant difference detected.")
else:
    print("Result: No significant difference detected.")

# ==========================================
# Pairwise Wilcoxon Signed-Rank Test
# ==========================================

print("\n" + "=" * 60)
print("Pairwise Wilcoxon Signed-Rank Tests")
print("=" * 60)

alpha = 0.05
num_comparisons = 6
bonferroni_alpha = alpha / num_comparisons

print(f"Bonferroni corrected alpha = {bonferroni_alpha:.4f}")

results = []

pairs = list(itertools.combinations(pv_sae.keys(), 2))

for g1, g2 in pairs:

    stat, p = wilcoxon(
        pv_sae[g1],
        pv_sae[g2],
        zero_method="wilcox"
    )

    results.append({
        "Comparison": f"{g1} vs {g2}",
        "Statistic": stat,
        "p-value": p,
        "Significant": p < bonferroni_alpha
    })

results_df = pd.DataFrame(results)

print("\n")
print(results_df)

# ==========================================
# Export to CSV if needed
# ==========================================

results_df.to_csv(
    "wilcoxon_results.csv",
    index=False
)

print("\nSaved: wilcoxon_results.csv")