create or replace view transportation.gold.fact_trips_surat as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'GJ01'
);