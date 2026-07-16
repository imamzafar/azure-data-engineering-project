# Azure End-to-End Data Engineering Project

Companion code for the **Data Depth** video: *Azure End-to-End Data Engineering Project — ADF + Databricks + Power BI (Full Build)*.

📺 Channel: https://www.youtube.com/@DataDepth

## What you build

Raw e-commerce order CSVs → **Azure Data Factory** (ingestion) → **ADLS Gen2** medallion lake (bronze/silver/gold) → **Azure Databricks** (PySpark + Delta Lake transforms) → **Power BI** dashboard. Orchestrated end-to-end by an ADF daily trigger.

```
CSV (HTTP) ──▶ ADF Copy ──▶ ADLS bronze ──▶ Databricks nb1 ──▶ silver ──▶ nb2 ──▶ gold ──▶ Power BI
                                 └────────── ADF orchestrates the whole chain (daily 6:00 UTC) ─────┘
```

## Repo layout

| Path | Video part | What it is |
|---|---|---|
| `setup/azure-cli.sh` | Part 1 | Resource group + ADLS Gen2 + bronze/silver/gold containers |
| `adf/pipeline_ingest_orders.json` | Part 2 | Copy activity with retry policy + dynamic dated landing path |
| `notebooks/00_setup.py` | Part 3 | Service-principal OAuth config for ADLS (secret scope) |
| `notebooks/01_bronze_to_silver.py` | Part 3 | Clean, dedupe, type-cast → Delta silver |
| `notebooks/02_silver_to_gold.py` | Part 3 | Business aggregates → Delta gold + OPTIMIZE |
| `data/orders_sample.csv` | — | Sample source data (also works as the HTTP source via raw URL) |
| `data/generate_orders.py` | — | Regenerate a bigger sample dataset |

## Cost

Runs almost entirely on free tier: Azure free account ($200/30d, students $100), ADF first 1,000 activity runs/month free, Databricks 14-day Azure trial (or practice notebooks on Databricks Free Edition). Careful run ≈ **under $5**. Delete the resource group when done: `az group delete -n rg-de-project`.

## Quick start

1. `bash setup/azure-cli.sh` (edit the storage account name — it must be globally unique)
2. In ADF Studio: create HTTP + ADLS linked services, import `adf/pipeline_ingest_orders.json`, point the HTTP dataset at this repo's raw `data/orders_sample.csv` URL
3. In Databricks: create a secret scope `de-project` with your service principal creds, run notebooks in order
4. Chain copy → notebook 1 → notebook 2 in the ADF pipeline, add a daily schedule trigger
5. Power BI: connect via Partner Connect / Azure Databricks connector to the gold table

## License

MIT — use it in your portfolio freely.
