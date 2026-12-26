def ikili_arama(sirali_liste, hedef):
    sol = 0
    sag = len(sirali_liste) - 1

    while sol <= sag:
        orta = (sol + sag) // 2
        ortadaki_deger = sirali_liste[orta]

        if ortadaki_deger == hedef:
            return orta
        elif ortadaki_deger < hedef:
            sol = orta + 1
        else:
            sag = orta - 1

    return -1


sayilar = [3, 14, 19, 28, 45, 72]
aranan = 45

sonuc = ikili_arama(sayilar, aranan)

if sonuc != -1:
    print(f"{aranan} sayısı sıralı listede {sonuc}. indekste bulundu.")
else:
    print(f"{aranan} sayısı sıralı listede bulunamadı.")
