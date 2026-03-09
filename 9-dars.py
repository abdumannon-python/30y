# konstruktirlar yozish bo;lgan holat
# static metod
#  3 palimorfizimga tushuntirib kod yozing
# 4 class yozing poblic provirti bilan getter setter bilan yozib bering
# 5 class yozing ichida 4 ta abstrak metodlar bo'lsini abstrak metoddan voris olib barcha abstrak metodlar aniqlansin
class S:
    def __init__(self,name , phone,age):
        self.name = name
        self.phone=phone
        self.age = age

# 2   @classmethod
#     def son(cls,a,b):
#         return a+b
# a=S.son(3,5)
# # print(a)
#     @staticmethod
#     def son(a,b):
#         return a+b
# a=S.son(3,5)
# print(a)
# class P:
#     def salom(self):
#         return "salom"
# class A(P):
#     def salom(self):
#         print("salom1")
# s=A
#
# s.salom()
class X:
    def __init__(self,name ,phone,age):
        self._name=name
        self.__phone=phone
        self.age=age
    def salom1(self):
        self.__phone="salom1"

class Y(X):

    def salom(self):
        self._name="salom"
class Z:
    def __init__(self,ismi,tel,yosh):
        self._ismi=ismi
        self.__tel=tel
        self.yosh=yosh




