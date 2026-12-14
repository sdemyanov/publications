# Supplementary Appendix

**Taxing Wealth Without Filing: From Self-Reporting to Participation**

Sergey Demyanov · December 2026

This supplement accompanies the paper *Taxing Wealth Without Filing: From Self-Reporting to Participation*. It is posted at <https://github.com/sdemyanov/publications/tree/main/taxing-wealth-without-filing>. Section S1 records implementation conventions for the registered tax base. Section S2 analyzes the claim-by-claim (non-consolidated) design across legal layers and establishes the restricted neutrality property P6. Section S3 collects remarks and implementation detail for the model, the collection rules, the evidence section, and Appendix B of the paper, including text moved out of the paper when it was shortened. Section S4 lists the six properties around which earlier versions organized the results and compares the design with existing approaches. Section S5 gives a stylized simulation of the participation margin. Section S6 computes how much of the value of private firms a register would carry under open-refusal assessment, which bears on the choice to keep the income tax of partnerships and S corporations and credit it, estimates what they would owe after the credit of Section 2 of the paper, and works out what the tax takes from the proceeds of a venture financing round.

Labels that begin with S (Definitions S0–S16, Propositions S1–S8, Corollaries S1–S3, Tables S1–S11) are defined here. All other section, definition, proposition, theorem, and corollary numbers refer to the paper.

Two terms are longer here than in the paper. The paper's *direct base* (Definition 1) appears here as the "benchmark direct base" or "direct $\tau$-base," and the paper's *attached senior claim* as an "attached senior covered non-nominal claim" (Definition S2). "The benchmark" and "the architecture" both refer to the paper's design.

# S1. Implementation Conventions for the Registered Tax Base

The main theorems require only that some claims are held in qualifying registers, admit third-party-verifiable valuation, and can be taxed through recorded-tax-unit or intermediary remittance. Section 3.1 of the paper and Section S3.3 establish that these conditions suffice for collection without a return; this section records one streamlined implementation showing that they can be maintained continuously under common organizational events.

## S1.1 Definitions

**Definition S0 (Recognized value).** Recognized value means the current value mechanically recorded by a qualifying register or designated intermediary: assessed value under open-refusal assessment or market price for registered claims with third-party price discovery (whether covered or nominal), and par value for bank balances and other deposit balances. Unregistered assets and other positions without such a recorded value have no recognized value. Recognized value does not by itself determine whether a claim lies inside the direct $\tau$-base.

**Definition S1 (Tax unit).** The tax unit is an individual or family unit as defined by statute. Each covered claim carries a tax-unit identifier.

**Definition S2 (Attached senior covered non-nominal claim).** A claim is attached senior if the same or directly linked register records it as a legally senior non-nominal claim on covered claim $c$ or on a specified collateral pool containing $c$, and records its current assessed value.

**Definition S3 (Directly linked registers).** Two registers are directly linked if statutory or machine-readable registry links allow the collecting registry or intermediary to verify, without taxpayer input, the identity, priority, and current assessed value of an attached senior covered non-nominal claim at assessment time.

**Definition S4 (Family unit).** Persons related by marriage, direct lineal descent, or legal adoption.

**Definition S5 (Control).** Let $G$ be any set of family units or the government. $G$ controls entity $E$ at level 0 if aggregate owner shares held directly by $G$ constitute a majority. $G$ controls $E$ at level $k$ if aggregate shares held by $G$ and by all entities controlled by $G$ at levels 0 through $k - 1$ constitute a majority. Two entities are under common control if a single group controls both. Common control is register-verifiable: owner shares are recorded by name, family units are recognized by government records, and the candidate control group for any pair of entities is the set of family units holding owner shares in both — determinable from registry data without taxpayer input.

**Definition S6 (Qualifying register).** A qualifying register is a state-recognized registry, bank, custodian, exchange, or other designated intermediary that records, for each claim registered in it, the tax-unit identifier and the current recognized value (Definition S0), and that can execute or facilitate collection.

**Definition S7 (Zero-net-value transfer).** For purposes of conduit treatment, a zero-net-value transfer is a claim-linked transaction or event recorded by a qualifying register or designated intermediary in which, at the relevant assessment date, the total recognized value (Definition S0) received by an entity — in registered claims and tagged transaction consideration — equals the total recognized value given up by that entity — in registered claims and tagged transaction consideration. In the baseline safe harbor, zero-net-value transfers include: (1) equal-value exchanges of registered claims, in which the total recognized value of registered claims received equals the total recognized value of registered claims surrendered; (2) purchases or sales of registered claims through the entity's restricted accounts, where the debited or credited payment is recorded by the qualifying register or designated intermediary as tagged transaction consideration for that claim; (3) redemptions, liquidations, extinguishments, or insurance recoveries of registered claims, where the credited proceeds are mechanically tagged to the affected claim; and (4) owner contributions, in-kind distributions, and other non-valuation organizational transfers of registered claims, including transfers between entities under common control or between an entity and a member of its control group, where the transfer is recorded at the claim's current recognized value and does not involve untagged consideration. Ordinary cash or other fixed nominal claims count under this definition only when the payment-tagging system records them as tagged transaction consideration or tagged proceeds under clauses (2) or (3). Untagged cash, unregistered assets, or other untagged consideration are not zero-net-value transfers.

**Definition S8 (Tagged claim distribution).** For purposes of conduit treatment, a tagged claim distribution is a payment credited to an entity's restricted account that: (a) is mechanically identified by a qualifying register or designated intermediary as a cash distribution on a registered financial claim already held by that entity; and (b) carries a payment tag linking the payment to that claim and to a standardized distribution type. In the baseline safe harbor, tagged claim distributions include dividends on equity claims, coupons or interest on registered debt claims, and other intermediary-recorded cash distributions on held registered financial claims. Contract-based use payments — including rent, lease payments, license fees, securities-lending fees, and analogous payments for the temporary use of a titled or financial claim — are not treated as tagged claim distributions in the baseline safe harbor.

**Definition S9 (Covered registered claim).** Fix an assessment date. A registered claim $c$ is covered at level 0 if $c$ lies inside the statutory $\tau$ base. A registered claim $c$ is covered at level $k + 1$ if: (a) $c$ is the registered residual claim of an entity that qualifies as a pure holding conduit (Definition S11); and (b) all restricted accounts linked to that entity may receive only: (i) zero-net-value transfers involving registered claims, provided that every non-nominal claim involved is covered at a level no greater than $k$; and (ii) tagged claim distributions from registered financial claims already held by the entity, provided that every non-nominal claim involved is covered at a level no greater than $k$. A registered claim is a covered registered claim if it is covered at some finite level. Conduit ownership chains must be finite and acyclic. Coverage at higher conduit levels is a chain-recognition device for identifying claims within conduit chains; it does not override conduit disregard, under which each pure holding conduit's own residual claim is excluded from the direct $\tau$-base.

**Definition S10 (Independent non-qualifying inflow).** An independent non-qualifying inflow is any inflow to an entity's restricted accounts that is neither (i) a zero-net-value transfer nor (ii) a tagged claim distribution from a registered financial claim already held by the entity. Receipt of an independent non-qualifying inflow is inconsistent with pure holding conduit status.

**Definition S11 (Pure holding conduit).** A registered entity is a pure holding conduit if, by election at registration, all bank, custody, and settlement accounts linked to the entity are restricted accounts and may receive only (i) zero-net-value transfers and (ii) tagged claim distributions from registered financial claims already held. Any independent non-qualifying inflow is prohibited.

**Remark (Conduit boundary).** Definitions S7–S11 define a baseline safe harbor for the clean passive-holding domain: claim-linked exchanges, realizations, and intermediary-recorded distributions on registered financial claims that a qualifying register or designated intermediary can verify mechanically from claim-level tags alone. Contract-based use payments — such as rent, lease payments, license fees, securities-lending fees, or analogous payments for the temporary use of a titled or financial claim — are outside this safe harbor because the distinction between a pure use payment and a bundled service, collateral-management, or other contractual arrangement turns on contract content and cannot be determined mechanically from claim-level tags alone. The non-deduction argument in Section S2 does not depend on bringing such payments within the safe harbor.

**Definition S12 (Site-right real-property claim).** Under the site-right convention, the covered real-property claim is the recorded parcel or analogous land interest together with the appurtenant rights that run with that land interest, delivered in vacant-possession and cleared-site condition (Definition S14). Buildings, structures, fixtures, and other owner-installed improvements located on the site are excluded unless the applicable legal regime gives them independent covered title.

**Definition S13 (Residual improvement right).** Under the site-right convention, buildings, structures, fixtures, and other owner-installed improvements located on covered real property remain residual rights of the recorded holder unless separately covered by statute. Upon transfer or enforcement of the site-right claim, the recorded holder may, at the holder's own expense and subject to ordinary law, retain, remove, demolish, relocate, or separately sell such improvements during the statutory response or settlement window.

**Definition S14 (Cleared-site condition).** A parcel is delivered in cleared-site condition if the recorded holder delivers vacant possession of the site-right claim, removes or demolishes any improvements not separately conveyed, removes demolition debris and hazardous materials generated by that election, and leaves the site in transferable condition under ordinary law, except as otherwise agreed.

## S1.2 Collection Mapping

Table: Table S1. Collection method by claim class

| Claim class | Inside $\tau$ base? | Collection method |
|:----------------------|:------------------|:--------------------------------------------------|
| Listed equity of corporations subject to the corporate income tax | Yes | Automatic dilution |
| Unlisted equity of corporations subject to the corporate income tax | Yes | Issuer-level cash remittance; cap-table-attached charge on delinquency |
| Interests in partnerships and S corporations; shares of listed real estate investment trusts and publicly traded partnerships | Yes | $\tau$ on the value of the equity (an exchange price or an open-refusal value), with the income tax that the owners pay on the profit of the business credited; the business pays the shortfall (Section 2 of the paper); real property these firms hold is taxed as registered real property |
| A business that an individual carries on without an entity | Yes, but not covered: no register records it | Nothing beyond the owner's income tax until the business is placed in an entity, whose equity is then a registered claim (Section 2 of the paper); its real property is taxed as registered real property |
| Registered real property | Yes | $\tau$ on assessed value, with the existing property tax on the parcel credited; the owner owes the shortfall (Section 2 of the paper); title-attached enforcement |
| Other independently registered non-nominal property rights, including claims indexed to prices, claims fixed in another currency, registered intellectual property, and titled movable property | Yes | Assessed-value charge, less any existing annual tax on the value of the same right (Section 2 of the paper); claim-attached enforcement |
| Pure holding conduit | No (entity residual disregarded) | Underlying registered claims treated in ordinary form (covered non-nominal claims bear $\tau$; registered nominal financial claims remain outside the direct $\tau$-base) |
| Unregistered assets | Not covered | Outside automatic tax base |
| Claims fixed in dollars (fixed nominal claims) | No | Outside direct base; inflation leg in the incidence interpretation of Section 2 of the paper |

*Settlement window and delinquency enforcement.* For covered registered claims without immediate payment rails, annual liability is recorded automatically as a claim-attached charge at assessment. The recorded holder or designated intermediary has a statutory settlement window to satisfy the charge through approved payment channels. During delinquency, the claim remains covered but cannot be transferred, refinanced, recapitalized, or deregistered free of the charge. If liability remains unpaid beyond the statutory window, the registry or designated intermediary initiates asset-class-specific claim-level enforcement. Enforcement may include withholding from linked cash flows, blocked transfer or deregistration, partial sale or dilution where legally feasible, or registry-supervised sale sufficient to satisfy unpaid liability and enforcement costs. Forced sale is therefore a backstop for delinquency, not the primary valuation mechanism. Asset-class-specific delinquency procedures, notice periods, and judicial review are determined by ordinary law; the paper's claim is only that persistent delinquency can be converted into claim-level enforcement without reverting to taxpayer self-assessment. Nothing in these enforcement conventions assumes tax super-priority; any attached charge takes whatever priority ordinary law assigns it.

## S1.3 Continuity Under Organizational Events

*Continuity of attached liability.* Any unpaid assessed-value charge remains attached to the registered claim as the claim changes legal form or organizational container. Reclassification, delisting, merger, inheritance, recapitalization, refinancing, transfer, or deregistration do not extinguish the attached liability.

*Reclassification between listed and private status.* Tax liability remains continuous. While listed, equity is taxed through dilution. Once private, the same equity remains inside the registered tax base but is collected through issuer-level cash remittance.

*Delisting.* Floating shares are converted into registered private equity claims. The most recent market-based assessed value remains in force until replaced by an open-refusal assessed value for private equity.

*Merger and acquisition.* The consideration is valued at applicable assessed values. The transaction does not remove value from the registered tax base unless claims are lawfully deregistered.

*Death and inheritance.* Registered claims may be transferred through the registry to heirs at assessed values. No stepped-up basis, no forced liquidation.

*Personal insolvency.* Non-exempt covered registered claims are sold or transferred according to ordinary legal priority. Any unpaid charge transfers with the claim. The acquiring holder becomes the new recorded tax unit.

## S1.4 Boundary Conventions

*Deregistration.* A covered registered claim may be removed from the registered tax base only upon lawful deregistration, extinguishment, transfer, or legal conversion into a non-covered form recognized by the applicable legal regime, and only after settlement of all outstanding attached tax liability. The paper does not impose a general failed-bid or zero-price-offer prerequisite for deregistration. Where the claim form itself requires registration, exit while preserving the same claim form is unavailable. Involuntary destruction or expiration of the underlying asset constitutes extinguishment. Any outstanding attached tax liability is satisfied from insurance proceeds, liquidation distributions, or other recovery to the extent provided by ordinary priority rules.

*Common-control transfers.* Transfers between entities under common control (Definition S5) are treated as zero-net-value transfers and do not constitute bids, open offers, or counted sales for valuation purposes. Zero-net-value is enforced by compensating share issuance: when entity $X$ transfers value to entity $Y$ under common control, entity $Y$ issues owner shares to entity $X$ equal in recognized value (Definition S0) to the value transferred. Ownership between commonly controlled entities must form a directed acyclic graph; if compensating share issuance would complete a cycle, the cycle is netted.

*Open-market repurchases by listed firms.* Listed firms may repurchase their own shares only through the open market. Direct purchases from registered controlling owners or their affiliates are not treated as ordinary market transactions for valuation purposes.

*Ordinary exchanges of equal value.* Ordinary arm's-length exchanges of registered claims at assessed values do not create additional tax liability beyond the ongoing holding tax. The architecture is a tax on holding registered claims, not a transaction tax on swapping claims of equal assessed value.

*Independent covered title and mere ownership evidence.* An asset counts as separately covered only if it carries independent covered title in the sense of Definition S15. Mere possession, invoices, internal fixed-asset schedules, insurance records, or ordinary evidentiary protection against theft do not by themselves create a separate covered claim.

*Real property under the site-right convention.* During the response period to a qualified site bid, and during any statutory settlement or enforcement period after a claim-attached charge has been recorded against the site-right claim, the recorded holder retains control over residual improvement rights (Definition S13) and may remove, demolish, relocate, or separately sell improvements at the holder's own expense, subject to ordinary law and the obligation to deliver the parcel in cleared-site condition (Definition S14). Such acts do not impair the covered claim, because the covered claim is the site-right claim rather than the improved parcel.

*Transition for existing mortgages.* Section 7.1 of the paper sketches a transition for mortgages taken out before the reform was announced: the increase in property tax applies in proportion to the owner's equity under the original amortization schedule, new borrowing, refinancing, and early repayment leave the relief unchanged, and the general rule applies once the relief ends. Because the relief ends on sale, it gives owners a temporary incentive not to sell (a lock-in effect). This is the cost of keeping the rule transitional.

*Derivative contracts.* Section 2 of the paper leaves derivative contracts out of the base. For a derivative written on a covered share, the share itself stays on the issuer's register and bears the tax, so the contract changes who bears the tax and not how much is collected (Section 3.1 of the paper). The treatment of derivatives whose underlying assets lie outside the covered base raises a separate replication problem that the paper leaves open.

*Claims not fixed in dollars.* A registered claim that is not fixed in dollars is in the base and bears $\tau$, subject to the exclusions in Section 2 of the paper. Two kinds matter. The first is a claim indexed to prices, such as a Treasury inflation-protected security; \$2.1 trillion of these were outstanding at the end of fiscal year 2025 (U.S. Department of the Treasury 2026). Left outside the base, it would be the one asset that the tax does not reach, that inflation does not erode, and that carries no default risk. Inside the base, a new issue must offer a yield higher by $\tau$, which the tax returns to the Treasury, and holders of existing issues bear a one-time fall in price, as holders of other covered claims do (Section 7.1). The second is a claim fixed in another currency. The statute recognizes one currency, as the income tax does: the dollar is the taxpayer's functional currency, and a position in another currency is property on which gain or loss is computed (26 U.S.C. §§985 and 988). A bond or deposit in another currency that a U.S. register records is therefore in the base, whatever the inflation of its own currency. Held in a foreign register, it is in non-covered form, like any other claim recorded there (Section 4).

## S1.5 Business Forms, Residence, and Foreign Companies (Sections 2 and 7.2)

The base contains the equity of every domestic business. For a corporation that pays the corporate income tax, the tax replaces it. A business taxed through its owners keeps its income tax, which is credited, and owes the shortfall (Section 2 of the paper). Section 7.2 of the paper summarizes the legal limits on the choice between the two treatments and the treatment of listed pass-through entities. The two paragraphs below give them in full.

The line between the two treatments is whether a firm pays the corporate income tax, and a firm has some choice over that. The minimum limits what that choice is worth. At a given assessed value, a business taxed through its owners owes at least what a corporation would owe, so a pass-through form does not by itself avoid the value tax. The incentive can also run in the opposite direction. A profitable business that retains its earnings may prefer C-corporation status when the tax on its assessed value falls below the income tax its owners would otherwise pay. Underassessment strengthens this incentive, although shareholders remain liable for income tax on dividends. The law limits the pass-through forms as well. An S corporation may have no more than 100 shareholders, who must be individuals or certain trusts and estates, and one class of stock (26 U.S.C. §1361). A partnership whose interests are publicly traded is taxed as a corporation unless at least 90 percent of its income is passive or from natural resources (26 U.S.C. §7704). A real estate investment trust must keep at least 75 percent of its assets in real estate, cash, and government securities, earn at least 75 percent of its gross income from rents, mortgage interest, and similar sources, and distribute at least 90 percent of its taxable income (26 U.S.C. §§856 and 857). Outside these cases, a company that wants public trading or a wide set of investors is a corporation, and the tax replaces its corporate income tax.

Listed real estate investment trusts and publicly traded partnerships have a market price and pay no corporate income tax, so for them the tax replaces nothing. Two objections to taxing them were considered. First, a tax on their shares would be added to the tax their owners pay on distributions, at rates of up to 29.6 percent, against a top rate of 20 percent on the dividends of a corporation (26 U.S.C. §§1 and 199A). The credit of Section 2 of the paper answers it: the income tax of the owners counts toward the tax, and the trust or partnership pays only the shortfall below $\tau$ on its market value. Second, a real estate investment trust consists of real property that already bears $\tau$ as real property (Section 2 of the paper), so the charge taxes the same buildings a second time. That objection would justify an exception only if the same buildings held through a private partnership bore the tax once. They do not: once the equity of the partnership has a value on the register, it pays the difference as well. Leaving the listed forms out would favor them over the unlisted, and the design makes no exception. The second layer is the one a corporation with real property bears (Proposition S1), and owners who do not need the entity can hold the property directly, as a group drops a layer it does not need (see *Groups of corporations* below). No credit is given against the tax on the equity for the tax paid on the property (Proposition S3): with a credit, a firm could buy real property with borrowed money and cancel the charge on its own value, and the credit would weigh most where the register understates that value (Section S6). The two groups are 3.6 percent of listed value. A tax of 2.5 percent on their shares would collect about \$0.03 trillion a year; with the credit they pay that amount less the income tax of their owners, and Table 2 of the paper does not count it.

*Which businesses are domestic.* The base contains businesses that the income tax treats as domestic. A corporation or a partnership is domestic if it is created or organized in the United States or under the law of the United States or of a State (26 U.S.C. §7701(a)(4)). A foreign corporation that acquires substantially all the properties of a domestic corporation is treated as domestic as well if the former shareholders hold 80 percent or more of it and its group has no substantial business activities in the country where it is organized (26 U.S.C. §7874). The design takes these rules as they are. When a parent moves its registration and neither rule keeps it domestic, the former U.S. parent is still a U.S. corporation. Its shares leave the exchange and remain in the base as the equity of an unlisted corporation, at the last market-based value until an open-refusal value replaces it (Section S1.3). What leaves the base is the value that the group can place outside its U.S. corporations.

*Foreign companies with a business in the United States.* Under current law a foreign corporation that carries on a business in the United States without a U.S. corporation pays the corporate income tax on the income connected with that business and files a return for it (26 U.S.C. §882). Such a branch has no shares and no register, so the tax on value cannot be collected from it. If the tax on profit stayed for branches, a firm could choose between the two taxes by choosing its form, and a growing firm would choose the branch: the tax on value takes 38 percent of the profit of a firm that grows by 3 percent a year, and the tax on profit takes 21 percent (Section 7.2 of the paper). The design therefore adds one rule. A foreign company may carry on a business in the United States only through a U.S. corporation. What counts as carrying on a business is what current law counts. The rule does not reach a foreign firm that sells into the United States without a business there; Section 9 of the paper notes this limit.

*Who collects the minimum on real property.* Section 2 of the paper taxes each parcel at $\tau$ and credits the existing property tax, which sets a minimum of $\tau$ on what the parcel pays. A state or locality can raise its own rate up to the minimum at no cost to its owners, who pay $\tau$ in either case. The federal estate tax allowed a credit of this kind for state death taxes from 1924 until the tax act of 2001 repealed it, and every state levied a tax up to the amount of the credit (Michael 2009). The minimum is therefore best read as a local property tax of at least $\tau$, whose revenue stays where the property tax goes today. In the United States a federal tax on real property is a direct tax and would have to be apportioned among the states by population (U.S. Const. art. I, §2, cl. 3, and §9, cl. 4). One implementation leaves collection and revenue with participating states and localities, and Congress encourages adoption through a voluntary grant, within the limits on conditions attached to federal funds (*South Dakota v. Dole*, 483 U.S. 203 (1987); *National Federation of Independent Business v. Sebelius*, 567 U.S. 519 (2012)). A state may decline.

A second implementation brings the equivalent of that revenue into the federal budget. Congress lowers its grants to each state by the amount the minimum would raise there, whether or not the state adopts it. A state that adopts the minimum recovers the amount from its own property owners, and the federal budget keeps what it no longer pays. Federal grants to state and local governments were \$1.19 trillion in fiscal year 2022 and \$1.08 trillion in fiscal year 2023, of which Medicaid was \$0.62 trillion (Levin and Leubsdorf 2025); the minimum raises \$0.63 trillion (Section 7.1 of the paper). With this implementation the whole addition to revenue can lower federal taxes. The individual income tax gives the scale: its federal receipts were \$2.63 trillion in fiscal year 2022 (Congressional Budget Office 2023). Replacing the corporate income tax adds \$0.40 to \$0.56 trillion a year, 15 to 21 percent of those receipts (Section 7.2 of the paper). With the \$109 billion top-up in the 80 percent starting scenario of Section S6.8, that is \$0.51 to \$0.67 trillion, or 19 to 25 percent of receipts. Including \$625 billion in reduced grants gives \$1.14 to \$1.29 trillion, or 43 to 49 percent. These figures give the aggregate size of a tax reduction that the revenue could finance; its distribution across households would depend on how Congress changed the rate schedule, deductions, and credits. Four limits apply to the reduction in grants. Grants other than Medicaid were \$0.47 trillion in 2023, so the reduction reaches the federal share of Medicaid. Most federal grants go to state governments, while property taxes are mostly local, so a state would have to pass the change on to its localities. The minimum raises most where property is dear and local rates are low, and grants are distributed on other grounds, so in some states the reduction could exceed the grants; this has not been computed. And the legal footing is untested. Under the anti-commandeering cases Congress may not compel a state to enact or administer a federal program (*New York v. United States*, 505 U.S. 144 (1992); *Printz v. United States*, 521 U.S. 898 (1997)), so an order to levy the tax is not available. A reduction that applies whether or not a state adopts the minimum sets no condition on the state, but a court could weigh its size as it weighed the threat to existing Medicaid funds in *National Federation of Independent Business v. Sebelius*.

*Groups of corporations.* The layered burden extends to corporate groups. A parent that runs a business and holds an operating subsidiary bears $\tau$ on its own equity and on the subsidiary's. The income tax does not impose this second layer today on a group that files a consolidated return (26 U.S.C. §§243 and 1504). The design imposes it by intent. The additional charge gives corporate groups an incentive to retain only those layers whose organizational benefits justify their cost: a group can merge a subsidiary into its parent, or move the parent's own business into a subsidiary so that the parent is a pure holding conduit. Chains of entities, a common means of obscuring who owns what, become costly to maintain. Where a subsidiary has other owners and cannot be merged, the second layer on the parent's stake remains as a cost.

*Pass-through income.* Owners reported \$1.02 trillion of net income from partnerships and S corporations in 2022 (Parisi 2024), and it stays in the income tax base. The equity of such a firm is in the base of the value tax, and the income tax on that income is the credit: where the register carries a value for the equity, the firm owes the shortfall (Section 2 of the paper).

*Sales into the United States without a business there.* The design does not reach sales into the United States by a firm that has no business there. A tax apportioned by the share of sales would need a number that the firm reports. A fee at the border, withheld by the payer's bank, would not, but it is a separate instrument outside this paper.

# S2. Non-Consolidation, Design Principles, and Register-Verifiable Refinements

This section develops the claim-by-claim design summarized in Section 2 of the paper and establishes restricted neutrality, the property labeled P6 in Section S4. Its results are stated for the tax at the statutory rate, before any credit. The credits of Section 2 of the paper are for an existing tax on the same asset, an annual tax on its value such as the property tax on a parcel, and the owners' income tax on the profit of a business; they are not the credit for lower-layer $\tau$ that Proposition S3 rejects.

**Proposition S1 (Layering non-neutrality).** If an underlying cash-flow stream is held through $m$ legally distinct registered covered claims with positive assessed values $v_0, \ldots, v_m$, benchmark liability is $T_m(\tau) = \tau \sum_{j=0}^{m} v_j$. Under direct ownership, liability is $T_0(\tau) = \tau v_0$. Hence $T_m(\tau) \ge T_0(\tau)$, with strict inequality whenever some upper-layer claim has positive assessed value. $\square$

*Scope.* The sum is taken at given assessed values. A change in the design changes those values through capitalization: a charge on an asset that a corporation holds lowers the value of its equity and the tax collected on it (Section 7.2 of the paper).

*Interpretation.* The benchmark applies a uniform statutory rate $\tau$ to each independently covered claim, regardless of who holds it. Within the benchmark claim-based tax object, entity equity and a separately titled asset held inside the entity are distinct covered claims: entity equity prices the residual claim on the entity's total value; the asset's separate covered title prices the formalized right to sell, pledge, or enforce priority over that specific asset vis-à-vis unrelated third parties. The additional $\tau$ on a separately titled asset inside an entity is therefore not redundant within the benchmark, though it remains a layered burden relative to a consolidated net-worth benchmark.

Proposition S1 concerns only situations in which more than one layer remains an independently covered claim (Definition S15). Lower-layer assets or rights that lack independent covered title — such as non-titled equipment, inventory and other non-titled operating assets, or owner-installed improvements without separate title — do not by themselves create additional covered layers.

**Definition S15 (Independent covered title).** Fix entity $E$ and a lower-layer asset or right $a$ held by $E$. Asset or right $a$ has independent covered title if an unrelated buyer, tenant, lender, licensee, court, or insolvency administrator must look to a distinct authoritative title state, cap-table entry, or analogous registry state — separate from the record of $E$'s residual equity — to determine the holder of $a$ or the priority of claims on $a$. Mere possession, internal bookkeeping, invoices, insurance records, or ordinary evidentiary protection against theft, conversion, or dispossession do not constitute independent covered title. For real property, the relevant lower-layer covered claim is the registry-defined real-property interest under the implementation convention used; owner-installed improvements do not have independent covered title by default unless the applicable legal regime separately titles them.

The next result isolates the comparison between the two single-layer alternatives for an asset that could either be held directly as a covered title claim or deployed productively inside a covered entity. It does not treat separate covered registration of the asset inside the entity, which remains the residual layered case governed by Proposition S1.

**Proposition S2 (Conditional base preservation under productive deployment).** Consider an asset $a$ and an operating entity $E$ whose residual equity claim is covered. Let $A_a$ denote the asset's current assessed value under the best available single-layer covered title arrangement outside the entity, whether through direct ownership by the current owner or transfer to another direct holder. Let $M_a$ denote the asset's incremental contribution to the current assessed residual equity value of $E$ when the asset is used productively inside $E$. Suppose:

(i) *Single-layer alternatives.* The relevant alternatives for the owner are: (a) the best available single-layer covered title arrangement represented by $A_a$; and (b) productive deployment inside $E$, with the asset's value represented through covered residual equity, yielding incremental assessed value $M_a$.

(ii) *Comparability / full capitalization.* $A_a$ and $M_a$ are measured in comparable current assessed-value units; in particular, the asset's productive contribution is fully capitalized into covered residual equity.

(iii) *Productive deployment is chosen.* The owner chooses productive deployment inside $E$ over the best available single-layer covered alternative represented by $A_a$.

(iv) *No independent covered title.* The lower-layer asset or right lacks independent covered title (Definition S15): it is not, and does not remain, an independently covered claim in any qualifying register separate from $E$'s residual equity claim.

Condition (iv) is a legal-status restriction, not a discretionary deregistration choice. It holds when the lower-layer asset or right does not persist as a stand-alone title-bearing claim vis-à-vis unrelated third parties. For real property, the relevant lower-layer covered claim is the registry-defined real-property interest under the implementation convention used; owner-installed buildings, structures, fixtures, and other improvements do not satisfy separate covered status by default unless the applicable legal regime gives them independent covered title.

Then

$$M_a \ge A_a .$$

Hence, relative to the single-$\tau$ direct-ownership baseline, the absence of separate asset-level participation does not reduce the underlying covered value represented in the benchmark direct base, and no additional asset-level $\tau$ layer arises.

*Proof.* By (ii), $A_a$ and $M_a$ are comparable current assessed-value representations of the two single-layer alternatives identified in (i). Since (iii) states that productive deployment is weakly preferred to the best available single-layer covered title arrangement, revealed preference implies $M_a \ge A_a$. By (iv), the asset does not enter the direct base as a separate covered claim, so no additional asset-level $\tau$ layer is assessed. The asset's represented covered value appears only through covered residual equity, at level $M_a \ge A_a$. $\square$

**Remark (Residual layering under maintained separate covered title).** If the owner maintains separate covered title inside the entity — whether by organizational choice or because the claim form requires registration — Proposition S1 applies: both the entity equity and the separately titled asset bear $\tau$. The resulting total liability reflects the maintenance of two independently covered claims. The additional charge gives the owner an incentive to retain that structure only where its benefits — separate mortgageability, saleability, and priority — justify the cost.

**Remark (Outside-entity redeployment).** If the asset is not productively deployed inside $E$, covered value may still be preserved through transfer to a direct holder under single-$\tau$ coverage. This requires additional resale and participation assumptions — such as a buyer willing to hold the asset in covered form — and is therefore not part of Proposition S2's formal statement. The proposition isolates the productive-deployment case; resale-based preservation is a separate conditional mechanism.

*Interpretation.* Proposition S1 establishes that entities maintaining independently covered claims alongside entity equity bear $\tau$ on each. Proposition S2 shows that this additional charge need not arise for productive assets whose value is primarily realized through a covered residual equity claim rather than through separate title monetization. The scope of the additional $\tau$ is therefore concentrated on claim classes and organizational forms that maintain separate covered title alongside entity equity — most clearly recorded real-property interests, subsidiary or portfolio equity stakes, registered patent or trademark rights, and other separately titled claims. This proposition does not claim that financing or organizational-form choices are undistorted; it identifies a condition under which productive deployment preserves covered value while avoiding an additional asset-level $\tau$.

Under the site-right convention for real property, a building on owned land does not by itself create an additional covered lower-layer claim. The covered real-property claim is the parcel/site right. Buildings and other owner-installed improvements are residual improvement rights (Definition S13) unless separately covered.

**Proposition S3 (Benchmark implications of holder neutrality and own-versus-rent/license neutrality).** The benchmark rests on two principles: (i) claim-level holder neutrality — a covered claim bears the same $\tau$ regardless of holder identity or legal form; and (ii) own-versus-rent/license neutrality of the title charge — the tax on the underlying title is independent of whether the operating firm owns or leases the asset. For passive holdings of covered financial claims without a use market — such as subsidiary or portfolio equity — conduit disregard removes the residual layer of a pure holding conduit directly. Any rule that neutralizes lower-layer covered claims based on organizational context departs from the benchmark. Two alternatives are available:

(a) *Blanket exemption of entity-held lower-layer claims.* This creates a shelter margin wherever the equity of the entity is assessed below the value of the assets it holds, as for an unlisted entity whose register value lags or a pure holding conduit, whose equity is disregarded: titled assets move into such entities to avoid asset-level $\tau$, eroding the asset-level base. It also violates (i) by making a covered claim's $\tau$-liability depend on who holds it.

(b) *Credits or offsets against entity equity for lower-layer $\tau$ already paid.* Credits would require cross-register, entity-level reconciliation of an entity's creditable lower-layer covered claims against the issuer-level equity charge — a second-stage netting rule foreign to the claim-level benchmark. They would also make entity-equity liability depend on internal lower-layer claim composition rather than solely on residual entity value.

*Proof.* (a) If entity-held covered claims bear no asset-level $\tau$, an individual holding a covered claim can transfer it to an entity, reducing asset-level $\tau$-liability to zero while the claim's value is represented only through entity equity. Where the assessed value of that equity is below the value of the claim, the transfer lowers the total tax, and it removes the tax altogether when the entity is a pure holding conduit. The same covered claim bears $\tau$ when held by an individual but not when held inside an entity, violating (i). (b) Under a credit or offset rule, entity-equity liability becomes $\tau V_E - C(\tau, \text{lower-layer claims})$, where $C$ depends on the entity's creditable lower-layer covered claims and their current assessed values. Computing $C$ requires identifying those claims, aggregating them across registers, and reconciling them against the issuer-level equity charge. This is not local claim-by-claim assessment under the benchmark, but a second-stage entity-level netting rule. $\square$

**Remark (What own-versus-rent neutrality covers).** Principle (ii) says that the title claim stays taxed whether the user owns the asset or leases it. It does not make the total burden on all the entities involved equal. That total depends on whether the lessor's own equity is a covered claim: a lessor that is a corporation bears $\tau$ on its equity as well, and an individual lessor does not.

**Remark (A credit and borrowed funds).** A credit for taxes on assets held by a corporation would create an incentive to acquire such assets with borrowed funds. Debt already reduces the market value of corporate equity. A firm worth \$100 million that borrows \$100 million to acquire an already taxed property of equal value could eliminate its equity tax at unchanged prices, while the property continues to pay what it paid before the acquisition. Preventing this would require adjustments for corporate liabilities, reintroducing balance-sheet information into the assessment.

**Remark (A credit and mergers).** Under a full credit, the tax on a firm with equity value $V$ and separately taxed assets $A$ is $T = \tau \max(V, A)$. With additive values,

$$\max(V_1 + V_2,\; A_1 + A_2) \le \max(V_1, A_1) + \max(V_2, A_2),$$

with strict inequality when $A$ exceeds $V$ for one firm and falls short of it for the other. A full credit therefore creates a tax incentive to combine such firms, even in the absence of operating synergies.

**Remark (Conduit boundary).** The non-deduction argument relies only on the baseline safe harbor defined in Definitions S7–S11, which covers the clean passive-holding domain; contract-based use payments such as rent and license fees are outside it (see the remark on conduit boundary in Section S1.1).

**Remark (Co-ownership is not layering).** Shared ownership of a titled asset does not by itself create an additional covered layer. If multiple persons hold direct fractional title to the same covered asset, the registered fractional claims sum to the asset's value, so total direct liability on the asset remains $\tau$ times that value, allocated across owners. An additional layer arises only when owners interpose a separately covered entity whose residual equity is itself a distinct covered claim.

**Remark (Real property inside entities).** For real property, registry-defined title persists while the asset is held and cannot be dropped while preserving the same claim form (Section S1.4). Conditional on the entity holding real property directly, the separate title exists by legal necessity — the exclusion of others from the parcel is permanent and unconditional. But the decision to co-locate that titled asset inside the operating entity, rather than holding it at the individual level or in a separately taxed lessor structure, remains an organizational choice. The asset-level $\tau$ is therefore the carrying cost of a separately formalized covered claim whose co-location with operations is chosen, even though the claim form itself is mandatory.

**Remark (Allocative rationale for real property).** For most covered claim classes, the case for non-netting is a constrained-design argument: computational offsets would depart from the claim-level architecture. For real property — especially under the site-right convention — the case is stronger. Separately maintained title over a scarce site carries an independent allocative cost, since exclusive control forecloses alternative use by others. In that domain, pricing site title has an additional rationale akin to George's (1879) logic of taxing exclusive control over land. The present paper does not formalize that welfare argument, and no analogous first-best claim is made for other covered claim classes.

*Register-verifiable refinement: conduit disregard.* A registered entity may elect pure holding conduit status at registration (Definition S11). All accounts are restricted to qualifying inflows; any independent inflow is rejected by the intermediary. Every covered claim held by the conduit continues to bear $\tau$ in full; held registered nominal financial claims remain outside the direct $\tau$-base and, under the maintained incidence benchmark, bear the inflation leg. Only the conduit's own residual equity claim is disregarded, because the restricted-account condition confines conduit treatment to entities whose residual value is attributable only to held registered claims and their claim-linked proceeds, not to independent inflows or separately recognized operating activities. Inserting or removing a holding conduit is therefore within the neutrality domain of Proposition S4.

**Remark (Local netting within the direct base).** Separately from the layering question addressed in Proposition S3, the benchmark direct base defined in Definition 1 nets attached senior covered non-nominal claims visible in the same or linked register against the junior direct base: $[V_c - S_c]_+$ per claim. This prevents the same underlying non-nominal value from being counted twice within the direct $\tau$-base. Local netting is a mechanical consequence of the base definition, not a design choice about entity-level layering.

**Definition S16 (Local direct-base equivalence).** Two implementations of the same underlying real asset or cash-flow stream are local direct-base equivalent if, after conduit disregard, they generate the same vector $\{(V_c, S_c)\}_c$ of covered claim values and visible attached senior covered non-nominal claim values in the relevant same or linked registers at each date.

**Proposition S4 (Conditional neutrality on the local direct-base domain).** Under the flat benchmark rate $\tau$, and abstracting from person-specific exemptions, any two local direct-base-equivalent implementations generate the same total direct benchmark liability:

$$T^{proj} = \tau \sum_c [V_c - S_c]_+ .$$

Hence the benchmark is neutral over rearrangements that leave unchanged the vector of covered claim values. This includes relabeling holders, inserting or removing pure holding conduits, and reorganizations that preserve covered direct-base values. Non-neutrality arises when financing or organizational form changes that vector.

*Proof.* Immediate from the tax formula in Definition 1. $\square$

This is the theorem-level core of P6 and does not require $\pi = \tau$. Proposition S2 shows that the additional $\tau$ from maintaining separately covered claims inside entities does not arise for productive assets whose value is represented through covered residual equity rather than through separate covered title.

*Nominal/non-nominal boundary.* Fixed nominal claims are outside the covered-claim-value vector by design. Substitution from covered non-nominal to fixed nominal form therefore changes the vector and reduces direct $\tau$-liability. Under the maintained benchmark $\pi = \tau$, fixed nominal claims bear equivalent real-value erosion through inflation, so this substitution does not create differential effective burden. Without $\pi = \tau$, the nominal/non-nominal margin is a tax arbitrage channel. Asset-class neutrality across the full base — including fixed nominal claims — therefore depends on the maintained benchmark. The architecture of P6 is thus: the theorem-level core (Proposition S4) handles everything inside the non-nominal covered base; the $\pi = \tau$ condition handles the boundary between nominal and non-nominal.

*Synthesis.* Non-neutrality relative to a consolidated benchmark is concentrated on entities that co-locate independently covered claims alongside operations — most clearly recorded real-property interests, subsidiary or portfolio equity stakes, and registered patent or trademark rights. A second layer arises from co-location of title and operations, not from the use of titled assets as such. The tax on the underlying title is independent of whether the operating firm owns or leases the asset; for passive financial holdings, conduit disregard removes the conduit's own layer. Conduit disregard operates within this design: it removes only the conduit's own residual equity claim — every covered claim inside the conduit continues to bear $\tau$ in full, and held nominal claims remain outside the direct $\tau$-base.

**Remark (Two clean endpoints).** The architecture handles both extremes with a single layer. A pure holding conduit — whose entire value derives from held registered claims — has its own residual equity disregarded, because it adds no value of its own; total liability equals the sum of $\tau$ on each held covered claim, with held nominal claims remaining outside the direct $\tau$-base. A pure operating entity — whose value derives entirely from operations, with no independently covered lower-layer claims — pays $\tau$ only on its residual equity. Entities in between — co-locating independently covered claims alongside independent operating value — bear $\tau$ on each. This second layer follows from a structural choice, not from the use of titled assets as such: where passive separation is feasible, it need not arise.

# S3. Additional Remarks and Formal Statements

This section collects remarks and implementation detail that the paper states only in summary.

## S3.1 Title Dependence and the Participation Margin (Section 4)

*Outsider-facing title states.* This notion concerns outsider-facing title states, not bare possessory protection. An owner may retain ordinary evidentiary protection against theft, conversion, or simple dispossession without separate covered registration. The relevant margin for the paper is whether sale, lease, pledge, licensing, collection, or priority vis-à-vis unrelated third parties requires a distinct authoritative title state. For real property, the relevant lower-layer covered claim is the registry-defined real-property interest under the implementation convention used; owner-installed improvements do not enter the direct real-property claim unless separately covered.

*Title dependence in two claim classes.* For commercial real property, the title-independent share should not be read as "rent collected regardless of title" in a literal sense. Rather, it is the expected value that can be sustained through possession, repeated interaction, or other non-registry mechanisms. For highly title-dependent property claims, this share may be small, because lease enforcement, eviction, refinancing, and resale depend heavily on legally verifiable ownership. For equity claims, legally verifiable ownership matters not only for dividends and saleability but also for the integrity of the residual fraction itself. Without reliable registration or cap-table verification, investors face the risk of hidden dilution, undisclosed senior or competing claims, or uncertain ownership percentages. In the model, these risks reduce the value of non-covered form through a lower realization rate $\Gamma_N(q)$.

**Remark (Mechanical tax visibility).** Because formalization occurs in state-recognized registries that identify the legally relevant claimant and support third-party valuation, it mechanically creates tax-legible claims. Tax visibility is a direct consequence of the formalization decision analyzed in Section 5, not an additional empirical requirement.

**Remark (Technological substitutes and the enforcement gap).** The model is agnostic about the institutional source of the gap $\Gamma_R(q) - \Gamma_N(q)$. In reduced form, non-state verification technologies — including distributed ledgers, smart contracts, and reputation-based enforcement — may raise $\Gamma_N(q)$ by improving transferability, execution, or ledger transparency. To the extent they do so without comparably raising $\Gamma_R(q)$, the set of claims with a positive net participation advantage shrinks and the endogenous covered base contracts. At the same time, many outsider-facing states relevant to claim value — including inheritance, priority disputes, insolvency, reversal of fraudulent transfers, correction of erroneous entries, and restoration after loss of access — still typically depend on public adjudication and legal recognition. This limits the extent to which non-covered arrangements can replicate the full enforcement bundle supplied by state-recognized registries.

**Remark (Claim form, not use).** The relevant distinction for the paper's layering results is legal claim form, not whether the asset is used in production. A productive asset can still carry independent covered title — most clearly a recorded real-property interest used in operations — while an intangible can remain non-separately covered if it is embedded in the firm rather than separately registered. Classification therefore turns on whether the lower-layer asset or right remains an independently covered claim vis-à-vis unrelated third parties (Definition S15). Assets lacking independent covered title — such as non-titled equipment, inventory and other non-titled operating assets, embedded operational software, trade secrets, and, under the site-right convention for real property (Section S3.2), owner-installed buildings and improvements — do not create separate lower-layer covered claims by default. Inside entities, their value is represented only through residual entity equity; when directly held, they lie outside the direct automatic base unless separately covered. Assets that continue to carry separate outsider-facing title — such as recorded real-property interests, subsidiary shares, and registered patent or trademark rights — remain separately taxable absent conduit-disregard treatment.

**Remark (Participation margin differs by claim class).** The model's participation margin — whether to enter covered form — should be interpreted as entry into covered claim form, which differs by asset class. For listed equity, the claim is already inside heavy intermediary and registry infrastructure; the effective participation margin concerns holding structure and jurisdiction, not registration per se. For real property, title is often legally mandatory while the asset is held; the margin concerns claim form and use of titled structure. For private business, the margin concerns formal incorporation and cap-table formalization. For informal claims (handshake arrangements, purely relational agreements), no feasible covered form may exist, and the claims lie outside the benchmark. The model's binary participation decision should therefore be read as a reduced-form representation of these class-specific entry margins.

## S3.2 Valuation: Application Detail (Section 3.2)

The assessment system itself is specified in Demyanov (2026a, 2026b). This subsection records how the paper applies it, and states the site-right convention for real property, which is specific to this paper.

*Example.* Take a family company on the register at \$100 million. If the company has grown, the family raises the value by saying so and pays the tax on it. If the family thinks the company is worth less, it offers 5 percent of it, irrevocably and to anyone, at an \$80 million valuation; if nobody buys within the window, the register falls to \$80 million. If an outside investor thinks the company is worth more, she bids for 5 percent at a \$120 million valuation with the money in escrow; if the family refuses, the register rises to \$120 million and the family pays her the finder's charge on the extra \$20 million. At no point is anyone forced to sell.

Open-refusal assessment is a system with several parts, not a single rule. Table S2 lists the parts and where each is developed.

Table: Table S2. Open-refusal assessment: components and where they are developed

| Component | Role | Developed in |
|:-----------------|:----------------------------------------|:------------------------------------|
| Evidence and weights | Which recorded events move the register, and by how much | Demyanov (2026b), "The open-refusal mechanism"; why no other weights survive collusion: Demyanov (2026a), "The impossibility theorem and the unique evidence" |
| Finder's charge | Payment from the owner to a bidder whose refused bid raised the value, for as long as the higher value stands; it gives outsiders a reason to look for undervalued claims | Demyanov (2026b), "The open-refusal mechanism"; Demyanov (2026a), "The participation constraint and the finder's charge" |
| Disclosure floor | A short certified abstract of accounts for private companies above a size threshold, so that outsiders can form bids | Demyanov (2026b), "The open-refusal mechanism" |
| Several share classes | Conversion into a benchmark common-equity class; the conversion model is left open | Demyanov (2026b), "The open-refusal mechanism" |
| Settlement | Payment in cash, or in shares for listed issuers; an unpaid charge stays attached to the claim | Section 3.1 of the paper and Section S3.3. The deferral facility of Demyanov (2026b) is not used |
| Accuracy | Entry thresholds and errors after a single bid | Sections S6.1 and S6.2 |
| Open questions | The equilibrium of bidder entry; the conversion model | Demyanov (2026a, 2026b) |

**Remark (Accuracy and limits).** The two companion papers specify the institutional rules. Section S6 derives an independent calculation for one opportunity to bid. An outsider who bids too high may buy precisely when the owner knows the asset is worth less. A larger stake in dollars makes a given research cost smaller relative to value. It need not eliminate this informational disadvantage. Actual outcomes depend on the initial assessment, previous transactions, the block offered for and the information available to each side. Future work could measure the time between successive bids and compare assessments with subsequent sales of the same rights. The equilibrium of repeated bidder entry remains open.

The taxable value of the covered claim recorded for tax unit $u$ is the positive part of the gross assessed value minus the current assessed values of senior covered non-nominal claims attached to the same asset or registered collateral pool and visible in the same or linked register (Definition 1). Fixed nominal claims do not reduce the direct $\tau$-base.

*Equity of unlisted corporations.* Tax is assessed at the issuer level on the company's full residual equity value. The issuer-level assessed equity value equals the assessed per-share price of a standardized benchmark common-equity class multiplied by the total number of benchmark-share equivalents. For an issuer with several share classes, converting the other classes into benchmark-share equivalents takes a valuation model with stated assumptions (Demyanov 2026b, Section 3).

*Admissibility conditions.* A bid is qualified if it satisfies asset-class-specific admissibility conditions, including proof of funds or binding financing commitment, a standardized escrow deposit or bid bond, and irrevocability for the duration of the response period. Bids with side payments, off-registry consideration, or bundled governance rights, board seats, or liquidation terms beyond the benchmark class are not qualified.

*Scope.* A bid or open offer on a registered asset applies to that asset and its appurtenant rights as recorded in the registry. Other assets associated with the registered asset — whether unregistered or independently registered — are not conveyed unless separately agreed. The following do not constitute bids, open offers, or counted sales for valuation purposes: (i) transactions between entities under common control (Definition S5); (ii) transactions between an entity and any member of the control group that controls it, or their family units (Definition S4); and (iii) transactions in which both counterparties belong to the same control group or to the family units of members of the same control group. Related-party transfers excluded from valuation may nevertheless qualify as zero-net-value transfers under Definition S7 if recorded at current recognized value (Definition S0) and otherwise within the conduit safe harbor.

*Real property: the site-right convention.* For real property, the paper may be implemented under either an integrated-parcel convention, in which the covered claim is the improved parcel as recorded, or a site-right convention, in which the covered claim is the parcel/site right (Definition S12) and owner-installed improvements are excluded unless separately covered. Under the site-right convention, bids and open offers are for the parcel delivered in vacant-possession and cleared-site condition (Definition S14). The recorded holder may convey the parcel in cleared-site condition while retaining residual improvement rights (Definition S13), or enter a separate recorded agreement transferring some or all improvements; the price of any separate improvement transfer does not alter the assessed site value. A bid is a qualified site bid only if the site-price component is separately stated, unconditional, and supported by the asset-class-specific admissibility conditions. The automaticity results require only a third-party-verifiable assessed value; they do not require a unique real-property convention.

**Remark (Site-right interpretation for real property).** Under the site-right convention, real-property assessment is tied to the outsider-facing title value of the site-right claim rather than to the combined value of site and owner-installed improvements. The convention therefore prevents qualified bids on the parcel from capitalizing bidder valuation of facades, fit-outs, landscaping, or other owner-controlled improvements directly into the parcel assessment — mitigating the complementarity concern identified by Fennell (2016) for real property. It correspondingly narrows the direct real-property leg to site/title value. Improvement value remains outside the direct property leg unless the improvement itself carries independent covered title or is represented through residual entity equity. The site-right convention mitigates underinvestment in bidder-salient improvements by excluding them from parcel assessment, but it narrows the direct real-property base relative to an integrated-parcel rule.

## S3.3 Collection and the Recorded Holder (Section 3.1)

Section 3.1 of the paper describes the collection rules. The four statements below record formally what those rules deliver once the base has formed. They are properties of the design, and their proofs are short. Earlier versions of the paper numbered them Proposition 9, Proposition 10, Corollary 4, and Corollary 5.

**Proposition S5 (What collection takes from open-refusal assessment).** Under open-refusal assessment (Section 3.2 of the paper):

(i) *No taxpayer report that lowers the tax.* The owner's declaration can raise the assessed value and never lower it. Every other movement is a market event recorded by third-party intermediaries (exchanges, registries, escrow agents): a refused qualified bid, an open offer with or without a taker, or a counted sale or issuance.

(ii) *No government discretion.* The assessed value is a deterministic function of recorded events. No government appraiser exercises judgment.

(iii) *No standing obligation to sell.* Unlike Harberger (1965) and COST (Posner and Weyl 2018), in which a declared value carries a standing obligation to sell and creates complementarity problems (Fennell 2016), open-refusal assessment requires a sale commitment only when the owner voluntarily seeks a lower value through an open offer.

Hence the assessed value is a third-party-verifiable state variable, and it yields a register-verifiable base for the direct-base assessment of Definition 1.

*Proof.* (i) and (ii) follow from the event rules of the system (Demyanov 2026b): a declaration moves the value only upward, every other movement is an event recorded by a third party, and no step involves discretion. (iii) holds because only an open offer commits the owner to sell, and offers are elective. The last statement follows from (i) and (ii). $\square$

**Proposition S6 (Assessment and collection without a return, conditional on endogenous participation).** Conditional on registration and the existence of an assessed value, annual liability on a covered claim is assessed automatically from registry or intermediary data. For listed equity, remittance is executed by automatic dilution; for unlisted corporations, by issuer-level cash remittance. For other covered claims, remittance is executed through linked payment rails where such rails exist. Where no immediate payment rail exists, liability is recorded automatically as a claim-attached charge, and the recorded holder or designated intermediary is given a statutory settlement window. During that window, the claim remains covered but cannot be transferred, refinanced, recapitalized, or deregistered free of the recorded charge. If liability remains unpaid beyond the statutory window, enforcement proceeds through claim-level registry mechanisms without taxpayer filing, self-reporting, calculation, or remittance. $\square$

In delinquency enforcement, the registry-supervised sale is an open offer with a reserve price of zero.

*Scope.* Proposition S6 and Corollaries S1 and S2 below concern the tax at the statutory rate. Where an existing tax is credited (Section 2 of the paper), the amount owed also uses the bill for that tax: the bill for an annual tax on value, such as the property tax bill for a parcel, and for a business taxed through its owners the income tax records of those owners, which rest on their income tax returns. A credit can only lower the amount owed, and it asks for no declaration of wealth.

**Corollary S1 (Recorded-tax-unit sufficiency).** Suppose the tax rate is uniform across covered claims, and each qualifying register records for each covered claim (i) the tax-unit identifier and (ii) any attached senior claims and their current assessed values. Then local assessment and collection require no taxpayer filing, self-reporting, or use-of-proceeds tracing, and no broader beneficial-ownership reconstruction is needed at assessment time beyond the recorded tax-unit identifier.

*Proof.* Liability is computed register by register from the assessed value and any visible attached senior claims. Because fixed nominal liabilities and general unsecured liabilities are not deductible, the system does not need to determine how borrowed funds were used. $\square$

**Corollary S2 (No-filing implementation).** On claim classes with a positive net participation advantage (Corollary 1) above the participation threshold (Theorem 2), where a third-party-verifiable assessment rule exists (Proposition S5) and collection without a return is feasible (Proposition S6), tax liability on the covered direct base can be assessed and collected without taxpayer filing, self-reporting, calculation, or remittance. $\square$

**Remark (Endogenous participation as voluntary participation).** The tax architecture exhibits endogenous participation if agents voluntarily choose covered form whenever its private value exceeds that of the best non-covered alternative. In mechanism-design language, covered-form choice satisfies voluntary participation (individual rationality).

**Remark (Collection without a return requires third-party verifiability).** If tax liability on a wealth position must be assessed without taxpayer filing or self-reporting, then the tax liability must be a measurable function of a third-party-verifiable state variable. Absent either (i) third-party-verifiable registration or (ii) a forced-sale or self-assessment mechanism, opaque wealth cannot be taxed without a return. This follows directly: if no report of the taxpayer enters the computation of the tax, the tax must be a function of variables observable to the assessing party without taxpayer input. Who then pays the computed amount, the issuer, an intermediary, or the holder against a bill, does not affect the argument.

*Example (Fixed nominal debt versus attached non-nominal senior claims).* Suppose a registry records a covered real-property claim worth 100. If the property is financed by a fixed nominal mortgage of 60, the direct $\tau$-base is 100: the mortgage does not reduce the direct base because fixed nominal claims are outside the direct $\tau$-base. An otherwise identical unsecured fixed nominal loan is treated the same way. If instead the registry records an attached senior indexed or other covered non-nominal claim with current assessed value 60, the junior direct base is 40. The difference is deliberate: local netting applies only to attached senior claims that are themselves inside the direct $\tau$-base. For equity (listed and private), the analogous distinction does not arise at the shareholder level because collection operates on issuer-level residual equity and shareholder borrowing does not reduce the direct base.

**Remark (Liable record holder versus ultimate tax unit).** The architecture distinguishes two objects: the liable record holder (the entity or individual recorded in the register as the holder of a covered claim, or the issuer/intermediary responsible for remittance) and the ultimate tax unit (the individual or family unit to whom the claim is ultimately attributed for person-level purposes). Routine no-filing assessment and collection require only the first. Person-level aggregation, anti-manipulation rules, or progressive schedules would require the second — and would accordingly move beyond the benchmark flat, claim-based system.

**Remark (Corollary S2 as a summary).** Corollary S2 collects the preceding results into a single implementation statement: endogenous participation forms the covered base (Theorems 1–2); open-refusal assessment or market pricing supplies a third-party-verifiable assessed value (Proposition S5); collection without a return operates on that assessed value (Proposition S6); and recorded-tax-unit sufficiency avoids broader beneficial-ownership reconstruction at assessment time (Corollary S1).

**Remark (Beneficial-ownership reporting).** Corollary S1 bears on a current question in U.S. administration. The Corporate Transparency Act sought to make the ownership of legal entities observable by requiring companies to report their beneficial owners to the Financial Crimes Enforcement Network (FinCEN). An interim final rule of March 2025, made final in August 2026, removed that requirement for domestic companies and U.S. persons. The tax studied here does not need such reports: liability is assessed and collected from the registry entry of the recorded holder, without reconstructing who stands behind it. Interposing entities is not costless either, since each independently covered layer bears $\tau$ (Proposition S1). Ownership information keeps one narrow role, in valuation: related-party transactions do not count as valuation evidence (Section 3.2), and that exclusion uses a registry-based common-control test (Definition S5), not a separate reporting regime.

## S3.4 Further Empirical Predictions (Section 8)

Section 8.3 of the paper states one prediction, on registration by size and by dependence on the register. Earlier versions listed four more, which concern registry reform and administrative linkage, with the summary of the empirical record that motivated them. Section 8.1 of the paper gives sources for the parts of that summary that the argument uses.

The empirical record supports three broad lessons. First, registry, titling, and creditor-rights reforms do increase formalization, but not uniformly. The strongest evidence concerns entry into formality after reforms to title systems, collateral law, and legal enforcement — supporting the model's central participation margin. Second, heterogeneity is crucial: enforcement-strengthening reforms often disproportionately benefit larger or higher-value claims, while access-expanding reforms can have large effects on smaller previously excluded claimants. Third, persistence of formality is not automatic. Evidence on deregularization implies that maintaining formality requires sufficiently low updating costs and continued institutional advantages tied to registration. For this reason, the paper's registration results should be understood as describing environments where the net participation advantage is positive and steady-state holding form.

**Prediction 1 (Formalization response).** Improvements in registries, titling systems, creditor rights, or collateral enforcement increase the share of wealth held in formal, registry-backed claims.

**Prediction 2 (Heterogeneous effects).** Enforcement-strengthening reforms tend to increase the value of formality more for larger, more title-dependent claims. Access-expanding reforms can induce entry by smaller or previously excluded claimants. Long-run persistence of formality is predicted to be increasing in claim value and title dependence.

**Prediction 3 (Administrative conversion).** Where governments link registry records to tax administration, effective tax collection on registered wealth approaches the levels observed for third-party-reported income, with especially large effects in the upper tail.

**Prediction 4 (Compliance-driven progressivity).** If a registry-based wealth tax replaces or supplements a self-reported tax system, the largest increase in effective tax rates occurs in the upper tail, where the gap between statutory and effective rates under the current system is widest.

## S3.5 The Direct-Claims Baseline and Wrappers (Appendix B)

Appendix B of the paper counts claims that households hold in their own names. Its baseline counts the three classes of Table B4 of the paper; businesses taxed through their owners, which are in the base as well, enter its scenario with all private business. The paragraphs below, from earlier versions, state how the real-estate block reads under the two implementation conventions and why wrapper-held wealth is not mapped into the baseline.

*Convention-specific interpretation.* The real-estate block should be read differently under the two implementation conventions. Under the integrated-parcel convention, the RE component is a conservative lower-bound approximation to the direct real-property base (conservative because mortgage debt is netted, which is stricter than Definition 1). Under the site-right convention, the RE component overstates the direct real-property base because it includes improvement value; the site-value component is not separately identified in the SCF. The baseline figures should therefore be understood as bracketed: the integrated-parcel reading yields a lower bound on the non-property components plus an approximate property-leg estimate; the site-right reading yields the same non-property components but an upper bound on the property leg.

*Listed-equity look-through margin.* The direct equity block (STOCKS) captures only directly held listed stocks. Z.1 reports total household equity and mutual fund holdings of \$34.19T, compared to the SCF's \$25.50T in directly held equities and mutual funds. The difference reflects equity held through retirement accounts, trusts, and other intermediated vehicles. For listed equity collected at issuer level through dilution, this intermediated equity is still reachable: dilution operates at the firm level and reduces share value regardless of where the shares are custodied (Section 3.1 and Appendix B.3). This margin is not added to the baseline scenarios because it would require assumptions about the non-nominal share of wrapper-held assets, but it suggests that the effective reach of issuer-level collection on the listed-equity margin substantially exceeds the direct-holdings measure.

The 39.1 percent baseline measures a conservative lower-bound set of direct household-level claims that approximate the direct base. It should not be read as a full look-through estimate of the design's reach across all legal wrappers and intermediated household positions.

Much of the excluded remainder consists of nominal claims or wrapper/intermediated legal forms around underlying assets that are often themselves custodied, registered, or otherwise third-party recorded. Examples include retirement accounts, trusts, and managed accounts that may hold listed equities, pooled investment funds, private business claims, or titled real property. But Appendix B does not map these wrapper claims into the direct base, because doing so would require additional assumptions about: (i) the statutory treatment of the wrapper as tax unit; (ii) whether the relevant underlying claims are nominal or non-nominal; (iii) whether the necessary tax-unit identifier is recorded at the relevant claim level; and (iv) whether look-through treatment would preserve the paper's non-consolidated design.

One important exception is listed equity collected at issuer level. For that claim class, intermediation need not block collection on the underlying equity claim, because dilution or issuer-level remittance operates at the firm rather than at the shareholder account. Equity held through retirement accounts, trusts, or other vehicles bears the tax through reduced share value, much as holders already bear entity-level corporate taxation through the value of the underlying shares. This point is limited to the listed-equity margin and does not by itself extend to defined-benefit pension entitlements, annuities more generally, or wrapper-held non-equity claims.

The paper also provides a conduit-disregard rule for pure holding conduits (Definition S11). Where a wrapper entity elects conduit status and satisfies the paper's strict restricted-account conditions, the wrapper's own residual claim is disregarded for the direct base and the underlying registered claims remain taxable in ordinary form (covered claims bear $\tau$; nominal claims remain outside the direct base). This treatment enlarges the neutrality domain (Proposition S4) but does not apply to wrappers generally. Many retirement, trust, annuity, and mixed-purpose vehicles are not automatically pure holding conduits under the paper's definitions, so Appendix B does not assume conduit treatment for omitted wrapper wealth.

The correct inference is therefore narrower. The 39.1 percent baseline is a conservative floor on direct household-level claims that approximate the direct base. Some additional excluded wealth is plausibly connected to reachable underlying claims — most clearly on the listed-equity margin — but Appendix B does not quantify a wrapper-adjusted covered share. Table 3 in Section 7.1 gives such a count from the Financial Accounts, which attribute to households the stock and bonds they hold through funds and retirement accounts and show what noncorporate businesses own.

## S3.6 Capitalization, Rate Conversion, and Institutional Quality (Section 6)

Section 6.2 of the paper uses the capitalization formula in one sentence. The statements below give it formally, with the conversion between statutory and effective rates and a conditional result on institutional quality. Earlier versions of the paper numbered them Proposition 7, Corollary 3, and Proposition 8.

**Proposition S7 (Capitalization for fully priced claims).** Consider a class of covered claims whose assessed values continuously and fully capitalize the tax. A claim yielding constant real cash flow $c > 0$ at annualized pre-tax holding return $y > 0$ under statutory value tax $\tau$ has assessed value $V(\tau) = c/(y + \tau)$. Relative to the no-tax value $V(0) = c/y$, the effective burden is

$$\tau_{\mathrm{eff}}(\tau) \equiv \tau \frac{V(\tau)}{V(0)} = \frac{\tau y}{y + \tau}.$$

The map $\tau \mapsto \tau_{\mathrm{eff}}(\tau)$ is strictly increasing, strictly concave, and satisfies $\lim_{\tau \to \infty} \tau_{\mathrm{eff}}(\tau) = y$. $\square$

**Corollary S3 (Statutory-rate remapping for fully priced claims).** If $\tau^{rev}_{\mathrm{eff}} < y$ maximizes revenue as a function of the effective rate for a fully priced claim class, then the corresponding statutory rate is $\tau^{rev}_{\mathrm{stat}} = y\,\tau^{rev}_{\mathrm{eff}} / (y - \tau^{rev}_{\mathrm{eff}})$, which exceeds $\tau^{rev}_{\mathrm{eff}}$.

**Proposition S8 (Institutional quality and the revenue-maximizing rate).** Let $\eta$ index an improvement in registry-legal quality. Suppose (i) $B(\tau; \eta)$ is weakly increasing in $\eta$ for every $\tau$; (ii) $\mathcal{R}(\tau; \eta)$ has increasing differences in $(\tau, \eta)$. Then maximal selections of $\tau^{rev}(\eta) \in \arg \max_{\tau \in [0, \bar{\tau}]} \mathcal{R}(\tau; \eta)$ are weakly increasing in $\eta$.

*Proof.* Direct application of Topkis's theorem. $\square$

*Interpretation.* Better institutions raise tax capacity not only by enlarging the covered base but also by supporting a higher revenue-maximizing tax rate.

# S4. Comparison with Existing Approaches

Earlier versions of the paper organized its results around six properties of the design. The paper now states them in prose; the labels are kept here.

- **P1, endogenous participation.** Owners choose covered form voluntarily, because registration raises the private value of a claim. The same act makes the claim visible to the tax authority.
- **P2, asymptotic coverage.** Within claim classes where the net participation advantage is positive (Section 4.2), the covered share of wealth converges to one as claims grow; the reserve kept outside is finite and bounded.
- **P3, automatic assessment.** Liability is computed from registry and intermediary data: the market price for listed equity, and open-refusal assessment (Section 3.2) for other claims.
- **P4, collection without a return.** Liability is paid by the issuer or an intermediary where one can remit, and otherwise by the holder against a bill that the register issues; no report of the taxpayer enters its computation. Together, P3 and P4 remove the self-reporting margin of Allingham and Sandmo (1972) on the covered base.
- **P5, effective progressivity.** A flat statutory rate yields an effective rate on wealth that rises toward the statutory rate with claim size and does not decline at the top through evasion (Corollary 2).
- **P6, restricted neutrality.** Liability is unchanged by rearrangements of holders and legal containers that leave the vector of covered claim values unchanged (Proposition S4).

Existing approaches deliver some of the six properties, but none starts from endogenous participation. A compulsory net-worth tax (Saez and Zucman 2019) attempts broad coverage and has graduated statutory rates, but most of its base rests on taxpayer disclosure, so assessment is only partly automatic and effective progressivity is limited by evasion; the pre-repeal European wealth taxes show the result, with self-reported bases that eroded. A tax on corporate stock paid in shares (Saez and Zucman 2022) has automatic assessment and collection without a return for listed companies, but it takes the base as given and covers one claim class. Property and cadastral taxes are compulsory, cover one class, and rely on government appraisal. Declared-value designs (Harberger 1965; Posner and Weyl 2018) are self-assessed and enforce the declaration through forced sale. Realization-based capital income taxes use withholding only in part and are not neutral across legal forms. None of these treats participation as the owner's choice (P1) or derives coverage from it (P2); the present design starts from that choice and obtains automatic assessment (P3) through open-refusal assessment and collection without a return (P4) through claim-attached enforcement.

Table S3 codes existing approaches against the six properties. Entries are coded relative to the paper's definitions and are necessarily stylized for heterogeneous legal systems and proposals.


Table: Table S3. Benchmark comparison of existing approaches

| Architecture | P1 Endogenous participation | P2 Asymptotic coverage | P3 Automatic assessment | P4 Collection without a return | P5 Effective progressivity | P6 Restricted neutrality |
|:----------------------|:------------|:------------|:--------------|:--------------|:--------------------|:------------|
| Compulsory net-worth tax (Saez and Zucman 2019) | No | Attempted | Partial | No | Statutory yes (graduated); effective limited by evasion | Partial |
| Source-based equity tax (Saez and Zucman 2022) | No (base exogenous) | No (corporate equity only) | Yes (listed); partial (large private) | Yes (listed); partial (large private) | No (single class) | Partial |
| Realization-based capital income tax | N/A | N/A | Partial (withholding) | Partial | Varies | No |
| Declared-value / COST (Posner and Weyl 2018) | No (forced sale) | Varies | No (self-assessed) | Partial | Varies | Partial |
| Property / cadastral tax | No (compulsory) | No (single class) | Partial (government appraisal) | Yes (bill from the assessor) | Partial (single class) | Partial |
| European wealth taxes (pre-repeal, varies) | No | No (base erosion) | No (self-reported) | No | Statutory yes (graduated); effective eroded by evasion | No |
| This paper | Yes | Yes | Yes, under open-refusal assessment | Yes, under claim-attached enforcement | Compliance-driven (flat statutory; effective increasing via bounded reserve and third-party verification) | Yes (Proposition S4 core); conditional (extensions) |

*Note:* Entries are coded relative to the paper's definitions of P1–P6. P5 is coded as statutory / compliance-driven progressivity. "Conditional" indicates dependence on the maintained benchmark $\pi = \tau$.

# S5. The Participation Margin: A Stylized Simulation

Section 7.1 of the paper concerns claims that cannot change form, and Section 7.3 an issuer that moves its registration. The model of Sections 4–6 concerns the margin where form is a choice: the wealth level at which a household begins to hold income-yielding registered assets instead of cash, durables, and similar stores of value; the decision of a private business to keep a formal cap table; and the issuer's choice of where to register. The simulation below illustrates the shape of that margin. Its parameters are not estimated, and its numbers should not be combined with those of Table 2 of the paper.

**Setup.** Suppose the economy has a unit mass of agents with allocable wealth drawn from a Pareto distribution with tail parameter $\alpha_w = 1.5$ and minimum wealth $w_{\min} = 1$. All claims have identical title dependence and institutional quality, so the environment collapses to a single-parameter net participation advantage: $\Delta(\tau) = \Delta_0 - \tau$, with $\Delta_0 = y \cdot z\,(\Gamma_R(q) - \Gamma_N(q)) = 0.03$, a participation premium of 3 percentage points of annual real return. With $y = 0.07$, as in Section 7.1, this corresponds to a fraction $z\,(\Gamma_R - \Gamma_N)$ of 0.43. This is the baseline scenario, used in Figures 1 and 2 of the paper and motivated by the higher of the two listing benchmarks of Section 7.3, 2.6 percent a year; the premiums of 4.2 and 6 percent below are sensitivity scenarios. The entry cost is $K = 0.1$, and the reserve-opacity term is $\omega(n) = \gamma \sqrt{n}$ with $\gamma = 0.02$; both are assumptions. The premium is larger for claims where much of the value depends on enforcement against outsiders — listed equity, commercial real property, financial contracts — and smaller for claims with low title dependence, such as physical commodities and bearer assets.

Because $\omega'(0^+) = +\infty > \Delta$, the optimal non-covered reserve is always interior:

$$\bar{n}(\tau) = \frac{\gamma^2}{4\Delta(\tau)^2},$$

where $\Delta(\tau) = \Delta_0 - \tau$ and $\tau < \Delta_0$. The participation threshold is available in closed form:

$$w^*(\tau) = \left(\frac{\gamma + 2\sqrt{K\Delta(\tau)}}{2\Delta(\tau)}\right)^2.$$

The aggregate covered base for the Pareto distribution is

$$B(\tau) = 3\,[w^*(\tau)]^{-1/2} - \bar{n}(\tau)\,[w^*(\tau)]^{-3/2}.$$

Revenue is $\mathcal{R}(\tau) = \tau\,B(\tau)$. Table S4 reports illustrative values; $\mathcal{R}^*$ denotes maximal revenue.

Table: Table S4. Stylized simulation: reserve, threshold, base, and revenue

| $\tau$ | $\Delta(\tau)$ | $\bar{n}(\tau)$ | $w^*(\tau)$ | $B(\tau)/B(0)$ | $\mathcal{R}(\tau)/\mathcal{R}^*$ |
|:------|:------|:------|:------|:------|:------|
| 0.005 | 0.025 | 0.16 | 5.76 | 0.90 | 0.43 |
| 0.010 | 0.020 | 0.25 | 7.49 | 0.79 | 0.76 |
| 0.015 | 0.015 | 0.44 | 10.55 | 0.66 | 0.96 |
| 0.020 | 0.010 | 1.00 | 17.32 | 0.51 | 0.99 |
| 0.025 | 0.005 | 4.00 | 41.89 | 0.33 | 0.79 |

The revenue curve is single-peaked, with the maximum near $\tau \approx 0.018$ (about three-fifths of the participation premium $\Delta_0$), where the base is 56 percent of its zero-tax level. Below $\tau^{rev}$, the rate effect dominates. Above $\tau^{rev}$, the coverage effect dominates. Where the peak falls between zero and $\Delta_0$ depends on $K$ and $\gamma$: as both go to zero, every owner participates until the rate reaches the premium, and the peak approaches $\Delta_0$.

*Institutional quality shift.* A higher $\Delta_0$ — from better courts, stronger registries, or higher holding returns — shifts $\tau^{rev}$ rightward. At $\Delta_0 = 0.042$ revenue peaks near $\tau \approx 0.026$; at $\Delta_0 = 0.06$, near $0.038$. In each case the peak lies at about three-fifths of the premium, where the base is about 56 percent of its zero-tax level. At a rate of 2.5 percent, revenue reaches 79, 99.8, and 86 percent of its respective maximum under participation premia of 3, 4.2, and 6 percent. Stronger institutions support higher revenue-maximizing rates, which illustrates Proposition S8. Panel A of Figure 2 of the paper shows the three curves. Every claim in the simulation has the same premium, so these peaks describe a single class of claims; they do not carry over directly to the aggregate U.S. base, across which the premium differs.

For listed-equity-like claims with full capitalization, Proposition S7 implies that the same mechanics can be read in effective-rate space, with statutory-rate space obtained by the monotone remapping $\tau_{\mathrm{eff}} = \tau y/(y + \tau)$.

# S6. Assessment under uncertainty

This section studies how an informed owner's decision to sell affects the incentive to bid, what a single bid puts on the register and how prior assessments affect receipts. Sections S6.1 and S6.2 derive the entry condition and distinguish it from the error after a bid. Sections S6.3 to S6.8 apply the calculation to private firms and examine the sensitivity of revenue to property assessments. Section S6.9 considers venture financing.

## S6.1 How much understatement attracts a bid?

A prospective buyer who bids too high may end up owning the asset. A buyer who bids too low may earn too little for identifying an understatement. This trade-off separates the smallest discrepancy worth pursuing from the error that remains after a bid.


**A single opportunity to bid**

The mechanism follows Section 3.2 of the paper and the two companion papers cited there (Demyanov 2026a, 2026b). The calculations below are independent of their numerical results. Let $V$ be the bidder’s expected value of the entire asset, conditional on the information available when deciding whether to bid. The register shows $rV$. The informed owner observes the realization $XV$, where $X>0$ and $E[X]=1$. An outsider offers $abV$ for fraction $a$ at a whole-asset valuation $bV>rV$. The bidder pays an entry cost $K$ regardless of outcome.

Acceptance gives the bidder $a(X-b)V$. Refusal gives the bidder $h(b-r)V$, where $h$ is the present value of the finder’s charge per dollar of correction. Assume risk neutrality, a divisible common claim, no private benefits of control and a binding offer. Holding other costs of the two choices equal, the owner chooses the less costly transfer. Expected net profit per dollar of value is

$$
\pi(b)=E\big[\min\{a(X-b),\ h(b-r)\}\big]-K/V.
$$

The owner accepts if $X\leq t=b+(h/a)(b-r)$. The bidder thus faces adverse selection even when the fee is certain conditional on refusal. For a continuous distribution $F$, the derivative is $h[1-F(t)]-aF(t)$. The objective is concave. Write $p=h/(a+h)$ and $x_p=F^{-1}(p)$. An interior optimum satisfies

$$
b^*=(1-p)x_p+pr,\qquad
\pi(b^*)=ap\big(E[X\mid X\leq x_p]-r\big)-K/V .
$$


**An entry condition**

A profitable upward bid exists exactly when $1-r$ exceeds the following threshold. If the threshold reaches one, even an initial assessment of zero attracts no profitable bid.

$$
g^*=\underbrace{1-E[X\mid X\leq x_p]}_{\text{selection risk}}
     +\underbrace{\frac{K}{V}\left(\frac1a+\frac1h\right)}_{\text{cost of entry}}.
$$

The condition implies $r<x_p$, so the interior solution is feasible whenever entry pays. For distributions with atoms, replace the conditional mean by the average of the lowest $p$ quantiles. At a fixed block size, fee and signal quality, only the second term vanishes as $V$ grows. With exact information, the first term is zero in the limit.

For the reference company in Section S6.2, selection risk contributes 13.56 percentage points. A fixed cost of \$100,000 adds 10.33 points at \$100 million and 1.03 points at \$1 billion.

The threshold compares the register with the bidder’s estimate. It gives neither a bound on the error relative to realized value nor a forecast of how much wealth the register records.

## S6.2 Private firms and the age of information

For illustration let $\log X\sim N(-s^2/2,s^2)$. If $z=\Phi^{-1}(p)$, the conditional mean in the entry condition is $\Phi(z-s)/p$. The reference experiment uses a 5 percent block, a fixed cost of \$100,000 and a finder’s charge of 0.6 percent a year paid for two discounted years in expectation, so $h=0.012$. These are scenario inputs. The experiment assumes a known cost and no additional signal between entry and bidding.

We use $s=0.10$ as a scale for disagreement. In a 2010–18 sample, Agarwal et al. (2023, Table I) report that the standard deviation of prices across fund families valuing the same private security in the same quarter averages 9.6 percent of the mean price, about 10 percent. The sample concerns venture investments. Disagreement can reflect stale marks, and investors may share errors. It does not identify a bidder’s conditional error.


**Figure S1.** A fixed cost falls relative to value as the asset grows

![](valuation/entry.png)


Table: Table S5a. Minimum shortfall for profitable entry, percent of estimated value

| Equity value | $s=5\%$ | $s=10\%$ | $s=20\%$ | 30 days | 90 days |
|:-------------|--------:|---------:|---------:|--------:|--------:|
| \$10 million | — | — | — | — | — |
| \$20 million | 58.6 | 65.2 | 77.5 | 77.0 | 89.4 |
| \$50 million | 27.6 | 34.2 | 46.5 | 45.7 | 57.9 |
| \$100 million | 17.3 | 23.9 | 36.2 | 34.2 | 45.5 |
| \$1 billion | 8.0 | 14.6 | 26.9 | 21.5 | 30.1 |
| \$10 billion | 7.0 | 13.7 | 26.0 | 17.2 | 22.5 |


A dash denotes no profitable entry even at zero. The last two columns start at $s=0.10$ and add an independent innovation observed by the seller before acceptance. For $L$ days of delay, $s_L^2=0.10^2+\sigma(V)^2 L/365$. We treat the U.S. decile volatilities in Damodaran (2026) as annual scales, interpolate against log mean capitalization, and hold endpoints fixed. These public-market proxies stress the cost of stale information. A shock revealed only after acceptance does not affect selection under risk neutrality.


**What reaches the register**

When a bid is refused, the register rises to $b^*V$. On a sale of an existing block it rises only in proportion to the share sold, to $[r+a(b^*-r)]V$. A cash issuance is a different event. The expected assessment after one opportunity, relative to the initial estimate, is therefore

$$
E[R_1]/V=r+[1-p(1-a)](b^*-r)
$$

when entry pays. Otherwise the record remains at $rV$. A bidder observes the register before bidding. The owner observes $X$ before deciding. Repeated bidding would reveal information about $X$ and requires a separate model.


**A worked example**

Suppose the bidder values a company at \$1 billion and the register shows \$800 million. At the reference parameters the 20 percent shortfall exceeds the 14.6 percent entry threshold. The optimal offer is \$44.54 million for 5 percent, implying a valuation of \$890.78 million. The owner accepts with probability 19.35 percent. The register then shows \$804.54 million. Refusal raises it to \$890.78 million. The probability-weighted mean of those two records is \$874.09 million.


Table: Table S5b. How block size affects a \$1 billion firm

| Block | Gap for entry | Sale given entry | Mean from zero |
|:------------------|--------------:|---------------------------:|----------------------:|
| 1% | 9.1% | 54.5% | 21.0% |
| 5% | 14.6% | 19.4% | 60.1% |
| 20% | 19.4% | 5.7% | 76.5% |

Each row fixes the permitted block exogenously. A smaller block limits the bidder’s exposure, but the owner can avoid the charge by selling a smaller stake. A successful small purchase moves the record less. For a 5 percent block the expected record starts at 60.1 percent from zero but reaches 87.4 percent from an initial 80 percent. The probability of sale comes from the owner’s assumed decision, not from observed bids.


**When the bidder chooses the block**

Where an asset has a single owner, the companion lets the bidder pick the block and sets no minimum; for an asset with several holders it treats the block share as a parameter of the rules (Demyanov 2026a, Lemma 2$'$ and the rule on what a bid buys). With a free choice, entry pays whenever the shortfall exceeds the smallest threshold over $a$. A smaller block lowers selection risk, because the owner sells a small stake at almost any price, and raises the cost term, which contains $K/(aV)$. The block that minimizes the threshold shrinks as the firm grows, and both terms shrink with it.


Table: Table S5c. Entry threshold when the bidder chooses the block

| Equity value | Threshold at a 5% block | Block chosen | Threshold | Sale given entry |
|:-------------|----------:|----------:|----------:|----------:|
| \$100 million | 23.9% | 2.51% | 23.2% | 32.3% |
| \$1 billion | 14.6% | 0.38% | 7.7% | 76.0% |
| \$10 billion | 13.7% | 0.087% | 2.7% | 93.2% |

With the block free, the threshold falls toward zero as value grows. It remains a condition for bidding. Near the threshold the block chosen is small, the owner usually sells, and a sale moves the record only in proportion to the share sold. For a \$10 billion firm recorded at 95 percent of the estimate, the most profitable bid is for 0.2 percent of the firm, is accepted with probability 86 percent and leaves an expected record of 95.3 percent. Farther from the threshold the bidder asks for more. From a record of zero the most profitable block is about 30 percent of a \$1 billion firm, and the expected record after one opportunity is 78 percent of the estimate, against 60 percent with a 5 percent block. From a record of 80 percent the two are close, at 86 and 87 percent. Whether a sequence of small bids closes the remaining gap is part of the open question of repeated entry (Section S6.7).


**Which assumptions drive the result?**

If the owner ignores the fee when deciding whether to sell, the threshold for the same billion-dollar company is 14.5 percent. If refusing also costs two years of additional tax at 2.5 percent on the part of the correction avoided by selling, it is 12.4 percent; with five years it is 7.9 percent, and with ten years 5.1 percent. The companion's rule for a sole owner counts the tax together with the charge (Demyanov 2026a, Lemma 2$'$), so the reference case, which counts the charge alone, is the cautious one on this dimension. These alternatives are numerical optimizations with the original bidder payoffs. A seller who values control or continued occupancy may behave differently.

At the reference cost and block size, a threshold as low as 2.5 percent for a \$1 billion firm requires $s$ of about 1.04 percent or less. At \$10 billion a threshold of 0.4 percent requires $s$ of about 0.21 percent or less. Evidence on that precision would have to come from bids, transactions and subsequent prices.

Thresholds of 2.5 and 0.4 percent are what the cost of entry alone gives at the companion's calibration, which reports 2 to 4 percent of a \$1 billion asset and 0.2 to 0.5 percent of \$10 billion (Demyanov 2026a, Proposition 10). The companion papers separate the two parts as Section S6.1 does. The band that narrows with size is the cost of entry over the expected charge, and the implementation paper adds to it an information gap, the distance between an outsider's best estimate and the level a test would print, which does not narrow with size (Demyanov 2026b, Section 7.1). The selection term of Section S6.1 gives that gap a number under the assumptions stated here.


**Homes and realized assessment errors**

A bidder who must buy the entire home faces a different downside. We set $a=1$ and use the off-market Zestimate median absolute percentage error of 7.22 percent, a nationwide figure (Zillow 2026), as a scale. For the lognormal experiment, solving $P(|1/X-1|\leq0.0722)=0.5$ gives $s=0.1069$. The denominator is the realized sale price. An algorithm’s error on homes that subsequently sold need not describe an informed buyer or a home that never sells. No separate volatility shock is added.


Table: Table S5d. Minimum shortfall for a whole-home bid, by bidder entry cost

| Estimated value | \$250 | \$1,000 | \$5,000 |
|:----------------|------:|--------:|--------:|
| \$250,000 | 33.1% | 58.4% | — |
| \$500,000 | 28.9% | 41.6% | — |
| \$1 million | 26.8% | 33.1% | 66.9% |
| \$2 million | 25.8% | 28.9% | 45.8% |
| \$5 million | 25.1% | 26.4% | 33.1% |

The fee assumption is unchanged. A dash means no profitable bid from zero. The whole-home outcome depends on the lowest 1.19 percent of the bidder’s value distribution. The median error cannot establish that tail. For example, with a common coefficient of variation of 10 percent, the costless threshold is 23.2 percent under a lognormal distribution but 43.6 percent if 5 percent of outcomes are at $0.564$ and the remainder at $1.023$ times the estimate. These are sensitivity cases.


Table: Table S5e. Absolute error after one opportunity, percent of realized value

| Asset | Initial record / estimate | Bid? | Median | 90th percentile |
|:------|--------------------------:|:----:|-------:|----------------:|
| \$1bn firm | 50% | Yes | 20.4 | 40.8 |
| \$1bn firm | 80% | Yes | 11.0 | 21.2 |
| \$1bn firm | 100% | No | 6.8 | 16.6 |
| \$1m home | 50% | Yes | 21.8 | 31.8 |
| \$1m home | 80% | No | 19.5 | 29.8 |
| \$1m home | 100% | No | 7.2 | 17.8 |

Errors are $|R_1/(VX)-1|$ under the stated distributions, with a \$1,000 bidder entry cost for homes. Sale and refusal use the same draw of $X$ as the error calculation. A pre-existing mark equal to the bidder’s estimate can still differ from the realized price.


**Overassessment**

An owner who can safely reduce an assessment by $uV$ saves $\tau uV$ a year if the tax binds. Ignoring sale risk, a binding offer costing 1 percent of value breaks even at a 9.8 percent excess for five years of savings discounted at 7 percent, or 2.8 percent for perpetual savings. Neither figure caps excess assessments for an owner unwilling to sell.


**Voluntary reassessment and the threat of entry**

An owner who knows that value has risen above the record can raise the record at once or wait to be found. Let the gap be $xV$. Declaring costs $\tau xV$ a year from now on. Waiting saves that tax until a bid arrives. If the bid finds the whole gap and is refused, the owner then pays the same tax and, in addition, the charge, worth $hxV$. With the bid $T$ years away, waiting gains

$$\underbrace{\tau xVT}_{\text{tax deferred}} - \underbrace{hxV}_{\text{charge}},$$

so the owner waits if $T > h/\tau$. The size of the asset and the size of the gap cancel. If bids arrive at a constant rate $\lambda$ and the owner discounts at a rate $\delta$, the gain from waiting is $xV(\tau - \lambda h)/(\delta + \lambda)$, and the owner waits if $1/\lambda > h/\tau$, whatever the discount rate. At the reference charge $h/\tau = 0.012/0.025$, or 5.8 months: declaring first pays only if a bid within the year is at least 87.5 percent likely. The horizon is proportional to the charge.


Table: Table S5f. Waiting time below which an owner declares first

| Years for which the charge is paid | Charge (% of the correction) | Waiting time (months) |
|:------------------------------|--------------------:|--------------------:|
| 1 | 0.6 | 2.9 |
| 2 (reference) | 1.2 | 5.8 |
| 3 | 1.8 | 8.6 |
| 5 | 3.0 | 14.4 |
| 10 | 6.0 | 28.8 |

The charge therefore does two things. It pays bidders to look, and it gives owners a reason to correct first, as the companion notes (Demyanov 2026a, remark on the charge on path). The second works only against bids that are expected soon. The comparison above is the case most favorable to declaring: a bid that finds part of the gap, or that the owner can answer by selling a small block, costs the owner less.

An owner can also raise the record only as far as the level at which no bid pays, one minus the entry threshold. For the \$1 billion firm that level is 85.4 percent of the estimate with a 5 percent block and 92.3 percent when the bidder chooses the block. Staying below it saves tax and exposes the owner to a bid, whose expected cost to the owner in the model of Section S6.1 is the bidder's gross gain. From a record of 80 percent that cost is \$0.6 million with a 5 percent block and \$0.8 million with a chosen block, against \$1.4 million and \$3.1 million a year of tax saved, so moving to that level pays only if the bid is expected within 5.5 and 2.9 months. The threat of entry therefore holds records near the level at which no bid pays where bidders arrive within months, and how fast they arrive is not modelled here. A lower entry threshold does not by itself bring records closer to value: with the block free, the bids that become profitable near the threshold are small purchases that cost the owner little.

## S6.3 Firm Size and Value

Firm size comes from the Integrated Business Data of the Internal Revenue Service, which report, for each legal form, the number of returns, business receipts, and net income by size of business receipts (Luttrell, Treubert, and Parisi 2006). The classification by size of receipts is published for tax years 1998 to 2003, and we use the last. Table S6 gives the rows for S corporations and partnerships.



Table: Table S6. S corporations and partnerships by size of business receipts, tax year 2003

| Business receipts | S corp.: returns | S corp.: receipts | S corp.: net income | Partn.: returns | Partn.: receipts | Partn.: net income |
|:------------------|:----------|:----------|:----------|:----------|:----------|:----------|
| Under \$25,000 | 829,112 | 3.6 | 10.4 | 1,284,396 | 1.8 | −36.7 |
| \$25,000–\$100,000 | 561,043 | 33.2 | 3.3 | 397,461 | 10.5 | 1.9 |
| \$100,000–\$250,000 | 601,851 | 98.3 | 9.2 | 262,423 | 26.2 | 11.6 |
| \$250,000–\$500,000 | 451,424 | 161.8 | 12.2 | 147,948 | 38.7 | 11.8 |
| \$500,000–\$1 million | 375,165 | 266.1 | 16.3 | 110,698 | 63.2 | 14.2 |
| \$1–\$2.5 million | 291,775 | 447.1 | 25.7 | 89,675 | 122.9 | 21.2 |
| \$2.5–\$5 million | 107,685 | 374.8 | 21.8 | 36,829 | 111.0 | 19.9 |
| \$5–\$10 million | 60,895 | 417.7 | 17.6 | 20,925 | 126.0 | 25.0 |
| \$10–\$50 million | 52,898 | 1,097.0 | 45.8 | 19,416 | 352.6 | 58.9 |
| \$50 million or more | 9,757 | 1,252.7 | 51.4 | 5,603 | 1,692.7 | 173.6 |
| Total | 3,341,606 | 4,152.4 | 213.7 | 2,375,375 | 2,545.6 | 301.4 |

*Source:* Luttrell, Treubert, and Parisi (2006), Table 1, all industries. Receipts and net income are in billions of dollars. Net income is net income less deficit.

Five steps turn the table into a distribution of firm values.

1. Within a class, receipts follow a power law fitted to the class mean. The top class is capped at \$100 billion of receipts. A firm's net income is its receipts times the ratio of net income to receipts in its class, and a class with negative net income is given zero value.
2. Value is 8 times annual net income. Eight is the ratio of partnership value in Campbell and Robbins (2023), \$6.5 trillion in 2017, to partnership net income in tax data for the same year, \$810 billion (DeCarlo and Shumofsky 2019).
3. Dollar amounts are scaled from 2003 to 2022 by the growth of nominal GDP, a factor of 2.25 (Bureau of Economic Analysis n.d.).
4. Campbell and Robbins (2022) treat C corporations with sales above \$50 million as likely public. Private C corporations are therefore given the distribution of S corporations with sales under \$50 million in 2022 dollars.
5. Weight partnerships, S corporations and private C corporations by their shares of private business equity. Using Campbell and Robbins (2022, Section 5), the amounts for S and C corporations are \$5.3 and \$3.0 trillion in 2017. Noncorporate business is \$20.2 trillion in 2018. Subtract 7 percent of the total for sole proprietorships, then normalize the three remaining weights to sum to one.

## S6.4 One bidder and a starting record

With an initial entry of zero, the model produces a profitable bid above \$11.95 million under the reference assumptions. This cutoff follows from $K/(apE[X\mid X\leq x_p])$. A recorded issuance, sale or higher owner declaration can give a smaller firm a positive assessment even without a bid.


Table: Table S7. Share of estimated equity value recorded after one opportunity

| Firm size | Weight | From zero | From 50% | From 80% |
|:----------|-------:|----------:|---------:|---------:|
| Under \$7.5m | 32.9% | 0.0% | 50.0% | 80.0% |
| \$7.5m to \$20m | 10.4% | 27.4% | 50.0% | 80.0% |
| \$20m to \$63m | 12.9% | 60.1% | 69.8% | 80.0% |
| \$63m to \$1bn | 21.7% | 60.1% | 77.2% | 83.9% |
| Above \$1bn | 22.1% | 60.1% | 77.2% | 87.4% |
| **All firms** | **100%** | **36.9%** | **64.4%** | **82.5%** |

The bins retain the earlier cutoffs for comparison. Starting ratios are imposed on every firm. A single profitable bid from zero has the same expected proportional effect for firms of different sizes when uncertainty, fees and the block size are fixed. Fixed cost determines whether a bid occurs.

## S6.5 Sensitivity


Table: Table S8. Changes to one input at a time

| Input varied independently | Record from zero | Top-up (\$bn/year) |
|---|---:|---:|
| Reference | 36.9% | 60.0 |
| Log SD 5% | 39.0% | 65.7 |
| Log SD 20% | 32.7% | 48.8 |
| Additional 30 days of seller information | 34.0% | 53.0 |
| Cost \$25,000 | 46.6% | 68.0 |
| Cost \$300,000 | 30.1% | 48.6 |
| Block 1% | 12.0% | 15.7 |
| Block 20% | 47.6% | 82.3 |

The two columns use the two different populations of Sections S6.3 and S6.8. The first reweights the 2003 private business distribution. The second uses 2022 S corporation and partnership cells. They cannot be multiplied together. A zero starting assessment is an extreme stress test, particularly for firms with recent financings.

## S6.6 What would identify the parameters?

Record the date and terms of the last transaction, the assessed value before each bid, the block offered for, the response, and the time for which the fee is paid. Subsequent independent sales of the same rights would allow a comparison with the historical assessment. A useful validation sample must include assets that attract no bids. Observing only completed sales selects on the owner’s acceptance decision.

For public shares the exchange already supplies the tax price. A useful test would hide quotes as of a particular date, infer prices from lagged information, and compare with actual contemporaneous quotes by size and liquidity. That exercise would identify the cost of stale prices for traded firms. Extrapolation to private firms still requires assumptions about disclosure, control and liquidity.

## S6.7 Limits

The fee, block, bidder costs, owner information and number of opportunities are scenario choices. The size distribution is that of Section S6.3, and the owners' tax rates are those of Section S6.8. The two companion papers supply the institutional rules only (Demyanov 2026a, 2026b); the bid and revenue calculations here do not use their numerical results. The calculations do not model a sequence of strategic bids, changing control, owner-initiated reductions, entry by several competing investors or endogenous duration of the fee.

The older IRS distribution measures size by receipts. This can understate the value of firms holding real estate. Net income and business value need not be proportional within a cell. Legal-form weights and effective rates refer to different years. The scripts in `valuation/` reproduce the scenarios and check the thresholds by numerical integration.

## S6.8 Payments after the credit and the property minimum

*Data.* The 2022 IRS tables cover S corporations by business receipts and partnerships by total assets (Internal Revenue Service n.d., Table 3.2, and 2024, Tables 15–17). We exclude finance and insurance partnerships, including funds that may elect conduit status. The remaining partnerships are split into real estate and rental and leasing, and all other operating partnerships.

*Valuation and credit.* S corporations and operating partnerships are valued at eight times net income. Real estate partnerships are valued at book assets times the equity share of nonfinancial noncorporate real estate, $1-5234/17293.6$ (Financial Accounts, B.104). Within each class we distribute value and taxable income in proportion to size using Section S6.3. Partnerships with nonpositive assets retain their starting ratio. All owners count. The assumed credits are 15.9 percent of partnership income less deductions (Cooper et al. 2016) and 23.1 percent of S corporation net income (Goodman, White and Whitten 2024), with negative cell income set to zero.


Table: Table S9. Annual top-ups after the credit, billions of dollars

| Business form | From zero | From 50% | From 80% | Full value |
|:--------------|----------:|---------:|---------:|-----------:|
| S corporations | 0.0 | 0.0 | 0.0 | 0.0 |
| Operating partnerships | 5.3 | 10.8 | 15.1 | 26.7 |
| Real estate partnerships | 54.7 | 72.1 | 94.1 | 118.0 |
| **Total** | **60.0** | **83.0** | **109.2** | **144.7** |

For each possible recorded ratio $q$ after the bid, apply $y[\tau qV-T]_+/(y+\tau)$ before averaging, as in Section 7.1 of the paper. Here $T$ is the owners’ income tax on the business, $y=7\%$ and $\tau=2.5\%$. This convention capitalizes the shortfall holding the dollar assessment gap fixed. Keeping $q$ fixed instead replaces the denominator by $y+\tau q$ and gives totals of \$64.6, \$88.8, \$114.0 and \$144.7 billion.

The first column is an experiment with no prior records and one opportunity per firm. It is not a revenue floor. With fresh, exact valuations for a randomly chosen half of each group and the rest starting from zero, the first convention gives \$102.4 billion. Actual frequencies and selection into financing are unknown. The property partnership charge is sensitive to ownership structure.


Table: Table S10a. Annual top-ups under other assumptions (\$ billion)

| Assumption | From zero | Full value |
|:------------------------------|---------:|---------:|
| Reference | 60.0 | 144.7 |
| Value at 6 times net income | 54.7 | 125.6 |
| Value at 10 times net income | 71.1 | 178.4 |
| Value at 14.3 times net income | 106.4 | 307.1 |
| Real estate equity at 50 percent of assets | 40.0 | 104.6 |
| Real estate equity at 90 percent of assets | 81.5 | 185.9 |
| Partnership owner rate of 12 percent | 71.9 | 165.5 |
| Partnership owner rate of 20 percent | 52.4 | 125.3 |
| S corporation owner rate of 15.2 percent | 60.0 | 177.1 |
| Operating partnerships taxed on historical net income | 54.7 | 140.2 |

The partnership rate predates the deduction for qualified business income. Lower owner tax rates reduce the credit and can raise payments. S corporations owe no top-up at the reference multiple because 2.5 percent of eight times income is below the 23.1 percent owner rate. Individual firms can differ from their cell averages.

Owners who hold property directly can avoid a separate charge on partnership equity. Without real estate partnerships, the top-ups in Table S9 are \$5.3, \$10.8, \$15.1 and \$26.7 billion respectively. Listed trusts and partnerships are outside the calculation (Section S1.5).


**Revenue under incomplete assessment**

The distinction that matters for revenue is between dispersion across individual properties and a shortfall in the value of the base as a whole. Neither the home error statistic nor the threshold for a bid determines that shortfall.


**Direct property tax**

Let $q$ be assessed value relative to the post-reform market price. For a property initially worth $P_0$, hold the existing effective tax rate $t_0$ fixed on market value. With fixed rents and required yield $y$, price adjusts to $P_0(y+t_0)/(y+\max(t_0,\tau q))$. Additional annual collections are

$$
\Delta G(q)=P_0\,y\frac{[\tau q-t_0]_+}{y+\max(t_0,\tau q)}.
$$

Apply the same ratio to every property in the count of the paper’s Table 2, using \$53.32 trillion, $t_0=352.3/38{,}800$, $y=7\%$ and $\tau=2.5\%$ (Section 7.1 of the paper). The last column adds the net corporate replacement and excludes the separate business top-ups in Table S9.


Table: Table S10b. Net additional annual receipts, billions of dollars

| Assessment ratio | Property | Corporate, net | Combined, net |
|:-----------------|---------:|---------------:|--------------:|
| 70% | 359 | 402–556 | 761–915 |
| 80% | 453 | 402–556 | 855–1,009 |
| 90% | 542 | 402–556 | 944–1,098 |
| 95% | 584 | 402–556 | 986–1,140 |
| 100% | 625 | 402–556 | 1,028–1,182 |
| 110% | 705 | 402–556 | 1,107–1,261 |

If half the initial property value is assessed at 90 percent and half at 110 percent, the same formula gives \$623 billion. With a common 90 percent ratio it gives \$542 billion. A large error on a given parcel may therefore matter much more for fairness than for aggregate revenue.


**Corporate replacement**

With level profits, listed corporate equity of \$38.833 trillion and profit-tax rates of 13.52 percent (approximately) and 21 percent, the new tax on listed companies alone adds \$402–480 billion net of \$425 billion replaced. The upper case adds \$75.5 billion from full assessment of an illustrative \$3.24 trillion in private C corporations. The lower case allows zero. This range preserves the two scenarios of the paper’s Table 2.

The small-firm proxy for private C corporations omits large private issuers. It cannot identify an interior estimate. The calculation holds participation, investment and legal form fixed, excludes valuation costs from government receipts, and omits cross-claim price feedback. The finder’s charge goes to the bidder.

## S6.9 Venture Capital Financing

An equity financing round provides both a valuation and the cash from which an unlisted corporation can pay the tax. The two need not be proportional. Let a firm raise an amount $I$ by selling a fraction $d$ of its equity at a post-money valuation $V$, so that $I = dV$. If the assessed value equals $V$ and remains unchanged for $T$ years, the tax due over that period as a fraction of the amount raised is

$$\frac{\tau V T}{I} = \frac{\tau T}{d}.$$

The smaller the fraction sold, the larger the share of the proceeds required to pay the tax. At a rate of 2.5 percent over two years, a firm selling 5 percent of its equity raises exactly enough to pay the tax.


Table: Table S11. Venture financing and the cash required to pay the tax

| Financing stage | Median equity sold (%) | Two-year tax as a share of proceeds (%) |
|:---------------------|:--------------------------|:------------------------------------------|
| Seed | 18 | 28 |
| Series A | 18 | 28 |
| Series B | 12 | 42 |
| Series C | <10 | >50 |
| Series D | 8 | 63 |

*Note:* Median dilution from more than 1,000 software-company financing rounds recorded by Carta in the six months preceding July 2026 (Walker 2026). The calculation assumes a constant assessed value and a two-year interval between rounds. It holds financing terms fixed.

Firms could respond by raising more capital, accepting greater dilution, reducing expenditure, or reaching profitability earlier. Investors who anticipate these adjustments may offer lower valuations even before the first tax payment falls due. The calculation holds these responses fixed.

Financing rounds also present a valuation problem. Preferred shares often carry rights that common shares lack. Gornall and Strebulaev (2020) find that the reported valuations of 135 U.S. unicorns exceeded their estimated fair values by 48 percent on average. The conversion of several share classes into a common benchmark (Section S3.2) is therefore quantitatively important.

For scale, PitchBook (2026) values the U.S. venture market at \$9.4 trillion in the first quarter of 2026, of which \$5.8 trillion is attributable to unicorns. At unchanged valuations and full assessment, a 2.5 percent tax would yield \$235 billion a year. This figure illustrates the scale of the potential base. It is excluded from the revenue calculation because the underlying valuations require adjustment for share-class rights, the tax itself would affect prices and financing decisions, and some holdings are already counted in Table 2 of the paper. The figure is also for a later date than that table, which uses values for 2022.

# References

Agarwal, V., Barber, B., Cheng, S., Hameed, A. and Yasuda, A., 2023. Private company valuations by mutual funds. *Review of Finance* 27(2), 693–738.

Allingham, M.G. and Sandmo, A., 1972. Income tax evasion: A theoretical analysis. *Journal of Public Economics*, 1(3–4), pp. 323–338.

Bureau of Economic Analysis, n.d. Gross domestic product, annual, current dollars (National Income and Product Accounts, Table 1.1.5). Retrieved from FRED, Federal Reserve Bank of St. Louis, series GDPA.

Campbell, C. and Robbins, J.A., 2022. The value of private business in the United States. Working paper, University of Illinois at Chicago, draft of August 31, 2022.

Campbell, C. and Robbins, J.A., 2023. The value of private business in the United States. Working paper, University of Illinois at Chicago, January 2023. A revised version appeared in the *Journal of Public Economics*, 249, 2025.

Congressional Budget Office, 2023. *Revenues in Fiscal Year 2022: An Infographic*. Washington, DC: Congressional Budget Office.

Cooper, M., McClelland, J., Pearce, J., Prisinzano, R., Sullivan, J., Yagan, D., Zidar, O. and Zwick, E., 2016. Business in the United States: Who owns it, and how much tax do they pay? *Tax Policy and the Economy*, 30(1), pp. 91–128.

DeCarlo, R. and Shumofsky, N., 2019. Partnership returns, tax year 2017. *Statistics of Income Bulletin*, Fall 2019. Internal Revenue Service.

Damodaran, A., 2026. Risk measures by market cap class (US). Data as of January 2026. Stern School of Business, New York University. https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/mktcaprisk.html.

Demyanov, S., 2026a. Valuation by open refusal. Working paper. Available at SSRN: https://ssrn.com/abstract=7685778.

Demyanov, S., 2026b. Assessment without appraisal: Implementing valuation by open refusal. Working paper. Available at SSRN: https://ssrn.com/abstract=7685803.

Fennell, L.A., 2016. Fee simple obsolete. *New York University Law Review*, 91(6), pp. 1457–1516.

George, H., 1879. *Progress and Poverty*. New York: D. Appleton and Company.

Goodman, L., White, Q. and Whitten, A., 2024. Taxing S corporations as C corporations. Working Paper 126, Office of Tax Analysis, U.S. Department of the Treasury, November 2024.

Gornall, W. and Strebulaev, I.A., 2020. Squaring venture capital valuations with reality. *Journal of Financial Economics*, 135(1), pp. 120–143.

Harberger, A.C., 1965. Issues of tax reform for Latin America. In *Fiscal Policy for Economic Growth in Latin America*, pp. 110–121.

Internal Revenue Service, 2024. Partnership returns, tax year 2022: Tables 15, 16, and 17, by size of total assets. Statistics of Income Division, April 2024. <https://www.irs.gov/statistics/soi-tax-stats-partnership-data-by-size-of-total-assets>.

Internal Revenue Service, n.d. *Corporation Income Tax Returns Complete Report, Tax Year 2022* (Publication 16): Table 3.2, returns of active corporations, Form 1120-S, by size of business receipts. Statistics of Income Division. <https://www.irs.gov/statistics/soi-tax-stats-corporation-income-tax-returns-complete-report-publication-16>.

Levin, A.G. and Leubsdorf, B., 2025. Impacts of federal grants and other funds on state and local budgets. CRS Insight IN12506, Congressional Research Service, February 10, 2025.

Luttrell, K., Treubert, P. and Parisi, M., 2006. Integrated business data, 2003. *Statistics of Income Bulletin*, Fall 2006. Internal Revenue Service.

Michael, J., 2009. *State Estate and Inheritance Taxes After the 2001 Federal Estate Tax Changes*. Short Subjects, Research Department, Minnesota House of Representatives, updated January 2009. <https://www.house.mn.gov/hrd/pubs/ss/ssfedetax.pdf>.

Parisi, M., 2024. Individual income tax returns, preliminary data, tax year 2022. *Statistics of Income Bulletin*, Spring 2024. Internal Revenue Service.

PitchBook, 2026. *Q1 2026 US VC Valuations and Returns Report*. May 11, 2026. https://pitchbook.com/news/reports/q1-2026-us-vc-valuations-and-returns-report.

Posner, E.A. and Weyl, E.G., 2018. *Radical Markets*. Princeton University Press.

Saez, E. and Zucman, G., 2019. Progressive wealth taxation. *Brookings Papers on Economic Activity*, Fall 2019, pp. 437–511.

Saez, E. and Zucman, G., 2022. A wealth tax on corporations' stock. *Economic Policy*, 37(110), pp. 213–227.

U.S. Department of the Treasury, 2026. *Financial Report of the United States Government, Fiscal Year 2025*. Notes to the financial statements, Note 12, Federal debt and interest payable. Washington, DC: Bureau of the Fiscal Service.

Walker, P., 2026. VC startup fundraising benchmarks from 1000 rounds. Carta Data, July 10, 2026. https://carta.com/data/linkedin-vc-fundraising-benchmarks-2026/.

Zillow, 2026. Zestimate: nationwide median error rates for on-market and off-market homes. https://www.zillow.com/zestimate/. Accessed December 13, 2026.

**Legal authorities.** U.S. Const. art. I, §2, cl. 3, and §9, cl. 4, on direct taxes; *South Dakota v. Dole*, 483 U.S. 203 (1987), and *National Federation of Independent Business v. Sebelius*, 567 U.S. 519 (2012), on conditions attached to federal funds; *New York v. United States*, 505 U.S. 144 (1992), and *Printz v. United States*, 521 U.S. 898 (1997), on federal commands to states; Corporate Transparency Act, 31 U.S.C. §5336; Financial Crimes Enforcement Network, interim final rule of March 26, 2025, and final rule published in the Federal Register on August 14, 2026 (FR Doc. 2026-16576), on beneficial ownership information reporting; Internal Revenue Code, 26 U.S.C. §11(b), on the corporate income tax rate, §§243 and 1504, on dividends received and affiliated groups, §1, on individual income tax rates, §199A, on the deduction for qualified business income, §§856 and 857, on real estate investment trusts, §§985 and 988, on the functional currency and transactions in other currencies, §882, on the tax on income of foreign corporations connected with a United States business, §1361, on eligibility to be an S corporation, §7701(a)(4), on domestic corporations, §7704, on publicly traded partnerships, and §7874, on expatriated entities and their foreign parents.
