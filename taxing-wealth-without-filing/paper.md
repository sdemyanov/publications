# Taxing Wealth Without Filing

**From Self-Reporting to Participation**

Sergey Demyanov (Independent Researcher, sergey@demyanov.net) · December 2026 · First version: March 2026

## Abstract

Wealth taxes have failed where they relied on taxpayers to report their wealth. This paper studies a wealth tax that requires no return: liability is assessed from registries and collected by intermediaries, so the owner decides only whether to hold wealth in registered form. Owners register claims because registration makes them enforceable, transferable, and pledgeable; a tax on registered claims lowers that gain. The paper models that choice. Registration follows a wealth threshold, the unregistered reserve is bounded, and the registered share converges to one for large claims that depend on title. Because owners choose the base, a higher rate shrinks coverage, and the revenue-maximizing rate lies below the registration premium. The tax reaches real property and corporate stock, over half of U.S. household assets, and replaces the corporate income tax; inflation erodes fixed-dollar claims, another fifth. At 2.5 percent it adds \$1.4 to \$1.5 trillion a year to revenue.

**JEL codes:** H21, H24, H26, D82

**Keywords:** wealth taxation, tax compliance, property rights, third-party reporting, endogenous participation, tax administration

# 1. Introduction

Tax compliance is nearly complete where a third party reports the base and weak where the taxpayer does (Kleven et al. 2011; Slemrod 2019). Wealth taxes have mostly sat on the weak side. European wealth taxes were repealed in part because they relied on self-reported valuations without adequate third-party verification (Scheuer and Slemrod 2021). Evasion also rises steeply with wealth: in Scandinavian data linked to leaked offshore records, the top 0.01% evade approximately 25% of their taxes, compared to under 5% for the general population (Alstadsæter, Johannesen, and Zucman 2019).

Sweden shows that what matters is who supplies the number. When Sweden limited the duty to fill in wealth information to taxpayers above the exemption threshold, the number of wealth taxpayers above the threshold fell by about 20 percent, although third parties already reported most assets. When the tax authority began pre-populating returns with third-party-reported wealth, the number rose by almost as much (Saez and Seim 2025). Leaving the report to the taxpayer lost base; having the administration fill it in recovered it.

This paper studies the limiting case of that logic: a wealth tax in which the taxpayer supplies nothing. Liability on a claim is computed from the registry or intermediary that records it and is collected there — by share issuance for listed equity, by issuer remittance for unlisted corporations, and by a charge attached to the title for other registered claims. No return is filed, and no value is declared that could lower the tax. What remains of the compliance problem is one decision that the model of Allingham and Sandmo (1972) does not contain: whether to hold wealth in registered form at all.

Owners have a private reason to do so. Registration makes a claim enforceable against third parties, transferable at market value, and usable as collateral, and it protects priority in dispute or insolvency (de Soto 2000; Arruñada 2003, 2012). For income, Kleven, Kreiner, and Saez (2016) show that firms' own record-keeping makes wages visible to the state, and the state piggybacks on it. Here owners' own demand for verified title makes wealth visible. A tax on registered claims lowers the net gain from registering, so the base is chosen by the people who are taxed.

The paper models that choice. A claim earns an annual return $y$; a share $z$ of its value depends on legally verifiable title; and registration raises the fraction of that share the owner can realize. The registration advantage is the resulting return premium minus the tax rate $\tau$ (Section 3). Section 4 derives three results. Claims whose value depends little on title stay outside the base at any positive rate (Corollary 1). Where the advantage is positive, an owner registers once wealth passes a threshold and keeps only a bounded reserve outside the registry (Proposition 2, Theorem 2), so the registered share of wealth converges to one as claims grow (Theorem 1). And the threshold rises with the tax rate, so the aggregate registered base falls as the rate rises (Propositions 3 and 4). A flat statutory rate then yields an effective rate on wealth that rises toward the statutory rate with claim size (Corollary 2). Because every claim in the base is verified by a third party, the decline in effective rates at the top that evasion produces under self-reporting does not arise on this base.

The government therefore trades rate against coverage. The revenue-maximizing rate is interior (Theorem 3) and satisfies the usual unit-elasticity condition (Proposition 6). The condition is standard; what the model adds is where the elasticity comes from. Slemrod and Kopczuk (2002) show that the elasticity of a tax base is partly chosen by the government, through the definition of the base and its enforcement. Here it is set by the registration premium, the cost of entering a registry, and the owner's motive for keeping a reserve outside it, and better registries and courts raise both the base and the revenue-maximizing rate (Proposition 8). For listed stock and recorded real property, where the owner has no unregistered form to move to, the tax is capitalized into prices. At a rate of 2.5 percent the price of real property falls by about a quarter. For corporations the tax replaces the corporate income tax, and the price of their stock falls by 7 to 15 percent. The tax collects about \$1.0 trillion a year on the U.S. household base, and \$1.8 to \$2.0 trillion when all holders are counted (Section 7.1). The margin that caps the rate is the issuer's choice of where to register, and listing premia place that cap between about 1 and 3 percent of value a year (Section 7.2).

Section 6 constructs the collection side. Corporate equity is taxed at the issuer on its market or assessed value. Partnerships and other firms whose profit is taxed on their owners' returns stay under the income tax and outside the base. Other registered claims need a value that a third party can verify. The paper uses the open-refusal assessment system of Demyanov (2026a, 2026b): an owner can raise an assessed value by declaring it, but can lower it only by offering the asset to the market and finding no buyer. Liability attaches to the recorded holder, so assessment does not require reconstructing who ultimately owns each entity (Corollary 4). The tax is levied claim by claim and is not a tax on consolidated net worth; a Supplementary Appendix sets out what that choice costs in neutrality across legal forms.

The design reaches most household wealth. In the Financial Accounts of the United States for the end of 2022, real property and corporate stock are up to 60 percent of household assets, once the real property of unincorporated businesses and the stock held through funds and retirement accounts are counted (Table 4). Fixed-dollar claims are a further 21 percent. They are outside the tax and lose value to inflation, which has averaged 2.4 percent a year since the Federal Reserve set its goal of 2 percent in 2012 (Section 2). No class of household assets that yields income without the owner's work is outside the tax, inflation, and the taxes on profit together (Section 7.1). What households hold directly is a smaller share: real estate net of mortgage debt and directly held stock are 37 to 39 percent of household net worth in the 2022 Survey of Consumer Finances (Appendix B).

*Related literature.* The paper speaks first to the debate on whether a wealth tax base can hold. Scheuer and Slemrod (2021) survey the evidence and find that behavioral responses to European wealth taxes depend heavily on design. Kopczuk (2019) identifies a deeper problem: the depth of public markets is not fixed, and incentives to go private would strengthen under a wealth tax. Mas-Montserrat, Durán-Cabré, and Esteller-Moré (2025) document avoidance after Spain reintroduced its wealth tax. Measured responses of taxable wealth to the tax rate differ by orders of magnitude across settings and methods (Seim 2017; Jakobsen et al. 2020; Londoño-Vélez and Ávila-Mahecha 2021; Brülhart et al. 2022; Advani and Tarrant 2021). The central object of the model is the margin these papers worry about: the decision to keep wealth in a recorded, taxable form. Broad-base proposals (Saez and Zucman 2019) require taxpayer disclosure and so retain a self-reporting margin on most of the base. The closest predecessor is Saez and Zucman (2022), who propose a wealth tax on corporate stock — publicly listed companies and large private companies — paid through share issuance. This paper differs in three respects: it models why wealth enters registries instead of taking the base as given, it extends the base beyond corporate stock to several registered asset classes, and it characterizes the rate-versus-coverage trade-off that endogenous registration creates. Recent theory shows that wealth taxation can improve allocation under heterogeneous returns to capital (Guvenen et al. 2023) and that long-run capital taxation need not be zero (Straub and Werning 2020). The present paper takes no position on whether wealth should be taxed and asks how such a tax can be collected.

The second literature concerns third-party reporting. Allingham and Sandmo (1972) established that rational taxpayers treat self-reporting as a gamble, weighing the benefit of underreporting against the probability and cost of detection. Slemrod (2019) surveys the literature that followed and identifies its central regularity: the mechanism that reliably collapses evasion is third-party information reporting. Kleven et al. (2011) document the sharp compliance gradient between third-party-reported and self-reported income. Pomeranz (2015), Naritomi (2019), and related work show that paper trails, withholding, and third-party reporting make tax systems self-enforcing in practice. Jensen (2022) shows that the shift toward employee-based work raises tax capacity through the same channel, and Kumler, Verhoogen, and Frías (2020) show that non-tax institutional reforms can improve wage reporting. This paper applies the same logic to wealth and, following Saez and Seim (2025), treats the design of the reporting obligation as part of enforcement.

The positive foundation comes from the property-rights literature. Demsetz (1967) argued that property rights emerge when the gains from internalization exceed the costs. De Soto (2000) argued that formal title unlocks capital value by enabling collateralization, transferability, and legal enforceability. Arruñada (2003, 2012) showed that registries solve hidden-encumbrance and sequential-exchange problems by transforming claims into rights opposable against the world. The paper takes that mechanism as established and adds its fiscal consequences: a closed-form registration threshold, a finite reserve, and comparative statics that the verbal arguments do not provide. Besley and Persson (2009, 2011) formalize the complementarity between legal capacity and fiscal capacity; the paper supplies one specific link for wealth. The mechanism also inverts Scott's (1998) notion of legibility as a top-down state project: here legibility is partly bottom-up, because owners enter registries for their own reasons.

Finally, the valuation of claims that rarely trade places the paper in the tradition of Harberger (1965), Levmore (1982), and the common ownership self-assessed tax (COST) of Posner and Weyl (2018). Under those designs a declared value is a standing obligation to sell, which creates the complementarity problems identified by Fennell (2016). The rule used here never forces a sale; its properties are established in two companion papers (Demyanov 2026a, 2026b), and the results on participation, coverage, and the tax rate do not depend on it.

*Scope.* The paper does not construct a general equilibrium model; the rate-versus-coverage trade-off is a partial-equilibrium characterization. It does not study a full anti-avoidance equilibrium over all financial-engineering margins, and it does not solve a welfare problem or determine the optimal rate. Fixed nominal claims — bank deposits, bonds, and other claims denominated in fixed dollar amounts — are outside the tax base; Section 2 explains how the paper treats them.

The remainder of the paper proceeds as follows. Section 2 defines the tax object. Section 3 derives the registration advantage and the set of claims for which it is positive. Section 4 derives the registration threshold, the bounded reserve, and the aggregate base. Section 5 characterizes the revenue-maximizing rate. Section 6 constructs assessment and collection without filing. Section 7 works through prices, collections, and the ceiling on the rate with sourced numbers. Section 8 compares the design with existing approaches and states its empirical predictions. Section 9 concludes. Appendix A contains the proofs omitted from the text, and Appendix B reports the household accounting exercise. A Supplementary Appendix, available at <https://github.com/sdemyanov/publications/tree/main/taxing-wealth-without-filing>, collects the implementation conventions and the analysis of the claim-by-claim design across legal layers; labels that begin with S refer to it.

# 2. The Tax Object

This section defines the base before the model uses it. Four terms carry the definitions.

- A *register* is a state-recognized registry, bank, custodian, exchange, or other designated intermediary that records, for each claim, the holder's tax-unit identifier and a current value, and that can execute or facilitate collection (Definition S6). A claim is *registered* if its ownership is recorded in one.
- A *fixed nominal* claim is one denominated in a fixed dollar amount, such as a bank deposit or a bond; every other claim is *non-nominal*. The dollar is the only unit the definition recognizes: a claim indexed to prices and a claim fixed in another currency are non-nominal. Fixed nominal claims are excluded from the tax base by statute.
- A claim is *covered* if it is registered, is not fixed nominal, and lies inside the statutory base. Definition S9 extends coverage through chains of holding entities.
- An *attached senior claim* is a covered claim that the same register, or a directly linked one, records as legally senior on another covered claim, together with its current assessed value (Definitions S2 and S3).

The tax is levied on covered claims one by one. It is not a tax on consolidated household net worth.

**Definition 1 (Direct base).** For each covered claim $c$ held by tax unit $u$ (an individual or family unit as defined by statute), let $V_c$ be its assessed value, given by the market price or by the assessment system of Section 6.3, and let $S_c$ be the current assessed value of its attached senior claims. The direct base of claim $c$ is

$$[V_c - S_c]_+ .$$

The direct base of tax unit $u$ is $B(u) \equiv \sum_c [V_c - S_c]_+$, summed over all covered claims held by $u$.

Three features of the definition matter below. Attached senior claims are deducted because they are themselves covered and would otherwise be counted twice. Fixed nominal claims do not enter the direct base as assets and, for non-equity claims, do not reduce it as liabilities; general unsecured liabilities are not deductible either. Corporate equity, listed or unlisted, is taxed at the issuer on its market-assessed value. That value already reflects the entity's liabilities, so the tax administration computes nothing. Throughout, "taxing wealth without filing" means taxing the direct base without taxpayer filing, self-reporting, calculation, or remittance.

*Fixed nominal claims.* Fixed nominal claims are outside the tax base. Two statements concern the combined burden on nominal and other positions: Proposition 5 and the leverage remark in Section 5.3. Both assume that fixed nominal positions lose real value at an annual rate $\pi$ equal to the statutory rate. We call $\pi = \tau$ the *maintained benchmark*, and the loss of real value the *inflation leg* of the combined burden. Inflation is existing policy and needs no new instrument. The Federal Open Market Committee has held a stated goal of 2 percent a year for the price index of personal consumption expenditures since January 2012 and reaffirmed it in January 2026 (Federal Open Market Committee 2026). From January 2012 to October 2026 that index rose by 2.4 percent a year on average: by 1.3 percent a year before 2020 and by 3.6 percent after (Bureau of Economic Analysis 2026). The rate of 2.5 percent used in Section 7 is close to this record. Part of the interest on a nominal claim compensates its holder for expected inflation, in the same way that the lower price of a covered claim compensates its buyer for the tax (Section 7.1); in both cases the levy is taken each year from the value of the claim. The paper takes inflation as given and does not model monetary policy, so results that invoke $\pi = \tau$ hold to the extent that inflation stays near the statutory rate. None of the results on participation, coverage, the revenue-maximizing rate, or collection uses it.

*Claims not fixed in dollars.* A registered claim that is not fixed in dollars is in the base and bears $\tau$. Two kinds matter. The first is a claim indexed to prices, such as a Treasury inflation-protected security; \$2.1 trillion of these were outstanding at the end of fiscal year 2025 (U.S. Department of the Treasury 2026). Left outside the base, it would be the one asset that the tax does not reach, that inflation does not erode, and that carries no default risk. Inside the base, a new issue must offer a yield higher by $\tau$, which the tax returns to the Treasury, and holders of existing issues bear a one-time fall in price, as holders of other covered claims do (Section 7.1). The second is a claim fixed in another currency. The statute recognizes one currency, as the income tax does: the dollar is the taxpayer's functional currency, and a position in another currency is property on which gain or loss is computed (26 U.S.C. §§985 and 988). A bond or deposit in another currency that a U.S. register records is therefore in the base, whatever the inflation of its own currency. Held in a foreign register, it is in non-covered form, like any other claim recorded there (Section 3).

*Example (a mortgaged house).* A house is worth 100 and carries an ordinary fixed-dollar mortgage of 60. The mortgage is a fixed nominal claim, so the direct base is 100 and the tax is collected on 100. Under the maintained benchmark, inflation erodes the debt by $\tau$ times 60 a year. The owner's combined burden is then $\tau$ times 40, the value of the house net of the mortgage, and the lender bears $\tau$ times 60 (Section 5.3). If the loan is instead an indexed claim that the register records as senior, it is an attached senior claim: the owner's direct base is 40, and the lender's claim of 60 is itself in the base.

*Business claims.* Among claims on businesses, the statutory base contains the equity of corporations that are subject to the corporate income tax, listed or unlisted. For them the tax replaces the corporate income tax, so that a business is taxed once at the level of the firm, as it is now (Section 7.3). A business that pays no corporate income tax is outside the statutory base, whether or not it is listed. This covers partnerships, S corporations, and the businesses of sole proprietors, and also listed real estate investment trusts and publicly traded partnerships. Their profit is taxed in the hands of their owners, and that tax stays in place. Real property that such a business holds is in the base as real property.

*Claim by claim.* The design taxes each covered claim separately, following two principles. First, a covered claim bears the same rate $\tau$ whoever holds it: an individual, a corporation, or any other entity. Second, owning and renting are treated alike: for a titled asset with a competitive rental or licensing market, the title is taxed whether the user owns the asset or obtains it from a separately taxed lessor or licensor. It follows that when an entity holds covered claims of its own, such as recorded real property, those claims bear $\tau$ in addition to the tax on the entity's equity. Relative to a tax on consolidated net worth, this is a layered burden. The alternative is worse: if covered claims held by entities were exempt, moving an asset into an entity would shelter it from the tax and erode the base. Two rules that a register can verify limit the duplication. A *pure holding conduit*, an entity whose value comes only from registered claims it holds, has its own equity disregarded (Definition S11). And attached senior claims are netted as in Definition 1. Section 6.6 summarizes this design, and the Supplementary Appendix develops it in full.

*Six properties.* The paper organizes its results around six properties of the design. They are labeled P1–P6, and later sections cite each by name and label.

- **P1, endogenous participation.** Owners choose covered form voluntarily, because registration raises the private value of a claim. The same act makes the claim visible to the tax authority.
- **P2, asymptotic coverage.** Within verification-dominant claim classes (defined in Section 3.2), the registered share of wealth converges to one as claims grow; the reserve kept outside is finite and bounded.
- **P3, automatic assessment.** Liability is computed from registry and intermediary data: the market price for listed equity, and open-refusal assessment (Section 6.3) for other claims.
- **P4, intermediary collection.** Liability is remitted through intermediaries without taxpayer action. Together, P3 and P4 remove the self-reporting margin of Allingham and Sandmo (1972) on the covered base.
- **P5, effective progressivity.** A flat statutory rate yields an effective rate on wealth that rises toward the statutory rate with claim size and does not decline at the top through evasion (Corollary 2).
- **P6, restricted neutrality.** Liability is unchanged by rearrangements of holders and legal containers that leave the vector of covered claim values unchanged (Proposition S4).

The quality of third-party price discovery varies by claim class: it is strongest for listed equity (continuous market pricing), intermediate for real property (active bid and transaction markets), and thinnest for unlisted corporations and other infrequently traded claims.

# 3. The Registration Advantage

This section and Section 4 establish P1 (endogenous participation) and P2 (asymptotic coverage). The registration advantage — the per-dollar return premium from holding a claim in covered rather than non-covered form — is the central object of the paper. This section derives it from primitives; the structure formalizes the verbal arguments of de Soto (2000) and Arruñada (2003, 2012) and adds taxation to the owner's problem.

## 3.1 Claim Characteristics and Returns

Each claim is indexed by:

- $w \ge 0$: allocable wealth,
- $z \in [0,1]$: title dependence (share of per-dollar value that is title-dependent),
- $q \in \mathcal{Q} \subset \mathbb{R}_+$: institutional quality of the registry-legal environment,
- $\tau \in [0, \bar{\tau}]$: the statutory tax rate on covered claims.

Title dependence measures the share of a claim's per-dollar value that depends on legally verifiable ownership in dealings with outsiders: (i) collection of promised cash flows from unrelated counterparties; (ii) sale or transfer to unrelated buyers at market value; (iii) pledge, refinancing, or other collateral use; and (iv) recovery, priority, or claim integrity in insolvency or dispute. For equity claims, title dependence also includes cap-table integrity.[^1] [^2]

Normalize full potential per-dollar value of a claim to one. The share $(1-z)$ is title-independent and is realized regardless of legal form. The share $z$ is title-dependent and is realized only to the extent that ownership is legally verifiable. Let $y > 0$ denote the annualized pre-tax holding return on the underlying claim — the annual return per dollar of assessed value before tax, encompassing cash flows (dividends, rent, interest), expected capital gains, and any other sources of holding-period return. Throughout, $y$ is a real return, measured net of inflation. The annual return on a registered claim is

$$r_R(\tau, z, q) = y\,[(1-z) + z\,\Gamma_R(q)] - \tau,$$

and the annual return on the best non-covered alternative is

$$r_N(z, q) = y\,[(1-z) + z\,\Gamma_N(q)],$$

Here $\Gamma_R(q)$ and $\Gamma_N(q)$ are the expected fractions of the title-dependent share that the owner realizes in covered and in non-covered form. They are expectations over enforcement, transfer, collateral, and recovery states. "Non-covered" means outside the statutory base: not registered at all, held in a non-qualifying registry, deregistered, or held through a legal or contractual position that replicates a covered claim without being one. The term $y[(1-z) + z\Gamma(q)]$ converts the value-realization fraction into an annual return; $\tau$ is then subtracted as an annual rate on assessed value, so both terms have the same units.

The registration advantage is

$$\Delta(\tau, z, q) \equiv r_R(\tau, z, q) - r_N(z, q) = y \cdot z\,[\Gamma_R(q) - \Gamma_N(q)] - \tau.$$

The term $y \cdot z\,(\Gamma_R(q) - \Gamma_N(q))$ is the paper's reduced-form measure of the registration premium in annual return terms. It captures the part of expected annual return that becomes more secure under legally verifiable ownership — both the expected collectable share of promised cash flows and the expected realizable value of transfer, collateral, refinancing, and recovery states.

**Remark (Units and terms).** Throughout Sections 3–5, wealth $w$ and the covered position $f$ are measured as direct base (Definition 1): assessed value net of attached senior claims. Every claim in the model is non-nominal and, once registered, lies inside the statutory base. "Registered" and "covered" therefore describe the same state in these sections; formal statements use "covered."

## 3.2 Verification-Dominant Region

**Assumption M1 (Registry premium).** For all $q \in \mathcal{Q}$:

(i) $1 \ge \Gamma_R(q) > \Gamma_N(q) \ge 0$;

(ii) $\Gamma_R'(q) - \Gamma_N'(q) \ge 0$.

*Interpretation.* Covered registration improves the realized value of title-dependent claims. Better institutions widen this advantage.

**Proposition 1 (Verification-dominant region).** Under Assumption M1,

$$\frac{\partial \Delta(\tau, z, q)}{\partial z} = y\,[\Gamma_R(q) - \Gamma_N(q)] > 0,$$

$$\frac{\partial \Delta(\tau, z, q)}{\partial q} = y \cdot z\,[\Gamma_R'(q) - \Gamma_N'(q)] \ge 0,$$

$$\frac{\partial \Delta(\tau, z, q)}{\partial \tau} = -1 < 0.$$

Hence, for each tax rate $\tau$, there exists a verification-dominant region

$$\mathcal{V}(\tau) \equiv \{(z, q) \in [0,1] \times \mathcal{Q} : \Delta(\tau, z, q) > 0\}$$

in which registered claims have the higher net annual return. $\square$

**Corollary 1 (Title-dependence threshold).** For any fixed $(\tau, q)$ with $\Gamma_R(q) > \Gamma_N(q)$, there exists a title-dependence threshold

$$\tilde{z}(\tau, q) \equiv \frac{\tau}{y\,[\Gamma_R(q) - \Gamma_N(q)]}$$

such that $(z, q) \in \mathcal{V}(\tau) \iff z > \tilde{z}(\tau, q)$. The threshold is increasing in $\tau$, decreasing in $q$, and decreasing in $y$. The verification-dominant region is nonempty if and only if $\tilde{z}(\tau, q) < 1$, i.e., $\tau < y\,[\Gamma_R(q) - \Gamma_N(q)]$. $\square$

*Interpretation.* Claims differ in how much of their per-dollar value depends on enforceable title. Claims below the threshold — physical commodities, precious metals, purely relational arrangements — rationally remain outside the covered base. Claims above it — in many important cases including equity, real property, financial contracts, and intellectual property — lie in the verification-dominant region.

*Reading the participation margin.* Because registration takes place in state-recognized registries that identify the claimant and support third-party valuation, a registered claim is visible to the tax authority mechanically. Visibility is a consequence of the registration decision, not an additional requirement. The binary registration decision is a reduced-form representation of entry margins that differ by claim class: for listed equity the margin concerns holding structure and jurisdiction, for real property the claim form and use of titled structure, and for private business formal incorporation and a formal cap table. The model is agnostic about the source of the gap $\Gamma_R(q) - \Gamma_N(q)$. Non-state verification technologies, such as distributed ledgers, may raise $\Gamma_N(q)$; to the extent they do so without comparably raising $\Gamma_R(q)$, the verification-dominant region shrinks and the covered base contracts. Section S3 of the Supplementary Appendix discusses these points.

# 4. The Registration Decision and the Endogenous Base

This section takes the returns of Section 3 and derives the owner's registration decision: a unique wealth threshold, a finite reserve kept outside the registry, comparative statics, and effective progressivity. Proofs of Theorems 1 and 2 and of Propositions 2 and 3 are in Appendix A.

## 4.1 Private Problem

Fix $(\tau, z, q)$. An owner with wealth $w$ chooses non-covered wealth $n \in [0, w]$ and covered wealth $f = w - n$ to solve

$$V(w; \tau, z, q) = \max_{0 \le n \le w} \left\{ R_\tau(w - n; z, q) + N(n; z, q) - K(z, q) \cdot \mathbf{1}\{n < w\} \right\},$$

where $R_\tau(f; z, q)$ is the value of holding $f$ in registered form net of tax, $N(n; z, q)$ is the value of holding $n$ in the best non-covered form, and $K(z, q) > 0$ is the fixed cost of entering registration. Let $n^*(w; \tau, z, q)$ denote an optimal choice, and define $f^*(w; \tau, z, q) = w - n^*(w; \tau, z, q)$.

**Assumption A1 (Regularity).** For each $(\tau, z, q)$, the functions $R_\tau(\cdot; z, q)$ and $N(\cdot; z, q) : [0, \infty) \to \mathbb{R}$ are continuous, weakly increasing, and satisfy $R_\tau(0; z, q) = N(0; z, q) = 0$.

**Assumption A2 (Asymptotic linearity).** For each $(\tau, z, q)$,

$$\lim_{f \to \infty} \frac{R_\tau(f; z, q)}{f} = r_R(\tau, z, q), \qquad \lim_{n \to \infty} \frac{N(n; z, q)}{n} = r_N(z, q).$$

**Assumption A3 (Positive entry cost).** For each $(z, q)$, $K(z, q) > 0$.

## 4.2 Registration Above a Threshold

**Theorem 1 (Threshold registration and asymptotic registered share).** *This theorem establishes asymptotic coverage (P2).* Fix $(\tau, z, q)$ with $(z, q) \in \mathcal{V}(\tau)$. Under Assumptions A1–A3, there exists $w_0(\tau, z, q) < \infty$ such that for all $w \ge w_0(\tau, z, q)$,

$$f^*(w; \tau, z, q) > 0.$$

Moreover,

$$\lim_{w \to \infty} \frac{n^*(w; \tau, z, q)}{w} = 0, \qquad \lim_{w \to \infty} \frac{f^*(w; \tau, z, q)}{w} = 1.$$

*Interpretation.* In verification-dominant environments, sufficiently large claims use registration, and the registered share of wealth converges to one. Non-covered assets persist, if at all, as a lower-scale reserve.

## 4.3 Sharper Reserve-and-Threshold Characterization

To obtain a sharper policy rule, impose the following stronger structure.

**Assumption B1 (Linear registered value).** For each $(\tau, z, q)$, $R_\tau(f; z, q) = r_R(\tau, z, q) \cdot f$.

**Assumption B2 (Non-covered value decomposition).** For each $(z, q)$, $N(n; z, q) = r_N(z, q) \cdot n + \omega(n)$, where $\omega : [0, \infty) \to \mathbb{R}$ is independent of $(\tau, z, q)$.

**Assumption B3 (Reserve-opacity term).** The function $\omega$ is continuously differentiable, increasing, strictly concave, and satisfies $\omega(0) = 0$, $\lim_{n \to \infty} \omega'(n) = 0$.

*Interpretation.* $\omega$ captures lower-order reserve motives for remaining outside the covered base — privacy, autonomy, convenience, direct control — while all per-dollar value-realization effects remain in $r_R$ and $r_N$.

Define $\Delta \equiv \Delta(\tau, z, q) = r_R(\tau, z, q) - r_N(z, q) > 0$.

**Proposition 2 (Finite non-covered reserve).** *This proposition gives the quantitative content of asymptotic coverage (P2).* Under Assumptions B1–B3, define

$$\bar{n}(\Delta) \equiv \arg \max_{n \ge 0} \left\{ \omega(n) - \Delta \cdot n \right\}.$$

Then $\bar{n}(\Delta)$ exists, is finite, and is unique. If $\omega'(0) \le \Delta$, then $\bar{n}(\Delta) = 0$. If $\omega'(0) > \Delta$, then $\bar{n}(\Delta)$ is interior and satisfies $\omega'(\bar{n}(\Delta)) = \Delta$.

Define also the net reserve value: $\psi(\Delta) \equiv \omega(\bar{n}(\Delta)) - \Delta \cdot \bar{n}(\Delta)$.

**Theorem 2 (Unique registration threshold and post-threshold policy).** *This theorem establishes endogenous participation (P1).* Under Assumptions A3 and B1–B3, for each $(\tau, z, q)$ with $(z, q) \in \mathcal{V}(\tau)$, there exists a unique threshold $w^*(\tau, z, q) > \bar{n}(\Delta(\tau, z, q))$ satisfying

$$\Delta(\tau, z, q) \cdot w^*(\tau, z, q) + \psi(\Delta(\tau, z, q)) - K(z, q) = \omega(w^*(\tau, z, q)).$$

The optimal policy is:

- If $w < w^*(\tau, z, q)$: $n^*(w) = w$, $f^*(w) = 0$ (remain outside the covered base).
- If $w > w^*(\tau, z, q)$: $n^*(w) = \bar{n}(\Delta)$, $f^*(w) = w - \bar{n}(\Delta)$ (enter covered form, keep bounded reserve).
- If $w = w^*(\tau, z, q)$: the owner is indifferent.

*Interpretation.* The threshold is non-trivial for any $K > 0$: owners with wealth at or below $w^*$ cannot profitably register because their constrained registration payoff falls short of non-coverage by the fixed cost. Above the threshold, the owner registers and keeps only a bounded reserve outside the registry.

## 4.4 Comparative Statics

**Proposition 3 (Comparative statics).** Under Assumptions A3 and B1–B3:

(i) The optimal reserve $\bar{n}(\Delta)$ is weakly decreasing in $\Delta$, and strictly decreasing whenever $\bar{n}(\Delta) > 0$.

(ii) The threshold $w^*$ satisfies

$$\frac{\partial w^*}{\partial K} > 0, \qquad \frac{\partial w^*}{\partial \Delta} < 0.$$

(iii) Since $K$ does not depend on $\tau$ and $\partial \Delta / \partial \tau = -1$:

$$\frac{\partial w^*}{\partial \tau} > 0.$$

(iv) If $K$ is independent of $(z, q)$, or more generally if $K_z$ and $K_q$ are sufficiently small relative to the $\Delta$ channel, then using Proposition 1:

$$\frac{\partial w^*}{\partial z} < 0, \qquad \frac{\partial w^*}{\partial q} \le 0.$$

In general, the full derivatives are

$$\frac{\partial w^*}{\partial z} = \frac{K_z - (w^* - \bar{n})\Delta_z}{\Delta - \omega'(w^*)}, \qquad \frac{\partial w^*}{\partial q} = \frac{K_q - (w^* - \bar{n})\Delta_q}{\Delta - \omega'(w^*)},$$

so the stated signs hold if and only if the registration-benefit channel through $\Delta$ dominates the fixed-cost channel through $K$.

*Interpretation.* Higher taxes raise the registration threshold — more wealth remains outside the covered base. The effects of title dependence and institutional quality are ambiguous in general because they may affect both the registration advantage and the fixed cost of entering registration. When the fixed cost does not depend on $(z, q)$ — or when it does but the effect is small — greater title dependence and better institutions lower the threshold, increasing the covered base.

## 4.5 Effective Progressivity

**Corollary 2 (Effective upper-tail progressivity).** *This establishes the arithmetic part of effective progressivity (P5).* Under Theorem 2, for each fixed $(\tau, z, q)$ and all $w > w^*(\tau, z, q)$, tax liability is

$$T(w; \tau, z, q) = \tau \, f^*(w; \tau, z, q) = \tau \big(w - \bar{n}(\Delta(\tau, z, q))\big).$$

Hence the effective average direct tax rate on allocable wealth is

$$\bar{t}(w; \tau, z, q) \equiv \frac{T(w; \tau, z, q)}{w} = \tau \left(1 - \frac{\bar{n}(\Delta(\tau, z, q))}{w}\right).$$

This effective average rate is weakly increasing in $w$, strictly increasing whenever $\bar{n}(\Delta) > 0$, and $\lim_{w \to \infty} \bar{t}(w; \tau, z, q) = \tau$. $\square$

*Interpretation.* A flat statutory rate on registered claims produces an increasing effective average rate on allocable wealth within the covered claim base because a bounded non-covered reserve becomes a decreasing fraction of total allocable wealth. The more consequential progressivity channel is compliance-driven: the compliance gradient documented by Alstadsæter, Johannesen, and Zucman (2019) — effective tax rates declining at the very top because evasion is concentrated where third-party reporting is absent — does not operate on the covered margin because every covered claim is third-party-verified by construction. The effective rate shift is from declining at the top (current system, due to evasion) to at minimum proportional (this design, due to third-party verification), without graduated statutory rates.

## 4.6 Aggregate Base

Let $\mu$ be a probability distribution over $(w, z, q)$.

**Assumption G1 (Finite first moment).** $\int w \, \mu(dw, dz, dq) < \infty$.

**Assumption G2 (No atoms at threshold surfaces).** For each $\tau \in [0, \bar{\tau}]$, the distribution $\mu$ assigns zero mass to the set $\{(w, z, q) : w = w^*(\tau, z, q)\}$.

Define the aggregate registered base: $B(\tau) \equiv \int f^*(w; \tau, z, q) \, \mu(dw, dz, dq)$.

**Proposition 4 (Monotone aggregate base).** Under Assumptions G1–G2 and Theorem 2, $B(\tau)$ is well-defined, continuous, and weakly decreasing on $[0, \bar{\tau}]$. It is strictly decreasing if $\mu$ assigns positive mass to claims whose registration decision changes with $\tau$.

*Proof.* By Theorem 2, $f^*(w; \tau, z, q)$ is weakly decreasing in $\tau$ for each $(w, z, q)$. Assumption G2 ensures continuity of the integral. $\square$

## 4.7 Upper-Tail Wealth Equivalence of the Combined Burden

This subsection is the first of the two places where the maintained benchmark $\pi = \tau$ of Section 2 is used.

**Definition 2 (Wealth discrepancy).** Let $W(u)$ denote total economic net wealth of tax unit $u$. Let $B(u)$ denote the direct base from Definition 1, and let $M(u)$ denote the net fixed nominal position of $u$. Define $E(u) \equiv W(u) - B(u) - M(u)$. The term $E(u)$ absorbs unregistered wealth, non-qualifying positions, and any remaining discrepancy. After conduit disregard, pure conduit duplication is removed.

**Proposition 5 (Upper-tail wealth equivalence of the combined burden).** Suppose that along any sequence of tax units $u_n$ with $W(u_n) \to \infty$, $E(u_n)/W(u_n) \to 0$. Let $T^{\mathrm{eff}}(u) \equiv \tau B(u) + \pi M(u)$. Then under the maintained benchmark $\pi = \tau$, $T^{\mathrm{eff}}(u_n)/W(u_n) \to \tau$.

*Proof.* Since $W(u) = B(u) + M(u) + E(u)$, dividing by $W(u)$ gives $T^{\mathrm{eff}}(u)/W(u) = \tau\,(1 - E(u)/W(u))$. $\square$

*Interpretation.* Proposition 5 is conditional, not a universal identity. Theorem 1 supports it: within verification-dominant claim classes, large claims are held overwhelmingly in covered form, so reserves outside the base become negligible at scale. But the proposition also needs a condition on households in the upper tail, $E(u)/W(u) \to 0$, which the claim-level model does not imply. Wealth held in excluded positions, and any gap between the claim-by-claim base and consolidated wealth that organizational choices create, must be negligible relative to total wealth there. The result holds under the maintained benchmark $\pi = \tau$ and does not extend to arbitrary levered portfolios. For households with substantial margin borrowing against covered equity, the direct base can exceed net wealth, because borrowing by shareholders is not deducted under issuer-level collection (Section 6.2).

# 5. The Covered Base and the Government's Problem

This section takes the endogenous base $B(\tau)$ from Section 4 and characterizes the government's revenue-maximizing tax rate.

## 5.1 Government Problem

The government chooses an annual tax rate on the covered base to maximize annual revenue $\mathcal{R}(\tau) \equiv \tau\,B(\tau)$. This is annual cash revenue under timely settlement and, more generally, annual assessed liability. It excludes any monetary or seigniorage revenue associated with fixed nominal claims.

The government solves $\tau^{rev} \in \arg \max_{\tau \in [0, \bar{\tau}]} \mathcal{R}(\tau)$. We call $\tau^{rev}$ the *revenue-maximizing tax rate*; it is not the welfare-optimal rate.

## 5.2 Revenue-Maximizing Tax Rate

**Assumption G3 (Base exhaustion at high tax rates).** There exists $\bar{\tau} > 0$ such that $B(\bar{\tau}) = 0$ and $B(0) > 0$.

**Theorem 3 (Existence of a revenue-maximizing tax rate).** Under Assumptions G1–G3, there exists an interior tax rate $\tau^{rev} \in (0, \bar{\tau})$ such that $\mathcal{R}(\tau^{rev}) = \max_{\tau \in [0, \bar{\tau}]} \mathcal{R}(\tau)$.

*Proof.* $\mathcal{R}(0) = 0 \cdot B(0) = 0$ and $\mathcal{R}(\bar{\tau}) = \bar{\tau} \cdot 0 = 0$. Since $\mathcal{R}$ is continuous and non-negative on $[0, \bar{\tau}]$, it attains a maximum. The boundary values are zero, so the maximum is interior. $\square$

*Interpretation.* The planner faces a rate-versus-coverage trade-off: raising $\tau$ increases revenue per registered dollar but shrinks the registered base. This is a Laffer curve with a structural microfoundation: the covered base is not exogenous, but created and maintained by private demand for registered claims. The same registration premium that makes registration privately valuable at low $\tau$ also limits how far $\tau$ can be raised before coverage contracts.

**Proposition 6 (First-order condition).** If $B$ is differentiable and $\tau^{rev}$ is an interior maximizer, then $B(\tau^{rev}) + \tau^{rev} B'(\tau^{rev}) = 0$, or equivalently,

$$-\frac{\tau^{rev} \, B'(\tau^{rev})}{B(\tau^{rev})} = 1.$$

*Interpretation.* At the revenue-maximizing tax rate, the elasticity of the registered base with respect to the tax rate is one in absolute value. The condition is the standard one for a revenue maximum. What is specific to this setting is what the elasticity is made of: by Theorem 2 and Proposition 3 it is determined by the registration premium $y \cdot z\,(\Gamma_R - \Gamma_N)$, the entry cost $K$, and the reserve motive $\omega$, each of which depends on how registries and courts are built. In the sense of Slemrod and Kopczuk (2002), the elasticity of this base is an object of policy, not a fixed parameter of preferences.

**Proposition 7 (Capitalization for fully priced claims).** Consider a class of covered claims whose assessed values continuously and fully capitalize the tax. A claim yielding constant real cash flow $c > 0$ at annualized pre-tax holding return $y > 0$ under statutory value tax $\tau$ has assessed value $V(\tau) = c/(y + \tau)$. Relative to the no-tax value $V(0) = c/y$, the effective burden is

$$\tau_{\mathrm{eff}}(\tau) \equiv \tau \frac{V(\tau)}{V(0)} = \frac{\tau y}{y + \tau}.$$

The map $\tau \mapsto \tau_{\mathrm{eff}}(\tau)$ is strictly increasing, strictly concave, and satisfies $\lim_{\tau \to \infty} \tau_{\mathrm{eff}}(\tau) = y$. $\square$

**Corollary 3 (Statutory-rate remapping for fully priced claims).** If $\tau^{rev}_{\mathrm{eff}} < y$ maximizes revenue as a function of the effective rate for a fully priced claim class, then the corresponding statutory rate is $\tau^{rev}_{\mathrm{stat}} = y\,\tau^{rev}_{\mathrm{eff}} / (y - \tau^{rev}_{\mathrm{eff}})$, which exceeds $\tau^{rev}_{\mathrm{eff}}$.

**Proposition 8 (Institutional quality and the revenue-maximizing rate).** Let $\eta$ index an improvement in registry-legal quality. Suppose (i) $B(\tau; \eta)$ is weakly increasing in $\eta$ for every $\tau$; (ii) $\mathcal{R}(\tau; \eta)$ has increasing differences in $(\tau, \eta)$. Then maximal selections of $\tau^{rev}(\eta) \in \arg \max_{\tau \in [0, \bar{\tau}]} \mathcal{R}(\tau; \eta)$ are weakly increasing in $\eta$.

*Proof.* Direct application of Topkis's theorem. $\square$

*Interpretation.* Better institutions raise tax capacity not only by enlarging the registered base but also by supporting a higher revenue-maximizing tax rate.

## 5.3 Efficiency Implications on the Covered Margin

Section 6.6 and the Supplementary Appendix state when the claim-by-claim design is neutral across legal forms (restricted neutrality, P6; Proposition S4). Here we note further implications of a uniform rate and continuous assessment.

*Within-covered-base differential-rate arbitrage.* Gordon and Slemrod (1988) showed that cross-asset arbitrage under differentiated US capital-tax rates erased approximately all net revenue from capital income taxation, and Mas-Montserrat, Durán-Cabré, and Esteller-Moré (2025) confirm the mechanism for wealth taxation. A uniform $\tau$ across covered claim classes removes this channel within the covered base. Extension to nominal/non-nominal parity requires the maintained benchmark $\pi = \tau$.

*Leverage invariance for fixed nominal financing under $\pi = \tau$.* This is the second place where the maintained benchmark of Section 2 is used. Under it, fixed nominal leverage does not change the combined burden on covered claims. For equity collected at the issuer level, the assessed equity value already reflects entity-level debt through market pricing, and shareholder-level borrowing does not reduce issuer-level $\tau$-liability. For non-equity claims, attached fixed nominal debt does not reduce the direct base; it bears real-value erosion at rate $\pi$. When $\pi = \tau$, the combined burden on the levered shareholder equals $\tau$ times net equity — the same effective rate as the unlevered shareholder.

*Realization and basis.* For continuously priced covered claims, liability depends on current assessed value rather than realization, so the classic realization-lock-in channel is absent on that margin; and because liability is independent of historical basis and continues through inheritance, stepped-up basis at death is absent by construction.

The revenue-maximizing rate $\tau^{rev}$ need not coincide with expected inflation. When $\tau^{rev} \ne \pi$, the government faces a trade-off between revenue maximization (Theorem 3) and cross-asset neutrality.

# 6. Collection Without Filing

This section establishes P3 (automatic assessment) and P4 (intermediary collection), and summarizes P6 (restricted neutrality), which the Supplementary Appendix develops.

## 6.1 The Design Problem

Sections 3–4 show how the base forms. The task now is to construct assessment and collection rules under which the taxpayer takes no action once a claim is inside the covered base: the taxpayer no longer chooses a reported base or a remittance amount. The binding constraint is verifiability. If no action by the taxpayer enters the computation or remittance of the tax, liability must be a function of variables that the collecting party can observe without taxpayer input. Absent either third-party-verifiable registration or a forced-sale or self-assessment mechanism, opaque wealth cannot be taxed through intermediary collection.

This is the wealth-tax analogue of the property identified by Kleven, Kreiner, and Saez (2016): firms' operational record-keeping endogenously creates income visibility, and the tax system piggybacks on it. Here, owners' registration decisions and intermediaries' custodial operations endogenously create wealth visibility, and the tax system piggybacks on those. In the terms of Saez and Seim (2025), the design corresponds to a return that the administration fills in completely from third-party records, not to one whose filing has been made optional.

## 6.2 Equity: Issuer-Level Collection

The equity in the base is that of corporations subject to the corporate income tax, listed and unlisted (Section 2). For both, the tax is collected at the issuer level on the assessed value of the equity claim. The design does not compute residual value by netting entity assets against entity liabilities. For listed equity, the market price already reflects entity-level netting — assets, liabilities, operations, and prospects are capitalized into a single number. For an unlisted corporation, a bid for equity under open-refusal assessment (Section 6.3) is inherently a bid for the residual after all entity liabilities; the counterparty performs the netting through their own valuation. The tax system observes only the resulting assessed equity value.

*Listed equity.* The issuer transfers value equal to $\tau$ times the pre-dilution equity value to the government through share issuance, and the government sells the received shares on the open market. No cash payment from the company; no valuation dispute; no compliance decision by the firm. The assessment is the market price. Saez and Zucman (2019, 2022) proposed this mechanism for listed stock; the present paper embeds it in a framework in which the listed-equity base is itself endogenous. A listed real estate investment trust or publicly traded partnership pays no corporate income tax and is not in the base, and nothing is collected on its shares (Section 7.3).

*Unlisted corporations.* The company pays $\tau$ on its assessed equity value in cash from its own accounts. Where the entity lacks sufficient cash, liability is recorded as a cap-table-attached charge; persistent delinquency triggers dilution or registry-supervised sale. Partnerships, S corporations, and sole proprietorships are not in the base, and nothing is collected from them.

Because netting is performed by market pricing rather than by the tax administration, no entity-level inspection, balance-sheet computation, or deduction schedule is required, and no shareholder files anything.

Collection at the issuer also settles the treatment of derivatives. A derivative written on a share is in zero net supply. It moves exposure to the share from one party to another and leaves the share on the issuer's register, where it is diluted like every other share. Derivatives therefore change who bears the tax, not how much is collected.

## 6.3 Valuation: Open-Refusal Assessment

The results of Sections 3–5 require only that registered claims admit an assessed value that a third party can verify without a report from the owner. They do not depend on the system that supplies it. Collection needs three things from that system: a current value on the register for every covered claim; a value that the owner's word cannot lower and that no official sets; and no obligation to sell. The paper takes these from the open-refusal assessment system developed in two companion papers. Demyanov (2026a) gives the theory and Demyanov (2026b) the implementation. This subsection describes the system only as far as collection uses it.

In that system the assessed value of a claim is kept on its register and moves only on recorded evidence, and each kind of evidence is weighted by what it can prove. The owner's declaration can raise the value and never lower it. A private sale moves the value in proportion to the share sold, and only upward. An issuance of new shares for cash to outside investors raises it fully. An offer open to all that the market refuses moves it fully in either direction, and is the only way a value falls. A claim with no recorded evidence has an assessed value of zero and bears no tax until the first event: a declaration by the owner, a sale, an issuance, or a refused bid. For listed securities the exchange price is the assessed value.

*Example.* Take a family company on the register at \$100 million. If the company has grown, the family raises the value by saying so and pays the tax on it. If the family thinks the company is worth less, it offers 5 percent of it, irrevocably and to anyone, at an \$80 million valuation; if nobody buys within the window, the register falls to \$80 million. If an outside investor thinks the company is worth more, she bids for 5 percent at a \$120 million valuation with the money in escrow; if the family refuses, the register rises to \$120 million and the family pays her the finder's charge on the extra \$20 million. At no point is anyone forced to sell.

The asymmetry between the two directions is what replaces the taxpayer's report. An owner's word is enough to raise a value, because it costs the owner tax. It is never enough to lower one: to lower it the owner must expose the asset to sale at the lower price and let the market refuse it.

Open-refusal assessment is a system with several parts, not a single rule. Table 1 lists the parts and where each is developed.

Table: Table 1. Open-refusal assessment: components and where they are developed

| Component | Role | Developed in |
|:-----------------|:----------------------------------------|:------------------------------------|
| Evidence and weights | Which recorded events move the register, and by how much | Demyanov (2026b), "The open-refusal mechanism"; why no other weights survive collusion: Demyanov (2026a), "The impossibility theorem and the unique evidence" |
| Finder's charge | Payment from the owner to a bidder whose refused bid raised the value, for as long as the higher value stands; it gives outsiders a reason to look for undervalued claims | Demyanov (2026b), "The open-refusal mechanism"; Demyanov (2026a), "The participation constraint and the finder's charge" |
| Disclosure floor | A short certified abstract of accounts for private companies above a size threshold, so that outsiders can form bids | Demyanov (2026b), "The open-refusal mechanism" |
| Several share classes | Conversion into a benchmark common-equity class; the conversion model is left open | Demyanov (2026b), "The open-refusal mechanism" |
| Settlement | Payment in cash, or in shares for listed issuers; an unpaid charge stays attached to the claim | Section 6.4 of this paper. The deferral facility of Demyanov (2026b) is not used |
| Accuracy | A bound on the understatement that survives an open offer; the assessment error in equilibrium | Demyanov (2026a), "Frictional analysis"; Demyanov (2026b), "Equilibrium analysis" |
| Open questions | The equilibrium of bidder entry; the conversion model | Demyanov (2026a, 2026b) |

*Application in this paper.* The taxable value of a covered claim is the positive part of its assessed value minus the assessed values of attached senior claims (Definition 1). The equity of an unlisted corporation is assessed at the issuer. Transactions between related parties — entities under common control, and an entity and the members of the group that controls it — do not count as evidence. For real property, the system can be applied to the improved parcel as recorded (the integrated-parcel convention) or to the site alone (the site-right convention), with owner-installed improvements excluded unless separately covered. The site-right convention is specific to this paper; Section S3 of the Supplementary Appendix states it.

**Proposition 9 (What collection takes from open-refusal assessment).** Under open-refusal assessment:

(i) *No taxpayer report that lowers the tax.* The owner's declaration can raise the assessed value and never lower it. Every other movement is a market event recorded by third-party intermediaries (exchanges, registries, escrow agents): a refused qualified bid, an open offer with or without a taker, or a counted sale or issuance.

(ii) *No government discretion.* The assessed value is a deterministic function of recorded events. No government appraiser exercises judgment.

(iii) *No standing obligation to sell.* Unlike Harberger (1965) and COST (Posner and Weyl 2018), in which a declared value carries a standing obligation to sell and creates complementarity problems (Fennell 2016), open-refusal assessment requires a sale commitment only when the owner voluntarily seeks a lower value through an open offer.

Hence the assessed value is a third-party-verifiable state variable, and it yields a register-verifiable base for the direct-base assessment of Definition 1.

*Proof.* (i) and (ii) follow from the event rules of the system (Demyanov 2026b): a declaration moves the value only upward, every other movement is an event recorded by a third party, and no step involves discretion. (iii) holds because only an open offer commits the owner to sell, and offers are elective. The last statement follows from (i) and (ii). $\square$

**Remark (Accuracy and limits).** Open-refusal assessment yields a mechanically verifiable value; it is not a dominant-strategy truthful mechanism. The companion papers bound the understatement that survives an open offer and show that, for given beliefs about entry, the finder's charge brings a bid once an understatement exceeds a band that narrows relative to asset value as assets grow. The equilibrium of bidder entry is open. Third-party price discovery is thickest for listed equity, well-developed for real property, and thinnest for unlisted corporations and other infrequently traded claims. Practical performance depends on admissibility conditions, market structure, and the quality of recorded bid and settlement channels.

## 6.4 Intermediary Assessment and Collection

**Proposition 10 (Intermediary assessment and collection conditional on endogenous participation).** *This establishes intermediary collection (P4).* Conditional on registration and the existence of an assessed value, annual liability on a covered claim is assessed automatically from registry or intermediary data. For listed equity, remittance is executed by automatic dilution; for unlisted corporations, by issuer-level cash remittance. For other covered claims, remittance is executed through linked payment rails where such rails exist. Where no immediate payment rail exists, liability is recorded automatically as a claim-attached charge, and the recorded holder or designated intermediary is given a statutory settlement window. During that window, the claim remains covered but cannot be transferred, refinanced, recapitalized, or deregistered free of the recorded charge. If liability remains unpaid beyond the statutory window, enforcement proceeds through claim-level registry mechanisms without taxpayer filing, self-reporting, calculation, or remittance. $\square$

In delinquency enforcement, the registry-supervised sale is an open offer with a reserve price of zero. Table S1 in the Supplementary Appendix maps each claim class to its collection method.

## 6.5 Recorded-Holder Sufficiency

**Corollary 4 (Recorded-tax-unit sufficiency).** Suppose the tax rate is uniform across covered claims, and each qualifying register records for each covered claim (i) the tax-unit identifier and (ii) any attached senior claims and their current assessed values. Then local assessment and collection require no taxpayer filing, self-reporting, or use-of-proceeds tracing, and no broader beneficial-ownership reconstruction is needed at assessment time beyond the recorded tax-unit identifier.

*Proof.* Liability is computed register by register from the assessed value and any visible attached senior claims. Because fixed nominal liabilities and general unsecured liabilities are not deductible, the system does not need to determine how borrowed funds were used. $\square$

The design thus distinguishes two parties. The liable record holder is the person or entity recorded in the register as the holder of a covered claim, or the issuer or intermediary responsible for remittance. The ultimate tax unit is the individual or family to whom the claim is attributed for person-level purposes. Routine no-filing assessment and collection require only the first. Beneficial ownership becomes necessary once the system seeks household aggregation, progressive person-level schedules, exemptions tied to persons, anti-fragmentation rules, or neutrality across layered entities; each of these would move beyond the flat, claim-based system.

**Remark (Beneficial-ownership reporting).** Corollary 4 bears on a current question in U.S. administration. The Corporate Transparency Act sought to make the ownership of legal entities observable by requiring companies to report their beneficial owners to the Financial Crimes Enforcement Network (FinCEN). An interim final rule of March 2025, made final in August 2026, removed that requirement for domestic companies and U.S. persons. The tax studied here does not need such reports: liability is assessed and collected from the registry entry of the recorded holder, without reconstructing who stands behind it. Interposing entities is not costless either, since each independently covered layer bears $\tau$ (Proposition S1). Ownership information keeps one narrow role, in valuation: related-party transactions do not count as valuation evidence (Section 6.3), and that exclusion uses a registry-based common-control test (Definition S5), not a separate reporting regime.

**Corollary 5 (No-filing implementation).** On verification-dominant claim classes (Proposition 1) above the registration threshold (Theorem 2), where a third-party-verifiable assessment rule exists (Proposition 9) and intermediary or source-level collection is feasible (Proposition 10), tax liability on the covered direct base can be assessed and collected without taxpayer filing, self-reporting, calculation, or remittance. $\square$

## 6.6 Non-Consolidation in Brief

The design taxes each covered claim at $\tau$, whoever holds it. Equity in an entity is a claim on the entity's residual value. A separately titled asset inside the entity is a distinct covered claim: it carries its own registered right to sell, pledge, or enforce priority over that asset. When both exist, both bear $\tau$, because the tax falls on covered claims one by one and not on consolidated net worth (Proposition S1). Two results limit the cost of this choice. For titled assets with competitive rental or licensing markets, owning and renting are taxed alike: the tax on the title is borne in equilibrium whether the user owns the asset or rents it (Proposition S3). For passive financial holdings, pure holding conduits are disregarded, which removes duplicate layers. Liability is unchanged by any rearrangement that leaves the vector of covered claim values unchanged; this is restricted neutrality, P6 (Proposition S4). The layered burden is one reason the business claims in the base stop at firms that pay the corporate income tax. Nearly all the value of a real estate investment trust is real property that already bears $\tau$, so a tax on its shares would be almost wholly a second layer (Section 7.3). Section S2 of the Supplementary Appendix states these results, their proofs, and the cases in which a layered burden remains.

# 7. Prices, Collections, and the Ceiling on the Rate

This section works through what a given rate collects and where collections stop rising. The numbers are not estimates of the model; the source of each is stated as it enters.

## 7.1 Prices and Collections at Different Rates

For listed stock, which is taxed at the issuer, and for recorded U.S. real property, the owner has no non-covered form of the same asset. A share exists only in the issuer's register, and an unrecorded deed loses to any later purchaser or creditor. An owner can leave such an asset only by selling it, and the buyer then holds a claim that carries the tax. What adjusts is the price. By Proposition 7, a claim with constant real cash flow is worth $V(\tau) = V(0)\,y/(y+\tau)$, and the tax collects $\tau V(\tau) = V(0)\,\tau y/(y+\tau)$ a year.

Three numbers enter Table 2. The real return is $y = 0.07$: across 16 advanced economies from 1870 to 2015, real total returns on equity and on housing both averaged about 7 percent a year (Jordà et al. 2019). The base is the baseline covered base of Appendix B, \$54.44 trillion in the 2022 Survey of Consumer Finances. Gross domestic product in 2022 was \$25.74 trillion (Bureau of Economic Analysis 2023).

That a tax on asset value is capitalized into the price is documented for the property tax. Oates (1969) estimated capitalization of about two-thirds; Palmon and Smith (1998), using differences in tax rates among districts with the same public services, cannot reject full capitalization. For listed equity the formula applies the same present-value arithmetic and is not an estimate.

Table: Table 2. Prices and collections at different statutory rates

| Rate $\tau$ (%) | Price change (%) | Collection (% of pre-tax value) | Collection (\$ trillion per year) | Collection (% of GDP) |
|:------|:------|:------|:------|:------|
| 0.5 | −6.7 | 0.47 | 0.25 | 1.0 |
| 1.0 | −12.5 | 0.88 | 0.48 | 1.9 |
| 1.5 | −17.6 | 1.24 | 0.67 | 2.6 |
| 2.0 | −22.2 | 1.56 | 0.85 | 3.3 |
| 2.5 | −26.3 | 1.84 | 1.00 | 3.9 |
| 3.0 | −30.0 | 2.10 | 1.14 | 4.4 |

*Note:* Price change is $-\tau/(y+\tau)$ and collection is $\tau y/(y+\tau)$, with $y = 0.07$. Dollar amounts apply the collection rate to \$54.44 trillion and treat the tax as added to existing taxes. Table 3 adjusts the corporate rows for the corporate income tax that the tax replaces.

The row at 2.5 percent corresponds to the maintained benchmark of Section 2 with inflation at 2.5 percent. At that rate the price of a claim on which the tax is added falls by 26 percent, and the tax collects 1.84 percent of its pre-tax value. Collections rise with the rate throughout, more slowly as the rate rises, and are bounded by the return itself. Capitalization alone produces no interior revenue peak. The price change is a one-time loss to those who own the assets when the tax is introduced; later buyers earn the same after-tax return as before.

The tax is added in this way for real property. For corporations it replaces the corporate income tax, so the price of their stock falls less, by 7 to 15 percent, and the tax collects more per dollar of pre-tax value (Section 7.3). Table 3 applies both cases to the claim classes of Appendix B at a rate of 2.5 percent.

Table: Table 3. Base, prices, and collections at a 2.5 percent rate, by claim class

| Claim class | Pre-tax value (\$ trillion) | Price change (%) | Collection, household holdings (\$ trillion per year) | Collection, all holders (\$ trillion per year) |
|:----------------------------|:----------|:----------|:----------|:----------|
| Real property, net of mortgage debt | 40.16 | −26 | 0.74 | 0.98 |
| Listed corporations, held directly | 11.04 | −7 to −15 | 0.24–0.26 | 0.83–0.91 |
| Unlisted corporations | 3.24 | −7 to −15 | 0.00–0.08 | 0.00–0.08 |
| Total | 54.44 |  | 0.97–1.07 | 1.81–1.96 |
| Corporate income tax replaced |  |  |  | −0.43 |
| Net addition to revenue |  |  |  | 1.38–1.54 |

*Note:* Class values are from Appendix B.2. For real property the tax is added and collects 1.84 percent of pre-tax value. For corporations it replaces the corporate income tax; the two ends of each range take the rate that corporations pay as 13.5 and 21 percent (Section 7.3), and the lower end for unlisted corporations is the case in which no value is on the register. The last column takes real property at full value and listed stock as all listed domestic corporations. Directly held stock in the survey includes shares of listed real estate investment trusts and publicly traded partnerships, which are outside the base. They are about 4 percent of listed value and are not removed from the household column; the last column removes them. Totals are computed before rounding.

Real property is 74 percent of the base and yields \$0.74 trillion of the roughly \$1.0 trillion collected on household holdings. It cannot leave the register, so the exit margin of Section 7.2 concerns only the two equity rows. Real property is measured here net of mortgage debt, which corresponds to the burden on owners under the maintained benchmark (Section 2). The tax itself is collected on the full value of a mortgaged property. With household mortgage debt of \$13.16 trillion (Table B3), collections are about \$0.24 trillion higher, and under the benchmark mortgage lenders bear that part through inflation.

The row for unlisted corporations is a range because open-refusal assessment does not guarantee full value. A value on the register can sit below the level that outside bids would enforce, by up to what it costs an outsider to study the firm and bid, and above it, by up to what it costs the owner to mark the value down (Demyanov 2026a, 2026b). The first gap is a dollar amount, so it is small for a large firm and large for a small one: in the companion's calibration, 12 to 21 percent of value for a firm worth \$100 million and 2 to 4 percent for a firm worth \$1 billion, and, extended downward, the whole value of a firm worth less than about \$8 million, which draws no bid (Supplementary Appendix S6). The second gap is about 3 percent, because an owner knows when value has fallen and pays tax on the excess until he corrects it. A small corporation with no recorded sale or issuance can therefore carry a value near zero, which is the lower end of the range. A large one cannot: an understatement of a few percent draws a bid, and each financing round is a recorded issuance that sets the value.

The last column of Table 3 counts the same classes more widely. Real property is taken at full value, which adds the \$0.24 trillion on the mortgaged part. Listed stock is all listed domestic corporations that pay the corporate income tax. Listed domestic companies were worth \$40.3 trillion at the end of 2022 (World Bank n.d.), a count that leaves out investment funds and holding companies only. Two groups in it pay no corporate income tax and are outside the base: listed real estate investment trusts, worth \$1.27 trillion at the end of 2022 (Nareit 2023), and publicly traded partnerships, of which those in energy infrastructure were worth about \$0.2 trillion at the end of 2023 (Morris 2024). The remainder is \$38.8 trillion. The tax is collected at the issuer, so it falls on shares held through funds and retirement accounts and by foreign investors as well as on shares that households hold directly. Counted this way, the tax collects \$1.8 to \$2.0 trillion a year at 2.5 percent, 7.0 to 7.6 percent of GDP. It replaces a corporate income tax that raised \$0.43 trillion in fiscal year 2022 (Congressional Budget Office 2023), so the net addition to revenue is \$1.4 to \$1.5 trillion a year.

Table 3 starts from what households hold directly. Table 4 asks the wider question of what each class of household assets bears, using the household balance sheet in the Financial Accounts of the United States for the end of 2022 (Board of Governors of the Federal Reserve System 2026). Three adjustments are made to that balance sheet. Stock held through mutual funds, life insurers, and defined-contribution retirement accounts is counted with stock held directly, since the tax is collected at the issuer. Bonds held in the same way are counted with fixed-dollar claims. And household equity in noncorporate business, \$16.0 trillion, is divided according to what those businesses own. Real estate is \$17.3 trillion of their \$27.9 trillion of assets, and it bears the tax on the title.

Table: Table 4. What each class of household assets bears, end of 2022

| Class of household assets | \$ trillion | Share (%) | What it bears |
|:--------------------------------------------------|:------|:------|:----------------|
| Real estate owned directly | 42.0 | 27.2 | Tax, on the title |
| Real estate of noncorporate businesses, net of their mortgages | 12.1 | 7.8 | Tax, on the title |
| Corporate stock, held directly and through funds and retirement accounts | 38.2 | 24.8 | Tax, at the issuer |
| Deposits, bonds, loans, and other fixed-dollar claims | 33.0 | 21.4 | Inflation |
| Other pension entitlements | 19.4 | 12.6 | Mixed |
| Equipment, software, and inventories of noncorporate businesses | 1.8 | 1.2 | Owners' income tax |
| Consumer durables | 7.6 | 5.0 | Neither |
| Total | 154.1 | 100.0 |  |

*Note:* Financial Accounts of the United States: table B.101.h in the release of March 19, 2026, as in Table B3, and tables B.101.e and B.104 in the release of January 9, 2026, the last to report 2022 in those tables. Household debt is not deducted. Holdings through funds and retirement accounts are from table B.101.e, which also covers nonprofit organizations. The mortgages of noncorporate businesses are set against their real estate, and their other liabilities against their financial assets. Other pension entitlements are claims on pension plans and their sponsors that the accounts do not attribute to stock or bonds; most are promises fixed in dollars, made by plans that hold both. Corporate stock includes shares of S corporations, of listed real estate investment trusts and publicly traded partnerships, and of foreign issuers, which are outside the base. Fixed-dollar claims include the Treasury inflation-protected securities that households hold, which are in the base (Section 2) and which the accounts do not separate.

The tax reaches up to 60 percent of household assets: real estate, 35 percent, and corporate stock, 25 percent. Removing S corporations, worth \$5.3 trillion in the Survey of Consumer Finances in 2017 (Campbell and Robbins 2022), and the 3.6 percent of listed value that is in trusts and partnerships leaves 56 percent. Shares of foreign issuers, which the accounts do not separate, lower the figure further. Fixed-dollar claims are 21 percent, and inflation erodes them (Section 2). Pension promises are 13 percent. What is left under the owners' income tax alone is about 1 percent in these accounts, because they value a noncorporate business at its assets. The survey values it at what the owner could sell it for, which adds the value of future profit, and about three-quarters of pass-through profit is a return to the owners' own work (Smith et al. 2019). Assets held abroad are outside both the tax and U.S. inflation, and they are not untaxed for that. A foreign company pays the profit tax of its own country, at a statutory rate that averages 21.2 percent across the jurisdictions the OECD covers (OECD 2026), and a fixed claim in another currency loses value to that currency's inflation; if a U.S. register records it, it is also in the base (Section 2). In the terms of Section 3, an asset recorded in a foreign register is in non-covered form, and what its owner gives up is the registration premium: investors hold foreign equity as if it returned several hundred basis points a year less than domestic equity (French and Poterba 1991; Section 7.2). In Table 4, then, no class of assets that yields income without the owner's work escapes a charge. It bears the tax, or inflation, or a tax on its profit at home or abroad, or, if it is held outside a qualifying register, the loss of the registration premium. Durable goods, which yield no income, bear none.

Owners as a group cannot leave the taxed classes. Every parcel and every share is held by someone, and a sale passes the tax to the buyer at a lower price. A general attempt to leave therefore appears as the fall in prices in Tables 2 and 3, not as a smaller base. The base itself shrinks only when an issuer moves to another register (Section 7.2), when a firm takes a form that pays no corporate income tax (Section 7.3), or when a claim is kept outside any register (Sections 3 to 5), and each of these is bounded. Nor is there a safe place to go. No asset is at once outside the tax, protected from inflation, and free of risk: claims fixed in dollars lose value to inflation, indexed claims and claims in other currencies are in the base (Section 2), and gold and similar stores of value yield no income and carry price risk. The argument concerns wealth that already exists. It does not cover how saving and investment respond over time, which the paper does not model.

The property tax is an existing tax of this kind. It is assessed without a return from the owner, it attaches to the parcel, and it is enforced by a lien. Local property taxes raised \$627 billion in 2022, at effective rates on a median-value owner-occupied home that range across states from about 0.3 percent to more than 2 percent of value (Lincoln Institute of Land Policy n.d.). It differs from the design studied here in relying on a government appraisal where the design uses open-refusal assessment (Section 6.3).

The one-time loss falls mainly on real property. At 2.5 percent it is about \$10.6 trillion on household real property net of mortgage debt, against \$1.0 to \$2.1 trillion on the corporate stock that households hold directly, because for corporations the tax replaces a tax they already pay. Households whose wealth is mostly home equity therefore lose the largest share of their wealth. Table B2 shows how covered claims are distributed in a scenario that counts one-half of private business equity: they are 69.7 percent of net worth for the bottom half of households and 46.2 percent for the top 1 percent. Under the baseline the share at the top is lower, since private business is concentrated there. The within-class result of Corollary 2 does not by itself make the burden rise with household wealth.

Three qualifications apply. If part of the 7 percent return is real growth of the cash flow, the rate that enters the formula is the current yield: with a yield of 5 percent, the price falls by 33 percent at a rate of 2.5 percent, and the tax collects 1.67 percent of pre-tax value. The household columns cover direct holdings only; they leave out stock held by foreign investors, who owned about 40 percent of U.S. corporate equity in 2019 (Rosenthal and Burke 2020), and stock held through funds and retirement accounts, all of which bear a tax collected at the issuer and are counted in the last column of Table 3. And the calculation is partial equilibrium: over time investment and construction respond, and part of the burden moves from owners to others.

## 7.2 Where Collections Stop Rising: Issuer Exit

Real property cannot leave the register. An issuer can: it can move its registration and listing to another country. It gains by doing so once the tax exceeds what registration in the country adds to its value. Suppose registration raises the value of a firm by a proportion $p$. The firm stays if $(1+p)\,y/(y+\tau) > 1$, that is, if $\tau < p\,y$. This is the participation margin of Sections 3–5 at the level of the issuer, with $p\,y$ as the registration premium.

Two measures bear on $p$. Among foreign firms, those listed in the United States at the end of 1997 had a Tobin's q 16.5 percent above that of firms from the same country that were not, and 37 percent above for those listed on a U.S. exchange (Doidge, Karolyi, and Stulz 2004). At $y = 0.07$ these premia correspond to rates of 1.2 and 2.6 percent a year. Among investors, portfolio shares imply behavior as if domestic equity returned several hundred basis points a year more than foreign equity (French and Poterba 1991). Both measures come from foreign firms that chose to list in the United States and from investor portfolios, not from U.S. firms deciding whether to leave, for which exit is probably more costly. With that caveat, they place the registration premium for issuers between about 1 and 3 percent of value a year. Added to the corporate income tax, a rate of 2.5 percent would lie inside this range, near its upper end. The tax replaces the corporate income tax, however, and a firm that leaves pays a profit tax elsewhere. With profit $\Pi$, the firm is worth $(1+p)\,\Pi/(y+\tau)$ if it stays and $0.79\,\Pi/y$ if it leaves for a country that taxes profit at 21 percent, close to the 21.2 percent at which statutory rates abroad average (OECD 2026). It stays if registration adds more than 7 percent to its value, against 36 percent when the tax is added, and both measured premia are above 7 percent. Where between zero and the premium the revenue from mobile claims peaks depends on how owners differ; Section S5 of the Supplementary Appendix gives a stylized simulation.

## 7.3 Replacing the Corporate Income Tax

For corporations the tax replaces the corporate income tax, levied at 21 percent (26 U.S.C. §11(b)). A business is then taxed once at the level of the firm, as it is now, and the base of that tax changes from annual profit to market value. Let a firm earn pre-tax profit $\Pi$ a year, growing at a real rate $g < y$ and accruing to shareholders, and let the required return stay at $y$. The firm is worth $(1 - 0.21)\,\Pi/(y-g)$ under the profit tax and $\Pi/(y-g+\tau)$ under the value tax. Without growth, a value tax at 2.5 percent takes the share $\tau/(y+\tau)$, or 26 percent, of pre-tax profit; the price falls by about 7 percent, against 26 percent if the tax were added; and the rate that leaves the price unchanged is 1.9 percent. These figures use the statutory rate, and corporations pay less than that on average. Receipts of \$425 billion in fiscal year 2022 (Congressional Budget Office 2023) are about 13.5 percent of the pre-tax profit that the \$38.8 trillion value of listed corporations (Section 7.1) implies at a 7 percent return. For a firm that pays that rate, the price falls by about 15 percent. The receipts include those of private corporations, so for listed firms the rate is, if anything, lower and the fall larger.

The replacement is not neutral across firms. A profit tax takes the same share of profit whenever it is earned. A value tax is paid every year on the present value of all future profit, so it takes more from profit that arrives later. At $\tau = 0.025$ the price falls by 22 percent with $g = 0.03$ and by 44 percent with $g = 0.05$; if the tax were added, the falls would be 38 and 56 percent. The loss falls on those who own the firm when the tax is introduced, and a firm that moves to another register avoids it, so the incentive to leave is strongest for firms whose value rests on distant profit.

The replacement also raises what the value tax collects, because a firm that keeps its whole profit is worth more. Take all listed corporations. As a replacement, a value tax at 2.5 percent collects \$0.91 trillion a year if firms pay the statutory rate and \$0.83 trillion if they pay 13.5 percent (Table 3), about twice what the profit tax raises now. Added to the profit tax it would collect \$0.72 trillion, and the two taxes together \$1.14 trillion. The higher value under replacement recovers \$0.1 to \$0.2 trillion of the \$0.43 trillion given up.

Partnerships, S corporations, and sole proprietorships pay no corporate income tax, and the design leaves them as they are. Their profit is taxed on the owners' individual returns at rates from 10 to 37 percent, and a deduction of 20 percent of qualified business income brings the top rate to 29.6 percent (26 U.S.C. §§1 and 199A; Congressional Research Service 2026). The average federal rate on this income was 19 percent in 2011 (Cooper et al. 2016), not far from the 26 percent of level profit that the value tax takes from a corporation. Owners reported \$1.02 trillion of net income from partnerships and S corporations in 2022 (Parisi 2024), and it stays in the income tax base. Much of what these firms own is in the base in any case: real estate is three-fifths of the assets of nonfinancial noncorporate business, and it bears the tax on the title (Table 4). Three reasons support leaving the firms themselves out. A value tax on top of the income tax would tax the same business twice. Replacing the income tax with it would exempt what owners earn by working in their own firms, about three-quarters of pass-through profit (Smith et al. 2019), unless a rule separated that pay from profit. And these firms are mostly small: firms too small to draw an outside bid hold about a third of the value of private corporations and partnerships, so that the register would carry about half of that value in the worst case (Supplementary Appendix S6).

The line between the two treatments is whether a firm pays the corporate income tax, and a firm has some choice over that. For a firm with level profit the two burdens are close, so the choice changes little. A firm whose value is high relative to its current profit pays more under the value tax, and it has a reason to remain a partnership or an S corporation for longer. The law limits how far this goes. An S corporation may have no more than 100 shareholders, who must be individuals or certain trusts and estates, and one class of stock (26 U.S.C. §1361). A partnership whose interests are publicly traded is taxed as a corporation unless at least 90 percent of its income is passive or from natural resources (26 U.S.C. §7704). A real estate investment trust must keep at least 75 percent of its assets in real estate, cash, and government securities, earn at least 75 percent of its gross income from rents, mortgage interest, and similar sources, and distribute at least 90 percent of its taxable income (26 U.S.C. §§856 and 857). Outside these cases, a company that wants public trading or a wide set of investors is a corporation and in the base.

Listed real estate investment trusts and publicly traded partnerships have a market price, and the tax could be collected on their shares as on any listed share. The design leaves them out for two reasons. First, for them the tax would replace nothing. It would be added to the tax their owners pay on distributions, at rates of up to 29.6 percent, against a top rate of 20 percent on the dividends of a corporation (26 U.S.C. §§1 and 199A). Second, a real estate investment trust consists of real property that already bears $\tau$ as real property (Section 6.6). A tax on its shares would tax the same buildings a second time, while the same buildings held through a private partnership would bear the tax once. Taxing their distributions as corporate dividends in exchange would answer the first objection and not the second. Leaving both groups out removes 3.6 percent of listed value from the base and lowers collections by about \$0.03 trillion a year.

# 8. Existing Approaches and Empirical Implications

## 8.1 Comparison with Existing Approaches

Existing approaches deliver some of the properties P1–P6 of Section 2, but none starts from endogenous participation. A compulsory net-worth tax (Saez and Zucman 2019) attempts broad coverage and has graduated statutory rates, but most of its base rests on taxpayer disclosure, so assessment is only partly automatic and effective progressivity is limited by evasion; the pre-repeal European wealth taxes show the result, with self-reported bases that eroded. A tax on corporate stock paid in shares (Saez and Zucman 2022) has automatic assessment and intermediary collection for listed companies, but it takes the base as given and covers one claim class. Property and cadastral taxes are compulsory, cover one class, and rely on government appraisal. Declared-value designs (Harberger 1965; Posner and Weyl 2018) are self-assessed and enforce the declaration through forced sale. Realization-based capital income taxes use withholding only in part and are not neutral across legal forms. None of these treats participation as the owner's choice (P1) or derives coverage from it (P2); the present design starts from that choice and obtains automatic assessment (P3) through open-refusal assessment and intermediary collection (P4) through claim-attached enforcement. Table S2 in the Supplementary Appendix codes each approach against the six properties.

## 8.2 What the Empirical Record Implies for the Theory

The empirical record supports three broad lessons. First, registry, titling, and creditor-rights reforms do increase formalization, but not uniformly. The strongest evidence concerns entry into formality after reforms to title systems, collateral law, and legal enforcement — supporting the model's central participation margin. Second, heterogeneity is crucial: enforcement-strengthening reforms often disproportionately benefit larger or higher-value claims, while access-expanding reforms can have large effects on smaller previously excluded claimants. Third, persistence of formality is not automatic. Evidence on deregularization implies that maintaining formality requires sufficiently low updating costs and continued institutional advantages tied to registration. For this reason, the paper's registration results should be understood as describing verification-dominant environments and steady-state holding form.

## 8.3 Empirical Predictions

The paper generates five empirical predictions.

**Prediction 1 (Formalization response).** Improvements in registries, titling systems, creditor rights, or collateral enforcement increase the share of wealth held in formal, registry-backed claims.

**Prediction 2 (Heterogeneous effects).** Enforcement-strengthening reforms tend to increase the value of formality more for larger, more title-dependent claims. Access-expanding reforms can induce entry by smaller or previously excluded claimants. Long-run persistence of formality is predicted to be increasing in claim value and title dependence.

**Prediction 3 (Administrative conversion).** Where governments link registry records to tax administration, effective tax collection on registered wealth approaches the levels observed for third-party-reported income, with especially large effects in the upper tail.

**Prediction 4 (Compliance-driven progressivity).** If a registry-based wealth tax replaces or supplements a self-reported tax system, the largest increase in effective tax rates occurs in the upper tail, where the gap between statutory and effective rates under the current system is widest.

**Prediction 5 (Rate response by title dependence and scale).** When the tax rate on registered claims rises, the registered share falls most for claim classes whose value depends least on title and, within a class, for the smallest claims. This follows from Corollary 1, under which the title-dependence threshold rises with $\tau$, and from Proposition 3, under which the wealth threshold $w^*$ rises with $\tau$.

## 8.4 The Registration Premium and Measured Elasticities

The quantitative content of the model rests on one object that the paper does not estimate: the registration premium $y \cdot z\,(\Gamma_R - \Gamma_N)$, in annual return terms, by claim class. For issuers, Section 7.2 infers a range of about 1 to 3 percent a year from listing premia. Whether the premium exceeds the rates at which wealth taxes are levied or proposed, and for which assets, is the first empirical question the model raises.

Existing estimates of how taxable wealth responds to the tax rate bear on it indirectly. Reviewing them, Advani and Tarrant (2021) find that estimated elasticities differ by a factor of 800 across studies and attribute the differences to tax design, context, and method; they conclude that a well-designed wealth tax levied at 1 percent would reduce the base by 7 to 17 percent. In Swiss cantons, where financial wealth is not third-party reported, a one-percentage-point cut in the wealth tax rate raises reported taxable wealth by at least 43 percent after six years (Brülhart et al. 2022). Responses identified from bunching at exemption thresholds are far smaller (Seim 2017; Londoño-Vélez and Ávila-Mahecha 2021), and Jakobsen et al. (2020) find sizable long-run responses at the top of the Danish distribution. These estimates come from taxes that rely on taxpayer reports for at least part of the base, so they combine the participation margin studied here with the misreporting margin that the design removes. Separating the two, by comparing responses across asset classes that differ in title dependence (Prediction 5), would measure the premium.

# 9. Conclusion

A wealth tax assessed from registries and collected by intermediaries leaves the owner nothing to report. What remains is one decision: whether to hold wealth in registered form. This paper studies that decision and the tax base it produces.

The contribution is twofold. First, the compliance problem for such a tax differs from the one studied since Allingham and Sandmo (1972). The relevant margin is not how much to misreport inside the system; it is whether to enter the covered base at all. Under Assumptions B1–B3, entry follows a wealth threshold, the reserve kept outside is bounded, and the registered share converges to one as claims grow. Because the threshold rises with the tax rate, the government faces a trade-off between rate and coverage, and the registration premium sets its terms. Second, the paper constructs assessment and collection rules under which, once a claim is inside the covered base, the taxpayer takes no action. The tax is levied claim by claim. That choice follows from two principles — a claim is taxed alike whoever holds it, and owning and renting are taxed alike — together with the disregard of pure holding conduits.

The design is not a corner case in size. Real property and corporate stock are up to 60 percent of U.S. household assets when the real property of unincorporated businesses and the stock held through funds and retirement accounts are counted, and fixed-dollar claims, which inflation erodes, are a further 21 percent (Table 4). For corporations the tax replaces the corporate income tax, and firms whose profit is taxed on their owners' returns stay outside it; most of what those firms own is real property, which is in the base. For listed equity collected at the issuer, intermediation need not block collection, since dilution operates at the firm and not at the shareholder's account. Claims that households hold directly are a smaller share, 37 to 39 percent of household net worth (Appendix B).

The paper has important limitations. It does not construct a general equilibrium model, study a full anti-avoidance equilibrium, or solve a welfare problem. Automatic assessment is strongest for listed equity, intermediate for real property, and thinnest for unlisted corporations and other infrequently traded claims. Where the tax is added, as for real property, its capitalization is a one-time loss to current owners. Fixed nominal claims are outside the base, and the statements about the combined burden hold only while inflation stays near the statutory rate; the Federal Reserve's goal is 2 percent, and the average since 2012 is 2.4 percent. The most important extensions are empirical measurement of the registration premium across asset classes, the equilibrium of bidder entry under open-refusal assessment in thin markets, and general equilibrium analysis of the design's effects on asset prices and organizational form.

The broader implication concerns how economists frame wealth-tax administration. The canonical model treats compliance as self-reporting within a declared base. For a large class of wealth claims, two prior questions matter more. The first is whether claims held in registers and linked intermediary systems are visible to the government; in this design they are, as a byproduct of the act that secures title. The second is whether owners choose to hold wealth in such claims; they do, because registration raises the private value of a claim. That voluntary choice also sustains the coverage and assessed value of the covered base, which enlarges the potential tax base in partial equilibrium. The policy problem then shifts from enforcing honest reporting to choosing $\tau$ against a rate-versus-coverage trade-off created by owners' choice to register.

# Appendix A. Proofs

This appendix contains the proofs omitted from Section 4.

**Proof of Theorem 1.** Define $A_\tau(w; z, q) \equiv \sup_{0 \le t \le w} |R_\tau(t; z, q) - r_R(\tau, z, q)\,t|$ and $B(w; z, q) \equiv \sup_{0 \le t \le w} |N(t; z, q) - r_N(z, q)\,t|$. By Assumption A2, $A_\tau(w) = o(w)$ and $B(w) = o(w)$. Let $\Delta \equiv \Delta(\tau, z, q) > 0$.

*Step 1.* Compare full registration with full non-coverage: $R_\tau(w; z, q) - K - N(w; z, q) \ge \Delta \cdot w - A_\tau(w) - B(w) - K$. Since $\Delta > 0$ and the error terms are $o(w)$, the right-hand side tends to $+\infty$. Hence there exists $w_0 < \infty$ such that full non-coverage is strictly dominated for all $w \ge w_0$.

*Step 2.* For any optimizer $n^*(w)$ with $n^*(w) < w$: $R_\tau(w - n; z, q) + N(n; z, q) - K \le r_R w - \Delta \cdot n + A_\tau(w) + B(w) - K$. Full registration yields at least $r_R w - A_\tau(w) - K$. Any optimal interior $n$ must satisfy $\Delta \cdot n^*(w) \le 2 A_\tau(w) + B(w) = o(w)$, so $n^*(w)/w \to 0$ and $f^*(w)/w \to 1$. $\square$

**Proof of Proposition 2.** Define $h(n) \equiv \omega(n) - \Delta \cdot n$. Under Assumption B3, $h$ is strictly concave with $h(0) = 0$ and $h'(n) \to -\Delta < 0$. If $h'(0) = \omega'(0) - \Delta \le 0$, the maximum is at $n = 0$. Otherwise, strict concavity implies a unique interior maximum at $\bar{n}$ satisfying $\omega'(\bar{n}) = \Delta$. $\square$

**Proof of Theorem 2.** The payoff from remaining entirely outside the covered base is $N(w) = r_N w + \omega(w)$.

*Case 1: $w \le \bar{n}(\Delta)$.* The unconstrained reserve is infeasible. Since $h(n) = \omega(n) - \Delta n$ is increasing on $[0, \bar{n})$, the best feasible covered-form payoff pushes toward $n = w$:

$$\sup_{0 \le n < w} \left[ r_N w + \Delta(w - n) + \omega(n) - K \right] = r_N w + \omega(w) - K = N(w) - K < N(w).$$

So non-coverage strictly dominates.

*Case 2: $w > \bar{n}(\Delta)$.* The unconstrained reserve is feasible: $r_R(w - \bar{n}) + r_N \bar{n} + \omega(\bar{n}) - K = r_N w + \Delta w + \psi(\Delta) - K$. Define $D(w) \equiv \Delta w + \psi(\Delta) - K - \omega(w)$, so registration dominates iff $D(w) > 0$. As $w \downarrow \bar{n}(\Delta)$, $\lim_{w \downarrow \bar{n}} D(w) = -K < 0$. For $w > \bar{n}$, $D'(w) = \Delta - \omega'(w) > 0$ because $\omega'(\bar{n}) = \Delta$ and $\omega'$ is strictly decreasing. Since $D$ is strictly increasing on $(\bar{n}, \infty)$ with $D(\bar{n}^+) < 0$ and $D(w) \to +\infty$, there is a unique crossing $w^* > \bar{n}(\Delta)$. $\square$

**Proof of Proposition 3.** (i) When $\bar{n}(\Delta) > 0$, it is determined by $\omega'(\bar{n}) = \Delta$; strict concavity of $\omega$ and the implicit function theorem give $\bar{n}'(\Delta) = 1/\omega''(\bar{n}) < 0$. When $\omega'(0) \le \Delta$, $\bar{n}(\Delta) = 0$ is constant in $\Delta$.

(ii)–(iii) Differentiate the indifference condition $\Delta w^* + \psi(\Delta) - K = \omega(w^*)$ implicitly. The denominator is $F_w = \Delta - \omega'(w^*) > 0$ because $w^* > \bar{n}$ and $\omega'$ is decreasing. By the envelope theorem, $\psi'(\Delta) = -\bar{n}(\Delta)$, so $\partial w^*/\partial \Delta = -(w^* - \bar{n})/(\Delta - \omega'(w^*)) < 0$. Direct differentiation gives $\partial w^*/\partial K = 1/(\Delta - \omega'(w^*)) > 0$. Since $\partial \Delta / \partial \tau = -1$ and $K$ does not depend on $\tau$, $\partial w^*/\partial \tau > 0$.

(iv) The full chain rule through $z$ and $q$ gives the stated formulas. The denominator is positive. The numerator for $z$ is $K_z - (w^* - \bar{n})\Delta_z$: the first term captures the effect of $z$ on the fixed cost of registration, and the second captures the benefit through $\Delta$. If $K$ is independent of $(z, q)$, then $K_z = K_q = 0$ and the signs follow from $\Delta_z > 0$ and $\Delta_q \ge 0$ (Proposition 1). $\square$

# Appendix B. U.S. Household Covered-Base Accounting Exercise

This appendix provides a descriptive accounting exercise for a conservative lower-bound approximation to the scale of the paper's direct base in U.S. household data. The exercise is static and descriptive; it does not estimate post-reform equilibrium responses, capitalization effects, deregistration, or revenue.

## B.1 Data and Measurement

The core micro file is the 2022 Survey of Consumer Finances (SCF) summary extract (4,595 households × 5 implicates = 22,975 observations; dollar values in 2022 dollars). Broad aggregates are benchmarked to the household-only balance sheet in the Financial Accounts (Z.1 table B.101.h, 2022 Q4). The Distributional Financial Accounts (DFA, 2022 Q4) provide a top-tail robustness check. Standard errors combine sampling variance from 999 bootstrap replicate weights with imputation variance across implicates.

Four household-level measurement blocks are constructed from SCF summary-extract variables, where $[x]_+$ denotes the positive part:

- *Real estate (RE):* $[\text{HOUSES} - \text{MRTHEL}]_+ + [\text{ORESRE} - \text{RESDBT}]_+ + [\text{NNRESRE}]_+$. Title-dependent real property, net of associated mortgage debt, floored at zero per component.
- *Direct equity (EQ):* STOCKS. Directly held publicly listed stocks.
- *Private business (BUS):* $[\text{BUS}]_+$. Positive business equity only.
- *Pooled funds (FUND):* NMMF. Non-money-market mutual funds (sensitivity only).

Four scenarios:

| Scenario | Formula | Interpretation |
|:------------|:----------------------|:--------------------------------------|
| Lower bound | RE + EQ | Real property and listed stock |
| Baseline | RE + EQ + 0.105 × BUS | Adds unlisted corporations that pay the corporate income tax |
| With pooled funds | Baseline + FUND | Adds pooled investment funds |
| With half of private business | RE + EQ + 0.5 × BUS | For comparison; the basis of Table B2 |

The baseline counts the business claims that are in the statutory base (Section 2): unlisted corporations that pay the corporate income tax. In the SCF, private C corporations are worth \$3.0 trillion and S corporations \$5.3 trillion in 2017, and noncorporate business \$20.2 trillion in 2018 (Campbell and Robbins 2022, Section 5). Private C corporations are therefore about 10.5 percent of private business equity, or \$3.24 trillion of BUS. S corporations, partnerships, and sole proprietorships are outside the base. The share is taken from those years and is not computed from the 2022 file, so it is an approximation. It also covers only what households hold directly: an unlisted corporation owned by funds or by foreign investors is in the base but not in the SCF.

In the other direction, STOCKS includes shares of listed real estate investment trusts and publicly traded partnerships, which are outside the base and cannot be separated in the survey. They are 3.6 percent of listed market value (Section 7.1). If households hold them in that proportion, EQ overstates the covered amount by about \$0.4 trillion, or 0.3 percent of net worth. The scenarios do not remove it.

The last scenario counts one-half of private business equity. It corresponds to no rule of the design. It is kept because Table B2 was computed for it, and because one-half is close to the share of private business value that a register would carry in the worst case if partnerships and S corporations were in the base (Supplementary Appendix S6).

The SCF total is close to an independent estimate on the same concept. Campbell and Robbins (2022) value noncorporate business, including its real estate, financial assets, and debt, at \$21.9 trillion in 2018, against \$20.2 trillion in the SCF. Whether the SCF overstates private business is disputed. Bhandari et al. (2020) find that it reports more business income than tax data do. Bricker, Moore, and Volz (2025) find that the two do not differ significantly when the tax measure covers the same kinds of income.

The real-estate block nets residential mortgage debt for conservatism. This is stricter than the paper's Definition 1, under which fixed nominal claims are outside the direct base and do not reduce it for non-equity claims. The appendix should therefore be read as a lower-bound approximation to the direct base under the integrated-parcel convention. Under the site-right convention, the real-estate block overstates the direct real-property base because it includes improvement value; the figures should then be read as an upper bound for the real-property leg.

## B.2 Aggregate Results

Table: Table B1. Aggregate covered-base accounting exercise

| Scenario | Covered base | % of net worth | SE | % of assets | SE |
|:------------|:----------|:----------|:----------|:----------|:----------|
| Lower bound | \$51.20T | 36.8% | ±0.9pp | 32.9% | ±0.7pp |
| Baseline | \$54.44T | 39.1% | n.a. | 34.9% | n.a. |
| With pooled funds | \$68.90T | 49.5% | n.a. | 44.2% | n.a. |
| With half of private business | \$66.58T | 47.9% | ±0.7pp | 42.7% | ±0.5pp |

Implied total net worth: \$139.1T. Implied total assets: \$155.8T. Both consistent with Z.1 B.101.h (Table B3). The baseline and the scenario with pooled funds are computed from the components below, not from the micro file, and have no standard errors.

The components behind the scenarios are RE \$40.16T, EQ \$11.04T, BUS \$30.77T, and FUND \$14.46T. They are derived from the totals for the lower bound and for the scenario with half of private business, both computed from the micro file, and from the SCF total of \$25.50T for directly held equities and mutual funds in Table B3, and are accurate to rounding.

*Convention-specific interpretation.* The real-estate block should be read differently under the two implementation conventions. Under the integrated-parcel convention, the RE component is a conservative lower-bound approximation to the direct real-property base (conservative because mortgage debt is netted, which is stricter than Definition 1). Under the site-right convention, the RE component overstates the direct real-property base because it includes improvement value; the site-value component is not separately identified in the SCF. The baseline figures should therefore be understood as bracketed: the integrated-parcel reading yields a lower bound on the non-property components plus an approximate property-leg estimate; the site-right reading yields the same non-property components but an upper bound on the property leg.

*Listed-equity look-through margin.* The direct equity block (STOCKS) captures only directly held listed stocks. Z.1 reports total household equity and mutual fund holdings of \$34.19T, compared to the SCF's \$25.50T in directly held equities and mutual funds. The difference reflects equity held through retirement accounts, trusts, and other intermediated vehicles. For listed equity collected at issuer level through dilution, this intermediated equity is still reachable: dilution operates at the firm level and reduces share value regardless of where the shares are custodied (Sections 6.2 and B.4). This margin is not added to the baseline scenarios because it would require assumptions about the non-nominal share of wrapper-held assets, but it suggests that the effective reach of issuer-level collection on the listed-equity margin substantially exceeds the direct-holdings measure.

## B.3 Distribution by Wealth Group

Table: Table B2. Distribution of the covered base by wealth group, with half of private business

| Group | Covered base | Net worth | Coverage ratio |
|:------------------|:----------|:----------|:----------|
| All households | \$66.58T | \$139.11T | 47.9% |
| Bottom 50% | \$2.13T | \$3.06T | 69.7% |
| P50–90 | \$18.60T | \$33.99T | 54.7% |
| P90–99 | \$23.30T | \$53.21T | 43.8% |
| Top 1% | \$22.55T | \$48.85T | 46.2% |
| Top 0.1% (DFA)† | \$8.39T | \$18.15T | 46.2%† |

† Illustrative: applies the SCF top-1% coverage ratio to DFA top-0.1% net worth. Not a direct estimate.

Coverage is highest for the bottom half (69.7%), where household wealth is almost entirely home equity. Coverage is lower in the upper tail (44–46%), where wealth is more diversified into retirement accounts, trusts, and managed accounts. Table B2 counts one-half of private business equity. Under the baseline, which counts only unlisted corporations, coverage in the upper groups is lower, because private business is concentrated there; its distribution by group is not reported here. This pattern should not be interpreted as showing that wealth at the top is less visible to the tax administration. Rather, upper-tail portfolios contain a larger share of retirement, trust, and other wrapper forms omitted from this conservative direct-claims exercise.

## B.4 The Direct-Claims Baseline as a Conservative Floor

The 39.1 percent baseline measures a conservative lower-bound set of direct household-level claims that approximate the direct base. It should not be read as a full look-through estimate of the design's reach across all legal wrappers and intermediated household positions.

Much of the excluded remainder consists of nominal claims or wrapper/intermediated legal forms around underlying assets that are often themselves custodied, registered, or otherwise third-party recorded. Examples include retirement accounts, trusts, and managed accounts that may hold listed equities, pooled investment funds, private business claims, or titled real property. But the appendix does not map these wrapper claims into the direct base, because doing so would require additional assumptions about: (i) the statutory treatment of the wrapper as tax unit; (ii) whether the relevant underlying claims are nominal or non-nominal; (iii) whether the necessary tax-unit identifier is recorded at the relevant claim level; and (iv) whether look-through treatment would preserve the paper's non-consolidated design.

One important exception is listed equity collected at issuer level. For that claim class, intermediation need not block collection on the underlying equity claim, because dilution or issuer-level remittance operates at the firm rather than at the shareholder account. Equity held through retirement accounts, trusts, or other vehicles bears the tax through reduced share value, much as holders already bear entity-level corporate taxation through the value of the underlying shares. This point is limited to the listed-equity margin and does not by itself extend to defined-benefit pension entitlements, annuities more generally, or wrapper-held non-equity claims.

The paper also provides a conduit-disregard rule for pure holding conduits (Definition S11). Where a wrapper entity elects conduit status and satisfies the paper's strict restricted-account conditions, the wrapper's own residual claim is disregarded for the direct base and the underlying registered claims remain taxable in ordinary form (covered claims bear $\tau$; nominal claims remain outside the direct base). This treatment enlarges the neutrality domain (Proposition S4) but does not apply to wrappers generally. Many retirement, trust, annuity, and mixed-purpose vehicles are not automatically pure holding conduits under the paper's definitions, so the appendix does not assume conduit treatment for omitted wrapper wealth.

The correct inference is therefore narrower. The 39.1 percent baseline is a conservative floor on direct household-level claims that approximate the direct base. Some additional excluded wealth is plausibly connected to reachable underlying claims — most clearly on the listed-equity margin — but this appendix does not quantify a wrapper-adjusted covered share. Table 4 in Section 7.1 gives such a count from the Financial Accounts, which attribute to households the stock and bonds they hold through funds and retirement accounts and show what noncorporate businesses own.

## B.5 Macro Reconciliation

Table: Table B3. Macro reconciliation: SCF vs. Z.1 B.101.h (2022 Q4)

| Item | SCF | Z.1 | Ratio |
|:--------------------------|:----------|:----------|:------|
| Total assets | \$155.77T | \$154.10T | 1.01 |
| Net worth | \$139.11T | \$135.49T | 1.03 |
| Real estate (gross) | \$49.69T | \$41.96T | 1.18 |
| Equities and mutual funds | \$25.50T | \$34.19T | 0.75 |
| Other equity (benchmark) | \$30.77T | \$15.96T | 1.93 |
| Residential mortgages | \$13.16T | \$12.65T | 1.04 |

SCF = weighted population totals from the 2022 summary extract. Z.1 = Financial Accounts table B.101.h, households only, 2022 Q4. Broad aggregates reconcile within 1–3%. Component-level ratios range from 0.75 (equities and mutual funds, where the SCF is known to undercount indirect holdings) to 1.93 (other equity, where the SCF BUS concept is broader than the Z.1 line item). No rescaling is applied.

# References

Advani, A. and Tarrant, H., 2021. Behavioural responses to a wealth tax. *Fiscal Studies*, 42(3–4), pp. 509–537.

Allingham, M.G. and Sandmo, A., 1972. Income tax evasion: A theoretical analysis. *Journal of Public Economics*, 1(3–4), pp. 323–338.

Alstadsæter, A., Johannesen, N. and Zucman, G., 2019. Tax evasion and inequality. *American Economic Review*, 109(6), pp. 2073–2103.

Arruñada, B., 2003. Property enforcement as organized consent. *Journal of Law, Economics, and Organization*, 19(2), pp. 401–444.

Arruñada, B., 2012. *Institutional Foundations of Impersonal Exchange: Theory and Policy of Contractual Registries*. Chicago: University of Chicago Press.

Besley, T. and Persson, T., 2009. The origins of state capacity: Property rights, taxation, and politics. *American Economic Review*, 99(4), pp. 1218–1244.

Besley, T. and Persson, T., 2011. *Pillars of Prosperity: The Political Economics of Development Clusters*. Princeton University Press.

Bhandari, A., Birinci, S., McGrattan, E.R. and See, K., 2020. What do survey data tell us about US businesses? *American Economic Review: Insights*, 2(4), pp. 443–458.

Board of Governors of the Federal Reserve System, 2026. *Financial Accounts of the United States*. Statistical Release Z.1: table B.101.h in the release of March 19, 2026; tables B.101.e and B.104 in the release of January 9, 2026.

Bricker, J., Moore, K.B. and Volz, A.H., 2025. Rates of return on private and public businesses. Finance and Economics Discussion Series 2025-107. Washington: Board of Governors of the Federal Reserve System.

Brülhart, M., Gruber, J., Krapf, M. and Schmidheiny, K., 2022. Behavioral responses to wealth taxes: Evidence from Switzerland. *American Economic Journal: Economic Policy*, 14(4), pp. 111–150.

Bureau of Economic Analysis, 2023. Updated summary of NIPA methodologies. *Survey of Current Business*, December 2023.

Bureau of Economic Analysis, 2026. Personal consumption expenditures: Chain-type price index, monthly, January 2012 to October 2026. Retrieved from FRED, Federal Reserve Bank of St. Louis, series PCEPI, as updated November 25, 2026.

Campbell, C. and Robbins, J.A., 2022. The value of private business in the United States. Working paper, University of Illinois at Chicago, draft of August 31, 2022.

Congressional Budget Office, 2023. *Revenues in Fiscal Year 2022: An Infographic*. Washington, DC: Congressional Budget Office.

Congressional Research Service, 2026. Estimated effects on effective tax rates and revenues of increasing the 199A deduction for pass-through businesses. In Focus IF13321, September 24, 2026.

Cooper, M., McClelland, J., Pearce, J., Prisinzano, R., Sullivan, J., Yagan, D., Zidar, O. and Zwick, E., 2016. Business in the United States: Who owns it, and how much tax do they pay? *Tax Policy and the Economy*, 30(1), pp. 91–128.

Demsetz, H., 1967. Toward a theory of property rights. *American Economic Review*, 57(2), pp. 347–359.

Demyanov, S., 2026a. Valuation by open refusal. Working paper. Available at SSRN: https://ssrn.com/abstract=7685778.

Demyanov, S., 2026b. Assessment without appraisal: Implementing valuation by open refusal. Working paper. Available at SSRN: https://ssrn.com/abstract=7685803.

Doidge, C., Karolyi, G.A. and Stulz, R.M., 2004. Why are foreign firms listed in the U.S. worth more? *Journal of Financial Economics*, 71(2), pp. 205–238.

Federal Open Market Committee, 2026. *Statement on Longer-Run Goals and Monetary Policy Strategy*. Adopted effective January 24, 2012; as reaffirmed effective January 27, 2026. Washington: Board of Governors of the Federal Reserve System.

Fennell, L.A., 2016. Fee simple obsolete. *New York University Law Review*, 91(6), pp. 1457–1516.

French, K.R. and Poterba, J.M., 1991. Investor diversification and international equity markets. *American Economic Review*, 81(2), pp. 222–226.

Gordon, R.H. and Slemrod, J., 1988. Do we collect any revenue from taxing capital income? In *Tax Policy and the Economy*, Vol. 2, pp. 89–130.

Guvenen, F., Kambourov, G., Kuruscu, B., Ocampo-Diaz, S. and Chen, D., 2023. Use it or lose it: Efficiency and redistributional effects of wealth taxation. *Quarterly Journal of Economics*, 138(2), pp. 835–894.

Harberger, A.C., 1965. Issues of tax reform for Latin America. In *Fiscal Policy for Economic Growth in Latin America*, pp. 110–121.

Jakobsen, K., Jakobsen, K., Kleven, H. and Zucman, G., 2020. Wealth taxation and wealth accumulation: Theory and evidence from Denmark. *Quarterly Journal of Economics*, 135(1), pp. 329–388.

Jensen, A., 2022. Employment structure and the rise of the modern tax system. *American Economic Review*, 112(1), pp. 213–234.

Jordà, Ò., Knoll, K., Kuvshinov, D., Schularick, M. and Taylor, A.M., 2019. The rate of return on everything, 1870–2015. *Quarterly Journal of Economics*, 134(3), pp. 1225–1298.

Kleven, H.J., Knudsen, M.B., Kreiner, C.T., Pedersen, S. and Saez, E., 2011. Unwilling or unable to cheat? Evidence from a tax audit experiment in Denmark. *Econometrica*, 79(3), pp. 651–692.

Kleven, H.J., Kreiner, C.T. and Saez, E., 2016. Why can modern governments tax so much? An agency model of firms as fiscal intermediaries. *Economica*, 83(330), pp. 219–246.

Kopczuk, W., 2019. Comment on "Progressive Wealth Taxation" by Saez and Zucman. *Brookings Papers on Economic Activity*, Fall 2019, pp. 512–526.

Kumler, T., Verhoogen, E. and Frías, J., 2020. Enlisting employees in improving payroll tax compliance: Evidence from Mexico. *Review of Economics and Statistics*, 102(5), pp. 881–896.

Levmore, S., 1982. Self-assessed valuation systems for tort and other law. *Virginia Law Review*, 68(4), pp. 771–861.

Lincoln Institute of Land Policy, n.d. *Significant Features of the Property Tax*: Summary of local property tax revenue by state, 2022, and State-by-State Property Tax at a Glance. Database maintained with the George Washington Institute of Public Policy; revenue figures from the U.S. Census Bureau's Annual Survey of State and Local Government Finances.

Londoño-Vélez, J. and Ávila-Mahecha, J., 2021. Enforcing wealth taxes in the developing world: Quasi-experimental evidence from Colombia. *American Economic Review: Insights*, 3(2), pp. 131–148.

Mas-Montserrat, M., Durán-Cabré, J.M. and Esteller-Moré, A., 2025. Avoidance responses to the wealth tax. *Journal of Public Economics*, 246: 105351.

Morris, S., 2024. How consolidation has changed the midstream landscape. VettaFi, ETF Database, June 25, 2024.

Nareit, 2023. *REIT Industry Fact Sheet: Data as of December 31, 2022*. National Association of Real Estate Investment Trusts, Washington, DC.

Naritomi, J., 2019. Consumers as tax auditors. *American Economic Review*, 109(9), pp. 3031–3072.

Oates, W.E., 1969. The effects of property taxes and local public spending on property values: An empirical study of tax capitalization and the Tiebout hypothesis. *Journal of Political Economy*, 77(6), pp. 957–971.

OECD, 2026. *Corporate Tax Statistics 2026*. Paris: OECD Publishing.

Palmon, O. and Smith, B.A., 1998. New evidence on property tax capitalization. *Journal of Political Economy*, 106(5), pp. 1099–1128.

Parisi, M., 2024. Individual income tax returns, preliminary data, tax year 2022. *Statistics of Income Bulletin*, Spring 2024. Internal Revenue Service.

Pomeranz, D., 2015. No taxation without information: Deterrence and self-enforcement in the value added tax. *American Economic Review*, 105(8), pp. 2539–2569.

Posner, E.A. and Weyl, E.G., 2018. *Radical Markets*. Princeton University Press.

Rosenthal, S.M. and Burke, T., 2020. Who's left to tax? US taxation of corporations and their shareholders. Working paper, Urban-Brookings Tax Policy Center, October 2020.

Saez, E. and Seim, D., 2025. Wealth tax enforcement in Sweden: Filing requirements and pre-populated returns. *Journal of Public Economics*, 249: 105440.

Saez, E. and Zucman, G., 2019. Progressive wealth taxation. *Brookings Papers on Economic Activity*, Fall 2019, pp. 437–511.

Saez, E. and Zucman, G., 2022. A wealth tax on corporations' stock. *Economic Policy*, 37(110), pp. 213–227.

Scheuer, F. and Slemrod, J., 2021. Taxing our wealth. *Journal of Economic Perspectives*, 35(1), pp. 207–230.

Scott, J.C., 1998. *Seeing Like a State*. Yale University Press.

Seim, D., 2017. Behavioral responses to wealth taxes: Evidence from Sweden. *American Economic Journal: Economic Policy*, 9(4), pp. 395–421.

Slemrod, J. and Kopczuk, W., 2002. The optimal elasticity of taxable income. *Journal of Public Economics*, 84(1), pp. 91–112.

Slemrod, J., 2019. Tax compliance and enforcement. *Journal of Economic Literature*, 57(4), pp. 904–954.

Smith, M., Yagan, D., Zidar, O. and Zwick, E., 2019. Capitalists in the twenty-first century. *Quarterly Journal of Economics*, 134(4), pp. 1675–1745.

de Soto, H., 2000. *The Mystery of Capital*. Basic Books.

Straub, L. and Werning, I., 2020. Positive long-run capital taxation: Chamley-Judd revisited. *American Economic Review*, 110(1), pp. 86–119.

U.S. Department of the Treasury, 2026. *Financial Report of the United States Government, Fiscal Year 2025*. Notes to the financial statements, Note 12, Federal debt and interest payable. Washington, DC: Bureau of the Fiscal Service.

World Bank, n.d. Market capitalization of listed domestic companies (current US\$), United States. World Development Indicators, series CM.MKT.LCAP.CD.

**Legal authorities.** Corporate Transparency Act, 31 U.S.C. §5336; Financial Crimes Enforcement Network, interim final rule of March 26, 2025, and final rule published in the Federal Register on August 14, 2026 (FR Doc. 2026-16576), on beneficial ownership information reporting; Internal Revenue Code, 26 U.S.C. §11(b), on the corporate income tax rate, §1, on individual income tax rates, §199A, on the deduction for qualified business income, §§856 and 857, on real estate investment trusts, §§985 and 988, on the functional currency and transactions in other currencies, §1361, on eligibility to be an S corporation, and §7704, on publicly traded partnerships.

[^1]: For commercial real property, the title-independent share should not be read as "rent collected regardless of title" in a literal sense. Rather, it is the expected value that can be sustained through possession, repeated interaction, or other non-registry mechanisms. For highly title-dependent property claims, this share may be small, because lease enforcement, eviction, refinancing, and resale depend heavily on legally verifiable ownership.

[^2]: For equity claims, legally verifiable ownership matters not only for dividends and saleability but also for the integrity of the residual fraction itself. Without reliable registration or cap-table verification, investors face the risk of hidden dilution, undisclosed senior or competing claims, or uncertain ownership percentages. In the model, these risks reduce the value of non-covered form through a lower realization rate $\Gamma_N(q)$.
