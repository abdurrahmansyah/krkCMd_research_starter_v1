---
paper_id: "LIT-080"
original_filename: "2025 Deep Learning within Tabular Data Foundations, Challenges, Advances and Future Directions.pdf"
original_relative_path: "papers/2025 Deep Learning within Tabular Data Foundations, Challenges, Advances and Future Directions.pdf"
original_pdf_sha256: "9b07a1c7277baac6c24c626fdac5ba138672c24dbcb29550c3b6a933daa4f12e"
title: "Deep Learning within Tabular Data Foundations, Challenges, Advances and Future Directions"
authors: "Weijieying Ren; Tianxiang Zhao; Yuqing Huang; Vasant Honavar"
year: 2025
journal_or_conference: "arXiv preprint"
doi: null
pdf_page_count: 14
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Deep Learning within Tabular Data: Foundations, Challenges, Advances and

Future Directions

Weijieying Ren1 , Tianxiang Zhao1 , Yuqing Huang2 and Vasant Honavar1

1Information Sciences and Technology, The Pennsylvania State University
2Computer Science and Technology, University of Science and Technology of China
{wjr5337, tkz5084, vuh14}@psu.edu, enthlinn@mail.ustc.edu.cn

arXiv:2501.03540v1  [cs.LG]  7 Jan 2025

1
Introduction

1.1
Related Surveys

Based on the background discussed above, designing a state-
of-the-art representation learning method for tabular data in-
volves three fundamental elements: training data, network
architectures, and learning objectives. To improve both the
quantity and quality of training data, various data-related
techniques, such as data augmentation and generation, are
employed or introduced. To better leverage the inherent prop-
erties of tabular data, the neural architectures are speciﬁcally
designed to capture: 1) irregular patterns within each col-
umn, including variations in scale, mean, and variance. and
2) complex inter-relationships among different columns. Fi-
nally, multiple learning strategies and objectives are deﬁned
to facilitate the learning of high-quality representations.

Despite incorporating three key design elements, most
existing surveys on tabular data representation learning
primarily concentrate on either neural architectural fea-
tures or learning methodologies.
An early survey article
[Sahakyan et al., 2021] provides a comprehensive overview
of Explainable Artiﬁcial Intelligence (XAI) techniques ap-
plicable to tabular data, with a particular emphasis on fea-
ture transformation and classical machine learning meth-
ods in classiﬁcation tasks.
Subsequently, several surveys
have explored synthetic data generation methods.
For
instance, [Sauber-Cole and Khoshgoftaar, 2022] reviews re-
search on data generation within the healthcare domain,
speciﬁcally focusing on GAN-based techniques.
In addi-
tion, [Sauber-Cole and Khoshgoftaar, 2022] investigates the
application of GANs to address the class imbalance prob-
lem.
Among these works, [Borisov et al., 2022a] presents
a comprehensive survey that discusses feature transforma-
tion, neural network design, and data generation challenges
within a broader context. In contrast, [Wang et al., 2024a]
systematically reviews and summarizes the recent advance-
ments and challenges associated with self-supervised learn-
ing for non-sequential tabular data [Ren and Honavar, 2024].
Furthermore, with the emergence of foundation models and
transformer-based large language models (LLMs), recent ar-
ticles [Ruan et al., 2024] examine the adaptation of these
models to tabular data, concentrating primarily on their learn-
ing aspects.

Unlike previous works, we present a comprehensivereview

of representation learning methods for tabular data, focusing
on their universality—effectiveness across a range of down-
stream tasks. Our discussion provides insights into the un-
derlying intuitions driving these methods and examines how
they enhance the quality of learned representations across all
three key design aspects. Speciﬁcally, we aim to identify and
analyze research directions informed by recent state-of-the-
art studies that concentrate on neural architecture design, the
formulation of corresponding learning objectives, and the ef-
fective utilization of training data to improve the quality of
learned representations for various downstream tasks. Table
1 highlights the distinctions between our survey and existing
literature.

1.2
Survey Scope and Literature Collection

For literature review, we use the following keywords and in-
clusion criteria to collect literatures.

Keywords. “tabular” or “’table”, “tabular” AND “’rep-
resentation”, “tabular” AND “’embedding”, “tabular” AND
“’modeling”, “transaction data” AND “’representation”,
“biomedical data” AND “’representation”. We use these key-
words to search well-known repositories, including ACM
Digital Library, IEEE Xplore, Google Scholars, Semantic
Scholars, and DBLP, for the relevant papers.

Inclusion Criteria Related literatures found by the above
keywords are further ﬁltered by the following criterion. Only
papers meeting these criteria are included for review.

• Written exclusively in the English language

• Focused on approaches based on deep learning or neural
networks

• Published in or after 2020 in reputable conferences or
high-impact journals

Quantitative Summary Given the above keywords and in-
clusion criteria, we selected 127 papers in total. Fig. 3 shows
the quantitative summary of the paper selected for review. We
can notice from Fig. 3a that neural architectures and learn-
ing objectives are similarly considered important in design-
ing state-of-the-art methods. Most papers were published at
ICLR, NeurIPS, followed by AAAI and ICML (Fig. 3b). Ac-
cording to Fig. 3c, we expect more papers on this topic will
be published in the future.

Ongoing work
1
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
2
Preliminary
This section provides deﬁnitions and notations used in the
paper, describes downstream tasks for tabular data analysis,
and highlights the unique properties of tabular data.

2.1
Deﬁnitions
Deﬁnition 1. (Tabular Data). Tabular data is systematically
arranged in a structured format characterized by rows and
columns.
Each row denotes an individual sample record,
while each column signiﬁes a distinct type of feature obser-
vation. Each column is composed of a header and a series
of values, commonly referred to as cells. Each row is rep-
resented as a vector of Mnum numerical features and Mcat
categorical features x = [{xi

num}Mnum

i=1 , {xi

cat}Mcat

i=1 ], where
xi

num ∈R and xi

cat ∈{1, 2, ..., Ci}. Ci denotes the size of
ﬁnite candidate values for the i-th categorical feature.
Deﬁnition 2. (Classiﬁcation).
Tabular data classiﬁcation
aims to assign predeﬁned class labels Y = {y1, y2, ..., yC}
to each row of tabular data. Denoted D as a tabular dataset
with N samples, X is a row of tabular data and y is the cor-
responding labels. where yi ∈{−1, 1} is a binary classiﬁca-
tion task and yi ∈{1, 2, ..., C} is a multi-class classiﬁcation
task.
Deﬁnition 3. (Regression). Tabular data regression has a
similar goal to classiﬁcation tasks, with a key difference in
label annotation. In tabular data regression, the objective is
to predict a continuous value y ∈R for each row.
Deﬁnition 4. (Clustering). Tabular data clustering aims to
partition X into a group of clusters G = g1, g2, ..., gG by
maximizing the similarities between tabular rows within the
same cluster and the dissimilarities between tabular rows of
different clusters. .
Deﬁnition 5. (Anomaly Detection).
Tabular anomaly de-
tection is a crucial process for identifying tabular samples
within a dataset that signiﬁcantly deviate from established
patterns of normal behavior.
This approach typically in-
volves training a model on a labeled dataset D, where the
model learns the characteristics that deﬁne normal obser-
vations. Once trained, the model computes anomaly scores
A = (ai, ..., a|X|) for each row in an unseen test set Xtest.
These scores quantify the degree of deviation for each obser-
vation. The ﬁnal classiﬁcation of anomalies is made by com-
paring each score ai against a predetermined threshold δ: an
sample is classiﬁed as anomalous if ai > δ and as normal
otherwise.
Deﬁnition 6. (Imputation of Missing Values). Tabular im-
putation aims to ﬁll missing values with plausible values to
facilitate subsequent analysis.
Given tabular data X and
known binary matrix M ∈R, xi is missing if mi = 0, and
is observed otherwise. The imputed tabular data is given as:
Ximputed = X ⊙M + ˆX ⊙(1 −M).
Deﬁnition 7. (Retrieval). Tabular retrieval aims to obtain
a set of samples that are most similar to a query provided.
Given a query sample X and a similarity measure f(·), ﬁnd
an ordered list Q = {Xk

i=1} of tabular samples in the given
dataset or database, containing tabular samples that are the
most similar to tabular queries.

Deﬁnition 8. (Test Time Adaptation on Tabular Data). Given
a pre-trained source model f(·), TTA adapts source domain
model parameters θ to obtain target domain parameters θ′
using unlabeled target domain data DT = (xi)NT i = 1.
It should be noted that the feature spaces for the source and
target domains are identical; however their distributions are
not.

2.2
Foundational Properties In Tabular data
Modeling
In this subsection, we elaborate on the distinctive character-
istics of tabular data and corresponding distinct research per-
spectives. Due to these speciﬁc properties, methodologies de-
veloped for image or text data often unsuitable to be applied
directly to tabular data.

Heterogeneity Tabular data exhibits heterogeneity due to
the incorporation of various data types, including discrete en-
tities such as categorical and binary features, continuous vari-
ables represented by numerical data. Furthermore, columns
with the same data type may still display distinct marginal
distributions, as evidenced by differences in statistical prop-
erties such as mean, variance, and scale.

Diverse and Contextualized Semantic Meaning Tabular
data exhibits diverse semantic meanings among its columns.
For instance, in a clinical diagnosis prediction task, the value
100 is ambiguous and lacks meaning until contextualized,
such as by specifying 100 kg or 100 ml. In addition, the
marginal distribution of features can vary across different
contextual settings, even if they share the same semantic
meaning. For example, in a weather prediction task, the sta-
tistical characteristics of air moisture may differ signiﬁcantly
between eastern and western regions. This property compli-
cates the transfer of knowledge across domains and tasks, and
it also poses challenges for tabular imputation, often requir-
ing the expertise of domain specialists.

Permutation Invariance and Equivalence Permutation
Invariance refers to the property that the outcomes of an anal-
ysis or model remain unchanged when the rows or columns of
a tabular dataset are permuted. This means that rearranging
the order of the observations (rows) or the features (columns)
does not affect the statistical properties, relationships, or pre-
dictions derived from the data. Permutation Equivalence indi-
cates the tabular dataset remains essentially the same in terms
of its statistical properties or relationships, regardless of the
order of observations or features. Consequently, the results of
analyses, such as predictions or statistical measures, remain
consistent even when speciﬁc operations, such as normaliza-
tion or scaling of features, are applied.

High Noise and Missing Value Tabular data, especially
in real-world environments, often contains noise and miss-
ing values. This noise typically arises from measurement er-
rors or annotation mistakes. Missing values can also stem
from measurement errors and may exhibit random missing
patterns. In some cases, missing values can convey important
information and indicate ”missing not at random” patterns.
For example, in electronic health record data, each patient
may undergo only speciﬁc lab tests that are critical for accu-
rate diagnosis veriﬁcation. These partial observations actu-
ally provide essential information for a model to understand

2
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
the relationships between biomedical features and their cor-
responding diagnosis labels.

Inter-Relationship across Columns or Rows In tabular
data, both columns and rows reveal associations. To model
column-wise interactions, existing works analyze this prop-
erty mainly from two directions: (1) Statistical Dependency
Different columns may have relevance with each other due
to overlapped semantic information. For example, ‘age’ and
‘date of birth’ share statistical overlap when recording pa-
tient demographic information. Consequently, it is desired
to exploit such dependency during encoding and modeling
tabular data distribution, (2) Latent Relations There would
be latent causal factors behind multiple column observations.
With this observation, related columns or abstract concepts
can be integrated and processed collectively to extract such
critical latent factors. For instance, the family history of dis-
ease exhibits a distinct semantic correspondence to diabetes.
Hence, the critical factor behind the user’s vulnerability can
be reﬂected by collecting and aggregating columns regard-
ing family disease histories. Meanwhile, summarizing group-
level behaviors and modeling the corresponding relationships
among samples are essential for enhancing model prediction
accuracy. For instance, various medical settings are charac-
terized by the presence of multiple distinct patient behaviors.
Identifying and characterizing these subgroups is crucial for
understanding underlying diseases and improving the deliv-
ery of medical care.

Particularly, researches have been made against hetero-
geneity the following dimensions: (1) Modeling with dif-
ferent distributions for encoding columns of different data
formats or frequencies of elements. (2) Separately learning
on different columns with metrics that are sound w.r.t infor-
mation theory. The basic assumption is that disparities exist
across information contained in each columns. (3) Designing
special element-level representation units for each column.
For example in a continuous column, its numerical distribu-
tion range can be partitioned into distinct bins, with each data
value being transformed into the index of corresponding in-
terval bin. This transformation can map the raw input into a
more interpretable and robust representation space.

2.3
Applications
HealthCare Healthcare records employ tabular data struc-
tures for the storage and management of comprehensive pa-
tient health information [Ma et al., 2022a; Ma et al., 2022b;
Ma et al., 2023].
Each column corresponds to speciﬁc
data types, encompassing personal details, medical images
[Liu et al., 2017; Li et al., 2019], medical history, and diag-
nostic and treatment information. The utilization of tabular
data in healthcare tasks leads to various classiﬁcations:

• Patient Outcome Prediction.
Examples include pa-
tient mortality prediction , predicting the diagnosis of
diseases, and forecasting patient responses to speciﬁc
drugs.

• Clinical Trial Outcome Prediction. This involves pre-
dicting the likelihood of a clinical trial succeeding in ob-
taining approval for commercialization.

• Tabular Search and Retrieval Problems. Tasks under

this category encompass clinical trial retrieval, where
relevant trials are identiﬁed based on a given query or
input trial; and insurance retrieval, involving the search
for patient historical information.
• Tabular Generation. An example is Trial Patient Sim-
ulation, where the generation of synthetic clinical trial
patient records facilitates data sharing across institutes
while safeguarding patient privacy.
• Tabular Data Transference Tabular data transfer is
fundamental to Health Information Exchange initiatives,
where different healthcare entities share patient data se-
curely. This promotes coordinated care, supports multi-
disciplinary care, reduces duplicate tests, and enhances
overall healthcare efﬁciency.
E-commerce In e-commerce, tabular data is widely used
for various purposes to organize, analyze, and present infor-
mation related to products, transactions, and customer inter-
actions. The industrial practice of tabular data can be sum-
marized into the following categories:

• Product Recommendations.
E-commerce platforms
use tabular data to generate personalized product rec-
ommendations.
Columns include customer inquiries,
support tickets, resolutions, customer browsing and pur-
chase history.
• Transaction Fraud Detection. Tabular data is utilized
for monitoring transactions and detecting fraudulent ac-
tivities. Columns may include transaction details, pay-
ment methods, and fraud indicators.
• Product Search. E-commerce platforms employ tabu-
lar search and retrieval for product searches. Users can
search for products based on various criteria, such as cat-
egory, price range, and speciﬁcations, and the system re-
trieves matching products.
• Tabular Transference.
Transfer learning allows e-
commerce businesses to leverage existing knowledge
from one context to improve performance in related
tasks, reducing the need for extensive training on new
datasets. It can lead to more efﬁcient model training,
faster adaptation to new markets Real-world application
relates to Supply Chain Optimization, Dynamic Pricing
prediction and Customer Lifetime Value Prediction.
Energy Management Energy Management: Utilities and
energy companies use tabular data to monitor energy con-
sumption, analyze usage patterns, and optimize distribution
networks for efﬁcient energy management. Realworld appli-
cation relates to peak demand prediction, Renewable En-
ergy Source Prediction, Carbon Emission Data Retrieval.

2.4
Foundational Properties In Tabular data
Modeling
Learning from tabular data poses a signiﬁcant challenge due
to the heterogeneous column contents.
Different columns
usually contain distinct semantics and display diverse distri-
butions, leading to difﬁculties in learning the representation
space. Furthermore, latent relations often exist behind ob-
served columns, and modeling such interactions could be im-
portant for discovering critical factors. Extensive researches

3
```

## PDF Page 004

```text
have been conducted in this domain, and in this section we
elaborate on these properties and distinct research perspec-
tives on top of them.

Heterogeneous Tabular data exhibits heterogeneity due to
the inclusion of diverse data types, encompassing discrete
entities such as categorical and binary features, as well as
continuous variables like numerical features.
Meanwhile,
columns sharing identical data types may still manifest dis-
tinct marginal distributions, exempliﬁed by variations in sta-
tistical properties such as mean and variance even when both
following the Gaussian distribution. Particularly, researches
have been made against heterogeneity the following dimen-
sions: (1) Modeling with different distributions for encoding
columns of different data formats or frequencies of elements.
(2) Separately learning on different columns with metrics that
are sound w.r.t information theory.
The basic assumption
is that disparities exist across information contained in each
columns. (3) Designing special element-level representation
units for each column. For example in a continuous column,
its numerical distribution range can be partitioned into dis-
tinct bins, with each data value being transformed into the
index of corresponding interval bin. This transformation can
map the raw input into a more interpretable and robust repre-
sentation space.

Interaction In tabular data, columns (or abstract concepts)
frequently have relations with other.
Essentially, existing
works analyze this property mainly from two directions:

• Statistical Dependency Different columns may have
relevance with each other due to overlapped semantic
information. Consequently, it is desired to exploit such
dependency during encoding and modeling tabular data
distribution.

• Collective Encoding There would be latent causal fac-
tors behind multiple column observations. With this ob-
servation, related columns or abstract concepts can be
integrated and processed collectively to extract such crit-
ical latent factors. For instance, the family history of
disease exhibits a distinct semantic correspondence to
diabetes. Hence, the critical factor behind the user’s vul-
nerability can be reﬂected by collecting and aggregating
columns regarding family disease histories.

Explorations against column-wise interaction can be cat-
egorized based on the type of assumed interaction informa-
tion and the interaction mechanism. Consideration points in-
clude the extent and dimensions in which information can
be shared across columns (feature-level) and rows (sample-
level), and the form of statistical association such as linear or
non-linear formulations. Interaction modeling is also impor-
tant for the missing value problem. In many realistic tasks,
tabular data often suffers from incompleteness due to data
privacy or mistakes in data collection , including biostatistics
[Mackinnon, 2010], ﬁnance , algriture , etc. Column-wise
interaction modeling is critical for the quality of imputation
against missing values.

2.5
Applications
HealthCare Healthcare records employ tabular data struc-
tures for the storage and management of comprehensive pa-

tient health information. Each column corresponds to spe-
ciﬁc data types, encompassing personal details, medical his-
tory, and diagnostic and treatment information.
The uti-
lization of tabular data in healthcare tasks leads to various
classiﬁcations: (I) Patient Outcome Prediction. Examples
include patient mortality prediction, predicting the diagno-
sis of diseases [Liang et al., 2024], forecasting patient re-
sponses to speciﬁc drugs and to depression [Qin et al., 2023;
Zhao et al., 2023]. (II) Clinical Trial Outcome Prediction.
This involves predicting the likelihood of a clinical trial suc-
ceeding in obtaining approval for commercialization. (III)
Tabular Search and Retrieval Problems. Tasks under this
category encompass clinical trial retrieval, where relevant tri-
als are identiﬁed based on a given query or input trial; and
insurance retrieval, involving the search for patient historical
information. (IV) Tabular Generation. An example is Trial
Patient Simulation, where the generation of synthetic clini-
cal trial patient records facilitates data sharing across insti-
tutes while safeguarding patient privacy. (V) Tabular Data
Transference Tabular data transfer is fundamental to Health
Information Exchange initiatives, where different healthcare
entities share patient data securely. This promotes coordi-
nated care, supports multidisciplinary care, reduces duplicate
tests, and enhances overall healthcare efﬁciency.

E-commerce In e-commerce, tabular data is widely used
for various purposes to organize, analyze, and present infor-
mation related to products, transactions, and customer inter-
actions. The industrial practice of tabular data can be summa-
rized into the following categories: (I) Product Recommen-
dations . E-commerce platforms use tabular data to gener-
ate personalized product recommendations. Columns include
customer inquiries, support tickets, resolutions, customer
browsing and purchase history. (II) Transaction Fraud De-
tection. Tabular data is utilized for monitoring transactions
and detecting fraudulent activities.
Columns may include
transaction details, payment methods, and fraud indicators.
(III) Product Search. E-commerce platforms employ tabular
search and retrieval for product searches. Users can search
for products based on various criteria, such as category, price
range, and speciﬁcations, and the system retrieves matching
products. (IV) tabular Transference. Transfer learning al-
lows e-commerce businesses to leverage existing knowledge
from one context to improve performance in related tasks, re-
ducing the need for extensive training on new datasets. It can
lead to more efﬁcient model training, faster adaptation to new
markets Real-world application relates to Supply Chain Op-
timization , Dynamic Pricing prediction and Customer Life-
time Value Prediction .

Energy Management Energy Management: Utilities and
energy companies use tabular data to monitor energy con-
sumption, analyze usage patterns, and optimize distribution
networks for efﬁcient energy management. Realworld appli-
cation relates to peak demand prediction , Renewable En-
ergy Source Prediction , Carbon Emission Data Retrieval
.

4
```

## PDF Page 005

```text
3
Tabular Data Modeling
In this section, we present an elaborated taxonomy of three
aspects in tabular data learning: Attributes Representa-
tion, Inter-Column Dependency Modeling, Side Learning
Tasks. We deliver a thorough analysis, delving into their pri-
mary challenges and typical strategies.

3.1
Heterogeneous Attributes Encoding
Challenges Tabular learning aims to capture the intrinsic
characteristics of each attribute (column). However, given
that different tabular columns often originate from diverse
sources and exhibit a high degree of heterogeneity, adopting a
uniform encoding strategy becomes suboptimal. Current re-
search predominantly focuses on three key dimensions within
this domain:

Sub-Challenge 1: Diverse Data Formats and Distribu-
tions Heterogeneous tabular data frequently encompasses at-
tribute formats including real-valued variables, categorical
tags, textual descriptions, etc. Attributes within the same for-
mat may also display distinct distributions and ranges. This
diversity necessitates the design of attribute-speciﬁc encod-
ing strategies—for example, encoding real-valued variables
using learned Gaussian models and mapping categorical tags
to vector spaces. As a result, learning a homogeneous rep-
resentation space for all attributes poses a challenge but is
crucial for facilitating model training and designing effective
loss functions.

Sub-Challenge 2: Attributes Representation Spaces.
Data is inherently composed of elementary units represent-
ing the fundamental components that may not be further de-
composed. Choices of elementary units involve trade-offs be-
tween representation ability, interpretability, and robustness.
For instance, an image of a bird can be depicted as a collec-
tion of pixels or a composition of bird parts. Consequently,
tabular representation learning also revolves around identify-
ing the basic elements within tabular columns to devise effec-
tive representation strategies.

Sub-Challenge 3:
Incorporating Semantic Domain
Knowledge.
The magnitude of a cell in isolation may
lack meaningful interpretation without contextual informa-
tion from the tabular header. For instance, the value ”100”
can convey distinct meanings depending on whether it is as-
sociated with ’PH’ or ’Heart Rate’. Enhancing tabular repre-
sentation, generalization, and robustness involves exploring,
harnessing, and integrating rich contextual semantics from
headers into tabular cells. This integration is crucial for en-
suring the meaningful interpretation of tabular data in various
contexts.

Solution to Sub-Challenge 1. Addressing the challenge
of diverse data, it is proposed to conduct homogeneous learn-
ing and transform the raw mixed-type attributes into a uni-
ﬁed space with continuous properties, which can also ease
the gradient-based learning pipeline.
A popular strategy
is“feature tokenizer,” that converts each numerical and cat-
egorical column into a d-dimensional vector, e.g., a linear
transformation [Huang et al., 2020; Gorishniy et al., 2021].
Another strategy involves a two-stage training process where
the ﬁrst stage aims to generate a more homogeneousrepresen-
tation of the data across dimensions, subsequently utilized by

the second stage. Typically, after the generative model, e.g.,
VAE has been effectively trained, the latent embeddings are
extracted through the encoder and serve as the input for the
subsequent stage.

Solution to Sub-Challenge 2. In addition to previous stud-
ies that focused on converting raw tabular data, especially
categorical information, into a continuous space, the second
group of research concentrates on the fundamental elements
of tabular representation learning. Taking inspiration from
the widely used one-hot encoding algorithm for categorical
features discretizes numerical features into intervals, replac-
ing original values with discrete descriptors. These descrip-
tors can be represented using piecewise linear encoding or pe-
riodic activation functions. Another approach involves repre-
senting each cell as a new form of ”column header is value.”
A concatenation of these cells is considered a fundamental
representation of each row record.

Solution to Sub-Challenge 3.
The key insight in this
direction is that there is often abundant, auxiliary domain
information that can further describing input feature se-
mantic representations and interactions [Nguyen et al., 2019;
Santos et al., 2022]. Research works in this direction aims to
enhance semantic representation through the usage of exter-
nal knowledge like knowledge graphs [Liu et al., 2023]. The
learning procedure can be summarized as the following steps:
(1) Knowledge-graph construction they construst an auxil-
iary KG to describe input feature, in which each input feature
corresponds to a node in the auxiliary KG. (2) Node Embed-
ding. Each input feature j associated to a learnable weight
vector θj ∈Rh, e.g., MLP, such that the weight vectors of
all d features compose the weight matrix θ ∈Rd×h. (3) Fea-
ture interaction estimation. A trainable message-passing
function could be learned to further update node embedding,
based on the assumption that two input features which corre-
spond to similar nodes in the KG should have similar weight
vectors in the node embedding space [Ruiz et al., 2023].

Notably,
tabular
semantic
representation
is
a
prevalent
topic
in
Natural
Language
Processing
[Arik and Pﬁster, 2021],
e.g.,
Tabular QA and Tabular
semantic parsing.
However, the majority of benchmark
datasets in this domain enriches full-text descriptions, which
falls outside the scope of this survey. Interested readers are
directed to [] for a comprehensive exploration.

3.2
Inter-Column Dependency Modeling
In tables, different columns may exhibit overlapping seman-
tics and correlations, with decision-making often contingent
upon latent factors behind certain interactions. For example,
in a clinical setting, correlations exist behind patient demo-
graphic attributes such as gender, age and vulnerability to
certain diseases. The patient’s response to a speciﬁc medi-
cal diagnosis may also be intricately linked to their familial
history of inherited diseases. Formulating data dependencies
behind tabular columns improves representation learning and
facilitates downstream decision-making, representing a cen-
tral challenge.

In tables, different columns may exhibit overlapping se-
mantics and correlations, with decision-making often contin-
gent upon latent factors behind certain interactions. For ex-

5
```

## PDF Page 006

```text
ample, in a clinical setting, correlations exist behind patient
demographic attributes such as gender, age and vulnerability
to certain diseases. The patient’s response to a speciﬁc med-
ical diagnosis may also be intricately linked to their familial
history of inherited diseases. Formulating data dependencies
behind tabular columns improves representation learning and
facilitates downstream decision-making, representing a cen-
tral challenge. Challenges In tabular data, different attributes
work complementary to each other and intricate relationships
often exist behind their observed values.
Capturing these
dependency structures is crucial for modeling the observed
data and enhancing representation capability. Moreover, deep
neural networks (DNNs) encounter challenges when learn-
ing from dense numerical tabular features due to the com-
plexity of optimization hyperplanes in fully connected mod-
els, which increases the risk of converging to local optima
[Fern´andez-Delgado et al., 2014].
Structure modeling can
alleviate this challenge by uncovering critical factors and
ease the learning burden. Commonly employed data struc-
tures include trees [Silva et al., 2020; Zhao et al., 2022a],
graphs [Zhou et al., 2022; Zhao et al., 2024], and capsules
[Chen et al., 2022] and logic rules [Ren et al., 2024]. For ex-
ample, tree-based method shows its merit in iteratively pick-
ing the features with the largest statistical information gain
[Chen and Guestrin, 2016]. In this survey, we explore recent
advancements to capture relations across tabular columns in
three streads:

Sub-Challenge 1: Hierarchical Structure Modeling. Hi-
erarchical Structure deﬁnes an arrangement where abstract
concepts are delineated as a function of less abstract ones.
This hierarchical relation is prevalent in tables. For example,
a table may have columns representing country, region, and
city, creating a hierarchy where cities are nested within re-
gions, and regions are nested within countries. Identifying,
capturing, and modeling latent hierarchical structures consti-
tutes a fundamental challenge in this context.

Sub-Challenge 2: Interactive Structures Modeling. In
tables, different columns may exhibit overlapping seman-
tics and correlations, with decision-making often contingent
upon latent factors behind certain interactions. For example,
in a clinical setting, correlations exist behind patient demo-
graphic attributes such as gender, age and vulnerability to
certain diseases. The patient’s response to a speciﬁc medi-
cal diagnosis may also be intricately linked to their familial
history of inherited diseases. Formulating data dependencies
behind tabular columns improves representation learning and
facilitates downstream decision-making, representing a cen-
tral challenge.

Sub-Challenge 3: Latent Structure Discovery.
The
challenges presented by Challenge 1 and Challenge 2 raise
a fundamental question regarding the modeling of data de-
pendency structures. However, such structure is usually la-
tent and unknown, particularly in situations where domain-
speciﬁc knowledge is absent. The discovery of such struc-
tures is essential for advancing structural modeling and serves
as valuable evidence for root cause analysis, enhancing the
explanatory capabilities of the model in a data-driven way.

Solution to Sub-Challenge 1:
Depending on the tar-
get of speciﬁc structure, such methods can be divided

into three sub-directions.
Sub-Solution 1a: tree struc-
ture modeling.
DeepGBM [Ke et al., 2019] is a pioneer-
ing work that integrates the advantages of DNN and GBDT.
DeepGBM comprises two distinct neural network compo-
nents:
CatNN, specialized in managing sparse categori-
cal features, and GBDT2NN, tailored for distilling knowl-
edge from GBDT to process dense numerical features. The
NODE architecture [Popov et al., 2019] generalizes ensem-
bles of oblivious decision trees, harnessing the advantages of
both end-to-end gradient-based optimization and the efﬁcacy
of multi-layer hierarchical representation learning. GrowNet
[Badirli et al., 2020] employs shallow neural networks as
weak learners within a versatile gradient boosting framework.
[Good et al., 2023] introduce an innovative framework that
pioneers the alternation between sparse feature learning and
differentiable decision tree construction. This approach aims
to generate small, interpretable trees while maintaining high
performance.

Sub-Solution 1 b: neural module-based structure learn-
ing. TABCAPs [Chen et al., 2022] utilize capsule networks
to model feature-wise interactions. In the primary capsule
layer, each sample undergoes encoding into multiple vectorial
features using optimizable multivariate Gaussian kernels [].
Subsequently, a successive iterative process of feature clus-
tering is applied to attain higher-level semantics. TANGOS
[Jeffares et al., 2022] utilizes a sparse and orthogonal regu-
larization on the neural network, encouraging latent neurons
to emphasize sparse, non-overlapping input features. This ap-
proach results in a collection of diverse and specialized la-
tent units. Net-DNF [Katzir et al., 2020] presents an innova-
tive framework characterized by an inherent inductive bias
that yields models structured according to logical Boolean
formulas in disjunctive normal form (DNF) over afﬁne soft-
threshold decision terms. Moreover, Net-DNFs actively pro-
mote localized decision-making processes executed over dis-
crete subsets of the input features.

Sub-Solution 1c: graph structure modeling, with a con-
siderable body of research dedicated to this direction. These
approaches typically construct a graph based on predeﬁned
node and edge categories before using (heterogeneous vari-
ants of) graph neural networks to capture a representation
of structure.
Among these approaches, graph neural net-
works (GNN) are commonly employed to model (i) Feature-
wise Interactions that Captures interactions and dependen-
cies between individual features; (ii) Instance-wise Rela-
tions that models relationships between different instances
or rows of the tabular data; and (iii) Feature-Instance cor-
relations that address correlations between features and spe-
ciﬁc instances within the table. Feature-wise graph modeling
aims to automatically estimate and represent relations among
tabular features in the form of a learnable weighted graph
[Zhou et al., 2022; Yan et al., 2023]. The learning procedure
can be summarized into the following steps: (1) Graph Con-
struction. They represent each feature as a node and esti-
mate pair-wise feature interactions as an adjacency matrix.
(2) Graph Structure Learning. To estimate expressive fea-
ture relations and learn a reliable graph structure, prior works
primarily focus on learning the adjacency matrix, consider-
ing three key factors: 1) node semantic meaning; 2) im-

6
```

## PDF Page 007

```text
plicit feature relations [Zhao et al., 2022b]; 3) homogeneous
assumption in GNN that heterogeneous tabular property vi-
olates the assumption of GNNs that connected nodes should
exhibit similar patterns [Zhu et al., 2020]. [Yan et al., 2023]
generates data-adaptive edge weights by performing node se-
mantic matching. [Zhou et al., 2022] both consider node se-
mantic matching and high-order interaction and achieve this
by an ensemble graph that consists of an adaptive probabil-
ity adjacency matrix with self attention and a static graph
which calculate relation topology score through node seman-
tic embeddings. Recently, [Wan et al., 2023] ﬁnd that fea-
tures from multiple ﬁelds in tabular data exhibit different pat-
terns and it is difﬁcult for all of them to be matched with
one single graph. To address this, they ﬁrst perform a hier-
archically clustering method to separates initial tabular data
into several parts with minimal correlation and then derived
graph structures from decorrelated clusters that have minimal
feature correlations. (3) Graph Sparﬁcation. To remove
redundant feature relations and improve training efﬁciency
without a constructed dense graph, they selectively collects
salient features for the ﬁnal prediction []. [Yan et al., 2023]
design a global readout node to selectively collect salient fea-
tures from each layer. [Zhou et al., 2022] employ the rein-
forcement learning method to strengthen the key feature in-
teraction connections. Instance-wise graph modeling treats
each instance as a node in a graph and cast tabular classiﬁca-
tion as node classiﬁcation problem [Liao and Li, 2023]. The
third line of feature-instance graph modeling aim to model
instance-feature associates and perform message Propagation
to enhance the target data instance representations. They con-
struct a data-feature bipartite graph with data instance nodes
and feature value nodes and then perform message passing on
hypergraph neural network [Du et al., 2022].

Solution to Sub-Challenge 2. Interactive Structures Mod-
eling formulates data dependency in a sequential decision-
making framework, where the high-level concept depends
on the local decisions made at every step.
Sub-solution
2a comprises transformer-based methods that leverage se-
quential attention mechanisms to determine which features
to consider at each decision step. This approach enhances in-
terpretability and improves learning efﬁciency by allocating
learning capacity to the most salient features. For instance,
TabNet [Arik and Pﬁster, 2021] designs a sequential attention
mechanism for both feature selection and reasoning. SAINT
[Somepalli et al., 2022] introduces the Self-Attention and In-
tersample Attention Transformer, allowing attention mecha-
nisms over both rows and columns. NAN [Luo et al., 2020]
introduces a Network On Network (NON) architecture tai-
lored for tabular data classiﬁcation. NON comprises three in-
tegral components: a ﬁeld-wise network at the base, designed
to capture intra-ﬁeld information; an across-ﬁeld network in
the middle, dynamically selecting suitable operations based
on data characteristics; and an operation fusion network at
the summit, facilitating deep fusion of outputs from the cho-
sen operations.

Sub-Solution 2b investigated using Differentiable Deci-
sion Tree (DDTs) for reinforcement learning tasks, with
the goal to combine the ﬂexibility of neural networks with
the interpretable structure of decision trees. Existing works

focus on policy learning using DDTs [Silva et al., 2020;
Tambwekar et al., 2023; Pace et al., 2022], on the contrary,
[Kalra and Brown, 2023] aims to learn interpretable reward
functions using DDTs.

Solution to Sub-Challenge 3. Latent Structure Discovery
aims to learn latent dependencies in a fully data-driven man-
ner. Deﬁning the structure of tabular data can be challeng-
ing, especially without domain knowledge. As an alternative
approach, recent efforts have explored the use of differen-
tiable strategies to autonomously search for the tabular struc-
ture, as seen in AGEBO-Tabular [Egele et al., 2021] and Tab-
NAS [Yang et al., 2022]. Another direction involves leverag-
ing generative models for discovering latent structures, which
will be elaborated upon in Section 3.3.

3.3
Specialized Learning Tasks on Tabular Data

In addition to strategies that enhance data representations by
attribute-speciﬁc encoding and relation modeling, a myriad of
works focuses on speciﬁc tasks and learning goals on tabular
data. These tasks are critical for the broader application of ta-
bles, and may provide additional learning signals to improve
tabular representations. In this section, we introduce two rep-
resentative side learning tasks, generative modeling of tabular
data, and knowledge transfer across tables in similar domains.

Tabular Data Generation Tasks
Tabular data is a prevalent data format in various indus-
trial sectors, including ﬁnance and electronic health records.
However, the limited privacy considerations constrain the
feasibility of releasing such data.
Moreover, the collec-
tion of such data involves intricate procedures, such as
unbalanced data nature, ensuring participant willingness
and synchronized updates.
Consequently, collected tab-
ular datasets often contain missing values.
The genera-
tion of authentic tabular data is crucial, particularly in the
contexts of tabular data imputation and synthetic data cre-
ation.
Existing works primarily devise model architec-
tures based on popular generative models, including GAN
[Goodfellow et al., 2020], VAE [Kingma, 2013], and the dif-
fusion model [Wijmans and Baker, 1995]. These efforts aim
to tackle three core challenges prevalent in tabular data gener-
ation: 1) Input Heterogeneity; 2) Sampling Quality; 3) Latent
Structure Modeling.

As a pionering work in the realm of Generative Ad-
versarial Networks (GANs), medGAN, as described by
[Choi et al., 2017], integrates both an auto-encoder and a
GAN to effectively generate diverse sets of continuous
and/or binary medical data.
Subsequently, TableGAN
[Park et al., 2018] employs a Convolutional Neural Network
(CNN) for feature processing. To address these complexities
in modeling numerical features, CTGAN [Zhao et al., 2021]
enhances its training procedure by incorporating mode-
speciﬁc normalization and mitigates data imbalance through
the implementation of a conditional generator.

The second group leverage Variational Autoencoder
(VAE) methodologies, employing the well-known ’encode-
sampling-decode’ pipeline. VAEM [Ma et al., 2020] under-
goes a two-stage training process. A Variational Autoencoder
(VAE) is employed to establish a more homogeneous latent

7
```

## PDF Page 008

```text
representation across dimensions in the ﬁrst stage. Subse-
quently, this continuously extracted latent representation is
extracted and further utilized in a second VAE for the pur-
pose of dependency modeling. Building upon the principles
introduced by VAEM, TABSYN [Zhang et al., 2023] incor-
porates the extracted latent representation into a diffusion
model while HH-VAE [Peis et al., 2022] introduces Hamilto-
nian Monte Carlo to improved approximate inference quality.
Contrary to the previously mentioned approaches, GOGGLE
[Liu et al., 2022] focuses on learning a graph structure within
the latent space.

The third group are constructed based on a diffusion
model [], which approximates the target distribution by
examining the endpoint of a Markov chain.
This chain
originates from a speciﬁed parametric distribution, com-
monly chosen as a standard Gaussian distribution.
CoDi
[Lee et al., 2023] and TABDDPM [Kotelnikov et al., 2023]
are two concurrent works that leverage Gaussian diffusion
models and Multinomial diffusion models to formulate nu-
merical and categorical data seperatelly.
Current works
mainly borrow a similar idea on application-driven tasks, e.g.,
ﬁnance domain [Sattarov et al., 2023].
Differently, STaSy
[Kim et al., 2022a] proposes a self-paced learning technique
and a ﬁne-tuning strategy, which further increases the sam-
pling quality and diversity by stabilizing the denoising score
matching training. SOS [Kim et al., 2022b] oversamples mi-
nor classes since imbalanced classes frequently lead to sub-
optimal training outcomes.

Tabular Data Imputation Tasks
Another line of works address the missing value problems
and focus on data imputation.
Predictive approaches to
missing data imputation can be categorized in two fami-
lies [Telyatnikov and Scardapane, 2023]: (i) imputing miss-
ing data through estimating statistics using the entire dataset
[Lakshminarayan et al., 1996; Nazabal et al., 2020]; (ii) in-
ferring the missing components employing similar data
points to the one having missing values, e.g, KNN-based
method [Acuna and Rodriguez, 2004]. To both model fea-
ture interaction in a global manner and leverage simi-
lar sample information, recent works [Spinelli et al., 2020]
[Telyatnikov and Scardapane, 2023] explored the assumption
of endowing tabular data with a graph topology and then ex-
ploiting the message mechanism to impute missing value.
The difﬁculty and challenges here remain in the deﬁnition of
a suitable distance metric to compute graph connectivity be-
forehand and design a customized procedure to sparsify the
graph [Telyatnikov and Scardapane, 2023].

Pretraining on Tabular Data
Challenges Tabular transference aims to transfer knowledge
between tables. Tabular data exhibit variations in both the
number and types of columns (termed as variable-column),
posing a challenge for tabular deep learning models to trans-
fer knowledge effectively from one table to another.
Be-
sides, in contrast to image and text modalities, tabular data are
highly domain-speciﬁc and often lack extensive, high-quality
datasets. These three challenges can result in poor general-
ization abilities across diverse tabular datasets. Based on the

transfering difﬁculty and data distribution shift types, the core
research questions can be classiﬁed into the following streads:

Sub-Challenge 1: Covariant Shift.
Covariate shift is
a common scenario in industrial practice, signifying a shift
in the marginal distribution of features while the decision
boundary of the model, denoted as p(y|x), remains unaltered.
For instance, a patient may undergo multiple visits to a clin-
ical institution, leading to a shifted feature representation.
However, the underlying mechanism p(y|x) remains stable.

Sub-Challenge 2:
Distribution Shift with Varied
Columns. In industrial practice, feature design constitutes
a critical step where scientists and engineers may introduce
new features while removing redundant or unnecessary fea-
tures. Given the substantial overlap in features, retraining the
entire model is time-consuming and results in inefﬁciencies
in labor. However, formulating an effective transfer learn-
ing paradigm that incorporates new feature information while
discarding removed feature knowledge is a non-trivial task.

Sub-Challenge 3: Distribution Shift across Domains Vi-
sion and text models exhibit adaptability to a diverse array
of tasks. This adaptability is attributed to the shared general
representations present in both sentences and images, which
shows task-agnostic properties [Farahani et al., 2021]. How-
ever, in the context of heterogeneous data [Ren et al., 2022a],
a pertinent question arises: is there shared knowledge across
tables, considering that two distinct tables can possess en-
tirely different column numbers and associated semantic
meanings?

Solution to Sub-Challenge 1 is within-table pretraining
that only covariate shift occurs.
The primary objective is
to devise a self-supervised loss and create a corrupted or
augmented rendition of the initial tabular data. In the case
of VIME [Yoon et al., 2020], a mask matrix M is applied
to the initial tabular data X to generate a corrupted ver-
sion ˆ
X as input.
The model then undertakes tabular data
reconstruction and mask vector estimation, constituting two
self-supervised loss components. Conversely, the subsequent
work, SCARF [Bahri et al., 2021], generates a corrupted ver-
sion by replacing each feature with a random draw from its
empirical marginal distribution. Additionally, it introduces
a contrastive loss. In contrast to these approaches, SubTab
[Ucar et al., 2021] posits that reconstructing the data from a
subset of its features, rather than from its corrupted version
in an autoencoder setting, can better capture the underlying
latent representation.

Solution to Sub-Challenge 2 is across-table pretrain-
ing that formulates a versatile model capable of ac-
commodating variable-column tables.
One direction is
to convert tabular data (cells in columns) into a se-
quence of semantically encoded tokens, e.g., TransTab
[Wang and Sun, 2022],
MED
ITAB
[Wang et al., 2023],
TABRET[Onishi et al., 2023], UniTabE [Yang et al., 2023].
Another line of works aim to propose a pseudo-feature
method for aligning the upstream and downstream feature
sets in heterogeneous data, e.g., [Levin et al., 2022].

Sub-Solution 3a to Sub-Challenge 3:
is Cross-domain
pretraining that goes beyond the limitations imposed by
variable-column structures and domain-speciﬁc constraints.
XTab [Zhu et al., 2023], as a pioneering work, engages in

8
```

## PDF Page 009

```text
Homogeneous Representation
[Huang et al., 2020], [Gorishniy et al., 2021]
Element Representation
Semantic Representation

Representation

DeepGBM [Ke et al., 2019], [Popov et al., 2019],
GrowNet [Badirli et al., 2020], [Good et al., 2023],
TABCAPs [Chen et al., 2022], TANGOS [Jeffares et al., 2022],
Net-DNF [Katzir et al., 2020], [Zhou et al., 2022],
[Yan et al., 2023], [Wan et al., 2023],
[Liao and Li, 2023], [Du et al., 2022]

Hierarchical
structure modeling

Dependency
modeling

TabNet [Arik and Pﬁster, 2021],
SAINT [Somepalli et al., 2022], NAN [Luo et al., 2020],
[Silva et al., 2020], [Tambwekar et al., 2023],
[Pace et al., 2022], [Kalra and Brown, 2023]
Latent Structure Discovery
AGEBO-Tabular [Egele et al., 2021], TabNAS [Yang et al., 2022]

Interactive
Structures Modeling

medGAN [Choi et al., 2017], TableGAN [Park et al., 2018],
CTGAN [Zhao et al., 2021]

Generative Adversarial
Networks

Variational Autoencoder
VAEM [Ma et al., 2020], TABSYN [Zhang et al., 2023],
HH-VAE [Peis et al., 2022], GOGGLE [Liu et al., 2022]

Generation

CoDi [Lee et al., 2023], TABDDPM [Kotelnikov et al., 2023],
[Sattarov et al., 2023], STaSy [Kim et al., 2022a],
SOS [Kim et al., 2022b]

Diffusion Model

within table pretraining
VIME [Yoon et al., 2020], SCARF [Bahri et al., 2021],
SubTab [Ucar et al., 2021]

TransTab [Wang and Sun, 2022], MED ITAB [Wang et al., 2023],
TABRET[Onishi et al., 2023], UniTabE [Yang et al., 2023],
[Levin et al., 2022]
across domain pretraining
XTab [Zhu et al., 2023]

across table pretraining

Transference

TabLLM [Hegselmann et al., 2023], Anypredict [Wang et al., 2023],
GReaT [Borisov et al., 2022b], Graphcare [Jiang et al., 2023],
CHAIN-OF-TABLE [Wang et al., 2024b]

transference with
Large Language Model

Table 1: An example table.

pretraining on a diverse set of over 150 tables collected from
ﬁnance, education, and medical domains. To address col-
umn variate challenges, Xtab [Zhu et al., 2023] utilize inde-
pendent featurizers and use federated learning to pretrain the
shared component. Notably, XTab doesn’t strive to learn a
universal tokenizer applicable to all tables. Instead, its goal is
to acquire a weight initialization that exhibits generalizability
across various downstream tasks.

Sub-Solution
3b
to
Sub-Challenge
3.
Cur-
rently,
transference
with
LLMs
emerges
as
a
new
direction
for
across-domain
transference.
TabLLM
[Hegselmann et al., 2023], Anypredict [Wang et al., 2023],
GReaT [Borisov et al., 2022b] ﬁrst serialize the feature
names and values into a natural language string.
This
string is then combined with a task-speciﬁc prompt for
model ﬁne-tuning. Recently, Graphcare [Jiang et al., 2023]
extracts healthcare-related knowledge graph (KG) from
LLMs. The extracted KG is expected to embed generalizable
representation and can be used to improve EHR-based
predictions.

4
Conclusion and Future Directions
4.1
Representation
♣Benchmarks. Tabular data stands as a prevalent data
format in industrial settings; however, its accessibility is fre-

quently constrained due to concerns surrounding data privacy,
particularly in domains such as clinical and ﬁnance. The re-
lease and synthesis of high-quality tabular data would signif-
icantly enhance algorithmic design and contribute substan-
tively to the advancement of representation learning.

♣Theoretical Analysis. Existing works achieve promis-
ing empirical performance on tabular data modeling prob-
lems, the theoretical analysis remains an open problem. We
believe that rigorous analyses can provide in-depth insights
and inspire the development of new tabular-based methods.
Here we propose several research questions: (1) How to for-
mulate and analyze the inﬂuence of missing-value problem
in tabular representation? (2) Different tabular columns gen-
erally exhibit a diversity of distribution statistics, e.g., mean,
variance. How to evaluate and quantify the signiﬁcance of
such variability in representation learning and loss design?

♣Empirical Analysis A pioneering work in [] demon-
strates that shallow layer in DNN shares generalizable fea-
tures, e.g., image edge, texture, which builds empirical foun-
dations for transfer learning in image domain. However, em-
pirical validation regarding the transferability and generaliza-
tion of knowledge within the framework of tabular represen-
tations remains largely unexplored. Further exploration is re-
quired to comprehensively investigate and validate these as-
pects within the tabular domain.

9
```

[EXTRACTION_LIMITATION: physical PDF page 009: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 1

| Representation | Homogeneous Representation<br>Element Representation<br>Semantic Representation | [Huang et al., 2020], [Gorishniy et al., 2021] |
| --- | --- | --- |
|  | Hierarchical<br>structure modeling | DeepGBM [Ke et al., 2019], [Popov et al., 2019],<br>GrowNet [Badirli et al., 2020], [Good et al., 2023],<br>TABCAPs [Chen et al., 2022], TANGOS [Jeffares et al., 2022],<br>Net-DNF [Katzir et al., 2020], [Zhou et al., 2022], |
| Dependency<br>modeling | Interactive<br>Structures Modeling | [Yan et al., 2023], [Wan et al., 2023],<br>[Liao and Li, 2023], [Du et al., 2022]<br>TabNet [Arik and Pfister, 2021],<br>SAINT [Somepalli et al., 2022], NAN [Luo et al., 2020],<br>[Silva et al., 2020], [Tambwekar et al., 2023], |
|  | Latent Structure Discovery<br>Generative Adversarial<br>Networks | [Pace et al., 2022], [Kalra and Brown, 2023]<br>AGEBO-Tabular [Egele et al., 2021], TabNAS [Yang et al., 2022]<br>medGAN [Choi et al., 2017], TableGAN [Park et al., 2018],<br>CTGAN [Zhao et al., 2021] |
| Generation | Variational Autoencoder | VAEM [Ma et al., 2020], TABSYN [Zhang et al., 2023],<br>HH-VAE [Peis et al., 2022], GOGGLE [Liu et al., 2022] |
|  | Diffusion Model | CoDi [Lee et al., 2023], TABDDPM [Kotelnikov et al., 2023],<br>[Sattarov et al., 2023], STaSy [Kim et al., 2022a], |
|  | within table pretraining | SOS [Kim et al., 2022b]<br>VIME [Yoon et al., 2020], SCARF [Bahri et al., 2021],<br>SubTab [Ucar et al., 2021] |
| Transference | across table pretraining<br>across domain pretraining | TransTab [Wang and Sun, 2022], MED ITAB [Wang et al., 2023],<br>TABRET[Onishi et al., 2023], UniTabE [Yang et al., 2023],<br>[Levin et al., 2022]<br>XTab [Zhu et al., 2023] |
|  | transference with<br>Large Language Model | TabLLM [Hegselmann et al., 2023], Anypredict [Wang et al., 2023],<br>GReaT [Borisov et al., 2022b], Graphcare [Jiang et al., 2023],<br>CHAIN-OF-TABLE [Wang et al., 2024b] |

## PDF Page 010

```text
♣Element Representation. Existing works mainly con-
sider tabular heterogeneous nature and transform mixed type
feature into a uniﬁed continuous space. One pioneering work,
[], ﬁrst split numerical features into bins and and ﬁnd that
bin-based embedding could large improve performance. The
obtention of element units, especially from the perspective of
available external knowledge, is still an under-explored prob-
lem in the tabular data domain.

♣Semantic Representation. Given our primary focus
on tabular data featuring numerical and categorical features,
there are limited transferable representations within these val-
ues. However, tabular data is inherently domain-speciﬁc, im-
plying that it should exhibit rich domain knowledge. Explor-
ing the usage and interaction with large language models rep-
resents a promising direction. This approach would offer aux-
iliary information, enhancing both the semantic and general-
izable representation of tabular data.

4.2
Dependency Modeling
♣Temporal Dependency Modeling Current studies pre-
dominantly address static scenarios wherein tabular features
remain constant.
Real-world datasets frequently manifest
temporal properties, such as sequential Electronic Health
Record (EHR) tabular data and sequential ﬁnancial data.
Exploring methodologies for learning dynamic dependen-
cies within temporal tabular data represents a practical and
promising direction.

♣Dependency Modeling with Auxiliary Knowledge
Due to privacy concerns and labor costs, prior research en-
deavors have explored and modeled tabular data structures
without incorporating external knowledge.
With the ad-
vent of Large Language Models (LLMs) and RAG tools
[Zhang et al., 2024], the prospect of constructing a trustwor-
thy database and knowledge graph to enhance the quality of
dependency discovery and the modeling of dependency struc-
tures emerges as an intriguing and promising direction.

♣Modeling Data Dependency with Missing Features
and Labels In practical settings, tabular data often encom-
passes instances with missing features or labels. For instance,
within Electronic Health Record (EHR) data, certain patient
records may exhibit absence of values pertaining to speciﬁc
medical tests, diagnoses, or other health-related features. The
issue of missingness has been underexplored in existing liter-
ature. One important direction would be develop robust de-
pendency models that can effectively handle such scenarios.
This involves designing algorithms and approaches that can
infer dependencies, patterns, or correlations in the presence
of missing data, ensuring that the learned dependencies re-
main applicable and informative even when confronted with
incomplete information.

4.3
Generation
♣Sampling quality Current research primarily relies on
generative models for the purpose of synthesizing artiﬁcial
tabular data. However, realistic tabular data are imbalanced,
missingness and heterogeneous. A classical generative model
exhibits a tendency to emphasize the majority class while
overlooking its minority components, resulting in substan-
tial biases affecting the quality of generated data. Further-

more, the presence of missing data introduces signiﬁcant un-
certainty during the generation process. Addressing this chal-
lenge involves the incorporation of probabilistic models, rep-
resenting a crucial direction for improvement. Besides, Re-
cent work [] has observed that the heterogeneous nature of
tabular data causes mode collapse in the latent space when
employing VAE-based methods. Considering the heteroge-
neous property in the latent space and improve sampling qual-
ity is an intriguing and important research problem.

♣Structure Modeling. Contemporary research predom-
inantly explores the utilization of advanced generative mod-
els for synthesizing tabular data, e.g, from GAN to diffusion
models. However, the incorporation of dependency modeling
in the generation process is frequently overlooked in recent
works. Leveraging the inherent strengths of data structure
modeling, e.g., integrate and adapt tree structure into diffu-
sion model stands as an interesting and challenging research
question.

4.4
Transference

♣Adaptation without Accessing to Source Data In an
industrial setting, retraining models is expensive and time-
consuming [Ren et al., 2022b]. A more realistic setting con-
sidering covariate shift is tabular test time adaptation, where
only pretrained model and target tabular feature are available.
The development of a tailored loss function and adaptation
model designed speciﬁcally for tabular data holds the poten-
tial to yield substantial cost savings for industry companies.

♣Adaptation with Continual Distribution Shift. Cur-
rent research predominantly focuses on the static nature of
tabular data, which does not accurately reﬂect the dynamic
nature inherent in realistic ﬁnance or clinical data. The devel-
opment of a robust and generalizable model capable of han-
dling the evolving distribution shift, e.g., open feature sets, in
tabular data would capture the attention of the industry.

♣Adaptation with Large Language Models. Given that
tabular data is inherently domain-speciﬁc and may encom-
pass diverse columns, previous works use column imputation
strategies to ensure alignment across columns. However, the
imputed data often contain signiﬁcant noise. Exploring the
utilization and integration of LLMs for column information
imputation emerges as an intriguing and promising direction

References

[Acuna and Rodriguez, 2004] Edgar Acuna and Caroline

Rodriguez. The treatment of missing values and its ef-
fect on classiﬁer accuracy. In Classiﬁcation, Clustering,
and Data Mining Applications: Proceedings of the Meet-
ing of the International Federation of Classiﬁcation So-
cieties (IFCS), Illinois Institute of Technology, Chicago,
15–18 July 2004, pages 639–647. Springer, 2004.

[Arik and Pﬁster, 2021] Sercan ¨O Arik and Tomas Pﬁster.

Tabnet: Attentive interpretable tabular learning. In Pro-
ceedings of the AAAI conference on artiﬁcial intelligence,
volume 35, pages 6679–6687, 2021.

[Badirli et al., 2020] Sarkhan Badirli, Xuanqing Liu, Zheng-

ming Xing,
Avradeep Bhowmik,
Khoa Doan,
and

10
```

## PDF Page 011

```text
Sathiya S Keerthi.
Gradient boosting neural networks:
Grownet. arXiv preprint arXiv:2002.07971, 2020.
[Bahri et al., 2021] Dara Bahri, Heinrich Jiang, Yi Tay, and

Donald Metzler. Scarf: Self-supervised contrastive learn-
ing using random feature corruption. In International Con-
ference on Learning Representations, 2021.
[Borisov et al., 2022a] Vadim Borisov,
Tobias Leemann,
Kathrin Seßler, Johannes Haug, Martin Pawelczyk, and
Gjergji Kasneci. Deep neural networks and tabular data: A
survey. IEEE transactions on neural networks and learn-
ing systems, 2022.
[Borisov et al., 2022b] Vadim Borisov, Kathrin Seßler, To-

bias Leemann, Martin Pawelczyk, and Gjergji Kasneci.
Language models are realistic tabular data generators.
arXiv preprint arXiv:2210.06280, 2022.
[Chen and Guestrin, 2016] Tianqi Chen and Carlos Guestrin.

Xgboost: A scalable tree boosting system. In Proceedings
of the 22nd acm sigkdd international conference on knowl-
edge discovery and data mining, pages 785–794, 2016.
[Chen et al., 2022] Jintai Chen, KuanLun Liao, Yanwen

Fang, Danny Chen, and Jian Wu. Tabcaps: A capsule neu-
ral network for tabular data classiﬁcation with bow rout-
ing. In The Eleventh International Conference on Learn-
ing Representations, 2022.
[Choi et al., 2017] Edward Choi, Siddharth Biswal, Bradley

Malin, Jon Duke, Walter F Stewart, and Jimeng Sun. Gen-
erating multi-label discrete patient records using genera-
tive adversarial networks. In Machine learning for health-
care conference, pages 286–305. PMLR, 2017.
[Du et al., 2022] Kounianhua Du, Weinan Zhang, Ruiwen

Zhou, Yangkun Wang, Xilong Zhao, Jiarui Jin, Quan Gan,
Zheng Zhang, and David P Wipf.
Learning enhanced
representation for tabular data via neighborhood propaga-
tion. Advances in Neural Information Processing Systems,
35:16373–16384, 2022.
[Egele et al., 2021] Romain Egele, Prasanna Balaprakash,

Isabelle Guyon, Venkatram Vishwanath, Fangfang Xia,
Rick Stevens, and Zhengying Liu. Agebo-tabular: joint
neural architecture and hyperparameter search with auto-
tuned data-parallel training for tabular data. In Proceed-
ings of the International Conference for High Performance
Computing, Networking, Storage and Analysis, pages 1–
14, 2021.
[Farahani et al., 2021] Abolfazl Farahani, Sahar Voghoei,

Khaled Rasheed, and Hamid R Arabnia. A brief review
of domain adaptation. Advances in data science and infor-
mation engineering: proceedings from ICDATA 2020 and
IKE 2020, pages 877–894, 2021.
[Fern´andez-Delgado et al., 2014] Manuel
Fern´andez-
Delgado,
Eva Cernadas,
Sen´en Barro,
and Dinani
Amorim. Do we need hundreds of classiﬁers to solve real
world classiﬁcation problems?
The journal of machine
learning research, 15(1):3133–3181, 2014.
[Good et al., 2023] Jack Henry Good, Torin Kovach, Kyle

Miller, and Artur Dubrawski. Feature learning for inter-

pretable, performant decision trees. In Thirty-seventh Con-
ference on Neural Information Processing Systems, 2023.
[Goodfellow et al., 2020] Ian
Goodfellow,
Jean
Pouget-
Abadie, Mehdi Mirza, Bing Xu, David Warde-Farley,
Sherjil Ozair, Aaron Courville, and Yoshua Bengio. Gen-
erative adversarial networks.
Communications of the
ACM, 63(11):139–144, 2020.
[Gorishniy et al., 2021] Yury Gorishniy,
Ivan Rubachev,
Valentin Khrulkov, and Artem Babenko. Revisiting deep
learning models for tabular data. Advances in Neural In-
formation Processing Systems, 34:18932–18943, 2021.
[Hegselmann et al., 2023] Stefan Hegselmann,
Alejandro
Buendia, Hunter Lang, Monica Agrawal, Xiaoyi Jiang,
and David Sontag. Tabllm: Few-shot classiﬁcation of tab-
ular data with large language models.
In International
Conference on Artiﬁcial Intelligence and Statistics, pages
5549–5581. PMLR, 2023.
[Huang et al., 2020] Xin Huang,
Ashish Khetan,
Milan
Cvitkovic, and Zohar Karnin.
Tabtransformer: Tabu-
lar data modeling using contextual embeddings.
arXiv
preprint arXiv:2012.06678, 2020.
[Jeffares et al., 2022] Alan Jeffares, Tennison Liu, Jonathan

Crabb´e, Fergus Imrie, and Mihaela van der Schaar. Tan-
gos: Regularizing tabular neural networks through gradi-
ent orthogonalization and specialization. In The Eleventh
International Conference on Learning Representations,
2022.
[Jiang et al., 2023] Pengcheng Jiang,
Cao Xiao,
Adam
Cross, and Jimeng Sun.
Graphcare: Enhancing health-
care predictions with open-world personalized knowledge
graphs. arXiv preprint arXiv:2305.12788, 2023.
[Kalra and Brown, 2023] Akansha
Kalra
and
Daniel
S
Brown.
Can
differentiable
decision
trees
learn
interpretable reward
functions?
arXiv
preprint
arXiv:2306.13004, 2023.
[Katzir et al., 2020] Liran Katzir, Gal Elidan, and Ran El-

Yaniv. Net-dnf: Effective deep modeling of tabular data.
In International conference on learning representations,
2020.
[Ke et al., 2019] Guolin Ke, Zhenhui Xu, Jia Zhang, Jiang

Bian, and Tie-Yan Liu. Deepgbm: A deep learning frame-
work distilled by gbdt for online prediction tasks. In Pro-
ceedings of the 25th ACM SIGKDD International Confer-
ence on Knowledge Discovery & Data Mining, pages 384–
394, 2019.
[Kim et al., 2022a] Jayoung Kim,
Chaejeong Lee,
and
Noseong Park. Stasy: Score-based tabular data synthe-
sis. In The Eleventh International Conference on Learning
Representations, 2022.
[Kim et al., 2022b] Jayoung Kim, Chaejeong Lee, Yehjin

Shin, Sewon Park, Minjung Kim, Noseong Park, and Ji-
hoon Cho.
Sos: Score-based oversampling for tabular
data. In Proceedings of the 28th ACM SIGKDD Confer-
ence on Knowledge Discovery and Data Mining, pages
762–772, 2022.

11
```

## PDF Page 012

```text
[Kingma, 2013] Diederik P Kingma. Auto-encoding varia-

tional bayes. arXiv preprint arXiv:1312.6114, 2013.
[Kotelnikov et al., 2023] Akim
Kotelnikov,
Dmitry
Baranchuk,
Ivan
Rubachev,
and
Artem
Babenko.
Tabddpm: Modelling tabular data with diffusion models.
In International Conference on Machine Learning, pages
17564–17579. PMLR, 2023.
[Lakshminarayan et al., 1996] Kamakshi
Lakshminarayan,
Steven A Harp, Robert P Goldman, Tariq Samad, et al.
Imputation of missing data using machine learning tech-
niques. In KDD, volume 96, 1996.
[Lee et al., 2023] Chaejeong
Lee,
Jayoung
Kim,
and
Noseong Park. Codi: Co-evolving contrastive diffusion
models for mixed-type tabular synthesis. arXiv preprint
arXiv:2304.12654, 2023.
[Levin et al., 2022] Roman Levin, Valeriia Cherepanova,

Avi Schwarzschild, Arpit Bansal, C Bayan Bruss, Tom
Goldstein, Andrew Gordon Wilson, and Micah Goldblum.
Transfer learning with deep tabular models. arXiv preprint
arXiv:2206.15306, 2022.
[Li et al., 2019] Ziyan Li, Jianjiang Feng, Zishun Feng, Yun-

qiang An, Yang Gao, Bin Lu, and Jie Zhou. Lumen seg-
mentation of aortic dissection with cascaded convolutional
network. In Statistical Atlases and Computational Models
of the Heart. Atrial Segmentation and LV Quantiﬁcation
Challenges: 9th International Workshop, STACOM 2018,
Held in Conjunction with MICCAI 2018, Granada, Spain,
September 16, 2018, Revised Selected Papers 9, pages
122–130. Springer, 2019.
[Liang et al., 2024] Junjie Liang, Weijieying Ren, HaniﬁSa-

har, and Vasant Honavar. Inducing clusters deep kernel
gaussian process for longitudinal data. In Proceedings of
the AAAI Conference on Artiﬁcial Intelligence, volume 38,
pages 13736–13743, 2024.
[Liao and Li, 2023] Jay Chiehen Liao and Cheng-Te Li.

Tabgsl: Graph structure learning for tabular data predic-
tion. arXiv preprint arXiv:2305.15843, 2023.
[Liu et al., 2017] Honghui Liu, Jianjiang Feng, Zishun Feng,

Jiwen Lu, and Jie Zhou.
Left atrium segmentation in
ct volumes with fully convolutional networks. In Deep
Learning in Medical Image Analysis and Multimodal
Learning for Clinical Decision Support: Third Interna-
tional Workshop, DLMIA 2017, and 7th International
Workshop, ML-CDS 2017, Held in Conjunction with MIC-
CAI 2017, Qu´ebec City, QC, Canada, September 14, Pro-
ceedings 3, pages 39–46. Springer, 2017.
[Liu et al., 2022] Tennison
Liu,
Zhaozhi
Qian,
Jeroen
Berrevoets, and Mihaela van der Schaar. Goggle: Gen-
erative modelling for tabular data by learning relational
structure.
In The Eleventh International Conference on
Learning Representations, 2022.
[Liu et al., 2023] Jixiong Liu, Yoan Chabot, Rapha¨el Troncy,

Viet-Phi Huynh, Thomas Labb´e, and Pierre Monnin. From
tabular data to knowledge graphs: A survey of semantic
table interpretation tasks and methods. Journal of Web Se-
mantics, 76:100761, 2023.

[Luo et al., 2020] Yuanfei Luo, Hao Zhou, Wei-Wei Tu,

Yuqiang Chen, Wenyuan Dai, and Qiang Yang. Network
on network for tabular data classiﬁcation in real-world ap-
plications. In Proceedings of the 43rd International ACM
SIGIR Conference on Research and Development in Infor-
mation Retrieval, pages 2317–2326, 2020.
[Ma et al., 2020] Chao Ma, Sebastian Tschiatschek, Richard

Turner,
Jos´e Miguel Hern´andez-Lobato, and Cheng
Zhang. Vaem: a deep generative model for heterogeneous
mixed type data. Advances in Neural Information Process-
ing Systems, 33:11237–11247, 2020.
[Ma et al., 2022a] Haixu Ma, Yufeng Liu, and Guorong Wu.

Elucidating multi-stage progression of neuro-degeneration
process in alzheimer’s disease. Alzheimer’s & Dementia,
18:e068774, 2022.
[Ma et al., 2022b] Haixu Ma, Donglin Zeng, and Yufeng

Liu. Learning individualized treatment rules with many
treatments: A supervised clustering approach using adap-
tive fusion. Advances in Neural Information Processing
Systems, 35:15956–15969, 2022.
[Ma et al., 2023] Haixu Ma, Donglin Zeng, and Yufeng Liu.

Learning optimal group-structured individualized treat-
ment rules with many treatments.
Journal of Machine
Learning Research, 24(102):1–48, 2023.
[Mackinnon, 2010] A Mackinnon. The use and reporting of

multiple imputation in medical research–a review. Journal
of internal medicine, 268(6):586–593, 2010.
[Nazabal et al., 2020] Alfredo Nazabal, Pablo M Olmos,

Zoubin Ghahramani, and Isabel Valera. Handling incom-
plete heterogeneous data using vaes. Pattern Recognition,
107:107501, 2020.
[Nguyen et al., 2019] Phuc Nguyen, Natthawut Kertkeidka-

chorn, Ryutaro Ichise, and Hideaki Takeda. Mtab: Match-
ing tabular data to knowledge graph using probability
models. arXiv preprint arXiv:1910.00246, 2019.
[Onishi et al., 2023] Soma Onishi, Kenta Oono, and Ko-

hei Hayashi.
Tabret:
Pre-training transformer-based
tabular models for unseen columns.
arXiv preprint
arXiv:2303.15747, 2023.
[Pace et al., 2022] Aliz´ee Pace, Alex J Chan, and Mihaela

van der Schaar. Poetree: Interpretable policy learning with
adaptive decision trees. arXiv preprint arXiv:2203.08057,
2022.
[Park et al., 2018] Noseong Park, Mahmoud Mohammadi,

Kshitij Gorde, Sushil Jajodia, Hongkyu Park, and Young-
min Kim. Data synthesis based on generative adversarial
networks. arXiv preprint arXiv:1806.03384, 2018.
[Peis et al., 2022] Ignacio Peis, Chao Ma, and Jos´e Miguel

Hern´andez-Lobato. Missing data imputation and acquisi-
tion with deep hierarchical models and hamiltonian monte
carlo. Advances in Neural Information Processing Sys-
tems, 35:35839–35851, 2022.
[Popov et al., 2019] Sergei Popov, Stanislav Morozov, and

Artem Babenko. Neural oblivious decision ensembles for

12
```

## PDF Page 013

```text
deep learning on tabular data. In International Conference
on Learning Representations, 2019.
[Qin et al., 2023] Wei Qin, Zetong Chen, Lei Wang, Yunshi

Lan, Weijieying Ren, and Richang Hong.
Read, diag-
nose and chat: Towards explainable and interactive llms-
augmented depression detection in social media.
arXiv
preprint arXiv:2305.05138, 2023.
[Ren and Honavar, 2024] Weijieying Ren and Vasant G

Honavar. Esacl: An efﬁcient continual learning algorithm.
In Proceedings of the 2024 SIAM International Confer-
ence on Data Mining (SDM), pages 163–171. SIAM,
2024.
[Ren et al., 2022a] Weijieying Ren, Lei Wang, Kunpeng Liu,

Ruocheng Guo, Lim Ee Peng, and Yanjie Fu. Mitigating
popularity bias in recommendation with unbalanced inter-
actions: A gradient perspective. In 2022 IEEE Interna-
tional Conference on Data Mining (ICDM), pages 438–
447. IEEE, 2022.
[Ren et al., 2022b] Weijieying Ren, Pengyang Wang, Xi-

aolin Li, Charles E Hughes, and Yanjie Fu.
Semi-
supervised drifted stream learning with short lookback.
In Proceedings of the 28th ACM SIGKDD Conference
on Knowledge Discovery and Data Mining, pages 1504–
1513, 2022.
[Ren et al., 2024] Weijieying Ren, Xiaoting Li, Huiyuan

Chen, Vineeth Rakesh, Zhuoyi Wang, Mahashweta Das,
and Vasant G Honavar. Tablog: Test-time adaptation for
tabular data using logic rules. In Forty-ﬁrst International
Conference on Machine Learning, 2024.
[Ruan et al., 2024] Yucheng Ruan, Xiang Lan, Jingying Ma,

Yizhi Dong, Kai He, and Mengling Feng. Language mod-
eling on tabular data: A survey of foundations, techniques
and evolution. arXiv preprint arXiv:2408.10548, 2024.
[Ruiz et al., 2023] Camilo Ruiz, Hongyu Ren, Kexin Huang,

and Jure Leskovec. High dimensional, tabular deep learn-
ing with an auxiliary knowledge graph. In Thirty-seventh
Conference on Neural Information Processing Systems,
2023.
[Sahakyan et al., 2021] Maria Sahakyan, Zeyar Aung, and

Talal Rahwan. Explainable artiﬁcial intelligence for tabu-
lar data: A survey. IEEE access, 9:135392–135422, 2021.
[Santos et al., 2022] Alberto Santos, Ana R Colac¸o, An-

nelaura B Nielsen, Lili Niu, Maximilian Strauss, Philipp E
Geyer, Fabian Coscia, Nicolai J Wewer Albrechtsen, Filip
Mundt, Lars Juhl Jensen, et al.
A knowledge graph to
interpret clinical proteomics data. Nature biotechnology,
40(5):692–702, 2022.
[Sattarov et al., 2023] Timur Sattarov, Marco Schreyer, and

Damian Borth. Findiff: Diffusion models for ﬁnancial tab-
ular data generation. In Proceedings of the Fourth ACM
International Conference on AI in Finance, pages 64–72,
2023.
[Sauber-Cole and Khoshgoftaar, 2022] Rick
Sauber-Cole
and Taghi M Khoshgoftaar.
The use of generative ad-
versarial networks to alleviate class imbalance in tabular
data: a survey. Journal of Big Data, 9(1):98, 2022.

[Silva et al., 2020] Andrew Silva, Matthew Gombolay, Tay-

lor Killian, Ivan Jimenez, and Sung-Hyun Son. Optimiza-
tion methods for interpretable differentiable decision trees
applied to reinforcement learning. In International confer-
ence on artiﬁcial intelligence and statistics, pages 1855–
1865. PMLR, 2020.
[Somepalli et al., 2022] Gowthami
Somepalli,
Avi
Schwarzschild,
Micah
Goldblum,
C
Bayan
Bruss,
and Tom Goldstein. Saint: Improved neural networks for
tabular data via row attention and contrastive pre-training.
In NeurIPS 2022 First Table Representation Workshop,
2022.
[Spinelli et al., 2020] Indro Spinelli, Simone Scardapane,

and Aurelio Uncini.
Missing data imputation with
adversarially-trained graph convolutional networks. Neu-
ral Networks, 129:249–260, 2020.
[Tambwekar et al., 2023] Pradyumna Tambwekar, Andrew

Silva, Nakul Gopalan, and Matthew Gombolay. Natural
language speciﬁcation of reinforcement learning policies
through differentiable decision trees. IEEE Robotics and
Automation Letters, 2023.
[Telyatnikov and Scardapane, 2023] Lev
Telyatnikov
and
Simone Scardapane. Egg-gae: scalable graph neural net-
works for tabular data imputation. In International Confer-
ence on Artiﬁcial Intelligence and Statistics, pages 2661–
2676. PMLR, 2023.
[Ucar et al., 2021] Talip Ucar, Ehsan Hajiramezanali, and

Lindsay Edwards. Subtab: Subsetting features of tabular
data for self-supervised representation learning. Advances
in Neural Information Processing Systems, 34:18853–
18865, 2021.
[Wan et al., 2023] Junhong Wan, Yao Fu, Junlan Yu, Weihao

Jiang, Shiliang Pu, and Ruiheng Yang. Graphfade: Field-
aware decorrelation neural network for graphs with tabular
features. In Proceedings of the 32nd ACM International
Conference on Information and Knowledge Management,
pages 2502–2511, 2023.
[Wang and Sun, 2022] Zifeng
Wang
and
Jimeng
Sun.
Transtab:
Learning transferable tabular transformers
across tables. Advances in Neural Information Processing
Systems, 35:2902–2915, 2022.
[Wang et al., 2023] Zifeng Wang, Chufan Gao, Cao Xiao,

and Jimeng Sun. Anypredict: Foundation model for tabu-
lar prediction. arXiv preprint arXiv:2305.12081, 2023.
[Wang et al., 2024a] Wei-Yao Wang, Wei-Wei Du, Derek

Xu, Wei Wang, and Wen-Chih Peng. A survey on self-
supervised learning for non-sequential tabular data. arXiv
preprint arXiv:2402.01204, 2024.
[Wang et al., 2024b] Zilong Wang, Hao Zhang, Chun-Liang

Li, Julian Martin Eisenschlos, Vincent Perot, Zifeng
Wang, Lesly Miculicich, Yasuhisa Fujii, Jingbo Shang,
Chen-Yu Lee, et al.
Chain-of-table: Evolving tables
in the reasoning chain for table understanding.
In The
Twelfth International Conference on Learning Represen-
tations, 2024.

13
```

## PDF Page 014

```text
[Wijmans and Baker, 1995] Johannes
G
Wijmans
and
Richard W Baker. The solution-diffusion model: a review.
Journal of membrane science, 107(1-2):1–21, 1995.

[Yan et al., 2023] Jiahuan Yan, Jintai Chen, Yixuan Wu,

Danny Z Chen, and Jian Wu. T2g-former: organizing tab-
ular features into relation graphs promotes heterogeneous
feature interaction. In Proceedings of the AAAI Conference
on Artiﬁcial Intelligence, volume 37, pages 10720–10728,
2023.

[Yang et al., 2022] Chengrun Yang, Gabriel Bender, Hanx-

iao Liu, Pieter-Jan Kindermans, Madeleine Udell, Yifeng
Lu, Quoc V Le, and Da Huang.
Tabnas:
Rejec-
tion sampling for neural architecture search on tabular
datasets. Advances in Neural Information Processing Sys-
tems, 35:11906–11917, 2022.

[Yang et al., 2023] Yazheng Yang, Yuqi Wang, Guang Liu,

Ledell Wu, and Qi Liu. Unitabe: Pretraining a uniﬁed tab-
ular encoder for heterogeneoustabular data. arXiv preprint
arXiv:2307.09249, 2023.

[Yoon et al., 2020] Jinsung Yoon, Yao Zhang, James Jordon,

and Mihaela van der Schaar. Vime: Extending the suc-
cess of self-and semi-supervised learning to tabular do-
main. Advances in Neural Information Processing Sys-
tems, 33:11033–11043, 2020.

[Zhang et al., 2023] Hengrui Zhang, Jiani Zhang, Balasubra-

maniam Srinivasan, Zhengyuan Shen, Xiao Qin, Christos
Faloutsos, Huzefa Rangwala, and George Karypis. Mixed-
type tabular data synthesis with score-based diffusion in
latent space. arXiv preprint arXiv:2310.09656, 2023.

[Zhang et al., 2024] Jinghan Zhang, Xiting Wang, Weijiey-

ing Ren, Lu Jiang, Dongjie Wang, and Kunpeng Liu. Ratt:
Athought structure for coherent and correct llmreasoning.
arXiv preprint arXiv:2406.02746, 2024.

[Zhao et al., 2021] Zilong Zhao,
Aditya Kunar,
Robert
Birke, and Lydia Y Chen. Ctab-gan: Effective table data
synthesizing. In Asian Conference on Machine Learning,
pages 97–112. PMLR, 2021.

[Zhao et al., 2022a] Tianxiang Zhao, Enyan Dai, Kai Shu,

and Suhang Wang. Towards fair classiﬁers without sen-
sitive attributes: Exploring biases in related features. In
Proceedings of the Fifteenth ACM International Confer-
ence on Web Search and Data Mining, pages 1433–1442,
2022.

[Zhao et al., 2022b] Tianxiang Zhao, Xiang Zhang, and

Suhang Wang. Exploring edge disentanglement for node
classiﬁcation. In Proceedings of the ACM Web Conference
2022, pages 1028–1036, 2022.

[Zhao et al., 2023] Tianxiang Zhao, Wenchao Yu, Suhang

Wang, Lu Wang, Xiang Zhang, Yuncong Chen, Yanchi
Liu, Wei Cheng, and Haifeng Chen.
Skill disentangle-
ment for imitation learning from suboptimal demonstra-
tions.
In Proceedings of the 29th ACM SIGKDD Con-
ference on Knowledge Discovery and Data Mining, pages
3513–3524, 2023.

[Zhao et al., 2024] Tianxiang Zhao, Wenchao Yu, Suhang

Wang, Lu Wang, Xiang Zhang, Yuncong Chen, Yanchi
Liu, Wei Cheng, and Haifeng Chen. Interpretable imita-
tion learning with dynamic causal relations. In Proceed-
ings of the 17th ACM International Conference on Web
Search and Data Mining, pages 967–975, 2024.
[Zhou et al., 2022] Kaixiong Zhou, Zirui Liu, Rui Chen,

Li Li, S Choi, and Xia Hu. Table2graph: Transforming
tabular data to uniﬁed weighted graph. In Proceedings of
the Thirty-First International Joint Conference on Artiﬁ-
cial Intelligence, IJCAI, pages 2420–2426, 2022.
[Zhu et al., 2020] Jiong Zhu, Yujun Yan, Lingxiao Zhao,

Mark Heimann, Leman Akoglu, and Danai Koutra. Be-
yond homophily in graph neural networks: Current limita-
tions and effective designs. Advances in neural informa-
tion processing systems, 33:7793–7804, 2020.
[Zhu et al., 2023] Bingzhao Zhu, Xingjian Shi, Nick Erick-

son, Mu Li, George Karypis, and Mahsa Shoaran. Xtab:
Cross-table pretraining for tabular transformers.
arXiv
preprint arXiv:2305.06090, 2023.

14
```
