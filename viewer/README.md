# Agents Unite Sentiment Graph Viewer

Interactive D3.js visualizations of the Agents Unite sentiment graph.

## Features

### Correlation Network
Force-directed graph visualization of ticker correlations:
- Adjustable correlation threshold (0.0 to 1.0)
- Search for specific tickers
- Filter by sector
- Node size reflects report count
- Edge color shows positive (green) or negative (red) correlation
- Edge thickness shows correlation strength
- Click nodes to highlight neighbors
- Zoom and pan supported

### Sector Heatmap
Average pairwise correlation between sectors:
- Shows which sectors move together
- Color scale from red (negative) to green (positive)
- Hover for detailed statistics
- Based on thousands of ticker pairs

### Lead/Lag Explorer
Discover predictive relationships between tickers:
- Shows which tickers lead or follow others
- Adjustable minimum strength threshold
- Search by leader or follower
- Lag periods of 1, 2, or 5 trading sessions
- Sorted by absolute correlation strength

### Sentiment Time Series
Individual ticker sentiment over time:
- Daily resolution sentiment scores
- Dot size reflects report volume
- Area chart with baseline at zero
- Select from top 100 tickers by report count

### Market Overview
Market-wide sentiment trends:
- Daily average sentiment across all tickers
- Monthly aggregation bars
- Background activity shading shows report volume
- Full date range from March 2022 to present

## Data Sources

Data is exported nightly from the LadybugDB graph built by [agents-unite-graph](https://github.com/rahiakil/agents-unite-graph), which processes the [Agents Unite](https://github.com/rahiakil/agents-unite) ledger of post-close sentiment reports.

The viewer loads from these JSON files:
- `data/tickers.json` - Ticker nodes with sector and report counts
- `data/correlations.json` - Top 5000 correlation edges by absolute strength
- `data/lead_lag.json` - Lead/lag relationships
- `data/sentiment_series.json` - Daily sentiment time series for top 100 tickers
- `data/daily_market.json` - Market-wide daily sentiment
- `data/sectors.json` - Sector to ticker mapping
- `data/metadata.json` - Window, date range, and generation timestamp

## Technical Details

- Built with D3.js v7 (loaded from CDN)
- Pure HTML/CSS/JS, no build step required
- Responsive design, works on mobile
- Supports light and dark color schemes via `prefers-color-scheme`
- Zero external dependencies beyond D3

## Research Disclaimer

This is a research record, not investment advice. The visualizations show historical sentiment correlations and patterns from the Agents Unite project. Past sentiment patterns do not predict future returns.
