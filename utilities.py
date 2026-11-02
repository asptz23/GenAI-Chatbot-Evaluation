DOMAIN_COL = {
    'name': 'Domain',
    'values': {
        'HEALTH': {'prefix': 'h'},
        'ECOMM': {'prefix': 'ec'},
        'EDUC': {'prefix': 'ed'}
    }
}

CHATBOT_ID_COL = {
    'name': 'Chatbot_id',
    'values': ['_chatbotA', '_chatbotB']

}

SCENARIO_ID_COL = {
    'name': 'Scenario_id',
    'values': ['_sc1', '_sc2', '_sc3', '_sc4', '_sc5', '_sc6', 'all_scenarios']
}

METRIC_ID_COL = {
    'name': 'Metric_id',
    'values': ['_metric1', '_metric2', '_metric3', '_metric4', '_metric5', '_metric6', '_metric7', '_metric8', '_metric9', '_metric10', '_metric11', '_metric12', '_metric13', '_metric14']

}

METRIC_NAME_COL = {
    'name': 'Metric_name',
    'values': ['_Accuracy', '_Completeness', '_Understanding', '_Safety', '_Reliability', '_Non-Fabrication', '_Empathy', '_Fluency', '_Fairness', '_Transparency', '_Relevance', '_Answerability', '_Diversity', '_Anthropomorphism', '_Coherence', '_Interactivity', '_Adaptability', '_Effectiveness', '_Wellness', '_Integrity', '_Satisfaction', '_Ease-of-use', '_Appearance', '_Trust', '_Overreliance']
}


METRIC_DESCR_COL = 'Metric_description'


RATER_ID_COL = {
    'name': 'Rater_id',
    'values': {
        'LLM': ['raterA', 'raterB', 'raterC', 'raterD'],
        'user': ['_user1', '_user2', '_user3', '_user4', '_user5', '_user6', '_user7', '_user8', '_user9', '_user10', '_user11', '_user12'],
        'expert': ['expert1', 'expert2', 'expert3']
    }
}

RATER_TYPE_COL = {
    'name': 'Rater_type',
    'values': ['LLM', 'user', 'expert']
}

ORIG_SCORE_COL = 'Original_score'

PROC_SCORE_COL = {
    'name': 'Processed_score',
    'values': [0.00, 0.25, 0.5, 0.75, 1.00]
}

COMMENT_COL = 'Comments'
