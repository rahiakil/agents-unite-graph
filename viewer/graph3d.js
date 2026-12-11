import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import {
    forceCenter,
    forceCollide,
    forceLink,
    forceManyBody,
    forceSimulation
} from "d3-force-3d";

const MAX_NODES = 800;
const MAX_EDGES = 5000;
const MAX_ARROWS = 50;
const MAX_LABELS = 12;
const MAX_SERIES = 40;
let renderer;
let scene;
let camera;
let controls;
let content;
let nodeMesh;
let nodes = [];
let days = [];
let loading = false;
let running = false;
let frameBox = null;
const fly = {
    t: 1,
    start: 0,
    duration: 800,
    from: new THREE.Vector3(),
    to: null,
    targetFrom: new THREE.Vector3(),
    targetTo: null
};
const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();
const scratch = new THREE.Color();
const positive = new THREE.Color("#3fb950");
const negative = new THREE.Color("#f85149");

function webglOk() {
    try {
        const canvas = document.createElement("canvas");
        return Boolean(canvas.getContext("webgl2") || canvas.getContext("webgl"));
    } catch (error) {
        return false;
    }
}

function showFallback(message) {
    const node = document.getElementById("graph3d-fallback");
    node.hidden = false;
    node.textContent = message;
    const canvas = document.getElementById("graph3d-canvas");
    if (canvas) canvas.hidden = true;
}

function shortCluster(id) {
    if (!id) return "None";
    const part = String(id).split(":").pop();
    return part || "None";
}

function clusterColor(id) {
    if (!id) return new THREE.Color("#8b949e");
    const label = shortCluster(id);
    const num = Number(String(label).replace(/\D/g, ""));
    const color = new THREE.Color();
    if (!Number.isFinite(num)) {
        color.set("#8b949e");
        return color;
    }
    color.setHSL((num * 0.17) % 1, 0.62, 0.58);
    return color;
}

function resize() {
    const stage = document.getElementById("graph3d-stage");
    const width = Math.max(1, stage.clientWidth);
    const height = Math.max(1, stage.clientHeight);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(width, height, false);
}

function frame() {
    if (!document.getElementById("graph3d-view").classList.contains("active")) {
        running = false;
        return;
    }
    if (fly.to) {
        fly.t = Math.min(1, (performance.now() - fly.start) / fly.duration);
        const k = fly.t >= 1 ? 1 : 1 - Math.pow(1 - fly.t, 3);
        const pose = fly.from.clone().lerp(fly.to, k);
        const aim = fly.targetFrom.clone().lerp(fly.targetTo, k);
        controls.target.copy(aim);
        camera.position.copy(pose);
        controls.update();
        camera.position.copy(pose);
        controls.target.copy(aim);
        camera.lookAt(aim);
        if (fly.t >= 1) fly.to = null;
    } else {
        controls.update();
    }
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
}

function startLoop() {
    if (running) return;
    running = true;
    requestAnimationFrame(frame);
}

function fitCamera(direction) {
    const sphere = frameBox.getBoundingSphere(new THREE.Sphere());
    const radius = Math.max(sphere.radius, 6);
    const vFov = camera.fov * Math.PI / 180;
    const hFov = 2 * Math.atan(Math.tan(vFov / 2) * Math.max(camera.aspect, 0.5));
    const dist = (radius / Math.sin(Math.min(vFov, hFov) / 2)) * 1.08;
    const dir = direction.clone().normalize();
    camera.position.copy(sphere.center).add(dir.multiplyScalar(dist));
    controls.target.copy(sphere.center);
    controls.update();
}

function applyPreset(name) {
    if (!frameBox) return;
    fly.t = 1;
    if (name === "top") fitCamera(new THREE.Vector3(0, 1, 0.001));
    else if (name === "front") fitCamera(new THREE.Vector3(0, 0.2, 1));
    else fitCamera(new THREE.Vector3(0.75, 0.48, 0.95));
}

function flyTo(node) {
    const dest = new THREE.Vector3(node.x, node.y, node.z);
    const radius = frameBox ? frameBox.getBoundingSphere(new THREE.Sphere()).radius : 30;
    const offset = camera.position.clone().sub(controls.target);
    if (offset.length() < 1) offset.set(1, 0.65, 1);
    offset.setLength(Math.max(24, radius * 3.1));
    fly.from.copy(camera.position);
    fly.to = dest.clone().add(offset);
    fly.targetFrom.copy(controls.target);
    fly.targetTo = dest;
    fly.start = performance.now();
    fly.t = 0;
    const previous = content.getObjectByName("focus-label");
    if (previous) {
        content.remove(previous);
        disposeObject(previous);
    }
    const sprite = makeLabel(node.id);
    sprite.name = "focus-label";
    const span = frameBox ? frameBox.getSize(new THREE.Vector3()).length() : 40;
    sprite.position.set(node.x, node.y + node.radius + span * 0.02, node.z);
    sprite.scale.set(span * 0.055, span * 0.014, 1);
    content.add(sprite);
}

function disposeObject(object) {
    object.traverse((child) => {
        if (child.geometry) child.geometry.dispose();
        if (!child.material) return;
        const materials = Array.isArray(child.material) ? child.material : [child.material];
        materials.forEach((material) => {
            if (material.map) material.map.dispose();
            material.dispose();
        });
    });
}

function clearContent() {
    while (content.children.length) {
        const child = content.children.pop();
        content.remove(child);
        disposeObject(child);
    }
    nodeMesh = null;
}

function selectGraph(tickers, correlations, leads, threshold) {
    const bySymbol = new Map(tickers.map((row) => [row.symbol, row]));
    let edges = correlations
        .filter((edge) => Math.abs(edge.rho) >= threshold)
        .sort((a, b) => Math.abs(b.rho) - Math.abs(a.rho))
        .slice(0, MAX_EDGES);
    const used = new Set();
    edges.forEach((edge) => {
        used.add(edge.source);
        used.add(edge.target);
    });
    const rankedLeads = leads
        .slice()
        .sort((a, b) => Math.abs(b.strength) - Math.abs(a.strength))
        .slice(0, MAX_ARROWS);
    rankedLeads.forEach((edge) => {
        used.add(edge.leader);
        used.add(edge.follower);
    });
    let symbols = [...used].filter((symbol) => bySymbol.has(symbol));
    if (symbols.length > MAX_NODES) {
        symbols.sort((a, b) => (bySymbol.get(b).report_count || 0) - (bySymbol.get(a).report_count || 0));
        symbols = symbols.slice(0, MAX_NODES);
    }
    const keep = new Set(symbols);
    return {
        bySymbol,
        edges: edges.filter((edge) => keep.has(edge.source) && keep.has(edge.target)),
        arrows: rankedLeads.filter((edge) => keep.has(edge.leader) && keep.has(edge.follower)),
        symbols
    };
}

function layoutNodes(symbols, edges, arrows, bySymbol) {
    const maxReports = Math.max(1, ...symbols.map((symbol) => bySymbol.get(symbol).report_count || 0));
    const laid = symbols.map((symbol) => {
        const row = bySymbol.get(symbol);
        const count = row.report_count || 0;
        return {
            id: symbol,
            count,
            radius: 1.05 + 2.6 * Math.sqrt(count / maxReports),
            cluster: row.cluster || "",
            sector: row.sector || "",
            sentiment: row.avg_sentiment,
            series: null,
            base: clusterColor(row.cluster || "")
        };
    });
    const links = [
        ...edges.map((edge) => ({
            source: edge.source,
            target: edge.target,
            distance: 9 + (1 - Math.abs(edge.rho)) * 24
        })),
        ...arrows.map((edge) => ({
            source: edge.leader,
            target: edge.follower,
            distance: 28
        }))
    ];
    const sim = forceSimulation().stop();
    sim.numDimensions(3);
    sim.nodes(laid);
    sim.force("link", forceLink(links).id((node) => node.id).distance((link) => link.distance).strength(0.5));
    sim.force("charge", forceManyBody().strength(-22).distanceMin(1.4).distanceMax(90));
    sim.force("center", forceCenter(0, 0, 0));
    sim.force("collide", forceCollide().radius((node) => node.radius + 0.4).iterations(2));
    const ticks = laid.length > 450 ? 170 : 260;
    for (let i = 0; i < ticks; i += 1) sim.tick();
    sim.stop();
    laid.forEach((node) => {
        if (!Number.isFinite(node.x)) node.x = 0;
        if (!Number.isFinite(node.y)) node.y = 0;
        if (!Number.isFinite(node.z)) node.z = 0;
    });
    const mid = new THREE.Vector3();
    laid.forEach((node) => mid.add(new THREE.Vector3(node.x, node.y, node.z)));
    mid.multiplyScalar(1 / Math.max(laid.length, 1));
    const reach = laid
        .map((node) => mid.distanceTo(new THREE.Vector3(node.x, node.y, node.z)))
        .sort((a, b) => a - b);
    const cap = Math.max(12, (reach[Math.floor(reach.length * 0.92)] || 12) * 1.2);
    laid.forEach((node) => {
        const offset = new THREE.Vector3(node.x, node.y, node.z).sub(mid);
        const distance = offset.length();
        if (distance > cap) {
            offset.multiplyScalar(cap / distance);
            node.x = mid.x + offset.x;
            node.y = mid.y + offset.y;
            node.z = mid.z + offset.z;
        }
    });
    return laid;
}

function makeLabel(text) {
    const canvas = document.createElement("canvas");
    canvas.width = 256;
    canvas.height = 64;
    const ctx = canvas.getContext("2d");
    ctx.font = "600 36px sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillStyle = "rgba(13,17,23,0.85)";
    const box = Math.min(248, ctx.measureText(text).width + 32);
    ctx.fillRect((256 - box) / 2, 12, box, 40);
    ctx.fillStyle = "#e6edf3";
    ctx.fillText(text, 128, 32);
    const texture = new THREE.CanvasTexture(canvas);
    texture.colorSpace = THREE.SRGBColorSpace;
    const sprite = new THREE.Sprite(new THREE.SpriteMaterial({
        map: texture,
        transparent: true,
        depthTest: false
    }));
    sprite.renderOrder = 2;
    return sprite;
}

function drawGraph(edges, arrows) {
    clearContent();
    const positions = new Float32Array(edges.length * 6);
    const colors = new Float32Array(edges.length * 6);
    const byId = new Map(nodes.map((node) => [node.id, node]));
    edges.forEach((edge, index) => {
        const a = byId.get(edge.source);
        const b = byId.get(edge.target);
        const offset = index * 6;
        positions[offset] = a.x;
        positions[offset + 1] = a.y;
        positions[offset + 2] = a.z;
        positions[offset + 3] = b.x;
        positions[offset + 4] = b.y;
        positions[offset + 5] = b.z;
        const line = edge.rho < 0 ? new THREE.Color("#f85149") : new THREE.Color("#c9d1d9");
        colors.set([line.r, line.g, line.b, line.r, line.g, line.b], offset);
    });
    if (edges.length) {
        const geometry = new THREE.BufferGeometry();
        geometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
        geometry.setAttribute("color", new THREE.BufferAttribute(colors, 3));
        const lines = new THREE.LineSegments(geometry, new THREE.LineBasicMaterial({
            vertexColors: true,
            transparent: true,
            opacity: 0.82
        }));
        lines.frustumCulled = false;
        content.add(lines);
    }

    const geometry = new THREE.SphereGeometry(1, 14, 10);
    const material = new THREE.MeshStandardMaterial({
        color: 0xffffff,
        roughness: 0.42,
        metalness: 0.08
    });
    nodeMesh = new THREE.InstancedMesh(geometry, material, Math.max(nodes.length, 1));
    nodeMesh.frustumCulled = false;
    const dummy = new THREE.Object3D();
    nodes.forEach((node, index) => {
        dummy.position.set(node.x, node.y, node.z);
        dummy.scale.setScalar(node.radius);
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        nodeMesh.setMatrixAt(index, dummy.matrix);
        nodeMesh.setColorAt(index, node.base);
    });
    nodeMesh.instanceMatrix.needsUpdate = true;
    if (nodeMesh.instanceColor) nodeMesh.instanceColor.needsUpdate = true;
    content.add(nodeMesh);

    if (arrows.length) {
        const cone = new THREE.ConeGeometry(0.28, 1, 10);
        const arrowMesh = new THREE.InstancedMesh(cone, new THREE.MeshStandardMaterial({
            color: "#ffa657",
            roughness: 0.4,
            metalness: 0.05
        }), arrows.length);
        arrowMesh.frustumCulled = false;
        const up = new THREE.Vector3(0, 1, 0);
        const direction = new THREE.Vector3();
        arrows.forEach((edge, index) => {
            const leader = byId.get(edge.leader);
            const follower = byId.get(edge.follower);
            const from = new THREE.Vector3(leader.x, leader.y, leader.z);
            const to = new THREE.Vector3(follower.x, follower.y, follower.z);
            direction.copy(to).sub(from);
            const length = direction.length() || 1;
            direction.multiplyScalar(1 / length);
            const arrow = Math.max(2.2, Math.min(7, length * 0.22));
            const place = from.clone().lerp(to, 0.72);
            dummy.position.copy(place);
            dummy.quaternion.setFromUnitVectors(up, direction);
            dummy.scale.set(arrow, arrow, arrow);
            dummy.updateMatrix();
            arrowMesh.setMatrixAt(index, dummy.matrix);
        });
        arrowMesh.instanceMatrix.needsUpdate = true;
        content.add(arrowMesh);
    }

}

function placeLabels() {
    content.children.filter((child) => child.isSprite).forEach((sprite) => {
        content.remove(sprite);
        disposeObject(sprite);
    });
    if (!nodes.length || !frameBox) return;
    const span = frameBox.getSize(new THREE.Vector3()).length() || 40;
    const placed = [];
    const ranked = nodes.slice().sort((a, b) => b.count - a.count);
    ranked.forEach((node) => {
        if (placed.length >= MAX_LABELS) return;
        const projected = new THREE.Vector3(node.x, node.y, node.z).project(camera);
        if (projected.z < -1 || projected.z > 1) return;
        const crowded = placed.some((other) => Math.hypot(other.x - projected.x, other.y - projected.y) < 0.16);
        if (crowded) return;
        placed.push(projected);
        const sprite = makeLabel(node.id);
        sprite.position.set(node.x, node.y + node.radius + span * 0.02, node.z);
        sprite.scale.set(span * 0.055, span * 0.014, 1);
        content.add(sprite);
    });
}

function writeLegend(edges, arrows) {
    const counts = new Map();
    nodes.forEach((node) => {
        const label = shortCluster(node.cluster);
        counts.set(label, (counts.get(label) || 0) + 1);
    });
    const top = [...counts.entries()].sort((a, b) => b[1] - a[1]).slice(0, 8);
    const legend = document.getElementById("graph3d-legend");
    legend.replaceChildren();
    const summary = document.createElement("div");
    summary.textContent = `${nodes.length} tickers, ${edges.length} correlation lines, ${arrows.length} lead arrows. Node size is report count. Labels mark up to ${MAX_LABELS} of the most reported tickers, and skip any that would sit on another label. The date slider tints a ticker only when that day's series is loaded.`;
    legend.appendChild(summary);
    const swatches = document.createElement("div");
    swatches.className = "bt-legend";
    top.forEach(([label, count]) => {
        const item = document.createElement("span");
        const sample = nodes.find((node) => shortCluster(node.cluster) === label);
        const chip = document.createElement("i");
        chip.className = "bt-swatch";
        chip.style.background = clusterColor(sample ? sample.cluster : "").getStyle();
        chip.style.height = "8px";
        item.appendChild(chip);
        item.appendChild(document.createTextNode(`${label} (${count})`));
        swatches.appendChild(item);
    });
    const line = document.createElement("span");
    const lineChip = document.createElement("i");
    lineChip.className = "bt-swatch";
    lineChip.style.background = "#8b949e";
    line.appendChild(lineChip);
    line.appendChild(document.createTextNode("Correlation"));
    swatches.appendChild(line);
    const lead = document.createElement("span");
    const leadChip = document.createElement("i");
    leadChip.className = "bt-swatch";
    leadChip.style.background = "#ffa657";
    lead.appendChild(leadChip);
    lead.appendChild(document.createTextNode("Lead arrow, from leader to follower"));
    swatches.appendChild(lead);
    legend.appendChild(swatches);
}

function applyDate() {
    const slider = document.getElementById("graph3d-date");
    const label = document.getElementById("graph3d-date-label");
    if (!days.length) {
        label.textContent = "No daily market file";
        return;
    }
    const index = Math.max(0, Math.min(days.length - 1, Number(slider.value) || 0));
    const day = days[index];
    const market = Number(day.avg_score);
    label.textContent = `${day.date}  market ${Number.isFinite(market) ? market.toFixed(3) : "n/a"}`;
    if (!nodeMesh) return;
    nodes.forEach((node, i) => {
        const score = node.series ? node.series.get(day.date) : undefined;
        if (score == null || Number.isNaN(score)) scratch.copy(node.base);
        else if (score >= 0) scratch.copy(node.base).lerp(positive, Math.min(1, score / 0.25) * 0.85);
        else scratch.copy(node.base).lerp(negative, Math.min(1, -score / 0.25) * 0.85);
        nodeMesh.setColorAt(i, scratch);
    });
    if (nodeMesh.instanceColor) nodeMesh.instanceColor.needsUpdate = true;
}

async function loadSeries(indexRows) {
    const available = new Set((indexRows || []).map((row) => row.symbol));
    const wanted = nodes
        .filter((node) => available.has(node.id))
        .sort((a, b) => b.count - a.count)
        .slice(0, MAX_SERIES);
    await Promise.all(wanted.map(async (node) => {
        try {
            const response = await fetch(`data/series/${encodeURIComponent(node.id)}.json`);
            if (!response.ok) return;
            const rows = await response.json();
            node.series = new Map(rows.map((row) => [row.date, row.avg_score]));
        } catch (error) {
            node.series = null;
        }
    }));
    applyDate();
}

function rebuild(payload, threshold) {
    const selected = selectGraph(payload.tickers, payload.correlations, payload.leadLag, threshold);
    if (!selected.symbols.length) {
        clearContent();
        document.getElementById("graph3d-legend").textContent = "No tickers sit above this correlation threshold.";
        return payload;
    }
    nodes = layoutNodes(selected.symbols, selected.edges, selected.arrows, selected.bySymbol);
    frameBox = new THREE.Box3();
    nodes.forEach((node) => {
        const pad = node.radius + 1.5;
        frameBox.expandByPoint(new THREE.Vector3(node.x - pad, node.y - pad, node.z - pad));
        frameBox.expandByPoint(new THREE.Vector3(node.x + pad, node.y + pad, node.z + pad));
    });
    drawGraph(selected.edges, selected.arrows);
    writeLegend(selected.edges, selected.arrows);
    applyPreset("iso");
    placeLabels();
    applyDate();
    document.querySelectorAll("#graph3d-presets .bt-btn").forEach((button) => {
        button.classList.toggle("active", button.dataset.preset === "iso");
    });
    return payload;
}

function bindControls(payload) {
    const threshold = document.getElementById("graph3d-threshold");
    const thresholdLabel = document.getElementById("graph3d-threshold-label");
    let timer = 0;
    threshold.addEventListener("input", () => {
        thresholdLabel.textContent = Number(threshold.value).toFixed(2);
        window.clearTimeout(timer);
        timer = window.setTimeout(() => {
            rebuild(payload, Number(threshold.value));
            loadSeries(payload.seriesIndex);
        }, 180);
    });

    const search = document.getElementById("graph3d-search");
    const find = () => {
        const query = search.value.trim().toUpperCase();
        if (!query) return;
        const node = nodes.find((item) => item.id === query);
        const status = document.getElementById("graph3d-status");
        if (!node) {
            status.textContent = `${query} is not in this view. Lower the correlation threshold or pick a linked ticker.`;
            return;
        }
        status.textContent = "";
        flyTo(node);
    };
    search.addEventListener("change", find);
    search.addEventListener("keydown", (event) => {
        if (event.key === "Enter") find();
    });

    const slider = document.getElementById("graph3d-date");
    slider.min = "0";
    slider.max = String(Math.max(days.length - 1, 0));
    slider.value = slider.max;
    slider.addEventListener("input", applyDate);

    document.getElementById("graph3d-presets").addEventListener("click", (event) => {
        const button = event.target.closest("[data-preset]");
        if (!button) return;
        applyPreset(button.dataset.preset);
        document.querySelectorAll("#graph3d-presets .bt-btn").forEach((el) => {
            el.classList.toggle("active", el === button);
        });
    });

    const canvas = renderer.domElement;
    const tip = document.getElementById("graph3d-tip");
    canvas.addEventListener("pointermove", (event) => {
        if (!nodeMesh) return;
        const rect = canvas.getBoundingClientRect();
        pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
        pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
        raycaster.setFromCamera(pointer, camera);
        const hit = raycaster.intersectObject(nodeMesh)[0];
        if (!hit || hit.instanceId == null || !nodes[hit.instanceId]) {
            tip.hidden = true;
            canvas.style.cursor = "grab";
            return;
        }
        const node = nodes[hit.instanceId];
        tip.replaceChildren();
        const lines = [
            node.id,
            node.sector || "No sector",
            `Cluster ${shortCluster(node.cluster)}`,
            `Reports ${node.count.toLocaleString()}`,
            `Average sentiment ${Number(node.sentiment).toFixed(3)}`
        ];
        lines.forEach((line, index) => {
            if (index) tip.appendChild(document.createElement("br"));
            tip.appendChild(document.createTextNode(line));
        });
        tip.hidden = false;
        tip.style.position = "fixed";
        tip.style.left = `${event.clientX + 14}px`;
        tip.style.top = `${event.clientY + 14}px`;
        canvas.style.cursor = "pointer";
    });
    canvas.addEventListener("pointerleave", () => {
        tip.hidden = true;
    });
    canvas.addEventListener("pointerdown", () => {
        fly.to = null;
        fly.t = 1;
    });
    canvas.addEventListener("click", (event) => {
        if (!nodeMesh) return;
        const rect = canvas.getBoundingClientRect();
        pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
        pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
        raycaster.setFromCamera(pointer, camera);
        const hit = raycaster.intersectObject(nodeMesh)[0];
        if (hit && nodes[hit.instanceId]) flyTo(nodes[hit.instanceId]);
    });
}

function ensureRenderer() {
    const canvas = document.getElementById("graph3d-canvas");
    scene = new THREE.Scene();
    scene.background = new THREE.Color("#0d1117");
    const stage = document.getElementById("graph3d-stage");
    camera = new THREE.PerspectiveCamera(48, stage.clientWidth / Math.max(1, stage.clientHeight), 0.1, 4000);
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.NoToneMapping;
    renderer.setClearColor(0x0d1117, 1);
    scene.add(new THREE.AmbientLight(0xffffff, 0.85));
    const key = new THREE.DirectionalLight(0xffffff, 1.05);
    key.position.set(40, 80, 30);
    scene.add(key);
    content = new THREE.Group();
    scene.add(content);
    controls = new OrbitControls(camera, canvas);
    controls.enableDamping = true;
    controls.dampingFactor = 0.08;
    resize();
}

async function loadPayload() {
    const names = ["tickers.json", "correlations.json", "lead_lag.json", "daily_market.json", "series_index.json"];
    const files = await Promise.all(names.map(async (name) => {
        const response = await fetch(`data/${name}`);
        if (!response.ok) throw new Error(`${name} returned ${response.status}`);
        return response.json();
    }));
    return {
        tickers: files[0],
        correlations: files[1],
        leadLag: files[2],
        dailyMarket: files[3],
        seriesIndex: files[4]
    };
}

window.updateGraph3d = function updateGraph3d() {
    if (!webglOk()) {
        showFallback("WebGL is not available in this browser, so the 3D market graph stays hidden. The D3 network tab is unchanged.");
        return;
    }
    if (renderer) {
        resize();
        startLoop();
        return;
    }
    if (loading) return;
    loading = true;
    loadPayload().then((payload) => {
        days = payload.dailyMarket || [];
        try {
            ensureRenderer();
        } catch (error) {
            loading = false;
            showFallback("WebGL is not available in this browser, so the 3D market graph stays hidden. The D3 network tab is unchanged.");
            return;
        }
        const threshold = Number(document.getElementById("graph3d-threshold").value) || 0.9;
        rebuild(payload, threshold);
        bindControls(payload);
        renderer.domElement.dataset.ready = "1";
        startLoop();
        loadSeries(payload.seriesIndex);
    }).catch((error) => {
        loading = false;
        showFallback(`The 3D market graph could not be drawn. ${error.message}`);
    });
};

window.addEventListener("resize", () => {
    if (renderer && document.getElementById("graph3d-view").classList.contains("active")) resize();
});
