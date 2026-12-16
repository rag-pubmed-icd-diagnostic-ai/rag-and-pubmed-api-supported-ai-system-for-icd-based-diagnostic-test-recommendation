# ADR-004: Kanıt aramada MedCPT

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

Kanıtlar PubMed makalelerinden gelir. Arama modelinin biyomedikal metinde güçlü olması gerekir.

## Karar

Yoğun (dense) arama için MedCPT Query/Article Encoder, yeniden sıralama için MedCPT Cross-Encoder kullanılır. Tam terim eşleşmesi için BM25 ile birlikte hibrit arama yapılır.

## Değerlendirilen alternatifler

| Seçenek | Artı | Eksi |
|---|---|---|
| Genel çok dilli embedding (multilingual-e5, BGE-M3) | Türkçe sorguyu doğrudan arar | Biyomedikal aramaya özel eğitilmemiş |
| Yalnız BM25 | Basit | Anlam benzerliğini yakalamaz |

## Sonuçlar

MedCPT, PubMed arama kayıtlarıyla eğitildiği için doğrudan işimize uygun. Genel modeller karşılaştırma deneyinde kullanılabilir.
