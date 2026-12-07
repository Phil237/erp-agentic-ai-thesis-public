# CHAPTER FOUR: DISCUSSION

## 4.1 What this chapter does

Chapter Two reported what the 43 included studies contain. Chapter Three turned that evidence into a framework of four layers and seven propositions. This chapter asks what the framework means. It answers the overarching research question in plain terms, reads the supported propositions through the theory adopted in Section 3.7, and then spends more time than a summary would on the places where the evidence runs out.

The chapter does not add evidence. Where it goes beyond the reviewed studies, it says so. Limits are stated at the point where they apply, and not gathered in one place.

## 4.2 Answering the overarching question

The overarching question asked how technological capabilities and organisational conditions together enable or constrain ERP-enabled process agility. The short answer from this review is that technology sets what a process could do, and organisational conditions decide what it actually does.

The reviewed studies describe six families of capability that could make an ERP-supported process more adaptable. Two have reasonably good support: the ability to change a process while it runs, and integration through application programming interfaces. Two have been shown to work in a demonstration but not shown to work in everyday operations: event-driven integration and the use of software agents. One, modular design, behaves more like a precondition than a source of agility. The last, cloud and serverless platforms, has no evidence about agility at all (Section 4.4).

On the conditions side, four things recur: someone is accountable for a change and can authorise and reverse it, people can see why a change was made, the organisation adopts the technology in stages with the prerequisites in place, and the people involved trust and understand how the work is shared between them and the system. Sixteen of the eighteen full-text findings report that a capability or condition helps. Seven of those sixteen help only when something else is in place. No study reports a capability producing agility in an organisation that lacked those conditions, and no study reports the reverse (Section 2.6).

In plain terms, buying or building a more capable system does not by itself make a business process easier to change. A company can have the same ERP, the same integration tools and the same new software in two plants, and the process in one plant may adapt while the process in the other stalls. The review points to the second kind of difference, which sits in management and working practice, as the more consistent explanation. That is a reading of the evidence and not a measured result, and Section 4.8 returns to how far it can be pushed.

The definition adopted in Section 3.3 helps keep this in view. It describes agility as the ability of a process that runs on the ERP to absorb unexpected deviation, notice relevant change and revise how it runs, without losing the integrity of its records or the accountability for the change. The last clause matters most for the answer. A process that changes itself in ways nobody can explain has not become more agile under this definition. It has become harder to govern.

## 4.3 What the supported propositions say

Propositions P1 to P6 differ in how well the evidence supports them, and they are discussed here in two groups. The first group concerns how a process is built and connected. The second concerns what turns capability into practice.

### 4.3.1 How the process is built and connected (P1 to P3)

P1 says that agility depends on where process logic is kept and not on how many functions the system offers. It has the firmest basis of the seven, and its confidence is moderate because a technical study and an observational study point the same way. Andrews et al. (2021) show that a process engine that ties logic to data objects can change a running process and rebuild a consistent state, while an engine tied to a fixed model cannot. Wijnhoven et al. (2023) show, from a different direction, that departures from the designed process are routine in a real company and can be seen when the executed process is mined. Read together, these studies suggest that a business could count the features of its ERP and still miss the question that matters, which is whether the process can be altered without breaking.

This is where the theory chosen in Section 3.7 earns its place. Social systems theory describes the ERP as a system whose logic is transactional consistency, and describes operational work as following a different logic, which is to get the job done under changing conditions. The process is where the two meet. Workarounds, as Wijnhoven et al. (2023) observe them, are what that meeting looks like when the ERP does not bend. The framework therefore treats the integrity rules of the ERP as part of the foundation in Layer 1 and not as obstacles to be removed. Business process management supplies the second part of the reading: the unit of analysis is the whole process from trigger to outcome, not a module, which is why the framework states agility at the level of the process.

P2 says that event-driven integration helps only when event handling is kept separate from process logic. Confidence is low. Seiger et al. (2022) and Behrendt et al. (2026) both demonstrate the idea in one setting each, and the conditional part of the claim is argued by the authors but not tested against a case without the separation. The discussion point here is about the kind of evidence. Design-science studies show that something can be done. They cannot show that it is the separation, and not something else in the design, that produces the benefit. P2 should therefore be taken as a design principle worth testing, not as an established effect.

P3 says that integration produces agility by changing the arrangements between processes and partners and not through the technology itself. The confidence is moderate for the mechanism and low for how far it generalises. The direct evidence is one qualitative case, Ofoeda et al. (2024), supported by two abstract-level studies. This pattern, where a capability works because people reorganised around it, anticipates the second group of propositions, and it is the first sign in the corpus of the point that Section 3.6 makes explicit.

One limit applies to this whole group. Of the studies behind P1 to P3, several are design-science demonstrations or abstract-level assessments. A reader should treat the group as showing what is feasible and what mechanisms are plausible, and should not treat it as showing how often organisations succeed.

### 4.3.2 What turns capability into practice (P4 to P6)

P4 says that autonomous execution produces agility only where a governance layer authorises, records and can reverse the change. P5 says that explainability is how autonomous change becomes accepted practice. P6 says that where the conversion conditions are missing, the result is stalled adoption and not partial agility.

These three are the heart of the framework, and they carry different strengths. P4 is the most strongly argued in the corpus and the least tested. Calvanese et al. (2026), Kumar et al. (2026), Kapkowicz and Wieczorkowski (2026) and Skolik et al. (2026) all reach governance from different directions, but no study compares the same process with and without a governance layer. P5 rests on one domain, maintenance management, and one prototype (Crespo Márquez and Gómez Fernández, 2026). P6 has moderate confidence because two designs agree, but it comes with a warning built into its own wording: a literature that rarely reports failure will always seem to support a claim about failure.

Two points deserve emphasis because they affect how the framework should be used.

First, the agreement among these studies is more informative than any single one of them. The agent-based literature set out to show that autonomy is technically possible and, in the same papers, named governance as the main constraint. A field that arrives at the organisational question this early in its development is telling us something about where the difficulty lies. It is also true that these are among the newest studies in the corpus, and that sixteen of the 43 were published in 2026. The convergence could reflect a real pattern, or it could reflect authors in a young field repeating a concern that has already become common. The review cannot tell these apart.

Second, the conversion layer is derived mostly from agentic and maintenance-management studies. Section 3.9 already records that if P4 and P5 fail under test, the framework loses two of its four conversion mechanisms. The discussion adds a practical corollary. The two remaining mechanisms, staged adoption and human and relational conditions, draw partly on other sources, including a mixed-methods study of practitioners (Eris Maghfiroh et al., 2026) and a qualitative meta-analysis (Göndöcs et al., 2025). The general claim that organisational conditions matter therefore depends less on the agent literature than the claims about any particular governance design do.

On the theory, the dynamic capabilities view was set aside in Section 3.7 because no included study measures sensing, seizing and reconfiguring at firm level. The discussion confirms that the decision was sound for this corpus. Using that theory would have required evidence that does not exist, and the framework would have appeared better grounded than it is. The TOE framework helps sort the findings (technology maps to Layer 2, organisation to Layer 3) but explains nothing on its own, and it is used here for that purpose only.

## 4.4 What the evidence cannot support

Three propositions or parts of the framework rest on evidence that is missing, thin or indirect. They are discussed in turn, because a gap can mean several different things and they lead to different conclusions.

### 4.4.1 Cloud and serverless platforms (P7)

Proposition P7 records that the review found no basis for saying that cloud or serverless platforms make ERP-supported processes more agile. Three explanations for that absence deserve a hearing, and the evidence does not choose between them.

The first is that nobody has studied it. This is plausible but needs care. Stream S3 was built specifically around serverless and function-as-a-service terms, and Section 1.10 discloses that this design gave those terms more search weight than they would otherwise have had. Even so, the stream retrieved 51 records, and only two were included. The search was also limited to one database, so the absence applies to what that database returned and not to the literature as a whole. A fair statement is that a deliberate search found nothing that addressed the question, and a wider search could still find something.

The second is that the question has been studied under other labels. The corpus gives some reason to take this seriously. Nguyen et al. (2024) review cloud ERP and enterprise resilience, and Chen et al. (2026) examine a mandatory cloud expense system at the abstract level. Both concern cloud ERP as a way of delivering the system, and they are about resilience and user acceptance. Neither asks whether the process became easier to change. So the cloud question is being studied, but not the question this thesis needs answered. It may also be that the label used here, cloud and serverless platforms, groups together two different things: cloud delivery of an ERP, which has some literature, and serverless architecture for building process logic around it, which has almost none in this corpus.

The third is that there is no real effect. The absence of evidence cannot support this reading, and this chapter does not adopt it. There is, however, a reasoned argument for a weaker version. Section 3.6 notes that the cloud and serverless literature deals with placement, scaling and cost, which belong to the technical foundation, and has no account of the organisational conditions in Layer 3. If the framework is right that capability alone does not convert into agility, then a platform could be technically excellent and still leave the process as hard to change as before. That is a prediction of the framework, not a finding, and it would be wrong to cite it as support for the framework.

What would separate these readings is a study that varies the deployment model while holding governance and process design constant, or that asks managers whether moving to a cloud or serverless platform changed how quickly they could change a process. Until then, the thesis can say what practitioners should not conclude, which is that these platforms are an established route to agility, and it cannot say what they should conclude.

### 4.4.2 The missing environmental dimension

The environmental part of the TOE classification is empty. No included study tests an environmental condition, such as regulation, competition or institutional pressure, against a process-level outcome (Section 2.5.5). Several reasons may lie behind this, and they are again informative in different ways. Most of the full-text corpus is design science, review or conceptual work, and these designs seldom measure the outside world. The measurement of an environmental effect on one process is also hard, because the effect passes through the whole organisation before it reaches the process. Studies that discuss such conditions appear mostly among the excluded records (Section 2.5.5).

The consequence for the framework is that it makes no environmental claim. The discussion adds a related observation, which is reasoning and not evidence. The definition in Section 3.3 requires that change preserve accountability. In many industries, accountability is partly defined from outside the firm, by auditors, regulators and customers. If that is so, the environment may act through Layer 3 and not as a separate layer. This would explain why environmental studies are hard to find at the process level: their effect may already be counted as governance. The review cannot test the idea, and it is offered as a direction for future work.

### 4.4.3 ERP-anchoredness

Section 3.9 calls the ERP anchor the weakest part of the framework, and the discussion supports that judgement. Of the 18 full-text findings, five mention ERP explicitly: Nguyen et al. (2024) on cloud ERP and resilience, Martins and Belfo (2024) on ERP research and process integration, Gessa et al. (2023) on SME adoption, Dziembek and Turek (2025) on the evolution of ERP towards autonomous management, and Kapkowicz and Wieczorkowski (2026) on an accounts-payable pipeline that produces ERP-ready postings. The other thirteen deal with process agility in settings where the ERP is background or absent.

Chapter One reports a related fact about the search. Only 7 per cent of the retrieved records mentioned an ERP term, because the search strings matched any of their terms and not all of them. That is a weakness of the search and it is disclosed as one. It means the thin ERP evidence is partly an artefact of how the review was run, and partly a feature of a literature that rarely puts the ERP at the centre. The review cannot say how much is which.

Two of the five ERP-specific studies deserve a closer reading, because they point in different directions. Gessa et al. (2023), whose data are customer stories published on a vendor website, find that SME benefits from ERP concentrate in decision quality and process visibility, and not in deliberate agility. Their study was appraised as low in quality, and its source is promotional in nature, so it should be read with care. Even so, it suggests that firms may get the ingredients of agility, such as visibility, without using them to change processes. That connects to the next point. Dziembek and Turek (2025), in contrast, expect the ERP to remain the system of record at every level of autonomy, which supports the anchoring idea but as a conceptual argument.

The practical meaning is that the framework's claim, that the ERP shapes what agility is possible, is an inference from adjacent literature and from the logic of the system of record, and not a finding. It is a reasonable inference. It should be tested by studies that ask how ERP structure, such as data models, customisation or release cycles, limits or enables process change.

### 4.4.4 Exercised and available agility

The framework cannot distinguish agility that is exercised from agility that is only available. The corpus measures capacity, or reports it, and no study observes an organisation choosing not to adapt when it could. The Gessa et al. (2023) result above is the nearest hint: visibility was gained, and deliberate agility was not reported. An unused capability and an absent one look the same in this evidence.

This matters for practice. A manager who reads that a capability is available should ask whether anyone has the authority and the incentive to use it. It matters for research as well, because studies that count capabilities will overstate agility and studies that count changes made will understate it. A study that tracked changes to a process over time, in the way Wijnhoven et al. (2023) did for workarounds, would show which of the two a firm is.

### 4.4.5 What the abstract-level studies add and do not add

Twenty-five of the 43 studies were assessed at abstract level because their full texts could not be retrieved. Section 2.1 states that no finding in Chapter Two rests on an abstract-level study alone where a full-text study addresses the same point. This chapter follows the same rule. The cases where abstract-level evidence carries real weight are P3, where two of the three sources are abstract-level, and P7, where both sources are. The reader should treat those propositions as the most open to revision once the missing texts are read.

## 4.5 The framework applied to an operating situation

The framework has so far been stated in general terms. This section applies it to one situation, to show how a reader could use the four layers and where the evidence behind each step is strong or weak. The situation is built for this purpose. It is not a company, it was not observed in any study, and it does not test the framework. It uses only mechanisms that appear in the reviewed studies, and Table 4.1 states how strong the evidence is at each step.

### 4.5.1 The situation

A manufacturing company sells made-to-order goods. Its order-to-cash process runs on an ERP. A customer has a confirmed order, and then asks to change the quantity and bring the delivery date forward by a week. The change reaches the sales order first. It then affects stock availability, purchasing of materials, production planning, the warehouse, transport booking and finally the invoice. Every step must stay consistent with the others, prices and credit limits must still hold, and the company must be able to show afterwards who agreed to what.

The question for this thesis is not whether the company is quick. It is whether the process can take the change without breaking, can notice what the change touches, and can revise how the order is handled, while keeping its records correct and its decisions accountable. This is the definition in Section 3.3 applied to a single event. Figure 4.1 shows the chain of steps and the layer of the framework that applies to each.

![Figure 4.1. A confirmed customer order is changed, read through the four layers of the framework. This is an illustrative scenario built from mechanisms in the reviewed studies. Source: author's own conceptualisation.](fig/fig_4_1_scenario.png){width=6.0in}

### 4.5.2 Reading the situation through the layers

**Table 4.1. The changed order read through the framework**

| Step | What has to happen | Layer and proposition | Evidence in the review | Where the evidence stops |
|---|---|---|---|---|
| 1. Record the change | The sales order is amended without breaking prices, credit limits or the audit trail | Layer 1, P1 | Andrews et al. (2021): data-centric engines can change a running process and rebuild a consistent state. Moderate confidence. | Shown in a prototype, not in an ERP in daily use |
| 2. Reach the other steps | Stock, purchasing, production, warehouse and transport learn of the change in time | Layer 2, P2 and P3 | Seiger et al. (2022) and Behrendt et al. (2026): events reach planning when event handling is kept separate from process logic. Ofoeda et al. (2024): integration helped because partner and process arrangements changed. | One setting each. The condition of separation is argued, not tested |
| 3. Propose a revised plan | A planner or a software agent proposes new dates and quantities | Layer 2, agent orchestration | Skolik et al. (2026) demonstrate adaptation against a baseline in a meter-to-cash process. Kapkowicz and Wieczorkowski (2026) produce ERP-ready postings in an accounts-payable pipeline. | Demonstrations. Nothing shows this works across seven connected processes in operation |
| 4. Approve and record | Someone with authority accepts the revised plan, and the reason and the change are logged and can be reversed | Layer 3, P4 | Calvanese et al. (2026) and Kumar et al. (2026) treat this as core. Kapkowicz and Wieczorkowski (2026) build control into the pipeline. | No study compares the same process with and without it |
| 5. Explain the change | Planners and customer service can see why the plan changed | Layer 3, P5 | Crespo Márquez and Gómez Fernández (2026): each revision comes with a readable justification. | One domain, one prototype |
| 6. Use the new route | People follow the revised plan and do not work around it | Layer 3, P6 | Márquez and Gómez Fernández (2026): prerequisites before each stage, stalled adoption otherwise. Wijnhoven et al. (2023): workarounds are routine. | A literature that seldom reports failure |
| 7. Learn from the outcome | What was done by hand or by exception feeds back into the process model | The loop | Wijnhoven et al. (2023): the executed process shows the residue of earlier adaptations. | One small company |
| Hosting | Where the system runs | Not placed (P7) | None | No evidence on agility |

### 4.5.3 Two routes through the same event

Consider two versions of the company. They run the same ERP and have the same integration tools and the same software for proposing revised plans. They differ only in Layer 3.

In the first, the company has the capability and little else. The tool proposes a revised plan and pushes it into planning. Nobody has been told who may accept a change of this size, so planners accept or ignore it as they see fit. Nobody can see why the tool chose the new dates. Planners who distrust it keep their own spreadsheets and re-enter the dates by hand. Some changes reach the warehouse by the system and some by phone. The ERP's records and the real plan drift apart, and the next change starts from a worse place. This is the pattern that Section 2.6 and P6 describe: capability present, conditions absent, adoption stalled, with workarounds as the visible sign.

In the second, the company has the same capability and has also set the conditions. Changes below a set value are accepted by the planner on duty and larger ones by a named manager. Every accepted change carries a reason and can be reversed. Planners were involved in setting this up and were trained, and the tool was first used on a single product line. The same event is absorbed, the downstream steps are told, and the record shows who agreed. In the vocabulary of the definition, the process absorbed the deviation, noticed what it touched and revised its own execution without losing integrity or accountability.

These two stories are what the framework would predict. They are not observations. No included study follows an event through all seven steps, and no study compares two firms that differ only in Layer 3. The scenario is useful because it shows what such a comparison would look like, which is the first of the four tests in Section 3.8, and not because it shows that the prediction is right.

### 4.5.4 What the scenario cannot show

The scenario was written after the framework and from the same studies, so it cannot confirm it. A reader who disagrees with a proposition can write a different story that is equally consistent with the evidence. The scenario also leaves out the effects of company size, industry and ERP vendor, because the corpus gives little to say about them. It leaves out hosting, because the review found nothing on its effect. It is retained because it makes the framework easier to use and its gaps easier to see.

## 4.6 Practitioner claims compared with the findings

The review used peer-reviewed studies only. Vendors and consultancies, however, make strong claims about the same subject, and these claims shape what organisations expect and buy. This section places a small number of those claims next to the findings, to see where they agree, where they go further than the evidence, and where they address a different question.

### 4.6.1 How the sources are used

Grey sources are kept apart from the evidence base. They are never used to support or reject a proposition. Each is labelled by type, because a vendor product page, a vendor press release, a consultancy article and an analyst press release have different purposes. Six sources were retrieved and read for this section, and they are listed in a separate block at the end of the reference list. The retrieved text of some pages was cut short, so the comparison uses only the passages that were seen. They do not exhaust the practitioner material, and they were chosen because they address ERP and agents directly and come from the firms most associated with the topic.

Three cautions apply. Vendor statements describe what a product is intended to do. The consultancy article and the analyst release describe a view, supported in part by surveys whose samples are described only briefly. Relationships between the sources also matter: the Oracle announcement quotes executives of Accenture, Deloitte, KPMG and PwC about the product (Oracle, 2026), and the Deloitte article uses SAP and Oracle products as its examples (Rowan et al., 2026). That does not make any statement wrong. It means they are not independent of one another.

### 4.6.2 The comparison

**Table 4.2. Practitioner claims and the review findings**

| Claim in circulation | Source and type | What the review found | Reading |
|---|---|---|---|
| Agents reliably carry out multi-step tasks across systems, and processes can adapt in real time | SAP (n.d.), vendor product page. SAP (2026), vendor reference architecture. Oracle (2026), vendor press release | Agent orchestration is shown to work in single-setting demonstrations. Whether it works in an operating ERP landscape is not established (Section 2.4.5). Skolik et al. (2026) report better adaptability with less predictability. | The claim goes beyond the evidence. SAP's own architecture page says some components are not yet generally available (SAP, 2026). The product page also states a time saving of up to 75 per cent on multi-step workflows. The figure carries an asterisk whose footnote was not visible in the retrieved page, and it concerns time saved and not agility. |
| Governance, oversight and traceability are built in | SAP (n.d.): high-risk processes need explicit approval and activity is logged. Oracle (2026): observability, auditability and human oversight | P4 and P5: autonomy needs a layer that authorises, records and explains, and that layer is partly organisational. | Agrees in direction. Tools for logging and permission are useful parts of Layer 3. They do not settle who is accountable for a change or whether people will use the route, which the findings treat as the harder part. |
| ERP stays the system of record, with a rigid core and agents in a flexible layer around it | Deloitte, Rowan et al. (2026), consultancy article | P1 and Dziembek and Turek (2025) agree that the ERP remains the system of record. P1 also says agility depends on where process logic resides. | Agrees on the anchor, with a possible tension. If rules and workflows stay rigid in the core, the flexibility the article describes is in access and insight, and not in revising how the process runs. The two meanings of agility should not be mixed. |
| Most organisations are held back by legacy integration, data and governance, and few have agents in production | Deloitte, Rowan et al. (2025), consultancy report. The report cites its own survey: 11 per cent in production | P6: where conversion conditions are absent, adoption stalls. Márquez and Gómez Fernández (2026) call this pilot purgatory. | Consistent with P6. The number is a survey figure and describes one year and one sample. It is not a measure of agility. |
| More than 40 per cent of agentic projects will be cancelled by the end of 2027 because of cost, unclear value or inadequate risk controls | Gartner (2025), analyst press release | P6 and P4 point the same way. | A prediction and not a measurement. Gartner also describes "agent washing" and says only about 130 of the thousands of vendors are real (Gartner, 2025). |
| Cloud adoption is rising, which suggests ERP migration to cloud platforms | Deloitte, Rowan et al. (2026), consultancy article | P7: no evidence on whether cloud or serverless hosting makes a process easier to change. | The article infers migration from spending forecasts and says nothing about agility. It neither supports nor weakens P7. |

### 4.6.3 What the comparison shows

Three things stand out.

First, the practitioner material and the review agree on the direction of the main finding. Both place governance, data readiness and adoption conditions at the centre of whether agents deliver anything. That agreement is worth little as proof, because the studies in the review and the practitioner sources are partly about the same fashionable topic and may repeat each other. It is worth something as a signal that the framework is not out of step with how practitioners describe the problem.

Second, the practitioner material runs ahead of the evidence on effectiveness. Claims about reliable multi-step execution and real-time adaptation are stated as present facts. In the review, such claims are demonstrations in single settings. The vendor's own reference architecture is more careful than its product page, because it states that components are still being released. A reader can usefully treat the more detailed technical document as the better guide.

Third, the sources restate each other. The Deloitte report attributes to Gartner the claim that over 40 per cent of agentic projects will fail by 2027 because legacy systems cannot support them. The Gartner release gives cost, unclear value and inadequate risk controls as the reasons, and mentions legacy integration only as a difficulty (Rowan et al., 2025; Gartner, 2025). That is a small change, but it shows how a claim can drift as it is repeated, and why the original source should be read.

On the question of Joule, which prompted this comparison, the position is as follows. This review did not study Joule or any other single product. Joule is an instance of the agent orchestration family in Layer 2. The review's finding for the family is that it is feasible and not yet shown to be effective. Whether Joule or a similar product makes a given process more agile depends on Layer 3, meaning the authority, explanation and readiness arrangements around it, and on the process itself. The thesis does not claim that Joule fails or succeeds.

## 4.7 Implications for theory

The thesis does not offer a new theory. It offers a way of relating existing ones, and three points follow from the discussion.

The first concerns the construct. Four accounts of process agility coexist in the literature, and each describes one side of the same gap between what technology offers and what organisations achieve. The framework treats them as four facets of one construct, and the definition in Section 3.3 adds the ERP and accountability to it. The cost of this move is that it rests on an inference about the ERP (Section 4.4.3), and the benefit is that it gives later studies one statement to test or reject.

The second concerns the separation of capability from conversion. This is the part of the framework most likely to be useful beyond ERP research. Section 4.2 shows that it can explain why the same technology gives different results, and Section 4.5 shows that it can be applied to a concrete event. It also gives a reading of the vendor and consultancy material that does not depend on taking sides.

The third concerns the theories themselves. Social systems theory proved useful because it explains workarounds as a failure of translation between two rationalities, and not as misbehaviour. Business process management supplied the unit of analysis. TOE sorted the findings and nothing more, and its empty environmental dimension is a finding in its own right. Dynamic capabilities could not be used for want of firm-level measures. These judgements apply to this corpus only. A different corpus, with firm-level measures, might support a different choice.

## 4.8 Implications for practice

The implications are stated as hypotheses drawn from the evidence, not as tested advice. They are ordered by the sequence in which a manager might meet the questions.

1. Ask where the process logic sits before asking what the system can do. If the process cannot be changed while it runs without breaking, a richer toolset will not help (P1).
2. Decide who may approve a change, and of what size, before any software proposes one. The governance question comes earlier than the technology question (P4).
3. Make changes visible and reversible. A change that nobody can trace or undo has made the process harder to govern, whatever it did for speed (P4 and P5).
4. Start with one process and set the prerequisites, including data, roles and training, before widening the use (P6).
5. Ask the vendor what is generally available today and what is planned. The reference documents are usually more precise than the product pages (Section 4.6.3).
6. Do not treat hosting as an answer. The review gives no basis for expecting a cloud or serverless platform, by itself, to make a process easier to change (P7).
7. Check whether available agility is used. Capability that nobody is authorised or motivated to use does not show up as agility (Section 4.4.4).

## 4.9 Summary of the chapter

Technology determines what an ERP-supported process could do, and the organisational conditions decide what it does. The supported propositions suggest that this holds for the way processes are built, for the way they are connected and, most strongly, for the way changes are governed. Where the evidence runs out, the chapter discussed the gap and did not just label it: the cloud question may be unstudied, studied under other labels, or empty, and the review cannot say which. The environmental dimension is empty, ERP-anchoredness is inferred, and exercised agility cannot be told from available agility. A scenario built from the studies showed how the framework might be used, without confirming it. Practitioner claims agree with the findings on direction and go beyond them on effect. Chapter Five states what the thesis contributes and where the next studies should look.
