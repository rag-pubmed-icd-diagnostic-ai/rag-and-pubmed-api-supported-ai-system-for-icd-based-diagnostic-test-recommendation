# Anamnesis → ICD → Diagnostic Tests (RAG + PubMed)

**RAG and PubMed API-Supported Artificial Intelligence System for ICD-Based Diagnostic Test Recommendation from Patient Anamnesis**

Hastanın kendi cümleleriyle anlattığı şikâyetten (anamnez) **semptomları** bulan, **ICD kodlu olası tanıları** sıralayan ve her tanı için yapılması gereken **tahlil ve görüntülemeleri PubMed kanıtıyla** öneren, açıklanabilir bir karar destek sistemi.

> ⚠️ **Uyarı:** Bu proje bir lisans bitirme projesidir ve **araştırma prototipidir**. Tanı koymaz, tetkik istemez, hekim değerlendirmesinin yerini tutmaz. Gerçek hasta verisiyle kullanılmamalıdır.

> 🚧 **Durum:** Geliştirme aşamasında (Sprint 0 – Aralık 2026). Aşağıdaki kurulum adımları hedeflenen yapıyı anlatır.

---

## İçindekiler

- [Nasıl çalışır?](#nasıl-çalışır)
- [Özellikler](#özellikler)
- [Teknolojiler](#teknolojiler)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [Proje yapısı](#proje-yapısı)
- [Değerlendirme](#değerlendirme)
- [Yol haritası](#yol-haritası)
- [Ekip ve çalışma düzeni](#ekip-ve-çalışma-düzeni)
- [Veri kaynakları ve lisanslar](#veri-kaynakları-ve-lisanslar)
- [Kaynaklar](#kaynaklar)

---

## Nasıl çalışır?

Sistem, sırayla çalışan dört modülden oluşur. Modüller birbirine yalnızca standart kimliklerle bağlanır: semptom için **UMLS CUI**, tanı için **ICD-11 kodu**, kanıt için **PMID**.

```mermaid
flowchart TD
    A["Anamnez (serbest metin, Türkçe)"] --> M1
    M1["Modül 1 · Semptom çıkarımı<br/>LLM + SapBERT → CUI"] --> M2
    M2["Modül 2 · ICD aday tanılar<br/>ICD-11 (+ICD-10), kırmızı bayraklar"] --> M3
    M3["Modül 3 · RAG ile tetkik önerisi<br/>BM25 + MedCPT, atıflı üretim"] --> M4
    M4["Modül 4 · Açıklanabilirlik<br/>Semptom → ICD → tetkik → PMID izi"] --> UI["Streamlit arayüzü"]

    S1[("Standart semptom listesi<br/>Symptom Ontology + UMLS")] -.-> M1
    S2[("ICD-11 API (Docker)")] -.-> M2
    S3[("Qdrant indeks + PubMed")] -.-> M3
```

**Örnek:**

| Adım | Çıktı |
|---|---|
| Girdi | *"Sağ böbreğime yumruk atılıyor gibi, idrarım kırmızımsı, midem bulanıyor, ateşim yok."* |
| Modül 1 | yan ağrısı (kolik), hematüri, bulantı, ateş (olumsuz) |
| Modül 2 | böbrek taşı, akut piyelonefrit, 🚩 abdominal aort anevrizması |
| Modül 3 | idrar tahlili, kreatinin, kontrastsız BT; her biri PubMed kaynaklı |
| Modül 4 | Her önerinin PMID'si, kaynaktan alıntısı ve kanıt düzeyi |

*Örnek, çıktı biçimini göstermek içindir; gerçek çıktılar kaynaklardan üretilir.*

## Özellikler

- **Türkçe anamnezden semptom çıkarımı**: mecazlı ifadeler ("yumruk atılıyor gibi") ve olumsuzlamalar ("ateşim yok") dahil
- **Standart terminoloji**: her semptom UMLS kavramına, her tanı ICD-11 koduna (yanında ICD-10 karşılığı) bağlanır
- **Kırmızı bayraklar**: hayatı tehdit eden tanılar düşük olasılıkta bile gösterilir
- **Kanıta dayalı öneri**: tetkikler yalnızca PubMed'den getirilen kılavuz, derleme ve meta-analizlere dayanır
- **Halüsinasyon koruması**: kaynakta birebir bulunmayan alıntıya sahip öneriler otomatik silinir
- **Açıklanabilirlik**: her önerinin kaynağı, alıntısı ve kanıt düzeyi; tüm akışın JSON izi
- **Sağlayıcıdan bağımsız**: LLM (Gemini / Ollama) ve vektör veritabanı tek ayarla değiştirilebilir

## Teknolojiler

| Katman | Teknoloji |
|---|---|
| Dil ve API | Python 3.11+, FastAPI, Pydantic |
| LLM | Google Gemini API, Ollama (yerel) |
| Semptom eşleme | SapBERT (çok dilli) |
| Kanıt arama | MedCPT (retriever + cross-encoder), BM25 |
| Vektör veritabanı | Qdrant (ilk sürümde ChromaDB) |
| Terminoloji | UMLS REST API, WHO ICD-11 API |
| Kanıt kaynağı | PubMed E-utilities (Biopython) |
| Veritabanı | PostgreSQL (ilk sürümde SQLite) |
| Arayüz | Streamlit |
| Altyapı | Docker Compose, GitHub Actions, pytest, ruff |

**Mimari:** modüler monolit + port/adaptör yapısı. Akışı kod yönetir; LLM yalnızca belirli adımlarda çağrılır. Mimari kararların gerekçeleri [`docs/adr/`](docs/adr/) klasöründedir.

## Kurulum

### Gereksinimler

- Docker ve Docker Compose
- Python 3.11+ (Docker dışında geliştirme için)
- API anahtarları:
  - [NCBI API anahtarı](https://www.ncbi.nlm.nih.gov/account/) (ücretsiz; PubMed için)
  - [UMLS lisansı ve API anahtarı](https://uts.nlm.nih.gov/uts/signup-login) (ücretsiz, kişisel lisans)
  - [Gemini API anahtarı](https://aistudio.google.com/) **veya** yerel model için [Ollama](https://ollama.com/)

### Adımlar

```bash
# 1. Repoyu klonla
git clone https://github.com/rag-pubmed-icd-diagnostic-ai/rag-and-pubmed-api-supported-ai-system-for-icd-based-diagnostic-test-recommendation.git
cd rag-and-pubmed-api-supported-ai-system-for-icd-based-diagnostic-test-recommendation

# 2. Ayar dosyasını oluştur ve anahtarları gir
cp .env.example .env

# 3. Tüm servisleri başlat (api, ui, qdrant, icd-api, db)
docker compose up -d

# 4. Kanıt indeksini oluştur (ilk çalıştırmada)
docker compose exec api python scripts/build_index.py
```

Ardından:

- Arayüz: http://localhost:8501
- API dokümantasyonu: http://localhost:8000/docs

### `.env` örneği

```env
# LLM
LLM_PROVIDER=gemini            # gemini | ollama
GEMINI_API_KEY=
OLLAMA_MODEL=

# Terminoloji ve kanıt
UMLS_API_KEY=
NCBI_API_KEY=
NCBI_EMAIL=
ICD_API_URL=http://icd-api:80

# Veritabanları
VECTOR_STORE=qdrant            # qdrant | chroma
DATABASE_URL=postgresql://anamnez:anamnez@db:5432/anamnez
```

> 🔒 `.env` dosyası `.gitignore`'dadır. API anahtarlarını asla commit etmeyin.

> ℹ️ Gemini'nin ücretsiz katmanına gönderilen veriler sağlayıcı tarafından ürün geliştirmede kullanılabilir. Bu yüzden projede yalnızca **sentetik veri** kullanılır.

## Kullanım

### Arayüz

Streamlit arayüzünde anamnezi, yaşı ve cinsiyeti girin, **Analiz et**'e tıklayın. Sonuç ekranında semptomlar, aday tanılar ve tetkik önerileri görünür. Her önerinin yanındaki kaynak kartı açılarak PubMed alıntısı görülebilir.

### API

```bash
curl -X POST http://localhost:8000/api/v1/analyze \
  -H "Content-Type: application/json" \
  -d '{
        "anamnesis": "Sağ böbreğime yumruk atılıyor gibi, idrarım kırmızımsı, ateşim yok.",
        "age": 34,
        "sex": "M",
        "lang": "tr"
      }'
```

| Yöntem | Uç nokta | Açıklama |
|---|---|---|
| POST | `/api/v1/analyze` | Tüm akış |
| POST | `/api/v1/symptoms/extract` | Yalnızca semptom çıkarımı |
| POST | `/api/v1/diagnoses/rank` | Semptomlardan aday tanılar |
| POST | `/api/v1/tests/recommend` | Tanılardan tetkik önerisi |
| GET | `/api/v1/analyses/{id}` | Bir analizin tam izi |
| GET | `/api/v1/evidence/{pmid}` | Kaynak ayrıntısı |
| GET | `/health` | Servis durumu |

## Proje yapısı

```text
rag-and-pubmed-api-supported-ai-system-for-icd-based-diagnostic-test-recommendation/
├── README.md
├── CONTRIBUTING.md
├── docker-compose.yml
├── .env.example
├── pyproject.toml
├── CHANGELOG.md
├── docs/
│   ├── adr/                 # Mimari karar kayıtları
│   ├── meetings/            # Sprint toplantı notları
│   └── diagrams/
├── data/
│   ├── raw/                 # İndirilen ontolojiler (git'e girmez)
│   ├── processed/           # Semptom listesi, semptom–hastalık tablosu
│   └── eval/                # Test vakaları ve doğru cevaplar
├── src/anamnez/
│   ├── api/                 # FastAPI uç noktaları
│   ├── pipeline.py          # Akışı yöneten boru hattı
│   ├── symptoms/            # Modül 1
│   ├── diagnosis/           # Modül 2
│   ├── retrieval/           # Modül 3 – arama
│   ├── recommend/           # Modül 3 – üretim ve alıntı doğrulama
│   ├── explain/             # Modül 4
│   ├── adapters/            # LLM, UMLS, ICD, PubMed, VectorStore, Repository
│   ├── schemas/             # Pydantic veri modelleri
│   └── config.py
├── locales/                 # Arayüz dil dosyaları (tr.json, en.json)
├── scripts/                 # build_symptom_list.py, build_index.py, run_eval.py
├── ui/                      # Streamlit uygulaması
├── results/                 # Değerlendirme sonuçları
├── tests/
└── .github/workflows/ci.yml
```

## Değerlendirme

```bash
docker compose exec api python scripts/run_eval.py --config configs/default.yaml
```

| Modül | Metrik | Test verisi |
|---|---|---|
| Semptom çıkarımı | Precision, Recall, F1 | DDXPlus'tan üretilen Türkçe anamnezler |
| Aday tanı | Top-1, Top-5 doğruluk | DDXPlus |
| Kanıt arama | Recall@10, nDCG@10 | Tanı başına ilgili PMID seti |
| Tetkik önerisi | Kılavuzla uyum oranı | RadCases |
| Kanıt sadakati | Alıntı doğrulama oranı | Tüm çıktılar |

Karşılaştırma deneyleri: RAG'siz / RAG'li LLM · BM25 / MedCPT / hibrit · Gemini / yerel model.

Sonuçlar `results/` klasörüne tarih ve ayarlarla birlikte kaydedilir.

## Yol haritası

- [ ] **v0.1.0 – MVP** (Şubat 2027): uçtan uca çalışan ilk sürüm
- [ ] **v0.2.0 – Kalite** (Mart 2027): hibrit arama, yeniden sıralama, kırmızı bayraklar
- [ ] **v0.3.0 – Açıklanabilirlik ve deneyler** (Mayıs 2027)
- [ ] **v1.0.0 – Teslim** (Mayıs 2027)
- [ ] **v2 (sonrası)**: İngilizce arayüz, hekim değerlendirmesi, etik kurul onaylı gerçek veri

## Ekip ve çalışma düzeni

| Kişi | Sorumluluk |
|---|---|
| **Helin Mengüloğul** | RAG getirme (PubMed, MedCPT embedding, Qdrant, hibrit arama), SapBERT normalizasyonu, LLM ile tanı sıralama ve kırmızı bayraklar, açıklanabilirlik, altyapı ve CI |
| **Gurbet Fidan** | LLM ile semptom çıkarımı, RAG üretimi (yeniden sıralama, atıflı üretim, alıntı doğrulama), UMLS ve ICD-11, Streamlit arayüzü, test verisi |

Görevler beceriye göre bölünmüştür: LLM, embedding, RAG, dış API'ler ve değerlendirme konularının her birinde iki kişinin de sorumlu olduğu bir parça vardır.

**Katkı kuralları**

- `main` dalı korumalıdır; her iş ayrı bir dalda yapılır: `feature/T-09-semptom-cikarimi`
- Commit mesajları [Conventional Commits](https://www.conventionalcommits.org/) biçimindedir: `feat(symptoms): olumsuzlama tespiti (T-09)`
- Her Pull Request diğer ekip üyesi tarafından incelenir ve CI geçmeden birleştirilmez
- Görevler GitHub Projects panosunda takip edilir; 2 haftalık sprintlerle çalışılır

## Veri kaynakları ve lisanslar

| Kaynak | Kullanım | Lisans / erişim |
|---|---|---|
| [UMLS](https://www.nlm.nih.gov/research/umls/) | Semptom kavramları, terminoloji eşlemeleri | Ücretsiz kişisel lisans; UMLS verisi bu repoda paylaşılmaz |
| [WHO ICD-11 API](https://icd.who.int/icdapi) | Tanı kodları, ICD-10 eşlemesi | Ücretsiz kayıt / Docker |
| [PubMed E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25497/) | Kanıt metinleri | Ücretsiz; NCBI kullanım kurallarına uyulur |
| [MedCPT](https://github.com/ncbi/medcpt) | Arama ve yeniden sıralama modeli | Açık model |
| [Symptom Ontology](https://disease-ontology.org/resources/symptom-ontology) | Standart semptom listesi | Açık |
| [DDXPlus](https://arxiv.org/abs/2205.09148) | Test verisi (sentetik hastalar) | CC-BY 4.0 |
| [RadCases](https://arxiv.org/abs/2409.19177) | Görüntüleme önerisi test verisi | Açık |

Kodun lisansı: *belirlenecek*.

## Kaynaklar

1. Jin Q, et al. *MedCPT: Contrastive Pre-trained Transformers with Large-scale PubMed Search Logs for Zero-shot Biomedical Information Retrieval.* 2023.
2. Fansi Tchango A, et al. *DDXPlus: A New Dataset for Automatic Medical Diagnosis.* NeurIPS 2022.
3. Yao MS, et al. *Evidence Is All You Need: Ordering Imaging Studies via Language Model Alignment with the ACR Appropriateness Criteria.* 2024.
4. Pambudi S, Menolascina F. *Bridging Clinical Narratives and ACR Appropriateness Guidelines: A Multi-Agent RAG System for Medical Imaging Decisions.* 2025.
5. Türkmen H, et al. *Harnessing the Power of BERT in the Turkish Clinical Domain.* ClinicalNLP 2023.
6. WHO. *ICD-11 Implementation.* https://www.who.int/standards/classifications/frequently-asked-questions/icd-11-implementation

---

*Bu proje, [üniversite adı] [bölüm adı] lisans bitirme projesi olarak geliştirilmektedir. Danışman: [danışman adı].*
