"""
Content for the service landing pages. Strings are trusted HTML fragments
(write &amp; for &). Run tools/build_services.py after editing.

Fees come from the fee calculator in js/calculator.js — keep the two in step.
Facts were checked on 3 Dec 2026; re-check deadlines and limits after each
Union Budget and GST Council meeting, then bump UPDATED_*.
"""

UPDATED_ISO = "2026-12-03"
UPDATED_HUMAN = "3 December 2026"


def ul(items, two=False):
    cls = "sp-list two-col" if two else "sp-list"
    lis = "\n".join(f"              <li>{i}</li>" for i in items)
    return f'            <ul class="{cls}">\n{lis}\n            </ul>'


def steps(items):
    lis = "\n".join(f"              <li><strong>{t}</strong> — {d}</li>" for t, d in items)
    return f'            <ol class="sp-steps">\n{lis}\n            </ol>'


def table(head, rows, note=None):
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in head)
    trs = "\n".join("                <tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    out = (f'            <div class="sp-table-wrap"><table class="sp-table">\n'
           f'              <thead><tr>{th}</tr></thead>\n              <tbody>\n{trs}\n              </tbody>\n'
           f'            </table></div>')
    if note:
        out += f'\n            <p class="sp-note">{note}</p>'
    return out


def p(*paras):
    return "\n".join(f"            <p>{x}</p>" for x in paras)


def callout(html):
    return f'            <p class="sp-callout">{html}</p>'


def join(*blocks):
    return "\n".join(blocks)


SERVICES = [
    # ───────────────────────────────────────────── ITR ──
    {
        "slug": "itr-filing-hyderabad",
        "short": "Income Tax &amp; ITR Filing",
        "name": "Income Tax Return (ITR) Filing in Hyderabad",
        "service_type": "Income tax return filing",
        "eyebrow": "Income tax · ITR filing",
        "h1": "Income Tax Return (ITR) Filing in Hyderabad",
        "title": "ITR Filing in Hyderabad by CAs | M Avinash &amp; Associates",
        "meta": "CA-assisted ITR filing in Hyderabad for salaried, business, capital gains and NRI taxpayers. From ₹999. Regime comparison, AIS checks, e-verification and notice support.",
        "answer": "M Avinash &amp; Associates files income tax returns for salaried employees, business owners, professionals, investors and NRIs from our office in Punjagutta, Hyderabad, or fully online. A CA compares the new and old regimes, reconciles your AIS and Form 26AS, files the right ITR form and e-verifies it. <strong>Fees start at ₹999</strong>, and most returns are filed within 2–5 working days of receiving documents.",
        "facts": [
            ("Fee from", "₹999 (salary ITR)"),
            ("Turnaround", "2–5 working days"),
            ("ITR-1 / ITR-2 due", "31 July"),
            ("ITR-3 / ITR-4 due", "31 Aug (non-audit)"),
        ],
        "sections": [
            ("who", "Who should file an income tax return?", join(
                p("You must file if your total income before deductions is above the basic exemption limit — <strong>₹4 lakh under the new regime</strong> (₹2.5 lakh under the old regime for those below 60). You must also file, whatever your income, if you hold foreign assets, want a tax refund, or meet high-value conditions such as large deposits, foreign travel or electricity spend."),
                p("Filing is worth doing even when it isn't compulsory: an ITR acknowledgement is the standard income proof for home loans, visas and credit cards, and it is the only way to carry forward capital or business losses."),
            )),
            ("forms", "Which ITR form do you need?", table(
                ["Form", "Who uses it"],
                [
                    ["ITR-1 (Sahaj)", "Resident individuals with income up to ₹50 lakh from salary or pension, one house property, interest, and long-term equity gains up to ₹1.25 lakh"],
                    ["ITR-2", "Individuals and HUFs without business income — capital gains, more than one house property, foreign assets or income, NRIs, directors"],
                    ["ITR-3", "Individuals and HUFs with business or professional income, including F&amp;O and intraday trading"],
                    ["ITR-4 (Sugam)", "Residents using presumptive taxation (Sections 44AD / 44ADA / 44AE) with total income up to ₹50 lakh"],
                    ["ITR-5 / ITR-6 / ITR-7", "Firms and LLPs / companies / trusts, NGOs and political parties"],
                ],
                "Picking the wrong form is the most common reason a return is declared defective. We confirm the form before filing.",
            )),
            ("included", "What's included", ul([
                "New vs old regime comparison, with the tax under each, before we file",
                "AIS, TIS and Form 26AS reconciliation, so no income is missed and every TDS credit is claimed",
                "Salary, house property, capital gains (shares, mutual funds, property, crypto), business and other income",
                "Deductions and exemptions — 80C, 80D, HRA, home loan interest, NPS — where the old regime applies",
                "Advance tax and self-assessment tax computation and challan payment",
                "Filing, e-verification and refund tracking",
                "Help with defective-return notices, rectifications and Section 143(1) intimations",
            ], two=False)),
            ("documents", "Documents checklist", ul([
                "PAN and Aadhaar (linked)",
                "Form 16 from each employer",
                "Bank statements and interest certificates",
                "Capital gains statements from your broker / mutual fund (CAS)",
                "Rent receipts and landlord PAN (for HRA)",
                "Home loan interest certificate",
                "Investment and insurance proofs (80C, 80D, NPS)",
                "Previous year's ITR, if available",
            ], two=True)),
            ("process", "How CA-assisted ITR filing works", steps([
                ("Free consultation", "a 15–30 minute call to understand your income sources and pick the right form"),
                ("Share documents", "securely over email or WhatsApp; we download your AIS and 26AS with your consent"),
                ("Computation", "we prepare the tax computation under both regimes and send it for your review"),
                ("Your approval", "you confirm the numbers; we pay any balance tax with you"),
                ("Filing &amp; e-verification", "we file the return and help you e-verify through Aadhaar OTP or net banking"),
                ("Follow-up", "we track the refund and handle any intimation or notice that follows"),
            ])),
            ("fees", "Fees and timelines", table(
                ["Return type", "Indicative fee", "Turnaround"],
                [
                    ["Salaried (Form 16 based)", "₹999 – ₹2,499", "2–3 days"],
                    ["Capital gains (shares, MF, property)", "₹1,999 – ₹4,499", "3–5 days"],
                    ["Business, profession, F&amp;O", "₹2,499 – ₹5,999", "3–5 days"],
                    ["NRI return", "₹3,999 – ₹8,999", "3–5 days"],
                    ["Notice reply / assessment help", "₹3,000 – ₹8,000", "3–7 days"],
                ],
                "Fixed fee agreed upfront after the consultation. No hourly billing.",
            )),
            ("dates", "Key dates for FY 2025-26 returns", join(
                table(
                    ["Who", "Due date"],
                    [
                        ["Individuals filing ITR-1 or ITR-2", "31 July 2026"],
                        ["Non-audit business and professional filers (ITR-3 / ITR-4)", "31 August 2026 — moved from 31 July by Budget 2026"],
                        ["Tax-audit cases and companies", "31 October 2026"],
                        ["Belated return (with late fee)", "31 December 2026"],
                        ["Revised return (to correct a filed return)", "31 March 2027 — extended by Budget 2026; a fee may apply after 31 December"],
                        ["Updated return (ITR-U)", "Up to 48 months from the end of the assessment year, with additional tax"],
                    ],
                ),
                callout("<strong>Missed the deadline?</strong> A belated return for FY 2025-26 can still be filed until 31 December 2026. The late fee is ₹5,000 (₹1,000 if total income is below ₹5 lakh), plus interest on any unpaid tax. After that, only an updated return (ITR-U) is possible."),
            )),
            ("new-act", "The Income-tax Act, 2025", p(
                "The Income-tax Act, 2025 replaced the Income-tax Act, 1961 from <strong>1 April 2026</strong>. Income earned from FY 2026-27 onwards is taxed under the new Act, which uses a single “tax year” instead of “previous year” and “assessment year”, and renumbers most sections. Returns for FY 2025-26 and earlier years are still filed under the 1961 Act. Slab rates for FY 2026-27 are unchanged from FY 2025-26 — you can estimate your tax with our free <a href=\"/tax-calculator\">income tax calculator</a>.",
            )),
        ],
        "faqs": [
            ("What is the last date to file ITR for FY 2025-26?",
             "31 July 2026 for individuals filing ITR-1 or ITR-2, 31 August 2026 for non-audit business and professional filers using ITR-3 or ITR-4, and 31 October 2026 for taxpayers who need a tax audit. A belated return can be filed until 31 December 2026 with a late fee."),
            ("How much does a CA charge for ITR filing in Hyderabad?",
             "At M Avinash &amp; Associates, a salaried return costs ₹999 – ₹2,499, a capital gains return ₹1,999 – ₹4,499 and a business or F&amp;O return ₹2,499 – ₹5,999. The exact fee is fixed upfront after a free consultation."),
            ("Which is better for me — the new or the old tax regime?",
             "For most salaried people earning up to about ₹15 lakh, the new regime now gives lower tax, because income up to ₹12 lakh is effectively tax-free after the rebate and the ₹75,000 standard deduction applies. The old regime can still win if you have large deductions such as a big HRA claim plus home loan interest. We calculate both before filing."),
            ("Can I file my ITR online without visiting your office?",
             "Yes. Most of our clients file entirely online — you share documents over email or WhatsApp, review the computation on a call, and e-verify with an Aadhaar OTP."),
            ("I got an income tax notice. Can you help?",
             "Yes. We read the notice, explain what it means, draft the response and file it on the income tax portal. Common cases are mismatches with AIS, defective-return notices under Section 139(9) and adjustments under Section 143(1)."),
            ("Do I need to file ITR if my income is below the taxable limit?",
             "It is not always compulsory, but it is recommended — to claim a TDS refund, to carry forward losses, and because lenders and embassies ask for ITR acknowledgements as income proof."),
        ],
        "offers": [
            {"name": "Salaried ITR filing", "min": 999, "max": 2499},
            {"name": "Business / F&O ITR filing", "min": 2499, "max": 5999},
            {"name": "Capital gains ITR filing", "min": 1999, "max": 4499},
        ],
        "price_box": {"label": "ITR filing fee", "value": "From ₹999",
                      "note": "Salaried returns ₹999–₹2,499. Business and capital gains returns quoted after a free review."},
        "related": ["nri-taxation-services", "gst-registration-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I'd like help filing my income tax return.",
        "band_title": "Get your ITR filed right the first time",
    },

    # ───────────────────────────────────────────── GST ──
    {
        "slug": "gst-registration-hyderabad",
        "short": "GST Registration &amp; Returns",
        "name": "GST Registration and Return Filing in Hyderabad",
        "service_type": "GST registration and GST return filing",
        "eyebrow": "GST · Registration &amp; returns",
        "h1": "GST Registration &amp; Return Filing in Hyderabad",
        "title": "GST Registration in Hyderabad | M Avinash &amp; Associates",
        "meta": "GST registration in Hyderabad in 3–7 working days, from ₹1,499. Monthly GSTR-1 and GSTR-3B filing, ITC reconciliation, annual returns and GST notices by Chartered Accountants.",
        "answer": "M Avinash &amp; Associates registers businesses for GST in Hyderabad and files their GST returns every month. In Telangana you must register once your annual turnover crosses <strong>₹20 lakh</strong> — for goods as well as services — or earlier if you sell inter-state or through e-commerce. Registration usually takes <strong>3–7 working days</strong>; our fee starts at ₹1,499 and the government charges nothing.",
        "facts": [
            ("Fee from", "₹1,499"),
            ("Time to GSTIN", "3–7 working days"),
            ("Govt. fee", "Nil"),
            ("Telangana threshold", "₹20 lakh turnover"),
        ],
        "sections": [
            ("who", "Who needs GST registration in Telangana?", join(
                p("Most states raised the threshold for businesses selling only goods to ₹40 lakh, but <strong>Telangana kept ₹20 lakh</strong> for both goods and services. Registration is compulsory once your aggregate turnover crosses that limit in a financial year. Some businesses must register from the first rupee of sales:"),
                ul([
                    "Businesses making inter-state supplies of goods",
                    "Most sellers on e-commerce marketplaces such as Amazon and Flipkart",
                    "Casual taxable persons and non-resident taxable persons",
                    "Businesses liable to pay tax under reverse charge",
                    "Input service distributors and e-commerce operators",
                ]),
                p("Businesses below the threshold can register voluntarily — useful when your customers are GST-registered businesses that want to claim input tax credit."),
            )),
            ("documents", "Documents required for GST registration", join(
                ul([
                    "PAN of the business or proprietor",
                    "Aadhaar of the proprietor, partners or directors (for e-KYC)",
                    "Passport-size photographs",
                    "Proof of business address — electricity bill plus rent agreement or owner's NOC",
                    "Bank account proof — cancelled cheque or statement",
                    "For companies and LLPs: incorporation certificate, MOA/AOA or LLP agreement, and a board resolution or authorisation letter",
                ], two=False),
            )),
            ("process", "GST registration process", steps([
                ("Eligibility check", "we confirm whether registration is compulsory, which scheme suits you (regular or composition) and your HSN/SAC codes"),
                ("Application (Form GST REG-01)", "we file on the GST portal; you complete Aadhaar authentication by OTP"),
                ("ARN generated", "the portal issues an Application Reference Number to track the application"),
                ("Verification", "the officer reviews the application; we answer any clarification notice (REG-03) for you"),
                ("GSTIN issued", "you receive your GST registration certificate (REG-06) and we set up your first return calendar"),
            ])),
            ("speed", "How fast is GST registration now?", join(
                p("Standard applications are approved within <strong>7 working days</strong>, or up to 30 days if the officer orders a physical verification of your premises. Since <strong>1 November 2025</strong>, small businesses whose output tax on sales to registered buyers is up to ₹2.5 lakh a month can opt for the simplified scheme under Rule 14A, which grants registration within <strong>3 working days</strong> of the ARN after successful Aadhaar authentication."),
            )),
            ("returns", "GST return filing — what we handle every month", join(
                table(
                    ["Return", "What it is", "Due date"],
                    [
                        ["GSTR-1", "Details of sales invoices", "11th of next month (monthly) or 13th after the quarter (QRMP)"],
                        ["GSTR-3B", "Summary return and tax payment", "20th of next month; 22nd after the quarter for QRMP filers in Telangana"],
                        ["GSTR-9", "Annual return", "31 December after the year ends (optional below ₹2 crore turnover)"],
                        ["GSTR-9C", "Reconciliation statement", "With GSTR-9 when turnover exceeds ₹5 crore"],
                        ["CMP-08 / GSTR-4", "Composition scheme payment / annual return", "18th after each quarter / 30 April"],
                    ],
                    "Small businesses with turnover up to ₹5 crore can file quarterly under the QRMP scheme while paying tax monthly.",
                ),
                ul([
                    "Purchase register reconciliation with GSTR-2B so you claim every eligible input tax credit",
                    "E-invoicing and e-way bill set-up where applicable",
                    "Replies to GST notices, scrutiny (ASMT-10) and demand orders",
                    "Amendments, cancellation and revocation of registration",
                ]),
            )),
            ("fees", "Fees", table(
                ["Service", "Indicative fee", "Timeline"],
                [
                    ["GST registration", "₹1,499 – ₹2,999", "3–7 working days"],
                    ["Monthly GST returns (GSTR-1 + 3B + reconciliation)", "₹1,500 – ₹4,000 / month", "Every month"],
                    ["GST notice / litigation support", "₹10,000 – ₹40,000", "Case-based"],
                ],
                "The government charges no fee for GST registration.",
            )),
        ],
        "faqs": [
            ("What is the GST registration limit in Telangana?",
             "₹20 lakh of aggregate annual turnover, for both goods and services. Telangana did not adopt the higher ₹40 lakh limit for goods that most other states use."),
            ("How long does GST registration take in Hyderabad?",
             "Usually 3–7 working days after the application is filed. Small businesses that qualify for the simplified scheme under Rule 14A get registration within 3 working days; cases needing physical verification can take up to 30 days."),
            ("What is the fee for GST registration?",
             "The government charges nothing. Our professional fee for GST registration is ₹1,499 – ₹2,999, depending on the type of business."),
            ("Can I get GST registration with a home address?",
             "Yes. A residential address can be the principal place of business if you provide an electricity bill and, if you don't own the property, a rent agreement or a no-objection letter from the owner."),
            ("What happens if I file GST returns late?",
             "A late fee of ₹50 a day (₹20 a day for nil returns) applies to GSTR-3B and GSTR-1, subject to caps, plus 18% annual interest on tax paid late. Missing returns for long periods can lead to cancellation of your registration."),
            ("Should I choose the composition scheme?",
             "Composition suits small traders and manufacturers with turnover up to ₹1.5 crore (₹50 lakh for most service providers) who sell mainly to consumers: tax is a low flat rate and returns are quarterly, but you cannot claim input tax credit or charge GST on invoices. We compare both before you register."),
        ],
        "offers": [
            {"name": "GST registration", "min": 1499, "max": 2999},
            {"name": "Monthly GST return filing", "min": 1500, "max": 4000},
        ],
        "price_box": {"label": "GST registration fee", "value": "From ₹1,499",
                      "note": "No government fee. Monthly return filing from ₹1,500 per month."},
        "related": ["company-registration-hyderabad", "itr-filing-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I need help with GST registration.",
        "band_title": "Get your GSTIN without the back-and-forth",
    },

    # ───────────────────────────────────── Company reg ──
    {
        "slug": "company-registration-hyderabad",
        "short": "Company &amp; LLP Registration",
        "name": "Company Registration in Hyderabad (Pvt Ltd, LLP, OPC)",
        "service_type": "Company and LLP incorporation",
        "eyebrow": "Startups · Incorporation",
        "h1": "Company Registration in Hyderabad — Pvt Ltd, LLP &amp; OPC",
        "title": "Company Registration in Hyderabad | M Avinash &amp; Associates",
        "meta": "Register a Private Limited Company, LLP or OPC in Hyderabad in 7–10 working days. DSC, DIN, name approval, MOA/AOA, PAN and TAN handled by Chartered Accountants.",
        "answer": "M Avinash &amp; Associates registers Private Limited Companies, LLPs, One Person Companies and Section 8 companies for founders in Hyderabad and across India. We handle digital signatures, name approval, the SPICe+ (or FiLLiP) filing, MOA and AOA, PAN and TAN. A Private Limited Company is usually incorporated in <strong>7–10 working days</strong> and an LLP in <strong>5–7 days</strong>; professional fees start at ₹4,999 for an LLP and ₹5,999 for a company.",
        "facts": [
            ("Pvt Ltd fee", "₹5,999 – ₹9,999"),
            ("LLP fee", "₹4,999 – ₹7,999"),
            ("Time (Pvt Ltd)", "7–10 working days"),
            ("Minimum capital", "None"),
        ],
        "sections": [
            ("compare", "Private Limited vs LLP vs OPC — which should you choose?", join(
                table(
                    ["", "Private Limited", "LLP", "OPC"],
                    [
                        ["Owners", "2 – 200 shareholders", "2 or more partners", "1 shareholder"],
                        ["Management", "Minimum 2 directors", "Minimum 2 designated partners", "1 director (+ a nominee)"],
                        ["Equity funding / ESOPs", "Yes — preferred by investors", "No equity funding", "Must convert first"],
                        ["Compliance load", "Higher — audit, AGM, ROC filings", "Lower — audit only above limits", "Moderate"],
                        ["Best for", "Startups planning to raise funds or scale", "Professional and service firms, family businesses", "Solo founders wanting limited liability"],
                    ],
                    "At least one director (or designated partner) must have stayed in India for 182 days or more in the financial year.",
                ),
                p("Not sure? That's what the free consultation is for — we'll recommend a structure based on your funding plans, partners and expected profits."),
            )),
            ("included", "What's included", ul([
                "Digital Signature Certificates (DSC) for directors or partners",
                "Name search and reservation through SPICe+ Part A / RUN-LLP",
                "Drafting of MOA and AOA (company) or LLP agreement",
                "SPICe+ Part B filing with AGILE-PRO-S — PAN, TAN, EPFO, ESIC and bank-account linkage",
                "Certificate of Incorporation with CIN, PAN and TAN",
                "Post-incorporation checklist — bank account, commencement of business, first auditor",
            ])),
            ("documents", "Documents required", ul([
                "PAN and Aadhaar of every director / partner",
                "Passport (mandatory for foreign nationals and NRIs)",
                "Recent photograph",
                "Personal address proof — bank statement or utility bill (under 2 months old)",
                "Registered office proof — utility bill plus rent agreement or owner's NOC",
                "Email ID and mobile number of each director",
            ], two=True)),
            ("process", "Company registration process", steps([
                ("Structure &amp; name", "we finalise the entity type, capital, shareholding and two or three name options"),
                ("DSC", "digital signatures for all directors, issued online with video verification"),
                ("Name approval", "name reserved with the Ministry of Corporate Affairs (MCA)"),
                ("Incorporation filing", "SPICe+ Part B with e-MOA, e-AOA and AGILE-PRO-S, signed and submitted"),
                ("Certificate of Incorporation", "the MCA issues the certificate with CIN, PAN and TAN"),
                ("After incorporation", "open a bank account, appoint the first auditor within 30 days, and file the commencement of business declaration (INC-20A) within 180 days"),
            ])),
            ("after", "Compliance after incorporation", p(
                "A new company must hold its board meetings, maintain statutory registers, issue share certificates within 60 days, have its accounts audited every year and file annual returns with the ROC. See our <a href=\"/roc-compliance-hyderabad\">ROC compliance</a> service — most founders hand this to us along with <a href=\"/gst-registration-hyderabad\">GST</a> and bookkeeping.",
            )),
        ],
        "faqs": [
            ("How long does company registration take in Hyderabad?",
             "A Private Limited Company usually takes 7–10 working days once all documents are ready. An LLP or OPC takes about 5–7 days. Delays mostly happen when a proposed name is rejected or documents need correction."),
            ("What is the cost of registering a Private Limited Company?",
             "Our professional fee is ₹5,999 – ₹9,999, including DSC, DIN and MCA filing. Government fees and stamp duty depend on the authorised capital and the state; we quote the full amount upfront."),
            ("Is there a minimum capital to start a Private Limited Company?",
             "No. There is no minimum paid-up capital requirement. Many startups begin with ₹10,000 to ₹1 lakh."),
            ("Can NRIs or foreign nationals be directors or shareholders?",
             "Yes. NRIs and foreign nationals can hold shares and be directors, subject to FDI rules for the sector, but at least one director must be resident in India — stayed 182 days or more in the financial year."),
            ("Can I use my home address as the registered office?",
             "Yes. A residential address can be the registered office with a recent utility bill and a no-objection letter from the owner."),
            ("Pvt Ltd or LLP — which is better for a startup?",
             "Choose a Private Limited Company if you plan to raise investment or issue ESOPs. An LLP suits service businesses and partnerships that want lower compliance and don't need equity investors."),
        ],
        "offers": [
            {"name": "Private Limited Company incorporation", "min": 5999, "max": 9999},
            {"name": "LLP registration", "min": 4999, "max": 7999},
        ],
        "price_box": {"label": "Incorporation fee", "value": "From ₹4,999",
                      "note": "LLP ₹4,999–₹7,999 · Pvt Ltd ₹5,999–₹9,999 including DSC and DIN. Government fees and stamp duty extra."},
        "related": ["gst-registration-hyderabad", "roc-compliance-hyderabad", "trademark-registration-hyderabad"],
        "wa_text": "Hi, I want to register a company.",
        "band_title": "Start your company the right way",
    },

    # ───────────────────────────────────────────── Audit ──
    {
        "slug": "audit-services-hyderabad",
        "short": "Audit &amp; Assurance",
        "name": "Audit and Assurance Services in Hyderabad",
        "service_type": "Statutory audit, tax audit and internal audit",
        "eyebrow": "Audit · Assurance",
        "h1": "Statutory, Tax &amp; Internal Audit in Hyderabad",
        "title": "Audit Services in Hyderabad | M Avinash &amp; Associates",
        "meta": "Statutory audit under the Companies Act, tax audit (Form 3CA/3CB-3CD), internal audit and NGO audit in Hyderabad by ICAI-registered Chartered Accountants.",
        "answer": "M Avinash &amp; Associates is an ICAI-registered CA firm in Hyderabad that carries out statutory audits of companies and LLPs, income tax audits, internal audits and NGO audits. Every company must have its accounts audited every year, whatever its turnover; a business needs a tax audit once turnover crosses <strong>₹1 crore</strong> (or <strong>₹10 crore</strong> if cash transactions are under 5%). Statutory audits start at ₹15,000 and tax audits at ₹8,000.",
        "facts": [
            ("Statutory audit", "From ₹15,000"),
            ("Tax audit", "From ₹8,000"),
            ("Typical duration", "1–4 weeks"),
            ("Tax audit report due", "30 September"),
        ],
        "sections": [
            ("types", "Audits we perform", table(
                ["Audit", "Who needs it"],
                [
                    ["Statutory audit (Companies Act, 2013)", "Every company — private, public, OPC and Section 8 — every year, regardless of turnover"],
                    ["LLP audit", "LLPs with turnover above ₹40 lakh or contribution above ₹25 lakh"],
                    ["Tax audit (income tax)", "Businesses with turnover above ₹1 crore (₹10 crore if cash receipts and payments are each within 5%), professionals with receipts above ₹50 lakh, and presumptive-scheme taxpayers declaring lower profits"],
                    ["Internal audit", "Required for larger companies under Section 138; voluntary for others who want stronger controls"],
                    ["NGO / trust audit", "Trusts and societies registered under Section 12A / 12AB and Section 8 companies"],
                    ["Stock and bank audits", "Businesses with working-capital limits, on the lender's request"],
                ],
            )),
            ("included", "What you get", ul([
                "Audit plan and document request list agreed before fieldwork starts",
                "Verification of books, bank, fixed assets, inventory, payroll, GST and TDS records",
                "Draft observations discussed with you before anything is signed",
                "Audit report, financial statements and UDIN-signed certificates",
                "Filing of the tax audit report (Form 3CA/3CB with 3CD) on the income tax portal",
                "A management letter with practical suggestions on controls and tax savings",
            ])),
            ("documents", "Documents we'll need", ul([
                "Trial balance and general ledger",
                "Bank statements for all accounts",
                "Sales and purchase registers with invoices",
                "Fixed asset register and purchase bills",
                "GST returns and TDS returns for the year",
                "Payroll, PF and ESI records",
                "Loan statements and sanction letters",
                "Previous year's audited financial statements",
            ], two=True)),
            ("process", "Our audit process", steps([
                ("Engagement", "scope, timeline and fee agreed in an engagement letter"),
                ("Planning", "we study your business and risks and send a precise document list"),
                ("Fieldwork", "on-site or remote verification of books and records"),
                ("Discussion", "draft findings shared and discussed with management"),
                ("Reporting", "final audit report signed, with UDIN, and filed where required"),
            ])),
            ("dates", "Key audit deadlines", join(
                table(
                    ["What", "Deadline"],
                    [
                        ["Tax audit report", "30 September after the financial year (one month before the ITR due date)"],
                        ["Company AGM (adoption of audited accounts)", "Within 6 months of the year end — 30 September"],
                        ["Company financial statements (AOC-4)", "Within 30 days of the AGM"],
                        ["LLP statement of accounts (Form 8)", "30 October"],
                    ],
                ),
                callout("<strong>Penalty for missing a tax audit:</strong> 0.5% of turnover, up to ₹1.5 lakh. The tax audit requirement continues under the Income-tax Act, 2025 for tax years from 2026-27."),
            )),
        ],
        "faqs": [
            ("Is audit compulsory for a private limited company with low turnover?",
             "Yes. Every company registered under the Companies Act, 2013 must have its accounts audited by a Chartered Accountant every year, even with zero turnover."),
            ("What is the turnover limit for tax audit?",
             "₹1 crore for businesses, raised to ₹10 crore if cash receipts and cash payments are each no more than 5% of the total. For professionals the limit is ₹50 lakh of gross receipts."),
            ("What is the due date for the tax audit report?",
             "30 September following the end of the financial year, one month before the 31 October ITR due date for audit cases."),
            ("How much does a statutory audit cost?",
             "Our statutory audit fees typically range from ₹15,000 to ₹40,000 for small and medium companies, depending on transaction volume and the condition of the books. Tax audits start at ₹8,000."),
            ("Can you audit our accounts if you also do our bookkeeping?",
             "Not for a company. Section 144 of the Companies Act bars a company's statutory auditor from also providing its accounting and bookkeeping services. If we keep your books, the audit has to be done by another independent firm, and we work alongside them."),
        ],
        "offers": [
            {"name": "Statutory audit", "min": 15000, "max": 40000},
            {"name": "Tax audit", "min": 8000, "max": 20000},
        ],
        "price_box": {"label": "Audit fees", "value": "From ₹8,000",
                      "note": "Tax audit ₹8,000–₹20,000 · Statutory audit ₹15,000–₹40,000, depending on size and records."},
        "related": ["roc-compliance-hyderabad", "itr-filing-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I need an audit for my business.",
        "band_title": "An audit that helps, not just a signature",
    },

    # ───────────────────────────────────────────── NRI ──
    {
        "slug": "nri-taxation-services",
        "short": "NRI Taxation",
        "name": "NRI Tax Services — ITR, DTAA, 15CA/15CB and Property Sale",
        "service_type": "NRI income tax and FEMA compliance",
        "area_served": [
            {"@type": "Country", "name": "India"},
            {"@type": "Country", "name": "United States"},
            {"@type": "Country", "name": "United Kingdom"},
            {"@type": "Country", "name": "United Arab Emirates"},
            {"@type": "Country", "name": "Canada"},
            {"@type": "Country", "name": "Australia"},
            {"@type": "Country", "name": "Singapore"},
        ],
        "eyebrow": "NRIs · 100% remote",
        "h1": "NRI Tax Services in India — Filed Remotely by Hyderabad CAs",
        "title": "NRI Tax Filing in India by CAs | M Avinash &amp; Associates",
        "meta": "CA services for NRIs, fully online: Indian ITR filing, TDS refunds, DTAA relief, Forms 145/146 (15CA/15CB), NRI property sale, lower TDS certificates and NRE/NRO advice.",
        "answer": "M Avinash &amp; Associates handles Indian tax for NRIs in 6+ countries, entirely online. We file NRI income tax returns, recover excess TDS, apply DTAA relief, issue Form 146 (formerly 15CB) for remittances, and manage tax on property sales — including lower-TDS certificates. NRIs are taxed in India only on income earned or received in India, such as rent, NRO interest and capital gains. NRI returns start at ₹3,999.",
        "facts": [
            ("NRI ITR fee", "₹3,999 – ₹8,999"),
            ("Service", "100% online"),
            ("Typical time", "3–5 working days"),
            ("Clients in", "6+ countries"),
        ],
        "sections": [
            ("status", "Are you an NRI for income tax?", join(
                p("Residential status is decided each financial year by days spent in India. In broad terms, you are a <strong>non-resident</strong> if you were in India for fewer than 182 days in the year — with tighter rules for Indian citizens whose Indian income exceeds ₹15 lakh (a 120-day test, and “deemed resident” status if you aren't taxed in any other country). Returning NRIs often qualify as <strong>Resident but Not Ordinarily Resident (RNOR)</strong> for their first few years back, which keeps foreign income outside Indian tax."),
                p("Your status decides what is taxable in India, so we confirm it first from your travel dates."),
            )),
            ("taxable", "What NRIs pay tax on in India", table(
                ["Income", "Taxable in India?"],
                [
                    ["Salary for work done abroad", "No"],
                    ["Interest on NRE and FCNR deposits", "No — exempt while you are an NRI"],
                    ["Interest on NRO deposits", "Yes — TDS of 30% plus surcharge and cess is deducted"],
                    ["Rent from Indian property", "Yes — tenant must deduct TDS"],
                    ["Capital gains on Indian shares, mutual funds or property", "Yes"],
                    ["Dividends from Indian companies", "Yes, subject to DTAA rates"],
                ],
                "NRIs cannot claim the Section 87A rebate, so the “₹12 lakh tax-free” rule for residents does not apply.",
            )),
            ("included", "What we do for NRIs", ul([
                "Income tax return filing for NRIs (ITR-2 / ITR-3), with DTAA relief",
                "Refund of excess TDS on NRO interest, rent or property sale",
                "Form 145 / 146 (formerly 15CA / 15CB) for sending money abroad from NRO accounts",
                "Tax on sale of property in India — capital gains computation and reinvestment planning",
                "Lower or nil TDS certificate applications before a property sale",
                "Tax Residency Certificate (TRC) and Form 10F guidance for DTAA benefits",
                "NRE / NRO / FCNR account advice and repatriation limits",
                "RNOR planning for NRIs returning to India",
            ])),
            ("property", "Selling property in India as an NRI", join(
                p("When an NRI sells property, the buyer must deduct TDS on the capital gain at <strong>12.5% plus surcharge and cess</strong> for long-term gains — and in practice many buyers deduct it on the full sale price. That can lock up a large part of the sale proceeds until you file a return and claim a refund."),
                p("We apply for a <strong>lower TDS certificate</strong> from the income tax department before the sale, compute the actual gain (with exemptions for reinvesting in a house or specified bonds where eligible), issue Form 146 (formerly 15CB) for the remittance, and file your return."),
            )),
            ("process", "How it works — without visiting India", steps([
                ("Video call", "we understand your Indian income, accounts and plans — at a time that suits your time zone"),
                ("Secure document sharing", "statements, Form 16A / TDS certificates and property papers over email or a secure link"),
                ("Computation and review", "we compute tax, DTAA relief and refunds and walk you through it"),
                ("Filing", "we file the return and help you e-verify it online"),
                ("Remittance support", "Form 146 issued and Form 145 filed (formerly 15CB / 15CA) so your bank can process the transfer"),
            ])),
            ("fees", "Fees", table(
                ["Service", "Indicative fee", "Timeline"],
                [
                    ["NRI income tax return", "₹3,999 – ₹8,999", "3–5 days"],
                    ["Property sale (TDS, 15CA/15CB)", "₹8,000 – ₹20,000", "7–15 days"],
                    ["FEMA / RBI compliance", "₹5,000 – ₹15,000", "5–10 days"],
                    ["NRE / NRO account advisory", "₹2,000 – ₹4,000", "1–2 days"],
                ],
            )),
        ],
        "faqs": [
            ("Do NRIs need to file an income tax return in India?",
             "Yes, if their Indian income exceeds the basic exemption limit, or if they want a refund of excess TDS — which is common because banks deduct about 30% TDS on NRO interest."),
            ("Can NRIs file Indian taxes without coming to India?",
             "Yes. We handle the whole process online — documents by email, review on a video call, and e-verification through net banking or a digital method."),
            ("What is Form 15CA and 15CB?",
             "Form 15CA (now Form 145) is a declaration the remitter files online before sending money abroad. Form 15CB (now Form 146) is a Chartered Accountant's certificate confirming the tax position of the payment. The new numbers apply from 1 April 2026 under the Income-tax Act, 2025. Banks need them before remitting most payments from an NRO account. See our <a href=\"/guides/form-15ca-15cb-form-145-146\">guide to Forms 145 and 146</a>."),
            ("How much money can an NRI send abroad from an NRO account?",
             "Up to USD 1 million per financial year, after taxes are paid, supported by Form 145 and, where required, Form 146 (formerly 15CA and 15CB)."),
            ("Is interest on an NRE account taxable?",
             "No. Interest on NRE and FCNR deposits is tax-free in India while you are a non-resident. NRO interest is taxable."),
            ("How can I reduce TDS when selling my property in India?",
             "Apply for a lower or nil TDS certificate before the sale. The buyer then deducts tax only on the actual capital gain at the rate in the certificate, instead of on the full sale value."),
        ],
        "offers": [
            {"name": "NRI income tax return", "min": 3999, "max": 8999},
            {"name": "NRI property sale tax support", "min": 8000, "max": 20000},
        ],
        "price_box": {"label": "NRI return fee", "value": "From ₹3,999",
                      "note": "Fully remote. Property-sale and FEMA work quoted after a free call."},
        "related": ["itr-filing-hyderabad", "company-registration-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I'm an NRI and need help with Indian taxes.",
        "band_title": "Indian taxes, handled while you're abroad",
    },

    # ───────────────────────────────────────────── ROC ──
    {
        "slug": "roc-compliance-hyderabad",
        "short": "ROC Compliance",
        "name": "ROC and MCA Compliance in Hyderabad",
        "service_type": "ROC annual filing and MCA compliance",
        "eyebrow": "MCA · ROC filings",
        "h1": "ROC &amp; MCA Annual Compliance in Hyderabad",
        "title": "ROC Compliance in Hyderabad | M Avinash &amp; Associates",
        "meta": "ROC annual filing for companies and LLPs in Hyderabad: AOC-4, MGT-7, ADT-1, DIR-3 KYC, DPT-3, LLP Form 8 and Form 11. Avoid ₹100/day late fees and director disqualification.",
        "answer": "M Avinash &amp; Associates files annual and event-based ROC returns with the Ministry of Corporate Affairs for private companies, OPCs and LLPs in Hyderabad. For companies that means the AGM, financial statements (AOC-4) and annual return (MGT-7) every year; LLPs file Form 11 by 30 May and Form 8 by 30 October. Late filing costs <strong>₹100 per day per form with no upper limit</strong>. Annual ROC packages start at ₹3,999.",
        "facts": [
            ("Annual filing fee", "₹3,999 – ₹7,999"),
            ("Late fee", "₹100 / day / form"),
            ("AGM deadline", "30 September"),
            ("LLP Form 11", "30 May"),
        ],
        "sections": [
            ("calendar", "Annual ROC compliance calendar", table(
                ["Form", "Purpose", "Due date"],
                [
                    ["AGM", "Adopt audited accounts, appoint or ratify auditor", "Within 6 months of year end — 30 September"],
                    ["AOC-4", "Financial statements", "Within 30 days of the AGM"],
                    ["MGT-7 / MGT-7A", "Annual return", "Within 60 days of the AGM"],
                    ["ADT-1", "Auditor appointment (5-year term)", "Within 15 days of the AGM"],
                    ["DIR-3 KYC", "KYC of every director with a DIN", "As notified by the MCA"],
                    ["DPT-3", "Return of deposits and outstanding loans", "30 June"],
                    ["MSME-1", "Dues to MSME suppliers beyond 45 days", "30 April and 31 October"],
                    ["LLP Form 11", "LLP annual return", "30 May"],
                    ["LLP Form 8", "LLP statement of account and solvency", "30 October"],
                ],
            )),
            ("events", "Event-based filings we handle", ul([
                "Appointment or resignation of directors (DIR-12, within 30 days)",
                "Change of registered office (INC-22)",
                "Allotment of shares (PAS-3) and increase in authorised capital (SH-7)",
                "Creation, modification or satisfaction of charges on loans (CHG-1 / CHG-4)",
                "Commencement of business declaration (INC-20A, within 180 days of incorporation)",
                "Change in company name or objects, and conversion between entity types",
                "Strike-off (STK-2) and LLP closure",
            ])),
            ("penalty", "What happens if you miss ROC filings?", join(
                ul([
                    "<strong>₹100 per day, per form</strong>, with no upper cap, from the due date",
                    "Directors become <strong>disqualified for 5 years</strong> if annual returns or financial statements are not filed for three consecutive years",
                    "The ROC can <strong>strike the company off</strong> the register, freezing its bank accounts",
                    "Separate penalties on the company and officers for each default under the Companies Act",
                ]),
                callout("<strong>Already behind?</strong> We regularly bring companies with several years of missed filings back to compliance and advise on condonation schemes when the MCA announces them."),
            )),
            ("process", "How our annual ROC package works", steps([
                ("Compliance calendar", "we set every due date for your company or LLP at the start of the year"),
                ("Board and AGM documents", "notices, minutes, directors' report and resolutions drafted for you"),
                ("Forms prepared", "AOC-4, MGT-7, ADT-1 and others prepared from the audited accounts"),
                ("Signing and filing", "you sign with your DSC; we file on the MCA V3 portal"),
                ("Records", "challans, SRNs and approved forms kept in your compliance folder"),
            ])),
        ],
        "faqs": [
            ("What is the penalty for late ROC filing?",
             "₹100 per day for each form filed late, with no upper limit. Missing filings for three consecutive years also disqualifies directors for five years and can lead to the company being struck off."),
            ("What are the annual ROC filings for a private limited company?",
             "Holding the AGM by 30 September, filing financial statements in AOC-4 within 30 days of the AGM, the annual return in MGT-7 or MGT-7A within 60 days, the auditor appointment in ADT-1 where applicable, director KYC, and DPT-3 and MSME-1 where relevant."),
            ("Does a company with no business still need to file ROC returns?",
             "Yes. A company must file its annual returns and audited accounts even with zero turnover, unless it has applied for dormant status or strike-off."),
            ("What are the annual filings for an LLP?",
             "Form 11 (annual return) by 30 May and Form 8 (statement of account and solvency) by 30 October, plus the LLP's income tax return."),
            ("How much does annual ROC compliance cost?",
             "Our annual ROC filing package costs ₹3,999 – ₹7,999 for most small private companies, excluding government filing fees. The statutory audit is quoted separately."),
        ],
        "offers": [
            {"name": "Annual ROC filing", "min": 3999, "max": 7999},
        ],
        "price_box": {"label": "Annual ROC filing", "value": "From ₹3,999",
                      "note": "AOC-4, MGT-7 and director KYC. Government filing fees extra."},
        "related": ["audit-services-hyderabad", "company-registration-hyderabad", "gst-registration-hyderabad"],
        "wa_text": "Hi, I need help with ROC compliance for my company.",
        "band_title": "Never pay a ₹100-a-day late fee again",
    },

    # ───────────────────────────────────────── Trademark ──
    {
        "slug": "trademark-registration-hyderabad",
        "short": "Trademark Registration",
        "name": "Trademark Registration in Hyderabad",
        "service_type": "Trademark search, filing and objection handling",
        "eyebrow": "Brand protection · Trademark",
        "h1": "Trademark Registration in Hyderabad",
        "title": "Trademark Registration in Hyderabad | M Avinash &amp; Associates",
        "meta": "Register your brand name or logo in Hyderabad. Trademark search, TM-A filing, objection replies and renewals. Government fee ₹4,500 per class for startups and MSMEs.",
        "answer": "M Avinash &amp; Associates helps businesses in Hyderabad register their brand names, logos and taglines with the Trade Marks Registry. We run a trademark search, file the application (Form TM-A) in the right class and reply to objections. You can use the ™ symbol as soon as the application is filed and ® once it is registered. The government fee is <strong>₹4,500 per class</strong> for individuals, startups and small enterprises (₹9,000 for others), and a registration lasts <strong>10 years</strong>.",
        "facts": [
            ("Govt. fee (per class)", "₹4,500 / ₹9,000"),
            ("Use ™", "From filing day"),
            ("Validity", "10 years, renewable"),
            ("Classes", "45 (34 goods, 11 services)"),
        ],
        "sections": [
            ("why", "Why register a trademark?", ul([
                "Exclusive right to use your brand name or logo for your goods or services across India",
                "Legal action against copycats for infringement — not just passing off",
                "Required by Amazon Brand Registry and many marketplaces and franchise partners",
                "A trademark is an asset — it can be licensed, sold or valued during fund-raising",
            ])),
            ("process", "Trademark registration process", steps([
                ("Search", "we search the trademark registry for identical and similar marks in your class"),
                ("Class selection", "we map your goods or services to the correct class(es) out of 45"),
                ("Filing (TM-A)", "application filed online with a user affidavit if you claim earlier use; you can start using ™"),
                ("Examination", "the Registry examines the application and may raise an objection"),
                ("Objection reply and hearing", "we draft the reply (due within 30 days) and represent you at the hearing if one is scheduled"),
                ("Publication", "the mark is advertised in the Trade Marks Journal for a 4-month opposition window"),
                ("Registration", "if unopposed, the registration certificate is issued and you can use ®"),
            ])),
            ("documents", "Documents required", ul([
                "Applicant's name, address and nationality (individual, firm or company)",
                "Logo in JPG format, if you are registering a logo",
                "List of goods or services you sell under the brand",
                "Date of first use, with evidence, if the brand is already in use",
                "Udyam (MSME) or DPIIT startup certificate to qualify for the lower government fee",
                "Signed authorisation (Form TM-48)",
            ], two=False)),
            ("fees", "Government fees and timeline", table(
                ["Item", "Amount / time"],
                [
                    ["Government fee — individual, startup or small enterprise", "₹4,500 per class (e-filing)"],
                    ["Government fee — all other applicants", "₹9,000 per class (e-filing)"],
                    ["Our professional fee", "Fixed quote after a free search"],
                    ["Examination report", "Usually within a few months of filing"],
                    ["Total time to registration", "About 6–18 months, depending on objections and opposition"],
                    ["Renewal", "Every 10 years"],
                ],
            )),
            ("copyright", "Copyright registration", p(
                "We also file copyright applications for software, website content, artwork, logos and publications with the Copyright Office. A logo can be protected both as a trademark and as an artistic work under copyright.",
            )),
        ],
        "faqs": [
            ("How much does trademark registration cost in India?",
             "The government fee is ₹4,500 per class for individuals, startups and small enterprises, and ₹9,000 per class for other applicants, when filed online. Our professional fee is quoted upfront after a free trademark search."),
            ("How long does trademark registration take?",
             "Typically 6–18 months. If the Registry raises no objection and nobody opposes the mark during the 4-month publication period, it moves faster. You can use the ™ symbol from the day you file."),
            ("When can I use the ® symbol?",
             "Only after the trademark is registered and you have the registration certificate. Using ® before registration is an offence. Use ™ while the application is pending."),
            ("How long is a trademark valid?",
             "10 years from the date of application. It can be renewed indefinitely for 10 years at a time."),
            ("What happens if my trademark application gets an objection?",
             "The Registry issues an examination report. A written reply must be filed within 30 days, explaining why the mark should be accepted. If the examiner isn't satisfied, a hearing is scheduled. We handle both."),
        ],
        "offers": [],
        "price_box": {"label": "Government fee", "value": "₹4,500 / class",
                      "note": "For individuals, startups and MSMEs (₹9,000 for others). Professional fee quoted after a free search."},
        "related": ["company-registration-hyderabad", "business-advisory-hyderabad", "gst-registration-hyderabad"],
        "wa_text": "Hi, I want to register a trademark.",
        "band_title": "Protect your brand before someone else does",
    },

    # ───────────────────────────────────────── Advisory ──
    {
        "slug": "business-advisory-hyderabad",
        "short": "Business Advisory &amp; Virtual CFO",
        "name": "Business Advisory and Virtual CFO Services in Hyderabad",
        "service_type": "Business advisory, virtual CFO, bookkeeping and payroll",
        "eyebrow": "Advisory · Virtual CFO",
        "h1": "Business Advisory &amp; Virtual CFO Services in Hyderabad",
        "title": "Virtual CFO &amp; Business Advisory, Hyderabad | M Avinash &amp; Associates",
        "meta": "Virtual CFO, bookkeeping, payroll, MSME and Startup India registration, project reports and funding support for startups and SMEs in Hyderabad. First session free.",
        "answer": "M Avinash &amp; Associates acts as the finance team for startups and SMEs in Hyderabad: monthly bookkeeping, payroll and statutory compliance, MIS reports, budgeting and virtual CFO support, plus MSME (Udyam) and Startup India registration and bank-loan paperwork. Bookkeeping starts at ₹3,000 a month, virtual CFO retainers at ₹25,000 a month, and the <strong>first advisory session is free</strong>.",
        "facts": [
            ("Bookkeeping", "From ₹3,000 / month"),
            ("Payroll", "From ₹2,500 / month"),
            ("Virtual CFO", "From ₹25,000 / month"),
            ("First session", "Free"),
        ],
        "sections": [
            ("services", "What we help with", table(
                ["Service", "What it covers", "Indicative fee"],
                [
                    ["Bookkeeping", "Monthly accounts in Tally or cloud software, bank reconciliation, ledgers ready for GST and audit", "₹3,000 – ₹8,000 / month"],
                    ["Payroll", "Salary processing, payslips, PF, ESI, professional tax and TDS on salary", "₹2,500 – ₹6,000 / month"],
                    ["Virtual CFO", "MIS and board reports, budgets, cash-flow forecasts, investor reporting and controls", "₹25,000 – ₹60,000 / month"],
                    ["Startup India (DPIIT) recognition", "Application and documents for DPIIT recognition and related tax benefits", "₹3,000 – ₹6,000"],
                    ["Corporate tax advisory", "Advance tax, MAT, deferred tax and tax-efficient structuring", "₹15,000 – ₹50,000"],
                    ["Due diligence", "Financial and tax due diligence for investments and acquisitions", "₹50,000 – ₹2,00,000"],
                ],
            )),
            ("startups", "For startups", ul([
                "Choosing the right structure — <a href=\"/company-registration-hyderabad\">Pvt Ltd, LLP or OPC</a> — and founder shareholding",
                "DPIIT Startup India recognition and eligibility for tax holidays",
                "Financial models, projections and investor-ready MIS",
                "ESOP pool planning and valuation coordination",
                "Fund-raising support: data rooms, due-diligence readiness, post-funding compliance",
            ])),
            ("msme", "For MSMEs and established businesses", join(
                ul([
                    "Udyam (MSME) registration — free on the government portal; we prepare and file it",
                    "Project reports and CMA data for bank term loans and working-capital limits",
                    "Cost control, pricing and margin analysis",
                    "Section 43B(h) — making sure payments to MSME suppliers within 45 days stay tax-deductible",
                    "Succession and restructuring advice for family businesses",
                ]),
                p("Under the revised limits from 1 April 2025, a business is <strong>micro</strong> with investment up to ₹2.5 crore and turnover up to ₹10 crore, <strong>small</strong> up to ₹25 crore and ₹100 crore, and <strong>medium</strong> up to ₹125 crore and ₹500 crore."),
            )),
            ("ngo", "For NGOs and trusts", p(
                "We support NGOs with Section 12A/12AB and 80G registration and renewals, CSR-1 registration for receiving CSR funds, annual audits and income tax returns (ITR-7), and FCRA-related accounting.",
            )),
            ("process", "How we work", steps([
                ("Free first session", "we understand your business, your numbers and what's worrying you"),
                ("Proposal", "a written scope with a fixed monthly or project fee"),
                ("Onboarding", "access to books, bank feeds and payroll data; a single point of contact assigned"),
                ("Monthly rhythm", "books closed, compliance filed and an MIS pack reviewed with you every month"),
            ])),
        ],
        "faqs": [
            ("What does a virtual CFO do for a small business?",
             "A virtual CFO gives you senior finance support part-time: monthly MIS and cash-flow reports, budgets, pricing and cost analysis, investor and bank reporting, and financial controls — without the cost of a full-time CFO."),
            ("How much do bookkeeping services cost in Hyderabad?",
             "Our monthly bookkeeping fees range from ₹3,000 to ₹8,000, depending on the number of transactions and whether GST and payroll are included."),
            ("Is MSME (Udyam) registration free?",
             "Yes. Udyam registration on the government portal is free and needs only Aadhaar and PAN. We prepare and file it as part of our advisory work."),
            ("What are the benefits of Startup India (DPIIT) recognition?",
             "Recognised startups can apply for a 3-year income tax holiday under Section 80-IAC (if they meet the conditions), self-certify under several labour and environmental laws, get rebates and fast-tracked examination on patent and trademark filings, and access government funding schemes."),
            ("Is the first consultation really free?",
             "Yes. The first advisory session is free and comes with no obligation."),
        ],
        "offers": [
            {"name": "Bookkeeping (monthly)", "min": 3000, "max": 8000},
            {"name": "Payroll processing (monthly)", "min": 2500, "max": 6000},
            {"name": "Virtual CFO (monthly)", "min": 25000, "max": 60000},
        ],
        "price_box": {"label": "First session", "value": "Free",
                      "note": "Bookkeeping from ₹3,000/month · Virtual CFO from ₹25,000/month."},
        "related": ["company-registration-hyderabad", "audit-services-hyderabad", "gst-registration-hyderabad"],
        "wa_text": "Hi, I'd like a free business advisory session.",
        "band_title": "A finance team for the price of a retainer",
    },
]


# ════════════════════════════════════════════════════════════════════
# Added 7 Dec 2026. Facts checked that day:
#  - EPF/ESI: Code on Social Security, 2020 in force from 21 Nov 2025;
#    EPF wage ceiling ₹25,000 from 17 Sep 2026 (S.O. 5109(E));
#    ESI wage ceiling ₹21,000 (₹25,000 for persons with disabilities).
#  - TDS: Income-tax Act, 2025 from 1 Apr 2026 — Forms 138/140/144/143
#    replace 24Q/26Q/27Q/27EQ; quarterly due dates unchanged.
#  - Notices for years up to AY 2026-27 continue under the 1961 Act (s. 536).
#  - DPIIT startup turnover limit ₹200 crore (Feb 2026 notification).
# No fee is shown where the firm's calculator has none.
# ════════════════════════════════════════════════════════════════════
_NEW = {"updated_iso": "2026-12-07", "published_iso": "2026-12-07", "updated_human": "7 December 2026"}

SERVICES += [
    # ───────────────────────────────────────── EPF & ESI ──
    {**_NEW,
        "slug": "epf-esi-registration-hyderabad",
        "short": "EPF &amp; ESI Compliance",
        "name": "EPF and ESI Registration and Returns in Hyderabad",
        "service_type": "EPF and ESI registration and monthly compliance",
        "eyebrow": "Payroll · PF · ESI",
        "h1": "EPF &amp; ESI Registration and Monthly Returns in Hyderabad",
        "title": "EPF &amp; ESI Registration in Hyderabad | M Avinash &amp; Associates",
        "meta": "PF and ESI registration for employers in Hyderabad, monthly ECR and ESI returns by the 15th, and help with inspections. Updated for the Social Security Code and the ₹25,000 EPF wage ceiling.",
        "answer": "M Avinash &amp; Associates registers employers in Hyderabad with the EPFO and ESIC and files their PF and ESI returns every month. PF becomes compulsory once you employ <strong>20 or more people</strong>, and ESI once you employ <strong>10 or more</strong>. Both contributions are due by the <strong>15th of the following month</strong>. Since 17 September 2026, the EPF wage ceiling is ₹25,000 a month.",
        "facts": [
            ("PF applies from", "20 employees"),
            ("ESI applies from", "10 employees"),
            ("Monthly due date", "15th"),
            ("EPF wage ceiling", "₹25,000 / month"),
        ],
        "sections": [
            ("when", "When are PF and ESI compulsory?", join(
                p("Both now come under the Code on Social Security, 2020, which replaced the old EPF and ESI Acts from 21 November 2025. The thresholds below count every person on your rolls, including contract staff in most cases."),
                table(
                    ["Scheme", "Compulsory once you have", "Who is covered", "Contribution"],
                    [
                        ["EPF (Provident Fund)", "20 or more employees", "Employees earning up to ₹25,000 a month must join; others may", "12% employee + 12% employer, on wages up to the ceiling"],
                        ["ESI (health insurance)", "10 or more employees", "Employees earning up to ₹21,000 a month (₹25,000 for persons with disabilities)", "0.75% employee + 3.25% employer, on gross wages"],
                    ],
                    note="Employers below the threshold can still register voluntarily, which many do to attract staff.",
                ),
            )),
            ("ceiling", "What changed in 2025–26", ul([
                "<strong>Social Security Code in force from 21 November 2025.</strong> PF and ESI now run under one law, with a wider definition of “wages”: allowances above 50% of pay are added back when contributions are worked out.",
                "<strong>EPF wage ceiling raised to ₹25,000 a month from 17 September 2026</strong> (earlier ₹15,000). More employees now must join PF, and contributions for those earning above ₹15,000 go up.",
                "<strong>ESI wage ceiling stays at ₹21,000</strong>, re-notified under the Code.",
            ])),
            ("monthly", "Monthly and yearly compliance we handle", table(
                ["Task", "When"],
                [
                    ["PF challan and ECR (electronic challan-cum-return)", "By the 15th of the following month"],
                    ["ESI contribution and monthly return", "By the 15th of the following month"],
                    ["Registering new joiners (UAN, ESI IP number) and exits", "As staff join or leave"],
                    ["KYC, transfers and withdrawal claims for employees", "As needed"],
                    ["Inspection notices, damages and interest assessments", "As they arise"],
                ],
            )),
            ("late", "What happens if you pay late?", join(
                ul([
                    "<strong>Interest at 12% a year</strong> on late PF deposits, plus <strong>damages</strong> that rise with the length of the delay",
                    "Interest and damages on late ESI contributions as well",
                    "Employees cannot claim their PF or ESI benefits until the deposits are in",
                ]),
                callout("<strong>Behind on PF or ESI?</strong> We work out what is due, file the pending returns and help you respond to any notice before the amounts grow."),
            )),
            ("process", "How we set you up", steps([
                ("Check", "we confirm whether PF and ESI apply to you and from which date"),
                ("Register", "employer registration on the EPFO and ESIC portals, with your PAN, incorporation and address documents"),
                ("Onboard staff", "UAN and ESI numbers for every eligible employee"),
                ("File monthly", "challans and returns by the 15th, worked out from your payroll"),
                ("Stay compliant", "joiners, exits, claims and notices handled through the year"),
            ])),
        ],
        "faqs": [
            ("Is PF registration compulsory for 10 employees?",
             "No. PF is compulsory from 20 employees. ESI, however, is compulsory from 10 employees. A smaller employer can still register for PF voluntarily."),
            ("What is the EPF wage ceiling in 2026?",
             "₹25,000 a month from 17 September 2026, raised from ₹15,000 under the Code on Social Security, 2020. Employees earning up to that amount must be covered."),
            ("What is the due date for PF and ESI payments?",
             "The 15th of the following month for both. Late payment attracts interest and damages."),
            ("What are the ESI contribution rates?",
             "The employee pays 0.75% and the employer 3.25% of gross wages, for employees earning up to ₹21,000 a month."),
            ("Do you handle PF and ESI as part of payroll?",
             "Yes. PF and ESI are included in our payroll package from ₹2,500 a month, or we can handle them on their own."),
        ],
        "price_box": {"label": "PF &amp; ESI compliance", "value": "Free first review",
                      "note": "Included in our payroll package from ₹2,500/month, or quoted on its own after a free review."},
        "related": ["business-advisory-hyderabad", "tds-return-filing-hyderabad", "company-registration-hyderabad"],
        "wa_text": "Hi, I need help with PF and ESI registration for my business.",
        "band_title": "PF and ESI filed on time, every month",
    },

    # ───────────────────────────────────────── TDS returns ──
    {**_NEW,
        "slug": "tds-return-filing-hyderabad",
        "short": "TDS Return Filing",
        "name": "TDS Return Filing in Hyderabad",
        "service_type": "TDS and TCS return filing",
        "eyebrow": "TDS · TCS · Form 16",
        "h1": "TDS Return Filing in Hyderabad",
        "title": "TDS Return Filing in Hyderabad | M Avinash &amp; Associates",
        "meta": "Quarterly TDS and TCS returns for businesses in Hyderabad, now in Forms 138, 140 and 144 under the Income-tax Act, 2025. TDS certificates, corrections and default notices handled by CAs.",
        "answer": "M Avinash &amp; Associates files quarterly TDS and TCS returns for businesses in Hyderabad, issues TDS certificates to employees and vendors, and fixes defaults shown on TRACES. From April 2026 the returns use new form numbers: <strong>Form 138</strong> (salary, formerly 24Q), <strong>Form 140</strong> (other payments to residents, formerly 26Q) and <strong>Form 144</strong> (payments to non-residents, formerly 27Q). They are due by <strong>31 July, 31 October, 31 January and 31 May</strong>.",
        "facts": [
            ("Salary TDS return", "Form 138"),
            ("Other residents", "Form 140"),
            ("Deposit TDS by", "7th of next month"),
            ("Late filing fee", "₹200 / day"),
        ],
        "sections": [
            ("forms", "Which TDS return do you file?", table(
                ["Payment", "Form from April 2026", "Earlier form"],
                [
                    ["Salary to employees", "Form 138", "24Q"],
                    ["Rent, contractors, professional fees, interest and other payments to residents", "Form 140", "26Q"],
                    ["Payments to non-residents", "Form 144", "27Q"],
                    ["Tax collected at source (TCS)", "Form 143", "27EQ"],
                ],
                note="Returns for periods up to 31 March 2026 are still filed in the old forms under the Income-tax Act, 1961.",
            )),
            ("dates", "TDS due dates for tax year 2026-27", table(
                ["Quarter", "Return due"],
                [
                    ["April – June 2026", "31 July 2026"],
                    ["July – September 2026", "31 October 2026"],
                    ["October – December 2026", "31 January 2027"],
                    ["January – March 2027", "31 May 2027"],
                ],
                note="Tax deducted in a month must be deposited by the 7th of the next month; tax deducted in March by 30 April.",
            )),
            ("late", "What happens if you file late or get it wrong?", ul([
                "<strong>Late fee of ₹200 a day</strong> until the return is filed, up to the amount of TDS",
                "<strong>Interest</strong> on TDS deducted late or deposited late",
                "A <strong>penalty from ₹10,000 to ₹1 lakh</strong> if the return is not filed or is incorrect",
                "Your employees and vendors cannot see the credit in their Form 26AS / AIS, which leads to complaints and mismatches",
            ])),
            ("process", "How we handle your TDS", steps([
                ("Monthly", "we work out TDS on salaries and payments and tell you what to deposit by the 7th"),
                ("Quarterly", "we prepare and file the TDS return from your challans and payment data"),
                ("Certificates", "salary and non-salary TDS certificates downloaded from TRACES and shared"),
                ("Defaults", "short deduction, late payment and PAN errors shown on TRACES corrected"),
                ("Notices", "replies to TDS default notices and demand letters"),
            ])),
        ],
        "faqs": [
            ("What replaced Form 24Q and 26Q?",
             "From April 2026, under the Income-tax Act, 2025, salary TDS is reported in Form 138 (formerly 24Q) and other payments to residents in Form 140 (formerly 26Q). Payments to non-residents use Form 144 (formerly 27Q)."),
            ("What is the due date for TDS returns?",
             "31 July, 31 October and 31 January for the first three quarters, and 31 May for January–March."),
            ("What is the late fee for TDS returns?",
             "₹200 a day until the return is filed, capped at the total TDS for that quarter. A penalty of ₹10,000 to ₹1 lakh can also apply."),
            ("When must TDS be deposited?",
             "By the 7th of the month after it is deducted. Tax deducted in March can be deposited until 30 April."),
            ("Can you correct an old TDS return?",
             "Yes. We file correction returns to fix PAN errors, challan mismatches and short deductions shown on TRACES."),
        ],
        "price_box": {"label": "TDS returns", "value": "Free first review",
                      "note": "Fee depends on the number of employees and vendors. Quoted upfront after a free review."},
        "related": ["epf-esi-registration-hyderabad", "income-tax-notice-reply-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I need help filing TDS returns for my business.",
        "band_title": "No more ₹200-a-day TDS late fees",
    },

    # ───────────────────────────────────── Income tax notices ──
    {**_NEW,
        "slug": "income-tax-notice-reply-hyderabad",
        "short": "Income Tax Notice Reply",
        "name": "Income Tax Notice Reply in Hyderabad",
        "service_type": "Income tax notice reply and assessment support",
        "eyebrow": "Notices · Assessments · Appeals",
        "h1": "Got an Income Tax Notice? CA Help in Hyderabad",
        "title": "Income Tax Notice Reply in Hyderabad | M Avinash &amp; Associates",
        "meta": "Received an income tax notice? Chartered Accountants in Punjagutta, Hyderabad read it, explain it and file the reply on time: defective return, mismatch, scrutiny, reassessment and demand notices.",
        "answer": "M Avinash &amp; Associates reads your income tax notice, explains what the department is asking, and prepares and files the reply on the e-filing portal before the deadline. Most notices are routine: a mismatch with AIS or Form 26AS, a defective return, or a demand from an earlier year. <strong>Do not ignore one</strong> — many give only 15 to 30 days to respond. Notice replies start at ₹3,000.",
        "facts": [
            ("Typical reply time", "15–30 days"),
            ("Fee from", "₹3,000"),
            ("Our turnaround", "3–7 days"),
            ("Filed", "Online, on the e-filing portal"),
        ],
        "sections": [
            ("types", "Common income tax notices", table(
                ["Notice (1961 Act section)", "What it means", "Usual time to reply"],
                [
                    ["Intimation, 143(1)", "The department processed your return; it may show an adjustment or a demand", "30 days if an adjustment is proposed"],
                    ["Defective return, 139(9)", "Your return has an error and will be treated as invalid unless corrected", "15 days"],
                    ["Refund adjustment, 245", "The department wants to set a refund against an old demand", "30 days"],
                    ["Inquiry, 142(1)", "The officer wants documents or a return", "As stated in the notice"],
                    ["Scrutiny, 143(2)", "Your return has been selected for detailed assessment", "As stated in the notice"],
                    ["Reassessment, 148A / 148", "The department believes income escaped tax in an earlier year", "As stated; often 7–30 days"],
                ],
                note="Notices for years up to assessment year 2026-27 continue under the Income-tax Act, 1961. Proceedings for later years use the Income-tax Act, 2025, where reassessment is section 280.",
            )),
            ("why", "Why people get notices", ul([
                "Income in AIS or Form 26AS (interest, dividends, share sales, property) missing from the return",
                "High-value transactions: large cash deposits, property purchases, credit card spending",
                "Deductions or HRA claims without proof",
                "Return filed late, under the wrong form, or not filed at all",
                "Mismatches between TDS claimed and TDS shown on Form 26AS",
            ])),
            ("process", "How we handle your notice", steps([
                ("Send it to us", "forward the notice or your e-filing login details on WhatsApp"),
                ("We explain it", "what is being asked, the deadline, and the tax at stake, usually the same day"),
                ("Reply prepared", "we gather documents and draft the response or a revised return"),
                ("Filed online", "submitted on the e-filing portal before the deadline, with the acknowledgement shared"),
                ("Follow-up", "hearings, rectification requests and appeals if the order goes against you"),
            ])),
        ],
        "faqs": [
            ("What should I do if I get an income tax notice?",
             "Check the deadline first, then have a CA read it. Most notices are about a mismatch or a missing detail and can be resolved with a clear reply and the right documents. Ignoring one can lead to a penalty or a best-judgment assessment."),
            ("How long do I have to reply to an income tax notice?",
             "It depends on the notice: 15 days for a defective return notice, 30 days for a proposed adjustment or refund set-off, and the date stated in the notice for scrutiny and reassessment."),
            ("How much do you charge for an income tax notice reply?",
             "Our fee for a notice reply or assessment help is ₹3,000 – ₹8,000, depending on the notice. Scrutiny and appeals are quoted after we read the notice."),
            ("Do I need to visit the tax office?",
             "Rarely. Almost all notices are now handled online through the e-filing portal, including faceless assessments and hearings."),
            ("Is a 143(1) intimation a notice to worry about?",
             "Not usually. It is sent after your return is processed. It needs action only if it shows a demand or an adjustment you disagree with."),
        ],
        "offers": [
            {"name": "Income tax notice reply", "min": 3000, "max": 8000},
        ],
        "price_box": {"label": "Notice reply", "value": "From ₹3,000",
                      "note": "₹3,000–₹8,000 for most notices. Scrutiny and appeals quoted after we read the notice."},
        "related": ["itr-filing-hyderabad", "tds-return-filing-hyderabad", "nri-taxation-services"],
        "wa_text": "Hi, I received an income tax notice and need help.",
        "band_title": "Send us the notice — we'll tell you what it means today",
    },

    # ─────────────────────────────────── MSME / Startup India ──
    {**_NEW,
        "slug": "msme-udyam-startup-india-registration",
        "short": "MSME &amp; Startup India",
        "name": "MSME (Udyam) and Startup India Registration",
        "service_type": "Udyam MSME registration and DPIIT Startup India recognition",
        "eyebrow": "Udyam · DPIIT · Startup India",
        "h1": "MSME (Udyam) &amp; Startup India Registration in Hyderabad",
        "title": "Udyam MSME &amp; Startup India Registration | M Avinash &amp; Associates",
        "meta": "Udyam (MSME) registration and DPIIT Startup India recognition for businesses in Hyderabad. 2025 MSME limits, the ₹200 crore startup turnover limit, and the benefits you can claim.",
        "answer": "M Avinash &amp; Associates registers businesses in Hyderabad as MSMEs on the Udyam portal and applies for DPIIT Startup India recognition. <strong>Udyam registration is free</strong> on the government portal and needs only Aadhaar and PAN. Since April 2025, a business is an MSME with investment up to ₹125 crore and turnover up to ₹500 crore. Startup India recognition is open to companies, LLPs and registered partnerships up to 10 years old with turnover up to <strong>₹200 crore</strong>.",
        "facts": [
            ("Udyam govt fee", "Nil"),
            ("MSME turnover limit", "₹500 crore"),
            ("Startup turnover limit", "₹200 crore"),
            ("DPIIT fee from", "₹3,000"),
        ],
        "sections": [
            ("limits", "Are you a micro, small or medium enterprise?", table(
                ["Category", "Investment in plant or equipment", "Annual turnover"],
                [
                    ["Micro", "Up to ₹2.5 crore", "Up to ₹10 crore"],
                    ["Small", "Up to ₹25 crore", "Up to ₹100 crore"],
                    ["Medium", "Up to ₹125 crore", "Up to ₹500 crore"],
                ],
                note="Limits in force from 1 April 2025. A business must meet both tests for a category.",
            )),
            ("udyam", "Why get Udyam registration", ul([
                "<strong>Faster payments:</strong> buyers must pay micro and small suppliers within 45 days, or they lose the income tax deduction for that payment",
                "Priority-sector bank loans and collateral-free loans under the CGTMSE scheme",
                "Delayed-payment complaints through the MSME Samadhaan portal",
                "Concessions in government tenders, and eligibility for state and central subsidy schemes",
            ])),
            ("startup", "Startup India (DPIIT) recognition", join(
                ul([
                    "<strong>Who qualifies:</strong> a private limited company, LLP or registered partnership firm, up to 10 years from incorporation, with turnover up to ₹200 crore in every year, working on innovation or a scalable business model",
                    "<strong>Deep-tech startups</strong> get up to 20 years and ₹300 crore",
                    "<strong>Benefits:</strong> self-certification under several labour and environment laws, rebates on patent and trademark fees, faster patent examination, and access to government startup funds",
                    "<strong>Tax holiday:</strong> recognised companies and LLPs can separately apply for the income tax exemption on profits, which needs its own certificate",
                ]),
                callout("Recognition takes a short pitch about what makes the business innovative. We draft it with you, along with the incorporation and business documents DPIIT asks for."),
            )),
            ("process", "How it works", steps([
                ("Eligibility check", "we confirm your MSME category and Startup India eligibility"),
                ("Udyam", "registration on the Udyam portal with your Aadhaar and PAN; the certificate is issued online"),
                ("DPIIT application", "pitch, website or product details, and incorporation documents filed on the Startup India portal"),
                ("Follow-up", "queries answered until the recognition certificate is issued"),
            ])),
        ],
        "faqs": [
            ("Is Udyam registration free?",
             "Yes. The government charges nothing for Udyam registration on udyamregistration.gov.in. Beware of websites that charge for it while looking like the official portal."),
            ("What are the MSME limits in 2026?",
             "From 1 April 2025: micro up to ₹2.5 crore investment and ₹10 crore turnover, small up to ₹25 crore and ₹100 crore, medium up to ₹125 crore and ₹500 crore."),
            ("What is the turnover limit for Startup India recognition?",
             "₹200 crore in every financial year since incorporation, raised from ₹100 crore in February 2026. Deep-tech startups can go up to ₹300 crore."),
            ("Can a proprietorship get Startup India recognition?",
             "No. Only private limited companies, LLPs and registered partnership firms qualify. A proprietorship can still get Udyam registration."),
            ("How much do you charge?",
             "Startup India (DPIIT) recognition costs ₹3,000 – ₹6,000. Udyam registration is often done free alongside our other services; otherwise it is quoted upfront."),
        ],
        "offers": [
            {"name": "Startup India (DPIIT) recognition", "min": 3000, "max": 6000},
        ],
        "price_box": {"label": "Startup India", "value": "From ₹3,000",
                      "note": "DPIIT recognition ₹3,000–₹6,000. Udyam registration has no government fee."},
        "related": ["company-registration-hyderabad", "partnership-proprietorship-registration-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I need help with Udyam / Startup India registration.",
        "band_title": "Get the benefits your business is entitled to",
    },

    # ──────────────────────────── Proprietorship & partnership ──
    {**_NEW,
        "slug": "partnership-proprietorship-registration-hyderabad",
        "short": "Proprietorship &amp; Partnership",
        "name": "Proprietorship and Partnership Firm Registration in Hyderabad",
        "service_type": "Sole proprietorship setup and partnership firm registration",
        "eyebrow": "Proprietorship · Partnership",
        "h1": "Proprietorship &amp; Partnership Firm Registration in Hyderabad",
        "title": "Partnership Firm &amp; Proprietorship Registration in Hyderabad | M Avinash &amp; Associates",
        "meta": "Start a sole proprietorship or partnership firm in Hyderabad: partnership deed, PAN, registration with the Registrar of Firms, Telangana, GST, Udyam and shop licence, handled by Chartered Accountants.",
        "answer": "M Avinash &amp; Associates sets up sole proprietorships and partnership firms in Hyderabad. A <strong>proprietorship</strong> needs no single registration: it is established through GST, Udyam and the Telangana shop and establishment registration, and a bank account in the business name. A <strong>partnership firm</strong> needs a partnership deed, its own PAN and, ideally, registration with the Registrar of Firms, Telangana. An unregistered firm cannot sue to recover money from customers.",
        "facts": [
            ("Partners", "2 or more"),
            ("Deed", "On stamp paper"),
            ("Registered with", "Registrar of Firms, Telangana"),
            ("Owner liability", "Unlimited"),
        ],
        "sections": [
            ("compare", "Proprietorship, partnership or company?", table(
                ["", "Proprietorship", "Partnership firm", "LLP / Pvt Ltd"],
                [
                    ["Owners", "One person", "2 or more partners", "2 or more"],
                    ["Liability", "Unlimited, personal", "Unlimited, joint", "Limited"],
                    ["Setup time", "A few days", "About 1–2 weeks", "1–2 weeks"],
                    ["Annual compliance", "Lowest", "Low", "Higher (MCA filings)"],
                    ["Raising investment", "Not possible", "Difficult", "Possible"],
                ],
                note="For a growing business with outside investors, see our <a href=\"/company-registration-hyderabad\">company and LLP registration</a> service.",
            )),
            ("prop", "Setting up a proprietorship", ul([
                "PAN and Aadhaar of the owner; the business uses the owner's PAN",
                "<strong>GST registration</strong> if turnover will cross ₹20 lakh in Telangana, or if you sell online or across states",
                "<strong>Udyam (MSME) registration</strong>, free, for loans and faster payments from buyers",
                "<strong>Shop and establishment registration</strong> with the Telangana Labour Department for your premises",
                "A current account in the business name, opened using these registrations",
            ])),
            ("part", "Registering a partnership firm", steps([
                ("Partnership deed", "drafted with capital, profit share, duties and exit terms, and signed on stamp paper"),
                ("PAN and TAN", "the firm gets its own PAN, and TAN if it will deduct TDS"),
                ("Registrar of Firms", "registration with the Registrar of Firms, Telangana, with the deed and partners' documents"),
                ("Other registrations", "GST, Udyam and shop licence as needed, then a current account"),
                ("Taxes", "the firm files its own ITR; partners' share of profit is tax-free in their hands"),
            ])),
            ("why", "Why register a partnership firm", ul([
                "An unregistered firm cannot file a court case to recover dues from customers or third parties",
                "Partners in an unregistered firm cannot sue the firm or each other to enforce the deed",
                "Banks and large customers usually ask for the registration certificate",
            ])),
        ],
        "faqs": [
            ("Is partnership firm registration compulsory in Telangana?",
             "It is optional, but an unregistered firm cannot sue third parties to enforce contracts or recover money, so most firms register with the Registrar of Firms."),
            ("How do I register a sole proprietorship in Hyderabad?",
             "There is no single registration. A proprietorship is set up through GST (if required), Udyam registration, the Telangana shop and establishment registration, and a current account in the business name."),
            ("How is a partnership firm taxed?",
             "The firm pays income tax at 30% plus surcharge and cess on its profit. Partners' share of profit is exempt in their hands, while salary and interest paid to partners within the limits are deductible for the firm and taxable for the partners."),
            ("Should I choose a partnership or an LLP?",
             "An LLP gives the partners limited liability and has a separate legal identity, at the cost of annual MCA filings. A partnership is simpler but the partners are personally liable for the firm's debts."),
            ("How much does it cost?",
             "Our fee depends on the registrations you need. We quote it upfront after a free consultation; stamp duty and government fees are extra."),
        ],
        "price_box": {"label": "Firm setup", "value": "Free consultation",
                      "note": "Fee quoted upfront for the registrations you need. Stamp duty and government fees extra."},
        "related": ["company-registration-hyderabad", "msme-udyam-startup-india-registration", "gst-registration-hyderabad"],
        "wa_text": "Hi, I want to start a proprietorship / partnership firm.",
        "band_title": "Start your business the right way",
    },

    # ───────────────────────────────────────── GST returns ──
    {**_NEW,
        "slug": "gst-return-filing-hyderabad",
        "short": "GST Return Filing",
        "name": "GST Return Filing in Hyderabad",
        "service_type": "Monthly and quarterly GST return filing",
        "eyebrow": "GSTR-1 · GSTR-3B · GSTR-9",
        "h1": "GST Return Filing in Hyderabad",
        "title": "GST Return Filing in Hyderabad | M Avinash &amp; Associates",
        "meta": "Monthly and quarterly GST return filing in Hyderabad: GSTR-1, GSTR-3B, IMS, ITC reconciliation and GSTR-9 annual returns, from ₹1,500 a month. Telangana due dates explained.",
        "answer": "M Avinash &amp; Associates files GST returns for businesses in Hyderabad every month or quarter, reconciles input tax credit with GSTR-2B and the Invoice Management System, and files annual GSTR-9 returns. Monthly filers in Telangana file <strong>GSTR-1 by the 11th</strong> and <strong>GSTR-3B by the 20th</strong>; quarterly (QRMP) filers file GSTR-3B by the <strong>22nd</strong> of the month after the quarter. Our return filing starts at ₹1,500 a month.",
        "facts": [
            ("GSTR-1 (monthly)", "11th"),
            ("GSTR-3B (monthly)", "20th"),
            ("GSTR-3B (QRMP, Telangana)", "22nd"),
            ("Fee from", "₹1,500 / month"),
        ],
        "sections": [
            ("dates", "GST return due dates for Telangana businesses", table(
                ["Return", "Who files", "Due date"],
                [
                    ["GSTR-1", "Monthly filers (sales details)", "11th of the next month"],
                    ["GSTR-1 / IFF", "Quarterly (QRMP) filers", "13th of the month after the quarter; IFF optional for the first two months"],
                    ["GSTR-3B", "Monthly filers (summary + tax payment)", "20th of the next month"],
                    ["GSTR-3B", "Quarterly (QRMP) filers in Telangana", "22nd of the month after the quarter"],
                    ["PMT-06", "QRMP filers, tax for the first two months", "25th of the next month"],
                    ["CMP-08 / GSTR-4", "Composition dealers", "18th after each quarter / 30 April yearly"],
                    ["GSTR-9", "Annual return", "31 December after the year ends (optional below ₹2 crore turnover)"],
                    ["GSTR-9C", "Reconciliation statement", "With GSTR-9 above ₹5 crore turnover"],
                ],
            )),
            ("changes", "Recent changes that affect your returns", ul([
                "<strong>Locked GSTR-3B:</strong> tax liability auto-filled from GSTR-1 can no longer be edited in GSTR-3B. Mistakes must be corrected in GSTR-1 or GSTR-1A before you file.",
                "<strong>Invoice Management System (IMS):</strong> you accept, reject or keep pending each supplier invoice before it reaches your GSTR-2B.",
                "<strong>Three-year limit:</strong> a return not filed within three years of its due date can no longer be filed at all.",
                "<strong>New GST rates:</strong> most goods and services moved to 5% or 18% from 22 September 2025, so check your invoices and price lists.",
            ])),
            ("late", "What happens if you file late?", ul([
                "Late fee of <strong>₹50 a day</strong> (₹20 a day for nil returns) for GSTR-3B and GSTR-1, subject to caps",
                "<strong>18% annual interest</strong> on tax paid late",
                "Your buyers cannot claim input tax credit until your GSTR-1 is filed, which can cost you customers",
                "Missing returns for long periods can lead to cancellation of your GST registration",
            ])),
            ("process", "How our monthly GST service works", steps([
                ("Send invoices", "share sales and purchase data by the 5th, from Tally, Excel or photos"),
                ("Reconcile", "we match purchases with GSTR-2B and act on invoices in IMS"),
                ("GSTR-1", "filed by the 11th so your buyers get their credit"),
                ("GSTR-3B", "tax worked out and filed by the 20th, with the challan sent to you"),
                ("Year end", "GSTR-9 and GSTR-9C prepared from the year's returns and books"),
            ])),
        ],
        "faqs": [
            ("What is the due date for GSTR-3B in Telangana?",
             "The 20th of the following month for monthly filers. Quarterly (QRMP) filers registered in Telangana file by the 22nd of the month after the quarter."),
            ("What is the late fee for GST returns?",
             "₹50 a day (₹20 a day for nil returns) for GSTR-3B and GSTR-1, subject to caps, plus 18% annual interest on tax paid late."),
            ("Can I still file an old GST return?",
             "Only within three years of its due date. After that the GST portal blocks the filing, so pending returns should be cleared quickly."),
            ("Can I change the tax liability in GSTR-3B?",
             "Not the auto-filled liability from GSTR-1. Correct the sales figures in GSTR-1 or GSTR-1A first, then file GSTR-3B."),
            ("How much does monthly GST return filing cost?",
             "₹1,500 – ₹4,000 a month for GSTR-1, GSTR-3B and reconciliation, depending on the number of invoices."),
        ],
        "offers": [
            {"name": "Monthly GST returns (GSTR-1 + 3B + reconciliation)", "min": 1500, "max": 4000},
        ],
        "price_box": {"label": "GST returns", "value": "From ₹1,500/month",
                      "note": "GSTR-1, GSTR-3B and ITC reconciliation. Annual return quoted separately."},
        "related": ["gst-registration-hyderabad", "tds-return-filing-hyderabad", "business-advisory-hyderabad"],
        "wa_text": "Hi, I need help filing my GST returns.",
        "band_title": "GST returns filed before the due date, every month",
    },
]
