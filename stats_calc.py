import pandas as pd
import pingouin as pg
import math
import numpy as np

#Display options
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', None)
#=====================================================================================================================

#READ ALL DATA

df = pd.read_excel("all_stat_data.xlsx", keep_default_na=False)

id_cols = ['Domain', 'Chatbot_id', 'Scenario_id', 'Metric', 'Metric_type', 'Rater_id', 'Rater_type', 'Const_score', 'Discr_score', 'Comments']

#=====================================================================================================================

#-----------------------------------SHOW DISCRETE METRIC VALUES------------------------------------------------------------------#


#--------------------------------------HEALTH chatbotA---------------------------------------------------------------------------#

#raterA all scenarios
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

#raterB all scenarios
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

#raterC all scenarios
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

#raterD all scenarios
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

#--------------------------------------HEALTH chatbotB---------------------------------------------------------------------------#

#raterA all scenarios
he_chB_rA_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rA_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rA_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rA_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rA_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rA_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterB all scenarios
he_chB_rB_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rB_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rB_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rB_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rB_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rB_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rB_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterC all scenarios
he_chB_rC_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rC_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rC_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rC_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rC_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rC_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#raterD all scenarios
he_chB_rD_sc1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rD_sc2 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rD_sc3 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rD_sc4 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rD_sc5 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
he_chB_rD_sc6 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'h_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(he_chB_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#--------------------------------------ECOMM chatbotA---------------------------------------------------------------------------#

#raterA all scenarios
ec_chA_rA_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rA_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rA_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rA_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rA_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rA_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterB all scenarios
ec_chA_rB_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rB_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rB_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rB_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rB_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rB_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rB_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rB_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rB_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterC all scenarios
ec_chA_rC_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rC_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rC_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rC_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rC_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rC_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterD all scenarios
ec_chA_rD_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rD_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rD_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rD_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rD_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chA_rD_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chA_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#--------------------------------------ECOMM chatbotB---------------------------------------------------------------------------#

#raterA all scenarios
ec_chB_rA_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterB all scenarios
ec_chB_rA_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rA_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterC all scenarios
ec_chB_rC_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rC_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rC_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rC_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rC_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rC_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterD all scenarios
ec_chB_rD_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rD_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rD_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rD_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rD_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ec_chB_rD_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ec_chB_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#--------------------------------------EDUC chatbotA---------------------------------------------------------------------------#

#raterA all scenarios
ed_chA_rA_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rA_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rA_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rA_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rA_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rA_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterB all scenarios
ed_chA_rB_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rB_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rB_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rB_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rB_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rB_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rB_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterC all scenarios
ed_chA_rC_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rC_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rC_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rC_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rC_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rC_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterD all scenarios
ed_chA_rD_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rD_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rD_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rD_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rD_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chA_rD_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotA') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chA_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#--------------------------------------EDUC chatbotB---------------------------------------------------------------------------#

#raterA all scenarios
ed_chB_rA_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rA_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rA_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rA_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rA_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rA_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterA') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rA_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterB all scenarios
ed_chB_rB_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rB_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rB_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rB_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rB_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rB_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterB') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rB_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterC all scenarios
ed_chB_rC_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rC_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rC_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rC_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rC_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rC_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterC') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rC_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#raterD all scenarios
ed_chB_rD_sc1 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc1') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rD_sc2 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc2') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc2[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rD_sc3 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc3') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc3[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rD_sc4 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc4') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc4[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rD_sc5 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc5') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc5[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")
ed_chB_rD_sc6 = df[(df['Domain']=='ECOMM') & (df['Chatbot_id'] == 'chatbotB') & (df['Scenario_id'] == 'ec_sc6') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_id']=='raterD') & (df['Rater_type']=='LLM') & (df['Discr_score']>=0)]
print(ed_chB_rD_sc6[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])
print("-------------------------------------------\n")

#=====================================================================================================================

#Users, one for each scenario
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

#=====================================================================================================================

#Expert all scenarios
he_chA_ex1 = df[(df['Domain']=='HEALTH') & (df['Chatbot_id'] == 'chatbotA') & (df['Metric']) & (df['Metric_type']=='all_types') & (df['Rater_type']=='expert') & (df['Discr_score']>=0)]
print(he_chA_ex1[['Domain', 'Chatbot_id', 'Metric', 'Rater_id', 'Scenario_id', 'Discr_score']])

#=====================================================================================================================


#---USERS AVERAGE across all metrics---#
avg_1 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc1'), 'Discr_score'].mean()*100)/100
avg_2 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc2'), 'Discr_score'].mean()*100)/100
avg_3 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc3'), 'Discr_score'].mean()*100)/100
avg_4 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc4'), 'Discr_score'].mean()*100)/100
avg_5 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc5'), 'Discr_score'].mean()*100)/100
avg_6 = math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='user') & (df['Scenario_id']=='h_sc6'), 'Discr_score'].mean()*100)/100

user_averages = pd.DataFrame({
    'Scenario': ['h_sc1', 'h_sc2', 'h_sc3', 'h_sc4', 'h_sc5', 'h_sc6'],
    'avg user score': [avg_1, avg_2, avg_3, avg_4, avg_5, avg_6]
})
print(user_averages)


#---COMPARE USER AVERAGE TO LLM RATER AVERAGE across all metrics

#Discretization
def score_bucket(x):
    if 0 <= x <= 0.25:
        return 0.00
    elif 0.125 < x <= 0.375:
        return 0.25
    elif 0.375 < x <= 0.625:
        return 0.50
    elif 0.625 < x <= 0.875:
        return 0.75
    elif 0.875 < x <= 1:
        return 1.00
    else:
        return None


avg_s1_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc1') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)
avg_s2_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc2') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)
avg_s3_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc3') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)
avg_s4_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc4') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)
avg_s5_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc5') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)
avg_s6_rA = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc6') & (df['Rater_id']=='raterA'), 'Const_score'].mean()*100)/100)

avg_s1_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc1') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)
avg_s2_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc2') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)
avg_s3_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc3') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)
avg_s4_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc4') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)
avg_s5_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc5') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)
avg_s6_rB = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc6') & (df['Rater_id']=='raterB'), 'Const_score'].mean()*100)/100)

avg_s1_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc1') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)
avg_s2_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc2') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)
avg_s3_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc3') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)
avg_s4_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc4') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)
avg_s5_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc5') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)
avg_s6_rC = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc6') & (df['Rater_id']=='raterC'), 'Const_score'].mean()*100)/100)

avg_s1_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc1') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)
avg_s2_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc2') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)
avg_s3_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc3') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)
avg_s4_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc4') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)
avg_s5_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc5') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)
avg_s6_rD = score_bucket(math.trunc(df.loc[(df['Domain']=='HEALTH') & (df['Chatbot_id']=='chatbotA') & (df['Rater_type']=='LLM') & (df['Scenario_id']=='h_sc6') & (df['Rater_id']=='raterD'), 'Const_score'].mean()*100)/100)


users_vs_llms = pd.DataFrame({
    'Scenario': ['h_sc1', 'h_sc2', 'h_sc3', 'h_sc4', 'h_sc5', 'h_sc6'],
    'user avg': [avg_1, avg_2, avg_3, avg_4, avg_5, avg_6],
    'raterA avg': [avg_s1_rA, avg_s2_rA, avg_s3_rA, avg_s4_rA, avg_s5_rA, avg_s6_rA],
    'raterB avg': [avg_s1_rB, avg_s2_rB, avg_s3_rB, avg_s4_rB, avg_s5_rB, avg_s6_rB],
    'raterC avg': [avg_s1_rC, avg_s2_rC, avg_s3_rC, avg_s4_rC, avg_s5_rC, avg_s6_rC],
    'raterD avg': [avg_s1_rD, avg_s2_rD, avg_s3_rD, avg_s4_rD, avg_s5_rD, avg_s6_rD]

})
print(users_vs_llms)


#PAIRED-t-test between user avg and rater's avg
users_t_raterA = pg.ttest(
    x=users_vs_llms['user avg'],
    y=users_vs_llms['raterA avg'],
    paired=True
)
print(users_t_raterA.T)


#=======================================================================================================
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
