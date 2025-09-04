# stringin tüm harflerini büyük harfe çevir, virgül ve nokta yerine space kullan

text = "The goal is to turn data into information, and information into insight."
text.upper().replace(", ", "").replace(".", "").split()


# listenin eleman sayısı, 0. ve 10. indeksteki elemanları çağır, ["D", "A", "T", "A"] listesi oluştur,
# 8. indeksteki elemanı sil, yeni eleman ekle, 8. indekse 'N' elemanını tekrar ekle

lst = ["D","A","T","A","S","C","I","E","N","C","E"]
number = len(lst)
first = lst[0]
last = lst[-1]
data_list = lst[0:4]
print(data_list)
del lst[8]
print(lst)
lst.append(100)
print(lst)
lst.insert(8, "N")


# key değerlerine eriş, valuelara eriş, daisy key e ait 12 değerini 13 olarak değiştir
# key değeri ahmet value değeri turkey,24 olan ynei değer ekle
# antonio yu dict ten sil

dict = {'Christian': ["America",18],
        'Daisy':["England",12],
        'Antonio':["Spain",22],
        'Dante':["Italy",25]}

dict.keys()
dict.values()
dict.update({"Daisy" : ["England",13]})
print(dict)
dict.update({"Ahmet" : ["Turkey", 24]})
dict.pop("Antonio")


# argüman olarak bir liste alan, listenin içerisindeki tek ve çift sayıları ayrı liste return eden fonksiyon

l = [2, 13, 18, 93, 22]
def even_odd(list):
    even_list = []
    odd_list = []
    for num in list:
        if num % 2 == 0:
            even_list.append(num)
        else:
            odd_list.append(num)
    return even_list, odd_list

even_list, odd_list = even_odd(l)
print(even_list)
print(odd_list)


# listedeki ilk 3 öğrenci mühendislik son 3 öğrenci tıp fakültesi başarı sıralamasına sahip.
# enumerate kullnarak öğrenci derecelerini fakülte özelinde yazdır

ogrenciler = ["Ali","Veli","Ayşe","Talat","Zeynep","Ece"]
for i, student in enumerate(ogrenciler):
    if i < 3:
        i += 1
        print("mühendislik fakültesi", i, ". öğrenci: ", student)
    else:
        i -= 2
        print("tıp fakültesi", i, ". öğrenci: ", student)


# 3 adet liste verilmiştir, sırası ile dersin kodu, kredisi ve kontenjan bilgisi
# zip kullnarak ders bilgilerini bastır

ders_kodu = ["CMP1005","PSY1001","HUK1005","SEN2204"]
kredi = [3,4,2,4]
kontenjan = [30,75,150,25]

for ders_kodu, kredi, kontenjan in zip(ders_kodu, kredi, kontenjan):
    print(f"Kredisi {kredi} olan {ders_kodu} kodlu dersin kontenjanı {kontenjan} kişidir.")


#1. küme 2. kümeyi kapsıyorsa ortak elemanlarını kapsamıyorsa 2. kümenin 1den farkını yazdıracak funct
kume1 = set(["data", "python"])
kume2 = set(["data", "function", "qcut", "lambda", "python", "miuul"])

def minus(set1, set2):
    if set1.issuperset(set2):
        print(set1.intersection(set2))
    else:
        print(set2.difference(set1))

minus(kume1, kume2)






