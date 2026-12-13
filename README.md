# DatabaseRadar open data

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25143358.svg)](https://doi.org/10.5281/zenodo.25143358) [![Kaggle](https://img.shields.io/badge/Kaggle-dataset-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/mehmetakar17/databaseradar-open-data) [![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-dataset-FFD21E)](https://huggingface.co/datasets/mehmetakar/databaseradar-open-data)

The structured facts behind [databaseradar.com](https://databaseradar.com): every database system and company in the catalog, updated automatically whenever the site changes. Each record has its license, versions and release dates, deployment options, wire compatibility, ownership, funding and acquisitions, and the source links used to verify it.

| File | What it holds |
|---|---|
| `databases/<slug>.json` | One record per database, with `sources` and `last_verified` |
| `companies/<slug>.json` | One record per company or foundation |
| `databases.csv`, `companies.csv` | Flat tables for spreadsheets and notebooks (lists joined with `\|`) |
| `taxonomy.json` | The category tree used to classify databases |

The field reference is in the site's [methodology](https://databaseradar.com/methodology/). Every record links back to its page through `profile_url`.

## Commit and merge message rule

Every commit message and squash-merge message ends with this line, so the commits count on the owner's GitHub profile:

    Co-authored-by: Mehmet <166406477+mehmetakar17@users.noreply.github.com>

## License

The data is under [CC BY 4.0](LICENSE). You may reuse it, commercially or not, with credit:

> Source: DatabaseRadar (databaseradar.com), CC BY 4.0

Editorial text such as overviews, comparisons and FAQs is not part of this repository. It stays on the website under CC BY-NC 4.0. See [databaseradar.com/license](https://databaseradar.com/license/).

## Corrections

Found a wrong version, license or date? Open an issue with a link to the primary source, or email corrections@databaseradar.com. Records are updated on the site first; this repository syncs from databaseradar.com/open-data/ every day.
