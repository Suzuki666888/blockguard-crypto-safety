# BlockGuard - Your Crypto Safety Guardian

## Overview

**BlockGuard has been transformed from B2B enterprise platform to a consumer-focused (To-C) crypto safety product.** The platform provides real-time risk detection when users attempt to send crypto to potentially dangerous addresses, protecting them from scams, phishing, and fraud.

**Core Value Proposition**: Check any crypto address in under 5 seconds and get instant risk scores (0-100) before sending funds.

Built with Streamlit for the web interface, Flask API for Chrome extension, and PostgreSQL for data persistence. Features bilingual support (English/Chinese), Chrome extension for point-of-transaction protection, interactive fund flow visualization, PDF evidence packages, and real-world case studies.

## Recent Changes (Phase 4 - To-C Transformation Complete)

**Date: October 2025**

### Phase 4: To-C Interface Transformation ✅
1. **Homepage Redesign (Task 4.1)** - Transformed from B2B dashboard to consumer-friendly single-address checker
   - Centered layout (was: wide enterprise view)
   - Single address input with prominent "Check Safety Now" button
   - Large, color-coded risk display (0-100 score with RED/YELLOW/GREEN badges)
   - Clear recommendations ("DO NOT SEND" vs "PROCEED WITH CAUTION" vs "SAFE")
   - Stats section, "How It Works" cards, Chrome extension CTA

2. **Case Studies Page (Task 4.2)** - Created `/Case_Studies` page with 3 real-world anonymized examples
   - Case #1: NFT Phishing Scam ($127K loss, shows how BlockGuard detects phishing addresses)
   - Case #2: Wallet Compromise via Malware ($243K loss, demonstrates fund flow tracking)
   - Case #3: Tornado Cash Laundering ($1.2M loss, mixer detection capabilities)
   - Each case includes story, BlockGuard detection, and lessons learned

3. **Demo Video Script (Task 4.3)** - Comprehensive 60-second product demo script
   - Shot-by-shot storyboard with exact UI interactions
   - Chrome extension capture instructions (setup, recording, troubleshooting)
   - Multiple format variations (60s main, 30s TikTok/Reels)
   - Distribution guide for Product Hunt, Twitter, YouTube

4. **1-Pager Product Intro (Task 4.4)** - Professional pitch document
   - Problem/solution narrative ($5.6B scam losses, real-time protection)
   - Market sizing (TAM/SAM/SOM), business model (Freemium SaaS, $9.99/mo)
   - Competitive positioning vs enterprise tools, wallet built-ins, explorers
   - Go-to-market strategy, traction metrics, investor CTA

### Phase 3: Evidence Package & LLM Integration ✅
- PDF/ZIP evidence packages with ReportLab (transaction tables, graphs, timelines)
- LLM-generated executive summaries using OpenAI API (graceful fallback to templates)
- PNG graph exports using kaleido library

### Phases 1-2: Foundation ✅
- Risk scoring API (0-100), Chrome extension framework, fund flow explorer, malicious data integration

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
**Technology**: Streamlit multi-page application
- **Main Application**: `app.py` serves as the landing page with overview metrics and dashboard
- **Page Organization**: Modular page structure under `/pages` directory for different functional areas:
  - Risk Scoring (`1_Risk_Scoring.py`)
  - Fund Flow Explorer (`2_Fund_Flow_Explorer.py`)
  - Risk Detection Engine (`3_Risk_Detection.py`)
  - Compliance Reports (`4_Compliance_Reports.py`)
  - Alert Monitoring (`5_Alert_Monitoring.py`)
  - Case Management (`6_Case_Management.py`)

**Rationale**: Streamlit's multi-page architecture provides clean separation of concerns while maintaining a cohesive user experience. Each page focuses on a specific workflow without cluttering the main interface.

**State Management**: Uses Streamlit's session_state for persisting user preferences (language selection) across page navigation.

### Backend Architecture

**Risk Assessment Engine** (`utils/risk_engine.py`):
- Implements weighted multi-factor risk scoring algorithm
- Analyzes addresses based on: mixing patterns (25%), blacklist connections (30%), velocity anomalies (20%), geographic risk (15%), and contract interactions (10%)
- Provides explainable risk factors for audit trails
- Detects high-risk patterns like mixer services, sanctioned entities, and ransomware payments

**Graph Generation** (`utils/graph_generator.py`):
- Utilizes NetworkX for graph construction and analysis
- Generates interactive fund flow visualizations with Plotly
- Supports configurable depth traversal, amount filtering, and time windows
- Color-codes nodes by risk level and blockchain network
- Implements bidirectional transaction analysis

**Compliance Tools** (`utils/compliance_tools.py`):
- Automates Suspicious Activity Report (SAR) generation
- Provides templated compliance document creation
- Supports regulatory reporting workflows

**Translation System** (`utils/translations.py`):
- Centralized bilingual text management (English/Chinese)
- Key-based lookup system for consistent UI labeling
- Easily extensible for additional languages

### Data Storage

**Database System**: PostgreSQL with SQLAlchemy ORM
- **Connection Management**: `utils/database.py` provides session factory and connection pooling
- **Schema Initialization**: Automatic table creation on application startup
- **Core Tables**:
  - `cases`: Investigation case tracking with metadata
  - `sars`: Suspicious Activity Reports storage
  - `alerts`: Real-time alert management
  - `risk_assessments`: Historical risk analysis records
  - `audit_logs`: Complete audit trail for compliance

**Rationale**: PostgreSQL chosen for ACID compliance requirements in financial/compliance systems, robust transaction support, and JSON field capabilities for flexible metadata storage.

**CRUD Operations** (`utils/db_operations.py`):
- Provides data access layer abstraction
- Implements case, SAR, alert, and audit operations
- Returns Python dictionaries/DataFrames for easy integration with Streamlit

### Design Patterns

**Context Manager Pattern**: Database sessions managed via context managers to ensure proper resource cleanup and transaction handling

**Factory Pattern**: Session factory for database connections with connection pooling and pre-ping health checks

**Utility Pattern**: Modular utility classes (RiskEngine, GraphGenerator, ComplianceTools) provide reusable functionality across pages

**Data Flow**:
1. User input captured in Streamlit pages
2. Utility modules process data (risk analysis, graph generation, compliance)
3. Results stored in PostgreSQL via db_operations layer
4. Visualizations rendered with Plotly
5. Audit logs automatically created for compliance tracking

## External Dependencies

### Visualization & UI
- **Streamlit**: Web application framework and UI components
- **Plotly**: Interactive charting (plotly.express for quick charts, plotly.graph_objects for custom visualizations)

### Data Processing
- **Pandas**: DataFrame operations and data manipulation
- **NumPy**: Numerical computations and array operations
- **NetworkX**: Graph theory operations and network analysis

### Database
- **PostgreSQL**: Primary data store (connection via DATABASE_URL environment variable)
- **SQLAlchemy**: ORM and database abstraction layer

### Blockchain Networks Supported
The application monitors multiple blockchain networks:
- Ethereum
- Binance Smart Chain (BSC)
- Arbitrum
- Polygon
- Solana

**Note**: While the application currently uses mock/simulated blockchain data, it is architected to integrate with real blockchain APIs and node providers for production deployment.

### Configuration
- **Environment Variables**: DATABASE_URL for PostgreSQL connection string
- **Session State**: Language preference and user settings persisted in Streamlit session