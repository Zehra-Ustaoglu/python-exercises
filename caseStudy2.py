#1# List Comprehension yapısı kullanarak car_crashes verisindeki numeric değişkenlerin isimlerini büyük
# harfe çeviriniz ve başına NUM ekleyiniz.

import seaborn as sns
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 500)
df = sns.load_dataset('car_crashes')
df.columns
df.info()

["NUM_" + col.upper() if df[col].dtype != "O" else col.upper() for col in df.columns]

#2# List Comprehension yapısı kullanarak car_crashes verisinde isminde "no" barındırmayan
# değişkenlerin isimlerinin sonuna "FLAG" yazınız.

[col.upper() + "_FLAG" if "no" not in col else col.upper() for col in df.columns]

#3# List Comprehension yapısı kullanarak aşağıda verilen değişken isimlerinden FARKLI olan değişkenlerin isimlerini seçiniz ve yeni bir dataframe oluşturunuz.
og_list = ["abbrev", "no_previous"]
new_cols = [col for col in df.columns if col not in og_list]
new_df = df[new_cols]
new_df.head()


##### pandas alıştırmaları #####

import numpy as np
import seaborn as sns
import pandas as pd
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', 1000)


#1# titanic tanımla
df = sns.load_dataset('titanic')
df.head()
df.shape                      #büyüklüğünü gözlemle

#2# titanicteki kadın ve erkek yolcuların sayısı
df["sex"].value_counts()

#3# her bir sütundaki unique deperlerin sayısı
df.nunique()

#4# pclass değişkeninin unique değerlerini bulunuz
df["pclass"].unique()            # çıktı 3,2,1 şeklinde olur yani 3 ayrı sınıf mevcut

#5# pclass ve parch değişkenlerinin unique değerlerinin sayısı
df[["pclass", "parch"]].nunique()

#6# embarked değişkeninin tipini kontrol et, tipini category olarka değiştir ve tekrar kontrol et
df["embarked"].dtype
df["embarked"] = df["embarked"].astype("category")
df.info()

#7# embarked değeri C olanların tüm bilgilerini listele
df[df["embarked"] == "C"].head(10)

#8# her bir değişkendeki boş değerlerin toplamı
df.isnull().sum()

#9# who değişkenini df den sil
df.drop("who", axis=1, inplace=True)
df.head()

#10# deck değişkenindeki boş değerleri deck değişkeninin en çok tekrar eden değeri(mode) ile doldur
type(df["deck"].mode())  # mode un type ı seri olduğu için index olarak 0 belirteceğiz
df["deck"].mode()[0]  # 0 ı seçmemizin nedeni mode seriesinde 0. indexte en çok tekrar eden değer oluyo
df["deck"] = df["deck"].fillna(df["deck"].mode()[0])    # fillna> boş olanları doldur, inplace = true > kalıcı olarak yer değiştir
df["deck"].isnull().sum()

#11# age değişkenindeki boş değerleri age değişkeninin medyanı ile doldur
df["age"] = df["age"].fillna(df["age"].mean())
df.isnull().sum()

#12# survived değişkeninin pclass ve sex değişkenleri kırılımında sum,count, mean değerleri
df.groupby(["pclass", "sex"]).agg({"survived":["sum","count", "mean"]})

#13# 30 yaşın altında olanlar 1, 30 a eşit ve üstünde olanlara 0 verecek fonksiyonu yaz, bunu kullnarak titanik veri setinde
# age_flag adında değişken oluştur
def age_30(age):
    if age<30:
        return 1
    else:
        return 0

df["age_flag"] = df["age"].apply(lambda x : age_30(x))

# tips yükle
df = sns.load_dataset("tips")
df.head()
df.shape

#14# time değişkeninin kategorilerine göre total_bill değerlerinin toplamını, min,max ve ort bulunuz
df.groupby("time").agg({"total_bill": ["sum", "min", "mean", "max"]})

#15# Lunch zamanına ve kadın müşterilere ait total_bill ve tip  değerlerinin day'e göre toplamını, min, max ve ortalamasını bul
df[(df["time"] == "Lunch") & (df["sex"] == "Female")].groupby("day").agg({"total_bill": ["sum","min","max","mean"],
                                                                          "tip": ["mean","max", "sum", "min"]})

df["total_bill_tip_sum"] = df["total_bill"] + df["tip"]  # her bir müsterinin ödediği tip ve bill

#16# bu değişkene göre df yi büyükten küçüğe sırala ve ilk 30 kişiyi yeni bir df ye ata
new_df = df.sort_values("total_bill_tip_sum", ascending=False)[:30]
new_df.shape()