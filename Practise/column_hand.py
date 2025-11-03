from pyspark.sql import SparkSession, functions as F

spark = SparkSession\
         .builder\
         .appName("Column Hnadeling")\
         .config("spark.some.config.option", "some-value") \
         .getOrCreate()

