---
paper_id: "LIT-107"
original_filename: "2026 Artificial Intelligence Readiness of Bacterial Self-Healing Cement-Based Materials Evidence, Design Constraints, and Research Priorities.pdf"
original_relative_path: "papers/2026 Artificial Intelligence Readiness of Bacterial Self-Healing Cement-Based Materials Evidence, Design Constraints, and Research Priorities.pdf"
original_pdf_sha256: "1f0c22a02b7800150e15f4d2e96e9c9c6f7f3bc0eb39391b0d1ca7b3f2332bbe"
title: "Artificial Intelligence Readiness of Bacterial Self-Healing Cement-Based Materials: Evidence, Design Constraints, and Research Priorities"
authors: "Olja Šovljanski, Lato Pezo, Tiana Milović, Luka Mejić, Dragoljub Cvetković, Aleksandra Kardoš Stojanović and Ana Tomić"
year: 2026
journal_or_conference: "Technologies"
doi: "10.3390/technologies14090575"
pdf_page_count: 22
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Review
Artificial Intelligence Readiness of Bacterial Self-Healing

Cement-Based Materials: Evidence, Design Constraints,
and Research Priorities

Olja Šovljanski 1
, Lato Pezo 2
, Tiana Milovi´c 3
, Luka Meji´c 3
, Dragoljub Cvetkovi´c 1,
Aleksandra Kardoš Stojanovi´c 3
and Ana Tomi´c 1,*

1
Faculty of Technology Novi Sad, University of Novi Sad, Bulevar cara Lazara 1, 21000 Novi Sad, Serbia;
oljasovljanski@uns.ac.rs (O.Š.); cveled@uns.ac.rs (D.C.)
2
Institute of General and Physical Chemistry, Studentski Trg 12-16, 11000 Belgrade, Serbia;
latopezo@yahoo.co.uk
3
Faculty of Technical Sciences, University of Novi Sad, Trg Dositeja Obradovi´ca 6, 21000 Novi Sad, Serbia;
tiana.milovic@uns.ac.rs (T.M.); mejic@uns.ac.rs (L.M.); sandra.kardos@uns.ac.rs (A.K.S.)
*
Correspondence: anav@uns.ac.rs

Abstract

Bacterial self-healing cement-based materials (BSHCMs) couple microbial mineralization
with cement-based material design to autonomously seal cracks and potentially restore
durability. However, their performance depends on a complex interaction among bacterial
viability and physiological state, mineralization pathway, carrier and nutrient systems,
calcium availability, matrix chemistry, crack characteristics, moisture, and exposure history.
This review, supported by bibliometric mapping of 805 Scopus-indexed records, examines
these interdependencies through the specific lens of artificial intelligence (AI) readiness.
The mapping revealed six interconnected research themes spanning bacterial mineraliza-
tion, sustainable cement-based systems, matrix chemistry and transport, encapsulation,
durability, and machine learning (ML). AI evidence was classified as directly demonstrated
in bacterial self-healing systems, transferable from adjacent concrete and structural health
monitoring applications, or prospective. Although existing ML studies report high internal
predictive performance, their engineering generalizability remains limited by heteroge-
neous and frequently literature-derived datasets, random train–test partitioning, potential
feature leakage, synthetic data dependence, insufficient uncertainty reporting, and scarce
independent laboratory or field validation. The analysis further shows that sustainability
and economic benefits cannot be assumed from the biological nature of the technology but
must be demonstrated through service life extension relative to the additional burdens of
cultivation, nutrients, carriers, and processing. Advancing BSHCMs toward trustworthy
AI-supported engineering, therefore, requires harmonized and machine-readable datasets,
matched attribution controls, delayed cracking and realistic exposure experiments, explicit
uncertainty and negative result reporting, study-grouped and external validation, and
pilot- to field-scale testing. AI should consequently be regarded not as a substitute for
biological healing, but as a decision support layer whose value depends fundamentally on
the quality, traceability, and transferability of the underlying experimental evidence.

Academic Editors: Manoj Gupta and

Luis Fernando Alarcón

Received: 5 August 2026

Revised: 1 September 2026

Accepted: 9 September 2026

Published: 11 September 2026

Keywords: bacterial self-healing concrete; biomineralization; microbially induced calcium
carbonate precipitation; artificial intelligence readiness; machine learning validation; data
provenance; external validation; functional recovery; experimental standardization; service
life extension

Copyright: © 2026 by the authors.

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed under the terms and

conditions of the Creative Commons

Attribution (CC BY) license.

Technologies 2026, 14, 575
https://doi.org/10.3390/technologies14090575
```

## PDF Page 002

```text
Technologies 2026, 14, 575
2 of 22

1. Introduction

Cement-based composites remain fundamental to modern infrastructure because of
their mechanical properties, availability, versatility, and economic feasibility. However,
cracking represents a major durability issue in reinforced concrete. Even microcracks can
create preferential pathways for water, oxygen, chlorides, sulfates, carbon dioxide (CO2),
and other aggressive agents, accelerating reinforcement corrosion, matrix degradation,
permeability increase, and loss of serviceability [1–3]. Therefore, strategies that reduce crack
propagation, restore watertightness, and delay deterioration are increasingly important
for extending the service life of concrete infrastructure. Self-healing cement-based materi-
als have been proposed as one approach to improve durability and reduce maintenance
demand. In conventional cement-based systems, autogenous healing may occur through
continued hydration of unreacted cement particles, swelling of hydration products, and
abiotic calcium carbonate precipitation within narrow cracks [4]. This process is usually
limited to small crack widths and depends strongly on water availability, crack age, binder
composition, and exposure conditions [5,6]. Bacterial self-healing extends this concept by
incorporating dormant spores or protected vegetative cells that can become activated after
crack formation and water ingress and promote calcium carbonate precipitation within
the crack [1,7,8]. The main mechanism behind bacterial self-healing is microbiologically in-
duced calcium carbonate precipitation. Under suitable conditions, bacterial metabolism can
increase carbonate availability, modify local alkalinity, or accelerate carbonate speciation,
allowing carbonate ions to react with calcium ions and form calcium carbonate (CaCO3)
deposits [9–11]. These mineral precipitates may partially or completely fill cracks, reduce
permeability, limit capillary absorption, and slow the ingress of aggressive substances.
However, bacterial self-healing should not be viewed as a simple additive-based repair
strategy. It is a bioengineered mineralizing process that requires compatibility between bac-
terial physiology, carrier design, nutrient availability, moisture transport, crack geometry,
and exposure conditions [7,12,13].

The practical implementation of bacterial self-healing cement-based materials (BSHCM)
is still limited by several biological and engineering constraints. Fresh cement paste is
characterized by high alkalinity, ionic stress, hydration heat, pore refinement, and lim-
ited availability of water, oxygen, and nutrients, which can strongly reduce bacterial
viability [12,14,15]. For this reason, most systems rely on alkali-tolerant, spore-forming
microorganisms, particularly Bacillus-related species, together with protective carriers or
encapsulation systems [16]. Expanded clay, expanded perlite, silica gel, polyurethane,
alginate beads, hydrogels, microcapsules, coated particles, and air-entrained voids have
been investigated as protective microenvironments for bacterial cells or spores [4,13,17–24].
Nevertheless, these systems may also affect workability, porosity, mechanical properties,
transport properties, cost, and scalability. Thus, bacterial self-healing requires a balance
between biological protection and cement-based material performance. Performance eval-
uation should also move beyond visual crack closure. Surface sealing can be misleading
if internal transport pathways remain open or if the deposited material does not restore
the durability of the cement-based composite. More relevant indicators include water
permeability, capillary absorption, chloride ingress, corrosion delay, mineral distribution
inside the crack, CaCO3 polymorph identification, bacterial viability, and partial recovery
of mechanical properties [5,13,24–26]. These indicators are necessary to distinguish true
bio-mediated healing from autogenous healing, superficial mineral deposition, or tempo-
rary crack filling. From a sustainability perspective, the main potential value of bacterial
self-healing technology lies in service life extension and reduced maintenance demand. If
autonomous crack sealing can delay water and chloride ingress, reduce repair frequency,
and prevent premature deterioration, it may contribute to lower lifecycle impacts of con-

https://doi.org/10.3390/technologies14090575
```

## PDF Page 003

```text
Technologies 2026, 14, 575
3 of 22

crete infrastructure [27]. However, sustainability should not be assumed solely because
microorganisms are used. Bacterial cultivation, carriers, nutrients, encapsulation materials,
and additional processing steps also have environmental and economic burdens [28].

Artificial intelligence (AI) has recently been introduced as a tool for prediction, opti-
mization, crack image analysis, sensing, and decision-making in self-healing cement-based
systems. Machine learning (ML) models can help predict healing performance from vari-
ables such as bacterial type, carrier system, nutrient chemistry, crack width, curing regime,
water to binder ratio, and exposure conditions [29–31]. Deep learning can assist in crack de-
tection and segmentation, while sensor-based models may support monitoring of humidity,
resistivity, acoustic emission, temperature, and healing progress [32,33]. Nevertheless, the
role of AI must be interpreted realistically. AI cannot replace bacterial CaCO3 precipita-
tion, maintain bacterial viability, supply nutrients, etc. Its value is primarily supportive
since it can help identify influential variables, reduce experimental trial and error, rank
promising formulations, and support predictive monitoring [29,30,33]. Despite substantial
progress, the field still lacks harmonized experimental protocols and machine-readable
datasets. Published studies differ widely in bacterial strain, cell or spore concentration,
carrier type, nutrient source, mix design, crack induction method, crack width, crack age,
healing regime, and evaluation metrics. This heterogeneity complicates comparison among
studies and limits the reliability of AI-based models trained on literature data [15,30,34].
Recent reviews have summarized bacterial healing mechanisms, microbial viability, encap-
sulation strategies, mechanical and durability performance, and broader data-driven trends
in BSHCMs [1,15]. The distinct purpose of the present review is, therefore, to evaluate
BSHCMs through an AI-readiness lens: which biological and material variables must be
measured before data-driven models become meaningful; which AI claims are supported
by direct BSHCM evidence; which methods are transferable from adjacent fields; and
which applications remain prospective. In addition, the review examines how validation
strategy, uncertainty, attribution controls, and domain shift affect the credibility of reported
model performance and proposes minimum experimental and reporting requirements for
reusable, field-relevant datasets.

Scope of the Review and Supporting Literature Mapping

This article is a structured critical review supported by bibliometric mapping. This
part of the search was focused on peer-reviewed research articles published in English
between 2020 and 2025 and was designed around three thematic blocks: microbial and
bacterial self-healing, cement-based materials or concrete, and AI or ML. The complete
search string, database limits, inclusion criteria, and exclusion criteria are provided in
Supplementary Table S1. Additional methodological details on data export, keyword pro-
cessing, and co-occurrence mapping and explanations of total link strength are presented
in Supplementary Text S1. The co-occurrence analysis was performed using VOSviewer
software, version 1.6.20, based on author keywords and index keywords exported from
Scopus. The obtained full network visualization is provided in Figure 1, while keyword
occurrences, total link strengths, cluster assignments, average publication years, and related
indicators are summarized in Supplementary Table S2. In brief, 805 records were identified
and subsequently screened based on their titles and abstracts. No records were excluded
during the screening stage, resulting in a final corpus of 805 records covering the period
2020–2025. Among the 139,462 terms identified in the corpus, 6339 met this threshold
and were included in the co-occurrence analysis. Furthermore, the co-occurrence analysis
revealed a highly interconnected network of terms, comprising 53,532 co-occurrence links
with a cumulative total link strength of 273,886 and 14,339 term occurrences. These values
indicate extensive and relatively strong associations among the terms represented in the an-

https://doi.org/10.3390/technologies14090575
```

## PDF Page 004

```text
Technologies 2026, 14, 575
4 of 22

alyzed 2020–2025 corpus, reflecting a well-developed conceptual structure and substantial
thematic interconnectedness within the research field.

 

Figure 1. VOSviewer software-based analysis of the co-occurrence network of main phrases in the
review topic.

The publications preceding 2020 were not included in either the bibliometric map-
ping or the critical evidence synthesis. This temporal boundary was defined a priori to
ensure that the review reflects the contemporary state of bacterial self-healing cement-based
materials, with particular emphasis on the emergence of data-driven modeling, machine
learning, and AI-supported approaches. Earlier studies were excluded because the purpose
of the present review is not to provide a historical reconstruction of bacterial self-healing
technology but to evaluate the current maturity, integration potential, and AI readiness of
the field within a recent and methodologically consistent evidence window. Including pre-
2020 literature would substantially increase the proportion of conventional microbiological
and materials-oriented studies while contributing comparatively little to the AI-related
evidence base, thereby potentially diluting the specific analytical focus of the review and
affecting the interpretability of the bibliometric structure. The presented co-occurrence
analysis revealed six major thematic clusters (Figure 1). The first cluster was centered on
bacterial healing mechanisms and included terms related to MICP, CaCO3 precipitation,
calcite formation, urease activity, bacterial spores, nutrients, carriers, viability, Bacillus spp.,
and Sporosarcina pasteurii. This cluster supports the need to discuss bacterial pathways,
bacterial selection, and biological activation as the foundation of bacterial self-healing.

https://doi.org/10.3390/technologies14090575
```

## PDF Page 005

```text
Technologies 2026, 14, 575
5 of 22

The second cluster was associated with sustainable cement-based materials and circular
resource use, including supplementary cement-based materials, waste-derived resources,
fly ash, silica fume, lifecycle assessment, environmental impact, and carbon emissions. This
cluster justifies the inclusion of sustainability limits and service life extension as a distinct
part of the review. A third cluster was related to cement hydration, microstructure, and
transport processes, including hydration products, slag, geopolymer systems, carbona-
tion, C-S-H formation, ion transport, and microstructural characterization. This cluster
highlights the importance of cement chemistry and matrix compatibility in determining
whether bacterial mineralization can become functionally relevant. A fourth cluster fo-
cused on encapsulation and autonomous healing technologies, including microcapsules,
capsules, healing agents, superabsorbent polymers, recovery, and healing efficiency. The
fifth cluster reflected durability and service condition performance, with terms related to
marine exposure, moisture, electrical resistivity, bacterial mineralization, hydrogel systems,
and long-term behavior. This cluster emphasizes that bacterial healing must be assessed be-
yond laboratory crack closure and should include transport recovery, durability indicators,
and service life relevance. Finally, a distinct ML cluster included model, prediction, ML,
artificial neural networks (ANNs), random forest, XGBoost, support vector machines, and
accuracy-related metrics. This cluster confirms that AI is increasingly connected to material
prediction, optimization, and monitoring, but it also supports the position taken in this
review that AI should be treated as a decision support tool rather than as a replacement for
biological or materials engineering solutions [35]. Collectively, these six clusters informed
the organization of the subsequent critical synthesis into biological pathways and design
variables, carrier and material constraints, sustainability and technology trade-offs, AI
evidence maturity, and future validation priorities.

2. Biological Basis and AI-Relevant Design Variables

As can be seen on concenputal framework (Figure 2), BSHCMs are bioengineered
mineralizing systems in which bacterial physiology, the cement-based matrix, protective
carriers, nutrients, calcium availability, water ingress, and crack geometry interact [36–38].

Figure 2. Conceptual framework of bacterial self-healing cement-based materials synthesized from
the reviewed literature; the scheme does not represent a single experimentally validated workflow
(BioRender was used for the preparation and graphical refinement of scientific illustrations).

Crack formation changes the local transport environment and can reactivate protected
cells or spores, allowing bacterial metabolism to increase carbonate availability or alkalinity

https://doi.org/10.3390/technologies14090575
```

## PDF Page 006

```text
Technologies 2026, 14, 575
6 of 22

and support CaCO3 precipitation [39–45]. The response is conditional rather than automatic:
viability, substrate access, moisture, pH, calcium supply, and time for nucleation and
growth must coincide at the crack [46–48]. These dependencies are also the principal
candidate variables for data-driven prediction. The cement-based matrix imposes high
alkalinity, ionic stress, hydration heat, and progressive pore refinement, all of which can
reduce bacterial survival and later activation [12,14–16]. Spore-forming, alkali-tolerant
Bacillus- and Sporosarcina-related organisms are, therefore, frequently used, often with
carriers or encapsulation to provide physical protection, moisture storage, and co-delivery
of nutrients [11,16–24]. Recent work with Bacillus licheniformis further suggests that the self-
healing potential of a selected bacterial strain should not necessarily be regarded as a fixed
property but may be influenced by its physiological state and adaptation to the intended
application conditions [49]. Recent strain adaptation studies further indicate that enhanced
saline–alkali tolerance may improve the suitability of Sporosarcina pasteurii for concrete
crack repair environments [50]. However, protection is not neutral since carrier dosage can
alter workability, porosity, strength, and transport properties. AI-ready experiments must,
therefore, record both biological survival and the material consequences of the protection
strategy rather than optimizing one in isolation. For predictive modeling, bacterial identity
alone is an insufficient descriptor. Mechanistically meaningful inputs include viability or
spore state, pathway activity, carrier properties and dosage, nutrient and calcium chemistry,
crack width and age, moisture regime, temperature, water to binder ratio, and exposure
history. AI can help rank and combine these variables, but it cannot compensate for an
experimentally non-viable biological system [29,30,51,52].

Several bacterial pathways can support CaCO3 precipitation, but their suitability
for embedded cement-based systems differs in substrate demand, redox requirements,
by-products, kinetics, and evidence maturity [53–56]. Table 1 summarizes the principal
trade-offs among these pathways and highlights the mechanistically relevant variables
that should be retained in future machine-readable datasets. Ureolysis remains the best-
established route because it produces carbonate rapidly and has been evaluated extensively
in bacterial BSHCM, but ammonia/ammonium generation is an environmental and process-
design disadvantage [9–11,53].

Table 1. Comparison of bacterial mineralization pathways relevant to BSHCM and data-driven modeling.

Pathway
Principal Advantage
Limitation
AI-Relevant Variables

Ammonium/ammonia
burden; strong dependence on
substrate supply and
urease activity

Rapid alkalization and
CaCO3 precipitation;
mature laboratory evidence

Urease activity, urea/Ca dose,
pH, temperature, viability,
crack moisture

Ureolysis

Redox control;
nitrate/nitrite/NOx
management; pathway
complexity

Can function under low-O2
conditions and avoids
ureolytic ammonia

Nitrate, redox state, electron
donor, pH, moisture,
culture state

Denitrification

Non-ureolytic route
compatible with
spore-based systems

Transport of organic substrate;
moisture/O2 dependence;
potentially slower activation

Carbon source, wet–dry
regime, crack width,
dormancy, nutrient depletion

Organotrophic
mineralization

Can accelerate carbonate
chemistry without
ureolysis

Activity retention in
cement-based environments;
less mature field evidence

Enzyme/activity indicator,
pH, CO2/HCO3−, carrier,
calcium availability

Carbonic
anhydrase-assisted

https://doi.org/10.3390/technologies14090575
```

### Detected grid for Table 1

| Pathway | Principal Advantage | Limitation | AI-Relevant Variables |
| --- | --- | --- | --- |
| Ureolysis | Rapid alkalization and<br>CaCO precipitation;<br>3<br>mature laboratory evidence | Ammonium/ammonia<br>burden; strong dependence on<br>substrate supply and<br>urease activity | Urease activity, urea/Ca dose,<br>pH, temperature, viability,<br>crack moisture |
| Denitrification | Can function under low-O<br>2<br>conditions and avoids<br>ureolytic ammonia | Redox control;<br>nitrate/nitrite/NOx<br>management; pathway<br>complexity | Nitrate, redox state, electron<br>donor, pH, moisture,<br>culture state |
| Organotrophic<br>mineralization | Non-ureolytic route<br>compatible with<br>spore-based systems | Transport of organic substrate;<br>moisture/O dependence;<br>2<br>potentially slower activation | Carbon source, wet–dry<br>regime, crack width,<br>dormancy, nutrient depletion |
| Carbonic<br>anhydrase-assisted | Can accelerate carbonate<br>chemistry without<br>ureolysis | Activity retention in<br>cement-based environments;<br>less mature field evidence | Enzyme/activity indicator,<br>pH, CO /HCO −, carrier,<br>2 3<br>calcium availability |

## PDF Page 007

```text
Technologies 2026, 14, 575
7 of 22

Denitrification, organotrophic mineralization, and carbonic anhydrase-assisted routes
avoid direct ureolytic ammonia and may offer application-specific advantages, yet their
activation requirements and long-term evidence are less mature [25,26,57–60]. These
pathways should, therefore, not be ranked by crack closure alone; comparative studies
should also quantify viability, reaction products, by-products, transport recovery, and
delayed cracking performance.

3. Design Constraints, Sustainability, and Technology Trade-Offs

The practical performance of BSHCM is governed by coupled design constraints
(Figure 3): survival during mixing and curing, protection during dormancy, nutrient
and calcium retention, crack-triggered water access, matrix compatibility, and long-term
exposure [61–65]. A strain that precipitates CaCO3 efficiently in culture may still fail in
BSHCMs if any one of these links is lost.

Figure 3. Main design constraints controlling bacterial self-healing in cement-based materials, includ-
ing bacterial survival, carrier protection, nutrient availability, calcium supply, moisture activation,
matrix compatibility, and long-term durability performance (BioRender was used for the preparation
and graphical refinement of scientific illustrations).

Consequently, experimental design should treat healing as a multi-objective problem
rather than maximizing surface crack closure alone. Long-term survival is a central bi-
ological constraint. Directly incorporated cells or spores can lose viability as hydration
proceeds and pore space becomes less accessible, whereas porous carriers and protec-
tive matrices can extend survival and improve access to water and substrates [4,17,66].
However, bacterial contribution must be separated from autogenous and carrier-mediated
effects. Visual closure is, therefore, insufficient by itself; permeability recovery, chloride
transport, mechanical recovery where claimed, mineral distribution, and viable cell or ac-
tivity measurements provide a more defensible assessment [5,13,24–26]. Carrier strategies
include porous lightweight aggregates, expanded perlite or clay, silica gel, polyurethane,
alginate beads or hydrogels, microcapsules, coated particles, and air-entrained voids
(Figure 4) [8,13,17–24]. Their common purpose is to reduce direct biological exposure to
the cement-based environment and improve access to water and nutrients after cracking.
Because carrier chemistry, particle size, porosity, absorption, loading, and rupture/release
behavior also influence the host matrix, these parameters should be reported as model
inputs rather than treated as background details. Activation is usually both crack-triggered

https://doi.org/10.3390/technologies14090575
```

## PDF Page 008

```text
Technologies 2026, 14, 575
8 of 22

and water-triggered. Hydrogels may retain water, while porous aggregates can act as
local reservoirs and microcapsules can provide triggered release. These mechanisms can
improve biological activation, but they can also change porosity, diffusion, and mechanical
performance. The central design criterion is, therefore, a balance between protection and
matrix integrity, as summarized in Table 2 [13,25,26].

 

Figure 4. Encapsulation in self-healing cement-based systems (BioRender was used for the prepara-
tion and graphical refinement of scientific illustrations).

Carrier selection should be treated as a trade-off between biological protection, trans-
port access, mechanical compatibility, processing robustness, and cost rather than as a
simple ranking by cell survival. Table 2 summarizes the main design variables that should
be reported consistently. A general framework for the self-healing process is, therefore,
select a viable mineralization pathway; select direct incorporation or a compatible protec-
tion system; define nutrient and calcium delivery; introduce controlled cracking and water
exposure; quantify biological activation and mineral formation; and evaluate both crack
sealing and functional recovery. This sequence also defines the minimum causal chain that
AI models should respect.

https://doi.org/10.3390/technologies14090575
```

## PDF Page 009

```text
Technologies 2026, 14, 575
9 of 22

Table 2. Carrier/protection trade-offs and minimum reporting variables for BSHCM.

Carrier/Protection Concept
Biological Benefit for BSHCM
Risk for BSHCM
Key Reporting Variables

Lightweight porous
aggregates (expanded clay,
perlite, ACG, etc.)

Porosity/strength penalty,
variable loading,
mixing damage

Particle size, porosity,
absorption, bacterial/nutrient
loading, dosage

Physical protection; moisture and
nutrient reservoir

Polymer composition,
crosslinking, bead size,
swelling, viability
before/after curing

Cell protection and water
retention; controlled
swelling/release

Strength loss at high dose;
diffusion limitations;
capsule integrity

Alginate beads/hydrogels

Premature rupture, shell
thickness, cost, mostly
single-use activation

Capsule diameter, shell
material, rupture behavior,
loading, survival rate

Microcapsules/coated
particles

Isolation during mixing and
triggered release after cracking

Strong dependence on
AEA chemistry and
air content

AEA type, total air, spore
dose, crack age,
healing environment

Air-entrained void protection
Simple industrial route;
potentially lower cost

The potential sustainability benefit of BSHCM lies primarily in extending service life
and reducing maintenance rather than in the biological origin of the healing agent [51].
Service life-oriented analyses further indicate that the environmental value of self-healing
should also be assessed at the structural level, where improved durability may translate
into avoided repair, replacement, or additional material demand [67]. Functional per-
formance must, therefore, be demonstrated through durable reductions in transport or
deterioration risk, not only surface closure. Reported improvements vary strongly with
bacterial strain, carrier, crack geometry, age at cracking, and exposure, so pooled per-
centages should not be generalized across incompatible protocols. Sustainability claims
should use the same caution: biological cultivation, nutrients, carriers, and encapsulation
all add burdens that must be offset by avoided repair or structural redesign. Sustainability
claims should be separated into material-level burden and structure-level benefit. In the
lifecycle assessment by Justo-Reinoso et al. [27], 1 m3 of a non-ureolytic BSHCM containing
spores encapsulated in porous calcium–silicate granules showed an overall environmental
impact approximately 85% higher than the conventional reference, together with a 36%
larger embodied carbon footprint and a 51% larger water footprint. However, selective
structural use that allowed wider crack limits and reduced non-structural crack control
reinforcement produced scenario-dependent sustainability improvements of approximately
12–50%, depending on the impact category [27]. This example demonstrates why “bio-
based” should not be used as a proxy for “low-impact”: the outcome depends on the
healing agent, functional unit, service life benefit, avoided repair, and structural redesign.
BSHCM nevertheless remains limited by biological persistence, delayed activation, nutrient
depletion, and repeated healing capacity. Viability can decline substantially with curing
time and temperature, and favorable early-age results do not establish that a system will
reactivate after months or years of dormancy [12,14]. Repeat healing is also uncertain when
cells, nutrients, or carrier contents are exhausted. Future studies should, therefore, include
delayed cracking designs and report viability or activity at the time of cracking rather than
only before incorporation. The cost of BSHCM is similarly system-specific. Da Silva et al.
reported an operational expense of approximately EUR 500 per kg of bio-agent for an axenic
ureolytic spore production route and developed a non-axenic alternative with operating
expenses approximately 40 times lower, although spore production remained costly [68].
In a different protection strategy, it found that a suitable commercial air-entraining admix-
ture for directly added spores was approximately 13 times less expensive than protection
with aerated granules [69]. These values are qualified examples rather than a universal
EUR/m3 premium and illustrate the sensitivity of economics to cultivation route, carrier,

https://doi.org/10.3390/technologies14090575
```

### Detected grid for Table 2

| Carrier/Protection Concept | Biological Benefit for BSHCM | Risk for BSHCM | Key Reporting Variables |
| --- | --- | --- | --- |
| Lightweight porous<br>aggregates (expanded clay,<br>perlite, ACG, etc.) | Physical protection; moisture and<br>nutrient reservoir | Porosity/strength penalty,<br>variable loading,<br>mixing damage | Particle size, porosity,<br>absorption, bacterial/nutrient<br>loading, dosage |
| Alginate beads/hydrogels | Cell protection and water<br>retention; controlled<br>swelling/release | Strength loss at high dose;<br>diffusion limitations;<br>capsule integrity | Polymer composition,<br>crosslinking, bead size,<br>swelling, viability<br>before/after curing |
| Microcapsules/coated<br>particles | Isolation during mixing and<br>triggered release after cracking | Premature rupture, shell<br>thickness, cost, mostly<br>single-use activation | Capsule diameter, shell<br>material, rupture behavior,<br>loading, survival rate |
| Air-entrained void protection | Simple industrial route;<br>potentially lower cost | Strong dependence on<br>AEA chemistry and<br>air content | AEA type, total air, spore<br>dose, crack age,<br>healing environment |

## PDF Page 010

```text
Technologies 2026, 14, 575
10 of 22

nutrient system, protection method, and scale. To place bacterial self-healing in a broader
technological context, Table 3 compares BSHCM with representative non-biological self-
healing strategies. The reported performance values are study-specific and should not be
interpreted as universal technology limits because crack geometry, exposure conditions,
healing time, and evaluation methods differ among studies.

Table 3. Comparison of BSHCM with representative non-biological self-healing alternatives.

Approach
Mechanism
Representative

Performance
Main Advantage
Implementation

Issue
Ref.

Performance
varies strongly
with strain, carrier,

Autonomous
mineral formation;

Water activates vi-
able/reactivatable

Viability, nutrients,

Bacterial
self-healing

delayed cracking,

potential
durability/service

[27,30]

cells; metabolic

attribution, cost,
and by-products

crack age,
and exposure

mineralization

life benefit

Generally, most

Continued

effective for
relatively narrow

Limited crack
width range; major

hydration,
swelling, and

No added healing

Autogenous

cracks; strongly

agent or special

[4–6]

healing

confounder in
bacterial studies

abiotic
carbonation

binder- and

processing

moisture-
dependent

Water
uptake/swelling +

For 0.3 mm cracks,
one study reported

Strength penalty;
ionic-environment

Very rapid sealing;

Superabsorbent
polymers (SAPs)

promoted
continued
hydration

85% lower peak
flow and 98%
lower total flow

simple non-living
admixture concept

[70]

and dosage
dependence

Crack closure and

permeability

Kinetics and

Moisture-driven

recovery are
widely reported,
but values depend

Commercially
simple admixture

functional
recovery vary with

Crystalline
admixtures

crystal forma-
tion/continued

[71]

route

matrix and

reactions

strongly on crack
width, matrix, and

exposure

exposure

Crack rup-
tures/dissolves
capsule; mineral

PEG/mineral
capsules showed
high sealing ratios

Capsule survival,

Encapsulated
mineral agents

No biological
viability problem

void/strength
effects, mostly
single-use release

[72]

hydra-
tion/swelling

below about

400 µm

Moving crack
study: maximum

Mechanical
mismatch, capsule

Crack ruptures

Encapsulated

stiffness regain
about 35%; sealing

Rapid sealing;

capsule; liquid
precursor flows

rupture, limited

polymer
precursors

useful for
watertightness

[73]

repeatability,
embodied material

can fail after
further crack

and cures

burden

opening

Note: Values are representative study-specific results, not universal technology limits. Direct numeri-
cal comparison is not valid unless crack geometry, exposure, healing time, and performance metrics
are matched.

Overall, BSHCM offers a distinctive autonomous mineralization route, but its compar-
ative advantage depends on whether biological viability and delayed healing translate into
measurable functional durability gains under matched service conditions.

https://doi.org/10.3390/technologies14090575
```

### Detected grid for Table 3

| Approach | Mechanism | Representative<br>Performance | Main Advantage | Implementation<br>Issue | Ref. |
| --- | --- | --- | --- | --- | --- |
| Bacterial<br>self-healing | Water activates vi-<br>able/reactivatable<br>cells; metabolic<br>mineralization | Performance<br>varies strongly<br>with strain, carrier,<br>crack age,<br>and exposure | Autonomous<br>mineral formation;<br>potential<br>durability/service<br>life benefit | Viability, nutrients,<br>delayed cracking,<br>attribution, cost,<br>and by-products | [27,30] |
| Autogenous<br>healing | Continued<br>hydration,<br>swelling, and<br>abiotic<br>carbonation | Generally, most<br>effective for<br>relatively narrow<br>cracks; strongly<br>binder- and<br>moisture-<br>dependent | No added healing<br>agent or special<br>processing | Limited crack<br>width range; major<br>confounder in<br>bacterial studies | [4–6] |
| Superabsorbent<br>polymers (SAPs) | Water<br>uptake/swelling +<br>promoted<br>continued<br>hydration | For 0.3 mm cracks,<br>one study reported<br>85% lower peak<br>flow and 98%<br>lower total flow | Very rapid sealing;<br>simple non-living<br>admixture concept | Strength penalty;<br>ionic-environment<br>and dosage<br>dependence | [70] |
| Crystalline<br>admixtures | Moisture-driven<br>crystal forma-<br>tion/continued<br>reactions | Crack closure and<br>permeability<br>recovery are<br>widely reported,<br>but values depend<br>strongly on crack<br>width, matrix, and | Commercially<br>simple admixture<br>route | Kinetics and<br>functional<br>recovery vary with<br>matrix and<br>exposure | [71] |
|  |  | exposure |  |  |  |
| Encapsulated<br>mineral agents | Crack rup-<br>tures/dissolves<br>capsule; mineral<br>hydra-<br>tion/swelling | PEG/mineral<br>capsules showed<br>high sealing ratios<br>below about<br>400 µm | No biological<br>viability problem | Capsule survival,<br>void/strength<br>effects, mostly<br>single-use release | [72] |
| Encapsulated<br>polymer<br>precursors | Crack ruptures<br>capsule; liquid<br>precursor flows<br>and cures | Moving crack<br>study: maximum<br>stiffness regain<br>about 35%; sealing<br>can fail after<br>further crack<br>opening | Rapid sealing;<br>useful for<br>watertightness | Mechanical<br>mismatch, capsule<br>rupture, limited<br>repeatability,<br>embodied material<br>burden | [73] |

## PDF Page 011

```text
Technologies 2026, 14, 575
11 of 22

4. AI Readiness: Direct Evidence, Transferable Methods,
and Validation Limits

Direct AI literature specific to BSHCM remains limited. To avoid presenting tech-
nological extrapolation as established practice, the evidence is separated here into three
levels. Direct evidence includes studies that train or evaluate data-driven models using
bacterial self-healing datasets or experiments. Transferable evidence includes methods
from broader BSHCMs, crack image analysis, BSHCM informatics, or structural health
monitoring that are technically relevant but have not yet been independently validated for
BSHCMs. Prospective applications include closed-loop control, predictive maintenance,
and digital twins that require standardized long-term datasets and validated links between
measured signals and functional healing.

4.1. Directly Demonstrated Data-Driven Applications in BSHCM

Huang et al. assembled 797 literature-derived BSHCM cases with 22 input variables
from 14 source articles and reported the best internal performance for gradient boosting
regression (R2 = 0.956; RMSE = 6.756%), with 10-fold cross-validation giving an average
R2 of 0.9438 [30]. These results demonstrate strong predictive performance within the
assembled literature dataset, but independent external validation on a separately generated
multi-laboratory or field dataset was not reported. The model is, therefore, best treated
as a promising literature data proof of concept whose transferability depends on protocol
harmonization and coverage of new bacterial, carrier, and exposure domains. Khosravi
et al. compiled 1271 literature-derived cases and evaluated ANN-based hybrid models
using a random 70/15/15 training/validation/testing split together with 10-fold cross-
validation [29]. The ANN-LM model produced extremely high internal performance (test
R2 about 0.9997; average cross-validation R about 0.9960). These values require careful
interpretation because residual crack width appears among the candidate inputs while
healing percentage is the prediction target; since healing percentage is commonly calculated
from initial and residual crack dimensions, feature provenance should be checked explicitly
for potential target leakage. This is a validation concern, not evidence that leakage occurred.
A further directly demonstrated BSHCM example is the ANN-supported optimization of
an urban bacterial consortium for rapid crack healing reported by Šovljanski et al. [74],
illustrating the use of AI as an experimental design and optimization tool within an
explicitly bacterial healing system. Other direct or near-direct studies reinforce both the
promise and the limits of the evidence. de Oliveira and Stefani reported random forest
accuracy and F1 of 0.863 on a synthetic test dataset followed by verification on real cases,
but the strong dependence on synthetic augmentation means that model behavior can
inherit assumptions from the source data [75]. Tian et al. reported genetic-programming
models with R2 around 0.93 for crack repair prediction, while Meghashree et al. combined
random forest and optimization with an experimental Bacillus subtilis system [41,76]. In
the latter case, complete closure of cracks up to 1 mm within 21 days is a material outcome
under the tested conditions and should not be presented as a model validation metric.

4.2. Experimental Optimization and Computational Comparators

Optimization can reduce the experimental burden in multi-variable BSHCM design,
but statistical and AI methods should not be conflated. Response surface methodology
(RSM) is a statistical design of experiments and response surface optimization method, not
a form of AI. It is, therefore, treated here as a computational comparator. Intarasoontron
et al. [77] used RSM to optimize bacterial spore encapsulation variables, while other
studies have explored random forests, neural networks, genetic algorithms, particle swarm
methods, and other search procedures [29,41,78]. The engineering objective should be

https://doi.org/10.3390/technologies14090575
```

## PDF Page 012

```text
Technologies 2026, 14, 575
12 of 22

multi-criteria: crack sealing, transport recovery, viability, mechanical compatibility, cost,
by-products, and environmental burden rather than crack closure alone.

4.3. Transferable Monitoring and Image Analysis Methods

Crack detection, segmentation, and time series monitoring methods are technically
transferable to BSHCM, but most have been developed in broader structural health-
monitoring contexts rather than validated specifically against bacterial healing. Accordingly,
transferable methods should be labeled as such rather than described in the present tense
as established BSHCM practice. Domain shift is likely when laboratory images, sensor
ranges, crack morphologies, or curing conditions differ from field conditions. Prospec-
tive concepts such as predictive maintenance and digital twins may become useful only
after the underlying measurement-to-performance relationships are validated on long-
term BSHCM datasets [79–82]. Table 4, therefore, separates model performance from
experimental material outcomes and reports validation design and external-validation
limits explicitly.

CNN/FCN approaches can quantify crack geometry from images, while acoustic
emission, electrical resistivity, humidity, temperature, and other sensors can provide time-
resolved signals [83–85]. For BSHCM, these methods become scientifically meaningful
only when imaging or sensor trends are linked to functional recovery and biological state;
apparent surface closure should not be equated automatically with restored watertightness,
transport resistance, or bacterial activity.

Table 4. Validation-aware evidence table for data-driven BSHCM and closely related self-healing studies.

Dataset/
Provenance
Model
Validation
Design

Outputs and AI/Model
Performance

External-Validation
Limitation
Ref.

No separate
multi-lab/field
validation;
study-level
dependence and
domain transfer
remain concerns

GBR test R2 = 0.956;
RMSE = 6.756%; mean
10-fold R2 = 0.9438

797 literature
cases; 22 inputs;
14 source articles

Train/test + grid
search; 10-fold
CV for GBR

SVR, DTR, DNN,
GBR, RF

[30]

Feature provenance
should be checked
for possible leakage;
random split is not
external validation

1271 literature
cases; 7 inputs +
healing% target

ANN-GA,
ANN-PSO,
ANN-LM

ANN-LM test
R2 ≈0.9997; mean CV
R ≈0.9960

Random 70/15/
15 + 10-fold CV

[29]

Training relies
strongly on
synthetic
augmentation;
synthetic
distribution can
reproduce source
data assumptions

Limited real
dataset
expanded with
synthetic data

Synthetic train/
test + verification
on real cases

RF accuracy = 0.863;
F1 = 0.863 on synthetic
test set

NB, LR, KNN,
SVC, RF

[75]

https://doi.org/10.3390/technologies14090575
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Dataset/<br>Provenance | Model | Validation<br>Design | Outputs and AI/Model<br>Performance | External-Validation<br>Limitation | Ref. |
| --- | --- | --- | --- | --- | --- |
| 797 literature<br>cases; 22 inputs;<br>14 source articles | SVR, DTR, DNN,<br>GBR, RF | Train/test + grid<br>search; 10-fold<br>CV for GBR | GBR test R2 = 0.956;<br>RMSE = 6.756%; mean<br>10-fold R2 = 0.9438 | No separate<br>multi-lab/field<br>validation;<br>study-level<br>dependence and<br>domain transfer | [30] |
|  |  |  |  | remain concerns |  |
| 1271 literature<br>cases; 7 inputs +<br>healing% target | ANN-GA,<br>ANN-PSO,<br>ANN-LM | Random 70/15/<br>15 + 10-fold CV | ANN-LM test<br>R2 ≈0.9997; mean CV<br>R ≈0.9960 | Feature provenance<br>should be checked<br>for possible leakage;<br>random split is not<br>external validation | [29] |
| Limited real<br>dataset<br>expanded with<br>synthetic data | NB, LR, KNN,<br>SVC, RF | Synthetic train/<br>test + verification<br>on real cases | RF accuracy = 0.863;<br>F1 = 0.863 on synthetic<br>test set | Training relies<br>strongly on<br>synthetic<br>augmentation;<br>synthetic<br>distribution can<br>reproduce source<br>data assumptions | [75] |

## PDF Page 013

```text
Technologies 2026, 14, 575
13 of 22

Table 4. Cont.

Dataset/
Provenance
Model
Validation
Design

Outputs and AI/Model
Performance

External-Validation
Limitation
Ref.

No field external
validation
established; transfer
to other
bacterial/carrier
domains uncertain

R2 ≈0.93; reported
RMSE ≈0.044 and
MAE ≈0.033 for the
best-performing model

Study-derived
data on
bacterial/fiber
BSHCM

Study-specific
train/test
assessment

GEP, MEP

[76]

Model metric should be
reported separately
from material outcomes
(100% closure of
≤1 mm cracks within
21 d under the tested
conditions; reported
increases of 9.3% in
compressive strength,
12.8% in split tensile
strength, and 6.36% in
flexural strength)

Field validation not
established; material
outcome is not a
model validation
metric

Experimental
Bacillus subtilis
BSHCM

RF + Kuhn-
Tucker
optimization

Study-specific

[41]

4.4. Evidence Limits and Requirements for Trustworthy AI

High internal R2, accuracy, or F1 values should not be interpreted as evidence of broad
engineering reliability unless the validation design supports that conclusion. Key questions
include whether records from the same source study can appear in both training and testing
sets; whether the target can be reconstructed from an input variable; whether hyperpa-
rameter selection used information from the final test set; whether synthetic data merely
reproduce the assumptions of a small source dataset; and whether the model has been eval-
uated on independent laboratory, delayed cracking, or field data. For literature-aggregated
BSHCM datasets, leave study out or study-grouped validation is more informative than a
purely random split because it better approximates transfer to a new experimental cam-
paign. Model uncertainty, class imbalance, measurement variability, negative results, and
domain of applicability limits should also be reported. The present evidence, therefore,
supports AI as a promising decision support tool, but not yet as a generally validated
predictor across bacterial strains, carriers, mix designs, crack regimes, and service envi-
ronments. Feature importance and explainability tools such as SHAP may help identify
influential variables, but these associations should not be interpreted as causal evidence
without mechanistic or experimental confirmation.

5. Research Priorities for AI-Ready BSHCM

The next research stage is not another layer of generic AI functionality but an evidence-
to-deployment pathway that couples standardized BSHCM experiments with matched
controls, machine-readable multimodal data, independent validation, and realistic expo-
sure. Figure 5 summarizes this consolidated workflow. The sections below define the
experimental and reporting requirements needed to move from proof of concept modeling
toward trustworthy engineering support [86–88].

https://doi.org/10.3390/technologies14090575
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Dataset/<br>Provenance | Model | Validation<br>Design | Outputs and AI/Model<br>Performance | External-Validation<br>Limitation | Ref. |
| --- | --- | --- | --- | --- | --- |
| Study-derived<br>data on<br>bacterial/fiber<br>BSHCM | GEP, MEP | Study-specific<br>train/test<br>assessment | R2 ≈0.93; reported<br>RMSE ≈0.044 and<br>MAE ≈0.033 for the<br>best-performing model | No field external<br>validation<br>established; transfer<br>to other<br>bacterial/carrier<br>domains uncertain | [76] |
| Experimental<br>Bacillus subtilis<br>BSHCM | RF + Kuhn-<br>Tucker<br>optimization | Study-specific | Model metric should be<br>reported separately<br>from material outcomes<br>(100% closure of<br>≤1 mm cracks within<br>21 d under the tested<br>conditions; reported<br>increases of 9.3% in<br>compressive strength,<br>12.8% in split tensile<br>strength, and 6.36% in<br>flexural strength) | Field validation not<br>established; material<br>outcome is not a<br>model validation<br>metric | [41] |

## PDF Page 014

```text
Technologies 2026, 14, 575
14 of 22

 

Figure 5. Consolidated AI-supported workflow for BSHCM, linking design variables and experimen-
tal data acquisition with data processing, model development, prediction/optimization, monitoring,
and decision support. Independent validation on new laboratory, pilot, or field data should pre-
cede engineering deployment (BioRender was used for the preparation and graphical refinement of
scientific illustrations).

Current heterogeneity in strains, carrier systems, crack generation procedures, crack
width ranges, curing regimes, healing environments, and output metrics limits both repro-
ducibility and ML transferability. Future studies should, therefore, be designed simultane-
ously as material experiments and reusable datasets: each input/output variable needs a
defined unit, provenance, uncertainty, and relation to the physical mechanism. The three
platform types summarized in Table 5 illustrate this progression.

https://doi.org/10.3390/technologies14090575
```

## PDF Page 015

```text
Technologies 2026, 14, 575
15 of 22

Table 5. Experimental platforms for AI-ready BSHCM research.

Proposed Study
Aim
AI Models

Identify Pareto-optimal combinations
between healing, material properties,
biological activity, and sustainability

Random forest/XGBoost for variable
importance; Gaussian process + Bayesian
optimization for the next experimental round

Laboratory DOE

CNN/FCN for crack segmentation; LSTM or
Transformer for time series; multimodal
fusion for “healed/healing/not
healed” classification

Sensorized
specimens
Model healing kinetics in real time

Digital twin with probabilistic regression;
remaining service life models; multi-criteria
optimization of maintenance regimes

Pilot prefabricated elements
in aggressive environments

Verify scalability and maintenance
under near-service conditions

5.1. Standardized Reporting and Attribution Controls

Minimum reporting should cover bacterial species and strain, origin and identification,
dormancy state, cell/spore concentration, viability before incorporation and after curing,
pathway/activity indicators, carrier type and dosage, nutrient and calcium chemistry, mix
design, crack induction method, crack age and width distribution, healing exposure, and
output uncertainty. Functional outcomes should distinguish visual closure from perme-
ability/sorptivity recovery, chloride or corrosion-related indicators, mechanical recovery
where claimed, and mineralogical/microstructural evidence. Negative or failed results
are essential because success-only datasets will bias future models toward overoptimistic
predictions. Attribution of healing to bacterial activity requires an explicit minimum
control set. At a minimum, studies should include (i) a reference mixture without the
bacterial healing system; (ii) an otherwise identical carrier-only control without viable cells;
(iii) an otherwise identical nutrient/calcium source control without viable cells; and
(iv) the complete bacterial treatment [74]. Where technically justified, a sterilized or in-
activated cell control can further separate biological from physicochemical effects. Crack
width distributions, crack age, and exposure conditions must be matched across groups.
XRD, Raman spectroscopy, SEM-EDS, and micro-CT can confirm the nature and location
of precipitates, but mineralogy alone does not prove biological causation because abiotic
and biogenic processes may form the same CaCO3 polymorphs. Stable isotope or labeled
substrate approaches can provide stronger pathway attribution where feasible. Without
adequate abiotic controls, claims should be phrased as healing “associated with the bacterial
system” rather than definitively “caused by bacterial activity.” These recommendations should
build on existing pre-standardization activity rather than imply that the field starts from
zero. Inter-laboratory programs under the EU COST Action SARCOS compared crack
induction and healing assessment methods across six self-healing technology tracks. Pub-
lished round robin work showed that crack width control, waterproofing details, specimen
preparation, and test execution can materially influence measured sealing performance [86].
BSHCM-specific reporting and validation requirements should, therefore, extend these
harmonization lessons while recognizing that no universally adopted normative standard
for bacterial self-healing concrete has yet emerged.

5.2. AI-Ready Datasets and Data Structure

AI-ready datasets should organize each specimen or experimental condition as a trace-
able record with biological, carrier, nutrient, mix, crack, curing, and exposure inputs linked
to functional healing outputs. Controlled terminology and standardized units are needed
for bacterial pathway, carrier type, and exposure regime. Replicate number, standard
deviation or confidence interval, missing data handling, and measurement uncertainty

https://doi.org/10.3390/technologies14090575
```

### Detected grid for Table 5

| Proposed Study | Aim | AI Models |
| --- | --- | --- |
| Laboratory DOE | Identify Pareto-optimal combinations<br>between healing, material properties,<br>biological activity, and sustainability | Random forest/XGBoost for variable<br>importance; Gaussian process + Bayesian<br>optimization for the next experimental round |
| Sensorized<br>specimens | Model healing kinetics in real time | CNN/FCN for crack segmentation; LSTM or<br>Transformer for time series; multimodal<br>fusion for “healed/healing/not<br>healed” classification |
| Pilot prefabricated elements<br>in aggressive environments | Verify scalability and maintenance<br>under near-service conditions | Digital twin with probabilistic regression;<br>remaining service life models; multi-criteria<br>optimization of maintenance regimes |

## PDF Page 016

```text
Technologies 2026, 14, 575
16 of 22

should accompany mean values. Such metadata are necessary because BSHCM combines
biological variability, heterogeneous cement-based matrices, and irregular cracks [87–89].
Image and sensor datasets require comparable metadata. Crack images should retain scale,
resolution, illumination, acquisition method, crack age, and healing condition; processed
masks should remain linked to raw images. Time series datasets should include times-
tamps, calibration, sampling rate, and environmental conditions. Without this information,
apparent model accuracy may reflect laboratory-specific acquisition conditions rather than
transferable crack or healing features [89–91].

5.3. Sensorized Laboratory Platforms

Sensorized platforms can complement endpoint testing by recording when environ-
mental conditions permit activation and whether changes in transport or crack geometry
persist. Humidity, temperature, electrical resistivity, acoustic emission, and imaging can be
synchronized with periodic permeability, mineralogical, and viability measurements. The
value of these signals is not their quantity but their causal linkage to functional healing; oth-
erwise, multimodal models risk learning correlated but non-mechanistic proxies [83,87,91].

5.4. Sequential Experimental Design and Active Learning

Sequential design and Bayesian optimization may reduce the number of expen-
sive BSHCM experiments by selecting informative next trials from a constrained design
space [86–88]. This approach is attractive for delayed-cracking, long-term viability, chloride
exposure, and pilot-scale studies, but proposed formulations should remain bounded
by mechanistic constraints such as bacterial survival, nutrient solubility, carrier dosage,
cement compatibility, and biosafety. Multi-objective optimization should balance sealing,
transport recovery, viability, strength, cost, by-products, and environmental burden rather
than maximize one output.

5.5. Pilot-Scale and Field Validation Platforms

Laboratory success does not establish field reliability. The experimentally observed
dependence of bacterial self-healing performance on exposure conditions further supports
the need for application-specific validation rather than extrapolation from a single lab-
oratory curing regime [92]. Pilot and field programs should include delayed cracking
after prolonged curing, realistic wet–dry or aggressive exposure, repeated loading where
relevant, and monitoring long enough to test persistence of sealing and transport recovery.
Application-specific endpoints may include watertightness, chloride resistance, corrosion
delay, or freeze–thaw durability. These independently generated datasets are also the most
important test of ML generalization because they expose models to new materials, crack
histories, and environmental domains [83,84,88,93].

5.6. Digital Twins and Predictive Maintenance

Digital twins and predictive maintenance frameworks remain prospective for BSHCM.
In principle, a dynamically updated model could combine mixture design, bacterial path-
way, carrier system, crack history, environmental exposure, image data, and sensor signals
to estimate the probability of functional healing or need for intervention. In practice, such
a framework requires long-term datasets, reliable sensing, calibrated uncertainty, and
validated relationships between monitored signals and durability outcomes. It should,
therefore, be presented as a future deployment architecture rather than a mature current
application [83,84].

https://doi.org/10.3390/technologies14090575
```

## PDF Page 017

```text
Technologies 2026, 14, 575
17 of 22

5.7. Integration with Sustainability and Biosafety Assessment

Sustainability and biosafety should be integrated into experimental design rather than
appended after performance testing. Lifecycle inventories should capture the added bur-
den of cultivation, nutrients, carriers, and processing together with any verified reduction
in repair, replacement, or structural material demand [27]. Biosafety reporting should
include strain status and relevant by-products; ureolytic systems require attention to am-
monium/ammonia, while nitrate-reducing pathways require appropriate nitrogen-species
monitoring. Field deployment claims should, therefore, be supported by both functional
performance and an application-specific environmental and biosafety assessment.

5.8. Limitations of the Review

This review has several scope-related limitations. First, the bibliometric and literature
searches were restricted to Scopus in order to maintain a consistent and reproducible
metadata structure for screening and VOSviewer analysis; consequently, relevant studies
indexed exclusively in other databases may not have been captured. Second, the predefined
publication window was limited to 2020–2025 because the review was designed to assess
the contemporary development and AI readiness of bacterial self-healing cement-based
materials rather than provide a historical reconstruction of the field. Third, the analysis
focused on English language peer-reviewed publications, which may introduce language
and publication bias and exclude potentially relevant non-English or gray literature. Ac-
cordingly, the conclusions should be interpreted within this defined evidence scope rather
than as an exhaustive representation of all research conducted on bacterial self-healing
cement-based materials.

6. Conclusions

Bacterial self-healing cement-based materials are technically credible but condition-
dependent bio-mineral systems: successful crack sealing requires survival or reactivation of
the biological component, access to water and substrates, matrix compatibility, and a crack
geometry that permits transport and mineral growth. Surface closure alone is, therefore,
insufficient evidence of durable healing, and bacterial causation cannot be inferred without
appropriate abiotic controls. AI can add value primarily as a decision support layer for
prediction, experimental design, image analysis, and multimodal monitoring. Current
BSHCM-specific machine learning studies show promising internal performance, but the
evidence base remains dominated by laboratory or literature-aggregated datasets with
limited independent external and field validation. High R2, accuracy, or F1 values should,
therefore, be reported together with data provenance, validation design, uncertainty, and
domain of applicability limits. The most important near-term research priority is not a
more complex algorithm but better evidence: harmonized experimental metadata, matched
controls for autogenous and abiotic healing, delayed cracking and realistic exposure tests,
machine-readable data including negative results and uncertainty, and comparative lifecy-
cle/cost assessment against non-biological self-healing alternatives. Once such datasets
exist across laboratories and pilot structures, AI can progress from promising proof of
concept toward trustworthy engineering support.

Supplementary Materials: The following supporting information can be downloaded at https://
www.mdpi.com/article/10.3390/technologies14090575/s1, Text S1: Literature Search and Keyword
Co-occurrence Mapping; Table S1: Inclusion and exclusion criteria for SCOPUS analysis; Table S2:
Co-Occurrence Analyis.

Author Contributions: Conceptualization, O.Š. and L.P.; methodology, T.M.; software, L.P.; formal
analysis, A.T., A.K.S. and L.M.; investigation, O.Š.; validation, A.K.S.; resources, T.M.; data curation,

https://doi.org/10.3390/technologies14090575
```

## PDF Page 018

```text
Technologies 2026, 14, 575
18 of 22

L.P.; writing—original draft preparation, O.Š., A.K.S. and A.T.; writing—review and editing, L.P.,
A.K.S. and D.C.; visualization, L.P.; supervision, D.C. All authors have read and agreed to the
published version of the manuscript.

Funding: This research has been supported by the Ministry of Science, Technological Develop-
ment and Innovation (Contract Nos. 451-03-34/2026-03/200134, 451-03-33/2026-03/200134, 451-
03-33/2026-03/200156, 451-03-34/2026-03/200156, 451-03-33/2026-03/200051, and 451-03-33/2026-
03/200017) and the Faculty of Technical Sciences, University of Novi Sad, through the project
“Scientific and Artistic Research Work of Researchers in Teaching and Associate Positions at the

Faculty of Technical Sciences, University of Novi Sad 2026” (No. 01-3609/1).

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.

Data Availability Statement: All data are presented in the main text and Supplementary Materials.

Acknowledgments: During the preparation of this manuscript, the authors used VOSviewer software,
version 1.6.20, for bibliometric mapping and visualization of keyword co-occurrence networks.
BioRender, web-based version (https://www.biorender.com; accessed Jun–September 2026), was
used for the preparation and graphical refinement of scientific illustrations. Grammarly, web-based
version (https://www.grammarly.com; accessed Jun–September 2026), was used for language editing,
grammar checking, and improvement of the clarity and readability of the manuscript. The authors
reviewed and edited all generated or software-assisted content and take full responsibility for the
final version of the manuscript.

Conflicts of Interest: The authors declare no conflicts of interest.

Glossary

BSHCM
Bacterial self-healing cement-based materials
MICP
Microbially induced carbonate precipitation

Autogenous healing
Healing arising from inherent cement-based reactions without an
intentionally added healing agent
Autonomous healing
Healing produced by an intentionally engineered healing system
ML/DL
Machine learning/deep learning
ANN/RF/GBR
Artificial neural network/random forest/gradient boosting regression

RSM
Response surface methodology; a statistical design of experiments and
optimization approach, not a synonym for AI
References

1.
Bagga, M.; Hamley-Bennett, C.; Alex, A.; Freeman, B.L.; Justo-Reinoso, I.; Mihai, I.C.; Gebhard, S.; Paine, K.; Jefferson, A.D.;
Masoero, E.; et al. Advancements in bacteria based self-healing concrete and the promise of modelling. Constr. Build. Mater. 2022,
358, 129412. [CrossRef]
2.
Wen, X.; Pagcaliwagan, A.M.; Hou, H.; Yin, X. Advancements in self-healing concrete: Material mechanisms, durability
assessment, and implications for infrastructure lifecycle management. Alex. Eng. J. 2025, 131, 104–124. [CrossRef]
3.
Kashif Ur Rehman, S.; Mahmood, F.; Jameel, M.; Riaz, N.; Javed, M.F.; Salmi, A.; Awad, Y.A. A Biomineralization, Mechanical and
Durability Features of Bacteria-Based Self-Healing Concrete—A State of the Art Review. Crystals 2022, 12, 1222. [CrossRef]
4.
Jonkers, H. Bacteria-based self-healing concrete. Heron 2011, 56, 1–12.
5.
Van Mullem, T.; Gruyaert, E.; Debbaut, B.; Caspeele, R.; De Belie, N. Novel active crack width control technique to reduce the
variation on water permeability results for self-healing concrete. Constr. Build. Mater. 2019, 203, 541–551. [CrossRef]
6.
Amran, M.; Onaizi, A.M.; Fediuk, R.; Vatin, N.I.; Muhammad Rashid, R.S.; Abdelgader, H.; Ozbakkaloglu, T. Self-Healing
Concrete as a Prospective Construction Material: A Review. Materials 2022, 15, 3214. [CrossRef]
7.
Šovljanski, O.; Tomi´c, A.; Markov, S. Relationship between Bacterial Contribution and Self-Healing Effect of Cement-Based
Materials. Microorganisms 2022, 10, 1399. [CrossRef]
8.
Jonkers, H.M.; Thijssen, A.; Muyzer, G.; Copuroglu, O.; Schlangen, E. Application of bacteria as self-healing agent for the
development of sustainable concrete. Ecol. Eng. 2010, 36, 230–235. [CrossRef]

https://doi.org/10.3390/technologies14090575
```

## PDF Page 019

```text
Technologies 2026, 14, 575
19 of 22

9.
Omoregie, A.I.; Palombo, E.A.; Nissom, P.M. Bioprecipitation of calcium carbonate mediated by ureolysis: A review. Environ. Eng.
Res. 2021, 26, 6. [CrossRef]
10.
Xu, J.; Wang, X.; Wang, B. Biochemical process of ureolysis-based bacterial CaCO3 precipitation and its application in self-healing
concrete. Appl. Microbiol. Biotechnol. 2018, 102, 3121–3132. [CrossRef]
11.
Šovljanski, O.; Pezo, L.; Stanojev, J.; Bajac, B.; Kovaˇc, S.; Tóth, E.; Risti´c, I.; Tomi´c, A.; Ranitovi´c, A.; Cvetkovi´c, D.; et al.
Comprehensive Profiling of Microbiologically Induced CaCO3 Precipitation by Ureolytic Bacillus Isolates from Alkaline Soils.
Microorganisms 2021, 9, 1691. [CrossRef]
12.
Ivašk˙e, A.; Gribniak, V.; Jakubovskis, R.; Urbonaviˇcius, J. Bacterial Viability in Self-Healing Concrete: A Case Study of Non-
Ureolytic Bacillus Species. Microorganisms 2023, 11, 2402. [CrossRef]
13.
Wang, J.; Mignon, A.; Snoeck, D.; Wiktor, V.; Van Vliergerghe, S.; Boon, N.; De Belie, N. Application of modified-alginate
encapsulated carbonate producing bacteria in concrete: A promising strategy for crack self-healing. Front. Microbiol. 2015, 6, 1088.
[CrossRef]
14.
Benjamin, B.; Zachariah, S.; Sudhakumar, J.; Suchithra, T.V. Bacterial consortium development and optimization for crack
controlling cement mortar. J. Build. Eng. 2023, 77, 107501. [CrossRef]
15.
Javeed, Y.; Goh, Y.; Mo, K.H.; Yap, S.P.; Leo, B.F. Bacterial self-healing in concrete: A comprehensive exploration of bacterial
viability, implementation techniques, and mechanical properties. J. Mater. Res. Technol. 2024, 29, 2376–2395. [CrossRef]
16.
Otiniano, N.M.; Farfán-Córdova, M.; Cabeza, J.G.; Cabanillas-Chirinos, L. Isolation and selection of spore-forming bacilli with
potential for self-healing of concrete. Sci. Rep. 2024, 14, 27223. [CrossRef]
17.
Jiang, L.; Wang, Q.; Hu, S.; Zhao, X.; Wang, W.; Zhang, Y.; Liu, Y. Expanded perlite immobilization enhances long-term survival
and mineralization activity of bacterial spores in cement-based environments. Appl. Environ. Microbiol. 2026, 92, e0245625.
[CrossRef]
18.
Jakubovskis, R.; Jankut˙e, A.; Guobužait˙e, S.; Boris, R.; Urbonaviˇcius, J. Prolonging Bacterial Viability in Biological Concrete:
Coated Expanded Clay Particles. Materials 2021, 14, 2719. [CrossRef]
19.
Sukumaran, A.; Johnpaul, V.; Balasundaram, N.; Senthil Kumar, S. Bacterial concrete: The future of self-healing and sustainable
infrastructure. MethodsX 2025, 15, 103569. [CrossRef]
20.
Alazhari, M.; Sharma, T.; Heath, A.; Cooper, R.; Paine, K. Application of expanded perlite encapsulated bacteria and growth
media for self-healing concrete. Constr. Build. Mater. 2018, 160, 610–619. [CrossRef]
21.
Wang, J.; Van Tittelboom, K.; De Belie, N.; Verstraete, W. Use of silica gel or polyurethane immobilized bacteria for self-healing
concrete. Constr. Build. Mater. 2012, 26, 532–540. [CrossRef]
22.
Bang, S.S.; Galinat, J.K.; Ramakrishnan, V. Calcite precipitation induced by polyurethane-immobilized Bacillus pasteurii. Enzym.
Microb. Technol. 2001, 28, 404–409. [CrossRef]
23.
Wang, J.; Soens, H.; De Belie, N.; Verstraete, W. Self-healing concrete by use of microencapsulated bacterial spores. Cem. Concr.
Res. 2014, 56, 139–152. [CrossRef]
24.
Wang, J.; Dewanckele, J.; Cnudde, V.; Van Vlierberghe, S.; Verstraete, W.; de Belie, N. X-ray computed tomography proof of
bacterial based self-healing in concrete. Cem. Concr. Compos. 2014, 53, 289–304. [CrossRef]
25.
Er¸san, Y.Ç.; Gruyaert, E.; Louis, G.; Lors, C.; De Belie, N.; Boon, N. Self-protected nitrate reducing culture for intrinsic repair of
concrete cracks. Front. Microbiol. 2015, 6, 1228. [CrossRef]
26.
Qian, C.; Chen, H.; Ren, L.; Luo, M. Self-healing of early age cracks in cement-based materials by mineralization of carbonic
anhydrase microorganism. Front. Microbiol. 2015, 6, 1225. [CrossRef]
27.
Justo-Reinoso, I.; Arena, N.; Reeksting, B.J.; Gebhard, S.; Paine, K. Bacteria-based self-healing concrete−A life cycle assessment
perspective. Dev. Built Environ. 2023, 16, 100244. [CrossRef]
28.
Omoregie, A.I.; Wong, C.S.; Rajasekar, A.; Ling, J.H.; Laiche, A.B.; Basri, H.F.; Sivakumar, G.; Ouahbi, T. Bio-Based Solutions
for Concrete Infrastructure: A Review of Bacterial-Induced Carbonate Precipitation in Crack Healing. Buildings 2025, 15, 1052.
[CrossRef]
29.
Khosravi, H.; Kiani, P.; Bahram, M.; Lezgy-Nazargah, M. Prediction of crack repair percentage in self-healing concrete using
machine learning. Sci. Rep. 2026, 16, 533. [CrossRef]
30.
Huang, X.; Sresakoolchai, J.; Qin, X.; Ho, Y.F.; Kaewunruen, S. Self-Healing Performance Assessment of Bacterial-Based Concrete
Using Machine Learning Approaches. Materials 2022, 15, 4436. [CrossRef]
31.
Cao, K.; Liu, D.; Kong, K.H.; Zhang, W.; Tang, Y.; Jian, Y. Predicting self-healing efficiency in recycled aggregate concrete using
optimized machine learning models. Sci. Rep. 2025, 15, 36831. [CrossRef]
32.
Jakubowski, J.; Tomczak, K. Dataset for developing deep learning models to assess crack width and self-healing progress in
concrete. Sci. Data 2025, 12, 165. [CrossRef]
33.
Li, Z.; Yoon, J.; Zhang, R.; Rajabipour, F.; Iii, W.V.S.; Dabo, I.; Radli´nska, A. Machine learning in concrete science: Applications,
challenges, and best practices. npj Comput. Mater. 2022, 8, 127. [CrossRef]

https://doi.org/10.3390/technologies14090575
```

## PDF Page 020

```text
Technologies 2026, 14, 575
20 of 22

34.
Radhakrishnan, S.; Erbis, S.; Isaacs, J.A.; Kamarthi, S. Novel keyword co-occurrence network-based methods to foster systematic
reviews of scientific literature. PLoS ONE 2017, 12, e0172778. [CrossRef]
35.
Chakurkar, P.S.; Vora, D.; Patil, S.; Mishra, S.; Kotecha, K. Data-driven approach for AI-based crack detection: Techniques,
challenges, and future scope. Front. Sustain. Cities 2023, 5, 1253627. [CrossRef]
36.
Erdmann, N.; Strieth, D. Influencing factors on ureolytic microbiologically induced calcium carbonate precipitation for biocemen-
tation. World J. Microbiol. Biotechnol. 2022, 39, 61. [CrossRef]
37.
Kirkland, C.M.; Akyel, A.; Hiebert, R.; McCloskey, J.; Kirksey, J.; Cunningham, A.B.; Gerlach, R.; Spangler, L.; Phillips, A.J.
Ureolysis-induced calcium carbonate precipitation (UICP) in the presence of CO2-affected brine: A field demonstration. Int. J.
Greenh. Gas Control 2021, 109, 103391. [CrossRef]
38.
Sumathi, A.; Murali, G.; Gowdhaman, D.; Amran, M.; Fediuk, R.; Vatin, N.I.; Deeba Laxme, R.; Gowsika, T.S. Development of
Bacterium for Crack Healing and Improving Properties of Concrete under Wet-Dry and Full-Wet Curing. Sustainability 2020,
12, 10346. [CrossRef]
39.
Tastambek, K.; Malik, A.; Akimbekov, N.; Digel, I.; Altynbay, N.; Nussipov, D.; Kamenov, B.; Sherelkhan, D.; Turaliyeva, M.;
Wang, Y.; et al. Bacterially-induced carbonate precipitation in coal-associated environments: Opportunities and challenges. Front.
Microbiol. 2026, 17, 1769675. [CrossRef]
40.
Nobari, A.Z.; Jabbarzadeh, M.; Bertola, N.; Sengupta, A.; Lavasan, A.A. Sustainable bio-based construction: A review of MICP
technology and bio-cementation across scales and materials. Case Stud. Constr. Mater. 2026, 24, e06100. [CrossRef]
41.
Meghashree, M.; Urs, N.; Geetha, N.K. Advancing sustainable concrete with bacterial self-healing technology and Kuhn-Tucker
condition. Sci. Rep. 2025, 15, 33736. [CrossRef]
42.
Mitikie, B.B.; Elsaigh, W.A. Bio-based bacterial concrete: A sustainable alternative in construction. Innov. Infrastruct. Solut. 2025,
10, 234. [CrossRef]
43.
Vedrtnam, A.; Kalauni, K.; Palou, M.T. Ranking Bacteria for Carbon Capture and Self-Healing in Concrete: Performance,
Encapsulation, and Sustainability. Sustainability 2025, 17, 5353. [CrossRef]
44.
Rai, B.; Wille, K. Durability, Service Life, and Techno-Economic Analysis of Non-Proprietary UHPC. Fibers 2025, 13, 22. [CrossRef]
45.
Choi, W.; Tae, S. An environmental impact evaluation system for sustainable concrete in South Korea. Environ. Dev. Sustain 2025.
[CrossRef]
46.
Albuhairi, D.; Di Sarno, L. Low-Carbon Self-Healing Concrete: State-of-the-Art, Challenges and Opportunities. Buildings 2022,
12, 1196. [CrossRef]
47.
Šovljanski, O.; Tomi´c, A.; Milovi´c, T.; Bulatovi´c, V.; Ranitovi´c, A.; Cvetkovi´c, D.; Markov, S. Construction Biotechnology:
Integrating Bacterial Systems into Civil Engineering Practices. Microorganisms 2025, 13, 2051. [CrossRef]
48.
Al Hayo, B.; Canpolat, O.; Do˘gruöz Güngör, N.; Uysal, M.; Ahamada Rachid, N.; Ali, I. Experimental Verification of Calcite
Formation Potential by Ureolytic and Non-Ureolytic Bacterial Strains in Geopolymer Mortar. Materials 2025, 18, 4795. [CrossRef]
49.
Meji´c, L.; Šovljanski, O.; Pezo, M.; Pezo, L.; Milovi´c, T.; Tomi´c, A. Ready-to-Use or Ready-to-Adapt: Can the Self-Healing Potential
of Bacillus licheniformis Be Modified? Bioengineering 2026, 13, 495. [CrossRef]
50.
Liu, J.; Xu, H.; Dong, M.; Cheng, Z.; Mi, C.; Sun, S.; Zhu, R.; Han, P. Adaptive Evolution of Sporosarcina pasteurii Enhances
Saline-Alkali Resistance for High-Performance Concrete Crack Repair via MICP. Microorganisms 2025, 13, 1526. [CrossRef]
51.
Pooja, K.; Tarannum, N. Self-healing concrete: A path towards advancement of sustainable infrastructure. Discov. Appl. Sci. 2025,
7, 703. [CrossRef]
52.
Gamil, Y. Machine learning in concrete technology: A review of current researches, trends, and applications. Front. Built Environ.
2023, 9, 1145591. [CrossRef]
53.
Cacchio, P.; Del Gallo, M. A Novel Approach to Isolation and Screening of Calcifying Bacteria for Biotechnological Applications.
Geosciences 2019, 9, 479. [CrossRef]
54.
Tamayo-Figueroa, D.P.; Lizarazo-Marriaga, J.; Brandão, P.F.B. Isolation and screening of native ureolytic bacteria that induce
calcium carbonate precipitation for prospective use in construction materials. Biotech 2026, 16, 176. [CrossRef]
55.
Farfán-Córdova, M.; Otiniano, N.M. Biocementing potential of ureolytic Bacillus sp. and Streptomyces sp. in the cohesion of sand
particles. Sci. Rep. 2026, 16, 13425. [CrossRef]
56.
Heveran, C.M.; Liang, L.; Nagarajan, A.; Hubler, M.H.; Gill, R.; Cameron, J.C.; Cook, S.M.; Srubar, W.V. Engineered Ureolytic
Microorganisms Can Tailor the Morphology and Nanomechanical Properties of Bacterial-Precipitated Calcium Carbonate. Sci.
Rep. 2019, 9, 14721. [CrossRef]
57.
Ersan, Y.C.; Boon, N.; De Belie, N. Granules with activated compact denitrifying core (ACDC) for self-healing concrete with
corrosion protection functionality. In Proceedings of the Final Conference of RILEM TC 253-MCI: Microorganisms-Cement-Based
Materials Interactions, Toulouse, France, 25–26 June 2018; Volume 123, pp. 475–484.
58.
Er¸san, Y.Ç.; Verbruggen, H.; De Graeve, I.; Verstraete, W.; De Belie, N.; Boon, N. Nitrate reducing CaCO3 precipitating bacteria
survive in mortar and inhibit steel corrosion. Cem. Concr. Res. 2016, 83, 19–30. [CrossRef]

https://doi.org/10.3390/technologies14090575
```

## PDF Page 021

```text
Technologies 2026, 14, 575
21 of 22

59.
Boone, C.D.; Habibzadegan, A.; Gill, S.; McKenna, R. Carbonic Anhydrases and Their Biotechnological Applications. Biomolecules
2013, 3, 553–562. [CrossRef]
60.
Zhu, T.; Dittrich, M. Carbonate Precipitation through Bacterial Activities in Natural Environment, and Their Potential in
Biotechnology: A Review. Front. Bioeng. Biotechnol. 2016, 4, 4. [CrossRef]
61.
Schinteie, R.; Nagaraj, V.; Stalker, L.; Tran-Dinh, N.; Midgley, D.J. Beyond carbonate biomineralization: Why prokaryote-driven
CO2 sequestration demands holistic evaluation. Front. Bioeng. Biotechnol. 2025, 13, 1690042. [CrossRef]
62.
Lu, Y.; Wang, Y.; Hou, S.; Zhang, C. Sulfate reducing bacteria-induced carbonate precipitation under anaerobic conditions:
Influencing factors and implications for geological CO2 sequestration. J. Environ. Chem. Eng. 2026, 14, 121255. [CrossRef]
63.
Corredor, L.; Villa, F.; Cappitelli, F. Unlocking the Potential of Cyanobacterial Biomineralization: Mechanisms, Advances and
Promising Applications. Environ. Technol. Innov. 2026, 43, 104994. [CrossRef]
64.
Leister, D. Enhancing the light reactions of photosynthesis: Strategies, controversies, and perspectives. Mol. Plant 2023, 16, 4–22.
[CrossRef]
65.
Rajapaksha, N.D.; Ameri Vamkani, M.; Yahya, Z.; Ralegaonkar, R.V.; Gkantou, M.; Giuntini, F.; Bras, A. Durability Enhancement
of Coal-Fired Biomass Ash Concrete Using Bio-Inspired Self-Healing Coatings. Appl. Sci. 2026, 16, 2383. [CrossRef]
66.
Nair, P.S.; Gupta, R.; Agrawal, V.; Thomas, B.S.; Berhe, M.A.; Mydin, M.A.O. Synergistic enhancement of strength and durability
in self-healing concrete using treated pineapple fibres and bacterial mineralization. Sci. Rep. 2026, 16, 22088. [CrossRef]
67.
Bras, A.; van der Bergh, J.; Mohammed, H.; Nakouti, I. Design Service Life of RC Structures with Self-Healing Behaviour to
Increase Infrastructure Carbon Savings. Materials 2021, 14, 3154. [CrossRef]
68.
da Silva, F.B.; De Belie, N.; Boon, N.; Verstraete, W. Production of non-axenic ureolytic spores for self-healing concrete applications.
Constr. Build. Mater. 2015, 93, 1034–1041. [CrossRef]
69.
Justo-Reinoso, I.; Reeksting, B.; Hamley-Bennett, C.; Heath, A.; Gebhard, S.; Paine, K. Air-entraining admixtures as a protection
method for bacterial spores in self-healing cement-based composites: Healing evaluation of early and later-age cracks. Constr.
Build. Mater. 2022, 327, 126877. [CrossRef]
70.
Lee, H.X.D.; Wong, H.S.; Buenfeld, N.R. Self-sealing of cracks in concrete using superabsorbent polymers. Cem. Concr. Res. 2016,
79, 194–208. [CrossRef]
71.
Ali, T.; Mahmood, M.S.; Ahmed, H.; Qureshi, M.Z.; El Ouni, M.H.; Alaneme, G.U.; Kırgız, M.S.; Ajwad, A. A Review of
Self-healing Concrete: Mechanism, Performance, Techniques and Machine Learning Approaches. Int. J. Concr. Struct. Mater. 2026,
20, 60. [CrossRef]
72.
Feng, J.; Dong, H.; Wang, R.; Su, Y. A novel capsule by poly(ethylene glycol) granulation for self-healing concrete. Cem. Concr.
Res. 2020, 133, 106053. [CrossRef]
73.
Feiteira, J.; Gruyaert, E.; De Belie, N. Self-healing of moving cracks in concrete by means of encapsulated polymer precursors.
Constr. Build. Mater. 2016, 102, 671–678. [CrossRef]
74.
Šovljanski, O.; Pezo, L.; Milovi´c, T.; Pezo, M.; Radenkovi´c, M.; Meji´c, L.; Bulatovi´c, V.; Drami´canin, M.; Tomi´c, A. Bio-Intelligent
Approach for Rapid Healing of Cracks via Artificial Neural Network-Optimized Urban Bacterial Consortium. J. Build. Eng. 2025,
117, 114851. [CrossRef]
75.
de Oliveira, F.S.; Stefani, R. Evaluating the use of synthetic data for machine learning prediction of self-healing capacity of
concrete. AI Civ. Eng. 2025, 4, 25. [CrossRef]
76.
Tian, Q.; Lu, Y.; Zhou, J.; Song, S.; Yang, L.; Cheng, T.; Huang, J. Exploring the viability of AI-aided genetic algorithms in
estimating the crack repair rate of self-healing concrete. Rev. Adv. Mater. Sci. 2024, 63, 20230179. [CrossRef]
77.
Intarasoontron, J.; Jongvivatsakul, P.; Chindasiriphan, P.; Likitlersuang, S.; Rojsitthisak, P.; Pungrasmi, W. Enhancing self-healing
concrete performance through optimized bacterial spore encapsulation using response surface methodology. Dev. Built Env. 2025,
25, 100828. [CrossRef]
78.
Onyelowe, K.C.; Adam, A.F.H.; Ulloa, N.; Garcia, C.; Valle, A.I.A.; Rodríguez, M.G.Z.; Villacres, A.N.Z.; Shakeri, J.; Anyaogu, L.;
Alimoradijazi, M.; et al. Modeling the influence of bacteria concentration on the mechanical properties of self-healing concrete
(SHC) for sustainable bio-concrete structures. Sci. Rep. 2024, 14, 8414. [CrossRef]
79.
Mitikie, B.B.; Elsaigh, W.A. AI-Driven Bibliometric Analysis of Bacterial Concrete Research (2020–2025). Technologies 2026, 14, 340.
[CrossRef]
80.
Shi, J.; Liang, T.; Heljak, M.; Qiu, Z.; Chen, S.; Li, J.; Kazakidi, A.; ´Swi˛eszkowski, W.; Li, B.; Shu, W. AI for bioactive materials:
From material design to biological applications. Bioact. Mater. 2026, 64, 471–509. [CrossRef]
81.
Martelli, A.; Bellucci, D.; Cannillo, V. The Role of Artificial Intelligence in Biomaterials Science: A Review. Polymers 2025, 17, 2668.
[CrossRef]
82.
Muhit, I.B.; Al-Fakih, A.; Suntharalingam, T.; Michel, A. Progress in Computational Modelling for Concrete Durability and Its
Integration with Artificial Intelligence and Life-Cycle Assessment. Arch. Comput. Methods Eng. 2026, 33, 2751–2783. [CrossRef]

https://doi.org/10.3390/technologies14090575
```

## PDF Page 022

```text
Technologies 2026, 14, 575
22 of 22

83.
Feiteira, J.; Tsangouri, E.; Gruyaert, E.; Lors, C.; Louis, G.; De Belie, N. Monitoring crack movement in polymer-based self-healing
concrete through digital image correlation, acoustic emission analysis and SEM in-situ loading. Mater. Des. 2017, 115, 238–246.
[CrossRef]
84.
Yang, B.; Li, Y.; Lin, H.; Li, Y.; Liu, X.; Liu, J. Life Prediction of Underground Concrete Structures: From Mechanism-Based Models
to Digital Twin Frameworks. Buildings 2026, 16, 2047. [CrossRef]
85.
Cha, Y.J.; Choi, W.; Büyüköztürk, O. Deep learning-based crack damage detection using convolutional neural networks. Comput.
Civ. Infrastruct. Eng. 2017, 32, 361–378. [CrossRef]
86.
Pilania, G. Machine learning in materials science: From explainable predictions to autonomous design. Comput. Mater. Sci. 2021,
193, 110360. [CrossRef]
87.
Kusne, A.G.; Yu, H.; Wu, C.; Zhang, H.; Hattrick-Simpers, J.; DeCost, B.; Sarker, S.; Oses, C.; Toher, C.; Curtarolo, S.; et al.
On-the-fly closed-loop materials discovery via Bayesian active learning. Nat. Commun. 2020, 11, 5966. [CrossRef]
88.
Talapatra, A.; Boluki, S.; Duong, T.; Qian, X.; Dougherty, E.; Arróyave, R. Autonomous efficient experiment design for materials
discovery with Bayesian model averaging. Phys. Rev. Mater. 2018, 2, 113803. [CrossRef]
89.
Van Mullem, T.; Anglani, G.; Dudek, M.; Vanoutrive, H.; Bumanis, G.; Litina, C.; Kwiecie´n, A.; Al-Tabbaa, A.; Bajare, D.;
Stryszewska, T.; et al. Addressing the need for standardization of test methods for self-healing concrete: An inter-laboratory
study on concrete with macrocapsules. Sci. Technol. Adv. Mater. 2020, 21, 661–682. [CrossRef]
90.
Dung, C.V. Autonomous concrete crack detection using deep fully convolutional neural network. Autom. Constr. 2019, 99, 52–58.
[CrossRef]
91.
Dzuwa, C.; Ndovie, S.; Onososen, A.; Musonda, I.; Matsimbe, J.; Masi, F.; Masi, J.; Chibwana, J.; Nkhonjera, G.; Kafodya, I. Deep
Time Series in Structural Health Monitoring of Civil Structures: A Review of Architectures, Applications and Challenges. Civ.
Eng. 2025, 2025052422. [CrossRef]
92.
Schwantes-Cezario, N.; Duarte, C.N.; Carneiro, A.M.; Parreira, P.; da Silva, P.R.C.; Toralles, B.M. Self-Healing Potential of Cave-
Isolated Bacteria in Cement-Based Materials Under Different Exposure Conditions. Case Stud. Constr. Mater. 2025, 24, e05685.
[CrossRef]
93.
Tsangouri, E.; Aggelis, D.G.; Van Tittelboom, K.; De Belie, N.; Van Hemelrijck, D. Detecting the Activation of a Self-Healing
Mechanism in Concrete by Acoustic Emission and Digital Image Correlation. Sci. World J. 2013, 2013, 424560. [CrossRef]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.

https://doi.org/10.3390/technologies14090575
```
