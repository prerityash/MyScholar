import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

BASE_DIR = "d:/NextJs/SIS"
OUTPUT_DOCX = os.path.join(BASE_DIR, "Software_Requirements_Specification_MyScholar.docx")

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_callout(doc, text, title="NOTE"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(6.5)
    cell = table.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    run_t = p.add_run(f"[{title}] ")
    run_t.bold = True
    run_t.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    run_b = p.add_run(text)
    run_b.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    run_b.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def format_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    if level == 1:
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(6)
        for r in h.runs:
            r.font.size = Pt(16)
            r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            r.bold = True
    elif level == 2:
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(4)
        for r in h.runs:
            r.font.size = Pt(13)
            r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
            r.bold = True
    elif level == 3:
        h.paragraph_format.space_before = Pt(7)
        h.paragraph_format.space_after = Pt(2)
        for r in h.runs:
            r.font.size = Pt(11)
            r.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
            r.bold = True
    return h

def add_p(doc, text, bold_prefix=None, space_after=6, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r = p.add_run(text)
    r.italic = italic
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    r.font.size = Pt(10.5)
    return p

def add_bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r = p.add_run(text)
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    r.font.size = Pt(10)
    return p

def add_figure(doc, image_path, caption):
    if os.path.exists(image_path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run()
        run.add_picture(image_path, width=Inches(6.2))
        
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(0)
        cp.paragraph_format.space_after = Pt(12)
        r_cap = cp.add_run(caption)
        r_cap.italic = True
        r_cap.font.size = Pt(9.5)
        r_cap.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

def generate_document():
    doc = Document()

    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Base normal style font
    style_normal = doc.styles['Normal']
    font = style_normal.font
    font.name = 'Calibri'
    font.size = Pt(10.5)
    font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # ─────────────────────────────────────────────────────────
    # COVER / TITLE HEADER BLOCK
    # ─────────────────────────────────────────────────────────
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(24)
    title_p.paragraph_format.space_after = Pt(4)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = title_p.add_run("SOFTWARE REQUIREMENTS SPECIFICATION")
    r_title.bold = True
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_before = Pt(2)
    sub_p.paragraph_format.space_after = Pt(24)
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = sub_p.add_run("MyScholar: AI-Powered Scholarship Integrity & Fraud Detection System")
    r_sub.font.size = Pt(14)
    r_sub.bold = True
    r_sub.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)

    # Metadata Table
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    meta_table.columns[0].width = Inches(2.2)
    meta_table.columns[1].width = Inches(4.3)

    meta_rows = [
        ("Course Code:", "[To be filled: e.g., CSE302 / SWE301]"),
        ("Course Name:", "[To be filled: e.g., Software Engineering / Software Project Management]"),
        ("Student Names:", "[To be filled: e.g., Prerit Yash / Student Name 2]"),
        ("Registration Numbers:", "[To be filled: e.g., 12XXXXXX, 12YYYYYY]"),
        ("Assessment Target:", "Continuous Assessment 3 (CA-3)"),
        ("Academic Term:", "Autumn 2026")
    ]

    for idx, (label, val) in enumerate(meta_rows):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        set_cell_background(c0, "F8FAFC")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
        set_cell_margins(c1, top=60, bottom=60, left=100, right=100)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(10)
        r0.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.size = Pt(10)
        if "[To be filled" in val:
            r1.font.color.rgb = RGBColor(0xDC, 0x26, 0x26)
            r1.bold = True
        else:
            r1.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    doc.add_page_break()

    # ─────────────────────────────────────────────────────────
    # REVISION HISTORY & TOC
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "Revision History", level=1)
    rev_table = doc.add_table(rows=4, cols=4)
    rev_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    rev_table.autofit = False
    rev_table.columns[0].width = Inches(0.9)
    rev_table.columns[1].width = Inches(1.3)
    rev_table.columns[2].width = Inches(3.0)
    rev_table.columns[3].width = Inches(1.3)

    headers = ["Version", "Date", "Description", "Author"]
    for i, h in enumerate(headers):
        cell = rev_table.rows[0].cells[i]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        r.font.size = Pt(9.5)

    history_data = [
        ("1.0", "Oct 15, 2026", "Initial System Inception & Draft Architecture", "[To be filled: Student Name]"),
        ("1.5", "Nov 10, 2026", "Integrated Heuristic Rules & Gemini AI Pipeline", "[To be filled: Student Name]"),
        ("2.0", "Nov 28, 2026", "Full SRS Baseline for CA-3 (Zod, Inverted Scoring, Auth)", "[To be filled: Student Name]")
    ]

    for row_idx, data in enumerate(history_data, start=1):
        bg = "FFFFFF" if row_idx % 2 == 1 else "F8FAFC"
        for col_idx, text in enumerate(data):
            cell = rev_table.rows[row_idx].cells[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.size = Pt(9)
            if col_idx == 0:
                r.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    format_heading(doc, "Table of Contents", level=1)
    toc_items = [
        "1. Introduction ........................................................................................................................ 1",
        "   1.1 Purpose ....................................................................................................................... 1",
        "   1.2 Scope ......................................................................................................................... 1",
        "   1.3 Definitions, Acronyms, and Abbreviations .................................................................... 1",
        "   1.4 References ................................................................................................................... 2",
        "   1.5 Overview ...................................................................................................................... 2",
        "2. General Description ................................................................................................................ 2",
        "   2.1 Product Perspective ..................................................................................................... 2",
        "   2.2 Product Functions ........................................................................................................ 3",
        "   2.3 User Characteristics ..................................................................................................... 3",
        "   2.4 General Constraints ..................................................................................................... 3",
        "   2.5 Assumptions and Dependencies ................................................................................... 4",
        "3. Specific Requirements ........................................................................................................... 4",
        "   3.1 External Interface Requirements ................................................................................... 4",
        "       3.1.1 User Interfaces .................................................................................................... 4",
        "       3.1.2 Hardware Interfaces ............................................................................................ 4",
        "       3.1.3 Software Interfaces ............................................................................................ 5",
        "       3.1.4 Communications Interfaces ................................................................................ 5",
        "   3.2 Functional Requirements .............................................................................................. 5",
        "       3.2.1 User Authentication & Session Security .............................................................. 5",
        "       3.2.2 Scholarship Input Parsing & Schema Validation ................................................. 5",
        "       3.2.3 Hybrid Dual-Layer Fraud Analysis ........................................................................ 6",
        "       3.2.4 Dynamic Deductive Scoring & Risk Assessment .................................................. 6",
        "       3.2.5 Interactive Verification Reporting & Evidence Breakdown .................................... 7",
        "   3.5 Non-Functional Requirements ....................................................................................... 7",
        "       3.5.1 Performance ...................................................................................................... 7",
        "       3.5.2 Reliability ........................................................................................................... 7",
        "       3.5.3 Availability .......................................................................................................... 8",
        "       3.5.4 Security ............................................................................................................... 8",
        "       3.5.5 Maintainability ................................................................................................... 8",
        "       3.5.6 Portability ........................................................................................................... 8",
        "   3.7 Design Constraints ........................................................................................................ 8",
        "   3.9 Other Requirements ...................................................................................................... 9",
        "4. Analysis Models ....................................................................................................................... 9",
        "   4.1 Data Flow Diagrams (DFD) ........................................................................................... 9",
        "       Level 0 DFD (Context Level) ......................................................................................... 9",
        "       Level 1 DFD (Decomposed Core Architecture) ............................................................ 10",
        "5. GitHub Link ............................................................................................................................. 11",
        "6. Deployed Link ......................................................................................................................... 11"
    ]
    for item in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(item)
        r.font.size = Pt(9.5)
        r.font.name = "Consolas"
        r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    doc.add_page_break()

    # ─────────────────────────────────────────────────────────
    # SECTION 1: INTRODUCTION
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "1. Introduction", level=1)
    add_p(doc, "The introduction provides an architectural and formal overview of the Software Requirements Specification (SRS) for the MyScholar platform. This document encapsulates all functional specifications, constraints, interfaces, and operational attributes necessary for software engineers, evaluators, and stakeholders to analyze, verify, and maintain the software system according to IEEE Std 830-1998 guidelines.")

    format_heading(doc, "1.1 Purpose", level=2)
    add_p(doc, "The primary purpose of this SRS is to formally delineate the functional, non-functional, and interface requirements for MyScholar (Scholarship Integrity & AI Fraud Detection System). The intended audience encompasses:")
    add_bullet(doc, "To implement system modules, API contracts, rules engines, and AI orchestration pipelines.", "• Software Developers & Architects: ")
    add_bullet(doc, "To execute black-box and white-box test suites, boundary checks, and regression audits.", "• QA Engineers & Testers: ")
    add_bullet(doc, "For evaluating technical depth, engineering methodology, and standards compliance for Continuous Assessment 3 (Autumn 2026).", "• Academic Faculty & Evaluators: ")
    add_bullet(doc, "To understand security assurances, detection limits, and score interpretations.", "• End Users (Students & Counselors): ")

    format_heading(doc, "1.2 Scope", level=2)
    add_p(doc, "MyScholar is an enterprise-grade academic fraud detection platform that identifies and classifies predatory, deceptive, and fraudulent scholarship opportunities targeting students in higher education. The system combines deterministic rule-based screening with generative artificial intelligence reasoning.", bold_prefix="System Identity: ")
    
    add_p(doc, "Key Capabilities (What the software WILL do):", bold_prefix="Functional Scope: ")
    add_bullet(doc, "Accept structured parameters including scholarship name, URL, organization name, application deadlines, grant amounts, eligibility criteria, and fee structures.", "1. Ingestion: ")
    add_bullet(doc, "Execute runtime data sanitization and contract validation using TypeScript-first Zod schemas.", "2. Schema Enforcement: ")
    add_bullet(doc, "Screen domains for high-risk TLDs (.xyz, .top, .buzz), IP hosting, and free email hosts (@gmail, @yahoo) on institutional claims.", "3. Deterministic Screening: ")
    add_bullet(doc, "Orchestrate context-aware linguistic and semantic analysis via Google Gemini API.", "4. Deep AI Reasoning: ")
    add_bullet(doc, "Compute a 100-point base score penalized through an inverted deduction model categorized into Domain, Financial, Urgency, and Organization risks.", "5. Inverted Deductive Scoring: ")
    add_bullet(doc, "Render real-time diagnostic reports with auto-scrolling viewport alignment, category breakdown graphs, and collapsible red-flag diagnostics.", "6. Visual Reporting: ")
    add_bullet(doc, "Manage secure student accounts using bcrypt password hashing and signed JWT session cookies.", "7. Authentication: ")

    add_p(doc, "Boundaries (What the software will NOT do):", bold_prefix="Exclusions: ")
    add_bullet(doc, "It will not automatically submit grant applications or bursary claims to external portals.")
    add_bullet(doc, "It will not process student banking transactions, tuition disbursements, or application fees.")
    add_bullet(doc, "It does not provide binding legal or institutional accreditation certification.")

    format_heading(doc, "1.3 Definitions, Acronyms, and Abbreviations", level=2)
    def_data = [
        ("SRS", "Software Requirements Specification (IEEE Std 830-1998 standard)"),
        ("AI / LLM", "Artificial Intelligence / Large Language Model (specifically Google Gemini)"),
        ("Zod", "TypeScript-first runtime schema validation and data sanitization library"),
        ("JWT", "JSON Web Token (RFC 7519) utilized for stateless authentication"),
        ("DFD", "Data Flow Diagram representing processes, stores, and data movements"),
        ("TLD", "Top-Level Domain (e.g., .gov, .edu, .org, .xyz, .buzz)"),
        ("DBT", "Direct Benefit Transfer (standard Indian government scholarship mechanism)")
    ]
    t_def = doc.add_table(rows=len(def_data)+1, cols=2)
    t_def.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_def.autofit = False
    t_def.columns[0].width = Inches(1.8)
    t_def.columns[1].width = Inches(4.7)
    for i, h in enumerate(["Term / Acronym", "Formal Definition"]):
        cell = t_def.rows[0].cells[i]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        r.font.size = Pt(9.5)
    for r_idx, (t, d) in enumerate(def_data, start=1):
        bg = "FFFFFF" if r_idx % 2 == 1 else "F8FAFC"
        c0, c1 = t_def.rows[r_idx].cells[0], t_def.rows[r_idx].cells[1]
        set_cell_background(c0, bg)
        set_cell_background(c1, bg)
        set_cell_margins(c0, top=50, bottom=50, left=100, right=100)
        set_cell_margins(c1, top=50, bottom=50, left=100, right=100)
        p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(t)
        r0.bold = True
        r0.font.size = Pt(9)
        r1 = p1.add_run(d)
        r1.font.size = Pt(9)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    format_heading(doc, "1.4 References", level=2)
    add_bullet(doc, "IEEE Recommended Practice for Software Requirements Specifications (IEEE Std 830-1998).")
    add_bullet(doc, "Next.js 16 Documentation: App Router, Server Components & Route Handlers (Vercel, 2026).")
    add_bullet(doc, "Google GenAI SDK Documentation: Gemini API Reference & Client Best Practices (Google DeepMind, 2026).")
    add_bullet(doc, "Zod Documentation: Type Inference, Schemas, and Parsing Mechanics (Colin McDonnell, 2026).")
    add_bullet(doc, "OWASP Top 10 Web Application Security Risks (OWASP Foundation, 2025).")

    format_heading(doc, "1.5 Overview", level=2)
    add_p(doc, "The remainder of this SRS describes the operational factors that govern the software product. Section 2 establishes the product perspective, user personas, general constraints, and dependencies. Section 3 formalizes detailed functional and non-functional requirements. Section 4 presents visual analysis models (Level 0 and Level 1 Data Flow Diagrams), followed by official GitHub and Deployment links in Sections 5 and 6.")

    # ─────────────────────────────────────────────────────────
    # SECTION 2: GENERAL DESCRIPTION
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "2. General Description", level=1)
    
    format_heading(doc, "2.1 Product Perspective", level=2)
    add_p(doc, "MyScholar is constructed as an autonomous, full-stack Next.js 16 web application. It acts as an intelligent intermediary between students seeking financial aid and external scholarship listings circulating across educational portals, social media, and forums. The platform is architected around a multi-tier design consisting of a responsive React 19 client layer, an App Router API layer, a dual-engine verification pipeline, and persistent JSON/session storage.")

    # Insert Architecture Diagram
    add_figure(doc, os.path.join(BASE_DIR, "system_architecture.png"), 
               "Figure 1: High-Level System Architecture of MyScholar")

    format_heading(doc, "2.2 Product Functions", level=2)
    add_bullet(doc, "Supports user registration, login, and secure session management using salted bcrypt hashing and HTTP-Only JWT cookies.", "1. User Authentication: ")
    add_bullet(doc, "Enforces strict input validation on all scholarship fields using Zod schemas to reject malformed data before reaching business logic.", "2. Ingestion & Validation: ")
    add_bullet(doc, "Instantly screens for high-risk TLDs, raw IP URLs, generic mail providers on institutional claims, and advance-fee scam keywords.", "3. Deterministic Heuristic Rules: ")
    add_bullet(doc, "Leverages Google Gemini API to analyze context, tone, urgency patterns, and qualitative credibility of scholarship listings.", "4. Semantic AI Reasoning: ")
    add_bullet(doc, "Computes an inverted trust score starting from a clean 100 baseline, applying weighted penalty deductions across four categories.", "5. Inverted Deductive Scoring: ")
    add_bullet(doc, "Auto-scrolls directly to the report header upon completion, displaying score gauges, category deduction bars, and expandable red flags.", "6. Visual Reporting: ")

    format_heading(doc, "2.3 User Characteristics", level=2)
    add_bullet(doc, "Undergraduate and graduate students seeking funding. Technical literacy ranges from beginner to intermediate. Highly susceptible to urgency cues, guaranteed grant promises, and predatory fees.", "• Students (Primary End Users): ")
    add_bullet(doc, "High school counselors and college financial aid officers auditing grants for advisees. Require transparent diagnostic evidence and category deductions.", "• Academic Counselors: ")
    add_bullet(doc, "Technical operators managing environment secrets (GEMINI_API_KEY, JWT_SECRET), tuning heuristic weights, and monitoring uptime.", "• System Administrators: ")

    format_heading(doc, "2.4 General Constraints", level=2)
    add_bullet(doc, "Relies on Google Gemini API uptime and network response latency (average 1.5s to 3.5s per analysis).", "• External API Latency: ")
    add_bullet(doc, "Outbound HTTPS (port 443) connectivity is mandatory for AI verification and external domain validation.", "• Network Access: ")
    add_bullet(doc, "Built for cloud and serverless deployment targets; must maintain stateless API routes with session data encapsulated in signed cookies.", "• Stateless Execution: ")
    add_bullet(doc, "Full compliance with modern ECMAScript standards across Chromium, WebKit, and Gecko browser engines.", "• Browser Support: ")

    format_heading(doc, "2.5 Assumptions and Dependencies", level=2)
    add_bullet(doc, "Users input scholarship details in English or romanized text.", "• Input Language: ")
    add_bullet(doc, "Active Node.js 18.18+ or 20+ runtime environment.", "• Platform: ")
    add_bullet(doc, "Valid and funded Google Gemini API credentials configured in environment variables.", "• AI Quota: ")

    # ─────────────────────────────────────────────────────────
    # SECTION 3: SPECIFIC REQUIREMENTS
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "3. Specific Requirements", level=1)

    format_heading(doc, "3.1 External Interface Requirements", level=2)
    format_heading(doc, "3.1.1 User Interfaces", level=3)
    add_p(doc, "The user interface utilizes a responsive CSS variables-based theme engine supporting Dark Mode (Navy #0a0f1c / Cyan #06b6d4 / Blue #3b82f6 with glassmorphic cards) and Light Mode. Key interface screens include:")
    add_bullet(doc, "Fixed top navigation containing brand identity, verification status pills, auth state buttons, and theme toggling.", "• Header / Navbar: ")
    add_bullet(doc, "Structured two-column form capturing scholarship parameters with real-time error banners and loading indicators.", "• Verification Form: ")
    add_bullet(doc, "Auto-scrolled view containing radial score dial (0-100), risk status badge (LOW, MEDIUM, HIGH), category deduction graph, and expandable red-flag drawer.", "• Diagnostic Report View: ")

    format_heading(doc, "3.1.2 Hardware Interfaces", level=3)
    add_p(doc, "Client hardware: Any desktop, tablet, or smartphone device with at least 2GB RAM and screen resolution of 360px width or higher. Server hardware: Minimum 1 vCPU and 1GB RAM on cloud virtual environments.")

    format_heading(doc, "3.1.3 Software Interfaces", level=3)
    add_bullet(doc, "Next.js 16.4.x running on Node.js 18.x or 20.x runtime.", "• Application Framework: ")
    add_bullet(doc, "Google Gemini Developer API via official SDK / REST endpoints.", "• External AI Service: ")
    add_bullet(doc, "JSON datastore with atomic file synchronization.", "• Datastore: ")

    format_heading(doc, "3.1.4 Communications Interfaces", level=3)
    add_p(doc, "All external and client-server communication is strictly secured over HTTPS (TLS 1.3). Data interchange is governed by standard UTF-8 encoded application/json payloads.")

    format_heading(doc, "3.2 Functional Requirements", level=2)

    format_heading(doc, "3.2.1 User Authentication & Session Security", level=3)
    add_bullet(doc, "Full student registration and login with encrypted credentials.", "3.2.1.1 Introduction: ")
    add_bullet(doc, "name, email, password.", "3.2.1.2 Inputs: ")
    add_bullet(doc, "Validate input with Zod schema; hash passwords using bcrypt (10 rounds); issue signed JWT with 7-day expiration in an HTTP-Only, SameSite cookie.", "3.2.1.3 Processing: ")
    add_bullet(doc, "JSON payload containing user profile data and authenticated session cookie.", "3.2.1.4 Outputs: ")
    add_bullet(doc, "Duplicate email returns HTTP 400; invalid credentials return HTTP 401.", "3.2.1.5 Error Handling: ")

    format_heading(doc, "3.2.2 Scholarship Input Parsing & Schema Validation", level=3)
    add_bullet(doc, "Runtime data verification before pipeline execution.", "3.2.2.1 Introduction: ")
    add_bullet(doc, "Scholarship submission payload (name, url, organizationName, description, contactEmail, etc.).", "3.2.2.2 Inputs: ")
    add_bullet(doc, "Parse via Zod scholarshipInputSchema verifying non-empty strings, URL schemes (http/https), valid email patterns, and string length boundaries.", "3.2.2.3 Processing: ")
    add_bullet(doc, "Sanitized and strongly-typed ScholarshipInput object.", "3.2.2.4 Outputs: ")
    add_bullet(doc, "Halts processing immediately on validation failure; returns formatted error messages to the client UI.", "3.2.2.5 Error Handling: ")

    format_heading(doc, "3.2.3 Hybrid Dual-Layer Fraud Analysis", level=3)
    add_bullet(doc, "Combines local deterministic rules with Google Gemini semantic reasoning.", "3.2.3.1 Introduction: ")
    add_bullet(doc, "Sanitized scholarship listing attributes.", "3.2.3.2 Inputs: ")
    add_bullet(doc, "Layer 1 matches regex patterns for fee traps, generic mail hosts on institutional claims, high-risk TLDs, and IP URLs. Layer 2 executes prompt-engineered Gemini AI analysis for qualitative deception.", "3.2.3.3 Processing: ")
    add_bullet(doc, "Consolidated, deduplicated array of detected red flags with severity classifications (Critical, High, Medium, Low).", "3.2.3.4 Outputs: ")
    add_bullet(doc, "If Gemini API fails (timeout/quota), the system falls back to heuristic results with an advisory warning.", "3.2.3.5 Error Handling: ")

    format_heading(doc, "3.2.4 Dynamic Deductive Scoring & Risk Assessment", level=3)
    add_bullet(doc, "Computes trust score from a clean baseline of 100 points.", "3.2.4.1 Introduction: ")
    add_bullet(doc, "Detected red-flag dataset.", "3.2.4.2 Inputs: ")
    add_bullet(doc, "Penalize 30 pts for Critical, 20 pts for High, 10 pts for Medium, 5 pts for Low. Total deduction = min(100, sum). Final Trust Score = 100 - Total Deduction. Classify into LOW RISK (80-100), MEDIUM RISK (50-79), HIGH RISK (0-49).", "3.2.4.3 Processing: ")
    add_bullet(doc, "Numeric score (0-100), risk status string, and category deduction breakdown.", "3.2.4.4 Outputs: ")
    add_bullet(doc, "Score clamped strictly within [0, 100] interval.", "3.2.4.5 Error Handling: ")

    format_heading(doc, "3.2.5 Interactive Verification Reporting & Evidence Breakdown", level=3)
    add_bullet(doc, "Presents verification findings to the user with optimal viewport positioning.", "3.2.5.1 Introduction: ")
    add_bullet(doc, "Completed verification report object.", "3.2.5.2 Inputs: ")
    add_bullet(doc, "Trigger smooth auto-scroll to report top; render radial score gauge; display category deduction bars; provide collapsible accordion for individual red flags with quote evidence.", "3.2.5.3 Processing: ")
    add_bullet(doc, "Interactive React 19 UI component tree.", "3.2.5.4 Outputs: ")
    add_bullet(doc, "Render user-friendly error card if response payload is corrupt.", "3.2.5.5 Error Handling: ")

    format_heading(doc, "3.5 Non-Functional Requirements", level=2)
    format_heading(doc, "3.5.1 Performance", level=3)
    add_bullet(doc, "Local heuristic execution and schema validation must complete in under 50 milliseconds.")
    add_bullet(doc, "End-to-end verification (including Google Gemini AI API round-trip) must complete in <= 4.0 seconds under normal internet bandwidth.")
    add_bullet(doc, "Client UI updates must execute within 16 milliseconds (60 FPS rendering).")

    format_heading(doc, "3.5.2 Reliability", level=3)
    add_bullet(doc, "Automatic fallback to heuristic engine if external AI fails, achieving > 99.5% operational continuity.")
    add_bullet(doc, "100% deterministic consistency in scoring identical inputs across the rules engine.")

    format_heading(doc, "3.5.3 Availability", level=3)
    add_bullet(doc, "Platform target uptime of 99.9% excluding planned maintenance intervals.")

    format_heading(doc, "3.5.4 Security", level=3)
    add_bullet(doc, "Passwords protected with salted bcrypt hashes (factor 10). Plaintext credentials never logged.")
    add_bullet(doc, "JWT session cookies stored with HttpOnly, Secure, and SameSite=Lax flags to mitigate XSS and CSRF attack surfaces.")
    add_bullet(doc, "Strict input parsing via Zod schemas to block payload injection attacks.")

    format_heading(doc, "3.5.5 Maintainability", level=3)
    add_bullet(doc, "High architectural modularity separating UI components, API route handlers, heuristic algorithms, and schema definitions.")
    add_bullet(doc, "Adherence to clean Git commit history and standard ESLint formatting conventions.")

    format_heading(doc, "3.5.6 Portability", level=3)
    add_bullet(doc, "Platform agnostic; runs identically across Windows, Linux, and macOS environments on Node.js 18+.")

    format_heading(doc, "3.7 Design Constraints", level=2)
    add_bullet(doc, "Next.js 16 App Router architecture with React 19 server and client component boundaries.")
    add_bullet(doc, "Webpack compilation fallback configured for compatibility on diverse target platforms.")

    format_heading(doc, "3.9 Other Requirements", level=2)
    add_bullet(doc, "Academic Integrity & Advisory Disclaimer: System explicitly states that outputs represent automated probabilistic fraud assessments rather than formal legal certifications.")

    # ─────────────────────────────────────────────────────────
    # SECTION 4: ANALYSIS MODELS
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "4. Analysis Models", level=1)
    add_p(doc, "Analysis models illustrate the functional decomposition, data flow dynamics, and system boundary interactions of the MyScholar platform. The diagrams below detail the end-to-end data trajectory from input capture through heuristic and AI evaluation to report delivery.")

    format_heading(doc, "4.1 Data Flow Diagrams (DFD)", level=2)

    format_heading(doc, "Level 0 DFD (Context Level)", level=3)
    add_p(doc, "The Level 0 Context Diagram depicts the primary system boundary. External entities comprise the Student User (who supplies listing data and receives diagnostic reports) and the Google Gemini AI Cloud Service (which receives analytical prompts and returns structured semantic assessments).")

    # Insert DFD Level 0 Diagram
    add_figure(doc, os.path.join(BASE_DIR, "dfd_level_0.png"), 
               "Figure 2: Data Flow Diagram (DFD) - Level 0 Context Level")

    format_heading(doc, "Level 1 DFD (Decomposed Core Architecture)", level=3)
    add_p(doc, "The Level 1 Diagram decomposes the system into discrete sub-processes: (1.0) Input Validation & Schema Enforcement, (2.0) Heuristic Rules Engine, (3.0) AI Semantic Orchestrator, (4.0) Deductive Scoring Engine, and (5.0) Report UI Synthesis, alongside the persistent Data Store (D1).")

    # Insert DFD Level 1 Diagram
    add_figure(doc, os.path.join(BASE_DIR, "dfd_level_1.png"), 
               "Figure 3: Data Flow Diagram (DFD) - Level 1 Decomposed Pipeline")

    # ─────────────────────────────────────────────────────────
    # SECTIONS 5 & 6: LINKS
    # ─────────────────────────────────────────────────────────
    format_heading(doc, "5. GitHub Link", level=1)
    add_p(doc, "Official open-source repository hosting the complete source code, tests, schemas, and documentation:", bold_prefix="Source Repository: ")
    add_bullet(doc, "https://github.com/prerityash/MyScholar.git", "• URL: ")
    add_bullet(doc, "main", "• Target Branch: ")

    format_heading(doc, "6. Deployed Link", level=1)
    add_p(doc, "Live production deployment endpoint accessible for evaluation:", bold_prefix="Production URL: ")
    add_bullet(doc, "[To be filled: e.g., https://myscholar-app.vercel.app / http://your-deployment-link]", "• Web Endpoint: ")

    # Save document
    doc.save(OUTPUT_DOCX)
    print(f"Document successfully created at: {OUTPUT_DOCX}")

if __name__ == '__main__':
    generate_document()
