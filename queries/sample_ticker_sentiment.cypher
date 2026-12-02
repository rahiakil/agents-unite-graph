MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
MATCH (r:Report {report_id: s.report_id})
WHERE t.symbol = 'NVDA' AND s.synthetic = false
RETURN t.symbol AS ticker, c.username AS contributor, s.score AS score, s.day AS day, r.fwd_1d AS fwd_1d
ORDER BY s.day
