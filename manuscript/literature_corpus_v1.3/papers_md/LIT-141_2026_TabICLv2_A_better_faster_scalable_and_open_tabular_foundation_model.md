---
paper_id: "LIT-141"
original_filename: "2026 TabICLv2 A Better, Faster, Scalable, and Open Tabular Foundation Model.pdf"
original_relative_path: "papers/2026 TabICLv2 A Better, Faster, Scalable, and Open Tabular Foundation Model.pdf"
original_pdf_sha256: "d805d51506c224c9c59975536c610a5c2073ed988896b8da5d95a00dbf39c9f9"
title: "TabICLv2: A better, faster, scalable, and open tabular foundation model"
authors: "Qu, Jingang and Holzmüller, David and Varoquaux, Gaël and Le Morvan, Marine"
year: 2026
journal_or_conference: "Proceedings of the 43rd International Conference on Machine Learning"
doi: null
pdf_page_count: 79
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_PUBLISHER_OR_PROCEEDINGS_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Jingang Qu * 1 David Holzm¨uller * 1 Ga¨el Varoquaux 1 2 Marine Le Morvan 1

Abstract

RandomForest
ExtraTrees
FastaiMLP
EBM
TorchMLP
Mitra
TabICL
LimiX
TabPFNv2
xRFM
XGBoost
ModernNCA
LightGBM
CatBoost
TabM
TabDPT
RealMLP
RealTabPFN-2.5
TabICLv2

Default
Tuned
Tuned + Ens.
Pareto Front

�
× 100%

Tabular foundation models, such as TabPFNv2
and TabICL, have recently dethroned gradient-
boosted trees at the top of predictive benchmarks,
demonstrating the value of in-context learning
for tabular data. We introduce TabICLv2, a new
state-of-the-art foundation model for regression
and classification built on three pillars: (1) a
novel synthetic data generation engine designed
for high pretraining diversity; (2) various archi-
tectural innovations, including a new scalable
softmax in attention improving generalization to
larger datasets without prohibitive long-sequence
pretraining; and (3) optimized pretraining proto-
cols, notably replacing AdamW with the Muon
optimizer. On the TabArena and TALENT bench-
marks, TabICLv2 without any tuning surpasses
the performance of the current state of the art,
RealTabPFN-2.5 (hyperparameter-tuned, ensem-
bled, and fine-tuned on real data). With only mod-
erate pretraining compute, TabICLv2 generalizes
effectively to million-scale datasets under 50 GB
GPU memory while being markedly faster than
RealTabPFN-2.5. We provide extensive ablation
studies to quantify these contributions and foster
open research by releasing code for inference, pre-
training, and synthetic data generation at https:
//github.com/soda-inria/tabicl.

25%

Improvability = avg
�err −best
err

1. Introduction

Tabular data, whether stored in spreadsheets or databases, is
ubiquitous across applications ranging from healthcare to
credit card fraud detection (Borisov et al., 2022; Jesus et al.,
2022; Grinsztajn et al., 2025). While supervised learning on
tabular data has long been dominated by gradient-boosted

*Equal
contribution
1SODA
Team,
INRIA
Saclay,
Palaiseau,
France
2Probabl,
France.
Correspondence to:
Jingang
Qu
<jingang.qu@inria.fr>,
David
Holzm¨uller
<david.holzmuller@inria.fr>, Marine Le Morvan <marine.le-
morvan@inria.fr>.

Proceedings of the 43 rd International Conference on Machine
Learning, Seoul, South Korea. PMLR 306, 2026. Copyright 2026
by the author(s).

1

20%

15%

10%

5%

Optimal

10−1
100
101
102
103
104

Train time per 1K samples (s) (median)

Figure 1. Improvability vs. train time on TabArena (Erickson

et al., 2025). Improvability (lower is better) measures the relative
error gap to the best method, averaged across datasets. Train time
is training + inference in 8-fold cross-validation. For foundation
models, it is dominated by forward passes that perform in-context
learning. Default uses default hyperparameters; Tuned selects the
best of 200 random hyperparameter configurations on validation;
Tuned + Ens. applies post-hoc weighted ensemble of all configu-

rations. The runtime of TabICLv2 is measured on an H100 GPU,
while others are from TabArena. Results for inapplicable model-
dataset pairs are imputed with default RandomForest.

decision trees (Grinsztajn et al., 2022), both pretrained and
trained-from-scratch deep learning models have recently
been able to match or even surpass their accuracy on tables
with up to 100K samples (Erickson et al., 2025; Ye et al.,
2024). In particular, starting from TabPFN (Hollmann et al.,
2023), tabular foundation models (TFMs) have received a
lot of attention thanks to their ability to perform training and
inference in a single forward pass of a Transformer-based
architecture. The development of better TFMs also benefits
downstream adaptations, such as causal inference, genera-
tive modeling, joint predictive distributions, and simulation-
based inference (Ma et al., 2026; Robertson et al., 2025;
Balazadeh et al., 2025; Hollmann et al., 2025; Hassan et al.,
2026; Vetter et al., 2025). To foster this research, there is a
pressing need for fully open-source TFMs that rival closed-
source ones to democratize access to top-tier performance
and demystify the recipe behind top-performing TFMs.

Contributions
We introduce TabICLv2, a state-of-the-
art tabular foundation model, as shown in Figure 1. Our
contributions include architectural innovations (Section 3),
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 001: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

pretraining improvements (Section 4), a novel synthetic data
generator (Section 5), extensive evaluations (Section 6), and
an ablation study (Section 7).

2. Related Work

2.1. Tabular foundation models

Tabular foundation models (TFMs) based on Prior-data fit-
ted networks (PFNs, M¨uller et al., 2022) emerged as a
paradigm shift in tabular learning. Given a training set
and test input, a TFM qθ with parameters θ directly predicts
a distribution qθ(ytest | xtest, Dtrain) with a forward pass
on input (xtest, Dtrain). For a single dataset, it hence per-
forms in-context learning (ICL) without gradient updates.
For pretraining, given a prior p(D) from which datasets D
(train+test) can be sampled, TFMs are trained to minimize

�
−log qθ(ytest | xtest, Dtrain)

�
.

L(θ) = ED∼p(·)

Architectural perspectives.
TabPFN (Hollmann et al.,
2023) treats each row as a token and performs ICL over rows.
TabPFNv2 (Hollmann et al., 2025) moves to a cell-based de-
sign with alternating row and column attentions, where each
cell receives a separate representation. However, this incurs
O(n2m + nm2) complexity for a table with n rows and
m columns. TabPFN-2.5 (Grinsztajn et al., 2025) extends
TabPFNv2 with deeper networks. TabICL (Qu et al., 2025)
reduces the computational complexity to O(n2+nm2) via a
two-stage design: a lightweight column-then-row attention
first constructs fixed-dimensional row embeddings, after
which ICL is performed over these embeddings. Recent
work continues to innovate on these foundations, including
Mitra (Zhang et al., 2026), LimiX (Zhang et al., 2025), and
Orion-MSP (Bouadi et al., 2025).

Synthetic prior datasets.
Synthetic priors are central to
PFN-style TFMs. TabPFN uses structural causal models
(SCMs). TabICL and TabForestPFN (den Breejen et al.,
2024) extend these by mixing tree-based priors to inject
tree inductive biases. Mitra studies prior design princi-
ples and proposes mixed priors (SCM + tree ensembles)
to better control decision boundaries. TabPFNv2 enriches
priors with more sophisticated DAG construction and com-
putational mappings. LimiX introduces hierarchical SCMs
with controllable difficulty. Drift-Resilient TabPFN (Helli
et al., 2024) tackles temporal distribution shifts with a two-
level generative prior that modulates SCM parameters over
time. However, TabDPT (Ma et al., 2025) shows that large-
scale pretraining on real datasets can be competitive, and
Real-TabPFN (Garg et al., 2025) indicates that continued
pretraining on real datasets can improve TabPFNv2.

Fine-tuning, retrieval, and distillation.
Beyond pretrain-
ing, adaptation strategies for TFMs include (a) fine-tuning

2

to shift the learned prior toward a target distribution (Feuer
et al., 2024; Liu & Ye, 2025; Garg et al., 2025; Kolberg et al.,
2025; Rubachev et al., 2025), (b) retrieval-based context se-
lection to enhance compute-constrained scalability (Thomas
et al., 2024; Xu et al., 2025; Zhang et al., 2025; Sergazinov
& Yin, 2025), and (c) distilling TFMs into compact MLPs
or trees (Bonet et al., 2024; Mueller et al., 2024; Grinsztajn
et al., 2025).

LLM-based tabular models.
In parallel to table-native
TFMs, large language models (LLMs) have been adapted to
tabular data via table serialization and continued pretraining
(Hegselmann et al., 2023; Gardner et al., 2024; Dong et al.,
2025), which are promising but underperform TFMs when
sufficient training data is available.

2.2. Attention struggles with long-context generalization

Attention fading.
Attention is central to PFN-style TFMs.
But standard attention, based on softmax, suffers from atten-
tion fading (Veliˇckovi´c et al., 2025; Nakanishi, 2025): the
softmax denominator increases as context length n grows,
causing attention distributions to flatten and preventing
sharp focus on relevant tokens. This limits length gener-
alization, as models trained on shorter sequences cannot
maintain discriminative attention patterns when applied to
longer ones.

Temperature scaling.
To address attention fading, some
work focuses on softmax alternatives (Peters et al., 2019;
Ramapuram et al., 2025), which, however, require special-
ized implementations incompatible with the softmax ecosys-
tem, e.g., FlashAttention (Dao et al., 2022). We thus focus
on a less invasive solution: temperature scaling. Standard
attention (Vaswani et al., 2017) already incorporates a fixed
scaling temperature factor 1/

√

d to prevent dot-product
magnitudes from growing with dimension, but this does not
address length-dependent fading. YaRN (Peng et al., 2024)
scales temperature with context length for RoPE (Su et al.,
2024) extension, but the scaling is fixed and requires posi-
tional encoding. Recent work proposes dynamic alternatives.
Scalable Softmax (SSMax, Nakanishi, 2025) scales atten-
tion logits by s log n, where s is a learnable per-head param-
eter. Concurrent theoretical analysis (Chen et al., 2025) es-
tablishes that log n scaling is necessary to maintain attention
sharpness as context length n grows. Adaptive-Scalable Ent-
max (ASEntmax, Vasylenko et al., 2026) extends this with
content-aware scaling δ + β(log n)γ, where δ is a length-
independent constant offset, and β = softplus(MLP(X))
and γ = tanh(MLP(X)) are input-dependent. Selective At-
tention (Zhang et al., 2024) takes a different approach by in-
troducing query-dependent temperature τ(q) via lightweight
MLPs, decoupling the scaling from context length entirely.
```

[EXTRACTION_LIMITATION: physical PDF page 002: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

3. Architecture

The architecture of TabICLv2 is illustrated in Figure 2. Fol-
lowing TabICL, TabICLv2 chains column-wise embedding,
row-wise interaction, and dataset-wise ICL, thus preserv-
ing the efficiency of TabICL with a runtime complexity of
O(n2 + nm2) for tables with n rows and m columns. In
addition, we introduce several improvements that signifi-
cantly enhance performance without increasing model size
(see the ablation study in Section 7), placing it around 28M
parameters. In the following, we mark these improvements
with ▶. We focus below on architectural innovations. For
model configuration details (e.g., number of layers), refer
to Appendix A.4. We provide a short self-contained imple-
mentation of the TabICLv2 architecture for educational and
experimental purposes, inspired by nanoTabPFN (Pfefferle
et al., 2025), at

https://github.com/soda-inria/nanotabicl .

▶Repeated feature grouping. TabICL embeds each fea-
ture independently, which can lead to representation col-
lapse when features share similar distributions. TabPFNv2
and TabPFN-2.5 mitigate this collapse by grouping multiple
columns into single tokens, which also reduces the number
of effective features to improve efficiency, but this reduc-
tion may lose fine-grained feature information. We propose
repeated feature grouping, which places each feature into
multiple groups via circular shifts while preserving the num-
ber of effective features. Specifically, for a table with m
columns, we create m groups where the j-th group contains
columns at positions (j, j + 1, j + 3) mod m. Each group
is encoded by a shared linear layer Lin : R3 →Rd:

�
xi,j, xi,(j+1) mod m, xi,(j+3) mod m

�
.

E1[i, j] = Lin

The shift pattern (0, 1, 3) ensures that for tables with at least
7 columns, no pair of columns appears together in more
than one group. We show in Appendix A.1 that this pattern
generalizes to arbitrary group sizes, although we did not
observe consistent improvements from larger groups.

▶Target-aware embedding. We find it beneficial to inject
target information early. After repeated feature grouping
produces input data representation E1 ∈Rn×m×d, we add
target embeddings to each training token:

E2[i, j] = E1[i, j] + EmbedTAE(yi),
i ∈Dtrain,

where EmbedTAE is a linear layer for regression or a learn-
able lookup table for classification. Unlike TabPFNv2 ap-
pending the target as an additional column, we directly add
target embeddings to all features. This also helps mitigate
representation collapse because even when two features
share similar distributions, their association with target val-
ues often differs across samples. Unlike TabICL, which
compresses each row into a few tokens before seeing the

3

Columns (Features)

Rows (Samples)

Dataset-wise in-context learning
Transformer 
 with QASSMax

+

+

Circular feature 
shift by (0, 1, 3)

Training samples

Test samples

Repeated

feature
 grouping

Row-wise interaction

Transformer 

Linear( 
 )

Column-wise embedding
Transformer 
 with QASSMax

+
 Training 

+

samples

Target-aware embedding
(only for training samples)
 Test 
samples

Figure 2. Architecture of TabICLv2. Given an input X ∈Rn×m,

repeated feature grouping encodes columns into multiple groups
via circular shifts to break feature symmetries, and target-aware
embedding injects target information from the beginning. TFcol
embeds each feature through a set transformer, TFrow aggregates
features into row representations h, and TFicl performs in-context
learning to predict test targets ˆy. QASSMax, our query-aware
scalable softmax, is applied in the part of TFcol where inducing
points aggregate input information and TFicl to mitigate attention
fading and improve long-context generalization.

targets, our early target injection allows TabICLv2 to deter-
mine the relevance of features before compression.

Compression then ICL. TabICLv2 processes E2 in three
stages: (1) column-wise embedding applies a set transformer
TFcol (Lee et al., 2019) to each column; (2) row-wise interac-
tion uses a transformer TFrow with [CLS] tokens to collapse
feature embeddings per row into a single vector; (3) dataset-
wise ICL combines row embeddings with target embeddings
and uses a transformer TFicl where test samples attend to
training samples for prediction. See Appendix A.2 for de-
tails. ▶Compared to TabICL, our key innovation here is
applying a novel scalable softmax to TFicl and to the part of
TFcol where inducing points aggregate input information.

▶Query-aware scalable softmax. To improve general-
ization to larger datasets, we extend Scalable Softmax (SS-
Max, Nakanishi 2025), a temperature scaling method that
sharpens attention distributions by rescaling queries before
computing logits. Let qh = (qhi) be a query vector at head
h with head dimension indexed by i, and let n be the size
of the training set. SSMax rescales queries with a learnable
per-head scalar sh:

˜qhi = qhi · sh log n .
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 003: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

No SSMax

No SSMax
SSMax
QASSMax

1K negative samples

1.0

C2

Norm. attention entropy

0.80

0.9

C3

0.8

Accuracy

0.75

C4

0.7

0.70

0.6

15K negative samples

C2

0.5

0.65

C3

0.4

0
10000
Negative samples

0
10000
Negative samples

C4

SSMax

QASSMax

C2

C2

Anchor sample
Test samples
Negative clusters
Ci

C1

C3

C1

C3

C1

C4

C4

C2

C2

C1

C3

C1

C3

C1

C4

C4

(b) Decision boundaries for anchor and negative clusters

(a) Accuracy and attention entropy vs. negative samples

Figure 3. SSMax variants mitigate attention fading in a synthetic 2D classification task. We create a dataset consisting of four

negative clusters (C1–C4) and one anchor cluster containing a single anchor sample (triangle) in the training set. We increase negative
samples while evaluating 20 fixed test samples (red squares) nearest to the anchor. We evaluate three stage 1 checkpoints trained for 280K
steps with QASSMax, SSMax, and without SSMax. (a) Attention entropy is divided by log n to ensure values in (0, 1) and averaged
across all heads and layers in TFicl, measuring how uniformly test samples attend to training ones. Without SSMax, accuracy drops and
entropy rises as negative samples increase, which is a hallmark of attention fading where the model fails to focus on the relevant anchor.
QASSMax maintains 100% accuracy with consistently low entropy. (b) shows decision boundaries at 1K and 15K negative samples. The
region of the anchor cluster shrinks for all variants as negative samples increase. No SSMax collapses at 15K, while QASSMax preserves
a stable boundary containing all test samples.

We propose query-aware scalable softmax (QASSMax),
which rescales each query element as:

·
�
1 + tanh(MLPgate(qh)i)
�

˜qhi = qhi·MLPbase(log n)hi
�
��
�
base scaling

�
��
�
query-aware gating

where for H attention heads, MLPbase : R →RH×dhead
and MLPgate : Rdhead →Rdhead are two-layer MLPs with
64 hidden neurons and GELU activation.

We design QASSMax based on the following rationale: (a)
The log n factor is critical as it counteracts the linear growth
of the softmax denominator with respect to n (Nakanishi,
2025; Chen et al., 2025); (b) ASEntmax (Vasylenko et al.,
2026) uses learnable δ + β(log n)γ, inspiring us to general-
ize to MLPbase(log n); (c) Element-wise scaling increases
expressiveness beyond per-head scalars; (d) Selective At-
tention (Zhang et al., 2024) introduces query-awareness in
temperature scaling, which motivates us to use the bounded
query-aware gating ∈(0, 2) that modulates the base scaling
without dominating the log n trend. In addition, our gating
design shares similar insights with Gated Attention (Qiu
et al., 2025), which applies gating to attention outputs and
finds query-dependent, element-wise gating most effective.

QASSMax applied to TFcol and TFicl yields substantial per-
formance improvements, as shown in the ablation study
(Section 7). To study its effect on attention fading, we de-
sign a toy needle-in-haystack classification task (Figure 3):
the model must focus on a single anchor sample (the needle)
among increasing negative samples (the haystack). With-
out scalable softmax, attention entropy rises and accuracy
drops. However, QASSMax maintains low entropy and

4

100% accuracy even with 15K negatives, outperforming SS-
Max, whose performance degrades substantially at extreme
scales.

Many-class classification. Like many TFMs, TabICLv2
is pretrained with up to 10 classes. We use hierarchical
classification (Qu et al., 2025) at the ICL stage for more
classes. However, target-aware embedding introduces la-
bels before hierarchical partitioning. ▶To address this, we
propose mixed-radix ensembling: for C > 10 classes, we
compute balanced bases [k0, . . . , kD−1] with each ki ≤10
and �

i ki ≥C, then decompose each label y into D digits
y(i) ∈{0, . . . , ki−1} via mixed-radix representation. Each
digit defines a coarser grouping of the original classes. We
run TFcol once per digit and average the outputs:

D−1
�

Oavg = 1

TFcol(E1 + EmbedTAE(y(i))) .

D

i=0

Combined with hierarchical classification in TFicl, this en-
ables TabICLv2 to handle an arbitrary number of classes.
See Appendix A.3 for details.

▶Quantile predictions for regression. Existing TFMs
adopt different strategies for regression: TabPFNv2 and
TabPFN-2.5 model the full predictive distribution by dis-
cretizing the target space into bins and applying cross-
entropy loss, while Mitra and TabDPT predict point es-
timates using MSE loss. In addition, like most TFMs except
LimiX, we train separate models for classification and re-
gression.

TabICLv2 instead predicts 999 quantiles at probability levels
α ∈{0.001, 0.002, . . . , 0.999}, trained with pinball loss
```

[EXTRACTION_LIMITATION: physical PDF page 004: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 004: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

summed across all quantiles. In preliminary experiments
using RMSE evaluation, we found that quantile regression
outperforms MSE and the bin-based approach of TabPFNv2.

At inference, for point estimation we simply average the
predicted quantiles, which proves to be both fast and ef-
fective. For probabilistic predictions, we construct a full
distribution from the quantiles by enforcing monotonicity
via sorting (the default) or isotonic regression (Barlow &
Brunk, 1972; Busing, 2022), extrapolating tails with para-
metric exponential models, and deriving closed-form PDF,
CDF, and moments. See Appendix I for details.

4. Pretraining and Inference

4.1. Pretraining setup

We significantly improve the pretraining setup compared to
TabICL, the reference TFM with open pretraining.

Three pretraining stages.
We retain the three-stage struc-
ture of TabICL that progressively expands the size of pre-
training datasets, with up to 100 features throughout all
stages. However, following TabPFNv2, we reduce the batch
size to 64, allowing more steps with fewer datasets (≈35M)
than TabICL (≈83M) and TabPFNv2 (≈130M). The three
stages are:

• Stage 1: 500K steps on datasets with 1,024 samples,
30–90% for training, max learning rate 8e-4.

• Stage 2: 40K steps on datasets with 400–10,240 samples
(log-uniform), 80% for training, max learning rate 1e-4.

• Stage 3: 10K steps on datasets with 400–60K samples
(log-uniform), 80% for training, max learning rate 2e-5.

In Appendix B.1, we show that stages 2 and 3 yield pro-
gressive performance improvements, especially on large
datasets.

Optimizer.
We use the Muon optimizer (Jordan et al.,
2024b) based on the implementation of Schaipp (2025)
instead of AdamW (resp. Adam) used by TabICL (resp.
TabPFNv2). Following Moonlight (Liu et al., 2025), this im-
plementation multiplies the learning rate for each parameter
W ∈Rn×m by 0.2 ·

�
max{n, m}. Muon orthogonalizes
gradient updates via Newton-Schulz iteration, which corre-
sponds to steepest descent under the spectral norm (Bern-
stein & Newhouse, 2024), and has been observed to speed
up LLM training (Jordan et al., 2024a; Liu et al., 2025). We
find higher learning rates preferable for Muon. As a result,
we use a max learning rate of 8e-4 for stage 1 compared
to 1e-4 for AdamW in TabICL. We use weight decay with
parameter 0.01. We also increase gradient clipping from 1
to 10 for stages 1 and 2, sample different train/test sizes per
micro-batch, and use a cosine learning rate schedule across

5

all stages.

Pretraining cost.
On H100 GPUs with 80GB memory,
stage 1 takes around 20 GPU-days, stage 2 around 2.5 GPU-
days, and stage 3 around 2 GPU-days, totaling 24.5 GPU-
days per model. Given that one H100-hour is roughly equiv-
alent to 2 A100-hours, our pretraining cost is lower than
TabICL (60 A100-days).

4.2. Inference optimizations

We implement disk offloading (Appendix H.2), reducing
requirements to under 24 GB CPU and 50 GB GPU to
process a table with 1M samples and 500 features within
450 seconds (Figure H.2). Combined with QASSMax for
long-context generalization, TabICLv2 can natively handle
million-scale tables without retrieval and distillation. In
addition, we reduce redundant computation by selectively
computing Q/K/V projections (Appendix H.1).

5. Synthetic Data Prior

Our pretraining data is entirely synthetic, following the ap-
proach pioneered in TabPFN (Hollmann et al., 2023). The
data-generating mechanism is termed prior, as it implicitly
defines a Bayesian prior over datasets. For TabICLv2, we
design a new prior that retains the structural causal model
framework used in Hollmann et al. (2023), incorporates
innovations brought by TabICL and TabPFNv2 priors, and
adds many novel design options and sampling mechanisms
(see Appendix E.1). Unlike architectural and pretraining
choices, the new prior is developed mostly without experi-
mental feedback, since fine-grained ablations are impracti-
cal and prone to overfitting validation datasets. Instead, the
prior development is guided by general design principles
(Wilson & Izmailov, 2020), maximizing dataset diversity
(e.g., variable dependencies and categorical cardinalities)
while encoding useful inductive biases and preserving com-
putational efficiency. This new prior is key to the final
performance: pretraining TabICLv2 with the TabICL prior
yields substantially lower performance (Figure 10, gray).
An ablation using the TabPFNv2 prior is not possible, as it is
not open-source. We provide a high-level prior description
below and defer details to Appendices E and F.

High-level structure.
Figure 4 summarizes the TabICLv2
prior. We first sample global dataset properties, such as
the number of numerical and categorical features, and the
dataset size. We then sample a directed acyclic graph and
random functions defining parent–child relationships, yield-
ing a causal data-generating model. To obtain a dataset with
n samples, a matrix X ∈Rn×di of n random vectors is
sampled at each root node i and propagated through the
graph. Each dataset feature is extracted from a randomly as-
```

[EXTRACTION_LIMITATION: physical PDF page 005: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

c) Computation inside a node

a) Random graph

b) Propagate random vectors

d) Random functions
e) Random datasets

MLP
Tree ensemble

apply random function

yes
no

Dataset good?

standardize +
feature scaling

Discretize
GP

Linear
Quadratic

conversion

random rescale

EM
Product

Figure 4. High-level structure of the synthetic dataset generation prior. Random vectors (one per sample) are propagated through a

randomly generated graph where each node computes a random function of its parents. Columns of the final dataset are extracted from
randomly assigned nodes. The resulting datasets can be rejected based on different filtering criteria. (d) List of the 8 random functions
applied: (MLP) Multilayer perceptrons, (Tree Ensemble) Ensembles of symmetric trees inspired by CatBoost (Prokhorenkova et al.,
2018), (Discretize) Discretization to nearest neighbors among a random set; (GP) Multivariate Gaussian process functions; (Linear)
Linear functions; (Quadratic) Multivariate quadratic functions; (EM) functions with plateaus inspired by the cluster assignment in the EM
algorithm; (Product) products of other random functions. (e) Examples of generated 2D classification datasets (cf. Figure F.1).

signed node. Only a subset of a node’s dimensions is used to
generate each feature, leaving other dimensions unobserved
and thereby introducing noise into the dataset. Unlike prior
work, we do not add Gaussian noise at the node level. For
numerical features (e.g., x1), feature values are extracted
from a single node dimension. For categorical features (e.g.,
x2), multiple node dimensions are extracted and discretized,
either via nearest-neighbor assignment or by applying a
softmax to obtain a categorical distribution.

New sampling mechanisms.
Since the random graph
sampling mechanism used by Hollmann et al. (2025) can
only generate tree-structured graphs, we introduce a “ran-
dom Cauchy graph” mechanism, which models different
global and local node connectivities and is described in
Appendix E.4.

The relation between a child node and its parents is gen-
erated using several steps depicted in Figure 4(c). The
key step consists in sampling diverse random functions to
apply to the parent data. We use eight types of random func-
tions, listed in Figure 4(d). The first three are adapted from
TabPFNv2 while the other five are new. These functions are
chosen to cover different levels of smoothness (which we
prove for Gaussian Process functions) and different types
of inductive biases (e.g., plateaus or axis-alignment). To
handle the case of more than one parent node, we randomly
select between two options: concatenate all parent matrices
and apply a single random function, or apply random func-
tions to every parent matrix and aggregate the results using
sum, product, max, or logsumexp. Even within each func-
tion type, we diversify the generated functions using new or
extended building blocks including multiple random matrix

6

types (for MLP, linear, quadratic functions, etc), random
weight vectors (for singular values, feature importances,
etc.), and random activations (for MLPs, random matrices),
see Appendix E.

After applying the random function, we standardize X and
randomly rescale its columns to emulate different feature
importances. The random converters extract feature values
but can also modify node values, applying a warping func-
tion to scalars or discretization mechanisms to sub-vectors
(see Appendix E.6). Finally, the node data X is multiplied
by a random scalar emulating a “node importance”.

Postprocessing.
We apply some postprocessing similar to
TabICL (Qu et al., 2025), including discarding problematic
columns and datasets, permuting columns and class labels,
and preprocessing features and targets.

Data filtering.
Inspired by Dong et al. (2025) and Zhang
et al. (2025), we filter out datasets on which a simple Extra-
Trees model cannot improve on a constant baseline accord-
ing to a bootstrap test. In addition, we directly filter graphs
in which nodes associated with x do not have common
ancestors with the node associated with y, which implies
that y is independent of x. In pretraining stage 1, roughly
35% classification and 25% regression datasets are filtered.
Figure 10 shows that filtering improves the convergence of
pretraining.

Sampling correlated scalars.
We often sample scalars
(“hyperparameters”) from the same distribution multiple
times, e.g., the number of categories within a column. We in-
troduce a mechanism to sample them in a correlated fashion
```

## PDF Page 007

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

MLP
ExcelFormer
ResNet
RandomForest
AutoInt
MLP-PLR
FT-Transformer
XGBoost
LightGBM
CatBoost
TabR
RealMLP
ModernNCA
TabICL
TabPFNv2
LimiX
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

Pareto Front

�
× 100%

25%

Improvability = avg
�err −best
err

20%

15%

10%

Optimal

100
101

Inference time per 1K samples (s) (median)

Figure 5. Improvability vs. inference time on TALENT (Ye

et al., 2024). The runtime of TabICLv2 is measured on an H100
GPU, while other runtimes are taken from TALENT.

based on sampling shared parameters of a Beta distribution.
For example, we observe that in some real datasets, many
categorical columns have the same cardinality. Through
correlated sampling, our prior is more likely to replicate this
phenomenon.

6. Experiments

Benchmarks.
We use the TabArena (Erickson et al., 2025)
and TALENT (Ye et al., 2024) benchmarks. TabICLv2 en-
sembles predictions using random column/class shuffles and
different preprocessors, as in TabICL. TabArena contains 51
datasets (38 classification with ≤10 classes, 13 regression),
evaluated via repeated cross-validation with ROC AUC for
binary, log-loss for multiclass, and RMSE for regression.
We use 8 estimators for TabICLv2 to match RealTabPFN-
2.5 in TabArena. TALENT contains 300 datasets (120 bi-
nary, 80 multiclass, 100 regression) with 64%/16%/20%
train/validation/test splits. Hyperparameters are selected
on the validation set using accuracy for classification and
RMSE for regression. We use 32 estimators for both TabI-
CLv2 and TabPFN-2.5/RealTabPFN-2.5 in TALENT.

We primarily report improvability, which measures the av-
erage relative error gap to the best method on each dataset,
allowing the best method to vary across datasets. Improv-
ability reflects the magnitude of performance differences
compared to rank-based metrics. We provide other metrics
in Appendices J and K.

In addition, following TabArena and TALENT, we use the
TabICLv1.1 checkpoint for TabICL (Qu et al., 2025), which
is TabICL post-trained on an earlier version of our prior.

TabICLv2 is state-of-the-art on both benchmarks.
As
shown in Figures 1 and 5, TabICLv2 dominates the Pareto
fronts of improvability versus runtime. Without any tuning,
TabICLv2 surpasses RealTabPFN-2.5 (tuned + ensembled),

7

100 features

10.6x
11.8x
TabICLv2 vs. TabPFN-2.5

Train + infer time (s)

NVIDIA GPU
(H100 NVL 94GB)

10

102

Speedup

AMD CPU
(EPYC, 48 cores)

101

5

TabICLv2
TabPFN-2.5
TabICLv2
TabPFN-2.5

100

Apple CPU
(M3 Pro, 12 cores)

0
10k
30k
50k
Training samples

0 10k
30k
50k
Training samples

Figure 6.
Runtime comparison between TabICLv2 and
TabPFN-2.5 with respect to the number of training samples
and hardware. Both use 8 estimators. We use classification with
500 test samples.

Min-Max Norm. Accuracy

(s/1K samples, median)

1.00

80

Inference time

0.95

60

0.90

40

0.85

20

0.80

TabICLv2-ECOC

TabICLv2
TabPFN-2.5-ECOC

TabICL

RealMLP

ModernNCA

TabR

ResNet

MLP-PLR

XGBoost

Figure 7. Normalized accuracy across 12 datasets with more

than 10 classes on the TALENT benchmark.

the current state-of-the-art that is not fully open-source.
A statistical test confirms that the win rate of TabICLv2
vs. RealTabPFN-2.5 on TALENT is greater than 50% (Ap-
pendix L.2). TabICLv2 also substantially outperforms heav-
ily tuned traditional methods, such as CatBoost and XG-
Boost, despite requiring orders of magnitude less training
time.

TabICLv2 is consistently faster than TabPFN-2.5.
As
shown in Figure 6, for 100 features, TabICLv2 is faster than
TabPFN-2.5 across all hardware, with speedups increasing at
larger scales: 10.6× on an H100 GPU at 50K samples. The
efficiency gap is even more pronounced on CPU, reaching
11.8× at just 10K samples.

TabICLv2 excels on many-class classification.
TabI-
CLv2 with both the error-correcting output codes (ECOC)
wrapper from TabPFNv2 and our native mixed-radix ensem-
bling substantially outperforms all baselines on TALENT
datasets with > 10 classes (Figure 7). The ECOC wrapper
is slightly better but 3× slower than our native handling.

TabICLv2 scales to large datasets.
As shown in Fig-
ure 8, TabICLv2 maintains top rankings across all dataset
sizes from 103 to 105, outperforming RealTabPFN-2.5 on
larger datasets (>20K). On even larger datasets (≈600K
```

[EXTRACTION_LIMITATION: physical PDF page 007: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 007: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

30

TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

25

20

←Rank

15

10

5

0

103
104
105

Number of samples

Figure 8. Model rankings as a function of sample size on TAL-

ENT. The lines show the bootstrap median and 10% / 90% boot-
strap confidence intervals of a piecewise linear fit (Qu et al., 2025).

Covertype
(581K samples)

Data Science Good Kiva

(671K samples)

RealMLP
TabICLv2

XGBoost

RealMLP
CatBoost
TabICLv2

KNN
MLP
ResNet
XGBoost
MLP-PLR
ModernNCA

MLP-PLR

MLP
ModernNCA

KNN
ResNet

CatBoost

0.90
0.92
0.94
0.96
0.98
Accuracy

0.94
0.95
0.96
0.97
Accuracy

Figure 9. Accuracy on two huge classification datasets from the
TALENT extension. TabICLv2 still performs strongly. TabPFN-
2.5 resulted in out-of-memory errors.

samples) from the TALENT extension, TabICLv2 still per-
forms strongly (Figure 9). These results show that TabICLv2
further extends the frontier of TFMs for natively handling
large-scale data.

Other experiments.
We provide more experimental re-
sults in Appendix L. Our default ensemble size of 8 es-
timators unlocks most of the benefits of ensembling. In
few-shot settings with 16 training samples, which are not
included in TabICLv2’s pretraining, TabICLv2 comes sec-
ond to RealTabPFN-2.5, while outperforming (untuned)
classical baselines as well as LLMs Claude Opus 4.6 and
Qwen3.5-112B. Unlike TabICL(v1), TabICLv2 does not
benefit from TabPFNv2’s random forest extension for larger
datasets (Appendix L.5), showing that it efficiently pro-
cesses larger datasets. TabICLv2 and RealTabPFN-2.5 are
also quite robust to adding label noise compared to tree-
based models.

7. Ablation Study

We conduct an ablation study to assess the impact of ar-
chitectural, prior, and pretraining choices (Figure 10). See
Appendix C for more ablation results. The performance gap
between the reference TabICLv2 checkpoint (dotted black)

8

TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2
TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2

Min-Max Norm. Log-Loss

0.4

0.3

0.2

0.1

0
50k
100k
150k
200k
250k
Pretraining Step

Ref with TabICL prior
Ref with TabICL architecture
Ref −early target
Ref : Muon →AdamW

Ref −prior ﬁltering
Ref −feature grouping
Ref (2 runs)
Ref + QASSMax

Figure 10. Ablating different components of TabICLv2. Non-

solid horizontal lines denote performance of official checkpoints;
solid lines denote ablated models pretrained for 280K steps. Each
ablation modifies one component of the reference model (blue)
by adding (+), removing (−), or replacing (→) it. The reference
model corresponds to TabICLv2 without QASSMax and with 4
instead of 8 heads for TFcol and TFicl. Performance metrics are
computed on the 60 validation datasets used for TabPFNv2 de-
velopment (Hollmann et al., 2025, supplementary Table 5). For
each dataset, we use up to 2,048 training samples (fewer when the
dataset is smaller) and two train/test splits. The AdamW ablation
uses regular weight decay for AdamW and a learning rate of 1e-4
following TabICL. Scatterplots display per-step validation perfor-
mance and reveal decreasing noise as the learning rate decays.

and its ablation (solid black) is explained by pretraining
length: the ablation is trained for 280K steps, whereas the
official checkpoint is pretrained for more steps (500K steps
for stage 1 plus stages 2 & 3) and uses 8 instead of 4 at-
tention heads in TFcol and TFicl. Interestingly, TabICLv2
matches RealTabPFN-2.5 in log-loss after ≈200K steps,
and in < 100K steps in terms of normalized accuracy.

First, we observe a strong interaction between architecture
and prior. Pretraining TabICLv2 with the TabICL prior fails
(gray line): the performance remains below TabICL and the
validation loss degrades in the second half of the pretraining.
This suggests that the TabICLv2 architecture requires higher
prior diversity to generalize, perhaps similar to how Ma
et al. (2025) observed that scaling laws can break down with
weak synthetic data generators. Additionally, pretraining the
TabICL architecture with the TabICLv2 prior (orange) only
matches TabICL, indicating that the TabICL architecture
has limited ability to exploit increased prior diversity.

Across metrics (Figure C.1) including normalized accuracy,
Elo, and log-loss, the ordering of ablations is consistent.
The prior yields the largest effect. Three components pro-
vide comparable, significant gains (≈100 Elo, 64% win
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

rate): early target inclusion, Muon instead of AdamW, and
QASSMax. Repeated feature grouping and prior filtering
yield smaller gains.

8. Limitations

TabICLv2 shares common limitations with related mod-
els: it does not natively leverage semantic information
from column names or textual features, shown to be valu-
able (Spinaci et al., 2025), but its scalability to large num-
bers of features suggests it should remain reasonably fast
when combined with text embedding models. Addition-
ally, despite improved scalability, datasets with millions
of samples remain challenging. Many extensions, such as
multi-output regression or handling distribution shifts (Helli
et al., 2024) are also left to future work. Due to the lack of
established benchmarks, the distributional regression capa-
bilities of TabICLv2 are not evaluated beyond toy datasets
(Appendix I.9). Missing values are currently imputed by
the mean. Adding missing indicators (Le Morvan & Varo-
quaux, 2025) or introducing missingness during pretraining
may improve the handling of missing values, but remain
unexplored. Finally, hyperparameter tuning or fine-tuning
(Rubachev et al., 2025) could further improve the perfor-
mance at the cost of increased runtime, but is not explored
here.

9. Conclusion

TabICLv2 represents a large step forward in tabular foun-
dation models (TFMs), as it achieves state-of-the-art per-
formance and redefines the native scalability of TFMs.
Through its open-source prior, pretraining, and inference
code, we democratize access to state-of-the-art TFMs. With
its moderate pretraining and inference cost, TabICLv2 pro-
vides an excellent basis for future adaptations, including
foundation models for time-series, causality, and relational
databases. In addition, we prioritize out-of-the-box perfor-
mance and principled innovations over fine-tuning on real
data (Garg et al., 2025) or scaling up with deeper (Grinsztajn
et al., 2025) or wider (Ma et al., 2025; Zhang et al., 2026)
architectures. We hope that TabICLv2 motivates continued
open innovation towards smaller, faster, better models.

Contribution Statement

JQ and DH contributed equally to this work (co-first au-
thors). JQ developed the regression framework and multi-
class extensions, enabled scaling to large n through opti-
mized implementation and the design of QASSMax, con-
ducted the majority of experiments and benchmark evalua-
tions, and prepared production-ready code. DH conceived
and implemented the new generative prior and other core ar-
chitectural and pretraining enhancements, conducted small-

9

scale experiments, and implemented nanotabicl. MLM and
JQ managed larger-scale pretraining runs and the systematic
evaluation of model variants. All authors participated in the
weekly technical steering, experimental design, and iterative
refinement of the manuscript.

Acknowledgements

We thank Fabian Schaipp for encouraging us to try his Muon
implementation. We thank Tizian Wenzel and Ingo Stein-
wart for helpful discussions on theory. We are grateful to
the authors of the TALENT benchmark for providing infor-
mation about the TALENT extension. We also thank the
LimiX team, especially Xingxuan Zhang and Peng Cui, for
their generous support in providing computational resources.
We thank Ingo Steinwart for providing computational re-
sources funded by Deutsche Forschungsgemeinschaft (DFG,
German Research Foundation) under Germany’s Excellence
Strategy - EXC 2075 – 390740016.

This work was performed using HPC resources from
GENCI–IDRIS (Grant 2024-AD011014864R1,
2024-
AD011016033, 2025-AD011016033R1). MLM and JQ
acknowledge support from INRIA AEX NAP, and from
ANR via the grant StatQA (ANR-25-CE23-5646). GV ac-
knowledges support from ANR via grant TaFoMo (ANR-25-
CE23-1822). This work is partly supported by Hi! PARIS
and ANR/France 2030 program (ANR-23-IACL-0005).

Impact Statement

This paper presents work whose goal is to advance the field
of Machine Learning. There are many potential societal
consequences of our work, none of which we feel must be
specifically highlighted here.

References

Balazadeh, V., Kamkari, H., Thomas, V., Ma, J., Li, B.,

Cresswell, J. C., and Krishnan, R. CausalPFN: Amortized
causal effect estimation via in-context learning. In Neural
Information Processing Systems, 2025.

Barlow, R. E. and Brunk, H. D. The isotonic regression

problem and its dual. Journal of the American Statistical
Association, 67(337):140–147, 1972.

Beaglehole, D., Holzm¨uller, D., Radhakrishnan, A., and

Belkin, M. xRFM: Accurate, scalable, and interpretable
feature learning models for tabular data. In International
Conference on Learning Representations, 2026.

Beirlant, J., Goegebeur, Y., Teugels, J., and Segers, J. Statis-

tics of Extremes: Theory and Applications. John Wiley &
Sons, 2004.
```

## PDF Page 010

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Bell, J. Trace class operators and Hilbert-Schmidt operators.

Lecture Notes, 2016.

Bernstein, J. and Newhouse, L. Old optimizer, new norm:

An anthology. In OPT 2024: Optimization for Machine
Learning, 2024.

Best, M. J. and Chakravarti, N. Active set algorithms for

isotonic regression; a unifying framework. Mathematical
Programming, 47(1):425–439, 1990.

Bondell, H. D., Reich, B. J., and Wang, H. Noncrossing

quantile regression curve estimation. Biometrika, 97(4):
825–838, 2010.

Bonet, D., Montserrat, D. M., Gir´o-i Nieto, X., and Ioan-

nidis, A. G. Hyperfast: Instant classification for tabular
data. In AAAI Conference on Artificial Intelligence, 2024.

Borisov, V., Leemann, T., Seßler, K., Haug, J., Pawelczyk,

M., and Kasneci, G. Deep neural networks and tabular
data: A survey. IEEE Transactions on Neural Networks
and Learning Systems, 35(6):7499–7519, 2022.

Bouadi, M., Seth, P., Tanna, A., and Sankarapu, V. K.

ORION-MSP: Multi-scale sparse attention for tabular
in-context learning. In EurIPS 2025 Workshop: AI for
Tabular Data, 2025.

Busing, F. M. Monotone regression: A simple and fast O(n)

PAVA implementation. Journal of Statistical Software,
102:1–25, 2022.

Chen, S., Lin, Z., Polyanskiy, Y., and Rigollet, P. Critical

attention scaling in long-context transformers. ArXiv,
abs/2510.05554, 2025.

Chernozhukov, V., Fern´andez-Val, I., and Galichon, A.

Quantile and probability curves without crossing. Econo-
metrica, 78(3):1093–1125, 2010.

Da Costa, N., Pf¨ortner, M., Da Costa, L., and Hennig, P.

Sample path regularity of Gaussian processes from the co-
variance kernel. arXiv preprint arXiv:2312.14886, 2023.

Dao, T. FlashAttention-2: Faster attention with better paral-

lelism and work partitioning. In International Conference
on Learning Representations, 2024.

Dao, T., Fu, D., Ermon, S., Rudra, A., and R´e, C. FlashAt-

tention: Fast and memory-efficient exact attention with
IO-awareness. Neural Information Processing Systems,
2022.

De Vito, E., M¨ucke, N., and Rosasco, L. Reproducing

kernel Hilbert spaces on manifolds: Sobolev and diffu-
sion spaces. Analysis and Applications, 19(03):363–396,
2021.

10

Defazio, A., Yang, X., Mehta, H., Mishchenko, K., Khaled,

A., and Cutkosky, A. The road less scheduled. In Neural
Information Processing Systems, 2024.

den Breejen, F., Bae, S., Cha, S., and Yun, S.-Y. Fine-tuned

in-context learning transformers are excellent tabular data
classifiers. arXiv preprint arXiv:2405.13396, 2024.

Dietterich, T. G. and Bakiri, G. Solving multiclass learning

problems via error-correcting output codes. Journal of
Artificial Intelligence Research, 2:263–286, 1994.

Dong, H., Zhang, P., Lu, M., Shen, Y., and Ke, G. Machine-

LearningLM: Scaling many-shot in-context learning via
continued pretraining. arXiv preprint arXiv:2509.06806,
2025.

Erickson, N., Mueller, J., Shirkov, A., Zhang, H., Larroy,

P., Li, M., and Smola, A. AutoGluon-Tabular: Robust
and accurate automl for structured data. arXiv preprint
arXiv:2003.06505, 2020.

Erickson, N., Purucker, L., Tschalzev, A., Holzm¨uller, D.,

Desai, P. M., Salinas, D., and Hutter, F. TabArena: A
living benchmark for machine learning on tabular data.
In Neural Information Processing Systems, 2025.

Feuer, B., Schirrmeister, R. T., Cherepanova, V., Hegde,

C., Hutter, F., Goldblum, M., Cohen, N., and White,
C. TuneTables: Context optimization for scalable prior-
data fitted networks. In Neural Information Processing
Systems, 2024.

Gardner, J., Perdomo, J. C., and Schmidt, L. Large scale

transfer learning for tabular data via language modeling.
In Neural Information Processing Systems, 2024.

Garg, A., Ali, M., Hollmann, N., Purucker, L., M¨uller, S.,

and Hutter, F. Real-TabPFN: Improving tabular founda-
tion models via continued pre-training with real-world
data. In 1st ICML Workshop on Foundation Models for
Structured Data, 2025.

Geurts, P., Ernst, D., and Wehenkel, L. Extremely random-

ized trees. Machine learning, 63(1):3–42, 2006.

Grinsztajn, L., Oyallon, E., and Varoquaux, G. Why do tree-

based models still outperform deep learning on typical
tabular data? In Neural Information Processing Systems,
2022.

Grinsztajn, L., Fl¨oge, K., Key, O., Birkel, F., Jund, P., Roof,

B., J¨ager, B., Safaric, D., Alessi, S., Hayler, A., et al.
TabPFN-2.5: Advancing the state of the art in tabular
foundation models. arXiv preprint arXiv:2511.08667,
2025.
```

## PDF Page 011

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Hassan, C., Loka, N. R. B. S., Li, C.-Y., Huang, D., Chang,

P. E., Yang, Y., Silvestrin, F., Kaski, S., and Acerbi, L.
Efficient autoregressive inference for transformer proba-
bilistic models. In International Conference on Learning
Representations, 2026.

Hegselmann, S., Buendia, A., Lang, H., Agrawal, M., Jiang,

X., and Sontag, D. TabLLM: Few-shot classification of
tabular data with large language models. In International
Conference on Artificial Intelligence and Statistics, 2023.

Helli, K., Schnurr, D., Hollmann, N., M¨uller, S., and Hutter,

F. Drift-resilient TabPFN: In-context learning temporal
distribution shifts on tabular data. Neural Information
Processing Systems, 2024.

Hollmann, N., M¨uller, S., Eggensperger, K., and Hutter, F.

TabPFN: A transformer that solves small tabular classifi-
cation problems in a second. In International Conference
on Learning Representations, 2023.

Hollmann, N., M¨uller, S., Purucker, L., Krishnakumar, A.,

K¨orfer, M., Hoo, S. B., Schirrmeister, R. T., and Hutter,
F. Accurate predictions on small data with a tabular
foundation model. Nature, 637(8045):319–326, 2025.

Huertas, C. Gradient boosting trees and large language

models for tabular data few-shot learning. Annals of
Computer Science and Information Systems, 41:53–59,
2024.

Jesus, S., Pombal, J., Alves, D., Cruz, A., Saleiro, P.,

Ribeiro, R., Gama, J., and Bizarro, P. Turning the ta-
bles: Biased, imbalanced, dynamic tabular datasets for
ML evaluation. In Neural Information Processing Sys-
tems, 2022.

Jordan,
K.,
Bernstein,
J.,
Rappazzo,
B.,
@fern-
bear.bsky.social, Vlado, B., Jiacheng, Y., Cesista,
F., Koszarsky, B., and @Grad62304977.
modded-
nanogpt: Speedrunning the nanogpt baseline, 2024a.
URL
https://github.com/KellerJordan/
modded-nanogpt.

Jordan, K., Jin, Y., Boza, V., You, J., Cesista, F., New-

house, L., and Bernstein, J. Muon: An optimizer for
hidden layers in neural networks, 2024b. URL https:
//kellerjordan.github.io/posts/muon/.

Kolberg, C., Eggensperger, K., and Pfeifer, N. TabPFN-

Wide: Continued pre-training for extreme feature counts.
In EurIPS 2025 Workshop: AI for Tabular Data, 2025.

Kumaraswamy, P. A generalized probability density func-

tion for double-bounded random processes. Journal of
Hydrology, 46(1-2):79–88, 1980.

11

Lam, S. K., Pitrou, A., and Seibert, S. Numba: a LLVM-

based python JIT compiler. In Proceedings of the Second
Workshop on the LLVM Compiler Infrastructure in HPC,

2015.

Le Morvan, M. and Varoquaux, G. Imputation for predic-

tion: beware of diminishing returns. In International
Conference on Learning Representations, 2025.

Lee, J., Lee, Y., Kim, J., Kosiorek, A., Choi, S., and Teh,

Y. W. Set transformer: A framework for attention-based

permutation-invariant neural networks. In International
Conference on Machine Learning, 2019.

Liu, J., Su, J., Yao, X., Jiang, Z., Lai, G., Du, Y., Qin, Y.,

Xu, W., Lu, E., Yan, J., et al. Muon is scalable for LLM
training. arXiv preprint arXiv:2502.16982, 2025.

Liu, S. and Ye, H.-J. TabPFN unleashed: A scalable and

effective solution to tabular classification problems. In
International Conference on Machine Learning, 2025.

Luki´c, M. and Beder, J. Stochastic processes with sample

paths in reproducing kernel Hilbert spaces. Transactions
of the American Mathematical Society, 353(10):3945–
3969, 2001.

Ma, J., Thomas, V., Hosseinzadeh, R., Labach, A., Cress-

well, J. C., Golestan, K., Yu, G., Caterini, A. L., and
Volkovs, M. TabDPT: Scaling tabular foundation models
on real data. In Neural Information Processing Systems,
2025.

Ma, Y., Frauen, D., Javurek, E., and Feuerriegel, S. Foun-

dation models for causal inference via prior-data fitted
networks. In International Conference on Learning Rep-
resentations, 2026.

Mueller, A. C., Curino, C. A., and Ramakrishnan, R. Moth-

erNet: Fast training and inference via hyper-network
transformers. In International Conference on Learning
Representations, 2024.

M¨uller, S., Hollmann, N., Arango, S. P., Grabocka, J., and

Hutter, F. Transformers can do Bayesian inference. In
International Conference on Learning Representations,
2022.

Nakanishi, K. M. Scalable-softmax is superior for attention.

arXiv preprint arXiv:2501.19399, 2025.

Pagliardini, M., Ablin, P., and Grangier, D. The AdEMAMix

optimizer: Better, faster, older. In International Confer-
ence on Learning Representations, 2025.

Park, Y., Maddix, D., Aubet, F.-X., Kan, K., Gasthaus, J.,

and Wang, Y. Learning quantile functions without quan-
tile crossing for distribution-free time series forecasting.
```

## PDF Page 012

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

In International Conference on Artificial Intelligence and
Statistics, 2022.

Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V.,

Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P.,
Weiss, R., Dubourg, V., et al. Scikit-learn: Machine learn-
ing in python. Journal of Machine Learning Research,
12:2825–2830, 2011.

Peng, B., Quesnelle, J., Fan, H., and Shippole, E. YaRN:

Efficient context window extension of large language
models. In International Conference on Learning Repre-
sentations, 2024.

Peters, B., Niculae, V., and Martins, A. F. Sparse sequence-

to-sequence models. In Proceedings of the 57th Annual
Meeting of the Association for Computational Linguistics,
pp. 1504–1519, 2019.

Pfefferle, A., Hog, J., Purucker, L., and Hutter, F. nano-

TabPFN: A lightweight and educational reimplementation
of TabPFN. In EurIPS 2025 Workshop: AI for Tabular
Data, 2025.

Prokhorenkova, L., Gusev, G., Vorobev, A., Dorogush, A. V.,

and Gulin, A. CatBoost: unbiased boosting with categor-
ical features. In Neural Information Processing Systems,
2018.

Qiu, Z., Wang, Z., Zheng, B., Huang, Z., Wen, K., Yang,

S., Men, R., Yu, L., Huang, F., Huang, S., Liu, D., Zhou,
J., and Lin, J. Gated attention for large language models:
Non-linearity, sparsity, and attention-sink-free. In Neural
Information Processing Systems, 2025.

Qu, J., Holzm¨uller, D., Varoquaux, G., and Le Morvan,

M. TabICL: A tabular foundation model for in-context
learning on large data. In International Conference on
Machine Learning, 2025.

Rahimi, A. and Recht, B. Random features for large-scale

kernel machines. In Neural Information Processing Sys-
tems, 2007.

Ramapuram, J., Danieli, F., Dhekane, E. G., Weers, F.,

Busbridge, D., Ablin, P., Likhomanenko, T., Digani, J.,
Gu, Z., Shidani, A., and Webb, R. Theory, analysis, and
best practices for sigmoid self-attention. In International
Conference on Learning Representations, 2025.

Robertson, J., Reuter, A., Guo, S., Hollmann, N., Hutter,

F., and Sch¨olkopf, B. Do-PFN: In-context learning for
causal effect estimation. In Neural Information Process-
ing Systems, 2025.

Rubachev, I., Kotelnikov, A., Kartashev, N., and Babenko, A.

On finetuning tabular foundation models. arXiv preprint
arXiv:2506.08982, 2025.

12

Schaipp, F. Optimization benchmark for diffusion models

on dynamical systems. In EurIPS 2025 Workshop on
Principles of Generative Modeling (PriGM), 2025.

Sergazinov, R. and Yin, S.-A. Chunked TabPFN: Exact

training-free in-context learning for long-context tabular
data. arXiv preprint arXiv:2509.00326, 2025.

Shah, J., Bikshandi, G., Zhang, Y., Thakkar, V., Ramani,

P., and Dao, T. FlashAttention-3: Fast and accurate at-
tention with asynchrony and low-precision. In Neural
Information Processing Systems, 2024.

Spinaci, M., Polewczyk, M., Schambach, M., and Thelin,

S. ConTextTab: A semantics-aware tabular in-context
learner. In Neural Information Processing Systems, 2025.

Steinwart, I. When does a Gaussian process have its paths

in a reproducing kernel Hilbert space? arXiv preprint
arXiv:2407.11898, 2024.

Steinwart, I. and Christmann, A. Support Vector Machines.

Information Science and Statistics. Springer, 2008.

Su, J., Ahmed, M., Lu, Y., Pan, S., Bo, W., and Liu, Y.

RoFormer: Enhanced transformer with rotary position
embedding. Neurocomputing, 568:127063, 2024.

Thomas, V., Ma, J., Hosseinzadeh, R., Golestan, K., Yu, G.,

Volkovs, M., and Caterini, A. Retrieval & fine-tuning for
in-context tabular models. Neural Information Processing
Systems, 2024.

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,

L., Gomez, A. N., Kaiser, L., and Polosukhin, I. Atten-
tion is all you need. In Neural Information Processing
Systems, 2017.

Vasylenko, P., Pitorro, H., Martins, A., and Treviso, M. V.

Long-context generalization with sparse attention. In
International Conference on Learning Representations,
2026.

Veliˇckovi´c, P., Perivolaropoulos, C., Barbero, F., and Pas-

canu, R. Softmax is not enough (for sharp size generalisa-
tion). In International Conference on Machine Learning,
2025.

Vetter, J., Gloeckler, M., Gedon, D., and Macke, J. H. Effort-

less, simulation-efficient Bayesian inference using tabular
foundation models. In Neural Information Processing
Systems, 2025.

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M.,

Reddy, T., Cournapeau, D., Burovski, E., Peterson, P.,
Weckesser, W., Bright, J., et al. SciPy 1.0: fundamental
algorithms for scientific computing in python. Nature
Methods, 17(3):261–272, 2020.
```

## PDF Page 013

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Wilson, A. G. and Izmailov, P. Bayesian deep learning and

a probabilistic perspective of generalization. In Neural
Information Processing Systems, 2020.

Xu, D. Q., Cirit, O., Asadi, R., Sun, Y., and Wang, W.

Mixture of in-context prompters for tabular PFNs. In
International Conference on Learning Representations,
2025.

Ye, H.-J., Liu, S.-Y., Cai, H.-R., Zhou, Q.-L., and Zhan,

D.-C. A closer look at deep learning methods on tabular
datasets. arXiv preprint arXiv:2407.00956, 2024.

Zhang, X., Chang, X., Li, M., Roy-Chowdhury, A., Chen,

J., and Oymak, S. Selective attention: Enhancing trans-
former through principled context control. In Neural
Information Processing Systems, 2024.

Zhang, X., Ren, G., Yu, H., Yuan, H., Wang, H., Li, J., Wu,

J., Mo, L., Mao, L., Hao, M., et al. LimiX: Unleashing
structured-data modeling capability for generalist intelli-
gence. arXiv preprint arXiv:2509.03505, 2025.

Zhang, X., Maddix Robinson, D., Yin, J., Erickson, N.,

Ansari, A. F., Han, B., Zhang, S., Akoglu, L., Faloutsos,
C., Mahoney, M., et al. Mitra: Mixed synthetic priors for
enhancing tabular foundation models. In Neural Informa-
tion Processing Systems, 2026.

13
```

## PDF Page 014

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model
Appendices

Contents

A More Architecture Details About TabICLv2
16

A.1
Repeated feature grouping
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16

A.2
Compression then ICL
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16

A.3
Many-class classification . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
16

A.4
Model configuration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
18

B
More Pretraining Details About TabICLv2
19

B.1
Three pretraining stages . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19

B.2
Speed and memory optimization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
19

C Additional Ablation Results
21

D Other Things We Tried
21

E
Details on the Prior
23

E.1
Differences to previous priors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
23

E.2
Sampling correlated scalars . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24

E.3
Random dataset . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24

E.4
Random graph . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24

E.5
Random node function . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
24

E.6
Random converter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25

E.7
Random multi-function . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25

E.8
Random functions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
25

E.9
Random activations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
27

E.10 Random matrix . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28

E.11 Random weights
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28

E.12 Random points
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28

E.13 Postprocessing
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
28

E.14 Filtering . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29

F
Plots for the Prior
29

G Path Smoothness for Gaussian Processes
35

H Inference Optimization for TabICLv2
37

H.1
Efficient attention computation via selective query-key-value projections . . . . . . . . . . . . . . . . . .
37

14
```

## PDF Page 015

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

H.2
Offloading technique . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
37

I
Quantile Distribution
40

I.1
Problem setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40

I.2
Quantile function . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
40

I.3
Quantile crossing correction
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41

I.4
Tail parameter estimation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42

I.5
Cumulative distribution function (CDF) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
42

I.6
Probability density function (PDF) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43

I.7
Continuous ranked probability score (CRPS) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
43

I.8
Moment calculations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45

I.9
Empirical validation on synthetic regression tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
46

J
Detailed Results on the TabArena Benchmark
49

J.1
Aggregation metrics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49

J.2
Results on all datasets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
49

J.3
Results on binary classification datasets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53

J.4
Results on multiclass classification datasets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
54

J.5
Results on regression datasets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
56

K Detailed Results on the TALENT Benchmark
57

K.1
Benchmark overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57

K.2
Results on all datasets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
57

K.3
Results on binary classification datasets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
60

K.4
Results on multiclass classification datasets (≤10 classes)
. . . . . . . . . . . . . . . . . . . . . . . . .
63

K.5
Results on multiclass classification datasets (> 10 classes)
. . . . . . . . . . . . . . . . . . . . . . . . .
66

K.6
Results on regression datasets
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
68

K.7
Results on small datasets with less than 10K samples . . . . . . . . . . . . . . . . . . . . . . . . . . . .
71

K.8
Results on large datasets with more than 10K samples . . . . . . . . . . . . . . . . . . . . . . . . . . . .
72

K.9
Model rankings with respect to meta-features
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
74

L
Other Experiments
76

L.1
Effect of ensemble size . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76

L.2
Direct statistical comparison to RealTabPFN-2.5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76

L.3
Few-shot benchmark
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76

L.4
Few-shot comparison to LLMs . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76

L.5
Benchmarking TabPFN’s Random Forest extension . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
76

L.6
Noise resilience . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
77

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

A. More Architecture Details About TabICLv2

A.1. Repeated feature grouping

The generalization of our repeated feature grouping pattern from groups of three columns to groups of k columns among m
columns is to define group i (for i ≥0) as

(xi+20−1 mod m, xi+21−1 mod m, . . . , xi+2k−1−1 mod m) .

Lemma A.1 shows that whenever m ≥2k, no pair of columns occurs together in two groups. In principle, larger k yields a
more expressive architecture, as the linear layer can always learn to ignore some of the columns. In practice, we use k = 3
since larger values did not seem beneficial in initial experiments.

Lemma A.1 (Intersections of feature groups). For k ≥0, m ≥1, i ∈{0, . . . , m −1}, define the set

Ii,k,m := {i + 2l −1 mod m | 0 ≤l ≤k −1} .

Then, if m ≥2k, we have |Ii,k,m ∩Ij,k,m| ≤1 for all 0 ≤i < j ≤m −1.

Proof. Suppose that |Ii,k,m ∩Ij,k,m| ≥2. But then, by shift invariance, for all n ∈Z, |Ii+n mod m,k,m ∩Ij+n mod m,k,m| ≥
2. Hence, by a suitable shift, we can assume without loss of generality that i = 0 and j ≤m/2 ≤m −2k−1. Hence, the
modulo in the definitions of Ii,k,m and Ij,k,m does nothing and we can find a, b, c, d ∈{0, . . . , k −1} with a̸ = b and

i + 2a −1 = j + 2c −1 ,

i + 2b −1 = j + 2d −1 .

which in particular implies

(i + 2b −1) −(i + 2a −1) = (j + 2c −1) −(j + 2d −1) ,

yielding 2b + 2d = 2a + 2c. But this means that {b, d} = {a, c}. From i < j we know that a > c and b > d, implying
a = b and c = d, contradicting our previous assumption.

Note that the assumption m ≥2k can likely be relaxed to m ≥2k −1.

A.2. Compression then ICL

Column-wise embedding. Column-wise embedding processes each column through a set transformer TFcol (Lee et al.,
2019). Its core is induced self-attention with k inducing vectors that proceeds in two stages: the first stage aggregates
input information into inducing vectors and the second broadcasts back to the input, reducing complexity from O(n2)
to O(nk). We make three improvements: (a) we directly use the outputs of TFcol as feature embeddings, while TabICL
applies an additional transformation; (b) we apply our query-aware scalable softmax (QASSMax) to the first stage of
induced self-attention; and (c) TFcol is essentially an in-context learner operating within each column thanks to target-aware
embedding.

Row-wise interaction. Following TabICL (Qu et al., 2025), we prepend four learnable [CLS] tokens to each row and
process them through a transformer TFrow with RoPE (Su et al., 2024). The outputs of the [CLS] tokens are concatenated to
form a 4d-dimensional row embeddings, effectively collapsing the feature dimension.

Dataset-wise in-context learning. Training row embeddings are combined with target embeddings. A transformer TFicl
processes all embeddings, where test samples attend only to training samples. A two-layer MLP converts the outputs into
target predictions. We apply QASSMax to TFicl to improve its long-context generalization.

A.3. Many-class classification

Like many tabular foundation models, TabICLv2 is pretrained on classification tasks with up to 10 classes. For tasks with
more classes, TabICL (Qu et al., 2025) proposed hierarchical classification during the ICL stage, which recursively partitions
classes into subproblems with at most 10 classes each. However, our target-aware embedding introduces label information

16
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

before hierarchical partitioning occurs. Since our label encoder supports at most 10 classes, we need a mechanism to handle
many-class scenarios at this early stage. We propose mixed-radix ensembling, which generates multiple simplified views of
the original labels, each containing at most 10 classes. The key idea is to decompose the class label using a mixed-radix
number system, where each digit corresponds to a different view of the classification problem.

Computing balanced bases.
For a task with C > 10 classes, we first compute a sequence of balanced bases
[k0, k1, . . . , kD−1] satisfying two constraints:

1. Each base is bounded: ki ≤10 for all i

2. The product covers all classes: �D−1
i=0 ki ≥C

We select bases to be as balanced as possible (i.e., ki ≈kj) to ensure each view captures roughly equal discriminative
information. The number of views D is minimized subject to these constraints.

Mixed-radix label encoding.
Given the bases [k0, . . . , kD−1], each class label y ∈{0, 1, . . . , C −1} is re-encoded into
D views using mixed-radix decomposition:

�
y / �

�
mod ki,
i = 0, . . . , D −1
(A.1)

y(i) =

j>i kj

This is analogous to representing a number in a mixed-radix positional system, where each “digit” y(i) takes values in
{0, 1, . . . , ki −1}. Consider a 16-class problem (C = 16) with bases [k0, k1] = [4, 4]:

View 0: y(0) = ⌊y/4⌋partitions classes into consecutive blocks:

– Classes {0, 1, 2, 3} →0
– Classes {4, 5, 6, 7} →1
– Classes {8, 9, 10, 11} →2
– Classes {12, 13, 14, 15} →3

View 1: y(1) = y mod 4 partitions classes by remainder:

– Classes {0, 4, 8, 12} →0
– Classes {1, 5, 9, 13} →1
– Classes {2, 6, 10, 14} →2
– Classes {3, 7, 11, 15} →3

Each view creates a different grouping of the original classes, and no single view can distinguish all 16 classes. However,
the combination of both views uniquely identifies each class: the pair (y(0), y(1)) forms a bijection with the original label y.

Ensemble aggregation.
For each view i, we run the column-wise transformer TFcol with the corresponding re-encoded
labels:

O(i) = TFcol(E1 + EmbedTAE(y(i)))
(A.2)

where E1 denotes the embeddings before label injection and EmbedTAE is the target-aware embedding layer. The final
output is the average across all views:

D−1
�

D−1
�

Oavg = 1

O(i) = 1

TFcol(E1 + EmbedTAE(y(i)))
(A.3)

D

D

i=0

i=0

Relationship to error-correcting output codes.
Our approach is inspired by error-correcting output codes (ECOC) (Di-
etterich & Bakiri, 1994), which decomposes multi-class classification into multiple binary problems. However, unlike
ECOC which uses binary codes and trains separate classifiers, our method: (1) uses k-ary codes with k ≤10 to match
our pretrained label encoder capacity, (2) operates at the embedding level rather than the prediction level and averages
embeddings rather than combining binary predictions.

17
```

[EXTRACTION_LIMITATION: physical PDF page 017: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Combined with hierarchical classification.
Hierarchical classification operates at the ICL stage, while mixed-radix
ensembling handles many-class scenarios at the column-wise embedding stage. Together, they enable TabICLv2 to handle
classification tasks with an arbitrary number of classes without retraining.

A.4. Model configuration

TabICLv2 adopts an architecture similar to TabICL, consisting of column-wise embedding through a Set Transformer TFcol,
row-wise interaction through a Transformer encoder TFrow, and dataset-wise in-context learning through a Transformer
encoder TFicl. We train separate checkpoints for classification and regression tasks. Table A.1 summarizes the key
architectural differences between the two models.

Classification model.
TFcol consists of three induced self-attention blocks with 128 inducing vectors, model dimension
d = 128, and 8 attention heads. The target-aware embedding EmbedTAE is a learnable lookup table providing class
embeddings for 10 classes.

TFrow is a 3-layer Transformer encoder with model dimension d = 128 and 8 attention heads. It uses 4 learnable [CLS]
tokens to aggregate feature-wise information into a single row representation.

TFicl is a 12-layer Transformer encoder with model dimension d = 512 and 8 attention heads. The ICL-stage target
embedding EmbedICL is also a learnable lookup table for 10 classes.

All Transformer attention blocks use pre-norm layer normalization with learnable weights and biases and GELU activations.
The feedforward modules use a dimension expansion factor of 2.

The final prediction head is a 2-layer MLP with hidden dimension 1024 and output dimension 10.

For QASSMax, MLPbase : R →RH×dhead and MLPgate : Rdhead →Rdhead are both 2-layer MLPs with hidden dimension
64 and GELU activation. The last layer of MLPgate is initialized to zero, ensuring the initial modulation is identity.

Regression model.
Adapting TabICLv2 for regression requires minimal architectural changes: the target-aware embedding
EmbedTAE and ICL-stage target embedding EmbedICL use linear layers to embed continuous targets instead of class
lookup tables, and the final MLP outputs 999 quantile predictions instead of class probabilities.

Compared to the classification model, the regression model uses bias-free layer normalizations with learnable weights only.

18
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Table A.1. Model configuration for classification and regression.

Component
Classification
Regression

TFcol (Column-wise embedding)

Layers
3
3
Inducing vectors
128
128
Model dimension
128
128
Attention heads
8
8

TFrow (Row-wise interaction)

Layers
3
3
Model dimension
128
128
Attention heads
8
8
[CLS] tokens
4
4

TFicl (In-context learning)

Layers
12
12
Model dimension
512
512
Attention heads
8
8

Target embedding

EmbedTAE
Lookup (10 classes)
Linear
EmbedICL
Lookup (10 classes)
Linear

Prediction head

Hidden dimension
1024
1024
Output dimension
10
999

Other settings

LayerNorm bias
Yes
No
FFN expansion
2×
2×
Activation
GELU
GELU

B. More Pretraining Details About TabICLv2

B.1. Three pretraining stages

Following TabICL (Qu et al., 2025), we adopt a three-stage pretraining curriculum that progressively increases the sample
size of synthetic datasets with batch size of 64 as follows:

• Stage 1: 500K steps with 1,024 samples per dataset.
• Stage 2: 40K steps with 400–10,240 samples (log-uniform).
• Stage 3: 10K steps with 400–60,000 samples (log-uniform).

Figure B.1 shows the performance of TabICLv2 after each stage on the TALENT benchmark. Each stage yields consistent
improvements: on all datasets (Figure B.1a), average rank improves from 9.94 (Stage 1) to 5.69 (Stage 2) to 5.41 (Stage
3). The gains are most pronounced on large datasets with more than 10K samples (Figure B.1c): Stage 1 achieves only
rank 14.91, comparable to XGBoost (14.60), but Stage 2 dramatically improves to 5.50 and Stage 3 further reaches 4.71,
substantially outperforming all baselines including RealTabPFN-2.5 (6.35). This demonstrates that exposure to larger
synthetic datasets during pretraining is crucial for generalization to real-world large-scale datasets.

B.2. Speed and memory optimization

Automatic mixed precision is always used. For stage 3, we enable gradient checkpointing when the sample size exceeds
20K to avoid the out-of-memory error. For stages 2 and 3, we use FlashAttention-3 (Shah et al., 2024), which provides an
average 1.3× speedup over FlashAttention-2 (Dao, 2024) on large-scale pretraining.

19
```

## PDF Page 020

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25
30

SwitchTab [28.91]

[5.41] TabICLv2-Stage3
[5.69] TabICLv2-Stage2
[6.16] RealTabPFN-2.5
[6.53] TabPFN-2.5
[9.61] LimiX
[9.94] TabICLv2-Stage1
[10.17] TabPFNv2
[12.20] TabICL
[13.11] ModernNCA
[13.15] CatBoost
[13.43] RealMLP
[14.09] TabR
[14.30] LightGBM
[15.27] XGBoost
[16.93] FT-Transformer
[17.40] MLP-PLR

TabNet [27.51]
GrowNet [26.39]
TabTransformer [25.64]

Linear [24.86]
DANets [24.71]

KNN [23.54]
NODE [21.14]
TANGOS [20.77]

SNN [20.23]
PTaRL [19.66]
ExcelFormer [19.25]

MLP [19.20]
ResNet [19.08]
AutoInt [19.05]
DCNv2 [18.91]
RandomForest [18.76]

(a) Results on all datasets

5
10
15
20
25

TabNet [28.59]
SwitchTab [28.16]

[5.79] TabICLv2-Stage2
[5.79] TabICLv2-Stage3
[6.06] RealTabPFN-2.5
[6.35] TabPFN-2.5
[7.24] TabICLv2-Stage1
[7.69] LimiX
[8.60] TabPFNv2
[11.32] TabICL
[13.82] ModernNCA
[14.01] CatBoost
[14.30] LightGBM
[15.14] RealMLP
[15.63] XGBoost
[15.80] TabR
[17.13] RandomForest
[18.33] FT-Transformer

GrowNet [25.69]
TabTransformer [24.81]

DANets [24.36]

Linear [23.41]

KNN [22.49]
NODE [21.08]
ExcelFormer [20.48]

SNN [20.38]
PTaRL [20.30]
AutoInt [19.99]
DCNv2 [19.90]
TANGOS [19.89]

MLP [19.73]
ResNet [19.44]
MLP-PLR [19.32]

(b) Results on small datasets with less than 10K samples

5
10
15
20
25
30

SwitchTab [30.30]

[4.71] TabICLv2-Stage3
[5.50] TabICLv2-Stage2
[6.35] RealTabPFN-2.5
[6.86] TabPFN-2.5
[10.28] RealMLP
[10.93] TabR
[11.57] CatBoost
[11.78] ModernNCA
[13.07] TabPFNv2
[13.16] LimiX
[13.84] TabICL
[13.84] MLP-PLR
[14.30] LightGBM
[14.35] FT-Transformer
[14.60] XGBoost
[14.91] TabICLv2-Stage1

GrowNet [27.68]

Linear [27.54]
TabTransformer [27.18]

TabNet [25.50]

KNN [25.47]
DANets [25.35]
TANGOS [22.42]
RandomForest [21.78]

NODE [21.26]

SNN [19.95]
PTaRL [18.47]
ResNet [18.42]

MLP [18.23]
AutoInt [17.32]
DCNv2 [17.09]
ExcelFormer [16.99]

(c) Results on large datasets with more than 10K samples

Figure B.1. Critical difference diagram on the TALENT benchmark for TabICLv2 pretrained on three stages.

20
```

## PDF Page 021

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

C. Additional Ablation Results

In the main text (Section 7), we present ablation results based on log-loss. Here, we provide additional results using
normalized accuracy (Figure C.1a) and Elo (Figure C.1b). Across all three metrics, the ordering of ablations remains
consistent, leading to the same conclusions about the contribution of each component.

We additionally perform two more ablation experiments:

Increasing model depth.
We ablate the effect of increasing model depth (light red line in Figure C.1): 4 layers for
TFcol and TFrow (instead of 3) and 18 layers for TFicl (instead of 12). Based on log-loss, this deeper model shows no clear
improvement over the reference model. However, normalized accuracy and Elo suggest a slight improvement toward the end
of pretraining. This marginal gain is likely due to insufficient pretraining for the larger model to fully converge. Nonetheless,
since our goal is to achieve state-of-the-art performance through principled innovations rather than simply scaling up model
size, we did not pursue this direction further.

Adding noise to the prior.
Following TabPFNv2 (Hollmann et al., 2025), which adds Gaussian noise at each edge of the
causal graph during synthetic data generation to introduce uncertainty, we experimented with incorporating similar noise
into our prior (green solid line in Figure C.1). However, this modification has negligible impact on performance across all
metrics.

D. Other Things We Tried

Here, we want to describe some other things that we tried but did not end up using, mostly in smaller-scale experiments and
without careful analysis. We hope that it can serve as anecdotal evidence to other model developers. Generally, the results of
pretraining runs are somewhat noisy, so these observations have to be taken with at least one grain of salt. Reducing the
pretraining noise could itself be a useful contribution of future research.

Pretraining.
Contrary to Ma et al. (2025), we did not see a benefit from using schedule-free AdamW (Defazio et al.,
2024) over regular AdamW with a cosine schedule. We found some benefit from AdEMAMix (Pagliardini et al., 2025)
in small-scale runs compared to AdamW, but it performed worse than Muon, and a combination of both did not seem to
help. For AdamW, decreasing β2 showed improvements at least for shorter runs. The comparisons between cautious weight
decay, weight decay, and no weight decay were not very clear; we went with cautious weight decay due to its inclusion in
the NanoGPT speedrun (Jordan et al., 2024a). Since Ma et al. (2025) used label smoothing but this can hurt the performance
on metrics like log-loss, we tried a label smoothing schedule that decays to zero at the end of training, but it resulted in
equal performance.

Architecture: embeddings.
We did not see benefits from using MLPs instead of linear layers for embedding x. Adding
log(n) together with x was not helpful in small runs either. Surprisingly, using regular column-wise attention instead of
ISAB performed worse in some runs. Mixing the layers of the column- and row-attention stages did not seem beneficial, and
it can be a disadvantage since it requires more transposes and results in less optimized CPU- and disk-offloading. Even with
such mixing, it did seem worse to have a separate column for y instead of adding the embedding of y to the embeddings of
the columns xi.

Architecture: row interaction.
It seems that the full row-wise attention (attention across columns, within a row) is
important, replacing it with induced self-attention performed considerably worse. We experimented a bit with random
feature identifiers in the version used by LimiX (Zhang et al., 2025), but it was unclear whether they are beneficial.

Architecture: normalizations.
We did not see improvements from different placements of normalization layers (though
the experiments used shallower nets). Additionally, bias-free or parameter-free layernorms seemed to perform similar to full
layernorms while being faster, but we were not very confident in whether these measurements are good enough.

Architecture: other.
TabPFNv2-type architectures seemed to perform well, and we have no clear conclusion in which
situations they are better or worse than the TabICLv2 architecture. Due to the higher runtime complexity and per-step time
of the TabPFNv2 architecture, we discarded it. Experiments with residual connections did not show much difference in the

21
```

## PDF Page 022

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

0.80

Min-Max Norm. Accuracy

0.75

0.70

0.65

0.60

TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2
TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2

0.55

0
50k
100k
150k
200k
250k
Pretraining Step

(a) Ablation results based on normalized accuracy

1200

1100

1000

Elo

900

800

TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2
TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2

700

600

0
50k
100k
150k
200k
250k
Pretraining Step

(b) Ablation results based on Elo

TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2
TabICL
TabPFNv2

RealTabPFN-2.5
TabICLv2

Min-Max Norm. Log-Loss

0.4

0.3

0.2

0.1

0
50k
100k
150k
200k
250k
Pretraining Step

Ref with TabICL prior
Ref with TabICL architecture
Ref −early target
Ref : Muon →AdamW
Ref −prior ﬁltering

Ref −feature grouping
Ref + prior noise
Ref (2 runs)
Ref + more layers
Ref + QASSMax

(c) Ablation results based on log-loss

Figure C.1. Ablation results using different metrics.

22
```

[EXTRACTION_LIMITATION: physical PDF page 022: ROTATED_TEXT]

## PDF Page 023

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

results. Increasing the number of attention heads from 4 to 8 in TFcol and TFicl seemed slightly beneficial in small-scale
runs with a smaller model, but not necessarily in large-scale runs.

Other things.
For regression (judged by MSE), we found incremental spline quantile functions (ISQF, Park et al., 2022) to
work similarly well as regular quantile regression, but discarded them due to their computational (and conceptual) overhead.
While LimiX (Zhang et al., 2025) included convolution-based functions in their prior, we did not see a measurable benefit
from including these functions into our prior, at least when fine-tuning TabICL on our prior. TabICL uses a masking
mechanism to deal with micro-batches in which some datasets have fewer columns, where the rest of the columns are filled
up with zeros. We did not implement this and the pretraining still worked well.

E. Details on the Prior

In the following, we describe left-out details from the prior description in Section 5, with a focus on a more implementation-
related description. To keep the prior modular, we decompose it into sampling methods for different objects: random
datasets, random functions, random points, random matrices, and so on. These will be described in the following subsections
(which may sometimes refer to components introduced by later subsections). Some of the components are visualized in
Appendix F.

E.1. Differences to previous priors

The closest prior to ours is probably the TabPFNv2 prior (Hollmann et al., 2025), though not all details about it are known.
However, our prior still differs from it in many ways by introducing new mechanisms:

• We introduce a new correlated scalar sampling mechanism (Appendix E.2).

• We introduce a new random graph sampling mechanism (Appendix E.4).

• We introduce additional computations at each node that create random node and feature importances (Appendix E.5).

• We make the extraction of numerical and categorical features more precise through the introduction of random
converters (Appendix E.6) and provide more variants for categorical converters.

• We explicitly introduce multiple ways to apply random functions in the case of multiple parent nodes (Appendix E.7; it
is unclear if this case can occur in TabPFNv2).

• We introduce new random function types and diversify existing ones (Appendix E.8). In particular, for tree-based
functions we do not only use single trees as in TabPFNv2. Instead, we use an ensemble of CatBoost-style symmetric
trees which facilitate efficient computations. Our GP functions are extended and multivariate versions of the random
GP activations from TabICL and come with a detailed theoretical analysis (Appendix G). We also introduce random
linear, quadratic, clustering-based, and product functions.

• We add more random activations (Appendix E.9).

• While TabPFNv2 uses random Gaussian matrices, we introduce four additional random matrix types (Appendix E.10).

• We introduce random weights that are useful in multiple places, be it for sampling correlated categoricals, feature
importances, or singular values (Appendix E.11).

• We introduce more mechanisms to sample random points, by applying a random function to different kinds of base
distributions (Appendix E.12).

• We introduce a filtering mechanism similar to Dong et al. (2025) in Appendix E.14.

• In addition, for scalar random variables like the number of categories etc., we generally use different choices of
distributions, either to fit our framework, or because they are not known for TabPFNv2.

23
```

## PDF Page 024

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

E.2. Sampling correlated scalars

When sampling scalar numerical values within the prior, we want some of them to be correlated, since we expect some
properties to be correlated in real datasets. For example, correlated quantities could include the cardinalities of different
categorical columns. To know which values should be correlated, we assign names to them such as “categorical cardinality”.
All values with that name are sampled from the same distribution, whose parameters are themselves sampled once for every
name.

Mechanism:
For each variable name, we sample t ∼Uniform[0, 1] and s ∼LogUniform[0.1, 10000] and set α :=
st, β := s(1 −t). For each time a variable should be sampled for that name, a base variable is sampled as u ∼Beta(α, β).
Then, it is affinely transformed to a desired range, the exponential is taken for log-type distributions, and it is rounded down
for integer-valued random variables. We denote uniform-like real-valued and integer-valued random variables with bounds
a, b by Num(a, b), Int(a, b) and log-uniform-like versions as LogNum(a, b), LogInt(a, b).

For categorical values (like the random function type used at each node), we intended to implement correlated sampling, but
it was not used due to a bug.

E.3. Random dataset

We first sample some general characteristics of the dataset. For classification, we sample the number of classes from
UniformInt(2, 10). The ratio of categorical columns is sampled from Uniform(−0.5, 1.2) and subsequently clipped to
[0, 1]. The categorical cardinalities are sampled from LogInt(2, M), where the maximum cardinality is sampled once as
M ∼LogInt(2, 9), and a uniform random fraction of them is sampled through the correlated sampling mechanism. The
total number of columns is configurable but is sampled from UniformInt(2, 100) in our training runs.

We then sample a random graph with LogInt(2, 32) nodes. To assign the different target columns to nodes in the randomly
sampled graph, for each column type (either input columns for x, or the target column y), we sample the number of eligible
nodes uniformly, then sample a subset of nodes of that size, and then assign each column to a random node in that subset.
The graph sampling and node assignment is potentially repeated until the graph filtering mechanism accepts it. The nodes
are then traversed in topological order and their corresponding random node functions are called with the data from all
parent nodes as input. Nodes that are not needed for the final dataset computation are pruned. Finally, the obtained dataset is
shuffled randomly and split into train and test parts.

E.4. Random graph

For node indices i < j, an edge is placed with probability

pij = sigmoid(A + Bi + Cj) ,

where A, Bi, Cj are independent standard Cauchy random variables. A controls the general level of connectivity, while Bi
and Cj control the individual outgoing and incoming connectivities of the nodes, respectively. Compared to independent
Bernoulli probabilities, this model yields more diverse connectivity patterns. Cauchy random variables have heavy tails and
therefore yield higher probabilities of “exceptions to the rule”.

E.5. Random node function

We first obtain a matrix X ∈Rn×di from a random multi-function applied to the parent node data, or from the random
points mechanism if there are no parents. Here, di = �

j dij + LogInt(1, 32), where the dj are the dimensions required
by the random converters for extracting the dataset columns from the node. A random converter can extract a column and
also modify (e.g., discretize) the corresponding portion of the node data. We then standardize the columns of X. Then, we
sample a weights vector w ∈Rdi and multiply each column of X by the corresponding weight. Afterwards, we divide X by
the average (over samples) L2 norm of the vectors. The motivation to use the L2 norm instead of the RMS norm is to keep
the vector norms small in high dimensions, such that high-dimensional functions do not become too difficult to learn. Now,
we apply the random converters for the assigned columns to their respective dij dimensions, updating the respective part of
X with their output. Finally, in the “random rescale” step, we multiply X by a scalar LogNum(0.1, 10).

24
```

[EXTRACTION_LIMITATION: physical PDF page 024: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 025

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

E.6. Random converter

We introduce converters

X′, v = converter(X),
X, X′ ∈Rn×d, v ∈Rn ,

which extract a column v for the generated dataset while also potentially modifying the node data X to X′.

Numerical converters:
We set v = X, d = 1, and choose X′ = f(X), where f is sampled as the identity or a warping
function based on a Kumaraswamy distribution (Kumaraswamy, 1980) after min-max scaling, following Hollmann et al.
(2025). For the Kumaraswamy warping, we min-max scale values x to the range [0, 1] and then compute 1 −(1 −xa)b with
a, b ∼LogNum(0.2, 5). The Kumaraswamy warping is unintentionally applied to compute x′ instead of v.

Categorical converters:
Let c ∈N be the number of desired categories. We use two main approaches:

• Neighbor-based: We choose a random subset of c points from the data. As in the RandomDiscretizationFunction, we
then map each point x to its closest point in the subset as measured by the Lp distance, p = LogNum(0.5, 4). The
index of the closest center is the class index. For neighbor-based approaches, we sample the desired dimension d of x
as c with probability 1/2 and Int(1, c −1) otherwise.

• Softmax-based: We sample the category from

softmax(a˜x + b) ,

where ˜x is a standardized version of the input x ∈Rc, a ∼LogNum(0.1, 10), and b = log(w + 10−4) with w ∈Rc

being a random weight vector. The variation in a can create different levels of separation between categories, and the
variation in b can create different levels of imbalance. For softmax-based approaches, we always need the dimension of
x to be d = c.

We further distinguish different approaches to compute the transformed node vector x′:

• Output the input x (neighbor- or softmax-based)

• Output the category index i, repeated to get a d-dimensional vector (neighbor- or softmax-based).

• Output the closest center (neighbor-based) or a random function applied to the closest center (neighbor-based).

• Sample random points {z1, . . . , zc}, then output zi where i is the category index (softmax-based).

In total, we obtain seven combinations of categorical converters, of which we sample one randomly.

E.7. Random multi-function

If there is only a single input node, we use a random function (see below). Otherwise, if there are nin input nodes, we
proceed as follows: With probability 1/2, we concatenate the tensors of all input nodes along the features dimension and
apply a random function to it. Else, we apply separate random functions to each input node, obtaining nin tensors of
dimension n × d that are aggregated along the nin axis using one of the following four element-wise aggregations: sum,
product, max, or logsumexp.

E.8. Random functions

RandomNNFunction
A random NN with LogInt(1, 3) linear layers, hidden width LogInt(1, 127) (drawn once per
NN), and a 50% chance each of including an activation at the beginning or end of the network. The linear layers use
RandomLinearFunction (no bias, but there is a bias in the activation function).

RandomTreeFunction
Generates LogInt(1, 128) trees, of depth Int(1, 7). Each tree is symmetric (= oblivious), meaning
that it uses the same splitting criterion for all nodes on the same layer. The split dimension is chosen randomly with
probability proportionally to the standard deviation of data in that dimension, to respect the feature importances that were
randomly sampled on the input nodes. The split points are random samples from the arriving data in the respective dimension.
The leaf values are standard normal random values. Then, each tree is evaluated for the data and the corresponding leaf
values are averaged.

25
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 026

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

RandomDiscretizationFunction
Chooses a subset of samples from X as centers, with the number of samples being
LogInt(2, 255). It then maps each point x to its closest center as measured by the Lp distance, p = LogNum(0.5, 4), and
applies a random linear function to the result.

RandomGPFunction
This function computes f(Mx) = (f1(Mx), . . . , fd(Mx)), where each component fi is sampled
from a Gaussian process with a random kernel k shared between all i. Here, Mij = αwiAij with random weights vector
w, random scale α ∼LogNum(0.5, 10), and a random Gaussian matrix A. This choice is inspired by the random GP
activations in TabICL as well as the success of tuning over different kernels with different bandwidths (scales) and learnable
linear input transformations in xRFM (Beaglehole et al., 2026).

The first question is how to design the random kernels k. In order to use a random Fourier features approximation (Rahimi &
Recht, 2007), we design k directly in the Fourier domain. Suppose that g : Rd →R≥0 is integrable and even (g(x) = g(−x)
for all x). Then k(x, x′) = ˇg(x −x′) is a real-valued kernel on Rd (see e.g. Lemma G.2), where ˇg(x) =

�
ei⟨x,ω⟩g(ω) dω
is the inverse Fourier transform of g. In Appendix G, we show that the tail behavior of g is directly related to the smoothness
of functions sampled from the GP: If there exist constants c, C, r0 > 0 such that

c∥ω∥−q ≤g(ω) ≤C∥ω∥−q
whenever ∥ω∥≥r0,
(E.1)

then the sample paths (sampled functions) from the GP essentially have smoothness (q −d)/2, at least when q > 2d. If g
is a probability density function (integrates to 1), we can approximate k using random Fourier features (Rahimi & Recht,
2007):
k(x, x′) ≈ϕ(x)⊤ϕ(x′),
ϕ(x) =

�
2/p cos(Wx + b) ∈Rp ,

where the rows of W are independently drawn from g and bi ∼Unif[0, 2π] i.i.d. The dimension p can be chosen arbitrarily
large to improve the approximation quality; we follow Qu et al. (2025) and set p = 256.

As argued in Qu et al. (2025), for a standard normal random vector z ∈Rp, z⊤ϕ(x) follows a Gaussian process with kernel
ϕ(x)⊤ϕ(x′), which therefore approximates the Gaussian process with kernel k. For a general multi-output setting, we
therefore sample Z ∈Rdout×p with i.i.d. standard normal entries and compute (omitting the factor

√

2 which only rescales
the output)

f(Mx) = p−1/2Zϕ(Mx) = p−1/2Z cos(WMx + b) = p−1/2Z cos((Wdiag(w)A)x + b) ,

with w, A from the beginning of the explanation.

It remains to find a probability density function g for a given q from which we can efficiently sample. Since we can choose
a rotation-invariant distribution, we can just sample it as ω = rz/∥z∥, where z ∈Rd is a standard normal vector and r
controls the radial component of ω. For densities with tail Θ(∥ω∥−q), integration in spherical coordinates yields that the tail
of the density of r = ∥ω∥must behave like Θ(rd−1r−q) = Θ(rd−1−q).

We construct a family of 1D distributions with power-law tails that are easy to sample from: For a > 1, we define a CDF of
Ha(r) = 1 −(1 + r)1−a (for r ≥0). The associated PDF is ha(r) = H′

a(r) = (a −1)(1 + r)−a. We can then sample
from H using inverse CDF sampling: For u ∼Unif[0, 1],

H−1

1
1−a −1

a (u) = (1 −u)

is distributed according to Ha. We sample a ∼LogNum(2, 20), corresponding to q = a + d −1, and sample r from Ha.

With 50% probability, we choose another way to sample the kernel: Inspired by the choice of non-rotationally invariant
axis-aligned kernels in xRFM (Beaglehole et al., 2026), we alternatively sample each entry of ω independently from Ha.
This yields a product distribution g(ω) = g1(ω1) · . . . · gd(ωd) for ω, whose inverse Fourier transform ˇg yields a kernel that
is a product of one-dimensional kernels, as for the case “p = q” in xRFM (Beaglehole et al., 2026). We do not explicitly
prove a result about the path smoothness for product kernels, but a similar argument to Theorem G.1 in conjunction with
Theorem 4.2 of Steinwart (2024) should yield that for a > 2, the paths are contained in Sobolev spaces of dominating mixed
smoothness of order s whenever s < (a −1)/2. As in the other case, we sample a ∼LogNum(2, 20). Since the product
kernel constructed in this way is axis-aligned, we do not apply the random matrix M in the construction above to preserve
axis-alignment.

RandomLinearFunction
Samples a random matrix (Appendix E.10) and multiplies each vector x by this matrix.

26
```

[EXTRACTION_LIMITATION: physical PDF page 026: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 026. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 027

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

RandomQuadraticFunction
Computes

�

f(x)i =

Mijkxjxk ,

j,k

where each Mi is a random matrix, jointly sampled from the same random matrix type. To avoid quadratic complexity in
the dimension of x, we first subsample x to at most 20 dimensions if it has more than 20 dimensions. We include linear and
constant terms by appending 1 to the vector x.

RandomEMAssignmentFunction
This function type is inspired by the computation of the probability pi that the input
x is from the cluster i in the EM algorithm. However, we add some things like different Lp-norms and random powers q
without making sure that this corresponds to any real “cluster assignment” computation, simply for further increasing the
diversity of computed functions.

First, a number m = LogInt(2, max{16, 2dout}) of “Gaussians” is sampled. Then, centers µ1, . . . , µm are chosen
using random input vectors plus standard normal noise. Standard deviations σ1, . . . , σm are chosen independently as
exp(0.1 · Normal(0, 1)). Then, logits are computed as

li(x) = −1

2 log(2πσ2
i ) −(∥x −µi∥p/σi)q ,

where p = LogNum(1, 4), q = LogNum(1, 2). (The Gaussian case would be using p = 2, q = 1, and using d/2 instead of
1/2 in the equation.) Finally, the output is computed as

L(softmax(l(x))) ,

where L is a random linear function.

RandomProductFunction
Computes f(x)g(x), where f, g are two random functions (not product, NN, or EM, to
optimize speed).

E.9. Random activations

Following TabICL and TabPFNv2, we further expand the set of available activation functions. By activation functions, we
mean functions f : Rd →Rd that preserve the input dimension, even if they are not element-wise.

We use them as follows inside a NN, expanding upon the standardization + random rescaling from TabICL:

• We first standardize (subtract the mean and divide by the standard deviation) along the batch dimension.

• We rescale randomly, as x ←a(x −b), where a = LogNum(1, 10) and b is a random sample from the standardized
data. We choose b this way to avoid getting only zeros for activations like ReLU that are zero in a large portion of the
space.

• Now, we apply the activation.

• Finally, we standardize again.

For the activation, with probability 2/3 we pick one of the following fixed activations, otherwise one of the parametric
activations below that.

Fixed activations.
As fixed activations, we use Tanh, LeakyReLU, Elu, Identity, SELU, SiLU, ReLU, softplus, ReLU6,
HardTanh, signum, Heaviside, exp(−x2), exp, 1[0,1], sin, square, abs, softmax, one-hot argmax, argsort, logsigmoid,
log(max(|x|, 10−6)), rank, sigmoid, round, modulo 1.

Parametric activations.
We introduce the following activations with random parameters:

• ReLU(x)q with q ∼LogNum(0.1, 10).

27
```

[EXTRACTION_LIMITATION: physical PDF page 027: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 027. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 028

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

• sign(x)|x|q with q ∼LogNum(0.1, 10).

• (|x| + 10−3)−q with q ∼LogNum(0.1, 10).

• xm with m ∼Int(2, 5).

The latter two were only used for the random activation matrix.

E.10. Random matrix

We randomly sample a matrix from one of the following five types:

RandomGaussianMatrix: Consists of i.i.d. standard normal entries.

RandomWeightsMatrix: To sample a matrix of shape m × k, we compute Mij = Wij ⊙Gij, where G is a random Gaussian
matrix and Wi,· are random weight vectors (which are in general correlated through the correlated sampling mechanism).
Afterwards, the rows of M are normalized (divided by their norm).

RandomSingularValuesMatrix: To sample a matrix of shape m × k, we compute Udiag(w)V ⊤, where w ∈Rmin{m,k}

is a random weights vector and U, V are random Gaussian matrices of suitable shape. While sampling orthogonal U, V
would mean that we explicitly sample the singular value decomposition, using Gaussian U, V is faster and still produces a
rotation-invariant distribution (since for Gaussian U and arbitrary orthogonal matrix R, the distribution of U is the same as
the distribution of UR or RU).

RandomKernelMatrix: To sample a matrix of shape m×k, we sample k +m random covariance points x1, . . . , xk+m ∈R3

and a scaling factor γ ∼LogNum(0.1, 10), then create the Laplace kernel matrix Kij = exp(−γ∥xi −xm+j∥) and
multiply each entry by an independent random sign (a number in {−1, 1}).

RandomActivationMatrix: After sampling a matrix from one of the other types, we apply a random activation to the flattened
matrix, then add Gaussian noise with standard deviation 10−3. Unlike for the NN, we omit the standardization and random
rescaling in the activations, since the batch size is 1, preventing standardization.

Postprocessing.
After creating a matrix using one of the described types, we add 1e-6 times a random Gaussian matrix
and normalize each row of the resulting matrix. This prevents all-zero rows that could arise from some activation functions
in the RandomActivationMatrix.

E.11. Random weights

To emulate random feature importances, singular value decays, or (unnormalized) probability distributions, we introduce a
dedicated way to sample random positive vectors w ∈Rd

>0. We first generate

wm = m−q · exp(Normal(0, σ2)),
1 ≤m ≤d

with q ∼LogNum(0.1/ log(d + 1), 6) and σ ∼LogNum(10−4, 10). The lower and upper bounds for q are chosen such
that we can sample vectors where no weights are close to zero as well as vectors where almost all weights are close to zero.
Finally, we normalize and shuffle w.

E.12. Random points

Generating a matrix X ∈Rn×d of random points is in principle the same problem as generating a random dataset with
numerical columns, but here we only use cheaper mechanisms (and avoid infinite recursions). First, we sample either
standard normal points, uniform on [−1, 1]d, uniform on the unit ball, or random covariance points. Then, we apply a
random function to these points. The random covariance points are sampled as follows: For a given dimension d, sample
x ∈Rd from a standard normal or uniform on [−1, 1]d distribution, then compute A(w ⊙x), where ⊙is the elementwise
product, w ∈Rd are random weights, and A is a random Gaussian matrix.

E.13. Postprocessing

Following TabICL, columns with a single value are removed. Datasets are discarded if all columns were removed or less than
2 classes are present or the train and test splits cannot be fixed to contain the same classes. We ordinal-encode categoricals.

28
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 028. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 029

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

For all columns xi and in the regression case also y, we remove outliers, then standard-scale. We permute the column order
and the class indices (but not the categorical indices).

E.14. Filtering

The ExtraTrees-based filtering works as follows: We convert classification problems to regression using one-hot encoding,
to unify the two cases. To obtain very fast filtering, we then fit an ExtraTreesRegressor (Geurts et al., 2006) from scikit-learn
(Pedregosa et al., 2011) with n estimators=25, bootstrap=True, and max depth=6 on the full dataset. We then
test whether the out-of-bag predictions can achieve a lower MSE than the mean label by checking if this is the case on at
least 95% out of 200 bootstrap subsamples. If it is not the case, the dataset is rejected.

F. Plots for the Prior

Figure F.1 shows random datasets from the prior. Random function types are shown in Figures F.2, F.3, F.4, F.7, F.5, F.6, F.8,
and F.9. Random graphs are shown in Figure F.10. Figure F.11 shows random points. Random matrices are visualized in
Figures F.12, F.13, F.14, F.15, F.16.

Figure F.1. Random classification datasets from the prior. Datasets contain 500 samples and two columns in x. The color shows the

class label. Only datasets containing at least 10 unique values on each axis are shown (for visualization purposes, since otherwise the
points can overlap a lot).

29
```

## PDF Page 030

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Figure F.2. Samples of RandomNNFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.3. Samples of RandomTreeFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.4. Samples of RandomDiscretizationFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.5. Samples of RandomLinearFunction. We use inputs from [−3, 3]2 and one-dimensional output.

30
```

## PDF Page 031

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Figure F.6. Samples of RandomQuadraticFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.7. Samples of RandomGPFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.8. Samples of RandomEMAssignmentFunction. We use inputs from [−3, 3]2 and one-dimensional output.

Figure F.9. Samples of RandomProductFunction. We use inputs from [−3, 3]2 and one-dimensional output.

31
```

## PDF Page 032

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Figure F.10. Randomly sampled graphs. Graphs are not filtered (this would require knowing the assignment of columns to nodes).

32
```

## PDF Page 033

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Figure F.11. Samples of RandomPoints from the prior. We sample 300 three-dimensional points and encode the third dimension

through the color.

Figure F.12. Samples of RandomGaussianMatrix. We sample 30 × 30 matrices and show the absolute values of their entries. We

permute their indices by sorting the absolute values of the top left- and right-singular vectors of their absolute values, respectively.

33
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 033. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 034

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Figure F.13. Samples of RandomWeightsMatrix. We sample 30 × 30 matrices and show the absolute values of their entries. We permute

their indices by sorting the absolute values of the top left- and right-singular vectors of their absolute values, respectively.

Figure F.14. Samples of RandomSingularValuesMatrix. We sample 30 × 30 matrices and show the absolute values of their entries. We

permute their indices by sorting the absolute values of the top left- and right-singular vectors of their absolute values, respectively.

Figure F.15. Samples of RandomKernelMatrix. We sample 30 × 30 matrices and show the absolute values of their entries. We permute

their indices by sorting the absolute values of the top left- and right-singular vectors of their absolute values, respectively.

Figure F.16. Samples of RandomActivationMatrix. We sample 30 × 30 matrices and show the absolute values of their entries. We

permute their indices by sorting the absolute values of the top left- and right-singular vectors of their absolute values, respectively.

34
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 034. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 035

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

G. Path Smoothness for Gaussian Processes

In the following, we prove a result for the smoothness of functions sampled from Gaussian processes. We quantify the
smoothness in terms of which Sobolev spaces Hs(B) the functions f belong to, for some domain B ⊆Rd and smoothness
s ≥0. There are different ways to define Sobolev spaces, and we refer the curious reader to the literature, but essentially
functions in Hs(B) have an s-th derivative that is square-integrable. For non-integer s, the Sobolev-Slobodeckij norm treats
the fractional part s −⌊s⌋using a H¨older-like criterion on the ⌊s⌋-th derivative.

Notation. We write GP(0, k) for the distribution of Gaussian processes with mean zero and covariance kernel k. We
assume that such Gaussian processes are defined on a complete probability space. We say that two stochastic processes
(Xt)t∈T , (Yt)t∈T on the same probability space (Ω, F, P) are a modification (or version) of each other if P(Xt = Yt) = 1

�
ei⟨ω,x⟩g(ω) dω.

for all t. Moreover, for integrable g : Rd →R≥0, we denote its inverse Fourier transform as ˇg(x) =

In the following theorem, it might be possible to relax the criterion q > 2d to q > d by using other results from the literature.
However, in this case the result would no longer guarantee that the paths are continuous.

Theorem G.1 (Smoothness of GP sample paths). Let g : Rd →R≥0 be integrable and even such that there exist constants
c, C, r0 > 0 and q > 2d with

c∥ω∥−q ≤g(ω) ≤C∥ω∥−q
for all ω ∈Rd with ∥ω∥≥r0.
(G.1)

Then, k : Rd × Rd →R, k(x, x′) := ˇg(x −x′) is a kernel.

Let X ∼GP(0, k), let B ⊆Rd be an arbitrary ball, and set s∗:= (q −d)/2. Then,

• For every s < s∗, there exists a modification Y of X such that P(Y |B ∈Hs(B)) = 1.

• For every s ≥s∗and every modification Y of X, P(Y |B ∈Hs(B)) = 0.

Proof. Step 1: “Repair” the spectral density in the center. It follows from Lemma G.2 that k is a kernel. To apply the
remainder of Lemma G.2, we need a spectral density g∗satisfying

c∗(1 + ∥ω∥2)−q/2 ≤g∗(ω) ≤C∗(1 + ∥ω∥2)−q/2
(G.2)

for suitable constants c∗, C∗> 0 and all ω ∈Rd, not just those with large enough radius. Our function g may not satisfy
this since Eq. (G.1) only needs to hold for large enough ∥ω∥. Using the ball Br0 := {ω ∈Rd | ∥ω∥≤r0}, define

ghi := g · 1Rd\Br0
glo := g · 1Br0
g0(ω) := (1 + ∥ω∥2)−q/21Br0(ω)

Then, g = ghi + glo, and we can set g∗= ghi + g0. Since all of these functions are non-negative, integrable, and even, we
can also consider their associated kernels. If Xhi ∼GP(0, khi), Xlo ∼GP(0, klo), X0 ∼GP(0, k0) are independent, then
X := Xhi + Xlo ∼GP(0, k) and X∗:= Xhi + X0 ∼GP(0, k∗).

Step 2: Equivalence to repaired version. The inverse Fourier transforms ˇglo, ˇg0 are infinitely differentiable: for example,
since glo is supported on a ball of radius r0, we have

�
ei⟨x,ω⟩glo(ω) dω =

�
ωei⟨x,ω⟩glo(ω) dω ,

lo(x) = ∂

ˇg′

∂x

where the integration and differentiation can be exchanged because

�
∥ωei⟨x,ω⟩glo(ω)∥dω ≤r0

�

|glo(ω)| dω < ∞.

∥ω∥≤r0

Hence, the associated kernels klo, k0 are infinitely differentiable. For a given smoothness s ∈R, using Theorem 4.1 of
Da Costa et al. (2023) and choosing a suitable modification of Xlo, X0, we almost surely have Xlo|B, X0|B ∈Hs(B).
Hence, if there exists a modification ˜X of X with P( ˜X|B ∈Hs(B)) = p for some p ∈[0, 1], then ˜X∗:= ˜X −Xlo + X0

35
```

[EXTRACTION_LIMITATION: physical PDF page 035: 5 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 035. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 036

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

is a modification of X∗with P( ˜X∗|B ∈Hs(B)) = p. The same holds with switched roles of X and X∗. Hence, it suffices
to prove the desired smoothness results for X∗instead of X.

Step 3: Smoothness of sample paths for X∗. By Lemma G.2 and Eq. (G.2), the RKHS H∗of k∗is equivalent to the
Sobolev space Hq/2(Rd), and therefore H∗|B is equivalent to Hq/2(Rd)|B, which is equivalent to Hq/2(B). Hence, the
inclusion operator I : H∗|B →Hq/2(B) is bounded and so is its inverse. For Hilbert spaces A ⊆B, Steinwart (2024)
defines in Definition 1.1 that A ≪B if the associated inclusion operator from A →B is Hilbert-Schmidt. From Lemma
6.9 of Steinwart (2024), if s > d/2, then Hq/2(B) ≪Hs(B) if and only if s < (q −d)/2 = s∗. By Theorem 15 of Bell
(2016), since I, I−1 are bounded, we obtain H∗|B ≪Hs(B) if and only if s < (q −d)/2. By Theorem 1.2 in Steinwart
(2024) (which is a reformulation of a result of Luki´c & Beder 2001), the smoothness criterion for X∗is equivalent to
H∗|B ≪Hs(B), which completes the proof for the cases s > d/2. But since the spaces for s ≤d/2 are supersets of those
for s > d/2, the statement extends to them as well.

Lemma G.2 (Fourier characterization of Sobolev kernels). Let g : Rd →R≥0 be even and integrable. Then, k : Rd ×Rd →
R, k(x, y) = ˇg(x −y) ∈R is a kernel. Moreover, if there exist constants C > 0 and s > d/2 with

C−1(1 + ∥ω∥2)−s ≤g(ω) ≤C(1 + ∥ω∥2)−s
(G.3)

for all ω ∈Rd, then the reproducing kernel Hilbert space (RKHS) Hk associated with k is equivalent to the Sobolev space
Hs(Rd), meaning that they are equal as sets and their norms are equivalent.

Proof. Step 1: Constructing the RKHS via a feature space. Define g0 : Rd →R≥0, ω �→(1 + ∥ω∥2)−s and g1 := g.
Since s > d/2, g0 is integrable, and g1 is integrable by assumption. We will define feature maps into H := L2(Rd, C), the
Hilbert space of complex-valued square-integrable functions on Rd. For i ∈{0, 1}, define

ϕi : Rd →L2(Rd, C),
ϕi(x)(ω) := e−i⟨x,ω⟩�

gi(ω) ,

which is valid since g ∈L1 implies √g ∈L2. This feature map is associated with the kernel

�
ϕi(x)(ω)ϕi(y)(ω) dω =

�
ei⟨x−y,ω⟩gi(ω) dω = ˇgi(x −y) ,
(G.4)

ki(x, y) = ⟨ϕi(x), ϕi(y)⟩H =

which is real-valued since gi is even. Especially, k = k1 is a real-valued kernel. Now, by Theorem 4.21 in Steinwart &
Christmann (2008), the associated RKHS is

Hi := Hgi = {x �→⟨h, ϕi(x)⟩H | h ∈H}

with norm

∥f∥Hi = inf{∥h∥H | h ∈H, f = ⟨h, ϕi(·)⟩H} .

Step 2: Equivalence of the RKHSs. Now, by Eq. (G.3), we have C−1g0 ≤g1 ≤Cg0. If f ∈H0, then there exists h ∈H
with f = ⟨h, ϕ0(·)⟩H, and therefore f = ⟨h

�
g0/g1, ϕ1(·)⟩H ∈H1, since ∥h

�
g0/g1∥H ≤

√

C∥h∥H. Together with the
norm characterization above it therefore follows that H0 ⊆H1 with ∥f∥H1 ≤

√

C∥f∥H0. By switching the roles of g0 and
g1, we therefore conclude that H0 and H1 are equivalent.

�
ei⟨x−y,ω⟩(1 + ∥ω∥2)−s dω, which is up to a
constant factor exactly the kernel of (an equivalent version of) the Sobolev space Hs(Rd) (see e.g. De Vito et al., 2021,
section 7.1). By step 2, this means that the RKHS of g is equivalent to Hs(Rd).

Step 3: H0 is the desired Sobolev space. Eq. (G.4) yields k0(x, y) =

36
```

[EXTRACTION_LIMITATION: physical PDF page 036: 8 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 036. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 037

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

H. Inference Optimization for TabICLv2

H.1. Efficient attention computation via selective query-key-value projections

We implement two attention optimizations that reduce redundant computation by selectively computing query, key, and
value projections based on the specific attention patterns required in each stage of TabICLv2.

Row-wise inter-feature interaction.
During the row-wise interaction, we prepend c learnable [CLS] tokens (we use c = 4
as TabICL) to the feature embeddings and use only their final outputs, which are concatenated into a single vector as the row
representation for the subsequent in-context learning. Since only the [CLS] token outputs are required, we optimize the final
block of TFrow by restricting the query computation to these c positions while allowing them to attend to the full sequence
([CLS] tokens and all features) as keys and values. Concretely, given a sequence of length c + m, the final block computes
attention outputs only for the first c query positions:

Attention(Q1:c, K1:c+m, V1:c+m)

where Q1:c ∈Rc×d represents queries from [CLS] tokens only, while K, V ∈R(c+m)×d span the full sequence. This
reduces the query projection cost from O((c + m) · d2) to O(c · d2) and the attention computation from O((c + m)2 · d) to
O(c · (c + m) · d) in the final block.

Dataset-wise in-context learning.
During the final in-context learning, test samples learn from training samples via
cross-attention, where test queries attend only to training keys and values. Since test samples never serve as context for
other samples, computing their key and value projections is unnecessary. We therefore compute key and value projections
only for the ntrain training samples, while computing queries for all ntrain + ntest samples:

Attention(Q1:ntrain+ntest, K1:ntrain, V1:ntrain)

This reduces the key and value projection costs from O((ntrain + ntest) · d2) to O(ntrain · d2) each.

Layer normalization reuse.
We adopted the pre-norm setting in the transformer block. To avoid redundant computation,
we first apply layer normalization to the full input sequence, then perform slicing to extract the required subset for query,
key, or value computation. This ensures that normalization statistics are computed once over the complete sequence, and the
sliced representations remain properly normalized without requiring separate normalization passes for different subsets.

H.2. Offloading technique

Batch size estimation.
To dynamically adjust the batch size of the three transformers based on available memory and
avoid out-of-memory errors, following TabICL, TabICLv2 employs polynomial regression to estimate the inference peak
GPU memory consumption:

MEM = α1 × batch size + α2 × seq len + α3 × batch size × seq len + α4

Compared to TabICL, we introduce query-aware scalable softmax in TFcol and TFicl, which requires re-evaluating the
memory coefficients for these components. The updated coefficients are as follows (TFrow remains unchanged from TabICL):

MEMcol = 0.146 × batch size + 1.94 × 10−5 × seq len + 0.00488 × batch size × seq len + 142.91

MEMrow = −2.07 × 10−5 × batch size + 2.27 × 10−4 × seq len + 0.00537 × batch size × seq len + 138.54

MEMicl = −0.04 × batch size + 5.43 × 10−7 × seq len + 0.0195 × batch size × seq len + 142.84

where the estimated memory is measured in megabytes (MB).

TabICLv2 demonstrates substantially improved capability for handling large tables compared to TabICL. To provide an
affordable setup for processing tables with millions of samples, we implement a hierarchical offloading strategy that extends
beyond the CPU offloading of TabICL to include disk-based offloading.

37
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 037. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 038

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Memory bottleneck analysis.
Given an input X ∈Rb×n×m, where b, n, and m represent the number of datasets, the
number of samples, and the number of features respectively, X is first reshaped to R(b×m)×n and processed by TFcol to
produce feature embeddings E ∈R(b×m)×n×d. The memory bottleneck lies in storing this intermediate tensor E. For a
table with one million samples and 500 features, E requires approximately 250 GB of memory (with d = 128 and float32
precision). TabICL addresses this by offloading E to CPU memory during column-wise embedding. However, 250 GB
of CPU memory remains prohibitive for many users. We therefore implement disk offloading to further alleviate memory
constraints.

Disk offloading via memory-mapped files.
Our disk offloading implementation leverages memory-mapped files
(memmap) through NumPy, which allows the operating system to handle paging between disk and memory transpar-
ently. The key components are:

1. Pre-allocation: Before processing begins, we pre-allocate a memory-mapped file on disk with the exact size required
for the output tensor. This reserves contiguous disk space and avoids fragmentation during incremental writes.

2. Incremental writing: During column-wise embedding, each batch’s output is written directly to the memory-mapped
file at the corresponding indices. This streaming approach ensures that GPU memory only holds the current batch,
while completed results are persisted to disk.

3. Periodic flushing: To balance I/O efficiency with memory usage, we periodically flush the memory-mapped file to
disk after accumulating a configurable amount of data (default is 8 GB). This prevents the operating system’s page
cache from consuming excessive memory.

4. Automatic cleanup: We register a weak reference finalizer for each memory-mapped file, ensuring automatic deletion
when the associated tensor is garbage collected.

Asynchronous data transfer.
To overlap GPU computation with data movement, we employ a dedicated CUDA stream
for device-to-host (D2H) transfers. The workflow operates as follows: (1) GPU tensor is asynchronously copied to a pinned
CPU buffer on the copy stream; (2) a CUDA event is recorded to track completion; (3) upon event completion, data is
written to the final target (CPU tensor or disk); (4) the pinned buffer is returned to a buffer pool for reuse. This pipelining
hides transfer latency and improves throughput. We maintain a configurable maximum number of pending asynchronous
copies (default is 4) before blocking, balancing memory usage against throughput.

Automatic mode selection.
We provide an inference manager that supports four offloading modes: GPU (keep everything
on GPU), CPU (offload to CPU memory), DISK (offload to memory-mapped files), and AUTO (automatically choose based
on available resources). In AUTO mode, the manager estimates the output tensor size and compares it against available GPU
memory, CPU memory, and disk space with configurable safety factors to select the most appropriate storage backend.

Figures H.1 and H.2 illustrate the resource utilization profiles for CPU and disk offloading respectively, processing a table
with 1 million samples and 500 features (80% training, 20% test) on an H100 GPU with FlashAttention-3 and automatic
mixed precision enabled. CPU offloading achieves faster execution (115s vs. 450s) but requires 250 GB of RAM. Disk
offloading trades speed for accessibility, requiring only 24 GB of CPU memory and 50 GB of GPU memory while using
250 GB of disk space.

38
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 038. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 039

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

50
CPU Memory (GB)

250

GPU Memory (GB)

200

40

150

30

20

100

50

10

0

100
GPU Utilization (%)

50

0

0
20
40
60
80
100
Time (s)

Figure H.1. CPU offloading for a table with 1M samples and 500 features. The intermediate feature embeddings tensor E requires

approximately 250 GB of storage. During column-wise embedding (0–35s), E is progressively offloaded to CPU memory, causing CPU
memory usage to increase linearly. During row-wise interaction (35–70s), batches are loaded from CPU to GPU for computation, resulting
in fluctuating GPU utilization due to CPU-GPU communication overhead. The forward pass completes in 115 seconds with peak GPU
memory of 50 GB. However, the 250 GB CPU memory requirement remains prohibitive for most systems.

40
CPU Memory (GB)

22

GPU Memory (GB)

30

20

20

18

10

16

0

200
Disk Usage (GB)

100

0

100
GPU Utilization (%)

50

0

0
100
200
300
400
Time (s)

Figure H.2. Disk offloading for a table with 1M samples and 500 features. We first pre-allocate a 250 GB memory-mapped file on

disk. During column-wise embedding (0–280s), feature embeddings are streamed directly to disk. The periodic drops in GPU utilization
correspond to synchronization points where the asynchronous copy manager drains pending transfers and flushes data to disk. During
row-wise interaction (280–350s), data is loaded from disk in batches. The total forward pass takes 450 seconds—approximately 4×
slower than CPU offloading due to disk I/O latency, but with dramatically reduced memory requirements (CPU memory under 24 GB and
GPU memory under 50 GB) that make million-scale inference accessible on commodity hardware.

39
```

## PDF Page 040

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

I. Quantile Distribution

I.1. Problem setup

For regression tasks, given an input feature vector x, TabICLv2 predicts a set of conditional quantiles:

ˆQ(α|x)
for α ∈{α1, α2, . . . , αK}

where αk represents probability levels. In this work, we set K = 999 and choose uniformly spaced probability levels
between αL = 0.001 and αR = 0.999, that is, α = {0.001, 0.002, . . . , 0.999}. However, these raw predicted quantiles
present several challenges (Chernozhukov et al., 2010; Bondell et al., 2010):

1. Quantile crossing: TabICLv2 may predict non-monotonic quantiles, i.e., ˆQ(αi) > ˆQ(αj) for αi < αj, which violates
the fundamental property of quantile functions.

2. Incomplete support: Predictions are only available for α ∈[αL, αR], leaving the extreme tails undefined.

3. Lack of analytical functions: Raw quantiles do not directly provide probability density function (PDF), cumulative
distribution function (CDF), or analytical moments required by many downstream applications.

Therefore, we propose an approach to construct a probabilistic distribution from predicted quantiles, addressing these
challenges by:

1. Monotonicity enforcement: Correcting quantile crossing and enforcing monotonic quantiles for a valid quantile
function.

2. Tail extrapolation: Extending the distribution beyond [αL, αR] using parametric exponential tail models with data-
inferred parameters.

3. Analytical statistics: Providing closed-form expressions for PDF, CDF, and analytical moments.

I.2. Quantile function

The complete quantile function is defined over three regions:





Qleft(α)
if α < αL (left tail)
Qspline(α)
if αL ≤α ≤αR (interior)
Qright(α)
if α > αR (right tail)

Q(α) =




In the interior region [αL, αR], the quantile function is modeled as a piecewise linear spline connecting the predicted quantile
knots. For α ∈[αi, αi+1] where i ∈{1, 2, . . . , K −1}:

Qspline(α) = qi + qi+1 −qi

(α −αi) = qi + mi(α −αi)

αi+1 −αi

where the slope of segment i is:

mi = qi+1 −qi

= ∆qi

αi+1 −αi

∆αi

The slopes mi must be non-negative for a valid quantile function, which is ensured by the monotonicity correction described
later. To extrapolate the distribution beyond the observed quantile range [αL, αR], we employ parametric exponential tail
models suitable for sub-exponential distributions (e.g., Gaussian) (Beirlant et al., 2004).

For the left tail (α < αL):

Qleft(α) = βL ln(α) + cL

where βL > 0 is the scale parameter and cL is the intercept determined by continuity at the boundary.

40
```

[EXTRACTION_LIMITATION: physical PDF page 040: 0 replacement/control and 5 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 040. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 041

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Requiring Qleft(αL) = qL gives:

cL = qL −βL ln(αL)

Thus, the complete left tail formula is:

�α
αL

�

Qleft(α) = qL + βL ln

For the right tail (α > αR):

Qright(α) = −βR ln(1 −α) + cR

where βR > 0 is the scale parameter.

Requiring Qright(αR) = qR gives:

cR = qR + βR ln(1 −αR)

Thus, the complete right tail formula is:

�1 −α
1 −αR

�

Qright(α) = qR −βR ln

The derivative dQ/dα is crucial for PDF computation:










dα
= βL

dQleft

α ,
0 < α < αL

dα
= qi+1 −qi

dQ

dQspline

,
α ∈[αi, αi+1)

dα (α) =









αi+1 −αi

dα
=
βR
1 −α,
αR < α < 1

dQright

I.3. Quantile crossing correction

A quantile crossing violation occurs when for some i < j:

ˆQ(αi) > ˆQ(αj)
despite αi < αj

This violates the fundamental monotonicity requirement of quantile functions. We provide three ways to handle this issue:

(1) No correction.
The simplest approach is to ignore crossing violations. This may be acceptable when crossings are rare.
However, this can lead to invalid probability densities in regions where crossings occur.

(2) Sorting.
A straightforward correction is to sort the predicted quantiles:

qsorted = sort(ˆq1, ˆq2, . . . , ˆqK)

This guarantees monotonicity with O(K log K) complexity. However, sorting may destroy the correspondence between
quantile values and their original probability levels, which can distort the distribution shape.

(3) Isotonic regression.
The optimal correction in the L2 sense is given by isotonic regression (Barlow & Brunk, 1972),
which solves:

K
�

q∗=
arg min
q:q1≤q2≤···≤qK

wk(ˆqk −qk)2

k=1

where wk > 0 are optional weights (by default, wk = 1). This problem admits a unique solution that can be computed in
O(K) time via the Pool Adjacent Violators Algorithm (PAVA) (Best & Chakravarti, 1990). PAVA iteratively merges adjacent
blocks that violate monotonicity and replaces each merged block with its weighted average. Despite its linear per-sample
complexity, PAVA is inherently a 1D, data-dependent procedure in which the sequence of merges depends on local violations
and therefore introduces sequential dependencies along the quantile index. As a result, it is not straightforward to implement

41
```

[EXTRACTION_LIMITATION: physical PDF page 041: 5 replacement/control and 15 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 041. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 042

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

101

Sort-CPU
Sort-GPU
PAVA-Scipy
PAVA-Numba

Execution Time (s)

100

10−1

10−2

10−3

10−4

100
101
102
103
104
105
106

Batch size

Figure I.1. Execution time comparison of different monotonicity enforcement methods across batch sizes (K = 999 quantiles per sample).

Sort-GPU (torch.sort on CUDA) achieves the best performance. Numba (our parallel PAVA implementation) and Sort-CPU show
competitive scaling on CPU. Scipy (scipy.optimize.isotonic regression) processes samples sequentially, becoming slower
than Numba at large batch sizes.

PAVA as a single fully vectorized operation, which limits its practical throughput because we often need to process large
batches of predictions (e.g., the entire test set).

We leverage the just-in-time compilation of Numba (Lam et al., 2015) to optimize the PAVA implementation, achieving ef-
fective CPU parallelism. As shown in Figure I.1, the Numba-based PAVA implementation achieves competitive performance
with torch.sort on CPU for large batch sizes, while being faster than the PAVA implementation of Scipy (Virtanen
et al., 2020).

However, the Numba-based implementation cannot compete with torch.sort on GPU, which relies on highly optimized
parallel sorting primitives implemented in dedicated CUDA kernels. Given this performance gap and the empirical
observation that quantile crossing is rare in the predictions of TabICLv2, we use sorting by default for monotonicity
enforcement.

I.4. Tail parameter estimation

The exponential tail scale parameters βL and βR are estimated from the boundary quantiles using log-space linear regression.
For the left tail, the model is Q(α) = βL ln(α) + cL. Given Ktail quantiles in the left tail region (default is 20), we estimate
βL using ordinary least squares:

����
α∈{α1,...,αKtail}

ˆβL = Cov(Q, ln α)

Var(ln α)

Specifically:

�Ktail
k=1(qk −¯q)(ln αk −ln α)

ˆβL =

�Ktail
k=1(ln αk −ln α)2

For the right tail, the model is Q(α) = −βR ln(1 −α) + cR. The estimation is analogous:

����
α∈{αK−Ktail+1,...,αK}

ˆβR = −Cov(Q, ln(1 −α))

Var(ln(1 −α))

The estimated parameters are clamped to ensure numerical stability: β ∈[βmin, βmax] = [0.01, 100].

I.5. Cumulative distribution function (CDF)

The CDF F(z) = P(Z ≤z) is the inverse of the quantile function: F(z) = Q−1(z).

Spline region (z ∈[qi, qi+1)):

Fspline(z) = αi +
z −qi
qi+1 −qi

(αi+1 −αi)

42
```

[EXTRACTION_LIMITATION: physical PDF page 042: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 042: 10 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 042. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 043

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Left tail (z < qL): From z = qL + βL ln(α/αL), we solve for α:

�z −qL
βL

�

Fleft(z) = αL exp

Right tail (z > qR):

�
−z −qR

�

Fright(z) = 1 −(1 −αR) exp

βR

I.6. Probability density function (PDF)

The PDF is related to the quantile function derivative by the inverse function theorem:

f(z) =
1
Q′(F(z)) =
1

��
α=F (z)

dQ

dα

The PDF computation procedure is:

1. Compute α = F(z) using the appropriate CDF formula

2. Compute dQ
dα at α using the appropriate derivative formula

3. Return f(z) =
�
dQ

�−1

dα

Spline region (z ∈[qi, qi+1)):

fspline(z) = 1

= αi+1 −αi

mi

qi+1 −qi

Left tail (z < qL):

�z −qL
βL

�

fleft(z) = F(z)

= αL

exp

βL

βL

Right tail (z > qR):

�
−z −qR

�

fright(z) = 1 −F(z)

= 1 −αR

exp

βR

βR

βR

The log probability density is computed directly to avoid numerical issues with very small densities:

�
dQ

�

����
α=F (z)

ln f(z) = −ln

dα

I.7. Continuous ranked probability score (CRPS)

The CRPS for a distribution with CDF F and observation z is:

�∞

(F(y) −1y≥z)2 dy

CRPS(F, z) =

−∞

where 1y≥z is the indicator function. This can be equivalently expressed in quantile space:

�1

CRPS(F, z) =

0
2ρα(z −Q(α))dα

where ρα(u) = u(α −1u<0) is the pinball loss. The CRPS decomposes as:

�F (z)

0
2α(z −Q(α))dα +
�1

CRPS(F, z) =

2(1 −α)(Q(α) −z)dα

F (z)

We compute CRPS analytically by integrating over each region.

43
```

[EXTRACTION_LIMITATION: physical PDF page 043: 22 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 043. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 044

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

I.7.1. CRPS CONTRIBUTION FROM SPLINE REGION

For segment i with α ∈[αi, αi+1] and Q(α) = qi + mi(α −αi), we let r = min(max(F(z), αi), αi+1) be the clamped
CDF value. The contribution to CRPS from segment i is:

CRPSi = I(i)

1
+ I(i)

2

where:

�r3

�

3 −αir2

2
+ α3

I(i)

1
= (z −qi)(r2 −α2

i ) −2mi

i
6

�αi+1

I(i)

2
= 2

(1 −α)(Q(α) −z) dα

r

For the first integral (α ≤F(z)):

�r

I(i)

1
=

2α(z −Q(α)) dα

αi

�r

2α(z −qi −mi(α −αi)) dα

=

αi

�r

�r

= 2(z −qi)

α dα −2mi

α(α −αi) dα

αi

αi

Computing each integral:

�r

α dα = r2 −α2

i
2
�r

αi

�r

(α2 −αiα) dα = r3 −α3

r2 −α2

α(α −αi) dα =

i
3
−αi

i
2

αi

αi

Substituting yields the formula for I(i)

1 . The second integral I(i)
2
is computed analogously.

The total spline CRPS is:

K−1
�

CRPSspline =

CRPSi

i=1

I.7.2. CRPS CONTRIBUTION FROM EXPONENTIAL LEFT TAIL

For the left exponential tail with Q(α) = qL + βL ln(α/αL), let ˜α = min(F(z), αL) be the clamped CDF value and
bL = qL −βL ln αL. We have:

�
−ln αL + 1

�
+ Tleft

CRPSleft = (z −bL)(α2

L −2αL + 2˜α) + α2

LβL

2

where:

�
2αLβL(ln αL −1) + 2˜α(−z + bL + βL)
if z < qL
0
otherwise

Tleft =

I.7.3. CRPS CONTRIBUTION FROM EXPONENTIAL RIGHT TAIL

For the right exponential tail with Q(α) = qR −βR ln((1 −α)/(1 −αR)), let ˜α = max(F(z), αR) be the clamped CDF
value. We have:

�
−(1 + αR)2

�
+ Tright

CRPSright = (z −bR)(−1 −α2

R + 2˜α) + aR

2
+ (α2

R −1) ln(1 −αR) + 2˜α

where aR = −βR, bR = qR + βR ln(1 −αR), and:

�
2(1 −˜α)(z −bR)
if z > qR
2aR(1 −αR) ln(1 −αR)
otherwise

Tright =

44
```

[EXTRACTION_LIMITATION: physical PDF page 044: 17 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 044. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 045

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

I.8. Moment calculations

I.8.1. MEAN

The mean of a distribution can be computed as:

�1

E[Z] =

0
Q(α)dα

Spline contribution:
�αR

K−1
�

(qi + qi+1)∆αi

Qspline(α)dα =

2

αL

i=1

Left tail contribution:

�αL

�αL

0
Qleft(α) dα =

0
(qL + βL ln(α/αL)) dα

�αL

= qLαL + βL

0
ln(α/αL) dα

= qLαL + βL [α ln(α/αL) −α]αL

0
= qLαL −βLαL = αL(qL −βL)

Right tail contribution:

�1

�1

Qright(α) dα =

(qR −βR ln((1 −α)/(1 −αR))) dα

αR

αR

= (1 −αR)(qR + βR)

Total mean:

K−1
�

(qi + qi+1)∆αi

E[Z] = αL(qL −βL) +

2
+ (1 −αR)(qR + βR)

i=1

I.8.2. VARIANCE

The variance is computed as:

Var[Z] = E[Z2] −(E[Z])2

where:

�1

E[Z2] =

0
Q(α)2dα

Spline contribution: For a linear segment:

�αi+1

�αi+1

Q(α)2 dα =

(qi + mi(α −αi))2 dα

αi

αi

= ∆αi

3 (q2
i + qiqi+1 + q2

i+1)

Thus:

K−1
�

∆αi(q2

i + qiqi+1 + q2

i+1)
3

E[Z2]spline =

i=1

Left tail contribution:

E[Z2]left = αL(q2

L −2βLqL + 2β2

L)

Right tail contribution:

E[Z2]right = (1 −αR)(q2

R + 2βRqR + 2β2

R)

45
```

[EXTRACTION_LIMITATION: physical PDF page 045: 13 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 045. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 046

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

I.9. Empirical validation on synthetic regression tasks

To validate that QuantileDistribution correctly constructs probability distributions from the predicted quantiles
of TabICLv2, we design four synthetic regression datasets with known ground-truth distributions. This allows direct
comparison between predicted and true distributional quantities, PDF, and CDF.

I.9.1. SYNTHETIC REGRESSION DATASETS

Dataset 1: Quadratic with homoscedastic gaussian noise.
This serves as a simple baseline with constant variance:

y = 0.15x2 −0.5 + ϵ,
ϵ ∼N(0, 0.252)
(I.1)

The true conditional distribution is p(y|x) = N(0.15x2 −0.5, 0.252). The predictive distribution should exhibit uniform
spread across all x values, with symmetric Gaussian PDFs centered on the quadratic mean function.

Dataset 2: Sinusoidal with heteroscedastic noise.
This dataset tests the ability of TabICLv2 to capture input-dependent
uncertainty:

y = sin(2x) + 0.2x + ϵ,
ϵ ∼N(0, σ(x)2),
σ(x) = 0.12 + 0.1|x|
(I.2)

The true conditional distribution is p(y|x) = N(sin(2x) + 0.2x, σ(x)2). The noise variance increases with |x|, requiring
the model to predict wider quantile intervals at the boundaries than at the center.

Dataset 3: Step function with noise.
This dataset tests behavior at discontinuities:

�
−1 + ϵ
if x < 0
+1 + ϵ
if x ≥0 ,
ϵ ∼N(0, 0.32)
(I.3)

y =

The true conditional distribution is p(y|x) = N(sign(x), 0.32). At x = 0, the model must handle the abrupt transition
between two distinct modes.

Dataset 4: Linear with heavy-tailed noise.
This dataset introduces heavy-tailed behavior via a Gaussian mixture to test
tail extrapolation:

y = 0.3x + ϵ,
ϵ ∼(1 −w)N(0, σ2

1) + wN(0, σ2
2)
(I.4)

where w = 0.1 (10% outlier weight), σ1 = 0.2 (inlier scale), and σ2 = 0.8 (outlier scale). The true conditional distribution
is a Gaussian mixture p(y|x) = 0.9 · N(0.3x, 0.22) + 0.1 · N(0.3x, 0.82). This creates heavier tails than a pure Gaussian,
testing whether the exponential tail model adequately captures extreme quantiles.

I.9.2. VISUALIZATION AND ANALYSIS

Figure I.2 presents a comprehensive 6-row × 4-column visualization comparing predicted distributions (solid lines) against
ground-truth distributions (dashed lines). Each column corresponds to one dataset:

1. Row 1 (quantile lines): Training data overlaid with predicted quantile curves. The median tracks the distribution
center, while extreme quantiles delineate tail behavior. For the heteroscedastic dataset (column 2), the quantile band
visibly widens toward the boundaries |x| = 3, correctly capturing input-dependent variance.

2. Row 2 (quantile functions): The quantile function for three representative inputs x ∈{−2, 0, 2}. Predicted curves
(solid) closely match the true quantile functions (dashed) across all datasets. The crossing correction is evident, and the
exponential tail extrapolation smoothly extends the curves beyond [αL, αR] = [0.001, 0.999].

3. Row 3 (PDF): Predicted PDFs (solid) align well with true PDFs (dashed), capturing both the location and spread of the
conditional distributions. The heteroscedastic dataset shows narrower peaks at x = 0 and broader peaks at x = ±2,
matching the ground truth.

4. Row 4 (CDF): The smooth S-curves of predicted CDFs (solid) closely follow the true CDFs (dashed).

46
```

[EXTRACTION_LIMITATION: physical PDF page 046: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 046. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 047

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5. Row 5 (Density heatmaps): A 2D visualization of the conditional density f(y|x) across the input domain (log scale).
The heteroscedastic dataset shows a funnel-shaped density widening with |x|, while the step function exhibits two
distinct horizontal bands separated at x = 0.

6. Row 6 (resampled data): Synthetic samples drawn from the learned distribution via inverse transform sampling
(y = Q(U) where U ∼Uniform(0, 1)). The resampled points (blue) closely match the original training data (gray).

47
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 047. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 048

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Quadratic + Gaussian

Sinusoidal + Heteroscedastic

Step Function

Linear + Heavy-tailed

4

4

4

4

Training data
α = 0.0001
α = 0.001
α = 0.5
α = 0.999
α = 0.9999

2

2

2

2

y

0

y

0

y

0

y

0

−2

−2

−2

−2

−4

−4

−4

−4

−2
0
2
x

−2
0
2
x

−2
0
2
x

−2
0
2
x

4

4

4

4

x=-2 (true)

x=0 (true)

x=2 (true)

x=-2 (pred)

x=0 (pred)

x=2 (pred)

2

2

2

2

Q(α)

Q(α)

Q(α)

Q(α)

0

0

0

0

−2

−2

−2

−2

−4

−4

−4

−4

0.00
0.25
0.50
0.75
1.00
α

0.00
0.25
0.50
0.75
1.00
α

0.00
0.25
0.50
0.75
1.00
α

0.00
0.25
0.50
0.75
1.00
α

2.0

2.0

4

x=-2 (true)

x=0 (true)

x=2 (true)

3

x=-2 (pred)

x=0 (pred)

x=2 (pred)

1.5

1.5

3

PDF

PDF

2

PDF

PDF

1.0

1.0

2

0.5

1

0.5

1

0.0

0

0.0

0

−4
−2
0
2
4
y

−4
−2
0
2
4
y

−4
−2
0
2
4
y

−4
−2
0
2
4
y

1.0

1.0

1.0

1.0

x=-2 (true)

x=0 (true)

x=2 (true)

0.8

0.8

x=-2 (pred)

x=0 (pred)

0.8

x=2 (pred)

0.8

0.6

0.6

0.6

0.6

CDF

CDF

CDF

CDF

0.4

0.4

0.4

0.4

0.2

0.2

0.2

0.2

0.0

0.0

0.0

0.0

−4
−2
0
2
4
y

−4
−2
0
2
4
y

−4
−2
0
2
4
y

−4
−2
0
2
4
y

Density Map

Density Map

Density Map

Density Map

4

4

4

4

10−2
10−1
100
Density

10−2
10−1
100
Density

10−2
10−1
100
Density

10−2
10−1
100
Density

2

2

2

2

y

0

y

0

y

0

y

0

−2

−2

−2

−2

−4

−4

−4

−4

−2
0
2
x

−2
0
2
x

−2
0
2
x

−2
0
2
x

Resampled Data

Resampled Data

Resampled Data

Resampled Data

4

4

4

4

Original
Resampled

Original
Resampled

Original
Resampled

Original
Resampled

2

2

2

2

y

0

y

0

y

0

y

0

−2

−2

−2

−2

−4

−4

−4

−4

−2
0
2
x

−2
0
2
x

−2
0
2
x

−2
0
2
x

Figure I.2. Validation of QuantileDistribution on four synthetic regression tasks with known ground-truth distributions.

48
```

[EXTRACTION_LIMITATION: physical PDF page 048: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 048. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 049

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

J. Detailed Results on the TabArena Benchmark

J.1. Aggregation metrics

TabArena (Erickson et al., 2025) evaluates models using task-specific error metrics and aggregates results across datasets
using several complementary metrics. We briefly summarize these metrics below.

Per-dataset error metrics.
For each dataset i, TabArena computes an error metric erri by averaging over all outer
cross-validation folds:

• Binary classification: 1 −ROC AUC
• Multiclass classification: Log-Loss
• Regression: RMSE

Elo rating.
Elo is a pairwise comparison-based rating system where each model’s rating predicts its expected win
probability against others. A 400-point Elo gap corresponds to a 10:1 (91%) expected win rate. For two models A and B
with ratings RA and RB, the expected win probability of A is:

E[A wins] =
1
1 + 10(RB−RA)/400

Elo is based solely on wins, ties, or losses and ignores the magnitude of performance differences. This ensures each dataset
contributes equally to the final ranking, avoiding bias toward certain domains or dataset properties. TabArena calibrates
1000 Elo to the performance of default RandomForest and uses 200 rounds of bootstrapping for 95% confidence intervals.

Improvability.
Improvability measures the relative error gap between a method and the best-performing method on each
dataset, then averages across datasets. For a model m on dataset i:

Improvabilityi(m) = erri(m) −err∗

i
erri(m)
× 100%

where err∗

i = minm′ erri(m′) is the error of the best method on dataset i. Improvability is always between 0% (optimal)
and 100%. Unlike Elo, improvability is sensitive to the magnitude of performance differences, making it more informative
for practitioners who care about how much a method lags behind the best.

Average rank.
For each dataset, models are ranked by their error (rank 1 is best). The average rank is simply the mean
rank across all datasets:

�

AvgRank(m) =
1
|D|

ranki(m)

i∈D

Lower average rank indicates better overall performance.

Discussion.
Each aggregation metric has its own strengths and limitations. Elo treats all datasets equally regardless of
performance gaps, improvability captures the magnitude of differences, and rank-based metrics are robust to outliers. We
primarily report improvability in the main paper for its interpretability, but provide Elo and rankings in this appendix for
completeness. Across all metrics, TabICLv2 consistently achieves state-of-the-art performance.

J.2. Results on all datasets

Figures in the section present the complete results on all 51 TabArena datasets.

Ranking and Elo.
TabICLv2 (default) achieves an average rank of 4.82, outperforming AutoGluon 1.4 (extreme, 4h) at
5.24 and RealTabPFN-2.5 (T+E) at 5.88. Here, AutoGluon 1.4 (extreme, 4h) refers to AutoGluon 1.4 (Erickson et al., 2020)
with the extreme quality preset and a 4-hour training budget, which ensembles multiple model families with extensive
hyperparameter tuning. Despite a single forward-pass without any tuning, TabICLv2 achieves better performance than this
heavily optimized ensemble system.

49
```

[EXTRACTION_LIMITATION: physical PDF page 049: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 049. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 050

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Pairwise win rates.
The more recent AutoGluon 1.5 (extreme, 4h), which includes more recent models like TabDPT,
achieves a better average rank than TabICLv2 (3.88 vs. 4.82). However, the pairwise win rate matrix (Figure J.2) reveals a
more nuanced picture: TabICLv2 achieves a 57% win rate against AutoGluon 1.5 and a 59% win rate against RealTabPFN-2.5
(T+E). This indicates that TabICLv2 wins on the majority of datasets in head-to-head comparisons.

The discrepancy between win rate and average rank arises from how these metrics handle the magnitude of performance
differences. Win rate only counts wins and losses, treating all victories equally. In contrast, average rank penalizes methods
that perform poorly on certain datasets, even if they win on most others. This suggests that while TabICLv2 wins more
often, AutoGluon 1.5 may achieve more consistent rankings across datasets, avoiding the occasional poor performance that
can inflate average rank. This suggests that TabICLv2 may struggle on specific datasets that fall outside its pretraining
distribution.

Pareto efficiency.
As shown in Figures J.3 and J.4, TabICLv2 dominates the Pareto front of both improvability vs.
runtime and Elo vs. runtime among all tabular foundation models. TabICLv2 achieves the best trade-off between predictive
performance and computational cost, being both faster and more accurate than competing TFMs including RealTabPFN-2.5,
TabPFN-2.5, TabICL, LimiX, and Mitra.

5.0
7.5
10.0
12.5
15.0
17.5
20.0

KNN (T+E) [21.57]
Linear (T+E) [21.49]
RandomForest (T+E) [18.14]

[3.88] AutoGluon 1.5 (extreme, 4h)
[4.82] TabICLv2 (default)
[5.24] AutoGluon 1.4 (extreme, 4h)
[5.88] RealTabPFN-2.5 (T+E)
[9.04] RealMLP (T+E)
[9.20] AutoGluon 1.4 (best, 4h)
[9.82] TabDPT (T+E)
[10.24] LimiX (default)
[11.27] TabM (T+E)
[11.84] LightGBM (T+E)
[12.27] CatBoost (T+E)
[12.30] TabPFNv2 (T+E)

FastaiMLP (T+E) [17.51]

ExtraTrees (T+E) [17.29]

EBM (T+E) [15.94]
TorchMLP (T+E) [15.80]

xRFM (T+E) [14.18]
XGBoost (T+E) [13.49]
TabICL (default) [13.20]
ModernNCA (T+E) [12.84]

Mitra (default) [12.74]

Figure J.1. Critical difference diagram on the TabArena benchmark.

50
```

## PDF Page 051

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Model B: Loser

AutoGluon 1.5 (extreme, 4h)

AutoGluon 1.4 (extreme, 4h)

AutoGluon 1.4 (best, 4h)

RealTabPFN-2.5 (T+E)

RandomForest (T+E)

TabICLv2 (default)

ModernNCA (T+E)

ExtraTrees (T+E)

LightGBM (T+E)

CatBoost (T+E)

TabPFNv2 (T+E)

TabICL (default)

TorchMLP (T+E)

FastaiMLP (T+E)

RealMLP (T+E)

LimiX (default)

XGBoost (T+E)

TabDPT (T+E)

Mitra (default)

Linear (T+E)

TabM (T+E)

xRFM (T+E)

EBM (T+E)

KNN (T+E)

AutoGluon 1.5 (extreme, 4h)

43 73 61 88 90 78 82 88 98 96 78 78 92 90 96 96 98 96 98 96 98 96100

100
Win Rate (%)

TabICLv2 (default)

57
61 59 76 75 84 78 86 82 82 82 88 88 94 82 88 88 90 94 92 9210096

AutoGluon 1.4 (extreme, 4h)

27 39
45 78 78 69 69 92 96 98 71 78 86 80 98 94 96 94 94 98 98 96100

RealTabPFN-2.5 (T+E)

39 41 55
75 75 67 75 76 82 84 86 80 76 78 84 88 90 88 94 92 94 92 98

RealMLP (T+E)

12 24 22 25
45 51 45 63 67 75 61 65 71 67 78 88 82 86 92 92 94 94 98

AutoGluon 1.4 (best, 4h)

10 25 22 25 55
47 53 65 75 76 53 61 63 65 84 78 90 82 82 88 90 94 96

80

TabDPT (T+E)

22 16 31 33 49 53
57 65 65 65 57 65 61 59 65 73 78 73 86 82 84 86 94

LimiX (default)

18 22 31 25 55 47 43
63 67 65 61 61 65 59 69 69 76 75 73 78 78 92 84

TabM (T+E)

12 14 8 24 37 35 35 37
59 65 53 53 61 61 67 63 82 76 80 88 78 92 92

Model A: Winner

LightGBM (T+E)

2 18 4 18 33 25 35 33 41
59 49 51 53 61 76 63 75 76 82 80 88 96 96

CatBoost (T+E)

4 18 2 16 25 24 35 35 35 41
47 53 55 59 69 63 80 73 82 76 90 94 96

60

TabPFNv2 (T+E)

22 18 29 14 39 47 43 39 47 51 53
54 57 52 51 59 59 69 65 71 65 86 84

Mitra (default)

22 12 22 20 35 39 35 39 47 49 47 46
53 57 53 51 61 73 63 73 59 88 82

ModernNCA (T+E)

8 12 14 24 29 37 39 35 39 47 45 43 47
55 55 55 65 67 76 75 78 84 86

TabICL (default)

10 6 20 22 33 35 41 41 39 39 41 48 43 45
49 55 63 65 69 71 63 92 92

40

XGBoost (T+E)

4 18 2 16 22 16 35 31 33 24 31 49 47 45 51
55 75 75 75 73 88 94 94

xRFM (T+E)

4 12 6 12 12 22 27 31 37 37 37 41 49 45 45 45
55 57 73 71 80 92 92

TorchMLP (T+E)

2 12 4 10 18 10 22 24 18 25 20 41 39 35 37 25 45
49 69 73 71 84 88

EBM (T+E)

4 10 6 12 14 18 27 25 24 24 27 31 27 33 35 25 43 51
63 61 65 94 86

20

ExtraTrees (T+E)

2
6
6
6
8 18 14 27 20 18 18 35 37 24 31 25 27 31 37
49 65 76 90

FastaiMLP (T+E)

4
8
2
8
8 12 18 22 12 20 24 29 27 25 29 27 29 27 39 51
59 88 80

RandomForest (T+E)

2
8
2
6
6 10 16 22 22 12 10 35 41 22 37 12 20 29 35 35 41
76 88

Linear (T+E)

4
0
4
8
6
6 14 8
8
4
6 14 12 16 8
6
8 16 6 24 12 24
41

KNN (T+E)

0
4
0
2
2
4
6 16 8
4
4 16 18 14 8
6
8 12 14 10 20 12 59

0

Figure J.2. Win rate matrix on the TabArena benchmark.

Linear
KNN
RandomForest
ExtraTrees
FastaiMLP
EBM
TorchMLP
Mitra
TabICL
LimiX
TabPFNv2
xRFM
XGBoost
ModernNCA
LightGBM
CatBoost
TabM
TabDPT
RealMLP
RealTabPFN-2.5
TabICLv2

Linear
KNN
RandomForest
ExtraTrees
FastaiMLP
EBM
TorchMLP
Mitra
TabICL
LimiX
TabPFNv2
xRFM
XGBoost
ModernNCA
LightGBM
CatBoost
TabM
TabDPT
RealMLP
RealTabPFN-2.5
TabICLv2

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

40%

40%

Improvability (%)

Improvability (%)

30%

30%

20%

20%

10%

10%

Optimal

Optimal

10−1
100
101
102
103
104

10−1
100
101
102

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of improvability and train time

(b) Pareto front of improvability and inference time

Figure J.3. Pareto front of improvability and train/inference time on the TabArena benchmark.

51
```

[EXTRACTION_LIMITATION: physical PDF page 051: ROTATED_TEXT]

## PDF Page 052

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

TabICLv2
RealTabPFN-2.5
RealMLP
TabDPT
TabM
LightGBM
LimiX
CatBoost
ModernNCA
XGBoost
TabPFNv2
Mitra
TabICL
xRFM
EBM
TorchMLP
FastaiMLP
ExtraTrees
RandomForest
KNN
Linear

TabICLv2
RealTabPFN-2.5
RealMLP
TabDPT
TabM
LightGBM
LimiX
CatBoost
ModernNCA
XGBoost
TabPFNv2
Mitra
TabICL
xRFM
EBM
TorchMLP
FastaiMLP
ExtraTrees
RandomForest
KNN
Linear

Optimal

Optimal

1800

1800

1600

1600

1400

1400

Elo

1200

Elo

1200

1000

1000

800

Default
Tuned
Tuned + Ens.
Pareto Front

800

Default
Tuned
Tuned + Ens.
Pareto Front

600

600

10−1
100
101
102
103
104

10−1
100
101
102

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of Elo and train time

(b) Pareto front of Elo and inference time

Figure J.4. Pareto front of Elo and train/inference time on the TabArena benchmark.

Partially imputed
Default

Tuned
Tuned + Ensembled

TabICLv2

RealTabPFN-2.5

RealMLP

TabDPT

TabM

LightGBM

LimiX

CatBoost

ModernNCA

XGBoost

TabPFNv2

Mitra

TabICL

xRFM

EBM

TorchMLP

FastaiMLP

AutoGluon 1.4 (best, 4h)

ExtraTrees

RandomForest

AutoGluon 1.4 (extreme, 4h)

KNN

AutoGluon 1.5 (extreme, 4h)

Linear

800
1000
1200
1400
1600
1800
Elo

Figure J.5. TabArena Elo.

52
```

[EXTRACTION_LIMITATION: physical PDF page 052: ROTATED_TEXT]

## PDF Page 053

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

J.3. Results on binary classification datasets

Figures in this section present results on 24 binary classification datasets in TabArena. TabICLv2 achieves an average
rank of 4.43, placing second behind AutoGluon 1.5 (extreme, 4h) at 3.83. Notably, TabICLv2 substantially outperforms
RealTabPFN-2.5 (T+E) at 6.90. On the Pareto fronts, TabICLv2 remains the strongest among all tabular foundation models
for binary classification.

5.0
7.5
10.0
12.5
15.0
17.5
20.0

KNN (T+E) [21.50]
Linear (T+E) [20.33]
RandomForest (T+E) [19.23]

[3.83] AutoGluon 1.5 (extreme, 4h)
[4.43] TabICLv2 (default)
[5.00] AutoGluon 1.4 (extreme, 4h)
[6.90] RealTabPFN-2.5 (T+E)
[9.37] AutoGluon 1.4 (best, 4h)
[9.70] TabICL (default)
[9.80] RealMLP (T+E)
[10.35] LimiX (default)
[10.83] TabM (T+E)
[11.13] TabDPT (T+E)
[11.60] LightGBM (T+E)
[12.13] Mitra (default)

ExtraTrees (T+E) [18.43]
FastaiMLP (T+E) [16.47]
TorchMLP (T+E) [15.50]

EBM (T+E) [15.23]
xRFM (T+E) [15.17]
ModernNCA (T+E) [13.87]

XGBoost (T+E) [13.47]
TabPFNv2 (T+E) [12.98]

CatBoost (T+E) [12.73]

Figure J.6. Critical difference diagram on binary classification datasets of the TabArena benchmark.

Linear
KNN
RandomForest
ExtraTrees
EBM
FastaiMLP
TabPFNv2
Mitra
xRFM
TorchMLP
XGBoost
ModernNCA
LimiX
LightGBM
CatBoost
TabM
RealMLP
TabDPT
TabICL
RealTabPFN-2.5
TabICLv2

Linear
KNN
RandomForest
ExtraTrees
EBM
FastaiMLP
TabPFNv2
Mitra
xRFM
TorchMLP
XGBoost
ModernNCA
LimiX
LightGBM
CatBoost
TabM
RealMLP
TabDPT
TabICL
RealTabPFN-2.5
TabICLv2

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

40%

40%

Improvability (%)

Improvability (%)

30%

30%

20%

20%

10%

10%

Optimal

Optimal

10−1
100
101
102
103
104

10−2
10−1
100
101
102
103

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of improvability and train time

(b) Pareto front of improvability and inference time

Figure J.7. Pareto front of improvability and train/inference time on binary classification datasets of the TabArena benchmark.

53
```

[EXTRACTION_LIMITATION: physical PDF page 053: ROTATED_TEXT]

## PDF Page 054

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

TabICLv2
RealTabPFN-2.5
RealMLP
TabICL
TabM
LightGBM
LimiX
TabDPT
CatBoost
XGBoost
Mitra
TabPFNv2
ModernNCA
EBM
xRFM
TorchMLP
FastaiMLP
ExtraTrees
RandomForest
Linear
KNN

TabICLv2
RealTabPFN-2.5
RealMLP
TabICL
TabM
LightGBM
LimiX
TabDPT
CatBoost
XGBoost
Mitra
TabPFNv2
ModernNCA
EBM
xRFM
TorchMLP
FastaiMLP
ExtraTrees
RandomForest
Linear
KNN

Optimal

Optimal

1800

1800

1600

1600

1400

1400

Elo

1200

Elo

1200

1000

1000

800

800

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

600

600

400

400

10−1
100
101
102
103
104

10−2
10−1
100
101
102
103

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of Elo and train time

(b) Pareto front of Elo and inference time

Figure J.8. Pareto front of Elo and train/inference time on binary classification datasets of the TabArena benchmark.

J.4. Results on multiclass classification datasets

Figures in the section present results on 14 multiclass classification datasets in TabArena. On multiclass classification,
TabICLv2 (default) achieves an average rank of 6.75, behind AutoGluon 1.5 (extreme, 4h) at 4.00, RealTabPFN-2.5 (T+E)
at 4.25, and AutoGluon 1.4 (extreme, 4h) at 4.50. While TabICLv2 does not surpass RealTabPFN-2.5 (T+E) on this subset,
it is important to note that RealTabPFN-2.5 employs tuning and ensembling whereas TabICLv2 does not perform any tuning.
In addition, TabICLv2 substantially outperforms other TFMs, such as TabPFNv2 (T+E) at 8.62 and LimiX (default) at 9.31.

5.0
7.5
10.0
12.5
15.0
17.5
20.0
22.5

Linear (T+E) [22.12]

[4.00] AutoGluon 1.5 (extreme, 4h)
[4.25] RealTabPFN-2.5 (T+E)
[4.50] AutoGluon 1.4 (extreme, 4h)
[6.75] TabICLv2 (default)
[8.62] TabPFNv2 (T+E)
[9.31] LimiX (default)
[9.88] RealMLP (T+E)
[11.00] AutoGluon 1.4 (best, 4h)
[11.25] Mitra (default)
[11.62] TabM (T+E)
[12.25] TabDPT (T+E)
[12.62] CatBoost (T+E)

KNN (T+E) [21.50]
FastaiMLP (T+E) [16.88]
TorchMLP (T+E) [16.75]
ExtraTrees (T+E) [15.25]
RandomForest (T+E) [15.25]

EBM (T+E) [15.12]
TabICL (default) [14.81]

xRFM (T+E) [14.50]
ModernNCA (T+E) [14.38]

XGBoost (T+E) [14.00]
LightGBM (T+E) [13.38]

Figure J.9. Critical difference diagram on multiclass classification datasets of the TabArena benchmark.

54
```

[EXTRACTION_LIMITATION: physical PDF page 054: ROTATED_TEXT]

## PDF Page 055

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

KNN
Linear
FastaiMLP
TabICL
ExtraTrees
TorchMLP
RandomForest
EBM
TabDPT
xRFM
Mitra
ModernNCA
XGBoost
TabM
LightGBM
TabPFNv2
CatBoost
RealMLP
TabICLv2
LimiX
RealTabPFN-2.5

KNN
Linear
FastaiMLP
TabICL
ExtraTrees
TorchMLP
RandomForest
EBM
TabDPT
xRFM
Mitra
ModernNCA
XGBoost
TabM
LightGBM
TabPFNv2
CatBoost
RealMLP
TabICLv2
LimiX
RealTabPFN-2.5

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

70%

70%

60%

60%

Improvability (%)

50%

Improvability (%)

50%

40%

40%

30%

30%

20%

20%

10%

10%

Optimal

Optimal

0%

0%

10−1
100
101
102

100
101
102
103
104
105

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of improvability and train time

(b) Pareto front of improvability and inference time

Figure J.10. Pareto front of improvability and train/inference time on multiclass classification datasets of the TabArena benchmark.

RealTabPFN-2.5
TabICLv2
LimiX
TabPFNv2
RealMLP
TabM
Mitra
CatBoost
LightGBM
TabDPT
XGBoost
ModernNCA
xRFM
EBM
TabICL
RandomForest
ExtraTrees
TorchMLP
FastaiMLP
Linear
KNN

RealTabPFN-2.5
TabICLv2
LimiX
TabPFNv2
RealMLP
TabM
Mitra
CatBoost
LightGBM
TabDPT
XGBoost
ModernNCA
xRFM
EBM
TabICL
RandomForest
ExtraTrees
TorchMLP
FastaiMLP
Linear
KNN

2000

2000

Optimal

Optimal

1500

1500

1000

1000

Elo

Elo

500

500

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

0

0

100
101
102
103
104
105

10−1
100
101
102

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of Elo and train time

(b) Pareto front of Elo and inference time

Figure J.11. Pareto front of Elo and train/inference time on multiclass classification datasets of the TabArena benchmark.

55
```

[EXTRACTION_LIMITATION: physical PDF page 055: ROTATED_TEXT]

## PDF Page 056

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

J.5. Results on regression datasets

Figures in this section present results on 13 regression datasets in TabArena. On regression tasks, TabICLv2 (default)
achieves an average rank of 4.54, tying with RealTabPFN-2.5 (T+E) and trailing only AutoGluon 1.5 (extreme, 4h) at 3.92.
Interestingly, TabDPT (T+E) achieves a competitive rank of 5.31 on regression, substantially better than its performance
on classification tasks where it ranks much lower. TabDPT is pretrained on real-world datasets rather than synthetic data.
However, its strong regression performance raises questions about potential data leakage between the training corpus of
TabDPT and the regression datasets of TabArena.

5.0
7.5
10.0
12.5
15.0
17.5
20.0
22.5

Linear (T+E) [23.77]

[3.92] AutoGluon 1.5 (extreme, 4h)
[4.54] TabICLv2 (default)
[4.54] RealTabPFN-2.5 (T+E)
[5.31] TabDPT (T+E)
[6.23] AutoGluon 1.4 (extreme, 4h)
[6.77] RealMLP (T+E)
[7.69] AutoGluon 1.4 (best, 4h)
[9.54] ModernNCA (T+E)
[10.54] LimiX (default)
[11.00] CatBoost (T+E)
[11.46] LightGBM (T+E)
[11.69] xRFM (T+E)

KNN (T+E) [21.77]
FastaiMLP (T+E) [20.31]

TabICL (default) [20.27]

EBM (T+E) [18.08]
RandomForest (T+E) [17.38]

TorchMLP (T+E) [15.92]
ExtraTrees (T+E) [15.92]

Mitra (default) [15.04]
XGBoost (T+E) [13.23]
TabPFNv2 (T+E) [13.00]

TabM (T+E) [12.08]

Figure J.12. Critical difference diagram on regression datasets of the TabArena benchmark.

Linear
KNN
TabICL
FastaiMLP
LimiX
EBM
RandomForest
ExtraTrees
TorchMLP
Mitra
XGBoost
TabPFNv2
LightGBM
CatBoost
xRFM
ModernNCA
TabM
RealMLP
TabDPT
TabICLv2
RealTabPFN-2.5

Linear
KNN
TabICL
FastaiMLP
LimiX
EBM
RandomForest
ExtraTrees
TorchMLP
Mitra
XGBoost
TabPFNv2
LightGBM
CatBoost
xRFM
ModernNCA
TabM
RealMLP
TabDPT
TabICLv2
RealTabPFN-2.5

Default
Tuned
Tuned + Ens.
Pareto Front

40%

40%

30%

30%

Improvability (%)

Improvability (%)

Default
Tuned
Tuned + Ens.
Pareto Front

20%

20%

10%

10%

Optimal

Optimal

0%

0%

10−1
100
101
102
103
104

10−2
10−1
100
101
102

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of improvability and train time

(b) Pareto front of improvability and inference time

Figure J.13. Pareto front of improvability and train/inference time on regression datasets of the TabArena benchmark.

56
```

[EXTRACTION_LIMITATION: physical PDF page 056: ROTATED_TEXT]

## PDF Page 057

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

RealTabPFN-2.5
TabDPT
TabICLv2
RealMLP
ModernNCA
CatBoost
LightGBM
xRFM
TabM
LimiX
XGBoost
TabPFNv2
Mitra
TorchMLP
ExtraTrees
RandomForest
EBM
FastaiMLP
TabICL
KNN
Linear

RealTabPFN-2.5
TabDPT
TabICLv2
RealMLP
ModernNCA
CatBoost
LightGBM
xRFM
TabM
LimiX
XGBoost
TabPFNv2
Mitra
TorchMLP
ExtraTrees
RandomForest
EBM
FastaiMLP
TabICL
KNN
Linear

2000

Optimal

2000

Optimal

1750

1750

1500

1500

1250

1250

Elo

Elo

1000

1000

750

750

500

500

Default
Tuned
Tuned + Ens.
Pareto Front

Default
Tuned
Tuned + Ens.
Pareto Front

250

250

0

0

10−1
100
101
102
103
104

10−2
10−1
100
101
102

Train time per 1K samples (s) (median)

Inference time per 1K samples (s) (median)

(a) Pareto front of Elo and train time

(b) Pareto front of Elo and inference time

Figure J.14. Pareto front of Elo and train/inference time on regression datasets of the TabArena benchmark.

K. Detailed Results on the TALENT Benchmark

K.1. Benchmark overview

TALENT (Ye et al., 2024) comprises 300 datasets spanning three task types:

• Binary classification: 120 datasets
• Multiclass classification: 80 datasets
• Regression: 100 datasets

Each dataset is split into 64%/16%/20% for training, validation, and test sets, respectively. Hyperparameters are selected on
the validation set based on accuracy, and final performance is reported on the held-out test set.

Evaluation metrics.
Following the TALENT protocol, we use accuracy as the primary metric for classification tasks and
RMSE for regression tasks. For aggregating results across datasets, we compute:

• Improvability: The relative error gap to the best method, using 1 −accuracy (classification) and RMSE (regression).
• Elo: Pairwise comparison-based rating using accuracy (classification) and negative RMSE (regression).
• Average rank: Mean rank across datasets based on accuracy (classification) or RMSE (regression).

TALENT also provides supplementary metrics including log-loss and AUC for classification, and MAE and R2 for regression.
In the following subsections, we present detailed results stratified by task type and dataset characteristics.

Note that, for a fair comparison, we exclude the development datasets from the main paper used for the development of
TabICLv2.

K.2. Results on all datasets

TabICLv2 achieves the best average rank of 4.66, outperforming RealTabPFN-2.5 (5.11) and TabPFN-2.5 (5.45). The
pairwise win rates further confirm the dominance of TabICLv2: 62% against RealTabPFN-2.5 and 65% against TabPFN-2.5.

On TALENT, we evaluate both RealTabPFN-2.5 (fine-tuned on real data) and TabPFN-2.5 (not fine-tuned). RealTabPFN-2.5
outperforms TabPFN-2.5 (5.11 vs. 5.45), demonstrating that fine-tuning on real-world data provides measurable benefits.
Note that TabArena does not report results for TabPFN-2.5, making TALENT a valuable benchmark for isolating the effect
of fine-tuning on TabPFN-2.5.

TabICLv2 substantially outperforms other tabular foundation models. LimiX and TabPFNv2 achieve average ranks of 8.34
and 8.82, respectively, nearly twice that of TabICLv2.

57
```

[EXTRACTION_LIMITATION: physical PDF page 057: ROTATED_TEXT]

## PDF Page 058

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25

SwitchTab [26.97]

[4.66] TabICLv2
[5.11] RealTabPFN-2.5
[5.45] TabPFN-2.5
[8.34] LimiX
[8.82] TabPFNv2
[10.71] TabICL
[11.66] ModernNCA
[11.66] CatBoost
[11.88] RealMLP
[12.56] TabR
[12.81] LightGBM
[13.68] XGBoost
[15.30] FT-Transformer
[15.77] MLP-PLR
[17.09] RandomForest

TabNet [25.67]
GrowNet [24.53]
TabTransformer [23.76]

Linear [23.04]
DANets [22.82]

KNN [21.77]
NODE [19.44]
TANGOS [19.02]

SNN [18.55]
PTaRL [17.94]
ExcelFormer [17.56]

MLP [17.50]
AutoInt [17.39]

ResNet [17.33]
DCNv2 [17.22]

Figure K.1. Critical difference diagram on the TALENT benchmark.

Model B: Loser

TabICLv2
RealTabPFN-2.5

XGBoost
FT-Transformer

MLP-PLR
RandomForest

TabPFN-2.5

ModernNCA

ExcelFormer

TabPFNv2

LightGBM

CatBoost

RealMLP

AutoInt

LimiX

TabICL

ResNet

TabR

MLP

KNN

Win Rate (%)

TabICLv2

62
65
72
75
83
81
83
86
81
86
87
90
89
89
91
93
95
93
93

RealTabPFN-2.5

38
58
67
76
74
77
80
87
83
85
84
90
89
88
92
96
94
93
91

90

TabPFN-2.5

35
42
63
74
72
77
78
86
82
85
84
90
89
87
92
95
93
93
90

LimiX

28
33
37
57
59
67
66
70
71
73
74
76
78
84
81
83
82
83
88

80

TabPFNv2

25
24
26
43
57
64
65
70
69
71
70
79
79
78
82
82
81
84
85

TabICL

17
26
28
41
43
57
52
61
52
62
58
70
69
71
73
73
75
77
85

70

ModernNCA

19
23
23
33
36
43
53
54
54
54
56
66
72
68
75
76
75
76
81

CatBoost

17
20
22
34
35
48
47
56
56
56
66
66
67
74
71
73
73
73
84

Model A: Winner

60

RealMLP

14
13
14
30
30
39
46
44
48
48
55
67
70
63
79
78
79
79
81

LightGBM

19
17
18
29
31
48
46
44
52
50
55
59
61
74
67
70
69
66
80

50

TabR

14
15
15
27
29
38
46
44
52
50
52
66
68
63
75
72
74
77
77

XGBoost

13
16
16
26
30
42
44
34
45
45
48
56
58
72
61
65
64
65
81

FT-Transformer

10
10
10
24
21
30
34
34
33
41
34
44
49
57
66
65
61
60
71

40

MLP-PLR

11
11
11
22
21
31
28
33
30
39
32
42
51
54
59
60
59
60
72

RandomForest

11
12
13
16
22
29
32
26
37
26
37
28
43
46
48
48
51
50
72

30

AutoInt

9
8
8
19
18
27
25
29
21
33
25
39
34
41
52
47
48
52
69

ExcelFormer

7
4
5
17
18
27
24
27
22
30
28
35
35
40
52
53
54
52
69

20

ResNet

5
6
7
18
19
25
25
27
21
31
26
36
39
41
49
52
46
58
68

MLP

7
7
7
17
16
23
24
27
21
34
23
35
40
40
50
48
48
42
72

10

KNN

7
9
10
12
15
15
19
16
19
20
23
19
29
28
28
31
31
32
28

Figure K.2. Win rate matrix on the TALENT benchmark.

58
```

[EXTRACTION_LIMITATION: physical PDF page 058: ROTATED_TEXT]

## PDF Page 059

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

MLP
ExcelFormer
ResNet
RandomForest
AutoInt
MLP-PLR
FT-Transformer
XGBoost
LightGBM
CatBoost
TabR
RealMLP
ModernNCA
TabICL
TabPFNv2
LimiX
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

Pareto Front

25%

Improvability (%)

20%

15%

10%

Optimal

100
101

Inference time per 1K samples (s) (median)

Figure K.3. Pareto front of improvability and inference time on the TALENT benchmark.

TabICLv2
RealTabPFN-2.5
TabPFN-2.5
LimiX
TabPFNv2
TabICL
ModernNCA
CatBoost
RealMLP
TabR
LightGBM
XGBoost
FT-Transformer
MLP-PLR
RandomForest
ResNet
AutoInt
MLP
ExcelFormer
KNN

Optimal

1400

1300

1200

Elo

1100

1000

900

Pareto Front

800

10−1
100
101
102

Inference time per 1K samples (s) (median)

Figure K.4. Pareto front of Elo and inference time on the TALENT benchmark.

59
```

[EXTRACTION_LIMITATION: physical PDF page 059: ROTATED_TEXT]

## PDF Page 060

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.3. Results on binary classification datasets

For binary classification datasets, TabICLv2 (4.98) is essentially tied with RealTabPFN-2.5 (4.82) on accuracy, both
outperforming TabPFN-2.5 (5.28), TabICL (8.48), and LimiX (8.61). However, on AUC and log-loss, TabICLv2 achieves a
clear lead:

• AUC: TabICLv2 (3.31) vs. RealTabPFN-2.5 (4.62) vs. TabPFN-2.5 (5.45)
• log-loss: TabICLv2 (2.83) vs. RealTabPFN-2.5 (3.78) vs. TabPFN-2.5 (4.31)

The gap between accuracy and probabilistic metrics (AUC, log-loss) reveals important differences in model behavior.
Accuracy only evaluates predictions at a fixed decision threshold, whereas AUC measures ranking quality across all
thresholds and log-loss evaluates probability calibration. The fact that TabICLv2 outperforms RealTabPFN-2.5 on AUC
and log-loss while matching on accuracy suggests that TabICLv2 produces better probability estimates. This is valuable in
practice, where better probabilities enable reliable uncertainty quantification and informed decision-making beyond simple
class predictions.

60
```

## PDF Page 061

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25

TabNet [26.62]
SwitchTab [26.21]

[4.82] RealTabPFN-2.5
[4.98] TabICLv2
[5.28] TabPFN-2.5
[8.48] TabICL
[8.61] LimiX
[8.92] TabPFNv2
[12.47] CatBoost
[12.81] TabR
[12.87] LightGBM
[12.95] ModernNCA
[13.45] RealMLP
[14.16] XGBoost
[15.74] FT-Transformer
[16.26] MLP-PLR
[17.22] DCNv2

GrowNet [23.81]

KNN [22.96]
Linear [21.69]
TabTransformer [21.16]

DANets [19.97]

NODE [19.44]
TANGOS [19.02]
ExcelFormer [18.74]

SNN [18.46]
PTaRL [18.33]
ResNet [17.97]
RandomForest [17.88]

MLP [17.47]
AutoInt [17.26]

(a) Accuracy

5
10
15
20
25

TabNet [27.96]
SwitchTab [25.91]

[3.31] TabICLv2
[4.62] RealTabPFN-2.5
[5.45] TabPFN-2.5
[6.34] TabICL
[7.14] LimiX
[8.07] TabPFNv2
[12.10] CatBoost
[12.73] TabR
[12.75] ModernNCA
[13.75] LightGBM
[14.02] XGBoost
[15.40] FT-Transformer
[15.65] RealMLP
[16.05] MLP-PLR
[16.90] RandomForest

KNN [24.54]
GrowNet [23.52]
TabTransformer [21.76]

Linear [21.27]
DANets [20.68]

NODE [19.77]
TANGOS [19.51]

PTaRL [19.32]
DCNv2 [18.33]
ExcelFormer [18.31]

SNN [17.92]
ResNet [17.86]

MLP [17.54]
AutoInt [17.50]

(b) AUC

5
10
15
20
25

KNN [27.23]
TabNet [24.44]
SwitchTab [23.81]

[2.83] TabICLv2
[3.78] RealTabPFN-2.5
[4.31] TabPFN-2.5
[5.90] TabICL
[6.62] LimiX
[6.86] TabPFNv2
[11.27] CatBoost
[13.53] ModernNCA
[13.76] TabR
[14.26] LightGBM
[14.48] FT-Transformer
[16.18] AutoInt
[16.23] ExcelFormer
[16.58] XGBoost
[16.90] RandomForest

DANets [22.41]
TabTransformer [22.04]

GrowNet [21.94]

PTaRL [20.04]
NODE [19.81]

MLP [19.80]
SNN [19.67]
DCNv2 [19.41]

Linear [19.30]
MLP-PLR [18.54]

TANGOS [18.18]
RealMLP [18.07]

ResNet [17.82]

(c) Log-Loss

Figure K.5. Critical difference diagram on binary classification datasets of the TALENT benchmark.

61
```

## PDF Page 062

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

ExcelFormer
MLP
RandomForest
MLP-PLR
AutoInt
ResNet
FT-Transformer
XGBoost
RealMLP
LightGBM
CatBoost
TabR
ModernNCA
TabPFNv2
TabICL
LimiX
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

Pareto Front

25%

20%

Improvability (%)

15%

10%

Optimal

5%

100
101

Inference time per 1K samples (s) (median)

Figure K.6. Pareto front of improvability and inference time on binary classification datasets of the TALENT benchmark.

1500

RealTabPFN-2.5
TabICLv2
TabPFN-2.5
TabICL
LimiX
TabPFNv2
CatBoost
TabR
LightGBM
ModernNCA
RealMLP
XGBoost
FT-Transformer
MLP-PLR
AutoInt
MLP
RandomForest
ResNet
ExcelFormer
KNN

Optimal

1400

1300

1200

Elo

1100

1000

900

Pareto Front

800

10−1
100
101

Inference time per 1K samples (s) (median)

Figure K.7. Pareto front of Elo and inference time on binary classification datasets of the TALENT benchmark.

62
```

[EXTRACTION_LIMITATION: physical PDF page 062: ROTATED_TEXT]

## PDF Page 063

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.4. Results on multiclass classification datasets (≤10 classes)

Unlike binary classification where TabICLv2 and RealTabPFN-2.5 are comparable on accuracy, TabICLv2 achieves clear
superiority on multiclass tasks across all evaluation metrics:

• Accuracy: TabICLv2 (4.58) vs. RealTabPFN-2.5 (5.64)
• AUC: TabICLv2 (3.38) vs. RealTabPFN-2.5 (5.20)
• Log-loss: TabICLv2 (2.67) vs. RealTabPFN-2.5 (4.48)

63
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 063. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 064

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25

TabNet [27.27]
SwitchTab [26.69]

[4.58] TabICLv2
[5.64] RealTabPFN-2.5
[6.24] TabPFN-2.5
[8.07] TabICL
[9.03] LimiX
[9.38] TabPFNv2
[10.12] ModernNCA
[10.26] RealMLP
[10.80] TabR
[12.43] CatBoost
[13.93] LightGBM
[14.63] XGBoost
[14.90] ResNet
[15.37] FT-Transformer
[15.93] MLP-PLR

GrowNet [25.46]

NODE [23.68]
TabTransformer [22.98]

Linear [22.24]

KNN [21.14]
PTaRL [20.73]
DANets [19.93]
TANGOS [19.23]
ExcelFormer [18.64]

AutoInt [18.36]
RandomForest [18.21]

SNN [17.38]
MLP [16.79]
DCNv2 [15.97]

(a) Accuracy

5
10
15
20
25

TabNet [27.10]
SwitchTab [26.67]

[3.38] TabICLv2
[5.20] RealTabPFN-2.5
[5.67] TabPFN-2.5
[7.36] TabICL
[8.18] TabPFNv2
[8.87] LimiX
[10.50] ModernNCA
[11.42] CatBoost
[13.72] RealMLP
[14.23] XGBoost
[14.32] LightGBM
[14.68] TabR
[15.22] MLP-PLR
[15.23] ResNet
[16.52] FT-Transformer

KNN [24.77]
GrowNet [24.68]

NODE [23.13]

Linear [22.78]
TabTransformer [21.16]

PTaRL [20.40]
DANets [19.72]
RandomForest [18.17]

TANGOS [18.02]
ExcelFormer [17.53]

MLP [17.08]
DCNv2 [16.83]
AutoInt [16.78]

SNN [16.70]

(b) AUC

5
10
15
20
25

KNN [27.10]
TabNet [24.15]

[2.67] TabICLv2
[4.48] RealTabPFN-2.5
[4.78] TabPFN-2.5
[5.83] TabICL
[7.52] TabPFNv2
[8.07] LimiX
[9.92] CatBoost
[11.82] ModernNCA
[12.90] TabR
[14.25] FT-Transformer
[15.73] LightGBM
[15.80] ResNet
[15.93] AutoInt
[16.20] TANGOS
[16.38] ExcelFormer

NODE [23.60]
SwitchTab [23.42]

GrowNet [22.79]
TabTransformer [21.51]

DANets [21.48]

Linear [21.12]
PTaRL [20.03]
RandomForest [18.77]

MLP [18.77]
SNN [18.77]
DCNv2 [18.42]
XGBoost [18.15]
MLP-PLR [18.02]

RealMLP [17.63]

(c) Log-Loss

Figure K.8. Critical difference diagram on multiclass classification datasets (≤10 classes) of the TALENT benchmark.

64
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 064. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 065

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

MLP
AutoInt
RandomForest
ExcelFormer
FT-Transformer
ResNet
MLP-PLR
XGBoost
LightGBM
CatBoost
TabR
ModernNCA
RealMLP
TabICL
LimiX
TabPFNv2
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

Pareto Front

35%

30%

Improvability (%)

25%

20%

15%

Optimal

10%

100
101

Inference time per 1K samples (s) (median)

Figure K.9. Pareto front of improvability and inference time on multiclass classification datasets of the TALENT benchmark.

TabICLv2
RealTabPFN-2.5
TabPFN-2.5
TabICL
LimiX
TabPFNv2
ModernNCA
RealMLP
TabR
CatBoost
LightGBM
XGBoost
ResNet
FT-Transformer
MLP-PLR
MLP
RandomForest
AutoInt
ExcelFormer
KNN

1500

Optimal

1400

1300

Elo

1200

1100

1000

900

Pareto Front

10−1
100
101
102

Inference time per 1K samples (s) (median)

Figure K.10. Pareto front of Elo and inference time on multiclass classification datasets (≤10 classes) of the TALENT benchmark.

65
```

[EXTRACTION_LIMITATION: physical PDF page 065: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 065. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 066

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.5. Results on multiclass classification datasets (> 10 classes)

This section presents results on 12 multiclass classification datasets with more than 10 classes in TALENT. TabICLv2 clearly
outperforms RealTabPFN-2.5 on many-class classification. Here, ECOC refers to the error-correcting output codes wrapper
from TabPFNv2 (Hollmann et al., 2025). TabICLv2 achieves strong performance both with the ECOC wrapper and with its
native many-class handling via mixed-radix ensembling. Both variants outperform RealTabPFN-2.5-ECOC.

66
```

## PDF Page 067

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25

TabNet [25.75]

[2.92] TabICLv2-ECOC
[3.38] TabICLv2
[5.92] ModernNCA
[6.08] RealMLP
[6.21] RealTabPFN-2.5-ECOC
[6.92] TabICL
[8.00] TabR
[8.50] ResNet
[10.62] FT-Transformer
[10.71] MLP-PLR
[11.83] MLP
[13.25] DCNv2
[14.25] SNN
[14.33] AutoInt

NODE [25.75]
SwitchTab [25.25]

GrowNet [24.92]

Linear [22.17]
RandomForest [21.58]
TabTransformer [21.17]

KNN [21.00]
PTaRL [19.92]
LightGBM [18.67]
ExcelFormer [17.92]

XGBoost [17.83]
TANGOS [17.83]

DANets [17.75]
CatBoost [14.58]

(a) Accuracy

5
10
15
20
25

GrowNet [25.42]

[2.46] TabICLv2-ECOC
[2.88] TabICLv2
[5.71] TabICL
[7.12] RealTabPFN-2.5-ECOC
[7.25] ModernNCA
[9.58] MLP-PLR
[9.67] ResNet
[10.08] FT-Transformer
[10.92] MLP
[10.92] TabR
[12.75] AutoInt
[13.83] SNN
[14.25] RealMLP
[14.33] DCNv2

TabNet [25.33]

KNN [25.25]
NODE [24.33]
SwitchTab [23.08]

Linear [21.92]
RandomForest [20.75]

PTaRL [19.75]
LightGBM [19.58]

XGBoost [19.25]
TabTransformer [18.50]

DANets [15.50]
TANGOS [15.33]
ExcelFormer [14.75]

CatBoost [14.50]

(b) AUC

5
10
15
20
25

KNN [26.83]
NODE [24.00]
TabNet [23.00]
GrowNet [23.00]
RandomForest [21.58]

[1.83] TabICLv2-ECOC
[2.00] TabICLv2
[5.58] TabICL
[7.58] RealTabPFN-2.5-ECOC
[8.83] TabR
[9.17] ModernNCA
[9.42] FT-Transformer
[10.50] ResNet
[11.67] MLP
[11.75] AutoInt
[11.92] MLP-PLR
[13.00] CatBoost
[13.08] RealMLP
[14.17] ExcelFormer

Linear [21.25]
SwitchTab [21.25]
TabTransformer [20.58]

DANets [20.00]

PTaRL [18.83]
XGBoost [18.33]
LightGBM [18.25]

SNN [17.67]
DCNv2 [15.67]
TANGOS [14.25]

(c) Log-Loss

Figure K.11. Critical difference diagram on multiclass classification datasets (> 10 classes) of the TALENT benchmark.

67
```

## PDF Page 068

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.6. Results on regression datasets

TabICLv2 outperforms TabPFN-2.5 on RMSE and R2, while TabPFN-2.5 has a slight edge on MAE. RMSE penalizes
large errors, making it sensitive to outliers and tail behavior, while MAE treats all errors equally. The quantile regression of
TabICLv2, trained with pinball loss across 999 quantiles, is designed to capture the full conditional distribution rather than
optimizing for a single point estimate. This distributional focus leads to better performance on RMSE and R2, which reward
accurate modeling of variance and extreme values. The slight disadvantage on MAE suggests that the bin-based approach of
TabPFN-2.5 may be marginally better optimized for median prediction, though the difference is small (4.43 vs. 4.63).

68
```

## PDF Page 069

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

5
10
15
20
25

DANets [27.43]
SwitchTab [27.13]
TabTransformer [26.61]

[4.21] TabICLv2
[5.01] TabPFN-2.5
[5.01] RealTabPFN-2.5
[7.34] LimiX
[8.09] TabPFNv2
[9.87] CatBoost
[10.57] RealMLP
[10.67] ModernNCA
[11.71] LightGBM
[12.18] XGBoost
[12.96] TabR
[14.19] FT-Transformer
[14.56] MLP-PLR
[14.82] RandomForest
[14.84] ExcelFormer

Linear [24.36]
GrowNet [23.92]

TabNet [22.51]

KNN [19.89]

SNN [18.85]
TANGOS [18.26]

ResNet [17.60]
DCNv2 [17.48]

MLP [17.46]
AutoInt [16.43]

NODE [16.00]
PTaRL [15.06]

(a) RMSE

5
10
15
20
25

DANets [27.42]
SwitchTab [27.12]
TabTransformer [26.57]

[4.20] TabICLv2
[5.02] TabPFN-2.5
[5.02] RealTabPFN-2.5
[7.29] LimiX
[8.03] TabPFNv2
[9.84] CatBoost
[10.62] RealMLP
[10.73] ModernNCA
[11.65] LightGBM
[12.18] XGBoost
[12.98] TabR
[14.21] FT-Transformer
[14.58] MLP-PLR
[14.76] RandomForest
[14.89] ExcelFormer

Linear [24.34]
GrowNet [23.90]

TabNet [22.56]

KNN [19.85]

SNN [18.83]
TANGOS [18.25]

ResNet [17.64]

MLP [17.49]
DCNv2 [17.44]
AutoInt [16.43]

NODE [15.97]
PTaRL [15.18]

(b) R2

5
10
15
20
25

TabTransformer [27.03]

[4.43] TabPFN-2.5
[4.43] RealTabPFN-2.5
[4.63] TabICLv2
[7.65] TabPFNv2
[8.11] LimiX
[10.03] TabR
[10.99] RealMLP
[11.42] ModernNCA
[11.58] MLP-PLR
[12.38] CatBoost
[13.04] FT-Transformer
[14.35] XGBoost
[14.53] AutoInt
[14.72] LightGBM
[15.02] MLP

DANets [26.63]
SwitchTab [26.19]

Linear [25.33]
GrowNet [24.02]

TabNet [23.88]

KNN [19.78]
PTaRL [18.16]

SNN [17.78]
NODE [17.62]
TANGOS [17.07]

ResNet [16.52]
DCNv2 [16.40]
RandomForest [16.12]

ExcelFormer [15.16]

(c) MAE

Figure K.12. Critical difference diagram on regression datasets of the TALENT benchmark.

69
```

## PDF Page 070

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

MLP
ResNet
AutoInt
TabICL
RandomForest
ExcelFormer
MLP-PLR
FT-Transformer
XGBoost
ModernNCA
LightGBM
TabR
CatBoost
RealMLP
TabPFNv2
LimiX
RealTabPFN-2.5
TabPFN-2.5
TabICLv2

25%

22%

Improvability (%)

20%

17%

Pareto Front

15%

12%

10%

Optimal

7%

100
101
102

Inference time per 1K samples (s) (median)

Figure K.13. Pareto front of improvability and inference time on regression datasets of the TALENT benchmark.

TabICLv2
TabPFN-2.5
RealTabPFN-2.5
LimiX
TabPFNv2
CatBoost
RealMLP
ModernNCA
LightGBM
XGBoost
TabR
FT-Transformer
MLP-PLR
TabICL
RandomForest
ExcelFormer
AutoInt
MLP
ResNet
KNN

Optimal

1400

1300

1200

Elo

1100

1000

900

Pareto Front

800

10−1
100
101
102

Inference time per 1K samples (s) (median)

Figure K.14. Pareto front of Elo and inference time on regression datasets of the TALENT benchmark.

70
```

[EXTRACTION_LIMITATION: physical PDF page 070: ROTATED_TEXT]

## PDF Page 071

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.7. Results on small datasets with less than 10K samples

TabICLv2 and RealTabPFN-2.5 achieve comparable performance on small datasets, the regime where tabular foundation
models are originally designed to excel.

5
10
15
20
25

TabNet [26.69]
SwitchTab [26.23]

[4.89] TabICLv2
[4.91] RealTabPFN-2.5
[5.19] TabPFN-2.5
[6.46] LimiX
[7.26] TabPFNv2
[9.77] TabICL
[12.22] ModernNCA
[12.36] CatBoost
[12.73] LightGBM
[13.41] RealMLP
[13.91] XGBoost
[14.07] TabR
[15.41] RandomForest
[16.56] FT-Transformer
[17.54] MLP-PLR

GrowNet [23.80]
TabTransformer [22.94]

DANets [22.47]

Linear [21.57]

KNN [20.68]
NODE [19.31]
ExcelFormer [18.66]

SNN [18.59]
PTaRL [18.49]
AutoInt [18.24]
DCNv2 [18.07]
TANGOS [18.07]

MLP [17.91]
ResNet [17.59]

Figure K.15. Critical difference diagram on small datasets of the TALENT benchmark.

MLP
ExcelFormer
AutoInt
ResNet
MLP-PLR
FT-Transformer
RandomForest
TabR
XGBoost
LightGBM
CatBoost
RealMLP
ModernNCA
TabICL
TabPFNv2
LimiX
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

30%

Pareto Front

25%

Improvability (%)

20%

15%

10%

Optimal

100
101

Inference time per 1K samples (s) (median)

Figure K.16. Pareto front of improvability and inference time on small datasets of the TALENT benchmark.

71
```

[EXTRACTION_LIMITATION: physical PDF page 071: ROTATED_TEXT]

## PDF Page 072

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

TabICLv2
RealTabPFN-2.5
TabPFN-2.5
LimiX
TabPFNv2
TabICL
ModernNCA
CatBoost
LightGBM
RealMLP
XGBoost
TabR
RandomForest
FT-Transformer
MLP-PLR
ResNet
MLP
AutoInt
ExcelFormer
KNN

1400

Optimal

1300

1200

Elo

1100

1000

900

Pareto Front

800

10−1
100
101

Inference time per 1K samples (s) (median)

Figure K.17. Pareto front of Elo and inference time on small datasets of the TALENT benchmark.

K.8. Results on large datasets with more than 10K samples

On large datasets, TabICLv2 demonstrates a clear advantage over both RealTabPFN-2.5 and TabPFN-2.5.

5
10
15
20
25

SwitchTab [28.33]

[4.25] TabICLv2
[5.49] RealTabPFN-2.5
[5.92] TabPFN-2.5
[9.06] RealMLP
[9.76] TabR
[10.37] CatBoost
[10.62] ModernNCA
[11.71] TabPFNv2
[11.79] LimiX
[12.45] TabICL
[12.50] MLP-PLR
[12.96] LightGBM
[12.97] FT-Transformer
[13.25] XGBoost
[15.53] ExcelFormer

GrowNet [25.88]

Linear [25.76]
TabTransformer [25.27]

KNN [23.80]
TabNet [23.78]
DANets [23.45]
TANGOS [20.77]
RandomForest [20.18]

NODE [19.68]

SNN [18.47]
PTaRL [16.93]
ResNet [16.87]

MLP [16.74]
AutoInt [15.83]
DCNv2 [15.63]

Figure K.18. Critical difference diagram on large datasets of the TALENT benchmark.

72
```

[EXTRACTION_LIMITATION: physical PDF page 072: ROTATED_TEXT]

## PDF Page 073

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

RandomForest
MLP
ResNet
AutoInt
ExcelFormer
FT-Transformer
LightGBM
XGBoost
MLP-PLR
TabICL
LimiX
TabPFNv2
CatBoost
ModernNCA
TabR
RealMLP
TabPFN-2.5
RealTabPFN-2.5
TabICLv2

Pareto Front

25%

Improvability (%)

20%

15%

10%

Optimal

100
101
102

Inference time per 1K samples (s) (median)

Figure K.19. Pareto front of improvability and inference time on large datasets of the TALENT benchmark.

TabICLv2
RealTabPFN-2.5
TabPFN-2.5
RealMLP
TabR
CatBoost
ModernNCA
TabPFNv2
LimiX
TabICL
MLP-PLR
LightGBM
FT-Transformer
XGBoost
ExcelFormer
AutoInt
MLP
ResNet
RandomForest
KNN

1600

Optimal

1500

1400

1300

Elo

1200

1100

1000

900

Pareto Front

800

100
101
102

Inference time per 1K samples (s) (median)

Figure K.20. Pareto front of Elo and inference time on large datasets of the TALENT benchmark.

73
```

[EXTRACTION_LIMITATION: physical PDF page 073: ROTATED_TEXT]

## PDF Page 074

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

K.9. Model rankings with respect to meta-features

30

30

TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

25

25

20

20

←Rank

←Rank

15

15

10

10

5

5

0

0

103
104
105

101
102

Number of samples

Number of features

(a)

(b)

Figure K.21. Model rankings with respect to meta-features across all datasets of the TALENT benchmark.

74
```

[EXTRACTION_LIMITATION: physical PDF page 074: ROTATED_TEXT]

## PDF Page 075

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

30

30

TabICL
TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

TabICL
TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

25

25

20

20

←Rank

←Rank

15

15

10

10

5

5

0

0

103
104
105

101
102

Number of samples

Number of features

(a)

(b)

30

30

TabICL
TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

TabICL
TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

25

25

20

20

←Rank

←Rank

15

15

10

10

5

5

0

0

2
3
4
5
6
7
8
9
10
Number of classes

0.0
0.2
0.4
0.6
0.8
1.0
Ratio of categorical features

(c)

(d)

Figure K.22. Model rankings with respect to meta-features across classification datasets of the TALENT benchmark.

30

30

TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

TabICLv2
TabPFNv2
RealTabPFN-2.5
RealMLP
CatBoost

25

25

20

20

←Rank

←Rank

15

15

10

10

5

5

0

0

103
104
105

101
102

Number of samples

Number of features

(a)

(b)

Figure K.23. Model rankings with respect to meta-features across regression datasets of the TALENT benchmark.

75
```

[EXTRACTION_LIMITATION: physical PDF page 075: ROTATED_TEXT]

## PDF Page 076

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

L. Other Experiments

L.1. Effect of ensemble size

We study the effect of ensemble size E ∈{1, 2, 4, 8, 16, 32} on the TALENT benchmark. Gains are reported relative to
E = 1 averaged over all datasets in Table L.1. Performance improves with ensemble size but with diminishing returns; most
gains are captured by E = 8.

L.2. Direct statistical comparison to RealTabPFN-2.5

Here, we complement the critical difference diagrams with a direct statistical comparison between TabICLv2 and
RealTabPFN-2.5. While the CD diagrams do not show a statistically significant difference between the two methods,
they may lack statistical power, for instance due to corrections for multiple comparisons across many methods. We therefore
performed a direct binomial test on TALENT to assess whether TabICLv2 achieves a win rate greater than 50% against
RealTabPFN-2.5 / TabPFN-2.5. The results, reported in Table L.2, are statistically significant.

Alternatively, a Wilcoxon signed-rank test yields similar results.

L.3. Few-shot benchmark

To evaluate TabICLv2 on tiny datasets, we run a simple few-shot benchmark with only 16 training+validation samples and
up to 1984 test samples on TALENT through pytabkit (119 regression, 101 binary classification datasets; no multi-class to
avoid too many missing classes in the small train+val set). We used 2 outer train/test splits and 4-fold inner cross-validation,
ensembling the four fitted models (which worked better than refitting a single model on the full dataset). Gradient-boosted
trees and MLPs use early stopping on the validation set based on log-loss (classification) or RMSE (regression). We only
use default parameters to avoid overtuning on such small datasets. Note that TabICLv2 has never seen datasets below 300
training samples during pretraining.

Results are shown in Table L.3. TabICLv2 ranks second only to RealTabPFN-2.5 and outperforms all traditional methods,
despite never being pretrained on datasets this small. Performance could likely improve further by including smaller datasets
during pretraining.

L.4. Few-shot comparison to LLMs

We evaluate LLMs on TALENT using the MachineLearningLM codebase (Dong et al., 2025), which provides a complete
pipeline: tabular serialization (token-efficient Concat and TabLLM formats), prompt assembly, JSON parsing, and evaluation.

We test Qwen3.5 (4B, 27B, 112B) and Claude Opus 4.6. Due to compute constraints and the cost of proprietary APIs (ca.
$14 in Claude API costs for these experiments), we focus on 9 TALENT classification datasets with ≤2,048 samples, using
train sizes {8, 16, 64} with random sampling.

Results (average accuracy across 9 datasets) are shown in Table L.4. Stronger LLMs yield better tabular accuracy. However,
LLMs are only competitive in the very-few-shot regime (8 shots); TabICLv2 dominates from 16 shots onward while being
orders of magnitude more efficient.

We also study sample selection and serialization with Qwen3.5-27B in Table L.5. K-center greedy (maximizing feature-space
coverage) helps at 16 shots but hurts at 64 shots. The TabLLM format shows no benefit.

L.5. Benchmarking TabPFN’s Random Forest extension

Here, we explore the random forest (RF) extension proposed by Hollmann et al. (2025), which routes test samples through
an RF ensemble and fits the TFM on training subsets at each leaf. This approach showed improvements for TabPFNv2 and
TabICL on large datasets (Qu et al., 2025, Appendix G). We apply it to TabICLv2 on TALENT datasets with >10K samples.
The results are shown in Table L.6.

Despite its positive effect on TabPFNv2 and TabICL, the RF extension degrades TabICLv2’s performance. While it reduces
peak GPU memory, TabICLv2 already handles large datasets well via our QASSMax. Partitioning data through RF routing
hurts by fragmenting useful context. The RF extension is also slow. However, training example selection remains a
complementary direction worthy of further investigation.

76
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 076. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 077

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Table L.1. Effect of ensemble size (number of estimators) on the TALENT benchmark relative to size 1.

Ensemble size
Classification accuracy gain
Regression RMSE gain
Inference time

1
—
—
0.2s
2
+0.03%
+0.09%
0.5s
4
+0.11%
+0.77%
0.7s
8
+0.20%
+1.22%
0.9s
16
+0.23%
+1.38%
1.5s
32
+0.26%
+1.46%
2.6s

Table L.2. Results of a binomial comparison test. We test whether the win rate of TabICLv2 is >50% on the TALENT benchmark
(classification or regression) and report the p-value.

Comparison
Metric
p-value

TabICLv2 vs. RealTabPFN-2.5
Accuracy
0.0018
TabICLv2 vs. TabPFN-2.5
Accuracy
4.4e-05
TabICLv2 vs. RealTabPFN-2.5
AUC
6.4e-09
TabICLv2 vs. TabPFN-2.5
AUC
2.5e-09
TabICLv2 vs. RealTabPFN-2.5
Log-loss
1.4e-08
TabICLv2 vs. TabPFN-2.5
Log-loss
1.0e-10
TabICLv2 vs. RealTabPFN-2.5
R2
0.0028
TabICLv2 vs. TabPFN-2.5
R2
0.0028

L.6. Noise resilience

TabArena and TALENT comprise real-world datasets spanning diverse domains with inherent noise. TabICLv2’s strong
performance on benchmarks already shows its noise resilience. To further probe this, we selected six low-noise binary
classification datasets from TabArena (judged by the best AUC achieved in the TabArena paper) and progressively replaced
0%–50% of training labels with random ones. As shown in Figure L.1, the performance of TabICLv2 tends to degrade less
than that of tree-based methods.

Table L.3. Few-shot benchmark results on TALENT datasets subsampled to 16 training samples. Here, TD refers to tuned defaults

from pytabkit, Huertas refers to defaults optimized for few-shot learning from Huertas (2024), and RealMLP-TD (TabArena) refers to the
version from TabArena without label smoothing and with 8 ensemble members per fold.

Method
Classification rank (AUC)
Regression rank (RMSE)

RealTabPFN-2.5
4.00
4.18
TabICLv2
4.11
5.02
ExtraTrees
4.49
5.52
RandomForest
4.91
6.22
RealMLP-TD (TabArena)
6.00
5.21
LightGBM-Huertas
6.07
7.89
XGBoost-TD
6.57
7.45
CatBoost-TD
6.76
8.61
TabM
6.96
7.13

77
```

## PDF Page 078

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

hazelnut-spread-contaminant-detection

1.00

NATICUSdroid

AUROC on clean test set

AUROC on clean test set

0.98

0.96

0.94

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.92

0.90

0.88

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

online_shoppers_intention

0.94

0.975

0.950

0.925

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.900

0.875

0.850

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

qsar-biodeg

AUROC on clean test set

AUROC on clean test set

0.92

0.90

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.88

0.86

0.84

0.82

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

polish_companies_bankruptcy

1.0

AUROC on clean test set

0.9

0.8

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.7

0.6

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

0.95

0.90

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.85

0.80

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

taiwanese_bankruptcy_prediction

0.95

AUROC on clean test set

0.90

CatBoost
ExtraTrees
RandomForest
TabICLv2
RealTabPFN-2.5

0.85

0.80

0.0
0.1
0.2
0.3
0.4
0.5
Fraction of randomized train labels

Figure L.1. Robustness of different methods to label noise in binary classification. We take the 6 binary datasets with the largest best
AUROC from TabArena and replace different fractions of training points by random labels. TabICLv2 and RealTabPFN-2.5 show higher
resistance to noisy labels than tree-based methods. CatBoost uses the tuned default parameters from pytabkit and an ensemble of models
from 8-fold cross-validation, early-stopped for AUROC. Shaded areas show the standard deviations across 5 runs with random outer splits
using 40% of the data for testing.

78
```

[EXTRACTION_LIMITATION: physical PDF page 078: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 078: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 079

```text
TabICLv2: A Better, Faster, Scalable, and Open Tabular Foundation Model

Table L.4. Comparing TabICLv2 to LLMs on few-shot prediction accuracy averaged over 9 TALENT classification datasets.

Train size
Qwen3.5-4B
Qwen3.5-27B
Qwen3.5-112B
Claude Opus 4.6
TabICLv2

8
0.482
0.505
0.511
0.536
0.515
16
0.492
0.526
0.531
0.541
0.586
64
0.522
0.569
0.574
0.606
0.659

Table L.5. Effect of sample selection and serialization on Qwen3.5-27B.

Train size
Random
K-center greedy
TabLLM format

16
0.526
0.556
0.521
64
0.569
0.530
0.520

Table L.6. Evaluating the random-forest extension of Hollmann et al. (2025) on TabICLv2. Quantities are averaged across TALENT

datasets with >10K samples.

TabICLv2
TabICLv2-RF

Classification: Accuracy / AUC / Log-loss
0.857 / 0.897 / 0.306
0.848 / 0.891 / 0.327
Regression: R² / RMSE
0.720 / 2293
0.687 / 2846

79
```
