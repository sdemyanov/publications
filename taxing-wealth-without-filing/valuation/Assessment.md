---
lang: en
title-meta: "Taxing Wealth Without Filing | Assessment under uncertainty"
---

# How much understatement attracts a bid?

A prospective buyer who bids too high may end up owning the asset. A buyer who bids too low may earn too little for identifying an understatement. This trade-off separates the smallest discrepancy worth pursuing from the error that remains after a bid.

## A single opportunity to bid

The mechanism follows Section 3.2 and the two open-refusal papers cited there. The calculations below are independent. Let $V$ be the bidder’s expected value of the entire asset, conditional on the information available when deciding whether to bid. The register shows $rV$. The informed owner observes the realization $XV$, where $X>0$ and $E[X]=1$. An outsider offers $abV$ for fraction $a$ at a whole-asset valuation $bV>rV$. The bidder pays an entry cost $K$ regardless of outcome.

Acceptance gives the bidder $a(X-b)V$. Refusal gives the bidder $h(b-r)V$, where $h$ is the present value of the finder’s charge per dollar of correction. Assume risk neutrality, a divisible common claim, no private benefits of control and a binding offer. Holding other costs of the two choices equal, the owner chooses the less costly transfer. Expected net profit per dollar of value is

$$
\pi(b)=E\big[\min\{a(X-b),\ h(b-r)\}\big]-K/V.
$$

The owner accepts if $X\leq t=b+(h/a)(b-r)$. The bidder thus faces adverse selection even when the fee is certain conditional on refusal. For a continuous distribution $F$, the derivative is $h[1-F(t)]-aF(t)$. The objective is concave. Write $p=h/(a+h)$ and $x_p=F^{-1}(p)$. An interior optimum satisfies

$$
b^*=(1-p)x_p+pr,\qquad
\pi(b^*)=ap\big(E[X\mid X\leq x_p]-r\big)-K/V .
$$

## An entry condition

A profitable upward bid exists exactly when $1-r$ exceeds the following threshold. If the threshold reaches one, even an initial assessment of zero attracts no profitable bid.

$$
g^*=\underbrace{1-E[X\mid X\leq x_p]}_{\text{selection risk}}
     +\underbrace{\frac{K}{V}\left(\frac1a+\frac1h\right)}_{\text{cost of entry}}.
$$

The condition implies $r<x_p$, so the interior solution is feasible whenever entry pays. For distributions with atoms, replace the conditional mean by the average of the lowest $p$ quantiles. At a fixed block size, fee and signal quality, only the second term vanishes as $V$ grows. With exact information, the first term is zero in the limit.

For the reference company on the next page, selection risk contributes 13.56 percentage points. A fixed cost of \$100,000 adds 10.33 points at \$100 million and 1.03 points at \$1 billion.

The threshold compares the register with the bidder’s estimate. It gives neither a bound on the error relative to realized value nor a forecast of how much wealth the register records.

\newpage

# Private firms and the age of information

For illustration let $\log X\sim N(-s^2/2,s^2)$. If $z=\Phi^{-1}(p)$, the conditional mean in the entry condition is $\Phi(z-s)/p$. The reference experiment uses a 5 percent block, a fixed cost of \$100,000 and a finder’s charge of 0.6 percent a year paid for two discounted years in expectation, so $h=0.012$. These are scenario inputs. The experiment assumes a known cost and no additional signal between entry and bidding.

We use $s=0.10$ as a scale for disagreement. In a 2010–16 sample, Agarwal et al. report a mean coefficient of variation of 10 percent across fund families valuing the same private security in the same quarter [1]. The sample concerns venture investments. Disagreement can reflect stale marks, and investors may share errors. It does not identify a bidder’s conditional error.

### Figure 1. A fixed cost falls relative to value as the asset grows

![](entry.png)

### Table 1. Minimum shortfall for profitable entry, percent of estimated value

| Equity value | $s=5\%$ | $s=10\%$ | $s=20\%$ | 30 days | 90 days |
|:-------------|--------:|---------:|---------:|--------:|--------:|
| \$10 million | — | — | — | — | — |
| \$20 million | 58.6 | 65.2 | 77.5 | 77.0 | 89.4 |
| \$50 million | 27.6 | 34.2 | 46.5 | 45.7 | 57.9 |
| \$100 million | 17.3 | 23.9 | 36.2 | 34.2 | 45.5 |
| \$1 billion | 8.0 | 14.6 | 26.9 | 21.5 | 30.1 |
| \$10 billion | 7.0 | 13.7 | 26.0 | 17.2 | 22.5 |


A dash denotes no profitable entry even at zero. The last two columns start at $s=0.10$ and add an independent innovation observed by the seller before acceptance. For $L$ days of delay, $s_L^2=0.10^2+\sigma(V)^2 L/365$. We treat the U.S. decile volatilities in Damodaran [2] as annual scales, interpolate against log mean capitalization, and hold endpoints fixed. These public-market proxies stress the cost of stale information. A shock revealed only after acceptance does not affect selection under risk neutrality.


\newpage

# What reaches the register

When a bid is refused, the register rises to $b^*V$. On a sale of an existing block it rises only in proportion to the share sold, to $[r+a(b^*-r)]V$. A cash issuance is a different event. The expected assessment after one opportunity, relative to the initial estimate, is therefore

$$
E[R_1]/V=r+[1-p(1-a)](b^*-r)
$$

when entry pays. Otherwise the record remains at $rV$. A bidder observes the register before bidding. The owner observes $X$ before deciding. Repeated bidding would reveal information about $X$ and requires a separate model.

## A worked example

Suppose the bidder values a company at \$1 billion and the register shows \$800 million. At the reference parameters the 20 percent shortfall exceeds the 14.6 percent entry threshold. The optimal offer is \$44.54 million for 5 percent, implying a valuation of \$890.78 million. The owner accepts with probability 19.35 percent. The register then shows \$804.54 million. Refusal raises it to \$890.78 million. The probability-weighted mean of those two records is \$874.09 million.

### Table 2. How block size affects a \$1 billion firm

| Block offered for | Gap for entry | Chance of sale given entry | Mean record from zero |
|:------------------|--------------:|---------------------------:|----------------------:|
| 1% | 9.1% | 54.5% | 21.0% |
| 5% | 14.6% | 19.4% | 60.1% |
| 20% | 19.4% | 5.7% | 76.5% |

Each row fixes the permitted block exogenously. A smaller block limits the bidder’s exposure, but the owner can avoid the charge by selling a smaller stake. A successful small purchase moves the record less. For a 5 percent block the expected record starts at 60.1 percent from zero but reaches 87.4 percent from an initial 80 percent. The probability of sale comes from the owner’s assumed decision, not from observed bids.

## Which assumptions drive the result?

If the owner ignores the fee when deciding whether to sell, the threshold for the same billion-dollar company is 14.5 percent. If refusing also costs two years of additional tax at 2.5 percent on the part of the correction avoided by selling, it is 12.4 percent. Both alternatives are numerical optimizations with the original bidder payoffs. A seller who values control or continued occupancy may behave differently.

At the reference cost and block size, a threshold as low as 2.5 percent for a \$1 billion firm requires $s$ of about 1.04 percent or less. At \$10 billion a threshold of 0.4 percent requires $s$ of about 0.21 percent or less. Evidence on that precision would have to come from bids, transactions and subsequent prices.

\newpage

# Homes and realized assessment errors

A bidder who must buy the entire home faces a different downside. We set $a=1$ and use the off-market Zestimate median absolute percentage error of 7.22 percent [3] as a scale. For the lognormal experiment, solving $P(|1/X-1|\leq0.0722)=0.5$ gives $s=0.1069$. The denominator is the realized sale price. An algorithm’s error on homes that subsequently sold need not describe an informed buyer or a home that never sells. No separate volatility shock is added.

### Table 3. Minimum shortfall for a whole-home bid, by bidder entry cost

| Estimated value | \$250 | \$1,000 | \$5,000 |
|:----------------|------:|--------:|--------:|
| \$250,000 | 33.1% | 58.4% | — |
| \$500,000 | 28.9% | 41.6% | — |
| \$1 million | 26.8% | 33.1% | 66.9% |
| \$2 million | 25.8% | 28.9% | 45.8% |
| \$5 million | 25.1% | 26.4% | 33.1% |

The fee assumption is unchanged. A dash means no profitable bid from zero. The whole-home outcome depends on the lowest 1.19 percent of the bidder’s value distribution. The median error cannot establish that tail. For example, with a common coefficient of variation of 10 percent, the costless threshold is 23.2 percent under a lognormal distribution but 43.6 percent if 5 percent of outcomes are at $0.564$ and the remainder at $1.023$ times the estimate. These are sensitivity cases.

### Table 4. Absolute error after one opportunity, percent of realized value

| Asset | Initial record / estimate | Bid? | Median | 90th percentile |
|:------|--------------------------:|:----:|-------:|----------------:|
| \$1bn firm | 50% | Yes | 20.4 | 40.8 |
| \$1bn firm | 80% | Yes | 11.0 | 21.2 |
| \$1bn firm | 100% | No | 6.8 | 16.6 |
| \$1m home | 50% | Yes | 21.8 | 31.8 |
| \$1m home | 80% | No | 19.5 | 29.8 |
| \$1m home | 100% | No | 7.2 | 17.8 |

Errors are $|R_1/(VX)-1|$ under the stated distributions, with a \$1,000 bidder entry cost for homes. Sale and refusal use the same draw of $X$ as the error calculation. A pre-existing mark equal to the bidder’s estimate can still differ from the realized price.

## Overassessment

An owner who can safely reduce an assessment by $uV$ saves $\tau uV$ a year if the tax binds. Ignoring sale risk, a binding offer costing 1 percent of value breaks even at a 9.8 percent excess for five years of savings discounted at 7 percent, or 2.8 percent for perpetual savings. Neither figure caps excess assessments for an owner unwilling to sell.


\newpage

# Private business in the aggregate

Two calculations use different populations. The first preserves the size distribution and legal-form weights in Section S6.3 [4]. The second uses the more recent tax data in Section S6.8 [5] to compute payments after the owners’ income tax credit. They answer different questions.

## One bidder and a starting record

With an initial entry of zero, the model produces a profitable bid above \$11.95 million under the reference assumptions. This cutoff follows from $K/(apE[X\mid X\leq x_p])$. A recorded issuance, sale or higher owner declaration can give a smaller firm a positive assessment even without a bid.

### Table 5. Share of estimated equity value recorded after one opportunity

| Firm size | Weight | From zero | From 50% | From 80% |
|:----------|-------:|----------:|---------:|---------:|
| Under \$7.5m | 32.9% | 0.0% | 50.0% | 80.0% |
| \$7.5m to \$20m | 10.4% | 27.4% | 50.0% | 80.0% |
| \$20m to \$63m | 12.9% | 60.1% | 69.8% | 80.0% |
| \$63m to \$1bn | 21.7% | 60.1% | 77.2% | 83.9% |
| Above \$1bn | 22.1% | 60.1% | 77.2% | 87.4% |
| **All firms** | **100%** | **36.9%** | **64.4%** | **82.5%** |

The bins retain the earlier cutoffs for comparison. Starting ratios are imposed on every firm. A single profitable bid from zero has the same expected proportional effect for firms of different sizes when uncertainty, fees and the block size are fixed. Fixed cost determines whether a bid occurs.

### Table 6. Annual top-ups after the credit, billions of dollars

| Business form | From zero | From 50% | From 80% | Full value |
|:--------------|----------:|---------:|---------:|-----------:|
| S corporations | 0.0 | 0.0 | 0.0 | 0.0 |
| Operating partnerships | 5.3 | 10.8 | 15.1 | 26.7 |
| Real estate partnerships | 54.7 | 72.1 | 94.1 | 118.0 |
| **Total** | **60.0** | **83.0** | **109.2** | **144.7** |

For each possible recorded ratio $q$ after the bid, apply $y[\tau qV-T]_+/(y+\tau)$ before averaging, as in Section S6.8. Here $T$ is the owners’ income tax on the business, $y=7\%$ and $\tau=2.5\%$. This convention capitalizes the shortfall holding the dollar assessment gap fixed. Keeping $q$ fixed instead replaces the denominator by $y+\tau q$ and gives totals of \$64.6, \$88.8, \$114.0 and \$144.7 billion.

The first column is an experiment with no prior records and one opportunity per firm. It is not a revenue floor. With fresh, exact valuations for a randomly chosen half of each group and the rest starting from zero, the first convention gives \$102.4 billion. Actual frequencies and selection into financing are unknown. The property partnership charge is sensitive to ownership structure.

\newpage

# Revenue under incomplete assessment

The distinction that matters for revenue is between dispersion across individual properties and a shortfall in the value of the base as a whole. Neither the home error statistic nor the threshold for a bid determines that shortfall.

## Direct property tax

Let $q$ be assessed value relative to the post-reform market price. For a property initially worth $P_0$, hold the existing effective tax rate $t_0$ fixed on market value. With fixed rents and required yield $y$, price adjusts to $P_0(y+t_0)/(y+\max(t_0,\tau q))$. Additional annual collections are

$$
\Delta G(q)=P_0\,y\frac{[\tau q-t_0]_+}{y+\max(t_0,\tau q)}.
$$

Apply the same ratio to every property in the wider count of the paper’s Table 2, using \$53.32 trillion, $t_0=352.3/38{,}800$, $y=7\%$ and $\tau=2.5\%$ [6]. The last column adds the net corporate replacement and excludes the separate business top-ups on page 5.

### Table 7. Net additional annual receipts, billions of dollars

| Assessment ratio | Property | Corporate, net | Combined, net |
|:-----------------|---------:|---------------:|--------------:|
| 70% | 359 | 402–556 | 761–915 |
| 80% | 453 | 402–556 | 855–1,009 |
| 90% | 542 | 402–556 | 944–1,098 |
| 95% | 584 | 402–556 | 986–1,140 |
| 100% | 625 | 402–556 | 1,028–1,182 |
| 110% | 705 | 402–556 | 1,107–1,261 |

If half the initial property value is assessed at 90 percent and half at 110 percent, the same formula gives \$623 billion. With a common 90 percent ratio it gives \$542 billion. A large error on a given parcel may therefore matter much more for fairness than for aggregate revenue.

## Corporate replacement

With level profits, listed corporate equity of \$38.833 trillion and profit-tax rates of 13.52 percent (approximately) and 21 percent, the new tax on listed companies alone adds \$402–480 billion net of \$425 billion replaced. The upper case adds \$75.5 billion from full assessment of an illustrative \$3.24 trillion in private C corporations. The lower case allows zero. This range preserves the two scenarios of the paper’s Table 2.

The small-firm proxy for private C corporations omits large private issuers. It cannot identify an interior estimate. The calculation holds participation, investment and legal form fixed, excludes valuation costs from government receipts, and omits cross-claim price feedback. The finder’s charge goes to the bidder.

\newpage

# Interpretation and reproducibility

## What would identify the parameters?

Record the date and terms of the last transaction, the assessed value before each bid, the block offered for, the response, and the time for which the fee is paid. Subsequent independent sales of the same rights would allow a comparison with the historical assessment. A useful validation sample must include assets that attract no bids. Observing only completed sales selects on the owner’s acceptance decision.

For public shares the exchange already supplies the tax price. A useful test would hide quotes as of a particular date, infer prices from lagged information, and compare with actual contemporaneous quotes by size and liquidity. That exercise would identify the cost of stale prices for traded firms. Extrapolation to private firms still requires assumptions about disclosure, control and liquidity.

## Scope of the calculations

The fee, block, bidder costs, owner information and number of opportunities are scenario choices. The estimated size distribution and the owner tax rates come from the tax paper. The two open-refusal manuscripts supply the institutional rules only. All bid and revenue calculations here are independent of their numerical results. They do not model a sequence of strategic bids, changing control, owner-initiated reductions, entry by several competing investors or endogenous duration of the fee.

The accompanying scripts calculate the thresholds analytically, verify them by numerical integration and check the conditional error distributions against simulated draws. The files include the size and tax data used, outcomes for alternate parameter choices and the full calculation behind each table.

## Sources and data notes

[1] Agarwal, V., B. Barber, S. Cheng, A. Hameed and A. Yasuda. *Private Company Valuations by Mutual Funds.* [Working version, Table 1, panel D](https://uncipc.org/wp-content/uploads/2019/10/Private-Company-Valuations-Agarwal-et-al.pdf) for the reported dispersion. [Published article](https://doi.org/10.1093/rof/rfac037), *Review of Finance* 27 (2023), 693–738.

[2] Damodaran, A. [Risk Measures by Market Cap Class (US)](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/mktcaprisk.html), January 2026. Arithmetic mean size within each decile, median standard deviation. The smallest decile averages \$15.6 million. The table does not supply a private-firm error distribution.

[3] Zillow. [What is a Zestimate?](https://www.zillow.com/zestimate/) U.S. off-market median absolute percentage error, snapshot used in this calculation. The published metric changes over time.

[4] [Supplementary Appendix, S6.3](https://github.com/sdemyanov/publications/blob/3ec6aede8b74e3e648dd0d3557f816a10cc987f9/taxing-wealth-without-filing/supplementary-appendix.md). IRS Integrated Business Data 2003, scaled to 2022. Private business weights use Campbell and Robbins, with sole proprietorships excluded.

[5] IRS, tax year 2022. [Partnerships, Tables 15–17](https://www.irs.gov/statistics/soi-tax-stats-partnership-data-by-size-of-total-assets) and [S corporations, Table 3.2](https://www.irs.gov/statistics/soi-tax-stats-corporation-income-tax-returns-complete-report-publication-16). Rates and class imputations as in S6.8. Finance and insurance partnerships excluded.

[6] [Taxing Wealth Without Filing, Table 2 and Appendix B.6](https://github.com/sdemyanov/publications/blob/3ec6aede8b74e3e648dd0d3557f816a10cc987f9/taxing-wealth-without-filing/paper.md). Household real property, corporate equity and revenue inputs as of version 66. The existing rate uses [Wade (2024)](https://eyeonhousing.org/2024/10/property-taxes-by-state-2023/).
