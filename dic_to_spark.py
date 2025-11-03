from pyspark.sql import SparkSession
import pandas as pd
import numpy as np

dics = {
    'A': [0, 1, 0],
    'B': [1, 0, 1],
    'C': [1, 0, 0]
}

pddf = pd.DataFrame(dics)
print(pddf)

spark = SparkSession.builder.appName("PandasToSpark").getOrCreate()

# spark_df = spark.createDataFrame(np.array(list(dics.values())).T.tolist(),list(dics.keys()))
# print(spark_df.show())

# spark_df = spark.createDataFrame(pddf)
# print(spark_df.show())

spark_df = spark.read.csv(path = 'credentials.csv',
                        # sep=',',
                        # encoding='UTF-8',
                        # comment=None,
                        header=True,
                        inferSchema=True)

df = spark_df.toPandas()
print(type(df))
print(spark_df.show())