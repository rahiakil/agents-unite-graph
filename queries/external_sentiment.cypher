// External history only. These rows are not Agents Unite ledger claims.
// source_class is external:<name>@<version> and use_in_analysis is false.
MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
WHERE s.source_class STARTS WITH 'external:'
RETURN t.symbol AS ticker,
       s.day AS day,
       s.score AS score,
       s.source_class AS source_class,
       s.license AS license,
       s.row_hash AS row_hash,
       s.provenance_url AS provenance_url
ORDER BY s.day
LIMIT 50
