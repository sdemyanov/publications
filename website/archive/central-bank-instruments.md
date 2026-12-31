# Two Central Bank Instruments for Money Velocity and Capital Mobility

Sergey Demyanov, PhD

Independent Researcher

sergey@demyanov.net

Working Paper — February 2026

## Abstract

The Federal Reserve has effectively one instrument — the federal funds rate — and no instrument for money velocity. Carrying costs on idle money have been proposed since Gesell (1916) and formalized by Buiter (2003, 2009), but every implementation failed because holders escaped through uncharged exit channels. A companion paper (Demyanov 2026) constructs a two-perimeter architecture that prices every recognized position and transition, and — jointly with Demyanov (2026c) for fixed nominal claims — establishes no lower-burden path through recognized positions. This paper analyzes the monetary policy implications of two instruments within that architecture: a carrying cost δ on checking-account balances and on non-exempt registered assets held on checking-account terms — a proposed enforceable velocity instrument — and a carrying cost ρ on cross-border receivables — a proposed continuously adjustable capital flow instrument. Without ρ, the Fed lacks an independent instrument on the cross-border receivables margin; without δ, the velocity of existing domestic money remains uncontrolled. Together with the federal funds rate and the reserve ratio θ, the toolkit {i, θ, δ, ρ} supplies four independently adjustable instruments operating on four distinct margins: the price of new credit, the banking system stability floor, the velocity of existing money, and the domestic-vs-international allocation of capital. The instruments do not require observing all economic activity; they price positions administered within formal infrastructure — banks, registries, custodians — that agents continue to choose because it provides enforceable property rights, payment services, and legal recourse. Whether these margins are fully orthogonal, and the associated welfare gains, remain questions for formal general equilibrium analysis. For fixed nominal claims, the no-evasion result is joint with Demyanov (2026c).

**JEL Classification:** E41, E44, E51, E52, E58, E63, F38, F41

**Keywords:** monetary policy instruments, carrying costs, demurrage, idle capital, money velocity, quantitative easing, zero lower bound, monetary transmission, capital flow management, Mundell–Fleming trilemma, Tinbergen rule, central bank toolkit

## 1. Introduction

### 1.1 The Velocity Gap

This paper argues that once monetary claims are administered through domestic-recognized payment, custody, and legal infrastructure, a central bank can in principle price two margins it currently treats as exogenous: the velocity of existing money and the stock of cross-border receivables.

In the quantity equation MV = PQ, the Fed controls M through open market operations and QE but treats V as exogenous — a variable it observes but cannot influence. When V collapsed in 2008 and again in 2020, the Fed's only option was to increase M to compensate — flooding the system with reserves that banks had no incentive to lend. M2 velocity fell from 1.99 in 2007Q3 to 1.52 by 2017Q1 — a 24% decline driven by crisis-induced cash hoarding (Benati 2020). Corporate cash holdings grew from 30% of M1 in 1980 to 86% in 2010 (Silva 2020). QE compensated for falling V by increasing M. It worked — but as a workaround for a missing instrument, not as a solution.

The QE approach created its own distortions. Rate increases now have first-order fiscal consequences: with federal debt at approximately $35 trillion, annual interest expense has exceeded $1 trillion, and every 100 basis points of tightening adds roughly $350 billion in annual debt service. Meanwhile, IORB transfers approximately $180 billion per year to commercial banks without congressional appropriation, and the Fed's cumulative operating losses have exceeded $200 billion since 2022, with zero remittances to Treasury during that period. Every element of this entanglement traces to the same root: the Fed has no velocity instrument, so it compensates with balance sheet expansion, which creates the creditor relationship, the IORB cost, and the fiscal sensitivity of rate policy.

The idea of a carrying cost on money has a substantial intellectual history — from Gesell's (1916) stamped money through Buiter's (2003, 2009) formalization in a modern monetary framework — and its failure to reach implementation illuminates the architectural problem that the companion model resolves. The Depression-era experiments were striking: Wörgl's scrip (Austria, 1932) circulated at 12–14 times the velocity of the national schilling. But central banks terminated every experiment, and none could scale beyond small communities. The ECB's negative deposit rate (2014–2022, reaching −0.5%) was the first large-scale implementation. It revealed a structural problem: banks could not pass negative rates to retail depositors, approaching what Brunnermeier and Koby (2023) term the reversal rate. Keynes (1936, Ch. 23) had identified a different obstacle: if cash bears a carrying cost, holders will flee to substitute stores of value.

Every proposal in this lineage failed for the same structural reason: each left at least one uncharged exit channel through which holders could escape the carrying cost. The companion paper (Demyanov 2026) constructs a two-perimeter architecture that prices every recognized position and transition within the architecture, and — jointly with Demyanov (2026c) for fixed nominal claims — establishes no lower-burden path through recognized positions:

Substitute registered assets on checking-account terms: δ applies to all non-exempt registered assets held on checking-account terms — not just cash. The scope is determined by the issuer test: any registered asset whose issuer is not a domestic checking account holder bears δ (Demyanov 2026, Rule 6). Holders cannot substitute into exempt assets to avoid δ without deploying capital domestically. Domestic business receivables: Intra-perimeter receivables — where both issuer and holder are domestic checking account holders — are exempt (Demyanov 2026, Rule 6), preserving Diamond–Mirrlees production efficiency. δ prices inaction, not exchange. Savings accounts: A one-time boundary tax β prices the exit from checking to savings. Holders can escape δ, but only by paying the boundary tax.

Business sheltering: Only individuals may hold savings accounts. Businesses — which hold the majority of idle capital — cannot escape δ by moving funds into a domestic savings layer; they can only avoid it by deployment or by crossing another priced boundary. Foreign assets: A tariff σ prices the transfer exit; a carrying cost ρ prices the lending exit. Capital cannot flee abroad without bearing a cost. Physical currency: Under Rule 7, a cash withdrawal does not extinguish the bank's deposit liability — the deposit remains on the bank's balance sheet, bearing ≈τ + δ whether the depositor holds the value as a bank balance or as physical notes. Bank margin compression: δ operates on account balances, not on the banking channel's spread. The reversal rate problem identified by Brunnermeier and Koby (2023) does not arise under this mechanism — a monetary implication of the architecture, not a result proved in the companion paper.

The architecture's enforcement does not rest on comprehensive surveillance. It rests on the value of the infrastructure itself. Banks provide payment services; registries enforce ownership title; custodians administer claims. Agents use these intermediaries because doing so gives them enforceable property rights, access to credit, and legal recourse. The instruments attach to positions within this infrastructure — positions agents maintain voluntarily because the alternative is forfeiting the services the infrastructure provides.¹ Enforcement is a byproduct of service provision rather than a surveillance requirement. Section 8.4 applies this logic to the foreign-to-foreign case: ρ reaches intra-foreign dollar receivables only when they are administered within domestic-recognized claim infrastructure, and foreign agents use that infrastructure because it gives them access to the US legal system as a neutral enforcement mechanism for their transactions with each other.

No single element is novel. The combination — which ensures that no holder can avoid δ without bearing a cost at least as large — is the companion paper's central result. The calibration condition δ ≥ β(r + τ), where τ is the uniform wealth tax rate on all registered assets except fixed nominal dollar claims (Demyanov 2026), ensures that the NPV of remaining in checking always exceeds the one-time cost of exiting to savings (Demyanov 2026, Lemma 2), making evasion structurally irrational rather than merely detectable. Fixed nominal dollar claims are excluded from statutory τ because, under the companion monetary architecture (Demyanov 2026c), they bear the same statutory burden through legislated dilution of the dollar unit at rate τ (Demyanov 2026, Assumption 4). Within the transactional perimeter, nominal claims bear the monetary branch's statutory erosion at rate τ together with the checking-layer carrying cost δ; δ is the policy-adjustable velocity component. This paper takes the architecture as given and analyzes the monetary policy properties of δ and ρ: their transmission mechanisms, interaction with existing instruments, counter-cyclical configuration, comparison with QE, and implementation through existing infrastructure.

¹ This participation logic is established formally in the companion proof (Demyanov 2026, Lemmas 1 and 3, Remark after Lemma 3).

### 1.2 The Cross-Border Gap

No central bank has an instrument for cross-border capital flows. Rey (2015) demonstrated that the "global financial cycle" is driven by US monetary policy — the Fed's rate decisions export financial instability worldwide, and it has no tool to modulate the spillover independently of domestic policy. The IMF formally reversed its decades-long opposition to capital flow management in 2012 and strengthened the position in 2022, acknowledging the problem is real and unresolved.

The theoretical case for a second instrument is well established. Farhi and Werning (2014), Klein and Shambaugh (2015), and Gonzalez et al. (2020) show that a second instrument expands the policy space and improves both inflation and output stability. Erten, Korinek, and Ocampo (2021) survey the growing empirical support. But no existing proposal provides an instrument with the properties central banks require: adjustable at overnight frequency, enforceable through existing infrastructure, and operating on the stock of cross-border claims rather than the flow. Transaction-based controls (taxes on inflows or outflows at the moment of crossing) are vulnerable to circumvention and timing arbitrage. FX intervention depletes reserves. Legislative controls arrive at parliamentary pace. ρ is architecturally different: a continuous carrying cost on the stock of cross-border receivables, computed by the custodian, adjustable daily, requiring no transaction to trigger and no reserves to deploy.

### 1.3 Roadmap

Section 1.4 summarizes the minimum architecture the reader needs for this paper. Section 2 restates the relevant definitions from Demyanov (2026). Section 3 derives the effects on money velocity, situates ρ within the Mundell–Fleming trilemma, and argues that the augmented toolkit operates on four distinct margins. Section 4 states the formal properties the companion proof establishes and identifies open modeling questions. Section 5 compares {i, θ, δ, ρ} to QE. Section 6 presents illustrative counter-cyclical configurations. Section 7 details implementation through existing infrastructure. Section 8 addresses objections and limitations. Section 9 concludes.

### 1.4 Minimum Architecture for This Paper

The instruments analyzed here are part of a broader six-instrument fiscal architecture (Demyanov 2026) that replaces income taxation entirely. This paper takes that architecture as given and focuses exclusively on the monetary policy properties of δ and ρ. The minimum setup the reader needs is as follows.

Two perimeters. All economic activity is partitioned into three layers separated by two priced boundaries (Figure 1). The transactional perimeter comprises all domestic checking accounts — held by businesses and individuals alike. Transactions within this perimeter bear zero cost. The accumulation layer comprises individual savings accounts, outside the transactional perimeter. The country perimeter separates domestic from foreign agents. Domestic status follows the companion proof's Definition 7: a business entity is domestic if it is controlled — through registered owner shares and recursively controlled entities — by the set of domestic family units. Jurisdiction of incorporation is irrelevant.

Two instrument pairs. Each boundary is priced by a Congressional fee (one-time, on transfers) and a Fed rate (continuous, on positions):

~~~
 Boundary                                                     Fee (Congress)                 Rate (Fed)

 Domestic: checking → savings                                 β                              δ

 International: domestic → foreign                            σ                              ρ
~~~

This paper analyzes the monetary policy properties of the two Fed-set rates: δ and ρ.

Recognized positions. The architecture recognizes value in two forms: bank account balances (checking and savings, valued at par) and registered assets (ownership recorded in a third-party title enforcement registry, valued under the companion proof's Rule 1). Unregistered assets exist, but they do not provide enforceable ownership title or durable, enforceable revenue claims within the architecture. Physical inputs to production need not be registered — revenue is collected through the registered equity or contract claim that employs the input, not through the input's own title.

Participation logic. Agents use the formal infrastructure — banks, registries, custodians — because it provides enforceable property rights, access to credit, and legal recourse. The instruments attach to positions within this infrastructure. The alternative to registration is forfeiting title enforcement, revenue capacity, and legal recourse — a choice the companion proof models as dominated under its stated calibration and participation assumptions.² Enforcement is therefore a byproduct of the infrastructure's value, not a surveillance requirement.

What this paper takes as given. The companion proof establishes: closure (every recognized position is priced, no sequence of actions reduces cost); the calibration condition δ ≥ β(r + τ), which ensures that the NPV of holding idle assets in checking always exceeds the one-time cost of transferring to savings (Lemma 2); and capital structure neutrality at δ = τ (Corollary 6), the unique point at which the architecture does not distort the debt-equity choice. Deviations of δ from τ are the transmission mechanism analyzed in this paper.

² Demyanov (2026), Lemmas 1 and 3, Remark after Lemma 3.

Figure 1. Two-perimeter architecture with instrument pairs.

~~~
  ┌─────────────────────────────────────────────────────────┐
  │            FOREIGN LAYER                                │
  │        (foreign agents / accounts)                  │
  │                                        │
  │ ┌───────────────────────────────────────────────┐                              │
  │ │        COUNTRY PERIMETER                                  │       │
  │ │       σ (transfer) / ρ (receivable)              │ │
  │ │                                  │       │
  │ │ ┌─────────────────────────────────────────┐ │ │
  │ │ │      TRANSACTIONAL PERIMETER                                    │ │ │
  │ │ │        (all domestic checking)                 │ │ │
  │ │ │                                │ │         │
  │ │ │ Businesses ←→ Businesses: 0/0                       │ │          │
  │ │ │ Businesses ←→ Individuals: 0/0                      │ │         │
  │ │ │                                │ │         │
  │ │ │ δ accrues on idle positions                    │ │ │
  │ │ │ (issuer not a domestic checking                 │ │ │
  │ │ │ account holder — Rule 6)                        │ │         │
  │ │ │                                │ │         │
  │ │ │ δ = τ: steady-state neutrality                 │ │       │
  │ │ │ δ > τ: velocity stimulus                       │ │ │
  │ │ │ δ < τ: velocity easing                     │ │       │
  │ │ │                                │ │         │
  │ │ └────────────┬────────────────────────────┘ │ │
  │ │           │                       │ │
  │ │        β (transfer) / δ (loan)               │    │
  │ │        DOMESTIC BOUNDARY                                  │        │
  │ │           │                       │ │
  │ │ ┌────────────▼────────────────────────────┐ │ │
  │ │ │      ACCUMULATION LAYER                                 │ │ │
  │ │ │ (individual savings accounts)                   │ │         │
  │ │ │                                │ │         │
  │ │ │ No δ. Bears ≈τ through inflation                │ │          │
  │ │ │ (exactly τ under Demyanov 2026c)                     │ │            │
  │ │ └─────────────────────────────────────────┘ │ │
  │ │                                  │       │
  │ └───────────────────────────────────────────────┘                              │
  │                                        │
  └─────────────────────────────────────────────────────────┘
~~~

Arrows show the direction of value movement that triggers instruments. Transfers into the transactional perimeter from any source bear zero cost (all Checking-column cells are 0/0). Businesses may hold only checking accounts (Rule 3) and cannot escape δ by moving to savings.

## 2. Architecture and Definitions

### 2.1 Two-Perimeter Architecture

For monetary-policy purposes, this paper abstracts from the full five-storage, five-agent architecture and focuses on three operational layers: domestic checking, individual savings, and foreign accounts.

Transactional layer — all businesses and individuals transacting in the domestic economy. Implemented through checking accounts. All income flows into this layer. Transactions within the layer bear zero cost. Assets not deployed in domestic production bear δ. Accumulation layer — restricted to individuals. Implemented through savings accounts. Arrival triggers β. Lending to non-checking accounts bears δ; lending back to the transactional perimeter bears zero cost. Foreign layer — positions held in foreign accounts or by foreign agents under the foreign-column rules. Cross-border transfers bear β + σ; cross-border loans/receivables bear δ + ρ.

The companion paper's formal instrument-pair structure is β/δ for the domestic boundary and σ/ρ for the international boundary. δ depends on β (the domestic boundary exit price); ρ depends on σ (the foreign boundary exit price). Domestic-to-foreign loans carry δ + ρ only because both boundaries are implicated. The companion paper (Demyanov 2026) establishes that this structure is complete: every position and every movement is priced, and no sequence of actions reduces cost below the direct path.

The remainder of this paper uses the implementation terms "checking accounts" and "savings accounts" for the transactional and accumulation layers, consistent with the companion papers. The terms refer to the architectural layers, not to existing bank products with those names, though implementation runs through existing bank infrastructure (Section 7).

### 2.2 Perimeters and Ownership

Domestic status follows Definitions 6–7 of the companion proof: a business entity is domestic if it is controlled, through owner shares and recursively controlled entities, by the set of domestic family units. Floating shares do not count for control; government control is possible; common control can span borders. Jurisdiction of incorporation is irrelevant. A foreign-registered subsidiary of a domestically controlled parent is domestic; a US-incorporated subsidiary controlled by foreign family units is foreign.

### 2.3 Instrument Definitions

This paper analyzes the monetary policy implications of two instruments from the companion architecture:

δ (delta): a carrying cost on checking-account balances and on registered assets held on checking-account terms, where the asset's issuer is not a domestic checking account holder (Demyanov 2026, Rule 6), excluding bank reserves up to the required ratio θ (Demyanov 2026, Rule 8). δ accrues daily on all such non-exempt assets — including idle cash deposits, government bonds, and foreign assets — held by domestic checking-account holders and on applicable checking-account-term claims. Throughout this paper, idle is shorthand for

"δ-bearing positions under Rule 6 of the companion proof" — positions whose issuer is not a domestic checking account holder. Securities issued by domestic companies — both listed and private — are exempt from δ (though still within the τ base where applicable), because both types hold domestic checking accounts (Demyanov 2026, Rule 3). Intra-perimeter receivables between domestic checking account holders are also exempt, preserving Diamond–Mirrlees production efficiency. Under Demyanov (2026), all income — wages, revenue, investment returns — arrives in checking accounts pre-tax; accepting δ on idle balances is strictly preferable to not receiving pre-tax income at all, making the instrument structurally unavoidable for any participant in the formal economy. The holder eliminates the cost by deploying the capital — investing, hiring, distributing, paying suppliers, or transferring to a savings account. δ's effectiveness as a velocity instrument depends on two architectural features established in the companion proof: the boundary tax β prices the exit to savings, and the restriction that only individuals may hold savings accounts ensures that the productive economy cannot shelter idle capital from δ.

ρ (rho): a carrying cost on cross-border receivables held by domestic entities and on foreign-to-foreign receivables recorded, serviced, or custodied within the domestic-recognized claim infrastructure (Demyanov 2026, Rule 12). ρ is the Fed's continuously adjustable instrument on the receivables margin, given the Congress-set transfer instrument σ. ρ accrues daily on any claim a domestic lender holds on a foreign borrower — in addition to δ, which applies to all idle assets in the lender's checking account, so that cross-border receivables bear δ + ρ — and on dollar-denominated receivables between foreign entities within the claim infrastructure through which domestic law operates, which bear ρ alone. The domestic lender eliminates both costs by lending domestically instead. As with δ, ρ's effectiveness depends on the corresponding exit being priced: the tariff σ on transfers to foreign entities ensures that holders cannot escape ρ by converting cross-border receivables into outright transfers. The foreign borrower pays nothing. Intra-group positions (a US parent's equity in its own foreign subsidiary) are excluded — the subsidiary is domestic by construction under the majority ownership chain (Definition 7). The rate is expressed as an annual percentage; the daily charge is 1/365 of the annual rate.

Both are set by the central bank, adjustable daily, and enforced through existing banking and regulatory infrastructure. The feasibility of bank-intermediated collection rests on a structural property of modern economies identified by Gordon and Li (2009): firms wanting access to the formal financial sector must maintain verifiable books, making the banking system the government's primary observation point for economic activity. Kleven, Kreiner, and Saez (2016) generalize this into a theory of firms as "fiscal intermediaries" — entities whose participation in the financial system enables third-party information reporting. δ and ρ exploit this intermediary structure: banks, custodians, and relevant registries observe the balances or claims that fall within the architecture's priced channels, so computing and debiting a carrying cost is operationally incremental.

Example. A domestic firm holds $100 million in its checking account. It faces four options under the architecture:

(a) Leave idle. The position bears δ = 2.5% annually = $2.5 million/year. This is the cost the architecture imposes on inaction.

(b) Deploy domestically. Hire workers, invest in equipment, pay suppliers, lend to another domestic firm. All of these are checking-to-checking transactions at 0/0 — no instrument applies. The deployed amount escapes δ immediately.

(c) Distribute to owner, who transfers to savings. The distribution itself is checking-to-checking at 0/0. When the owner transfers cash from checking to savings, β = 27% is withheld once. No further δ accrues on the savings balance.

(d) Lend to a foreign borrower. The resulting receivable bears δ + ρ continuously. Alternatively, the firm could transfer the funds outright to a foreign entity, bearing β + σ as a one-time cost.

The self-classification logic (Demyanov 2026, Lemma 2) determines which path the firm prefers. At r + τ = 7.5%, the NPV of perpetual δ on idle cash is δ/(r + τ) = 2.5%/7.5% = 33.3% of the position. This exceeds the one-time β of 27% — so under the companion proof's calibration, the firm is strictly better off deploying or distributing than hoarding. The architecture does not prohibit hoarding; it prices it above the alternative.

Option (d) illustrates the cross-border channel from the perspective of a single domestic holder. The full foreign architecture — including intra-foreign transactions and the claim-infrastructure trigger for ρ — is treated in Section 8.4.

### 2.4 Four Channels

The augmented toolkit {i, θ, δ, ρ} operates on four distinct channels of monetary transmission:

i → price of new credit. Higher i makes borrowing more expensive, reducing investment and consumption financed by new debt. This is the conventional interest rate channel, operating on the flow of new credit.

θ → banking system stability floor. Higher θ requires banks to hold more reserves, constraining lending capacity and strengthening the system's buffer against runs. Lower θ frees reserves for lending. The reserve ratio has been at zero since March 2020; δ on excess reserves makes it meaningful again by creating a cost differential between required and excess reserves.

δ → cost of holding capital idle. Higher δ makes it expensive to hold idle assets in checking accounts, forcing all holders — businesses and households alike — to deploy cash into productive uses: investment, hiring, distribution, consumption, or transfer to savings (triggering β). This operates on the stock of existing money across the entire economy, increasing its velocity of circulation. Within the full companion architecture, δ is designed so as not to tax intra-perimeter exchange, and Corollary 4 of the companion proof establishes production efficiency under Assumptions 4–5. Registered assets whose issuer is a domestic checking account holder — including domestic company securities and intra-perimeter receivables — are exempt (Demyanov 2026, Rule 6), ensuring that productive capital deployment bears no carrying cost. δ prices inaction, not exchange.

ρ → cost of cross-border lending. Higher ρ makes it expensive for domestic entities to hold claims on foreign borrowers, redirecting capital toward domestic lending. This operates on the allocation of existing money between domestic and international circulation.

The channels operate on distinct margins. Whether they are fully orthogonal — whether adjustments to δ leave the credit channel unaffected, and vice versa — is an open question addressed in Section 4. i operates on the flow of new credit. θ operates on the banking system's reserve structure. δ operates on the stock of idle capital across the entire economy. ρ operates on the domestic-vs-international allocation of existing capital. Each can be adjusted independently: low i with high δ encourages new borrowing while simultaneously forcing existing idle capital into circulation; high i with low ρ restrains domestic credit while allowing capital to flow abroad.

## 3. Mechanisms

### 3.1 δ and Money Velocity

Let α represent the fraction of recognized value held in δ-bearing checking-layer positions (idle cash and non-exempt checking-term claims). δ penalizes α, creating continuous pressure to reduce it. Since idle money has zero velocity by definition — it does not circulate — any reduction in α increases aggregate V. Because the two-perimeter architecture applies δ to all domestic checking accounts and applicable checking-account-term claims, the instrument reaches both corporate treasuries and household cash hoards — the two pools that together account for the vast majority of idle capital in the US economy.

ρ operates through a different channel. Dollars lent to foreign borrowers leave domestic circulation and do not contribute to domestic GDP. By increasing the cost of holding cross-border receivables, ρ shifts capital toward domestic borrowers, increasing the share of the money supply available for domestic circulation. Whether that capital actually circulates — or sits idle — depends on δ.

The combined effect transforms MV = PQ from a system with one controllable variable (M) and one exogenous variable (V) into a system where both are partially controllable. The Fed can influence nominal GDP through two complementary channels: the quantity of money circulating domestically (M, via open market operations and ρ) and the velocity of money (V, via δ). To our knowledge, no prior proposal combines enforceable velocity control with continuously adjustable capital flow management within a single architectural framework.

Table 1. Illustrative annual carrying costs at proposed steady-state rates.

~~~
 Position               Value                 δ rate     Annual       Context
                                                         cost

 Corporate treasury     $500M idle cash       2.5%       $12.5M       Comparable to a bank fee; eliminated by
 (mid-cap)                                                            deployment

 Household checking     $25,000               2.5%       $625         ~$52/month; eliminated by transfer to
 balance                                                              savings (paying β once)

 Household checking     $25,000               0.5%       $125         ~$10/month at a counter-cyclical low-δ
 balance                                                              setting

 Bank excess reserves   $1T aggregate         2.5%       $25B         Unlike IORB, penalizes rather than
                                                                      subsidizes reserve hoarding

 Cross-border           $100M to foreign      δ+ρ=       $5M          Eliminated by lending domestically instead
 receivable             borrower              5%
~~~

These magnitudes are illustrative at proposed steady-state rates. Counter-cyclical δ settings (Section 6) would produce proportionally smaller or larger costs. The relationship between δ magnitudes and aggregate velocity effects is an empirical question that formal calibration (Section 4) can partially address but cannot resolve conclusively without implementation.

### 3.2 ρ and the Mundell–Fleming Trilemma

The Mundell–Fleming trilemma — the impossibility of simultaneously maintaining free capital mobility, independent monetary policy, and exchange rate stability — has been the foundational constraint of international monetary economics since Mundell (1963) and Fleming (1962). The proof is elegant: under free capital mobility, uncovered interest parity requires i = i\* + E[Δs], where i\* is the foreign rate and E[Δs] is the expected exchange rate change. Fixing the exchange rate sets E[Δs] = 0, forcing i = i\*. Monetary independence is lost.

The trilemma has traditionally been treated as a discrete choice among three corners: fix the exchange rate and lose monetary independence, allow free capital flows and accept exchange rate volatility, or impose capital controls and accept the costs of financial isolation. ρ makes the constraint continuous. In economic substance, ρ is a price-based capital flow restriction — functionally equivalent to Chile's encaje, a Tobin tax, or any other impediment to free capital movement. When ρ enters the arbitrage condition, UIP becomes i = i\* + E[Δs] − ρ. The wedge reduces the effective return on cross-border lending. At ρ = 0, capital is fully mobile; at ρ > 0, mobility is reduced by exactly ρ. The central bank navigates the constraint surface rather than choosing a corner.

What distinguishes ρ from prior capital flow instruments is operational. First, it is stock-based rather than transaction-based: ρ accrues on the position daily, not at the moment of crossing. This eliminates timing arbitrage — splitting a large flow into small increments across the threshold date does not reduce the cost, because the cost accrues on the stock after crossing. Second, it is continuously adjustable at central bank frequency. No existing capital flow instrument operates at this frequency. Korea's macroprudential stability levy on banks' non-deposit foreign currency liabilities is genuinely stock-based but set by the Finance Ministry and adjusted roughly annually. Third, it is enforced through custodial infrastructure — the same systems that track beneficial ownership for withholding tax purposes — rather than through border controls, bank regulatory compliance, or tax collection systems. Fourth, and most fundamentally, ρ converts capital mobility from a policy regime to a policy variable — a "capital mobility rate" analogous to the policy interest rate, a combination of properties that, to our knowledge, no existing proposal achieves.

By Tinbergen's principle, the augmented toolkit institutionally supplies four independently adjustable instruments operating on four distinct margins. Whether they are fully orthogonal, and the associated welfare gains, remains a question for formal general equilibrium analysis. The contribution of ρ is converting the theoretical possibility of trilemma relaxation into an operational reality: i for domestic credit conditions, ρ for cross-border capital flows, adjusted at the same frequency.

## 4. Formal Properties and Extensions

The companion paper (Demyanov 2026) establishes three results for the six-instrument architecture of which {i, θ, δ, ρ} is a subset: (1) closure — five storage types, five agent types, and seven primitives exhaustively classify all positions and actions, every cell is priced, and no sequence of intermediate steps reduces cost; (2) instrument sufficiency — three parameters are structurally necessary, three provide independent policy control; (3) freedom sufficiency — every feasible allocation is reachable. Corollaries establish no evasion path (jointly with the companion monetary architecture for fixed nominal claims), decision-free collection, agent self-classification, Diamond–Mirrlees production efficiency under competitive credit markets, flow progressivity with stock proportionality, and capital structure neutrality at proposed calibration.

For the monetary policy instruments specifically, Demyanov (2026) establishes that δ is structurally necessary — removing it opens an unpriced path (Instrument Sufficiency, Part II) — and that ρ provides independent policy control over cross-border flows. Without ρ, foreign receivables still bear δ (since foreign borrowers are not domestic checking account holders), but the Fed loses its only instrument for adjusting the cost of cross-border lending independently of domestic conditions. Demyanov (2026) further establishes that δ preserves production efficiency (Corollary 4), that δ = τ is the unique calibration producing capital structure neutrality (Corollary 6), and that the calibration condition δ ≥ β(r + τ) is sufficient for the rate-dominance property that makes evasion structurally irrational (Lemma 2). For the same rate-dominance logic on the foreign margin, the relevant Lemma 2 comparison is the NPV of δ + ρ relative to the one-time foreign boundary charges β + σ. The evasion complementarity between δ and ρ is a formal result: shifting funds abroad by transfer bears β + σ; holding a cross-border receivable instead bears δ + ρ. Thus the foreign margin cannot be used to escape the architecture without crossing a priced boundary.

Counter-cyclical use of δ should be understood relative to the Congress-set anchor τ: δ = τ is the steady-state neutrality point (Corollary 6 of the companion proof); deviations from τ deliberately create the capital-structure wedge described there. The Lemma 2 floor δ ≥ β(r + τ) constrains how far δ can fall while maintaining the self-classification property.

Several questions remain open and require formal general equilibrium modeling:

Welfare properties. The institutional argument establishes that four instruments can target four objectives. A formal model should derive the welfare gains from augmenting {i} to {i, θ, δ, ρ} — the reduction in output and inflation variance achievable with the additional instruments — and characterize optimal instrument rules as functions of the state.

Orthogonality conditions. Section 2.4 identifies four distinct channels. Formal verification is needed: under what conditions do adjustments to δ leave the credit channel unaffected, and vice versa? The interaction between δ and i through the opportunity cost of idle cash — if δ rises, the effective cost of holding cash rises, which may substitute for some of the work i does — requires modeling.

Transition dynamics. The introduction of δ on a large base of idle assets will trigger portfolio reallocation. The speed and composition of reallocation — into productive investment, into savings (triggering β), into consumption, or into foreign assets (triggering ρ) — determines both the velocity effect and the revenue consequences. A calibrated model is needed to distinguish the first-order velocity effect from second-order general equilibrium feedbacks.

Comparative statics. How does the optimal δ vary with the level of i? At the zero lower bound, δ substitutes for QE; at positive i, the instruments may interact. The relationship between δ and V is likely nonlinear — there is some δ above which further increases yield diminishing velocity gains as precautionary demand reasserts — and characterizing this relationship is necessary for practical calibration.

These questions are the subject of a forthcoming companion paper. The present paper establishes the institutional case: the architecture that makes δ and ρ viable, the mechanism through which they operate, the properties that distinguish them from existing tools, and the implementation path through existing infrastructure.

## 5. Comparison with Quantitative Easing

QE and the proposed instruments address the same problem — insufficient nominal spending when the policy rate reaches its effective lower bound — through fundamentally different mechanisms. QE increases the quantity of money. δ increases the velocity of existing money.

Transmission mechanism. QE operates through portfolio rebalancing: the Fed buys long-term securities, driving down term premia and long-term rates, which stimulates through the wealth effect and reduced borrowing costs. The chain from asset purchase to real-economy spending involves multiple intermediary steps, each with uncertain pass-through. Fabo et al. (2021) document systematic bias in QE research: central bank researchers report significantly larger output effects than academics, suggesting the case for QE's sufficiency is weaker than official assessments indicate. δ operates through a direct cost: the holder pays daily for keeping idle checking balances and other non-exempt checking-term claims, creating an immediate incentive to deploy. The transmission chain is shorter and more direct. This parallels a broader finding in the tax administration literature: Basri, Felix, Hanna, and Olken (2021) showed experimentally that improvements in collection mechanism raise more revenue than equivalent changes in statutory rates — the binding constraint is how policy reaches the economy, not the price signal itself.

Speed. The real-economy effects of QE take 6–18 months to materialize (Krishnamurthy and Vissing-Jørgensen 2011). δ accrues daily and the decision to deploy or hold is continuous for both businesses and households. The latency is not zero — treasury and household financial decisions have their own internal timing — but it is substantially shorter than the QE transmission lag.

Distributional effects. QE's primary channel is asset price appreciation, which benefits asset holders disproportionately. Ahn, Bae, and Zhou (2024) document an additional perverse effect: during the 2022–23 tightening cycle, firms with abundant cash holdings actually benefited from rate increases by earning interest on their reserves, literally reversing the intended contractionary effect of monetary policy. δ forces idle capital across the entire economy into productive deployment — wages, investment, supplier payments, consumption — distributing benefits to workers and the real economy.

Excess reserves and IORB. The following are monetary implications of the architecture, not results proved in the companion paper: QE creates reserves that sit idle at the Fed, blunting transmission. The Fed's response was Interest on Reserve Balances (IORB) — paying banks to hold the reserves that QE created — at a current fiscal cost of approximately $180 billion per year. IORB is a subsidy for reserve hoarding: it rewards the behavior that δ penalizes. With δ on excess reserves, IORB becomes redundant and contradictory. Banks shed excess reserves naturally, returning to a scarce-reserves framework where the Fed controls the overnight rate through open market operations.

Exit and the zero lower bound. QE requires active unwinding — selling assets or allowing them to mature — over years, with market disruption at each stage. δ and ρ require no unwinding: the central bank sets the rate to zero. No assets to sell, no taper to manage, no balance sheet to normalize. And δ has no lower bound problem: it can be raised to any level regardless of where i stands. The toolkit gains stimulus capacity at exactly the moment the current toolkit is exhausted.

None of this implies that QE should be abandoned. QE may remain appropriate in catastrophic liquidity crises where the financial system requires massive reserve injection. The argument is that δ provides a first-line alternative for ordinary recessions and a complement for extraordinary ones, reducing the frequency and magnitude of QE episodes.

## 6. Illustrative Counter-Cyclical Configurations

The following configurations are heuristic illustrations of how the augmented toolkit might be deployed across macroeconomic scenarios. They are not derived from an optimizing model and should not be read as optimal policy rules; formal welfare analysis and orthogonality verification remain for future work (Section 4).

The augmented toolkit {i, θ, δ, ρ} can be configured for different macroeconomic conditions. The following table summarizes instrument settings across six scenarios, with δ expressed relative to the Congress-set anchor τ:

~~~
 Scenario           i         θ    δ    ρ    Mechanism

 Steady state       —         —    =    —    δ = τ is the neutrality point (Corollary 6); no capital-structure distortion
                                   τ

 Recession /        ↓         ↓    >    ↑    δ above τ forces idle cash into circulation; low i and low θ encourage
 hoarding                          τ         lending; ρ retains capital domestically

 Overheating        ↑         ↑    <    ↓    δ below τ permits cash rest; ρ allows capital outflow, reducing domestic
                                   τ         demand

 Supply shock       ↑         —    <    ↓    i for inflation credibility; δ below τ eases velocity pressure; ρ drains
                    modest         τ         excess domestic liquidity

 Liquidity crisis   ↓ to 0    ↓    <    ↑    Low i and low θ provide liquidity; δ below τ allows companies to
                                   τ         accumulate cash buffers; ρ retains capital domestically

 Capital flight     —         —    —    ↑↑   ρ slows outflows without touching i or domestic conditions
~~~

The critical design feature is that δ is expressed relative to the Congress-set anchor τ. δ > τ increases velocity pressure (the capital-structure wedge incentivizes deployment over distribution); δ < τ eases velocity pressure and allows cash buffers. The Lemma 2 floor δ ≥ β(r + τ) constrains how far δ can fall while maintaining the self-classification property. The Fed already controls all lending through the federal funds rate and reserve requirements; δ and ρ extend this authority to idle capital and cross-border allocation.

A second feature is the partial decoupling of monetary policy from the yield curve. Every tool the Fed currently possesses operates through interest rates: i sets the short end, QE and QT move the long end, forward guidance shifts expectations across the curve. The Fed cannot pursue its mandate without moving government borrowing costs as a first-order side effect. δ provides stimulus through velocity rather than the yield curve. ρ addresses capital flows without touching the yield curve at all. Each 100 basis points of i the Fed does not need to impose reduces government debt service by roughly $350 billion annually. The fiscal entanglement described in Section 1.1 is not merely a cost of the current system — it is a cost that δ and ρ specifically reduce.

## 7. Implementation

### 7.1 Design Properties

δ and ρ share four design properties that distinguish them from existing policy instruments:

Central bank authority. δ and ρ are set by the Fed, not by Congress. This places them alongside i as technocratic monetary instruments rather than legislative fiscal measures. Chile's encaje (1991–1998) required government decree; Brazil's IOF tax required finance ministry action; Tobin's tax would require international treaty. δ and ρ require only enabling legislation granting the Fed authority to set the rates.

Continuous adjustability. Both rates can change daily, at the same operational frequency as the federal funds rate. Chile's encaje was changed three times in seven years. Brazil's IOF was adjusted roughly annually. δ and ρ can respond to economic conditions in real time.

Custodial enforcement. Collection occurs through the banking system and securities depositories — the same infrastructure that currently computes interest, withholds taxes, and reports positions. No new enforcement bureaucracy is needed.

Balance-sheet specificity. δ accrues on a specific asset category (idle assets on checking-account terms). ρ accrues on a specific balance sheet item (cross-border receivables). Both avoid the bluntness of border measures or blanket transaction taxes.

### 7.2 δ: Collection Through the Banking System

Banks compute the daily δ accrual on checking account balances and deduct it from the account, remitting to the designated government account. For non-custodied registered assets such as land, collection is based on the Rule 1 assessed value and linked to the owner's designated account, administered through the relevant title registry. Each custodian or registry already observes holdings continuously — computing and debiting δ is operationally incremental.

The analysis of δ and ρ in this paper does not depend on any particular collateral-eligibility rule. Such rules can, if desired, be specified to align with the broader monetary architecture set out in Demyanov (2026c).

## 8. Objections and Limitations

### 8.1 "δ Is a Tax on Savings"

It is not. δ is a tax on idle assets in transactional accounts — the holding pattern, not the stock. An individual who transfers checking balances to a savings account escapes δ entirely, bearing β once and inflation continuously. Under the joint fiscal–monetary architecture, nominal balances bear the monetary branch's statutory erosion at rate τ (Demyanov 2026c); absent that companion architecture, fixed nominal claims remain the residual limitation identified in the companion proof. A business that deploys cash into wages, investment, or supplier payments escapes δ by deploying. δ penalizes inaction, not accumulation. The accumulation channel (savings accounts, bearing β on entry) is deliberately preserved and incentivized.

### 8.2 "Holders Need Precautionary Buffers"

They do. Individuals can transfer precautionary savings to savings accounts at any time, paying β once and escaping δ entirely. The instrument is counter-cyclical by design: during financial crises, δ below τ allows companies to accumulate cash buffers while low i and low θ ensure credit availability (Section 6). During demand shortfalls with hoarding rather than genuine liquidity stress, δ above τ forces idle cash into circulation.

### 8.3 "ρ Is a Capital Control"

It is — a price-based capital flow management measure, functionally similar to instruments the IMF has progressively endorsed. The IMF's 2022 Institutional View review accepted preemptive capital flow management measures even outside inflow surges, a dramatic evolution from the Washington Consensus position. The question is not whether price-based capital flow management is legitimate — the consensus has shifted — but whether ρ is a better implementation than existing alternatives. Section 3.2 argues that it is, on grounds of continuous adjustability, central bank control, and enforcement through existing infrastructure.

### 8.4 ρ Enforcement on Foreign-to-Foreign Lending

Under Rule 12, ρ applies to intra-foreign receivables only when the receivable is recorded, serviced, or custodied within the domestic-recognized claim infrastructure. The legal trigger is therefore not dollar denomination or payment settlement alone, but the claim's administration by an intermediary subject to domestic law and capable of recognizing and implementing legal determinations affecting the claim. Collection is by the custodian or designated servicing intermediary responsible for recording or administering the receivable. US correspondent banking and New York-law documentation are practical channels through which offshore dollar claims may enter that infrastructure, not independent triggers. A foreign lender that structures a claim entirely outside such infrastructure can avoid ρ, but does so by forgoing the enforcement, servicing, and liquidity advantages of domestic-recognized channels. The architecture therefore need not cover every offshore dollar transaction; it needs those channels to remain sufficiently valuable that a substantial share of foreign-to-foreign dollar receivables continues to pass through priced infrastructure.

### 8.5 Limitations

The instruments are untested at the proposed scope. The ECB's negative interest rate policy provides the closest empirical analogue, but it applied only to excess reserves — a far narrower base. The magnitude of the velocity effect at various δ rates across the full checking-account base is an empirical question that the formal model (Section 4) can partially address through calibration but cannot resolve conclusively without implementation.

Political feasibility depends on context. In isolation, imposing a carrying cost on checking accounts would face opposition. But the broader architecture replaces income taxation with position-based instruments (τ, β, δ, σ, ρ, θ, plus the monetary architecture for nominal claims); δ is the monetary-policy instrument operating within the checking layer. Granting the Fed authority over a new class of instruments will face congressional skepticism. Additionally, δ reduces business demand for government bonds, creating a transition period during which Treasury yields may rise as the holder composition adjusts. The Fed controls the pace through δ calibration — starting low and increasing gradually — but the yield adjustment requires coordination between the Fed and Treasury. These are political constraints, not economic ones, but they are real.

## 9. Conclusion

The Federal Reserve has a dual mandate and, effectively, one instrument. When that instrument proved insufficient in 2008, the response was not to add instruments but to improvise — and QE, however effective, remains an improvisation with significant side effects. The carrying cost on idle money has been proposed since Gesell, formalized by Buiter, and partially tested by the ECB — but every attempt failed because holders could escape through uncharged exits. The companion paper (Demyanov 2026) constructs the architecture that closes every exit; this paper has analyzed the monetary policy properties of two instruments within that architecture.

The carrying cost δ would give the Fed an enforceable instrument for money velocity — to our knowledge, the first such proposal with a complete enforcement architecture. The carrying cost ρ would give the Fed a continuously adjustable capital flow instrument operating on the stock of cross-border receivables rather than on transaction flows. Together with the federal funds rate and the reactivated reserve ratio, the augmented toolkit {i, θ, δ, ρ} supplies four independently adjustable instruments operating on four distinct margins — the price of new credit, the banking system stability floor, the cost of holding existing capital idle, and the cost of cross-border lending — each independently adjustable and enforceable through existing infrastructure. Demyanov (2026) establishes that δ is structurally necessary, that it preserves Diamond–Mirrlees production efficiency within the transactional perimeter, and that δ = τ is the unique calibration producing capital structure neutrality. The companion papers develop the broader fiscal architecture (Demyanov 2026, 2026b) and the monetary system within which these instruments arise (Demyanov 2026c).

The instruments require the full two-perimeter architecture of Demyanov (2026) — without it, the uncharged exit channels that defeated every prior velocity proposal remain open. They do not require international coordination. They do not require new enforcement bureaucracies. They require enabling legislation and the willingness to recognize that the current toolkit, designed for an era of stable velocity and limited capital mobility, is incomplete for the world as it actually operates.

The toolkit has been incomplete for sixty years. It need not remain so. This paper establishes the institutional case for adding δ and ρ to the toolkit; formal welfare characterization and orthogonality remain for future work.

## References

Ahn, J., E. Bae, and J. Zhou (2024). The role of corporate cash holdings in the transmission of monetary policy tightening. IMF Working Paper 2024/245.

Altavilla, C., L. Burlon, M. Giannetti, and S. Holton (2019). Is there a zero lower bound? The effects of negative policy rates on banks and firms. ECB Working Paper 2289.

Basri, M.C., M. Felix, R. Hanna, and B.A. Olken (2021). Tax administration versus tax rates: Evidence from corporate taxation in Indonesia. American Economic Review 111(12), 3827–3871.

Benati, L. (2020). Money velocity and the natural rate of interest. Journal of Monetary Economics 114, 44–63.

Brunnermeier, M.K. and Y. Koby (2023). The reversal interest rate. Journal of Financial Economics 159, 103– 867.

Buiter, W.H. (2003). Overcoming the zero bound on nominal interest rates with negative interest on currency: Gesell's solution. Economic Journal 113(490), 723–746.

Buiter, W.H. (2009). Negative nominal interest rates: Three ways to overcome the zero lower bound. North American Journal of Economics and Finance 20(3), 213–238.

Demyanov, S. (2026). Decision-free taxation: A formal proof. Working Paper. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6287978

Demyanov, S. (2026b). A productive and progressive tax system without compliance decisions. Working Paper.

Demyanov, S. (2026c). The equity-backed dollar. Working Paper.

Diamond, P.A. and J.A. Mirrlees (1971). Optimal taxation and public production I: Production efficiency. American Economic Review 61(1), 8–27.

Eggertsson, G.B., R.E. Juelsrud, L.H. Summers, and E. Getz Wold (2024). Negative nominal interest rates and the bank lending channel. Review of Economic Studies 91(4), 2201–2275.

Erten, B., A. Korinek, and J.A. Ocampo (2021). Capital controls: Theory and evidence. Journal of Economic Literature 59(1), 45–89.

Fabo, B., M. Jancokova, E. Kempf, and L. Pastor (2021). Fifty shades of QE: Comparing findings of central bankers and academics. Journal of Monetary Economics 120, 1–20.

Farhi, E. and I. Werning (2014). Dilemma not trilemma? Capital controls and exchange rates with volatile capital flows. IMF Economic Review 62(4), 569–605.

Fisher, I. (1933). Stamp Scrip. Adelphi Company.

Fleming, J.M. (1962). Domestic financial policies under fixed and under floating exchange rates. IMF Staff Papers 9(3), 369–380.

Gesell, S. (1916). The Natural Economic Order. (English translation, 1958.)

Gonzalez, A., F. Hamann, and D. Rodríguez (2020). Monetary policy for commodity-exporting economies: A multi-instrument approach. Working Paper.

Goodfriend, M. (2000). Overcoming the zero bound on interest rate policy. Journal of Money, Credit and Banking 32(4), 1007–1035.

Gordon, R.H. and W. Li (2009). Tax structures in developing countries: Many puzzles and a possible explanation. Journal of Public Economics 93(7–8), 855–866.

Keynes, J.M. (1936). The General Theory of Employment, Interest and Money. Macmillan.

Klein, M.W. and J.C. Shambaugh (2015). Rounding the corners of the policy trilemma: Sources of monetary policy autonomy. American Economic Journal: Macroeconomics 7(4), 33–66.

Kleven, H.J., C.T. Kreiner, and E. Saez (2016). Why can modern governments tax so much? An agency model of firms as fiscal intermediaries. Economica 83(330), 219–246.

Krishnamurthy, A. and A. Vissing-Jørgensen (2011). The effects of quantitative easing on interest rates: Channels and implications for policy. Brookings Papers on Economic Activity (Fall), 215–287.

Mundell, R.A. (1963). Capital mobility and stabilization policy under fixed and flexible exchange rates. Canadian Journal of Economics and Political Science 29(4), 475–485.

Rey, H. (2015). Dilemma not trilemma: The global financial cycle and monetary policy independence. NBER Working Paper 21162.

Rogoff, K. (2016). The Curse of Cash. Princeton University Press.

Silva, A.F. (2020). Strategic liquidity mismatch and financial sector stability. Review of Financial Studies 33(1), 3696–3733.

Tinbergen, J. (1952). On the Theory of Economic Policy. North-Holland.
