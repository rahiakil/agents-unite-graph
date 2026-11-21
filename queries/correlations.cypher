MATCH (a:Ticker)-[c:CORRELATED_WITH]->(b:Ticker)
RETURN a.symbol AS left_symbol,
       b.symbol AS right_symbol,
       c.rho AS rho,
       c.n AS n,
       c.window AS window,
       c.method AS method
ORDER BY c.rho DESC
