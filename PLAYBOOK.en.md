# Implementation Playbook

## What you'll build

A workbench that loads a video and an editing plan. It previews the edited version, calculates the duration after approved cuts, overlays text, and exports the editing decisions.

```text
Video + transcript with timestamps
  → Claude Code suggests time ranges + reasons
  → reviewer checks them in the player
  → approved plan + optional scenes
  → assembly and verification in the editor
```

## From an empty folder to a working example

1. Create `bancada/`, `exemplos/`, and `ferramentas/`. Copy the files from the corresponding folders in the kit.
2. To recreate the sample scene, install Pillow in your Python environment and confirm that `ffmpeg` is on your PATH. Run `python3 ferramentas/demo.py`.
3. Start `python3 -m http.server 8000 --bind 127.0.0.1`. Open `http://127.0.0.1:8000/bancada/`.
4. Start with the example. Compare the 12 s original with the 8 s edit. Re-enable the 7–9 s cut to see the main action disappear. Disable it before exporting.
5. For a different video, provide its measured duration and ask Claude Code to propose cuts using [PROMPTS.md](PROMPTS.md). Use `exemplos/plano.json` as a template and refer to the format description below.

## Files and format

- `bancada/index.html` and `bancada/bancada.css`: controls and preview.
- `bancada/app.mjs`: video and plan loading, review, playback, and export.
- `bancada/plano.mjs`: validation and assembly of the segments that remain.
- `bancada/exemplo.mjs` and `exemplos/plano.json`: editable example.
- `ferramentas/demo.py`: reproducible source for the included MP4.

The plan contains `duracao`, `cortes`, and `graficos`. Each cut has `id`, `de`, `ate`, `motivo`, and `aprovado`. Each graphic has `de`, `ate`, and `texto`. Time ranges use seconds from the original video and include the start time and exclude the end time. Approved cuts cannot overlap. Graphics on the same track cannot overlap either. A graphic that falls entirely within an approved cut is omitted from the preview.

## Delivery checks

- Switch between the original and the edit. The light should turn on in both versions.
- Download the plan, import it again, and confirm that the editing decisions are preserved.
- Test a cut outside the video's time range and a pair of overlapping approved cuts. The import should reject the plan in each case.
- If a plan calls for motion you didn't record, first run a short test using the scene instructions. Review the first and last frames before extending the duration.
