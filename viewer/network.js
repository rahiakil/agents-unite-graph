let networkSimulation;
let networkSvg;
let networkData = { nodes: [], links: [] };

function initNetwork(data) {
    const svg = d3.select('#network-svg');
    networkSvg = svg;
    
    const thresholdSlider = document.getElementById('correlation-threshold');
    const thresholdValue = document.getElementById('threshold-value');
    const tickerSearch = document.getElementById('ticker-search');
    const sectorFilter = document.getElementById('sector-filter');
    
    thresholdSlider.addEventListener('input', () => {
        thresholdValue.textContent = thresholdSlider.value;
        updateNetwork();
    });
    
    tickerSearch.addEventListener('input', updateNetwork);
    sectorFilter.addEventListener('change', updateNetwork);
    
    updateNetwork();
}

function updateNetwork() {
    if (!appData.tickers.length) return;
    
    const threshold = parseFloat(document.getElementById('correlation-threshold').value);
    const searchTerm = document.getElementById('ticker-search').value.toUpperCase();
    const sectorFilter = document.getElementById('sector-filter').value;
    
    const filteredLinks = appData.correlations.filter(d => Math.abs(d.rho) >= threshold);
    
    const nodeSet = new Set();
    filteredLinks.forEach(link => {
        nodeSet.add(link.source);
        nodeSet.add(link.target);
    });
    
    let nodes = appData.tickers
        .filter(t => nodeSet.has(t.symbol))
        .map(t => ({
            id: t.symbol,
            name: t.name,
            sector: t.sector,
            report_count: t.report_count,
            avg_sentiment: t.avg_sentiment
        }));
    
    if (sectorFilter) {
        nodes = nodes.filter(n => n.sector === sectorFilter);
        const allowedNodes = new Set(nodes.map(n => n.id));
        filteredLinks.length = 0;
        appData.correlations
            .filter(d => Math.abs(d.rho) >= threshold)
            .forEach(link => {
                if (allowedNodes.has(link.source) && allowedNodes.has(link.target)) {
                    filteredLinks.push(link);
                }
            });
    }
    
    if (searchTerm) {
        const matchedNode = nodes.find(n => n.id === searchTerm);
        if (matchedNode) {
            const connectedNodes = new Set([searchTerm]);
            filteredLinks.forEach(link => {
                if (link.source === searchTerm || link.target === searchTerm) {
                    connectedNodes.add(link.source);
                    connectedNodes.add(link.target);
                }
            });
            nodes = nodes.filter(n => connectedNodes.has(n.id));
        }
    }
    
    const links = filteredLinks.map(d => ({
        source: d.source,
        target: d.target,
        rho: d.rho
    }));
    
    networkData = { nodes, links };
    
    document.getElementById('network-info').innerHTML = `
        <h3>Network Statistics</h3>
        <p><span class="metric"><strong>Nodes:</strong> ${nodes.length}</span>
           <span class="metric"><strong>Edges:</strong> ${links.length}</span>
           <span class="metric"><strong>Threshold:</strong> ${threshold.toFixed(2)}</span></p>
        <p style="font-size: 0.75rem; margin-top: 0.5rem;">
            Node size reflects report count. Edge thickness shows correlation strength.
            Click nodes to highlight neighbors. Zoom and pan supported.
        </p>
    `;
    
    renderNetwork();
}

function renderNetwork() {
    const svg = networkSvg;
    svg.selectAll('*').remove();
    
    if (!networkData.nodes.length) {
        svg.append('text')
            .attr('x', '50%')
            .attr('y', '50%')
            .attr('text-anchor', 'middle')
            .attr('fill', 'var(--text-secondary)')
            .text('No data matches the current filters');
        return;
    }
    
    const width = svg.node().clientWidth || 1000;
    const height = 800;
    svg.attr('height', height);
    
    const g = svg.append('g');
    
    const zoom = d3.zoom()
        .scaleExtent([0.1, 4])
        .on('zoom', (event) => {
            g.attr('transform', event.transform);
        });
    
    svg.call(zoom);
    
    const simulation = d3.forceSimulation(networkData.nodes)
        .force('link', d3.forceLink(networkData.links).id(d => d.id).distance(100))
        .force('charge', d3.forceManyBody().strength(-300))
        .force('center', d3.forceCenter(width / 2, height / 2))
        .force('collision', d3.forceCollide().radius(d => Math.sqrt(d.report_count || 1) * 2 + 5));
    
    networkSimulation = simulation;
    
    const link = g.append('g')
        .selectAll('line')
        .data(networkData.links)
        .join('line')
        .attr('class', 'link')
        .attr('stroke', d => d.rho > 0 ? 'var(--accent-green)' : 'var(--accent-red)')
        .attr('stroke-width', d => Math.abs(d.rho) * 3);
    
    const node = g.append('g')
        .selectAll('circle')
        .data(networkData.nodes)
        .join('circle')
        .attr('class', 'node')
        .attr('r', d => Math.sqrt(d.report_count || 1) * 2 + 3)
        .attr('fill', d => getSectorColor(d.sector))
        .call(d3.drag()
            .on('start', dragstarted)
            .on('drag', dragged)
            .on('end', dragended));
    
    const label = g.append('g')
        .selectAll('text')
        .data(networkData.nodes.filter(d => d.report_count > 50))
        .join('text')
        .attr('class', 'node-label')
        .text(d => d.id)
        .attr('dy', -15);
    
    node.on('click', (event, d) => {
        const connectedNodes = new Set([d.id]);
        const connectedLinks = new Set();
        
        networkData.links.forEach((link, i) => {
            if (link.source.id === d.id || link.target.id === d.id) {
                connectedNodes.add(link.source.id);
                connectedNodes.add(link.target.id);
                connectedLinks.add(i);
            }
        });
        
        node.classed('highlight', n => connectedNodes.has(n.id));
        link.classed('highlight', (l, i) => connectedLinks.has(i));
        
        const info = document.getElementById('network-info');
        const neighbors = Array.from(connectedNodes).filter(id => id !== d.id).sort();
        info.innerHTML = `
            <h3>${d.id} ${d.name ? '(' + d.name + ')' : ''}</h3>
            <p><span class="metric"><strong>Sector:</strong> ${d.sector || 'N/A'}</span>
               <span class="metric"><strong>Reports:</strong> ${d.report_count}</span>
               <span class="metric"><strong>Avg Sentiment:</strong> ${d.avg_sentiment ? d.avg_sentiment.toFixed(3) : 'N/A'}</span></p>
            <p><strong>Connected to ${neighbors.length} nodes:</strong> ${neighbors.slice(0, 20).join(', ')}${neighbors.length > 20 ? '...' : ''}</p>
        `;
    });
    
    node.append('title')
        .text(d => `${d.id}: ${d.report_count} reports`);
    
    simulation.on('tick', () => {
        link
            .attr('x1', d => d.source.x)
            .attr('y1', d => d.source.y)
            .attr('x2', d => d.target.x)
            .attr('y2', d => d.target.y);
        
        node
            .attr('cx', d => d.x)
            .attr('cy', d => d.y);
        
        label
            .attr('x', d => d.x)
            .attr('y', d => d.y);
    });
    
    function dragstarted(event) {
        if (!event.active) simulation.alphaTarget(0.3).restart();
        event.subject.fx = event.subject.x;
        event.subject.fy = event.subject.y;
    }
    
    function dragged(event) {
        event.subject.fx = event.x;
        event.subject.fy = event.y;
    }
    
    function dragended(event) {
        if (!event.active) simulation.alphaTarget(0);
        event.subject.fx = null;
        event.subject.fy = null;
    }
}
