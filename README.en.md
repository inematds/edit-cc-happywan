# Claude Code + HappyWan

[![Claude Code + HappyWan](guia/assets/banner-en.jpg)](https://inematds.github.io/edit-cc-happywan/guia/en/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## What it is

**You want to shorten your video without losing the moment that proves what you are showing.** This free kit has three parts:

- **the workbench**: opens the video in your browser, turns each cut on and off, and shows the original and the edit on the same screen, with the running time;
- **the request for Claude Code**: the AI proposes cuts with start, end, and reason, all waiting for your approval;
- **the scene instructions for HappyWan** (optional): to create the shot you missed, such as another angle, another background, or the continuation of a scene.

The workbench shows the preview and keeps your decisions. The final edit still happens in your video editor.

- [Open the guide](https://inematds.github.io/edit-cc-happywan/guia/en/)
- [Try the workbench](https://inematds.github.io/edit-cc-happywan/bancada/) (interface in Portuguese)
- [Implementation playbook](PLAYBOOK.en.md) and [prompts](PROMPTS.md)

## Learning path

1. Compare the original video with the edited preview.
2. Notice how each decision changes the duration and pace. Keep the main action.
3. Import a plan for your own video. Check each change.
4. Decide where a graphic overlay is enough and where it’s worth creating or extending a shot in HappyWan.

## How much it costs

The guide, the kit, and the workbench are free. To have the AI suggest cuts, you use your Claude subscription, and the request counts against your plan's limit. HappyWan is optional, a separate service that may charge: check the price on the official site.

- **🧠 AI:** Claude Code reads the transcript with timestamps and suggests cuts, with a reason for each. It can also write the scene instructions. This counts against your plan's limit.
- **⚙️ Software, no AI:** The workbench runs in your browser: it opens the video, checks the plan, shows the preview with the cuts, and downloads the plan. It doesn't use any AI.
- **🔌 External service:** The workbench doesn't call any AI API. HappyWan only comes in if you want to create a new scene. It's a separate service and may charge per use.

## What’s in the kit

This kit helps you shorten your video without losing the moment that shows your point. The AI suggests cuts, and you compare the versions and decide what to cut. Here’s what you get:

**The main pieces**

- **[Editing workbench](bancada/index.html)**: shows the original video or the edited preview in your browser, lets you turn each cut on or off, and calculates the new length.
- **[Cut plan validation](bancada/plano.mjs)**: rejects plans with cuts outside the video's duration, cuts without a reason, or overlapping approved cuts and displays an error on screen.
- **[Claude Code prompt (in Portuguese)](PROMPTS.md)**: asks the AI to use a transcript with timestamps to suggest cuts with start and end times and a reason for each, all waiting for your approval.
- **[HappyWan scene instructions (in Portuguese)](PROMPTS.md)**: help you describe a missing shot, such as a different angle, a different background, a continuation of a scene, or one long, uninterrupted take. This is optional.

**What else is included**

- **[Sample video](exemplos/luminaria.mp4)**: includes a 12-second animation of a lamp so you can test the cuts before using your own video.
- **[Sample cut plan](exemplos/plano.json)**: gives the AI a template with two approved cuts, one rejected cut, and three short pieces of on-screen text.
- **[Implementation playbook](PLAYBOOK.en.md)**: shows you how to build the workbench starting with an empty folder, explains the cut plan format, and lists what to check when you finish.
- **[Sample video generator](ferramentas/demo.py)**: recreates the lamp animation on your computer using Python, Pillow for images, and ffmpeg for video.

## Technical setup

Clone this repository and start a static server with Python 3 from the repository root.

```sh
git clone https://github.com/inematds/edit-cc-happywan.git
cd edit-cc-happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/bancada/`. The sample video is 12 seconds long. The two approved cuts bring it down to 8 seconds and keep the moment the light turns on. To use your own footage, open the video first and import the plan once the duration appears. Files selected in the workbench stay in your browser. The download button saves the JSON plan for use in your local editor.

## The process from start to finish

1. **🧠 You** open `/bancada/`, turn on the edited preview, and compare the 12- and 8-second versions of the same footage.
2. **🧠 You** adapt the [cut prompt](PROMPTS.md) for Claude Code and provide a timestamped transcript or describe what happens in the video.
3. **⚙️ The workbench** validates `exemplos/plano.json` or your imported plan, applies only the approved cuts, and displays each graphic at its timestamp in the source footage.
4. **🧠 You** confirm the cuts and download the plan. You can use the source video’s timestamps in seconds in your editor.
5. **🧠 You**, if you need a new shot, use the [scene prompt](PROMPTS.md) and check continuity in the lighting, object, movement, and audio before adding the shot.

## Example limitations

The workbench previews cuts and graphic overlays and exports the JSON plan. You assemble the final video in your editor. The lamp is a local animation created for this kit. HappyWan is optional, and its workflows are described in the prompts.

## Self-learning

Compare an edit with the original before automating the generation of new scenes. A single cut can shorten a video and remove the only shot that delivers on its promise.

## Lessons

Record each decision alongside its original time range so you can review the edit and trace each change back to the raw footage.
