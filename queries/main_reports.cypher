MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
MATCH (r:Report {report_id: s.report_id})
WHERE s.cohort = 'main' AND s.use_in_analysis = true
OPTIONAL MATCH (t)-[:IN_SECTOR]->(sec:Sector)
RETURN t.symbol AS ticker,
       sec.name AS sector,
       c.username AS contributor,
       s.day AS day,
       s.score AS score,
       r.session_return AS session_return,
       r.fwd_1d AS fwd_1d,
       r.fwd_5d AS fwd_5d,
       s.provisional AS provisional
ORDER BY s.day, t.symbol
