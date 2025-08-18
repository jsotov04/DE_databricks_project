# Databricks notebook source
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F

# COMMAND ----------

catalogo = "catalog_develop"
esquema_source = "bronze"
esquema_sink = "silver"

# COMMAND ----------

# 1. Leer la tabla Delta desde bronze 
delta_df = spark.table(f"{catalogo}.{esquema_source}.ecommerce_db")

# COMMAND ----------

def price_categoria(Price):
    if Price < 550:
        return "Bajo"
    elif 550 <= Price < 800:
        return "Media"
    else:
        return "Alta"

# COMMAND ----------

price_udf = F.udf(price_categoria, StringType())

# COMMAND ----------

delta_df = delta_df.dropna(how="all")\
                        .filter((col("Product_Category").isNotNull()) | (col("Units_Sold")).isNotNull())


# COMMAND ----------

delta_df = delta_df.withColumn("price_category", price_udf("Price"))

# COMMAND ----------

delta_df.limit(10).display()

# COMMAND ----------

delta_df.write.mode("overwrite").saveAsTable(f"{catalogo}.{esquema_sink}.ecommerce_db_transformed")