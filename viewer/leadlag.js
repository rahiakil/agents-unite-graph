function initLeadLag() {
    const searchInput = document.getElementById('leadlag-search');
    const minSlider = document.getElementById('leadlag-min');
    const minValue = document.getElementById('leadlag-min-value');

    minSlider.value = '0.55';
    minValue.textContent = '0.55';

    minSlider.addEventListener('input', () => {
        minValue.textContent = parseFloat(minSlider.value).toFixed(2);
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
    filtered = filtered.slice(0, 30);
    renderLeadLag(filtered, minStrength);
}

function renderLeadLag(data, minStrength) {
    const svg = d3.select('#leadlag-svg');
    svg.selectAll('*').remove();

    if (!data.length) {
        svg.attr('height', 180)
            .append('text')
            .attr('x', '50%')
            .attr('y', '50%')
            .attr('text-anchor', 'middle')
            .attr('fill', 'var(--text-secondary)')
            .text('No lead/lag relationships match the current filters');
        document.getElementById('leadlag-info').innerHTML = '';
        return;
    }

    const width = svg.node().clientWidth || 1000;
    const rowH = 28;
    const margin = { top: 36, right: 24, bottom: 28, left: 24 };
    const height = margin.top + data.length * rowH + margin.bottom;
    svg.attr('height', height);

    const labelW = 72;
    const valueW = 56;
    const lagW = 40;
    const barX = margin.left + labelW;
    const barW = Math.max(80, width - margin.left - margin.right - labelW - valueW - lagW - 88);
    const maxAbs = d3.max(data, d => Math.abs(d.strength)) || 1;
    const x = d3.scaleLinear().domain([0, maxAbs]).range([0, barW]);

    const g = svg.append('g');

    g.append('text')
        .attr('x', margin.left)
        .attr('y', 18)
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Leader');
    g.append('text')
        .attr('x', barX)
        .attr('y', 18)
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Strength (absolute correlation)');
    g.append('text')
        .attr('x', barX + barW + valueW)
        .attr('y', 18)
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Lag');
    g.append('text')
        .attr('x', barX + barW + valueW + lagW)
        .attr('y', 18)
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Follower');

    const rows = g.selectAll('.ll-row')
        .data(data)
        .join('g')
        .attr('transform', (d, i) => `translate(0, ${margin.top + i * rowH})`);

    rows.append('text')
        .attr('x', margin.left + labelW - 8)
        .attr('y', 16)
        .attr('text-anchor', 'end')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '12px')
        .attr('font-weight', '600')
        .text(d => d.leader);

    rows.append('rect')
        .attr('x', barX)
        .attr('y', 4)
        .attr('width', d => x(Math.abs(d.strength)))
        .attr('height', 16)
        .attr('rx', 3)
        .attr('fill', d => d.strength >= 0 ? 'var(--accent-green)' : 'var(--accent-red)')
        .attr('opacity', 0.85);

    rows.append('text')
        .attr('x', barX + barW + 8)
        .attr('y', 16)
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text(d => (d.strength >= 0 ? '+' : '') + d.strength.toFixed(2));

    rows.append('text')
        .attr('x', barX + barW + valueW)
        .attr('y', 16)
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '12px')
        .text(d => `${d.lag}d`);

    rows.append('text')
        .attr('x', barX + barW + valueW + lagW)
        .attr('y', 16)
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '12px')
        .attr('font-weight', '600')
        .text(d => d.follower);

    rows.append('title')
        .text(d => `${d.leader} leads ${d.follower} by ${d.lag} session${d.lag === 1 ? '' : 's'}. Strength ${d.strength.toFixed(3)} over ${d.n} sessions.`);

    rows.on('click', (event, d) => {
        const sign = d.strength >= 0 ? 'the same direction' : 'the opposite direction';
        document.getElementById('leadlag-info').innerHTML = `
            <h3>${d.leader} leads ${d.follower}</h3>
            <div class="stats-row">
                <span class="metric"><strong>Lag:</strong> ${d.lag} trading session${d.lag === 1 ? '' : 's'}</span>
                <span class="metric"><strong>Strength:</strong> ${d.strength.toFixed(3)}</span>
                <span class="metric"><strong>Sessions:</strong> ${d.n}</span>
            </div>
            <p class="help-text">
                ${d.leader} moves first. ${d.lag} session${d.lag === 1 ? '' : 's'} later, ${d.follower} tends to move in ${sign}.
                Window ${d.window}.
            </p>
        `;
    });

    document.getElementById('leadlag-info').innerHTML = `
        <h3>Lead and lag</h3>
        <div class="stats-row">
            <span class="metric"><strong>Shown:</strong> ${data.length}</span>
            <span class="metric"><strong>Min |strength|:</strong> ${minStrength.toFixed(2)}</span>
        </div>
        <p class="help-text">
            The ticker on the left leads. The number of days is the lag. Bar length is the absolute correlation,
            green when the follower moves with the leader and red when it moves against it. Click a row for the reading.
            At most 30 rows are drawn.
        </p>
    `;
}
