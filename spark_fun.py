from pyspark.sql import SparkSession, functions as F


spark = SparkSession\
         .builder\
         .appName("Python Spark create RDD example")\
         .config("spark.some.config.option", "some-value") \
         .getOrCreate()


Employee = spark.createDataFrame([
                                (1, 'Joe', 70000, 1),
                                (2, 'Henry', 80000, 2),
                                (3, 'Sam', 60000, 2),
                                (4, 'Max', 90000, 1)],
                                ['Id','name','salary','DepartmentId']
                                )

# Employee.show()
# mapping = {'Newspaper':'C','Sales':'D'}

# df = Employee.withColumnRenamed('DepartmentId','DpId')
# df.show()

# mapping = {'salary':'income','DepartmentId':'DpId'}
# lst = [mapping.get(col,col) for col in Employee.columns]
# print(*lst)
# df = Employee.toDF(*lst)

# df = Employee.filter((Employee["salary"] > 70000) & (Employee["salary"] < 90000))
# 1️⃣ Calculate total salary
# total_salary = Employee.agg(F.sum("salary").alias("total")).collect()[0]["total"]

# 2️⃣ Create new column of percentage
# df = Employee.withColumn("percent_salary", F.round((F.col("salary") / F.lit(total_salary)) * 100,2))

# df = Employee.withColumn('encrement', Employee.salary+1000)\
#                             .write.partitionBy("DepartmentId")\
#                             .parquet("sales_summary")

bucketed_df = spark.table("spark-warehouse/bucketed_users")
bucketed_df.show()


# /home/developer/Python_work/py_spark/spark-warehouse