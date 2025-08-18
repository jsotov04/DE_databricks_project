# Databricks notebook source
# MAGIC %md
# MAGIC ### Eliminacion tablas Bronze

# COMMAND ----------

# MAGIC %sql
# MAGIC -- DROP TABLES
# MAGIC DROP TABLE IF EXISTS catalog_develop.bronze.ecommerce_db;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Eliminacion tablas Silver

# COMMAND ----------

# MAGIC %sql
# MAGIC -- DROP TABLES
# MAGIC DROP TABLE IF EXISTS catalog_develop.silver.ecommerce_db_transformed;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Eliminacion tablas Golden

# COMMAND ----------

# MAGIC %sql
# MAGIC -- DROP TABLES
# MAGIC DROP TABLE IF EXISTS catalog_develop.golden.ecommerce_db_aggregated;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Eliminacion schemas

# COMMAND ----------

# MAGIC %sql
# MAGIC -- DROP TABLES
# MAGIC DROP SCHEMA IF EXISTS catalog_develop.bronze;
# MAGIC DROP SCHEMA IF EXISTS catalog_develop.silver;
# MAGIC DROP SCHEMA IF EXISTS catalog_develop.golden;