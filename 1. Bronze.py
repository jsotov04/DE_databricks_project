# Databricks notebook source
# MAGIC %md
# MAGIC ### Creacion de catalog

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS catalog_develop;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Creacion de Schemas

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS catalog_develop.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS catalog_develop.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS catalog_develop.golden;

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. Leer el CSV crudo desde ADLS (fuente externa)

# COMMAND ----------

# validamos el acceso al adls
dbutils.fs.ls("abfss://raw@adlsjsoto.dfs.core.windows.net/")


# COMMAND ----------

# 1. Leer el CSV desde ADLS
df = spark.read.option("header", "true") \
               .option("inferSchema", "true") \
               .csv("abfss://raw@adlsjsoto.dfs.core.windows.net/ecommerce_db.csv")

# 2. Guardar en Delta en el schema bronze
df.write.format("delta").mode("overwrite") \
    .saveAsTable("catalog_develop.bronze.ecommerce_db")

# 3. Leer la tabla Delta desde bronze y mostrar solo 20 observaciones
delta_df = spark.table("catalog_develop.bronze.ecommerce_db").limit(20)
display(delta_df)


# COMMAND ----------

# Sacar los percentiles 0.1, 0.2, ..., 0.9
quantiles = delta_df.approxQuantile("Price", [i/10 for i in range(1,10)], 0.01)
print("Puntos de corte de deciles:", quantiles)
