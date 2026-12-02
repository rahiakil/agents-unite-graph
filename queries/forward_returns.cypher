MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
MATCH (r:Report {report_id: s.report_id})
WHERE s.use_in_analysis = true AND (r.fwd_1d IS NOT NULL OR r.fwd_5d IS NOT NULL)
RETURN t.symbol AS ticker,
       c.username AS contributor,
       s.day AS day,
       s.cohort AS cohort,
       s.provisional AS provisional,
       s.score AS score,
       r.fwd_1d AS fwd_1d,
       r.fwd_1d_date AS fwd_1d_date,
       r.fwd_5d AS fwd_5d,
       r.fwd_5d_date AS fwd_5d_date
ORDER BY s.day, t.symbol
