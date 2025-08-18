-- Databricks notebook source
GRANT USE CATALOG ON CATALOG catalog_develop TO `Dvelopers`;
GRANT USE CATALOG ON CATALOG catalog_develop TO `Admins`;

-- COMMAND ----------

GRANT USE SCHEMA ON SCHEMA catalog_develop.bronze TO `Dvelopers`;
GRANT CREATE ON SCHEMA catalog_develop.silver TO `Dvelopers`;

-- COMMAND ----------

GRANT SELECT ON TABLE catalog_develop.golden.ecommerce_db_aggregated TO `Dvelopers`;
GRANT SELECT ON TABLE catalog_develop.golden.ecommerce_db_aggregated TO `Admins`;
