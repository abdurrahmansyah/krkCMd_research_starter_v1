---
paper_id: "LIT-026"
original_filename: "2021 SAINT Improved Neural Networks for Tabular Data via Row Attention and Contrastive Pre-Training.pdf"
original_relative_path: "papers/2021 SAINT Improved Neural Networks for Tabular Data via Row Attention and Contrastive Pre-Training.pdf"
original_pdf_sha256: "9069de09bcd867b6b8604460f5d98de678eef5a731fac0e2a4216fa850aad018"
title: "SAINT Improved Neural Networks for Tabular Data via Row Attention and Contrastive Pre-Training"
authors: "Gowthami Somepalli; Micah Goldblum; Avi Schwarzschild; C. Bayan Bruss; Tom Goldstein"
year: 2021
journal_or_conference: "arXiv preprint"
doi: null
pdf_page_count: 18
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
SAINT: Improved Neural Networks for Tabular Data

via Row Attention and Contrastive Pre-Training

Gowthami Somepalli
Department of Computer Science
University of Maryland, College Park

Micah Goldblum
Department of Computer Science
University of Maryland, College Park

gowthami@umd.edu

goldblum@umd.edu

arXiv:2106.01342v1  [cs.LG]  2 Jun 2021

Avi Schwarzschild
Department of Mathematics
University of Maryland, College Park

C. Bayan Bruss

Capital One
Center for Machine Learning
bayan.bruss@capitalone.com

avi1@umd.edu

Tom Goldstein
Department of Computer Science
University of Maryland, College Park

tomg@umd.edu

Abstract

Tabular data underpins numerous high-impact applications of machine learning
from fraud detection to genomics and healthcare. Classical approaches to solving
tabular problems, such as gradient boosting and random forests, are widely used by
practitioners. However, recent deep learning methods have achieved a degree of
performance competitive with popular techniques. We devise a hybrid deep learning
approach to solving tabular data problems. Our method, SAINT, performs attention
over both rows and columns, and it includes an enhanced embedding method. We
also study a new contrastive self-supervised pre-training method for use when
labels are scarce. SAINT consistently improves performance over previous deep
learning methods, and it even outperforms gradient boosting methods, including
XGBoost, CatBoost, and LightGBM, on average over a variety of benchmark
tasks.

1
Introduction

While machine learning for image and language processing has seen major advances over the last
decade, many critical industries, including ﬁnancial services, health care, and logistics, rely heavily
on data in structured table format. Tabular data is unique in several ways that have prevented it from
beneﬁting from the impressive success of deep learning in vision and language. First, tabular data
often contain heterogeneous features that represent a mixture of continuous, categorical, and ordinal
values, and these values can be independent or correlated. Second, there is no inherent positional
information in tabular data, meaning that the order of columns is arbitrary. This differs from text,
where tokens are always discrete, and ordering impacts semantic meaning. It also differs from images,
where pixels are typically continuous, and nearby pixels are correlated. Tabular models must handle
features from multiple discrete and continuous distributions, and they must discover correlations
without relying on the positional information. Sufﬁciently powerful deep learning systems for tabular
data have the potential to improve performance beyond what is achieved by classical methods, like
linear classiﬁers and random forests. Furthermore, without performant deep learning models for

Preprint. Under review.
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
tabular data, we lack the ability to exploit compositionality, end-to-end multi-task models, fusion
with multiple modalities (e.g. image and text), and representation learning.

We introduce SAINT, the Self-Attention and Intersample Attention Transformer, a specialized
architecture for learning with tabular data. SAINT leverages several mechanisms to overcome the
difﬁculties of training on tabular data. SAINT projects all features – categorical and continuous –
into a combined dense vector space. These projected values are passed as tokens into a transformer
encoder which uses attention in the following two ways. First, there is “self-attention,” which attends
to individual features within each data sample. Second, we propose a novel “intersample attention,”
which enhances the classiﬁcation of a row (i.e., a data sample) by relating it to other rows in the
table. Intersample attention is akin to a nearest-neighbor classiﬁcation, where the distance metric is
learned end-to-end rather than ﬁxed. In addition to this hybrid attention mechanism, we also leverage
self-supervised contrastive pre-training to boost performance for semi-supervised problems.

We provide comparisons of SAINT to a wide variety of deep tabular architectures and commonly
used tree-based methods using a diverse battery of datasets. We observe that SAINT, on average,
outperforms all other methods on supervised and semi-supervised tasks. More importantly, SAINT
often out-performs boosted trees (including XGBoost [4], CatBoost [10], and LightGBM [22]), which
have long been an industry favorite for complex tabular datasets. Finally, we visualize the attention
matrices produced by our models to gain insights into how they behave.

2
Related Work

Classical Models The most widely adopted approaches for supervised and semi-supervised learning
on tabular datasets eschew neural models due to their black-box nature and high compute requirements.
When one has reasonable expectations of linear relationships, a variety of modeling approaches are
available [28, 37, 44, 45]. In more complex settings, non-parametric tree-based models are used.
Commonly used tools such as XGBoost [4], CatBoost [10], and LightGBM [22] provide several
beneﬁts such as interpretability, the ability to handle a variety of feature types including null values,
as well as performance in both high and low data regimes.

Deep Tabular Models While classical methods are still the industry favorite, some recent work
brings deep learning to the tabular domain. For example, TabNet [1] uses neural networks to mimic
decision trees by placing importance on only a few features at each layer. The attention layers in
that model do not use the regular dot-product self-attention common in transformer-based models,
rather there is a type of sparse layer that allows only certain features to pass through. Yoon et al. [49]
propose VIME, which employs MLPs in a technique for pre-training based on denoising. TABERT
[48], a more elaborate neural approach inspired by the large language transformer model BERT [9],
is trained on semi-structured test data to perform language-speciﬁc tasks. Several other studies utilize
tabular data, but their problem settings are outside of our scope [3, 21, 31, 32, 35].

Transformer models for more general tabular data include TabTransformer [18], which uses a
transformer encoder to learn contextual embeddings only on categorical features. The continuous
features are concatenated to the embedded features and fed to an MLP. The main issue with this
model is that continuous data do not go through the self-attention block. That means any information
about correlations between categorical and continuous features is lost. In our model, we address that
issue by projecting continuous features and categorical features to the higher dimensional embedding
space and passing them both through the transformer blocks. In addition, we propose a new type of
attention to explicitly allow data points to attend to each other to get better representations.

Axial Attention Ho et al. [17] are the ﬁrst to propose row and column attention in the context of
localized attention in 2-dimensional inputs (like images) in their Axial Transformer. This is where
for a given pixel, the attention is computed only on the pixels that are on the same row and column,
rather than using all the pixels in the image. The MSA Transformer [33] extends this work to
protein sequences and applies both column and row attention across similar rows (tied row attention).
TABBIE [20] is an adaptation of axial attention that applies self-attention to rows and columns
separately, then averages the representations and passes them as input to the next layer. In all these
works, different features from the same data point communicate with each other and with the same
feature from a whole batch of data. Our approach, intersample attention, is hierarchical in nature;
ﬁrst features of a given data point interact with each other, then data points interact with each other
using entire rows/samples.

2
```

## PDF Page 003

```text
In a similar vein, Graph Attention Networks (GAT) [42] seek to compute attention over neighbors on
a graph, thereby learning which neighbor’s information is most relevant to a given node’s prediction.
One way to view our intersample attention is as a GAT on a complete graph where all tabular rows are
connected to all other rows. Yang et al. [47] explore hierarchical attention for the task of document
classiﬁcation where attention is computed between words in a given sentence and then between the
sentences, but they did not attempt to compute the attention between entire documents themselves.

Self-Supervised Learning Self-supervision via a ‘pretext task’ on unlabeled data coupled with
ﬁnetuning on labeled data is widely used for improving model performance in language and computer
vision. Some of the tasks previously used for self-supervision on tabular data include masking,
denoising, and replaced token detection. Masking (or Masked Language Modeling(MLM)) is
when individual features are masked and the model’s objective is to impute their value [1, 18, 32].
Denoising injects various types of noise into the data, and the objective there is to recover the original
values [43, 49]. Replaced token detection (RTD) inserts random values into a given feature vector
and seeks to detect the location of these replacements [18, 20]. Contrastive pre-training, where the
distance between two views of the same point is minimized while maximizing the distance between
two different points [5, 12, 15], is another pretext task that applies to tabular data. In this paper, to
the best of our knowledge, we are the ﬁrst to adopt contrastive learning for tabular data. We couple
this strategy with denoising to perform pre-training on a plethora of datasets with varied volumes of
labeled data, and we show that our method outperforms traditional boosting methods.

3
Self-Attention and Intersample Attention Transformer (SAINT)

Embedding

layer
SAINT

Contrastive

Contextual representations of a batch
Projection Head

InfoNCE

Add & Norm

loss

Intersample
Attention block

FeedForward

Projection Head

Add & Norm

CutMix in 

Mixup in 
latent space

real space

Stack of MLPs, one

Multi-Head
Intersample

for each feature
except for CLS

Attention 

MSE/CE

Denoising
SELF SUPERVISED PRE-TRAINING

Add & Norm

Self-Attention
block

SAINT

FeedForward

Embedding

MLP on

layer

Cross-Entropy
(Classification)/
MSE (Regression)

Add & Norm

Multi-Head
Self-Attention 

..

Embedded inputs of a batch

SUPERVISED / FINETUNING

(a)

(b)

Figure 1: The SAINT architecture, including pre-training and training pipelines. (a) Inspired by [41], we use L
layers with 2 attention blocks each, one self-attention block, and one of our novel intersample attention blocks
that computes attention across samples (see Section 3.2). (b) For pre-training, we minimize contrastive and
denoising losses between a given data point and its views generated by CutMix and mixup (Section 4). During
ﬁnetuning/regular training, data passes through an embedding layer and then the SAINT model. We take the
contextual embeddings from SAINT and pass only the embedding correspond to the CLS token through an MLP
to obtain the ﬁnal prediction.

In this section, we introduce our model, Self-Attention and Intersample Attention Trans-
former (SAINT), and explain in detail its various components.

Suppose D = {xi, yi}m

i=1 is a tabular dataset with m points, where each xi is an n-dimensional
feature vector, and yi is a label or target variable. Similar to BERT [9], we append a [CLS] token
with a learned embedding to each data sample. Let xi = [[CLS], f {1}

i
, f {2}

i
, .., f {n}

i
] be a single
data-point with categorical or continuous features f {j}

i
, and let E be the embedding layer that embeds

3
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
each feature into a d-dimensional space. Note that E may use different embedding functions for
different features. For a given xi ∈R(n+1), we get E(xi) ∈R(n+1)×d.

Encoding the Data In language models, all tokens are embedded using the same procedure. How-
ever, in the tabular domain, different features can come from distinct distributions, necessitating a
heterogeneous embedding approach. Note that tabular data can contain multiple categorical features
which may use the same set of tokens. Unless it is known that common tokens possess identical
relationships within multiple columns, it is important to embed these columns independently. Unlike
the embedding of TabTransformer[18], which uses attention to embed only categorical features,
we propose also projecting continuous features into a d−dimensional space before passing their
embedding through the transformer encoder. To this end, we use a separate single fully-connected
layer with a ReLU nonlinearity for each continuous feature, thus projecting the 1−dimensional input
into d−dimensional space. With this simple trick alone, we signiﬁcantly improve the performance
of the TabTransformer model as discussed in Section 5.1. An additional discussion concerning
positional encodings can be found in Appendix C.

3.1
Architecture

SAINT is inspired by the transformer encoder of Vaswani et al. [41], designed for natural language,
where the model takes in a sequence of feature embeddings and outputs contextual representations of
the same dimension. A graphical overview of SAINT is presented in Figure 1(a).

SAINT is composed of a stack of L identical stages. Each stage consists of one self-attention
transformer block and one intersample attention transformer block. The self-attention transformer
block is identical to the encoder from [41]. It has a multi-head self-attention layer (MSA) (with h
heads), followed by two fully-connected feed-forward (FF) layers with a GELU non-linearity [16].
Each layer has a skip connection [14] and layer normalization (LN) [2]. The intersample attention
transformer block is similar to the self-attention transformer block, except that the self-attention layer
is replaced by an intersample attention layer (MISA). The details of the intersample attention layer
are presented in the following subsection.

The SAINT pipeline, with a single stage (L = 1) and a batch of b inputs, is described by the following
equations. We denote multi-head self-attention by MSA, multi-head intersample attention by MISA,
feed-forward layers by FF, and layer norm by LN:

z(1)

i
= LN(MSA(E(xi))) + E(xi)
z(2)

i
= LN(FF1(z(1)

i
)) + z(1)

i
(1)

z(3)

i
= LN(MISA({z(2)

i=1)) + z(2)

i
ri = LN(FF2(z(3)

i
)) + z(3)

i
}b

i
(2)

where ri is SAINT’s contextual representation output corresponding to data point xi. This contextual
embedding can be used in downstream tasks such as self-supervision or classiﬁcation.

3.2
Intersample attention

We introduce intersample attention (a type of row attention) where the attention is computed across
different data points (rows of a tabular data matrix) in a given batch rather than just the features of
a single data point. Speciﬁcally, we concatenated the embeddings of each feature for a single data
point, then compute attention over samples (rather than features). This enables us to improve the
representation of a given point by inspecting other points. When a feature is missing or noisy in one
row, intersample attention enables SAINT to borrow the corresponding features from other similar
data samples in the batch.

An illustration of how intersample attention is performed in a single head is shown in Figure 2
and the pseudo-code is presented in Algorithm 1. Unlike the row attention used in [7, 17, 20, 33],
intersample attention allows all features from different samples to communicate with each other. In
our experiments, we show that this ability boosts performance appreciably. In the multi-head case,
instead of projecting q, k, v to a given dimension d, we project them to d/h where h is the number of
heads. Then we concatenate all the updated value vectors, vi, to get back a vector of length d.

4
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
LayerNorm + Residual

CONCAT
CONCAT
CONCAT

Figure 2: Intersample attention on a batch of 3 points. In this plot, d is the size of value vectors vi. See
Section 3.2 for details.

Algorithm 1 PyTorch-style pseudo-code for intersample attention. For simplicity, we describe just one head and
assume the value vector dimension is same as the input embedding dimension.

# b: batch size , n: number of features , d: embedding
dimension
# W_q ,
W_k , W_v are
weight
matrices
of
dimension
dxd
# mm: matrix -matrix
multiplication
def
self_attention (x):
# x is bxnxd
q, k, v = mm(W_q ,x), mm(W_k ,x), mm(W_v ,x) #q,k,v are
bxnxd
attn = softmax(mm(q,np.transpose(k, (0, 2, 1)))/ sqrt(d)) # bxnxn
out = mm(attn , v) #out is bxnxd
return
out

def
intersample_attention (x):
# x is bxnxd
b,n,d = x.shape # as
mentioned
above
x = reshape(x, (1,b,n*d)) # reshape x to 1xbx(n*d)
x = self_attention (x) # the
output x is 1xbx(n*d)
out = reshape(x,(b,n,d)) # out is bxnxd
return
out

4
Pre-training & Finetuning

Contrastive learning, in which models are pre-trained to be invariant to reordering, cropping, or other
label-preserving “views” of the data [5, 12, 15, 32, 43], is a powerful tool in the vision and language
domains that has never (to our knowledge) been applied to tabular data. We present a contrastive
pipeline for tabular data, a visual description of which is shown in Figure 1. Existing self-supervised
objectives for tabular data include denoising [43], a variation of which was used by VIME [49],
masking, and replaced token detection as used by TabTransformer [18]. We ﬁnd that, while these
methods are effective, superior results are achieved by contrastive learning.

Generating augmentations Standard contrastive methods in vision craft different “views” of images
using crops and ﬂips. It is difﬁcult to craft invariance transforms for tabular data. The authors of
VIME [49] use mixup in the non-embedded space as a data augmentation method, but this is limited
to continuous data. We instead use CutMix [50] to augment samples in the input space and we use
mixup [51] in the embedding space. These two augmentations combined yield a challenging and
effective self-supervision task. Assume that only l of m data points are labeled. We denote the
embedding layer by E, the SAINT network by S, and 2 projection heads as g1(·) and g2(·). The
CutMix augmentation probability is denoted pcutmix and the mixup parameter is α. Given point xi,
the original embedding is pi = E(xi), while the augmented representation is generated as follows:

x′

i = xi ⊙m + xa ⊙(1 −m)
CutMix in raw data space
(3)

p′

i = α ∗E(x′

i) + (1 −α) ∗E(x′

b)
mixup in embedding space
(4)

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
where xa, xb are random samples from the current batch, x′

b is the CutMix version of xb, m is
the binary mask vector sampled from a Bernoulli distribution with probability pcutmix, and α is the
mixup parameter. Note that we ﬁrst obtain a CutMix version of every data point in a batch by
randomly selecting a partner to mix with. We then embed the samples and choose new partners
before performing mixup.

SAINT and projection heads Now that we have both the clean pi and mixed p′

i embeddings, we
pass them through SAINT, then through two projection heads, each consisting of an MLP with one
hidden layer and a ReLU. The use of a projection head to reduce dimensionality before computing
contrastive loss is common in vision [5, 12, 15] and indeed also improves results on tabular data.
Ablation studies and further discussion are available in Appendix E.

Loss functions We consider two losses for the pre-training phase. (i) The ﬁrst is a contrastive loss
that pushes the latent representations of two views of the same data point (zi and z′

i) close together
and encourages different points (zi and zj, i̸ = j) to lie far apart. For this, we borrow the InfoNCE
loss from metric-learning works [5, 30, 36, 46]; (ii) The second loss comes from a denoising task.
For denoising, we try to predict the original data sample from a noisy view. Formally, we are given
r′

i and we reconstruct the inputs as x′′

i to minimize the difference between the original and the
reconstruction.The combined pre-training loss is:

m
�

m
�

n
�

log
exp(zi · z′

i/τ)
�m
k=1 exp(zi · z′

[Lj(MLPj(r′

Lpre-training = −

+λpt

i), xi)]

(5)

k/τ)
�
��
�
Contrastive Loss

i=1

i=1

j=1

�
��
�
Denoising Loss

where ri = S(pi), r′

i = S(p′

i), zi = g1(ri), z′

i = g2(r′

i). Lj is cross-entropy loss or mean squared
error depending on the jth feature being categorical or continuous. Each MLPj is a single hidden
layer perceptron with a ReLU non-linearity. There are n in number, one for each input feature. λpt is
a hyper-parameter and τ is temperature parameter and both of these are tuned using validation data.

Finetuning Once SAINT is pre-trained on all unlabeled data, we ﬁnetune the model on the target
prediction task using the l labeled samples. The pipeline of this step is shown in Figure 1(b). For
a given point xi, we learn the contextual embedding ri. For the ﬁnal prediction step, we pass the
embedding corresponding only to the [CLS] token through a simple MLP with a single hidden layer
with ReLU activation to get the ﬁnal output. We evaluate cross-entropy loss on the outputs for
classiﬁcation tasks and mean squared error for regression tasks.

5
Experimental Evaluation

We evaluate SAINT on 16 tabular datasets. In this section, we discuss variants of SAINT and evaluate
them in both supervised and semi-supervised scenarios. We also analyze each component of SAINT
and perform ablation studies to understand the importance of each component in the model. Using
visualization, we interpret the behavior of attention maps.

Datasets We evaluate SAINT on 14 bi-
nary classiﬁcation tasks and 2 multi-
class classiﬁcation tasks. These datasets
were chosen because they were previ-
ously used to evaluate competing meth-
ods [1, 18, 49]. They are also diverse;
the datasets range in size from 200 to
495,141 samples, and from 8 to 784 fea-
tures, with both categorical and contin-
uous features. Some datasets are miss-
ing data while some are complete and
some are well-balanced while others
have highly skewed class distributions.
Each of these datasets is publicly avail-
able from either UCI1 or AutoML.2 Details of these datasets can be found in Appendix B. As the

Table 1: Conﬁgurations of SAINT. The number of stages is
denoted by L, and the number of heads in each attention layer
is represented by h. The parameter count is averaged over 14
datasets and is measured for batches of 32 inputs. Time measures
the cost of 100 epochs of training plus inference on the best
model, averaged over 14 datasets. See Appendix Section C for
hardware speciﬁcations.

Model
Attention
L
h
Param ×1e6
Time (s)
SAINT-s
Self
6
8
91.6
1759
SAINT-i
InterSample
1
8
352.7
123
SAINT
Both
1
8
347.3
144

1http://archive.ics.uci.edu/ml/datasets.php
2https://automl.chalearn.org/data

6
```

[EXTRACTION_LIMITATION: physical PDF page 006: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Table 2: Mean AUROC scores (in %) for SAINT variants and competitors. Results are averaged over 5 trials
and 14 binary classiﬁcation datasets. The mean is over all 14 binary classiﬁcation datasets. Baseline results are
quoted from original papers when possible (denoted with *) and reproduced otherwise. We highlight best result
in bold. Columns denoted by † are multi-class problems, and we report accuracy rather than AUC.

Dataset size
45,211
7,043
452
200
495,141
12,330
32,561
58,310
60,000
Feature size
16
20
226
783
49
17
14
147
784

Model \ Dataset
Bank
Blastchar
Arrhythmia
Arcene
Forest
Shoppers
Income
Volkert†
MNIST†
Mean

Logistic Reg.
90.73
82.34
86.22
91.59
84.79
87.03
92.12
53.87
89.89*
89.25
Random Forest
89.12
80.63
86.96
79.17
98.80
89.87
88.04
66.25
93.75
89.52
XGBoost [4]
92.96
81.78
81.98
81.41
95.53
92.51
92.31
68.95
94.13*
91.06
LightGBM [22]
93.39
83.17
88.73
81.05
93.29
93.20
92.57
67.91
95.2
90.13
CatBoost [10]
90.47
84.77
87.91
82.48
85.36
93.12
90.80
66.37
96.6
90.73
MLP
91.47
59.63
58.82
90.26
96.81
84.71
92.08
63.02
93.87*
84.59
VIME [49]
76.64
50.08
65.3
61.03
75.06
74.37
88.98
64.28
95.77*
76.07
TabNet [1]
91.76
79.61
52.12
54.10
96.37
91.38
90.72
56.83
96.79
83.88
TabTransf. [18]
91.34
81.67
70.03
86.8
84.96
92.70*
90.60*
57.98
88.74
90.86

SAINT-s
93.61
84.91
93.46
86.88
99.67
92.92
91.79
62.91
90.52
92.59
SAINT-i
92.83
84.46
95.8
92.75
99.45
92.29
91.55
71.27
98.06
93.09
SAINT
93.3
84.67
94.18
91.04
99.7
93.06
91.67
70.12
97.67
93.13

pre-processing step for each dataset, all the continuous features are Z-normalized, and all categorical
features are label-encoded before the data is passed on to the embedding layer.

Model variants The SAINT architecture discussed in the previous section has one self-attention
transformer encoder block stacked with one intersample attention transformer encoder block in each
stage. We also consider variants with just one of these blocks. SAINT-s variant has only self-attention,
and SAINT-i has only intersample attention. SAINT-s is exactly the encoder from [41] but applied to
tabular data. See Table 1 for an architectural comparison of these model variants.

Baselines We compare our model to traditional methods like logistic regression and random forests.
We benchmark against the powerful boosting libraries XGBoost, LightGBM, and CatBoost. We
also compare against deep learning methods, like multi-layer perceptrons, VIME, TabNet, and
TabTransformer. For the methods that use unsupervised pre-training as a preprocessing step, we used
Masked Language Modeling (MLM) for TabNet [9], and we use Replaced Token Detection (RTD)
for TabTransformer [8] as mentioned in the respective papers. For multi-layer perceptrons, we use
denoising [43] as suggested in VIME.

Metrics Since the majority of the tasks used in our analysis are binary classiﬁcation, we use AUROC
as the primary metric to measure performance. AUROC captures how well the model separates the
two classes in the dataset. For the two multi-class datasets, Volkert and MNIST, we use the accuracy
on the test set to compare performance.

Training We train all the models (including pre-training runs) using AdamW with β1 = 0.9,
β2 = 0.999, decay = 0.01, and with a learning rate of 0.0001 with batches of size 256 (except for
datasets with a large number of columns like MNIST and Arcene, for which we use smaller batch
sizes). We split the data into 65%, 15%, and 25% for training, validation, and test splits, respectively.
We vary the embedding size based on the number of features in the dataset. The exact conﬁgurations
for each of the datasets are presented in Appendix C. We use CutMix mask parameter pcutmix = 0.3
and mixup parameter α = 0.2 for all the standard pre-training experiments. We use pre-training loss
hyper-parameters λpt = 10 and temperature τ = 0.7 for all settings.

5.1
Results

Supervised setting In Table 2, we report results on 7 representative binary classiﬁcation and 2 multi-
class classiﬁcation datasets, as well as the average performance across all 14 binary classiﬁcation
datasets. Note that each number reported in the Table 2 is the mean from 5 trials with different seeds.
In 13 out of 16 datasets, one of the SAINT variants outperforms all baseline models. In the remaining
3 datasets, our model’s performance is very close to the best model. On average, SAINT variants
each perform better than all baseline models by a signiﬁcant margin, and SAINT performs even better
than its two variants. For complete results from every dataset as well as details including standard
error, see Appendix D.

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Dataset size<br>Feature size | 45,211 7,043 452 200 495,141 12,330 32,561 58,310 60,000<br>16 20 226 783 49 17 14 147 784 |  |
| --- | --- | --- |
| Model \ Dataset | Bank Blastchar Arrhythmia Arcene Forest Shoppers Income Volkert† MNIST† | Mean |
| Logistic Reg.<br>Random Forest<br>XGBoost [4]<br>LightGBM [22]<br>CatBoost [10]<br>MLP<br>VIME [49]<br>TabNet [1]<br>TabTransf. [18] | 90.73 82.34 86.22 91.59 84.79 87.03 92.12 53.87 89.89*<br>89.12 80.63 86.96 79.17 98.80 89.87 88.04 66.25 93.75<br>92.96 81.78 81.98 81.41 95.53 92.51 92.31 68.95 94.13*<br>93.39 83.17 88.73 81.05 93.29 93.20 92.57 67.91 95.2<br>90.47 84.77 87.91 82.48 85.36 93.12 90.80 66.37 96.6<br>91.47 59.63 58.82 90.26 96.81 84.71 92.08 63.02 93.87*<br>76.64 50.08 65.3 61.03 75.06 74.37 88.98 64.28 95.77*<br>91.76 79.61 52.12 54.10 96.37 91.38 90.72 56.83 96.79<br>91.34 81.67 70.03 86.8 84.96 92.70* 90.60* 57.98 88.74 | 89.25<br>89.52<br>91.06<br>90.13<br>90.73<br>84.59<br>76.07<br>83.88<br>90.86 |
| SAINT-s<br>SAINT-i<br>SAINT | 93.61 84.91 93.46 86.88 99.67 92.92 91.79 62.91 90.52<br>92.83 84.46 95.8 92.75 99.45 92.29 91.55 71.27 98.06<br>93.3 84.67 94.18 91.04 99.7 93.06 91.67 70.12 97.67 | 92.59<br>93.09<br>93.13 |

## PDF Page 008

```text
Semi-supervised setting We perform 3 sets of experiments with 50, 200, and 500 labeled data points
(in each case the rest are unlabeled). See Table 3 for numerical results. In all cases, the pre-trained
SAINT model (with both self and intersample attention) performs the best. Interestingly, we note that
when all the training data samples are labeled, pre-training does not contribute appreciably, hence the
results with and without pre-training are fairly close.

Effect of embedding continuous features To understand the effect of learning embeddings for
continuous data, we perform a simple experiment with TabTransformer. We modify TabTransformer
by embedding continuous features into d dimensions using a single layer ReLU MLP, just as they use
on categorical features, and we pass the embedded features through the transformer block. We keep
the entire architecture and all training hyper-parameters the same for both TabTransformer and its
modiﬁed version. The average AUROC of the original TabTransformer is 89.38. Just by embedding
the continuous features, the performance jumps to 91.72. This experiment shows that embedding the
continuous data is important and can boost the performance of the model signiﬁcantly.

When to use intersample attention? From our
experiments, we observe that SAINT-i consis-
tently outperforms other variants whenever the
number of features is large. In particular, when-
ever there are few training data points coupled
with many features (which is common in biolog-
ical datasets), SAINT-i outperforms SAINT-s
signiﬁcantly (see the “Arcene” and “Arrhythmia”
results). Another advantage of using SAINT-i
is that execution is fast compared to SAINT-s,
despite the fact that the number of parameters
of SAINT-i is much higher than that of SAINT-s
(see Table 1).

Table 3: Average AUROC scores (in %) across 14
datasets under semi-supervised scenarios. Columns vary
by number of labeled training samples. The last column
is a repetition of results from Table 2.

Model \ # Labeled
50
200
500
All

Logistic Reg.
78.69
78.93
82.13
89.25
Random Forest
80.99
82.56
86.76
89.52
XGBoost [4]
78.13
83.89
86.20
91.06
LightGBM [22]
78.69
85.60
87.94
90.13
CatBoost [10]
84.08
88.08
88.84
90.73
MLP w. DAE [43]
71.59
78.84
81.98
84.59
VIME [49]
67.22
74.43
76.24
76.07
TabNet w. MLM [1]
67.31
71.72
76.01
83.88
TabTransf. w. RTD [18]
82.41
86.16
87.36
90.86

How robust is SAINT to data corruptions?
We evaluate the robustness of SAINT variants
by corrupting the training data. To simulate cor-
ruption, we apply CutMix, replacing 10% to
90% of the features with values of other ran-
domly selected samples. The drop in the mean
AUROC is quite minimal until 70% data corrup-
tion when the performance drops signiﬁcantly.
SAINT and SAINT-i models are comparatively
more robust than SAINT-s. This shows that using row attention improves the model’s robustness to
noisy training data as we anticipated. However, we ﬁnd the opposite trend when many features are
missing in the training data. SAINT-s and SAINT are quite robust, and the drop in AUROC is not
drastic even when 90% of the data is missing. This observation shows that SAINT is reliable for
training on corrupted training data. The AUROC trend line plots for both the scenarios are shared in
Appendix E.

SAINT-s
85.14
87.32
88.89
92.59
SAINT-i
83.93
84.65
88.12
93.09
SAINT
85.78
87.66
89.12
93.13

SAINT-s + pre-training
85.92
87.94
89.19
92.64
SAINT-i + pre-training
84.88
88.41
88.77
93.02
SAINT+ pre-training
86.91
88.69
89.22
92.99

Effect of batch size on intersample attention performance As discussed in Section 3.2, attention
is computed between batches of data points. We examine the impact of batch size using batches
of size ranging from 32 to 256. We ﬁnd that the variation in SAINT-i’s performance is low and is
comparable to that of SAINT-s, which has no intersample attention component. We present the plots
in Appendix E.

5.2
Interpreting attention

One advantage of using transformer-based models is that attention comes with some interpretability,
in contrast, MLPs are hard to interpret. In particular, when we use only one transformer stage, the
attention maps reveal which features and which data points are being used by the model to make
decisions. We use MNIST data to examine how self-attention and intersample attention behave in our
models. While MNIST is not a typical tabular dataset, it has the advantage that its features can be
easily visualized as an image.

8
```

[EXTRACTION_LIMITATION: physical PDF page 008: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 3

| Model \ # Labeled | 50 200 500 All |
| --- | --- |
| Logistic Reg.<br>Random Forest<br>XGBoost [4]<br>LightGBM [22]<br>CatBoost [10]<br>MLP w. DAE [43]<br>VIME [49]<br>TabNet w. MLM [1]<br>TabTransf. w. RTD [18] | 78.69 78.93 82.13 89.25<br>80.99 82.56 86.76 89.52<br>78.13 83.89 86.20 91.06<br>78.69 85.60 87.94 90.13<br>84.08 88.08 88.84 90.73<br>71.59 78.84 81.98 84.59<br>67.22 74.43 76.24 76.07<br>67.31 71.72 76.01 83.88<br>82.41 86.16 87.36 90.86 |
| SAINT-s<br>SAINT-i<br>SAINT | 85.14 87.32 88.89 92.59<br>83.93 84.65 88.12 93.09<br>85.78 87.66 89.12 93.13 |
| SAINT-s + pre-training<br>SAINT-i + pre-training<br>SAINT+ pre-training | 85.92 87.94 89.19 92.64<br>84.88 88.41 88.77 93.02<br>86.91 88.69 89.22 92.99 |

## PDF Page 009

```text
00112233445566778899

00112233445566778899

Points in batch (Labels)

Points in batch (Labels)

0 0 1 1 2 2 3 3 4 4 5 5 6 6 7 7 8 8 9 9
Attended to

0 0 1 1 2 2 3 3 4 4 5 5 6 6 7 7 8 8 9 9
Attended to

(a) Self-attn. in SAINT

(b) Intersample attn. in SAINT

(c) Intersample attn. in SAINT-i

Figure 3: Visual representations of various attention mechanisms.

10

labels

labels

10

0

0

1

1

5

2

2

5

3

3

TSNE2

4

TSNE2

4

0

5

0

5

6

6

5

7

7

5

8

8

9

9

10

10

15
10
5
0
5
10
15
TSNE1

10
5
0
5
10
TSNE1

Figure 4: A t-SNE visualization of value vectors in intersample attention layers of SAINT (left) and SAINT-
i (right). We plot 3500 points in each ﬁgure, with classes uniformly represented. In the left plot, we observe that
the most attended classes are 1, 2, 3, and 8. But in the right plot, the most attended classes are 0, 2, 6, and 7.

Figure 3a depicts the attention on each of the pixels/features in a self-attention layer of SAINT.
Without any explicit supervision, the model learns to focus on the foreground pixels, and we clearly
see from the attention map which features are most important to the model. The self-attention plots
of SAINT-s are similar (Appendix F).

Figures 3b and 3c depict a similar visualization on a batch of 20 points, 2 from each class in MNIST.
Figure 3b shows intersample attention in SAINT. This plot shows which samples attend to which
other samples in the batch. Surprisingly, very few points in a batch receive attention. We hypothesize
that the model focuses on a few points that are critical because they are particularly difﬁcult to classify
without making direct comparisons to exemplars in the batch. In Figure 3c, we show the intersample
attention plot from a SAINT-i model. The same sparse attention behaviour persists here too, but
the points being attended to are different in this model. Interestingly, we ﬁnd this behavior to be
signiﬁcantly different on the Volkert data, where a wide range of data becomes the focus of attention
depending on the input. The intersample attention layer gets dense with the hardness (to classify) of
the datasets. See Appendix F for additional MNIST and Volkert attention maps.

Figure 4 shows the behavior of attention at the dataset (rather than batch) level. We visualize a t-SNE
[40] embedding for value vectors generated in intersample attention layers, and we highlight the
points that are most attended to in each batch. In Figure 4 (left), the value vectors and attention
are computed on the output representations of a self-attention layer. In contrast, the value vectors
and attention in Figure 4 (right) are computed on the embedding layer output, since the SAINT-i
model does not use self-attention. In these two plots, the classes to which the model attends vary
dramatically. Thus, the exact classes to which an attention head pays attention change with the
architecture, but the trend of using a few classes as a ‘pivot’ seems to be prevalent in intersample
attention heads. Additional analyses are presented in Appendix E.

9
```

[EXTRACTION_LIMITATION: physical PDF page 009: ROTATED_TEXT]

## PDF Page 010

```text
6
Discussion, Limitations, and Impact

We introduce intersample attention, contrastive pre-training, and an improved embedding strategy
for tabular data. Even though tabular data is an extremely common data format used by institutions
in various domains, deep learning methods are still lagging behind tree-based boosting methods in
production. With SAINT, we show that neural models can often improve upon the performance of
boosting methods across numerous datasets with varying characteristics.

SAINT offers improvements in a widely used domain, which is quite impactful. While our method
performs well on the diverse tabular datasets studied here, real-world applications contain a broad
range of datasets which may be highly noisy or imbalanced. Moreover, we have tuned SAINT for the
settings in which we test it. Thus, we caution practitioners against assuming that what works on the
benchmarks in this paper will work in their own setting.

References

[1] Sercan O Arik and Tomas Pﬁster. Tabnet: Attentive interpretable tabular learning. arXiv preprint

arXiv:1908.07442, 2019.

[2] Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E Hinton.
Layer normalization.
arXiv preprint
arXiv:1607.06450, 2016.

[3] Jiaoyan Chen, Ernesto Jiménez-Ruiz, Ian Horrocks, and Charles Sutton. Learning semantic annotations for

tabular data. arXiv preprint arXiv:1906.00781, 2019.

[4] Tianqi Chen and Carlos Guestrin. Xgboost: A scalable tree boosting system. In Proceedings of the 22nd

acm sigkdd international conference on knowledge discovery and data mining, pages 785–794, 2016.

[5] Ting Chen, Simon Kornblith, Mohammad Norouzi, and Geoffrey Hinton. A simple framework for

contrastive learning of visual representations. In International conference on machine learning, pages
1597–1607. PMLR, 2020.

[6] Xinlei Chen and Kaiming He.
Exploring simple siamese representation learning.
arXiv preprint
arXiv:2011.10566, 2020.

[7] Rewon Child, Scott Gray, Alec Radford, and Ilya Sutskever. Generating long sequences with sparse

transformers. arXiv preprint arXiv:1904.10509, 2019.

[8] Kevin Clark, Minh-Thang Luong, Quoc V Le, and Christopher D Manning. Electra: Pre-training text

encoders as discriminators rather than generators. arXiv preprint arXiv:2003.10555, 2020.

[9] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. Bert: Pre-training of deep bidirec-

tional transformers for language understanding. arXiv preprint arXiv:1810.04805, 2018.

[10] Anna Veronika Dorogush, Vasily Ershov, and Andrey Gulin. Catboost: gradient boosting with categorical

features support. arXiv preprint arXiv:1810.11363, 2018.

[11] Dheeru Dua and Casey Graff. UCI machine learning repository, 2017. URL http://archive.ics.uci.

edu/ml.

[12] Jean-Bastien Grill, Florian Strub, Florent Altché, Corentin Tallec, Pierre H Richemond, Elena Buchatskaya,

Carl Doersch, Bernardo Avila Pires, Zhaohan Daniel Guo, Mohammad Gheshlaghi Azar, et al. Bootstrap
your own latent: A new approach to self-supervised learning. arXiv preprint arXiv:2006.07733, 2020.

[13] Isabelle Guyon, Steve R Gunn, Asa Ben-Hur, and Gideon Dror. Result analysis of the nips 2003 feature

selection challenge. In NIPS, volume 4, pages 545–552, 2004.

[14] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition.

In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 770–778, 2016.

[15] Kaiming He, Haoqi Fan, Yuxin Wu, Saining Xie, and Ross Girshick. Momentum contrast for unsupervised

visual representation learning. In Proceedings of the IEEE/CVF Conference on Computer Vision and
Pattern Recognition, pages 9729–9738, 2020.

[16] Dan Hendrycks and Kevin Gimpel. Gaussian error linear units (gelus). arXiv preprint arXiv:1606.08415,

2016.

10
```

## PDF Page 011

```text
[17] Jonathan Ho, Nal Kalchbrenner, Dirk Weissenborn, and Tim Salimans. Axial attention in multidimensional

transformers. arXiv preprint arXiv:1912.12180, 2019.

[18] Xin Huang, Ashish Khetan, Milan Cvitkovic, and Zohar Karnin. Tabtransformer: Tabular data modeling

using contextual embeddings. arXiv preprint arXiv:2012.06678, 2020.

[19] IBM. Telco customer churn (11.1.3+), 2019. URL https://community.ibm.com/community/user/

businessanalytics/blogs/steven-macko/2019/07/11/telco-customer-churn-1113.

[20] Hiroshi Iida, Dung Thai, Varun Manjunatha, and Mohit Iyyer. Tabbie: Pretrained representations of tabular

data. arXiv preprint arXiv:2105.02584, 2021.

[21] Liran Katzir, Gal Elidan, and Ran El-Yaniv. Net-dnf: Effective deep modeling of tabular data.

[22] Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, and Tie-Yan Liu.

Lightgbm: A highly efﬁcient gradient boosting decision tree. Advances in neural information processing
systems, 30:3146–3154, 2017.

[23] Fabian Keller, Emmanuel Muller, and Klemens Bohm. Hics: High contrast subspaces for density-based

outlier ranking. In 2012 IEEE 28th international conference on data engineering, pages 1037–1048. IEEE,
2012.

[24] Yann LeCun, Léon Bottou, Yoshua Bengio, and Patrick Haffner. Gradient-based learning applied to

document recognition. Proceedings of the IEEE, 86(11):2278–2324, 1998.

[25] Fei Tony Liu, Kai Ming Ting, and Zhi-Hua Zhou. Isolation forest. In 2008 eighth ieee international

conference on data mining, pages 413–422. IEEE, 2008.

[26] Robert J Lyon, BW Stappers, Sally Cooper, John Martin Brooke, and Joshua D Knowles. Fifty years

of pulsar candidate selection: from simple ﬁlters to a new principled real-time classiﬁcation approach.
Monthly Notices of the Royal Astronomical Society, 459(1):1104–1123, 2016.

[27] Kamel Mansouri, Tine Ringsted, Davide Ballabio, Roberto Todeschini, and Viviana Consonni. Quantitative

structure–activity relationship models for ready biodegradability of chemicals. Journal of chemical
information and modeling, 53(4):867–878, 2013.

[28] Charles E McCulloch and John M Neuhaus. Generalized linear mixed models. Encyclopedia of biostatistics,

4, 2005.

[29] Sérgio Moro, Paulo Cortez, and Paulo Rita. A data-driven approach to predict the success of bank

telemarketing. Decision Support Systems, 62:22–31, 2014.

[30] Aaron van den Oord, Yazhe Li, and Oriol Vinyals. Representation learning with contrastive predictive

coding. arXiv preprint arXiv:1807.03748, 2018.

[31] Inkit Padhi, Yair Schiff, Igor Melnyk, Mattia Rigotti, Youssef Mroueh, Pierre Dognin, Jerret Ross, Ravi

Nair, and Erik Altman. Tabular transformers for modeling multivariate time series. In ICASSP 2021-2021
IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), pages 3565–3569.
IEEE, 2021.

[32] Deepak Pathak, Philipp Krahenbuhl, Jeff Donahue, Trevor Darrell, and Alexei A Efros. Context encoders:

Feature learning by inpainting. In Proceedings of the IEEE conference on computer vision and pattern
recognition, pages 2536–2544, 2016.

[33] Roshan Rao, Jason Liu, Robert Verkuil, Joshua Meier, John F Canny, Pieter Abbeel, Tom Sercu, and

Alexander Rives. Msa transformer. bioRxiv, 2021.

[34] C Okan Sakar, S Olcay Polat, Mete Katircioglu, and Yomi Kastro. Real-time prediction of online shoppers’

purchasing intention using multilayer perceptron and lstm recurrent neural networks. Neural Computing
and Applications, 31(10):6893–6908, 2019.

[35] Ira Shavitt and Eran Segal. Regularization learning networks: deep learning for tabular datasets. arXiv

preprint arXiv:1805.06440, 2018.

[36] Kihyuk Sohn. Improved deep metric learning with multi-class n-pair loss objective. In Proceedings of the

30th International Conference on Neural Information Processing Systems, pages 1857–1865, 2016.

[37] Jon Starkweather and Amanda Kay Moske. Multinomial logistic regression, 2011.

11
```

## PDF Page 012

```text
[38] J Stolfo, Wei Fan, Wenke Lee, Andreas Prodromidis, and Philip K Chan. Cost-based modeling and

evaluation for data mining with application to fraud and intrusion detection. Results from the JAM Project
by Salvatore, pages 1–15, 2000.

[39] KM Ting, SC Tan, and FT Liu. Mass: A new ranking measure for anomaly detection. Gippsland School of

Information Technology, Monash University, 2009.

[40] Laurens Van der Maaten and Geoffrey Hinton. Visualizing data using t-sne. Journal of machine learning

research, 9(11), 2008.

[41] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Lukasz

Kaiser, and Illia Polosukhin. Attention is all you need. arXiv preprint arXiv:1706.03762, 2017.

[42] Petar Veliˇckovi´c, Guillem Cucurull, Arantxa Casanova, Adriana Romero, Pietro Lio, and Yoshua Bengio.

Graph attention networks. arXiv preprint arXiv:1710.10903, 2017.

[43] Pascal Vincent, Hugo Larochelle, Yoshua Bengio, and Pierre-Antoine Manzagol. Extracting and composing

robust features with denoising autoencoders. In Proceedings of the 25th international conference on
Machine learning, pages 1096–1103, 2008.

[44] Sanford Weisberg. Applied linear regression, volume 528. John Wiley & Sons, 2005.

[45] Raymond E Wright. Logistic regression. 1995.

[46] Zhirong Wu, Yuanjun Xiong, Stella X Yu, and Dahua Lin. Unsupervised feature learning via non-

parametric instance discrimination. In Proceedings of the IEEE Conference on Computer Vision and
Pattern Recognition, pages 3733–3742, 2018.

[47] Zichao Yang, Diyi Yang, Chris Dyer, Xiaodong He, Alex Smola, and Eduard Hovy. Hierarchical attention

networks for document classiﬁcation. In Proceedings of the 2016 conference of the North American chapter
of the association for computational linguistics: human language technologies, pages 1480–1489, 2016.

[48] Pengcheng Yin, Graham Neubig, Wen-tau Yih, and Sebastian Riedel. Tabert: Pretraining for joint

understanding of textual and tabular data. arXiv preprint arXiv:2005.08314, 2020.

[49] Jinsung Yoon, Yao Zhang, James Jordon, and Mihaela van der Schaar. Vime: Extending the success of

self-and semi-supervised learning to tabular domain. Advances in Neural Information Processing Systems,
33, 2020.

[50] Sangdoo Yun, Dongyoon Han, Seong Joon Oh, Sanghyuk Chun, Junsuk Choe, and Youngjoon Yoo.

Cutmix: Regularization strategy to train strong classiﬁers with localizable features. In Proceedings of the
IEEE/CVF International Conference on Computer Vision, pages 6023–6032, 2019.

[51] Hongyi Zhang, Moustapha Cisse, Yann N Dauphin, and David Lopez-Paz. mixup: Beyond empirical risk

minimization. arXiv preprint arXiv:1710.09412, 2017.

12
```

## PDF Page 013

```text
Appendix for SAINT: Improved Neural Networks for Tabular

Data via Row Attention and Contrastive Pre-Training

A
Additional illustrations

LayerNorm + Residual

Figure 5: An illustration of self-attention in a point xi. Inspired by Vaswani et al [41].

B
Datasets

Data sources For each dataset, details and download links are listed in Tables 4 and 5. The 1995
Income Classiﬁcation dataset is from a 2019 Kaggle competition and was made public without a
license. The Arcene dataset, furnished by UCI [11], comprises anonymized patient records, where
the goal is to classify entries as containing cancer patterns or normal patterns [13]. The Arrhythmia
dataset is made available by Stonybrook University [23, 25, 39]. The Bank Marketing dataset is also
compiled and organized by UCI and released for research use [29]. The BlastChar dataset is ﬁctitious,
it is also part of a Kaggle competition and was originally generated by IBM [19]. The Credit Card
dataset is provided through another Kaggle competition under the CC0 license for public use. The
Forest data is available through UCI and was originally donated to their archive from Colorado State
University in Fort Collins. It is copyrighted by Jock A. Blackard and Colorado State University but
available for unlimited use. The HTRU2 dataset is also available through the UCI archive and is
available for research use [26]. The KDD 99 data consists of digital connection data where the task
is to classify connections as good or bad, thereby detecting intrusions [38]. Online Shoppers data
is available through UCI and is designed to capture the difference between the behavior of online
shoppers who make a purchase and those who do not [34]. The Philippine dataset is available through
AutoML for research use and does not have a license. The QSAR data is also available through the
UCI archive [27]. The Shrutime consists of anonymized bank records that can be used to determine
whether a customer closed their account at that bank. It is made available without a license for a
Kaggle competition. The Spambase data was originally compiled by Hewlett-Packard and donated to

13
```

## PDF Page 014

```text
the UCI archive. The Volkert data is available through AutoML. The MNIST data is available at the
link provided [24].

Table 4: We present statistics on 16 datasets we have used in this paper, 14 of which involve binary classiﬁcation
and 2 of which involve multiclass classiﬁcation (10 classes).

Dataset
Task
# Features
# Categorical
# Continuous
Dataset Size
# Positives
# of Neg.
% of Positives

Income
Binary
14
8
6
32,561
7,841
24,720
24.08
Arcene
Binary
783
0
783
200
88
112
44.00
Arrhythmia
Binary
226
0
226
452
66
386
14.60
Bank
Binary
16
9
7
45,211
5,289
39,922
11.70
BlastChar
Binary
20
17
3
7,043
1,869
5,174
26.54
Credit
Binary
29
0
29
284,807
492
284,315
0.17
Forest
Binary
49
0
49
495,141
283,301
211,840
57.22
HTRU2
Binary
8
0
8
17,898
1,639
16,259
9.16
KDD99
Binary
39
3
36
494,021
97,278
396,743
19.69
Shoppers
Binary
17
2
15
12,330
1,908
10,422
15.47
Philippine
Binary
308
0
308
5,832
2,916
2,916
50.00
QSAR Bio
Binary
41
0
41
1,055
356
699
33.74
Shrutime
Binary
11
3
8
10,000
2,037
7,963
20.37
Spambase
Binary
57
0
57
4,601
1,813
2,788
39.40
Volkert
Multiclass (10)
147
0
147
58,310
-
-
-
MNIST
Multiclass (10)
784
784
0
60,000
-
-
-

Table 5: Dataset links

Dataset
Download Link

Income
https://www.kaggle.com/lodetomasi1995/income-classification
Arcene
https://archive.ics.uci.edu/ml/machine-learning-databases/arcene/
Arrhythmia
http://odds.cs.stonybrook.edu/arrhythmia-dataset/
Bank
https://archive.ics.uci.edu/ml/datasets/bank+marketing
BlastChar
https://www.kaggle.com/blastchar/telco-customer-churn
Credit
https://www.kaggle.com/jacklizhi/creditcard
Forest
https://kdd.ics.uci.edu/databases/covertype
HTRU2
https://archive.ics.uci.edu/ml/datasets/HTRU2
KDD 99
http://kdd.ics.uci.edu/databases/kddcup99
Shoppers
https://archive.ics.uci.edu/ml/datasets/Online+Shoppers+Purchasing+Intention+Dataset
Philippine
http://automl.chalearn.org/data
QSAR Bio
https://archive.ics.uci.edu/ml/datasets/QSAR+biodegradation
Shrutime
https://www.kaggle.com/shrutimechlearn/churn-modelling
Spambase
https://archive.ics.uci.edu/ml/datasets/Spambase
Volkert
http://automl.chalearn.org/data
MNIST
http://yann.lecun.com/exdb/mnist/

Data preprocessing
In each dataset, the categorical features are label encoded, and continuous
features are z-normalized before passing them into the embedding layer. Each feature (or column) has
a different missing value token to account for missing data. Additionally, individual datasets contain
the following assumptions. In the Arcene, Arrhythmia, and KDD99 datasets, many features have
identical values across samples (i.e. zero standard deviation), so we have removed these features. In
the Forest dataset, following [1], we have considered only the top 2 classes as a binary classiﬁcation
problem.

For MNIST, we unravel each image into a vector of 784 features and consider each image as a single
row. Since each feature is of same type in this dataset, we encode all the features into the same
embedding space. To distinguish the features, we also use positional encodings in the encoding layer.

C
Complete training details

In each of our experiments, we use a single Nvidia GeForce RTX 2080Ti GPU. Individual training
runs take between 5 minutes and 6 hours. In total, the experiments in this paper account for around 4
GPU days (including semi-supervised experiments and ablation studies).

For most of the datasets, we use embedding size d = 32. For MNIST, we use d = 12, for the
Arrhythmia, Philippine, and Credit datasets we used d = 8, for Arcene we use d = 4. The variance in
the embedding size is only due to the memory constraints of a single GPU. We used L = 6 layers in
the SAINT-s variant for most of the datasets except for Arrhythmia, Philippine and Arcene, where we

14
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Dataset | Task # Features # Categorical # Continuous Dataset Size # Positives # of Neg. % of Positives |
| --- | --- |
| Income<br>Arcene<br>Arrhythmia<br>Bank<br>BlastChar<br>Credit<br>Forest<br>HTRU2<br>KDD99<br>Shoppers<br>Philippine<br>QSAR Bio<br>Shrutime<br>Spambase<br>Volkert<br>MNIST | Binary 14 8 6 32,561 7,841 24,720 24.08<br>Binary 783 0 783 200 88 112 44.00<br>Binary 226 0 226 452 66 386 14.60<br>Binary 16 9 7 45,211 5,289 39,922 11.70<br>Binary 20 17 3 7,043 1,869 5,174 26.54<br>Binary 29 0 29 284,807 492 284,315 0.17<br>Binary 49 0 49 495,141 283,301 211,840 57.22<br>Binary 8 0 8 17,898 1,639 16,259 9.16<br>Binary 39 3 36 494,021 97,278 396,743 19.69<br>Binary 17 2 15 12,330 1,908 10,422 15.47<br>Binary 308 0 308 5,832 2,916 2,916 50.00<br>Binary 41 0 41 1,055 356 699 33.74<br>Binary 11 3 8 10,000 2,037 7,963 20.37<br>Binary 57 0 57 4,601 1,813 2,788 39.40<br>Multiclass (10) 147 0 147 58,310 - - -<br>Multiclass (10) 784 784 0 60,000 - - - |

### Detected grid for Table 5

| Dataset | Download Link |
| --- | --- |
| Income<br>Arcene<br>Arrhythmia<br>Bank<br>BlastChar<br>Credit<br>Forest<br>HTRU2<br>KDD 99<br>Shoppers<br>Philippine<br>QSAR Bio<br>Shrutime<br>Spambase<br>Volkert<br>MNIST | https://www.kaggle.com/lodetomasi1995/income-classification<br>https://archive.ics.uci.edu/ml/machine-learning-databases/arcene/<br>http://odds.cs.stonybrook.edu/arrhythmia-dataset/<br>https://archive.ics.uci.edu/ml/datasets/bank+marketing<br>https://www.kaggle.com/blastchar/telco-customer-churn<br>https://www.kaggle.com/jacklizhi/creditcard<br>https://kdd.ics.uci.edu/databases/covertype<br>https://archive.ics.uci.edu/ml/datasets/HTRU2<br>http://kdd.ics.uci.edu/databases/kddcup99<br>https://archive.ics.uci.edu/ml/datasets/Online+Shoppers+Purchasing+Intention+Dataset<br>http://automl.chalearn.org/data<br>https://archive.ics.uci.edu/ml/datasets/QSAR+biodegradation<br>https://www.kaggle.com/shrutimechlearn/churn-modelling<br>https://archive.ics.uci.edu/ml/datasets/Spambase<br>http://automl.chalearn.org/data<br>http://yann.lecun.com/exdb/mnist/ |

## PDF Page 015

```text
use L = 4 due to memory constraints. We use dropout of 0.1 in all attention layers. In feed-forward
layers, use dropout of 0.1 in the SAINT-s variant, and we use 0.8 in SAINT-i and SAINT models. We
use attention heads h = 8 in all datasets except Arrhythmia, Philippine, Credit, Arcene, and MNIST
where we use h = 4 since we are using a lower embedding size. Inside the self-attention layer, the q,
k, and v vectors are of dimension 16, and in the intersample attention layer, they are of size 64.

Other minor details are shared in the code.

Positional Encoding
Transformers for vision and language typically employ positional encodings
along with the patch/word embeddings to retain spatial information. These encodings are necessary
when all features in a data point are of same type, hence these models use the same function to embed
all inputs. This is not the case with most of the datasets used in this paper; each feature may be of a
different type and thus possesses a unique embedding function. However, when we train the model
on MNIST (treated as tabular data), positional encodings are used since all pixels are of the same
type and share a single embedding function.

D
Additional results

Standard errors of datasets shown in main
In Table 6, we include standard errors on AUROC
scores across the various datasets shared in the main document. We see that Arrhythmia and Arcene
have high standard error across all models which can be attributed to the size of the datasets (400
and 200 datapoints respectively). Boosting methods are more consistent than previous deep learning
approaches, but SAINT’s variants exhibit the same consistency as boosting methods.

Remaining datasets
In Table 7, we share the average AUROC scores over 5 runs for the remaining
7 binary classiﬁcation datasets which are not shown in the main paper. In Table 8, we show the
standard errors over these 7 datasets.

Table 6: Std. errors on AUROC scores (in %) for SAINT variants and competitors. Computed over 5 runs.
Columns denoted by † are multi-class problems, and we report standard errors (over 2 runs) on accuracy rather
than AUC.

Model \ Dataset
Bank
Blastchar
Arrhythmia
Arcene
Forest
Shoppers
Income
Volkert†
MNIST†

Logistic Regression
0.25
0.20
2.92
2.43
0.11
0.41
6.34
1.33
3.19
RandomForest
0.27
0.70
1.51
3.29
0.01
0.60
0.30
1.27
4.59
XGBoost
0.15
0.34
3.03
1.91
0.01
0.50
0.15
0.51
1.98
LightGBM
0.21
0.34
1.98
1.11
0.01
0.48
0.13
0.64
3.78
CatBoost
0.17
0.19
2.60
1.62
0.01
0.41
0.15
1.17
1.66
MLP
0.21
0.32
2.76
3.46
0.68
0.60
2.74
1.56
3.74
VIME
2.03
0.26
2.14
3.45
6.91
2.74
5.10
6.67
8.15
TabNet
0.33
0.30
6.38
2.72
0.01
0.68
0.17
1.47
2.22
Tabtransformer
0.34
0.30
6.45
2.75
0.01
0.69
0.17
1.48
2.24

SAINT-s
0.15
0.39
1.49
2.07
0.00
0.33
0.24
0.49
1.71
SAINT-i
0.09
0.22
3.37
1.78
0.02
0.42
0.24
0.67
1.49
SAINT
0.09
0.28
1.94
1.41
0.01
0.30
0.27
0.58
1.13

E
Additional analyses

Corrupted training data
We show in Figure 6 how the mean AUROC varies as we vary the
percentage of the training data that is corrupted. We consider 2 types of corruptions - missing data
as shown in Figure 6a and noisy data as shown in Figure 6b. We observe that the SAINT model is
quite robust across both variants, and the drop in performance is minimal until 70% of training data
is corrupted. We also observe that the self-attention variant SAINT-s is more robust in the case of
missing data, while the intersample attention variant SAINT-i is more robust in case of noisy data.

Effect of batch size on intersample attention performance (cont.)
As discussed in the main
body, we examine the affect of batch size on different SAINT variants in Figure 7. We pick 5 datasets
with varying numbers of features and samples. In all cases, we see that the variance in AUROC is
minimal when varying the batch size from 32 to 256.

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

| Model \ Dataset | Bank Blastchar Arrhythmia Arcene Forest Shoppers Income Volkert† MNIST† |
| --- | --- |
| Logistic Regression<br>RandomForest<br>XGBoost<br>LightGBM<br>CatBoost<br>MLP<br>VIME<br>TabNet<br>Tabtransformer | 0.25 0.20 2.92 2.43 0.11 0.41 6.34 1.33 3.19<br>0.27 0.70 1.51 3.29 0.01 0.60 0.30 1.27 4.59<br>0.15 0.34 3.03 1.91 0.01 0.50 0.15 0.51 1.98<br>0.21 0.34 1.98 1.11 0.01 0.48 0.13 0.64 3.78<br>0.17 0.19 2.60 1.62 0.01 0.41 0.15 1.17 1.66<br>0.21 0.32 2.76 3.46 0.68 0.60 2.74 1.56 3.74<br>2.03 0.26 2.14 3.45 6.91 2.74 5.10 6.67 8.15<br>0.33 0.30 6.38 2.72 0.01 0.68 0.17 1.47 2.22<br>0.34 0.30 6.45 2.75 0.01 0.69 0.17 1.48 2.24 |
| SAINT-s<br>SAINT-i<br>SAINT | 0.15 0.39 1.49 2.07 0.00 0.33 0.24 0.49 1.71<br>0.09 0.22 3.37 1.78 0.02 0.42 0.24 0.67 1.49<br>0.09 0.28 1.94 1.41 0.01 0.30 0.27 0.58 1.13 |

## PDF Page 016

```text
Table 7: Average AUROC scores (in %) for SAINT variants and competitors on 7 the remaining binary
classiﬁcation datasets. Computed over 5 runs.

Model \Dataset
Credit
HTRU2
QSAR Bio
Shrutime
Spambase
Philippine
KDD99

Logistic Regression
96.85
98.23
84.06
83.37
92.77
79.48
99.98
Random Forest
92.66
96.41
91.49
80.87
98.02
81.29
100.00
XGBoost
98.20
97.81
92.70
83.59
98.91
85.15
100.00
LightGBM
76.07
98.10
92.97
85.36
99.01
84.97
100.00
CatBoost
96.83
97.85
93.05
85.44
98.47
83.63
100.00
MLP
97.76
98.35
79.66
73.70
66.74
79.70
99.99
VIME
82.63
97.02
81.04
70.24
69.24
73.51
99.89
TabNet
95.24
97.58
67.55
75.24
97.93
74.21
100.00
Tab Transformer
97.31
96.56
91.80
85.60
98.50
83.40
100.00

SAINT-s
98.08
98.16
92.89
86.40
98.21
79.30
100.00
SAINT-i
98.12
98.36
93.48
85.68
98.40
80.08
100.00
SAINT
97.92
98.08
93.21
86.47
98.54
81.96
100.00

Table 8: Std. errors on AUROC (in %) scores for SAINT variants and competitors on the 7 remaining binary
classiﬁcation datasets. Computed over 5 runs.

Model \Dataset
Credit
HTRU2
QSAR Bio
Shrutime
Spambase
Philippine
KDD99

Logistic Regression
0.61
0.26
0.70
0.53
0.12
0.09
0.00
RandomForest
0.87
0.25
0.80
0.38
0.27
0.09
0.00
XGBoost
0.38
0.10
0.45
0.39
0.08
0.09
0.00
LightGBM
0.72
0.13
0.67
0.58
0.05
0.14
0.00
CatBoost
0.31
0.23
0.79
0.41
0.11
0.31
0.00
MLP
0.71
0.31
1.00
1.65
0.15
0.84
0.00
VIME
2.18
2.52
0.71
1.15
3.03
4.67
0.00
TabNet
0.42
0.29
2.67
5.12
0.15
1.21
0.00
Tabtransformer
0.43
0.29
2.70
5.18
0.15
1.23
0.00

SAINT-s
0.32
0.10
0.81
0.68
0.21
0.16
0.00
SAINT-i
0.28
0.13
1.04
0.58
0.14
0.20
0.00
SAINT
0.21
0.12
0.91
0.52
0.29
0.40
0.00

E.1
Pre-training Ablations

In Table 9, we study various conﬁgurations of pre-training components. We perform 3 primary
studies: we vary (1) projection head, (2) pre-training loss, and (3) data augmentation method. Note,
the ﬁnal result in all 3 studies refers to the same experiment (hence the row is repeated), which is
the ﬁnal chosen conﬁguration for our model. In addition to the table, in Figure 8, we study the
connection between the temperature τ and the type of projection head.

Table 9: Ablation studies on the pre-training pipeline of SAINT. We break
down the effect of the projection head, pre-training loss, and augmentation
method. We report average AUC (in %) over 14 datasets for the case where
only 50 points in the dataset are labeled.

Study
Variation
SAINT-s
SAINT-i
SAINT

1
no proj. head
84.26
83.56
84.90
weight sharing head
85.31
85.20
86.89
w. diff proj. head
86.02
85.26
86.96

no pre-training
85.14
83.93
85.78
contrastive
85.40
84.42
85.58
denoising
84.74
84.93
86.21
cosine similarity
85.03
84.35
85.70
contra. + denois.
86.02
85.26
86.96

2

3
CutMix
82.80
84.61
85.37
mixup
86.01
84.41
86.45
CutMix + mixup
86.02
85.26
86.96

Effect of projection heads: As described in Section 4, we use two different projection heads, g1(·)
and g2(·), to project the contextual representations to lower dimensions and then compute contrastive

16
```

### Detected grid for Table 7

| Model \Dataset | Credit HTRU2 QSAR Bio Shrutime Spambase Philippine KDD99 |
| --- | --- |
| Logistic Regression<br>Random Forest<br>XGBoost<br>LightGBM<br>CatBoost<br>MLP<br>VIME<br>TabNet<br>Tab Transformer | 96.85 98.23 84.06 83.37 92.77 79.48 99.98<br>92.66 96.41 91.49 80.87 98.02 81.29 100.00<br>98.20 97.81 92.70 83.59 98.91 85.15 100.00<br>76.07 98.10 92.97 85.36 99.01 84.97 100.00<br>96.83 97.85 93.05 85.44 98.47 83.63 100.00<br>97.76 98.35 79.66 73.70 66.74 79.70 99.99<br>82.63 97.02 81.04 70.24 69.24 73.51 99.89<br>95.24 97.58 67.55 75.24 97.93 74.21 100.00<br>97.31 96.56 91.80 85.60 98.50 83.40 100.00 |
| SAINT-s<br>SAINT-i<br>SAINT | 98.08 98.16 92.89 86.40 98.21 79.30 100.00<br>98.12 98.36 93.48 85.68 98.40 80.08 100.00<br>97.92 98.08 93.21 86.47 98.54 81.96 100.00 |

### Detected grid for Table 8

| Model \Dataset | Credit HTRU2 QSAR Bio Shrutime Spambase Philippine KDD99 |
| --- | --- |
| Logistic Regression<br>RandomForest<br>XGBoost<br>LightGBM<br>CatBoost<br>MLP<br>VIME<br>TabNet<br>Tabtransformer | 0.61 0.26 0.70 0.53 0.12 0.09 0.00<br>0.87 0.25 0.80 0.38 0.27 0.09 0.00<br>0.38 0.10 0.45 0.39 0.08 0.09 0.00<br>0.72 0.13 0.67 0.58 0.05 0.14 0.00<br>0.31 0.23 0.79 0.41 0.11 0.31 0.00<br>0.71 0.31 1.00 1.65 0.15 0.84 0.00<br>2.18 2.52 0.71 1.15 3.03 4.67 0.00<br>0.42 0.29 2.67 5.12 0.15 1.21 0.00<br>0.43 0.29 2.70 5.18 0.15 1.23 0.00 |
| SAINT-s<br>SAINT-i<br>SAINT | 0.32 0.10 0.81 0.68 0.21 0.16 0.00<br>0.28 0.13 1.04 0.58 0.14 0.20 0.00<br>0.21 0.12 0.91 0.52 0.29 0.40 0.00 |

### Detected grid for Table 9

| Study | Variation | SAINT-s | SAINT-i | SAINT |
| --- | --- | --- | --- | --- |
| 1 | no proj. head<br>weight sharing head<br>w. diff proj. head | 84.26<br>85.31<br>86.02 | 83.56<br>85.20<br>85.26 | 84.90<br>86.89<br>86.96 |
| 2 | no pre-training<br>contrastive<br>denoising<br>cosine similarity<br>contra. + denois. | 85.14<br>85.40<br>84.74<br>85.03<br>86.02 | 83.93<br>84.42<br>84.93<br>84.35<br>85.26 | 85.78<br>85.58<br>86.21<br>85.70<br>86.96 |
| 3 | CutMix<br>mixup<br>CutMix + mixup | 82.80<br>86.01<br>86.02 | 84.61<br>84.41<br>85.26 | 85.37<br>86.45<br>86.96 |

## PDF Page 017

```text
0.90

0.92

AUROC(mean)

AUROC(mean)

0.85

0.91

0.80

0.90

Model
SAINT
SAINT-i
SAINT-s

Model
SAINT
SAINT-i
SAINT-s

0.75

0.89

0.70

0.0
0.2
0.4
0.6
0.8
% of missing data

0.2
0.4
0.6
0.8
% of noisy data

(a) Trendlines of mean AUROC of SAINT’s variants
with varying % of missing data.

(b) Trendlines of mean AUROC of SAINT’s variants
with varying % of noisy data.

Figure 6: Robustness of SAINT’s variants to data corruptions.

AUROC (mean)

dataset = income
dataset = htru2

dataset = qsarbio

0.9

0.8

100
200
batchsize

AUROC (mean)

dataset = philippine

dataset = arrhythmia

Model
SAINT
SAINT-i
SAINT-s

0.9

0.8

100
200
batchsize

100
200
batchsize

Figure 7: Trend lines of AUROC with varying training batch size. Results shown for 5 datasets

losses. We study three different options for the heads: (1) distinct projection heads (2) heads with
weight sharing, and (3) no projection heads at all. Table 9 shows that using distinct projection heads
performs best.

Varying pre-training loss: We train SAINT’s variants with different loss functions, as shown in
Study 2 of Table 9. We try denoising and contrastive losses, in addition to a cosine similarity loss on
positive pairs (inspired by [6, 12]). The combination of contrastive and denoising consistently yields
the best results in all SAINT variants.

Varying the pre-training augmentations: We also try to understand how important it is to use
CutMix and mixup to generate augmented embeddings in the pre-training pipeline. We tinker with
various conﬁgurations in Study 3 of Table 9, and we observe that using these two augmentations in
unison results in the best performance across all SAINT variants.

AUROC (mean)

Projection_head = nohead

Projection_head = diff

Projection_head = same
Model
SAINT
SAINT-i
SAINT-s

0.825
0.850

0.5
1.0
Temperature, tau

0.5
1.0
Temperature, tau

0.5
1.0
Temperature, tau

Figure 8: Temperature and Projection head ablation

17
```

[EXTRACTION_LIMITATION: physical PDF page 017: ROTATED_TEXT]

## PDF Page 018

```text
F
Additional interpretability plots

In Figure 9a, we show a self-attention plot for the SAINT-s variant (with L = 1) on MNIST. The
self-attention in one stage SAINT-s model behaves similar to a one stage SAINT model. However,
when there are more stages, the attention in the last stage is not quite as interpretible.

In Figure 9b, we show the intersample attention between a batch of points from different classes in
SAINT model on the Volkert dataset. Similarly in Figure 9c, we show intersample attention in the
SAINT-i variant on the same batch of points from the Volkert dataset. As mentioned in the main
body, the intersample behaviour is not quite as sparse as that of MNIST. We hypothesize that the
sparsity of the intersample attention layer depends on how separable the classes in the dataset are.
(Volkert is a harder dataset than MNIST).

In Figure 10, we show the t-SNE plots on value vectors for SAINT and SAINT-i variants on Volkert.
Unlike MNIST, all the classes are attended to equally.

0
0
1
1
2
2
3
4
4
5
5
6
6
7
7
8
8
9
9

0
0
1
1
2
2
3
4
4
5
5
6
6
7
7
8
8
9
9

Points in batch (Labels)

Points in batch (Labels)

0 0 1 1 2 2 3 4 4 5 5 6 6 7 7 8 8 9 9
Attended to

0 0 1 1 2 2 3 4 4 5 5 6 6 7 7 8 8 9 9
Attended to

(a) Self-attn. in 1 layered SAINT-
s on MNIST dataset

(b) Intersample attn. in SAINT in
Volkert dataset

(c) Intersample attn. in SAINT-i in
Volkert dataset

Figure 9: Visual representations of various attention mechanisms. (a) Self-attention in SAINT-s on MNIST (b,c)
Intersample attention in SAINT and SAINT-i on the Volkert dataset.

10.0

labels

labels

10

7.5

0

0

1

1

5.0

2

2

5

2.5

3

3

TSNE2

4

TSNE2

4

0.0

5

0

5

2.5

6

6

7

7

5.0

5

8

8

7.5

9

9

10.0

10

15
10
5
0
5
10
15
TSNE1

15
10
5
0
5
10
15
TSNE1

Figure 10: A t-SNE visualization of value vectors in intersample attention layers of SAINT (left) and SAINT-
i (right) on the Volkert dataset. We plot 3000 points in each ﬁgure, with classes uniformly represented. Unlike
MNIST, all classes are uniformly attended to in this dataset.

18
```

[EXTRACTION_LIMITATION: physical PDF page 018: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]
