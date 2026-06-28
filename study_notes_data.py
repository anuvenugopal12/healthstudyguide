"""Sample study notes data for the Streamlit app.

Keeping data in a separate file makes it easier to edit notes
without changing UI code.
"""

# Each key is a tab title, and each value is a list of table rows.
NOTES_DATA = {
    "Playwright Basics with Node.js": [
        {
            "Topic": "What is Playwright?",
            "Key Details": "Playwright is an end-to-end test automation framework for modern web apps. It supports Chromium, Firefox, and WebKit.",
            "QA Tip": "Use Playwright for cross-browser testing in CI to catch browser-specific issues early."
        },
        {
            "Topic": "Core Concepts",
            "Key Details": "Browser, context, and page are core objects. Context gives isolated sessions, useful for parallel tests.",
            "QA Tip": "Create a fresh browser context per test to avoid data leakage between tests."
        },
        {
            "Topic": "Selectors",
            "Key Details": "Prefer role-based and text-based locators such as getByRole and getByText for stable and readable tests.",
            "QA Tip": "Avoid brittle CSS selectors tied to styling; favor user-facing attributes and semantics."
        },
        {
            "Topic": "Auto-waiting",
            "Key Details": "Playwright automatically waits for elements to be actionable, reducing flaky timing issues.",
            "QA Tip": "Use built-in waits and assertions before adding explicit timeouts."
        },
        {
            "Topic": "Node.js Setup",
            "Key Details": "Typical setup: npm init playwright@latest, choose TypeScript or JavaScript, and run tests with npx playwright test.",
            "QA Tip": "Keep tests in small, independent files and use test.describe blocks for organization."
        }
    ],
    "Medicare Claims": [
        {
            "Topic": "Healthcare Ecosystem and Medicare Basics",
            "Key Details": "Every Medicare claim sits inside a three-party healthcare model: the beneficiary or member receives care, the provider delivers the care, and the payer adjudicates and pays the claim. CMS is the federal authority that sets Medicare rules for coverage, coding, payment, and transaction standards, so Medicare claims systems must align with CMS guidance.",
            "QA Tip": "When learning any claims flow, first identify the member, provider, payer, and CMS rule that drives the behavior you are testing."
        },
        {
            "Topic": "Medicare Parts A, B, C, and D",
            "Key Details": "Part A covers inpatient hospital, skilled nursing facility, hospice, and some home health services. Part B covers physician visits, outpatient care, labs, preventive services, and durable medical equipment. Part C is Medicare Advantage, where private insurers administer benefits under CMS contract. Part D covers prescription drugs and uses drug-based coding and formulary rules instead of physician-service pricing logic.",
            "QA Tip": "Separate test scenarios by Medicare part because claim form, pricing model, authorization rules, and even code systems can differ by the benefit."
        },
        {
            "Topic": "Who Qualifies and When Coverage Starts",
            "Key Details": "Medicare mainly covers people age 65 and older, certain disabled members after Social Security disability waiting rules, and people with ESRD or ALS. Enrollment timing matters because claim eligibility is always evaluated against the member's active plan on the exact date of service.",
            "QA Tip": "Boundary-date testing is essential: a claim one day before the effective date should behave differently from the same claim on or after the effective date."
        },
        {
            "Topic": "Enrollment Periods and Plan Changes",
            "Key Details": "The study guide highlights Initial Enrollment Period, Annual Enrollment Period, Special Enrollment Period, and Open Enrollment Period. These windows matter because members can join or switch plans only in valid periods unless a qualifying event exists, and those changes directly affect claim routing, plan benefits, and denial outcomes.",
            "QA Tip": "Validate that plan changes are allowed only in the right enrollment window and that claims before the new effective date still follow the prior plan."
        },
        {
            "Topic": "Original Medicare vs Medicare Advantage",
            "Key Details": "Original Medicare is administered by the federal government and processed through Medicare Administrative Contractors. Medicare Advantage is run by private insurers that manage claims, networks, utilization controls, and member services under CMS rules. Medicare Advantage is usually more system-heavy because the insurer owns more of the operational logic.",
            "QA Tip": "Keep separate mental models for Original Medicare and Medicare Advantage because network restrictions, prior authorization rules, and cost-sharing logic differ."
        },
        {
            "Topic": "HMO and PPO Impact on Medicare Advantage Claims",
            "Key Details": "Many Medicare Advantage plans are HMO or PPO products. HMO plans usually require a PCP, referrals for specialists, and in-network care except emergencies. PPO plans allow broader access but often use different member cost sharing for in-network versus out-of-network providers.",
            "QA Tip": "For HMO testing, focus on referral and network denials. For PPO testing, focus on correct tiered pricing and member responsibility."
        },
        {
            "Topic": "Claim Types and Standard Forms",
            "Key Details": "Professional claims are generally submitted on CMS-1500 or electronically as 837P. Institutional claims use UB-04 or 837I. Pharmacy claims under Part D follow different pharmacy claim standards and pricing methods. A single patient encounter can generate multiple claims, such as a hospital facility claim and a physician professional claim.",
            "QA Tip": "Do not assume one visit means one claim. Test facility and professional billing separately when both are expected."
        },
        {
            "Topic": "Core Coding Systems Used on Claims",
            "Key Details": "Diagnosis codes use ICD-10. Professional and outpatient procedure billing typically uses CPT or HCPCS. Revenue codes appear on facility claims, and National Drug Codes are used in pharmacy contexts. These codes influence medical necessity, coverage, pricing, and routing.",
            "QA Tip": "Always test valid, invalid, and mismatched coding combinations because many denials start with diagnosis and procedure inconsistency."
        },
        {
            "Topic": "Key Claim Fields You Must Understand",
            "Key Details": "The most important fields in the study guide are member ID, date of service, provider NPI, diagnosis code, procedure code, modifiers, place of service, units, billed amount, rendering provider, and billing provider. These are not just informational fields; they drive eligibility, duplicate detection, network validation, pricing, and payment decisions.",
            "QA Tip": "If a claim pays incorrectly, inspect the controlling fields before anything else. Small field differences often explain large payment differences."
        },
        {
            "Topic": "Claims Intake and Validation",
            "Key Details": "Adjudication starts only after a claim passes intake. At intake, the system checks whether required fields are present, formats are valid, and codes are acceptable. If a claim fails here, it is rejected rather than adjudicated, which is different from a denial after business-rule processing.",
            "QA Tip": "Learn the difference between rejected and denied claims because they represent different failure stages and different member or provider messaging."
        },
        {
            "Topic": "Duplicate Claim Detection",
            "Key Details": "A duplicate check looks for the same or nearly the same claim based on combinations such as member, date of service, provider, and procedure. Systems must distinguish true duplicates from corrected claims, voids, and legitimate repeated services.",
            "QA Tip": "Test exact duplicates, corrected claims, void-and-replace flows, and same-day repeat services to make sure duplicate logic is not overly aggressive."
        },
        {
            "Topic": "Eligibility, Benefits, and Coordination of Benefits",
            "Key Details": "After intake, claims usually pass through eligibility verification, benefit checks, and COB processing. The system must confirm the member was enrolled on the date of service, determine whether the service is covered under the member's benefit package, and decide whether another payer is primary or secondary.",
            "QA Tip": "COB scenarios are high risk because the claim can look valid but still pay incorrectly if payer order is wrong."
        },
        {
            "Topic": "Prior Authorization and Medical Necessity",
            "Key Details": "Some services require prior authorization, and many are also subject to medical necessity rules. Authorization checks confirm that approval existed and matches the member, provider, service, and dates. Medical necessity checks evaluate whether the billed diagnosis supports the requested service under payer or clinical criteria.",
            "QA Tip": "Test both missing-auth and mismatched-auth cases, and also test when authorization exists but diagnosis support is still insufficient."
        },
        {
            "Topic": "Provider Validation and Network Checks",
            "Key Details": "The system must validate that the provider is enrolled, credentialed, licensed, and correctly contracted. Network status can change benefit levels or deny a claim entirely depending on plan design. Rendering and billing providers may be different and both can matter to payment.",
            "QA Tip": "Check rendering-provider and billing-provider combinations carefully, especially for group practices and facility-based care."
        },
        {
            "Topic": "Pricing and Fee Schedule Lookup",
            "Key Details": "Once a claim passes the earlier gates, the payer determines the allowed amount using the applicable contract terms, fee schedule, modifiers, geographic adjustments, and carve-out rules. This allowed amount becomes the basis for payment and member liability calculations.",
            "QA Tip": "If pricing is wrong, trace the exact fee schedule, date-of-service version, modifier rule, and provider contract that the engine selected."
        },
        {
            "Topic": "Member Cost Sharing and Accumulators",
            "Key Details": "After pricing, the system applies deductible, copay, and coinsurance rules. It also updates accumulators such as deductible met-to-date, out-of-pocket maximum, and service-specific utilization limits. These accumulators are year-to-date controls, so accuracy across claims matters as much as accuracy on a single claim.",
            "QA Tip": "Many payment defects are accumulator defects in disguise. Verify current claim math and also the new accumulator balance after adjudication."
        },
        {
            "Topic": "Claim Statuses You Should Know",
            "Key Details": "Common claim statuses include clean, suspended, approved or paid, denied, rejected, voided, adjusted, and pended. Each status reflects a specific business meaning. For example, rejected means the claim failed format or intake checks, while denied means it went through adjudication but failed a business rule.",
            "QA Tip": "Make sure the status, reason code, and downstream communication all match the real processing stage."
        },
        {
            "Topic": "Common Denial and Adjustment Codes",
            "Key Details": "The study guide calls out denial and adjustment examples such as CO-4 for service not covered, CO-11 for diagnosis inconsistent with procedure, CO-15 for prior authorization not obtained, CO-22 for no eligibility on date of service, CO-29 for timely filing exceeded, CO-45 for charge exceeds fee schedule, CO-97 for bundled services, CO-B7 for provider not certified, PR-1 for deductible, PR-2 for coinsurance, PR-3 for copay, and OA-23 for coordination of benefits adjustments.",
            "QA Tip": "A claim is not correctly processed just because it denied. The denial code and member/provider explanation must also be correct."
        },
        {
            "Topic": "Financial Amounts on a Claim",
            "Key Details": "You should understand the difference between charged amount, allowed amount, paid amount, and contractual adjustment. The provider may bill any amount, but the payer uses the contract or fee schedule to determine the allowed amount. Paid amount is generally the allowed amount minus member responsibility.",
            "QA Tip": "When validating payment, start with the allowed amount, not the billed amount. That is the pivot point for almost every calculation."
        },
        {
            "Topic": "Deductible, Copay, Coinsurance, and OOPM",
            "Key Details": "Deductible is what the member pays first before cost sharing begins. Copay is a fixed dollar amount, coinsurance is a percentage of the allowed amount, and the out-of-pocket maximum caps covered member responsibility for the year. These rules can vary by plan and service type.",
            "QA Tip": "Know which amounts count toward deductible and out-of-pocket maximum, because plans often exclude some categories from one or both accumulators."
        },
        {
            "Topic": "Manual Payment Walkthrough",
            "Key Details": "The PDF's example starts with an $800 billed amount and a $300 allowed amount. If the member still owes $100 deductible, that amount comes off first, leaving $200. Then 20% coinsurance on the remainder is $40, making the member responsibility $140 and the plan payment $160. This step order matters.",
            "QA Tip": "Practice manual payment math until you can explain it without looking at the screen. It is one of the fastest ways to spot claims defects."
        },
        {
            "Topic": "Related EDI Transactions",
            "Key Details": "Claims are commonly submitted as 837 transactions, while providers receive payment details through 835 remittance files. In surrounding healthcare workflows, teams also encounter eligibility transactions, claim-status inquiry flows, and authorization-related transactions. Understanding the file lifecycle helps you trace errors across systems, not just inside the adjudication engine.",
            "QA Tip": "When debugging production issues, identify whether the defect started in the incoming claim file, the adjudication engine, or the outgoing remittance."
        },
        {
            "Topic": "High-Value QE Test Scenarios for Claims",
            "Key Details": "The study guide repeatedly emphasizes eligibility edge cases, duplicate claim handling, prior authorization matching, medical-necessity edits, cost-sharing calculations, accumulators, timely filing, diagnosis-to-procedure consistency, provider credentialing, and COB logic. These are the areas where claim systems most often fail in meaningful ways.",
            "QA Tip": "If you need a practical study order, learn the adjudication gates first, then denial reasons, then payment math, then plan and provider edge cases."
        }
    ],
    "Provider Contracts": [
        {
            "Topic": "Provider Contract Purpose",
            "Key Details": "The PDF defines a provider contract as the legal agreement between a payer and provider that determines network participation, payment rates, reimbursement rules, and operational terms. It is the source of truth for claim payment, so a bad contract load can cause every related claim to pay incorrectly.",
            "QA Tip": "Treat contract configuration as a high-risk test area because one bad setup can create broad payment defects across many claims."
        },
        {
            "Topic": "Why Provider Contracts Matter in QE",
            "Key Details": "When a payer loads or changes a contract, QE must confirm that the right rates apply to the right procedure codes, the provider appears correctly as in-network or out-of-network, effective and termination dates are enforced, authorization rules are honored, and contract changes do not silently break existing claims behavior.",
            "QA Tip": "Think of contract testing as system-wide pricing and eligibility protection, not just a narrow configuration check."
        },
        {
            "Topic": "Provider Contract Lifecycle",
            "Key Details": "The PDF outlines the lifecycle as provider recruitment, credentialing, rate negotiation, contract execution, contract loading, provider go-live, ongoing management, and termination. Credentialing includes license, DEA, board certification, malpractice coverage, work history, and sanctions checks before the provider can be loaded into the payer system.",
            "QA Tip": "Test lifecycle transitions, especially contract loading, amendments, provider go-live, and termination, because those are common points where production data becomes inconsistent."
        },
        {
            "Topic": "Recruitment and Network Strategy",
            "Key Details": "Before a contract exists, payers recruit providers based on geography, specialty gaps, market demand, and member access needs. This matters because network strategy influences where providers appear in directories and which claims should price as in-network.",
            "QA Tip": "When provider-network behavior looks wrong, verify whether the issue is a contract defect, a directory publication defect, or a network assignment defect."
        },
        {
            "Topic": "Credentialing vs Contracting",
            "Key Details": "Credentialing and contracting are separate concepts. A provider can be credentialed but not yet contracted, or contracted but not yet credentialed. Credentialing verifies license, board certification, DEA registration when relevant, malpractice coverage, education, work history, hospital privileges when applicable, and exclusion screening such as OIG checks.",
            "QA Tip": "Claims from non-credentialed or excluded providers should not slip through just because a contract record exists."
        },
        {
            "Topic": "Contract Execution and Loading",
            "Key Details": "After negotiation, both parties sign a contract that defines dates, rates, carve-outs, provider scope, and billing rules. Those terms are then loaded into payer systems. The load step is one of the highest-risk points because the signed contract may be correct while the system setup is wrong.",
            "QA Tip": "Always compare system configuration to the signed contract artifact, not just to another system screen."
        },
        {
            "Topic": "Effective Dates and Termination",
            "Key Details": "Contract effective and termination dates decide when a provider is active in-network and which rates apply on a claim's date of service. The PDF specifically calls out testing claims on start date, one day before start date, and one day after termination to verify date enforcement.",
            "QA Tip": "Use boundary-date claims heavily because date logic often fails when contracts renew, terminate, or have multiple historical versions."
        },
        {
            "Topic": "Payment Methodologies",
            "Key Details": "The guide lists fee schedule, capitation, DRG-based reimbursement, per diem, percent of billed charges, and hybrid approaches as common payment methods. The contract determines which methodology applies, and the claim engine must use the correct one for the provider, service, and date.",
            "QA Tip": "Deliberately test the same provider or service under different methodologies to catch wrong-pricing configuration and routing defects."
        },
        {
            "Topic": "Fee-for-Service and CPT-Based Payment",
            "Key Details": "In fee-for-service models, the provider is paid a specified amount for each billed service, usually keyed to CPT or HCPCS codes. This is one of the most common professional-claims payment methods and requires exact rate-table matching by code and date.",
            "QA Tip": "Test the same CPT before and after a contract rate update to confirm date-based fee schedule versioning works."
        },
        {
            "Topic": "RBRVS and Physician Fee Logic",
            "Key Details": "Medicare physician payment often follows the Resource-Based Relative Value Scale, which combines work RVU, practice expense RVU, and malpractice RVU, then adjusts using a geographic index and conversion factor. Even if the application hides this formula, understanding it helps explain why physician rates vary by code and region.",
            "QA Tip": "If physician rates vary unexpectedly, verify whether the issue comes from RVU source data, geography, or conversion-factor application."
        },
        {
            "Topic": "DRG, Per Diem, Case Rate, and Percent-of-Charge Models",
            "Key Details": "Hospitals may be paid by DRG for inpatient stays, where one grouped diagnosis-based payment covers the stay. Other contracts may use per diem rates, case rates for full episodes, or a percentage of billed charges. Each model changes which fields matter most in pricing and what kinds of defects are likely.",
            "QA Tip": "Do not reuse fee-for-service test logic blindly for DRG or case-rate contracts because the payment drivers are fundamentally different."
        },
        {
            "Topic": "Capitation and PMPM Arrangements",
            "Key Details": "Capitation pays a fixed per-member-per-month amount regardless of how many services are used. It is common for PCP arrangements and for CMS payments to Medicare Advantage insurers. Capitation testing often depends more on attribution rosters, enrollment timing, and monthly payment files than on individual claims.",
            "QA Tip": "For capitated arrangements, study roster assignment, PCP changes, mid-month enrollment, and disenrollment rules, not just claim-level adjudication."
        },
        {
            "Topic": "Fee Schedules, Modifiers, and Geographic Rules",
            "Key Details": "Contracts may contain CPT-level rate tables, geographic adjustments by ZIP or location, and modifier-specific payment rules such as -25, -59, -TC, and -26. The PDF emphasizes exact allowed-amount validation and confirms that modifiers can change pricing behavior.",
            "QA Tip": "Submit the same CPT with different modifiers and provider locations to confirm the system picks the right rate table and pricing adjustment every time."
        },
        {
            "Topic": "Carve-Outs and Authorization Rules",
            "Key Details": "Some services are carved out of the standard contract or priced through a different arrangement, such as behavioral health, oncology, or transplant services. The contract can also define which services require prior authorization for a given provider and plan combination.",
            "QA Tip": "Test carved-out services separately from standard services and verify authorization behavior changes correctly by provider, plan, and service type."
        },
        {
            "Topic": "Timely Filing and Clean Claim Turnaround",
            "Key Details": "The PDF calls out timely filing limits like 90, 180, or 365 days from date of service, plus clean-claim turnaround commitments such as processing within 30 days. These contract rules affect denial outcomes and operational compliance.",
            "QA Tip": "Use claims just before and just after the filing limit, and verify clean claims meet the contractual turnaround requirement in status and payment reporting."
        },
        {
            "Topic": "Provider Types and Contract Differences",
            "Key Details": "Solo physicians, group practices, hospitals, labs, pharmacies, and home health agencies can all have different contract structures and payment methods. For example, group practices may bill under an organizational NPI while services still depend on the rendering physician, and facilities can have separate contracts from physicians involved in the same encounter.",
            "QA Tip": "Test both billing NPI and rendering NPI behavior for groups and multi-entity organizations because claims often depend on both."
        },
        {
            "Topic": "Network Participation and Plan Type Impact",
            "Key Details": "The HMO versus PPO section in the PDF explains that network participation changes referral rules, out-of-network handling, and member cost sharing. HMOs usually require PCP assignment and referrals with limited out-of-network coverage, while PPOs often allow out-of-network access at higher member cost.",
            "QA Tip": "For HMO scenarios, verify PCP and referral validation. For PPO scenarios, verify the claim still pays but uses the correct in-network or out-of-network benefit tier."
        },
        {
            "Topic": "Directory, Go-Live, and Member Visibility",
            "Key Details": "Once a provider goes live, the provider should appear correctly in the payer's directory and be selectable by members when appropriate. A contract that prices claims correctly but fails directory visibility still creates real operational problems for access and customer service.",
            "QA Tip": "Do not stop at adjudication. Verify the provider shows up correctly in member-facing and internal provider lookup systems too."
        },
        {
            "Topic": "Amendments and Ongoing Maintenance",
            "Key Details": "After go-live, contracts continue to change through rate amendments, new service locations, additional providers joining a group, renewals, and terminations. The guide notes that every one of these updates must be tested because historical and current claims may need different contract versions.",
            "QA Tip": "Test historical claims against old rates and new claims against amended rates so versioning defects do not silently rewrite prior payment logic."
        },
        {
            "Topic": "Continuity of Care and Termination Edge Cases",
            "Key Details": "When a provider leaves the network, members may still have continuity-of-care protections for active treatment plans. That means termination is not always a simple hard stop. Some claims may continue to process under special transition rules even after network termination.",
            "QA Tip": "Test post-termination scenarios carefully to distinguish true out-of-network behavior from approved continuity-of-care exceptions."
        },
        {
            "Topic": "High-Value QE Test Scenarios for Provider Contracts",
            "Key Details": "The highest-value contract tests include wrong rate on a valid CPT, wrong contract version by date of service, incorrect in-network status, missing or extra authorization rules, carve-out routing errors, modifier pricing differences, geographic rate selection errors, credentialing lapses, and incorrect handling of renewals or terminations.",
            "QA Tip": "A strong contract test set always mixes pricing, network, date, provider-qualification, and operational-visibility scenarios rather than testing rates alone."
        }
    ]
}
