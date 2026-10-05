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

This repository contains the submissions for the first three Software Engineering laboratory exercises. Each lab develops a different part of the system design, progressing from requirements analysis to process planning and software architecture.

```text
.
├── Lab-1/
│   ├── 50_SE_Lab1_SE_Problem_Statements.pdf
│   ├── Lab1_Problem50_Deliverables.pdf
│   ├── README.md
│   └── uml_diagram.png
├── Lab-2/
│   ├── Sumukh Shandilya_PES1UG24CS481_Bug Report.pdf
│   ├── Sumukh Shandilya_PES1UG24CS481_Kanban.pdf
│   └── Sumukh Shandilya_PES1UG24CS481_Scrum.pdf
│   ├── README.md
└── Lab-3/
    ├── Centralized_Audit_Trail_Architecture_Justification.pdf
    └── Lab_3_Component_Diagram.drawio.png
    ├── README.md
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

### Main focus

Lab-2 answers the question: **How should the work be organized, tracked, and improved while the system is being developed?** The Scrum and Kanban documents describe complementary Agile planning approaches, while the bug report demonstrates a structured process for recording software defects.

## Lab-3 — Software Architecture and Component Design

The `Lab-3` folder moves from requirements and project planning to the high-level technical structure of the system.

### Files

- **`Centralized_Audit_Trail_Architecture_Justification.pdf`**  
  The architecture justification for the Centralized Audit Trail Compliance Engine. It explains the architectural decisions made for the system and the reasons those decisions are appropriate for centralized event collection, secure audit storage, PII protection, compliance, and operational analysis.

- **`Lab_3_Component_Diagram.drawio.png`**  
  The component diagram for the proposed architecture. It provides a visual view of the major software components and their relationships, showing how the system can be divided into manageable modules.

### Main focus

Lab-3 answers the question: **How should the system be structured internally so that it can meet the requirements?** The architecture work translates the earlier requirements into components, responsibilities, interfaces, and communication paths for the audit-trail platform.

## Overall Progression

The three labs form a design progression:

1. **Lab-1 — Requirements:** identifies the problem, stakeholders, system behavior, and acceptance criteria.
2. **Lab-2 — Agile process:** shows how development work and defects can be planned, tracked, and managed.
3. **Lab-3 — Architecture:** maps the requirements to a component-level software design and justifies the architectural choices.

Together, the artefacts describe the Centralized Audit Trail Compliance Engine from three complementary perspectives: **what the system must do, how the work is managed, and how the system is organized technically**.

## How to Review the Repository

1. Start with `Lab-1/Lab1_Problem50_Deliverables.pdf` to understand the requirements and use cases.
2. Review the Scrum, Kanban, and bug-report documents in `Lab-2/` to understand the development and quality process.
3. Finish with `Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf` and `Lab-3/Lab_3_Component_Diagram.drawio.png` to understand the proposed architecture.
4. Use the folder-level `Lab-1/README.md` for a focused explanation of the requirements-engineering submission.

## Author

**Sumukh Shandilya**  
**PES1UG24CS481**
