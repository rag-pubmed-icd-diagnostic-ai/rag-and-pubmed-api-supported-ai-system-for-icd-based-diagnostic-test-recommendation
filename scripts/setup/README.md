# GitHub kurulumu (tek seferlik)

Bu klasör, görevleri (T-01 – T-32) GitHub'a Jira benzeri biçimde aktarır: **etiketler** (epic, sorumlu), **milestone'lar** (sprint S0 – S11, bitiş tarihleriyle) ve **issue'lar** (açıklama, kabul kriterleri, bağımlılıklar).

## 1. GitHub CLI'ı hazırlayın

```bash
# https://cli.github.com adresinden kurun, sonra:
gh auth login
gh auth refresh -s project      # panoya ekleme için gerekli izin
```

## 2. Panoyu (GitHub Projects) oluşturun

1. GitHub'da organizasyon sayfası → **Projects** → **New project** → **Board** şablonu.
2. Adı: `Anamnez ICD RAG – Sprint Panosu`.
3. **Status** alanının seçeneklerini şöyle düzenleyin: `Yapılacak`, `Devam ediyor`, `İncelemede`, `Tamamlandı`.
4. Panonun adresindeki numarayı not edin: `.../orgs/rag-pubmed-icd-diagnostic-ai/projects/1` → numara **1**.
5. Proje ayarlarından repoyu panoya bağlayın (**Settings → Manage access** veya repo sayfasında **Projects → Link a project**).

İsteğe bağlı görünümler: **Sprint** (milestone'a göre grupla), **Kişi** (assignee'ye göre grupla), **Takvim** (milestone bitiş tarihleri).

## 3. Betiği çalıştırın

```bash
# Önce ne yapacağını görün
python scripts/setup/create_github_issues.py --dry-run

# Etiketleri, milestone'ları ve issue'ları açın, panoya ekleyin
python scripts/setup/create_github_issues.py \
    --project-owner rag-pubmed-icd-diagnostic-ai --project-number 1
```

Betik tekrar çalıştırılabilir: var olan milestone'ları ve issue'ları atlar.

## 4. main dalını koruyun

Repo → **Settings → Branches → Add branch ruleset** (veya *Add rule*), hedef: `main`:

- Require a pull request before merging → **1 onay**
- Require status checks to pass (CI eklendikten sonra, T-02)
- Block force pushes

## Kişiler

| Kişi | GitHub | Etiket |
|---|---|---|
| Helin Mengüloğul | @HelinMengulogul | `owner:helin` |
| Gurbet Fidan | @4613GURBET | `owner:gurbet` |
| Ortak | ikisi de | `owner:ortak` |
