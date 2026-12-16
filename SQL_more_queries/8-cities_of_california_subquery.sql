-- Lists all the cities of California found in the database hbtn_0d_usa
-- Selects id and name of cities matching California's state_id via subquery
SELECT id, name FROM cities
WHERE state_id = (
    SELECT id FROM states
    WHERE name = 'California'
)
ORDER BY id ASC;
