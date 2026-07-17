# a = [2,6,7,3,14,16]
# for i in range(len(a)):
#     if a[i] % 2 == 0:
#         print("juftlar", a[i])
#-----------------------------------------------
# a = [1, 12, 9, 4, 8, 13, 20]
# natija = max(a) - min(a)
# print("Natija:", natija)
#_--------------------------------------
# soz = ("python dasturlash")
# sanoq = 0
# unlilar = "aeiouAEIOU"
# for i in soz.lower():
#     if i in unlilar:
#         sanoq += 1
#         print("unlilar", sanoq)
#----------------------------------------------------
# a = int(input("Son kiriting: "))

# for i in range(1, a + 1):
#     if i % 3 == 0 and i % 5 == 0:  
#         print("FizzBuzz")

#     elif i % 3 == 0:               
#         print("Fizz")

#     elif i % 5 == 0:              
#         print("Buzz")

#     else:                         
#         print(i)
#---------------------------------------------
# soz = input("So'z kiriting: ").lower()  

# if soz == soz[::-1]:
#     print("Palindrom")
# else:
#     print("Palindrom emas")
#-------------------------------------------------
# a = [2, 12, 32, 34, 21, 11, 14, 16, 42]
# yigindi = 0

# for i in a:  
#     if i % 2 == 0:
#         yigindi += i 

# print("Juft sonlar yig'indisi:", yigindi)
#---------------------------------------------------------------------------
# a = [15, 3, 42, 8, 2, 19, 10]

# natija = max(a) + min(a)

# print("Natija:", natija)
#----------------------------------
# def hisobla(ombor, xaridlar):
#     jami_summa = 0
    
#     for mahsulot, miqdor in xaridlar.items():
#         # Mahsulot omborda bor-yo'qligini tekshiramiz
#         if mahsulot in ombor:
#             # Agar bo'lsa, narxini miqdoriga ko'paytirib jami summaga qo'shamiz
#             jami_summa += ombor[mahsulot] * miqdor
            
#     return jami_summa


# ombor = {
#     "olma": 12000,
#     "banan": 25000,
#     "gilos": 40000,
#     "anor": 30000,
#     "uzum": 18000
# }

# mijoz_xaridi = {"olma": 2, "uzum": 1.5, "apelsin": 3}

# natija = hisobla(ombor, mijoz_xaridi)
# print(f"Jami to'lov: {natija} so'm")
#--------------------------------------------------------------------------
# baholar = [45, 76, 87, 79, 65, 45, 76, 94]
# otganlar = []

# for i in baholar:
#     if i >= 60:
#         otganlar.append(i)

# print("O'tganlar ro'yxati:", otganlar)
