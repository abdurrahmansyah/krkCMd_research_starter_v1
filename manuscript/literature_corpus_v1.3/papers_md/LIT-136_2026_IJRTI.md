---
paper_id: "LIT-136"
original_filename: "2026 Preliminary Quality-Aware Synthetic Data Generation for Reliable Learning on Imbalanced Tabular Datasets.pdf"
original_relative_path: "papers/2026 Preliminary Quality-Aware Synthetic Data Generation for Reliable Learning on Imbalanced Tabular Datasets.pdf"
original_pdf_sha256: "3065edf93597dca730f36670509ac9e3b02c4255a9259a3d553a278cbbd2eb3e"
title: "IJRTI"
authors: "Hitesh"
year: 2026
journal_or_conference: "International Journal of Creative Research Thoughts"
doi: null
pdf_page_count: 8
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

PRELIMINARY QUALITY-AWARE 
SYNTHETIC DATA GENERATION FOR 
RELIABLE LEARNING ON IMBALANCED 

TABULAR DATASETS 

1Varsha A, 2Chinmayi T.S, 3Mouin Uddin, 4Abdul Waheed, 5Veeresh C 

1Student, 2Student, 3Student, 4Student, 5Student 
1–5Department of Artificial Intelligence and Data Science, 
1–5Channabasaveshwara Institute of Technology, Tumkur, India 
 
Abstract:  Class imbalance and label noise both hurt minority-class detection on tabular data. This paper 
describes a preliminary pipeline that screens out suspect labels with a thresholding rule, generates candidate 
minority samples with SMOTE and a Gaussian mixture, and keeps only the candidates that pass a quality gate 
built on fidelity, diversity, and label consistency. We ran a small demonstration on one simulated dataset 
(3,000 samples, 15 features, 5% minority) with seeds 0 and 1, a stratified 70/30 train/test split, 10% of the 
training labels flipped, and a random-forest classifier. Averaged over the two seeds, the pipeline reached a 
minority recall of 0.589, against 0.456 for SMOTE alone and 0.133 with no augmentation. The gains came 
with costs: its mean accuracy (0.872) was the lowest of the three methods, its macro-F1 (0.622) fell short of 
SMOTE-only (0.636) though it beat no augmentation (0.605), recall swung between 0.400 and 0.778 from 
one seed to the other, and the final training sets stayed below 1:1 balance after screening and candidate 
rejection. With only two seeds and a single simulated setting, we treat these numbers as descriptive. They do 
not show general superiority, good calibration, or robustness. 
 
Index Terms - data-centric AI, synthetic data, label noise, class imbalance, tabular learning, reliable machine 
learning. 
 

I. INTRODUCTION 

Machine learning practice has long been model-centric: the dataset stays fixed while architectures and 
hyperparameters get tuned. Data-centric AI flips that around and treats the dataset itself as the thing to improve 
[1]–[3]. This matters especially for tabular problems, where tree ensembles are already hard to beat [4], [5] and 
where applications such as fraud detection, clinical triage, and traffic management live or die on data quality. 

Two data problems matter most here. Class imbalance pushes classifiers toward the majority class and 
lowers recall on rare but important events. Label noise corrupts the supervision signal [6], and it compounds 
the imbalance problem, since a handful of mislabeled samples can make up a large share of a rare class. 
Synthetic data generation is a popular remedy [7]–[9], but a loosely controlled generator can produce samples 
that are unrealistic, redundant, or mislabeled, and interpolating from a mislabeled point simply carries its error 
forward. 

We ask whether screening out suspected label errors and then filtering the synthetic candidates can help 
learning on imbalanced, noisy tabular data. The evidence is a small preliminary demonstration, so we make no 
broad claim of superiority or reliability. The contributions are modest: 

 A pipeline design that puts together existing pieces: a threshold-based adaptation of confident learning 

for label screening, SMOTE and Gaussian-mixture candidate generation, and a candidate-level quality 
gate. 
 A specification of the quality gate in terms of fidelity, diversity, and label consistency. Its 

implementation and thresholds still need further validation. 
 A preliminary comparison of no augmentation, SMOTE-only, and the proposed pipeline on one 

simulated dataset, using accuracy, minority recall, and macro-F1. In this run the pipeline had the highest 
mean minority recall but the lowest mean accuracy, its macro-F1 was below that of SMOTE-only, and 
its recall varied considerably between seeds. 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a860 
 
```

[EXTRACTION_LIMITATION: physical PDF page 001: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 002

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

 A plain statement of what the evidence can and cannot support: one simulated configuration, one 

classifier, two seeds, one noise level, and three methods. The sample standard deviations are descriptive 
only, and we report no confidence intervals or significance tests. 
Section II reviews related work, Section III describes the method and experimental protocol, Section IV 
presents and discusses the results, and Section V concludes. 

II. RELATED WORK 

A. Data-Centric AI and Synthetic Data Quality 

Surveys describe data-centric AI as spanning data collection, cleaning, labeling, and augmentation [2], [3], 
and argue that systematic work on the data, alongside model tuning, is needed for dependable performance [1]. 
Work on synthetic data stresses that generated records should be judged jointly on fidelity, utility, and privacy 
[7]. Our paper puts label cleaning and augmentation in a single pipeline whose intermediate counts can be 
reported at every stage. It evaluates utility-related metrics only; privacy is not assessed. 

B. Class Imbalance and Oversampling 

Data-level methods resample the training set and are independent of the classifier. Random oversampling 
duplicates minority samples, SMOTE [10] interpolates between minority-class neighbors, and many variants 
change where it samples. A survey of GAN-based oversampling for tabular data [8] notes that SMOTE is still 
a common baseline. Both SMOTE and random oversampling add every generated or duplicated sample to the 
training set without checking whether any individual sample deserves to be there. 

C. Probabilistic and Deep Generators 

Deep generators for tabular data now include diffusion models [11] and language-model-based generators 
[12]; [9] gives a literature review. Gaussian mixtures remain a lightweight probabilistic alternative. Whichever 
generator is used, output quality depends on the data it was fitted to, and that data may be noisy and imbalanced. 
Benchmarks and surveys also report that tree-based models are still hard to beat on typical tabular data [4], [5]. 
That is why we looked for a generator-agnostic acceptance gate rather than yet another generator. 

D. Label Noise and Calibration 

Label noise in deep learning has been surveyed in [6]. Confident learning [13] estimates the joint distribution 
of noisy and true labels to locate mislabeled examples; it detects label errors but does not deal with synthetic 
data generation. Calibration matters for reliable probability estimates, and [14] surveys ways to assess and 
improve it. Oversampling changes the class prior the model sees, so calibration is relevant to oversampled 
classifiers, but we do not evaluate it here. 

E. Research Gap and Design Motivation 

This paper does not include a systematic literature review, so the points below describe what the cited works 
address and the design motivations that follow from them. They are not claims that no earlier work combines 
these steps. Each cited method covers one step: label-error detection [13], interpolation-based minority 
generation [10], or evaluation of synthetic records [7]. Whether other work combines them was not checked 
by a systematic search. 

The pipeline rests on three hypotheses that we do not test. First, a generator fitted to partly mislabeled 
minority data can reproduce those errors, so screening before generation may help. Second, a per-candidate 
acceptance gate may limit implausible or redundant synthetic samples, although it cannot guarantee that 
accepted records represent the true data distribution. Third, accuracy and F1 alone give an incomplete picture 
under imbalance, so calibration [14] and ranking metrics such as PR-AUC would add information. The present 
demonstration reports accuracy, minority recall, and macro-F1 only. Screening alone can throw away useful 
minority examples, while augmentation alone can reproduce patterns tied to mislabeled observations, so each 
stage targets a different failure mode. We claim neither a new generator nor a new label-noise detector. The 
experiment asks only whether the combination helps, and as Section IV shows, the answer from this small run 
is mixed. 

 
 
 
 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a861 
 
```

[EXTRACTION_LIMITATION: physical PDF page 002: 0 replacement/control and 1 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 003

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

III. METHODOLOGY 

A. Problem Formulation and Evaluation Metrics 

Let D = {(xi, ỹi)}, i = 1, …, N, be a binary tabular training set with features xi ∈ ℝd and observed labels ỹi ∈ 
{0, 1}, where class 1 is the minority class. Writing Nc for the number of class-c samples in D, the imbalance 
ratio is IR = N0/N1. The unknown true label yi may differ from ỹi. We assume symmetric noise: a fixed fraction 
η of the training labels is flipped, chosen uniformly at random without replacement. 

The goal is an augmented training set D* = D′ ∪ S, where D′ ⊆ D is the screened set and S is the set of 
accepted synthetic samples, such that a classifier trained on D* achieves high minority recall and macro-F1 on 
a clean test distribution. 

We report three measures. Accuracy is the fraction of test predictions that are correct; because the majority 
class dominates, it can hide poor detection of class 1. Minority recall is the fraction of actual minority test 
examples that are correctly identified, so it reflects missed minority cases directly. Macro-F1 is the unweighted 
mean of the per-class F1 scores and gives the minority class equal weight. No single measure captures every 
aspect of performance under imbalance, which is why we report all three. Precision, PR-AUC (average 
precision), and calibration error are not in the saved demonstration output, and we do not infer them. Calibration 
could be assessed with the expected calibration error (ECE), but we did not compute it here. 

B. Pipeline Overview 

The pipeline has four stages (Fig. 1). Models are trained on the screened set D′ augmented with the accepted 
synthetic samples and evaluated on an untouched real test split. Synthetic samples never enter the test set, 
which prevents leakage and optimistic estimates. 

 
Fig. 1. Proposed quality-aware synthetic data pipeline. 

C. Label Screening 

To screen labels, we train a 100-tree random forest with stratified five-fold cross-validation, which gives 
out-of-fold class probabilities p̂j(x) for every training sample x. Following the per-class thresholds of confident 
learning [13], tj is set to the mean of p̂j(xi) over the samples whose observed label is j. A sample with observed 
label j and other class j′ = 1 − j is flagged when p̂j(x) < tj and p̂j′(x) ≥ tj′. All flagged samples are removed to 
give the screened set D′; none are relabeled, so no new unverified labels enter the data. This is a simplified, 
threshold-based adaptation of confident learning, not the full algorithm of [13]: we use only the per-class 
thresholds and the two-sided test above, with no noise-rate estimation, calibrated confident joint, or rank-based 
pruning. Flagged samples are suspected label errors, not verified ones (Section IV-C). 

D. Synthetic Candidate Generation 

Let N′c be the number of class-c samples in D′ and G = N′0 − N′1 the class-size gap. We create a pool of 
⌊1.5G⌋ candidates. Half of them (rounded down) come from SMOTE [10] with k = 5 neighbors, and the rest 
are sampled from a three-component, diagonal-covariance Gaussian mixture fitted to the minority samples of 
D′. The pool is deliberately oversized to leave room for rejection, but that does not guarantee a 1:1 class ratio, 
so we measure the accepted count and the resulting class distribution in every run. In both runs, 168 and 171 
minority samples remained after screening (Section IV-C), which was enough for both steps. The 
implementation has no fallback for smaller sets: the mixture needs at least three minority samples, and the 
nearest-neighbor search used by SMOTE and the gate needs at least six, otherwise the code stops with an error. 
That did not happen in these runs, but a guard should be added before broader use. The design is generator-
agnostic, since other generators could supply the candidates, although none was evaluated here. 

E. Quality Gate 

Each synthetic candidate z is scored on three criteria, and it is accepted only if all three thresholds are met: 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a862 
 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

 Fidelity: the mean distance from z to its k = 5 nearest real minority neighbors must not exceed the q-th 

percentile (q = 90) of the same statistic over real minority samples, each excluded from its own 
neighbors. 
 Diversity: the distance from z to every already-accepted synthetic sample must be at least ε (ε = 0.1) 

times the median real nearest-neighbor distance, that is, the median over real minority samples of the 
distance to the nearest other real minority sample. This prevents near-duplicates. 
 Label consistency: a reference random forest (100 trees) trained on D′ only must assign z to the minority 

class with probability at least τ (τ = 0.4). 
We fixed q = 90, ε = 0.1, and τ = 0.4 in advance as conservative heuristic defaults (a fairly permissive fidelity 
percentile, a modest diversity separation relative to real nearest-neighbor distances, and a moderate label-
consistency probability), and did not tune them on test data. All distances are Euclidean distances on raw, 
unscaled feature values. The gate adds nearest-neighbor queries, one extra forest fit, and a greedy comparison 
against the accepted set. Candidates are scanned in pool order (SMOTE candidates first, then mixture samples), 
and scanning stops once the class gap is filled, which did not happen in either run. We did not benchmark 
runtime; it depends on the pool size and on how many candidates pass the checks. 

The three checks do different jobs, and together they are not a formal proof that the synthetic data is valid. 
Fidelity rejects distant outliers but may also reject valid minority cases near a distribution boundary. Diversity 
discourages near-duplicates among accepted samples, but its behavior depends on feature scales and on the 
order in which candidates are considered. Label consistency uses a reference classifier as a stand-in for class 
membership, so its decisions can inherit that classifier’s biases, and the 0.4 threshold is an implementation 
choice, not a calibrated probability boundary. Because distances use raw feature values, features with large 
numeric ranges can dominate the Euclidean distance. This setting is easy to reproduce, but we do not present 
it as optimal; for mixed-scale or heterogeneous data, preprocessing and the choice of distance may change 
materially which candidates get accepted. 

F. Procedure Summary and Rationale 

All screening, candidate generation, and acceptance decisions use training data only. Using test labels or 
test features to choose the quality thresholds would make the reported scores optimistic. For one training set, 
the procedure is: (1) fit a random forest with five-fold cross-validation on D; (2) compute the class-specific 
confidence thresholds, then flag and remove suspected label errors to form D′; (3) build a 1.5G candidate pool 
from SMOTE and the Gaussian mixture; (4) fit the reference forest on D′ and compute the minority nearest-
neighbor statistics; (5) accept the candidates that pass all three checks; (6) train on D′ plus the accepted samples; 
and (7) evaluate on the untouched test split. Screening comes before generation so that SMOTE and the 
Gaussian mixture are less likely to amplify mislabeled minority points. Because the gate may reject candidates, 
the number requested and the number accepted need not match, so we measure the achieved class ratio instead 
of assuming it. 

G. Experimental Setup and Reproducibility 

Table I: Simulated Dataset Configuration (D1) 

Parameter 
Value 
Parameter 
Value 
Samples 
3,000 
Class separation 
0.8 
Features 
15 
Clusters per class 
2 
Informative features 
7 
Initial minority proportion 
5% 
Redundant features 
2 
Generator label noise 
0 

The demonstration uses scikit-learn’s make_classification with the settings in Table I (class weights [0.95, 
0.05], class_sep = 0.8). For each run seed in {0, 1}, data generation uses that seed, the stratified 70/30 train/test 
split uses the same seed, and 10% of the training labels are flipped with that seed. The setting flip_y = 0 
describes the original simulated data only; the separate training-label corruption is applied after splitting, and 
test labels remain clean. The classifier is a 120-tree random forest. The screening forest, Gaussian mixture, 
SMOTE sampler, and classifier all use the run seed, while the reference forest in the quality gate uses a fixed 
seed of 0. We implemented the experiments in Python with NumPy 2.1.3, pandas 2.2.3, and scikit-learn 1.6.1 
in Google Colab. 

The run covers only no augmentation, SMOTE-only, and the proposed pipeline. It does not evaluate 
multiple datasets or noise levels, logistic regression, random oversampling, a standalone GMM, PR-AUC, 
ECE, ablations, or sensitivity analyses, and we claim no numerical results for any of those. The SMOTE-only 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a863 
 
```

[EXTRACTION_LIMITATION: physical PDF page 004: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

baseline adds synthetic minority samples until the training classes are 1:1. The proposed pipeline first removes 
suspected label errors and then appends only the candidates accepted by the quality gate, so its final class ratio 
can stay below 1:1; the resulting counts and acceptance rates are in Table IV. Implementation checks are kept 
separate from effectiveness evidence (Section IV-D). 

IV. RESULTS AND DISCUSSION 

A. Classification Results 

The metrics show a trade-off rather than a uniform improvement (Table II). The proposed pipeline has the 
highest mean minority recall (0.589), compared with 0.456 for SMOTE-only and 0.133 for no augmentation. 
It does not lead on accuracy or macro-F1: no augmentation has the highest mean accuracy (0.957), the proposed 
pipeline the lowest (0.872), and SMOTE-only the highest mean macro-F1 (0.636), followed by the proposed 
pipeline (0.622) and no augmentation (0.605). Which method is preferable depends on the relative cost of 
missed minority cases versus false alarms, and this simulated demonstration does not specify those costs. 

Table II: Mean ± Sample SD of Test Metrics Across Two Seeds (n = 2) 

Method 
Accuracy (mean ± 

Minority recall (mean 

Macro-F1 (mean ± 

SD) 
No augmentation 
0.957 ± 0.003 
0.133 ± 0.063 
0.605 ± 0.050 
SMOTE-only 
0.906 ± 0.011 
0.456 ± 0.173 
0.636 ± 0.057 
Proposed 
0.872 ± 0.022 
0.589 ± 0.267 
0.622 ± 0.074 

SD) 

± SD) 

The proposed pipeline improves mean recall in this small run, but its between-seed variation in recall is 
large (SD 0.267). With two seeds, the sample standard deviations are only descriptive and are not robust 
uncertainty estimates; we report no confidence intervals or significance tests. The additional metrics, baselines, 
datasets, noise levels, and ablations listed in Section III-G were not run, so these results cannot establish general 
superiority, calibration quality, or robustness across data distributions. 

B. Per-Seed Results and Limitations 

Table III: Per-Seed Test Metrics 

Seed 
Method 
Accuracy 
Minority recall 
Macro-F1 
0 
No augmentation 
0.954 
0.089 
0.570 
0 
SMOTE-only 
0.898 
0.333 
0.596 
0 
Proposed 
0.857 
0.400 
0.570 
1 
No augmentation 
0.959 
0.178 
0.640 
1 
SMOTE-only 
0.913 
0.578 
0.677 
1 
Proposed 
0.888 
0.778 
0.674 

Per seed, the proposed pipeline’s minority recall ranges from 0.400 to 0.778 and its macro-F1 from 0.570 
to 0.674. SMOTE-only recall also moves between the two runs (0.333 and 0.578), and the no-augmentation 
baseline stays lower (0.089 and 0.178). In both seeds the proposed pipeline has the highest recall and the lowest 
accuracy, and SMOTE-only has the highest macro-F1. This variation is large relative to a two-run sample. 
More seeds are needed before the pipeline can be called stable, and these differences show variability, not a 
stable ranking of methods. 

The quality gate did not fill the requested class gap in either run. Because the candidate pool is 1.5 times 
the class gap, exact balance would need about 66.7% of candidates to be accepted, and the observed acceptance 
rates were 44.3% and 48.4%. The final training sets therefore stayed below 1:1 balance (Table IV). The 66.7% 
figure is a count requirement implied by the chosen pool size, not a quality target tuned on test data. The gate 
is intentionally selective, but this experiment cannot say whether its rejection thresholds are optimal. 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a864 
 
```

## PDF Page 006

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

Table IV: Screening, Candidate Acceptance, and Final Training-Set Class Counts 

Seed 
Removed 
Pool → accepted 
Accept. rate 
Final counts (0/1) 
Class 1 

share 
0 
574 
1,785 → 790 
44.3% 
1,358/958 
41.4% 
1 
441 
1,975 → 955 
48.4% 
1,488/1,126 
43.1% 

Note: “Acceptance rate” is accepted candidates divided by the candidate pool. “Class 1 share” is the minority-
class proportion of the final training set (class 1 count divided by the total), not the acceptance rate. 

Several validity threats should guide how these results are read. First, the simulated data are generated under 
controlled conditions and may be easier than real data, where feature dependencies, missing values, and class 
overlap can be more complicated. Second, Table III shows substantial between-seed variation in the recall of 
the proposed pipeline, and with only two seeds the reported values may be sensitive to the particular split or 
random draw. Every recall value in Table III is a multiple of 1/45, consistent with 45 minority test cases per 
run, so a single case shifts recall by 0.022. Third, we report only one random-forest classifier; a method that 
helps this model may not help other learners. Fourth, the quality gate depends on raw Euclidean distances and 
a reference classifier, both of which may behave differently under other feature scales or distributions. Fifth, 
the comparison contains only three methods, so it cannot establish superiority over the broader family of 
resampling and generative approaches. These limitations constrain the claims but do not invalidate the narrow 
descriptive comparison in Table II. 

The comparison also does not isolate the contribution of each pipeline component. The proposed pipeline 
combines screening, two candidate-generation mechanisms, and a quality gate, and without ablations the 
observed metric changes cannot be attributed to any one of them. We report no calibration metrics even though 
calibration is part of the broader motivation, so nothing about calibration should be inferred from accuracy, 
recall, or macro-F1. Higher minority recall also does not by itself establish better overall performance; it has 
to be read alongside false positives, precision, and the costs in the intended application. The result should be 
described as preliminary evidence on one controlled configuration. Numerical claims or tables for any future 
experiment should be added only after it has been run and its outputs retained. 

C. Screening Diagnostics 

Screening removes 574 of 2,100 training records in seed 0 (27.3%) and 441 of 2,100 in seed 1 (21.0%). An 
out-of-fold confidence heuristic flags these records, and they are not verified label errors. The simulation keeps 
the original labels, but the current run does not compare the flagged records with the known flipped indices, so 
it does not measure screening precision or recall. Some correctly labeled records may have been removed, and 
the smaller training set is a limitation in itself. We do not claim that screening correctly identified the noisy 
records. 

Screening also changes the observed class distribution. Before screening, the noisy training partitions 
contain 295 and 303 minority-labeled records (14.0% and 14.4%); after screening, the retained partitions 
contain 168 and 171 minority records (about 11.0% and 10.3%). The code removes suspected records instead 
of correcting their labels, and because the run does not check which of the removed records were actually 
flipped, it cannot show whether screening removed mostly incorrect labels or also discarded many valid 
minority examples. The distinction matters: removing too many minority examples can make the downstream 
learning problem harder before any synthetic samples are added. 

After screening, the class-size deficits are 1,190 and 1,317 records. The corresponding candidate pools 
contain 1,785 and 1,975 records, of which 790 and 955 are accepted. Both acceptance rates (44.3% and 48.4%) 
fall below the 66.7% needed to fill a deficit from a pool 1.5 times its size. The final class-0/class-1 counts are 
1,358/958 and 1,488/1,126, giving class-1 shares of 41.4% and 43.1%. SMOTE-only, by contrast, is explicitly 
balanced to 1:1. The comparison is therefore not matched on final class balance, and the results cannot separate 
the effect of candidate quality from the effects of screening and of different training distributions. The 
pipeline’s higher recall may come from the screening heuristic, from the synthetic examples that pass the gate, 
from the resulting class prior, or from any combination of these. 

On average, the proposed pipeline’s minority recall is 0.456 above that of no augmentation and 0.133 above 
that of SMOTE-only; these are descriptive averages over two runs. The baseline’s high accuracy should not be 
read as good minority detection: its mean recall of 0.133 means most minority test cases are missed. Because 
precision and confusion matrices were not generated, we cannot quantify the number of additional false 
positives from the current output. 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a865 
 
```

## PDF Page 007

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

The injected noise is a controlled uniform-flip process: exactly 10% of training labels are selected without 
replacement and flipped, while test labels remain clean. Real label errors can be class-dependent or 
concentrated near ambiguous boundaries, so the results describe behavior under one specific noise model. The 
0.4 probability threshold applies only to accepting synthetic candidates; it is a heuristic gate, not a calibrated 
estimate of a candidate’s true label. The final classifier uses the estimator’s standard decision rule. We did no 
threshold optimization or cost-sensitive decision analysis, so the study does not test whether adjusting the final 
decision threshold could improve the recall/false-positive trade-off, and the calibration of the reference forest 
is not assessed. 

A stronger evaluation should repeat the experiment across more seeds and publicly documented tabular 
datasets; compute screening precision and recall against the known flipped indices in the simulated setting; 
compare methods at matched final class ratios as well as under natural acceptance rates; test sensitivity to the 
fidelity percentile, diversity threshold, label-consistency threshold, and feature scaling, choosing thresholds on 
validation data rather than the held-out test set; and report precision, false-positive rate, PR-AUC, confusion 
matrices, calibration error, and component ablations. These are proposed follow-up experiments, not results of 
the present study. 

D. Automated Tests 

Six smoke tests pass in the executed notebook. The first five use a separate, easier simulated dataset 
(class_sep = 2.0, one cluster per class) rather than the experimental data. They check the exact number of 
injected label flips; that screening removes some samples but keeps more than 85% of them; that interpolated 
SMOTE samples stay within the coordinate bounds of the minority samples; that the gate rejects distant 
candidates and accepts only one of 30 identical copies; and that augmentation adds only minority samples, 
leaves the input arrays unchanged, and does not over-balance the classes. The sixth test checks that the 
proposed pipeline’s minority recall is not lower than that of no augmentation for seed 0, on the experimental 
data configuration without injected label noise, which differs from the setting of Tables II–IV. These are 
implementation checks. They show that selected components behave as coded in selected cases; they are not 
experiments and give no evidence of effectiveness. They do not show that the screening heuristic finds true 
errors, that synthetic samples follow a real data distribution, or that performance generalizes across seeds. The 
only effectiveness evidence in this paper is the two-seed comparison in Tables II–IV, which is itself descriptive. 

Since the simulation retains the original clean labels, the next diagnostic should compare the rows flagged 
by screening with the known flipped-label indices, estimating how many corrupted labels are detected and how 
many valid records are removed. Neither quantity is reported here. Until these and the other checks above are 
completed, the tests and results should be read as preliminary implementation evidence, not as validation of 
the pipeline’s reliability. 

V. CONCLUSION 

This paper describes a quality-aware pipeline for imbalanced, noisy tabular data. It combines threshold-
based label screening, SMOTE/Gaussian-mixture candidate generation, and a quality gate built on fidelity, 
diversity, and label consistency. In a two-seed demonstration on one simulated configuration, the pipeline 
reached the highest mean minority recall (0.589), while no augmentation had the highest mean accuracy and 
SMOTE-only the highest mean macro-F1. The pipeline’s training sets remained under-balanced, its accuracy 
was the lowest of the three methods, its macro-F1 was below that of SMOTE-only, and its recall varied 
considerably between seeds (0.400 and 0.778). We also did not measure whether screening removed mostly 
mislabeled records. These preliminary findings do not establish general superiority or reliability. Future work 
should use more seeds and real datasets, add baselines and matched class balance, check screening against the 
known flipped labels, report precision, PR-AUC, and calibration, and run component ablations. 

 
 
 
 
 
 
 
 
 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a866 
 
```

## PDF Page 008

```text
INTERNATIONAL JOURNAL OF CREATIVE RESEARCH THOUGHTS (IJCRT) 
© 2026 IJCRT | Volume 14, Issue 11, November 2026 | ISSN: 2320-2882 | IJCRT.ORG 

 

REFERENCES 

 
[1] D. Zha, Z. P. Bhat, K.-H. Lai, F. Yang, and X. Hu, “Data-centric AI: Perspectives and challenges,” in 

Proc. SIAM Int. Conf. Data Mining (SDM), 2023, pp. 945–948, doi: 10.1137/1.9781611977653.ch106. 
[2] S. E. Whang, Y. Roh, H. Song, and J.-G. Lee, “Data collection and quality challenges in deep learning: A 

data-centric AI perspective,” VLDB J., vol. 32, no. 4, pp. 791–813, 2023, doi: 10.1007/s00778-022-00775-
9. 
[3] D. Zha et al., “Data-centric artificial intelligence: A survey,” ACM Comput. Surv., vol. 57, no. 5, Art. no. 

129, 2025, doi: 10.1145/3711118. 
[4] L. Grinsztajn, E. Oyallon, and G. Varoquaux, “Why do tree-based models still outperform deep learning 

on typical tabular data?” in Proc. Adv. Neural Inf. Process. Syst. (NeurIPS), Datasets and Benchmarks 
Track, 2022, arXiv:2207.08815. 
[5] V. Borisov, T. Leemann, K. Seßler, J. Haug, M. Pawelczyk, and G. Kasneci, “Deep neural networks and 

tabular data: A survey,” IEEE Trans. Neural Netw. Learn. Syst., vol. 35, no. 6, pp. 7499–7519, Jun. 2024, 
doi: 10.1109/TNNLS.2022.3229161. 
[6] H. Song, M. Kim, D. Park, Y. Shin, and J.-G. Lee, “Learning from noisy labels with deep neural networks: 

A survey,” IEEE Trans. Neural Netw. Learn. Syst., vol. 34, no. 11, pp. 8135–8153, Nov. 2023, doi: 
10.1109/TNNLS.2022.3152527. 
[7] J. Jordon et al., “Synthetic data—what, why and how?” 2022, arXiv:2205.03257. 
[8] R. Sauber-Cole and T. M. Khoshgoftaar, “The use of generative adversarial networks to alleviate class 

imbalance in tabular data: A survey,” J. Big Data, vol. 9, Art. no. 98, 2022, doi: 10.1186/s40537-022-
00648-6. 
[9] J. Fonseca and F. Bação, “Tabular and latent space synthetic data generation: A literature review,” J. Big 

Data, vol. 10, Art. no. 115, 2023, doi: 10.1186/s40537-023-00792-7. 
[10] N. V. Chawla, K. W. Bowyer, L. O. Hall, and W. P. Kegelmeyer, “SMOTE: Synthetic minority over-

sampling technique,” J. Artif. Intell. Res., vol. 16, pp. 321–357, 2002, doi: 10.1613/jair.953. 
[11] A. Kotelnikov, D. Baranchuk, I. Rubachev, and A. Babenko, “TabDDPM: Modelling tabular data with 

diffusion models,” in Proc. Int. Conf. Mach. Learn. (ICML), ser. Proc. Mach. Learn. Res., vol. 202, 2023, 
pp. 17564–17579. 
[12] V. Borisov, K. Seßler, T. Leemann, M. Pawelczyk, and G. Kasneci, “Language models are realistic 

tabular data generators,” in Proc. Int. Conf. Learn. Represent. (ICLR), 2023, arXiv:2210.06280. 
[13] C. G. Northcutt, L. Jiang, and I. L. Chuang, “Confident learning: Estimating uncertainty in dataset 

labels,” J. Artif. Intell. Res., vol. 70, pp. 1373–1411, 2021, doi: 10.1613/jair.1.12125. 
[14] T. Silva Filho, H. Song, M. Perello-Nieto, R. Santos-Rodriguez, M. Kull, and P. Flach, “Classifier 

calibration: A survey on how to assess and improve predicted class probabilities,” Mach. Learn., vol. 112, 
no. 9, pp. 3211–3260, 2023, doi: 10.1007/s10994-023-06336-7. 
 

Copyright & License: 
 
© Authors retain the copyright of this article. This work is published under the 
Creative Commons Attribution 4.0 International License (CC BY 4.0), 
permitting unrestricted use, distribution, and reproduction in any medium, 
provided the original work is properly cited. 

 

IJCRT2611097 
International Journal of Creative Research Thoughts (IJCRT) www.ijcrt.org 
a867 
 
```
