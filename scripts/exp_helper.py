#!/usr/bin/env python3
"""Idempotent helper to attach explanation-book Q&A blocks (source='explanation') to data/pages/pXXX.json."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, "data", "pages")


def apply_exp_updates(updates, pages_dir=PAGES_DIR):
    """Merge explanation-book paragraph blocks into existing page JSON files without touching main Q&As.

    Args:
        updates: dict[int, dict] mapping page number -> {
            "paragraphs": [ {id, source="explanation", expPages, label, topic, qa: [...]}, ... ],
            "fixes": { "01": { "a": ..., "explanation": ... }, ... }  # optional
        }
    """
    for pno, payload in updates.items():
        path = os.path.join(pages_dir, f"p{pno:03d}.json")
        if not os.path.exists(path):
            print(f"WARNING: {path} not found, skipping.")
            continue

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        new_paras = payload.get("paragraphs", [])
        new_ids = {p["id"] for p in new_paras}
        kept = [p for p in data.get("paragraphs", []) if p.get("id") not in new_ids]

        for np in new_paras:
            np.setdefault("source", "explanation")
            for qa in np.get("qa", []):
                qa.setdefault("tag", "해설편 심화")

        data["paragraphs"] = kept + new_paras

        fixes = payload.get("fixes", {})
        if fixes:
            for p in data["paragraphs"]:
                if p.get("source") == "explanation":
                    continue
                for qa in p.get("qa", []):
                    qtxt = qa.get("q", "")
                    for prefix, fix in fixes.items():
                        if qtxt.startswith(prefix + ".") or qtxt.startswith(prefix + " "):
                            if "a" in fix:
                                qa["a"] = fix["a"]
                            if "explanation" in fix:
                                qa["explanation"] = fix["explanation"]

        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        qa_count = sum(len(p.get("qa", [])) for p in new_paras)
        print(f"Updated p{pno:03d}.json (+{len(new_paras)} exp blocks, +{qa_count} exp Q&As)")
