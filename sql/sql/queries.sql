-- Total records
SELECT COUNT(*) FROM nav_history;

-- Average NAV by Fund
SELECT fund_name,
AVG(nav) AS avg_nav
FROM nav_history
GROUP BY fund_name;

-- Highest NAV by Fund
SELECT fund_name,
MAX(nav) AS max_nav
FROM nav_history
GROUP BY fund_name;

-- Lowest NAV by Fund
SELECT fund_name,
MIN(nav) AS min_nav
FROM nav_history
GROUP BY fund_name;

-- Latest NAV by Fund
SELECT fund_name,
MAX(date) AS latest_date
FROM nav_history
GROUP BY fund_name;

-- Number of records per fund
SELECT fund_name,
COUNT(*) AS records
FROM nav_history
GROUP BY fund_name;

-- Top 3 funds by average NAV
SELECT fund_name,
AVG(nav) AS avg_nav
FROM nav_history
GROUP BY fund_name
ORDER BY avg_nav DESC
LIMIT 3;

-- Top 3 funds by max NAV
SELECT fund_name,
MAX(nav) AS max_nav
FROM nav_history
GROUP BY fund_name
ORDER BY max_nav DESC
LIMIT 3;

-- Earliest NAV date
SELECT MIN(date)
FROM nav_history;

-- Latest NAV date
SELECT MAX(date)
FROM nav_history;
