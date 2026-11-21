MATCH (a:Ticker)-[m:CO_MENTIONED]->(b:Ticker)
WHERE m.day = $day
RETURN a.symbol AS left,
       b.symbol AS right,
       m.evidence AS evidence,
       m.directed AS directed,
       m.detail AS detail
ORDER BY m.evidence, a.symbol, b.symbol
