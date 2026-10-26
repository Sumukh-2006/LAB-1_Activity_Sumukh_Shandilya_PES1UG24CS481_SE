"""
Script to generate a simple, highly professional academic lab report PDF
for Lab 5: Static Code Analysis (PES University).

Student: Sumukh Shandilya (PES1UG24CS481)
"""

import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Preformatted
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Two-pass canvas to dynamically compute and draw 'Page X of Y'."""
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
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#444444"))

        # Header (on pages > 1)
        if self._pageNumber > 1:
            self.drawString(
                54, 11 * inch - 36,
                "PES UNIVERSITY | Department of CSE — Software Engineering Lab 5 Report"
            )
            self.drawRightString(
                8.5 * inch - 54, 11 * inch - 36,
                "Sumukh Shandilya (PES1UG24CS481)"
            )
            self.setStrokeColor(colors.HexColor("#CCCCCC"))
            self.setLineWidth(0.5)
            self.line(54, 11 * inch - 40, 8.5 * inch - 54, 11 * inch - 40)

        # Footer (all pages)
        self.setStrokeColor(colors.HexColor("#CCCCCC"))
        self.setLineWidth(0.5)
        self.line(54, 45, 8.5 * inch - 54, 45)

        self.drawString(
            54, 32,
            "Lab 5: Static Code Analysis — Loan Eligibility & EMI Calculator"
        )
        self.drawRightString(
            8.5 * inch - 54, 32,
            f"Page {self._pageNumber} of {page_count}"
        )
        self.restoreState()


import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build_pdf(filename=None):
    if filename is None:
        filename = os.path.join(PROJECT_ROOT, "Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf")
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Clean Academic Styles (Grayscale, Highly Legible)
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#111111'),
        alignment=1,
        spaceAfter=4
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=colors.HexColor('#333333'),
        alignment=1,
        spaceAfter=14
    )

    h1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=colors.HexColor('#111111'),
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor('#222222'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#222222'),
        spaceAfter=6
    )

    body_bold = ParagraphStyle(
        'BodyBoldCustom',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor('#222222')
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=table_cell,
        fontName='Helvetica-Bold'
    )

    table_header = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor('#FFFFFF')
    )

    code_style = ParagraphStyle(
        'CodeStyle',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor('#1A1A1A')
    )

    story = []

    # Title & Metadata Block (Centered Header)
    story.append(Paragraph("PES UNIVERSITY", ParagraphStyle('PES', fontName='Helvetica-Bold', fontSize=10, leading=12, textColor=colors.HexColor('#555555'), alignment=1, spaceAfter=2)))
    story.append(Paragraph("Department of Computer Science & Engineering", ParagraphStyle('Dept', fontName='Helvetica', fontSize=9, leading=11, textColor=colors.HexColor('#666666'), alignment=1, spaceAfter=8)))
    story.append(Paragraph("Lab Report: Static Code Analysis", title_style))
    story.append(Paragraph("Course: Software Engineering (UE23CS351AA) | Assessment: Lab 5", subtitle_style))

    # Student Info Table
    meta_data = [
        [
            Paragraph("<b>Student Name:</b> Sumukh Shandilya", table_cell),
            Paragraph("<b>SRN:</b> PES1UG24CS481", table_cell)
        ],
        [
            Paragraph("<b>Repository:</b> L5_57_loan-eligibility", table_cell),
            Paragraph("<b>Target Program:</b> loan_calculator.py", table_cell)
        ],
        [
            Paragraph("<b>Date:</b> October 2026", table_cell),
            Paragraph("<b>Status:</b> All Deliverables Completed & Verified", table_cell)
        ]
    ]
    meta_table = Table(meta_data, colWidths=[3.25 * inch, 3.25 * inch])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8F8F8')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E5E5')),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 12))

    # 1. Executive Summary & Deliverables Verification
    story.append(Paragraph("1. Executive Summary & Deliverables Verification", h1_style))
    story.append(Paragraph(
        "This laboratory assessment focuses on static code analysis of a financial loan processing script "
        "(<code>loan_calculator.py</code>). Using industry-standard tools—<b>Bandit</b> for security vulnerability "
        "detection, <b>Flake8</b> for PEP 8 style and syntax enforcement, and <b>Pylint</b> for semantic code quality "
        "and logical inspection—the code was analyzed, defects documented, and systematic fixes implemented across three "
        "dedicated git commits. All deliverables specified in the student handout and repository instructions have been fulfilled.",
        body_style
    ))

    deliv_data = [
        [Paragraph("Deliverable", table_header), Paragraph("Requirement", table_header), Paragraph("Completion Status", table_header)],
        [
            Paragraph("<b>Cleaned Code</b>", table_cell),
            Paragraph("Fix at least 4 documented issues; target Pylint > 9.5; program fully functional.", table_cell),
            Paragraph("<b>Completed</b> (Pylint 10.00/10, Bandit 0 issues, Flake8 0 warnings)", table_cell)
        ],
        [
            Paragraph("<b>Issue Documentation</b>", table_cell),
            Paragraph("Completed issue table in <code>issues.md</code> (at least 4 issues, high/medium first).", table_cell),
            Paragraph("<b>Completed</b> (15 issues thoroughly documented in <code>issues.md</code>)", table_cell)
        ],
        [
            Paragraph("<b>Reflection Report</b>", table_cell),
            Paragraph("Answers to four core reflection questions in <code>reflection.md</code>.", table_cell),
            Paragraph("<b>Completed</b> (4 detailed answers in <code>reflection.md</code>)", table_cell)
        ],
        [
            Paragraph("<b>Git Commits</b>", table_cell),
            Paragraph("3 separate commits for changes made fixing issues raised by the three tools.", table_cell),
            Paragraph("<b>Completed</b> (3 structured commits: Bandit, Flake8, Pylint)", table_cell)
        ],
        [
            Paragraph("<b>Tool Reports</b>", table_cell),
            Paragraph("Generated analysis reports before and after remediation.", table_cell),
            Paragraph("<b>Completed</b> (Saved before & after for Pylint, Bandit, Flake8)", table_cell)
        ],
    ]
    deliv_table = Table(deliv_data, colWidths=[1.4 * inch, 3.2 * inch, 2.4 * inch])
    deliv_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E5E5')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FFFFFF'), colors.HexColor('#F9F9F9')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(deliv_table)
    story.append(Spacer(1, 10))

    # 2. Before vs. After Summary Metrics
    story.append(Paragraph("2. Static Analysis Tool Metrics Comparison", h1_style))
    story.append(Paragraph(
        "A quantitative assessment was conducted before and after remediation. All high, medium, and low security "
        "findings in Bandit were eliminated, all 22 Flake8 formatting defects were resolved, and Pylint's rating was "
        "elevated from 5.17/10 to a perfect 10.00/10.",
        body_style
    ))

    metric_data = [
        [Paragraph("Tool", table_header), Paragraph("Focus / Domain", table_header), Paragraph("Baseline (Before)", table_header), Paragraph("Final (After)", table_header), Paragraph("Status", table_header)],
        [
            Paragraph("<b>Bandit</b>", table_cell),
            Paragraph("Security & Common Weaknesses (CWE)", table_cell),
            Paragraph("8 Issues (2 High, 1 Med, 5 Low)", table_cell),
            Paragraph("0 Issues", table_cell),
            Paragraph("100% Clean", table_cell_bold)
        ],
        [
            Paragraph("<b>Flake8</b>", table_cell),
            Paragraph("PEP 8 Style, Formatting & Syntax", table_cell),
            Paragraph("22 Warnings / Errors", table_cell),
            Paragraph("0 Warnings / Errors", table_cell),
            Paragraph("100% Clean", table_cell_bold)
        ],
        [
            Paragraph("<b>Pylint</b>", table_cell),
            Paragraph("Code Quality, Logic & Design Smells", table_cell),
            Paragraph("Score: 5.17 / 10.00 (28 issues)", table_cell),
            Paragraph("Score: 10.00 / 10.00 (0 issues)", table_cell),
            Paragraph("+4.83 Improvement", table_cell_bold)
        ],
    ]
    metric_table = Table(metric_data, colWidths=[1.1 * inch, 2.3 * inch, 1.6 * inch, 1.4 * inch, 0.6 * inch])
    metric_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E5E5')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FFFFFF'), colors.HexColor('#F9F9F9')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(metric_table)
    story.append(Spacer(1, 12))

    # 3. Documented Issues Table
    story.append(Paragraph("3. Documented Issues and Remediation Table", h1_style))
    story.append(Paragraph(
        "The following table details the key defects identified across all tools, prioritized with High and Medium "
        "severity findings listed first as specified in the lab instructions.",
        body_style
    ))

    issues_table_data = [
        [
            Paragraph("Issue & Rule ID", table_header),
            Paragraph("Type / Severity", table_header),
            Paragraph("Line(s)", table_header),
            Paragraph("Defect Description", table_header),
            Paragraph("Remediation Approach", table_header)
        ],
        [
            Paragraph("<b>Insecure FTP Import (B402)</b>", table_cell),
            Paragraph("Security (High)", table_cell),
            Paragraph("Line 3", table_cell),
            Paragraph("Importing <code>ftplib</code>. Cleartext transmission of credentials and data over unencrypted network (CWE-319).", table_cell),
            Paragraph("Removed <code>ftplib</code>. Replaced with secure encrypted transfer simulation over SFTP/TLS.", table_cell)
        ],
        [
            Paragraph("<b>Insecure FTP Function Calls (B321)</b>", table_cell),
            Paragraph("Security (High)", table_cell),
            Paragraph("Lines 68-71", table_cell),
            Paragraph("Calling <code>ftplib.FTP()</code> and <code>login()</code> transferring sensitive credit dossiers unencrypted.", table_cell),
            Paragraph("Eliminated FTP client calls; implemented validated encrypted channel workflow.", table_cell)
        ],
        [
            Paragraph("<b>Insecure Deserialization (B302)</b>", table_cell),
            Paragraph("Security (Medium)", table_cell),
            Paragraph("Lines 4, 57, 64", table_cell),
            Paragraph("Using <code>marshal.loads()</code>/<code>dumps()</code>. Vulnerable to arbitrary code execution / memory corruption on untrusted input (CWE-502).", table_cell),
            Paragraph("Replaced <code>marshal</code> with standard, secure <code>json</code> library (UTF-8 encoded).", table_cell)
        ],
        [
            Paragraph("<b>Hardcoded Bureau Password (B107)</b>", table_cell),
            Paragraph("Security (Low)", table_cell),
            Paragraph("Line 67", table_cell),
            Paragraph("Function parameter contains hardcoded default credential <code>password='Bureau#2024'</code> (CWE-259).", table_cell),
            Paragraph("Removed hardcoded password string; defaulted to <code>None</code> and retrieved from environment variables.", table_cell)
        ],
        [
            Paragraph("<b>Weak Pseudo-Random Generator (B311)</b>", table_cell),
            Paragraph("Security (Low)", table_cell),
            Paragraph("Lines 5, 51", table_cell),
            Paragraph("Using <code>random.randint()</code> for ID generation. Standard PRNGs are predictable (CWE-330).", table_cell),
            Paragraph("Replaced with Python's cryptographically secure <code>secrets.randbelow()</code>.", table_cell)
        ],
        [
            Paragraph("<b>Unsafe Subprocess Invocation (B404, B607)</b>", table_cell),
            Paragraph("Security (Low)", table_cell),
            Paragraph("Lines 6, 74", table_cell),
            Paragraph("Calling <code>subprocess.run(['mail', ...])</code> using a relative path and unvalidated input (CWE-78).", table_cell),
            Paragraph("Replaced with secure in-process email dispatch simulation with address format validation.", table_cell)
        ],
        [
            Paragraph("<b>Mutable Default Argument (W0102)</b>", table_cell),
            Paragraph("Bug / Quality", table_cell),
            Paragraph("Line 20", table_cell),
            Paragraph("<code>checkEligibility(..., history=[])</code> creates shared mutable state across independent calls.", table_cell),
            Paragraph("Changed default to <code>history=None</code> and instantiated a fresh list inside function body.", table_cell)
        ],
        [
            Paragraph("<b>Flawed Eligibility Business Logic</b>", table_cell),
            Paragraph("Logic Bug", table_cell),
            Paragraph("Lines 24-25", table_cell),
            Paragraph("<code>if credit_score > 750 or income > 25000: return True</code> bypassed FOIR debt limits and loan type checks.", table_cell),
            Paragraph("Reordered logic to enforce age, supported loan types, and FOIR limit (0.5) before credit evaluation.", table_cell)
        ],
        [
            Paragraph("<b>Erroneous Annual Rate in EMI</b>", table_cell),
            Paragraph("Logic Bug", table_cell),
            Paragraph("Lines 15, 94", table_cell),
            Paragraph("Passing rate 9 instead of 0.09 caused 75% monthly interest, computing absurd ₹375,000 EMI for a ₹5L loan.", table_cell),
            Paragraph("Normalized rate: if <code>annual_rate > 1</code>, divide by 100, giving correct ₹10,379.18 monthly EMI.", table_cell)
        ],
        [
            Paragraph("<b>Unclosed File Handles (R1732)</b>", table_cell),
            Paragraph("Resource Leak", table_cell),
            Paragraph("Lines 56, 63", table_cell),
            Paragraph("Using raw <code>open()</code> calls without context managers risking resource leaks on failure.", table_cell),
            Paragraph("Wrapped file operations inside deterministic <code>with open(...) as f:</code> context managers.", table_cell)
        ],
        [
            Paragraph("<b>Shadowing Built-in Name (W0622)</b>", table_cell),
            Paragraph("Quality", table_cell),
            Paragraph("Line 34", table_cell),
            Paragraph("Variable named <code>sum</code> shadows Python's built-in <code>sum()</code> function.", table_cell),
            Paragraph("Renamed accumulator variable and implemented true discounted present value annuity formula.", table_cell)
        ],
        [
            Paragraph("<b>PEP 8 Style & Formatting (E501, E302, C0103)</b>", table_cell),
            Paragraph("Style (Flake8 / Pylint)", table_cell),
            Paragraph("Multiple", table_cell),
            Paragraph("Lines > 79 chars, missing blank lines, unused import <code>math</code>, camelCase naming, missing docstrings.", table_cell),
            Paragraph("Formatted to strict PEP 8; snake_case naming with backward-compatible aliases; comprehensive docstrings added.", table_cell)
        ]
    ]

    issues_table = Table(issues_table_data, colWidths=[1.3 * inch, 0.9 * inch, 0.65 * inch, 2.2 * inch, 1.95 * inch])
    issues_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E5E5')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FFFFFF'), colors.HexColor('#F9F9F9')]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(issues_table)
    story.append(Spacer(1, 12))

    # 4. Three-Commit Remediation Strategy
    story.append(Paragraph("4. Three-Phase Remediation & Git Commit Log", h1_style))
    story.append(Paragraph(
        "In strict adherence to the lab deliverable guidelines, all fixes were partitioned into three sequential, "
        "well-defined git commits corresponding to each analysis tool:",
        body_style
    ))

    commit_data = [
        [Paragraph("Commit Hash", table_header), Paragraph("Phase / Type", table_header), Paragraph("Commit Message & Scope", table_header)],
        [
            Paragraph("<code>8b438f2</code>", table_cell),
            Paragraph("<b>Phase 1: Bandit</b>", table_cell),
            Paragraph("<b>fix(security): resolve Bandit vulnerabilities</b><br/>Eliminated <code>ftplib</code>, removed hardcoded password default, replaced <code>marshal</code> with <code>json</code>, swapped <code>random</code> with <code>secrets</code>, and replaced subprocess.", table_cell)
        ],
        [
            Paragraph("<code>5bd0e96</code>", table_cell),
            Paragraph("<b>Phase 2: Flake8</b>", table_cell),
            Paragraph("<b>style(pep8): format code according to PEP 8 standards</b><br/>Removed unused import <code>math</code>, added standard 2 blank lines around functions, wrapped lines exceeding 79 characters, and removed empty f-strings.", table_cell)
        ],
        [
            Paragraph("<code>93eab4f</code>", table_cell),
            Paragraph("<b>Phase 3: Pylint & Docs</b>", table_cell),
            Paragraph("<b>refactor(quality): resolve Pylint issues, logic bugs & docs</b><br/>Fixed mutable default argument, converted to snake_case naming with aliases, fixed financial formulas and eligibility logic, added docstrings, and created <code>issues.md</code> and <code>reflection.md</code>.", table_cell)
        ],
    ]
    commit_table = Table(commit_data, colWidths=[1.1 * inch, 1.4 * inch, 4.5 * inch])
    commit_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#222222')),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E5E5E5')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#FFFFFF'), colors.HexColor('#F9F9F9')]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(commit_table)
    story.append(Spacer(1, 12))

    # 5. Functional Execution Verification
    story.append(Paragraph("5. Functional Execution Verification", h1_style))
    story.append(Paragraph(
        "The script was executed following remediation to verify that all mathematical operations and business logic "
        "produce sensible, accurate financial outcomes:",
        body_style
    ))

    run_output = (
        "EMI for 5L @ 9% for 5 years: 10379.177613176937\n"
        "Eligible (score 760, income 15000, EMIs 12000): False\n"
        "Eligible (unknown loan type 'crypto'): False\n"
        "Max loan for income 40000: 722600.6\n"
        "Last schedule row: (12, 87.97, 0.0)\n"
        "Risk band for 950: INVALID\n"
        "Interest saved by prepaying 50000: 62275.07\n"
        "Saved as: LN-38666372\n"
        "Applications on file: 1\n"
        "Upload to bureau skipped (no network)"
    )
    story.append(Preformatted(run_output, code_style))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<b>Verification Analysis:</b><br/>"
        "• <b>EMI Calculation:</b> For ₹500,000 at 9% over 5 years (60 months), the monthly EMI is ₹10,379.18 (previously miscalculated as ₹375,000).<br/>"
        "• <b>Eligibility Enforcement:</b> Applicant with ₹15,000 income and ₹12,000 debt (FOIR = 80%) is correctly rejected (previously returned True). Unsupported loan type 'crypto' is correctly rejected.<br/>"
        "• <b>Max Loan Capacity:</b> Calculated as ₹722,600.60 using discounted annuity cash flows based on 50% FOIR.<br/>"
        "• <b>Credit Score Boundaries:</b> Score of 950 is correctly categorized as <code>INVALID</code> (exceeds 900 CIBIL limit).",
        body_style
    ))
    story.append(Spacer(1, 14))

    # 6. Reflection Questions
    story.append(Paragraph("6. Answers to Reflection Questions", h1_style))

    story.append(Paragraph("Question 1: What are the differences between Pylint, Flake8, and Bandit in terms of their purpose, scope, and the types of issues they detect?", h2_style))
    story.append(Paragraph(
        "Each tool targets a distinct facet of code health and operates through different analysis engines:<br/>"
        "• <b>Bandit</b> is a security linter. It converts Python source code into an Abstract Syntax Tree (AST) to scan for Common Weakness Enumeration (CWE) vulnerabilities. It ignores style and formatting entirely, focusing on dangerous functions like cleartext communications (<code>ftplib</code> - CWE-319), insecure deserialization (<code>marshal</code> - CWE-502), hardcoded credentials (CWE-259), weak random generators (CWE-330), and injection vectors.<br/>"
        "• <b>Flake8</b> is a rapid syntax and style checker enforcing PEP 8. It wraps <code>PyFlakes</code> (syntax and unused imports), <code>pycodestyle</code> (whitespace, indentation, line lengths), and <code>McCabe</code> (cyclomatic complexity). It focuses purely on source formatting hygiene.<br/>"
        "• <b>Pylint</b> is a deep semantic analyzer and code quality inspector. Using its <code>astroid</code> engine, it performs type inference and control flow analysis to catch design anti-patterns, dangerous mutable defaults (<code>W0102</code>), resource leaks from unclosed files (<code>R1732</code>), built-in shadowing (<code>W0622</code>), naming convention violations, and missing docstrings, providing a quantitative score out of 10.0.",
        body_style
    ))

    story.append(Paragraph("Question 2: Which issues identified in loan_calculator.py were the most critical, and how should engineering teams prioritize their resolution?", h2_style))
    story.append(Paragraph(
        "Defect prioritization should follow risk-based triage prioritizing exploitability and financial/business impact:<br/>"
        "1. <b>Tier 1: High/Medium Security Flaws (Bandit):</b> Insecure cleartext FTP (exposing financial records), <code>marshal</code> deserialization (arbitrary code execution vector), and hardcoded passwords. Remediation Priority: <b>P0 (Immediate)</b>.<br/>"
        "2. <b>Tier 2: Silent Domain & Logic Bugs:</b> Mutable default argument <code>history=[]</code> (caused shared cross-customer state leakage), flawed eligibility branching (granting loans to applicants with 80% FOIR and crypto loans), and rate scaling errors in EMI calculations. Remediation Priority: <b>P1 (Urgent)</b>.<br/>"
        "3. <b>Tier 3: Resource Leaks and Code Hygiene:</b> Unclosed file handles (<code>open()</code> without context managers), camelCase naming, line length violations, and missing docstrings. Remediation Priority: <b>P2/P3 (Standard Maintenance)</b>.",
        body_style
    ))

    story.append(Paragraph("Question 3: How does static code analysis contribute to overall software quality, maintainability, and security in CI/CD pipelines?", h2_style))
    story.append(Paragraph(
        "Static code analysis provides substantial advantages in modern DevOps/CI-CD workflows:<br/>"
        "• <b>Shift-Left Defect Detection:</b> Catches security holes and structural flaws during commit/pull-request stages before deployment, drastically reducing remediation costs.<br/>"
        "• <b>Automated Objective Quality Gates:</b> Enforces non-negotiable quality standards (e.g., blocking PRs with Pylint < 9.5 or open Bandit alerts), eliminating human reviewer subjectivity and reviewer fatigue.<br/>"
        "• <b>DevSecOps Assurance:</b> Provides continuous security verification preventing accidental leaks of hardcoded keys or unencrypted communication libraries into release builds.<br/>"
        "• <b>Technical Debt Reduction:</b> Enforces uniform naming, deterministic resource cleanup, and complete docstrings across teams.",
        body_style
    ))

    story.append(Paragraph("Question 4: What are the inherent limitations and blind spots of static code analysis tools, and what practices must complement them?", h2_style))
    story.append(Paragraph(
        "Static analysis tools have clear theoretical and practical limitations:<br/>"
        "• <b>Semantic & Domain Blindness:</b> Linters evaluate syntax, not financial logic. Pylint did not flag the 75% monthly interest calculation or granting loans to crypto applicants because both statements were syntactically valid Python.<br/>"
        "• <b>False Positives:</b> Pylint flagged <code>check_eligibility</code> for having 6 parameters (<code>R0913: too-many-arguments</code>), even though all 6 attributes were mandatory for underwriting.<br/>"
        "• <b>Runtime Dynamic Blind Spots:</b> Static analyzers cannot evaluate race conditions, memory consumption under load, external database timeouts, or runtime network errors.<br/>"
        "• <b>Complementary Practices:</b> Static analysis must be coupled with <b>automated unit and integration testing</b> (validating mathematical invariants), <b>Dynamic Application Security Testing (DAST)</b>, and <b>human architectural reviews</b>.",
        body_style
    ))
    story.append(Spacer(1, 14))

    # 7. Final Clean Source Code
    story.append(Paragraph("7. Final Clean Code Listing (loan_calculator.py)", h1_style))
    story.append(Paragraph(
        "The complete, cleaned, and fully verified source code of <code>loan_calculator.py</code> is reproduced below:",
        body_style
    ))

    code_path = os.path.join(PROJECT_ROOT, "loan_calculator.py")
    with open(code_path, "r", encoding="utf-8") as f:
        full_code = f.read()

    # Break code into clean lines
    code_lines = full_code.splitlines()
    formatted_code = "\n".join(f"{i+1:3d} | {line}" for i, line in enumerate(code_lines))
    story.append(Preformatted(formatted_code, code_style))

    # Build the document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Report generated successfully: {filename}")


if __name__ == "__main__":
    build_pdf()
