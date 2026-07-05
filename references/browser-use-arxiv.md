# Browser-use arXiv Reference

## Browser Profile

Use browser-use with a restricted browser profile:

```python
from browser_use import BrowserProfile

browser_profile = BrowserProfile(
    allowed_domains=["*.arxiv.org", "arxiv.org"],
    enable_default_extensions=False,
)
```

Only add other domains when the user explicitly asks for cross-source verification.

## Task Prompt Pattern

Use a narrow task prompt. Keep it extraction-oriented, not exploratory:

```text
Open the arXiv search URL below. Extract the first N papers as structured JSON.
For each paper return title, authors, arxiv_id, abstract, url, pdf_url,
submitted date, and subjects. Do not leave arxiv.org. Do not solve CAPTCHAs
or bypass access controls.

URL: https://arxiv.org/search/?query=...
```

## DOM Extraction Pattern

Prefer DOM extraction over screenshots. On arXiv search pages, paper rows are usually `li.arxiv-result`:

```javascript
[...document.querySelectorAll("li.arxiv-result")].slice(0, 20).map((item) => {
  const links = [...item.querySelectorAll("p.list-title a")];
  const absUrl = links.find((a) => /arxiv:/i.test(a.innerText))?.href || "";
  const pdfUrl = links.find((a) => /pdf/i.test(a.innerText))?.href || "";
  const arxivId = (absUrl.match(/\/abs\/([^?#]+)/) || [])[1] || "";

  return {
    title: item.querySelector("p.title")?.innerText.trim() || "",
    authors: [...item.querySelectorAll("p.authors a")].map((a) => a.innerText.trim()),
    arxiv_id: arxivId,
    abstract:
      item.querySelector("span.abstract-full")?.innerText.replace(/\s*Less\s*$/, "").trim() ||
      item.querySelector("span.abstract-short")?.innerText.trim() ||
      "",
    url: absUrl,
    pdf_url: pdfUrl,
    subjects: item.querySelector("div.tags")?.innerText.trim() || "",
    submitted: item.querySelector("p.is-size-7")?.innerText.trim() || ""
  };
});
```

If selectors change, inspect the page DOM and adjust selectors. Do not parse screenshots when DOM text is available.

## Politeness Rules

- Use the arXiv export API before browser fallback.
- Limit web search pages to the minimum needed count.
- Sleep between repeated browser page loads.
- Reuse cached results across retry loops.
- Stop when blocked by CAPTCHA, login, or bot-protection pages.

## AutoResearchClaw Integration Notes

Use `source="arxiv_browser"` so browser fallback results can be measured separately from API results. Keep the fallback disabled by default and expose it through config, for example:

```yaml
literature_search:
  browser_fallback:
    enabled: false
    engine: browser_use
    allowed_domains:
      - "*.arxiv.org"
```

For a first PR, prefer configuration and documentation. Add browser fallback only after maintainers accept the boundary between core literature search and optional browser-use integration.
