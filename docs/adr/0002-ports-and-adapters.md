# ADR-002: Port ve adaptör yapısı

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

LLM sağlayıcısını (Gemini / Ollama) ve vektör veritabanını (ChromaDB / Qdrant) karşılaştırma deneylerinde değiştirmemiz gerekecek. Testlerde dış servislere bağlanmak istemiyoruz.

## Karar

Dış servisler `src/anamnez/adapters/` altındaki arayüzlerin arkasında durur: `LLMClient`, `UMLSClient`, `ICDClient`, `PubMedClient`, `VectorStore`, `Repository`. Modüller yalnızca bu arayüzleri kullanır; somut sağlayıcı `.env` ayarıyla seçilir.

## Sonuçlar

Sağlayıcı değiştirmek tek ayardır. Testlerde adaptörlerin sahte (mock) sürümleri kullanılır.
