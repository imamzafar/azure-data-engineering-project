#!/usr/bin/env bash
# Part 1 — the lake in 4 commands.
# EDIT: storage account names are globally unique; change dedatalake2026.
set -euo pipefail

RG=rg-de-project
LOC=eastus
SA=dedatalake2026   # <-- change me

az group create -n "$RG" -l "$LOC"

# --hns true = hierarchical namespace = ADLS Gen2 (cannot be enabled later!)
az storage account create -n "$SA" -g "$RG" -l "$LOC" \
  --sku Standard_LRS --kind StorageV2 --hns true

for c in bronze silver gold; do
  az storage container create --account-name "$SA" -n "$c" --auth-mode login
done

echo "Lake ready: $SA (bronze / silver / gold)"
