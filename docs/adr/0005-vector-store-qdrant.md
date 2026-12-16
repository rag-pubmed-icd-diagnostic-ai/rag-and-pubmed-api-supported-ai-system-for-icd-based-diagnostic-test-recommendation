# ADR-005: Vektör veritabanı – ChromaDB'den Qdrant'a

- **Durum:** Kabul edildi
- **Tarih:** 2026-12-13

## Bağlam

Makale parçalarını metadata (pmid, yayın tipi, ICD kodu) ile saklamamız, bunlara göre filtrelememiz ve hibrit arama yapmamız gerekiyor.

## Karar

Faz 1'de kurulumu en kolay olan ChromaDB, Faz 2'den itibaren Qdrant kullanılır. Geçiş `VectorStore` adaptörü sayesinde modül koduna dokunmadan yapılır.

## Değerlendirilen alternatifler

| Seçenek | Artı | Eksi |
|---|---|---|
| FAISS | Çok hızlı | Veritabanı değil; metadata ve kalıcılık yok |
| PostgreSQL + pgvector | Tek veritabanı | Hibrit arama elle kurulur |
| Elasticsearch | BM25 + vektör | Ağır, kaynak tüketimi yüksek |

## Sonuçlar

Qdrant Docker ile tek servis olarak çalışır; metadata filtresi ve hibrit arama yerleşiktir.
