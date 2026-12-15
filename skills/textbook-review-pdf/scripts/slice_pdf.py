#!/usr/bin/env python3
"""Inspect or slice textbook PDFs for structured review-note extraction."""

import argparse
import os
import sys
import pypdf


def parse_page_spec(spec: str) -> list[int]:
    """Parse specs like '1-5,8,10-12' into 1-based page numbers."""
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            start, end = int(start_s), int(end_s)
            pages.extend(range(start, end + 1))
        else:
            pages.append(int(part))
    return pages


def cmd_inspect(args: argparse.Namespace) -> None:
    reader = pypdf.PdfReader(args.source)
    total = len(reader.pages)
    print(f"File: {args.source}")
    print(f"Total pages: {total}")
    outline_len = len(reader.outline) if reader.outline else 0
    print(f"Outline entries: {outline_len}")
    sample_indices = sorted(set([0, min(5, total - 1), min(10, total - 1), total // 2]))
    non_empty = 0
    for idx in sample_indices:
        txt = (reader.pages[idx].extract_text() or "").strip()
        if txt:
            non_empty += 1
        print(f"  PDF page {idx + 1}: text_len={len(txt)}")
    print("Type:", "text-layer PDF" if non_empty > 0 else "scanned/image PDF (slice + read_file recommended)")


def cmd_slice(args: argparse.Namespace) -> None:
    reader = pypdf.PdfReader(args.source)
    total = len(reader.pages)
    if args.pdf_pages:
        pdf_nums = parse_page_spec(args.pdf_pages)
    elif args.book_pages:
        book_nums = parse_page_spec(args.book_pages)
        pdf_nums = [p + args.offset for p in book_nums]
    else:
        sys.exit("Error: provide either --pdf-pages or --book-pages.")

    writer = pypdf.PdfWriter()
    for p in pdf_nums:
        if p < 1 or p > total:
            sys.exit(f"Error: computed PDF page {p} out of range 1..{total}")
        writer.add_page(reader.pages[p - 1])

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"Wrote {len(pdf_nums)} pages -> {args.output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Textbook PDF inspect & slice helper")
    sub = parser.add_subparsers(dest="command", required=True)

    p_ins = sub.add_parser("inspect", help="Check page count, outline, and text layer")
    p_ins.add_argument("source", help="Path to source PDF")
    p_ins.set_defaults(func=cmd_inspect)

    p_sl = sub.add_parser("slice", help="Extract selected pages into a smaller PDF")
    p_sl.add_argument("source", help="Path to source PDF")
    p_sl.add_argument("output", help="Path to output PDF")
    p_sl.add_argument("--pdf-pages", help="1-based PDF page spec, e.g. '1-10'")
    p_sl.add_argument("--book-pages", help="1-based book page spec, e.g. '102-115'")
    p_sl.add_argument("--offset", type=int, default=0, help="PDF_page - book_page offset")
    p_sl.set_defaults(func=cmd_slice)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
