---
license: cc-by-4.0
pretty_name: DatabaseRadar Open Data
language:
- en
tags:
- databases
- database-licensing
- open-source
- tabular
size_categories:
- n<1K
configs:
- config_name: databases
  data_files: databases.csv
  default: true
- config_name: companies
  data_files: companies.csv
---

# DatabaseRadar open data

Structured, source-linked facts about database systems and the companies behind them, from [databaseradar.com](https://databaseradar.com): license (SPDX), open-source status, categories, latest version and release date, deployment options, compatibility, owning company and last-verified date.

| File | What it holds |
|---|---|
| `databases.csv`, `companies.csv` | Flat tables (lists joined with `\|`) |
| `databases/<slug>.json`, `companies/<slug>.json` | One record per database or company, with `sources` and `last_verified` |
| `taxonomy.json` | The category tree used to classify databases |

Every record links back to its profile through `profile_url`. An empty field means "not verified", not "no". Editorial text from the site is not included.

- Updated daily from [github.com/databaseradar/databaseradar-data](https://github.com/databaseradar/databaseradar-data)
- Citable snapshots on Zenodo: [doi:10.5281/zenodo.25143358](https://doi.org/10.5281/zenodo.25143358)
- Also on [Hugging Face](https://huggingface.co/datasets/mehmetakar17/databaseradar-open-data) and [Kaggle](https://www.kaggle.com/datasets/mehmetakar17/databaseradar-open-data)

## License

CC BY 4.0. Credit "DatabaseRadar" and link [databaseradar.com](https://databaseradar.com/open-data/).
