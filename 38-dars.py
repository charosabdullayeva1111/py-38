#4.04.2025
#mavzu: misol yechish
# #topshiriq:
# class Hardrive:
#     fayllar = []
#     def __init__(self, hajmi):
#         self.hajmi = hajmi
#     def yozish(self, file):
#         if self.hajmi >= file.hajm:
#          self.fayllar.append(file)
#         else:
#             print(f"{self.file}xotirada joy yetarli emas! ")          
#     def ochirish(self, file):
#         for file in self.fayllar:
#             if self.file == self.file:
#              self.fayllar.remove(file)
#              self.file -= self.file
#              print(f"{self.file} fayl o'chirildi.")
#              return
#             print(f"{self.file}topilmadi")
#     def clear(self):
#         self.fayllar.clear()
#         self.file = 0
#         print("barchA ma'lumotlar o'chirildi")
#     def boshmi(self):
#         return self.hajmi == 0
#     def getBandyJoy(self):
#         return self.hajmi - self.file
# # class File:
#     def __init__(self, hajm):
#         self.hajm = hajm
# yoz = Hardrive(1000)
# file1 = File(200)
# yoz.getBandyJoy()
# yoz.yozish(file1)
# yoz.ochirish()
# print("bo'sh joy: ", yoz.getBandyJoy())
class File:
    def __init__(self, nomi, hajmi):
        self.nomi = nomi
        self.hajmi = hajmi
        
class xotira:
    fayllar = []
    bandjoy = 0
    
    def __init__(self, hajmi):
        self.hajmi = hajmi
    def yozish(self, fayl):
        self.fayllar.append(fayl)
        xotira.bandjoy = self.bandjoy + fayl.hajmi
    def remove(self, GB):
        self.bandjoy -= GB
    def tozalash(self):
        self.bandjoy = 0
    def getUsedSpapce(self):
        print(self.bandjoy)
    def getFreespace(self):
        print(self.hajmi - self.bandjoy)    
        
telXotira = xotira(512)
kompXotira = xotira(1024)
kino = File("Taqdirlash", 10)
telXotira.yozish(kino)
telXotira.getUsedSpapce()
kompXotira.getUsedSpapce()