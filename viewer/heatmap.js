function initHeatmap(data) {
    updateHeatmap();
}

function updateHeatmap() {
    if (!appData.tickers.length || !appData.correlations.length) return;
    
    const sectorNames = Object.keys(appData.sectors).sort();
    
    const sectorCorr = {};
    sectorNames.forEach(s1 => {
        sectorCorr[s1] = {};
        sectorNames.forEach(s2 => {
            sectorCorr[s1][s2] = { sum: 0, count: 0 };
        });
    });
    
    appData.correlations.forEach(corr => {
        const sourceTicker = appData.tickers.find(t => t.symbol === corr.source);
        const targetTicker = appData.tickers.find(t => t.symbol === corr.target);
        
        if (sourceTicker && targetTicker && sourceTicker.sector && targetTicker.sector) {
            const s1 = sourceTicker.sector;
            const s2 = targetTicker.sector;
            
            sectorCorr[s1][s2].sum += corr.rho;
            sectorCorr[s1][s2].count += 1;
            
            if (s1 !== s2) {
                sectorCorr[s2][s1].sum += corr.rho;
                sectorCorr[s2][s1].count += 1;
            }
        }
    });
    
    const matrix = [];
    sectorNames.forEach(s1 => {
        const row = [];
        sectorNames.forEach(s2 => {
            const data = sectorCorr[s1][s2];
            row.push({
                x: s2,
                y: s1,
                value: data.count > 0 ? data.sum / data.count : 0,
                count: data.count
            });
        });
        matrix.push(row);
    });
    
    renderHeatmap(sectorNames, matrix);
}

function renderHeatmap(sectors, matrix) {
    const svg = d3.select('#heatmap-svg');
    svg.selectAll('*').remove();
    
    const width = svg.node().clientWidth || 1000;
    const height = Math.max(600, sectors.length * 50);
    svg.attr('height', height);
    
    const margin = { top: 100, right: 50, bottom: 50, left: 150 };
    const cellWidth = Math.min((width - margin.left - margin.right) / sectors.length, 80);
    const cellHeight = Math.min((height - margin.top - margin.bottom) / sectors.length, 80);
    
    const g = svg.append('g')
        .attr('transform', `translate(${margin.left},${margin.top})`);
    
    const colorScale = d3.scaleSequential(d3.interpolateRdYlGn)
        .domain([-0.5, 0.5]);
    
    const flatMatrix = matrix.flat();
    
    const cells = g.selectAll('rect')
        .data(flatMatrix)
        .join('rect')
        .attr('class', 'cell')
        .attr('x', (d, i) => (i % sectors.length) * cellWidth)
        .attr('y', (d, i) => Math.floor(i / sectors.length) * cellHeight)
        .attr('width', cellWidth)
        .attr('height', cellHeight)
        .attr('fill', d => d.count > 0 ? colorScale(d.value) : 'var(--bg-tertiary)')
        .on('mouseover', function(event, d) {
            d3.select(this).attr('stroke', 'var(--accent-orange)').attr('stroke-width', 2);
            const info = document.getElementById('heatmap-info');
            info.innerHTML = `
                <h3>${d.y} vs ${d.x}</h3>
                <p><span class="metric"><strong>Avg Correlation:</strong> ${d.value.toFixed(3)}</span>
                   <span class="metric"><strong>Pairs:</strong> ${d.count}</span></p>
            `;
        })
        .on('mouseout', function() {
            d3.select(this).attr('stroke', 'var(--bg-primary)').attr('stroke-width', 1);
        });
    
    g.selectAll('.row-label')
        .data(sectors)
        .join('text')
        .attr('class', 'sector-label')
        .attr('x', -10)
        .attr('y', (d, i) => i * cellHeight + cellHeight / 2)
        .attr('text-anchor', 'end')
        .attr('dominant-baseline', 'middle')
        .text(d => d);
    
    g.selectAll('.col-label')
        .data(sectors)
        .join('text')
        .attr('class', 'sector-label')
        .attr('x', (d, i) => i * cellWidth + cellWidth / 2)
        .attr('y', -10)
        .attr('text-anchor', 'end')
        .attr('transform', (d, i) => `rotate(-45, ${i * cellWidth + cellWidth / 2}, -10)`)
        .text(d => d);
    
    const legendWidth = 300;
    const legendHeight = 20;
    const legendG = svg.append('g')
        .attr('transform', `translate(${width - legendWidth - margin.right}, ${margin.top / 2})`);
    
    const legendScale = d3.scaleLinear()
        .domain([-0.5, 0.5])
        .range([0, legendWidth]);
    
    const legendAxis = d3.axisBottom(legendScale)
        .ticks(5)
        .tickFormat(d3.format('.2f'));
    
    const defs = svg.append('defs');
    const gradient = defs.append('linearGradient')
        .attr('id', 'heatmap-gradient');
    
    for (let i = 0; i <= 100; i++) {
        gradient.append('stop')
            .attr('offset', `${i}%`)
            .attr('stop-color', colorScale(-0.5 + i * 0.01));
    }
    
    legendG.append('rect')
        .attr('width', legendWidth)
        .attr('height', legendHeight)
        .attr('fill', 'url(#heatmap-gradient)');
    
    legendG.append('g')
        .attr('transform', `translate(0, ${legendHeight})`)
        .call(legendAxis)
        .selectAll('text')
        .attr('fill', 'var(--text-secondary)');
    
    legendG.append('text')
        .attr('x', legendWidth / 2)
        .attr('y', -5)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '12px')
        .text('Average Correlation');
    
    document.getElementById('heatmap-info').innerHTML = `
        <h3>Sector Correlation Heatmap</h3>
        <p>Shows average pairwise correlation between tickers in each sector pair.
           Hover over cells for details.</p>
    `;
}
