# Lab-3 README

## Objective
Lab-3 documents the **architecture and component-level design rationale** for the Centralized Audit Trail Compliance Engine.

## Work Completed
Based on the Lab-3 PDF and diagram asset, this lab produced:

- A written **architecture justification** selecting a microservices approach.
- A **component diagram** showing subsystems, key services/components, and interface labels.

These are design/justification artifacts (not implementation code).

## Artifacts
### 1) Architecture justification
- **File:** [`/Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf`](/Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf)
- **What it contains (verified from the PDF):**
  - Architecture choice: **Microservices Architecture**.
  - Stated reasons: independent scalability, fault isolation, and independent deployment.
  - Security argument: a dedicated **PII Masking & Compliance Service** as a sensitive-data boundary.
  - Performance argument: independently scaling high-load paths (especially ingestion/compliance) without scaling all services.
  - A component/interface responsibility table covering:
    - Log Ingestion Service
    - Audit Event Manager
    - PII Masking & Compliance Service
    - Audit Log Repository
    - Audit Export Service
    - plus interface names such as Event Ingestion API, Event Management API, Compliance Processing API, Audit Data Storage, and Export Request API.

### 2) Component diagram
- **File:** [`/Lab-3/Lab_3_Component_Diagram.drawio.png`](/Lab-3/Lab_3_Component_Diagram.drawio.png)
- **What it contains (verified from diagram labels/embedded draw.io data):**
  - Three subsystem boundaries:
    - `<<subsystem>> Audit Event Ingestion`
    - `<<subsystem>> Compliance Processing`
    - `<<subsystem>> Audit Storage and Export`
  - Internal components including:
    - `:Log Ingestion Service`
    - `:Audit Event Manager`
    - `:PII Masking & Compliance Service`
    - `:Audit Export Service`
    - `:Audit Log Repository`
  - Labeled interfaces/interactions in the drawing such as:
    - Event Ingestion API
    - Event Management API
    - Compliance Processing API
    - Validation API
    - Export Request API
    - Audit Data Storage
    - Submit Audit Event (diagram text appears as "Sumit Audit Event")
  - External context labels on the left (e.g., **Enterprise Systems**, **Audit Event Source**) and export/storage-side labels on the right.

## Project Relevance
Lab-3 connects earlier requirements (Lab-1) and process planning (Lab-2) to a concrete architecture proposal:

- clarifies how responsibilities are partitioned,
- identifies compliance/security boundaries around PII handling,
- and provides component-level interfaces that can guide later implementation and integration.

## File List (Lab-3)
- [`/Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf`](/Lab-3/Centralized_Audit_Trail_Architecture_Justification.pdf)
- [`/Lab-3/Lab_3_Component_Diagram.drawio.png`](/Lab-3/Lab_3_Component_Diagram.drawio.png)

## Summary
Lab-3 delivers architecture-level evidence for the centralized audit-trail project: a microservices justification and a component model with explicit subsystem boundaries and interfaces. The folder contents support design decisions rather than claiming completed software implementation.
