MATCH (t:Ticker)-[m:IN_CLUSTER]->(c:Cluster)
RETURN c.cluster_id AS cluster_id,
       c.size AS size,
       c.window AS window,
       c.threshold AS threshold,
       t.symbol AS ticker,
       t.asset_type AS asset_type
ORDER BY c.size DESC, c.cluster_id, t.symbol
