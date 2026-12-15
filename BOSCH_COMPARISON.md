# Bosch EAM comparison register

[Program home](README.md) · [Resource library](RESOURCE_LIBRARY.md) · [Validation](VALIDATION.md)

Bosch examples make abstract concepts recognizable. Each comparison must answer: **what does TOGAF mean, what does the source actually say, and where does the analogy stop?** The running multi-plant case is fictional. It is not a description of a Bosch project.

## Retrieved full-page evidence

Reviewed **2026-12-15**, space **EAM**. Version dates below are the pages' last-modified dates returned by Docupedia, not a claim that every statement is current operational policy. Summaries are limited to retrieved text; embedded images, videos, and attachments were not independently examined.

### B1 · EAM Architecture Tool Overview

[Open Docupedia page 2045553337](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=2045553337) — **version 16, modified 2022-04-14**. Full storage content retrieved.

**Source evidence:** the opening paragraph says to clarify the architecture's goal based on viewpoints before selecting a tool. The Architecture Tools table describes LeanIX as an architecture artifact repository, with ABBs, SBBs, and applications; draw.io is described as supporting documentation and publishing within Docupedia. It emphasizes that expertise, rather than the tool, produces architecture.

**TOGAF connection:** stakeholder concerns guide viewpoints and views; a repository supports shared architecture assets and reuse. A documentation platform, modeling tool, and portfolio repository can play different roles in an enterprise repository ecosystem.

**Limit:** this is a 2022 overview. It does not establish current governance approval chains, all inventory fields, or every division's tooling rules. Do not generalize its tool table into an exam requirement or assume Docupedia itself is the application inventory.

**Use in Weeks 1, 2, 4, 5, 8:** sketch which information belongs in a portfolio record, a model, a decision log, and published architecture documentation. For two stakeholders, justify two views before choosing drawing tools.

### B2 · Application Portfolio Management (APM)

[Open Docupedia page 5318686207](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=5318686207) — **version 21, modified 2025-09-17**. Full storage content retrieved.

**Source evidence:** the “Decisions, based on Data” section lists information needed about applications: what exists, who uses it, purpose, cost, application/data connections, underlying technology components, and functions without digital support. It emphasizes accurate/current data and states that Bosch uses SAP LeanIX to support APM. Part of the page is attributed to external LeanIX explanatory material; its generic examples are not independently verified Bosch deployments.

**TOGAF connection:** baseline architecture evidence, business alignment, cross-domain dependencies, options, value/cost analysis, consolidation, and change impact. Good data supports architecture decisions; an inventory alone is not the whole architecture.

**Limit:** this page does not define an exact Bosch scoring model, migration funding sequence, security exception workflow, or quality-gate timetable.

**Use in Weeks 3–8:** imagine two fictional service-parts applications supporting the same capability. Before recommending retirement, establish users, costs, data dependencies, technology dependencies, risks, business impact, and the value of the replacement. Then design staged transitions and monitoring.

## Eight-week comparison map

| Week | TOGAF concept | Sourced comparison | Learning task |
| --- | --- | --- | --- |
| 1 | Capability, repository, governance evidence | B1 separates repository and publishing tool roles | Assign information ownership in your fictional repository map |
| 2 | Concerns → viewpoints → views | B1 starts with the goal and viewpoints | Show plant operations and finance different views of the same initiative |
| 3 | Business capabilities and gaps | B2 asks about functions without digital support and application purpose | Identify a business gap before proposing software |
| 4 | Data/application dependencies and requirements | B2 lists application/data connections | Trace a changed data requirement across applications |
| 5 | Technology dependencies and reuse | B1 building blocks; B2 underlying IT components | Assess a platform option and its residual risk |
| 6 | Work packages and transitions | B2 cost, usage, dependency, and rationalization questions | Propose staged consolidation; transition design is your application |
| 7 | Migration priorities and impacts | B2 accurate/current evidence for decisions | Validate users/dependencies before scheduling retirement |
| 8 | Governance evidence and change | B1 shared artifacts; B2 information freshness | Identify records to update after an approved change |

## Located pages awaiting full-content verification

Search results establish that these pages exist; their titles alone do **not** establish their recommendations. Retrieval of the principles page was rate-limited (HTTP 429); early space lookup also timed out. Use these as follow-up reading, not verified evidence.

| Candidate | Link | Status |
| --- | --- | --- |
| Bosch Enterprise Architecture Principles | [1284649099](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=1284649099) | Located; full-page retrieval rate-limited |
| Change Log “Bosch Business Capability Map” | [574412405](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=574412405) | Located; body not retrieved |
| Architecture Principles Questionnaire for IT Activities | [1352112974](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=1352112974) | Located; body not retrieved |
| Governance of Process Management and relation to EAM | [3132179658](https://inside-docupedia.bosch.com/confluence/pages/viewpage.action?pageId=3132179658) | Located; body not retrieved |

## Corrections to the original comparisons

| Earlier assertion | Evidence status and action |
| --- | --- |
| Application inventory lives centrally in Docupedia | Corrected: B1/B2 identify LeanIX repository/APM roles and Docupedia publishing support |
| Divisional independence, exact business/IT owner fields, initiative registration workflow | Unverified; replaced with sourced comparisons |
| Standard L1/L2 Bosch capability catalog details | Not established by full-page evidence; fictional maps are labeled accordingly |
| Required Active/Retired/In Evaluation states and Kafka/REST field requirements | Unverified; not taught as Bosch policy |
| TPM standard Azure services and a mandatory divisional-board dispensation route | Unverified; use a hypothetical standards exception for learning |
| Strategic Fit/Technical Fit/Cost as exact required fields | Unverified; use TOGAF value/effort/risk concepts |
| Controller/PMO/steering committee funding sequence | Unverified; study TOGAF collaboration without asserting a Bosch approval chain |
| Mandatory LDAP/OAuth schemas, fixed quality gates, all stack changes trigger an EAM Change Request | Unverified; source-specific evidence is needed |

## Reusable comparison card

For an example you encounter at work, record: TOGAF concept; Docupedia page ID/title; version/date; exact section; a short supported paraphrase; similarity; difference; evidence required to apply it; and a scenario-specific recommendation. If a link is inaccessible, mark it **unverified** and continue with the local TOGAF source.
