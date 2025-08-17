import pandas as pd
import matplotlib.pyplot as plt

ehr = pd.read_csv('data/ehr/ehr_data.csv')
print(ehr.describe())
ehr.hist(figsize=(12, 8))
plt.show()