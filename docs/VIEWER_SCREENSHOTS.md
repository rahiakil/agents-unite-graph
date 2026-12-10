# Web Viewer Screenshots

This document describes what each view of the interactive sentiment graph viewer looks like. Screenshots will be added after the first deployment.

## Correlation Network View

**What you'll see:**
- Hundreds of colored circles (nodes) representing tickers, sized by report count
- Lines (edges) connecting correlated tickers, colored green (positive) or red (negative)
- Node colors correspond to sectors (blue for tech, green for financials, etc.)
- Large, labeled nodes for major tickers with many reports (e.g., AAPL, MSFT, TSLA)
- Interactive controls at top: correlation threshold slider, ticker search box, sector dropdown

**Interactions:**
- Drag the canvas to pan around the network
- Scroll to zoom in/out
- Click a node to highlight it and its neighbors
- Adjust the threshold slider to show stronger or weaker correlations
- Type a ticker in the search box to focus on its connections
- Select a sector to filter to only tickers in that sector

**Info panel below shows:**
- Number of nodes and edges currently displayed
- Selected ticker's details when clicked
- List of connected tickers

## Sector Heatmap View

**What you'll see:**
- A grid/matrix with sector names on both axes
- Cells colored from red (negative correlation) to green (positive correlation)
- Diagonal cells (sector vs itself) show strong positive correlation
- Off-diagonal cells show inter-sector relationships

**Interactions:**
- Hover over any cell to see the exact average correlation and number of pairs
- Color legend at top shows the scale (-0.5 to +0.5)

**Info panel shows:**
- Explanation of what the heatmap represents
- When hovering: sector pair details

## Lead/Lag Explorer View

**What you'll see:**
- Horizontal bar chart with leader tickers on the left, follower tickers on the right
- Bars extend right, showing correlation strength
- Bar color indicates positive (green) or negative (red) correlation
- Lag period (1d, 2d, or 5d) shown next to follower ticker

**Interactions:**
- Adjust minimum strength slider to filter to stronger relationships only
- Type a ticker in the search box to find where it appears as leader or follower
- Hover over a bar to see detailed statistics

**Info panel shows:**
- Number of relationships displayed (up to 100)
- When hovering: leader, follower, lag, strength, observation count

## Sentiment Time Series View

**What you'll see:**
- Line chart with date on x-axis, sentiment score on y-axis
- Blue area fill under the line
- Horizontal zero line (baseline)
- Dots at each data point, sized by number of reports that day
- Ticker selector dropdown at top

**Interactions:**
- Select a different ticker from the dropdown to load its time series
- Hover over dots to see exact date, sentiment, and report count

**Info panel shows:**
- Ticker name and sector
- Total report count across all time
- Average sentiment score
- Number of days with data

## Market Overview View

**What you'll see:**
- Line chart showing daily market-wide average sentiment
- Light background shading showing daily report volume (darker = more reports)
- Monthly bars overlaid, colored green (positive) or red (negative) for average sentiment
- Date range from March 2022 to present on x-axis
- Sentiment scale on left y-axis, report count on right y-axis

**Interactions:**
- Hover over monthly bars to see that month's statistics
- Full timeline is visible, showing market sentiment evolution

**Info panel shows:**
- Date range
- Total report count across all time
- Average daily report count
- Overall average sentiment
- When hovering: monthly statistics

## Common UI Elements

All views share:
- **Dark theme by default**, switches to light theme if OS prefers light
- **Top navigation bar** with 5 buttons to switch between views
- **Header** with title, subtitle, and research disclaimer
- **Controls section** with filters and options specific to each view
- **SVG visualization area** (the main chart)
- **Info panel** below the visualization with context and details
- **Footer** with links to source repositories and generation metadata

## Responsive Design

On mobile devices:
- Navigation buttons stack or scroll horizontally
- Controls wrap to multiple rows
- Charts resize to fit screen width
- Touch-friendly: tap nodes, swipe to pan, pinch to zoom
- Text remains readable at smaller sizes

## Color Scheme

**Dark theme** (default):
- Background: dark gray (#0d1117)
- Text: light gray (#c9d1d9)
- Accents: blue (#58a6ff), green (#3fb950), red (#f85149), orange (#d29922)
- Borders: medium gray (#30363d)

**Light theme** (when OS prefers):
- Background: white (#ffffff)
- Text: dark gray (#24292f)
- Accents: darker blue, green, red, orange
- Borders: light gray (#d0d7de)

Both themes maintain good contrast ratios for accessibility.
