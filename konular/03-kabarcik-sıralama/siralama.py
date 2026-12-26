def kabarcik_siralamasi(liste):
    n = len(liste)

    for i in range(n):
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]

    return liste


sayilar = [64, 34, 25, 12, 22, 11, 90]
sirali_sayilar = kabarcik_siralamasi(sayilar.copy())

print("Özgün liste:", sayilar)
print("Sıralı liste:", sirali_sayilar)
