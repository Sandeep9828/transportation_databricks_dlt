from pyspark import pipelines as dp
from pyspark.sql import functions as F


trip_source_path = spark.conf.get('trip_source_path')



@dp.table(
    name = 'transportation.bronze.trips',
    comment = 'Streaming ingestion of row orders data with auto loader',
    table_properties = {
        'quality':'bronze',
        'layer':'bronze',
        'delta.enableChangeDataFeed':'true',
        'delta.autoOptimize.optimizeWrite' :'true',
        'delta.autoOptimize.autoCompact':'true'
    }
)
def orders_bronze():
    df = (
        spark.readStream.format('cloudFiles')\
            .option('cloudFiles.format','csv')\
            .option('CloudFiles.inferColumnTypes','true')\
            .option('cloudFiles.schemaEvolutionMode','rescue')\
            .option('cloudFiles.maxFilesPerTrigger',100)
            .load(trip_source_path))
    
    df = df.withColumnRenamed('distance_travelled(km)','distance_travelled_km')

    df = df.withColumn('file_name',F.col('_metadata.file_path'))\
        .withColumn('ingest_timestamp', F.from_utc_timestamp( F.current_timestamp(),'Asia/Kolkata'))

    
    return df

    
