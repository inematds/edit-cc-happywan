const END_TOLERANCE = 0.05;

function interval(item, duration, context) {
  if (!Number.isFinite(item.de) || !Number.isFinite(item.ate) ||
      item.de < 0 || item.ate <= item.de || item.ate > duration) {
    throw new Error(`${context}: intervalo fora do vídeo.`);
  }
}

export function validarPlano(plan) {
  if (!plan || !Number.isFinite(plan.duracao) || plan.duracao <= 0 ||
      !Array.isArray(plan.cortes) || !Array.isArray(plan.graficos)) {
    throw new Error("Informe a duração e as listas de cortes e de gráficos.");
  }
  const ids = new Set();
  const cuts = [...plan.cortes].sort((first, second) => first?.de - second?.de);
  let previousEnd = 0;
  let totalCut = 0;
  for (const cut of cuts) {
    if (!cut || typeof cut.id !== "string" || !cut.id.trim() || ids.has(cut.id) ||
        typeof cut.motivo !== "string" || !cut.motivo.trim() || typeof cut.aprovado !== "boolean") {
      throw new Error("Cada corte precisa de um identificador único, um motivo e uma decisão.");
    }
    ids.add(cut.id);
    interval(cut, plan.duracao, cut.id);
    if (!cut.aprovado) continue;
    if (cut.de < previousEnd) throw new Error("Cortes aprovados se sobrepõem.");
    previousEnd = cut.ate;
    totalCut += cut.ate - cut.de;
  }
  if (plan.duracao - totalCut <= END_TOLERANCE) {
    throw new Error("Os cortes aprovados devem preservar parte do vídeo.");
  }
  let previousGraphicEnd = 0;
  for (const graphic of [...plan.graficos].sort((first, second) => first?.de - second?.de)) {
    if (!graphic || typeof graphic.texto !== "string" || !graphic.texto.trim() || graphic.texto.length > 80) {
      throw new Error("Informe um texto de até 80 caracteres para cada gráfico.");
    }
    interval(graphic, plan.duracao, graphic.texto);
    if (graphic.de < previousGraphicEnd) throw new Error("Os gráficos se sobrepõem.");
    previousGraphicEnd = graphic.ate;
  }
  return cuts;
}

export function montarLinha(plan) {
  const cuts = validarPlano(plan).filter(cut => cut.aprovado);
  const keeps = [];
  let source = 0;
  let output = 0;
  for (const cut of cuts) {
    if (cut.de > source) {
      keeps.push({ de: source, ate: cut.de, saida: output });
      output += cut.de - source;
    }
    source = cut.ate;
  }
  if (source < plan.duracao) keeps.push({ de: source, ate: plan.duracao, saida: output });
  return keeps;
}

export function buscarQuadro(keeps, time) {
  return keeps.find(segment => time >= segment.de && time < segment.ate);
}
