# My Daughter Will Help Pay for Your Retirement — appendix

Data and code behind the numbers in the essay ([article.md](article.md)).

## What's here

| Path | What it is |
|---|---|
| `article.md` | The essay, including the appendix |
| `code/scf_model.py` | Earnings tax and family payment, computed family by family on the Survey of Consumer Finances 2025 |
| `code/extract_roster.py` | Builds `data/roster.csv` (household members' ages and children living elsewhere) from the full SCF dataset |
| `code/ss_pool_model.py` | Social Security: how much of retirement contributions stays in the common pool |
| `data/scfp2025excel.zip` | SCF 2025 summary extract (CSV), as published by the Federal Reserve |
| `data/scf2025s.zip` | SCF 2025 full public dataset (Stata), as published by the Federal Reserve |
| `data/roster.csv` | Columns extracted from the full dataset by `extract_roster.py` |
| `results_*.txt` | Output of both scripts |

## Reproduce

```
pip install pandas numpy
unzip data/scfp2025excel.zip -d data/
python3 code/scf_model.py data/SCFP2025.csv data/roster.csv
python3 code/ss_pool_model.py
```

To rebuild `roster.csv` from scratch: `unzip data/scf2025s.zip -d data/` and run `python3 code/extract_roster.py data/p25i6.dta data/roster.csv`.

## Rules modeled

- Earnings tax: 30% for a family that has never had a child, 15% with one child, 0% with two or more.
- Family payment, for families with kids under 18 at home: λ × earnings × kids − 3% × net worth, floored at zero and capped at counted earnings. Earnings are pay for work (wages, including stock compensation, plus self-employment income), counted as at least $15,080 (full-time federal minimum wage) and at most the 95th percentile of earnings among families not yet retired (about $360,000). λ is set so payments equal collections.
- Social Security: every worker with a living parent aged 65+ directs 90% of their retirement contributions to that parent (worst case for the pool); the rest is shared equally among retired workers.

## Sources

- Federal Reserve Board, [Survey of Consumer Finances 2025](https://www.federalreserve.gov/econres/scfindex.htm) and its [codebook](https://www.federalreserve.gov/econres/files/codebk2025.txt).
- SSA, [Fast Facts 2026](https://www.ssa.gov/policy/docs/chartbooks/fast_facts/2026/fast_facts26.html) (payroll tax rates, beneficiaries), [OASI trust fund income](https://www.ssa.gov/oact/STATS/table4a1.html), [period life table](https://www.ssa.gov/oact/STATS/table4c6.html).
- BLS, [employment by age](https://www.bls.gov/cps/cpsaat03.htm).

## Limitations

- Static: nobody changes how much they work or how many kids they have.
- The survey counts stepchildren as children even if not raised, and misses children who have died.
- SCF earnings are for 2024. The Social Security part uses an assumed age-earnings profile.
