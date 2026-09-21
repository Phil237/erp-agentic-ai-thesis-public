# ScienceDirect S2–S5 Pilot Plan — 2026-09-21

**Status:** Pilot execution in progress  
**Database:** ScienceDirect  
**Interface:** Main ScienceDirect search / Advanced Search  
**Purpose:** Pilot the capability (S2), FaaS/serverless (S3), Agentic AI (S4), and mechanism/context (S5) streams before freezing the operational search strings.

## User action required

Run the **13 pilot queries below** in ScienceDirect.

For every query:

1. Use the **Title, Abstract or Keywords** field (or the equivalent field exposed by the interface).
2. Apply the **2020–2026** publication-year filter.
3. Do not add subject-area, language or document-type filters for this pilot.
4. Record the exact result count.
5. Inspect the first ~10–20 results for relevance/noise.
6. Note any obvious false-positive category.
7. If a query returns zero/fewer than ~5 results, do not immediately change it; record that result and continue.
8. Send the counts/screenshots back for analysis. Do not start screening the records.

The queries deliberately use only 5 Boolean operators each, staying below the ScienceDirect Advanced Search limit of 8 documented by Elsevier.

---

# S2 — Technological capability / RQ2

### SD-S2a — Capability

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("technological capability" OR "IT capability")

### SD-S2b — Integration/interoperability

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (integration OR interoperability)

### SD-S2c — Automation/orchestration

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (automation OR orchestration)

**Purpose:** Determine whether explicit capability language, integration/interoperability, and automation/orchestration contribute relevant records beyond S1.

**Decision after pilot:** If these queries are highly redundant with S1 or overwhelmingly noisy, the broad S2 capability block should be narrowed rather than expanded.

---

# S3 — FaaS/serverless / RQ2

### SD-S3a — Direct FaaS/serverless + agility

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("function as a service" OR serverless)

### SD-S3b — Serverless terminology

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("serverless computing" OR "cloud function*")

### SD-S3c — Enterprise-process sensitivity

    ("enterprise resource planning" OR ERP)
    AND (workflow* OR "business process*")
    AND ("function as a service" OR serverless)

**Interpretation rule:** S3c is a sensitivity search. It deliberately relaxes the explicit agility block to avoid missing FaaS studies that discuss workflow/process adaptability without using the agility vocabulary.

Do not include S3c records automatically. They must demonstrate meaningful relevance to ERP-enabled process agility during screening.

---

# S4 — Agentic AI / RQ2

### SD-S4a — Direct Agentic AI + agility

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("agentic AI" OR "agentic artificial intelligence")

### SD-S4b — AI-agent terminology

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("AI agent*" OR "autonomous AI")

### SD-S4c — Enterprise-process sensitivity

    ("enterprise resource planning" OR ERP)
    AND (workflow* OR "business process*")
    AND ("agentic AI" OR "AI agent*")

**Interpretation rule:** S4c is a sensitivity search because emerging Agentic AI literature may describe workflow autonomy/orchestration without using the phrase "process agility."

Do not treat historical "intelligent agent" literature as Agentic AI merely because it matches a search term. Its conceptual relevance must be assessed during screening.

---

# S5 — Organisational/environmental/relational mechanisms / RQ3

### SD-S5a — Implementation/adoption

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (implementation OR adoption)

### SD-S5b — Readiness/governance

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (readiness OR governance)

### SD-S5c — Coordination/competence

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (coordination OR competence)

### SD-S5d — Institutional/regulatory context

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (institution* OR regulation)

**Decision after pilot:** S5 is intentionally sampled by mechanism categories rather than executing every dictionary term immediately. If one category produces distinctive relevant literature, its related terms can be expanded in a second pilot. If a category is redundant/noisy, it can be deprioritised.

---

# Recording sheet

| ID | Query | 2020–2026 count | First ~10–20 results: relevance/noise | Notes |
|---|---|---:|---|---|
| SD-S2a | Capability | **50** | Preliminary visual inspection: mixed; direct ERP/IT-capability items appear, but broader dynamic-capability/IT-governance literature is also present. | First visible records include an ERP bibliometric framework, IT governance/IT capability, and IT-enabled dynamic capabilities. |
| SD-S2b | Integration/interoperability | **54** | Preliminary visual inspection: mixed; direct ERP/integration material appears, alongside broader ERP adoption and IT-capability records. | First visible records include an ERP bibliometric framework, ERP adoption, and IT governance/IT capability. |
| SD-S2c | Automation/orchestration | **42** | Preliminary visual inspection: mixed/noisy; ERP/process material is present, but orchestration also retrieves broader non-ERP organisational studies. | First visible records include an ERP bibliometric framework, ERP adoption, and an entrepreneurial-orchestration study. |
| SD-S3a | FaaS/serverless + agility | | | |
| SD-S3b | Serverless terminology | | | |
| SD-S3c | FaaS + enterprise workflow | | | |
| SD-S4a | Agentic AI + agility | | | |
| SD-S4b | AI-agent terminology | | | |
| SD-S4c | Agentic AI + enterprise workflow | | | |
| SD-S5a | Implementation/adoption | | | |
| SD-S5b | Readiness/governance | | | |
| SD-S5c | Coordination/competence | | | |
| SD-S5d | Institutional/regulatory | | | |

## Preliminary interpretation of S2

The first three S2 counts are all moderate (**42–54 records**) rather than sparse. The visible results suggest that S2 is retrieving a mixture of:

- directly relevant ERP/capability literature;
- ERP adoption/implementation literature that may become relevant to RQ3 rather than RQ2;
- broader IT capability, dynamic capability, governance, or orchestration studies that may not establish ERP-enabled process agility.

This is **not yet sufficient evidence to narrow S2**. The key next check is whether the first ~10–20 results show enough distinctive, phenomenon-relevant literature and how much overlap exists among S2a, S2b, S2c and S1.

The current counts should be treated as **pilot retrieval counts**, not as the final SLR corpus size.

## What happens after execution

The results will be assessed for:

- retrieval volume;
- relevance/precision;
- overlap with S1;
- distinctive contribution;
- terminology coverage;
- false-positive patterns;
- sparse retrieval;
- whether sensitivity searches recover materially relevant studies.

Only after this analysis will S2–S5 strings be revised/frozen.

**Main screening remains blocked until supervisor review of the protocol and search strings.**
