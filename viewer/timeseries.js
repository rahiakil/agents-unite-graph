let tsFull = [];
let tsTicker = '';

function initTimeSeries() {
    const tickerSelect = document.getElementById('ticker-select');
    const names = seriesNames();
    names.forEach(ticker => {
        const option = document.createElement('option');
        option.value = ticker;
        option.textContent = ticker;
        tickerSelect.appendChild(option);
    });
    tickerSelect.addEventListener('change', () => updateTimeSeries());
    if (names.length) {
        tickerSelect.value = names[0];
        updateTimeSeries();
    }
}

function seriesNames() {
    if (appData.seriesIndex && appData.seriesIndex.length) {
        return appData.seriesIndex.map(d => d.symbol);
    }
    return Object.keys(appData.sentimentSeries || {}).sort();
}

async function updateTimeSeries() {
    const ticker = document.getElementById('ticker-select').value;
    const svg = d3.select('#timeseries-svg');
    if (!ticker) {
        svg.selectAll('*').remove();
        return;
    }

    let points = appData.sentimentSeries[ticker];
    if (!points) {
        try {
            const res = await fetch(`data/series/${encodeURIComponent(ticker)}.json`);
            if (!res.ok) throw new Error(`HTTP ${res.status}`);
            points = await res.json();
            appData.sentimentSeries[ticker] = points;
        } catch (err) {
            document.getElementById('timeseries-info').innerHTML = `
                <h3>${ticker}</h3>
                <p class="help-text">Could not load the series for this ticker.</p>
            `;
            return;
        }
    }

    tsTicker = ticker;
    tsFull = points.map(d => ({
        date: new Date(d.date),
        avg_score: d.avg_score,
        count: d.count
    })).sort((a, b) => a.date - b.date);

    tsFull.forEach((d, i) => {
        const start = Math.max(0, i - 6);
        let sum = 0;
        for (let k = start; k <= i; k++) sum += tsFull[k].avg_score;
        d.rolling = sum / (i - start + 1);
    });

    renderTimeSeries(null);
}

function renderTimeSeries(domain) {
    const svg = d3.select('#timeseries-svg');
    svg.selectAll('*').remove();
    const data = domain
        ? tsFull.filter(d => d.date >= domain[0] && d.date <= domain[1])
        : tsFull;
    const extraRaw = window.externalHistory ? window.externalHistory.series(tsTicker) : [];
    const extra = extraRaw.map(d => ({
        date: new Date(d.date),
        avg_score: d.avg_score,
        count: d.count
    })).filter(d => !domain || (d.date >= domain[0] && d.date <= domain[1]))
        .sort((a, b) => a.date - b.date);
    if (data.length < 2 && extra.length < 2) return;

    const width = svg.node().clientWidth || 1000;
    const height = 460;
    svg.attr('height', height);
    const margin = { top: 40, right: 24, bottom: 56, left: 56 };
    const chartWidth = width - margin.left - margin.right;
    const chartHeight = height - margin.top - margin.bottom;
    const g = svg.append('g').attr('transform', `translate(${margin.left},${margin.top})`);

    const xSource = data.length ? data.concat(extra) : extra;
    const xScale = d3.scaleTime().domain(d3.extent(xSource, d => d.date)).range([0, chartWidth]);
    let lo = data.length
        ? Math.min(d3.min(data, d => d.avg_score), d3.min(data, d => d.rolling))
        : d3.min(extra, d => d.avg_score);
    let hi = data.length
        ? Math.max(d3.max(data, d => d.avg_score), d3.max(data, d => d.rolling))
        : d3.max(extra, d => d.avg_score);
    if (extra.length) {
        lo = Math.min(lo, d3.min(extra, d => d.avg_score));
        hi = Math.max(hi, d3.max(extra, d => d.avg_score));
    }
    const pad = Math.max(0.02, (hi - lo) * 0.12);
    const yScale = d3.scaleLinear().domain([lo - pad, hi + pad]).nice().range([chartHeight, 0]);

    g.append('g').attr('class', 'grid')
        .call(d3.axisLeft(yScale).ticks(5).tickSize(-chartWidth).tickFormat(''));

    if (yScale.domain()[0] < 0 && yScale.domain()[1] > 0) {
        g.append('line')
            .attr('x1', 0).attr('x2', chartWidth)
            .attr('y1', yScale(0)).attr('y2', yScale(0))
            .attr('stroke', 'var(--border)').attr('stroke-dasharray', '4');
    }

    if (data.length >= 2) {
    g.append('path')
        .datum(data)
        .attr('fill', 'var(--accent-blue)')
        .attr('opacity', 0.2)
        .attr('d', d3.area().x(d => xScale(d.date)).y0(yScale(0)).y1(d => yScale(d.avg_score)));

    g.append('path')
        .datum(data)
        .attr('fill', 'none')
        .attr('stroke', 'var(--accent-blue)')
        .attr('stroke-width', 1)
        .attr('opacity', 0.5)
        .attr('d', d3.line().x(d => xScale(d.date)).y(d => yScale(d.avg_score)));

    g.append('path')
        .datum(data)
        .attr('fill', 'none')
        .attr('stroke', 'var(--accent-orange)')
        .attr('stroke-width', 2.2)
        .attr('d', d3.line().x(d => xScale(d.date)).y(d => yScale(d.rolling)));
    }

    if (extra.length >= 2) {
        g.append('path')
            .datum(extra)
            .attr('fill', 'none')
            .attr('stroke', 'var(--accent-green)')
            .attr('stroke-width', 2)
            .attr('stroke-dasharray', '5 3')
            .attr('d', d3.line().x(d => xScale(d.date)).y(d => yScale(d.avg_score)));
    }

    g.selectAll('circle')
        .data(data.filter(d => d.count >= 2))
        .join('circle')
        .attr('cx', d => xScale(d.date))
        .attr('cy', d => yScale(d.avg_score))
        .attr('r', 2.5)
        .attr('fill', 'var(--accent-blue)')
        .append('title')
        .text(d => `${d.date.toISOString().slice(0, 10)}: ${d.avg_score.toFixed(3)} (${d.count} reports)`);

    g.append('g').attr('class', 'axis').call(d3.axisLeft(yScale).ticks(5));
    g.append('g').attr('class', 'axis')
        .attr('transform', `translate(0,${chartHeight})`)
        .call(d3.axisBottom(xScale).ticks(8));

    g.append('text')
        .attr('x', chartWidth / 2).attr('y', -16)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-weight', '600')
        .text(`${tsTicker} daily sentiment`);

    if (!domain) {
        const brush = d3.brushX()
            .extent([[0, 0], [chartWidth, chartHeight]])
            .on('end', (event) => {
                if (!event.selection) return;
                const next = event.selection.map(xScale.invert);
                if (tsFull.filter(d => d.date >= next[0] && d.date <= next[1]).length >= 5) {
                    renderTimeSeries(next);
                }
            });
        g.append('g').attr('class', 'brush').call(brush);
    }

    const info = appData.tickers.find(t => t.symbol === tsTicker);
    document.getElementById('timeseries-info').innerHTML = `
        <h3>${tsTicker}${info && info.name ? ' (' + info.name + ')' : ''}</h3>
        <div class="stats-row">
            <span class="metric"><strong>Sector:</strong> ${info && info.sector ? info.sector : 'n/a'}</span>
            <span class="metric"><strong>Days:</strong> ${data.length}</span>
            <span class="metric"><strong>Mean:</strong> ${data.length ? d3.mean(data, d => d.avg_score).toFixed(3) : 'n/a'}</span>
        </div>
        <p class="help-text">
            Blue is the daily average score. Orange is a 7-day mean. Dots mark days with at least two reports.
            ${extra.length ? 'The green dashed line is external history (monthly mean). It is not an Agents Unite ledger claim.' : ''}
            Drag to zoom. ${domain ? '<button type="button" id="ts-reset">Reset zoom</button>' : ''}
        </p>
    `;
    const reset = document.getElementById('ts-reset');
    if (reset) reset.addEventListener('click', () => renderTimeSeries(null));
}
