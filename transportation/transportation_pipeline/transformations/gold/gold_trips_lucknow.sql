create or replace view transportation.gold.fact_trips_lacknow as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'UP01'
);