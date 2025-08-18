# Databricks notebook source
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql import functions as F

# COMMAND ----------

catalogo = "catalog_develop"
esquema_source = "silver"
esquema_sink = "golden"

# COMMAND ----------

ecommerce_db_transformed = spark.table(f"{catalogo}.{esquema_source}.ecommerce_db_transformed")

# COMMAND ----------

df_transformed = ecommerce_db_transformed.groupBy(col("Product_Category")).agg(
                                                     count(col("date")).alias("conteo"),
                                                     max(col("Price")).alias("max_Price"),
                                                     min(col("Price")).alias("min_Price"),
                                                     avg(col("Marketing_Spend")).alias("avg_Marketing_Spend"),
                                                     max(col("Discount")).alias("max_Discount")
                                                     ).orderBy(col("Product_Category").desc())

# COMMAND ----------

df_transformed.display()

# COMMAND ----------

df_transformed.write.\
                format("delta").\
                mode("overwrite").\
                partitionBy("Product_Category").\
                saveAsTable(f"{catalogo}.{esquema_sink}.ecommerce_db_aggregated")

# COMMAND ----------

spark.table("catalog_develop.golden.ecommerce_db_aggregated").display()