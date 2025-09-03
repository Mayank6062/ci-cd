import dlt 
#product expectations
products_rules = {
        "rule_1" : "product_id IS NOT NULL",
        "rule_2" : "price >= 0"
}

@dlt.table(
    name = "append_products"
)

@dlt.expect_all_or_drop(products_rules)
def append_products():
    df = spark.readStream.table("catalog.schema.products")
    return df 
