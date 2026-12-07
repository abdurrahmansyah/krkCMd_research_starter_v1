---
paper_id: "LIT-035"
original_filename: "2022 On Embeddings for Numerical Features in Tabular Deep Learning.pdf"
original_relative_path: "papers/2022 On Embeddings for Numerical Features in Tabular Deep Learning.pdf"
original_pdf_sha256: "22b97677fec340fc9f95275c9501a8ad5e2fb01a82c0ed829aeb44d33163a0d8"
title: "On Embeddings for Numerical Features in Tabular Deep Learning"
authors: "Yury Gorishniy; Ivan Rubachev; Artem Babenko"
year: 2022
journal_or_conference: "NeurIPS"
doi: null
pdf_page_count: 21
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
On Embeddings for Numerical Features

in Tabular Deep Learning

Yury Gorishniy∗

Ivan Rubachev

Artem Babenko

Yandex

HSE, Yandex

Yandex

arXiv:2203.05556v4  [cs.LG]  26 Oct 2023

Abstract

Recently, Transformer-like deep architectures have shown strong performance on
tabular data problems. Unlike traditional models, e.g., MLP, these architectures
map scalar values of numerical features to high-dimensional embeddings before
mixing them in the main backbone. In this work, we argue that embeddings for
numerical features are an underexplored degree of freedom in tabular DL, which al-
lows constructing more powerful DL models and competing with gradient boosted
decision trees (GBDT) on some GBDT-friendly benchmarks (that is, where GBDT
outperforms conventional DL models). We start by describing two conceptually
different approaches to building embedding modules: the first one is based on a
piecewise linear encoding of scalar values, and the second one utilizes periodic
activations. Then, we empirically demonstrate that these two approaches can lead
to significant performance boosts compared to the embeddings based on conven-
tional blocks such as linear layers and ReLU activations. Importantly, we also
show that embedding numerical features is beneficial for many backbones, not only
for Transformers. Specifically, after proper embeddings, simple MLP-like models
can perform on par with the attention-based architectures. Overall, we highlight
embeddings for numerical features as an important design aspect with good po-
tential for further improvements in tabular DL. The source code is available at
https://github.com/yandex-research/tabular-dl-num-embeddings.

1
Introduction

Tabular data problems are currently a final frontier for deep learning (DL) research. While the most
recent breakthroughs in NLP, vision, and speech are achieved by deep models [12], their success
in the tabular domain is not convincing yet. Despite a large number of proposed architectures for
tabular DL [2, 3, 13, 17, 21, 24, 31, 39, 40], the performance gap between them and the “shallow”
ensembles of decision trees, like GBDT, often remains significant [13, 36].

The recent line of works [13, 24, 39] reduce this performance gap by successfully adapting the
Transformer architecture [45] for the tabular domain. Compared to traditional models, like MLP
or ResNet, the proposed Transformer-like architectures have a specific way to handle numerical
features of the data. Namely, they map scalar values of numerical features to high-dimensional
embedding vectors, which are then mixed by the self-attention modules. Beyond transformers,
mapping numerical features to vectors was also employed in different forms in the click-through rate
(CTR) prediction problems [8, 14, 40]. Nevertheless, the literature is mostly focused on developing
more powerful backbones while keeping the design of embedding modules relatively simple. In
particular, the existing architectures [13, 14, 24, 39, 40] construct embeddings for numerical features
using quite restrictive parametric mappings, e.g., linear functions, which can lead to suboptimal
performance. In this work, we demonstrate that the embedding step has a substantial impact on the
model effectiveness, and its proper design can significantly improve tabular DL models.

∗The first author: firstnamelastname@gmail.com

36th Conference on Neural Information Processing Systems (NeurIPS 2022).
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
Specifically, we describe two different building blocks suitable for constructing embeddings for
numerical features. The first one is a piecewise linear encoding that produces alternative initial repre-
sentations for the original scalar values and is based on feature binning, a long-existing preprocessing
technique [11]. The second one relies on periodic activation functions, which is inspired by their
usage in implicit neural representations [28, 38, 42], NLP [41, 45] and CV tasks [25]. The first
approach is simple, interpretable and non-differentiable, while the second demonstrates better results
on average. We observe that DL models equipped with our embedding schemes successfully compete
with GBDT on GBDT-friendly benchmarks and achieve the new state-of-the-art on tabular DL.

As another important finding, we demonstrate that the step of embedding the numerical features is
universally beneficial for different deep architectures, not only for Transformer-like ones. In particular,
we show, that after proper embeddings, simple MLP-like architectures often provide the performance
comparable to the state-of-the-art attention-based models. Overall, our work demonstrates the large
impact of the embeddings of numerical features on the tabular DL performance and shows the
potential of investigating more advanced embedding schemes in future research.

To sum up, our contributions are as follows:

1. We demonstrate that embedding schemes for numerical features are an underexplored
research question in tabular DL. Namely, we show that more expressive embedding schemes
can provide substantial performance improvements over prior models.
2. We show that the profit from embedding numerical features is not specific for Transformer-
like architectures, and proper embedding schemes benefit traditional models as well.
3. On a number of public benchmarks, we achieve the new state-of-the-art on tabular DL.

2
Related work

Tabular deep learning. During several recent years, the community has proposed a large number of
deep models for tabular data [2, 3, 13, 15, 17, 21, 24, 31, 39, 40, 46]. However, when systematically
evaluated, these models do not consistently outperform the ensembles of decision trees, such as GBDT
(Gradient Boosting Decision Tree) [7, 19, 32], which are typically the top-choice in various ML
competitions [13, 36]. Moreover, several recent works have shown that the proposed sophisticated
architectures are not superior to properly tuned simple models, like MLP and ResNet [13, 18]. In this
work, unlike the prior literature, we do not aim to propose a new backbone architecture. Instead, we
focus on more accurate ways to handle numerical features, and our developments can be potentially
combined with any model, including traditional MLPs and more recent Transformer-like ones.

Transformers in tabular DL. Due to the tremendous success of Transformers for different domains
[10, 45], several recent works adapt their self-attention design for tabular DL as well [13, 17, 24, 39].
Compared to existing alternatives, applying self-attention modules to the numerical features of tabular
data requires mapping the scalar values of these features to high-dimensional embedding vectors.
So far, the existing architectures perform this “scalar” →“vector” mapping by relatively simple
computational blocks, which, in practice, can limit the model expressiveness. For instance, the
recent FT-Transformer architecture [13] employs only a single linear layer. In our experiments, we
demonstrate that such embedding schemes can provide suboptimal performance, and more advanced
schemes often lead to substantial profit.

CTR Prediction. In CTR prediction problems, objects are represented by numerical and categorical
features, which makes this field highly relevant to tabular data problems. In several works, numerical
features are handled in some non-trivial way while not being the central part of the research [8, 40].
Recently, however, a more advanced scheme has been proposed in Guo et al. [14]. Nevertheless, it is
still based on linear layers and conventional activation functions, which we found to be suboptimal in
our evaluation.

Feature binning. Binning is a discretization technique that converts numerical features to categorical
features. Namely, for a given feature, its value range is split into bins (intervals), after which the
original feature values are replaced with discrete descriptors (e.g. bin indices or one-hot vectors) of
the corresponding bins. We point to the work by Dougherty et al. [11], which performs an overview
of some classic approaches to binning and can serve as an entry point to the relevant literature on the
topic. In our work, however, we utilize bins in a different way. Specifically, we use their edges to
construct lossless piecewise linear representations of the original scalar values. It turns out that this

2
```

## PDF Page 003

```text
simple and interpretable representations can provide substantial benefit to deep models on several
tabular problems.

Periodic activations. Recently, periodic activation functions have become a key component in
processing coordinates-like inputs, which is required in many applications. Examples include
NLP [45], CV [25], implicit neural representations [28, 38, 42]. In our work, we show that periodic
activations can be used to construct powerful embedding modules for numerical features in tabular data
problems. Contrary to some of the aforementioned papers, where components of the multidimensional
coordinates are mixed (e.g. with linear layers) before passing them to periodic functions [38, 42], we
find it crucial to embed each feature separately before mixing them in the main backbone.

3
Embeddings for numerical features

In this section, we describe the general framework for what we call "embeddings for numerical
features" and the main building blocks used in the experimental comparison in section 4.

Notation. For a given supervised learning problem on tabular data, we denote the dataset as
��
xj, yj��n

j=1 where yj ∈Y represents the object’s label and xj=

�
xj(num), xj(cat)�

∈X repre-

sents the object’s features (numerical and categorical). xj(num)

i
, in turn, denotes the i-th numerical
feature of the j-th object. Depending on the context, the j index can be omitted. The dataset is split
into three disjoint parts: 1, n = Jtrain ∪Jval ∪Jtest, where the “train” part is used for training, the
“validation” part is used for early stopping and hyperparameter tuning, and the “test” part is used for

the final evaluation.

3.1
General framework

We formalize the notion of "embeddings for numerical features" as zi = fi((x(num)

i
) ∈Rdi,
where fi(x) is the embedding function for the i-th numerical feature, zi is the embedding of the
i-th numerical feature and di is the dimensionality of the embedding. Importantly, the proposed
framework implies that embeddings for all features are computed independently of each other. Note
that the function fi can depend on parameters that are trained as a part of the whole model or in
some other fashion (e.g. before the main optimization). In this work, we consider only embedding
schemes where the embedding functions for all features are of the same functional form. We never
share parameters of embedding functions of different features.

The subsequent use of the embeddings depends on the model backbone. For MLP-like architectures,
they are concatenated into one flat vector (see Appendix A for illustrations). For Transformer-based
architectures, no extra step is performed and the embeddings are passed as is, so the usage is defined
by the original architectures.

3.2
Piecewise linear encoding

While vanilla MLP is known to be a universal approximator [9, 16], in practice, due to optimization
peculiarities, it has limitations in its learning capabilities [34]. However, the recent work by Tancik
et al. [42] uncovers the case where changing the input space alleviates the above issue. This
observation motivates us to check if changing the representations of the original scalar values of
numerical features can improve the learning capabilities of tabular DL models.

At this point, we try to start simple and turn to "classical" machine learning techniques. Namely,
we take inspiration from the one-hot encoding algorithm that is widely and successfully used for
representing discrete entities such as categorical features in tabular data problems or tokens in NLP.
We note that the one-hot representation can be seen as an opposite solution to the scalar representation
in terms of the trade-off between parameter efficiency and expressivity. To check whether the one-
hot-like approach can be beneficial for tabular DL models, we design a continuous alternative to the
one-hot encoding (since the vanilla one-hot encoding is barely applicable to numerical features).

Formally, for the i-th numerical feature, we split its value range into the disjoint set of T i intervals
Bi

t). The splitting algorithm is an important imple-
mentation detail that we discuss later. From now on, we omit the feature index i for simplicity. Once
the bins are determined, we define the encoding scheme as in Equation 1:

1, . . . , Bi
T , which we call bins: Bi

t = [bi

t−1, bi

3
```

[EXTRACTION_LIMITATION: physical PDF page 003: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
PLE(x) = [e1, . . . , eT ] ∈RT





0,
x < bt−1 AND t > 1
1,
x ≥bt AND t < T
x−bt−1
bt−bt−1 ,
otherwise

(1)

et =




where PLE stands for “peicewise linear
encoding”. We provide the visualization in
Figure 1.
Figure 1: The piecewise linear encoding
(PLE) in action for T = 4 (see Equation 1).

Note that:

• PLE produces alternative initial representations for the numerical features and can be viewed as
a preprocessing strategy. These representations are computed once and then used instead of the
original scalar values during the main optimization.
• For T = 1, the PLE-representation is effectively equivalent to the scalar representation.
• Contrary to categorical features, numerical features are ordered; we express that by setting to 1
the components corresponding to bins with the right boundaries lower than the given feature
value (this approach resembles how labels are encoded in ordinal regression problems).
• The cases (x < b0) and (x ≥bT ) are also covered by Equation 1 (which leads to (e1 ≤0) and
(eT ≥1) respectively).
• The choice to make the representation piecewise linear is itself a subject for discussion. We
analyze some alternatives in subsection 5.2.
• PLE can be viewed as feature preprocessing, which is additionally discussed in subsection 5.3.

A note on attention-based models. While the described PLE-representations can be passed to MLP-
like models as is, attention-based models are inherently invariant to the order of input embeddings, so
one additional step is required to add the information about feature indices to the obtained encodings.
Technically, we observe that it is enough to place one linear layer after PLE(without sharing weights
between features). Conceptually, however, this solution has a clear semantic interpretation. Namely,
it is equivalent to allocating one trainable embedding vt ∈Rd for each bin Bt and obtaining the
final feature embedding by aggregating the embeddings of its bins with et as weights, plus bias v0.
Formally: fi (x) = v0 + �T

t=1 et · vt = Linear (PLE (x)).

In the following two sections, we describe two simple algorithms for building bins suitable for PLE.
Namely, we rely on the classic binning algorithms [11] and one of the two algorithms is unsupervised,
while another one utilizes labels for constructing bins.

3.2.1
Obtaining bins from quantiles

A natural baseline way to construct the bins for PLE is by splitting value ranges according to the
uniformly chosen empirical quantiles of the corresponding individual feature distributions. Formally,
for the i-th feature: bt = Q t

�
, where Q is the empirical quantile function. Trivial
bins of zero size are removed. In subsection D.1, we demonstrate the usefulness of the proposed
scheme on the synthetic GBDT-friendly dataset described in section 5.1 in Gorishniy et al. [13].

�
{xj(num)

i
}j∈Jtrain

T

3.2.2
Building target-aware bins

In fact, there are also supervised approaches that employ training labels for constructing bins [11].
Intuitively, such target-aware algorithms aim to produce bins that correspond to relatively narrow
ranges of possible target values. The supervised approach used in our work is identical in its spirit to
the "C4.5 Discretization" algorithm from Kohavi and Sahami [23]. In a nutshell, for each feature, we
recursively split its value range in a greedy manner using target as guidance, which is equivalent to
building a decision tree (which uses for growing only this one feature and the target) and treating the
regions corresponding to its leaves as the bins for PLE (see the illustration in Figure 4). Additionally,
we define bi

0 = minj∈Jtrain xj
i and bi

T = maxj∈Jtrain xj

i.

4
```

[EXTRACTION_LIMITATION: physical PDF page 004: 3 replacement/control and 5 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
3.3
Periodic activation functions

Recall that in subsection 3.2 the work by Tancik et al. [42] was used as a starting point of our
motivation for developing PLE. Thus, we also try to adapt the original work itself for tabular data
problems. Our variation differs in two aspects. First, we take into account the fact the embedding
framework described in subsection 3.1 forbids mixing features during the embedding process (see
subsection D.2 for additional discussion). Second, we train the pre-activation coefficients instead
of keeping them fixed. As a result, our approach is rather close to Li et al. [25] with the number of
“groups” equal to the number of numerical features. We formalize the described scheme in Equation 2,

fi(x) = Periodic(x) = concat[sin(v), cos(v)],
v = [2πc1x, . . . , 2πckx]
(2)

where ci are trainable parameters initialized from N(0, σ). We observe that σ is an important
hyperparameter. Both σ and k are tuned using validation sets.

3.4
Simple differentiable layers

In the context of Deep Learning, embedding numerical features with conventional differentiable
layers (e.g. linear layers, ReLU activation, etc.) is a natural approach. In fact, this technique is
already used on its own in the recently proposed attention-based architectures [13, 24, 39] and in
some models for CTR prediction problems [14, 40]. However, we also note that such conventional
modules can be used on top of the components described in subsection 3.2 and subsection 3.3. In
section 4, we find that such combinations often lead to better results.

4
Experiments

In this section, we empirically evaluate the techniques discussed in section 3 and compare them with
Gradient Boosted Decision Trees to check the status quo of the “DL vs GBDT” competition.

4.1
Datasets

Table 1: Dataset properties. “RMSE” denotes root-mean-square error, “Acc.” denotes accuracy.

GE
CH
CA
HO
AD
OT
HI
FB
SA
CO
MI

#objects
9873 10000 20640 22784 48842 61878 98049 197080 200000 581012 1200192
#num. features
32
10
8
16
6
93
28
50
200
54
136
#cat. features
0
1
0
0
8
0
0
1
0
0
0
metric
Acc.
Acc.
RMSE RMSE
Acc.
Acc.
Acc.
RMSE
Acc.
Acc.
RMSE
#classes
5
2
–
–
2
9
2
–
2
7
–
majority class
29%
79%
–
–
76%
26%
52%
–
89%
48%
–

We use eleven public datasets mostly from the previous works on tabular DL and Kaggle competitions.
Importantly, we focus on the middle and large scale tasks, and our benchmark is biased towards
GBDT-friendly problems, since, as of now, closing the gap with GBDT models on such tasks is one
of the main challenges for tabular DL. The main dataset properties are summarized in Table 1 and the
used sources and additional details are provided in Appendix C.

4.2
Implementation details

We mostly follow Gorishniy et al. [13] in terms of the hyperparameter tuning, training and evaluation
protocols. Nevertheless, for completeness, we list all the details in Appendix E. In the next paragraph,
we describe the implementation details specific to embeddings for numerical features.

Embeddings for numerical features. If linear layers are used, we tune their output dimensions. The
PLE hyperparameters are the same for all features. For quantile-based PLE, we tune the number of
quantiles. For target-aware PLE, we tune the following parameters for decision trees: the maximum
number of leaves, the minimum number of items per leaf, and the minimum information gain required
for making a split when growing the tree. For the Periodic module (see Equation 2), we tune σ and
k (these hyperparameters are the same for all features).

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

|  | GE | CH | CA | HO | AD | OT | HI | FB | SA | CO | MI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| #objects<br>#num. features<br>#cat. features<br>metric | 9873<br>32<br>0<br>Acc. | 10000<br>10<br>1<br>Acc. | 20640<br>8<br>0<br>RMSE | 22784<br>16<br>0<br>RMSE | 48842<br>6<br>8<br>Acc. | 61878<br>93<br>0<br>Acc. | 98049<br>28<br>0<br>Acc. | 197080<br>50<br>1<br>RMSE | 200000<br>200<br>0<br>Acc. | 581012<br>54<br>0<br>Acc. | 1200192<br>136<br>0<br>RMSE |
| #classes | 5 | 2 | – | – | 2 | 9 | 2 | – | 2 | 7 | – |
| majority class | 29% | 79% | – | – | 76% | 26% | 52% | – | 89% | 48% | – |

## PDF Page 006

```text
4.3
Model names

In the experiments, we consider differ-
ent combinations of backbones and em-
beddings. For convenience, we use the
“Backbone-Embedding” pattern to name

the models, where “Backbone” denotes the
backbone (e.g. MLP, ResNet, Transformer)
and “Embedding” denotes the embedding
type. See Table 2 for all considered embed-
ding modules. Note that:
• Periodic is defined in Equation 2.
• PLEq denotes the quantile-based PLE.
PLEt denotes the target-aware PLE.
• Linear−denotes bias-free linear layer.
LReLU denotes leaky ReLU. AutoDis
was proposed in Guo et al. [14]
• “Transformer-L” is equivalent to FT-
Transformer [13].

Table 2: Embedding names. See subsection 4.3

Name
Embedding function (fi)

L
Linear
LR
ReLU ◦Linear
LRLR
ReLU ◦Linear ◦ReLU ◦Linear
Q
PLEq
Q-L
Linear ◦PLEq
Q-LR
ReLU ◦Linear ◦PLEq
Q-LRLR
ReLU ◦Linear ◦ReLU ◦Linear ◦PLEq
T
PLEt
T-L
Linear ◦PLEt
T-LR
ReLU ◦Linear ◦PLEt
T-LRLR
ReLU ◦Linear ◦ReLU ◦Linear ◦PLEt
P
Periodic
PL
Linear ◦Periodic
PLR
ReLU ◦Linear ◦Periodic
PLRLR
ReLU ◦Linear ◦ReLU ◦Linear ◦Periodic
AutoDis
Linear ◦SoftMax ◦Linear−◦LReLU ◦Linear−

4.4
Simple differentiable embedding modules

Table 3: Results for MLP equipped with simple embedding modules (see subsection 4.3). The
metric values averaged over 15 random seeds are reported. The standard deviations are provided
in Appendix F. We consider one result to be better than another if its mean score is better and its
standard deviation is less than the difference. For each dataset, top results are in bold. Notation: ↓
corresponds to RMSE, ↑corresponds to accuracy

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

MLP
0.632 0.856
0.495
3.204
0.854
0.818
0.720
5.686
0.912 0.964 0.747
MLP-L
0.639 0.861 0.475
3.123 0.856 0.820 0.723
5.684
0.916
0.963
0.748
MLP-LR 0.642 0.860 0.471 3.084 0.857 0.819 0.726 5.625 0.923 0.963 0.746

We start by evaluating embedding modules consisting of “conventional” differentiable layers (linear
layers, ReLU activations, etc.). The results are summarized in Table 3.
The main takeaways:

• first and foremost, the results indicate that MLP can benefit from embedding modules. Thus, we
conclude that this backbone is worth attention when it comes to evaluating embedding modules.
• the simple LR module leads to modest, but consistent improvements when applied to MLP.

Interestingly, the “redundant” MLP-L configuration also tends to outperform the vanilla MLP.
Although the improvements are not dramatic, the special property of this architecture is that the linear
embedding module can be fused together with the first linear layer of MLP after training, which
completely removes the overhead. As for LRLR and AutoDis, we observe that these heavy modules
do not justify the extra costs (see the results in Appendix F).

4.5
Piecewise linear encoding

In this section, we evaluate the encoding scheme described in subsection 3.2. The results are
summarized in Table 4.
The main takeaways:

• The piecewise linear encoding is often beneficial for both types of architectures (MLP and
Transformer) and the profit can be significant (for example, see the CA and AD datasets).
• Adding differentiable components on top of the PLE can improve the performance. Though, the
most expensive modifications such as Q-LRLR and T-LRLR are not worth it (see Appendix F).

6
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

### Detected grid for Table 2

| Name | Embedding function (fi) |
| --- | --- |
| L<br>LR<br>LRLR<br>Q<br>Q-L<br>Q-LR<br>Q-LRLR<br>T<br>T-L<br>T-LR<br>T-LRLR<br>P<br>PL<br>PLR<br>PLRLR<br>AutoDis | Linear<br>ReLU ◦Linear<br>ReLU ◦Linear ◦ReLU ◦Linear<br>PLEq<br>Linear ◦PLEq<br>ReLU ◦Linear ◦PLEq<br>ReLU ◦Linear ◦ReLU ◦Linear ◦PLEq<br>PLEt<br>Linear ◦PLEt<br>ReLU ◦Linear ◦PLEt<br>ReLU ◦Linear ◦ReLU ◦Linear ◦PLEt<br>Periodic<br>Linear ◦Periodic<br>ReLU ◦Linear ◦Periodic<br>ReLU ◦Linear ◦ReLU ◦Linear ◦Periodic<br>Linear ◦SoftMax ◦Linear−◦LReLU ◦Linear− |

## PDF Page 007

```text
Note that the benchmark is biased towards GBDT-friendly problems, so the typical superiority of
tree-based bins over quantile-based bins, which can be observed in Table 4, may not generalize to
more DL-friendly datasets. Thus, we do not make any general claims about the relative advantages of
the two schemes here.

Table 4: Results for MLP and Transformer with embedding modules based on the piecewise linear
encoding (subsection 3.2). Notation follows Table 3 and Table 2. The best results are defined
separately for the MLP and Transformer backbones.

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

MLP
0.632
0.856
0.495
3.204
0.854
0.818 0.720
5.686 0.912 0.964 0.747
MLP-Q
0.653 0.854
0.464 3.163 0.859
0.816
0.721
5.766 0.922 0.968 0.750
MLP-T
0.647 0.861 0.447 3.149 0.864 0.821 0.720
5.577 0.923
0.967 0.749
MLP-Q-LR
0.646 0.857
0.455 3.184 0.863
0.811
0.720 5.394 0.923 0.969 0.747
MLP-T-LR
0.640 0.861 0.439 3.207 0.868 0.818 0.724 5.508 0.924 0.968 0.747

Transformer-L
0.632
0.860
0.465
3.239
0.858 0.817 0.725 5.602 0.924 0.971 0.746
Transformer-Q-L
0.659 0.856
0.451
3.319
0.867
0.812 0.729 5.741 0.924 0.973 0.747
Transformer-T-L
0.663 0.861 0.454 3.197 0.871 0.817 0.726
5.803 0.924 0.974 0.747
Transformer-Q-LR 0.659 0.857
0.448
3.270
0.867
0.812
0.723
5.683
0.923
0.972 0.748
Transformer-T-LR 0.665 0.860 0.442 3.219 0.870 0.818 0.729 5.699 0.924 0.973
0.747

4.6
Periodic activation functions

Table 5: Results for MLP and Transformer with embedding modules based on periodic activations
(subsection 3.3). Notation follows Table 3 and Table 2. The best results are defined separately for the
MLP and Transformer backbones.

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

MLP
0.632
0.856
0.495 3.204 0.854 0.818 0.720 5.686
0.912
0.964
0.747
MLP-P
0.631 0.860 0.489
3.129 0.869 0.807 0.723 5.845
0.923
0.968 0.747
MLP-PL
0.641 0.859 0.467 3.113 0.868 0.819 0.727 5.530 0.924 0.969 0.746
MLP-PLR
0.674 0.857 0.467 3.050 0.870 0.819 0.728 5.525 0.924 0.970 0.746

Transformer-L
0.632 0.860 0.465 3.239 0.858 0.817 0.725 5.602 0.924 0.971 0.746
Transformer-PLR 0.646 0.863 0.464 3.162 0.870 0.814 0.730 5.760 0.924 0.972 0.746

In this section, we evaluate embedding modules based on periodic activation functions as described
in subsection 3.3. The results are reported in Table 5.
The main takeaway: on average, MLP-P is superior to the vanilla MLP. However, adding a
differentiable component on top of the Periodic module should be the default strategy (which is
in line with Li et al. [25]). Indeed, MLP-PLR and MLP-PL provide meaningful improvements over
MLP-P (e.g. see GE, CA, HO) and even “fix” MLP-P where it is inferior to MLP (OT, FB).

Although MLP-PLR is usually superior to MLP-PL, we note that in the latter case the last linear layer
of the embedding module is “redundant” in terms of expressivity and can be fused with the first linear
layer of the backbone after training, which, in theory, can lead to a more lightweight model. Finally,
we observe that MLP-PLRLR and MLP-PLR do not differ significantly enough to justify the extra
cost of the PLRLR module (see Appendix F).

4.7
Comparing DL models and GBDT

In this section, we perform a big comparison of different approaches to identify the best embedding
modules and backbones, as well as to check if embeddings for numerical features allow DL models to
compete with GBDT on more tasks than before. Importantly, we compare ensembles of DL models
against ensembles of GBDT, since Gradient Boosting is essentially an ensembling technique, so such
comparison will be fairer. Note that we focus only on the best metric values without taking efficiency
into account, so we only check if DL models are conceptually ready to compete with GBDT.

7
```

### Detected grid for Table 4

|  | GE ↑ | CH ↑ | CA ↓ | HO ↓ | AD ↑ | OT ↑ | HI ↑ | FB ↓ | SA ↑ | CO ↑ | MI ↓ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MLP<br>MLP-Q<br>MLP-T<br>MLP-Q-LR<br>MLP-T-LR | 0.632<br>0.653<br>0.647<br>0.646<br>0.640 | 0.856<br>0.854<br>0.861<br>0.857<br>0.861 | 0.495<br>0.464<br>0.447<br>0.455<br>0.439 | 3.204<br>3.163<br>3.149<br>3.184<br>3.207 | 0.854<br>0.859<br>0.864<br>0.863<br>0.868 | 0.818<br>0.816<br>0.821<br>0.811<br>0.818 | 0.720<br>0.721<br>0.720<br>0.720<br>0.724 | 5.686<br>5.766<br>5.577<br>5.394<br>5.508 | 0.912<br>0.922<br>0.923<br>0.923<br>0.924 | 0.964<br>0.968<br>0.967<br>0.969<br>0.968 | 0.747<br>0.750<br>0.749<br>0.747<br>0.747 |
| Transformer-L<br>Transformer-Q-L<br>Transformer-T-L<br>Transformer-Q-LR<br>Transformer-T-LR | 0.632<br>0.659<br>0.663<br>0.659<br>0.665 | 0.860<br>0.856<br>0.861<br>0.857<br>0.860 | 0.465<br>0.451<br>0.454<br>0.448<br>0.442 | 3.239<br>3.319<br>3.197<br>3.270<br>3.219 | 0.858<br>0.867<br>0.871<br>0.867<br>0.870 | 0.817<br>0.812<br>0.817<br>0.812<br>0.818 | 0.725<br>0.729<br>0.726<br>0.723<br>0.729 | 5.602<br>5.741<br>5.803<br>5.683<br>5.699 | 0.924<br>0.924<br>0.924<br>0.923<br>0.924 | 0.971<br>0.973<br>0.974<br>0.972<br>0.973 | 0.746<br>0.747<br>0.747<br>0.748<br>0.747 |

### Detected grid for Table 5

|  | GE ↑ | CH ↑ | CA ↓ | HO ↓ | AD ↑ | OT ↑ | HI ↑ | FB ↓ | SA ↑ | CO ↑ | MI ↓ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MLP<br>MLP-P<br>MLP-PL<br>MLP-PLR | 0.632<br>0.631<br>0.641<br>0.674 | 0.856<br>0.860<br>0.859<br>0.857 | 0.495<br>0.489<br>0.467<br>0.467 | 3.204<br>3.129<br>3.113<br>3.050 | 0.854<br>0.869<br>0.868<br>0.870 | 0.818<br>0.807<br>0.819<br>0.819 | 0.720<br>0.723<br>0.727<br>0.728 | 5.686<br>5.845<br>5.530<br>5.525 | 0.912<br>0.923<br>0.924<br>0.924 | 0.964<br>0.968<br>0.969<br>0.970 | 0.747<br>0.747<br>0.746<br>0.746 |
| Transformer-L<br>Transformer-PLR | 0.632<br>0.646 | 0.860<br>0.863 | 0.465<br>0.464 | 3.239<br>3.162 | 0.858<br>0.870 | 0.817<br>0.814 | 0.725<br>0.730 | 5.602<br>5.760 | 0.924<br>0.924 | 0.971<br>0.972 | 0.746<br>0.746 |

## PDF Page 008

```text
We consider three backbones: MLP, ResNet, and Transformer, since they are reported to be repre-
sentative of what baseline DL backbones are currently capable of [13, 18, 24, 39]. Note that we do
not include the attention-based models that also apply attention on the level of objects [24, 35, 39],
since this non-parametric component is orthogonal to the central topic of our work. The results are
summarized in Table 6.

Table 6: Results for ensembles of GBDT, the baseline DL models and their modifications using
different types of embeddings for numerical features. Notation follows Table 3 and Table 2. Due to
the limited precision, some different values are represented with the same figures.

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓
Avg. Rank

CatBoost
0.692
0.861
0.430
3.093
0.873
0.825
0.727
5.226
0.924
0.967 0.741 3.6 ± 2.9
XGBoost
0.683
0.859
0.434
3.152 0.875 0.827
0.726
5.338
0.919
0.969
0.742 4.6 ± 2.7

MLP
0.665
0.856
0.486
3.109
0.856
0.822
0.727
5.616
0.913
0.968
0.746 8.5 ± 2.6
MLP-LR
0.679
0.861
0.463
3.012
0.859
0.826
0.731
5.477
0.924
0.972
0.744 5.5 ± 2.7
MLP-Q-LR
0.682
0.859
0.433
3.080
0.867
0.818
0.724 5.144 0.924
0.974
0.745 5.1 ± 1.9
MLP-T-LR
0.673
0.861
0.435
3.099
0.870
0.821
0.727
5.409
0.924
0.973
0.746 5.1 ± 1.7
MLP-PLR
0.700 0.858
0.453 2.975 0.874 0.830 0.734 5.388 0.924 0.975
0.743 3.0 ± 2.4

ResNet
0.690
0.861
0.483
3.081
0.856
0.821
0.734
5.482
0.918
0.968
0.745 6.7 ± 3.3
ResNet-LR
0.672
0.862
0.450
2.992
0.859
0.822
0.733
5.415
0.923
0.971
0.743 5.6 ± 2.7
ResNet-Q-LR
0.674
0.859
0.427
3.066
0.868
0.815
0.729
5.309
0.923
0.976
0.746 4.7 ± 2.0
ResNet-T-LR
0.683
0.862 0.425 3.030
0.872
0.822
0.731
5.471
0.923
0.975
0.744 4.1 ± 1.9
ResNet-PLR
0.691
0.861
0.443
3.040 0.874 0.825
0.734
5.400
0.924
0.975
0.743 3.2 ± 1.3

Transformer-L
0.668
0.861
0.455
3.188
0.860
0.824
0.727
5.434
0.924
0.973
0.743 5.9 ± 2.2
Transformer-LR
0.666
0.861
0.446
3.193
0.861
0.824
0.733
5.430
0.924
0.973
0.743 5.2 ± 2.2
Transformer-Q-LR 0.690
0.857 0.425 3.143
0.868
0.818
0.726
5.471 0.924 0.975
0.744 4.4 ± 2.2
Transformer-T-LR
0.686
0.862 0.423 3.149
0.871
0.823
0.733
5.515
0.924 0.976 0.744 3.7 ± 2.2
Transformer-PLR
0.686 0.864 0.449
3.091
0.873
0.823
0.734
5.581 0.924 0.975
0.743 3.9 ± 2.5

The main takeaways for DL models:

• For most datasets, embeddings for numerical features can provide noticeable improvements for
three different backbones. Although the average rank is not a good metric for making subtle
conclusions, we highlight the impressive difference in average ranks between the MLP and
MLP-PLR models.
• The simplest LR embedding is a good baseline solution: although the performance gains are not
dramatic, its main advantage is consistency (e.g. see MLP vs MLP-LR).
• The PLR module provides the best average performance. Empirically, we observe σ (see
Equation 2) to be an important hyperparameter that should be tuned.
• Piecewise linear encoding (PLE) allows building well performing embeddings (e.g. T-LR, Q-LR).
In addition to that, PLE itself is worth attention because of its simplicity, interpretability and
efficiency (no computationally expensive periodic functions).
• Importantly, after the MLP-like architectures are coupled with embeddings for numerical
features, they perform on par with the Transformer-based models.

The main takeaway for the “DL vs GBDT” competition: embeddings for numerical features is a
significant design aspect that has a great potential for improving DL models and closing the gap with
GBDT on GBDT-friendly tasks. Let us illustrate this claim with several observations:

• The benchmark is initially biased to GBDT-friendly problems, which can be observed by
comparing GBDT solutions with the vanilla DL models (MLP, ResNet, Transformer-L).
• However, for the vast majority of the “backbone & dataset” pairs, proper embeddings are the
only thing needed to close the gap with GBDT. Exceptions (rather formal) include the MI
dataset and the following pairs: “ResNet & GE”, “Transformer & FB”, “Transformer & GE”,
“Transformer & OT”.
• Additionally, to the best of our knowledge, it is the first time when DL models perform on par
with GBDT on the well-known California Housing and Adult datasets.

That said, compared to GBDT models, efficiency can still be an issue for the considered DL architec-
tures. In any case, the trade-off completely depends on the specific use case and requirements.

8
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

|  | GE ↑ | CH ↑ | CA ↓ | HO ↓ | AD ↑ | OT ↑ | HI ↑ | FB ↓ | SA ↑ | CO ↑ | MI ↓ | Avg. Rank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CatBoost<br>XGBoost | 0.692<br>0.683 | 0.861<br>0.859 | 0.430<br>0.434 | 3.093<br>3.152 | 0.873<br>0.875 | 0.825<br>0.827 | 0.727<br>0.726 | 5.226<br>5.338 | 0.924<br>0.919 | 0.967<br>0.969 | 0.741<br>0.742 | 3.6 ± 2.9<br>4.6 ± 2.7 |
| MLP<br>MLP-LR<br>MLP-Q-LR<br>MLP-T-LR<br>MLP-PLR | 0.665<br>0.679<br>0.682<br>0.673<br>0.700 | 0.856<br>0.861<br>0.859<br>0.861<br>0.858 | 0.486<br>0.463<br>0.433<br>0.435<br>0.453 | 3.109<br>3.012<br>3.080<br>3.099<br>2.975 | 0.856<br>0.859<br>0.867<br>0.870<br>0.874 | 0.822<br>0.826<br>0.818<br>0.821<br>0.830 | 0.727<br>0.731<br>0.724<br>0.727<br>0.734 | 5.616<br>5.477<br>5.144<br>5.409<br>5.388 | 0.913<br>0.924<br>0.924<br>0.924<br>0.924 | 0.968<br>0.972<br>0.974<br>0.973<br>0.975 | 0.746<br>0.744<br>0.745<br>0.746<br>0.743 | 8.5 ± 2.6<br>5.5 ± 2.7<br>5.1 ± 1.9<br>5.1 ± 1.7<br>3.0 ± 2.4 |
| ResNet<br>ResNet-LR<br>ResNet-Q-LR<br>ResNet-T-LR<br>ResNet-PLR | 0.690<br>0.672<br>0.674<br>0.683<br>0.691 | 0.861<br>0.862<br>0.859<br>0.862<br>0.861 | 0.483<br>0.450<br>0.427<br>0.425<br>0.443 | 3.081<br>2.992<br>3.066<br>3.030<br>3.040 | 0.856<br>0.859<br>0.868<br>0.872<br>0.874 | 0.821<br>0.822<br>0.815<br>0.822<br>0.825 | 0.734<br>0.733<br>0.729<br>0.731<br>0.734 | 5.482<br>5.415<br>5.309<br>5.471<br>5.400 | 0.918<br>0.923<br>0.923<br>0.923<br>0.924 | 0.968<br>0.971<br>0.976<br>0.975<br>0.975 | 0.745<br>0.743<br>0.746<br>0.744<br>0.743 | 6.7 ± 3.3<br>5.6 ± 2.7<br>4.7 ± 2.0<br>4.1 ± 1.9<br>3.2 ± 1.3 |
| Transformer-L<br>Transformer-LR<br>Transformer-Q-LR<br>Transformer-T-LR<br>Transformer-PLR | 0.668<br>0.666<br>0.690<br>0.686<br>0.686 | 0.861<br>0.861<br>0.857<br>0.862<br>0.864 | 0.455<br>0.446<br>0.425<br>0.423<br>0.449 | 3.188<br>3.193<br>3.143<br>3.149<br>3.091 | 0.860<br>0.861<br>0.868<br>0.871<br>0.873 | 0.824<br>0.824<br>0.818<br>0.823<br>0.823 | 0.727<br>0.733<br>0.726<br>0.733<br>0.734 | 5.434<br>5.430<br>5.471<br>5.515<br>5.581 | 0.924<br>0.924<br>0.924<br>0.924<br>0.924 | 0.973<br>0.973<br>0.975<br>0.976<br>0.975 | 0.743<br>0.743<br>0.744<br>0.744<br>0.743 | 5.9 ± 2.2<br>5.2 ± 2.2<br>4.4 ± 2.2<br>3.7 ± 2.2<br>3.9 ± 2.5 |

## PDF Page 009

```text
5
Analysis

5.1
Comparing model sizes

To quantify the effect of embeddings for numerical features on model sizes, we report the parameter
counts in Table 7. Overall, introducing embeddings for numerical features can cause non-negligible
overhead in terms of model size. Importantly, the overhead in terms of size does not translate to the
same overhead in terms of training times and throughput. For example, the almost 2000-fold increase
in the parameter count for MLP-LR on the CH dataset results in only 1.5-fold increase in training
times. Finally, in practice, we observe that coupling MLP and ResNet with embedding modules leads
to architectures that are still faster than Transformer-based models.

Table 7: Parameter counts for MLP with different embedding modules. All the models are tuned and
the corresponding backbones are not identical in their sizes, so we take into account the fact that
different approaches require a different number of parameters to realize their full potential.

GE
CH
CA
HO
AD
OT
HI
FB
SA
CO
MI

MLP
2.0M
1.5K
43.5K
3.6M
5.3M 479.9K
25.8K
937.3K 5.8M
3.2M 276.5K
MLP-LR
×2.52 ×1931.03 ×25.05 ×1.28 ×0.35 ×12.53 ×68.16
×4.76 ×1.58 ×0.72 ×15.79
MLP-T
×1.58
×14.13
×7.97 ×0.43 ×0.04 ×2.27
×5.85
×0.47 ×0.59 ×0.74 ×3.85
MLP-T-LR ×1.61 ×463.55
×6.80 ×0.23 ×0.16 ×2.52 ×113.22 ×3.43 ×0.41 ×0.35 ×8.47
MLP-PLR ×1.73 ×250.24 ×12.94 ×1.07 ×0.66 ×8.05 ×110.57 ×4.93 ×0.64 ×0.44 ×9.57

5.2
Ablation study

Table 8: Comparing piecewise linear encoding (PLE) with the two variations described in subsec-
tion 5.2. Notation follows Table 3 and Table 2.

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓

MLP-Q (piecewise linear) 0.653 0.854 0.464 3.163 0.859 0.816 0.721 5.766
MLP-Q (binary)
0.652 0.815
0.462
3.200 0.860 0.810 0.720 5.748
MLP-Q (one-blob)
0.613
0.851 0.461 3.187 0.857
0.808
0.719 5.645

MLP-T (piecewise linear) 0.647 0.861 0.447 3.149 0.864 0.821 0.720
5.577
MLP-T (binary)
0.639
0.855
0.464 3.163 0.869 0.813
0.718
5.572
MLP-T (one-blob)
0.622
0.858
0.464 3.158 0.870 0.809 0.724 5.475

In this section, we compare two alternative binning-based encoding schemes with PLE (see subsec-
tion 3.2). The first one ("thermometer" [6]) sets the value 1 instead of the piecewise linear term (see
Equation 1). The second one is a generalized version of the one-blob encoding [29] (see subsec-
tion E.1 for details). The tuning and evaluation protocols are the same as in subsection 4.2. The
results in table Table 8 indicate that making the binning-based encoding piecewise linear is a good
default strategy.

5.3
Piecewise linear encoding as a feature preprocessing technique

It is known that data preprocessing, such as standardization or quantile transformation, is often crucial
for DL models for achieving competitive performance. Moreover, the performance can significantly
vary between different types of preprocessing. At the same time, PLE-representations contain only
values from [0, 1] and they are invariant to shifting and scaling, which makes PLE itself a general
feature preprocessing technique potentially suitable for DL models without the need to use traditional
preprocessing first.

To illustrate that, for datasets where the quantile transformation was used in section 4, we reevaluate
the tuned configurations of MLP, MLP-Q, and MLP-T with different preprocessing policies and
report the results in Table 9 (note that standardization is equivalent to no preprocessing for models
with PLE).

9
```

### Detected grid for Table 7

|  | GE | CH | CA | HO | AD | OT | HI | FB | SA | CO | MI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MLP<br>MLP-LR<br>MLP-T<br>MLP-T-LR<br>MLP-PLR | 2.0M<br>×2.52<br>×1.58<br>×1.61<br>×1.73 | 1.5K<br>×1931.03<br>×14.13<br>×463.55<br>×250.24 | 43.5K<br>×25.05<br>×7.97<br>×6.80<br>×12.94 | 3.6M<br>×1.28<br>×0.43<br>×0.23<br>×1.07 | 5.3M<br>×0.35<br>×0.04<br>×0.16<br>×0.66 | 479.9K<br>×12.53<br>×2.27<br>×2.52<br>×8.05 | 25.8K<br>×68.16<br>×5.85<br>×113.22<br>×110.57 | 937.3K<br>×4.76<br>×0.47<br>×3.43<br>×4.93 | 5.8M<br>×1.58<br>×0.59<br>×0.41<br>×0.64 | 3.2M<br>×0.72<br>×0.74<br>×0.35<br>×0.44 | 276.5K<br>×15.79<br>×3.85<br>×8.47<br>×9.57 |

### Detected grid for Table 8

|  | GE ↑ | CH ↑ | CA ↓ | HO ↓ | AD ↑ | OT ↑ | HI ↑ | FB ↓ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MLP-Q (piecewise linear)<br>MLP-Q (binary)<br>MLP-Q (one-blob) | 0.653<br>0.652<br>0.613 | 0.854<br>0.815<br>0.851 | 0.464<br>0.462<br>0.461 | 3.163<br>3.200<br>3.187 | 0.859<br>0.860<br>0.857 | 0.816<br>0.810<br>0.808 | 0.721<br>0.720<br>0.719 | 5.766<br>5.748<br>5.645 |
| MLP-T (piecewise linear)<br>MLP-T (binary)<br>MLP-T (one-blob) | 0.647<br>0.639<br>0.622 | 0.861<br>0.855<br>0.858 | 0.447<br>0.464<br>0.464 | 3.149<br>3.163<br>3.158 | 0.864<br>0.869<br>0.870 | 0.821<br>0.813<br>0.809 | 0.720<br>0.718<br>0.724 | 5.577<br>5.572<br>5.475 |

## PDF Page 010

```text
Table 9: Results for MLP and MLP with PLE for different types of data preprocessing. Solutions
using PLE are significantly less sensitive to data preprocessing. Notation follows Table 3 and Table 2.

GE ↑CH ↑CA ↓HO ↓AD ↑
HI ↑
FB ↓
SA ↑CO ↑MI ↓

MLP (none)
0.565 0.796 1.118 5.328 0.808 0.707 13.125 0.911 0.948 0.844
MLP (standard)
0.629 0.855 0.509 3.303 0.855 0.721 5.919 0.912 0.963 0.754
MLP (quantile)
0.632 0.856 0.495 3.204 0.854 0.720 5.686 0.912 0.964 0.747

MLP-Q (none)
0.654 0.851 0.463 3.162 0.860 0.721 5.889 0.922 0.968 0.754
MLP-Q (quantile) 0.653 0.854 0.464 3.163 0.859 0.721 5.766 0.922 0.968 0.750

MLP-T (none)
0.644 0.860 0.447 3.175 0.865 0.721 5.598 0.923 0.968 0.749
MLP-T (quantile) 0.647 0.861 0.447 3.149 0.864 0.720 5.577 0.923 0.967 0.749

First, the vanilla MLP often becomes unusable without preprocessing. Second, for the vanilla MLP,
it can be important to choose one specific type of preprocessing (CA, HO, FB, MI), which is less
pronounced for MLP-Q and not the case for MLP-T (though, this specific observation can be the
property of the benchmarks, not of MLP-T). Overall, the results indicate that models using PLE are
less sensitive to the initial preprocessing compared to the vanilla MLP. This is an additional benefit of
PLE-representations for practitioners since the aspect of preprocessing becomes less critical with PLE.

5.4
The “feature engineering” perspective

Table 10: The comparison of the effects of Periodic-based modules for XGBoost and MLP

CA ↓HO ↓HI ↑

XGBoost
0.436 3.160 0.724
XGBoost with Periodic 0.441 3.184 0.724

MLP
0.495 3.204 0.720
MLP-PL
0.467 3.113 0.727

At first sight, feature embeddings may resemble feature engineering and should be suitable for all
kinds of models. However, the proposed embedding schemes are motivated by DL-specific aspects of
training (see the motivational parts of subsection 3.2 and subsection 3.3). While our methods are
likely to transfer well to models with similar training properties (e.g. to linear models since those are
a special case of deep models), it is not the case in general. To illustrate that, we try adopting the
Periodic module for XGBoost by fixing the random coefficients from Equation 2. We also keep the
original features instead of dropping them. The tuning and evaluation protocols are the same as in
subsection 4.2. The results in Table 10 show that this technique, while being useful for DL models,
does not provide any benefits for XGBoost.

6
Conclusion & Future work

In this work, we have demonstrated that embeddings for numerical features are an important design
aspect of tabular DL architectures. Namely, it allows existing DL backbones to achieve noticeably
better results and significantly reduce the gap with Gradient Boosted Decision Trees. We have
described two approaches illustrating this phenomenon, one using the piecewise linear encoding of
original scalar values, and another using periodic functions. We have also shown that traditional
MLP-like models coupled with embeddings can perform on par with attention-based models.

Nevertheless, we have only scratched the surface of the new direction. For example, it is still to
be explained how exactly the discussed embedding modules help optimization on the fundamental
level. Additionally, we have considered only schemes where the same functional transformation was
applied to all features, which may be a suboptimal choice.

10
```

### Detected grid for Table 9

|  | GE ↑ CH ↑ CA ↓ HO ↓ AD ↑ | HI ↑ | FB ↓ | SA ↑ CO ↑ MI ↓ |
| --- | --- | --- | --- | --- |
| MLP (none)<br>MLP (standard)<br>MLP (quantile) | 0.565 0.796 1.118 5.328 0.808<br>0.629 0.855 0.509 3.303 0.855<br>0.632 0.856 0.495 3.204 0.854 | 0.707<br>0.721<br>0.720 | 13.125<br>5.919<br>5.686 | 0.911 0.948 0.844<br>0.912 0.963 0.754<br>0.912 0.964 0.747 |
| MLP-Q (none)<br>MLP-Q (quantile) | 0.654 0.851 0.463 3.162 0.860<br>0.653 0.854 0.464 3.163 0.859 | 0.721<br>0.721 | 5.889<br>5.766 | 0.922 0.968 0.754<br>0.922 0.968 0.750 |
| MLP-T (none)<br>MLP-T (quantile) | 0.644 0.860 0.447 3.175 0.865<br>0.647 0.861 0.447 3.149 0.864 | 0.721<br>0.720 | 5.598<br>5.577 | 0.923 0.968 0.749<br>0.923 0.967 0.749 |

### Detected grid for Table 10

|  | CA ↓ HO ↓ HI ↑ |
| --- | --- |
| XGBoost<br>XGBoost with Periodic | 0.436 3.160 0.724<br>0.441 3.184 0.724 |
| MLP<br>MLP-PL | 0.495 3.204 0.720<br>0.467 3.113 0.727 |

## PDF Page 011

```text
References

[1] T. Akiba, S. Sano, T. Yanase, T. Ohta, and M. Koyama. Optuna: A next-generation hyperparam-

eter optimization framework. In KDD, 2019.

[2] S. O. Arik and T. Pfister. Tabnet: Attentive interpretable tabular learning. arXiv, 1908.07442v5,

2020.

[3] S. Badirli, X. Liu, Z. Xing, A. Bhowmik, K. Doan, and S. S. Keerthi. Gradient boosting neural

networks: Grownet. arXiv, 2002.07971v2, 2020.

[4] P. Baldi, P. Sadowski, and D. Whiteson. Searching for exotic particles in high-energy physics

with deep learning. Nature Communications, 5, 2014.

[5] J. A. Blackard and D. J. Dean. Comparative accuracies of artificial neural networks and

discriminant analysis in predicting forest cover types from cartographic variables. Computers
and Electronics in Agriculture, 24(3):131–151, 2000.

[6] J. Buckman, A. Roy, C. Raffel, and I. J. Goodfellow. Thermometer encoding: One hot way to

resist adversarial examples. In International Conference on Learning Representations, 2018.

[7] T. Chen and C. Guestrin. Xgboost: A scalable tree boosting system. In SIGKDD, 2016.

[8] P. Covington, J. Adams, and E. Sargin. Deep neural networks for youtube recommendations. In

RecSys, 2016.

[9] G. Cybenko. Approximation by superpositions of a sigmoidal function. Math. Control. Signals

Syst., 2(4), 1989.

[10] A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, M. Dehghani,

M. Minderer, G. Heigold, S. Gelly, et al. An image is worth 16x16 words: Transformers for
image recognition at scale. In ICLR, 2021.

[11] J. Dougherty, R. Kohavi, and M. Sahami. Supervised and unsupervised discretization of

continuous features. In ICML, 1995.

[12] I. Goodfellow, Y. Bengio, and A. Courville. Deep learning. MIT press, 2016.

[13] Y. Gorishniy, I. Rubachev, V. Khrulkov, and A. Babenko. Revisiting deep learning models for

tabular data. In NeurIPS, 2021.

[14] H. Guo, B. Chen, R. Tang, W. Zhang, Z. Li, and X. He. An embedding learning framework for

numerical features in CTR prediction. In KDD, 2021.

[15] H. Hazimeh, N. Ponomareva, P. Mol, Z. Tan, and R. Mazumder. The tree ensemble layer:

Differentiability meets conditional computation. In ICML, 2020.

[16] K. Hornik. Approximation capabilities of multilayer feedforward networks. Neural Networks,

4(2), 1991.

[17] X. Huang, A. Khetan, M. Cvitkovic, and Z. Karnin. Tabtransformer: Tabular data modeling

using contextual embeddings. arXiv, 2012.06678v1, 2020.

[18] A. Kadra, M. Lindauer, F. Hutter, and J. Grabocka. Well-tuned simple nets excel on tabular

datasets. In NeurIPS, 2021.

[19] G. Ke, Q. Meng, T. Finley, T. Wang, W. Chen, W. Ma, Q. Ye, and T.-Y. Liu. Lightgbm: A highly

efficient gradient boosting decision tree. Advances in neural information processing systems,
30:3146–3154, 2017.

[20] R. Kelley Pace and R. Barry. Sparse spatial autoregressions. Statistics & Probability Letters, 33

(3):291–297, 1997.

[21] G. Klambauer, T. Unterthiner, A. Mayr, and S. Hochreiter. Self-normalizing neural networks.

In NIPS, 2017.

[22] R. Kohavi. Scaling up the accuracy of naive-bayes classifiers: a decision-tree hybrid. In KDD,

1996.

[23] R. Kohavi and M. Sahami. Error-based and entropy-based discretization of continuous features.

In KDD, pages 114–119. AAAI Press, 1996.

[24] J. Kossen, N. Band, C. Lyle, A. N. Gomez, T. Rainforth, and Y. Gal. Self-attention between

datapoints: Going beyond individual input-output pairs in deep learning. In NeurIPS, 2021.

11
```

## PDF Page 012

```text
[25] Y. Li, S. Si, G. Li, C. Hsieh, and S. Bengio. Learnable fourier features for multi-dimensional

spatial positional encoding. In NeurIPS, 2021.

[26] I. Loshchilov and F. Hutter. Decoupled weight decay regularization. In ICLR, 2019.

[27] R. C. B. Madeo, C. A. M. Lima, and S. M. Peres. Gesture unit segmentation using support

vector machines: segmenting gestures from rest positions. In Proceedings of the 28th Annual
ACM Symposium on Applied Computing, SAC, 2013.

[28] B. Mildenhall, P. P. Srinivasan, M. Tancik, J. T. Barron, R. Ramamoorthi, and R. Ng. Nerf:

Representing scenes as neural radiance fields for view synthesis. In ECCV, 2020.

[29] T. Müller, B. McWilliams, F. Rousselle, M. Gross, and J. Novák. Neural importance sampling.

ACM Trans. Graph., 38(5), 2019.

[30] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel,

P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, D. Cournapeau, M. Brucher,
M. Perrot, and E. Duchesnay. Scikit-learn: Machine learning in Python. Journal of Machine
Learning Research, 12:2825–2830, 2011.

[31] S. Popov, S. Morozov, and A. Babenko. Neural oblivious decision ensembles for deep learning

on tabular data. In ICLR, 2020.

[32] L. Prokhorenkova, G. Gusev, A. Vorobev, A. V. Dorogush, and A. Gulin. Catboost: unbiased

boosting with categorical features. In NeurIPS, 2018.

[33] T. Qin and T. Liu. Introducing LETOR 4.0 datasets. arXiv, 1306.2597v1, 2013.

[34] N. Rahaman, A. Baratin, D. Arpit, F. Draxler, M. Lin, F. A. Hamprecht, Y. Bengio, and A. C.

Courville. On the spectral bias of neural networks. In ICML, 2019.

[35] H. Ramsauer, B. Schäfl, J. Lehner, P. Seidl, M. Widrich, L. Gruber, M. Holzleitner, T. Adler,

D. P. Kreil, M. K. Kopp, G. Klambauer, J. Brandstetter, and S. Hochreiter. Hopfield networks is
all you need. In ICLR, 2021.

[36] R. Shwartz-Ziv and A. Armon. Tabular data: Deep learning is not all you need. arXiv,

2106.03253v1, 2021.

[37] K. Singh, R. K. Sandhu, and D. Kumar. Comment volume prediction using neural networks and

decision trees. In IEEE UKSim-AMSS 17th International Conference on Computer Modelling
and Simulation, UKSim, 2015.

[38] V. Sitzmann, J. N. P. Martel, A. W. Bergman, D. B. Lindell, and G. Wetzstein. Implicit neural

representations with periodic activation functions. In NeurIPS, 2020.

[39] G. Somepalli, M. Goldblum, A. Schwarzschild, C. B. Bruss, and T. Goldstein. SAINT: im-

proved neural networks for tabular data via row attention and contrastive pre-training. arXiv,
2106.01342v1, 2021.

[40] W. Song, C. Shi, Z. Xiao, Z. Duan, Y. Xu, M. Zhang, and J. Tang. Autoint: Automatic feature

interaction learning via self-attentive neural networks. In CIKM, 2019.

[41] D. Sundararaman, S. Si, V. Subramanian, G. Wang, D. Hazarika, and L. Carin. Methods for

numeracy-preserving word embeddings. In Proceedings of the 2020 Conference on Empirical
Methods in Natural Language Processing, 2020.

[42] M. Tancik, P. P. Srinivasan, B. Mildenhall, S. Fridovich-Keil, N. Raghavan, U. Singhal, R. Ra-

mamoorthi, J. T. Barron, and R. Ng. Fourier features let networks learn high frequency functions
in low dimensional domains. In NeurIPS, 2020.

[43] R. Turner, D. Eriksson, M. McCourt, J. Kiili, E. Laaksonen, Z. Xu, and I. Guyon. Bayesian

optimization is superior to random search for machine learning hyperparameter tuning: Analysis
of the black-box optimization challenge 2020. arXiv, https://arxiv.org/abs/2104.10201v1, 2021.

[44] J. Vanschoren, J. N. van Rijn, B. Bischl, and L. Torgo. Openml: networked science in machine

learning. arXiv, 1407.7722v1, 2014.

[45] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A. N. Gomez, L. Kaiser, and

I. Polosukhin. Attention is all you need. In NIPS, 2017.

[46] R. Wang, B. Fu, G. Fu, and M. Wang. Deep & cross network for ad click predictions. In

ADKDD, 2017.

12
```

## PDF Page 013

```text
Checklist

1. For all authors...
(a) Do the main claims made in the abstract and introduction accurately reflect the paper’s

contributions and scope? [Yes]
(b) Did you describe the limitations of your work? [Yes] See the analysis in subsection 5.1.

(c) Did you discuss any potential negative societal impacts of your work? [N/A] The work

focuses on a generic aspect of deep learning models.
(d) Have you read the ethics review guidelines and ensured that your paper conforms to

them? [Yes]
2. If you are including theoretical results...
(a) Did you state the full set of assumptions of all theoretical results? [N/A] We do not

include theoretical results.
(b) Did you include complete proofs of all theoretical results? [N/A] We do not include

theoretical results.
3. If you ran experiments...
(a) Did you include the code, data, and instructions needed to reproduce the main ex-

perimental results (either in the supplemental material or as a URL)? [Yes] See the
supplementary material.
(b) Did you specify all the training details (e.g., data splits, hyperparameters, how they

were chosen)? [Yes] The supplementary material includes the script used to create
data splits. The hyperparameters are either explicitly described in subsection 4.2 and
supplementary material, or tuned as described in subsection 4.2.
(c) Did you report error bars (e.g., with respect to the random seed after running exper-

iments multiple times)? [Yes] We provide standard deviations in the supplementary
material, see Table 18 and see Table 19
(d) Did you include the total amount of compute and the type of resources used (e.g., type

of GPUs, internal cluster, or cloud provider)? [Yes] The experiment reports included
in the supplementary material provide the information about the used hardware and
execution times.
4. If you are using existing assets (e.g., code, data, models) or curating/releasing new assets...
(a) If your work uses existing assets, did you cite the creators? [Yes] See Appendix C.
(b) Did you mention the license of the assets? [Yes] In the README.md file in the supple-

mentary material, we refer to the original licenses of the used datasets.
(c) Did you include any new assets either in the supplemental material or as a URL? [N/A]

We do not provide new datasets.
(d) Did you discuss whether and how consent was obtained from people whose data you’re

using/curating? [N/A] We use publicly available datasets.
(e) Did you discuss whether the data you are using/curating contains personally identifiable

information or offensive content? [N/A] We use publicly available datasets.
5. If you used crowdsourcing or conducted research with human subjects...
(a) Did you include the full text of instructions given to participants and screenshots, if

applicable? [N/A] We did not use crowdsourcing. We did not conduct research with
human subjects.
(b) Did you describe any potential participant risks, with links to Institutional Review

Board (IRB) approvals, if applicable? [N/A] We did not use crowdsourcing. We did
not conduct research with human subjects.
(c) Did you include the estimated hourly wage paid to participants and the total amount

spent on participant compensation? [N/A] We did not use crowdsourcing. We did not
conduct research with human subjects.

13
```

## PDF Page 014

```text
Supplementary material

A
MLP with embeddings for numerical features

We provide visual explanation of how embeddings are passed to MLP in Figure 2 and Figure 3. Also,
we provide the formal explanation in Equation 3 (categorical features are omitted for simplicity).

Figure 3: The same MLP as in Figure 2, but now
with embeddings for numerical features.

Figure 2: The vanilla MLP. The model
takes two numerical features as input.

MLP(z1, . . . , zk) = MLP (concat[z1, . . . , zk])
concat[z1, . . . , zk] ∈Rd1+... +dk
(3)

B
Target-aware piecewise linear encoding

We provide visualisation of target-aware PLE (subsubsection 3.2.2) in Figure 4.

yes

no

yes

yes

no

no

Figure 4: Obtaining bins for PLE from decision trees.

14
```

[EXTRACTION_LIMITATION: physical PDF page 014: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
C
Additional details on datasets

Table 11: Details on datasets, used for experiments

Abbr
Name
# Train # Validation
# Test
# Num # Cat Task type Batch size

GE
Gesture Phase
6318
1580
1975
32
0
Multiclass
128
CH
Churn Modelling
6400
1600
2000
10
1
Binclass
128
CA
California Housing
13209
3303
4128
8
0
Regression
256
HO
House 16H
14581
3646
4557
16
0
Regression
256
AD
Adult
26048
6513
16281
6
8
Binclass
256
OT
Otto Group Products
39601
9901
12376
93
0
Multiclass
512
HI
Higgs Small
62751
15688
19610
28
0
Binclass
512
FB
Facebook Comments Volume
157638
19722
19720
50
1
Regression
512
SA
Santander Customer Transactions 128000
32000
40000
200
0
Binclass
1024
CO
Covertype
371847
92962
116203
54
0
Multiclass
1024
MI
MSLR-WEB10K (Fold 1)
723412
235259
241521
136
0
Regression
1024

We used the following datasets:

• Gesture Phase Prediction (Madeo et al. [27])
• Churn Modeling2
• California Housing (real estate data, Kelley Pace and Barry [20])
• House 16H3
• Adult (income estimation, Kohavi [22])
• Otto Group Product Classification4
• Higgs (simulated physical particles, Baldi et al. [4]; we use the version with 98K samples
available in the OpenML repository [44])
• Santander Customer Transaction Prediction5
• Facebook Comments (Singh et al. [37])
• Covertype (forest characteristics, Blackard and Dean. [5])
• Microsoft (search queries, Qin and Liu [33]). We follow the pointwise approach to learning-to-
rank and treat this ranking problem as a regression problem.

D
Additional analysis

D.1
Testing quantile-based PLE on the synthetic GBDT-friendly dataset

In this section, we apply the quantile-based piecewise linear encoding (described in subsubsec-
tion 3.2.1 to MLP and Transformer on the synthetic GBDT-friendly dataset described in section 5.1
in Gorishniy et al. [13]. In a nutshell, features of this dataset are sampled randomly from N(0, 1),
and the target is produced by an ensemble of randomly constructed decision trees applied to the
sampled features. This task turns out to be easy for GBDT, but hard for traditional DL models [13].
The results are visualized in Figure 5. As the plot shows, PLE-representations can be helpful for both
MLP and Transformer backbones. In the considered synthetic setup, increasing the number of bins
leads to better results, however, in practice, using too many bins can lead to overfitting; therefore, we
recommend tuning the number of bins based on a validation set.

Technical details. Our dataset has 10, 000 objects, 8 features and the target was produced by 16
decision trees of depth 6. CatBoost is trained with the default hyperparameters. Transformer is
trained with the default hyperparameters of FT-Transformer. The MLP backbone has four layers of
size 256 each. Importantly, the task GBDT-friendly, which can be illustrated by the performance of
the tuned MLP: 0.2229 ± 0.0055 (it is still worse than the performance of CatBoost). The remaining
details can be found in the source code.

2https://www.kaggle.com/shrutimechlearn/churn-modelling
3https://www.openml.org/d/574
4https://www.kaggle.com/c/otto-group-product-classification-challenge/data
5https://www.kaggle.com/c/santander-customer-transaction-prediction

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 11

| Abbr | Name | # Train # Validation | # Test | # Num # Cat | Task type | Batch size |
| --- | --- | --- | --- | --- | --- | --- |
| GE<br>CH<br>CA<br>HO<br>AD<br>OT<br>HI<br>FB<br>SA<br>CO<br>MI | Gesture Phase<br>Churn Modelling<br>California Housing<br>House 16H<br>Adult<br>Otto Group Products<br>Higgs Small<br>Facebook Comments Volume<br>Santander Customer Transactions<br>Covertype<br>MSLR-WEB10K (Fold 1) | 6318 1580<br>6400 1600<br>13209 3303<br>14581 3646<br>26048 6513<br>39601 9901<br>62751 15688<br>157638 19722<br>128000 32000<br>371847 92962<br>723412 235259 | 1975<br>2000<br>4128<br>4557<br>16281<br>12376<br>19610<br>19720<br>40000<br>116203<br>241521 | 32 0<br>10 1<br>8 0<br>16 0<br>6 8<br>93 0<br>28 0<br>50 1<br>200 0<br>54 0<br>136 0 | Multiclass<br>Binclass<br>Regression<br>Regression<br>Binclass<br>Multiclass<br>Binclass<br>Regression<br>Binclass<br>Multiclass<br>Regression | 128<br>128<br>256<br>256<br>256<br>512<br>512<br>512<br>1024<br>1024<br>1024 |

## PDF Page 016

```text
0.40

0.35

MLP
MLP-Q
Transformer
Transformer-Q
CatBoost

0.30

RMSE

0.25

0.20

0.15

0.10

2
4
8
16
32
64
128
256
512
1024
2048
# bins

Figure 5: RMSE (averaged over five random seeds) of different approaches on the same synthetic
GBDT-friendly task. Using PLE-representations (“-Q”) instead of scalar values improves the perfor-
mance of MLP and Transformer. Note that in practice, increasing the number of bins does not always
lead to better results.

D.2
Fourier features

In this section, we test Fourier features implemented exactly as in Tancik et al. [42], i.e. pre-activation
coefficients are not trained and features are mixed right from the start. Importantly, the latter means
that this approach is not covered by the embedding framework described in subsection 3.1. As
reported in Table 12, MLP equipped with the original Fourier features does not perform well even
compared to the vanilla MLP. So, it seems to be important to embed each feature separately as
described in subsection 3.1.

Table 12: Results for the vanilla MLP and MLP equipped with Fourier features [42]. Notation follows
Table 3 and Table 2.

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

MLP
0.632 0.856 0.495 3.204 0.854 0.818 0.720 5.686 0.912 0.964 0.747
MLP (Fourier features) 0.612
0.845 0.495 3.267 0.858 0.810
0.711
5.767 0.915 0.961
0.749

E
Implementation details

We mostly follow Gorishniy et al. [13] in terms of the tuning, training and evaluation protocols.

Data preprocessing. Preliminary data preprocessing is known to be crucial for the optimization of
tabular DL models. For each dataset, the same preprocessing was used for all deep models for a
fair comparison. For all datasets except for Otto Group Product Classification, we use the quantile
transformation from the Scikit-learn library [30]. For Otto Group Product Classification, we do
not apply any feature preprocessing. We also apply standardization to regression targets for all
algorithms.

Tuning. For every dataset, we carefully tune each model’s hyperparameters. The best hyperparameters
are the ones that perform best on the validation set, so the test set is never used for tuning. For most
algorithms, we use the Optuna library [1] to run Bayesian optimization (the Tree-Structured Parzen
Estimator algorithm), which is reported to be superior to random search [43]. The search spaces for
all hyperparameters are reported in the appendix.

Evaluation. For each tuned configuration, we run 15 experiments with different random seeds and
report the average performance on the test set.

16
```

[EXTRACTION_LIMITATION: physical PDF page 016: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 12 on physical PDF page 016: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 017

```text
Ensembles. For each model-dataset pair, we obtain three ensembles by splitting the 15 single models
into three disjoint groups of equal size and averaging predictions of single models within each group.

Neural networks. The implementations of the MLP, ResNet, and Transformer backbones are taken
from Gorishniy et al. [13]. We minimize cross-entropy for classification problems and mean squared
error for regression problems. We use the AdamW optimizer [26]. We do not apply learning rate
schedules. For each dataset, we use a predefined batch size (see Appendix C for the specific values).
We continue training until there are patience + 1 consecutive epochs without improvements on the
validation set; we set patience = 16 for all models.

Categorical features. For CatBoost, we employ the built-in support for categorical features. For all
other algorithms, we use the one-hot encoding.

E.1
One-blob encoding

In subsection 5.2, we used a slightly generalized version of the original one-blob encoding [29].
Namely, while the original sets the width of the kernel to T −1 (T is the number of bins), we set it to
T −γ and tune γ.

E.2
Hyperparameter tuning configurations

E.3
CatBoost

We fix and do not tune the following hyperparameters:

• early-stopping-rounds = 50

• od-pval = 0.001

• iterations = 2000

For tuning on the MI and CO datasets, we set the task_type parameter to “GPU”. In all other cases
(including the evaluation on these two datasets), we set this parameter to “CPU”.

Table 13: CatBoost hyperparameter space

Parameter
Distribution

Max depth
UniformInt[1, 10]
Learning rate
LogUniform[0.001, 1]
Bagging temperature
Uniform[0, 1]
L2 leaf reg
LogUniform[1, 10]
Leaf estimation iterations
UniformInt[1, 10]

# Iterations
100

E.4
XGBoost

We fix and do not tune the following hyperparameters:

• booster = "gbtree"

• early-stopping-rounds = 50

• n-estimators = 2000

17
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 13

| Parameter | Distribution |
| --- | --- |
| Max depth | UniformInt[1, 10] |
| Learning rate | LogUniform[0.001, 1] |
| Bagging temperature | Uniform[0, 1] |
| L2 leaf reg | LogUniform[1, 10] |
| Leaf estimation iterations | UniformInt[1, 10] |
| # Iterations | 100 |

## PDF Page 018

```text
Table 14: XGBoost hyperparameter space.

Parameter
Distribution

Max depth
UniformInt[3, 10]
Min child weight
LogUniform[0.0001, 100]
Subsample
Uniform[0.5, 1]
Learning rate
LogUniform[0.001, 1]
Col sample by tree
Uniform[0.5, 1]
Gamma
{0, LogUniform[0.001, 100]}
Lambda
{0, LogUniform[0.1, 10]}

# Iterations
100

E.5
MLP

Table 15: MLP hyperparameter space.

Parameter
Distribution

# Layers
UniformInt[1, 16]
Layer size
UniformInt[1, 1024]
Dropout
{0, Uniform[0, 0.5]}
Learning rate
LogUniform[5e-5, 0.005]
Weight decay
{0, LogUniform[1e-6, 1e-3]}

# Iterations
100

E.6
ResNet

Table 16: ResNet hyperparameter space.

Parameter
Distribution

# Layers
UniformInt[1, 8]
Layer size
UniformInt[32, 512]
Hidden factor
Uniform[1, 4]
Hidden dropout
Uniform[0, 0.5]
Residual dropout
{0, Uniform[0, 0.5]}
Learning rate
LogUniform[5e-5, 0.005]
Weight decay
{0, LogUniform[1e-6, 1e-3]}

# Iterations
100

18
```

### Detected grid for Table 14

| Parameter | Distribution |
| --- | --- |
| Max depth | UniformInt[3, 10] |
| Min child weight | LogUniform[0.0001, 100] |
| Subsample | Uniform[0.5, 1] |
| Learning rate | LogUniform[0.001, 1] |
| Col sample by tree | Uniform[0.5, 1] |
| Gamma | {0, LogUniform[0.001, 100]} |
| Lambda | {0, LogUniform[0.1, 10]} |
| # Iterations | 100 |

### Detected grid for Table 15

| Parameter | Distribution |
| --- | --- |
| # Layers | UniformInt[1, 16] |
| Layer size | UniformInt[1, 1024] |
| Dropout | {0, Uniform[0, 0.5]} |
| Learning rate | LogUniform[5e-5, 0.005] |
| Weight decay | {0, LogUniform[1e-6, 1e-3]} |
| # Iterations | 100 |

### Detected grid for Table 16

| Parameter | Distribution |
| --- | --- |
| # Layers | UniformInt[1, 8] |
| Layer size | UniformInt[32, 512] |
| Hidden factor | Uniform[1, 4] |
| Hidden dropout | Uniform[0, 0.5] |
| Residual dropout | {0, Uniform[0, 0.5]} |
| Learning rate | LogUniform[5e-5, 0.005] |
| Weight decay | {0, LogUniform[1e-6, 1e-3]} |
| # Iterations | 100 |

## PDF Page 019

```text
E.7
Transformer

Table 17: Transformer hyperparameter space. Here (A) = {SA, CO, MI} and (B) = the rest

Parameter
(Datasets) Distribution

# Layers
(A) UniformInt[2, 4], (B) UniformInt[1, 4]
Embedding size
(A) UniformInt[192, 512], (B) UniformInt[96, 512]
Residual dropout
(A) Const(0.0), (B) {0, Uniform[0, 0.2]}
Attention dropout
(A,B) Uniform[0, 0.5]
FFN dropout
(A,B) Uniform[0, 0.5]
FFN factor
(A,B) Uniform[2/3, 8/3]
Learning rate
(A) LogUniform[1e-5, 3e-4], (B) LogUniform[1e-5, 1e-3]
Weight decay
(A) Const(1e-5), (B) LogUniform[1e-6, 1e-4]

# Iterations
(A) 50, (B) 100

E.8
Embedding hyperparameters

The distribution for the output dimensions of linear layers is UniformInt[1, 128].

PLE. We share the same hyperparameter space for PLE across all datasets and models. For the
quantile-based PLE, the distribution for the number of quantiles is UniformInt[2, 256]. For the
target-aware (tree-based) PLE, the distribution for the number of leaves is UniformInt[2, 256], the
distribution for the minimum number of items per leaf is UniformInt[1, 128] and the distribution for
the minimum information gain required for making a split is LogUniform[1e-9, 0.01].

Periodic. The distribution for k (see Equation 2) is UniformInt[1, 128].

F
Extended tables with experimental results

The scores with standard deviations for single models and ensembles are provided in Table 18 and
Table 19 respectively. Please, refer to Table 2 to learn about the model names.

Additionally, we include the results for the DICE embeddings [41], which is a general way to
represent numbers with vectors introduced in the context of NLP. The results though demonstrate
that it is a suboptimal approach in tabular data problems.

19
```

### Detected grid for Table 17

| Parameter | (Datasets) Distribution |
| --- | --- |
| # Layers | (A) UniformInt[2, 4], (B) UniformInt[1, 4] |
| Embedding size | (A) UniformInt[192, 512], (B) UniformInt[96, 512] |
| Residual dropout | (A) Const(0.0), (B) {0, Uniform[0, 0.2]} |
| Attention dropout | (A,B) Uniform[0, 0.5] |
| FFN dropout | (A,B) Uniform[0, 0.5] |
| FFN factor | (A,B) Uniform[2/3, 8/3] |
| Learning rate | (A) LogUniform[1e-5, 3e-4], (B) LogUniform[1e-5, 1e-3] |
| Weight decay | (A) Const(1e-5), (B) LogUniform[1e-6, 1e-4] |
| # Iterations | (A) 50, (B) 100 |

## PDF Page 020

```text
CatBoost
0.683±4.7e-3 0.861±3.5e-3 0.433±1.8e-3 3.115±1.9e-2 0.872±9.0e-4 0.824±1.1e-3 0.726±1.0e-3 5.324±4.1e-2 0.923±3.6e-4 0.966±3.3e-4 0.743±3.1e-4
XGBoost
0.678±4.9e-3 0.858±2.2e-3 0.436±2.5e-3 3.160±6.9e-3 0.874±8.2e-4 0.825±2.3e-3 0.724±1.0e-3 5.383±2.9e-2 0.918±5.0e-3 0.969±6.1e-4 0.742±1.6e-4

MLP
0.632±1.4e-2 0.856±2.8e-3 0.495±4.3e-3 3.204±4.0e-2 0.854±1.6e-3 0.818±3.1e-3 0.720±2.3e-3 5.686±4.7e-2 0.912±4.3e-4 0.964±8.6e-4 0.747±2.5e-4
MLP-L
0.639±1.3e-2 0.861±2.1e-3 0.475±5.4e-3 3.123±4.5e-2 0.856±1.6e-3 0.820±1.5e-3 0.723±1.6e-3 5.684±4.5e-2 0.916±3.5e-4 0.963±9.3e-4 0.748±4.1e-4
MLP-LR
0.642±1.5e-2 0.860±3.0e-3 0.471±2.6e-3 3.084±2.7e-2 0.857±1.9e-3 0.819±1.6e-3 0.726±1.9e-3 5.625±5.6e-2 0.923±3.1e-4 0.963±1.4e-3 0.746±3.9e-4
MLP-LRLR
0.654±1.7e-2 0.861±2.6e-3 0.460±3.8e-3 3.070±3.6e-2 0.857±1.4e-3 0.819±2.2e-3 0.725±1.2e-3 5.551±4.6e-2 0.923±3.0e-4 0.963±1.4e-3 0.746±3.0e-4
MLP-Q
0.653±8.9e-3 0.854±3.0e-3 0.464±3.1e-3 3.163±3.1e-2 0.859±1.6e-3 0.816±2.6e-3 0.721±1.0e-3 5.766±5.3e-2 0.922±6.3e-4 0.968±6.9e-4 0.750±3.7e-4
MLP-Q-LR
0.646±6.3e-3 0.857±2.6e-3 0.455±3.4e-3 3.184±3.1e-2 0.863±1.7e-3 0.811±1.8e-3 0.720±1.5e-3 5.394±1.5e-1 0.923±6.1e-4 0.969±4.8e-4 0.747±3.9e-4
MLP-Q-LRLR
0.644±6.2e-3 0.859±2.2e-3 0.452±4.3e-3 3.118±4.6e-2 0.869±1.5e-3 0.812±2.5e-3 0.724±1.3e-3 5.618±2.0e-1 0.924±4.5e-4 0.969±1.2e-3 0.748±4.6e-4
MLP-T
0.647±5.7e-3 0.861±1.1e-3 0.447±2.0e-3 3.149±5.2e-2 0.864±6.3e-4 0.821±1.8e-3 0.720±1.9e-3 5.577±3.7e-2 0.923±3.0e-4 0.967±1.1e-3 0.749±4.4e-4
MLP-T-LR
0.640±6.9e-3 0.861±2.0e-3 0.439±3.7e-3 3.207±5.2e-2 0.868±1.1e-3 0.818±1.3e-3 0.724±1.7e-3 5.508±3.0e-2 0.924±2.4e-4 0.968±7.2e-4 0.747±5.7e-4
MLP-T-LRLR
0.629±1.0e-2 0.857±2.4e-3 0.446±3.6e-3 3.153±4.0e-2 0.870±9.9e-4 0.818±2.1e-3 0.725±1.3e-3 5.553±2.4e-2 0.924±3.6e-4 0.967±8.5e-4 0.748±5.8e-4
MLP-P
0.631±1.7e-2 0.860±3.1e-3 0.489±2.4e-3 3.129±4.3e-2 0.869±1.5e-3 0.807±4.3e-3 0.723±1.5e-3 5.845±6.4e-2 0.923±4.3e-4 0.968±9.0e-4 0.747±3.1e-4
MLP-PL
0.641±1.0e-2 0.859±2.4e-3 0.467±2.9e-3 3.113±3.1e-2 0.868±1.1e-3 0.819±1.7e-3 0.727±1.7e-3 5.530±9.5e-2 0.924±4.0e-4 0.969±5.0e-4 0.746±2.6e-4
MLP-PLR
0.674±1.0e-2 0.857±2.4e-3 0.467±5.8e-3 3.050±3.4e-2 0.870±1.0e-3 0.819±2.0e-3 0.728±1.6e-3 5.525±3.5e-2 0.924±4.0e-4 0.970±9.5e-4 0.746±3.0e-4
MLP-PLRLR
0.676±1.6e-2 0.863±3.1e-3 0.456±3.7e-3 3.038±2.3e-2 0.871±1.4e-3 0.818±1.7e-3 0.725±1.6e-3 5.606±8.9e-2 0.924±2.8e-4 0.968±2.0e-3 0.744±2.8e-4
MLP-AutoDis
0.649±1.2e-2 0.857±3.2e-3 0.474±5.1e-3 3.165±1.8e-2 0.859±1.3e-3 0.807±2.4e-3 0.725±1.9e-3 5.670±6.1e-2 0.924±3.0e-4 0.963±8.7e-4
–

MLP-DICE
0.610±1.2e-2 0.858±2.9e-3 0.491±3.0e-3 3.146±3.5e-2 0.860±1.4e-3 0.778±4.9e-3 0.720±9.8e-4 5.726±3.6e-2 0.920±4.8e-4 0.964±1.1e-3 0.748±2.9e-4

ResNet
0.655±2.0e-2 0.858±3.1e-3 0.490±5.0e-3 3.153±3.6e-2 0.855±8.9e-4 0.817±3.4e-3 0.729±2.1e-3 5.681±5.3e-2 0.916±5.0e-4 0.965±8.3e-4 0.747±4.1e-4
ResNet-L
0.644±1.9e-2 0.859±1.8e-3 0.490±6.6e-3 3.126±5.6e-2 0.855±1.4e-3 0.813±2.2e-3 0.730±9.7e-4 5.758±8.0e-2 0.915±4.3e-4 0.964±1.8e-3 0.747±4.7e-4
ResNet-LR
0.635±2.3e-2 0.861±2.2e-3 0.465±3.5e-3 3.096±5.8e-2 0.856±1.6e-3 0.815±3.3e-3 0.729±1.3e-3 5.574±7.4e-2 0.922±4.4e-4 0.967±8.8e-4 0.746±4.4e-4
ResNet-Q
0.658±8.0e-3 0.858±2.4e-3 0.454±3.6e-3 3.251±3.8e-2 0.860±1.3e-3 0.811±1.6e-3 0.718±1.0e-3 5.828±9.3e-2 0.921±9.1e-4 0.970±5.7e-4 0.749±2.9e-4
ResNet-Q-LR
0.650±9.2e-3 0.854±4.2e-3 0.446±5.1e-3 3.217±5.2e-2 0.865±2.2e-3 0.808±2.6e-3 0.722±1.9e-3 5.514±6.0e-2 0.922±5.9e-4 0.972±3.7e-4 0.748±5.0e-4
ResNet-T
0.657±9.0e-3 0.859±2.9e-3 0.441±3.2e-3 3.151±5.9e-2 0.866±1.8e-3 0.817±1.7e-3 0.724±2.0e-3 5.781±4.1e-2 0.923±6.0e-4 0.970±1.1e-3 0.749±7.8e-4
ResNet-T-LR
0.650±1.2e-2 0.861±2.0e-3 0.438±2.9e-3 3.163±6.1e-2 0.870±1.5e-3 0.813±2.5e-3 0.725±1.6e-3 5.687±5.9e-2 0.922±8.1e-4 0.972±3.7e-4 0.748±6.1e-4
ResNet-P
0.630±1.8e-2 0.858±3.1e-3 0.471±6.5e-3 3.147±2.9e-2 0.866±1.7e-3 0.812±1.6e-3 0.729±7.0e-4 5.566±7.5e-2 0.922±6.7e-4 0.968±7.7e-4 0.747±6.3e-4
ResNet-PLR
0.651±1.3e-2 0.859±3.7e-3 0.461±4.2e-3 3.188±7.3e-2 0.869±1.7e-3 0.816±2.5e-3 0.728±1.8e-3 5.582±4.9e-2 0.923±5.9e-4 0.972±5.1e-4 0.747±6.4e-4

Transformer-L
0.632±2.0e-2 0.860±3.0e-3 0.465±4.8e-3 3.239±3.2e-2 0.858±1.3e-3 0.817±2.3e-3 0.725±3.2e-3 5.602±4.8e-2 0.924±4.4e-4 0.971±6.8e-4 0.746±5.7e-4
Transformer-LR
0.614±4.5e-2 0.860±2.2e-3 0.456±3.7e-3 3.261±5.6e-2 0.858±1.6e-3 0.817±2.2e-3 0.729±1.5e-3 5.644±5.5e-2 0.924±3.9e-4 0.971±7.6e-4 0.746±5.8e-4
Transformer-Q-L
0.659±8.7e-3 0.856±5.9e-3 0.451±5.4e-3 3.319±4.2e-2 0.867±1.6e-3 0.812±2.6e-3 0.729±2.9e-3 5.741±4.5e-2 0.924±3.8e-4 0.973±6.1e-4 0.747±7.9e-4
Transformer-Q-LR 0.659±1.2e-2 0.857±2.0e-3 0.448±6.1e-3 3.270±4.6e-2 0.867±1.1e-3 0.812±2.5e-3 0.723±3.3e-3 5.683±4.8e-2 0.923±5.8e-4 0.972±4.2e-4 0.748±7.7e-4

Transformer-T-L
0.663±7.4e-3 0.861±1.4e-3 0.454±4.7e-3 3.197±2.9e-2 0.871±1.4e-3 0.817±2.6e-3 0.726±1.7e-3 5.803±6.5e-2 0.924±3.3e-4 0.974±4.5e-4 0.747±6.5e-4
Transformer-T-LR
0.665±6.6e-3 0.860±3.4e-3 0.442±5.3e-3 3.219±3.2e-2 0.870±1.5e-3 0.818±2.6e-3 0.729±1.4e-3 5.699±6.7e-2 0.924±4.4e-4 0.973±5.6e-4 0.747±8.4e-4
Transformer-PLR
0.646±2.0e-2 0.863±2.7e-3 0.464±2.8e-3 3.162±4.2e-2 0.870±1.5e-3 0.814±2.1e-3 0.730±1.9e-3 5.760±1.1e-1 0.924±5.2e-4 0.972±1.1e-3 0.746±5.9e-4

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

Table 18: Extended results for single models

20
```

[EXTRACTION_LIMITATION: physical PDF page 020: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 18 on physical PDF page 020: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 021

```text
CatBoost
0.692±1.9e-3
0.861±2.4e-4
0.430±1.1e-3 3.093±5.1e-3 0.873±5.1e-4 0.825±4.7e-4 0.727±3.6e-4 5.226±1.3e-2 0.924±1.0e-4 0.967±1.4e-4 0.741±1.4e-4
XGBoost
0.683±1.3e-3
0.859±2.4e-4
0.434±7.1e-4 3.152±1.2e-3 0.875±5.5e-4 0.827±8.4e-4 0.726±8.1e-4 5.338±1.9e-2 0.919±4.8e-4 0.969±8.8e-5 0.742±5.3e-5

MLP
0.665±2.7e-3
0.856±1.2e-3
0.486±7.8e-4 3.109±1.0e-2 0.856±4.6e-4 0.822±8.0e-4 0.727±1.7e-3 5.616±7.6e-3 0.913±8.2e-5 0.968±4.8e-4 0.746±1.1e-4
MLP-L
0.670±3.2e-3
0.862±1.5e-3
0.471±4.7e-4 3.021±1.1e-2 0.857±5.9e-4 0.824±1.1e-3 0.728±2.7e-4 5.508±2.1e-2 0.916±1.5e-4 0.971±6.8e-5 0.746±2.3e-4
MLP-LR
0.679±4.9e-3
0.861±9.4e-4
0.463±1.9e-3 3.012±1.8e-3 0.859±8.0e-4 0.826±1.6e-3 0.731±1.1e-3 5.477±3.6e-2 0.924±7.1e-5 0.972±7.6e-5 0.744±1.6e-4
MLP-LRLR
0.676±4.8e-3
0.863±1.4e-3
0.453±1.1e-3 3.017±1.1e-2 0.858±1.6e-4 0.828±1.3e-3 0.725±5.9e-4 5.427±2.1e-2 0.924±1.2e-4 0.973±1.8e-4 0.744±1.8e-4
MLP-Q
0.677±4.8e-3
0.856±1.4e-3
0.458±1.7e-4 3.080±1.5e-2 0.862±4.0e-4 0.822±1.7e-3 0.723±5.6e-4 5.706±1.9e-2 0.922±1.7e-4 0.973±2.1e-4 0.748±2.2e-4
MLP-Q-LR
0.682±3.9e-3
0.859±4.7e-4
0.433±1.9e-3 3.080±9.7e-3 0.867±4.2e-4 0.818±1.4e-3 0.724±3.2e-4 5.144±1.4e-2 0.924±3.7e-4 0.974±1.5e-4 0.745±2.8e-4
MLP-Q-LRLR
0.674±2.9e-3
0.862±1.5e-3
0.438±2.1e-3 3.066±9.9e-3 0.870±4.1e-4 0.817±2.4e-3 0.727±2.1e-4 5.268±7.5e-2 0.924±3.1e-5 0.973±2.8e-4 0.745±1.7e-4
MLP-T
0.669±4.3e-3
0.861±1.0e-3
0.439±2.1e-4 3.058±1.4e-2 0.865±5.3e-4 0.822±6.3e-4 0.724±7.2e-4 5.507±2.0e-2 0.923±8.5e-5 0.972±2.7e-4 0.747±4.1e-5
MLP-T-LR
0.673±8.3e-4
0.861±8.5e-4
0.435±1.1e-3 3.099±2.4e-2 0.870±6.6e-4 0.821±2.6e-4 0.727±7.2e-4 5.409±6.2e-3 0.924±1.3e-4 0.973±1.3e-4 0.746±1.6e-4
MLP-T-LRLR
0.670±4.1e-4
0.860±2.5e-3
0.431±6.0e-4 3.056±2.2e-2 0.870±2.6e-4 0.826±5.0e-4 0.725±7.4e-4 5.440±1.8e-3 0.925±6.1e-5 0.973±2.2e-4 0.745±4.7e-4
MLP-P
0.661±6.0e-3
0.861±6.2e-4
0.473±1.1e-3 3.042±1.0e-2 0.871±1.1e-3 0.812±1.7e-3 0.725±6.2e-4 5.508±3.1e-2 0.924±5.4e-5 0.973±3.0e-4 0.745±2.1e-4
MLP-PL
0.671±6.2e-3
0.860±1.2e-3
0.456±1.3e-3 3.065±8.1e-3 0.872±6.3e-4 0.825±4.1e-4 0.730±3.5e-4 5.216±2.0e-2 0.924±1.2e-4 0.974±1.9e-4 0.744±2.1e-4
MLP-PLR
0.700±2.1e-3
0.858±1.6e-3
0.453±5.8e-4 2.975±6.6e-3 0.874±9.0e-4 0.830±2.4e-3 0.734±3.5e-4 5.388±1.6e-2 0.924±5.4e-5 0.975±4.8e-4 0.743±1.0e-4
MLP-PLRLR
0.699±9.3e-3
0.867±1.8e-3
0.448±8.3e-4 2.993±6.5e-3 0.873±4.1e-4 0.823±8.3e-4 0.729±9.1e-4 5.346±4.8e-2 0.924±2.6e-4 0.972±8.2e-4 0.743±9.9e-5
MLP-AutoDis
0.676±7.6e-3
0.860±1.7e-3
0.464±1.6e-3 3.132±5.7e-3 0.860±2.8e-4 0.817±2.1e-3 0.730±2.5e-4 5.580±2.2e-2 0.924±1.1e-4 0.970±3.2e-4
–

MLP-DICE
0.636±2.6e-3
0.859±2.0e-3
0.486±1.4e-3 3.092±1.3e-2 0.862±4.8e-4 0.784±2.3e-3 0.723±6.1e-4 5.615±8.9e-3 0.920±2.0e-4 0.969±1.4e-4 0.746±2.0e-4

ResNet
0.690±5.9e-3
0.861±1.6e-3
0.483±1.8e-3 3.081±7.8e-3 0.856±3.4e-4 0.821±1.8e-3 0.734±1.1e-3 5.482±1.1e-2 0.918±5.3e-4 0.968±4.4e-4 0.745±6.5e-5
ResNet-L
0.674±5.2e-3
0.859±6.2e-4
0.481±2.5e-3 3.025±1.8e-2 0.857±2.9e-4 0.819±1.3e-3 0.735±5.2e-4 5.522±2.4e-2 0.917±2.2e-4 0.966±5.1e-4 0.744±3.0e-4
ResNet-LR
0.672±6.0e-3
0.862±1.7e-3
0.450±2.2e-3 2.992±2.4e-2 0.859±4.7e-4 0.822±9.2e-4 0.733±4.2e-5 5.415±9.5e-5 0.923±7.7e-5 0.971±1.5e-4 0.743±2.1e-4
ResNet-Q
0.671±1.7e-3
0.862±8.2e-4
0.442±8.0e-4 3.128±9.0e-3 0.862±5.8e-4 0.816±9.4e-4 0.722±7.1e-4 5.402±3.3e-2 0.923±4.6e-4 0.974±6.3e-5 0.746±2.4e-4
ResNet-Q-LR
0.674±2.5e-3
0.859±1.8e-3
0.427±2.3e-3 3.066±2.2e-2 0.868±1.1e-3 0.815±7.1e-4 0.729±1.6e-3 5.309±4.9e-2 0.923±3.9e-4 0.976±1.2e-4 0.746±1.8e-4
ResNet-T
0.681±1.3e-3
0.861±2.1e-3
0.428±8.0e-4 3.064±3.6e-2 0.868±8.3e-4 0.823±4.0e-4 0.725±9.5e-4 5.657±1.5e-2 0.923±1.0e-4 0.973±6.0e-4 0.746±6.0e-4
ResNet-T-LR
0.683±6.1e-3 0.862±0.0e+00 0.425±7.4e-4 3.030±3.4e-2 0.872±7.3e-4 0.822±5.5e-4 0.731±1.1e-3 5.471±9.2e-3 0.923±5.8e-4 0.975±1.0e-4 0.744±3.3e-4
ResNet-P
0.675±4.2e-3
0.860±6.2e-4
0.453±3.1e-3 3.041±1.7e-2 0.872±1.4e-3 0.820±2.0e-4 0.733±5.0e-4 5.305±2.3e-2 0.923±3.6e-4 0.972±2.1e-4 0.744±1.7e-4
ResNet-PLR
0.691±6.3e-3
0.861±4.1e-4
0.443±1.4e-3 3.040±2.1e-2 0.874±5.0e-4 0.825±1.1e-3 0.734±6.3e-4 5.400±2.6e-2 0.924±2.9e-4 0.975±9.1e-5 0.743±4.0e-4

Transformer-L
0.668±1.3e-2
0.861±6.2e-4
0.455±1.4e-3 3.188±8.8e-3 0.860±6.5e-4 0.824±4.6e-4 0.727±1.1e-3 5.434±2.3e-2 0.924±1.1e-4 0.973±2.0e-4 0.743±2.7e-4
Transformer-LR
0.666±1.0e-3
0.861±4.1e-4
0.446±1.1e-3 3.193±1.6e-2 0.861±2.0e-4 0.824±1.6e-3 0.733±7.8e-4 5.430±3.0e-2 0.924±1.8e-4 0.973±1.0e-4 0.743±1.8e-4
Transformer-Q-L
0.704±1.5e-3
0.861±1.1e-3
0.426±1.6e-3 3.183±2.5e-2 0.869±2.7e-4 0.820±3.1e-3 0.735±1.5e-3 5.553±1.5e-2 0.925±2.8e-4 0.976±5.9e-5 0.744±2.0e-4
Transformer-Q-LR 0.690±1.9e-3
0.857±2.4e-4
0.425±1.2e-3 3.143±1.6e-2 0.868±4.9e-4 0.818±2.3e-3 0.726±1.2e-3 5.471±1.5e-2 0.924±2.0e-4 0.975±1.9e-4 0.744±3.5e-4
Transformer-T-L
0.693±6.8e-3
0.862±2.4e-4
0.439±1.0e-3 3.136±3.5e-3 0.872±1.3e-4 0.826±2.3e-3 0.731±1.6e-3 5.579±5.2e-2 0.924±4.0e-4 0.977±2.1e-4 0.743±2.3e-4
Transformer-T-LR
0.686±4.1e-3
0.862±1.1e-3
0.423±3.4e-3 3.149±1.4e-2 0.871±8.0e-4 0.823±2.4e-3 0.733±9.4e-4 5.515±2.0e-2 0.924±6.1e-5 0.976±9.2e-5 0.744±2.9e-4
Transformer-PLR
0.686±6.2e-3
0.864±9.4e-4
0.449±1.2e-3 3.091±1.3e-2 0.873±1.5e-3 0.823±1.7e-3 0.734±2.1e-4 5.581±6.4e-2 0.924±1.8e-4 0.975±2.2e-4 0.743±2.4e-4

GE ↑
CH ↑
CA ↓
HO ↓
AD ↑
OT ↑
HI ↑
FB ↓
SA ↑
CO ↑
MI ↓

Table 19: Extended results for ensembles

21
```

[EXTRACTION_LIMITATION: physical PDF page 021: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 19 on physical PDF page 021: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]
