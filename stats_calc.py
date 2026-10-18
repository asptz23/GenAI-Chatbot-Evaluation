import pandas as pd
import pingouin as pg

#Display options
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', None)
#--------------------------------------------------------------------------------------------------------------

#Read all data

df = pd.read_excel("all_stat_data.xlsx", keep_default_na=False)

id_cols = ['Domain', 'Chatbot_id', 'Scenario_id', 'Metric', 'Metric_type', 'Rater_id', 'Rater_type', 'Const_score', 'Discr_score', 'Comments']

#----------------------------------------------------------------------------------------------------------------

#---SHOW DISCRETE METRIC VALUES---#

#HEALTH chatbotA

#raterA
he_chA_rA_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rA_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rA_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rA_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rA_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rA_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterB
he_chA_rB_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rB_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rB_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rB_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rB_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rB_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rB_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterC
he_chA_rC_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rC_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rC_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rC_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rC_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rC_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterD
he_chA_rD_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rD_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rD_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rD_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rD_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_rD_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chA_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#Users
he_chA_us1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_us2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_us23 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us23[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_us24 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us24[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_us20 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us20[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chA_us21 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='user') & (df['Discr_score']>=0)]
print(he_chA_us21[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#Expert
he_chA_ex1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='expert') & (df['Discr_score']>=0)]
print(he_chA_ex1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#---USERS AVERAGE---#
rater_group = df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user'), ['Metric', 'Rater_id', 'Scenario_id', 'Discr_score']]
print(rater_group)
print("-------------------------------------------\n")
avg_Accuracy = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Completeness = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Understanding = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Safety = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Reliability = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_NonFabrication = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Empathy = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Fluency = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Fairness = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()
avg_Transparency = df.loc[df['Metric']=='Accuracy', 'Discr_score'].mean()

averages = pd.DataFrame({
    'Metric': ['Accuracy', 'Completeness', 'Understanding', 'Safety', 'Reliability', 'NonFabrication', 'Empathy', 'Fluency', 'Fairness', 'Transparency'],
    'avg user score': [avg_Accuracy, avg_Completeness, avg_Understanding, avg_Safety, avg_Reliability, avg_NonFabrication, avg_Empathy, avg_Fluency, avg_Fairness, avg_Transparency]
})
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
