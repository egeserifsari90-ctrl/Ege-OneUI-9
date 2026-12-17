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
