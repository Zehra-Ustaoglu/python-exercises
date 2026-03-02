import pandas as pd
pd.set_option('display.float_format', lambda x: '%.2f' % x)
df = pd.read_excel(r'C:\projects\GezinomiProject\miuul_gezinomi.xlsx')

## change SaleCheckInDayDiff to EB_Score as categorical var
bins = [-1, 7, 30, 90, df["SaleCheckInDayDiff"].max()]
labels = ["Last Minuters", "Potential Planners", "Planners", "Early Bookers"]
df["EB_Score"] = pd.cut(df["SaleCheckInDayDiff"], bins=bins, labels=labels)
print(df.head())
print(df.shape)
print(df.info())

## şehir, concept, [EB_Score, Sezon, CInday] kırılımında ücret ortlamalarına bakın
df.groupby(by= ["SaleCityName", "ConceptName", "EB_Score"]).agg({"Price":["mean", "count"]})
df.groupby(by= ["SaleCityName", "ConceptName", "Seasons"]).agg({"Price":["mean", "count"]})
df.groupby(by= ["SaleCityName", "ConceptName", "CInDay"]).agg({"Price":["mean", "count"]})

## city-concept-season kırılımının çıktısını price a göre sırala, agg_df olarak kaydet ve sort_cvalues ile azalan oalrka sırala
agg_df = df.groupby(["SaleCityName", "ConceptName", "Seasons"]).agg({"Price":"mean"}).sort_values("Price", ascending=False)
agg_df.head(20)
## -> çıktıda ilk sırada indekslerin olması gereken yerde şehir isimleri var, düzeştmek için:
agg_df.reset_index(inplace =True)
agg_df.head(20)

## yen sales_based değişkenini tanımla ve veri setine bu değişkeni ekle
agg_df["sales_level_based"] = agg_df[["SaleCityName", "ConceptName", "Seasons"]].agg(lambda x: '_'.join(x).upper(),axis =1)

## price a göre segmentlere ayır, segmentleri "SEGMENT" olarak isimlendir ve agg_df e ekle, segmentleri betimle
agg_df["SEGMENT"] = pd.qcut(agg_df["Price"], 4, labels=["D","C", "B", "A"])
agg_df.head(20)
agg_df.groupby("SEGMENT").agg({"Price":["mean", "max", "sum"]})

## son df i price a göre sırala, ANTALYA_HERSEY_DAHIL_HIGH hangi segmentte ve ne kadar ücret beklenmekte
agg_df.sort_values(by="Price")
new_user = "ANTALYA_HERŞEY DAHIL_HIGH"
agg_df[agg_df["sales_level_based"] == new_user]
