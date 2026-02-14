create or replace view transportation.gold.fact_trips_mysore as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'KA01'
);