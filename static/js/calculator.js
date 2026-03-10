const appConfig = {
  calculatorApi: document.body.dataset.calculatorApi,
  graphDataApi: document.body.dataset.graphDataApi,
  awrPolarApi: document.body.dataset.awrPolarApi,
  cstPolarPlotApi: document.body.dataset.cstPolarPlotApi,
};

const calcForm = document.getElementById("calcForm");
const resultArea = document.getElementById("resultArea");
const freqSelect = document.getElementById("freqSelect");
const awrPolarPlotWrap = document.getElementById("awrPolarPlotWrap");
const cstPolarPlotWrap = document.getElementById("cstPolarPlotWrap");
const cstPolarPlotImg = document.getElementById("cstPolarPlotImg");
const polarCharts = {};
const lineCharts = {};
const POLAR_NS = "http://www.w3.org/2000/svg";
const POLAR_ANGLES = [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330];

function setResultMessage(text) {
  if (!resultArea) return;
  resultArea.classList.remove("result-list");
  resultArea.classList.add("b-placeholder");
  resultArea.textContent = text;
}

function renderResults(hasil) {
  if (!resultArea) return;
  resultArea.classList.remove("b-placeholder");
  resultArea.classList.add("result-list");
  resultArea.innerHTML = `
    <div class="r"><span>Wf</span><b>${hasil.wf.toFixed(2)} mm</b></div>
    <div class="r"><span>lf</span><b>${hasil.lf_mm.toFixed(2)} mm</b></div>
    <div class="r"><span>a</span><b>${hasil.a_mm.toFixed(2)} mm</b></div>
    <div class="r"><span>wg</span><b>${hasil.wg_mm.toFixed(2)} mm</b></div>
    <div class="r"><span>lg</span><b>${hasil.lg_mm.toFixed(2)} mm</b></div>
    <div class="r"><span>Ht</span><b>${hasil.ht_mm.toFixed(2)} mm</b></div>
  `;
}

async function fetchJson(url, fallbackMessage) {
  const response = await fetch(url);
  const json = await response.json();
  if (!response.ok || !json.ok) {
    throw new Error(json.message || fallbackMessage);
  }
  return json;
}

function hexToRgba(hex, alpha) {
  if (!hex) return `rgba(31,122,140,${alpha})`;
  let value = hex.trim();
  if (value.startsWith("#")) value = value.slice(1);
  if (value.length === 3) {
    value = value.split("").map((c) => c + c).join("");
  }
  const intVal = parseInt(value, 16);
  if (!Number.isFinite(intVal) || value.length !== 6) {
    return `rgba(31,122,140,${alpha})`;
  }
  const r = (intVal >> 16) & 255;
  const g = (intVal >> 8) & 255;
  const b = intVal & 255;
  return `rgba(${r}, ${g}, ${b}, ${alpha})`;
}

function createLineChart(container, data, opts = {}) {
  if (!container) return null;
  container.innerHTML = "";

  const canvas = document.createElement("canvas");
  canvas.className = "chart-canvas";
  container.appendChild(canvas);

  const ctx = canvas.getContext("2d");
  let options = Object.assign({}, opts);
  const baseColor = options.color || "#1f7a8c";
  const toPoints = (arr) => (arr || []).map((item) => ({ x: item[0], y: item[1] }));

  const chart = new Chart(ctx, {
    type: "line",
    data: {
      datasets: [{
        data: toPoints(data),
        borderColor: baseColor,
        backgroundColor: hexToRgba(baseColor, 0.18),
        pointRadius: 0,
        pointHoverRadius: 4,
        borderWidth: 2,
        tension: 0.25,
        fill: "origin",
      }],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      animation: false,
      scales: {
        x: {
          type: "linear",
          title: {
            display: true,
            text: `X: ${options.xLabel || "GHz"}`,
          },
          ticks: { maxTicksLimit: 6 },
          grid: { color: "rgba(0,0,0,0.06)" },
        },
        y: {
          title: {
            display: !!options.yLabel,
            text: options.yLabel ? `Y: ${options.yLabel}` : "",
          },
          ticks: { maxTicksLimit: 6 },
          grid: { color: "rgba(0,0,0,0.06)" },
        },
      },
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label(context) {
              const xv = (context.parsed.x ?? 0).toFixed(3);
              const yv = (context.parsed.y ?? 0).toFixed(3);
              return `X: ${xv} ${options.xLabel || "GHz"} | Y: ${yv} ${options.yLabel || ""}`.trim();
            },
          },
        },
      },
      interaction: { intersect: false, mode: "nearest" },
    },
  });

  return {
    update(newData, newOpts) {
      options = Object.assign(options, newOpts || {});
      const activeColor = options.color || baseColor;
      chart.data.datasets[0].data = toPoints(newData || []);
      chart.data.datasets[0].borderColor = activeColor;
      chart.data.datasets[0].backgroundColor = hexToRgba(activeColor, 0.18);
      chart.options.scales.x.title.text = `X: ${options.xLabel || "GHz"}`;
      chart.options.scales.y.title.display = !!options.yLabel;
      chart.options.scales.y.title.text = options.yLabel ? `Y: ${options.yLabel}` : "";
      chart.update();
    },
  };
}

function createSvgNode(tag, attrs = {}) {
  const node = document.createElementNS(POLAR_NS, tag);
  Object.entries(attrs).forEach(([key, value]) => node.setAttribute(key, String(value)));
  return node;
}

function polarToCartesian(thetaDeg, value, radialMin, radialMax, center, radius) {
  const safeMax = radialMax > radialMin ? radialMax : radialMin + 1;
  const ratio = (value - radialMin) / (safeMax - radialMin);
  const scaledRadius = Math.max(0, Math.min(1, ratio)) * radius;
  const angle = (thetaDeg - 90) * Math.PI / 180;
  return {
    x: center.x + scaledRadius * Math.cos(angle),
    y: center.y + scaledRadius * Math.sin(angle),
  };
}

function buildPolarPath(points, radialMin, radialMax, center, radius) {
  return points.map((point, index) => {
    const pos = polarToCartesian(point[0], point[1], radialMin, radialMax, center, radius);
    return `${index === 0 ? "M" : "L"} ${pos.x.toFixed(2)} ${pos.y.toFixed(2)}`;
  }).join(" ");
}

function ensurePolarChart(container) {
  const key = container.id;
  if (polarCharts[key]) return polarCharts[key];

  container.innerHTML = "";
  const tooltip = document.createElement("div");
  tooltip.className = "chart-tooltip";
  tooltip.style.display = "none";

  const stats = document.createElement("div");
  stats.className = "polar-stats";

  const svg = createSvgNode("svg", {
    viewBox: "0 0 420 420",
    class: "polar-chart-svg",
    "aria-label": "Grafik polar",
  });

  container.appendChild(svg);
  container.appendChild(stats);
  container.appendChild(tooltip);

  polarCharts[key] = { svg, tooltip, stats };
  return polarCharts[key];
}

function renderPolarChart(container, payload, theme) {
  if (!container) return;
  const chart = ensurePolarChart(container);
  const { svg, tooltip, stats } = chart;
  const center = { x: 210, y: 210 };
  const radius = 150;
  const radialMin = Number(payload.radialMin ?? -15);
  const radialMax = Number(payload.radialMax ?? 10);
  const radialDtick = Number(payload.radialDtick ?? 5);
  const points = payload.points || [];
  const markerPoints = payload.markerPoints || [];

  svg.innerHTML = "";
  stats.innerHTML = "";
  tooltip.style.display = "none";

  svg.appendChild(createSvgNode("circle", {
    cx: center.x,
    cy: center.y,
    r: radius + 18,
    fill: theme.bg,
  }));

  for (let tick = radialMin; tick <= radialMax + 0.001; tick += radialDtick) {
    const gridRadius = ((tick - radialMin) / (radialMax - radialMin || 1)) * radius;
    svg.appendChild(createSvgNode("circle", {
      cx: center.x,
      cy: center.y,
      r: gridRadius,
      fill: "none",
      stroke: theme.grid,
      "stroke-width": 1,
    }));
    const label = createSvgNode("text", {
      x: center.x + 6,
      y: center.y - gridRadius - 6,
      fill: theme.label,
      "font-size": 10,
    });
    label.textContent = tick.toFixed(0);
    svg.appendChild(label);
  }

  for (const angle of POLAR_ANGLES) {
    const end = polarToCartesian(angle, radialMax, radialMin, radialMax, center, radius);
    svg.appendChild(createSvgNode("line", {
      x1: center.x,
      y1: center.y,
      x2: end.x,
      y2: end.y,
      stroke: theme.grid,
      "stroke-width": 1,
    }));

    const labelPos = polarToCartesian(angle, radialMax + (radialMax - radialMin) * 0.08, radialMin, radialMax, center, radius);
    const label = createSvgNode("text", {
      x: labelPos.x,
      y: labelPos.y,
      fill: theme.label,
      "font-size": 11,
      "text-anchor": "middle",
      "dominant-baseline": "middle",
    });
    label.textContent = `${angle}`;
    svg.appendChild(label);
  }

  if (points.length) {
    svg.appendChild(createSvgNode("path", {
      d: buildPolarPath(points, radialMin, radialMax, center, radius),
      fill: "none",
      stroke: theme.line,
      "stroke-width": 2.5,
      "stroke-linejoin": "round",
      "stroke-linecap": "round",
    }));
  }

  for (const point of markerPoints) {
    const pos = polarToCartesian(point[0], point[1], radialMin, radialMax, center, radius);
    svg.appendChild(createSvgNode("circle", {
      cx: pos.x,
      cy: pos.y,
      r: 3.2,
      fill: theme.line,
      stroke: "#ffffff",
      "stroke-width": 1,
    }));
  }

  for (const point of points) {
    const pos = polarToCartesian(point[0], point[1], radialMin, radialMax, center, radius);
    const hit = createSvgNode("circle", {
      cx: pos.x,
      cy: pos.y,
      r: 6,
      fill: "transparent",
      style: "cursor:pointer",
    });
    hit.addEventListener("mouseenter", (event) => {
      const rect = container.getBoundingClientRect();
      tooltip.style.display = "block";
      tooltip.style.left = `${event.clientX - rect.left}px`;
      tooltip.style.top = `${event.clientY - rect.top}px`;
      tooltip.textContent = `Sudut: ${point[0].toFixed(0)} deg | Gain: ${point[1].toFixed(3)} dB`;
    });
    hit.addEventListener("mousemove", (event) => {
      const rect = container.getBoundingClientRect();
      tooltip.style.left = `${event.clientX - rect.left}px`;
      tooltip.style.top = `${event.clientY - rect.top}px`;
    });
    hit.addEventListener("mouseleave", () => {
      tooltip.style.display = "none";
    });
    svg.appendChild(hit);
  }

  const title = createSvgNode("text", {
    x: center.x,
    y: 24,
    fill: theme.title,
    "font-size": 15,
    "font-weight": 700,
    "text-anchor": "middle",
  });
  title.textContent = payload.title || "Pola Radiasi";
  svg.appendChild(title);

  const legend = document.createElement("div");
  legend.className = "polar-stats-line";
  legend.textContent = payload.legend || "";
  stats.appendChild(legend);

  if (payload.stats) {
    const entries = [
      `Main lobe: ${payload.stats.mainLobeMag.toFixed(2)} dBi`,
      `Arah: ${payload.stats.mainLobeDir.toFixed(1)} deg`,
      `Lebar 3 dB: ${payload.stats.angleWidth3db.toFixed(1)} deg`,
    ];
    entries.forEach((text) => {
      const row = document.createElement("div");
      row.className = "polar-stats-line";
      row.textContent = text;
      stats.appendChild(row);
    });
  }
}

async function updateLineCharts(freq) {
  const tasks = [
    { id: "chartAwrReturnLoss", source: "awr", kind: "rl" },
    { id: "chartAwrVswr", source: "awr", kind: "vswr" },
    { id: "chartCstReturnLoss", source: "cst", kind: "rl" },
    { id: "chartCstVswr", source: "cst", kind: "vswr" },
  ];
  const rootStyles = getComputedStyle(document.documentElement);
  const awrColor = rootStyles.getPropertyValue("--accent-deep").trim() || "#0d3b66";
  const cstColor = rootStyles.getPropertyValue("--sun").trim() || "#f4d35e";

  await Promise.all(tasks.map(async (task) => {
    const el = document.getElementById(task.id);
    if (!el) return;
    try {
      const params = new URLSearchParams({
        source: task.source,
        kind: task.kind,
        freq: String(freq),
      });
      const res = await fetchJson(
        `${appConfig.graphDataApi}?${params.toString()}`,
        "Gagal memuat data grafik."
      );
      const options = {
        xLabel: res.xLabel || "GHz",
        yLabel: res.yLabel || (task.kind === "rl" ? "dB" : "VSWR"),
        color: task.source === "awr" ? awrColor : cstColor,
      };
      if (!lineCharts[task.id]) lineCharts[task.id] = createLineChart(el, res.series, options);
      else lineCharts[task.id].update(res.series, options);
    } catch (error) {
      el.innerHTML = '<div class="b-placeholder">Data tidak ditemukan</div>';
    }
  }));
}

async function updateAwrPolarPlotForFreq(freq) {
  if (!awrPolarPlotWrap) return;
  try {
    const payload = await fetchJson(
      `${appConfig.awrPolarApi}?freq=${encodeURIComponent(freq)}&t=${Date.now()}`,
      "Gagal memuat pola radiasi AWR."
    );
    renderPolarChart(awrPolarPlotWrap, payload, {
      bg: "#f7fbff",
      grid: "rgba(48,122,204,0.24)",
      line: "#0d3b66",
      label: "#0d3b66",
      title: "#0d3b66",
    });
  } catch (error) {
    awrPolarPlotWrap.innerHTML = `<div class="b-placeholder">${error.message || "Data Gain /awr tidak ditemukan"}</div>`;
  }
}

function updateCstPolarPlotForFreq(freq) {
  if (!cstPolarPlotWrap || !cstPolarPlotImg) return;
  cstPolarPlotWrap.innerHTML = "";
  cstPolarPlotWrap.appendChild(cstPolarPlotImg);
  cstPolarPlotImg.style.display = "block";
  cstPolarPlotImg.src = `${appConfig.cstPolarPlotApi}?freq=${encodeURIComponent(freq)}&t=${Date.now()}`;
  cstPolarPlotImg.onerror = () => {
    cstPolarPlotWrap.innerHTML = '<div class="b-placeholder">Data CST tidak ditemukan</div>';
  };
}

async function refreshOutputs(freqValue) {
  const freq = parseFloat(freqValue);
  if (!Number.isFinite(freq)) return;
  await Promise.all([
    updateLineCharts(freq),
    updateAwrPolarPlotForFreq(freq),
    Promise.resolve(updateCstPolarPlotForFreq(freq)),
  ]);
}

if (calcForm) {
  calcForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    const formData = new FormData(calcForm);
    try {
      const response = await fetch(appConfig.calculatorApi, {
        method: "POST",
        body: formData,
      });
      const data = await response.json();
      if (!response.ok || !data.ok) {
        setResultMessage(data.message || "Gagal menghitung.");
        return;
      }
      renderResults(data.hasil);
      await refreshOutputs(freqSelect?.value);
    } catch (error) {
      setResultMessage("Gagal menghubungi server.");
    }
  });
}

if (freqSelect) {
  freqSelect.addEventListener("change", async () => {
    await refreshOutputs(freqSelect.value);
  });
  refreshOutputs(freqSelect.value);
}
