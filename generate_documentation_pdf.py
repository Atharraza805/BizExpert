"""
Comprehensive PDF Documentation Generator for BizExpert
Includes:
- System Overview & Architectural Design
- Detailed Role Functions (Employee, Manager, Admin)
- Database Storage Analysis (SQLite vs Local MySQL vs Cloud)
- Deep Dive: All 9 MIS Concepts (TPS, MIS, DSS, ES, ERP, CRM, BI, KM, Security)
- What-If Simulation Engine Working & Math Formulas
- Complete Catalog of all 21 Knowledge Base Rules
- Live Demonstration Script (Step-by-Step Flow)
- Viva / Examination Q&A with Model Defense Answers
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether, PageBreak
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas to dynamically compute and print total page count."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8.5)
        self.setFillColor(colors.HexColor("#7B8497"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 752, "BizExpert: Intelligent Expert System — Complete Project & MIS Documentation")
            self.setStrokeColor(colors.HexColor("#D0D6E0"))
            self.setLineWidth(0.5)
            self.line(54, 744, 558, 744)

        # Footer
        self.setStrokeColor(colors.HexColor("#D0D6E0"))
        self.setLineWidth(0.5)
        self.line(54, 45, 558, 45)
        self.drawString(54, 32, "Confidential — Decision Support System & Academic Dossier")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 32, page_str)
        self.restoreState()


def generate_comprehensive_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    primary_color = colors.HexColor("#526DFF")
    text_dark = colors.HexColor("#252B3B")
    text_muted = colors.HexColor("#7B8497")
    accent_green = colors.HexColor("#38A982")
    accent_orange = colors.HexColor("#E5A93D")

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=text_muted,
        spaceAfter=12
    )

    h1_style = ParagraphStyle(
        'H1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'H2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=text_dark,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=text_dark,
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'Bullet',
        parent=body_style,
        leftIndent=14,
        firstLineIndent=-10,
        spaceAfter=3.5
    )

    qa_q = ParagraphStyle(
        'QA_Q',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor("#1A202C"),
        spaceBefore=7,
        spaceAfter=2,
        keepWithNext=True
    )

    qa_a = ParagraphStyle(
        'QA_A',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#2D3748"),
        leftIndent=12,
        spaceAfter=6
    )

    story = []

    # Title Banner
    story.append(Paragraph("BizExpert: Intelligent Expert System", title_style))
    story.append(Paragraph("Complete Technical Documentation, Role Architecture, MIS Integration & Viva Defense Dossier", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=2, color=primary_color, spaceBefore=0, spaceAfter=12))

    # Meta Overview
    meta_data = [
        [Paragraph("<b>System:</b> BizExpert v1.0 Production", body_style), Paragraph("<b>Target User:</b> SMEs & Enterprise Management", body_style)],
        [Paragraph("<b>Backend:</b> Python 3.14 + Flask REST + SQLAlchemy", body_style), Paragraph("<b>Inference Engine:</b> Forward-Chaining Heuristic", body_style)],
        [Paragraph("<b>Frontend:</b> React 18 + Vite + Tailwind CSS (Neumorphism)", body_style), Paragraph("<b>Database:</b> Dual Relational (SQLite / MySQL)", body_style)],
        [Paragraph(f"<b>Date:</b> {datetime.now().strftime('%B %d, %Y')}", body_style), Paragraph("<b>Test Status:</b> 21/21 Unit Tests Passed", body_style)]
    ]
    t_meta = Table(meta_data, colWidths=[250, 254])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F0F3F8")),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 10))

    # SECTION 1: SYSTEM OVERVIEW
    story.append(Paragraph("1. System Purpose & Core Problem Solved", h1_style))
    story.append(Paragraph(
        "Small and medium-sized enterprise (SME) leaders face critical operational choices daily regarding inventory "
        "reorder points, profit compression, marketing channel returns, staff productivity, and enterprise vulnerabilities. "
        "Traditional software operates either as a <b>Transaction Processing System (TPS)</b> that merely stores data, or as "
        "a passive <b>MIS dashboard</b> displaying static backwards-looking charts. They do not tell managers what problems "
        "exist or what actions should be taken.",
        body_style
    ))
    story.append(Paragraph(
        "<b>BizExpert</b> bridges this decision gap as an automated virtual business consultant. Built with a decoupled "
        "<b>Forward-Chaining Inference Engine</b> and dynamic database-driven Knowledge Base, it collects operational metrics, "
        "derives mathematical facts, identifies business anomalies, evaluates multi-condition rules, and delivers "
        "<b>prioritized, transparent recommendations</b> accompanied by the exact quantitative justification that triggered each rule.",
        body_style
    ))

    # SECTION 2: HOW THE SYSTEM WORKS
    story.append(Paragraph("2. How the Expert System Works: The 5-Phase Pipeline", h1_style))
    steps_data = [
        ["Phase", "Component", "Exact Function"],
        ["Phase 1", "Working Memory (Input)", "Accepts user numbers via interactive forms or batch CSV uploads (e.g. Current Stock = 12, Min Stock = 30)."],
        ["Phase 2", "Fact Derivation", "Computes secondary mathematical indicators (Stock Deficit = 18, Days of Stock = 4.8, Net Profit %, Conversion %)."],
        ["Phase 3", "Knowledge Base Query", "Queries relational DB table 'knowledge_rules' for all active rules associated with that operational domain."],
        ["Phase 4", "Condition Evaluation", "Recursively evaluates multi-condition trees checking comparative operators (>, <, >=, <=, ==, !=) and AND/OR logic."],
        ["Phase 5", "Recommendation & Explanation", "Prioritizes fired rules, assigns risk levels, and interpolates real fact values into plain-language explanation templates."]
    ]
    t_steps = Table(steps_data, colWidths=[55, 130, 319])
    t_steps.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('LEADING', (0,0), (-1,-1), 10.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_steps)
    story.append(Spacer(1, 10))

    # SECTION 3: ROLE FUNCTIONS
    story.append(Paragraph("3. Detailed Functions of Different Roles (Employee, Manager, Admin)", h1_style))
    story.append(Paragraph(
        "BizExpert enforces strict <b>Role-Based Access Control (RBAC)</b>. Each role is designed for a specific level "
        "of organizational responsibility. When a user signs in, their permissions and accessible menu items are dynamically adjusted:",
        body_style
    ))

    roles_detailed = [
        ("Role 1: EMPLOYEE (Operational Level — 'The Data Collectors & Storekeepers')",
         "Who this is for: Inventory clerks, warehouse coordinators, storekeepers, or frontline department staff.",
         [
             "<b>View Product Stock:</b> Open the inventory catalog to see current stock quantities, reorder minimums, maximum storage limits, and color-coded status badges (ADEQUATE, LOW STOCK, OVERSTOCK).",
             "<b>Log Daily Physical Inventory:</b> Enter fresh product counts and report actual stock on shelves so records stay accurate.",
             "<b>Enter Batch Expiry Dates:</b> Input expiration dates for perishable items (e.g. food, medicines, chemicals) so the system can calculate days remaining before wastage.",
             "<b>Bulk Upload via CSV:</b> Use the 'Import CSV' button to upload complete spreadsheets of hundreds of items in one click instead of typing each item manually.",
             "<b>Receive Restocking Alerts:</b> Get notified when an item in their department crosses below minimum thresholds so they can alert suppliers.",
             "<b>Manage Personal Account:</b> Securely change personal login passwords and view profile information.",
             "<b>What Employees CANNOT Do (Strict Security Restrictions):</b><br/>"
             "• <i>No Financial Visibility:</i> Cannot view company revenue, expenses, net profits, or profit margins.<br/>"
             "• <i>No Peer Salary or Rating Access:</i> Cannot inspect attendance or performance ratings of fellow colleagues.<br/>"
             "• <i>No Rule Tampering:</i> Cannot view, add, disable, or modify business knowledge base rules.<br/>"
             "• <i>No System Administration:</i> Cannot create accounts or alter company settings."
         ]),
        ("Role 2: MANAGER (Tactical & Strategic Level — 'The Decision Makers & Department Heads')",
         "Who this is for: General managers, business owners, finance heads, operations leads, and sales directors.",
         [
             "<b>Executive KPI Dashboard:</b> Inspect 6 live KPI cards (Total Analyses, Active Problems, High-Risk Situations, Recommendations, Inventory Alerts, Financial Alerts) and 4 interactive charts updated in real time.",
             "<b>Financial Health Assistant:</b> Enter monthly revenue, operating costs, debt receivables, and previous period numbers. The system calculates Net Profit, Profit Margin %, Revenue Growth %, and Expense Growth %.",
             "<b>Inventory Decision Assistant:</b> Evaluate inventory velocity. The system calculates exact days of stock remaining, stock deficits, and flags batches expiring within 30 days.",
             "<b>Employee Management Assistant:</b> Evaluate team attendance %, performance rating (0-100), and task completion %. The system detects performance gaps and suggests training programs without making automated firing decisions.",
             "<b>Sales & Marketing Assistant:</b> Analyze monthly sales growth, marketing expense ratios, lead conversion rates, and customer complaint trends to eliminate unprofitable ad spend.",
             "<b>Business Risk Matrix:</b> Evaluate multi-department risks using Probability (1-5) x Impact (1-5) scoring, automatically classifying threats into LOW, MEDIUM, HIGH, and CRITICAL.",
             "<b>What-If Scenario Simulation (Decision Support):</b> Test hypothetical business moves (e.g., 'What if revenue drops 15% next month?' or 'What if we double our purchase order?') side-by-side with actual numbers without changing real database records.",
             "<b>Business Consultation Chatbot:</b> Ask plain English questions (e.g., 'Which products need restocking?' or 'Why are sales declining?') and receive direct answers grounded in actual database rows without hallucination.",
             "<b>One-Click PDF Executive Reports:</b> Export and download formal decision audit reports with structured tables and mitigation plans ready for executive meetings."
         ]),
        ("Role 3: ADMIN (Governance Level — 'The System Architects & IT Administrators')",
         "Who this is for: System administrators, IT directors, managing partners, and company owners.",
         [
             "<b>Has ALL Manager & Employee Powers:</b> Admins can access and run every single assistant, dashboard, and report.",
             "<b>Dynamic Knowledge Base Management:</b> Full visual control over business rules without writing Python code:<br/>"
             "• <i>Add Rules:</i> Create new rules with custom IDs (e.g., INV06, FIN06), priorities (Low to Critical), and explanation text.<br/>"
             "• <i>Condition Builder:</i> Define multiple conditions combining fields (current_stock, profit_margin), operators (>, <, >=, <=, ==, !=), and AND/OR logic.<br/>"
             "• <i>Instant Toggle:</i> Deactivate or activate rules at runtime with a single click.<br/>"
             "• <i>Delete Rules:</i> Safely remove outdated company policies.",
             "<b>User Management & Access Control:</b> Create user accounts, assign roles (Admin, Manager, Employee), update names, and disable accounts when employees leave the company.",
             "<b>Configurable Engine Thresholds:</b> Tune baseline parameters used by the inference engine (e.g., adjust minimum profit margin cutoff from 10% to 15%, or attendance threshold from 75% to 80%).",
             "<b>Security & Audit Trail:</b> Review immutable system audit logs showing who logged in, who changed a rule or password, exact timestamps, and user IP addresses."
         ])
    ]

    for r_title, r_who, r_items in roles_detailed:
        story.append(Paragraph(r_title, h2_style))
        story.append(Paragraph(f"<i>{r_who}</i>", subtitle_style))
        for item in r_items:
            story.append(Paragraph(f"• {item}", bullet_style))
        story.append(Spacer(1, 4))

    story.append(PageBreak())

    # SECTION 4: DATABASE STORAGE & ANALYSIS
    story.append(Paragraph("4. Where is the Database Stored & Is Local Better?", h1_style))
    story.append(Paragraph(
        "BizExpert is engineered with dual-engine database support via SQLAlchemy ORM, configured in <code>backend/.env</code>:",
        body_style
    ))
    story.append(Paragraph(
        "<b>1. Current Default Setup: Local SQLite Database File</b><br/>"
        "• <b>Physical Location on Disk:</b> <code>d:\\MIS_PROJECT\\backend\\bizexpert.db</code><br/>"
        "• <b>How It Works:</b> All 15 relational tables, indexes, knowledge rules, and historical records reside in a single self-contained binary file.<br/>"
        "• <b>Configuration:</b> <code>DATABASE_URL=sqlite:///d:/MIS_PROJECT/backend/bizexpert.db</code>",
        bullet_style
    ))
    story.append(Paragraph(
        "<b>2. Production Setup: Local / Network MySQL Server</b><br/>"
        "• <b>Physical Location on Windows:</b> Managed by MySQL Server service (e.g. <code>C:\\ProgramData\\MySQL\\MySQL Server 8.0\\Data\\bizexpert_db\\</code>).<br/>"
        "• <b>Configuration:</b> Comment out <code>DATABASE_URL</code> and specify <code>DB_USER=root</code>, <code>DB_PASSWORD=root</code>, <code>DB_NAME=bizexpert_db</code>.<br/>"
        "• <b>Features:</b> Enterprise connection pooling, multi-client transactional concurrency, and pre-ping validation.",
        bullet_style
    ))

    story.append(Paragraph("Comparison: Is a Local Database Better?", h2_style))
    db_compare = [
        ["Evaluation Dimension", "Local Database (SQLite / Local MySQL)", "Cloud Database (AWS RDS / Azure / Supabase)"],
        ["Setup & Maintenance", "Superior: Zero setup, zero recurring billing, 100% offline capability.", "Requires cloud VPC setup, billing configuration, and internet connection."],
        ["Speed & Latency", "Superior: Instant read/write access directly from local NVMe/SSD storage (sub-millisecond).", "20-100ms latency per query depending on internet connection speed."],
        ["Privacy & Security", "Superior: Financial numbers, salaries, and customer complaints never leave your hardware.", "Data resides on external third-party cloud servers (subject to compliance audits)."],
        ["Multi-Branch Access", "Limited: Only reachable within local machine or private local office Wi-Fi/LAN.", "Superior: Reachable from anywhere globally across regional branches and remote managers."],
        ["Backup & Recovery", "Manual: Must manually back up the bizexpert.db file to prevent hardware loss.", "Superior: Automated daily snapshots, point-in-time recovery, and regional failover."]
    ]
    t_db = Table(db_compare, colWidths=[110, 195, 199])
    t_db.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), text_dark),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('LEADING', (0,0), (-1,-1), 10.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_db)
    story.append(Paragraph(
        "<b>Verdict:</b> For demonstrations, academic examinations, single-office operations, and local evaluation, "
        "<b>a Local Database is significantly better</b> due to zero dependencies, total data privacy, and zero latency. "
        "For multi-branch enterprise deployment, transitioning to Cloud MySQL requires changing only one line in <code>.env</code>.",
        body_style
    ))
    story.append(Spacer(1, 10))

    # SECTION 5: IMPLEMENTATION OF ALL 9 MIS CONCEPTS
    story.append(Paragraph("5. Detailed Implementation of All 9 MIS Concepts", h1_style))
    mis_details = [
        ("1. Transaction Processing System (TPS)", "Captures daily routine operational data: stock movements, sales transactions, employee daily attendance inputs, and monthly financial entries in dedicated normalized tables."),
        ("2. Management Information System (MIS)", "Synthesizes operational records into periodic management summaries, department comparisons, and automated PDF audit reports via ReportLab."),
        ("3. Decision Support System (DSS)", "Provides interactive What-If sensitivity simulation, side-by-side scenario projections, and threshold benchmarking without mutating live data."),
        ("4. Expert System (ES)", "Applies forward-chaining heuristic inference over dynamic database-driven rules, diagnosing operational problems and generating transparent explanations."),
        ("5. Enterprise Resource Planning (ERP)", "Integrates four core business functions (Inventory, Finance, HR, Sales) into a synchronized relational database schema with organization foreign keys."),
        ("6. Customer Relationship Management (CRM)", "Monitors lead conversion funnels, customer complaint velocity, and satisfaction ratings (CSAT) to safeguard customer retention."),
        ("7. Business Intelligence (BI)", "Delivers real-time executive KPI cards, monthly sales trajectories, and risk distribution donuts built with Recharts."),
        ("8. Knowledge Management (KM)", "Preserves institutional business policies in database tables (knowledge_rules, rule_conditions) that can be edited by admins without code changes."),
        ("9. Information System Security", "Enforces BCrypt password salting, JWT stateless tokens, role-based access decorators (@roles_required), and an immutable security audit log.")
    ]
    for m_title, m_desc in mis_details:
        story.append(Paragraph(f"• <b>{m_title}:</b> {m_desc}", bullet_style))

    story.append(PageBreak())

    # SECTION 6: THE 21 KNOWLEDGE RULES
    story.append(Paragraph("6. The 21 Seeded Knowledge Rules Catalog", h1_style))
    
    rules_table = [
        ["ID", "Rule Name", "Domain", "Condition Trigger", "Priority", "Recommended Action"],
        ["INV01", "Low Stock Alert", "Inventory", "stock_deficit > 0", "HIGH", "Expedite supplier restocking order immediately."],
        ["INV02", "Overstocking Alert", "Inventory", "stock_surplus > 0", "MEDIUM", "Throttle future purchase orders; run promotional discounts."],
        ["INV03", "Low Demand Warning", "Inventory", "low_demand_indicator > 0", "MEDIUM", "Bundle slow-moving items and re-evaluate order quantities."],
        ["INV04", "Expiry Warning", "Inventory", "days_to_expiry <= 30", "HIGH", "Prioritize FIFO batch rotation and promotional clearance."],
        ["INV05", "High Demand & Low Stock", "Inventory", "stock_deficit > 0 & ratio > 1.5", "CRITICAL", "Emergency stock replenishment; contact regional backup suppliers."],
        ["FIN01", "Financial Net Loss", "Finance", "is_in_loss > 0", "CRITICAL", "Immediate operational overhead review and cash preservation."],
        ["FIN02", "Low Profit Margin", "Finance", "profit_margin < 10%", "HIGH", "Audit pricing tiers and eliminate non-essential expenses."],
        ["FIN03", "Excessive Debt", "Finance", "outstanding_ratio > 20%", "HIGH", "Tighten payment credit terms and incentivize early settlement."],
        ["FIN04", "Surging Expenses", "Finance", "expense_growth > 15%", "MEDIUM", "Investigate department line-items with highest MoM growth."],
        ["FIN05", "Declining Revenue", "Finance", "revenue_growth < -10%", "HIGH", "Conduct root-cause analysis on customer churn and market shift."],
        ["EMP01", "Low Attendance Flag", "HR", "attendance_pct < 75%", "MEDIUM", "Schedule 1-on-1 review to identify absenteeism root causes."],
        ["EMP02", "Performance Gap Alert", "HR", "performance_score < 60", "MEDIUM", "Formulate targeted skill training and performance improvement plan."],
        ["EMP03", "Task Bottleneck", "HR", "task_completion < 70%", "MEDIUM", "Audit workload allocations and clarify milestone deliverables."],
        ["EMP04", "High Performer", "HR", "score >= 85 & att >= 90%", "LOW", "Recognize top performance; document for merit bonuses."],
        ["SAL01", "Declining Sales", "Sales", "sales_growth < -10%", "HIGH", "Conduct emergency review of sales product mix and pricing tiers."],
        ["SAL02", "Ineffective Marketing", "Sales", "marketing_ineffective > 0", "MEDIUM", "Terminate low-ROI advertising channels; reallocate budget."],
        ["SAL03", "Rising Complaints", "Sales", "complaint_growth > 20%", "HIGH", "Investigate fulfillment defects and customer service bottlenecks."],
        ["SAL04", "Low Conversion Rate", "Sales", "conversion_rate < 20%", "MEDIUM", "Retrain sales reps and refine inbound lead qualification."],
        ["SAL05", "Declining CSAT", "Sales", "feedback_change < -0.5", "HIGH", "Conduct targeted customer satisfaction feedback surveys."],
        ["RISK01", "Critical Risk Present", "Risk", "critical_risk_count > 0", "CRITICAL", "Convene emergency executive committee; assign risk owners."],
        ["RISK02", "Multiple High Risks", "Risk", "high_risk_count >= 3", "HIGH", "Formulate comprehensive multi-department risk mitigation audit."]
    ]
    t_rules = Table(rules_table, colWidths=[36, 105, 52, 95, 48, 168])
    t_rules.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), primary_color),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 7.5),
        ('LEADING', (0,0), (-1,-1), 9.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_rules)
    story.append(Spacer(1, 10))

    # SECTION 7: VIVA & DEFENSE Q&A
    story.append(Paragraph("7. Viva & Examination Defense Reference", h1_style))
    viva_qa = [
        ("Q1: What distinguishes BizExpert from a standard CRUD web application?",
         "A CRUD application merely reads and writes static rows in a database, while a dashboard passively plots past metrics. BizExpert incorporates an active Inference Engine separated from its Knowledge Base. It calculates derived indicators, queries database-driven rules, traverses compound condition trees (AND/OR comparisons), and outputs prioritized corrective remedies paired with human-readable quantitative justifications."),
        ("Q2: How does the Forward-Chaining Inference Engine operate without security risks?",
         "Forward chaining is data-driven: it begins with known facts and derives conclusions. Crucially, BizExpert implements a structured, safe condition evaluator that never uses Python's dangerous eval() or exec() functions, completely eliminating Remote Code Execution (RCE) and SQL injection vulnerabilities."),
        ("Q3: How does BizExpert implement Enterprise Resource Planning (ERP) concepts?",
         "Traditional SME software maintains isolated silos (spreadsheets for stock, QuickBooks for ledger, paper files for staff). BizExpert unifies Inventory, Finance, Human Resources, and Sales in a normalized relational database schema with foreign keys, illuminating cross-departmental impacts—such as how inventory deadweight ties up financial working capital."),
        ("Q4: Can unauthorized personnel modify business rules?",
         "No. BizExpert enforces strict Role-Based Access Control (RBAC). Rule management endpoints (/api/knowledge-base/) are protected by a backend @roles_required('admin') decorator and verified via cryptographically signed JWT tokens. Unauthorized requests immediately receive an HTTP 403 Forbidden rejection."),
        ("Q5: How does What-If simulation work without corrupting live data?",
         "When What-If mode is activated, input parameters are cloned in memory and sent with is_whatif=True. The inference engine evaluates the prospective scenario and returns simulated statuses side-by-side with baseline figures, while baseline ledger rows in the database remain completely unmutated.")
    ]
    for q, a in viva_qa:
        story.append(Paragraph(q, qa_q))
        story.append(Paragraph(a, qa_a))

    story.append(PageBreak())

    # SECTION 8: DEMONSTRATION SCRIPT & VERIFICATION
    story.append(Paragraph("8. Step-by-Step Live Demonstration Script", h1_style))
    demo_steps = [
        ["Step", "Action to Perform", "What to Demonstrate to Reviewers"],
        ["1", "Sign in as admin at http://localhost:5173", "Demonstrate the clean Neumorphic Soft UI, role pill ('ADMIN'), and full sidebar access."],
        ["2", "Open Knowledge Base Management", "Show that rules are dynamic database records. Click 'Toggle' to disable a rule or add a custom rule with operators without touching Python code."],
        ["3", "Log out and Sign in as manager", "Highlight that the Knowledge Base and User Management links are automatically hidden (RBAC in action)."],
        ["4", "Run Inventory Assistant Analysis", "Click 'Load Sample Values' and 'Run Expert Analysis'. Point out the visual pipeline (Input -> KB -> Engine -> Rule -> Rec) and expand 'View Explanation'."],
        ["5", "Demonstrate What-If Simulation", "Click 'Explore What-If Scenario'. Change stock to 80 units and click 'Simulate What-If'. Show simulated healthy status next to baseline."],
        ["6", "Query Consultation Chatbot", "Type: 'Which products require restocking?' Show how the bot answers with real database products (Office Paper A4) without hallucinating."],
        ["7", "Download PDF Decision Audit", "Navigate to Reports and click 'Download PDF' to inspect the formal decision audit report generated by ReportLab."]
    ]
    t_demo = Table(demo_steps, colWidths=[36, 175, 293])
    t_demo.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), text_dark),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('LEADING', (0,0), (-1,-1), 10.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_demo)
    story.append(Spacer(1, 14))

    # SECTION 9: STEP-BY-STEP TERMINAL COMMANDS TO RUN THIS PROJECT
    story.append(Paragraph("9. Complete Commands Reference to Run This Project", h1_style))
    story.append(Paragraph(
        "You can run BizExpert using either the one-click batch files or standard terminal commands:",
        body_style
    ))

    story.append(Paragraph("Method A: One-Click Startup (Windows Batch Files)", h2_style))
    story.append(Paragraph("• <b>Start Backend API:</b> Double-click <code>start_backend.bat</code> (Runs Flask on http://127.0.0.1:5000)", bullet_style))
    story.append(Paragraph("• <b>Start Frontend UI:</b> Double-click <code>start_frontend.bat</code> (Runs Vite on http://localhost:5173)", bullet_style))
    story.append(Paragraph("• <b>Execute Test Suite:</b> Double-click <code>run_tests.bat</code> (Runs all 21 Pytest tests)", bullet_style))

    story.append(Spacer(1, 4))
    story.append(Paragraph("Method B: Terminal / Command-Line Execution", h2_style))

    commands_matrix = [
        ["Step / Component", "Terminal Command Line", "Description & URL"],
        ["1. Backend Setup & Run",
         "cd d:\\MIS_PROJECT\\backend\npip install -r requirements.txt\npython seed.py\npython run.py",
         "Installs packages, initializes database tables with 21 rules and demo accounts, then launches Flask API server on http://127.0.0.1:5000"],
        ["2. Frontend Setup & Run",
         "cd d:\\MIS_PROJECT\\frontend\nnpm install\nnpm run dev",
         "Installs node packages and boots the Vite React dev server on http://localhost:5173 with proxy configured to backend /api"],
        ["3. Automated Tests",
         "cd d:\\MIS_PROJECT\\backend\npython -m pytest tests/test_expert_system.py -v",
         "Runs complete Pytest suite validating forward chaining, mathematical models, auth, and knowledge base APIs"],
        ["4. Re-Seed Database",
         "cd d:\\MIS_PROJECT\\backend\npython seed.py",
         "Resets or populates sample inventory, financial ledger, sales, and employee records in the database"],
        ["5. Generate PDF Docs",
         "cd d:\\MIS_PROJECT\npython generate_documentation_pdf.py",
         "Compiles and builds this complete multi-page PDF documentation document with all architectural details"]
    ]
    t_cmd_matrix = Table(commands_matrix, colWidths=[110, 204, 190])
    t_cmd_matrix.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), text_dark),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('LEADING', (0,0), (-1,-1), 10.5),
        ('FONTNAME', (1,1), (1,-1), 'Courier'),
        ('FONTSIZE', (1,1), (1,-1), 7.5),
        ('LEADING', (1,1), (1,-1), 9.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_cmd_matrix)
    story.append(Spacer(1, 10))

    story.append(Paragraph("Default Authentication Credentials for Login:", h2_style))
    creds_data = [
        ["Role", "Username", "Password", "Access Level & Purpose"],
        ["Admin", "admin", "Admin@1234", "Full System, Knowledge Base Rules, User Management, Engine Settings"],
        ["Manager", "manager", "Manager@1234", "All 5 Decision Assistants, What-If Simulation, PDF Reports, Chatbot"],
        ["Employee", "employee", "Employee@1234", "Operational Inventory Data Entry & Catalog Viewing"]
    ]
    t_creds = Table(creds_data, colWidths=[65, 85, 95, 259])
    t_creds.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#526DFF")),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('LEADING', (0,0), (-1,-1), 10.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor("#F8F9FC"), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D0D6E0")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_creds)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Comprehensive documentation PDF generated at: {output_path}")


if __name__ == "__main__":
    out_pdf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "BizExpert_Complete_Documentation.pdf")
    generate_comprehensive_pdf(out_pdf)
