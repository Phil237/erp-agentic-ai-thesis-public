# INTRODUCTION

## Background and rationale

Organisations run on enterprise resource planning (ERP) systems. An ERP brings finance, procurement, production, logistics, sales and human resources into one shared process and data structure. That shared structure makes the data consistent and the work traceable. It is also what makes change difficult. When one process changes, the data model, the user permissions and the audit trail around it have to change as well, and every connected process is affected.

At the same time, the conditions in which organisations operate change continually. Customers amend orders, suppliers deliver late, regulations are revised and competitors respond. A business process that cannot follow such changes loses value, however well it is controlled. The tension between control and adaptability is longstanding, but it has sharpened as the technology surrounding the ERP has developed. Cloud platforms, application programming interfaces (APIs), event-driven integration, workflow automation and, more recently, software agents that can act with some independence are all presented as ways of making ERP-supported processes more adaptable.

Each of these propositions is a claim, and a claim requires evidence. A technology that performs well in a demonstration may still fail inside an organisation, because the organisation must also authorise, monitor and accept responsibility for the changes it makes. The thesis therefore examines the question from both sides. It asks what the research literature shows about the technical capabilities associated with adaptable ERP-supported processes, and what it shows about the organisational conditions that determine whether those capabilities make a difference.

![Figure 0.1. The research problem. An ERP gives a business process stability and control, while changing circumstances press the process to adapt. The thesis examines how technological capabilities and organisational conditions together decide how far the process can adapt. Source: author's own conceptualisation.](fig/fig_0_1_focus.png){width=6.0in}

## Clarifying the central concept

The term ERP-enabled process agility is used throughout this thesis and requires clarification at the outset. Consider a company whose order fulfilment runs on an ERP. A customer amends an order that has already been confirmed. The amendment affects the sales order, the stock reserved for it, purchasing, production planning, the warehouse, transport and the invoice. How well the company handles that amendment is a question about a single business process, and the thesis refers to this ability as process agility.

The thesis is not concerned with the speed of an IT department, with the use of Scrum, or with organisational flexibility in a general sense. Its subject is narrower. It examines the ability of a business process that runs on an ERP to adapt to changed requirements while the ERP continues to keep its records correct and its controls in place. The term ERP-enabled is used in a double sense: the ERP makes the process possible, and it also shapes how far the process can adapt.

## Problem statement

ERP systems are acquired, in large part, on the promise of adaptability: that the process built into the system can be changed when the business changes. The promise is longstanding and the disappointment is well documented. The usual explanation is poor implementation. That explanation has become less convincing as implementations have matured, because systems now connect through APIs, react to events and, in the newest generation, carry out parts of a process without a user. The disappointment nevertheless persists.

This thesis takes the persistence of that gap as its object of enquiry. It asks whether process agility in an ERP environment originates in the software itself or in conditions that the software merely makes possible.

## Research gap

The literature contains four accounts of process agility in enterprise settings, and they are not reconcilable as they stand. The first treats agility as the ability of a process to depart from its model and still execute correctly. The second treats it as the speed of response to an event. The third treats it as the ability of a process to decide for itself. The fourth disaggregates it into a bundle of outcomes measured after integration. Each account is defensible and has evidence behind it. None of them defines agility with the ERP as a necessary component. In all four, the enterprise system appears only as background.

The literature also makes claims about technical capability that its evidence cannot support. Integration, modularity, event-driven architecture, agent orchestration and cloud platforms are each presented as enablers of agility. The review reported in this thesis finds that two of these are well supported, two are shown to be feasible but not yet effective, one is a precondition and not an enabler, and one has not been studied in relation to agility at all.

## Aim of the work

The aim of this research is to examine systematically how technological capabilities and organisational conditions jointly enable or constrain ERP-enabled process agility, and to consolidate the findings in a conceptual framework for information systems research.

## Objectives of the work

1. Establish and critically synthesise how ERP-enabled process agility is defined and characterised in the literature.
2. Identify and synthesise the technological capabilities that the literature links to ERP-enabled process agility.
3. Identify the organisational and environmental conditions that enable or constrain the use of those capabilities.
4. Analyse the relationships and mechanisms that connect technological capabilities, organisational conditions and process agility.
5. Develop an evidence-based conceptual framework that represents these relationships and states the degree of confidence each one warrants.

## Research questions

The research is guided by one overarching question:

How do technological capabilities and organisational conditions together enable or constrain ERP-enabled process agility?

Three sub-questions support it.

**RQ1.** How is ERP-enabled process agility conceptualised and characterised in the literature?

**RQ2.** Which technological capabilities does the literature identify as enabling or constraining ERP-enabled process agility?

**RQ3.** Which organisational, environmental and relational mechanisms connect those capabilities to realised process agility?

The questions allow for enabling, constraining, conditional, mixed and neutral relationships, and for relationships that the evidence does not support. The framework in Chapter Three is derived from what the evidence shows, and each of its propositions carries the level of confidence that the evidence permits.

## Object and subject

The object of the research is the ERP-enabled business process and its ability to adapt to changing operational or environmental conditions. The subject is the interaction between technological capabilities and organisational and environmental conditions that enables or constrains that ability.

At the start of the review, ERP-enabled process agility was understood as the ability of business processes supported by an ERP environment to respond, adapt and reconfigure when operational or environmental requirements change, including the ability to handle exceptions and changed conditions within a suitable time. The review refined this working understanding. Chapter Three states the definition that the evidence supports, which adds the requirement that transactional integrity and accountability are preserved.

## Significance of the research

The research has two practical implications. The first concerns investment. Organisations continue to fund platform capability on the assumption that agility will follow. The evidence reviewed here suggests that it does not follow unless the organisation also invests in governance, monitoring and readiness. The second concerns autonomous process execution, which software vendors now offer. When software carries out a process change without a person, the question of who is accountable for that change becomes harder to answer. The literature identifies accountability as the principal constraint almost as soon as it describes the capability. A field that has not yet settled who is accountable for a process change made by a person is poorly placed to settle it for one made by software.

## Overview of the method

A systematic literature review was carried out following Okoli (2015) and reported according to PRISMA 2020. Fourteen searches across five conceptual streams were run in ScienceDirect between 25 and 28 November 2026. They returned 928 records, of which 540 remained after duplicates were removed. Screening of titles and abstracts, including a second-pass check, excluded 488 and left 52 for full-text retrieval. Thirty were retrieved and assessed in full, and eight of those were excluded at full text. The review includes 44 studies. Of these, 22 were appraised and extracted in full and 22 remain at abstract level.

Two weaknesses in the search itself are reported in the thesis. The searches appear to have been run in the general search box and not in the title, abstract and keywords field the protocol specified, and only 7 per cent of the retrieved records carry an ERP term in the title, abstract or keywords. Two of the five streams also returned no records that the core stream had not already returned. Both are described in Section 1.3, and both limit what the review can claim. The exact search strings, the second-pass screening check and the December re-run of the 14 searches are in Appendices A and B.

## Structure of the thesis

Chapter One sets out the methodology: scope, search design, screening, retrieval, appraisal, extraction and limitations. Chapter Two reports the characteristics of the included evidence and answers RQ1, RQ2 and RQ3 in turn. Chapter Three combines the findings into a provisional conceptual framework, states six propositions with a confidence grade for each and a seventh that records a claim the evidence cannot support, situates the framework within the chosen theoretical position, and describes the evidence needed to test it. Chapter Four discusses what the findings mean. It answers the overarching question, interprets the propositions through the chosen theory, discusses the claims that the evidence cannot support, applies the framework to an illustrative scenario, and compares a small number of vendor and consultancy claims with the findings. Chapter Five presents the answers to the research questions, states the contribution, recalls the limitations and sets out the research agenda.
