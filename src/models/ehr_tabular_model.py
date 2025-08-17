import pandas as pd
from xgboost import XGBClassifier

def train_ehr_model(path):
    df = pd.read_csv(path)
    model = XGBClassifier()
    model.fit(df.drop('label', axis=1), df['label'])
    return model
