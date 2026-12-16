# ADR-001: Modüler monolit ve sabit boru hattı

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13
- **Karar verenler:** Helin Mengüloğul, Gurbet Fidan

## Bağlam

İki kişilik ekip, yaklaşık 6 ay. Sistemin her adımı ölçülebilir ve jüriye açıklanabilir olmalı.

## Karar

Tek bir Python uygulaması; içi dört modüle (symptoms, diagnosis, retrieval/recommend, explain) ayrılmış. Adımların sırasını `pipeline.py` belirler, LLM yalnızca belirli adımlarda çağrılır.

## Değerlendirilen alternatifler

| Seçenek | Artı | Eksi |
|---|---|---|
| Mikroservisler | Bağımsız ölçeklenme | Ağ, dağıtım ve hata ayıklama yükü iki kişi için fazla |
| LLM ajanı (akışı LLM seçer) | Esnek | Her çalışmada farklı yol; ölçmesi ve açıklaması zor |

## Sonuçlar

Tek komutla çalışır, her modül ayrı test edilir. Modüller arası sözleşme `src/anamnez/schemas/` içindeki Pydantic modelleridir.
