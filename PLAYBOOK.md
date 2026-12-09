# Playbook de implementação

## O que você vai montar

Uma bancada que carrega um vídeo e um plano de edição. Ela simula a versão editada, calcula a duração após cortes aprovados, sobrepõe textos e exporta as decisões.

```text
Vídeo + transcrição com tempos
  → Claude Code propõe intervalos + motivos
  → pessoa revisa no player
  → plano aprovado + cenas opcionais
  → montagem e conferência no editor
```

## Da pasta vazia ao exemplo

1. Crie `bancada/`, `exemplos/` e `ferramentas/`. Copie os arquivos dessas pastas do kit.
2. Para recriar a cena de exemplo, instale Pillow no seu ambiente Python e confirme que `ffmpeg` está no PATH. Rode `python3 ferramentas/demo.py`.
3. Inicie `python3 -m http.server 8000 --bind 127.0.0.1`. Abra `http://127.0.0.1:8000/bancada/`.
4. Comece com o exemplo. Compare a origem de 12 s à edição de 8 s. Reative o corte de 7–9 s para observar a perda da ação principal. Desative-o antes de exportar.
5. Para outro vídeo, informe a duração medida e peça ao Claude Code que proponha os cortes usando [PROMPTS.md](PROMPTS.md). Use `exemplos/plano.json` como molde e veja a descrição do formato abaixo.

## Arquivos e formato

- `bancada/index.html` e `bancada/bancada.css`: controles e prévia.
- `bancada/app.mjs`: carregamento de vídeo e plano, revisão, reprodução e exportação.
- `bancada/plano.mjs`: validação e montagem dos segmentos que ficam.
- `bancada/exemplo.mjs` e `exemplos/plano.json`: exemplo editável.
- `ferramentas/demo.py`: origem reproduzível do MP4 incluído.

O plano contém `duracao`, `cortes` e `graficos`. Cada corte tem `id`, `de`, `ate`, `motivo` e `aprovado`. Cada gráfico tem `de`, `ate` e `texto`. Os intervalos usam segundos do original, incluem o início e excluem o fim. Os cortes aprovados e os gráficos de uma mesma faixa não se sobrepõem. Um gráfico inteiramente dentro de um corte aprovado fica fora da prévia.

## Checagem de entrega

- Alterne entre o original e a edição. A luz precisa acender nas duas versões.
- Baixe o plano, reimporte e confirme que as decisões se mantêm.
- Teste um corte fora do vídeo e um par de cortes aprovados sobrepostos. O plano importado deve ser rejeitado.
- Se um plano precisar de movimento que você não gravou, faça primeiro um teste curto com as instruções de cena. Revise o primeiro e o último quadro antes de ampliar a duração.
