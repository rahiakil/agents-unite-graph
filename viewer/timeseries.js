function initTimeSeries(data) {
    const tickerSelect = document.getElementById('ticker-select');
    
    const tickers = Object.keys(appData.sentimentSeries).sort();
    tickers.forEach(ticker => {
        const option = document.createElement('option');
        option.value = ticker;
        option.textContent = ticker;
        tickerSelect.appendChild(option);
    });
    
    tickerSelect.addEventListener('change', updateTimeSeries);
    
    if (tickers.length > 0) {
        tickerSelect.value = tickers[0];
        updateTimeSeries();
    }
}

function updateTimeSeries() {
    const ticker = document.getElementById('ticker-select').value;
    
    if (!ticker || !appData.sentimentSeries[ticker]) {
        const svg = d3.select('#timeseries-svg');
        svg.selectAll('*').remove();
        svg.attr('height', 200)
            .append('text')
            .attr('x', '50%')
            .attr('y', '50%')
            .attr('text-anchor', 'middle')
            .attr('fill', 'var(--text-secondary)')
            .text('Select a ticker to view its sentiment time series');
        return;
    }
    
    const data = appData.sentimentSeries[ticker].map(d => ({
        date: new Date(d.date),
        avg_score: d.avg_score,
        count: d.count
    }));
    
    renderTimeSeries(ticker, data);
}

function renderTimeSeries(ticker, data) {
    const svg = d3.select('#timeseries-svg');
    svg.selectAll('*').remove();
    
    const width = svg.node().clientWidth || 1000;
    const height = 500;
    svg.attr('height', height);
    
    const margin = { top: 50, right: 100, bottom: 70, left: 70 };
    const chartWidth = width - margin.left - margin.right;
    const chartHeight = height - margin.top - margin.bottom;
    
    const g = svg.append('g')
        .attr('transform', `translate(${margin.left},${margin.top})`);
    
    const xScale = d3.scaleTime()
        .domain(d3.extent(data, d => d.date))
        .range([0, chartWidth]);
    
    const yScale = d3.scaleLinear()
        .domain([
            Math.min(-1, d3.min(data, d => d.avg_score)),
            Math.max(1, d3.max(data, d => d.avg_score))
        ])
        .range([chartHeight, 0]);
    
    const yScaleCount = d3.scaleLinear()
        .domain([0, d3.max(data, d => d.count)])
        .range([chartHeight, 0]);
    
    g.append('g')
        .attr('class', 'grid')
        .attr('transform', `translate(0, ${chartHeight})`)
        .call(d3.axisBottom(xScale).tickSize(-chartHeight).tickFormat(''));
    
    g.append('g')
        .attr('class', 'grid')
        .call(d3.axisLeft(yScale).tickSize(-chartWidth).tickFormat(''));
    
    g.append('line')
        .attr('x1', 0)
        .attr('x2', chartWidth)
        .attr('y1', yScale(0))
        .attr('y2', yScale(0))
        .attr('stroke', 'var(--border)')
        .attr('stroke-width', 2)
        .attr('stroke-dasharray', '4');
    
    const area = d3.area()
        .x(d => xScale(d.date))
        .y0(yScale(0))
        .y1(d => yScale(d.avg_score));
    
    g.append('path')
        .datum(data)
        .attr('class', 'area')
        .attr('d', area);
    
    const line = d3.line()
        .x(d => xScale(d.date))
        .y(d => yScale(d.avg_score));
    
    g.append('path')
        .datum(data)
        .attr('class', 'line')
        .attr('d', line);
    
    g.selectAll('.dot')
        .data(data)
        .join('circle')
        .attr('class', 'dot')
        .attr('cx', d => xScale(d.date))
        .attr('cy', d => yScale(d.avg_score))
        .attr('r', d => Math.sqrt(d.count) + 2)
        .attr('fill', 'var(--accent-blue)')
        .attr('opacity', 0.6)
        .on('mouseover', function(event, d) {
            d3.select(this).attr('opacity', 1).attr('r', Math.sqrt(d.count) + 4);
            const info = document.getElementById('timeseries-info');
            info.innerHTML = `
                <h3>${ticker} on ${d.date.toLocaleDateString()}</h3>
                <p><span class="metric"><strong>Avg Sentiment:</strong> ${d.avg_score.toFixed(3)}</span>
                   <span class="metric"><strong>Reports:</strong> ${d.count}</span></p>
            `;
        })
        .on('mouseout', function(event, d) {
            d3.select(this).attr('opacity', 0.6).attr('r', Math.sqrt(d.count) + 2);
        });
    
    const xAxis = d3.axisBottom(xScale).ticks(10);
    g.append('g')
        .attr('class', 'axis')
        .attr('transform', `translate(0, ${chartHeight})`)
        .call(xAxis)
        .selectAll('text')
        .attr('fill', 'var(--text-secondary)')
        .attr('transform', 'rotate(-45)')
        .style('text-anchor', 'end');
    
    const yAxis = d3.axisLeft(yScale);
    g.append('g')
        .attr('class', 'axis')
        .call(yAxis)
        .selectAll('text')
        .attr('fill', 'var(--text-secondary)');
    
    g.append('text')
        .attr('x', chartWidth / 2)
        .attr('y', chartHeight + 60)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '12px')
        .text('Date');
    
    g.append('text')
        .attr('transform', 'rotate(-90)')
        .attr('x', -chartHeight / 2)
        .attr('y', -50)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '12px')
        .text('Average Sentiment Score');
    
    g.append('text')
        .attr('x', chartWidth / 2)
        .attr('y', -20)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '14px')
        .attr('font-weight', 'bold')
        .text(`${ticker} Sentiment Over Time`);
    
    const tickerInfo = appData.tickers.find(t => t.symbol === ticker);
    const avgSentiment = d3.mean(data, d => d.avg_score);
    const totalReports = d3.sum(data, d => d.count);
    
    document.getElementById('timeseries-info').innerHTML = `
        <h3>${ticker} ${tickerInfo && tickerInfo.name ? '(' + tickerInfo.name + ')' : ''}</h3>
        <p><span class="metric"><strong>Sector:</strong> ${tickerInfo ? tickerInfo.sector : 'N/A'}</span>
           <span class="metric"><strong>Total Reports:</strong> ${totalReports}</span>
           <span class="metric"><strong>Avg Sentiment:</strong> ${avgSentiment.toFixed(3)}</span>
           <span class="metric"><strong>Days:</strong> ${data.length}</span></p>
        <p style="font-size: 0.75rem; margin-top: 0.5rem;">
            Dot size reflects the number of reports on that day. Hover over points for details.
        </p>
    `;
}
