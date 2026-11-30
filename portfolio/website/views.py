from pathlib import Path
from django.shortcuts import render


def _asset_version():
    css_path = Path(__file__).resolve().parent / "static" / "css" / "style.css"
    try:
        return str(int(css_path.stat().st_mtime))
    except OSError:
        return "20261130"


def home(request):
    context = {
        "asset_v": _asset_version(),
        "profile": {
            "name": "Adhichand A P",
            "short_name": "Adhichand",
            "designation": "Odoo & Python Developer",
            "experience_years": "4 Years",
            "tagline": "4 Years Building Dependable Odoo ERP, POS, Localization & Agentic AI Workflows",
            "bio": (
                "I’m a 4-year experienced Python & Odoo developer specializing in custom ERP modules, "
                "POS & Payroll integrations, GCC VAT/ZATCA e-invoicing, and reverse-flow architecture—combining "
                "standard Odoo mastery with fast onboarding onto complex custom codebases."
            ),
            "about": (
                "Across 4 years in software and Odoo ERP engineering (v12–v20 Community & Enterprise), "
                "I’ve delivered production customizations spanning Accounting, POS, HR/Payroll, Sales, "
                "Purchase, Inventory, CRM, Projects, and Subscriptions."
            ),
            "about_secondary": (
                "My edge is understanding both standard Odoo workflows and deeply customized client "
                "codebases quickly—tracing Python ORM, XML, QWeb, and functional business logic together "
                "so changes remain reliable from initial delivery through returns and re-requests."
            ),
            "email": "adhiambali@gmail.com",
            "phone": "+91 79070 53174",
            "phone_href": "+917907053174",
            "whatsapp": "917907053174",
            "location": "Kozhikode, Kerala, India",
            "github": "https://github.com/adhichand1",
            "linkedin": "https://www.linkedin.com/in/adhichand-in",
        },
        "hero_stats": [
            {
                "value": "4 Years",
                "label": "Python & Odoo ERP development",
                "target": "#experience",
                "filter": "",
            },
            {
                "value": "v12–v20",
                "label": "Community & Enterprise delivery",
                "target": "#skills",
                "filter": "",
            },
            {
                "value": "12m → <30s",
                "label": "Sales Order ORM/SQL tuning",
                "target": "#projects",
                "filter": "supply-chain",
            },
            {
                "value": "GCC · ZATCA",
                "label": "UAE & KSA VAT & E-Invoicing",
                "target": "#projects",
                "filter": "accounting-tax",
            },
        ],
        "marquee_items": [
            "Odoo Advance Payment",
            "Employee POS Discount & Salary EMI",
            "Accounting & VAT Custom Reports",
            "ZATCA E-Invoicing",
            "Material Issue (Sale → Purchase)",
            "Reverse-Flow Architecture",
            "Fast Custom Codebase Study",
            "Odoo 20 & Agentic AI Roadmap",
        ],
        "work_highlights": [
            {
                "id": "hl-advance-payment",
                "icon": "bi-cash-stack",
                "badge": "Accounting",
                "title": "Odoo Advance Payment",
                "summary": (
                    "Customer and vendor advance payment workflows with multi-stage allocations, "
                    "intercompany handling, reconciliation controls, and audit-ready entries."
                ),
                "target": "#case-advance-payment",
                "filter": "accounting-tax",
            },
            {
                "id": "hl-pos-emi",
                "icon": "bi-credit-card-2-front",
                "badge": "POS · HR · Payroll",
                "title": "Employee POS Discount & Salary EMI",
                "summary": (
                    "Employee-specific discount rules at POS with direct EMI conversion from POS "
                    "and automated monthly deduction through HR salary/payslip workflows."
                ),
                "target": "#case-pos-emi",
                "filter": "pos-hr",
            },
            {
                "id": "hl-accounting-reports",
                "icon": "bi-file-earmark-bar-graph",
                "badge": "Finance",
                "title": "Custom Accounting Reports",
                "summary": (
                    "Tailored statutory and operational financial reports built for accuracy, "
                    "reconciliation visibility, and fast SQL-backed execution."
                ),
                "target": "#case-zatca-vat",
                "filter": "accounting-tax",
            },
            {
                "id": "hl-vat-report",
                "icon": "bi-percent",
                "badge": "GCC Compliance",
                "title": "VAT Custom Report",
                "summary": (
                    "GCC-compliant VAT custom reports and bilingual Arabic/English QWeb templates "
                    "supporting UAE and KSA tax breakdowns and audit checks."
                ),
                "target": "#case-zatca-vat",
                "filter": "accounting-tax",
            },
            {
                "id": "hl-zatca",
                "icon": "bi-qr-code-scan",
                "badge": "KSA & UAE",
                "title": "ZATCA & E-Invoicing Customization",
                "summary": (
                    "Custom ZATCA e-invoicing workflows, regional tax-invoice formats, QR/XML "
                    "compliance adjustments, and UAE Community localization setup."
                ),
                "target": "#case-zatca-vat",
                "filter": "accounting-tax",
            },
            {
                "id": "hl-material-issue",
                "icon": "bi-arrow-left-right",
                "badge": "Sale → Purchase",
                "title": "Material Issue Module",
                "summary": (
                    "End-to-end Material Issue Note module bridging Sales, Inventory, Purchase, "
                    "and Accounting with stock validations and return/re-request controls."
                ),
                "target": "#case-material-issue",
                "filter": "supply-chain",
            },
        ],
        "mindset_pillars": [
            {
                "icon": "bi-arrow-repeat",
                "kicker": "Reverse Mentality",
                "title": "Design for returns & re-requests, not just the happy path",
                "body": (
                    "When a customization touches delivery, POS checkout, or material issue, I never stop "
                    "at forward execution. I trace what happens if a product is returned, how stock/EMI/tax "
                    "entries reverse, and what happens when that returned item is re-requested or re-issued."
                ),
            },
            {
                "icon": "bi-lightning-charge",
                "kicker": "Fast Project Onboarding",
                "title": "Short-period codebase study + functional workflow mastery",
                "body": (
                    "Backed by solid expertise in normal Odoo workflows, I quickly map unfamiliar client "
                    "projects by combining Python/ORM/XML code inspection with functional process tracing—handling "
                    "both standard Odoo and heavily customized modules comfortably."
                ),
            },
        ],
        "reverse_flow_steps": [
            {
                "key": "forward",
                "label": "1. Forward Delivery / Issue",
                "icon": "bi-box-arrow-right",
                "title": "Validate origin links before moving stock or posting entries",
                "description": (
                    "In a delivery, Material Issue Note, or POS EMI sale, custom validations verify "
                    "Sale-to-Purchase linkages, employee discount caps, and accounting mappings cleanly."
                ),
                "checks": [
                    "Link Sale Order demand to Inventory picking & Purchase requisition",
                    "Lock clean state transitions & sequence numbering (ir.sequence)",
                    "Post accurate advance allocation or employee EMI installment schedule",
                ],
            },
            {
                "key": "return",
                "label": "2. Product Return Impact",
                "icon": "bi-arrow-counterclockwise",
                "icon_alt": "bi-arrow-return-left",
                "title": "Trace every side-effect when delivered goods come back",
                "description": (
                    "Reverse mentality asks upfront: what breaks when a user clicks Return? Stock valuation, "
                    "issued quantities, unbilled EMI balances, and VAT/ZATCA credit notes must stay balanced."
                ),
                "checks": [
                    "Recalculate remaining issued/delivered quantities on source Sale/Material Issue",
                    "Adjust or cancel pending salary EMI installments & advance allocations on return",
                    "Keep ZATCA/VAT credit note totals and stock journal valuation synchronized",
                ],
            },
            {
                "key": "rerequest",
                "label": "3. Returned Product Re-Requested",
                "icon": "bi-bootstrap-reboot",
                "title": "Handle re-requests cleanly without duplicate moves or ghost balances",
                "description": (
                    "If a returned item is re-requested or re-dispatched, the module must allow clean "
                    "re-issue without inflating demand, double-deducting salary, or corrupting Purchase links."
                ),
                "checks": [
                    "Restore eligible open quantity after return so re-request creates valid picking",
                    "Prevent duplicate Purchase Orders when stock was already returned to inventory",
                    "Maintain complete audit trail across Initial → Return → Re-Request cycles",
                ],
            },
        ],
        "project_categories": [
            {"id": "all", "label": "All Work"},
            {"id": "pos-hr", "label": "POS & HR"},
            {"id": "accounting-tax", "label": "Accounting & ZATCA"},
            {"id": "supply-chain", "label": "Supply Chain & ERP"},
            {"id": "ai-web", "label": "AI & Web"},
        ],
        "projects": [
            {
                "dom_id": "case-pos-emi",
                "number": "01",
                "category": "pos-hr",
                "category_label": "POS · HR · Payroll",
                "version": "Odoo POS & HR",
                "status": "Delivered",
                "theme": "pos",
                "icon": "bi-credit-card-2-front",
                "title": "Employee POS Discount & Salary EMI Conversion",
                "tagline": "Point-of-Sale employee benefits connected directly to monthly Payroll deductions.",
                "problem": (
                    "Retail staff purchases with employee-specific discounts and installment plans were tracked "
                    "manually outside Odoo, causing reconciliation gaps between POS cashiers and HR payroll."
                ),
                "built": (
                    "Built employee-specific discount rules in POS alongside an EMI conversion option at checkout "
                    "that generates installment schedules and automatically deducts dues from monthly salary."
                ),
                "result": (
                    "Eliminated manual payroll spreadsheets and ensured POS returns automatically adjust "
                    "remaining employee EMI installments without over-deduction."
                ),
                "details": [
                    "POS UI/OWL & JS extension for employee verification, discount tiers, and EMI tenor selection",
                    "Automated installment ledger linked to hr.employee and payslip input/deduction rules",
                    "Reverse-flow guard: POS refund/return recalculates or closes unpaid salary EMI lines",
                ],
                "technologies": ["Odoo POS", "HR & Payroll", "Python", "OWL / JS", "Reverse-Flow Logic"],
            },
            {
                "dom_id": "case-material-issue",
                "number": "02",
                "category": "supply-chain",
                "category_label": "Sale → Inventory → Purchase",
                "version": "Odoo 17–19",
                "status": "Delivered",
                "theme": "supply",
                "icon": "bi-box-seam",
                "title": "Material Issue Module (Sale-to-Purchase Bridge)",
                "tagline": "Unified material requisition, stock issue, and purchase replenishment with full return safety.",
                "problem": (
                    "Sales commitments, warehouse material issues, and purchase orders operated in silos, "
                    "leading to unvalidated stock releases and broken tracking when issued goods were returned."
                ),
                "built": (
                    "Developed a custom Material Issue Note module connecting Sales Orders, Inventory pickings, "
                    "Purchase Orders, and Accounting entries with strict business validations."
                ),
                "result": (
                    "Streamlined end-to-end fulfillment while cleanly supporting product returns and "
                    "re-requests without duplicate purchasing or broken stock states."
                ),
                "details": [
                    "Custom Material Issue workflow bridging sale.order, stock.picking, and purchase.order",
                    "Quantity & approval validations before stock movement and accounting journal impact",
                    "Reverse mentality design: return pickings reopen eligible quantities cleanly for re-request",
                ],
                "technologies": ["Sales", "Purchase", "Inventory", "Accounting", "Odoo ORM"],
            },
            {
                "dom_id": "case-advance-payment",
                "number": "03",
                "category": "accounting-tax",
                "category_label": "Accounting & Finance",
                "version": "Odoo Accounting",
                "status": "Delivered",
                "theme": "finance",
                "icon": "bi-cash-stack",
                "title": "Odoo Advance Payment & Financial Reporting Suite",
                "tagline": "Controlled advance allocations, intercompany flows, and audit-ready accounting reports.",
                "problem": (
                    "Standard payment handling struggled with multi-stage customer/vendor advances, "
                    "intercompany settlements, and management-ready financial breakdowns."
                ),
                "built": (
                    "Implemented advance payment workflows, automated reconciliation helpers, intercompany "
                    "transaction rules, and custom Accounting reports tailored for finance teams."
                ),
                "result": (
                    "Improved audit readiness and gave finance teams clear visibility over open advances, "
                    "reconciled balances, and credit-note reversals."
                ),
                "details": [
                    "Customer/vendor advance payment tracking linked from Sales/Purchase through Invoice/Bill",
                    "Intercompany transaction automation and reconciliation safeguards",
                    "Custom financial QWeb/XLSX reports designed for reconciliation & statutory review",
                ],
                "technologies": ["Odoo Accounting", "Advance Payment", "Reconciliation", "SQL", "QWeb"],
            },
            {
                "dom_id": "case-zatca-vat",
                "number": "04",
                "category": "accounting-tax",
                "category_label": "GCC VAT · ZATCA · E-Invoicing",
                "version": "UAE & KSA",
                "status": "Delivered",
                "theme": "gcc",
                "icon": "bi-qr-code-scan",
                "title": "ZATCA, E-Invoicing & GCC VAT Custom Reports",
                "tagline": "Regional tax compliance, bilingual Arabic/English QWeb invoices, and UAE localization.",
                "problem": (
                    "Businesses operating in KSA and UAE needed compliant ZATCA e-invoicing, custom VAT "
                    "reporting, and bilingual invoice formats—including on Odoo Community setups."
                ),
                "built": (
                    "Built ZATCA and e-invoicing customizations, VAT custom reports, bilingual Arabic/English "
                    "QWeb tax documents, and UAE localization configurations for fresh databases."
                ),
                "result": (
                    "Delivered compliant regional invoicing and accurate VAT reporting across UAE and KSA "
                    "operations, including credit-note e-invoicing adjustments."
                ),
                "details": [
                    "ZATCA e-invoicing customization, QR/XML structure adjustments, and tax validation rules",
                    "Bilingual (Arabic/English) QWeb tax invoices, debit/credit notes, and VAT summary reports",
                    "UAE localization setup for Odoo Community Edition and statutory report customization",
                ],
                "technologies": ["ZATCA", "E-Invoicing", "VAT Reports", "QWeb", "Arabic/English"],
            },
            {
                "dom_id": "case-so-performance",
                "number": "05",
                "category": "supply-chain",
                "category_label": "Performance Optimization",
                "version": "12m → <30s",
                "status": "Production Win",
                "theme": "perf",
                "icon": "bi-speedometer2",
                "title": "Large Sales Order Bottleneck Optimization",
                "tagline": "Cut heavy Sales Order processing time by >95% through ORM & SQL profiling.",
                "problem": (
                    "Large multi-line Sales Orders took ~12 minutes to confirm and process due to cascading "
                    "ORM recomputations, unindexed lookups, and N+1 queries."
                ),
                "built": (
                    "Profiled execution bottlenecks across Python methods, Odoo ORM triggers, and SQL queries, "
                    "refactoring batch operations and eliminating redundant recomputes."
                ),
                "result": (
                    "Reduced processing time from approximately 12 minutes to under 30 seconds in "
                    "production while keeping all downstream validations intact."
                ),
                "details": [
                    "Targeted Python & Odoo ORM profiling to remove N+1 queries inside compute/onchange paths",
                    "Batch recordset operations and SQL-level query optimization on large order lines",
                    "Verified zero regressions across confirmation, stock picking, and invoicing flows",
                ],
                "technologies": ["Python", "Odoo ORM", "PostgreSQL", "SQL Tuning", "Debugging"],
            },
            {
                "dom_id": "case-web-iot",
                "number": "06",
                "category": "ai-web",
                "category_label": "Django · Full-Stack · IoT",
                "version": "Python Stack",
                "status": "Foundation",
                "theme": "web",
                "icon": "bi-compass",
                "title": "Tourism Assistance Platform & Smart Waste IoT",
                "tagline": "Full-stack Django + PostgreSQL web engineering and hardware-software integration.",
                "problem": (
                    "Built end-to-end backend platforms prior to and alongside ERP engineering to connect "
                    "tourists with local guides and monitor real-time IoT waste collection."
                ),
                "built": (
                    "Engineered a Django + PostgreSQL matching platform and co-built a 3-member Smart Waste "
                    "Management solution combining embedded C/C++ sensors with live monitoring."
                ),
                "result": (
                    "Established strong full-stack Python, relational database, and systems-thinking skills "
                    "now applied to REST APIs and Agentic AI integrations for Odoo."
                ),
                "details": [
                    "Tourism Assistance Website using Django ORM, PostgreSQL, and structured MVC templates",
                    "Smart Waste Management system integrating microcontroller telemetry and collection routing",
                    "REST API integration patterns later extended to payment gateways and external services",
                ],
                "technologies": ["Django", "PostgreSQL", "REST APIs", "IoT", "Embedded C/C++"],
            },
        ],
        "skill_groups": [
            {
                "title": "Odoo Functional & ERP",
                "icon": "bi-diagram-3",
                "skills": [
                    "Odoo v12–v20",
                    "Community & Enterprise",
                    "Sales & Purchase",
                    "Inventory & Material Issue",
                    "Accounting & Advance Pay",
                    "POS & Salary EMI",
                    "HR & Payroll",
                    "CRM, Projects & Subscriptions",
                ],
            },
            {
                "title": "Odoo Technical Stack",
                "icon": "bi-code-square",
                "skills": [
                    "Python",
                    "Odoo ORM",
                    "XML Views & Actions",
                    "QWeb Reports",
                    "JavaScript / OWL",
                    "Scheduled & Server Actions",
                    "ir.sequence & Constraints",
                    "Migrations & Upgrades",
                ],
            },
            {
                "title": "GCC Localization & Tax",
                "icon": "bi-receipt-cutoff",
                "skills": [
                    "ZATCA Customization",
                    "E-Invoicing Workflows",
                    "VAT Custom Reports",
                    "UAE & KSA Compliance",
                    "Bilingual Arabic/English QWeb",
                    "Statutory Accounting Reports",
                    "Intercompany Transactions",
                    "Audit & Reconciliation",
                ],
            },
            {
                "title": "Backend, DB & Agentic AI",
                "icon": "bi-cpu",
                "skills": [
                    "PostgreSQL & SQL Tuning",
                    "Django",
                    "REST APIs & Gateways",
                    "Git & Deployment Pipelines",
                    "Production Troubleshooting",
                    "Gemini AI Integration",
                    "Agentic AI Workflows",
                    "Fast Codebase Analysis",
                ],
            },
        ],
        "experience": [
            {
                "dates": "June 2025 – Present",
                "location": "Kozhikode, India",
                "title": "Odoo Developer",
                "company": "Odox Soft Hub LLP",
                "is_current": True,
                "details": [
                    "Delivered end-to-end Odoo customizations across Sales, Inventory, Accounting, POS, CRM, HR, Projects, and Subscriptions.",
                    "Built Material Issue Note management connecting Sales, Purchase, Inventory, and Accounting with return & re-request safeguards.",
                    "Implemented employee-specific POS discount purchases with POS-to-EMI conversion and automated salary deductions in Payroll.",
                    "Reduced large Sales Order processing from ~12 minutes to under 30 seconds through Python, ORM, and SQL optimization.",
                    "Implemented advance payment workflows, intercompany transactions, reconciliation, and custom financial & VAT reporting.",
                    "Developed UAE localization for Odoo Community Edition, coordinated team tasks, reviewed code, and supported production releases.",
                ],
            },
            {
                "dates": "June 2023 – June 2025",
                "location": "Kozhikode, India",
                "title": "Python Odoo Developer",
                "company": "Bassam Infotech",
                "is_current": False,
                "details": [
                    "Engineered custom Odoo modules using Python, ORM, XML, QWeb, and JavaScript across CRM, Sales, Accounting, and HR.",
                    "Delivered solutions across Odoo v12–v20, handling migrations, compatibility updates, and rapid study of existing client customizations.",
                    "Built bilingual (Arabic/English) QWeb reports, VAT-compliant invoicing, and ZATCA/e-invoicing customizations for GCC (UAE & KSA).",
                    "Integrated third-party REST APIs (weather data, payment gateways) and automated routine operations with Scheduled & Server Actions.",
                ],
            },
            {
                "dates": "April 2023 – May 2023",
                "location": "Kozhikode, India",
                "title": "Python Developer Trainee",
                "company": "Orion Infomatics",
                "is_current": False,
                "details": [
                    "Strengthened Python programming, debugging, and problem-solving skills on collaborative backend projects.",
                ],
            },
            {
                "dates": "January 2022 – September 2022",
                "location": "Ernakulam, India",
                "title": "Junior Software Programmer",
                "company": "Soften Technology",
                "is_current": False,
                "details": [
                    "Contributed to backend and frontend web development tasks in coordination with project management teams.",
                ],
            },
        ],
        "education": [
            {
                "dates": "2016 – 2020",
                "degree": "B.E. Electronics & Communication",
                "institution": "CMS College of Engineering and Technology",
                "location": "Coimbatore, India",
                "highlights": [
                    "Led a 3-member team building a Smart Waste Management System (IoT & Embedded Systems) for real-time monitoring and collection optimization.",
                    "Completed Embedded Systems training at Emglitz Technology (2020) covering Embedded C/C++, microcontrollers, and hardware-software integration.",
                    "Built full-stack Django & PostgreSQL foundations (Tourism Assistance Website) followed by Python & REST API training at Soften Technology (2022).",
                ],
            }
        ],
        "internships": [
            {
                "year": "2022",
                "field": "Python Development",
                "organization": "Soften Technology",
                "detail": "Python, Django, REST APIs, backend application development",
            },
            {
                "year": "2020",
                "field": "Embedded Systems",
                "organization": "Emglitz Technology",
                "detail": "Embedded C/C++, microcontrollers, hardware-software integration",
            },
        ],
        "future_goals": [
            {
                "status": "Target Certification",
                "icon": "bi-award",
                "title": "Odoo 20 Certification",
                "description": (
                    "Preparing for official Odoo 20 certification to benchmark 4 years of hands-on "
                    "Odoo v12–v20 functional and technical delivery."
                ),
                "tags": ["Odoo 20", "Certification Goal"],
            },
            {
                "status": "Course & Credential",
                "icon": "bi-stars",
                "title": "Odoo AI Enhancement Course & Certificate",
                "description": (
                    "Completing the Odoo AI Enhancement course and acquiring certification to master "
                    "native AI capabilities and smart ERP automation patterns."
                ),
                "tags": ["Odoo AI", "Course & Certificate"],
            },
            {
                "status": "Agentic AI Deployment",
                "icon": "bi-robot",
                "title": "AI Masterclass & Agentic AI for Odoo Projects",
                "description": (
                    "Attending AI masterclasses and gathering focused Agentic AI knowledge to design "
                    "and deploy tool-calling, workflow-aware AI agents into Odoo-specific projects."
                ),
                "tags": ["AI Masterclass", "Agentic AI", "Odoo Integration"],
            },
        ],
    }

    return render(request, "pages/home.html", context)
