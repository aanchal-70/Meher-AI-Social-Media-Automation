"""Local simulation. No API calls or persistent storage."""
import json
from pathlib import Path


def preview(reference):
    content = json.loads(Path(__file__).with_name("sample.json").read_text(encoding="utf8"))
    return dict(id=reference, status="pending", content=content)


def decide(record, action, outbox):
    if record.get("status") != "pending":
        return "blocked"
    if action == "approve":
        post = record["content"]
        outbox.append({"id": record["id"], "text": post["caption"] + " " + post["hashtags"]})
        record["status"] = "draft_created"
    elif action == "reject":
        record["status"] = "rejected"
    elif action == "regenerate":
        record["status"] = "regeneration_requested"
    else:
        raise ValueError("Unknown action")
    return record["status"]


if __name__ == "__main__":
    item, drafts = preview("demo-01"), []
    print(item["content"]["quote"])
    print("First approval:", decide(item, "approve", drafts))
    print("Second approval:", decide(item, "approve", drafts))
    print("Mock drafts:", len(drafts))
