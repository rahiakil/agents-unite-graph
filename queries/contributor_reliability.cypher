MATCH (c:Contributor)-[s:HAS_SENTIMENT]->(t:Ticker)
MATCH (r:Report {report_id: s.report_id})
WHERE s.use_in_analysis = true
  AND r.fwd_1d IS NOT NULL
  AND abs(s.score) >= 0.2
RETURN c.username AS contributor,
       s.cohort AS cohort,
       s.provisional AS provisional,
       count(*) AS calls,
       sum(CASE WHEN s.score * r.fwd_1d > 0 THEN 1 ELSE 0 END) AS sign_aligned_1d,
       avg(r.fwd_1d) AS avg_fwd_1d,
       avg(s.score) AS avg_score
ORDER BY contributor, cohort
