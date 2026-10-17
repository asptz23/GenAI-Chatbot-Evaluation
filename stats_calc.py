import pandas as pd
import pingouin as pg

#--------------------------------------------------------------------------------------------------------------

#Read all data

df = pd.read_excel("all_data.xlsx")

id_cols = ["Domain", "Chatbot_id_", "Scenario_id", "Metric", "Metric_type", "Rater_id", "Rater_type", "Const_score", "Discr_score", "Comments"]

#----------------------------------------------------------------------------------------------------------------

#Select discrete metric values for HEALTH chatbotA with LLM raters: sc1
healthAsc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') &(df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='LLM') & df['Discr_score']]
print(healthAsc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

##Select discrete metric values for HEALTH chatbotA with LLM raters: sc2

#Select discrete metric values for HEALTH chatbotA with user raters: sc1

#Select discrete metric values for HEALTH chatbotA with user raters: sc2
#----------------------------------------------------------------------------------------------------------------

icc_results = []

for metric_name, group in df.groupby("metric"):
    data  = group[["Scenario_id", "Rater_id", "Discr_score"]].copy()

    icc_table = pg.intraclass_corr(
        data=data,
        targets="Scenario_id",
        raters="Rater_id",
        ratings="Discr_score"
    )

    average = icc_table.loc[
        icc_table["Type"] == "ICC(A,k)"
    ].iloc[0]

    icc_results.append({
        "metric": metric_name,
        "ICC_average": average["ICC"],
        "CI95_average": average["CI95"]
    })

icc_frame = pd.DataFrame(icc_results)
print(icc_frame)
icc_frame.to_excel("stat_results.xlsx", index=False)

#----------------------------------------------------------------------------------------------------

mad_results = []

for rater in df["Rater_id"].unique():
    own = df[df["rater"] == rater].copy()
    others = (
        df[df["rater"] != rater]
        .groupby(["scenario", "metric"])["score"]
        .mean()
        .rename("others_mean")
        .reset_index()
    )

    comparison = own.merge(
    others,
    on=["scenario", "metric"],
    how="inner",
    validate="one_to_one"
    )

    comparison["absolute_deviation"] = (
        comparison["score"] - comparison["others_mean"]
    ).abs()

    mad_results.append({
        "rater": rater,
        "mean_absolute_deviation":
            comparison["absolute_deviation"].mean()
    })

mad_results = pd.DataFrame(mad_results)
mad_results = mad_results.sort_values(
    "mean_absolute_deviation"
)

#-----------------------------------------------------------------------------

print("\nICC RESULTS")
print(icc_results.to_string(index=False))

print("\nRATER MAD RESULTS")
print(mad_results.to_string(index=False))

#-------------------------------------------------------------------------

with pd.ExcelWriter("analysis_results.xlsx") as writer:
    icc_results.to_excel(
        writer,
        sheet_name="ICC Results",
        index=False
    )

    mad_results.to_excel(
        writer,
        sheet_name="Rater MAD",
        index=False
    )

print("\nResults saved to analysis_results.xlsx")
