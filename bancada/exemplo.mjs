export const exemplo = {
  duracao: 12,
  cortes: [
    { id: "mesa", de: 0, ate: 2, motivo: "Pausa antes de mostrar o produto", aprovado: true },
    { id: "giro", de: 4, ate: 6, motivo: "Volta repetida da luminária", aprovado: true },
    { id: "acende", de: 7, ate: 9, motivo: "Sugestão recusada para preservar o momento em que a luz acende", aprovado: false },
  ],
  graficos: [
    { de: 2.1, ate: 4, texto: "Luminária de mesa" },
    { de: 7.05, ate: 9.5, texto: "Veja a luz acender" },
    { de: 9.5, ate: 12, texto: "Edição pronta para comparar" },
  ],
};
