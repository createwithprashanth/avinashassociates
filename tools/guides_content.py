"""
Content for /guides. Strings are trusted HTML fragments (write &amp; for &).
Run tools/build_guides.py after editing, and bump "modified" on any change.

Figures in the regime guide come from js/tax-engine.js (FY 2026-27 rates).
"""
from services_content import ul, steps, table, p, callout, join

INCOMETAX = "https://www.incometax.gov.in/iec/foportal/"
GSTN = "https://www.gst.gov.in/"
MCA = "https://www.mca.gov.in/"
RBI = "https://www.rbi.org.in/"
BUDGET = "https://www.indiabudget.gov.in/"
ITR_HELP = "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-returns"

GUIDES = [
    # ─────────────────────────────────────────── Advance tax ──
    {
        "slug": "advance-tax-due-date-december-2026",
        "short": "Advance tax: 15 December 2026",
        "eyebrow": "Income tax · Deadlines",
        "h1": "Advance Tax Due 15 December 2026: How Much to Pay and How to Pay It",
        "title": "Advance Tax Due Date 15 December 2026 — 75% Instalment, Interest &amp; How to Pay | M Avinash &amp; Associates",
        "meta": "The third advance tax instalment for tax year 2026-27 is due on Tuesday 15 December 2026: 75% of the year's tax. Who must pay, how to work it out, interest on shortfalls and how to pay online.",
        "answer": "The third advance tax instalment for tax year 2026-27 is due on <strong>Tuesday, 15 December 2026</strong>. By then you must have paid <strong>75% of your estimated tax for the year</strong>, after TDS. Advance tax applies if your tax after TDS is <strong>₹10,000 or more</strong>. A shortfall costs <strong>1% a month for three months</strong> on the amount short. The rules now sit in sections 403–408 of the Income-tax Act, 2025, but the dates, rates and interest are unchanged.",
        "takeaways": [
            "Due <strong>15 December 2026</strong>: 75% of the year's tax, counting what you paid in June and September.",
            "Only if your tax after TDS is <strong>₹10,000 or more</strong> for the year.",
            "Shortfall interest: <strong>1% a month for 3 months</strong> (section 425, formerly 234C).",
            "Resident senior citizens (60+) with no business or professional income don't pay advance tax.",
            "Presumptive-scheme businesses and professionals pay it all by <strong>15 March 2027</strong>.",
            "When paying online, choose <strong>Tax Year 2026-27</strong>, not an assessment year.",
        ],
        "sections": [
            ("dates", "Advance tax due dates for tax year 2026-27", table(
                ["Due date", "Pay at least (cumulative)"],
                [
                    ["15 June 2026", "15% of the year's tax"],
                    ["15 September 2026", "45%"],
                    ["<strong>15 December 2026</strong>", "<strong>75%</strong>"],
                    ["15 March 2027", "100%"],
                ],
                "Tax year 2026-27 = income earned from 1 April 2026 to 31 March 2027 (what used to be called FY 2026-27). Instalments are set by section 408 of the Income-tax Act, 2025.",
            )),
            ("who", "Who has to pay advance tax?", join(
                p("Anyone whose tax for the year, after subtracting TDS and TCS, is <strong>₹10,000 or more</strong> (section 404). In practice that usually means:"),
                ul([
                    "<strong>Business owners, freelancers and professionals</strong> — no employer deducts tax for them.",
                    "<strong>Salaried people with other income</strong> — rent, fixed-deposit interest, capital gains from shares or property, or foreign income, where TDS doesn't cover the full tax.",
                    "<strong>NRIs</strong> with Indian rent or capital gains not fully covered by TDS.",
                ]),
                p("<strong>Who doesn't:</strong> a resident senior citizen (60 or older at any time during the year) with no business or professional income is exempt (section 403). People whose only income is salary usually don't need to pay, because the employer's TDS covers it."),
            )),
            ("how-much", "How to work out the December instalment", join(
                steps([
                    ("Estimate your income for the full year", "salary, business profit, rent, interest, capital gains — up to 31 March 2027"),
                    ("Work out the tax on it", "under the regime you'll choose; our <a href=\"/tax-calculator\">free tax calculator</a> compares both"),
                    ("Subtract TDS and TCS", "from Form 26AS / AIS, plus what your employer will still deduct this year"),
                    ("Take 75% of the result", "then subtract what you paid on 15 June and 15 September"),
                    ("Pay the balance by 15 December", "online, as below"),
                ]),
                callout("<strong>Example.</strong> A Hyderabad freelancer expects tax of ₹1,20,000 for the year, with ₹20,000 already deducted as TDS. Advance tax = ₹1,00,000. By 15 December she must have paid ₹75,000. She paid ₹45,000 by September, so she pays <strong>₹30,000</strong> now."),
            )),
            ("interest", "What if you pay late or too little?", join(
                table(
                    ["Interest", "When it applies", "Rate"],
                    [
                        ["Section 425 (formerly 234C)", "You paid less than 75% by 15 December", "1% a month for 3 months on the shortfall"],
                        ["Section 424 (formerly 234B)", "Total advance tax paid by 31 March is under 90% of your final tax", "1% a month from 1 April until you pay"],
                    ],
                    "Shortfalls are rounded down to the nearest ₹100, and part of a month counts as a full month.",
                ),
                p("Using the example above: if the freelancer pays nothing in December, the ₹30,000 shortfall costs <strong>₹900</strong> (₹30,000 × 1% × 3). Paying a few days late still costs the full three months, so if you're short, pay as soon as you can — and certainly before 15 March."),
                p("<strong>Exception:</strong> no section 425 interest arises on capital gains, lottery winnings, dividends, or income from a business or profession started during the year, provided you pay the tax on it in the instalments left after the income arose (or by 31 March if none are left)."),
            )),
            ("pay", "How to pay advance tax online", steps([
                ("Open e-Pay Tax", "on the <a href=\"https://www.incometax.gov.in/iec/foportal/\" rel=\"noopener\" target=\"_blank\">income tax e-filing portal</a> — you can pay with or without logging in, using your PAN and mobile number"),
                ("Choose Income Tax", "and select <strong>Tax Year 2026-27</strong> and type of payment <strong>Advance Tax</strong>"),
                ("Enter the amount", "split into tax, surcharge and cess if you know it, or all under tax"),
                ("Pay", "by net banking, debit card, UPI or NEFT/RTGS, or at an authorised bank's counter"),
                ("Save the challan", "keep the receipt; the payment shows in your AIS / Form 26AS within a few days and is claimed in next year's return"),
            ])),
            ("presumptive", "Presumptive-scheme businesses and professionals", p(
                "If you declare income under the presumptive scheme — now section 58 of the Income-tax Act, 2025, formerly 44AD (small businesses) and 44ADA (professionals) — you don't need to pay in December. You pay the whole year's advance tax in one go by <strong>15 March 2027</strong>. Miss that and interest is 1% for one month on the shortfall.",
            )),
        ],
        "faqs": [
            ("What is the advance tax due date in December 2026?",
             "15 December 2026, a Tuesday. By then you must have paid 75% of your estimated tax for tax year 2026-27, including the June and September instalments."),
            ("Do salaried employees have to pay advance tax?",
             "Only if their tax after TDS is ₹10,000 or more — usually because of rent, interest or capital gains on top of salary. Alternatively, you can declare the other income to your employer so they deduct more TDS."),
            ("What is the interest if I miss the 15 December instalment?",
             "1% a month for three months on the shortfall under section 425 (formerly 234C) — effectively 3%. Paying late in December doesn't reduce it, but paying before 31 March avoids the larger section 424 interest."),
            ("Do senior citizens have to pay advance tax?",
             "Not if they are resident, aged 60 or more at any time in the year, and have no income from business or profession."),
            ("Which year do I select when paying advance tax now?",
             "Select Tax Year 2026-27 for income earned from April 2026 to March 2027. Under the Income-tax Act, 2025 the portal uses tax year, not assessment year, for this period."),
            ("Did the Income-tax Act, 2025 change advance tax?",
             "No. The Income Tax Department says there are no policy changes: the dates, the ₹10,000 threshold and the interest rates are the same. Only the section numbers changed (208 became 404, 211 became 408, 234B and 234C became 424 and 425)."),
        ],
        "sources": [
            ("Income Tax Department — Tax payments FAQ (Income-tax Act, 2025)", "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tax-payments"),
            ("Income Tax Department e-filing portal — e-Pay Tax", INCOMETAX),
            ("Taxmann — Advance tax under the Income-tax Act, 2025", "https://www.taxmann.com/post/blog/advance-tax-income-tax-act-2025"),
        ],
        "about": ["Advance tax", "Tax deadline", "Income-tax Act 2025", "Section 425"],
        "service": "itr-filing-hyderabad",
        "cta_title": "Not sure how much to pay by 15 December?",
        "cta_text": "Send us your income details on WhatsApp and our CA will work out your instalment before the deadline.",
        "wa_text": "Hi, I need help working out my advance tax for 15 December.",
        "published": "2026-12-07", "modified": "2026-12-07", "modified_human": "7 December 2026",
    },
    # ─────────────────────────────────────────── ITR due dates ──
    {
        "slug": "itr-due-dates-2026",
        "short": "ITR due dates 2026",
        "eyebrow": "Income tax · Deadlines",
        "h1": "ITR Due Dates for FY 2025-26 (AY 2026-27): The Complete Calendar",
        "title": "ITR Due Dates FY 2025-26 (AY 2026-27) — Belated, Revised &amp; Advance Tax | M Avinash &amp; Associates",
        "meta": "Every income tax deadline for FY 2025-26: 31 July, 31 August (new for ITR-3/4), 31 October, belated return by 31 December 2026, revised return by 31 March 2027, plus advance tax dates.",
        "answer": "For FY 2025-26 (AY 2026-27), individuals filing ITR-1 or ITR-2 had to file by <strong>31 July 2026</strong>, non-audit business and professional filers (ITR-3/ITR-4) by <strong>31 August 2026</strong>, and audit cases and companies by <strong>31 October 2026</strong>. If you missed your date, you can still file a <strong>belated return until 31 December 2026</strong> with a late fee of up to ₹5,000. Revised returns can be filed until <strong>31 March 2027</strong>.",
        "takeaways": [
            "Budget 2026 split the July deadline: ITR-1/ITR-2 stay at 31 July; non-audit ITR-3/ITR-4 moved to 31 August.",
            "Belated return deadline: <strong>31 December 2026</strong>. Late fee ₹5,000, or ₹1,000 if total income is up to ₹5 lakh.",
            "File late and you lose the old regime — a belated return is taxed under the new regime.",
            "Revised return deadline extended to <strong>31 March 2027</strong>; a fee may apply to revisions after 31 December.",
            "Next advance tax instalment for FY 2026-27: <strong>15 December 2026</strong> (75% of the year's tax).",
        ],
        "sections": [
            ("calendar", "ITR due dates for FY 2025-26 (AY 2026-27)", table(
                ["Taxpayer", "ITR form", "Due date"],
                [
                    ["Salaried individuals, pensioners, investors (no business income)", "ITR-1 / ITR-2", "31 July 2026"],
                    ["Business owners and professionals, no audit (including presumptive)", "ITR-3 / ITR-4", "31 August 2026"],
                    ["Tax audit report (Form 3CA/3CB-3CD)", "—", "30 September 2026"],
                    ["Businesses needing a tax audit, companies, partners of audited firms", "ITR-3 / ITR-5 / ITR-6", "31 October 2026"],
                    ["Taxpayers with international or specified domestic transactions (transfer pricing)", "ITR-3 / ITR-5 / ITR-6", "30 November 2026"],
                    ["Belated return — anyone who missed the date above", "Same form", "31 December 2026"],
                    ["Revised return — to correct a return already filed", "Same form", "31 March 2027"],
                    ["Updated return (ITR-U) — to declare missed income", "ITR-U", "Up to 31 March 2031 (48 months), with additional tax"],
                ],
                "AY 2026-27 returns are filed under the Income-tax Act, 1961, even though the Income-tax Act, 2025 took effect on 1 April 2026.",
            )),
            ("late", "What happens if you file after the due date?", join(
                ul([
                    "<strong>Late fee:</strong> ₹5,000, reduced to ₹1,000 if your total income is up to ₹5 lakh. No fee if your income is below the basic exemption limit.",
                    "<strong>Interest:</strong> 1% a month on any unpaid tax from the due date until you pay.",
                    "<strong>No old regime:</strong> the old regime can only be chosen in a return filed by the due date. A belated return is taxed under the new regime.",
                    "<strong>Losses lapse:</strong> business and capital losses for the year can't be carried forward (house-property loss is the exception).",
                    "<strong>Refunds are delayed</strong> and interest on refunds is reduced.",
                ]),
                callout("<strong>Still haven't filed for FY 2025-26?</strong> You have until 31 December 2026. After that, the only route is an updated return (ITR-U), which costs 25% to 70% extra tax and cannot be used to claim a refund."),
            )),
            ("revised", "Revised vs belated vs updated return", table(
                ["", "Belated return", "Revised return", "Updated return (ITR-U)"],
                [
                    ["Purpose", "File after missing the due date", "Correct a mistake in a filed return", "Declare income you missed, even years later"],
                    ["Deadline (AY 2026-27)", "31 December 2026", "31 March 2027", "31 March 2031"],
                    ["Cost", "Late fee up to ₹5,000 + interest", "Fee may apply after 31 Dec", "Additional tax of 25%–70% of tax and interest"],
                    ["Can claim a refund?", "Yes", "Yes", "No"],
                ],
            )),
            ("advance", "Advance tax dates for FY 2026-27", join(
                p("If your tax for the year after TDS is ₹10,000 or more, you must pay it in advance in four instalments. Salaried people with only salary income usually don't need to, because TDS covers it. Senior citizens without business income are exempt."),
                table(
                    ["Due date", "Cumulative amount payable"],
                    [
                        ["15 June 2026", "15% of the year's tax"],
                        ["15 September 2026", "45%"],
                        ["15 December 2026", "75%"],
                        ["15 March 2027", "100%"],
                    ],
                    "Presumptive-scheme taxpayers (section 58 of the Income-tax Act, 2025, formerly 44AD / 44ADA) pay the whole amount by 15 March. Shortfalls attract interest of 1% a month. <a href=\"/guides/advance-tax-due-date-december-2026\">How to pay the 15 December instalment →</a>",
                ),
            )),
            ("new-act", "Will the dates change under the Income-tax Act, 2025?", p(
                "Income earned from 1 April 2026 (FY 2026-27, now called <strong>tax year 2026-27</strong>) falls under the new Act, so those returns will be filed in 2027 under it. The structure of the deadlines — July for individuals, an extra month for non-audit businesses, October for audit cases — carries over, but section numbers change. We'll update this page as the 2027 dates are notified.",
            )),
        ],
        "faqs": [
            ("What is the last date to file ITR for FY 2025-26?",
             "31 July 2026 for ITR-1 and ITR-2, 31 August 2026 for non-audit ITR-3 and ITR-4, and 31 October 2026 for audit cases. A belated return can still be filed until 31 December 2026."),
            ("Can I file ITR after 31 December 2026?",
             "Not a normal or belated return. After 31 December 2026 you can only file an updated return (ITR-U), which carries additional tax of 25% to 70% and cannot be used to claim a refund."),
            ("What is the penalty for filing ITR late?",
             "A late fee of ₹5,000, or ₹1,000 if total income is up to ₹5 lakh, plus interest of 1% a month on unpaid tax. You also lose the option of the old tax regime and cannot carry forward most losses."),
            ("Can I choose the old regime in a belated return?",
             "No. The old regime can only be opted for in a return filed by the original due date. A belated return is taxed under the new regime."),
            ("What is the last date to revise my ITR for AY 2026-27?",
             "31 March 2027, after Budget 2026 extended the deadline from 31 December. A fee may apply to revised returns filed after 31 December 2026."),
        ],
        "sources": [
            ("Income Tax Department — Income tax returns help", ITR_HELP),
            ("Income Tax Department e-filing portal", INCOMETAX),
            ("Union Budget 2026-27", BUDGET),
        ],
        "about": ["Income tax return", "Tax deadline", "Belated return", "Advance tax"],
        "service": "itr-filing-hyderabad",
        "cta_title": "Missed your ITR deadline?",
        "cta_text": "We can still file your FY 2025-26 return before 31 December 2026 — usually within 2–5 working days.",
        "wa_text": "Hi, I need to file my ITR before 31 December.",
        "published": "2026-12-03", "modified": "2026-12-07", "modified_human": "7 December 2026",
    },

    # ─────────────────────────────────────────── Regime ──
    {
        "slug": "new-vs-old-tax-regime-2026-27",
        "short": "New vs old tax regime",
        "eyebrow": "Income tax · Planning",
        "h1": "New vs Old Tax Regime for FY 2026-27: Which Is Better? (Break-even Table)",
        "title": "New vs Old Tax Regime FY 2026-27 — Break-even Deductions Table | M Avinash &amp; Associates",
        "meta": "New vs old tax regime for FY 2026-27 with exact tax at ₹8L–₹50L salary and the deductions you need for the old regime to win. Slabs unchanged by Budget 2026.",
        "answer": "For most salaried people the <strong>new regime is cheaper in FY 2026-27</strong>. Salary up to <strong>₹12.75 lakh is tax-free</strong> under it, and above ₹24 lakh the old regime only wins if your deductions — 80C, 80D, NPS, HRA, home loan interest and so on, beyond the ₹50,000 standard deduction — add up to more than <strong>₹8 lakh</strong>. Budget 2026 left both regimes' slabs unchanged.",
        "takeaways": [
            "New regime: zero tax on salary up to ₹12.75 lakh (₹12 lakh rebate limit + ₹75,000 standard deduction).",
            "At ₹15 lakh salary, the old regime needs deductions above ₹5.44 lakh to beat the new one.",
            "Above ₹24 lakh, the break-even is a flat ₹8 lakh of deductions — rare without a big HRA and home loan.",
            "Salaried taxpayers can switch regimes every year; people with business income can switch back to the new regime only once.",
            "You must choose the old regime in a return filed by the due date — a belated return is taxed under the new regime.",
        ],
        "sections": [
            ("slabs", "Tax slabs for FY 2026-27", join(
                table(
                    ["New regime (default)", "Rate", "Old regime (below 60)", "Rate"],
                    [
                        ["Up to ₹4 lakh", "Nil", "Up to ₹2.5 lakh", "Nil"],
                        ["₹4–8 lakh", "5%", "₹2.5–5 lakh", "5%"],
                        ["₹8–12 lakh", "10%", "₹5–10 lakh", "20%"],
                        ["₹12–16 lakh", "15%", "Above ₹10 lakh", "30%"],
                        ["₹16–20 lakh", "20%", "", ""],
                        ["₹20–24 lakh", "25%", "", ""],
                        ["Above ₹24 lakh", "30%", "", ""],
                    ],
                    "Plus 4% health and education cess. Rebate under Section 87A: up to ₹60,000 (income up to ₹12 lakh) in the new regime; up to ₹12,500 (income up to ₹5 lakh) in the old regime. The rebate is available to residents only.",
                ),
            )),
            ("table", "Tax at different salaries — new vs old", join(
                table(
                    ["Gross salary", "New regime", "Old regime with ₹1.75L deductions", "Old regime with ₹4.25L deductions"],
                    [
                        ["₹8 lakh", "₹0", "₹28,600", "₹0"],
                        ["₹10 lakh", "₹0", "₹70,200", "₹18,200"],
                        ["₹12.75 lakh", "₹0", "₹1,32,600", "₹75,400"],
                        ["₹15 lakh", "₹97,500", "₹2,02,800", "₹1,24,800"],
                        ["₹20 lakh", "₹1,92,400", "₹3,58,800", "₹2,80,800"],
                        ["₹25 lakh", "₹3,19,800", "₹5,14,800", "₹4,36,800"],
                        ["₹30 lakh", "₹4,75,800", "₹6,70,800", "₹5,92,800"],
                        ["₹50 lakh", "₹10,99,800", "₹12,94,800", "₹12,16,800"],
                    ],
                    "Salary income only, taxpayer below 60, including 4% cess, standard deduction applied in both regimes. ₹1.75L = 80C ₹1.5L + 80D ₹25,000. ₹4.25L adds NPS ₹50,000 and home loan interest ₹2L. Calculated with our <a href=\"/tax-calculator\">income tax calculator</a>.",
                ),
            )),
            ("breakeven", "Break-even: how much in deductions makes the old regime worth it?", join(
                p("The table shows the total deductions and exemptions you need under the old regime — <strong>on top of the ₹50,000 standard deduction</strong> — just to pay the same tax as the new regime. If yours are lower, choose the new regime."),
                table(
                    ["Gross salary", "Deductions needed for old regime to break even"],
                    [
                        ["₹8 lakh", "₹2.5 lakh"],
                        ["₹10 lakh", "₹4.5 lakh"],
                        ["₹12.75 lakh", "₹7.25 lakh"],
                        ["₹15 lakh", "₹5.44 lakh"],
                        ["₹20 lakh", "₹7.08 lakh"],
                        ["₹25 lakh and above", "₹8 lakh"],
                    ],
                ),
                p("Typical deductions — 80C (₹1.5 lakh), 80D (₹25,000–₹75,000), NPS 80CCD(1B) (₹50,000) and home loan interest (₹2 lakh) — total about ₹4.25–4.75 lakh. Reaching ₹8 lakh usually needs a large HRA exemption as well, such as a high rent in a metro city."),
            )),
            ("who", "Who should still consider the old regime?", ul([
                "Salaried people paying high rent in a metro, with a large HRA exemption, <em>and</em> a home loan",
                "Taxpayers with big deductions that only the old regime allows — education loan interest (80E), donations (80G), medical insurance for senior-citizen parents",
                "Anyone whose deductions exceed the break-even figure for their salary in the table above",
            ])),
            ("switch", "Switching between regimes", ul([
                "The new regime is the default. To use the old regime you must opt for it in a return filed by the due date.",
                "Salaried and other taxpayers without business income can choose afresh every year.",
                "Taxpayers with business or professional income opt out by filing Form 10-IEA before the due date, and can return to the new regime only once.",
                "Your employer deducts TDS based on the regime you declare at the start of the year, but you can still change your choice when you file.",
            ])),
            ("nps", "Deductions that work in both regimes", p(
                "Even under the new regime you keep the <strong>₹75,000 standard deduction</strong> and the deduction for <strong>your employer's NPS contribution</strong> (up to 14% of basic salary plus DA). Restructuring your salary to include employer NPS can lower tax in either regime.",
            )),
        ],
        "faqs": [
            ("Which tax regime is better for FY 2026-27?",
             "For most salaried taxpayers, the new regime. It makes salary up to ₹12.75 lakh tax-free and, above ₹24 lakh, the old regime only wins if your deductions beyond the standard deduction exceed ₹8 lakh."),
            ("Is income up to ₹12 lakh tax-free in the new regime?",
             "Yes, for resident individuals. Tax on income up to ₹12 lakh is fully covered by the Section 87A rebate of up to ₹60,000. For salaried people the ₹75,000 standard deduction takes the tax-free limit to ₹12.75 lakh. The rebate does not cover special-rate income such as capital gains."),
            ("Did Budget 2026 change the income tax slabs?",
             "No. The slabs, standard deduction and rebate for FY 2026-27 are the same as for FY 2025-26 under both regimes."),
            ("Can I switch from the new regime to the old regime every year?",
             "Yes, if you don't have business income — you choose each year when you file your return by the due date. With business income, you can opt out of the new regime and return to it only once."),
            ("What deductions are allowed in the new tax regime?",
             "Mainly the ₹75,000 standard deduction for salaried people and pensioners, the employer's contribution to NPS (up to 14% of basic plus DA), and a few others such as the Agniveer Corpus Fund. Most others — 80C, 80D, HRA and home loan interest on a self-occupied house — are not allowed."),
        ],
        "sources": [
            ("Income Tax Department e-filing portal", INCOMETAX),
            ("Union Budget 2026-27", BUDGET),
            ("M Avinash &amp; Associates — income tax calculator (FY 2026-27)", "https://www.avinashassociates.com/tax-calculator"),
        ],
        "about": ["New tax regime", "Old tax regime", "Income tax slabs", "Tax planning"],
        "service": "itr-filing-hyderabad",
        "cta_title": "Not sure which regime to pick?",
        "cta_text": "We'll calculate your tax under both regimes with your real numbers before you file.",
        "wa_text": "Hi, can you compare the new and old regime for me?",
        "published": "2026-12-03", "modified": "2026-12-03", "modified_human": "3 December 2026",
    },

    # ─────────────────────────────────────────── Pvt Ltd vs LLP ──
    {
        "slug": "private-limited-vs-llp",
        "short": "Pvt Ltd vs LLP",
        "eyebrow": "Startups · Structure",
        "h1": "Private Limited Company vs LLP: Which Should You Choose in 2026?",
        "title": "Private Limited vs LLP (2026): Tax, Compliance &amp; Funding Compared | M Avinash &amp; Associates",
        "meta": "Pvt Ltd vs LLP compared on tax rates, compliance cost, audit, funding and exit. Choose a Pvt Ltd to raise investment; choose an LLP for a profitable service business owned by its partners.",
        "answer": "Choose a <strong>Private Limited Company</strong> if you plan to raise investment, issue ESOPs or build a business to sell — investors almost always require one. Choose an <strong>LLP</strong> if you are running a profitable service or professional business owned by its partners: it has lower compliance, no mandatory audit below ₹40 lakh turnover, and profits reach partners without a second layer of tax.",
        "takeaways": [
            "Raising VC or angel money, or planning ESOPs? Pick a Private Limited Company.",
            "LLPs can't issue equity shares, so most investors won't fund them.",
            "Company tax: 25.17% effective under Section 115BAA; dividends are then taxed again in shareholders' hands.",
            "LLP tax: 31.2% effective (34.94% above ₹1 crore), but the partners' profit share is tax-free.",
            "Every company needs an annual audit; an LLP only above ₹40 lakh turnover or ₹25 lakh contribution.",
        ],
        "sections": [
            ("compare", "Side-by-side comparison", table(
                ["", "Private Limited Company", "LLP"],
                [
                    ["Law", "Companies Act, 2013", "LLP Act, 2008"],
                    ["Owners", "2–200 shareholders", "2 or more partners (no maximum)"],
                    ["Management", "Board of directors (minimum 2)", "Designated partners (minimum 2)"],
                    ["Raising equity", "Yes — shares, ESOPs, convertible notes", "No equity shares; partners' capital only"],
                    ["Statutory audit", "Every year, regardless of turnover", "Only if turnover &gt; ₹40 lakh or contribution &gt; ₹25 lakh"],
                    ["Annual ROC filings", "AOC-4, MGT-7, ADT-1, DIR-3 KYC and more", "Form 8 and Form 11"],
                    ["Board meetings / AGM", "Required", "Not required"],
                    ["Transferring ownership", "Easy — transfer shares", "Harder — admit/retire partners, amend agreement"],
                    ["Foreign investment", "Automatic route in most sectors", "Allowed only in sectors with 100% automatic-route FDI and no conditions"],
                    ["Incorporation fee (ours)", "₹5,999 – ₹9,999", "₹4,999 – ₹7,999"],
                ],
            )),
            ("tax", "How they are taxed", join(
                table(
                    ["", "Private Limited (Section 115BAA)", "LLP"],
                    [
                        ["Tax rate on profit", "22% + 10% surcharge + 4% cess = <strong>25.17%</strong>", "30% + 4% cess = <strong>31.2%</strong>; 34.94% if profit &gt; ₹1 crore"],
                        ["Owners' salary / remuneration", "Deductible as salary", "Partners' remuneration deductible within limits"],
                        ["Interest to owners", "Deductible if on genuine loans", "Interest on partners' capital deductible up to 12% a year"],
                        ["Taking profits out", "Dividends taxed at the shareholder's slab rate", "Profit share is tax-free in partners' hands"],
                    ],
                    "Companies that don't opt for 115BAA pay 25% (turnover up to ₹400 crore) plus surcharge above ₹1 crore of income.",
                ),
                p("The headline rate favours the company, but a company's after-tax profit is taxed again when paid out as dividends. For a business that distributes most of its profit to its owners, an LLP often works out cheaper overall. For a startup that reinvests profit to grow, the company's lower rate wins. We model both with your numbers in the free consultation."),
            )),
            ("choose", "Which should you pick?", join(
                table(
                    ["Your situation", "Better fit"],
                    [
                        ["Tech or product startup planning to raise funds", "Private Limited"],
                        ["You want to offer ESOPs to employees", "Private Limited"],
                        ["Consultancy, agency or professional practice owned by working partners", "LLP"],
                        ["Family business or real-estate holding with no outside investors", "LLP"],
                        ["Solo founder wanting limited liability", "One Person Company (OPC)"],
                        ["Not-for-profit", "Section 8 company"],
                    ],
                ),
                callout("<strong>You can change later.</strong> An LLP can convert into a company and a company into an LLP, but conversion takes time and money and has tax conditions. If outside funding is a realistic possibility in the next two or three years, start as a Private Limited Company."),
            )),
        ],
        "faqs": [
            ("Which is better for a startup — Pvt Ltd or LLP?",
             "A Private Limited Company, if you plan to raise investment or issue ESOPs. Investors need shares, which an LLP cannot issue. An LLP suits service businesses that will be funded by their own partners."),
            ("Is an LLP cheaper to run than a Private Limited Company?",
             "Yes. An LLP files two annual forms and needs an audit only above ₹40 lakh turnover or ₹25 lakh contribution. A company needs an audit every year, board meetings, an AGM and several annual ROC filings."),
            ("Which pays less tax — a company or an LLP?",
             "A company under Section 115BAA pays 25.17% against an LLP's 31.2%, but dividends from the company are taxed again in the owners' hands, while an LLP partner's profit share is tax-free. If profits are paid out, an LLP is often cheaper; if they are reinvested, a company is."),
            ("Can an LLP raise funding from investors?",
             "Not equity funding. Investors can join as partners or lend money, but an LLP cannot issue shares, convertible notes or ESOPs, so venture investors almost always require a Private Limited Company."),
            ("How long does it take to register a Pvt Ltd company or LLP?",
             "Usually 7–10 working days for a Private Limited Company and 5–7 working days for an LLP once documents are ready."),
        ],
        "sources": [
            ("Ministry of Corporate Affairs", MCA),
            ("Income Tax Department e-filing portal", INCOMETAX),
        ],
        "about": ["Private limited company", "Limited liability partnership", "Business structure", "Startup"],
        "service": "company-registration-hyderabad",
        "cta_title": "Still deciding?",
        "cta_text": "Tell us your plans and we'll recommend a structure — and register it in 7–10 days.",
        "wa_text": "Hi, I need help choosing between Pvt Ltd and LLP.",
        "published": "2026-12-03", "modified": "2026-12-03", "modified_human": "3 December 2026",
    },

    # ─────────────────────────────────────────── NRI property sale ──
    {
        "slug": "nri-selling-property-in-india-tax",
        "short": "NRI property sale tax",
        "eyebrow": "NRIs · Property",
        "h1": "Selling Property in India as an NRI: Tax, TDS and Taking the Money Abroad",
        "title": "NRI Selling Property in India — Capital Gains, TDS &amp; Repatriation | M Avinash &amp; Associates",
        "meta": "How NRIs are taxed on selling property in India: 12.5% LTCG, TDS by the buyer, lower TDS certificates, Section 54 / 54EC exemptions and repatriating up to USD 1 million a year.",
        "answer": "When an NRI sells property in India, gains on property held for more than 24 months are taxed at <strong>12.5% plus surcharge and cess, without indexation</strong>. The buyer must deduct this TDS before paying you — often on the full sale price — unless you obtain a <strong>lower TDS certificate</strong> in advance. You can reduce the tax by reinvesting in a house or capital-gains bonds, and send up to <strong>USD 1 million a year</strong> abroad from your NRO account.",
        "takeaways": [
            "Long-term (held &gt; 24 months): 12.5% + surcharge + 4% cess, no indexation. Short-term: your slab rate.",
            "The buyer must deduct TDS, hold a TAN and file a TDS return — not just pay 1% like a resident seller.",
            "Apply for a lower or nil TDS certificate before the sale, so tax is withheld only on the real gain.",
            "Section 54 (new house) and Section 54EC (bonds, up to ₹50 lakh) can cut the tax to zero.",
            "Repatriate up to USD 1 million per financial year from NRO, supported by Forms 145/146 (formerly 15CA/15CB).",
        ],
        "sections": [
            ("tax", "How the gain is taxed", join(
                table(
                    ["", "Long-term capital gain", "Short-term capital gain"],
                    [
                        ["Holding period", "More than 24 months", "24 months or less"],
                        ["Tax rate for NRIs", "12.5% without indexation", "Slab rates (30% at higher incomes)"],
                        ["Surcharge", "10% if income &gt; ₹50 lakh; 15% if &gt; ₹1 crore", "As per slab income"],
                        ["Cess", "4%", "4%"],
                    ],
                    "Resident individuals selling land or buildings bought before 23 July 2024 can choose 20% with indexation instead. That choice is not available to NRIs.",
                ),
                p("The gain is the sale price minus the cost of acquisition, improvement costs and selling expenses such as brokerage. If you inherited the property, the cost is the original owner's cost."),
            )),
            ("tds", "TDS: what the buyer must do", join(
                p("For a resident seller, the buyer simply deducts 1% TDS. For an NRI seller, the rules are stricter: the buyer must deduct tax at the full capital gains rate (Section 195 of the old Act, Section 393 of the Income-tax Act, 2025), obtain a TAN, deposit the TDS, file a quarterly TDS return (Form 27Q) and give you a TDS certificate."),
                p("Many buyers, unsure of your actual gain, deduct TDS on the <strong>entire sale price</strong> — around 14–15% of the price. On a ₹1 crore sale, that can tie up ₹14–15 lakh until you file your return and get a refund."),
                callout("<strong>The fix: a lower TDS certificate.</strong> Before the sale, apply to the income tax department with the sale deed draft, purchase documents and a computation of the gain. The certificate tells the buyer to deduct tax only on the actual gain — or nothing, if you are reinvesting. Apply early: processing takes a few weeks."),
            )),
            ("save", "How to reduce the tax", table(
                ["Exemption", "What you must do", "Limit"],
                [
                    ["Section 54", "Buy a residential house in India within 1 year before or 2 years after the sale, or build one within 3 years", "Capital gain up to ₹10 crore"],
                    ["Section 54EC", "Invest in specified bonds (NHAI, REC, PFC, IRFC) within 6 months of the sale; 5-year lock-in", "₹50 lakh per financial year"],
                    ["Capital Gains Account Scheme", "Park the amount in a CGAS bank account before the ITR due date if you haven't reinvested yet", "Keeps the Section 54 claim alive"],
                ],
            )),
            ("repatriate", "Taking the money abroad", join(
                ul([
                    "Sale proceeds are credited to your <strong>NRO account</strong>.",
                    "You can repatriate up to <strong>USD 1 million per financial year</strong> from NRO balances, including property sale proceeds, after tax is paid.",
                    "If you bought the property with money from abroad or your NRE/FCNR account, you can repatriate up to the amount paid in foreign exchange — for up to two residential properties — outside that limit.",
                    "Your bank needs <strong>Form 145</strong> (formerly 15CA) from you and usually <strong>Form 146</strong> (formerly 15CB) from a Chartered Accountant before it sends the money.",
                ]),
            )),
            ("steps", "Step by step", steps([
                ("Before you sign", "work out the gain and whether you'll claim Section 54 or 54EC"),
                ("Lower TDS certificate", "apply to the income tax department and share the certificate with the buyer"),
                ("Sale", "the buyer deducts TDS, deposits it and gives you the TDS certificate"),
                ("Reinvest", "buy a house, invest in 54EC bonds or deposit in a CGAS account within the time limits"),
                ("Repatriate", "Form 146 from a CA and Form 145 filed online; the bank remits the money"),
                ("File your return", "file ITR-2 by the due date to report the gain and claim back any excess TDS"),
            ])),
        ],
        "faqs": [
            ("How much tax does an NRI pay on selling property in India?",
             "If the property was held for more than 24 months, 12.5% of the gain plus surcharge and 4% cess, without indexation. If held for 24 months or less, the gain is taxed at slab rates."),
            ("Why is TDS so high when an NRI sells property?",
             "The buyer must deduct tax at the capital gains rate and, without proof of your actual gain, often deducts it on the whole sale price. A lower TDS certificate obtained before the sale limits TDS to tax on the real gain."),
            ("Can an NRI claim Section 54 exemption?",
             "Yes. NRIs can claim Section 54 by buying or building a residential house in India within the time limits, and Section 54EC by investing up to ₹50 lakh in specified bonds within six months."),
            ("How much money can an NRI send abroad after selling property?",
             "Up to USD 1 million per financial year from the NRO account, after paying tax, with Forms 145 and 146 (formerly 15CA and 15CB). Amounts originally paid in foreign exchange can be repatriated separately, for up to two residential properties."),
            ("Does an NRI need to file an ITR after selling property?",
             "Yes. The sale must be reported in an income tax return, which is also how you claim a refund of any TDS deducted above your actual tax."),
        ],
        "sources": [
            ("Income Tax Department e-filing portal", INCOMETAX),
            ("Reserve Bank of India — FEMA and remittance rules", RBI),
            ("Union Budget 2026-27", BUDGET),
        ],
        "about": ["NRI taxation", "Capital gains tax", "TDS on property", "Repatriation"],
        "service": "nri-taxation-services",
        "cta_title": "Selling property from abroad?",
        "cta_text": "We handle the lower TDS certificate, capital gains and Forms 145/146 — fully online.",
        "wa_text": "Hi, I'm an NRI selling property in India and need tax help.",
        "published": "2026-12-03", "modified": "2026-12-03", "modified_human": "3 December 2026",
    },

    # ─────────────────────────────────────────── GST Telangana ──
    {
        "slug": "gst-registration-limit-telangana",
        "short": "GST limit in Telangana",
        "eyebrow": "GST · Registration",
        "h1": "GST Registration Limit in Telangana (2026): Why It's ₹20 Lakh, Not ₹40 Lakh",
        "title": "GST Registration Limit in Telangana 2026 — ₹20 Lakh Explained | M Avinash &amp; Associates",
        "meta": "The GST registration threshold in Telangana is ₹20 lakh for goods and services — not ₹40 lakh. What counts as turnover, who must register anyway, and penalties for not registering.",
        "answer": "In Telangana you must register for GST once your <strong>aggregate turnover crosses ₹20 lakh</strong> in a financial year — for goods <em>and</em> services. Most other states allow businesses selling only goods to go up to ₹40 lakh, but <strong>Telangana did not adopt the higher limit</strong>. You must apply within 30 days of crossing it, and some businesses — inter-state sellers of goods, most e-commerce sellers — must register from the first sale.",
        "takeaways": [
            "Telangana's threshold is ₹20 lakh for goods and for services.",
            "Turnover means all supplies under your PAN across India — taxable, exempt and exports — excluding GST itself.",
            "Apply within 30 days of crossing ₹20 lakh.",
            "Inter-state sellers of goods and most e-commerce sellers must register regardless of turnover.",
            "Composition scheme limit in Telangana: ₹1.5 crore for goods, ₹50 lakh for services.",
        ],
        "sections": [
            ("limits", "GST registration thresholds", table(
                ["", "Goods only", "Services (or goods and services)"],
                [
                    ["<strong>Telangana</strong>", "<strong>₹20 lakh</strong>", "<strong>₹20 lakh</strong>"],
                    ["Most other states", "₹40 lakh", "₹20 lakh"],
                    ["Manipur, Mizoram, Nagaland, Tripura", "₹10 lakh", "₹10 lakh"],
                ],
                "When the GST Council allowed states to raise the goods-only limit to ₹40 lakh in 2019, Telangana chose to keep ₹20 lakh. Industry bodies in Hyderabad have asked for the higher limit, but it has not changed.",
            )),
            ("turnover", "What counts as “aggregate turnover”?", join(
                p("Aggregate turnover is the total value, for the financial year, of all supplies made under the same PAN anywhere in India:"),
                ul([
                    "Taxable supplies (sales of goods and services)",
                    "Exempt supplies — for example, unprocessed food or certain educational services",
                    "Exports and inter-state supplies",
                ]),
                p("It <strong>excludes</strong> GST, cess and purchases on which you pay tax under reverse charge. If you run two businesses under one PAN — say, a shop in Hyderabad and a consultancy in Bengaluru — their turnover is added together."),
            )),
            ("must", "Who must register regardless of turnover", ul([
                "Businesses supplying goods from one state to another",
                "Most sellers on e-commerce platforms that collect tax at source",
                "Casual taxable persons — for example, at exhibitions in another state",
                "Non-resident taxable persons",
                "Persons required to pay tax under reverse charge",
                "Input service distributors and e-commerce operators",
            ])),
            ("voluntary", "Should you register voluntarily below ₹20 lakh?", table(
                ["Register voluntarily if…", "Stay unregistered if…"],
                [
                    ["Your customers are GST-registered businesses that want input tax credit", "You sell mainly to consumers who can't claim credit"],
                    ["You buy a lot of taxable inputs and want to claim credit on them", "Your inputs carry little GST"],
                    ["You want to sell on marketplaces or bid for corporate or government work", "You want to avoid monthly returns while turnover is small"],
                ],
            )),
            ("penalty", "Penalty for not registering", p(
                "A business that should be registered but isn't must pay the tax it should have collected, plus interest at 18% a year, plus a penalty of 10% of the tax due or ₹10,000, whichever is higher — rising to 100% of the tax where there is deliberate evasion. It also cannot claim input tax credit for that period.",
            )),
        ],
        "faqs": [
            ("What is the GST registration limit in Telangana?",
             "₹20 lakh of aggregate turnover in a financial year, for goods and for services. Telangana did not adopt the ₹40 lakh limit for goods that most states use."),
            ("Is the GST limit ₹40 lakh in Hyderabad?",
             "No. Hyderabad is in Telangana, where the limit is ₹20 lakh even for businesses selling only goods."),
            ("Do I need GST registration for selling online from Hyderabad?",
             "In most cases yes, from the first sale, because e-commerce operators collect tax at source and sellers must be registered. There are limited relaxations for small sellers of goods within the state — check with a CA before you start."),
            ("How soon must I apply after crossing ₹20 lakh?",
             "Within 30 days of the date your turnover crosses the threshold."),
            ("Is GST registration free?",
             "Yes. The government charges no fee. Registration usually takes 3–7 working days."),
        ],
        "sources": [
            ("GST portal (GSTN)", GSTN),
            ("Telangana State GST notification on threshold (via GST Council)", "https://gstcouncil.gov.in/sites/default/files/SGST-notification/10_103_2019_Tax.pdf"),
        ],
        "about": ["GST registration", "GST threshold", "Telangana", "Hyderabad"],
        "service": "gst-registration-hyderabad",
        "cta_title": "Crossed ₹20 lakh?",
        "cta_text": "We'll get your GSTIN in 3–7 working days, from ₹1,499 — no government fee.",
        "wa_text": "Hi, I need GST registration in Telangana.",
        "published": "2026-12-03", "modified": "2026-12-03", "modified_human": "3 December 2026",
    },

    # ─────────────────────────────────────────── 15CA / 15CB ──
    {
        "slug": "form-15ca-15cb-form-145-146",
        "short": "Form 15CA/15CB (145/146)",
        "eyebrow": "Foreign remittance · Compliance",
        "h1": "Form 15CA and 15CB — Now Forms 145 and 146: When You Need Them",
        "title": "Form 15CA &amp; 15CB Now Form 145 &amp; 146 — When Required (2026) | M Avinash &amp; Associates",
        "meta": "From 1 April 2026, Form 15CA is Form 145 and Form 15CB is Form 146. Which part to file, when a CA certificate is needed, exempt remittances, documents and process.",
        "answer": "Forms 15CA and 15CB were renumbered from <strong>1 April 2026</strong>: the remitter's declaration is now <strong>Form 145</strong> and the Chartered Accountant's certificate is <strong>Form 146</strong>. You need them before sending most payments to a non-resident. A CA certificate (Form 146) is required when the payment is taxable in India and exceeds <strong>₹5 lakh in the tax year</strong>; many personal remittances under the Liberalised Remittance Scheme need neither form.",
        "takeaways": [
            "Form 15CA → Form 145 (remitter's declaration). Form 15CB → Form 146 (CA certificate).",
            "Payments made up to 31 March 2026 stay under the old forms and Rule 37BB.",
            "Form 146 is needed when the payment is taxable and above ₹5 lakh in the year, without a tax officer's certificate.",
            "Personal remittances by resident individuals under LRS generally need neither form.",
            "NRIs sending money abroad from an NRO account almost always need them.",
        ],
        "sections": [
            ("parts", "Which part of Form 145 applies?", table(
                ["Part", "When it applies", "CA certificate (Form 146)?"],
                [
                    ["Part A", "Payment is taxable, and total payments to that person in the year don't exceed ₹5 lakh", "No"],
                    ["Part B", "Payment is taxable and you have a certificate or order from the tax officer on the rate of TDS", "No"],
                    ["Part C", "Payment is taxable and exceeds ₹5 lakh in the year", "<strong>Yes</strong>"],
                    ["Part D", "Payment is not taxable in India", "No"],
                ],
                "The structure is the same as the old Form 15CA. Payments in the specified exempt list need no form at all.",
            )),
            ("exempt", "When you don't need the forms", ul([
                "Remittances by resident individuals under the Liberalised Remittance Scheme that don't need RBI approval — for example, gifts to relatives, education fees, travel and maintenance of relatives abroad",
                "Imports of goods paid through banking channels",
                "Other payments on the specified list (formerly Rule 37BB) — ask your bank or CA if unsure",
            ])),
            ("who", "Common situations that need Forms 145 and 146", ul([
                "NRIs repatriating money from an NRO account — rent, property sale proceeds, deposits",
                "Indian companies paying foreign vendors for software, services, royalties or fees for technical services",
                "Interest or dividends paid to non-resident lenders or shareholders",
                "Payments to foreign consultants or freelancers",
            ])),
            ("process", "How the process works", steps([
                ("Collect documents", "invoice or agreement, payee details, the payee's Tax Residency Certificate and Form 10F if claiming DTAA rates"),
                ("CA examines the payment", "decides whether it's taxable in India, under the Act or the DTAA, and at what rate of TDS"),
                ("Form 146 issued", "the CA certifies the tax position online on the income tax portal"),
                ("Form 145 filed", "you file the declaration online, quoting the Form 146 acknowledgement where needed"),
                ("Bank remits", "you give the bank the Form 145 acknowledgement and it processes the transfer"),
            ])),
            ("penalty", "Why it matters", p(
                "Banks won't process most foreign remittances without the forms. Filing them incorrectly can attract a penalty of ₹1 lakh, and if TDS wasn't deducted when it should have been, the payer can be treated as in default and the expense disallowed.",
            )),
        ],
        "faqs": [
            ("Are Form 15CA and 15CB still used in 2026?",
             "For payments from 1 April 2026 they are replaced by Form 145 (formerly 15CA) and Form 146 (formerly 15CB) under the Income-tax Act, 2025. Payments made up to 31 March 2026 stay under the old forms. Many banks still use the old names."),
            ("When is Form 15CB (Form 146) required?",
             "When a payment to a non-resident is taxable in India and payments to that person exceed ₹5 lakh in the tax year, and you don't have a certificate from the tax officer specifying the TDS rate."),
            ("Do I need Form 15CA for sending money to my child studying abroad?",
             "Generally no. Education and maintenance remittances by resident individuals under the Liberalised Remittance Scheme are on the exempt list. Tax collected at source (TCS) may apply instead."),
            ("Do NRIs need Form 15CA and 15CB to transfer money from NRO to NRE?",
             "Yes. Transfers from an NRO account to an NRE account or abroad need Forms 145 and 146, within the USD 1 million per year limit."),
            ("Who can issue Form 15CB (Form 146)?",
             "Only a practising Chartered Accountant, who certifies it online on the income tax portal."),
        ],
        "sources": [
            ("Income Tax Department e-filing portal", INCOMETAX),
            ("Reserve Bank of India — Liberalised Remittance Scheme", RBI),
        ],
        "about": ["Form 15CA", "Form 15CB", "Form 145", "Form 146", "Foreign remittance"],
        "service": "nri-taxation-services",
        "cta_title": "Need Form 146 (15CB) quickly?",
        "cta_text": "Our CAs issue Form 146 and help you file Form 145 — for NRIs and businesses, fully online.",
        "wa_text": "Hi, I need Form 15CA/15CB (145/146) for a remittance.",
        "published": "2026-12-03", "modified": "2026-12-03", "modified_human": "3 December 2026",
    },
]
