#!/usr/bin/env python3
"""Build the three static guides from their text bundles."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "guia"
SITE = "https://inematds.github.io/edit-cc-happywan/guia/"
REPO = "https://github.com/inematds/edit-cc-happywan"

STYLE = """
:root{color-scheme:dark;--bg:#0c0c10;--surface:#16161e;--line:#373741;--text:#f3f2f5;--muted:#c4c2cd;--amber:#e2a23b;--link:#f2bb61;--sky:#7dd3fc;--pro:#cbd5e1}
body.light{color-scheme:light;--bg:#fcfaf6;--surface:#fff;--line:#ded8d0;--text:#211e1c;--muted:#564f4a;--link:#854d0e;--sky:#075985;--pro:#78350f}
*{box-sizing:border-box}body{background:var(--bg);color:var(--text);margin:0;font:1.06rem/1.62 Inter,system-ui,sans-serif}
a{color:var(--link);text-underline-offset:4px}button{font:inherit;cursor:pointer}h1,h2,h3{font-family:Sora,system-ui,sans-serif;line-height:1.1;letter-spacing:-.035em;margin:0}p{margin:.65em 0;color:var(--muted)}img{display:block;width:100%;height:auto;border-radius:16px}
.wrap{width:min(1120px,92vw);margin:auto}header{border-bottom:1px solid var(--line)}nav{display:flex;gap:.8rem;align-items:center;flex-wrap:wrap;min-height:62px;font-size:.87rem}nav a{text-decoration:none}nav .brand{color:var(--sky);font-weight:760}nav .pro{color:var(--pro)}.langs{display:flex;gap:.35rem;margin-left:auto}.langs a{padding:.22rem .37rem;color:var(--muted)}.langs a[aria-current]{border:1px solid var(--line);border-radius:4px;color:var(--text)}
:focus-visible{outline:2px solid var(--sky);outline-offset:4px}#tema{background:var(--surface);color:var(--text);border:1px solid var(--line);border-radius:6px;padding:.12rem .4rem}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,58px);align-items:center;padding:58px 0 48px}.hero span{color:var(--link);font-size:.86rem;font-weight:800;letter-spacing:.07em;text-transform:uppercase}.hero h1{font-size:clamp(2.4rem,5vw,4.45rem);margin:.3em 0 .14em}.hero img{border:1px solid var(--line)}.btn{display:inline-flex;align-items:center;min-height:44px;background:var(--amber);color:#16110a;border:1px solid var(--amber);font-weight:760;border-radius:8px;padding:.55em .9em;text-decoration:none}.hero .btn{margin-top:.5em}
section{padding:40px 0;border-top:1px solid var(--line)} h2{font-size:clamp(1.6rem,4vw,2.4rem)}.narrow{max-width:75ch}.grade{margin-top:25px}.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:22px;padding:0;list-style:none}.steps li{padding:20px;border-radius:12px;border:1px solid var(--line);background:var(--surface)}h3{font-size:1.15rem}.demo{display:grid;grid-template-columns:48% 1fr;align-items:center;gap:28px}video{display:block;width:100%;border-radius:12px;background:#060608;aspect-ratio:16/9}.metrics{padding:0;list-style:none;display:flex;gap:8px;flex-wrap:wrap}.metrics li{border:1px solid var(--line);padding:.15em .6em;border-radius:6px}blockquote{margin:16px 0;padding:16px 20px;border-left:4px solid var(--amber);background:var(--surface);max-width:76ch}footer{border-top:1px solid var(--line);padding:24px 0 38px}.links{display:flex;gap:1rem;flex-wrap:wrap}#status{margin-left:.6rem}
@media(max-width:760px){.hero,.demo,.steps{grid-template-columns:1fr}.hero{padding:34px 0 28px}.hero img{max-width:560px}.jump{display:none}.langs{margin-left:0}section{padding:30px 0}}
"""
SCRIPT = """
const theme=document.querySelector('#tema');
const toggle=on=>{document.body.classList.toggle('light',on);theme.setAttribute('aria-pressed',String(on));};
try{toggle(localStorage.getItem('edit-cc-tema')==='light')}catch{}
theme.addEventListener('click',()=>{const on=!document.body.classList.contains('light');toggle(on);try{localStorage.setItem('edit-cc-tema',on?'light':'dark')}catch{}});
document.querySelector('#copiar').addEventListener('click',async()=>{const text=document.querySelector('blockquote');const status=document.querySelector('#status');try{await navigator.clipboard.writeText(text.textContent);status.textContent=status.dataset.ok}catch{const range=document.createRange();range.selectNodeContents(text);window.getSelection().removeAllRanges();window.getSelection().addRange(range);status.textContent=status.dataset.error}});
"""

def render(locale, content):
    labels = {key: escape(value) for key, value in content.items() if isinstance(value, str)}
    base = "" if locale == "pt" else "../"
    assets = f"{base}assets/"
    suffix = "" if locale == "pt" else f"-{locale}"
    choices = []
    for code, target in (("pt", ""), ("en", "en/"), ("es", "es/")):
        current = ' aria-current="page"' if code == locale else ""
        href = f"{base or './'}{target}"
        choices.append(f'<a href="{href}" hreflang="{code}"{current}>{code.upper()}</a>')
    steps = "".join(f"<li><h3>{escape(title)}</h3><p>{escape(body)}</p></li>" for title, body in content["passos"])
    links = "".join(choices)
    note = f"<p>{labels['bancada_idioma']}</p>" if labels["bancada_idioma"] else ""
    playbook = "PLAYBOOK.md" if locale == "pt" else f"PLAYBOOK.{locale}.md"
    lang = "pt-BR" if locale == "pt" else locale
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{labels['titulo']} · INEMA</title>
<meta name="description" content="{labels['subtitulo']}">
<meta property="og:image" content="{SITE}assets/banner{suffix}.jpg">
<link rel="canonical" href="{SITE + (suffix[1:] + '/' if suffix else '')}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}"><link rel="alternate" hreflang="en" href="{SITE}en/"><link rel="alternate" hreflang="es" href="{SITE}es/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;760&family=Sora:wght@700;800&display=swap" rel="stylesheet">
<style>{STYLE}</style>
</head>
<body>
<header><nav class="wrap">
<a href="#topo">HappyWan</a><span>·</span><a class="brand" href="https://inema.club">INEMA.CLUB</a><a class="pro" href="https://inema.pro">PRO</a>
<a class="jump" href="#demo">{labels['nav_demo']}</a><a class="jump" href="#comecar">{labels['nav_start']}</a>
<div class="langs">{links}</div><button type="button" id="tema" aria-label="{labels['tema']}" aria-pressed="false">◐</button><a href="{REPO}">GitHub</a>
</nav></header>
<main class="wrap" id="topo">
<div class="hero">
<div><span>{labels['titulo']}</span><h1>{labels['manchete']}</h1><p>{labels['subtitulo']}</p><a class="btn" href="{base}../bancada/">{labels['abrir']}</a>{note}</div>
<img src="{assets}banner{suffix}.jpg" alt="{labels['alt_banner']}" width="1400" height="788" fetchpriority="high">
</div>
<section id="resumo"><h2>{labels['resumo_label']}</h2><p class="narrow">{labels['resumo']}</p>
<img class="grade" src="{assets}banner-grade{suffix}.jpg" alt="{labels['alt_grade']}" loading="lazy" width="1400" height="560">
</section>
<section><h2>{labels['roteiro_label']}</h2><ol class="steps">{steps}</ol></section>
<section id="demo" class="demo">
<video controls playsinline preload="none" poster="{assets}luminaria.jpg" aria-label="{labels['nav_demo']}"><source src="{base}../exemplos/luminaria.webm" type="video/webm"><source src="{base}../exemplos/luminaria.mp4" type="video/mp4"></video>
<div><h2>{labels['exemplo']}</h2><p>{labels['exemplo_texto']}</p><ul class="metrics"><li>{labels['exemplo_lado1']}</li><li>{labels['exemplo_lado2']}</li></ul><a href="{base}../bancada/">{labels['abrir']}</a></div>
</section>
<section id="comecar"><h2>{labels['comecar_label']}</h2><p class="narrow">{labels['comecar_texto']}</p>
<blockquote>{labels['prompt']}</blockquote><button class="btn" type="button" id="copiar">{labels['copiar']}</button><span id="status" role="status" data-ok="{labels['copiado']}" data-error="{labels['copiar_erro']}"></span>
</section>
</main>
<footer><div class="wrap links"><a href="https://inema.club">INEMA.CLUB</a><a href="{REPO}">GitHub</a><a href="{REPO}/blob/main/{playbook}">{labels['playbook']}</a></div></footer>
<script>{SCRIPT}</script>
</body></html>
"""

for locale in ("pt", "en", "es"):
    source = GUIDE / f"conteudo.{locale}.json"
    if not source.exists():
        continue
    target = GUIDE if locale == "pt" else GUIDE / locale
    target.mkdir(exist_ok=True)
    target.joinpath("index.html").write_text(render(locale, json.loads(source.read_text())), encoding="utf-8")
