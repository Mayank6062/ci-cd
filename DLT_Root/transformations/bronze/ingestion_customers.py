import dlt 
#customer expectations
customer_rules = {
        "rule_1" : "customer_id IS NOT NULL",
        "rule_2" : "customer_name IS NOT NULL"
}

@dlt.table(
    name = "append_customers"
)

@dlt.expect_all_or_drop(customer_rules) 
def append_customers():
    df = spark.readStream.table("catalog.schema.customers")
    return df 



