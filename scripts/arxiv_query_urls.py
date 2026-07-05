#!/usr/bin/env python3
"""Build conservative arXiv API and browser search URLs."""

from __future__ import annotations

import argparse
import json
from urllib.parse import urlencode

API_BASE = "https://export.arxiv.org/api/query"
BROWSER_BASE = "https://arxiv.org/search/"
FIELD_PREFIXES = ("ti:", "au:", "abs:", "co:", "jr:", "cat:", "id:", "all:")


def api_query_for(query: str) -> str:
    stripped = " ".join(query.split())
    lower = stripped.lower()
    if any(prefix in lower for prefix in FIELD_PREFIXES):
        return stripped
    if " " in stripped:
        return f'all:"{stripped}"'
    return f"all:{stripped}"


def build_urls(query: str, *, limit: int, sort: str, browser_size: int, year_min: int) -> dict[str, object]:
    api_sort = {
        "submitted_date": "submittedDate",
        "last_updated": "lastUpdatedDate",
        "relevance": "relevance",
    }[sort]
    browser_order = {
        "submitted_date": "-announced_date_first",
        "last_updated": "-announced_date_first",
        "relevance": "",
    }[sort]

    api_params = {
        "search_query": api_query_for(query),
        "start": "0",
        "max_results": str(limit),
        "sortBy": api_sort,
        "sortOrder": "descending",
    }
    browser_params = {
        "query": query,
        "searchtype": "all",
        "abstracts": "show",
        "size": str(browser_size),
    }
    if browser_order:
        browser_params["order"] = browser_order

    notes = []
    if year_min:
        notes.append("arXiv URLs do not encode year_min; filter by submitted/published date after extraction.")

    return {
        "query": query,
        "api_query": api_params["search_query"],
        "api_url": f"{API_BASE}?{urlencode(api_params)}",
        "browser_url": f"{BROWSER_BASE}?{urlencode(browser_params)}",
        "limit": limit,
        "browser_size": browser_size,
        "sort": sort,
        "year_min": year_min or None,
        "notes": notes,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("queries", nargs="+", help="One or more literature search queries.")
    parser.add_argument("--limit", type=int, default=50, help="arXiv API max_results, capped at 300.")
    parser.add_argument(
        "--sort",
        choices=("submitted_date", "last_updated", "relevance"),
        default="submitted_date",
        help="Sort order for both API and browser URLs where supported.",
    )
    parser.add_argument(
        "--browser-size",
        type=int,
        choices=(25, 50, 100, 200),
        default=50,
        help="arXiv browser result page size.",
    )
    parser.add_argument("--year-min", type=int, default=0, help="Post-extraction minimum year hint.")
    parser.add_argument("--jsonl", action="store_true", help="Emit one JSON object per line.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    limit = max(1, min(args.limit, 300))
    rows = [
        build_urls(
            query,
            limit=limit,
            sort=args.sort,
            browser_size=args.browser_size,
            year_min=max(args.year_min, 0),
        )
        for query in args.queries
    ]

    if args.jsonl:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False, sort_keys=True))
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
