# Doğrusal Arama (Linear Search)

## Nedir?
Bir listedeki aranan elemanı baştan sona tek tek kontrol ederek bulmaya çalışan temel bir arama yöntemidir.

## Nasıl Çalışır?
1. Listenin ilk elemanından (`0. indeks`) başlanır.
2. Eleman aranan değere eşitse bulunduğu sıra numarası (indeks) döndürülür.
3. Eşit değilse bir sonraki elemana geçilir.
4. Liste bitene kadar bulunamazsa `-1` döndürülür.

## Avantajı ve Sınırı
- **Avantajı:** Listenin sıralı olmasını gerektirmez ve kodu basittir.
- **Sınırı:** Liste büyüdükçe en kötü durumda her elemana bakmak gerekir, bu da büyük listelerde yavaş kalabilir.
