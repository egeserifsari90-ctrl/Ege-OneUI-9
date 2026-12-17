# Merkezi veri mimarisi ve eski dosyaların birleştirilmesi

**Durum: Aşamalı birleştirme — kaynak dosyalar korunur.**

Bu depoda ülke ve cihaz kayıtlarının asıl kaynağı `ulkeler/` altındaki Markdown ve yapılandırılmış JSON dosyalarıdır. `sistem/` altındaki JSON dosyaları bu kaynaklardan otomatik üretilen çıktılardır.

## Dosyaların yeni görevleri

| Eski klasör/dosya | Yeni görev |
|---|---|
| `cihaz-listeleri/README.md` | Bölgesel kanıt arşivi olarak korunur; tarih/model tabloları buradan incelenir. |
| `kaynaklar/README.md` | Resmî kaynak seçme ve doğrulama ilkeleri olarak korunur. |
| `guvenlik/README.md` | Güvenlik politikası olarak korunur; firmware/ROM dağıtımı yapılmaz. |
| `sablonlar/cihaz-kaydi.md` | Yeni model kayıtlarında kullanılacak şablon olarak korunur. |
| `ulkeler/<ülke>.md` | Ülke/bölge açıklamalarının okunabilir ana kayıtlarıdır. |
| `ulkeler/<ISO>/cihazlar.json` | Model + tam kod + CSC + durum + Samsung kanıtı içeren yapılandırılmış cihaz kaynaklarıdır. |
| `ulkeler/<ISO>/csc.json` | Ülke/CSC eşlemesinin yapılandırılmış kaynağıdır. |
| `ulkeler/<ISO>/kaynaklar.json` | Bölgesel kaynak kataloğudur. |
| `sistem/ulke-verileri.json` | Otomatik üretilen birleşik ülke kataloğudur. |
| `sistem/cihaz-verileri.json` | Otomatik üretilen birleşik model kayıtlarıdır. |

## Birleştirme kuralları

1. Eski dosyalar silinmez veya taşınmaz; önceki kayıtların izi korunur.
2. Bir cihaz kaydı yalnızca tam model kodu, CSC, One UI sürümü, izin verilen durum ve HTTPS Samsung resmî kaynak bağlantısı içeriyorsa ana cihaz kataloğuna alınır.
3. Kaynakta model bazlı kanıt bulunmuyorsa cihaz kaydı eklenmez; boş liste, desteklenmiyor anlamına gelmez.
4. Başka bir ülkenin CSC/model dağıtımı Türkiye için kanıt sayılmaz.
5. Üretilen `sistem/*.json` dosyaları elle düzenlenmez; GitHub Actions tarafından yeniden oluşturulur.

## Not

`cihaz-listeleri/README.md` içindeki bölgesel liste bir tarihli arşivdir. Otomatik cihaz kataloğuna kendiliğinden kopyalanmaz; çünkü oradaki her satırın kaynak ve model/CSC alanları yapılandırılmış veri olarak ayrı doğrulanmalıdır.
