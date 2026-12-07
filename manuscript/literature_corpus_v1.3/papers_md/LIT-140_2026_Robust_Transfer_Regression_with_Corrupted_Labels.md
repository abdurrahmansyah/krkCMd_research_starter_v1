---
paper_id: "LIT-140"
original_filename: "2026 Robust Transfer Regression with Corrupted Labels.pdf"
original_relative_path: "papers/2026 Robust Transfer Regression with Corrupted Labels.pdf"
original_pdf_sha256: "271fbd73455534854988988365cb40fdb979d23a2f0cff6b44f1b6759af632b3"
title: "Robust Transfer Regression with Corrupted Labels"
authors: "Pan, Sheng"
year: 2026
journal_or_conference: "Communications in Mathematics and Statistics"
doi: "10.1007/s40304-025-00473-2"
pdf_page_count: 41
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Communications in Mathematics and Statistics
https://doi.org/10.1007/s40304-025-00473-2

Robust Transfer Regression with Corrupted Labels

Sheng Pan1

Received: 1 March 2025 / Revised: 31 March 2025 / Accepted: 29 October 2025
© School of Mathematical Sciences, University of Science and Technology of China and Springer-Verlag GmbH
Germany, part of Springer Nature 2026

Abstract
In this paper, we introduce a robust transfer regression method designed to handle cor-
rupted labels in target data, under the scenarios that the corruption affects a substantial
portion of the labels and the locations of these corruptions are unknown. Our theoreti-
cal analysis decomposes the estimation error into three interpretable components: (1)
source data, (2) domain shift, and (3) label corruption. This framework guarantees that
our method consistently outperforms target-only estimation. We validate our method
through numerical experiments focused on reconstructing corrupted compressed sig-
nals, showing robustness even when a high fraction of labels are corrupted, especially
when some source data exhibit structural similarities to the target data. Additionally,
we apply our method to analyze the association between O6-methylguanine-DNA
methyltransferase (MGMT) methylation and gene expression in glioblastoma (GBM)
patients.

Keywords Robust transfer regression · Adversarial corruption · Lasso ·
High-dimensional · Signal recovery

Mathematics Subject Classiﬁcation 62F35 · 68T05 · 62J07

1 Introduction

In the ﬁeld of data collection and analysis, data corruption refers to information that has
been changed or damaged, leading to inaccuracies and reducing reliability. Especially
in networked data compressive sensing (CS), it is not uncommon for a small number
of sensors to report incorrect measurements or, in some cases, provide data points that
are completely irrelevant [14]. Similarly, real-world studies often face challenges from
measurement errors such as misclassiﬁcation and irregular assessment frequencies,
which can harm the accuracy and credibility of research ﬁndings [1]. While some

B Sheng Pan

pansheng@staff.ynu.edu.cn

1
Yunnan Key Laboratory of Statistical Modeling and Data Analysis, Yunnan University, Kunming
650500, People’s Republic of China

123
```

## PDF Page 002

```text
S. Pan

inconsistencies are easy to spot and ﬁx or remove during data cleaning, others fall
within normal variability ranges, making them hard to detect. These complexities
require careful attention to maintain the integrity of conclusions based on the data.

In this work, we focus on problems caused by corrupted labels. The corruption can
be adversarial, covering scenarios like Huber’s ϵ-contamination model, which might
affect a signiﬁcant portion of the observations whose locations are unknown. In such
cases, the data no longer follow an independently and identically distributed (i.i.d.)
pattern, and the noise may not be symmetrically distributed. Traditional methods
like Lasso [32] and L1-Norm Quantile Regression [22] do not perform well under
these conditions. To tackle these challenges, several advanced methods have been
developed for high-dimensional data. Extended Lasso techniques [9, 26] aim to recover
the true signal while also identifying error locations. [30, 36] propose the outlier
detection method. The Median-of-Means approach [11, 18, 19] enhances robustness
by dividing the dataset into smaller groups, calculating the mean for each group,
and then taking the median of these means. This reduces the impact of outliers and
heavy-tailed distributions. The robust gradient estimation method [15, 23] proposes
estimating more reliable gradients during each iteration. These methods typically
operate under the assumption that only target data are accessible for analysis. However,
when source data are also available, transfer learning provides a potent alternative. By
leveraging structural similarities across different but related domains or tasks, transfer
learning has found successful application in numerous real-world scenarios.

In this paper, we focus on robust high-dimensional transfer regression with cor-
rupted labels. Existing adaptation methods, such as marginal adaptation [27] and joint
distribution adaptation [24], typically assume either identical conditional distributions
or accurate pseudo-labels to align domains via maximum mean discrepancy (MMD).
However, these assumptions fail when labels are corrupted, as pseudo-labels become
unreliable and distribution matching is biased. Although recent work (e.g., [3, 20,
21]) has advanced supervised transfer regression with sparsity penalties, they do not
address label corruption. Similarly, semi-supervised methods [7] assume clean but
scarce labels, which is insufﬁcient for our setting.

In this paper, we present a robust transfer Lasso algorithm speciﬁcally designed for
signal reconstruction from potentially corrupted labels. Our contributions and ﬁndings
can be summarized as follows:

• We propose a source data selection algorithm aimed at identifying suitable source
datasets in the presence of potentially corrupted target data labels. By comparing
the reconstructed signals derived from integrating target data with each source
dataset to those obtained solely from the source datasets, our method effectively
identiﬁes and excludes source datasets that exhibit signiﬁcant domain shifts.
• We present a transfer regression strategy designed for Lasso estimators that adjusts
for both domain shifts and label corruption. Theoretical analysis decomposes the
estimation error into: (1) source data approximation error, (2) domain shift mag-
nitude, and (3) fraction of label corruption. Furthermore, we establish the sign
consistency property of our proposed algorithm.
• To validate our approach, we conducted numerical experiments focusing on the
reconstruction of corrupted compressed signals. Notably, our method maintains

123
```

## PDF Page 003

```text
Robust Transfer Regression with Corrupted Labels

robustreconstructionaccuracy(highsignal-to-errorratioandlowMSE)inpresence
of label corruption, particularly when some of the source data exhibit a structural
similarity to the target data. Through controlled simulations, we demonstrate that
our source data selection algorithm’s capacity to identify low-domain-shift vali-
dation data directly contributes to the transfer regression algorithm’s robustness.
We further demonstrated clinical relevance by analyzing O6-methylguanine-
DNA methyltransferase (MGMT) methylation–gene expression relationships in
glioblastoma (GBM) patients. Using Gene Ontology analysis (methods for iden-
tifying biologically relevant gene sets), we detected multiple GBM-associated
pathways.

The paper is outlined as follows: In Sect. 2.2, we ﬁrst introduce the oracle version
of robust transfer learning and present its theoretical results. In Sect. 2.3, we describe
the source data selection process and detail the robust transfer Lasso algorithm. Sec-
tions 3 and 4 cover the simulations and the analysis of MGMT methylation and gene
expression associations, respectively. All proofs are provided in Appendix.

2 Methodology and Main Results

2.1 Notations

For a matrix A = {ai j}i∈[n], j∈[p], deﬁne the following norms:

p
�

∥A∥∞= max

i, j |ai j|,
∥A∥L1 = max

|ai j|.

i

j=1

For sets of indices T and E, AT denotes the submatrix obtained by extracting
those columns indexed by T and Ar(E) denotes the submatrix obtained by extracting
those rows indexed by E. AET denotes the submatrix obtained by extracting those
rows indexed by E and those columns indexed by T . λmin(A) represents the smallest
eigenvalue of matrix A; diag(A) denotes the vector composed of the diagonal elements
of matrix A.

For an integer L, [L] denotes the set { j : 1 ≤j ≤L}. For a vector a = {ai}i∈[n],
its norms are deﬁned as follows:

��

�

a2

∥a∥1 =

|ai|,
∥a∥2 =

i ,
∥a∥0 = |{ j : a j̸ = 0}|.

i∈[n]

i∈[n]

For an index set E0, Let aE0 ∈R|E0| denotes the subvector of a indexed by elements
of E0. The hard thresholding operator at λ is given by HTλ(a) = a1{|a j| ≥λ}.
S(a) = { j : a j̸ = 0} denotes the support set of vector a.

P−→0 means that xn converges in probability to 0 as
n →∞.

For a random sequence xn, xn

123
```

[EXTRACTION_LIMITATION: physical PDF page 003: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 004

```text
S. Pan

2.2 Oracle Robust Transfer Lasso

Throughout this article, we interpret the corruptions as follows:

Yi = X⊤

i β∗+ e∗

i + εi,
i = 1, . . . , n0,
(2.1)

where n0 denotes the sample size of target data, εi denotes natural noise, and e∗

i
represents the corruption terms. Xi denotes the p-dimensional covariates, Yi denotes
the scalar response. Let k := ∥e∗∥0 denote the number of corrupted labels. Here, we
assume that the source datasets are "clean," represented by:

(S j)
i
= X

(S j)⊤
i
β(S j) + ε

(S j)
i
,
i = 1, . . . , n j, j = 1, . . . , L,
(2.2)

Y

wheren j isthesamplesizeof j-thsourcedata; L isthenumberofavailablesourcedata.

(S j )
i
are the responses of j-
th source data. The “clean” assumption can be validated using an robust Lasso(Rlasso)
method developed by [26]:

(S j)
i
are the p-dimensional covariates of j-th source data; Y

X

�
1
2n0

�

�
ˆβ

Rlasso, ˆeRlasso�

n0
�

i β −√n0e)2 + λ1∥β∥1 + λ2∥e∥1

(Yi −X⊤

= argmin

,

e,β

i=1

j
| ≥
˜C

where λ1, λ2 are hyperparameters. If the source data are “clean”, then |{ j : |ˆeRlasso

�
log(n)/n}| should be small, where ˜C is a problem-dependent constant. Rewriting
Equations (2.1) and (2.2) in matrix form yields:

Y = Xβ∗+ e∗+ ϵ,
Y(S j) = X(S j)β(S j) + ϵ(S j),
j = 1, . . . , L.

where Y, Y(S j) ∈Rn are response vectors; X, X(S j) ∈Rn×p are covariate matrix. In
this section, we introduce an oracle transfer regression algorithm designed to leverage
source datasets sharing structural similarities with the target dataset. This approach
is particularly beneﬁcial when prior knowledge indicates which source datasets can
provide valuable insights into the structure of the target data.

Denote

�
1 ≤j ≤L : ∥�(Sj)∥1 ≤h
�
,

Ah =

where �(Sj) represents the domain shift: β∗−β(Sj). Here, Ah is a set that includes
indices j of the source datasets where the domain shift �(Sj) has an L1 norm less than
or equal to h. This set helps identify which source datasets are sufﬁciently similar to
the target dataset in terms of their parameters. In the oracle scenario, we possess prior
knowledge enabling the selection of source datasets that belong to this set.

Upon selecting the appropriate source datasets, we aggregate the Lasso estimator
using an iterative distributed calculation approach [35], which avoids the need for a
debiasing procedure. For the j-th source dataset, deﬁne the loss function:

123
```

[EXTRACTION_LIMITATION: physical PDF page 004: 11 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
Robust Transfer Regression with Corrupted Labels

���Y(S j) −X(S j)β
���
2

L j(β) =
1
2n j

2

As described in the algorithm, only the gradients of L j need to be transmitted for
distributed computation. Let A represent the index set of the selected source data,

Ah at the t-th iteration. Algorithm 1
outlines an efﬁcient method for aggregating the source data indexed by A. In this
framework, the “master” refers to the central computer responsible for performing
the optimization, while the other computers are tasked solely with computing the
gradients. For further details, we refer the reader to Wang et al [35]. Regarding the
selection of the hyperparameters cλ,1 and cλ,2, we follow the guidance provided in
Wang et al [35], setting cλ,1 = 1 and choosing cλ,2 as a value less than 1.

and let �β(t) denote the distributed estimator ˆβ

Algorithm 1 Efﬁcient Distributed Sparse Learning (EDSL)

Require: Source datasets {X(Si ), Y(Si )}i∈A and selected index set A.

Ensure: Distributed Lasso estimator ˆβAh .

1: Initialization: Select an element v ∈A. Compute the Lasso estimator ˆβ(Sv) on {X(Sv), Y(Sv)}.
2: for t = 0, 1, . . . do
3:
for j = 2, 3, . . . , |A| do
4:
if Receive �β(t) from the master then
5:
Calculate the gradient ∇L j�β(t)

6:
end if
7:
end for
8:
Update �β(t+1) as follows:

⎧
⎪⎨

⎫
⎪⎬

�
1

�

�

�β(t+1) = arg min
β

∇L j(�β(t)) −∇Lv(�β(t)), β

Lv(β) +

+ λt+1∥β∥1

,

⎪⎩

| ˆAh|

⎪⎭

j∈ˆ
Ah

where

�
log p
�
i∈Ah ni

�
log p

�

�
log p

�t
,

λt = cλ,1

+

cλ,2s

n

n

with constants cλ,1, cλ,2.
9: end for

The core idea of robust transfer regression lies in leveraging source data to enhance
prediction accuracy when dealing with corrupted target data. This approach addresses
two critical aspects: domain shift and label corruption, both of which are modeled
as parametric components. The methodology proceeds by sequentially estimating
these parameters, followed by the reconstruction of the target data signal through the
integration of the aggregated estimated signal from source data and the computed
domain shift. Given selected source data index A and hyperparameters (λ�, λe), the
reconstructed signal is

Ah + ˆ�A(λ�, λe),
(2.3)

ˆβ(A, λ�, λe) = ˆβ

123
```

[EXTRACTION_LIMITATION: physical PDF page 005: 26 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
S. Pan

where

�1
2n0
∥Y −X( ˆβ

�
ˆ�A(λ�, λe), ˆeA�

Ah + �)

= argmin

e,�

2 + λ�∥�∥1 + λe∥e∥1
�
.

−√n0e∥2

The selection of hyperparameters is performed adaptively. If the estimated fraction
of corruptions is small, hyperparameters are selected using a cross-validation method
on the target data. Conversely, if the estimated fraction of corruptions is large, hyper-
parameters are chosen based on selected validation data. The adaptive hyperparameter
selection algorithm is detailed in Algorithm 2, where ch denotes the threshold for the
fraction of corruptions, and ˜c2 is used to control the domain shift, ensuring that the
reconstructed signal does not overﬁt the validation data. In the scenarios that the source
and target data exhibit similar domain characteristics, the parameter ˜c2 can be set to
the minimum estimated domain shift among the selected source data. The threshold
ch should be selected based on domain similarity: similar domains (e.g., same can-
cer subtype/region): use a smaller ch (e.g., 5–10%) to mitigate corruption. Dissimilar
domains or high p/n ratio: prefer a larger ch (e.g., 15—25%) to avoid over-ﬁltering.

Algorithm 2 Adaptive Hyperparameter Tuning(AHT)
Require:

Target data (X, Y) and source data {X(Si ), Y(Si )}i∈A, threshold ch, ˜c, fold number k0, selected source
data index A, validation data index v.
Ensure:

Optimal hyperparameters (λ�, λe).
1: if |{ j : ˆeRlasso > ˜c1 log(n)/n}|/n > ch then
2:
Choose
the
parameters
(λ�, λe)
that
minimize
Lv( ˆβ(A, λ�, λe))
+
1000
∗

�
∥ˆβAh −ˆβ(A, λ�, λe)∥1 > ˜c2

�
.

I

3: else
4:
Select (λ�, λe) using k0-fold cross-validation on target data.
5: end if

A thresholding mechanism is applied during the ﬁnal estimation phase to ensure
the exclusion of extraneous variables that lie outside the support of the true signal.
The complete algorithmic implementation of this methodology is formally presented
in Algorithm 3.

Thresholding for noise reduction is a well-documented practice in signal process-
ing; for example, Donoho (1994) introduced "universal thresholds" set at √2 log n for
wavelet shrinkage. When the covariates follow a standard Gaussian distribution and
no prior information about threshold γ1 is available, a feasible choice for threshold γ1
of Algorithm 3 is tn, as provided by Lemma 2.2:

�
log p

�
9ˆσϵ

�
,
(2.4)

tn = (1 + o(1))

+ 12 ˆσϵλt + 3λt + 4ˆσϵλ�+ λ�

n0

123
```

[EXTRACTION_LIMITATION: physical PDF page 006: 22 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Robust Transfer Regression with Corrupted Labels

Algorithm 3 Oracle Robust Transfer Lasso

Require: Target data (X, Y) and source datasets {X(Si ), Y(Si )}i∈Ah ,threshold γ1

Ensure: ˆβoracle, HTγ1( ˆβoracle)

1: Aggregate Estimation on Source Data: Compute the distributed Lasso estimator

�
{X(Si ), Y(Si )}i∈Ah , Ah

�
.

ˆβAh ←EDSL

2: Select hyperparameters by algorithm 2: select v with smallest domain shift,

(λ�, λe) ←AHT(ch, ˜c, k0, Ah, v).

3: Transfer Regression:
ˆβoracle ←ˆβ(Ah, λ�, λe).

4: Hard Thresholding: Apply hard thresholding to obtain

HTγ1( ˆβoracle) ←ˆβoracle.

where ˆσϵ denotes a consistent estimator of σϵ, which is the standard error of the nature
noise; λt denotes the selected penalty in Algorithm 1.

For simplicity in the theoretical analysis and technical proofs, we assume that

n0 = n j = n,
j = 1, . . . , L.

Before delving into the theoretical guarantees of the proposed algorithm, we ﬁrst
introduce several deﬁnitions that will be employed throughout the analysis. Denote

• ¯βAh = �
j∈Ah β(S j)/|Ah|, �Ah = β∗−¯βAh

• ¯Th = S( ¯βAh), T = S(�Ah)
• s�= ∥�Ah∥0, ¯s = ∥¯βAh∥0
• Cmin = λmin
�
X⊤

�

T XT /n

• ¯Cmin = λmin
�
XSv⊤

�

T
XSv

T /n

Deﬁnition 2.1 (Extended Restricted Eigenvalue condition) A matrix A satisﬁes the
extended Restricted Eigenvalue (RE) condition if for any sequences an:

�
log p

1
√n

��Az + √nv
��
2 ≥κl(∥z∥2 + ∥v∥2) + Can

n
,
(2.5)

for all vectors (z, v) and λ > 0 satisfy

���zT c
0

���
1 + λ ∥vEc∥1 ≤3
��zT0
��
1 + 3λ ∥vE∥1 + an,
(2.6)

where T0 = T or T = S(β(Si) + β∗), j ∈Ah, C is a universal constant, E = S(e∗).

123
```

[EXTRACTION_LIMITATION: physical PDF page 007: 28 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
S. Pan

Deﬁnition 2.2 (Mutual incoherence condition) an n × p matrix A satisﬁes mutual
incoherence condition if there exists some γ ∈(0, 1) such that,

j∈T c ∥(A⊤

T AT )−1A⊤

∥(A⊤

¯Th A ¯Th)−1A⊤

max

T a j∥1 ≤1 −γ,
max

¯Tha j∥1 ≤1 −γ,

j∈¯T c

h

where a j is the j-th column of A.

Deﬁnition 2.3 (Normalized columns) We assume that a n× p matrix A has normalized
columns, satisfying

∥a j∥2
√n
≤Kclm,
(2.7)

max
j∈[p]

for some constant Kclm, where a j is the j-th column of A.

The following conditions are required for the asymptotic guarantees:

C1 Assumptions on covariates: The p-dimensional covariates of both the target and

source data are zero-mean sub-Gaussian random vectors sharing a common abso-
lutely continuous distribution. The population covariance matrix �has its smallest
eigenvalueboundedawayfromzeroanditslargesteigenvalueboundedfromabove.
These covariates have normalized columns, and the mean of each column is zero.
Additionally, the design matrix X satisﬁes both the extended restricted eigenvalue
condition and the mutual incoherence condition.
C2 Assumptions on noise: The noises ϵi, ϵ

(S j)
i
, i = 1, ..., n, j = 1, ..., L are zero-
mean Gaussian variables with variance σϵ.
C3 Assumptions on sample size: As n →∞,

�
log p ∨n

n
+ k log(p ∨n)

|Ah|h

n
→0.

C4 Assumptions on signal:

(S j)

j̸ =0 |β∗

min
j:β∗

j| ≥γ1 > 0,
min

|β

j
| ≥γ1 > 0

(S j )

j:β

j
=0

for some constant γ1 > 0.

All these regularity assumptions are sufﬁciently general to apply to many real-world
scenarios.

For Condition C1, the extended Restricted Eigenvalue (RE) conditions can be sat-
isﬁed in the case of Gaussian design; see [26] and [28]. In the context of compressed
sensing, the design matrix can be selected by the user. For other domains, a two-
sample test technique developed in [12] can be employed to verify the distribution
difference of covariates. Given two covariate datasets X and X(Si), the Maximum

123
```

[EXTRACTION_LIMITATION: physical PDF page 008: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Robust Transfer Regression with Corrupted Labels

Mean Discrepancy (MMD) proposed in [12] is deﬁned as:

�
1
n

�

�
F, X, X(Si)�

n
�

n
�

f (Xi) −1

f (X(Si)

MMD

:= sup

i
)

,
(2.8)

n

f ∈F

i=1

i=1

where F represents the unit ball in a reproducing kernel Hilbert space. If the marginal
distributions of the covariates are similar, then the MMD should be small. The mutual
incoherence condition can be satisﬁed if the columns of the covariates are nearly
orthogonal.

Condition C2 holds approximately if the distribution of natural noise is symmetric,
not heavy-tailed, and does not contain outliers. Condition C3 speciﬁes the sample size
requirement for signal recovery. While the true signal may not be sparse, Condition C4
involves a sparse approximation of the true signal. This assumption is not unrealistic;
forexample,inmanyimageprocessingapplications,thegraylevelsofpixelsbelonging
to an object are signiﬁcantly higher than those of background pixels [29].

oracle −β∗and ˆeAh −e∗.

In the following lemma, we provide the l∞bound for ˆβ

Lemma 2.2 Assume conditions (C1)–(C4) hold. Further suppose that

λ�≥2∥X⊤ϵ∥∞

n
,
λe ≥2∥ϵ∥∞
√n
,

then with probability approaching 1 as n →∞,

oracle −β∗∥∞≤E1 + E2 + E3,
(2.9)

∥ˆβ

where

�������

�������
∞

⎛

⎞

�
log p

−1

XSv⊤

¯Th XSv

n
+ 12
1
�¯Cmin
σϵλt + 3

¯Th
n

sign( ¯βAh

E1 =9σϵ Kclm

⎝

⎠

¯Th )

λt

������

������
∞

�
X⊤

�−1
sign(�Ah

E2 =4
1
√Cmin

T XT

σϵλ�+

T )

λ�

n

������

�−1������
L1

�
X⊤

�
log(s�n)
n
×

T XT

∥�∥∞

E3 =

n

�

���
s�log p

�

��

�
k log n

�¯s log p
|Ah|n

4 max
�√s�λ�/λe,
√

k

n
+

+ O

.

n

If additional suppose that ∥�T T ∥L1 = O(1), where �T T is the inverse of �T T , then

123
```

[EXTRACTION_LIMITATION: physical PDF page 009: 73 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
S. Pan

��
log n

�

∥ˆeAh −e∗∥∞= OP

.

n

As a consequence of Lemma 2.2, we may be able to establish the support recovery

oracle, as the following proposition states.

property of ˆβ

Theorem 2.3 Under conditions of Lemma 2.2, it follows that

��
¯s log p

�
s�log p

�
k log n

�

oracle −β∗∥2 + ∥ˆeAh −e∗∥2 = OP

∥ˆβ

|Ah|n + h ∧

n
+

,

n

where s�= ∥¯�Ah∥0 and ¯s = ∥¯βAh∥0. Furthermore,

�
sign

�
HTγ1

�
ˆβ

oracle��

�
→1.

= sign(β∗)

P

If the covariates follow a standard Gaussian design, then

�
sign

�
HTtn

�
ˆβ

oracle��

�
→1.

P

= sign(β∗)

where tn is deﬁned as in (2.4).

From the results of Lemma 2.2 and Proposition 2.3, we observe that the estimation
error comprises three components: the ﬁrst is associated with the source data; the
second involves the domain shift and its estimation error; and the last term represents
the estimation error of the corrupted vector. Theoretical results indicate that if the
sparsity pattern in the source data does not closely resemble that of the target data, s�
and h will be signiﬁcantly larger, potentially leading to negative transfer. In Sect. 2.3,
we will offer an algorithm to make source data selection to ensure small s�and h.

2.3 Robust Transfer Lasso

In many scenarios, knowledge regarding which source data share a similar structure
with the target data is unavailable. Consequently, source data selection becomes a
critical step in transfer regression. Under Condition C4, s�can be regulated by h.
Therefore, it is essential to ensure that the domain shift ∥�( j)∥1 := ∥β∗−β(S j)∥1
of each selected source dataset is small. To estimate ∥�( j)∥1, for j = 1, . . . , L, a

(S j) are
the Lasso estimators of β(S j). However, this method may suffer from signiﬁcant bias.

(S j) −ˆβ

(Rlasso)∥1, where ˆβ

straightforward approach involves computing ∥ˆβ

To mitigate this issue, we ﬁrst estimate β( j) := (β(Si) + β∗)/2 by combining two
datasets:

�
1
2(n0 + n j)

���Y( j) −X( j)β −�n0 + n je
���
2

( j), ˆe( j)) = argmin

( ˆβ

2

e,β

123
```

[EXTRACTION_LIMITATION: physical PDF page 010: 36 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
Robust Transfer Regression with Corrupted Labels

�
,
(2.10)

+λ( j)

β ∥β∥1 + λ( j)

e ∥e∥1

where

�
Y(Si)

�
,
X( j) =

�
X(Si)

�
.

Y( j) =

Y

X

���ˆβ
( j) −ˆβ

(S j)���

We then estimate ∥�( j)∥1 by ˆh j := 2

1. By merging two datasets, the

(S j) −
ˆβ

estimation bias can be reduced due to the larger sample size, compared to ∥ˆβ

(Rlasso)∥1. This allows us to propose the Source Data Selection (SDS) algorithm 4.

Algorithm 4 Source Data Selection (SDS)
Require:

Target data (X, Y) and source data {X(Si ), Y(Si )}i∈A, h, A
Ensure:

ˆAh, validation dataset ˆv
1: Select Source Data with Small Domain Shift:

�
j ∈A | ˆh j is among the smallest A values

�
∩{ j ∈A : ˆh j ≤h}.

ˆAh ←

2: Select Validation Dataset:
ˆv ←arg min

1≤j≤L
ˆh j.

The performance of the robust transfer Lasso algorithm is sensitive to hyper-
parameters. To address this, we select a validation dataset during the source data
selection procedure for tuning these parameters. The detailed robust transfer Lasso
(RTL) algorithm is outlined in Algorithm 5.

Without prior information about γ1, a possible choice of γ1 in the step 5 of algorithm
5 is tn deﬁned as in (2.4).

Lemma 2.3 Under conditions C1–C4, further suppose that

β
≥1

n ∥X⊤ϵ∥∞+ 1

λ( j)

n ∥X(S j)⊤ϵ(S j)∥∞,

�
∥X∥∞+ ∥X(S j)∥∞

�
∥�(S j)∥1,

e
≥
2
√n ∥ϵ∥∞+
1
2√n

λ( j)

then,

�

�
log p

�

�
log(np)

�
log p

|ˆh j −∥�( j)∥1| = OP

n
∥�(S j)∥1 + s j,0

s j,0 ∨k

,

log n

n

for j = 1, ..., L, where �(S j) = β(S j) −β∗and s j,0 = ∥�(S j)∥0.

123
```

[EXTRACTION_LIMITATION: physical PDF page 011: 26 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
S. Pan

Algorithm 5 Robust Transfer Lasso Algorithm
Require:

(X, Y), {X(Si ), Y(Si )}i∈[L], threshold γ1
Ensure:

ˆ
Ah
γ1 )
1: Source Data Selection: Perform source data selection:

ˆβRTL,
HT ( ˆβ

�
{X(Si ), Y(Si )}i∈[L] ∪(X, Y)

�
.

( ˆAh, ˆv) ←SDS

2: Aggregate Estimation on Source Data: Compute the distributed Lasso estimator:

�
{X(Si ), Y(Si )}i∈ˆ
Ah , ˆAh

�
.

ˆβ D( ˆ
Ah) ←EDSL

3: Select hyperparameters by algorithm 2:

(λ�, λe) ←AHT(ch, ˜c, k0, ˆAh, ˆv).

4: Transfer Regression: Using (2.3),

ˆβRTL ←ˆβ( ˆAh, λ�, λe).

5: Hard Thresholding: Apply hard thresholding to obtain

HTγ1( ˆβRTL) ←ˆβRTL.

The theoretical results of Lemma 2.3 indicate that the estimation error associated
with domain shift is inﬂuenced by both the corruption fraction and the true domain
shift. Given prior knowledge of the corruption fraction, we recommend selecting a
relatively large value of h in Algorithm 4 to mitigate these effects.

Theorem 2.4 Assume that the conditions of Proposition 2.3 hold. Then,

�
ˆAh ⊂Ah

�
→1,

P

and on the event {| ˆAh| > 1}, it holds with probability approaching 1 as n →∞,

⎛

�
�
�
�¯s ˆAh log p

�
s

⎞

�
k log n

ˆAh
�log p
n
+

RTL −β∗∥2 +∥ˆe

⎜⎝

⎟⎠,

ˆAh −e∗∥2 ≤C

∥ˆβ

+ h ∧

| ˆAh|n

n

���
�

j∈ˆAh β(S j)���

0 and s
ˆAh
�
=
����
�

for some universal constant C, where ¯s ˆAh
=

����
0
. Furthermore,

β(S j )

| ˆAh| −β∗

j∈ˆAh

�
sign

�
HTγ1

�
ˆβ

RTL��

�
→1.

= sign(β∗)

P

123
```

[EXTRACTION_LIMITATION: physical PDF page 012: 38 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
Robust Transfer Regression with Corrupted Labels

Fig. 1 Sparse signals reconstruction from corrupted measurements of Scenario 1, for r = 10%

If the covariates follow a standard Gaussian design, then

�
sign

�
HTtn

�
ˆβ

RTL��

�
→1.

= sign(β∗)

P

where tn is deﬁned as in (2.4).

3 Simulation Studies

In this section, we present simulations that illustrate the robustness and effectiveness of
our proposed method for recovering a sparse signal from corrupted compressive sam-
ples. For comparison, we evaluate our method against several established techniques,
including Lasso [32], robust Lasso (Rlasso) [26], and Transfer Lasso [20].

Senario 1: The target data are generated based on a synthetic 12-sparse signal
with p = 400 features and n = 100 observations, as depicted in Fig. 1. Corruption
is introduced following a uniform distribution scenario0.5, 1], with the fraction of
corruptions r = k/n varying from 10% to 90% across simulations. All noise in both
target and source datasets is generated according to a normal distribution N(0, 0.01).

123
```

[EXTRACTION_LIMITATION: physical PDF page 013: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 014

```text
S. Pan

Speciﬁcally, the source data are generated as follows:

(S j)
i
= X

(S j)
i
β(S j) + ϵ

(S j)
i
,
i = 1, . . . , n j,
j = 1, . . . , L,
(3.1)

Y

with n j = 100, j = 1, ..., L, and ∥β(S j)∥0 = 12U + (1 −U)20, where U is a
binomial variable such that P(U = 1) = 1 −1

L . The common structure, deﬁned as

(S j)

j
= β∗

the cardinality of the set { j : β

j̸ = 0}, varies from 4 to 12. Additionally, �j,
for j = 1, . . . , L, varies within the range [2, 24]. All sensing matrices are generated
using a zero-mean Gaussian distribution with covariance matrix I/√n.

(S j)
i
and ϵi follow N(0, 0.1).

Scenario 2: All settings are the same as Scenario 1 except the Natural noises ϵ

Scenario 3: The signal settings match Scenario 1. The corruptions are introduced
via:

Yi = X⊤

i β∗+ |�X⊤

i �β| + εi,
i = 1, . . . , n0,

where

• �Xi ∼N(0, 16Ip) (standard Gaussian with variance 16);
• �β is a sparse vector with 24 nonzero entries;
• Xi and X
(S j)
i
are generated from a Gaussian distribution with zero mean and
covariance matrix:

⎛

⎞

1 0.5

⎜⎜⎜⎜⎜⎜⎜⎜⎜⎝

0.5 ... ...
0
... ... ...

⎟⎟⎟⎟⎟⎟⎟⎟⎟⎠

�=

;
(3.2)

... ... ...
0
0.5 1 0.5
0.5 1

400×400

• Natural noises ϵ
(S j)
i
and ϵi follow N(0, 1).

Scenario 4: Signal settings align with Scenario 1. Corruptions are generated from a
uniform distribution U[5, 15]. The covariate matrix is constructed via:

• A Gaussian copula with 2p-dimensional dependence parameter ρ = 0.3 for all
pairs;
• Marginal distributions set to N(0, 1);
• Natural noises ϵ
(S j)
i
and ϵi drawn from N(0, 0.1).

The optimization problems described in Algorithms 1–5 and Rlasso are convex
and can be solved using the Alternating Direction Method of Multipliers (ADMM)
[6], coordinate descent, or interior-point methods [5]. For implementing the Lasso
method, we utilize the well-established R package glmnet. The hyperparameters for
the Lasso method are selected via cross-validation. In the case of the Rlasso method,

123
```

[EXTRACTION_LIMITATION: physical PDF page 014: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
Robust Transfer Regression with Corrupted Labels

Fig. 2 Sparse signals reconstruction from corrupted measurements of Scenario 1, for r = 30%

hyperparameter selection is guided by recommendations from [26]. Additionally, the
implementation of the Transfer Lasso method is based on the code provided in [20].
The R code to reproduce the simulation results is available at https://github.com/
Sheng-Pan/Robust-transfer-regression-with-corrupted-labels.

The reconstruction of sparse signals using various methodologies is illustrated in
Figs. 1 and 2. It is observed that the Lasso method becomes ineffective upon the
introduction of corrupted data, while our proposed approach maintains robustness
even at high levels of corruption. In Fig. 3, the performance evaluation is conducted
through the mean performance signal-to-error ratio (SER) [dB] obtained from 500
simulations. The SER [dB] is deﬁned as:

�
�p
i=1(β∗

�

i )2
�p
i=1( ˆβi −β∗

SER(β∗, ˆβ)[dB] = 10 log10

,
(3.3)

i )2

where ˆβ denotes a reconstructed signal. Higher SER values indicate superior per-
formance. Table 1 reports the L2 error across 500 simulation runs. Remarkably, our
method demonstrates consistent superiority across all tested scenarios. Speciﬁcally,
in contexts with a minimal fraction of corruption, our approach achieves SER values
comparable to those of the oracle case.

123
```

[EXTRACTION_LIMITATION: physical PDF page 015: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 016

```text
S. Pan

Fig. 3 Sparse signals reconstruction from corrupted measurements, for r varying from 10% to 90%. TL
denotes Transfer Lasso, RTL denotes Robust Transfer Lasso, ORTL denotes Oracle Robust Transfer Lasso

Table 1 MSE performance
across methods and scenarios
Scenario
r
Lasso
Rlasso
TL
RTL
ORTL

1
0.1
6.80
4.33
3.88
0.18
0.11

1
0.3
10.41
10.21
6.32
1.61
0.24

1
0.6
11.54
18.92
6.93
4.65
1.92

2
0.1
7.51
5.94
4.27
1.09
0.59

2
0.3
11.24
10.53
6.64
2.41
0.96

2
0.6
11.39
18.99
6.74
4.45
2.32

3
0.1
13.65
22.17
11.18
2.66
1.91

3
0.3
15.22
46.84
12.60
2.56
2.25

3
0.6
15.87
73.71
12.60
2.78
2.28

4
0.1
0.70
0.63
0.83
0.13
0.12

4
0.3
1.89
1.37
12.57
0.30
0.19

4
0.6
11.39
18.99
6.74
4.45
2.32

Lower values indicate better performance. TL denotes Transfer Lasso,
RTL denotes Robust Transfer lasso, ORTL denotes Oracle Robust
Transfer lasso

123
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 016: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 017

```text
Robust Transfer Regression with Corrupted Labels

Fig. 4 The true domain shift of selected source data with minimum domain shift

Furthermore, we conduct simulations evaluating Algorithm 4’s ability to iden-
tify optimal source datasets. Figures 4 and 5 illustrate the true domain shift of the
selected source data with the smallest estimated domain shift under scenarios 3 and 4,
based on 200 simulation runs. We compare our method against two approaches: the

S j ∥1, and the transfer learning method based
on marginal statistics developed in [20]. The results show that the selection accu-
racy of our method remains stable even in high fraction of corruptions. This ability
to effectively select source data with small domain shift is one of the key reasons
why our proposed algorithm performs well, even in the presence of a high fraction of
corruptions.

Rlasso −ˆβ

naive method, deﬁned as ∥ˆβ

4 Analysis of MGMT Methylation and Gene Expression in GBM

Glioblastoma(GBM) is a highly aggressive brain tumor with limited treatment options,
characterized by rapid proliferation, diffuse inﬁltration, and resistance to therapy.
O6-methylguanine-DNA methyltransferase (MGMT) methylation plays a pivotal role
not only in predicting response to chemotherapy but also in guiding personalized
treatment strategies and informing prognosis of GBM. In the ﬁeld of bioinformat-
ics, numerous studies have explored the relationship between DNA methylation and
gene expression, including comprehensive analyses such as those reported by [17].
By employing transfer learning techniques, we aim to analyze the complex inter-
play between MGMT methylation and gene expression of GBM patients, leveraging

123
```

## PDF Page 018

```text
S. Pan

Fig. 5 The true domain shift of selected source data with minimum domain shift

the comprehensive datasets available from the Genotype-Tissue Expression (GTEx)
project and The Cancer Genome Atlas(TCGA) data. The TCGA glioblastoma cohort
is selected as the target dataset, while the GDC TCGA glioblastoma cohort is selected
as source data 1 and the TCGA lower-grade glioma and glioblastoma cohorts is chosen
as source data 2. All datasets can be downloaded from the Xena Browser platform at
https://xenabrowser.net/datapages/.

The study begins with differential gene analysis, by leveraging normal brain sample
data from GTEx and cancer brain sample data from TCGA. These repositories provide
invaluableresourcesbyofferinglarge-scalegenomicandtranscriptomicproﬁlesacross
diverse healthy and pathological tissue samples. After differential gene analysis, the
samples without genetic testing data will be excluded from analysis. The data pre-
processing ﬂowchart is detailed in Fig. 6.

The MGMT methylation data for the target dataset are incomplete, and we treat this
incompleteness as corrupted data within our model. In contrast, MGMT methylation
data for the two source datasets are nearly complete. For feature selection, two genes,
"FBN2" and "SNX31" were selected by both the target dataset and source 1, while
no common selected genes were shared between the target dataset and Source 2. The
reason maybe source 2 contains also low-grade glioma. So only source 1 is selected
for transfer regression.

Unlike in simulations, there is no objective measure for identiﬁcation accuracy in
real-world scenarios. To indirectly address this issue, we perform a prediction eval-
uation based on 10-fold cross-validation. The prediction MSEs are 0.083(proposed),
0.157(Rlasso), 0.523(Lasso), 0.517(Transfer Lasso).

123
```

## PDF Page 019

```text
Robust Transfer Regression with Corrupted Labels

Fig. 6 Flowchart of data preprocessing

The selected genes are presented in Fig. 7. We conducted a Gene Ontology (GO)
enrichment analysis on the results obtained from the Robust Transfer Lasso method
to identify the biological processes in GBM that are signiﬁcantly associated with
differentially expressed genes. The ﬁndings, illustrated in Fig. 8, highlight the top-
enriched GO terms, complete with their corresponding p-values and the number of
genes involved in each category. Notably, several pathways related to astrocytes were
identiﬁed, which have been historically linked to GBM. These include processes such
as astrocyte development and differentiation [2, 31]. Other processes, such as the cell
surface receptor protein serine/threonine kinase signaling pathway, have also been
reported in historical studies related to cancer [25].

5 Discussion

We propose an interpretable transfer learning framework for addressing potential cor-
rupted labels, which can also be extended to handle missing label scenarios. Both

123
```

## PDF Page 020

```text
S. Pan

Fig. 7 Selected genes

Fig. 8 GO enrichment analysis

123
```

## PDF Page 021

```text
Robust Transfer Regression with Corrupted Labels

theoretical analysis and simulation experiments demonstrate that our method out-
performs conventional approaches that rely solely on target data, highlighting its
robustness and effectiveness in practical applications.

To address data privacy concerns in distributed computing scenarios, the proposed
source data selection algorithm can be extended to a distributed implementation by
leveraging the methodological frameworks developed by [16] and [35].

There are also limitations to our approach. Theoretical results indicate that when
the domain of all the source data differs signiﬁcantly from that of the target data, and
concurrently the fraction of corruption is substantial, our method may fail to effectively
leverage information from the source data to enhance the estimation of the target data.
This means that under conditions where the source and target data domains are not
closely aligned, and the level of corruption is severe, the ability of our method to
improve target data estimation by borrowing strength from the source data may be
compromised.

Several promising directions exist for extending this work in the future. First, in
real-world datasets, corruption often affects not only labels but also predictors, which
necessitates the development of methods to simultaneously address both types of cor-
ruption. While our current framework assumes that all source data are “clean”, this
assumption may not hold in certain real-world applications. To address this limitation,
outlier detection techniques could be integrated into the preprocessing phase to iden-
tify and mitigate potential contamination in the source data before applying transfer
regression. Additionally, future research could explore adaptive weighting schemes to
dynamically balance the contributions of source and target data, particularly in scenar-
ios where the quality of source data varies signiﬁcantly. Finally, extending the proposed
framework to handle nonlinear relationships could further broaden its applicability to
complex real-world problems.

6 Appendix

6.1 Sketch of Proof of Theorem 2.3

We begin by proving the following result in Lemma 6.3:

��
¯s log p

�
s�log p

�
k log n

�

∥ˆ�Ah −�Ah∥2 + ∥ˆeAh −e∗∥2 = OP

|Ah|n +

n
+

.

n

(6.1)

This result provides an upper bound on the estimation error of ˆ�Ah and ˆeAh. To derive
the convergence rate shown in (6.1), we need to establish the following bound:

123
```

[EXTRACTION_LIMITATION: physical PDF page 021: 9 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 022

```text
S. Pan

�¯s log p
|Ah|n

�
,
(6.2)

1
n ∥X( ˆβ

Ah −¯βAh)∥2

2 = OP

which is proven in Lemma 6.2. This step ensures that the prediction error of the

Ah converges at the desired rate. The proof of (6.2) relies on
the L1 and L2 convergence rates of �β(t) −¯βAh, which are established in Lemma 6.1.
Finally, in the proof of Theorem 2.3, we show that:

estimated coefﬁcients ˆβ

��
¯s log p

�

�
k log n

∥ˆ�Ah −�Ah∥2 + ∥ˆeAh −e∗∥2 = OP

|Ah|n + h +

.
(6.3)

n

By combining the results from (6.1), (6.2), and (6.3), we derive the ﬁnal convergence
rate stated in Theorem 2.3. This completes the proof.

6.2 Proof of Main Results

Denote

�
1
|Ah|

�

�

�
Lv(β,�β(t)) = Lv(β) +

∇L j(�β(t)) −∇Lv(�β(t)), β

,
(6.4)

j∈Ah

Ah. The
following lemma extends theoretical results from distributed Lasso to scenarios where
the coefﬁcients of each dataset may differ, directly leveraging results from [35].

where �β(t) represents the estimated parameter vector at the t-th iteration for ˆβ

Lemma 6.1 Under conditions C1–C2, for sufﬁciently large t, with probability at least
1 −2x, we have

�
log(p/x)

����β(t) −¯βAh���
1 ≤49¯sσϵ

|Ah|n
,

�
log(p/x)

����β(t) −¯βAh���
2 ≤13¯sσϵ

|Ah|n
.

Furthermore, with probability approaching 1, it holds that

������

������
∞

�

1
|Ah|

∇L j(�β(t)) −∇Lv(�β(t))

j∈Ah

������

������
∞

�
log(2p)

�

1
|Ah|

+ log(np)

∇L j( ¯βAh)

n
∥¯βAh −�β(t)∥1

≤

n

j∈Ah

�log(np)
n

�2/3
∥¯βAh −�β(t)∥2

+ C

1,

123
```

[EXTRACTION_LIMITATION: physical PDF page 022: 66 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 022. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 023

```text
Robust Transfer Regression with Corrupted Labels

for some universal constant C.

Proof By applying Theorem 6 of [35], we obtain that with probability at least 1−2x,

�
log(p/x)

��
log(2p/x)

�t
∥�β(0) −¯β

����β(t) −¯β
Ah���

1 ≤48¯sσϵ∥diag(�)∥∞
∥ˆ�∥∞

Ah∥1,

|Ah|n
+ C

n

�
log(p/x)

��
log(2p/x)

�t
∥�β(0) −¯β

����β(t) −¯β
Ah���

Ah∥2,

2 ≤12¯sσϵ

|Ah|n
+ C

n

which implies the ﬁrst inequality for large enough t. By Theorem 9.3 in [10],

��
log p

�

∥ˆ�−�∥∞= OP

,

n

which completes the proof of ﬁrst part. The second part is a direct consequence of
Lemma 8 in [35].
⊓⊔

Lemma 6.2 Assume conditions C1–C4 hold. Then, for sufﬁciently large t,

�¯s log(p)
|Ah|n

�
,
(6.5)

1
n ∥X( ˆβ

Ah −¯βAh)∥2

2 = OP

where ¯s = ∥¯βAh∥0.

Proof By Theorem 9.3 in [10],

��
log p

�

∥ˆ�−�∥∞= OP

.
(6.6)

n

Ah −¯βAh, under condition C1, by Lemma 6.1 and (6.6), it holds that

Denote Z = ˆβ

2 = Z⊤�Z + Z⊤�
ˆ�−�

�
Z

1
n ∥X( ˆβ

Ah −¯βAh)∥2

2 +
���ˆ�−�
���
∞∥Z∥2

≤λmax(�)∥Z∥2

1

(6.7)

�

�
log p

�

¯s log(p)

|Ah|n + ¯s2 log(p)

= OP

.

|Ah|n

n

By the deﬁnition of Ah, it holds that under condition C4

∥�(S j)∥0 ≤γ −1

1
h,
j ∈Ah.

Thus ¯s ≤γ −1

1
|Ah|h. By condition C3, we have that

�
log p

�
¯s log(p)

�
.

¯s2 log(p)

n
= o

|Ah|n

|Ah|n

123
```

[EXTRACTION_LIMITATION: physical PDF page 023: 59 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 023. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 024

```text
S. Pan

By (6.7), the proof is completed.
⊓⊔

Lemma 6.3 Assume conditions C1–C2 hold. Further suppose that

1
n ∥Xϵ∥∞≤λ�

2
and
1
√n ∥ϵ∥∞≤λe

2 ,

then

��
¯s log p

�
s�log p

�
k log n

�

∥ˆ�Ah −�Ah∥2 + ∥ˆeAh −e∗∥2 = OP

|Ah|n +

n
+

.

n

(6.8)

Proof By the deﬁnition of ˆ�Ah and ˆeAh,

���Y −X ˆβ
Ah −X ˆ�Ah −√n ˆeAh

���
2

1
2n

2

���ˆ�Ah
���
1 + λe
���ˆeAh
���
1

+ λ�

(6.9)

���Y −X ˆβ
Ah −X�Ah −√ne∗���

≤1

2

2n

2

����Ah
���
1 + λe
��e∗��
1 .

+ λ�

Deﬁne z = ˆ�Ah −�Ah and v = ˆeAh −e∗, it holds that:

���Y −X ˆβ
Ah −X ˆ�Ah −√ne∗���

2 =
���Y −X ˆβ
Ah −X�Ah −√ne∗���

2

2

2 +
��Xz + √nv
��2
2

Ah −X�Ah −√ne∗, Xz + √nv⟩. (6.10)

−2⟨Y −X ˆβ

Moreover,

����Ah
���
1 −
����
��
1 =
����Ah
���
1 −
����Ah + z
���
1

����Ah
���
1 −
����Ah + zT
���
1 −∥zT c∥1

=

≤∥zT ∥1 −∥zT c∥1 ,

where T = S(�Ah), similarly,

���ˆeAh
���
1 ≤∥vE∥1 −∥vEc∥1 ,

∥e∥1 −

123
```

[EXTRACTION_LIMITATION: physical PDF page 024: 119 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 025

```text
Robust Transfer Regression with Corrupted Labels

where E = S(e∗). Combining these pieces together yields:

1
2n ∥Xz + √nv∥2
2 ≤1
n ⟨Y −X ˆβ

Ah −X�Ah −√ne∗, Xz + √nv⟩

+ λ�(∥zT ∥1 −∥zT c∥1) + λe(∥vE∥1 −∥vEc∥1)

≤1

n ∥X⊤ϵ∥∞∥z∥1 + 1
√n ∥ϵ∥∞∥v∥1

4n ∥Xz + √nv∥2
2 + 1
n ∥X( ¯βAh −ˆβ

+ 1

Ah)∥2

2

(6.11)

+ λ�(∥zT ∥1 −∥zT c∥1) + λe(∥vE∥1 −∥vEc∥1)

�1
n ∥X⊤ϵ∥∞+ λ�

�
∥zT ∥1 −

�
λ�−1

�
∥zT c∥1

n ∥X⊤ϵ∥∞

≤

4n ∥Xz + √nv∥2
2 + 1
n ∥X( ¯βAh −ˆβ

+ 1

Ah)∥2

2

�1
√n ∥ϵ∥∞+ λe

�
∥vE∥1 −

�
λe −1
√n ∥ϵ∥∞

�
∥vEc∥1,

+

the second inequality holds by the fact that ⟨a, b⟩≤2∥a∥2

2/c + ∥b∥2
2/2c for every
c > 0. By the choice of λ�and λe and Lemma 6.2, with probability approaching 1 as
n →∞, it holds that,

1
4n ∥Xz + √nv∥2
2 ≤3
2λ�∥zT ∥1 −1
2λ�∥zT c∥1 + 3
2λe∥vE∥1 −1
2λe∥vEc∥1

+ 1

Ah)∥2

n ∥X( ¯βAh −ˆβ

2

(6.12)

≤3

2λ�∥zT ∥1 −1
2λ�∥zT c∥1 + 3
2λe∥vE∥1 −1
2λe∥vEc∥1

+ C ¯s log p

|Ah|n ,

for some universal constant C. Then we have that with probability approaching 1 as
n →∞,

λ�∥z∥1 ≤4λ�∥zT ∥1 + 3λe∥vE∥1 + C ¯s log p

|Ah|n

(6.13)

√

≤4√s�λ�∥z∥2 + 3

kλe∥vE∥2 + C ¯s log p

|Ah|n .

By the extend RE condition C1,

�
log p

1
4n ∥Xz + √nv∥2
2 ≥κ2
l (∥z∥2 + ∥f ∥2)2 + C ¯s log p

n
.

|Ah|n

123
```

[EXTRACTION_LIMITATION: physical PDF page 025: 23 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 026

```text
S. Pan

Hence, with probability approaching 1 as n →∞,

�¯s log p
|Ah|n

�

l (∥z∥2 + ∥v∥2)2 ≤4λ�∥zT ∥1 + 4λe∥vS∥1 + O

κ2

�¯s log p
|Ah|n

�
.

√s�∥z∥2 + 4λe

√

≤4λ�

k∥v∥2 + O

Thus

�
max

�¯s log p
|Ah|n

��
.

�
λ�

�
+ O

√s�, λe

√

∥z∥2 + ∥v∥2 ≤4κ−2

k

l

Notice that under conditions C1 and C2, it holds with probability to 1 that,

�
log p

∥Xϵ∥∞

n
≤2σϵ Kclm

n
,

�
log n

∥ϵ∥∞
√n
≤2σϵ

n
,

which completes our proof.
⊓⊔

Lemma 6.4 Assume conditions C1–C4 hold, then for large enough t, it holds with
probability approaching 1 as n →∞,

�������

�������
∞

⎛

⎞

�
log p

−1

XSv⊤

¯Th XSv

���ˆβ
Ah −¯β

Ah���

n
+ 4
1
�¯Cmin
σϵλt +

¯Th
n

⎝

⎠

sign( ¯β

Ah)

∞≤3σϵ Kclm

λt,

where ˆ�Sv = XSv⊤XSv/n, and

⎛

⎞

XSv⊤

¯Th XSv

¯Th
n

¯Cmin := λmin

⎝

⎠.

Proof By the zero-subgradient conditions, at the t-th iteration, it holds that

�

−1

n XSv⊤(YSv −XSv ¯βAh) +
1
|Ah|

∇L j(�β(t)) −∇Lv(�β(t)) + λt ¯z = 0,

j∈Ah

(6.14)

where

�

�

1
|Ah|

∇L j(�β(t)) −∇Lv(�β(t)) = −1

1
n XS j⊤(Y(S j) −X(S j) ˆβ

(t))

|Ah|

j∈Ah

j∈Ah

+ 1

n XSv⊤(YSv −XSv ˆβ

(t)),

123
```

[EXTRACTION_LIMITATION: physical PDF page 026: 47 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 026. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 027

```text
Robust Transfer Regression with Corrupted Labels

and ¯z ∈∂∥β∥1 is a subgradient. Denote ¯Th as the support set of ¯βAh. We use the
primal-dual witness method [34]:

(i) Set �β(t)

h = 0;

¯T c

(ii) Determine �β(t)

¯Th , ¯z by solving (6.14);
(iii) Check whether or not the strict dual feasibility condition ∥¯z ¯T c

h ∥∞< 1 holds.
Writing the zero-subgradient conditions 6.14 in block matrix form, we obtain

⎡

�
1
|Ah|

�
j∈Ah ∇L j(�β(t)) −∇Lv(�β(t)�

⎤

⎡

⎤

�β(t)
¯Th −¯βAh

XSv⊤

¯Th ϵSv +

1
n D

¯Th

⎦−1

⎢⎣

⎥⎦

⎣

�
1
|Ah|

�
j∈Ah ∇L j(�β(t)) −∇Lv(�β(t)�

n

XSv⊤

¯T c ϵSv +

0

⎡

⎤

�0

�

¯z ¯Th

⎣

⎦=

+ λt

,

¯z ¯T c

0

h

where

⎡

⎤

XSv⊤

¯Th XSv

¯Th XSv⊤

¯Th XSv

¯T c

⎣

h
XSv⊤

⎦.

D =

¯Th XSv

h XSv⊤

h XSv

¯T c

¯T c

¯T c

h

By [33], under absolutely continuous distribution condition C1, the solution for �β(t)

is unique. Under absolutely continuous distribution condition C1 and the condition
that �has minimum eigenvalue bounded from 0(C1), XSv⊤

¯Th XSv

¯Th is invertible and
satisﬁes

⎛

⎞

XSv⊤

¯Th XSv

¯Th
n

¯Cmin := λmin

⎝

⎠> 0,

Solving the vector �β(t)

¯Th −¯βAh

¯Th yields,

⎛

⎞

⎛

⎞

−1 XSv⊤

−1

XSv⊤

¯Th XSv

XSv⊤

¯Th XSv

¯Th ϵSv

�β(t)
¯Th −¯βAh

¯Th
n

¯Th
n

sign( ¯βAh

⎝

⎠

⎝

⎠

¯Th =

n
−λt

¯Th )

⎛

⎞

⎛

⎞

−1

XSv⊤

¯Th XSv

�

¯Th
n

1
n

⎝1

⎝

⎠

∇L j(�β(t)) −∇Lv(�β(t))

⎠.

+

|Ah|

j∈Ah

(6.15)

123
```

[EXTRACTION_LIMITATION: physical PDF page 027: 22 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 027. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 028

```text
S. Pan

Solving the vector ¯zT c yields,

�1
n XSv⊤

XSv⊤

h XSv

�
�β(t)
¯Th −¯βAh

�

¯zT c = 1

¯T c

¯Th
n

h ϵSv −

¯Th

λt

¯T c

⎛

⎞

�

�

−1

⎝1

∇L j(�β(t)) −∇Lv(�β(t))

⎠

n

|Ah|

j∈Ah

(6.16)

�ϵSv

�

= Bsign( ¯βAh

¯Th ) + XSv⊤

h (I −�XT )

¯T c

λtn

⎛

⎞

�

+
1
nλt

⎝1

∇L j(�β(t)) −∇Lv(�β(t))

⎠,

|Ah|

j∈Ah

�
XSv⊤

�−1
, �XT = XSv

�
XSv⊤

�−1
XSv⊤

where B = XSv⊤

h XSv

¯Th XSv

¯Th XSv

¯Th . According to

¯T c

¯Th

¯Th

¯Th

¯Th

the proof of Theorem 11.3 in [13] and under Condition C1, we have:

∥Bsign( ¯β

(t)

¯Th )∥∞< 1,
����
1
nλt

�ϵSv

�����
∞

(6.17)

XS⊤

P−→0.

v
¯T c

h (I −�XT )

λtn

By Lemma 6.1, it holds with probability approaching 1 as n →∞that:

������

������
∞

������

������
∞

�

�

1
|Ah|

1
|Ah|

∇L j(�β(t)) −∇Lv(�β(t))

∇L j( ¯βAh)

≤

j∈Ah

j∈Ah

�
log(2p)

+ log(np)

n
∥¯βAh −�β(t)∥1

n

�log(np)
n

�2/3
∥¯βAh −�β(t)∥2

+ C

1,

(6.18)

for some universal constant C. By Lemma 6.1,

⎛

�
log p
|Ah|n +

�t+1⎞

�

�
log p

∥�β(t) −¯βAh∥1 = OP

⎝¯s

¯s

⎠,

n

��
log p

�
.

thus, by Condition C3, the last two terms in (6.18) are oP

n

123
```

[EXTRACTION_LIMITATION: physical PDF page 028: 71 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 028. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 029

```text
Robust Transfer Regression with Corrupted Labels

Notice that under conditions C1 and C2, it holds with probability to 1 that,

�
log p

∥X⊤ϵ∥∞

n
≤2σϵ Kclm

n
,

thus

������

������
∞

�
log p

�

1
|Ah|

∇L j( ¯βAh)

≤2σϵ Kclm

n
.
(6.19)

j∈Ah

Therefore, we have with probability approaching 1 as n →∞:

������

������
∞

�
log p

�

1
|Ah|

∇L j(�β(t)) −∇Lv(�β(t))

≤3σϵ Kclm

n
.
(6.20)

j∈Ah

By (6.16), (6.17), and (6.20), under condition C3, we have that with probability
approach 1 as n →∞,

∥z(�)

T c ∥∞< 1.

By the proof of Theorem 11.3 in [13], under condition C1 and C2, with probability at
least 1 −2 exp{−c2λ2

t n} for some constant c2,

�������

�������
∞

⎛

⎞

−1 XSv⊤

⎛

⎞

−1

XSv⊤

¯Th XSv

¯Th ϵSv

XSv⊤

¯Th XSv

¯Th
n

¯Th
n

sign( ¯βAh

⎝

⎠

n
−λt

⎝

⎠

¯Th )

�������

�������
∞

(6.21)

⎛

⎞

−1

XSv⊤

¯Th XSv

≤4
1
�¯Cmin
σϵλt +

¯Th
n

sign( ¯βAh

⎝

⎠

¯Th )

λt.

Combining (6.15), (6.19) , (6.21), we have that with probability approaching 1 as
n →∞,

�
log p

n
+ 4
1
�¯Cmin
σϵλt

∥�β(t) −¯βAh∥∞≤3σϵ Kclm

�������

�������
∞

⎛

⎞

−1

(6.22)

XSv⊤

¯Th XSv

¯Th
n

sign( ¯βAh

+

⎝

⎠

¯Th )

λt.

⊓⊔

123
```

[EXTRACTION_LIMITATION: physical PDF page 029: 78 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 029. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 030

```text
S. Pan

Proof of Lemma 2.2 According to the zero-subgradient conditions, we have:

−1

Ah −X ˆ�Ah −√n ˆeAh) + λ�z(�) = 0,

n X⊤(Y −X ˆβ

(6.23)

−1
√n (Y −X ˆβ

Ah −X ˆ�Ah −√n ˆeAh) + λez(e) = 0,

where z(e) ∈∂∥e∥1 and z(�) ∈∂∥�∥1 are subgradients. Denote T and E be the
support sets of �Ah and e∗, respectively. We apply the primal-dual witness method
[34] as follows:

(i) Set ˆ�Ah

T c = 0, ˆeAh

Ec = 0;
(ii) Determine ˆeAh

T , z(�) by solving (6.23);
(iii) Check whether the strict dual feasibility conditions ∥z(e)

E , z(e), ˆ�Ah

Ec∥∞< 1 and ∥z(�)

T c ∥∞< 1
hold.

Rewriting the zero-subgradient conditions (6.23) in block matrix form yields:

�
z(�)

�

�ˆ�Ah
T
−�Ah

�
−1

�X⊤
T (ϵ + T ) + (�eAh −e∗)
X⊤

�
+ λ�

�0
0

�
.

1
n Q

T
0

T
z(�)

=

T c(ϵ + T ) + (�eAh −e∗)

n

T c

Similarly for the e terms:

�
TE + XET ( ˆ�Ah

�

�
z(e)

�

�
�eAh
E
−e∗

�
−1
√n

�0
0

�
,

T
−�Ah

T ) + ϵE
TEc + XEcT ( ˆ�Ah

E
0

+ λe

E
z(e)

=

T
−�Ah

T ) + ϵEc

Ec

where

�X⊤
T XT X⊤

�
,
T = X( ˆβ

T XT c
X⊤

Ah −¯βAh).

Q =

T XT c X⊤

T cXT c

By[33],underabsolutelycontinuousdistributionconditionC1,thesolutionfor ˆ�Ah
is unique. Under absolutely continuous distribution condition C1 and the condition
that �has minimum eigenvalue bounded from 0(C1), X⊤

T XT is invertible, satisfying

�
X⊤

�

T XT

Cmin := λmin

> 0.

n

Solving the vectors ˆ�Ah

T
−�Ah

T
and ˆeAh

E
−e∗

E results in:

123
```

[EXTRACTION_LIMITATION: physical PDF page 030: 47 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 030. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 031

```text
Robust Transfer Regression with Corrupted Labels

�
X⊤

�−1 X⊤
T (ϵ + T )

�
X⊤

�−1
sign(�Ah

T XT

T XT

ˆ�Ah

T
−�Ah

T
=

n
−λ�

T )

n

n

�
X⊤

�−1 1
n X⊤

T XT

(6.24)

+

T (�eAh −e∗),

n

E = 1
√n TE + 1
√n XET ( ˆ�Ah

T ) + 1
√n ϵE −λesign(e∗

ˆeAh

T
−�Ah

E
−e∗

E).

Solving the vectors z(�)

T c and z(e)

Ec yields:

�
1
n X⊤

�

T c(ϵ + T +�eAh −e∗) −X⊤

T c = 1

T cXT

z(�)

n
( ˆ�Ah

T
−�Ah

T )

λ�

�
ϵ + T +�eAh −e∗

�

= Bsign(�Ah

T ) + X⊤

T c(I −�XT )

,

(6.25)

λ�n

�1
√n TEc + 1
√n XEcT ( ˆ�Ah

�
,

Ec = 1

T ) + 1
√n ϵEc

z(e)

T
−�Ah

λe

where I is the identity matrix, B = X⊤

T cXT (X⊤

T XT )−1 and �XT = XT (X⊤

T XT )−1X⊤

T .
According to the proof of Theorem 11.3 in [13], under conditions C1 and C2, we have:

∥Bsign(�Ah

T )∥∞< 1,
����
1
nλ�

�ϵ
λ�n

�����
∞

(6.26)

P−→0.

X⊤

T c(I −�XT )

By (6.13) and Lemma 6.3,

���
s�log p

�
k log n

�

+ C ¯s√log p

�√s�λ�/λe,
√

∥�eAh −e∗∥1 ≤4 max

k

n
+

|Ah|√n

n

�
s�log p
√n log n + k

�

�
log n

n
+ ¯s√log p

= OP

|Ah|√n

.

(6.27)

It holds that for j ∈Ah,

⎛

⎞

h ≥∥�(Sj)∥1 ≥

⎝min

j̸ =0 |β∗

(S j)

⎠∥�(Sj)∥0,

j| ∧
min

|β

j
|

j:β∗

(S j )

j:β

j
=0

thus by condition C3–C4,

�

∥�(Sj)∥0 ≤(γ1 ∧γ2)−1h|Ah|,

s�≤

j∈Ah

123
```

[EXTRACTION_LIMITATION: physical PDF page 031: 65 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 031. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 032

```text
S. Pan

and ¯s ≤γ −1

2
|Ah|h. By Lemma 6.2, we have that

�
49¯s
2
log(p)

∥T ∥1 ≤√n ∥T ∥2 ≤

|Ah|

with probability to 1. Since it holds with probability to 1 that,

���X⊤
T c(I −�XT )

���
∞≤

���X⊤
T c

���
∞≤2∥diag(�)∥∞

�
log((p −sδ)n),

by (6.27), under condition C3, it holds with probability approaching 1 as n →∞that,

�����X⊤
T c(I −�XT )T +�eAh −e∗

�����
∞

λ�n

�
∥T ∥1 + ∥�eAh −e∗∥1

�

≤∥XT c∥∞

(6.28)

λ�n

= oP(1).

Combining (6.25), (6.26), and (6.28), it follows that with probability approaching
1 as n →∞,
∥z(�)

T c ∥∞< 1.

With probability to 1, by Lemma 6.4 and the mutual incoherence condition C1, it
holds that,

������

������
∞

�
X⊤

�−1 X⊤
T T

T XT

n

n

�������

�
ˆβ

�

�������
∞

�
X⊤

�−1 X⊤
T XT c

Ah
T c −¯βAh

T XT

T c

Ah
T
−¯βAh

≤∥ˆβ

T ∥∞+

n

n

���ˆβ
Ah −¯βAh���

≤(2 −γ )

∞

�������

�������
∞

⎛

⎞

�
log p

XSv⊤

−1

¯Th XSv

n
+ 8
1
�¯Cmin
σϵλt + 2

¯Th
n

sign( ¯βAh

⎝

⎠

≤6σϵ Kclm

¯Th )

λt.

(6.29)

According to the proof of Theorem 11.3 in [13], with probability at least 1 −
2 exp{−c2λ2
�n} for some constant c2, we have:

123
```

[EXTRACTION_LIMITATION: physical PDF page 032: 89 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 032. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 033

```text
Robust Transfer Regression with Corrupted Labels

������

������
∞

�
X⊤

�−1 X⊤
T ϵ
n
−λ�

�
X⊤

�−1
sign(�Ah

T XT

T XT

T )

n

n

������

������
∞

(6.30)

�
X⊤

�−1
sign(�Ah

≤4
1
√Cmin

T XT

σϵλ�+

T )

λ�.

n

By 6.13, with probability approach 1 as n →∞, under condition C1, it holds that,

������

�
�eAh −e∗�
������
∞

�
X⊤

�−1 1
n X⊤

T XT

T

n

������

�−1������
L1

�
X⊤

����

�1
n X⊤

�����
∞

T XT

∥�eAh −e∗∥1

≤

T

n

(6.31)

������

�−1������
L1

�
X⊤

�
log(s�n)
n

�
4 max
�√s�λ�/λe,
√

�

T XT

∥�∥∞

≤

k

n

��
s�log p

�
k log n

�

�

+ C ¯s log p

·

n
+

,

n

|Ah|n

Combining (6.24), (6.29) , (6.30), and (6.31), we have that with probability approach-
ing 1 as n →∞,

∥ˆ�Ah −�Ah∥∞

�
log p

n
+ 8
1
�¯Cmin
σϵλt

≤6σϵ Kclm

�������

�������
∞

⎛

⎞

−1

XSv⊤

¯Th XSv

¯Th
n

sign( ¯βAh

⎝

⎠

+ 2

¯Th )

λt

������

������
∞

�
X⊤

�−1
sign(�Ah

+ 4
1
√Cmin

T XT

σϵλ�+

T )

λ�

(6.32)

n

������

�−1������
L1

�
X⊤

�
log(s�n)
n
×

T XT

∥�∥∞

+

n

�

���
s�log p

�
k log n

�

4 max
�√s�λ�/λe,
√

k

n
+

n

�
.

+C ¯s log p

|Ah|n

123
```

[EXTRACTION_LIMITATION: physical PDF page 033: 168 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 033. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 034

```text
S. Pan

By combining Lemma 6.4 with equation (6.32), we complete the proof of the ﬁrst part
of this lemma.

Observe that

���
s�log p

�
k log n

�

4 max
�√s�λ�/λe,
√

k

n
+

n

�
s�log p
√n log n + k

�

�
log n

= OP

.

n

By Lemma 5 of [34], it holds with probability to 1 that,

������

�−1������
L1

�
X⊤

���
�
�T T
���
2

T XT

≤

,

n

L1

�������

�������
∞

⎛

⎞

−1

XSv⊤

¯Th XSv

����

�
�Sv
T T

����

2

¯Th
n

sign( ¯βAh

⎝

⎠

¯Th )

≤

,

L1

������

������
∞

�
X⊤

�−1
sign(�Ah

���
�
�T T
���
2

T XT

T )

≤

.

n

L1

Put these pieces together, by condition C3, we have that, with probability
approaching 1 as n →∞,

∥ˆ�Ah −�Ah∥∞

�
log p

n
+ 8
1
�¯Cmin
σϵλt

≤6σϵ Kclm

�������

�������
∞

⎛

⎞

−1

XSv⊤

¯Th XSv

¯Th
n

sign( ¯βAh

+ 2

⎝

⎠

¯Th )

λt

������

������
∞

�
X⊤

�−1
sign(�Ah

(6.33)

T XT

+ 4
1
√Cmin

σϵλ�+

T )

λ�

n

��
log p

�

+ oP

n

��
log p

�

= OP

.

n

123
```

[EXTRACTION_LIMITATION: physical PDF page 034: 123 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 034. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 035

```text
Robust Transfer Regression with Corrupted Labels

By (6.25), we have that,

����
1
√n Xr(E)

����
∞

���
1 +
����
1
√n Xr(E)( ˆ�Ah −�Ah)

����
∞

����
1
√n ϵE

����
∞

���ˆβ
Ah −¯β

λe∥z(e)

Ah)

Ec∥∞≤

+

.

(6.34)

By condition C1, we have that,

��
log((n −k)p)

�

1
√n ∥Xr(Ec)∥∞= OP

.

n

Thus by Lemma 6.1, for large enough t, it holds that

�

�
log((n −k)p) log p
√|Ah|n

�

∥1
√n Xr(Ec)∥∞∥ˆβ

Ah −¯βAh)∥1 = OP

¯s

.
(6.35)

By (6.33), it holds that,

����
1
√n XEcT ( ˆ�Ah

����
∞

����
1
√n XEcT

����
∞

���ˆ�Ah
T
−�Ah

���
∞

T
−�Ah

T )

≤

s�

T

�

�

�
log((n −k)s�) log p

(6.36)

= OP

s�

.

n

By (6.34), (6.35), and (6.36), and the choice of λe, under condition C3, it holds that
with probability to 1,

∥z(e)

Ec∥∞< 1.

By a similar arguments, under condition C3, it holds that,

����
1
√n XET

����
∞

���ˆ�Ah
T
−�Ah

���
∞

∥ˆeAh −e∗∥∞≤∥1
√n ∥Xr(E)∥∞∥ˆβ

Ah −¯βAh∥1 +

s�

T

+ ∥1
√n ϵE∥∞+ λe

�

�
log n

�

�
log(kp) log p
√|Ah|n
+ s�

�
log(kp) log p

=OP

¯s

n
+ 3σϵ

n

��
log n

�

=OP

.

n

The proof is completed.
⊓⊔

123
```

[EXTRACTION_LIMITATION: physical PDF page 035: 96 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 035. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 036

```text
S. Pan

Proof of Theorem 2.3 Deﬁne z = ˆ�Ah −�Ah and v = ˆeAh −e∗. For the proof of the
ﬁrst part, observe that,

1
2n ∥Xz + √nv∥2
2 ≤1
n ⟨y −X ˆβ

Ah −X�A −√ne∗, Xz + √nv⟩

+ λ�(∥�Ah∥1 −∥ˆ�A∥1) + λe(∥e∗∥1 −∥ˆeAh∥1)

= 1

n ⟨ϵ, Xz + √nv⟩+ λ�(∥�Ah∥1 −∥ˆ�A∥1)

+ 1

Ah), Xz + √nv⟩+ λe(∥e∗∥1 −∥ˆeAh∥1)

n ⟨X( ¯βAh −ˆβ

≤1

n ∥X⊤ϵ∥∞∥z∥1 + 1
√n ∥ϵ∥∞∥v∥1

(6.37)

+ λ�(∥�Ah∥1 −∥ˆ�A∥1) + λe(∥e∗∥1 −∥ˆeAh∥1)

+ 1

4n ∥Xz + √nv∥2
2 + 1
n ∥X( ¯βAh −ˆβ

Ah)∥2

2

≤−1

2λ�∥z∥1 + 2λ�∥�Ah∥1

�1
√n ∥ϵ∥∞+ λe

�
∥vE∥1 −

�
λe −1
√n ∥ϵ∥∞

�
∥vEc∥1

+

+ 1

4n ∥Xz + √nv∥2
2 + 1
n ∥X( ¯βAh −ˆβ

Ah)∥2

2

By Lemma 2.2, it holds that

1
2n ∥Xz + √nv∥2
2 ≤−1
2λ�∥z∥1 + 2λ�∥�Ah∥1

�

�

�1
√n ∥ϵ∥∞+ λe

�
O

�
log n

+

k

(6.38)

n

4n ∥Xz + √nv∥2
2 + 1
n ∥X( ¯βAh −ˆβ

+ 1

Ah)∥2

2.

n ∥X( ¯βAh −ˆβ

Ah)∥2

(i) if 1

2 ≤λ�∥�Ah∥1, by (6.38), it holds that,

1
4n ∥Xz + √nv∥2
2 ≤−1
2λ�∥z∥1 + 3λ�∥�Ah∥1 + C k log n
n

�

�

�
log n

�
λ�h ∧h2�

≤3

+ O

k

.
(6.39)

n

By the extended RE condition,

�

�

�
log n

�
λ�h ∧h2�

l (∥z∥2 + ∥v∥2)2 ≤3

κ2

+ O

k

.
(6.40)

n

123
```

[EXTRACTION_LIMITATION: physical PDF page 036: 44 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 036. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 037

```text
Robust Transfer Regression with Corrupted Labels

n ∥X( ¯βAh −ˆβ

Ah)∥2

(ii) if 1

2 ≥λ�∥�Ah∥1, by Lemma 6.2 and (6.38),

1
4n ∥Xz + √nv∥2
2 ≤−1
2λ�∥z∥1 −1
2λe∥v∥1 + 2
n ∥X( ¯βAh −ˆβ

2 + C k log n
n

Ah)∥2

�¯s log p
|Ah|n + k log n

�
(6.41)

= OP

n

by the extended RE condition,

�¯s log p
|Ah|n + k log n

�
(6.42)

l (∥z∥2 + ∥v∥2)2 = OP

κ2

n

combining (6.40) and (6.42),

��
¯s log p

�
k log n

�

�
λ�h ∧h +

∥z∥2 + ∥v∥2 = OP

|Ah|n +

.
(6.43)

n

By Lemma 6.3 and (6.43),

��
¯s log p

�

�
s�log p

�
k log n

�
λ�h ∧h ∧

∥z∥2 + ∥v∥2 = OP

|Ah|n +

n
+

.(6.44)

n

By equation (6.44), we complete the proof of the ﬁrst part.

The proof of the second part is a direct consequence of Lemma 2.2 and Condition
C4.

Denote

�
log p

n
+ 12
1
�¯Cmin
ˆσϵλt

rn :=9Kclm ˆσϵ

�������

�������
∞

⎛

⎞

−1

XSv⊤

¯Th XSv

¯Th
n

sign( ¯βAh

+ 3

⎝

⎠

¯Th )

λt

(6.45)

������

������
∞

�
X⊤

�−1
sign(�Ah

+ 4
1
√Cmin

T XT

ˆσϵλ�+

T )

λ�.

n

By Lemma 2.2, it holds with probability to 1 that

oracle −β∗∥∞≤(1 + o(1))rn.

∥ˆβ

IfthecovariatesfollowastandardGaussiandistribution,thenbytheMarchenko–Pastur
law (see, e.g., [8]), ¯Cmin and Cmin converge in distribution to 1. By Lemma 5 of [34],

123
```

[EXTRACTION_LIMITATION: physical PDF page 037: 54 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 037. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 038

```text
S. Pan

it holds that,

�������

�������
∞

⎛

⎞

−1

����

����

XSv⊤

¯Th XSv

�
�Sv
T T

2

¯Th
n

⎝

⎠

sign( ¯βAh

¯Th )

≤

,

L1

������

������
∞

�
X⊤

�−1
sign(�Ah

���
�
�T T
���
2

T XT

T )

≤

.

n

L1

By Theorem 9.3 in [10],

��
log p

�

∥ˆ�Sv −�∥∞= OP

.

n

Furthermore, under standard Gaussian design, the noise level σϵ could be estimated
consistently using well-developed technique (see, e.g., [4]). Thus, the proof of the
third part follows from (6.33) and Condition C4.
⊓⊔

Proof of Lemma 2.3 The proof is similar to the proof of Lemma 6.3; for the complete-
ness, we give a detail proof here. By (2.10),

�
∥¯Y −¯X ˆβ

√

2n ˆe∥2
2
�

1
4n

( j) −

���ˆβ
( j)���

��ˆe
��
1

+ λ( j)

1 + λ( j)
e

β

���¯Y −¯Xβ( j) −
√

2ne∗���
2

(6.46)

≤1

4n

2

���β( j)���
1 + λ( j)
e

��e∗��
1 .

+ λ( j)

β

( j) −β( j), ˜v = ˆe( j) −e( j), where e( j)

1:n = e∗, e( j)
(n+1):2n = 0, let v(1) =
˜v1:n, v(2) = ˜v(n+1):2n, it holds that,

Denote ˜z = ˆβ

( j) −

√

2n ˆe∥2
2 =∥¯Y −¯Xβ( j) −
√

∥¯Y −¯X ˆβ

2ne( j)∥2
2
−2⟨¯Y −¯Xβ( j) −√ne, ¯X˜z + √nv⟩

√

2n ˜v∥2
2
=∥¯Y −¯Xβ( j) −

+ ∥¯X˜z +

√

2ne( j)∥2
2
−2⟨ϵ, X˜z +

(6.47)

√

2nv(1)⟩−2⟨ϵ(S j), X(S j)z +
√

2nv(2)⟩

√

−⟨X�(S j), X˜z +

2nv(1)⟩+ ⟨X(S j)�(S j), X(S j)˜z

√

2nv(2)⟩+ ∥¯X˜z +
√

2n ˜v∥2
2.

+

123
```

[EXTRACTION_LIMITATION: physical PDF page 038: 82 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 038. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 039

```text
Robust Transfer Regression with Corrupted Labels

Denote T ( j) = S(�( j)), E = S(e∗). Putting these pieces together,

1
4n ∥¯X˜z +
√

2n ˜v∥2
2

�1
2n ∥X⊤ϵ∥∞+ 1
2n ∥X(S j)⊤ϵ(S j)∥∞+ λ( j)
β

�
∥˜zT ( j)∥1

≤

�
λ( j)

�
∥˜zT ( j)c∥1

β
−1

2n ∥X(S j)⊤ϵ(S j)∥∞−1
2n ∥X⊤ϵ∥∞

−

(6.48)

�
∥ϵ∥∞∨∥ϵ(S j)∥∞
√n
+ λ( j)

�

�
∥X∥∞+ ∥X(S j)∥∞

�
∥�(S j)∥1

e
+
1
4√n

+

∥˜vE∥1

�

�

�
∥X∥∞+ ∥X(S j)∥∞

�
∥�(S j)∥1

e
−∥ϵ∥∞∨∥ϵ(S j)∥∞
√n
−
1
4√n

λ( j)

−

∥˜vEc∥1.

By condition C1,

��
log(np)

�

�
∥X∥∞+ ∥X(S j)∥∞

�
= OP

1
4√n

,

n

Thus, by the extended RE condition C1, it holds with probability approach to 1 as
n →∞that,

�
log(p)

�
log(np)

√

l (∥˜z∥2 + ∥˜v∥2)2 ≤C√s j,0

κ2

n
∥�(S j)∥1∥˜v∥2,

n
∥˜z∥2 + C

k

for some universal constant C. Combining these pieces together, we conclude

�
�
s j,0 ∨k

�
log(np)

�

∥˜z∥2 + ∥˜v∥2 = OP

n
∥�(S j)∥1

.
(6.49)

By (6.48),

�

�

e
−∥ϵ∥∞∨∥ϵ(S j)∥∞
√n
−
1
4√n

�
∥X∥∞+ ∥X(S j)∥∞

�
∥�(S j)∥1

λ( j)

∥˜vEc∥1

�1
2n ∥X⊤ϵ∥∞+ 1
2n ∥X(S j)⊤ϵ(S j)∥∞+ λ( j)
β

�
∥˜zT ( j)∥1

≤

�
∥ϵ∥∞∨∥ϵ(S j)∥∞
√n
+ λ( j)

�

�
∥X∥∞+ ∥X(S j)∥∞

�
∥�(S j)∥1

e
+
1
4√n

+

∥˜vE∥1,

thus, with probability to 1, we have that

�
log p

√

∥˜v∥1 ≤C√s j,0

log n ∥˜z∥2 +

k∥˜v∥2,
(6.50)

123
```

[EXTRACTION_LIMITATION: physical PDF page 039: 41 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 039. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 040

```text
S. Pan

for some universal constant C. By the L1 bound of Lasso estimator (Corollary4.5 in
[10]), (6.49), and (6.50),

���ˆβ
( j) −β( j)���

1 + 2
���ˆβ
(S j) −β(S j)���

|ˆh j −∥�( j)∥1| ≤2

1

���ˆβ
( j) −β( j)���

1 + 2
���ˆβ
(S j) −β(S j)���

≤2

(6.51)

1

�

�
log p

�
log(np)

�
log p

�

n
∥�(S j)∥1 + s j,0

= OP

s j,0 ∨k

,

log n

n

which completes the proof.
⊓⊔

Proof of Theorem 2.4 Theorem 2.4 is a direct consequence of proposition 2.3 and
Lemma 2.3.
⊓⊔

Acknowledgements We are deeply grateful to the anonymous referees, an Associate Editor and the Editor
for their insightful comments and suggestions, which signiﬁcantly contributed to the improvement of this
paper.

Funding This work has been partially funded by the National Key R&D Program of China (No.
2022YFA1003701).

Declarations

Conﬂict of interest There is no conﬂict of interest.

References

1. Ackerman, B., Gan, R.W., Meyer, C.S., et al.: Measurement error and bias in real-world oncology
endpoints when constructing external control arms. Front. Drug Safety Regul. 4, 1423493 (2024)
2. Barres, B.A.: The mystery and magic of glia: a perspective on their roles in health and disease. Neuron
60(3), 430–440 (2008)
3. Bastani, H.: Predicting with proxies: transfer learning in high dimension. Manage. Sci. 67(5), 2964–
2984 (2021)
4. Bayati, M., Erdogdu, MA., Montanari, A.: Estimating lasso risk and noise level. Adv. Neural Inform.
Process. Syst. 26 (2013)
5. Boyd, S.: Convex Optimization. Cambridge, UP (2004)
6. Boyd, S., Parikh, N., Chu, E., et al.: Distributed optimization and statistical learning via the alternating
direction method of multipliers. Found. Trends® Machine Learn. 3(1), 1–122 (2011)
7. Cai, T., Li, M., Liu, M.: Semi-supervised triply robust inductive transfer learning. J. Am. Stat. Assoc.
pp 1–11 (2024)
8. Couillet, R., Debbah, M.: Random Matrix Methods for Wireless Communications. Cambridge
University Press (2011)
9. Descloux, P., Boyer, C., Josse, J., et al.: Robust lasso-zero for sparse corruption and model selection
with missing covariates. Scand. J. Stat. 49(4), 1605–1635 (2022)
10. Fan, J., Li, R., Zhang, CH., et al.: Statistical Foundations of Data Science. Chapman and Hall/CRC
(2020)
11. Geoffrey, C., Guillaume, L., Matthieu, L.: Robust high dimensional learning for Lipschitz and convex
losses. J. Mach. Learn. Res. 21(233), 1–47 (2020)
12. Gretton, A., Borgwardt, K.M., Rasch, M.J., et al.: A kernel two-sample test. J. Mach. Learn. Res. 13(1),
723–773 (2012)

123
```

[EXTRACTION_LIMITATION: physical PDF page 040: 31 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 041

```text
Robust Transfer Regression with Corrupted Labels

13. Hastie, T., Tibshirani, R., Wainwright, M.: Statistical learning with sparsity. Monogr. Stat. Appl. Prob.
143(143), 8 (2015)
14. Haupt, J., Bajwa, W.U., Rabbat, M., et al.: Compressed sensing for networked data. IEEE Signal
Process. Mag. 25(2), 92–101 (2008)
15. Holland, M.J., Ikeda, K.: Efﬁcient learning with robust gradient descent. Mach. Learn. 108, 1523–1560
(2019)
16. Jordan, M.I., Lee, J.D., Yang, Y.: Communication-efﬁcient distributed statistical inference. J. Am. Stat.
Assoc. 114(526), 668–681 (2019). https://doi.org/10.1080/01621459.2018.1429274
17. Joshua, F., McMichael, E.: Comprehensive molecular portraits of human breast tumours. Nature
490(7418), 61–70 (2012)
18. Lecu’e, G., Lerasle, M.: Robust machine learning by median-of-means: theory and practice. Ann. Stat.
(2017) https://api.semanticscholar.org/CorpusID:67123033
19. Lecué, G., Lerasle, M.: Learning from mom’s principles: Le cam’s approach. Stochastic Processes
Appl. 129(11), 4385–4410 (2019)
20. Li, S., Cai, T.T., Li, H.: Transfer learning for high-dimensional linear regression: prediction, estimation
and minimax optimality. J. R. Stat. Soc. Ser. B Stat Methodol. 84(1), 149–173 (2022)
21. Li, S., Zhang, L., Cai, T.T., et al.: Estimation and inference for high-dimensional generalized linear
models with knowledge transfer. J. Am. Stat. Assoc. 119(546), 1274–1285 (2024)
22. Li, Y., Zhu, J.: L 1-norm quantile regression. J. Comput. Graph. Stat. 17(1), 163–185 (2008)
23. Liu, L., Li, T., Caramanis, C.: High Dimensional Robust Estimation of Sparse Models Via Trimmed
Hard Thresholding. (2019) arXiv preprint arXiv:1901.08237
24. Long, M., Wang, J., Ding, G., et al.: Transfer feature learning with joint distribution adaptation. In:
Proceedings of the IEEE international conference on computer vision, pp 2200–2207 (2013)
25. Massagué, J.: Tgfβ in cancer. Cell 134(2), 215–230 (2008)
26. Nguyen, N.H., Tran, T.D.: Robust lasso with missing and grossly corrupted observations. IEEE Trans.
Inf. Theory 59(4), 2036–2058 (2012)
27. Pan, S.J., Tsang, I.W., Kwok, J.T., et al.: Domain adaptation via transfer component analysis. IEEE
Trans. Neural Networks 22(2), 199–210 (2010)
28. Raskutti, G., Wainwright, M.J., Yu, B.: Restricted eigenvalue properties for correlated gaussian designs.
J. Mach. Learn. Res. 11, 2241–2259 (2010)
29. Sezgin, M., Bl, S.: Survey over image thresholding techniques and quantitative performance evaluation.
J. Electron. Imaging 13(1), 146–168 (2004)
30. She, Y., Owen, A.B.: Outlier detection using nonconvex penalized regression. J. Am. Stat. Assoc.
106(494), 626–639 (2011)
31. Sofroniew, M.V., Vinters, H.V.: Astrocytes: biology and pathology. Acta Neuropathol. 119, 7–35 (2010)
32. Tibshirani, R.: Regression shrinkage and selection via the lasso. J. R. Stat. Soc. Ser. B Stat Methodol.
58(1), 267–288 (1996)
33. Tibshirani, R.J.: The lasso problem and uniqueness. Electron. J. Stat. 7, 1456–1490 (2012). (https://
api.semanticscholar.org/CorpusID:5849668)
34. Wainwright, M.J.: Sharp thresholds for high-dimensional and noisy sparsity recovery using l1
constrained quadratic programming lasso. IEEE Trans. Inf. Theory 55(5), 2183–2202 (2009)
35. Wang, J., Kolar, M., Srebro, N., et al.: Efﬁcient distributed learning with sparsity. In: International
conference on machine learning, PMLR, pp 3636–3645 (2017)
36. Zhao, J., Liu, C., Niu, L., et al.: Multiple inﬂuential point detection in high dimensional regression
spaces. J. R. Stat. Soc. Ser. B Stat Methodol. 81(2), 385–408 (2019)

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under
a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted
manuscriptversionofthisarticleissolelygovernedbythetermsofsuchpublishingagreementandapplicable
law.

123
```
