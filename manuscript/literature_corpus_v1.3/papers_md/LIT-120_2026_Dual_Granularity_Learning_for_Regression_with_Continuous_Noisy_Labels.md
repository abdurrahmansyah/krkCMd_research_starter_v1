---
paper_id: "LIT-120"
original_filename: "2026 Dual-Granularity Learning for Regression with Continuous Noisy Labels.pdf"
original_relative_path: "papers/2026 Dual-Granularity Learning for Regression with Continuous Noisy Labels.pdf"
original_pdf_sha256: "6e88aa5b3654fda914d7edcc41c5e93056086ac5c997f746e94d2b5c9241eaff"
title: "Dual-Granularity Learning for Regression with Continuous Noisy Labels"
authors: "Hui Guo; Boyu Wang; Grace Y. Yi"
year: 2026
journal_or_conference: "arXiv preprint"
doi: null
pdf_page_count: 39
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Dual-Granularity Learning for Regression with

Continuous Noisy Labels

Hui Guo1
Boyu Wang1,3
Grace Y. Yi1,2,3,∗

1Department of Computer Science, University of Western Ontario
2Department of Statistical and Actuarial Sciences, University of Western Ontario
3Vector Institute
hguo288@uwo.ca
bwang@csd.uwo.ca
gyi5@uwo.ca

arXiv:2611.10550v1  [cs.LG]  7 Nov 2026

∗Corresponding author

Abstract

Learning with noisy labels has been extensively studied for classification, yet its
regression counterpart remains relatively underexplored. Unlike classification,
regression involves continuous-valued targets where label noise exhibits heteroge-
neous magnitudes across instances, which poses conflicting requirements on the
model: correcting small-to-moderate deviations requires sensitivity to label values
for instance-level refinement, whereas large deviations caused by corrupted or outly-
ing annotations render exact label values unreliable, necessitating reduced reliance
on exact labels and instead leveraging ordinal structure among samples. These
requirements call for methods that capture both global structure and sample-specific
deviations in a unified manner. To this end, we propose GRAIN, a dual-granularity
framework for robust noisy regression. At the fine-grained level, we derive an
explicit residual learning mechanism from a robust loss formulation, introduc-
ing instance-specific auxiliary variables to decouple label noise from predictive
signals. At the coarse-grained level, we introduce a binning-based contrastive
regularization that enforces an order-preserving feature structure aligned with label
proximity, addressing noise beyond the capacity of local residual refinement. The
two levels are coupled via a histogram-based bridging mechanism that enables
bidirectional information flow: coarse-grained structural guidance establishes a
well-ordered feature space that anchors residual learning, while fine-grained resid-
ual refinement corrects instance-level deviations that structural regularization alone
cannot resolve. Experimental results show that GRAIN consistently improves
robustness and generalization under diverse noise conditions. Code is available at
https://github.com/hguo1728/GRAIN.

1
Introduction

Regression is a fundamental learning paradigm with broad applications in multiple fields, including
finance, healthcare, and economics. In practice, however, regression models are often trained with
imperfect supervision, where noisy labels arise inevitably due to measurement errors, annotation
uncertainty, or system bias [1]. Such label noise can destabilize training, degrade predictive reliability,
and substantially limit the deployment of regression systems in high-stakes applications.

Despite its practical importance, learning with continuous noisy labels remains relatively underex-
plored compared to classification [2, 3, 4]. This gap stems from a fundamental difference in label
structure: regression labels are continuous-valued and lack explicit decision boundaries, leading to
label noise with heterogeneous magnitude across instances. This induces conflicting requirements

40th Conference on Neural Information Processing Systems (NeurIPS 2026).
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
stdmax = 30

stdmax = 60

stdmax = 90

7000

Within : 56.0%
Outside : 44.0%

Within : 56.4%
Outside : 43.6%

Within : 58.5%
Outside : 41.5%

Within 
Outside 

7000

Within 
Outside 

8000

Within 
Outside 

6000

7000

=4.27

6000

=5.39

=5.81

5000

6000

5000

Count

4000

Count

Count

5000

4000

4000

3000

3000

3000

2000

2000

2000

1000

1000

1000

0

0

0

15
10
5
0
5
10
15
Residual

15
10
5
0
5
10
15
Residual

15
10
5
0
5
10
15
Residual

Figure 1: Distribution of true label noise {�Yi −Yi : i = 1, . . . , n} at the final training epoch on
UTKFace under three noise levels (stdmax = 30, 60, 90). The dashed lines (- - -) indicate ±τ. Blue
bars ( ) show noise within (−τ, τ) (within the residual head’s capacity), and red bars ( ) show
noise outside (−τ, τ) (beyond the residual head’s capacity). The proportion of label noise within
and outside (−τ, τ) is annotated in each panel. Alternating shaded regions represent consecutive
label bins. The label noise range is clipped to [−15, 15] for visualization purposes.

on how a model should respond to corrupted supervision. For small-to-moderate deviations, label
values are imperfect but retain sufficient information for local correction, requiring sensitivity to label
values for precise instance-level refinement. For large deviations, which often arise from outlying
or heavily corrupted annotations, exact label values become unreliable and may mislead learning,
necessitating reduced reliance on label values and instead modeling and enforcing the underlying
ordered feature-label structure. These conflicting requirements cannot be effectively resolved by
a single mechanism. Existing approaches largely focus on improving overall robustness [5, 6, 7]
without explicitly addressing these coupled challenges.

To address these challenges, we propose GRAIN, a dual-granularity framework that explicitly models
instance-level residual noise while enforcing a globally ordered feature-label structure within a
unified learning process. At the fine-grained level, we derive a piecewise robust loss family for
noisy regression and identify a formulation admitting an infimal convolution representation, which
introduces auxiliary variables that explicitly capture sample-wise residuals with heterogeneous
magnitudes. Based on this formulation, we design a lightweight residual head to learn these variables
during training, enabling label noise to be explicitly separated from predictive signals. To prevent the
residual head from absorbing predictive signals, we impose an adaptive capacity constraint controlled
by a threshold τ, such that it is restricted to modeling only bounded residual components. As
illustrated in Figure 1, this constraint naturally induces a separation of correction regimes: deviations
within (−τ, τ) are handled through fine-grained residual refinement, while larger deviations, where
label values become unreliable and induce structural distortion in feature space, are instead addressed
by coarse-grained structural regularization. Accordingly, at the coarse-grained level, we address the
remaining structural corruption by introducing a binning-based contrastive objective. Specifically,
we perform adaptive binning based on the density of noisy labels and encourage representations of
adjacent bins to align while pushing apart distant bins, thereby preserving the ordinal structure of
the label space. This design enforces global order in the feature space while remaining robust to
large-magnitude noise that cannot be captured by local residual refinement.

As illustrated in Figure 2, these two mechanisms operate at different granularities and are inherently
complementary. Fine-grained refinement provides precise instance-level correction by capturing
localized residual variations, while coarse-grained structuring enforces an order-preserving feature
geometry aligned with label proximity. A histogram head operating over the binned label space
serves as a mediator, extracting pseudo labels from the shared feature representations to provide
coupled supervision across the two levels: the pseudo labels guide coarse-grained bin assignment
and provide supervision for fine-grained residual learning. In turn, the refined and structured feature
representations further improve pseudo-label quality, forming a closed-loop between feature learning
and pseudo-label estimation. Together, this unified design provides a coherent solution to noisy
regression by simultaneously addressing local corruption and global structural distortion.

2
```

[EXTRACTION_LIMITATION: physical PDF page 002: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 002: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
Figure 2: Overview of GRAIN. Fine-grained refinement (top right): a regression head hreg produces
predictions corrected by instance-specific residuals ξi learned by a capacity-constrained residual head
hres ∈(−τ, τ), decoupling sample-wise noise from predictive signals. Coarse-grained structuring
(bottom left): a binning-based contrastive objective enforces an order-preserving feature structure
aligned with label proximity. Histogram-based bridging (bottom right): a histogram head hhist
generates robust pseudo labels Y ∗

i , guiding bin assignment and providing residual supervision targets,
while benefiting in turn from the representations refined by both modules.

2
Related Work

Learning with Noisy Labels. Learning with noisy labels has been extensively studied in classification,
where labels are discrete and noise is often addressed through sample selection [2, 8], self-training
[4], as well as annotation modeling and robust pseudo-labeling [9, 10, 11]. In contrast, learning with
continuous noisy labels for regression has received considerably less attention. Existing approaches
primarily focus on improving robustness at the loss or sample level, for example via robust loss
functions [12], data augmentation [6], adaptive reweighting [7], or sample selection [13]. While
effective in reducing sensitivity to noisy labels, these methods treat residuals implicitly as errors
rather than deriving explicit residual variables from the loss formulation itself, and typically handle
label corruption in a uniform manner, without accounting for its heterogeneous magnitude across
instances or its effect on the global structure of the feature space. Unlike these approaches, our
method jointly addresses instance-level residual noise and global structural distortion within a unified
dual-granularity framework.

Discretization / Binning-based Methods. Discretization-based auxiliary classification has been
explored in regression to stabilize training and improve representation learning [14, 15]. These
methods map continuous targets into discrete bins and apply classification-style supervision, which
can enhance feature separability but often ignores the intrinsic ordering and continuity of regression
labels. Instead, our approach leverages adaptive binning as a mechanism for structural regularization,
enforcing order-preserving relationships across bins to establish global feature structure under noisy
supervision rather than redefining the task as classification. Furthermore, a histogram head operating
over the same bin structure generates robust pseudo labels that bridge coarse-grained structural
guidance and fine-grained residual refinement. Discretized density guidance has also been studied for
source-free regression adaptation [16]; GRAIN instead targets continuous label corruption within a
single training distribution.

3
Preliminaries

We consider a regression setting with a p-dimensional input random variable X and an associated
label Y, where X ∈X and Y ∈Y, with X ⊂Rp denoting the input space and Y ⊂R the label
space. In many applications, the true label Y is not directly observable. Instead, one has access to a
noisy label �Y ∈Y. The data are assumed to follow the generative mechanism:

Y = f(X; θ∗) + ε′,
(1)

3
```

[EXTRACTION_LIMITATION: physical PDF page 003: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
�Y = Y + ς(X, Y)ε′′,
(2)

where f(·; θ∗) denotes the unknown ground-truth regression function, indexed by parameter θ∗;
ε′ and ε′′ are independent zero-mean noise variables with finite variance, independent of X; and
ς : X ×Y →R represents an unknown noise scale function, potentially instance and label-dependent,
allowing for heteroskedastic and structured label corruption.

i=1 denote a training sample of size N, where �Yi is the noisy label associated with
Xi, which may differ from the unobserved true label Yi for i ∈[N]. We assume that (Xi, Yi, �Yi)
are independent and identically distributed (i.i.d.) according to the joint distribution of (X, Y, �Y)
characterized by (1)-(2). Our goal is to learn a predictor that approximates the underlying regression
function f(·; θ∗) using only noisy data D, which achieves reliable generalization on unseen inputs.

Let D = {Xi, �Yi}N

4
GRAIN: A Dual-Granularity Framework for Noisy Regression

We present GRAIN, a dual-granularity framework for deep regression under noisy labels (Figure 2),
designed to effectively address the conflicting requirements induced by heterogeneous label noise.
An adaptive capacity threshold τ demarcates two regimes: deviations within (−τ, τ) are addressed
by fine-grained residual refinement, while larger deviations are delegated to coarse-grained structural
regularization. Section 4.1 develops a piecewise robust loss family with generalization guarantees,
and derives an infimal convolution reformulation that introduces instance-specific auxiliary variables
for fine-grained residual modeling within the capacity bound (−τ, τ). Section 4.2 introduces a
binning-based contrastive regularization that operates at a coarser granularity, enforcing an order-
preserving feature geometry across bins of the label space and addressing structural corruption beyond
the reach of local refinement. Section 4.3 describes how a histogram-based bridging mechanism
mediates supervision across both levels, coupling residual targets and bin assignments through shared
pseudo labels to form a closed-loop between feature learning and noise correction.

4.1
Fine-Grained Refinement: Loss-Induced Residual Learning

We begin by focusing on robust prediction given a feature representation, with robust feature learning
under noisy supervision deferred to Section 4.2. Let Z = φ(X) denote the feature representation
of input X, where φ : X →Z ⊂Rd embeds the input into a d-dimensional feature space Z. We
assume that φ is sufficiently expressive such that the regression structure in (1) admits a linear
parameterization over Z: Y = ⟨Z, θ∗

reg represents the resulting regression parameter,
and ⟨a, b⟩denotes the dot product of vectors a and b. The training dataset is then D† = {Zi, �Yi}N

reg⟩+ ε′, where θ∗

i=1,
with Zi = φ(Xi) for all i ∈[N], and let �P † =
1
N

�N
i=1 δZi,�Yi denote the empirical distribution of

(Z, �Y) induced from dataset D†, where δZi,�Yi represents the Dirac measure at (Zi, �Yi). With this

setup, we proceed to design a robust loss function over �P † that is resilient to the heterogeneous label
noise in �Y, while admitting a residual-based reformulation for explicit noise modeling.

4.1.1
Robust Loss Family

Label noise in regression is heterogeneous in magnitude: small-to-moderate deviations are addressable
at the instance level, while large deviations, which often arise from outlying or heavily corrupted
annotations, render exact label values unreliable, such that their influence on training should be
limited rather than fully absorbed by the model. To this end, we introduce a piecewise loss family
that applies quadratic sensitivity within a bounded range while controlling the growth of penalties for
large deviations:

�1
2ν2,
if |ν| ≤τ,
τ
ℓ′(τ) {ℓ(|ν|) −ℓ(τ)} + τ 2

ℓτ(ν) =

2 ,
if |ν| > τ,
(3)

where τ > 0 is a capacity threshold, ℓ(·) : [τ, ∞) →R≥0 governs large-residual penalization,
and the factor
τ
ℓ′(τ) ensures continuous differentiability at |ν| = τ, with matching value τ 2

2 and
derivative τ from both sides. The loss ℓτ reduces to MSE when |ν| ≤τ, preserving sensitivity to local
prediction errors. For |ν| > τ, its growth is governed by ℓ(·), ensuring sub-quadratic penalization

4
```

[EXTRACTION_LIMITATION: physical PDF page 004: 15 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
of large residuals and preventing large deviations from being overfitted, leaving their treatment to
complementary structural components. Let �θτ

reg denote the minimizer of the following empirical risk:

N
�

reg(θreg) ≜1

ℜτ

ℓτ(⟨Zi, θreg⟩−�Yi).
(4)

N

i=1

We next identify conditions on ℓ(·) under which �θτ

reg admits a generalization guarantee.

Assumption 4.1. Assume that ℓ(·) is convex, twice differentiable, and satisfies ℓ′(t)>0 on [τ, ∞).
Moreover, ℓ′(t)/t is non-increasing on [τ, ∞), or equivalently, tℓ′′(t) −ℓ′(t) ≤0 for all t ≥τ, and
ℓ′(t) ≤tκ for all t ≥τ, where κ ≥0 is the constant specified in Condition A.2 (iii)(b).

Intuitively, the non-increasing ℓ′(t)/t condition ensures that the effective penalization per unit residual
decreases as residual magnitude grows, providing robustness to large deviations without discarding
them entirely. Common choices satisfying this assumption include ℓ(t) = tq for 1 ≤q < 2 and
t ≥τ. Under mild regularity conditions, we establish the following generalization guarantee for �θτ

reg.
Denote Σ ≜E(ZZ⊤), and for any u ∈Rd, let ∥u∥Σ ≜∥Σ1/2u∥2.

Theorem 4.2. Assume that the regularity conditions in Appendix A.2 hold, and that the function ℓ(·)
in (3) satisfies Assumption 4.1. Suppose that d > 10, and τ ≥𝒞1(

√

d + σ), where σ > 0 is defined
in Condition (ii) of Appendix A.2 and 𝒞1 > 0 is a constant. Furthermore, for any s > 0, assume that

�
τ,
τ
ℓ′(τ)

�
≤σ

�
N
d+s, and N > 𝒞2(d + s) for some constant 𝒞2 > 0. Then,

max

�
d+s

(i) with probability at least 1 −5e−s, ∥�θτ

reg −θ∗

reg∥Σ ≤𝒞†

N for some constant 𝒞† > 0;

(ii) with probability at least 1 −7e−s, for any future input Xnew with feature Znew ≜φ(Xnew),

the associated prediction error satisfies: err ≜

���⟨Znew, �θτ
reg⟩−⟨Znew, θ∗

���≤𝒞‡
�
ds+s2

reg⟩

N
for some constant 𝒞‡ > 0.

Remark 4.3. A distributionally robust extension of Theorem 4.2, which accounts for distributional
uncertainty induced by noisy labels, is presented in Theorem A.15 in Appendix A.3. Theoretical
limitations and future directions are discussed in Appendix C.

Theorem 4.2 establishes non-asymptotic guarantees for both parameter estimation and prediction
under heterogeneous label noise. In particular, the parameter estimation error is bounded at the rate
O(

�
(ds + s2)/N). Beyond
these statistical guarantees, for any ℓ(·) satisfying Assumption 4.1, the corresponding piecewise loss
ℓτ in (3) admits an infimal convolution representation, which provides a principled bridge between
the loss design and the fine-grained residual modeling mechanism in our framework, as detailed in
Section 4.1.2.

�
(d + s)/N), while the prediction error admits a bound of order O(

4.1.2
Residual-Based Reformulation

Building on the piecewise loss ℓτ(·), we derive an equivalent reformulation of the empirical objective
ℜτ

reg in (4) that explicitly separates instance-specific label deviations from the predictive signal, thus
providing the theoretical foundation for the residual head design developed in Section 4.1.3.

Proposition 4.4. Let ℓ: [τ, ∞) →R≥0 be convex and differentiable, with ℓ′(τ) > 0. Assume that
ℓ′(t)/t is strictly decreasing on [τ, ∞). Then ℓτ(·) in (3) is convex and admits the infimal convolution
representation

�1
2ξ2 + ϕτ(ν −ξ)
�
,
(5)

ℓτ(ν) = inf

ξ∈R

where ϕτ : R →R≥0 is defined via the following parametric characterization: for any t ≥τ, let
u = t −τℓ′(t)

ℓ′(τ) ; then

�
+ τ 2

�τℓ′(t)
ℓ′(τ)

�2
.
(6)

ϕτ(u) =
τ
ℓ′(τ)

2 −1
2

�
ℓ(t) −ℓ(τ)

5
```

[EXTRACTION_LIMITATION: physical PDF page 005: 26 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
The mapping t �→u is continuous and strictly increasing from [τ, ∞) onto [0, ∞), so that each u ≥0

corresponds to a unique t ≥τ. For u < 0, define ϕτ(u) = ϕτ(−u). Moreover, ϕτ is convex, even,
and satisfies ϕτ(0) = 0.
Remark 4.5. When ℓ(t) = t for t ≥τ, the piecewise loss ℓτ in (3) reduces to the Huber loss with
threshold τ. In this case, ϕτ(u) = τ|u|, yielding ℓτ(ν) = infξ∈R

�1
2ξ2 + τ|ν −ξ|
�
.

With Proposition 4.4, minimizing the empirical risk ℜτ

reg(θreg) in (4) over θreg becomes equivalent to
the following joint minimization over θreg and ξ:

�N
�

reg (θreg, ξ) ≜1

1
2ξ2
i
����
residual capacity penalty

�
,
(7)

�
�Yi −⟨Zi, θreg⟩−ξi
�

ℜτ

+ ϕτ

N

i=1

�
��
�
explicit residual learning

where ξ ≜{ξi}N

i=1, and each auxiliary variable ξi ∈R captures the instance-specific label deviations,
with the penalty 1

2ξ2
i discouraging large residuals and preventing absorption of predictive signals.
This decomposition allows the regression model to focus on the underlying predictive mapping while
delegating such deviations to ξi, preventing noise from contaminating global model parameters.

4.1.3
Residual Modeling Design

The reformulation in (7) naturally suggests modeling {ξi} as instance-specific residuals, but directly
optimizing over free variables risks degenerate solutions in which residuals absorb prediction signals,
leaving the regression model under-trained. To prevent this, we parameterize the residual variables
through a learnable function on the feature representation. For the algorithmic implementation,
we extend the fixed feature representation considered in Sections 4.1.1–4.1.2 to a learnable feature
mapping φ(·; θf) : X →Z parameterized by θf. Specifically, we introduce a lightweight residual
head hres(·; θres) built on top of the feature extractor φ(·; θf), with θres denoting the parameters of
the residual head; and define

�
,
Zi ≜φ(Xi; θf),
(8)
which enforces the capacity constraint ξi ∈(−τ, τ). Under this parameterization, residual correction
is tied to the learned feature representation rather than treated as independent degrees of freedom,
ensuring that residual correction is consistent with the learned structure of the data.

ξi(θres) ≜τ · tanh

�
hres(Zi; θres)

Motivated by the residual decomposition in (7), we train the residual head using the following
pseudo-label-guided objective:

N
�

�1
2ξ2
i (θres) + ϕτ

��
,
(9)

1
N

�
(�Yi −Y∗

i ) −ξi(θres)

i=1

where Y∗

i denotes a robust pseudo label whose construction is specified in (B.5) of Appendix B.2. The
residual head targets the deviation �Yi −Y∗

i , decoupling residual correction from the predictive signal.
The residual parameters θres are updated in an alternating manner with other model parameters, which
prevents the residual head from co-adapting with the regression model and ensures that ξi captures
only instance-specific deviations rather than replacing the role of the regression model.

Finally, rather than fixing τ as a hyperparameter, we adapt it each epoch as a scaled median absolute
deviation (MAD) [17] of the current prediction residuals {�Yi −Y∗

i }N

i=1 (detailed in Appendix B.2).
This adaptive τ defines a principled boundary between the two granularities: deviations within
(−τ, τ) are handled through instance-level residual refinement, while larger deviations, which cannot

be reliably captured at the instance level, are instead addressed by the coarse-grained structural
mechanism introduced in Section 4.2, as illustrated in Figure 1.

4.2
Coarse-Grained Structuring: Contrastive Regularization across Bins

For large deviations, where exact label values become unreliable, direct supervision may mislead the
model and induce structural distortion in the feature space: representations no longer reflect label
proximity, and the global geometry degrades. While the fine-grained module performs instance-level
correction within (−τ, τ) under label supervision, it does not directly enforce a globally consistent,
order-preserving structure aligned with label proximity. Accordingly, we introduce a coarse-grained
structuring mechanism that operates at the distribution level, enforcing an order-preserving geometry
across bins of the label space.

6
```

[EXTRACTION_LIMITATION: physical PDF page 006: 27 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
4.2.1
Discretization of Label Space

We partition the label space Y into K equal-width bins Y = ∪K

k=1Yk (detailed in Appendix B.2).
For k ∈[K] with [K] ≜{1, . . . , K}, let Ik index samples whose labels fall into bin k, where
after a warm-up phase bin assignment is based on the robust pseudo labels {Y∗

i=1 (detailed in
Appendix B.2) rather than the original noisy labels. Define Dk ≜{(Xi, �Yi) : i ∈Ik}. Based on this
discretization, we introduce a histogram head hhist(·; θhist) parameterized by θhist on top of the feature
extractor φ(·; θf), producing logits si = hhist(φ(Xi; θf); θhist) ∈RK and bin softmax probabilities
pi = softmax(si) ∈∆K−1 over the K-simplex ∆K−1.

i }N

The bin structure serves two purposes. First, following prior work [13, 15], classification-based
objectives encourage greater feature diversity than regression-only training; accordingly, we include a
cross-entropy loss over bin assignments to mitigate representation collapse under noisy supervision:

ℜce(θhist, θf) = −1

�

�

log pi[k],
(10)

N

k∈[K]

i∈Ik

Second, and more centrally, the bin structure provides the foundation for the cross-bin contrastive
regularization below, which constitutes the core coarse-grained structuring mechanism.

4.2.2
Order-Preserving Cross-Bin Contrastive Objective

We construct contrastive relations at the level of bin-wise feature distributions. For each bin k, define
the empirical feature distribution �P (k)

i∈Ik δZi(θf), where Zi(θf) ≜φ(Xi; θf), |Ik|
denotes the cardinality of Ik, and δv denotes the Dirac measure concentrated at v. For each k ∈[K],
we form a triplet

z
(θf) =
1
|Ik|

�

��P (k)
z
(θf), �P (kpos)

z
(θf), �P (kneg)

�
, where kpos and kneg denote the indices of nearby
and distant bins, respectively, satisfying |k −kpos| < |k −kneg|.

z
(θf)

Next, we define positive and negative bin neighborhoods based on label proximity. Specifically, for a
positive integer R and k ∈[K], let N +

k ≜{k−R, . . . , k−1, k+1, . . . , k+R}∩[K] index the nearest
neighboring bins of bin k, and N −

k ≜{k −2R, . . . , k −(R + 1), k + (R + 1), . . . , k + 2R} ∩[K]
denote the indices of farther bins. The contrastive losses are then computed as weighted averages:

K
�

ℜpos ≜1

1/|k −k′|
�

��P (k)
z
, �P (k′)

�

�
;
(11)

k 1/|k −j| 𝒹

z

K

j∈N +

k=1

k′∈N +

k

K
�

ℜneg ≜−1

(k −k′)2
�

��P (k)
z
, �P (k′)

�

�
.
(12)

k (k −j)2 𝒹

z

K

j∈N −

k=1

k′∈N −

k

z
, and �P (k′)

where θf-dependence of ℜpos, ℜneg, �P (k)

z
is omitted temporarily for brevity, and 𝒹(P, Q)
denotes a discrepancy measure between distributions P and Q. Here, the positive weights emphasize
closer neighbors, while the negative weights penalize more distant bin pairs proportionally to their
label separation. We set R = 1 by default. In our implementation, we employ an unbalanced optimal
transport (UOT) cost (Definition A.2) under a Gaussian approximation [18] as the discrepancy
measure, providing further robustness to bin misassignments induced by label noise.

This objective enforces an order-preserving feature geometry: representations from nearby bins
are pulled together to preserve label continuity, while distant bins are pushed apart to maintain
discriminability. Unlike instance-level residual refinement, this coarse-grained structuring mechanism
directly targets the structural corruption induced by large-magnitude noise, namely the deviations
that lie beyond the capacity threshold τ and fall outside the scope of fine-grained correction.

4.3
Unified Framework: Bridging across Granularities

Let ϑ ≜(θ⊤

f )⊤denote all trainable parameters. Combining (7), (10), (11) and (12),
and suppressing parameter dependence for notational simplicity, the joint training objective is

reg, θ⊤

hist, θ⊤

res, θ⊤

L(ϑ) = λregℜτ

reg + λceℜce + λposℜpos + λnegℜneg,
(13)

7
```

[EXTRACTION_LIMITATION: physical PDF page 007: 26 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
where λreg, λce, λpos, and λneg are positive hyperparameters balancing the respective components.
In practice, we fix λce = 1.0 and the ratio λneg/λpos = 0.5, reducing the tuning to two effective
hyperparameters: λreg and λpos. Training details and Algorithm 1 are deferred to Appendix B.2.

The key component bridging the two granularities is the histogram head, which generates robust
pseudo labels {Y∗

i } from the shared feature representations and couples the two modules through
a unified supervisory signal. Each pseudo label is initialized from the observed noisy label �Yi and
updated each epoch via exponential moving average (EMA) of the histogram head’s weighted bin-
center predictions, retaining the smallest set of highest-probability bins whose cumulative probability
mass reaches at least 68% (motivated by one-standard-deviation Gaussian coverage), with confidence
computed as 1−K∗/K, where K∗is the number of retained bins; full details are given in (B.2)-(B.6)
of Appendix B.2.

The pseudo labels {Y∗

i } from the histogram head couple the two modules through a shared supervisory
signal. In the fine-grained module, they provide residual targets �Yi −Y∗

i in (9), decoupling residual
estimation from the noisy label directly. In the coarse-grained module, they stabilize bin assignments
under noisy supervision, improving the reliability of the contrastive objective. Through these
roles, the two modules jointly produce structured and refined feature representations: the coarse-
grained module enforces global order in the feature space, establishing a well-organized geometric
structure aligned with label proximity, while fine-grained refinement performs precise instance-level
correction within this structured space. The resulting representations, in turn, improve the quality of
histogram head predictions, yielding more reliable pseudo labels in subsequent epochs. This closed-
loop interaction between pseudo-label estimation and feature learning allows each component to
progressively reinforce the others, enabling coordinated handling of both global structural distortion
and instance-level label noise throughout training.

5
Experiment Details

5.1
Experimental Setup

Evaluation Metrics. We evaluate model performance using three standard regression metrics: mean
absolute error (MAE), root mean squared error (RMSE), and coefficient of determination (R2), where
lower values of MAE and RMSE indicate better predictive accuracy, and higher values of R2 indicate
a higher proportion of variance explained by the model. In the reported tables, we show the desired
direction using “↓” for metrics to minimize and “↑” for metrics to maximize. The detailed definitions
and computation of each metric are deferred to Appendix B.1.

Datasets. We conduct experiments on four datasets spanning three different regression tasks: Age
estimation on UTKFace [19] and APPA-REAL [20], Head-pose estimation on Biwi Kinect [21],
and Bone-age assessment on RSNA [22] combined with DHA [23]. For UTKFace and Biwi Kinect,
we simulate label noise by adding Gaussian perturbations with varying maximal standard deviations
stdmax. Here, stdmax controls the magnitude of the injected noise during generation, rather than
representing the actual standard deviation of the resulting noisy labels; higher values correspond
to stronger noise. In our experiments, we consider three levels, stdmax ∈{30, 60, 90}. In contrast,
APPA-REAL and the Bone-Age datasets contain inherent, real-world label noise. Additional details
on dataset preprocessing and noise simulation are provided in Appendix B.1.

Baselines. We consider the following baselines for regression tasks: (i) Vanilla, which directly trains
with MSE; (ii) SuperLoss [7]; (iii) RDI [5]; (iv) AUX [5]; and (v) C-Mixup [6]. We also include
several classical methods originally designed for noisy-label classification that can be adapted to
regression: (1) CDR [3], (2) CoTeaching [2], (3) CNLCU-S [8], (4) CNLCU-H [8], (5) Selfie [4],
and (6) CoSelfie [4]. Detailed descriptions of all methods are provided in Appendix B.1. For fair
comparison, all baselines are implemented in two ways: (a) using the original regression loss directly,
and (b) with a histogram head following the same binning strategy as GRAIN. In the reported tables,
results from the latter implementation are indicated by “BIN”. Baselines that simultaneously train
two models are further indicated by the superscript symbol “†”. For both GRAIN and all baselines,
we adopt standard (basic) data augmentation during training, including random cropping, horizontal
flipping, and rotation. Results obtained with slightly stronger data augmentations, which further add
color jitter and mixed image transformations, are also reported and denoted as “GRAIN-AUG”.

8
```

[EXTRACTION_LIMITATION: physical PDF page 008: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Table 1: Mean ± standard deviation on UTKFace under simulated Gaussian label noise with
corruption levels controlled by stdmax, and on Bone-Age. The best baseline for each metric is
highlighted in blue, and results from GRAIN and GRAIN-AUG are presented in boldface.

Method
UTKFace (stdmax= 30)
UTKFace (stdmax= 60)
UTKFace (stdmax= 90)
Bone-Age

MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑

Vanilla
8.13±0.17
11.20±0.12
0.70±0.01
9.94±0.19
13.07±0.22
0.59±0.01 10.25±0.29 13.43±0.31
0.56±0.02
13.56±0.25
17.44±0.36
0.91±0.00
SuperLoss
7.69±0.19
11.43±0.41
0.68±0.02
8.18±0.12
11.95±0.32
0.66±0.02
8.23±0.24
11.97±0.33
0.65±0.02
13.59±0.11
17.33±0.18
0.91±0.00
RDI
8.09±0.11
11.31±0.21
0.69±0.01
9.71±0.29
12.86±0.23
0.60±0.01 10.03±0.26 13.31±0.32
0.57±0.02
13.26±0.34
17.23±0.49
0.91±0.01
AUX
8.19±0.16
11.40±0.31
0.69±0.02
9.74±0.24
12.90±0.16
0.60±0.01 10.23±0.36 13.51±0.29
0.56±0.02
13.35±0.11
17.21±0.13
0.91±0.00
C-Mixup
7.56±0.16
10.40±0.24
0.74±0.01
9.69±0.15
13.07±0.32
0.59±0.02 10.11±0.24 13.45±0.30
0.56±0.02
13.51±0.17
17.52±0.23
0.91±0.00
CDR
8.21±0.15
11.49±0.07
0.68±0.00
9.88±0.15
13.06±0.23
0.59±0.02 10.39±0.25 13.71±0.18
0.55±0.01
13.34±0.14
17.34±0.16
0.91±0.00
Selfie
8.09±0.06
12.32±0.24
0.63±0.01
8.30±0.12
12.70±0.29
0.61±0.02
8.38±0.29
12.77±0.45
0.61±0.03
15.43±0.76
19.65±0.86
0.88±0.01
CoTeaching †
7.84±0.16
11.95±0.37
0.66±0.02
7.98±0.09
12.18±0.28
0.64±0.02
8.28±0.29
12.71±0.49
0.61±0.03
14.39±0.41
18.36±0.70
0.90±0.01
CNLCU-S †
8.16±0.15
12.64±0.35
0.61±0.02
8.17±0.22
12.66±0.45
0.61±0.03
8.48±0.32
13.04±0.59
0.59±0.04
15.97±0.53
20.54±0.71
0.87±0.01
CNLCU-H †
8.30±0.18
12.83±0.37
0.60±0.02
8.31±0.15
12.86±0.33
0.60±0.02
8.49±0.35
12.99±0.58
0.59±0.04
15.83±0.68
20.12±0.94
0.88±0.01
CoSelfie †
7.84±0.15
11.87±0.38
0.66±0.02
8.03±0.22
12.30±0.52
0.63±0.03
8.21±0.22
12.47±0.34
0.62±0.02
15.50±0.46
19.70±0.46
0.88±0.01
Vanilla (BIN)
7.79±0.09
11.87±0.12
0.66±0.01
8.44±0.17
13.12±0.30
0.58±0.02
8.46±0.28
13.06±0.44
0.59±0.03
13.31±0.22
17.43±0.53
0.91±0.01
SuperLoss (BIN)
7.61±0.19
11.35±0.27
0.69±0.01
7.90±0.19
11.61±0.31
0.67±0.02
7.95±0.19
11.65±0.26
0.67±0.01
13.55±0.33
17.41±0.33
0.91±0.00
RDI (BIN)
7.84±0.12
11.89±0.17
0.66±0.01
8.41±0.10
12.88±0.27
0.60±0.02
8.46±0.21
13.29±0.45
0.57±0.03
13.18±0.15
16.84±0.33
0.91±0.00
AUX (BIN)
7.70±0.09
11.68±0.12
0.67±0.01
8.35±0.10
12.73±0.08
0.61±0.01
8.45±0.18
13.20±0.25
0.58±0.02
13.27±0.31
17.16±0.68
0.91±0.01
C-Mixup (BIN)
7.44±0.25
10.40±0.36
0.74±0.02
8.29±0.14
12.84±0.32
0.60±0.02
8.49±0.21
13.24±0.29
0.58±0.02
13.12±0.54
17.45±1.04
0.91±0.01
CDR (BIN)
7.74±0.15
10.82±0.25
0.72±0.01
8.56±0.28
13.48±0.67
0.56±0.04
8.58±0.27
13.16±0.33
0.58±0.02
13.45±0.29
17.52±0.84
0.91±0.01
Selfie (BIN)
8.20±0.36
12.50±0.66
0.62±0.04
8.44±0.47
12.79±0.72
0.60±0.05
9.07±0.44
13.83±0.48
0.54±0.03
16.35±1.13
20.81±1.56
0.87±0.02
CoTeaching (BIN) † 8.22±0.33
12.66±0.61
0.61±0.04
8.29±0.32
12.66±0.64
0.61±0.04
8.75±0.47
13.26±0.53
0.58±0.03
14.58±0.47
18.68±0.75
0.89±0.01
CNLCU-S (BIN) †
7.89±0.21
12.19±0.44
0.64±0.03
8.29±0.60
12.84±1.27
0.60±0.08
8.34±0.39
13.04±0.59
0.59±0.04
15.96±0.79
20.22±1.01
0.88±0.01
CNLCU-H (BIN) †
7.91±0.18
12.24±0.37
0.64±0.02
8.45±0.52
13.13±0.91
0.58±0.06
8.58±0.25
13.29±0.38
0.57±0.02
17.39±0.97
22.29±1.37
0.85±0.02
CoSelfie (BIN) †
8.29±0.27
12.61±0.31
0.62±0.02
8.46±0.86
12.90±1.33
0.59±0.09
8.60±0.73
13.06±1.01
0.59±0.06
14.44±0.49
18.62±0.56
0.89±0.01
GRAIN
7.01±0.10 10.28±0.24 0.74±0.01 7.54±0.14 11.10±0.33 0.70±0.02 7.65±0.12 11.28±0.22 0.70±0.01 12.85±0.26 16.55±0.32 0.92±0.00
GRAIN-AUG
6.81±0.13 9.98±0.28 0.76±0.01 7.30±0.14 10.74±0.28 0.72±0.01 7.35±0.22 10.75±0.36 0.72±0.02 12.80±0.22 16.40±0.29 0.92±0.00

Training Details. For all datasets except Bone-Age, we use a ResNet-50 backbone [24]; for the
Bone-Age dataset, we employ DenseNet-121 [25]. The initial learning rate is taken as 5 × 10−4 or
10−3, and a cosine learning rate scheduler is applied. For all methods, each noisy dataset is split into
training and validation sets with a 4 : 1 ratio, and model selection is performed based on validation
MAE. All experiments are repeated with five random seeds (1–5).

5.2
Main Results

Comparison with Baseline Methods. Table 1 summarizes the results on UTKFace under simulated
Gaussian label noise with different corruption levels, and on Bone-Age dataset with real-world
label noise, evaluated using three metrics. Across nearly all noise levels and metrics, GRAIN and
GRAIN-AUG consistently demonstrate the best performance, showing strong robustness to both
synthetic and real-world label noise. Additional results on the Biwi Kinect dataset with synthetic
Gaussian noise are reported in Tables B.3-B.5, and results on APPA-REAL with real-world label
noise are reported in Table B.2, all appearing in Appendix B.3; they all exhibit the same patterns.

Ablation Studies. We conduct an ablation study to isolate the contributions of key components in
GRAIN. Specifically, we consider: (i) adaptive binning procedure in Appendix B.2 with the CE loss
(“CE”); (ii) direct training with the Huber loss (“Huber Loss”); (iii) training the residual head hres
using the regression head output in place of Y∗

i in (B.5) (“GRAIN using Y∗

reg”); (iv) GRAIN without
fine-grained residual learning (“GRAIN w.o. Fine-Grained”); (v) computing Y∗

i in (B.5) using the
full classification softmax output instead of the top 68% predictions (“GRAIN using Y∗

full”); (vi)
GRAIN without coarse-grained cross-bin contrastive regularization (“GRAIN w.o. Coarse-Grained”);
(vii) GRAIN without the negative term ℜneg (“GRAIN w.o. ℜneg”); and (viii) the full GRAIN model
(“GRAIN”). Figure 3 reports the results on UTKFace under simulated Gaussian label noise at varying
corruption levels, highlighting the individual contributions of each related component.

Hyperparameter Sensitivity Analysis. We further analyze the sensitivity of GRAIN to different
loss coefficients. Since the magnitude of the CE loss varies less than that of the regression loss
during training, we fix the CE loss weight to λce = 1.0 in all experiments, and treat the regression
loss weight λreg as a hyperparameter. Figure 4 reports the performance under different values of
λreg on UTKFace with simulated Gaussian label noise at varying corruption levels. The red dashed
line indicates the performance at λreg = 0, corresponding to the removal of the regression loss; and
the black dashed line denotes the best-performing baseline method. The results show that GRAIN
achieves consistently strong performance within a reasonable range of λreg. Additional sensitivity
analyses on λpos, the ratio λneg/λpos, the number of contrastive pairs, and the number of bins are
provided in Figures B.1, B.2, B.3, and Figures B.4-B.5 in Appendix B.3. These results show that
GRAIN remains robust across a wide range of hyperparameter choices under varying noise levels.

9
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Method | UTKFace (stdmax= 30) | UTKFace (stdmax= 60) | UTKFace (stdmax= 90) | Bone-Age<br>MAE ↓ RMSE ↓ R2 ↑ |
| --- | --- | --- | --- | --- |
|  | MAE ↓ RMSE ↓ R2 ↑ | MAE ↓ RMSE ↓ R2 ↑ | MAE ↓ RMSE ↓ R2 ↑ |  |
| Vanilla<br>SuperLoss<br>RDI<br>AUX<br>C-Mixup<br>CDR<br>Selfie<br>CoTeaching †<br>CNLCU-S †<br>CNLCU-H †<br>CoSelfie † | 8.13±0.17 11.20±0.12 0.70±0.01<br>7.69±0.19 11.43±0.41 0.68±0.02<br>8.09±0.11 11.31±0.21 0.69±0.01<br>8.19±0.16 11.40±0.31 0.69±0.02<br>7.56±0.16 10.40±0.24 0.74±0.01<br>8.21±0.15 11.49±0.07 0.68±0.00<br>8.09±0.06 12.32±0.24 0.63±0.01<br>7.84±0.16 11.95±0.37 0.66±0.02<br>8.16±0.15 12.64±0.35 0.61±0.02<br>8.30±0.18 12.83±0.37 0.60±0.02<br>7.84±0.15 11.87±0.38 0.66±0.02 | 9.94±0.19 13.07±0.22 0.59±0.01<br>8.18±0.12 11.95±0.32 0.66±0.02<br>9.71±0.29 12.86±0.23 0.60±0.01<br>9.74±0.24 12.90±0.16 0.60±0.01<br>9.69±0.15 13.07±0.32 0.59±0.02<br>9.88±0.15 13.06±0.23 0.59±0.02<br>8.30±0.12 12.70±0.29 0.61±0.02<br>7.98±0.09 12.18±0.28 0.64±0.02<br>8.17±0.22 12.66±0.45 0.61±0.03<br>8.31±0.15 12.86±0.33 0.60±0.02<br>8.03±0.22 12.30±0.52 0.63±0.03 | 10.25±0.29 13.43±0.31 0.56±0.02<br>8.23±0.24 11.97±0.33 0.65±0.02<br>10.03±0.26 13.31±0.32 0.57±0.02<br>10.23±0.36 13.51±0.29 0.56±0.02<br>10.11±0.24 13.45±0.30 0.56±0.02<br>10.39±0.25 13.71±0.18 0.55±0.01<br>8.38±0.29 12.77±0.45 0.61±0.03<br>8.28±0.29 12.71±0.49 0.61±0.03<br>8.48±0.32 13.04±0.59 0.59±0.04<br>8.49±0.35 12.99±0.58 0.59±0.04<br>8.21±0.22 12.47±0.34 0.62±0.02 | 13.56±0.25 17.44±0.36 0.91±0.00<br>13.59±0.11 17.33±0.18 0.91±0.00<br>13.26±0.34 17.23±0.49 0.91±0.01<br>13.35±0.11 17.21±0.13 0.91±0.00<br>13.51±0.17 17.52±0.23 0.91±0.00<br>13.34±0.14 17.34±0.16 0.91±0.00<br>15.43±0.76 19.65±0.86 0.88±0.01<br>14.39±0.41 18.36±0.70 0.90±0.01<br>15.97±0.53 20.54±0.71 0.87±0.01<br>15.83±0.68 20.12±0.94 0.88±0.01<br>15.50±0.46 19.70±0.46 0.88±0.01 |
| Vanilla (BIN)<br>SuperLoss (BIN)<br>RDI (BIN)<br>AUX (BIN)<br>C-Mixup (BIN)<br>CDR (BIN)<br>Selfie (BIN)<br>CoTeaching (BIN) †<br>CNLCU-S (BIN) †<br>CNLCU-H (BIN) †<br>CoSelfie (BIN) † | 7.79±0.09 11.87±0.12 0.66±0.01<br>7.61±0.19 11.35±0.27 0.69±0.01<br>7.84±0.12 11.89±0.17 0.66±0.01<br>7.70±0.09 11.68±0.12 0.67±0.01<br>7.44±0.25 10.40±0.36 0.74±0.02<br>7.74±0.15 10.82±0.25 0.72±0.01<br>8 8. .2 20 2± ±0 0. .3 36 1 12 2. .5 60 6± ±0 0. .6 66 0 0. .6 62 1± ±0 0. .0 04<br>3 1 4<br>7.89±0.21 12.19±0.44 0.64±0.03<br>7.91±0.18 12.24±0.37 0.64±0.02<br>8.29±0.27 12.61±0.31 0.62±0.02 | 8.44±0.17 13.12±0.30 0.58±0.02<br>7.90±0.19 11.61±0.31 0.67±0.02<br>8.41±0.10 12.88±0.27 0.60±0.02<br>8.35±0.10 12.73±0.08 0.61±0.01<br>8.29±0.14 12.84±0.32 0.60±0.02<br>8.56±0.28 13.48±0.67 0.56±0.04<br>8.44±0.47 12.79±0.72 0.60±0.05<br>8.29±0.32 12.66±0.64 0.61±0.04<br>8.29±0.60 12.84±1.27 0.60±0.08<br>8.45±0.52 13.13±0.91 0.58±0.06<br>8.46±0.86 12.90±1.33 0.59±0.09 | 8.46±0.28 13.06±0.44 0.59±0.03<br>7.95±0.19 11.65±0.26 0.67±0.01<br>8.46±0.21 13.29±0.45 0.57±0.03<br>8.45±0.18 13.20±0.25 0.58±0.02<br>8.49±0.21 13.24±0.29 0.58±0.02<br>8.58±0.27 13.16±0.33 0.58±0.02<br>9.07±0.44 13.83±0.48 0.54±0.03<br>8.75±0.47 13.26±0.53 0.58±0.03<br>8.34±0.39 13.04±0.59 0.59±0.04<br>8.58±0.25 13.29±0.38 0.57±0.02<br>8.60±0.73 13.06±1.01 0.59±0.06 | 13.31±0.22 17.43±0.53 0.91±0.01<br>13.55±0.33 17.41±0.33 0.91±0.00<br>13.18±0.15 16.84±0.33 0.91±0.00<br>13.27±0.31 17.16±0.68 0.91±0.01<br>13.12±0.54 17.45±1.04 0.91±0.01<br>13.45±0.29 17.52±0.84 0.91±0.01<br>16.35±1.13 20.81±1.56 0.87±0.02<br>14.58±0.47 18.68±0.75 0.89±0.01<br>15.96±0.79 20.22±1.01 0.88±0.01<br>17.39±0.97 22.29±1.37 0.85±0.02<br>14.44±0.49 18.62±0.56 0.89±0.01 |
| GRAIN<br>GRAIN-AUG | 7.01±0.10 10.28±0.24 0.74±0.01<br>6.81±0.13 9.98±0.28 0.76±0.01 | 7.54±0.14 11.10±0.33 0.70±0.02<br>7.30±0.14 10.74±0.28 0.72±0.01 | 7.65±0.12 11.28±0.22 0.70±0.01<br>7.35±0.22 10.75±0.36 0.72±0.02 | 12.85±0.26 16.55±0.32 0.92±0.00<br>12.80±0.22 16.40±0.29 0.92±0.00 |

## PDF Page 010

```text
CE
Huber Loss

GRAIN using Y *

GRAIN using Y *

GRAIN w.o. 
neg
GRAIN

reg
GRAIN w.o. Fine-Grained

full
GRAIN w.o. Coarse-Grained

stdmax = 30

stdmax = 60

stdmax = 90

±0.09

8.6
±0.17

8.8
±0.28

±0.12

±0.16

7.8

8.6

±0.15

±0.11±0.15

8.4

±0.13

7.6

±0.13

8.4

8.2

±0.17

MAE

8.2

±0.05

7.4

8.0

±0.17

±0.17±0.24

±0.13±0.08±0.08

8.0

±0.13

7.2

7.8

±0.09±0.14

±0.10

±0.16

7.8

±0.12

7.6

7.0

7.6

7.4

Figure 3: Ablation study results.

GRAIN (
reg > 0)
GRAIN (
reg = 0)
Best MAE from Baselines

stdmax = 30

stdmax = 60

8.1
stdmax = 90

7.5

8.0

8.0

7.4

7.9

7.3

7.8

MAE

7.8

7.2

7.6

7.1

7.7

7.6

7.0

7.4

7.5

6.9

0.001 0.01
0.1
0.4
0.8
3.0
8.0

0.001 0.01
0.1
0.4
0.8
3.0
8.0

0.001 0.01
0.1
0.4
0.8
3.0
8.0

Figure 4: Hyperparameter sensitivity on λreg.

Additional Analyses. We further investigate the residual head behavior, the dynamics of the adaptive
threshold τ, and the choice of discrepancy measure, with results provided in Appendix B.3. First,
Figure B.7 shows that the learned residuals exhibit negligible correlation with the true labels (Pearson
R ≈0.04), whereas the regression predictions retain strong correlations, supporting the intended
separation between residual correction and predictive signals. Second, Figure B.8 demonstrates
that τ gradually decreases during training while maintaining larger values under higher noise levels,
illustrating its adaptability to both noise severity and training dynamics. Finally, Figure B.6 compares
UOT with balanced OT and cosine similarity as the discrepancy measure 𝒹in (11) and (12).

6
Conclusion

In this work, we introduce GRAIN, a dual-granularity framework for robust regression under noisy
labels. At the fine-grained level, instance-specific auxiliary variables derived from a robust loss
formulation decouple label noise from predictive signals. At the coarse-grained level, a binning-based
contrastive regularization enforces an order-preserving feature geometry aligned with label proximity.
The two levels are coupled via a histogram-based bridging mechanism that enables bidirectional
information flow between structural and residual learning. Theoretical analysis and extensive ex-
periments on synthetic and real-world datasets demonstrate that GRAIN consistently outperforms
baselines across diverse settings. Future work includes extending the theoretical guarantees to weakly
dependent settings and more general label noise generation models, and developing a formal analysis
of the contrastive regularization and its interaction with residual learning. A detailed discussion of
limitations, future directions, and broader impact is provided in Appendix C.

Acknowledgements

Yi is a Tier 1 Canada Research Chair in Data Science. Her research is supported by the Canada

Research Chairs Program and the Natural Sciences and Engineering Research Council of Canada
(NSERC), with partial support from the Canadian Statistical Sciences Institute (CANSSI) through its
Collaborative Research Team program. Wang’s research is supported by the Natural Sciences and
Engineering Research Council of Canada (NSERC), Discovery Grants program.

10
```

[EXTRACTION_LIMITATION: physical PDF page 010: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
References

[1] Grace Y. Yi. Statistical Analysis with Measurement Error or Misclassification: Strategy, Method and

Application. Springer, New York, 2017.

[2] Bo Han, Quanming Yao, Xingrui Yu, Gang Niu, Miao Xu, Weihua Hu, Ivor Tsang, and Masashi Sugiyama.

Co-teaching: Robust training of deep neural networks with extremely noisy labels. In Advances in neural
information processing systems, volume 31, 2018.

[3] Xiaobo Xia, Tongliang Liu, Bo Han, Chen Gong, Nannan Wang, Zongyuan Ge, and Yi Chang. Robust

early-learning: Hindering the memorization of noisy labels. In International conference on learning
representations, 2021.

[4] Hwanjun Song, Minseok Kim, and Jae-Gil Lee. Selfie: Refurbishing unclean samples for robust deep

learning. In International conference on machine learning, pages 5907–5915. PMLR, 2019.

[5] Wei Hu, Zhiyuan Li, and Dingli Yu. Simple and effective regularization methods for training on noisily

labeled data with generalization guarantee. In International Conference on Learning Representations,
2020.

[6] Huaxiu Yao, Yiping Wang, Linjun Zhang, James Y Zou, and Chelsea Finn.
C-mixup: Improving
generalization in regression. In Advances in neural information processing systems, volume 35, pages
3361–3376, 2022.

[7] Thibault Castells, Philippe Weinzaepfel, and Jerome Revaud. Superloss: A generic loss for robust

curriculum learning. In Advances in Neural Information Processing Systems, volume 33, pages 4308–4319,
2020.

[8] Xiaobo Xia, Tongliang Liu, Bo Han, Mingming Gong, Jun Yu, Gang Niu, and Masashi Sugiyama. Sample

selection with uncertainty of losses for learning with noisy labels. In International Conference on Learning
Representations, 2021.

[9] Hui Guo, Boyu Wang, and Grace Y. Yi. Label correction of crowdsourced noisy annotations with an

instance-dependent noise transition model. In Advances in Neural Information Processing Systems, 2023.

[10] Hui Guo, Grace Y. Yi, and Boyu Wang. Learning from noisy labels via conditional distributionally robust

optimization. In Advances in Neural Information Processing Systems, 2024.

[11] Hui Guo, Grace Y. Yi, and Boyu Wang. Addressing both variable selection and misclassified responses

with parametric and semiparametric methods. Bernoulli, 32(2):1303–1327, 2026.

[12] Peter J Huber. Robust statistics. In International encyclopedia of statistical science, pages 1248–1251.

Springer, 2011.

[13] Chris Dongjoo Kim, Sangwoo Moon, Jihwan Moon, Dongyeon Woo, and Gunhee Kim. Sample selection

via contrastive fragmentation for noisy label regression. Advances in Neural Information Processing
Systems, 37:127561–127609, 2024.

[14] Shihao Zhang, Linlin Yang, Michael Bi Mi, Xiaoxu Zheng, and Angela Yao. Improving deep regression

with ordinal entropy. In The Eleventh International Conference on Learning Representations, 2023.

[15] Lawrence Stewart, Francis Bach, Quentin Berthet, and Jean-Philippe Vert. Regression as classification:

Influence of task formulation on neural network features. In International Conference on Artificial
Intelligence and Statistics, pages 11563–11582. PMLR, 2023.

[16] Gezheng Xu, Qi Chen, Qiuhao Zeng, Charles Ling, and Boyu Wang. Discretized density-guided source-

free domain adaptation for regression. In Proceedings of the 43rd International Conference on Machine
Learning, 2026.

[17] Peter J Rousseeuw and Christophe Croux. Alternatives to the median absolute deviation. Journal of the

American Statistical association, 88(424):1273–1283, 1993.

[18] Hicham Janati. Advances in Optimal transport and applications to neuroscience. PhD thesis, Institut

Polytechnique de Paris, 2021.

[19] Zhifei Zhang, Yang Song, and Hairong Qi. Age progression/regression by conditional adversarial autoen-

coder. In IEEE Conference on Computer Vision and Pattern Recognition (CVPR). IEEE, 2017.

11
```

## PDF Page 012

```text
[20] Albert Clapés, Ozan Bilici, Dariia Temirova, Egils Avots, Gholamreza Anbarjafari, and Sergio Escalera.

From apparent to real age: gender, age, ethnic, makeup, and expression bias analysis in real age estimation.
In Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition Workshops, pages
2373–2382, 2018.

[21] Gabriele Fanelli, Matthias Dantone, Juergen Gall, Andrea Fossati, and Luc Van Gool. Random forests for

real time 3d face analysis. International journal of computer vision, 101(3):437–458, 2013.

[22] Safwan S Halabi, Luciano M Prevedello, Jayashree Kalpathy-Cramer, Artem B Mamonov, Alexander

Bilbily, Mark Cicero, Ian Pan, Lucas Araújo Pereira, Rafael Teixeira Sousa, Nitamar Abdala, et al. The
rsna pediatric bone age machine learning challenge. Radiology, 290(2):498–503, 2019.

[23] Ewa Pietka, Arkadiusz Gertych, Sylwia Pospiech, Fei Cao, HK Huang, and Vicente Gilsanz. Computer-

assisted bone age assessment: Image preprocessing and epiphyseal/metaphyseal roi extraction. IEEE
transactions on medical imaging, 20(8):715–729, 2001.

[24] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition.

In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 770–778, 2016.

[25] Gao Huang, Zhuang Liu, Laurens Van Der Maaten, and Kilian Q Weinberger.
Densely connected
convolutional networks. In Proceedings of the IEEE conference on computer vision and pattern recognition,
pages 4700–4708, 2017.

[26] Wen-Xin Zhou, Koushiki Bose, Jianqing Fan, and Han Liu. A new perspective on robust m-estimation:

Finite sample theory and applications to dependence-adjusted multiple testing. Annals of statistics,
46(5):1904, 2018.

[27] Qiang Sun, Wen-Xin Zhou, and Jianqing Fan. Adaptive huber regression. Journal of the American

Statistical Association, 115(529):254–265, 2020.

[28] Vladimir Spokoiny. Parametric estimation. finite sample theory. The Annals of Statistics, pages 2877–2909,

2012.

[29] Filippo Santambrogio. Optimal transport for applied mathematicians. Springer, 2015.

[30] Thibault Séjourné, Gabriel Peyré, and François-Xavier Vialard. Unbalanced optimal transport, from theory

to numerics. Handbook of Numerical Analysis, 24:407–471, 2023.

[31] Roman Vershynin. High-dimensional probability: An introduction with applications in data science,

volume 47. Cambridge university press, 2018.

[32] Roman Vershynin. Introduction to the non-asymptotic analysis of random matrices. arXiv preprint

arXiv:1011.3027, 2010.

[33] Soroosh Shafieezadeh-Abadeh, Daniel Kuhn, and Peyman Mohajerin Esfahani. Regularization via mass

transportation. Journal of Machine Learning Research, 20(103):1–68, 2019.

[34] Grace Y. Yi, Aurore Delaigle, and Paul Gustafson, editors. Handbook of Measurement Error Models.

Chapman and Hall/CRC, 2021.

[35] Nancy Reid, Cristiano Varin, and Grace Y. Yi. Likelihood and Its Extensions. Monographs on Statistics

and Applied Probability. Chapman and Hall/CRC, 2026.

[36] Pingbo Hu. Statistical Learning of Noisy Data: Classification and Causal Inference with Measurement

Error and Missingness. PhD thesis, The University of Western Ontario, 2024.

[37] Jingyu Cui. Multivariate Regression Analysis for Data with Measurement Error, Missing Values, and/or

Sparsity Structures. PhD thesis, The University of Western Ontario, 2023.

[38] Junhan Fang and Grace Y. Yi. Regularized matrix-variate logistic regression with response subject to

misclassification. Journal of Statistical Planning and Inference, 217:106–121, 2022.

[39] Grace Y. Yi, Yanyuan Ma, Donna Spiegelman, and Raymond J. Carroll. Functional and structural methods

with mixed measurement error and misclassification in covariates. Journal of the American Statistical
Association, 110(510):681–696, 2015.

[40] Grace Y. Yi, Ying Yan, Xiaomei Liao, and Donna Spiegelman. Parametric regression analysis with

covariate misclassification in main study/validation study designs. The International Journal of Biostatistics,
15(1):20170002, 2019.

12
```

## PDF Page 013

```text
[41] Jingyu Cui and Grace Y. Yi. Multivariate regression with measurement error: bias analysis and estimation.

Journal of Nonparametric Statistics, 37(4):1257–1297, 2025.

[42] Jingyu Cui and Grace Y. Yi. Variable selection in multivariate regression models with measurement error

in covariates. Journal of Multivariate Analysis, 202:105299, 2024.

[43] Grace Y. Yi, Xianming Tan, and Runze Li. Variable selection and inference procedures for marginal

analysis of longitudinal data with missing observations and covariate measurement error. The Canadian
Journal of Statistics, 43(4):498–518, 2015.

[44] Li-Pang Chen and Grace Y. Yi. Analysis of noisy survival data with graphical proportional hazards

measurement error models. Biometrics, 77(3):956–969, 2021.

[45] Baojiang Chen, Ao Yuan, and Grace Y. Yi. Variable selection for proportional hazards models with high-

dimensional covariates subject to measurement error. The Canadian Journal of Statistics, 49(2):397–420,
2021.

[46] Li-Pang Chen and Grace Y. Yi. Model selection and model averaging for analysis of truncated and censored

data with measurement error. Electronic Journal of Statistics, 14(2):4054–4109, 2020.

[47] Pingbo Hu and Grace Y. Yi. Addressing label noise in causation classification via kernel embeddings.

Statistica Sinica, 37(2), 2027.

[48] Yuan Bian, Grace Y. Yi, and Wenqing He. Empirical investigations of boosting with pseudo-outcome

imputation for missing responses. Statistics and Computing, 35(2):40, 2025.

[49] Yuan Bian, Grace Y. Yi, and Wenqing He. A unified framework of analyzing missing data and variable

selection using regularized likelihood. Computational Statistics & Data Analysis, 194:107919, 2024.

[50] Li Yi, Gezheng Xu, Pengcheng Xu, Jiaqi Li, Ruizhi Pu, Charles Ling, A. Ian McLeod, and Boyu Wang.

When source-free domain adaptation meets learning with noisy labels. In International Conference on
Learning Representations, 2023.

[51] Gezheng Xu, Li Yi, Pengcheng Xu, Jiaqi Li, Ruizhi Pu, Changjian Shui, A. Ian McLeod, Boyu Wang,

and Charles Ling. Unraveling the mysteries of label noise in source-free domain adaptation: Theory and
practice. IEEE Transactions on Pattern Analysis and Machine Intelligence, 47(5):4007–4023, 2025.

[52] Gezheng Xu, Hui Guo, Li Yi, Charles Ling, Boyu Wang, and Grace Y. Yi. Revisiting source-free

domain adaptation: a new perspective via uncertainty control. In International Conference on Learning
Representations, 2025.

[53] Ruiyi Fang, Bingheng Li, Jingyu Zhao, Ruizhi Pu, Qiuhao Zeng, Gezheng Xu, Charles Ling, and Boyu

Wang. Homophily enhanced graph domain adaptation. In Proceedings of the 42nd International Conference
on Machine Learning, 2025.

[54] Ruiyi Fang, Jingyu Zhao, Shuo Wang, Ruizhi Pu, Bingheng Li, Jiale Cai, Zhihao Li, Zihao Jing, Jian

Zhu, Song Tang, Charles Ling, and Boyu Wang. SAGA: Structural aggregation guided alignment with
dynamic view and neighborhood order selection for multiview graph domain adaptation. In International
Conference on Learning Representations, 2026.

[55] Ruiyi Fang, Changhong Chen, Qiang Wang, Charles Ling, Boyu Wang, and Hong Zhang. Transfer learning

with graph neural networks to predict polymer solubility parameters. npj Computational Materials,
12(1):256, 2026.

[56] Yuan Bian, Yu Shi, Hui Guo, Grace Y. Yi, and Wenqing He. Physician effects in critical care: A causal

inference approach through propensity weighting with parametric and super learning methods. Journal of
Data Science, 23(1):130–148, 2025.

[57] Grace Y. Yi and Li-Pang Chen. Estimation of the average treatment effect with variable selection and

measurement error simultaneously addressed for potential confounders. Statistical Methods in Medical
Research, 32(4):691–711, 2023.

[58] Pingbo Hu and Grace Y. Yi. Inference about separable causal effects with longitudinal bivariate ordinal

responses with missingness and censoring. Statistics in Medicine, 45(3–5):e70320, 2026.

[59] Yuan Bian, Xingche Guo, and Yuanjia Wang. Joint modeling for learning decision-making dynamics in

behavioral experiments. The Annals of Applied Statistics, 19(4):3372–3393, 2025.

13
```

## PDF Page 014

```text
[60] Zhihao Li, Jiale Cai, Gezheng Xu, Hao Zheng, Qiuyue Li, Fan Zhou, Shichun Yang, Charles Ling, and

Boyu Wang. Versatile transferable unlearnable example generator. In Advances in Neural Information
Processing Systems, 2025.

[61] Zhihao Li, Gezheng Xu, Jiale Cai, Ruiyi Fang, Di Wu, Qicheng Lao, Charles Ling, and Boyu Wang. When

priors backfire: On the vulnerability of unlearnable examples to pretraining. In International Conference
on Learning Representations, 2026.

[62] Jiale Cai, Gezheng Xu, Zhihao Li, Ruiyi Fang, Ruizhi Pu, Di Wu, Qicheng Lao, Charles Ling, and Boyu

Wang. FUSE: Full-spectrum unlearnable examples via spectral equalization. In Proceedings of the 43rd
International Conference on Machine Learning, 2026.

[63] Lenaic Chizat, Edouard Oyallon, and Francis Bach. On lazy training in differentiable programming.

Advances in neural information processing systems, 32, 2019.

[64] Arthur Jacot, Franck Gabriel, and Clément Hongler. Neural tangent kernel: Convergence and generalization

in neural networks. Advances in neural information processing systems, 31, 2018.

[65] Tongzhou Wang and Phillip Isola. Understanding contrastive representation learning through alignment

and uniformity on the hypersphere. In International conference on machine learning, pages 9929–9939.
PMLR, 2020.

[66] Nikunj Saunshi, Orestis Plevrakis, Sanjeev Arora, Mikhail Khodak, and Hrishikesh Khandeparkar. A

theoretical analysis of contrastive unsupervised representation learning. In International conference on
machine learning, pages 5628–5637. PMLR, 2019.

14
```

## PDF Page 015

```text
Appendix: Theoretical Derivations, Implementation Details,

and Additional Experiments

A
Technical Details

Using [26], [27], and [28], we establish Theorem 4.2 under suitable regularity conditions. We first
present additional notations and preliminary results, then we identify regularity conditions, and finally,
we prove Theorem 4.2.

Notations.
Let R≥0 denote the set of all nonnegative real values, and let 1(·) represent the indicator
function. For any positive integer K, we denote [K] ≜{1, . . . , K}. For any set Ω⊆Rm, where m
is a positive integer, let P(Ω) denote the set of all Borel probability measures on Ω, and let M+

q (Ω)
denote the set of finite nonnegative Borel measures on Ωwith finite q-th moments for q ≥1. We
further define Pq(Ω) = P(Ω) ∩M+

q (Ω) as the set of probability measures with finite q-th moments.
For two vectors a, a′ ∈Rm, we use ⟨a, a′⟩to denote their dot product. For vector a = (a1, ..., ap)⊤

j=1 |aj|q)1/q if 1 ≤q < ∞, and
∥a∥∞= maxj |aj| if q = +∞. For any norm ∥·∥on Rm, we use ∥·∥∗to denote its dual norm, defined
as ∥a∥∗= sup {⟨a, a′⟩: ∥a′∥≤1}. For a proper, closed, convex function f : Rm →R ∪{+∞}, its
convex conjugate (Fenchel conjugate) is defined as f ∗(s) = supa∈Rm {⟨s, a⟩−f(a)}. The Lipschitz
modulus of a function h : Ω→R is denoted by Lip(h) = supa̸=a′ |h(a)−h(a′)|

and q ∈[1, +∞], the Lq norm of a is defined as ∥a∥q = (�p

∥a−a′∥
.

Let Sm−1 ≜{u ∈Rm : ∥u∥2 = 1}, where ∥u∥2 denotes the L2 norm for the vector u. For an m×m
matrix V , we use ∥V ∥2 to denote its spectral norm, defined as ∥V ∥2 = supu∈Sm−1 ∥V u∥2. For V
having real eigenvalues, let λ1(V ), . . . , λm(V ) denote its eigenvalues with λ1(V ) ≥. . . ≥λm(V ),
and use λmin(V ) and λmax(V ) to stress the smallest and largest eigenvalues of V , respectively. We
write V ≻0 (or V ⪰0) if V is a positive (or semipositive) definite matrix.

A.1
Preliminaries

Definition A.1 (OT, Kantorovitch formulation, 29). Let Ωdenote a compact metric space equipped
with a non-negative cost function 𝒸: Ω× Ω→R≥0. For any P1, P2 ∈P(Ω), the optimal transport
cost between P1 and P2 is defined as

�

OT(P1, P2) ≜
inf
Π∈Cpl(P1,P2)

𝒸(u1, u2)dΠ(u1, u2),
(A.1)

Ω×Ω

where Cpl(P1, P2), commonly referred to as transport plans, denotes the set of couplings between
P1 and P2, i.e., probability measures on Ω× Ωwith marginals P1 and P2. Any minimizer Π∗∈
Cpl(P1, P2) of (A.1) is called an optimal transport plan between P1 and P2.
Definition A.2 (UOT, 30). Consider the setup in Definition A.1. For any P1, P2 ∈P(Ω) and
γ, γ′ > 0, the entropy-regularized unbalanced optimal transport cost between P1 and P2 is defined
as

�

UOTγ′

γ (P1, P2) ≜
inf
Π∈M+

𝒸(u1, u2)dΠ(u1, u2)

2 (Ω×Ω)

Ω×Ω

+ γKL(Π1∥P1) + γKL(Π2∥P2)

+ γ′KL(Π∥P1 ⊗P2),

where Π1 and Π2 denote the first and second marginal distributions of Π, respectively, KL(·∥·) is the
Kullback–Leibler (KL) divergence, and P1 ⊗P2 is the product measure of P1 and P2. When γ′ = 0,
we write the UOT cost as UOTγ(P1, P2).
Remark A.3. Unlike balanced OT in Definition A.1, which enforces exact marginal matching and is
therefore sensitive to outliers, UOT relaxes these hard constraints into a soft alignment, penalizing
large deviations while permitting controlled mass mismatch. This flexibility allows the transport plan
to deviate from the original marginals, effectively downweighting outliers and improving robustness.
Lemma A.4 ([26]). For any positive integer d ≥1 and convex loss function ℓ: Rd →R, let
Dℓ(β1, β2) ≜ℓ(β1) −ℓ(β2) −⟨∇ℓ(β2), β1 −β2⟩and ¯Dℓ(β1, β2) ≜Dℓ(β1, β2) + Dℓ(β2, β1) for
β1, β2 ∈Rd. Then, for any βη ≜β1 + η(β2 −β1) with η ∈[0, 1], ¯Dℓ(β1, βη) ≤η¯Dℓ(β1, β2).

15
```

[EXTRACTION_LIMITATION: physical PDF page 015: 3 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
Lemma A.5. Let A, B ∈Rm1×m2, with m1 and m2 denoting two positive integers. Then the
following results hold.

(i) ∥A∥2 = supu∈Sm2−1 ∥Au∥2 = supu∈Sm1−1,v∈Sm2−1 u⊤Av; ∥A∥2

2 = ∥A⊤A∥2 =
λmax(A⊤A). Specifically, for a vector a ∈Rm1, we have ∥a∥2 = supu∈Sm1−1 u⊤a.

(ii) If m1
=
m2
=
m and A is symmetric, then supu∈Sm−1 u⊤Au
=
λmax(A)
and infu∈Sm−1 u⊤Au
=
λmin(A).
Additionally, ∥A∥2
=
max1≤i≤m |λi(A)|
=
max{|λmax(A)|, |λmin(A)|}.

(iii) (Weyl’s inequality) If m1 = m2 = m and A and B are symmetric, then

• λi+j−1(A + B) ≤λi(A) + λj(B) with 1 ≤i, j, i + j −1 ≤m;
• λi(A) + λj(B) ≤λi+j−m(A + B) with 1 ≤i, j, i + j −m ≤m.

In particular, λmin(A + B) ≥λmin(A) + λmin(B), and λmax(A + B) ≤λmax(A) +
λmax(B).

Lemma A.6 (Modified from Corollaries 1.12 and 1.13 in [28]). Let ζ denote a random vector in Rm.
Assume that there exist matrix V0 ∈Rm×m and constant g > 0 such that

�
t u⊤ζ

�
exp

��
≤t2/2, |t| ≤g.
(A.2)

sup
u∈Rm log E

∥V0u∥2

Let D0 ∈Rm×m denote a given positive definite matrix, and define B ≜D−1/2

0
V0D−1/2

0
.
Let m ≜tr(B2) and v ≜

�
2tr(B4), and assume g ≥
√

2m.
Denote c1 ≜g2/(m + g2),
c2 ≜

�
m + g2, and c4 ≜
1
2
�
c3c2 + log det(Im −c1B2)

�
g2/c2

1 −m/c1 =
�
m + g2, c3 ≜c1c2 =

�
g2 −c1m = g2/

�
. Then

(a) for any x ≤c4,

0 ζ∥2
2 ≥𝒽1(x, B)
�
≤2e−x + 8.4e−c4,

P

�
∥D−1

where

√

�
m +

2xv,
x ≤v/18,
m + 6x,
v/18 < x ≤c4.

𝒽1(x, B) ≜

(b) for any x > c4,

P

0 ζ∥2
2 ≥𝒽2(x, B)
�
≤8.4e−x,

�
∥D−1

where 𝒽2(x, B) ≜|c2 + 2(x −c4)/c3|2.

Lemma A.7 (Sub-gaussian properties; [31], Proposition 2.5.2). For j = 1, . . . , 5, let Kj denote
positive constants that may differ from each other by at most an absolute constant factor. Let ζ be a
random variable. Then the following statements are equivalent:

(i) Tail probability: P(|ζ| ≥t) ≤2 exp(−t2/K2

1) for all t ≥0.

(ii) Moment bound: ∥ζ∥Lp≜{E(|ζ|p)}1/p ≤K2√p for all p ≥1.

(iii) Bound
for
the
moment
generating
function:
E{exp(t2ζ2)}
≤
exp(K2

3t2) for all t with |t| ≤
1
K3 .

(iv) Bound for a special moment generating function: E{exp(ζ2/K2

4)} ≤2.

Moreover, if Eζ = 0 then properties (i)–(iv) are also equivalent to the following one:

(v) Bound for the moment generating function: E{exp(tζ)} ≤exp(K2

5t2) for all t ∈R.

Definition A.8 (Sub-Gaussian random variables and vectors).

16
```

[EXTRACTION_LIMITATION: physical PDF page 016: 16 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
(i) [[31], Definition 2.5.6] A random variable ζ satisfying one of the statements from (i) to

(iv) in Lemma A.7 is called a sub-gaussian random variable. The sub-gaussian norm of ζ,
denoted ∥ζ∥ψ2, is defined to be the smallest possible K4 in statement (iv), i.e.,

�
t > 0 : E exp(ζ2/t2) ≤2

∥ζ∥ψ2 = inf

�
.

Here, the notation ψ2 comes from the Orlicz function ψα(x) = exp(xα) −1 with α = 2,
which is commonly used to characterize sub-Gaussian tail behavior.

(ii) [[31], Definition 3.4.1] A random vector ζ in Rm is called sub-Gaussian if for any u ∈Rm,

⟨ζ, u⟩is a sub-Gaussian random variable. The sub-Gaussian norm of ζ is defined as

∥ζ∥ψ2 =
sup
u∈Sm−1 ∥⟨ζ, u⟩∥ψ2.

Lemma A.9 ([31], (4.22); [32], Remark 5.40). Assume that A is an m × d matrix whose rows Aj
are independent sub-gaussian random vectors in Rd, with second moment matrix ΣA = E(AjA⊤

j )
for j ∈[m]. Then for every w ≥0, with probability at least 1 −2e−C1w2,

����
1
mA⊤A −ΣA

����
2
≤max(ϵ, ϵ2), with ϵ = C2

�
d
m +
w
√m,

where C1 and C2 are positive constants depending only on the subgaussian norms of the rows.

Lemma A.10 (Conjugacy of infimal convolution). Let f and g be proper, lower semicontinuous,
convex functions on R. Their infimal convolution is defined by

(f□g)(x) = inf

x′∈R{f(x′) + g(x −x′)}.

Then the following hold:

(i) (Dual identity) For any proper convex f and g such that f□g is proper,

(f□g)∗= f ∗+ g∗.

(ii) (Primal recovery) If in addition f□g is lower semicontinuous, for instance if int(dom f) ∩

dom g̸ = ∅, then by the biconjugate theorem,

f□g = (f ∗+ g∗)∗.

(iii) (Converse) If h is proper, lower semicontinuous, convex and h∗= f ∗+ g∗, then h = f□g.

Lemma A.11 (Smoothness–strong convexity duality). Let f : R →R ∪{+∞} be a proper, lower
semicontinuous, convex function. Then f has L-Lipschitz gradient if and only if f ∗is 1

L-strongly
convex, i.e.,

f ∗(tw + (1 −t)w′) ≤tf ∗(w) + (1 −t)f ∗(w′) −1

2Lt(1 −t)(w −w′)2,
∀w, w′ ∈R, t ∈[0, 1].

Equivalently, the function w �→f ∗(w) −
1
2Lw2 is convex.

Lemma A.12 (Quadratic infimal convolution criterion). Let q(x) = x2/2, and let ρ be a proper,
lower semicontinuous, convex, and differentiable function whose derivative is 1-Lipschitz. Then

ψ(w) := ρ∗(w) −q∗(w) = ρ∗(w) −1

2w2

is convex. Consequently, defining ϕ := ψ∗, we have

�1
2ξ2 + ϕ(ν −ξ)
�
.

ρ(ν) = inf

ξ∈R

Moreover, ϕ is uniquely determined in the class of proper lower semicontinuous convex functions.

17
```

[EXTRACTION_LIMITATION: physical PDF page 017: 14 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
Proof. Since ρ is proper, lower semicontinuous, convex, and has 1-Lipschitz derivative, Lemma A.11
(with L = 1) implies that ρ∗is 1-strongly convex, i.e., the function w �→ρ∗(w) −1

2w2 is convex.
Since q∗(w) = 1

2w2, this shows that ψ = ρ∗−q∗is convex.

As ρ∗is proper and lower semicontinuous, and q∗is continuous and finite-valued, it follows that ψ is
also proper and lower semicontinuous. Define ϕ := ψ∗. Then ϕ is proper, lower semicontinuous, and
convex. By the Fenchel–Moreau theorem,

ϕ∗= ψ∗∗= ψ = ρ∗−q∗.

Hence,

q∗+ ϕ∗= ρ∗.

Applying Lemma A.10(iii) yields

ρ = q□ϕ,

which gives the desired representation.

Finally, since ϕ∗= ρ∗−q∗is uniquely determined by ρ, the function ϕ is uniquely determined (as a
proper lower semicontinuous convex function) via the conjugacy relation.

Lemma A.13. Under Assumption 4.1, ℓτ(·) defined in (3) is convex.

Proof. Since ℓτ(·) is an even function, its derivative ℓ′

τ(·) is odd. It therefore suffices to show that ℓ′

τ
is non-decreasing on [0, ∞) and that ℓ′

τ is non-decreasing on all
of R.

τ(0) = 0, as these together imply ℓ′

For ν ≥0,




ν,
0 ≤ν ≤τ,
τ
ℓ′(τ)ℓ′(ν),
ν > τ.

ℓ′

τ(ν) =



We have ℓ′

τ(0) = 0, and the derivative is continuous at ν = τ since

τ
ℓ′(τ)ℓ′(τ) = τ.

τ(ν) = ν is non-decreasing. On (τ, ∞), since ℓis convex by Assumption 4.1, ℓ′ is
non-decreasing, and hence ℓ′

On [0, τ), ℓ′

τ(ν) =
τ
ℓ′(τ)ℓ′(ν) is also non-decreasing. Continuity at τ then ensures
ℓ′

τ is non-decreasing on all of [0, ∞), and therefore on R. Hence ℓτ(·) is convex.

A.2
Regularity Conditions

(i) The zero-mean error variables ε′ and ε′′ in models (1) and (2) are independent and also

independent of X. Without loss of generality, we assume E(ε′2) = E(ε′′2) = 1.

(ii) Let ¯ς2(X) ≜1 + Eε′ �

�
. Assume that α1 ≜E{¯ς2+ι1(X)} < ∞
for some ι1 > 0 and denote σ2 ≜E{¯ς2(X)}.

ς2(X, ⟨φ(X), θ∗

reg⟩+ ε′)|X

(iii) For Z = φ(X) defined in Section 4, let Σ ≜E(ZZ⊤) and ν∗≜ε′ + ς(X, Y)ε′′. Assume

that Σ is strictly positive definite, and let ζ ≜Σ−1/2Z. We assume the following conditions.

(a) ζ is a sub-Gaussian random vector. Denote by K(ζ)

j
, 1 ≤j ≤4, the constants

associated with ζ in Lemma A.7 (i)–(iv), and let α2 ≜min1≤j≤4 K(ζ)

j
.

(b) There exists a constant κ ≥0 such that |ν∗|κζ is a sub-Gaussian random vector. Denote

by K(κ)

j
, 1 ≤j ≤4, the constants associated with |ν∗|κζ in Lemma A.7 (i)–(iv), and

let α3 ≜min1≤j≤4 K(κ)

j
.

18
```

[EXTRACTION_LIMITATION: physical PDF page 018: 3 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
A.3
Distributionally Robust Extension

In this subsection, we examine a distributionally robust optimization (DRO) perspective on learning
with noisy labels. Instead of minimizing the empirical risk ℜτ

reg(θreg) under the empirical distribution
�P † defined in Section 4.1, we consider the worst-case risk over a neighborhood of distributions:

ℜτ,ρ

E(Z,�Y)∼Q

�
ℓτ(⟨Z, θreg⟩−�Y)

�
,
(A.3)

reg (θreg) =
sup
Q∈Γρ( �
P †)

where ℓτ(·) is defined in (3), and

Γρ( �P †) =

�
Q ∈P(Z × Y) : 𝒹(Q, �P †) ≤ρ

�
,
(A.4)

denotes an ambiguity set centered at �P †, where 𝒹is a discrepancy metric between probability
measures and ρ > 0 controls the size of the uncertainty set. This formulation captures distributional
perturbations arising from label noise.

We construct Γρ( �P †) using an optimal transport (OT) discrepancy, which is given in Definition A.1.
Specifically, let the cost function 𝒸: Ω× Ω→R+ be defined as 𝒸(u1, u2) = ∥u1 −u2∥for a
norm ∥· ∥on Ω= Z × Y. Under this choice, the DRO problem in (A.3) admits the following dual
reformulation.
Lemma A.14 (33). Assume that ℓτ(·) is convex and L-Lipschitz continuous. Then, infθreg ℜτ,ρ

reg (θreg)
is equivalent to the following optimization problem:

�

�

E(Z,�Y)∼�
P †

�
ℓτ

�
⟨Z, θreg⟩−�Y

��
+ ρLip(ℓτ)∥(θ⊤

reg, −1)⊤∥∗

inf
θreg

,

where Lip(ℓτ) denotes the Lipschitz modulus of the loss function ℓτ, and ∥· ∥∗represents the dual
norm of ∥· ∥.

Lemma A.14 establishes an exact regularized reformulation of the DRO problem (A.3) under its
stated conditions. In particular, when ℓ(t) = t, the piecewise loss ℓτ reduces to the Huber loss with
threshold τ, which is globally Lipschitz continuous with Lip(ℓτ) = τ. For more general choices of ℓ,
however, ℓτ need not be globally Lipschitz, and the equivalence in Lemma A.14 does not necessarily
apply. For example, if the norm ∥· ∥in the cost function 𝒸is set to the Lq norm for any 1 < q < ∞,
then the corresponding dual norm ∥· ∥∗is the Lq′ norm with 1/q + 1/q′ = 1. In particular, when
q = 2, both norms ∥· ∥and ∥· ∥∗are identical to the L2 norm.

Motivated by the connection between DRO and regularization, we consider the following ridge-
regularized empirical objective:

N
�

reg (θreg) ≜1

ℓτ(⟨Zi, θreg⟩−�Yi) + λ

ℜτ,λ

2 ∥θreg∥2
2,
(A.5)

N

i=1

where λ≥0 is a regularization parameter. Unlike the exact dual-norm regularization in Lemma A.14,
the squared L2 penalty in (A.5) is adopted as a DRO-motivated regularization choice. Let �θτ,λ

reg denote
a minimizer of (A.5). The following result establishes statistical guarantees for this ridge-regularized
estimator under the general conditions of Theorem 4.2. When λ = 0, it recovers Theorem 4.2.

�
d+s

Theorem A.15. Assume that the conditions in Theorem 4.2 hold and that λ ≤𝒞3

N for some
constant 𝒞3 > 0. Then,

�
d+s

N for some constant 𝒞† > 0;

(i) with probability at least 1 −5e−s, ∥�θτ,λ

reg −θ∗

reg∥Σ ≤𝒞†

(ii) with probability at least 1 −7e−s, for any future input Xnew with feature Znew ≜φ(Xnew),

the associated prediction error satisfies: err ≜

���⟨Znew, �θτ,λ
reg ⟩−⟨Znew, θ∗

���≤𝒞‡
�
ds+s2

reg⟩

N
for some constant 𝒞‡ > 0.

19
```

[EXTRACTION_LIMITATION: physical PDF page 019: 35 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 020

```text
A.4
Proof of Theorem A.15 (i) (Theorem 4.2 (i))

Since the DRO-induced empirical risk in (A.5) reduces to the empirical risk in (4) when λ = 0, the
corresponding minimizer �θτ,λreg reduces to �θτreg. Hence, it suffices to prove Theorem A.15 (i) only.

Recall that in Section 4.1, with a fixed feature extractor φ(·), the data are assumed to follow the
generative mechanism specified by (1) and (2), together with the setup at the beginning of Section 4.1:

Y = ⟨Z, θ∗

reg⟩+ ε′
(A.6)

�Y = Y + ς(X, Y)ε′′
(A.7)

We consider the piecewise loss ℓτ in (3) and rewrite the DRO-induced empirical risk in (A.5) as:

N
�

L(θreg) ≜1

ℓτ(|νi|) + λ

2 ∥θreg∥2
2

N

i=1

N
�

= 1

�1
2ν2
i 1(|νi| ≤τ) +
τ
ℓ′(τ) {ℓ(|νi|) −ℓ(τ)} 1(|νi| > τ)

�
+ λ

2 ∥θreg∥2
2,
(A.8)

N

i=1

where νi ≜�Yi −⟨Zi, θreg⟩. Additionally,

N
�

∇L(θreg) = −1

sgn(νi)ℓ′

τ(|νi|)Zi + λθreg;
(A.9)

N

i=1

N
�

∇2L(θreg) = 1

ℓ′′

τ(|νi|)ZiZ⊤+ λId×d,
(A.10)

N

i=1

where sgn(·) denotes the sign function, defined as sgn(x) = 1 if x > 0, sgn(x) = −1 if x < 0, and
sgn(0) = 0; Id×d representing the d × d identity matrix; and

τ(|νi|) ≜|νi|1(|νi| ≤τ) + τℓ′(|νi|)

ℓ′

ℓ′(τ)
1(|νi| > τ)

≤|νi|1(|νi| ≤τ) + min(|νi|, τ|νi|κ

ℓ′(τ) );
(A.11)

τ(|νi|) ≜1(|νi| ≤τ) + τℓ′′(|νi|)

ℓ′′

ℓ′(τ)
1(|νi| > τ),
(A.12)

where the inequality in (A.11) follows from τℓ′(|νi|)

ℓ′(τ)
≤|νi| for |νi| > τ, which is implied by the

assumption in Theorem A.15 that ℓ′(t)

t
is nonincreasing for t ≥τ, together with the assumption
ℓ′(t) ≤tκ for t > τ in Theorem A.15.

For η ∈(0, 1), let �θτ,λ

reg (η) ≜θ∗

reg + η(�θτ,λ

reg −θ∗

reg) denote an “intermediate” estimator of θ∗

reg. Then,
�
∇L(�θτ,λ

reg (η)) −∇L(θ∗

reg), �θτ,λ

reg (η) −θ∗

�
≤η

�
∇L(�θτ,λ

reg ) −∇L(θ∗

reg), �θτ,λ

reg −θ∗

�

reg

reg

= η

�
−∇L(θ∗

reg), �θτ,λ

reg −θ∗

�

reg

= −

�
∇L(θ∗

reg), �θτ,λ

reg (η) −θ∗

�
,
(A.13)

reg

where the first step is due to Lemma A.4 and Lemma A.13, the second step holds since �θτ,λ

reg is a
minimizer of L(θreg), and the last step comes from the definition of �θτ,λ

reg (η).

Next, we examine the left-hand side of (A.13). By the mean value theorem, there exists a con-
vex combination of �θτ,λ

reg (η) and θ∗

reg, denoted by �θτ,λ

reg (η), such that ∇L(�θτ,λ

reg (η)) −∇L(θ∗

reg) =

∇2L(�θτ,λ

�
. Therefore, using Σ ≜E(ZZ⊤) and Lemma A.5 (ii), we obtain
�
∇L(�θτ,λ

�
�θτ,λ
reg (η) −θ∗

reg (η))

reg

reg (η)) −∇L(θ∗

reg), �θτ,λ

reg (η) −θ∗

�

reg

�⊤
∇2L(�θτ,λ

�
�θτ,λ
reg (η) −θ∗

�
�θτ,λ
reg (η) −θ∗

�

=

reg (η))

reg

reg

20
```

[EXTRACTION_LIMITATION: physical PDF page 020: 46 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 021

```text
��⊤�
Σ−1/2∇2L(�θτ,λ

�
Σ1/2 �

�θτ,λ
reg (η) −θ∗

reg (η))Σ−1/2��

Σ1/2 �

�θτ,λ
reg (η) −θ∗

��

=

reg

reg

����
2

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

2 λmin
�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

≥

,
(A.14)

reg

which identifies a lower bound of the right-hand side of (A.13).

On the other hand, using Σ and the Cauchy–Schwarz inequality, the right-hand side of (A.13) is
upper bounded as:

�
∇L(θ∗

reg), �θτ,λ

reg (η) −θ∗

���
�
∇L(θ∗

�⊤�
�θτ,λ
reg (η) −θ∗

����

−

�
=

reg)

reg

reg

����
�
Σ−1/2∇L(θ∗

�⊤
Σ1/2 �

�����

=

reg)

�θτ,λ
reg (η) −θ∗

reg

���Σ−1/2∇L(θ∗
reg)

���
2

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

����
2 ,
(A.15)

≤

reg

reg), �θτ,λ

where the first step holds since −

�
admits a positive lower bound. Specifi-
cally, it is lower bounded by (A.13), which in turn is strictly positive by (A.14).

�
∇L(θ∗

reg (η) −θ∗

reg

Comparing (A.14) and (A.15) via (A.13), we obtain that

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

����
2 λmin
�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

���Σ−1/2∇L(θ∗
reg)

���
2 .
(A.16)

≤

reg

��Σ−1/2∇L(θ∗
reg)

��
2 in (A.16).

Step 1: Upper bounding

By the triangle inequality,

��
2 is upper bounded as:
���Σ−1/2∇L(θ∗
reg)

��Σ−1/2∇L(θ∗
reg)

���
2 ≤
���Σ−1/2E
�
∇L(θ∗

����
2
�
��
�
(I)

���Σ−1/2 �
∇L(θ∗

�����
2
�
��
�
(II)

reg)

+

reg) −E

�
∇L(θ∗

reg)

.

(A.17)

Step 1.1: Examining (I).

For i ∈[n], letting ζi ≜Σ−1/2Zi and ν∗

i = �Yi −⟨Zi, θ∗

reg⟩. Then by (A.6) and (A.7), ν∗

i =
�Yi −⟨Zi, θ∗
reg⟩= ε′

i + ς(Xi, Yi)ε′′

i , yielding that E(ν∗

i ) = 0 and E(ν∗

i ζi) = 0. By (A.9), we have

�����−1
N

�����
2

N
�

E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi

�
+ λΣ−1/2θ∗

(I) =

reg

i=1

�����−1
N

N
�

������
2
+ λ∥Σ−1/2θ∗

�
sgn(ν∗

E

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi

≤

reg∥2

i=1

�

N
�

�
�

−1

E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi

+ λ∥Σ−1/2θ∗

= sup

reg∥2,
(A.18)

N

u∈Sd−1

i=1

where the last step is due to Lemma A.5 (i).

For any u ∈Sd−1, we have that by (A.11),

��E
�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi

���

����E
�
sgn(ν∗

�
|ν∗

i | ≤τ)u⊤ζi + τℓ′(|ν∗

i |)
ℓ′(τ)
1(|ν∗
i | > τ)u⊤ζi

������

=

i )

i |1(|ν∗

����E
�
sgn(ν∗

�
|ν∗

i | > τ)u⊤ζi + τℓ′(|ν∗

i |)
ℓ′(τ)
1(|ν∗
i | > τ)u⊤ζi

������

i |u⊤ζi −|ν∗

i |1(|ν∗

=

i )

����E
�
−sgn(ν∗

i | −τℓ′(|ν∗

�����

�
|ν∗

i |)
ℓ′(τ)

�
1(|ν∗
i | > τ)u⊤ζi

=

i )

21
```

[EXTRACTION_LIMITATION: physical PDF page 021: 203 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 022

```text
��
|ν∗

i | −τℓ′(|ν∗

i |)
ℓ′(τ)

�
1(|ν∗
i | > τ)|u⊤ζi|

�

≤E

�τℓ′(|ν∗
i |)
ℓ′(τ)
1(|ν∗
i | > τ)|u⊤ζi|

�

=E

�
|ν∗

i |1(|ν∗

i | > τ)|u⊤ζi|

�
−E

≤E

�
|ν∗

i |1(|ν∗

i | > τ)|u⊤ζi|

�

≤τ −1E

�
ν∗2

i |u⊤ζi|

�

=τ −1E

�
¯ς2(Xi)|u⊤ζi|

�
,

where the second step follows from 1(|ν∗

i | ≤τ) + 1(|ν∗

i | > τ) = 1; the third step uses E(ν∗

i ζi) = 0
together with the decomposition ν∗

���|ν∗
i | −τℓ′(|ν∗

���=

i = sgn(ν∗

i )|ν∗

i |)
ℓ′(τ)

i |; the fourth step holds since

i | −τℓ′(|ν∗

i | > τ) ≤|ν∗

|ν∗

i |
τ ; and the final
step follows by integrating out ε′

i |)
ℓ′(τ)
if |ν∗

i | ≥τ by (A.11); the penultimate step uses 1(|ν∗

i and ε′′

i , with ¯ς2(·) defined in Condition A.2 (ii).

Furthermore, using the Cauchy–Schwarz inequality, we obtain that

��E
�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi

���≤τ −1E
�
¯ς(Xi)|¯ς(Xi)u⊤ζi|

�

�
E{¯ς2(Xi)}E {¯ς2(Xi)(u⊤ζi)2}

≤τ −1

=τ −1�

E{¯ς2(Xi)} · u⊤Σ−1/2E

�
¯ς2(Xi)ZiZ⊤

�
Σ−1/2u

i

≤σ

�
sup
u∈Sd−1

�
u⊤Σ−1/2E

�
¯ς2(Xi)ZiZ⊤

�
Σ−1/2u

�

τ

i

=σ

�
λmax(Σ−1/2E

�
¯ς2(Xi)ZiZ⊤

�
Σ−1/2)

i

τ

≜σ

τ ϖ1/2,
(A.19)

where the third step holds by the definition of ζi given at the beginning of Step 1.1, the fourth step
uses the definition of σ in Condition A.2 (ii), the fifth step is due to Lemma A.5 (ii), and the last step
arises by letting ϖ ≜λmax(Σ−1/2E

�
¯ς2(Xi)ZiZ⊤

�
Σ−1/2).

i

Combining (A.18) and (A.19) gives that the first term in (A.17) is upper bounded as:

(I) ≤σ

τ ϖ1/2 + λ∥Σ−1/2θ∗

reg∥2.
(A.20)

Step 1.2: Examining (II).

Next, we provide an upper bound on the second term (II) in (A.17).
Define ζ†
≜
−

√

reg) −E

���
1
√

N ζ†���

NΣ−1/2 �

∇L(θ∗

�
∇L(θ∗

reg)

��
. Then (II) =

2 by (A.17). By (A.9),

N
�

ζ† = 1
√

√

sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi −λ

NΣ−1/2θ∗

reg

N

i=1

�
1
√

N
�

√

�

+ E

sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi −λ

NΣ−1/2θ∗

reg

N

i=1

N
�

= 1
√

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi −E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi

��

N

i=1

N
�

≜1
√

¯ζi,
(A.21)

N

i=1

where ¯ζi ≜sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi −E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)Σ−1/2Zi

�
= sgn(ν∗

i )ℓ′

τ(|ν∗

i |)ζi −
E{sgn(ν∗

i )ℓ′

τ(|ν∗

i |)ζi}, with ζi ≜Σ−1/2Zi, as defined at the beginning of Step 1.1.

22
```

[EXTRACTION_LIMITATION: physical PDF page 022: 64 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 022. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 023

```text
To establish an upper bound for ∥ζ†∥2, we apply Lemma A.6 by verifying (A.2). Specifically, for any
u ∈Sd−1 and |t| ≤g, where g ≥

√

2d is a constant to be specified later,

N
�

�
exp

�
t
√

��

E{exp(tu⊤ζ†)} =

E

u⊤¯ζi

N

i=1

N
�

�

�2
exp

��

1 +
t
√

u⊤¯ζi + 1

�
t
√

�����
t
√

����

≤

E

u⊤¯ζi

u⊤¯ζi

N

2

N

N

i=1

N
�

�
1 + t2

2N E
��
u⊤¯ζi

�2 exp
�|t|
√

���

|u⊤¯ζi|

=

N

i=1

where the first step is due to the independence of ξi, the second step is due to the inequality
ex ≤1 + x + x2

2 e|x| for any x, and the third step holds since E(¯ζi) = 0 by the definition of ¯ζi given
after (A.21).

By the definition of ¯ζi, (A.11), and (A.19), we obtain that for u ∈Sd−1,

|u⊤¯ζi| =

��sgn(ν∗
i )ℓ′

τ(|ν∗

i |)u⊤ζi −E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi

���

≤|sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi| +

��E
�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi

���

i | ≤τ) + τ|νi|κ

i | > τ) + σ

≤τ|u⊤ζi|1(|ν∗

ℓ′(τ) |u⊤ζi|1(|ν∗

τ ϖ1/2,

and

(u⊤¯ζi)2 =

��2

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi −E

�
sgn(ν∗

i )ℓ′

τ(|ν∗

i |)u⊤ζi)

�
{ℓ′

τ(|ν∗

i |)u⊤ζi}2 + {E(ℓ′

τ(|ν∗

i |)u⊤ζi)}2�

≤2

�
ν∗2

i (u⊤ζi)2 + σ2

�
.

≤2

τ 2 ϖ

√

Consequently, for |t| ≤g with g ≥

2d and u ∈Sd−1, we can further upper bound E{exp(tu⊤ζ†)}
as:

E{exp(tu⊤ζ†)}

N
�

�

1 + t2

�σ|t|
τ

��σ2

�
exp

�τ|t|
√

�
1(|ν∗
i | ≤τ)

�

ϖ1/2

τ 2 ϖ E

|u⊤ζi|

≤

N exp

√

N

N

i=1

+ σ2

����

�
exp

�
τ|t|
ℓ′(τ)

�
1(|ν∗
i | > τ)

�
+ E

�
ν∗2

�2 exp
�τ|t|
√

τ 2 ϖ E

√

|u⊤ζi||ν∗

i |κ

�
u⊤ζi

|u⊤ζi|

i

N

N

N
�

�

1 + t2

�σ|t|
τ

��σ2

�
exp

�τ|t|
√

��

ϖ1/2

τ 2 ϖ E

|u⊤ζi|

=

N exp

√

N

N

i=1

+ σ2

����

�
exp

�
τ|t|
ℓ′(τ)

�
1(|ν∗
i | > τ)

�
+ E

�
¯ς2(Xi)

�2 exp
�τ|t|
√

τ 2 ϖ E

|u⊤ζi||ν∗

i |κ

�
u⊤ζi

|u⊤ζi|

√

N

N

�√
2(d + s)
N
ϖ1/2

N
�

�

��
(d + s)ϖ

1 + t2

�√
2σ|u⊤ζi|
��
+ E

�√
2σ|u⊤ζi||ν∗
i |κ���

�
E

�
exp

�
exp

≤

N exp

N

i=1

�
��
�
(II)-a

�2 exp
�√
2σ|u⊤ζi|
��

��

+ E

�
¯ς2(Xi)

�
u⊤ζi

,
(A.22)

�
��
�
(II)-b

where the second step holds by integrating out the noise variables ε′

i , with ¯ς2(·) given in
Section A.2 (ii), and the last step is true when τ|t|
√

i and ε′′

√

√

2σ and
τ|t|
ℓ′(τ)

N ≤

√

N ≤

2σ, which is ensured by

letting |t| ≤g =

�
2(d + s) and max(τ, τ/ℓ′(τ)) ≤σ
�
N/(d + s) as required in Theorem A.15.

23
```

[EXTRACTION_LIMITATION: physical PDF page 023: 124 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 023. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 024

```text
We next identify upper bounds of (II)-a and (II)-b in (A.22). For (II)-a with any u ∈Sd−1, we have

�√
2σ|u⊤ζi|
��
+ E

�√
2σ|u⊤ζi||ν∗
i |κ���

�
E

�
exp

�
exp

(II)-a ≤sup

v∈Sd−1

�√
2σ(v⊤ζi)
��
+ sup

�√
2σv⊤�
ζi|ν∗

v∈Sd−1 E

�
exp

v∈Sd−1 E

�
exp

i |κ���

≤sup

≤K1
(A.23)

for some constant K1 > 0, where the second step holds by the symmetry of Sd−1 and the subadditivity
of supremum, and the last step is due to the sub-Gaussian assumption in Condition A.2 (iii) and the
equivalence properties in Lemma A.7, with K1 denoting a constant depending on σ in Condition A.2
(ii), α2 in Condition A.2 (iii) (a), and α3 in Condition A.2 (iii) (b).

For (II)-b with any u ∈Sd−1, we have that

�2 exp
�√
2σ|v⊤ζi|
��

�
¯ς2(Xi)

(II)-b ≤sup

v∈Sd−1 E

�
v⊤ζi

��
E{¯ς2+ι1(Xi)}

�
2
2+ι1
�
E{(v⊤ζi)2(4/ι1+2)}

�ι1/(4+2ι1)

≤sup

v∈Sd−1

√

2σ(4/ι1 + 2)|v⊤ζi|}]
�ι1/(4+2ι1) �

�
E[exp{

�
2
2+ι1 · sup
v∈Sd−1

�ι1/(4+2ι1)

�
E{¯ς2+ι1(Xi)}

�
E{(v⊤ζi)2(4/ι1+2)}

≤

√

2σ(4/ι1 + 2)(v⊤ζi)}]
�ι1/(4+2ι1)

�
E[exp{

· sup
v∈Sd−1

≤K2,
(A.24)

for some constant K2 > 0, where the second step is due to holder’s inequality, with ι1 given in
Condition A.2 (ii), and the last step holds by Condition A.2 (ii) and the sub-Gaussian assumption
in Condition A.2 (iii), as well as the equivalence properties in Lemma A.7, with the constant K2
depending on α1, ι1, and σ in Condition A.2 (ii) and α2 in Condition A.2 (iii).

�
2(d + s) and u ∈Sd−1,

Applying (A.23) and (A.24) to (A.22), we obtain that, for |t| ≤g =

�√
2(d + s)
N
ϖ1/2

N
�

�

��(d + s)ϖ
N
K1 + K2

��

1 + t2

E{exp(tu⊤ζ†)} ≤

N exp

≤exp(K†t2/2),

i=1

�
2e
√

where K† ≜max

2ϖ1/2(ϖK1 + K2), 1.1
�
, and the last step is due to the inequality 1+x ≤ex,

along with the assumption N > d+s in Theorem A.15. Hence, K† is a constant depending on α1, ι1,
and σ in Condition A.2 (ii), α2 in Condition A.2 (iii) (a), α3 in Condition A.2 (iii) (b), and ϖ defined
after (A.19). By rescaling ζ† and g, we further obtain that, for |t| ≤¯g ≜

√

�
2K†(d + s),
and u ∈Sd−1,

K†g =

√

E

�
exp

�
tu⊤�

ζ†/

���
≤et2/2.

K†

√

Consequently, by Lemma A.6 with V0 = D0 = Id×d, we obtain that for

2d/18 < x∗≤c4,

���ζ†/
√

P

���ζ†��2
2 > K†(d + 6x∗)
�
= P

K†��2

2 > d + 6x∗�
≤2e−x∗+ 8.4e−c4,
(A.25)

where c4 =
1
2
�
¯g2 −d log d+¯g2

�
. By taking the derivative of c4 with respect to ¯g, we obtain

d

d¯g =
¯g3

that dc4

�
2K†(d + s) ≥
�
2.2(d + s), we obtain that

d+¯g2 > 0, and hence, c4 is increasing in ¯g. Therefore, since ¯g =

c4 ≥1

�
2.2(d + s) −d log
�
3.2 + 2.2s
d

��
≥1

�
2.2(d + s) −d
�
0.2 · s
d + 1.8

��
= s + 0.2d,

2

2

24
```

[EXTRACTION_LIMITATION: physical PDF page 024: 81 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 025

```text
where the second inequality holds since log(3.2 + 2.2x) ≤0.2x + 1.8 for x ≥0. By taking
x∗= s + 0.2d in (A.25), we obtain that, when d > 10, with probability at least 1 −3e−s,

��ζ†��2
2 ≤
K†(2.2d + 6s), and consequently,

�
K†(2.2d + 6s)

(II) =
1
√

��ζ†��
2 ≤

N
.
(A.26)

N

Combining (A.17), (A.20), and (A.26), we obtain that, with probability at least 1 −3e−s

�
K†(2.2d + 6s)

���
2 ≤σ
τ ϖ1/2 + λ∥Σ−1/2θ∗

���Σ−1/2∇L(θ∗
reg)

reg∥2 +

N
.
(A.27)

�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

Step 2: Lower bounding λmin

in (A.16).

Let 𝓂∗be a given constant, and we can choose η ∈[0, 1] such that

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

����
2 ≤𝓂∗
(A.28)

reg

���Σ1/2 �
�θτ,λ
reg −θ∗

����
2 ≤𝓂∗, then we take η = 1; otherwise, we can always choose some

Indeed, if

reg

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

����
2 = 𝓂∗. Since �θτ,λ
reg (η) is a convex combination of �θτ,λ

η < 1 such that

reg (η)

reg

����
2 ≤𝓂∗.
Consequently,

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

and θ∗

reg, then replacing �θτ,λ

reg (η) in (A.28) with �θτ,λ

reg (η) yields

reg

�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

λmin

�
Σ−1/2∇2L(θreg)Σ−1/2�

≥
inf
θreg:∥Σ1/2(θreg−θ∗reg)∥2≤𝓂∗λmin

�

�
1
N

N
�

�

�

=
inf
θreg:∥Σ1/2(θreg−θ∗reg)∥2≤𝓂∗λmin

Σ−1/2

ZiZ⊤

i ℓ′′

τ(|νi|) + λId×d

Σ−1/2

i=1

�
1
N

N
�

N
�

τℓ′′(|νi|)

ℓ′(τ)
1(|νi| > τ) + λΣ−1
�

i 1(|νi| ≤τ) + 1

ζiζ⊤

ζiζ⊤

=
inf
θreg:∥Σ1/2(θreg−θ∗reg)∥2≤𝓂∗λmin

N

i

i=1

i=1

�
1
N

N
�

�

ζiζ⊤

i 1(|νi| ≤τ)

+ λmin(λΣ−1)

≥
inf
θreg:∥Σ1/2(θreg−θ∗reg)∥2≤𝓂∗λmin

i=1

�
1
N

N
�

�

(u⊤ζi)21(|νi| ≤τ)

+ λmin(λΣ−1),
(A.29)

=
inf
θreg:∥Σ1/2(θreg−θ∗reg)∥2≤𝓂∗
inf
u∈Sd−1

i=1

where the second step is due to (A.10), the third step comes from (A.12) and the definition ζi =
Σ−1/2Zi at the beginning of Step 1.1, the fourth step is due to Lemma A.5 (iii) and the assumpion
that ℓ(·) is convex in Theorem A.15, and the last step holds by Lemma A.5 (ii). For any θreg satisfying
��Σ1/2 �
θreg −θ∗

���
2 ≤𝓂∗, we have that

reg

|νi| =|�Yi −⟨Zi, θreg⟩| = |⟨Zi, θ∗

reg⟩+ ν∗

i −⟨Zi, θreg⟩|

≤|Z⊤

i (θ∗

reg −θreg)| + |ν∗

i | = |ζ⊤

i Σ−1/2(θ∗

reg −θreg)| + |ν∗

i |

≤∥ζi∥2∥Σ−1/2(θ∗

reg −θreg)∥2 + |ν∗

i | ≤𝓂∗∥ζi∥2 + |ν∗

i |,
(A.30)

i = ε′ + ς(X, Y)ε′′, as defined at the beginning of Step 1.1.
Therefore, by (A.29) and (A.30), we further obtain that

where νi is defined after (A.8), and ν∗

�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

λmin

N
�

�
1
N

�

(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

+ λmin(λΣ−1)

≥
inf
u∈Sd−1

i | ≤τ)

i=1

25
```

[EXTRACTION_LIMITATION: physical PDF page 025: 92 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 026

```text
�
1
N

N
�

N
�

�

i | ≤τ) −1

≥
inf
u∈Sd−1

(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | ≤τ)}

N

i=1

i=1

�
1
N

N
�

�

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

+
inf
u∈Sd−1

i | ≤τ)}

+ λmin(λΣ−1)

i=1

�
1
N

N
�

N
�

�

i | ≤τ) −1

ζiζ⊤

i 1(𝓂∗∥ζi∥2 + |ν∗

E{ζiζ⊤

i 1(𝓂∗∥ζi∥2 + |ν∗

=λmin

i | ≤τ)}

N

i=1

i=1

�
1
N

N
�

�

+
inf
u∈Sd−1

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | ≤τ)}

+ λmin(λΣ−1)

i=1

�
1
N

N
�

�

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

+λmin(λΣ−1)

≥
inf
u∈Sd−1

i | ≤τ)}

i=1

�
��
�
(III)-a

�����
2
�
��
�
(III)-b

�����
1
N

N
�

N
�

i | ≤τ) −1

ζiζ⊤

i 1(𝓂∗∥ζi∥2 + |ν∗

E{ζiζ⊤

i 1(𝓂∗∥ζi∥2 + |ν∗

−

i | ≤τ)}

, (A.31)

N

i=1

i=1

where the third step is due to Lemma A.5 (ii), and last step is due to Lemma A.5 (i).

Next, we examine (III)-a. Specifically, for any u ∈Sd−1,

N
�

(III)-a = 1

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | ≤τ)}

N

i=1

N
�

N
�

= 1

E{(u⊤ζi)2} −1

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | > τ)}

N

N

i=1

i=1

N
�

N
�

= 1

i }Σ−1/2u −1

u⊤Σ−1/2E{ZiZ⊤

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | > τ)}

N

N

i=1

i=1

N
�

=1 −1

E{(u⊤ζi)21(𝓂∗∥ζi∥2 + |ν∗

i | > τ)}

N

i=1

N
�

≥1 −
1
τN

E{(u⊤ζi)2(𝓂∗∥ζi∥2 + |ν∗

i |)}

i=1

N
�

=1 −
1
τN

�
𝓂∗E{(u⊤ζi)2∥ζi∥2} + E{(u⊤ζi)2|ν∗

i |}

�

i=1

N
�

≥1 −
1
τN

�
𝓂∗

�

�
E{(u⊤ζi)4}

�
E(ζ⊤

�
E{(u⊤ζi)4}

�
E(ν∗2

i ζi) +

i )

i=1

N
�

≥1 −
1
τN

�
𝓂∗

�
,

�
E(ζ⊤

4α2
1

i ζi) + σ

i=1

where the fourth step is due to the definition of Σ given after (A.14) and the fact that u ∈Sd−1, the
fifth step is due to the fact that 1(a > b) ≤a

b for any a > 0 and b > 0, the penultimate step is due to
the Cauchy–Schwarz inequality, and the last step comes from Condition A.2 (iii) and the Lemma A.7
(ii). Since

E{ζ⊤

i ζi} =E(Z⊤

i Σ−1Zi) = E{tr(Z⊤

i Σ−1Zi)} = E{tr(Σ−1ZiZ⊤

i )}

=tr{E(Σ−1ZiZ⊤

i )} = tr(Id×d) = d,

26
```

[EXTRACTION_LIMITATION: physical PDF page 026: 58 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 026. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 027

```text
we further obatain that

1τ −1(𝓂∗√
d + σ).
(A.32)

(III)-a ≥1 −4α2

Now we establish a lower bound for (III)-b in (A.31) using Lemma A.9. Specifically, write

N
�

1
N

i | ≤τ) ≜1

ζiζ⊤

i 1(𝓂∗∥ζi∥2 + |ν∗

N A⊤A,

i=1

where A = (A1, . . . , AN)⊤with Ai = ζi1(𝓂∗∥ζi∥2 + |ν∗

i | ≤τ) for i ∈[N]. By Condition A.2
(iii) and Lemma A.9, we obtain that with probability at least 1 −2e−s,

�
d + s

(III)-b ≤max(ϵ, ϵ2), with ϵ = K4

N
(A.33)

for some constant K4 > 0 that depends only on α2 in Condition A.2 (iii).

Combining (A.31), (A.32), and (A.33), we obtain that with probability at least 1 −2e−s,

1τ −1(𝓂∗√
d + σ) −max(ϵ, ϵ2) ≥1

�
Σ−1/2∇2L(�θτ,λ

reg (η))Σ−1/2�

λmin

≥1 −4α2

4,
(A.34)

1(𝓂∗√
d + σ) and N ≥16K2

where the last inequality holds if τ ≥8α2

4(d + s), which is guaranteed
by taking τ ≥𝒞1(

√

d + σ) and N ≥𝒞2(d + s) as required by Theorem A.15.

Combining (A.16), (A.27), and (A.34), we obtain that with probability at least 1 −5e−s,

�
σ
τ ϖ1/2 + λ∥Σ−1/2θ∗

�
K†(2.2d + 6s)

�

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

����
2 ≤4

reg∥2 +

< 𝓂∗,

reg

N

�
σ
τ ϖ1/2 + λ∥Σ−1/2θ∗

�
K†(2.2d+6s)

�
. Consequently,

if we take, for example, 𝓂∗= 4.1

reg∥2 +

N

reg and radius 𝓂∗, and thus, by the construction of
�θτ,λ
reg (η) at the beginning of Step 2, we can take η = 1. Therefore, under the assumptions of Theorem
A.15, with probability at least 1 −5e−s,

�θτ,λ
reg (η) is an interior point of the ball with center θ∗

����
2 ≤𝒞†
�
d + s

����θτ,λ
reg −θ∗

���
Σ ≜

���Σ1/2 �
�θτ,λ
reg (η) −θ∗

reg

reg

N

for some constant 𝒞† > 0. Hence, the proof of Theorem A.15 (i) is completed.

A.5
Proof of Theorem 4.2 (ii) (Theorem A.15 (ii))

The prediction error, defined by err ≜

���⟨Znew, �θτ,λ
reg ⟩−⟨Znew, θ∗

���, can be upper bounded as below:

reg⟩

���(Σ−1/2Znew)⊤Σ1/2(�θτ,λ
reg −θ∗

���

err =

reg)

�����⟨Σ−1/2Znew, Σ1/2(�θτ,λ
reg −θ∗

�����· ∥�θτ,λ
reg −θ∗

reg)

=

⟩

reg∥Σ

∥�θτ,λ

reg −θ∗reg∥Σ

≤sup

u∈Sd−1 |⟨Σ−1/2Znew, u⟩| · ∥�θτ,λ

reg −θ∗

reg∥Σ.

By Condition A.2 (iii) and Lemma A.7 (ii), for any s > 0, with probability at least 1 −2e−s,

√s

sup
u∈Sd−1 |⟨Σ−1/2Znew, u⟩| ≤K5

for some constant K5 > 0, which depends only on α2 in Condition A.2 (iii). Consequently, combining
with Theorem A.15 (i), we obtain that, with probability at least 1 −7e−s,

�
ds + s2

err ≤𝒞‡

N

for some constant 𝒞‡ > 0, which completes the proof of Theorem A.15 (ii).

27
```

[EXTRACTION_LIMITATION: physical PDF page 027: 68 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 027. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 028

```text
A.6
Proof of Proposition 4.4

Proof. We verify that ℓτ satisfies the conditions in Lemma A.12. By Lemma A.13, ℓτ is convex.
Then it suffices to verify that ℓ′

τ is 1-Lipschitz. We consider the following three cases.

(i) For 0 ≤s ≤t ≤τ, this is immediate since ℓ′

τ(t) −ℓ′

τ(s) = t −s.

(ii) For τ ≤s ≤t, since ℓ′(t)/t is non-increasing and s ≤t, we have

ℓ′(t)

t
≤ℓ′(s)

s
,

which rearranges to

ℓ′(t) −ℓ′(s) ≤t −s

s
ℓ′(s).

Since ℓ′(t)/t is non-increasing and s ≥τ, we also have ℓ′(s)/s ≤ℓ′(τ)/τ, so ℓ′(s) ≤
sℓ′(τ)/τ. Therefore,

s
· s ℓ′(τ)
τ
= (t −s)ℓ′(τ)

ℓ′(t) −ℓ′(s) ≤t −s

τ
.

Multiplying both sides by τ/ℓ′(τ) gives

τ
ℓ′(τ){ℓ′(t) −ℓ′(s)} ≤t −s,

i.e., ℓ′

τ(t) −ℓ′

τ(s) ≤t −s.

(iii) For the cross-region case 0 ≤s ≤τ ≤t,

ℓ′

τ(t) −ℓ′

�
ℓ′

τ(t) −ℓ′

�
+ {ℓ′

τ(τ) −ℓ′

τ(s) =

τ(τ)

τ(s)} ≤(t −τ) + (τ −s) = t −s.

where the inequality holds by applying the upper bounds in cases (i) and (ii).

Since ℓτ is even, the same Lipschitz bound extends to the whole real line by symmetry. Thus ℓτ is
convex and has 1-Lipschitz derivative. Therefore, by Lemma A.12, we obtain

�1
2ξ2 + ϕτ(ν −ξ)
�
,
(A.35)

ℓτ(ν) = inf

ξ∈R

τ, with ψτ(w) ≜ℓ∗

where ϕτ = ψ∗

2w2. This proves the infimal convolution representation. It
remains to derive the parametric form of ϕτ.

τ(w) −1

Fix t ≥τ and set

τ(t) =
τ
ℓ′(τ)ℓ′(t),
u = t −w = t −τℓ′(t)

w = ℓ′

ℓ′(τ) .
(A.36)

Here we restrict to t ≥τ, since for 0 ≤t ≤τ, ℓτ(t) = t2/2 and hence ℓ′

τ(t) = t, which implies
u = t −ℓ′

τ(t) = 0. Therefore, all nontrivial values u > 0 arise from the regime t ≥τ.

By convexity and differentiability of ℓτ, we have w ∈∂ℓτ(t), so the Fenchel–Young equality gives

ℓ∗

τ(w) = tw −ℓτ(t).
(A.37)

τ(w) −1

Next, since ϕ∗

τ(w) = ℓ∗

2w2, we obtain

∂ϕ∗

τ(w) = ∂ℓ∗

τ(w) −w.
(A.38)

Since w ∈∂ℓτ(t) by (A.36), we have t ∈∂ℓ∗

τ(w) by conjugacy, and hence

u = t −w ∈∂ℓ∗

τ(w) −w = ∂ϕ∗

τ(w).

Another application of the Fenchel–Young equality yields

ϕτ(u) + ϕ∗

τ(w) = uw.
(A.39)

28
```

[EXTRACTION_LIMITATION: physical PDF page 028: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 028. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 029

```text
Therefore,

ϕτ(u) = uw −ϕ∗

τ(w)
(A.40)

τ(w) + 1

= uw −ℓ∗

2w2
(A.41)

= uw −{tw −ℓτ(t)} + 1

2w2
(A.42)

= ℓτ(t) −1

2w2,
(A.43)

where the first step follows from (A.39), the second step comes from the definition of ϕ∗

τ, and the
third step is due to (A.37).

Substituting ℓτ(t) =
τ
ℓ′(τ){ℓ(t) −ℓ(τ)} + τ 2

2 and w = τℓ′(t)
ℓ′(τ) into (A.40) for t ≥τ yields

�2
.

ϕτ(u) =
τ
ℓ′(τ)

�
+ τ 2

2 −1
2

�τℓ′(t)
ℓ′(τ)

�
ℓ(t) −ℓ(τ)

It remains to show that the mapping t �→u(t) is injective and covers all u ≥0. Define

u(t) = t −
τ
ℓ′(τ)ℓ′(t),
t ≥τ.

Let r(t) ≜ℓ′(t)/t and rτ ≜r(τ) = ℓ′(τ)/τ > 0. Then

�
1 −r(t)
rτ

�
.

u(t) = t

By assumption, r(t) is strictly decreasing on [τ, ∞), and hence u(τ) = 0 and u(t) > 0 for all t > τ.

For any τ ≤s < t, we have r(t) < r(s) ≤rτ. Therefore,

ℓ′(t) −ℓ′(s) = tr(t) −sr(s) < (t −s)r(s) ≤(t −s)rτ.

Consequently,

u(t) −u(s) = (t −s) −ℓ′(t) −ℓ′(s)

> 0.

rτ

Thus u(t) is strictly increasing on [τ, ∞) and hence injective.

To establish surjectivity, fix any t0 > τ. Since r(t) is strictly decreasing, r(t0) < rτ. For all t ≥t0,

�
1 −r(t)
rτ

�
≥t

�
1 −r(t0)
rτ

�
.

u(t) = t

Since 1 −r(t0)/rτ > 0, it follows that u(t) →∞as t →∞. Together with the continuity of u(t)
and u(τ) = 0, this shows that u(t) maps [τ, ∞) onto [0, ∞).

Therefore, t �→u(t) is a bijection from [τ, ∞) onto [0, ∞), ensuring that the parametric characteriza-
tion of ϕτ(u) is well-defined for every u ≥0.

Finally, since ℓτ is even, for any w we have

ℓ∗

x {wx −ℓτ(x)} = ℓ∗

τ(−w) = sup

x {−wx −ℓτ(x)} = sup

x {w(−x) −ℓτ(−x)} = sup

τ(w).

Thus, ℓ∗

τ)∗is also even,
giving ϕτ(−u) = ϕτ(u). At t = τ, we have u = 0 and thus ϕτ(0) = 0. This completes the
proof.

τ is even. Hence ϕ∗

τ(w) = ℓ∗

τ(w) −w2/2 is even, and therefore ϕτ = (ϕ∗

B
Experiment Details

B.1
Experiment Setup

Metric Computation.
Let yi and ˆyi denote the ground-truth and predicted labels for the i-th
sample, and let N be the total number of test samples. We employ the following three commonly

29
```

[EXTRACTION_LIMITATION: physical PDF page 029: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 029. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 030

```text
used evaluation metrics to assess the performance for regression tasks: MAE = 1

�N
i=1 |ˆyi −yi|;

N

�
1
N

�N
i=1(ˆyi −yi)2; and R2 = 1 −

�N
i=1(ˆyi−yi)2
�N
i=1(yi−¯y)2 . Here, ¯y =
1
N

�N
i=1 yi and ¯ˆy =

RMSE =

�N
i=1 ˆyi denote the sample means of the ground-truth and predicted labels, respectively. MAE and
RMSE measure prediction accuracy from different perspectives, and R2 characterizes the goodness-
of-fit between predictions and ground-truth values.

1
N

Dataset information.
We evaluate our method on four widely used real-world regression bench-
marks spanning facial analysis, human pose estimation, and medical imaging.

• UTKFace [19] is a large-scale facial dataset containing over N = 20, 000 images annotated
with age, gender, and ethnicity. In our experiments, face images are resized to p = 3 ×
224 × 224 and used as inputs X, age annotations serve as the regression targets Y, and
synthetic Gaussian noise is added to generate noisy labels �Y. A ResNet-50 backbone is used
as the feature extractor, producing d = 2048-dimensional feature representations.

• Biwi Kinect [21] is a head pose estimation dataset consisting of RGB-D images captured
with a Microsoft Kinect sensor, annotated with continuous head pose angles including yaw,
pitch, and roll. The dataset contains approximately N = 15, 000 images from 20 subjects (6
females and 14 males), where four subjects were recorded twice to increase pose variability
and robustness. In our experiments, RGB images are resized to p = 3 × 224 × 224 and used
as inputs X, the head pose angles serve as the regression targets Y, and synthetic Gaussian
noise is added to generate noisy labels �Y. A ResNet-50 backbone is used as the feature
extractor, producing d = 2048-dimensional feature representations.

• APPA-REAL [20] contains 7,591 facial images annotated with both real age and apparent
age, where apparent age refers to the age perceived by human annotators rather than the
chronological age of the subject. The dataset is split into 4,113 training, 1,500 validation,
and 1,978 test images. In our experiments, face images are resized to p = 3 × 224 × 224
and used as inputs X, apparent age annotations are treated as noisy labels �Y, and real age
labels are used as the ground-truth targets Y for evaluation. A ResNet-50 backbone is used
as the feature extractor, producing d = 2048-dimensional feature representations.

• For Bone-Age assessment, we combine two datasets: RSNA [22] and DHA (Digital
Hand Atlas) [23]. The RSNA dataset contains 12,611 training and 1,425 validation hand
X-ray images with manually annotated bone ages, and is used for model training. The
DHA dataset includes 1,400 left hand and wrist radiographs of children, accompanied by
demographic information and radiologists’ assessments based on visual comparison with an
atlas and computer-aided diagnosis (CAD). In our experiments, hand X-ray images, resized
to p = 224 × 224, are used as inputs X, bone age annotations from RSNA are treated as
noisy labels �Y for model training, and radiologist-assessed bone ages from DHA are used
as ground-truth targets Y for evaluation. A DenseNet-121 backbone is used as the feature
extractor, producing d = 1024-dimensional feature representations.

Noise Simulation.
For UTKFace and Biwi Kinect, we generate synthetic Gaussian label noise
using the following procedures:

1. Let Dy ≜{Yi}N
i=1 denote the set of clean labels, and let ymin and ymax be the minimum
and maximum label values in the dataset.

2. Uniformly partition the interval [ymin, ymax] into M disjoint sub-intervals. In all experi-
ments, we set M = 4000, and let stdmax ∈{30, 60, 90} to control the maximum noise
magnitude.

3. For each sample, uniformly draw an integer variance σ2 from [stdmax] and then sample a
noise offset from N(0, σ2). The resulting offset determines an interval index. Let [yl, yu]
denote the corresponding sub-interval, and define Ω≜Dy ∩[yl, yu]. Noisy label �Yi is taken
as a value drawn from the uniform distribution over Ω.

This noise generation strategy exhibits several desirable properties. First, by sampling noise mag-
nitudes at the instance level, it introduces heteroscedastic and sample-varying perturbations, which

30
```

[EXTRACTION_LIMITATION: physical PDF page 030: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 030. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 031

```text
more closely resemble real-world annotation noise than i.i.d. Gaussian corruption. Second, sampling
noisy labels from nearby intervals preserves the ordered and metrized structure of the continuous
label space, avoiding unrealistic label flips that violate semantic proximity. Finally, the use of stdmax
allows precise control over noise severity while yielding nontrivial and nonuniform noise distributions.
Table B.1 summarizes the average MAE of the generated noisy labels over five random seeds under
different values of stdmax.

Table B.1: Average MAE of generated noisy labels under different noise levels (stdmax).

Dataset
stdmax = 30
stdmax = 60
stdmax = 90

UTKFace (Age)
7.04
10.52
11.44
Biwi Kinect (Yaw)
11.11
19.24
24.07
Biwi Kinect (Pitch)
10.98
18.24
22.16
Biwi Kinect (Roll)
9.64
13.61
15.53

Baseline Methods.
We compare GRAIN with a diverse set of regression and noisy-label learning
baselines, including both methods originally proposed for regression and classical approaches from
noisy-label classification adapted to regression settings.

• Existing Regression Methods.

– Vanilla (MSE). This baseline directly trains a regression network using the mean

squared error (MSE) loss on noisy labels.
– SuperLoss [7]. SuperLoss is a self-paced robust loss function that dynamically

reweights training samples according to their loss values, automatically downweighting
hard samples with large losses during optimization.
– RDI and AUX [5]. RDI and AUX are robust regression methods designed to mitigate

overfitting to mislabeled data. RDI regularizes learning by constraining the distance
between the network parameters and their initialization, while AUX introduces a
trainable auxiliary variable for each training example to absorb label noise.
– C-Mixup [6]. C-Mixup extends the Mixup strategy to regression by adjusting the sam-

pling probability based on label similarity, encouraging smoother regression functions
under noisy supervision.

• Classification-based noisy-label methods. We additionally include several classical noisy-
label learning methods originally developed for classification, which can be adapted to
regression settings:

– CDR [3] divides all parameters into the critical and non-critical ones, and then performs

different update rules for different types of parameters.
– CoTeaching [2] jointly trains two networks and discards samples with large losses,

based on the observation that clean samples tend to have smaller losses in early training
stages.
– CNLCU-S and CNLCU-H [8] identify clean samples via sample selection guided by

uncertainty estimation, with CNLCU-H further incorporating historical information.
– Selfie [4] adopts a self-training strategy by iteratively refining pseudo labels using

model predictions.
– CoSelfie [4] extends Selfie by combining self-training with co-training to alleviate

confirmation bias.

Additionally, for all the methods above, we also implement a cross-entropy loss based version by
discretizing the continuous target space into ordered bins and introducing a histogram head, following
the same binning strategy used in GRAIN. In all experimental results, these adapted variants are
denoted by “BIN”. Unless otherwise specified, all baselines share the same network backbone,
training protocol, and model selection strategy as GRAIN to ensure a fair comparison.

B.2
Additional Implementation Details

31
```

## PDF Page 032

```text
Algorithm 1 GRAIN Training Procedure

1: Input: Training data D = {(Xi, �Yi)}N
i=1, loss weights λreg, λce, λpos, λneg, warm-up epochs
twarm, total epochs T
2: Initialize: Feature extractor θf, regression head θreg, histogram head θhist, residual head θres;
pseudo labels {Y∗(0)

i
←�Yi}N

i=1; confidences {𝒸∗(0)

i
←1}N

i=1
3: Precompute: Adaptive bin boundaries and representative values {¯Yk}K
k=1 via (B.1)
4: // Warm Up
5: for epoch t = 1 to twarm do
6:
Train (θf, θreg, θhist) by minimizing λregLreg + λceLce

7:
Update pseudo labels {Y∗(t)

i=1 via (B.5) and (B.6) if t ≥
⌊twarm/2⌋

i
}N

i=1 and confidences {𝒸∗(t)

i
}N

8:
Update τ (t) via (B.7) if t ≥⌊twarm/2⌋
9: end for
10: for epoch t = twarm + 1 to T do
11:
// Pseudo Label and Threshold Update

12:
Update pseudo labels {Y∗(t)

i
}N

i=1 and confidences {𝒸∗(t)

i
}N

i=1 via (B.5) and (B.6)

13:
Update residual capacity threshold τ (t) via (B.7)
14:
// Residual Head Training
15:
Freeze (θf, θreg, θhist); update θres by minimizing confidence-weighted residual loss (9)
16:
// Main Model Training
17:
Compute confidence-weighted regression loss (7) and cross-entropy loss (10)

18:
Construct contrastive triplets using {Y∗(t)

i
}; compute Rpos and Rneg via (11)–(12)
19:
Freeze θres; update (θf, θreg, θhist) by minimizing joint loss (13)
20: end for
21: Output: Trained model parameters ϑ = (θf, θreg, θhist, θres)

Binning procedure (Line 3 of Algorithm 1).
Before model training, we adaptively discretize the
noisy labels according to their empirical distribution, and keep the number of bins fixed throughout
the entire training process. Specifically, using Python package scipy.stats, we first perform
density estimation on the noisy label set {�Yi}N

i=1 using a Gaussian kernel density estimator (KDE).
To prevent excessively populated bins from dominating the training dynamics, we determine the bin
width based on a local quantile range around the peak of the estimated density. Let �F(·) denote the
cumulative distribution function (CDF) induced by the KDE, and define the corresponding 100qth
quantile function as �Q(q) ≜inf

�
y ∈Y : �F(y) ≥q

�
, where 0 < q < 1. Let ypeak denote the

location of the density peak and qpeak ≜�F(ypeak) be its associated quantile. We then define the bin
width as

width ≜�Q(qpeak + 5%) −�Q(qpeak −5%),
(B.1)

corresponding to a symmetric 10% quantile interval around the peak ypeak. This adaptive discretization
reflects the underlying label density while mitigating excessive concentration in high-density regions.
Given the bin width (B.1), the number of bins is automatically determined as K ≜⌊(ymax −
ymin)/width⌋, where ymax ≜max1≤i≤N �Yi and ymin ≜min1≤i≤N �Yi. In the resulting K bins,
we let ¯yk denote a representative value of bin k, which can be chosen as the left endpoint, midpoint,
or right endpoint of the corresponding bin interval.

Construction of Robust Pseudo Labels from Histogram Head (Lines 7 and 12 of Algorithm
1).
We construct robust pseudo labels from the histogram head. Specifically, in the t-th epoch, let
p(t)

i
∈∆K−1 denote the softmax output of the histogram head for input Xi. We define T (t)

i
⊂[K]
as the minimal set of highest-probability bins whose cumulative probability mass exceeds 68%:

T (t)

�

p(t)

i
= arg min

S⊆[K] |S|
s.t.

i [k] ≥0.68,
(B.2)

k∈S

32
```

[EXTRACTION_LIMITATION: physical PDF page 032: 14 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 032. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 033

```text
where bins are added in decreasing order of p(t)

i [k]. We then define the normalized weights as

p(t)∗

i
[k] =
p(t)

i
[k]
�

i
[k′] for k ∈T (t)

i
, and p(t)∗

i
[k] = 0 for k /∈T (t)

i
. The resulting weighted

p(t)

k′∈T (t)

i

pseudo label is

K
�

˘Y(t)∗

i
≜

p(t)∗

i
[k] · ¯yk,
(B.3)

k=1

where ¯yk is the representative value of bin k from the binning procedure. Alongside the pseudo label,
we define a confidence score that reflects the sharpness of the histogram head’s prediction:

i
≜1 −|T (t)

i
|
K
∈[0, 1],
(B.4)

˘𝒸(t)

where |T (t)

i
| is the number of selected bins. Intuitively, when the histogram head concentrates its
probability mass on fewer bins, the pseudo label is more reliable and ˘𝒸(t)

i
is closer to 1; conversely,
when the probability mass is spread across many bins, the pseudo label is less trustworthy and ˘𝒸(t)

i
is
closer to 0.

To further stabilize training, we maintain Exponential Moving Averages (EMA) of both the pseudo
label and confidence score across epochs. The pseudo labels and confidence scores are initialized
as Y∗(0)

i
= �Yi and 𝒸∗(0)

i
= 1, respectively, and remain unchanged for t < ⌊twarm/2⌋. Starting
from epoch t = ⌊twarm/2⌋, both are updated together at each epoch, including during the remaining
warm-up epochs, using the following EMA rules:

Y(t)∗

i
←α Y(t−1)∗

i
+ (1 −α) ˘Y(t)∗

i
,
(B.5)

𝒸(t)∗

i
←α 𝒸(t−1)∗

i
+ (1 −α) ˘𝒸(t)

i ,
(B.6)
where α ∈(0, 1) is the EMA decay factor (we use α = 0.9 in our experiments). During training,
the per-instance regression and residual losses are weighted by their corresponding pseudo-label
confidence 𝒸∗

i before averaging across training instances. This construction achieves robustness
by concentrating supervision on the most confident bins via the 68% cumulative threshold, with
the confidence score naturally down-weighting pseudo labels when the histogram head spreads
probability mass across many bins, and the EMA updates smoothing out per-epoch fluctuations for
more stable training.

Residual Capacity τ Update (Lines 8 and 13 of Algorithm 1).
Starting at epoch t = ⌊twarm/2⌋,
we update the residual head capacity τ based on the residual Median Absolute Deviation (MAD) [17].
Let r(t)

i
= |�Yi −Y(t)∗

i
| denote the absolute residual between the noisy label and the current pseudo
label for sample i. We compute the robust scale estimate

˘τ (t) ≜1.345 · median

�����r(t)
i
−median

����
�N

�
,

�
{r(t)

j }N

j=1

i=1

which is a robust and outlier-resistant estimator of the noise scale. The EMA update then follows

τ (t) ←α τ (t−1) + (1 −α) ˘τ (t),
(B.7)
with the same decay factor α as in (B.5)–(B.6). This update begins at epoch t = ⌊twarm/2⌋, after the
pseudo labels and confidence scores have been updated, at which point τ is initialized to ˘τ (t).

Hyperparameter Selection.
The implementation of GRAIN involves several hyperparameters.

(1) Loss weights for the regression and histogram heads. Observing that the magnitude of

the cross-entropy loss varies less than that of the regression loss during training, we fix the
classification loss weight λce = 1.0, and gradually ramp up the regression loss weight λreg
from 0 to its maximum value over the first 20 epochs, with the maximum value taken from
{0.2, 0.5}.
(2) Residual head training. As in the regression head, the parameter τ is automatically

determined during training and does not require manual tuning.
(3) Across-bin contrastive regularization loss. For the bin-based contrastive regularization,

we select λpos from {0.01, 0.05}. Instead of tuning λneg independently, we fix the ratio
λneg/λpos = 0.5 throughout all experiments.

33
```

[EXTRACTION_LIMITATION: physical PDF page 033: 16 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 033. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 034

```text
Computational Infrastructure.
All experiments were conducted on a single NVIDIA L40S GPU
with 48GB memory. The average training time per run of GRAIN (across five random seeds) is
approximately 2.5h on UTKFace, 2.3h on Biwi Kinect, 3.5h on Bone-Age, and 0.8h on APPA-REAL.
The additional components introduced by GRAIN (the residual head, histogram head, and bin-level
contrastive objective) incur negligible overhead relative to the backbone training cost.

B.3
Extended Results

Hyperparameter Sensitivity Analysis.
Figures B.1 and B.2 present the hyperparameter sensitivity
analysis for λpos and the ratio λneg/λpos, respectively, evaluated on the UTKFace dataset under
varying levels of simulated Gaussian label corruption. In Figure B.1, the red dashed line indicates
the performance without positive contrastive regularization (λpos = 0), while in Figure B.2, it
indicates the performance without negative contrastive regularization (λneg = 0). The black dashed
lines denote the best-performing baseline method. Overall, GRAIN remains robust to the choice
of contrastive regularization coefficients within a reasonable range across different noise levels.
Figure B.3 shows that performance remains stable across different numbers of contrastive pairs.
Figures B.4 and B.5 show that performance remains stable across different numbers of bins.

GRAIN (
pos > 0)
GRAIN (
pos = 0)
Best MAE from Baselines

stdmax = 30

stdmax = 60

stdmax = 90

8.0

8.0

7.4

7.9

7.3

7.9

7.8

7.8

MAE

7.2

7.7

7.1

7.7

7.6

7.6

7.0

7.5

7.5

7.4

6.9

0.001 0.02
0.1
0.3
1.0
2.0
10.0

0.001 0.02
0.1
0.3
1.0
2.0
10.0

0.001 0.02
0.1
0.3
1.0
2.0
10.0

Figure B.1: Hyperparameter sensitivity analysis for λpos on UTKFace.

GRAIN (
neg/
pos > 0)
GRAIN (
neg/
pos = 0)
Best MAE from baselines

7.4375
7.4400
7.4425
stdmax = 30

7.8975
7.9000
7.9025
stdmax = 60

7.955
stdmax = 90

7.950

7.945

7.2

7.8

7.8

7.7

7.1

7.7

MAE

7.6

7.6

7.0

7.5

7.5

6.9

7.4

7.4

0.010.1 0.2 0.3 0.4 0.5 0.6 1.0 2.0 3.0

0.010.1 0.2 0.3 0.4 0.5 0.6 1.0 2.0 3.0

0.010.1 0.2 0.3 0.4 0.5 0.6 1.0 2.0 3.0

Figure B.2: Hyperparameter sensitivity analysis for λneg/λpos on UTKFace.

7.45
stdmax = 30

7.89
7.90
7.91
stdmax = 60

7.96
stdmax = 90

7.44

7.94

7.43

±0.10
±0.06
±0.07
±0.09
±0.06

±0.14
±0.12
±0.13
±0.14
±0.20

8.0
±0.12

±0.26

±0.22
±0.16

±0.08

7.00

7.5

7.5

6.75

MAE

7.0

7.0

6.50

6.5

6.5

6.25

6.00

6.0

6.0

1
2
3
4
5
Number of contrastive pairs

1
2
3
4
5
Number of contrastive pairs

1
2
3
4
5
Number of contrastive pairs

Figure B.3: Hyperparameter sensitivity analysis on the number of contrastive pairs on UTKFace.
Black dashed lines denote the best-performing baseline method.

34
```

[EXTRACTION_LIMITATION: physical PDF page 034: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 034. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 035

```text
stdmax = 30

stdmax = 60

stdmax = 90

8.75

7.8

8.4

7.6

8.2

8.50

7.4

8.0

8.25

7.2

7.8

8.00

MAE

MAE

MAE

7.0

7.6

7.75

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(C-Mixup)

7.4

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(CoTeaching)

7.50

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(CoSelfie)

6.8

7.2

7.25

6.6

7.0

6.4

7.00

6.8

5% 
(K=57)

8% 
(K=38)

10% 
(K=28)

12% 
(K=22)

15% 
(K=19)

5% 
(K=57)

8% 
(K=38)

10% 
(K=28)

12% 
(K=22)

15% 
(K=19)

5% 
(K=57)

8% 
(K=38)

10% 
(K=28)

12% 
(K=22)

15% 
(K=19)

Quantile range

Quantile range

Quantile range

Figure B.4: Sensitivity analysis of the binning strategy on UTKFace. The x-axis shows the symmetric
quantile interval around the density peak ypeak used to determine the bin width (Equation (B.1)), with
the corresponding number of bins K indicated in parentheses. A larger quantile interval yields a
wider bin width and thus fewer bins. GRAIN ( ) is compared against two strong BIN-enhanced
baselines, C-Mixup (BIN) ( ) and SuperLoss (BIN) ( ). The red dashed line (- - -) indicates the
best-performing baseline without binning. Shaded regions indicate ±1 standard deviation across 5
random seeds.

stdmax = 30

stdmax = 60

stdmax = 90

8.50

8.75

7.75

8.25

8.50

7.50

8.25

8.00

7.25

8.00

MAE

MAE

7.75

MAE

7.00

7.75

7.50

6.75

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(C-Mixup)

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(CoTeaching)

7.50

GRAIN
SuperLoss (BIN)
C-Mixup (BIN)
Best without BIN
(CoSelfie)

7.25

7.25

6.50

7.00

6.25

7.00

6.75

15

20

25

30

35

40

45

15

20

25

30

35

40

45

15

20

25

30

35

40

45

Number of bins

Number of bins

Number of bins

Figure B.5: Sensitivity analysis of the binning strategy on UTKFace. The x-axis shows the number
of bins. GRAIN ( ) is compared against two strong BIN-enhanced baselines, C-Mixup (BIN) ( )
and SuperLoss (BIN) ( ). The red dashed line (- - -) indicates the best-performing baseline without
binning. Shaded regions indicate ±1 standard deviation across 5 random seeds.

UOT, OT, and Cosine Similarity.
Figure B.6 compares the performance of GRAIN when using
UOT, balanced OT, and cosine similarity as the discrepancy measure in the across-bin contrastive
feature regularization.

UOT
Balanced OT
Cosine

7.8

7.6

MAE

7.4

7.2

7.0

stdmax=30
stdmax=60
stdmax=90

Figure B.6: MAE comparison on UTKFace when replacing UOT with balanced OT or cosine
similarity in the across-bin contrastive feature regularization. Error bars indicate ±1 standard
deviation across 5 random seeds.

Residual Analysis.
The scatter plot in Figure B.7 illustrates that the residual head captures label
noise rather than predictive signals.

τ-Dynamics.
Figure B.8 shows the dynamic evolution of the adaptive parameter τ throughout
training

35
```

[EXTRACTION_LIMITATION: physical PDF page 035: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 035. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 036

```text
residual v.s. true label

4

2

stdmax = 30

Residual i

0

2

R = 0.04 

 = 0.11

4

0
20
40
60
80
100
120
True label Yi

6

4

stdmax = 60

Residual i

2

0

2

4

R = 0.04 

 = 0.09

6

0
20
40
60
80
100
120
True label Yi

6

4

stdmax = 90

2

Residual i

0

2

R = 0.04 

4

 = 0.10

6

0
20
40
60
80
100
120
True label Yi

prediction v.s. true label

80

70

60

Prediction Yi

50

40

30

20

R = 0.88 

 = 0.77

10

0

0
20
40
60
80
100
120
True label Yi

80

70

60

Prediction Yi

50

40

30

20

R = 0.83 

 = 0.72

10

0

0
20
40
60
80
100
120
True label Yi

80

70

60

Prediction Yi

50

40

30

20

R = 0.84 

 = 0.73

10

0

0
20
40
60
80
100
120
True label Yi

Figure B.7: Scatter plots of residual ξi vs. true label Yi (left column) and prediction �Yi vs. true label
Yi (right column) on UTKFace, evaluated at the last training epoch using seed 1. Both Pearson R
and Spearman ρ are reported in each panel.

12
stdmax = 30
stdmax = 60
stdmax = 90

10

8

6

4

0
5000
10000
15000
20000
25000
Iteration

Figure B.8: Dynamic evolution of the adaptive parameter τ throughout training on UTKFace. The
light curves show the raw τ values, while the dark curves show their smoothed trajectories via moving
average.

36
```

[EXTRACTION_LIMITATION: physical PDF page 036: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 036: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 037

```text
Results on APPA-REAL.
Results on APPA-REAL with real-world label noise are reported in
Table B.2, demonstrating the effectiveness of GRAIN in handling regression label noise across
different tasks.

Table B.2: Mean ± standard deviation on APPA-REAL dataset with real-world label noise. The best
baseline per metric is highlighted in blue, and the results produced from our proposed GRAIN and
GRAIN-AUG methods are presented in boldface.

Method
APPA-REAL

MAE ↓
RMSE ↓
R2 ↑

Vanilla
10.75±0.14
14.83±0.16
0.40±0.01
SuperLoss
12.67±0.14
16.77±0.18
0.24±0.02
RDI
10.71±0.07
14.80±0.13
0.41±0.01
AUX
10.72±0.16
14.81±0.18
0.41±0.01
C-Mixup
10.66±0.08
14.73±0.14
0.41±0.01
CDR
10.73±0.16
14.81±0.22
0.41±0.02
Selfie
12.78±0.09
16.95±0.12
0.22±0.01
CoTeaching †
12.67±0.11
16.85±0.16
0.23±0.01
CNLCU-S †
12.76±0.09
16.95±0.11
0.22±0.01
CNLCU-H †
12.73±0.10
16.96±0.25
0.22±0.02
CoSelfie †
12.78±0.09
16.95±0.12
0.22±0.01
Vanilla (BIN)
10.77±0.29
15.69±0.48
0.33±0.04
SuperLoss (BIN)
11.41±0.15
16.03±0.18
0.30±0.02
RDI (BIN)
10.46±0.09
14.78±0.06
0.41±0.01
AUX (BIN)
10.41±0.13
14.76±0.23
0.41±0.02
C-Mixup (BIN)
10.43±0.08
14.98±0.19
0.39±0.02
CDR (BIN)
10.69±0.10
15.62±0.28
0.34±0.02
Selfie (BIN)
11.69±0.22
16.79±0.22
0.24±0.02
CoTeaching (BIN) †
11.84±0.22
16.92±0.31
0.22±0.03
CNLCU-S (BIN) †
12.21±0.48
17.52±0.86
0.17±0.08
CNLCU-H (BIN) †
12.09±0.27
17.34±0.46
0.18±0.04
CoSelfie (BIN) †
11.69±0.22
16.79±0.22
0.24±0.02
GRAIN (ours)
10.22±0.15 14.66±0.21 0.42±0.02
GRAIN-AUG (ours) 10.00±0.12 14.48±0.16 0.43±0.01

Results on Biwi Kinect.
Tables B.3, B.4, and B.5 present the Biwi Kinect results for yaw, pitch,
and roll estimation under synthetic Gaussian label noise across varying corruption levels, evaluated
with the three metrics described in Appendix B.1. GRAIN and GRAIN-AUG consistently outperform
all baselines across nearly all noise levels and metrics, demonstrating strong robustness to synthetic
label noise.

Table B.3: Mean ± standard deviation on Biwi Kinect (Yaw) under simulated Gaussian label noise
with corruption levels controlled by stdmax. The best baseline per metric is highlighted in blue, and
the results produced from our proposed GRAIN and GRAIN-AUG methods are presented in boldface.

Method
stdmax= 30
stdmax= 60
stdmax= 90

MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑

Vanilla
5.33±0.85
7.66±1.65
0.91±0.03
7.54±1.09
10.61±1.30
0.84±0.03
9.79±1.23
13.93±1.87
0.73±0.05
SuperLoss
4.79±0.93
7.26±2.28
0.92±0.04
6.09±0.66
8.46±1.19
0.90±0.03
6.70±1.43
9.61±2.56
0.86±0.06
RDI
5.02±0.87
7.19±2.15
0.92±0.04
7.24±1.08
9.97±1.75
0.86±0.03
9.67±1.17
13.63±1.53
0.74±0.03
AUX
5.87±1.07
8.56±2.24
0.89±0.05
7.22±1.13
9.99±1.75
0.86±0.03
9.60±0.67
13.29±0.96
0.75±0.04
C-Mixup
4.75±0.70
6.94±1.38
0.93±0.03
6.49±1.04
9.84±2.13
0.86±0.05
8.71±0.97
11.75±0.93
0.80±0.05
CDR
5.26±0.87
7.78±1.89
0.91±0.03
7.66±1.29
10.65±1.75
0.84±0.03
9.46±0.50
13.29±0.74
0.73±0.04
Selfie
5.22±1.03
7.99±2.45
0.90±0.05
6.32±0.94
9.08±2.10
0.88±0.05
7.44±1.26
10.92±2.84
0.81±0.09
CoTeaching †
4.93±0.75
7.71±1.95
0.91±0.04
5.84±1.28
8.64±2.58
0.89±0.05
6.68±0.47
9.67±1.66
0.86±0.05
CNLCU-S †
4.97±0.86
7.38±1.81
0.92±0.03
6.11±1.00
8.75±1.83
0.89±0.04
6.42±0.62
9.26±1.68
0.87±0.05
CNLCU-H †
4.88±0.86
7.27±1.84
0.92±0.03
6.09±1.27
8.86±2.27
0.88±0.05
6.41±0.78
9.42±1.96
0.87±0.05
CoSelfie †
5.08±1.00
7.81±2.63
0.91±0.05
5.94±1.17
8.76±2.16
0.88±0.05
6.74±1.16
10.08±2.23
0.84±0.09
Vanilla (BIN)
6.18±1.44
9.03±2.88
0.88±0.06
7.33±1.76
10.14±2.74
0.85±0.07
7.75±1.28
11.08±2.46
0.82±0.07
SuperLoss (BIN)
5.55±1.36
8.09±2.16
0.90±0.04
6.62±1.21
9.48±2.52
0.87±0.06
7.17±0.94
10.09±1.92
0.85±0.05
RDI (BIN)
5.76±1.09
8.29±2.07
0.90±0.04
6.91±1.45
9.45±2.40
0.87±0.05
7.66±1.04
10.81±1.89
0.82±0.06
AUX (BIN)
5.11±0.92
7.59±2.04
0.91±0.04
6.91±1.45
9.45±2.40
0.87±0.05
7.30±1.17
10.18±2.12
0.85±0.05
C-Mixup (BIN)
5.61±1.12
8.26±2.38
0.90±0.05
7.21±1.73
10.33±2.86
0.84±0.07
7.41±1.68
10.10±2.27
0.85±0.06
CDR (BIN)
5.99±1.03
8.43±1.63
0.90±0.03
7.45±1.41
10.47±2.50
0.83±0.07
7.57±1.71
10.77±2.59
0.83±0.07
Selfie (BIN)
6.82±1.55
9.92±2.83
0.85±0.07
6.49±1.06
9.17±2.07
0.88±0.05
8.10±1.19
11.23±2.00
0.81±0.07
CoTeaching (BIN) †
6.08±1.25
8.90±2.14
0.88±0.05
7.49±1.14
10.52±2.02
0.84±0.05
9.92±2.44
14.79±4.51
0.70±0.11
CNLCU-S (BIN) †
5.46±1.14
8.12±2.31
0.90±0.05
7.27±1.38
10.01±1.77
0.85±0.04
8.48±2.07
12.52±3.77
0.74±0.19
CNLCU-H (BIN) †
6.19±1.08
8.67±1.84
0.89±0.04
7.35±1.60
10.34±2.89
0.84±0.07
7.73±1.00
10.96±1.60
0.83±0.04
CoSelfie (BIN) †
6.26±1.67
8.94±3.18
0.88±0.07
8.15±1.54
11.51±2.33
0.80±0.07
9.21±1.08
13.10±2.02
0.75±0.07
GRAIN (ours)
4.88±0.86
6.49±0.67
0.93±0.03
5.57±0.89
7.87±1.38
0.90±0.04
6.00±0.88
8.46±1.58
0.88±0.07
GRAIN-AUG (ours)
4.76±0.47
6.59±0.12
0.93±0.02
5.30±0.61
7.18±0.89
0.92±0.03
5.77±0.81
8.03±1.16
0.90±0.03

37
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 037. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 038

```text
Table B.4: Mean ± standard deviation on Biwi Kinect (Pitch) under simulated Gaussian label noise
with corruption levels controlled by stdmax. The best baseline per metric is highlighted in blue, and
the results produced from our proposed GRAIN and GRAIN-AUG methods are presented in boldface.

Method
stdmax= 30
stdmax= 60
stdmax= 90

MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑

Vanilla
6.18±1.78
8.77±3.01
0.85±0.11
8.01±1.97
11.48±2.71
0.77±0.10
10.59±1.83
14.93±2.24
0.62±0.12
SuperLoss
5.78±1.36
8.07±2.18
0.88±0.06
6.80±1.60
9.43±2.05
0.85±0.06
8.12±2.01
11.75±3.10
0.76±0.12
RDI
6.25±1.68
8.81±2.55
0.86±0.07
8.15±1.81
11.67±2.81
0.76±0.12
10.10±1.75
14.36±2.65
0.65±0.13
AUX
6.17±1.76
8.61±2.42
0.86±0.08
8.23±1.66
11.85±2.88
0.75±0.12
10.05±1.55
13.77±2.07
0.68±0.10
C-Mixup
5.74±1.71
8.21±2.78
0.87±0.08
7.36±1.25
10.15±1.86
0.83±0.06
9.35±2.04
13.21±2.71
0.69±0.13
CDR
6.61±1.87
9.17±2.55
0.85±0.08
8.36±1.61
12.02±2.83
0.74±0.14
10.38±1.78
14.35±2.26
0.65±0.11
Selfie
5.98±1.82
8.68±3.11
0.86±0.10
8.38±2.20
12.20±2.84
0.74±0.13
11.06±2.95
15.13±3.24
0.60±0.18
CoTeaching †
6.13±1.95
8.53±2.95
0.86±0.08
7.59±2.66
11.29±3.91
0.76±0.15
9.02±3.14
13.23±4.23
0.68±0.18
CNLCU-S †
6.06±1.87
8.76±2.83
0.86±0.08
7.76±2.46
11.34±3.46
0.77±0.13
9.84±2.62
14.63±3.52
0.62±0.17
CNLCU-H †
6.18±1.87
8.62±2.79
0.86±0.08
7.87±2.74
11.50±3.59
0.76±0.15
10.16±2.67
15.26±3.34
0.60±0.17
CoSelfie †
6.07±1.82
8.29±2.66
0.87±0.07
8.02±2.51
11.75±2.99
0.76±0.13
10.24±2.61
15.03±3.40
0.60±0.21
Vanilla (BIN)
6.16±1.40
8.91±2.59
0.85±0.09
7.21±1.46
9.42±1.95
0.85±0.07
8.95±2.33
12.92±4.10
0.69±0.19
SuperLoss (BIN)
5.51±1.48
7.53±2.12
0.90±0.05
7.02±0.62
9.21±0.82
0.86±0.03
8.44±2.09
12.52±3.36
0.72±0.14
RDI (BIN)
6.25±1.68
8.81±2.55
0.86±0.07
7.41±1.36
9.69±1.78
0.84±0.05
8.71±2.04
11.98±3.14
0.75±0.12
AUX (BIN)
6.04±1.22
8.22±1.91
0.88±0.06
7.52±1.89
10.11±2.80
0.81±0.11
8.38±2.04
11.58±3.28
0.76±0.13
C-Mixup (BIN)
5.62±0.99
7.75±1.68
0.90±0.04
6.93±1.08
9.57±1.63
0.84±0.06
8.64±2.39
12.22±4.35
0.71±0.22
CDR (BIN)
5.66±1.52
7.54±1.92
0.90±0.05
8.36±1.61
12.02±2.83
0.74±0.14
10.38±1.78
14.35±2.26
0.65±0.11
Selfie (BIN)
7.44±2.62
10.43±3.60
0.80±0.11
12.81±1.97
17.05±2.56
0.51±0.16
14.83±2.38
20.26±2.71
0.32±0.15
CoTeaching (BIN) †
7.91±2.24
11.81±3.00
0.75±0.13
10.75±2.87
15.75±4.05
0.58±0.18
13.06±2.03
17.71±3.02
0.47±0.19
CNLCU-S (BIN) †
6.78±2.11
9.48±2.65
0.84±0.08
9.64±3.18
14.05±4.52
0.64±0.20
13.35±3.06
17.91±3.78
0.46±0.19
CNLCU-H (BIN) †
7.75±2.16
11.35±3.47
0.76±0.14
9.67±2.28
14.38±3.24
0.65±0.14
13.04±2.04
17.89±2.77
0.46±0.17
CoSelfie (BIN) †
7.25±2.44
10.78±4.29
0.78±0.15
9.29±2.51
13.75±3.54
0.67±0.15
14.08±3.40
19.25±4.65
0.36±0.25
GRAIN (ours)
5.26±0.95
7.37±1.66
0.90±0.05
6.03±1.27
8.12±2.00
0.89±0.05
7.59±2.21
11.05±3.60
0.78±0.12
GRAIN-AUG (ours)
4.97±1.41
6.74±1.71
0.92±0.04
5.83±1.75
8.39±3.04
0.86±0.10
6.88±2.36
9.42±3.40
0.84±0.09

Table B.5: Mean ± standard deviation on Biwi Kinect (Roll) under simulated Gaussian label noise
with corruption levels controlled by stdmax. The best baseline per metric is highlighted in blue, and
the results produced from our proposed GRAIN and GRAIN-AUG methods are presented in boldface.

Method
stdmax= 30
stdmax= 60
stdmax= 90

MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑
MAE ↓
RMSE ↓
R2 ↑

Vanilla
5.94±2.05
8.78±3.34
0.54±0.07
7.04±2.39
10.11±3.59
0.38±0.06
8.13±2.92
11.95±4.62
0.15±0.12
SuperLoss
5.70±2.19
8.59±3.45
0.57±0.07
6.98±2.13
10.51±3.67
0.14±0.15
8.17±3.07
12.35±4.96
0.04±0.05
RDI
5.45±2.15
7.97±3.21
0.63±0.06
6.41±2.20
9.60±3.41
0.44±0.07
7.94±2.76
11.70±4.25
0.17±0.15
AUX
5.29±2.01
8.04±3.17
0.61±0.05
6.67±2.02
10.02±3.34
0.38±0.02
7.55±2.59
11.25±3.85
0.22±0.15
C-Mixup
5.29±1.88
7.74±2.77
0.63±0.04
6.80±2.49
10.10±3.88
0.38±0.12
7.85±2.93
11.60±4.49
0.20±0.16
CDR
5.39±1.88
8.04±3.07
0.61±0.07
6.68±2.54
9.84±3.73
0.32±0.06
7.98±3.54
11.62±5.15
0.24±0.08
Selfie
6.73±3.11
9.91±4.89
0.43±0.22
7.52±2.21
11.27±3.54
0.01±0.03
8.40±2.87
12.69±4.38
0.01±0.02
CoTeaching †
6.08±2.71
9.19±4.26
0.51±0.15
8.20±2.90
12.26±4.54
0.09±0.12
8.32±2.82
12.45±4.47
0.06±0.08
CNLCU-S †
6.30±2.94
9.62±4.67
0.47±0.19
7.91±2.99
11.76±4.61
0.16±0.18
8.44±2.74
12.66±4.30
0.01±0.04
CNLCU-H †
6.15±2.71
9.46±4.47
0.49±0.16
7.82±3.04
11.85±4.59
0.14±0.16
8.47±2.73
12.67±4.23
0.01±0.02
CoSelfie †
6.58±3.35
9.98±5.14
0.43±0.24
8.06±3.03
12.22±4.63
0.10±0.13
8.48±2.78
12.75±4.30
0.00±0.01
Vanilla (BIN)
5.23±1.87
8.26±3.42
0.60±0.07
7.77±2.87
11.65±4.36
0.17±0.14
8.40±2.82
12.62±4.33
0.02±0.04
SuperLoss (BIN)
7.30±2.47
10.58±3.91
0.31±0.11
8.26±3.01
12.34±4.63
0.09±0.12
8.37±2.82
12.58±4.35
0.03±0.03
RDI (BIN)
6.11±2.18
9.04±3.66
0.51±0.10
8.24±2.65
12.35±4.01
0.05±0.04
8.35±2.79
12.64±4.34
0.02±0.02
AUX (BIN)
5.72±2.30
8.77±3.90
0.56±0.12
8.15±2.44
12.17±3.74
0.06±0.10
8.25±2.87
12.48±4.42
0.05±0.05
C-Mixup (BIN)
5.87±1.95
8.80±3.34
0.53±0.07
7.88±2.79
11.50±4.52
0.21±0.11
8.06±2.70
11.93±4.07
0.12±0.03
CDR (BIN)
5.92±2.20
8.86±3.58
0.54±0.09
8.04±2.71
12.05±4.30
0.11±0.10
8.41±2.82
12.64±4.29
0.02±0.02
Selfie (BIN)
8.38±2.84
12.69±4.44
0.02±0.03
8.39±2.86
12.67±4.40
0.02±0.03
8.33±2.84
12.59±4.40
0.03±0.05
CoTeaching (BIN) †
8.20±2.89
12.33±4.35
0.07±0.05
8.34±2.75
12.52±4.23
0.04±0.04
8.40±2.83
12.67±4.35
0.02±0.03
CNLCU-S (BIN) †
8.12±2.99
12.22±4.57
0.10±0.12
8.45±2.80
12.65±4.33
0.02±0.03
8.40±2.83
12.64±4.39
0.02±0.03
CNLCU-H (BIN) †
8.22±2.72
12.34±4.13
0.06±0.06
8.35±2.83
12.65±4.40
0.02±0.03
8.37±2.82
12.55±4.36
0.04±0.04
CoSelfie (BIN) †
8.35±2.89
12.62±4.45
0.03±0.04
8.39±2.90
12.65±4.43
0.02±0.04
8.28±2.77
12.42±4.26
0.05±0.06
GRAIN (ours)
4.80±1.53
7.37±2.79
0.64±0.06
6.37±1.98
9.20±2.80
0.45±0.21
7.25±2.66
10.68±3.67
0.27±0.12
GRAIN-AUG (ours)
5.13±1.48
7.70±2.84
0.63±0.08
6.26±2.04
9.15±3.19
0.45±0.07
7.30±2.30
10.94±3.19
0.25±0.17

C
Discussion: Limitations, Future Work, and Broader Impact

C.1
Connections to Broader Research and Potential Applications

From a statistical perspective, GRAIN relates to measurement-error analysis and likelihood-based
inference [1, 34, 35], with broader discussions of noisy-data learning and multivariate regression in
[36, 37]. Related work addresses response misclassification [11, 38], covariate errors and variable
selection [39, 40, 41, 42], and longitudinal or survival observations with missingness, truncation, or
censoring [43, 44, 45, 46]. Extensions to crowdsourced or causation labels [9, 10, 47] and missing or
interval-censored responses [48, 49] would require observation-specific models rather than treating
all imperfect supervision as additive label noise.

38
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 038. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 039

```text
Beyond a single training distribution, source-free adaptation connects uncertainty control, noisy
pseudo-labels, and discretized regression [50, 51, 52, 16]. Combining these ideas with structure-
preserving graph learning and graph adaptation [53, 54] could extend GRAIN to continuous targets on
relational inputs under distribution shift. Polymer-property transfer learning [55] provides a concrete
application for investigating such extensions when property measurements are uncertain.

Potential downstream uses include robust auxiliary outcome or score prediction within physician
evaluation and treatment-effect analysis [56, 57], longitudinal causal modeling, treatment-rule learn-
ing, and behavioral analyses [58, 59]. These applications require task-specific models, with causal
identification and confounding addressed separately where appropriate. Evaluation could additionally
examine limitations under intentional input perturbations [60, 61, 62].

C.2
Limitations and Outlook

Theoretical Limitations
The statistical guarantees in Theorems 4.2 and A.15 are established under
a linear feature parameterization over fixed representations, which serves as a tractable proxy for
the regression head’s behavior. In practice, the feature extractor is a deep network jointly optimized
with all other components. One principled connection between these two settings is provided by the
lazy training regime [63, 64], under which overparameterized networks trained with small learning
rates remain close to their initialization and behave approximately as linear models in the induced
reproducing kernel Hilbert space. Under such a regime, the guarantees of Theorems 4.2 and A.15
offer a principled characterization of the regression head’s statistical behavior given sufficiently
expressive and stable features. We note that the empirical results consistently validate the framework
across multiple architectures and noise conditions, providing practical support beyond the linear
setting. Bridging this connection rigorously for the joint optimization setting remains an open problem.
Additionally, the contrastive regularization in Section 4.2 currently lacks formal guarantees; a rigorous
analysis of its order-preserving effect on feature geometry under general noise distributions and jointly
optimized representations constitutes an important direction for future theoretical development.

Future Work.
We identify several directions for future investigation. First, extending the theoretical
guarantees to weakly dependent settings, such as time series or spatially correlated observations, and
to more general label noise generation models would broaden the statistical applicability of GRAIN
beyond the current i.i.d. assumption; one natural approach is to replace the concentration inequalities
used in the current analysis with martingale-based counterparts, such as Azuma–Hoeffding or
Bernstein-type inequalities for dependent sequences. Second, rigorously bridging the gap between
the linear theoretical setting and the deep network setting used in practice, for instance by leveraging
lazy training arguments beyond the regression head to cover the joint optimization of all components,
constitutes an important open problem. Third, developing a formal analysis of the contrastive
regularization and its order-preserving effect on feature geometry under general noise distributions
and jointly optimized representations remains a key theoretical direction; drawing on emerging
theory for contrastive learning [65, 66] to characterize how the order-preserving objective shapes the
geometry of learned representations under noisy supervision provides a promising starting point.

Broader Impact
This work addresses a fundamental challenge in supervised learning: reliable
regression under imperfect supervision. The methods developed here are general-purpose and
applicable across domains where continuous labels are subject to measurement error or annotation
uncertainty, including medical imaging, remote sensing, and scientific instrumentation. In such
high-stakes settings, improved robustness to label noise may contribute to more reliable predictive
systems and reduce the risk of performance degradation due to data quality issues.

39
```
