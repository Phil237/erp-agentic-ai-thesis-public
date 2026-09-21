# SLR Study-Level Dataset Schema v0.1

**Status:** Draft for supervisor review  
**Purpose:** Define the study-level analytical dataset before main screening.

## 1. Record identity and provenance

- Record ID
- Study ID
- Report ID
- DOI / persistent identifier
- Title
- Authors
- Year
- Journal/conference
- Publication type
- Search source
- Search stream
- Search subquery
- Citation-chain origin
- Full-text location

## 2. Eligibility and screening

- Title/abstract decision
- Title/abstract exclusion reason
- Full-text decision
- Full-text exclusion reason
- Eligibility notes
- Duplicate/companion-study relationship

## 3. Study characteristics

- Study design
- Empirical / conceptual / review status
- Research objective
- Research setting
- Geography
- Industry
- Organisation size/context where reported
- Sample/data source where applicable
- Unit of analysis
- Study limitations

## 4. ERP and process context

- ERP system/context
- ERP role in the process
- ERP deployment context where reported
- Business process/domain
- Process stage/activity
- Process-agility construct/term used by authors
- Author definition/operationalisation
- Agility dimensions
- Process-level outcome/indicator
- Distinction from organisational agility

## 5. Technological capability

- Capability name
- Technology/architecture
- Functional or architectural role
- ERP touchpoint
- Integration/interoperability role
- Automation/orchestration role
- FaaS/serverless relevance
- Agentic AI relevance
- Other capability emerging from evidence

## 6. Organisational/environmental/relational conditions

- Organisational conditions
- Environmental conditions
- Relational mechanisms
- Governance
- Human–technology interaction where relevant
- Adoption/implementation conditions
- Readiness/competence
- Boundary conditions/moderators

## 7. Evidence and relationship coding

- Evidence type
- Evidence location/page/section
- Reported relationship
- Evidence direction:
  - enabling
  - constraining
  - conditional
  - mixed
  - neutral/unclear
  - unsupported
- Evidence basis
- Causal language used by authors
- Researcher interpretation, kept separate from author claim

## 8. RQ mapping

- RQ1 contribution
- RQ2 contribution
- RQ3 contribution
- Cross-RQ relevance
- Candidate synthesis category
- Candidate framework element

## 9. Quality/appraisal

- Appraisal instrument/category
- Criterion-level appraisal
- Appraisal comments
- Methodological limitations
- Sensitivity-analysis relevance

## 10. Traceability

Every substantive extraction should retain:

**study/report → exact evidence location → coded concept → RQ → synthesis category**

The dataset should support reconstruction of major findings claims without relying on memory or undocumented interpretation.

## 11. Dataset-status rule

This schema defines the structure only. No included-study dataset is created until the supervisor clears the protocol/search strategy and formal screening begins.
