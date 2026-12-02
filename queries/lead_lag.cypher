MATCH (a:Ticker)-[l:LEADS]->(b:Ticker)
RETURN a.symbol AS leader,
       b.symbol AS follower,
       l.lag AS lag,
       l.strength AS strength,
       l.n AS n,
       l.window AS window
ORDER BY abs(l.strength) DESC
LIMIT 15
