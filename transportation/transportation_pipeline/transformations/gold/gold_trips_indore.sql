create or replace view transportation.gold.fact_trips_indore as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'MP01'
);