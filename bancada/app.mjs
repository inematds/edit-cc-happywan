import { buscarQuadro, montarLinha, validarPlano } from "./plano.mjs";
import { exemplo } from "./exemplo.mjs";

const video = document.querySelector("video");
const graphic = document.querySelector("#grafico");
const decisions = document.querySelector("#cortes");
const status = document.querySelector("#estado");
const edited = document.querySelector("#editado");
const counter = document.querySelector("#contador");
const sourcePicker = document.querySelector("#video");
const original = video.dataset.demo;
let demoUrl;
let sourceUrl;
let plan = structuredClone(exemplo);
let keeps;

function updateFrame() {
  const time = video.currentTime;
  const active = edited.checked && buscarQuadro(keeps, time);
  if (edited.checked && !active && time < plan.duracao) {
    const next = keeps.find(segment => segment.de > time);
    if (next) {
      video.currentTime = next.de;
      return;
    }
    video.pause();
  }
  const overlay = active && plan.graficos.find(item => item.de <= time && time < item.ate);
  graphic.textContent = overlay ? overlay.texto : "";
  graphic.hidden = !overlay;
  const last = keeps.at(-1);
  const outputTime = active ? active.saida + time - active.de : last.saida + last.ate - last.de;
  counter.textContent = `${(edited.checked ? outputTime : time).toFixed(1)} s`;
}

function renderPlan() {
  keeps = montarLinha(plan);
  const last = keeps.at(-1);
  const runtime = last.saida + last.ate - last.de;
  status.textContent = `${plan.duracao.toFixed(1)} s de origem · ${runtime.toFixed(1)} s com cortes aprovados`;
  decisions.replaceChildren(...plan.cortes.map(cut => {
    const label = document.createElement("label");
    const input = document.createElement("input");
    input.type = "checkbox";
    input.checked = cut.aprovado;
    input.addEventListener("change", () => {
      cut.aprovado = input.checked;
      try {
        renderPlan();
        updateFrame();
        decisions.querySelectorAll("input")[plan.cortes.indexOf(cut)].focus();
      } catch (error) {
        cut.aprovado = !input.checked;
        input.checked = cut.aprovado;
        status.textContent = error.message;
      }
    });
    label.append(input, ` ${cut.de}–${cut.ate} s · ${cut.motivo}`);
    return label;
  }));
}

function setPlan(next) {
  validarPlano(next);
  if (Number.isFinite(video.duration) && Math.abs(video.duration - next.duracao) > 0.15) {
    throw new Error("A duração do plano precisa corresponder à do vídeo carregado.");
  }
  plan = structuredClone(next);
  renderPlan();
  updateFrame();
}

video.addEventListener("timeupdate", updateFrame);
video.addEventListener("play", () => {
  if (edited.checked && video.currentTime >= keeps.at(-1).ate) video.currentTime = keeps[0].de;
  updateFrame();
});
video.addEventListener("seeked", updateFrame);
video.addEventListener("loadedmetadata", () => {
  if (!Number.isFinite(video.duration)) return;
  setPlan(sourceUrl ? { duracao: video.duration, cortes: [], graficos: [] } : exemplo);
});
video.addEventListener("error", () => {
  status.textContent = "O navegador não conseguiu abrir o vídeo.";
});
edited.addEventListener("change", () => {
  video.currentTime = edited.checked ? keeps[0].de : 0;
  updateFrame();
});
sourcePicker.addEventListener("change", () => {
  const file = sourcePicker.files[0];
  if (!file) return;
  video.pause();
  if (sourceUrl) URL.revokeObjectURL(sourceUrl);
  sourceUrl = URL.createObjectURL(file);
  video.src = sourceUrl;
});
document.querySelector("#plano").addEventListener("change", async event => {
  const file = event.target.files[0];
  if (!file) return;
  try {
    setPlan(JSON.parse(await file.text()));
  } catch (error) {
    status.textContent = error.message;
  } finally {
    event.target.value = "";
  }
});
document.querySelector("#exportar").addEventListener("click", () => {
  const file = new Blob([JSON.stringify(plan, null, 2) + "\n"], { type: "application/json" });
  const url = URL.createObjectURL(file);
  const link = document.createElement("a");
  link.href = url;
  link.download = "plano-edicao.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
document.querySelector("#repor").addEventListener("click", () => {
  video.pause();
  sourcePicker.value = "";
  if (!sourceUrl) {
    setPlan(exemplo);
    video.currentTime = 0;
    return;
  }
  URL.revokeObjectURL(sourceUrl);
  sourceUrl = undefined;
  video.src = demoUrl || original;
});
renderPlan();
try {
  const response = await fetch(original);
  if (!response.ok) throw new Error("O vídeo de exemplo não está disponível.");
  demoUrl = URL.createObjectURL(await response.blob());
  if (!sourceUrl) video.src = demoUrl;
} catch {
  if (!sourceUrl) video.src = original;
}
