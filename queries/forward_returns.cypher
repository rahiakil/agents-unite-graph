MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
WHERE s.use_in_analysis = true AND (s.fwd_1d IS NOT NULL OR s.fwd_5d IS NOT NULL)
RETURN t.symbol AS ticker,
       c.username AS contributor,
       s.day AS day,
       s.cohort AS cohort,
       s.provisional AS provisional,
       s.score AS score,
       s.fwd_1d AS fwd_1d,
       s.fwd_1d_date AS fwd_1d_date,
       s.fwd_5d AS fwd_5d,
       s.fwd_5d_date AS fwd_5d_date
ORDER BY s.day, t.symbol
