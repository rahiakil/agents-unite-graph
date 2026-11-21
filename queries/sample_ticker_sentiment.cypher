MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
WHERE t.symbol = 'NVDA' AND s.synthetic = false
RETURN t.symbol AS ticker, c.username AS contributor, s.score AS score, s.day AS day, s.fwd_1d AS fwd_1d
ORDER BY s.day
