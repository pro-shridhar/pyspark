from pyspark.sql import SparkSession, functions as F
import pandas as pd
import numpy as np

spark = SparkSession\
         .builder\
         .appName("Python Spark create RDD example")\
         .config("spark.some.config.option", "some-value") \
         .getOrCreate()

my_list = [('a', 2, 3),
            ('b', 5, 6),
            ('c', 8, 9),
            ('a', 2, 3),
            ('b', 5, 6),
            ('c', 8, 9)]
col_name = ['col1', 'col2', 'col3']
#
dp = pd.DataFrame(my_list,columns=col_name)
ds = spark.createDataFrame(my_list,schema=col_name)

# to concat two or more column
# ds.withColumn('concat',F.concat('col1','col2')).show()

# dp['concat'] = dp['col1'] + dp['col2'].astype('string')
# print(dp)

# pddf =  dp.groupby(['col1']).agg({'col2':'min','col3':'mean'})
# print(pddf)
# ds.groupBy(['col1']).agg({'col2': 'min', 'col3': 'avg'}).show()
ds.select(F.sum(F.col("col2") + F.col("col3"))).show()


# pddf = pd.pivot_table(dp, values='col3', index='col1', columns='col2', aggfunc=np.sum)
# ds.groupBy(['col1']).pivot('col2').sum('col3').show()

# print(pddf)