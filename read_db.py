from pyspark.sql import SparkSession
import pandas as pd

try:
    login = pd.read_csv(r'credentials.csv', header=None)
    user = login[0][1]
    pw = login[1][1]
    print(f'User information is ready! -->{user},{pw}')
except Exception:
    print('Login information is not available!!!')

spark = SparkSession \
                .builder \
                .appName("Python Spark create RDD example") \
                .config("spark.jars", "/home/developer/Downloads/mysql-connector-j-8.0.33/mysql-connector-j-8.0.33.jar") \
                .getOrCreate()

## Database information
table_name = 'orders'
url = f"jdbc:mysql://localhost:3306/firstDB?user={user}&password={pw}"

properties = {
    "driver": "com.mysql.cj.jdbc.Driver",
    "user": user,
    "password": pw
}

df = spark.read.jdbc(url=url, table=table_name, properties=properties)
df.show(5)
df.printSchema()
# sc = spark.sparkContext
# print(sc.master)
# print(sc.appName)
spark.stop()