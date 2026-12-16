# ADR-008: Yalnızca sentetik ve yayımlanmış veri

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

Gerçek hasta verisi KVKK kapsamındadır; etik kurul onayı aylar sürer ve dış API'lere gönderilemez.

## Karar

Projede yalnızca sentetik ve yayımlanmış veri kullanılır: DDXPlus'tan üretilen Türkçe anamnezler, ders kitabı vakaları, RadCases. Gerçek veri v2'ye bırakılır.

## Sonuçlar

Hekim doğrulaması yerine etiketli veri setleri kullanılır; bu durum raporda sınırlılık olarak belirtilir.
