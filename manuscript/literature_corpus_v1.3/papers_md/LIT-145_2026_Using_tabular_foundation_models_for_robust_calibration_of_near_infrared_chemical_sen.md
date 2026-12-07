---
paper_id: "LIT-145"
original_filename: "2026 Using tabular foundation models for robust calibration of near-infrared chemical sensing data.pdf"
original_relative_path: "papers/2026 Using tabular foundation models for robust calibration of near-infrared chemical sensing data.pdf"
original_pdf_sha256: "83a85fcbc6916d359ef2df7a096da53bd18dcb348bd520caece535ae4d20e6b1"
title: "Using tabular foundation models for robust calibration of near-infrared chemical sensing data"
authors: "Reiter, Robin and Cornet, Denis and Michel, Fabien and Rouan, Lauriane and Beurier, Gregory"
year: 2026
journal_or_conference: "Analytica Chimica Acta"
doi: "10.1016/j.aca.2026.346549"
pdf_page_count: 18
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Analytica Chimica Acta 1431 (2027) 346549 

Contents lists available at ScienceDirect

Analytica Chimica Acta

journal homepage: www.elsevier.com/locate/aca
 

 

Using tabular foundation models for robust calibration of near-infrared 
chemical sensing data

Robin Reiter a,b,∗, Denis Cornet a,b
, Fabien Michel c
, Lauriane Rouan a,b
, Gregory Beurier a,b

a CIRAD, UMR AGAP Institut, F-34398, Montpellier, France
b UMR AGAP Institut, Université de Montpellier, CIRAD, INRAE, Institut Agro, Montpellier, France
c LIRMM, Université de Montpellier, CNRS, Montpellier, France

G R A P H I C A L  A B S T R A C T

H I G H L I G H T S

• TabPFN benchmarked against PLS, Ridge, XGBoost and CatBoost on 66 NIR datasets.
• Preprocessing-optimized TabPFN achieves the best mean rank in regression (1.76).
• Preprocessing is model-specific: cross-family transfer raises RMSEP by up to 26.9%.
• TabPFN intervals reach near-nominal coverage; preprocessing narrows them by ∼30%.
• TabPFN’s advantage narrows on outliers and extrapolation, where PLS stays safer.

A R T I C L E  I N F O

 
A B S T R A C T

Handling Editor:  A. Gowen

Background: Near-infrared (NIR) spectroscopy is a rapid, non-destructive technique whose quantitative use 
depends on calibration models fitted to small sets of high-dimensional, collinear spectra, and on preprocessing 
that corrects scattering, path-length and baseline effects. Tabular foundation models such as TabPFN offer 
a different route: a network pretrained once on synthetic datasets predicts in context, without per-dataset 
parameter estimation, and returns a predictive distribution per sample. Whether this transfers to NIR spectra, 
and when it should be preferred to chemometric practice, had not been assessed systematically.
Results: Under one leakage-free protocol applied to 66 datasets (54 regression, 12 classification) from 32 
measurement campaigns, TabPFN, with and without preprocessing optimization, was compared with PLS/PLS-
DA, Ridge, XGBoost and CatBoost. In regression, preprocessing-optimized TabPFN achieved the best average 
rank (1.76 of six models) and significantly outperformed all competitors in paired comparisons across databases 
(median RMSEP reductions of 13%–16%). Optimal preprocessing proved model-specific: using the pipeline 
selected for another model family raised RMSEP by up to 26.9%. TabPFN’s prediction intervals reached near-
nominal coverage, and preprocessing narrowed them by about 30%, correcting their under-confidence on raw 

Dataset link: https://github.com/GBeurier/nirs
4all, https://github.com/rreiter37/tabpfn-nirs-
benchmark

Keywords:
Near-infrared spectroscopy
Multivariate calibration
Tabular foundation model
In-context learning
Preprocessing selection
Predictive uncertainty

∗Corresponding author.

E-mail address: robin.reiter@cirad.fr (R. Reiter).

https://doi.org/10.1016/j.aca.2026.346549
Received 18 September 2026; Received in revised form 30 October 2026; Accepted 12 November 2026

Available online 20 November 2026 
0003-2670/© 2026 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 
```

## PDF Page 002

```text
R. Reiter et al.

 

Analytica Chimica Acta 1431 (2027) 346549 

spectra without increasing the coverage error. Its advantage narrowed on spectral outliers and reversed on 
extrapolated samples. Exploratory classification results showed no significant difference between models.
Significance: Tabular foundation models strengthen NIR calibration and make per-sample uncertainty routine, 
but they enlarge the chemometric toolbox rather than replace it: preprocessing must be re-selected per model 
family, not carried over from PLS practice, and linear models remain safer outside the calibration domain.

1. Introduction

Near-infrared spectroscopy (NIRS) is widely used as a rapid and 
non-destructive analytical technique for the characterization of com-
plex samples across domains [1] such as agri-food analysis [2,3], phar-
maceutical manufacturing [4], and environmental monitoring [5]. In 
these applications, the central objective is to convert spectral measure-
ments into reliable predictions of chemical composition, physical prop-
erties, or class membership through appropriate calibration models.

Indeed, NIRS data present several statistical challenges. Spectra are 
typically high-dimensional, strongly collinear, and often available only 
for relatively small sample sizes. In addition, the measured signal is 
affected by multiple physical perturbations such as scattering, path-
length variability, and instrumental drift. As a consequence, both the 
choice of the calibration model and the preprocessing of the spectra are 
critical in spectroscopic analysis [6]. Typical corrections include stan-
dard normal variate (SNV) [7] and extended multiplicative signal cor-
rection (EMSC) [8] for scatter effects, and Savitzky–Golay (SG) filters 
[9], which smooth high-frequency noise and, through their derivatives, 
suppress baseline offsets and drift.

Historically, NIRS calibration has relied on chemometric models 
such as Partial Least Squares (PLS) [10,11] and its variants, which re-
main the reference of the field due to their robustness, interpretability, 
and ability to handle collinearity through latent variable projections. 
Closely related, regularized linear models such as Ridge regression 
[12] provide a simple yet strong baseline: rather than projecting the 
spectra onto a low-dimensional subspace, they shrink the regression 
coefficients, which stabilizes estimation when the number of spectral 
variables 𝑝 (wavelengths) exceeds, often by far, the number of calibra-
tion samples 𝑛 (𝑝≫𝑛), a situation common in spectroscopic calibration. 
More recently, machine learning approaches have been introduced to 
capture complex relationships between spectra and target variables 
[1,13,14]. Hybrid approaches have also been designed specifically for 
low-data NIR calibration, combining the stability of latent-variable 
projections with fast nonlinear learners; PLSELM, for instance, maps 
PLS scores to the response with an ensemble of regularized extreme 
learning machines [15].

Beyond methods developed specifically for spectroscopic calibra-
tion, general-purpose machine learning approaches offer alternative 
modeling strategies. In particular, NIR spectra can be represented as
tabular data: a table with samples as rows and wavelengths as features, 
in which predicting the target column (reference values or class labels) 
from the features constitutes a tabular problem. Outside spectroscopy, 
the modeling of tabular data has been dominated over the past decade 
by gradient-boosted decision trees (GBDT), of which XGBoost [16] and 
CatBoost [17] are the most widely deployed implementations. Repeated 
benchmarks have established that, once tuned, these ensembles match 
or exceed neural architectures on the large majority of tabular prob-
lems, at a fraction of the computational cost [18]. Their inductive bias, 
however, is designed for a particular kind of table: axis-aligned splits 
on individual, unordered, heterogeneous columns. NIR spectra depart 
from this assumption. The information they carry is distributed over 
many adjacent and largely redundant wavelengths, so that the relevant 
signal resides in linear combinations of variables rather than in any 
single one—the very structure that latent-variable projections such as 
PLS were designed to exploit, and one that a sequence of univari-
ate thresholds can only recover indirectly. Deep learning models, in 
particular one-dimensional convolutional neural networks, have also 

been explored to exploit the ordered structure of spectra, although they 
typically require careful architecture tuning and larger sample sizes 
than are commonly available in usual calibration studies [19–21].

Despite these advances, a trade-off remains: classical chemometric 
models are simple, well established, and well suited to highly collinear, 
small-sample settings, but can be limited when the spectra–target rela-
tionship departs from linearity [22]; general-purpose machine learning 
methods capture more complex nonlinear patterns, but require exten-
sive per-dataset tuning and rely on inductive biases that were not 
designed for ordered, strongly collinear signals [18,21].

A promising direction is offered by Prior-Data Fitted Networks 
(PFNs), a class of models that have first been introduced by Müller et al. 
in 2021 [23]. Their concept relies on pretraining a large transformer, 
i.e. a neural-network architecture based on self-attention mechanisms 
for modeling dependencies between input elements [24], across mul-
tiple synthetic datasets to solve classification or regression problems 
in many contexts. Consequently, unlike classical machine learning ap-
proaches, PFNs are trained once, in advance, and do not need any 
parameter optimization when given an unseen dataset. Predictions are 
performed in a single forward-pass through the pretrained network. 
More precisely, both features and targets of the new dataset are taken 
as input of the pretrained model. The test targets are masked to avoid 
data leakage (see sections S1 and S2 in Supplementary Material for a 
didactic introduction to PFNs and their theoretical framework). PFNs 
quickly showed satisfactory predictive performances for regression and 
classification tasks, along with major gains in computation time in a 
wide range of applications.

Among PFNs, TabPFN [25,26] is a tabular foundation model [27]: 
like foundation models in other fields, which are pretrained once on 
broad data and then applied to many downstream tasks without being 
retrained for each of them [28], it relies on knowledge acquired during 
pretraining to address new datasets without updating its parameters. 
Pretrained on approximately 100 million synthetic datasets generated 
from structural causal models, TabPFN is designed to handle common 
challenges of real-world tabular data, including uninformative features, 
categorical variables, outliers, and missing values. The TabPFN-2.5 
version [27] used in this study has demonstrated competitive predic-
tive performance against tuned gradient-boosted ensembles and other 
advanced tabular methods [29], particularly on small- to medium-sized 
datasets, with up to 50,000 samples and 2000 features.

These properties set such models apart from those usually chosen 
for NIRS calibration. Conventional calibration estimates a new set of 
parameters on every dataset—the weight and loading vectors of a 
PLS model, the coefficient vector of a Ridge regression, or the split 
thresholds and leaf values of a boosted ensemble—and returns a single 
point estimate. A pretrained PFN estimates none of them. Its weights 
are learned once, during pretraining on synthetic data, and remain 
frozen thereafter; the calibration set is supplied as context in a single 
forward pass rather than serving as a target for parameter estima-
tion. Per-dataset parameter estimation disappears, and the network 
returns a full predictive distribution for every sample instead of a 
point estimate. In what follows, this mode of operation is referred to 
as pretrained, in-context calibration. It removes per-dataset parameter 
estimation, not per-dataset optimization: preprocessing is still selected 
by cross-validation. It also moves part of the cost to prediction, since 
the calibration set must be passed through the network with every new 
batch of spectra, which makes inference slower than for fitted models 
(Section 3.1.5).

Beyond these practical considerations, it remains unclear whether 
the statistical priors learned by TabPFN, drawn from structural causal 

2 
```

## PDF Page 003

```text
R. Reiter et al.

models over unordered variables, transfer effectively to NIR spectra. 
Given the structural differences between NIR spectra and conventional 
tabular data discussed above, its ability to exploit spectral informa-
tion, and the conditions under which it may outperform established 
chemometric methods, remain to be established. Previous works using 
PFNs with data of similar structure though highlight the high-quality 
predictions yielded by these models, notably TabPFN on mass spec-
troscopy analysis of volatile organic compounds dealing with high 
dimensionality, noise and small sample sizes [30]; as well as TabPFN 
on Fourier-transform infrared spectroscopy with attenuated total re-
flectance (ATR-FTIR) [31]. These studies each address a single appli-
cation; to our knowledge, no evaluation of a tabular foundation model 
across many NIR databases, under a common protocol with established 
chemometric methods, has been reported.

To address this gap, the present study evaluates TabPFN along-
side established chemometric and machine-learning methods through 
a common benchmarking protocol covering both regression and clas-
sification tasks. The benchmark is deliberately large and heteroge-
neous in sample size, dimensionality, and application domain, and all 
preprocessing and hyperparameter choices are made jointly by cross-
validation on the calibration data, while the test set is kept strictly 
separated.

The study makes three contributions, all concerning calibration 
methodology, each with a practical implication. First, it places the 
main modeling strategies of NIR calibration—latent-variable and regu-
larized linear models (PLS, PLS-DA, Ridge), gradient-boosted ensembles 
(XGBoost, CatBoost), and the foundation model—under a common 
protocol across 66 datasets drawn from 32 independent measurement 
campaigns, ensuring no data leakage and computing statistics at the 
level of measurement campaigns. This approach is a prerequisite for 
a controlled comparison of realistic calibration workflows. Indeed, 
metrics published for a given analyte are rarely commensurable across 
studies, because calibration–test partitions, outlier handling and the 
stage at which preprocessing is chosen differ between reports and are 
frequently left undocumented. Second, it shows that the optimal pre-
processing pipeline is a property of the calibration model as much as of 
the spectra, and quantifies the error incurred when a pipeline is trans-
ferred across model families; the pattern admits a plausible, though 
hypothetical, physical reading in terms of additive and multiplicative 
perturbations of the spectral signal, and implies that preprocessing 
recommendations accumulated in the chemometric literature, almost 
all optimized for PLS, should be re-selected rather than carried over 
to a foundation model. Third, it characterizes the properties on which 
routine deployment actually depends: the reliability and sharpness of 
the predictive distribution returned for every sample, which makes 
per-sample uncertainty available without additional computation, the 
behavior on spectrally atypical samples and on target values outside 
the calibration range, which indicates where linear models remain 
the safer choice, and the computational cost of the whole calibration 
workflow. Together, these elements delimit the conditions under which 
pretrained, in-context calibration is, and is not, a sound choice for 
quantitative NIR analysis; classification is examined as an exploratory 
complement.

2. Materials and methods

2.1. Datasets

The benchmark was designed to cover a broad range of NIRS predic-
tion problems representative of current applied chemometric practice. 
To this end, a multi-dataset collection was assembled, spanning hetero-
geneous analytical contexts, sample types, target variables, and number 
of features [32–76]. Fig. 1 illustrates this diversity in terms of shape 
and scope. The objective was not to focus on a specific application 
domain, but rather to evaluate model behavior across a diversified set 
of realistic NIRS calibration tasks. The benchmark includes quantitative 

Analytica Chimica Acta 1431 (2027) 346549 

prediction of chemical or physicochemical properties such as moisture, 
protein, starch, amylose, oil, carotenoids, dry matter, or related quality 
traits, as well as classification tasks associated with sample identity, 
origin, or condition. Three of the 12 classification datasets are based 
on Fourier-transform mid-infrared (MIR-FTIR), rather than NIR, spec-
troscopy. They were retained because they comprise a relatively small 
number of samples described by highly collinear, continuous spectral 
variables and therefore present a statistical structure similar to that of 
the NIR classification datasets. Their inclusion broadens the spectral 
domain covered by the benchmark and partially mitigates the limited 
number of available classification datasets.

Two levels of organization are distinguished throughout this paper 
and used consistently in all analyses. A database designates a single col-
lection of spectra—one set of samples measured in the same acquisition 
campaign—together with all the analytes measured for these samples. 
A dataset designates a single calibration task derived from a database, 
that is, one pair (spectral matrix 𝑋, single target variable 𝑦). A database 
documented with several reference variables therefore yields several 
datasets that share exactly the same spectra but differ in the predicted 
analyte.

The benchmark comprises 66 datasets derived from 32 databases: 
54 regression datasets from 23 databases, and 12 classification datasets 
from 9 databases. The database of origin of every dataset is reported in 
the Supplementary Material (Tables S5 and S6). Besides, all datasets 
used in this study are included and accessible in the nirs4all-
datasets framework [77].

The benchmark is intentionally heterogeneous with respect to sam-
ple size and dimensionality, which is particularly important in NIRS. 
Across the full benchmark, dataset size ranges from 40 to 8731 sam-
ples, and the number of spectral variables ranges from 125 to 4200, 
reflecting the diversity of NIRS settings encountered in practice. The 
datasets also cover a wide variety of response scales, levels of between-
sample variability, and calibration/test configurations. Such diversity 
is essential for a representative benchmark, since the relative strengths 
of chemometric, machine-learning, and foundation-model approaches 
may vary substantially across dataset regimes. Comparing models 
across many independent problems, as recommended for multi-dataset 
comparisons of learning algorithms [78], also allows conclusions that 
a comparison restricted to a single application could not support. To 
account for this heterogeneity, prediction errors are expressed on a 
common dimensionless scale (iRMSEP; Section 2.5), and statistical 
comparisons are performed at the level of independent measurement 
campaigns (Section 2.8).

Whenever available, the train/test split protocol originally associ-
ated with each dataset was preserved, in order to remain consistent 
with established evaluation practice. Otherwise, deterministic external 
splits were constructed using a Sample set Partitioning based on joint 
X-Y distances (SPXY) [79], or its stratified variant for classification. 
This design ensures that model comparison is performed under realistic 
validation settings while keeping the final test set strictly excluded from 
model and preprocessing selection.

No explicit removal of outliers was performed during dataset con-
struction or model evaluation. All samples were kept in their original 
form in both calibration and test sets. Spectral outliers were instead 
identified a posteriori on the test sets only, and their impact on model 
performance was examined through a dedicated robustness analysis 
(see Section 2.6).

A complete dataset-by-dataset description of the benchmark is pro-
vided in the Supplementary Material (Tables S5 and S6).

2.2. Compared models

All experiments involving TabPFN were conducted using TabPFN-
2.5 [27], the version of the model released in November 2025 by Prior 
Labs. More specifically, the default checkpoint was used in all runs, 

3 
```

## PDF Page 004

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 1. Scatter plot representing the diversity of datasets in sample sizes and number of variables. Pie chart showing the diversity of application domains related 
to the benchmark.

which corresponds to the real-data fine-tuned variant of TabPFN-2.5 
(internally referred to as v2.5-real in the tabpfn Python package).

The comparison is organized around the modeling strategies ac-
tually available for NIR calibration rather than around any single 
model. The set therefore covers (i) the latent-variable chemometric 
approach that constitutes the reference practice of the field, (ii) reg-
ularized linear modeling, which addresses the 𝑝≫𝑛 usual case of 
spectroscopic calibration by a different route, and (iii) gradient-boosted 
decision trees, the family that has dominated tabular prediction over 
the past decade and against which tabular foundation models are 
conventionally assessed.

For regression tasks, four representative predictors were therefore 
considered: Partial Least Squares (PLS) [10,11], Ridge regression [12], 
XGBoost [16], and CatBoost [17]. PLS was included as the standard 
chemometric reference. Calibration errors published for a given analyte 
are rarely commensurable across studies as mentioned above. A PLS 
model re-optimized here under the same partitions, the same two-
stage preprocessing selection and the same evaluation as every other 
model provides instead a controlled and fully reproducible stand-in for 
established chemometric practice, and serves as the reference in all 
relative comparisons (Section 2.5).

For classification tasks, the baseline was adapted to include PLS-
DA [80], the variant of PLS specifically designed for classification, 
together with XGBoost and CatBoost in their discriminant form. This 
choice preserves the same logic as in regression while focusing on 
methods commonly used or readily adaptable to discriminant problems 
in spectroscopy.

Two gradient-boosting implementations were retained rather than 
one, because they instantiate the same principle through appreciably 
different mechanisms: XGBoost grows depth-wise trees under a regular-
ized greedy split-finding objective, whereas CatBoost relies on oblivious 
(symmetric) trees and ordered boosting, and is explicitly engineered to 
perform well without tuning. These models thus proceed through se-
quences of axis-aligned thresholds on individual wavelengths, whereas 
TabPFN processes the entire feature vector jointly within a single 
forward pass. Whether this distinction translates into measurable dif-
ferences on the strongly collinear, ordered variables that constitute a 
NIR spectrum is one of the questions the protocol is designed to answer.

The models of the benchmark will be named following the conven-
tion Model-pp-hpo, where pp refers to the search of the optimal 
preprocessing (see Section 2.3), and hpo refers to the search of optimal 
hyperparameters (see Section 2.4). For instance, PLS-pp-hpo stands 
for the PLS model associated to the optimal preprocessing and the opti-
mal number of components; TabPFN-pp stands for TabPFN associated 
to the optimal preprocessing and fixed hyperparameters. TabPFN-Raw
is also used in the study to identify TabPFN without any preprocessing 
step and fixed hyperparameters.

2.3. Preprocessing search space

Preprocessing is a central component of NIRS modeling, as raw 
spectra are affected by physical perturbations such as light scattering, 
baseline drift, and instrumental noise. The search space includes rep-
resentative transformations from the main chemometric families [6]: 
baseline correction with Asymmetric Least Squares (ASLS) [81]; scatter 
correction with Standard Normal Variate (SNV) [7] and Extended 
Multiplicative Signal Correction (EMSC) [8]; and noise reduction and 
derivative-based feature enhancement with Savitzky–Golay (SG) filters 
[9], in several configurations of window size, polynomial order, and 
derivative order (with an additional Gaussian smoothing option for 
linear models). For all transformations involving fitted parameters, in-
cluding PCA [82], Orthogonal Signal Correction (OSC) [83], EMSC and 
scaling, fitting was performed only on the corresponding calibration 
subset within each cross-validation fold.

In addition to these conventional techniques, global transforma-
tions aimed at improving signal representation were considered: area 
normalization (dividing each spectrum by the sum of its absolute 
absorbance values), OSC, and the Haar wavelet transform [84], which 
re-expresses each spectrum in a multiresolution basis of local averages 
and differences.

Finally, dimensionality reduction and feature scaling are incorpo-
rated depending on the model. For TabPFN (in this case TabPFN-
pp), XGBoost and CatBoost, an optional PCA step is applied, retain-
ing 25% of the original features. Because NIRS spectra are strongly 
collinear, variance-based PCA thresholds often retain very few com-
ponents and may discard low-variance but chemically informative di-
rections. To provide a controlled redundancy-reduction option across 
many datasets, a fixed feature-retention ratio was preferred. The widest 
spectra of the benchmark (4200 variables) remain within the fea-
ture range recommended for TabPFN-2.5 (at most 1050 components). 
Retaining 10% or 50% of the features instead leaves the test RM-
SEP of TabPFN-pp unchanged, whereas imposing a 99% explained-
variance threshold degrades it (sensitivity analysis in Supplementary 
Section S12). For linear models, two additional feature scaling methods 
(StandardScaler – for each spectrum, subtracts the mean and divides 
by the standard deviation of calibration spectra; and MinMaxScaler – 
scaling each feature individually between 0 and 1) are also considered.

Overall, this preprocessing space covers the main families used in 
NIRS while remaining computationally tractable, enabling a controlled 
comparison across models and datasets.

4 
```

## PDF Page 005

```text
R. Reiter et al.

2.3.1. Design of preprocessing search spaces
Rather than exploring all preprocessing combinations exhaustively, 
a two-stage hierarchical search was adopted, reflecting the structure 
of NIRS signal processing [6]. The first stage targets physical perturba-
tions (baseline drift, scattering, instrumental noise) through a Cartesian 
product of baseline–derivative and scatter-correction methods, eval-
uated by cross-validation per model and dataset, from which only 
the top three pipelines are retained. The second stage applies further 
statistically motivated transformations (dimensionality reduction, nor-
malization, feature scaling) to this reduced candidate set, which sharply 
limits computational cost.

This hierarchical design provides three key advantages: (i) it reflects 
the physical interpretation of preprocessing in spectroscopy, (ii) it 
avoids exploring redundant or poorly interpretable pipelines, and (iii) 
it ensures tractability in a large-scale multi-dataset benchmark.

In addition, slightly larger search spaces are allocated to linear 
models (PLS and Ridge), reflecting practical chemometric usage rather 
than an attempt to maximize every model equally: linear models are 
highly sensitive to preprocessing and latent-variable or regularization 
choices, whereas TabPFN and CatBoost are commonly used with robust 
default settings, and the budget granted to XGBoost is directed toward 
its hyperparameter search instead (Section 2.4).

The resulting preprocessing search spaces, together with the as-
sociated hyperparameter optimization strategies, are summarized in
Table 1.

2.4. Hyperparameter and preprocessing optimization

For each dataset, the samples were split into a calibration set and 
an independent test set that was kept strictly untouched throughout 
model and preprocessing selection. All selection was performed on the 
calibration set with a three-fold SPXY cross-validation [79], used jointly 
for preprocessing and hyperparameter optimization; candidate models 
were therefore complete pipelines combining preprocessing steps and 
hyperparameters.

For every preprocessing configuration of the predefined search 
space, all candidate hyperparameter configurations were scored by 
mean cross-validation performance and the best one was retained. The 
final pipeline for each dataset was the preprocessing–hyperparameter 
combination with the highest mean cross-validation score; it was then 
refit on the full calibration set and evaluated once on the independent 
test set. Model selection thus relies exclusively on calibration data, 
preserving a strict separation from the final external evaluation. Each 
method was tuned according to procedures consistent with its practical 
use, keeping the overall benchmark computationally tractable.

For PLS-pp-hpo, the number of latent components was optimized 
within the range {1, … , 30}. For each candidate preprocessing pipeline, 
all candidate values were evaluated under the predefined validation 
scheme, and the number of latent components minimizing the mean 
validation RMSE was retained. This is a standard approach to tune a 
PLS regressor in NIRS chemometrics.

For Ridge-pp-hpo and XGBoost-pp-hpo, hyperparameters 
were optimized with Optuna [85] using a Tree-structured Parzen 
Estimator (TPE) sampler [86] (30 trials per preprocessing pipeline), a 
sequential model-based method that is more sample-efficient than grid 
search on continuous or high-dimensional spaces.

For TabPFN-pp and CatBoost-pp, no hyperparameter optimiza-
tion was performed beyond the predefined ensemble settings used 
during selection and final refitting: both are known to perform strongly 
with near-default settings—CatBoost in particular is built around or-
dered boosting and symmetric trees precisely so as to limit the need for 
tuning—and fixing them keeps the already large preprocessing search 
tractable. XGBoost, by contrast, is well documented to require hyperpa-
rameter tuning to reach its full potential, and was therefore optimized 
as described above, so that the boosting family is not represented solely 
by an untuned configuration. This allocation is supported a posteriori 

Analytica Chimica Acta 1431 (2027) 346549 

by a dedicated comparison reported in the Supplementary Material 
(Section S3), which measures how a hyperparameter search enhances 
each of the three tabular models.

For TabPFN-pp, an additional computational compromise was made 
during preprocessing selection: candidate pipelines were scored with 
a single ensemble member (n_estimators = 1) to keep the 90 
forward passes per dataset tractable, whereas final predictions used 
16 members, as for TabPFN-Raw (Table 1). To assess the influence of 
this difference, the selection was repeated with 16 members (Supple-
mentary Section S11): the selected pipeline changed on 37 of the 54 
datasets, but neither the test error nor the model ranking did.

The benchmark should therefore be interpreted as a comparison of 
realistic calibration workflows rather than as an exhaustive search for 
the best possible configuration of each model family.

A compact summary of these model-specific optimization rules, 
together with the preprocessing search spaces, is provided in Table 1.

2.5. Evaluation metrics

All metrics defined in this section are computed at the dataset level, 
i.e. separately for each (spectra, target variable) pair; their aggregation 
at the database level is described in Section 2.8.

The predictive performance of the models was assessed at two com-
plementary stages: during cross-validation on the calibration set, where 
candidate preprocessing pipelines and model configurations were com-
pared, and on the independent test set, where the final selected model 
was evaluated.

For regression tasks, prediction quality was primarily measured 
using the root mean squared error (RMSE), defined as 

√
√
√
√1

𝑁
∑

RMSE(𝑦,̂ 𝑦) =

(𝑦𝑘−̂ 𝑦𝑘)2,
(1)

𝑁

𝑘=1

where 𝑁 is the number of predicted samples, 𝑦∈R𝑁 is the vector of 
observed analytes, and ̂𝑦 is the corresponding vector of predictions.

For classification tasks, predictive performance was assessed using 
balanced accuracy (bACC), which is particularly appropriate in the 
presence of class imbalance. In the general multiclass setting, balanced 
accuracy is defined as the average recall across classes: 

𝐶
∑

∑

𝟏(̂𝑦𝑖= 𝑦𝑖

) ,
(2)

bACC = 1

1
𝑁𝑐

𝐶

𝑐=1

𝑖∈𝑐

where 𝐶 is the number of classes, 𝑐 denotes the set of samples 
belonging to class 𝑐, 𝑁𝑐= |𝑐|, and 𝟏(⋅) is the indicator function, 
equal to 1 when its argument is true (here, when sample 𝑖 is correctly 
classified) and to 0 otherwise.

To distinguish the different stages of the whole process, three fam-
ilies of metrics are reported. First, during cross-validation, the mean 
validation performance across folds was used as the model-selection 
criterion. For regression, this quantity is denoted RMSECV and is 
defined as 

𝐾
∑

(

)

RMSECV = 1

𝑦𝑘,̂ 𝑦𝑘

RMSE

,
(3)

𝐾

(𝑘)

𝑘=1

where 𝑘 is the 𝑘th validation fold and ̂𝑦𝑘

(𝑘) denotes the predictions ob-
tained from the model trained without fold 𝑘. The analogous quantity 
in classification is denoted bACC-CV.

Finally, after selecting the optimal preprocessing and hyperparam-
eter configuration, the model was retrained on the full calibration set 
and evaluated once on the independent test set. The resulting regression 
metric is denoted RMSEP: 

RMSEP = RMSE(𝑦test,̂ 𝑦test),
(4)

with bACCP denoting the balanced accuracy evaluated on the test set.

In addition to absolute predictive errors, a relative improvement 
metric was used in regression to quantify the benefit brought by 

5 
```

[EXTRACTION_LIMITATION: physical PDF page 005: 0 replacement/control and 8 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 005: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Table 1
Summary of preprocessing search spaces and hyperparameter optimization strategies for each model. Preprocessing spaces are expressed as Cartesian products 
of transformation sets, with Phase-2 applied only to the top-3 pipelines retained from Phase-1. None means no preprocessing is applied at that step. The total 
number of configurations is computed from the hierarchical two-phase search, multiplied by the number of hyperparameter configurations and the number of 
cross-validation folds.
 Model
Phase 1: signal correction
Phase 2: 
representation/scaling

Hyperparameter search
Final training setting
Total configurations 
per dataset

 

 TabPFN-Raw
None
None
None
Final evaluation of the 
whole dataset with
n_estimators = 16

 TabPFN-pp
{𝙽𝚘𝚗𝚎, 𝙰𝚂𝙻𝚂𝙱𝚊𝚜𝚎𝚕𝚒𝚗𝚎,
𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟷, 𝟸, 𝟷),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟸, 𝟷),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟸, 𝟷),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟹, 𝟸),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟹, 𝟸)} × {𝙽𝚘𝚗𝚎,
𝚂𝙽𝚅, 𝙴𝙼𝚂𝙲}

Top-3 Phase-1 × {𝙽𝚘𝚗𝚎,
𝙿𝙲𝙰0.25, 𝙾𝚂𝙲}

1
 

Fixed hyperparameter
n_estimators = 1

Final evaluation of the 
whole dataset and
n_estimators = 16

(21+3×3)×1×3 = 90 

 XGBoost-pp-hpo
Optuna-TPE (30 trials): 
learning rate, maximum 
depth, subsampling ratios 
and 𝐿2 regularization

Best selected configuration 
refit on the full calibration 
set

30 × 30 × 3 = 2700 

 CatBoost-pp
Fixed hyperparameter
n_estimators = 200

 PLS-pp-hpo
{𝙽𝚘𝚗𝚎, 𝙰𝚂𝙻𝚂𝙱𝚊𝚜𝚎𝚕𝚒𝚗𝚎, 𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟷, 𝟸, 𝟷),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟸, 𝟷), 𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟸, 𝟷),
𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟹, 𝟸), 𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟹, 𝟸),
𝙶𝚊𝚞𝚜𝚜𝚒𝚊𝚗} × {𝙽𝚘𝚗𝚎, 𝚂𝙽𝚅, 𝙴𝙼𝚂𝙲}

Top-3 Phase-1 × {𝙽𝚘𝚗𝚎,
𝙷𝚊𝚊𝚛, 𝙰𝚛𝚎𝚊𝙽𝚘𝚛𝚖, 𝙾𝚂𝙲}
× {𝙽𝚘𝚗𝚎, 𝚂𝚝𝚊𝚗𝚍𝚊𝚛𝚍𝚂𝚌𝚊𝚕𝚎𝚛,
𝙼𝚒𝚗𝙼𝚊𝚡𝚂𝚌𝚊𝚕𝚎𝚛}

Refit on full calibration set,
n_estimators = 500

30 × 1 × 3 = 90
 

n_components searched 
exhaustively in {1, … , 30}

Best n_components refit 
on the full calibration set

60 × 30 × 3 = 5400 

 Ridge-pp-hpo
Optuna-TPE (30 trials): 
regularization parameter 𝛼

preprocessing or by a given model with respect to a reference con-
figuration: the improvement ratio of RMSEP (iRMSEP), following the 
formulation of Wang et al. [87]. For classification, the equivalent 
definition for balanced accuracy is applied and explicitly named relative 
balanced-accuracy gain in the results.

For a reference model with prediction error RMSEPref and a com-
pared model with prediction error RMSEPcmp, iRMSEP is defined as 

iRMSEP = 100 × RMSEPref −RMSEPcmp

RMSEPref
.
(5)

A positive iRMSEP indicates that the compared model improves 
upon the reference, a negative value a degradation. PLS is taken as the 
reference because it is the standard of NIRS chemometrics. It provides 
a more rigorous metric than comparing heterogeneous scores obtained 
with different datasets. Indeed, the definition above prevents several 
target variables, measured in different units and over different ranges 
even in the same database, from skewing the results. The metric is 
dimensionless and invariant to the scale of the response.

2.6. Robustness to spectral outliers and extrapolation

2.6.1. Spectral-outlier evaluation
In addition to global predictive performance, model robustness to 
spectrally atypical samples was assessed. For each dataset, spectral 
outliers were identified only in the test set, without removing them 
from the calibration or evaluation procedure. More precisely, spectra 
were first transformed by SNV, then a PCA model was fitted on the 
calibration set only. The number of retained components was chosen 
as the smallest number explaining at least 95% of the calibration 
variance. Test spectra were projected into this PCA space and their 
Hotelling’s 𝑇2 statistic [88] was computed. Samples whose 𝑇2 exceeded 
the 95% threshold were considered spectral outliers. The proportion of 
spectral outliers per dataset is reported in the Supplementary Material 
(Table S5).

2.6.2. Extrapolation evaluation
To assess extrapolation ability, test samples whose target values 
fall outside the range observed in the calibration set were identified. 
Formally, letting [𝑦train

max ] denote the range of 𝑌train, the set of 
extrapolated test samples is

min , 𝑦train

extra = {𝑖∶𝑦test

}

min or 𝑦test

𝑖
< 𝑦train

𝑖
> 𝑦train

max

Best 𝛼 refit on the full 
calibration set

60 × 30 × 3 = 5400 

When extra ≠∅, RMSE and iRMSEP were computed on this subset. 
The number of extrapolated test samples per dataset is reported in the 
Supplementary Material (Table S5).

2.7. Predictive uncertainty evaluation

Beyond point-prediction accuracy, TabPFN returns a full predictive 
distribution for each test sample rather than a single value (Supplemen-
tary Material, Sections S1 and S2). This property is used to assess the 
predicted uncertainty, focusing on the comparison between TabPFN-
Raw and TabPFN-pp, which isolates the effect of preprocessing on the 
predictive distribution of the same pretrained model. Using the fixed 
configurations selected above, prediction intervals were derived from 
the quantiles of the native predictive distribution on the regression test 
sets and evaluated along two complementary axes: calibration, through 
the empirical coverage of central prediction intervals across nominal 
levels, summarized as reliability diagrams [89]; and sharpness, through 
the mean prediction-interval width normalized by the standard devi-
ation of the calibration targets. Both are combined in the continuous 
ranked probability score (CRPS), a proper scoring rule [90]. For a 
predictive distribution with cumulative distribution function 𝐹 and an 
observed value 𝑦, it is 

+∞

(𝐹(𝑧) −𝟏{𝑧≥𝑦})2 d𝑧,
(6)

CRPS(𝐹, 𝑦) = ∫

−∞

evaluated here on the quantile grid returned by the model and averaged 
over the test samples. Because it carries the unit of the response, it is 
divided, like the interval width, by the standard deviation 𝜎cal of the 
calibration targets: 

𝑛test
∑

nCRPS =
1
𝜎cal

⋅
1
𝑛test

CRPS(𝐹𝑖, 𝑦𝑖).
(7)

𝑖=1

This normalized CRPS is dimensionless and therefore comparable across 
datasets whose analytes differ in unit and in range. A sharper predictive 
distribution lowers its value only as long as it stays calibrated. TabPFN-
Raw and TabPFN-pp were compared per dataset with a Wilcoxon 
signed-rank test [91].

2.8. Statistical analysis of model performance

To assess whether the performance differences across the bench-
mark are statistically significant, a standard multi-dataset comparison 

6 
```

[EXTRACTION_LIMITATION: physical PDF page 006: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 006: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table S5 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Model | Phase 1: signal correction | Phase 2: | Hyperparameter search | Final training setting | Total configurations |
| --- | --- | --- | --- | --- | --- |
|  |  | representation/scaling |  |  | per dataset |
| TabPFN-Raw | None | None | None | Final evaluation of the<br>whole dataset with<br>n_estimators = 16 | 1 |
| TabPFN-pp | {𝙽𝚘𝚗𝚎, 𝙰𝚂𝙻𝚂𝙱𝚊𝚜𝚎𝚕𝚒𝚗𝚎,<br>𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟷, 𝟸, 𝟷),<br>𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟸, 𝟷), | Top-3 Phase-1 × {𝙽𝚘𝚗𝚎,<br>𝙿𝙲𝙰 , 𝙾𝚂𝙲}<br>0.25 | Fixed hyperparameter<br>n_estimators = 1 | Final evaluation of the<br>whole dataset and<br>n_estimators = 16 | (21+3×3)×1×3 = 90 |
| XGBoost-pp-hpo | 𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟸, 𝟷),<br>𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟹, 𝟸),<br>𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟹, 𝟸)} × {𝙽𝚘𝚗𝚎,<br>𝚂𝙽𝚅, 𝙴𝙼𝚂𝙲} |  | Optuna-TPE (30 trials):<br>learning rate, maximum<br>depth, subsampling ratios<br>and 𝐿 regularization<br>2 | Best selected configuration<br>refit on the full calibration<br>set | 30 × 30 × 3 = 2700 |
| CatBoost-pp |  |  | Fixed hyperparameter<br>n_estimators = 200 | Refit on full calibration set,<br>n_estimators = 500 | 30 × 1 × 3 = 90 |
| PLS-pp-hpo | {𝙽𝚘𝚗𝚎, 𝙰𝚂𝙻𝚂𝙱𝚊𝚜𝚎𝚕𝚒𝚗𝚎, 𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟷, 𝟸, 𝟷), | Top-3 Phase-1 × {𝙽𝚘𝚗𝚎, | n_components searched | Best n_components refit | 60 × 30 × 3 = 5400 |
|  | 𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟸, 𝟷), 𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟸, 𝟷), | 𝙷𝚊𝚊𝚛, 𝙰𝚛𝚎𝚊𝙽𝚘𝚛𝚖, 𝙾𝚂𝙲} | exhaustively in {1, … , 30} | on the full calibration set |  |
| Ridge-pp-hpo | 𝚂𝚊𝚟𝙶𝚘𝚕(𝟷𝟻, 𝟹, 𝟸), 𝚂𝚊𝚟𝙶𝚘𝚕(𝟸𝟷, 𝟹, 𝟸),<br>𝙶𝚊𝚞𝚜𝚜𝚒𝚊𝚗} × {𝙽𝚘𝚗𝚎, 𝚂𝙽𝚅, 𝙴𝙼𝚂𝙲} | × {𝙽𝚘𝚗𝚎, 𝚂𝚝𝚊𝚗𝚍𝚊𝚛𝚍𝚂𝚌𝚊𝚕𝚎𝚛,<br>𝙼𝚒𝚗𝙼𝚊𝚡𝚂𝚌𝚊𝚕𝚎𝚛} | Optuna-TPE (30 trials):<br>regularization parameter 𝛼 | Best 𝛼 refit on the full<br>calibration set | 60 × 30 × 3 = 5400 |

## PDF Page 007

```text
R. Reiter et al.

framework was used, combining a rank-based global test with post-hoc 
pairwise comparisons.

For the rank-based comparison, results were aggregated at the
database level, that is, across the datasets sharing the same spectra 
(Section 2.1), so that each database contributes a single rank vector 
to the global test. Let = {1, … , 𝐵} denote the set of databases 
(𝐵= 23 in regression and 𝐵= 9 in classification), and let 𝑏 denote 
the set of datasets derived from database 𝑏, with ∑

𝑏|𝑏| = 54 and 12 
respectively.

For a given model 𝑗, let 𝑠𝑖,𝑗 denote its predictive score on dataset 
𝑖, where lower values indicate better performance in regression (RM-
SEP) and higher values indicate better performance in classification 
(bACCP). Models are compared within a dataset before anything is 
aggregated: for each dataset 𝑖, the 𝑀 models are ranked on their scores, 
with rank 1 assigned to the best, and 𝜌𝑖,𝑗 denotes the resulting dataset-
level rank. For each database 𝑏, these ranks are then averaged over its 
datasets,

∑

𝜌𝑏,𝑗=
1
|𝑏|

𝜌𝑖,𝑗,

𝑖∈𝑏

and re-rank the models within the database according to ̄𝜌𝑏,𝑗, which 
yields the database-level rank 𝑟𝑏,𝑗. The average rank of model 𝑗 across 
the 𝐵 databases is finally

𝐵
∑

𝑅𝑗= 1

𝑟𝑏,𝑗.

𝐵

𝑏=1

This database-level aggregation prevents databases comprising
many datasets from dominating the rank-based comparison through 
their internal multiplicity alone: each database contributes a single rank 
vector to the global analysis.

To determine whether the observed rank differences are statistically 
significant, the Friedman test [92] was applied, a non-parametric alter-
native to repeated-measures ANOVA, whose null hypothesis is that all 
𝑀 models perform equivalently across databases. Rejecting it indicates 
that at least one model differs significantly from the others at the 
database level.

When the Friedman test was significant, a Nemenyi post-hoc test 
[93] was applied: two models are deemed significantly different when 
their average ranks differ by more than a critical distance derived from 
the Studentized range distribution (for 𝑀 models over 𝐵 databases). 
The results are summarized using critical difference diagrams, follow-
ing the procedure described in Demšar et al. [78].

However, the Nemenyi test compares all pairs simultaneously and 
is therefore conservative for comparisons targeted at a single model; 
moreover, the outcome of a mean-rank comparison between two mod-
els depends on the other models included in the pool [94]. The Ne-
menyi test was therefore complemented with a paired comparison of 
TabPFN-pp against each baseline 𝑗, based on prediction errors rather 
than on ranks. On each dataset 𝑖, the relative gain of TabPFN-pp is its 
iRMSEP (Section 2.5) with 𝑗 as reference,

𝑠𝑖,𝑗−𝑠𝑖,⋆

𝑔𝑖,𝑗= 100 ×

,

𝑠𝑖,𝑗

where ⋆ denotes TabPFN-pp. Being dimensionless, 𝑔𝑖,𝑗 is comparable 
across analytes measured in different units and over different ranges. 
As for the ranks, these gains are then averaged over the datasets of each 
database:

∑

𝐺𝑏,𝑗=
1
|𝑏|

𝑔𝑖,𝑗,

𝑖∈𝑏

For each baseline, a two-sided Wilcoxon signed-rank test [91] is applied 
to the 𝐵 values 𝐺𝑏,𝑗, under the null hypothesis that their distribution is 
symmetric about zero, and the five resulting 𝑝-values are adjusted with 
Holm’s step-down procedure [95].

As a sensitivity analysis, the Friedman, Nemenyi and Wilcoxon 
tests were repeated with individual datasets rather than databases 

Analytica Chimica Acta 1431 (2027) 346549 

as the unit of analysis (54 regression and 12 classification). Datasets 
derived from the same database share their spectra and are therefore 
not independent, so that treating them as separate observations yields 
overly small 𝑝-values. The database-level comparison was thus retained 
as the primary analysis, and both levels are reported in Supplementary 
Table S2.

2.9. Computing hardware and environment

All experiments were conducted on a workstation running Ubuntu 
Linux, equipped with an Intel Core i9-14900KF CPU (24 cores, 32 
threads), 192 GB of RAM, and an NVIDIA GeForce RTX 5080 GPU 
(16 GB VRAM, CUDA 12.9). The runs for TabPFN, CatBoost-pp and 
XGBoost-pp-hpo were launched with the GPU; PLS-pp-hpo and Ridge-
pp-hpo with the CPU. CPU computations were parallelized across up to 
18 threads during cross-validation.
The software environment was based on Python 3.12.3, with Py-
Torch 2.12.1 (CUDA 12.9), scikit-learn 1.6.1, tabpfn 6.0.6, xgboost
3.0.2, catboost 1.2.8, and Optuna 4.4.0 as the main libraries used 
for model development and optimization. All computations were per-
formed in a controlled environment with fixed random seeds and 
deterministic settings when supported by the underlying libraries.

The study was conducted within the nirs4all framework [96], 
an open-source Python package that provides unified tools for NIRS 
dataset management, preprocessing pipeline construction, model cali-
bration, cross-validation, and evaluation. Every compared model was 
executed through this framework, which calls the reference implemen-
tation of each method so that all pipelines share an identical data-
handling and evaluation path. Besides, all datasets used in this study 
are included and accessible in the nirs4all-datasets framework 
[77].

3. Results

3.1. Regression results

The analysis begins with the 54 regression datasets: predictive 
performance, the influence of preprocessing on TabPFN’s accuracy and 
predictive uncertainty, the model dependence of the selected prepro-
cessing, robustness to spectral outliers and extrapolation, and compu-
tational cost. Classification results are then presented as an exploratory 
complement. Complete dataset-level results for both tasks are provided 
in the Supplementary Material.

On the Quartz dataset, PLS-pp-hpo and Ridge-pp-hpo reach RMSEP =
3.4×10−9 (𝑅2 = 1.000000), so the target is an exact linear function of the 
spectra and the ratio becomes numerically meaningless for every other 
model (values of order −108%). That dataset is therefore excluded from 
the iRMSEP figures, which need a position on an axis — but not from 
the rank-based analyses, nor from the medians, quartiles and win rates 
reported in the text, and the exclusion is stated in each caption. No 
statistical result is affected by this display choice.

3.1.1. Predictive performance across datasets
Fig. 2 summarizes regression performance through two complemen-
tary views: dataset-level iRMSEP distributions relative to PLS-pp-hpo, 
and database-level average ranks derived from the critical-difference 
analysis. The Friedman test indicates a significant difference between 
models (𝑝= 1.6 × 10−5, 𝐶𝐷= 1.572), computed on the 23 databases 
(54 datasets) for which all six models return valid results. TabPFN-
pp achieves the best average rank (1.761), followed by Ridge-pp-hpo 
(3.130), TabPFN-Raw (3.674), XGBoost-pp-hpo (4.043), CatBoost-pp 
(4.087), and PLS-pp-hpo (4.304).

At the dataset level, TabPFN-pp shows a predominance of posi-
tive iRMSEP values, while Ridge-pp-hpo stays close to PLS-pp-hpo. 
TabPFN-Raw, CatBoost-pp and XGBoost-pp-hpo display markedly more 

7 
```

[EXTRACTION_LIMITATION: physical PDF page 007: 0 replacement/control and 7 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table S2 on physical PDF page 007: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 2. Critical difference diagram and beeswarm plot of iRMSEP values relative to PLS-pp-hpo across regression datasets. Top: average ranks computed at the 
database level (in parentheses); the brackets link TabPFN-pp to the models from which it differs significantly in the Nemenyi post-hoc test (∗∗𝑝< 0.01, ∗∗∗𝑝< 0.001, 
∗∗∗∗𝑝< 10−4; Supplementary Table S2). Bottom: positive values indicate improved performance over PLS-pp-hpo. The quartz dataset is excluded from the beeswarm 
plot only. The beeswarm axis is clipped to [−125%, +100%] for readability, and the ten values falling outside that window are drawn as triangles clamped to the 
axis boundary instead of being removed. Full dataset-level values are given in the Supplementary Material, Table S3.

dispersed distributions; the two boosted ensembles behave alike, cen-
tered just above PLS-pp-hpo (median iRMSEP of +2.0% and +0.7%) but 
spread widely in either direction. These trends are consistent with the 
pairwise statistical analysis (Supplementary Table S2), where TabPFN-
pp differs significantly from CatBoost-pp, PLS-pp-hpo, XGBoost-pp-hpo 
and TabPFN-Raw, but not from Ridge-pp-hpo; no other pair reaches 
significance. The Nemenyi test does not lead to any statistical signif-
icance for the couple TabPFN-pp/Ridge-pp-hpo in spite of the visual 
gap, and the targeted paired analysis resolves it: TabPFN-pp improves 
on Ridge-pp-hpo on 18 of the 23 databases, by a median of 13.2% 
(Wilcoxon, 𝑝= 0.033 after Holm correction). The same test confirms 
its advantage over the four other baselines, with median gains of 13 to 
16% and 𝑝≤0.011.
Repeating the rank analysis at the dataset level, each of the 54 
datasets forming a block (Supplementary Table S2), leaves these con-
clusions unchanged: TabPFN-pp keeps the best average rank (2.02), 
followed by Ridge-pp-hpo (3.37), TabPFN-Raw (3.56), CatBoost-pp 
(3.93), XGBoost-pp-hpo (3.98) and PLS-pp-hpo (4.15) (Friedman 𝑝=
5.6 × 10−9, 𝐶𝐷= 1.026), and TabPFN-pp then differs significantly from 
all five other models, including Ridge-pp-hpo (Nemenyi 𝑝= 0.002). As 
explained in Section 2.8, these dataset-level 𝑝-values are optimistic and 
are given for comparison only.

Fig. 3 reports cumulative iRMSEP across datasets ordered by in-
creasing sample size. TabPFN-pp is the only model whose cumulative 
balance stays positive over the whole range, and Ridge-pp-hpo the only 
other one to remain near PLS-pp-hpo. TabPFN-Raw separates sharply 
from its preprocessed version: the two curves track each other only 
up to about 70 samples, after which the raw variant collapses on the 
two corn datasets and never recovers. CatBoost-pp and XGBoost-pp-hpo 

follow the same shape at a smaller amplitude, staying below PLS-pp-
hpo throughout. The Supplementary Material reports the same analysis 
against the number of variables and the number of cells.

Finally, Table 2 reports database-level win/loss counts, computed 
pairwise over the 23 databases on which both models of a pair return 
valid results. These counts are descriptive and carry no significance of 
their own. TabPFN-pp wins more databases than it loses against every 
competitor, from 18–5 against Ridge-pp-hpo to 21–2 against XGBoost-
pp-hpo; against Ridge-pp-hpo, however, the rank-based post-hoc test 
does not confirm this margin, which is supported only by the paired 
comparison of prediction errors.

3.1.2. Influence of preprocessing
Having established the average advantage of TabPFN-pp, the next 
question is how it is obtained, and in particular how much of it depends 
on spectroscopic preprocessing.

Preprocessing has a variable impact across models and datasets. 
Fig. 4a shows that TabPFN-pp generally improves over TabPFN-Raw, 
although the magnitude of improvement depends on the dataset (a 
per-dataset breakdown is given in Fig. S3, Supplementary Material). 
TabPFN yields a predictive distribution for every test sample, instead 
of a single value, thereby exhibiting how uncertain the prediction of 
an analyte is (Fig. 4b). Preprocessing helps reduce this uncertainty by 
sharpening the distributions in a consistent way. Across the regression 
datasets, the empirical coverage of the native prediction intervals tracks 
the nominal level closely for both variants, but the two variants deviate 
from it differently. TabPFN-Raw is slightly but systematically under-
confident (intervals slightly too wide): its median empirical coverage 
exceeds the nominal level at 17 of the 19 nominal levels of Fig. 4b, 
by 0.027 on average and by at most 0.044. Preprocessing substantially 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 3. Cumulative iRMSEP versus PLS-pp-hpo across regression datasets ordered by sample size. The quartz dataset is excluded; no clipping is applied, since 
clipping a cumulative sum would falsify the running total. The sharp drop near 80 samples comes from the corn oil and corn starch datasets, on which every 
model except TabPFN-pp is markedly less accurate than PLS-pp-hpo.

Table 2
Pairwise win/loss summary on regression databases.
 Model A
Model B
Wins
Ties
Losses
Win rate
Non-loss rate 
 TabPFN-pp
TabPFN-Raw
19
0
4
0.826
0.826
 
 TabPFN-pp
Ridge-pp-hpo
18
0
5
0.783
0.783
 
 TabPFN-pp
CatBoost-pp
20
0
3
0.870
0.870
 
 TabPFN-pp
XGBoost-pp-hpo
21
0
2
0.913
0.913
 
 TabPFN-pp
PLS-pp-hpo
19
1
3
0.864
0.870
 
 TabPFN-Raw
Ridge-pp-hpo
9
1
13
0.409
0.435
 
 TabPFN-Raw
CatBoost-pp
13
1
9
0.591
0.609
 
 TabPFN-Raw
XGBoost-pp-hpo
15
1
9
0.625
0.640
 
 TabPFN-Raw
PLS-pp-hpo
13
1
9
0.591
0.609
 
 Ridge-pp-hpo
CatBoost-pp
16
0
7
0.696
0.696
 
 Ridge-pp-hpo
XGBoost-pp-hpo
13
1
9
0.591
0.609
 
 Ridge-pp-hpo
PLS-pp-hpo
16
3
4
0.800
0.826
 
 CatBoost-pp
XGBoost-pp-hpo
10
1
12
0.455
0.478
 
 CatBoost-pp
PLS-pp-hpo
13
0
10
0.565
0.565
 
 XGBoost-pp-hpo
PLS-pp-hpo
12
1
10
0.545
0.565
 

reduces this systematic tendency toward over-coverage: the median 
coverage of TabPFN-pp lies on either side of the nominal level (above 
it at 12 of the 19 levels, by 0.004 on average and at most 0.024). 
Coverage therefore decreases significantly at the 90% level, where its 
median moves from 0.91, slightly above the nominal level, to 0.89, 
marginally below it (𝑝= 0.005; at the 95% level, from 0.96 to 0.94, 𝑝=
0.053). This decrease does not reflect a loss of reliability: the per-dataset 
coverage error, defined as the absolute difference between empirical 
and nominal coverage averaged over the nominal levels, does not differ 
significantly between the variants (𝑝= 0.59, Wilcoxon signed-rank test 
on the 54 paired values). Preprocessing therefore does not degrade 
calibration, while it markedly sharpens the predictive distribution: the 
median normalized width of the 90% interval drops from 1.83 to 1.26 
and the median normalized CRPS from 0.31 to 0.18 (both 𝑝< 10−4). 
These quantities are summarized in Table 3, together with the coverage 
at the 95% level and the mean interval widths. The contraction of the 
predictive distribution is thus of the same order as the reduction in 
point error reported above, and it is obtained by removing the excess 
width of the raw-spectra intervals rather than at the expense of their 
reliability.

3.1.3. Model dependence of the selected preprocessing
Fig. 5a quantifies how specific to each model the selected pipeline 
is, by running every model with the preprocessing retained by every 
other one. The matrix splits into two blocks: within {PLS-pp-hpo, 
Ridge-pp-hpo} and within {CatBoost-pp, XGBoost-pp-hpo, TabPFN-pp}, 
exchanging pipelines is essentially free, whereas transfers between 
the two groups increase RMSEP by up to 26.9%. The matrix is also 
markedly asymmetric: Ridge-pp-hpo is by far the most sensitive model, 
while PLS-pp-hpo and TabPFN-pp never lose more than about 4% 
whatever the source of the borrowed pipeline.

Panels (b) and (c) show that this block structure is reflected in 
the selection rates themselves. The three tabular models almost always 
retain a Savitzky–Golay derivative (85%–87% of datasets), whereas 
the two linear models do so in only about half the cases and often 
keep the raw spectral shape. Scatter correction follows the opposite 
pattern: Ridge-pp-hpo applies SNV on three quarters of the datasets, 
while the tabular models leave the spectra uncorrected about half 
the time and, when they do correct, select EMSC at least as often as 
SNV. At the level of databases (Holm-corrected Wilcoxon tests over the 
23 databases; Supplementary Section S13), the derivative is selected 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Model A | Model B | Wins | Ties | Losses | Win rate | Non-loss rate |
| --- | --- | --- | --- | --- | --- | --- |
| TabPFN-pp | TabPFN-Raw | 19 | 0 | 4 | 0.826 | 0.826 |
| TabPFN-pp | Ridge-pp-hpo | 18 | 0 | 5 | 0.783 | 0.783 |
| TabPFN-pp | CatBoost-pp | 20 | 0 | 3 | 0.870 | 0.870 |
| TabPFN-pp | XGBoost-pp-hpo | 21 | 0 | 2 | 0.913 | 0.913 |
| TabPFN-pp | PLS-pp-hpo | 19 | 1 | 3 | 0.864 | 0.870 |
| TabPFN-Raw | Ridge-pp-hpo | 9 | 1 | 13 | 0.409 | 0.435 |
| TabPFN-Raw | CatBoost-pp | 13 | 1 | 9 | 0.591 | 0.609 |
| TabPFN-Raw | XGBoost-pp-hpo | 15 | 1 | 9 | 0.625 | 0.640 |
| TabPFN-Raw | PLS-pp-hpo | 13 | 1 | 9 | 0.591 | 0.609 |
| Ridge-pp-hpo | CatBoost-pp | 16 | 0 | 7 | 0.696 | 0.696 |
| Ridge-pp-hpo | XGBoost-pp-hpo | 13 | 1 | 9 | 0.591 | 0.609 |
| Ridge-pp-hpo | PLS-pp-hpo | 16 | 3 | 4 | 0.800 | 0.826 |
| CatBoost-pp | XGBoost-pp-hpo | 10 | 1 | 12 | 0.455 | 0.478 |
| CatBoost-pp | PLS-pp-hpo | 13 | 0 | 10 | 0.565 | 0.565 |
| XGBoost-pp-hpo | PLS-pp-hpo | 12 | 1 | 10 | 0.545 | 0.565 |

## PDF Page 010

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 4. Effect of preprocessing on TabPFN, for point accuracy and predictive uncertainty. (a) Per-dataset external-test RMSEP of TabPFN-pp versus TabPFN-Raw 
(log–log axes; dashed line: equal error), each point colored by the better variant. (b) Aggregated reliability diagram of TabPFN’s native predictive distribution: 
median empirical coverage against nominal coverage (shaded band: inter-quartile range across datasets; dashed line: perfect reliability). Points above the diagonal 
indicate under-confidence. Preprocessing sharpens the predictive distribution and brings the curve of TabPFN-Raw, which lies above the diagonal, back onto it 
without increasing the coverage error; the corresponding values and tests are given in the text and in Table 3. A per-dataset breakdown is provided in the 
Supplementary Material (Fig. S3).  (For interpretation of the references to color in this figure legend, the reader is referred to the web version of this article.)

Table 3
Predictive uncertainty of TabPFN on the 54 regression test sets, without (TabPFN-Raw) and with (TabPFN-pp) preprocessing 
optimization. Coverage is the fraction of test samples whose reference value falls within the central prediction interval of the 
given nominal level; interval widths and CRPS are normalized by the standard deviation of the calibration targets (Section 2.7). 
Each quantity is computed per dataset and summarized across datasets; 𝑝: two-sided Wilcoxon signed-rank test on the 54 paired 
values.
 Quantity
Summary
TabPFN-Raw
TabPFN-pp
𝑝
 
 nCRPS
Median [IQR]
0.31 [0.13, 0.44]
0.18 [0.11, 0.42]
1.1 × 10−5 
 Coverage, 90% interval
Mean
0.90
0.88
0.005
 
 
Median [IQR]
0.91 [0.87, 0.97]
0.89 [0.85, 0.95]
 
 Coverage, 95% interval
Mean
0.94
0.93
0.053
 
 
Median [IQR]
0.96 [0.92, 0.99]
0.94 [0.91, 0.98]
 
 Normalized width, 90%
Mean; median
1.74; 1.83
1.38; 1.26
2.0 × 10−9 
 Normalized width, 95%
Mean; median
2.08; 2.18
1.68; 1.55
3.4 × 10−9 
 Coverage errora
Median [IQR]
0.069 [0.033, 0.107]
0.059 [0.038, 0.095]
0.59
 

a Absolute difference between empirical and nominal coverage, averaged over the nominal levels of Fig. 4b.

significantly more often by each nonlinear model than by each linear 
model (𝑝≤0.022), except for CatBoost-pp compared with PLS-pp-hpo 
(𝑝= 0.057), whereas no difference is detected within a family. Ridge-
pp-hpo, in turn, selects SNV significantly more often than TabPFN-pp, 
XGBoost-pp-hpo and PLS-pp-hpo.

3.1.4. Robustness to spectral outliers and extrapolation
Average performance, however, describes only the center of the 
operating range. Spectrally atypical samples and target values lying 
outside the calibration range are examined next.

Spectral outliers were identified in 47 out of 54 regression datasets 
(Section 2.6). Fig. 6a compares model ranks computed on all test 
samples from these 47 identified datasets versus on outlier subsets. A 
model below the diagonal improves its relative standing on outliers, 
one above it deteriorates.

On the outlier subsets, PLS-pp-hpo, CatBoost-pp and Ridge-pp-hpo 
improve their relative rank (by 0.28, 0.26 and 0.22 rank units respec-
tively), whereas TabPFN-pp, XGBoost-pp-hpo and TabPFN-Raw lose 
ground (0.51, 0.16 and 0.09). TabPFN-pp retains the best rank in both 
regimes (1.88 overall, 2.39 on outliers), but it is the model whose ad-
vantage narrows the most when the evaluation is restricted to spectrally 
atypical samples. These rank changes compare the models with one 

another. The degradation of each model’s own error is measured by 
the ratio of its RMSE on the outlier subset to its RMSEP on the full test 
set (Supplementary Table S8): in median, this ratio ranges from 1.01 
for TabPFN-pp to 1.13 for XGBoost-pp-hpo, with wide inter-quartile 
ranges, so that outlier spectra are hardly more difficult to predict than 
typical ones for any model.

Extrapolated test samples were found in 23 datasets. They are few 
— 63 in total, from 1 to 9 per dataset (median 2; Table S5) — so 
that the results of this regime are indicative. As shown in Fig. 6b, 
the degradation is not uniform across models: Ridge-pp-hpo remains 
slightly above PLS-pp-hpo (median iRMSEP +3.3%) and PLS-pp-hpo 
is by construction at zero, whereas TabPFN-pp (−7.2%), XGBoost-pp-
hpo (−14.8%), TabPFN-Raw (−15.7%) and CatBoost-pp (−17.1%) all 
fall below it. The two linear models are therefore the closest to PLS-
pp-hpo in this regime, and the ordering observed on the full test sets 
does not carry over. Measured against each model’s own full-test error, 
extrapolation roughly doubles the error of every model: the median 
ratio of the RMSE on extrapolated samples to the full-test RMSEP 
ranges from 1.85 for Ridge-pp-hpo and 1.86 for PLS-pp-hpo to 2.15 for 
TabPFN-pp and 2.25 for TabPFN-Raw (Supplementary Table S8).

10 
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 5. Model dependence of preprocessing selection over 54 regression datasets. (a) Median test-set penalty when the model on the vertical axis is run with the 
preprocessing pipeline selected by the model on the horizontal axis, as a percentage increase in RMSEP; the diagonal is zero by construction and color saturates at 
the 90th percentile of the off-diagonal cells. (b, c) Selection rates of the Phase-1 transformations (Table 1): baseline correction and derivative (b), Savitzky–Golay 
configurations pooled by derivative order, and scatter correction (c).  (For interpretation of the references to color in this figure legend, the reader is referred to 
the web version of this article.)

Table 4
Median computational cost per regression dataset, computed over the 54 
datasets, decomposed into preprocessing/hyper-parameter search, final cal-
ibration and inference, under the hardware of Section 2.9. All values are 
measured wall-clock times. ‘‘Search’’ is the complete production search 
(Phase 1 and Phase 2, all folds), with PLS-pp-hpo and Ridge-pp-hpo paral-
lelized over 18 CPU workers and the other models run sequentially on the 
GPU. ‘‘Final fit’’ is the refit of the selected configuration on the full calibration 
set, ‘‘Inference’’ the prediction of the whole test set, and ‘‘Inference /1000’’ the 
same time normalized to 1000 test samples. TabPFN-Raw performs no search. 
Inter-quartile ranges are given in Supplementary Table S7.
 Model
Hardware
Search
Final fit
Inference
Inference/1000 
 PLS-pp-hpo
CPU
25 s
10.8 ms
1.1 ms
13.2 ms
 
 Ridge-pp-hpo
CPU
22 s
8.3 ms
2.0 ms
15.6 ms
 
 XGBoost-pp-hpo
GPU
21.6 min
779 ms
7.1 ms
61.5 ms
 
 CatBoost-pp
GPU
104 s
11.1 s
19.9 ms
162 ms
 
 TabPFN-Raw
GPU
–
804 ms
1.22 s
9.11 s
 
 TabPFN-pp
GPU
49 s
735 ms
909 ms
9.30 s
 

3.1.5. Computational cost
The predictive comparison is complemented with an analysis of 
computational cost, decomposed into three phases: the preprocessing 
and hyper-parameter search, the final calibration (refit of the selected 
configuration on the full calibration set), and inference on the test set. 
All three are measured wall-clock times. The search cost is the duration 
of the complete production search, Phase 1 and Phase 2 over all folds, 
measured with the machine dedicated to the measurement; its budget 
is 90 model fits for TabPFN-pp and CatBoost-pp, 2700 for XGBoost-
pp-hpo, and 5400 for PLS-pp-hpo and Ridge-pp-hpo. Timings follow 
the hardware of Section 2.9: TabPFN, CatBoost-pp and XGBoost-pp-
hpo on GPU, run sequentially; PLS-pp-hpo and Ridge-pp-hpo on CPU, 
parallelized over 18 workers as in production. TabPFN-Raw involves 
no search. Table 4 reports the median over the 54 regression datasets.

Search cost spans nearly two orders of magnitude across the models. 
In median, the exhaustive PLS-pp-hpo and Ridge-pp-hpo searches are 

the fastest (25 s and 22 s per dataset, parallelized over 18 CPU work-
ers), followed by TabPFN-pp (49 s) and CatBoost-pp (104 s), whereas 
XGBoost-pp-hpo, whose search combines preprocessing selection and 
hyperparameter tuning, takes about 22 min; TabPFN-Raw requires no 
search at all. TabPFN-pp thus explores its 90 configurations in about 
twice the time the linear models need for 5400 fits run in parallel: 
scoring a candidate with an in-context forward pass is cheap compared 
with fitting a boosted ensemble, but not compared with fitting a linear 
model. Final calibration stays sub-second for PLS-pp-hpo, Ridge-pp-
hpo, XGBoost-pp-hpo and both TabPFN variants, and only CatBoost-pp 
exceeds it (11.1 s). Inference is millisecond-level for the fitted baselines 
(1.1–19.9 ms per test set, 13–162 ms per 1000 samples) and about 60 
to 700 times slower for the two TabPFN variants (0.9–1.2 s per test set, 
about 9 s per 1000 samples), which carry the calibration set through the 
network at prediction time instead of storing fitted parameters. Detailed 
results are provided in Section S9 of the Supplementary Material.

3.2. Classification results

Classification performance was evaluated on 12 datasets from 9 
databases using balanced accuracy. As an exploratory complement to 
the regression analysis, these results provide an initial assessment of 
how the models perform in classification and whether preprocessing 
offers similar benefits.

Fig. 7 combines dataset-level accuracy gains relative to PLS-DA-pp-
hpo with a database-level critical-difference diagram. TabPFN-pp and 
TabPFN-Raw share the best average rank (2.333), followed by PLS-
DA-pp-hpo (2.889), CatBoost-pp (3.500) and XGBoost-pp-hpo (3.944). 
The Friedman test does not reach significance on this task (𝑝= 0.091, 
𝐶𝐷= 2.033, 9 databases), and no pairwise difference is significant; 
given the low power of these tests with 9 databases, this indicates 
an absence of evidence rather than an equivalence between models. 
At the dataset level (Supplementary Table S2), the ordering is un-
changed (TabPFN-pp 2.46, TabPFN-Raw 2.54, PLS-DA-pp-hpo 2.92, 
CatBoost-pp 3.33, XGBoost-pp-hpo 3.75) and the Friedman test remains 
non-significant (𝑝= 0.18). At the dataset level, both TabPFN variants 

11 
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 6. Robustness of the compared models at the edges of the calibration domain. (a) Mean rank of each model on all test spectra against its rank on the 
Hotelling-detected outlier spectra. Both ranks were computed on the same 47 datasets containing spectral outliers. (b) Extrapolation beyond the calibration target 
range: dataset-wise iRMSEP versus PLS-pp-hpo on target values outside the training range, for the 23 datasets where such values exist. The 𝑥-axis is clipped to 
[−125%, +100%] and the ten values outside that window are drawn as triangles on the axis boundary rather than removed.

12 
```

## PDF Page 013

```text
R. Reiter et al.

Analytica Chimica Acta 1431 (2027) 346549 

Fig. 7. Critical difference diagram and beeswarm plot of relative balanced-accuracy gains versus PLS-DA-pp-hpo across classification datasets. Positive values 
indicate improved performance over PLS-DA-pp-hpo.

show frequent positive gains relative to PLS-DA-pp-hpo, with perfor-
mance distributions largely overlapping. CatBoost-pp and XGBoost-pp-
hpo, in contrast, both sit below PLS-DA-pp-hpo, with median relative 
changes in balanced accuracy of −0.81% and −1.29% respectively, and 
improvements over PLS-DA-pp-hpo on 42% and 33% of datasets. Com-
plementary dataset-level analyses in Supplementary Material (Figs. S8, 
S9, S10) also support the database-level results.

4. Discussion

Read together, these results sketch the operating envelope of pre-
trained, in-context calibration for NIRS: where it delivers the largest 
gains, how those gains arise, and where classical methods remain the 
safer choice.

4.1. Overall behavior across models

The benchmark evaluates three families under the same protocol: 
the chemometric linear baselines PLS-pp-hpo and Ridge-pp-hpo, the 
gradient-boosted ensembles CatBoost-pp and XGBoost-pp-hpo, and the 
pretrained foundation model in its raw and preprocessed variants. 
Across the 23 regression databases, TabPFN-pp obtains the best average 
rank (1.761), ahead of Ridge-pp-hpo (3.130) and TabPFN-Raw (3.674), 
while the two boosted ensembles (XGBoost-pp-hpo, 4.043; CatBoost-pp, 
4.087) and PLS-pp-hpo (4.304) close the ranking.
That ordering reflects not raw capacity but how often a model helps 
and how much it costs when it fails. TabPFN-pp improves on PLS-
pp-hpo for 78% of the datasets and falls below −20% on only 6% of 
them; Ridge-pp-hpo improves slightly less often but with an equally 
contained downside. The boosted ensembles behave differently: they 
improve on barely more than half the datasets and drop below −20% 
on a quarter to a third of them. Their slightly positive medians therefore 
conceal a heavy left tail — they win narrowly and lose widely, which 
is what places them behind a tuned Ridge in the rank-based analysis 
and what a median-only reading of the beeswarm would miss. None of 
this makes gradient boosting a poor method. It remains a sound default 
on heterogeneous tabular data, and CatBoost-pp reaches essentially the 

rank of a fully tuned XGBoost-pp-hpo with no tuning at all. The point is 
that NIR spectroscopy lies outside the regime in which these ensembles 
were shown to dominate: the very property that made them the tabular 
reference, their tolerance to uninformative and unrelated columns, is 
probably of limited value on a matrix whose columns are strongly 
correlated measurements at neighboring wavelengths.

Three conclusions follow. First, regularized linear models remain 
strong baselines in high-dimensional, collinear, small-sample settings, 
Ridge-pp-hpo being the only one whose consistency approaches
TabPFN-pp. Second, the advantage of the foundation model lies as 
much in the absence of major failures as in the size of its median 
gain. Third, in-context calibration decouples configuration search from 
parameter estimation: each preprocessing configuration is scored by 
a single forward pass instead of a model fitted from scratch. This 
keeps the TabPFN-pp search, although it embeds a full preprocessing 
optimization, under one minute per dataset in median, of the same 
order as the linear models and far below the boosted ensembles (Sec-
tion 3.1.5). The computational cost of in-context calibration lies mainly 
in inference, which constitutes its main computational limitation in the 
present benchmark; PLS and Ridge remain substantially more efficient 
at inference.

These costs have different practical consequences at the two stages 
of an analytical workflow. At the development stage, configuring 
TabPFN-pp takes about as long as configuring the linear models and 
much less than tuning a boosted ensemble, and a calibration can 
later be extended with new reference samples simply by adding them 
to the context, with no model refit beyond its preprocessing steps. 
At the prediction stage, each call carries the calibration set through 
the network, which takes about one second per test set on a GPU 
(Table 4), at a per-sample cost that remains roughly constant over 
the calibration-set sizes covered here (Supplementary Fig. S11). This 
is compatible with laboratory and at-line analysis, where results are 
expected within seconds to minutes and spectra can be predicted in 
batches. It is less suited to in-line or on-line monitoring requiring 
one prediction per spectrum within milliseconds, to instruments with 
embedded processors and no GPU, and to deployments where the 
calibration set cannot be shipped with the model; in these settings, a 

13 
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 013: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 014

```text
R. Reiter et al.

fitted PLS or Ridge model, whose prediction reduces to a scalar product, 
remains the natural choice.

4.2. Role of preprocessing for TabPFN

A key result of this study lies in the comparison between TabPFN-
Raw and TabPFN-pp, which isolates the contribution of preprocessing 
around the same pretrained model. In regression, preprocessing opti-
mization leads to systematic improvements, reflected by the consistent 
shift from TabPFN-Raw to TabPFN-pp: although TabPFN can oper-
ate directly on raw spectra, part of the spectroscopic variability still 
benefits from explicit correction steps. The optimal configurations ob-
tained across datasets suggest that much of this improvement comes 
from a smoothing-derivative operator such as Savitzky–Golay, whose 
careful tuning, combined with TabPFN, is likely to yield competi-
tive predictions on most NIRS datasets. Crucially, this benefit is not 
limited to point accuracy: because TabPFN returns a full predictive 
distribution for each sample, the same preprocessing also contracts 
that distribution—substantially tighter prediction intervals (Fig. 4b, 
Table 3), freed of the slight under-confidence of TabPFN-Raw with 
no increase in coverage error. The gain in point accuracy is therefore 
matched by a gain in the informativeness of the predictive distribution: 
the model does not merely predict better, it also registers that it is more 
certain.

In classification, by contrast, the two variants obtained the same 
average rank, and no gain from preprocessing optimization could be 
detected. Given the low power of the classification arm (Section 3.2), 
this is an absence of evidence rather than evidence that preprocessing 
is unnecessary; it nonetheless contrasts with the regression picture, and 
the following hypothesis could account for it. A quantitative calibra-
tion has to recover an amplitude, so a multiplicative rescaling of the 
spectrum by path length or particle size propagates directly into the 
predicted concentration unless it is corrected. A discriminant rule only 
requires the classes to stay apart; baseline offsets and scatter act on the 
samples of a given matrix in broadly the same way, and may there-
fore displace the classes jointly rather than reorder them. A decision 
boundary can tolerate such a displacement as long as the classes remain 
separated, whereas a regression is affected by any change in amplitude; 
this would explain why TabPFN might already extract the relevant 
discriminant information from the raw spectra, leaving preprocessing 
little to contribute. This hypothesis remains to be tested on a larger 
classification benchmark. More generally, TabPFN does not replace 
preprocessing in NIRS workflows but is instead effectively integrated 
within them.

4.3. Analysis of preprocessing optimization

Fig. 5 indicates that the optimal pipeline is a property of the 
model as much as of the spectra. The selection rates of panels (b) 
and (c), and the database-level tests of Section 3.1.3, describe what 
each model selects; the reading proposed below of why it does so 
is a post hoc hypothesis. NIR spectra are commonly described as 
carrying two classes of nuisance variation, additive and multiplicative 
[6], and the two model families may differ in which of them they can 
accommodate without explicit correction. Additive perturbations — 
offsets and baseline drift — are removed or attenuated by a derivative, 
which is a linear operator along the wavelength axis. A linear model 
fitted to derivative spectra therefore remains a linear function of the 
raw spectra: the derivative changes the spectral geometry and the 
effective penalty, but does not enlarge the set of functions such a 
model can represent [97]. PLS-pp-hpo and Ridge-pp-hpo can thus in 
principle reach a comparable fit without it, PLS-pp-hpo in particular 
because it extracts components by covariance with the response and 
therefore tends to leave largely unmodeled a high-variance baseline 
direction uncorrelated with that response; the derivative is retained 
on 37 to 52% of datasets only. Gradient-boosted trees split on one 

Analytica Chimica Acta 1431 (2027) 346549 

wavelength at a time and have no explicit inductive bias for local spec-
tral differences: a difference between neighboring wavelengths, which 
a derivative computes directly, can only be approximated indirectly, 
through interactions between successive splits. Supplying the derivative 
beforehand may therefore help them, which would be consistent with 
their retaining one on 85 to 87% of datasets. TabPFN-pp shows the 
same preference (87%), even though its attention mechanism could in 
principle combine wavelengths. One possible explanation is that the 
model does not readily form such differences itself, because its priors, 
drawn from causal models over unordered, interchangeable columns, 
carry little expectation that neighboring variables are related.

The pattern is reversed for scatter correction. Multiplicative effects 
of path length and particle size survive differentiation; they are cor-
rected instead by SNV and EMSC, which rescale each spectrum by 
a factor estimated from that spectrum itself. These transformations 
are therefore nonlinear and sample-wise, and not equivalent to any 
fixed linear transformation of the raw spectra [7,97], so that a linear 
calibration of the raw spectra can approximate their effect only to 
a limited extent. Exposure to these effects may nevertheless differ 
between models. Ridge-pp-hpo shrinks least along the highest-variance 
directions, which in raw NIR matrices are often dominated by scatter, 
so that regularization does little to limit their influence; this would be 
consistent with its applying SNV on 74% of datasets, whereas PLS-pp-
hpo leaves the spectra uncorrected on 50% of them. The nonlinear 
models may be less exposed, and scatter correction may also cost 
them more: by standardizing each spectrum by its own mean and 
standard deviation, SNV discards its offset and overall amplitude, which 
a nonlinear model can in principle exploit or compensate for, whereas 
for a linear calibration they act mainly as nuisance. These models leave 
the spectra uncorrected on 44 to 59% of datasets. The two families thus 
appear to benefit from complementary corrections. This is consistent 
with pipelines transferring almost freely within a family and poorly 
across it. It is also consistent with the largest penalty of the whole 
matrix being incurred by Ridge-pp-hpo running a TabPFN pipeline—
an SG-rich configuration, often without scatter correction, and thus 
without the SNV step that Ridge-pp-hpo selects most often. Whatever 
the exact mechanism, the practical implication follows from the trans-
fer matrix itself: preprocessing pipelines reported in the chemometric 
literature, largely developed for PLS, should not be assumed to transfer 
to a foundation model, nor the converse, and preprocessing should be 
re-selected for each model family. This practical implication rests on 
the transfer matrix and on the selection rates, which are observations; 
the mechanism proposed above remains a hypothesis. A direct test of 
it, an ablation in which explicit derivative channels are appended to 
the raw spectra supplied to TabPFN, is left for future work.

4.4. Dataset regimes and robustness

The cumulative analyses indicate that the relative performance 
of TabPFN-pp is not restricted to a specific range of dataset sizes: 
it is the only model whose cumulative balance against PLS-pp-hpo 
stays positive at every sample size, whereas TabPFN-Raw and the two 
boosted ensembles accumulate a deficit that deepens up to roughly a 
thousand samples and closes only marginally beyond it. The learned 
prior therefore transfers across sample-size regimes.

The robustness analysis reveals a more nuanced picture. On spec-
trally atypical samples the advantage of TabPFN-pp narrows more than 
that of any other model: it keeps the best rank in both regimes (1.88 
on all spectra, 2.39 on outliers) but loses 0.51 rank units, while PLS-
pp-hpo, CatBoost-pp and Ridge-pp-hpo gain 0.28, 0.26 and 0.22. The 
models achieving the best average accuracy are thus not necessarily 
the most robust in challenging regions of the data space, and robust-
ness and peak performance appear as complementary properties, both 
important in applied spectroscopy.

14 
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 015

```text
R. Reiter et al.

4.5. Limitations of the benchmark

A first limitation is that the benchmark had to remain computation-
ally feasible across many datasets, which constrained hyperparameter 
optimization for all methods: TabPFN-pp and CatBoost-pp were run 
with fixed hyperparameters, whereas PLS-pp-hpo, Ridge-pp-hpo and 
XGBoost-pp-hpo were tuned over larger spaces. A dedicated check (Sup-
plementary Material, Section S3) shows that a nested hyperparameter 
search changes the error of the first two by less than 2%, against a 
10.3% gain for XGBoost, which is why it is the one tabular model 
tuned here. For TabPFN-pp, the lighter ensemble used during pipeline 
selection was also checked directly: selecting with 16 members changes 
the retained pipeline on most datasets, but neither the test error nor 
the ranking (Section 2.4, Supplementary Material Section S11). Besides, 
the reported performances should not be read as upper bounds: larger 
budgets allowing thorough optimization processes could shift absolute 
levels and possibly some rankings.

XGBoost-pp-hpo is in turn the arm most likely to remain budget-
limited: it is the only one for which tuning buys a substantial gain, 
and its space is the widest of the three — eight parameters, six of 
them continuous — for 30 TPE trials per preprocessing configuration. 
Its reported performance should therefore be read as a lower bound, 
even if the structural argument above suggests a larger budget would 
narrow the gap rather than close it.

A second limitation concerns model selection, which relied on a 
single three-fold cross-validation. On the smallest datasets, each val-
idation fold contains few samples and the selected pipeline may vary 
with the partition; repeated or more-fold cross-validation would reduce 
this variance at a proportional computational cost. This variability does 
not, however, carry over to the test error: re-selecting the TabPFN-pp 
pipelines with 16 ensemble members changes the retained pipeline on 
37 of the 54 datasets, but not the test RMSEP (Section 2.4). On aggre-
gate, the cross-validation estimates of the selected configurations were 
consistent with the external test errors, the median ratio RMSEP/RM-
SECV lying between 0.93 and 1.09 across models (Supplementary 
Table S3).

A third limitation concerns the classification benchmark, which is 
exploratory. Public NIR classification datasets documented well enough 
to be included under this protocol remain scarce, which is why three 
MIR-FTIR datasets were added. With 12 datasets from 9 databases, the 
classification results remain secondary to the regression results: the 
analyses of preprocessing transfer, predictive uncertainty, robustness 
and computational cost were not repeated on them. Besides, the set of 
baselines is narrower: kernel methods such as support vector machines, 
widely used for spectroscopic discrimination, are not included. Extend-
ing this part of the benchmark, in databases as well as in baselines, 
must be investigated in future work.

A fourth limitation is that the benchmark is organized around model 
families and does not cover all efficient methods designed specifically 
for low-data NIR calibration, such as PLSELM [15]. Whether the advan-
tage of TabPFN-pp persists against such purpose-built models remains 
to be established; since the benchmark data and scripts are openly 
available (see Data and code availability), such methods can be added 
under the same protocol.

On the quartz dataset, PLS-pp-hpo and Ridge-pp-hpo reach a sur-
prisingly exact fit (𝑅2 = 1.000000), several orders of magnitude below 
the nonlinear models, which remain accurate (𝑅2 ≥0.998) but are 
largely outperformed: the analyte appears to be very nearly an exact 
linear combination of the spectral channels. The dataset is retained 
throughout the benchmark; removing it would shift the average ranks 
by about one tenth of a rank unit without altering their ordering.

5. Conclusions

This study asked what pretrained, in-context calibration, returning 
a predictive distribution for every sample, changes for NIR analysis, 

Analytica Chimica Acta 1431 (2027) 346549 

and under which conditions it is preferable to established practice. The 
question was addressed by re-evaluating the main modeling strategies 
of NIR calibration — the chemometric linear models that define current 
practice, the gradient-boosted ensembles that have dominated tabular 
benchmarks for a decade, and a tabular foundation model — under 
a single leakage-free protocol applied to 66 datasets drawn from 32 
independent measurement campaigns.

In regression, TabPFN combined with preprocessing optimization 
(TabPFN-pp) achieved the strongest overall performance, with con-
sistent improvements over the reference PLS-pp-hpo model across 
datasets, whereas in the exploratory classification part of the bench-
mark (12 datasets) no significant difference between models was de-
tected and preprocessing optimization brought no detectable gain to 
TabPFN, a contrast with regression that remains to be confirmed on a 
larger benchmark. At the same time, classical methods remain highly 
relevant: PLS-pp-hpo continues to provide a robust reference across 
datasets and challenging regimes, while Ridge-pp-hpo emerges as a 
particularly strong and stable baseline. Preprocessing itself proved to be 
a property of the calibration model as much as of the spectra: linear and 
nonlinear models select complementary corrections, and transferring 
a pipeline across the two families increases RMSEP by up to 26.9%. 
Preprocessing recommendations accumulated in the chemometric lit-
erature, largely developed for PLS, should therefore not be assumed to 
transfer to a foundation model without being re-selected. The gradient-
boosted ensembles, by contrast, do not transfer their tabular dominance 
to spectra. XGBoost-pp-hpo and CatBoost-pp improve on PLS-pp-hpo 
on barely more than half the datasets. Beyond point accuracy, TabPFN 
also natively returns a predictive distribution whose empirical coverage 
closely tracks the nominal level on NIR data, and which preprocessing 
sharpens while correcting its slight under-confidence, without increas-
ing the coverage error—an asset for uncertainty-aware deployment; 
and because it requires no per-dataset parameter estimation, it keeps 
the cost of preprocessing selection moderate, of the same order as for 
the linear models, scoring each candidate pipeline with a single in-
context forward pass rather than a model trained from scratch, at the 
price of a slower inference.

These conclusions should be read in light of the benchmark’s de-
liberately bounded and model-specific optimization budgets, under 
which no method, TabPFN included, was pushed to its full potential. 
TabPFN should therefore be considered as a strong additional baseline 
for NIR calibration, complementary to PLS-pp-hpo and Ridge-pp-hpo, 
which remain essential references, especially under out-of-domain or 
extrapolation conditions.

Progress is likely to come through preprocessing frameworks and 
dimensionality-reduction approaches better suited to highly collinear 
spectra. More broadly, PFN-based models have only been partially 
explored here: a key next step is to investigate priors or pretraining 
strategies specifically constrained toward NIRS-type data, so as to 
better capture the structural properties of spectra. Interpretability is 
another open direction, and one for which the tooling already exists. A 
model that estimates no per-dataset parameters exposes no regression 
coefficients, loadings or VIP scores, so the usual chemometric reading 
of a calibration does not apply; the companion package tabpfn-
extensions released by the model’s authors nonetheless provides 
an interpretability module offering Shapley-value attributions, partial-
dependence plots and feature selection, with explainers adapted to 
in-context inference. Applied to spectra, such attributions would iden-
tify the regions driving a prediction and allow them to be confronted 
with known absorption bands. Evaluating the faster TabPFN-3 [98], 
released after this benchmark, is a further natural extension, particu-
larly because the inference cost of the evaluated version may become 
limiting as calibration-set size grows. In this way, the present study 
extends the range of effective modeling strategies available in practical 
spectroscopic workflows.

15 
```

[EXTRACTION_LIMITATION: Table S3 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
R. Reiter et al.

CRediT authorship contribution statement

Robin Reiter: Writing – original draft, Visualization, Software, 
Methodology, Investigation, Formal analysis, Data curation, Concep-
tualization. Denis Cornet: Writing – review & editing, Supervision, 
Resources, Methodology, Data curation, Conceptualization. Fabien 
Michel: Writing – review & editing, Supervision. Lauriane Rouan: 
Writing – review & editing, Supervision, Data curation, Conceptual-
ization. Gregory Beurier: Writing – review & editing, Supervision, 
Software, Resources, Methodology, Data curation, Conceptualization.

Declaration of generative AI in scientific writing

In the preparation of the manuscript, ChatGPT generative AI has 
been used to correct or improve English writing. Given the high number 
of processes and runs to implement in this study, Claude Code has been 
used to help coding Python scripts. After using these tools, the authors 
reviewed and edited the content as needed and take full responsibility 
for the content of the publication.

Funding

This work was carried out as part of a PhD project. The doctoral 
contract was funded in equal parts by CIRAD and by the Occitanie 
Region (France), the latter through its ‘‘Émergence’’ call for projects 
(https://www.laregion.fr/Appel-a-projets-EMERGENCE).

Declaration of competing interest

The authors declare that they have no known competing finan-
cial interests or personal relationships that could have appeared to 
influence the work reported in this paper.

Appendix A. Supplementary data

Supplementary material related to this article can be found online 
at https://doi.org/10.1016/j.aca.2026.346549.

Data availability

All near-infrared datasets used in this benchmark are publicly avail-
able. The individual source and a direct access link for every dataset 
are provided in the Supplementary Material (Tables S5 and S6). The 
preprocessing, calibration, cross-validation, and evaluation workflows 
were implemented with the open-source Python package nirs4all
[96] (https://github.com/GBeurier/nirs4all). The benchmark scripts 
reproducing every model in this study, together with the calibration–
test partitioning (SPXY), are openly available at https://github.com/
rreiter37/tabpfn-nirs-benchmark.

References

[1] C. Pasquini, Near infrared spectroscopy: A mature analytical technique with new 

perspectives - A review, Anal. Chim. Acta 1026 (2018) 8–36, http://dx.doi.org/
10.1016/j.aca.2018.04.004.
[2] B.G. Osborne, Near-Infrared Spectroscopy in Food Analysis, John Wiley & Sons, 

Ltd, 2006, http://dx.doi.org/10.1002/9780470027318.a1018.
[3] R. Pandiselvam, V. Prithviraj, M.R. Manikantan, A. Kothakota, A.V. Rusu, M. Trif, 

A. Mousavi Khaneghah, Recent advancements in nir spectroscopy for assessing 
the quality and safety of horticultural products: A comprehensive review, Front. 
Nutr. 9 (2022) http://dx.doi.org/10.3389/fnut.2022.973457.
[4] M. Jamrógiewicz, Application of the near-infrared spectroscopy in the pharma-

ceutical technology, J. Pharm. Biomed. Anal. 66 (2012) 1–10, http://dx.doi.org/
10.1016/j.jpba.2012.03.009.
[5] B. Stenberg, R.A. Viscarra Rossel, A.M. Mouazen, J. Wetterlind, Chapter Five 

- Visible and Near Infrared Spectroscopy in Soil Science, in: Advances in 
Agronomy, vol. 107, Academic Press, 2010, pp. 163–215, http://dx.doi.org/10.
1016/S0065-2113(10)07005-7.

Analytica Chimica Acta 1431 (2027) 346549 

[6] Å. Rinnan, F. van den Berg, S.B. Engelsen, Review of the most common pre-

processing techniques for near-infrared spectra, TRAC Trends Anal. Chem. 28 
(10) (2009) 1201–1222, http://dx.doi.org/10.1016/j.trac.2009.07.007.
[7] R.J. Barnes, M.S. Dhanoa, S.J. Lister, Standard normal variate transformation 

and de-trending of near-infrared diffuse reflectance spectra, Appl. Spectrosc. 43 
(5) (1989) 772–777, http://dx.doi.org/10.1366/0003702894202201.
[8] H. Martens, E. Stark, Extended multiplicative signal correction and spectral inter-

ference subtraction: New preprocessing methods for near infrared spectroscopy, 
J. Pharm. Biomed. Anal. 9 (8) (1991) 625–635, http://dx.doi.org/10.1016/0731-
7085(91)80188-F.
[9] A. Savitzky, M.J.E. Golay, Smoothing and differentiation of data by simplified 

least squares procedures, Anal. Chem. 36 (8) (1964) 1627–1639, http://dx.doi.
org/10.1021/ac60214a047.
[10] S. Wold, A. Ruhe, H. Wold, W.J. Dunn III, The collinearity problem in linear 

regression. the partial least squares (PLS) approach to generalized inverses, SIAM 
J. Sci. Stat. Comput. 5 (3) (1984) 735–743.
[11] S. Wold, M. Sjöström, L. Eriksson, PLS-regression: A basic tool of chemometrics, 

Chemometr. Intell. Lab. Syst. 58 (2) (2001) 109–130, http://dx.doi.org/10.1016/
S0169-7439(01)00155-1.
[12] A.E. Hoerl, R.W. Kennard, Ridge regression: Biased estimation for nonorthogo-

nal problems, Technometrics 12 (1) (1970) 55–67, http://dx.doi.org/10.1080/
00401706.1970.10488634.
[13] L. Li, R. Cao, L. Zhao, N. Liu, H. Sun, Z. Zhang, Y. Sun, Near-infrared 

spectroscopy combined with explainable machine learning for storage time 
prediction of frozen antarctic krill, Foods 14 (8) (2025) 1293, http://dx.doi.
org/10.3390/foods14081293.
[14] W. Zhang, C. Kasun, Q.J. Wang, Y. Zheng, Z. Lin, A review of machine learning 

for near-infrared spectroscopy, Sensors 22 (24) (2022) 9764, http://dx.doi.org/
10.3390/s22249764.
[15] X. Fan, L. Shang, S. Zhao, J. Fan, S. Zhang, Q. Yang, C. Wu, Y. Liu, T. Yang, H. 

Ji, PLSELM: A lightweight modeling approach for low-data calibration in near-
infrared spectroscopy, Anal. Chim. Acta 1379 (2025) 344728, http://dx.doi.org/
10.1016/j.aca.2025.344728.
[16] T. Chen, C. Guestrin, Xgboost: A scalable tree boosting system, in: Proceedings of 

the 22nd ACM SIGKDD International Conference on Knowledge Discovery and 
Data Mining, KDD’16, Association for Computing Machinery, New York, NY, 
USA, 2016, pp. 785–794, http://dx.doi.org/10.1145/2939672.2939785.
[17] L. Prokhorenkova, G. Gusev, A. Vorobev, A.V. Dorogush, A. Gulin, 

CatBoost: unbiased boosting with categorical features, in: Advances in 
Neural Information Processing Systems, Vol. 31, Curran Associates, Inc., 
2018, 
URL 
https://proceedings.neurips.cc/paper_files/paper/2018/file/
14491b756b3a51daac41c24863285549-Paper.pdf.
[18] L. Grinsztajn, E. Oyallon, G. Varoquaux, Why do tree-based models still out-

perform deep learning on typical tabular data?, in: S. Koyejo, S. Mohamed, A. 
Agarwal, D. Belgrave, K. Cho, A. Oh (Eds.), Advances in Neural Information 
Processing Systems, Vol. 35, Curran Associates, Inc., 2022, pp. 507–520, http:
//dx.doi.org/10.52202/068431-0037.
[19] J. Acquarelli, T. van Laarhoven, J. Gerretzen, T.N. Tran, L.M. Buydens, E. 

Marchiori, Convolutional neural networks for vibrational spectroscopic data 
analysis, Anal. Chim. Acta 954 (2017) 22–31, http://dx.doi.org/10.1016/j.aca.
2016.12.010.
[20] C. Cui, T. Fearn, Modern practical convolutional neural networks for multivariate 

regression: Applications to NIR calibration, Chemometr. Intell. Lab. Syst. 182 
(2018) 9–20, http://dx.doi.org/10.1016/j.chemolab.2018.07.008.
[21] P. Mishra, D. Passos, F. Marini, J. Xu, J.M. Amigo, A.A. Gowen, J.J. Jansen, 

A. Biancolillo, J.M. Roger, D.N. Rutledge, A. Nordon, Deep learning for near-
infrared spectral data modelling: Hypes and benefits, TRAC Trends Anal. Chem. 
157 (2022) 116804, http://dx.doi.org/10.1016/j.trac.2022.116804.
[22] Y. Wang, H. Cao, Y. Zhou, Y. Zhang, Nonlinear partial least squares regressions 

for spectral quantitative analysis, Chemometr. Intell. Lab. Syst. 148 (2015) 
32–50, http://dx.doi.org/10.1016/j.chemolab.2015.08.024.
[23] S. Müller, N. Hollmann, S.P. Arango, J. Grabocka, F. Hutter, Transformers can 

do Bayesian inference, 2021, http://dx.doi.org/10.48550/arXiv.2112.10510.
[24] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A.N. Gomez, 

Ł. Kaiser, I. Polosukhin, Attention is All you Need, in: Advances in 
Neural Information Processing Systems, Vol. 30, Curran Associates, Inc., 
2017, 
URL 
https://proceedings.neurips.cc/paper_files/paper/2017/file/
3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf.
[25] N. Hollmann, S. Müller, K. Eggensperger, F. Hutter, TabPFN: A transformer that 

solves small tabular classification problems in a second, 2023, http://dx.doi.org/
10.48550/arXiv.2207.01848.
[26] N. Hollmann, S. Müller, L. Purucker, A. Krishnakumar, M. Körfer, S.B. Hoo, 

R.T. Schirrmeister, F. Hutter, Accurate predictions on small data with a tabular 
foundation model, Nature 637 (8045) (2025) 319–326, http://dx.doi.org/10.
1038/s41586-024-08328-6.
[27] L. Grinsztajn, K. Flöge, O. Key, F. Birkel, P. Jund, B. Roof, B. Jäger, D. Safaric, 

S. Alessi, A. Hayler, M. Manium, R. Yu, F. Jablonski, S.B. Hoo, A. Garg, J. 
Robertson, M. Bühler, V. Moroshan, L. Purucker, C. Cornu, L.C. Wehrhahn, 
A. Bonetto, B. Schölkopf, S. Gambhir, N. Hollmann, F. Hutter, TabPFN-2.5: 
Advancing the state of the art in tabular foundation models, 2025, http://dx.
doi.org/10.48550/arXiv.2511.08667.

16 
```

## PDF Page 017

```text
R. Reiter et al.

[28] R. Bommasani, D.A. Hudson, E. Adeli, et al., On the opportunities and risks of 

foundation models, 2021, http://dx.doi.org/10.48550/arXiv.2108.07258, arXiv:
2108.07258.
[29] N. Erickson, J. Mueller, A. Shirkov, H. Zhang, P. Larroy, M. Li, A. Smola, 

AutoGluon-tabular: Robust and accurate AutoML for structured data, 2020, 
arXiv:2003.06505.
[30] P.M. Granitto, E. Betta, I. Khomenko, M. Pedrotti, A. Romano, F. Biasioli, On 

the use of tabpfn on mass spectrometry analysis of volatile organic compounds, 
Sci. Rep. 16 (1) (2025) 164.
[31] J. Liu, K. Yao, C. Chen, D. Li, D. Xu, R. Guo, W. Yao, Y. Deng, W. Xue, Q. 

Wu, T. Li, X. He, P.K. Singh, Predicting and classifying deoxynivalenol in wheat 
flour using ATR-FTIR spectroscopy and explainable machine learning, J. Hazard. 
Mater. 504 (2026) 141322, http://dx.doi.org/10.1016/j.jhazmat.2026.141322.
[32] F.J. Ancin Murguzur, M. Bison, A. Smis, H. Böhner, E. Struyf, P. Meire, 

K.A. Bråthen, Replication data for: Towards a global arctic-alpine model for 
near-infrared reflectance spectroscopy (NIRS) predictions of foliar nitrogen, 
phosphorus and carbon content, 2019, http://dx.doi.org/10.18710/CXRCUW, 
DataverseNO, V1.
[33] F.J. Ancin Murguzur, M. Bison, A. Smis, H. Böhner, E. Struyf, P. Meire, K.A. 

Bråthen, Towards a global arctic-alpine model for near-infrared reflectance 
spectroscopy (nirs) predictions of foliar nitrogen, phosphorus and carbon content, 
Sci. Rep. 9 (1) (2019) 8259.
[34] P. Sampaio, A. Soares, A. Castanho, A.S. Almeida, J. Oliveira, C. Brites, Dataset 

of near-infrared spectroscopy measurement for amylose determination using PLS 
algorithms, Data Brief 15 (2017) 389–396, http://dx.doi.org/10.1016/j.dib.2017.
09.077.
[35] J.-F. Hocquette, M. Kombolo-Ngah, A. Goi, M. Santinello, N. Rampado, J. Liu, P. 

Faure, L. Thoumy, A. Neveu, M. De Marchi, Near-infrared data for the prediction 
of beef marbling, 2023, http://dx.doi.org/10.57745/FRDOJC, Recherche Data 
Gouv, V1.
[36] M. Kombolo-Ngah, A. Goi, M. Santinello, N. Rampado, S. Atanassova, J. Liu, P. 

Faure, L. Thoumy, A. Neveu, D. Andueza, M. De Marchi, J.-F. Hocquette, Across 
countries implementation of handheld near-infrared spectrometer for the on-line 
prediction of beef marbling in slaughterhouse, Meat Sci. 200 (2023) 109169, 
http://dx.doi.org/10.1016/j.meatsci.2023.109169.
[37] Y.-W. Lin, N. Xiao, L.-L. Wang, C.-Q. Li, Q.-S. Xu, OHPL: Ordered homogeneity 

pursuit lasso for group variable selection, 2019, R package version 1.3, https:
//github.com/nanxstats/OHPL.
[38] L. Nørgaard, A. Saudland, J. Wagner, J.P. Nielsen, L. Munck, S.B. Engelsen, 

Interval partial least-squares regression (iPLS): a comparative chemometric study 
with an example from near-infrared spectroscopy, Appl. Spectrosc. 54 (3) (2000) 
413–419, http://dx.doi.org/10.1366/0003702001949500.
[39] C.Y.S. Wong, Dataset of near infrared spectra of winegrape berries, 2025, https:

//github.com/WongCYS/grapevine_RMI_2025.
[40] C.Y.S. Wong, T.S. Magney, F. Ely, A.Z. Basquette, J. Lyons, D.P. McHugh, E.J. 

Forrestel, Foliar and berry hyperspectral reflectance predicts winegrape berry 
composition across developmental stages and varieties, Plant Phenome J. 8 (1) 
(2025) e70024, http://dx.doi.org/10.1002/ppj2.70024.
[41] H.L. Shang, R.J. Hyndman, R Package fds: functional data sets, 2009, CRAN, 

v1.8, https://rdrr.io/cran/fds/man/Biscuit.html.
[42] B.G. Osborne, T. Fearn, A.R. Miller, S. Douglas, Application of near infrared 

reflectance spectroscopy to the compositional analysis of biscuits and biscuit 
doughs, J. Sci. Food Agric. 35 (1) (1984) 99–105, http://dx.doi.org/10.1002/
jsfa.2740350116.
[43] S. Rolland, F. Leprince, S. Guichard, F. Le Cahérec, A. Laperche, N. Nesi, Dataset 

of near-infrared spectroscopy measurements of rapeseed ground organs to pre-
dict nitrogen and carbon content, 2024, http://dx.doi.org/10.57745/6VYUQN, 
Recherche Data Gouv, V1.
[44] I. Eigenvector Research, Near-infrared spectra of corn samples measured on three 

spectrometers, 2005, https://eigenvector.com/resources/data-sets/.
[45] I. Eigenvector Research, Near-infrared spectra of Diesel fuels, 2005, https://

eigenvector.com/resources/data-sets/.
[46] F. Wu, Paper data of linking leaf dark respiration to leaf traits and reflectance 

spectroscopy across diverse forest types in New Phytologist, 2024, http://dx.doi.
org/10.6084/m9.figshare.27641136.v5, figshare, v5.
[47] F. Wu, S. Liu, J. Lamour, O.K. Atkin, N. Yang, T. Dong, W. Xu, N.G. Smith, Z. 

Wang, H. Wang, Y. Su, X. Liu, Y. Shi, A. Xing, G. Dai, J. Dong, N.G. Swenson, 
J. Kattge, P.B. Reich, S.P. Serbin, A. Rogers, J. Wu, Z. Yan, Linking leaf dark 
respiration to leaf traits and reflectance spectroscopy across diverse forest types, 
New Phytol. 246 (2) (2025) 481–497, http://dx.doi.org/10.1111/nph.20267.
[48] F. Ji, F. Li, D. Hao, A.N. Shiklomanov, X. Yang, P.A. Townsend, H. Dashti, T. 

Nakaji, K.R. Kovach, H. Liu, M. Luo, M. Chen, Dataset of near infrared spectra 
of leaves, 2024, https://github.com/UW-GCRL/PLSR_trait_models_evaluation.
[49] F. Ji, F. Li, D. Hao, A.N. Shiklomanov, X. Yang, P.A. Townsend, H. Dashti, T. 

Nakaji, K.R. Kovach, H. Liu, M. Luo, M. Chen, Unveiling the transferability of 
plsr models for leaf trait estimation: lessons from a comprehensive analysis with 
a novel global dataset, New Phytol. 243 (1) (2024) 111–131, http://dx.doi.org/
10.1111/nph.19807.
[50] T.S. Magney, J. Au, D.D.A. Pincot, Leaf hyperspectral reflectance detects pre-

visual stress to fusarium wilt in strawberries: Dataset and code, 2025, http:
//dx.doi.org/10.5281/zenodo.16217833, Zenodo.

Analytica Chimica Acta 1431 (2027) 346549 

[51] J. Au, C.Y.S. Wong, D.D.A. Pincot, F.N. Martin, R. Ray, M. Earles, T.S. Magney, 

Leaf hyperspectral reflectance detects pre-visual stress to Fusarium wilt in 
strawberries, Plant Phenome J. 8 (1) (2025) e70046, http://dx.doi.org/10.1002/
ppj2.70046.
[52] S. Sharma, C. Wong, K. Bhattarai, Y. Lupo, T. Magney, L. Diaz-Garcia, Hy-

perspectral sensing for high-throughput chloride detection in grapevines, 2024, 
https://github.com/diazgarcialab/grapevine-chloride-prediction.
[53] S. Sharma, C. Wong, K. Bhattarai, Y. Lupo, T. Magney, L. Diaz-Garcia, Hyperspec-

tral sensing for high-throughput chloride detection in grapevines, Plant Phenome 
J. 7 (1) (2024) e70012, http://dx.doi.org/10.1002/ppj2.70012.
[54] E. Coindre, R. Boulord, L. Chir, V. Freitas, M. Ryckewaert, T. Laisné, V. 

Bouckenooghe, M. Lis, L. Cabrera-Bosquet, A. Doligez, T. Simonneau, B. Pallas, 
A. Coupel-Ledru, V. Segura, Robustness of high-throughput prediction of leaf 
ecophysiological traits using near infra-red spectroscopy and poro-fluorometry, 
2025, http://dx.doi.org/10.57745/WVAPOL, Recherche Data Gouv, V2.
[55] E. Coindre, R. Boulord, L. Chir, V. Freitas, M. Ryckewaert, T. Laisné, V. 

Bouckenooghe, M. Lis, L. Cabrera-Bosquet, A. Doligez, T. Simonneau, B. Pallas, 
A. Coupel-Ledru, V. Segura, Robustness of high-throughput prediction of leaf 
ecophysiological traits using near infrared spectroscopy and poro-fluorometry, 
Plant Phenome J. 9 (1) (2026) e70059, http://dx.doi.org/10.1002/ppj2.70059.
[56] D. Pelliccia, NIRPY research data repository [dataset], 2020, https://github.com/

nevernervous78/nirpyresearch.
[57] J.R.C. European Soil Data Centre (ESDAC), LUCAS 2015 topsoil data, 2020, 

https://esdac.jrc.ec.europa.eu/content/lucas2015-topsoil-data.
[58] A. Orgiazzi, C. Ballabio, P. Panagos, A. Jones, O. Fernández-Ugalde, LUCAS soil, 

the largest expandable soil dataset for Europe: a review, Eur. J. Soil Sci. 69 (1) 
(2018) 140–153, http://dx.doi.org/10.1111/ejss.12499.
[59] F. Gogé, L. Thuriès, Y. Fouad, N. Damay, F. Davrieux, G. Moussard, C. Le Roux, 

S. Trupin-Maudemain, M. Valé, T. Morvan, Dataset of chemical and near-infrared 
spectroscopy measurements of fresh and dried poultry and cattle manure, 2020, 
http://dx.doi.org/10.15454/JIGO8R, Recherche Data Gouv, V1.
[60] J.A. Diaz-Olivares, A. van Nuenen, M.J. Gote, V. Fonseca Diaz, W. Saeys, I. 

Adriaens, B. Aernouts, Near-infrared spectra dataset of milk composition in 
transmittance mode, 2023, http://dx.doi.org/10.5281/zenodo.8263430, Zenodo, 
v0.0.1.
[61] T. Dong, Paper data of deciphering the variability of leaf phosphorus-allocation 

strategies using leaf economic traits and reflectance spectroscopy across di-
verse forest types in nph-ms-2024-49531, 2025, http://dx.doi.org/10.6084/m9.
figshare.28675304.v1, figshare, V1.
[62] T. Dong, F. Wu, Y. Tsujii, P.A. Townsend, N. Yang, W. Xu, S. Liu, N.G. Swenson, 

J. Lamour, W. Han, N.G. Smith, Y. Shi, L. Yan, D. Tian, M. Jiang, Z. Wang, 
X. Liu, G. Dai, J. Dong, J. Sardans, P.B. Reich, H. Lambers, S.P. Serbin, J. 
Peñuelas, J. Wu, Z. Yan, Deciphering the variability of leaf phosphorus-allocation 
strategies using leaf economic traits and reflectance spectroscopy across diverse 
forest types, New Phytol. 247 (3) (2025) 1129–1144, http://dx.doi.org/10.1111/
nph.70219.
[63] D.o.F.S. University of Copenhagen, Tablet dataset: NIR transmittance spectra of 

pharmaceutical tablets, 2025, https://ucphchemometrics.com/tablet/.
[64] M. Dyrby, S.B. Engelsen, L. Nørgaard, M. Bruhn, L. Lundsberg-Nielsen, 

Chemometric quantitation of the active substance (containing c≡n) in a phar-
maceutical tablet using near-infrared (NIR) transmittance and NIR FT-Raman 
spectra, Appl. Spectrosc. 56 (5) (2002) 579–585, http://dx.doi.org/10.1366/
0003702021955358.
[65] K. Olale, A. Yenesew, R. Jamnadass, A. Sila, E. Aynekulu, S. Kuyah, K. Shepherd, 

Replication data for: Limitations to use of infrared spectroscopy for rapid 
determination of carbon-nitrogen and wood density for tropical species, 2014, 
http://dx.doi.org/10.34725/DVN/24522, World Agroforestry (ICRAF), V2.
[66] M.S. Przybylska, C. Violle, D. Vile, J.F. Scheepens, B. Lacombe, X. Le Roux, 

et al., AraDiv: a dataset of functional traits and leaf hyperspectral reflectance 
of Arabidopsis thaliana, Sci. Data 10 (2023) 314, http://dx.doi.org/10.1038/
s41597-023-02189-w.
[67] A. Bagnall, J. Lines, W. Vickers, E. Keogh, The UEA & UCR time se-

ries classification repository, 2019, Dataset of beef samples. https://www.
timeseriesclassification.com/description.php?Dataset=Beef.
[68] O. Al-Jowder, E.K. Kemsley, R.H. Wilson, Mid-infrared spectroscopy and authen-

ticity problems in selected meats: a feasibility study, Food Chem. 59 (2) (1997) 
195–201, http://dx.doi.org/10.1016/S0308-8146(96)00289-0.
[69] D. Pelliccia, Analysis of ground coffee by NIR spectroscopy [dataset], 2022, 

https://nirpyresearch.com/analysis-ground-coffee-nir-spectroscopy/.
[70] A. Bagnall, J. Lines, W. Vickers, E. Keogh, The UEA & UCR time series 

classification repository, 2019, Dataset of coffee species samples, https://www.
timeseriesclassification.com/description.php?Dataset=Coffee.
[71] R. Briandet, E.K. Kemsley, R.H. Wilson, Discrimination of Arabica and Robusta 

in instant coffee by Fourier transform infrared spectroscopy and chemometrics, 
J. Agricult. Food Chem. 44 (1) (1996) 170–174, http://dx.doi.org/10.1021/
jf950305a.
[72] A. Bagnall, J. Lines, W. Vickers, E. Keogh, The UEA & UCR time series 

classification repository, 2019, Dataset of strawberry purees samples, https:
//www.timeseriesclassification.com/description.php?Dataset=Strawberry.

17 
```

## PDF Page 018

```text
R. Reiter et al.

[73] J.K. Holland, E.K. Kemsley, R.H. Wilson, Use of Fourier transform infrared 

spectroscopy and partial least squares regression for the detection of adulteration 
of strawberry purées, J. Sci. Food Agric. 76 (2) (1998) 263–269, http://dx.doi.
org/10.1002/(SICI)1097-0010(199802)76:2<263::AID-JSFA943>3.0.CO;2-F.
[74] M.F. Maia, M. Kapulu, M. Muthui, M.G. Wagah, H.M. Fergusson, F.E. Dowell, F. 

Baldini, L. Ranford-Cartwright, Replication data for: Near infrared spectra and 
calibration for detection of malaria infection in anopheles gambiae (Keele strain), 
2018, http://dx.doi.org/10.7910/DVN/YD34OX, Harvard Dataverse, V1.
[75] D. Pelliccia, Detecting lactose in milk by NIR spectroscopy [dataset], 2022, 

https://nirpyresearch.com/detecting-lactose-milk-spectroscopy/.
[76] S. Bazan, E. Baby, D. Bastianelli, L. Bonnal, M. Lesnoff, C. Loup, J. Mersni, 

Near-infrared spectra of herbarium accessions of pistacia leaves, 2025, http:
//dx.doi.org/10.18167/DVN1/J1TZZN, CIRAD Dataverse, V1.
[77] G. Beurier, D. Cornet, L. Rouan, nirs4all-datasets: A citable, reproducible bank of 

raw nirs reference datasets, 2026, Software, version 0.3.0, https://github.com/
GBeurier/nirs4all-datasets.
[78] J. Demšar, Statistical comparisons of classifiers over multiple data sets, J. Mach. 

Learn. Res. 7 (2006) 1–30.
[79] R.K.H. Galvão, M.C.U. Araujo, G.E. José, M.J.C. Pontes, E.C. Silva, T.C.B. 

Saldanha, A method for calibration and validation subset partitioning, Talanta 
67 (4) (2005) 736–740, http://dx.doi.org/10.1016/j.talanta.2005.03.025.
[80] M. Barker, W. Rayens, Partial least squares for discrimination, J. Chemom. 17 

(3) (2003) 166–173, http://dx.doi.org/10.1002/cem.785.
[81] P.H. Eilers, H.F. Boelens, Baseline correction with asymmetric least squares 

smoothing, 2005.
[82] S. Wold, K. Esbensen, P. Geladi, Principal component analysis, Chemometr. 

Intell. Lab. Syst. 2 (1) (1987) 37–52, http://dx.doi.org/10.1016/0169-7439(87)
80084-9, proceedings of the Multivariate Statistical Workshop for Geologists and 
Geochemists.
[83] S. Wold, H. Antti, F. Lindgren, J. Öhman, Orthogonal signal correction of 

near-infrared spectra, Chemometr. Intell. Lab. Syst. 44 (1) (1998) 175–185, 
http://dx.doi.org/10.1016/S0169-7439(98)00109-9.
[84] S. Mallat, A theory for multiresolution signal decomposition: the wavelet 

representation, IEEE Trans. Pattern Anal. Mach. Intell. 11 (7) (1989) 674–693, 
http://dx.doi.org/10.1109/34.192463.
[85] T. Akiba, S. Sano, T. Yanase, T. Ohta, M. Koyama, Optuna: A Next-generation 

Hyperparameter Optimization Framework, in: Proceedings of the 25th ACM 
SIGKDD International Conference on Knowledge Discovery & Data Mining, 
KDD’19, Association for Computing Machinery, New York, NY, USA, 2019, pp. 
2623–2631, http://dx.doi.org/10.1145/3292500.3330701.

Analytica Chimica Acta 1431 (2027) 346549 

[86] J. Bergstra, R. Bardenet, Y. Bengio, B. Kégl, Algorithms for hyper-parameter 

optimization, in: J. Shawe-Taylor, R. Zemel, P. Bartlett, F. Pereira, K. Weinberger 
(Eds.), Advances in Neural Information Processing Systems, Vol. 24, Curran As-
sociates, Inc., 2011, pp. 2546–2554, URL https://proceedings.neurips.cc/paper_
files/paper/2011/file/86e8f7ab32cfd12577bc2619bc635690-Paper.pdf.
[87] T. Wang, Y. Zheng, L. Xu, Y.-H. Yun, Comprehensive comparison on different 

wavelength selection methods using several near-infrared spectral datasets with 
different dimensionalities, Spectrochim. Acta A 331 (2025) 125767, http://dx.
doi.org/10.1016/j.saa.2025.125767.
[88] H. Hotelling, The Generalization of Student’s Ratio, Springer New York, New 

York, NY, 1992, pp. 54–65, http://dx.doi.org/10.1007/978-1-4612-0919-5_4.
[89] V. Kuleshov, N. Fenner, S. Ermon, Accurate uncertainties for deep learning 

using calibrated regression, in: Proceedings of the 35th International Conference 
on Machine Learning, ICML, in: Proceedings of Machine Learning Research, 
vol. 80, PMLR, 2018, pp. 2796–2804, URL https://proceedings.mlr.press/v80/
kuleshov18a.html.
[90] T. Gneiting, A.E. Raftery, Strictly proper scoring rules, prediction, and estimation, 

J. Amer. Statist. Assoc. 102 (477) (2007) 359–378, http://dx.doi.org/10.1198/
016214506000001437.
[91] F. Wilcoxon, Individual comparisons by ranking methods, Biom. Bull. 1 (6) 

(1945) 80–83, http://dx.doi.org/10.2307/3001968.
[92] M. Friedman, The use of ranks to avoid the assumption of normality implicit 

in the analysis of variance, J. Amer. Statist. Assoc. 32 (200) (1937) 675–701, 
http://dx.doi.org/10.1080/01621459.1937.10503522.
[93] P.B. Nemenyi, Distribution-Free Multiple Comparisons (Ph.D. thesis), 1963.
[94] A. Benavoli, G. Corani, F. Mangili, Should we really use post-hoc tests based 

on mean-ranks? J. Mach. Learn. Res. 17 (5) (2016) 1–10, URL https://jmlr.org/
papers/v17/benavoli16a.html.
[95] S. Holm, A simple sequentially rejective multiple test procedure, Scand. J. Stat. 

6 (2) (1979) 65–70, URL https://www.jstor.org/stable/4615733.
[96] G. Beurier, D. Cornet, L. Rouan, NIRS4ALL: Open spectroscopy for everyone, 

2026, Software, version 0.9.0, https://github.com/GBeurier/nirs4all.
[97] G. Beurier, R. Reiter, C. Noûs, L. Rouan, D. Cornet, Reframing preprocessing 

selection as model-internal calibration in near-infrared spectroscopy: A large-
scale benchmark of operator-adaptive PLS and Ridge models, 2026, arXiv:2605.
13587. URL https://arxiv.org/abs/2605.13587.
[98] L. Grinsztajn, K. Flöge, O. Key, F. Birkel, P. Jund, B. Roof, M. Manium, S.B. 

Hoo, M. Bühler, A. Garg, D. Safaric, J. Robertson, B. Jäger, S. Alessi, A. Hayler, 
V. Moroshan, L. Purucker, P. Singer, A. Arazi, J. Siems, J.H. Metzen, G. Grab, 
N. Erickson, S. Guo, E. Kalfon, S. Bing, D. Salinas, C. Cornu, L.C. Wehrhahn, D. 
Kriuchkova, K. Kaya, L. Sidhoum, M. Salmon, J. Chen, M. Hulsebos, Y. LeCun, S. 
Müller, B. Schölkopf, S. Gambhir, N. Hollmann, F. Hutter, TabPFN-3: Technical 
report, 2026, arXiv:2605.13986.

18 
```
