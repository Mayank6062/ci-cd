''' 
import dlt
# streaming table 
@dlt.table(
    name="first_stream_table"
)
def first_stream_table():
    dataframe = spark.readStream.table("catalog.schema.orders")
    return dataframe

# Batch table / materialized view
@dlt.table(
    name="first_mat_view"
)
def first_mat_view():
    dataframe = spark.read.table("catalog.schema.orders")
    return dataframe

# Batch/normal view 
@dlt.view(
    name="first_batch_view"
)
def first_batch_view():
    dataframe = spark.read.table("catalog.schema.orders")
    return dataframe

# streaming view 
@dlt.view(
    name="first_stream_view"
)
def first_stream_view():
    dataframe = spark.readStream.table("catalog.schema.orders")
    return dataframe
''' 