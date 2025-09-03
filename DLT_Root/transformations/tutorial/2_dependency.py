'''
import dlt 
from pyspark.sql.functions import *
# brozen 
@dlt.table(
        name = "staging_orders"
)
def staging_orders():
        dataframe = spark.readStream.table("catalog.schema.orders")
        return dataframe

# silver
@dlt.table(
        name = "transformed_orders"
)
def transformed_orders():
        dataframe = spark.readStream.table("staging_orders")# ref
        dataframe = dataframe.withColumn("order_status", upper(col("order_status")))
        return dataframe

# gold
@dlt.table(
        name = "aggregated_orders"
)
def aggregated_orders():
        df = spark.readStream.table("transformed_orders")
        df = df.groupBy("order_status").count()
        return df
''' 