---
name: arxiv-browser-research
description: Use when collecting, verifying, or recovering arXiv literature results with browser-use or browser control, especially when arXiv API, Semantic Scholar, or OpenAlex are rate limited, incomplete, or need page-level verification. Treats browser automation as a polite fallback after official APIs and returns structured paper metadata.
---

# arXiv Browser Research

## Overview

This skill guides a browser-use/browser-control fallback for arXiv literature lookup. It is meant for research agents that normally prefer official APIs, but sometimes need HTML-page verification, PDF links, or recovery when API calls are rate limited.

## Decision Order

1. Use official APIs and caches first: OpenAlex, Semantic Scholar with API key, and arXiv export API.
2. Use browser automation only when API data is missing, rate limited, malformed, or the user explicitly asks for browser-controlled verification.
3. Do not bypass CAPTCHAs, login gates, bot protection, paywalls, robots rules, or site policies. Stop and report the blocker.
4. Cache raw results and deduplicate by DOI, arXiv ID, normalized title, and URL before returning papers.

## Workflow

1. Normalize the research topic into 3-8 precise queries.
2. Build both arXiv export API URLs and arXiv web search URLs with `scripts/arxiv_query_urls.py`.
3. Try the export API first with a conservative delay between requests.
4. If browser fallback is needed, read `references/browser-use-arxiv.md` and use browser-use with an arXiv-only allowed domain list.
5. Extract metadata from DOM text rather than screenshots whenever possible.
6. Return JSONL-compatible rows using the schema below.

## Output Schema

Each collected paper should use these fields:

```json
{
  "paper_id": "arxiv:2401.00001",
  "title": "Paper title",
  "authors": ["First Author", "Second Author"],
  "year": 2024,
  "abstract": "Abstract text",
  "venue": "arXiv",
  "citation_count": null,
  "doi": null,
  "arxiv_id": "2401.00001",
  "url": "https://arxiv.org/abs/2401.00001",
  "pdf_url": "https://arxiv.org/pdf/2401.00001",
  "source": "arxiv_browser",
  "collected_at": "2026-07-05T00:00:00Z",
  "query": "original query",
  "extraction_method": "browser_dom",
  "notes": ""
}
```

For AutoResearchClaw-style pipelines, map the common fields onto its `Paper` model and preserve browser-specific fields in metadata or sidecar JSONL.

## Quality Checks

- Verify that every `pdf_url` matches the same arXiv ID as `url`.
- Keep query, collection time, source, and extraction method for reproducibility.
- Prefer recent-sort search for literature discovery, but include relevance-sort runs for broad surveys.
- Record partial failures instead of silently dropping them.

## Resources

- `scripts/arxiv_query_urls.py`: builds conservative arXiv export API and browser search URLs.
- `references/browser-use-arxiv.md`: browser-use prompts, DOM selectors, guardrails, and extraction notes.
