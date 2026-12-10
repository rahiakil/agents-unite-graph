function initMarket(data) {
    updateMarket();
}

function updateMarket() {
    if (!appData.dailyMarket.length) return;
    
    const data = appData.dailyMarket.map(d => ({
        date: new Date(d.date),
        avg_score: d.avg_score,
        ticker_count: d.ticker_count,
        report_count: d.report_count
    }));
    
    renderMarket(data);
}

function renderMarket(data) {
    const svg = d3.select('#market-svg');
    svg.selectAll('*').remove();
    
    const width = svg.node().clientWidth || 1000;
    const height = 600;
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
            Math.min(-0.5, d3.min(data, d => d.avg_score)),
            Math.max(0.5, d3.max(data, d => d.avg_score))
        ])
        .range([chartHeight, 0]);
    
    const yScaleActivity = d3.scaleLinear()
        .domain([0, d3.max(data, d => d.report_count)])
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
    
    const areaActivity = d3.area()
        .x(d => xScale(d.date))
        .y0(chartHeight)
        .y1(d => yScaleActivity(d.report_count));
    
    g.append('path')
        .datum(data)
        .attr('d', areaActivity)
        .attr('fill', 'var(--text-secondary)')
        .attr('opacity', 0.1);
    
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
    
    const monthlyData = d3.groups(data, d => d3.timeMonth(d.date));
    const bars = g.selectAll('.bar')
        .data(monthlyData)
        .join('g')
        .attr('class', 'bar');
    
    bars.append('rect')
        .attr('x', d => xScale(d[0]))
        .attr('y', d => {
            const monthAvg = d3.mean(d[1], v => v.avg_score);
            return monthAvg >= 0 ? yScale(monthAvg) : yScale(0);
        })
        .attr('width', chartWidth / monthlyData.length * 0.8)
        .attr('height', d => {
            const monthAvg = d3.mean(d[1], v => v.avg_score);
            return Math.abs(yScale(monthAvg) - yScale(0));
        })
        .attr('fill', d => {
            const monthAvg = d3.mean(d[1], v => v.avg_score);
            return monthAvg >= 0 ? 'var(--accent-green)' : 'var(--accent-red)';
        })
        .attr('opacity', 0.3)
        .on('mouseover', function(event, d) {
            d3.select(this).attr('opacity', 0.6);
            const monthAvg = d3.mean(d[1], v => v.avg_score);
            const monthReports = d3.sum(d[1], v => v.report_count);
            const monthTickers = d3.mean(d[1], v => v.ticker_count);
            const info = document.getElementById('market-info');
            info.innerHTML = `
                <h3>${d[0].toLocaleDateString('en-US', { year: 'numeric', month: 'long' })}</h3>
                <p><span class="metric"><strong>Avg Sentiment:</strong> ${monthAvg.toFixed(3)}</span>
                   <span class="metric"><strong>Total Reports:</strong> ${monthReports}</span>
                   <span class="metric"><strong>Avg Tickers/Day:</strong> ${monthTickers.toFixed(0)}</span>
                   <span class="metric"><strong>Days:</strong> ${d[1].length}</span></p>
            `;
        })
        .on('mouseout', function() {
            d3.select(this).attr('opacity', 0.3);
        });
    
    const xAxis = d3.axisBottom(xScale).ticks(d3.timeMonth.every(3));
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
    
    const yAxisActivity = d3.axisRight(yScaleActivity).ticks(5);
    g.append('g')
        .attr('class', 'axis')
        .attr('transform', `translate(${chartWidth}, 0)`)
        .call(yAxisActivity)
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
        .text('Average Market Sentiment');
    
    g.append('text')
        .attr('transform', 'rotate(-90)')
        .attr('x', -chartHeight / 2)
        .attr('y', chartWidth + 90)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '12px')
        .text('Daily Report Count');
    
    g.append('text')
        .attr('x', chartWidth / 2)
        .attr('y', -20)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '14px')
        .attr('font-weight', 'bold')
        .text('Market-Wide Sentiment Over Time');
    
    const avgSentiment = d3.mean(data, d => d.avg_score);
    const totalReports = d3.sum(data, d => d.report_count);
    const avgDaily = d3.mean(data, d => d.report_count);
    const dateRange = `${d3.min(data, d => d.date).toLocaleDateString()} to ${d3.max(data, d => d.date).toLocaleDateString()}`;
    
    document.getElementById('market-info').innerHTML = `
        <h3>Market Overview</h3>
        <p><span class="metric"><strong>Date Range:</strong> ${dateRange}</span>
           <span class="metric"><strong>Total Reports:</strong> ${totalReports.toLocaleString()}</span>
           <span class="metric"><strong>Avg Daily Reports:</strong> ${avgDaily.toFixed(0)}</span>
           <span class="metric"><strong>Overall Avg Sentiment:</strong> ${avgSentiment.toFixed(3)}</span></p>
        <p style="font-size: 0.75rem; margin-top: 0.5rem;">
            Line shows daily average sentiment across all tickers. Bars show monthly average sentiment.
            Background shading reflects daily report volume.
        </p>
    `;
}
