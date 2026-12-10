# Claude Code + HappyWan

[![Claude Code + HappyWan](guia/assets/banner.jpg)](https://inematds.github.io/edit-cc-happywan/guia/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## O que é

**Você quer encurtar o seu vídeo sem perder o momento que prova o que você mostra.** Este kit gratuito traz três coisas:

- **a bancada**: abre o vídeo no navegador, liga e desliga cada corte e mostra o original e a edição na mesma tela, com a duração;
- **o pedido para o Claude Code**: a IA propõe cortes com início, fim e motivo, todos esperando a sua aprovação;
- **as instruções de cena para o HappyWan** (opcional): para criar a tomada que faltou, como outro ângulo, outro fundo ou a continuação de uma cena.

A bancada mostra a prévia e guarda as suas decisões. A montagem final continua no seu editor de vídeo.

- [Abrir o guia](https://inematds.github.io/edit-cc-happywan/guia/)
- [Testar a bancada](https://inematds.github.io/edit-cc-happywan/bancada/) (interface em português)
- [Playbook de implementação](PLAYBOOK.md) e [prompts](PROMPTS.md)

## Trilha de aprendizado

1. Compare o vídeo original e a prévia editada.
2. Perceba como cada decisão altera a duração e o ritmo. Preserve a ação principal.
3. Importe um plano para seu próprio vídeo. Confira cada mudança.
4. Escolha onde basta um gráfico e onde vale criar ou estender um plano visual no HappyWan.

## Instalação técnica

Clone este repositório e, na raiz, inicie um servidor estático com Python 3.

```sh
git clone https://github.com/inematds/edit-cc-happywan.git
cd edit-cc-happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abra `http://127.0.0.1:8000/bancada/`. O arquivo de exemplo tem 12 segundos. Os dois cortes aprovados deixam 8 segundos e preservam a luz acendendo. Para usar mídia própria, abra o vídeo primeiro e importe o plano quando a duração aparecer. Os arquivos escolhidos na bancada ficam no navegador. O botão de download salva o plano JSON para uso no editor local.

## O processo, do início ao fim

1. **🧠 Você** abre `/bancada/`, liga a prévia editada e compara o mesmo material de 12 e 8 segundos.
2. **🧠 Você** adapta o [prompt de cortes](PROMPTS.md) para usar com Claude Code; entregue uma transcrição com tempos ou descreva as ações do vídeo.
3. **⚙️ Bancada** valida `exemplos/plano.json` ou seu plano importado, aplica só os cortes aprovados e mostra cada gráfico no tempo de origem.
4. **🧠 Você** confirma os cortes e baixa o plano. Os tempos em segundos do vídeo de origem podem ser levados ao seu editor.
5. **🧠 Você**, se precisar de um novo plano de imagem, usa o [prompt de cena](PROMPTS.md) e compara a continuidade de luz, objeto, movimento e áudio antes de incorporar.

## Limites do exemplo

A bancada pré-visualiza cortes e gráficos e exporta o plano JSON. A montagem final acontece no seu editor. A luminária é uma animação local criada para este kit. O uso do HappyWan é opcional e seus fluxos estão descritos nos prompts.

## Self-learning

Compare uma edição antes de automatizar a geração de novas cenas. O mesmo corte pode encurtar um vídeo e tirar a única imagem que prova sua promessa.

## Lessons

Registre cada decisão junto ao intervalo original, para revisar a montagem sem perder a correspondência com o material bruto.
