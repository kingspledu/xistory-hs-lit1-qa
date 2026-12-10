#!/usr/bin/env python3
"""Render scanned textbook or explanation PDF pages into local JPEG images for inspection."""
import argparse
import os
import fitz  # PyMuPDF


def main():
    parser = argparse.ArgumentParser(
        description="Render PDF pages to JPEG images (kept locally, never committed to git)."
    )
    parser.add_argument("pdf_path", help="Path to the local PDF file")
    parser.add_argument("--out", default="rendered_pages", help="Output directory (default: rendered_pages)")
    parser.add_argument("--dpi", type=int, default=115, help="Render DPI (default: 115)")
    parser.add_argument("--quality", type=int, default=80, help="JPEG quality 1-100 (default: 80)")
    parser.add_argument("--prefix", default="p", help="Filename prefix (default: p -> p001.jpg)")
    parser.add_argument("--start", type=int, default=1, help="1-based start page (default: 1)")
    parser.add_argument("--end", type=int, default=None, help="1-based end page inclusive (default: last page)")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing JPEG files")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    doc = fitz.open(args.pdf_path)
    total = len(doc)
    start = max(1, args.start)
    end = min(total, args.end) if args.end else total

    rendered = 0
    for pno in range(start, end + 1):
        out_path = os.path.join(args.out, f"{args.prefix}{pno:03d}.jpg")
        if not args.overwrite and os.path.exists(out_path):
            continue
        pix = doc[pno - 1].get_pixmap(dpi=args.dpi)
        pix.save(out_path, jpg_quality=args.quality)
        rendered += 1

    print(f"PDF pages: {total} | Range: {start}..{end} | Newly rendered: {rendered} -> {args.out}")


if __name__ == "__main__":
    main()
