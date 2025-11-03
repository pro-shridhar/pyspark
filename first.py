from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MySparkApplication") \
    .master("local[*]") \
    .config("spark.sql.shuffle.partitions", "4") \
    .getOrCreate()

print("sparksession-->", spark)
# Create a DataFrame from a list of tuples
data = [("Alice", 1), ("Bob", 2), ("Charlie", 3)]
columns = ["Name", "ID"]
df = spark.createDataFrame(data, columns)

# Show the DataFrame
print("DataFrame:")
df.show()

# Print the schema
print("DataFrame Schema:")
df.printSchema()

# Perform a transformation (e.g., filter)
df_filtered = df.filter(df.ID > 1)
print('transform df')
df_filtered.show()

spark.stop()