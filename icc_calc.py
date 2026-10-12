import pandas as pd
import pingouin as pg

# ==========================================
# 1. LOAD DATA
# ==========================================

df = pd.read_excel("data.xlsx")

id_cols = ["scenario", "rater"]
metrics = [c for c in df.columns if c not in id_cols]

print("Data preview:")
print(df.head())

# ==========================================
# 2. CHECK DATA STRUCTURE
# ==========================================

print("\nNumber of raters per scenario:")
print(df.groupby("scenario")["rater"].nunique())

print("\nNumber of scenarios per rater:")
print(df.groupby("rater")["scenario"].nunique())

print("\nDuplicate scenario-rater pairs:")
print(df.duplicated(["scenario", "rater"]).sum())

print("\nMissing values per metric:")
print(df[metrics].isna().sum())

# ==========================================
# 3. CALCULATE ICC FOR EACH METRIC
# ==========================================

icc_results = []

for metric in metrics:
    print(f"\nProcessing ICC: {metric}")

    data = df[["scenario", "rater", metric]].rename(
        columns={metric: "score"}
    )

    try:
        icc_table = pg.intraclass_corr(
            data=data,
            targets="scenario",
            raters="rater",
            ratings="score"
        )

        # Absolute agreement, single rating
        selected = icc_table.loc[
            icc_table["Type"] == "ICC(A,1)"
        ]

        # Absolute agreement, average of all raters
        selected_avg = icc_table.loc[
            icc_table["Type"] == "ICC(A,k)"
        ]

        if selected.empty:
            print(f"ICC(A,1) unavailable for {metric}")
            print(icc_table)
            continue

        row = selected.iloc[0]

        avg_row = (
            selected_avg.iloc[0]
            if not selected_avg.empty
            else None
        )

        icc_results.append({
            "metric": metric,
            "ICC_single": row["ICC"],
            "CI95_single": row["CI95"],
            "p_value": row["pval"],
            "ICC_average": (
                avg_row["ICC"]
                if avg_row is not None else None
            ),
            "CI95_average": (
                avg_row["CI95"]
                if avg_row is not None else None
            )
        })

    except Exception as e:
        print(f"Could not calculate ICC for {metric}: {e}")

icc_results = pd.DataFrame(icc_results)

print("\n========== ICC RESULTS ==========")
print(icc_results.to_string(index=False))

# ==========================================
# 4. CALCULATE PER-RATER DEVIATION
# ==========================================

rater_results = []

for rater in df["rater"].unique():

    # Scores from this rater
    own = (
        df[df["rater"] == rater]
        .set_index("scenario")[metrics]
    )

    # Mean scores from the other three raters
    others = (
        df[df["rater"] != rater]
        .groupby("scenario")[metrics]
        .mean()
    )

    # Align scenarios before comparing
    own, others = own.align(
        others,
        join="inner",
        axis=0
    )

    # Absolute differences for every scenario and metric
    deviations = (own - others).abs()

    rater_results.append({
        "rater": rater,
        "mean_absolute_deviation": deviations.mean().mean()
    })

rater_summary = pd.DataFrame(rater_results)

rater_summary = rater_summary.sort_values(
    "mean_absolute_deviation"
)

print("\n========== RATER COMPARISON ==========")
print(rater_summary.to_string(index=False))

# ==========================================
# 5. SAVE RESULTS TO EXCEL
# ==========================================

with pd.ExcelWriter("icc_and_rater_results.xlsx") as writer:
    icc_results.to_excel(
        writer,
        sheet_name="ICC Results",
        index=False
    )

    rater_summary.to_excel(
        writer,
        sheet_name="Rater Comparison",
        index=False
    )

print("\nResults saved to icc_and_rater_results.xlsx")