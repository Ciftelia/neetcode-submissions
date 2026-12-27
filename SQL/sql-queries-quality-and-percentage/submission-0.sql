-- Write your query below
select query_name,
ROUND(AVG(rating::numeric/position),2) as quality,
ROUND(100.0 * count(*) filter (where rating < 3) / count(*), 2) as poor_query_percentage
from queries
group by query_name