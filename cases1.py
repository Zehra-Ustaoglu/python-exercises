import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.float_format', lambda x: '%.2f' % x)
df = pd.read_csv(r'C:\projects\MusteriGetirisi\persona.csv')
df.head()
df.shape
df.info()

## number of unique SOURCE
print(df["SOURCE"].nunique())
df["SOURCE"].value_counts()

## hangi ülkeden kaçar tane satış olmuştur, ve total kazançları
df["COUNTRY"].value_counts()
df.groupby("COUNTRY")["PRICE"].sum()

## ülkelere göre price ortalamaları
df.groupby(by=['COUNTRY']).agg({'PRICE': ['mean']})

## soruce lara göre price ortalaması
df.groupby(by=['SOURCE']).agg({'PRICE': ['mean']})
## COUNTRY SOURCE kırılımında
df.groupby(by=["COUNTRY",'SOURCE']).agg({'PRICE': ['mean']})

## country, soruce, sex, age kırılımında ortalama kazançlar
df.groupby(["COUNTRY",'SOURCE', "SEX", 'AGE']).agg({'PRICE': ['mean']}).head()
agg_df = df.groupby(by=["COUNTRY",'SOURCE', "SEX", 'AGE']).agg({"PRICE": 'mean'}).sort_values("PRICE", ascending=False)
agg_df.head()

## indeksi düzelt
agg_df = agg_df.reset_index()

## age i kategorik değişken yap ve aralıkları ayarla
agg_df["AGE"].describe()
bins = [0, 18, 23, 30 ,40, agg_df["AGE"].max()]
labels = ['0-18', '19-23', '24-30', '31-40', '41_' + str(agg_df["AGE"].max())]
agg_df["AGE_CAT"] = pd.cut(agg_df["AGE"], bins, labels=labels)

## yeni level based müşterileri tanımla ve veri setine değişken olarak ekle
for row in agg_df.values:
    print(row)
#country, source, sex, age_cat değerlerini alt tireyle birleştir
agg_df["customers_level_based"] = [row[0].upper() + "_" + row[1].upper() + "_" + row[2].upper() + "_" + row[5].upper() for row in agg_df.values]
agg_df.head()
#gereksiz değişkenleri çıkar
agg_df = agg_df[["customers_level_based", "PRICE"]]

##tireleri boşlukla değiştir
for i in agg_df["customers_level_based"].values:
    print(i.split("_"))

## birçok aynı segmentte değer olacak, segmentler tekilleştirilmeli
agg_df = agg_df.groupby("customers_level_based").agg({"PRICE": "mean"})

## yeni müşterileri segmentlere göre ayır
agg_df["SEGMENT"] = pd.qcut(agg_df["PRICE"],4, labels=["D", "C", "B", "A"])
agg_df.head(30)
agg_df.groupby("SEGMENT").agg({"PRICE": "mean"})

agg_df["SEGMENT"].value_counts()

## yeni gelen müşterileri sınıflandır ve ne kadar gelir getirebileceğini tahmin et

#-> 33 yaşında android kullanan bir türk kadını hangi segmentte ve ortalama ne kadar gelir kazandırması beklenir
new_user = "TUR_ANDROID_FEMALE_31-40"
agg_df[agg_df["customers_level_based"] == new_user]

#-> 35 yaşında IOS kullanan fransız kadın
new_user1 = "FRA_IOS_FEMALE_31-40"
agg_df[agg_df["customers_level_based"] == new_user1]


