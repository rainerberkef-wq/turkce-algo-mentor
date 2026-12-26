# Araya Sokma Sıralaması (Insertion Sort)

## Nedir?
Listeyi parça parça tarayıp her adımda sıradaki elemanı solundaki sıralı bölümde uygun yere kaydırarak yerleştiren temel bir sıralama algoritmasıdır.

## Nasıl Çalışır?
1. İkinci elemandan (`indeks 1`) başlanarak sıradaki eleman (`anahtar`) seçilir.
2. Solundaki sıralı kısımda `anahtar` değerinden büyük olan elemanlar birer sağa kaydırılır.
3. Uygun boşluk bulunduğunda `anahtar` o konuma yerleştirilir.
4. Listenin sonuna kadar her eleman için aynı işlem tekrarlanır.

## Özellikleri ve Sınırı
- **Avantajı:** Zaten büyük ölçüde sıralı olan listelerde çok hızlı çalışır ve uygulaması sadedir.
- **Sınırı:** Ters sıralı veya büyük listelerde kaydırma işlemleri arttığı için performansı düşer.
