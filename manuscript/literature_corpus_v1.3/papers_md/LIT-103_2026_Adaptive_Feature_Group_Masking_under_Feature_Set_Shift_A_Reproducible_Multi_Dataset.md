---
paper_id: "LIT-103"
original_filename: "2026 Adaptive Feature-Group Masking under Feature-Set Shift A Reproducible Multi-Dataset Evaluation of When Simpler Corruption Wins.pdf"
original_relative_path: "papers/2026 Adaptive Feature-Group Masking under Feature-Set Shift A Reproducible Multi-Dataset Evaluation of When Simpler Corruption Wins.pdf"
original_pdf_sha256: "5ce2c32be5efdd1faedd99f32dfb1917ef0ae60fc70ef9306ebde6bb25046b8d"
title: "Adaptive Feature-Group Masking under Feature-Set Shift: A Reproducible Multi-Dataset Evaluation of When Simpler Corruption Wins"
authors: "Kohli, Harmanan Gurvinder"
year: 2026
journal_or_conference: "Research Square preprint"
doi: "10.21203/rs.3.rs-10920082/v1"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Adaptive Feature-Group Masking under Feature-Set
Shift: A Reproducible Multi-Dataset Evaluation of
When Simpler Corruption Wins

Harmanan Gurvinder Kohli 

Independent Researcher

Research Article

Keywords: feature-set shift, data availability, tabular classification, robustness, adaptive masking,
reproducible evaluation

Posted Date: September 15th, 2026

DOI: https://doi.org/10.21203/rs.3.rs-10920082/v1

License:   This work is licensed under a Creative Commons Attribution 4.0 International License.  
Read Full License

Additional Declarations: No competing interests reported.
```

[EXTRACTION_LIMITATION: physical PDF page 001: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 002

```text
Adaptive Feature-Group Masking under Feature-Set Shift: A

Reproducible Multi-Dataset Evaluation of When Simpler

Corruption Wins

Harmanan Gurvinder Kohli (ORCID: 0009-0005-4085-649X)1*

1*Independent Researcher, Mumbai, India.

Corresponding author(s). E-mail(s): hkohli40@gmail.com;

Abstract

Feature-set shift is a data-availability problem in which variables observed during model development
become unavailable at deployment. We conduct a reproducible, controlled evaluation of whether
allocating training masks adaptively to the feature groups that currently cause the largest validation-
loss increase improves robust tabular classiﬁcation. Adaptive Availability Mask Training (AAMT)
serves as the test case and combines availability indicators, a multiplicative-weights group sampler, a
deletion-budget curriculum, and clean–masked prediction consistency. We evaluate 12 learners on nine
public Kaggle-hosted datasets using ﬁve independent train/validation/test replications, four deletion
budgets, frozen method-independent masks, and a dataset-level chance-normalized retention endpoint.
On the primary endpoint, AAMT achieved 0.8268 retention, compared with 0.8811 for feature-uniform
masking and 0.8911 for ﬁxed-importance masking. Paired AAMT diﬀerences were −0.0543 versus
uniform masking (95% bootstrap conﬁdence interval [−0.1693, 0.0421]; Holm-adjusted p = 0.8516)
and −0.0643 versus importance masking ([−0.1780, 0.0349]; p = 0.4922). Removing adaptation
was not distinguishable from full AAMT, and the learned sampler met a concentration diagnostic in
39 of 45 runs. The evidence does not establish an adaptive-sampling advantage. Instead, it identiﬁes
simple corruption policies as strong baselines and demonstrates the value of matched controls and
dataset-level inference when evaluating data-availability robustness.

Keywords: feature-set shift, data availability, tabular classiﬁcation, robustness, adaptive masking,
reproducible evaluation

1 Introduction

Data-driven
systems
are
normally
developed
under a ﬁxed-schema assumption: the variables
observed during model development are also avail-
able when the model is deployed. This assumption
can fail when a sensor becomes unavailable, a ven-
dor changes its data feed, a privacy rule removes
an attribute, a clinical measurement is delayed, or
a feature-engineering pipeline changes. The result-
ing feature-set shift is both a data-quality and

1

predictive-robustness problem. It diﬀers from ordi-
nary covariate shift because part of the input
representation itself disappears, and recent bench-
marking conﬁrms that it can substantially reduce
the performance of both tree-based and neural
tabular learners [1].

Missing-feature learning has a long history.
Prior approaches include worst-case feature dele-
tion [2, 3], max-margin learning with absent fea-
tures [4], analytical marginalization over feature
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
corruption [5], and ensembles trained on random
feature subspaces [6]. These methods diﬀer in
whether missingness is anticipated during train-
ing, whether deletion is stochastic or adversarial,
and whether unavailable values are imputed or
handled explicitly. A recurring practical ques-
tion remains unresolved: when a neural model is
trained by feature deletion, does a sophisticated
adaptive corruption policy oﬀer a dependable
advantage over simple random masking?

We examine that question through Adaptive
Availability Mask Training (AAMT), used here
as a concrete test case rather than as a claimed
state-of-the-art methodology. AAMT represents
both ﬁlled feature values and availability indi-
cators; groups correlated features using training-
only information; initializes group-deletion prob-
abilities from uniform, feature-importance, and
observed-missingness components; updates those
probabilities according to the marginal valida-
tion loss caused by deleting each group; gradually
increases the deletion budget; and enforces con-
sistency between clean and masked predictions.
The intended rationale is straightforward: training
should focus on the feature groups whose current
removal is most damaging.

The study was designed to permit that ratio-
nale to fail. In particular, AAMT is compared with
feature-uniform, ﬁxed-importance, and matched
static group masking under the same multilayer
perceptron (MLP), objective, training budget,
splits, seeds, and evaluation masks. The experi-
mental unit for inference is the dataset rather than
an individual test mask or split. This prevents
repeated masks from being treated as indepen-
dent evidence and makes the test correspond to
the intended cross-dataset claim [7].

The main claim of this paper is negative but
actionable: under the present nine-dataset pro-
tocol, adaptive group masking does not outper-
form simpler feature-uniform or ﬁxed-importance
corruption. AAMT attains lower mean primary
retention than both controls, its paired conﬁdence
intervals include zero, and its sampler frequently
concentrates on a small number of groups. At the
same time, uniform and ﬁxed-importance masking
outperform the clean MLP descriptively on every
dataset under the primary shifts. The evidence
therefore supports robust mask training, but not
the additional adaptation mechanism tested here.

The contribution is empirical and method-
ological rather than a claim of a new general
learning paradigm. First, we provide a repro-
ducible feature-shift evaluation across nine public
real datasets, ﬁve independent split/model repli-
cations, 12 learners, four deletion budgets, four
general evaluation scenarios, and an exploratory
natural-missingness scenario. Second, matched
controls establish that the observed beneﬁt comes
from corruption training, but do not support
attributing additional beneﬁt to loss-adaptive
group selection. Third, controlled ablations and
sampler diagnostics identify concentration, group-
ing sensitivity, and weak cross-dataset mechanism
associations as concrete issues for future adaptive
masking methods. We deliberately avoid state-of-
the-art and universal-failure claims: the conclu-
sions are restricted to the datasets, model family,
training budget, and adaptive update studied
here.

2 Related work

2.1 Learning with unavailable
features

Research on missing data commonly distinguishes
missingness in the training data from features
that disappear only at prediction time [8, 9].
Imputation methods estimate absent values and
then apply a conventional predictor, whereas
missing-feature methods can learn directly from
the observed subspace. The latter distinction is
important here because a deployment feature may
be structurally unavailable rather than merely
unrecorded for one instance.

Early robust formulations treated deletion as
an adversarial event. Globerson and Roweis [2]
optimized for feature deletion at test time, while
Dekel et al. [3] developed robust learning algo-
rithms for deleted or corrupted features. Chechik
et al. [4] learned max-margin classiﬁers when dif-
ferent examples have diﬀerent observed subspaces.
These methods motivate explicit preparation for
absence, but their objectives and typically linear
learners diﬀer from the stochastic neural training
considered here.

Two
especially
relevant
alternatives
are
marginalized corruption and random-subspace

2
```

## PDF Page 004

```text
ensembles. Marginalized corrupted features min-
imize expected loss under a speciﬁed corrup-
tion distribution without explicitly materializing
an unlimited corrupted sample [5]. Learn++.MF
trains an ensemble on random feature subsets
and uses compatible members when features are
absent [6]. Our random-subspace baseline is an
approximation to this family, not an exact reim-
plementation of Learn++.MF.

Feature deletion during neural training is
related to dropout [10], but ordinary hidden-unit
dropout does not encode which input columns are
unavailable and does not directly model group
deletion. AAMT instead ﬁlls masked values with
training means, concatenates a binary availability
vector, and trains on input masks. The key ques-
tion is not whether corruption training can help,
but whether adapting its distribution to current
loss is better than holding it ﬁxed.

2.2 Tabular learning and feature
shift

Modern tabular learning includes strong tree
ensembles and increasingly competitive neural
architectures. Random forests and gradient boost-
ing remain important baselines [11, 12]; XGBoost
and CatBoost provide high-performing implemen-
tations for numerical and categorical data [13,
14]. Large empirical comparisons show that tree-
based models are often diﬃcult to beat on typical
medium-sized tabular datasets [15]. Recent neu-
ral results such as TabM also show that carefully
designed MLP ensembles can be competitive [16].

TabFSBench isolates feature shift as a distinct
open-environment problem and evaluates ran-
dom, important, least-important, and correlated-
feature changes across model families [1]. We
adopt
analogous
scenario
families
but
focus
on a controlled training intervention, repeated
split/model replications, matched neural controls,
and dataset-level inference. Test-time adaptation
such as TabLog [17] addresses a diﬀerent setting: it
updates a model using target-domain information,
whereas our models are ﬁxed after training and
receive only the available features at prediction
time.

3

3 Adaptive Availability Mask
Training

3.1 Problem formulation

Let x ∈Rd denote a preprocessed feature vec-
tor, y ∈{1, . . . , C} its class, and m ∈{0, 1}d an
availability mask, where mj = 1 means feature
j is observed. Training data may already contain
natural missingness a, and an artiﬁcial mask is
therefore combined with it as m ∧a. A model
should retain useful performance under masks not
selected using test labels.

Masked features are replaced by their training-
split means µ. The neural input explicitly contains
the resulting values and the availability indicators:

ϕ(x, m) = [m ⊙x + (1 −m) ⊙µ ; m] ∈R2d.

(1)
The backbone is a width-32 residual MLP. If h0 =
ReLU(W1ϕ + b1), then h = h0 + ReLU(Wrh0 +
br) and the output probabilities are fθ(ϕ) =
softmax(W2h + b2).

3.2 Training-only feature groups

Features are grouped independently inside each
training split. Pairwise association is absolute
Pearson correlation for two numerical variables,
Cram´er’s V
for two categorical variables, and
the correlation ratio for a mixed pair. Complete-
linkage agglomerative clustering uses an associa-
tion threshold of 0.35. At least four groups are
retained when dimensionality permits, and every
group is capped at ⌈0.25d⌉features. The cap pre-
vents a single evaluation deletion from removing
nearly the complete schema. Across datasets, the
mean number of groups ranged from 4.0 to 28.0.

3.3 Adaptive deletion sampler

Let G1, . . . , GK be the feature groups and sk =
|Gk|. The sampler maintains group-deletion prob-
abilities pk ∈[0, 1], projected so that the expected
number of deleted features equals Bd:

K
�

pksk = Bd.
(2)

k=1

The full-model training budget is B = 0.3. Ini-
tial weights average a uniform component, mean
```

[EXTRACTION_LIMITATION: physical PDF page 004: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
random-forest impurity importance within each
group, and—when present—mean empirical miss-
ingness within the group. The weights are scaled
and clipped by a one-dimensional projection to
satisfy Eq. 2.

Every T = 15 epochs, the sampler measures
the marginal validation cross-entropy increase for
deleting group k:

gk = Lval(m(−Gk)) −Lval(m(observed)).
(3)

After standardizing gk across groups, probabilities
are updated by a multiplicative rule,

˜pk = exp (0.95 log(pk + ϵ)

+ η gk −¯g

�
,

(4)

sd(g) + ϵ

η = 0.7,

and projected back to Eq. 2. The 0.95 coeﬃcient
pulls log-probabilities toward a less concentrated
distribution, although the empirical diagnostics
below show that this regularization was often
insuﬃcient.

3.4 Objective and curriculum

For each minibatch, the model receives both natu-
rally observed clean inputs and artiﬁcially masked
inputs. Write qc = fθ(ϕ(x, a)) for the clean predic-
tion and qm = fθ(ϕ(x, m ∧a)) for the artiﬁcially
masked prediction. The model minimizes

J (θ) = LCE(qc, y) + LCE(qm, y)

+ λDKL(stopgrad(qc) ∥qm) ,
(5)

where λ = 0.5. The deletion budget increases lin-
early from B/2 = 0.15 at the ﬁrst epoch to B =
0.3 at the ﬁnal epoch. Training uses Adam, learn-
ing rate 0.01, batch size 128, L2 coeﬃcient 10−4,
and 400 epochs. No per-dataset hyperparameter
search is performed.

Algorithm 1 summarizes the training proce-
dure.

4 Experimental design

4.1 Research questions

The analysis addresses four questions.

Algorithm 1 Adaptive Availability Mask Train-
ing (AAMT)
Require: Training data (X, y, a), validation data

(Xv, yv, av), groups G1:K, ﬁnal budget B,
update interval T

1: Initialize MLP parameters θ and group prob-
abilities p from uniform, importance, and
available missingness components

2: Project p so �

k pk|Gk| = Bd

3: for epoch e = 1, . . . , E do

4:
Set curriculum factor qe = 0.5 + 0.5(e −
1)/(E −1)

5:
for minibatch (xb, yb, ab) do

6:
Sample group deletions using probabil-
ities qep

7:
Form clean input ϕ(xb, ab) and masked
input ϕ(xb, mb ∧ab)

8:
Update θ using Eq. 5

9:
end for

10:
if e is a multiple of T then

11:
Measure each validation deletion loss
increase using Eq. 3

12:
Update probabilities using Eq. 4 and
re-project to budget

13:
end if

14: end for

15: return trained predictor fθ and sampler his-
tory

RQ1: Robustness. Does AAMT improve chance-
normalized retention under important-feature and
correlated-group deletion relative to a clean MLP,
feature-uniform masking, ﬁxed-importance mask-
ing, and matched group-uniform masking?
RQ2: Clean-data cost. What clean predictive per-
formance is traded for robustness?
RQ3: Adaptation value. Does
updating
group
probabilities
improve
over
a
matched
frozen
sampler initialized from the same information?
RQ4: Mechanism. Are
results
associated
with
sampler concentration, feature grouping, impor-
tance alignment, or clean–masked gradient agree-
ment?

The primary scientiﬁc hypothesis was that
AAMT would exceed all three masked MLP con-
trols while keeping median clean-score degrada-
tion below 1%. The implemented decision rule
required a positive mean diﬀerence, a positive 95%
conﬁdence interval lower bound, a Holm-adjusted

4
```

[EXTRACTION_LIMITATION: physical PDF page 005: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
p < 0.05, and wins on more than half of datasets
for every masked-control comparison. This inten-
tionally demanding gate was evaluated after the
full corrected run.

4.2 Datasets

The study uses nine public, Kaggle-hosted clas-
siﬁcation datasets rather than synthetic research
data. Synthetic observations are used only in
implementation-level correctness checks and never
enter the empirical comparisons. Table 1 sum-
marizes the evaluated datasets. Horse Colic and
Mushroom contain natural missingness; retrospec-
tive lesion and pathology ﬁelds were excluded from
Horse Colic to better represent a pre-outcome
prediction setting. The remaining datasets are
evaluated under constructed feature deletions.

Each
replication
uses
a
stratiﬁed
65%/15%/20% train/validation/test split. The
ﬁve split and model seeds are 20240817–20240821.
Exact duplicate feature rows are assigned to only
one partition through stratiﬁed grouped splitting.
Imputation, scaling, categorical encoding, feature
grouping, and feature importance are reﬁtted
using
only
the
training
partition.
Numerical
features are median-imputed and standardized;
categorical features are mapped by a training-
ﬁtted ordinal encoder for non-CatBoost methods.
Natural availability is stored before imputation.
CatBoost instead receives raw categorical values
and an explicit masked category.

4.3 Comparators

Twelve methods are evaluated. Classical compara-
tors are class-balanced logistic regression, ran-
dom forest, histogram gradient boosting, conven-
tional gradient boosting, XGBoost, and CatBoost.
At evaluation, unavailable numerical values are
replaced by training values (means for the gen-
eral classical pipeline and medians for CatBoost),
while unavailable categorical values for CatBoost
use a dedicated category. These cross-family com-
parisons are descriptive because the tree models
do not share the neural availability-indicator rep-
resentation.

The controlled neural family contains six
methods: a clean residual MLP; a ﬁve-member
random-subspace ensemble; an MLP trained with
an exact count of uniformly selected feature dele-
tions; an MLP trained with ﬁxed random-forest

5

importance weights; a matched static group-
uniform MLP; and AAMT. The four single-MLP
masking methods use the same backbone, clean
and masked cross-entropy terms, consistency coef-
ﬁcient, 0.3 ﬁnal expected deletion budget, 400
epochs, and split/model seeds. Group-uniform
masking additionally uses the same groups and
curriculum as AAMT, isolating the adaptive prob-
ability update.

All hyperparameters are ﬁxed across datasets.
Logistic regression uses at most 1,000 iterations;
random forest uses 200 trees; histogram gradient
boosting uses 200 iterations; XGBoost uses 300
depth-6 trees with learning rate 0.08, row and
column subsampling of 0.9; CatBoost uses 300
depth-6 trees with learning rate 0.08 and balanced
class weights. Implementations use scikit-learn
[18], XGBoost [13], and CatBoost [14].

4.4 Feature-shift protocol

Each trained model is evaluated on clean data and
ﬁve shift scenarios at requested deletion fractions
0.1, 0.2, 0.3, and 0.4:

1. Random: an exact rounded count of eligible
features is sampled uniformly.
2. Important: features with the greatest training-
ﬁtted random-forest impurity importance are
deleted.
3. Least important: features with the smallest
importance are deleted.
4. Correlated group: a subset of complete-linkage
groups whose total size is closest to the
requested count is deleted.
5. Empirical missingness: a training missingness
pattern is sampled and truncated or extended,
when possible, toward the requested count.

Random,
correlated-group,
and
empirical
masks have ten replicates per split, budget, and
scenario; important and least-important deletion
are deterministic within a split. Evaluation masks
are generated once, stored in a manifest, and
reused by every method and ablation. Requested
and realized budgets are both recorded. Discrete-
ness necessarily makes exact fractions impossible
for low-dimensional datasets: for example, delet-
ing one of four Iris features realizes 0.25 even
when the requested fraction is 0.1 or 0.2. Empir-
ical Mushroom patterns remove only one natu-
rally missing-capable feature, so higher requested
```

## PDF Page 007

```text
Table 1 Datasets used in the corrected full experiment. The primary metric is ROC AUC for binary tasks, macro
one-vs-rest ROC AUC for Iris, and macro F1 for Red Wine and Horse Colic. Natural-missingness percentages are
approximate training-split cell rates averaged over ﬁve splits.

Dataset
Rows
Features
Classes
Duplicate rows
Primary metric
Natural
missingness

Iris
150
4
3
3
Macro ROC AUC
No
Mushroom
8,124
22
2
0
ROC AUC
1.39%
Breast
Cancer
Wisconsin

569
30
2
0
ROC AUC
No

Credit Card Fraud
284,807
30
2
1,081
ROC AUC
No
Pima Diabetes
768
8
2
0
ROC AUC
No
Red Wine Quality
1,599
11
6
240
Macro F1
No
Default of Credit
Card Clients

30,000
23
2
56
ROC AUC
No

Citrus
10,000
5
2
0
ROC AUC
No
Horse Colic
299
21
3
10
Macro F1
29.3%

empirical budgets cannot always be realized.
These discrepancies are retained and reported
rather than hidden.

4.5 Endpoints and inference

Let sdmsb be the primary score for dataset d,
method m, scenario s, and budget b; let sclean

dm
be
the method’s clean score; and let schance

d
be the
chance score. Chance is 0.5 for ROC AUC and the
macro F1 of a majority-class predictor for macro
F1. The chance-normalized retention is

Rdmsb =
sdmsb −schance

d
sclean

d
+ 10−12 .
(6)

dm
−schance

A value of one matches the method’s clean advan-
tage over chance; zero is chance; negative values
are worse than chance; and values above one are
possible when a mask improves the score.

The primary endpoint is the dataset-level
mean of Eq. 6 over important and correlated-
group deletion, all four budgets, and the ﬁve
split/model replications. Mask replicates are ﬁrst
averaged within the stored scenario–budget score,
so they are not independent inferential units.
Random and least-important deletion form a bal-
anced secondary endpoint. Empirical missingness
is exploratory because only two datasets support
it.

For the ﬁve primary neural methods, an
omnibus Friedman test compares dataset-level
endpoints. AAMT is then paired with each of four
controls using two-sided Wilcoxon signed-rank

tests [19]; four primary p-values are adjusted by
Holm’s procedure [20]. Eﬀect summaries include
the mean and median paired diﬀerence, rank-
biserial correlation, wins/ties/losses, and a 95%
percentile conﬁdence interval from 5,000 boot-
strap resamples of the nine dataset-level paired
diﬀerences. Because there are only nine experi-
mental units, we emphasize eﬀect estimates and
intervals rather than dichotomous signiﬁcance.

4.6 Reproducibility and AI-use
disclosure

The full workﬂow is contained in one restartable
Jupyter notebook. It downloads missing Kaggle
datasets when credentials and access permit, ver-
iﬁes ﬁle checksums, constructs splits, trains all
models, freezes evaluation masks, runs correctness
assertions, exports replicate-level metrics, and
produces the statistical report. The corrected pro-
tocol is version corrected v1, notebook version
0.5.0. The completed run used Python 3.11.14,
NumPy 2.4.6, and scikit-learn 1.9.0 on Linux.
Every reported number in this manuscript was
read from artifacts/corrected full; a previ-
ous uncorrected run is excluded from all claims.

A generative AI system (OpenAI Codex)
assisted with the initial prose draft, LaTeX orga-
nization, and consistency checking against the
exported result ﬁles. It was not used to create
research data, select observations, alter experi-
mental outputs, or determine statistical results.
The human author is responsible for verifying the

6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Dataset | Rows | Features | Classes | Duplicate rows | Primary metric | Natural |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | missingness |
| Iris | 150 | 4 | 3 | 3 | Macro ROC AUC | No |
| Mushroom | 8,124 | 22 | 2 | 0 | ROC AUC | 1.39% |
| Breast Cancer | 569 | 30 | 2 | 0 | ROC AUC | No |
| Wisconsin |  |  |  |  |  |  |
| Credit Card Fraud | 284,807 | 30 | 2 | 1,081 | ROC AUC | No |
| Pima Diabetes | 768 | 8 | 2 | 0 | ROC AUC | No |
| Red Wine Quality | 1,599 | 11 | 6 | 240 | Macro F1 | No |
| Default of Credit | 30,000 | 23 | 2 | 56 | ROC AUC | No |
| Card Clients |  |  |  |  |  |  |
| Citrus | 10,000 | 5 | 2 | 0 | ROC AUC | No |
| Horse Colic | 299 | 21 | 3 | 10 | Macro F1 | 29.3% |

## PDF Page 008

```text
manuscript, references, interpretations, and ﬁnal
submitted version.

5 Results

5.1 Primary robustness endpoint

The primary methods were not equivalent under
the dataset-level omnibus comparison (Friedman
statistic =
16.7111, p
=
0.0022), but the
ordering did not support the proposed advan-
tage of adaptive group masking. As Table 2
shows, ﬁxed-importance masking had the high-
est mean primary retention (0.8911), followed
by
feature-uniform
masking
(0.8811).
AAMT
achieved
0.8268.
Its
mean
was
higher
than
the random-subspace ensemble (0.8061), matched
group-uniform masking (0.7929), and the clean
MLP (0.7090), but its mean dataset rank was 6.00
because gains were inconsistent across datasets.

Figure 1 displays the paired dataset trajecto-
ries for the ﬁve neural methods used in primary
inference. The two simple feature-level corrup-
tion controls have both the largest means and
the smallest across-dataset standard deviations.
AAMT performs strongly on several datasets,
notably Horse Colic, but its low Citrus endpoint
creates substantially greater dispersion.

Table 3 gives the prespeciﬁed paired con-
trasts. AAMT exceeded the clean MLP by 0.1179
on average, but the 95% interval was wide and
the Holm-adjusted p-value was 0.2969. Relative
to feature-uniform and ﬁxed-importance mask-
ing, the AAMT diﬀerences were negative, with
losses on ﬁve and seven of nine datasets, respec-
tively. AAMT exceeded matched group-uniform
masking by 0.0339 on average, but the inter-
val included zero and the adjusted p-value was
0.8516. Consequently, the positive method-claim
gate failed.

An exploratory contrast helps interpret this
result. Feature-uniform masking exceeded the
clean MLP on all nine datasets by 0.1721 on
average (unadjusted Wilcoxon p = 0.0039), and
ﬁxed-importance masking also exceeded it on all
nine by 0.1821 (p = 0.0039). These comparisons
were not part of the four AAMT-centered primary
tests, so they should be treated as post hoc. Never-
theless, their consistency suggests that the failure
is speciﬁc to the tested adaptive group mechanism
rather than to corruption training as a whole.

7

5.2 Clean-data cost

Median relative clean-score degradation of AAMT
against the clean MLP was 0.020%, meeting the
prespeciﬁed below-1% median requirement. The
mean degradation was 1.34%, driven by Red Wine
Quality, where AAMT’s macro F1 decreased from
0.3000 to 0.2608 (13.07% relative). Credit Card
Fraud decreased by 1.22%. AAMT improved clean
scores on Diabetes, Horse Colic, and Iris and tied
the clean MLP on Mushroom. Table 4 shows that
a small median cost does not imply uniformly
negligible clean-data harm.

5.3 Secondary and
natural-missingness endpoints

The secondary endpoint averaged random and
least-important deletion. AAMT exceeded the
clean MLP by 0.0724 on average (95% inter-
val [0.0145, 0.1355]; unadjusted Wilcoxon p =
0.0977), but was below feature-uniform masking
by 0.0253 ([−0.1155, 0.0511]; p = 0.3594) and
ﬁxed-importance masking by 0.0156 ([−0.1139,
0.0833]; p = 0.4961). It exceeded group-uniform
masking
by
0.0377
([−0.0098,
0.1003];
p
=
1.0000). Thus, the secondary scenarios lead to the
same qualitative conclusion: corruption training
can help, but no adaptive advantage is established.

Only Mushroom and Horse Colic support
empirical-missingness masks, so this endpoint is
descriptive. Across those two datasets, AAMT-
minus-clean retention averaged 0.0677, AAMT-
minus-uniform 0.0980, AAMT-minus-importance
0.1220, and AAMT-minus-group-uniform 0.1108.
No inferential p-values were calculated because
two datasets cannot support the intended cross-
dataset claim.

5.4 Controlled ablations

Nine AAMT conﬁgurations were rerun for all
datasets and seeds using the same evaluation
mask manifest. Table 5 and Fig. 2 report diﬀer-
ences relative to full AAMT. Replacing learned
groups with singleton groups produced the largest
mean endpoint, 0.8765, an increase of 0.0496,
but the across-dataset diﬀerence was variable
and not signiﬁcant (p = 0.3594). Freezing the
full sampler’s initial distribution (“no adapta-
tion”) yielded 0.8062; its mean diﬀerence from full
AAMT was −0.0206 and the unadjusted paired
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Table 2 Primary chance-normalized retention over important-feature and correlated-group deletion. Mean, median, and
standard deviation are across nine dataset-level endpoints. Mean rank is calculated within each dataset over all 12
methods; lower is better.

Method
Mean
Median
SD
Mean rank

Fixed-importance MLP
0.8911
0.9024
0.0704
2.11
Feature-uniform MLP
0.8811
0.9027
0.0698
2.67
AAMT
0.8268
0.8755
0.1653
6.00
Random-subspace ensemble
0.8061
0.8365
0.1237
5.11
Group-uniform MLP
0.7929
0.7971
0.1359
5.78
Random forest
0.7813
0.7691
0.1439
5.44
Logistic regression
0.7750
0.8111
0.1568
5.89
XGBoost
0.7331
0.7498
0.1265
8.78
CatBoost
0.7273
0.7465
0.1400
7.89
Clean MLP
0.7090
0.7312
0.1393
9.22
Histogram gradient boosting
0.6098
0.6812
0.2401
10.33
Gradient boosting
0.5433
0.7466
0.5083
8.78

Fig. 1 Dataset-level primary retention for the ﬁve inferential methods. Thin gray lines connect the same dataset; black
diamonds and the thick line show means across nine datasets. The dashed horizontal line marks clean-equivalent retention.

p-value was 0.8203. Therefore, the ablation pro-
vides no evidence that the adaptive update adds
dependable value.

Removing consistency reduced the mean end-
point by 0.0317 and lost to the full method on

seven of nine datasets (p
=
0.0977). Updat-
ing more frequently (every ﬁve epochs) or less
frequently (every 30 epochs) both reduced the
mean by approximately 0.048. These ablation

8
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 010

```text
Table 3 Primary paired comparisons, reported as AAMT minus baseline at the dataset level. Conﬁdence intervals are
5,000-resample percentile bootstrap intervals. Rank-biserial correlation is positive when AAMT tends to be larger. W–L
gives wins and losses; there were no ties. pHolm adjusts the four Wilcoxon tests.

Baseline
Mean diﬀ.
Median diﬀ.
95% CI
Rank-biserial
W–L
pHolm

Clean MLP
0.1179
0.1102
[0.0331, 0.2097]
0.6889
6–3
0.2969
Feature-uniform MLP
−0.0543
−0.0249
[−0.1693, 0.0421]
−0.3333
4–5
0.8516
Fixed-importance MLP
−0.0643
−0.0206
[−0.1780, 0.0349]
−0.5556
2–7
0.4922
Group-uniform MLP
0.0339
0.0196
[−0.0176, 0.0940]
0.2444
5–4
0.8516

Table 4 Mean clean primary scores across ﬁve splits for the clean MLP and AAMT. Relative degradation is
(sclean MLP −sAAMT)/|sclean MLP|; negative values favor AAMT.

Dataset
Clean MLP
AAMT
Relative degradation

Breast Cancer
0.9926
0.9896
0.30%
Citrus
0.9995
0.9993
0.02%
Credit Card Fraud
0.9750
0.9631
1.22%
Default Credit
0.7702
0.7661
0.53%
Diabetes
0.8719
0.8904
−2.11%
Horse Colic
0.4424
0.4460
−0.81%
Iris
0.9950
0.9963
−0.13%
Mushroom
1.0000
1.0000
0.00%
Red Wine
0.3000
0.2608
13.07%

tests are exploratory and are not multiplicity-
adjusted; they identify sensitivities rather than
conﬁrm component eﬀects.

5.5 Sampler diagnostics and
eﬃciency

The adaptive sampler often moved toward bound-
ary probabilities. The prespeciﬁed concentration
ﬂag—maximum ﬁnal group probability above 0.9
or normalized entropy below 0.25—was positive
in 39 of 45 dataset–seed runs. The median max-
imum group-deletion probability was 1.0; mean
normalized entropy was 0.4996. Final probability
and initial group importance had mean Spearman
correlation 0.3754 but high between-run variation
(standard deviation 0.4660). Figure 3 illustrates
probability trajectories for three runs; abrupt
switches and saturated probabilities are visible.

Clean and masked loss gradients were usu-
ally aligned: mean cosine similarity was 0.5773,
with only two of 45 values below zero. The simple
redundancy proxy 1−K/d was not associated with
AAMT’s advantage over group-uniform masking
(Spearman ρ = 0.1667, p = 0.6682 across nine
datasets). Consequently, neither global feature
redundancy nor frequent gradient conﬂict explains

9

the result on its own. The concentration evidence
is compatible with an unstable adaptive policy,
but the observational diagnostics do not establish
causality.

AAMT training took a median 1.096 times
the feature-uniform MLP time and 1.014 times
the group-uniform MLP time in the recorded eﬃ-
ciency runs. All single-MLP variants have the
same inference architecture; median measured
AAMT inference time was 0.985 times clean-
MLP time, a diﬀerence consistent with timing
noise. Adaptation therefore adds modest training
overhead but no architectural inference overhead.

6 Discussion

6.1 What the experiment supports

The study supports two distinct conclusions.
First,
input-mask
training
is
valuable
under
feature-set shift in this protocol. Feature-uniform
and
ﬁxed-importance
masking
were
the
two
strongest methods by mean retention, and each
exceeded the clean MLP on all nine primary
dataset endpoints in a post-hoc paired compari-
son. Their standard deviations were also less than
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Baseline | Mean diff. | Median diff. | 95% CI | Rank-biserial | W–L | pHolm |
| --- | --- | --- | --- | --- | --- | --- |
| Clean MLP<br>Feature-uniform MLP<br>Fixed-importance MLP<br>Group-uniform MLP | 0.1179<br>−0.0543<br>−0.0643<br>0.0339 | 0.1102<br>−0.0249<br>−0.0206<br>0.0196 | [0.0331, 0.2097]<br>[−0.1693, 0.0421]<br>[−0.1780, 0.0349]<br>[−0.0176, 0.0940] | 0.6889<br>−0.3333<br>−0.5556<br>0.2444 | 6–3<br>4–5<br>2–7<br>5–4 | 0.2969<br>0.8516<br>0.4922<br>0.8516 |

### Detected grid for Table 4

| Dataset | Clean MLP | AAMT | Relative degradation |
| --- | --- | --- | --- |
| Breast Cancer | 0.9926 | 0.9896 | 0.30% |
| Citrus | 0.9995 | 0.9993 | 0.02% |
| Credit Card Fraud | 0.9750 | 0.9631 | 1.22% |
| Default Credit | 0.7702 | 0.7661 | 0.53% |
| Diabetes | 0.8719 | 0.8904 | −2.11% |
| Horse Colic | 0.4424 | 0.4460 | −0.81% |
| Iris | 0.9950 | 0.9963 | −0.13% |
| Mushroom | 1.0000 | 1.0000 | 0.00% |
| Red Wine | 0.3000 | 0.2608 | 13.07% |

## PDF Page 011

```text
Table 5 Ablation primary endpoints. Diﬀerence, wins, and losses compare each variant with full AAMT across nine
datasets. Wilcoxon p-values are exploratory and unadjusted.

Variant
Mean retention
Mean diﬀ.
Median diﬀ.
Wins
Losses
p

Singleton training groups
0.8765
0.0496
0.0106
7
2
0.3594
Full AAMT
0.8268
0
0
–
–
–
No clean loss
0.8071
−0.0197
−0.0018
4
5
0.6523
No adaptive update
0.8062
−0.0206
0.0082
6
3
0.8203
No curriculum
0.8044
−0.0225
−0.0034
4
5
0.7344
Fixed group importance
0.7969
−0.0299
0.0025
5
4
1.0000
No consistency
0.7951
−0.0317
−0.0059
2
7
0.0977
Update every 5 epochs
0.7784
−0.0484
−0.0078
3
6
0.4258
Update every 30 epochs
0.7783
−0.0485
−0.0025
2
7
0.2031

Fig. 2 Dataset-level ablation diﬀerences relative to full AAMT. Open circles are individual datasets and black diamonds
are means. Positive values favor the ablation.

half that of AAMT. These controls should there-
fore be treated as serious baselines, not weak
ablations.

Second, the adaptive group mechanism tested
here does not provide evidence of improvement.
AAMT’s point estimate is below both feature-level
controls, its adjusted comparisons are nonsignif-
icant, and freezing adaptation does not create

a detectable loss. This distinction matters: com-
paring AAMT only with clean training would
have produced a favorable average diﬀerence and
could have encouraged a positive method claim.
Matched masked controls change the conclusion.

The result is consistent with several possible
mechanisms. Marginal validation-loss estimates
can be noisy, particularly for small validation sets
and interacting groups. Multiplicative updates

10
```

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 012

```text
Fig. 3 Examples of adaptive group-deletion probability trajectories. Each line represents one training-split feature group.
Saturation at probability one and large reallocations are common in these examples. The ﬁgure is descriptive; the runs were
selected automatically from stored sampler-history ﬁles rather than by outcome.

can amplify that noise and drive probabilities
toward their constraints. Group deletion also
changes multiple variables at once and can be
coarser than the ﬁxed expected budget, whereas
feature-uniform and ﬁxed-importance masks use
an exact feature count during training. Finally,
current damage is not necessarily the best curricu-
lum target: repeatedly deleting the most damag-
ing groups may reduce exposure to the broader
mask distribution evaluated at test time. These
are hypotheses generated by the diagnostics, not
causal ﬁndings.

6.2 Implications for robust tabular
learning

For practitioners, the direct recommendation is
conservative. When deployment may lose columns,
concatenate availability indicators and test simple
feature-level corruption before adding an adaptive
policy. Uniform masking requires no importance
model and was close to ﬁxed-importance mask-
ing in mean retention. Fixed-importance masking
was best here, but its dependence on potentially
biased impurity importance and an additional
ﬁtted forest should be considered.

For researchers, the ﬁndings motivate more
disciplined adaptive-mask evaluations. At mini-
mum, a new sampler should be compared with
feature-uniform, ﬁxed-importance, and matched
group-static controls at equal expected deletion
budgets and training compute. Evaluation masks
should be method-independent and stored. Cross-
dataset claims should use datasets as inferential
units rather than treating repeated masks as
independent observations. Clean-score trade-oﬀs

11

should be reported per dataset because a favorable
median can hide severe regressions.

Future adaptive policies could place explicit
lower and upper probability bounds, use trust-
region or tempered updates, estimate damage
with repeated validation subsamples, optimize
coverage as well as current loss, or learn a distribu-
tionally robust objective over masks. A separate
direction is to combine simple corruption with a
stronger backbone such as TabM [16]. The present
experiment cannot determine whether a diﬀerent
backbone would reverse the ordering.

6.3 Limitations and threats to
validity

The conclusions are limited in several important
ways.

1. Number
and
origin
of
datasets. Nine
datasets permit dataset-level inference but still
provide low statistical power. All are Kaggle-
hosted copies, several originate from UCI [21],
and only two contain natural missingness. Kag-
gle availability is not a random sample of
deployment environments.
2. One controlled neural backbone. The prin-
cipal comparisons use one transparent resid-
ual MLP. Tree models broaden the descrip-
tive comparison, but no second modern neural
backbone was trained. Architecture–sampler
interactions remain unknown.
3. Approximate
related
methods.
The
random-subspace ensemble is not an exact
Learn++.MF reproduction, and marginalized
```

## PDF Page 013

```text
corrupted features and recent masked tab-
ular architectures were not reimplemented.
The study supports comparisons with the
implemented controls only.
4. Fixed hyperparameters. A shared ﬁxed pol-
icy prevents per-dataset tuning from confound-
ing the control comparison, but it can under-
state the achievable performance of all methods
and may interact with AAMT concentration.
5. Importance
estimator.
Both
ﬁxed-
importance masking and AAMT initialization
use random-forest impurity importance. Such
importance can be unstable or biased. It is
ﬁtted only on training data, avoiding test
leakage, but alternative importance estimators
may change results.
6. Budget
discreteness. Requested deletion
fractions cannot always be realized exactly,
especially on Iris, Citrus, and empirical Mush-
room masks. Methods share the realized evalu-
ation masks, so paired fairness is preserved, but
interpretation as a continuous budget curve is
limited.
7. Constructed shifts. Important and corre-
lated deletion are useful stress tests, not esti-
mates of deployment probabilities. Natural
missingness patterns are sampled from training
data and do not model every missing-not-at-
random process.
8. Post-hoc diagnostics. Sampler concentra-
tion, gradient cosine, redundancy associations,
and simple-masking comparisons with the clean
MLP
are
diagnostic
or
exploratory.
They
should not be interpreted as conﬁrmatory
causal tests.
9. Novelty and scope. This paper does not
claim that adaptive masking is universally inef-
fective or that AAMT is the ﬁrst adaptive
corruption method. The contribution is the
controlled empirical result for the explicitly
deﬁned procedure and protocol.

7 Conclusion

Adaptive feature-group masking is intuitively
appealing: train more often on the deletions
that currently hurt most. In this controlled nine-
dataset study, that intuition did not translate into
an advantage over simple corruption. AAMT’s
mean primary retention was lower than feature-
uniform and ﬁxed-importance masking, the paired

uncertainty intervals crossed zero, and the posi-
tive claim gate failed. The adaptive update itself
was not supported by its matched no-adaptation
ablation, while sampler probabilities frequently
concentrated at their boundaries.

The result does not imply that robustness
training failed. On the contrary, uniform and
ﬁxed-importance masking were strong across the
evaluated feature shifts, usually with little median
clean-score cost. The practical and methodologi-
cal lesson is that adaptive masking should earn
its complexity against matched simple controls.
Reporting a well-controlled negative result pre-
vents an improvement over clean training from
being mistaken for evidence that adaptation is
responsible.

Supplementary
information.
Online
Resource 1 is the executable Jupyter notebook
aamt feature shift research.ipynb,
contain-
ing
dataset
acquisition,
preprocessing,
model
training, correctness checks, evaluation, anal-
ysis, and export cells. Online Resource 2 is a
compressed artifact package containing the envi-
ronment and conﬁguration records, dataset rules
and
checksum
audits,
frozen
evaluation-mask
manifest,
replicate-level
metrics,
method-level
results, ablations, sampler histories and diagnos-
tics, eﬃciency measurements, and statistical-test
output. Raw third-party datasets are not redis-
tributed and remain subject to their source
licenses.

Statements and Declarations

Funding.
No funding was received for conduct-
ing this study or preparing this manuscript.

Competing interests.
The author has no rele-
vant ﬁnancial or non-ﬁnancial interests to disclose.

Ethics approval.
Not applicable. This compu-
tational study analyzes public, previously released
benchmark datasets and collected no new human-
participant or animal data.

Consent to participate.
Not applicable.

Consent for publication.
Not applicable.

Data availability.
The third-party datasets are
publicly available from the Kaggle dataset pages
listed in Appendix A. Access and reuse remain

12
```

## PDF Page 014

```text
subject to each dataset’s license and, where appli-
cable, Kaggle authentication and terms. Check-
sums identifying the exact ﬁles used, generated
result tables, and frozen evaluation-mask mani-
fests are provided in Online Resource 2.

Code availability.
The complete executable
workﬂow is provided as Online Resource 1 in
aamt feature shift research.ipynb,
protocol
corrected v1, version 0.5.0. The corresponding
environment record, conﬁguration, execution arti-
facts, and statistical outputs are provided in
Online Resource 2.

Author contributions.
Harmanan Gurvinder
Kohli: Conceptualization, Methodology, Software,
Validation, Formal analysis, Investigation, Data
curation, Visualization, Writing–original draft,
and Writing–review and editing.

13
```

## PDF Page 015

```text
Appendix A
Dataset access
and licensing

Table A1 records the Kaggle-hosted sources and
licenses captured by the executed notebook on 29
August 2026. The Breast Cancer Wisconsin copy
has non-commercial and share-alike restrictions.
Only derived metrics and checksums are included
in Online Resource 2; raw third-party datasets are
not redistributed.

Appendix B
Dataset-level
primary
endpoints

Table A2 exposes the heterogeneity behind the
paired comparisons. In particular, AAMT per-
forms well on Horse Colic but poorly on Citrus
relative to simple feature-level masking. This het-
erogeneity motivates the dataset-level analysis
and cautions against reporting only a grand mean.

References

[1] Cheng, Z.-J., Jia, Z., Zhou, Z., Li, Y.-F.,

Guo, L.-Z.: TabFSBench: Tabular bench-
mark for feature shifts in open environments.
In: Proceedings of the 42nd International
Conference on Machine Learning. Proceed-
ings of Machine Learning Research, vol. 267,
pp. 10025–10089. PMLR, Vancouver, Canada
(2025). https://proceedings.mlr.press/v267
/cheng25e.html

[2] Globerson, A., Roweis, S.: Nightmare at test

time: Robust learning by feature deletion. In:
Advances in Neural Information Processing
Systems, vol. 19 (2006)

[3] Dekel, O., Shamir, O., Xiao, L.: Learning to

classify with missing and corrupted features.
Machine Learning 81(2), 149–178 (2010) ht
tps://doi.org/10.1007/s10994-009-5124-8

[4] Chechik, G., Heitz, G., Elidan, G., Abbeel,

P., Koller, D.: Max-margin classiﬁcation of
data with absent features. Journal of Machine
Learning Research 9, 1–21 (2008)

[5] Maaten, L., Chen, M., Tyree, S., Weinberger,

K.: Learning with marginalized corrupted

features. In: Proceedings of the 30th Inter-
national Conference on Machine Learning.
Proceedings of Machine Learning Research,
vol. 28, pp. 410–418. PMLR, Atlanta, Geor-
gia, USA (2013). https://proceedings.mlr.pr
ess/v28/vandermaaten13.html

[6] Polikar, R., DePasquale, J., Mohammed,

H.S.,
Brown,
G.,
Kuncheva,
L.I.:
Learn++.MF: A random subspace approach
for the missing feature problem. Pattern
Recognition 43(11), 3817–3832 (2010) https:
//doi.org/10.1016/j.patcog.2010.05.028

[7] Demˇsar, J.: Statistical comparisons of clas-

siﬁers over multiple data sets. Journal of
Machine Learning Research 7, 1–30 (2006)

[8] Little, R.J.A., Rubin, D.B.: Statistical Analy-

sis with Missing Data, 3rd edn. Wiley, Hobo-
ken, New Jersey, USA (2019). https://doi.or
g/10.1002/9781119482260 . https://doi.org/
10.1002/9781119482260

[9] Garc´ıa-Laencina, P.J., Sancho-G´omez, J.-L.,

Figueiras-Vidal, A.R.: Pattern classiﬁcation
with missing data: A review. Neural Comput-
ing and Applications 19(2), 263–282 (2010)
https://doi.org/10.1007/s00521-009-0295-6

[10] Srivastava, N., Hinton, G., Krizhevsky, A.,

Sutskever, I., Salakhutdinov, R.: Dropout:
A simple way to prevent neural networks
from overﬁtting. Journal of Machine Learning
Research 15, 1929–1958 (2014)

[11] Breiman,
L.:
Random
forests.
Machine
Learning 45, 5–32 (2001) https://doi.org/10
.1023/A:1010933404324

[12] Friedman, J.H.: Greedy function approxi-

mation: A gradient boosting machine. The
Annals of Statistics 29(5), 1189–1232 (2001)
https://doi.org/10.1214/aos/1013203451

[13] Chen, T., Guestrin, C.: XGBoost: A scal-

able tree boosting system. In: Proceedings of
the 22nd ACM SIGKDD International Con-
ference on Knowledge Discovery and Data
Mining, pp. 785–794 (2016). https://doi.org/
10.1145/2939672.2939785 . https://doi.org/
10.1145/2939672.2939785

14
```

[EXTRACTION_LIMITATION: Table A1 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table A2 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 016

```text
Table A1 Dataset access records used by the study. URLs should be rechecked immediately before submission because
hosted content and licenses can change.

Dataset
Kaggle dataset URL
Recorded license

Iris
https://www.kaggle.com/datasets/uciml/iris
CC0-1.0
Mushroom
https://www.kaggle.com/datasets/uciml/mushroom-classification
CC0-1.0
Breast Cancer Wisconsin
https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data
CC-BY-NC-SA-4.0
Credit Card Fraud
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
DbCL-1.0
Pima Diabetes
https://www.kaggle.com/datasets/jamaltariqcheema/pima-indians-dia
betes-dataset

CC0-1.0

Red Wine Quality
https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-a
l-2009

DbCL-1.0

Default Credit
https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients
-dataset

CC0-1.0

Citrus
https://www.kaggle.com/datasets/joshmcadams/oranges-vs-grapefruit
CC0-1.0
Horse Colic
https://www.kaggle.com/datasets/uciml/horse-colic
CC0-1.0

Table A2 Dataset-level primary chance-normalized retention for the ﬁve inferential methods.

Dataset
Clean MLP
Group-uniform
AAMT
Feature-uniform
Fixed importance

Breast Cancer
0.8926
0.7971
0.8755
0.9702
0.9863
Citrus
0.4104
0.4902
0.4526
0.9027
0.9024
Credit Card Fraud
0.7583
0.8361
0.8736
0.8315
0.8737
Default Credit
0.8044
0.8326
0.7536
0.8626
0.8699
Diabetes
0.7312
0.7415
0.7194
0.7722
0.7903
Horse Colic
0.6764
0.7697
0.9816
0.7957
0.7879
Iris
0.8156
0.9551
0.9258
0.9171
0.9128
Mushroom
0.6447
0.9437
0.9632
0.9567
0.9796
Red Wine
0.6472
0.7702
0.8962
0.9211
0.9168

[14] Prokhorenkova, L., Gusev, G., Vorobev, A.,

Dorogush, A.V., Gulin, A.: CatBoost: Unbi-
ased boosting with categorical features. In:
Advances in Neural Information Processing
Systems, vol. 31 (2018)

[15] Grinsztajn, L., Oyallon, E., Varoquaux, G.:

Why do tree-based models still outperform
deep learning on typical tabular data? In:
Advances in Neural Information Processing
Systems, vol. 35 (2022). https://doi.org/10.5
2202/068431-0037 . https://doi.org/10.52202
/068431-0037

[16] Gorishniy, Y., Kotelnikov, A., Babenko, A.:

TabM: Advancing tabular deep learning with
parameter-eﬃcient ensembling. In: Interna-
tional Conference on Learning Representa-
tions (2025). https://arxiv.org/abs/2410.242
10

[17] Ren, W., Li, X., Chen, H., Rakesh, V., Wang,

Z., Das, M., Honavar, V.G.: TabLog: Test-
time adaptation for tabular data using logic
rules. In: Proceedings of the 41st Interna-
tional Conference on Machine Learning. Pro-
ceedings of Machine Learning Research, vol.

15

235, pp. 42417–42427. PMLR, Vienna, Aus-
tria (2024). https://proceedings.mlr.press/
v235/ren24b.html

[18] Pedregosa, F., Varoquaux, G., Gramfort, A.,

Michel, V., Thirion, B., Grisel, O., Blondel,
M., Prettenhofer, P., Weiss, R., Dubourg,
V., Vanderplas, J., Passos, A., Cournapeau,
D., Brucher, M., Perrot, M., Duchesnay,
E.: Scikit-learn: Machine learning in python.
Journal of Machine Learning Research 12,
2825–2830 (2011)

[19] Wilcoxon, F.: Individual comparisons by

ranking methods. Biometrics Bulletin 1(6),
80–83 (1945) https://doi.org/10.2307/3001
968

[20] Holm, S.: A simple sequentially rejective mul-

tiple test procedure. Scandinavian Journal of
Statistics 6(2), 65–70 (1979)

[21] Dua, D., Graﬀ, C.: UCI Machine Learning

Repository. University of California, Irvine,
School of Information and Computer Sciences
(2019). https://archive.ics.uci.edu/
```

### Detected grid for Table A1

| Dataset | Kaggle dataset URL | Recorded license |
| --- | --- | --- |
| Iris<br>Mushroom<br>Breast Cancer Wisconsin<br>Credit Card Fraud<br>Pima Diabetes<br>Red Wine Quality<br>Default Credit<br>Citrus<br>Horse Colic | https://www.kaggle.com/datasets/uciml/iris<br>https://www.kaggle.com/datasets/uciml/mushroom-classification<br>https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data<br>https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud<br>https://www.kaggle.com/datasets/jamaltariqcheema/pima-indians-dia<br>betes-dataset<br>https://www.kaggle.com/datasets/uciml/red-wine-quality-cortez-et-a<br>l-2009<br>https://www.kaggle.com/datasets/uciml/default-of-credit-card-clients<br>-dataset<br>https://www.kaggle.com/datasets/joshmcadams/oranges-vs-grapefruit<br>https://www.kaggle.com/datasets/uciml/horse-colic | CC0-1.0<br>CC0-1.0<br>CC-BY-NC-SA-4.0<br>DbCL-1.0<br>CC0-1.0<br>DbCL-1.0<br>CC0-1.0<br>CC0-1.0<br>CC0-1.0 |

### Detected grid for Table A2

| Dataset | Clean MLP | Group-uniform | AAMT | Feature-uniform | Fixed importance |
| --- | --- | --- | --- | --- | --- |
| Breast Cancer<br>Citrus<br>Credit Card Fraud<br>Default Credit<br>Diabetes<br>Horse Colic<br>Iris<br>Mushroom<br>Red Wine | 0.8926<br>0.4104<br>0.7583<br>0.8044<br>0.7312<br>0.6764<br>0.8156<br>0.6447<br>0.6472 | 0.7971<br>0.4902<br>0.8361<br>0.8326<br>0.7415<br>0.7697<br>0.9551<br>0.9437<br>0.7702 | 0.8755<br>0.4526<br>0.8736<br>0.7536<br>0.7194<br>0.9816<br>0.9258<br>0.9632<br>0.8962 | 0.9702<br>0.9027<br>0.8315<br>0.8626<br>0.7722<br>0.7957<br>0.9171<br>0.9567<br>0.9211 | 0.9863<br>0.9024<br>0.8737<br>0.8699<br>0.7903<br>0.7879<br>0.9128<br>0.9796<br>0.9168 |

## PDF Page 017

```text
Supplementary Files

This is a list of supplementary files associated with this preprint. Click to download.

ESM1reproduciblenotebook.zip

ESM1reproduciblenotebook.zip

ESM1reproduciblenotebook.zip

ESM2correctedresults.zip

ESM2correctedresults.zip

ESM2correctedresults.zip
```
