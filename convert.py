import pandas as pd
import json
with open('rates.json') as f:
    data = json.load(f)
df = pd.json_normalize(data)
df = df[df['cc'].isin(['USD', 'EUR'])]
df = df[['exchangedate', 'cc', 'rate']]
df.to_csv('rates_usd_eur.csv', index=False)
print("rates_usd_eur.csv створено!")
