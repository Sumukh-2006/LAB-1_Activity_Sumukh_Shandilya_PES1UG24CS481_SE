# Lab 5: README

**Student Name:** Sumukh Shandilya  
**SRN:** PES1UG24CS481  
**Course:** Software Engineering (UE23CS351AA) — Lab 5 (Static Code Analysis — Loan Eligibility & EMI Calculator)
**Institution:** PES University, Department of Computer Science & Engineering  

---

## Executive Summary

This repository contains the completed static code analysis laboratory assessment for a financial loan processing script (`loan_calculator.py`). Utilizing **Bandit** (security auditing), **Flake8** (PEP 8 style & formatting), and **Pylint** (code quality & semantic inspection), all defects, vulnerabilities, and domain logic errors were identified, systematically resolved across three git commits, and verified.

### Results & Score Card

| Tool | Target / Domain | Baseline (Before) | Final (After) | Status |
|---|---|---|---|---|
| **Bandit** | Security Vulnerabilities (CWE) | 8 Issues (2 High, 1 Med, 5 Low) | **0 Issues** | 100% Clean |
| **Flake8** | PEP 8 Style, Syntax & Formatting | 22 Warnings / Errors | **0 Warnings** | 100% Clean |
| **Pylint** | Code Quality, Logic, Design Smells | **5.17 / 10.00** | **10.00 / 10.00** | **Perfect 10/10 (+4.83)** |

---

## Repository Structure

```text
.
├── .gitignore                                      # Ignored artifacts (cache, venv, local databases)
├── README.md                                       # Project documentation and lab overview
├── loan_calculator.py                              # Cleaned, fully refactored, verified Python script
├── issues.md                                       # Detailed documentation of all 15 identified issues
├── reflection.md                                   # Comprehensive answers to four reflection questions
├── Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf # Academic PDF report (Sumukh Shandilya - PES1UG24CS481)
├── bandit_report.txt                               # Latest Bandit audit report (0 issues)
├── flake8_report.txt                               # Latest Flake8 linter report (0 warnings)
├── pylint_report.txt                               # Latest Pylint analysis report (10.00/10)
├── reports/                                        # Before-and-after audit reports
│   ├── before/
│   │   ├── bandit_report_before.txt                # Baseline Bandit report (8 issues)
│   │   ├── flake8_report_before.txt                # Baseline Flake8 report (22 violations)
│   │   └── pylint_report_before.txt                # Baseline Pylint report (5.17/10)
│   └── after/
│       ├── bandit_report_after.txt                 # Final Bandit report (clean)
│       ├── flake8_report_after.txt                 # Final Flake8 report (clean)
│       └── pylint_report_after.txt                 # Final Pylint report (10.00/10)
├── docs/                                           # Handout and reference materials
│   └── Lab_5_Static_Code_Analysis_Student_handout.pdf
└── scripts/                                        # Utility scripts
    └── generate_pdf_report.py                      # PDF report generator script (ReportLab)
```

---

## Deliverables Summary

1. **Clean Code:** [`loan_calculator.py`](loan_calculator.py) — Cleaned, documented, and hardened source code rated **10.00/10** on Pylint with backward-compatible aliases and correct financial logic.
2. **Issue Table:** [`issues.md`](issues.md) — Exhaustive issue table detailing rule codes, severity, root causes, affected lines, and remediation techniques.
3. **Reflection:** [`reflection.md`](reflection.md) — Comprehensive discussion on tool differences, vulnerability prioritization, CI/CD integration, and static analysis limitations.
4. **Before & After Reports:** Located in [`reports/`](reports/) and root (`pylint_report.txt`, `bandit_report.txt`, `flake8_report.txt`).
5. **PDF Report:** [`Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf`](Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf) — Minimalist, professional academic report.
6. **Git History:** 3 sequential commits aligned with each tool's remediation phase.

---

## Instructions to Run

### 1. Execute the Program
```bash
python3 loan_calculator.py
```

### 2. Run Static Analysis Tools
```bash
# Security scan
python3 -m bandit -r loan_calculator.py

# PEP 8 style check
python3 -m flake8 loan_calculator.py

# Quality and semantic rating
python3 -m pylint loan_calculator.py
```

### 3. Re-generate Academic PDF Report (Optional)
```bash
python3 scripts/generate_pdf_report.py
```

---

## Git Commit Log (Sequential Deliverables)

- **Commit 1 (`fix`):** `fix(security): resolve Bandit vulnerabilities (insecure ftp, marshal deserialization, hardcoded credentials, and weak PRNG)`
- **Commit 2 (`style`):** `style(pep8): format code according to PEP 8 standards flagged by Flake8`
- **Commit 3 (`refactor`):** `refactor(quality): resolve Pylint issues, mutable defaults, logic bugs, and add documentation`
