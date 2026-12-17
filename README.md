# Ege One UI 9.0

Samsung Galaxy cihazları için One UI 9.0 ülke, model ve CSC kayıtlarını tek yerde birleştiren topluluk bilgi arşivi.

## Otomatik veri bağlantısı

- [Ülke kayıtlarının birleşik JSON verisi](./sistem/ulke-verileri.json)
- [Cihaz/model kayıtlarının birleşik JSON verisi](./sistem/cihaz-verileri.json)
- [Birleştirme ve uyumluluk modülü](./sistem/uyumluluk.js)

Bu sistem **ülke dosyalarının kendilerini otomatik olarak taramaz**; JSON veri dosyaları ana kayıt kaynağıdır. Yeni bir ülke kaydı eklendiğinde ilgili JSON listesi de güncellenmelidir. Model uygunluğu sadece tam model kodu, CSC ve kaynak kanıtı birlikte olduğunda gösterilir.

## Ülke kayıtları

[Ülke dizinine git](./ulkeler/README.md)

## Doğrulama ilkesi

- Samsung'un resmî sayfaları birincil kaynaktır.
- Üçüncü taraf firmware izleme sayfaları yalnızca keşif/yardımcı kanıt olarak kullanılır.
- Bir ülkenin kaydı tüm modellerin güncellendiğini göstermez.
- Türkiye/TUR gibi doğrulanmamış ülke-model eşleşmeleri "bilinmiyor" olarak kalır.
- Bu depo firmware/ROM dosyası sunmaz ve kurulum talimatı içermez.


## Otomatik ülke eşitleme

GitHub Actions, `ulkeler/*.md` dosyalarındaki ülke kayıtlarını ve `ulkeler/README.md` içindeki bağlantı dizinini okuyarak `sistem/ulke-verileri.json` dosyasını üretir. Ülke Markdown dosyası eklendiğinde/değiştiğinde otomatik çalışır; ayrıca her gün zamanlanmış kontrol ve Actions sekmesinden elle çalıştırma vardır.

- Ülke kataloğu üretim betiği: [scripts/sync-country-data.py](./scripts/sync-country-data.py)
- Workflow: [.github/workflows/sync-country-data.yml](./.github/workflows/sync-country-data.yml)

Not: Yeni ülke Markdown dosyasını eklerken `ulkeler/README.md` dizinine de bağlantı ekleyin. Otomatik işlem ülke dosyalarının içeriğini tarar; model güncelleme durumunu kendiliğinden doğrulamaz. Bunun için Samsung'un resmî model + CSC sürüm kanıtı gerekir.
