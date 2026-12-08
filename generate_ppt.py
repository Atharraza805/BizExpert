import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 widescreen layout
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Clean, human/student-friendly color palette
    NAVY = RGBColor(26, 54, 93)       # #1A365D - Professional navy title
    BLUE = RGBColor(49, 130, 206)     # #3182CE - Accent blue
    DARK_TEXT = RGBColor(45, 55, 72)  # #2D3748 - Main body text
    MUTED_TEXT = RGBColor(113, 128, 150) # Subtitles
    CARD_BG = RGBColor(247, 250, 252) # Light card background
    BORDER_COLOR = RGBColor(226, 232, 240)
    WHITE = RGBColor(255, 255, 255)
    GREEN = RGBColor(40, 167, 69)

    blank_layout = prs.slide_layouts[6] # Blank slide layout

    def add_header(slide, title_text, category_text=None):
        # Top banner line
        top_line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.04)
        )
        top_line.fill.solid()
        top_line.fill.fore_color.rgb = BLUE
        top_line.line.color.rgb = BLUE

        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.65), Inches(11.733), Inches(1.0))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        if category_text:
            p_cat = tf.paragraphs[0]
            p_cat.text = category_text.upper()
            p_cat.font.size = Pt(11)
            p_cat.font.bold = True
            p_cat.font.color.rgb = BLUE
            p_cat.font.name = "Arial"
            p_title = tf.add_paragraph()
        else:
            p_title = tf.paragraphs[0]

        p_title.text = title_text
        p_title.font.size = Pt(26)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY
        p_title.font.name = "Arial"

    def add_footer(slide, current_slide, total_slides=15):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11.733), Inches(0.4))
        tf = footer_box.text_frame
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = f"BizExpert — Management Information System Project  |  Slide {current_slide} of {total_slides}"
        p.font.size = Pt(10)
        p.font.color.rgb = MUTED_TEXT
        p.font.name = "Arial"

    # ==========================================
    # SLIDE 1: Title Slide
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    # Background accent card
    bg_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.333), Inches(5.1))
    bg_card.fill.solid()
    bg_card.fill.fore_color.rgb = CARD_BG
    bg_card.line.color.rgb = BORDER_COLOR
    bg_card.line.width = Pt(1.5)

    # Accent decorative bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.2), Inches(1.8), Inches(1.2), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(2.2), Inches(2.1), Inches(8.9), Inches(3.8))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "BizExpert"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.font.name = "Arial"

    p2 = tf1.add_paragraph()
    p2.text = "An Intelligent Expert System for Business Decision Support"
    p2.font.size = Pt(20)
    p2.font.color.rgb = BLUE
    p2.font.name = "Arial"
    p2.space_before = Pt(8)

    p3 = tf1.add_paragraph()
    p3.text = "A complete Management Information System (MIS) with an automated rule-based consultant engine for small and medium enterprises."
    p3.font.size = Pt(14)
    p3.font.color.rgb = DARK_TEXT
    p3.font.name = "Arial"
    p3.space_before = Pt(24)

    p4 = tf1.add_paragraph()
    p4.text = "Presented for: MIS Course Project  |  Tech Stack: Python Flask, React, SQLite / MySQL"
    p4.font.size = Pt(12)
    p4.font.color.rgb = MUTED_TEXT
    p4.font.name = "Arial"
    p4.space_before = Pt(28)

    # ==========================================
    # SLIDE 2: What is BizExpert?
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "What is BizExpert?", "Project Introduction")
    add_footer(s2, 2)

    # 2 Column layout
    # Left Box: The Concept
    left_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    left_box.fill.solid()
    left_box.fill.fore_color.rgb = CARD_BG
    left_box.line.color.rgb = BORDER_COLOR
    tf = left_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "A Virtual Business Consultant"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    points_left = [
        "BizExpert is an AI-inspired business software built for SMEs.",
        "It doesn't just show numbers — it thinks and advises like an expert.",
        "It acts like hiring a senior consultant in Inventory, Finance, HR, Sales, and Risk management.",
        "Simple web interface accessible by staff on phone or PC."
    ]
    for pt in points_left:
        p = tf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(12)

    # Right Box: Core Capabilities
    right_box = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    right_box.fill.solid()
    right_box.fill.fore_color.rgb = CARD_BG
    right_box.line.color.rgb = BORDER_COLOR
    tf = right_box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "Core Capabilities at a Glance"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    points_right = [
        "Rule-Based Reasoning: 21 pre-installed expert rules that evaluate real company numbers.",
        "Actionable Recommendations: Clear 'Do This Next' steps with priority levels (Critical, Warning, Info).",
        "Interactive Simulations: Test 'What-If' scenarios before spending money or hiring staff.",
        "Exportable PDF Reports: Instant audit-ready executive summaries for board meetings."
    ]
    for pt in points_right:
        p = tf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(12)

    # ==========================================
    # SLIDE 3: The Problem We Solved
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "The Problem: Why Traditional Software Fails", "Business Background")
    add_footer(s3, 3)

    # Comparison of 3 cards
    card_w = Inches(3.64)
    gap = Inches(0.4)
    top_pos = Inches(1.8)
    height = Inches(4.8)

    cards_data = [
        ("Traditional ERP / Excel", "Lots of Data, No Insights", [
            "Stores thousands of daily transaction rows.",
            "Managers drown in spreadsheets without seeing patterns.",
            "Requires manual calculation of margins and reorder points.",
            "Critical stock-outs or cash crunches are discovered too late."
        ], RGBColor(220, 53, 69)),
        ("Standard BI Dashboards", "Charts Without Explanations", [
            "Shows beautiful colorful graphs and pie charts.",
            "Shows that sales dropped 15%, but not WHY.",
            "Does not tell the manager what specific action to take.",
            "Still requires high business expertise to interpret."
        ], RGBColor(255, 153, 0)),
        ("BizExpert Solution", "Diagnosis + Direct Solution", [
            "Combines raw data with business intelligence.",
            "Identifies the root cause automatically using rules.",
            "Provides an exact step-by-step prescription.",
            "Enables non-expert managers to make expert decisions."
        ], RGBColor(40, 167, 69))
    ]

    for idx, (title, sub, bullets, accent) in enumerate(cards_data):
        x = Inches(0.8) + idx * (card_w + gap)
        box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, top_pos, card_w, height)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = accent
        box.line.width = Pt(2)

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.3); tf.margin_right = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = accent
        p_sub.space_before = Pt(4)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(12)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(10)

    # ==========================================
    # SLIDE 4: How It Works (The Expert System)
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "How It Works: Forward-Chaining Inference", "Core Mechanism")
    add_footer(s4, 4)

    # 4 horizontal steps
    step_w = Inches(2.65)
    step_gap = Inches(0.38)
    step_h = Inches(4.5)
    steps = [
        ("Step 1: Input Data", "Operational Records", [
            "Staff enters inventory counts.",
            "Sales and expenses logged.",
            "Employee hours and payroll recorded.",
            "Or bulk uploaded via CSV."
        ]),
        ("Step 2: Fact Extraction", "Engine Calculation", [
            "Inference engine runs backend analysis.",
            "Calculates: Days of Inventory, Quick Ratio, Burn Rate, Turnover, etc.",
            "Creates working memory facts."
        ]),
        ("Step 3: Rule Matching", "Knowledge Base", [
            "Compares facts against 21 active IF-THEN rules.",
            "Forward-chaining matches criteria.",
            "Conflict resolution prioritizes highest risk rules first."
        ]),
        ("Step 4: Decision Output", "Actionable Advice", [
            "Displays findings on web UI.",
            "Gives exact recommended action.",
            "Categorized by severity: High/Med/Low.",
            "Generates PDF report on demand."
        ])
    ]

    for idx, (title, sub, bullets) in enumerate(steps):
        x = Inches(0.8) + idx * (step_w + step_gap)
        box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(2.0), step_w, step_h)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR

        # Header bar in box
        hbar = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(2.0), step_w, Inches(0.08))
        hbar.fill.solid()
        hbar.fill.fore_color.rgb = BLUE
        hbar.line.fill.background()

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25); tf.margin_top = Inches(0.3); tf.margin_right = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(10)
        p_sub.font.bold = True
        p_sub.font.color.rgb = BLUE
        p_sub.space_before = Pt(3)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(8)

    # ==========================================
    # SLIDE 5: 3 Types of Users (Role-Based Access)
    # ==========================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "User Roles & Security: Role-Based Access Control", "Access Security")
    add_footer(s5, 5)

    # 3 user role cards
    r_w = Inches(3.64)
    r_gap = Inches(0.4)
    roles = [
        ("Employee", "Operational Frontline", [
            "Target: Warehouse staff, sales clerks, cashiers.",
            "Focus: Daily data entry and viewing stock status.",
            "Can view inventory & restock alerts.",
            "Can submit daily stock counts & upload CSVs.",
            "STRICT PRIVACY: Blocked from finance, payroll, and profit data."
        ], RGBColor(108, 117, 125)),
        ("Manager", "Tactical & Strategic Decision Maker", [
            "Target: Branch managers, department heads, owners.",
            "Full access to KPI dashboards and charts.",
            "Can run all 5 Expert Decision Assistants.",
            "Access to interactive 'What-If' Simulation tool.",
            "Can ask questions to the AI Business Assistant bot.",
            "Generates and downloads formal PDF reports."
        ], BLUE),
        ("Administrator", "System & Knowledge Master", [
            "Target: IT administrators, senior directors.",
            "Everything a Manager can do + total system governance.",
            "Knowledge Base Manager: Add, edit, or toggle rules without writing any code.",
            "User Management: Create staff logins & reset passwords.",
            "Security Audit Logs: Track every login and change."
        ], NAVY)
    ]

    for idx, (role_name, role_sub, bullets, col) in enumerate(roles):
        x = Inches(0.8) + idx * (r_w + r_gap)
        box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), r_w, Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = col
        box.line.width = Pt(2)

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.3); tf.margin_right = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = role_name
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = col

        p_sub = tf.add_paragraph()
        p_sub.text = role_sub
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = MUTED_TEXT
        p_sub.space_before = Pt(4)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(12)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(10)

    # ==========================================
    # SLIDE 6: Employee Role Detailed
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Role 1: Employee Workflow & Boundaries", "Roles Deep Dive")
    add_footer(s6, 6)

    # Left box: What they do
    b_left = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    b_left.fill.solid()
    b_left.fill.fore_color.rgb = CARD_BG
    b_left.line.color.rgb = BORDER_COLOR
    tf = b_left.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "What an Employee Can Do"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    emp_allowed = [
        "View Inventory List: Search SKU, product name, quantity, and reorder levels.",
        "Submit Stock Count: Record physical items counted at the end of the day.",
        "Receive Stock Alerts: Warning badges show when an item drops below safety stock.",
        "Bulk CSV Upload: Upload daily supplier shipments via CSV file.",
        "Personal Security: Update own profile and change login password."
    ]
    for pt in emp_allowed:
        p = tf.add_paragraph()
        p.text = "✔ " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(11)

    # Right box: What they CANNOT do (Security)
    b_right = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    b_right.fill.solid()
    b_right.fill.fore_color.rgb = CARD_BG
    b_right.line.color.rgb = RGBColor(220, 53, 69)
    b_right.line.width = Pt(1.5)
    tf = b_right.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "Security Restrictions (Zero Breach)"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RGBColor(220, 53, 69)

    emp_blocked = [
        "NO Financial Data: Cannot see cash flow, margins, expenses, or profit.",
        "NO HR / Payroll Data: Cannot see coworker salaries, performance scores, or turnover.",
        "NO Rule Modification: Cannot alter business logic or trigger limits.",
        "NO User Management: Cannot create, edit, or unlock user accounts.",
        "Automatic Enforcement: API tokens automatically reject unauthorized attempts."
    ]
    for pt in emp_blocked:
        p = tf.add_paragraph()
        p.text = "✖ " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(11)

    # ==========================================
    # SLIDE 7: Manager Role Detailed
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Role 2: Manager — Decision Support Hub", "Roles Deep Dive")
    add_footer(s7, 7)

    # 4 feature cards in a 2x2 grid
    grid_w = Inches(5.6)
    grid_h = Inches(2.25)
    mgr_grid = [
        ("Executive Dashboard & KPIs", [
            "Real-time summary cards: Total Revenue, Gross Margin, Low Stock Items, Cash Position.",
            "Interactive charts powered by Recharts."
        ], Inches(0.8), Inches(1.8)),
        ("5 Decision Support Assistants", [
            "Inventory, Finance, HR, Sales, and Risk analysis.",
            "Automated diagnoses with priority ranking (Critical, Warning, Good)."
        ], Inches(6.8), Inches(1.8)),
        ("Interactive What-If Simulation", [
            "Test hypothetical changes: 'What if sales increase 20%?', 'What if raw material costs rise 10%?'.",
            "Instantly predicts net profit and cash flow impact."
        ], Inches(0.8), Inches(4.35)),
        ("Chatbot & Formal PDF Reports", [
            "Ask business questions directly to the system chatbot.",
            "1-Click PDF export with clean executive tables for board presentations."
        ], Inches(6.8), Inches(4.35))
    ]

    for title, bullets, gx, gy in mgr_grid:
        box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, gx, gy, grid_w, grid_h)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.25); tf.margin_right = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = NAVY

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(5)

    # ==========================================
    # SLIDE 8: Admin Role Detailed
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Role 3: Admin — Total System Governance", "Roles Deep Dive")
    add_footer(s8, 8)

    # 3 horizontal columns
    adm_w = Inches(3.64)
    adm_data = [
        ("Knowledge Base Manager", "No Coding Required!", [
            "View all 21 active business rules.",
            "Toggle rules ON or OFF with a single switch.",
            "Edit rule thresholds (e.g., change safety stock from 10 to 20 units).",
            "Add entirely new rules through a simple web form."
        ]),
        ("User & Account Control", "Access Security", [
            "Create new staff accounts.",
            "Assign roles (Employee, Manager, Admin).",
            "Deactivate accounts or force password resets.",
            "Role permissions update immediately across the app."
        ]),
        ("Security Audit & Settings", "Compliance & Monitoring", [
            "View full audit logs of user logins and actions.",
            "Track who changed what rule and when.",
            "Manage system parameters and database backup preferences.",
            "Enforce strict enterprise data governance."
        ])
    ]

    for idx, (title, sub, bullets) in enumerate(adm_data):
        x = Inches(0.8) + idx * (adm_w + Inches(0.4))
        box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), adm_w, Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = NAVY
        box.line.width = Pt(1.5)

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.3); tf.margin_right = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = BLUE
        p_sub.space_before = Pt(4)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(12)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(10)

    # ==========================================
    # SLIDE 9: The 5 Expert Modules
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "The 5 Expert Decision Modules", "System Architecture")
    add_footer(s9, 9)

    # 5 cards layout
    m_w = Inches(2.18)
    m_gap = Inches(0.2)
    modules = [
        ("1. Inventory", [
            "Monitors stock levels & reorder points.",
            "Flags dead stock & expiring goods.",
            "Prevents stock-out emergencies."
        ]),
        ("2. Financial", [
            "Evaluates gross & net profit margins.",
            "Tracks cash flow & operating burn rate.",
            "Flags high overhead and debt ratios."
        ]),
        ("3. Employee / HR", [
            "Analyzes employee turnover rate.",
            "Identifies high-performing staff.",
            "Monitors training gaps & morale."
        ]),
        ("4. Sales & Marketing", [
            "Analyzes customer acquisition costs.",
            "Tracks conversion rates & top products.",
            "Pinpoints declining sales channels."
        ]),
        ("5. Risk Analysis", [
            "Assesses credit risk & supplier reliability.",
            "Evaluates operational vulnerability.",
            "Generates early danger warnings."
        ])
    ]

    for idx, (title, bullets) in enumerate(modules):
        x = Inches(0.8) + idx * (m_w + m_gap)
        box = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), m_w, Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR

        # Header bar
        bar = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.8), m_w, Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = BLUE
        bar.line.fill.background()

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2); tf.margin_top = Inches(0.25); tf.margin_right = Inches(0.2)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = NAVY

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(11)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(10)

    # ==========================================
    # SLIDE 10: Knowledge Base & Rules
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "The Knowledge Base: How Rules Work", "Expert Engine")
    add_footer(s10, 10)

    # Left: Explanation
    kb_left = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    kb_left.fill.solid()
    kb_left.fill.fore_color.rgb = CARD_BG
    kb_left.line.color.rgb = BORDER_COLOR
    tf = kb_left.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "How Business Logic is Stored"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    kb_pts = [
        "21 Seeded Rules: Covering all 5 operational pillars of an SME.",
        "Rule Structure: IF [Condition] THEN [Diagnosis] WITH [Action].",
        "Deterministic Logic: 100% explainable — no 'hallucinations' or AI guesswork.",
        "Conflict Resolution: Uses priority ranking (Critical = 1, Warning = 2, Info = 3) to alert the most dangerous issue first.",
        "Dynamic: New rules can be added in real time by Admins."
    ]
    for pt in kb_pts:
        p = tf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12.5)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(10)

    # Right: Concrete Examples
    kb_right = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    kb_right.fill.solid()
    kb_right.fill.fore_color.rgb = CARD_BG
    kb_right.line.color.rgb = BLUE
    kb_right.line.width = Pt(1.5)
    tf = kb_right.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "Real Rule Examples from the System"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    examples = [
        ("Rule INV01 (Stock Out Alert):", "IF current_stock <= reorder_level\nTHEN 'Immediate Stockout Risk'\nACTION: 'Generate reorder PO to primary supplier.'"),
        ("Rule FIN02 (Cash Burn Crisis):", "IF monthly_expenses > monthly_revenue AND cash_runway < 2 months\nTHEN 'Imminent Cash Flow Emergency'\nACTION: 'Freeze non-essential expenses and expedite receivables.'"),
        ("Rule EMP03 (Turnover Warning):", "IF annual_turnover_rate > 25%\nTHEN 'High Staff Churn Risk'\nACTION: 'Conduct exit interviews and review market wage benchmarks.'")
    ]
    for ex_t, ex_c in examples:
        p = tf.add_paragraph()
        p.text = ex_t
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p.space_before = Pt(10)

        p2 = tf.add_paragraph()
        p2.text = ex_c
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_TEXT
        p2.space_before = Pt(2)

    # ==========================================
    # SLIDE 11: The Database Architecture
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Database Design: 16 Relational Tables", "Data Architecture")
    add_footer(s11, 11)

    # Left: Database details
    db_left = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    db_left.fill.solid()
    db_left.fill.fore_color.rgb = CARD_BG
    db_left.line.color.rgb = BORDER_COLOR
    tf = db_left.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "Local Storage & Flexibility"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    db_points = [
        "Primary DB: SQLite file stored at 'backend/bizexpert.db'.",
        "Zero Configuration: Needs zero database server installation — works out of the box on any PC.",
        "Production Ready: Switch to MySQL anytime by changing one line in 'backend/.env'.",
        "Free Viewer Tool: Open & view all tables directly using 'DB Browser for SQLite' (free tool).",
        "16 Seeded Tables: Users, Roles, Inventory, Transactions, KnowledgeRules, AuditLogs, etc."
    ]
    for pt in db_points:
        p = tf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12.5)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(10)

    # Right: Tables list
    db_right = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    db_right.fill.solid()
    db_right.fill.fore_color.rgb = CARD_BG
    db_right.line.color.rgb = BORDER_COLOR
    tf = db_right.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.4); tf.margin_top = Inches(0.4); tf.margin_right = Inches(0.4)

    p = tf.paragraphs[0]
    p.text = "Main Database Entities (16 Tables)"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY

    tables_list = [
        ("Authentication & Access:", "users, roles, audit_logs"),
        ("Inventory & Products:", "products, categories, stock_movements, suppliers"),
        ("Finance & Accounts:", "transactions, ledger_accounts, cash_flow_records"),
        ("Human Resources:", "employees, departments, payroll_records"),
        ("Sales & Marketing:", "sales_leads, customer_orders"),
        ("Expert System Brain:", "knowledge_rules, inference_history")
    ]
    for t_cat, t_sub in tables_list:
        p = tf.add_paragraph()
        p.text = t_cat
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = BLUE
        p.space_before = Pt(8)

        p2 = tf.add_paragraph()
        p2.text = t_sub
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_TEXT
        p2.space_before = Pt(2)

    # ==========================================
    # SLIDE 12: MIS Core Concepts Covered
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "MIS Academic Concepts Demonstrated", "Academic Relevance")
    add_footer(s12, 12)

    # 3x3 simple grid of MIS concepts
    mis_concepts = [
        ("TPS (Transaction Processing)", "Captures daily sales, stock entries, and expenses."),
        ("MIS (Management Reporting)", "Generates structured monthly and quarterly KPI reports."),
        ("DSS (Decision Support)", "What-If simulation tool for forecasting business scenarios."),
        ("ES (Expert System)", "Rule-based forward-chaining inference engine."),
        ("ERP (Resource Planning)", "Integrates inventory, finance, and HR into one database."),
        ("CRM (Customer Management)", "Tracks customer acquisition costs and sales leads."),
        ("BI (Business Intelligence)", "Visual dashboards and comparative metric charts."),
        ("KM (Knowledge Management)", "Stores explicit business knowledge rules in a database."),
        ("Information Security", "JWT authentication, Role-Based Access Control, audit logs.")
    ]

    c_w = Inches(3.64)
    c_h = Inches(1.4)
    for idx, (m_title, m_desc) in enumerate(mis_concepts):
        col_i = idx % 3
        row_i = idx // 3
        cx = Inches(0.8) + col_i * (c_w + Inches(0.4))
        cy = Inches(1.8) + row_i * (c_h + Inches(0.25))

        box = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, c_w, c_h)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR
        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25); tf.margin_top = Inches(0.2); tf.margin_right = Inches(0.25)

        p = tf.paragraphs[0]
        p.text = m_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_desc = tf.add_paragraph()
        p_desc.text = m_desc
        p_desc.font.size = Pt(10.5)
        p_desc.font.color.rgb = DARK_TEXT
        p_desc.space_before = Pt(4)

    # ==========================================
    # SLIDE 13: Technology Stack
    # ==========================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Technology Stack & Architecture", "Technical Details")
    add_footer(s13, 13)

    tech_w = Inches(3.64)
    tech_data = [
        ("Backend Framework", "Python & Flask REST API", [
            "Python 3.10+ / 3.14 compatible.",
            "Flask RESTful APIs for fast response.",
            "SQLAlchemy ORM for clean database queries.",
            "Forward-chaining inference engine written in pure Python.",
            "ReportLab for dynamic PDF document creation."
        ]),
        ("Frontend Application", "React + Vite + Tailwind", [
            "Modern React with Vite build tool.",
            "Tailwind CSS for clean responsive design.",
            "Recharts for interactive charts & graphs.",
            "Lucide React for intuitive modern icons.",
            "Clean sidebar navigation with role filtering."
        ]),
        ("Security & Database", "Enterprise Standard", [
            "JWT (JSON Web Tokens) for stateless authentication.",
            "Bcrypt salted hashing for all user passwords.",
            "Role-Based Access Control (RBAC) on every API endpoint.",
            "SQLite for local zero-config storage.",
            "MySQL ready for production scaling."
        ])
    ]

    for idx, (title, sub, bullets) in enumerate(tech_data):
        x = Inches(0.8) + idx * (tech_w + Inches(0.4))
        box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), tech_w, Inches(4.8))
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR

        # Accent bar
        hbar = s13.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.8), tech_w, Inches(0.08))
        hbar.fill.solid()
        hbar.fill.fore_color.rgb = BLUE
        hbar.line.fill.background()

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3); tf.margin_top = Inches(0.3); tf.margin_right = Inches(0.3)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = NAVY

        p_sub = tf.add_paragraph()
        p_sub.text = sub
        p_sub.font.size = Pt(11)
        p_sub.font.bold = True
        p_sub.font.color.rgb = BLUE
        p_sub.space_before = Pt(4)

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = "• " + b
            p_b.font.size = Pt(12)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(10)

    # ==========================================
    # SLIDE 14: How to Run the Project
    # ==========================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "How to Run the Project (Step-by-Step)", "Execution Guide")
    add_footer(s14, 14)

    run_steps = [
        ("Step 1: Start the Backend Server", [
            "Open Terminal 1 in the backend directory:",
            "  cd d:\\MIS_PROJECT\\backend",
            "  python run.py",
            "Backend starts at: http://127.0.0.1:5000"
        ]),
        ("Step 2: Start the Frontend Application", [
            "Open Terminal 2 in the frontend directory:",
            "  cd d:\\MIS_PROJECT\\frontend",
            "  npm run dev",
            "Frontend opens at: http://localhost:5173"
        ]),
        ("Step 3: Log In with Desired Role", [
            "Admin Login: admin / admin123 (full rule management)",
            "Manager Login: manager / manager123 (dashboards & simulations)",
            "Employee Login: employee / employee123 (inventory entry only)"
        ])
    ]

    step_h = Inches(1.4)
    for idx, (title, bullets) in enumerate(run_steps):
        sy = Inches(1.8) + idx * (step_h + Inches(0.25))
        box = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), sy, Inches(11.733), step_h)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_BG
        box.line.color.rgb = BORDER_COLOR

        tf = box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.35); tf.margin_top = Inches(0.2); tf.margin_right = Inches(0.35)

        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = NAVY

        for b in bullets:
            p_b = tf.add_paragraph()
            p_b.text = b
            p_b.font.size = Pt(11.5)
            p_b.font.color.rgb = DARK_TEXT
            p_b.space_before = Pt(3)

    # ==========================================
    # SLIDE 15: Conclusion & Q/A
    # ==========================================
    s15 = prs.slides.add_slide(blank_layout)
    add_footer(s15, 15)

    bg_c15 = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.5), Inches(1.2), Inches(10.333), Inches(5.1))
    bg_c15.fill.solid()
    bg_c15.fill.fore_color.rgb = CARD_BG
    bg_c15.line.color.rgb = BORDER_COLOR
    bg_c15.line.width = Pt(1.5)

    bar15 = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2.2), Inches(1.8), Inches(1.2), Inches(0.08))
    bar15.fill.solid()
    bar15.fill.fore_color.rgb = BLUE
    bar15.line.fill.background()

    tb15 = s15.shapes.add_textbox(Inches(2.2), Inches(2.1), Inches(8.9), Inches(3.8))
    tf15 = tb15.text_frame
    tf15.word_wrap = True

    p = tf15.paragraphs[0]
    p.text = "Summary & Conclusion"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = NAVY
    p.font.name = "Arial"

    recap_points = [
        "BizExpert transforms passive business data into active executive recommendations.",
        "Combines the best of MIS, DSS, and Rule-Based Expert Systems into one easy-to-use tool.",
        "Role-Based Access ensures maximum security and role separation for SME staff.",
        "100% modular, customizable knowledge rules without touching a line of code."
    ]
    for pt in recap_points:
        p = tf15.add_paragraph()
        p.text = "✔ " + pt
        p.font.size = Pt(14)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(10)

    p_qa = tf15.add_paragraph()
    p_qa.text = "Thank You!  —  Questions & Discussion"
    p_qa.font.size = Pt(20)
    p_qa.font.bold = True
    p_qa.font.color.rgb = BLUE
    p_qa.space_before = Pt(22)

    # Save presentation
    output_path = r"d:\MIS_PROJECT\BizExpert_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation successfully saved to: {output_path}")

if __name__ == "__main__":
    create_presentation()
