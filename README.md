# BizExpert: An Intelligent Expert System for Organizational Management and Decision Support

## 1. Project Overview

**BizExpert** is a full-stack, rule-based expert system designed to help small and medium-sized enterprises (SMEs) make data-driven management decisions. Operating as an automated virtual business consultant, the system collects organizational transactional data, evaluates it against a knowledge base containing structured domain rules, identifies operational problems, calculates risk exposures, and generates actionable, explainable recommendations.

Unlike static reporting dashboards or simple CRUD software, BizExpert incorporates a forward-chaining inference engine that dynamically loads active business rules from the database, evaluates compound multi-condition logic, and explains the rationale behind every recommendation.

---

## 2. Key Features

- **Five Interconnected Expert Modules**:
  1. **Inventory Decision Assistant**: Detects low stock, overstocking, dead stock, expiring batches, and critical demand deficits.
  2. **Financial Decision Assistant**: Diagnoses net losses, compressed profit margins, excessive accounts receivable, and rapid expense growth.
  3. **Employee Management Assistant**: Audits staff attendance, productivity ratings, and task completion rates to recommend training or workload balancing.
  4. **Sales & Marketing Decision Assistant**: Evaluates sales velocity, customer acquisition conversion rates, marketing expense ROI, and customer complaint trends.
  5. **Business Risk Analysis Assistant**: Aggregates multi-module organizational risks into a prioritized Probability × Impact risk register (Low, Medium, High, Critical).

- **Core Expert System Engine**:
  - **Dynamic Knowledge Base**: Rules and conditional parameters are stored in the database. Administrators can create, edit, activate, or deactivate rules at runtime without modifying Python code.
  - **Forward-Chaining Inference Engine**: Recursively evaluates input facts against active condition trees (`AND`/`OR`, comparisons: `gt`, `lt`, `gte`, `lte`, `eq`, `neq`).
  - **Recommendation & Explanation Module**: Generates prioritized solutions paired with plain-language explanations detailing the exact fact values that triggered each rule.

- **Advanced Decision Support Capabilities**:
  - **What-If Scenario Simulation**: Allows managers to test hypothetical financial, inventory, or operational scenarios side-by-side with actual baseline values without mutating production records.
  - **Business Consultation Assistant**: An interactive query interface grounded in live database records, analysis history, and active knowledge rules.
  - **Executive PDF Report Generation**: Downloads formal decision audit reports via ReportLab with tables, status summaries, and mitigation plans.
  - **Notification Center**: Automated warning pipeline alerting managers to high-severity rule firings and critical risk levels.
  - **Data Import / Export**: CSV batch upload and data download capabilities for rapid onboarding.

- **Premium Neumorphic / Soft UI**:
  - Built with React, Vite, and Tailwind CSS using raised/inset neumorphic shadows, responsive navigation, and Recharts KPI visualization.

---

## 3. Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | React 18, Vite, Tailwind CSS, React Router v6, Recharts, Lucide React, Axios |
| **Backend** | Python 3.14+, Flask 3.1, Flask RESTful Blueprints, SQLAlchemy ORM, Flask-JWT-Extended, Flask-CORS, PyMySQL |
| **Data & Math** | Pandas, NumPy |
| **Reporting** | ReportLab |
| **Database** | MySQL (with SQLite compatibility for zero-config local testing) |
| **Security** | BCrypt password hashing, JWT access tokens, Role-Based Access Control (RBAC), Audit Logging |
| **Testing** | Pytest, Pytest-Flask |

---

## 4. MIS Concepts Implementation

BizExpert is designed around the core components of Management Information Systems:

### 1. Transaction Processing System (TPS)
Records operational transactional records such as inventory stock movements, monthly revenue/expense entries, customer purchases, customer complaints, and employee daily attendance/task submissions.

### 2. Management Information System (MIS)
Generates structured periodic reports and summaries for department heads, tracking metric trajectories and comparing current periods to historical baselines.

### 3. Decision Support System (DSS)
Provides What-If hypothetical modeling, sensitivity comparisons, and scenario projections so decision-makers can test alternative pricing, reorder points, or expense caps before committing resources.

### 4. Expert System (ES)
Applies human domain expertise encapsulated into structured rules. The inference engine derives new conclusions from transactional facts, diagnosing systemic issues and prescribing corrective actions with full transparency.

### 5. Enterprise Resource Planning (ERP) Integration
Unifies disparate business silos—Inventory, Finance, Human Resources, and Sales—into a unified data model where cross-functional dependencies are illuminated.

### 6. Customer Relationship Management (CRM)
Maintains customer profiles, lead conversion ratios, customer satisfaction/feedback scores, and complaint histories to safeguard brand equity.

### 7. Business Intelligence (BI)
Interactive visual dashboards with KPI metric cards, line charts, bar graphs, and distribution donuts highlighting operational trends in real time.

### 8. Knowledge Management (KM)
A database-driven rule repository preserving institutional memory and management policies. Best practices are formalized into executable criteria that outlast personnel changes.

### 9. Information System Security
Enforces strict authentication via JWT tokens, role-based authorization hierarchies (Admin, Manager, Employee), data isolation by organization, and immutable security audit trails.

---

## 5. System Architecture Diagrams

### System Architecture
```mermaid
flowchart TD
    subgraph Client_Layer ["Client Layer (Neumorphic UI)"]
        UI[React + Vite SPA]
        Router[React Router]
        Charts[Recharts Engine]
        AxiosClient[Axios + JWT Interceptor]
    end

    subgraph API_Gateway ["REST API Gateway (Flask)"]
        AuthBP[Auth & RBAC Middleware]
        InvBP[Inventory Controller]
        FinBP[Financial Controller]
        EmpBP[Employee Controller]
        SalesBP[Sales Controller]
        RiskBP[Risk Controller]
        KBBP[Knowledge Base Controller]
        ReportBP[ReportLab PDF Engine]
        ChatBP[Consultation Assistant]
    end

    subgraph Expert_System_Core ["Expert System Core"]
        IE[Forward-Chaining Inference Engine]
        CE[Condition Evaluator]
        RE[Recommendation Engine]
        EM[Explanation Module]
    end

    subgraph Persistence_Layer ["Data Tier"]
        DB[(MySQL / Relational DB)]
        KB_Table[(knowledge_rules & conditions)]
        History_Table[(analysis_history & recommendations)]
    end

    UI --> AxiosClient
    AxiosClient --> AuthBP
    AuthBP --> InvBP & FinBP & EmpBP & SalesBP & RiskBP & KBBP & ReportBP & ChatBP

    InvBP & FinBP & EmpBP & SalesBP & RiskBP --> IE
    IE --> KB_Table
    IE --> CE
    CE --> RE
    RE --> EM
    EM --> History_Table
    History_Table --> DB
```

### Entity-Relationship (ER) Diagram
```mermaid
erDiagram
    organizations ||--o{ users : employs
    organizations ||--o{ departments : contains
    organizations ||--o{ inventory : stocks
    organizations ||--o{ financial_records : tracks
    organizations ||--o{ sales_records : records
    organizations ||--o{ analysis_history : logs

    departments ||--o{ employees : assigns
    departments ||--o{ users : manages

    users ||--o{ analysis_history : executes
    users ||--o{ notifications : receives
    users ||--o{ audit_logs : generates

    knowledge_rules ||--o{ rule_conditions : defines
    analysis_history ||--o{ recommendations : produces
    analysis_history ||--o{ risk_assessments : evaluates

    organizations {
        int id PK
        string name
        string industry
        string size
    }

    users {
        int id PK
        string username UK
        string email UK
        string password_hash
        enum role
        int organization_id FK
    }

    knowledge_rules {
        int id PK
        string rule_id UK
        string rule_name
        enum module
        text recommendation
        text explanation_template
        enum priority
        enum risk_level
        boolean is_active
    }

    rule_conditions {
        int id PK
        int rule_id_fk FK
        string field_name
        enum operator
        float value
        enum logical_op
        int sequence
    }

    analysis_history {
        int id PK
        enum module
        json input_data
        json calculated_data
        boolean is_whatif
        string overall_status
        enum risk_level
        int rules_triggered_count
        int organization_id FK
        int user_id FK
    }

    recommendations {
        int id PK
        int analysis_id FK
        string rule_id
        text problem
        text action
        text explanation
        enum priority
        enum risk_level
    }
```

### Data Flow Diagram (DFD Level 0)
```mermaid
flowchart LR
    Manager((Manager / Admin))
    BizExpertSystem[BizExpert System]
    KnowledgeBase[(Knowledge Base)]
    OperationalDB[(Operational DB)]
    PDFReport[Audit Reports / PDFs]

    Manager -->|Submits Operational Data| BizExpertSystem
    Manager -->|Manages Business Rules| BizExpertSystem
    BizExpertSystem -->|Reads Active Rules| KnowledgeBase
    BizExpertSystem -->|Queries Records & Saves Audits| OperationalDB
    BizExpertSystem -->|Displays Recommendations & What-If| Manager
    BizExpertSystem -->|Outputs Formal Reports| PDFReport
```

### Sequence Diagram: Expert Analysis Execution
```mermaid
sequenceDiagram
    autonumber
    actor User as Business Manager
    participant UI as React Frontend
    participant API as Flask API
    participant Engine as Inference Engine
    participant DB as Knowledge Base (MySQL)
    participant Rec as Recommendation Engine

    User->>UI: Enters input data and clicks "Run Analysis"
    UI->>API: POST /api/analysis/run (module, input_data)
    API->>API: Compute derived facts (growth rates, ratios, deficits)
    API->>Engine: run(module, facts)
    Engine->>DB: Query active rules and conditions for module
    DB-->>Engine: Return active rules list
    loop For each rule
        Engine->>Engine: Evaluate condition tree (AND/OR, comparisons)
        alt Conditions Matched
            Engine->>Engine: Mark rule as FIRED
        end
    end
    Engine->>Rec: build_all_recommendations(fired_rules, facts)
    Rec->>Rec: Interpolate fact values into explanation template
    Rec-->>API: Return structured recommendations & status
    API->>DB: Persist analysis_history, recommendations, and audit logs
    API-->>UI: Return 200 OK with complete analysis payload
    UI-->>User: Render Neumorphic result cards, metrics, and visual process
```

---

## 6. Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js 18+ and npm
- MySQL Server (optional; SQLite works out of the box)

### 1. Backend Setup
```bash
cd backend

# Create and activate virtual environment (optional but recommended)
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
# Copy or edit .env:
# For MySQL: set DB_USER, DB_PASSWORD, DB_NAME in .env
# For zero-config SQLite: DATABASE_URL is already enabled in .env

# Seed database with sample organization, users, rules, and records
python seed.py

# Run the Flask backend server
python run.py
```
Backend will start on `http://localhost:5000`.

### 2. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```
Frontend will be available at `http://localhost:5173`.

---

## 7. Demo Credentials

The database seed provides three preconfigured accounts representing different organization roles:

| Role | Username | Password | Access Scope |
|---|---|---|---|
| **Admin** | `admin` | `Admin@1234` | Full access: Knowledge Base management, User management, System settings, All modules |
| **Manager** | `manager` | `Manager@1234` | Management modules, What-If simulation, PDF reports, Consultation assistant |
| **Employee** | `employee` | `Employee@1234` | Operational data entry (Inventory, Employee performance view) |

---

## 8. REST API Reference

| Endpoint | Method | Role | Description |
|---|---|---|---|
| `/api/auth/login` | POST | Public | Authenticate user and receive JWT access token |
| `/api/auth/register` | POST | Public | Register new user account |
| `/api/auth/me` | GET | Authenticated | Retrieve current user profile and role |
| `/api/dashboard/kpis` | GET | Authenticated | Retrieve executive dashboard metrics |
| `/api/dashboard/charts` | GET | Authenticated | Retrieve time-series data for Recharts visualizations |
| `/api/analysis/run` | POST | Authenticated | Run expert system analysis or What-If simulation |
| `/api/analysis/history` | GET | Authenticated | Query historical decision logs |
| `/api/knowledge-base/` | GET | Authenticated | List all business rules in knowledge base |
| `/api/knowledge-base/` | POST | Admin | Create a new business knowledge rule |
| `/api/knowledge-base/<id>` | PUT | Admin | Update rule conditions, template, or priority |
| `/api/knowledge-base/<id>/toggle`| POST | Admin | Activate or deactivate rule execution |
| `/api/consultation/ask` | POST | Authenticated | Ask question to database-grounded virtual assistant |
| `/api/reports/generate/<id>` | GET | Authenticated | Generate and stream executive PDF report |
| `/api/notifications/` | GET | Authenticated | Retrieve system notifications and alerts |
| `/api/settings/` | GET / POST | Admin | Inspect or update managerial evaluation thresholds |

---

## 9. Automated Testing

BizExpert includes a test suite covering the inference engine, condition evaluators, financial calculations, inventory thresholds, inactive rule filters, and API authentication.

Run tests:
```bash
cd backend
python -m pytest tests/test_expert_system.py
```
Output:
```
======================= 21 passed in 2.31s =======================
```
All 21 test scenarios validate that the inference engine and mathematical models execute consistently without side effects.

