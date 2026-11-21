MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
WHERE s.cohort = 'batch' AND s.use_in_analysis = true
RETURN max(s.day) AS day
