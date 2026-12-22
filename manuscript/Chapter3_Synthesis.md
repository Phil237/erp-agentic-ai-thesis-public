# CHAPTER THREE: SYNTHESIS AND CONCEPTUAL FRAMEWORK

## 3.1 Purpose of the chapter

Chapter Two reported what the included evidence contains. This chapter assembles it into a provisional conceptual framework, states the propositions the framework rests on, and grades the confidence that the evidence can support for each. The framework is provisional in a specific sense: it is the best account the corpus currently permits, it is stated in a form that could be shown to be wrong, and Section 3.8 specifies what evidence would be required to test it.

The framework does not introduce a construct that the evidence does not contain, and it does not import a theory that the corpus does not use. Its architecture follows from three features that recurred across all three research questions: the ERP is the process's system of record, capability does not convert into agility on its own, and the conversion happens through mechanisms that are organisational and not technical.

## 3.2 The organising problem

The literature reviewed in Chapter Two contains a persistent gap between what enterprise systems are said to offer and what organisations are observed to achieve. Four accounts of process agility coexist, six capability families are claimed, and seven of nineteen extracted findings report that a capability works only under a condition. None of the accounts explains the gap, because each describes one side of it.

The framework proposed here treats the gap as the thing to be explained and not as an anomaly. Its central claim is that ERP-enabled process agility is produced at the point where three things meet: where the process definition is stored and executed, which capabilities the enterprise architecture exposes to the process, and whether the organisation can authorise, observe and justify a change to that process while it runs. Agility is not a property of the ERP, nor a capability of the organisation, but the outcome of that meeting.

## 3.3 Definition adopted

Drawing on the four conceptualisations reported in Section 2.3, and resolving them into one statement:

**ERP-enabled process agility is the capacity of an ERP-anchored business process to absorb unanticipated deviation, detect relevant change in its environment, and revise its own execution, without loss of transactional integrity or of accountability for the change.**

Four elements of the definition carry weight.

ERP-anchored. The process executes against the ERP's data model and transactional rules. This is what distinguishes the construct from process agility in general. It is also the element that the corpus almost entirely omits, and Section 3.9 records the omission as a weakness of the framework and not of the definition.

Absorb deviation. This is the flexibility element, taken from Andrews et al. (2021) and Wijnhoven et al. (2023). Deviation is normal, and the question is whether the process tolerates it or breaks.

Detect change. This is the responsiveness element, taken from Seiger et al. (2022) and Behrendt et al. (2026). A process that cannot notice a relevant event cannot adapt to it, however flexible its structure.

Revise its own execution. This is the autonomy element, taken from Calvanese et al. (2026), Skolik et al. (2026) and Dziembek and Turek (2025). It marks the difference between a process that is redesigned and a process that revises itself.

Without loss of integrity or accountability. This is the constraint that makes the definition usable. It excludes change that is achieved by abandoning transactional correctness or by dissolving responsibility, and it is why governance appears in the framework as a core layer and not as a moderating variable.

## 3.4 Architecture of the framework

The framework has four layers and one loop.

**Layer 1: Anchorage.** The ERP's process model, data model and transactional controls. This layer determines what can change and what must remain invariant. Its properties are the location of process logic (activity-centric or data-centric, following Andrews et al., 2021), the granularity of the data objects the process operates on, and the integrity constraints that any adaptation must respect.

**Layer 2: Capability.** The six families identified in Section 2.4: runtime flexibility mechanisms, event-driven integration, modularity and interoperability, API and service integration, agent orchestration, and cloud and serverless platforms. These are the means by which the process can change. They differ in evidential standing, and the framework keeps that difference visible.

**Layer 3: Conversion.** The four mechanisms identified in Section 2.5: governance and accountability, explainability and observability, staged adoption with prerequisites, and human and relational conditions. This layer is what turns capability into realised agility. It is the layer the literature most often omits and the one the evidence most consistently supports.

**Layer 4: Realised agility.** The four facets of the definition: tolerance of deviation, attention to change, revision of execution, and preservation of integrity and accountability. These are process-level outcomes, not organisation-level capabilities.

**The loop.** Realised agility feeds back into anchorage. A process that has adapted successfully changes the process model that the next adaptation starts from, and a process that has adapted badly degrades the data the ERP holds. The corpus contains one study that observes this loop directly, Wijnhoven et al. (2023), whose workaround analysis is precisely an analysis of the residue that previous adaptations leave in the executed process.

![Figure 3.1. The four-layer framework. Capability does not convert into realised agility without the conversion mechanisms of Layer 3; the dashed path is the feedback loop through which adaptation residue re-enters the process model.](fig/fig_3_1_framework.png){width=5.0in}

The framework is presented as a set of relationships and not as a path model, because the evidence does not support paths. No included study estimates an indirect effect between a capability and an agility outcome through a mechanism. Two of the included studies come closest, Ofoeda et al. (2024) and Ku (2022), and one is qualitative while the other is abstract-level.

## 3.5 Propositions

Six propositions follow from the framework, each stated so that it could be falsified, attributed to its evidential basis, and graded for confidence. A seventh proposition, P7, records a claim that the evidence does not support and is included so that the absence is visible.

![Figure 3.2. Evidential basis and confidence grading for P1 to P7. Propositions resting on a single design or a single setting are graded low irrespective of how strongly they are argued.](fig/fig_3_2_confidence.png){width=6.0in}


Confidence is graded on three levels, and the rule was applied to the full-text studies only. Moderate: at least two full-text studies of different design families converge, at least one of them empirical, with no contrary finding. Low: a single design family or a single setting among the full-text studies, or convergence between a full-text study and abstract-level evidence only. Very low: the proposition is a reasoned extension of the evidence and not a finding from it. Abstract-level studies are cited where they point the same way but never lift a grade. The studies behind each proposition, with their identifiers, are traced in Section 3.5.1, and Table 3.2 shows how each grade changes when the weaker evidence is removed.

**P1. ERP-enabled process agility depends on where process logic resides, not on the functional richness of the system.**
Basis: Andrews et al. (2021) demonstrate that data-centric engines support runtime change with state reconstruction where activity-centric engines cannot; Wijnhoven et al. (2023) observe that deviation is systematic in the executed process and is only visible where the process can be mined.
Confidence: moderate. Two designs, one technical and one observational, converge. The proposition is falsifiable by a study showing that activity-centric ERP processes achieve comparable runtime adaptation through parameterisation alone.

**P2. Event-driven integration increases process responsiveness only where event processing is architecturally separated from process logic.**
Basis: Seiger et al. (2022), who build the separation into the architecture and argue explicitly that without it adaptation propagates through the system; Behrendt et al. (2026), who close the planning–execution loop in production control.
Confidence: low. Both are single-setting design-science demonstrations, and the conditional clause is asserted by the authors and not tested against a case without separation.

**P3. Integration capability produces process-level agility through the reconfiguration of process and partner arrangements, not through the technology itself.**
Basis: Ofoeda et al. (2024), a qualitative study of API integration in a digital music company, reporting operational agility through improved business process and reduced delay; Saïah et al. (2023), a qualitative study of modular process design in humanitarian supply chains; Ku (2022), abstract-level, modelling external IT linkage and analytical capability as antecedents of business process agility through absorptive capacity; Plugge et al. (2023), abstract-level, on modularised processes in plural sourcing.
Saïah et al. (2023), a full-text qualitative study of humanitarian supply chain processes, add a second setting in which modular, reconfigurable process design is treated as the means of fitting a process to an organisation. Their evidence is expert consensus on a model and is coded adjacent, because it does not observe an agility outcome.
Confidence: low. Two full-text qualitative studies in two settings point the same way, and the abstract-level studies are consistent with them, but they share one design family and only one of them observes an outcome. Under the grading rule above, a moderate grade would need two design families among the full-text studies, which this mechanism does not have. The mechanism is plausible and consistently reported, and its generality is untested.

**P4. Autonomous process execution produces agility only where a governance layer authorises, records and reverses the adaptation.**
Basis: Calvanese et al. (2026), who treat governance as a core part of agentic BPM; Kumar et al. (2026), who frame evaluation around transparency and contestability; Kapkowicz and Wieczorkowski (2026), who build control into the artefact; Skolik et al. (2026), who report improved adaptability alongside reduced predictability.
Confidence: moderate conceptually, low empirically. The proposition is the most strongly argued in the corpus and the least tested. No included study compares an agentic process with and without a governance layer.

**P5. Explainability is the mechanism through which autonomous adaptation becomes organisational practice.**
Basis: Crespo Márquez and Gómez Fernández (2026, Expert Systems with Applications), who pair autonomous policy revision with human-readable justification and reproducibility; Göndöcs et al. (2025), whose qualitative meta-analysis finds hybrid performance shaped by how the interaction is organised and not by capability; Chen et al. (2026), abstract-level, on trust and facilitating conditions.
Confidence: low. One domain, a prototype and an architecture rather than a field deployment.

**P6. Where the conversion conditions are absent, capability does not produce partial agility; it produces stalled adoption.**
Basis: Márquez and Gómez Fernández (2026, Computers & Industrial Engineering), whose six-stage workflow specifies prerequisites and names pilot purgatory as the failure mode; Eris Maghfiroh et al. (2026), whose practitioner study finds AI adoption limited by strategic misalignment and not by tool availability.
Confidence: moderate. Two designs converge, and the claim is consistent with the absence of any counter-case in the corpus. It is the proposition most in need of disconfirmation, because a literature that never reports failure will always appear to support it.

**P7. The relationship between cloud and serverless process platforms and ERP-enabled process agility is not established.**
Basis: one abstract-level study in stream S3 (Wang et al., 2021), which does not treat agility as an outcome, and three full-text exclusions in cloud and edge placement or deployment (Ritter, 2022, among them) that optimise throughput, timeliness or cost without conceptualising adaptability.
Confidence: this is a finding about the evidence, not about the world, and it is stated as such. The proposition is that the claim cannot be made on this corpus.

### 3.5.1 Evidence trace and robustness

A framework is only as defensible as the link between each proposition and the studies behind it. Table 3.1 lists, for each proposition, the studies cited, the level at which each was read, its design family and how firmly it is anchored in ERP. The full trace, with the extraction rows and locators, is in Appendix B.

**Table 3.1. Evidence trace for P1 to P7**

| Proposition | Full-text studies (record, design, ERP anchor) | Abstract-level or excluded studies |
|---|---|---|
| P1 | Andrews et al. 2021 (R058; design science; incidental); Wijnhoven et al. 2023 (R291; qualitative; explicit) | none |
| P2 | Seiger et al. 2022 (R277; design science; explicit); Behrendt et al. 2026 (R462; design science; incidental) | none |
| P3 | Ofoeda et al. 2024 (R235; qualitative; none); Saïah et al. 2023 (R320; qualitative; explicit) | Ku 2022 (R260); Plugge et al. 2023 (R185) |
| P4 | Calvanese et al. 2026 (R391; conceptual; incidental); Kumar et al. 2026 (R454; conceptual; incidental); Kapkowicz and Wieczorkowski 2026 (R424; design science; explicit); Skolik et al. 2026 (R350; design science; incidental) | none |
| P5 | Crespo Márquez and Gómez Fernández 2026 (R461; design science; incidental); Göndöcs et al. 2025 (R445; review; incidental) | Chen et al. 2026 (R399) |
| P6 | Márquez and Gómez Fernández 2026 (R435; review; incidental); Eris Maghfiroh et al. 2026 (R290; mixed methods; incidental) | none |
| P7 | none | Wang et al. 2021 (R526), abstract-level; Ritter 2022 (R500), excluded at full text |

**Table 3.2. Robustness of the grades**

| Proposition | Grade | Full-text studies | Designs | Explicit ERP anchor | Without abstract-level studies | Remove any one full-text study |
|---|---|---:|---:|---:|---|---|
| P1 | Moderate | 2 | 2 | 1 | unchanged | one study left, falls to low |
| P2 | Low | 2 | 1 | 1 | unchanged | one study left |
| P3 | Low | 2 | 1 | 1 | unchanged | one study left |
| P4 | Moderate (conceptual), low (empirical) | 4 | 2 | 1 | unchanged | holds |
| P5 | Low | 2 | 2 | 0 | unchanged | one study left |
| P6 | Moderate | 2 | 2 | 0 | unchanged | one study left, falls to low |
| P7 | Not a finding about the world | 0 | 0 | 0 | not applicable | not applicable |

Three results follow. First, no grade depends on an abstract-level study, because the rule excludes them from lifting a grade. Second, the two moderate grades among the empirically supported propositions, P1 and P6, rest on exactly two full-text studies each, and either would fall to low if one study were removed; only P4 survives the removal of any single study. Third, only P1 to P4 are supported by any full-text study that is explicit about ERP, one study each, and for P1 and P2 that study is explicit on frequency of mention and does not take ERP as its object. For P5 and P6 every supporting full-text study mentions ERP only incidentally. The propositions are therefore best read as claims about adaptable processes in enterprise settings that the literature supports, with the ERP anchor of Layer 1 inferred, as Section 3.9 states.

Two further full-text studies bear on the propositions without being counted in the grades. Belkadi et al. (2022) claim agility through connectors that reconfigure the links between processes. This relates to P3, but the reconfiguration is technical, the framework does not address process or partner arrangements, and it is conceptual and unevaluated. Had it been counted as a second design family, P3 would have met the rule for a moderate grade on the strength of a proposal that does not test the mechanism P3 states. Amarilli and Facchini (2026) find that activities governed by rigid information systems were the least adaptable. This is consistent with P1, but the study does not compare where process logic resides.

## 3.6 Explanatory scope of the framework

Three phenomena, which the four competing accounts in the literature do not explain individually.

It explains why technically successful implementations produce variable agility outcomes. Anchorage and capability can be identical across two organisations while conversion differs, and the framework predicts divergence in realised agility with no difference in the technology. This is what Márquez and Gómez Fernández (2026) and Eris Maghfiroh et al. (2026) observe.

It explains why agentic systems, which appear to maximise the capacity to adapt, generate a new kind of risk and do not solve the old one. Under the definition, adaptation without accountability is excluded from agility by construction, so an autonomous process that cannot justify its changes has not become more agile, it has become less governable. Skolik et al. (2026) report exactly this trade and code it mixed.

It explains why the cloud and serverless literature has not contributed to the question despite its volume. That literature optimises placement, elasticity and cost, which are properties of Layer 1 and Layer 2 infrastructure. It has no account of Layer 3, and the framework predicts that it therefore cannot explain agility outcomes, which is what the corpus shows.

## 3.7 Relationship to theory

This section states the theoretical position adopted for the thesis and the use made of each theory. It applies the position and does not argue it afresh.

Social systems theory supplies the primary lens: the ERP is a formally rational subsystem whose logic is transactional consistency, and the process is the point at which that logic meets the substantive rationality of operational work. Adaptation is therefore always a translation between two rationalities, and a failure of agility is frequently a failure of translation and not of technology. This is what Wijnhoven et al. (2023) observe as workaround practice, and it is why the framework places integrity constraints in Layer 1 rather than treating them as obstacles.

Business process management supplies the process frame: the unit is the end-to-end process, not the module or the function, and capability is assessed by what it does to process execution. This is why the framework's outcome layer is stated in process terms.

The technology–organisation–environment framework is used as a taxonomy only. Its technological dimension maps to Layer 2, its organisational dimension to Layer 3, and its environmental dimension is retained as a placeholder that the corpus does not populate. Section 2.5.5 records that no included study tests an environmental condition against a process-level outcome, and the framework therefore does not claim an environmental component.

Dynamic capabilities were considered and not retained. The construct would have required organisation-level measures of sensing, seizing and reconfiguring that no included study provides. Amarilli and Facchini (2026) use sensing, seizing and transforming as a qualitative lens on a single case, which does not measure them, and and using it would have produced a framework that the evidence could not support at any level of confidence.

## 3.8 Requirements for testing the framework

The framework is stated so that it can be wrong. Four tests would settle it.

A comparison of two ERP process implementations matched on anchorage and capability but differing in governance would test P4 and P6 directly. No such study exists in the corpus.

A study measuring realised agility before and after the introduction of event-driven separation in the same process would test P2 and would remove the single-setting limitation.

A field deployment of an agentic process with and without an explainability layer would test P5. The nearest existing work is a prototype in maintenance management.

And a study that measures the environmental dimension against a process-level outcome would populate the one layer the framework currently leaves empty.

Until at least the first of these exists, the framework should be described in the thesis as provisional and in any publication as a mid-range framework requiring empirical test.

## 3.9 Limitations of the framework

Three weaknesses are stated here so that the reader does not have to find them.

The framework's central construct, ERP-anchoredness, is the least evidenced part of it. No included study defines process agility with the ERP as an essential part of it, and the framework's placement of the ERP in Layer 1 is therefore an inference from the corpus's context and not a finding within it. The count in Section 2.2.4 quantifies this: nine of the 22 studies read in full are explicit about ERP, three of them on frequency of mention alone, and two never use the term in the full text. Table 3.2 shows that four propositions have explicit-ERP full-text support, one study each. This is the framework's most significant vulnerability, and empirical work should address it first.

The framework cannot distinguish between agility that is exercised and agility that is merely available. The corpus measures capacity, or reports it, and no study observes an organisation choosing not to adapt when it could. An unused capability and an absent one are indistinguishable in this evidence.

And the conversion layer is derived mainly from the agentic and maintenance-management literatures, which are the newest and least tested parts of the corpus. If P4 and P5 fail empirically, the conversion layer loses two of its four mechanisms and the framework reverts largely to a restatement of the flexibility and integration evidence.

## 3.10 Contribution

The contribution of this chapter is not a new theory of agility. It is a framework that (i) states the construct with the ERP as an essential part of it, which the literature does not; (ii) separates capability from conversion, which explains the variance in outcomes that capability accounts cannot; (iii) admits the four competing conceptualisations of agility as facets of one construct without having to choose between them; and (iv) grades its own confidence and names the evidence that would overturn it.

For practice, the framework implies that investment in Layer 2 capability without corresponding investment in Layer 3 mechanisms is unlikely to produce process agility, and that the governance question arrives earlier than the technology question, not later. That implication is stated here as a hypothesis derived from the evidence, and Chapter Four develops its managerial consequences.
