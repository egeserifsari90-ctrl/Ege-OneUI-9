# Ege One UI 9 — 22 ülke/bölge genel doğrulama raporu

**Kontrol tarihi:** 17 Aralık 2026

## Kapsam

Depodaki ülke kataloğunda 22 ülke/bölge bulunuyor. Bir ülkenin veya CSC kodunun izleme listesinde yer alması, o ülkedeki cihazların One UI 9 aldığı anlamına gelmez.

Bir cihazı kesin olarak kaydetmek için üç unsur birlikte doğrulanmalıdır: **tam model kodu + cihazdaki aktif CSC + Samsung'un resmî kararlı sürüm kanıtı**.

## Ülke/bölge özeti

| Ülke/bölge | ISO | İzlenen CSC | Resmî kaynak sayısı | Durum |
|---|---|---|---:|---|
| ABD | US | CHA, CCT, TMB, TMK, USC, XAA, ATT, LRA, TFN, VZW, XAR, ACG, AIO | 2 | Model/CSC doğrulaması gerekli |
| Kanada | CA | BMC, BWA, ESK, FMC, GLW, RWC, TLS, VMC, VTR, XAC, CHR, KDO | 2 | Model/CSC doğrulaması gerekli |
| Güney Kore | KR | KTC, LUC, SKC, KOO | 2 | Model/CSC doğrulaması gerekli |
| Japonya | JP | DCM, KDI, SBM, SJP, RKT | 2 | Model/CSC doğrulaması gerekli |
| Hindistan | IN | INS | 8 | Model/CSC doğrulaması gerekli |
| Birleşik Krallık | GB | EUX (Europe-wide channel; not UK-exclusive) | 1 | Model/CSC doğrulaması gerekli |
| Vietnam | VN | XXV | 1 | Model/CSC doğrulaması gerekli |
| Kazakistan | KZ | SKZ | 1 | Model/CSC doğrulaması gerekli |
| Birleşik Arap Emirlikleri | AE | XSG | 1 | Model/CSC doğrulaması gerekli |
| Tayvan | TW | BRI, TGY (Hong Kong is separate) | 1 | Model/CSC doğrulaması gerekli |
| Suudi Arabistan | SA | KSA | 1 | Model/CSC doğrulaması gerekli |
| Libya | LY | LYS | 1 | Model/CSC doğrulaması gerekli |
| Tayland | TH | THL | 1 | Model/CSC doğrulaması gerekli |
| Gana | GH | ACR | 1 | Model/CSC doğrulaması gerekli |
| Rusya | RU | SER | 1 | Model/CSC doğrulaması gerekli |
| Meksika | MX | TCE | 1 | Model/CSC doğrulaması gerekli |
| Panama | PA | TPA | 1 | Model/CSC doğrulaması gerekli |
| Hong Kong | — | — | 0 | Model/CSC doğrulaması gerekli |
| Güney Afrika | ZA | XFA, XFV | 1 | Model/CSC doğrulaması gerekli |
| Endonezya | ID | XID | 1 | Model/CSC doğrulaması gerekli |
| Malezya | MY | XME | 1 | Model/CSC doğrulaması gerekli |
| Türkiye | — | — | 0 | Model/CSC doğrulaması gerekli |

## Önemli veri bulguları

- Ülke kataloğunda 22 kayıt bulunuyor.
- Hong Kong `ulkeler/HK/cihazlar.json` dosyasında 37 model kaydı mevcut.
- Hindistan ve Türkiye için tam model kodu + CSC düzeyinde doğrulanmış kayıt yok.
- Diğer ülke klasörleri başlangıçta boş kanıt şablonları olarak oluşturuldu; boş liste desteklenmiyor anlamına gelmez.
- Merkezi `sistem/cihaz-verileri.json` dosyası son ülke değişikliklerinden önce üretilmiş ve `device_count: 0` gösteriyor. Bu nedenle güncel kaynak dosyalarıyla senkronize edilmelidir.

## CSC uyarıları

- EUX Avrupa çapında kullanılan bir kanaldır; yalnızca Birleşik Krallık'a özgü değildir.
- TGY Tayvan ve Hong Kong izleme kayıtlarında görünebilir; ülke kapsamları birbirine karıştırılmamalıdır.
- CSC listesi güncelleme uygunluğunun kanıtı değildir.

## Sonraki teknik işler

1. `scripts/sync-country-data.py` çalıştırılarak merkezi JSON dosyaları güncellenmeli.
2. Ülke Markdown dosyalarında ISO/CSC alanları kontrol edilmeli; özellikle Hong Kong ve Türkiye kayıtlarının oluşturucu tarafından doğru tanındığı doğrulanmalı.
3. Her ülke için model kodu ve CSC aynı resmî kanıt zincirinde bulunmadan cihaz kaydı eklenmemeli.
4. Beta duyuruları, ürün tanıtım sayfaları ve genel destek kılavuzları kararlı sürüm kanıtından ayrı tutulmalı.

> Bu rapor bir uyumluluk veya güncelleme garantisi değildir. Yalnızca depodaki veri kapsamını ve doğrulama açıklarını özetler.
