# (Amaliyot)


# 1-masala
# for i in range(1,101):
#     if i % 2 == 0:
#         print(i)

# 2-masala
# harf = input("Bitta so'z kiriting: ")
# for i in range(len(harf)):
#     print(f"{harf[i]}")

# 3-masala
# son = int(input("Son kiriting: "))
# faktorial = 1
# for n in range(1, son + 1):
#     faktorial *= n

# print(faktorial)

# 4-masala
# sonlar = [23,67,12,89,45,90,11]
# eng_katta = sonlar[0]
# for n in sonlar:
#     if n > eng_katta:
#         eng_katta = n
# print(eng_katta)

# 5-masala
# for star in range (1,6):
#     print(star * "*")

# 6-masala
# yigindi = 0
# for b in range (1,51):
#     if b % 3 == 0:
#         yigindi += b
# print(yigindi)

# 7-masala
# sonlar = [1,2,3,4,5,6,7,8,9,10]
# sonlar.sort(reverse=True)
# for son in sonlar:
#     print(son)

# 8-masala
# fibonachi = [0, 1]
# for i in range(2, 10):
#     fibonachi.append(fibonachi[i - 1] + fibonachi[i - 2])
# print(fibonachi)

# 9-masala
# gap = input("Bitta gap yozing: ")
# vowels = "aeioo'uAEIOO'U"
# sanoq = 0
# for harf in gap:
#     if harf in vowels:
#         sanoq += 1
# print(f"Gapdagi unli harflar soni: {sanoq}")

# 10-masala
# birinchi = [1, 2, 3, 4, 5]
# ikkinchi = [4, 5, 6, 7, 8]
# kesishma = []
# for son in birinchi:
#     if son in ikkinchi and son not in kesishma:
#         kesishma.append(son)
# print(kesishma)

# 11-masala
# sozlar = []
# matn = input("So'z kiriting: ")
# while matn != "stop":
#     sozlar.append(matn)
#     matn = input("So'z kiriting: ")

# print(sozlar)

# 12-masala
# son = int(input("Son kiriting: "))
# sanoq = 0 
# while son > 1:
#     son = son / 2
#     sanoq += 1
# print("Jami bo'lishlar soni", sanoq)

# 13-masala
# import random
# yashirin_son = random.randint(1, 100)
# while True:
#     taxmin = int(input("Son kiriting: "))
    
#     if taxmin > yashirin_son:
#         print("Kichik")
#     elif taxmin < yashirin_son:
#         print("Katta")
#     else:
#         print("Topdingiz!")
#         break

# 14-masala
# summa = float(input("Boshlang'ich summani kiriting: "))
# foiz = float(input("Oylik foiz stavkasini kiriting: "))
# maqsad = float(input("Maqsadli miqdorni kiriting: "))
# oy = 0
# while summa < maqsad:
#     summa = summa + (summa * foiz / 100)
#     oy = oy + 1

# print(f"Maqsadga erishish uchun {oy} oy kerak bo'ladi")

#15-masala
# son = int(input("Son kiriting: "))
# teskari_son = 0
# while son > 0:
#     oxirgi_raqam = son % 10
#     teskari_son = (teskari_son * 10) + oxirgi_raqam
#     son = son // 10

# print("Teskari son:", teskari_son)

# #16-masala
# togri_parol = "password123"

# while True:
#     parol = input("Parolni kiriting: ")
    
#     if parol == togri_parol:
#         print("Xush kelibsiz!")
#         break
#     else:
#         print("Noto'g'ri parol, qayta urinib ko'ring")

# 17-masala
# son = int(input("Son kiriting: "))
# boluvchi = 2
# while son > 1:
#     if son % boluvchi == 0:
#         son = son // boluvchi 
#     else:
#         boluvchi = boluvchi + 1

# print("Eng katta tub bo'luvchi:", boluvchi)

#18-masala
# sanoq = 10
# while sanoq >= 0:
#     print(sanoq)
#     sanoq = sanoq - 1
# print("Uchirildi")

# 19-masala
# royxat = ["Olma", "Anor", "Shaftoli", "Malina", "Olxo'ri"]
# while royxat:
#     royxat.pop()
#     print(royxat)

# 20-masala
# while True:
#     print("1 — Qo'shish")
#     print("2 — O'chirish")
#     print("3 — Chiqish")
#     tanlov = input("Tanlovingizni kiriting: ")

#     if tanlov == "1":
#         print("Qo'shish tanlandi.")
#     elif tanlov == "2":
#         print("O'chirish tanlandi.")
#     elif tanlov == "3":
#         print("Chiqish")
#         break
#     else:
#         print("Noto'g'ri tanlov, qaytadan urinib ko'ring.")

