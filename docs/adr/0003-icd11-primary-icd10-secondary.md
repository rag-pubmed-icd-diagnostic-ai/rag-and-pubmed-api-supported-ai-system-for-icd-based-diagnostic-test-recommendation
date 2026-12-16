# ADR-003: Ana kod ICD-11, yanında ICD-10

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

Sistem global kullanım hedefliyor. WHO ICD-10'un bakımını 2018'de bıraktı; ülkeler ICD-11'e kendi hızlarında geçiyor ve Türkiye'deki sistemler hâlâ ICD-10 kullanıyor.

## Karar

Sistemin içi ICD-11 kodu (ve UMLS CUI) ile çalışır. Çıktıda ICD-11 ana koddur; yanında WHO ICD-10/ICD-11 eşleme tablolarından ICD-10 karşılığı gösterilir. ICD-11 API Docker ile yerelde çalıştırılır.

## Değerlendirilen alternatifler

| Seçenek | Artı | Eksi |
|---|---|---|
| Yalnız ICD-10 | Türkiye'deki sistemlerle uyumlu | Bakımı bitmiş sürüm; global hedefle çelişir |

## Sonuçlar

ICD-11'in resmi Türkçe sürümünden tanı adları hazır alınır.
