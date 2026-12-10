#!/usr/bin/env python3
"""Audit all data/pages/p*.json files for schema integrity, completeness, and filter consistency."""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, "data", "pages")

VALID_PARTS = {
    "Ⅰ 시",
    "Ⅱ 소설·극 문학",
    "Ⅲ 갈래 복합",
    "Ⅳ 문학 실전 모의고사",
}

VALID_TYPES = {
    "단원 도입",
    "작품 지문",
    "지문 분석 특강",
    "문제 풀이 특강",
    "확인 문제",
    "문학 용어 특강",
    "실전 모의고사",
}


def main():
    files = sorted(glob.glob(os.path.join(PAGES_DIR, "p*.json")))
    total_pages = 0
    total_paras = 0
    total_qa = 0
    exp_blocks = 0
    tag_counts = {}
    part_counts = {}
    errors = []

    for fpath in files:
        fname = os.path.basename(fpath)
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as exc:
            errors.append(f"{fname}: invalid JSON ({exc})")
            continue

        total_pages += 1
        part = data.get("part", "")
        ptype = data.get("type", "")
        part_counts[part] = part_counts.get(part, 0) + 1

        if part not in VALID_PARTS:
            errors.append(f"{fname}: invalid part '{part}'")
        if ptype not in VALID_TYPES:
            errors.append(f"{fname}: invalid type '{ptype}'")

        for p in data.get("paragraphs", []):
            total_paras += 1
            if p.get("source") == "explanation":
                exp_blocks += 1
            qas = p.get("qa", [])
            if len(qas) < 2:
                errors.append(f"{fname} ({p.get('id')}): fewer than 2 Q&As ({len(qas)})")
            for idx, qa in enumerate(qas):
                total_qa += 1
                if not qa.get("q", "").strip() or not qa.get("a", "").strip():
                    errors.append(f"{fname} ({p.get('id')} #{idx}): empty q or a")
                tag = qa.get("tag", "일반")
                tag_counts[tag] = tag_counts.get(tag, 0) + 1
                if tag == "교재 문항" and not qa.get("explanation", "").strip():
                    errors.append(f"{fname} ({p.get('id')} #{idx}): textbook problem missing explanation")

    print(f"Total pages:      {total_pages}")
    print(f"Total paragraphs: {total_paras} (explanation blocks: {exp_blocks})")
    print(f"Total Q&As:       {total_qa}")
    print(f"By part:          {part_counts}")
    print(f"By tag:           {tag_counts}")
    print(f"Errors:           {len(errors)}")
    for err in errors[:20]:
        print("  -", err)

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
