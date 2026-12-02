// One row per ticker, theme, and session. The report counts cross-sector
// pairs from these rows. Joining the exposures to each other does not finish
// once most ticker-days carry a theme.
MATCH (t:Ticker)-[e:EXPOSED_TO_THEME]->(th:Theme)
MATCH (t)-[:IN_SECTOR]->(s:Sector)
WHERE e.synthetic = false
RETURN s.name AS sector,
       th.label AS theme,
       e.day AS day,
       t.symbol AS ticker
