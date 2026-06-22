# a=input("karta raqaminigizni kiriting:")
# if a[0:5]=="99890":
#     print("Belline")
# elif a[0:5]=="99893":
#     print("Usell")
# elif a[0:5]=="99897":
#     print("Mobiuz")
# else:
#     print("Nomalum operator")

# mamlakat=input("mamlakat ismini kiriting:")
# print(mamlakat.strip(mamlakat.capitalize()))

# Oshxona={"mijoz":"Sarvar Usmonov","stol":5,"mehmonlar":9,"narx":85000,"promo_kod":78889}
# print(Oshxona)
# Oshxona["tolov_turi"]="karta"
# Oshxona["mehmonlar"]=7
# Oshxona.pop("promo_kod")
# print(Oshxona)
# jami=Oshxona["narx"]*Oshxona["mehmonlar"]
# print(jami)

# Uvesitet={}
# Uvesitet["ism"]=input("ismingizni kiriting:")
# Uvesitet["familiya"]=input("familiyangizni kiriting:")
# Uvesitet["ball"]=int(input("baligizni kiritng:"))
# for k,v in Uvesitet.items():
#     print(k,"--->",v)

# tayyor={"Ali","vali","Sardor","Kamol","Jasur"}
# kasal={"Vali","Kamol","Jasur"}
# a=tayyor | kasal
# print(a)
# b=tayyor.difference(kasal)
# print(b)
# v=tayyor.intersection(kasal)
# print(v)
# print(len(b))

# def vaqtlar(*args):
#     if args>=60:
#         print("uzoq mashq")
#     else:
#         print("qisqa mashq")
#     for a in args:
#         print(a)
# vaqtlar(34,89,67,54,46,75,33)

# class Aqilli:
#     def __init__(self,telvizor,holati):
#         self.telvizor=telvizor
#         self.holati=holati
#     def info(self):
#         print(f"telvizor {self.telvizor} | holati {self.holati}")
#     def on(self,holat):
#         self.holati=holat
#     def off(self,holat):
#         self.holati=holat
#     def rename(self,yangi_ism):
#         self.telvizor=yangi_ism
# tv = Aqilli("smart tv","yoniq")
# tv.info()
# a=input("holatini kiriting")
# tv.on(a)
# tv.info()
# tv.off(a)
# tv.info()



