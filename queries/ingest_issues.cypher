MATCH (i:IngestIssue)
RETURN i.kind AS kind, i.target AS target, i.message AS message, i.source AS source
ORDER BY i.kind, i.target
