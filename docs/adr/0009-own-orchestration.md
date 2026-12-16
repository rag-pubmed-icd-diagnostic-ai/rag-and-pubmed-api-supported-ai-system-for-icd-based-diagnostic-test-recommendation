# ADR-009: Orkestrasyonu kendimiz yazıyoruz

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

RAG için LangChain veya LlamaIndex gibi hazır çerçeveler var. Bitirme projesinde her adımı anlamamız ve savunabilmemiz gerekiyor.

## Karar

Boru hattı sade Python fonksiyonlarıyla yazılır. Hazır çerçeveler yalnızca tekil bir araç için gerekirse kullanılır.

## Değerlendirilen alternatifler

| Seçenek | Artı | Eksi |
|---|---|---|
| LangChain | Çok sayıda hazır bileşen | Soyutlama katmanları hata ayıklamayı zorlaştırır |
| LlamaIndex | RAG odaklı | Benzer soyutlama maliyeti |

## Sonuçlar

Biraz daha fazla kod yazılır; karşılığında her adım şeffaf, test edilebilir ve açıklanabilir olur.
