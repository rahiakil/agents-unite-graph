function initLeadLag(data) {
    const searchInput = document.getElementById('leadlag-search');
    const minSlider = document.getElementById('leadlag-min');
    const minValue = document.getElementById('leadlag-min-value');
    
    minSlider.addEventListener('input', () => {
        minValue.textContent = minSlider.value;
        updateLeadLag();
    });
    
    searchInput.addEventListener('input', updateLeadLag);
    
    updateLeadLag();
}

function updateLeadLag() {
    if (!appData.leadLag.length) return;
    
    const searchTerm = document.getElementById('leadlag-search').value.toUpperCase();
    const minStrength = parseFloat(document.getElementById('leadlag-min').value);
    
    let filtered = appData.leadLag.filter(d => Math.abs(d.strength) >= minStrength);
    
    if (searchTerm) {
        filtered = filtered.filter(d => 
            d.leader.includes(searchTerm) || d.follower.includes(searchTerm)
        );
    }
    
    filtered = filtered.slice(0, 100);
    
    renderLeadLag(filtered);
}

function renderLeadLag(data) {
    const svg = d3.select('#leadlag-svg');
    svg.selectAll('*').remove();
    
    if (!data.length) {
        svg.attr('height', 200)
            .append('text')
            .attr('x', '50%')
            .attr('y', '50%')
            .attr('text-anchor', 'middle')
            .attr('fill', 'var(--text-secondary)')
            .text('No lead/lag relationships match the current filters');
        return;
    }
    
    const width = svg.node().clientWidth || 1000;
    const height = Math.max(600, data.length * 25);
    svg.attr('height', height);
    
    const margin = { top: 50, right: 150, bottom: 50, left: 150 };
    const chartWidth = width - margin.left - margin.right;
    const chartHeight = height - margin.top - margin.bottom;
    
    const g = svg.append('g')
        .attr('transform', `translate(${margin.left},${margin.top})`);
    
    const xScale = d3.scaleLinear()
        .domain([0, d3.max(data, d => Math.abs(d.strength))])
        .range([0, chartWidth]);
    
    const yScale = d3.scaleBand()
        .domain(data.map((d, i) => i))
        .range([0, chartHeight])
        .padding(0.2);
    
    g.selectAll('rect')
        .data(data)
        .join('rect')
        .attr('x', 0)
        .attr('y', (d, i) => yScale(i))
        .attr('width', d => xScale(Math.abs(d.strength)))
        .attr('height', yScale.bandwidth())
        .attr('fill', d => d.strength > 0 ? 'var(--accent-green)' : 'var(--accent-red)')
        .attr('opacity', 0.7)
        .on('mouseover', function(event, d) {
            d3.select(this).attr('opacity', 1);
            const info = document.getElementById('leadlag-info');
            info.innerHTML = `
                <h3>${d.leader} leads ${d.follower}</h3>
                <p><span class="metric"><strong>Lag:</strong> ${d.lag} session(s)</span>
                   <span class="metric"><strong>Strength:</strong> ${d.strength.toFixed(3)}</span>
                   <span class="metric"><strong>Observations:</strong> ${d.n}</span>
                   <span class="metric"><strong>Window:</strong> ${d.window}</span></p>
            `;
        })
        .on('mouseout', function() {
            d3.select(this).attr('opacity', 0.7);
        });
    
    g.selectAll('.leader-label')
        .data(data)
        .join('text')
        .attr('x', -10)
        .attr('y', (d, i) => yScale(i) + yScale.bandwidth() / 2)
        .attr('text-anchor', 'end')
        .attr('dominant-baseline', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '11px')
        .text(d => d.leader);
    
    g.selectAll('.follower-label')
        .data(data)
        .join('text')
        .attr('x', chartWidth + 10)
        .attr('y', (d, i) => yScale(i) + yScale.bandwidth() / 2)
        .attr('text-anchor', 'start')
        .attr('dominant-baseline', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '11px')
        .text(d => `→ ${d.follower} (${d.lag}d)`);
    
    const xAxis = d3.axisBottom(xScale).ticks(5);
    g.append('g')
        .attr('class', 'axis')
        .attr('transform', `translate(0, ${chartHeight})`)
        .call(xAxis)
        .selectAll('text')
        .attr('fill', 'var(--text-secondary)');
    
    g.append('text')
        .attr('x', chartWidth / 2)
        .attr('y', chartHeight + 40)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '12px')
        .text('Absolute Correlation Strength');
    
    document.getElementById('leadlag-info').innerHTML = `
        <h3>Lead/Lag Relationships</h3>
        <p>Showing top ${data.length} relationships. The leader moves first, followed by the follower after the lag period.
           Green indicates positive correlation, red indicates negative.</p>
    `;
}
