create or replace view transportation.gold.fact_trips_coimbatore as 
(
  select * from transportation.gold.fact_trips
  where city_id = 'TN01'
);