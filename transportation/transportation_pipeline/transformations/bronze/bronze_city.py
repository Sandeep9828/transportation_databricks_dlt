from pyspark import pipelines as dp
from pyspark.sql import functions as F


city_soruce_path = spark.conf.get('city_source_path')

@dp.materialized_view(
    name = 'transportation.bronze.city',
    comment  ='city row data processing',
    table_properties = {
        'quality' : 'bronze',
        'layer' : 'bronze',
        'source_format':'csv',
        'delta.enableChangeDataFeed':'true',
        'delta.autoOptimize.optimizeWrite':'true',
        'delta.autoOptimize.autoCompact':'true'
    }
)
def city_bronze():
    df = spark.read.format('csv')\
            .option('header','true')\
            .option('inferSchema','true')\
            .option('mode','PERMISSIVE')\
            .option('mergeSchema','true')\
            .option('columnNameOfCorruptRecord','_corrupt_record')\
            .load(city_soruce_path)
    df = df.withColumn('filename',F.col('_metadata.file_path'))\
            .withColumn('ingest_timestamp',F.from_utc_timestamp(F.current_timestamp(),'Asia/Kolkata'))
    return df
