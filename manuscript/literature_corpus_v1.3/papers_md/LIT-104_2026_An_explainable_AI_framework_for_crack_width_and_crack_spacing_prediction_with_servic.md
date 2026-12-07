---
paper_id: "LIT-104"
original_filename: "2026 An explainable AI framework for crack width and crack spacing prediction with serviceability-oriented design optimization of reinforced and prestressed concrete members.pdf"
original_relative_path: "papers/2026 An explainable AI framework for crack width and crack spacing prediction with serviceability-oriented design optimization of reinforced and prestressed concrete members.pdf"
original_pdf_sha256: "8a87acf3effb0b8513a752ddfcd6cf9e4b35d84979fa30850d066769e6fa3ee1"
title: "An explainable AI framework for crack width and crack spacing prediction with serviceability-oriented design optimization of reinforced and prestressed concrete members"
authors: "Elbelacy, Ahmed N."
year: 2026
journal_or_conference: "Journal of Engineering and Applied Science"
doi: "10.1186/s44147-026-01212-2"
pdf_page_count: 54
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 
https://doi.org/10.1186/s44147-026-01212-2

Journal of Engineering
and Applied Science

RESEARCH
Open Access

An explainable AI framework 
for crack width and crack spacing prediction 
with serviceability-oriented design 
optimization of reinforced and prestressed 
concrete members

Ahmed N. Elbelacy1*

*Correspondence:
Ahmed N. Elbelacy
ahmednageeb@aast.edu
1Department of Construction 
and Building Engineering Arab 
Academy for Science, Technology 
and Maritime Transport (AASTMT), 
Port Said, Egypt

Abstract
Reliable prediction of cracking behavior is essential for the serviceability assessment 
of reinforced and prestressed concrete members, where crack development 
depends on interacting material, geometric, reinforcement, prestressing, and 
loading parameters. This study presents an explainable and uncertainty-aware 
artificial-intelligence framework for predicting crack width and mean crack spacing 
while supporting serviceability-oriented reinforcement-detailing optimization. A 
quality-controlled experimental database comprising 19,863 observations from 
30 independent experimental programs was transformed into physics-informed 
engineering features. Five ensemble-learning algorithms were evaluated using 
five-fold GroupKFold cross-validation to reduce information leakage between 
experimental programs. Model interpretation, predictive uncertainty, robustness 
assessment, and multi-objective optimization were incorporated using SHAP, 
split conformal prediction, Monte Carlo simulation, and NSGA-II, respectively. The 
optimized LightGBM and CatBoost models achieved R2 values of 0.808 and 0.672 for 
crack-width and mean crack-spacing prediction, respectively. SHAP analysis identified 
reinforcement stress, normalized bending demand, reinforcement ratio, bending 
moment, and the stress-to-yield-strength ratio among the most influential predictors. 
Split conformal prediction achieved empirical coverage probabilities of 96.79% and 
98.07%, while Monte Carlo simulation indicated that 6.96% of realizations exceeded 
the 0.30 mm crack-width limit under the investigated perturbation scenario. The 
representative optimization case reduced the predicted crack width and mean crack 
spacing by 33.63% and 37.80%, respectively, while increasing reinforcement demand 
by 46.72%. Within the scope of the compiled experimental database and the 
adopted validation framework, the proposed framework provides an interpretable 
and uncertainty-aware engineering decision-support tool for serviceability 
assessment and reinforcement-detailing optimization. Independent validation using 

© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the 
source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article 
are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the 
article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to 
obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.
```

## PDF Page 002

```text
Page 2 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

external experimental datasets would further strengthen confidence in its broader 
engineering application.
Keywords  Crack width, Crack spacing, Serviceability assessment, Machine learning, 
Explainable artificial intelligence (XAI), SHapley Additive exPlanations (SHAP), 
Uncertainty quantification, Multi-objective optimization, Reinforced concrete, 
Prestressed concrete

Introduction
Serviceability performance is a fundamental consideration in the design and assess­
ment of reinforced and prestressed concrete structures because excessive cracking can 
adversely affect durability, aesthetics, watertightness, and long-term structural integrity. 
Accordingly, crack width and crack spacing are routinely evaluated to verify compli­
ance with serviceability requirements specified in major international design standards, 
including Eurocode 2, the American Concrete Institute (ACI) Building Code Require­
ments for Structural Concrete (ACI 318), and the fib Model Code for Concrete Struc­
tures 2010 [1–3]. Although these standards provide practical design provisions for crack 
control, they are primarily based on empirical calibrations and simplified mechanical 
assumptions that may not fully capture the complex nonlinear interactions among mate­
rial properties, reinforcement characteristics, structural geometry, prestressing effects, 
and loading conditions.

Numerous experimental and analytical investigations have been conducted to improve 
the understanding of crack formation mechanisms in reinforced and prestressed con­
crete members. Harajli and Naaman [4] examined the serviceability behavior of par­
tially prestressed concrete beams through static and fatigue testing and highlighted the 
influence of prestressing level on cracking response. Padmarajaiah and Ramaswamy 
[5] developed crack-width prediction models for high-strength fully and partially pre­
stressed concrete beams containing steel fibers and demonstrated the significant influ­
ence of reinforcement and material characteristics on crack development. Karayannis 
and Chalioris [6] subsequently investigated cracking-control provisions for partially pre­
stressed concrete members. More recently, Deng et al. [7] investigated the crack-width 
behavior of steel-reinforced concrete members prestressed with carbon-fiber-reinforced 
polymer (CFRP) tendons, while Terán-Torres et al. [8] examined the flexural stiffness 
and crack-width behavior of partially prestressed beams with unbonded tendons. These 
investigations collectively demonstrated that crack development is governed by highly 
nonlinear interactions among structural geometry, reinforcement configuration, mate­
rial properties, and loading conditions.

Recent studies have also investigated corrosion-induced cracking in prestressed con­
crete structures, highlighting the importance of accurate crack-width assessment for 
durability evaluation, condition assessment, and lifecycle management [9–13].

The growing availability of experimental data has facilitated the development of 
comprehensive databases for serviceability assessment of reinforced and prestressed 
concrete members. In particular, the database compiled by van der Esch et al. [14] dem­
onstrated the value of large-scale experimental databases for predicting crack width and 
crack spacing and supporting advanced data-driven modeling. By integrating multiple 
response variables with detailed structural geometry, material properties, reinforcement 
characteristics, loading conditions, and prestressing parameters, such databases provide 
```

## PDF Page 003

```text
Page 3 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

a robust foundation for identifying complex nonlinear relationships that are difficult to 
capture using conventional empirical formulations.

The increasing availability of high-quality experimental datasets has accelerated the 
adoption of machine-learning techniques in structural engineering. Data-driven mod­
els are capable of capturing complex nonlinear relationships directly from experimental 
observations without requiring predefined functional assumptions. Ensemble-learning 
algorithms and gradient-boosting methods have demonstrated excellent predictive per­
formance across a wide range of structural engineering applications owing to their abil­
ity to model complex interactions among multiple variables. Despite their promising 
predictive performance, however, many machine-learning models operate as black-box 
systems, providing limited insight into the physical significance of the governing param­
eters. This lack of transparency remains a major obstacle to the broader adoption of arti­
ficial intelligence in engineering decision-making [15–18].

Although the majority of serviceability studies have focused on flexural loading as the 
principal mechanism governing crack development in reinforced and prestressed con­
crete members, cracking may also result from deterioration processes such as reinforce­
ment corrosion and degradation of the steel–concrete bond [19, 20]. Corrosion-induced 
expansion generates internal radial stresses that promote crack initiation and propaga­
tion, whereas bond deterioration modifies stress transfer between reinforcement and 
concrete, thereby influencing both crack spacing and crack width. More recently, artifi­
cial-intelligence techniques have been successfully applied to predict corrosion-induced 
deterioration, bond strength, and other complex concrete behaviors, demonstrating 
their capability to capture highly nonlinear structural responses [21–24]. Nevertheless, 
the present study is intentionally limited to experimentally measured flexural service­
ability cracking under controlled laboratory loading conditions, consistent with the 
scope of the compiled experimental database.

To address this limitation, explainable artificial intelligence (XAI) techniques have 
recently attracted considerable attention. Among these methods, SHAP (SHapley Addi­
tive exPlanations), originally introduced by Lundberg and Lee [25] and subsequently 
extended for tree-based models by Lundberg et al. [26], provides a rigorous framework 
for quantifying feature contributions and interpreting model predictions. SHAP enables 
engineers to quantify the contribution of individual input variables while maintaining 
high predictive performance, thereby facilitating physically meaningful interpretation of 
structural, material, and reinforcement-related parameters. Although explainable artifi­
cial intelligence has been successfully applied across several engineering disciplines, its 
application to predicting crack width and crack spacing in reinforced and prestressed 
concrete members remains comparatively limited.

Despite the significant progress achieved in recent years, several important research 
gaps remain. First, most previous investigations have focused on either predicting crack 
width or assessing crack spacing individually, whereas the integrated prediction of mul­
tiple serviceability indicators remains limited. Second, the interpretability of machine-
learning models is often overlooked despite its importance for engineering acceptance 
and practical implementation. Third, uncertainty quantification is rarely incorporated 
into crack-prediction studies, limiting confidence in model deployment and engineer­
ing decision-making. Finally, the integration of explainable and uncertainty-aware 
```

## PDF Page 004

```text
Page 4 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

machine-learning models with multi-objective optimization for serviceability-oriented 
design remains largely unexplored.

To address these limitations, this study develops an integrated framework that com­
bines machine learning, SHAP-based explainability, uncertainty quantification, and 
Non-dominated Sorting Genetic Algorithm II (NSGA-II)-based multi-objective optimi­
zation for predicting crack width and crack spacing in reinforced and prestressed con­
crete members. The proposed machine-learning models were developed using a large 
experimentally verified database and evaluated using GroupKFold cross-validation to 
assess transfer across experimental programs represented in the compiled database. The 
framework combines predictive estimates with physically interpretable feature attribu­
tions, uncertainty-aware decision support, and optimization-guided reinforcement-
detailing alternatives for serviceability-oriented structural assessment and design.

Research questions
Accordingly, the present study addresses the following research questions:

1.	 How accurately can GroupKFold-validated machine-learning models predict crack 
width (wk) and mean crack spacing (sm) in reinforced and prestressed concrete 
members using a quality-controlled experimental database?
2.	 Which structural, material, reinforcement, loading, and prestressing parameters exert 
the greatest influence on predicting crack width and crack spacing, and how can these 
relationships be interpreted using SHapley Additive exPlanations (SHAP)?
3.	 To what extent can split conformal prediction and Monte Carlo simulation provide 
reliable uncertainty quantification and robustness assessment for serviceability-
oriented crack prediction?
4.	 How can the trained machine-learning models be integrated with the Non-dominated 
Sorting Genetic Algorithm II (NSGA-II) and a graphical user interface (GUI) to 
support serviceability-oriented reinforcement design and practical engineering 
decision-making?

Literature review

Conventional crack-control approaches and experimental databases
Prediction of crack width and crack spacing is a fundamental component of service­
ability assessment in reinforced and prestressed concrete structures. Current design 
provisions, including Eurocode 2, the American Concrete Institute Building Code 
Requirements for Structural Concrete (ACI 318), and the fib Model Code for Concrete 
Structures 2010, employ semi-empirical formulations that account for reinforcement 
stress, reinforcement ratio, concrete cover, and reinforcement spacing to control crack­
ing behaviour [1–3]. Although these formulations provide practical design guidance, 
they are based on simplified representations of crack formation mechanisms and may 
exhibit limited accuracy when applied to structural members with diverse geometries, 
reinforcement arrangements, material properties, and prestressing levels.

Previous experimental investigations have demonstrated that cracking behaviour is 
governed by complex interactions among material properties, reinforcement character­
istics, structural geometry, loading conditions, and prestressing effects. Previous stud­
ies have reported that prestressing level, reinforcement detailing, concrete strength, and 
tendon configuration significantly influence crack initiation, crack propagation, crack 
```

## PDF Page 005

```text
Page 5 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

spacing, and crack width [4–8, 27]. Additional research addressing corrosion-related 
deterioration has further emphasized the importance of accurate crack prediction for 
structural assessment, maintenance planning, and lifecycle management of concrete 
infrastructure [9–13].

The increasing availability of large-scale experimental databases has created new 
opportunities for data-driven serviceability assessment of reinforced and prestressed 
concrete members. In particular, the database developed by van der Esch et al. [14] 
demonstrated the value of comprehensive experimental crack datasets for developing 
advanced machine-learning models. By integrating multiple experimentally measured 
crack-width and crack-spacing response variables with detailed structural geometry, 
material properties, reinforcement characteristics, loading conditions, and prestressing 
parameters, it provides a robust foundation for investigating the complex nonlinear rela­
tionships governing cracking behaviour and developing generalizable machine-learning 
models.

Machine learning for structural performance prediction
The rapid growth of data-driven engineering has accelerated the adoption of machine-
learning techniques for modelling complex structural behaviour. Unlike conventional 
empirical formulations, these algorithms can learn nonlinear relationships directly from 
experimental observations without requiring predefined functional assumptions. Con­
sequently, data-driven approaches have been successfully applied to predict concrete 
strength, durability indicators, structural capacity, damage assessment, and serviceabil­
ity performance across a wide range of civil engineering applications [15–18].

Among the available techniques, ensemble-learning and gradient-boosting algorithms, 
including Random Forest, Extra Trees, Extreme Gradient Boosting (XGBoost), Light 
Gradient Boosting Machine (LightGBM), and CatBoost, have demonstrated excellent 
predictive performance owing to their ability to capture complex interactions among 
multiple structural variables while maintaining high computational efficiency and robust 
generalization capability [28–32]. These characteristics make them particularly suitable 
for modelling cracking behaviour, where the underlying physical mechanisms are gov­
erned by strongly coupled material, geometric, reinforcement, and loading parameters.

Despite these advances, most existing studies primarily emphasize predictive accuracy, 
whereas engineering interpretability, uncertainty quantification, and rigorous valida­
tion strategies remain comparatively underexplored [15–18]. Furthermore, model vali­
dation is frequently performed using conventional random train–test splitting, which 
may overestimate predictive performance when observations originating from the same 
experimental program are simultaneously included in both the training and testing data­
sets. Consequently, the practical adoption of machine-learning models for reliability-
informed serviceability assessment and engineering decision-making remains limited.

Explainable artificial intelligence in civil engineering
One of the principal limitations of advanced machine-learning models is their black-box 
nature. Although high predictive accuracy is essential, engineering applications require 
transparent decision-making processes that enable designers to understand the physical 
rationale underlying model predictions. Consequently, Explainable Artificial Intelligence 
(XAI) has emerged as an indispensable component of trustworthy machine-learning 
```

## PDF Page 006

```text
Page 6 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

systems, improving model transparency, engineering interpretability, and confidence in 
data-driven decision-making.

Among the available XAI techniques, SHapley Additive exPlanations (SHAP), origi­
nally introduced by Lundberg and Lee [25] and subsequently extended for tree-based 
models [26], has become one of the most widely adopted interpretation approaches. 
Based on cooperative game theory, SHAP quantifies the contribution of each input vari­
able to the predicted response, thereby providing both global interpretation of feature 
importance and local explanation of individual predictions. Unlike conventional feature-
importance measures, SHAP generates theoretically consistent and physically meaning­
ful explanations, making it particularly suitable for structural engineering applications 
where understanding the governing mechanisms is equally important as achieving high 
predictive accuracy.

The adoption of SHAP has expanded rapidly across civil engineering. Recent concrete-
engineering and structural-performance studies have combined machine-learning pre­
diction with feature-attribution, synthetic data augmentation, probabilistic assessment, 
and engineering interpretation to improve the transparency of data-driven models 
[33–36]. These developments reflect a broader transition from purely accuracy-oriented 
predictive models toward transparent engineering decision-support systems capable of 
supporting rational structural assessment and design.

Recent advances have further extended explainable machine learning beyond con­
ventional structural-response prediction to a wide range of structural engineering and 
construction-material applications. For example, Zhang et al. developed a metaheuris­
tic-driven CatBoost framework with interpretability for predicting the mechanical 
properties of corroded reinforced concrete beams, demonstrating that SHAP-based 
interpretation can improve engineering understanding of the governing geometric and 
material parameters influencing structural performance [36]. Likewise, Liu et al. dem­
onstrated that integrating CTGAN-based synthetic data augmentation with ensemble 
machine-learning models can substantially improve prediction reliability for sustainable 
recycled concrete systems, highlighting the growing importance of data-centric artificial 
intelligence for enhancing model generalization and engineering decision support [33]. 
Additional studies have also incorporated SHAP-based interpretation and probabilistic 
machine-learning methods to improve prediction reliability and uncertainty-aware deci­
sion support in concrete engineering [35]. Taken together, these recent developments 
demonstrate the growing importance of integrating explainability with engineering deci­
sion support. Nevertheless, they also highlight the absence of unified frameworks that 
simultaneously combine explainability, uncertainty quantification, robustness assess­
ment, and multi-objective optimization for serviceability-oriented crack prediction.

Despite these advances, explainable machine-learning applications for serviceability-
oriented crack assessment of reinforced and prestressed concrete members remain com­
paratively scarce. Existing studies have primarily focused on deterministic prediction 
and feature interpretation, whereas the integration of explainability with uncertainty 
quantification, robustness assessment, and optimization-based decision support remains 
limited. For example, Emadi et al. developed an explainable machine-learning frame­
work for predicting crack width in prestressed concrete beams using Random Forest, 
Extreme Gradient Boosting (XGBoost), and SHAP analysis, demonstrating that bend­
ing moment, prestressing level, and concrete strength constitute the dominant variables 
```

## PDF Page 007

```text
Page 7 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 1  Comparison of representative recent machine-learning studies on structural response 
prediction in concrete engineering

Reference
Structural 
application

Main 
contri­
bution
Concha 
(2022) [ 22]

Experi­
mental 
database

AI 
approach

Explainability
Uncertainty 
quantification

Optimiza­
tion

✗
✗
Data-
driven 
predic­
tion and 
engi­
neering 
inter­
preta­
tion of 
FRP bar 
bond 
strength
Concha et 
al. (2023) 
[ 23]

Bond 
strength 
of fiber-
reinforced 
polymer 
(FRP) bars

184 ex­
perimen­
tally tested 
specimens

Artificial 
Neural 
Network 
(ANN)

Parametric 
analysis; feature 
importance

✗
Particle 
Swarm Op­
timization 
(PSO)

Hybrid 
AI-
based 
predic­
tion and 
optimi­
zation 
of SFRC 
deep-
beam 
shear 
strength
Caranto et 
al. (2026) 
[ 24]

Shear 
strength of 
steel fiber-
reinforced 
concrete 
(SFRC) deep 
beams

116 ex­
perimen­
tally tested 
specimens

Hybrid 
ANN–Par­
ticle Swarm 
Optimi­
zation 
(ANN–PSO)

Parametric 
analysis; feature 
importance

Shear 
strength of 
corrosion-
damaged 
reinforced 
concrete 
(RC) beams

Experi­
mental 
database

Neuro-
Swarm

Causal infer­
ence; feature 
analysis

✗
Particle 
Swarm Op­
timization 
(PSO)

Corro­
sion-
aware 
struc­
tural re­
sponse 
predic­
tion 
with 
optimi­
zation-
assisted 
design
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 007: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 008

```text
Page 8 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 1  (continued)
 

Reference
Structural 
application

Main 
contri­
bution
Geronimo 
et al. (2026) 
[ 37]

Experi­
mental 
database

AI 
approach

Explainability
Uncertainty 
quantification

Optimiza­
tion

✗
✗
Explain­
able 
AI for 
fire-re­
sistance 
predic­
tion of 
CFST 
mem­
bers
Present 
study

Fire resis­
tance of 
concrete-
filled steel 
tube (CFST) 
members

Experi­
mental 
database

Neuro-
Swarm

Causal infer­
ence; feature-
importance 
analysis

Crack width 
and crack 
spacing pre­
diction in re­
inforced and 
prestressed 
concrete 
members

19,863 
experi­
mentally 
verified 
observa­
tions 
from 30 
indepen­
dent ex­
perimental 
programs

LightGBM; 
CatBoost

SHapley Addi­
tive exPlana­
tions (SHAP)

Split conformal 
prediction; 
Monte Carlo 
simulation

Non-
dominated 
Sorting 
Genetic 
Algorithm 
II (NSGA-II)

Inte­
grated 
explain­
able, 
uncer­
tainty-
aware, 
optimi­
zation-
driven, 
and 
GUI-
sup­
ported 
frame­
work for 
service­
ability-
oriented 
engi­
neering 
decision 
support

FRP Fiber-reinforced polymer, ANN Artificial neural network, PSO Particle swarm optimization, SFRC Steel fiber-reinforced 
concrete, RC Reinforced concrete, CFST Concrete-filled steel tube, LightGBM Light Gradient Boosting Machine, SHAP 
SHapley Additive exPlanations, NSGA-II Non-dominated Sorting Genetic Algorithm II, GUI Graphical user interface

governing crack development. Although the proposed methodology substantially 
improved model transparency and engineering interpretability, it relied on a compara­
tively limited experimental database and did not incorporate uncertainty quantification, 
robustness assessment, or optimization-based decision support [34]. Complementary 
efforts have also focused on improving prediction reliability through uncertainty-aware 
machine-learning methodologies. Yang et al. proposed a probabilistic machine-learning 
framework for estimating the shear capacity of ultra-high-performance concrete beams 
and demonstrated that combining predictive modelling with uncertainty assessment sig­
nificantly enhances the reliability of engineering decision-making [35].

To provide a broader perspective on recent developments in data-driven structural 
engineering, Table  1 summarizes representative machine-learning studies addressing 
different reinforced-concrete applications. The comparison highlights the structural 
problem investigated, the adopted machine-learning algorithm, the validation strategy, 
and the incorporation of explainability, uncertainty quantification, and optimization 
techniques. This overview provides the context for positioning the proposed methodol­
ogy relative to the current state of the art.
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 008: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 009

```text
Page 9 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

As summarized in Table  1, recent machine-learning studies have substantially 
advanced the prediction of structural responses in concrete engineering through the 
application of artificial neural networks, hybrid neuro-swarm algorithms, parametric 
investigations, causal inference techniques, and explainable artificial intelligence. These 
studies have significantly improved predictive capability and engineering interpretation 
across a broad range of reinforced concrete applications while establishing important 
methodological foundations for integrating artificial intelligence into structural engi­
neering practice. Nevertheless, most existing studies focus on specific methodological 
components, such as prediction accuracy, explainability, or optimization, rather than 
integrating these capabilities within a unified engineering framework. In particular, the 
combined implementation of SHapley Additive exPlanations (SHAP)-based interpret­
ability, distribution-free uncertainty quantification using split conformal prediction, 
Monte Carlo robustness assessment, Non-dominated Sorting Genetic Algorithm II 
(NSGA-II)-based multi-objective optimization, and practical GUI-based deployment for 
serviceability-oriented crack prediction remains limited. Building upon these advances, 
the present study addresses these complementary methodological aspects within a sin­
gle integrated framework developed using a quality-controlled experimental database 
comprising 19,863 experimentally verified observations collected from 30 indepen­
dent experimental programs and evaluated using GroupKFold cross-validation. Within 
the scope of the compiled database, the resulting framework provides an interpretable, 
uncertainty-aware, optimization-driven, and GUI-supported approach for serviceabil­
ity-oriented engineering decision support and reinforcement-detailing assessment.

Uncertainty-aware prediction and multi-objective optimization
Structural design inherently requires balancing multiple competing objectives, includ­
ing serviceability performance, material consumption, construction cost, and long-term 
structural reliability. Improving crack control is typically achieved by increasing rein­
forcement content, which enhances structural performance but may also increase mate­
rial consumption and construction cost. Consequently, multi-objective optimization 
provides an effective means of identifying Pareto-optimal trade-off solutions that satisfy 
these competing requirements [38, 39].

Among the available optimization techniques, the Non-dominated Sorting Genetic 
Algorithm II (NSGA-II) [38] has become one of the most widely adopted approaches 
because of its ability to efficiently generate diverse Pareto-optimal solutions while pre­
serving population diversity and computational efficiency. NSGA-II has been suc­
cessfully employed in structural optimization, material selection, and infrastructure 
management across numerous civil engineering applications [39, 40]. Nevertheless, most 
existing studies rely on deterministic predictive models and rarely integrate explainable 
artificial intelligence with uncertainty-aware prediction within the optimization process. 
As a result, the reliability and physical interpretability of the optimized solutions are 
often not explicitly considered.

These limitations highlight the need for integrated methodologies that combine accu­
rate prediction, explainable artificial intelligence, uncertainty quantification, and multi-
objective optimization within a unified engineering framework. Such an integrated 
framework can support the identification and interpretation of serviceability-oriented 
```

## PDF Page 010

```text
Page 10 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

design alternatives while simultaneously providing insight into the governing factors 
associated with the predicted structural response.

Research gap
Despite substantial progress in serviceability assessment of reinforced and prestressed 
concrete members, several important challenges remain. Existing studies have primar­
ily focused on predicting either crack width or crack spacing individually, whereas the 
integrated prediction of multiple experimentally measured serviceability indicators has 
received comparatively limited attention. Moreover, although machine-learning tech­
niques have demonstrated excellent predictive performance, their physical interpretabil­
ity remains insufficient for reliable engineering decision-making. Predictive uncertainty 
and model robustness are also rarely quantified, limiting confidence in practical deploy­
ment and reliability-informed structural assessment. In addition, only a limited number 
of studies have integrated explainable artificial intelligence with multi-objective optimi­
zation to support serviceability-oriented structural design.

To address these challenges, the present study develops an explainable and uncer­
tainty-aware artificial intelligence framework for predicting crack width and crack 
spacing while supporting serviceability-oriented design optimization of reinforced and 
prestressed concrete members. As summarized in Table  2, conventional design pro­
visions primarily rely on deterministic crack-control formulations, whereas recent 
machine-learning studies generally emphasize predictive accuracy. In contrast, the 
proposed framework integrates GroupKFold cross-validation, SHapley Additive exPla­
nations (SHAP)-based interpretability, split conformal prediction, Monte Carlo robust­
ness assessment, and Non-dominated Sorting Genetic Algorithm II (NSGA-II)-based 

Table 2  Comparison of representative approaches for predicting crack width and crack spacing and 
the proposed framework
Study Crack 

Large 
Experi­
mental 
Database*
Euro­
code 
2

Crack 
Spacing

Machine 
Learning

Ex­
plain­
able 
AI

Uncertainty 
Quantification

Multi-
objective 
Optimization

Validation 
Strategy

Width

✓
✓
✗
✗
✗
✗
–
✗

ACI 
318
✓
✗
✗
✗
✗
✗
–
✗

van 
der 
Esch 
et al. 
[14]

✓
✓
✗
✗
✗
✗
Experimental
✓

Rep­
resen­
tative 
ML 
stud­
ies

✓
Partial
✓
✗
✗
✗
Random Split
Partial

✓
✓
✓
✓
✓
✓
GroupKFold
✓

Pres­
ent 
study

Uncertainty quantification is achieved using split conformal prediction, whereas robustness is evaluated independently 
through Monte Carlo simulation considering uncertainty in the governing design parameters

*Large experimental database refers to model development using several thousand experimentally verified observations 
collected from multiple independent experimental programs
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 011

```text
Page 11 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

multi-objective optimization using a quality-controlled experimental database compris­
ing 19,863 experimentally verified observations collected from 30 independent experi­
mental programs. Within the scope of the compiled experimental database and the 
adopted GroupKFold validation framework, the resulting approach combines predictive 
modeling with physically interpretable insights, uncertainty quantification, robustness 
assessment, and optimization-driven engineering decision support for serviceability-ori­
ented structural assessment and design.

Recent explainable and probabilistic machine-learning studies have increasingly incor­
porated SHAP-based interpretation and uncertainty-aware prediction methodologies. 
Nevertheless, these capabilities are generally implemented independently and have 
rarely been integrated with crack-spacing prediction, robustness evaluation, and optimi­
zation-driven decision support within a single engineering framework.

The comparison presented in Table  2 indicates that conventional code-based 
approaches primarily rely on deterministic crack-control formulations, whereas recent 
machine-learning studies mainly emphasize predictive accuracy while addressing 
explainability, uncertainty quantification, and reliability assessment as separate compo­
nents. In contrast, the present study combines GroupKFold-validated machine learning, 
SHAP-based interpretation, split conformal prediction, Monte Carlo robustness analy­
sis, and NSGA-II multi-objective optimization into a unified engineering framework for 
crack-width and crack-spacing prediction, thereby improving prediction accuracy, engi­
neering interpretability, reliability-informed assessment, and practical decision support.

The principal contributions of this study are summarized as follows:

1.	 Development of explainable machine-learning models for predicting crack width and 
crack spacing using a quality-controlled experimental database comprising 19,863 
experimentally verified observations collected from 30 independent experimental 
programs.
2.	 Implementation of GroupKFold cross-validation to provide a rigorous and realistic 
assessment of model generalization across independent experimental programs.
3.	 Integration of SHAP-based explainability to identify the dominant variables governing 
crack width and crack spacing, thereby improving engineering interpretability.
4.	 Incorporation of split conformal prediction to quantify predictive uncertainty and 
provide confidence-informed model outputs.
5.	 Application of Monte Carlo simulation to evaluate the robustness of serviceability 
predictions under realistic uncertainty in the governing design parameters.
6.	 Coupling of surrogate machine-learning models with Non-dominated Sorting 
Genetic Algorithm II (NSGA-II) to identify Pareto-optimal serviceability-oriented 
design solutions balancing crack control and reinforcement demand.
7.	 Demonstration of the proposed framework through a representative engineering 
case study illustrating its practical applicability for serviceability assessment and 
reinforcement-detailing optimization.

Methodology
The overall computational workflow of the proposed explainable and uncertainty-aware 
machine-learning framework is illustrated in Fig.  1. The workflow summarizes the 
complete methodological pipeline, including data preprocessing, feature engineering, 
GroupKFold-based model development, Bayesian hyperparameter optimization using 
```

## PDF Page 012

```text
Page 12 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 1  Step-by-step computational workflow of the proposed explainable and uncertainty-aware machine-learn­
ing framework for serviceability prediction and design optimization

Optuna, model performance evaluation, SHapley Additive exPlanations (SHAP)-based 
interpretability, split conformal prediction, Monte Carlo robustness assessment, and 
Non-dominated Sorting Genetic Algorithm II (NSGA-II)-based multi-objective opti­
mization. The methodology is presented in a sequential manner to improve transpar­
ency, facilitate reproducibility, and clarify the practical implementation of the proposed 
framework. The individual components of the workflow are described in detail in the 
following subsections.
```

## PDF Page 013

```text
Page 13 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Database development

Database collection and screening procedure
The database used for model development was established through a systematic work­
flow involving data collection, screening, harmonization, and quality control to ensure 
consistency, traceability, and reproducibility. Similar database-development and quality-
control procedures have recently been adopted in machine-learning-based structural 
engineering studies to improve data transparency, reproducibility, and model reliabil­
ity [41, 42]. The adopted workflow follows the general principles of systematic evidence 
identification, screening, eligibility assessment, harmonization, and quality control while 
being specifically adapted for engineering database construction rather than clinical evi­
dence synthesis.

The compiled records were obtained exclusively from published peer-reviewed jour­
nal articles and well-documented experimental research programs reporting measured 
crack-width and crack-spacing responses for reinforced and prestressed concrete mem­
bers subjected to serviceability loading conditions. Numerical simulations, analytical 
predictions, and synthetically generated data were intentionally excluded to ensure that 
the proposed machine-learning models were developed solely from experimentally veri­
fied structural behaviour.

Database assembly comprised four sequential stages. Initially, potentially relevant 
experimental investigations were identified through a comprehensive literature sur­
vey covering reinforced and prestressed concrete serviceability research. Subsequently, 
duplicate publications, repeated datasets, incomplete records, and studies lacking suf­
ficient information for feature extraction were eliminated. The retained data were then 
harmonized by converting all reported variables into consistent SI units and unified 
engineering definitions. Finally, a comprehensive consistency-verification procedure was 
conducted to examine data integrity, identify reporting inconsistencies, and ensure com­
patibility among independent experimental programs before integration into a unified 
database.

Studies lacking complete information on reinforcement configuration, crack measure­
ments, loading conditions, or essential material properties were excluded because these 
variables are indispensable for physics-informed feature engineering and the develop­
ment of reliable machine-learning models. Furthermore, all retained records were 
systematically cross-checked against the original experimental publications to mini­
mize transcription errors, verify data consistency, and ensure the reliability of the final 
database.

Only records satisfying the predefined inclusion criteria were retained for subsequent 
machine-learning analysis. The resulting quality-controlled database comprised 19,863 
experimentally verified observations collected from 30 independent experimental pro­
grams. The database encompasses a broad range of structural configurations, material 
properties, reinforcement characteristics, prestressing levels, and loading conditions, 
providing a robust foundation for developing generalizable machine-learning models for 
serviceability assessment.

The selection of the adopted response categories and their statistical characteristics 
is presented in the following section. The complete database collection and screening 
workflow is illustrated in Fig. 2, whereas the corresponding inclusion and exclusion cri­
teria are summarized in Table 3.
```

## PDF Page 014

```text
Page 14 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 2  Workflow for database collection, screening, harmonization, quality control, and target-specific partitioning 
adopted for machine-learning model development

Database description
Following the quality-control procedure, the master database comprised 19,863 experi­
mentally verified observations collected from 30 independent experimental programs 
covering a broad range of reinforced and prestressed concrete members tested under 
serviceability loading conditions. The compiled database encompasses substantial vari­
ability in structural geometry, reinforcement detailing, material properties, prestressing 
characteristics, and loading conditions, thereby providing a robust experimental founda­
tion for developing generalizable machine-learning models.

The original master database contains five experimentally measured serviceability-
response categories describing different crack-width and crack-spacing quantities. 
Accordingly, the database was partitioned into target-specific datasets according to the 
prediction objective. To ensure statistically reliable model development while preserv­
ing broad coverage of structural configurations and testing conditions, only the three 
```

## PDF Page 015

```text
Page 15 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 3  Inclusion and exclusion criteria adopted during database development
Criterion
Inclusion
Exclusion
Source of data
Published peer-reviewed journal articles and 
established experimental research programs

Conference abstracts, review papers, the­
ses, numerical simulations, analytical stud­
ies, and synthetically generated datasets
Structural system
Reinforced and prestressed concrete members 
subjected to serviceability loading

Structural systems outside the scope of 
the present study
Response 
variables

Studies without experimentally measured 
serviceability responses
Data 
completeness

Experimentally measured crack-width and/or 
crack-spacing responses

Incomplete records or missing essential 
variables
Duplicate records
Unique experimental observations
Duplicate publications and repeated 
datasets
Unit consistency
Variables reported in consistent or convertible 
SI units

Records containing sufficient information for 
feature extraction

Irreconcilable unit systems or inconsistent 
engineering definitions
Quality control
Physically consistent observations passing 
data-integrity verification

Records containing reporting errors or 
physically inconsistent observations
Database 
compatibility

Records compatible with the adopted prepro­
cessing workflow and feature definitions

Records incompatible with the standard­
ized database structure

response categories containing the largest numbers of observations were selected for the 
present investigation. The remaining two response categories were retained within the 
master database but were not considered for model development because of their com­
paratively limited sample sizes.

The adopted datasets comprise 5,528 crack-width (wk) observations, 4,518 mean 
crack-spacing (sm) observations, and 4,515 maximum crack-spacing (smax) observa­
tions, giving 14,561 observations across the three response categories used for model 
development. These datasets correspond exclusively to the three response categories 
selected for machine-learning model development and should not be interpreted as rep­
resenting the complete master database. The remaining two response categories account 
collectively for 5,302 observations and were excluded from model development because 
of their comparatively limited sample sizes.

Throughout this manuscript, crack width (wk), mean crack spacing (sm), and maxi­
mum crack spacing (smax) denote the adopted response variables extracted from the 
original experimental database and employed as the prediction targets unless otherwise 
stated.

Table 4 summarizes the statistical characteristics of the adopted datasets, whereas 
Fig.  3 illustrates the response-category selection process from the original master 
database.

Physics-informed feature engineering
The predictive capability of machine-learning models depends not only on the quality 
of the available data but also on the engineering relevance of the adopted input features. 
Accordingly, a physics-informed feature-engineering strategy was adopted to preserve 
consistency with established crack-control principles while enhancing model inter­
pretability and generalization performance. In addition to the experimentally reported 
variables, mechanically meaningful interaction features were derived to represent the 
coupled effects of material properties, reinforcement characteristics, structural geom­
etry, stress conditions, and prestressing parameters.
```

### Detected grid for Table 3

| Criterion | Inclusion | Exclusion |
| --- | --- | --- |
| Source of data | Published peer-reviewed journal articles and | Conference abstracts, review papers, the­ |
|  | established experimental research programs | ses, numerical simulations, analytical stud­ |
|  |  | ies, and synthetically generated datasets |
| Structural system | Reinforced and prestressed concrete members | Structural systems outside the scope of |
|  | subjected to serviceability loading | the present study |
| Response | Experimentally measured crack-width and/or | Studies without experimentally measured |
| variables | crack-spacing responses | serviceability responses |
| Data | Records containing sufficient information for | Incomplete records or missing essential |
| completeness | feature extraction | variables |
| Duplicate records | Unique experimental observations | Duplicate publications and repeated |
|  |  | datasets |
| Unit consistency | Variables reported in consistent or convertible | Irreconcilable unit systems or inconsistent |
|  | SI units | engineering definitions |
| Quality control | Physically consistent observations passing | Records containing reporting errors or |
|  | data-integrity verification | physically inconsistent observations |
| Database | Records compatible with the adopted prepro­ | Records incompatible with the standard­ |
| compatibility | cessing workflow and feature definitions | ized database structure |

## PDF Page 016

```text
Page 16 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 4  Response-variable datasets adopted for machine-learning model development
Response Variable
Description
Number of 
Observations

Role in This 
Study
Crack width (wk)
Experimentally measured crack width 
extracted from the master database

5,528
Primary crack-
width prediction
Mean crack spacing (sm)
Experimentally measured mean crack spac­
ing extracted from the master database

4,518
Primary predic­
tion target
Maximum crack spacing 
(smax)

Experimentally measured maximum crack 
spacing extracted from the master database

4,515
Supplemen­
tary prediction 
target

The master database comprises 19,863 experimentally verified observations spanning five experimentally measured 
serviceability-response categories. Only the three response categories containing the largest numbers of observations 
were selected for machine-learning model development to ensure statistically reliable model training and validation. 
Consequently, the numbers reported in this table correspond exclusively to the adopted prediction targets and should 
not be interpreted as representing the complete master database

 

Fig. 3  Selection of the response-variable datasets adopted for machine-learning model development from the 
original experimental database containing five serviceability response categories

Initially, all candidate variables were evaluated for engineering relevance, complete­
ness, consistency, and redundancy. Variables containing insufficient information, exces­
sive missing values, or limited engineering significance were excluded from further 
analysis. The retained variables were standardized and subsequently combined to derive 
interaction features reflecting established crack-control mechanics. This procedure 
improved the physical consistency of the feature space while preserving compatibility 
with the underlying experimental observations.

The final feature set adopted for machine-learning model development is summa­
rized in Table 5, whereas the corresponding feature-engineering workflow is presented 
in Fig. 4. The derived variables were constructed exclusively from experimentally mea­
sured input parameters, including reinforcement stress, reinforcement ratio, member 
geometry, loading conditions, and material properties through mechanics-informed 
relationships established prior to model development. None of the engineered features 
incorporated information derived from the measured crack-width or crack-spacing 
responses. Consequently, all predictor variables remained fully independent of the tar­
get responses, thereby preventing target leakage during feature engineering. Although 
several derived features shared common predictor variables (e.g., reinforcement stress 
```

### Detected grid for Table 4

| Response Variable | Description | Number of | Role in This |
| --- | --- | --- | --- |
|  |  | Observations | Study |
| Crack width (wk) | Experimentally measured crack width | 5,528 | Primary crack- |
|  | extracted from the master database |  | width prediction |
| Mean crack spacing (sm) | Experimentally measured mean crack spac­ | 4,518 | Primary predic­ |
|  | ing extracted from the master database |  | tion target |
| Maximum crack spacing | Experimentally measured maximum crack | 4,515 | Supplemen­ |
| (smax) | spacing extracted from the master database |  | tary prediction |
|  |  |  | target |

## PDF Page 017

```text
Page 17 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 5  Original and physics-informed predictor variables adopted for machine-learning model 
development
Feature
Symbol
Unit
Engineering group
Feature type
Reinforcement stress
σs
MPa
Reinforcement
Original
Normalized bending moment
M/bd2
–
Loading
Derived
Reinforcement ratio
ρ
–
Reinforcement
Original
Applied bending moment
M
kN·m
Loading
Original
Stress-to-yield-strength ratio
σs/fy
–
Reinforcement
Derived
Yield strength
fy
MPa
Material
Original
Total reinforcement ratio*
ntotal
–
Reinforcement
Original
Cover-to-bar-diameter ratio
c/ϕ
–
Geometry
Derived
Reinforcement index
ρfy
MPa
Reinforcement
Derived
Minimum concrete cover
cmin
mm
Geometry
Original
Member width
b
mm
Geometry
Original
Maximum bar diameter
ϕmax
mm
Reinforcement
Original
Reinforcement steel area
As
mm2
Reinforcement
Original
Steel elastic modulus
Es
GPa
Material
Original
Member height
h
mm
Geometry
Original
Span length
Lspan
mm
Geometry
Original
Mean bar diameter
ϕmean
mm
Reinforcement
Original
Mean reinforcement depth†
zmean
mm
Geometry
Original
Mean concrete cover
cmean
mm
Geometry
Original
Minimum bar diameter
ϕmin
mm
Reinforcement
Original

The symbols and variable definitions follow the notation adopted in the original experimental database to preserve 
consistency and reproducibility. Derived variables were generated exclusively from predictor variables available prior to 
prediction using mechanics-informed relationships and did not incorporate information from the measured crack-width 
or crack-spacing responses, thereby preventing target leakage during feature engineering

 

Fig. 4  Workflow of the physics-informed feature-engineering procedure adopted for machine-learning model 
development

and the stress-to-yield-strength ratio), they were formulated exclusively from predictor 
variables available before prediction and therefore represent physics-informed feature 
engineering rather than information leakage. This strategy reduces the risk of target 
leakage during feature engineering and supports a less biased internal assessment of 
```

### Detected grid for Table 5

| Feature | Symbol | Unit | Engineering group | Feature type |
| --- | --- | --- | --- | --- |
| Reinforcement stress | σs | MPa | Reinforcement | Original |
| Normalized bending moment | M/bd2 | – | Loading | Derived |
| Reinforcement ratio | ρ | – | Reinforcement | Original |
| Applied bending moment | M | kN·m | Loading | Original |
| Stress-to-yield-strength ratio | σs/fy | – | Reinforcement | Derived |
| Yield strength | fy | MPa | Material | Original |
| Total reinforcement ratio* | ntotal | – | Reinforcement | Original |
| Cover-to-bar-diameter ratio | c/ϕ | – | Geometry | Derived |
| Reinforcement index | ρfy | MPa | Reinforcement | Derived |
| Minimum concrete cover | cmin | mm | Geometry | Original |
| Member width | b | mm | Geometry | Original |
| Maximum bar diameter | ϕmax | mm | Reinforcement | Original |
| Reinforcement steel area | As | mm2 | Reinforcement | Original |
| Steel elastic modulus | Es | GPa | Material | Original |
| Member height | h | mm | Geometry | Original |
| Span length | Lspan | mm | Geometry | Original |
| Mean bar diameter | ϕmean | mm | Reinforcement | Original |
| Mean reinforcement depth† | zmean | mm | Geometry | Original |
| Mean concrete cover | cmean | mm | Geometry | Original |
| Minimum bar diameter | ϕmin | mm | Reinforcement | Original |

## PDF Page 018

```text
Page 18 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

predictive transfer under the adopted GroupKFold validation framework. Although 
several derived variables share common engineering parameters (e.g., reinforcement 
stress and the stress-to-yield-strength ratio), these variables represent different physical 
aspects of structural behaviour and were intentionally retained to preserve engineering 
interpretability. Because the adopted LightGBM and CatBoost algorithms are tree-based 
ensemble-learning models, they are considerably less sensitive to multicollinearity than 
conventional linear regression models. Consequently, the final feature set was retained 
based on engineering relevance, physical interpretability, and predictive contribution 
rather than purely statistical correlation.

Machine-learning algorithms
Five widely adopted supervised ensemble-learning algorithms were comparatively 
evaluated to predict the three response variables: crack width (wk), mean crack spac­
ing (sm), and maximum crack spacing (smax). Random Forest (RF), Extra Trees (ET), 
Extreme Gradient Boosting (XGBoost), Light Gradient Boosting Machine (LightGBM), 
and CatBoost [28–32]. These algorithms were selected because they have consistently 
demonstrated strong predictive capability for nonlinear regression problems involving 
heterogeneous engineering datasets while providing robust generalization and compu­
tational efficiency.

Random Forest and Extra Trees employ decision-tree ensemble learning to improve 
prediction stability and reduce overfitting through the aggregation of multiple decision 
trees. In contrast, XGBoost, LightGBM, and CatBoost utilize gradient-boosting strate­
gies that iteratively improve prediction accuracy by sequentially refining the ensemble 
model. Their ability to capture complex nonlinear interactions among geometric, mate­
rial, reinforcement, loading, and prestressing parameters makes them particularly suit­
able for serviceability assessment of reinforced and prestressed concrete members.

Each algorithm was independently optimized and evaluated for each prediction target 
(wk, sm, and smax) using the GroupKFold cross-validation strategy described in the fol­
lowing section. The best-performing model for each response variable was subsequently 
selected based on predictive accuracy and generalization performance before being 
adopted for the subsequent explainability, uncertainty quantification, robustness assess­
ment, and multi-objective optimization analyses.

Hyperparameter configuration
Five widely adopted supervised ensemble-learning algorithms were comparatively evalu­
ated to predict the three response variables investigated in this study: crack width (wk), 
mean crack spacing (sm), and maximum crack spacing (smax). The evaluated algo­
rithms comprised Random Forest (RF), Extra Trees (ET), Extreme Gradient Boosting 
(XGBoost), Light Gradient Boosting Machine (LightGBM), and CatBoost. These algo­
rithms were selected because they have consistently demonstrated strong predictive 
capability for nonlinear regression problems involving heterogeneous engineering datas­
ets while providing robust generalization performance and computational efficiency.

Random Forest and Extra Trees employ decision-tree ensemble learning to improve 
prediction stability and reduce overfitting through the aggregation of multiple deci­
sion trees. In contrast, XGBoost, LightGBM, and CatBoost utilize gradient-boosting 
strategies that iteratively enhance predictive performance by sequentially refining the 
```

## PDF Page 019

```text
Page 19 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

ensemble model. Their ability to capture complex nonlinear interactions among geomet­
ric, material, reinforcement, loading, and prestressing parameters makes them particu­
larly suitable for predicting crack width and crack spacing in reinforced and prestressed 
concrete members.

To ensure transparency and facilitate reproducibility, Table  6 summarizes both the 
hyperparameter search ranges explored during model tuning and the final optimized 
values adopted for the deployed LightGBM and CatBoost models. The reported opti­
mized configurations correspond to the final models used throughout all subsequent 
analyses, including GroupKFold validation, SHAP-based interpretation, split conformal 
prediction, Monte Carlo robustness assessment, NSGA-II optimization, applicability-
domain screening, and the CrackWise-AI graphical user interface.

The reported hyperparameter configurations summarize both the search ranges 
explored during model tuning and the final optimized values adopted in the deployed 
models. Reporting both the hyperparameter search ranges and the optimized configura­
tions improves the transparency and reproducibility of the proposed machine-learning 
framework while facilitating independent implementation of the prediction, explain­
ability, uncertainty-quantification, robustness-assessment, optimization, applicabil­
ity-domain screening, and GUI stages. Accordingly, Table  6 documents the complete 
hyperparameter configuration of the final deployed models rather than only the adopted 
parameter values.

GroupKFold cross-validation
To obtain a reliable assessment of model generalization, five-fold GroupKFold cross-
validation [43] was adopted throughout the model-development process. Because the 
compiled database comprised observations collected from 30 independent experimental 
programs, all records originating from the same experimental program were assigned to 
a common group identifier. Consequently, observations from any individual experimen­
tal program were allocated exclusively to either the training or the testing subset within 
each validation fold, thereby ensuring complete separation between model development 
and performance evaluation.

Table 6  Hyperparameter search ranges and optimized configurations of the deployed machine-
learning models
Model
Hyperparameter
Search range
Optimized value
LightGBM (wk)
Number of estimators
[400, 800, 1200]
800
LightGBM (wk)
Learning rate
[0.02, 0.04, 0.06, 0.08]
0.02
LightGBM (wk)
Number of leaves
[15, 31, 63]
31
LightGBM (wk)
Maximum depth
[−1, 4, 6, 8]
4
LightGBM (wk)
Minimum child samples
[10, 20, 40]
10
LightGBM (wk)
Subsample
[0.75, 0.85, 1.0]
1.00
LightGBM (wk)
Column sampling
[0.75, 0.85, 1.0]
0.75
LightGBM (wk)
L1 regularization
[0.0, 0.01, 0.1]
0.10
LightGBM (wk)
L2 regularization
[0.0, 0.1, 1.0]
0.10
CatBoost (sm)
Number of iterations
[400, 800, 1200]
400
CatBoost (sm)
Tree depth
[4, 6, 8]
6
CatBoost (sm)
Learning rate
[0.02, 0.04, 0.06, 0.08]
0.06
CatBoost (sm)
L2 leaf regularization
[1.0, 3.0, 10.0]
3.00
CatBoost (sm)
Subsample
[0.75, 0.85, 1.0]
0.75
```

### Detected grid for Table 6

| Model | Hyperparameter | Search range | Optimized value |
| --- | --- | --- | --- |
| LightGBM (wk) | Number of estimators | [400, 800, 1200] | 800 |
| LightGBM (wk) | Learning rate | [0.02, 0.04, 0.06, 0.08] | 0.02 |
| LightGBM (wk) | Number of leaves | [15, 31, 63] | 31 |
| LightGBM (wk) | Maximum depth | [−1, 4, 6, 8] | 4 |
| LightGBM (wk) | Minimum child samples | [10, 20, 40] | 10 |
| LightGBM (wk) | Subsample | [0.75, 0.85, 1.0] | 1.00 |
| LightGBM (wk) | Column sampling | [0.75, 0.85, 1.0] | 0.75 |
| LightGBM (wk) | L1 regularization | [0.0, 0.01, 0.1] | 0.10 |
| LightGBM (wk) | L2 regularization | [0.0, 0.1, 1.0] | 0.10 |
| CatBoost (sm) | Number of iterations | [400, 800, 1200] | 400 |
| CatBoost (sm) | Tree depth | [4, 6, 8] | 6 |
| CatBoost (sm) | Learning rate | [0.02, 0.04, 0.06, 0.08] | 0.06 |
| CatBoost (sm) | L2 leaf regularization | [1.0, 3.0, 10.0] | 3.00 |
| CatBoost (sm) | Subsample | [0.75, 0.85, 1.0] | 0.75 |

## PDF Page 020

```text
Page 20 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Compared with conventional random train–test splitting, the adopted validation strat­
egy reduces the risk of information leakage between observations from the same experi­
mental program and limits the optimistic bias that can arise when closely related records 
appear in both training and testing subsets. It therefore provides a more rigorous inter­
nal assessment of transfer to held-out experimental programs within the compiled data­
base. The reported performance should not, however, be interpreted as a substitute for 
validation on a fully external dataset collected independently of the database-develop­
ment process.

Performance evaluation metrics
The predictive performance of the investigated machine-learning algorithms was quanti­
tatively evaluated using three widely adopted regression metrics: the coefficient of deter­
mination (R2), the root mean square error (RMSE), and the mean absolute error (MAE). 
These complementary metrics collectively assess the goodness-of-fit, prediction error 
magnitude, and average prediction deviation between the experimentally measured and 
model-predicted responses.

The coefficient of determination (R2), which quantifies the proportion of variance in 
the experimental observations explained by the prediction model, is defined as

ay

-eq -Equa

di s p l

	

The root mean square error (RMSE), which provides greater emphasis on larger predic­
tion errors, is expressed as

a
y
-
e q

E
q

disp l

-

ub

	

The mean absolute error (MAE), representing the average magnitude of the prediction 
errors irrespective of their direction, is calculated as.

inl ine-eq-IEq
1
where inline-eq-IEq2 and inline-eq-IEq3 denote the experimen­

tally measured and predicted response values for the inline-eq-IEq4 observation, respectively; inline-eq-IEq5 
denotes the mean of the experimentally measured response values, and inline-eq-IEq6 is the total 
number of observations. Higher values of R2 together with lower values of RMSE and 
MAE indicate superior predictive performance, stronger agreement between experi­
mental and predicted responses, and improved model accuracy.

SHAP-based explainability
Although ensemble-learning algorithms often achieve excellent predictive performance, 
their black-box nature limits engineering interpretability and practical adoption. To 
improve model transparency, SHAP assigns an additive contribution (Shapley value) [25, 
26] to each predictor variable were employed to quantify the contribution of each input 
feature to the predicted wk and sm responses. Based on cooperative game theory, SHAP 
assigns a Shapley value to each feature, thereby providing consistent interpretation of 
complex nonlinear machine-learning models.

For a prediction model inline-eq-IEq7, SHAP represents the model output as an additive The 
SHAP explanation model is expressed as.
```

## PDF Page 021

```text
Page 21 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

inli n e- e q-

IEq 8 where inline-eq-IEq9 denotes the model prediction for the input fea­

ture vector inline-eq-IEq10, inline-eq-IEq11 is the baseline prediction corresponding to the expected model out­
put over the training dataset, inline-eq-IEq12 denotes the total number of predictor variables, and 
inline-eq-IEq13 represents the SHAP value quantifying the contribution of the inline-eq-IEq14 feature to the final 
prediction.

Both global and local SHAP analyses were performed in this study. Global interpreta­
tion was used to rank the relative importance of the predictor variables based on their 
mean absolute SHAP values, whereas local interpretation was employed to explain the 
contribution of individual features to specific model predictions. This dual-level inter­
pretation provides engineering insight into the governing mechanisms controlling wk 
and sm responses while facilitating direct comparison between the learned feature–
response relationships and established crack-control principles.

Split conformal prediction
Reliable uncertainty quantification is essential for engineering decision-making because 
deterministic point predictions alone cannot fully represent the uncertainty associ­
ated with heterogeneous experimental observations [44, 45]. Therefore, split conformal 
prediction was adopted to construct distribution-free prediction intervals with finite-
sample coverage guarantees, thereby complementing the deterministic predictions gen­
erated by the developed machine-learning models.

Compared with Bayesian machine-learning approaches, split conformal prediction 
provides a distribution-free uncertainty-quantification framework that does not require 
prior probabilistic assumptions regarding the prediction-error distribution or the 
underlying machine-learning model. Bayesian methods estimate predictive uncertainty 
through posterior probability distributions, enabling a comprehensive probabilistic 
characterization of prediction uncertainty; however, they generally require explicit prob­
abilistic modeling, prior distributions, and greater computational effort, particularly for 
complex ensemble-learning algorithms.

In contrast, split conformal prediction can be applied as a model-agnostic wrap­
per around any regression model while providing finite-sample coverage guarantees 
under the assumption of exchangeable calibration data. Nevertheless, unlike Bayesian 
approaches, conformal prediction produces prediction intervals rather than complete 
posterior distributions and therefore provides less detailed probabilistic information.

Considering the heterogeneous experimental database, the adopted tree-based ensem­
ble models (LightGBM and CatBoost), and the objective of providing reliable engi­
neering decision support, split conformal prediction was selected because it provides 
distribution-free uncertainty quantification, finite-sample coverage guarantees, compu­
tational efficiency, and straightforward integration with the developed machine-learning 
framework.

The conformal prediction interval is defined as

	
di s play-e q -E quc

where inline-eq-IEq15 denotes the prediction interval, inline-eq-IEq16 is the predicted response, and inline-eq-IEq17 is the 
conformal quantile estimated from the calibration residuals.

The conformal quantile is expressed as
```

## PDF Page 022

```text
Page 22 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

y

	
d i spla

-e q-Equd

where inline-eq-IEq18 denotes the empirical in l ine-eq-IEq19-quantile of the absolute calibration residu­
als, inline-eq-IEq20 and inline-eq-IEq21 denote the experimentally measured and predicted response values 
for the inline-eq-IEq22 calibration observation, respectively, inline-eq-IEq23 is the total number of calibration 
observations, and inline-eq-IEq24 is the significance level corresponding to the desired confidence 
level.

The performance of the conformal prediction intervals was evaluated using the predic­
tion interval coverage probability (PICP), mean prediction interval width (MPIW), and 
prediction interval normalized average width (PINAW).

The prediction interval coverage probability (PICP) is defined as

disp l a

-
e

q ue

y

	

q-E

where inline-eq-IEq25 is the indicator function, which equals 1 if the experimentally measured 
response inline-eq-IEq26 lies within the prediction interval inline-eq-IEq27, and 0 otherwise.

The mean prediction interval width (MPIW) is expressed as

disp l a

-
e

quf

y

	

q-E

where inline-eq-IEq28 and inline-eq-IEq29 denote the upper and lower bounds of the prediction interval for the inline-eq-IEq30 
observation, respectively.

The prediction interval normalized average width (PINAW) is defined as

displ a
y-eq
-Equ
g

	

where inli

ne-eq-IEq31 and inli

ne-eq-IEq32 denote the maximum and minimum experimentally measured 

response values in the dataset, respectively. An effective conformal prediction model 
should achieve high prediction interval coverage while maintaining narrow prediction 
intervals, thereby providing reliable and informative uncertainty estimates for engineer­
ing decision-making.

Monte Carlo-based robustness assessment
Monte Carlo simulation was employed to evaluate the robustness of the developed 
machine-learning models under bounded uncertainty in the governing predictor vari­
ables. Whereas split conformal prediction quantifies predictive uncertainty associ­
ated with the model outputs, Monte Carlo simulation evaluates the sensitivity of the 
predicted crack responses to plausible variations in the principal design parameters. 
Consequently, the proposed robustness assessment complements the uncertainty-quan­
tification framework by examining the stability of the developed models under realistic 
engineering variability.

The governing predictor variables identified through the SHapley Additive exPlana­
tions (SHAP) analysis—including reinforcement stress, reinforcement ratio, applied 
bending moment, normalized bending demand, and cover-related parameters—
were independently perturbed by up to ± 15% of their nominal values using uniform 
```

## PDF Page 023

```text
Page 23 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

probability distributions. The adopted ± 15% perturbation range was selected to repre­
sent a moderate bounded engineering uncertainty scenario encompassing the combined 
effects of material variability, construction-related variability, reinforcement detailing, 
and experimental measurements. It should not be interpreted as a code-prescribed 
tolerance for any individual design variable. Instead, the selected perturbation level 
provides a practical engineering approximation for evaluating the robustness of the pro­
posed machine-learning framework under realistic uncertainty conditions. This engi­
neering uncertainty scenario is consistent with commonly adopted bounded-uncertainty 
approaches in structural reliability and engineering uncertainty quantification when sta­
tistically calibrated probability distributions for all governing variables are unavailable or 
inconsistent across multiple experimental sources [44, 45].

A uniform probability distribution was adopted because comprehensive statistical 
information describing the underlying probability density functions of all governing 
variables was unavailable owing to the integration of data from multiple independent 
experimental studies. Consequently, equal probability was assigned to all values within 
the prescribed uncertainty bounds, providing a neutral and distribution-indepen­
dent representation of bounded uncertainty while avoiding unsupported probabilistic 
assumptions regarding the statistical behaviour of individual variables. This representa­
tion is particularly suitable for heterogeneous experimental databases assembled from 
multiple independent research programs, where consistent probabilistic characteriza­
tion of all governing variables cannot be reliably established [44, 45].

A total of 5,000 Monte Carlo realizations were generated, and the best-performing 
machine-learning models were used to predict the corresponding wk and sm responses 
for each realization. The resulting response distributions were statistically characterized 
using the mean, standard deviation, coefficient of variation (COV), percentile-based 
confidence limits, and the probability of exceeding the widely adopted serviceability 
crack-width limit of 0.30  mm recommended by Eurocode 2 (EN 1992–1-1) for rein­
forced concrete members under normal environmental exposure conditions (e.g., XC 
exposure classes) subjected to serviceability loading combinations [1].

Although alternative perturbation magnitudes and probability distributions could also 
be considered, the present study adopted a representative engineering uncertainty sce­
nario to evaluate the robustness of the proposed framework under bounded uncertainty. 
The investigation of alternative perturbation levels and probabilistic assumptions may 
provide additional insights into model robustness and therefore represents an important 
direction for future investigations.

Multi-objective optimization using NSGA-II
Following the development and validation of the surrogate machine-learning models, a 
multi-objective optimization framework was established to identify reinforcement con­
figurations that improve structural serviceability. The Non-dominated Sorting Genetic 
Algorithm II (NSGA-II) was selected because of its proven capability to efficiently solve 
engineering optimization problems involving conflicting objectives while maintaining pop­
ulation diversity and promoting convergence toward the Pareto-optimal front  [38].The 
trained machine-learning models served as computationally efficient surrogate evalua­
tors, enabling rapid assessment of candidate design solutions throughout the evolution­
ary optimization process.
```

## PDF Page 024

```text
Page 24 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Selection of optimization decision variables
Although the SHAP analysis presented in Sect. " Results and discussion" identifies the 
variables that exert the greatest influence on wk and sm predictions, feature importance 
alone does not constitute an appropriate criterion for selecting optimization decision 
variables. Explainable artificial intelligence quantifies the contribution of individual pre­
dictors to the model response, whereas multi-objective optimization requires variables 
that can be modified directly by structural designers while preserving the prescribed 
structural configuration, loading conditions, and material specifications. Accordingly, 
the optimization variables were selected according to engineering controllability rather 
than predictive importance alone.

Based on this engineering rationale, four practically controllable variables were 
retained as the optimization decision variables: reinforcement ratio (ρ), average concrete 
cover (c), average reinforcement diameter (ϕ), and prestressing steel area (Ap). These 
quantities are routinely determined during reinforcement detailing and can be adjusted 
without altering the structural system, member geometry, externally applied actions, or 
specified material properties. Furthermore, they directly influence crack development 
through reinforcement distribution, bond behaviour, stress transfer, crack-control effi­
ciency, and pre-stressing effectiveness, making them particularly suitable for serviceabil­
ity-oriented optimization.

Expanding the optimization variable set to include loading-related or response-depen­
dent parameters, such as normalized bending demand (M/Mu) or reinforcement stress 
(σs), would fundamentally transform the proposed optimization from a reinforcement-
detailing optimization problem into a comprehensive structural redesign problem. These 
variables are typically established during earlier stages of structural analysis and design 
and are not independently adjustable during reinforcement detailing. Consequently, 
they were intentionally treated as fixed design conditions to preserve the practical engi­
neering scope and intended application of the proposed decision-support framework.

Consequently, the proposed Non-dominated Sorting Genetic Algorithm II (NSGA-
II) framework should be interpreted as a detailing-oriented optimization methodology 
intended to determine optimal reinforcement configurations for prescribed structural 
demands rather than perform global structural optimization. This strategy preserves 
consistency with conventional reinforced and prestressed concrete design practice while 
maintaining the physical interpretation established through the SHapley Additive exPla­
nations (SHAP) analysis, thereby ensuring that the generated Pareto-optimal solutions 
remain mechanically meaningful, practically feasible, and directly applicable to engi­
neering design [38].

Accordingly, only the practically controllable detailing parameters identified in Table 7 
were retained as optimization decision variables in the subsequent NSGA-II framework. 
The optimization simultaneously minimizes the predicted crack width and mean crack 
spacing according to

	
dis pla y-eq-Equh

	
dis pla y-eq-Equi

where inl ine-eq-IEq33 and inl ine-eq-IEq34 denote the machine-learning prediction models for the 
adopted crack-width and mean crack-spacing responses, respectively.
```

## PDF Page 025

```text
Page 25 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 7  Engineering rationale for selecting optimization decision variables based on SHAP 
interpretation
Variable
Engineering 
significance

Controlla­
ble during 
detailing

Engineering justification

✗
Represents the structural response under the pre­
scribed loading condition and therefore cannot 
be adjusted independently during reinforcement 
detailing
Applied bending 
moment (M)

Reinforcement 
stress (σs)

Governs reinforcement 
stress state and crack 
formation

✗
Determined by externally applied loading and 
structural analysis rather than reinforcement 
design decisions
Normalized bend­
ing demand (M/
Mu)

Governs structural 
demand

✗
Derived from loading and sectional capacity; 
consequently, it is not an independent design 
variable
Effective depth (d)
Defines sectional 
geometry and flexural 
resistance

Indicates the relative 
demand level

✗
Established during preliminary member sizing 
and maintained unchanged throughout the 
detailing stage
Concrete compres­
sive strength (fc′)

Material property
✗*
Selected during material specification and 
intentionally maintained constant throughout the 
optimization process
Steel yield strength 
(fy)

Material property
✗*
Represents the selected reinforcement grade rath­
er than a parameter controlled during detailing
Reinforcement 
ratio (ρ)

✓
Directly adjustable during detailing and 
strongly influences wk and sm, and reinforcement 
efficiency
Average concrete 
cover (c)

Governs reinforcement 
demand and crack-
control performance

✓
Routinely specified during detailing and can 
be modified without affecting the structural 
configuration
Average reinforce­
ment diameter (ϕ)

Influences bond behav­
iour, durability, and crack 
development

✓
Directly affects crack distribution, reinforcement 
layout, and crack-control performance while 
remaining practically adjustable
Prestressing steel 
area/normalized Aₚ 
indicator

Controls reinforcement 
distribution and bond 
characteristics

Governs prestressing 
level and serviceability 
behaviour

✓
Represents a principal detailing parameter that 
directly controls prestressing effectiveness and 
cracking performance

Concrete compressive strength and steel yield strength were intentionally treated as fixed design parameters because 
the objective of the proposed framework is reinforcement-detailing optimization under prescribed material properties, 
structural geometry, and loading conditions rather than complete structural redesign

The multi-objective optimization problem can therefore be expressed as

	
disp l ay-eq-Eq uj

subject to

	
di s p l ay-eq-Equk

where inline-eq-IEq35 denotes the vector of decision variables, while inline-eq-IEq36 and inline-eq-IEq37 denote the lower and 
upper bounds assigned to each decision variable based on the 5th and 95th percentiles 
of the experimentally observed distributions.

The NSGA-II optimization was implemented using pymoo version 0.6.2 [39] with 
the parameter configuration summarized in Table 8. A population size of 100 individu­
als was evolved for 150 generations using a fixed random seed of 42 to ensure repro­
ducibility. The NSGA-II optimization employed the default operators provided by the 
adopted pymoo implementation, including simulated binary crossover (SBX) with a 
crossover probability of 0.90 and a distribution index of 15, polynomial mutation (PM) 
with a mutation probability of 0.90 and a distribution index of 20, tournament selec­
tion with a selection pressure of 2, and rank-and-crowding survival. The optimization 
```

### Detected grid for Table 7

| Variable | Engineering | Controlla­ | Engineering justification |
| --- | --- | --- | --- |
|  | significance | ble during |  |
|  |  | detailing |  |
| Reinforcement | Governs reinforcement | ✗ | Represents the structural response under the pre­ |
| stress (σs) | stress state and crack |  | scribed loading condition and therefore cannot |
|  | formation |  | be adjusted independently during reinforcement |
|  |  |  | detailing |
| Applied bending | Governs structural | ✗ | Determined by externally applied loading and |
| moment (M) | demand |  | structural analysis rather than reinforcement |
|  |  |  | design decisions |
| Normalized bend­ | Indicates the relative | ✗ | Derived from loading and sectional capacity; |
| ing demand (M/ | demand level |  | consequently, it is not an independent design |
| Mu) |  |  | variable |
| Efef ctive depth (d) | Defines sectional | ✗ | Established during preliminary member sizing |
|  | geometry and flexural |  | and maintained unchanged throughout the |
|  | resistance |  | detailing stage |
| Concrete compres­ | Material property | ✗* | Selected during material specification and |
| sive strength (fc′) |  |  | intentionally maintained constant throughout the |
|  |  |  | optimization process |
| Steel yield strength | Material property | ✗* | Represents the selected reinforcement grade rath­ |
| (fy) |  |  | er than a parameter controlled during detailing |
| Reinforcement | Governs reinforcement | ✓ | Directly adjustable during detailing and |
| ratio (ρ) | demand and crack- |  | strongly influences wk and sm, and reinforcement |
|  | control performance |  | efficiency |
| Average concrete | Influences bond behav­ | ✓ | Routinely specified during detailing and can |
| cover (c) | iour, durability, and crack |  | be modified without afef cting the structural |
|  | development |  | configuration |
| Average reinforce­ | Controls reinforcement | ✓ | Directly afef cts crack distribution, reinforcement |
| ment diameter (ϕ) | distribution and bond |  | layout, and crack-control performance while |
|  | characteristics |  | remaining practically adjustable |
| Prestressing steel | Governs prestressing | ✓ | Represents a principal detailing parameter that |
| area/normalized Aₚ | level and serviceability |  | directly controls prestressing efef ctiveness and |
| indicator | behaviour |  | cracking performance |

## PDF Page 026

```text
Page 26 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 8  NSGA-II parameter configuration adopted in the multi-objective optimization
Parameter
Adopted value
Software/library
pymoo version 0.6.2
Algorithm
NSGA-II
Constructor
NSGA2(pop_size = 100)
Population size
100
Number of generations
150
Termination criterion
get_termination("n_gen", 150)
Random seed
42
Crossover operator
Simulated Binary Crossover (SBX)
Crossover probability
0.90
Crossover distribution index
15
Mutation operator
Polynomial Mutation (PM)
Mutation probability
0.90
Mutation distribution index
20
Selection method
Tournament selection
Selection pressure
2
Survival operator
Rank-and-crowding
Number of objectives
2: minimize wk_pred and sm_pred
Number of decision variables
4: ρ, c, ϕ, and normalized Aₚ indicator
Decision-variable bounds
ρ:0.003351–0.031416; c: 20–50 mm; 
ϕ: 10–26 mm; normalized Aₚ indica­
tor: 0–1 × 10⁻⁶
Wall-clock computation time
237.790 s for minimize(…)
Pareto solutions returned
100

The optimization parameters correspond to the final NSGA-II implementation adopted in the study. The decision-variable 
bounds were defined using the 5th and 95th percentiles of the quality-controlled experimental database to restrict the 
search to representative engineering conditions

was terminated using the generation-based criterion get_termination("n_gen", 150). The 
wall-clock computation time for the minimize(…) procedure was 237.790 s, yielding 100 
Pareto-optimal solutions.

To improve engineering realism during the optimization process, all decision variables 
were constrained to the experimentally observed ranges represented by the 5th and 
95th percentiles of the quality-controlled database rather than the absolute minimum 
and maximum values. This percentile-based bounding strategy reduces the influence 
of extreme observations and limits the possibility of unrealistic extrapolation during 
surrogate-based optimization by restricting the search to representative experimental 
conditions. Furthermore, for the illustrative case study, the representative Pareto-opti­
mal solution had a predicted crack width of 0.05259 mm, below the adopted 0.30 mm 
serviceability reference limit from Eurocode 2 (EN 1992–1-1) [1], while simultaneously 
minimizing the predicted crack width and mean crack spacing.

To further assess whether that the representative Pareto-optimal solution was not 
located in an extrapolated region of the surrogate-model domain, an applicability-
domain (AD) assessment was performed in the four-dimensional optimization space 
defined by the reinforcement ratio (ρ), average concrete cover (c), average reinforcement 
diameter (ϕ), and prestressing steel area (Aₚ). A four-dimensional convex hull was con­
structed using the corresponding training observations, and the representative Pareto-
optimal solution was subsequently evaluated against this hull. The optimized solution 
was confirmed to lie inside the convex hull of the training data. In addition, all four opti­
mization variables remained within the corresponding 5th-95th percentile ranges of the 
experimental database, and the nearest-neighbor distance to the training observations 
```

### Detected grid for Table 8

| Parameter | Adopted value |
| --- | --- |
| Software/library | pymoo version 0.6.2 |
| Algorithm | NSGA-II |
| Constructor | NSGA2(pop_size = 100) |
| Population size | 100 |
| Number of generations | 150 |
| Termination criterion | get_termination("n_gen", 150) |
| Random seed | 42 |
| Crossover operator | Simulated Binary Crossover (SBX) |
| Crossover probability | 0.90 |
| Crossover distribution index | 15 |
| Mutation operator | Polynomial Mutation (PM) |
| Mutation probability | 0.90 |
| Mutation distribution index | 20 |
| Selection method | Tournament selection |
| Selection pressure | 2 |
| Survival operator | Rank-and-crowding |
| Number of objectives | 2: minimize wk_pred and sm_pred |
| Number of decision variables | 4: ρ, c, ϕ, and normalized Aₚ indicator |
| Decision-variable bounds | ρ:0.003351–0.031416; c: 20–50 mm; |
|  | ϕ: 10–26 mm; normalized Aₚ indica­<br>tor: 0–1 × 10⁻⁶ |
| Wall-clock computation time | 237.790 s for minimize(…) |
| Pareto solutions returned | 100 |

## PDF Page 027

```text
Page 27 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

was 1.773 in the scaled optimization-variable space. Collectively, these results indi­
cate that the selected solution lies within the screened four-dimensional optimization-
variable domain rather than outside the convex hull used for this applicability-domain 
assessment. To facilitate interpretation of the applicability-domain assessment, the prin­
cipal quantitative indicators obtained from the convex-hull and nearest-neighbor analy­
ses are summarized in Table 9.

The resulting set of non-dominated solutions constitutes the Pareto front, providing 
mechanically meaningful and practically feasible reinforcement-detailing alternatives 
that simultaneously minimize the predicted crack width (wk) and mean crack spacing 
(sm) while remaining consistent with conventional reinforced and prestressed concrete 
design practice. Accordingly, the proposed NSGA-II framework supports serviceability-
oriented reinforcement-detailing decisions under prescribed structural geometry, load­
ing conditions, and material properties rather than global structural optimization.

Illustrative serviceability design example
To demonstrate the practical applicability of the proposed framework, a representative 
structural member selected from the compiled experimental database was adopted as 
an illustrative design example. The trained machine-learning models were first used to 
predict the serviceability responses of the baseline design, after which the NSGA-II opti­
mization framework was applied to generate Pareto-optimal reinforcement-detailing 
alternatives.

The baseline and optimized designs were subsequently compared in terms of the pre­
dicted crack width (wk), mean crack spacing (sm), and reinforcement demand. The cor­
responding improvement in the serviceability indicators was quantified by comparing 
the optimized predictions with those obtained for the baseline configuration.

The percentage improvement of each serviceability indicator was calculated as

d i splay - eq-E

	

qul

Table 9  Applicability-domain assessment of the representative NSGA-II Pareto-optimal solution
Assessment item
Result
Applicability-domain assessment method
Four-dimensional convex 
hull (ρ, c, ϕ, Aₚ)
Convex hull successfully constructed
Yes
Convex hull dimensionality
4
Number of observations used for applicability-domain screening
19,863
Number of convex-hull vertices
33
Representative solution located inside convex hull
Yes
Signed distance to convex hull
0.000
Nearest-neighbor distance
1.773 (scaled optimization-
variable space)
Reinforcement ratio (ρ) within 5th–95th percentile range
Yes
Average concrete cover (c) within 5th–95th percentile range
Yes
Average reinforcement diameter (ϕ) within 5th–95th percentile range
Yes
Normalized Aₚ indicator within 5th-95th percentile range
Yes*
Overall applicability-domain status
Inside screened four-dimen­
sional applicability domain

For the representative non-prestressed design, the normalized Aₚ indicator was set to 0.0 in the optimization input vector. 
Consequently, the optimized solution remained within the applicability domain defined by the training data for the 
adopted non-prestressed case-study scenario
```

### Detected grid for Table 9

| Assessment item | Result |
| --- | --- |
| Applicability-domain assessment method | Four-dimensional convex |
|  | hull (ρ, c, ϕ, Aₚ) |
| Convex hull successfully constructed | Yes |
| Convex hull dimensionality | 4 |
| Number of observations used for applicability-domain screening | 19,863 |
| Number of convex-hull vertices | 33 |
| Representative solution located inside convex hull | Yes |
| Signed distance to convex hull | 0.000 |
| Nearest-neighbor distance | 1.773 (scaled optimization- |
|  | variable space) |
| Reinforcement ratio (ρ) within 5th–95th percentile range | Yes |
| Average concrete cover (c) within 5th–95th percentile range | Yes |
| Average reinforcement diameter (ϕ) within 5th–95th percentile range | Yes |
| Normalized Aₚ indicator within 5th-95th percentile range | Yes* |
| Overall applicability-domain status | Inside screened four-dimen­ |
|  | sional applicability domain |

## PDF Page 028

```text
Page 28 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

where inline-eq-IEq38 denotes the percentage improvement, inline-eq-IEq39 is the response value corresponding 
to the baseline (reference) design, and inline-eq-IEq40 is the corresponding response value obtained 
from the optimized design.

This illustrative example demonstrates how the proposed explainable and uncertainty-
aware framework supports practical serviceability-oriented reinforcement detailing by 
simultaneously improving crack-control performance, reducing mean crack spacing, 
and assisting engineers in identifying efficient reinforcement configurations while main­
taining the prescribed structural geometry, material properties, and loading conditions. 
Consequently, the proposed methodology provides a transparent and practical engi­
neering decision-support framework for serviceability-oriented reinforcement detailing.

Implementation environment
All data preprocessing, feature engineering, machine-learning model development, 
hyperparameter optimization, performance evaluation, explainability analysis, uncer­
tainty quantification, robustness assessment, and multi-objective optimization were 
implemented in Python. The computational workflow employed widely used open-
source scientific libraries, including NumPy, Pandas, Scikit-learn [43], XGBoost, Light­
GBM, CatBoost, SHAP, Optuna, and pymoo [39].

Model development was performed using the Google Colab cloud-computing envi­
ronment, which provided the computational resources required for repeated Group­
KFold cross-validation, Bayesian hyperparameter optimization, explainable artificial 
intelligence (XAI) analysis, split conformal prediction, Monte Carlo robustness assess­
ment, and NSGA-II multi-objective optimization. The proposed computational frame­
work was designed to ensure reproducibility, computational efficiency, scalability, and 
straightforward future extension to additional serviceability indicators, experimental 
datasets, and machine-learning algorithms.

Results and discussion

Predictive performance of machine learning models
The predictive performance of the investigated machine-learning algorithms was eval­
uated using five-fold GroupKFold cross-validation to assess their generalization capa­
bility across independent experimental programs. Five ensemble-learning algorithms, 
namely Random Forest (RF), Extra Trees (ET), Extreme Gradient Boosting (XGBoost), 
Light Gradient Boosting Machine (LightGBM), and CatBoost, were trained, optimized, 
and comparatively evaluated for each response variable. Among the investigated models, 
the optimized algorithms achieved coefficients of determination (R2) of 0.808 for crack-
width (wk) prediction, 0.672 for mean crack-spacing (sm) prediction, and 0.552 for max­
imum crack-spacing (smax) prediction, indicating that wk and sm were predicted with 
substantially greater accuracy than smax.

The comparatively lower predictive performance obtained for smax is attributed to 
its inherently stochastic nature and pronounced sensitivity to localized cracking phe­
nomena, specimen-specific conditions, and experimental variability. Unlike wk and 
sm, which represent relatively stable global serviceability indicators, smax is governed 
by isolated extreme crack events that are inherently difficult to predict consistently 
across heterogeneous experimental programs. Consequently, smax was retained as a 
supplementary serviceability indicator rather than a primary optimization objective. The 
```

## PDF Page 029

```text
Page 29 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

subsequent explainability, uncertainty quantification, robustness assessment, and multi-
objective optimization analyses therefore focused on wk and sm, as these response vari­
ables demonstrated superior predictive performance together with greater engineering 
relevance for serviceability-oriented design and assessment.

GroupKFold validation results
To evaluate the generalization capability of the developed machine-learning models, 
predictions obtained using the five-fold GroupKFold cross-validation procedure were 
compared with the corresponding experimentally measured responses. Figure 5 pres­
ents the measured-versus-predicted crack-width results obtained using the optimized 
LightGBM model.

Figure 5 demonstrates strong agreement between the experimentally measured and 
predicted crack-width responses. The optimized LightGBM model achieved a coeffi­
cient of determination (R2) of 0.808, together with an RMSE of 0.0550 mm and an MAE 
of 0.0320  mm, indicating good predictive performance and generalization across the 
experimental programs represented in the adopted GroupKFold validation framework, 
Fig. 6 presents the corresponding validation results for mean crack spacing.

For sm prediction, the optimized CatBoost model achieved an R2 of 0.672, an RMSE of 
0.1266 m, and an MAE of 0.0565 m under GroupKFold validation, indicating moderate 
predictive capability for transfer to held-out experimental programs within the compiled 
database.

The adoption of five-fold GroupKFold cross-validation provides a substantially more 
rigorous assessment of model generalization than a conventional random train–test split 
because all observations originating from the same experimental program are assigned 

 

Fig. 5  Measured versus predicted crack width obtained using GroupKFold cross-validation (5,528 samples). The 
optimized LightGBM model achieved an R2 of 0.808, an RMSE of 0.0550 mm, and an MAE of 0.0320 mm
```

## PDF Page 030

```text
Page 30 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 6  Measured versus predicted mean crack spacing obtained using GroupKFold cross-validation (4,518 sam­
ples). The optimized CatBoost model achieved an R2 of 0.672, an RMSE of 0.1266 m, and an MAE of 0.0565 m

exclusively to either the training or the testing subset within each validation fold [43]. 
Consequently, the reported performance metrics provide a more conservative internal 
estimate of transfer to experimental programs held out from the corresponding valida­
tion folds within the compiled database.

Although the conventional performance metrics demonstrated satisfactory predictive 
performance, complementary residual diagnostic analyses were conducted to further 
evaluate the statistical adequacy of the optimized models. The residual diagnostic anal­
yses were performed using a representative held-out validation fold from the adopted 
five-fold GroupKFold cross-validation procedure. Consequently, the diagnostic plots 
presented in Figs. 7 and 8 correspond to this individual validation fold, whereas the pre­
dictive performance reported in Figs. 5 and 6 is based on the aggregated out-of-fold pre­
dictions obtained from all five validation folds.

Residual-versus-predicted plots, normal Q–Q plots, scale–location plots, and residual 
histograms were employed to assess prediction bias, residual normality, and potential 
heteroscedasticity for crack-width and mean crack-spacing prediction. The correspond­
ing residual diagnostic results for the optimized LightGBM and CatBoost models are 
presented in Figs. 7 and 8, respectively.

The residual diagnostic results presented in Figs.  7 and 8 provide complementary 
evidence supporting the statistical adequacy and predictive reliability of the optimized 
models. The residuals are generally distributed around the zero-error line without evi­
dent systematic trends, indicating limited prediction bias and no evidence of signifi­
cant model misspecification. The normal Q–Q plots indicate that the residuals closely 
follow the theoretical normal distribution over the central portion of the distribution, 
```

## PDF Page 031

```text
Page 31 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 7  Residual diagnostic assessment of the optimized LightGBM model for crack-width prediction on a rep­
resentative validation fold from the adopted five-fold GroupKFold cross-validation procedure: a residuals versus 
predicted values, b normal Q–Q plot of residuals, c scale–location plot for heteroscedasticity assessment, and d 
histogram of residuals with the fitted normal distribution

 

Fig. 8  Residual diagnostic assessment of the optimized CatBoost model for mean crack-spacing prediction on a 
representative validation fold from the adopted five-fold GroupKFold cross-validation procedure: a residuals versus 
predicted values, b normal Q–Q plot of residuals, c scale–location plot for heteroscedasticity assessment, and d 
histogram of residuals with the fitted normal distribution
```

## PDF Page 032

```text
Page 32 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

with moderate deviations observed in the distribution tails owing to the heterogeneous 
nature of the compiled experimental database and the inherent variability of experimen­
tally measured crack responses. The scale-location plots indicate only a slight increase in 
residual dispersion with increasing predicted values, suggesting limited heteroscedastic­
ity without evidence of severe variance instability. Furthermore, the residual histograms 
remain approximately centered around zero, indicating negligible systematic prediction 
bias despite mild positive skewness and moderate tail deviations. Collectively, these 
complementary diagnostic analyses provide additional evidence supporting the statisti­
cal adequacy and predictive performance of the optimized models within the adopted 
validation framework.

To further evaluate the robustness and practical implications of the adopted validation 
strategy, the predictive performance obtained using the GroupKFold protocol was sub­
sequently compared with that achieved using a conventional random 80/20 train–test 
split.

Comparison between GroupKFold Cross-validation and conventional random train–test 

split
To further evaluate the effectiveness of the adopted validation strategy, the predictive 
performance obtained using the five-fold GroupKFold cross-validation protocol was 
quantitatively compared with that achieved using a conventional random 80/20 train–
test split. As summarized in Table 10, the conventional random split consistently pro­
duced higher predictive performance for both crack-width (wk) and mean crack-spacing 
(sm) prediction than the adopted GroupKFold protocol.

For wk prediction using the optimized LightGBM model, the coefficient of determi­
nation (R2) increased from 0.808 under GroupKFold validation to 0.844 using the ran­
dom split, while the corresponding RMSE and MAE decreased from 0.0550 mm and 
0.0320  mm to 0.0512  mm and 0.0276  mm, respectively. Similarly, for sm prediction 
using the optimized CatBoost model, the R2 value increased from 0.672 to 0.856, accom­
panied by reductions in RMSE from 0.1266 m to 0.0839 m and MAE from 0.0565 m to 
0.0424 m.
The superior predictive performance obtained using the conventional random train–
test split is expected because observations originating from the same experimental 
program may be randomly distributed between the training and testing subsets. Conse­
quently, statistically similar specimens can appear in both subsets, resulting in informa­
tion leakage and overly optimistic estimates of predictive performance [43]. In contrast, 
the adopted five-fold GroupKFold protocol preserves the independence of individual 
experimental programs by assigning all observations from each program exclusively to 
a single validation fold. This strategy effectively prevents information leakage between 
the training and testing datasets and therefore provides a substantially more rigorous 

Table 10  Quantitative comparison of predictive performance obtained using the adopted five-fold 
GroupKFold cross-validation protocol and the conventional random 80/20 train–test split
Prediction target
Adopted model
Validation strategy
R2
RMSE
MAE
Crack width (wk)
LightGBM
Five-fold GroupKFold
0.808
0.0550 mm
0.0320 mm
Crack width (wk)
LightGBM
Random 80/20 split
0.844
0.0512 mm
0.0276 mm
Mean crack spacing (sm)
CatBoost
Five-fold GroupKFold
0.672
0.1266 m
0.0565 m
Mean crack spacing (sm)
CatBoost
Random 80/20 split
0.856
0.0839 m
0.0424 m
```

### Detected grid for Table 10

| Prediction target | Adopted model | Validation strategy | R2 | RMSE | MAE |
| --- | --- | --- | --- | --- | --- |
| Crack width (wk) | LightGBM | Five-fold GroupKFold | 0.808 | 0.0550 mm | 0.0320 mm |
| Crack width (wk) | LightGBM | Random 80/20 split | 0.844 | 0.0512 mm | 0.0276 mm |
| Mean crack spacing (sm) | CatBoost | Five-fold GroupKFold | 0.672 | 0.1266 m | 0.0565 m |
| Mean crack spacing (sm) | CatBoost | Random 80/20 split | 0.856 | 0.0839 m | 0.0424 m |

## PDF Page 033

```text
Page 33 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

and realistic assessment of model generalization to previously unseen experimental pro­
grams [43].

Overall, the comparison presented in Table  10 demonstrates that, although the 
adopted GroupKFold validation protocol yields more conservative predictive perfor­
mance than the conventional random train–test split, it provides a substantially more 
rigorous and realistic assessment of model generalization by preventing information 
leakage between independent experimental programs. Consequently, the reported 
GroupKFold results are considered more representative of the expected performance 
when the developed models are applied to previously unseen experimental programs. 
These findings further justify the adoption of GroupKFold as the primary validation 
strategy throughout the present study and provide additional evidence supporting the 
generalization capability of the proposed explainable and uncertainty-aware machine-
learning framework across previously unseen experimental programs within the com­
piled experimental database.

SHAP-based interpretation of model predictions
Understanding the physical significance of machine-learning predictions is essential for 
establishing confidence in their application to engineering design and decision-mak­
ing. Therefore, SHapley Additive exPlanations (SHAP) were employed to identify the 
dominant factors governing cracking behaviour and to improve the transparency and 
interpretability of the developed machine-learning framework. By quantifying the con­
tribution of each predictor variable to the model output, SHAP enables interpretation 
of the learned nonlinear relationships while maintaining the predictive capability of the 
optimized models.

Figures  9–  11 present the SHAP-based interpretation results for the wk prediction 
model. Figure 9 illustrates the global SHAP summary plot, Fig. 10 presents the global 
feature-importance ranking, and Fig. 11 provides SHAP dependence plots for the five 
most influential predictors, enabling detailed interpretation of the nonlinear feature–
response relationships learned by the optimized LightGBM model.

The SHAP summary plot demonstrates that reinforcement stress is the most influ­
ential predictor governing crack-width (wk) prediction. Higher reinforcement stress is 
consistently associated with larger positive SHAP values, indicating an increased contri­
bution to the predicted crack width owing to greater tensile strain concentrations within 
the reinforcement and the surrounding concrete. Likewise, increasing flexural demand, 
represented by the applied bending moment and normalized bending-demand indica­
tors, promotes crack initiation and crack opening by increasing tensile stresses within 
the member. In contrast, higher reinforcement ratios generally produce negative SHAP 
contributions, reflecting their beneficial role in improving crack-control performance 
through enhanced stress redistribution, tension stiffening, and more uniform crack 
distribution.

These observed feature–response relationships are fully consistent with the estab­
lished mechanics of flexural cracking in reinforced and prestressed concrete members 
as well as with recent experimental and data-driven investigations demonstrating the 
dominant influence of reinforcement stress, reinforcement effectiveness, and flexural 
demand on crack development [46, 47]. In addition to these primary variables, the SHAP 
summary plot indicates that reinforcement-detailing and cover-related parameters exert 
```

## PDF Page 034

```text
Page 34 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 9  SHAP Summary Plot for Crack Width Prediction

secondary, yet physically meaningful, contributions to crack-width development, high­
lighting the ability of the developed explainable machine-learning framework to distin­
guish between dominant and complementary governing mechanisms.

The global SHAP feature-importance ranking confirms that reinforcement stress is 
the dominant predictor governing crack-width (wk) prediction, followed by normalized 
bending demand, reinforcement ratio, applied bending moment, and the stress-to-yield-
strength ratio. The prominence of these variables indicates that crack-width develop­
ment is governed primarily by the combined effects of stress demand, reinforcement 
effectiveness, and steel utilization, whereas reinforcement detailing and geometric char­
acteristics provide complementary contributions to the overall cracking behaviour.

Beyond the dominant predictors, the SHAP analysis also identified several physics-
informed engineered features, including the stress-to-yield-strength ratio (σs/fy), rein­
forcement index (ρfy), cover-to-bar-diameter ratio (c/ϕ), and reinforcement-count 
```

## PDF Page 035

```text
Page 35 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 11  SHAP dependence plots for the five most influential predictors of wk prediction. Marker color indicates 
the interacting feature automatically selected by SHAP

descriptors, as influential contributors to model prediction. The presence of these engi­
neered variables among the highest-ranked predictors indicates that the adopted fea­
ture-engineering strategy successfully captured physically meaningful interactions that 
cannot be fully represented by individual raw variables alone. This finding demonstrates 
that the proposed framework effectively combines data-driven learning with engineer­
ing knowledge, thereby improving both predictive capability and model interpretability.

Although prestressing-related variables were not ranked among the dominant SHAP 
predictors, they remained important components of the compiled database and contrib­
uted to extending the applicability of the proposed framework to both reinforced and 
prestressed concrete members. Their comparatively lower SHAP importance should 
not be interpreted as indicating that prestressing plays a negligible role in crack con­
trol. Rather, prestressing primarily influences cracking indirectly by modifying the inter­
nal stress field, reducing tensile stresses, delaying crack initiation, and limiting crack 
propagation.

This interpretation is further supported by the recent field investigation and three-
dimensional finite-element study reported by Srivaranun et al. [48], which demonstrated 
that increasing prestress losses in post-tensioned concrete bridge girders leads to pro­
gressively larger crack widths and deterioration of serviceability performance. These 
findings provide independent physical evidence that the beneficial influence of pre­
stressing on crack control is primarily realized through its modification of the internal 
stress state rather than through a direct independent contribution.

Accordingly, the comparatively lower SHAP importance of prestressing-related vari­
ables most likely reflects their interaction with the dominant governing predictors within 
the compiled experimental database rather than indicating a limited physical contribu­
tion to cracking behaviour. Consequently, the proposed SHAP interpretation remains 
fully consistent with established prestressed-concrete cracking mechanics while extend­
ing the applicability of the developed framework to both reinforced and prestressed con­
crete members.
```

## PDF Page 036

```text
Page 36 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 10  Global SHAP Feature Importance for Crack Width Prediction

To further investigate the nonlinear feature–response relationships identified by the 
global SHAP analysis, SHAP dependence plots were generated for the five most influ­
ential predictors (Fig. 11). The dependence plots show that reinforcement stress exhibits 
the strongest monotonic positive contribution, with SHAP values increasing progres­
sively as reinforcement stress increases, reflecting the direct relationship between tensile 
steel stress and crack opening.

Similarly, normalized bending demand displays an overall positive contribution, indi­
cating that increasing flexural demand promotes crack initiation and crack propagation. 
In contrast, increasing the reinforcement ratio generally shifts the SHAP values toward 
lower or negative contributions, confirming its beneficial role in improving crack-con­
trol performance through enhanced stress redistribution and tension-stiffening effects. 
The applied bending moment exhibits a moderate positive influence, whereas the stress-
to-yield-strength ratio (σs/fy) demonstrates a nonlinear increasing trend, indicating that 
greater steel utilization progressively amplifies the predicted crack width.

The color-coded interaction patterns further reveal that the influence of each domi­
nant predictor varies according to the values of its interacting feature, highlighting the 
```

## PDF Page 037

```text
Page 37 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

coupled effects of loading, reinforcement effectiveness, material properties, and rein­
forcement-detailing parameters. Collectively, the dependence plots provide further evi­
dence that the optimized LightGBM model successfully captured physically meaningful 
nonlinear relationships that are fully consistent with the established mechanics of crack 
formation and propagation in reinforced and pre-stressed concrete members.

Collectively, the SHAP summary plot, global feature-importance ranking, and depen­
dence analyses consistently demonstrate that reinforcement stress, flexural demand, 
reinforcement effectiveness, and reinforcement-detailing characteristics constitute the 
primary factors governing crack-width and crack-spacing development. The strong 
agreement between the global feature rankings, the local feature–response relation­
ships, and the established mechanics of flexural cracking confirms that the developed 
explainable machine-learning framework learned physically meaningful engineering 
relationships rather than merely statistical correlations. Consequently, the proposed 
SHAP-based interpretation not only enhances model transparency and engineer­
ing interpretability but also strengthens confidence in the application of the developed 
framework for serviceability assessment, reinforcement-detailing optimization, and 
engineering decision support.

Engineering consistency assessment
To further evaluate the engineering credibility of the developed machine-learning 
framework, the SHapley Additive exPlanations (SHAP)-derived feature–response rela­
tionships were compared with the fundamental crack-control principles incorporated in 
Eurocode 2 (EN 1992–1-1) [1]. Rather than performing direct code-based calculations 
for individual specimens, the assessment focused on determining whether the rela­
tionships learned by the optimized machine-learning models were consistent with the 
established mechanics governing crack initiation, crack propagation, crack spacing, and 
crack-width development in reinforced and prestressed concrete members.

The SHAP-derived relationships were subsequently compared with the crack-control 
mechanisms embodied in Eurocode 2 [1]. Higher reinforcement stress and increased 
flexural demand were consistently associated with larger predicted crack widths 
owing to increased tensile strain concentrations, whereas higher reinforcement ratios 
improved crack-control performance through enhanced stress redistribution and ten­
sion-stiffening effects. Likewise, reinforcement-detailing and cover-related parameters 
exerted physically meaningful influences on crack spacing and crack-width develop­
ment through their effects on bond behaviour, stress transfer, and crack localization. 
The observed trends therefore demonstrate close agreement between the explainable 
machine-learning model and the established physical mechanisms underlying service­
ability behaviour.

To facilitate engineering interpretation, the dominant SHAP predictors were system­
atically mapped to the corresponding variables and crack-control mechanisms incor­
porated in Eurocode 2 (EN 1992–1-1). The comparison presented in Table 11 evaluates 
whether the trends learned by the optimized machine-learning model are consistent 
with the established physical principles governing crack formation and serviceability 
performance.

As summarized in Table  11, the majority of the highest-ranked SHAP predictors 
exhibit direct agreement with the crack-control mechanisms incorporated in Eurocode 
```

## PDF Page 038

```text
Page 38 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 11  Comparison between SHAP-derived feature importance and the crack-control 
mechanisms incorporated in Eurocode 2 for crack-width prediction
Rank
Parameter
SHAP 
Trend

Eurocode 2 Interpretation
Agree­
ment
1
Reinforcement stress 
(sigs)

↑ wk
Higher steel stress increases crack width
✓

↑ wk
Higher flexural demand increases crack opening
✓

2
Normalized bending 
demand (Mnorm)

3
Reinforcement ratio (ρ)
↓ wk
Higher reinforcement ratio improves crack control
✓
4
Bending moment (M)
↑ wk
Increased flexural demand increases cracking
✓
5
Stress ratio (sigs/fy)
↑ wk
Higher steel utilization increases crack width
✓
6
Yield strength (fy)
Mixed
Secondary influence
—
7
Number of bars (ntotal)
↓ wk
More distributed reinforcement improves crack 
control

✓

↑ wk
Larger cover relative to bar size increases crack 
spacing

✓

8
Cover-to-diameter ratio 
(c/ϕ)

9
Reinforcement index
↓ wk
Higher reinforcement effectiveness improves 
crack control

✓

10
Minimum cover (cmin)
↑ wk
Larger cover generally increases surface crack 
width

✓

2. Reinforcement stress, reinforcement ratio, flexural-demand indicators, reinforcement-
distribution parameters, and cover-related characteristics all demonstrate prediction 
trends that are fully consistent with established serviceability mechanics. In contrast, the 
steel yield strength (fy) exhibits a comparatively weaker and mixed influence because 
its contribution is primarily indirect through interaction with reinforcement stress, steel 
utilization, and reinforcement effectiveness rather than acting as an independent crack-
control parameter.

The strong agreement between the SHAP-derived feature rankings and the crack-
control principles incorporated in Eurocode 2 provides additional evidence that the 
developed explainable machine-learning framework captures physically meaningful 
engineering relationships rather than merely statistical correlations. This engineering-
consistency assessment therefore complements the predictive-performance evaluation 
by demonstrating that the optimized models achieve satisfactory predictive performance 
but also reproduce the fundamental mechanisms governing crack initiation, crack prop­
agation, and crack-control behaviour. Consequently, the proposed framework provides 
a transparent, physically interpretable, and practically applicable decision-support tool 
for the serviceability assessment and reinforcement-detailing optimization of reinforced 
and prestressed concrete members.

Uncertainty quantification and conformal prediction
Prediction uncertainty was quantified to complement the conventional performance 
metrics and provide additional confidence in the practical deployment of the developed 
machine-learning models. The uncertainty assessment combined residual-based predic­
tion intervals with split conformal prediction, thereby enabling comparison between a 
conventional residual-based uncertainty estimation approach and a distribution-free 
conformal prediction framework. Both approaches were evaluated using the predictions 
obtained from the adopted five-fold GroupKFold cross-validation procedure.

Figure  12 illustrates the uncertainty quantification results obtained using residual-
based prediction intervals for crack-width (wk) prediction. The developed model 
```

### Detected grid for Table 11

| Rank | Parameter | SHAP | Eurocode 2 Interpretation | Agree­ |
| --- | --- | --- | --- | --- |
|  |  | Trend |  | ment |
| 1 | Reinforcement stress | ↑ wk | Higher steel stress increases crack width | ✓ |
|  | (sigs) |  |  |  |
| 2 | Normalized bending | ↑ wk | Higher flexural demand increases crack opening | ✓ |
|  | demand (Mnorm) |  |  |  |
| 3 | Reinforcement ratio (ρ) | ↓ wk | Higher reinforcement ratio improves crack control | ✓ |
| 4 | Bending moment (M) | ↑ wk | Increased flexural demand increases cracking | ✓ |
| 5 | Stress ratio (sigs/fy) | ↑ wk | Higher steel utilization increases crack width | ✓ |
| 6 | Yield strength (fy) | Mixed | Secondary influence | — |
| 7 | Number of bars (ntotal) | ↓ wk | More distributed reinforcement improves crack | ✓ |
|  |  |  | control |  |
| 8 | Cover-to-diameter ratio | ↑ wk | Larger cover relative to bar size increases crack | ✓ |
|  | (c/ϕ) |  | spacing |  |
| 9 | Reinforcement index | ↓ wk | Higher reinforcement efef ctiveness improves | ✓ |
|  |  |  | crack control |  |
| 10 | Minimum cover (cmin) | ↑ wk | Larger cover generally increases surface crack | ✓ |
|  |  |  | width |  |

## PDF Page 039

```text
Page 39 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 12  Residual-based 95% prediction interval for wk prediction

Table 12  Comparison of residual-based and split conformal prediction intervals for crack-width and 
sm prediction
Prediction target
Method
Coverage (%)
MPIW
PINAW
Crack width
Empirical residual-based interval
98.65
0.3555
0.2985
Crack width
Split conformal prediction
96.79
0.2375
0.1994
Mean crack spacing
Empirical residual-based interval
98.79
0.8127
0.7395
Mean crack spacing
Split conformal prediction
98.07
0.6874
0.6255

achieved a coverage probability of 98.65%, indicating that the estimated uncertainty 
bounds successfully enclosed the vast majority of experimentally measured observations 
while maintaining practically acceptable interval widths. The cross-validated RMSE of 
the adopted wk model was 0.0563 mm, which corresponds to a nominal 95% interval 
of approximately ± 0.110 mm under the assumption of normally distributed residuals. 
However, the residual-based prediction intervals reported in Table 12 were constructed 
directly from the empirical residual distribution obtained during the GroupKFold cross-
validation procedure rather than by simply applying ± 1.96 × RMSE. Consequently, 
the resulting mean prediction interval width (MPIW) was 0.3555  mm, reflecting the 
observed residual variability in the experimental database rather than the nominal 
Gaussian approximation.

Table 12 summarizes the uncertainty-quantification results obtained using empiri­
cal residual-based prediction intervals and split conformal prediction for crack-width 
(wk) and mean crack-spacing (sm) prediction. For wk, the split conformal prediction 
approach achieved an empirical coverage probability of 96.79% while reducing the mean 
prediction interval width (MPIW) from 0.3555 to 0.2375. A similar trend was observed 
for sm, where the empirical coverage probability reached 98.07% while simultaneously 
producing substantially narrower prediction intervals than the conventional residual-
based approach.

The empirical coverage probabilities reported in Table 12 quantify the proportion of 
experimentally measured observations enclosed within the corresponding prediction 
intervals and therefore provide an objective measure of the reliability of the adopted 
uncertainty-quantification framework. For both prediction targets, the split confor­
mal prediction approach generated substantially narrower prediction intervals than the 
```

### Detected grid for Table 12

| Prediction target | Method | Coverage (%) | MPIW | PINAW |
| --- | --- | --- | --- | --- |
| Crack width | Empirical residual-based interval | 98.65 | 0.3555 | 0.2985 |
| Crack width | Split conformal prediction | 96.79 | 0.2375 | 0.1994 |
| Mean crack spacing | Empirical residual-based interval | 98.79 | 0.8127 | 0.7395 |
| Mean crack spacing | Split conformal prediction | 98.07 | 0.6874 | 0.6255 |

## PDF Page 040

```text
Page 40 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

conventional residual-based method while maintaining high empirical coverage close to 
the nominal confidence level. These results indicate that the proposed conformal frame­
work delivers more informative uncertainty estimates without compromising prediction 
reliability, thereby improving confidence in practical serviceability assessment and engi­
neering decision-making.

The split conformal prediction intervals were constructed using a nominal confidence 
level of 95% (α = 0.05), whereas the reported empirical coverage probabilities were evalu­
ated using the held-out prediction folds generated by the adopted five-fold GroupKFold 
cross-validation framework. The close agreement between the nominal and empirical 
coverage levels confirms that the conformal prediction intervals are well calibrated for 
the heterogeneous experimental database considered in this study.

Overall, the obtained results demonstrate that the adopted split conformal prediction 
framework provides well-calibrated uncertainty estimates while avoiding the explicit 
probabilistic assumptions required by Bayesian machine-learning approaches. Although 
Bayesian methods provide richer probabilistic information through posterior distribu­
tions, they generally require explicit probabilistic modelling and greater computational 
effort. In contrast, split conformal prediction provides an efficient, distribution-free, and 
model-agnostic alternative that is particularly well suited to heterogeneous experimental 
databases and ensemble-learning models. Consequently, within the adopted GroupK­
Fold framework, the proposed uncertainty-quantification approach complements point 
predictions with internally evaluated prediction intervals for uncertainty-informed engi­
neering decision support.

Monte Carlo robustness analysis
To evaluate the robustness of the developed machine-learning framework under real­
istic engineering uncertainty, a Monte Carlo simulation comprising 5,000 realizations 
was performed. The governing predictor variables identified through the SHapley Addi­
tive exPlanations (SHAP) analysis were simultaneously perturbed within ± 15% of their 
nominal values using the uncertainty framework described in Sect. " Monte Carlo-based 
robustness assessment". The optimized surrogate machine-learning models were sub­
sequently used to predict the corresponding crack-width (wk) and mean crack-spacing 
(sm) responses for each realization.

Figure  13 illustrates the probability distributions of the predicted crack-width (wk) 
and mean crack spacing (sm) obtained from the 5,000 Monte Carlo realizations, whereas 
the corresponding statistical indicators are summarized in Table 13. The predicted wk 
exhibited a mean value of 0.170 mm with a coefficient of variation (COV) of 39.53%, 
whereas the predicted sm exhibited a mean value of 0.323 with a COV of 24.87%. The 
comparatively larger variability observed for wk reflects the greater sensitivity of crack-
width development to uncertainty in the governing reinforcement, loading, and detailing 
parameters.

The 0.30 mm crack-width threshold adopted in the present study is consistent with the 
crack-control recommendations of Eurocode 2 (EN 1992–1-1) for reinforced concrete 
members subjected to serviceability loading conditions [1] and was therefore adopted as 
the serviceability reference limit in the Monte Carlo assessment. Under the illustrative 
scenario defined by independent ± 15% uniform perturbations, 6.96% of the generated 
realizations exceeded this reference limit. This scenario-specific exceedance frequency 
```

## PDF Page 041

```text
Page 41 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 13  Monte Carlo probability distributions of predicted crack width (wk) and mean crack spacing (sm) consid­
ering ± 15% uncertainty in the governing serviceability-design parameters

Table 13  Statistical summary of Monte Carlo robustness analysis (5,000 simulations)
Indicator
Mean
Standard 
Deviation

5th Percentile
95th 
Per­
cen­
tile
Crack Width
0.170
0.067
39.53
0.110
0.328
Mean Crack Spacing
0.323
0.080
24.87
0.242
0.501

Coefficient of 
Variation (%)

characterizes model sensitivity to the adopted bounded perturbations; it should not be 
interpreted as a general probability of serviceability violation or as a structural reliability 
estimate.

Overall, the Monte Carlo simulations indicate that the proposed explainable and 
uncertainty-aware machine-learning framework maintains consistent predictive behav­
ior under the adopted uncertainty scenario. The relatively narrow response distributions, 
moderate coefficients of variation, and low exceedance frequency relative to the adopted 
serviceability limit suggest that the developed models remain suitable for uncertainty-
informed serviceability assessment within the investigated parameter ranges. Con­
sequently, the proposed framework provides an interpretable and uncertainty-aware 
engineering decision-support tool for serviceability assessment and reinforcement-
detailing optimization within the scope of the adopted uncertainty scenario and valida­
tion framework.

Multi-objective optimization results
Following the development, validation, and interpretability assessment of the surrogate 
machine-learning models, the optimized prediction models were integrated with the 
Non-dominated Sorting Genetic Algorithm II (NSGA-II) to identify reinforcement con­
figurations that simultaneously improve multiple serviceability indicators. The optimiza­
tion objective was to minimize the predicted crack width (wk) and mean crack spacing 
(sm) while satisfying the engineering constraints and decision-variable bounds derived 
from the quality-controlled experimental database.
```

### Detected grid for Table 13

| Indicator | Mean | Standard | Coefficient of | 5th Percentile | 95th |
| --- | --- | --- | --- | --- | --- |
|  |  | Deviation | Variation (%) |  | Per­ |
|  |  |  |  |  | cen­ |
|  |  |  |  |  | tile |
| Crack Width | 0.170 | 0.067 | 39.53 | 0.110 | 0.328 |
| Mean Crack Spacing | 0.323 | 0.080 | 24.87 | 0.242 | 0.501 |

## PDF Page 042

```text
Page 42 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Figure 14 presents the Pareto-optimal solutions generated by the proposed NSGA-II 
optimization framework. Figure 14a illustrates the relationship between the predicted 
crack width (wk) and mean crack spacing (sm), indicating that both serviceability indi­
cators can be improved simultaneously within a practical region of the design space. 
Figure  14b demonstrates the trade-off between crack-control performance and rein­
forcement demand. As expected, lower predicted crack widths generally require greater 
reinforcement provision, highlighting the balance between enhanced serviceability per­
formance and increased material consumption. The representative case-study solution 
achieved a 33.63% reduction in crack width together with a 37.80% reduction in mean 
crack spacing, accompanied by a 46.72% increase in reinforcement demand.

The optimization results demonstrate that substantial improvements in both service­
ability indicators can be achieved through appropriate modification of the reinforcement 
ratio, reinforcement detailing, and concrete cover while maintaining the prescribed 
structural geometry, material properties, and loading conditions. Furthermore, the 
smooth and well-defined Pareto front indicates stable and consistent surrogate-model 
predictions within the explored case-study design space, supporting their use for the 
investigated reinforcement-detailing optimization.

Engineering interpretation of pareto-optimal solutions
The Pareto front generated by the proposed NSGA-II framework comprises a set of non-
dominated reinforcement-detailing solutions, each representing a different compromise 
between the competing serviceability objectives. Unlike conventional single-objective 
optimization, which produces a single optimum solution, Pareto-based multi-objective 
optimization generates a family of equally efficient alternatives, enabling engineers to 
select reinforcement configurations according to project-specific design priorities rather 
than mathematical optimality alone. Consequently, the proposed framework should be 
interpreted as an engineering decision-support methodology rather than an automatic 
design-selection procedure, consistent with the fundamental principles of Pareto-based 
optimization and recent structural engineering applications [38, 39].

In practical structural design, the final reinforcement configuration is selected only 
after the Pareto-optimal solutions have been generated by considering project-specific 
engineering requirements. These requirements may include compliance with service­
ability limits, reinforcement economy, construction feasibility, durability, and other 
practical design constraints. For example, designers may first retain all Pareto-optimal 

 

Fig. 14  NSGA-II optimization results: a Pareto front between predicted wk and mean crack spacing; b trade-off 
between reinforcement demand and predicted crack width
```

## PDF Page 043

```text
Page 43 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

solutions satisfying the adopted serviceability crack-width limit (e.g., 0.30 mm according 
to Eurocode 2 for the investigated design scenario) and subsequently select the alterna­
tive requiring the minimum reinforcement demand while satisfying additional construc­
tability or economic objectives. This strategy preserves the advantages of multi-objective 
optimization while providing sufficient flexibility to accommodate different engineering 
priorities without compromising structural serviceability [38, 40].

Accordingly, the proposed framework supports a practical decision-support workflow 
for selecting a final reinforcement layout from the generated Pareto-optimal solutions. 
First, all solutions satisfying the prescribed serviceability criterion are retained as fea­
sible candidates. Subsequently, the designer may select the alternative that minimizes 
reinforcement demand or construction cost while satisfying project-specific economic, 
constructability, or durability requirements. Alternatively, when enhanced crack control 
is prioritized, solutions associated with lower predicted crack widths may be intention­
ally selected despite requiring moderately higher reinforcement demand. This flexible 
decision-making process enables practicing engineers to identify the most appropriate 
reinforcement configuration according to project-specific priorities rather than relying 
exclusively on mathematical optimality.

In the present study, a representative Pareto-optimal solution was selected solely to 
demonstrate the engineering applicability of the proposed optimization framework 
and to facilitate comparison with the corresponding baseline design. Accordingly, this 
solution should not be interpreted as the unique optimum design but rather as one fea­
sible reinforcement-detailing alternative selected from the complete Pareto front. The 
full set of Pareto-optimal solutions provides practicing engineers with multiple feasi­
ble reinforcement configurations, allowing the final design to be selected according to 
project-specific serviceability, economic, durability, and constructability requirements. 
Consequently, the proposed NSGA-II framework functions as a transparent and prac­
tical engineering decision-support tool by providing a diverse set of physically feasible 
reinforcement-detailing alternatives rather than prescribing a single universally optimal 
solution.

Practical serviceability assessment case study
To further demonstrate the practical applicability of the proposed explainable and 
uncertainty-aware optimization framework, a representative reinforcement-detailing 
solution was selected from the Pareto-optimal solutions generated by the NSGA-II algo­
rithm. This representative solution was adopted solely as an illustrative engineering case 
study to demonstrate the practical implementation of the proposed decision-support 
methodology and to quantify the trade-off between serviceability performance and rein­
forcement demand under realistic design conditions.

For comparison purposes, the baseline design was defined as the Pareto-optimal solu­
tion corresponding to the minimum reinforcement demand, whereas the representative 
optimized solution was selected to demonstrate the achievable improvement in service­
ability performance. Table 14 summarizes the corresponding reinforcement parameters 
together with the predicted serviceability indicators for both design alternatives.

The optimization framework achieved substantial improvements in both serviceability 
indicators. The predicted crack width (wk) decreased from 0.07923 mm to 0.05259 mm, 
corresponding to a reduction of 33.63%. Similarly, the predicted mean crack spacing 
```

## PDF Page 044

```text
Page 44 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 14  Comparison between baseline and optimized serviceability designs
Indicator
Baseline
Optimized
Change (%)
ρ
0.00419
0.00615
 + 46.72
As (mm2)
691.83
1015.07
 + 46.72
wk (mm)
0.07923
0.05259
 − 33.63
sm (m)
0.11990
0.07457
 − 37.80

 

Fig. 15  Normalized comparison between the baseline and optimized serviceability designs. Values are normal­
ized with respect to the baseline solution to highlight the relative reductions in wk (wk) and mean crack spacing 
(sm), together with the associated increase in reinforcement demand (As)

(sm) decreased from 0.11990 m to 0.07457 m, representing a 37.80% improvement rela­
tive to the baseline design.

These improvements were achieved by increasing the reinforcement ratio from 
0.00419 to 0.00615, corresponding to a 46.72% increase in reinforcement demand. This 
result reflects the well-established engineering trade-off between reinforcement provi­
sion and crack-control performance. Increasing the reinforcement ratio enhances stress 
redistribution, improves tension stiffening, and promotes the formation of a larger num­
ber of finer cracks, thereby reducing both crack width and crack spacing while improv­
ing overall serviceability performance.

Figure 15 presents a normalized comparison between the baseline and optimized rein­
forcement designs. Relative to the baseline configuration, the optimized design reduced 
the predicted crack width and mean crack spacing to approximately 66% and 62%, 
respectively, of their original values. These improvements were achieved at the expense 
of increasing the reinforcement demand to approximately 147% of the baseline level, 
clearly illustrating the engineering trade-off between improved serviceability perfor­
mance and increased material consumption.
```

### Detected grid for Table 14

| Indicator | Baseline | Optimized | Change (%) |
| --- | --- | --- | --- |
| ρ | 0.00419 | 0.00615 | + 46.72 |
| As (mm2) | 691.83 | 1015.07 | + 46.72 |
| wk (mm) | 0.07923 | 0.05259 | − 33.63 |
| sm (m) | 0.11990 | 0.07457 | − 37.80 |

## PDF Page 045

```text
Page 45 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

The optimization results are fully consistent with the SHAP-based interpretation pre­
sented in Sect.  "  SHAP-based interpretation of model predictions", which identified 
reinforcement-related variables, stress parameters, and flexural-demand indicators as 
the dominant factors governing crack development. The observed improvements there­
fore provide an additional engineering-consistency check by showing that the generated 
Pareto-optimal solutions align with the physical trends represented in the SHAP anal­
ysis. Consequently, the proposed framework provides predictive capability and multi-
objective optimization capabilities but also a transparent, physically interpretable, and 
practically applicable decision-support tool for reinforcement-detailing design and ser­
viceability assessment of reinforced and prestressed concrete members.

Literature-based benchmarking and engineering-consistency assessment
To further examine the engineering consistency of the proposed framework, a literature-
based benchmarking assessment was conducted using published experimental observa­
tions together with previously reported machine-learning datasets. These sources were 
not used in model development, hyperparameter optimization, SHAP interpretation, 
split conformal prediction calibration, Monte Carlo robustness assessment, or Group­
KFold validation. Because the comparison is based on published trends, dataset char­
acteristics, and reported performance rather than direct prediction of a fully external 
dataset, it provides a qualitative engineering-consistency assessment and should not be 
interpreted as independent external validation.

An independent experimental benchmark reported by Harajli and Naaman [4] was 
first employed to evaluate the engineering consistency of the proposed framework. 
The benchmark comprised twelve partially prestressed continuous concrete beams 
(V1–V12) covering different cross-sectional dimensions, span configurations, and par­
tial prestressing ratio (PPR) levels ranging from 0.55 to 0.79. The experimental obser­
vations consistently demonstrated that increasing the prestressing ratio reduced crack 
density, improved stiffness retention, and enhanced crack-control performance. Similar 
trends were identified by the proposed machine-learning framework, where reinforce­
ment effectiveness and prestressing-related parameters contributed positively to service­
ability performance. The characteristics of the benchmark specimens are summarized 
in Table 15, whereas the experimentally observed serviceability trends are presented in 
Table 16.

Table 15  Characteristics of the independent experimental benchmark dataset
Beam ID
Section (mm)
Span Configuration (mm)
PPR
f'c (MPa)
V1
300 × 150
2400–2400–2400
0.79
40.3
V2
300 × 150
2400–2400–2400
0.65
40.7
V3
300 × 150
2400–2400–2400
0.55
37.0
V4
500 × 150
2400–2400–2400
0.79
36.3
V5
500 × 150
2400–2400–2400
0.65
35.1
V6
500 × 150
2400–2400–2400
0.55
36.0
V7
300 × 150
2400–3600–2400
0.79
36.9
V8
300 × 150
2400–3600–2400
0.65
39.3
V9
300 × 150
2400–3600–2400
0.55
34.8
V10
500 × 150
2400–3600–2400
0.79
41.0
V11
500 × 150
2400–3600–2400
0.65
39.7
V12
500 × 150
2400–3600–2400
0.55
39.2
```

[EXTRACTION_LIMITATION: Table 15 on physical PDF page 045: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

### Detected grid for Table 16

| Beam ID | Section (mm) | Span Configuration (mm) | PPR | f'c (MPa) |
| --- | --- | --- | --- | --- |
| V1 | 300 × 150 | 2400–2400–2400 | 0.79 | 40.3 |
| V2 | 300 × 150 | 2400–2400–2400 | 0.65 | 40.7 |
| V3 | 300 × 150 | 2400–2400–2400 | 0.55 | 37.0 |
| V4 | 500 × 150 | 2400–2400–2400 | 0.79 | 36.3 |
| V5 | 500 × 150 | 2400–2400–2400 | 0.65 | 35.1 |
| V6 | 500 × 150 | 2400–2400–2400 | 0.55 | 36.0 |
| V7 | 300 × 150 | 2400–3600–2400 | 0.79 | 36.9 |
| V8 | 300 × 150 | 2400–3600–2400 | 0.65 | 39.3 |
| V9 | 300 × 150 | 2400–3600–2400 | 0.55 | 34.8 |
| V10 | 500 × 150 | 2400–3600–2400 | 0.79 | 41.0 |
| V11 | 500 × 150 | 2400–3600–2400 | 0.65 | 39.7 |
| V12 | 500 × 150 | 2400–3600–2400 | 0.55 | 39.2 |

## PDF Page 046

```text
Page 46 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Table 16  Summary of experimentally observed serviceability trends in the benchmark beams
Beam Group
PPR
Relative Crack Density
Stiffness Retention
Observed Crack Control
V1–V4–V7–V10
0.79
Lowest
Highest
Excellent
V2–V5–V8–V11
0.65
Moderate
Moderate
Good
V3–V6–V9–V12
0.55
Highest
Lowest
Poor

Relative crack density, stiffness retention, and crack-control classifications are qualitative summaries derived from the 
reported crack-pattern and stiffness-factor observations

Table 17  Comparison between the present database and the independent database reported by 
Liu et al. [27]
Item
Present Study
Liu et al. [27]
Objective
wk and sm prediction
wk prediction
Structural system
Reinforced and prestressed concrete 
members

Prestressed concrete beams

Dataset size
19,863 records
333 records
Input variables
Structural, geometric, reinforcement, 
and prestressing parameters

Geometric, material, prestressing, and 
loading variables
Output variable
wk and sm
Crack width
PPR included
Yes
Yes
Prestressing variables 
included

Yes
Yes

Machine-learning models
RF, ET, CatBoost, XGBoost, LightGBM
Gradient Boosting Regression Trees 
(GBRT), AdaBoost, XGBoost, LightGBM

Table 18  Literature benchmarking of machine-learning crack-prediction studies
Study
Samples
Validation Strategy
Best Model
Testing R2

Liu et al. [27]
333
Random Split
XGBoost
0.838
Present Study
19,863
GroupKFold
LightGBM
0.808

The agreement between the published crack-control trends and the corresponding 
SHAP-based interpretation provides supporting evidence that the learned relationships 
are consistent with established crack-development mechanisms. This literature-based 
comparison therefore complements the validation results by supporting, rather than 
independently validating, the engineering consistency of the proposed methodology.

To further assess the generalization capability of the proposed framework, the charac­
teristics of the present database were compared with those of the independent machine-
learning database reported by Liu et al. [27], which contains 333 experimentally tested 
prestressed concrete beam specimens. Despite differences in dataset size, structural 
configurations, and prediction objectives, substantial consistency was observed in the 
predictor categories employed in both investigations. The comparison is summarized in 
Table 17.

The predictive performance of the proposed framework was additionally bench­
marked against published machine-learning studies. Liu et al. [27] reported a maximum 
testing R2 value of 0.838 using XGBoost together with a conventional random train–test 
split. In comparison, the present study achieved an R2 value of 0.808 for wk prediction 
while employing the substantially more rigorous GroupKFold validation strategy on a 
quality-controlled database comprising 19,863 experimentally verified observations col­
lected from 30 independent experimental programs. The comparison is summarized in 
Table 18.
```

### Detected grid for Table 16

| Beam Group | PPR | Relative Crack Density | Stiffness Retention | Observed Crack Control |
| --- | --- | --- | --- | --- |
| V1–V4–V7–V10 | 0.79 | Lowest | Highest | Excellent |
| V2–V5–V8–V11 | 0.65 | Moderate | Moderate | Good |
| V3–V6–V9–V12 | 0.55 | Highest | Lowest | Poor |

### Detected grid for Table 17

| Item | Present Study | Liu et al. [27] |
| --- | --- | --- |
| Objective | wk and sm prediction | wk prediction |
| Structural system | Reinforced and prestressed concrete | Prestressed concrete beams |
|  | members |  |
| Dataset size | 19,863 records | 333 records |
| Input variables | Structural, geometric, reinforcement, | Geometric, material, prestressing, and |
|  | and prestressing parameters | loading variables |
| Output variable | wk and sm | Crack width |
| PPR included | Yes | Yes |
| Prestressing variables | Yes | Yes |
| included |  |  |
| Machine-learning models | RF, ET, CatBoost, XGBoost, LightGBM | Gradient Boosting Regression Trees |
|  |  | (GBRT), AdaBoost, XGBoost, LightGBM |

### Detected grid for Table 18

| Study | Samples | Validation Strategy | Best Model | Testing R2 |
| --- | --- | --- | --- | --- |
| Liu et al. [27] | 333 | Random Split | XGBoost | 0.838 |
| Present Study | 19,863 | GroupKFold | LightGBM | 0.808 |

## PDF Page 047

```text
Page 47 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Although the coefficient of determination reported by Liu et al. [27] is marginally 
higher, direct numerical comparison should be interpreted with caution because of the 
substantial differences in dataset size, structural diversity, and validation methodology. 
The present study intentionally adopted GroupKFold validation to evaluate predic­
tive generalization across independent experimental programs rather than maximizing 
predictive performance for a narrowly defined structural category. Consequently, the 
reported results provide a more conservative internal assessment of transfer to held-out 
experimental programs within the compiled database.

Overall, the agreement among the published experimental trends, reported machine-
learning studies, and SHAP-based interpretation provides supporting evidence of the 
engineering consistency of the proposed framework. These literature-based compari­
sons complement the GroupKFold results and support the framework's potential use for 
serviceability assessment and reinforcement-detailing decision support within the com­
piled database, investigated parameter ranges, and adopted validation framework; they 
do not constitute independent external validation.

Practical engineering implementation considerations
Although the proposed framework integrates several advanced computational compo­
nents, including machine-learning prediction, SHAP-based explainability, split confor­
mal prediction, Monte Carlo robustness assessment, and NSGA-II optimization, the 
associated computational cost is concentrated primarily during the offline model-devel­
opment stage. Database assembly, feature engineering, hyperparameter optimization, 
model training, explainability analysis, uncertainty calibration, and optimization are per­
formed only once and therefore do not affect routine engineering applications.

From the perspective of the practicing engineer, routine application of the proposed 
framework is computationally inexpensive once the optimized surrogate models have 
been established. Users are required only to provide the governing structural and mate­
rial parameters, after which the trained models rapidly estimate the predicted crack 
width (wk), mean crack spacing (sm), and their associated prediction intervals. Similarly, 
SHAP analysis is primarily intended as a model-development and verification tool rather 
than a mandatory component of routine structural design. Likewise, the NSGA-II opti­
mization framework can be executed offline to generate Pareto-optimal reinforcement-
detailing solutions that may subsequently be consulted during practical design without 
repeating the complete optimization procedure.

Accordingly, the proposed methodology should be viewed as an integrated engineer­
ing decision-support framework in which the computationally demanding tasks are con­
fined to the offline model-development stage, whereas routine engineering applications 
require only rapid model inference. This separation substantially reduces computational 
overhead while preserving the benefits of explainability, uncertainty quantification, 
robustness assessment, and optimization-assisted decision-making. Future develop­
ments may further enhance industrial applicability through integration of the trained 
models into user-friendly graphical user interfaces (GUIs), spreadsheet-based design 
tools, digital-twin platforms, or commercial structural-analysis software, thereby facili­
tating widespread adoption in practical structural engineering applications.
```

## PDF Page 048

```text
Page 48 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

 

Fig. 16  CrackWise-AI graphical user interface illustrating engineering data input, crack-response prediction, un­
certainty assessment, applicability-domain screening, and engineering decision support

Practical engineering implementation
To explore the practical implementation of the proposed explainable and uncertainty-
aware serviceability assessment framework, a prototype graphical user interface (GUI), 
designated CrackWise-AI, was developed using the PySide6 Python framework. The 
application was designed to provide structural engineers with an intuitive and user-
friendly environment for applying the trained machine-learning models without requir­
ing programming expertise or direct interaction with the underlying computational 
workflow. Consequently, the developed GUI bridges the gap between advanced artifi­
cial-intelligence methodologies and routine structural engineering practice.

The developed interface enables users to input the governing geometric, material, rein­
forcement, prestressing, and loading parameters through a structured engineering input 
panel. Once the required design variables have been specified, the application automati­
cally executes the trained surrogate machine-learning models and provides predictions 
of crack width (wk) and mean crack spacing (sm) together with engineering-oriented 
decision support. The interface also incorporates organized workflow visualization, pre­
diction-uncertainty reporting, applicability-domain screening, and automated engineer­
ing-report generation, thereby improving the accessibility, transparency, and practical 
usability of the proposed framework for routine engineering applications.

Unlike the computationally intensive model-development stage—which includes 
database assembly, feature engineering, hyperparameter optimization, SHAP-based 
explainability analysis, split conformal prediction calibration, Monte Carlo robustness 
assessment, and NSGA-II optimization—the practical use of the developed applica­
tion requires only rapid inference using the previously trained models. Consequently, 
the computational cost of model inference is small relative to the offline development 
stage, enabling rapid prediction while retaining the uncertainty reporting, applicability-
domain screening, and engineering interpretation implemented in the prototype.

Figure  16 presents the developed CrackWise-AI interface, illustrating its principal 
functional modules, including engineering data input, prediction of crack-width and 
crack-spacing responses, uncertainty quantification, applicability-domain assessment, 
engineering decision support, workflow visualization, and automated report generation. 
```

## PDF Page 049

```text
Page 49 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

The developed GUI illustrates the feasibility of translating the proposed computational 
framework into an accessible prototype application. Within the investigated parameter 
ranges, the prototype enables users to obtain serviceability predictions, review inter­
nally evaluated prediction intervals, apply applicability-domain screening, and generate 
engineering reports without requiring specialized knowledge of machine-learning algo­
rithms; it remains a decision-support prototype rather than a substitute for code-based 
or project-specific verification.

Conclusions
This study presented an integrated explainable and uncertainty-aware artificial intelli­
gence framework for the serviceability assessment of reinforced and prestressed concrete 
members. The proposed methodology combines machine-learning prediction, SHapley 
Additive exPlanations (SHAP)-based interpretation, split conformal prediction, Monte 
Carlo robustness assessment, Non-dominated Sorting Genetic Algorithm II (NSGA-II) 
multi-objective optimization, applicability-domain screening, and a prototype graphical 
user interface (GUI) within a unified engineering decision-support framework. Based on 
the results obtained in this study, the following conclusions are drawn:

1.	 A comprehensive quality-controlled experimental database comprising 19,863 
experimentally verified observations collected from 30 independent experimental 
programs was assembled and used to develop predictive models for crack width (wk), 
mean crack spacing (sm), and maximum crack spacing (smax). The resulting database 
provides a structured foundation for explainable and uncertainty-aware machine-
learning analysis within the investigated serviceability domain.
2.	 Under five-fold GroupKFold validation, the optimized LightGBM model achieved an 
R2 of 0.808 for wk prediction, whereas the optimized CatBoost model achieved an R2 
of 0.672 for sm prediction. These results indicate stronger predictive performance for 
wk than for sm and demonstrate transferability to experimental programs excluded 
from the corresponding validation folds within the compiled database. However, they 
should not be interpreted as fully independent external validation.
3.	 SHAP analysis identified reinforcement stress, normalized bending demand, 
reinforcement ratio, bending moment, and the stress-to-yield-strength ratio as 
the most influential predictors. The resulting feature interpretations are consistent 
with established reinforced-concrete serviceability mechanics and improve the 
transparency of the developed predictive models.
4.	 Split conformal prediction and Monte Carlo simulation provided complementary 
assessments of predictive uncertainty and model sensitivity within the adopted 
validation framework. The split conformal approach achieved internally evaluated 
empirical coverage probabilities of 96.79% for wk prediction and 98.07% for sm 
prediction while producing narrower prediction intervals than the residual-based 
comparator. Under the adopted independent ± 15% uniform-perturbation scenario, 
6.96% of the Monte Carlo realizations exceeded the adopted 0.30 mm crack-width 
limit. This exceedance rate characterizes the adopted illustrative uncertainty scenario 
and should not be interpreted as a general probability of structural failure or reliability.
5.	 The integration of the optimized surrogate machine-learning models with NSGA-II 
was used to generate Pareto-optimal reinforcement-detailing solutions that balance 
serviceability performance and reinforcement demand. Rather than producing a 
```

## PDF Page 050

```text
Page 50 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

single deterministic optimum, the proposed optimization framework provides a set of 
feasible reinforcement-detailing alternatives under predefined structural and loading 
conditions.
6.	 In the illustrative engineering case study, the selected optimized reinforcement 
configuration reduced the predicted wk and sm values by approximately 33.63% 
and 37.80%, respectively, relative to the baseline reinforcement configuration, 
while increasing reinforcement demand by 46.72%. These values describe the 
investigated case study and should not be interpreted as universally achievable design 
improvements.
7.	 Benchmarking against selected published experimental observations and previously 
reported machine-learning studies provided corroborative evidence of engineering 
consistency. However, because the available benchmarking data are limited in scope 
and sample size, broader independent validation using external experimental datasets 
remains necessary before extending the conclusions to structural populations beyond 
those represented in the compiled database.
8.	 A prototype graphical user interface, CrackWise-AI, was developed to facilitate 
implementation of the proposed framework. The application enables users to predict 
crack width and crack spacing, review internally evaluated prediction intervals, apply 
applicability-domain screening, evaluate predicted serviceability responses, and 
generate engineering reports through an accessible interface.

Overall, this study presents a unified engineering framework integrating explainable 
artificial intelligence, grouped cross-validation, uncertainty quantification, multi-objec­
tive optimization, applicability-domain screening, and a prototype graphical user inter­
face for the serviceability assessment of reinforced and prestressed concrete members. 
Within the scope of the compiled experimental database and investigated parameter 
ranges, the proposed framework demonstrated the potential to support serviceability 
assessment and reinforcement-detailing decisions. However, it is intended to comple­
ment, rather than replace, design-code provisions, project-specific verification, and pro­
fessional engineering judgment. Independent validation using external experimental and 
field datasets would further strengthen confidence in broader engineering application. 
Future research should expand the experimental database, enhance uncertainty quanti­
fication, and integrate the framework with structural health monitoring and digital twin 
technologies.

Limitations and future research directions

Study limitations
Although the proposed framework demonstrated encouraging predictive performance 
and engineering interpretability, its findings should be interpreted within the scope of 
the compiled experimental database and the methodological assumptions adopted dur­
ing model development.

The proposed machine-learning models were developed using a quality-controlled 
database compiled from published experimental investigations conducted by indepen­
dent research groups. Despite rigorous data screening, harmonization, and quality-con­
trol procedures, unavoidable inter-study heterogeneity remains because of differences 
in specimen preparation, testing protocols, instrumentation, measurement techniques, 
and reporting practices among the original investigations. Such variability inevitably 
```

## PDF Page 051

```text
Page 51 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

introduces additional uncertainty that cannot be completely eliminated when integrat­
ing large experimental datasets from multiple independent sources. Furthermore, inte­
rior reinforced concrete members constitute the majority of the available experimental 
data. Consequently, the predictive models are expected to be most representative of this 
structural configuration, whereas additional experimentally validated edge and corner 
specimens would further improve model generalization across a broader range of struc­
tural configurations.

The adopted GroupKFold strategy evaluates model transferability to experimental 
programs excluded from each validation fold; however, it does not constitute fully inde­
pendent external validation because database assembly, variable harmonization, and 
model-development decisions were derived from the compiled dataset. Consequently, 
independent validation using external experimental datasets would further strengthen 
confidence in broader engineering applications. Long-term field-monitoring observa­
tions would also provide valuable evidence for assessing model performance under 
in-service conditions, particularly for structural configurations, loading scenarios, envi­
ronmental exposures, and material systems that remain underrepresented in the avail­
able literature.

An additional methodological consideration concerns the uncertainty-quantification 
framework. Split conformal prediction was calibrated and evaluated within the same 
GroupKFold validation framework to maintain methodological consistency through­
out model assessment. Although this provides a practical estimate of prediction-inter­
val coverage, the reported coverage values should be interpreted as internally validated 
estimates rather than fully independent uncertainty measures. Independent calibration 
datasets or nested validation would provide a more rigorous uncertainty assessment in 
future studies. Accordingly, the reported prediction intervals are intended to support 
engineering decision-making within the adopted validation framework rather than rep­
resent definitive reliability guarantees.

The Monte Carlo robustness assessment employed a bounded uncertainty scenario 
based on independent ± 15% perturbations using uniform probability distributions. This 
approach was designed to evaluate model robustness under representative engineer­
ing variability rather than reproduce the exact probabilistic characteristics of reinforced 
concrete structures. Because statistically representative probability distributions were 
unavailable for all governing variables within the compiled database, the adopted meth­
odology provides a practical, distribution-independent robustness assessment while 
avoiding unsupported probabilistic assumptions. Consequently, the reported robust­
ness results should be interpreted within the adopted uncertainty scenario. Future stud­
ies may investigate alternative perturbation magnitudes, probability distributions, and 
uncertainty models to provide a more comprehensive assessment of model robustness.

The proposed NSGA-II framework was formulated as a reinforcement-detailing opti­
mization methodology in which only practically controllable detailing variables were 
treated as optimization decision variables, while structural geometry, loading condi­
tions, and material properties were maintained as predefined design conditions. Con­
sequently, the resulting Pareto-optimal solutions should be interpreted as feasible 
reinforcement-detailing alternatives for predefined structural configurations rather than 
universally optimal structural designs.
```

## PDF Page 052

```text
Page 52 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Finally, the SHAP interpretations, conformal prediction intervals, surrogate predic­
tion models, and NSGA-II optimization results should be interpreted only within the 
applicability domain represented by the available experimental data and the screening 
procedures adopted in this study. Predictions should therefore not be extrapolated to 
structural configurations, material properties, or loading conditions outside the avail­
able experimental domain without additional experimental evidence and appropriate 
engineering judgment. Collectively, the adopted grouped validation strategy, uncer­
tainty-quantification framework, explainability analyses, optimization methodology, and 
applicability-domain screening support engineering use within the investigated param­
eter ranges. Applicability-domain screening reduces—but does not eliminate—the risk 
of unsupported extrapolation and should not replace project-specific engineering verifi­
cation or code-based design procedures.

Future research directions
Future research should expand the experimental database through newly generated 
independent laboratory datasets, additional edge and corner specimens, and long-term 
field-monitoring observations to strengthen external validation and improve model gen­
eralization across a wider range of structural configurations.

Physics-informed machine-learning approaches integrated with established struc­
tural mechanics principles may further improve extrapolation capability while preserv­
ing physical consistency. Future studies should also investigate experimentally calibrated 
probability distributions, variable-specific stochastic models, alternative uncertainty-
calibration strategies, and independent calibration datasets to strengthen reliability-ori­
ented uncertainty quantification.

The proposed framework may be extended by incorporating additional serviceability 
indicators, including crack propagation rate, deflection, stiffness degradation, and dura­
bility-related performance measures within a unified predictive framework. Advanced 
deep-learning architectures [49], graph-based learning algorithms, transfer-learning 
strategies [50], and reliability-based optimization methods also represent promising 
directions for improving predictive performance in structurally related but data-limited 
engineering applications.

Finally, the integration of structural health monitoring, digital twin technologies, and 
continuous model updating has the potential to support adaptive, real-time serviceabil­
ity assessment and engineering decision-support systems for next-generation reinforced 
and prestressed concrete infrastructure.

Authors’ contributions
A.N.E. (Ahmed N. Elbelacy) conceived and designed the study; compiled and processed the experimental database; 
developed the machine learning models; conducted model training, validation, explainable artificial intelligence (XAI) 
analysis, uncertainty assessment, Monte Carlo simulations, and serviceability-oriented optimization; analyzed and 
interpreted the results; prepared all figures and tables; wrote the original draft of the manuscript; reviewed and revised 
the manuscript; and approved the final version of the manuscript.

Funding
The author received no specific funding for this work.

Data availability
The datasets used and/or analyzed during the current study are available from the corresponding author upon 
reasonable request.
```

## PDF Page 053

```text
Page 53 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

Declarations

Ethics approval and consent to participate
Not applicable.

Consent for Publication
Not applicable.

Competing interests
The authors declare no competing interests.

Received: 22 June 2026 / Accepted: 31 August 2026

References
1.	
European Committee for Standardization (CEN). EN 1992–1–1:2004 + A1:2014 Eurocode 2: design of concrete struc­
tures—Part 1–1: general rules and rules for buildings. Brussels, Belgium, 2014.
2.	
American Concrete Institute (ACI). ACI 318–19 Building Code Requirements for Structural Concrete (ACI 318–19) and 
Commentary (ACI 318R-19). Farmington Hills, MI, USA, 2019. https://doi.org/10.14359/51716937.
3.	
International Federation for Structural Concrete (fib) (2013) fib model code for concrete structures 2010. Ernst & Sohn, 
Berlin, Germany
4.	
Harajli MH, Naaman AE. Static and fatigue tests on partially prestressed beams. J Struct Eng. 1985;111(7):1602–18. ​h​t​t​p​s​:​/​/​d​
o​i​.​o​r​g​/​1​0​.​1​0​6​1​/​(​A​S​C​E​)​0​7​3​3​-​9​4​4​5​(​1​9​8​5​)​1​1​1​:​7​(​1​6​0​2​)​.​
5.	
Padmarajaiah SK, Ramaswamy A (2001) Crack-width prediction for high-strength concrete fully and partially prestressed 
beam specimens containing steel fibers. ACI Struct J 98(1):1–10. https://doi.org/10.14359/10752
6.	
Karayannis CG, Chalioris CE (2013) Design of partially prestressed concrete beams based on the cracking control provi­
sions. Eng Struct 48:402–416. https://doi.org/10.1016/j.engstruct.2012.09.​020
7.	
Deng Y, Gui J, Zhang H, Taliercio A, Zhang P, Wong SHF, Sukontasukkul P, Khan A, Li L, Tang Y, Chen X (2022) Study on crack 
width and crack resistance of eccentrically tensioned steel-reinforced concrete members prestressed by CFRP tendons. 
Eng Struct 252:113651. https://doi​.org/10.101​6/j.engstru​ct.2021.​113651
8.	
Terán-Torres BT, Elías-Chávez AA, Valdez-Tamez PL, Rodríguez-Rodríguez JA, Juárez-Alvarado CA (2024) Flexural stiffness 
and crack width of partially prestressed beams with unbonded tendons. Buildings 14:2619. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​9​0​/​b​u​i​l​d​i​
n​g​s​1​4​0​9​2​6​1​9​
9.	
Dai L, Wang L, Zhang J, Zhang X (2016) A global model for corrosion-induced cracking in prestressed concrete structures. 
Eng Fail Anal 62:263–275. https://doi​.org/10.101​6/j.engfail​anal.201​6.01.013
10.	 Wang L, Dai L, Bian H, Ma Y, Zhang J (2019) Concrete cracking prediction under combined prestress and strand corrosion. 
Struct Infrastruct Eng 15:285–295. https://doi​.org/10.108​0/15732479.​2018.155​0519
11.	 Vereecken E, Botte W, Lombaert G, Caspeele R (2021) Assessment of corroded prestressed and posttensioned concrete 
structures: a review. Struct Concr 22:2556–2580. https://doi.org/10.1002/suco.202100050
12.	 Ahmed M, El-Sayed AK, Alhozaimy AM, Al-Negheimish AI, Alabdulkarim A. Prediction of strand corrosion damage in 
prestressed concrete beams through visual inspection of corrosion concrete cracking. Construct Build Mater. 2024;416. 
https://doi.org/10.1016/j.conbuildmat.2024.​135232
13.	 Franceschini L, Belletti B, Tondolo F, Sanchez J (2023) A simplified stress–strain relationship for the mechanical behavior of 
corroded prestressing strands: The SCPS-model. Struct Concr 24(1):189–210
14.	 van der Esch A, Wolfs R, Wijte S (2024) Crack width and crack spacing in reinforced and prestressed concrete elements: 
data description and acquisition. Data Brief 54:110305. https://doi.org/10.1016/j.dib.2024.110305
15.	 Salehi H, Burgueño R (2018) Emerging artificial intelligence methods in structural engineering. Eng Struct 171:170–189
16.	 Mosavi A, Ozturk P, Chau KW (2018) Flood prediction using machine learning models: literature review. Water 10:1536
17.	 Chou JS, Pham AD (2013) Enhanced artificial intelligence for predicting concrete strength and durability. Constr Build 
Mater 44:318–330
18.	 Behnood A, Golafshani EM (2020) Predicting the compressive strength of silica fume concrete using hybrid machine 
learning algorithms. Constr Build Mater 265:120192
19.	 Concha NC, Oreta AWC (2018) A model for time-to-cracking of concrete due to chloride-induced corrosion using artificial 
neural network. IOP Conf Ser Mater Sci Eng 431(7):072009. https://doi​.org/10.108​8/1757-899X​/431/7/0​72009
20.	 Concha NC, Oreta AWC (2021) Investigation of the effects of corrosion on bond strength of steel in concrete using neural 
network. Comput Concr 28:77–91. https://doi.org/10.12989/cac.2021.28.1.077
21.	 Concha NC, Oreta AWC (2020) An improved prediction model for bond strength of deformed bars in reinforced concrete 
using ultrasonic pulse velocity test and artificial neural network. Int J GEOMATE 18(65):179–184. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​2​1​6​6​0​/​
2​0​2​0​.​6​5​.​9​1​3​9​
22.	 Concha NC (2022) Neural network model for bond strength of FRP bars in concrete. Structures 41:306–317. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​
/​1​0​.​1​0​1​6​/​j​.​i​s​t​r​u​c​.​2​0​2​2​.​0​4​.​0​8​8​
23.	 Concha N, Aratan JR, Derigay EM, Martin JM, Taneo RE (2023) A hybrid neuro-swarm model for shear strength of steel fiber 
reinforced concrete deep beams. J Build Eng 76:107340. https://doi.org/10.1016/j.jobe.2023.107340
24.	 Caranto JK, Loyola K, Paredes M, Unisan DC, Villaverde MF, Lictaoa C, Concha N (2026) Parametric analysis and neuro-
swarm shear strength model of corrosion damaged RC beams. Asian J Civ Eng 27:2967–2979. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​4​2​
1​0​7​-​0​2​6​-​0​1​6​5​1​-​5​
25.	 Lundberg SM, Lee SI. A unified approach to interpreting model predictions. Proceedings of the 31st International Confer­
ence on Neural Information Processing Systems. 2017;4765–74.
26.	 Lundberg SM, Erion G, Chen H, DeGrave A, Prutkin JM, Nair B, Katz R, Himmelfarb J, Bansal N, Lee SI (2020) From local 
explanations to global understanding with explainable AI for trees. Nat Mach Intell 2:56–67. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​3​8​/​s​4​2​2​5​
6​-​0​1​9​-​0​1​3​8​-​9​
```

## PDF Page 054

```text
Page 54 of 54
Elbelacy Journal of Engineering and Applied Science          (2026) 73:349 

27.	 Liu D, Wu J, Zhu Y, Xie L (2025) Crack-width prediction model and rapid design method for partially prestressed concrete 
beams using boosting framework. Eng Struct 329:119854. https://doi​.org/10.101​6/j.engstru​ct.2025.​119854
28.	 Breiman L (2001) Random forests. Mach Learn 45:5–32
29.	 Geurts P, Ernst D, Wehenkel L (2006) Extremely randomized trees. Mach Learn 63:3–42
30.	 Chen T, Guestrin C. XGBoost: A scalable tree boosting system. Proceedings of the 22nd ACM SIGKDD International Confer­
ence on Knowledge Discovery and Data Mining. 2016;785–94. https://doi.org/10.1145/2939672.2939785.
31.	 Ke G, Meng Q, Finley T, Wang T, Chen W, Ma W, Ye Q, Liu TY. LightGBM: a highly efficient gradient boosting decision tree. 
Adv Neural Inform Process Syst. 2017;30:3146–54.
32.	 Prokhorenkova L, Gusev G, Vorobev A, Dorogush AV, Gulin A. CatBoost: unbiased boosting with categorical features. Adv 
Neural Inform Process Syst. 2018;31:6638–48.
33.	 Liu J, Wang S, Chen K, Wang K, Fan Y, Wang Q (2026) Synthetic data augmentation and integrated prediction framework 
for low-carbon recycled concrete: leveraging CTGAN and multiple ML models stacking. J Clean Prod 543:147599. ​h​t​t​p​s​:​/​/​d​
o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​j​c​l​e​p​r​o​.​2​0​2​6​.​1​4​7​5​9​9​
34.	 Emadi S, FarmanaraBozorgzad AH, Lotfabadi P, Ma H (2026) An explainable AI framework for crack width behavior analysis 
in prestressed concrete beams. Prestress Technology 1:1–23
35.	 Yang K, Xu J, Ni X (2025) Machine-learning-based probabilistic model and design-oriented formula of shear strength 
capacity of UHPC beams. Materials (Basel) 18(20):4800. https://doi.org/10.3390/ma18204800
36.	 Zhang Y, Wang Z, Liu J, Lv X, Liu F. A metaheuristic-driven categorical boosting framework with interpretability for high-
precision prediction of mechanical properties in corroded reinforced concrete beams. Eng Struct. 2026, in press.
37.	 Geronimo AA, Reformado DC, Sarmiento EJ, Lictaoa C, Concha NC (2026) Neuro-swarm fire resistance model of concrete-
filled steel tube. Steel Composite Struct 58(5):647–676. https://doi.org/10.12989/scs.2026.58.5.647
38.	 Deb K, Pratap A, Agarwal S, Meyarivan T (2002) A fast and elitist multiobjective genetic algorithm: NSGA-II. IEEE Trans Evol 
Comput 6:182–197
39.	 Blank J, Deb K (2020) Pymoo: multi-objective optimization in Python. IEEE Access 8:89497–89509
40.	 Neville AM (2011) Properties of concrete, 5th ed. Pearson Education Limited
41.	 Concha N, Bayhonan JM, Paano J, Sultan AD, Tunay MSA (2026) Parametric analysis and machine learning model for 
compressive strength of rice husk ash concrete. Arch Comput Methods Eng 33:5775–5804. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​1​1​8​3​
1​-​0​2​5​-​1​0​4​7​9​-​2​
42.	 Clemente SJC, Concha NC (2019) Back propagation artificial neural network modeling of flexural and compressive 
strength of concrete reinforced with polypropylene fibers. Int J GEOMATE 16(57):183–188. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​2​1​6​6​0​/​2​0​1​9​.​5​
7​.​8​3​3​0​
43.	 Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, Blondel M, Prettenhofer P, Weiss R, Dubourg V, Vander­
plas J, Passos A, Cournapeau D, Brucher M, Perrot M, Duchesnay E (2011) Scikit-learn: machine learning in Python. J Mach 
Learn Res 12:2825–2830
44.	 Melchers RE, Beck AT (2018) Structural reliability analysis and prediction, 3rd ed. John Wiley & Sons
45.	 Ang AH-S, Tang WH (2007) Probability concepts in engineering: emphasis on applications to civil and environmental 
engineering, 2nd ed. John Wiley & Sons
46.	 Concha NC, Agustin JM, Gancayco MM, Maguigad DA, Mundo D (2025) Confinement behavior and prediction models of 
ultra-high strength concrete using metaheuristic tuned neural network. Comput Concr 35(3):339–355. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​
1​2​9​8​9​/​c​a​c​.​2​0​2​5​.​3​5​.​3​.​3​3​9​
47.	 Concha N, Acuyado C, Bernal A, Dumag ZG, Francisco JE, Prado KC. Development of nomogram for torsional strength of 
reinforced concrete using hybrid machine learning algorithm. Asian J Civil Eng 2025. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​4​2​1​0​7​-​0​2​
5​-​0​1​6​3​0​-​2​
48.	 Srivaranun S, Tannawee T, Jirawattanasomkul T, Jongvivatsakul P, Sato Y, Likitlersuang S. Field investigation and numerical 
analysis of horizontal cracking in ledge girders of post-tensioned concrete bridges. Eng Struct. 2024;307. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​1​0​1​6​/​j​.​e​n​g​s​t​r​u​c​t​.​2​0​2​4​.​1​1​7​8​6​6​
49.	 Liu Z, Wang Y, Vaidya S, Ruehle F, Halverson J, Soljacic M, Hou T, Tegmark M. KAN: Kolmogorov-Arnold Networks. arXiv, 
2024. https://arxiv.org/abs/2404.19756
50.	 Pan SJ, Yang Q (2010) A survey on transfer learning. IEEE Trans Knowl Data Eng 22(10):1345–1359. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​
T​K​D​E​.​2​0​0​9​.​1​9​1​

Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.
```
