def secmeli_siralamasi(liste):
    n = len(liste)

    for i in range(n):
        en_kucuk_indeks = i

        for j in range(i + 1, n):
            if liste[j] < liste[en_kucuk_indeks]:
                en_kucuk_indeks = j

        liste[i], liste[en_kucuk_indeks] = liste[en_kucuk_indeks], liste[i]

    return liste


sayilar = [64, 25, 12, 22, 11]
sirali_sayilar = secmeli_siralamasi(sayilar.copy())

print("Özgün liste:", sayilar)
print("Sıralı liste:", sirali_sayilar)
