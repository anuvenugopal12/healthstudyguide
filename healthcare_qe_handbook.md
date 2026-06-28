# Healthcare QE Handbook

A practical training manual for a Quality Engineer moving from general insurance QA into US Healthcare, Medicare claims, and provider contracts.

## How to Use This Guide

Read this handbook in layers.

1. Start with Modules 1 and 2 until the ecosystem and data flow feel normal.
2. Move to Modules 3 through 6 to understand claims, contracts, and adjudication.
3. Use Modules 7 through 10 as your working QE reference during project work.
4. Keep Module 11 open whenever acronyms start piling up.

## Acronym Survival Starter (Read This First)

If you are new to healthcare, acronyms will feel like a second language. Use this section as your fast decoder while you learn the modules.

| Acronym | Plain-English meaning | Where you will see it | Insurance QA analogy |
|---|---|---|---|
| CMS | Federal regulator for Medicare and Medicaid rules | Policy, coverage rules, payment methods, compliance docs | Similar to a central regulator setting non-negotiable claim rules |
| EDI | Electronic Data Interchange (standard machine-to-machine healthcare files) | 837, 835, 270, 271, 276, 277, 278 transactions | Like structured claim files moving between insurer systems |
| NPI | National Provider Identifier (10-digit provider ID) | Claim header/line, provider APIs, contract selection | Similar to a producer/vendor identifier used for routing and payment |
| TIN | Tax Identification Number for provider billing entities | Provider setup, contract tables, payment and tax reporting | Like legal entity tax ID used for financial settlement |
| ERA | Electronic Remittance Advice (usually 835 content) | Provider payment outputs after claim adjudication | Similar to detailed payment explanation sent to claim submitter |
| EOB | Explanation of Benefits to member | Member portal, correspondence, claim outcome artifacts | Similar to customer-facing claim settlement explanation |
| COB | Coordination of Benefits (which payer is primary/secondary) | Eligibility, adjudication edits, payment adjustments | Similar to multi-policy liability ordering in insurance claims |
| NCCI | National Correct Coding Initiative (code pairing/edit rules) | Claim edit engine for procedure combinations and bundling | Similar to business edit rules that block invalid code combinations |
| HIPAA | US law and standards for protected health data and transactions | Security controls, audit requirements, EDI standards | Similar to strict privacy/compliance controls for sensitive data |
| DOS | Date of Service | Every claim line, eligibility checks, pricing date logic | Similar to date-of-loss/date-of-event driving coverage |
| POS | Place of Service | Claim lines, pricing logic, benefit tiers | Similar to location-based rating or rule selection |
| ICD-10 | Diagnosis coding system | Clinical context, medical necessity edits, claims | Similar to standardized loss-cause coding taxonomy |
| CPT/HCPCS | Procedure/service coding systems | Pricing, fee schedules, authorization, bundling edits | Similar to service code catalog used for pricing and adjudication |

Things senior QEs know:
- You do not need to memorize all acronyms at once. You need to know which ones drive adjudication decisions first: DOS, NPI, CPT/HCPCS, ICD, COB, and contract terms.
- If a claim pays wrong, check the controlling identifiers and dates before checking UI labels.

Common mistakes new QEs make:
- Confusing EOB (member communication) with ERA/835 (provider remittance communication).
- Treating NPI and TIN as interchangeable. They are not.
- Ignoring COB indicators and then misreading valid payment reductions as bugs.

Things senior QEs know:
- Healthcare systems usually fail at boundaries between enrollment, benefits, contracts, and claims.
- A claim defect is often not a claim defect. It may be a provider setup defect, a benefit configuration defect, or bad source data.
- You become useful faster by learning the flow and failure points, not by memorizing every acronym on day one.

Common mistakes new QEs make:
- Treating every denial as a bug instead of checking whether the business rule was correct.
- Looking only at UI status and not validating claim header, line, payment, and accumulator records.
- Forgetting that date of service drives eligibility, benefit, pricing, and contract version selection.

Remember this for interviews:
- Explain the end-to-end claim journey clearly.
- Show that you understand both business rules and technical validation.
- Always mention eligibility, benefits, prior auth, pricing, accumulators, and provider contracts.

## Module 1 - Healthcare Overview

### Explanation

The US healthcare ecosystem is a network of members, providers, payers, employer groups, government programs, clearinghouses, and regulatory bodies. If you come from insurance QA, think of a healthcare claim as a financial transaction similar to a property or travel claim, but with more coding standards, more external regulations, and more real-time dependencies such as eligibility, provider contracts, benefits, and authorization.

Healthcare is not one market. It is several markets operating side by side:
- Medicare for older adults and certain disabled individuals.
- Medicaid for low-income populations, administered jointly by federal and state governments.
- Commercial insurance funded by employers or individuals.
- Marketplace plans sold through ACA exchanges.
- Medicare Advantage plans run by private payers under CMS contract.

### Why These Concepts Exist

They exist because healthcare financing in the US is fragmented. Different populations have different funding sources, coverage rules, networks, and reimbursement methods. Systems exist to answer three core questions:
- Is this person covered?
- Is this service covered?
- How much should be paid, and by whom?

### Who Uses Them

- Members or patients use plans to access care.
- Providers use them to verify coverage and get paid.
- Payers use them to manage risk, benefits, provider networks, and payments.
- Employers use them to sponsor group coverage.
- CMS and state agencies use them to regulate and fund programs.
- QEs use them as the business foundation behind every test case.

### Key Terms You Must Know

| Term | Simple meaning | Why it matters to QE |
|---|---|---|
| CMS | Federal agency that governs Medicare and Medicaid rules | Source of payment, coverage, and transaction rules |
| Medicare | Federal insurance program mainly for age 65+ and some disabled members | Critical for claims, enrollment, and payment logic |
| Medicaid | Public program for low-income populations | Often state-specific and rules vary heavily |
| Commercial Insurance | Private insurance funded by employers or individuals | Different benefit and contract logic than Medicare |
| Marketplace | ACA exchange plans | Important for enrollment and premium subsidy flows |
| Medicare Advantage | Private plan that administers Medicare benefits | Combines CMS rules with payer-specific operations |
| HMO | Network-restricted model with PCP/referral controls | High risk for network and referral claim edits |
| PPO | Broader network model with tiered cost sharing | High risk for in/out-of-network pricing defects |
| EPO | Exclusive provider network without broad out-of-network access | Similar network validation risk to HMO |
| POS | Hybrid model mixing referral structure with out-of-network options | More complicated benefit and cost-sharing logic |
| Provider | Doctor, hospital, lab, pharmacy, facility, or clinician | Contracting and payment depend on provider identity |
| Member | Covered person receiving benefits | Eligibility and accumulators attach here |
| Subscriber | Person who holds the policy or coverage contract | Important for enrollment and dependent relationships |
| Dependent | Covered spouse or child tied to subscriber | Tests often fail in subscriber-dependent mapping |
| Employer Group | Company that sponsors commercial coverage | Group-level benefit and eligibility configurations matter |

### Real-World Analogy

Think of healthcare like airline operations plus banking plus regulation. The provider delivers the service like an airline delivering a flight, the payer determines what is payable like a bank processing a transaction, and CMS acts like a powerful regulator setting non-negotiable operating rules.

### Mermaid Diagram

```mermaid
flowchart TD
    Member[Member / Patient] --> Provider[Provider]
    Provider --> Claim[Claim / Encounter Data]
    Claim --> Payer[Payer / Health Plan]
    Payer --> Adjudication[Adjudication Engine]
    Adjudication --> Payment[Payment]
    Payment --> EOB[EOB to Member]
    Payment --> ERA[835 / ERA to Provider]
    CMS[CMS / Regulators] --> Payer
    Employer[Employer Group] --> Payer
```

### Practical Example

A Medicare Advantage member visits an in-network cardiologist. The provider checks eligibility, renders care, submits a professional claim, and the payer adjudicates it using benefit rules, contract rates, prior auth logic, and member accumulators.

### Common Bugs

- Provider shown as in-network in directory but priced as out-of-network in claims.
- Member active in enrollment UI but terminated in adjudication source tables.
- Medicare Advantage claim routed to wrong line of business logic.
- Subscriber and dependent identifiers mismatched in downstream APIs.

### QE Checkpoints

- Verify line of business before testing any rule.
- Confirm plan type and network model.
- Check whether member, subscriber, and dependent relationships are correct.
- Identify whether the issue belongs to enrollment, benefits, provider, contract, or claims.

### Interview Tips

When asked about healthcare basics, explain the ecosystem first, then explain how payer, provider, and member interact through claims and benefits.

### Summary

Healthcare testing starts with ecosystem literacy. If you do not understand who funds the care, who delivers the care, and who adjudicates the claim, later topics will feel random.

### Practice Questions

1. What is the difference between Medicare and Medicare Advantage?
2. Why does plan type matter to claim testing?
3. How is a provider different from a member or subscriber?

## Module 2 - Healthcare Data Flow

### Explanation

The core healthcare data flow is:

Patient -> Provider -> Claim -> Payer -> Adjudication -> Payment -> EOB -> Remittance -> Appeals

Each step introduces new systems, statuses, and failure points. If you come from insurance QA, think of it as FNOL to adjudication to payment, except healthcare often processes at line level, code level, and contract level.

### Sequence Diagram

```mermaid
sequenceDiagram
    participant M as Member
    participant P as Provider
    participant C as Clearinghouse
    participant H as Health Plan
    participant A as Adjudication Engine
    participant F as Finance / Payment

    M->>P: Receives care
    P->>H: Eligibility check or 270/271 flow
    P->>C: Submit 837 claim
    C->>H: Route claim file
    H->>A: Validate and adjudicate claim
    A->>F: Create payable or denial record
    F->>P: 835 / ERA remittance
    F->>M: EOB
    P->>H: Appeal or corrected claim if needed
```

### Every Actor Explained

- Patient or member: receives care and owes cost share depending on benefits.
- Provider: performs care and submits claims.
- Clearinghouse: intermediary that validates and routes EDI transactions.
- Payer: owns plan rules, adjudication, provider contracts, and payment.
- Adjudication engine: evaluates business rules, pricing, and payment responsibility.
- Finance or payment system: creates payment, remittance, and accounting outputs.
- Appeals team: handles disputes, corrected claims, and reconsideration.

### Where Systems Interact

- Eligibility platforms interact with provider portals and service APIs.
- Claim intake interacts with clearinghouse feeds and EDI parsers.
- Adjudication interacts with benefits, contracts, authorizations, and accumulators.
- Payment interacts with remittance generation, EFT, and ledger posting.
- Appeals interact with workflow systems and historical claim versions.

### Practical Example

A provider submits a professional claim with two lines. The first line pays. The second line denies for missing prior authorization. The EOB shows member responsibility for line 1 and denial reason for line 2. The provider corrects the authorization and resubmits only line 2.

### Sample Flow Events

| Step | Artifact | Example |
|---|---|---|
| Eligibility | 270/271 | Provider checks if member is active |
| Claim submission | 837P or 837I | Claim sent electronically |
| Adjudication | Internal rule engine record | Eligibility, benefits, pricing evaluated |
| Payment | Payment batch record | EFT or check prepared |
| Member communication | EOB | Member sees what was paid and owed |
| Provider communication | 835 / ERA | Provider sees line-level remittance |
| Appeals | Appeal case or corrected claim | Provider disputes denial |

### API Example

```json
{
  "memberId": "M123456789",
  "providerNpi": "1234567890",
  "dateOfService": "2026-06-14",
  "serviceType": "professional"
}
```

### Database Example

```sql
select ch.claim_id,
       ch.claim_status,
       cl.line_number,
       cl.line_status,
       pm.payment_amount,
       eob.eob_id
from claim_header ch
join claim_line cl on cl.claim_id = ch.claim_id
left join payment_detail pm on pm.claim_line_id = cl.claim_line_id
left join eob_header eob on eob.claim_id = ch.claim_id
where ch.claim_id = 'CLM10024567';
```

### Common Production Issues

- Claim reaches adjudication before eligibility data is refreshed.
- 837 accepted by clearinghouse but rejected by payer parser.
- EOB generated with stale claim status after reprocessing.
- 835 totals do not match internal payment detail totals.

### QE Checkpoints

- Trace one claim from intake through payment artifacts.
- Validate both header-level and line-level outcomes.
- Confirm outbound communication matches internal adjudication results.

### Practice Questions

1. What is the difference between an EOB and an 835?
2. Why is the clearinghouse not the same as the payer?
3. What systems would you inspect if payment is correct but remittance is wrong?

## Module 3 - Medicare Claims

### Explanation

Medicare claims are formal requests for payment for covered healthcare services. In projects, you do not test only the claim form. You test the entire claim context: enrollment, provider eligibility, authorization, coding, pricing, cost share, and communication.

### Claim Types

| Claim type | Typical use | Common format | QE focus |
|---|---|---|---|
| Professional | Physician or outpatient professional services | CMS-1500 / 837P | CPT, modifiers, NPI, POS, fee schedule |
| Institutional | Hospital or facility claims | UB-04 / 837I | Revenue codes, bill type, DRG, APC |
| Pharmacy | Drug claims | NCPDP formats | NDC, days supply, formulary, refill rules |
| Dental | Dental services | 837D / dental forms | Tooth codes, procedure-specific edits |
| Vision | Eyecare and optical benefits | Varies by payer | Benefit limitations and vendor carve-outs |
| Paper claims | Manual submission | CMS-1500 or UB-04 | OCR, manual review, higher rejection risk |
| Electronic claims | EDI submission | 837 family | Parsing, mapping, required field validation |

### Why They Exist

Claims exist because providers need a standardized way to tell a payer what service was delivered, to whom, by whom, when, and why. Without codes and structured claim data, payment would be subjective and audit-unfriendly.

### Where They Appear

- Provider billing systems
- Clearinghouse feeds
- Payer intake systems
- Claim APIs or claim-status APIs
- Adjudication tables
- Remittance outputs
- Reporting and finance systems

### Core EDI Transactions

| Transaction | Purpose | What QE validates |
|---|---|---|
| 837P | Professional claim submission | Required fields, CPT, NPI, diagnosis linkage |
| 837I | Institutional claim submission | Revenue code, bill type, DRG / APC inputs |
| 837D | Dental claim submission | Dental-specific coding and member benefits |
| 835 | Payment/remittance advice | Allowed amount, denial reason, member cost share |
| 270 | Eligibility inquiry | Request syntax and member lookup behavior |
| 271 | Eligibility response | Coverage dates, plan, benefit details |
| 276 | Claim status request | Claim lookup and request rules |
| 277 | Claim status response | Status mapping and timing |
| 278 | Prior authorization request/response | Service auth rules and decision status |

### Real Example

A cardiologist submits an 837P for CPT 99214 with ICD-10 I10. The claim includes member ID, rendering NPI, billing NPI, date of service, place of service 11, modifier 25, and billed amount 220.00. The adjudication engine checks the member's Medicare Advantage PPO plan, finds active coverage, validates the provider contract, calculates allowed amount 145.00, applies a 20.00 copay, and pays 125.00.

### Sample Claim JSON

```json
{
  "claimId": "CLM-20260614-1001",
  "claimType": "professional",
  "member": {
    "memberId": "M123456789",
    "planType": "Medicare Advantage PPO",
    "lineOfBusiness": "Medicare"
  },
  "provider": {
    "billingNpi": "1234567890",
    "renderingNpi": "1234567891",
    "tin": "11-2223333",
    "specialty": "Cardiology"
  },
  "serviceLines": [
    {
      "lineNumber": 1,
      "dateOfService": "2026-06-14",
      "procedureCode": "99214",
      "diagnosisCodes": ["I10"],
      "modifier": ["25"],
      "placeOfService": "11",
      "units": 1,
      "billedAmount": 220.00
    }
  ]
}
```

### Sample 837P Segment View

```text
NM1*IL*1*DOE*JANE****MI*M123456789~
NM1*85*2*HEART CARE GROUP*****XX*1234567890~
NM1*82*1*SMITH*JOHN****XX*1234567891~
DTP*472*D8*20260614~
HI*ABK:I10~
SV1*HC:99214:25*220*UN*1***11~
```

### Where QE Validates

- EDI parser accepted the claim.
- Member and provider identifiers map correctly.
- Diagnosis and procedure combinations follow rules.
- Claim lands in claim header and claim line tables correctly.
- Benefit, authorization, and contract rules fire correctly.
- 835 output matches adjudication results.

### Database Example

```sql
select ch.claim_id,
       ch.claim_type,
       ch.member_id,
       cl.line_number,
       cl.procedure_code,
       cl.allowed_amount,
       cl.paid_amount,
       cl.denial_code
from claim_header ch
join claim_line cl on ch.claim_id = cl.claim_id
where ch.claim_id = 'CLM-20260614-1001';
```

### API Example

```http
POST /api/claims
Content-Type: application/json
```

```json
{
  "claimType": "professional",
  "memberId": "M123456789",
  "providerNpi": "1234567890",
  "serviceDate": "2026-06-14",
  "procedureCode": "99214",
  "diagnosisCodes": ["I10"]
}
```

### Negative Scenarios

- Member ID valid format but member terminated on date of service.
- Provider active in directory but not contracted for the service date.
- Diagnosis supports visit but not procedure.
- Prior auth exists but for different service dates.
- Billing NPI valid but rendering NPI excluded.
- Duplicate 837 file submitted by clearinghouse retry.

### Common Bugs

- Claim line accepted but diagnosis pointer not mapped.
- 837 parser swaps billing and rendering provider fields.
- Institutional claim bill type mapped to wrong product logic.
- Pharmacy claim applies medical deductible instead of pharmacy benefit logic.
- Dental claim routed to core medical pricing engine by mistake.

### QE Checkpoints

- Understand which claim types your project truly processes.
- Learn the minimum required data for each claim format.
- Validate both syntax and business rule outcomes.
- Keep sample EDI snippets, JSON payloads, and SQL lookups ready.

### Interview Tips

If asked about Medicare claims, explain claim types, then explain the adjudication gates, then explain how you validate claim outputs technically.

### Summary

A Medicare claim is not just a form. It is a structured business event that depends on enrollment, coding, benefits, contracts, and pricing.

### Practice Questions

1. What is the difference between 837P and 837I?
2. Why can one encounter generate multiple claims?
3. What would you validate first if a professional claim prices incorrectly?

## Module 4 - Claim Lifecycle

### Explanation

Claims move through statuses. Those statuses are not cosmetic. They reflect different business states, trigger different downstream events, and determine who sees what in UI, APIs, EOBs, and remittance.

### Core Statuses

| Status | Meaning | Typical business rule |
|---|---|---|
| Received | Claim arrived | File or API accepted into intake |
| Validated | Required fields passed syntax checks | Claim can move into edits |
| Rejected | Claim failed intake or format checks | No adjudication performed |
| Pending | Claim waiting on information or workflow | Human or system dependency unresolved |
| Priced | Allowed amount determined | Contract and fee schedule selected |
| Adjudicated | Business rules completed | Ready for final disposition |
| Approved | Payment authorized | May still await batch payment |
| Denied | Business rule failed | Reason code assigned |
| Paid | Payment released | EOB and 835 often generated |
| Voided | Prior paid claim reversed | Financial reversal required |
| Adjusted | Previously processed claim corrected | Original may be replaced |
| Reprocessed | Claim re-run through engine | Often after config or data fix |

### Why Statuses Exist

They exist so systems can distinguish a bad file from a business denial, a clean payable claim from a suspended workflow item, and an original payment from a corrected or reversed one.

### Real Production Example

A claim is initially denied for missing authorization. Later the authorization record is loaded retroactively, and operations reprocess the claim. If the claim reprocesses successfully, the system must move it from denied to approved or paid, create a new payment entry, and keep the original denial history for audit.

### Database Change Example

```sql
select status_hist.claim_id,
       status_hist.status_code,
       status_hist.status_timestamp,
       status_hist.status_reason
from claim_status_history status_hist
where status_hist.claim_id = 'CLM-20260614-1001'
order by status_hist.status_timestamp;
```

### API Payload Example

```json
{
  "claimId": "CLM-20260614-1001",
  "status": "Denied",
  "lineStatuses": [
    {
      "lineNumber": 1,
      "status": "Denied",
      "reasonCode": "CO-15",
      "reasonText": "Prior authorization not obtained"
    }
  ]
}
```

### Business Rules by Status

- Received: intake timestamp created.
- Validated: required data exists and field formats pass.
- Rejected: business processing stops before adjudication.
- Pending: workflow or external dependency blocks completion.
- Priced: contract and fee schedule resolved.
- Adjudicated: final business logic applied, including member liability.
- Approved: payment authorized.
- Paid: payment released and remittance produced.
- Voided: prior payment reversed.
- Adjusted: corrected claim outcome replaces prior result.
- Reprocessed: claim re-entered the engine using updated data or rules.

### Common Production Issues

- Header status says paid but line status still denied.
- Reprocessed claim creates duplicate EOBs.
- Voided claim reverses payment but not accumulator usage.
- Pending claim released without required documentation.
- Adjusted claim keeps original denial reason on outbound API.

### QE Checkpoints

- Always validate status at header and line level.
- Confirm status history, not just current status.
- Check whether downstream systems reflect the latest state.
- Test reversal and adjustment accounting carefully.

### Practice Questions

1. What is the difference between rejected and denied?
2. Why can a claim be approved but not yet paid?
3. What data would you validate after a claim is voided?

## Module 5 - Provider Contracts

### Explanation

Provider contracts tell the payer how a provider participates in the network and how the payer should pay for services. If claims are the transaction, provider contracts are one of the main pricing rulebooks behind the transaction.

### Why Contracts Exist

They exist because healthcare payers and providers negotiate payment rates, service scope, filing limits, network participation, and operational rules. Without contracts, claims would have no authoritative source for rate and network logic.

### Key Terms

| Term | Meaning | QE relevance |
|---|---|---|
| Network Contract | Agreement placing provider in-network | Controls benefit tier and allowed amount logic |
| Fee Schedule | Rate table by CPT/HCPCS or service category | Core pricing validation source |
| Negotiated Rate | Contracted payment amount | Used to derive allowed amount |
| Allowed Amount | Contract-recognized amount eligible for sharing between plan and member | Basis for cost sharing and payment |
| Capitation | PMPM payment independent of service count | Different from fee-for-service testing |
| Fee For Service | Payment by billed service | Most common professional pricing model |
| Value Based Care | Payment tied to quality or outcomes | Often includes incentive or shared savings logic |
| DRG | Inpatient grouped hospital payment | Claim grouping and case payment logic |
| APC | Outpatient facility grouping and payment | Institutional outpatient pricing |
| RVU | Relative value component in physician pricing | Explains physician fee variation |
| Modifier | CPT qualifier affecting payment or meaning | High-risk pricing change driver |
| TIN | Tax ID for provider entity | Affects provider identity and contracting |
| NPI | National Provider Identifier | Used in claim routing and pricing selection |
| Taxonomy | Provider classification code | Important for specialty-specific rules |
| Specialty | Clinical discipline | Can influence eligibility for procedures and contracts |

### How Contracts Affect Claims

Contracts decide:
- Whether the provider is in-network.
- Which rate or methodology applies.
- Whether special rules or carve-outs apply.
- Whether modifiers change payment.
- Whether timely filing limits are met.
- Whether service location or specialty changes pricing.

### Contract Hierarchy

In many payer systems, pricing selection follows a hierarchy such as:
- Provider group contract before individual contract, or vice versa depending on business rules.
- Location-specific rates before default rates.
- Service carve-out contracts before standard medical contracts.
- Current effective version before historical or future versions.

### Overlapping and Retroactive Changes

Overlapping contracts and retroactive changes are dangerous because the system must decide which rate version wins for the date of service. A retro contract load can trigger mass reprocessing and new payments.

### Sample Provider Contract

```json
{
  "contractId": "PC-2026-0019",
  "providerGroupName": "Heart Care Group",
  "tin": "11-2223333",
  "billingNpi": "1234567890",
  "effectiveDate": "2026-01-01",
  "terminationDate": "2026-12-31",
  "networkStatus": "In Network",
  "paymentMethodology": "Fee Schedule",
  "specialty": "Cardiology",
  "feeSchedule": [
    {"procedureCode": "99214", "allowedAmount": 145.00},
    {"procedureCode": "93000", "allowedAmount": 35.00}
  ],
  "timelyFilingDays": 180,
  "modifiers": ["25", "59", "26", "TC"],
  "authorizationRules": ["MRI", "CT"]
}
```

### Provider Types and Contract Differences

- Solo physician: usually simpler individual contracting.
- Group practice: billing entity plus rendering provider complexity.
- Hospital: separate facility pricing, often DRG or APC.
- Lab: specialty rates and reference lab rules.
- Pharmacy: often managed through PBM rather than medical claims engine.
- Home health: episode or visit-based payment with auth dependencies.

### Credentialing and Enrollment

Credentialing verifies whether the provider is clinically and legally qualified. Provider enrollment determines whether the payer can process claims from that provider. Contracting determines how those claims should pay. These are separate but related controls.

### Pricing Engines and Contract Loading

Pricing engines usually take claim data, provider identity, location, specialty, date of service, and service codes, then select the best applicable contract or fee schedule rule. Contract loading defects are common because legal terms must be translated into system configuration.

### Database Example

```sql
select pc.contract_id,
       pc.effective_date,
       pc.termination_date,
       pc.network_status,
       fs.procedure_code,
       fs.allowed_amount
from provider_contract pc
join fee_schedule fs on fs.contract_id = pc.contract_id
where pc.billing_npi = '1234567890'
  and '2026-06-14' between pc.effective_date and pc.termination_date;
```

### Common Bugs

- Wrong fee schedule version selected by date of service.
- Individual contract overrides group contract incorrectly.
- Modifier pricing rule ignored for technical or professional component split.
- Out-of-network indicator correct in UI but wrong in pricing engine.
- Contract amendment loaded prospectively instead of retroactively.
- Terminated contract still used for current claims.

### QE Checkpoints

- Validate contract selection inputs first: NPI, TIN, specialty, place of service, location, date.
- Check network status and payment method separately.
- Test historical claims when amendments or renewals happen.
- Compare signed contract rules to configured system rules.

### Interview Tips

Senior QEs talk about contract hierarchy, effective dating, modifier impact, and retroactive changes. Juniors usually stop at “verify rates.”

### Practice Questions

1. Why is allowed amount not the same as billed amount?
2. What happens when two contracts overlap for the same provider?
3. Why are provider enrollment, credentialing, and contracting not interchangeable?

## Module 6 - Claims Adjudication Engine

### Explanation

The adjudication engine is the decision-making core of the claims platform. It determines whether a claim should pay, deny, pend, or reprice, and how responsibility is split between payer and member.

### Decision Order Matters

A common simplified order is:
1. Intake validation
2. Duplicate detection
3. Eligibility check
4. Coordination of benefits
5. Benefit check
6. Prior authorization check
7. Medical necessity check
8. Provider validation
9. Pricing
10. Cost sharing
11. Accumulator update
12. Final disposition

### Why This Exists

If pricing ran before eligibility or benefits, you could waste system effort and create inconsistent outcomes. The order exists to stop claims at the earliest valid failure point and to preserve consistent status and denial reasons.

### Concepts You Must Know

| Concept | Meaning | Why it matters |
|---|---|---|
| Deductible | Amount member pays before plan starts sharing cost | Affects first-dollar payment logic |
| Copay | Fixed amount paid by member | Often service-specific |
| Coinsurance | Percentage of allowed amount paid by member | Depends on benefit tier |
| Out-of-Pocket Maximum | Annual limit on covered member cost share | Requires accumulator accuracy |
| Accumulator | Running year-to-date usage or spend balance | Drives deductible and OOP logic |
| Benefit Plan | Member’s configured coverage design | Controls covered services and cost share |
| Eligibility | Whether member was covered on service date | Gatekeeper for claim payment |
| Authorization | Pre-approval requirement | Common denial source |
| Medical Necessity | Clinical justification for service | Often tied to diagnosis and policy |
| Pricing Engine | Rule engine that picks contract rate | Converts claim data into allowed amount |
| Edit | Validation or business rule check | Produces reject, pend, or deny |

### Practical Example

A member has a 100 dollar deductible remaining, 20 percent coinsurance after deductible, and no copay for an outpatient service. The claim line allowed amount is 300 dollars. The engine first applies the 100 dollar deductible, then calculates 20 percent coinsurance on the remaining 200 dollars, making member liability 140 dollars and plan payment 160 dollars.

### Sample Adjudication API Response

```json
{
  "claimId": "CLM-20260614-1001",
  "adjudicationStatus": "Approved",
  "allowedAmount": 300.00,
  "memberResponsibility": {
    "deductible": 100.00,
    "coinsurance": 40.00,
    "copay": 0.00,
    "total": 140.00
  },
  "planPayment": 160.00,
  "accumulators": {
    "deductibleUsedYtd": 900.00,
    "oopUsedYtd": 1450.00
  }
}
```

### Common Production Issues

- Deductible applied after coinsurance instead of before.
- Out-of-pocket max updated on denied claim.
- Prior authorization bypassed for only one product line.
- Duplicate edit fires before corrected-claim logic and blocks valid resubmission.
- Benefits engine says covered but pricing engine selects excluded carve-out path.

### QE Checkpoints

- Validate the decision order, not just the final amount.
- Compare accumulator balances before and after adjudication.
- Test line-level mixed outcomes within the same claim.
- Use manual math to verify allowed amount split.

### Practice Questions

1. Why does edit order matter?
2. What is the difference between authorization and medical necessity?
3. What would you check if deductible looks correct but OOPM is wrong?

## Module 7 - QE Perspective

### Explanation

This is the working module. For each healthcare topic, the QE mindset is: what data drives the behavior, what rule decides the outcome, where is that rule configured, how is the result surfaced, and what are the highest-risk failure modes?

### What a QA Engineer Validates

- Correct business rule outcome
- Correct status and reason code
- Correct database persistence
- Correct API output
- Correct UI display
- Correct payment and remittance output
- Correct audit history
- Correct handling of reversals and reprocessing

### Common Defect Categories

- Eligibility timing defects
- Contract version defects
- Prior authorization mismatches
- Accumulator miscalculations
- Incorrect denial reason mapping
- Provider identity mismatches
- UI/API/db inconsistency defects
- Data refresh or integration lag defects

### Smoke Tests

- Member eligibility lookup succeeds.
- Provider directory lookup succeeds.
- Claim submits and reaches received status.
- Simple clean professional claim adjudicates.
- Payment batch creates output.
- Claim status inquiry shows latest status.
- Authorization lookup responds.

### Regression Areas

- Effective date logic
- Contract loading and amendments
- Benefit plan changes
- Fee schedule updates
- Accumulator resets
- Authorization rules
- EDI parser changes
- Denial reason text changes

### API Validations

- Status code and schema validation
- Field-level business rule validation
- Consistent identifiers across APIs
- Idempotency on resubmission or retry
- Correct error payloads for invalid requests

### Database Validations

- Header/line consistency
- Status history creation
- Payment detail creation
- Accumulator update correctness
- Contract version selected for service date
- Audit rows for reprocessing and reversals

### UI Validations

- Member-facing EOB clarity
- Provider-facing claim status accuracy
- Contract or provider directory visibility
- Search filters and status drill-down
- Correct display of denial reasons and responsibility

### Automation Opportunities

- Eligibility checks by API
- Claims API submission and status validation
- SQL-backed payment math assertions
- Regression suites for top denial reasons
- Contract rate validation for high-volume CPTs
- Smoke packs for daily file ingestion and pricing flows

### Negative Testing

- Invalid member with valid provider
- Valid member with invalid provider
- Covered service with missing auth
- Duplicate claim with changed claim-control number
- Timely filing one day after limit
- Correct CPT with unsupported diagnosis

### Boundary Testing

- Effective date minus one day, exact day, plus one day
- Contract termination day and next day
- Deductible remaining at 0.01, 0.00, and full amount
- Filing limit at 89, 90, 91 days or applicable thresholds
- OOPM just below and just above threshold

### Performance Concerns

- Large 837 file ingestion
- Batch adjudication times
- Payment batch generation windows
- Provider search latency
- Claim status inquiry under volume

### Data Dependencies

- Member enrollment and benefit source loads
- Provider master and contract loads
- Authorization feeds
- Fee schedule versioning
- Accumulator prior history
- EDI parser code tables

### Test Data Strategy

- Keep reusable members for active, terminated, COB, high-deductible, and OOP-met scenarios.
- Keep provider sets for in-network, out-of-network, terminated, excluded, and non-credentialed scenarios.
- Keep contract scenarios for fee schedule, DRG, capitation, carve-out, and overlapping date versions.
- Keep claims for clean, deny, pend, void, adjust, and reprocess flows.

### Things Senior QEs Know

- The hardest bugs are usually cross-system state bugs, not simple UI defects.
- One bad reference load can cause hundreds of downstream claim errors.
- A clean test case is useful, but a boundary test case is where most healthcare defects are found.

### Common Mistakes New QEs Make

- Not validating source configuration.
- Trusting one system of record too early.
- Ignoring line-level processing.
- Testing only current claims and not historical reprocessing.

### Practice Questions

1. What are your top smoke tests for a claims release?
2. How would you design test data for provider contract regression?
3. What cross-system validations would you automate first?

## Module 8 - Database

### Explanation

Healthcare claims systems are highly data-driven. Even if the UI looks correct, the database often reveals the real story: which rule fired, which contract version was selected, which line denied, and whether payment and accumulators were persisted correctly.

### Important Tables

| Table | What it stores |
|---|---|
| claim_header | Claim-level identifiers, status, member, provider summary |
| claim_line | Line-level service details, pricing, denial, payment |
| member | Member demographics and identifiers |
| member_eligibility | Enrollment spans and product membership |
| benefit_plan | Benefit design and cost-sharing configuration |
| authorization | Prior authorization records |
| provider | Provider master, NPI, TIN, specialty, location |
| provider_contract | Contract header and network information |
| fee_schedule | Procedure-level rates |
| accumulator | Deductible and OOP balances |
| payment_header | Payment batch and financial output summary |
| payment_detail | Claim line payment amounts |
| diagnosis_code | Diagnosis master or reference data |
| procedure_code | CPT/HCPCS reference data |

### ER Diagram

```mermaid
erDiagram
    MEMBER ||--o{ MEMBER_ELIGIBILITY : has
    MEMBER ||--o{ CLAIM_HEADER : owns
    CLAIM_HEADER ||--o{ CLAIM_LINE : contains
    PROVIDER ||--o{ CLAIM_HEADER : bills
    PROVIDER ||--o{ PROVIDER_CONTRACT : has
    PROVIDER_CONTRACT ||--o{ FEE_SCHEDULE : contains
    CLAIM_LINE ||--o{ PAYMENT_DETAIL : produces
    MEMBER ||--o{ ACCUMULATOR : tracks
    BENEFIT_PLAN ||--o{ MEMBER_ELIGIBILITY : governs
    AUTHORIZATION ||--o{ CLAIM_LINE : supports
```

### Useful Joins

```sql
select ch.claim_id,
       ch.claim_status,
       m.member_id,
       p.billing_npi,
       cl.line_number,
       cl.procedure_code,
       cl.allowed_amount,
       cl.paid_amount,
       pc.contract_id,
       fs.allowed_amount as contract_allowed_amount
from claim_header ch
join member m on m.member_id = ch.member_id
join provider p on p.provider_id = ch.provider_id
join claim_line cl on cl.claim_id = ch.claim_id
left join provider_contract pc
  on pc.provider_id = p.provider_id
 and cl.date_of_service between pc.effective_date and pc.termination_date
left join fee_schedule fs
  on fs.contract_id = pc.contract_id
 and fs.procedure_code = cl.procedure_code
where ch.claim_id = 'CLM-20260614-1001';
```

### Validation SQL Examples

Header and line status consistency:

```sql
select ch.claim_id,
       ch.claim_status,
       count(*) as line_count,
       sum(case when cl.line_status = 'Denied' then 1 else 0 end) as denied_lines
from claim_header ch
join claim_line cl on cl.claim_id = ch.claim_id
where ch.claim_id = 'CLM-20260614-1001'
group by ch.claim_id, ch.claim_status;
```

Accumulator update check:

```sql
select member_id,
       accumulator_type,
       amount_used_before,
       amount_used_after,
       source_claim_id
from accumulator_audit
where source_claim_id = 'CLM-20260614-1001';
```

Retro contract pricing validation:

```sql
select cl.claim_id,
       cl.line_number,
       cl.date_of_service,
       cl.allowed_amount,
       pc.contract_id,
       fs.allowed_amount as expected_allowed
from claim_line cl
join provider_contract pc
  on pc.provider_id = cl.rendering_provider_id
 and cl.date_of_service between pc.effective_date and pc.termination_date
join fee_schedule fs
  on fs.contract_id = pc.contract_id
 and fs.procedure_code = cl.procedure_code
where cl.claim_id = 'CLM-20260614-1001';
```

### Common DB-Focused Defects

- Status history missing for reprocessed claims.
- Header shows network tier A while line pricing used tier B.
- Payment detail created without payment header linkage.
- Contract selected correctly but wrong fee schedule row joined.
- Accumulator audit row missing after paid claim.

### QE Checkpoints

- Learn the primary keys and foreign keys for core claims data.
- Always know how to trace from claim header to payment detail.
- Save reusable SQL for claim, payment, contract, and accumulator validation.

### Practice Questions

1. Why is line-level validation essential in claims databases?
2. What join would you use to validate expected contract rate selection?
3. How would you prove a reprocessed claim created a new audit trail?

## Module 9 - API Testing

### Explanation

Healthcare APIs often expose the same business concepts as EDI and batch systems, but in simpler payloads. Even when your project is EDI-heavy, APIs are commonly used for member lookup, provider search, claim status, authorization, payment status, and internal integration.

### Eligibility API

Purpose:
- Check whether a member is active and what benefits apply.

Sample request:

```json
{
  "memberId": "M123456789",
  "dateOfService": "2026-06-14",
  "serviceType": "specialist_visit"
}
```

Sample response:

```json
{
  "memberId": "M123456789",
  "active": true,
  "product": "Medicare Advantage PPO",
  "coverageStart": "2026-01-01",
  "coverageEnd": "2026-12-31",
  "pcpRequired": false,
  "benefitTier": "In Network Preferred"
}
```

Validation rules:
- Reject unknown member IDs.
- Return inactive when DOS falls outside enrollment span.
- Return correct product and benefit tier.

### Claim API

Purpose:
- Receive claims or expose claim status.

Sample request:

```json
{
  "claimId": "CLM-20260614-1001"
}
```

Sample response:

```json
{
  "claimId": "CLM-20260614-1001",
  "status": "Paid",
  "paidAmount": 125.00,
  "memberResponsibility": 20.00
}
```

Validation rules:
- Claim not found returns appropriate 404 or business error.
- Paid amounts match payment tables.
- Claim status reflects latest adjudication event.

### Authorization API

Purpose:
- Validate whether prior auth exists and whether it matches service details.

Sample request:

```json
{
  "memberId": "M123456789",
  "providerNpi": "1234567890",
  "serviceCode": "70553",
  "serviceDate": "2026-06-14"
}
```

Sample response:

```json
{
  "authorizationRequired": true,
  "authorizationFound": false,
  "status": "Missing"
}
```

### Provider API

Purpose:
- Search provider network status, specialty, and contract-related visibility.

### Member API

Purpose:
- Retrieve demographic and coverage details.

### Payment API

Purpose:
- Expose payment detail, remittance status, or payment batch results.

### Status Codes You Commonly Validate

- 200 for success
- 400 for bad request or validation failure
- 401 or 403 for auth issues
- 404 for missing resource
- 409 for duplicate or conflicting requests
- 422 for semantically invalid data
- 500 for unexpected platform errors

### Automation Example in Python

```python
import requests

payload = {
    "memberId": "M123456789",
    "dateOfService": "2026-06-14",
    "serviceType": "specialist_visit",
}

response = requests.post("https://example.test/api/eligibility", json=payload)
assert response.status_code == 200
body = response.json()
assert body["active"] is True
assert body["product"] == "Medicare Advantage PPO"
```

### Common API Bugs

- Response says member active but product code is stale.
- Claim status API reflects header status but not corrected line outcomes.
- Authorization API ignores provider specialty or location filters.
- Provider API returns network status from directory cache instead of pricing source.
- Payment API returns rounded values that differ from 835 totals.

### QE Checkpoints

- Validate payload meaning, not just schema.
- Correlate API results to db records and UI displays.
- Test retry, idempotency, and duplicate submissions.

### Practice Questions

1. What makes a provider API result correct beyond HTTP 200?
2. How would you validate a claim API against the database?
3. What is a dangerous false positive in an eligibility API?

## Module 10 - Real Project Knowledge

### How Senior QEs Investigate Production Issues

1. Confirm scope: one claim, one provider, one product, or many?
2. Identify the first wrong artifact: intake, eligibility, claim, contract, payment, or communication.
3. Freeze the timeline: date of service, load date, adjudication date, payment date.
4. Compare expected rules to actual configuration.
5. Validate source reference data before blaming the claim.
6. Check whether the issue started after a release, load, patch, or vendor file.
7. Pull one clean comparison claim that behaved correctly.
8. Trace header, line, payment, status history, and audit records.
9. Validate outbound artifacts like EOB and 835.
10. Decide whether the defect requires config fix, code fix, data fix, or reprocessing.

### 100 Common Production Defects

1. Member active in UI but termed in adjudication source.
2. Contract effective date loaded one day late.
3. Wrong fee schedule selected for service date.
4. Duplicate claim edit blocks corrected claim.
5. Authorization exists but wrong service code linked.
6. Billing NPI valid but rendering NPI excluded.
7. Out-of-network claim paid as in-network.
8. In-network claim priced as out-of-network.
9. Deductible applied after copay instead of before.
10. Coinsurance calculated on billed instead of allowed amount.
11. OOPM updated on denied claim.
12. Facility claim grouped to wrong DRG.
13. APC logic missed outpatient modifier.
14. Revenue code not mapped after code table update.
15. Diagnosis pointer lost in 837 parse.
16. Claim rejected for format due to parser regression.
17. Claim accepted twice from retry file.
18. Timely filing days configured incorrectly by product.
19. Medicare Advantage claim routed to commercial rules.
20. Original Medicare claim routed to MA contract engine.
21. COB order reversed.
22. Secondary payer pays as primary.
23. EOB denial text mismatched reason code.
24. 835 remittance totals differ from payment detail.
25. Payment batch omitted approved claims.
26. Approved claim remained in pending queue.
27. Provider directory shows active after contract termination.
28. Contract termination stops continuity-of-care exception claims.
29. Modifier 25 ignored in pricing.
30. Modifier 59 triggers wrong bundling edit.
31. Technical component paid as professional component.
32. Place of service defaulted incorrectly.
33. Group contract overrides individual carve-out incorrectly.
34. Retro amendment reprices future claims only.
35. Reprocessed claim created duplicate payment.
36. Voided claim reversed payment but not accumulators.
37. Adjusted claim did not suppress original EOB.
38. Claim status API returns stale cached status.
39. Provider specialty mismatched taxonomy mapping.
40. Excluded provider paid due to stale credentialing data.
41. OIG excluded provider not denied.
42. Expired license did not pend or deny.
43. Pharmacy deductible applied to medical claim.
44. Medical accumulator updated from pharmacy claim.
45. Vision claim routed to core medical benefits.
46. Dental claim allowed under medical policy incorrectly.
47. Subscriber and dependent IDs crossed.
48. Child dependent treated as subscriber in claims output.
49. Member merge caused duplicate eligibility spans.
50. Benefit plan change applied prospectively but not retroactively.
51. Authorization API validates only member, not provider.
52. Provider lookup ignores location when selecting contract.
53. Specialty-specific rate applied to wrong specialty.
54. Clean claim TAT clock started on wrong timestamp.
55. Pend release skipped required documentation check.
56. Manual override not written to audit history.
57. Appeal overturned denial but claim not reprocessed.
58. Reprocessed claim still shows old denial in UI.
59. EFT issued but payment API shows unpaid.
60. ERA generated without matching EOB event.
61. Claim header shows paid while one line denied incorrectly.
62. One denied line prevented other clean lines from paying.
63. High-volume file caused partial load with silent failures.
64. 271 response omitted benefit tier detail.
65. 276 status request returned wrong claim due to ID normalization.
66. 277 response mapped internal status incorrectly.
67. 278 auth response returned approved for expired auth.
68. Contract file load skipped one provider group.
69. TIN change broke provider matching.
70. NPI reused in test data caused false duplicate results.
71. Member accumulators reset mid-year accidentally.
72. Calendar-year reset not applied on January 1.
73. Leap-year date logic broke DOS validation.
74. Claim line units defaulted to 1 on import.
75. Negative adjustment amounts posted with wrong sign.
76. Medicare crossover logic not applied.
77. MSP rules ignored for working-aged member.
78. LCD or NCD edit not refreshed after policy update.
79. NCCI bundling rule version not updated.
80. Claim allowed amount exceeded billed amount.
81. Contract percent-of-charge logic rounded incorrectly.
82. Capitation roster ignored mid-month disenrollment.
83. PCP reassignment did not update capitation attribution.
84. Hospital claim paid under physician contract.
85. Physician claim priced using facility APC table.
86. Taxonomy-specific auth rule not applied.
87. EPO plan allowed out-of-network pricing incorrectly.
88. POS plan referral requirement bypassed.
89. Marketplace subsidy data leaked into claims path unexpectedly.
90. Employer group migration dropped benefit riders.
91. Provider location closure not reflected in network availability.
92. Contract amendment loaded but cache not refreshed.
93. Status history missing after bulk reprocessing.
94. UI rounded member cost share differently from API.
95. SQL report excluded voided claims from audit counts.
96. Claim image linked to wrong claim ID.
97. Clearinghouse acknowledgment not stored.
98. Duplicate remittance sent to provider.
99. Resubmitted claim retained original control number incorrectly.
100. Payment reversal posted to wrong ledger account.

### 50 Interview Questions

1. Explain the end-to-end healthcare claim flow.
2. What is the difference between Medicare and Medicare Advantage?
3. What is the difference between 837P and 837I?
4. What is the difference between rejected and denied?
5. How do provider contracts affect claims pricing?
6. What is allowed amount?
7. What is the difference between billed, allowed, and paid amount?
8. How do deductible and coinsurance interact?
9. What is an accumulator?
10. What is prior authorization?
11. What is medical necessity?
12. What is COB?
13. What is MSP?
14. What is a rendering provider?
15. What is a billing provider?
16. What is the significance of NPI and TIN?
17. Why do effective dates matter in claims?
18. How would you test a retroactive contract change?
19. How would you validate a denied claim?
20. How would you validate a paid claim?
21. What SQL would you run for a pricing defect?
22. How would you investigate a wrong copay defect?
23. What is an EOB?
24. What is an 835?
25. What is a 270/271 pair?
26. What is a 276/277 pair?
27. What is a 278 transaction?
28. What are common Medicare claim denial reasons?
29. What are common contract defects?
30. How do HMO and PPO claims differ?
31. How would you design smoke tests for claims?
32. What high-risk regression areas exist in healthcare?
33. How would you test accumulators?
34. Why is line-level validation important?
35. What is a carve-out?
36. What is capitation?
37. What is DRG?
38. What is APC?
39. What is RVU?
40. What would you automate first in a claims project?
41. How do you test duplicate claim logic?
42. How do you test timely filing?
43. How do you test provider credentialing impacts?
44. How do you test claim adjustments?
45. How do you test claim voids?
46. How do you test reprocessed claims?
47. How would you troubleshoot a mismatch between UI and DB?
48. How do senior QEs differ from junior QEs in healthcare?
49. How do you investigate cross-system production issues?
50. What would you learn first in your first month on a healthcare QE project?

### 50 API Scenarios

1. Active member eligibility success.
2. Termed member eligibility failure.
3. Unknown member lookup.
4. Eligibility request with invalid DOS format.
5. Claim submit clean professional claim.
6. Claim submit duplicate request.
7. Claim submit invalid CPT.
8. Claim submit invalid diagnosis.
9. Claim submit inactive provider.
10. Claim submit out-of-network provider.
11. Claim submit missing auth service.
12. Claim status request for existing claim.
13. Claim status request for unknown claim.
14. Claim status on reprocessed claim.
15. Authorization lookup approved case.
16. Authorization lookup missing case.
17. Authorization lookup expired auth.
18. Provider search by specialty.
19. Provider search by network status.
20. Provider search by location.
21. Member API returns subscriber with dependents.
22. Member API returns inactive coverage.
23. Payment API for paid claim.
24. Payment API for denied claim.
25. Payment API for voided payment.
26. Payment API rounding validation.
27. Idempotent eligibility retry.
28. Idempotent claim submit retry.
29. Invalid auth token handling.
30. 404 on non-existent resource.
31. 422 on semantically invalid payload.
32. Claim correction API scenario.
33. Appeal API create request.
34. Appeal API duplicate appeal request.
35. Provider termination reflected in API.
36. Contract update reflected in provider API.
37. Benefit tier mismatch validation.
38. OOP accumulator API check.
39. Deductible accumulator API check.
40. COB indicator exposed in API.
41. MSP indicator exposed in API.
42. API latency under load.
43. Batch-to-API sync delay check.
44. Stale cache invalidation after reprocessing.
45. Pagination on provider search.
46. Sorting on claim history API.
47. Partial response field omission defect.
48. Incorrect status code with error body.
49. Unexpected nulls in payment response.
50. Data masking for PHI in lower environments.

### 50 Database Scenarios

1. Claim header inserted correctly.
2. Claim line count matches source payload.
3. Status history row created at intake.
4. Eligibility span selected for DOS.
5. Benefit plan version selected correctly.
6. Provider contract selected by DOS.
7. Fee schedule row matched CPT code.
8. Modifier-specific rate selected correctly.
9. Out-of-network tier selected correctly.
10. Authorization row linked to claim line.
11. Duplicate claim fingerprint stored.
12. Denial code stored at line level.
13. Payment detail created only for payable lines.
14. Payment header totals match details.
15. Accumulator updated after paid claim.
16. Accumulator unchanged after denied claim.
17. Reprocessed claim audit row inserted.
18. Voided payment reversal row inserted.
19. Adjusted claim points to original claim.
20. Status history timestamps ordered correctly.
21. Rendering and billing provider IDs linked correctly.
22. Subscriber-dependent relationship persisted correctly.
23. Contract amendment version active correctly.
24. Historical contract preserved after renewal.
25. Referral record linked for HMO claim.
26. PCP assignment row effective on DOS.
27. Claim image metadata linked correctly.
28. Clearinghouse acknowledgment stored.
29. 835 remittance row linked to payment batch.
30. EOB row linked to claim header.
31. COB primary payer indicator stored.
32. MSP flag stored correctly.
33. Revenue code saved on facility line.
34. DRG code stored after grouping.
35. APC code stored for outpatient facility line.
36. NCCI edit result stored.
37. LCD or NCD policy hit logged.
38. Non-credentialed provider pend row created.
39. OIG exclusion flag stored.
40. Taxonomy mapped to specialty correctly.
41. TIN change history preserved.
42. Provider location row selected correctly.
43. Timely filing calculation persisted.
44. Appeal case linked to original claim.
45. Corrected claim control number stored.
46. Duplicate payments avoided after rerun.
47. Null paid amount on denied lines.
48. Allowed amount never exceeds billed amount.
49. Member responsibility equals deductible plus copay plus coinsurance.
50. Payment ledger mapping stored correctly.

### 50 UI Scenarios

1. Member eligibility card shows active coverage.
2. Member eligibility card shows inactive coverage.
3. Claim search returns expected claim.
4. Claim details page shows header status correctly.
5. Claim details page shows line statuses correctly.
6. Denial reason text visible to user.
7. EOB view shows member responsibility breakdown.
8. Provider directory shows in-network provider.
9. Provider directory hides terminated provider.
10. Provider detail page shows specialty and location.
11. Claim timeline shows reprocessing event.
12. Claim timeline shows void event.
13. Claim adjustment view links to original claim.
14. Appeal page shows correct claim context.
15. HMO member UI shows PCP.
16. Referral number displayed for specialist visit.
17. PPO out-of-network benefit tier displayed.
18. Payment detail screen matches remittance summary.
19. Claim status filter works for denied claims.
20. Claim status filter works for pending claims.
21. Date filters honor service date boundaries.
22. Sorting by latest update works.
23. Search by claim number works.
24. Search by member ID works.
25. Search by provider NPI works.
26. Pagination preserves filters.
27. Error banner shown for failed status retrieval.
28. No PHI leaked in audit logs UI.
29. Correct contract status shown to operations user.
30. Contract effective date displayed correctly.
31. Contract termination warning shown.
32. Fee schedule view reflects latest amendment.
33. Authorization lookup screen shows status correctly.
34. Accumulator screen shows YTD values correctly.
35. Deductible progress bar matches backend values.
36. Out-of-pocket progress matches backend values.
37. Claim notes show manual override reason.
38. Provider credentialing alert displayed.
39. Facility and professional claims distinguished.
40. Dental or vision carve-out messaging shown correctly.
41. Accessibility labels present on search filters.
42. Copy claim ID action works.
43. Download EOB action works.
44. Download remittance action works.
45. Retry claim fetch action works.
46. Stale cached status not shown after refresh.
47. Multi-line claims collapse/expand correctly.
48. Correct currency formatting used.
49. Time zone handling consistent for timestamps.
50. Role-based UI hides unauthorized fields.

### 50 Regression Scenarios

1. Clean professional claim payment.
2. Clean institutional claim payment.
3. Denial for inactive member.
4. Denial for non-covered service.
5. Denial for missing authorization.
6. Denial for timely filing.
7. HMO out-of-network denial.
8. PPO out-of-network reduced payment.
9. Fee schedule update applied on effective date.
10. Historical fee schedule still used before effective date.
11. Contract termination blocks future claims.
12. Continuity-of-care override after termination.
13. Deductible calculation before threshold met.
14. Deductible calculation after threshold met.
15. OOPM reached scenario.
16. Duplicate claim denial.
17. Corrected claim allowed.
18. Voided claim reversal.
19. Adjusted claim replacement.
20. Reprocessed denied claim becomes paid.
21. COB primary/secondary scenario.
22. MSP working-aged scenario.
23. Provider credentialing denial.
24. OIG exclusion denial.
25. Modifier 25 pricing difference.
26. Modifier 59 edit behavior.
27. Technical component pricing.
28. Professional component pricing.
29. DRG reassignment with diagnosis change.
30. APC pricing for outpatient claim.
31. Referral required scenario.
32. Referral not required PPO scenario.
33. Pharmacy carve-out bypasses medical pricing.
34. Vision carve-out routing.
35. Dental carve-out routing.
36. Authorization exists but wrong dates.
37. Member dependency relationship scenario.
38. Subscriber change scenario.
39. PCP reassignment scenario.
40. Retro enrollment correction.
41. Retro contract amendment.
42. Status API after reprocessing.
43. Payment API after void.
44. 835 generation after paid claim.
45. EOB generation after adjudication.
46. Accumulator reset at new year.
47. Timely filing boundary day.
48. Place of service pricing difference.
49. Location-specific rate difference.
50. Multi-line claim mixed pay and deny.

### 50 Smoke Scenarios

1. User can open provider search.
2. User can open member search.
3. Eligibility API responds.
4. Claim API responds.
5. Authorization API responds.
6. Provider API responds.
7. Payment API responds.
8. Core login works.
9. Clean claim accepted.
10. Claim status visible.
11. Payment batch job starts.
12. Payment batch job completes.
13. EOB generation service up.
14. Remittance generation service up.
15. Contract lookup works.
16. Fee schedule lookup works.
17. Provider directory search works.
18. Member benefits lookup works.
19. Accumulator service responds.
20. Status history visible.
21. Appeal intake screen opens.
22. Corrected claim flow accessible.
23. Void flow accessible.
24. Reprocess action accessible.
25. Audit trail visible.
26. Date filters functional.
27. Search by claim ID functional.
28. Search by member ID functional.
29. Search by provider NPI functional.
30. Line details expand.
31. Contract details display.
32. Authorization details display.
33. Deductible values display.
34. OOPM values display.
35. HMO referral data displays.
36. PPO tier data displays.
37. Error handling page displays gracefully.
38. Role permissions applied.
39. Export EOB works.
40. Export payment detail works.
41. Clearinghouse file ingestion monitor visible.
42. Claim counts dashboard loads.
43. Payment counts dashboard loads.
44. Batch job status dashboard loads.
45. Environment reference data loaded.
46. Provider contract cache warm.
47. Eligibility cache warm.
48. Alerting integration active.
49. Logs available for tracing.
50. No critical services down.

### 50 Edge Cases

1. DOS on leap day.
2. DOS on contract start date.
3. DOS one day before contract start.
4. DOS on contract end date.
5. DOS one day after contract end.
6. DOS on member effective date.
7. DOS one day before member effective date.
8. DOS on member termination date.
9. DOS one day after member termination.
10. Filing on exact limit day.
11. Filing one day after limit.
12. Deductible remaining 0.01.
13. Deductible remaining exactly 0.
14. OOPM remaining 0.01.
15. OOPM already met.
16. Same CPT repeated same day legitimately.
17. Same CPT repeated same day as true duplicate.
18. Zero-dollar claim line.
19. Negative adjustment line.
20. Modifier combination order variation.
21. Missing rendering NPI with valid billing NPI.
22. Valid rendering NPI with invalid billing NPI.
23. Provider changes location mid-contract.
24. Provider specialty changes mid-year.
25. Member changes PCP mid-month.
26. Member switches plans retroactively.
27. Authorization spans midnight boundaries.
28. Hospital stay crosses contract year boundary.
29. DRG outlier threshold barely met.
30. Claim with all lines denied.
31. Claim with mixed payable and denied lines.
32. Claim with no member responsibility.
33. Claim with plan pays zero but not denied.
34. Overlapping contract versions.
35. Multiple dependents same subscriber.
36. Subscriber terminated, dependent active via separate plan.
37. COB with Medicare primary.
38. COB with Medicare secondary.
39. MSP working-aged employer case.
40. Capitation partial month enrollment.
41. Capitation partial month disenrollment.
42. Pharmacy refill too soon.
43. Vision benefit annual maximum reached.
44. Dental waiting period boundary.
45. Referral present but expired.
46. Auth approved but units exceeded.
47. Multi-day institutional claim spanning month close.
48. Time zone differences in status timestamps.
49. Provider recredentialing lapsed overnight.
50. Reprocessing after retro rate load.

### 50 Provider Contract Bugs

1. Wrong specialty mapped to contract.
2. Wrong TIN attached to provider group.
3. Wrong billing NPI on contract header.
4. Wrong rendering provider mapping for group.
5. Incorrect effective date.
6. Incorrect termination date.
7. Open-ended contract unintentionally terminated.
8. Terminated contract still selectable.
9. Renewal contract not selectable.
10. Overlap resolution chooses wrong version.
11. Carve-out missing for oncology.
12. Carve-out routes all claims accidentally.
13. Modifier 26 not configured.
14. Modifier TC double pays.
15. Geographic adjustment wrong zip mapping.
16. Site-of-service differential not applied.
17. Fee schedule row missing high-volume CPT.
18. Fee schedule row duplicated.
19. Contract uses wrong payment methodology.
20. Percent-of-charge factor stored incorrectly.
21. Capitation roster linked to wrong PCP.
22. Timely filing days wrong.
23. Clean claim TAT wrong.
24. Auth requirement missing from contract.
25. Auth requirement applied to all specialties incorrectly.
26. Hospital contract applied to physician claims.
27. Physician contract applied to facility claims.
28. Group contract not cascading to new physician.
29. New location missing from contract scope.
30. Closed location still active.
31. Specialty exception ignored.
32. Individual override rate ignored.
33. Contract load skipped one fee schedule tab.
34. Contract cache not refreshed after load.
35. Provider shown in network but priced OON.
36. Provider shown OON but priced INN.
37. Credentialing status not synced to contract behavior.
38. OIG exclusion not enforced despite contract.
39. Retro amendment not applied to historical claims.
40. Retro amendment applied to future claims only.
41. Fee schedule rounding wrong.
42. Allowed amount exceeds contract maximum.
43. Wrong taxonomy triggers wrong contract path.
44. Wrong place of service contract branch.
45. Wrong specialty-specific referral rule.
46. Renewal copied old rates accidentally.
47. Termination caused continuity-of-care claims to deny.
48. Contract hierarchy prefers parent over carve-out incorrectly.
49. Provider directory publication lag after contract change.
50. Audit trail missing for manual contract override.

### 50 Medicare Claim Bugs

1. Member not eligible on DOS but claim paid.
2. Member eligible on DOS but claim denied.
3. Part B service routed to Part A logic.
4. Medicare Advantage claim routed to Original Medicare path.
5. HMO specialist claim paid without referral.
6. PPO OON cost share not applied.
7. Auth-required imaging paid without auth.
8. Auth-approved service denied as no auth.
9. Incorrect CO-15 assignment.
10. Incorrect CO-22 assignment.
11. Incorrect CO-29 assignment.
12. Incorrect PR-1 member deductible assignment.
13. Incorrect PR-2 coinsurance assignment.
14. Incorrect PR-3 copay assignment.
15. OA-23 not applied for COB case.
16. Diagnosis/procedure mismatch not caught.
17. Valid diagnosis/procedure combo denied incorrectly.
18. Duplicate claim not denied.
19. Corrected claim denied as duplicate.
20. Clean claim rejected for invalid parser rule.
21. Allowed amount exceeded billed amount.
22. Member OOPM not honored.
23. Deductible not applied when it should be.
24. Deductible applied when already met.
25. Coinsurance calculated on billed amount.
26. Copay ignored for specialist visit.
27. Claim line unit count defaulted to one.
28. Place of service changed payment unexpectedly.
29. Billing and rendering NPIs swapped.
30. Provider contract not found due to location mismatch.
31. Provider credentialing lapse not enforced.
32. Excluded provider paid.
33. Timely filing not enforced.
34. Filing limit wrong by product.
35. Appeal overturn not reflected in claim.
36. Reprocessed claim leaves old denial visible.
37. Voided claim still counts toward accumulator.
38. Adjusted claim fails to replace original payment.
39. 835 omits denied line reason.
40. EOB shows wrong member responsibility.
41. Claim status API stale after payment.
42. 277 response uses wrong business status.
43. Medicare crossover not generated.
44. MSP rule not applied.
45. NCCI edit version outdated.
46. LCD or NCD rule outdated.
47. Multi-line claim header status wrong.
48. Clean claim pended due to stale auth cache.
49. Historical claim repriced with future rate.
50. Claim image linked to wrong resubmission version.

## Module 11 - Glossary

| Acronym | Meaning |
|---|---|
| ACA | Affordable Care Act |
| APC | Ambulatory Payment Classification |
| BA | Business Analyst |
| CC | Complication or Comorbidity |
| CCI or NCCI | National Correct Coding Initiative |
| CF | Conversion Factor |
| CMS | Centers for Medicare & Medicaid Services |
| COB | Coordination of Benefits |
| CPT | Current Procedural Terminology |
| DEA | Drug Enforcement Administration registration |
| DOS | Date of Service |
| DRG | Diagnosis Related Group |
| EFT | Electronic Funds Transfer |
| EOB | Explanation of Benefits |
| EPO | Exclusive Provider Organization |
| ERA | Electronic Remittance Advice |
| ESRD | End Stage Renal Disease |
| FFS | Fee For Service |
| GPCI | Geographic Practice Cost Index |
| HCPCS | Healthcare Common Procedure Coding System |
| HIPAA | Health Insurance Portability and Accountability Act |
| HMO | Health Maintenance Organization |
| ICD | International Classification of Diseases |
| IME | Indirect Medical Education adjustment |
| LCD | Local Coverage Determination |
| LOB | Line of Business |
| MAC | Medicare Administrative Contractor or Maximum Allowable Cost depending on context |
| MA | Medicare Advantage |
| MCC | Major Complication or Comorbidity |
| MCG | Milliman Care Guidelines in some organizations |
| Medicaid | Public health coverage program for low-income populations |
| Medicare | Federal health insurance program |
| MSP | Medicare Secondary Payer |
| NCD | National Coverage Determination |
| NCPDP | National Council for Prescription Drug Programs |
| NDC | National Drug Code |
| NPI | National Provider Identifier |
| OIG | Office of Inspector General |
| OON | Out of Network |
| OOPM | Out of Pocket Maximum |
| PA | Prior Authorization |
| PBM | Pharmacy Benefit Manager |
| PCP | Primary Care Physician |
| PDGM | Patient Driven Groupings Model |
| PMPM | Per Member Per Month |
| POS | Place of Service or Point of Service depending on context |
| PPO | Preferred Provider Organization |
| PR | Patient Responsibility code family |
| QE | Quality Engineer |
| RVU | Relative Value Unit |
| SQL | Structured Query Language |
| TAT | Turnaround Time |
| TIN | Tax Identification Number |
| UB-04 | Institutional paper claim form |
| UHC | UnitedHealthcare |
| UI | User Interface |
| YTD | Year to Date |

## Module 12 - Medicare 101 and 201 Foundations

### Medicare 101 - Beginner Foundation

#### What Medicare is

Medicare is US federal health insurance primarily for people age 65+, certain disabled individuals, and people with ESRD or ALS. Think of it as a government-backed insurance framework with strict rules for coverage, coding, and reimbursement.

#### Why it exists

It exists to give eligible populations predictable access to healthcare coverage and to standardize payment rules at national scale.

#### Who uses it

- Members use it to access care.
- Providers use it to deliver care and submit claims.
- Payers and contractors use it to adjudicate and pay claims.
- QEs use it as a rulebook context for testing outcomes.

#### Medicare parts in simple language

| Part | Covers | Common QE impact |
|---|---|---|
| Part A | Inpatient, SNF, hospice, some home health | Facility claim and payment model differences |
| Part B | Physician/outpatient services, labs, DME | Professional claims and fee schedule logic |
| Part C (MA) | Medicare via private payer plans | Network, auth, benefit, and claims-system complexity |
| Part D | Prescription drugs | Pharmacy transaction and formulary logic |

#### Key terms every beginner should know

- **CMS**: Federal authority setting Medicare rules.
- **MAC**: Contractor processing Original Medicare claims in many flows.
- **DOS**: Date of service. Drives eligibility and pricing.
- **NPI**: Provider ID used in routing and adjudication.
- **EOB**: Member-facing claim outcome communication.
- **ERA/835**: Provider-facing payment/remittance communication.

#### Simple real-world example

A Medicare Advantage member has a cardiology office visit. Provider sends a professional claim. Payer checks eligibility, benefits, provider network, and contract rates, then calculates allowed amount and member share.

#### 101 beginner checklist

1. Identify member plan type (Original Medicare vs MA).
2. Confirm DOS eligibility.
3. Confirm claim type (professional vs institutional).
4. Confirm provider identity and network status.
5. Validate paid/denied result and reason.

### Medicare 201 - Intermediate QE Foundation

#### What changes at 201 level

At 201, you move from definitions to decision logic and failure analysis. You should trace claim outcomes across enrollment, benefits, authorization, coding, pricing, and accumulators.

#### Core adjudication gates you should understand

1. Intake/format validation.
2. Duplicate detection.
3. Eligibility check.
4. Benefit and COB check.
5. Prior authorization and medical necessity.
6. Provider validation (credentialing/contract/network).
7. Pricing and member cost share.
8. Payment plus EOB/ERA generation.

#### Common 201 defects in Medicare projects

- Eligibility span is correct in one system but stale in adjudication cache.
- MA claim processed with wrong product-line logic.
- Prior auth exists but mismatched service/date causes denial.
- Contract rate selected from wrong effective-date version.
- Deductible and coinsurance applied in wrong order.
- Header status and line statuses become inconsistent.

#### 201 validation SQL pattern

```sql
select ch.claim_id,
       ch.claim_status,
       cl.line_number,
       cl.line_status,
       cl.allowed_amount,
       cl.paid_amount,
       cl.denial_code
from claim_header ch
join claim_line cl on cl.claim_id = ch.claim_id
where ch.claim_id = 'CLM-EXAMPLE-201';
```

#### 201 API check pattern

```json
{
  "claimId": "CLM-EXAMPLE-201",
  "expectedStatus": "Denied",
  "expectedReasonCode": "CO-22",
  "validationFocus": "Eligibility on DOS"
}
```

#### Things senior QEs know (Medicare)

- Wrong payment is often caused by upstream configuration, not the claim payload itself.
- Effective dates are usually the first place to investigate mysterious outcomes.
- Denial reason correctness matters as much as denial itself.

#### Common mistakes at this level

- Testing only happy-path claims.
- Ignoring line-level outcomes.
- Skipping accumulators while validating payment.

#### Practice questions

1. What is the first dataset you inspect when a Medicare claim denies with CO-22?
2. How do you prove a wrong payment is a contract defect versus a benefit defect?
3. Why can two lines on the same claim end in different statuses?

## Module 13 - Provider Contracts 101 and 201 Foundations

### Provider Contracts 101 - Beginner Foundation

#### What a provider contract is

A provider contract is the legal and operational agreement that defines network participation, reimbursement terms, filing limits, and related rules between payer and provider.

#### Why it exists

Without contracts, payers have no governed basis for allowed amounts, network tier logic, and payment methods.

#### Who uses it

- Network and contracting teams negotiate it.
- Operations and config teams load it into systems.
- Claims and pricing engines consume it during adjudication.
- QEs validate that claim outcomes match contract terms.

#### 101 concepts you should know first

| Concept | Plain meaning | QE impact |
|---|---|---|
| Fee schedule | Rate table by service code | Drives allowed amount selection |
| Allowed amount | Contract-recognized payable basis | Basis for member and plan split |
| Effective/termination dates | Contract validity window | DOS-based rule selection |
| Network status | In-network or out-of-network participation | Affects benefit tier and member liability |
| TIN/NPI | Provider entity and identifier controls | Affects provider matching and contract selection |

#### Simple beginner example

Contract says CPT 99214 pays 145.00 from Jan 1 to Dec 31 for an in-network cardiology group. Claim with DOS in June should pick that rate. Claim with DOS before Jan 1 should not.

#### 101 beginner checklist

1. Confirm provider identity fields (NPI, TIN, location, specialty).
2. Confirm contract date validity for DOS.
3. Confirm network tier.
4. Confirm payment methodology.
5. Confirm fee schedule row chosen.

### Provider Contracts 201 - Intermediate QE Foundation

#### What changes at 201 level

At 201, you validate hierarchy, overlaps, amendments, retroactive changes, carve-outs, and methodology-specific behavior across claim scenarios.

#### 201 topics you should be able to test

- Contract hierarchy (group vs individual vs carve-out precedence).
- Overlapping effective dates and version selection.
- Retroactive amendments and reprocessing impact.
- Modifier-specific pricing rules.
- Geographic and location-specific rate variation.
- Credentialing/enrollment status interaction with contract logic.

#### Common 201 provider contract defects

- Wrong contract version selected for DOS.
- Group contract incorrectly overrides carve-out.
- Retro amendment applied only to future claims.
- Modifier logic not applied to technical/professional split.
- Provider appears in-network in UI but prices as out-of-network.
- Terminated contract still selected by pricing engine cache.

#### 201 SQL validation pattern

```sql
select cl.claim_id,
       cl.line_number,
       cl.date_of_service,
       cl.procedure_code,
       pc.contract_id,
       pc.effective_date,
       pc.termination_date,
       fs.allowed_amount as expected_allowed,
       cl.allowed_amount as actual_allowed
from claim_line cl
join provider_contract pc
  on pc.provider_id = cl.rendering_provider_id
 and cl.date_of_service between pc.effective_date and pc.termination_date
join fee_schedule fs
  on fs.contract_id = pc.contract_id
 and fs.procedure_code = cl.procedure_code
where cl.claim_id = 'CLM-CONTRACT-201';
```

#### 201 API validation pattern

```json
{
  "providerNpi": "1234567890",
  "dos": "2026-06-14",
  "procedureCode": "99214",
  "expectedContractId": "PC-2026-0019",
  "expectedAllowedAmount": 145.00
}
```

#### Things senior QEs know (Provider Contracts)

- Contract bugs can silently impact thousands of claims, so small setup errors have high blast radius.
- Date logic and hierarchy logic are usually the first suspects.
- A directory display issue and a pricing issue can share root cause but show different symptoms.

#### Common mistakes at this level

- Validating rate only, not contract selection path.
- Ignoring rendering vs billing provider effects.
- Missing historical claim checks after amendments.

#### Practice questions

1. How do you prove a claim used the wrong contract version?
2. What test design catches overlap and hierarchy issues early?
3. Why does retro contract loading require reprocessing validation?

## Module 14 - Healthcare Acronyms Cheat Sheet for New QEs

Since you are entering healthcare from another insurance domain, this module is designed as a fast lookup page for meetings, documents, EDI files, APIs, and defect triage.

### 1. Organizations

| Acronym | Full Form | Meaning |
|---|---|---|
| CMS | Centers for Medicare & Medicaid Services | US government agency that manages Medicare, Medicaid, and major healthcare regulations. |
| HIPAA | Health Insurance Portability and Accountability Act | US law that protects health information and standardizes certain healthcare transactions and privacy/security controls. |
| OIG | Office of Inspector General | Federal oversight body involved in fraud, abuse, and provider exclusion controls. |
| MAC | Medicare Administrative Contractor | Contractor that processes many Original Medicare claims and operations on behalf of CMS. |

### 2. Claims and EDI Transactions

| Acronym | Full Form | Meaning |
|---|---|---|
| EDI | Electronic Data Interchange | Standard electronic data exchange format used between healthcare systems. |
| 837P | Professional Claim Transaction | Electronic format for physician/professional service claims. |
| 837I | Institutional Claim Transaction | Electronic format for hospital/facility claims. |
| 837D | Dental Claim Transaction | Electronic format for dental claims. |
| 835 | Electronic Remittance Advice Transaction | Payment and adjustment details sent to providers after adjudication. |
| 270 | Eligibility Inquiry | Transaction used to ask if a member is covered. |
| 271 | Eligibility Response | Transaction returning coverage and benefit details. |
| 276 | Claim Status Inquiry | Transaction asking for claim status. |
| 277 | Claim Status Response | Transaction returning claim status. |
| 278 | Authorization Transaction | Transaction for prior authorization requests and responses. |

### 3. Provider and Contract Identity

| Acronym | Full Form | Meaning |
|---|---|---|
| NPI | National Provider Identifier | 10-digit provider identifier used in claims, routing, and payment processing. |
| TIN | Tax Identification Number | Tax entity identifier for provider groups and billing organizations. |
| TAXONOMY | Provider Taxonomy Code | Code that classifies provider type/specialty. |
| PCP | Primary Care Physician | Primary provider often used in HMO referral workflows. |

### 4. Payment and Member Responsibility

| Acronym | Full Form | Meaning |
|---|---|---|
| EOB | Explanation of Benefits | Member-facing explanation of how a claim was processed. |
| ERA | Electronic Remittance Advice | Provider-facing payment explanation, commonly delivered via 835 content. |
| EFT | Electronic Funds Transfer | Electronic payment movement to provider accounts. |
| COB | Coordination of Benefits | Rule for determining primary vs secondary payer when multiple coverages exist. |
| MSP | Medicare Secondary Payer | Medicare rule set when another payer should pay first. |
| OOPM | Out of Pocket Maximum | Annual cap on member responsibility for covered services. |

### 5. Coding and Clinical Rules

| Acronym | Full Form | Meaning |
|---|---|---|
| ICD-10 | International Classification of Diseases, Tenth Revision | Diagnosis coding system used for clinical justification and edits. |
| CPT | Current Procedural Terminology | Procedure coding system commonly used for professional services. |
| HCPCS | Healthcare Common Procedure Coding System | Broader procedure/supply coding system including CPT and Level II codes. |
| NCCI | National Correct Coding Initiative | Coding-edit framework preventing invalid code combinations and unbundling. |
| LCD | Local Coverage Determination | Local contractor-level coverage guidance for certain services. |
| NCD | National Coverage Determination | National CMS coverage guidance for certain services. |

### 6. Common Date and Location Acronyms

| Acronym | Full Form | Meaning |
|---|---|---|
| DOS | Date of Service | The date healthcare service was delivered; critical for eligibility and rate selection. |
| POS | Place of Service | Code indicating where the service occurred, often affecting pricing and coverage rules. |
| YTD | Year To Date | Running annual totals used in accumulators like deductible and OOPM. |

### Things senior QEs know

- If you only memorize acronym names, you still miss defects. Learn which acronyms represent decision points in adjudication.
- The highest-value acronyms to master first are DOS, NPI, CPT/HCPCS, ICD-10, COB, and contract effective dates.

### Common mistakes new QEs make

- Mixing up EOB (member communication) and ERA/835 (provider remittance communication).
- Treating NPI and TIN as interchangeable identifiers.
- Ignoring COB and MSP, then misreading valid payment adjustments as bugs.

### Final Summary

If you want to become productive quickly on a healthcare QE project, master these in order:
- Ecosystem and line of business
- Claim lifecycle and statuses
- Eligibility, benefits, authorization, and provider contracts
- Pricing and payment math
- Database tracing and API validation
- Production issue investigation discipline

### Final Practice Questions

1. Walk through a clean Medicare Advantage professional claim from provider visit to payment.
2. Explain how a provider contract affects allowed amount.
3. Explain how you would investigate a claim that should have paid but denied.
4. Explain how you would investigate a claim that paid the wrong amount.
5. Explain how you would design smoke, regression, API, UI, and DB coverage for a healthcare claims release.
