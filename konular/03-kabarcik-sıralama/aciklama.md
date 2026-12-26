# Kabarcık Sıralaması (Bubble Sort)

## Nedir?
Bir listedeki komşu iki elemanı sırayla karşılaştırıp gerektiğinde yerlerini değiştirerek listeyi sıralayan temel bir sıralama algoritmasıdır.

## Nasıl Çalışır?
1. Listenin başından itibaren yan yana duran iki eleman (`liste[j]` ve `liste[j + 1]`) karşılaştırılır.
2. Soldaki eleman sağdakinden büyükse ikisinin yeri değiştirilir.
3. Her geçiş turunun sonunda en büyük eleman listenin en sağındaki yerine yerleşir.
4. Kalan sıralanmamış kısım için aynı işlem tekrarlanır ve liste tamamen sıralanana kadar sürer.

## Özellikleri ve Sınırı
- **Avantajı:** Mantığı sade ve anlaşılırdır; küçük listelerde veya öğrenme aşamasında kolayca takip edilir.
- **Sınırı:** Büyük veri setlerinde çok fazla karşılaştırma ve yer değiştirme yaptığı için yavaş kalır.
