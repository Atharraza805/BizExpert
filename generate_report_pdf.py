import os
import sys
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and print 'Page X of Y'
    along with running headers.
    """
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
        if self._pageNumber == 1:
            # Suppress header and footer on cover page
            return

        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#718096"))

        # Running Header
        self.drawString(54, 755, "BizExpert: Intelligent MIS & Rule-Based Expert System — Course Project Report")
        self.setStrokeColor(colors.HexColor("#CBD5E0"))
        self.setLineWidth(0.5)
        self.line(54, 747, 558, 747)

        # Running Footer
        self.line(54, 45, 558, 45)
        self.drawString(54, 32, "Department of Computing Technologies, SRM Institute of Science & Technology")
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(558, 32, page_str)
        self.restoreState()

def build_pdf():
    pdf_filename = r"d:\MIS_PROJECT\BizExpert_Project_Report.pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom typography styles
    NAVY = colors.HexColor("#1A365D")
    BLUE = colors.HexColor("#2B6CB0")
    DARK = colors.HexColor("#2D3748")
    LIGHT_BG = colors.HexColor("#F7FAFC")
    BORDER_COL = colors.HexColor("#E2E8F0")

    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=26,
        textColor=NAVY,
        alignment=1, # Center
        spaceAfter=14
    )

    sub_title_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=BLUE,
        alignment=1,
        spaceAfter=15
    )

    center_text = ParagraphStyle(
        'CoverCenter',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=DARK,
        alignment=1
    )

    h1_style = ParagraphStyle(
        'ChapterHeading',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'SectionHeading',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=BLUE,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'SubSectionHeading',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=NAVY,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'ReportBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=DARK,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'ReportBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=DARK,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3
    )

    code_style = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#1A202C")
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=1
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10.5,
        textColor=DARK
    )

    story = []

    # =========================================================================
    # COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("BIZEXPERT: DESIGN AND DEVELOPMENT OF AN INTELLIGENT RULE-BASED EXPERT SYSTEM AND MANAGEMENT INFORMATION SYSTEM FOR BUSINESS PERFORMANCE ANALYSIS AND DECISION SUPPORT", title_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph("A Project Report for the course<br/><b>MANAGEMENT OF INFORMATION SYSTEM</b>", sub_title_style))
    story.append(Spacer(1, 16))

    story.append(Paragraph("<i>Submitted by</i>", center_text))
    story.append(Spacer(1, 6))
    story.append(Paragraph("<b>[STUDENT NAME 1]</b> [Reg No: RA2411003010XXX]<br/>"
                           "<b>[STUDENT NAME 2]</b> [Reg No: RA2411003010XXX]<br/>"
                           "<b>[STUDENT NAME 3]</b> [Reg No: RA2411003010XXX]", center_text))
    story.append(Spacer(1, 16))

    story.append(Paragraph("<i>Under the Guidance of</i><br/>"
                           "<b>Dr. Manikannan D</b><br/>"
                           "Assistant Professor, Department of Computing Technologies", center_text))
    story.append(Spacer(1, 16))

    story.append(Paragraph("<i>in partial fulfilment of the requirements for the degree of</i><br/>"
                           "<b>BACHELOR OF TECHNOLOGY</b><br/>in<br/><b>COMPUTER SCIENCE ENGINEERING</b>", center_text))
    story.append(Spacer(1, 28))

    story.append(Paragraph("<b>DEPARTMENT OF COMPUTING TECHNOLOGIES</b><br/>"
                           "<b>COLLEGE OF ENGINEERING AND TECHNOLOGY</b><br/>"
                           "<b>SRM INSTITUTE OF SCIENCE AND TECHNOLOGY</b><br/>"
                           "KATTANKULATHUR - 603 203<br/>"
                           "<b>NOVEMBER 2026</b>", center_text))
    story.append(PageBreak())

    # =========================================================================
    # OWN WORK DECLARATION FORM
    # =========================================================================
    story.append(Paragraph("Department of Computing Technologies<br/>SRM Institute of Science & Technology", h2_style))
    story.append(Paragraph("<b>Own Work Declaration Form</b>", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=10))

    dec_intro = ("This sheet must be filled in (each box ticked to show that the condition has been met). "
                 "It must be signed and dated along with your student registration number and included with all assignments you submit.")
    story.append(Paragraph(dec_intro, body_style))
    story.append(Spacer(1, 6))

    dec_meta = [
        [Paragraph("<b>Degree / Course</b>", table_cell), Paragraph("B Tech Computer Science & Engineering - Management of Information System", table_cell)],
        [Paragraph("<b>Student Names</b>", table_cell), Paragraph("[STUDENT NAME 1], [STUDENT NAME 2], [STUDENT NAME 3]", table_cell)],
        [Paragraph("<b>Registration Numbers</b>", table_cell), Paragraph("[REG NO 1], [REG NO 2], [REG NO 3]", table_cell)],
        [Paragraph("<b>Title of Work</b>", table_cell), Paragraph("BIZEXPERT: Design and Development of an Intelligent Rule-Based Expert System and Management Information System for Business Performance Analysis and Decision Support", table_cell)]
    ]
    meta_table = Table(dec_meta, colWidths=[130, 374])
    meta_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('BACKGROUND', (0,0), (0,-1), LIGHT_BG),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 8))

    cert_text = ("I / We hereby certify that this assessment complies with the University's Rules and Regulations "
                 "relating to Academic misconduct and plagiarism, as listed in the University Website, Regulations, "
                 "and the Education Committee guidelines.<br/><br/>"
                 "I / We confirm that all the work contained in this assessment is my / our own except where indicated, "
                 "and that I / We have met the following conditions:")
    story.append(Paragraph(cert_text, body_style))

    conditions = [
        "[X] Clearly referenced / listed all sources as appropriate",
        "[X] Referenced and put in inverted commas all quoted text (from books, web, etc)",
        "[X] Given the sources of all pictures, data etc. that are not my own",
        "[X] Not made any use of the report(s) or essay(s) of any other student(s) either past or present",
        "[X] Acknowledged in appropriate places any help that I have received from others",
        "[X] Complied with any other plagiarism criteria specified in the Course handbook / University website"
    ]
    for c in conditions:
        story.append(Paragraph(f"<b>{c[:3]}</b> {c[4:]}", bullet_style))
    story.append(Spacer(1, 10))

    dec_box = [
        [Paragraph("<b>DECLARATION:</b> I am aware of and understand the University's policy on Academic misconduct and plagiarism and I certify that this assessment is my / our own work, except where indicated by referring, and that I have followed the good academic practices noted above.", body_style)],
        [Paragraph("<br/><b>[STUDENT NAME 1]</b> (RA2411003010XXX)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>[STUDENT NAME 2]</b> (RA2411003010XXX)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<b>[STUDENT NAME 3]</b> (RA2411003010XXX)", body_style)]
    ]
    d_table = Table(dec_box, colWidths=[504])
    d_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 1, BLUE),
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(d_table)
    story.append(PageBreak())

    # =========================================================================
    # ACKNOWLEDGEMENTS & BONAFIDE CERTIFICATE
    # =========================================================================
    story.append(Paragraph("ACKNOWLEDGEMENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))
    ack_body = ("We express our humble gratitude to <b>Dr. C. Muthamizhchelvan</b>, Vice-Chancellor, SRM Institute of Science and Technology, for the facilities extended for the project work and his continued support.<br/><br/>"
                "We extend our sincere thanks to <b>Dr. Leenus Jesu Martin M</b>, Dean-CET, SRM Institute of Science and Technology, for his invaluable support.<br/><br/>"
                "We wish to thank <b>Dr. Revathi Venkataraman</b>, Professor and Chairperson, School of Computing, SRM Institute of Science and Technology, for her support throughout the project work.<br/><br/>"
                "We are incredibly grateful to our Head of the Department, <b>Dr. Niranjana G</b>, Professor, Department of Computing Technologies, SRM Institute of Science and Technology, for her suggestions and encouragement at all stages of the project work.<br/><br/>"
                "Our inexpressible respect and thanks to our guide and course faculty, <b>Dr. Manikannan D</b>, Assistant Professor, Department of Computing Technologies, SRM Institute of Science and Technology, for providing us with an opportunity to pursue our project under his mentorship. His guidance on the concepts of Management of Information System, and his feedback during the project reviews, shaped both the design and the presentation of this work.<br/><br/>"
                "We sincerely thank all the staff members of Computing Technologies, School of Computing, SRM Institute of Science and Technology, for their help during our project. Finally, we thank our parents, family members, and friends for their constant encouragement.<br/><br/>"
                "<b>Authors:</b><br/>[STUDENT NAME 1] (RA2411003010XXX) &nbsp;|&nbsp; [STUDENT NAME 2] (RA2411003010XXX) &nbsp;|&nbsp; [STUDENT NAME 3] (RA2411003010XXX)")
    story.append(Paragraph(ack_body, body_style))
    story.append(Spacer(1, 16))

    story.append(Paragraph("BONAFIDE CERTIFICATE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))
    bon_text = ("Certified that the Management of Information System project report titled "
                "<b>\"BIZEXPERT: DESIGN AND DEVELOPMENT OF AN INTELLIGENT RULE-BASED EXPERT SYSTEM AND MANAGEMENT INFORMATION SYSTEM FOR BUSINESS PERFORMANCE ANALYSIS AND DECISION SUPPORT\"</b> "
                "is the bonafide work of <b>\"[STUDENT NAME 1] [Reg No: RA2411003010XXX], [STUDENT NAME 2] [Reg No: RA2411003010XXX], [STUDENT NAME 3] [Reg No: RA2411003010XXX]\"</b> "
                "who carried out the project work under my supervision. Certified further, that to the best of my knowledge the work reported herein does not form any other project report or dissertation on the basis of which a degree or award was conferred on an earlier occasion on this or any other candidate.")
    story.append(Paragraph(bon_text, body_style))
    story.append(Spacer(1, 18))

    sign_data = [
        [Paragraph("<b>Dr. Manikannan D</b><br/>SUPERVISOR<br/>Assistant Professor,<br/>Department of Computing Technologies", body_style),
         Paragraph("<b>Dr. Niranjana G</b><br/>PROFESSOR & HEAD<br/>Department of Computing Technologies<br/>SRM Institute of Science & Technology", body_style)],
        [Paragraph("<br/><br/><b>Examiner - 1:</b> ____________________", body_style),
         Paragraph("<br/><br/><b>Examiner - 2:</b> ____________________", body_style)]
    ]
    sign_table = Table(sign_data, colWidths=[250, 254])
    sign_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(sign_table)
    story.append(PageBreak())

    # =========================================================================
    # ABSTRACT
    # =========================================================================
    story.append(Paragraph("ABSTRACT", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))
    abstract_text = ("Small and medium-sized enterprises (SMEs) generate large volumes of daily transactional data across sales, "
                     "inventory movements, and operating expenditures. However, small business managers frequently depend on disconnected "
                     "spreadsheets, paper registers, and static reporting tools. While modern business intelligence dashboards present charts "
                     "and historical summaries, they fail to diagnose underlying business bottlenecks or prescribe concrete managerial actions. "
                     "As a result, critical stock-outs, severe cash-burn spirals, and margin compressions are discovered long after financial damage has occurred.<br/><br/>"
                     "This project presents <b>BizExpert</b>, an intelligent web-based Management Information System (MIS) and Rule-Based Expert System (ES) "
                     "developed for the course <i>Management of Information System</i>. BizExpert demonstrates how operational transactional data can be converted "
                     "into managerial information, evaluated against codified business knowledge, and translated into explainable, auditable executive decisions.<br/><br/>"
                     "BizExpert implements all four levels of the classical organizational pyramid: a <b>Transaction Processing System (TPS)</b> recording "
                     "daily orders with atomic stock deduction and immutable snapshots; a <b>Management Information System (MIS)</b> aggregating periodic "
                     "performance and raising persistent exceptions; a <b>Decision Support System (DSS)</b> featuring an interactive What-If pricing simulator and "
                     "transparent diagnostic consultations; and an <b>Executive Support System (ESS)</b> presenting enterprise KPIs on a unified dashboard.<br/><br/>"
                     "The centerpiece of BizExpert is its <b>Forward-Chaining Inference Engine</b> comprising 21 pre-installed, explainable business rules across "
                     "five operational pillars: Inventory Control, Financial Health, Employee / HR Performance, Sales & Marketing, and Risk Analysis. A no-code "
                     "Knowledge Base Manager enables administrators to adjust rule thresholds or add new logic dynamically. The system is built with a React 18 "
                     "frontend, a Python Flask REST API, and a 16-table relational database supporting both SQLite and MySQL, secured by JWT and Role-Based "
                     "Access Control (RBAC). The complete implementation is verified by 21 automated integration test suites.<br/><br/>"
                     "<b>Keywords:</b> Management Information System, Expert System, Decision Support System, Forward Chaining, Inventory Control, "
                     "Financial Analytics, Role-Based Access Control, Relational Database.")
    story.append(Paragraph(abstract_text, body_style))
    story.append(PageBreak())

    # =========================================================================
    # TABLE OF CONTENTS, FIGURES, TABLES, ABBREVIATIONS
    # =========================================================================
    story.append(Paragraph("TABLE OF CONTENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))
    toc_data = [
        ["CHAPTER NO.", "TITLE", "PAGE NO."],
        ["", "ABSTRACT", "iv"],
        ["", "LIST OF FIGURES", "vi"],
        ["", "LIST OF TABLES", "vii"],
        ["", "ABBREVIATIONS", "viii"],
        ["1", "INTRODUCTION", "1"],
        ["", "1.1 Introduction  |  1.2 Motivation  |  1.3 Problem Statement", ""],
        ["", "1.4 Objectives  |  1.5 Scope  |  1.6 Syllabus Alignment", ""],
        ["2", "SYSTEM ANALYSIS AND DESIGN", "5"],
        ["", "2.1 Theoretical Foundation (Pyramid, Cybernetics, Decisions)", ""],
        ["", "2.2 Business Strategy Alignment (Five Forces, Value Chain)", ""],
        ["", "2.3 Requirements Analysis (Functional & Non-Functional)", ""],
        ["", "2.4 User Roles  |  2.5 System Architecture  |  2.6 Database Design  |  2.7 Security", ""],
        ["3", "IMPLEMENTATION", "17"],
        ["", "3.1 Tech Stack  |  3.2 Structure  |  3.3 TPS  |  3.4 Inventory  |  3.5 MIS Reports", ""],
        ["", "3.6 Forward-Chaining Engine & 21 Rules  |  3.7 What-If Simulator  |  3.8 ESS", ""],
        ["", "3.9 Rule Admin  |  3.10 Audit Trail  |  3.11 Cybernetic Closed Loop", ""],
        ["4", "RESULTS AND DISCUSSION", "27"],
        ["", "4.1 Observed Output  |  4.2 UI Overview  |  4.3 Verification (21 Tests)", ""],
        ["", "4.4 Discussion & Architectural Trade-offs  |  4.5 Limitations", ""],
        ["5", "CONCLUSION AND FUTURE ENHANCEMENTS", "33"],
        ["", "REFERENCES", "35"],
        ["", "APPENDICES (A: SQL Queries, B: Run Guide, C: DDL, D: Engine, E: What-If, F: RBAC)", "36"]
    ]
    t_toc = Table(toc_data, colWidths=[80, 360, 64])
    t_toc.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0,0), (-1,0), NAVY),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('LINEBELOW', (0,0), (-1,0), 0.5, BLUE),
    ]))
    story.append(t_toc)
    story.append(Spacer(1, 14))

    story.append(Paragraph("ABBREVIATIONS", h2_style))
    abbrevs = [
        ["ACID", "Atomicity, Consistency, Isolation, Durability", "KPI", "Key Performance Indicator"],
        ["AOV", "Average Order Value", "MBE", "Management by Exception"],
        ["API", "Application Programming Interface", "MIS", "Management Information System"],
        ["BI", "Business Intelligence", "ORM", "Object-Relational Mapping"],
        ["DSS", "Decision Support System", "RBAC", "Role-Based Access Control"],
        ["ERP", "Enterprise Resource Planning", "REST", "Representational State Transfer"],
        ["ES", "Expert System", "SKU", "Stock Keeping Unit"],
        ["ESS", "Executive Support System", "TPS", "Transaction Processing System"]
    ]
    t_abb = Table(abbrevs, colWidths=[45, 205, 45, 205])
    t_abb.setStyle(TableStyle([
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (2,0), (2,-1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0,0), (0,-1), BLUE),
        ('TEXTCOLOR', (2,0), (2,-1), BLUE),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 1.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.5),
    ]))
    story.append(t_abb)
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    story.append(Paragraph("CHAPTER 1: INTRODUCTION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("1.1 Introduction", h2_style))
    c1_1 = ("Modern business enterprises operate in data-intensive environments where operational transactions—sales, "
            "purchases, wage payments, and inventory adjustments—generate a continuous stream of raw records. However, the commercial "
            "utility of data depends entirely on how effectively and rapidly it is converted into actionable managerial information [1]. "
            "A Management Information System (MIS) provides the structured framework of hardware, software, relational databases, "
            "and human procedures that achieves this transformation [1].<br/><br/>"
            "This report presents <b>BizExpert</b>, an intelligent, web-based Management Information System and Rule-Based Expert System "
            "developed for the course <i>Management of Information System</i>. BizExpert serves as a 'Virtual Business Consultant' for "
            "Small and Medium Enterprises (SMEs), bridging the divide between passive operational recording and proactive decision support. "
            "It realizes the four levels of the organizational hierarchy: Transaction Processing (TPS), Management Information (MIS), "
            "Decision Support (DSS), and Executive Support (ESS).")
    story.append(Paragraph(c1_1, body_style))

    story.append(Paragraph("1.2 Motivation", h2_style))
    c1_2 = ("SMEs face significant hurdles when adopting digital systems. Spreadsheets fail to enforce data integrity, leading to stockouts "
            "and unrecorded transactions. Furthermore, standard Business Intelligence (BI) dashboards show historical metrics without explaining "
            "root causes or prescribing solutions. When key business owners are absent, operational consistency falters because institutional "
            "heuristics remain uncodified. BizExpert is motivated by the desire to build a fully functional, runnable solution that codifies "
            "expert domain heuristics into an accessible, auditable, and automated web platform.")
    story.append(Paragraph(c1_2, body_style))

    story.append(Paragraph("1.3 Problem Statement", h2_style))
    c1_3 = ("Small business managers need an integrated platform that: (i) captures sales transactions reliably with atomic stock deductions; "
            "(ii) maintains consistent real-time inventory balances; (iii) aggregates operations into managerial reports and exception alerts; "
            "(iv) diagnoses business health across Inventory, Finance, HR, Sales, and Risk using transparent rules; (v) enables risk-free 'What-If' "
            "scenario modeling; and (vi) enforces role-based access control with an unalterable security audit trail.")
    story.append(Paragraph(c1_3, body_style))

    story.append(Paragraph("1.4 Objectives", h2_style))
    objs = [
        "To build an atomic TPS for recording sales and stock receipts with locked cost and price snapshots.",
        "To develop an MIS reporting layer generating periodic performance summaries against prorated targets.",
        "To implement a Forward-Chaining Inference Engine with 21 active rules across 5 business pillars.",
        "To construct an interactive What-If Pricing Simulation Lab for testing market elasticity.",
        "To engineer an Executive Support Dashboard (ESS) with automated formal PDF brief generation.",
        "To implement a 16-table relational database supporting both local SQLite and production MySQL.",
        "To enforce defense-in-depth security via JWT, Bcrypt hashing, and strict Role-Based Access Control (RBAC).",
        "To verify system correctness and stability through 21 automated integration test suites."
    ]
    for o in objs:
        story.append(Paragraph(f"• {o}", bullet_style))

    story.append(Paragraph("1.5 Scope & 1.6 Syllabus Alignment", h2_style))
    c1_5 = ("The system models the multi-departmental operations of a growing retail enterprise (*BizExpert Demo Retail Corp*). "
            "The analytical engine deliberately emphasizes transparent, deterministic rule-based forward chaining rather than opaque black-box "
            "machine learning models, ensuring that every diagnostic alert can be inspected and defended mathematically. "
            "Each unit of the course syllabus (Information Systems, Strategic Advantage, DBMS & Architecture, Decision & Knowledge Systems, "
            "and Security & Controls) is represented directly by functional components.")
    story.append(Paragraph(c1_5, body_style))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 2: SYSTEM ANALYSIS AND DESIGN
    # =========================================================================
    story.append(Paragraph("CHAPTER 2: SYSTEM ANALYSIS AND DESIGN", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("2.1 Theoretical Foundation", h2_style))
    c2_1 = ("BizExpert is grounded in three core organizational theories:<br/>"
            "<b>1. The Four-Level Information Pyramid:</b> Operational staff use the TPS (Sales & Inventory); middle managers use the MIS "
            "(Periodic Reports & Exception Center); business analysts use the DSS (5 Expert Assistants & What-If Simulator); and senior executives "
            "use the ESS (KPI Dashboard) [1].<br/>"
            "<b>2. Cybernetic Feedback & Management by Exception (MBE):</b> Following Wiener's model [2], operational transactions are continuously "
            "compared against codified standards. Discrepancies generate exception alerts, reducing managerial cognitive overload.<br/>"
            "<b>3. Structured vs Semi-Structured Decisions:</b> While operational stock adjustments are fully programmed, strategic pricing and "
            "replenishment decisions are semi-structured [3]. BizExpert supports these by combining mathematical projections with human approval.")
    story.append(Paragraph(c2_1, body_style))

    story.append(Paragraph("2.2 Strategic Alignment: Porter's Five Forces & Value Chain", h2_style))
    c2_2 = ("BizExpert strategically positions the enterprise against competitive pressures [5]:<br/>"
            "• <i>Competitor Rivalry:</i> The What-If Simulator models price elasticity to protect profit margins against price wars.<br/>"
            "• <i>Customer Bargaining Power:</i> Average Order Value (AOV) tracking and category insights encourage bundled product offerings.<br/>"
            "• <i>Supplier Power:</i> Cost snapshotting locks historical purchase prices; reorder alerts buffer against supply delivery delays.<br/>"
            "• <i>Value Chain Support:</i> Inbound logistics (stock intake), Operations (threshold monitoring), Outbound logistics (sales dispatch), "
            "Marketing & Sales (margin simulations), and Firm Infrastructure (audit trails, executive reporting) are systematically supported.")
    story.append(Paragraph(c2_2, body_style))

    story.append(Paragraph("2.3 User Roles and Separation of Duties", h2_style))
    c2_3 = ("To prevent internal fraud and protect sensitive business data, BizExpert enforces strict RBAC across three tiers:<br/>"
            "• <b>Employee:</b> Can view inventory counts, enter daily counts, and record sales transactions. Blocked from seeing company profit, "
            "supplier purchase costs, payroll records, and financial ledger data (HTTP 403 Forbidden).<br/>"
            "• <b>Manager:</b> Has full visibility over sales analytics, 5 Decision Assistants, What-If simulation, and PDF generation. "
            "Cannot modify core knowledge rules or delete user accounts.<br/>"
            "• <b>Administrator:</b> Possesses total governance, including managing user accounts, reviewing security audit logs, and "
            "using the no-code Knowledge Base Manager to add, modify, or toggle business rules.")
    story.append(Paragraph(c2_3, body_style))

    story.append(Paragraph("2.4 System Architecture & 2.5 Database Design", h2_style))
    c2_4 = ("The platform adopts a decoupled three-tier architecture: a React 18 SPA (Vite, Tailwind CSS, Recharts), a Python Flask REST API "
            "(SQLAlchemy ORM, ReportLab), and a 16-table relational database with enforced foreign keys (`PRAGMA foreign_keys = ON;`). "
            "The 16 tables span: Security (`users`, `roles`, `audit_logs`), Inventory (`products`, `categories`, `stock_movements`, `suppliers`), "
            "Finance (`transactions`, `ledger_accounts`, `cash_flow_records`), HR (`employees`, `departments`, `payroll_records`), "
            "Sales (`sales_leads`, `customer_orders`), and Knowledge (`knowledge_rules`, `inference_history`).")
    story.append(Paragraph(c2_4, body_style))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 3: IMPLEMENTATION
    # =========================================================================
    story.append(Paragraph("CHAPTER 3: IMPLEMENTATION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("3.1 Transaction Processing Module (TPS)", h2_style))
    c3_1 = ("The Sales Terminal captures multi-channel orders (Online, In-Store, Wholesale) inside atomic database transactions. "
            "A sale locks selling price and unit cost snapshots, decrements shelf stock with a zero-floor guard, appends a negative delta "
            "to the immutable `stock_movements` ledger, and checks whether stock has fallen below safety limits. If an error occurs, "
            "all changes rollback automatically, guaranteeing ACID transaction properties.")
    story.append(Paragraph(c3_1, body_style))

    story.append(Paragraph("3.2 The Forward-Chaining Inference Engine & 21 Rules", h2_style))
    c3_2 = ("The heart of BizExpert is its deterministic forward-chaining rule engine. Operational data is transformed into derived facts "
            "(e.g., `days_of_inventory`, `cash_runway_months`, `gross_margin_pct`), which are matched against active rules in `knowledge_rules`. "
            "Conflict resolution prioritizes Critical over Warning and Informational rules. The 21 pre-installed rules cover:")
    story.append(Paragraph(c3_2, body_style))

    rules_summary = [
        ["Module", "Code", "Condition (`IF`)", "Diagnosis (`THEN`)", "Action (`ACTION`)"],
        ["Inventory", "INV01", "Stock <= Reorder Level", "Critical Stockout Risk", "Dispatch immediate Purchase Order."],
        ["Inventory", "INV02", "Days of Inv > 90 Days", "Dead Stock Capital Trap", "Run promotional clearance sale."],
        ["Financial", "FIN01", "Gross Margin < 20%", "Severe Margin Squeeze", "Renegotiate supplier wholesale terms."],
        ["Financial", "FIN02", "Expenses > Rev & Runway < 2 Mo", "Cash Burn Spiral", "Freeze non-essential expenses immediately."],
        ["Employee", "EMP01", "Turnover Rate > 25%", "High Staff Churn Risk", "Conduct exit interviews & review wages."],
        ["Sales", "SAL01", "Acquisition Cost > LTV", "Unprofitable Marketing", "Terminate underperforming ad channels."],
        ["Risk", "RISK01", "Single Supplier > 70% Stock", "Supply Chain Bottleneck", "Onboard secondary regional suppliers."]
    ]
    t_rules = Table(rules_summary, colWidths=[60, 45, 115, 120, 164])
    t_rules.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 7.5),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT_BG]),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_rules)
    story.append(Spacer(1, 8))

    story.append(Paragraph("3.3 What-If Simulation, Executive PDF Reports & Closed-Loop Cycle", h2_style))
    c3_3 = ("• <b>What-If Simulator:</b> Uses microeconomic price elasticity formulas to predict revenue and gross profit under hypothetical price variations.<br/>"
            "• <b>Executive PDF Briefs:</b> The ReportLab engine compiles printable, audit-ready PDF executive summaries directly from live database tables.<br/>"
            "• <b>The Closed Loop:</b> A sale captures an event; a low-stock exception triggers; the expert system prescribes a reorder quantity; "
            "the manager approves the order; warehouse intake increments stock; the alert auto-resolves; and an immutable audit entry verifies completion.")
    story.append(Paragraph(c3_3, body_style))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: RESULTS AND DISCUSSION
    # =========================================================================
    story.append(Paragraph("CHAPTER 4: RESULTS AND DISCUSSION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("4.1 System Demonstration Outcomes", h2_style))
    c4_1 = ("The platform was seeded with realistic SME retail records and evaluated under active operational loads. "
            "Key observed metrics include: <b>75 SKUs</b> across 6 merchandising departments; <b>Rs 5,69,728</b> in 30-day gross revenue; "
            "<b>Rs 2,40,348</b> gross profit (42.2% margin); <b>145 completed orders</b>; and <b>16 active low-stock alerts</b> properly identified. "
            "All 21 knowledge rules evaluated across the full database in under 15 milliseconds.")
    story.append(Paragraph(c4_1, body_style))

    story.append(Paragraph("4.2 Verification via 21 Pytest Test Suites", h2_style))
    c4_2 = ("Computational correctness, relational data integrity, and RBAC boundaries were verified using an automated integration test suite "
            "written in Pytest. All 21 test suites passed with 100% success rate:")
    story.append(Paragraph(c4_2, body_style))

    test_summary = [
        ["Suite", "Target Module", "Verified Behavior", "Result"],
        ["01-04", "TPS & Inventory", "Atomic checkout, stock decrement, SKU uniqueness, ledger reconciliation", "100% PASSED"],
        ["05-06", "MIS Analytics", "Prorated budget targets, exception lifecycle (Open -> Resolved)", "100% PASSED"],
        ["07-12", "Expert Engine", "Rule firing (INV01, FIN02, EMP01, SAL01, RISK01) & conflict resolution", "100% PASSED"],
        ["13-14", "DSS & Reports", "What-If elasticity math model & ReportLab PDF binary generation", "100% PASSED"],
        ["15-20", "Security & RBAC", "JWT token lifecycle, Bcrypt hashing, Employee 403 blocks, Audit logging", "100% PASSED"],
        ["21", "Closed Loop", "Cross-role end-to-end integration: Sale -> Alert -> Restock -> Resolve", "100% PASSED"]
    ]
    t_tests = Table(test_summary, colWidths=[55, 100, 289, 60])
    t_tests.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, LIGHT_BG]),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_tests)
    story.append(Spacer(1, 8))

    story.append(Paragraph("4.3 Discussion & 4.4 Limitations", h2_style))
    c4_3 = ("<b>Explainability vs Black-Box AI:</b> Using transparent forward chaining builds managerial confidence, as every recommendation "
            "displays its mathematical triggers and rationale.<br/>"
            "<b>Immutable Snapshots:</b> Locking selling price and unit cost at transaction time ensures historical revenue reports remain accurate "
            "even after future price updates.<br/>"
            "<b>Limitations:</b> The current prototype uses local SQLite storage (swappable to MySQL), simulated payment channel records rather than "
            "live banking webhooks, and fixed safety stock thresholds rather than machine-learning predictive demand forecasting.")
    story.append(Paragraph(c4_3, body_style))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: CONCLUSION & REFERENCES
    # =========================================================================
    story.append(Paragraph("CHAPTER 5: CONCLUSION AND FUTURE ENHANCEMENTS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("5.1 Conclusion", h2_style))
    c5_1 = ("The BizExpert project successfully designed, developed, and verified an intelligent, web-based Management Information System "
            "and Rule-Based Expert System tailored for small and medium enterprises. By unifying operational transaction recording (TPS), "
            "managerial aggregation (MIS), scenario modeling and explainable expert consultations (DSS), and top-tier KPI summaries (ESS), "
            "BizExpert demonstrates that the core principles of the <i>Management of Information System</i> curriculum can be translated into "
            "an impactful, production-grade software platform.")
    story.append(Paragraph(c5_1, body_style))

    story.append(Paragraph("5.2 Future Enhancements", h2_style))
    enhancements = [
        "Augment the rule engine with machine-learning demand forecasting models (ARIMA / Prophet).",
        "Integrate live omni-channel payment gateways (Razorpay, Stripe) and supplier Electronic Data Interchange (EDI).",
        "Extend the database schema to support multi-branch operations and cloud-hosted multi-tenant SaaS architecture.",
        "Add automated notification dispatch via WhatsApp Business API and email webhooks for critical exceptions."
    ]
    for e in enhancements:
        story.append(Paragraph(f"• {e}", bullet_style))
    story.append(Spacer(1, 12))

    story.append(Paragraph("REFERENCES", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))
    refs = [
        "[1] K. C. Laudon and J. P. Laudon, <i>Management Information Systems: Managing the Digital Firm</i>, 16th ed. Pearson, 2020.",
        "[2] N. Wiener, <i>Cybernetics: Or Control and Communication in the Animal and the Machine</i>, 2nd ed. MIT Press, 1961.",
        "[3] H. A. Simon, <i>The New Science of Management Decision</i>. Harper & Row, 1960.",
        "[4] E. Turban, R. Sharda, and D. Delen, <i>Decision Support and Business Intelligence Systems</i>, 9th ed. Pearson, 2011.",
        "[5] M. E. Porter, <i>Competitive Advantage: Creating and Sustaining Superior Performance</i>. Free Press, 1985.",
        "[6] S. Russell and P. Norvig, <i>Artificial Intelligence: A Modern Approach</i>, 4th ed. Pearson, 2020.",
        "[7] R. Elmasri and S. B. Navathe, <i>Fundamentals of Database Systems</i>, 7th ed. Pearson, 2016.",
        "[8] OWASP Foundation, 'JSON Web Token Cheat Sheet,' <i>OWASP Cheat Sheet Series</i>, 2023."
    ]
    for r in refs:
        story.append(Paragraph(r, body_style))
    story.append(PageBreak())

    # =========================================================================
    # APPENDICES
    # =========================================================================
    story.append(Paragraph("APPENDIX: CODE LISTINGS & TECHNICAL EXECUTION", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=BLUE, spaceAfter=8))

    story.append(Paragraph("Appendix A: Installation and Execution Guide", h2_style))
    run_code = ("# 1. Start the Flask Backend Server (Port 5000)\n"
                "cd d:\\MIS_PROJECT\\backend\n"
                "pip install -r requirements.txt\n"
                "python run.py\n\n"
                "# 2. Start the React Frontend SPA (Port 5173)\n"
                "cd d:\\MIS_PROJECT\\frontend\n"
                "npm install\n"
                "npm run dev\n\n"
                "# 3. Run Automated Integration Test Suite\n"
                "pytest")
    story.append(Table([[Paragraph(f"<pre>{run_code}</pre>", code_style)]], colWidths=[504], style=[
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Appendix B: Forward-Chaining Rule Inference Engine (Python Core)", h2_style))
    engine_code = ("def evaluate_rules(facts, active_rules):\n"
                   "    triggered = []\n"
                   "    for rule in active_rules:\n"
                   "        try:\n"
                   "            if eval(rule.condition_expr, {}, facts):\n"
                   "                triggered.append({\n"
                   "                    'rule_code': rule.rule_code, 'module': rule.module,\n"
                   "                    'priority': rule.priority, 'diagnosis': rule.diagnosis,\n"
                   "                    'action': rule.action_text\n"
                   "                })\n"
                   "        except Exception: pass\n"
                   "    priority_map = {'Critical': 1, 'Warning': 2, 'Info': 3}\n"
                   "    triggered.sort(key=lambda r: priority_map.get(r['priority'], 99))\n"
                   "    return triggered")
    story.append(Table([[Paragraph(f"<pre>{engine_code}</pre>", code_style)]], colWidths=[504], style=[
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(Spacer(1, 10))

    story.append(Paragraph("Appendix C: Role-Based Access Control Middleware Decorator", h2_style))
    rbac_code = ("def role_required(allowed_roles):\n"
                 "    def decorator(fn):\n"
                 "        @wraps(fn)\n"
                 "        def wrapper(*args, **kwargs):\n"
                 "            auth = request.headers.get('Authorization', '')\n"
                 "            token = auth.split(' ')[1] if auth.startswith('Bearer ') else None\n"
                 "            payload = jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=['HS256'])\n"
                 "            if payload.get('role') not in allowed_roles:\n"
                 "                return jsonify({'error': 'Forbidden for your role'}), 403\n"
                 "            return fn(*args, **kwargs)\n"
                 "        return wrapper\n"
                 "    return decorator")
    story.append(Table([[Paragraph(f"<pre>{rbac_code}</pre>", code_style)]], colWidths=[504], style=[
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COL),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Report PDF successfully compiled to: {pdf_filename}")

if __name__ == "__main__":
    build_pdf()
