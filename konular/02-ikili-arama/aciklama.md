# İkili Arama (Binary Search)

## Nedir?
Sıralı bir listede aranan elemanı ortadaki değerle karşılaştırarak arama alanını her adımda yarıya indiren hızlı bir arama yöntemidir.

## Nasıl Çalışır?
1. Listenin başlangıç (`sol`) ve bitiş (`sag`) indeksleri belirlenir.
2. Ortadaki indeks (`orta`) hesaplanır ve ortadaki elemana bakılır.
3. Eleman aranan değere eşitse `orta` indeksi döndürülür.
4. Ortadaki değer hedeften küçükse sol yarı elenir (`sol = orta + 1`), büyükse sağ yarı elenir (`sag = orta - 1`).
5. Aralık kapanana kadar bulunamazsa `-1` döndürülür.

## Koşulu ve Sınırı
- **Koşulu:** Listenin sıralı olması gerekir.
- **Avantajı:** Büyük sıralı listelerde doğrusal aramaya göre çok daha az adımda sonuca ulaşır.
