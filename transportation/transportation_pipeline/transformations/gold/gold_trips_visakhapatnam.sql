create or replace view transportation.gold.fact_trips_visakhapatnam as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'AP01'
);