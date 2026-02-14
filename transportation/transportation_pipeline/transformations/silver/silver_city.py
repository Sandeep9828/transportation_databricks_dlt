from pyspark.sql import functions as F
from pyspark import pipelines as dp


read_file_path = spark.conf.get('silver_read_file_path')

@dp.materialized_view(
    name = 'transportation.silver.city',
    comment = 'Cleaned and standardized products dimention with business dimentions',
    table_properties = {
        'quality':'silver',
        'layer':'silver',
        'delta.enableChangeDataFeed':'true',
        'delta.autoOptimize.optimizeWrite' :'true',
        'delta.autoOptimize.autoCompact':'true'
    }
)
def city_silver():
    df_bronze = spark.read.table(read_file_path)

    df_silver = df_bronze.select(
                F.col('city_id').alias('city_id'),\
                F.col('city_name').alias('city_name'),\
                F.col('ingest_timestamp').alias('bronze_ingest_timestamp')
    )

    df_silver = df_silver.withColumn('silver_processed_timestamp',F.from_utc_timestamp(F.current_timestamp(),'Asia/Kolkata'))

    return df_silver