from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType


spark = SparkSession\
         .builder\
         .appName("Python Spark create RDD example")\
         .config("spark.some.config.option", "some-value") \
         .getOrCreate()

df = spark.sparkContext.parallelize([(1, 2, 3, 'a b c'),
                                     (4, 5, 6, 'd e f'),
                                     (7, 8, 9, 'g h i')]).toDF(['col1', 'col2', 'col3','col4'])

# df.show(5)

schema = StructType([
    StructField("Id", IntegerType(), True),
    StructField("Name", StringType(), True),
    StructField("Sallary", IntegerType(), True),
    StructField("DepartmentId", IntegerType(), True)
])


Employee = spark.createDataFrame([
                                (1, 'Joe', 70000, 1),
                                (2, 'Henry', 80000, 2),
                                (3, 'Sam', 60000, 2),
                                (4, 'Max', 90000, 1)],
                                schema = schema
                                )

# re_emp = Employee.replace(['Sam','Max'],['Ben','Tom'])
# re_emp = Employee.replace(to_replace = 'Henry', value = 'Herry')
# re_emp = Employee.replace({"1": "A", "2": "B", "3": "C", "4": "D"}, subset=["Id"])
re_emp = Employee.replace({2:22},subset=["Id"])


re_emp.show()
re_emp.printSchema()

# orders_df = spark.read.format('com.databricks.spark.csv')\
#                         .options(header='true',inferschema='true')\
#                         .load("/home/developer/Downloads/pd_data/orders.csv",header=True)

# orders_df.show(5)
# print(orders_df.columns)
