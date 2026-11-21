MATCH (t:Ticker)-[e:EXPOSED_TO_THEME]->(th:Theme)
WHERE e.day = $day AND e.synthetic = false
OPTIONAL MATCH (t)-[:IN_SECTOR]->(sec:Sector)
RETURN coalesce(sec.name, 'Unclassified') AS sector,
       th.label AS theme,
       th.name AS theme_id,
       count(DISTINCT t.symbol) AS tickers,
       sum(e.weight) AS headline_hits
ORDER BY headline_hits DESC
