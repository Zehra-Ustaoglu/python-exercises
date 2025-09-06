# amaç: çift sayıların karesi alınarak bir dict yapısına eklenmek istenmektedir

# !! keyler orijinal değerler valuelar ise değiştirilmişl değerler olacak

numbers = range(10)
new_dict = {}

for n in numbers:
    if n % 2 == 0:
        new_dict[n] = n
print(new_dict)

{n: n ** 2 for n in numbers if n % 2 == 0}



# bir veri setindeki değişken isimlerini değiştirmek (küçük harfler -> büyük)

import seaborn as sns
df = sns.load_dataset("car_crashes")

A = []
for col in df.columns:
    A.append(col.upper())
df.columns = A
print(df)
#comprehension ile
df = sns.load_dataset("car_crashes")
df.columns = [col.upper() for col in df.columns]


# isminde "INS" olan değişkenlerin başına FLAG diğerlerine NO_FLAG eklensin

[ "FLAG_" + col  if "INS" in col else "NO_FLAG_" + col for col in df.columns]



# amaç: key i string value su string ifadelerden oluşan liste olan dict oluşturmak
# sadece sayısal değişkenler için bu işlem yapılsın
import seaborn as sns
df = sns.load_dataset("car_crashes")

num_cols = [col for col in df.columns if df[col].dtype != "O"]  # veri seti içerisinde object olmayanları(kategorik olmayan) seçme işlemi
soz = {}
agg_list = ["mean", "min", "max", "sum"]

for col in num_cols:
    soz[col] = agg_list

# with comprehension
{col: agg_list for col in num_cols}






