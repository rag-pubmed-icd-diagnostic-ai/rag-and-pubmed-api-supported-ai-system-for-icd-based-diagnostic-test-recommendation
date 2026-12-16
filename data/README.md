# Veri

| Klasör | İçerik | Git'e girer mi? |
|---|---|---|
| `raw/` | İndirilen ham veriler: UMLS dosyaları, DDXPlus, Symptom Ontology | **Hayır** |
| `processed/` | Üretilen küçük tablolar: standart semptom listesi, semptom–hastalık tablosu | Evet (UMLS lisansına aykırı içerik hariç) |
| `eval/` | Test vakaları ve doğru cevaplar | Evet |

**Kurallar**

- Bu projede **gerçek hasta verisi kullanılmaz** (ADR-008).
- UMLS içeriği lisans gereği repoya konmaz. UMLS'ten türetilen bir dosya paylaşılacaksa önce lisans koşullarını kontrol edin.
- Büyük dosyalar (`*.parquet`, embedding'ler) `.gitignore` içindedir; nasıl üretildikleri `scripts/` altında belgelenir.
