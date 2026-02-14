create or replace view transportation.gold.fact_trips_kochi as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'KL01'
);