let backtestData = null;
let backtestMode = "out";
let backtestBound = false;

const BT_COLORS = [
    "#58a6ff", "#3fb950", "#f778ba", "#a371f7", "#ff7b72",
    "#79c0ff", "#56d364", "#e3b341", "#d2a8ff", "#ffa657",
    "#7ee787", "#ff9bce", "#6cb6ff", "#db6d28"
];

const VERDICT_COLOR = {
    "Consistent edge": "#3fb950",
    "Weak or unstable": "#d29922",
    "No edge": "#8b949e",
    baseline: "#58a6ff"
};

function btTheme() {
    const styles = getComputedStyle(document.body);
    const bg = styles.getPropertyValue("--bg-primary").trim();
    const dark = bg === "" || bg.startsWith("#0") || bg.startsWith("#1");
    return {
        text: styles.getPropertyValue("--text-primary").trim() || "#c9d1d9",
        muted: styles.getPropertyValue("--text-secondary").trim() || "#8b949e",
        grid: styles.getPropertyValue("--border").trim() || "#30363d",
        spy: dark ? "#f0f6fc" : "#24292f",
        hold: dark ? "rgba(210, 153, 34, 0.18)" : "rgba(154, 103, 0, 0.14)",
        mid: styles.getPropertyValue("--bg-tertiary").trim() || "#21262d",
        bg: styles.getPropertyValue("--bg-secondary").trim() || "#161b22"
    };
}

function btTip() {
    let tip = document.getElementById("bt-tip");
    if (!tip) {
        tip = document.createElement("div");
        tip.id = "bt-tip";
        tip.hidden = true;
        document.body.appendChild(tip);
    }
    return tip;
}

function showTip(event, text) {
    const tip = btTip();
    tip.hidden = false;
    tip.textContent = text;
    tip.style.left = `${event.clientX + 12}px`;
    tip.style.top = `${event.clientY + 12}px`;
}

function hideTip() {
    btTip().hidden = true;
}

function bindBacktest() {
    if (backtestBound) {
        return;
    }
    backtestBound = true;
    document.getElementById("bt-oos").addEventListener("click", () => {
        backtestMode = "out";
        document.getElementById("bt-oos").classList.add("active");
        document.getElementById("bt-is").classList.remove("active");
        drawEquity();
    });
    document.getElementById("bt-is").addEventListener("click", () => {
        backtestMode = "in";
        document.getElementById("bt-is").classList.add("active");
        document.getElementById("bt-oos").classList.remove("active");
        drawEquity();
    });
    window.addEventListener("resize", () => {
        if (backtestData && document.getElementById("backtest-view").classList.contains("active")) {
            renderBacktest();
        }
    });
}

function updateBacktest() {
    if (backtestData) {
        renderBacktest();
        return;
    }
    const status = document.getElementById("backtest-status");
    status.hidden = false;
    status.textContent = "Loading the backtest.";
    const files = ["meta", "equity", "metrics", "quarters", "costs", "random"];
    Promise.all(files.map((name) => fetch(`data/backtest_${name}.json`).then((response) => {
        if (!response.ok) {
            throw new Error(name);
        }
        return response.json();
    }))).then((parts) => {
        backtestData = {};
        files.forEach((name, index) => {
            backtestData[name] = parts[index];
        });
        status.hidden = true;
        document.getElementById("backtest-body").hidden = false;
        bindBacktest();
        renderBacktest();
    }).catch(() => {
        status.hidden = false;
        status.textContent = "This export has no backtest yet.";
        document.getElementById("backtest-body").hidden = true;
    });
}

function renderBacktest() {
    drawExplanation();
    drawEquity();
    drawScatter();
    drawQuarters();
    drawCosts();
}

function drawExplanation() {
    const meta = backtestData.meta;
    const box = document.getElementById("backtest-explain");
    box.innerHTML = "";
    box.className = "bt-explain";
    (meta.explanation || []).forEach((sentence) => {
        const p = document.createElement("p");
        p.textContent = sentence;
        box.appendChild(p);
    });
    const counts = meta.verdicts || {};
    const p = document.createElement("p");
    p.textContent = `Consistent edge: ${counts.consistent_edge || 0}. Weak or unstable: ${counts.weak_or_unstable || 0}. No edge: ${counts.no_edge || 0}.`;
    box.appendChild(p);
    const list = document.getElementById("backtest-caveats");
    list.innerHTML = "";
    (meta.caveats || []).forEach((item) => {
        const li = document.createElement("li");
        li.textContent = item;
        list.appendChild(li);
    });
}

function seriesList() {
    const equity = backtestData.equity.series;
    const metrics = {};
    backtestData.metrics.forEach((row) => {
        metrics[row.id] = row;
    });
    let colorIndex = 0;
    return Object.keys(equity).map((id) => {
        const row = equity[id];
        const metric = metrics[id] || {};
        const baseline = row.kind === "baseline";
        const color = baseline ? null : BT_COLORS[colorIndex++ % BT_COLORS.length];
        return { id, ...row, metric, color, baseline };
    });
}

function baselineLook(id, theme) {
    if (id === "spy_buy_hold") {
        return { color: theme.spy, dash: null, width: 2.5 };
    }
    if (id === "equal_weight") {
        return { color: "#8b949e", dash: "6 3", width: 2 };
    }
    return { color: "#d29922", dash: "2 2", width: 2 };
}

function equityPath(values) {
    let level = 1;
    let clipped = false;
    const path = [];
    for (let i = 0; i < values.length; i += 1) {
        let change = values[i];
        if (change === null || change === undefined || Number.isNaN(change)) {
            change = 0;
        }
        if (change < -0.99) {
            change = -0.99;
            clipped = true;
        }
        level *= 1 + change;
        if (!(level > 1e-4)) {
            level = 1e-4;
            clipped = true;
        }
        path.push(level);
    }
    return { path, clipped };
}

function drawEquity() {
    const theme = btTheme();
    const equity = backtestData.equity;
    const dates = equity.dates.map((day) => new Date(`${day}T00:00:00`));
    const period = equity.period;
    const useOut = backtestMode === "out";
    const firstOut = Math.max(0, period.findIndex((item) => item === "walk_forward" || item === "holdout"));
    const keep = dates.map((_, index) => (useOut ? index >= firstOut : period[index] !== "holdout"));
    const shownDates = dates.filter((_, index) => keep[index]);
    const shownPeriod = period.filter((_, index) => keep[index]);
    const series = seriesList();
    const prepared = series.map((item) => {
        const raw = (useOut ? item.out_of_sample : item.in_sample).filter((_, index) => keep[index]);
        const curve = equityPath(raw);
        return { ...item, curve: curve.path, clipped: curve.clipped };
    });
    const clipped = prepared.some((item) => item.clipped);
    const note = document.getElementById("backtest-equity-note");
    if (useOut) {
        note.textContent = "Log scale, rebased to 1 at the first out-of-sample session. The band is the untouched holdout. "
            + "Walk-forward days use the parameter chosen inside each training window. "
            + (clipped ? "A daily loss worse than 99 percent is capped on this chart only." : "");
    } else {
        note.textContent = "Log scale, rebased to 1. This is the parameter chosen on the whole pre-holdout sample, drawn on the days it was chosen on. "
            + (clipped ? "A daily loss worse than 99 percent is capped on this chart only." : "");
    }

    const host = document.getElementById("backtest-equity-card");
    const width = Math.max(640, host.clientWidth - 32);
    const height = 460;
    const margin = { top: 16, right: 16, bottom: 36, left: 56 };
    const svg = d3.select("#backtest-equity");
    svg.selectAll("*").remove();
    svg.attr("viewBox", `0 0 ${width} ${height}`).attr("height", height);
    const innerW = width - margin.left - margin.right;
    const innerH = height - margin.top - margin.bottom;
    const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);

    if (!shownDates.length) {
        g.append("text").text("No sessions in this view.").attr("fill", theme.muted).attr("y", 24);
        return;
    }

    const yValues = prepared.flatMap((item) => item.curve);
    const y = d3.scaleLog()
        .domain([Math.min(d3.min(yValues) * 0.98, 0.9), Math.max(d3.max(yValues) * 1.02, 1.1)])
        .range([innerH, 0])
        .clamp(true);
    const x = d3.scaleTime().domain(d3.extent(shownDates)).range([0, innerW]);

    if (useOut) {
        const holdIndex = shownPeriod.findIndex((item) => item === "holdout");
        if (holdIndex >= 0) {
            const x0 = x(shownDates[holdIndex]);
            g.append("rect")
                .attr("x", x0)
                .attr("y", 0)
                .attr("width", Math.max(0, innerW - x0))
                .attr("height", innerH)
                .attr("fill", theme.hold);
            g.append("text")
                .attr("x", x0 + 8)
                .attr("y", innerH - 8)
                .attr("fill", theme.text)
                .attr("font-size", 12)
                .text("Holdout");
        }
    }

    g.append("g")
        .attr("transform", `translate(0,${innerH})`)
        .call(d3.axisBottom(x).ticks(6))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));
    g.append("g")
        .call(d3.axisLeft(y).ticks(5, "~g"))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));

    const line = d3.line()
        .x((_, index) => x(shownDates[index]))
        .y((value) => y(value));

    const ordered = [...prepared.filter((item) => !item.baseline), ...prepared.filter((item) => item.baseline)];
    ordered.forEach((item) => {
        const look = item.baseline ? baselineLook(item.id, theme) : { color: item.color, dash: null, width: 1.4 };
        g.append("path")
            .datum(item.curve)
            .attr("fill", "none")
            .attr("stroke", look.color)
            .attr("stroke-width", look.width)
            .attr("stroke-dasharray", look.dash)
            .attr("d", line)
            .on("mousemove", (event) => {
                const pointer = d3.pointer(event)[0];
                let nearest = 0;
                let best = Infinity;
                shownDates.forEach((day, index) => {
                    const dist = Math.abs(x(day) - pointer);
                    if (dist < best) {
                        best = dist;
                        nearest = index;
                    }
                });
                const day = shownDates[nearest].toISOString().slice(0, 10);
                showTip(event, `${item.name}: ${day}, ${item.curve[nearest].toFixed(2)}x`);
            })
            .on("mouseleave", hideTip);
    });

    const legend = document.getElementById("backtest-equity-legend");
    legend.innerHTML = "";
    prepared.forEach((item) => {
        const look = item.baseline ? baselineLook(item.id, theme) : { color: item.color };
        const span = document.createElement("span");
        const swatch = document.createElement("i");
        swatch.className = "bt-swatch";
        swatch.style.background = look.color;
        span.appendChild(swatch);
        span.appendChild(document.createTextNode(item.name));
        legend.appendChild(span);
    });
}

function drawScatter() {
    const theme = btTheme();
    const host = document.getElementById("backtest-scatter-card");
    const width = Math.max(640, host.clientWidth - 32);
    const height = 460;
    const margin = { top: 16, right: 16, bottom: 48, left: 56 };
    const svg = d3.select("#backtest-scatter");
    svg.selectAll("*").remove();
    svg.attr("viewBox", `0 0 ${width} ${height}`).attr("height", height);
    const innerW = width - margin.left - margin.right;
    const innerH = height - margin.top - margin.bottom;
    const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);

    const points = (backtestData.random.points || []).filter((item) => Number.isFinite(item.sharpe) && Number.isFinite(item.max_dd));
    const rows = backtestData.metrics.filter((item) => item.holdout && Number.isFinite(item.holdout.sharpe) && Number.isFinite(item.holdout.max_drawdown));
    const drawdowns = points.map((item) => item.max_dd).concat(rows.map((item) => item.holdout.max_drawdown));
    const sharpes = points.map((item) => item.sharpe).concat(rows.map((item) => item.holdout.sharpe));
    const x = d3.scaleLinear().domain([Math.min(-0.05, d3.min(drawdowns) * 1.08), 0.02]).range([0, innerW]);
    const y = d3.scaleLinear()
        .domain([Math.min(-0.2, d3.min(sharpes) - 0.2), Math.max(1, d3.max(sharpes) + 0.2)])
        .range([innerH, 0]);

    g.append("g")
        .attr("transform", `translate(0,${innerH})`)
        .call(d3.axisBottom(x).ticks(6).tickFormat(d3.format(".0%")))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));
    g.append("g")
        .call(d3.axisLeft(y).ticks(6))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));
    g.append("text")
        .attr("x", innerW / 2)
        .attr("y", innerH + 40)
        .attr("text-anchor", "middle")
        .attr("fill", theme.muted)
        .attr("font-size", 12)
        .text("Max drawdown");
    g.append("text")
        .attr("transform", "rotate(-90)")
        .attr("x", -innerH / 2)
        .attr("y", -42)
        .attr("text-anchor", "middle")
        .attr("fill", theme.muted)
        .attr("font-size", 12)
        .text("Sharpe");

    g.append("line")
        .attr("x1", 0)
        .attr("x2", innerW)
        .attr("y1", y(0.5))
        .attr("y2", y(0.5))
        .attr("stroke", theme.muted)
        .attr("stroke-dasharray", "3 3");

    g.selectAll("circle.null")
        .data(points)
        .enter()
        .append("circle")
        .attr("cx", (item) => x(item.max_dd))
        .attr("cy", (item) => y(item.sharpe))
        .attr("r", 3)
        .attr("fill", "#8b949e")
        .attr("opacity", 0.35);

    rows.forEach((item) => {
        const color = item.verdict === "No edge"
            ? theme.spy
            : (VERDICT_COLOR[item.verdict] || theme.muted);
        const mark = g.append("circle")
            .attr("cx", x(item.holdout.max_drawdown))
            .attr("cy", y(item.holdout.sharpe))
            .attr("r", item.kind === "baseline" ? 6.5 : 5.5)
            .attr("fill", item.kind === "baseline" ? theme.bg : color)
            .attr("stroke", item.kind === "baseline" ? "#ffa657" : color)
            .attr("stroke-width", 2);
        mark.on("mousemove", (event) => {
            showTip(event, `${item.name}: Sharpe ${item.holdout.sharpe.toFixed(2)}, max drawdown ${(100 * item.holdout.max_drawdown).toFixed(1)}%. ${item.verdict}.`);
        }).on("mouseleave", hideTip);
    });

    const legend = document.getElementById("backtest-scatter-legend");
    legend.innerHTML = "";
    [["Random null", "#6e7681"], ["Consistent edge", VERDICT_COLOR["Consistent edge"]], ["Weak or unstable", VERDICT_COLOR["Weak or unstable"]], ["No edge", theme.spy], ["Baseline", "#ffa657"]].forEach(([label, color]) => {
        const span = document.createElement("span");
        const swatch = document.createElement("i");
        swatch.className = "bt-swatch";
        swatch.style.background = color;
        swatch.style.height = "8px";
        swatch.style.width = "8px";
        swatch.style.borderRadius = "8px";
        span.appendChild(swatch);
        span.appendChild(document.createTextNode(label));
        legend.appendChild(span);
    });
}

function drawQuarters() {
    const theme = btTheme();
    const payload = backtestData.quarters;
    const quarters = payload.quarters || [];
    const rows = payload.rows || [];
    const values = [];
    rows.forEach((row) => (row.returns || []).forEach((value) => {
        if (Number.isFinite(value)) {
            values.push(Math.abs(value));
        }
    }));
    values.sort((a, b) => a - b);
    const cap = values.length ? Math.max(0.02, values[Math.min(values.length - 1, Math.floor(values.length * 0.95))]) : 0.05;
    document.getElementById("backtest-quarter-note").textContent =
        `Color is capped at ${(100 * cap).toFixed(1)} percent, the 95th percentile of the absolute quarterly returns in this chart. Blank cells have no out-of-sample days.`;

    const labelW = 196;
    const cell = Math.max(36, Math.min(64, (document.getElementById("backtest-quarter-card").clientWidth - labelW - 40) / Math.max(quarters.length, 1)));
    const head = 64;
    const rowH = 24;
    const width = labelW + cell * quarters.length + 16;
    const height = head + rowH * rows.length + 12;
    const svg = d3.select("#backtest-quarters");
    svg.selectAll("*").remove();
    svg.attr("viewBox", `0 0 ${width} ${height}`).attr("width", width).attr("height", height).style("width", `${width}px`);
    const g = svg.append("g");

    quarters.forEach((quarter, index) => {
        g.append("text")
            .attr("x", labelW + index * cell + cell / 2)
            .attr("y", head - 28)
            .attr("text-anchor", "end")
            .attr("transform", `rotate(-55 ${labelW + index * cell + cell / 2} ${head - 28})`)
            .attr("fill", theme.muted)
            .attr("font-size", 11)
            .text(quarter.replace("Q", " Q"));
    });

    rows.forEach((row, rowIndex) => {
        const y = head + rowIndex * rowH;
        g.append("text")
            .attr("x", labelW - 8)
            .attr("y", y + 16)
            .attr("text-anchor", "end")
            .attr("fill", theme.text)
            .attr("font-size", 11)
            .text(row.name);
        quarters.forEach((_, col) => {
            const value = row.returns[col];
            const finite = Number.isFinite(value);
            let fill = theme.mid;
            if (finite) {
                const t = Math.max(-1, Math.min(1, value / cap));
                fill = t >= 0
                    ? d3.interpolateRgb(theme.mid, "#3fb950")(t)
                    : d3.interpolateRgb(theme.mid, "#f85149")(-t);
            }
            const rect = g.append("rect")
                .attr("x", labelW + col * cell + 1)
                .attr("y", y + 1)
                .attr("width", cell - 2)
                .attr("height", rowH - 2)
                .attr("rx", 2)
                .attr("fill", fill);
            rect.on("mousemove", (event) => {
                const text = finite ? `${row.name} ${quarters[col]}: ${(100 * value).toFixed(1)}%` : `${row.name} ${quarters[col]}: no out-of-sample days`;
                showTip(event, text);
            }).on("mouseleave", hideTip);
            if (finite && cell >= 44) {
                g.append("text")
                    .attr("x", labelW + col * cell + cell / 2)
                    .attr("y", y + 16)
                    .attr("text-anchor", "middle")
                    .attr("fill", theme.text)
                    .attr("font-size", 10)
                    .text(`${Math.round(100 * value)}%`);
            }
        });
    });
}

function drawCosts() {
    const theme = btTheme();
    const host = document.getElementById("backtest-cost-card");
    const width = Math.max(640, host.clientWidth - 32);
    const height = 420;
    const margin = { top: 16, right: 16, bottom: 40, left: 56 };
    const svg = d3.select("#backtest-costs");
    svg.selectAll("*").remove();
    svg.attr("viewBox", `0 0 ${width} ${height}`).attr("height", height);
    const innerW = width - margin.left - margin.right;
    const innerH = height - margin.top - margin.bottom;
    const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);
    const bps = backtestData.costs.bps;
    const rows = backtestData.costs.rows || [];
    const sharpes = rows.flatMap((row) => row.sharpe.filter((value) => Number.isFinite(value)));
    const x = d3.scalePoint().domain(bps).range([0, innerW]);
    const y = d3.scaleLinear()
        .domain([Math.min(-0.2, d3.min(sharpes) - 0.1), Math.max(0.6, d3.max(sharpes) + 0.1)])
        .range([innerH, 0]);
    g.append("g")
        .attr("transform", `translate(0,${innerH})`)
        .call(d3.axisBottom(x).tickFormat((value) => `${value} bps`))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));
    g.append("g")
        .call(d3.axisLeft(y).ticks(6))
        .call((axis) => axis.selectAll("text").attr("fill", theme.muted))
        .call((axis) => axis.selectAll("line, path").attr("stroke", theme.grid));
    g.append("line")
        .attr("x1", 0)
        .attr("x2", innerW)
        .attr("y1", y(0))
        .attr("y2", y(0))
        .attr("stroke", theme.grid);

    const listed = seriesList();
    const byId = {};
    listed.forEach((item) => {
        byId[item.id] = item;
    });
    const line = d3.line()
        .defined((value) => Number.isFinite(value))
        .x((_, index) => x(bps[index]))
        .y((value) => y(value));
    rows.forEach((row) => {
        const item = byId[row.id] || { baseline: false, color: "#8b949e", id: row.id };
        const look = item.baseline ? baselineLook(row.id, theme) : { color: item.color || VERDICT_COLOR[row.verdict] || "#8b949e", width: 1.5, dash: null };
        g.append("path")
            .datum(row.sharpe)
            .attr("fill", "none")
            .attr("stroke", look.color)
            .attr("stroke-width", look.width || 1.5)
            .attr("stroke-dasharray", look.dash)
            .attr("d", line)
            .on("mousemove", (event) => showTip(event, row.name))
            .on("mouseleave", hideTip);
    });

    const legend = document.getElementById("backtest-cost-legend");
    legend.innerHTML = "";
    rows.forEach((row) => {
        const item = byId[row.id] || {};
        const look = item.baseline ? baselineLook(row.id, theme) : { color: item.color || "#8b949e" };
        const span = document.createElement("span");
        const swatch = document.createElement("i");
        swatch.className = "bt-swatch";
        swatch.style.background = look.color;
        span.appendChild(swatch);
        span.appendChild(document.createTextNode(row.name));
        legend.appendChild(span);
    });
}
