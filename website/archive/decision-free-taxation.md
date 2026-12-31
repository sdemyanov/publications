# Decision-Free Taxation: A Formal Proof

Sergey Demyanov, PhD

Independent Researcher

sergey@demyanov.net

February 2026

## Abstract

Every existing system for taxing income or returns requires agents to report those quantities — a self-reported process that concentrates evasion where third-party verification is absent (Allingham and Sandmo 1972; Kleven et al. 2011). This paper constructs a tax mechanism that eliminates self-reporting entirely by shifting the tax base from income to third-party-verified positions — bank account balances and registry records — where six instruments (τ, δ, β, σ, ρ, θ) attach automatically at two perimeters — checking-to-savings (domestic) and domestic-to-foreign (international). Registration is voluntary but structurally dominant: unregistered assets carry no enforceable ownership title, so rational agents self-select into disclosure. No taxpayer files a tax return, computes tax liability, or remits payment. We prove three results: (1) closure — five storage types, five agent types, and seven primitives exhaustively classify all positions and actions available in a modern economy, every cell is priced, and no sequence of intermediate steps reduces cost; (2) instrument sufficiency — three parameters are structurally necessary, three provide independent policy control; (3) freedom sufficiency — every feasible allocation is reachable. Corollaries establish no evasion path (jointly with the companion monetary architecture for fixed nominal claims), decision-free collection, agent self-classification, Diamond–Mirrlees production efficiency, flow progressivity with stock proportionality, and capital structure neutrality at proposed calibration.

**JEL codes:** H21, H24, H26, D82, C72

**Keywords:** tax design, mechanism design, compliance, wealth taxation, property rights, production efficiency, decision-free taxation

## 1. Introduction

Every existing system for taxing income or returns requires agents to measure and report those quantities. Allingham and Sandmo (1972) showed that a rational taxpayer facing this requirement treats compliance as a gamble: the benefit of underreporting weighed against the probability of detection and the magnitude of the penalty. The only mechanism that reliably collapses evasion is third-party information reporting — removing the taxpayer from the reporting chain entirely (Slemrod 2019). Kleven et al. (2011) confirmed this empirically: evasion on third-party-reported income was approximately 0.3%, versus 10–20% on self-reported income. Yet every income tax retains a self-reported residual — partnerships, pass-throughs, offshore structures — precisely where evasion concentrates. This paper proves the formal properties of a tax architecture that eliminates the self-reported residual entirely.

The architecture operates on two perimeters — a transactional perimeter separating checking accounts from savings accounts, and a country perimeter separating domestic from foreign agents — using six instruments (τ, δ, β, σ, ρ, θ) that attach to third-party-verified positions rather than self-reported flows. Every individual and business holds a checking account for transactions; value crosses to savings accounts (paying a one-time boundary tax β) for long-term accumulation. A uniform wealth tax τ applies to all registered assets except fixed nominal dollar claims. Under the companion monetary architecture (Demyanov 2026c), fixed nominal dollar claims bear the same statutory burden through legislated dilution of the dollar unit at rate τ — exempting them from statutory τ prevents a second levy on debt claims while preserving debt-financed production at market real rate r. A carrying cost δ, set by the Federal Reserve, accrues on idle holdings in checking. Tariffs σ and a cross-border carrying cost ρ price the country perimeter. A reserve ratio θ provides financial stability.

The architecture eliminates the compliance decision through two design choices. First, it taxes positions (β at the boundary, τ on the stock) rather than income — shifting the observable from self-reported flows to bank balances and registry records that third parties already maintain. Second, asset registration is voluntary but structurally dominant: unregistered assets carry no enforceable ownership title (Lemma 1), so rational agents self-select into disclosure (Lemma 3). The architecture does not pose the canonical incentive-compatibility problem of optimal income taxation, because income is not the tax base. Because income is never observed or taxed, the information rents inherent in income taxation (Mirrlees 1971) do not arise — the architecture sidesteps the optimal income tax problem by changing the tax base.

We enumerate all forms value can take (five storage types), all agents that can hold value (five agent types), and all actions agents can perform (seven primitives). We then prove the system is closed — the classification is exhaustive (no position or action exists outside the system), every cell is priced, new positions are immediately priced, and transition costs are additive and non-negative. For non-nominal claims, no sequence of actions — however complex — produces an untaxed path to wealth accumulation; for fixed nominal dollar claims, the result is completed jointly with the companion monetary architecture (Demyanov 2026c). The proof relies on six assumptions stated explicitly in Section 7: parameter calibration, rationality, sufficient market participation, statutory dilution of fixed nominal dollar claims under the companion monetary architecture, competitive domestic credit markets, and savings-rate monotonicity. The core closure and no-evasion results rely on the first three assumptions; the fourth completes the result for nominal claims; the fifth supports production efficiency; the sixth supports flow progressivity. The architecture's economic motivation, policy implications, calibration, and relationship to the optimal taxation literature are developed in the companion paper (Demyanov 2026b). The present paper is strictly the formal argument.

Corollaries establish no evasion path (jointly with the companion monetary architecture for fixed nominal claims), decision-free collection, agent self-classification, Diamond–Mirrlees production efficiency under competitive credit markets, flow progressivity with stock proportionality, and capital structure neutrality at proposed calibration.

## 2. Definitions

Definition 0 (Value). A unit of value is any dollar-denominated holding or claim. The architecture recognizes value only in bank account balances (S_C, S_S, valued at par) and registered assets (S_R, valued under Rule 1 per Definition 1). Unregistered holdings (S_U, S_$) exist but carry no recognized value for any purpose within the architecture. Every recognized unit of value is in exactly one storage type (Definition 2) and has exactly one agent type (Definition 3) at any moment.

Definition 1 (Registered asset). A unit of value is a registered asset if it is registered for ownership title enforcement in a third-party registry visible to the state — and it is not a bank account balance. Title enforcement registries are those through which US courts adjudicate ownership claims, including: equity registries (SEC-registered exchanges, transfer agents, depositories), land title registries (county recorders), brokerage accounts, contract registries, and any registry established for the purpose of recording enforceable ownership of a specific asset (e.g., a movable-asset title registry for vehicles, aircraft, or equipment whose owners elect title enforcement).

Definition 2 (Storage types). Every unit of value is in exactly one of five storage types at any moment:

S_C — checking account balance (bank deposit, transactional) S_S — savings account balance (bank deposit, accumulation) S_R — registered asset (ownership recorded in third-party registry) S_U — unregistered asset (physical goods, unpegged crypto, precious metals) S_$ — physical currency

Definition 3 (Agent types). Every unit of value has exactly one owner, classified as one of five agent types:

Listed company — business entity with securities listed on a US national securities exchange Private company — business entity without listed securities Individual — natural person, domestic Government — federal, state, or local government entity Foreigner — any agent not classified as one of the above four

Definition 4 (Share classification). Shares of a business entity are either owner shares or floating shares. Owner shares are registered by name, carry decision rights, and count toward the majority determination in Definition 7. Floating shares trade freely on open markets, carry no decision rights, and do not count toward Definition 7. Only listed companies may issue floating shares; all shares of private companies are owner shares. An owner of a listed company may sell shares to the open market, converting them from owner to floating. A holder of floating shares may register them by name, converting them to owner shares — this is the act that can trigger reclassification under Rule 21.

Definition 5 (Family unit). A family unit consists of domestic persons related by marriage, direct lineal descent, or legal adoption. Marriage to a domestic person, recognized by the government, constitutes financial immigration — the foreign spouse is reclassified as domestic and may open checking and savings accounts (Rule 17). A child is domestic if at least one parent is domestic. Divorce dissolves the family unit between the former spouses. A court determines the ownership division; this recognition triggers no instruments.

Definition 6 (Control). Let G be any set of family units (Definition 5), or the government.

Control — base case. G controls a business entity E at level 0 if the aggregate owner shares held directly by members of the family units in G (or by the government) constitute a majority of E's outstanding owner shares.

Control — inductive step. G controls E at level k if the aggregate owner shares held by members of the family units in G (or by the government) and by all entities controlled by G at levels 0 through k−1 constitute a majority of E's outstanding owner shares.

The induction terminates: the set of entities is finite, each level can only add entities not previously controlled, and if no new entity is added the process halts.

A business entity may be controlled by multiple groups. Two business entities are under common control if there exists a group that controls both. Common control between two entities is computable in linear time: the set of family units holding owner shares in both entities is the only candidate group, since a family unit absent from either registry contributes nothing toward majority in that entity; summing their aggregate holdings in each entity and checking both exceed 50% is sufficient. N is bounded: applicable securities law limits the number of owner shareholders of private entities.

Definition 6 applies to all business entities regardless of jurisdiction — common control may span the country perimeter. Control is observable: owner shares are registered by name (Definition 4), family units are recognized by government records (Definition 5), and ownership fractions are computable from the same registries used for the domestic entity classification (Definition 7).

Definition 7 (Domestic entity). A business entity is domestic if it is under control (Definition 6) by the set of domestic family units (Definition 5). All other entities are foreign. An individual is domestic or foreign as defined by applicable nationality and residency law — the architecture requires only that the classification be binary and exhaustive. The country perimeter separates domestic from foreign agents and is priced by σ (one-time, on inbound transactions) and ρ (continuous, on cross-border receivables).

Definition 8 (Transactional perimeter). The transactional perimeter comprises all checking accounts (S_C) held by all domestic agents — listed companies, private companies, and individuals. Transactions within the transactional perimeter bear no instruments. The boundary between the transactional perimeter and savings accounts is priced by β (one-time, on exit) and δ (continuous, on assets remaining inside whose issuer is outside the perimeter — per Rule 6).

## 3. Primitives

Every possible action reduces to one of seven primitives. We use primitives in the computer science sense — irreducible atomic actions from which all complex economic actions are composed.

1\. Transact — send or receive value with any agent: buy, sell, exchange, lend, borrow, invest, gift, bequeath, pay fees, or receive transfers (including government benefits) at any price or without consideration (a cell in the transfer/loan table). 2. Choose transfer or loan — select between the two values in a transfer/loan table cell. A loan may be written off at any time (Rule 10). 3. Choose to hold — maintain value in a storage type (a cell in the holding cost table). 4. Choose account type — open, close, or move value between own accounts (checking, savings, foreign), subject to Rule 3 restrictions. Opening an account is costless; costs attach when value enters per the transfer/loan table. 5. Create, dissolve, or merge a business entity — a new agent enters or exits the system (Rules 14, 20). The agent may choose any ownership structure, jurisdiction of registration, and ownership distribution. All subsidiaries of domestic entities are domestic regardless of jurisdiction (Definition 7, Rule 11). 6. Create, destroy, register, or deregister assets — issue or retire securities, build or demolish physical structures, register or deregister intellectual property, register an existing unregistered asset (bearing the registration cost table fee), deregister a registered asset (requiring zero Rule 1 value per Rule 13), reclassify shares between owner and floating (Definition 4), or any other action that adds or removes an asset from S_R (Rule 13). Minimum owner share requirements are determined by applicable corporate governance statutes. 7. Change agent type — move to a different row in the same two tables: Individual ↔ Foreigner (emigration/immigration) Listed ↔ Private (listing/delisting) Domestic ↔ Foreign (passive reclassification of entities — Rule 21) Marry / Divorce (form or dissolve a family unit — Definition 5) Birth / Adoption (new family member — Definition 5) Death (Rule 15 — forced liquidation and distribution) Bankruptcy (Rule 19 — forced liquidation, agent persists)

## 4. Rules

Valuation

Rule 1 (Valuation). The value of any registered asset is the price of the last offer — accepted or rejected — made by any side, provided applicable offer time window requirements are satisfied.

Listed securities. Continuous market trading satisfies this — every trade updates the assessed value.

Real property and other infrequently traded registered assets. A standardized offer window (proposed: 90 days) applies: the window opens at the moment an offer is made, and the highest qualified bid received within the window becomes the new assessed value whether or not the owner accepts the sale. A bid is qualified if the bidder demonstrates ability to close — proof of funds or a binding financing commitment.

Scope of offers. A Rule 1 offer on a registered asset is an offer on that asset only. Other assets associated with the registered asset — whether unregistered (S_U) or independently registered (S_R) — are not conveyed unless separately agreed. The seller may remove, strip, relocate, or independently transfer any asset not included in the offer prior to transfer.

Private company equity. The assessed value of a private business entity is determined by three channels. Let α (proposed: 5%) denote the ownership change threshold. (i) Completed transactions: the assessed value is the weighted-average transaction price of the most recent α of outstanding shares that changed ownership; each share counts only toward its first transfer within the window. (ii) Unaccepted inbound offers: an offer to purchase at least α of outstanding shares, if rejected, updates the assessed value upward to the offer-implied valuation. (iii) Unaccepted outbound offers: if the company offers to sell at least α of outstanding shares and no buyer purchases within the standard 90-day offer window, the offered price becomes the new assessed value — the market has confirmed the company is worth no more than this.

Bank balances are registered claims valued at par by definition. Liens and pledges on registered assets may be recorded in the same registries — this is informational and does not change any instrument, storage type, or cost.

Transactions between entities under common control (Definition 6) do not constitute offers for purposes of assessed value.

Rule 2 (Net value transfer). All instruments in the transfer/loan table (Section 6) apply to the net transfer of value, not to gross transaction amounts. Only registered assets (Definition 1) carry Rule 1 values; unregistered assets have no recognized value for net transfer calculations. A sale updates the Rule 1 price to the highest qualified bid received within the offer window. If the owner accepts a lower bid, the difference between the highest qualified bid and the accepted price is treated as a net transfer of value from seller to buyer, bearing β. The net value transfer on any transaction is the difference between the Rule 1 values on each side. For a sale at the current Rule 1 price, the net transfer is zero. Transfers without consideration (gifts, bequests) have a net transfer equal to the asset's current Rule 1 value. Transfers within a family unit (Definition 5) between domestic accounts have zero net value regardless of consideration. Net value may be reduced only by two government-verified offsets: the Rule 1 value of a registered asset transferred in exchange, or family unit status as recognized by government records. No self-reported offset is permitted.

Transactions between entities under common control (Definition 6) must also have zero net value. Since price discovery cannot apply — both sides are directed by the same controller — zero net value is enforced by compensating share issuance: the receiving entity must issue owner shares to the transferring entity, or cancel existing shares held in the transferring entity, to restore zero net value (Rule 22(b)). Ownership between commonly controlled entities must form a directed acyclic graph. If compensating share issuance would complete a cycle of any length, the cycle is netted: the link with the smallest Rule 1 value determines the cancellation amount, and that value is cancelled from every link — converted to ownership percentage at each entity using that entity's Rule 1 valuation. These transactions generate no Rule 1 price signal.

Account Structure

Rule 3 (Account restrictions).

~~~
 Agent Type                               Checking                   Savings                Foreign

 Listed company                                                      —                      —

 Private company                                                     —                      —

 Individual

 Government                               —

 Foreigner                                —                          —
~~~

Value in a foreign account operates under foreign-column rules: transfers to fund the account bear the applicable instruments from the transfer table, but once funded, transactions with other foreign agents follow the Foreigner→Foreigner row (σ/ρ). Domestic business entities (listed and private) may not hold foreign accounts; all foreign transactions are conducted from their checking accounts.

Rule 4 (Individual asset terms). Individuals may choose whether to hold registered assets on checking-account terms (δ continuously, no β on entry) or savings-account terms (β on entry, no δ). The choice governs the holding cost on the asset only — all cash income generated by the asset (rent, interest, dividends, royalties) is paid to the individual's checking account. The same transfer rules apply. Lemma 2 ensures savings terms are strictly preferred at calibrated rates.

Instrument Applicability

Rule 5 (β on all savings entry). Every net transfer of value into a non-checking account bears β, withheld by the recipient's bank at the moment of deposit, regardless of the source, the sender's listing status, or whether the recipient is an individual, government, or foreign entity. Savings-to-savings transfers are permitted but priced at β on the net value transferred.

Rule 6 (δ applicability). δ accrues on all assets held in checking accounts or on checking-account terms (Rule 4) whose issuer is not a domestic checking account holder. Intra-perimeter receivables — where both issuer and holder are domestic checking account holders — are exempt. Individual savings accounts do not bear δ.

Rule 7 (Physical currency). Physical currency may only be withdrawn from and deposited into checking accounts. Withdrawing physical currency does not change the carrying cost — the deposit remains on the bank's balance sheet, bearing ≈τ + δ whether held as a balance or as cash.

Rule 8 (Bank reserves). Required reserves (θ × eligible deposits) held by depository institutions at the Federal Reserve are exempt from δ. Only excess reserves bear δ. θ is an existing statutory instrument (Regulation D), set by the Fed — banks cannot increase their required reserves to shelter capital from δ.

Transfer Rules

Rule 9 (Family transfers). Transfers within a family unit (Definition 5) between domestic accounts have zero net value under Rule 2. Transfers to foreign accounts bear full table costs regardless of family relationship. All family members are domestic by construction; cross-border family transfers do not arise within the domestic perimeter. All subsequent transfers between former spouses after divorce are between non-family individuals at standard table costs.

Rule 10 (Loan forgiveness). When a lender forgives a loan, the outstanding balance is treated as a transfer from the lender to the borrower at the moment of forgiveness — bearing the instruments applicable to that cell in the transfer/loan table. A loan written down to zero is a full transfer. Partial write-downs are partial transfers. Default is involuntary forgiveness — same treatment.

International

Rule 11 (Foreign-registered domestic entities). A subsidiary registered abroad is classified as domestic per Definition 7. Transfers between a domestic entity and its domestic subsidiary are intra-perimeter and bear no instruments. The subsidiary bears β + σ on transfers to, and δ + ρ on loans to, foreign agents in its jurisdiction of registration.

Rule 12 (σ and ρ applicability). σ applies to all transfers crossing the country perimeter and to intra-foreign transfers settled through the domestic dollar settlement system, withheld by the settling bank at the moment of payment settlement.

ρ accrues on receivables of domestic agents against foreign obligors and on intra-foreign receivables recorded, serviced, or custodied within the domestic-recognized claim infrastructure, collected by the custodian or designated servicing intermediary responsible for recording or administering the receivable.

For this purpose, a receivable is within the domestic-recognized claim infrastructure when it is recorded, serviced, or custodied by an intermediary subject to domestic law and capable of recognizing and implementing legal determinations affecting the claim.

Asset Lifecycle

Rule 13 (Asset creation and registration). Any agent may register new assets in the United States. Registration bears the one-time fee specified in the registration cost table (Section 6). The registrant declares the initial Rule 1 value — registration is effectively an offer for sale at the declared value, which immediately opens the Rule 1 offer window. The registration fee is assessed on the discovered value (the highest qualified bid received within the window, or the declared value if no higher bid is received). A registered asset may be deregistered only if its Rule 1 value is zero — the asset must be offered at zero and receive no qualified bid within the applicable offer window. Destroyed registered assets (demolition, IP expiration, security retirement) cease to exist and are removed from the tax base. Deregistered assets move from S_R to S_U and lose enforceable ownership title — deregistration requires zero Rule 1 value (Rule 13), so no recognized value escapes the tax base through either path. Reclassification of shares between owner and floating (Definition 4) is not creation or destruction — it changes the share's category but not its existence. Unregistered assets receive basic property protections (theft, fraud) but no government enforcement of ownership title; adjudication of ownership disputes, encumbrance, and revenue claims requires registration.

Entity and Agent Lifecycle

Rule 14 (Entity dissolution). On dissolution of a business entity, all assets are distributed to owners through the transfer/loan table. Checking account balances are transferred to each owner's checking account at 0/0 (intra-perimeter). Registered assets are sold (triggering Rule 1 price discovery) and proceeds distributed, or transferred in-kind to owners' checking accounts at Rule 1 values (intra-perimeter for domestic owners). Any remaining liabilities are settled before distribution.

Rule 15 (Death and inheritance). On death, the decedent's accounts are frozen. All registered assets must be sold or offered for sale within a standardized window (triggering Rule 1 price discovery). Proceeds and account balances are distributed to heirs. Intra-family distributions (Definition 5) have zero net value — no instruments apply. Transfers to non-family heirs bear standard table costs. In all cases, family transfers have zero net value (Definition 5); transfers to non-family heirs bear β. Once all registered assets have been sold or offered for sale within the applicable Rule 1 window and all proceeds distributed, all of the decedent's accounts are closed. Foreign business entities follow the dissolution process under Rule 14.

Rule 16 (Delisting). On delisting, the entity is immediately reclassified as private and moves to the Private row in both tables. Floating shares cease to trade on public exchanges. The only remaining operation available to floating shareholders is to sell their shares back to the company at the Rule 1 value in effect at the time of delisting. The exchange is at fair price — zero net value under Rule 2 — so no β is triggered. Proceeds remain in the holders' accounts.

Rule 17 (Immigration and emigration). On immigration, the individual opens domestic checking and savings accounts. Transfers from foreign accounts to checking bear no cost (Foreigner→Checking = 0/0); transfers to savings bear β (Rule 5). On emigration, the bank opens a foreign account if one does not already exist, transfers all value from domestic checking and savings accounts bearing β + σ, and closes the domestic accounts.

Rule 18 (Nonprofit entities). A nonprofit is a private company with the government as 100% owner, carrying no government obligations. Nonprofits operate under the same rules as business entities: they hold checking accounts, bear δ on idle assets and applicable registered assets per Rule 6, and bear τ on registered assets other than fixed nominal dollar claims. Nonprofits may not issue securities. Equity dilution under τ is therefore a null operation — there are no ownership units to dilute. On dissolution, proceeds are distributed to the government as sole owner under Rule 14.

Rule 19 (Personal bankruptcy). On court-ordered bankruptcy, all non-exempt registered assets must be sold or offered for sale (triggering Rule 1 price discovery). Proceeds are distributed to creditors as standard transfers through the transfer/loan table. Discharged debt is treated as loan forgiveness under Rule 10. Exemptions are determined by applicable law. The individual's accounts remain open; the agent continues under the same table rules.

Rule 20 (Merger and acquisition). When one entity acquires another, the consideration — checking account balances, securities, or both — is a standard exchange valued under Rules 1 and 2. As with delisting (Rule 16), security holders are obligated to accept the exchange. Securities received in exchange are delivered to the same account type that held the original securities; no account-type change is triggered by the exchange. The absorbed entity follows the dissolution process under Rule 14.

Rule 21 (Entity reclassification). A business entity is either foreign or domestic (listed or private) — mutually exclusive. Reclassification triggers at the moment a transfer or registration of owner shares (Definition 4) causes the entity to gain or lose domestic status under Definition 7. To foreign: follows the emigration process under Rule 17 — checking balances transferred to a foreign account bearing β + σ, checking account closed. To domestic: foreign account balances transferred to a new checking account at 0/0 (Foreigner→Checking), foreign account closed per Rule 3. Subsidiaries that lose domestic status through the same mechanism are reclassified through the same process.

Rule 22 (Common control). The architecture recognizes two economic units within which transfers have zero net value and generate no price signals: family units (Definition 5) and commonly controlled entities (Definition 6).

(a) Consolidated prohibitions. Any prohibition that applies to a business entity extends to all entities under common control with it. Entities under common control retain independent agent-type classifications (listed/private, domestic/foreign), independent account structures, independent Rule 1 valuations, and independent τ obligations.

(b) Intra-group transfers. Transfers between entities under common control must have zero net value (Rule 2) and generate no Rule 1 price signal (Rule 1). When entity X transfers value to entity Y under common control, entity Y must issue owner shares to entity X equal in Rule 1 value to the value transferred — executed by the registry at the moment of transfer, requiring no action by any agent. Ownership between commonly controlled entities must form a directed acyclic graph. If share issuance would complete a cycle of any length, the cycle is netted: the link with the smallest Rule 1 value determines the cancellation amount, and that value is cancelled from every link in the cycle — converted to ownership percentage at each entity using that entity's Rule 1 valuation. Executed by the registry at the moment of issuance. Entity X's balance sheet value is preserved.

(c) Restrictions on net value outflows to owner shareholders. A business entity may not make net value transfers (Rule 2) to any of its owner shareholders, to any member of an owner shareholder's family unit (Definition 5), or to any entity controlled (Definition 6) by any group of its owner shareholders' family units, except for distributions and compensation for services rendered to that entity. This restriction applies regardless of whether the group controls the company itself. Net value is determined by Rule 1 assessed values — if the entity pays above Rule 1 value for an asset, the excess is a net transfer. Consumption of goods or services through the entity in the ordinary course of business is not a transfer — the value is consumed, not accumulated (Lemma 5).

(d) Own-share restriction. Neither a company nor any entity controlled (Definition 6) by any group of its owner shareholders' family units may: purchase that company's owner shares from its owner shareholders, accept such shares as collateral for loans, or extend loans to its owner shareholders — except for distributions and compensation for services rendered to that company. This restriction applies regardless of whether the group controls the company itself. Listed companies may acquire their own floating shares only through the open market.

Rule 23 (Market settlement). Listed securities trade on public exchanges. Settlement is same-layer: assets purchased with checking funds are delivered to the buyer's checking account; assets purchased with savings funds are delivered to the buyer's savings account. The seller receives proceeds in the same account type from which the shares were sold. All market transactions are exchanges of equal value — no instruments apply (Rule 2).

## 5. Instruments and Collection

Six parameters.

~~~
 Parameter    Description                                                                 Set By     Proposed
                                                                                                     Rate

 τ (tau)      Uniform statutory wealth tax on all registered assets except fixed nominal   Congress   2.5%
              dollar claims

 β (beta)     Accumulation tax on net value transfers into non-checking accounts          Congress   27%

 σ (sigma)    Tariff on purchases from foreign entities                                   Congress   TBD

 δ (delta)    Carrying cost on applicable assets (per Rule 6)                             Fed        2.5%

 ρ (rho)      Carrying cost on cross-border receivables                                   Fed        TBD

 θ (theta)    Reserve ratio for depository institutions (per Rule 8)                      Fed        TBD
~~~

Instrument pairs. Each recipient account type has a Congressional fee (one-time transfer) and a Fed rate (continuous loan):

~~~
 Recipient Account                             Fee (Congress)                        Rate (Fed)

 Savings                                       β                                     δ

 Foreign                                       β+σ                                   δ+ρ
~~~

τ is the anchor: the uniform statutory wealth tax rate on all registered assets except fixed nominal dollar claims. Fixed nominal dollar claims are excluded from statutory τ because, under the companion monetary architecture (Demyanov 2026c), they bear the same statutory burden through dilution of the dollar unit itself. The fiscal architecture taxes non-nominal claims directly through τ; the monetary architecture burdens nominal claims through the legislated decline in the dollar's equity fraction. Imposing statutory τ on fixed nominal claims as well would layer a second burden on debt finance and would undo the production-efficiency and capital-structure-neutrality results. τ must be uniform across asset classes — divergent rates cause cross-asset migration that erodes both bases. θ is the stability floor: the reserve ratio sets the minimum capital banks must hold at the Fed, exempt from δ.

Collection mechanisms.

τ on listed equity (equity dilution): All listed business entities issue τ percent of their ownership units to the federal government each year as floating shares (Definition 4). The government receives shares — not dollars — and sells them continuously on the open market. Government-held floating shares carry no decision rights. Companies may repurchase government shares at the prevailing market price on any business day (the buyback channel). τ on non-equity registered assets (declared-value assessment): A federal tax at rate τ applies to all registered assets (Definition 1) other than business entity equity and fixed nominal dollar claims. This includes land and any physical asset registered for title enforcement. The assessed value is determined by Rule 1. τ on private equity (declared-value assessment): A federal corporate tax at rate τ applies to all private business entities. The assessed value is determined by Rule 1. The tax is collected as a cash payment from the entity's checking account. β (accumulation tax): Withheld by the recipient's bank at the moment of deposit into any non-checking account. δ (carrying cost): Accrues daily on applicable assets per Rule 6, collected by the custodial bank or brokerage holding the asset. σ (tariff): Withheld by the settling bank at the moment of payment settlement. ρ (cross-border carrying cost): Accrues daily on in-scope foreign receivables, collected by the custodian or designated servicing intermediary responsible for recording or administering the receivable.

For expositional simplicity, receipts are shown as accruing to "Government," understood as the consolidated public sector. Whether receipts are booked to the treasury, central bank, or another designated public account is an implementation detail outside the formal proof.

Instrument classification. Congress specifies fees on holding and transferring recognized value — τ, β, σ. The Fed sets rates that create pressure to deploy value productively — δ, ρ, θ.

## 6. Tables

Three tables encode the complete cost structure. Together they determine the carrying cost of every position, the cost of every movement, and the cost of registering new assets.

Holding cost table.

~~~
 Agent Type         S_C            S_S            S_R                S_U                 S_$ (Physical
                    (Checking)     (Savings)      (Registered)       (Unregistered)      currency)

 Listed company     ≈τ + δ         —              τ+δ                N/A                 ≈τ + δ

 Private            ≈τ + δ         —              τ+δ                N/A                 ≈τ + δ
 company

 Individual         ≈τ + δ         ≈τ             per Rule 4         N/A                 ≈τ + δ

 Government         —              ≈τ             τ                  N/A                 —

 Foreigner          —              —              τ                  N/A                 —
~~~

"—" indicates a prohibited or inapplicable storage type (Rule 3 for businesses; government and foreigners do not hold domestic checking accounts or physical currency; foreigners may hold dollar-denominated accounts at US banks but these are classified as foreign per Rule 3). All agent types may hold registered assets (S_R). Restrictions apply only to account types (Rule 3). "N/A" indicates unregistered assets, which bear no tax instrument but carry structural costs (no enforceable ownership title, depreciation, volatility — see Lemma 3). "≈τ" denotes the monetary branch's statutory real erosion (Assumption 4) rather than a collected fiscal instrument. S_R costs reflect τ on all registered assets except fixed nominal dollar claims (equity, land, registered physical assets, index-linked instruments), plus δ on non-exempt registered assets per Rule 6. Fixed nominal dollar claims in S_R bear the monetary branch's statutory real erosion at rate τ under Assumption

4\. They are exempt from statutory τ in the fiscal architecture to avoid layering a second burden on debt claims. Individual S_R: per Rule 4, individuals choose checking-account terms (δ continuously, no β on entry) or savings-account terms (β on entry, no δ). Government-held registered assets bear τ as an economic carrying cost: continuous selling of the government's equity stake erodes its holdings but generates government revenue.

Transfer/loan table. Each cell contains: transfer cost / loan cost. All costs apply to net value transferred (Rule 2).

~~~
 Sender ↓ / Receiver →                  Checking             Savings            Gov't           Foreigner

 Checking                               0/0                  β/δ                β/δ             (β+σ) / (δ+ρ)

 Savings                                0/0                  β/δ                β/δ             (β+σ) / (δ+ρ)

 Gov't                                  0/0                  β/δ                β/δ             (β+σ) / (δ+ρ)

 Foreigner                              0/0                  β/δ                β/δ             σ/ρ
~~~

Overrides: Family transfers (Definition 5) between domestic accounts → zero net value regardless of cell. Government paying β to itself is accepted as a simplification that maintains architectural uniformity. Family transfers (Definition 5) between domestic accounts have zero net value and trigger no instruments; transfers to foreign accounts bear full table costs regardless of family relationship. No path through the foreign system produces a lower cost than the equivalent domestic path.

The Foreigner row and column refer to foreign positions within the architecture's recognized foreign-account and claim infrastructure. Positions entirely outside that infrastructure are outside recognized positions.

Instrument pair structure. Each economic boundary is controlled by exactly two instruments — a one-time Congressional fee and a continuous Fed-set rate:

~~~
 Boundary                  Fee             Rate       Decisions shaped
                           (Congress)      (Fed)

 Domestic (checking →      β               δ          Ownership and accumulation: list or stay private; invest or
 savings)                                             distribute; hold in checking or savings

 International (domestic   σ               ρ          Source domestically or import; lend abroad or domestically;
 → foreign)                                           hold foreign assets or repatriate

 Intra-foreign (dollar     σ               ρ          Transfer or lend; use dollar system or settle outside it
 settlement)
~~~

The fee/rate pair at each boundary creates a self-classification mechanism: the one-time fee prices the crossing, the continuous rate prices remaining on the current side. Agents self-select based on their own economics, requiring no administrative classification. The domestic boundary shapes ownership and accumulation decisions — who holds, how they hold, when they extract — without distorting production decisions. The firm's choice of inputs, techniques, and projects is determined at market rate r, independent of the boundary instruments (Corollary 4).

Registration cost table. Each cell contains the one-time fee for registering a new asset in the United States (Rule 13).

~~~
 Registrant                                                                       Fee

 US business entity                                                               0

 US individual                                                                    β

 Foreign agent                                                                    β+σ
~~~

## 7. Assumptions

The proof relies on six assumptions.

First, parameter calibration. The condition δ ≥ β(r + τ) must hold, ensuring rate dominance (Lemma 2). The Fed, which sets δ, can restore the condition by raising δ in response to rising r. The proposed steady-state calibration δ = τ achieves capital structure neutrality (Corollary 6); deviations from this calibration are the counter-cyclical velocity instrument analyzed in Demyanov (2026a). The floor δ ≥ β(r + τ) and the neutrality point δ = τ are compatible at proposed rates: τ = 2.5% > β(r + τ) = 0.27 × 0.075 = 2.025%. Additionally, τ must remain low enough that the value of government-provided ownership enforcement exceeds its cost for the vast majority of asset holders.

Second, rationality. Agents are risk-neutral or risk-averse and maximize expected utility. This excludes agents who irrationally prefer unregistered assets despite forfeiting enforceable ownership title.

Third, sufficient market participation. Rule 1 price accuracy depends on qualified bidders. In markets with low participation, assessed values may deviate from fundamental values. The architecture is robust to moderate deviations — closure does not depend on price accuracy, only on prices being defined. Accuracy matters for welfare, not for the formal closure result.

Fourth, statutory inflation on fixed nominal dollar claims. Under the companion monetary architecture (Demyanov 2026c), one dollar is defined as a shrinking claim on aggregate listed equity, with the claim fraction declining at legislated rate τ. Fixed nominal dollar claims are claims to dollars and therefore bear this monetary dilution at the same statutory rate. The present paper accordingly excludes such claims from statutory τ: their burden is carried by the monetary constitution, not by the wealth-tax instrument. This is not a separate borrower-side tax and not an approximation from historical inflation; it is a legislated feature of the combined architecture. If the companion monetary architecture is not in force and inflation is allowed to fall below τ, fixed nominal dollar claims remain the one residual limitation of the standalone fiscal architecture. The full no-evasion result for nominal claims therefore belongs to the joint fiscal–monetary system.

Fifth, competitive domestic credit markets. Domestic firms can finance positive-NPV projects through fixed nominal dollar claims at market risk-adjusted terms. The pricing of domestic debt is unaffected by τ because fixed nominal dollar claims are outside the τ base; the lender's real return is determined by the market rate r and the statutory dilution of the dollar unit at rate τ (Assumption 4). This assumption is weaker than the complete markets condition Diamond-Mirrlees requires and weaker than what the current tax system needs (functioning markets despite the debt-equity distortion from interest deductibility). The architecture supports it structurally: intra-perimeter lending is 0/0, no debt-equity preference exists at δ = τ (Corollary 6), and no interest deduction distorts financing decisions.

Sixth, savings rates are weakly increasing in income or permanent resources. Assumptions 1–5 are maintained by policy design, standard rationality conditions, or market structure. Assumption 6 is an empirical regularity — documented across countries, time periods, and methodologies (Dynan, Skinner, and Zeldes 2004; Saez and Zucman 2016) — and is required only for Corollary 5a. All other results, including closure, instrument sufficiency, freedom sufficiency, and Corollaries 1–4, hold without it.

Scope. The proof characterizes the architecture in steady state. Transition dynamics — including anticipatory capital movement before implementation — are a sequencing and calibration problem addressed in Demyanov (2026b).

## 8. Lemmas

Lemma 1 (Registration requirement): Every asset whose title must be enforced for revenue collection requires registration.

Revenue collection requires enforceable title to a claim: a counterparty must know whom to pay, and the recipient must be able to enforce the claim in court. Enforcement requires title enforcement registration (Definition 1). Every revenue-collection channel — interest/dividends through financial intermediaries, rental income through enforceable leases, operating revenue through commercial contracts, royalties through licensing agreements — requires the claimant to be identified in a title enforcement registry. Therefore the asset whose title secures the revenue stream is in S_R: the equity, the lease, the contract, or the financial instrument. Physical inputs to production (equipment, vehicles, inventory) need not be registered — revenue is collected through the registered contract or equity claim, not through the input's title. □

Lemma 2 (Rate dominance — self-classification): Wherever the architecture presents a choice between a one-time fee F and a perpetual rate C, the NPV of the perpetual cost exceeds the one-time fee. Let r denote the agent's personal discount rate (calibration example: 5%).

The general condition is C/(r + τ) > F, which holds whenever C ≥ F(r + τ). This applies to every binary choice in the architecture: Hold in checking vs transfer to savings: δ/(r + τ) = 33.3% > β = 27%. Retain profit vs distribute: same — retained earnings bear δ; distribution bears β at the owner's savings entry. Hold cash idle vs deploy productively: idle cash bears δ; productive assets (equipment, inventory, IP) are exempt. Hold foreign assets vs repatriate: (δ + ρ)/(r + τ) > β + σ, which holds for any ρ > σ(r + τ).

Break-even personal discount rate: r\* = C/F − τ. At the domestic boundary: r\* = δ/β − τ ≈ 6.8%. Agents with r below r\* strictly prefer the one-time fee. The Fed, which sets δ and ρ, can maintain the condition dynamically by raising rates in response to rising r. □

Lemma 3 (Unregistered assets — no escape): Unregistered assets (S_U) cannot serve as vehicles for wealth accumulation.

Two cases are exhaustive. First, if an unregistered instrument is backed by a registered asset (stablecoins, derivatives, warehouse receipts, tokenized assets), the applicable instruments from the holding cost table attach to the reserves or underlying and pass through to the instrument holder via pricing. Physical currency is the most important instance: per Rule 7, a withdrawal does not extinguish the bank's deposit liability, so every positive deposit in the banking system carries δ regardless of whether the depositor holds the value as a bank balance or as physical currency. Second, if the instrument is unbacked by US-registered assets — physical goods, unpegged crypto, precious metals, commodity money, foreign currencies — it has no US-enforceable ownership title (Lemma 1) and no US-enforceable revenue capacity. Revenue generation requires registration; registration triggers instruments (Section 6). □

Remark (Registration incentive). Lemmas 1 and 3 together establish that registration is the unique path to durable wealth accumulation. Lemma 1 shows that every revenue-generating asset requires registration for enforceability — courts, counterparties, and financial intermediaries all depend on registry records. Lemma 3 shows that unregistered assets cannot substitute: backed instruments pass through carrying costs from their registered underlying, and unbacked instruments carry no enforceable title. Rule 13 completes the incentive: unregistered assets receive basic property protections (theft, fraud) but not government enforcement of ownership title, encumbrance, or revenue claims. Registration is therefore not compelled by administrative mandate but by the value of the service it provides. Assumption 1 requires that τ remain low enough that the value of government-provided enforcement exceeds its cost for the vast majority of asset holders — this is the participation constraint. Under that condition, rational agents (Assumption 2) always prefer registration to the alternative: forfeiting enforceable title, revenue capacity, and legal recourse.

Lemma 4 (Personal-account routing): Routing business revenue through personal savings accounts makes agents strictly worse off.

The transfer/loan table (Section 6) shows that incoming payments from businesses to individual savings bear β on gross revenue. An agent who routes business activity through personal savings pays β on every incoming payment rather than on net distributions only. □

Lemma 5 (Business consumption — permitted by design). Personal consumption routed through transactional accounts is permitted because it cannot produce wealth accumulation.

Consumption is a checking-to-checking transfer (0/0): the payer's cash moves to the seller's checking account, where it continues to occupy a priced position. The payer receives an unregistered good or service (S_U), which carries no recognized value (Definition 1) and cannot serve as a vehicle for wealth accumulation (Lemma 3). The payer's recognized wealth decreases by the purchase amount; the seller's increases by the same amount. No value leaves the architecture — it changes ownership within the checking perimeter. The individual's accumulation is determined entirely by the subsequent decision of how much to transfer to savings, paying β. □

Lemma 6 (Savings-term sorting). In competitive markets, long-lived elastic-supply registered assets converge to individual ownership on savings-account terms.

An individual holding a registered asset on savings-account terms (Rule 4) bears τ continuously, having paid β on entry. A business entity holding the same asset bears τ + δ continuously. For assets with expected holding periods long enough that the NPV of the δ stream exceeds β — at proposed rates, approximately 15 years — individual suppliers on savings terms undercut entity lessors, driving entity lessors out of the ownership position. Short-lived elastic-supply assets and inelastic-supply assets (land, existing buildings, specialized facilities) remain in entity balance sheets bearing δ. □

Lemma 7 (No own-versus-rent distortion). Obtaining a productive service through arm's-length rental rather than direct ownership does not distort the production decision.

Under direct ownership, the asset's contribution to value is reflected in the firm's τ-bearing equity base. Under rental, the ownership claim bears τ in the lessor's balance sheet. The rental payment is Checking→Checking at 0/0. τ parity holds under either arrangement. For long-lived elastic-supply assets, Lemma 6 establishes that individual savings-term ownership drives rental rates below τ + δ. For inelastic-supply assets (land), δ cannot change the quantity in existence (George 1879); the tax is non-distortionary. This supplements the primary production efficiency argument: the marginal firm finances production through fixed nominal dollar claims at real rate r (Assumption 5), and τ falls on the residual equity surplus after the production decision. □

Lemma 8 (Debt substitution — no unpriced path). Replacing domestic equity with domestic debt does not create an unpriced path to wealth accumulation.

Let a domestic checking-account holder issue debt to another domestic checking-account holder. The issuance is a Checking→Checking loan and is priced by the (0/0) cell of the transfer/loan table. It creates two positions simultaneously: (i) a receivable held by the lender, and (ii) an equal amount of dollar balances in the borrower's checking account. The lender's receivable is exempt from δ under Rule 6 when both issuer and holder are domestic checking-account holders. This exemption does not create an unpriced state, because the value raised by the debt remains inside the domestic checking perimeter and must continue to occupy a priced position. The borrower's proceeds can only do one of three things. First, they may remain in a domestic checking account. Then the value remains in the checking layer and continues under the checking-layer cost structure, including δ where applicable under Rule 6. Second, they may cross a priced boundary. A transfer into savings bears β under Rule 5; a transfer abroad bears β + σ and the corresponding loan path bears δ + ρ under Rule 12. Third, they may purchase a registered asset. Then the value enters S_R and bears the instruments applicable to registered assets under the holding cost table and Rule 6. A payment from one domestic checking account to another — including distributions, wages, purchases, and consumption payments — does not remove value from the architecture. It changes ownership but not perimeter: the value remains in domestic checking until it either crosses a priced boundary or enters S_R. Therefore any reduction in a domestic firm's τ-bearing equity base caused by leverage must reappear as value occupying another priced state. Debt substitution changes the legal form of claims — equity, debt, or balances — but does not create an unpriced stock of recognized value. □

Lemma 9 (Fixed nominal claims — no refuge under the joint architecture). Under the joint fiscal–monetary architecture of this paper and Demyanov (2026c), fixed nominal dollar claims do not provide a lower-burden path to wealth accumulation than τ-bearing non-nominal claims.

A fixed nominal dollar claim is a claim to dollars. Under the companion monetary constitution, the dollar is defined as a shrinking claim on aggregate listed equity, with the claim fraction declining at legislated rate τ. Holding a fixed nominal dollar claim therefore exposes the holder to the monetary branch's statutory dilution at rate τ. Non-nominal registered assets bear the fiscal branch's statutory burden through τ directly. The architecture accordingly assigns the burden on accumulated value by legal form: non-nominal claims through the statutory wealth tax, fixed nominal claims through the legislated erosion of the dollar unit. Exempting fixed nominal claims from statutory τ prevents a second burden on debt finance while preserving debt-financed production at market real rate r (Assumption 5). □

Remark (Listing incentive). The architecture preserves and strengthens existing incentives to list.

Liquidity and exit. A listed company owner may reclassify owner shares to floating (Definition 4) and sell them on the open market, receiving cash in savings with no additional β (already paid on entry). The company may use profits to purchase floating shares on the market, creating demand and supporting the share price — a listed company can actively provide liquidity to its shareholders. A private company cannot: the own-share restriction (Rule 22) prevents the company from purchasing its own shares, no market mechanism exists, and the owner must find an individual buyer directly.

Capital deployment. Under equity dilution, the government receives τ percent of ownership annually as floating shares and sells them on the open market. A listed company may repurchase these shares at the prevailing market price (the buyback channel), which is economically equivalent to the private company's cash corporate tax, but is not required to — it may instead deploy that cash in operations, investment, or distribution. A private company must pay τ in cash from its checking account (Section 5). Listing converts a mandatory cash outflow into an optional one, creating a new degree of freedom in capital allocation that favors listing.

The common-control rule (Rule 22(a)) extends the own-share restriction to all entities under common control. Rule 22(d) extends the own-share restriction further: no entity controlled by any group of a company's owner shareholders may purchase that company's shares, provide loans secured by those shares, or extend loans to those shareholders. The only exit for a private company owner remains finding an unrelated buyer or listing.

## 9. Theorem (Closed and Sufficient System)

The system is closed and sufficient: five storage types, five agent types, and seven primitives exhaustively classify all economic positions and actions, every cell is priced, and no sequence of intermediate primitives reduces cost (closure); no instrument can be removed without opening an unpriced transition (instrument sufficiency); and every feasible allocation is reachable from any other through a finite sequence of primitives (freedom sufficiency).

Proof: The theorem rests on three parts. Part I (closure) is established by four claims under the assumptions in Section 7, including the calibration condition δ ≥ β(r + τ). Parts II and III follow.

Definitions for the proof. An allocation in the standard economic sense is the distribution of fixed endowments across a fixed set of agents. We redefine: an allocation in the architecture is the complete configuration of all agents' positions, where each unit of recognized value (Definition 0) has exactly one storage type (Definition 2) and exactly one agent type (Definition 3). The architecture's allocation differs from the standard concept in four respects: value is typed by storage form, not just ownership; agents are classified into agent types that determine cost structures; the set of agents, accounts, and registered assets is mutable (Primitives 5–7); and receivables are explicit positions occupying priced cells. Unregistered assets (S_U, S_$) exist but carry no recognized value and do not appear in the allocation. A transition is any sequence of primitives that moves the economy from one allocation to another. The total cost of a transition is the integral of holding costs (from the holding cost table, accruing continuously on every position) plus the sum of transition costs (from the transfer/loan table, incurred at each movement). A loan produces two positions: the value in the borrower's cell and a receivable in the lender's cell. Both are units of value occupying priced cells in the holding cost table. Pledges are informational (Rule 1) and do not change any cell, storage type, or cost.

State elements. The system's state consists of exactly four elements: (a) where value sits (storage type), (b) who owns value (agent type), (c) what containers exist (agents, accounts, assets), and (d) how much recognized value exists. Every action must change at least one element. Primitives 1–4 change (a) and (b) — moving value between cells. Primitive 1 also changes (d) through the Rule 1 price discovery mechanism: a bid — whether accepted or not — updates the assessed magnitude of recognized value in S_R. An unaccepted bid changes the τ base on existing positions without changing any cell assignment. Primitives 5–6 change (c) and (d) — creating or destroying containers and registered assets. Primitive 7 changes (b) and (c) — reclassifying agents. No action can change a state element not in this list, because the list is exhaustive. Any proposed eighth primitive must change storage type, agent type, container, or quantity of value — which means it decomposes into existing primitives.

Part I: Closure

The classification of positions and actions is exhaustive, every cell is priced, and no sequence of intermediate primitives reduces cost.

Proof: The theorem rests on four claims established by the definitions (Section 2), primitives (Section 3), rules (Section 4), instruments (Section 5), and tables (Section 6).

Claim 1 (Every allocation is priced). In any allocation, every unit of recognized value — including receivables and obligations — occupies a priced cell. Every cell in the 5×5 holding cost table (Section 6) is defined — zero, positive, or prohibited. Verifiable by inspection: 25 cells in the holding cost table, 16 cells in the transfer/loan table, 3 cells in the registration cost table. No cell is undefined. Assets whose title must be enforced for revenue collection require registration (Lemma 1), placing them in S_R at τ, τ + δ, or the monetary branch's statutory real erosion in the case of fixed nominal dollar claims. Physical inputs to production need not be registered and remain in S_U. Unregistered assets carry no instrument but cannot serve as vehicles for accumulation (Lemma 3). Prohibited cells (e.g., business entities in savings) are enforced by Rule 3. Receivables created by loans are registered claims on the lender's balance sheet, occupying priced cells in the same table. No recognized unit of value — whether a primary position or a receivable — can sit in an undefined state. Every cell is explicitly zero, positive, or prohibited. □

Claim 2 (Every transition between allocations is priced). Every primitive that changes the allocation has a determined, non-negative cost. Primitives 1–4 (transact, choose transfer/loan, hold, choose account) operate through the 4×4 transfer/loan table and the 5×5 holding cost table, both of which are fully defined — zero or positive in every cell. The transfer table operates on account types rather than storage types or agent types (Section 6), so its 4×4 structure suffices to price all transitions. Every non-zero cell contains two positive values (transfer cost and loan cost). In every non-zero cell, the loan cost exceeds the transfer cost in NPV (Lemma 2), so the choice between transfer and loan affects magnitude but not whether an instrument applies. Primitives 5–6 (create/dissolve entities, create/destroy assets) produce new positions that immediately bear instruments per Claim 3. Primitive 7 (change agent type) moves the agent to a different row in the same tables — costs change prospectively but no cost is retroactively reduced. Rule 22 restricts certain transitions (sets intra-group transfers to zero value with compensating share issuance, prohibits net value outflows to owner shareholders except for distributions and compensation) but does not create new unpriced transitions. Compensating share issuance under Rule 22(b) is Primitive 6, already priced. No additional cell is required. □

Remark (Passive reclassification). Most Primitive 7 transitions are voluntary — an individual emigrates, an entity lists. One case is derived: Domestic ↔ Foreign reclassification (Rule 21) triggers when a transfer or registration of owner shares (Primitive 1 or 6, executed by third parties) causes an entity to gain or lose domestic status under Definition 7. Three properties distinguish this case:

(i) Involuntary. The entity does not choose to reclassify — it is reclassified as a consequence of ownership changes by other agents.

(ii) Cascading. Subsidiaries that lose domestic status through the same mechanism are reclassified through the same process (Rule 21), propagating through the ownership chain.

(iii) Immediate and fully priced. At the moment of reclassification, all positions are resolved through the Rule 21 / Rule 17 process: checking balances transferred to foreign account bearing β + σ (to foreign), or foreign balances transferred to new checking at 0/0 (to domestic). Every unit of value lands in a priced cell of the new row. The Markov property (Claim 4) is preserved.

In all cases, every unit of value is resolved into a priced cell held by a surviving agent. □

Claim 3 (New positions are immediately priced). Any entity, account, or asset created through Primitives 5–7 occupies a priced cell from the moment of creation. A new business entity opens a checking account (Rule 3) — priced at ≈τ + δ (holding cost table). A new registered asset (Primitive 6) enters S_R under Rule 13 — the registration cost table fee applies immediately, and the asset bears τ, τ + δ, or the monetary branch's statutory real erosion (for fixed nominal dollar claims) from the moment of creation. A reclassified agent (Primitive 7) moves to a new row in both tables — all cells in the new row are defined. No position can exist, even instantaneously, in an unpriced state. □

Claim 4 (Allocation transition cost is additive and non-negative). The cost of any primitive depends only on the current allocation, not on the sequence that preceded it (the Markov property). This is by construction — every instrument is a function of current position (storage type, agent type, account type), never of acquisition history. No instrument has a cost basis, holding period, or path-dependent rate. It follows that no intermediate allocation a inserted between a and a can reduce the total cost: each step contributes zero or positive cost, and the sum is monotonically non-decreasing. No sequence of primitives — however complex — can reduce the total transition cost below the sum of its parts.

Lemmas 4–8 close the remaining deviation classes: personal-account routing (Lemma 4) makes indirect domestic paths strictly worse; business consumption (Lemma 5) is permitted by design because consumed value cannot accumulate; savings-term sorting (Lemma 6) ensures long-lived elastic-supply assets converge to individual ownership without δ; the own-versus-rent channel creates no independent production distortion (Lemma 7); debt substitution (Lemma 8) cannot create an unpriced path because proceeds remain in priced cells. □

Part II: Instrument Sufficiency

Three parameters (τ, δ, β) are the minimum set needed to price every cell in both tables. Removing any one opens an undefined path. Three additional parameters (σ, ρ, θ) provide independent policy control over the international boundary and financial stability.

Structurally necessary:

Remove τ → registered assets have no holding cost. S_R becomes a free store of value.

Remove β → the checking→savings crossing is free. Accumulation is untaxed. Remove δ → no pressure on idle value in the transactional perimeter. Businesses and individuals park capital indefinitely.

Additionally, δ = τ is the unique calibration at which the architecture does not distort the firm's debt-equity choice (Corollary 6). Merging δ into τ — setting them equal by definition rather than by calibration — would eliminate the Fed's velocity instrument: the counter-cyclical mechanism requires δ to deviate from τ in response to economic conditions (Demyanov 2026a). The institutional separation (τ set by Congress, δ set by the Fed) is necessary for the architecture to serve both fiscal and monetary functions.

Each of these three parameters prices a function that no other parameter can substitute for. □

Policy instruments:

θ (reserve ratio) gives the Fed a financial stability floor. At θ = 0, all bank reserves bear δ — no cell becomes undefined. θ ensures banks maintain minimum capital at the Fed, exempt from δ (Rule 8). This is a prudential regulation instrument, not a closure requirement. σ (tariff) gives Congress an independent fee on foreign transactions — both cross-border (β+σ) and intra-foreign (σ). Without σ, the Foreigner→Foreigner transfer is free, and cross-border transfers are priced only by β. σ allows Congress to price the dollar settlement system independently of the domestic boundary. ρ (cross-border carrying cost) gives the Fed an independent rate on foreign receivables — both cross-border (δ+ρ) and intra-foreign (ρ). Without ρ, foreign loans bear only δ domestically and nothing intra-foreign. ρ allows the Fed to price the dollar enforcement system independently of domestic velocity.

σ, ρ, and θ add policy flexibility but are not required for closure — removing any does not open an undefined cell in either table. □

Part III: Freedom Sufficiency

Every feasible allocation is reachable from any other feasible allocation through a finite sequence of primitives.

Freedom sufficiency is an internal consistency property of the architecture: it verifies that the routing restrictions imposed for closure (Rule 3, Rule 22) do not inadvertently prevent the economy from reaching any feasible outcome.

Proof. A feasible allocation is one satisfying Definitions 2–3 and Rule 3. The difference between any two feasible allocations is a finite set of units of value in different cells plus a finite set of container differences (agents, accounts, assets created or destroyed).

We show constructively that any single-unit movement between permitted cells is achievable, and that any container change is achievable. The full transition follows by composition.

Single-unit movement: Let a unit of value sit in cell (s, a) and need to reach cell (s', a'). Three cases:

(i) Same agent (a = a'): If s ≠ s', the agent changes storage type via Primitive 4 (account change), Primitive 6 (register/deregister), or Primitive 3 (hold in new type). Each is available to every agent for every permitted storage type.

(ii) Different agent (a ≠ a'), a' exists: Primitive 1 (transact) transfers value from a to a'. No cell in the transfer/loan table is prohibited — every cell is zero or positive. Once received, the value's storage type is adjusted per case (i).

(iii) Different agent, a' does not yet exist: Primitive 5 (create entity) or Primitive 7 (change agent type) produces a'. Then case (ii) applies.

Container changes: Primitive 5 creates and dissolves entities. Primitive 6 creates and destroys registered assets. Primitive 7 reclassifies agents. These cover all changes to element (c) of the state.

Every single-unit movement and container change is achievable. A transition between any two feasible allocations is a finite composition of such operations. □

Remark (Routing restrictions do not restrict outcomes). Rule 3 prohibits certain (storage type, agent type) combinations — e.g., businesses may not hold savings accounts. These constraints exclude certain cells from the feasible set but do not reduce the set of real economic outcomes. For each prohibited cell, the intended economic outcome (accumulation, foreign transaction, government disbursement) is achievable through a permitted cell at a determined cost. The architecture restricts routing, not destinations.

Rule 22 restricts routing within commonly controlled entities and between entities and their owner shareholders: net value outflows to owner shareholders are limited to distributions and compensation, and private-entity transfers within a control group require compensating share issuance. As with Rule 3, the architecture restricts routing, not destinations. No feasible allocation is rendered unreachable.

Appendix B provides transition reference tables that enable cell-by-cell verification of closure, instrument sufficiency, and freedom sufficiency across all primitives, storage-type transitions, agent lifecycle events, and collection mechanisms.

Corollary 1 (No evasion path). Under the joint fiscal–monetary architecture defined in this paper and Demyanov (2026c), no sequence of actions available to any agent produces a lower-burden path to wealth accumulation. For non-nominal claims, this follows directly from the theorem: every allocation is priced (Claim 1), every transition is priced (Claim 2), new positions are immediately priced (Claim 3), and no sequence of primitives reduces allocation transition cost (Claim 4). Fixed nominal dollar claims are exempt from statutory τ but bear the monetary architecture's legislated dilution at rate τ (Assumption 4; Lemma 9). No reclassification into nominal claims creates a refuge from the architecture's carrying cost on accumulated value. □

Corollary 2 (Decision-free collection). Every instrument is collected by a third-party intermediary (Section 5) without requiring action by the taxpayer. No instrument requires the agent to file, report, calculate, or remit. The agent's only decisions are economic — which primitives to execute — and the instruments attach automatically to whatever choices result. The only decision that avoids collection entirely is avoidance of registration — which forfeits enforceable ownership title (Definition 1), a choice that rational agents under calibrated parameters will not make (Section 7, Assumption 2). □

Corollary 3 (Self-classification). In every binary choice enumerated in Lemma 2, the perpetual rate cost exceeds the one-time fee under the calibration condition C ≥ F(r + τ). The architecture does not mandate any path; it prices all paths such that the intended one is strictly cheapest. □

Corollary 4 (Production efficiency). Under Assumptions 4–5, no instrument distorts the firm's production plan. The architecture satisfies the Diamond and Mirrlees (1971) production efficiency condition. The primary argument rests on three steps; Lemmas 6–7 provide a supplementary result closing the residual question of δ on entity-held registered assets.

Primary argument (three steps):

First, input neutrality: owner-operated physical capital inputs (equipment, vehicles, inventory, buildings) are in S_U and bear no instrument. Revenue is collected through the registered equity or contract claim that employs the input (Lemma 1), not through the input's own title.

Second, transaction neutrality: no instrument taxes any transaction within the transactional perimeter. The top-left 2×2 block of the transfer/loan table — Checking→Checking — is uniformly zero. All transactions and loans between listed companies, private companies, and individual checking accounts bear no transfer cost or loan cost. Inter-firm trade is undistorted.

Third, debt-financed production at rate r: the marginal project is financed through fixed nominal dollar claims, which are outside the τ base. The real borrowing rate is r (Assumption 5). τ falls on the residual equity surplus after all production decisions are made. By Fisher Separation, the firm's production choices — which inputs, which projects, which techniques — are made at rate r, independent of τ.

Supplementary argument (Lemmas 6–7):

Fourth, δ neutrality on registered assets: for registered assets held by entities (land, leased physical assets), Lemma 6 establishes that long-lived elastic-supply assets sort toward individual savings-term ownership, and Lemma 7 establishes that the remaining assets bearing δ do not create an own-versus-rent wedge that distorts production — land taxation is non-distortionary (George 1879), and production decisions are made at rate r independent of δ.

δ accrues on idle holdings (Rule 6), but δ is a holding cost, not a transaction cost — it prices inaction, not exchange. Productive deployment of capital (equipment, inventory, receivables from domestic business counterparties) is exempt from δ per Rule 6. The exclusion of fixed nominal dollar claims from statutory τ is offset by the companion monetary architecture's statutory dilution of the dollar unit, so preserving debt finance at real rate r does not open a lower-burden accumulation path through nominal claims. □

Corollary 5a (Flow progressivity). The effective tax burden from β equals β times the agent's savings rate: ̄t^β = βs. Under Assumption 6 (savings rates weakly increasing in income or permanent resources), the average effective tax rate is weakly increasing in income. The progressivity is endogenous — it requires no rate schedule, no brackets, and no compliance decision.

Proof. β applies only to the checking→savings boundary. An individual who consumes all income pays zero β — consumed value never crosses the boundary. An individual who saves fraction s of income pays β on that fraction. The effective flow tax rate is βs, which is weakly increasing in income under Assumption 6. □

Corollary 5b (Stock proportionality). The wealth tax τ is proportional in taxed wealth: T^τ = τW, so the average rate T^τ/W = τ is constant across agents regardless of wealth level.

Proof. τ applies annually to all non-fixed-nominal registered assets. A household with $50,000 in equity and land pays $1,250/year; a household with $50 million pays $1.25 million/year. Fixed nominal dollar claims are not subject to statutory τ because, in the joint fiscal–monetary architecture, they bear the monetary branch's legislated dilution of the dollar unit at the same rate τ (Assumption 4; Lemma 9). The stock burden therefore extends across both non-nominal and fixed nominal claims, though the latter are burdened through the monetary constitution rather than the statutory wealth-tax instrument. □

Remark (Endogenous rate graduation). Under the architecture, all income flows into checking accounts untaxed. Consumption from checking is untaxed. Only transfers to savings trigger β. The agent's effective rate on total income is therefore ̄t^β = β · s(y), where s(y) is the savings rate as a function of income y. Since β is a statutory constant, the entire variation in effective rates across agents is driven by s(y). Under Assumption 6, s'(y) ≥ 0, so ̄t^β is weakly increasing in y. At β = 27%: an agent saving 5% of income faces an effective rate of 1.35%; an agent saving 70% faces 18.9%; an agent saving 97% faces 26.2%. Effective rates vary continuously with savings behavior, without any legislated rate schedule.

The stock component τ is proportional, not progressive, in rate structure. Under standard declining-marginal-utility assumptions, its welfare burden is concentrated among higher-wealth households, but the rate structure itself is proportional. Its distributional burden is nonetheless concentrated because taxed wealth is concentrated — the top 1% holds approximately 30% of US corporate equity.

Corollary 6 (Capital structure neutrality). When δ = τ, the architecture does not distort the debt-equity choice. A firm that borrows $L and distributes it to its owner reduces equity by $L (reducing the τ base) while placing $L in the owner's checking account (increasing the δ base). The annual revenue change is δL − τL = 0. Neither debt nor equity financing is tax-preferred; the Modigliani-Miller (1958) irrelevance proposition holds within the architecture.

Proof. Consider a company with equity V bearing τ annually. The company borrows L from a domestic lender (Checking→Checking loan: cost 0/0) and distributes L to its owner's checking account (Checking→Checking transfer: cost 0/0). Post-transaction: company equity is V − L, bearing τ(V − L). The owner holds L in checking, bearing δL. The lender holds a receivable of L, exempt from δ per Rule 6 (intra-perimeter receivable between domestic checking account holders). Total government revenue: τ(V − L) + δL = τV + (δ − τ)L. When δ = τ, this equals τV — identical to the pre-transaction revenue. The distribution is permitted by Rule 22(c). No Rule 1 channel fires (the loan is not an equity transaction). The receivable occupies a priced cell (Claim 1). □

Remark (Counter-cyclical capital structure wedge). When δ ≠ τ, the revenue change from a distribution-financed-by-borrowing is (δ − τ)L per dollar distributed. The sign of the wedge determines the direction of the capital structure distortion:

δ > τ: Distributing is more expensive — each dollar moved from company equity to owner's checking increases the combined tax burden. Owners are incentivized to retain capital inside the firm. The Fed creates this condition to stimulate velocity: idle cash in checking burns at δ > τ, pushing deployment toward productive use (lending, investment, hiring) rather than hoarding or distribution. δ < τ: Distributing is cheaper — each dollar distributed reduces the combined burden. Capital flows from firms to individuals. The Fed creates this condition to ease velocity pressure during liquidity crises: companies can accumulate cash buffers at below-equity-tax rates.

The proposed steady-state calibration δ = τ is the unique neutrality point. Deviations from neutrality are the transmission mechanism through which δ operates as a velocity instrument (Demyanov 2026a). The Fed adjusts δ upward to increase velocity and downward to reduce it — the capital structure wedge is the channel, not a side effect. This contrasts with every existing tax system, where the debt-equity distortion (interest deductibility) is an unintended consequence of income measurement; here, the distortion is a deliberate, continuously adjustable policy instrument.

## 10. General Equilibrium Relationship

The theorems establish that the instruments apply; they do not characterize what agents do in response. Four properties of the architecture are favorable for equilibrium existence, though this paper does not prove it.

First, the architecture satisfies production efficiency (Corollary 4) — no wedge distorts business-to-business transactions within the transactional perimeter. Dammon and Green (1987) showed that tax arbitrage can prevent equilibrium existence when different agents face different effective tax rates on the same asset. The architecture applies τ uniformly to all non-fixed-nominal registered assets regardless of agent type, and no instrument differentiates between agents holding the same position, eliminating this channel.

Second, the transfer/loan table is continuous in the instruments — small parameter changes produce small cost changes — and the holding cost table is piecewise constant in the position (each cell has a fixed rate). These properties ensure that the best-response correspondence is upper hemicontinuous, a standard sufficient condition for fixed-point existence.

Third, the architecture achieves production efficiency through three independent channels (Corollary 4): physical capital inputs in S_U bear no instrument, inter-firm transactions are 0/0, and the marginal project is financed through fixed nominal dollar claims at rate r with τ falling only on the residual equity surplus. These properties are favorable for existence, though this paper does not prove it.

Fourth, the architecture achieves capital structure neutrality at the proposed calibration δ = τ (Corollary 6). Modigliani and Miller (1958) showed that capital structure is irrelevant absent taxes, bankruptcy costs, and information asymmetry. In every existing tax system, differential treatment of debt and equity (principally interest deductibility) violates this neutrality, creating welfare-reducing incentives toward excessive leverage (Heider and Ljungqvist 2015). The architecture restores neutrality at δ = τ and converts the wedge into a policy instrument at δ ≠ τ — the first tax system in which the capital structure distortion is a deliberate, continuously adjustable tool rather than an unintended consequence.

Formal equilibrium characterization — including calibrated welfare analysis and transition dynamics — is deferred to future work.

## Appendix A. Component Necessity

Every structural component of the architecture — the savings layer, the country perimeter, the listed/private distinction, the floating/owner share classification, the account restrictions, and the collection mechanisms — is necessary. Removing any one breaks closure, freedom sufficiency, instrument sufficiency, or the decision-free property.

Component 1 (Savings layer). Remove S_S — all agents hold value in checking accounts only.

Without the savings layer, β has no destination. The only continuous instrument on individual holdings is δ, set by the Fed for velocity control. Congress loses its independent accumulation instrument. Progressivity collapses: δ is a flat rate on idle balances that does not distinguish operating cash from long-term accumulation. Freedom sufficiency is impaired: individuals who wish to accumulate wealth have no path at cost τ < τ + δ — all holdings bear δ in perpetuity, conflating velocity management with wealth accumulation.

The savings layer separates the Congressional accumulation instrument (β) from the Fed velocity instrument (δ). □

Component 2 (Country perimeter). Remove the domestic/foreign distinction — all agents are treated identically.

Foreign agents operate under the same rules as domestic ones: 0/0 within the transactional perimeter, β/δ at the savings boundary. Foreign businesses compete with domestic businesses without any cost disadvantage. The economic border disappears — Congress loses the ability to price access to the domestic market and the Fed loses the ability to price cross-border dollar holdings.

Conversely, blocking cross-border transactions entirely violates freedom sufficiency (Part III): feasible allocations involving foreign agents become unreachable.

The country perimeter is the minimum structure that prices the border while preserving international economic freedom. □

Component 3 (Listed/private distinction). Remove the distinction.

(a) All companies private. Freedom sufficiency (Part III) requires that an owner can offer equity to the public — prohibiting listing removes a feasible allocation. Two additional properties degrade. First, τ collection requires a mandatory cash outflow from the entity's checking account — the company must hold sufficient cash to pay τ regardless of how much it earns, constraining capital deployment. Equity dilution, available only to listed companies, is self-executing and imposes no cash constraint. Second, price discovery is intermittent rather than continuous: Rule 1 valuations update only when offers are made or transactions occur, and accuracy depends on sufficient bidder participation — a condition that continuous exchange trading satisfies structurally but private offer windows satisfy only probabilistically.

(b) All companies listed (mandatory listing). Most businesses lack sufficient market depth for continuous price discovery. Mandatory listing is not feasible.

Both extremes fail. The architecture resolves this through self-classification (Corollary 3): the cost structure makes listing strictly preferred for mature companies without mandating it. □

Component 4 (Floating/owner share classification). Remove the classification — all shares are identical.

Domestic/foreign classification (Definition 7) is determined by control through owner shares. Without the distinction, all traded shares count toward the control determination. Routine open-market trading by foreign agents could flip a company between domestic and foreign — the country perimeter (Component 2) becomes unstable.

Additionally, the own-share and common-control restrictions (Rule 22) depend on the distinction: companies may not purchase their own owner shares, and listed companies may acquire their own floating shares only through the open market. Without the classification, this restriction cannot be stated.

The floating/owner classification is the minimum partition that stabilizes the country perimeter and enables the own-share restriction. □

Component 5 (Account restrictions — Rule 3). The architecture restricts which agents may hold which accounts.

(a) Businesses hold savings accounts. A business pays β once and escapes δ entirely — savings bears only τ, not δ. The Fed loses its velocity instrument on the productive economy.

(b) Businesses hold foreign accounts. Same mechanism — a business escapes δ by operating from a foreign account, where domestic velocity instruments do not apply.

Rule 3 is the minimum account restriction: businesses are confined to checking, keeping δ enforceable on the productive economy. □

Component 6 (Collection mechanisms — equity dilution and Rule 1 assessment). Remove either collection mechanism.

(a) No equity dilution. τ on listed equity must be collected as cash. The company must compute its tax liability and remit payment — a compliance decision. Corollary 2 (decision-free collection) fails. Equity dilution makes τ self-executing: shares are issued automatically at rate τ, requiring no valuation by the company.

(b) No Rule 1 assessment (last offered price). τ on registered assets applies to an undefined base. Either the owner self-reports value (compliance decision) or the government appraises (administrative discretion). Both reintroduce the information asymmetries the architecture eliminates. Corollary 2 fails.

Without these mechanisms, registered assets and listed equity become tax havens — formally subject to τ but with no decision-free path to collection. □

## Appendix B. Transition Reference Tables

The following tables enable mechanical verification of the closure claim by enumerating every transition the architecture must price.

### Table B.1. Primitive Cross-Reference

Each primitive maps to the rules that govern it, the state elements it changes, and the tables consulted.

State elements: (a) where value sits — storage type; (b) who owns value — agent type; (c) what containers exist — agents, accounts, assets; (d) how much recognized value exists.

~~~
 #   Primitive                               State           Tables               Governing rules
                                             elements        consulted
                                             changed

 1   Transact — send/receive value with      (a), (b), (d)   Transfer/loan;       1 (valuation), 2 (net value), 5 (β on
     any agent                                               Registration cost    savings entry), 9 (family zero-value),
                                                             (if registering)     11 (foreign-registered domestic), 12 (σ/
                                                                                  ρ applicability), 22 (common control)

 2   Choose transfer or loan — select        (a), (b)        Transfer/loan        2 (net value), 10 (loan forgiveness)
     between two values in a transfer/loan
     cell

 3   Choose to hold — maintain value in a    — (costs        Holding cost         6 (δ applicability), 7 (physical
     storage type                            accrue, no                           currency), 8 (bank reserves)
                                             state
                                             change)

 4   Choose account type —                   (a)             Transfer/loan (on    3 (account restrictions), 4 (individual
     open/close/move between own                             entry); Holding      asset terms), 5 (β on all savings entry)
     accounts                                                cost (ongoing)

 5   Create/dissolve/merge entity — new      (b), (c), (d)   Transfer/loan (on    14 (dissolution), 18 (nonprofits), 20
     agent enters or exits                                   distribution)        (merger/acquisition)

 6   Create/destroy/register/deregister      (c), (d)        Registration cost;   1 (valuation — offer window opens),
     assets — add or remove assets from                      Holding cost         13 (registration/deregistration)
     S_R                                                     (immediate)

 7   Change agent type — move to a           (b), (c)        Holding cost         Def. 5 (marry/divorce/birth), 15
     different row in both tables                            (new row);           (death), 16 (delisting), 17
                                                             Transfer/loan        (immigration/emigration), 19
                                                             (new row)            (bankruptcy), 21 (entity
                                                                                  reclassification)
~~~

### Table B.2. Agent Lifecycle Transitions

Every event that creates, destroys, or reclassifies an agent, with the mechanical sequence of steps and rules that fire.

### B.2a. Agent Creation

~~~
 Event         Trigger           Mechanical steps                                    Rules               Result

 Entity        Individual or     1. New agent created with chosen ownership          3, 11 (if           New agent in
 formation     government        structure and jurisdiction. 2. Checking account     foreign-            Checking row of
               executes          opened (Rule 3). 3. Owner's capital                 registered), 18     both tables. All
               Primitive 5       contribution: checking→checking at 0/0.             (if nonprofit)       positions
                                 Includes nonprofits (Rule 18 — government                                immediately priced.
                                 as 100% owner).

 Birth /       Primitive 7 —     1. New Individual agent created. 2. Checking        3, Def. 5           New Individual.
 Adoption      new family        and savings accounts available (Rule 3). 3.                             Family transfers at
               member            Domestic if at least one parent domestic.                               zero net value.
~~~

### B.2b. Agent Destruction

~~~
 Event           Trigger         Mechanical steps                                          Rules       Result

 Entity          Owner(s)        1. S_C balances → each owner's checking at 0/0            1, 2,       All value resolved
 dissolution     execute         (intra-perimeter). 2. S_R assets sold (Rule 1 price       14          into priced cells held
                 Primitive 5     discovery) and proceeds distributed, or transferred                   by surviving agents.
                                 in-kind at Rule 1 values. 3. Liabilities settled                      Agent ceases to exist.
                                 before distribution. 4. Agent and accounts removed.

 Death           Primitive 7 —   1. Accounts frozen. 2. All S_R must be sold or            1, 2,       Agent removed.
                 forced          offered for sale (Rule 1 window). 3. Proceeds +           Def. 5,     Every unit of value in
                                 balances distributed to heirs: family at zero net         15          a priced cell of a
                                 value (Def. 5), non-family at standard table costs (β                 surviving agent.
                                 on savings entry). 4. All accounts closed.

 Merger          Acquiring       1. Consideration valued under Rules 1, 2. 2.              1, 2,       Absorbed entity
 (absorbed       entity          Security holders obligated to accept exchange. 3.         14, 20      ceases to exist. All
 entity)         executes        Securities delivered to same account type as                          value resolved via
                 Primitive 5     originals (no account-type change). 4. Absorbed                       dissolution steps.
                                 entity → dissolution process (Rule 14).
~~~

### B.2c. Agent Reclassification (Agent Persists)

~~~
Event             Trigger           Mechanical steps                                 Rules       Result

Listing           Entity executes   1. Entity reclassified Private → Listed. 2.       Def. 4, 5   Entity moves to
                  Primitive 7       May issue floating shares (Def. 4). 3. Owner                  Listed row in both
                                    may reclassify owner shares to floating and                   tables. δ still
                                    floating shares to owner, subject to                          applies per Rule 6.
                                    minimum ownership requirements under                         May issue floating
                                    applicable corporate governance statutes in                  shares (Def. 4).
                                    both directions. 4. Entity moves to Listed
                                    row in both tables.

Delisting         Entity executes   1. Entity immediately reclassified Listed →       1, 2, 16    Entity in Private
                  Primitive 7       Private. 2. Floating shares cease to trade on                row immediately.
                                    public exchanges. 3. Floating shareholders                   Residual floating
                                    may sell shares back to the company at Rule                  shares are a fixed-
                                    1 value at the time of delisting. 4. Exchange                price liability until
                                    at fair price — zero net value (Rule 2), no β.               repurchased.
                                    5. Proceeds remain in holders' accounts.

Immigration       Individual        1. Open domestic checking and savings            3, 5, 17    Foreigner →
                  executes          accounts. 2. Foreign→Checking transfers at                   Individual.
                  Primitive 7       0/0. 3. Foreign→Savings transfers bear β                     Domestic accounts
                                    (Rule 5).                                                    priced per holding
                                                                                                 cost table.

Emigration        Individual        1. Bank opens foreign account if needed. 2.      5, 12, 17   Individual →
                  executes          All value from checking and savings →                        Foreigner. All
                  Primitive 7       foreign account bearing β + σ. 3. Domestic                   value in Foreign
                                    accounts closed.                                             row of both tables.

Entity            Owner share       1. Foreign account balances → new                3, 21       Foreign entity →
reclassification   transfer causes   checking account at 0/0. 2. Foreign account                  Domestic entity.
(to domestic)     entity to gain    closed (Rule 3). 3. Subsidiaries that gain                   New row in both
                  domestic status   domestic status → same process.                              tables, all positions
                  (Def. 7)                                                                       resolved.

Entity            Owner share       1. Checking balances → foreign account           17, 21      Domestic entity →
reclassification   transfer causes   bearing β + σ. 2. Checking account closed.                   Foreign entity.
(to foreign)      entity to lose    3. Subsidiaries that lose domestic status →                  New row in both
                  domestic status   same process (cascading).                                    tables, all positions
                  (Def. 7)                                                                       resolved. Markov
                                                                                                 property preserved.
~~~

~~~
 Event            Trigger              Mechanical steps                                  Rules          Result

 Marriage         Primitive 7 —        1. If foreign spouse: financial immigration        Def. 5, 17     Two agents linked.
                  form family unit     (Rule 17 process). 2. Family unit formed          (if            Zero-value
                                       (Def. 5). 3. Intra-family transfers at zero net   applicable)    domestic transfers
                                       value.                                                           between them.

 Divorce          Primitive 7 —        1. Court determines ownership division (no        Def. 5         Two independent
                  dissolve family      instruments triggered). 2. Family unit                           agents. Standard
                  unit                 dissolved between former spouses (Def. 5).                       transfer table
                                       3. All subsequent transfers at standard table                    applies.
                                       costs.

 Personal         Court order          1. All non-exempt S_R sold or offered (Rule       1, 2, 10, 19   Same agent, same
 bankruptcy       triggers             1 price discovery). 2. Proceeds distributed                      row. Reduced
                  Primitive 7          to creditors via transfer/loan table. 3.                         holdings, all in
                                       Discharged debt → loan forgiveness (Rule                         priced cells.
                                       10). 4. Accounts remain open; agent
                                       persists.

 Common           Owner share          1. Common control (Def. 6) determined. 2.         Def. 6, 22     Entities under
 control          transfer causes a    Pre-existing ownership cycles of any length                      common control.
 established      group's              netted: for each cycle, the link with the                        Intra-group: zero
                  aggregate            smallest Rule 1 value determines the                             net value with
                  holdings (direct     cancellation amount, and that value is                           compensating
                  + through            cancelled from every link (converted to                          share issuance
                  controlled           ownership percentage using each entity's                         (Rule 22(b)).
                  entities) to reach   Rule 1 valuation). Repeated until ownership
                  majority in a        forms a directed acyclic graph. 3.
                  new entity           Prohibitions extended across commonly
                                       controlled entities (Rule 22(a)).

 Common           Owner share          1. Entity exits common control. 2.                Def. 6, 22     Entity independent.
 control          transfer causes a    Subsequent transactions arm's-length —                           Standard rules
 dissolved        group's              standard Rule 1 and Rule 2 apply. 3.                             apply.
                  aggregate            Remaining cross-holdings retained at
                  holdings to fall     current Rule 1 values.
                  below majority
~~~

In-kind transfers of S_R → priced by Rule 2 on net value; cell determined by sender/receiver account type. Ongoing holding costs on positions and receivables created by these transitions — including δ per Rule 6 — are governed by the holding cost table (Section 6).

### Table B.3. Storage Type Transitions

Every way value can change storage type, with the governing rule and cost.

~~~
From       To    Scope          Mechanism                  Rule(s)                  Cost

S_C        S_S   Own            Deposit into savings       3, 4, 5                  β (one-time)
                 accounts       (Primitive 4)

S_C        S_R   With           Send cash, receive         1, 2                     0 net if at Rule 1 price; Rule 2 on
                 counterparty   registered asset from                               difference
                                seller (Primitive 1)

S_C        S_$   Own            Withdraw physical          7                        0 (deposit remains on bank's
                 accounts       currency (Primitive 4)                              books; carrying cost unchanged)

S_C        S_U   With           Send cash, receive         2 (transfer/loan table   Cash transfer priced by
                 counterparty   unregistered asset         prices the cash          transfer/loan table; received asset
                                (Primitive 1)              payment to seller)       carries no recognized value
                                                                                    (Lemma 5 — consumption)

S_S        S_C   Own            Withdraw from              —                        0
                 accounts       savings to checking
                                (Primitive 4)

S_S        S_R   With           Send savings cash,         1, 2                     0 net if at Rule 1 price
                 counterparty   receive registered asset
                                from seller

S_R        S_C   With           Sell registered asset,     1, 2                     0 net if at Rule 1 price; Rule 2 on
                 counterparty   receive cash from                                   difference
                                buyer (Primitive 1)

S_R        S_S   With           Sell registered asset,     1, 2, 5                  β on net value entering savings
                 counterparty   proceeds to own
                                savings

S_R        S_U   Own            Deregister own asset       13                       Requires zero Rule 1 value (no
                 accounts       (Primitive 6)                                       value escapes)

S_R        ∅     Own            Destroy own registered     13                       Asset removed from tax base
                 accounts       asset (Primitive 6)

S_$        S_C   Own            Deposit physical           7                        0
                 accounts       currency (Primitive 4)

∅ or S_U   S_R   Own            Register or create asset   1, 13                    Registration cost table fee; Rule 1
                 accounts       (Primitive 6)                                       offer window opens; immediate τ
                                                                                    (or τ + δ)
~~~

~~~
 From            To    Scope            Mechanism                 Rule(s)                  Cost

 Owner →         —     Own              Share reclassification     Def. 4 (within S_R)      Not a storage-type change.
 Floating              accounts         (Def. 4)                                           Category change only. If moved
                                                                                           to savings: β.

 Floating        —     Own              Share registration by     Def. 4 (within S_R)      Not a storage-type change. May
 → Owner               accounts         name (Def. 4)                                      trigger Rule 21 reclassification.
~~~

"With counterparty" rows involve two simultaneous movements — one in each direction — priced by both Table B.3 (storage-type change) and Table B.4 (transfer/loan between agents).

Indirect storage transitions. The following transitions between recognized-value storage types have no direct mechanism and must route through S_C:

~~~
 From       To        Route       Reason

 S_S        S_$       Via S_C     Rule 7: physical currency withdrawn only from checking

 S_$        S_S       Via S_C     Rule 7: physical currency deposited only into checking; then S_C→S_S bears β

 S_R        S_$       Via S_C     Sale produces S_C proceeds (Rules 1, 2); then S_C→S_$ per Rule 7

 S_$        S_R       Via S_C     Deposit to S_C (Rule 7); then purchase registered asset (Rules 1, 2)
~~~

Every indirect path passes through at least one priced transition. No storage-type change bypasses the cost tables.

Transitions involving S_U do not appear here. Unregistered assets carry no recognized value — entering or exiting S_U is either registration (∅/S_U → S_R, Table B.3) or consumption (Lemma 5), not a storage-type transfer the architecture needs to price.

Note (Ownership changes within S_R). When a registered asset changes owner without changing storage type — sale, gift, bequest, distribution, or merger consideration — the transition is priced by the transfer/loan table (Table B.4) on the net value transferred (Rule 2). The asset remains in S_R; only the agent type in element (b) of the state changes. Table B.3 enumerates storage-type changes (element (a)); Table B.4 enumerates agent-type changes (element (b)). A registered asset sale combines both tables: the asset stays in S_R (no storage-type cost), and the cash proceeds move per Table B.4 (transfer cost determined by sender/receiver account types). The Rule 1 offer window updates element (d) — the magnitude of recognized value — whether or not the sale is consummated.

### Table B.4. Transfer/Loan Table with Rule Mapping

Each cell shows: transfer cost / loan cost → governing rules.

~~~
 Sender ↓ / Receiver →   Checking         Savings                 Gov't                Foreigner

 Checking                0 / 0 → Rule 2   β / δ → Rules 2, 4, 5   β / δ → Rules 2, 5   (β+σ) / (δ+ρ) → Rules 2, 5, 12

 Savings                 0 / 0 → Rule 2   β / δ → Rules 2, 5      β / δ → Rules 2, 5   (β+σ) / (δ+ρ) → Rules 2, 5, 12

 Gov't                   0 / 0 → Rule 2   β / δ → Rules 2, 5      β / δ → Rules 2, 5   (β+σ) / (δ+ρ) → Rules 2, 5, 12

 Foreigner               0 / 0 → Rule 2   β / δ → Rules 2, 5      β / δ → Rules 2, 5   σ / ρ → Rules 2, 12
~~~

Overrides: Family transfers (Definition 5) between domestic accounts → zero net value regardless of cell.

### Table B.5. Collection Mechanism Transitions

Instruments are collected continuously or at the moment of transfer. Each collection mechanism is a transition governed by existing primitives and rules.

~~~
Mechanism          Instrument     Transition     Primitive     From → To                  Rules   Agent action
                                  type                                                            required

Equity dilution    τ on listed    Listed Co. →   1             Owner shares issued to     Def.    None — shares
                   equity         Gov't (S_R)    (automatic)   government as floating      4       issued
                                                               shares                             automatically at
                                                                                                  rate τ

Government         τ revenue      Gov't →        1             Government sells           1, 2    None —
share sale         realization    market (S_R                  floating shares on open             government sells
                                  → S_C)                       market                             continuously

Buyback            τ offset       Listed Co. →   1             Company repurchases        1, 2    Voluntary —
channel                           Gov't (S_C                   government shares at               company decides
                                  → S_R)                       market price

Non-equity         τ on non-      Owner →        1             Cash collected based on    1       None — assessed
registered asset   equity S_R     Gov't (S_C)    (automatic)   Rule 1 assessed value              via Rule 1,
tax                                                                                               collected by
                                                                                                  intermediary

Private equity     τ on private   Entity →       1             Cash collected based on    1       None — assessed
tax                equity         Gov't (S_C)    (automatic)   Rule 1 assessed value              via Rule 1,
                                                                                                  collected by
                                                                                                  intermediary

Accumulation       β              Sender →       1             Withheld by bank at        5       None — bank
tax                               Gov't (S_C)    (automatic)   moment of non-                     withholds
                                                               checking deposit

Carrying cost      δ              Owner →        1             Accrues daily, collected   6       None — bank
                                  Gov't (S_C)    (automatic)   by custodial bank                  collects

Tariff             σ              Sender →       1             Withheld by the settling   12      None — bank
                                  Gov't (S_C)    (automatic)   bank at payment                    withholds
                                                               settlement

Cross-border       ρ              Owner →        1             Accrues daily on in-       12      None —
carrying cost                     Gov't (S_C)    (automatic)   scope foreign                      custodian collects
                                                               receivables, collected
                                                               by the custodian or
                                                               designated servicing
                                                               intermediary
~~~

Every collection mechanism decomposes into Primitive 1 executed by a third-party intermediary. No collection requires agent action (Corollary 2).

Verification Checklist

The five tables together enable mechanical verification of the closure claim:

1\. Every (agent type, storage type) pair → Holding cost table (Section 6). Check: 25 cells, all defined (zero, positive, or prohibited). 2. Every (sender account, receiver account) pair → Table B.4. Check: 16 cells, all defined. 3. Every storage-type transition → Table B.3, including prohibited/indirect paths. Check: all direct paths governed by identified rules with determined costs; all indirect paths route through priced intermediaries; no path bypasses the cost tables. 4. Every agent lifecycle event → Table B.2. Check: every creation produces an agent in a priced row; every destruction resolves all value into priced cells of surviving agents; every reclassification moves the agent to a new priced row with the Rule 21 / Rule 17 process resolving all positions. 5. Every collection mechanism → Table B.5. Check: every instrument is collected by a third-party intermediary via Primitive 1; no collection requires agent action. 6. No eighth primitive → Table B.1 state elements. Any proposed action must change (a), (b), (c), or (d). Every combination of state-element changes decomposes into Primitives 1–7.

## References

Allingham, M.G. and Sandmo, A., 1972. Income tax evasion: A theoretical analysis. Journal of Public Economics, 1(3–4), pp.323–338.

Diamond, P.A. and Mirrlees, J.A., 1971. Optimal taxation and public production I: Production efficiency. American Economic Review, 61(1), pp.8–27.

Dammon, R.M. and Green, R.C., 1987. Tax arbitrage and the existence of equilibrium prices for financial assets. Journal of Finance, 42(5), pp.1143–1166.

Dynan, K.E., Skinner, J. and Zeldes, S.P., 2004. Do the rich save more? Journal of Political Economy, 112(2), pp.397–444.

Heider, F. and Ljungqvist, A., 2015. As certain as debt and taxes: Estimating the tax sensitivity of leverage from state tax changes. Journal of Financial Economics, 118(3), pp.684–712.

Kleven, H.J., Knudsen, M.B., Kreiner, C.T., Pedersen, S. and Saez, E., 2011. Unwilling or unable to cheat? Evidence from a tax audit experiment in Denmark. Econometrica, 79(3), pp.651–692.

Mirrlees, J.A., 1971. An exploration in the theory of optimum income taxation. Review of Economic Studies, 38(2), pp.175–208.

Modigliani, F. and Miller, M.H., 1958. The cost of capital, corporation finance and the theory of investment. American Economic Review, 48(3), pp.261–297.

Saez, E. and Zucman, G., 2016. Wealth inequality in the United States since 1913: Evidence from capitalized income tax data. Quarterly Journal of Economics, 131(2), pp.519–578.

Slemrod, J., 2019. Tax compliance and enforcement. Journal of Economic Literature, 57(4), pp.904–954.

Demyanov, S., 2026a. Money velocity and capital mobility. Working paper.

Demyanov, S., 2026b. A productive and progressive tax system without compliance decisions. Working paper.

Demyanov, S., 2026c. The equity-backed dollar. Working paper.
