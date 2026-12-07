---
paper_id: "LIT-127"
original_filename: "2026 Instrument-shift-informed source-domain augmentation for calibration transfer in near-infrared spectroscopy.pdf"
original_relative_path: "papers/2026 Instrument-shift-informed source-domain augmentation for calibration transfer in near-infrared spectroscopy.pdf"
original_pdf_sha256: "5d0c065fe3c1cae4eceb351ec847837832c22e6a1bee5e9b111c5efd50291494"
title: "Instrument-shift-informed source-domain augmentation for calibration transfer in near-infrared spectroscopy"
authors: "Ren, Taozhang and Yu, Panpan and Ji, Feng"
year: 2026
journal_or_conference: "Chemometrics and Intelligent Laboratory Systems"
doi: "10.1016/j.chemolab.2026.105901"
pdf_page_count: 10
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Contents lists available at ScienceDirect

Chemometrics and Intelligent Laboratory Systems

journal homepage: www.elsevier.com/locate/chemometrics

Instrument-shift-informed source-domain augmentation for calibration 
transfer in near-infrared spectroscopy

Taozhang Ren, Panpan Yu, Feng Ji *

Anhui Province Key Laboratory of Measuring Theory and Precision Instrument, School of Instrument Science and Opto-Electronics Engineering, Hefei University of 
Technology, Hefei, Anhui, 230009, China

A R T I C L E I N F O

A B S T R A C T

Differences in instrumental response can degrade a calibration model when it is transferred to another instru­
ment. We propose instrument-shift-informed source-domain augmentation (ISSA), which uses a limited number 
of paired spectra to adapt a source calibration model without target-domain reference values during transfer-set 
construction, parameter selection, or model fitting. Source-space PCA-KS preselects M candidates for paired 
measurement, and unlabeled screening retains K representative inter-instrument differences. Scaled convex 
perturbations generated from these differences augment the source spectra used to train a partial least squares 
regression model. ISSA was evaluated on the Corn, Tablet, and Wheat datasets across 10 transfer directions and 
six budgets (K = 5–30; M = 7–38). It reduced validation RMSE relative to direct application of the source model 
in all 60 direction–budget combinations, with a mean reduction of 73.3%. Thus, ISSA improved cross-instrument 
prediction under the pointwise-aligned, limited-pair conditions studied here without correcting target spectra at 
prediction time.

Keywords:
Near-infrared spectroscopy
Calibration transfer
Source-domain augmentation
Instrument-induced spectral variation
Partial least squares regression

1. Introduction

Near-infrared (NIR) spectroscopy offers rapid analysis, nondestruc­
tive measurement, low operating cost, and straightforward online 
deployment. It has therefore been widely used in agricultural product 
quality assessment, pharmaceutical analysis, food quality control, and 
process analytical technology (PAT) [1]. In practical applications, NIR 
spectra are commonly analyzed using chemometric methods, such as 
partial least squares regression (PLSR), to establish quantitative re­
lationships between spectral information and target properties [2]. 
However, multivariate calibration models generally assume that the 
calibration and prediction data follow the same or similar distributions. 
When this assumption is violated, a model that performs well on 
source-domain calibration data may exhibit substantially degraded 
predictive performance under new measurement conditions [3,4].

In laboratory-scale studies, calibration models are typically devel­
oped and applied on a single spectrometer. However, practical deploy­
ment often requires model reuse across instruments, measurement 
conditions, and instrument states. Even for the same set of samples, 
differences in optical configuration, detector response, wavelength 
calibration accuracy, and measurement environment can introduce 

* Corresponding author.
E-mail address: jifeng@hfut.edu.cn (F. Ji). 

baseline shifts, wavelength misalignments, intensity fluctuations, and 
noise differences. These spectral differences generally do not reflect 
changes in sample chemical composition. However, they change the 
distribution of the spectral features used by the model and thereby 
reduce the applicability of a source-instrument calibration model to 
target-instrument spectra [3,4]. Therefore, reusing models across in­
struments without collecting large calibration sets or measuring addi­
tional reference values remains a key challenge in the practical 
deployment of NIR spectroscopy.

Calibration transfer refers to a set of chemometric strategies for 
addressing this problem. Its primary objective is to reduce the effects of 
instrumental differences on the predictive performance of a source- 
instrument calibration model while minimizing the cost of recalibra­
tion. Existing calibration transfer methods can be broadly categorized 
into spectral standardization, calibration-model adjustment, and inter­
domain distribution alignment. For example, direct standardization (DS) 
and its extension, piecewise direct standardization (PDS), standardize 
spectra by estimating global or local transformations from the target- 
instrument response to the source-instrument response [5]. Spectral 
space transformation (SST) constructs source and target spectral spaces 
using paired transfer samples. The transformation between these spaces 

https://doi.org/10.1016/j.chemolab.2026.105901
Received 9 July 2026; Received in revised form 17 August 2026; Accepted 7 September 2026  

Available online 9 September 2026 
0169-7439/© 2026 Elsevier B.V. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Fig. 1. Five-stage ISSA workflow. The workflow proceeds through transfer-sample selection, PCA of paired differences, perturbation generation, augmentation and 
PLSR training, and prediction on the target instrument. The current M-to-K qualification and source-domain parameter-selection constraints are incorporated within 
these stages; target-validation labels are used only for final evaluation.

is then used to reduce spectral differences caused by changes in in­
struments or measurement conditions [6]. More recently, domain 
adaptation (DA) has been introduced into spectral multivariate cali­
bration. 
DA-based 
methods 
improve 
model 
adaptability 
to 
target-domain spectra by learning domain-invariant latent variables or 
reducing distributional differences between the source and target do­
mains 
[7–9]. 
Calibration-model 
coefficient 
correction 
and 
spectral-variable selection based on stable inter-instrument responses 
have also been used to facilitate calibration-model transfer [10–13]. 
Calibration transfer has further been investigated for on-site analysis 
using benchtop and miniaturized NIR spectrometers, indicating that 
cross-platform calibration-model transfer remains a practical require­
ment for miniaturized instruments [14].

Spectral standardization methods such as PDS and SST depend on 
how well the paired transfer samples represent the inter-instrument 
spectral differences. They also rely on the stability of the estimated 
target-to-source mapping or spectral spaces [5,6]. Because ISSA com­
putes paired differences variable by variable, it assumes that source and 
target spectra share a common, pointwise-aligned wavelength grid. 
Wavelength truncation and interpolation or resampling can establish 
such a grid when the instruments have an overlapping physical range; 
without a meaningful common range, ISSA is not applicable. When only 
a few paired transfer samples are available or when their coverage is 
limited, the information available for estimating the target-to-source 
spectral transformation is correspondingly limited. Although DA 
methods do not necessarily require paired samples, their performance 
remains affected by estimates of the source- and target-domain distri­
butions, alignment constraints, and parameter-selection strategies. 
When reference values for target-domain samples are excluded from 
training and parameter tuning, unsupervised spectral criteria cannot be 
directly equated with final regression performance. Therefore, a cali­
bration transfer strategy that improves model robustness during 
training, without correcting target spectra before prediction, warrants 
further investigation. This setting is particularly relevant when paired 
transfer samples are scarce and reference values for target-domain 
validation samples are reserved exclusively for final evaluation.

From the perspective of improving robustness during training, NIR 
calibration transfer can be reformulated as the adaptation of a source- 
domain model to variations in target-instrument response. Conven­
tional spectral standardization methods usually use a small number of 
paired transfer samples to estimate a spectral transformation from the 
target instrument to the source instrument. The stability of this trans­
formation may be compromised when transfer samples are few or pro­
vide inadequate coverage. In contrast, this study uses observed 
differences in instrumental response to expand the source-domain dis­
tribution during training. The resulting calibration model is expected to 
be more adaptable to variations in target-instrument response. This 
concept was inspired by the domain randomization paradigm in ma­
chine learning, which reduces dependence on precise modeling of the 
target-domain conditions by broadening the training distribution [15]. 
However, NIR calibration transfer differs substantially from conven­
tional domain randomization. Whereas domain randomization typically 

uses a simulator to generate diverse environments, NIR applications 
provide only limited information about instrument-related spectral 
variation from a small number of paired transfer spectra. Therefore, 
such variation should be sampled under explicit structural constraints. 
Constrained spectral perturbations are generated within the observed 
structure of inter-instrument differences to provide structured 
source-domain augmentation suitable for settings with limited paired 
transfer samples.

This study proposes an instrument-shift-informed source-domain 
augmentation (ISSA) method for calibration transfer. Reference values 
for target-domain validation samples are excluded from transfer-set 
construction, training, and parameter selection. ISSA first constructs a 
matrix of inter-instrument spectral differences from a small number of 
paired transfer spectra. Principal component analysis (PCA) is then used 
to characterize the structure of these differences, and spectral pertur­
bations constrained by the retained observed differences are generated 
and added to the source-domain calibration spectra to construct an 
augmented training set. Finally, a PLSR model is trained on the 
augmented source-domain data for quantitative prediction on the target 
instrument. The principal contribution of ISSA is that it uses information 
about instrument-induced spectral differences from paired transfer 
spectra to augment source-domain samples. This approach improves 
model adaptability to variations in target-instrument response during 
training and does not require transformation of each target-instrument 
spectrum before prediction. ISSA was evaluated on three publicly 
available NIR datasets, namely Corn, Tablet, and Wheat, and compared 
with PDS, SST, and domain-invariant partial least squares regression (di- 
PLS). These experiments assessed the feasibility of source-domain 
augmentation for calibration transfer when only a small number of 
paired transfer samples are available.

2. Theory and methods

2.1. Notation

Let Xs ∈Rns×p denote the source-instrument calibration spectral 
matrix and ys ∈Rns its corresponding reference-value vector. For a 
paired-measurement budget M, we first preselect M candidate samples 
in the source space and measure them on the target instrument; their 
index set is denoted by JM, with |JM| = M. After unlabeled quality con­
trol and difference-space coverage selection, the retained index set is 
IK ⊆JM, with |IK| = K ≤M. The paired source and target spectra indexed 

s 
and X(K)

by IK are denoted by X(K)

t
, respectively. The held-out target- 
instrument validation matrix and its reference-value vector are denoted 
by Xt,val ∈Rnv×p and yt,val ∈Rnv, respectively. 

Δ(K) = X(K)

t
−X(K)

s .
(1) 

At each budget, transfer-set construction accesses only the paired 
spectra indexed by JM. The held-out target-validation spectra and their 
reference values are excluded from transfer-set construction, model se­
lection, and fitting, and are used only for final prediction and 

2 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

performance evaluation. The augmented source-domain calibration 

spectral matrix and reference-value vector are denoted by ̃Xs and ̃ys, 
respectively.

2.2. Method overview

ISSA comprises three stages: transfer-set construction, modeling of 
inter-instrument spectral differences, and source-domain augmentation. 
Using a limited set of paired transfer spectra, ISSA estimates the struc­
ture of instrument-induced spectral variation. First, source-space PCA- 
KS preselects M candidates for paired measurement; after measurement, 
unlabeled quality control and difference-space coverage retain K pairs. 

Second, the retained paired spectra define Δ(K), and PCA characterizes 
its directions and ranges for quality control and difference-space 
coverage. Third, scaled convex perturbations generated from the 
retained differences broaden the source-domain spectral distribution, 
while source-domain cross-validation selects the augmentation settings. 
Because paired differences are computed pointwise, source and target 
spectra must share aligned wavelength coordinates. Fig. 1 summarizes 
this workflow in five stages: transfer-sample selection, PCA of paired 
differences, perturbation generation, augmentation and PLSR training, 
and prediction on the target instrument. The target-validation reference 
values are used only for final evaluation.

2.3. Transfer-set construction

Calibration candidates were ordered using only source spectra. After 
autoscaling, PCA retained the minimum number of components 
explaining 99% of variance, and Kennard–Stone sampling [16] gener­
ated a fixed nested ordering.

For the prespecified experimental grid K = 5, 10, 15, 20, 25, and 30, 
the paired-measurement budget was M = ⌈1.25K⌉, giving M = 7, 13, 19,
25, 32, and 38. This rule provides a selection margin and was not 
optimized against target-validation performance. The source-space 
ordering defines the measured prefix JM; target-instrument spectra are 
extracted only for these measured candidates after source-space selec­
tion. Selecting directly from the complete difference space would 
require target measurements for the entire calibration pool and defeat 
the limited-measurement objective; difference-space screening and 
retention therefore operate only within the M measured candidates.

For each measured pair, the target-minus-source difference was 
evaluated by leave-one-out PCA reconstruction of the other measured 
differences. The log orthogonal residual was standardized by the median 
absolute deviation, and an unretained candidate was excluded when its 
one-sided modified z-score exceeded 3.5 [17]. This rule flags geometric 
inconsistency rather than proving measurement error. Previously 
retained pairs remained protected as the measured pool expanded.

Eligible differences were represented by standardized PCA scores 
using the same 99% variance rule. KS selected the initial five pairs, and 
Euclidean maximin additions produced nested retained sets at larger 
budgets. All transfer methods used the same retained indices. If fewer 
than K candidates remained eligible, the budget was considered infea­
sible; this did not occur in the evaluated matrix.

The experimental values of K define a prespecified sensitivity grid 
rather than a universal optimum. For deployment, the maximum 
affordable paired-measurement cost and an independent target- 
instrument quality-control criterion should be specified prospectively; 
nested candidates can then be acquired until the smallest retained K 
meeting that criterion is reached. If no retained set within the available 
M meets the criterion, the transfer should not be accepted without 
additional paired measurements or protocol reassessment.

2.4. Modeling inter-instrument spectral differences

Let δi ∈Rp denote the difference vector in row i of Δ(K), where i = 1,

…, K. With a limited number of paired transfer samples, the inter- 
instrument spectral differences can be approximated by a few prin­

cipal directions of variation. Accordingly, PCA was applied to Δ(K): 

Δ(K) = 1KμT + TPT + E.
(2) 

Here, μ ∈Rp is the mean difference vector, P ∈Rp×r is the loading ma­
trix, and its column pj gives the jth principal direction of inter- 

instrument spectral variation. The matrices T ∈RK×r and E contain 
the PCA scores and residuals, respectively, and r denotes the number of 
retained principal components. ISSA retained the components that 
cumulatively explained 99% of the variance of the spectral differences. 
This 99% threshold was a prespecified high-coverage rule for source- 
space ordering, paired-difference quality control, and difference-space 
coverage; it was not optimized against target-validation performance. 
In the revised protocol, these PCA coordinates were not used to define an 
independently sampled perturbation envelope.

2.5. Structure-constrained generation of spectral perturbations

Spectral perturbations representing instrument-induced variation 
were generated as scaled convex combinations of retained paired dif­
ferences. For each shifted training copy, two retained difference vectors 
were sampled independently with replacement, and a convex combi­
nation was formed: 

[

]

δ∗= s

uδi + (1 −u)δj

, u ∼U(0, 1).
(3) 

The retained indices i and j are sampled with replacement. The scale s 
controls shift magnitude and is selected from the prespecified grid 
described below. Each source spectrum has m = 20 training copies: a 
fraction a remains unshifted, and the others receive independently 
generated shifts from Eq. (3). All copies retain the source reference 
value, assuming that the added difference changes instrument response 
rather than sample composition.

2.6. Source-domain augmentation and PLSR calibration

The PLSR latent-variable count was selected on the original source 
calibration set by 10-fold cross-validation (CV) with the one-standard- 
error rule [18] and then fixed after augmentation. For each direction 
and K, fixed five-fold source-domain CV augmented only the training 
folds. The candidate grids were a ∈{0, 0.25, 0.50, 0.75} and s ∈{0.75,
1.00, 1.25}. The total copy count m = 20 was fixed to equalize 
augmented training size and randomization exposure across directions 
and budgets; it was not selected using target-domain performance.

For each direction and K, a setting was source-feasible when its mean 
RMSE did not exceed the unaugmented source-CV mean plus one stan­
dard error: 

RMSECV(a, s) ≤RMSECV,source + SECV,source.
(4) 

Admissible settings were ranked by leave-one-pair-out agreement 
between each observed difference and the effective mean augmentation 
shift, again using a one-standard-error rule. Ties favored greater source 
anchoring and then a scale closer to one. If no setting passed Eq. (4), the 
same ranking was applied within the one-standard-error region around 
the lowest source-CV RMSE. This fallback occurred in 8 of 60 cells.

After (a, s) was frozen, each source-domain calibration spectrum xs 
was combined with its generated perturbations, ̃ xs = xs + δ∗. All 

resulting spectra were assembled into ̃Xs, and each augmented spectrum 
retained the reference value of its corresponding source-domain sample. 

(̃

)

was used to fit the PLSR calibration model 
with the preselected latent-variable count. The model was applied 
directly to Xt,val without target-spectrum correction. The target- 
validation reference values were used only once, to calculate the final 
RMSE, R2, and RPD.

The augmented set 

Xs,̃ ys

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Table 1 
Overview of the datasets and transfer directions.

Dataset
Number of samples
Wavelength variables
Predicted property
Source instrument
Target instrument(s)
Number of transfer directions

Corn
80
700
Oil content
m5
mp5, mp6
2
Tablet
642
597
API content
instrument1
instrument2
1
Wheat
248
741
Protein content
instrument1
instrument2–8
7

3. Datasets and experimental protocol

3.1. Datasets

3.1.1. Corn dataset
The Corn dataset contains spectra of 80 corn samples measured on 
three NIR spectrometers, designated m5, mp5, and mp6. The wave­
length range is 1100–2498 nm at 2 nm intervals, yielding 700 variables. 
Oil content was used as the property of interest. The m5 spectrometer 
was the source instrument, and m5→mp5 and m5→mp6 were evaluated 
as the two calibration transfer directions. The dataset is publicly avail­
able at http://software.eigenvector.com/Data/Corn/index.html.

3.1.2. Tablet dataset
The Tablet dataset contains spectra of pharmaceutical tablets 
measured on two FOSS NIR spectrometers, instrument1 and instru­
ment2. In this study, 597 variables over the range of 600–1792 nm were 
retained, and active pharmaceutical ingredient (API) content was used 
as the property of interest. Following the outlier-exclusion procedure 
described in the literature accompanying the dataset, 642 paired sam­
ples were retained. The instrument1→instrument2 direction was eval­
uated. The dataset is publicly available at https://www.eigenvector.co 
m/data/tablets/index.html.

3.1.3. Wheat dataset
The Wheat dataset originated from the 2016 International Diffuse 
Reflectance Conference (IDRC) Software Shoot-Out [19]. It contains 
spectra of 248 wheat samples measured on eight NIR spectrometers, 
instrument1–instrument8. A common spectral range of 730–1100 nm, 
comprising 741 variables, was retained for all instruments. Protein 
content was used as the property of interest, and seven calibration 
transfer 
directions, 
from 
instrument1→instrument2 
to 
instru­
ment1→instrument8, were evaluated. The dataset is publicly available 
at 
https://www.cnirs.org/content.aspx?page_id=22&club_id=40974 
6&module_id=239453. An overview of the three datasets and transfer 
directions is provided in Table 1.

3.2. Spectral preprocessing and data partitioning

After restricting the wavelength ranges and aligning samples across 
instruments, no additional spectral preprocessing was applied in the 
main experiments. Specifically, standard normal variate (SNV) correc­
tion, multiplicative scatter correction (MSC), Savitzky–Golay smooth­
ing, derivative preprocessing, and global autoscaling were not applied. 
This design isolated the effects of the calibration transfer methods and 
preserved a consistent definition of inter-instrument spectral differences 

Δ(K) = X(K)

t
−X(K)

s
. Inter-instrument spectral differences were calculated 
from wavelength-aligned raw absorbance spectra, and PDS, SST, and 
ISSA received identical inputs. NAR-Δ also used the same aligned raw 
inputs in the main comparison. PLSR was used to construct multivariate 
calibration models for quantitative prediction of the target property. As 
required by the algorithm, di-PLS separately mean-centered the source- 
domain calibration spectra and paired transfer spectra. Variable-wise 
standardization of the source-instrument spectra was used only for 
source-space PCA-KS ordering and not for model construction. Stan­
dardized PCA scores were used only for difference-space screening and 
coverage selection. These selection-only transformations did not alter 
spectra used for model construction. Thus, all methods used the same 

wavelength ranges, samples, and preprocessing protocol. At each K, all 
methods also used the same qualified pairs.

Each dataset was partitioned using a KS spectral split based on the 
source-instrument spectra, with an approximately 4:1 calibration-to- 
validation ratio. The calibration set was used to train the source- 
domain PLSR model and served as the candidate pool for transfer sam­
ples. The validation set was excluded from this pool and from model 
fitting, parameter selection, and tuning, and was used only to calculate 
the final root-mean-square error (RMSE), coefficient of determination 
(R2), and residual predictive deviation (RPD) values. The calibration/ 
validation sample counts were 64/16 for Corn, 513/129 for Tablet, and 
198/50 for Wheat.

3.3. Evaluation metrics, transfer budgets, and statistical analysis

We prespecified K ∈{5, 10, 15, 20, 25, 30} and M = ⌈1.25K⌉. These 
values form a sensitivity grid rather than an estimated optimum. 
Acquisition and retained sets were nested, and all methods used iden­
tical retained indices at each direction and K.

Two baselines were defined for each transfer direction. The Source 
baseline denotes the source-instrument validation RMSE obtained from 
a PLSR model fitted to the source-instrument calibration set and repre­
sents within-instrument predictive performance. The Direct baseline 
denotes the target-instrument validation RMSE obtained by applying the 
same model without calibration transfer and serves as the no-transfer 
reference. Improvement relative to the Direct baseline was calculated 
as follows: 

Δ% = RMSEDirect −RMSEmethod

× 100%.
(5) 

RMSEDirect

Robustness was summarized by failures above Direct, lowest-error 
cells, RMSE/Source, and across-budget RMSE variation. Improvement 
was analyzed by a mixed model with Method, categorical K, their 
interaction, and a random intercept for transfer direction. Because re­
siduals were non-normal, direction-level mean log(RMSE /Direct) values 
were also compared by Friedman and Holm-corrected paired Wilcoxon 
tests. These analyses describe the fixed result matrix and do not include 
uncertainty from alternative splits or datasets.

3.4. Comparative methods and experimental configuration

PDS, SST, and di-PLS represented conventional transfer approaches 
[5–7], and NAR-Δ was the primary paired-difference comparator [20,
21]. Their parameters were selected using source data or unlabeled 
paired spectra, according to each method. ISSA used the grids stated in 
Section 2.6, and the augmentation factor m = 20 was fixed before the 
experiments. No method used target-validation labels for pair qualifi­
cation or hyperparameter selection.

A targeted residual PDS–ISSA analysis, outside the five-method 
ranking, tested whether PDS preprocessing complemented augmenta­
tion. PDS was fitted with the same K pairs, and ISSA used their post-PDS 
residual differences. The same PDS mapping transformed target- 
validation spectra before prediction. Target labels remained reserved 
for final metrics.

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Dataset | Number of samples | Wavelength variables | Predicted property | Source instrument | Target instrument(s) | Number of transfer directions |
| --- | --- | --- | --- | --- | --- | --- |
| Corn | 80 | 700 | Oil content | m5 | mp5, mp6 | 2 |
| Tablet | 642 | 597 | API content | instrument1 | instrument2 | 1 |
| Wheat | 248 | 741 | Protein content | instrument1 | instrument2–8 | 7 |

## PDF Page 005

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Fig. 2. Validation-set RMSE as a function of the number of retained paired samples for ISSA, NAR-Δ, PDS, di-PLS, and SST on the two Corn transfer directions. Panels 
(a) and (b) correspond to m5→mp5 and m5→mp6, respectively. All methods used the same qualified retained pairs. Dotted lines indicate Source, and dashed lines 
indicate Direct.

Fig. 3. Validation-set RMSE as a function of the number of retained paired samples for ISSA, NAR-Δ, PDS, di-PLS, and SST on the Tablet dataset. All methods used the 
same qualified retained pairs. Dotted lines indicate Source, and dashed lines indicate Direct.

4. Results and discussion

4.1. Corn dataset

The Corn dataset included two transfer directions, m5→mp5 and 
m5→mp6. When the source-instrument PLSR model developed on m5 
was directly applied to the target-instrument spectra, the Direct RMSE 
values were 0.3905 and 0.4245, respectively. These values were 
approximately 6.66 and 7.23 times the Source RMSE of 0.0587. Fig. 2
shows the validation-set RMSE values of each method at K = 5–30 for 
the two transfer directions. The corresponding paired-measurement 
budgets were M = 7,13,19,25,32,38.

ISSA produced lower RMSE values than the Direct baseline in all 12 
direction–budget combinations, with a mean relative improvement of 
77.1%. For m5→mp6 at K = 20, ISSA achieved an RMSE of 0.0738, 

compared with the Source RMSE of 0.0587, with R2 = 0.866 and 
RPD = 2.73. At K = 5, di-PLS achieved the lowest error in both di­
rections, suggesting that the PCA model may not sufficiently charac­
terize the inter-instrument differences when only a few paired transfer 
spectra are available. As K increased, ISSA approached the Source 
baseline in both directions. This result suggests that PCA-KS sample 
selection provided reasonable coverage of the dominant differences 
between the two instruments in the Corn dataset. Across the 12 com­
binations, the lowest-RMSE counts were 2 for ISSA, 2 for NAR-Δ, 3 for 
PDS, 5 for di-PLS, and 0 for SST. Thus, the consistent improvement 
relative to Direct did not imply a universal lowest-error method.

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Fig. 4. Validation-set RMSE as a function of the number of retained paired samples for ISSA, NAR-Δ, PDS, di-PLS, and SST for the seven transfer directions in the 
Wheat dataset. The corresponding paired-measurement budgets were M = 7,13, 19, 25,32, 38. All methods share the qualified retained pairs. All panels use linear 
RMSE axes.

4.2. Tablet dataset

The Tablet dataset involved a single transfer direction, instru­
ment1→instrument2. The Direct RMSE was 10.8940, approximately 
4.82 times the Source RMSE of 2.2604. Fig. 3 shows the RMSE curves of 
the methods across retained paired-sample budgets of K = 5–30, cor­
responding to M = 7, 13, 19, 25, 32, 38 paired measurements. At K = 5, 
10, and 15, PDS consistently achieved the lowest RMSE. This result 
suggests that the spectral transformation between these two instruments 
of the same type could be estimated effectively from a small number of 
transfer samples. ISSA achieved the lowest RMSE values at K = 20 and 
K = 30, with values of 2.9426 and 3.0731, respectively. At K = 25, 
NAR-Δ was marginally lower than ISSA, with RMSE values of 3.2111 
and 3.2144, respectively. The Tablet results show that PDS was 
competitive at small transfer sample sizes. ISSA generally moved toward 
the Source baseline as the number of transfer samples increased, 
although the curve was not strictly monotonic, and did not exhibit the 
large error fluctuations observed for di-PLS.

4.3. Wheat dataset

The Wheat dataset represented the most challenging scenario 
examined in this study. It included seven target-instrument transfer di­
rections, from instrument1→instrument2 to instrument1→instrument8, 
and the original wavelength ranges differed among the instruments. 
Fig. 4 summarizes the RMSE values of ISSA, NAR-Δ, PDS, di-PLS, and 
SST at K = 5–30 for all seven directions. Across all 42 combinations of 
transfer direction and number of transfer samples, ISSA consistently 
produced lower RMSE values than the Direct baseline, achieved a mean 
relative improvement of 72.7%, and yielded the lowest RMSE in 21 

Table 2 
Overall performance and robustness across all 60 combinations of transfer di­
rection and number of transfer samples.

Metric
ISSA
NAR-Δ
PDS
di-PLS
SST

Number of combinations with 

25
19
6
7
3

the lowest RMSE

Number with RMSE 

0
0
7
19
0

exceeding Direct

Number at or below Source
10
3
0
0
0
Number with RMSE > 5 ×

0
0
5
7
1

Source

Mean improvement relative 

73.3%
71.2%
36.0%
29.3%
64.4%

to Direct

Median RMSE/Source
1.19
1.21
2.30
2.71
1.49
Worst RMSE/Source
2.44
2.37
8.21
9.06
5.30
Relative RMSE variation 

0.099
0.121
0.328
0.557
0.179

across budgets (mean CV; 
lower = more stable)

combinations. NAR-Δ achieved 70.4% and 16 lowest-error combina­
tions. For instrument1→instrument5 at K = 10, ISSA achieved an RMSE 
of 0.2087, compared with the Source RMSE of 0.2247, with R2 = 0.989 
and RPD = 9.75.

The Wheat results also illustrate the limits of applicability of source- 
domain augmentation. For instrument1→instrument6, NAR-Δ and di- 
PLS produced lower errors than ISSA at selected medium and large 
numbers of transfer samples, while SST was competitive in several cells. 
The revised acquisition and retention protocol separates measurement 
from retained-set construction. Source-space PCA-KS is used only to 
define the measured candidate pool, whereas unlabeled orthogonal- 
residual quality control and difference-space PCA-KS initialization fol­

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Metric | ISSA | NAR-Δ | PDS | di-PLS | SST |
| --- | --- | --- | --- | --- | --- |
| Number of combinations with | 25 | 19 | 6 | 7 | 3 |
| the lowest RMSE<br>Number with RMSE<br>exceeding Direct<br>Number at or below Source | 0<br>10 | 0<br>3 | 7<br>0 | 19<br>0 | 0<br>0 |
| Number with RMSE &gt; 5 × | 0 | 0 | 5 | 7 | 1 |
| Source |  |  |  |  |  |
| Mean improvement relative<br>to Direct<br>Median RMSE/Source | 73.3%<br>1.19 | 71.2%<br>1.21 | 36.0%<br>2.30 | 29.3%<br>2.71 | 64.4%<br>1.49 |
| Worst RMSE/Source | 2.44 | 2.37 | 8.21 | 9.06 | 5.30 |
| Relative RMSE variation | 0.099 | 0.121 | 0.328 | 0.557 | 0.179 |
| across budgets (mean CV;<br>lower = more stable) |  |  |  |  |  |

## PDF Page 007

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Fig. 5. Overall comparison of validation RMSE improvement relative to Direct. 
Each small circle represents the mean improvement for one transfer direction 
across the six K values (n = 10 direction-level units). Diamonds and error bars 
show the model-estimated marginal mean and 95% confidence interval for each 
method. The linear mixed model included Method, categorical K, and their 
interaction as fixed effects, with transfer direction as a random intercept; the 
likelihood-ratio test detected an overall Method effect (χ2

4 = 90.74, p < 0.001).

lowed by nested maximin additions determine the retained set. For 
instrument1→instrument5 and instrument1→instrument7, the revised 
ISSA RMSE decreased from 0.2746 to 0.2625 and from 0.2760 to 
0.2717, respectively, as K increased from 25 to 30. This behavior is 
consistent with using source-space coverage for acquisition and 
difference-space coverage for retention. The present results do not 
establish a universal K or guarantee monotonic improvement across 
instruments.

4.4. Overall performance and discussion

Table 2 summarizes the overall performance across all 60 combi­
nations of transfer direction and number of transfer samples. Under the 
current experimental settings, ISSA achieved the lowest RMSE in 25 
combinations, compared with 6 for PDS, 3 for SST, and 7 for di-PLS. 
NAR-Δ achieved the lowest RMSE in 19 combinations. The mean im­
provements relative to Direct were 73.3% for ISSA and 71.2% for NAR- 

Δ. For ISSA, the median RMSE/Source was 1.19, and its worst value was 
2.44. None of these 60 combinations yielded an ISSA RMSE exceeding 
the Direct baseline or five times the Source baseline. PDS yielded an 
RMSE exceeding the Direct baseline in 7 combinations, di-PLS in 19 
combinations, and SST in 0 combinations; NAR-Δ also had 0 Direct 
failures. Seven di-PLS combinations and one SST combination exceeded 
five times the Source baseline, whereas NAR-Δ had none. The worst 
RMSE/Source value for SST was 5.30. The mean coefficient of variation 
for ISSA across transfer sample sizes was 0.099, comparable to NAR-Δ 
(0.121) and SST (0.179) and lower than PDS (0.328) and di-PLS (0.557). 
NAR-Δ had a slightly lower worst RMSE/Source (2.37 versus 2.44), so 
no single robustness statistic established universal ISSA dominance.

We computed CV within each transfer direction from the six 
validation-set RMSE values at K = 5,10,15,20,25,30, then averaged the 
10 direction-level CVs. This descriptive metric captures relative RMSE 
variation with the transfer budget; it does not represent repeated- 
measurement uncertainty or define an optimal K. Lower values indi­
cate greater budget stability.

The mixed model detected Method, K, and interaction effects (all 
p < 0.001; Fig. 5 and Supplementary Table S4). The direction-level 
Friedman test also detected a method effect (p = 0.00159). After 
Holm correction, only ISSA versus di-PLS remained significant (pHolm =

0.039); ISSA was not significantly different from NAR-Δ, PDS, or SST. 
ISSA therefore showed the strongest descriptive combination of accu­
racy and budget stability, without establishing universal statistical su­
periority (see Fig. 6).

The protocol also distinguishes retained pairs from acquisition cost: 
K = 20 required M = 25 measurements and K = 30 required M = 38. 
Deployment should prespecify an affordable M and a predictive accep­
tance criterion evaluated on independent target-instrument quality- 
control samples, then use the smallest retained K that meets it. This 
study does not establish a universal threshold or optimal K.

Increasing the number of transfer samples did not necessarily lead to 
a monotonic reduction in RMSE. Coverage of the source spectral space is 
not equivalent to coverage of the space of spectral differences, and 
additional samples may introduce spectral differences that deviate from 
the dominant structure of the spectral differences. The corresponding 
generator ablation and parameter-sensitivity analyses are reported in 
Supplementary Fig. S5 and S6. They support the tested settings as 
working choices rather than universal optima.

Fig. 6. Robustness summary over 60 direction–budget cells. Panels report lowest-error cells, failures above Direct, worst RMSE/Source, and the mean within- 
direction relative RMSE variation across K (CV).

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Fig. 7. Internal behavior of ISSA at K = 20. Rows show one direction per dataset, selected by the largest Direct/Source RMSE within that dataset. (a) Mean paired 
shift and the first two difference-PC contributions; shaded regions mark dominant structured-mode intervals. (b) Source calibration, source-anchored ISSA training, 
and target-validation spectra in the final ISSA-PLSR coordinate; Rc is the augmented-to-target centroid gap divided by the source-to-target gap. (c) Source and ISSA 
wavelength-space regression coefficients with wavelength-wise paired-shift variability. All retained pairs and (a, s) settings match the main comparison. Target- 
validation reference values were not used in model fitting or internal diagnostics. Complete direction-level results are in Supplementary Table S3 and Fig. S2–S4.

4.5. How information control and source anchoring suppress high-budget 
instability

A staged diagnostic on Wheat instrument1→instrument5–7 at K = 25 
and 30 reduced mean RMSE from 0.6686 for an unanchored generator to 
0.4858 with scaled convex generation and to 0.2900 with a = 0.75. 
Contracting s to 0.75 further reduced it to 0.2616. This identifies source 
anchoring as the main stabilizer in these high-budget cells, with an 
additional benefit from scale contraction.

Across all 60 cells, direct resampling, scaled convex generation, and 
mean-shift augmentation improved on Direct by 73.35%, 73.27%, and 
71.59%, respectively (Supplementary Fig. S5). Their adjusted differ­
ences were not significant, indicating that observed instrument- 
difference information was the main source of gain. Sensitivity tests at 
K = 20 showed modest variation with copy count, PCA threshold, and 

seed (Supplementary Fig. S6). Varying m from 5 to 40 changed mean 
RMSE by at most 3.45% relative to m = 20; varying the PCA threshold 
from 95% to 99.5% changed it by at most 7.68%, and the largest seed 
standard deviation was 3.86% of mean RMSE. These results support the 
tested settings as working choices, not universal optima.

4.6. Relation to NAR-Δ and residual PDS–ISSA

NAR-Δ used the same retained differences as regression constraints 
rather than augmentation. It had slightly lower mean improvement and 
greater relative RMSE variation across budgets than ISSA, but a 
marginally better worst-case RMSE/Source; their adjusted contrast was 
not significant. It therefore remains the principal comparator.

Residual PDS–ISSA improved on PDS in 44 of 60 cells but on ISSA in 
only 19. Its benefit was concentrated in Corn and Tablet, whereas seven 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

Wheat cells exceeded Direct. Performance closely followed the initial 
PDS stage (rs = 0.977 across cells), showing that residual augmentation 
did not reliably rescue a poor PDS mapping. The sequence is therefore an 
instrument-pair-specific option rather than a default method 
(Supplementary Fig. S1 and Table S1–S2).

4.7. Internal behavior of ISSA

At K = 20, ISSA reduced three measures of prediction sensitivity to 
paired shifts in all 10 directions, with median ISSA-to-Source ratios of 
0.009, 0.687, and 0.121 (Fig. 7 and Supplementary Table S3). The 
augmented training centroid also moved closer to the target centroid in 
every direction. These diagnostics indicate target-directed adaptation 
and reduced sensitivity to measured shifts.

However, only 2 of the 10 models reached Source-level RMSE. The 
diagnostics therefore do not establish a unique chemical mechanism or 
predict the remaining regression error. Full definitions and direction- 
level profiles are provided in Supplementary Table S3 and Fig. S2–S4.

4.8. Applicability and limitations

ISSA nevertheless has several limitations. It requires a small number 
of paired transfer spectra and is therefore unsuitable when no paired 
samples are available. The generated perturbations are constrained by 
the observed directions and ranges of inter-instrument spectral variation 
and may not cover instrument states not represented by the transfer 
samples. The current evaluation used three publicly available datasets 
and did not include additional sources of variation, such as changes in 
temperature or humidity and long-term instrumental drift.

ISSA also requires pointwise-aligned spectra and at least M paired 
candidates. Wavelength truncation and interpolation or resampling can 
establish a common grid only when the instruments share a physically 
meaningful spectral range; ISSA is not applicable without such overlap. 
Its QC detects geometric inconsistency, not every measurement or 
identity error, and source-domain CV is a safeguard rather than a per­
formance guarantee. The acquisition rule, QC threshold, and parameter 
grids require evaluation on additional instruments and datasets. The 
present evidence is limited to three public datasets, 10 directions, fixed 
splits, and the tested budgets. Future work should evaluate the source- 
anchor fraction, shift scale, acquisition and retention strategy, and QC 
thresholds under these additional sources of variation. Future work 
should also use independently measured spectra from additional in­
struments, preferably under documented measurement conditions, to 
separate instrument-response patterns from sample-dependent variation 
and to test whether the internal diagnostics generalize across transfer 
budgets.

5. Conclusion

ISSA combines acquisition-aware transfer-set construction with 
scaled convex, source-anchored augmentation. Across 60 direc­
tion–budget combinations, it improved on Direct in every cell, achieved 
a mean improvement of 73.3%, and had the lowest relative RMSE 
variation across budgets. Source anchoring was the main stabilizer in the 
high-budget Wheat analysis. NAR-Δ remained statistically indistin­
guishable after multiplicity correction, and residual PDS–ISSA was 
strongly dependent on PDS quality. These results support ISSA as a 
calibration-transfer strategy for the aligned, limited-pair settings studied 
here; broader evaluation is still required.

CRediT authorship contribution statement

Taozhang Ren: Writing – original draft, Validation, Software, 
Methodology, Investigation, Formal analysis, Data curation, Conceptu­
alization. Panpan Yu: Writing – review & editing, Validation, Funding 
acquisition. Feng Ji: Writing – review & editing, Supervision, Project 

administration, Methodology, Conceptualization.

Declaration of generative AI and AI-assisted technologies in the 
writing process

During the preparation of this work, the authors used ChatGPT to 
assist with language editing, grammar checking, and manuscript 
formatting. After using this tool, the authors have reviewed and edited 
the content as necessary and take full responsibility for the content of the 
article.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgements

This work was supported by the National Natural Science Foundation 
of China (Nos. 12574321 and 12204456).

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi. 
org/10.1016/j.chemolab.2026.105901.

Data availability

The Corn and Tablet datasets are publicly available from Eigenvector 
Research, and the Wheat dataset from the Council for Near-Infrared 
Spectroscopy. No new data were generated.

References

[1] C. Pasquini, Near infrared spectroscopy: a mature analytical technique with new 

perspectives - a review, Anal. Chim. Acta 1026 (2018) 8–36, https://doi.org/ 
10.1016/j.aca.2018.04.004.
[2] S. Wold, M. Sj¨ostr¨om, L. Eriksson, PLS-regression: a basic tool of chemometrics, 

Chemom. Intell. Lab. Syst. 58 (2001) 109–130, https://doi.org/10.1016/S0169- 
7439(01)00155-1.
[3] T. Fearn, Standardisation and calibration transfer for near infrared instruments: a 

review, J. Near Infrared Spectrosc. 9 (2001) 229–244, https://doi.org/10.1255/ 
jnirs.309.
[4] R.N. Feudale, N.A. Woody, H. Tan, A.J. Myles, S.D. Brown, J. Ferr´e, Transfer of 

multivariate calibration models: a review, Chemom. Intell. Lab. Syst. 64 (2002) 
181–192, https://doi.org/10.1016/S0169-7439(02)00085-0.
[5] Y. Wang, D.J. Veltkamp, B.R. Kowalski, Multivariate instrument standardization, 

Anal. Chem. 63 (1991) 2750–2756, https://doi.org/10.1021/ac00023a016.
[6] W. Du, Z.P. Chen, L.J. Zhong, S.X. Wang, R.Q. Yu, A. Nordon, D. Littlejohn, 

M. Holden, Maintaining the predictive abilities of multivariate calibration models 
by spectral space transformation, Anal. Chim. Acta 690 (2011) 64–70, https://doi. 
org/10.1016/j.aca.2011.02.014.
[7] R. Nikzad-Langerodi, W. Zellinger, E. Lughofer, S. Saminger-Platz, Domain- 

invariant partial-least-squares regression, Anal. Chem. 90 (2018) 6693–6701, 
https://doi.org/10.1021/acs.analchem.8b00498.
[8] G. Huang, X. Chen, L. Li, X. Chen, L. Yuan, W. Shi, Domain adaptive partial least 

squares regression, Chemom. Intell. Lab. Syst. 201 (2020) 103986, https://doi.org/ 
10.1016/j.chemolab.2020.103986.
[9] P. Shan, Y. Bi, Z. Li, Q. Wang, Z. He, Y. Zhao, S. Peng, Unsupervised model 

adaptation for multivariate calibration by domain adaptation-regularization based 
kernel partial least square, Spectrochim. Acta Mol. Biomol. Spectrosc. 292 (2023) 
122418, https://doi.org/10.1016/j.saa.2023.122418.
[10] Y. Liu, W. Cai, X. Shao, Linear model correction: a method for transferring a near- 

infrared multivariate calibration model without standard samples, Spectrochim. 
Acta Mol. Biomol. Spectrosc. 169 (2016) 197–201, https://doi.org/10.1016/j. 
saa.2016.06.041.
[11] L. Ni, M. Han, S. Luan, L. Zhang, Screening wavelengths with consistent and stable 

signals to realize calibration model transfer of near infrared spectra, Spectrochim. 
Acta Mol. Biomol. Spectrosc. 206 (2019) 350–358, https://doi.org/10.1016/j. 
saa.2018.08.027.
[12] L. Zhang, Y. Li, W. Huang, L. Ni, J. Ge, The method of calibration model transfer by 

optimizing wavelength combinations based on consistent and stable spectral 
signals, Spectrochim. Acta Mol. Biomol. Spectrosc. 227 (2020) 117647, https:// 
doi.org/10.1016/j.saa.2019.117647.

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
T. Ren et al.                                                                                                                                                                                                                                      
Chemometrics and Intelligent Laboratory Systems 279 (2026) 105901 

[13] L. Ni, H. Chen, S. Hong, L. Zhang, S. Luan, Near infrared spectral calibration model 

transfer without standards by screening spectral points with scale invariant feature 
transform from master samples spectra, Spectrochim. Acta Mol. Biomol. Spectrosc. 
260 (2021) 119802, https://doi.org/10.1016/j.saa.2021.119802.
[14] J. Yue, H. Zhang, L. Gao, W. Tian, J. Luo, L. Nie, L. Li, A. Wu, H. Zang, Benchtop 

and different miniaturized near-infrared spectrometers application study: 
calibration transfer and 2D-COS for in-situ analysis of moisture content in HPMC, 
Spectrochim. Acta Mol. Biomol. Spectrosc. 333 (2025) 125889, https://doi.org/ 
10.1016/j.saa.2025.125889.
[15] J. Tobin, R. Fong, A. Ray, J. Schneider, W. Zaremba, P. Abbeel, Domain 

randomization for transferring deep neural networks from simulation to the real 
world, in: 2017 IEEE/RSJ International Conference on Intelligent Robots and 
Systems (IROS), IEEE, 2017, pp. 23–30, https://doi.org/10.1109/ 
IROS.2017.8202133.
[16] R.W. Kennard, L.A. Stone, Computer aided design of experiments, Technometrics 

11 (1969) 137–148, https://doi.org/10.1080/00401706.1969.10490666.

[17] B. Iglewicz, D.C. Hoaglin, How to detect and handle outliers, in: The ASQC Basic 

References in Quality Control: Statistical Techniques, 16, ASQC Quality Press, 
Milwaukee, 1993.
[18] T. Hastie, R. Tibshirani, J. Friedman, The Elements of Statistical Learning: Data 

Mining, Inference, and Prediction, second ed., Springer, New York, 2009 https:// 
doi.org/10.1007/978-0-387-84858-7.
[19] B. Igne, M.A. Alam, D. Bu, P. Dardenne, H. Feng, A. Gahkani, D.W. Hopkins, 

S. Mohan, C.R. Hurburgh, C. Brenner, Summary of the 2016 IDRC software shoot- 
out, NIR News 28 (2017) 16–22, https://doi.org/10.1177/0960336017706881.
[20] E. Andries, J.H. Kalivas, A. Gurung, Sample and feature augmentation strategies for 

calibration updating, J. Chemom. 33 (2019) e3080, https://doi.org/10.1002/ 
cem.3080.
[21] R.C. Spiers, J.H. Kalivas, Calibration model updating to novel sample and 

measurement conditions without reference values, Anal. Chem. 93 (2021) 
9688–9696, https://doi.org/10.1021/acs.analchem.1c00578.

10 
```
