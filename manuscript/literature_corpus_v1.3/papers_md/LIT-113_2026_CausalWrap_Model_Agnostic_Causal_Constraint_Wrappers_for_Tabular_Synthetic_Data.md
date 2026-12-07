---
paper_id: "LIT-113"
original_filename: "2026 CausalWrap Model-Agnostic Causal Constraint Wrappers for Tabular Synthetic Data.pdf"
original_relative_path: "papers/2026 CausalWrap Model-Agnostic Causal Constraint Wrappers for Tabular Synthetic Data.pdf"
original_pdf_sha256: "a17b35303e12826bbaaf3cdbbd4f2d8da88c6f66daa0a09a2644972d73ec0282"
title: "CausalWrap: Model-Agnostic Causal Constraint Wrappers for Tabular Synthetic Data"
authors: "Amir Asiaee; Zhuohui J. Liang; Chao Yan"
year: 2026
journal_or_conference: "arXiv preprint"
doi: null
pdf_page_count: 13
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
CausalWrap: Model-Agnostic Causal Constraint Wrappers for Tabular

Synthetic Data

Amir Asiaee1
Zhuohui J. Liang1
Chao Yan2

1Department of Biostatistics, Vanderbilt University Medical Center, Nashville, TN, USA
2Department of Biomedical Informatics, Vanderbilt University Medical Center, Nashville, TN, USA
{amir.asiaeetaheri, zhuohui.liang.1, chao.yan.1}@vumc.org

arXiv:2603.02015v1  [cs.LG]  2 Mar 2026

Abstract

Tabular synthetic data generators are typically
trained to match observational distributions, which
can yield high conventional utility (e.g., column
correlations, predictive accuracy) yet poor preser-
vation of structural relations relevant to causal
analysis and out-of-distribution (OOD) reason-
ing. When the downstream use of synthetic data
involves causal reasoning—estimating treatment
effects, evaluating policies, or testing mediation
pathways—merely matching the observational dis-
tribution is insufficient: structural fidelity and
treatment-mechanism preservation become essen-
tial. We propose CausalWrap (CW), a model-
agnostic wrapper that injects partial causal knowl-
edge (PCK)—trusted edges, forbidden edges, and
qualitative/monotonic constraints—into any pre-
trained base generator (GAN, VAE, or diffusion
model), without requiring access to its internals.
CW learns a lightweight, differentiable post-hoc
correction map applied to samples from the base
generator, optimized with causal penalty terms un-
der an augmented-Lagrangian schedule. We pro-
vide theoretical results connecting penalty-based
optimization to constraint satisfaction and relating
approximate factorization to joint distributional
control. We validate CW on simulated structural
causal models (SCMs) with known ground-truth
interventions, semi-synthetic causal benchmarks
(IHDP and an ACIC-style suite), and a real-world
ICU cohort (MIMIC-IV) with expert-elicited par-
tial graphs. CW improves causal fidelity across
diverse base generators—e.g., reducing average
treatment effect (ATE) error by up to 63% on ACIC
and lifting ATE agreement from 0.00 to 0.38 on
the intensive care unit (ICU) cohort—while largely
retaining conventional utility.

1
INTRODUCTION
Synthetic data generation has emerged as a critical tool
for enabling data sharing, augmentation, and method
benchmarking in high-stakes domains such as healthcare
[Walonoski et al., 2018, Choi et al., 2017]. The standard
approach trains a deep generative model—generative adver-
sarial network (GAN) [Xu et al., 2019, Park et al., 2018],
variational autoencoder (VAE), diffusion model [Kotelnikov
et al., 2023], or large language model (LLM)—to approxi-
mate the observational joint distribution P(X) and samples
new records from the learned model. Conventional evalua-
tion metrics focus on distributional resemblance (marginal
statistics, pairwise correlations, Wasserstein distance) or
downstream predictive utility (train-on-synthetic, test-on-
real, or TSTR) [Yan et al., 2024, Liang et al., 2025].
However, when the downstream task involves causal
reasoning—estimating treatment effects, evaluating poli-
cies under counterfactual scenarios, or testing mediation
pathways—matching the observational distribution may
be necessary but insufficient. Causal conclusions rely on
the data-generating process preserving conditional indepen-
dence structure, mechanism modularity, and interventional
semantics [Pearl, 2009, Peters et al., 2017]. A synthetic
dataset that closely matches observational statistics but dis-
torts the treatment-assignment mechanism or the outcome
model can produce misleading treatment effect estimates
and flawed policy recommendations [Amad et al., 2025].
Recent work has begun addressing this gap from comple-
mentary angles: STEAM [Amad et al., 2025] augments
generators with treatment-mechanism–specific losses; Tab-
Struct [Jiang et al., 2025] proposes structural fidelity met-
rics; DCM [Chao et al., 2023] builds generators directly
from causal graphs; and C-DGMs [Stoian et al., 2024] en-
force hard domain constraints via differentiable layers (see
Section 2 for details).
These approaches are valuable but share a common lim-
itation: they either require a fully specified causal graph
(e.g., DCM) or address only specific types of constraints
(STEAM targets treatment mechanisms; C-DGMs target
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
domain-knowledge constraints but not causal structure). In
practice, domain experts often possess partial causal knowl-
edge (PCK): a subset of trusted directed edges (“smoking
causes lung cancer”), forbidden edges (“treatment cannot
cause age”), temporal orderings, qualitative monotonicity
constraints (“increasing drug dose cannot decrease blood
pressure”), and directional effect signs. Crucially, practi-
tioners may only have access to samples from an existing
off-the-shelf generator—without the ability to modify its
architecture or training procedure—and want to improve its
causal properties post hoc.
Contributions. This paper introduces CausalWrap, a
model-agnostic post-hoc correction wrapper that injects
PCK into samples from any base tabular generator. Our
contributions are:

1. A flexible causal constraint framework. We formal-
ize partial causal knowledge as trusted edges, forbid-
den edges, and qualitative/monotonic constraints, and
define differentiable penalty functionals based on ker-
nel independence measures and paired-sample compar-
isons.

2. Theoretical results. We prove penalty-method conver-
gence to constraint-satisfying optima (Theorem 1) and
a chain-rule TV bound showing that approximate con-
ditional matching implies joint distributional closeness
(Proposition 1).

3. An augmented-Lagrangian training schedule. We
extend the basic penalty method to an augmented-
Lagrangian scheme with dual updates, improving con-
vergence without requiring manual λ-tuning.

4. Comprehensive experiments. We evaluate Causal-
Wrap on simulated SCMs (Tier 1), semi-synthetic
causal benchmarks (Tier 2: IHDP and an Atlantic
Causal Inference Conference (ACIC)-style suite), and
a real-world ICU cohort from MIMIC-IV (Tier 3) us-
ing a small clinically-plausible constraint set. We wrap
three base generators (CTGAN, TabDDPM, TVAE)
and include an oracle SCM sampler for Tier 1 as an
upper bound when the full causal model is known.

2
RELATED WORK

2.1
TABULAR SYNTHETIC DATA GENERATORS
GAN-based generators include CTGAN [Xu et al., 2019],
TableGAN [Park et al., 2018], and CTAB-GAN+ [Zhao
et al., 2022]; VAE-based approaches include TVAE [Xu
et al., 2019]. Diffusion-based generators such as TabDDPM
[Kotelnikov et al., 2023] apply DDPM [Ho et al., 2020]
with multinomial and Gaussian diffusion for mixed-type
columns, achieving state-of-the-art fidelity. Score-based
SDEs [Song et al., 2021] and LLM-based methods (GReaT
[Borisov et al., 2023]) provide further alternatives; see Shi
et al. [2025] for a survey.

2.2
MEDICAL AND EHR SYNTHETIC DATA
Synthetic electronic health record (EHR) generation is mo-
tivated by regulatory barriers to data sharing and privacy
risk. MedGAN [Choi et al., 2017] generates multi-label
discrete patient records using an autoencoder-GAN architec-
ture. EMR-WGAN [Zhang et al., 2020] improves upon this
by incorporating the Wasserstein objective and removing the
autoencoder, yielding higher-fidelity EHR simulation. Re-
cent tutorials and reviews emphasize evaluation and repro-
ducibility in health data synthesis [Yan et al., 2024]; Liang
et al. [2025] demonstrate clinically grounded synthetic co-
hort generation for multi-national longitudinal studies.

2.3
CAUSAL MODELS AND CAUSAL
GENERATIVE MODELING
SCMs provide a mechanism-based factorization with inter-
ventional and counterfactual semantics [Pearl, 2009, Peters
et al., 2017]. CausalGAN [Kocaoglu et al., 2018] learns
causal implicit generative models structured by a given
causal graph, enabling both observational and interventional
sampling. DCM [Chao et al., 2023] couples diffusion mod-
els with causal graphs for interventional and counterfactual
queries. Relational SCM-based synthesis extends to multi-
table data [Hoppe et al., 2025]. DeCaFlow [Almodóvar et al.,
2025] uses normalizing flows for deconfounding and causal
generation.

2.4
TREATMENT-EFFECT–ORIENTED
SYNTHETIC DATA AND EVALUATION
STEAM [Amad et al., 2025] proposes desiderata (covari-
ate, treatment-assignment, and outcome preservation) and
evaluation metrics tailored to downstream treatment-effect
analysis in medicine, augmenting a base generator with
mechanism-specific losses. TabStruct [Jiang et al., 2025]
emphasizes structural fidelity and introduces “global utility”
as an SCM-free proxy metric. Fairness-aware synthetic gen-
eration uses causal or counterfactual constraints [Nagesh
et al., 2025, Kusner et al., 2017]. Causal-TGAN [Wen et al.,
2021] injects a known causal graph into CTGAN’s condi-
tional generation. The “Causality for Tabular Data Synthesis”
(CaTS) benchmark [Tu et al., 2024] evaluates tabular gen-
erators on causal metrics using high-order structural causal
models.

2.5
CONSTRAINED DEEP GENERATIVE
MODELS
Stoian et al. [Stoian et al., 2024] show how to transform
DGMs into Constrained DGMs (C-DGMs) by adding a dif-
ferentiable constraint layer that guarantees sample compli-
ance with domain constraints—achieving near-100% com-
pliance compared to >95% violation rates in unconstrained
models. Physics-informed generative models [Yang and
Perdikaris, 2018] embed PDE constraints as soft penal-
ties in the generator loss, providing a template for domain-
knowledge regularization. Augmented Lagrangian methods
for constrained neural network training [Kotary and Fioretto,
```

## PDF Page 003

```text
2024, Lavado et al., 2023] provide convergence-guaranteed
alternatives to fixed-penalty approaches.

2.6
CAUSAL DISCOVERY, INDEPENDENCE
TESTING, AND CONSTRAINED
OPTIMIZATION
Causal discovery methods—constraint-based (PC/FCI)
[Spirtes et al., 2000], score-based (GES) [Chickering, 2002],
and continuous (NOTEARS) [Zheng et al., 2018]—can pro-
vide partial graphs; CausalWrap uses such knowledge to
constrain a generator’s output distribution. Kernel indepen-
dence measures (Hilbert-Schmidt independence criterion,
HSIC [Gretton et al., 2005], distance correlation [Székely
et al., 2007], KCIT [Zhang et al., 2011]) serve as differen-
tiable penalties, and penalty/augmented-Lagrangian meth-
ods [Bertsekas, 1999] provide the optimization framework.
Classifier two-sample tests [Lopez-Paz and Oquab, 2016]
offer practical alternatives for distributional comparison.

3
PROBLEM SETUP

3.1
DATA AND BASE GENERATOR

Let X = (X1, . . . , Xd) ∈X ⊆Rd denote a mixed-type
tabular record with d columns (continuous or binary; multi-
class categorical columns can be one-hot encoded into bi-
nary indicators). Let P denote the (unknown) population
distribution over X, and let Dn = {x(i)}n

i=1 ∼P n be the
observed dataset.
A base synthetic data generator is a (possibly neural) sam-
pling mechanism G : Z →X with latent noise Z ∼ν (e.g.,
GAN generator, VAE decoder, or diffusion reverse process).
It induces a model distribution Qbase on X. We assume only
black-box access to the base model: we can (i) train it on Dn
using its standard procedure (or receive a pretrained model)
and (ii) draw samples from Qbase. CausalWrap does not
require access to the base generator’s internal parameters,
training loss, or gradients (see Figure 3 for an overview of
the pipeline).

3.2
PARTIAL CAUSAL KNOWLEDGE

We represent available causal knowledge (illustrated in Fig-
ure 1) by a tuple K = (E+, E0, M), where:

• E+ ⊆[d] × [d]: trusted directed edges i →j (“Xi is
a direct cause of Xj”).

• E0 ⊆[d] × [d]: forbidden edges (“Xi does not directly
cause Xj”).

• M: qualitative constraints (monotonicity, sign restric-
tions). Each m ∈M specifies a 4-tuple (i, j, S, σ)
meaning “Xj is σ-monotone in Xi given XS”, with
σ ∈{+, −}. The conditioning set S is arbitrary and
need not correspond to a parent set; the formalism en-
codes any qualitative monotonic relationship, though
in practice the constraints are typically motivated by
causal reasoning.

This knowledge may be elicited from domain experts, de-

?

X1
X2

E0

E+
E+

X3
X4

Figure 1: Partial causal knowledge K = (E+, E0, M). Green
solid: trusted edges (E+). Red dashed: forbidden edges (E0). Gray
dotted: unknown status.

rived from temporal structure (e.g., pre-treatment variables
precede treatment), or extracted from data via causal dis-
covery algorithms that return partial graphs or equivalence
classes [Spirtes et al., 2000, Zheng et al., 2018]. Temporal
precedence information can be encoded by adding forbidden
edges to E0 (e.g., forbidding post-treatment variables from
directly causing pre-treatment variables).

Example 1 (ICU partial graph). In an ICU cohort, an
expert might specify: E+
=
{severity→treatment,
treatment→outcome},
E0
=
{treatment→age,
treatment→sex}, and M
=
{severity monotonically
increases outcome risk}.

3.3
UTILITY AND CONSTRAINT FUNCTIONALS

Let U(P, Q) be a distributional loss measuring conventional
similarity (e.g., IPM such as Wasserstein W or MMD, or
adversarial loss) and let ΩK(Q) be a nonnegative functional
that quantifies violation of knowledge constraints. We aim
to learn a synthetic distribution that trades off conventional
resemblance and causal constraint satisfaction:

min

ϕ
U(P, Qϕ) + λ ΩK(Qϕ),
λ > 0.
(1)

In our setting, Qϕ := (fϕ)# Qbase is obtained by applying
a differentiable correction map fϕ : X →X to samples
from a pretrained base generator Qbase.
Constraint
Functionals. We
define
ΩK(Q)
=
α ΩCI(Q; E+, E0) + β Ωmono(Q; M) as a weighted
sum of two types of penalties:
(1) Residualized independence constraints. Let Pa+(j)
denote the trusted parents of Xj induced by E+. We fit
simple edge models ˆmj(XPa+(j)) on real data (linear re-
gression for continuous targets, logistic regression for bi-
nary targets) and define residuals ˜Xj := Xj −ˆmj(XPa+(j))
(with ˜Xj = Xj when Pa+(j) = ∅). For each forbidden pair
(a, b) ∈E0, we penalize dependence between residuals

under Q:

�

wa,b HSIC( ˜Xa, ˜Xb; Q),
(2)

ΩCI(Q) :=

(a,b)∈E0

where HSIC is computed with a radial basis function (RBF)
kernel [Gretton et al., 2005]. This residualization acts as a
differentiable proxy for conditional-independence structure
implied by the trusted graph (see Figure 2). Although HSIC
is symmetric, the residualization step is direction-aware: for
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 003: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
∇ϕ

˜x ∼Qbase
x = fϕ(˜x)
Residuals
˜
Xa, ˜
Xb

HSIC
penalty
−ˆ
m

Figure 2: Gradient flow through the CI penalty. Forward (black):
raw samples pass through fϕ; frozen edge models ˆm produce resid-
uals; HSIC on residual pairs gives the penalty. Backward (red):
gradients flow back through fϕ only (edge models are frozen).

Real Data

train
sample

Base Gen.

Raw

Correction

Qbase

fϕ

D ∼P

˜x

∇ϕ

Loss
L(ϕ)

Knowledge

Corrected
x=fϕ(˜x)

K

Figure 3: CausalWrap pipeline. A pretrained base generator
(frozen) produces raw samples; a correction map fϕ produces
corrected samples, which—together with real data and partial
knowledge K—feed the loss. Black: forward data flow; red: gradi-
ent (only ϕ is updated).

a forbidden edge a →b, the residual ˜Xb is computed by
regressing out the trusted parents Pa+(b), so the penalty
structure reflects the directed nature of E0. Note that it is a
proxy, not an exact conditional independence test: if a true
parent Xc ∈Pa(Xb) \ Pa+(b) is missing from the trusted
set, its effect remains in the residual ˜Xb. Any correlation of
Xa with Xc via another path then inflates HSIC( ˜Xa, ˜Xb)
even though a →b is truly absent—a false penalty. In
practice this is mitigated when E+ captures the important
parents.
(2)
Monotonic/sign
constraints. For
a
constraint
(i, j, S, +) ∈M (“Xj nondecreasing in Xi given XS”),

define a penalty via paired synthetic samples:

�

Ωmono(Q) :=

(i,j,S,σ)∈M

E˜x∼Q

�
max

�
0, −σ · ˆ∂xiEQ[Xj | XS=˜xS, Xi=˜xi]
��
,

(3)

where ˆ∂xi is a finite-difference estimate of the conditional
effect of Xi on Xj given XS. Concretely, for each base
sample ˜x ∼Qbase we construct a twin ˜x′ identical to ˜x
except that ˜x′

i = ˜xi + δ for a small perturbation δ > 0.
Both ˜x and ˜x′ are passed through the correction map, yield-
ing x = fϕ(˜x) and x′ = fϕ(˜x′). A hinge loss penalizes
sign violations: max(0, −σ · (x′

j −xj)). The perturbation
magnitude δ is a hyperparameter (we use δ = 0.5 in all
experiments). Because fϕ is differentiable, gradients flow
from the hinge loss back through both forward passes to ϕ.

Algorithm 1 CausalWrap (post-hoc correction around a
base generator)

Require: data Dn, pretrained base generator Qbase, correc-

tion map parameters ϕ, causal knowledge K, initial λ0,
growth rate ρ, inner steps Tinner
1: Initialize dual variables µc ←0 for each constraint c
2: for outer iterations k = 1, 2, . . . , K do
3:
for inner steps t = 1, . . . , Tinner do
4:
Sample minibatch {x(i)} from Dn and base mini-
batch {˜x(j)} from Qbase
5:
Apply correction: x(j) ←fϕ(˜x(j))
6:
Compute a utility surrogate ˆU(Dn, {x(j)}) (e.g.,
moment matching + identity regularization)
7:
Compute constraint losses on corrected samples:

ˆΩCI, ˆΩmono
8:
Set ALM loss: ˆL = ˆU + �

c µc ˆΩc + λ

2
�
c ˆΩ2

c
9:
Update ϕ by stochastic gradient step on ˆL
10:
end for
11:
Update duals: µc ←µc + λ ˆΩc(Qϕ) for each c
12:
Increase penalty: λ ←ρ λ
13: end for
14: return corrected generator Q ˆϕ := (fˆϕ)#Qbase

4
CAUSALWRAP: A MODEL-AGNOSTIC
POST-HOC CORRECTION WRAPPER

4.1
EMPIRICAL OBJECTIVE

Given data Dn and base synthetic samples ˜x(1:m) ∼Qbase,
we learn a correction map fϕ and optimize an empirical
analogue of (1) on the corrected samples fϕ(˜x):

ˆϕ ∈arg min

ˆU(Dn, Qϕ) + λ ˆΩK(Qϕ; m),
(4)

ϕ

where Qϕ := (fϕ)#Qbase.

4.2
AUGMENTED LAGRANGIAN SCHEDULE
A fixed λ requires manual tuning and can lead to under-
or over-penalization. We adopt an augmented Lagrangian
method (ALM) [Bertsekas, 1999, Lavado et al., 2023] that
adaptively adjusts both λ and introduces dual variables µ
for each constraint group:

L(ϕ, µ, λ) = ˆU(Dn, Qϕ)+

�

µc ˆΩc(Qϕ)+ λ

2
�

ˆΩc(Qϕ)2,

c

c

where c indexes individual constraint terms. The full
procedure—alternating primal gradient steps, dual variable
updates, and penalty increases—is detailed in Algorithm 1;
the empirical objective (4) is minimized in each inner loop.

Implementation details—including the correction map archi-
tecture, HSIC estimation, monotonicity estimation, binary
column handling, and computational overhead—are pro-
vided in Appendix B.

5
THEORY
This section formalizes what the CausalWrap wrapper can
guarantee. All proofs are deferred to Appendix A.
```

[EXTRACTION_LIMITATION: physical PDF page 004: 9 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
5.1
PENALTY-METHOD CONVERGENCE
Define the feasible set F := {Q ∈Q : ΩK(Q) = 0} and
consider the constrained population problem

min

ϕ
U(P, Qϕ)
s.t.
ΩK(Qϕ) = 0.
(5)

Assumption 1 (Basic regularity). (i) The parameter space Φ
is compact. (ii) ϕ �→U(P, Qϕ) and ϕ �→ΩK(Qϕ) are lower
semicontinuous. (iii) There exists at least one feasible pa-
rameter ϕ ∈Φ with ΩK(Qϕ) = 0. (iv) infϕ∈Φ U(P, Qϕ) >
−∞.

Theorem 1 (Penalty convergence). Under Assumption 1, let

ˆϕλ be any minimizer of the penalized population objective
U(P, Qϕ) + λΩK(Qϕ). As λ →∞, every limit point ϕ⋆of
{ˆϕλ} is feasible and solves the constrained problem (5) (i.e.,
achieves minimal U among feasible points).

Remark 1 (ALM convergence rate). Under standard con-
straint qualification (linear independence of active constraint
gradients at a local minimizer), the augmented Lagrangian
method converges at a linear rate in the outer loop, and does
not require λ →∞—a bounded λ suffices once the dual
variables µ track the true Lagrange multipliers [Bertsekas,
1999]. This avoids the ill-conditioning that pure penalty
methods suffer from.
5.2
APPROXIMATE FACTORIZATION IMPLIES
JOINT CLOSENESS
A key use of causal knowledge is to enforce approximate
Markov factorization.

Proposition 1 (Chain-rule total variation (TV) bound for
approximate conditionals). Let P and Q admit factor-
izations with a common topological order π: P(x) =
�d
j=1 Pj(xπ(j) | xπ(<j)) and Q(x) = �d

j=1 Qj(xπ(j) |
xπ(<j)). If for all j,

EXπ(<j)∼P

�
TV(Pj(· | Xπ(<j)), Qj(· | Xπ(<j)))

�
≤εj,

(6)
then TV(P, Q) ≤�d

j=1 εj.

Remark 2 (Design rationale and gap). Theorem 1 guaran-
tees that the causal penalties vanish as λ →∞, and Proposi-
tion 1 guarantees that if each conditional is εj-close then the
joint TV is bounded. However, there is no end-to-end theo-
rem establishing that vanishing HSIC-based penalties imply
that Q’s conditionals match P’s—the residualized HSIC
is a proxy for conditional independence, not an exact test
(see the false-penalty caveat in Section 3). CausalWrap’s
theory therefore provides a design rationale rather than a
closed-form guarantee: the penalties are motivated by the
chain-rule bound, and empirical results validate that they
improve causal fidelity in practice (see Figure 8 in the Sup-
plement).
6
EXPERIMENTS
We evaluate CausalWrap across three tiers of increasing
realism. Unless otherwise noted, experiments use 5 random
seeds and we report seed-averaged means.

6.1
EXPERIMENTAL SETUP

Base generators. We wrap three base generators spanning
GAN/diffusion/VAE families: CTGAN [Xu et al., 2019],
TabDDPM [Kotelnikov et al., 2023], and TVAE [Xu et al.,
2019]. Each base generator is trained using its standard
implementation, and CausalWrap is then fit as a post-hoc
correction module on top of base samples.
Oracle comparator (Tier 1 only). For simulated SCMs
(Tier 1), we include an oracle comparator that directly sam-
ples from the true SCM via ancestral sampling, serving
as a full-knowledge reference distribution. Since the av-
erage treatment effect (ATE) is estimated using a simple
outcome-regression estimator, oracle sampling is not always
the lowest ATE error on nonlinear SCMs due to estimator
misspecification.
Other causal-aware methods. STEAM [Amad et al.,
2025] and C-DGM [Stoian et al., 2024] address different
problem settings (treatment-mechanism losses and domain-
value constraints, respectively) and are not directly compa-
rable; a systematic cross-regime comparison is left to future
work.

Metrics. We evaluate on three axes:

• Conventional: MMD (RBF kernel), column-wise
Jensen–Shannon divergence (JSD), and TSTR accu-
racy (train-on-synthetic, test-on-real).

• Structural: conditional independence pass rate (CI
Pass): the fraction of specified “forbidden” pairs
whose absolute residual correlation falls below 0.08 (a
correlation-threshold heuristic).

• Causal: When ground truth is available (Tiers 1–2),
we report ATE absolute error (|ˆτsyn −τtrue|) and con-
ditional ATE (CATE) precision in estimation of hetero-
geneous effects (PEHE). When ground truth is unavail-
able (Tier 3), we report an ATE agreement score com-
paring effect estimates on synthetic vs. real data across
an estimator ensemble (OR, IPW, AIPW, TMLE).
6.2
TIER 1: SIMULATED SCMS
Setup. We generate data from three SCM families with
known ground-truth interventional distributions:

• Linear-Gaussian (LG): d = 10 variables, random
DAG with expected degree 2, linear mechanisms with
additive Gaussian noise.

• Nonlinear-Additive (NLA): Same graph structure,
nonlinear additive mechanisms using tanh(·) and a
small quadratic term, with additive Gaussian noise.

• Mixed-Type (MT): d = 10 variables with mixed con-
tinuous and binary columns (5 continuous, 5 binary);
continuous mechanisms are nonlinear additive and bi-
nary mechanisms use a logistic link with Bernoulli
noise.

For each SCM we sample n = 5,000 training records and
generate m = 5,000 synthetic records. We set the outcome
```

[EXTRACTION_LIMITATION: physical PDF page 005: 7 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Table 1: Tier 1: CausalWrap improvement (∆%) in ATE error
across 3 SCM types (5 seeds). Green = CW reduces error; red =
CW increases error. Gap closed reports the fraction of the oracle
gap closed by CW: (ebase −eCW)/(ebase −eoracle), shown as
“–” when eoracle ≥ebase or when the oracle headroom (ebase −

eoracle)/ebase is < 5% (unstable ratio). Overall is the unweighted
average across the 3 SCM types. Best partial-knowledge result
underlined.

Generator
LG
NLA
MT
Overall

CTGAN
0.832
0.090
0.070
0.331
∆CW
−9.1%
+11.6%
+23.3%
−4.9%

Gap closed
+29.1%
–
−42.3%
+23.0%

TabDDPM
0.644
0.180
0.042
0.289
∆CW
−1.7%
+4.6%
−4.8%
−0.6%

Gap closed
+15.4%
–
+19.0%
+5.6%

TVAE
0.766
0.130
0.039
0.312
∆CW
−6.3%
+0.1%
−2.6%
−5.3%
Gap closed
+25.0%
–
+13.5%
+32.0%

Oracle (true SCM)
0.572
0.177
0.032
0.260

to the sink node Y = xd and choose treatment T as the
earliest ancestor of Y (ensuring a directed causal path).
Ground-truth ATE is computed by Monte Carlo ancestral
sampling under interventions do(T=1) and do(T=0) (100k
samples each). Causal knowledge K is created by revealing
50% of the true edges in E+, adding forbidden edges from
E0 (all non-edges involving root nodes), and including 2
monotonicity constraints from M.
Results. Table 1 summarizes the results (full conven-
tional metrics in Table 2, Appendix D.1). CW consistently
improves distributional metrics (MMD/JSD). Its impact
on ATE error is modest and mixed: CW improves CT-
GAN/TVAE on average but is close to neutral for TabD-
DPM, with SCM-dependent regressions on nonlinear set-
tings. This reflects a trade-off: enforcing causal constraints
helps when the base generator violates them but can intro-
duce estimator-facing shifts in harder regimes. On NLA, the
linear outcome-regression estimator can be biased even un-
der oracle sampling, muting CW gains. On MT, results are
generator-dependent (−4.8% for TabDDPM but +23.3%
for CTGAN), suggesting binary columns pose additional
challenges. Tier 1 effects are modest; we next evaluate richer
semi-synthetic benchmarks.

6.3
TIER 2: SEMI-SYNTHETIC CAUSAL
BENCHMARKS

Setup. We use two standard causal inference benchmarks:

• IHDP (Infant Health and Development Program):
747 records, 25 covariates, binary treatment, continu-
ous outcome. We use the widely used semi-synthetic
IHDP replications [Hill, 2011] packaged with CEVAE
[Louizos et al., 2017] and evaluate 10 replications due
to computational cost. Ground-truth potential outcome
means (m0, m1) are provided, so the individual treat-

ment effect (ITE) is m1 −m0 and ATE is its mean.

• ACIC-style suite: A lightweight semi-synthetic bench-
mark inspired by ACIC [Dorie et al., 2019] dimensions
(n = 4,800, d = 58, binary treatment, continuous out-
come). We evaluate 10 data-generating process (DGP)
settings that vary baseline outcome complexity (linear
vs. nonlinear) and treatment effect structure (homoge-
neous vs. heterogeneous), with known ground-truth
ITE τ(X) by construction.

Causal knowledge. For IHDP, we use a small set of illus-
trative constraints in the benchmark feature space: trusted
edges into treatment/outcome (x1 →treatment, x2 →out-
come), forbidden edges from treatment to selected covari-
ates (treatment→x1, treatment→x3), and one monotonic
constraint (x2 positively affects outcome). For the ACIC-
style suite, we mark a small subset of covariates as trusted
parents of treatment (e.g., x1, . . . , x5 →treatment) and
include a small number of illustrative forbidden edges.

Protocol. For each benchmark setting, we train each genera-
tor on the real training data, generate nsyn = nreal synthetic
records, then estimate ATE and CATE on the synthetic data
using outcome regression. We compare estimated effects
to ground-truth. Unless otherwise noted we use 5 random
seeds; due to computational cost, ACIC results use 2 seeds
and a smaller training budget (50 iterations) for the base
generators.

Results. CausalWrap provides its strongest improvements
on semi-synthetic benchmarks (Figures 4 and 5). Across
IHDP and ACIC settings, the wrapper often reduces ATE
error relative to the base generator while largely preserving
conventional utility, though gains are not uniform across all
bases and settings. For example, on IHDP CW improves
CTGAN and TabDDPM mean ATE error (about −7% and
−57%, respectively) while increasing TVAE error; on ACIC
it substantially improves TVAE (about −63%) and also im-
proves CTGAN and TabDDPM (about −19% and −12%).
These patterns are consistent with the intuition behind Propo-
sition 1: when confounding structure is richer, enforcing
causal constraints can provide more leverage than on simple
simulated SCMs.

6.4
TIER 3: REAL-WORLD ICU COHORT
Setup. We extract an adult ICU cohort from MIMIC-IV
[Johnson et al., 2023], retaining the first ICU stay per sub-
ject and restricting to adults (age≥18). We define a 24-
hour baseline window from ICU admission. The result-
ing cohort (n = 2,000) contains demographics (age, sex,
race/ethnicity), two binary treatment indicators (any vaso-
pressor administration and mechanical ventilation within the
first 24 hours), three baseline laboratory values (lactate, crea-
tinine, white blood cell count (WBC)—first measurement in
the window, median-imputed when missing), and outcome
(28-day mortality). The cohort has 29% vasopressor-treated
patients and 13% mortality.
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
IHDP: ATE Error across Replications

10
2

ATE Error (log scale)

10
1

10
0

10
1

CTGAN

TabDDPM

TVAE

CTGAN+CW

TabDDPM+CW

TVAE+CW

Method

(a) IHDP: ATE absolute error

IHDP: PEHE across Replications

10
2

PEHE (log scale)

10
1

10
0

CTGAN

TabDDPM

TVAE

CTGAN+CW

TabDDPM+CW

TVAE+CW

Method

(b) IHDP: CATE PEHE

Figure 4: Tier 2: IHDP benchmark (10 replications, 5 seeds; log-scale violin plots). CW reduces mean ATE error for CTGAN and
TabDDPM but can increase error for TVAE, and may increase tail variance on some replications.

ACIC: Base vs CausalWrap ATE Error by Setting

TabDDPM

CTGAN

0.8

0.9

0.7

TabDDPM+CW ATE error

CTGAN+CW ATE error

0.8

0.6

0.5

0.7

0.4

0.6

0.3

0.2

0.5

0.1

0.4

TVAE

0.50

0.45

0.40

TVAE+CW ATE error

0.35

0.30

0.25

0.20

0.15

0.10

0.2
0.4
0.6
0.8
TabDDPM ATE error

0.4
0.5
0.6
0.7
0.8
0.9
CTGAN ATE error

0.1
0.2
0.3
0.4
0.5
TVAE ATE error

Figure 5: Tier 2: ACIC-style ATE error across 10 DGP settings (2 seeds). CW improves all three bases on most settings (largest gains
for TVAE), illustrating base-model sensitivity of post-hoc correction.

Causal knowledge. We encode a conservative, clinician-
plausible subset of structural knowledge for the 24-hour
ICU baseline snapshot (Figure 6). We treat early lactate
and creatinine as severity proxies that influence both va-
sopressor initiation and subsequent mortality risk, and in-
clude demographics (age, sex) as stable drivers of treat-
ment propensity. Concretely, E+ contains trusted edges
from baseline covariates to vasopressor treatment and from
{age, sex, ventilation, vasopressors, lactate, creatinine}
to
28-day mortality, and M imposes monotonic constraints
that increasing lactate and creatinine should not decrease
mortality risk. We additionally include temporal forbidden
edges E0 encoding biological and temporal impossibilities:
treatment cannot cause pre-treatment demographics, and
the outcome cannot retroactively cause baseline-window
measurements.
Evaluation. Since ground-truth treatment effects are un-
known, we evaluate agreement of causal conclusions be-
tween real and synthetic data. We compute a reference
ATE vector {ˆτ (real)

l
}L

l=1 on the real cohort using an esti-
mator ensemble of L = 4 estimators (outcome regression,
IPW, AIPW, TMLE) for the vasopressor treatment indicator,
compute the analogous vector on synthetic data, and report
1 −1
L

�L
l=1 |ˆτ (syn)

l
−ˆτ (real)

��1
L

l |ˆτ (real)

�
(clipped to
[0, 1]). The estimator ensemble reduces sensitivity to any sin-
gle misspecified estimator. Reproducing Tier 3 requires cre-

l
|

�

l
|

Age
Sex
Vent
Lac
Cre
WBC

+
+

Vaso
Mort

Figure 6: Tier 3 ICU causal knowledge K. Green solid: trusted
edges E+ (demographics, labs, and ventilation cause vasopressor
use; treatment and baseline variables cause mortality). + on an ar-
row: monotonic constraint in M (lactate↑, creatinine↑⇒mortality
risk↑). Red dashed: forbidden directions E0 (temporal/biological
impossibilities).

dentialed access to MIMIC-IV via PhysioNet [Goldberger
et al., 2000]; the cohort extraction and evaluation pipeline
will be released with our code upon acceptance.
Results. Figure 7 reports Tier 3 results. CausalWrap lifts
ATE agreement for the two generators whose baselines pro-
duce zero or near-zero agreement: TabDDPM (0.00 →0.38,
the largest absolute gain) and TVAE (0.15 →0.28). For CT-
GAN, whose uncorrected samples already achieve moderate
agreement (0.56), the wrapper’s additional constraints do
not improve—and slightly reduce—causal fidelity. On dis-
tributional metrics, CW substantially tightens CTGAN’s
MMD (−64%) while leaving TSTR essentially unchanged,
but for TabDDPM the correction widens the distributional
gap (MMD +61%, TSTR −28%), consistent with the Tier 1–
2 finding that post-hoc correction faces a steeper fidelity–
```

[EXTRACTION_LIMITATION: physical PDF page 007: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 007: 5 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
CTGAN
CTGAN+CW
TVAE
TVAE+CW
TabDDPM
TabDDPM+CW

ATE Agreement

0.2
0.4
0.6
0.8
1.0

TSTR

1/(1+MMD)

Figure 7: Tier 3: ICU cohort (MIMIC-IV). Radar plot of seed-
averaged metrics (TSTR, ATE agreement, and 1/(1 + MMD))
for each base generator and its CausalWrap variant. All axes are
scaled so larger is better.

constraint trade-off when the base generator poorly matches
the joint distribution. TVAE shows a non-trivial MMD in-
crease (+40%) alongside its ATE gain. Overall, CW’s bene-
fit is strongest when the base generator clearly violates the
causal structure in K; when the base already approximately
respects the encoded constraints, the optimization budget
spent on E0 and M penalties yields diminishing returns.
6.5
ABLATION STUDIES
We ablate key design choices using the Linear-Gaussian
SCM with TabDDPM as the base generator.

Constraint type ablation. We compare using only CI con-
straints (α > 0, β = 0), only monotonicity (β > 0, α = 0),
and both combined (Figure 9a, Supplement). The constraint
types contribute differently: monotonicity constraints pro-
vide the strongest signal in this setting, while CI constraints
can be weaker and may introduce trade-offs when combined.

Knowledge fraction. We vary the fraction of correct edges
revealed in E+ from 0% to 100% (Figure 9b, Supplement).
ATE error exhibits a non-monotonic pattern, suggesting that
over-constraining the generator can be counterproductive
when constraints conflict or over-regularize.
Robustness to wrong edges. We corrupt E+ by replac-
ing a fraction of edges with incorrect ones (Figure 10a,
Appendix D.4). ATE error remains stable under moderate
corruption (≤30% wrong edges) without catastrophic degra-
dation.
ALM vs. fixed penalty. The ALM schedule outperforms
fixed-λ variants (Figure 10b, Appendix D.4), suggesting that
adaptive dual updates reduce sensitivity to penalty tuning.
Forbidden-edge ablation (E0). Adding temporal forbid-
den edges to K improves ATE agreement for TabDDPM but
weakens gains for CTGAN and TVAE, likely due to con-
straint budget dilution: HSIC penalties for edges the base
generator already approximately satisfies consume optimiza-
tion capacity without useful gradient signal. Full results are
in Table 3 (Supplement).

7
DISCUSSION AND LIMITATIONS

We summarize the main takeaways and acknowledge current
limitations.

Theoretical
contributions
and
limitations
thereof.
CausalWrap provides a principled framework for injecting
partial causal knowledge into black-box generators. The-
orem 1 guarantees penalty convergence and Proposition 1
relates approximate conditional matching to joint TV con-
trol. As discussed in Remark 2, these two results do not
compose into a single end-to-end guarantee because residu-
alized HSIC is a proxy for conditional independence, not an
exact test. The theory therefore serves as a design rationale—
motivating the penalty structure—rather than a closed-form
bound on TV(P, Q).
Key empirical findings. Three patterns emerge. (1) CW’s
benefit scales with confounding complexity: gains are mod-
est on simple simulated SCMs but larger on semi-synthetic
benchmarks with richer confounding, consistent with Propo-
sition 1. (2) Constraint types contribute distinctly: mono-
tonicity constraints are often the most effective single type;
CI constraints can be weaker and may introduce trade-offs
when combined, suggesting practitioners should prioritize
mechanism-level constraints when available. (3) Knowledge
quality matters non-monotonically: over-constraining can
hurt, wrong-edge corruption shows moderate robustness,
and the forbidden-edge ablation (Table 3, Supplement) con-
firms that redundant E0 constraints can dilute the optimiza-
tion budget. CW is best deployed with a conservative subset
of high-confidence, actively violated constraints.
Limitations. CW can only enforce differentiable penalty
functionals; hard combinatorial constraints are not sup-
ported. Over-specification can dilute the optimization bud-
get (as shown by the knowledge-fraction and E0 ablations).
The residualized HSIC penalties are proxies for CI with lim-
ited statistical power under edge-model misspecification—a
likely contributor to weaker CI-only results. As a post-hoc
surrogate-utility correction, CW may not preserve higher-
order interactions beyond the explicitly enforced constraints.
Finally, Tier 3 relies on restricted-access MIMIC-IV data,
limiting reproducibility.

Future directions. Natural extensions include longitudinal
data (temporal partial orders as forbidden edges), Bayesian
graph posterior sampling to weight constraints by posterior
probability, and adaptive constraint selection to identify
which penalties provide the most gradient signal for a given
base generator.

8
CONCLUSION
CausalWrap provides a model-agnostic framework for in-
jecting partial causal knowledge into black-box tabular gen-
erators via a lightweight post-hoc correction map. Across
simulated SCMs, semi-synthetic benchmarks, and a real-
world ICU cohort, CW improves causal fidelity—most
strongly when the base generator clearly violates the en-
coded structure—while largely preserving conventional util-
ity, with the strongest gains when constraints target actively
violated causal relationships.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
References

Alejandro Almodóvar, Adrián Javaloy, Juan Parras, Santiago

Zazo, and Isabel Valera. DeCaFlow: A deconfounding
causal generative model, 2025. arXiv:2503.15114.

Harry Amad, Zhaozhi Qian, Dennis Frauen, Julianna

Piskorz, Stefan Feuerriegel, and Mihaela van der Schaar.
Improving the generation and evaluation of synthetic
data for downstream medical causal inference, 2025.
arXiv:2510.18768.

Dimitri P. Bertsekas. Nonlinear Programming. Athena

Scientific, 2nd edition, 1999. ISBN 9781886529052.

Vadim Borisov, Kathrin Sessler, Tobias Leemann, Martin

Pawelczyk, and Gjergji Kasneci. Language models are
realistic tabular data generators, 2023. ICLR 2023.

Patrick
Chao,
Patrick
Blöbaum,
Sapan
Patel,
and
Shiva Prasad Kasiviswanathan. Modeling causal mecha-
nisms with diffusion models for interventional and coun-
terfactual queries, 2023. arXiv:2302.00860.

David Maxwell Chickering. Optimal structure identifica-

tion with greedy search. Journal of Machine Learning
Research, 3:507–554, 2002.

Edward Choi, Siddharth Biswal, Bradley Malin, Jon Duke,

Walter F. Stewart, and Jimeng Sun. Generating multi-
label discrete patient records using generative adversarial
networks. In Machine Learning for Healthcare (PMLR),
volume 68, 2017.

Vincent Dorie, Jennifer Hill, Uri Shalit, Marc Scott, and

Dan Cervone. Automated versus do-it-yourself methods
for causal inference: Lessons learned from a data analysis
competition. Statistical Science, 34(1):43–68, 2019.

Ary L. Goldberger, Luis A. N. Amaral, Leon Glass, Jef-

frey M. Hausdorff, Plamen Ch. Ivanov, Roger G. Mark,
Joseph E. Mietus, George B. Moody, Chung-Kang Peng,
and H. Eugene Stanley. PhysioBank, PhysioToolkit, and
PhysioNet: Components of a new research resource for
complex physiologic signals. Circulation, 101(23):e215–
e220, 2000.

Arthur Gretton, Olivier Bousquet, Alex Smola, and Bern-

hard Schölkopf. Measuring statistical dependence with
Hilbert-Schmidt norms. Algorithmic Learning Theory,
2005.

Jennifer L. Hill.
Bayesian nonparametric modeling for
causal inference. Journal of Computational and Graphi-
cal Statistics, 20(1):217–240, 2011.

Jonathan Ho, Ajay Jain, and Pieter Abbeel.
Denoising
diffusion probabilistic models. In NeurIPS, 2020.

Frederik Hoppe, Astrid Franz, Lars Kleinemeier, and Udo

Göbel. Generating synthetic relational tabular data via
structural causal models, 2025. arXiv:2507.03528.

Xiangjian Jiang, Nikola Simidjievski, and Mateja Jamnik.

TabStruct: Measuring structural fidelity of tabular data,
2025. arXiv:2509.11950.

Alistair E. W. Johnson, Lucas Bulgarelli, Lu Shen, Alvin

Gayles, Ayad Shammout, Steven Horng, Tom J. Pol-
lard, Sicheng Hao, Benjamin Moody, Brian Gow, Li-
wei H. Lehman, Leo A. Celi, and Roger G. Mark.
MIMIC-IV, a freely accessible electronic health record
dataset. Scientific Data, 10(1):1, 2023. doi: 10.1038/
s41597-022-01899-x.

Murat Kocaoglu, Christopher Snyder, Alex Dimakis, and

Sriram Vishwanath. CausalGAN: Learning causal im-
plicit generative models with adversarial training. In
ICLR, 2018.

James Kotary and Ferdinando Fioretto.
Learning con-
strained optimization with deep augmented lagrangian
methods, 2024. arXiv:2403.03454.

Akim Kotelnikov, Dmitry Baranchuk, Ivan Rubachev, and

Artem Babenko. TabDDPM: Modelling tabular data with
diffusion models. In ICML, 2023.

Matt J. Kusner, Joshua Loftus, Chris Russell, and Ricardo

Silva. Counterfactual fairness. In NeurIPS, 2017.

Diogo
Lavado,
Cláudia
Soares,
and
Alessandra
Micheletti.
Achieving constraints in neural net-
works: A stochastic augmented lagrangian approach,
2023. arXiv:2310.16647.

Zhuohui J Liang, Zhuohang Li, Nicholas J Jackson, Yanink

Caro-Vega, Ronaldo I Moreira, Fabio Paredes, Jor-
dany Bernadin, Diana Varela, Carina Cesar, Alessandro
Blasimme, et al. Generating synthetic multi-national lon-
gitudinal cohorts for clinically grounded HIV research.
medRxiv, 2025. Preprint.

David Lopez-Paz and Maxime Oquab. Revisiting classi-

fier two-sample tests. arXiv preprint arXiv:1610.06545,
2016.

Christos Louizos, Uri Shalit, Joris M. Mooij, David Sontag,

Richard Zemel, and Max Welling. Causal effect inference
with deep latent-variable models. In NeurIPS, 2017.

Nitish Nagesh, Salar Shakibhamedan, Mahdi Bagheri, Ziyu

Wang, Nima TaheriNejad, Axel Jantsch, and Amir M.
Rahmani. Fairtabgen: High-fidelity and fair synthetic
health data generation from limited samples, 2025.

Noseong Park, Mohammadreza Mohammadi, Kshitij Gorde,

Sushil Jajodia, Hongkyu Park, and Youngmin Kim. Data
synthesis based on generative adversarial networks. In
VLDB, volume 11, pages 1071–1083, 2018.
```

## PDF Page 010

```text
Judea Pearl. Causality: Models, Reasoning, and Inference.

Cambridge University Press, 2nd edition, 2009. doi: 10.
1017/CBO9780511803161.

Jonas Peters, Dominik Janzing, and Bernhard Schölkopf.

Elements of Causal Inference: Foundations and Learning
Algorithms. MIT Press, 2017. ISBN 9780262344296.

Ruxue Shi, Yili Wang, Mengnan Du, Xu Shen, Yi Chang,

and Xin Wang. A comprehensive survey of synthetic
tabular data generation, 2025.

Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma,

Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-
based generative modeling through stochastic differential
equations. In ICLR, 2021.

Peter Spirtes, Clark Glymour, and Richard Scheines. Cau-

sation, Prediction, and Search. MIT Press, 2nd edition,
2000.

Mihaela C. Stoian, Salijona Dyrmishi, Maxime Cordy,

Thomas Lukasiewicz, and Eleonora Giunchiglia. How
realistic is your synthetic data? constraining deep genera-
tive models for tabular data. In ICLR, 2024.

Gábor J. Székely, Maria L. Rizzo, and Nail K. Bakirov. Mea-

suring and testing dependence by correlation of distances.
The Annals of Statistics, 35(6):2769–2794, 2007.

Ruibo Tu, Zineb Senane, Lele Cao, Cheng Zhang, Hedvig

Kjellström, and Gustav Eje Henter. Causality for tabular
data synthesis: A high-order structure causal benchmark
framework, 2024.

Jason Walonoski, Mark Kramer, Josh Nichols, Andrew

Quina, Christopher Moesel, Daniel Hall, Colin Duffett,
Keith Dube, Thomas Gallagher, and Scott McLachlan.
Synthea: An approach, method, and software mechanism
for generating synthetic patients and the synthetic elec-
tronic health care record. Journal of the American Medi-
cal Informatics Association, 25(3):230–238, 2018.

Bingyang Wen, Luis Oliveros Colon, K. P. Subbalakshmi,

and R. Chandramouli. Causal-tgan: Generating tabular
data using causal generative adversarial networks, 2021.

Lei Xu, Maria Skoularidou, Alfredo Cuesta-Infante, and

Kalyan Veeramachaneni. Modeling tabular data using
conditional GAN, 2019. NeurIPS 2019.

Chao Yan, Ziqi Zhang, Steve Nyemba, and Zhuohang Li.

Generating synthetic electronic health record data using
generative adversarial networks: Tutorial. JMIR AI, 3:
e52615, 2024. doi: 10.2196/52615.

Yibo Yang and Paris Perdikaris. Physics-informed deep

generative models, 2018.

Kun Zhang, Jonas Peters, Dominik Janzing, and Bernhard

Schölkopf. Kernel-based conditional independence test
and application in causal discovery. In UAI, pages 804–
813, 2011.

Ziqi Zhang, Chao Yan, Diego A. Mesa, Jimeng Sun, and

Bradley A. Malin. Ensuring electronic medical record
simulation through better training, modeling, and evalua-
tion. Journal of the American Medical Informatics Asso-
ciation, 27(1):99–108, 2020. doi: 10.1093/jamia/ocz161.

Zilong Zhao, Aditya Kunar, Robert Birke, and Lydia Y.

Chen. CTAB-GAN+: Enhancing tabular data synthesis,
2022.

Xun Zheng, Bryon Aragam, Pradeep Ravikumar, and Eric P.

Xing. DAGs with NO TEARS: Continuous optimization
for structure learning. In NeurIPS, 2018.
```

## PDF Page 011

```text
CausalWrap: Model-Agnostic Causal Constraint Wrappers

for Tabular Synthetic Data

(Supplementary Material)

Amir Asiaee1
Zhuohui J. Liang1
Chao Yan2

1Department of Biostatistics, Vanderbilt University Medical Center, Nashville, TN, USA
2Department of Biomedical Informatics, Vanderbilt University Medical Center, Nashville, TN, USA
{amir.asiaeetaheri, zhuohui.liang.1, chao.yan.1}@vumc.org

A
PROOFS

Proof of Theorem 1. Let ϕf be a feasible parameter. For any λ > 0,

U(P, Qˆϕλ)
+
λΩK(Q ˆϕλ)
≤
U(P, Qϕf )
+
λΩK(Qϕf )
=
U(P, Qϕf ).

Since U(P, Qˆϕλ) ≥infϕ U(P, Qϕ) > −∞, we obtain λΩK(Q ˆϕλ) ≤U(P, Qϕf ) −infϕ∈Φ U(P, Qϕ) =: B < ∞, so
ΩK(Q ˆϕλ) ≤B/λ →0 as λ →∞.

By compactness of Φ, take a convergent subsequence ˆϕλk
→
ϕ⋆. Lower semicontinuity gives ΩK(Qϕ⋆)
≤
lim infk ΩK(Q ˆϕλk ) = 0, so ϕ⋆is feasible.

To show optimality among feasible points, fix any feasible ϕ. From optimality of ˆϕλ, U(P, Qˆϕλ) ≤U(P, Qˆϕλ) +
λΩK(Q ˆϕλ) ≤U(P, Qϕ). Taking lim inf along the subsequence and using lower semicontinuity yields U(P, Qϕ⋆) ≤
U(P, Qϕ) for all feasible ϕ, proving ϕ⋆solves (5).

Proof of Proposition 1. We construct a coupling between P and Q via sequential sampling. Define intermediate distributions
Rk for k = 0, . . . , d where R0 = P, Rd = Q, and Rk uses P’s conditionals for variables π(1), . . . , π(d −k) and Q’s
conditionals for π(d −k + 1), . . . , π(d).

For each consecutive pair (Rk−1, Rk), these differ only in the conditional for variable π(d −k + 1). Construct a maximal
coupling at step π(d −k + 1): conditional on the history Xπ(<d−k+1) (which is identically distributed under both Rk−1
and Rk when conditioned on identical past draws), the probability of a mismatch at this step equals TV(Pπ(d−k+1)(· |
Xπ(<d−k+1)), Qπ(d−k+1)(· | Xπ(<d−k+1))).
Taking expectations over the history and summing over all d steps: TV(P, Q) ≤TV(R0, R1) + · · · + TV(Rd−1, Rd) ≤
�d
j=1 εj. This uses the triangle inequality for TV and the fact that each intermediate TV is bounded by εj via the conditional
coupling.

B
IMPLEMENTATION DETAILS
Correction map and utility surrogate. We implement fϕ as a small residual MLP initialized near the identity map. We
use a lightweight surrogate utility consisting of moment matching (means and covariances between corrected synthetic and
real minibatches) plus an identity regularizer ∥fϕ(˜x) −˜x∥2

2 to prevent over-correction; this regularizer is set stronger for
TabDDPM than for CTGAN/TVAE in our experiments.
Dependence estimation. We use the biased HSIC estimator with a Gaussian RBF kernel whose bandwidth is set by the
median heuristic [Gretton et al., 2005]. In our implementation, we (i) fit edge models ˆmj on real data using trusted parents
E+, (ii) compute residuals ˜Xj on corrected samples, and (iii) apply HSIC to residual pairs specified by E0 (subsampling
pairs for efficiency).
Monotonicity estimation. We estimate monotonicity using paired synthetic samples: we perturb a specified feature by a
small δ and apply a hinge penalty to sign violations in the corresponding output change.
```

[EXTRACTION_LIMITATION: physical PDF page 011: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
Binary columns. For columns detected as binary {0, 1}, we clamp values to [0, 1] when computing constraint penalties
during training. At sampling time, we interpret corrected values as Bernoulli probabilities (with a simple marginal mean-shift
calibration) and sample binary values; if a column is already binary and close to the target marginal, we leave it unchanged
to avoid injecting additional Monte Carlo noise.
Computational overhead. The constraint penalties add O(m · |C| · dS) computation per minibatch for CI constraints
(where dS is the maximum conditioning set size) and O(m · |M|) for monotonicity. In our settings, the additional overhead
is typically modest relative to base training.
Hyperparameters. Unless otherwise noted, we use the following ALM schedule across all experiments: initial penalty
λ0 = 1.0, growth rate ρ = 1.5, Adam optimizer with learning rate 5 × 10−2. The number of outer iterations is Kouter = 20
for Tier 1 and ablations, Kouter = 10 for Tiers 2–3. Inner steps per outer iteration match the base generator’s training budget
(typically 100–500 steps depending on the generator and dataset size). Monotonicity perturbation magnitude is δ = 0.5
throughout.

C
THEORY CONNECTION DIAGRAM

ΩK(Qϕ) →0

TV(P, Q)

heuristic
formal

Pj(· | Paj)
≈Qj(· | Paj)

U minimized

≤�

j εj
(Prop 1)

(Thm 1)

Figure 8: Connecting the theoretical guarantees. Theorem 1 ensures penalties vanish; Proposition 1 converts conditional closeness to joint
TV control. The intermediate step (dashed red) is a design motivation: residualized HSIC penalties are a proxy for conditional matching,
not a formal equivalence.

D
ADDITIONAL EXPERIMENTAL RESULTS

D.1
TIER 1: FULL LG CONVENTIONAL METRICS

Table 2: Tier 1: CausalWrap on the LG SCM (d = 10, n = 5,000, 5 seeds). Each pair shows base →+CW. ∆% row: green =
improvement, red = degradation. Underline marks the largest ATE error reduction among wrapped bases.

Conventional
Causal

Generator
MMD↓
JSD↓
TSTR↑
ATE err↓
CI Pass↑

CTGAN
0.023
0.052
0.744
0.832
0.669
∆CW
−72.7%
−31.7%
+1.0%
−9.1%
+4.7%

TabDDPM
0.011
0.020
0.763
0.644
0.486
∆CW
−39.2%
−7.6%
+0.3%
−1.7%
+34.1%

TVAE
0.011
0.056
0.761
0.766
0.916
∆CW
−24.5%
−36.4%
−0.8%
−6.3%
−13.3%

Oracle (true SCM)
0.003
0.007
0.769
0.572
0.947

D.2
FORBIDDEN-EDGE ABLATION
Table 3 compares CausalWrap on the ICU cohort under two knowledge configurations: E0 = ∅(only trusted edges and
monotonicity) versus the full K with temporal forbidden edges. Adding E0 improves TabDDPM’s ATE agreement gain
(+0.38 vs. +0.24) but weakens the gains for CTGAN (which flips from +0.19 to −0.09) and TVAE (+0.31 →+0.13).
The likely mechanism is constraint budget dilution: enforcing edge removal on a frozen model requires more correction
to the base residual than correcting ATE bias, and HSIC penalties for forbidden edges that the base generator already
approximately satisfies consume optimization capacity without providing useful gradient signal, leaving less room for the
beneficial monotonicity and moment-matching terms.
Table 3: Forbidden-edge ablation on the ICU cohort (5 seeds). ∆CW reports the change from base to +CW within each knowledge
configuration. E0=∅: trusted edges and monotonicity only. Full K: adds 7 temporal forbidden edges.

E0 = ∅
Full K (with E0)

Base
∆MMD ∆TSTR ∆ATE ∆MMD ∆TSTR ∆ATE

CTGAN
−69%
+0.1%
+.19
−64%
−1.5%
−.09
TabDDPM
+72%
−17%
+.24
+61%
−28%
+.38
TVAE
−6%
−0.4%
+.31
+40%
−0.6%
+.13

D.3
CONSTRAINT-TYPE AND KNOWLEDGE-FRACTION ABLATIONS

D.4
ADDITIONAL ABLATION STUDIES
```

[EXTRACTION_LIMITATION: physical PDF page 012: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

|  | Conventional |  | Causal |  |
| --- | --- | --- | --- | --- |
| Generator | MMD↓ JSD↓ | TSTR↑ | ATE err↓ | CI Pass↑ |
| CTGAN | 0.023 0.052 | 0.744 | 0.832 | 0.669 |
| ∆CW | −72.7% −31.7% | +1.0% | −9.1% | +4.7% |
| TabDDPM | 0.011 0.020 | 0.763 | 0.644 | 0.486 |
| ∆CW | −39.2% −7.6% | +0.3% | −1.7% | +34.1% |
| TVAE | 0.011 0.056 | 0.761 | 0.766 | 0.916 |
| ∆CW | −24.5% −36.4% | −0.8% | −6.3% | −13.3% |
| Oracle (true SCM) | 0.003 0.007 | 0.769 | 0.572 | 0.947 |

### Detected grid for Table 3

|  | E0 = ∅ |  | Full K (with E0) |  |
| --- | --- | --- | --- | --- |
| Base | ∆MMD ∆TSTR | ∆ATE | ∆MMD ∆TSTR | ∆ATE |
| CTGAN | −69% +0.1% | +.19 | −64% −1.5% | −.09 |
| TabDDPM | +72% −17% | +.24 | +61% −28% | +.38 |
| TVAE | −6% −0.4% | +.31 | +40% −0.6% | +.13 |

## PDF Page 013

```text
Ablation: Knowledge Fraction

0.09

0.08

Ablation: Constraint Types

0.07

0.10

0.06

0.08

ATE Error

0.05

ATE Error

0.06

0.04

0.04

0.03

0.02

0.02

0.00

CI only

Mono only

CI+Mono

0.01

0.0
0.2
0.4
0.6
0.8
1.0
Known Edge Fraction

Constraint Combo

(a) Constraint type ablation

(b) Knowledge fraction

Figure 9: Ablation studies on the Linear-Gaussian SCM with TabDDPM base.

Ablation: Wrong Edges Robustness

0.10

Ablation: ALM vs Fixed Penalty

0.12

0.08

ATE Error

0.10

0.06

ATE Error

0.08

0.06

0.04

0.04

0.02

0.02

0.00

ALM

fixed_0.01

fixed_0.1

fixed_1

fixed_10

fixed_100

0.0
0.1
0.2
0.3
0.4
0.5
Wrong Edge Fraction

Penalty Method

(a) Robustness to wrong edges

(b) ALM vs. fixed λ

Figure 10: Additional ablation studies on the Linear-Gaussian SCM with TabDDPM base.
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]
