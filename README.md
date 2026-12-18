# Meher | AI-assisted Instagram content approval

I built Meher to review daily Instagram content from my phone. I used Make.com to connect the generation workflow to Telegram, where I can approve, reject or regenerate each preview. Approved posts go to Buffer as drafts for scheduling.

## How I built it in Make.com

![Two Make scenarios for generating a Telegram preview and routing approval, rejection or regeneration](make-workflow.svg)

[Follow the modules in Make](MAKE-WALKTHROUGH.md)

## Why an approved post never reached Buffer

After I approved a post, Telegram acknowledged it and Make reported success. Buffer had no new draft. I traced the execution to the data store lookup. The record contained the caption and image URL but lacked a status. The filter correctly stopped the route before the Buffer request.

I set the preview writer to save **pending** for new posts and kept the duplicate check in place. A subsequent approval produced a visible draft.

## Explore the project

| File | What it demonstrates |
| --- | --- |
| [Case study](CASE-STUDY.md) | Requirements, failure analysis, acceptance criteria and metrics |
| [Make blueprint](preview-blueprint.json) | Original three-module prototype that formats a preview using sample data |
| [Scheduler](Scheduler.gs) | Reconstructed Google Apps Script example with a configurable webhook |
| [Content example](sample.json) | Six fields passed from generated content to the workflow |
| [Offline demo](demo.py) | Simulated review decisions and a mock draft handoff |
| [Tests](test_demo.py) | Five checks including a missing status and a repeated approval |

## Run the offline demo

Download the files together. In the project folder, run with Python 3.9 or newer. No API keys or third-party packages are required.

~~~bash
python3 demo.py
python3 -m unittest -v
~~~

The first command prints the preview, accepts one approval and blocks a second. The mock outbox ends with one draft. Nothing is sent online.

## Scope

The live workflow uses Make, Apps Script, OpenAI, Cloudflare Workers AI, Cloudinary, Google Drive, Telegram and Buffer. This public case study includes a preview prototype and illustrative code. The private production scenarios, connections, account data and execution logs are excluded. The offline simulation is separate from the live Make workflow. Approval confirms a review decision. A Buffer draft still requires scheduling or publishing.

For the optional scheduler, set the Apps Script property MEHER_WEBHOOK_URL to your own private Make webhook. Run installDailyTrigger once and review the requested permissions. It targets approximately 9 AM India time. Running generateMeherPost sends a real request to the configured webhook and can consume service credits. Keep the scheduler disabled for offline testing.
