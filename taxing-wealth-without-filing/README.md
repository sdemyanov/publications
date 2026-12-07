# Taxing Wealth Without Filing

The paper *Taxing Wealth Without Filing: From Self-Reporting to Participation*, December 2026 version, and its supplementary appendix. An earlier version is on SSRN ([6457078](https://ssrn.com/abstract=6457078)).

## What's here

| Path | What it is |
|---|---|
| `paper.pdf` | The paper, typeset |
| `paper.md` | The same text in Markdown |
| `supplementary-appendix.pdf` | The Supplementary Appendix, typeset |
| `supplementary-appendix.md` | The same text in Markdown |
| `code/prices_and_collections.py` | The arithmetic behind Tables 2 and 3 of the paper: prices and collections by claim class when the tax replaces the corporate income tax. Plain Python; run `python prices_and_collections.py` |
| `code/household_assets_by_treatment.py` | The arithmetic behind Table 4 of the paper: what share of household assets bears the tax, inflation, or neither, from the Financial Accounts of the United States. Plain Python; run `python household_assets_by_treatment.py` |
| `code/private_business_band.py` | The calculation behind Section S6 of the appendix (Tables S4, S6, and S7). Needs Python with numpy; run `python private_business_band.py` |

## What the appendix contains

- **S1. Implementation conventions for the registered tax base** — Definitions S0–S16 (recognized value, tax unit, qualifying register, control, pure holding conduit, site-right real-property claim, and others), the collection method for each claim class (Table S1), continuity under organizational events, and boundary conventions.
- **S2. Non-consolidation** — why the tax is levied claim by claim and not on consolidated net worth, and what that costs: Propositions S1–S4, including the restricted neutrality property P6.
- **S3. Additional remarks on Sections 3 and 6 of the paper** — title dependence and the participation margin; how the paper applies open-refusal assessment, including the site-right convention for real property; collection and the recorded holder.
- **S4. Comparison with existing approaches** — Table S2.
- **S5. The participation margin: a stylized simulation** — the revenue curve when owners choose whether to register, with assumed parameters (Table S3).
- **S6. How much of the value of private firms a register would carry** — the band of register values around the level that outside bids enforce if all private firms with more than one owner were in the base, from IRS data on firm size and the companion papers' calibration (Tables S4–S7). It supports the paper's choice to tax corporations by value and leave partnerships and S corporations under the income tax.

Labels that begin with S are defined in the appendix. All other section, definition, proposition, theorem, corollary, and rule numbers refer to the paper.

## Companion papers

The assessment system used in Section 6.3 of the paper is developed in:

- *Valuation by Open Refusal* ([SSRN 7685778](https://ssrn.com/abstract=7685778))
- *Assessment Without Appraisal: Implementing Valuation by Open Refusal* ([SSRN 7685803](https://ssrn.com/abstract=7685803))
