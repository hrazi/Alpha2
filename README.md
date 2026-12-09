# Ledgerline

[![Try the demo](https://img.shields.io/badge/Try%20the%20demo-hrazi.github.io%2FLedgerline-0F5D4C)](https://hrazi.github.io/ledgerline/)

Real Time Investment portfolio manager. Ledgerline drafts citation-first IC memos for PE and VC teams: every number links to its source, and unsourced claims are flagged.

## Try the demo

**[hrazi.github.io/Ledgerline](https://hrazi.github.io/Ledgerline/)** is a 3-step guided tour in your browser, with nothing to install:

1. **Meet Ledgerline**: the landing page.
2. **Ask the data room**: cited answers, an information-gaps checklist, and unverified claims marked in amber.
3. **Draft the IC memo**: margin sidenotes for every citation, plus editable text that reflows live.

Companies, figures and customers in the demo are illustrative.

The site is built from `design/reference/` by `scripts/build_demo.py` and deployed by `.github/workflows/pages.yml` on every push to `main`. To preview it locally:

```sh
python3 scripts/build_demo.py && python3 -m http.server -d _site 8000
```

## Docs

- [`DESIGN.md`](DESIGN.md): design system.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): technical architecture.
