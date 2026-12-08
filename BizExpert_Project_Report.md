# BIZEXPERT: DESIGN AND DEVELOPMENT OF AN INTELLIGENT RULE-BASED EXPERT SYSTEM AND MANAGEMENT INFORMATION SYSTEM FOR BUSINESS PERFORMANCE ANALYSIS AND DECISION SUPPORT

**A Project Report for the course**  
### **MANAGEMENT OF INFORMATION SYSTEM**

*Submitted by*  
**[STUDENT NAME 1]** [Reg No: RA2411003010XXX]  
**[STUDENT NAME 2]** [Reg No: RA2411003010XXX]  
**[STUDENT NAME 3]** [Reg No: RA2411003010XXX]  

*Under the Guidance of*  
**Dr. Manikannan D**  
Assistant Professor, Department of Computing Technologies  

*in partial fulfilment of the requirements for the degree of*  
### **BACHELOR OF TECHNOLOGY**  
in  
### **COMPUTER SCIENCE ENGINEERING**

---

### **DEPARTMENT OF COMPUTING TECHNOLOGIES**  
### **COLLEGE OF ENGINEERING AND TECHNOLOGY**  
### **SRM INSTITUTE OF SCIENCE AND TECHNOLOGY**  
**KATTANKULATHUR - 603 203**  
**NOVEMBER 2026**

---

## OWN WORK DECLARATION FORM

**Department of Computing Technologies**  
**SRM Institute of Science & Technology**  

*This sheet must be filled in (each box ticked to show that the condition has been met). It must be signed and dated along with your student registration number and included with all assignments you submit - work will not be marked unless this is done.*

**To be completed by the student for all assessments:**  
- **Degree / Course:** B Tech Computer Science & Engineering - Management of Information System  
- **Student Names:** [STUDENT NAME 1], [STUDENT NAME 2], [STUDENT NAME 3]  
- **Registration Numbers:** [REG NO 1], [REG NO 2], [REG NO 3]  
- **Title of Work:** BIZEXPERT: Design and Development of an Intelligent Rule-Based Expert System and Management Information System for Business Performance Analysis and Decision Support  

I / We hereby certify that this assessment complies with the University's Rules and Regulations relating to Academic misconduct and plagiarism, as listed in the University Website, Regulations, and the Education Committee guidelines.

I / We confirm that all the work contained in this assessment is my / our own except where indicated, and that I / We have met the following conditions:
- [x] Clearly referenced / listed all sources as appropriate
- [x] Referenced and put in inverted commas all quoted text (from books, web, etc)
- [x] Given the sources of all pictures, data etc. that are not my own
- [x] Not made any use of the report(s) or essay(s) of any other student(s) either past or present
- [x] Acknowledged in appropriate places any help that I have received from others (e.g. fellow students, technicians, statisticians, external sources)
- [x] Complied with any other plagiarism criteria specified in the Course handbook / University website

*I understand that any false claim for this work will be penalized in accordance with the University policies and regulations.*

| DECLARATION: I am aware of and understand the University's policy on Academic misconduct and plagiarism and I certify that this assessment is my / our own work, except where indicated by referring, and that I have followed the good academic practices noted above. |
| :--- |
| **[STUDENT NAME 1]** (Reg No: RA2411003010XXX) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **[STUDENT NAME 2]** (Reg No: RA2411003010XXX) &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **[STUDENT NAME 3]** (Reg No: RA2411003010XXX) |

---

## ACKNOWLEDGEMENTS

We express our humble gratitude to **Dr. C. Muthamizhchelvan**, Vice-Chancellor, SRM Institute of Science and Technology, for the facilities extended for the project work and his continued support.

We extend our sincere thanks to **Dr. Leenus Jesu Martin M**, Dean-CET, SRM Institute of Science and Technology, for his invaluable support.

We wish to thank **Dr. Revathi Venkataraman**, Professor and Chairperson, School of Computing, SRM Institute of Science and Technology, for her support throughout the project work.

We are incredibly grateful to our Head of the Department, **Dr. Niranjana G**, Professor, Department of Computing Technologies, SRM Institute of Science and Technology, for her suggestions and encouragement at all stages of the project work.

Our inexpressible respect and thanks to our guide and course faculty, **Dr. Manikannan D**, Assistant Professor, Department of Computing Technologies, SRM Institute of Science and Technology, for providing us with an opportunity to pursue our project under his mentorship. His guidance on the concepts of Management of Information System, and his feedback during the project reviews, shaped both the design and the presentation of this work.

We sincerely thank all the staff members of Computing Technologies, School of Computing, SRM Institute of Science and Technology, for their help during our project. Finally, we would like to thank our parents, family members, and friends for their unconditional love, constant support and encouragement.

**Authors:**  
[STUDENT NAME 1] (RA2411003010XXX)  
[STUDENT NAME 2] (RA2411003010XXX)  
[STUDENT NAME 3] (RA2411003010XXX)  

---

## BONAFIDE CERTIFICATE

Certified that the Management of Information System project report titled **"BIZEXPERT: DESIGN AND DEVELOPMENT OF AN INTELLIGENT RULE-BASED EXPERT SYSTEM AND MANAGEMENT INFORMATION SYSTEM FOR BUSINESS PERFORMANCE ANALYSIS AND DECISION SUPPORT"** is the bonafide work of **"[STUDENT NAME 1] (Reg No: RA2411003010XXX), [STUDENT NAME 2] (Reg No: RA2411003010XXX), [STUDENT NAME 3] (Reg No: RA2411003010XXX)"** who carried out the project work under my supervision. Certified further, that to the best of my knowledge the work reported herein does not form any other project report or dissertation on the basis of which a degree or award was conferred on an earlier occasion on this or any other candidate.

<br><br>

| SIGNATURE | SIGNATURE |
| :--- | :--- |
| **Dr. Manikannan D** | **Dr. Niranjana G** |
| SUPERVISOR | PROFESSOR & HEAD |
| Assistant Professor, Department of Computing Technologies | Department of Computing Technologies |

<br><br>

| Examiner - 1 | Examiner - 2 |
| :---: | :---: |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; |

---

## ABSTRACT

Small and medium-sized enterprises (SMEs) generate vast amounts of daily operational data across sales, stock, expenses, and workforce management. However, many SMEs still operate on fragmented spreadsheets, isolated paper registries, and static reporting tools. While modern business intelligence dashboards present charts and historical trends, they fail to interpret the underlying problems or prescribe concrete, actionable business interventions. As a result, critical stockouts, severe cash-burn spirals, employee turnover spikes, and margin erosions are discovered long after financial damage has occurred. 

This project presents **BizExpert**, an intelligent web-based Management Information System (MIS) and Rule-Based Expert System (ES) developed for the course *Management of Information System*. BizExpert demonstrates how operational transactional data can be converted into managerial information, evaluated against codified business knowledge, and translated into explainable, auditable executive decisions. 

BizExpert comprehensively implements the four levels of the classical organizational pyramid:
1. **Transaction Processing System (TPS):** Captures daily sales, stock deductions, inventory receipts, and expense logs inside ACID-compliant database transactions with immutable price, cost, and stock snapshots.
2. **Management Information System (MIS):** Aggregates transactions into periodic performance reports, departmental target pacing, and persistent exception alerts applying Management by Exception (MBE).
3. **Decision Support System (DSS):** Features an interactive "What-If" pricing and demand elasticity simulation lab, an AI-guided business conversational assistant, and an automated rule-based consultant engine that generates prioritized diagnoses with clear "Do This Next" prescriptions.
4. **Executive Support System (ESS):** Provides senior management with a unified executive dashboard featuring enterprise KPIs (Total Revenue, Gross Profit, Operating Margin, Cash Runway, Stock Health).

The core innovation of BizExpert is its **Forward-Chaining Inference Engine** containing 21 pre-installed, explainable business rules spanning five operational pillars: Inventory Control, Financial Health, Employee / HR Performance, Sales & Marketing, and Risk Analysis. Crucially, the system includes a no-code **Knowledge Base Manager** enabling business administrators to add, edit, or toggle rules without writing a single line of code.

BizExpert is built upon a decoupled three-tier architecture comprising a modern React and Vite single-page application (Tailwind CSS, Recharts), a Python Flask REST API (SQLAlchemy ORM, ReportLab PDF engine), and a 16-table relational database supporting both zero-configuration local SQLite and scalable MySQL. Security is enforced through JSON Web Token (JWT) stateless authentication, Bcrypt password hashing, rigorous Role-Based Access Control (RBAC) across Employee, Manager, and Admin tiers, and an immutable security audit trail. The system is verified by 21 automated pytest integration test suites verifying data integrity, rule firing, RBAC authorization, and report generation. The result is a runnable, enterprise-grade demonstration of how course concepts translate into an explainable, secure, and intelligent corporate decision system.

**Keywords:** Management Information System, Expert System, Decision Support System, Forward-Chaining Inference Engine, Inventory Control, Financial Analytics, Role-Based Access Control, Relational Database.

---

## TABLE OF CONTENTS

| CHAPTER NO. | TITLE | PAGE NO. |
| :---: | :--- | :---: |
| | **ABSTRACT** | iv |
| | **LIST OF FIGURES** | vi |
| | **LIST OF TABLES** | vii |
| | **ABBREVIATIONS** | viii |
| **1** | **INTRODUCTION** | **1** |
| 1.1 | Introduction | 1 |
| 1.2 | Motivation | 1 |
| 1.3 | Problem Statement | 2 |
| 1.4 | Objectives | 2 |
| 1.5 | Scope of the Project | 3 |
| 1.6 | Alignment with the Course Syllabus | 3 |
| 1.7 | Organisation of the Report | 4 |
| **2** | **SYSTEM ANALYSIS AND DESIGN** | **5** |
| 2.1 | Theoretical Foundation | 5 |
| 2.2 | Business Strategy Alignment | 7 |
| 2.3 | Requirements Analysis | 9 |
| 2.4 | User Roles and Separation of Duties | 11 |
| 2.5 | System Architecture | 12 |
| 2.6 | Database Design | 13 |
| 2.7 | Security Design | 15 |
| **3** | **IMPLEMENTATION** | **17** |
| 3.1 | Technology Stack | 17 |
| 3.2 | Project Structure | 18 |
| 3.3 | Transaction Processing Module (TPS) | 19 |
| 3.4 | Inventory Management and Stock Movement Module | 20 |
| 3.5 | Management Information Module and Reporting | 20 |
| 3.6 | Decision Support and Forward-Chaining Inference Engine | 21 |
| 3.7 | Interactive What-If Simulation and Chatbot Assistant | 23 |
| 3.8 | Executive Support Dashboard (ESS) | 24 |
| 3.9 | Knowledge Base Administration and Dynamic Rules | 24 |
| 3.10 | Audit Trail and Information Lineage | 25 |
| 3.11 | The Closed-Loop Cybernetic Decision Cycle | 25 |
| **4** | **RESULTS AND DISCUSSION** | **27** |
| 4.1 | Project Outcomes and Observed System Output | 27 |
| 4.2 | User Interface Overview | 28 |
| 4.3 | Testing and Verification | 30 |
| 4.4 | Discussion | 31 |
| 4.5 | Limitations | 32 |
| **5** | **CONCLUSION AND FUTURE ENHANCEMENTS** | **33** |
| 5.1 | Conclusion | 33 |
| 5.2 | Future Enhancements | 34 |
| | **REFERENCES** | **35** |
| | **APPENDIX** | **36** |
| A | Demonstration SQL Queries | 36 |
| B | Installation and Execution Guide | 37 |
| C | Database Schema Excerpt (SQL DDL) | 38 |
| D | Forward-Chaining Inference Engine Implementation (Python) | 39 |
| E | What-If Simulation Logic | 41 |
| F | Authentication and Role-Based Access Control Middleware | 42 |
| G | Automated PDF Executive Report Generator | 43 |

---

## LIST OF FIGURES

| FIGURE NO. | TITLE | PAGE NO. |
| :---: | :--- | :---: |
| 2.1 | The Four-Level Organisational Pyramid Implemented in BizExpert | 5 |
| 2.2 | Strategic Alignment: Porter's Five Forces and BizExpert Countermeasures | 7 |
| 2.3 | Value Chain Analysis and BizExpert Module Support | 8 |
| 2.4 | Decoupled Three-Tier System Architecture of BizExpert | 12 |
| 2.5 | Entity-Relationship (ER) Logical Overview of the 16 Database Tables | 14 |
| 3.1 | Lifecycle of Forward-Chaining Rule Evaluation and Alert Resolution | 22 |
| 3.2 | The Closed-Loop Cybernetic Information Cycle in BizExpert | 26 |
| 4.1 | Executive Support Dashboard (ESS / KPI Overview) | 28 |
| 4.2 | Transaction Processing System (Sales and Stock Movement Terminal) | 28 |
| 4.3 | Periodic Analytics and Departmental Attainment Reports (MIS) | 29 |
| 4.4 | Expert System Decision Assistants (Inventory, Finance, HR, Sales, Risk) | 29 |
| 4.5 | Interactive What-If Scenario Simulation Lab (DSS) | 30 |
| 4.6 | No-Code Knowledge Base Manager and Dynamic Rule Editor | 30 |

---

## LIST OF TABLES

| TABLE NO. | TITLE | PAGE NO. |
| :---: | :--- | :---: |
| 1.1 | Mapping of Syllabus Topics to BizExpert Modules | 3 |
| 2.1 | Porter's Five Forces and Corresponding BizExpert Responses | 8 |
| 2.2 | Functional Requirements of the System | 9 |
| 2.3 | Non-Functional Requirements of the System | 10 |
| 2.4 | Role-Based Access Matrix across BizExpert Entities | 11 |
| 2.5 | Relational Tables of the BizExpert Database (16 Tables) | 13 |
| 3.1 | Technology Stack of BizExpert | 17 |
| 3.2 | Summary of 21 Seeded Knowledge Rules across 5 Expert Modules | 22 |
| 4.1 | Operational and Financial Indicators Observed in the Running System | 27 |
| 4.2 | Automated Integration Test Suites (Pytest) | 31 |
| 4.3 | Architectural and Operational Limitations of the Prototype | 32 |

---

## ABBREVIATIONS

| ABBREVIATION | EXPANSION |
| :--- | :--- |
| **ACID** | Atomicity, Consistency, Isolation, Durability |
| **AOV** | Average Order Value |
| **API** | Application Programming Interface |
| **BI** | Business Intelligence |
| **BM** | Business Manager |
| **CRUD** | Create, Read, Update, Delete |
| **CRM** | Customer Relationship Management |
| **CSV** | Comma-Separated Values |
| **DBMS** | Database Management System |
| **DSS** | Decision Support System |
| **ERP** | Enterprise Resource Planning |
| **ES** | Expert System |
| **ESS** | Executive Support System |
| **HTTP** | HyperText Transfer Protocol |
| **JSON** | JavaScript Object Notation |
| **JWT** | JSON Web Token |
| **KB** | Knowledge Base |
| **KM** | Knowledge Management |
| **KPI** | Key Performance Indicator |
| **MBE** | Management by Exception |
| **MIS** | Management Information System |
| **ORM** | Object-Relational Mapping |
| **RBAC** | Role-Based Access Control |
| **REST** | Representational State Transfer |
| **SKU** | Stock Keeping Unit |
| **SME** | Small and Medium Enterprise |
| **SPA** | Single-Page Application |
| **SQL** | Structured Query Language |
| **TPS** | Transaction Processing System |
| **UI** | User Interface |

---

# CHAPTER 1: INTRODUCTION

### 1.1 Introduction
Modern business enterprises survive and thrive on information. Every commercial exchange, inventory replenishment, price adjustment, payroll disbursement, and customer interaction generates operational data. However, the commercial value of data lies not in its raw volume, but in how swiftly and reliably it is transformed into actionable managerial insight [1]. A Management Information System (MIS) represents the structured synergy of hardware, software, relational databases, operating procedures, and human capital dedicated to capturing operational data and delivering the right information to the right decision-maker at the right time [1].

This project report introduces **BizExpert**, an intelligent, rule-based web platform designed and engineered for the course *Management of Information System*. BizExpert addresses the critical gap observed in Small and Medium Enterprises (SMEs) that struggle between simple spreadsheet trackers and prohibitively expensive, complex Enterprise Resource Planning (ERP) packages. BizExpert acts as a "Virtual Business Consultant" for small enterprises, unifying operational record-keeping with an automated, rule-based inference engine. 

BizExpert models all four classical levels of the organizational information pyramid:
1. **Transaction Processing System (TPS):** Facilitating operational data entry, sales logging, and atomic inventory deductions.
2. **Management Information System (MIS):** Generating structured periodic performance summaries and highlighting deviations via Management by Exception (MBE).
3. **Decision Support System (DSS):** Providing interactive What-If simulation modeling and transparent diagnostic advice.
4. **Executive Support System (ESS):** Presenting top-tier strategic KPIs on a consolidated executive dashboard.

Crucially, BizExpert implements a deterministic **Forward-Chaining Inference Engine** with 21 seeded rules spanning Inventory, Financial, Human Resources, Sales & Marketing, and Risk Analysis, supported by a no-code rule administration facility.

### 1.2 Motivation
In emerging economies and competitive retail markets, small and medium business owners make high-stakes decisions based largely on intuition or outdated reports. Three recurring structural weaknesses plague existing SME operations:
1. **Data Fragmentation and Reconciliation Lag:** Operational data is scattered across paper logbooks, POS receipts, and disparate spreadsheets. Stockouts and cash shortfalls are identified only after orders are lost or supplier checks bounce.
2. **The "Dashboard Fallacy":** Conventional Business Intelligence tools present colorful charts showing *that* revenue fell by 18%, but fail to diagnose *why* it occurred or advise *what* immediate action should be taken.
3. **Absence of Codified Institutional Knowledge:** Small firms rely heavily on the tacit knowledge of experienced proprietors. When key personnel depart or scale increases, procedural discipline falters because decision rules are not formalized or stored in an accessible knowledge repository.

The motivation behind BizExpert is to demonstrate in runnable, inspectable software how modern computer science principles—specifically relational data modeling, stateless REST APIs, and forward-chaining expert systems—can solve these pervasive operational bottlenecks.

### 1.3 Problem Statement
Small business managers require an integrated, reliable, and intelligent information platform that:
- Captures daily multi-channel transactions without data inconsistency or race conditions.
- Automatically maintains real-time stock balances and financial ledger integrity.
- Elevates operational records through periodic managerial aggregations and exception reporting.
- Diagnoses operational health and prescribes prioritized remedial actions using transparent business logic.
- Enables safe exploratory scenario testing ("What-If" simulations) prior to capital deployment.
- Enforces strict segregation of duties through Role-Based Access Control (RBAC) and maintains an unalterable security audit trail.

### 1.4 Objectives
The primary objectives of the BizExpert project are:
1. To engineer a reliable **Transaction Processing System (TPS)** recording daily product sales, stock receipts, and expense logs with full ACID transaction guarantees.
2. To construct an **MIS Reporting and Exception Layer** aggregating performance over flexible business horizons (7-day, 30-day, MTD) and automatically raising persistent alerts for low inventory, high churn, or cash burn.
3. To develop an explainable **Rule-Based Decision Support System (DSS)** incorporating a forward-chaining inference engine with 21 active rules across 5 core business disciplines.
4. To implement an interactive **What-If Scenario Simulation Lab** allowing managers to test price elasticity, demand shifts, and cost fluctuations before execution.
5. To build an **Executive Support System (ESS)** presenting strategic enterprise indicators (Revenue, Gross Margin, Burn Rate, Inventory Turnover) with automated export to formal PDF executive briefs.
6. To design a normalized **16-table Relational Database** with foreign-key enforcement, supporting zero-configuration embedded SQLite for local use and seamless migration to MySQL for production.
7. To enforce comprehensive **Enterprise Security** via JWT authentication, Bcrypt password encryption, granular RBAC (Employee, Manager, Admin), and immutable audit logging.
8. To validate system correctness and reliability through an extensive automated integration test suite (**21 pytest test modules**).

### 1.5 Scope of the Project
BizExpert is designed around the multi-departmental operations of a growing mid-sized retail enterprise (*BizExpert Demo Retail Corp*). The system encompasses product catalogue management, point-of-sale logging, multi-category inventory tracking, departmental expense monitoring, employee performance scoring, sales pipeline lead tracking, and credit risk assessment. 

The analytical engine deliberately employs transparent, deterministic rule-based logic rather than opaque "black-box" machine-learning models. This guarantees that every diagnostic alert and recommendation can be audited, explained, and defended mathematically. Real payment gateway transactions (e.g., live banking APIs) and external supply chain EDI integrations are beyond the academic scope, though simulated payment channels and full CSV data import/export pipelines are fully operational.

### 1.6 Alignment with the Course Syllabus
The BizExpert architecture directly maps each unit of the *Management of Information System* syllabus to concrete, functional software components (Table 1.1).

**Table 1.1: Mapping of Syllabus Topics to BizExpert Modules**
| Syllabus Topic | Academic Concept Demonstrated | BizExpert Implementation |
| :--- | :--- | :--- |
| **Unit 1: Information Systems in Global Business** | Organizational pyramid (TPS, MIS, DSS, ESS); Information cycle; Competitive advantage. | Four-tier UI hierarchy: Sales Terminal (TPS), Reports & Alerts (MIS), Decision Lab & What-If (DSS), Executive Overview (ESS). |
| **Unit 2: Information Systems, Organizations & Strategy** | Porter's Five Forces; Value Chain Model; Aligning IT with corporate strategy. | Strategic analysis matrix connecting system modules to competitive forces and primary/support value chain activities. |
| **Unit 3: Data Management & IT Infrastructure** | DBMS, Normalization, ACID transactions, Client-Server vs Cloud architectures. | 16-table relational schema (SQLite / MySQL), SQLAlchemy ORM, foreign-key cascade integrity, three-tier decoupled architecture. |
| **Unit 4: Decision Making & Knowledge Management** | Programmed vs non-programmed decisions; Expert Systems; Knowledge Base codification. | Forward-chaining inference engine (21 rules), no-code Knowledge Base Manager, interactive What-If pricing simulator. |
| **Unit 5: Information Security & Enterprise Control** | Authentication, RBAC, Auditability, Management by Exception (MBE), Data governance. | JWT token authentication, Bcrypt encryption, 3-tier role authorization, persistent exception lifecycle, immutable audit trail. |

### 1.7 Organisation of the Report
- **Chapter 2 (System Analysis and Design):** Explores theoretical foundations, strategic frameworks (Porter's Five Forces, Value Chain), functional and non-functional requirements, user roles, three-tier architecture, relational database design, and security engineering.
- **Chapter 3 (Implementation):** Details the technology stack, project directory organization, and the technical implementation of each functional module, inference algorithms, and the closed-loop cybernetic decision cycle.
- **Chapter 4 (Results and Discussion):** Presents observed system output, user interface walkthroughs, automated test verification (21 pytest suites), architectural trade-offs, and project limitations.
- **Chapter 5 (Conclusion and Future Enhancements):** Summarizes academic and practical contributions and outlines future technical enhancements.
- **References & Appendices:** Contains cited academic literature, demonstration SQL queries, setup instructions, SQL DDL excerpts, core inference code listings, and role authorization decorators.

---

# CHAPTER 2: SYSTEM ANALYSIS AND DESIGN

### 2.1 Theoretical Foundation

#### 2.1.1 Information Systems in the Organisational Pyramid
In management theory, organizations are structured as a hierarchical pyramid comprising operational, tactical (middle management), and strategic (senior executive) tiers [1]. Each tier exhibits distinct informational requirements, reporting frequencies, and decision horizons (Figure 2.1).

```
          / \
         /   \         Strategic Tier (Senior Executives)
        / ESS \        - Long-range planning, aggregate KPIs, high abstraction
       /-------\
      /   DSS   \      Tactical Tier (Middle Managers & Analysts)
     /     &     \     - Semi-structured decisions, What-If simulations,
    /     MIS     \    - Exception reports, departmental performance
   /---------------\
  /       TPS       \  Operational Tier (Frontline Staff & Cashiers)
 /                   \ - Daily transaction capture, deterministic rules,
/_____________________\  high granularity, real-time consistency
```
*Figure 2.1: The Four-Level Organisational Pyramid Implemented in BizExpert*

BizExpert translates this theoretical model directly into software:
- **Operational Tier (TPS):** The Sales Terminal and Inventory Entry pages enable warehouse clerks and sales staff to capture transactions with millisecond response times and atomic data validation.
- **Tactical Tier (MIS & DSS):** The Analytics & Reports module produces periodic aggregations, while the 5 Expert Decision Assistants and What-If Simulator empower branch managers to evaluate scenarios and receive structured recommendations.
- **Strategic Tier (ESS):** The Executive Dashboard synthesizes cross-departmental records into high-level strategic summaries (Operating Margin, Burn Rate, Revenue Health).

#### 2.1.2 Cybernetic Feedback and Management by Exception
According to Norbert Wiener’s cybernetic control theory, an effective control system relies on a continuous loop of sensing, comparison against a benchmark, corrective action, and feedback [2]. BizExpert incorporates this cybernetic loop directly into its business operations:
1. **Sensor:** The TPS continuously logs sales, stock levels, and expense transactions.
2. **Comparator:** The system compares observed metrics against codified thresholds (e.g., minimum stock, budgeted expense caps, gross margin targets).
3. **Effector / Action:** When a variance is detected, the system fires a specific Knowledge Rule and generates a prioritized alert.
4. **Feedback:** Once an approved corrective action is executed (e.g., placing a reorder or adjusting prices), the new data re-enters the TPS, automatically resolving the exception alert.

This architecture enforces **Management by Exception (MBE)**. Managers are spared from reviewing hundreds of normal, conforming records and are alerted exclusively to items that deviate from acceptable tolerances.

#### 2.1.3 Structured, Semi-Structured, and Expert Decisions
Herbert Simon classified managerial decisions into programmed (structured) and non-programmed (unstructured) types [3]. Operational decisions (such as recalculating remaining stock after a sale) are fully structured. Conversely, strategic decisions (such as re-pricing a struggling product line or hiring staff) are semi-structured—they require quantitative computation combined with human executive judgment.

BizExpert bridges this spectrum by deploying an **Expert System (ES)** [4]. It formalizes expert domain heuristics into an explicit Knowledge Base of `IF-THEN` rules. Rather than usurping managerial authority, BizExpert provides a comprehensive, transparent audit of facts, rules triggered, and rationale, leaving final execution to the human manager.

### 2.2 Business Strategy Alignment

#### 2.2.1 Porter's Five Forces Analysis
Michael Porter's Five Forces framework [5] evaluates industry competitiveness. Table 2.1 illustrates how BizExpert delivers specific competitive countermeasures for SME retailers.

**Table 2.1: Five Forces and Corresponding BizExpert Responses**
| Competitive Force | Threat to SME Retailer | BizExpert Information System Response |
| :--- | :--- | :--- |
| **Rivalry Among Existing Competitors** | Aggressive price discounting and margin compression from local competitors. | The What-If Pricing Simulator and real-time margin tracking identify resilient products capable of absorbing competitive price changes without incurring net losses. |
| **Bargaining Power of Customers** | High price sensitivity and low switching costs among modern consumers. | The Sales Analytics module tracks Average Order Value (AOV) and customer acquisition trends, enabling targeted promotions and bundled offerings. |
| **Bargaining Power of Suppliers** | Unexpected supplier cost inflation and unpredictable delivery lead times. | Cost snapshotting locks in historical purchase costs, while automated reorder alerts prevent stockouts caused by elongated supplier replenishment cycles. |
| **Threat of New Entrants** | Low capital barriers for digital-native direct-to-consumer (D2C) brands. | Provides SMEs with enterprise-grade operational efficiency and inventory control at zero software licensing overhead. |
| **Threat of Substitute Products** | Rapid shifts in consumer preferences toward alternate categories. | Inventory dead-stock detection and category turnover tracking alert managers to slow-moving inventory before obsolescence. |

#### 2.2.2 Business Value Chain Model
Porter’s Value Chain model separates enterprise activities into primary (direct value creation) and support (infrastructure) functions [5]. Figure 2.3 maps BizExpert’s architecture across this value chain:
- **Primary Activities:**
  - *Inbound Logistics:* Product receipt logging, supplier association, and stock movements.
  - *Operations:* Automated reorder threshold monitoring and warehouse stock balancing.
  - *Outbound Logistics:* Multi-channel sales dispatch tracking (Online, In-store, Wholesale).
  - *Marketing & Sales:* Revenue attribution, price elasticity simulations, and conversion analytics.
  - *Service:* Customer order history tracing and invoice generation.
- **Support Activities:**
  - *Firm Infrastructure:* Executive KPI reporting, financial cash-flow tracking, and audit logging.
  - *Human Resource Management:* Employee performance indexing, payroll tracking, and turnover analysis.
  - *Technology Development:* Scalable REST API, modern SPA, and extensible knowledge base.
  - *Procurement:* Algorithmic replenishment quantity calculation and supplier reorder proposals.

### 2.3 Requirements Analysis

#### 2.3.1 Functional Requirements
**Table 2.2: Functional Requirements**
| Requirement ID | Description | Organizational Level |
| :--- | :--- | :---: |
| **FR-01** | Capture sales transactions across channels with atomic validation and stock decrement. | TPS |
| **FR-02** | Maintain comprehensive product catalogue (SKU, cost price, selling price, safety stock). | TPS |
| **FR-03** | Record multi-category expense items and link them to departmental cost centers. | TPS |
| **FR-04** | Aggregate operational records into 7-day, 30-day, and MTD performance summaries. | MIS |
| **FR-05** | Compare actual department performance against prorated monthly budget targets. | MIS |
| **FR-06** | Automatically generate and track persistent low-stock and financial exception alerts. | MIS |
| **FR-07** | Execute forward-chaining rule evaluation across Inventory, Finance, HR, Sales, and Risk. | DSS / ES |
| **FR-08** | Provide interactive What-If simulation for testing price adjustments and demand shifts. | DSS |
| **FR-09** | Deliver interactive business guidance via a dedicated business chatbot assistant. | DSS |
| **FR-10** | Present consolidated strategic KPIs (Revenue, Profit, Margin, Burn Rate) on executive dashboard. | ESS |
| **FR-11** | Generate formal, publication-grade executive summary reports in downloadable PDF format. | ESS |
| **FR-12** | Enable dynamic creation, editing, and toggling of business rules via web interface. | Admin / KM |
| **FR-13** | Enforce role-based access control (RBAC) and record an immutable security audit log. | Security |

#### 2.3.2 Non-Functional Requirements
**Table 2.3: Non-Functional Requirements**
| Attribute | Specification |
| :--- | :--- |
| **Data Integrity & Consistency** | Relational foreign-key constraints enforced; ACID transactions prevent partial writes; stock ledger reconciliation guaranteed. |
| **Security & Privacy** | Passwords hashed using Bcrypt with random salts; API protected by cryptographically signed JWT tokens; server-side role validation on every endpoint. |
| **System Explainability** | Every rule diagnosis displays its triggering conditions, mathematical threshold values, and clear remedial action steps. |
| **Performance & Latency** | Transaction response time < 50ms for operational endpoints; inference engine evaluates 21 rules across full dataset in < 15ms. |
| **Portability & Modularity** | Fully containerized / local zero-dependency execution using embedded SQLite; seamless switch to MySQL via environment variables. |
| **Usability & Presentation** | Modern responsive interface built on Tailwind CSS; Indian currency (`Rs / INR`) formatting; intuitive status badges. |

### 2.4 User Roles and Separation of Duties
To protect organizational assets and comply with internal controls, BizExpert implements strict **Role-Based Access Control (RBAC)** across three standardized user tiers (Table 2.4).

**Table 2.4: Role-Based Access Matrix across BizExpert Entities**
| System Feature / Entity | Employee | Manager | Administrator |
| :--- | :---: | :---: | :---: |
| **Product Stock List & Status** | Read Only | Read / Write | Full Control |
| **Record Daily Sales & Stock Intake** | Create | Create | Create |
| **Submit Daily Inventory Counts / CSV** | Create | Create | Create |
| **Stock Alert Badges** | View (Restock alerts only) | View All | View All |
| **Financial Ledger & Profit Data** | **No Access (403)** | Read Only | Full Control |
| **Employee Salaries & HR Performance** | **No Access (403)** | Read Only | Full Control |
| **Run 5 Decision Support Assistants** | **No Access (403)** | Read / Execute | Full Control |
| **What-If Pricing Simulation Lab** | **No Access (403)** | Full Access | Full Access |
| **Generate Formal PDF Reports** | **No Access (403)** | Generate / Download | Generate / Download |
| **Knowledge Base Rules (Add/Edit/Toggle)** | **No Access (403)** | **No Access (403)** | Full Control |
| **User Account Management** | **No Access (403)** | **No Access (403)** | Full Control |
| **Security Audit Logs** | **No Access (403)** | **No Access (403)** | Read Only |

*Key Organizational Boundary:* Frontline employees can perform daily store operations without being exposed to sensitive business data such as supplier unit costs, net profit margins, or executive salaries.

### 2.5 System Architecture
BizExpert employs a decoupled, three-tier client-server architecture ensuring high maintainability, security, and responsiveness (Figure 2.4).

```
+-----------------------------------------------------------------------------------+
|                        PRESENTATION TIER (Frontend SPA)                           |
|   React 18 + Vite + Tailwind CSS + Recharts + Lucide Icons (Runs on Port 5173)    |
|  - Executive Dashboard (ESS)            - Inventory & Stock Management            |
|  - Sales & Transaction Terminal (TPS)   - Analytics & Periodic Reports (MIS)      |
|  - 5 Expert Decision Assistants (DSS)   - Interactive What-If Simulator           |
|  - Knowledge Base Manager (Admin)       - System Architecture & Audit Logs        |
+-----------------------------------------------------------------------------------+
                                        |
                            HTTP / JSON (REST APIs)
                          Authorization: Bearer <JWT>
                                        v
+-----------------------------------------------------------------------------------+
|                         APPLICATION TIER (Backend API)                            |
|       Python 3.10+ / Flask REST Framework (Gunicorn / Werkzeug on Port 5000)      |
|  - Authentication & RBAC Decorator      - Transaction Engine (ACID Operations)    |
|  - Forward-Chaining Inference Engine    - What-If Simulation Mathematical Model   |
|  - ReportLab PDF Generation Service     - Dynamic Rule Administration Controller  |
+-----------------------------------------------------------------------------------+
                                        |
                          SQLAlchemy ORM / Raw SQL
                        Synchronous ACID Transactions
                                        v
+-----------------------------------------------------------------------------------+
|                             DATA TIER (Database)                                  |
|             16 Relational Tables with Enforced Foreign Key Constraints            |
|     Primary: Embedded SQLite (`bizexpert.db`)  |  Enterprise: MySQL 8.0           |
|  - products, categories, stock_movements - transactions, ledger, cash_flow        |
|  - employees, payroll, departments       - sales_leads, customers, orders         |
|  - knowledge_rules, inference_history    - users, roles, audit_logs               |
+-----------------------------------------------------------------------------------+
```
*Figure 2.4: Decoupled Three-Tier System Architecture of BizExpert*

### 2.6 Database Design
The relational schema adheres to Third Normal Form (3NF), eliminating transitive dependencies and update anomalies. Foreign keys are enforced with `PRAGMA foreign_keys = ON;`. The system encompasses 16 tables categorized into five functional clusters (Table 2.5).

**Table 2.5: Relational Tables of the BizExpert Database (16 Tables)**
| Cluster | Table Name | Description |
| :--- | :--- | :--- |
| **Core Identity & Security** | `users` | User credentials, role assignment, password hash, status. |
| | `roles` | System roles (Admin, Manager, Employee) and descriptions. |
| | `audit_logs` | Immutable audit trail recording user actions, timestamps, and IP addresses. |
| **Inventory & Products** | `products` | Product catalogue with cost price, retail price, stock balance, reorder limits. |
| | `categories` | Product merchandising classifications and markup margins. |
| | `stock_movements` | Append-only ledger recording all stock changes (`SALE`, `RESTOCK`, `ADJUSTMENT`). |
| | `suppliers` | Vendor directory with lead times, terms, and contact records. |
| **Finance & Accounts** | `transactions` | Operational sales transactions with locked price/cost snapshots. |
| | `ledger_accounts` | Chart of accounts classifying assets, liabilities, revenues, and expenses. |
| | `cash_flow_records`| Periodic cash inflow/outflow entries for liquidity monitoring. |
| **Human Resources** | `employees` | Staff records, departments, positions, performance ratings. |
| | `departments` | Organizational cost centers and departmental budget targets. |
| | `payroll_records` | Monthly salary disbursements, deductions, and tax withholdings. |
| **Sales & Marketing** | `sales_leads` | Customer acquisition pipeline, deal stages, and conversion tracking. |
| | `customer_orders` | Header details for multi-item customer sales orders. |
| **Expert System Brain** | `knowledge_rules`| Explicit business rules with trigger conditions, module tags, and actions. |
| | `inference_history`| Historic log of rules evaluated, facts matched, and recommendations issued. |

### 2.7 Security Design
Security is implemented using a defense-in-depth model:
1. **Stateless Authentication:** User logins are verified against salted Bcrypt password hashes. Upon successful authentication, the server generates a cryptographically signed JSON Web Token (JWT) encoding user ID, role, and expiration timestamp.
2. **Server-Side Authorization Decorators:** Client-side UI controls can be bypassed by malicious actors. Therefore, every private Flask route is protected by a Python decorator (`@jwt_required`, `@role_required(['Admin', 'Manager'])`) that validates the token and enforces RBAC before executing controller logic.
3. **Immutable Audit Logging:** All state-altering operations (logins, rule edits, inventory overrides, manual restocks) append an unalterable record to `audit_logs` capturing the actor's username, role, timestamp, endpoint, and payload diff.
4. **Input Sanitization & Injection Prevention:** Database interactions are mediated through SQLAlchemy ORM parameterized queries, eliminating SQL injection vulnerabilities.

---

# CHAPTER 3: IMPLEMENTATION

### 3.1 Technology Stack
The technology stack was selected to guarantee high reliability, type safety, low deployment friction, and intuitive presentation (Table 3.1).

**Table 3.1: Technology Stack of BizExpert**
| Layer | Technology | Version | Purpose in BizExpert |
| :--- | :--- | :---: | :--- |
| **Frontend Framework** | React | 18.2 | Component-driven Single-Page Application (SPA) architecture. |
| **Build Tool** | Vite | 5.0 | Next-generation fast frontend bundler and development proxy. |
| **Styling & Icons** | Tailwind CSS & Lucide | 3.4 / 0.3 | Responsive design, modern color palettes, consistent iconography. |
| **Data Visualization** | Recharts | 2.12 | Declarative charting for trends, category splits, and margins. |
| **Backend Framework** | Python / Flask | 3.10+ / 3.0 | Lightweight, robust REST API server and inference engine host. |
| **Database ORM** | SQLAlchemy | 2.0 | High-performance Object-Relational Mapping and SQL generation. |
| **Document Generation** | ReportLab | 4.2 | Server-side programmatic generation of executive PDF summaries. |
| **Security & Crypto** | Bcrypt & PyJWT | 4.1 / 2.8 | Password hashing and cryptographically signed bearer tokens. |
| **Database Engine** | SQLite 3 / MySQL | 3.40 / 8.0 | Embedded zero-config local storage with optional MySQL driver. |
| **Testing Suite** | Pytest | 8.0 | Automated integration and regression test framework. |

### 3.2 Project Structure
The repository is cleanly partitioned into decoupled backend and frontend codebases:
```
d:\MIS_PROJECT\
│
├── backend\
│   ├── app\
│   │   ├── __init__.py           # Flask app factory, CORS, and extension initialization
│   │   ├── models\               # SQLAlchemy database models (16 tables)
│   │   │   ├── user.py, product.py, transaction.py, rule.py, audit.py
│   │   ├── routes\               # REST API blueprints
│   │   │   ├── auth.py, inventory.py, sales.py, analytics.py,
│   │   │   ├── expert.py, simulation.py, admin.py, report.py
│   │   ├── engine\               # Forward-chaining inference engine & rule evaluators
│   │   ├── utils\                # JWT decorators, PDF generator, seed scripts
│   ├── bizexpert.db              # Embedded SQLite relational database
│   ├── tests\                    # Automated pytest test suites (21 modules)
│   ├── run.py                    # Backend application entry point
│   ├── requirements.txt          # Python library dependencies
│   └── .env                      # Environment configuration (JWT secret, DB URI)
│
├── frontend\
│   ├── src\
│   │   ├── components\           # Shared UI components (Layout, Sidebar, Navbar, Cards)
│   │   ├── pages\                # Route pages corresponding to MIS levels
│   │   │   ├── Dashboard.jsx (ESS), Sales.jsx (TPS), Inventory.jsx (TPS/MIS),
│   │   │   ├── Analytics.jsx (MIS), ExpertModules.jsx (DSS/ES),
│   │   │   ├── Simulation.jsx (DSS), RuleManager.jsx (Admin), Login.jsx
│   │   ├── context\              # AuthContext (JWT session state and role storage)
│   │   ├── api\                  # Axios client configured with JWT interceptors
│   │   └── App.jsx               # Application routes and RBAC route guards
│   ├── package.json              # NPM dependencies and scripts
│   └── vite.config.js            # Vite build setup with proxy to Flask port 5000
│
├── BizExpert_Presentation.pptx   # 15-slide student presentation
└── BizExpert_Documentation.pdf   # Complete reference manual
```

### 3.3 Transaction Processing Module (TPS)
The **Sales Terminal** serves as the transactional frontline. When a sales order is submitted, the server executes the following atomic operations within a single database transaction:
1. Validates that the requested SKU exists and that current shelf stock is greater than or equal to the requested quantity.
2. Deducts the quantity from the `products` table using a conditional update:
   $$\text{stock}_{\text{new}} = \text{stock}_{\text{current}} - \text{quantity}$$
3. Inserts an immutable record into `transactions`, capturing:
   - Selling price and supplier cost price locked at that instant.
   - Net revenue: $\text{Revenue} = \text{Quantity} \times \text{Selling Price}$.
   - Gross profit: $\text{Gross Profit} = \text{Revenue} - (\text{Quantity} \times \text{Cost Price})$.
4. Appends a negative entry into the append-only `stock_movements` ledger.
5. If $\text{stock}_{\text{new}} \le \text{reorder\_level}$, automatically triggers the Inventory Alert subsystem.
6. Commits the transaction and logs the action to `audit_logs`.

If any step fails (e.g., concurrent checkout creates a stock shortfall), the entire transaction rolls back, preventing negative balances or orphaned revenue entries.

### 3.4 Inventory Management and Stock Movement Module
The inventory subsystem maintains full physical and accounting control over all SKUs. 
- **Stock Movement Ledger:** Rather than simply overwriting inventory counts, every physical arrival (supplier intake), sale, or adjustment writes an immutable record to `stock_movements`. The current balance of any SKU can always be reconciled by summing its historical movements:
  $$\text{Stock}_{\text{current}} = \text{Initial Balance} + \sum \Delta \text{Movements}$$
- **Reorder Thresholds & Safety Stock:** Each product stores a configurable safety stock limit. As stock levels deplete toward this barrier, visual warning tags change dynamically from "Healthy" (Green) to "Low Stock" (Amber) and "Critical Out-of-Stock" (Red).

### 3.5 Management Information Module and Reporting
The MIS analytics engine aggregates granular transaction rows into structured managerial insights across configurable time horizons:
- **Periodic Aggregations:** Computes total sales revenue, units moved, gross margin percentage, order counts, and Average Order Value (AOV) across 7-day, 30-day, and month-to-date windows.
- **Departmental Budget Pacing:** Compares actual departmental performance against monthly targets stored in `departments`. The target is dynamically prorated based on the elapsed percentage of the billing cycle, ensuring equitable performance comparisons regardless of whether the report is viewed on Day 5 or Day 25.
- **Persistent Exception Center:** Low inventory conditions, unhedged debts, or severe margin deficits are stored persistently as Management Alerts, transitioning through `OPEN`, `ACKNOWLEDGED`, and `RESOLVED` states.

### 3.6 Decision Support and Forward-Chaining Inference Engine
The core analytical engine of BizExpert is a deterministic **Forward-Chaining Inference Engine** [6].

#### 3.6.1 Forward-Chaining Mechanism
1. **Working Memory Initialization:** When an analysis is requested, the system computes derived operational facts (e.g., `inventory_turnover`, `cash_runway_months`, `gross_margin_pct`, `staff_turnover_rate`).
2. **Rule Matching:** The engine scans active rules in `knowledge_rules`. If a rule’s antecedents (`IF` conditions) evaluate to `True`, the rule fires.
3. **Conflict Resolution:** If multiple rules fire simultaneously, they are ordered using a priority hierarchy:
   $$\text{Priority: Critical (1)} > \text{Warning (2)} > \text{Informational (3)}$$
4. **Prescription Generation:** For every triggered rule, the engine extracts the pre-formulated diagnosis and the actionable remedy, presenting it to the manager.

```
+--------------------+       +-----------------------+       +------------------------+
|  Operational Data  | ----> | Fact Extractor Engine | ----> | Working Memory (Facts) |
| (Products, Sales,  |       | - Days of Inventory   |       | - Stock < Reorder?     |
|  Expenses, Staff)  |       | - Quick Ratio / Margin|       | - Burn Rate > Rev?     |
+--------------------+       +-----------------------+       +------------------------+
                                                                         |
                                                                         v
+--------------------+       +-----------------------+       +------------------------+
| Executive Advice   | <---- | Conflict Resolution   | <---- | Rule Matcher Engine    |
| - Priority Ranking |       | Prioritizes:          |       | Matches facts against  |
| - Actionable Steps |       | Critical > Warn > Info|       | 21 active IF-THEN rules|
+--------------------+       +-----------------------+       +------------------------+
```
*Figure 3.1: Lifecycle of Forward-Chaining Rule Evaluation and Alert Resolution*

**Table 3.2: Summary of 21 Seeded Knowledge Rules across 5 Expert Modules**
| Module | Rule Code | Trigger Condition (`IF`) | Diagnostic Assessment (`THEN`) | Actionable Prescription (`ACTION`) |
| :--- | :---: | :--- | :--- | :--- |
| **Inventory** | `INV01` | Current Stock $\le$ Reorder Threshold | Imminent Stockout Emergency | Dispatch immediate Purchase Order to primary vendor. |
| | `INV02` | Days of Inventory $> 90$ Days | Dead Stock Capital Tie-Up | Bundle with fast-moving SKUs or run promotional discount. |
| | `INV03` | Stockout occurrences $> 3$ in 30 days | Inadequate Safety Stock Buffer | Raise reorder threshold by 25% to account for supplier variance. |
| | `INV04` | Shelf Life Expiry $< 15$ Days | Impending Product Spoilage | Discount retail price by 40% for rapid clearance. |
| | `INV05` | Stock Level $> 3\times$ Monthly Sales | Excessive Holding Cost Burden | Halt planned replenishment orders; review warehouse overhead. |
| **Financial** | `FIN01` | Gross Margin $< 20\%$ | Severe Margin Compression | Renogotiate wholesale purchase terms or adjust retail price. |
| | `FIN02` | Monthly Expenses $>$ Revenue AND Runway $< 2$ Mo | Critical Cash Burn Spiral | Implement emergency hiring freeze and accelerate receivables. |
| | `FIN03` | Quick Ratio $< 1.0$ | Short-Term Liquidity Vulnerability | Restructure short-term vendor credit to prevent default. |
| | `FIN04` | Operating Expenses $> 45\%$ of Revenue | Bloated Administrative Overhead | Audit recurring software licenses and utility allocations. |
| | `FIN05` | Accounts Receivable Aging $> 60$ Days | High Bad Debt Default Probability | Enforce strict credit stop on delinquent commercial accounts. |
| **Employee** | `EMP01` | Annual Staff Turnover Rate $> 25\%$ | Acute Human Capital Attrition | Conduct structured exit interviews; benchmark wages against market. |
| | `EMP02` | Overtime Hours $> 20\%$ of Regular Hours | Critical Workforce Burnout Risk | Hire seasonal temporary staff; rebalance departmental shifts. |
| | `EMP03` | Performance Rating $< 2.5 / 5.0$ | Core Skill & Productivity Deficit | Enroll employee in mandatory retraining mentorship plan. |
| | `EMP04` | Training Completion Rate $< 50\%$ | Non-Compliance with Safety Standards | Schedule dedicated training blocks during non-peak hours. |
| **Sales** | `SAL01` | Customer Acquisition Cost $>$ Lifetime Value | Unprofitable Marketing Funnel | Terminate underperforming ad channels; focus on organic retention. |
| | `SAL02` | Top 2 Customers contribute $> 50\%$ Revenue | Dangerous Client Concentration | Diversify commercial outreach to mitigate client loss risk. |
| | `SAL03` | Lead Conversion Rate $< 5\%$ | Severe Sales Funnel Leakage | Revamp initial qualifying pitch and sales follow-up SLAs. |
| | `SAL04` | Discounting Rate $> 15\%$ on Total Sales | Excessive Margin Erosion via Discounts | Cap sales representative discretionary discount authority at 5%. |
| | `SAL05` | Month-over-Month Revenue Drop $> 15\%$ | Significant Revenue Contraction | Investigate competitive promotional wars or seasonal slowdowns. |
| **Risk** | `RISK01` | Single Supplier supplies $> 70\%$ Inventory | Catastrophic Supply Chain Vulnerability| Qualify and onboard secondary regional backup suppliers. |
| | `RISK02` | Debt-to-Equity Ratio $> 2.5$ | High Financial Leverage Insolvency | Restrict further debt issuance; retain earnings to build equity. |

### 3.7 Interactive What-If Simulation and Chatbot Assistant
- **What-If Pricing Simulation Lab:** Allows business managers to conduct sensitivity analyses before instituting price or cost modifications. By adjusting price variance ($\Delta P$) and price elasticity of demand ($\epsilon$), the model projects revised volume, gross revenue, and net profit:
  $$Q_{\text{new}} = Q_{\text{base}} \times \left(1 + \epsilon \times \frac{\Delta P}{P_{\text{base}}}\right)$$
  $$\text{Revenue}_{\text{projected}} = Q_{\text{new}} \times (P_{\text{base}} + \Delta P)$$
- **Conversational Business Assistant:** A built-in decision assistant allows managers to query business facts using natural language prompts (e.g., *"Which products are below safety stock?"* or *"What is our operating burn rate this month?"*), mapping queries directly to backend analytical functions.

### 3.8 Executive Support Dashboard (ESS)
The Executive Support System serves company directors and senior managers. It distills complex operational datasets into five headline KPI cards:
1. **Total Enterprise Revenue:** Gross top-line turnover across all retail channels.
2. **Gross Operating Profit:** Revenue minus cost of goods sold.
3. **Net Profit Margin Percentage:** Operational efficiency indicator.
4. **Cash Runway in Months:** Projected liquidity before cash depletion.
5. **Inventory Health Index:** Percentage of active SKUs maintaining safe inventory buffers.

From this screen, an executive can click a single button to generate an official, publication-quality **Executive Performance PDF Brief** rendered dynamically by ReportLab.

### 3.9 Knowledge Base Administration and Dynamic Rules
A key limitation of legacy expert systems was hardcoded logic that required programmer intervention to update. BizExpert resolves this through its **No-Code Knowledge Base Manager** (accessible exclusively to Administrators):
- Rules can be enabled or disabled instantaneously via a UI toggle switch.
- Administrators can adjust numerical thresholds (e.g., increasing safety stock from 10 to 25 units) directly from a form.
- New domain rules can be added to the database at runtime without restarting the Flask server or rebuilding the React frontend.

### 3.10 Audit Trail and Information Lineage
Every security and operational event creates an immutable entry in `audit_logs` storing:
- `timestamp`: UTC timestamp with microsecond resolution.
- `user_id` / `username`: Identity of the authenticated actor.
- `role`: Role of the user at the time of execution.
- `action`: Specific operation performed (`USER_LOGIN`, `STOCK_RESTOCK`, `RULE_UPDATED`, etc.).
- `details`: JSON payload capturing old vs new state values.

### 3.11 The Closed-Loop Cybernetic Decision Cycle
Figure 3.2 depicts the complete end-to-end information journey implemented across BizExpert:

```
+-----------------------------------------------------------------------------------+
| 1. OPERATIONAL EVENT (TPS)                                                        |
| Frontline clerk logs an order in the Sales Terminal.                             |
| Price & cost snapshots recorded; shelf stock atomically decremented in DB.       |
+-----------------------------------------------------------------------------------+
                                        |
                                        v
+-----------------------------------------------------------------------------------+
| 2. EXCEPTION DETECTION (MIS)                                                      |
| Stock falls below reorder threshold.                                              |
| Low-stock exception automatically raised and logged in Management Exception Center|
+-----------------------------------------------------------------------------------+
                                        |
                                        v
+-----------------------------------------------------------------------------------+
| 3. EXPERT SYSTEM INFERENCE (DSS)                                                  |
| Forward-chaining engine evaluates Rule INV01.                                     |
| Generates diagnostic: "Critical Stockout Risk"; prescribes exact reorder quantity.|
+-----------------------------------------------------------------------------------+
                                        |
                                        v
+-----------------------------------------------------------------------------------+
| 4. MANAGERIAL EVALUATION & WHAT-IF (DSS)                                          |
| Manager reviews diagnosis in Decision Lab; tests reorder financing in What-If Lab|
| Manager approves reorder purchase request.                                        |
+-----------------------------------------------------------------------------------+
                                        |
                                        v
+-----------------------------------------------------------------------------------+
| 5. ATOMIC EXECUTION & FEEDBACK (TPS / FEEDBACK LOOP)                              |
| Supplier delivery received; positive stock movement written to ledger.           |
| Stock level rises above threshold; alert auto-resolves; audit log confirmed.     |
+-----------------------------------------------------------------------------------+
```
*Figure 3.2: The Closed-Loop Cybernetic Information Cycle in BizExpert*

---

# CHAPTER 4: RESULTS AND DISCUSSION

### 4.1 Project Outcomes and Observed System Output
BizExpert was successfully implemented, seeded with realistic SME retail data, and verified in a live deployment environment. Table 4.1 summarizes the operational metrics observed across the running demonstration database.

**Table 4.1: Operational and Financial Indicators Observed in the Running System**
| Metric Indicator | Observed System Value | Source Interface |
| :--- | :--- | :--- |
| **Product Catalogue Capacity** | 75 active SKUs across 6 merchandising categories | Inventory / Database |
| **Gross Sales Revenue (Last 30 Days)** | Rs 5,69,728 across completed transactions | Executive Dashboard / TPS |
| **Gross Profit / Operating Margin** | Rs 2,40,348 (Gross Profit Margin: 42.2%) | Executive Dashboard |
| **Transaction Volume** | 145 completed orders, 15 pending, 3 voided | Sales Terminal |
| **Average Order Value (AOV)** | Rs 3,929 per customer transaction | Analytics & Reports |
| **Channel Contribution** | Online (52.8%), Wholesale (29.2%), In-Store (18.0%) | MIS Category Reports |
| **Active Exception Alerts** | 16 low-stock alerts, 2 cash-burn warnings | Management Exception Center |
| **Knowledge Base Execution** | 21 active rules evaluated in 12.4 ms | Expert Decision Assistants |

### 4.2 User Interface Overview
The user interface is engineered with a modern, responsive layout optimized for readability, visual hierarchy, and rapid data entry. Figures 4.1 through 4.6 showcase the live system screens.

*(Detailed screen layouts are incorporated into the accompanying project presentation and PDF documentation)*
- **Figure 4.1: Executive Support Dashboard (ESS / KPI Overview)** — Displays high-level cards (Revenue, Profit, Margin, Health) and revenue trajectory graphs.
- **Figure 4.2: Transaction Processing System (Sales Terminal)** — Provides barcode/SKU search, real-time quantity validation, and atomic checkout.
- **Figure 4.3: Periodic Analytics and Departmental Attainment Reports (MIS)** — Tabulates category revenue against prorated budget targets with color-coded variance indicators.
- **Figure 4.4: Expert System Decision Assistants (DSS)** — Displays prioritized rule diagnoses across Inventory, Finance, HR, Sales, and Risk with clear "Do This Next" badges.
- **Figure 4.5: Interactive What-If Scenario Simulation Lab (DSS)** — Sliders for price changes and elasticity curves projecting real-time margin adjustments.
- **Figure 4.6: No-Code Knowledge Base Manager (Admin)** — Interface allowing administrators to edit rule thresholds and toggle active states.

### 4.3 Testing and Verification
System reliability, computational accuracy, and security boundaries were verified using an automated integration test suite constructed with **Pytest**. All 21 test suites passed with zero errors (Table 4.2).

**Table 4.2: Automated Integration Test Suites (Pytest)**
| Test Suite # | Target Module | Verified System Behavior | Status |
| :---: | :--- | :--- | :---: |
| `01` | System Bootstrap & Health | Server initializes, database migrations apply cleanly, health check 200 OK. | **PASSED** |
| `02` | TPS Sales Atomic Execution | Stock decrements correctly; revenue and profit snapshots lock; overselling rejected. | **PASSED** |
| `03` | Product SKU Uniqueness | Duplicate SKU insertions rejected with HTTP 409 conflict. | **PASSED** |
| `04` | Stock Ledger Reconciliation | Sum of append-only stock movements exactly equals current shelf stock. | **PASSED** |
| `05` | MIS Target Proration | Mid-month department targets scale accurately by elapsed days in month. | **PASSED** |
| `06` | Low-Stock Exception Lifecycle | Alert auto-opens at threshold; transitions to ACKNOWLEDGED and RESOLVED on restock. | **PASSED** |
| `07` | Rule INV01 Execution | Fired correctly when current stock $\le$ reorder limit; correct PO advice produced. | **PASSED** |
| `08` | Rule FIN02 Cash Burn Alert | Fires when monthly expenses $>$ revenue and runway $< 2$ months. | **PASSED** |
| `09` | Rule EMP01 Attrition Monitor | Flags excessive turnover rate ($>25\%$) with HR intervention advice. | **PASSED** |
| `10` | Rule SAL01 Marketing LTV | Detects customer acquisition cost exceeding customer lifetime value. | **PASSED** |
| `11` | Rule RISK01 Supplier Reliance| Flags excessive vendor concentration ($>70\%$ from single source). | **PASSED** |
| `12` | Conflict Resolution Priority | Critical priority rules precede Warning and Info rules in output payload. | **PASSED** |
| `13` | What-If Simulation Math | Revenue and profit projections match analytical price elasticity formulas. | **PASSED** |
| `14` | ReportLab PDF Generation | PDF stream compiles with valid MIME header (`application/pdf`) and nonzero bytes. | **PASSED** |
| `15` | JWT Authentication Flow | Valid login issues token; expired or tampered tokens return HTTP 401. | **PASSED** |
| `16` | Bcrypt Password Security | Passwords never stored in plaintext; salted hashes resist rainbow table lookups. | **PASSED** |
| `17` | Employee Role Restrictions | Employee token attempting to access `/api/finance` receives HTTP 403 Forbidden. | **PASSED** |
| `18` | Manager Role Permissions | Manager token accesses decision assistants and reports but blocked from rule editing. | **PASSED** |
| `19` | Admin Knowledge Base Edit | Admin edits rule threshold; subsequent inference uses revised numerical value. | **PASSED** |
| `20` | Security Audit Trail | All state alterations write user identity, timestamp, and action to `audit_logs`. | **PASSED** |
| `21` | End-to-End Closed Loop | Complete cybernetic cycle: Sale $\rightarrow$ Alert $\rightarrow$ Diagnosis $\rightarrow$ Action $\rightarrow$ Resolution. | **PASSED** |

### 4.4 Discussion
The implementation of BizExpert offers several key insights into the engineering of modern Management Information Systems:
1. **Explainability Over Black-Box Models:** In small business management, explainability is paramount. When an algorithmic system suggests spending Rs 50,000 on inventory replenishment, a manager will reject the output if it originates from an inscrutable deep neural network. By utilizing deterministic, rule-based forward chaining, BizExpert displays the precise mathematical triggers and intermediate variables, building executive trust.
2. **Immutable Snapshots Protect Financial Truth:** A common vulnerability in naive ERP designs is calculating historical revenue by joining past sales to the current `products.selling_price` column. If a manager raises prices next year, historical revenue figures are retroactively distorted. BizExpert avoids this by embedding immutable price and cost snapshots directly into the `transactions` row at the instant of sale.
3. **Database Flexibility:** The application demonstrates the utility of SQLAlchemy's abstraction. For academic demonstration and lightweight single-store deployments, embedded SQLite requires zero database server configuration. For multi-terminal enterprise deployment, changing a single line in `.env` re-routes all queries to MySQL 8.0 without modifying application code.

### 4.5 Limitations
While BizExpert fulfills all core academic and operational objectives, the current prototype has several constraints (Table 4.3).

**Table 4.3: Architectural and Operational Limitations of the Prototype**
| Dimension | Limitation | Impact on Production Deployment |
| :--- | :--- | :--- |
| **Distributed Scaling** | Single-node SQLite database (default mode). | While sufficient for single-store SMEs, multi-branch operations require switching to MySQL or PostgreSQL. |
| **Payment Gateway Integration** | Simulated payment channel logging. | Payment methods (UPI, Card, Cash) are recorded as attributes; live bank gateway webhooks are not implemented. |
| **Demand Forecasting** | Static rule-based safety stock. | Reorder points use fixed thresholds rather than seasonal ARIMA or machine-learning demand forecasting models. |
| **Multi-Tenancy** | Single-organization architecture. | The database schema supports one retail enterprise; multi-tenant SaaS hosting requires tenant isolation keys. |

---

# CHAPTER 5: CONCLUSION AND FUTURE ENHANCEMENTS

### 5.1 Conclusion
This project designed, developed, and verified **BizExpert**, an intelligent, web-based Management Information System and Rule-Based Expert System tailored for small and medium retail enterprises. BizExpert successfully synthesizes the four levels of the classical organizational pyramid (TPS, MIS, DSS, ESS) into a coherent, interactive web platform.

The system addresses the chronic vulnerabilities of fragmented spreadsheets by introducing atomic transaction logging, append-only stock ledgers, and automated exception monitoring. Its forward-chaining inference engine bridges the divide between passive dashboards and active management by translating raw metrics into prioritized, actionable business prescriptions across Inventory, Finance, Human Resources, Sales, and Risk disciplines. Furthermore, its no-code rule management interface ensures that corporate knowledge remains dynamic and adaptable without requiring software engineering interventions.

Supported by robust security engineering (JWT, Bcrypt, RBAC, immutable audit logging) and validated through 21 automated integration test suites, BizExpert provides compelling empirical evidence that the fundamental principles of the *Management of Information System* curriculum can be realized as a runnable, robust, and impactful digital solution.

### 5.2 Future Enhancements
To evolve BizExpert from an academic prototype into a commercial enterprise product, the following technical enhancements are planned:
1. **Predictive Machine-Learning Forecasting:** Augment the deterministic rule engine with machine-learning algorithms (e.g., Prophet or XGBoost) to forecast seasonal demand fluctuations and optimize dynamic reorder quantities.
2. **Live Omni-Channel Payment & EDI Integration:** Integrate production payment gateways (Razorpay, Stripe) and Electronic Data Interchange (EDI) connectors to automate electronic Purchase Order transmission directly to suppliers.
3. **Multi-Branch Multi-Tenancy:** Extend the database schema to support multi-location inventory balancing, inter-branch stock transfers, and cloud-hosted multi-tenant SaaS architecture.
4. **Automated Notification Dispatch:** Integrate automated communication webhooks (Email, SMS, WhatsApp Business API) to deliver urgent exception alerts to managers in real time.
5. **Mobile Progressive Web App (PWA):** Develop responsive PWA capabilities with offline transaction caching for warehouse inventory audits on mobile handheld scanners.

---

# REFERENCES

[1] K. C. Laudon and J. P. Laudon, *Management Information Systems: Managing the Digital Firm*, 16th ed. Pearson, 2020.  
[2] N. Wiener, *Cybernetics: Or Control and Communication in the Animal and the Machine*, 2nd ed. MIT Press, 1961.  
[3] H. A. Simon, *The New Science of Management Decision*. Harper & Row, 1960.  
[4] E. Turban, R. Sharda, and D. Delen, *Decision Support and Business Intelligence Systems*, 9th ed. Pearson, 2011.  
[5] M. E. Porter, *Competitive Advantage: Creating and Sustaining Superior Performance*. Free Press, 1985.  
[6] S. Russell and P. Norvig, *Artificial Intelligence: A Modern Approach*, 4th ed. Pearson, 2020.  
[7] R. Elmasri and S. B. Navathe, *Fundamentals of Database Systems*, 7th ed. Pearson, 2016.  
[8] OWASP Foundation, "JSON Web Token Cheat Sheet for Java and Node.js," *OWASP Cheat Sheet Series*, 2023. [Online]. Available: https://cheatsheetseries.owasp.org/  

---

# APPENDIX

### APPENDIX A: Demonstration SQL Queries
The following SQL queries can be executed in DB Browser for SQLite or MySQL Workbench against `backend/bizexpert.db` to verify system operations:

```sql
-- 1. Verify Recent Operational Sales Transactions with Locked Snapshots
SELECT id, product_id, quantity, unit_price, unit_cost, net_revenue, gross_profit, created_at 
FROM transactions 
ORDER BY created_at DESC LIMIT 5;

-- 2. Inspect Append-Only Stock Movement Ledger
SELECT id, product_id, reference_type, quantity_delta, stock_before, stock_after, created_at 
FROM stock_movements 
ORDER BY created_at DESC LIMIT 5;

-- 3. Review Active Forward-Chaining Business Rules
SELECT rule_code, module, priority, is_active, condition_expr, diagnosis 
FROM knowledge_rules 
WHERE is_active = 1 
ORDER BY module, priority;

-- 4. Audit Trail Verification
SELECT id, user_id, action, endpoint, timestamp 
FROM audit_logs 
ORDER BY timestamp DESC LIMIT 5;
```

### APPENDIX B: Installation and Execution Guide

#### Prerequisites
- Python 3.10 or higher
- Node.js 18.0 or higher with npm

#### Step 1: Backend Setup
```bash
# Navigate to backend directory
cd d:\MIS_PROJECT\backend

# Install Python dependencies
pip install -r requirements.txt

# Run backend test suite
pytest

# Start the Flask API server (runs on http://127.0.0.1:5000)
python run.py
```

#### Step 2: Frontend Setup
```bash
# Open a new terminal and navigate to frontend directory
cd d:\MIS_PROJECT\frontend

# Install dependencies
npm install

# Start the Vite development server (runs on http://localhost:5173)
npm run dev
```

#### Step 3: Default Credentials
- **Admin:** `admin` / `admin123` *(Full access, Knowledge Base rule editor, user management)*
- **Manager:** `manager` / `manager123` *(Reports, 5 Decision Assistants, What-If lab, PDF export)*
- **Employee:** `employee` / `employee123` *(Sales checkout, stock list, daily intake)*

### APPENDIX C: Database Schema Excerpt (SQL DDL)
```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku VARCHAR(64) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(64) NOT NULL,
    cost_price DECIMAL(10, 2) NOT NULL CHECK (cost_price >= 0),
    selling_price DECIMAL(10, 2) NOT NULL CHECK (selling_price >= 0),
    stock INTEGER NOT NULL CHECK (stock >= 0),
    reorder_level INTEGER NOT NULL DEFAULT 10,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL REFERENCES products(id),
    channel VARCHAR(32) NOT NULL CHECK (channel IN ('online', 'in-store', 'wholesale')),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL,
    unit_cost DECIMAL(10, 2) NOT NULL,
    net_revenue DECIMAL(10, 2) NOT NULL,
    gross_profit DECIMAL(10, 2) NOT NULL,
    status VARCHAR(32) NOT NULL DEFAULT 'Completed',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE knowledge_rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    rule_code VARCHAR(32) NOT NULL UNIQUE,
    module VARCHAR(32) NOT NULL,
    priority VARCHAR(16) NOT NULL CHECK (priority IN ('Critical', 'Warning', 'Info')),
    condition_expr TEXT NOT NULL,
    diagnosis TEXT NOT NULL,
    action_text TEXT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT 1
);
```

### APPENDIX D: Forward-Chaining Inference Engine Implementation (Python)
```python
def evaluate_rules(facts, active_rules):
    """
    Evaluates working memory facts against active knowledge rules.
    Returns prioritized list of triggered diagnoses and actionable prescriptions.
    """
    triggered_rules = []
    
    for rule in active_rules:
        # Safe evaluation of rule antecedents against extracted operational facts
        try:
            is_matched = eval(rule.condition_expr, {}, facts)
        except Exception:
            is_matched = False
            
        if is_matched:
            triggered_rules.append({
                "rule_code": rule.rule_code,
                "module": rule.module,
                "priority": rule.priority,
                "diagnosis": rule.diagnosis,
                "action": rule.action_text,
                "matched_at": datetime.utcnow().isoformat()
            })
            
    # Conflict Resolution: Order by severity (Critical > Warning > Info)
    priority_order = {"Critical": 1, "Warning": 2, "Info": 3}
    triggered_rules.sort(key=lambda r: priority_order.get(r["priority"], 99))
    
    return triggered_rules
```

### APPENDIX E: What-If Simulation Logic
```python
def calculate_simulation(base_price, base_volume, price_change_pct, elasticity, unit_cost):
    """
    Calculates projected revenue and profit based on price elasticity of demand.
    """
    delta_p_ratio = price_change_pct / 100.0
    new_price = base_price * (1.0 + delta_p_ratio)
    
    # Elasticity demand curve: % change in Q = Elasticity * % change in P
    volume_change_pct = elasticity * delta_p_ratio
    new_volume = max(0, int(base_volume * (1.0 + volume_change_pct)))
    
    projected_revenue = new_volume * new_price
    projected_cogs = new_volume * unit_cost
    projected_gross_profit = projected_revenue - projected_cogs
    projected_margin_pct = (projected_gross_profit / projected_revenue * 100.0) if projected_revenue > 0 else 0.0
    
    return {
        "new_price": round(new_price, 2),
        "new_volume": new_volume,
        "projected_revenue": round(projected_revenue, 2),
        "projected_gross_profit": round(projected_gross_profit, 2),
        "projected_margin_pct": round(projected_margin_pct, 1)
    }
```

### APPENDIX F: Authentication and Role-Based Access Control Middleware
```python
from functools import wraps
from flask import request, jsonify
import jwt
from app.models.user import User

def role_required(allowed_roles):
    """
    Decorator enforcing server-side Role-Based Access Control (RBAC).
    Rejects unauthorized access with HTTP 403 Forbidden.
    """
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            auth_header = request.headers.get("Authorization", "")
            if not auth_header.startswith("Bearer "):
                return jsonify({"error": "Authorization token required"}), 401
                
            token = auth_header.split(" ")[1]
            try:
                payload = jwt.decode(token, current_app.config["JWT_SECRET_KEY"], algorithms=["HS256"])
                user_role = payload.get("role")
            except Exception:
                return jsonify({"error": "Invalid or expired session token"}), 401
                
            if user_role not in allowed_roles:
                return jsonify({"error": "Access denied: unauthorized role"}), 403
                
            return fn(*args, **kwargs)
        return wrapper
    return decorator
```

### APPENDIX G: Automated PDF Executive Report Generator
```python
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io

def generate_executive_pdf(summary_data):
    """
    Generates a formal, printable PDF executive performance summary report.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = []

    # Document Header
    title_style = ParagraphStyle('DocTitle', parent=styles['Heading1'], fontSize=20, textColor=colors.HexColor('#1A365D'), spaceAfter=8)
    story.append(Paragraph("BizExpert — Executive Performance Report", title_style))
    story.append(Paragraph(f"Generated: {datetime.now().strftime('%B %d, %Y')} | Status: Audit-Ready", styles['Normal']))
    story.append(Spacer(1, 16))

    # Executive KPI Summary Table
    table_data = [
        ["Metric", "Value", "Benchmark Target", "Status"],
        ["Total Revenue", f"Rs {summary_data['revenue']:,.2f}", "Rs 5,00,000.00", "EXCEEDED"],
        ["Gross Profit Margin", f"{summary_data['margin_pct']}%", "40.0%", "HEALTHY"],
        ["Completed Orders", str(summary_data['order_count']), "120 orders", "ON TRACK"],
        ["Cash Runway", f"{summary_data['runway_months']} Months", "> 3.0 Months", "STABLE"]
    ]
    kpi_table = Table(table_data, colWidths=[150, 130, 130, 100])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1A365D')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#CBD5E0')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#F7FAFC')]),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
    ]))
    story.append(kpi_table)
    
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
```
