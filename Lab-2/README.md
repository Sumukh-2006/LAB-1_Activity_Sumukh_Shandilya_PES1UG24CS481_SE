# Lab-2 README

## Objective
Lab-2 documents how the **Centralized Audit Trail Compliance Engine (Problem Statement #50)** was planned and tracked in Jira using Agile workflows, and how defects were formally reported.

## Work Completed
Based on the three Lab-2 PDFs, this lab produced:

- A **Kanban planning setup** with 5 FRs + 2 NFRs carried from Lab-1.
- A **Scrum planning setup** using the same requirement set, sprint organization, and sprint tracking evidence.
- A **dedicated bug-tracking project** with seven reported defects mapped to the same seven requirements.

The documents repeatedly emphasize requirement traceability (Lab-1 requirements -> stories/tasks/subtasks -> defects).

## Artifacts
### 1) Kanban artifact
- **File:** [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Kanban.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Kanban.pdf)
- **What it contains (verified from the PDF):**
  - Jira Kanban project context with key **ATCK**.
  - Requirement capture for **FR-001..FR-005** and **NFR-001..NFR-002**.
  - Epic/scenario grouping:
    - Audit Log Ingestion & Validation
    - Audit Integrity & Verification
    - Historical Audit Log Search
    - Compliance & Access Control
  - Story -> Task -> Subtask breakdown for all seven requirements.
  - Backlog organization and a traceability matrix (requirements to Jira hierarchy, including ATCK-12..ATCK-18 references).

### 2) Scrum artifact
- **File:** [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Scrum.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Scrum.pdf)
- **What it contains (verified from the PDF):**
  - Scrum setup using **ATCK Scrum Board** and **ATCK Sprint 1**.
  - Sprint configuration fields (name, goal, sprint items, sprint dates in Jira).
  - Workflow mapping for **To Do / In Progress / Done**.
  - Reuse of the same seven requirement stories with matching task/subtask chain.
  - Scrum-focused evidence: backlog -> sprint -> active sprint, burndown discussion, reflection responses, and requirement-to-sprint traceability.

### 3) Bug-report artifact
- **File:** [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Bug Report.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Bug%20Report.pdf)
- **What it contains (verified from the PDF):**
  - Separate Jira bug-tracking project for BPS#50.
  - Seven logged defects (**BPS50-1..BPS50-7**) mapped directly to FR-001..FR-005 and NFR-001..NFR-002.
  - Example defect themes: PII masking failure, SHA-256 hash mismatch, incomplete historical search, invalid export signature, malformed JSON acceptance, performance target breach, RBAC failure.
  - Explanation that issues remained in **To Do** because the assignment evidence was bug reporting (not bug fixing).

## Project Relevance
Lab-2 provides process and quality-management evidence around the same scope defined in Lab-1:

- **Kanban** shows continuous work organization and requirement decomposition.
- **Scrum** shows sprint-based planning/execution framing for the same requirements.
- **Bug report** shows how expected system behavior is verified through defect tracking and requirement-linked bug records.

Together, these artifacts demonstrate that the centralized audit-trail project was not only specified, but also organized for iterative delivery and defect accountability.

## File List (Lab-2)
- [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Kanban.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Kanban.pdf)
- [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Scrum.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Scrum.pdf)
- [`/Lab-2/Sumukh Shandilya_PES1UG24CS481_Bug Report.pdf`](/Lab-2/Sumukh%20Shandilya_PES1UG24CS481_Bug%20Report.pdf)

## Summary
Lab-2 captures the Agile execution view of Problem Statement #50: requirement-driven planning (Kanban/Scrum), structured work decomposition, sprint framing, and defect reporting with direct traceability to the centralized audit trail system requirements.
