const API = location.protocol === "file:" ? "http://127.0.0.1:8000" : "";
const $ = (id) => document.getElementById(id);
const fmt = new Intl.NumberFormat("en-PK");
let options = null;

// theme
const root = document.documentElement;
root.dataset.theme = localStorage.getItem("theme") || "dark";
$("theme").onclick = () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try { localStorage.setItem("theme", root.dataset.theme); } catch (e) {}
};

// health dot
async function checkHealth() {
  const s = $("status");
  try {
    const r = await fetch(API + "/health");
    const ok = (await r.json()).status === "ready";
    s.className = "status " + (ok ? "ok" : "");
    s.lastElementChild.textContent = ok ? "API ready" : "Starting…";
  } catch {
    s.className = "status bad";
    s.lastElementChild.textContent = "API offline";
  }
}

// load allowed choices from GET /options
async function loadOptions() {
  try {
    const r = await fetch(API + "/options");
    options = await r.json();
    $("cars").innerHTML = options.cars.map((c, i) => `
      <label class="car"><input type="radio" name="car" value="${c.id}" ${i === 0 ? "" : ""}>
      <span><small>${c.brand}</small><b>${c.label}</b></span></label>`).join("");
    const pre = options.cars.find((c) => c.id === "Civic") || options.cars[0];
    document.querySelector(`input[name=car][value="${pre.id}"]`).checked = true;
  } catch {
    $("cars").innerHTML = "<p class='error'>Could not load car choices. Is the API running?</p>";
  }
}

// keep slider and number box in sync
const km = $("km"), kmRange = $("kmRange"), year = $("year");
year.oninput = () => ($("yearOut").textContent = year.value);
kmRange.oninput = () => (km.value = kmRange.value);
km.oninput = () => (kmRange.value = Math.min(km.value || 0, 300000));

function countUp(el, to) {
  const t0 = performance.now(), dur = 900;
  const step = (t) => {
    const p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
    el.textContent = fmt.format(Math.round(to * e));
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}

$("form").onsubmit = async (e) => {
  e.preventDefault();
  const err = $("error"), btn = $("go");
  err.hidden = true;
  const carEl = document.querySelector("input[name=car]:checked");
  if (!carEl) return showError("Please choose a car first.");
  if (km.value === "" || +km.value < 0) return showError("Enter the mileage in km (0 or more).");

  const body = { model: carEl.value, year: +year.value, km: Math.round(+km.value),
                 fuel: document.querySelector("input[name=fuel]:checked").value };
  btn.disabled = true; btn.classList.add("loading");
  try {
    const r = await fetch(API + "/predict", { method: "POST",
      headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const data = await r.json();
    if (!r.ok) {
      const d = data.detail;
      throw new Error(Array.isArray(d) ? d.map((x) => x.loc.slice(-1) + ": " + x.msg).join(" · ") : d || "Request failed.");
    }
    show(data, carEl.value);
  } catch (ex) {
    showError(ex.message.includes("fetch") ? "Cannot reach the API. Start it with: uvicorn api.main:app" : ex.message);
  } finally {
    btn.disabled = false; btn.classList.remove("loading");
  }
};

function showError(msg) { const e = $("error"); e.textContent = msg; e.hidden = false; }

function show(d, id) {
  const c = options.cars.find((x) => x.id === id);
  $("empty").hidden = true; $("filled").hidden = false;
  $("carName").textContent = `${c.brand} ${c.label} · ${year.value} · ${fmt.format(km.value)} km`;
  countUp($("price"), d.estimate_pkr);
  $("lakh").textContent = `≈ ${d.estimate_lakh.toFixed(2)} lakh`;
  $("low").textContent = "PKR " + fmt.format(d.low_pkr);
  $("high").textContent = "PKR " + fmt.format(d.high_pkr);
  const span = d.high_pkr - d.low_pkr || 1;
  const pos = ((d.estimate_pkr - d.low_pkr) / span) * 100;
  $("fill").style.width = "100%";
  $("dot").style.left = "0%";
  requestAnimationFrame(() => requestAnimationFrame(() => ($("dot").style.left = pos + "%")));
  $("warn").hidden = !d.warning;
  $("warnText").textContent = d.warning || "";
  $("fine").textContent = `Typical error of this model: about ±${options.mae_lakh} lakh (R² ${options.r2}).`;
  if (innerWidth < 860) $("result").scrollIntoView({ behavior: "smooth", block: "start" });
}

checkHealth(); setInterval(checkHealth, 15000); loadOptions();
