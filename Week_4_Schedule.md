# Week 4 Study Guide: Phase C: Information Systems Architectures (Data & Applications)

[← Previous week](Week_3_Schedule.md) · [Program home](README.md) · [Resource library](RESOURCE_LIBRARY.md) · [Next week →](Week_5_Schedule.md)

## This week's route — follow information and requirements

**Goal:** connect application/data changes to business gaps, manage requirements across phases, and distinguish architecture specifications from solution choices. Budget **9 hours**.

### Daily sessions

- [ ] **Day 1 · 90 min:** Read Foundation M3 §3.13 and Practitioner M4 §§4.5–4.6. Describe data entities, ownership, application services, interfaces, and dependencies in the running case; relate each to Week 3's business needs. **Open:** [F3 §3.13 · Phase C, p. 45](resources/Course_Slides/TOGAF-EA-Foundation-M3.pptx.pdf#page=45) · [P4 §§4.5–4.6 · Phase C, p. 32](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf#page=32) · [Case and business needs](STUDY_WORKBOOK.md).
- [ ] **Day 2 · 75 min:** Read Foundation M7 §7.2 and Practitioner M8 §8.10. Separate ABBs (required capability/specification) from SBBs (a solution realizing it). Compare application-first and data-first ordering; choose based on scope and dependencies rather than a universal rule. **Open:** [F7 §7.2 · Building blocks, p. 12](resources/Course_Slides/TOGAF-EA-Foundation-M7.pptx.pdf#page=12) · [P8 §8.10 · ABBs, p. 36](resources/Course_Slides/TOGAF-EA-Practitioner-M8.pptx.pdf#page=36) · [ADM publication contents · Phase C sequencing](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=91).
- [ ] **Day 3 · 90 min:** Read Practitioner M7 in full and PH §1.6 (PDF pp. 19–21). Learn the interaction between phase work and Requirements Management: identify, baseline, prioritize, assess changes, and send impact information back to affected phases. **Open:** [P7 · Requirements Management slides](resources/Course_Slides/TOGAF-EA-Practitioner-M7.pptx.pdf) · [PH §1.6 · PDF pp. 19–21](resources/TOGAF-EA-Practitioner-Course-Handout-v1.0.pdf#page=19) · [Requirements traceability table](STUDY_WORKBOOK.md).
- [ ] **Day 4 · 90 min:** Read Practitioner M8 §§8.15–8.18 and PH §1.12 selectively. Explain content framework, metamodel entities/attributes/relationships, and taxonomy; create a tiny model linking capability, application, data, and requirement. **Open:** [P8 §§8.15–8.18 · Content/metamodel, p. 69](resources/Course_Slides/TOGAF-EA-Practitioner-M8.pptx.pdf#page=69) · [PH §1.12 · Taxonomy/metamodel, p. 37](resources/TOGAF-EA-Practitioner-Course-Handout-v1.0.pdf#page=37).
- [ ] **Day 5 · 90 min:** Complete Learning Studies Situations 5-2 and 8-1. Record a changed data-retention requirement and its business, application, technology, migration, and acceptance impacts. Compare the model with Bosch B2's dependency questions. **Open:** [LS Situation 5-2, p. 60](resources/LS-2025-SB.pdf#page=60) · [Situation 8-1, p. 98](resources/LS-2025-SB.pdf#page=98) · [Bosch B2 source](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=5318686207) · [Impact-assessment templates](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20H%20-%20Architecture%20Change%20Management/) · [Workbook](STUDY_WORKBOOK.md).
- [ ] **Day 6 · 105 min:** Do a 20-question cumulative closed-book drill (target 16/20). Work the existing Week 4 scenario, justify the change's one-time and sustainment cost, then practice finding requirements and building-block guidance in the BoK. **Open:** [Part 2 Q5 · Week 4 scenario, p. 10](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Question%20Book.pdf#page=10) · [Answer Book · After answering](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Answer%20Book.pdf) · [BoK Set 1 · ADM and requirements contents](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr1.pdf#page=91) · [BoK Set 2 · G186 ABBs/requirements contents](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=4) · [Error log](STUDY_WORKBOOK.md).
- [ ] **Day 7:** Rest or catch up. This is a halfway diagnostic, not yet a full-syllabus Foundation mock. **Open:** [Calendar · Backlog](STUDY_CALENDAR.md) · [Workbook · Halfway review](STUDY_WORKBOOK.md) · [Coverage map](COVERAGE_MATRIX.md).

### Completion evidence

Produce a data/application interaction view, an ABB-to-candidate-SBB mapping, and a requirements traceability table linking source → requirement → architecture element → work package → acceptance evidence. Update the Architecture Definition, Requirements Specification, and a Requirements Impact Assessment.

**Foundation checkpoint:** distinguish ABB/SBB, artifact/deliverable, view/viewpoint, and content framework/metamodel. **Practitioner checkpoint:** trace a new requirement through affected ADM phases without treating Requirements Management as a one-time handoff or a separate end-stage project.

### Verified reading route and Bosch comparison

Use **F3, F7; P4, P7; P8 §§8.10, 8.15–8.18; PH; LS** from the [library](RESOURCE_LIBRARY.md). **G186 §§5.1, 5.5, 6.1.1, 6.3** cover repositories, ABBs, requirements, and common development steps. **G217 chapter 4** covers how TOGAF supports digital enterprises; it is not a chapter titled “Information Flow Deficiencies”. Bosch **B2 v21** explicitly calls for current information about application/data connections, usage, cost, and underlying IT components, and identifies SAP LeanIX for APM. Map those relationships to your model.

### Foundation retrieval prompts

1. Why does Phase C include two architectures?
2. How does an ABB constrain an SBB without naming a vendor?
3. Which phases are affected when a requirement changes?
4. How is a taxonomy different from a metamodel?
5. What proves an application/data change addresses a business gap?

### Exam-priority review — content distinctions and requirements impact

**Official emphasis:** Architecture Content is **5/40 (12.5%)** of Foundation; Requirements Management is a named Practitioner area and part of ADM learning. No separate current-exam frequency was verified for individual definitions. Inside Day 6, use the Week 4 drill in [Exam focus and research](EXAM_STRATEGY.md): classify twelve original examples, then trace one changed requirement through all affected domains and implementation evidence. Practice locating a decisive reference rather than searching for an entire scenario answer. Use B2's connections as an example, then explain the generic TOGAF relationship.

**Direct references:** [F7 Architecture Content](resources/Course_Slides/TOGAF-EA-Foundation-M7.pptx.pdf), [P7 Requirements Management](resources/Course_Slides/TOGAF-EA-Practitioner-M7.pptx.pdf), [PH requirements steps](resources/TOGAF-EA-Practitioner-Course-Handout-v1.0.pdf#page=19), [PH repository](resources/TOGAF-EA-Practitioner-Course-Handout-v1.0.pdf#page=22).

<!-- legacy-notes -->

## Supplementary notes and previously selected practice

## 🗺️ Progress Checklist
To track your learning, check off the following topics as you cover them:

- [ ] Review application/data dependencies using the sourced Bosch APM comparison and the fictional case
- [ ] Compare Spewak data-driven vs. application-driven sequences
- [ ] Identify and define functional Application & Data Building Blocks (ABBs)
- [ ] Resolve value chain and information flow bottlenecks
- [ ] Perform Information Systems Gap Analysis and draft Roadmap components

---

## 🎨 Architecture & Phase Design Visuals
Below is the master TOGAF ADM Cycle and your specific phase design layout for this week:

### **TOGAF ADM Master Cycle Design**
![TOGAF ADM Cycle](togaf_adm_cycle.png)

### **Week 4 Specific Phase Design (Drawn from Official Slide Materials)**
![Week 4 Phase Design](phase_c.png)

---

## 📖 1. Study Content (Read)
**Phase C (Information Systems Architectures)** comprises both **Data Architecture** and **Application Architecture**, defining how the enterprise's applications interact and manage data to support business capabilities.

### Information Systems Modeling & Sequences
* **Data-driven sequence (e.g., Spewak EAP):** Recommends developing data models prior to application models.
* **Application-driven sequence:** Focuses on core processes and application interfaces first.

### Key Considerations
* **Information Flows:** Resolving deficiencies in value chains and data synchronizations is critical to improving customer and user experiences.
* **Architecture Building Blocks (ABBs):** Groupings of functional requirements (e.g., 'Customer Profile Integration API') that capture architecture specifications before selection of specific custom or packaged products (Solution Building Blocks - SBBs).

---

## 📚 2. Body of Knowledge (BoK) Reading Reference
To perform a deep-dive into the concepts studied this week, read the following official TOGAF® Standard publications from your learning library:

* **Primary BoK Guide:** **TOGAF® Series Guide: A Practitioners' Approach to Developing Enterprise Architecture Following the TOGAF® ADM (G186)**
  * *Recommended Reading:* §§5.1, 5.5, 6.1.1, and 6.3. Chapter 7 is a strategy walkthrough, not Phase C.
* **Secondary BoK Guide:** **TOGAF® Series Guide: Using the TOGAF Standard in the Digital Enterprise (G217)**
  * *Recommended Reading:* Chapter 4 (How the TOGAF Standard Supports the Digital Enterprise).
* **Course material:** `resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf`, M7, and `TOGAF-EA-Foundation-M7.pptx.pdf`.

---

## 🌐 3. EAM Bosch Comparative Source
Use B2 above. The original exact lifecycle labels, Kafka/REST field requirements, and system-of-record workflow were not verified in the retrieved pages. Use them only as clearly identified hypothetical examples.

---

## ✍️ 4. Scenario-Based Practice Exercise (Grounded from Practice Test)
Test your understanding of the concepts covered this week by analyzing the following official TOGAF exam scenario and selecting the best response.

### **Scenario Practice:**
Your role is a Senior Architect working with the Enterprise Architecture team at a consumer goods firm. 
Historically, the firm has only developed physical goods but has recently commenced on a Digital 
Transformation that enables it to offer digital products. 

Your area of responsibility is the corporate Customer Relationship Management (CRM) Roadmap, where 
you are working on a project which has the scope of extending it to include digital products. Previously a 
review had identified the core motivations for the key stakeholder communities as digital product time-to-
market, customer experience, and driving down sustained cost. 

A review of the Business Architecture has been completed with the key stakeholders. This review 
identified where the current value streams and information flows had created a poor customer experience. 
Changes to the information flows are needed to improve customer experience, and this will require 
changes in activity inside the value streams. 

The Enterprise Architecture team leader has noted that although all the stakeholders agree customer 
experience can be improved, the value streams consume substantial IT resources which drives up the 
costs. 

Question 

Refer to the Scenario. 

The Enterprise Architecture team leader asks what you need to know to address the motivation to drive 
down sustained costs. Based on the TOGAF Standard, which of the following is the best answer? 

A.  You would identify where the Application Architecture, specifically the information system service 
and logical application component, fails to support product time-to-market, customer experience, 
and leads to driving costs up. You would determine the changes to the information flows that will 
enable faster time-to-market, improve customer experience, and drive down sustained cost. 
Finally, you would identify stakeholder priorities for the enhanced business capability, improved 
value stream, and improved information flow. 

B.  You would produce application and data models of the current state of the system. You would 

then develop a Target Architecture model showing how you will enable faster time-to-market and 
drive down sustained cost. You would then create views that describe the changes to the system 
in the context of time-to-market and sustained cost. Finally, you would identify the gaps between 
the current and target to create roadmap components of the things that must be changed. 

C.  You would determine where the Application Architecture and Data Architecture of the systems 

create the information flow problem. You would identify the changes needed to the system to fix 
the information flow. You would look for incremental changes that deliver an improvement to 
customer experience. You would identify what the one-time work and impact would be to reduce 
the sustainment cost. Finally, you will check with the stakeholders if they think the improvements 
in customer experience are worth the one-time and final ongoing cost. 

D.  You would determine where the Application Architecture and Data Architecture fail to support 

product time-to-market, customer experience, and lead to driving costs up. You would focus on 
the logical application components and logical data components. You would identify what 
changes to those components will enable faster time-to-market, improve customer experience, 
and drive down sustained cost. You would determine what work is required to improve the system 
in terms of time-to-market, customer experience, and cost. Finally, you would obtain the priorities 
that the stakeholders place on the application development, data structures, and interfaces that 
improve time-to-market, customer experience, and cost.

---

## 🔑 5. Answer Key & Detailed Rationale
Once you have made your choice, review the official evaluation below to understand how the gradient scoring applies and why each option is ranked as it is.

Topic 

Scenario 

Subject(s) 

Architecture Development; Phase C: Information Systems Architecture 

Architecture Development: what do we need to know to drive down sustained 
costs using Phase C: Information Systems Architecture? 

Rationale 

Applying the Information Systems Architecture concepts. 

Most Correct 

C 

Second Best 

A 

This is the best answer. All changes carry a benefit/value and cost. 
Stakeholders accept a Target Architecture not on a theoretic concept of a data 
model, or a functionality decomposition diagram, but on cost of change and 
expected outcome. You perform architecture analysis to get to these answers. 
This knowledge is used in Phase E to develop a roadmap of work packages and 
dependencies, and in Phase F to develop an implementation plan. 

It is known that the problems in the value stream and information flow create a 
shortfall in expectations. In this case, the shortfall is a poor customer 
experience. To apply Phase C, you need to discover where in the current 
Application Architecture and Data Architecture information systems contribute to 
the deficiency. Correcting the deficiency will require change in the applications 
or platforms. To determine whether the change is acceptable, the stakeholders 
will need to assess the direct and sustainment cost of the change. 

This is the second best answer. You have determined stakeholder priorities for 
business capability, value stream, and information flow, but not for customer 
experience. In this answer you stopped at developing the architecture 
components and did not proceed to analyze actual change. Without this 
information you do not have the information necessary for Phase E to develop a 
roadmap of work packages and dependencies, and in Phase F to develop an 
implementation plan. 

Copyright © 2022-2023 The Open Group, All rights reserved. This document is not to be reproduced or re-sold without express 

Third Best 

D 

Distracter 

B 

This is the third best answer. There is no analysis of information flows which are 
known to have caused the deficiencies in customer experience. This answer 
focuses on logical components and has not considered an actual Target 
Architecture for change. Without this information you do not have the 
information necessary for Phase E to develop a roadmap of work packages and 
dependencies, and in Phase F to develop an implementation plan. Further, you 
have also asked stakeholders for priorities related to Application Architecture 
implementation details. 

This answer is incorrect. The Business Architecture identified value chain and 
information flow deficiencies that created a poor customer experience, which in 
turn led to high sustained costs. This answer jumps to modeling and then 
optimizing the Application Architecture and Data Architecture for time-to-market 
as well as cost. There is no linkage to the value stream and information flow 
deficiencies from the Business Architecture. 

Copyright © 2022-2023 The Open Group, All rights reserved. This document is not to be reproduced or re-sold without express

*Mark this week's checklist as complete once you have mastered these concepts.*
