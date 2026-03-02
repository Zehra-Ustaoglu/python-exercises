import pandas as pd
pd.set_option('display.max_columns', None)
#pd.set_option('display.max_rows', None)
pd.set_option('display.float_format', lambda x: '%.2f' % x)
df = pd.read_excel(r'C:\projects\GezinomiProject\miuul_gezinomi.xlsx')
print(df.head())
print(df.shape)
print(df.info())

## number of unique cities and frequences
print(df["SaleCityName"].nunique())
print(df["SaleCityName"].value_counts())

## number of unique concepts
df["ConceptName"].nunique()
df["ConceptName"].value_counts()

## how much was the total revenue from sales broken down by city and concepts
df.groupby("SaleCityName").agg({"Price": "sum"})
df.groupby("ConceptName").agg({"Price": "sum"})
#together and mean
df.groupby(by=["SaleCityName", "ConceptName"]).agg({"Price": "mean"})

## average prices about concepts
df.groupby(by=['ConceptName']).agg({"Price": "mean"})
