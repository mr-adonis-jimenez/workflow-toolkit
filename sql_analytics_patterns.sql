-- Rolling 7-day average
SELECT
  date,
  AVG(metric) OVER (
    ORDER BY date
    ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
  ) AS rolling_avg
FROM metrics;

-- Index-friendly filter
SELECT *
FROM orders
WHERE created_at >= CURRENT_DATE - INTERVAL '30 days';
