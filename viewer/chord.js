function shortSector(name) {
    const short = {
        'Information Technology': 'Info Tech',
        'Consumer Discretionary': 'Discretionary',
        'Consumer Staples': 'Staples',
        'Communication Services': 'Comm. Services',
        'Health Care': 'Health Care',
        'Real Estate': 'Real Estate',
        'Financials': 'Financials',
        'Industrials': 'Industrials',
        'Materials': 'Materials',
        'Utilities': 'Utilities',
        'Energy': 'Energy'
    };
    return short[name] || name;
}

function initChord() {
    updateChord();
}

function updateChord() {
    if (!appData.tickers.length || !appData.correlations.length) return;

    const sectors = Object.keys(appData.sectors).sort();
    const acc = {};
    sectors.forEach(a => {
        acc[a] = {};
        sectors.forEach(b => { acc[a][b] = { sum: 0, n: 0 }; });
    });

    const bySymbol = new Map(appData.tickers.map(t => [t.symbol, t]));
    appData.correlations.forEach(edge => {
        const a = bySymbol.get(edge.source);
        const b = bySymbol.get(edge.target);
        if (!a || !b || !a.sector || !b.sector) return;
        if (a.sector === b.sector) return;
        acc[a.sector][b.sector].sum += edge.rho;
        acc[a.sector][b.sector].n += 1;
        acc[b.sector][a.sector].sum += edge.rho;
        acc[b.sector][a.sector].n += 1;
    });

    const matrix = sectors.map(a => sectors.map(b => {
        const cell = acc[a][b];
        if (!cell.n) return 0;
        const avg = cell.sum / cell.n;
        return avg >= 0.55 ? avg : 0;
    }));

    renderChord(sectors, matrix, acc);
}

function renderChord(sectors, matrix, acc) {
    const svg = d3.select('#chord-svg');
    svg.selectAll('*').remove();

    const width = svg.node().clientWidth || 1000;
    const height = Math.min(760, Math.max(560, width * 0.72));
    svg.attr('height', height);

    const outer = Math.min(width, height) / 2 - 150;
    const inner = outer - 18;
    const g = svg.append('g').attr('transform', `translate(${width / 2},${height / 2})`);

    const chords = d3.chord().padAngle(0.03).sortSubgroups(d3.descending)(matrix);
    const arc = d3.arc().innerRadius(inner).outerRadius(outer);
    const ribbon = d3.ribbon().radius(inner);
    const color = d3.scaleOrdinal(d3.schemeTableau10).domain(sectors);

    g.append('g')
        .selectAll('path')
        .data(chords)
        .join('path')
        .attr('d', ribbon)
        .attr('fill', d => color(sectors[d.source.index]))
        .attr('opacity', 0.55)
        .attr('stroke', 'var(--bg-primary)')
        .on('mouseover', function(event, d) {
            d3.select(this).attr('opacity', 0.9);
            const a = sectors[d.source.index];
            const b = sectors[d.target.index];
            const cell = acc[a][b];
            const avg = cell.n ? cell.sum / cell.n : 0;
            document.getElementById('chord-info').innerHTML = `
                <h3>${a} and ${b}</h3>
                <div class="stats-row">
                    <span class="metric"><strong>Avg r:</strong> ${avg.toFixed(3)}</span>
                    <span class="metric"><strong>Pairs:</strong> ${cell.n}</span>
                </div>
                <p class="help-text">Ribbon width follows the average of stored pairs with r at least 0.55. Same-sector pairs are left out.</p>
            `;
        })
        .on('mouseout', function() {
            d3.select(this).attr('opacity', 0.55);
        });

    const groups = g.append('g')
        .selectAll('g')
        .data(chords.groups)
        .join('g');

    groups.append('path')
        .attr('d', arc)
        .attr('fill', d => color(sectors[d.index]))
        .attr('stroke', 'var(--bg-primary)');

    groups.append('text')
        .each(d => { d.angle = (d.startAngle + d.endAngle) / 2; })
        .attr('dy', '0.35em')
        .attr('transform', d => `
            rotate(${(d.angle * 180 / Math.PI - 90)})
            translate(${outer + 8})
            ${d.angle > Math.PI ? 'rotate(180)' : ''}
        `)
        .attr('text-anchor', d => d.angle > Math.PI ? 'end' : 'start')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '11px')
        .text(d => shortSector(sectors[d.index]));

    const ribbons = chords.length;
    document.getElementById('chord-info').innerHTML = `
        <h3>Sector chord</h3>
        <div class="stats-row">
            <span class="metric"><strong>Sectors:</strong> ${sectors.length}</span>
            <span class="metric"><strong>Ribbons:</strong> ${ribbons}</span>
        </div>
        <p class="help-text">
            A ribbon joins two sectors when their stored cross pairs average at least 0.55.
            Wider ribbons are stronger. Hover a ribbon for the pair count.
        </p>
    `;
}
