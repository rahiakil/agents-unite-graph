MATCH (t:Ticker)
OPTIONAL MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t)
RETURN count(DISTINCT t.symbol) AS tickers,
       count(s) AS sentiment_edges
