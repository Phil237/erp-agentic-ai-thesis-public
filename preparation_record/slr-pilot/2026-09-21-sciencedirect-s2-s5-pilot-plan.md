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

The conceptual queries deliberately use only 5 Boolean operators each, staying below the ScienceDirect Advanced Search limit of 8 documented by Elsevier.

## ScienceDirect syntax note

During execution, ScienceDirect indicated that **wildcards were not supported in these searches**. Therefore, the following pilot variants were executed without the wildcard character:

- `"cloud function*"` → `"cloud function"`
- `workflow*` → `workflow`
- `"business process*"` → `"business process"`
- `"AI agent*"` → `"AI agent"`
- `institution*` → `institution`

The conceptual search architecture remains unchanged. The exact executed variant should be retained in the final database-search log rather than silently treating the conceptual and executed strings as identical.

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

**Conceptual:**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("serverless computing" OR "cloud function*")

**Executed in ScienceDirect (wildcard removed):**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("serverless computing" OR "cloud function")

### SD-S3c — Enterprise-process sensitivity

**Conceptual:**

    ("enterprise resource planning" OR ERP)
    AND (workflow* OR "business process*")
    AND ("function as a service" OR serverless)

**Executed in ScienceDirect (wildcards removed):**

    ("enterprise resource planning" OR ERP)
    AND (workflow OR "business process")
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

**Conceptual:**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("AI agent*" OR "autonomous AI")

**Executed in ScienceDirect (wildcard removed):**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND ("AI agent" OR "autonomous AI")

### SD-S4c — Enterprise-process sensitivity

**Conceptual:**

    ("enterprise resource planning" OR ERP)
    AND (workflow* OR "business process*")
    AND ("agentic AI" OR "AI agent*")

**Executed in ScienceDirect (wildcards removed):**

    ("enterprise resource planning" OR ERP)
    AND (workflow OR "business process")
    AND ("agentic AI" OR "AI agent")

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

**Conceptual:**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (institution* OR regulation)

**Executed in ScienceDirect (wildcard removed):**

    ("enterprise resource planning" OR ERP)
    AND ("business process agility" OR "process agility")
    AND (institution OR regulation)

**Decision after pilot:** S5 is intentionally sampled by mechanism categories rather than executing every dictionary term immediately. If one category produces distinctive relevant literature, its related terms can be expanded in a second pilot. If a category is redundant/noisy, it can be deprioritised.

---

# Recording sheet

| ID | Query | 2020–2026 count | First ~10–20 results: relevance/noise | Notes |
|---|---|---:|---|---|
| SD-S2a | Capability | **50** | Mixed | First visible records include an ERP bibliometric framework, IT governance/IT capability, and IT-enabled dynamic capabilities. |
| SD-S2b | Integration/interoperability | **54** | Mixed | First visible records include an ERP bibliometric framework, ERP adoption, and IT governance/IT capability. |
| SD-S2c | Automation/orchestration | **42** | Mixed/noisy | ERP/process material is present, but orchestration also retrieves broader non-ERP organisational studies. |
| SD-S3a | FaaS/serverless + agility | **1** | Likely poor precision in the visible result | The sole visible record is *An industry 4.0 approach to large scale production of satellite constellations. The case study of composite sandwich panel manufacturing* (2022). The title does not establish an ERP/process-agility connection. |
| SD-S3b | Serverless terminology | **0** | Sparse | No results after removing the unsupported wildcard. Record as zero rather than expanding immediately. |
| SD-S3c | FaaS + enterprise workflow | **47** | Broad/adjacent in visible results | Visible results include a cloud-based advanced planning and scheduling system and AI-enhanced payroll processing. These indicate workflow/process retrieval, but ERP-enabled process agility is not established from the titles alone. |
| SD-S4a | Agentic AI + agility | **0** | Sparse | No results. |
| SD-S4b | AI-agent terminology | **0** | Sparse | No results after removing the unsupported wildcard. |
| SD-S4c | Agentic AI + enterprise workflow | **111** | Broad but substantively promising | Visible results include *AI Agents and Agentic AI—navigating a plethora of concepts for future manufacturing*, *A Model for Integrating Artificial Intelligence with ERP Systems – Towards Autonomous Business Management Systems*, and *AI agents, agentic AI, and the future of sales*. This stream clearly retrieves emerging Agentic AI/ERP literature, but relevance to ERP-enabled process agility still requires screening. |
| SD-S5a | Implementation/adoption | **53** | Mixed | Visible records include the ERP bibliometric framework, ERP adoption in SMEs, and IT governance/IT capability. |
| SD-S5b | Readiness/governance | **NOT VALIDATED** | **Rerun required** | The supplied screenshot shows the year filter as **2001–2026**, not 2020–2026. The reported 53-count therefore must not be recorded as a valid 2020–2026 pilot count. |
| SD-S5c | Coordination/competence | **41** | Mixed | Visible results include IT governance/IT capability, IT-enabled dynamic capabilities, and broader digitalisation/business studies. |
| SD-S5d | Institutional/regulatory | **34** | Mixed | Visible results include ERP adoption, cloud ERP/enterprise resilience, and AI/business-process-performance material. |

## Preliminary interpretation of S2–S5

### S2 — Technological capability

The S2 queries return **42–54 records each**, indicating that the capability stream is not sparse. However, the visible results contain a substantial mixture of direct ERP material and broader IT capability, dynamic-capability, governance, adoption, and orchestration literature.

This does **not yet justify narrowing S2**. The next analytical task is to compare distinctive relevant retrieval across S2a–S2c and their overlap with S1.

### S3 — FaaS/serverless

The direct searches are extremely sparse:

- S3a = **1**
- S3b = **0**
- S3c sensitivity = **47**

The sole S3a result appears, from its title, to be an Industry 4.0 manufacturing study rather than an obvious ERP-enabled process-agility study. S3c retrieves substantially more literature once the explicit agility terms are relaxed, but the visible records are broad and do not by themselves establish the required ERP-enabled process-agility connection.

This is important evidence: **FaaS/serverless may be a very sparse direct literature stream at the intersection of ERP + process agility**, and the sensitivity search may be necessary for discovery. It is too early to conclude that FaaS should be removed; the purpose of the pilot is precisely to establish whether the literature is sparse, indirectly connected, or expressed using different terminology.

### S4 — Agentic AI

The pattern is substantially different:

- S4a = **0**
- S4b = **0**
- S4c sensitivity = **111**

The sensitivity search retrieves clearly emerging Agentic AI literature, including an ERP/autonomous-business-management paper visible in the first results. This suggests that **Agentic AI terminology is present in enterprise/ERP literature but is not yet commonly co-indexed with the explicit phrase "process agility."**

S4c therefore appears methodologically important as a sensitivity stream. It should not be treated as equivalent to 111 relevant studies; screening must establish whether these records actually contribute to RQ2 and the core phenomenon.

### S5 — Mechanisms/context

S5a, S5c and S5d produce **53, 41 and 34** results respectively. These are sufficiently populated for pilot analysis, but visible results again include broader IT capability and digitalisation studies.

**S5b cannot yet be interpreted** because the screenshot shows a 2001–2026 year range. The 53-result count should be rerun with the correct 2020–2026 filter before it enters the audit record.

## Immediate methodological implication

There is now a meaningful contrast between the streams:

| Stream | Direct search pattern | Sensitivity pattern | Initial implication |
|---|---|---|---|
| S2 Capability | Moderate | — | Viable but potentially noisy |
| S3 FaaS | **Very sparse** | **47** | Possible terminology/indirect-literature issue |
| S4 Agentic AI | **Zero** | **111** | Strong evidence that explicit agility terminology misses emerging literature |
| S5 Mechanisms | Moderate | — | Viable but potentially broad |

This is exactly the type of evidence the pilot is intended to generate. **We should not freeze the strings yet.** First, rerun S5b correctly and then assess the overlap/distinctiveness and first-result relevance across the streams.

**Main screening remains blocked until supervisor review of the protocol and search strings.**
