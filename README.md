# Centralized Audit Trail Compliance Engine

**Student:** Sumukh Shandilya  
**SRN:** PES1UG24CS481  
**Course:** Software Engineering  
**Problem Statement:** #50 — Centralized Audit Trail Compliance Engine for Developer Tools and IT Operations

## Problem Statement

Modern organizations use many developer tools and IT operations systems, such as source-code platforms, deployment systems, issue trackers, cloud services, and infrastructure tools. Each system generates its own event logs, often in a different format and location. This makes it difficult for an organization to maintain a complete, consistent, and trustworthy audit history.

The proposed **Centralized Audit Trail Compliance Engine** addresses this problem by providing a secure platform that collects enterprise event logs from multiple sources and maintains them in one centralized audit trail. The system is intended to help organizations monitor activity, investigate incidents, support compliance audits, and preserve reliable evidence of important operations.

A major requirement is the protection of sensitive information. Incoming logs may contain personally identifiable information (PII) or other confidential values, so the engine must identify and mask sensitive data before it is stored or made available for review. The system must also support controlled access to audit records, reliable event ingestion, searchable historical records, and compliance-oriented reporting.

In short, the project focuses on building an audit platform that is:

- **Centralized:** gathers events from multiple developer and IT operations tools.
- **Secure:** protects audit data and masks sensitive PII.
- **Traceable:** preserves who performed an action, what happened, and when it happened.
- **Searchable:** enables authorized users to investigate historical activity.
- **Compliance-oriented:** provides dependable records and documentation for audits.

## Repository Contents

This repository contains the submissions for Software Engineering laboratory exercises (Lab-1 through Lab-7). Each lab develops a different aspect of software engineering, progressing from requirements engineering and agile project planning to system architecture, AI-assisted implementation, static code analysis & verification, dynamic test coverage analysis (code & branch coverage), and automated fuzz testing & property-based resilience verification.

```text
.
├── Lab-1/
│   ├── 50_SE_Lab1_SE_Problem_Statements.pdf
│   ├── Lab1_Problem50_Deliverables.pdf
│   ├── README.md
│   └── uml_diagram.png
├── Lab-2/
│   ├── README.md
│   ├── Sumukh Shandilya_PES1UG24CS481_Bug Report.pdf
│   ├── Sumukh Shandilya_PES1UG24CS481_Kanban.pdf
│   └── Sumukh Shandilya_PES1UG24CS481_Scrum.pdf
├── Lab-3/
│   ├── Centralized_Audit_Trail_Architecture_Justification.pdf
│   ├── Lab_3_Component_Diagram.drawio.png
│   └── README.md
├── Lab-4/
│   ├── 50_traffic-escape/
│   │   ├── game/
│   │   │   ├── __init__.py
│   │   │   ├── game_engine.py
│   │   │   ├── highscores.py
│   │   │   ├── log.py
│   │   │   ├── player.py
│   │   │   └── traffic.py
│   │   ├── .gitignore
│   │   ├── highscores.json
│   │   ├── main.py
│   │   └── requirements.txt
│   ├── AFTER.mov
│   ├── BEFORE.mov
│   ├── CHAT_HISTORY.md
│   ├── Lab_4_VibeCoding_Student_handout.pdf
│   └── README.md
├── Lab-5/
│   ├── docs/
│   │   └── Lab_5_Static_Code_Analysis_Student_handout.pdf
│   ├── reports/
│   │   ├── after/
│   │   │   ├── bandit_report_after.txt
│   │   │   ├── flake8_report_after.txt
│   │   │   └── pylint_report_after.txt
│   │   └── before/
│   │       ├── bandit_report_before.txt
│   │       ├── flake8_report_before.txt
│   │       └── pylint_report_before.txt
│   ├── bandit_report.txt
│   ├── flake8_report.txt
│   ├── issues.md
│   ├── Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf
│   ├── loan_calculator.py
│   ├── pylint_report.txt
│   ├── README.md
│   └── reflection.md
├── Lab-6/
│   ├── docs/
│   │   ├── Lab_6_Code&BranchCoverage_Student_Handout.docx (1).pdf
│   │   └── Lab6_Code_Branch_Coverage_Report_PES1UG24CS481.pdf
│   ├── LAB6/
│   │   ├── screenshots/
│   │   │   ├── branch_coverage.png
│   │   │   ├── code_coverage.png
│   │   │   └── initial_coverage.png
│   │   ├── BranchCoverageTest_income_tax.py
│   │   ├── BranchCoverageTest_income_tax_application.py
│   │   ├── CodeCoverageTest_income_tax.py
│   │   ├── CodeCoverageTest_income_tax_application.py
│   │   ├── income_tax.py
│   │   ├── Lab6_Code_Branch_Coverage_Report_PES1UG24CS481.pdf
│   │   ├── README.md
│   │   └── test_income_tax.py
│   └── README.md
└── Lab-7/
    ├── screenshots/
    │   ├── ss1_buggy_processor_run.png
    │   ├── ss2_pytest_failing_buggy.png
    │   ├── ss3_fixed_processor_run.png
    │   └── ss4_hypothesis_passing_fixed.png
    ├── income_tax_parser.py
    ├── Lab_7_FuzzTesting_Student_Handout.pdf
    ├── PES1UG24CS481_Sumukh_Shandilya_LAB7.pdf
    ├── README.md
    └── test_income_tax_parser.py
```

## Lab-1 — Requirements Engineering and UML Use-Case Modelling

The `Lab-1` folder establishes the requirements and expected behavior of the Centralized Audit Trail Compliance Engine.

### Files

- **`50_SE_Lab1_SE_Problem_Statements.pdf`**  
  The source document containing the Software Engineering lab problem statements, including Problem Statement #50 assigned for this project.

- **`Lab1_Problem50_Deliverables.pdf`**  
  The main Lab-1 submission. It documents the system requirements, acceptance criteria, requirement-quality checks, actors, use cases, UML relationships, the use-case diagram, and the detailed flow for the core audit-log ingestion use case (`UC-01`).

- **`uml_diagram.png`**  
  A high-resolution image export of the UML use-case diagram included in the Lab-1 submission. It represents the system boundary, external actors, core use cases, and the relationships between those use cases.

- **`README.md`**  
  A folder-level explanation of the Lab-1 work and its deliverables.

### Main focus

Lab-1 answers the question: **What must the system do, and how do users and external systems interact with it?** It defines functional and non-functional requirements, measurable acceptance criteria, and the main success and alternate flows for audit-event ingestion.

## Lab-2 — Agile Planning, Scrum, Kanban, and Bug Reporting

The `Lab-2` folder contains the project-management and quality-assurance artefacts for developing the audit-trail system using Agile practices.

### Files

- **`Sumukh Shandilya_PES1UG24CS481_Scrum.pdf`**  
  The Scrum artefact for the project. It records the work from a Scrum perspective, including the planned development work and the organization of the project into Agile activities.

- **`Sumukh Shandilya_PES1UG24CS481_Kanban.pdf`**  
  The Kanban artefact for visualizing and managing the flow of project work through stages such as pending, in progress, review, and completed.

- **`Sumukh Shandilya_PES1UG24CS481_Bug Report.pdf`**  
  The bug-reporting artefact. It demonstrates how defects or issues related to the system are documented so that they can be reproduced, prioritized, assigned, and resolved systematically.

- **`README.md`**  
  A folder-level explanation of the Lab-2 work and Agile artifacts.

### Main focus

Lab-2 answers the question: **How should the work be organized, tracked, and improved while the system is being developed?** The Scrum and Kanban documents describe complementary Agile planning approaches, while the bug report demonstrates a structured process for recording software defects.

## Lab-3 — Software Architecture and Component Design

The `Lab-3` folder moves from requirements and project planning to the high-level technical structure of the system.

### Files

- **`Centralized_Audit_Trail_Architecture_Justification.pdf`**  
  The architecture justification for the Centralized Audit Trail Compliance Engine. It explains the architectural decisions made for the system and the reasons those decisions are appropriate for centralized event collection, secure audit storage, PII protection, compliance, and operational analysis.

- **`Lab_3_Component_Diagram.drawio.png`**  
  The component diagram for the proposed architecture. It provides a visual view of the major software components and their relationships, showing how the system can be divided into manageable modules.

- **`README.md`**  
  A folder-level explanation of the Lab-3 architecture justification and component model.

### Main focus

Lab-3 answers the question: **How should the system be structured internally so that it can meet the requirements?** The architecture work translates the earlier requirements into components, responsibilities, interfaces, and communication paths for the audit-trail platform.

## Lab-4 — AI-Assisted VibeCoding (Frogger Game: Traffic Escape)

The `Lab-4` folder contains the AI-assisted pair programming ("VibeCoding") implementation and audit report for fixing and enhancing an arcade game codebase (`50_traffic-escape`).

### Files & Components

- **`50_traffic-escape/`**  
  The complete Pygame project codebase containing bug fixes and the implementation of all four required features:
  - **`game/game_engine.py`**: Core game loop, collision handling, rendering, dynamic day/night lighting cycle, and HUD.
  - **`game/player.py`**: Player movement mechanics, lane-centering physics, screen boundary clamping, and 3-life management with invulnerability states.
  - **`game/traffic.py`**: Multi-lane vehicle generation with speed and directional attributes, excluding safe zones.
  - **`game/log.py`**: Moving timber log / raft mechanics enabling safe passage through the river canal.
  - **`game/highscores.py`**: Persistent top 5 high score manager reading from and writing to `highscores.json`.
  - **`main.py`**: Game entry point and window initialization.
  - **`requirements.txt`**: Project dependencies (`pygame`).

- **`Lab_4_VibeCoding_Student_handout.pdf`**  
  The official laboratory handout describing the objective, methodology, iterative AI prompting workflow, and assignment deliverables.

- **`BEFORE.mov`**  
  Screen recording documenting the initial broken state of the starter code (severe lane misalignment, control freezing on lane hops, unbounded off-screen movement, and instant termination on hit).

- **`AFTER.mov`**  
  Screen recording demonstrating the fully repaired and feature-complete game (3-lives system with camera shake, safe river raft hopping, top 5 high score leaderboard, and 30s day/night headlights cycle).

- **`CHAT_HISTORY.md`**  
  The full AI pair-programming chat transcript detailing all user prompts, model responses, and iterations used during the vibe coding session.

- **`README.md`**  
  The detailed Lab-4 report providing an in-depth root cause analysis of original bugs, folder structure, feature architecture specifications, control schemes, headless validation tests, and local run instructions.

### Main focus

Lab-4 answers the question: **How can modern AI-assisted engineering ("VibeCoding") be leveraged to rapidly diagnose architectural flaws, resolve critical bugs, and implement complex gameplay mechanics in under 3–4 prompting iterations?**

## Lab-5 — Static Code Analysis, Security Auditing, and Verification (Loan Calculator)

The `Lab-5` folder contains the static code analysis, security hardening, PEP 8 compliance, and semantic verification assessment for a financial loan processing application (`loan_calculator.py`).

### Files & Components

- **`loan_calculator.py`**  
  The refactored, fully cleaned, and hardened Python script. It achieves a perfect **10.00/10** score on Pylint, resolves mutable default arguments, corrects domain calculation logic (monthly rate exponentiation vs. division), eliminates security flaws, and preserves backward-compatible function aliases.

- **`issues.md`**  
  An exhaustive issue breakdown documenting all 15 static analysis defects identified across Bandit, Flake8, and Pylint. Each entry includes tool identification, rule codes (e.g., B301, B304, E501, W0102), severity, root causes, line numbers, and concrete remediation steps.

- **`reflection.md`**  
  A detailed analytical paper addressing key software quality engineering questions: tool specializations and trade-offs, security vulnerability triage and prioritization, automated CI/CD pipeline integration, and fundamental theoretical limitations of static analysis (halting problem, false positives/negatives).

- **`Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf`**  
  The official academic laboratory report submitted for evaluation. It provides the executive summary, methodology, tool comparison matrix, before/after scorecards, and git commit history.

- **`bandit_report.txt`**  
  Final Bandit security audit report confirming **0 issues** across all severity levels (High/Medium/Low).

- **`flake8_report.txt`**  
  Final Flake8 linter report verifying clean PEP 8 compliance with **0 warnings or errors**.

- **`pylint_report.txt`**  
  Final Pylint code quality report confirming an unblemished **10.00 / 10.00** rating (+4.83 improvement over baseline).

- **`reports/`**  
  Directory containing baseline and post-remediation audit logs:
  - `reports/before/`: Baseline reports documenting 8 Bandit vulnerabilities, 22 Flake8 violations, and a 5.17/10 Pylint score.
  - `reports/after/`: Clean verification logs corresponding to each phase.


- **`docs/Lab_5_Static_Code_Analysis_Student_handout.pdf`**  
  The official laboratory handout detailing the problem statement, tools, constraints, and deliverable specifications.

- **`README.md`**  
  The folder-level documentation providing an executive summary, scorecard table, run instructions, and commit log.

### Main focus

Lab-5 answers the question: **How can automated static analysis tools (Bandit for security, Flake8 for style, and Pylint for code quality) be integrated into the engineering lifecycle to detect vulnerabilities, eliminate technical debt, enforce compliance, and verify software reliability without running code?**

## Lab-6 — Code and Branch Coverage Analysis (Income Tax Module)

The `Lab-6` folder contains the dynamic testing, statement (line) coverage measurement, and exhaustive branch coverage analysis for an Indian income tax calculation module (`income_tax.py`) using `coverage.py` and `pytest`.

### Files & Components

- **`LAB6/income_tax.py`**  
  The core business logic under test, implementing `taxable_income` (handling standard deductions and old-regime investment caps), `tax_due` (multi-tier age slabs: general citizen, senior citizen, super senior citizen), and `refund_status` (surplus refund, late filing deficit penalty, and settled states).

- **`LAB6/CodeCoverageTest_income_tax.py` (and alias `CodeCoverageTest_income_tax_application.py`)**  
  The dedicated statement coverage test suite containing 12 unit tests. It achieves **95% statement (line) coverage** (37/39 statements), fulfilling the $\ge 90\%$ requirement while intentionally leaving edge branches unexercised to empirically prove the limitations of pure line coverage.

- **`LAB6/BranchCoverageTest_income_tax.py` (and alias `BranchCoverageTest_income_tax_application.py`)**  
  The complete branch coverage test suite containing 30 comprehensive unit tests. It achieves **100% statement coverage (39/39 statements)** and **100% branch coverage (28/28 branches, 0 missing)**, systematically evaluating every conditional branch to both `True` and `False` alongside thorough Boundary Value Analysis (BVA).

- **`LAB6/test_income_tax.py`**  
  The consolidated test suite configured for standard `pytest -v` execution, verifying that all 30 tests pass.

- **`LAB6/screenshots/`**  
  Verification screenshots rendered matching macOS Terminal default ("Basic" white profile, Menlo monospace font, traffic light controls):
  - `initial_coverage.png`: Starter baseline execution documenting 38% line coverage and 33% branch coverage.
  - `code_coverage.png`: Code coverage milestone documenting 95% line coverage (37/39 statements).
  - `branch_coverage.png`: Branch coverage milestone documenting 100% statement and 100% branch coverage.

- **`Lab6_Code_Branch_Coverage_Report_PES1UG24CS481.pdf`**  
  Formal 5-page academic laboratory report conforming strictly to PES University guidelines (monochrome styling, NumberedCanvas running headers/footers, BVA matrices, decision tables, terminal artifacts, and signature block).

- **`scripts/`**  
  Automation and reproducibility utilities:
  - `generate_pdf_report.py`: Programmatic ReportLab script generating the official academic PDF.
  - `generate_terminal_screenshots.py`: Pillow-based renderer producing authentic macOS Terminal capture figures.

- **`docs/Lab_6_Code&BranchCoverage_Student_Handout.docx (1).pdf`**  
  The official laboratory assignment handout specifying the problem description, requirements, and 10-mark evaluation rubric.

- **`README.md` & `LAB6/README.md`**  
  Folder-level documentation including an executive summary scorecard, system architecture flowchart, theoretical differentiation of coverage metrics, full 28-branch decision matrix, BVA table, and step-by-step reproduction guide.

### Main focus

Lab-6 answers the question: **How can dynamic test analysis tools (`pytest` and `coverage`) be utilized to expose the "false sense of security" inherent to statement coverage alone, and how do we design rigorous test suites using Boundary Value Analysis and Equivalence Partitioning to achieve 100% branch coverage across all execution paths?**

## Lab-7 — Automated Fuzz Testing & Property-Based Verification (Income Tax Parser)

The `Lab-7` folder contains property-based fuzz testing, input validation vulnerability analysis, and defensive programming hardening for an income tax parsing module (`income_tax_parser.py`) using **Hypothesis** and **pytest**.

### Files & Components

- **`income_tax_parser.py`**  
  The core input parsing module implementing:
  - `clean_pan(pan)`: PAN string formatting, whitespace removal, and uppercase conversion.
  - `parse_amount(text)`: Extraction of integer rupee amounts from formatted strings (`Rs. 12,50,000`).
  - `parse_tax_slab(line)`: Delimited tokenization of tax slabs formatted as `LOW-HIGH:RATE`.  
  Hardened through defensive programming with type guards (`isinstance`), safe defaults, delimiter validation, and scoped `try...except` exception containment to prevent uncaught runtime crashes from untrusted inputs while preserving full compatibility with valid inputs.

- **`test_income_tax_parser.py`**  
  The property-based fuzz testing suite built with Hypothesis (`@given(st.text() | st.none())`). Exercises all parser functions against hundreds of randomly generated Unicode text strings, control characters, empty strings, and null inputs to systematically expose uncaught exceptions and verify contract invariance.

- **`screenshots/`**  
  High-fidelity terminal captures styled to match native macOS Terminal.app ("Basic" white profile, Menlo monospace typography, window controls):
  - `ss1_buggy_processor_run.png`: Baseline execution of the unhardened parser on canonical happy-path inputs.
  - `ss2_pytest_failing_buggy.png`: Hypothesis fuzz test run failing (`FFF`), exposing `AttributeError` (calling methods on `None`) and `ValueError` (empty string integer parsing and invalid tuple unpacking) alongside minimal shrunk counterexamples (`s=None`, `s=''`, `s='-:'`, `s=':'`).
  - `ss3_fixed_processor_run.png`: Execution of the defensively hardened parser showing identical functional behavior on valid inputs.
  - `ss4_hypothesis_passing_fixed.png`: Hypothesis fuzz test suite passing cleanly across all generated pseudo-random cases on the hardened module.

- **`PES1UG24CS481_Sumukh_Shandilya_LAB7.pdf`**  
  Academic laboratory report documenting the fuzzing methodology, vulnerability taxonomy (CWE-476, CWE-704, CWE-20), test execution evidence, and formal answers to the reflection questions.

- **`Lab_7_FuzzTesting_Student_Handout.pdf`**  
  Official laboratory assignment handout detailing the problem statement, objectives, and evaluation rubric.

- **`README.md`**  
  Folder-level documentation featuring an executive summary scorecard, screenshot walkthrough, detailed bug triage and defensive remediation, in-depth reflection answers (fuzzing vs. traditional testing, mechanics of Hypothesis shrinking, defensive programming & production security implications), and reproduction instructions.

### Main focus

Lab-7 answers the question: **How can property-based fuzz testing (using Hypothesis) expose latent edge cases, null dereferences, and input parsing vulnerabilities that escape traditional unit testing, and how does automated counterexample shrinking accelerate root-cause diagnosis and defensive software hardening?**

## Overall Progression

The seven labs form an end-to-end software engineering progression:

1. **Lab-1 — Requirements:** identifies the problem, stakeholders, system behavior, and acceptance criteria.
2. **Lab-2 — Agile process:** shows how development work and defects can be planned, tracked, and managed using Scrum and Kanban.
3. **Lab-3 — Architecture:** maps the requirements to a component-level software design and justifies the architectural choices.
4. **Lab-4 — AI-Assisted Implementation:** applies modern AI pair-programming and vibe coding to diagnose, debug, and implement functional software systems with automated validation and iterative refinement.
5. **Lab-5 — Static Analysis & Quality Hardening:** applies automated security scanning (Bandit), PEP 8 style enforcement (Flake8), and semantic code inspection (Pylint) to eliminate vulnerabilities, code smells, and logic flaws for production-grade reliability without code execution.
6. **Lab-6 — Dynamic Test Coverage & Branch Verification:** measures and maximizes statement and branch coverage using `coverage` and `pytest`, demonstrating the critical distinction between line and branch coverage and achieving 100% branch coverage with boundary value analysis.
7. **Lab-7 — Fuzz Testing & Property-Based Hardening:** applies property-based fuzz testing (Hypothesis) across arbitrary input spaces (`st.text() | st.none()`) to uncover uncaught crashes, leverage automated counterexample shrinking, and implement defensive fail-safe patterns against untrusted inputs.

Together, the artefacts describe software engineering across the entire lifecycle: **what the system must do, how development is organized, how architecture is structured, how implementation and debugging are accelerated through AI-assisted workflows, how software is statically audited and hardened without execution, how dynamic test suites guarantee complete branch coverage, and how fuzz testing discovers edge-case vulnerabilities and drives robust defensive programming**.

## How to Review the Repository

1. Start with `Lab-1/Lab1_Problem50_Deliverables.pdf` to understand the requirements and use cases.
2. Review the Scrum, Kanban, and bug-report documents in `Lab-2/` to understand the development and quality process.
3. Examine `Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf` and `Lab-3/Lab_3_Component_Diagram.drawio.png` to understand the proposed architecture.
4. Review `Lab-4/README.md` alongside `Lab-4/BEFORE.mov` and `Lab-4/AFTER.mov` to inspect the AI-assisted debugging and feature implementation, and inspect the runnable Pygame game in `Lab-4/50_traffic-escape/`.
5. Examine `Lab-5/README.md` and `Lab-5/Lab5_Static_Code_Analysis_Report_PES1UG24CS481.pdf` to inspect the static code analysis scorecard (0 Bandit issues, 0 Flake8 violations, 10.00/10 Pylint score), alongside `Lab-5/loan_calculator.py`, `Lab-5/issues.md`, and `Lab-5/reflection.md`.
6. Examine `Lab-6/README.md` and `Lab-6/Lab6_Code_Branch_Coverage_Report_PES1UG24CS481.pdf` to review the dynamic test coverage scorecard (38% baseline → 95% line coverage → 100% branch coverage), test suites (`CodeCoverageTest_income_tax.py` and `BranchCoverageTest_income_tax.py`), and macOS terminal screenshots in `Lab-6/LAB6/screenshots/`.
7. Examine `Lab-7/README.md` and `Lab-7/PES1UG24CS481_Sumukh_Shandilya_LAB7.pdf` to review the property-based fuzz testing evaluation with Hypothesis, terminal screenshots in `Lab-7/screenshots/`, hardened parser implementation in `Lab-7/income_tax_parser.py`, and test suite in `Lab-7/test_income_tax_parser.py`.
8. Use the folder-level `README.md` files in each `Lab-*/` directory for focused explanations of each respective submission.

## Author

**Sumukh Shandilya**  
**PES1UG24CS481**
