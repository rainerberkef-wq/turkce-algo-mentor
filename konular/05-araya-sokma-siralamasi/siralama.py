def araya_sokma_siralamasi(liste):
    for i in range(1, len(liste)):
        anahtar = liste[i]
        j = i - 1

        while j >= 0 and liste[j] > anahtar:
            liste[j + 1] = liste[j]
            j -= 1

        liste[j + 1] = anahtar

    return liste


sayilar = [12, 11, 13, 5, 6]
sirali_sayilar = araya_sokma_siralamasi(sayilar.copy())

print("Özgün liste:", sayilar)
print("Sıralı liste:", sirali_sayilar)
