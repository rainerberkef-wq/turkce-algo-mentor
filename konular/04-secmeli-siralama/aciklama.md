# Seçmeli Sıralama (Selection Sort)

## Nedir?
Her turda listenin sıralanmamış kısmındaki en küçük elemanı bulup sıralı kısmın sonuna (baştan başlayarak sıradaki konumuna) yerleştiren temel bir sıralama algoritmasıdır.

## Nasıl Çalışır?
1. Sıralanmamış kısmın ilk elemanı başlangıçta en küçük kabul edilir.
2. Kalan elemanlar taranarak en küçük değerin indeksi bulunur.
3. Bulunan en küçük eleman, mevcut turdaki başlangıç konumuyla yer değiştirir.
4. Sıralanmamış kısım bitene kadar bu adımlar tekrarlanır.

## Özellikleri ve Sınırı
- **Avantajı:** Her turda en fazla bir yer değiştirme yapar; mantığı kolay anlaşılır.
- **Sınırı:** En küçük elemanı bulmak için her turda kalan listeyi taradığından büyük veri setlerinde yavaş kalır.
