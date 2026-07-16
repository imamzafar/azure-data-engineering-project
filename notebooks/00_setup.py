# Databricks notebook source
# Part 3 — connect Databricks to ADLS Gen2 via service principal (OAuth).
# Prereqs: SP created in Entra ID with "Storage Blob Data Contributor" on the
# storage account, and its creds stored in a Databricks secret scope "de-project".
# NEVER paste secrets into notebook cells — notebooks end up in git.

STORAGE = "dedatalake2026"  # <-- your storage account

for key, secret in [
    ("client.id", "sp-client-id"),
    ("client.secret", "sp-client-secret"),
]:
    spark.conf.set(
        f"fs.azure.account.oauth2.{key}.{STORAGE}.dfs.core.windows.net",
        dbutils.secrets.get(scope="de-project", key=secret),
    )

tenant = dbutils.secrets.get(scope="de-project", key="sp-tenant-id")
spark.conf.set(f"fs.azure.account.auth.type.{STORAGE}.dfs.core.windows.net", "OAuth")
spark.conf.set(
    f"fs.azure.account.oauth.provider.type.{STORAGE}.dfs.core.windows.net",
    "org.apache.hadoop.fs.azurebfs.oauth2.ClientCredsTokenProvider",
)
spark.conf.set(
    f"fs.azure.account.oauth2.client.endpoint.{STORAGE}.dfs.core.windows.net",
    f"https://login.microsoftonline.com/{tenant}/oauth2/token",
)

lake_bronze = f"abfss://bronze@{STORAGE}.dfs.core.windows.net"
lake_silver = f"abfss://silver@{STORAGE}.dfs.core.windows.net"
lake_gold = f"abfss://gold@{STORAGE}.dfs.core.windows.net"

# smoke test
display(dbutils.fs.ls(lake_bronze))
