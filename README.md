# Ledgerline

[![Try the demo](https://img.shields.io/badge/Try%20the%20demo-hrazi.github.io%2FLedgerline-0F5D4C)](https://hrazi.github.io/Ledgerline/)

Real Time Investment portfolio manager. Ledgerline drafts citation-first IC memos for PE and VC teams: every number links to its source, and unsourced claims are flagged.

## Try the demo

**[hrazi.github.io/Ledgerline](https://hrazi.github.io/Ledgerline/)** is a 3-step guided tour in your browser, with nothing to install:

1. **Meet Ledgerline**: the landing page.
2. **Ask the data room**: cited answers, an information-gaps checklist, and unverified claims marked in amber.
3. **Draft the IC memo**: margin sidenotes for every citation, plus editable text that reflows live.

After the tour, **Explore the app** opens the full product. Every link works:

| Area | Pages |
| --- | --- |
| App | [Home](https://hrazi.github.io/Ledgerline/home.html) · [Deals pipeline](https://hrazi.github.io/Ledgerline/deals.html) · [Deal pages](https://hrazi.github.io/Ledgerline/deal.html?d=heron) · [Deal workspace](https://hrazi.github.io/Ledgerline/workspace.html) · [IC memo](https://hrazi.github.io/Ledgerline/memo.html) · [Memos](https://hrazi.github.io/Ledgerline/memos.html) · [Memo history](https://hrazi.github.io/Ledgerline/memo-history.html) · [Info gaps](https://hrazi.github.io/Ledgerline/gaps.html) · [Audit trail](https://hrazi.github.io/Ledgerline/audit.html) · [Source viewer](https://hrazi.github.io/Ledgerline/source.html?doc=CIM.pdf&p=14) |
| Site | [Landing](https://hrazi.github.io/Ledgerline/) · [Pricing](https://hrazi.github.io/Ledgerline/pricing.html) · [Security](https://hrazi.github.io/Ledgerline/security.html) · [Sign in](https://hrazi.github.io/Ledgerline/signin.html) · [Request a demo](https://hrazi.github.io/Ledgerline/request-demo.html) |

Companies, figures and customers in the demo are illustrative.

The site is built from `design/reference/` and the page fragments in `demo/` by `scripts/build_demo.py` and deployed by `.github/workflows/pages.yml` on every push to `main`. To preview it locally:

```sh
python3 scripts/build_demo.py && python3 -m http.server -d _site 8000
```

## Docs

- [`DESIGN.md`](DESIGN.md): design system.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): technical architecture.
