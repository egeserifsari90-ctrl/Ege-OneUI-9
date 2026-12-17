# Türkiye – Hindistan One UI 9 kaynak karşılaştırması

**Kontrol tarihi:** 17 Aralık 2026

## Kapsam ve yöntem

Bu rapor yalnızca depoda kayıtlı Samsung resmî kaynaklarının karşılaştırmasına dayanır. Ürün ailesi duyuruları ve beta programları, tam model kodu + CSC bazlı kararlı sürüm kanıtı olarak kabul edilmemiştir.

## Türkiye (TUR)

- Kayıtlı resmî kaynak: 7
- Doğrulanmış tam model + TUR CSC kararlı sürüm kaydı: 0

Resmî ürün sayfası, beta duyurusu ve genel destek kılavuzu; tek başlarına Türkiye'de belirli bir modelin kararlı One UI 9 aldığına kanıt oluşturmaz.

## Hindistan (INS)

- Kayıtlı resmî kaynak: 8
- Doğrulanmış tam model + INS CSC kararlı sürüm kaydı: 0

Samsung Hindistan'ın tamamlanmış güncelleme sayfası model ailelerini ve ayları listeler. Tam model kodu ve INS CSC'ye özgü sürüm kaydı sunmadığı için bunlar cihaz kaydına dönüştürülmemiştir.

## Karşılaştırma

| Ölçüt | Türkiye | Hindistan |
|---|---:|---:|
| CSC | TUR | INS |
| Kaynak sayısı | 7 | 8 |
| Tam model + CSC kararlı sürüm kaydı | 0 | 0 |

**Ortak sonuç:** İki ülkede de doğrulama açığı aynıdır: model ailesi bilgisi, tam model kodunu ve aktif CSC'yi doğrulamıyor.

**CSC kodları birbirinin yerine kullanılamaz.** Türkiye'ye ait bir kaydı Hindistan'a veya Hindistan'a ait bir kaydı Türkiye'ye kopyalamayın.

## Sonraki doğrulama adımları

1. Cihazın tam model kodunu ve aktif CSC'sini resmî cihaz bilgisi üzerinden doğrula.
2. Samsung'un ilgili ülke destek sayfasında veya tarihli resmî güncelleme duyurusunda aynı model ve CSC için kararlı sürüm kanıtı ara.
3. Ancak tüm kanıtlar eşleşirse `cihazlar.json` dosyasına kayıt ekle.

> Boş cihaz listesi, cihazın desteklenmediği anlamına gelmez; yalnızca bu depoda gerekli kanıtın henüz doğrulanmadığını gösterir.
