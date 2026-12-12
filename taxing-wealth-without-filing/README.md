# Taxing Wealth Without Filing

The paper *Taxing Wealth Without Filing: From Self-Reporting to Participation*, December 2026 version, and its supplementary appendix. An earlier version is on SSRN ([6457078](https://ssrn.com/abstract=6457078)).

## What's here

| Path | What it is |
|---|---|
| `paper.pdf` | The paper, typeset |
| `paper.md` | The same text in Markdown |
| `supplementary-appendix.pdf` | The Supplementary Appendix, typeset |
| `supplementary-appendix.md` | The same text in Markdown |
| `figure1.png` | Figure 1 of the paper |
| `code/figure1.py` | Draws Figure 1 from the parameters of Section S5 of the appendix. Needs Python with numpy and matplotlib; run `python figure1.py` |
| `code/prices_and_collections.py` | The arithmetic behind Tables 2, 4, and B3 of the paper, and the growth and break-even figures of Sections 7.2 and 7.3: prices and collections by claim class when the tax replaces the corporate income tax and is a minimum for real property, with the existing property tax counted toward it, and the premium at which an issuer would leave, for a firm that can move all of its value and for one that can move part of it. Plain Python; run `python prices_and_collections.py` |
| `code/household_assets_by_treatment.py` | The arithmetic behind Table 3 of the paper: what share of household assets bears the tax, inflation, or neither, from the Financial Accounts of the United States, with the shares of S corporations and foreign issuers removed. Plain Python; run `python household_assets_by_treatment.py` |
| `code/private_business_band.py` | The calculation behind Section S6 of the appendix (Tables S4, S6, and S7). Needs Python with numpy; run `python private_business_band.py` |
| `code/passthrough_difference.py` | The calculation behind Section S6.8 of the appendix (Tables S9 and S10): what the difference rule would collect from partnerships and S corporations, from IRS tables for tax year 2022. Needs Python with numpy and `private_business_band.py` in the same folder; run `python passthrough_difference.py` |

## What the appendix contains

- **S1. Implementation conventions for the registered tax base** — Definitions S0–S16 (recognized value, tax unit, qualifying register, control, pure holding conduit, site-right real-property claim, and others), the collection method for each claim class (Table S1), continuity under organizational events, boundary conventions, the business forms that are outside the base, which corporations count as domestic, and the rule that a foreign company carries on a U.S. business through a U.S. corporation.
- **S2. Non-consolidation** — why the tax is levied claim by claim and not on consolidated net worth, and what that costs: Propositions S1–S4, including the restricted neutrality property P6.
- **S3. Additional remarks and formal statements** — title dependence and the participation margin; how the paper applies open-refusal assessment, with a worked example, the components of the system (Table S8), and the site-right convention for real property; the formal statements on collection (Propositions S5–S6, Corollaries S1–S2); four further empirical predictions; the direct-claims baseline and wrappers; the capitalization formula, the conversion between statutory and effective rates, and institutional quality and the revenue-maximizing rate (Propositions S7–S8, Corollary S3), moved from Section 6 of the paper.
- **S4. Comparison with existing approaches** — the six properties P1–P6 around which earlier versions organized the results, and Table S2.
- **S5. The participation margin: a stylized simulation** — the revenue curve when owners choose whether to register, with assumed parameters (Table S3).
- **S6. How much of the value of private firms a register would carry** — the band of register values around the level that outside bids enforce if all private firms with more than one owner were in the base, from IRS data on firm size and the companion papers' calibration (Tables S4–S7). It supports the paper's choice to tax corporations by value and leave partnerships and S corporations under the income tax. Section S6.8 estimates what the difference rule would collect from those firms on tax data for 2022 (Tables S9 and S10).

Labels that begin with S are defined in the appendix. All other section, definition, proposition, theorem, corollary, and rule numbers refer to the paper.

## Companion papers

The assessment system used in Section 3.2 of the paper is developed in:

- *Valuation by Open Refusal* ([SSRN 7685778](https://ssrn.com/abstract=7685778))
- *Assessment Without Appraisal: Implementing Valuation by Open Refusal* ([SSRN 7685803](https://ssrn.com/abstract=7685803))
