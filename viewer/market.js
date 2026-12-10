let marketFull = [];
let marketMinReports = 10;

function initMarket() {
    updateMarket();
}

function updateMarket() {
    if (!appData.dailyMarket.length) return;

    marketMinReports = 10;
    const rows = appData.dailyMarket
        .map(d => ({
            date: new Date(d.date),
            avg_score: d.avg_score,
            ticker_count: d.ticker_count,
            report_count: d.report_count
        }))
        .filter(d => d.report_count >= marketMinReports)
        .sort((a, b) => a.date - b.date);

    addRolling(rows, 7);
    marketFull = rows;
    renderMarket(rows, null);
}

function addRolling(rows, window) {
    rows.forEach((d, i) => {
        const start = Math.max(0, i - window + 1);
        let sum = 0;
        let n = 0;
        for (let k = start; k <= i; k++) {
            sum += rows[k].avg_score;
            n += 1;
        }
        d.rolling_avg = sum / n;
    });
}

function renderMarket(data, brushDomain) {
    const svg = d3.select('#market-svg');
    svg.selectAll('*').remove();

    const width = svg.node().clientWidth || 1000;
    const sentimentHeight = 360;
    const volumeHeight = 110;
    const margin = { top: 36, right: 24, bottom: 36, left: 56 };
    const innerW = width - margin.left - margin.right;
    const totalH = margin.top + sentimentHeight + 28 + volumeHeight + margin.bottom;
    svg.attr('height', totalH);

    const shown = brushDomain
        ? data.filter(d => d.date >= brushDomain[0] && d.date <= brushDomain[1])
        : data;
    if (shown.length < 2) return;

    const x = d3.scaleTime()
        .domain(d3.extent(shown, d => d.date))
        .range([0, innerW]);

    const yExtent = d3.extent(shown, d => d.avg_score);
    const rollExtent = d3.extent(shown, d => d.rolling_avg);
    const lo = Math.min(yExtent[0], rollExtent[0]);
    const hi = Math.max(yExtent[1], rollExtent[1]);
    const pad = Math.max(0.01, (hi - lo) * 0.12);
    const y = d3.scaleLinear()
        .domain([lo - pad, hi + pad])
        .nice()
        .range([sentimentHeight, 0]);

    const yVol = d3.scaleLinear()
        .domain([0, d3.max(shown, d => d.report_count)])
        .nice()
        .range([volumeHeight, 0]);

    const gS = svg.append('g').attr('transform', `translate(${margin.left},${margin.top})`);
    const gV = svg.append('g').attr('transform', `translate(${margin.left},${margin.top + sentimentHeight + 28})`);

    gS.append('g')
        .attr('class', 'grid')
        .call(d3.axisLeft(y).ticks(5).tickSize(-innerW).tickFormat(''));

    if (y.domain()[0] < 0 && y.domain()[1] > 0) {
        gS.append('line')
            .attr('x1', 0).attr('x2', innerW)
            .attr('y1', y(0)).attr('y2', y(0))
            .attr('stroke', 'var(--border)')
            .attr('stroke-dasharray', '4');
    }

    const area = d3.area()
        .x(d => x(d.date))
        .y0(y(Math.max(0, y.domain()[0])))
        .y1(d => y(d.avg_score));

    gS.append('path')
        .datum(shown)
        .attr('d', area)
        .attr('fill', 'var(--accent-blue)')
        .attr('opacity', 0.18);

    gS.append('path')
        .datum(shown)
        .attr('fill', 'none')
        .attr('stroke', 'var(--accent-blue)')
        .attr('stroke-width', 1)
        .attr('opacity', 0.55)
        .attr('d', d3.line().x(d => x(d.date)).y(d => y(d.avg_score)));

    gS.append('path')
        .datum(shown)
        .attr('fill', 'none')
        .attr('stroke', 'var(--accent-orange)')
        .attr('stroke-width', 2.4)
        .attr('d', d3.line().x(d => x(d.date)).y(d => y(d.rolling_avg)));

    const barW = Math.max(1, innerW / shown.length * 0.8);
    gV.selectAll('rect')
        .data(shown)
        .join('rect')
        .attr('x', d => x(d.date) - barW / 2)
        .attr('y', d => yVol(d.report_count))
        .attr('width', barW)
        .attr('height', d => volumeHeight - yVol(d.report_count))
        .attr('fill', 'var(--accent-blue)')
        .attr('opacity', 0.55);

    gS.append('g').attr('class', 'axis').call(d3.axisLeft(y).ticks(5));
    gV.append('g').attr('class', 'axis').call(d3.axisLeft(yVol).ticks(3));
    gV.append('g')
        .attr('class', 'axis')
        .attr('transform', `translate(0,${volumeHeight})`)
        .call(d3.axisBottom(x).ticks(8));

    gS.append('text')
        .attr('x', innerW / 2)
        .attr('y', -14)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-primary)')
        .attr('font-size', '14px')
        .attr('font-weight', '600')
        .text('Market-wide daily sentiment');

    gS.append('text')
        .attr('transform', 'rotate(-90)')
        .attr('x', -sentimentHeight / 2)
        .attr('y', -42)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Average score');

    gV.append('text')
        .attr('transform', 'rotate(-90)')
        .attr('x', -volumeHeight / 2)
        .attr('y', -42)
        .attr('text-anchor', 'middle')
        .attr('fill', 'var(--text-secondary)')
        .attr('font-size', '11px')
        .text('Reports');

    const legend = gS.append('g').attr('transform', `translate(${innerW - 110}, 8)`);
    legend.append('line').attr('x1', 0).attr('x2', 18).attr('stroke', 'var(--accent-blue)').attr('stroke-width', 1.5);
    legend.append('text').attr('x', 22).attr('y', 4).attr('fill', 'var(--text-secondary)').attr('font-size', '11px').text('Daily');
    legend.append('line').attr('x1', 0).attr('x2', 18).attr('y1', 16).attr('y2', 16)
        .attr('stroke', 'var(--accent-orange)').attr('stroke-width', 2.4);
    legend.append('text').attr('x', 22).attr('y', 20).attr('fill', 'var(--text-secondary)').attr('font-size', '11px').text('7-day mean');

    if (!brushDomain) {
        const brush = d3.brushX()
            .extent([[0, 0], [innerW, sentimentHeight]])
            .on('end', (event) => {
                if (!event.selection) return;
                const domain = event.selection.map(x.invert);
                const span = marketFull.filter(d => d.date >= domain[0] && d.date <= domain[1]);
                if (span.length >= 5) renderMarket(marketFull, domain);
            });
        gS.append('g').attr('class', 'brush').call(brush);
    }

    const skipped = appData.dailyMarket.length - marketFull.length;
    const avg = d3.mean(shown, d => d.avg_score);
    document.getElementById('market-info').innerHTML = `
        <h3>Market overview</h3>
        <div class="stats-row">
            <span class="metric"><strong>Days shown:</strong> ${shown.length}</span>
            <span class="metric"><strong>Avg sentiment:</strong> ${avg.toFixed(3)}</span>
            <span class="metric"><strong>Reports in view:</strong> ${d3.sum(shown, d => d.report_count).toLocaleString()}</span>
        </div>
        <p class="help-text">
            Blue is the daily average. Orange is a 7-day mean, so one noisy day does not set the scale.
            The lower panel is report volume. Drag across the sentiment chart to zoom.
            ${brushDomain ? '<button type="button" id="market-reset">Reset zoom</button>' : ''}
            ${skipped ? ` ${skipped} days with fewer than ${marketMinReports} reports are left out.` : ''}
        </p>
    `;
    const reset = document.getElementById('market-reset');
    if (reset) reset.addEventListener('click', () => renderMarket(marketFull, null));
}
