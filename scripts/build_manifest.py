import json
import glob
import os
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, "data", "pages")
MANIFEST_PATH = os.path.join(ROOT, "data", "manifest.json")

def main():
    files = sorted(glob.glob(os.path.join(PAGES_DIR, "p*.json")))
    pages_meta = []
    total_paragraphs = 0
    total_qa = 0
    total_exp_qa = 0

    for fp in files:
        try:
            with open(fp, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            print(f"Skipping invalid JSON {os.path.basename(fp)}: {e}")
            continue
        paras = data.get("paragraphs", [])
        p_count = len(paras)
        q_count = sum(len(p.get("qa", [])) for p in paras)
        exp_count = sum(len(p.get("qa", [])) for p in paras if p.get("source") == "explanation")
        total_paragraphs += p_count
        total_qa += q_count
        total_exp_qa += exp_count
        pages_meta.append({
            "page": data["page"],
            "file": f"data/pages/{os.path.basename(fp)}",
            "part": data.get("part", ""),
            "step": data.get("step", ""),
            "day": data.get("day", ""),
            "type": data.get("type", ""),
            "title": data.get("title", ""),
            "summary": data.get("summary", ""),
            "paragraphCount": p_count,
            "qaCount": q_count,
            "expCount": exp_count,
        })

    pages_meta.sort(key=lambda x: x["page"])
    kst = timezone(timedelta(hours=9))
    manifest = {
        "bookTitle": "자이스토리 고등 국어 문학 독해 1",
        "subtitle": "문단·행별 이해 · 상징·함축 · 문항 해설 · 해설편 심화",
        "updatedAt": datetime.now(kst).strftime("%Y-%m-%d %H:%M:%S KST"),
        "pageCount": len(pages_meta),
        "totalParagraphs": total_paragraphs,
        "totalQA": total_qa,
        "totalExpQA": total_exp_qa,
        "pages": pages_meta,
    }

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"Built manifest: {len(pages_meta)} pages, {total_paragraphs} paragraphs, {total_qa} Q&A (exp: {total_exp_qa})")

if __name__ == "__main__":
    main()
