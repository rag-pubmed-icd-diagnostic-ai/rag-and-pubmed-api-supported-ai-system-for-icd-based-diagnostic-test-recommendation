# ADR-006: LLM – Gemini API ve Ollama

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

LLM; semptom çıkarımı, tanı sıralama, atıflı üretim ve Türkçe özet için gerekli. Bütçe sıfır, GPU yok. Sıfırdan model eğitmek veya ince ayar yapmak kapsam dışı: bilgi RAG ile PubMed'den geliyor.

## Karar

Geliştirmede Gemini API ücretsiz katmanı, karşılaştırma için Ollama ile yerel açık model kullanılır. Her ikisi de `LLMClient` arayüzünün arkasındadır.

## Sonuçlar

- Gemini ücretsiz katmanına gönderilen veriler sağlayıcı tarafından ürün geliştirmede kullanılabilir; bu yüzden **yalnızca sentetik veri** gönderilir.
- "Gemini mi, yerel model mi?" sorusu bir karşılaştırma deneyi olarak raporlanır.
