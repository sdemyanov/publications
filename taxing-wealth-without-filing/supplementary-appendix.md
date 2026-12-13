# Supplementary Appendix

**Taxing Wealth Without Filing: From Self-Reporting to Participation**

Sergey Demyanov · December 2026

This supplement accompanies the paper *Taxing Wealth Without Filing: From Self-Reporting to Participation*. It is posted at <https://github.com/sdemyanov/publications/tree/main/taxing-wealth-without-filing>. Section S1 records implementation conventions for the registered tax base. Section S2 analyzes the claim-by-claim (non-consolidated) design across legal layers and establishes the restricted neutrality property P6. Section S3 collects remarks and implementation detail for the model, the collection rules, the evidence section, and Appendix B of the paper, including text moved out of the paper when it was shortened. Section S4 lists the six properties around which earlier versions organized the results and compares the design with existing approaches. Section S5 gives a stylized simulation of the participation margin. Section S6 computes how much of the value of private firms a register would carry under open-refusal assessment, which bears on the choice to keep the income tax of partnerships and S corporations and credit it, estimates what they would owe after the credit of Section 2 of the paper, and works out what the tax takes from the proceeds of a venture financing round.

Labels that begin with S (Definitions S0–S16, Propositions S1–S8, Corollaries S1–S3, Tables S1–S11) are defined here. All other section, definition, proposition, theorem, and corollary numbers refer to the paper.

Two terms are longer here than in the paper. The paper's *direct base* (Definition 1) appears here as the "benchmark direct base" or "direct $\tau$-base," and the paper's *attached senior claim* as an "attached senior covered non-nominal claim" (Definition S2). "The benchmark" and "the architecture" both refer to the paper's design.

# S1. Implementation Conventions for the Registered Tax Base

The main theorems require only that some claims are held in qualifying registers, admit third-party-verifiable valuation, and can be taxed through recorded-tax-unit or intermediary remittance. Section 3.1 of the paper and Section S3.3 establish that these conditions suffice for intermediary collection; this section records one streamlined implementation showing that they can be maintained continuously under common organizational events.

## S1.1 Definitions

**Definition S0 (Recognized value).** Recognized value means the current value mechanically recorded by a qualifying register or designated intermediary: assessed value under open-refusal assessment or market price for registered claims with third-party price discovery (whether covered or nominal), and par value for bank balances and other deposit balances. Unregistered assets and other positions without such a recorded value have no recognized value. Recognized value does not by itself determine whether a claim lies inside the direct $\tau$-base.

**Definition S1 (Tax unit).** The tax unit is an individual or family unit as defined by statute. Each covered claim carries a tax-unit identifier.

**Definition S2 (Attached senior covered non-nominal claim).** A claim is attached senior if the same or directly linked register records it as a legally senior non-nominal claim on covered claim $c$ or on a specified collateral pool containing $c$, and records its current assessed value.

**Definition S3 (Directly linked registers).** Two registers are directly linked if statutory or machine-readable registry links allow the collecting registry or intermediary to verify, without taxpayer input, the identity, priority, and current assessed value of an attached senior covered non-nominal claim at assessment time.

**Definition S4 (Family unit).** Persons related by marriage, direct lineal descent, or legal adoption.

**Definition S5 (Control).** Let $G$ be any set of family units or the government. $G$ controls entity $E$ at level 0 if aggregate owner shares held directly by $G$ constitute a majority. $G$ controls $E$ at level $k$ if aggregate shares held by $G$ and by all entities controlled by $G$ at levels 0 through $k - 1$ constitute a majority. Two entities are under common control if a single group controls both. Common control is register-verifiable: owner shares are recorded by name, family units are recognized by government records, and the candidate control group for any pair of entities is the set of family units holding owner shares in both — determinable from registry data without taxpayer input.

**Definition S6 (Qualifying register).** A qualifying register is a state-recognized registry, bank, custodian, exchange, or other designated intermediary that records, for each claim registered in it, the tax-unit identifier and the current recognized value (Definition S0), and that can execute or facilitate intermediary collection.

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

*Derivative contracts.* Section 2 of the paper leaves derivative contracts out of the base. For a derivative written on a covered share, the share itself stays on the issuer's register and bears the tax, so the contract changes who bears the tax and not how much is collected (Section 3.1 of the paper). The treatment of derivatives whose underlying assets lie outside the covered base raises a separate replication problem that the paper leaves open.

*Claims not fixed in dollars.* A registered claim that is not fixed in dollars is in the base and bears $\tau$, subject to the exclusions in Section 2 of the paper. Two kinds matter. The first is a claim indexed to prices, such as a Treasury inflation-protected security; \$2.1 trillion of these were outstanding at the end of fiscal year 2025 (U.S. Department of the Treasury 2026). Left outside the base, it would be the one asset that the tax does not reach, that inflation does not erode, and that carries no default risk. Inside the base, a new issue must offer a yield higher by $\tau$, which the tax returns to the Treasury, and holders of existing issues bear a one-time fall in price, as holders of other covered claims do (Section 7.1). The second is a claim fixed in another currency. The statute recognizes one currency, as the income tax does: the dollar is the taxpayer's functional currency, and a position in another currency is property on which gain or loss is computed (26 U.S.C. §§985 and 988). A bond or deposit in another currency that a U.S. register records is therefore in the base, whatever the inflation of its own currency. Held in a foreign register, it is in non-covered form, like any other claim recorded there (Section 4).

## S1.5 Business Forms, Residence, and Foreign Companies (Sections 2 and 7.2)

The base contains the equity of every domestic business. For a corporation that pays the corporate income tax, the tax replaces it. A business taxed through its owners keeps its income tax, which is credited, and owes the shortfall (Section 2 of the paper). Section 7.2 of the paper summarizes the legal limits on the choice between the two treatments and the treatment of listed pass-through entities. The two paragraphs below give them in full.

The line between the two treatments is whether a firm pays the corporate income tax, and a firm has some choice over that. The minimum limits what that choice is worth. At a given assessed value, a business taxed through its owners owes at least what a corporation would owe, so a pass-through form does not by itself avoid the value tax. The incentive can also run in the opposite direction. A profitable business that retains its earnings may prefer C-corporation status when the tax on its assessed value falls below the income tax its owners would otherwise pay. Underassessment strengthens this incentive, although shareholders remain liable for income tax on dividends. The law limits the pass-through forms as well. An S corporation may have no more than 100 shareholders, who must be individuals or certain trusts and estates, and one class of stock (26 U.S.C. §1361). A partnership whose interests are publicly traded is taxed as a corporation unless at least 90 percent of its income is passive or from natural resources (26 U.S.C. §7704). A real estate investment trust must keep at least 75 percent of its assets in real estate, cash, and government securities, earn at least 75 percent of its gross income from rents, mortgage interest, and similar sources, and distribute at least 90 percent of its taxable income (26 U.S.C. §§856 and 857). Outside these cases, a company that wants public trading or a wide set of investors is a corporation, and the tax replaces its corporate income tax.

Listed real estate investment trusts and publicly traded partnerships have a market price and pay no corporate income tax, so for them the tax replaces nothing. Two objections to taxing them were considered. First, a tax on their shares would be added to the tax their owners pay on distributions, at rates of up to 29.6 percent, against a top rate of 20 percent on the dividends of a corporation (26 U.S.C. §§1 and 199A). The credit of Section 2 of the paper answers it: the income tax of the owners counts toward the tax, and the trust or partnership pays only the shortfall below $\tau$ on its market value. Second, a real estate investment trust consists of real property that already bears $\tau$ as real property (Section 2 of the paper), so the charge taxes the same buildings a second time. That objection would justify an exception only if the same buildings held through a private partnership bore the tax once. They do not: once the equity of the partnership has a value on the register, it pays the difference as well. Leaving the listed forms out would favor them over the unlisted, and the design makes no exception. The second layer is the one a corporation with real property bears (Proposition S1), and owners who do not need the entity can hold the property directly, as a group drops a layer it does not need (see *Groups of corporations* below). No credit is given against the tax on the equity for the tax paid on the property (Proposition S3): with a credit, a firm could buy real property with borrowed money and cancel the charge on its own value, and the credit would weigh most where the register understates that value (Section S6). The two groups are 3.6 percent of listed value. A tax of 2.5 percent on their shares would collect about \$0.03 trillion a year; with the credit they pay that amount less the income tax of their owners, and Table 2 of the paper does not count it.

*Which businesses are domestic.* The base contains businesses that the income tax treats as domestic. A corporation or a partnership is domestic if it is created or organized in the United States or under the law of the United States or of a State (26 U.S.C. §7701(a)(4)). A foreign corporation that acquires substantially all the properties of a domestic corporation is treated as domestic as well if the former shareholders hold 80 percent or more of it and its group has no substantial business activities in the country where it is organized (26 U.S.C. §7874). The design takes these rules as they are. When a parent moves its registration and neither rule keeps it domestic, the former U.S. parent is still a U.S. corporation. Its shares leave the exchange and remain in the base as the equity of an unlisted corporation, at the last market-based value until an open-refusal value replaces it (Section S1.3). What leaves the base is the value that the group can place outside its U.S. corporations.

*Foreign companies with a business in the United States.* Under current law a foreign corporation that carries on a business in the United States without a U.S. corporation pays the corporate income tax on the income connected with that business and files a return for it (26 U.S.C. §882). Such a branch has no shares and no register, so the tax on value cannot be collected from it. If the tax on profit stayed for branches, a firm could choose between the two taxes by choosing its form, and a growing firm would choose the branch: the tax on value takes 38 percent of the profit of a firm that grows by 3 percent a year, and the tax on profit takes 21 percent (Section 7.2 of the paper). The design therefore adds one rule. A foreign company may carry on a business in the United States only through a U.S. corporation. What counts as carrying on a business is what current law counts. The rule does not reach a foreign firm that sells into the United States without a business there; Section 9 of the paper notes this limit.

*Who collects the minimum on real property.* Section 2 of the paper taxes each parcel at $\tau$ and credits the existing property tax, which sets a minimum of $\tau$ on what the parcel pays. A state or locality can raise its own rate up to the minimum at no cost to its owners, who pay $\tau$ in either case. The federal estate tax allowed a credit of this kind for state death taxes from 1924 until the tax act of 2001 repealed it, and every state levied a tax up to the amount of the credit (Michael 2009). The minimum is therefore best read as a local property tax of at least $\tau$, whose revenue stays where the property tax goes today. In the United States a federal tax on real property is a direct tax and would have to be apportioned among the states by population (U.S. Const. art. I, §2, cl. 3, and §9, cl. 4). One implementation leaves collection and revenue with participating states and localities, and Congress encourages adoption through a voluntary grant, within the limits on conditions attached to federal funds (*South Dakota v. Dole*, 483 U.S. 203 (1987); *National Federation of Independent Business v. Sebelius*, 567 U.S. 519 (2012)). A state may decline.

A second implementation brings the equivalent of that revenue into the federal budget. Congress lowers its grants to each state by the amount the minimum would raise there, whether or not the state adopts it. A state that adopts the minimum recovers the amount from its own property owners, and the federal budget keeps what it no longer pays. Federal grants to state and local governments were \$1.19 trillion in fiscal year 2022 and \$1.08 trillion in fiscal year 2023, of which Medicaid was \$0.62 trillion (Levin and Leubsdorf 2025); the minimum raises \$0.63 trillion (Section 7.1 of the paper). With this implementation the whole addition to revenue can lower federal taxes. Section 7.2 of the paper compares it with the individual income tax: the three sources together are \$1.13 to \$1.33 trillion, 43 to 50 percent of that tax's receipts in fiscal year 2022, or 40 to 46 percent if the partnerships that hold real estate dissolve (Section S6.8). Four limits apply. Grants other than Medicaid were \$0.47 trillion in 2023, so the reduction reaches the federal share of Medicaid. Most federal grants go to state governments, while property taxes are mostly local, so a state would have to pass the change on to its localities. The minimum raises most where property is dear and local rates are low, and grants are distributed on other grounds, so in some states the reduction could exceed the grants; this has not been computed. And the legal footing is untested. Under the anti-commandeering cases Congress may not compel a state to enact or administer a federal program (*New York v. United States*, 505 U.S. 144 (1992); *Printz v. United States*, 521 U.S. 898 (1997)), so an order to levy the tax is not available. A reduction that applies whether or not a state adopts the minimum sets no condition on the state, but a court could weigh its size as it weighed the threat to existing Medicaid funds in *National Federation of Independent Business v. Sebelius*.

*Groups of corporations.* The layered burden extends to corporate groups. A parent that runs a business and holds an operating subsidiary bears $\tau$ on its own equity and on the subsidiary's. The income tax does not impose this second layer today on a group that files a consolidated return (26 U.S.C. §§243 and 1504). The design imposes it by intent. A layer that the owners keep must be worth $\tau$ a year to them, so a group keeps the layers it needs and drops the rest: it merges a subsidiary into its parent, or moves the parent's own business into a subsidiary so that the parent is a pure holding conduit. Chains of entities, a common means of obscuring who owns what, become costly to maintain. Where a subsidiary has other owners and cannot be merged, the second layer on the parent's stake remains as a cost.

*Pass-through income.* Owners reported \$1.02 trillion of net income from partnerships and S corporations in 2022 (Parisi 2024), and it stays in the income tax base. The equity of such a firm is in the base of the value tax, and the income tax on that income is the credit: where the register carries a value for the equity, the firm owes the shortfall (Section 2 of the paper).

*Sales into the United States without a business there.* The design does not reach sales into the United States by a firm that has no business there. A tax apportioned by the share of sales would need a number that the firm reports. A fee at the border, withheld by the payer's bank, would not, but it is a separate instrument outside this paper.

# S2. Non-Consolidation, Design Principles, and Register-Verifiable Refinements

This section develops the claim-by-claim design summarized in Section 2 of the paper and establishes restricted neutrality, the property labeled P6 in Section S4. Its results are stated for the tax at the statutory rate, before any credit. The credits of Section 2 of the paper are for an existing tax on the same asset, an annual tax on its value such as the property tax on a parcel, and the owners' income tax on the profit of a business; they are not the credit for lower-layer $\tau$ that Proposition S3 rejects.

**Proposition S1 (Layering non-neutrality).** If an underlying cash-flow stream is held through $m$ legally distinct registered covered claims with positive assessed values $v_0, \ldots, v_m$, benchmark liability is $T_m(\tau) = \tau \sum_{j=0}^{m} v_j$. Under direct ownership, liability is $T_0(\tau) = \tau v_0$. Hence $T_m(\tau) \ge T_0(\tau)$, with strict inequality whenever some upper-layer claim has positive assessed value. $\square$

*Scope.* The sum is taken at given assessed values. A change in the design changes those values through capitalization: a charge on an asset that a corporation holds lowers the value of its equity and the tax collected on it (Section 7.2 of the paper).

*Interpretation.* The benchmark applies a uniform statutory rate $\tau$ to each independently covered claim, regardless of who holds it. Within the benchmark claim-based tax object, entity equity and a separately titled asset held inside the entity are distinct covered claims: entity equity prices the residual claim on the entity's total value; the asset's separate covered title prices the formalized right to sell, pledge, or enforce priority over that specific asset vis-à-vis unrelated third parties. The additional $\tau$ on a separately titled asset inside an entity is therefore not redundant within the benchmark, though it remains a layered burden relative to a consolidated net-worth benchmark. It is analogous to a business that pays both corporate taxes on profits and a license fee for the right to use a regulated resource: the two charges price different things.

Two supplementary considerations reinforce this design. First, if entity-held registered assets were exempt from $\tau$, every individual holding titled assets would transfer them into an entity to avoid asset-level $\tau$ while retaining beneficial use. The entity becomes a $\tau$ shelter, and the endogenous base erodes — precisely the fragility that motivates the architecture. Second, two otherwise identical entities that differ only in whether they hold separately titled assets are not in equivalent positions. The operating entity that holds titled land maintains the separately covered title claim; the entity leasing equivalent land does not — the lessor does. The covered title remains priced, but at the lessor level rather than inside the operating entity. Equalizing their treatment would leave the covered title claim unpriced when held inside an entity.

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

**Remark (Residual layering under maintained separate covered title).** If the owner maintains separate covered title inside the entity — whether by organizational choice or because the claim form requires registration — Proposition S1 applies: both the entity equity and the separately titled asset bear $\tau$. The resulting total liability reflects the maintenance of two independently covered claims. The private benefits of retaining that layered structure — separate mortgageability, saleability, and priority — weakly exceed the additional asset-level $\tau$ cost relative to the best available single-layer alternative.

**Remark (Outside-entity redeployment).** If the asset is not productively deployed inside $E$, covered value may still be preserved through transfer to a direct holder under single-$\tau$ coverage. This requires additional resale and participation assumptions — such as a buyer willing to hold the asset in covered form — and is therefore not part of Proposition S2's formal statement. The proposition isolates the productive-deployment case; resale-based preservation is a separate conditional mechanism.

*Interpretation.* Proposition S1 establishes that entities maintaining independently covered claims alongside entity equity bear $\tau$ on each. Proposition S2 shows that this additional charge need not arise for productive assets whose value is primarily realized through a covered residual equity claim rather than through separate title monetization. The scope of the additional $\tau$ is therefore concentrated on claim classes and organizational forms that maintain separate covered title alongside entity equity — most clearly recorded real-property interests, subsidiary or portfolio equity stakes, registered patent or trademark rights, and other separately titled claims. This proposition does not claim that financing or organizational-form choices are undistorted; it identifies a condition under which productive deployment preserves covered value while avoiding an additional asset-level $\tau$.

Under the site-right convention for real property, a building on owned land does not by itself create an additional covered lower-layer claim. The covered real-property claim is the parcel/site right. Buildings and other owner-installed improvements are residual improvement rights (Definition S13) unless separately covered.

**Proposition S3 (Benchmark implications of holder neutrality and own-versus-rent/license neutrality).** The benchmark rests on two principles: (i) claim-level holder neutrality — a covered claim bears the same $\tau$ regardless of holder identity or legal form; and (ii) own-versus-rent/license neutrality — for titled assets with competitive rental or licensing margins, the title claim remains taxed whether the user owns it directly or obtains access through a separately taxed lessor or licensor; the title-level burden is borne somewhere in equilibrium user cost, through capitalization, lease/license pricing, or both. Deducting lower-layer covered claim values from entity-equity liability is therefore unnecessary to preserve neutrality on the asset-use margin. For passive holdings of covered financial claims without a use market — such as subsidiary or portfolio equity — conduit disregard removes the residual layer of a pure holding conduit directly. Computational netting would replicate relief already available through market incidence or conduit separation while requiring entity-level reconciliation foreign to the claim-level no-filing architecture. Any rule that neutralizes lower-layer covered claims based on organizational context departs from the benchmark. Two alternatives are available:

(a) *Blanket exemption of entity-held lower-layer claims.* This creates a strong shelter margin: individuals transfer titled assets into entities to avoid asset-level $\tau$, eroding the endogenous asset-level base. It also violates (i) by making a covered claim's $\tau$-liability depend on who holds it.

(b) *Credits or offsets against entity equity for lower-layer $\tau$ already paid.* This is unnecessary under (ii): for titled assets with use markets, own-versus-rent/license neutrality already preserves the user margin without deduction; for passive financial holdings, conduit disregard already removes the residual layer of a pure holding conduit. Credits would additionally require cross-register, entity-level reconciliation of an entity's creditable lower-layer covered claims against the issuer-level equity charge — a second-stage netting rule foreign to the claim-level benchmark. They would also make entity-equity liability depend on internal lower-layer claim composition rather than solely on residual entity value.

*Proof.* (a) If entity-held covered claims bear no asset-level $\tau$, an individual holding a covered claim can transfer it to an entity, reducing asset-level $\tau$-liability to zero while the claim's value is represented only through entity equity. The entity form becomes a strict $\tau$ shelter; rational agents exploit this, and the asset-level base erodes. The same covered claim bears $\tau$ when held by an individual but not when held inside an entity, violating (i). (b) Under a credit or offset rule, entity-equity liability becomes $\tau V_E - C(\tau, \text{lower-layer claims})$, where $C$ depends on the entity's creditable lower-layer covered claims and their current assessed values. Computing $C$ requires identifying those claims, aggregating them across registers, and reconciling them against the issuer-level equity charge. This is not local claim-by-claim assessment under the benchmark, but a second-stage entity-level netting rule. The benchmark declines to add that netting stage because the neutrality it would provide is already available: for titled assets, through market pricing on own-versus-rent/license margins; for passive financial holdings, through conduit disregard. $\square$

**Remark (What own-versus-rent neutrality covers).** Principle (ii) says that the title claim stays taxed whether the user owns the asset or leases it. It does not make the total burden on all the entities involved equal. That total depends on whether the lessor's own equity is a covered claim: a lessor that is a corporation bears $\tau$ on its equity as well, and an individual lessor does not.

**Remark (A credit and borrowed funds).** A credit for taxes on assets held by a corporation would create an incentive to acquire such assets with borrowed funds. Debt already reduces the market value of corporate equity. A firm worth \$100 million that borrows \$100 million to acquire an already taxed property of equal value could eliminate its equity tax at unchanged prices, while the property continues to pay what it paid before the acquisition. Preventing this would require adjustments for corporate liabilities, reintroducing balance-sheet information into the assessment.

**Remark (A credit and mergers).** Under a full credit, the tax on a firm with equity value $V$ and separately taxed assets $A$ is $T = \tau \max(V, A)$. With additive values,

$$\max(V_1 + V_2,\; A_1 + A_2) \le \max(V_1, A_1) + \max(V_2, A_2),$$

with strict inequality when $A$ exceeds $V$ for one firm and falls short of it for the other. A full credit therefore creates a tax incentive to combine such firms, even in the absence of operating synergies.

**Remark (Conduit boundary).** The non-deduction argument relies only on the baseline safe harbor defined in Definitions S7–S11, which covers the clean passive-holding domain; contract-based use payments such as rent and license fees are outside it (see the remark on conduit boundary in Section S1.1).

**Remark (Co-ownership is not layering).** Shared ownership of a titled asset does not by itself create an additional covered layer. If multiple persons hold direct fractional title to the same covered asset, the registered fractional claims sum to the asset's value, so total direct liability on the asset remains $\tau$ times that value, allocated across owners. An additional layer arises only when owners interpose a separately covered entity whose residual equity is itself a distinct covered claim.

**Remark (Real property inside entities).** For real property, registry-defined title persists while the asset is held and cannot be dropped while preserving the same claim form (Section S1.4). Conditional on the entity holding real property directly, the separate title exists by legal necessity — the exclusion of others from the parcel is permanent and unconditional. But the decision to co-locate that titled asset inside the operating entity, rather than holding it at the individual level or in a separately taxed lessor structure, remains an organizational choice. The asset-level $\tau$ is therefore the carrying cost of a separately formalized covered claim whose co-location with operations is chosen, even though the claim form itself is mandatory.

**Remark (Allocative rationale for real property).** For most covered claim classes, the case for non-netting is a constrained-design argument: computational offsets would depart from the claim-level architecture while replicating relief already available structurally. For real property — especially under the site-right convention — the case is stronger. Separately maintained title over a scarce site carries an independent allocative cost, since exclusive control forecloses alternative use by others. In that domain, pricing site title has an additional rationale akin to George's (1879) logic of taxing exclusive control over land. The present paper does not formalize that welfare argument, and no analogous first-best claim is made for other covered claim classes.

*Register-verifiable refinement: conduit disregard.* A registered entity may elect pure holding conduit status at registration (Definition S11). All accounts are restricted to qualifying inflows; any independent inflow is rejected by the intermediary. Every covered claim held by the conduit continues to bear $\tau$ in full; held registered nominal financial claims remain outside the direct $\tau$-base and, under the maintained incidence benchmark, bear the inflation leg. Only the conduit's own residual equity claim is disregarded, because the restricted-account condition confines conduit treatment to entities whose residual value is attributable only to held registered claims and their claim-linked proceeds, not to independent inflows or separately recognized operating activities. Inserting or removing a holding conduit is therefore within the neutrality domain of Proposition S4.

**Remark (Local netting within the direct base).** Separately from the layering question addressed in Proposition S3, the benchmark direct base defined in Definition 1 nets attached senior covered non-nominal claims visible in the same or linked register against the junior direct base: $[V_c - S_c]_+$ per claim. This prevents the same underlying non-nominal value from being counted twice within the direct $\tau$-base. Local netting is a mechanical consequence of the base definition, not a design choice about entity-level layering.

**Definition S16 (Local direct-base equivalence).** Two implementations of the same underlying real asset or cash-flow stream are local direct-base equivalent if, after conduit disregard, they generate the same vector $\{(V_c, S_c)\}_c$ of covered claim values and visible attached senior covered non-nominal claim values in the relevant same or linked registers at each date.

**Proposition S4 (Conditional neutrality on the local direct-base domain).** Under the flat benchmark rate $\tau$, and abstracting from person-specific exemptions, any two local direct-base-equivalent implementations generate the same total direct benchmark liability:

$$T^{proj} = \tau \sum_c [V_c - S_c]_+ .$$

Hence the benchmark is neutral over rearrangements that leave unchanged the vector of covered claim values. This includes relabeling holders, inserting or removing pure holding conduits, and reorganizations that preserve covered direct-base values. Non-neutrality arises when financing or organizational form changes that vector.

*Proof.* Immediate from the tax formula in Definition 1. $\square$

This is the theorem-level core of P6 and does not require $\pi = \tau$. Proposition S2 shows that the additional $\tau$ from maintaining separately covered claims inside entities does not arise for productive assets whose value is represented through covered residual equity rather than through separate covered title.

*Nominal/non-nominal boundary.* Fixed nominal claims are outside the covered-claim-value vector by design. Substitution from covered non-nominal to fixed nominal form therefore changes the vector and reduces direct $\tau$-liability. Under the maintained benchmark $\pi = \tau$, fixed nominal claims bear equivalent real-value erosion through inflation, so this substitution does not create differential effective burden. Without $\pi = \tau$, the nominal/non-nominal margin is a tax arbitrage channel. Asset-class neutrality across the full base — including fixed nominal claims — therefore depends on the maintained benchmark. The architecture of P6 is thus: the theorem-level core (Proposition S4) handles everything inside the non-nominal covered base; the $\pi = \tau$ condition handles the boundary between nominal and non-nominal.

*Synthesis.* Non-neutrality relative to a consolidated benchmark is concentrated on entities that co-locate independently covered claims alongside operations — most clearly recorded real-property interests, subsidiary or portfolio equity stakes, and registered patent or trademark rights. The architecture need not penalize the use of titled assets in production; any second layer arises from co-location of title and operations rather than from the mere use of titled assets. For titled assets with competitive use markets, neutrality is delivered through own-versus-rent/license incidence; for passive financial holdings, through conduit separation. A second layer remains only where independently covered claims are co-located with operations and are not separated through the relevant neutrality channel. Conduit disregard operates within this design: it removes only the conduit's own residual equity claim — every covered claim inside the conduit continues to bear $\tau$ in full, and held nominal claims remain outside the direct $\tau$-base.

**Remark (Two clean endpoints).** The architecture handles both extremes with a single layer. A pure holding conduit — whose entire value derives from held registered claims — has its own residual equity disregarded, because it adds no value of its own; total liability equals the sum of $\tau$ on each held covered claim, with held nominal claims remaining outside the direct $\tau$-base. A pure operating entity — whose value derives entirely from operations, with no independently covered lower-layer claims — pays $\tau$ only on its residual equity. Entities in between — co-locating independently covered claims alongside independent operating value — bear $\tau$ on each. This second layer follows from a structural choice, not from the use of titled assets as such: where passive separation is feasible, it need not arise.

# S3. Additional Remarks and Formal Statements

This section collects remarks and implementation detail that the paper states only in summary.

## S3.1 Title Dependence and the Participation Margin (Section 4)

*Outsider-facing title states.* This notion concerns outsider-facing title states, not bare possessory protection. An owner may retain ordinary evidentiary protection against theft, conversion, or simple dispossession without separate covered registration. The relevant margin for the paper is whether sale, lease, pledge, licensing, collection, or priority vis-à-vis unrelated third parties requires a distinct authoritative title state. For real property, the relevant lower-layer covered claim is the registry-defined real-property interest under the implementation convention used; owner-installed improvements do not enter the direct real-property claim unless separately covered.

*Title dependence in two claim classes.* For commercial real property, the title-independent share should not be read as "rent collected regardless of title" in a literal sense. Rather, it is the expected value that can be sustained through possession, repeated interaction, or other non-registry mechanisms. For highly title-dependent property claims, this share may be small, because lease enforcement, eviction, refinancing, and resale depend heavily on legally verifiable ownership. For equity claims, legally verifiable ownership matters not only for dividends and saleability but also for the integrity of the residual fraction itself. Without reliable registration or cap-table verification, investors face the risk of hidden dilution, undisclosed senior or competing claims, or uncertain ownership percentages. In the model, these risks reduce the value of non-covered form through a lower realization rate $\Gamma_N(q)$.

**Remark (Mechanical tax visibility).** Because formalization occurs in state-recognized registries that identify the legally relevant claimant and support third-party valuation, it mechanically creates tax-legible claims. Tax visibility is a direct consequence of the formalization decision analyzed in Section 5, not an additional empirical requirement.

**Remark (Technological substitutes and the enforcement gap).** The model is agnostic about the institutional source of the gap $\Gamma_R(q) - \Gamma_N(q)$. In reduced form, non-state verification technologies — including distributed ledgers, smart contracts, and reputation-based enforcement — may raise $\Gamma_N(q)$ by improving transferability, execution, or ledger transparency. To the extent they do so without comparably raising $\Gamma_R(q)$, the set of claims with a positive registration advantage shrinks and the endogenous covered base contracts. At the same time, many outsider-facing states relevant to claim value — including inheritance, priority disputes, insolvency, reversal of fraudulent transfers, correction of erroneous entries, and restoration after loss of access — still typically depend on public adjudication and legal recognition. This limits the extent to which non-covered arrangements can replicate the full enforcement bundle supplied by state-recognized registries.

**Remark (Claim form, not use).** The relevant distinction for the paper's layering results is legal claim form, not whether the asset is used in production. A productive asset can still carry independent covered title — most clearly a recorded real-property interest used in operations — while an intangible can remain non-separately covered if it is embedded in the firm rather than separately registered. Classification therefore turns on whether the lower-layer asset or right remains an independently covered claim vis-à-vis unrelated third parties (Definition S15). Assets lacking independent covered title — such as non-titled equipment, inventory and other non-titled operating assets, embedded operational software, trade secrets, and, under the site-right convention for real property (Section S3.2), owner-installed buildings and improvements — do not create separate lower-layer covered claims by default. Inside entities, their value is represented only through residual entity equity; when directly held, they lie outside the direct automatic base unless separately covered. Assets that continue to carry separate outsider-facing title — such as recorded real-property interests, subsidiary shares, and registered patent or trademark rights — remain separately taxable absent conduit-disregard treatment.

**Remark (Participation margin differs by claim class).** The model's participation margin — whether to enter covered form — should be interpreted as entry into covered claim form, which differs by asset class. For listed equity, the claim is already inside heavy intermediary and registry infrastructure; the effective participation margin concerns holding structure and jurisdiction, not registration per se. For real property, title is often legally mandatory while the asset is held; the margin concerns claim form and use of titled structure. For private business, the margin concerns formal incorporation and cap-table formalization. For informal claims (handshake arrangements, purely relational agreements), no feasible covered form may exist, and the claims lie outside the benchmark. The model's binary registration decision should therefore be read as a reduced-form representation of these class-specific entry margins.

## S3.2 Valuation: Application Detail (Section 3.2)

The assessment system itself is specified in Demyanov (2026a, 2026b). This subsection records how the paper applies it, and states the site-right convention for real property, which is specific to this paper.

*Example.* Take a family company on the register at \$100 million. If the company has grown, the family raises the value by saying so and pays the tax on it. If the family thinks the company is worth less, it offers 5 percent of it, irrevocably and to anyone, at an \$80 million valuation; if nobody buys within the window, the register falls to \$80 million. If an outside investor thinks the company is worth more, she bids for 5 percent at a \$120 million valuation with the money in escrow; if the family refuses, the register rises to \$120 million and the family pays her the finder's charge on the extra \$20 million. At no point is anyone forced to sell.

Open-refusal assessment is a system with several parts, not a single rule. Table S8 lists the parts and where each is developed.

Table: Table S8. Open-refusal assessment: components and where they are developed

| Component | Role | Developed in |
|:-----------------|:----------------------------------------|:------------------------------------|
| Evidence and weights | Which recorded events move the register, and by how much | Demyanov (2026b), "The open-refusal mechanism"; why no other weights survive collusion: Demyanov (2026a), "The impossibility theorem and the unique evidence" |
| Finder's charge | Payment from the owner to a bidder whose refused bid raised the value, for as long as the higher value stands; it gives outsiders a reason to look for undervalued claims | Demyanov (2026b), "The open-refusal mechanism"; Demyanov (2026a), "The participation constraint and the finder's charge" |
| Disclosure floor | A short certified abstract of accounts for private companies above a size threshold, so that outsiders can form bids | Demyanov (2026b), "The open-refusal mechanism" |
| Several share classes | Conversion into a benchmark common-equity class; the conversion model is left open | Demyanov (2026b), "The open-refusal mechanism" |
| Settlement | Payment in cash, or in shares for listed issuers; an unpaid charge stays attached to the claim | Section 3.1 of the paper and Section S3.3. The deferral facility of Demyanov (2026b) is not used |
| Accuracy | A bound on the understatement that survives an open offer; the assessment error in equilibrium | Demyanov (2026a), "Frictional analysis"; Demyanov (2026b), "Equilibrium analysis" |
| Open questions | The equilibrium of bidder entry; the conversion model | Demyanov (2026a, 2026b) |

**Remark (Accuracy and limits).** Open-refusal assessment yields a mechanically verifiable value; it is not a dominant-strategy truthful mechanism. The companion papers bound the understatement that survives an open offer and show that, for given beliefs about entry, the finder's charge brings a bid once an understatement exceeds a band that narrows relative to asset value as assets grow. The equilibrium of bidder entry is open. Third-party price discovery is thickest for listed equity, well-developed for real property, and thinnest for unlisted corporations and other infrequently traded claims. Practical performance depends on admissibility conditions, market structure, and the quality of recorded bid and settlement channels.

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

**Proposition S6 (Intermediary assessment and collection conditional on endogenous participation).** Conditional on registration and the existence of an assessed value, annual liability on a covered claim is assessed automatically from registry or intermediary data. For listed equity, remittance is executed by automatic dilution; for unlisted corporations, by issuer-level cash remittance. For other covered claims, remittance is executed through linked payment rails where such rails exist. Where no immediate payment rail exists, liability is recorded automatically as a claim-attached charge, and the recorded holder or designated intermediary is given a statutory settlement window. During that window, the claim remains covered but cannot be transferred, refinanced, recapitalized, or deregistered free of the recorded charge. If liability remains unpaid beyond the statutory window, enforcement proceeds through claim-level registry mechanisms without taxpayer filing, self-reporting, calculation, or remittance. $\square$

In delinquency enforcement, the registry-supervised sale is an open offer with a reserve price of zero.

*Scope.* Proposition S6 and Corollaries S1 and S2 below concern the tax at the statutory rate. Where an existing tax is credited (Section 2 of the paper), the amount owed also uses the bill for that tax: the bill for an annual tax on value, such as the property tax bill for a parcel, and for a business taxed through its owners the income tax records of those owners, which rest on their income tax returns. A credit can only lower the amount owed, and it asks for no declaration of wealth.

**Corollary S1 (Recorded-tax-unit sufficiency).** Suppose the tax rate is uniform across covered claims, and each qualifying register records for each covered claim (i) the tax-unit identifier and (ii) any attached senior claims and their current assessed values. Then local assessment and collection require no taxpayer filing, self-reporting, or use-of-proceeds tracing, and no broader beneficial-ownership reconstruction is needed at assessment time beyond the recorded tax-unit identifier.

*Proof.* Liability is computed register by register from the assessed value and any visible attached senior claims. Because fixed nominal liabilities and general unsecured liabilities are not deductible, the system does not need to determine how borrowed funds were used. $\square$

**Corollary S2 (No-filing implementation).** On claim classes with a positive registration advantage (Corollary 1) above the registration threshold (Theorem 2), where a third-party-verifiable assessment rule exists (Proposition S5) and intermediary or source-level collection is feasible (Proposition S6), tax liability on the covered direct base can be assessed and collected without taxpayer filing, self-reporting, calculation, or remittance. $\square$

**Remark (Endogenous participation as voluntary participation).** The tax architecture exhibits endogenous participation if agents voluntarily choose covered form whenever its private value exceeds that of the best non-covered alternative. In mechanism-design language, covered-form choice satisfies voluntary participation (individual rationality).

**Remark (Intermediary collection requires third-party verifiability).** If tax liability on a wealth position must be assessed and collected by intermediaries without taxpayer filing, self-reporting, or remittance, then the tax liability must be a measurable function of a third-party-verifiable state variable. Absent either (i) third-party-verifiable registration or (ii) a forced-sale or self-assessment mechanism, opaque wealth cannot be taxed through intermediary collection. This follows directly: intermediary collection means no action by the taxpayer enters the computation or remittance of the tax, so the tax must be a function of variables observable to the collecting party without taxpayer input.

*Example (Fixed nominal debt versus attached non-nominal senior claims).* Suppose a registry records a covered real-property claim worth 100. If the property is financed by a fixed nominal mortgage of 60, the direct $\tau$-base is 100: the mortgage does not reduce the direct base because fixed nominal claims are outside the direct $\tau$-base. An otherwise identical unsecured fixed nominal loan is treated the same way. If instead the registry records an attached senior indexed or other covered non-nominal claim with current assessed value 60, the junior direct base is 40. The difference is deliberate: local netting applies only to attached senior claims that are themselves inside the direct $\tau$-base. For equity (listed and private), the analogous distinction does not arise at the shareholder level because collection operates on issuer-level residual equity and shareholder borrowing does not reduce the direct base.

**Remark (Liable record holder versus ultimate tax unit).** The architecture distinguishes two objects: the liable record holder (the entity or individual recorded in the register as the holder of a covered claim, or the issuer/intermediary responsible for remittance) and the ultimate tax unit (the individual or family unit to whom the claim is ultimately attributed for person-level purposes). Routine no-filing assessment and collection require only the first. Person-level aggregation, anti-manipulation rules, or progressive schedules would require the second — and would accordingly move beyond the benchmark flat, claim-based system.

**Remark (Corollary S2 as a summary).** Corollary S2 collects the preceding results into a single implementation statement: endogenous participation forms the covered base (Theorems 1–2); open-refusal assessment or market pricing supplies a third-party-verifiable assessed value (Proposition S5); intermediary or source-level collection operates on that assessed value (Proposition S6); and recorded-tax-unit sufficiency avoids broader beneficial-ownership reconstruction at assessment time (Corollary S1).

**Remark (Beneficial-ownership reporting).** Corollary S1 bears on a current question in U.S. administration. The Corporate Transparency Act sought to make the ownership of legal entities observable by requiring companies to report their beneficial owners to the Financial Crimes Enforcement Network (FinCEN). An interim final rule of March 2025, made final in August 2026, removed that requirement for domestic companies and U.S. persons. The tax studied here does not need such reports: liability is assessed and collected from the registry entry of the recorded holder, without reconstructing who stands behind it. Interposing entities is not costless either, since each independently covered layer bears $\tau$ (Proposition S1). Ownership information keeps one narrow role, in valuation: related-party transactions do not count as valuation evidence (Section 3.2), and that exclusion uses a registry-based common-control test (Definition S5), not a separate reporting regime.

## S3.4 Further Empirical Predictions (Section 8)

Section 8.3 of the paper states one prediction, on registration by size and by dependence on the register. Earlier versions listed four more, which concern registry reform and administrative linkage, with the summary of the empirical record that motivated them. Section 8.1 of the paper gives sources for the parts of that summary that the argument uses.

The empirical record supports three broad lessons. First, registry, titling, and creditor-rights reforms do increase formalization, but not uniformly. The strongest evidence concerns entry into formality after reforms to title systems, collateral law, and legal enforcement — supporting the model's central participation margin. Second, heterogeneity is crucial: enforcement-strengthening reforms often disproportionately benefit larger or higher-value claims, while access-expanding reforms can have large effects on smaller previously excluded claimants. Third, persistence of formality is not automatic. Evidence on deregularization implies that maintaining formality requires sufficiently low updating costs and continued institutional advantages tied to registration. For this reason, the paper's registration results should be understood as describing environments where the registration advantage is positive and steady-state holding form.

**Prediction 1 (Formalization response).** Improvements in registries, titling systems, creditor rights, or collateral enforcement increase the share of wealth held in formal, registry-backed claims.

**Prediction 2 (Heterogeneous effects).** Enforcement-strengthening reforms tend to increase the value of formality more for larger, more title-dependent claims. Access-expanding reforms can induce entry by smaller or previously excluded claimants. Long-run persistence of formality is predicted to be increasing in claim value and title dependence.

**Prediction 3 (Administrative conversion).** Where governments link registry records to tax administration, effective tax collection on registered wealth approaches the levels observed for third-party-reported income, with especially large effects in the upper tail.

**Prediction 4 (Compliance-driven progressivity).** If a registry-based wealth tax replaces or supplements a self-reported tax system, the largest increase in effective tax rates occurs in the upper tail, where the gap between statutory and effective rates under the current system is widest.

## S3.5 The Direct-Claims Baseline and Wrappers (Appendix B)

Appendix B of the paper counts claims that households hold in their own names. Its baseline counts the three classes of Table 2 of the paper; businesses taxed through their owners, which are in the base as well, enter its scenario with all private business. The paragraphs below, from earlier versions, state how the real-estate block reads under the two implementation conventions and why wrapper-held wealth is not mapped into the baseline.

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

*Interpretation.* Better institutions raise tax capacity not only by enlarging the registered base but also by supporting a higher revenue-maximizing tax rate.

# S4. Comparison with Existing Approaches

Earlier versions of the paper organized its results around six properties of the design. The paper now states them in prose; the labels are kept here.

- **P1, endogenous participation.** Owners choose covered form voluntarily, because registration raises the private value of a claim. The same act makes the claim visible to the tax authority.
- **P2, asymptotic coverage.** Within claim classes where the registration advantage is positive (Section 4.2), the registered share of wealth converges to one as claims grow; the reserve kept outside is finite and bounded.
- **P3, automatic assessment.** Liability is computed from registry and intermediary data: the market price for listed equity, and open-refusal assessment (Section 3.2) for other claims.
- **P4, intermediary collection.** Liability is remitted through intermediaries without taxpayer action. Together, P3 and P4 remove the self-reporting margin of Allingham and Sandmo (1972) on the covered base.
- **P5, effective progressivity.** A flat statutory rate yields an effective rate on wealth that rises toward the statutory rate with claim size and does not decline at the top through evasion (Corollary 2).
- **P6, restricted neutrality.** Liability is unchanged by rearrangements of holders and legal containers that leave the vector of covered claim values unchanged (Proposition S4).

Existing approaches deliver some of the six properties, but none starts from endogenous participation. A compulsory net-worth tax (Saez and Zucman 2019) attempts broad coverage and has graduated statutory rates, but most of its base rests on taxpayer disclosure, so assessment is only partly automatic and effective progressivity is limited by evasion; the pre-repeal European wealth taxes show the result, with self-reported bases that eroded. A tax on corporate stock paid in shares (Saez and Zucman 2022) has automatic assessment and intermediary collection for listed companies, but it takes the base as given and covers one claim class. Property and cadastral taxes are compulsory, cover one class, and rely on government appraisal. Declared-value designs (Harberger 1965; Posner and Weyl 2018) are self-assessed and enforce the declaration through forced sale. Realization-based capital income taxes use withholding only in part and are not neutral across legal forms. None of these treats participation as the owner's choice (P1) or derives coverage from it (P2); the present design starts from that choice and obtains automatic assessment (P3) through open-refusal assessment and intermediary collection (P4) through claim-attached enforcement.

Table S2 codes existing approaches against the six properties. Entries are coded relative to the paper's definitions and are necessarily stylized for heterogeneous legal systems and proposals.


Table: Table S2. Benchmark comparison of existing approaches

| Architecture | P1 Endogenous participation | P2 Asymptotic coverage | P3 Automatic assessment | P4 Intermediary collection | P5 Effective progressivity | P6 Restricted neutrality |
|:----------------------|:------------|:------------|:--------------|:--------------|:--------------------|:------------|
| Compulsory net-worth tax (Saez and Zucman 2019) | No | Attempted | Partial | No | Statutory yes (graduated); effective limited by evasion | Partial |
| Source-based equity tax (Saez and Zucman 2022) | No (base exogenous) | No (corporate equity only) | Yes (listed); partial (large private) | Yes (listed); partial (large private) | No (single class) | Partial |
| Realization-based capital income tax | N/A | N/A | Partial (withholding) | Partial | Varies | No |
| Declared-value / COST (Posner and Weyl 2018) | No (forced sale) | Varies | No (self-assessed) | Partial | Varies | Partial |
| Property / cadastral tax | No (compulsory) | No (single class) | Partial (government appraisal) | Partial (taxpayer remits) | Partial (single class) | Partial |
| European wealth taxes (pre-repeal, varies) | No | No (base erosion) | No (self-reported) | No | Statutory yes (graduated); effective eroded by evasion | No |
| This paper | Yes | Yes | Yes, under open-refusal assessment | Yes, under claim-attached enforcement | Compliance-driven (flat statutory; effective increasing via bounded reserve and third-party verification) | Yes (Proposition S4 core); conditional (extensions) |

*Note:* Entries are coded relative to the paper's definitions of P1–P6. P5 is coded as statutory / compliance-driven progressivity. "Conditional" indicates dependence on the maintained benchmark $\pi = \tau$.

# S5. The Participation Margin: A Stylized Simulation

Section 7.1 of the paper concerns claims that cannot change form, and Section 7.3 an issuer that moves its registration. The model of Sections 4–6 concerns the margin where form is a choice: the wealth level at which a household begins to hold income-yielding registered assets instead of cash, durables, and similar stores of value; the decision of a private business to keep a formal cap table; and the issuer's choice of where to register. The simulation below illustrates the shape of that margin. Its parameters are not estimated, and its numbers should not be combined with those of Table 2 of the paper.

**Setup.** Suppose the economy has a unit mass of agents with allocable wealth drawn from a Pareto distribution with tail parameter $\alpha_w = 1.5$ and minimum wealth $w_{\min} = 1$. All claims have identical title dependence and institutional quality, so the environment collapses to a single-parameter registration advantage: $\Delta(\tau) = \Delta_0 - \tau$, with $\Delta_0 = y \cdot z\,(\Gamma_R(q) - \Gamma_N(q)) = 0.03$, a registration premium of 3 percentage points of annual real return. With $y = 0.07$, as in Section 7.1, this corresponds to a fraction $z\,(\Gamma_R - \Gamma_N)$ of 0.43, close to the higher of the two benchmark rates of Section 7.3. The fixed cost of registration is $K = 0.1$, and the reserve-opacity term is $\omega(n) = \gamma \sqrt{n}$ with $\gamma = 0.02$; both are assumptions. The premium is larger for claims where much of the value depends on enforcement against outsiders — listed equity, commercial real property, financial contracts — and smaller for claims with low title dependence, such as physical commodities and bearer assets.

Because $\omega'(0^+) = +\infty > \Delta$, the optimal non-covered reserve is always interior:

$$\bar{n}(\tau) = \frac{\gamma^2}{4\Delta(\tau)^2},$$

where $\Delta(\tau) = \Delta_0 - \tau$ and $\tau < \Delta_0$. The registration threshold is available in closed form:

$$w^*(\tau) = \left(\frac{\gamma + 2\sqrt{K\Delta(\tau)}}{2\Delta(\tau)}\right)^2.$$

The aggregate covered base for the Pareto distribution is

$$B(\tau) = 3\,[w^*(\tau)]^{-1/2} - \bar{n}(\tau)\,[w^*(\tau)]^{-3/2}.$$

Revenue is $\mathcal{R}(\tau) = \tau\,B(\tau)$. Table S3 reports illustrative values; $\mathcal{R}^*$ denotes maximal revenue.

Table: Table S3. Stylized simulation: reserve, threshold, base, and revenue

| $\tau$ | $\Delta(\tau)$ | $\bar{n}(\tau)$ | $w^*(\tau)$ | $B(\tau)/B(0)$ | $\mathcal{R}(\tau)/\mathcal{R}^*$ |
|:------|:------|:------|:------|:------|:------|
| 0.005 | 0.025 | 0.16 | 5.76 | 0.90 | 0.43 |
| 0.010 | 0.020 | 0.25 | 7.49 | 0.79 | 0.76 |
| 0.015 | 0.015 | 0.44 | 10.55 | 0.66 | 0.96 |
| 0.020 | 0.010 | 1.00 | 17.32 | 0.51 | 0.99 |
| 0.025 | 0.005 | 4.00 | 41.89 | 0.33 | 0.79 |

The revenue curve is single-peaked, with the maximum near $\tau \approx 0.018$ (about three-fifths of the registration premium $\Delta_0$), where the base is 56 percent of its zero-tax level. Below $\tau^{rev}$, the rate effect dominates. Above $\tau^{rev}$, the coverage effect dominates. Where the peak falls between zero and $\Delta_0$ depends on $K$ and $\gamma$: as both go to zero, every owner stays registered until the rate reaches the premium, and the peak approaches $\Delta_0$.

*Institutional quality shift.* A higher $\Delta_0$ — from better courts, stronger registries, or higher holding returns — shifts $\tau^{rev}$ rightward. At $\Delta_0 = 0.042$ revenue peaks near $\tau \approx 0.026$; at $\Delta_0 = 0.06$, near $0.038$. In each case the peak lies at about three-fifths of the premium, where the base is about 56 percent of its zero-tax level. Stronger institutions support higher revenue-maximizing rates, which illustrates Proposition S8.

For listed-equity-like claims with full capitalization, Proposition S7 implies that the same mechanics can be read in effective-rate space, with statutory-rate space obtained by the monotone remapping $\tau_{\mathrm{eff}} = \tau y/(y + \tau)$.

# S6. How Much of the Value of Private Firms a Register Would Carry

The equity of every private firm is in the base. For a corporation the tax replaces the corporate income tax; a partnership or an S corporation keeps its income tax, which is credited, and owes the shortfall where the register carries a value for the firm (Sections 2 and 7.2 of the paper). This section asks how far the values that open-refusal assessment puts on the register could lie from the value of private corporations and partnerships taken together. The result is a band, and the section gives its width. It supports the choice to keep the income tax of pass-through firms and credit it, and it explains the range that Table 2 of the paper reports for unlisted corporations. It is an illustration. It combines the calibration of the companion papers with tax data on firm size, and each input is stated so that a reader can change it. The code is posted with this supplement (`code/private_business_band.py`).

## S6.1 What Is Measured

The companion papers do not assume that a private firm has a true value. They work with the *clearing level*: the price per unit that continuous open testing would print. A value on the register can lie on either side of it.

*Below.* An understated value is corrected by an outsider who studies the firm and escrows a bid. If the owner refuses, the register value rises to the bid, and the owner pays the bidder a finder's charge at rate $\rho$ a year on the correction for as long as it lasts. An outsider bids only if the expected charge covers the cost of studying and bidding, $c + \ell$. A gap smaller than

$$\Delta^* = \frac{c + \ell}{\rho\,D_e}$$

therefore survives, where $D_e$ is the number of years the bidder expects to collect the charge (Demyanov 2026a, Proposition 10). The gap is a dollar amount.

*Above.* An overstated value is corrected by the owner, who runs an open offer below the register value; if no one buys, the value falls to the offer price. If the offer costs $\kappa$ per dollar of value, the owner tolerates an excess of up to $\kappa r/\theta$ of value, where $\theta$ is the tax rate and $r$ the discount rate (Demyanov 2026b, Section 7.1, where the bound is stated in logs as $u^* = \ln(1 + \kappa r/\theta)$). An owner who will not offer a block for sale cannot use this remedy and carries the excess.

The band for a firm with clearing level $V$ is therefore $[\,V - \Delta^*,\; V(1 + \kappa r/\theta)\,]$.

## S6.2 The Lower Gap by Firm Size

The companion reports the gap at $\rho = 0.6$ percent a year and $c + \ell \approx \$0.3$ million: 12 to 21 percent of a \$100 million asset, 2 to 4 percent of \$1 billion, and 0.2 to 0.5 percent of \$10 billion. It also reports how long a bidder expects to collect: one to two years on a correction 1 percent of value thick, and three to six years on one 30 percent thick. We interpolate between the midpoints of these two ranges, $D_e(x) = 6.64\,x^{0.323}$ with $x = \Delta^*/V$, and solve for $\Delta^*$ at each firm value $V$. Table S4 gives the result. The interpolation reproduces the three reported ranges. Below about \$7.5 million the whole value is less than the gap. No bid pays, and the firm draws none. The companion says the same of de minimis assets, which sit below the charge's entry threshold (Demyanov 2026b).

Table: Table S4. Lower gap by firm value

| Firm value (\$ million) | Gap (\$ million) | Gap (% of value) |
|:------------|:------------|:------------|
| Under 7.5 | whole value | 100 |
| 10 | 8.1 | 81 |
| 20 | 9.6 | 48 |
| 50 | 12.0 | 24 |
| 100 | 14.2 | 14 |
| 1,000 | 24.8 | 2.5 |
| 10,000 | 43.6 | 0.4 |

*Note:* $c + \ell = \$0.3$ million and $\rho = 0.6$ percent a year, as in the companion's calibration.

## S6.3 Firm Size and Value

Firm size comes from the Integrated Business Data of the Internal Revenue Service, which report, for each legal form, the number of returns, business receipts, and net income by size of business receipts (Luttrell, Treubert, and Parisi 2006). The classification by size of receipts is published for tax years 1998 to 2003, and we use the last. Table S5 gives the rows for S corporations and partnerships.


Table: Table S5. S corporations and partnerships by size of business receipts, tax year 2003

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
5. Legal forms are weighted by their shares of private business equity as the Survey of Consumer Finances measures it, because that is the measure in Appendix B of the paper. It includes the real estate and financial assets that a business holds. In the SCF, S corporations are worth \$5.3 trillion and private C corporations \$3.0 trillion in 2017, and noncorporate business \$20.2 trillion in 2018 (Campbell and Robbins 2022, Section 5). Noncorporate business includes sole proprietorships, whose SCF value is not reported separately there; we take 7 percent of the total and vary it between 5 and 10 percent in Table S7. The weights are then partnerships 63.9 percent, S corporations 18.6 percent, private C corporations 10.5 percent, and sole proprietorships 7.0 percent. A sole proprietorship is left out, because the rule puts no value on it. A business that an individual carries on without an entity is on no register, so there is no recorded interest that the owner could declare, sell in part, or refuse a bid for (Section 2 of the paper). The number of owners is not the reason: a corporation or a limited liability company with one owner is an entity with a recorded interest, and an outsider can bid for all of it or for a block, as for a parcel of real property (Demyanov 2026a). Shares below are of the value of the other three forms.

## S6.4 Results

Table S6 gives the lower gap by firm value in the worst case: no firm has a recorded sale, issuance, or pledge, and every owner keeps the register value at the bottom of the band.

Table: Table S6. Lower gap in the worst case, by firm value

| Firm value | Share of value (%) | Gap within group (%) | Contribution to the aggregate gap (points) |
|:------------------|:------------|:------------|:------------|
| Under \$7.5 million | 32.9 | 100.0 | 32.9 |
| \$7.5–\$20 million | 10.4 | 72.0 | 7.5 |
| \$20–\$63 million | 12.9 | 32.0 | 4.1 |
| \$63 million–\$1 billion | 21.7 | 9.6 | 2.1 |
| Over \$1 billion | 22.1 | 0.7 | 0.2 |
| All private corporations and partnerships | 100.0 | 46.8 | 46.8 |

The aggregate lower gap is 47 percent: in the worst case the register carries 53 percent of the value of these firms. About 70 percent of the gap comes from firms too small to draw a bid. Each of them is small, but together they hold 33 percent of the value. Among firms that draw a bid the register carries 79 percent of value, and among firms worth more than \$63 million, where the gap is at most 20 percent of value, 95 percent.

The result differs by legal form, because the forms differ in size. In the worst case the register carries 68 percent of the value of partnerships, 30 percent of the value of S corporations, and 4 percent of the value of private C corporations as proxied here, or 21 percent for corporations together. Firms worth more than \$63 million are 0.45 percent of partnerships and 0.12 percent of S corporations, and they hold 59 percent and 17 percent of the value of their forms. Firms that draw a bid are 3.5 percent of partnerships and 1.9 percent of S corporations.

The upper edge is narrow. With $\theta = 0.025$, $\kappa = 0.01$, and $r$ between 0.05 and 0.07, $\kappa r/\theta$ is between 2.0 and 2.8 percent.

Register values of these firms would therefore sum to between about 53 and 103 percent of their value. Private business equity is \$30.77 trillion in Appendix B of the paper, and the three forms hold 93 percent of it. A tax of 2.5 percent added to the income tax with no credit, which collects 1.84 percent of pre-tax value (Section 7.1 of the paper), would then collect between \$0.28 trillion and \$0.54 trillion a year, with \$0.53 trillion at full value. With the credit the amount is much smaller (Section S6.8).

Table 2 of the paper counts only the private firms that owe the tax in full. They are unlisted corporations that pay the corporate income tax, about 10.5 percent of private business equity. Partnerships and S corporations owe the shortfall after the credit, which Section S6.8 estimates. The proxy used here for them, the size distribution of S corporations with sales under \$50 million, puts 4 percent of their value on the register in the worst case. That proxy leaves out large unlisted corporations, which have recorded financing rounds and are large enough to draw bids. Table 2 of the paper therefore reports the collection from unlisted corporations as a range from zero to full value.

## S6.5 Sensitivity

Table: Table S7. Aggregate lower gap under other assumptions

| Assumption changed | Aggregate lower gap (%) |
|:------------------------------|:------------|
| None (baseline) | 47 |
| Value is 6 times net income | 50 |
| Value is 14.3 times net income (a 7 percent return) | 41 |
| Cost of a bid is \$0.1 million | 35 |
| Finder's charge is 1.2 percent a year | 40 |
| Sole proprietorships are 5 percent of the total | 46 |
| Sole proprietorships are 10 percent of the total | 47 |
| Legal-form weights for operating businesses only | 55 |

The result moves most with the cost of a bid, because that cost decides how small a firm can be and still draw one. It also depends on the weights. The last row uses the shares of Campbell and Robbins (2023), which leave out the real estate and financial assets held by noncorporate businesses and so give partnerships a weight of 48 percent in place of 64.

## S6.6 Checks Against Other Data

Three sources that play no part in the calculation give the same order of magnitude.

- In the Distributional Financial Accounts, the wealthiest 0.1 percent of households held 28 percent of equity in noncorporate business in 2024, and the wealthiest 1 percent held 53 percent (Board of Governors of the Federal Reserve System n.d.). In Table S6, firms worth more than \$63 million hold 44 percent of value and firms worth more than \$20 million hold 57 percent.
- In tax data for 2017, 33,231 partnerships, 0.9 percent of all, had assets of \$100 million or more (DeCarlo and Shumofsky 2019). Here 0.45 percent of partnerships are worth more than \$63 million.
- In Treasury data for 2010, businesses with more than \$10 million of total income earned 59 percent of the net income of S corporations and 90 percent of the net income of partnerships (Prisinzano et al. 2016, Table 2b). In the 2003 data used here, firms with receipts of \$10 million or more earned 45 percent and 77 percent. The later data are more concentrated in large firms, so Table S6 is likely to overstate the share of small firms and the gap.

## S6.7 Limits

- The size data are for 2003.
- The legal-form weights are SCF values for 2017 and 2018, and the share of sole proprietorships is assumed.
- Firm size is measured by business receipts. A partnership that mainly holds real estate has few receipts and is counted as small, although its main asset has a register value of its own, which makes the firm cheap to value. The calculation does not use this, and on this count it overstates the gap.
- One ratio of value to net income is applied to every firm, and net income in tax data depends on how owners pay themselves.
- The worst case has no events. A sale, an issuance, or a pledge puts a value on the register for a firm of any size.
- The cost of a bid is \$0.3 million for every firm. If it is lower for small firms, the gap is smaller (Table S7).
- The upper edge assumes that a markdown costs 1 percent of value. For a small firm it costs more, and the edge is wider.
- The lower gap here is the cost part only. The companion adds an information part, the distance between an outsider's best estimate and the level a test would print, and it is left out.

The band describes how wide the range of register values can be. It does not forecast where in that range values will fall.

## S6.8 What Businesses Taxed Through Their Owners Would Owe After the Credit

Under Section 2 of the paper, a business taxed through its owners is in the base at $\tau$, with the income tax that its owners pay on its profit credited: it pays the difference when $\tau$ on the register value of its equity exceeds that income tax. This section estimates those payments for partnerships and S corporations from tax data for 2022. It is an illustration on the same footing as the rest of the section. The code is posted with this supplement (`code/passthrough_difference.py`).

*Data.* The Internal Revenue Service reports partnerships by size of total assets, for all partnerships and separately for those in finance and insurance and in real estate and rental and leasing (Internal Revenue Service 2024, Tables 15 to 17), and S corporations by size of business receipts (Internal Revenue Service n.d., Table 3.2). The figures cover all owners, not households alone. Three groups are formed. S corporations filed 5.3 million returns with total net income of \$0.92 trillion. Operating partnerships, those in all sectors other than the two named, filed 1.8 million returns with net income of \$0.73 trillion. Real estate partnerships filed 2.3 million returns and held \$11.3 trillion of assets; their net income was \$0.04 trillion before gains on property sold and \$0.41 trillion after them. Partnerships in finance and insurance held \$30.9 trillion of assets and are left out. That sector contains the investment funds, and a fund that holds only registered claims can elect conduit status, which disregards its equity (Definition S11).

*Value.* For S corporations and operating partnerships, value is 8 times net income, as in Section S6.3. For real estate partnerships net income is no guide to value, because depreciation absorbs most of it. Their equity is taken as 70 percent of total assets, the share of their real estate that nonfinancial noncorporate businesses own net of mortgages in the Financial Accounts: \$17.3 trillion of real estate against \$5.2 trillion of mortgages at the end of 2022 (table B.104, the table behind Appendix B.6 of the paper). Assets in tax data are at book value, so this is likely to understate equity where property has appreciated. Within a size class firms follow the power law of Section S6.3, and value and income are spread in proportion to size.

*Register value.* In the worst case a firm's register value is its value less the lower gap of Table S4. The other case puts every firm on the register at full value.

*Owners' tax.* Owners of partnerships paid 15.9 percent of partnership income in federal income tax in 2011 (Cooper et al. 2016), and that rate is applied to total income minus total deductions. Owners of S corporations paid 23.1 percent of S corporation income in 2018 to 2021, weighted by dollars (Goodman, White, and Whitten 2024).

*Payment.* A firm with register value $R$ whose owners pay $T$ owes $\tau R - T$ if that is positive. The payment lowers the value of the firm, so it collects the share $y/(y+\tau)$ of that amount, 74 percent at $y = 0.07$, as in Section 7.1 of the paper.

Table: Table S9. Payments after the credit for the owners' income tax, tax year 2022

| Group | Value (\$ trillion) | Register carries, worst case (%) | Owners' income tax (\$ billion) | Payment, worst case (\$ billion) | Payment, full value (\$ billion) |
|:-------------------------|:---------|:-----------|:-----------|:-----------|:-----------|
| S corporations | 7.3 | 35 | 211 | 0 | 0 |
| Operating partnerships | 5.9 | 67 | 121 | 21 | 27 |
| Real estate partnerships | 7.9 | 63 | 66 | 80 | 118 |
| Total |  |  |  | 101 | 145 |

After the credit these firms owe \$0.10 to \$0.15 trillion a year. S corporations pay nothing: at 8 times net income, $\tau$ on value is 20 percent of income, and their owners pay 23.1 percent. Operating partnerships pay little, because 20 percent stands against 15.9, and only firms whose register value is close to full value pay; in the worst case about 11,000 do. Four-fifths of the total comes from real estate partnerships, whose taxable income is small beside their equity: $\tau$ on that equity is \$0.20 trillion, and their owners pay \$0.07 trillion.

The part from real estate partnerships is an upper bound. The property already bears $\tau$ as real property, so the payment is a second layer, and owners who do not need the partnership can hold the property directly (Section S1.5). A partnership that collects rent cannot become a holding conduit instead, because rent is outside the safe harbor (remark on the conduit boundary in Section S1.1). If every such partnership were dissolved, the total would be \$0.02 to \$0.03 trillion.

Two groups are not in the table. Listed trusts and partnerships would pay at most about \$0.03 trillion a year (Section S1.5). Finance and insurance partnerships, valued at total assets, would pay about \$0.4 trillion if none elected conduit status.

The 2022 data also give a check on Section S6.4, which rests on data for 2003. In the worst case the register carries 35 percent of the value of S corporations, against 30 percent there, and 67 percent of the value of operating partnerships, against 68 percent for all partnerships.


Table: Table S10. Payments after the credit under other assumptions

| Assumption changed | Worst case (\$ billion) | Full value (\$ billion) |
|:--------------------------------------------|:-----------|:-----------|
| None (baseline) | 101 | 145 |
| Value is 6 times net income | 85 | 126 |
| Value is 10 times net income | 120 | 178 |
| Value is 14.3 times net income (a 7 percent return) | 183 | 307 |
| Real estate equity is 50 percent of assets | 72 | 105 |
| Real estate equity is 90 percent of assets | 133 | 186 |
| Owners of partnerships pay 12 percent | 116 | 165 |
| Owners of partnerships pay 20 percent | 88 | 125 |
| Owners of S corporations pay 15.2 percent | 106 | 177 |
| Cost of a bid is \$0.1 million | 118 | 145 |

*Note:* 15.2 percent is the average over S corporations with each firm weighted equally (Goodman, White, and Whitten 2024).

The estimate has limits of its own.

- The rate for partnerships is for 2011, before the deduction for qualified business income lowered what owners pay (26 U.S.C. §199A). A lower rate raises the payments (Table S10).
- To the extent that the rate reflects corporate income tax paid by partners that are corporations, repeal of that tax lowers what counts toward the charge and raises the payments.
- One ratio of value to income is applied within a group. A firm with little profit and a high value, the case in which the shortfall is largest (Section 7.2 of the paper), is not captured, and on this count the estimate is too low.
- The equity of real estate partnerships rests on book assets and one equity share (Table S10).
- The count holds the form of every firm fixed.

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

Allingham, M.G. and Sandmo, A., 1972. Income tax evasion: A theoretical analysis. *Journal of Public Economics*, 1(3–4), pp. 323–338.

Board of Governors of the Federal Reserve System, n.d. Distributional Financial Accounts: share of equity in noncorporate business held by the top 0.1 percent and by the top 1 percent of households by wealth. Retrieved from FRED, Federal Reserve Bank of St. Louis, series WFRBSTP1290 and WFRBST01125.

Bureau of Economic Analysis, n.d. Gross domestic product, annual, current dollars (National Income and Product Accounts, Table 1.1.5). Retrieved from FRED, Federal Reserve Bank of St. Louis, series GDPA.

Campbell, C. and Robbins, J.A., 2022. The value of private business in the United States. Working paper, University of Illinois at Chicago, draft of August 31, 2022.

Campbell, C. and Robbins, J.A., 2023. The value of private business in the United States. Working paper, University of Illinois at Chicago, January 2023. A revised version appeared in the *Journal of Public Economics*, 249, 2025.

Cooper, M., McClelland, J., Pearce, J., Prisinzano, R., Sullivan, J., Yagan, D., Zidar, O. and Zwick, E., 2016. Business in the United States: Who owns it, and how much tax do they pay? *Tax Policy and the Economy*, 30(1), pp. 91–128.

DeCarlo, R. and Shumofsky, N., 2019. Partnership returns, tax year 2017. *Statistics of Income Bulletin*, Fall 2019. Internal Revenue Service.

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

Prisinzano, R., DeBacker, J., Kitchen, J., Knittel, M., Nelson, S. and Pearce, J., 2016. Methodology to identify small businesses. Office of Tax Analysis Technical Paper 4 (Update), U.S. Department of the Treasury, November 2016.

Saez, E. and Zucman, G., 2019. Progressive wealth taxation. *Brookings Papers on Economic Activity*, Fall 2019, pp. 437–511.

Saez, E. and Zucman, G., 2022. A wealth tax on corporations' stock. *Economic Policy*, 37(110), pp. 213–227.

U.S. Department of the Treasury, 2026. *Financial Report of the United States Government, Fiscal Year 2025*. Notes to the financial statements, Note 12, Federal debt and interest payable. Washington, DC: Bureau of the Fiscal Service.

Walker, P., 2026. VC startup fundraising benchmarks from 1000 rounds. Carta Data, July 10, 2026. https://carta.com/data/linkedin-vc-fundraising-benchmarks-2026/.

**Legal authorities.** U.S. Const. art. I, §2, cl. 3, and §9, cl. 4, on direct taxes; *South Dakota v. Dole*, 483 U.S. 203 (1987), and *National Federation of Independent Business v. Sebelius*, 567 U.S. 519 (2012), on conditions attached to federal funds; *New York v. United States*, 505 U.S. 144 (1992), and *Printz v. United States*, 521 U.S. 898 (1997), on federal commands to states; Corporate Transparency Act, 31 U.S.C. §5336; Financial Crimes Enforcement Network, interim final rule of March 26, 2025, and final rule published in the Federal Register on August 14, 2026 (FR Doc. 2026-16576), on beneficial ownership information reporting; Internal Revenue Code, 26 U.S.C. §11(b), on the corporate income tax rate, §§243 and 1504, on dividends received and affiliated groups, §1, on individual income tax rates, §199A, on the deduction for qualified business income, §§856 and 857, on real estate investment trusts, §§985 and 988, on the functional currency and transactions in other currencies, §882, on the tax on income of foreign corporations connected with a United States business, §1361, on eligibility to be an S corporation, §7701(a)(4), on domestic corporations, §7704, on publicly traded partnerships, and §7874, on expatriated entities and their foreign parents.
