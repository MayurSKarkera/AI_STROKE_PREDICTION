import pandas as pd
from catboost import CatBoostClassifier

def train_genetics_model(path):
    df = pd.read_csv(path)
    model = CatBoostClassifier(verbose=0)
    model.fit(df.drop('label', axis=1), df['label'])
    return model
