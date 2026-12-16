# ADR-007: İç dil İngilizce, arayüz Türkçe

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

v1 Türkçe arayüzle çıkacak; v2'de İngilizce arayüz planlanıyor. Kaynaklar (PubMed, UMLS) İngilizce.

## Karar

Sistemin içi İngilizce çalışır: terimler, CUI, ICD kodları, kaynak alıntıları. Türkçe yalnızca girişte (anamnez) ve çıktıda (arayüz, Türkçe özet) kullanılır. Arayüz metinleri `locales/tr.json` ve `locales/en.json` içindedir; kodda sabit Türkçe metin bulunmaz.

## Sonuçlar

v2'de İngilizce sürüm için model eğitmek gerekmez; çeviri ve İngilizce test vakaları yeterlidir.
