"use strict";

const el = id => document.getElementById(id);
const client = sessionStorage.client || (sessionStorage.client = crypto.randomUUID().replaceAll("-", ""));
let state = {};
let timer;
let busy = false;
let hiddenDuringRequest = false;

function text(id, value) {
  el(id).textContent = value;
}

function clearCase() {
  document.querySelectorAll("form").forEach(form => form.reset());
  for (const id of ["symptom", "output", "path"]) text(id, "");
}

function render(data, op) {
  const changed = state.phase !== data.phase;
  state = data;
  clearInterval(timer);
  el("case").hidden = state.phase !== "active";
  el("guide").hidden = !el("case").hidden;
  el("start").hidden = state.phase !== "ready";
  el("resume").hidden = state.phase !== "occupied";

  if (state.phase !== "active") {
    clearCase();
    const messages = {
      locked: "Sesi terkunci. Muat ulang halaman setelah koordinator mengonfirmasi kesiapan sesi.",
      occupied: "Kasus masih berjalan di tab lain. Kembali ke tab tersebut. Jika tab hilang, hubungi koordinator sebelum mengambil alih.",
      ready: `${state.completed} dari 4 kasus telah berakhir. Mulai saat Anda siap.`,
      done: `Keempat kasus telah berakhir. Kedua salinan telah diperiksa. Catat dan sampaikan hanya kode selesai ${state.completion_code} kepada koordinator.`
    };
    text("status", messages[state.phase]);
    text("start", `Mulai kasus ${state.completed + 1} dari 4`);
    if (changed) el("guide").querySelector("h1").focus();
    return;
  }

  if (changed) {
    text("number", `Kasus ${state.completed} dari 4`);
    text("symptom", state.symptom);
    el("path").replaceChildren(...state.paths.map(path => new Option(path, path)));
    el("number").focus();
  }
  if (data.output !== undefined) {
    text("output", data.output);
    el("output").scrollTop = 0;
    delete state.output;
  }
  el("identify").hidden = state.identified;
  el("saved").hidden = !state.identified;
  el("finish").disabled = !state.identified;
  if (op === "identify") el("diagnosis").focus();
  for (const flag of ["assisted", "ssh"]) {
    el(flag).disabled = el(flag).checked = state[flag];
  }
  const until = performance.now() + state.remaining_ms;
  function tick() {
    const seconds = Math.max(0, Math.ceil((until - performance.now()) / 1000));
    text("clock", Math.floor(seconds / 60) + ":" + String(seconds % 60).padStart(2, "0"));
    if (!seconds && !busy) request("open");
  }
  timer = setInterval(tick, 250);
  tick();
}

async function request(op, fields = {}) {
  if (busy) return;
  busy = true;
  const controls = document.querySelectorAll("button:enabled, input[type=checkbox]:enabled");
  controls.forEach(control => control.disabled = true);
  el("notice").hidden = true;
  try {
    const response = await fetch("/command", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({op, client, sequence: state.sequence, ...fields}),
      keepalive: op === "interrupt",
      signal: AbortSignal.timeout(6000)
    });
    if (!response.ok) throw new Error();
    const data = await response.json();
    controls.forEach(control => control.disabled = false);
    render(data, op);
  } catch {
    clearInterval(timer);
    text("notice", "Status belum terkonfirmasi. Muat ulang halaman dan laporkan waktu serta jenis gangguan kepada koordinator. Waktu kasus tetap berjalan.");
    el("notice").hidden = false;
    el("case").inert = true;
    el("guide").inert = true;
  } finally {
    busy = false;
    if (hiddenDuringRequest && state.phase === "active" && el("notice").hidden) {
      hiddenDuringRequest = false;
      request("interrupt");
    }
  }
}

document.querySelectorAll("[data-op]").forEach(button => {
  button.onclick = () => request(button.dataset.op);
});
for (const flag of ["assisted", "ssh"]) {
  el(flag).onchange = () => request(flag);
}
for (const form of document.forms) {
  form.onsubmit = event => {
    event.preventDefault();
    const fields = {};
    for (const input of form.querySelectorAll("select,textarea,input[required]")) {
      if (!input.value.trim()) {
        input.focus();
        return;
      }
      fields[input.id] = input.value;
    }
    request(form.id, fields);
  };
}
document.addEventListener("visibilitychange", () => {
  if (state.phase !== "active") return;
  if (document.hidden) {
    if (busy) hiddenDuringRequest = true;
    else request("interrupt");
  } else {
    request("open");
  }
});
window.addEventListener("pageshow", event => {
  if (event.persisted) location.reload();
});
request("open");
