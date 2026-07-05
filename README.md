# arXiv Browser Research

A Codex-compatible skill for polite arXiv literature lookup with browser-use or browser control.

This project is intended as a fallback workflow for research agents. Use official metadata APIs first, such as OpenAlex, Semantic Scholar with an API key, and the arXiv export API. Use browser automation only when API results are incomplete, rate limited, or need page-level verification.

## What It Provides

- A reusable `SKILL.md` workflow for arXiv browser fallback
- A browser-use reference with arXiv DOM extraction notes
- A small URL builder for arXiv export API and browser search pages
- A JSONL-oriented paper metadata schema for downstream research pipelines

## Install

Copy this repository into your Codex skills directory, or reference the skill directly from a workspace:

```text
arxiv-browser-research/
  SKILL.md
  agents/openai.yaml
  references/browser-use-arxiv.md
  scripts/arxiv_query_urls.py
```

## Usage

Generate conservative arXiv API and browser URLs:

```sh
python scripts/arxiv_query_urls.py "large language model interpretability" --limit 10
```

Generate JSONL for multiple queries:

```sh
python scripts/arxiv_query_urls.py "retrieval augmented generation" "agentic research automation" --limit 5 --jsonl
```

## Safety and Politeness

- Prefer official APIs and caches before browser automation.
- Do not bypass CAPTCHAs, login gates, bot protection, paywalls, robots rules, or site policies.
- Restrict browser-use sessions to arXiv domains when using this workflow.
- Cache results and deduplicate by DOI, arXiv ID, normalized title, and URL.

## Related Work

- [browser-use](https://github.com/browser-use/browser-use)
- [OpenAlex](https://openalex.org/)
- [arXiv API](https://info.arxiv.org/help/api/index.html)
- [AutoResearchClaw](https://github.com/aiming-lab/AutoResearchClaw)
