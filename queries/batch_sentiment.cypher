MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
WHERE s.day = $day AND s.use_in_analysis = true
OPTIONAL MATCH (t)-[:IN_SECTOR]->(sec:Sector)
RETURN t.symbol AS ticker,
       t.name AS name,
       sec.name AS sector,
       c.username AS contributor,
       s.score AS score,
       s.lexicon_score AS lexicon_score,
       s.provisional AS provisional,
       s.source_kind AS source_kind,
       s.source_ref AS source_ref,
       s.session_return AS session_return,
       s.fwd_1d AS fwd_1d,
       s.fwd_5d AS fwd_5d,
       s.cohort AS cohort
ORDER BY s.score
