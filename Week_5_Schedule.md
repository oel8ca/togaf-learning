# Week 5 Study Guide: Phase D: Technology Architecture & Security

[← Previous week](Week_4_Schedule.md) · [Program home](README.md) · [Resource library](RESOURCE_LIBRARY.md) · [Next week →](Week_6_Schedule.md)

## This week's route — platforms, risk, and cross-cutting security

**Goal:** justify technology changes against business/application/data needs, standards, security concerns, and lifecycle cost. Budget **9 hours**.

### Daily sessions

- [ ] **Day 1 · 90 min:** Read Foundation M3 §3.14 and Practitioner M4 §§4.7–4.9. Define baseline/target technology services, constraints, gaps, and roadmap candidates; trace them to Week 4's requirements. **Open:** [F3 §3.14 · Phase D, p. 49](resources/Course_Slides/TOGAF-EA-Foundation-M3.pptx.pdf#page=49) · [P4 §§4.7–4.9 · Technology and outputs, p. 36](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf#page=36) · [Requirements register](STUDY_WORKBOOK.md) · [C/D architecture template](resources/TOGAF%20Standard%2C%2010th%20Edition%20Template%20Deliverables/Phase%20D%20-%20Technology%20Architecture/).
- [ ] **Day 2 · 90 min:** Read Practitioner M1 §§1.8–1.10 and M4 §4.2. Explain security and uncertainty across every domain; distinguish risk appetite, initial risk, mitigation, residual risk, and acceptance by the risk owner. **Open:** [P1 §§1.8–1.10 · Security/uncertainty, p. 34](resources/Course_Slides/TOGAF-EA-Practitioner-M1.pptx.pdf#page=34) · [P4 §4.2 · B/C/D security, p. 12](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf#page=12) · [Risk register](STUDY_WORKBOOK.md).
- [ ] **Day 3 · 75 min:** Read G152 §§4–5.5 and Practitioner M8 §8.19. Compare business trust/risk, data/application security services, and technology controls. Reuse approved patterns while demonstrating requirements are met. **Open:** [G152 §§4–5.5 · Contents entry point](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=410) · [P8 §8.19 · Risk assessment, p. 88](resources/Course_Slides/TOGAF-EA-Practitioner-M8.pptx.pdf#page=88).
- [ ] **Day 4 · 90 min:** Read Foundation M4 §§4.7–4.9. Assess interoperability, transformation readiness, and architecture risks. Compare two platform options on value, total cost, operational impact, dependencies, and residual risk. **Open:** [F4 §§4.7–4.9 · Interoperability/readiness/risk, p. 28](resources/Course_Slides/TOGAF-EA-Foundation-M4.pptx.pdf#page=28) · [Workbook · Compare options and risk](STUDY_WORKBOOK.md).
- [ ] **Day 5 · 90 min:** Complete Learning Studies Situation 5-3. Use B2's IT-component dependency information and B1's reusable building-block repository as comparison points. Draft a hypothetical exception with owner, scope, compensating controls, expiry, and review date. **Open:** [LS Situation 5-3, p. 66](resources/LS-2025-SB.pdf#page=66) · [Bosch B2 · Application dependencies](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=5318686207) · [Bosch B1 · Reuse/tool roles](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=2045553337) · [Comparison evidence limits](BOSCH_COMPARISON.md) · [Workbook](STUDY_WORKBOOK.md).
- [ ] **Day 6 · 105 min:** Do 20 cumulative closed-book recall questions (target 16/20); explain B/C/D's common steps without notes. The existing Week 5 scenario is actually **Phase E risk/security**: use it as preparation for Week 6, not as the Phase D checkpoint. **Open:** [Part 2 Q1 · Week 5 scenario, p. 5](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Question%20Book.pdf#page=5) · [Answer Book · After answering](resources/TOGAF_EA_Part_2_Practice_Test_Paper_Nov/TOGAF%C2%AE%20EA%20Part%202%20-%20Answer%20Book.pdf) · [P4 common steps · Check after recall](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf#page=4) · [Week 5 focus drill](EXAM_STRATEGY.md) · [Error log](STUDY_WORKBOOK.md).
- [ ] **Day 7:** Rest or repair gaps. **Open:** [Calendar · Backlog](STUDY_CALENDAR.md) · [Workbook · Risk and weak topics](STUDY_WORKBOOK.md).

### Completion evidence

Produce a technology-service view, option comparison, technology gap list, and risk register with initial/residual assessments and named risk owners. Record how each security requirement is satisfied and tested. Update the requirements impact table and Architecture Definition using the supplied C/D template.

**Foundation checkpoint:** explain Phase D, interoperability, readiness, and risk terms. **Practitioner checkpoint:** recommend a stakeholder-approved change using cross-domain costs, benefits, and evidence; distinguish accepting an authorized exception from silently changing a standard.

### Verified reading route and Bosch comparison

Use **F3, F4; P1, P4; P8 §8.19; LS** via the [library](RESOURCE_LIBRARY.md). Read **G186 §6.3**, **G152 §§4–5.5**, and the relevant ADM Phase D text in BoK Set 1. Bosch **B1/B2** establish repository reuse and application-to-technology dependencies. Specific TPM mandates, standard cloud vendors, and a divisional dispensation approval route remain **unverified**; your exception is a learning example.

### Foundation retrieval prompts

1. What distinguishes a technology service requirement from a product choice?
2. Is security limited to Phase D? Explain with one example per domain.
3. How does risk appetite differ from residual risk?
4. What evidence supports a standards exception?
5. How do you know a technology gap is worth closing?

### Exam-priority review — risk is cross-cutting

**Official emphasis:** Techniques is **15%** and ADM is **35%** of Foundation; the official plan does not publish a security-specific quota. Practitioner scenarios may cross topic areas. Within Day 6, use the Week 5 drill in [Exam focus and research](EXAM_STRATEGY.md): distinguish appetite/initial/mitigated/residual risk and trace one concern through B/C/D and onward into E/F/G. Explain why a product name or training-only response cannot substitute for addressing the stated architecture risk. Revisit one Concepts error and one Techniques error.

**Direct references:** [P4 B/C/D security](resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf#page=12), [P5 E/F/G security](resources/Course_Slides/TOGAF-EA-Practitioner-M5.pptx.pdf#page=4), [G152 contents](resources/TOGAF-EA-BoK/TOGAF-EA-BoK-Set-Distr2.pdf#page=410), [F4 risk](resources/Course_Slides/TOGAF-EA-Foundation-M4.pptx.pdf#page=37).

<!-- legacy-notes -->

## Supplementary notes and previously selected practice

## 🗺️ Progress Checklist
To track your learning, check off the following topics as you cover them:

- [ ] Review Technology Portfolio Management (TPM) and Standards Library
- [ ] Incorporate risk and security considerations across ADM Phases B, C, and D
- [ ] Assess initial vs. residual risk levels & construct a Risk Mitigation Plan
- [ ] Conduct Technology Architecture Gap Analysis and define infrastructure standards
- [ ] Draft a hypothetical standards exception; verify Bosch's actual approval process before using it operationally

---

## 🎨 Architecture & Phase Design Visuals
Below is the master TOGAF ADM Cycle and your specific phase design layout for this week:

### **TOGAF ADM Master Cycle Design**
![TOGAF ADM Cycle](togaf_adm_cycle.png)

### **Week 5 Specific Phase Design (Drawn from Official Slide Materials)**
![Week 5 Phase Design](phase_d.png)

---

## 📖 1. Study Content (Read)
**Phase D (Technology Architecture)** defines standard infrastructure platforms, middleware services, operating systems, networks, and physical deployments required to host application and data components.

### Security and Risk Considerations (ADM Phases B to D)
Security is a cross-cutting concern that must be addressed at every stage:
* **Phase B (Business):** Covers business-level trust, risks, and organizational controls.
* **Phase C (Information Systems):** Focuses on functional security services and classifications of data/applications.
* **Phase D (Technology):** Addresses technology security mechanisms and controls. Reuse suitable patterns and tailor documentation to the concern, while retaining evidence that security requirements are satisfied.
* **Risk Mitigation Plan:** Records responses, owners, actions, and residual exposure. Risk appetite is willingness to accept risk, not the measurement of a mitigation. Parallel systems and redundancy are possible treatments only when justified by the risk and context.

---

## 📚 2. Body of Knowledge (BoK) Reading Reference
To perform a deep-dive into the concepts studied this week, read the following official TOGAF® Standard publications from your learning library:

* **Primary BoK Guide:** **TOGAF® Series Guide: Integrating Risk and Security within a TOGAF® Enterprise Architecture (G152)**
  * *Recommended Reading:* Chapter 4 and §§5.3–5.5 for Phases B–D; §§5.6–5.8 for the forward-looking scenario below.
* **Secondary BoK Guide:** **TOGAF® Series Guide: A Practitioners' Approach to Developing Enterprise Architecture Following the TOGAF® ADM (G186)**
  * *Recommended Reading:* §6.3 (Phases B, C, and D – Developing the Architecture).
* **Course material:** `resources/Course_Slides/TOGAF-EA-Practitioner-M4.pptx.pdf` and `TOGAF-EA-Foundation-M4.pptx.pdf`.

---

## 🌐 3. EAM Bosch Comparative Source
Use B1/B2 and the evidence-qualified comparison above. The original TPM, Azure-standard, and divisional Architecture Board approval claims have not been verified from full page content.

---

## ✍️ 4. Scenario-Based Practice Exercise (Grounded from Practice Test)
Test your understanding of the concepts covered this week by analyzing the following official TOGAF exam scenario and selecting the best response.

### **Scenario Practice:**
Your role is that of a Senior Architect in a multi-national consumer goods company. The company 
operates production facilities in over 20 countries and sells its products globally. It has three divisions that 
operate independently. An Executive Vice-President heads each of the divisions. Traditionally, each 
division has acted independently with few shared customers or suppliers. They were expected to share 
financial and human resource information from the corporate headquarters. 

A consultancy firm has proposed a realignment that will enhance sharing of product information across 
the divisions. The implementation of this strategic realignment will require the development of integrated 
customer information systems and product information systems. 

The company has a mature Enterprise Architecture practice and uses the TOGAF Standard as the basis 
for its method and deliverables. The Enterprise Architecture program is sponsored by the CIO. 

4 Note that at the time of publication this pass mark is the same as the live TOGAF Enterprise Architecture Part 2 Examination; 
however, it is recommended to consult The Open Group certification website for the latest information on examination pass 
marks. 

A Statement of Architecture Work has been approved, and the Enterprise Architecture team has obtained 
the agreement of key stakeholders to develop a Target Architecture to prove whether the proposal will 
yield the benefits claimed. A set of domain architectures has been approved, with a set of gaps identified. 

At the most recent meeting of corporate Executive Management which includes all the divisions, a 
concern was raised about the risk and security related to this change across the divisions where customer 
and product information will now be shared. 

Question 

Refer to the Scenario. 

You have been asked to recommend an approach to address the concerns raised. Based on the TOGAF 
Standard, which of the following is the best answer? 

A.  You recommend that sufficient security training and awareness is provided to the implementation 
team to ensure correct deployment, configuration, and operations of the new systems. Risk 
mitigation activities should be conducted in the Technology Architecture phase to determine the 
implementation organization’s risk appetite; that is, their attitude towards risk. Based on that, if 
the organization is not willing to accept the level of risk, then you recommend they put in place a 
set of parallel systems to mitigate the risks. 

B.  You recommend defining the Architecture Roadmap and evaluating the security and risk impacts 
for the gaps being addressed. You will determine the value, effort, and risk associated with each 
change and work package. You will ensure that the stakeholders’ security and risk concerns are 
addressed. You will ensure that the work packages deliver value that includes measures related 
to security and risk. You would develop a Risk Mitigation Plan to address risks that might appear 
because of the new architecture. 

C.  You recommend iterating through the Architecture Development Method (ADM) to the 

Architecture Vision phase, and classifying the risks in terms of time, cost, and scope. This will 
enable you to ensure that risks with particular types of impact are managed by the right 
individuals. You would then ensure that the Architecture Contracts issued in the Implementation 
Governance phase address those initial risks and include adequate risk monitoring actions to 
confirm they have been addressed. 

D.  You recommend that the migration activity be secured and include both a risk assessment and a 

Risk Mitigation Plan. This would include a risk classification scheme and completion of 
worksheets for risk assessment. This will enable you to assess the risks associated with the 
proposed business transformation. The migration planning should include a security impact 
analysis. You then ensure that the initial level of risk is well understood before issuing the 
Architecture Contracts.

---

## 🔑 5. Answer Key & Detailed Rationale
Once you have made your choice, review the official evaluation below to understand how the gradient scoring applies and why each option is ranked as it is.

Topic 

Risk and Security Considerations for Architecture Implementation 

Scenario 

Subject(s) 

G152 §5.6, §5.7, §5.8, LU 5, LO 5.1 

Rationale 

Most Correct 

B 

It is important that the candidate can explain the risk and security considerations 
when identifying opportunities and solutions, migration planning, and 
implementation governance. How the risks associated with an architecture 
activity can be identified, categorized, and mitigated. 

This is the best answer. The development is in ADM Phase E. It summarizes the 
approach recommended in §5.6 of the TOGAF Series Guide: Integrating Risk 
and Security within a TOGAF Enterprise Architecture. It recognizes that risk has 
to be evaluated in drawing up the Architecture Roadmap, ensuring that the 
stakeholders’ security and risk concerns are addressed, and that the work 
package deliverables include measures related to risk and security. The Risk 
Mitigation Plan is an appropriate specific deliverable. 

Second Best 

D 

This choice is less correct since it omits evaluation of the security and risk 
impacts in drawing up the Architecture Roadmap. It also omits explicit reference 
to the stakeholders’ concerns relating to risk and security. 

Third Best 

C 

Distracter 

A 

The TOGAF Standard does recommend conducting risk classification in Phase 
A; however, the classifications being proposed do not address the concerns 
being put forward. This answer does not address security, the mitigation of risks, 
or residual risk assessment for the proposed architecture, instead focusing on 
Implementation Governance which is likely too late. 

This answer is incorrect. Providing training to the implementation team does not 
address inherent issues in the architecture development. Training, if applicable, 
should also apply to users of the systems and not just the implementers. Risk 
mitigation does not measure an organization’s risk appetite (willingness to 
accept risk, etc.). The TOGAF Standard also does not recommend such an 
activity as part of Phase D. Putting in place a parallel solution would seem 
excessive and have its own risks.

*Mark this week's checklist as complete once you have mastered these concepts.*
