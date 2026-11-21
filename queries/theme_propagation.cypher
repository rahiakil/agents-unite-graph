MATCH (a:Ticker)-[e1:EXPOSED_TO_THEME]->(th:Theme)
MATCH (b:Ticker)-[e2:EXPOSED_TO_THEME]->(th)
MATCH (a)-[:IN_SECTOR]->(sa:Sector)
MATCH (b)-[:IN_SECTOR]->(sb:Sector)
WHERE e1.synthetic = false
  AND e2.synthetic = false
  AND sa.name <> sb.name
  AND e2.day > e1.day
RETURN sa.name AS from_sector,
       sb.name AS to_sector,
       th.label AS theme,
       e1.day AS first_day,
       e2.day AS later_day,
       a.symbol AS from_ticker,
       b.symbol AS to_ticker
