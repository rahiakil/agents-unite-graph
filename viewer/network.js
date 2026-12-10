let networkSimulation;
let networkSvg;
let networkData = { nodes: [], links: [] };
let colorBy = 'cluster';
let networkTooltip;
let networkDidFit = false;

function initNetwork(data) {
    const svg = d3.select('#network-svg');
    networkSvg = svg;
    
    const thresholdSlider = document.getElementById('correlation-threshold');
    const thresholdValue = document.getElementById('threshold-value');
    const tickerSearch = document.getElementById('ticker-search');
    const sectorFilter = document.getElementById('sector-filter');
    const colorBySelect = document.getElementById('color-by');
    
    thresholdSlider.value = 0.75;
    thresholdValue.textContent = '0.75';
    
    thresholdSlider.addEventListener('input', () => {
        thresholdValue.textContent = thresholdSlider.value;
        updateNetwork();
    });
    
    tickerSearch.addEventListener('input', updateNetwork);
    sectorFilter.addEventListener('change', updateNetwork);
    colorBySelect.addEventListener('change', (e) => {
        colorBy = e.target.value;
        updateNetwork();
    });
    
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
            cluster: t.cluster,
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
        <div class="stats-row">
            <span class="metric"><strong>Nodes:</strong> ${nodes.length}</span>
            <span class="metric"><strong>Edges:</strong> ${links.length}</span>
            <span class="metric"><strong>Threshold:</strong> |r| ≥ ${threshold.toFixed(2)}</span>
        </div>
        <p class="help-text">
            Node size = √(report count). ${colorBy === 'cluster' ? 'Color = cluster group' : 'Color = sector'}.
            Click nodes to see neighbors. Drag to pan, scroll to zoom.
        </p>
    `;
    
    renderNetwork();
}

function renderNetwork() {
    const svg = networkSvg;
    if (networkSimulation) networkSimulation.stop();
    svg.selectAll('*').remove();
    networkDidFit = false;
    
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
    
    // Use sqrt scale for node radius (4px to 18px)
    const radiusScale = d3.scaleSqrt()
        .domain([0, d3.max(networkData.nodes, d => d.report_count)])
        .range([4, 18]);
    
    // Create color scales
    const clusterColor = d3.scaleOrdinal(d3.schemeTableau10);
    
    const simulation = d3.forceSimulation(networkData.nodes)
        .force('link', d3.forceLink(networkData.links).id(d => d.id).distance(80))
        .force('charge', d3.forceManyBody().strength(-150))
        .force('center', d3.forceCenter(width / 2, height / 2))
        .force('collision', d3.forceCollide().radius(d => radiusScale(d.report_count) + 2));
    
    networkSimulation = simulation;
    
    const link = g.append('g')
        .selectAll('line')
        .data(networkData.links)
        .join('line')
        .attr('class', 'link')
        .attr('stroke', d => d.rho > 0 ? 'var(--accent-green)' : 'var(--accent-red)')
        .attr('stroke-width', d => Math.abs(d.rho) * 2)
        .attr('opacity', 0.4);
    
    const node = g.append('g')
        .selectAll('circle')
        .data(networkData.nodes)
        .join('circle')
        .attr('class', 'node')
        .attr('r', d => radiusScale(d.report_count))
        .attr('fill', d => {
            if (colorBy === 'cluster' && d.cluster) {
                return clusterColor(d.cluster);
            }
            return getSectorColor(d.sector);
        })
        .call(d3.drag()
            .on('start', dragstarted)
            .on('drag', dragged)
            .on('end', dragended));
    
    const label = g.append('g')
        .selectAll('text')
        .data(networkData.nodes.filter(d => radiusScale(d.report_count) >= 12))
        .join('text')
        .attr('class', 'node-label')
        .text(d => d.id)
        .attr('dy', d => -radiusScale(d.report_count) - 2)
        .style('font-size', '10px')
        .style('font-weight', '600');

    const hoverLabel = g.append('text')
        .attr('class', 'node-label hover-label')
        .style('font-size', '11px')
        .style('font-weight', '700')
        .style('display', 'none');

    if (!networkTooltip) {
        networkTooltip = d3.select('body').append('div')
            .attr('class', 'tooltip')
            .style('opacity', 0);
    }
    const tooltip = networkTooltip;
    
    node.on('mouseover', function(event, d) {
        d3.select(this)
            .attr('stroke', 'var(--accent-orange)')
            .attr('stroke-width', 2);
        hoverLabel
            .style('display', null)
            .attr('x', d.x)
            .attr('y', d.y - radiusScale(d.report_count) - 4)
            .text(d.id);
        
        // Find top correlates
        const correlates = [];
        networkData.links.forEach(l => {
            if (l.source.id === d.id) {
                correlates.push({ symbol: l.target.id, rho: l.rho });
            } else if (l.target.id === d.id) {
                correlates.push({ symbol: l.source.id, rho: l.rho });
            }
        });
        correlates.sort((a, b) => Math.abs(b.rho) - Math.abs(a.rho));
        const topCorrelates = correlates.slice(0, 5)
            .map(c => `${c.symbol} (${c.rho > 0 ? '+' : ''}${c.rho.toFixed(2)})`)
            .join(', ');
        
        tooltip.transition().duration(200).style('opacity', 0.95);
        tooltip.html(`
            <strong>${d.id}</strong>${d.name ? ' - ' + d.name : ''}<br/>
            <span style="font-size: 0.85em;">
                Sector: ${d.sector || 'N/A'}<br/>
                ${colorBy === 'cluster' && d.cluster ? 'Cluster: ' + d.cluster + '<br/>' : ''}
                Reports: ${d.report_count}<br/>
                Avg Sentiment: ${d.avg_sentiment ? d.avg_sentiment.toFixed(3) : 'N/A'}<br/>
                ${correlates.length > 0 ? 'Top correlates: ' + topCorrelates : ''}
            </span>
        `)
            .style('left', (event.pageX + 10) + 'px')
            .style('top', (event.pageY - 28) + 'px');
    })
    .on('mouseout', function() {
        d3.select(this)
            .attr('stroke', 'var(--bg-primary)')
            .attr('stroke-width', 1.5);
        hoverLabel.style('display', 'none');
        tooltip.transition().duration(200).style('opacity', 0);
    });
    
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
        
        const neighbors = Array.from(connectedNodes).filter(id => id !== d.id).sort();
        document.getElementById('network-info').innerHTML = `
            <h3>${d.id} ${d.name ? '(' + d.name + ')' : ''}</h3>
            <div class="stats-row">
                <span class="metric"><strong>Sector:</strong> ${d.sector || 'N/A'}</span>
                <span class="metric"><strong>Reports:</strong> ${d.report_count}</span>
                <span class="metric"><strong>Avg Sentiment:</strong> ${d.avg_sentiment ? d.avg_sentiment.toFixed(3) : 'N/A'}</span>
            </div>
            <p><strong>Connected to ${neighbors.length} nodes:</strong></p>
            <p class="help-text">${neighbors.slice(0, 30).join(', ')}${neighbors.length > 30 ? '...' : ''}</p>
        `;
    });
    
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
        if (hoverLabel.style('display') !== 'none') {
            const h = hoverLabel.datum();
            if (h) {
                hoverLabel.attr('x', h.x).attr('y', h.y - radiusScale(h.report_count) - 4);
            }
        }
    });

    node.on('mouseover.pos', function(event, d) {
        hoverLabel.datum(d);
    });

    simulation.on('end', () => {
        if (networkDidFit) return;
        fitNetwork(svg, g, zoom);
        networkDidFit = true;
    });
    
    // Create legend
    createNetworkLegend(svg, colorBy === 'cluster');
    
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

function fitNetwork(svg, g, zoom) {
    const bounds = g.node().getBBox();
    if (!bounds.width || !bounds.height) return;
    const fullWidth = svg.node().clientWidth || 1000;
    const fullHeight = +svg.attr('height') || 800;
    const scale = 0.85 * Math.min(fullWidth / bounds.width, fullHeight / bounds.height);
    const tx = fullWidth / 2 - scale * (bounds.x + bounds.width / 2);
    const ty = fullHeight / 2 - scale * (bounds.y + bounds.height / 2);
    svg.transition()
        .duration(600)
        .call(zoom.transform, d3.zoomIdentity.translate(tx, ty).scale(scale));
}

function createNetworkLegend(svg, useCluster) {
    const legendG = svg.append('g')
        .attr('class', 'legend')
        .attr('transform', 'translate(16, 16)');
    legendG.append('rect')
        .attr('x', -8)
        .attr('y', -8)
        .attr('width', 168)
        .attr('height', 220)
        .attr('rx', 6)
        .attr('fill', 'var(--bg-secondary)')
        .attr('fill-opacity', 0.92)
        .attr('stroke', 'var(--border)');
    
    if (useCluster) {
        const clusters = [...new Set(networkData.nodes.filter(n => n.cluster).map(n => n.cluster))].sort().slice(0, 10);
        const clusterColor = d3.scaleOrdinal(d3.schemeTableau10);
        
        clusters.forEach((cluster, i) => {
            const g = legendG.append('g')
                .attr('transform', `translate(0, ${i * 20})`);
            
            g.append('circle')
                .attr('r', 6)
                .attr('fill', clusterColor(cluster));
            
            g.append('text')
                .attr('x', 12)
                .attr('y', 4)
                .style('font-size', '11px')
                .attr('fill', 'var(--text-primary)')
                .text(cluster);
        });
    } else {
        const sectors = [...new Set(networkData.nodes.filter(n => n.sector).map(n => n.sector))].sort().slice(0, 10);
        
        sectors.forEach((sector, i) => {
            const g = legendG.append('g')
                .attr('transform', `translate(0, ${i * 20})`);
            
            g.append('circle')
                .attr('r', 6)
                .attr('fill', getSectorColor(sector));
            
            g.append('text')
                .attr('x', 12)
                .attr('y', 4)
                .style('font-size', '11px')
                .attr('fill', 'var(--text-primary)')
                .text(sector.length > 20 ? sector.slice(0, 17) + '...' : sector);
        });
    }
}
