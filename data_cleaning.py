import pandas as pd

df=pd.read_csv('input.csv')
df=df.drop_duplicates()
df=df.fillna(method='ffill')
print(df.head())
df.to_csv('cleaned_output.csv',index=False)
