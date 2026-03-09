# vorislikni tushuntirib bering
# palavarmisimni tushuntirib bering
# inkamsulashin nima qoidasi
# aksis modofayllarni tushuntirib bering
# get setterni tushuntirib bering
# abstrak class ni tushuntirib bering
# abstrak metodni tushuntirib bering
#
#
# 1 classni tushuntirib bering
# 2- kanstruktorlarni tushuntiring
# 3- class metodlarini tushuntirib bering
# 4 - vorislikni tushuntirib bering
# 5- polimarfizmni tushuntirib bering
# 6- inkapsulation nima
# 7-aksis modifayillarni tushuntirib bering
# 8- gettr settirni tushuntirib bering
# 9- propertiyni tushuntirib bering
# 10 - abstrakt
# clasni
# tushuntirib
# bering
# 11- abstrakt metodni tushuntirib bering
#       javoblar
# 1 class bu obyekt yaratish shabloni  uning ichida atributlari va metodlari bo'ladi
# 2 constructor bu obyekt yaratilgan payt avtomatik ishga tushadigan metod pythonda __init__
# contetructor obyektga boshlang'ich qiymat beradi
# 3 class metodlar class emas , classinhg o'ziga tegishli metodlar @classmethod bilan yoziladi
# parametri doim (cls) bo'ladi  obyekt bilan emas class bilan ishlaydi
# 4 vorislik bir class boshqa class dan meros olishi
# class Hayvon:
#     def speak(self):
#         print("Hatto hayvon ham ovoz chiqaradi.")
#
# class It(Hayvon):
#     pass
#
# bobik = It()
# bobik.speak()  it class hayvonning metodlarini meros oladi
# 5 Polymorphism bir xil nomdagi metodning turli class larda turlicha ishlashi
# 6 encopsulotion  bu malumotlarni yashirish va unga faqat maxsus metodlar orqali kirish
# _name → protected (yarim yopiq)
# __name → private (yopiq)
# 7 ACCESS MODIFIERS  pythonda belgilar orqali belgilanadi
# | Modifier  | Belgisi  | Qayerda ko‘rinadi? |
# | --------- | -------- | ------------------ |
# | Public    | `name`   | Hammasida          |
# | Protected | `_name`  | Klass + vorislarda |
# | Private   | `__name` | Faqat klass ichida |
# 8 GETTER & SETTER  Private (yashirin) atributga to‘g‘ri kirish uchun maxsus metodlar
# class Student:
#     def __init__(self):
#         self.__bahosi = 0
#
#     def get_baho(self):
#         return self.__bahosi
#
#     def set_baho(self, value):
#         if value >= 0:
#             self.__bahosi = value
# 9 PROPERTY – PROPERTI  Getter/setter'ni zamonaviy va qulay usuli.
# class Student:
#     def __init__(self):
#         self.__baho = 0
#
#     @property
#     def baho(self):
#         return self.__baho
#
#     @baho.setter
#     def baho(self, value):
#         if value >= 0:
#             self.__baho = value
# s = Student()
# s.baho = 90     # setter
# print(s.baho)   # getter
# 10 ABSTRACT CLASS – ABSTRAKT KLASS
#
# Bu — tanasi to‘liq bo‘lmagan metodlarni o‘z ichiga oladigan klass.
# Bevosita obyekt yaratilmaydi.
# from abc import ABC, abstractmethod
#
# class Hayvon(ABC):
#
#     @abstractmethod
#     def speak(self):
#         pass
# 11 ABSTRACT METHOD – ABSTRAKT METOD
#
# Ichida kod yo‘q metod. Har bir voris uni o‘zi yozishi shart.
# class It(Hayvon):
#     def speak(self):
#         return "Vov!"
#
from copyreg import constructor





# ==============================================
# class mavzu
# def salom():
#     print(__name__)
#
# # salom()
# if __name__=="__main__":
#     salom()
# constructorlar
# class S:
# 3 xil  parametirli parametirsiz va defoult

    # def __init__(self): #  constructor   __init__  dantermetidlar
    #     self.name='islom'  # parametersiz holati
    # son=0
    # def __init__(self,name ,age ):
    #     self.name=name   # paramaterli holati
    #     self.age=age
    #     S.son+=1
    #
    #
    #
    # @classmethod
    # def get_s(cls):   # class metod  classning ichidagi o'zgaruvchilar bilan ishlaydi
    #     return f"son{cls.son}"
    # def info(self):
    #     print(f"name:{self.name} age:{self.age}")    # insiz funksiyalar
    #
    # @staticmethod
    # def add(a,b):
    #     return a+b
#  static metodlar  obyektning paramaetriga bog'liq bo'lmagan va class veribillarga bog'liq bo'lmagan
#  bular bitta maqsadga yo'naltirilgan funksiyalarni jamlab turishga kerak
    # def salom(self):   # defoult holati
    #     print('salom')


#  VORISLIK
# OOP malumotlarni bo'laklarga bo'lb ular ustida ishlash
# vorislik- bir class ni metodlari va hususiyatlarini boshqa bir class o'zini ishida ishlata olishi qobilyatiga aytiladi
 # OOPda vorislik (inheritance) 5 xil asosiy usulga bo‘linadi
# 1 Bitta ota klass → bitta farzand klass
# class Hayvon:
#     def speak(self):
#         print("Hayvon ovoz chiqaradi")
#
# class It(Hayvon):
#     pass

# it = It()
# it.speak()

# 2 Multilevel Inheritance (Ko‘p pog‘onali vorislik)
# A → B → C
# class Hayvon:
#     def tirik(self):
#         print("Hayvon tirik mavjudot")
#
# class SutEmizuvchi(Hayvon):
#     def sut(self):
#         print("Sut emizadi")
#
# class It(SutEmizuvchi):
#     def speak(self):
#         print("Vov-vov!")

# it = It()
# it.tirik()
# it.sut()
# it.speak()
# 3. Multiple Inheritance (Ko‘p ota vorislik)
#
# Bitta bola ikki yoki undan ko‘p klassdan meros
# class Uchish:
#     def fly(self):
#         print("Ucha oladi")
#
# class Suzish:
#     def swim(self):
#         print("Suvda suza oladi")
#
# class Oqqush(Uchish, Suzish):
#     pass

# qush = Oqqush()
# qush.fly()
# qush.swim()
# 4 Hierarchical Inheritance (Ierarxiyali vorislik)
#
# Bitta ota klass → ko‘p farzandlar
# class Hayvon:
#     def tirik(self):
#         print("Tirik mavjudot")
#
# class It(Hayvon):
#     def speak(self):
#         print("Vov-vov")
#
# class Mushuk(Hayvon):
#     def speak(self):
#         print("Miyov-miyov")

# it = It()
# mushuk = Mushuk()
#
# it.tirik()
# it.speak()
#
# mushuk.tirik()
# mushuk.speak()
# 5. Hybrid Inheritance (Aralash vorislik)
#
# Bir nechta vorislik turlari aralash bo‘ladi
#
# (A → B va A → C, so‘ng C → D)
# class Hayvon:
#     def tirik(self):
#         print("Hayvon tirik")
#
# class Qush(Hayvon):
#     def fly(self):
#         print("Qush ucha oladi")
#
# class Baliq(Hayvon):
#     def swim(self):
#         print("Baliq suzadi")
#
# class Pingvin(Qush, Baliq):  # hybrid
#     def info(self):
#         print("Pingvin maxsus hayvon")

# p = Pingvin()
# p.tirik()      # Hayvon
# p.fly()        # Qush
# p.swim()       # Baliq
# p.info()
#    POLYMORPHISM
# polymorphism  -   bir metodning turli class larda olingan obyetklar uchun turlicha ishlashiga aytiladi

# class A:
#     def salom(self):
#         print("salom")
#
# class B:
#     def salom(self):
#         print("salom2")
# s=A
# s1=B
# s.salom(A)
# s1.salom(A)

# ENCAPSULATION
# malumot va metodni bitta birlikda ifodalashga aytiladi
# Python’da inkapsulyatsiya 3 xil darajada bo‘ladi:
# 1 hammasi erkin ko'rinadi Public (ochiq)  self.name
# 2 Protected (yarim yopiq)
#
# Boshida bitta pastki chiziq _ bilan yoziladi.
# Foydalanish mumkin, lekin “tavsiya qilinmaydi”. self._age
# 3 Private (yopiq)
# Boshida ikki dona pastki chiziq __ bilan yoziladi.
# To‘g‘ridan-to‘g‘ri tashqi tomondan kira olmaysiz. self.__balans  classni ichida ko'rinadi
# class Bank:
#     def __init__(self, balans):
#         self.__balans = balans   # private
#
#     def get_balans(self):        # getter
#         return self.__balans
#
#     def depozit(self, summa):    # setter
#         if summa > 0:
#             self.__balans += summa
#         else:
#             print("Xato summa!")
#  9. @property — getter/setter ning elegant ko‘rinishi
# class User:
#     def __init__(self, age):
#         self.__age = age
#
#     @property
#     def age(self):
#         return self.__age
#
#     @age.setter
#     def age(self, value):
#         if 0 < value < 120:
#             self.__age = value
# u = User(20)
# u.age = 30        # setter
# print(u.age)      # getter

# ABSTRACTION
# Abstraction (abstraktsiya) obyektga yo'naltirilgan dasturlashning (OOP)
# asosiy tamoyillaridan biri
# bo‘lib, murakkab tizimni soddalashtirish uchun muhim bo‘lgan
# xususiyat va funksiyalarni ajratib olishni ta'minlaydi. Abstraktsiya orqali
# foydalanuvchiga faqat kerakli ma'lumotlar taqdim etiladi, qolgan murakkabliklar yashiriladi.
#
# Python'da abstractionni amalga oshirish uchun Abstract
# Base Class (ABC) va @abstractmethod dekoratoridan foydalaniladi.


# Python'da abstraction qanday ishlaydi?
# Abstraktsiya Abstract Base Classlar (ABC) yordamida amalga oshiriladi.
# ABC — bu boshqa klasslar uchun asosiy interfeysni belgilaydigan klass.
# Abstract klass o‘zining aniqlanmagan metodlarini (abstract metodlar)
# voris klasslar tomonidan amalga oshirilishini talab qiladi.
#
# Abstract klasslar to‘g‘ridan-to‘g‘ri obyekt sifatida ishlatilmaydi.


# Abstract klassning asosiy xususiyatlari:
# Abstract klassni yaratish uchun abc modulidan foydalaniladi.
# Abstract klass ichidagi abstract metodlar voris klasslar tomonidan
# majburiy amalga oshirilishi kerak.
# Abstract klassning abstract bo‘lmagan metodlari ham bo‘lishi mumkin.


from abc import ABC, abstractmethod


# Abstract Base Class
class Transport(ABC):
    @abstractmethod
    def harakatlanish(self):
        """Bu metod har bir transport vositasi uchun aniqlanishi kerak"""
        pass

    @abstractmethod
    def yoqilgi_turi(self):
        """Yoqilg‘i turini aniqlovchi abstract metod"""
        pass


# Voris klasslar
class Mashina(Transport):
    def harakatlanish(self):
        return "Yo'lda yuradi"

    def yoqilgi_turi(self):
        return "elakter"


class Samolyot(Transport):
    def harakatlanish(self):
        return "Samolyot havoda uchadi"

    def yoqilgi_turi(self):
        return "Reaktiv yonilg‘i"


# Voris klasslardan foydalanish
mashina = Mashina()
samolyot = Samolyot()
mashina.yoqilgi_turi()
print(mashina.harakatlanish())  # Mashina yo'lda yuradi
print(mashina.yoqilgi_turi())  # Benzin

print(samolyot.harakatlanish())  # Samolyot havoda uchadi
print(samolyot.yoqilgi_turi())  # Reaktiv yonilg‘i

# Abstract klassning asosiy xususiyatlari:

# Abstract klassni yaratish uchun abc modulidan foydalaniladi.

# Abstract klass ichidagi abstract metodlar voris
# klasslar tomonidan majburiy amalga oshirilishi kerak.

# Abstract klassning abstract bo‘lmagan metodlari ham bo‘lishi mumkin.

#### Abstract klass farqi

# Abstract klassda esa metodlar to‘liq aniqlanmagan bo‘ladi.
# Bunda metodning faqat nomi va qoidasi aniqlanadi, lekin qanday
# bajarilishi (mazmuni) aniqlanmaydi. Bu shuni anglatadiki, abstract
# klassdan obyekt yaratilmaydi, chunki uning ba'zi metodlari hali amalga oshirilmagan.
#
# Abstract klassning oddiy misoli:

from abc import ABC, abstractmethod


class Hayvon(ABC):  # Abstract klass
    @abstractmethod
    def ovoz_chiqar(self):
        pass


# ovoz_chiqar metodining qanday ishlashi aniq belgilanmagan (pass yozilgan).
# Agar ushbu klassdan obyekt yaratmoqchi bo‘lsangiz, xato chiqadi:

class It(Hayvon):  # Voris klass
    def ovoz_chiqar(self):
        return "Vov-vov!"


# it = It()
# print(it.ovoz_chiqar())  # Natija: Vov-vov!

# Oddiy klassni to‘liq aniqlash nimani anglatadi?
# Oddiy klassning metodlari:
#
# To‘liq ishlash kodiga ega.
# Klass obyekt sifatida to‘g‘ridan-to‘g‘ri ishlatilishi mumkin.

# Abstract klassda nima to‘liq emas?

# Abstract klassdagi metodlarda ishlash qoidasi faqat aniqlanadi,
# lekin ular qanday bajarilishi noma'lum bo‘ladi. Shu sababli,
# abstract klassdan obyekt yarata olmaysiz.
#
# Abstract metodni to‘liq aniqlash uchun voris klassda u qayta yozilishi kerak:

# Xulosa
# Oddiy klass: Metodlari to‘liq aniqlangan. Bunda har bir metod aniq funksional
# kodga ega bo‘ladi va klassdan obyekt yaratilishi mumkin.

# Abstract klass: Metodlari to‘liq aniqlanmagan. Bunday klassdan obyekt
# yaratib bo‘lmaydi. Voris klasslar abstract metodlarni to‘liq aniqlab, ularni ishlatishga yaroqli qiladi.