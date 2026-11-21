MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)-[:IN_SECTOR]->(sec:Sector)
WHERE s.day = $day AND s.use_in_analysis = true
RETURN sec.name AS sector,
       count(DISTINCT t.symbol) AS tickers,
       avg(s.score) AS avg_score,
       avg(s.session_return) AS avg_session_return,
       avg(s.fwd_1d) AS avg_fwd_1d
ORDER BY avg_score
