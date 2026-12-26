def dogrusal_arama(liste, hedef):
for indeks in range(len(liste)):
if liste[indeks] == hedef:
return indeks
  return -1

  sayilar = [14, 28, 3, 45, 19, 72]
  aranan = 45
  sonuc = dogrusal_arama(sayilar, aranan)

if sonuc != -1:
print(f"{aranan} sayısı listede {sonuc}. indekste bulundu.")
  else:
print(f"{aranan} sayısı listede bulunmadı.")
