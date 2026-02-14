create or replace view transportation.gold.fact_trips_jaipur as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'RJ01'
);