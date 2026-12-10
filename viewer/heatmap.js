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
    
    // Calculate sector-level averages from stored correlations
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
    let minAvg = 0, maxAvg = 0;
    sectorNames.forEach(s1 => {
        const row = [];
        sectorNames.forEach(s2 => {
            const data = sectorCorr[s1][s2];
            const avg = data.count > 0 ? data.sum / data.count : null;
            if (avg !== null) {
                minAvg = Math.min(minAvg, avg);
                maxAvg = Math.max(maxAvg, avg);
            }
            row.push({
                x: s2,
                y: s1,
                value: avg,
                count: data.count
            });
        });
        matrix.push(row);
    });
    
    renderHeatmap(sectorNames, matrix, minAvg, maxAvg);
}

function renderHeatmap(sectors, matrix, minAvg, maxAvg) {
    const svg = d3.select('#heatmap-svg');
    svg.selectAll('*').remove();
    
    const width = svg.node().clientWidth || 1000;
    const height = Math.max(600, sectors.length * 60);
    svg.attr('height', height);
    
    const margin = { top: 210, right: 40, bottom: 40, left: 168 };
    const cellWidth = Math.min((width - margin.left - margin.right) / sectors.length, 70);
    const cellHeight = Math.min((height - margin.top - margin.bottom) / sectors.length, 70);
    
    const g = svg.append('g')
        .attr('transform', `translate(${margin.left},${margin.top})`);
    
    // Full correlation range, centered on 0. Values near 0.5 stay pale.
    // A scale fitted only to the stored pairs (all |r| >= 0.50) painted every cell the same green.
    const colorScale = d3.scaleDiverging(d3.interpolateRdYlGn)
        .domain([-1, 0, 1]);

    const defs = svg.append('defs');
    const hatch = defs.append('pattern')
        .attr('id', 'empty-cell')
        .attr('patternUnits', 'userSpaceOnUse')
        .attr('width', 6)
        .attr('height', 6);
    hatch.append('rect').attr('width', 6).attr('height', 6).attr('fill', 'var(--bg-tertiary)');
    hatch.append('path')
        .attr('d', 'M0,6 l6,-6 M-1,1 l2,-2 M5,7 l2,-2')
        .attr('stroke', 'var(--border)')
        .attr('stroke-width', 1);
    
    const flatMatrix = matrix.flat();
    
    const cells = g.selectAll('rect')
        .data(flatMatrix)
        .join('rect')
        .attr('class', 'cell')
        .attr('x', (d, i) => (i % sectors.length) * cellWidth)
        .attr('y', (d, i) => Math.floor(i / sectors.length) * cellHeight)
        .attr('width', cellWidth)
        .attr('height', cellHeight)
        .attr('fill', d => (d.value === null || d.count === 0) ? 'url(#empty-cell)' : colorScale(d.value))
        .attr('stroke', 'var(--bg-primary)')
        .attr('stroke-width', 1.5)
        .on('mouseover', function(event, d) {
            d3.select(this).attr('stroke', 'var(--accent-orange)').attr('stroke-width', 3);
            const info = document.getElementById('heatmap-info');
            if (d.value === null || d.count === 0) {
                info.innerHTML = `
                    <h3>${d.y} vs ${d.x}</h3>
                    <p class="help-text">No strong pairs. The graph only stores pairs with |r| at least 0.50, plus a few extremes.</p>
                `;
            } else {
                info.innerHTML = `
                    <h3>${d.y} vs ${d.x}</h3>
                    <div class="stats-row">
                        <span class="metric"><strong>Avg Correlation:</strong> ${d.value.toFixed(3)}</span>
                        <span class="metric"><strong>Pairs:</strong> ${d.count}</span>
                    </div>
                    <p class="help-text">
                        Average correlation of ${d.count} ticker pairs with |r| ≥ 0.50
                    </p>
                `;
            }
        })
        .on('mouseout', function() {
            d3.select(this).attr('stroke', 'var(--bg-primary)').attr('stroke-width', 1.5);
        });
    
    // Row labels
    g.selectAll('.row-label')
        .data(sectors)
        .join('text')
        .attr('class', 'sector-label')
        .attr('x', -10)
        .attr('y', (d, i) => i * cellHeight + cellHeight / 2)
        .attr('text-anchor', 'end')
        .attr('dominant-baseline', 'middle')
        .text(d => d.length > 22 ? d.slice(0, 19) + '...' : d);
    
    // Column labels with enough spacing
    g.selectAll('.col-label')
        .data(sectors)
        .join('text')
        .attr('class', 'sector-label')
        .attr('text-anchor', 'end')
        .attr('transform', (d, i) => {
            const x = i * cellWidth + cellWidth / 2;
            return `translate(${x}, -12) rotate(-55)`;
        })
        .text(d => d);

    g.selectAll('.cell-value')
        .data(flatMatrix.filter(d => d.count > 0))
        .join('text')
        .attr('class', 'cell-value')
        .attr('x', d => sectors.indexOf(d.x) * cellWidth + cellWidth / 2)
        .attr('y', d => sectors.indexOf(d.y) * cellHeight + cellHeight / 2)
        .attr('text-anchor', 'middle')
        .attr('dominant-baseline', 'middle')
        .attr('font-size', '10px')
        .attr('fill', d => Math.abs(d.value) > 0.65 ? '#111' : 'var(--text-primary)')
        .text(d => d.value.toFixed(2))
        .style('pointer-events', 'none');
    
    // Color legend
    const legendWidth = 300;
    const legendHeight = 20;
    const legendG = svg.append('g')
        .attr('transform', `translate(${width - legendWidth - margin.right}, ${margin.top / 3})`);
    
    const legendScale = d3.scaleLinear()
        .domain([-1, 1])
        .range([0, legendWidth]);
    
    const legendAxis = d3.axisBottom(legendScale)
        .ticks(5)
        .tickFormat(d3.format('.2f'));
    
    const gradient = defs.append('linearGradient')
        .attr('id', 'heatmap-gradient');
    
    for (let i = 0; i <= 100; i++) {
        const value = -1 + (i / 100) * 2;
        gradient.append('stop')
            .attr('offset', `${i}%`)
            .attr('stop-color', colorScale(value));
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
        .text('Pearson r (scale -1 to +1)');
    
    // Info
    const totalPairs = flatMatrix.filter(d => d.count > 0).reduce((sum, d) => sum + d.count, 0) / 2;
    const avgCorr = d3.mean(flatMatrix.filter(d => d.value !== null), d => d.value);
    
    document.getElementById('heatmap-info').innerHTML = `
        <h3>Sector Correlation Heatmap</h3>
        <div class="stats-row">
            <span class="metric"><strong>Pairs shown:</strong> ${totalPairs}</span>
            <span class="metric"><strong>Overall avg:</strong> ${avgCorr ? avgCorr.toFixed(3) : 'N/A'}</span>
            <span class="metric"><strong>Range:</strong> ${minAvg.toFixed(2)} to ${maxAvg.toFixed(2)}</span>
        </div>
        <p class="help-text">
            Each number is the average correlation of stored pairs between those sectors.
            Hatched cells have no pair with |r| at least 0.50. The color scale runs from -1 to +1,
            so a 0.55 pair stays pale and a 0.95 pair is dark. Observed cell averages in this export
            run from ${minAvg.toFixed(2)} to ${maxAvg.toFixed(2)}.
        </p>
    `;
}
