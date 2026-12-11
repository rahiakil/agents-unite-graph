let appData = {
    tickers: [],
    correlations: [],
    leadLag: [],
    sentimentSeries: {},
    dailyMarket: [],
    sectors: {},
    metadata: {}
};

async function loadData() {
    try {
        const [tickers, correlations, leadLag, dailyMarket, sectors, metadata, seriesIndex] = await Promise.all([
            fetch('data/tickers.json').then(r => r.json()),
            fetch('data/correlations.json').then(r => r.json()),
            fetch('data/lead_lag.json').then(r => r.json()),
            fetch('data/daily_market.json').then(r => r.json()),
            fetch('data/sectors.json').then(r => r.json()),
            fetch('data/metadata.json').then(r => r.json()),
            fetch('data/series_index.json').then(r => r.ok ? r.json() : [])
        ]);

        appData = {
            tickers,
            correlations,
            leadLag,
            sentimentSeries: {},
            seriesIndex,
            dailyMarket,
            sectors,
            metadata
        };

        const metadataEl = document.getElementById('metadata');
        if (metadata.date_range && metadata.date_range.start && metadata.date_range.end) {
            metadataEl.textContent = `Data from ${metadata.date_range.start} to ${metadata.date_range.end}. 
                Window: ${metadata.window || 'N/A'}. Generated: ${metadata.generated_at || 'N/A'}.`;
        }

        populateStatsStrip();
        populateSectorFilter();
        initializeViews();
    } catch (error) {
        console.error('Failed to load data:', error);
        document.querySelector('main').innerHTML = `
            <div style="text-align: center; padding: 2rem;">
                <h2>Failed to load data</h2>
                <p>Please ensure the data files are available in the data/ directory.</p>
                <p style="color: var(--text-secondary); font-size: 0.875rem;">${error.message}</p>
            </div>
        `;
    }
}

function populateStatsStrip() {
    const strip = document.getElementById('stats-strip');
    const totalReports = appData.metadata.report_count
        || appData.dailyMarket.reduce((sum, d) => sum + d.report_count, 0);
    const totalTickers = appData.metadata.ticker_count || appData.tickers.length;
    const dateRange = appData.metadata.date_range;
    const lastUpdated = appData.metadata.generated_at;
    
    strip.innerHTML = `
        <div class="stat-box">
            <div class="stat-value">${totalReports.toLocaleString()}</div>
            <div class="stat-label">Reports</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">${totalTickers}</div>
            <div class="stat-label">Tickers</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">${dateRange.start || 'N/A'}</div>
            <div class="stat-label">From</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">${dateRange.end || 'N/A'}</div>
            <div class="stat-label">To</div>
        </div>
        <div class="stat-box">
            <div class="stat-value">${lastUpdated || 'N/A'}</div>
            <div class="stat-label">Updated</div>
        </div>
    `;
}

function populateSectorFilter() {
    const sectorFilter = document.getElementById('sector-filter');
    const sectors = Object.keys(appData.sectors).sort();
    
    sectors.forEach(sector => {
        const option = document.createElement('option');
        option.value = sector;
        option.textContent = sector;
        sectorFilter.appendChild(option);
    });
}

function initializeViews() {
    initNetwork(appData);
    initHeatmap(appData);
    initChord();
    initLeadLag(appData);
    initTimeSeries(appData);
    initMarket(appData);
}

function setupNavigation() {
    const navButtons = document.querySelectorAll('.nav-btn');
    const views = document.querySelectorAll('.view');

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetView = btn.dataset.view;
            
            navButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            
            views.forEach(v => v.classList.remove('active'));
            document.getElementById(`${targetView}-view`).classList.add('active');
            
            if (targetView === 'network') {
                updateNetwork();
            } else if (targetView === 'heatmap') {
                updateHeatmap();
            } else if (targetView === 'chord') {
                updateChord();
            } else if (targetView === 'leadlag') {
                updateLeadLag();
            } else if (targetView === 'timeseries') {
                updateTimeSeries();
            } else if (targetView === 'market') {
                updateMarket();
            } else if (targetView === 'backtest') {
                updateBacktest();
            } else if (targetView === 'landscape') {
                if (typeof updateLandscape === 'function') updateLandscape();
                else show3dFallback('landscape-fallback', 'The 3D landscape did not load. The D3 charts on the Backtest tab are unchanged.');
            } else if (targetView === 'graph3d') {
                if (typeof updateGraph3d === 'function') updateGraph3d();
                else show3dFallback('graph3d-fallback', 'The 3D market graph did not load. The D3 network tab is unchanged.');
            }
        });
    });
}

function show3dFallback(id, message) {
    const node = document.getElementById(id);
    if (!node) return;
    node.hidden = false;
    node.textContent = message;
    const canvas = node.parentElement && node.parentElement.querySelector('canvas');
    if (canvas) canvas.hidden = true;
}

function getSectorColor(sector) {
    const colors = {
        'Information Technology': '#58a6ff',
        'Financials': '#3fb950',
        'Health Care': '#f85149',
        'Consumer Discretionary': '#d29922',
        'Industrials': '#a371f7',
        'Consumer Staples': '#f778ba',
        'Energy': '#ea6045',
        'Materials': '#79c0ff',
        'Real Estate': '#56d364',
        'Communication Services': '#d2a8ff',
        'Utilities': '#ffa657',
        'benchmark': '#8b949e'
    };
    return colors[sector] || '#6e7681';
}

setupNavigation();
loadData();
