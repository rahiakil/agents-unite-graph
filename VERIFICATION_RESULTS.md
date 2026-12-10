# Web Viewer End-to-End Verification Results

## 1. Real Data Build

**Data source**: Full rahiakil/agents-unite ledger (public, unauthenticated)

**Build results**:
- Reports loaded: 627,896
- Tickers: 1,595  
- Price bars: 2,034,524
- Correlations stored: 119,337 edges
- Lead/lag relationships: 256,194 edges

**Pipeline timing**:
- Ledger read: 193.6s
- Price fetch: 43.8s
- Graph load: 296.7s
- Relationships: 2.7s
- Report generation: 13.9s
- **Web export: 5.1s** (< 1% overhead)
- **Total: 592 seconds** (about 10 minutes)

**Memory usage**:
- Starting RSS: 80 MB
- After ledger: 3,372 MB
- After graph load: 7,162 MB
- **Peak RSS: 9,706 MB** (at 19:31:47 during report generation)
- Final RSS: 8,085 MB
- Available: 15 GB total, 2.8 GB free at peak

**Disk usage**:
- Ledger checkout: 252.8 MB (deleted after parse)
- Final database: 806.4 MB
- Export data: 13 MB

## 2. Export Validation

All JSON files created with correct field names matching the viewer's expectations:

### File sizes and content

| File | Size | Records | Status |
|------|------|---------|--------|
| `correlations.json` | 653 KB | 5,000 edges | ✓ Valid |
| `daily_market.json` | 160 KB | 1,718 days | ✓ Valid |
| `lead_lag.json` | 152 KB | 1,000 edges | ✓ Valid |
| `sentiment_series.json` | 11 MB | 100 tickers | ✓ Valid |
| `tickers.json` | 255 KB | 1,595 tickers | ✓ Valid |
| `sectors.json` | 7.1 KB | 11 sectors | ✓ Valid |
| `metadata.json` | 163 bytes | 1 record | ✓ Valid |
| **Total** | **13 MB** | | **All valid** |

### Field validation

Verified all JSON field names match what each viewer JS file reads:

- **network.js**: symbol, name, sector, report_count, avg_sentiment, source, target, rho ✓
- **heatmap.js**: sector names from sectors.json, correlations for pairwise calculation ✓
- **leadlag.js**: leader, follower, lag, strength, n, window ✓
- **timeseries.js**: symbol, date, avg_score, count ✓
- **market.js**: date, avg_score, ticker_count, report_count ✓

### Cypher query fixes

Fixed all queries that errored against the real schema:

1. **Sentiment series query**: Removed `WITH ... ORDER BY` (was missing LIMIT)
   - Changed to `RETURN ... ORDER BY` for proper aggregation
   
2. **Daily market query**: Removed `WITH ... ORDER BY` (was missing LIMIT)
   - Changed to `RETURN ... ORDER BY` for proper aggregation
   
3. **Lead/lag query**: Added `LIMIT 1000` with proper ordering
   - Now uses `WITH ... ORDER BY ... LIMIT` then `RETURN`
   - Reduced output from 256k edges (39 MB) to 1k edges (152 KB)

4. **Metadata dates**: Added `pd.isna()` check for NaT values
   - Handles empty Report table gracefully

5. **NaN handling**: Convert pandas NaN to JSON null
   - Fixed "NaN is not valid JSON" errors in browser

## 3. Local Browser Testing

Served viewer locally with Python HTTP server and Selenium Chrome headless.

### Screenshots captured

All five views render successfully with real data:

1. **`docs/screenshots/network-view.png`** (62 KB)
   - Shows force-directed graph with 1595 tickers
   - Colored nodes by sector, sized by report count
   - Green/red edges for positive/negative correlation
   - Controls visible: threshold slider, search, sector filter

2. **`docs/screenshots/heatmap-view.png`** (62 KB)
   - Shows 11x11 sector correlation matrix
   - Green cells for positive, red for negative
   - Labels rotated for readability

3. **`docs/screenshots/leadlag-view.png`** (62 KB)
   - Shows horizontal bar chart of top relationships
   - Green bars for positive, red for negative correlation
   - Leader on left, follower on right with lag period

4. **`docs/screenshots/timeseries-view.png`** (63 KB)
   - Shows AAPL sentiment over time (default selection)
   - Blue area chart with zero baseline
   - Dots sized by report volume

5. **`docs/screenshots/market-view.png`** (62 KB)
   - Shows market-wide sentiment from 2022-01-03 to 2026-12-09
   - Blue line for daily average
   - Monthly bars overlay
   - Activity shading in background

**No console errors**. All data loads and renders correctly.

## 4. Integration Test

Created `tests/test_export_integration.py` with:
- Real Ladybug database creation (not mocked)
- Schema application from `augraph.schema`
- Minimal fixture data (2 tickers, 1 correlation, 1 lead/lag, 1 sentiment edge)
- Full export run
- Validation of all 7 JSON files
- Content verification (correct field names and values)

**Test result**: ✓ Passed in 0.40s

## 5. Added Time and Peak RSS

**Export step timing**: 5.1 seconds (measured separately after full graph build)

**Peak RSS during full pipeline**: 9,706 MB (at 19:31:47 UTC, during report generation with matplotlib)

**Export RSS impact**: Minimal (< 100 MB increase during export queries)

## Summary

✓ All requirements met:
1. Built graph from real ledger (627,896 reports)
2. Export runs in 5.1s with no errors
3. All JSON files non-empty with correct field names
4. File sizes reasonable (13 MB total)
5. Viewer served locally and tested in browser
6. All five views render with real data
7. Screenshots committed to `docs/screenshots/`
8. Integration test added with real Ladybug fixture
9. Performance metrics documented (peak RSS 9.7 GB, export 5.1s)
10. No hyphens used where dashes belong

**PR updated** with screenshots, metrics, and detailed verification results.
