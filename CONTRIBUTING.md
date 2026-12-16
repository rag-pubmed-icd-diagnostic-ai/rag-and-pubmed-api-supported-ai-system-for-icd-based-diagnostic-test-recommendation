# Katkı ve çalışma kuralları

Bu repo iki kişilik bir ekip tarafından, 2 haftalık sprintlerle geliştirilir: **Helin Mengüloğul** (@HelinMengulogul) ve **Gurbet Fidan** (@4613GURBET).

## Görev takibi

- Her iş bir GitHub **issue**'sudur ve `T-xx` numarası taşır (örn. `T-09`).
- Sprintler **Milestone** olarak tanımlıdır (`S0` … `S11`).
- Etiketler: `epic:E0` … `epic:E6`, `owner:helin`, `owner:gurbet`, `owner:ortak`, `type:task`, `type:bug`.
- Panoda sütunlar: **Yapılacak → Devam ediyor → İncelemede → Tamamlandı**.

## Dallar

- `main` her zaman çalışır durumdadır ve korunur; doğrudan push yapılmaz.
- Her görev için ayrı dal açılır:

| Tür | Örnek |
|---|---|
| Yeni özellik | `feature/T-09-symptom-extraction` |
| Hata düzeltme | `fix/T-17-quote-verifier` |
| Dokümantasyon | `docs/T-31-report-methods` |
| Altyapı / bakım | `chore/T-02-docker-compose` |

## Commit mesajları

[Conventional Commits](https://www.conventionalcommits.org/) biçimi, sonunda görev numarası:

```
feat(symptoms): add negation detection (T-09)
fix(retrieval): respect NCBI rate limit (T-15)
docs(adr): add ADR-005 vector store choice
test(recommend): cover quote verifier edge cases (T-17)
chore(ci): add ruff step (T-02)
```

Kapsamlar (scope): `symptoms`, `diagnosis`, `retrieval`, `recommend`, `explain`, `adapters`, `schemas`, `api`, `ui`, `eval`, `ci`, `docker`, `adr`.

## Pull Request

1. PR açıklamasında ilgili issue'yu bağla: `Closes #12`.
2. Ne değişti, nasıl test edildi ve ilgili gereksinim (FR/NFR) yazılır (şablon otomatik gelir).
3. PR'ı **diğer ekip üyesi** inceler; CI geçmeden birleştirilmez.
4. `src/anamnez/schemas/` içindeki bir şema değişiyorsa diğer kişi mutlaka inceleyici olarak eklenir; çünkü modüller bu şemalar üzerinden konuşur.

## Definition of Done

Bir görev ancak şunların hepsi tamamsa "Tamamlandı" sütununa geçer:

- [ ] Kod yazıldı ve diğer kişi PR'ı onayladı
- [ ] Birim testleri yazıldı ve CI'da geçiyor
- [ ] `ruff` hatası yok
- [ ] Gerekli dokümantasyon (docstring, README, ADR) güncellendi
- [ ] `main`'e birleştirildi ve sistem ayağa kalkıyor

## Kod stili

- Python 3.11+, tip ipuçları (type hints) zorunlu.
- Kod, değişken adları ve yorumlar **İngilizce**; arayüz metinleri `locales/` içindeki dil dosyalarında.
- Dış servislere (LLM, PubMed, UMLS, ICD, vektör DB) yalnızca `src/anamnez/adapters/` üzerinden erişilir.
- API anahtarları yalnızca `.env` dosyasında durur; asla commit edilmez.

## Toplantılar

Sprint planlama, sprint demo ve retrospektif notları `docs/meetings/` altına `YYYY-MM-DD-sprint-N-<tur>.md` adıyla eklenir.

## Kararlar

Önemli her teknik karar `docs/adr/` altında bir ADR (Architecture Decision Record) olarak yazılır. Şablon: [`docs/adr/0000-template.md`](docs/adr/0000-template.md).
