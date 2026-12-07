# INTRODUCTION

## Background and rationale

Organisations run on enterprise resource planning (ERP) systems. An ERP brings finance, procurement, production, logistics, sales and human resources into one shared process and data structure. That shared structure is what makes the numbers consistent and the work traceable. It is also what makes change difficult. When one process changes, the data model, the user permissions and the audit trail around it have to change as well, and every connected process feels the effect.

At the same time, the conditions organisations operate in keep moving. Customers change their orders, suppliers deliver late, regulations are updated and competitors react. A business process that cannot follow these changes loses value, however well it is controlled. The tension between control and adaptability is old, but it has become sharper as the technology around the ERP has changed. Cloud platforms, application programming interfaces (APIs), event-driven integration, workflow automation and, more recently, software agents that can act with some independence are all offered as ways to make ERP-supported processes more adaptable.

Each of these offers is a claim, and a claim needs evidence. A technology that works in a demonstration may still fail inside a real organisation, because the organisation also has to authorise, monitor and take responsibility for the changes it makes. This thesis therefore looks at the question from both sides. It asks what the research literature shows about the technical capabilities that are linked to adaptable ERP-supported processes, and what it shows about the organisational conditions that decide whether those capabilities make any difference.

![Figure 0.1. The research problem. An ERP gives a business process stability and control, while changing circumstances press the process to adapt. The thesis examines how technological capabilities and organisational conditions together decide how far the process can adapt. Source: author's own conceptualisation.](fig/fig_0_1_focus.png){width=6.0in}

## What the topic means in plain terms

The term ERP-enabled process agility is used throughout this thesis, so it needs a plain explanation first. Take a company whose order fulfilment runs on an ERP. A customer changes an order that is already confirmed. The change touches the sales order, the stock reserved for it, purchasing, production planning, the warehouse, transport and the invoice. How well the company copes with that change is a question about one business process, and the thesis calls that ability process agility.

The thesis is not about how fast an IT department works, whether a firm uses Scrum, or whether an organisation is flexible in a general sense. Its subject is narrower. It looks at the ability of a business process that runs on an ERP to adapt to changed requirements, while the ERP continues to keep its records correct and its controls in place. The term ERP-enabled is used in a double sense. The ERP makes the process possible, and the ERP also shapes how far the process can bend.

## The problem

ERP systems are bought, in large part, for a promise of adaptability: that the process built into the system can be changed when the business changes. The promise is old and the disappointment is well documented. The usual explanation is poor implementation. That explanation has become less convincing as implementations have improved, because systems now connect through APIs, react to events and, in the newest generation, carry out parts of a process without a user. The disappointment continues anyway.

This thesis takes that continuing gap as its object. It asks whether process agility in an ERP environment comes from the software itself, or from something the software only makes possible.

## The gap

The literature contains four accounts of process agility in enterprise settings, and they do not fit together. One treats agility as the ability of a process to depart from its model and still run correctly. One treats it as speed of response to an event. One treats it as the ability of a process to decide for itself. One breaks it into a bundle of outcomes measured after integration. Each account is defensible and has evidence behind it. None of them defines agility with the ERP as a necessary part. In all four, the enterprise system appears only as background.

The literature also makes claims about technical capability that its evidence cannot support. Integration, modularity, event-driven architecture, agent orchestration and cloud platforms are each presented as enablers of agility. The review in this thesis finds that two of these are well supported, two are shown to be feasible but not yet shown to be effective, one is a precondition rather than an enabler, and one has not been studied in relation to agility at all.

## Aim of the work

The aim of this research is to examine systematically how technological capabilities and organisational conditions together enable or constrain ERP-enabled process agility, and to bring the findings together in a conceptual framework for information systems research.

## Objectives of the work

1. Establish and critically synthesise how ERP-enabled process agility is described and defined in the literature.
2. Identify and synthesise the technological capabilities that the literature links to ERP-enabled process agility.
3. Identify the organisational and environmental conditions that enable or constrain the use of those capabilities.
4. Analyse the relationships and mechanisms that connect technological capabilities, organisational conditions and process agility.
5. Develop an evidence-based conceptual framework that shows these relationships and states how much confidence each one deserves.

## Research questions

The research is guided by one overarching question:

How do technological capabilities and organisational conditions together enable or constrain ERP-enabled process agility?

Three sub-questions support it.

**RQ1.** How is ERP-enabled process agility defined and described in the literature?

**RQ2.** Which technological capabilities does the literature identify as enabling or constraining ERP-enabled process agility?

**RQ3.** Which organisational, environmental and relational mechanisms connect those capabilities to realised process agility?

The questions allow for enabling, constraining, conditional, mixed and neutral relationships, and for relationships that the evidence does not support. The framework in Chapter Three is built from what the evidence shows, and each of its propositions carries the level of confidence that the evidence allows.

## Object and subject

The object of the research is the ERP-enabled business process and its ability to adapt to changing operational or environmental conditions. The subject is the interaction between technological capabilities and organisational and environmental conditions that enables or constrains that ability.

At the start of the review, ERP-enabled process agility was understood as the ability of business processes supported by an ERP environment to respond, adapt and reconfigure when operational or environmental requirements change, including the ability to handle exceptions and changed conditions within a suitable time. The review refined this working idea. Chapter Three states the definition that the evidence supports, which adds the requirement that transactional integrity and accountability are preserved.

## Why it matters

Two practical points follow. The first concerns investment. Organisations keep funding platform capability on the assumption that agility will follow. The evidence gathered here suggests that it does not follow unless the organisation also invests in governance, monitoring and readiness. The second concerns autonomous process execution, which is now being offered by software vendors. When software carries out a process change without a person, the question of who is responsible for that change becomes harder to answer. The literature identifies accountability as the main constraint almost as soon as it describes the capability. A field that has not yet settled who is responsible for a process change made by a person is not well placed to settle it for one made by software.

## Method in brief

A systematic literature review was carried out following Okoli (2015) and reported according to PRISMA 2020. Fourteen searches across five conceptual streams were run in ScienceDirect between 25 and 28 November 2026. They returned 928 records, of which 540 remained after duplicates were removed. Screening of titles and abstracts excluded 494 and left 46 for full-text retrieval. Twenty-one were retrieved and assessed, and three of those were excluded at full text. The review includes 43 studies. Of these, 18 were appraised and extracted in full and 25 remain at abstract level.

Two weaknesses in the search itself are reported in the thesis. The queries returned a wider set of records than their written logic implies, so only 7 per cent of the retrieved records contain an ERP term. Two of the five streams also returned no records that the others had not already returned. Both are described in Section 1.3, and both limit what the review can claim.

## Structure

Chapter One sets out the methodology: scope, search design, screening, retrieval, appraisal, extraction and limitations. Chapter Two reports the characteristics of the included evidence and answers RQ1, RQ2 and RQ3 in turn. Chapter Three combines the findings into a provisional conceptual framework, states six propositions with a confidence grade for each and a seventh that records a claim the evidence cannot support, places the framework within the chosen theoretical position, and describes the evidence needed to test it. Chapter Four discusses what the findings mean. It answers the overarching question in plain terms, reads the propositions through the chosen theory, discusses the claims the evidence cannot support, applies the framework to an illustrative scenario, and compares a small number of vendor and consultancy claims with the findings. Chapter Five gives the answers to the research questions, states the contribution, recalls the limitations and sets out the research agenda.
