from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

# 1. Spark session
spark = SparkSession.builder.appName("SalesAnalysis").getOrCreate()

# 2. Charger les données
df = spark.read.csv("data/sales.csv", header=True, inferSchema=True)

# 3. Calcul du revenu
df = df.withColumn("revenue", col("price") * col("quantity"))

# 4. Analyse
result = df.groupBy("product").agg(sum("revenue").alias("total_revenue"))

# 5. Affichage
result.show()

# 6. Sauvegarde
result.write.csv("output/results", header=True)