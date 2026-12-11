import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";

const HEIGHT = 28;
const X_GAP = 2.4;
const Z_GAP = 1.7;

let renderer;
let scene;
let camera;
let controls;
let bars;
let records = [];
let presets = {};
let running = false;
let built = false;
let loading = false;

function webglOk() {
    try {
        const canvas = document.createElement("canvas");
        return Boolean(canvas.getContext("webgl2") || canvas.getContext("webgl"));
    } catch (error) {
        return false;
    }
}

function showFallback(message) {
    const node = document.getElementById("landscape-fallback");
    node.hidden = false;
    node.textContent = message;
    const canvas = document.getElementById("landscape-canvas");
    if (canvas) canvas.hidden = true;
}

function prettyQuarter(id) {
    const match = /^(\d{4})Q(\d)$/.exec(id || "");
    return match ? `${match[1]} Q${match[2]}` : id;
}

function colorForReturn(value) {
    const t = Math.max(-1, Math.min(1, value / 0.12));
    const color = new THREE.Color("#8b949e");
    if (t >= 0) color.lerp(new THREE.Color("#3fb950"), t);
    else color.lerp(new THREE.Color("#f85149"), -t);
    return color;
}

function fillTip(lines) {
    const tip = document.getElementById("landscape-tip");
    tip.replaceChildren();
    lines.forEach((line, index) => {
        if (index) tip.appendChild(document.createElement("br"));
        tip.appendChild(document.createTextNode(line));
    });
}

function resize() {
    const stage = document.getElementById("landscape-stage");
    const width = Math.max(1, stage.clientWidth);
    const height = Math.max(1, stage.clientHeight);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(width, height, false);
}

function fitCamera(box, direction) {
    const sphere = box.getBoundingSphere(new THREE.Sphere());
    const radius = Math.max(sphere.radius, 1);
    const vFov = camera.fov * Math.PI / 180;
    const hFov = 2 * Math.atan(Math.tan(vFov / 2) * Math.max(camera.aspect, 0.5));
    const dist = (radius / Math.sin(Math.min(vFov, hFov) / 2)) * 1.12;
    const dir = direction.clone().normalize();
    camera.position.copy(sphere.center).add(dir.multiplyScalar(dist));
    controls.target.copy(sphere.center);
    controls.update();
}

function applyPreset(name) {
    const preset = presets[name] || presets.iso;
    const tip = document.getElementById("landscape-tip");
    if (tip) tip.hidden = true;
    fitCamera(preset.box, preset.direction);
}

function frame() {
    if (!document.getElementById("landscape-view").classList.contains("active")) {
        running = false;
        return;
    }
    controls.update();
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
}

function startLoop() {
    if (running) return;
    running = true;
    requestAnimationFrame(frame);
}

function pointerAt(event) {
    const canvas = renderer.domElement;
    const rect = canvas.getBoundingClientRect();
    return new THREE.Vector2(
        ((event.clientX - rect.left) / rect.width) * 2 - 1,
        -((event.clientY - rect.top) / rect.height) * 2 + 1
    );
}

function bindHover() {
    const canvas = renderer.domElement;
    const tip = document.getElementById("landscape-tip");
    const raycaster = new THREE.Raycaster();
    canvas.addEventListener("pointermove", (event) => {
        if (!bars) return;
        raycaster.setFromCamera(pointerAt(event), camera);
        const hit = raycaster.intersectObject(bars)[0];
        if (!hit || hit.instanceId == null || !records[hit.instanceId]) {
            tip.hidden = true;
            canvas.style.cursor = "grab";
            return;
        }
        const record = records[hit.instanceId];
        const pct = `${(record.value * 100).toFixed(2)}%`;
        fillTip([
            record.name,
            prettyQuarter(record.quarter),
            `Return ${pct}`,
            record.verdict || ""
        ]);
        tip.hidden = false;
        tip.style.left = `${event.clientX + 14}px`;
        tip.style.top = `${event.clientY + 14}px`;
        canvas.style.cursor = "pointer";
    });
    canvas.addEventListener("pointerleave", () => {
        tip.hidden = true;
    });
}

function bindPresets() {
    document.getElementById("landscape-presets").addEventListener("click", (event) => {
        const button = event.target.closest("[data-preset]");
        if (!button || !controls) return;
        applyPreset(button.dataset.preset);
        document.querySelectorAll("#landscape-presets .bt-btn").forEach((el) => {
            el.classList.toggle("active", el === button);
        });
    });
}

function writeLegend(rows, quarters) {
    const legend = document.getElementById("landscape-legend");
    const names = rows.map((row, index) => `${index + 1}. ${row.name}`).join(" | ");
    const first = prettyQuarter(quarters[0]);
    const last = prettyQuarter(quarters[quarters.length - 1]);
    legend.textContent = `Left to right is the strategy. Depth is the quarter, from ${first} at the back to ${last} at the front. Height is the out-of-sample return, above the grid when positive and below it when negative. ${names}`;
}

function buildScene(payload) {
    const canvas = document.getElementById("landscape-canvas");
    scene = new THREE.Scene();
    scene.background = new THREE.Color("#0d1117");
    const stage = document.getElementById("landscape-stage");
    camera = new THREE.PerspectiveCamera(42, stage.clientWidth / Math.max(1, stage.clientHeight), 0.1, 400);
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.NoToneMapping;
    renderer.setClearColor(0x0d1117, 1);

    scene.add(new THREE.AmbientLight(0xffffff, 0.78));
    const key = new THREE.DirectionalLight(0xffffff, 1.2);
    key.position.set(24, 40, 18);
    scene.add(key);
    const fill = new THREE.DirectionalLight(0x9ecbff, 0.35);
    fill.position.set(-18, 12, -10);
    scene.add(fill);

    const rows = payload.rows || [];
    const quarters = payload.quarters || [];
    records = [];
    rows.forEach((row, strategyIndex) => {
        (row.returns || []).forEach((value, quarterIndex) => {
            if (value == null || Number.isNaN(Number(value))) return;
            if (quarterIndex >= quarters.length) return;
            records.push({
                name: row.name,
                verdict: row.verdict,
                quarter: quarters[quarterIndex],
                strategyIndex,
                quarterIndex,
                value: Number(value)
            });
        });
    });

    const strategies = Math.max(rows.length, 1);
    const quarterCount = Math.max(quarters.length, 1);
    const x0 = -((strategies - 1) * X_GAP) / 2;
    const z0 = -((quarterCount - 1) * Z_GAP) / 2;
    const dummy = new THREE.Object3D();
    const geometry = new THREE.BoxGeometry(1, 1, 1);
    const material = new THREE.MeshStandardMaterial({
        color: 0xffffff,
        roughness: 0.48,
        metalness: 0.04
    });
    bars = new THREE.InstancedMesh(geometry, material, Math.max(records.length, 1));
    bars.frustumCulled = false;
    records.forEach((record, index) => {
        const height = record.value * HEIGHT;
        const size = Math.max(Math.abs(height), 0.06);
        dummy.position.set(
            x0 + record.strategyIndex * X_GAP,
            height / 2,
            z0 + record.quarterIndex * Z_GAP
        );
        dummy.scale.set(1.45, size, 1.05);
        dummy.rotation.set(0, 0, 0);
        dummy.updateMatrix();
        bars.setMatrixAt(index, dummy.matrix);
        bars.setColorAt(index, colorForReturn(record.value));
    });
    bars.instanceMatrix.needsUpdate = true;
    if (bars.instanceColor) bars.instanceColor.needsUpdate = true;
    scene.add(bars);

    const span = Math.max(strategies * X_GAP, quarterCount * Z_GAP) + 8;
    const grid = new THREE.GridHelper(span, 16, 0x484f58, 0x21262d);
    scene.add(grid);

    let yMin = 0;
    let yMax = 0;
    records.forEach((record) => {
        const height = record.value * HEIGHT;
        yMin = Math.min(yMin, height);
        yMax = Math.max(yMax, height);
    });
    const field = new THREE.Box3(
        new THREE.Vector3(x0 - 1.6, yMin, z0 - 1.4),
        new THREE.Vector3(x0 + (strategies - 1) * X_GAP + 1.6, Math.max(yMax, 0.5), z0 + (quarterCount - 1) * Z_GAP + 1.4)
    );
    presets = {
        iso: { box: field, direction: new THREE.Vector3(1, 0.72, 1) },
        front: { box: field, direction: new THREE.Vector3(0, 0.38, 1) },
        top: { box: field, direction: new THREE.Vector3(0, 1, 0.001) }
    };

    controls = new OrbitControls(camera, canvas);
    controls.enableDamping = true;
    controls.dampingFactor = 0.08;
    controls.target.set(0, 0.5, 0);
    resize();
    applyPreset("iso");
    writeLegend(rows, quarters);
    bindHover();
    canvas.dataset.ready = "1";
    built = true;
    startLoop();
}

async function loadAndBuild() {
    const response = await fetch("data/backtest_quarters.json");
    if (!response.ok) {
        showFallback("This export has no quarterly backtest file yet. The D3 charts on the Backtest tab still load when that tab is opened.");
        return;
    }
    const payload = await response.json();
    if (!payload.rows || !payload.rows.length) {
        showFallback("The quarterly backtest file has no strategy rows.");
        return;
    }
    buildScene(payload);
}

window.updateLandscape = function updateLandscape() {
    if (!webglOk()) {
        showFallback("WebGL is not available in this browser, so the 3D landscape stays hidden. The D3 charts on the Backtest tab are unchanged.");
        return;
    }
    if (!built) {
        if (loading) return;
        loading = true;
        loadAndBuild().catch((error) => {
            loading = false;
            showFallback(`The 3D landscape could not be drawn. ${error.message}`);
        });
        return;
    }
    resize();
    startLoop();
};

bindPresets();
window.addEventListener("resize", () => {
    if (built && document.getElementById("landscape-view").classList.contains("active")) resize();
});
