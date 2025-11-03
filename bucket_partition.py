from pyspark.sql import SparkSession, functions as F
import pandas as pd
import numpy as np

spark = SparkSession\
         .builder\
         .appName("partition and bucketing")\
         .config("spark.some.config.option", "some-value") \
         .getOrCreate()

df = spark.read.csv('/home/developer/Downloads/pd_data/orders.csv',header=True, inferSchema=True)
df.write \
  .partitionBy("user_id")\
  .bucketBy(16, "order_id") \
  .sortBy("order_id") \
  .mode('overwrite')\
  .saveAsTable("bucketed_users")

spark.sql('select * from bucketed_users').show()