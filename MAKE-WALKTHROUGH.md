# Make.com walkthrough

[Project overview](README.md)

![Reconstructed map of the generation and review scenarios](make-workflow.svg)

The numbers match the modules in the project screenshots. Make assigns a separate set of numbers to each scenario. For example, module 11 sends a Telegram photo in the first scenario and updates a rejected record in the second.

## 1. Meher • One post preview

**Business requirement** — Prepare one post each morning and let the creator see the final artwork before deciding.

| Module | What I configured | Why it matters |
|---|---|---|
| Webhooks 18 | Receive a request from Google Apps Script or the Regenerate route | Both entry points reuse one workflow |
| Tools 1, 2, 3 | Set variables for the sample post, caption and preview | Test the content structure before integrating external services |
| Data store 14 and Tools 15 | Search stored posts and combine the results into text | Supply recent examples to reduce repetition |
| HTTP 16 and 17 | Request music candidates and news headlines | Provide optional context for the writing prompt |
| OpenAI 4 | Generate one structured response | Keep the six output fields consistent |
| JSON 6 | Parse the response into separate fields | Allow downstream modules to use the right value |
| HTTP 7 | Send the image prompt to the image service | Generate the artwork |
| Google Drive 8 and Cloudinary 9 | Save and upload the image | Provide a hosted asset for the next steps |
| Tools 10 | Build the final Cloudinary image URL using the quote | Keep lettering separate from the generated artwork |
| Telegram Bot 11 | Send the image, copy and review buttons | Let the creator decide from a phone |
| Data store 13 | Add or replace a record with the message reference, content, final URL and status pending | Make the correct post available to the decision workflow |

### What mapping means

Mapping passes a value produced by one module to another. For the [movie-night example](sample.json), JSON module 6 separates the six values below.

| Field | How the workflow uses it |
|---|---|
| scenario | Save the concept for future reference |
| quote | Overlay the headline on the image |
| image_prompt | Describe the artwork to the image generator |
| caption | Supply the post copy |
| hashtags | Add five relevant tags |
| song | Suggest music in the Telegram preview. Audio is not attached |

The record key combines the Telegram chat ID, chat type and message ID. The writer and the lookup must construct the same key. A fictional example is 1001private42. The generation scenario uses the sent message. The approval scenario uses the original message attached to the callback.

## 2. Telegram review and Buffer handoff

**Business requirement** — A rejected post stays out of Buffer. A request for another idea starts a fresh preview.

Telegram Bot 1 watches updates immediately. Router 2 checks Callback Query → Data against the button values. A filter is a condition on a connection between modules.

| Decision | Path | Result |
|---|---|---|
| Approve | Telegram 6 → Data store 9 → pending filter → Data store 10 → HTTP 12 | Acknowledge the tap, look up the post, check status, update the record and request a Buffer draft |
| Reject | Telegram 7 → Data store 11 | Acknowledge the tap and record rejection |
| Regenerate | HTTP 13 → first scenario's webhook 18 | Request a new preview |

### The filter that caught a real issue

| Setting | Value |
|---|---|
| Location | Between Data store 9 and Data store 10 |
| Label | Prevent Duplicate Posts |
| Left field | 9. Status |
| Operator | Text operators → Equal to |
| Right field | pending |

In Make History the approval route received one bundle, meaning one item of data. Module 9 completed, but the filter passed zero items. The output contained the artwork and caption but no status. I fixed the writer in **scenario 1, module 13** by setting Status to pending. I kept the filter and tested a fresh preview. The new approval reached Buffer.

A Telegram acknowledgement arrives before the Buffer request. Check the HTTP response and the Buffer draft separately. The pending check reduces repeated submissions, but simultaneous approvals and failed requests still need stronger handling. See [risks and measurements](CASE-STUDY.md).

## Prototype scope

The [preview blueprint](preview-blueprint.json) is the original three-module Make prototype. It contains sample variables, caption formatting and a preview string. It has no external publishing step. To explore it, import it in a separate blank Make scenario, inspect the variables and run once. The sample photo filename is just text. A live Make import has not been verified for this release.

The full map above is documentation. Rebuilding the production workflow requires private service connections, a data store, reviewer details, a webhook and a Buffer channel. Use the offline Python demo to test the decision rules without connecting those accounts.
