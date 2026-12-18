# From a Telegram decision to a Buffer draft

## Business requirement

A creator needs one daily review opportunity, a way to request new content, and a safeguard against approving one preview twice. The main constraint was avoiding another paid scheduling plan. I used a Google Apps Script time trigger to invoke the preview scenario and kept a separate Make scenario for Telegram callbacks.

## Process and responsibilities

1. Apps Script requests a preview around 9 AM IST. The Buffer channel had a daily slot at 11:48 AM IST. These are independent schedules.
2. Make supplies recent post context and music candidates to the copy generator. The output includes a song suggestion. It does not attach audio.
3. The image generator produces artwork. Cloudinary adds the readable quote separately because generated speech bubbles produced distorted words.
4. Telegram delivers the preview. Make stores its message reference, artwork URL, content and status. The callback uses the chat and message identifiers to find the matching record.
5. The creator chooses an action. Approve checks for pending status, updates the record and calls Buffer. Reject updates the record. Regenerate requests another preview.

## Acceptance checks

| Case | Expected outcome | Evidence |
| --- | --- | --- |
| Manual webhook request | Preview reaches Telegram | Observed in the project |
| Regenerate | Another preview arrives | Observed in the project |
| Approval with missing status | No Buffer call | Observed in Make history and covered by demo |
| New record with pending status | Approval creates a Buffer draft | Confirmed in the project |
| Repeated approval | Only one draft for sequential clicks | Offline test |
| Reject | No draft | Offline test |
| Scheduled Instagram and Facebook publication | Confirm each destination independently | Requires live verification |

## Risks and proposed improvements

- Telegram currently acknowledges approval before Buffer responds. Send the final confirmation only after checking Buffer's response for a draft ID and application errors.
- A status update before a failed API call can block a retry. Store the external ID, distinguish submitting from draft_created, and reconcile uncertain results before retrying.
- A separate read and update can race under simultaneous callbacks. Use an atomic claim or serialized processing. The sequential demo does not prove concurrency safety.
- Restrict callbacks to the intended reviewer and retire older previews after regeneration. The offline example illustrates retiring the old preview.

## Measurement plan

| Metric | Calculation |
| --- | --- |
| First-pass approval | Initial previews approved without regeneration / initial previews reviewed |
| Draft handoff success | Distinct confirmed Buffer drafts / distinct eligible approvals |
| Review turnaround | Median time from preview delivery to first decision |
| Duplicate drafts | Count of preview IDs linked to more than one Buffer draft |
| Cost control | Make credits consumed / confirmed drafts |

No measured time savings, engagement lift or monthly reliability claim is included. Production reporting would require timestamped events and destination IDs.
