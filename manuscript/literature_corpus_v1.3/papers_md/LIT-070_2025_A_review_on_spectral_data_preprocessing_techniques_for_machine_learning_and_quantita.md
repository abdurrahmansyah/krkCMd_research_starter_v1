---
paper_id: "LIT-070"
original_filename: "2025 A review on spectral data preprocessing techniques for machine learning and quantitative analysis.pdf"
original_relative_path: "papers/2025 A review on spectral data preprocessing techniques for machine learning and quantitative analysis.pdf"
original_pdf_sha256: "23dd5cb632f8fc6c7f818c83010138a65dfa30ac653320e72666315d42debd6a"
title: "A review on spectral data preprocessing techniques for machine learning and quantitative analysis"
authors: "Yan, Chunsheng"
year: 2025
journal_or_conference: "iScience"
doi: "10.1016/j.isci.2025.112759"
pdf_page_count: 42
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
iScience

ll
OPEN ACCESS

Review
A review on spectral data preprocessing techniques 
for machine learning and quantitative analysis

Chunsheng Yan1,2,*
1Zhejiang University Library, Hangzhou 310058, China
2State Key Laboratory of Extreme Photonics and Instrumentation, Hangzhou 310058, China
*Correspondence: yancs@zju.edu.cn
https://doi.org/10.1016/j.isci.2025.112759

SUMMARY

Spectroscopic techniques are indispensable for material characterization, yet their weak signals remain 
highly prone to interference from environmental noise, instrumental artifacts, sample impurities, scattering 
effects, and radiation-based distortions (e.g., fluorescence and cosmic rays). These perturbations not only 
significantly degrade measurement accuracy but also impair machine learning–based spectral analysis by 
introducing artifacts and biasing feature extraction. This review provides a systematic evaluation of critical 
spectral preprocessing methods—encompassing cosmic ray removal, baseline correction, scattering 
correction, normalization, filtering and smoothing, spectral derivatives, and advanced techniques like 3D cor­
relation analysis—highlighting their theoretical underpinnings, performance trade-offs, and optimal applica­
tion scenarios. The field is undergoing a transformative shift driven by three key innovations: context-aware 
adaptive processing, physics-constrained data fusion, and intelligent spectral enhancement. These cutting- 
edge approaches enable unprecedented detection sensitivity achieving sub-ppm levels while maintaining 
>99% classification accuracy, with transformative applications spanning pharmaceutical quality control, 
environmental monitoring, and remote sensing diagnostics.

INTRODUCTION

Spectral analysis is a fundamental tool for material characteriza­
tion,1–10 yet its effectiveness is consistently challenged by both 
intrinsic signal limitations (e.g., low photon yields or peak shifts 
from molecular interactions) and extrinsic perturbations (e.g., 
environmental fluctuations inducing baseline drifts or tilts), all 
of which undermine quantification accuracy. For instance, in 
gamma-ray spectroscopy, cosmic ray artifacts obscure faint 
astrophysical signals11; in mid-infrared flame spectroscopy, 
thermal radiation introduces nonlinear baselines that impede 
gas concentration retrieval12; while in ocean color remote 
sensing, instrument noise exacerbates errors in atmospheric 
correction for parameters like total suspended solids (TSS).13

Beyond domain-specific noise, cross-instrument variability and 
methodological inconsistencies further amplify these distortions, 
impairing both traditional analyses (e.g., Beer-Lambert–based 
quantification) and machine learning models (principal compo­
nent analysis (PCA),14 partial least squares (PLS),15 support vec­
tor machines (SVMs),16 k-nearest neighbors (KNN),17 and con­
volutional neural networks (CNNs)18). Despite the critical role of 
preprocessing, existing review articles and methodological dis­
cussions often focus narrowly on domain-specific applications 
or specialized spectral processing techniques, lacking a unified 
mathematical framework or broad generalizability.19–26

At the quantum level, spectroscopic signals arise from electron/ 
phonon transitions (emission or absorption27,28; Figure 1A), man­
ifesting as emission spectra (e.g., laser-induced breakdown spec­

troscopy (LIBS) or Raman; Figure 1B) or absorption spectra (e.g., 
UV-Vis or IR; Figure 1C). While absorption spectra obey the Beer- 
Lambert law, their practical measurement via dispersion tech­
niques (prisms, gratings, Fourier transform interferometry, or 
tunable filters29; Figure 1D) decomposes raw signals into three 
components: target peaks (physicochemical information), back­
ground interference (e.g., scattering or thermal effects), and sto­
chastic noise (e.g., detector readout errors; Figure 1E). Whether 
confronting cosmic ray spikes in astrophysics or fluorescence- 
dominated Raman spectra, these artifacts invariably mask 
intrinsic spectral features (Figure 1G), necessitating systematic 
preprocessing to recover latent material signatures.

To address these challenges, we propose a hierarchy-aware 
preprocessing framework (Figure 1F) comprising: (1) Localized 
artifact removal (cosmic ray/spike filtering), (2) baseline correc­
tion for low-frequency drift suppression, (3) scattering correc­
tion, (4) intensity normalization to mitigate systematic errors, (5) 
noise filtering and smoothing, (6) feature enhancement via spec­
tral derivatives, and (7) information mining by three-dimensional 
correlation method. This pipeline (Figures 1H; Table 1) synergis­
tically bridges raw spectral fidelity and downstream analytical 
robustness, ensuring reliable quantification and machine 
learning compatibility.

THE REMOVAL OF COSMIC RAY ARTIFACTS

Building upon the spectral data challenges, we focus on cosmic 
ray spikes (CRSs)—among the most abrupt and localized 

iScience 28, 112759, July 18, 2025 © 2025 The Author. Published by Elsevier Inc. 
1 
This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).
```

## PDF Page 002

```text
Review
ll
OPEN ACCESS

iScience

Figure 1. Schematic diagram of spectral technology principle 
The figure summarizes fundamental energy transitions (A), spectral classifications (B-C), instrumentation (D), spectral data structure and preprocessing (E and F), 
machine learning methods (G), and applications (H). 
(A) Energy level diagrams of spontaneous emission, stimulated emission, and stimulated absorption. 
(B) Emission spectra classifications: LIBS (laser-induced breakdown spectroscopy), XRF (X-ray fluorescence spectroscopy), MFS (molecular fluorescence 
spectroscopy), and RS (Raman spectroscopy). 
(C) Absorption spectra classifications: XANES (X-ray absorption near-edge structure spectroscopy), UV (ultraviolet), Vis (visible), IR (infrared), AS (absorption 
spectroscopy), and TAS (terahertz absorption spectroscopy). 
(D) Spectrometer types: FPI (Fabry–Perot interferometer) and AOTF (acousto-optic tunable filter). 
(E) Spectral data structure with interference factors: Noise, baseline drift, cosmic rays, and fluorescent background. 
(F) Preprocessing methods: Normalization, BC (baseline correction), S&F (smoothing and filtering), CRR (cosmic ray removal), SD (spectral derivative), and 
3days-CM (three-dimensional correlation method). 
(G) Machine learning methods: PCA (principal component analysis), PLS (partial least squares), SVM (support vector machine), KNN (k-nearest neighbor), RF 
(random forest), and CNN (convolutional neural networks). 
(H) Applications: QA (quantitative analysis) and C&P (classification and prediction).

artifacts—whose immediate removal is essential to avoid 
propagating errors through downstream preprocessing. CRSs 
arise from high-energy particle collisions, manifesting as sto­
chastic, ultra-narrowband (<1-2 cm−1) unipolar spikes that 
disproportionately distort spectral features despite their sparse 
occurrence. Unlike broadband noise, CRSs induce catastrophic 
localized distortions, corrupting both qualitative spectral inter­
pretation (e.g., peak misidentification) and quantitative metrics 
(e.g., integrated intensity errors).

2 
iScience 28, 112759, July 18, 2025 

Convolutional 
smoothing 
(e.g., 
Savitzky-Golay filters) 
inherently fails for CRSs: their global operation sacrifices 
either spike suppression or genuine feature preservation—a 
trade-off untenable for precision spectroscopy. Although 
multi-scan averaging is the gold standard, its dependence 
on 
stationary 
samples 
and 
replicate 
measurements 
excludes real-time applications, while repeated scans com­
pound readout noise—a critical limitation for transient 
phenomena.
```

[EXTRACTION_LIMITATION: physical PDF page 002: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 003

```text
ll
OPEN ACCESS

iScience
Review

spectra without replicate 

resolved Raman spectra 

correction for Raman/IR 

Real-time hyperspectral 

sensitive spectroscopic 

analysis under low SNR 

spectra (high-frequency 

(Continued on next page)

Optimized for real-time 

Real-time single-scan 

cosmic ray removal in 

(40+ scans) with drift/ 

(single-scan, uniform 

sampling), prioritizing 

manual inspection is 

correction for Raman 

Reliable cosmic ray 

Application Context

local feature fidelity.

Optimized for high- 

throughput Raman 

applications where 

Raman/IR spectra 

removal for time- 

Single-scan CRA 

imaging or time- 

Category
Method
Core Mechanism
Validation Need
Advantages
Disadvantages
Primary Role & 

measurements.

variable spikes.

impractical.

conditions.

artifacts).

similarity; SG smoothing 

Blurs adjacent features 

Ineffective for clustered 

CRAs; requires uniform 

spectral sampling (e.g., 

anomalies (>30 px) due 

averaging; sensitive to 

window size (m) tuning.

due to uniform-weight 

Limited efficacy when 

heterogeneous data. 

Struggles with local 

CRA width overlaps 

Raman peaks (low- 

Assumes spectral 

May miss broad 

requires manual 

affects low-SNR 

resolution data).

to rigid width 

anomalies in 

Raman/IR).

constraints.

validation.

regions.

Table 1. Comparison of spectral data preprocessing techniques: mechanisms, validation requirements, and applications

Single-scan avoids read 

than uniform averaging.

thresholds auto-adjust. 

processing with better 

precision. Robust: drift 

datasets (single-scan).

spectral preservation 

Automated: Dynamic 

Spectral-preserving, 

(homogeneous data).

sensitivity/specificity.

Preserves fidelity by 

excluding corrupted 

resilience maintains 

Robust automation, 

thresholds optimize 

automated for large 

constraints ensure 

Multi-scale wavelet 

analysis preserves 

points; faster than 

Scalable for high- 

Accurate: shape 

noise; auto-dual 

spectral details; 

Savitzky-Golay.

signal integrity.

Fast real-time 

throughput 

Assumes isolated CRAs 

and single-scan spectral 

data. Threshold τ needs 

Requires ≥40 sequential 

single-scan robustness, 

Assumes sparse CRAs 

sampling (e.g., Raman/ 

dual-threshold efficacy, 

to be calibrated to 3–5.

threshold performance 

Raman FWHM overlap.

Requires validation of 

computational speed.

and uniform spectral 

validation or median 

heterogeneous data 

Requires testing on 

spectra. adaptive 

(avoids distortion).

dependence, and 

datasets with CR/ 

Requires manual 

preprocessing 

verification.

filtering for 

IR).

(MAF)30
Detects cosmic rays via 

with outlier rejection and 

C2;0;i = 0), fits quadratic 

threshold (t(1;j) = 4σ(1;j)). 

higher) polynomial fit per 

thresholds (5σn primary, 

(depth n≈log2(N) −
3) + 
K-means clustering; 

Allan deviation threshold 

(3 × ADEV) (Equations 7

Shape validation (sharp 

Comparison (NNC)34,35
Normalized covariance 

weighted convolution 

(PF)33
Global third-order (or 

wavenumber; outliers 

rejected at > 3σ noise 

Savitzky-Golay noise 

MAD-scaled Z score 

differences; corrects 

windowed averaging 

central outlier (zero- 

squares (Equation 3).

Recognition (MSR)32
Forward differences 

(DWT+K-means)36–38
DWT decomposition 

(Equations 1 and 2).

polynomial via least 

estimation (σn); dual 

2σn secondary) 
(Equations 5 and 6).

Explicitly excludes 

(D(k;m) = S(k + 1;m) −

rise/fall, width ≤30 

pixels) (Equation 4).

S(k;m)) + dynamic 

similarity (Cnm) + 

and first-order 

deviation.

and 8).

Cosmic Ray Removal
Moving Average Filter 

Polynomial Filtering 

Wavelet Transform 

Nearest Neighbor 

Polynomial Filter 

Multistage Spike 

Missing-Point 

(MPF)31

iScience 28, 112759, July 18, 2025 
3 
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 003: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
Review
ll
OPEN ACCESS

iScience

high-resolution Raman).

(Continued on next page)

removal for nonlinearly 

distorted spectra (e.g., 

High-precision artifact 

Targets faint emission 

analysis: 97.4% land- 

use classification via 

throughput data with 

obscuration & noise.

overlapping peaks & 

Application Context

High-accuracy soil 

Underwater LIBS: 

analysis—resolves 

irregular baselines.

smooth/moderate 

lines and Resists 

Robust trace gas 

chromatography.

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Best for: High- 

baselines.

manual optimization of σ 

Suboptimal Δλ degrades 

Scales poorly with large 

optimized; knot degree 

Less effective for sharp 

performance; sensitive 

fluctuations (B-splines 

Sensitive to segment 

intensive; requires 

to shift magnitude.

polynomial degree 

(over/underfitting). 

Requires adaptive 

Computationally 

boundaries and 

S-ModPoly) for 

datasets unless 

and PCA order.

methods (e.g., 

tuning critical.

robustness.

preferred).

features, robust to noise, 

signals (e.g., underwater 

Fast & automatic: Linear 

KPCA preserves subtle 

physical assumptions, 

O(n) time, scalable for 

(<20 ms, Raman) with 

smooth continuity (S- 

adjusting—no manual 

Robust for obscured 

gases (NH3/O3/CO2).

retains true spectral 

No empirical fitting. 

Adaptive & Fast: No 

Local control avoids 

overfitting, boosting 

sensitivity 3.7× for 

handles complex 

baselines. Rapid 

large data. Self- 

peak tuning.

ModPoly).

profiles.

LIBS).

calibration (avoid under/ 

Requires clear contrast 

underfitting → adaptive 

S-ModPoly) needed for 

Optimize α (smoothing) 

and ε (convergence) for 

balance between noise 

(k)—accuracy drops if 

between artifacts and 

Poor segmentation in 

Tune knots & degree 

reduction and signal 

Requires precise Δλ 

Tunable smoothing: 

PPF leads to over/ 

robust baselines.

methods (e.g., 

over-shifting).

true spectra

suboptimal.

fidelity.

components (Equations 

fitting (orders adaptively 

optimized per segment) 

(BSF)48–51
Local polynomial control 

Least-squares optimizes 

dual-threshold residual 

reconstruction via PCA 

shift (Δλ) isolates signal 

too large) or insufficient 

Fitting (PPF)42–47
Segmented polynomial 

with S-ModPoly variant 

exponential smoothing 

weights α (Equation 23).

Gaussian KPCA (Kij) + 

magnitude must avoid 

noise amplification (Δλ 

for iterative refinement 

small). (Equations 14, 

(Equations 19, 20, 21, 

passes) with adaptive 

Artificial wavelength 

recursive basis (Bj;k). 

separation (Δλ too 

(forward/backward 

9, 10, 11, and 12).

diagnosis (t1, t2); 

via least-squares 

via knots (T) and 

15, 16, and 17).

control points 

solution. Shift 

(Equation 18).

(ATEB)52
Bidirectional 

and 22).

Piecewise Polynomial 

Two-Side Exponential 

Kernel PCA Residual 

Baseline Correction
Wavelength Artificial 

Shift Subtraction 

B-Spline Fitting 

(KPCARD)39,40

Diagnosis 

(WASS)41

Table 1.
Continued

4 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 004: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 004: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 005

```text
ll
OPEN ACCESS

iScience
Review

Raman/IR spectroscopy 

while suppressing noise.

correction (NIR, DPPH/ 

(Continued on next page)

peak-valley distinction 

with smooth baselines.

Baseline correction for 

Pharmaceutical tablet 

Raman, weak signals).

Terahertz & complex 

spectra with smooth/ 

analysis, enhancing 

Automated baseline 

Application Context

distinct peaks (e.g., 

moderate drift and 

spectra—precise 

ABTS) with high 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

baseline/peak 

separation.

accuracy.

wide: Blurs sharp peaks; 

③ Accuracy depends on 

Underfits baseline; and 

(misestimation impacts 

Potential minor artifacts 

Performance sensitive 

Struggles with mixed- 

Trade-offs: ① SE too 

(e.g., negative lobes) 

peaks near baseline. 

Limited flexibility for 

Oversmooths weak 

frequency artifacts 

② SE too narrow: 

window alignment.

mixed-frequency 

to k selection 

(jumps + drift).

from wavelet 

correction).

oscillations.

artifacts.

(geometric integrity) and 

features (e.g., boosts R2 

modeling, robust to drift- 

Key Benefits: Maintains 

spectral peaks/troughs 

from 0.55 to 0.88). Fast 

assumptions—localized 

Raman drift). Preserves 

for large datasets (GC- 

Optimized for Pharma 

noise resistance (e.g., 

peaks via asymmetric 

(classification-ready).

21× lower RMSE vs. 
polynomial fitting).

baselines (e.g., weak 

analysis with strong 

Effective for gentle 

dominated noise 

Preserves signal 

curve/cross-validation).
Explicit baseline 

PCA workflows 

TOF-MS, NIR).

(Raman/IR).

No shape 

penalties.

Structural element width 

Requires wavelet choice 

thresholding for artifact 

Selection: via Variance 

validate against peak 

(2l + 1) must match 

Requires λ tuning (L- 

suppression in noisy 

threshold or Fuzzy 

Tune λ via L-curve; 

threshold controls 

dimensions; RCR 

Optimal Rank-k 

(e.g., db4) and 

peak/trough 

suppression.

adaptivity.

regions.

GSVD.

structural element (width 

frequency baselines (AJ) 

Least Squares (wPLS): 

residuals (fidelity F) and 

(roughness penalty R via 

fitting smooth baselines 

difference regularization 

banks ([h]=[g]) for exact 

details (DJ), using filter 

reconstruction (Mallat) 

(Equations 31 and 32).

2nd-order differences) 
(Equations 33, 34, 35, 

(Equations 24, 25, 26, 

suppressed); residual 

(Sharp peaks/valleys) 

Methods (LSM)69–85
Weighted Penalized 

Operations (MOM)53–59
Erosion/dilation with 

Mollifier convolution 

decomposition (Y = 

Combines weighted 

curvature smoothing 

penalize peaks while 

(D2) in least squares 

and high-frequency 

Asymmetric Least 

Applies asymmetric 

2l + 1). Averaged 
opening/closing. 

enhances features 

(DWT)62–68
DWT decomposes 

(Equations 28, 29, 

i
) to 

U ∑VT) isolates 

Squares (AsLS): 

via second-order 

signals into low- 

baseline (noise 

weights (ωAsLS

optimization. 

(Equation 37).

Rank-k SVD 

and 27).

and 30).

and 36).

Wavelet Transforms 

Morphological 

Decomposition 

Singular Value 

Least Squares 

(SVD)59–61

Table 1.
Continued

iScience 28, 112759, July 18, 2025 
5 
```

[EXTRACTION_LIMITATION: physical PDF page 005: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 005: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Review
ll
OPEN ACCESS

iScience

combined distortions (e. 

complex baselines (e.g., 

Smart baseline fitting for 

spectra/chromatograms 

Complex baselines with 

abrupt baseline shifts + 

SNR spectra (e.g., XRF, 

(Continued on next page)

correction for medium- 

symmetrical noise, and 

(XRF/Raman/HPLC).

Application Context

g., IR spectra with 

smooth baselines, 

baseline.
General-purpose 

NIR, UV-Vis) with 

intensive.
NIR spectra with 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

moderate drift.

gradual drift).

maize).

retention.
N/A
N/A

Computationally heavier 

Overfits faint peaks near 

Requires manual tuning 

airPLS: Underestimates 

Slower; needs sigmoid 

λ-sensitive. IairPLS: 

Computationally 

noisy baselines; 

than AsLS.

of λ1=λ2. 

tuning.

(e.g., NMR drift + Raman 

jumps). Adaptive to both 

adaptation. Effective for 

Handles mixed artifacts 

effective for mild noise. 

Improved RMSE (e.g., 

accuracy (e.g., RMSE 

airPLS: Simple, fast, 

Gaussian/symmetric 

0.09 vs. exponential 
baselines).

0.0187 vs. 0.0531 in 
XRF), fewer edge 

Superior weak-peak 

sharp and smooth 

Automated noise 

noise (e.g., XRF).

IairPLS: Higher 

distortions.

artifacts.

balance peak symmetry 

validation (e.g., XRF) for 

Tune λ (smoothness) via 

L-curve; validate against 

false peak suppression 

robustness in baseline 

(curvature control) via 

sharpness and noise 

suppression) and λ2 

Requires noisy-data 

baseline RMSE and 

Empirical trade-off 

between λ1 (jump 

Optimize λ1/ λ2 to 

peak-interference 

and smoothness.

Validate trade-off 

cross-validation.

in noisy regions.

between peak 

robustness.

correction.

regularization alongside 

i = 0) 

balancing residuals and 

dynamically suppresses 

(noise) while preserving 

capturing weak peaks. 

(IAsLS): extends AsLS 

asymmetric weights to 

artifacts. (Equations 37

Multiple Constrained 

symmetry via left/right 

(exponential in airPLS, 

i) 

Inverse Square Root 

by incorporating dual 

(airPLS) & Improved 

sigmoid weighting (wt

residual equalization 

Adaptive Iteratively 

Unit (ISRU): Inverse 

and fit baselines via 

sigmoid in IairPLS), 

peaks (Equation 43).

frequency baseline 

ISRU(di)) smooths 

Reweighted PLS 

Exclude peaks (wt

(Equations 40, 41, 

Reweighted PLS 

negative residuals 

i = 

transitions, better 

airPLS (IairPLS): 

adaptive weights 

smoothness with 

Asymmetrically 

(arPLS): Logistic 

Improved AsLS 

address mixed- 

AsLS (mcaLS): 

Enforces peak 

penalty term λ 

square root (wt

(Equation 39).

(Equation 44).

and 38).

and 42).

Table 1.
Continued

6 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 006: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
ll
OPEN ACCESS

iScience
Review

(Continued on next page)

spectroscopy, Raman/ 

Fast, scalable solution 

composition analysis).

Probabilistic baseline 

Raman with baseline 

drift and overlapping 

correction for noisy, 

spectra, excelling in 

separation. Ideal for 

spectrometers, agri- 

Application Context

traditional methods.

especially for LIBS/ 

Gold-standard for 

NIR, and complex 

NIR, and industrial 

overlapping-peak 

peaks (e.g., steel 

robustness over 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Spectral signal 

enhancement, 

accuracy and 

baseline/peak 

spectral data.

for portable 

biomedical 

monitoring.

Needs prior β estimation 

weak signals; struggles 

tuning (λi, ε, r); requires 

Computationally heavy 

with irregular baselines.

learning); sensitive to 

Lower accuracy with 

(Bayesian updates). 

Complex parameter 

dictionary selection.

(signal probability).

prior knowledge in 

Slow (dictionary 

inversion A−1.

7.83 × 10−4). Adaptable 
dictionaries handle 

off (e.g., R2 = 0:9647 on 

resilience and accuracy.

accuracy-speed trade- 

manual tuning. Feature 

N/A
Avoids heuristic tuning 

complex peak shapes.

critical peaks (Raman/ 

High precision (RMSE 

N/A
Automation: Reduces 

baselines. Adaptivity: 

smoothness trade-off 

airPLS/AsSL in noise 

3–5× faster than 
SSFBCSP. Balanced 

LIBS) while removing 

Bayesian inference. 

Outperforms arPLS/ 

retention: Preserves 

corn NIR dataset).

Dynamic sparsity- 

Rigorous l0-norm 

(adaptive β;σ;μ). 

minimization via 

via θε.

overlapping peaks (e.g., 

throughput validation for 

real-time processing of 

Raman) and irregular 

agricultural/industrial 

validation for highly 

large datasets (e.g., 

Requires rigorous 

fluorescence/drift).

baselines (e.g., 

Requires high- 

spectrometry).

Learning (SBL/BrPLS): 

baseline and peaks with 

Correction (FBSL-BC): 

Fast baseline correction 

(COF)91–94
Unified high-pass fidelity 

smoothness(Di), via MM 

and signal, using noise 

Learning for Baseline 

adaptive sparse coding 

optimization Equations 

parameters (Equations 

Spectrum Fitting and 

(SSFBCSP): Sparsity- 

constraints (Equations 

via downsampling and 

50, 51, 52, 53, and 54.

separate baseline (zi) 

Baseline Correction 

(H = BA−1),adaptive 

(σ) and amplitude (μ) 

smoothness/sparsity 

based joint fitting of 

Fast Burst-Sparse 

optimized for burst- 

Sparse Bayesian 

adaptation (wi) to 

(Voigt dictionary), 

Bayesian weight 

Representation 

sparsity (θε), and 

Method (SRM)86–90
Simultaneous 

sparse signals 

(Equation 49).

via Sparse 

45 and 46).

47 and 48).

Sparse Representation 

Convex Optimization 

Table 1.
Continued

iScience 28, 112759, July 18, 2025 
7 
```

[EXTRACTION_LIMITATION: physical PDF page 007: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 007: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
Review
ll
OPEN ACCESS

iScience

methods (e.g., Be´ zier) in 

spectroscopy for alloys 

(Continued on next page)

Convex spectral fitting: 

prioritizes stability over 

Embedded Sensing (e. 

precision, robustness, 

MIR spectroscopy for 

throughput spectral 

outperforms manual 

Application Context

clinical/agricultural) 

and soils, handling 

g., Magnetometers).

analysis (Raman/ 

drifting baselines.

Automated high- 

Spectroscopy in 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Error-Sensitive 

and efficiency.

classification.

Robust XRF 

biomedical 

flexibility.

large datasets for kernel 

flexible than B-splines); 

learned filters. Requires 

Dual-network training is 

Poor interpretability of 

intensive and sensitive 

smoothing, parameter 

No local control (less 

constrained to global 

demanding for large 

VAE issues: Over- 

datasets or high- 

Computationally 

computationally 

optimizations.

optimization.

generation 

sensitivity.

convexity.

to β.

preservation and artifact 

(R2 > 0:99 for XRF alloys) 

N/A
Uncertainty-aware VAE: 

x′) 

N/A
Stable (strict convexity) 

correction: dynamically 

N/A
Handles high variability 

Reconstructed ( ̂ux′, ̂σ2

with edge deployment 

(TinyML-VAE NRMSE: 

extraction (95.09% in 

and simple (endpoint 

with transferability to 

automated baseline 

removal with noise- 

MIR breast cancer 

new domains (e.g., 

N/A
Automated, high- 

accuracy feature 

aware precision.

N/A
Self-optimizing 

balances peak 

classification).

interpolation).

0.53–0.66).

soils).

defined by control points 

function balancing peak 

CNNs): ReLU-activated 

composite loss includes 

z); optimizes ELBO 

under noise constraints 

CNN/GAN/VAE)104–112
1D Convolutional 
Neural Networks (1D- 

convolutions with MSE 

optimization (Equations 

local peak preservation 

Autoencoders (VAEs): 

loss) (Equations 62, 63, 

containment, endpoint 

optimization of fitness 

baseline distortion (Az) 

training with generator 

Gaussian latent space 

satisfying convex hull 

l1 reconstruction and 

(EGAN): Adversarial 

(reconstruction + KL 

i (t) , 

interpolation, and 

tangent alignment 

retention (Ap) and 

(Equations 59, 60, 

Fitting87,95,96
Parametric curve 

bi and Bernstein 

discriminator (D); 

Enhanced GAN 

(G) and LSGAN 

64, 65, and 66).

polynomials Bn

(Equation 55).

(Equation 56).

(GA)97–103
Evolutionary 

Variational 

57 and 58).

and 61).

(μz, σ2

Deep Learning (1D- 

Genetic Algorithm 

Be´ zier Curve 

Table 1.
Continued

8 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 008: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 009

```text
ll
OPEN ACCESS

iScience
Review

poly) for Raman/seismic 

often paired with SNV (e. 

(Continued on next page)

correction (7th-degree 

processing for scatter- 

correction for complex 

moisture, temperature).

scattering, NIRS, LIBS) 

prone FTIR data (e.g., 

signals (nonlinearities, 

(FTIR), polymers, and 

Corrects baseline drift 

oil/moisture analysis).

via polynomial fitting, 

N/A
High-order baseline 

noise, interference). 

Application Context

Advanced spectral 

Used in biomedical 

Traditional Chinese 

Optimized for high- 

frequency, sample- 

specific noise (e.g., 

in amplitude-driven 

confounders (e.g., 

Medicine spectral 

g., NIRS nutrient 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

prediction) and 

Empirical pre- 

systems with 

analysis.

spectra.

data.

Ineffective for scattering 

(e.g., complex biological 

Computationally heavier 

baseline-only correction 

Requires careful tuning. 

than MSC due to extra 

cumulative variance in 

Excessive scaling may 

outperform). Limited to 

Nonlinear limitation: 

(needs pairing, e.g., 

variance (geometric 

Risk of overfitting; 

terms and PCA. 

single-spectrum 

Requires >95% 

suppress useful 

normalization.

methods can 

tissues).

PCA.

SNV).

tissues, multicomponent 

specificity (e.g., 97% for 

Simple, effective for low- 

97.4% TCM species ID, 
enhanced NIRS 

N/A
Near-perfect regression 

additive & multiplicative 

complex samples (e.g., 

(R2≈0:99), preserving 

features without over- 

effects (e.g., baseline 

features (e.g., FTIR oil 

analysis: R2 = 0:944).

(scattering/baselines). 

Robust sample-wise 

Highly effective (e.g., 

Preserves chemical 

Superior to MSC for 

temperature effects).

frequency drift (e.g., 

processing handles 

shifts, path-length). 

Crohn’s). Reduces 

Robustly corrects 

systems). High 

99% ginseng 
authentication 

artifacts (e.g., 

heterogeneity 

smoothing.

accuracy).

accuracy).

Cross-validation selects 

polynomial order (n) and 

polynomial order (N) to 

Validate linearity (e.g., 

spectral homogeneity) 

on representative data.

avoid overfitting while 

Assess risk of feature 

geometric influences).

PCA components to 

Requires optimizing 

suppression (e.g., 

avoid overfitting.

removing drift.

Learned Feature Fusion 

stage training: unpaired 

multiplicative (bi) effects 

(mean = 0, variance = 1) 

(LFF) + Residual Dense 

spectrum xk (Equations 

polynomial (∑di~νi) and 

PCA terms (∑gkpk(~ν)) 

Blocks (RDBs). Three- 

contrastive fine-tuning.

67, 68, 69, 70, and 71).

B(λ) = ∑aiλi from y(λ)

pretraining, synthetic 

Enhanced U-Net & 

Linear correction of 

nonlinear baselines 

Variate (SNV)124–126
Normalizes spectra 

via OLS regression 

(EMSC)117–121
Extends MSC with 

against reference 

(Equations 72, 73, 

to reduce scatter/ 

amplitude effects 

for interferents & 

Hybrid Models: 

Detrending (DT)122,123
Subtracts least- 

to eliminate drift 

augmentation, 

additive (ci), & 

squares-fitted 

(Equation 76).

(Equation 77).

polynomial 

and 74).

Scattering Correction
Multiplicative Scatter 

Standard Normal 

Extended MSC 

(MSC)113–116

Correction 

Table 1.
Continued

iScience 28, 112759, July 18, 2025 
9 
```

[EXTRACTION_LIMITATION: physical PDF page 009: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
Review
ll
OPEN ACCESS

iScience

univariate methods.
Applies to spectroscopy 

Applied in spectroscopy 

noise reduction (e.g., oil 

environmental analysis, 

and biomedical models 

imaging (cross-scanner 

method: Cross-scanner 

(Continued on next page)

classification), medical 

harmonization + outlier 

energy disaggregation).

vital in agriculture and 

Robust spectroscopic 

baseline alignment— 

harmonization), high- 

monitoring (NILM) via 

decomposition (e.g., 

Application Context

tumor classification 

robustness + signal 

for generic feature 

Non-intrusive load 

Key for PCA/PLS 

analysis, glucose 

dimensional data 

pharmaceuticals 

(artifact removal, 

(multicollinearity 

monitoring, soil 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

measurement).

spectroscopy, 

sparse signal 

Applied in 

reduction).

analysis.

scaling.

fidelity.

Higher compute cost vs. 

risk). Global scaling (may 

values). Less theoretical 

distributional properties 

Fixes global shifts, not 

magnitude noise (non- 

Assumes Gaussianity 

(non-normal distortion 

disrupt local patterns).

foundations (heuristic 

(eliminates extreme 

zero values may be 

local/multiplicative 

Highly sensitive to 

outliers (min/max- 

amplified). Ignores 

Information loss 

Sensitive to low- 

(vs. ZSN/3-SN).

dependent).

approach).

effects.

Outlier robustness (vs. Z 

drift, preserves spectral 

removal (e.g., rice bran 

adapts across domains 

Removes instrumental 

Boosts robustness via 

scaling for fixed-range 

breast tumors). Cross- 

Sparsity retention (key 

PCA (e.g., 99.7% NIR 

Robust to outliers (vs. 

multicollinearity), and 

score). Noise filtering. 

enhancing. Universal 

for NILM). Preserves 

appliance signatures 

integrity—critical for 

models (e.g., honey 

classification: 97%).

accuracy (97.8% in 

N/A
Simple, universally 

MMN), suppresses 

High classification 

R2 : 0:50→0:987).

accuracy, PLAID/ 

structured noise 

(supports LSNV 

scanner stability.

(96.42–97.65% 

beneficial, and 

noise (reduces 

performance- 

oil analysis: 

accuracy).

WHITED).

variants).

Preserves discriminative 

features while removing 

Targeted non-correlated 

② outlier robustness (vs. 

normalization preserves 

Verify ① z≈0 and σz≈1, 

min-max), and ③cross- 

domain consistency (e. 

preserves predictive 

Normalization: Verify 

scaled values ∈[0, 1] 

Truncation Bounds: 

sparsity (e.g., NILM 

Confirm x ± 3σ (3σ 

(post-truncation).

accuracy: 96.42– 

noise removal, 

harmonization).

g., radiomics 

threshold). 

Verify ∑⃒⃒xj

97.65%).

offsets.

signals.

Normalizes data to [0,1] 

Manhattan norm (sum of 

mean x from each xi to 

Correction (OSC)132–141
Removes Y-orthogonal 

matrix Z (Equations 79, 

variance. Standardizes 

projections of residual 

(Equations 87 and 88).

beyond x ± 3σ, scales 

zi = [xi −(x −3σ)]=6σ 

(MCN)127–131
Subtracts arithmetic 

(ZSN)148–152
Standardizes data to 

via min-max scaling 

zero mean and unit 

noise via PCA/SVD 

to u = 0, σ = 1 via 

absolute values) to 

80, 81, 82, 83, 84, 
and 85).

3-Sigma Normalization 
(3-SN)127,153
Truncates outliers 

inliers to [0,1] via 

L1 Normalization154
scales feature by 

preserve sparsity 

zi = (xi −x) =σ 

(Equation 78).

(Equation 86).

(Equation 89).

(Equation 90).

center data 

Z Score Normalization 

Orthogonal Signal 

Data Normalization
Mean Centering 

(MMN)127,142–147

Normalization 

Min-Max 

Table 1.
Continued

10 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 010: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
ll
OPEN ACCESS

iScience
Review

CARS-PLSR for kiwifruit 

classification (e.g., brain 

Variance stabilization for 

compression for skewed 

data (e.g., TOC removal: 

Precision spectroscopy: 

Spectroscopic analysis 

enrichment). Parametric 

Resolves emission lines 

Enables 100% accurate 

(Continued on next page)

Angular similarity tasks 

(e.g., cosine distance). 

data (NIR absorbance, 

soil carbon prediction). 

(LITES), CO monitoring 

phosphorus prediction 

hyperspectral imaging. 

binding quantification, 

analysis (TDLAS, 0.53 

spectrometers: Better 

Spectral/exponential 

skewed distributions.

Dendrobium species 

(R2 = 0:81), and gas 

LIBS preprocessing: 

(e.g., Li I 670.8 nm). 

Application Context

reduction (e.g., VN- 

Methane detection 

via remote sensing 

Direction-sensitive 

sugar prediction). 

(e.g., Cu(II)-DOM 

humic substance 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Dimensionality 

ppm accuracy).

CH4 detection, 

(Vis-NIR), soil 

MR analysis).

classification.

abrupt noise 

Miniature 

89%).

c > 0). Less flexible than 

data (requires shifting for 

overfits noise if too high; 

(signal power spectrum) 

(angle-focused). Noise- 

Cox for power-law data).

Limited to non-negative 

depends on n, requiring 

Requires accurate Pss(ν)

alternatives (e.g., Box- 

suppression and peak 

sensitive (non-sparse- 

Excludes non-positive 

Compression efficacy 

and and Pnn(ν) (noise 

Polynomial degree N 

window size M blurs 

Ignores magnitude 

features if too large.

data (requires xi + 

distortion requires 

careful tuning of σ.

power spectrum) 

Balancing noise 

careful tuning.

negatives). 

optimized).

estimation.

Reduces high-frequency 

stabilizes variance, and 

moments up to order N 

2.35× in methane 
detection) without peak 

suppression (vs. SGF in 

100 ppm CH4 detection 
limit (vs. SGF’s 120 

contrast (100% PPCA 

accuracy). Compacts 

normalizes skewness, 

dynamic ranges (e.g., 

RMSEP = 128 in pulp 

normalizes skewness, 

SNR-adaptive cases). 

data (88.6% lossless 

noise while retaining 

similarity. Enhances 

Improves SNR (e.g., 

spectral reduction).

(requires xi + c > 0)
Stabilizes variance, 

Preserves spectral 

Preserves cosine 

and compresses 

Reduces outliers, 

optimizes feature 

spectral features. 

(unlike fixed GF). 

quality analysis).

Adaptive cutoff: 

and Pnn(ν) estimation.
Superior noise 

distributions.

fc≈1 =(2πσ).

distortion.

enhances discrimination 

inputs (requires xi ≥0); 

Requires accurate Pss(ν)

Ensure l2 normalization 

Hyperparameter tuning 

Optimal σ tuning: Avoid 

(residual noise) or over- 

polynomial degree (N).

angular relationships.

Ensure input stability 

Ensure non-negative 

shift data if negative 

window size (M) and 

without distorting 

under-smoothing 

smoothing (peak 

Optimal tuning of 

for optimal n.

distortion).

(xi + c). 

Nonlinearly compresses 

Gaussian kernel G(x) = 

. Cutoff 

2M + 1): smoothed 
output p(k) corresponds 

to the central fitted value 

(GF)160,161
Convolves spectra with 

weighting observations 

system response in the 

values with parametric 

polynomial fitting (size 

frequency fc≈1 =(2πσ)

Normalization155,156
Scales by Euclidean 

(SGF)162–168
Sliding-window local 

signals by adaptively 

(WF)169–172
optimally estimates 

based on noise and 

Converts nonlinear 

norm: zi = xi=‖x‖2 

relationships into 

zi = logb(xi + c)

e−(x2=2σ2)=
2πσ2
√

additive space 

(multiplicative) 

1
n

i 

(Equation 91).

(Equation 92).

control: zi = x

(Equation 93).

(Equation 94).

(Equation 95).

1/n Power 
Transformation (1/n- 

Savitzky-Golay Filter 

Filtering & Smoothing
Gaussian Filtering 

Transformation 

Wiener Filtering 

Logarithmic 

L2 (Vector) 

(LT)157,158

PT)159

Table 1.
Continued

iScience 28, 112759, July 18, 2025 
11 
```

[EXTRACTION_LIMITATION: physical PDF page 011: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
Review
ll
OPEN ACCESS

iScience

denoising (Zn extraction, 

Motion artifact removal: 

analysis. ESR/THz-TDS 

analysis. Spectroscopic 

(Continued on next page)

suppression). Glucose 

Raman (real-time noise 

resolution (vs. SGF).
suppression vs. SGF. 

NO2 cavity ring-down 

reduction). LIBS steel 

isotopologues (high- 

signal enhancement.

signal enhancement.

Application Context

analysis). Nonlinear 

Structural vibration 

NIR spectroscopy.

signal processing 

correction). QCL 

speed precision).

GFRP thickness 

(transient noise 

Cu/Co impurity 

(beyond KF/WF 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Spectroscopic 

assumptions).

analysis (drift 

Performance affected by 

computational cost than 

methods (e.g., WF) due 

oversmoothing of sharp 

reference frequency ωr 

inaccurate A, H, Q, R. 

(sensitivity to wavelet 

to recursive updates.

Sensitive to a, r, and 

Computational load: 

signals; sensitive to 

distortion (potential 

Higher than static 

Basis dependency 

choice). Transient 

Limited to AM/FM 

Model sensitivity: 

step-size. Higher 

features).

selection.

LMS/KF.

Kalman gain Kk, reduces 

nonlinear environments; 

(↓16.4%→3.7% via THz- 

(+32 dB SNR gain in ESR 

SNR improvement: 3.53 

thickness error to 3.7% 

Classification accuracy: 

δ13C/δ18O) 7-fold, and 

40% (0.38 → 0.17 g/L).

3–4 dB SNR gain (UV- 
Vis) and R2 > 0:99 f for 

9.12×, accelerating 
isotope analysis (CO2 

cutting PLS RMSE by 

Higher adaptability in 

Employs MAD-based 

TDS) with fast sparse 

Minimizes MMSE via 

processing; achieves 

high noise reduction 

NO2 detection limits 

(Equations 96 and 97).
ppm). 40% higher 

noise estimation, 

40% → 90.25%.

reducing GFRP 

(spectroscopy). 

spectroscopy).

concentration 

prediction.

→ 130.64 

Requires tuning of Step- 

size bounds (umax, umin), 

Requires: Wavelet basis 

frequency (ωr) selection, 

estimation (e.g., MAD). 

Threshold tuning (noise 

Convergence threshold 

Sigmoid steepness (a), 

and Error exponent (r). 

Must satisfy β < n=λmax 

(δ) tuning, and AM/FM 

Daubechies), Optimal 

(k = [log2 N]), Noise 

accuracy; recursive 

decomposition level 

Requires Reference 

updates minimize 

removal vs. signal 

Verify A, H, Q, R 

for convergence.

signal suitability 

posterior error 

k .

selection (e.g., 

covariance P−

verification.

fidelity)

1 + e−a|x|)](
e|x|r −
1
)

to 

107, 108, 109, and 110).

weighting: Kalman gain 

Adaptive demodulation 

component extraction). 

Iterative decomposition 

frequency estimate SD 

(sensor data). Optimal 

(dominant component 

processing). Stopping 

δ ≤0:001) (Equations 

(KF)173–179
Recursive estimation: 

measurement update 

(Equations 101, 102, 

j
2 log2(Nj)
√

criterion (Iterates until 

Time update (model 

LMS weight updates 

wavelet coefficients. 

(Equations 105, 106, 

or 

111, 112, 113, 114, 
and 115).

Kk minimizes error 

frequency domain 

(Equations 98, 99, 

with sigmoid-step 

Denoising (WSD)183–186
Applies universal 

j
2 ln N
√

level-dependent 

u = [−0:5 + 1 =
(

(Hilbert-based 

covariance Pk 

103, and 104)

prediction) + 

and residual 

threshold 

and 100).

λ = σNoise

λj = σNoise

control: 

Wavelet Shrinkage 

Kalman Filtering 

Hilbert Vibration 

Neural Network 

Adaptive Filter 

Decomposition 

(NNAF)180–182

(HVD)187–191

Table 1.
Continued

12 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 012: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 012: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
ll
OPEN ACCESS

iScience
Review

computational simplicity 

derivatives & SNV in low- 

Spectral preprocessing: 

(competitive R2 vs. NW 

component detection in 

prediction (R2 = 0:66), 

(Continued on next page)

particulate systems (e. 

detection (R2 = 0:84), 

features where integer 

clean, high-resolution 

derivatives), Real-time 

Agriculture: Cadmium 

chlorophyll estimation 

Superior for nonlinear, 

Paired with ML (e.g., 

monitoring (balances 

speed). Outperforms 

modeling. Strengths: 

low-contrast spectral 

Classification tasks: 

g., enzyme placebo 

granules). Real-time 

noise suppression & 

Application Context

Baseline correction 

Primarily useful for 

particulate system 

is prioritized over 

Superior for trace 

Geoscience: Soil 

reservoir volatility 

monitoring (2ND 

SNR conditions.

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

spectra where 

organic matter 

derivatives fail.

crystallization 

(R2 = 0:86). 

derivatives). 

robustness.

SVM).

Accuracy limited by step 

Require careful selection 

particularly near spectral 

cost (matrix ops, gamma 

specific optimization to 

Potential blurring of fine 

features vs. polynomial 

necessitating dataset- 

degrades performance.

Amplifies fluctuations. 

Parameter sensitivity: 

Higher computational 

parameter sensitivity 

methods (e.g., SGD). 

empirical tuning of α.

functions). Requires 

of n and p to avoid 

and edge artifacts, 

maintain accuracy, 

Noise sensitivity: 

Truncation error: 

Suboptimal m/ h 

boundaries.

size (h).

on hyperspectral (crops, 

efficiency: Simple, non- 

high-resolution spectra.

100% SVM accuracy in 
NIR wood ID), with 

suppression, high SNR. 

Fast computation (real- 

time capable). Superior 

segregation index 0.71).

some cases). Validated 

Outperforming FDM in 

noise robustness while 

features (e.g., enabling 

polynomial order p) for 

chemometric models.

iterative calculations. 

Suitable for smooth, 

trace detection (e.g., 

(+17% correlation in 

tunable parameters 

optimal smoothing- 

features better than 

preserving spectral 

(window size n and 

Captures nonlinear 

enzyme granules, 

integer derivatives 

feature resolution.

Computational 

Strong noise 

soil, oil) and 

sampling interval (h) and 

Low-noise input data to 

Requires tuning Window 

and Polynomial order (p, 

(smoothing window) and 

chlorophyll, 0.6-order for 

Balance resolution and 

Examples: 0.3-order for 

Requires optimized m 

noise sensitivity. Tune 

size (n, typically ≤25) 

Optimize order α to 

Requires Constant 

usually 2ND or 3rd).

soil organic matter

truncation limit k. 

step size h and 

avoid artifact 

amplification.

h (gap size).

adjacent points (yi, yi −1, 

i, 

smoothing + derivatives. 

s , p(1)
s , p(2)
s ) (Equations 

117, 118, 119, 120, 121, 
and 122).

1-points window) for yi. 
First derivative: (yi −

k = 20 for computational 

Method (FDM)22
Discrete differentiation: 

error O(h)) and Second 

matrix Dα with gamma- 

sparse lower-triangular 

yi + 1). First derivative (y′

Polynomial fitting over 

values and derivatives 

(yi + 1 −2yi + yi −1)=h2 

difference coefficients 

O(h2)) (Equation 116).

Least-squares fitting. 

Computes smoothed 

dk derived from Γ(z) , 

efficiency) (Equations 

coefficient sets (e.g., 

Smoothing: moving- 

fractional differential 

sliding windows for 

Convolution-based: 

average filter (2m + 

i ,error 

matrix truncated at 

124, 125, and 126).

Employs an n × n 

implemented as a 

derivatives using 

yi −1)=h, Second 

weighted finite 

Approximates 

via predefined 

(Equation 123).

derivative (y′′

derivative: 

derivative 

p(0)

Gru¨ nwald-Letnikov 

Spectral Derivatives
Finite Difference 

Fractional-Order 

Norris-Williams 

Savitzky-Golay 

Derivative (GL- 

FOD)62,200–204

Derivatives 

(SGD)192–197

Derivatives 

(NWD)198,199

Table 1.
Continued

iScience 28, 112759, July 18, 2025 
13 
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 013: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
Review
ll
OPEN ACCESS

iScience

cability.Columns Description:1. Category: Broad classification of preprocessing methods, encompassing cosmic ray removal, baseline correction, scattering correction, normalization, filtering 

tion).3. Core Mechanism: Fundamental principle or mathematical operation (e.g., Least-squares fitting, adaptive sparse coding).4. Validation Need: Empirical validation requirement (Yes/No) 

The table systematically evaluates seven key dimensions of common spectral preprocessing methods, emphasizing their theoretical foundations, practical trade-offs, and domain-specific appli­

and smoothing, spectral derivatives, and data information mining.2. Method: Names of specific techniques within each category (e.g., Savitzky–Golay smoothing, multiplicative scatter correc­

with typical approaches (e.g., noisy-data validation, manual validation).5. Advantages: Key strengths of each method (e.g., preserves spectral details, computationally efficient).6. Disadvan­

tages: Limitations and trade-offs (e.g., computationally intensive, poor interpretability of learned filters).7. Primary Role & Application Context: Dominant use cases (e.g., robust XRF spec­

These constraints demand algorithmic solutions. We 
systematically categorize and evaluate computational CRA 
removal methods, progressing from heuristic to model-based 
approaches.

Hyperspectral: Extends 

Application Context

accuracy with ML). 

Handwritten paper 

2D correlation for 
deeper feature 

analysis (>99% 

Category 
Method 
Core Mechanism 
Validation Need 
Advantages 
Disadvantages 
Primary Role & 

Authentication: 

Moving average filtering
For single-scan spectral data where replicate measurements are 
unavailable, cosmic ray artifacts (CRAs) must be corrected in 
real-time. The moving average filter (MAF) achieves this by sta­
tistically detecting and excluding CRA-corrupted points before 
performing localized smoothing. While computationally efficient, 
MAF’s uniform-weight averaging inherently blunts legitimate 
sharp spectral features adjacent to CRAs—a limitation intrinsic 
to linear filtering approaches.

extraction.

Computationally heavy 

sufficient samples per 

operations. Requires 

class (sk) for stable 

tensor construction.

due to 3D tensor 

The algorithm first computes a first-order difference 
∇Yt = Yt −
Yt −1 to amplify CRA-induced transient spikes while 
suppressing low-frequency baseline drift. A modified Z score 
(Equation 1) then isolates these anomalies30:

correlations missed by 

methods. Significantly 

paper authentication).

⎧
⎨

zt = 0:6745 × (∇Yt −
M)
MAD
M = median{∇Yt};
MAD = median{|∇Yt −
M|}

performance (e.g., 

Captures latent 

removal-based 

⎩

enhances ML 

(Equation 1) 

where Yt represents the spectral intensity at wavenumber point 
t(t = 2;3;…;n), the 0.6745 factor calibrates the median absolute 
deviation (MAD) to match the standard deviation of Gaussian- 
distributed noise. A threshold τ (typically 3–5) is applied to flag 
and exclude CRA-corrupted points from smoothing. The final 
filtered spectrum ~Yt is reconstructed via selective windowed 
averaging (Equation 2):

accuracy) in models like 

PCA-LR, PLS-LR, KNN, 

gains (<10% → >99% 

Confirm performance 

RF, CNN.

∑
m

∑
m

~Yt = 1

Yt + k × 𝕀(|zt + k| < τ);
w =

𝕀(|zt + k| < τ)

3D correlation matrices, 
Final output has w′′ = w3 

and augmented sample 

128, 129, 130, and 131).

ω

Uses sequential Hilbert 

convert 1D spectra into 

k = −m

k = −m

equivalent resolution 

size (Equations 127, 

(Equation 2) 

transforms (HT) and 

tensor products to 

where the indicator function 𝕀( ⋅) ensures only non-CRA points 
contribute, and the half-width m adjusts smoothing intensity. 
This approach achieves real-time cosmic ray correction with 
robust artifact removal and computational efficiency, but trades 
off spectral resolution (near affected regions) and sensitivity to 
window size tuning.

Correlation Method 

Mining
Three-Dimensional 

Missing-point polynomial filters
While MAF provides a foundational approach to spike rejection 
through linear averaging, the Missing-Point Polynomial Filter 
(MPF) advances this paradigm by strategically excluding CRA- 
corrupted points during polynomial regression, thereby preser­
ving spectral features adjacent to artifacts with higher fidelity31:

(3dCM)205,206

troscopy for alloys and soils).

Table 1.
Continued

∑
m

∑
n

Data Information 

⎧
⎨

βn;iij + εi

ys + k =

C2;k;iys + k −i;
yi =

i = −m

j = 0

⎩̂

k = −
m; …; m;
y→= X β→+ ε→;
b→= (X′X)−1X′

(Equation 3) 

14 
iScience 28, 112759, July 18, 2025 
```

[EXTRACTION_LIMITATION: physical PDF page 014: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
iScience
Review

Unlike conventional Savitzky-Golay smoothing, which applies 
symmetric convolution to all points, MPF explicitly omits the cen­
tral outlier (e.g., ys) by enforcing zero convolution weights 
(C2;0;i = 0). By fitting a quadratic polynomial (n = 2) to the re­
maining points within [s −
m; s + m], MPF computes a cor­
rected value ̂ys purely from neighboring data, minimizing distor­
tion while retaining computational efficiency. The regression 
coefficients β→= (β0; β1; β2)T are derived via least-squares mini­
mization, where X is the Vandermonde matrix of terms ij , and ε→

represents residuals.

This approach is particularly suited for isolated cosmic ray 
spikes in uniformly sampled spectra (e.g., Raman or IR), elimi­
nating artifacts without the spectral broadening associated 
with MAF.

Multistage spike recognition
Multistage spike recognition (MSR) algorithm32 improves upon 
standard cosmic ray removal methods (e.g., MPF) by integrating 
adaptive dynamic thresholds, iterative statistical validation, and 
signal-shape constraints. This automated technique accurately 
discriminates and corrects cosmic ray artifacts in time-resolved 
Raman spectra without distorting authentic chemical variations.

The algorithm processes spectral data S(i;j) (where i = tempo­
ral sampling points, j = wavenumbers) by first computing forward 
differences to enhance transient signals:

{ D(k;m) = S(k + 1;m) −
S(k;m)

(Equation 4) 

k = 1; …; i −
1;
m = 1; …; j

Potential cosmic ray spikes are identified through iterative 
statistical filtering, where deviations in D(k;m) are compared 
against a dynamic threshold t(1;j) = 4σ(1;j). Here, σ(1;j) is the 
locally recalculated standard deviation after excluding outlier 
to avoid bias. False positives are minimized by requiring 
spikes to exhibit a sharp rise followed by an immediate return 
to baseline. For apodized spectra, a secondary threshold 
(empirically set to 0:5σ(1;j)) corrects spike shoulders while en­
forcing a maximum width constraint (≤30 pixels) to prevent 
overcorrection.

Validated across diverse experimental conditions, MSR dem­
onstrates robust performance—particularly in datasets with 40– 
50+ sequential spectra—due to its adaptive thresholding, which 
reduces sensitivity to parameter selection and baseline drift.

Polynomial filters
After MSR identifies cosmic ray spikes through adaptive thresh­
olds and signal-shape constraints (e.g., sharp rise/fall within ≤30 
pixels), polynomial filtering (PF)33 corrects the affected regions 
via localized polynomial interpolation. This automated method 
preserves underlying spectral features while minimizing artifacts 
by leveraging dataset-wide consistency. PF achieves this by:

(1) Global polynomial fitting – Fitting a third-order (or higher) 

polynomial across all spectra at each wavenumber to 
establish the expected intensity distribution.
(2) Outlier rejection – Flagging data points exceeding 3× the 

standard noise deviation as cosmic ray artifacts while re­
taining genuine Raman peaks.

ll
OPEN ACCESS

(3) Parameter efficiency – Requiring only two adjustable pa­

rameters (polynomial order and threshold multiplier), 
enabling batch processing of homogeneous datasets.

For heterogeneous datasets, supplemental techniques (e.g., 
manual validation or median filtering) ensure accuracy without 
distorting true spectral features. PF’s robustness and minimal 
user intervention make it ideal for high-throughput Raman appli­
cations where manual inspection is impractical.

Nearest neighbor comparison (NNC)
PF relies on global polynomial fits for CRA removal, whereas the 
nearest neighbor comparison (NNC)34,35 method enhances 
robustness by incorporating spectral covariance-based cross- 
validation, dynamically identifying anomalies through spatial com­
parison to maintain inter-spectral coherence in single-scan data­
sets. The algorithm quantifies spectral similarity using normalized 
covariance:

Cnm =
(Sn⋅Sm)2

(Sn⋅Sn)(Sm⋅Sm)
(Equation 5) 

where, ‘‘⋅’’ denotes the dot product between spectra Sn and Sm, 
with higher values indicating greater similarity. For each spectrum, 
NNC computes its closest match by maximizing Cnm, then esti­
mates local noise characteristics via Savitzky-Golay (SG) 
smoothing:

√
√
√
√
(Equation 6) 

∑
M

σn = 1

[Sn(k) −
Sn(k)]2

N

k = 1

Here, Sn(k) represents the SG-smoothed signal, and σn is the 
noise standard deviation. CRAs are flagged where the raw- 
smoothed residual exceeds 5σn (primary threshold), while a sec­
ondary threshold at 2σn captures broader, low-intensity anomalies 
in neighboring pixels. Artifacts are replaced using values from the 
best-matched spectrum, ensuring minimal distortion of genuine 
features. Unlike multi-scan methods, NNC’s single-scan design 
eliminates cumulative read noise, optimizing efficiency without 
compromising signal integrity—critical for time-sensitive studies. 
The method’s dual-threshold approach balances sensitivity and 
specificity, while its automated, statistics-driven workflow mini­
mizes false positives even in spectrally variable datasets when 
combined with preprocessing (e.g., baseline correction).

Wavelet transform methods
Wavelet-transform methods complement spatial-correlation- 
based techniques like NNC by employing multi-resolution decom­
position to isolate CRAs while preserving fine spectral features 
across frequency scales. These artifacts manifest as narrow, 
high-intensity distortions in Raman spectra, obscuring underlying 
chemical information.36 The hybrid approach integrates discrete 
wavelet transform (DWT) and k-means clustering (KMC): each 
spectrum undergoes n-level wavelet decomposition, splitting 
into approximation (am

jn;k) and detail coefficients (dm

j;k), with decom­
position depth n determined by 2n + 3≈N (where N is spectral 
length). Unlike genuine Raman signals (characterized by 

iScience 28, 112759, July 18, 2025 
15 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
Review
ll
OPEN ACCESS

Lorentzian/Gaussian/Voigt profiles), CR spikes generate random 
high-frequency wavelet coefficients. K-means clustering then 
minimizes intra-cluster variance37 to isolate outliers:

∑
K

∑
nl

2
(Equation 7) 

J =

x(l)

i
−
cl

l = 1

i = 1

where, cl represents cluster centroids and nl their coefficient 
counts. An adaptive threshold rj—scaling linearly for broad 
Raman peaks or with a square root function for sharp features— 
ensures dynamic artifact detection. The algorithm incrementally 
increases cluster count Cnum until the largest cluster’s radius falls 
below rj, classifying non-clustered coefficients as CR spikes; 
these are replaced with centroid values, while unclustered coeffi­
cients retain original values to preserve spectral diversity. Finally, 
inverse DWT reconstructs the corrected spectrum.

For enhanced detection of multi-pixel CR events, lag 
plots further discriminate artifacts: Raman peaks form lemnis­
cate patterns along y = x, whereas CR-induced deviations 
(Di = yi + 1 −
yi) appear as statistical outliers. A DWT filter ex­
tracts residuals (δi = Di −
D) and the Allan deviation (ADEV) 
provides a noise-robust threshold38:

√
√
√
√
(Equation 8) 

ADEV =
1
2(N −
2)

∑
N −1

(Di + 1 −
Di)2

i = 1

Spikes exceeding 3 × ADEV (98% confidence) are interpo­
lated, with adjacent points flagged to capture broader artifacts. 
This method excels for CR spikes narrower than Raman peaks 
but faces limitations in low-resolution datasets where their 
widths overlap. Automated parameter optimization ensures 
scalability for large spectroscopic datasets, offering a robust 
alternative to spatial-correction methods like NNC without 
requiring multi-scan averaging

Kernel principal component analysis residual diagnosis
Wavelet transforms decompose signals in the frequency domain 
to isolate noise. In contrast, Kernel PCA Residual Diagnosis 
(KPCARD)39 adopts a machine learning framework, leveraging 
kernel-induced feature spaces to detect and correct nonlinear 
artifacts while preserving subtle spectral features—an essential 
capability for high-precision applications. The foundation of 
this approach lies in principle component analysis (PCA), which 
decomposes a spectral dataset X ∈ℝn×p (with n spectra and p 
channels) via singular value decomposition (SVD) of its covari­
ance matrix C = XTX expressing the data as:

X = TPT + E
(Equation 9) 

where T contains scores, P denotes loadings (principal compo­
nents), and E represents residuals. The principal components 
are derived from the eigenvalue problem:

Cvk = λkvk
(Equation 10) 

16 
iScience 28, 112759, July 18, 2025 

iScience

where, λk and vk correspond to explained variance and eigen­
vector directions, respectively.

However, while PCA excels at modeling smooth spectral var­
iations, it falters with sharp CRAs due to its linearity constraint. 
To address this, KPCARD extends the framework to Kernel 
PCA (KPCA)40 by nonlinearly mapping the data into a high- 
dimensional space H via a Gaussian kernel:

(

)

2

−
xi −
xj

Kij = exp

(Equation 11) 

2σ2

where σ adjusts the sensitivity to spectral distances. KPCA then 
applies PCA in H, enabling the extraction of nonlinear principal 
components that better isolate CRAs from genuine spectral 
bands.

The residual diagnosis stage introduces a dual-threshold 
mechanism (global and local) to optimize artifact detection:

{ t1 −j = λ1 −j⋅clupper j

t2 −ij = λ2 −ij⋅nij orig
(Equation 12) 

where the global threshold t1 −j leverages confidence intervals 
(clupperj), while the local noise threshold t2 −ij incorporates sec­
ond-derivative estimates (nij orig), ensuring robustness against 
noise fluctuations. Residuals exceeding both thresholds are 
flagged as CRAs; corrupted regions are then reconstructed via:

∑
r

xri = axnn + b1 +

ckvk
(Equation 13) 

k = 1

where xnn denotes a neighboring uncorrupted reference spec­
trum, a dynamically scales the intensity for spectral matching, 
b1 corrects baseline deviations, and ∑ckvk reconstructs fine 
spectral features through a weighted (ck) linear combination 
of retained principal components (vk). By synergizing adaptive 
threshold detection with PCA-based reconstruction, this 
approach ensures robust artifact removal while faithfully preser­
ving the intrinsic Raman spectral profiles.

Cosmic ray removal: algorithm performance comparison
CRA correction methods span a spectrum balancing efficiency 
and precision. Rapid single-scan techniques (e.g., MAF) utilize 
statistical thresholding for real-time applications but may distort 
adjacent spectral features. Localized fitting approaches (e.g., 
missing-point polynomial filters, MPF) preserve fidelity by 
excluding corrupted points during interpolation, while multistage 
spike recognition (MSR) employs adaptive dynamic thresholds 
for robust iterative validation in time-resolved datasets.

For global optimization, PF fits homogeneous data efficiently 
but struggles with complex spectral variations. NNC leverages 
spectral covariance for artifact replacement, proving effective 
in dynamic systems. Wavelet-based methods excel in discrimi­
natory power through multiscale decomposition and clustering, 
albeit requiring parameter tuning. At the highest precision tier, 
KPCARD enables nonlinear artifact detection at increased 
computational cost.
```

[EXTRACTION_LIMITATION: physical PDF page 016: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
iScience
Review

Method selection hinges on a triad of factors: artifact 
morphology (isolated spikes vs. distributed noise), dataset dy­
namics (static homogeneity vs. temporal variability), and accu­
racy-speed trade-offs—from rapid preprocessing (MAF/MPF) 
to critical applications requiring maximal feature preservation 
(wavelet/KPCARD).

BASELINE CORRECTION

After addressing high-frequency CRAs through thresholding or 
wavelet-based removal, spectroscopic preprocessing shifts to 
correcting baseline distortions—systematic low-frequency shifts 
caused by scattering, fluorescence, or detector drift. Unlike 
sparse CRA spikes, these broad interferences obscure true 
spectral features and skew quantitative analysis. Effective 
correction must disentangle analyte signals from background 
without distorting peak morphology, a task approached through 
physical/statistical models (e.g., polynomial fitting and asym­
metric least squares), adaptive algorithms (e.g., penalized 
splines and iterative optimization), and machine learning (e.g., 
autoencoder-based detrending). The choice hinges on spectral 
complexity: simple baselines may succumb to linear models, 
while complex interferences demand data-driven adaptability. 
Below, we dissect these methods, balancing mathematical rigor 
with practical trade-offs.

Wavelength artificial shift subtraction
Wavelength artificial shift subtraction (WASS) is a computational 
baseline suppression technique that isolates spectral signals by 
leveraging artificial wavelength shifts instead of empirical base­
line fitting. The method decomposes an observed spectrum 
P(λ) into background B(λ) and signal S(λ):

P(λ) = B(λ) + S(λ)
(Equation 14) 

The key innovation lies in applying a small spectral displace­
ment Δλ via a translation matrix T, generating a shifted spectrum 
P′ = P⋅T. The difference between the original and shifted 
spectra is governed by a transfer matrix H:

ΔP = P −
P′ = H⋅P;
H = E −
T
(Equation 15) 

where E is the identity matrix. The signal component S is then 
derived through least-squares minimization of the residual 
error:

‖ΔP −
H⋅S‖2
(Equation 16) 

S = argmin

S

yielding the closed-form solution:

(

)−1⋅HTΔP
(Equation 17) 

S =

HTH

WASS is particularly effective in underwater LIBS, where it en­
hances faint emission lines obscured by broadband scattering.41

However, its performance hinges on careful calibration of 
Δλ—excessive shifts may amplify noise, while insufficient dis­
placements fail to separate the baseline.

ll
OPEN ACCESS

Polynomial fitting
Unlike WASS, which relies on physical spectral shifts, polynomial 
fitting (PF) provides a model-free approach to baseline estima­
tion. However, traditional single-polynomial fitting suffers from 
order sensitivity—high-order polynomials introduce oscillations, 
while low-order polynomials underfit complex baselines.42,43

Piecewise polynomial fitting (PPF) addresses this limitation by 
adaptively segmenting the spectrum and fitting independent 
polynomials to each region44,45:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

b1 + α1x + ⋯+ αp1xp1

x1 ≤x ≤seg1

b2 + β1x + ⋯+ βp2xp2

seg1 < x < seg2

b =

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

⋮

⋮

bn + γ1x + ⋯+ βpnxpn

segn < x < xn

(Equation 18) 

where b is the fitted baseline, x1; xn define the spectral bound­
aries, seg1; …segn partition the spectrum, and p1; …; pn are indi­
vidually optimized polynomial orders per segment.

Recent 
refinements, 
such 
as 
S-ModPoly, 
integrate 
sliding-window 
segmentation 
and 
iterative 
refinement, 
reducing processing times to <20 ms for Raman spectra 
while eliminating inter-segment discontinuities.46 PPF’s flex­
ibility has proven especially powerful in chromatographic 
soil analysis, where coupling polynomial baselining with 
vector normalization achieves 97.4% accuracy in land-use 
classification.47

B-spline fitting method
B-spline fitting (BSF) offers a flexible and robust approach to 
spectral baseline correction, combining low-degree polyno­
mials with localized control to avoid overfitting while maintain­
ing smoothness. Unlike traditional polynomial fitting, BSF de­
composes the spectral domain into segments defined by a 
knot vector T = {t0; t1; …; tN + 2k}, ensuring each segment is 
influenced only by nearby control points.48 This localized 
adaptability makes BSF particularly effective in handling com­
plex spectral variations, such as overlapping peaks and irreg­
ular baselines.

The BSF curve for an n- point dataset {(xi; yi)}n

i = 1, is con­
structed using piecewise polynomial basis functions Bj;k(xi), 
where k denotes the polynomial degree (e.g., cubic splines 
with k = 3). The fitted curve is expressed as 48–50:

∑
N + k

si =

cjBj;k(xi)
(Equation 19) 

j = 0

where cj are control coefficients, and the basis functions are 
defined recursively. Starting from piecewise constant functions 
for k = 0:

{

1
tj ≤x ≤tj + 1
0
otherwise
(Equation 20) 

Bj;k = 0(x) =

iScience 28, 112759, July 18, 2025 
17 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
Review
ll
OPEN ACCESS

higher-order B-splines (k > 0) are computed via:

Bj;k(x) =
x −
tj
tj + k −
tj

Bj;k −1(x) +
tj + k + 1 −
x
tj + k + 1 −
tj + 1

Bj + 1;k −1(x)

(Equation 21) 

The fitting process employs least-squares optimization to 
determine the optimal control points C (The control polygon 
formed by C = [c0; c1; …; cN + k]T):

[

]−1PTY
(Equation 22) 

PTP

C =

minimizing the error ‖Y −
PC‖2, where P is the B-spline basis 
matrix and Y the observed spectral intensities.

By adjusting the knot density and polynomial degree, BSF bal­
ances smoothness and flexibility, outperforming conventional 
methods in scenarios like trace gas detection (demonstrating 
3.7× higher sensitivity for NH3, O3, and CO2).51 Its local control 
prevents distortions from isolated noise spikes, while the recur­
sive basis ensures computational efficiency—critical for pro­
cessing large-scale spectral datasets.

Two-side exponential fitting
The automatic two-side exponential (ATEB) method provides an 
effective solution for baseline correction through its bidirectional 
exponential smoothing approach. While B-spline fitting’s geo­
metric flexibility makes it ideal for modeling smooth baselines, 
ATEB’s dynamic adaptation mechanism specializes in handling 
baseline drift while effectively eliminating edge artifacts, though 
it faces challenges with rapid signal fluctuations compared to 
localized methods like B-splines.

At the core of ATEB’s operation lies a weighted moving 
average process that self-adjusts based on spectral characteris­
tics. The method calculates the baseline estimate St at each 
point t through the recursive relation:

St = αxt + (1 −
α)St −1;
t > 1
(Equation 23) 

where xt represents the raw signal intensity and the smoothing 
factor α(0 < α < 1) controls the trade-off between noise suppres­
sion and baseline tracking responsiveness. Lower values of α 
provide stronger smoothing, while higher values allow quicker 
adaptation to baseline variations.

ATEB’s distinctive feature is its bidirectional processing, 
combining results from forward (from t = 1 to n) and backward 
(from t = n to 1) passes to cancel out edge distortions that 
commonly plague one-sided smoothing methods. The algo­
rithm iterates this process until the baseline stabilizes, typically 
when changes between iterations fall below a predefined 
threshold ε.

With linear time complexity O(n) per iteration, ATEB offers 
computational efficiency suitable for processing large multivar­
iate datasets. Its completely automated operation eliminates 
the need for user-defined peak detection or prior knowledge 
of spectral features, making it particularly useful for high- 
throughput applications. It is effective in resolving complex 
baselines while preserving analytical signal integrity.52

18 
iScience 28, 112759, July 18, 2025 

iScience

However, the method’s reliance on averaging makes it less 
suited for signals with rapid fluctuations, where B-spline ap­
proaches with localized control demonstrate superior perfor­
mance. This trade-off positions ATEB as an excellent choice 
for smooth or moderately varying baselines, while suggesting 
alternative methods might be preferable for more volatile spec­
tral features.

Morphological operations and mollification
Compared to ATEB’s statistical smoothing, which lacks 
spatial awareness, morphological operations—erosion and 
dilation—leverage a localized, topology-driven approach to 
signal processing. These operations excel in pharmaceu­
tical spectral analysis, though their performance depends 
on carefully tuning the structural element (SE) width 2l + 

1.53 Rooted in set theory, mathematical morphology inher­
ently 
captures 
geometric 
features, 
making 
it 
highly 
effective for tasks such as baseline correction.53–58 The 
four fundamental operators—erosion, dilation, opening, 
and closing—use a sliding window of 2l + 1 points centered 
at xi:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

(

)

Erosion(xi) = min

xi + j

;
j = −
l; ⋯; l

(

)

Dilation(xi) = max

xi + j

(Equation 24) 

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

Opening(xi) = Dilation[Erosion(xi)]

Closin g(xi) = Erosion[Dilation(xi)]

Here, erosion suppresses narrow peaks while broadening 
valleys, whereas dilation enhances peak prominence while 
narrowing valleys. The opening operation (erosion followed 
by dilation) smooths signals by eliminating small fluctuations 
but may distort sharp peaks. Conversely, closing (dilation 
followed by erosion) fills gaps in the baseline but risks over­
estimation. To balance these effects, the Morphological 
Operation and Mollification (MOM) method computes their 
average:

AVG(xi) = Opening(xi) + Closin g(xi)

2
(Equation 25) 

To ensure smoothness, the estimated baseline bi(x) is 
convolved with a mollifier kernel M(r), an exponentially decaying 
function with compact support on ( −
1;1):

⎧
⎪
⎨

( −1

)

exp

;
|r| < 1

M(r) =

1 −
r2

(Equation 26) 

⎪
⎩

0;
otherwise

This normalized convolution refines the baseline while sup­
pressing artificial oscillations. The smoothed baseline is ex­
pressed as follows:

(x −
k
2l + 1

)

∑
n

bi(k)⋅M

smoothedbi(x) =

k = 1

(x −
k
2l + 1

)
(Equation 27) 

∑
n

M

k = 1
```

[EXTRACTION_LIMITATION: physical PDF page 018: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
iScience
Review

The process terminates when either the maximum iterations 
are reached or the relative change rate (RCR) falls below a 
threshold (typically 10−3 to 10−6).

MOM has demonstrated strong performance in pharmaceu­
tical applications, particularly in enhancing PCA-based classifi­
cation58,59 of active compounds in tablets—provided the SE 
width matches the spectral feature sizes.

SVD method
SVD provides an effective low-rank approximation framework 
for automated baseline correction in spectroscopic analysis. 
This approach fundamentally differs from morphology-based 
methods by employing orthogonal matrix decomposition to 
separate low-rank baseline variations from high-rank signal 
components. Given a spectral data matrix Y ∈ℝm×n (where m 
represents wavelength points and n denotes samples), SVD fac­
torizes the matrix as:

∑

∑
r

VT =

σjujvT

Y = U

j
(Equation 28) 

j = 1

where, U (left singular vectors) and V (right singular vectors) are 
orthogonal matrices, and ∑contains the singular values σj in de­
scending order. The algorithm’s effectiveness stems from its 
ability to capture baseline artifacts in the first k singular 
vectors (associated with the largest σj). The reconstructed signal 
Y j(ν) aggregates high-rank residual components (from j = k + 1 
to r) as a weighted sum:

∑
r

Y j(ν) =

σjVijS′

j(ν)
(Equation 29) 

j = k + 1

where σj scales significance, Vij are sample weights (from V), 
and S′

j(ν) are baseline-corrected spectral basis functions 
(derived from truncated left singular vectors). Truncation at k 
isolates the true signal by excluding dominant baseline 
contributions.59

The decomposition explicitly separates the measured signal 
into baseline and corrected spectrum through:

Sj(ν) = S′

j(ν) + Pj(ν)
(Equation 30) 

where Pj(ν) represents the non-Raman background. Optimal k 
selection can be achieved via variance analysis or advanced 
methods like fuzzy generalized SVD (FGSVD),60 which achieves 
100% classification accuracy in NIR spectroscopy. Compared 
to alternatives, SVD demonstrates superior performance in 
feature preservation—e.g., improving R2 from 0.55 to 0.88 in 
DPPH/ABTS assays—while remaining computationally efficient 
for large datasets (e.g., GC-TOF-MS).61

Wavelet transforms method
The wavelet transform (WT)62–64 overcomes the global spec­
tral mixing of SVD by providing localized multiscale decompo­
sition. In this framework, a signal x(t) is partitioned into low- 

ll
OPEN ACCESS

frequency 
approximations 
(AJ(t), 
representing 
baseline 
trends) and high-frequency details (DJ(t), encoding peaks 
and noise) through the DWT. Mathematically, this is ex­
pressed as:

∑

∑

x(t) =

aj;kϕj;k(t) +

dj;kψj;k(t) = AJ(t) + DJ(t)

j;k

j;k

(Equation 31) 

where the wavelet function ψj;k(t) = 2j=2ψ(2jt −k) extracts 
high-frequency 
components 
while 
the 
scaling 
function 
ϕj;k(t) = 2j=2ϕ(2jt −k) captures low-frequency dynamics. The 
coefficients aj;k and dj;k are computed via iterated filtering:

∑

∑

aj;k = 1

hncj + 1;n + 2k;
dj;k = 1

2
√

2
√

gncj + 1;n + 2k

n

n

(Equation 32) 

with h (low-pass) and g (high-pass) constituting a two- 
channel filter bank designed for exact reconstruction, where 
g[k] = (−1)kh[1 −k] for orthogonal wavelets. Implemented via 
the Mallat algorithm,65 the DWT achieves exact reconstruction 
by recursively decomposing and reconstructing the signal 
through down-sampling and up-sampling operations. Crucially, 
this method requires no prior assumptions about baseline or 
peak morphology,66 enabling robust separation even for com­
plex spectra. For example, in terahertz spectroscopy, the db4 
wavelet reduced baseline RMSE to 0.57%—21-fold lower than 
polynomial fitting’s 12.38%.67 While minor artifacts (e.g., nega­
tive lobes68) can arise from wavelet oscillations, these are readily 
suppressed via thresholding, preserving the DWT’s dominance 
in noise-resistant spectral analysis.

Least squares methods
Unlike wavelet-based methods that implicitly address baseline 
distortion, the weighted penalized least squares (wPLS) frame­
work explicitly models baseline correction through a regularized 
optimization approach.69–73 This method is particularly effective 
for Raman and IR spectroscopy, where baseline drift often dom­
inates noise. Given an observed spectrum y = [y1; y2; …; yN]T 

composed of the true signal s, baseline z, and random noise ϵ, 
the wPLS objective function balances fidelity term F amd rough­
ness penalty R:

∑
N

ωi(yi −
zi)2
(Equation 33) 

F =

i = 1

∑
N

(

)2 = zTDT

R =

Δ2zi

2D2z
(Equation 34) 

i = 1

where ωi are adaptive weights that downweight spectral re­
gions with peaks or noise, ensuring baseline fidelity while miti­
gating undue influence from signal features, D2 is a second-or­
der difference matrix (a Toeplitz matrix with [1; 2; 1] diagonals) 
that enforces smoothness by penalizing sharp curvature in 

iScience 28, 112759, July 18, 2025 
19 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 020

```text
Review
ll
OPEN ACCESS

the baseline estimate z. The combined objective function is 
formulated as:

Q = F + λR = (y −
z)TW(y −
z) + λzTDT

2D2z

(Equation 35) 

where λ is the regularization parameter, chosen via L-curve anal­
ysis74–76 or cross-validation to trade off baseline smoothness (R) 
against fitting accuracy (F). The closed-form solution is derived 
via normal equations:

(

2D2
)−1Wy
(Equation 36) 

W + λDT

z =

Iterative reweighting refines W until convergence, typically 
controlled by a threshold ϵ ∈[10−6; 10−2] on relative weight 
changes |Wt + 1 −
Wt|=|Wt|.
One foundational advancement in this field is the Asym­
metric Least Squares (AsLS) method,77 which employs asym­
metric weighting to differentiate between peaks (signal) and 
baseline deviations. The weights ωi are dynamically assigned 
as follows:

{
p;
if yi ≥zi
(Peaks; heavily penalized)

ωAsLS

i
=

1 −
p;
if yi < zi(baseline; adaptively weighted)

(Equation 37) 

where p ≫1 −
p. This asymmetry suppresses baseline drift 
while preserving high-frequency peaks. However, its reliance 
solely on second-order differences (D2) limits flexibility in 
handling mixed-frequency artifacts (e.g., abrupt jumps or linear 
ramps).

The Improved AsLS (IAsLS)78,79 addresses this by combining 
first-order (D1) and second-order (D2) penalties:

∑
N

∑
N

QIAsLS =

wi(yi −
zi)2

+ λ1

[Δ(yi −
zi)]2

i = 1

i = 1

⏟̅̅̅̅̅̅̅̅̅̅̅̅
⏞⏞̅̅̅̅̅̅̅̅̅̅̅̅
⏟

⏟̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅
⏞⏞̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅
⏟

weighted fit error

gradient stability

∑
N

(

)2

+
λ2

Δ2zi

i = 1

⏟̅̅̅̅̅̅̅̅̅̅
⏞⏞̅̅̅̅̅̅̅̅̅̅
⏟

curvature smoothness

(Equation 38) 

where D1 penalizes residual gradients to mitigate abrupt tran­
sitions (e.g., step artifacts), D2 controls curvature to smooth 
slow drifts, λ1 suppresses sharp jumps but may oversmooth 
weak peaks, and λ2 flattens global curvature but risks attenu­
ating genuine low-frequency signals. Optimal balance is 
empirically determined via cross-validation, prioritizing λ1 for 
sharp artifacts (e.g., Raman baselines) and λ2 for undulating 
offsets (e.g., NMR drift). IAsLS achieves local adaptability 
(peak preservation) and global smoothness (artifact rejection), 
making it robust across techniques with diverse distortion 
profiles.

20 
iScience 28, 112759, July 18, 2025 

iScience

To achieve superior peak symmetry in spectral baseline 
correction, the multiple constrained asymmetric least squares 
(mcaLS)80 method employs a tripartite objective function that 
simultaneously minimizes fitting residuals, penalizes excessive 
baseline curvature, and enforces symmetry in peak boundaries. 
The mathematical formulation is given by:

∑
N

∑
N −1

(

)2

ωi(yi −
zi)2 + λ1

QmcaLS =

Δ2zi

i = 1

i = 2

∑
m

∑
n

[(

)

(

)]2

+ λ2

yLjk −
zLjk

−

yRjk −
zRjk

j = 1

k = 1

(Equation 39) 

Here, the first term represents a weighted sum of squared re­
siduals, where ωi assigns importance to each data point. The 
second term, regulated by the smoothing parameter λ1, sup­
presses abrupt changes in the second derivative of the baseline 
(Δ2zi), ensuring smooth approximation. The third term, 
controlled by λ2, minimizes asymmetry in peak boundaries by 
equalizing the left (yLjk; zLjk) and right (yRjk; zRjk) residuals. When 
applied to maize near-infrared (NIR) spectra, mcaLS demon­
strated superior performance, achieving RMSEs of 0.13 and 
0.09 for quadratic polynomial and exponential baselines, 
respectively—significantly outperforming AsLS and ARPLS.80

For adaptive baseline fitting, the Adaptive Iteratively Re­
weighted Penalized Least Squares (airPLS)69,72 method employs 
a dynamic reweighting scheme that excludes peak regions while 
optimizing smoothness. Its objective function balances residual 
minimization against baseline roughness:

∑
m

2 + λ
∑
m

Qt =

2
(Equation 40) 

wt

i⃒⃒yi −
zt

zt

j −
zt

i

j −1

i = 1

j = 2

Here, λ governs the smoothness penalty to prevent overfitting, 
while the adaptive weights (wt

i) distinguish baseline and peak re­
gions. At each iteration t, airPLS and its improved variant 
(IairPLS) update weights as follows:

⎧
⎪
⎨

0
yi ≥zt −1

i

wt

i⃒⃒airPLS =

(Equation 41) 

t(yi −zt −1

i
)
|dt|
yi < zt −1

⎪
⎩

e

i

0
yi ≥zt −1

⎧
⎪
⎪
⎪
⎪
⎨

i

(

)⃒⃒

yi −
zt −1

i

wt

dt

i⃒⃒IairPLS =

(Equation 42) 

te

⎪
⎪
⎪
⎪
⎩

yi < zt −1

(

)⃒⃒

i

yi −
zt −1

i

dt

1 + e

The dynamic weighting mechanism operates in three critical 
steps: (1) peak exclusion (zero weight for yi ≥zt −1

i
), (2) baseline 
refinement, where weights for points below the baseline 
(yi < zt −1

i
)decay exponentially (airPLS) or follow a moderated sig­
moid (IairPLS), scaled by the residual magnitude (dt), and (3) 
termination when residuals fall below ⃒⃒dt⃒⃒< 0:001|y| or after 
maximal iterations.
```

[EXTRACTION_LIMITATION: physical PDF page 020: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 021

```text
iScience
Review

IairPLS improves upon airPLS by smoothing transitions at 
peak boundaries, reducing artifacts in complex datasets. In 
X-ray fluorescence spectra of soil samples, IairPLS achieved 
an RMSE of 0.0187, outperforming not only mcaLS (0.3576), 
AsLS (0.6566), but also the original airPLS (0.0531).69 This high­
lights its robustness for applications demanding high-fidelity 
baseline correction.

The airPLS method, while effective for standard datasets, 
often underestimates baselines in non-peak regions and artifi­
cially inflates peak amplitudes when spectra are contaminated 
with noise. To address this limitation, the asymmetrically re­
weighted penalized least squares (arPLS)81 method was devel­
oped, employing a semi-balanced weighting strategy that ac­
counts for noise distribution symmetry around peak-free 
baselines. Unlike airPLS, which aggressively suppresses all de­
viations, arPLS assigns intermediate weights to noise fluctua­
tions near the baseline while zero-weighting signals that signifi­
cantly exceed it (likely peaks). The weighting function is 
defined as:

⎧
⎪
⎨

1
1 + exp{2[(yi −
zi) −
(2σd−−
md−)=σd−]}
yi ≥zt −1

wt

i

i =

⎪
⎩

1
yi < zt −1

i
(Equation 43) 

where d−denotes the negative residuals (yi −
zt −1

i
), and σd−and 
md−represent their standard deviation and mean, respectively. 
The logistic function logistic(x) = 1 =(1 + e2x) ensures gradual 
weight transitions, reducing abrupt artifacts. However, arPLS re­
mains prone to overfitting faint noise in Raman spectra, occasion­
ally misclassifying low-intensity peaks as baseline variations. To 
mitigate this, the inverse square root unit (ISRU) function78 was 
introduced as a replacement for the logistic component. ISRU’s 
smoother gradient better discriminates subtle features:

⎧
⎪
⎨

⎫
⎪
⎬

i = ISRU(di) = 1

1 −
et(di −
2σd−)=σd−

wt

1 + [et(di −
2σd−)=σd−]2
√

2

⎪
⎩

⎪
⎭

(Equation 44) 

Experimental validation on simulated Raman spectra (SNR = 
30) confirmed ISRU’s superiority, achieving an RMSE of 7.71— 
significantly lower than arPLS (9.06), airPLS (10.25), and AsLS 
(9.49).78

For even greater precision, derivative-aware methods such as 
Adaptive Gaussian Derivative PLS (agdPLS)82 integrate spectral 
and baseline curvature penalties to distinguish peaks from noise. 
When applied to methane and ethane gas spectra, agdPLS 
increased R2 values from 0.88 to >0.99 (methane) and 0.33 
to >0.99 (ethane), showcasing its efficacy for gas-phase 
analysis. Further refinements emerged with the Spectral 
Estimation-based Asymmetrically Reweighted Least Squares 
(SEALS),83 which incorporates additive noise uniformity and 
signal energy distributions relative to the baseline. By dynami­
cally adapting to local SNR conditions, SEALS achieves higher 
accuracy in low-SNR environments, making it indispensable 
for complex datasets.

ll
OPEN ACCESS

Traditional baseline correction methods often suffer from 
empirical weight dependencies that render them sensitive to 
experimental variations and prone to inconsistent perfor­
mance. To overcome these limitations, the Sparse Bayesian 
Learning (SBL) framework, also known as Bayesian reweighted 
penalized least squares (BrPLS), unifies spectral fitting and 
baseline correction through a probabilistic approach. Unlike 
conventional methods that approximate the l1 norm through 
regularization, SBL directly addresses the fundamental 
l0-norm minimization problem, achieving superior accuracy 
without requiring heuristic parameter tuning.84 The mathemat­
ical core of SBL employs Bayesian inference to derive adaptive 
weights85:

wi =
1

√

(Equation 45) 

1 +
β
1 −
β

π
2

F(xi −
zi; σ; μ)

with the auxiliary function:

[

1 + erf
( d

)]

[( d

)2]

F(d; σ; μ) = σ

−
σ

−
σ

2
√

2
√

exp

2
√

2
√

μ

σ

μ

σ

μ

(Equation 46) 

In this formulation, the weight function wi provides a probabilistic 
measure of whether spectral data point xi belongs to the baseline 
zi or contains signal components. The parameter β(0 < β < 1)
represents the prior probability of signal presence, while 1 −
β 
denotes baseline dominance likelihood. The error-function- 
based adaptation mechanism in F(d; σ; μ) enables automatic 
adjustment to local noise characteristics (σ being residual stan­
dard deviation) and signal amplitudes μ, preventing overfitting 
common in deterministic approaches.

Experimental validation demonstrates SBL/BrPLS’s excep­
tional performance, delivering R2 values of 0.9990 for sinusoidal 
baselines compared to 0.9985 (arPLS), 0.8452 (airPLS), and 
0.6222 (AsSL).85 This significant improvement stems from the 
framework’s ability to rigorously distinguish between noise and 
signal through statistical inference rather than amplitude thresh­
olds, making it particularly robust against noise-dependent biases 
in spectral analysis.

Sparse representation
While traditional baseline correction approaches like weighted 
least-squares methods (LSMs) achieve smoothing through 
curvature penalties, sparse representation techniques offer a 
fundamentally different paradigm—enforcing structural parsi­
mony through adaptive dictionary learning, albeit with greater 
computational demands. This sparse representation frame­
work has emerged as a particularly powerful approach for 
baseline correction, capitalizing on the inherent sparsity of 
analytical signals when projected onto properly designed dic­
tionaries. The observed signal y is decomposed into three 
components:

y = z + s + n
(Equation 47) 

iScience 28, 112759, July 18, 2025 
21 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 022

```text
Review
ll
OPEN ACCESS

where z represents the low-frequency baseline, s captures 
structured signals (e.g., spectral peaks), and n accounts 
for noise. This decomposition is formalized in the simulta­
neous spectrum fitting and baseline correction via sparse 
representation (SSFBCSP)86
method as an optimization 
problem:

argmin

z;α ‖y −
Φα −
z‖2

2 + λ1‖Dz‖2
2 + λ2‖α‖1;
α ≥0

(Equation 48) 

Here, s = Φα, with Φ being a dictionary (e.g., polynomial 
or wavelet basis), and α the sparse coefficient vector encod­
ing the signal’s structure. The regularization terms λ1 
(smoothness control via differential operator D) and λ2 (spar­
sity enforcement) balance fidelity and simplicity. While 
SSFBCSP excels in spectroscopy and biomedical applica­
tions due to its precision and noise robustness, its compu­
tational complexity remains a limitation for high-dimensional 
data.86

For instance, SSFBCSP achieves a prediction RMSE of 
7.83 × 10−4 for Gaussian noise with sinusoidal baselines,42 out­
performing alternatives like asLS (0.0062), airPLS (0.0052), 
IIPFAT (0.0104), CC (0.0094),87 and ATEB (0.0056).52 On the 
corn moisture dataset, it attains an R2 of 0.9726, surpassing 
MSC (0.8881) and SNV (0.8082).86

To mitigate computational costs, downsampling88 techniques 
reduce data dimensionality without sacrificing accuracy. 
Leveraging Bayesian frameworks and independent vector 
decomposition, these methods decouple signal components 
adaptively and refine solutions via grid optimization, achieving 
performance comparable to sparse methods with lower 
overhead.88

Further advances include the fast burst-sparsity learning 
(FBSL-BC)89 method, which combines down-sampling for 
speed with burst-sparse modeling for accuracy. FBSL-BC em­
ploys a redundant dictionary of Voigt-like functions to represent 
spectral peaks:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎨

s(i) =
c

;

1
β2

[

1 + β2ψ2(i)
]

(Equation 49) 

⎪
⎪
⎪
⎪
⎪
⎪
⎩

ψ(i) = i −
i0
2
√

;
i = 1; 2; ⋯; N

σ

where, i0 is the peak position, σ controls width, and β adjusts line 
shape (β = 1 for Lorentzian, β = 0 for Gaussian). By constructing 
Φ with parameter variations (σ = αj, Δu = α−1, etc.), FBSL-BC 
achieves 3–5× faster processing than traditional methods while 
maintaining high accuracy (e.g., R2 = 0:9647 on corn NIR data89).

The Adaptive Sparse Decomposition Denoising (ASDD)90 al­
gorithm dynamically builds dictionaries tailored to noise charac­
teristics, demonstrating efficacy in applications like Raman 
spectroscopy for pesticide detection. These innovations high­
light the trade-offs between accuracy, interpretability, and 
computational efficiency in modern baseline correction 
pipelines.

22 
iScience 28, 112759, July 18, 2025 

iScience

Convex optimization framework
While sparse representation methods rely on manually designed 
dictionaries—limiting adaptability and requiring expert interven­
tion—the Convex Optimization Framework (COF)91–93 provides a 
systematic alternative by unifying sparsity promotion, structural 
smoothness, and data fidelity through automated convex regu­
larization. Unlike polynomial fitting or dictionary-based ap­
proaches, COF minimizes manual parameter tuning while pre­
serving critical spectral features (e.g., Raman/LIBS peaks). Its 
core objective function F(x) is94:

⎧
⎪
⎪
⎪
⎪
⎨

⎫
⎪
⎪
⎪
⎪
⎬

F(x) = 1

2‖H(y −
x)‖2

2 +

x = argmin

⎪
⎪
⎪
⎪
⎩

∑
N −1

∑
M

∑
Ni −1

(

)

⎪
⎪
⎪
⎪
⎭

x

λ0

θε(xn; r) +

λi

ϕ

[Dix]n

n = 0

i = 1

n = 0

(Equation 50) 

The first term (data fidelity) ensures alignment with observed 
spectra, where H = BA−1 acts as a high-pass filter. A is a base­
line kernel and B extracts high-frequency features. The inversion 
A−1 recovers suppressed high-frequency components by the 
baseline model.

The asymmetric penalty (adaptive sparse regularization) 
θε(xn; r) dynamically switches between l1-norm (sparsity) and 
l2-norm (smoothness) via threshold ε 
and asymmetry 
parameter r:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

x
1 −
r
2
x

x > ε

1 + r
4ε x2 +

+ ε 1 + r

θε(xn; r) =

|x| ≤ε

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

4

x < −
ε

−rx

(Equation 51) 

The third term of Equation 50 (structural preservation) penal­
izes noise while retaining peak structures using derivative oper­
ators Di (e.g., 1st/2nd differences) and a differentiable penalty 
ϕ(t) = |t| =(1 + |t| =2).

COF leverages majorization-minimization (MM) to iteratively 
convexify the problem. The surrogate function G(x; v) simplifies 
computation via an adaptive weighting matrix Γ(ν) (diagonal en­
tries [Γ(ν)]n;n scale penalties by signal magnitude |νn|) and a 
quadratic majorizer θmajorizer

ε 
for θε:

⎧
⎪
⎨

1 + r
4|νn|
|νn| ≥ε

[Γ(ν)]n;n =

(Equation 52) 

⎪
⎩

ε
|νn| ≤ε

⎧
⎪
⎪
⎪
⎨

1 + r
4|ν| x2 + 1 −
r
2
x + ε (1 + r)|ν|

4
|ν| > ε

θmajorizer

ε
(xn; r) =

⎪
⎪
⎪
⎩

1 + r
4ε x2 + 1 −
r
2
x + ε (1 + r)

4
|ν| ≤ε

(Equation 53) 

The final surrogate combines all terms into a convex problem 
per iteration:
```

[EXTRACTION_LIMITATION: physical PDF page 022: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 022. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 023

```text
iScience
Review

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

⎫
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎬

1
2‖H(y −
x)‖2

2 +

λ0xT[Γ(ν)]x + λ0bTx +

G(x; v) =

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎭

∑
M

1
2

λi

2(Dix)T[Λ(Div)(Dix)] + c(v)

i = 1

(Equation 54) 

Here, b introduces asymmetry, Λ weights derivative penalties 
for smoothness, and c(ν) provides a scalar offset.

In LIBS steel analysis, COF improved R2 for Mn/Ni concentra­
tion predictions from 0.943/0.958 to 0.982/0.971,94 demon­
strating superior baseline removal and feature retention 
compared to traditional methods.

Bezier curve fitting
While COF’s mathematical rigor provides a systematic frame­
work, Bezier curves offer parametric simplicity through iterative 
baseline interpolation using control points. This contrast is 
further enhanced by Bayesian approaches, which automate 
parameter selection by modeling signal sparsity probabilistically. 
Mathematically, a Bezier curve is defined as a parametric curve 
whose shape is determined by weighted combinations of Bern­
stein basis polynomials. Specifically, the position of an n-th de­
gree Bezier curve p(t) at parameter t is given by87,95:

⎧
⎪
⎪
⎪
⎪
⎪
⎨

∑
n

biBn

p(t) =

i (t)

i = 0

(

)

(Equation 55) 

⎪
⎪
⎪
⎪
⎪
⎩

n

Bn

(1 −
t)n −iti;
t ∈[0; 1]

i (t) =

i

(

)

n
i

where, Bn

i (t) are the Bernstein polynomials, 

is the binomial 

coefficient, and bi denotes the i-th control point. The curve ex­
hibits three critical properties for optimization-based fitting: it 
exactly interpolates the endpoints b0 and bn, maintains endpoint 
tangents aligned with the control polygon edges, and lies strictly 
within the convex hull of {bi}, guaranteeing stability when used 
as constraints in convex programs.

These properties make Bezier curves naturally compatible with 
regularized least-squares and iterative corner-cutting algo­
rithms,87 enabling adaptive baseline estimation with guaranteed 
convergence. For example, in terahertz spectra of ErFeO3 (0.93– 
5.11 mm thickness), this approach achieves 49–52.6% noise 
reduction while preserving convexity constraints. However, 
B-splines offer superior adaptability in optimization-driven tasks 
due to local control and piecewise polynomial continuity, enabling 
targeted knot placement that suppresses ∼71% of noise without 
global constraints.96 This positions Be´ zier curves as a globally 
convex but less flexible alternative for spectral preprocessing 
when strict convexity is prioritized over local adaptability.

Genetic algorithm
Unlike Bezier curves, which demand manual control 
point placement and user intervention to iteratively adjust 

ll
OPEN ACCESS

baseline shapes, genetic algorithms (GA) automate the opti­
mization 
process entirely 
through evolutionary 
fitness 
criteria. This eliminates subjectivity by dynamically balancing 
peak preservation and artifact removal via a formalized 
objective function F. For spectral analysis, F quantifies the 
trade-off between Raman peak retention (Ap) and baseline 
distortion (Az)97,98:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

F = m1

m2

(

)

m1 = log

np

+
Azt
log(nz);
m2 =
Ap
(

)

(Equation 56) 

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

Ap

Azt + Ap

t = max[Iz −
min(Iz)]
mean(In)

Here, the term t penalizes overcorrection by normalizing inten­
sity variations against noise, a feature absents in Bezier’s fixed 
parametric approach. The automation and adaptability of GA 
deliver comprehensive improvements across three critical di­
mensions: analytical performance, processing efficiency, and 
real-world robustness.

In complex spectral analysis, GA achieves superior precision 
with an RMSE = 0.0004—significantly outperforming conven­
tional methods like AsLS (0.028) or airPLS (0.0007).99,100 GA’s 
adaptive 
framework enables seamless integration 
with 
advanced analytical workflows, demonstrating 16% lower PLS 
errors in Gibberella fujikuroi studies101 and enabling high-preci­
sion agricultural predictions (e.g., GA-CARS synergy yielding 
R2 = 0:927 for apple Brix values).102 The method’s robustness 
is further evidenced in clinical applications—when coupled 
with Savitzky-Golay smoothing, GA attains 5.7 μM detection 
limits for methotrexate serum with 15.6% RSD, surpassing Bez­
ier implementations by 30–110% in both sensitivity and accu­
racy.103 Together, these advantages position GA as the 
preferred choice for modern, high-throughput spectral analysis 
where Bezier’s manual paradigm falls short.

Deep learning method
Traditional baseline correction methods like GA rely on computa­
tionally intensive heuristic searches, often requiring manual 
parameter tuning and iterative optimization. In contrast, deep 
learning (DL) automates this process through hierarchical feature 
extraction, delivering superior classification accuracy with mini­
mal preprocessing. DL revolutionizes spectral processing by 
leveraging neural networks’ unparalleled capacity to model com­
plex nonlinear relationships directly from raw spectroscopic data.

1D convolutional neural networks (1D-CNNs)104 exemplify this 
paradigm, replacing heuristic searches with learned spectral fil­
ters. Each convolutional layer applies localized kernels wl −1

ik 
to 
input spectra sl −1

i
, followed by rectified linear unit (ReLU) activa­
tion (defined as f(z) = max(0;z))105:

(

)

∑
Nl −1

yl

bl

wl −1

ik
∗sl −1

k = ReLU

k +

(Equation 57) 

i

i = 1

by minimizing MSE between predictions yL and target spectra 
tp, enabling joint baseline removal and feature extraction:

iScience 28, 112759, July 18, 2025 
23 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 023. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 024

```text
Review
ll
OPEN ACCESS

∑
NL

(

)2
(Equation 58) 

Ep =

yL

i −
tp

i

i = 1

In MIR breast tissue classification, this achieved 95.09% accuracy 
by modeling nonlinear variations directly from raw spectra.106

For highly variable baselines (e.g., XRF of alloys), the 
enhanced GAN (EGAN) framework outperforms deterministic 
methods by jointly optimizing its generator G and discriminator 
D through adversarial training. The generator G processes raw 
spectra x and noise z ∼N(0; 1) via convolutional layers with 
skip connections, producing baseline-corrected outputs. Mean­
while, the discriminator D enforces distributional consistency by 
minimizing a least-squares adversarial loss (LSGAN):

⎧
⎪
⎪
⎨

⎫
⎪
⎪
⎬

1
2𝔼x∼Pdata(x;xc)[D(x; xc) −
1]2 +

min

D V(D) =

⎪
⎪
⎩

1
2𝔼x∼Pdata(xc)[D(G(z; x); x)]2

⎪
⎪
⎭

(Equation 59) 

Here, D learns to push real corrected spectra xc toward 1 and 
generated spectra G(z; x) toward 0 through squared-error- 
driven training. The discriminator distinguishes real corrected 
spectra xc from generated ones G(z;x), while the generator G op­
timizes a composite objective107:

⎧
⎪
⎨

⎫
⎪
⎬

1
2𝔼x;z
[

(D(G(z; x)) −
1)2]
+

min

G V(G) =

⎪
⎩

⎪
⎭

λ‖G(z; x) −
xc‖1 + βLosslocal

(Equation 60) 

This 
equation 
combines 
l1-norm 
reconstruction 
(λ‖G(z; x) −
xc‖1) for global fidelity and local peak optimization 
(βLosslocal) to critical spectral regions. βLosslocal is a specialized 
local peak loss, scaled by a factor of β = 100, that prioritizes ac­
curate correction by minimizing squared errors within a local 
range ( ± n channels) of each peak position Pi (total P peaks):

∑
P

∑
n

(xc[Pi −
j] −
G(z; x)[Pi −
j])2

Losslocal =

i = 1

j = −n

(Equation 61) 

EGAN achieved R2 > 0:99 on XRF data,107 with further im­
provements via transfer learning from alloys to soil samples.

For error-sensitive applications, variational autoencoders 
(VAEs) probabilistically encode input spectra into a latent space 
by defining a Gaussian posterior distribution:

(

)

Z ∼N

μz; σ2

(Equation 62) 

z

where μz and σ2

z are the mean and variance learned by the 
encoder. To preserve differentiability during training, sampling 
employs the reparameterization trick:

Z = μ(X) + σ(X)ϵ;
ϵ ∼N(0; 1)
(Equation 63) 

24 
iScience 28, 112759, July 18, 2025 

iScience

Here, stochasticity is decoupled into a fixed noise variable ϵ, 
enabling gradient propagation through μ(X) and σ(X). The 
decoder then reconstructs a denoised spectrum ̂X′ by modeling 
its distribution conditioned on Z and decoder weights ωg:

(̂

)

(̂

)

g

X ′|Z; ωg

∼N

ux′;̂ σ2

(Equation 64) 

x′

Here, ̂ux′ and ̂σ2

x′ quantify both the reconstructed signal and its 
uncertainty, critical for error-aware applications. Training opti­
mizes the VAE loss LAVE, which combines reconstruction error 
with Kullback–Leibler (KL) divergence to regularize the latent 
space:

[

(̂

)]

LAVE = −
𝔼

log g

X ′|Z; ωg

+ KL[f(Z|X; ωf)‖p(Z)]

(Equation 65) 

For diagonal-covariance Gaussian latent variables, the KL 
term simplifies to:

∑
N

KL[f‖p] = 1

(

)

σ2

i + u2

i −
1 −
log σ2

(Equation 66) 

2

i

i = 1

A TinyML-VAE variant demonstrated real-time performance 
(NRMSE 0.53–0.66) on embedded magnetometers,108 high­
lighting edge-compatibility. While traditional VAE-based ap­
proaches suffer from spectral over-smoothing and parameter 
sensitivity, modern DL methods leverage domain-specific archi­
tectures and multitask training to achieve unprecedented preci­
sion and robustness.

For spectroscopic applications, an enhanced U-Net model in­
tegrates Learned Feature Fusion (LFF) and Residual Dense 
Blocks (RDBs) in a three-stage training framework (unpaired pre­
training, synthetic data augmentation, and contrastive fine-tun­
ing), achieving near-perfect regression (R2≈0:99) while preser­
ving critical spectral features.109 In seismic data processing, 
TraceNet combines synthetic multistage drifts with real earth­
quake records for automated baseline correction (MSE <10−4), 
effectively recovering displacement signals without filtering arti­
facts.110 Similarly, hybrid ResNet-U-Net architectures for Raman 
spectroscopy111,112 handle high-order polynomial baselines (up 
to 7th degree) and complex noise, reducing errors by >85% 
(RMSE: 5.40 × 10−4) compared to asPLS while maintaining 
robustness on real-world samples.

These advancements—automated processing, quantitative 
precision, and feature preservation—demonstrate the superior­
ity of data-driven DL over conventional techniques across 
analytical domains, laying the foundation for adaptive, high-fidel­
ity baseline correction in complex scenarios.

Baseline correction: precision-automation trade-offs in 
algorithms
Traditional baseline correction methods span a spectrum of ac­
curacy, automation, and computational trade-offs: parametric 
fits (e.g., polynomials and B-splines) offer simplicity but require 
careful parameter tuning, while adaptive least-squares methods 
(AsLS and arPLS) improve robustness through iterative re­
weighting yet struggle with complex baselines. WTs excel in 
multiscale separation but may introduce artifacts, and 
```

[EXTRACTION_LIMITATION: physical PDF page 024: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 025

```text
iScience
Review

morphological operations efficiently remove narrow distortions 
using geometric filters yet lack flexibility. Advanced approaches 
address these limitations at higher computational costs—sparse 
representation and convex optimization balance accuracy and 
efficiency but face scalability challenges, while evolutionary al­
gorithms (e.g., genetic algorithms) dynamically optimize correc­
tions for intricate spectra at significant runtime expense. DL 
models (CNNs and GANs) automate correction via data-driven 
feature learning, achieving state-of-the-art accuracy at the cost 
of large datasets and interpretability.

In practice, hybrid methods that integrate complementary 
algorithmic strengths (e.g., combining mathematical operators 
with iterative optimization or data-driven modules) are increas­
ingly adopted to bridge these gaps, enhancing adaptability, pre­
cision, and scalability for real-world deployment.

SCATTERING CORRECTION

While baseline correction addresses low-frequency distortions 
to reveal true spectral features, complete signal recovery re­
quires further accounting for scattering effects—a wavelength- 
dependent phenomenon that introduces intensity variations 
and obscures chemical information. Scattering correlations 
elucidate these perturbations, particularly distinguishing be­
tween Rayleigh scattering (d ≪λ) and Mie scattering (d≈ λ), 
which dominate wavelength-dependent noise and systematic 
calibration errors. To mitigate these effects, field-standard tech­
niques like multiplicative scatter correction (MSC) were devel­
oped as foundational solutions, later advancing to more sophis­
ticated approaches.

Multiplicative scattering correction
MSC is a chemometric technique that empirically mitigates addi­
tive (e.g., baseline shifts) and multiplicative (e.g., path length var­
iations) scattering effects in spectral data.113 The method follows 
a three-step workflow.114

Step 1 is reference spectrum calculation, where a scatter-free 
reference spectrum xk is computed as the mean intensity 
across all samples N at each wavelength k:

∑
N

xk = 1

xik
(Equation 67) 

N

i = 1

Step 2 is linear regression correction, where each sample 
spectrum xik is modeled as a linear transform of the 
reference:

xik = ci + bixk + eik
(Equation 68) 

where ci (intercept) corrects additive effects, bi (slope) compen­
sates for multiplicative effects, and eik denotes residuals. The co­
efficients ̂bi and ̂ci are estimated via ordinary least squares (OLS) 
by minimizing the residual sum of squares (RSS) with respect to 
bi and ci:

ll
OPEN ACCESS

∑
p

(̂bi;̂ ci) = argmin

(xik −
ci −
bixk)
(Equation 69) 

bi;ci

k = 1

This yields the closed-form solutions expressed as follows:

∑

k(xik −
xi)(xk −
x)
∑

bi =

k(xk −
x)
;
ci = xi −
bix
(Equation 70) 

where ̂bi is the ratio of covariance between xik and xk to the vari­
ance of xk, and ̂ci adjusts for the mean offset.

Step 3 is spectral alignment, where the corrected spectrum 
x∗

ik is derived by normalizing the original signal:

ik = xik −
ci
bi

x∗

(Equation 71) 

MSC demonstrates robust performance in standardized appli­
cations, such as FTIR-based crude oil API gravity prediction 
(R2 = 0:944)115 and moisture analysis in freeze-dried mush­
rooms (R2 = 0:928).116 However, its linearity assumption limits 
effectiveness for complex samples (e.g., biological tissues with 
nonlinear scattering or multiple interferents), prompting the 
adoption of advanced alternatives.

Extended multiplicative signal correction
Building upon the framework of multiplicative scatter correction 
(MSC), extended multiplicative signal correction (EMSC) ad­
dresses limitations in conventional MSC—such as its reliance 
on linear assumptions—by introducing additional correction 
terms tailored to complex samples (e.g., biological tissues or 
moisture-rich environments).117,118 For multicomponent sys­
tems, EMSC models the corrected spectrum xmultiple(~ν)
using119:

∑
N

xmultiple(~ν) = b ⋅x(~ν) +

hj ⋅Δkj(~ν) + e(~ν)
(Equation 72) 

j = 1

Here, x(~ν) is the mean reference spectrum, b scales multi­
plicative effects (e.g., path length variations), Δkj(~ν) repre­
sents interfering signals (e.g., water vapor bands) with coeffi­
cients hj optimized via least-squares regression, and e(~ν)
captures residuals. This selectively removes confounders 
while preserving analyte-specific features (e.g., disease 
biomarkers).

For nonlinear baseline distortions (e.g., fluorescence in Raman 
spectroscopy), EMSC incorporates a polynomial model:

∑
n

di~νi + e(~ν)
(Equation 73) 

xsingle(~ν) = a + b ⋅x(~ν) +

i = 1

where a accounts for baseline shifts, di are polynomial coeffi­
cients, and the optimal order n is determined through cross-vali­
dation to avoid overfitting. For systematic noise (e.g., 

iScience 28, 112759, July 18, 2025 
25 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 026

```text
Review
ll
OPEN ACCESS

temperature-induced peak shifts in NIR), EMSC integrates PCA- 
based corrections:

⎧
⎪
⎨

⎫
⎪
⎬

a + b⋅x(~ν) + d1~ν +

∑
A

xOSM(~ν) =

d2~ν2 +

(Equation 74) 

⎪
⎩

gkpk(~ν) + e(~ν)

⎪
⎭

k = 1

Here, pk(~ν) are PCA loadings, and gk their weights, with principal 
components (PCs) typically retained to explain >95% cumulative 
variance. Residuals e(~ν) are further decomposed to unmask 
subtle spectral features:

∑
J

e(~ν) =

b ⋅cjΔkj(~ν)
(Equation 75) 

j = N + 1

In practice, EMSC achieves high fidelity: it distinguishes Crohn’s 
disease via FTIR spectra with 97% specificity120 and reduces 
temperature artifacts in polymers from R2 > 95% to < 1%.121

Its modular design enables protocol customization but demands 
careful parameter optimization and computational resources.

Detrending
While EMSC addresses multiplicative, additive, and structured 
noise through polynomial and PCA-based corrections, detrend­
ing (DT) offers a specialized solution for scenarios where base­
line drift dominates spectral disturbances. By removing low-fre­
quency variations via polynomial fitting, DT calculates the 
corrected spectrum z(λ) as:

∑
N

aiλi
(Equation 76) 

z(λ) = y(λ) −
B(λ);
B(λ) =

i = 0

Here, y(λ) is the raw spectrum, z(λ) the detrended output, and 
B(λ) a polynomial baseline fitted via least-squares regression. 
The order N controls flexibility—higher orders model complex 
drifts but risk overfitting.

In NIRS analysis of pearl millet genotypes, DT combined with 
SNV improved nutrient prediction (R2 = 0:969 −
0:993) using 
PLS models,122 while for Traditional Chinese Medicine, DT 
achieved 97.4% species identification accuracy (KNN).123 DT’s 
focused approach—ideally paired with complementary tech­
niques—makes it indispensable for baseline correction in spec­
tral analysis.

Standard normal variate
While DT eliminates low-frequency baseline drift through polyno­
mial fitting, standard normal variate (SNV) specifically targets 
higher-frequency, sample-specific variations by centering each 
spectrum around zero and scaling it to unit variance. This makes 
SNV particularly effective for datasets where sample-to-sample 
variability—such as scattering effects, amplitude shifts, or local­
ized baseline deviations—dominates spectral differences.124

The method operates independently on each spectrum, 
ensuring robustness under heterogeneous conditions (e.g., 
varying scattering or baseline levels). Mathematically, given a 

26 
iScience 28, 112759, July 18, 2025 

iScience

raw spectrum x = [x1;x2;…;xN], SNV transforms each intensity 
value xi at wavelength i as:

√
√
√
√
(Equation 77) 

∑
N

zi = xi −
x
σ
;
σ =
1
N −
1

(xi −
x)2

i = 1

Here, x is the sample-wise mean (averaged across wave­
lengths), and σ is the standard deviation. Although SNV resem­
bles Z score normalization (ZSN) in form, its per-spectrum appli­
cation and spectral-specific design differentiate it from global 
normalization approaches, as it avoids assumptions of uniform 
statistics across samples.

SNV excels in applications requiring localized spectral 
correction, such as geographical origin tracing (99% accuracy 
in Panax ginseng authentication via LIBS-SVM125) and defect 
detection (enhancing NIR-HSI water-absorption peaks at 
1450 nm for apple bruise analysis126). However, excessive 
scaling may suppress discriminative features, as seen when 
geometric methods outperformed SNV in hyperspectral edge- 
bruise detection.

Scattering correction: a benchmark of methods
Scattering correction techniques—such as MSC, EMSC, de­
trending (DT), and SNV—address spectral artifacts through 
distinct yet complementary approaches. MSC efficiently cor­
rects linear additive and multiplicative scattering effects but 
lacks robustness against complex interferents. EMSC, an 
advanced variant of MSC, incorporates polynomial baselines, in­
terferent modeling, and PCA-based denoising, making it partic­
ularly effective in biological systems (e.g., serum or tissue 
spectra), though it requires careful parameter optimization. DT 
specifically targets baseline drift by fitting a low-order polyno­
mial, offering a simple yet flexible solution for spectral detrend­
ing. SNV, on the other hand, normalizes each spectrum indepen­
dently by scaling to zero mean and unit variance, which is highly 
effective for heterogeneous datasets (e.g., LIBS or NIR-HSI) but 
may overcorrect subtle spectral features.

The choice of method depends on the dominant spectral arti­
facts: MSC for basic scattering, EMSC for complex interferents 
or nonlinear effects, DT for baseline shifts, and SNV for sam­
ple-specific variations. For challenging datasets, hybrid ap­
proaches (e.g., EMSC + DT) often yield superior results by 
leveraging the strengths of multiple techniques. No single 
method universally dominates, emphasizing the need for method 
selection based on spectral characteristics and analytical 
objectives.

DATA NORMALIZATION

While scattering correction methods address wavelength- 
dependent intensity distortions, spectral normalization tech­
niques standardize sample-specific scaling effects, enabling 
robust comparisons across heterogeneous datasets.

In fields ranging from agricultural monitoring to pharmaceu­
tical quality control, spectral variability arises from diverse sour­
ces—including measurement conditions, instrument response, 
and sample heterogeneity. These variations manifest as intensity 
```

[EXTRACTION_LIMITATION: physical PDF page 026: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 026. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 027

```text
iScience
Review

shifts, baseline deviations, and variance disparities, which can 
critically degrade the performance of machine learning models 
during training and inference. Effective normalization addresses 
three core challenges: (1) preserving relative spectral features 
while standardizing numerical scales, (2) accelerating optimiza­
tion convergence, and (3) enhancing model generalizability by 
reducing systematic biases.

The following sections systematically detail nine essential 
normalization methods, categorized by their mathematical prin­
ciples and interdependent applications.

Mean centering
Mean centering normalization (MCN)127 aligns spectral baselines 
by subtracting the arithmetic mean of the dataset from each data 
point. For a spectral vector x = [x1; x2; …; xN], the MCN-trans­
formed value zi is computed as:

∑
N

xi

(Equation 78) 

i = 1

zi = xi −
x;
x =

N

where x is the mean intensity across all wavelengths and N is the 
spectral data length.

By removing global intensity offsets, MCN mitigates spectrom­
eter drift and baseline shifts while retaining relative spectral fea­
tures—a property critical for PCA, where centering ensures prin­
cipal components reflect true variance rather than artificial 
offsets.128,129 This is exemplified in agricultural NIR spectroscopy, 
where MCN preprocessing elevated prediction accuracy beyond 
99.7% by accentuating wavelength-specific crop quality signa­
tures,130 and in pharmaceutical quality control, where it resolved 
overlapping peaks in complex formulations (e.g., sodium hyaluro­
nate mixtures) with correlation coefficients exceeding 0.999.131

Orthogonal signal correction
Orthogonal signal correction (OSC)132–136 extends MCN’s vari­
ance-centric philosophy into multivariate space, addressing a 
critical limitation: while MCN removes global offsets, OSC sys­
tematically eliminates signal components orthogonal to target 
variables (e.g., analyte concentrations), leading to more robust 
modeling.

The Direct OSC (DOSC)137 algorithm accomplishes this 
through a three-step projection and decomposition process. 
First, the target response variable Y (e.g., concentration) is de­
composed into its spectral-space projection ̂Y and an orthog­
onal residual F:

(

)−1XTY
(Equation 79) 

Y = X

XTX

where ̂Y represents the predictable variations in Y captured by X, 
while F contains noise unrelated to X. Crucially, the same decom­
position is applied to the spectral data X itself, splitting it into a 
component aligned with ̂Y and an orthogonal subspace Z:

Z = (𝕀−
ŶY†)X
(Equation 80) 

ll
OPEN ACCESS

Here, Z (satisfying ZT̂ Y = 0) isolates spectral variations uncorre­
lated with Y, and ̂Y† denotes the Moore-Penrose pseudoinverse, 
ensuring numerical stability in ill-conditioned cases.

To extract and remove structured noise, DOSC applies PCA/ 
SVD to Z, deriving its dominant variations (U). These are then 
mapped back to the original data space through a correction 
weight matrix W, computed as:

W = X†U;
Unew = XW
(Equation 81) 

where X† again ensures robust inversion. The final projection 
loadings (P) for noise subtraction are given by:

(

)−1
(Equation 82) 

P = XTUnew

UT

newUnew

With these, the corrected spectral data (XDOSC) is obtained by 
removing the noise subspace:

XDOSC = X −
UnewPT
(Equation 83) 

New prediction samples (Xpre) are transformed analogously, 
retaining consistency between training and future data. The 
correction first projects Xpre onto the orthogonal space to cap­
ture Y-irrelevant variations via:

Upre = XpreW
(Equation 84) 

Here, Upre captures the interference components in Xpre 
aligned with the training set’s orthogonal subspace Z. Then re­
moves them by:

XDOSC

pre
= Xpre −
UprePT
(Equation 85) 

pre 
is the corrected spectral data ready for 
prediction.

where XDOSC

The correction method demonstrates broad spectroscopic 
utility, transforming predictive accuracy across applications: 
By projecting data into orthogonal space (Xpre→Upre) and 
removing interference (XDOSC

pre
), it elevates rice bran oil analysis 
(R2 : 0:50→0:987) through humidity elimination,138 enables 
single-component glucose prediction in bioreactors,139 and 
enhances 
soil 
monitoring 
(R2 + 
0:259, 
RMSE↓3.203 
g/kg).140,141 While outperforming univariate approaches, its 
computational overhead necessitates tradeoff evaluation in 
resource-constrained settings.

Min-max normalization
While methods like OSC selectively remove structured noise 
through orthogonal projections, min-max normalization (MMN) 
operates as a domain-agnostic scaling tool, universally bound­
ing data ranges without distinguishing signal from interference. 
MMN is a linear transformation method that preserves relative 
feature distributions by mapping data to [0,1]127,142:

zi =
xi −
xmin
xmax −
xmin

(Equation 86) 

iScience 28, 112759, July 18, 2025 
27 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 027. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 028

```text
Review
ll
OPEN ACCESS

Its simplicity belies broad applicability: Raman-PLS 
models achieve 97% honey origin classification accuracy 
(vs. 85% unscaled),143 random forests identify microplastics 
at 99% precision,144
Terahertz-PLS models predicted 
caffeine/quinic acid/niacin mixtures with 0.0866 RMSE 
reduction,145 and biomedical models (e.g., heart disease 
detection146 and stress level analysis147) benefit from stan­
dardized intensities. However, MMN’s dependency on ex­
tremal values (xmin, xmax) renders it susceptible to outlier 
distortion—a limitation absent in OSC’s covariance-aware 
decomposition.

Z score normalization
ZSN148 addresses the outlier sensitivity of MMN by standardizing 
data based on distributional statistics rather than extreme values. It 
transforms features to have a mean of 0 and variance of 1. For a 
dataset x = [x1;x2;…;xN], ZSN generates the normalized vector z:

√
√
√
√

zi = xi −
x
σ
;
z = x −
x⋅𝕀
σ
;
σ =
1
N

∑
N

(xi −
x)2

i = 1

(Equation 87) 

where 𝕀= [1; 1; …; 1]T is an N-dimensional unit vector, σ is the 
population standard deviation. ZSN projects data onto a hyper­
plane orthogonal to 𝕀and scales it to a hypersphere of radius ̅̅̅̅ N

√

, 
enforcing:

‖z‖ =
N
√

;
〈z; 𝕀〉= 0
(Equation 88) 

This ensures mean-centered, unit-variance distributions while 
mitigating biases from unknown minima/maxima or singularities 
(e.g., spectroscopic scatter effects).

ZSN’s robustness is demonstrated across diverse domains. In 
spectroscopy, it enables PLS/RF-based tea identification149 and 
2D stellar classification via attention mechanisms,150 while simul­
taneously eliminating scatter artifacts caused by particle heteroge­
neity in diffuse reflectance studies. In medical imaging, ZSN 
achieves superior cross-scanner harmonization of radiomic fea­
tures (p < 0.001),151 and its noise suppression capability helps 
resolve multicollinearity in high-dimensional data.124 Additionally, 
the method’s mathematical simplicity and compatibility with local­
ized adaptations (e.g., LSNV152) contribute to its analytical 
precision.

3-Sigma normalization
While ZSN standardizes data to a zero-mean, unit-variance dis­
tribution, 3-Sigma Normalization (3-SN) implements a more 
robust heuristic by truncating values outside x ± 3σ and linearly 
transforming the inlier range to [0,1] via:

zi = xi −
(x −
3σ)
6σ
(Equation 89) 

Here, x and σ denote the dataset’s mean and standard deviation. 
The numerator centers each xi relative to the lower 3σ bound, while 
the denominator scales the result by the total inlier range (6σ).

28 
iScience 28, 112759, July 18, 2025 

iScience

This dual mechanism—statistical truncation followed by linear 
scaling—proves invaluable in clinical spectroscopy, where it 
achieves 97.8% accuracy in breast tumor classification153 while 
mitigating scanner-to-scanner variability.127 By suppressing 
technical noise (e.g., instrumental artifacts) and preserving bio­
logical signals, 3-SN offers a principled balance between outlier 
resilience and data harmonization, complementary to ZSN’s 
Gaussian-centric approach.

l1 normalization
While statistical scaling methods (e.g., Z Score, 3-Sigma) focus 
on distributional properties, vector space methods like l1 
Normalization operate on geometric constraints. By scaling 
components relative to the Manhattan norm (sum of absolute 
values), l1 Normalization preserves sparsity patterns—a critical 
requirement in applications such as non-intrusive load moni­
toring (NILM). Its formulation is given by:

∑
N

zi =
xi
‖x‖1

;
‖x‖1 =

xj
(Equation 90) 

j = 1

Here, zi is the normalized value of the i-th feature, xi is the raw 
value, and ‖x‖1 (the Manhattan or Taxicab norm) computes the 
sum of absolute values across all features.

This approach is particularly effective in NILM, where appli­
ance signatures often exhibit sparse energy consumption pat­
terns (e.g., inactive phases with zero current). By preserving 
these zero-value components through l1 scaling, the method 
achieves 96.42–97.65% accuracy on benchmark datasets 
(PLAID/WHITED).154

Vector normalization (l2 normalization)
Normalization techniques like l1 and l2 address scale invariance 
but prioritize different properties: While l1 normalization (sum of 
absolute values) enforces sparsity by favoring feature selection, 
l2 normalization (Euclidean norm) preserves directional relation­
ships by projecting vectors onto a unit hypersphere—this makes 
it ideal for comparing angular similarity (e.g., cosine distance) 
rather than magnitude. Mathematically, l2 normalization scales 
a vector x by its Euclidean norm:

( ∑
N

) 1

zi =
xi
‖x‖2

2
(Equation 91) 

;
‖x‖2 =

x2

j

j = 1

Its discriminative power is evident in diverse fields: Combined 
with probabilistic PCA (PPCA), it achieves 100% accuracy in 
brain MR classification (5×5-fold cross-validation) by enhancing 
directional contrast,155 while in agricultural spectroscopy, it en­
ables non-destructive kiwifruit sugar prediction (R2 = 0:805) 
through the VN-CARS-PLSR model, reducing spectral data vol­
ume by 88.6% without sacrificing accuracy (RMSEP = 0.498).156

Logarithmic transformation
While l1/ l2 normalization achieves scale invariance through linear 
operations, logarithmic transformation (LT) resolves nonlinear 
distortions by converting multiplicative relationships into additive 
```

[EXTRACTION_LIMITATION: physical PDF page 028: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 028. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 029

```text
iScience
Review

space—particularly valuable for spectral data with exponential 
dynamics or heavy skewness. The transformation is defined as:

zi = logb(xi + c)
(Equation 92) 

where b denotes the logarithmic base (typically 10 or e) adjusts 
scale sensitivity (with base e natural for theory-driven models 
and base 10 preferred for human-readable scales), and c (>0) en­
sures stability at xi = 0. By compressing dynamic ranges and sup­
pressing extreme values, LT stabilizes variance and promotes 
normality, with demonstrated success in pulp quality analysis 
(RMSEP = 128, NIR absorbance)157 and soil organic carbon pre­
diction (R2 = 0:79).158 Unlike l2 normalization’s focus on direc­
tional consistency, LT prioritizes distributional symmetry, though 
its requirement of xi + c > 0 may necessitate alternatives (e.g., 
Box-Cox) for non-positive or power-law-optimized data.

1/n Power transformation
Compared to l2 normalization (directional scaling) or log trans­
forms (multiplicative symmetry), the 1/n power transformation 
(1/n-PT) provides parametric control over value compression, 
balancing flexibility against data constraints. The transformation 
is defined as:

1
n
i
(Equation 93) 

zi = x

where n ∈Z+ determines compression strength: larger n (e.g., 
n = 2 for square roots) yields milder adjustments. By nonlinearly 
suppressing large values, 1/n-PT mitigates outliers and normal­
izes right-skewed distributions, proving advantageous for 
regression 
(variance 
stabilization) 
and 
machine 
learning 
(feature distribution optimization). However, its limitations include 
a requirement for xi ≥0, necessitating data shifting (e.g., xi + c) 
for negative values. Moreover, its compression efficacy depends 
on n, necessitating careful hyperparameter tuning.

In spectroscopic analysis, 1/n-PT improves Cu(II)-DOM bind­
ing quantification. Coupled with biological treatment, it achieves 
89% TOC removal, 55% humic substance enrichment, and 
enhanced complex stability, collectively mitigating environ­
mental hazards.159

Data normalization: linear, geometric, and nonlinear 
approaches
Normalization techniques optimize data for downstream anal­
ysis by addressing scale, distribution, and noise, with nine prom­
inent methods falling into three functional categories.

For linear adjustments, mean centering (MCN) removes base­
line offsets and is fundamental to PCA, though it ignores scale 
standardization. Building on this, MMN constrains values to 
[0,1] for intuitive scaling but suffers under outliers—a weakness 
addressed by Z Score (ZSN), which enforces μ = 0 and σ = 1 
through statistical scaling. To further robustify ZSN, 3-Sigma 
(3-SN) applies probabilistic Winsorization, automatically clipping 
extreme deviations beyond ± 3σ. OSC extends linear ap­
proaches by projection pursuit, stripping multivariate noise 

ll
OPEN ACCESS

orthogonal to targets (e.g., correcting spectral interferents), 
though at higher computational cost.

When geometric properties dominate, l1 normalization priori­
tizes sparsity via Manhattan distances (key for feature selection), 
while l2 normalization preserves directional relationships through 
Euclidean norms, proving superior in tasks like spectral 
discrimination.

Nonlinear dynamics demand specialized transforms: Loga­
rithmic (LT) compression handles exponential-scale data (e.g., 
pixel intensities or highly skewed features), whereas 1/n-PT sta­
bilizes heteroscedastic variance in regression via parametric 
scaling—e.g., square roots (n = 2) for Poisson-like distributions.

Method selection balances data traits and analytical goals: 
outlier resilience favors ZSN or 3-SN over MMN; high-dimen­
sional noise necessitates OSC; nonlinear skewness calls for LT 
or 1/n-PT; and geometric needs dictate l1 (sparsity) versus l2 
(directionality). Real-world pairings include MMN+LT for image 
preprocessing, l2 +LT for NLP embeddings, and ZSN+3-SN for 
environmental sensor normalization, each combo addressing 
domain-specific challenges.

FILTERING AND SMOOTHING

Building upon normalized spectral data (scaled and distribution- 
optimized via Z score, OSC, etc.), filtering and smoothing 
methods form the subsequent critical layer of preprocessing. 
These techniques target structured noise—high-frequency fluc­
tuations, baseline drift, or stochastic artifacts—while preserving 
spectral fingerprints (e.g., peak positions, relative intensities, 
and band shapes) essential for downstream tasks like classifica­
tion or regression. Here, we systematically present seven core 
methods, ordered by computational complexity and methodo­
logical interdependencies. Each approach negotiates the 
trade-off between noise suppression and feature fidelity, with 
selection guidelines provided for diverse spectroscopic modal­
ities (e.g., Raman, NIR, and MS).

Gaussian filtering
Gaussian filtering (GF) applies weighted averaging via a 
Gaussian kernel G(x) to suppress high-frequency noise while 
preserving spectral signatures:

G(x) =
1

2πσ2
√
e−
x2

2σ2
(Equation 94) 

The kernel’s width (σ) directly controls the trade-off between 
noise attenuation and feature distortion—smaller σ retains sharp 
peaks but may leave residual noise, whereas larger σ risks 
oversmoothing.

In practice, GF operates as a convolution-based low-pass filter, 
with its cutoff frequency fc≈1 =(2πσ) naturally excluding high-fre­
quency artifacts (e.g., detector noise). For LIBS data, σ proved 
critical for resolving emission lines (e.g., Li I 670.8 nm)—a value 
too small fails to attenuate noise, while too large merges adjacent 
peaks. When combined with stacked correlation feature selection, 
this approach enabled 100% accuracy in Dendrobium species 
classification—outperforming SVM/RF/KNN by 10–20%.160

Further, GF’s integration with baseline removal and normalization 

iScience 28, 112759, July 18, 2025 
29 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 029. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 030

```text
Review
ll
OPEN ACCESS

ensured robust mineral classification (e.g., lithium ores in complex 
matrices161), underscoring its versatility in spectral preprocessing.

Savitzky-Golay filtering
Savitzky-Golay filter (SGF) extends GF’s concept by fitting local 
degree-N polynomials within a sliding window of 2M + 1 points. 
Its smoothed output at point n is the central value of the fitted 
polynomial p(k)162,163:

∑
M

y[n] =

h[m]x[n −
m]
(Equation 95) 

m = −M

where the finite impulse response (FIR) coefficients h[m] derive 
from least-squares regression on the Vandermonde matrix A of 
polynomial bases (1; k; k2; …; kN) , computed as the 0th row of 
(ATA)−1AT. The filter preserves spectral moments up to order 
N, unlike GF’s fixed spectral attenuation. The trade-offs are 
controlled by window size (M) and polynomial degree (N). Larger 
M enhances noise suppression but blurs transient features (cf. 
GF’s σ parameter), while higher N retains sharp peaks but over­
fits noise (GF lacks this adaptability).

Applications leverage SGF’s balance between noise removal 
and feature fidelity. It achieves 2.35× SNR enhancement in 
methane detection (LITES),164
improves soil phosphorus 
prediction (R2 = 0:81 with adaptive MRLFOSGF165) in Vis-NIR 
datasets,166 reduces CO spectral errors from 25.2% to 5.9% 
(Vis-NIR),167 and maintains 0.53 ppm accuracy in TDLAS gas 
monitoring,168 with its noise suppression and peak-preserving 
capabilities making it indispensable across spectroscopy and in­
dustrial sensing applications.

Wiener filtering
While SGF excels in local smoothing and spectral peak preser­
vation, Wiener filtering (WF) provides a statistically optimal 
framework by minimizing the total mean-square error (MSE) 
across all frequencies:

[

|F(ν) −
F(ν)|2]

∑

ε2 =

𝔼

(Equation 96) 

ν

where ̂F(ν) = D(ν)W(ν) defines the estimated signal. For a noisy 
observation D(ν) = F(ν)H(ν) + N(ν) (with system distortion H(ν)
and noise N(ν)), WF’s closed-form solution adaptively sup­
presses degradation by incorporating both the system response 
and local SNR169:

⎧
⎪
⎪
⎪
⎨

W(ν) =
H∗(ν)

|H(ν)|2 + Pnn(ν)

(Equation 97) 

Pss(ν)

⎪
⎪
⎪
⎩

F restored(ν) = D(ν)W(ν)

where it explicitly leverages signal and noise power spectra (Pss;
Pnn). Assuming F(ν) and N(ν) are uncorrelated (𝔼[F(ν)N ∗(ν)] = 

0), WF outperforms heuristic methods like SGF in noise-modeled 
scenarios.

30 
iScience 28, 112759, July 18, 2025 

iScience

In precision spectroscopy, WF reduced CH4 detection limits 
from 150 ppm to 100 ppm (vs. SGF’s 120 ppm),170 while in hyper­
spectral imaging, it achieved comparable SNR (17 dB) with supe­
rior robustness to non-uniform noise171; For miniature spectrome­
ters, where SGF suffers abrupt noise transitions due to 
fixed-window smoothing, WF improved resolution by 40% through 
SNR-adaptive suppression.172 Unlike SGF’s static polynomial 
fitting, WF dynamically adjusts to local SNR conditions—proving 
indispensable for applications like motion artifact removal in NIR 
spectroscopy.

Kalman filtering
While WF provides an optimal frequency-domain solution for 
stationary processes, Kalman filtering (KF)173 extends this 
framework to non-stationary signals by recursively updating 
state estimates in real-time.

The KF algorithm operates via two core stages: the time up­
date (prediction) and measurement update (correction). Time 
update propagates the prior state estimate ̂ xk −1 and error 
covariance Pk −1 forward equations174,175:

{

k = Âxk −1
Prior Covariance:
P−

State prediction:
x−

k = APk −1AT + Q
(Equation 98) 

Here, x−

k represent the predicted state and error covari­
ance, respectively, with A as the state transition matrix and Q as 
process noise covariance.

k and P−

Measurement update integrates new observations zk to refine 
predictions:

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

Measurement equation:
zk = Hxk + vk
Residual:
yk = zk −
Ĥx−

k

k HT(

)−1

k HT + R

Kalman gain:
Kk = P−

HP−

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

k + Kkyk
Posterior covariance:
Pk = (I −
KkH)P−

Posterior state:
xk =̂ x−

k

(Equation 99) 

Here, H maps state to measurement space, vk is measurement 
noise (covariance R), and Kalman gain Kk optimally balances 
prediction and observation. The covariance matrices P−

k and 
Pk quantify estimation errors (e−

k , ek):
⎧
⎨

[

)T]

(

P−

k = E

e−

e−

;
e−

k = x−

k −
x−

k ;
Prior

k

k

[

ek(ek)T]

⎩

Pk = E

;
ek = xk −
xk;
Posterior

(Equation 100) 

KF recursively minimizes the posterior error covariance Pk in 
the minimum mean square error (MMSE) sense, adapting 
dynamically to new data. KF’s versatility is demonstrated across 
spectroscopic techniques, where it enhances precision by 
fusing model predictions with noisy sensor data.

The recursive nature of KF allows it to adapt to dynamic sys­
tems, making it particularly effective in spectroscopic applica­
tions where real-time noise suppression and drift correction 
```

[EXTRACTION_LIMITATION: physical PDF page 030: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 030. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 031

```text
iScience
Review

are critical. This is demonstrated in the following cases. In NO2 
cavity ring-down spectroscopy, it improved detection limits 
9.12-fold by suppressing transient noise.176 For glucose Raman 
spectroscopy, it reduced PLS model RMSE from 0.38 to 0.17 
g/L. In LIBS steel analysis,177 it corrected instrumental drift, 
lowering Mn prediction RSD from 35% to 11%.178 Remarkably, 
for QCL CO2 isotopologues, it achieved δ13C (−9.19 ± 0.29‰) 
and δ18O (−1.46 ± 0.34‰) measurements with 7-fold better pre­
cision in just 1 s, matching 95-s averaging.179

Neural network adaptive filter
While KF provides optimal state estimation under linear 
Gaussian assumptions, Neural Network Adaptive Filtering 
(NNAF)180,181 extends this framework by learning nonlinear dy­
namics and noise characteristics directly from data, enabling 
robust performance in complex environments. The NNAF 
method combines the stability of least mean squares (LMS) 
filtering with the adaptability of neural networks through back­
propagation optimization, where key parameters are carefully 
designed to balance convergence speed and steady-state error.

The core algorithm operates through three fundamental 
components:

First (Error Calculation), the instantaneous prediction error 
quantifies the discrepancy between the desired signal and filter 
output182:

e(n) = d(n) −
XT(n)W(n)
(Equation 101) 

where d(n) represents the desired signal (reference measure­
ment), X(n) denotes the input vector (current signal observa­
tions), and W(n) is the adaptive weight vector containing the filter 
coefficients.

Next (Weight Update Mechanism), the filter coefficients are 
adjusted using a modified LMS rule:

W(n + 1) = W(n) + ue(n)XT(n)
(Equation 102) 

The adaptive learning factor u dynamically controls the update 
magnitude, preventing instability while maintaining fast 
convergence.

Finally (Adaptive Step Size Control), the critical adaptation 
component u is governed by:

⎧
⎨

umax;
β > umax
umin;
β < umin
β;
otherwise

u =

(Equation 103) 

⎩

To ensure the convergence, β must satisfy β < n=λmax, where 
λmax is the maximum eigenvalue and is positive. To speed up 
convergence, the core adaptation logic combines a sigmoid- 
shaped controller (instantaneous error function) and an error- 
driven exponential term (error factor):

(

)(

e|x|r −
1
)

−
0:5 +
1
1 + e−a|x|

u =

(Equation 104) 

The term 1=(1 + e−a|x|) regulates adaptation sensitivity, 
where parameter a controls steepness. The term e|x|r −
1 intro­

ll
OPEN ACCESS

duces nonlinear error-driven adjustments, with exponent r gov­
erning growth intensity.

The NNAF demonstrates superior denoising capabilities in 
practical 
applications, 
including 
spectroscopic 
analysis: 
achieved an SNR improvement of 3–4 dB in predicting copper 
and cobalt impurity concentrations in UV-Vis spectra during 
wet zinc extraction processes; and prediction accuracy: deliv­
ered a goodness-of-fit (R2) exceeding 0.99182, confirming highly 
reliable modeling performance.

Wavelet shrinkage denoising method
While NNAF relies on learned nonlinear mappings for adaptive 
denoising, wavelet shrinkage denoising (WSD) employs trans­
form-domain processing, offering computationally efficient and 
theoretically optimal noise removal through thresholding of 
sparse wavelet representations. WSD is particularly effective 
for piecewise-smooth signals with transient features, where 
noise and signal components can be separated via rigorously 
derived thresholds. A standard approach is the universal 
threshold from VisuShrink,183,184 defined as:

j
2 ln N
√

λ = σNoise

(Equation 105) 

where σNoise

j 
estimates the noise standard deviation at decompo­
sition level j, and N is the signal length. For improved adaptability, 
level-dependent thresholds may be used185:

)
√

j
2 log2
(

λj = σNoise

Nj

(Equation 106) 

where Nj represents the number of coefficients at level j. More 
sophisticated methods apply locally adaptive thresholds based 
on coefficient statistics184:

λj;L = μj −
κj;Lσj;
λj;H = μj + κj;Hσj
(Equation 107) 

where, μj and σj denote the mean and standard deviation of 
wavelet coefficients at level j:

√
√
√
√

/

∑
Nj

∑
Nj

(

)2

Nj;
σj =
1
Nj −
1

μj =

wj;i

wj;i −
μj

i = 1

i = 1

(Equation 108) 

Thresholds are applied via hard thresholding:

{ wj;i
wj;i
≥λj
0
wj;i⃒⃒< λj

~wj;i =

(Equation 109) 

or soft thresholding, which ensures smoother transitions:

(

)

(⃒⃒

)

~wj;i = sgn

wj;i

⋅max

wj;i⃒⃒−
λj; 0

(Equation 110) 

where sgn( ⋅) preserves the coefficient’s sign.

The denoising process involves: Selecting a wavelet basis 
(e.g., Daubechies and Symlet), Decomposing the signal to an 
optimal level k = [log2 N], Estimating σNoise

j 
(e.g., via MAD), 

iScience 28, 112759, July 18, 2025 
31 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 031. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 032

```text
Review
ll
OPEN ACCESS

thresholding detail coefficients, and reconstructing via inverse 
discrete wavelet transform (IDWT).

This approach demonstrates remarkable performance: In 
THz-TDS measurements of GFRPs, it reduced thickness errors 
from 16.4% to 3.7%.186 For ESR spectroscopy, it achieved 32 
dB SNR improvement versus conventional methods (10 dB).184

The method’s strength lies in its statistically informed thresh­
olding, adaptively distinguishing signal from noise—crucial for 
precision-demanding applications like materials science and 
spectral analysis.

Hilbert vibration decomposition (HVD)
While WSD employs fixed wavelet bases for noise suppression, 
Hilbert vibration decomposition (HVD) adaptively extracts signal 
components through envelope demodulation—leveraging the 
analytic signal derived from the Hilbert transform of the original 
signal x(t)187–189:

∫∞

H[x(t)] = 1

x(τ)
t −
τ dτ
(Equation 111) 

π P:V:

−∞

where P:V: denotes the Cauchy principal value. The analytic 
signal is constructed as:

z(t) = x(t) + iH[x(t)] = A(t)eiϕ(t)
(Equation 112) 

with instantaneous frequency ω(t) = dϕ(t)=dt, where A(t) and 
ϕ(t) represent the instantaneous amplitude and phase respec­
tively. The decomposition algorithm proceeds as follows:

First, extract the dominant component x1(t) through demodu­
lation with reference frequency ωr:

⎧
⎪
⎪
⎨

〈x1(t)〉= A1(t)

2
cos[ϕ1(t)]

(Equation 113) 

⎪
⎪
⎩

〈~x1(t)〉= A1(t)

2
sin[ϕ1(t)]

Next, reconstruct the vibrational mode:

x1(t) = A1(t)cos[ϕ1(t)]
(Equation 114) 

Finally, obtain residual signal:

r(t) = x(t) −
x1(t)
(Equation 115) 

The process repeats on r(t) until standard deviation of succes­
sive frequency estimates falls below δ = 0:001.190

This method has demonstrated remarkable performance in 
applications such as structural vibration analysis and spectro­
scopic signal processing, where it can enhance signal-to-noise 
ratios from 3.53 to 130.64189 and improve classification accu­
racy from 40% to 90.25%.191 While particularly effective for 
oscillatory AM/FM signals, complementary approaches may be 
required for non-harmonic components.

Spectroscopic filtering: toward a domain-adaptive 
framework
Filtering and smoothing methods offer distinct advantages for 
spectral data preprocessing: GF employs weighted averaging 

32 
iScience 28, 112759, July 18, 2025 

iScience

to suppress noise, excelling at high-frequency noise reduction 
though requiring careful parameterization to avoid over-smooth­
ing; KF, through state-space modeling, provides optimal recur­
sive estimation for dynamic systems with time-varying signals, 
while WF operates in the frequency domain to minimize mean- 
square error by leveraging signal-to-noise statistics in stationary 
processes. For complex datasets, the neural network adaptive 
filter (NNAF) combines LMS stability with neural network flexi­
bility for robust denoising, whereas Savitzky-Golay filtering pre­
serves peak integrity via local polynomial regression to balance 
noise removal and feature retention. Meanwhile, WSD exploits 
signal sparsity in multiscale domains through adaptive thresh­
olding, and HVD specializes in nonstationary multicomponent 
signal analysis via instantaneous frequency extraction. Ulti­
mately, the choice among these techniques hinges on noise 
characteristics, signal dynamics, and the critical trade-off be­
tween smoothing intensity and feature fidelity.

SPECTRAL DERIVATIVES

While smoothing suppresses noise in spectral data, it often ob­
scures subtle features. Spectral derivative preprocessing22 ad­
dresses this by computing derivatives to enhance slope varia­
tions while suppressing baseline drift. Unlike smoothing, 
derivatives sharpen inflection points, improving spectral resolu­
tion—critical for hyperspectral imaging and vibrational spectros­
copy. This approach balances noise resilience with feature 
discrimination. Derivative techniques amplify weak spectral fea­
tures while reducing noise and scattering artifacts. Their effec­
tiveness depends on the differentiation method, which governs 
the resolution-noise tradeoff. We systematically evaluate four 
key derivative methods by their mathematical sophistication 
and practical utility.

Finite difference method
As the most fundamental numerical differentiation approach, the 
finite difference method (FDM) computes derivatives by approx­
imating discrete differences between adjacent spectral points. 
Assuming the spectral signal is sampled at discrete points xi, 
with a constant sampling interval h, FDM can be mathematically 
expressed as follows22:

⎧
⎪
⎪
⎨

i = yi −
yi −1
h
;
h = xi + 1 −
xi

y′

(Equation 116) 

⎪
⎪
⎩

i = yi + 1 −
2yi + yi −1
h2

y′′

i by calculating the dif­
ference between consecutive spectral data points yi and yi −1, 
normalized by the sampling interval h. Similarly, the second de­
rivative y′′ is computed using a centered difference formula 
involving yi + 1, yi, and yi −1. While computationally efficient, 
FDM suffers from inherent noise sensitivity, where minor fluctu­
ations lead to amplified derivative artifacts. Truncation errors 
further limit accuracy, scaling linearly (O(h)) and quadratically 
(O(h2)) for the first and second derivatives, respectively. This 
makes FDM primarily useful for clean, high-resolution spectra 
where computational simplicity is prioritized over robustness.

FDM approximates the first derivative y′
```

[EXTRACTION_LIMITATION: physical PDF page 032: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 032. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 033

```text
iScience
Review

Savitzky-Golay derivatives
An extension of FDM, the Savitzky-Golay derivatives (SGD) ad­
dresses noise amplification by incorporating polynomial smooth­
ing prior to differentiation.192,193 The SGD method operates by se­
lecting a window of n = 2m + 1 (where n typically ranges up to 25) 
consecutive points within a spectral interval of N points, with the 
central point designated as ui. These points are initially fitted to 
a p-th order polynomial, Yj, expressed as follows:

∑
p

cqjq = a0 + a1j + … + apjp
(Equation 117) 

Yj =

q = 0

Then, the coefficients corresponding to its various derivatives 
are derived through polynomial fitting. Subsequently, a least 
squares fitting procedure is applied to the spectrum Yj within 
the window, with the fitting error denoted as S:

∑
m

(

)2
(Equation 118) 

S =

Yj −
yj

j = −m

Minimization of this error is achieved by solving the partial de­
rivative condition ∂S=∂ak = 0. Curve smoothing in SGD is 
centered at j = 0, where a set of coefficients {p(0)

s } is deter­
mined to compute the smoothed value ui of the i-th point. Alter­
natively, distinct sets of coefficients {p(q)

s } can be utilized to 
calculate the smoothed values of the q-th derivative, as repre­
sented by dqui=dxq, where i = m + 1;…;N −
m −
1:

/

∑
m

∑
m

dxq =

ui =

p(0)

s ui + s;
dqui

p(q)

s ui + s

s = −m

s = −m

(Equation 119) 

s
=
3[3m2 + 3m −
1 −
5s2]
(2m + 3)(2m + 1)(2m −
1)
(Equation 120) 

p(0)

s
=
3s
(2m + 1)(m + 1)(m)
(Equation 121) 

p(1)

s
=
30[3s2 −
m(m + 1)]
(2m + 3)(2m + 1)(2m −
1)(m + 1)(m) (Equation 122) 

p(2)

where, p(0)

s and p(2)

s correspond to the coefficients for the zero 
and second derivatives of SGD, respectively, obtained through 
fitting with second- or third-order polynomials. Similarly, p(1)

s de­
notes the coefficient for the first derivative of SGD, derived from 
a second-order polynomial fit.194

The Savitzky-Golay (SG) filter shares a convolution-based 
approach with mean filtering but includes polynomial fitting for 
simultaneous smoothing and derivative computation. Its ability 
to preserve spectral features makes it particularly effective in 
classification tasks; for instance, SG first derivatives paired 
with SVM classifiers achieved 100% accuracy in NIR-based 
wood species identification.195 In baseline correction of Rho­
diola FT-NIR spectra, the Norris-Williams (NW) derivatives 
showed slightly higher R2 values (98.5 vs. 96.5 for first deriva­
tives; 97.4 vs. 93.1 for second derivatives), but SG derivatives 

ll
OPEN ACCESS

offer greater flexibility in optimizing window size and polynomial 
order.196 SG second derivatives excel in crystallization moni­
toring, balancing noise suppression, feature enhancement, and 
computational efficiency for real-time analysis.197 The method’s 
strength lies in its dual smoothing-differentiation capability, 
which retains spectral features better than simple filters. Howev­
er, performance hinges on careful parameter selection (polyno­
mial order, window size), requiring dataset-specific tuning.

Norris-Williams derivatives
Like SGD, the Norris-Williams derivatives (NWD)198,199 integrates 
smoothing with derivative computation but replaces polynomial 
regression with a moving-average filter. Assuming spectral sig­
nals are sampled at discrete points xi with a constant interval h, 
the method constructs its mathematical model as follows:

⎧
⎪
⎪
⎪
⎪
⎨

∑
m

yi =
1
2m + 1

yi + j

j = −m

(Equation 123) 

⎪
⎪
⎪
⎪
⎩

i = yi −
yi −1
h
;
y′′

i = yi + 1 −
2yi + yi −1
h2

y′

In this method, spectral smoothing is first achieved by averaging 
2m + 1 points within a window centered on measurement point i, 
where m defines the window size. The smoothed signal yi then 
serves as the basis for derivative calculations. The first derivative 
y′

i is computed as the difference between consecutive smoothed 
values (spaced by h), while the second derivative y′′

i incorporates 
a second-order difference to capture curvature.

The NWD method effectively combines smoothing with gap- 
size adjustment to reduce noise and improve the signal-to-noise 
ratio (SNR), outperforming traditional finite difference methods 
(FDMs). It excels in detecting segregation in particulate systems, 
particularly for trace components (e.g., enzyme placebo gran­
ules in complex mixtures). Unlike standard first/second deriva­
tives, SNV, or SG smoothing, NWD minimizes noise interference 
while preserving spectral details, making it particularly effective 
for low-concentration detection.

In NIR spectral analysis, NWD achieved a high segregation in­
dex (0.71) with minimal error (low MAE and MAPE), proving reli­
able for industrial quality control.199 However, NWD’s perfor­
mance depends on optimizing the smoothing window (m) and 
gap size (h) for each application. Its simplicity enables fast 
computation—beneficial for real-time industrial processing.

Compared to SG’s polynomial flexibility, NWD’s uniform 
smoothing may occasionally obscure fine spectral features. 
Nonetheless, it remains superior in applications prioritizing noise 
suppression and rapid analysis, as demonstrated in enzyme 
granule segregation studies.

Grunwald-Letnikov fractional order derivation
Building on NWD’s robustness of in industrial applications, the 
Grunwald-Letnikov fractional-order derivative (GL-FOD) en­
hances spectral processing flexibility through fractional-order 
differentiation. By tuning the derivative order α, GL-FOD opti­
mizes feature resolution for complex spectral datasets— 
capturing nonlinear patterns inaccessible to integer-order 

iScience 28, 112759, July 18, 2025 
33 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 033. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 034

```text
Review
ll
OPEN ACCESS

derivatives. For a continuous function (x) , GL-FOD is rigorously 
defined as200–202:

[

]

b −a

h

∑

(−1)mΓ(α + 1)
Γ(m + 1)Γ(α −
m + 1)f(x −
mh)

1
hα

dαf(x) = lim

h→0

m = 0

(Equation 124) 

where h is the step size, a and b are the lower and upper 
limits of differentiation, [(b −a) =h] refers to the integer part of 
(b −
a)=h, and Γ(z) denotes the gamma function for interpola­
tion, given by:

∫+ ∞

0
uz −1e−udu = (z −
1)!
(Equation 125) 

Γ(z) =

For discrete spectral signals y = [y1;y2;⋯;yn], the discrete im­
plementation uses an n × n fractional differential matrix Dα:

⎡

⎤

d1
0
⋯
0
⋯
0
0

⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎢⎣

⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎥⎦

d2
d1
0
⋱
⋱
⋱
⋮

⋮
⋱
⋱
⋱
0
⋱
0

Dα = 1

; dk =
Γ(k −
α)
Γ(k + 1)Γ(−α)

dk
⋯
d2
d1
0
⋱
⋮

hα

0
⋱
⋱
⋱
⋱
⋱
0

⋮
⋱
dk
⋯
d2
d1
0

0
⋯
0
dk
⋯
d2
d1

(Equation 126) 

where the series truncation at k = 20 (due to dk≈0 for k ≫ 1) bal­
ances accuracy and computational efficiency.

GL-FOD has demonstrated remarkable efficacy in extracting 
nonlinear 
features from hyperspectral 
data, significantly 
enhancing analytical accuracy across diverse applications. In 
agriculture, GL-FOD coupled with PLS regression achieved an 
R2 of 0.84 for cadmium detection in rice leaves,201 while a 0.6-or­
der derivative combined with random forest regression improved 
soil organic matter prediction (R2 = 0:66).62 For winter wheat 
monitoring, a 0.3-order derivative with CARS-ETsR modeling at­
tained a validation R2

v of 0.8667 in chlorophyll density estimation, 
outperforming integer-order derivatives by 17% in Na+ correlation 
enhancement.203 Notably, in reservoir characterization, GL-FOD’s 
recursive formulation with Hausdorff accumulation kernels 
demonstrated superior volatility modeling and long-term trend 
capture (higher R2, lower RMSE versus conventional models).204

Spectral derivatives: balancing resolution and noise
The four derivative approaches—FDM, NWD, SG, and GL- 
FOD—offer distinct advantages and trade-offs in spectral anal­
ysis. FDM provides straightforward implementation but suffers 
from significant noise sensitivity, limiting its utility in low-SNR en­
vironments. NWD (Norris-Williams derivatives) excels in noise 
suppression and real-time processing, making it particularly suit­
able for industrial quality control where baseline stability is crit­
ical. SG (Savitzky-Golay) achieves a balance between smooth­

34 
iScience 28, 112759, July 18, 2025 

iScience

ing and feature preservation through polynomial fitting, though 
its fixed-window design restricts adaptability to dynamic spec­
tral features. In contrast, GL-FOD leverages fractional calculus 
to enable fine-tunable differentiation, delivering superior multi- 
scale resolution for complex datasets such as nonlinear min­
eral-organic mixtures. While NWD and SG are efficient for routine 
applications, GL-FOD represents a more advanced solution 
when precision and flexibility are paramount. Ultimately, method 
selection depends on the interplay of noise tolerance, computa­
tional efficiency, and spectral detail requirements—with GL-FOD 
emerging as the preferred choice for applications demanding 
high feature discrimination.

DATA INFORMATION MINING

Conventional spectral preprocessing relies on removal-based 
techniques (e.g., noise filtering, baseline correction), often over­
looking intrinsic data relationships. In contrast, correlation- 
driven approaches (e.g., 2D/3D correlation) exploit interdepen­
dencies among spectral points to extract latent information.

The three-dimensional correlation method (3dCM)205 en­
hances spectral analysis through sequential Hilbert transforms 
(HT) and tensor product. Given a spectral dataset with q sample 
types, each type k contains sk spectra (total samples s = 
∑q

k = 1 sk) and w frequency points (matrix M ∈ℝs×w). The pro­
cess involves three key steps:

Step 1: Orthogonal Signal Generation via HT. For each sam­
ple type k, apply HT to spectral matrix M(k) to obtain a 90◦

phase-shifted matrix H(k):

∫∞

[

M(k)]

= 1

M(k)(τ)

H(k) = H

t −
τ dτ
(Equation 127) 

π

−∞

Step 2: 2D Correlation Matrix Construction. The tensor prod­
uct of M(k) and H(k) generates a 2D correlation matrix X(k)

(2dCM206):

[

]T

∑
sk

X(k)

ij
=

H(k)

M(k)

(Equation 128) 

im

mj

m = 1

After vectorization to Y(k) (Y ∈ℝs′×w′), a second HT is applied 
to produce H′(k):

[

Y(k)]

H′(k) = H

(Equation 129) 

Step 3: 3D Tensor Expansion. The final 3D correlation matrix 
Z(k) is computed by:

∑
s′

∑
s

[

]T

Z(k)

H′(k)

M(k)

ij
=

(Equation 130) 

im′

mj

m′ = 1

m = 1

ij 
yields W(k) (W ∈ℝs′′×w′′)with cubically 
expanded resolution (w′′ = w3) and augmented sample size s(3):

Vectorization of Z(k)
```

[EXTRACTION_LIMITATION: physical PDF page 034: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 034. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 035

```text
iScience
Review

⎛

⎞

⎝∑
s(2)

∑
q

k
−1

∑
sk

∑
sk −1

∑
sk

s(3) =

⎠;
s(2)

j

k
=

j

k = 1

i = 1

j = 1

i = 1

j = i + 1

(Equation 131) 

In practical applications like Chinese handmade paper authenti­
cation, this preprocessing boosted machine learning accuracy 
from <10% to >99% across PCA-LR, PLS-LR, KNN, RF, and 
CNN models by effectively increasing both spectral resolution 
and training data volume.142

DISCUSSION AND CONCLUSION

The evolution of spectral preprocessing has progressed from 
basic noise removal to sophisticated information enhancement 
strategies, with modern techniques now targeting specific 
analytical challenges through optimized approaches. Cosmic 
ray removal exemplifies the precision-speed trade-off, span­
ning rapid moving average filtering to advanced WSD and 
kernel PCA residual diagnosis (KPCARD), while baseline 
correction has advanced from polynomial fitting to adaptive 
asymmetric least squares (AsLS) and interpretation-guided 
DL models. Scattering correction techniques like MSC and its 
extended variant (EMSC)—especially effective for biological 
samples via combined PCA denoising—along with SNV 
normalization demonstrate method specialization for distinct 
interference types. Normalization methods such as Z score 
standardization and L2 normalization provide fundamental vari­
ance stabilization, whereas derivative analysis now benefits 
from fractional-order differentiation (GL-FOD)’s superior multi­
component 
resolution 
compared 
to 
traditional 
finite 
differences.

Conventional spectral preprocessing relies on subtraction- 
based techniques (e.g., noise reduction and baseline correction), 
which often compromise underlying data correlations. In 
contrast, emerging correlation-based methods—particularly 
three-dimensional correlation analysis (3dCM)—explicitly pre­
serve spectral interdependencies while providing deeper in­
sights into spectral relationships. By leveraging Hilbert trans­
forms and tensor operations, this approach expands spectral 
resolution from [w] to [w3] dimensions, significantly enhancing 
feature discrimination, as evidenced by benchmark classifica­
tion accuracy improvements from <10% to >99% in material 
authentication studies.

Challenges remain, however: manual parameter tuning im­
pedes high-throughput implementation, computational de­
mands vary widely (from efficient MAF to intensive WSD/ 
KPCARD), and the opacity of DL models hinders interpretability. 
Addressing these limitations is critical for broader adoption of 
advanced spectral analysis.

Future progress in spectroscopic data preprocessing will 
depend on three critical advancements.

(1) Context-aware algorithms capable of dynamic adaptation 

to varying data conditions;
(2) Hybrid modeling frameworks that integrate physics- 

based constraints (e.g., correlation-preserving methods 

ll
OPEN ACCESS

such as 3dCM) to enhance the robustness of data-driven 
approaches;
(3) Reinforcement learning-driven automation to optimize the 

trade-off between computational efficiency and informa­
tion fidelity.

These innovations—illustrated, for example, by 3dCM’s 
Hilbert-transform-enhanced tensor operations (improving clas­
sification accuracy from <10% to >99% in benchmark 
cases)—signal a paradigm shift from mere distortion correction 
to structured feature enhancement. By unifying computational 
efficiency, physical fidelity (via spectral relationship encoding), 
and autonomous optimization, next-generation preprocessing 
methods will transform spectroscopic analysis into a powerful, 
information-enriching platform for both scientific and industrial 
applications.

Limitations of the study
This review primarily focuses on high-impact publications to 
ensure methodological rigor, though we acknowledge that 
certain niche or industry-specific approaches may receive less 
coverage, and some methods may be inherently tailored to spe­
cific spectral techniques (e.g., Raman vs. NIR) or application do­
mains (e.g., biomedical vs. agricultural). Given the rapid ad­
vancements in AI-driven spectral analysis, some cutting-edge 
developments might not yet be fully reflected in the existing liter­
ature. Direct comparisons between preprocessing techniques 
(e.g., baseline correction vs. smoothing filters) are inherently 
challenging due to methodological incompatibilities, where 
each approach is typically optimized and validated against 
distinct metrics or task-specific objectives. Lab-scale results 
may require further validation under real-world conditions. While 
our systematic approach aims to mitigate bias, the broader liter­
ature landscape exhibits a natural inclination toward widely cited 
methodologies, whereas hardware implementation challenges 
(e.g., computational efficiency and cost) merit deeper explora­
tion in future work. Additionally, the scarcity of embedded-sys­
tem validations highlights opportunities for extending this 
research direction in subsequent studies.

ACKNOWLEDGMENTS

This research received no specific grant from funding agencies in the public, 
commercial, or not-for-profit sectors.

AUTHOR CONTRIBUTIONS

C.S.Y.: Conceptualization, methodology, investigation, formal analysis, 
writing – original draft, writing – review and editing.

DECLARATION OF INTERESTS

There are no competing interests.

REFERENCES

1. Zhang, W., Kasun, L.C., Wang, Q.J., Zheng, Y., and Lin, Z. (2022). A Re­
view of Machine Learning for Near-Infrared Spectroscopy. SENSORS 22, 
9764. https://doi.org/10.3390/s22249764.

2. Hao, Z., Liu, K., Lian, Q., Song, W., Hou, Z., Zhang, R., Wang, Q., Sun, C., 
Li, X., and Wang, Z. (2024). Machine learning in laser-induced breakdown 

iScience 28, 112759, July 18, 2025 
35 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 035. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 036

```text
Review
ll
OPEN ACCESS

spectroscopy: A review. Front. Phys. 19, 62501. https://doi.org/10.1007/ 
s11467-024-1427-2.

3. Luo, R., Popp, J., and Bocklitz, T. (2022). Deep Learning for Raman 
Spectroscopy: A Review. Analytica 3, 287–301. https://doi.org/10. 
3390/analytica3030020.

4. Zhang, D., Zhang, H., Zhao, Y., Chen, Y., Ke, C., Xu, T., and He, Y. (2022). 
A brief review of new data analysis methods of laser-induced breakdown 
spectroscopy: machine learning. Appl. Spectrosc. Rev. 57, 89–111. 
https://doi.org/10.1080/05704928.2020.1843175.

5. van de Sande, D.M.J., Merkofer, J.P., Amirrajab, S., Veta, M., van Sloun, 
R.J.G., Versluis, M.J., Jansen, J.F.A., van den Brink, J.S., and Breeuwer, 
M. (2023). A review of machine learning applications for the proton MR 
spectroscopy workflow. Magn. Reson. Med. 90, 1253–1270. https:// 
doi.org/10.1002/mrm.29793.

6. Carter, J.B., Huffaker, R., Singh, A., and Bean, E. (2023). HUM: A review 
of hydrochemical analysis using ultraviolet-visible absorption spectros­
copy and machine learning. Sci. Total Environ. 901, 165826. https:// 
doi.org/10.1016/j.scitotenv.2023.165826.

7. Valente, P.A., Mota, S.I., Teixeira, A., Ferreiro, E., Sarmento, H., Cipriano, 
I., Campos, J.R., Rama, L., and Oliveira, P.J. (2025). Fourier Transform 
Infrared (FTIR) Spectroscopy as a Tool to Characterize Exercise and 
Physical Activity: A Systematic Review. Sports Med. 55, 459–472. 
https://doi.org/10.1007/s40279-024-02139-5.

8. Srivastava, S., Wang, W., Zhou, W., Jin, M., and Vikesland, P.J. (2024). 
Machine Learning-Assisted Surface-Enhanced Raman Spectroscopy 
Detection for Environmental Applications: A Review. Environ. Sci. Tech­
nol. 58, 20830–20848. https://doi.org/10.1021/acs.est.4c06737.

9. Saeidfirozeh, H., Kubelik, P., Laitl, V., Krivkova, A., Vrabel, J., Rammel­
kamp, K., Schroder, S., Gornushkin, I.B., Kepes, E., Zabka, J., et al. 
(2024). Laser-induced breakdown spectroscopy in space applications: 
Review and prospects. TRAC-TRENDS Anal. Chem. 181, 117991. 
https://doi.org/10.1016/j.trac.2024.117991.

10. Khan, M.A., Asadi, H., Zhang, L., Qazani, M.R.C., Oladazimi, S., Loo, C. 
K., Lim, C.P., and Nahavandi, S. (2024). Application of artificial intelli­
gence in cognitive load analysis using functional near-infrared spectros­
copy: A systematic review. Expert Syst. Appl. 249, 123717. https://doi. 
org/10.1016/j.eswa.2024.123717.

11. Li, J., Lv, H., Liu, Y., Huang, J., Wang, Y., and Lin, W. (2025). Application 
of Machine Learning to Background Rejection in Very-high-energy 
Gamma-Ray Observation. Astrophys. J. Suppl. Ser. 276, 24. https:// 
doi.org/10.3847/1538-4365/ad9581.

12. Li, H., Wei, C., Zhang, C., and Tao, R. (2025). Retrieval of Multiple Flame 
Parameters Based on Physics-Based Neural Network and Emission 
Spectrum Measurement: Model Development and Experimental Valida­
tion. Acta Opt. Sin. 45, 0130001. https://doi.org/10.3788/AOS241456.

13. Balasubramanian, S.V., O’Shea, R.E., Saranathan, A.M., Begeman, C.C., 
Gurlin, D., Binding, C., Giardino, C., Tomlinson, M.C., Alikas, K., Kangro, 
K., et al. (2025). Mixture density networks for re-constructing historical 
ocean-color products over inland and coastal waters: demonstration 
and validation. Front. Remote Sens. 6. https://doi.org/10.3389/frsen. 
2025.1488565.

14. Barnett, T.P., and Preisendorfer, R. (1987). Origins and Levels of 
Monthly and Seasonal Forecast Skill for United-States Surface Air Tem­
peratures Determined by Canonical Correlation-Analysis. Mon. Weather 
Rev. 115, 1825–1850. https://doi.org/10.1175/1520-0493(1987)115<1825: 
OALOMA>2.0.CO;2.

15. Wold, S., Sjo¨ stro¨ m, M., and Eriksson, L. (2001). PLS-regression:: a basic 
tool of chemometrics. Chemom. Intell. Lab. Syst. 58, 109–130. https:// 
doi.org/10.1016/S0169-7439(01)00155-1.

16. Cortes, C., and Vapnik, V. (1995). Support-Vector Networks. Mach. 
Learn. 20, 273–297. https://doi.org/10.1007/BF00994018.

36 
iScience 28, 112759, July 18, 2025 

iScience

17. Fix, E., and Hodges, J.L., join’. (1989). Discriminatory Analysis - Nonpara­
metric Discrimination - Consistency Properties. Int. Stat. Rev. 57, 
238–247. https://doi.org/10.2307/1403797.

18. Shin, H.-C., Roth, H.R., Gao, M., Lu, L., Xu, Z., Nogues, I., Yao, J., Mol­
lura, D., and Summers, R.M. (2016). Deep Convolutional Neural 
Networks for Computer-Aided Detection: CNN Architectures, Dataset 
Characteristics and Transfer Learning. IEEE Trans. Med. Imag. 35, 
1285–1298. https://doi.org/10.1109/TMI.2016.2528162.

19. Mishra, P., Biancolillo, A., Roger, J.M., Marini, F., and Rutledge, D.N. 
(2020). New data preprocessing trends based on ensemble of multiple 
preprocessing techniques. TRAC-TRENDS Anal. Chem. 132, 116045. 
https://doi.org/10.1016/j.trac.2020.116045.

20. Renner, G., Nellessen, A., Schwiers, A., Wenzel, M., Schmidt, T.C., and 
Schram, J. (2019). Data preprocessing & evaluation used in the micro­
plastics identification process: A critical review & practical guide. 
TRAC-TRENDS Anal. Chem. 111, 229–238. https://doi.org/10.1016/j. 
trac.2018.12.004.

21. Lee, L.C., Liong, C.-Y., and Jemain, A.A. (2017). A contemporary review 
on Data Preprocessing (DP) practice strategy in ATR-FTIR spectrum. 
Chemometr. Intell. Lab. Syst. 163, 64–75. https://doi.org/10.1016/j.che­
molab.2017.02.008.

22. Rinnan, A˚ ., Berg, F.V.D., and Engelsen, S.B. (2009). Review of the most 
common pre-processing techniques for near-infrared spectra. TrAC 
Trends Anal. Chem. 28, 1201–1222. https://doi.org/10.1016/j.trac. 
2009.07.007.

23. Vincenzo Palleschi, V.P. (2022). Chemometrics and Numerical Methods 
in LIBS, 1st ed. (Wiley).

24. Brunnbauer, L., Gajarska, Z., Lohninger, H., and Limbeck, A. (2023). A 
critical review of recent trends in sample classification using Laser- 
Induced Breakdown Spectroscopy (LIBS). TrAC Trends Anal. Chem. 
159, 116859. https://doi.org/10.1016/j.trac.2022.116859.

25. Duponchel, L., Fabre, C., Bousquet, B., and Motto-Ros, V. (2023). Statis­
tical comparison of predictive models for quantitative analysis and clas­
sification in the framework of LIBS spectroscopy: A tutorial. Spectro­
chim. Acta Part B At. Spectrosc. 208, 106776. https://doi.org/10.1016/ 
j.sab.2023.106776.

26. Werner de Vargas, V., Schneider Aranda, J.A., Dos Santos Costa, R., and 
Jorge Luis Victo´ ria Barbosa; and Victo´ ria Barbosa, J.L. (2023). Imbal­
anced data preprocessing techniques for machine learning: a systematic 
mapping study. Knowl. Inf. Syst. 65, 31–57. https://doi.org/10.1007/ 
s10115-022-01772-8.

27. Cohen-Tannoudji, C., Diu, B., and Laloe, F. (1992). Quantum Mechanics 
(Wiley-VCH).

28. DEMTRO¨ DER, W. (1998). Laser Spectroscopy: Basic Concepts and 
Instrumentation, Second Enlarged Edition (Springer-Verlag).

29. Yan, C.S., Chen, Y.W., Yang, H.M., and Ahokas, E. (2023). Optical spec­
trum analyzers and typical applications in astronomy and remote 
sensing. Rev. Sci. Instrum. 94, 081501. https://doi.org/10.1063/5. 
0138963.

30. Whitaker, D.A., and Hayes, K. (2018). A simple algorithm for despiking 
Raman spectra. Chemometr. Intell. Lab. Syst. 179, 82–84. https://doi. 
org/10.1016/j.chemolab.2018.06.009.

31. Phillips, G.R., and Harris, J.M. (1990). Polynomial Filters for Data Sets with 
Outlying or Missing Observations - Application to Charge-Coupled- 
Device-Detected Raman-Spectra Contaminated by Cosmic-Rays. Anal. 
Chem. 62, 2351–2357. https://doi.org/10.1021/ac00220a017.

32. Mozharov, S., Nordon, A., Littlejohn, D., and Marquardt, B. (2012). Auto­
mated Cosmic Spike Filter Optimized for Process Raman Spectroscopy. 
Appl. Spectrosc. 66, 1326–1333. https://doi.org/10.1366/12-06660.

33. Schulze, H.G., and Turner, R.F.B. (2013). A Fast, Automated, Polynomial- 
Based Cosmic Ray Spike-Removal Method for the High-Throughput 
Processing of Raman Spectra. Appl. Spectrosc. 67, 457–462. https:// 
doi.org/10.1366/12-06839.
```

[EXTRACTION_LIMITATION: physical PDF page 036: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 037

```text
iScience
Review

34. Cappel, U.B., Bell, I.M., and Pickard, L.K. (2010). Removing Cosmic Ray 
Features from Raman Map Data by a Refined Nearest Neighbor Compar­
ison Method as a Precursor for Chemometric Analysis. Appl. Spectrosc. 
64, 195–200. https://doi.org/10.1366/000370210790619528.

35. Barton, S.J., and Hennelly, B.M. (2019). An Algorithm for the Removal of 
Cosmic Ray Artifacts in Spectral Data Sets. Appl. Spectrosc. 73, 
893–901. https://doi.org/10.1177/0003702819839098.

36. Ehrentreich, F., and Su¨ mmchen, L. (2001). Spike removal and denoising 
of Raman spectra by wavelet transform methods. Anal. Chem. 73, 4364– 
4373. https://doi.org/10.1021/ac0013756.

37. Tian, Y., and Burch, K.S. (2016). Automatic Spike-Removal Algorithm for 
Raman Spectra. Appl. Spectrosc. 70, 1861–1871. https://doi.org/10. 
1177/0003702816671065.

38. Maury, A., and Revilla, R.I. (2015). Autocorrelation Analysis Combined 
with a Wavelet Transform Method to Detect and Remove Cosmic Rays 
in a Single Raman Spectrum. Appl. Spectrosc. 69, 984–992. https:// 
doi.org/10.1366/14-07834.

39. Li, B., Calvet, A., Casamayou-Boucau, Y., and Ryder, A.G. (2016). Kernel 
principal component analysis residual diagnosis (KPCARD): An auto­
mated method for cosmic ray artifact removal in Raman spectra. Anal. 
Chim. Acta 913, 111–120. https://doi.org/10.1016/j.aca.2016.01.042.

40. Scho¨ lkopf, B., Smola, A., and Mu¨ ller, K.-R. (1998). Nonlinear Component 
Analysis as a Kernel Eigenvalue Problem. Neural Comput. 10, 1299– 
1319. https://doi.org/10.1162/089976698300017467.

41. Liu, Z., Zheng, R., Tian, Y., Wang, B., Guo, J., and Lu, Y. (2022). A new 
approach for baseline correction in laser induced breakdown spectros­
copy. J. Anal. At. Spectrom. 37, 1134–1140. https://doi.org/10.1039/ 
D1JA00464F.

42. Gan, F., Ruan, G., and Mo, J. (2006). Baseline correction by improved 
iterative polynomial fitting with automatic threshold. Chemometr. Intell. 
Lab. Syst. 82, 59–65. https://doi.org/10.1016/j.chemolab.2005.08.009.

43. Zhao, J., Lui, H., McLean, D.I., and Zeng, H. (2007). Automated autofluor­
escence background subtraction algorithm for biomedical Raman spec­
troscopy. Appl. Spectrosc. 61, 1225–1232. https://doi.org/10.1366/ 
000370207782597003.

44. Hu, H., Bai, J., Xia, G., Zhang, W., and Ma, Y. (2018). Improved Baseline 
Correction Method Based on Polynomial Fitting for Raman Spectros­
copy. Photonic Sens. 8, 332–340. https://doi.org/10.1007/s13320-018- 
0512-y.

45. Tian, C., Li, J., Weng, G., Zhu, J., and Zhao, J. (2024). Improved Num- 
Local Piecewise Polynomial Fitting Algorithm for Accurate Correction 
of Raman Spectroscopy Baselines. Spectrosc. Spectr. Anal. 44, 1073– 
1080. https://doi.org/10.3964/j.issn.1000-0593(2024)04-1073-08.

46. Ma, J., Zuo, M., Wu, B., and Wang, W. (2025). An Automated Baseline 
Correction Method for Raman Spectra Based on Piecewise Polynomial 
Fitting With Adaptive Window. J. Raman Spectrosc. 56, 337–344. 
https://doi.org/10.1002/jrs.6772.

47. Mohd Rosdi, N.A.N.B., Abdul Halim, N.I.H., Sashidharan, J.A., Abd Ha­
mid, N., Abdul Halim, A., Sino, H., and Lee, L.C. (2024). Land-use classi­
fication of Malaysian soils by ultra-high performance liquid chromatog­
raphy (UHPLC)-based untargeted data combined with chemometrics 
for forensic provenance. Microchem. J. 199, 110030. https://doi.org/ 
10.1016/j.microc.2024.110030.

48. Wang, X., Fan, X.g., Xu, Y.j., Wang, X., He, H., and Wang, X.f. (2015). A 
baseline correction algorithm for Raman spectroscopy by adaptive knots 
B-spline. Meas. Sci. Technol. 26, 115503. https://doi.org/10.1088/0957- 
0233/26/11/115503.

49. Wang, X., Kang, Z.-M., Liu, L., and Fan, X.-G. (2020). Baseline correction 
algorithm for Raman spectra based on median filtering and un-uniform 
B-spline. ACTA Phys. Sin. 69, 200701. https://doi.org/10.7498/aps.69. 
20200552.

ll
OPEN ACCESS

50. Eilers, P.H.C., and Marx, B.D. (1996). Flexible smoothing with B-splines 
and penalties. Stat. Sci. 11, 89–121. https://doi.org/10.1214/ss/ 
1038425655.

51. Song, Y., Peng, W., Li, Z., Yu, B., Zhou, S., and Li, J. (2024). EC-QCL 
sensing system-incorporated adaptive baseline correction algorithm 
for simultaneous detection of multiple gas components. Microchem. J. 
201, 110605. https://doi.org/10.1016/j.microc.2024.110605.

52. Liu, X., Zhang, Z., Liang, Y., Sousa, P.F.M., Yun, Y., and Yu, L. (2014). 
Baseline correction of high resolution spectral profile data based on 
exponential smoothing. Chemometr. Intell. Lab. Syst. 139, 97–108. 
https://doi.org/10.1016/j.chemolab.2014.09.018.

53. Chen, H., Xu, W., and Broderick, N.G.R. (2019). An Adaptive and Fully 
Automated Baseline Correction Method for Raman Spectroscopy Based 
on Morphological Operations and Mollification. Appl. Spectrosc. 73, 
284–293. https://doi.org/10.1177/0003702818811688.

54. Perez-Pueyo, R., Soneira, M.J., and Ruiz-Moreno, S. (2010). 
Morphology-Based Automated Baseline Removal for Raman Spectra 
of Artistic Pigments. Appl. Spectrosc. 64, 595–600. https://doi.org/10. 
1366/000370210791414281.

55. Liu, H., Zhang, Z., Liu, S., Yan, L., Liu, T., and Zhang, T. (2015). Joint 
Baseline-Correction and Denoising for Raman Spectra. Appl. Spectrosc. 
69, 1013–1022. https://doi.org/10.1366/14-07760.

56. Koch, M., Suhr, C., Roth, B., and Meinhardt-Wollweber, M. (2017). Itera­
tive morphological and mollifier-based baseline correction for Raman 
spectra. J. Raman Spectrosc. 48, 336–342. https://doi.org/10.1002/ 
jrs.5010.

57. Chen, Y., and Dai, L. (2018). An Automated Baseline Correction Method 
Based on Iterative Morphological Operations. Appl. Spectrosc. 72, 
731–739. https://doi.org/10.1177/0003702817752371.

58. Li, Z., Zhan, D.-J., Wang, J.-J., Huang, J., Xu, Q.-S., Zhang, Z.-M., 
Zheng, Y.-B., Liang, Y.-Z., and Wang, H. (2013). Morphological weighted 
penalized least squares for background correction. Analyst 138, 4483– 
4492. https://doi.org/10.1039/c3an00743j.

59. Palacky´, J., Mojze�s, P., and Bok, J. (2011). SVD-based method for inten­
sity normalization, background correction and solvent subtraction in 
Raman spectroscopy exploiting the properties of water stretching vibra­
tions: SVD based method for preprocessing Raman spectra. J. Raman 
Spectrosc. 42, 1528–1539. https://doi.org/10.1002/jrs.2896.

60. Wu, X., Wang, Y., Wu, B., and Sun, J. (2024). Classification of Fritillaria 
using a portable near-infrared spectrometer and fuzzy generalized singu­
lar value decomposition. Ind. Crops Prod. 218, 119032. https://doi.org/ 
10.1016/j.indcrop.2024.119032.

61. Takatsuka, M., Goto, S., Kobayashi, K., Otsuka, Y., and Shimada, Y. 
(2022). Evaluation of pure antioxidative capacity of antioxidants: ESR 
spectroscopy of stable radicals by DPPH and ABTS assays with singular 
value decomposition. Food Biosci. 48, 101714. https://doi.org/10.1016/j. 
fbio.2022.101714.

62. Geng, J., Lv, J., Pei, J., Liao, C., Tan, Q., Wang, T., Fang, H., and Wang, L. 
(2024). Prediction of soil organic carbon in black soil based on a synergis­
tic scheme from hyperspectral data: Combining fractional-order deriva­
tives and three-dimensional spectral indices. Comput. Electron. Agric. 
220, 108905. https://doi.org/10.1016/j.compag.2024.108905.

63. Yan, C. (2013). Image reconstruction algorithms of computed tomogra­
phy. Chin. Opt. 6, 617–632.

64. Xi, Y., Li, Y., Duan, Z., and Lu, Y. (2018). A Novel Pre-Processing Algo­
rithm Based on the Wavelet Transform for Raman Spectrum. Appl. Spec­
trosc. 72, 1752–1763. https://doi.org/10.1177/0003702818789695.

65. Mallat, S.g. (1989). A Theory for Multiresolution Signal Decomposition - 
the Wavelet Representation. IEEE Trans. Pattern Anal. Mach. Intell. 11, 
674–693. https://doi.org/10.1109/34.192463.

66. Shao, L., and Griffiths, P.R. (2007). Automatic baseline correction by 
wavelet transform for quantitative open-path Fourier transform infrared 

iScience 28, 112759, July 18, 2025 
37 
```

[EXTRACTION_LIMITATION: physical PDF page 037: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 038

```text
Review
ll
OPEN ACCESS

spectroscopy. Environ. Sci. Technol. 41, 7054–7059. https://doi.org/10. 
1021/es062188d.

67. Xiong, W., Jiang, Y., Huang, X., and Cao, L. (2024). Baseline offset 
correction technique for terahertz signals based on improved wavelet 
multiresolution analysis. Phys. Scr. 99, 105569. https://doi.org/10. 
1088/1402-4896/ad7bf4.

68. Hu, Y., Jiang, T., Shen, A., Li, W., Wang, X., and Hu, J. (2007). A back­
ground elimination method based on wavelet transform for Raman 
spectra. Chemometr. Intell. Lab. Syst. 85, 94–101. https://doi.org/10. 
1016/j.chemolab.2006.05.004.

69. Jiang, X., Li, F., Wang, Q., Luo, J., Hao, J., and Xu, M. (2021). Baseline 
correction method based on improved adaptive iteratively reweighted 
penalized least squares for the x-ray fluorescence spectrum. Appl. 
Opt. 60, 5707–5715. https://doi.org/10.1364/AO.425473.

70. Cobas, J.C., Bernstein, M.A., Martı´n-Pastor, M., and Tahoces, P.G. 
(2006). A new general-purpose fully automatic baseline-correction pro­
cedure for 1D and 2D NMR data. J. Magn. Reson. 183, 145–151. 
https://doi.org/10.1016/j.jmr.2006.07.013.

71. Zhang, Z.-M., Chen, S., Liang, Y.-Z., Liu, Z.-X., Zhang, Q.-M., Ding, L.-X., 
Ye, F., and Zhou, H. (2010). An intelligent background-correction algo­
rithm for highly fluorescent samples in Raman spectroscopy. J. Raman 
Spectrosc. 41, 659–669. https://doi.org/10.1002/jrs.2500.

72. Zhang, Z.-M., Chen, S., and Liang, Y.-Z. (2010). Baseline correction using 
adaptive iteratively reweighted penalized least squares. Analyst 135, 
1138–1146. https://doi.org/10.1039/b922045c.

73. Ma, S., Xu, S., Chen, Y., Dou, Z., Xia, Y., Ding, W., Dong, J., and Hu, Y. 
(2024). A LIBS spectrum baseline correction method based on the non- 
parametric prior penalized least squares algorithm. Anal. Methods 16, 
4360–4372. https://doi.org/10.1039/D4AY00679H.

74. Per Christian Hansen (2010). Discrete Inverse Problems : Insight and Al­
gorithms (Fundamentals of Algorithms) (SIAM-Society for Industrial and 
Applied Mathematics).

75. Calvetti, D., Morigi, S., Reichel, L., and Sgallari, F. (2000). Tikhonov reg­
ularization and the L-curve for large discrete ill-posed problems. 
J. Comput. Appl. Math. 123, 423–446. https://doi.org/10.1016/S0377- 
0427(00)00414-3.

76. Hansen, P.C., and O’Leary, D.P. (1993). The Use of the L-Curve in the 
Regularization of Discrete Ill-Posed Problems. SIAM J. Sci. Comput. 
14, 1487–1503. https://doi.org/10.1137/0914086.

77. Eilers, P.H.C. (2003). A perfect smoother. Anal. Chem. 75, 3631–3636. 
https://doi.org/10.1021/ac034173t.

78. Ye, J., Tian, Z., Wei, H., and Li, Y. (2020). Baseline correction method 
based on improved asymmetrically reweighted penalized least squares 
for the Raman spectrum. Appl. Opt. 59, 10933–10943. https://doi.org/ 
10.1364/AO.404863.

79. He, S., Zhang, W., Liu, L., Huang, Y., He, J., Xie, W., Wu, P., and Du, C. 
(2014). Baseline correction for Raman spectra using an improved asym­
metric least squares method. Anal. Methods 6, 4402–4407. https://doi. 
org/10.1039/c4ay00068d.

80. Yang, G., Dai, J., Liu, X., Chen, M., and Wu, X. (2020). Multiple Con­
strained Reweighted Penalized Least Squares for Spectral Baseline 
Correction. Appl. Spectrosc. 74, 1443–1451. https://doi.org/10.1177/ 
0003702819885002.

81. Baek, S.-J., Park, A., Ahn, Y.-J., and Choo, J. (2015). Baseline correction 
using asymmetrically reweighted penalized least squares smoothing. An­
alyst 140, 250–257. https://doi.org/10.1039/c4an01061b.

82. Li, X., Tang, X., Wang, B., Lu, Y., and Chen, H. (2023). An adaptive 
extended Gaussian peak derivative reweighted penalised least squares 
method for baseline correction. Anal. Methods 15, 6048–6060. https:// 
doi.org/10.1039/d3ay01389h.

83. Guo, Y., Jin, W., Wang, W., He, Y., and Qiu, S. (2023). Baseline correction 
for Raman spectra using a spectral estimation-based asymmetrically re­

38 
iScience 28, 112759, July 18, 2025 

iScience

weighted penalized least squares method. Appl. Opt. 62, 4766–4776. 
https://doi.org/10.1364/AO.489478.

84. Li, H., Dai, J., Pan, T., Chang, C., and So, H.C. (2020). Sparse Bayesian 
learning approach for baseline correction. Chemometr. Intell. Lab. Syst. 
204, 104088. https://doi.org/10.1016/j.chemolab.2020.104088.

85. Wang, Q., Yan, X.-L., Chen, X.-C., Shuai, P., Wang, M., and Zhang, Y.-H. 
(2022). Spectral baseline estimation using penalized least squares with 
weights derived from the Bayesian method. Nucl. Sci. Tech. 33, 148. 
https://doi.org/10.1007/s41365-022-01132-9.

86. Han, Q., Xie, Q., Peng, S., and Guo, B. (2017). Simultaneous spectrum 
fitting and baseline correction using sparse representation. Analyst 
142, 2460–2468. https://doi.org/10.1039/c6an02341j.

87. Liu, Y., Zhou, X., and Yu, Y. (2015). A concise iterative method using the 
Bezier technique for baseline construction. Analyst 140, 7984–7996. 
https://doi.org/10.1039/c5an01184a.

88. Hu, Y., Cao, Z., Fu, H., and Dai, J. (2025). Spectral Baseline Correction 
Method Based on Down-Sampling. Spectrosc. Spectr. Anal. 45, 
351–357. https://doi.org/10.3964/j.issn.1000-0593(2025)02-0351-07.

89. Li, H., Chen, S., Dai, J., Zou, X., Chen, T., Pan, T., and Holmes, M. (2022). 
Fast Burst-Sparsity Learning-Based Baseline Correction (FBSL-BC) 
Algorithm for Signals of Analytical Instruments. Anal. Chem. 94, 5113– 
5121. https://doi.org/10.1021/acs.analchem.1c05443.

90. Sun, B., Zhai, J., Wang, Z., Wu, T., Yang, S., Xie, Y., Li, Y., and Liang, P. 
(2024). Sparse decomposition enables adaptive and accurate Raman 
spectral denoising. Talanta (Oxf.) 266, 125120. https://doi.org/10.1016/ 
j.talanta.2023.125120.

91. Ning, X., Selesnick, I.W., and Duval, L. (2014). Chromatogram baseline 
estimation and denoising using sparsity (BEADS). Chemometr. Intell. 
Lab. Syst. 139, 156–167. https://doi.org/10.1016/j.chemolab.2014. 
09.014.

92. Ke, K., Lu, Y., and Yi, C. (2018). Improvement of Convex Optimization 
Baseline Correction in Laser-Induced Breakdown Spectral Quantitative 
Analysis. Spectrosc. Spectr. Anal. 38, 2256–2261. https://doi.org/10. 
3964/j.issn.1000-0593(2018)07-2256-06.

93. He, Z., Zhang, Y., Wang, H., and Pan, P. (2023). Baseline correction 
method of acceleration time history based on residual displacement 
and convex optimization. Soil Dynam. Earthq. Eng. 165, 107676. 
https://doi.org/10.1016/j.soildyn.2022.107676.

94. Yi, C., Lv, Y., Xiao, H., Ke, K., and Yu, X. (2017). A novel baseline correc­
tion method using convex optimization framework in laser-induced 
breakdown spectroscopy quantitative analysis. Spectrochim. Acta Part 
B At. Spectrosc. 138, 72–80. https://doi.org/10.1016/j.sab.2017.10.014.

95. Koch, A., and Weber, J.-V. (1998). Baseline Correction of Spectra in Fourier 
Transform Infrared: Interactive Drawing with Bezier Curves. Appl. Spec­
trosc. 52, 970–973. https://doi.org/10.1366/0003702981944607.

96. Zeng, X., Zhang, H., Xi, X., Li, B., and Zhou, J. (2021). Numerically 
Denoising Thermally Tunable and Thickness-Dependent Terahertz Sig­
nals in ErFeO3 Based on Be´ zier Curves and B-Splines. Ann. Phys. 533, 
2000464. https://doi.org/10.1002/andp.202000464.

97. Guo, S., Bocklitz, T., and Popp, J. (2016). Optimization of Raman-spec­
trum baseline correction in biological application. Analyst 141, 2396– 
2404. https://doi.org/10.1039/c6an00041j.

98. Brunel, B., Alsamad, F., and Piot, O. (2021). Toward automated machine 
learning in vibrational spectroscopy: Use and settings of genetic algo­
rithms for pre-processing and regression optimization. Chemometr. In­
tell. Lab. Syst. 219, 104444. https://doi.org/10.1016/j.chemolab.2021. 
104444.

99. He, S., Fang, S., Liu, X., Zhang, W., Xie, W., Zhang, H., Wei, D., Fu, W., 
and Pei, D. (2016). Investigation of a genetic algorithm based cubic spline 
smoothing for baseline correction of Raman spectra. Chemometr. Intell. 
Lab. Syst. 152, 1–9. https://doi.org/10.1016/j.chemolab.2016.01.005.

100. Gorski, L., Jakubowska, M., Bas, B., and Kubiak, W.W. (2012). Applica­
tion of genetic algorithm for baseline optimization in standard addition 
```

[EXTRACTION_LIMITATION: physical PDF page 038: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 039

```text
iScience
Review

voltammetry. J. Electroanal. Chem. 684, 38–46. https://doi.org/10.1016/ 
j.jelechem.2012.08.014.

101. Jarvis, R.M., and Goodacre, R. (2005). Genetic algorithm optimization for 
pre-processing and variable selection of spectroscopic data. Bioinfor­
matics 21, 860–868. https://doi.org/10.1093/bioinformatics/bti102.

102. Lin, Y., Fan, R., Wu, Y., Zhan, C., Qing, R., Li, K., and Kang, Z. (2025). 
Combining hyperspectral imaging technology and visible-near infrared 
spectroscopy with a data fusion strategy for the detection of soluble 
solids content in apples. J. Food Compost. Anal. 137, 106996. https:// 
doi.org/10.1016/j.jfca.2024.106996.

103. He, P., Dumont, E., Go¨ ksel, Y., Slipets, R., Schmiegelow, K., Chen, Q., 
Zor, K., and Boisen, A. (2024). SERS mapping combined with chemomet­
rics, for accurate quantification of methotrexate from patient samples. 
Spectrochim. Acta Mol. Biomol. Spectrosc. 305, 123536. https://doi. 
org/10.1016/j.saa.2023.123536.

104. Lecun, Y., Bottou, L., Bengio, Y., and Haffner, P. (1998). Gradient-based 
learning applied to document recognition. Proc. IEEE 86, 2278–2324. 
https://doi.org/10.1109/5.726791.

105. Kiranyaz, S., Avci, O., Abdeljaber, O., Ince, T., Gabbouj, M., and Inman, 
D.J. (2021). 1D convolutional neural networks and applications: A survey. 
Mech. Syst. Signal Process. 151, 107398. https://doi.org/10.1016/j. 
ymssp.2020.107398.

106. Shang, H., Wu, Q., Wu, J., Zhou, S., Wang, Z., Wang, H., and Yin, J. 
(2024). Study on breast cancerization and isolated diagnosis in situ by 
HOF-ATR-MIR spectroscopy with deep learning. Spectrochim. Acta 
Mol. Biomol. Spectrosc. 319, 124546. https://doi.org/10.1016/j.saa. 
2024.124546.

107. He, X., Zhao, Y., and Li, F. (2023). A new technique for baseline calibra­
tion of soil X-ray fluorescence spectra based on enhanced generative ad­
versarial networks combined with transfer learning. J. Anal. Spectrom. 
38, 2486–2498. https://doi.org/10.1039/D3JA00235G.

108. Siddique, T., and Mahmud, M.S. (2024). A Surrogate Tiny Machine 
Learning Model of Variational Autoencoder For Real-Time Baseline 
Correction of Magnetometer Data. In 2024 International Conference on 
Computing, Networking and Communications (ICNC), pp. 579–583. 
https://doi.org/10.1109/ICNC59896.2024.10556237.

109. Jiao, Q., Cai, B., Liu, M., Dong, L., Hei, M., Kong, L., and Zhao, Y. (2024). 
A three-stage deep learning-based training frame for spectra baseline 
correction. Anal. Methods 16, 1496–1507. https://doi.org/10.1039/ 
d3ay02062b.

110. Dong, S., Li, Z., Hu, F., Yu, Z., and Chen, X. (2023). TraceNet: An Effective 
Deep-Learning-Based Method for Baseline Correction of Near-Field Ac­
celeration Records. Seismol Res. Lett. 94, 1656–1669. https://doi.org/ 
10.1785/0220220272.

111. Chen, T., Son, Y., Park, A., and Baek, S.-J. (2022). Baseline correction 
using a deep-learning model combining ResNet and UNet. Analyst 
147, 4285–4292. https://doi.org/10.1039/D2AN00868H.

112. Kazemzadeh, M., Martinez-Calderon, M., Xu, W., Chamley, L.W., Hisey, 
C.L., and Broderick, N.G.R. (2022). Cascaded Deep Convolutional Neural 
Networks as Improved Methods of Preprocessing Raman Spectroscopy 
Data. Anal. Chem. 94, 12907–12918. https://doi.org/10.1021/acs.anal­
chem.2c03082.

113. Helland, I., Naes, T., and Isaksson, T. (1995). Related Versions of the Mul­
tiplicative Scatter Correction Method for Preprocessing Spectroscopic 
Data. Chemom. Intell. Lab. Syst. 29, 233–241. https://doi.org/10.1016/ 
0169-7439(95)00031-1.

114. Chen, Y.-C., and Thennadil, S.N. (2012). Insights into information con­
tained in multiplicative scatter correction parameters and the potential 
for estimating particle size from these parameters. Anal. Chim. Acta 
746, 37–46. https://doi.org/10.1016/j.aca.2012.08.006.

115. Cauduro, V.H., Alessio, K.O., Gomes, A.O., Flores, E.M.M., Muller, E.I., 
and Duarte, F.A. (2024). A simple, fast and green method for API gravity, 

ll
OPEN ACCESS

density, sulfur and nitrogen determination in crude oil by ATR-FTIR. Mi­
crochem. J. 200, 110348. https://doi.org/10.1016/j.microc.2024.110348.

116. Bai, S., Xiao, K., Liu, Q., Mariga, A.M., Yang, W., Fang, Y., Hu, Q., Gao, 
H., Chen, H., and Pei, F. (2024). Prediction of moisture content of Agar­
icus bisporus slices as affected by vacuum freeze drying using hyper­
spectral imaging. Food Control 159, 110290. https://doi.org/10.1016/j. 
foodcont.2024.110290.

117. Afseth, N.K., and Kohler, A. (2012). Extended multiplicative signal correc­
tion in vibrational spectroscopy, a tutorial. Chemometr. Intell. Lab. Syst. 
117, 92–99. https://doi.org/10.1016/j.chemolab.2012.03.004.

118. Martens, H., and Stark, E. (1991). Extended Multiplicative Signal Correc­
tion and Spectral Interference Subtraction - New Preprocessing Methods 
for Near-Infrared Spectroscopy. J. Pharm. Biomed. Anal. 9, 625–635. 
https://doi.org/10.1016/0731-7085(91)80188-F.

119. Jochemsen, A., Alfredsen, G., Martens, H., and Burud, I. (2024). Exploring 
the use of extended multiplicative scattering correction for near infrared 
spectra of wood with fungal decay. Chemometr. Intell. Lab. Syst. 252, 
105187. https://doi.org/10.1016/j.chemolab.2024.105187.

120. Prada, P., Brunel, B., Moulin, D., Rouillon, L., Netter, P., Loeuille, D., Sli­
mano, F., Bouche, O., Peyrin-Biroulet, L., Jouzeau, J.-Y., and Piot, O. 
(2023). Identification of circulating biomarkers of Crohn’s disease and 
spondyloarthritis using Fourier transform infrared spectroscopy. 
J. Biophoton. 16, e202200200. https://doi.org/10.1002/jbio.202200200.

121. Goncalves, M., Paiva, N.T., Ferra, J.M., Martins, J., Magalhaes, F., and 
Carvalho, L. (2021). Effect of temperature and age on near infrared 
spectra of amino resins. J. Near Infrared Spectrosc. 29, 84–91. https:// 
doi.org/10.1177/0967033520982365.

122. Yadav, S., Tomar, M., Singhal, T., Joshi, N., Bhargavi, H.A., Aavula, N., 
Langyan, S., Joshi, T., Satyavathi, C.T., Rana, J.C., et al. (2025). Near- 
infrared reflectance spectroscopy (NIRS): An innovative, rapid, econom­
ical, easy and non-destructive whole grain analysis method for nutritional 
profiling of pearl millet genotypes. J. Food Compost. Anal. 142, 107373. 
https://doi.org/10.1016/j.jfca.2025.107373.

123. Liu, X., Huang, J., Li, W., Chen, R., Cao, L., Pan, T., and Liu, F. (2025). Fast 
quality assessment and origin identification of Gentianae Macrophyllae 
Radix using fourier transform infrared photoacoustic spectroscopy 
coupled with chemometrics. J. Pharm. Biomed. Anal. 259, 116774. 
https://doi.org/10.1016/j.jpba.2025.116774.

124. Barnes, R.J., Dhanoa, M.S., and Lister, S.J. (1989). Standard Normal 
Variate Transformation and De-Trending of Near-Infrared Diffuse Reflec­
tance Spectra. Appl. Spectrosc. 43, 772–777. https://doi.org/10.1366/ 
0003702894202201.

125. Ping, J., Hao, N., Guo, X., Miao, P., Guan, Z., Chen, H., Liu, C., Bai, G., 
and Li, W. (2025). Rapid and accurate identification of Panax ginseng or­
igins based on data fusion of near-infrared and laser-induced breakdown 
spectroscopy. Food Res. Int. 204, 115925. https://doi.org/10.1016/j.foo­
dres.2025.115925.

126. Li, B., Ma, T., Inagaki, T., and Tsuchikawa, S. (2025). Enhanced detection 
of early bruises in apples using near-infrared hyperspectral imaging with 
geometrical influence correction for universal size adaptation. Posthar­
vest Biol. Technol. 219, 113282. https://doi.org/10.1016/j.postharvbio. 
2024.113282.

127. Giannini, V., Panic, J., Regge, D., Balestra, G., and Rosati, S. (2023). 
Could normalization improve robustness of abdominal MRI radiomic fea­
tures? Biomed. Phys. Eng. Express 9, 055002. https://doi.org/10.1088/ 
2057-1976/ace4ce.

128. Agelet, L.E., and Hurburgh, C.R., Jr. (2010). A Tutorial on Near Infrared 
Spectroscopy and Its Calibration. Crit. Rev. Anal. Chem. 40, 246–260. 
https://doi.org/10.1080/10408347.2010.515468.

129. Lamptey, F.P., Amuah, C.L.Y., Boadu, V.G., Abano, E.E., and Teye, E. 
(2024). Smart classification of organic and inorganic pineapple juice us­
ing dual NIR spectrometers combined with chemometric techniques. 
Appl. Food Res. 4, 100471. https://doi.org/10.1016/j.afres.2024.100471.

iScience 28, 112759, July 18, 2025 
39 
```

## PDF Page 040

```text
Review
ll
OPEN ACCESS

130. Boadu, V.G., Teye, E., Lamptey, F.P., Amuah, C.L.Y., and Sam-Amoah, 
L.K. (2024). Novel authentication of African geographical coffee types 
(bean, roasted, powdered) by handheld NIR spectroscopic method. Heli­
yon 10, e35512. https://doi.org/10.1016/j.heliyon.2024.e35512.

131. Alwaili, M.A., Alminderej, F.M., Alsehli, B.R., Rudayni, H.A., Allam, A.A., 
Saleh, S.M., and Mohamed, M.A. (2025). State-of-the-art mean centering 
of ratio spectra and HPLC methodologies for comprehensive analysis of 
some dry eyes drugs: investigation of white and green practices. Green 
Chem. Lett. Rev. 18, 2473487. https://doi.org/10.1080/17518253.2025. 
2473487.

132. Sjo¨ blom, J., Svensson, O., Josefson, M., Kullberg, H., and Wold, S. 
(1998). An evaluation of orthogonal signal correction applied to calibra­
tion transfer of near infrared spectra. Chemom. Intell. Lab. Syst. 44, 
229–244. https://doi.org/10.1016/S0169-7439(98)00112-9.

133. Wold, S., Antti, H., Lindgren, F., and O¨ hman, J. (1998). Orthogonal signal 
correction of near-infrared spectra. Chemometr. Intell. Lab. Syst. 44, 
175–185. https://doi.org/10.1016/S0169-7439(98)00109-9.

134. Xie, L., Hong, M., and Yu, Z. (2022). A Wavelength Selection Method 
Combining Direct Orthogonal Signal Correction and Monte Carlo. Spec­
trosc. Spectr. Anal. 42, 440–445. https://doi.org/10.3964/j.issn.1000- 
0593(2022)02-0440-06.

135. Fearn, T. (2000). On orthogonal signal correction. Chemometr. Intell. Lab. 
Syst. 50, 47–52. https://doi.org/10.1016/S0169-7439(99)00045-3.

136. Andersson, C.A. (1999). Direct orthogonalization. Chemometr. Intell. Lab. 
Syst. 47, 51–63. https://doi.org/10.1016/S0169-7439(98)00158-0.

137. Westerhuis, J.A., de Jong, S., and Smilde, A.K. (2001). Direct orthogonal 
signal correction. Chemometr. Intell. Lab. Syst. 56, 13–25. https://doi. 
org/10.1016/S0169-7439(01)00102-2.

138. Lomarat, P., Phechkrajang, C., Sunghad, P., and Anantachoke, N. (2024). 
Raman spectroscopy coupled with the PLSR model: A rapid method for 
analyzing gamma-oryzanol content in rice bran oil. Food Chem. X 24, 
101923. https://doi.org/10.1016/j.fochx.2024.101923.

139. Pavurala, N., Madhavarao, C.N., Lee, J., Das, J., Ashraf, M., and O’Con­
nor, T. (2025). Cell Culture Media and Raman Spectra Preprocessing Pro­
cedures Impact Glucose Chemometrics. J. Chemom. 39, e70005. 
https://doi.org/10.1002/cem.70005.

140. Wang, D., Tan, Y., Li, C., Xin, J., Wang, Y., Hou, H., Gao, L., Zhong, C., 
Pan, J., and Li, Z. (2025). Recognizing and reducing effects of mois­
ture-salt coexistence on soil organic matter spectral prediction:From lab­
oratory to satellite. Soil Tillage Res. 248, 106397. https://doi.org/10. 
1016/j.still.2024.106397.

141. Ding, S., Zhang, X., Shang, K., Xiao, Q., Wang, W., and UR Rehman, A. 
(2024). Removal of environmental influences for estimating soil texture 
fractions based on ZY1 satellite hyperspectral images. Catena (Crem­
ling.) 236, 107713. https://doi.org/10.1016/j.catena.2023.107713.

142. Yan, C., Cheng, Z., Luo, S., Huang, C., Han, S., Han, X., Du, Y., and Ying, 
C. (2022). Analysis of handmade paper by Raman spectroscopy com­
bined with machine learning. J. Raman Spectrosc. 53, 260–271. 
https://doi.org/10.1002/jrs.6280.

143. David, M., and Magdas, D.A. (2024). Authentication of honey origin and 
harvesting year based on Raman spectroscopy and chemometrics. Ta­
lanta Open 10, 100342. https://doi.org/10.1016/j.talo.2024.100342.

144. Cai, Z.-Q., Feng, W.-W., Wang, H.-Q., Lang, X.-H., Yang, J.-L., Wu, X., 
and Wang, Q. (2023). Identification method of microplastics based on 
Raman - Infrared spectroscopy fusion. In OPTICAL DESIGN AND 
TESTING XII Proceedings of SPIE, Y. Wang, T.E. Kidger, and R. Wu, 
eds. (Spie-Int Soc Optical Engineering), pp. 1231510. https://doi.org/ 
10.1117/12.2638579.

145. Loahavilai, P., Datta, S., Prasertsuk, K., Jintamethasawat, R., Rattana­
wan, P., Chia, J.Y., Kingkan, C., Thanapirom, C., and Limpanuparb, T. 
(2022). Chemometric Analysis of a Ternary Mixture of Caffeine, Quinic 
Acid, and Nicotinic Acid by Terahertz Spectroscopy. ACS Omega 7, 
35783–35791. https://doi.org/10.1021/acsomega.2c03808.

40 
iScience 28, 112759, July 18, 2025 

iScience

146. Aathilakshmi, S., Balasubramaniam, S., Sivakumar, T.A., and Chetana, V. 
L. (2025). Min-Max Filtering and Exponential Fossa Optimization 
Algorithm-Based Parallel Convolutional Neural Network for Heart Dis­
ease Detection. Int. J. Intell. Syst. 2025, 1409684. https://doi.org/10. 
1155/int/1409684.

147. Ponugoti, S., and Rajagopalan, S. (2025). MNAFH-Net: Maxout neuron 
attention forward harmonic network for human stress level detection. 
Biomed. Signal Process Control 103, 107442. https://doi.org/10.1016/j. 
bspc.2024.107442.

148. Fei, N., Gao, Y., Lu, Z., and Xiang, T. (2021). Z-Score Normalization, Hub­
ness, and Few-Shot Learning. In 2021 IEEE/CVF INTERNATIONAL 
CONFERENCE 
ON 
COMPUTER 
VISION 
(ICCV 
2021) 
(IEEE), 
pp. 142–151. https://doi.org/10.1109/ICCV48922.2021.00021.

149. Jiang, J., Tan, X., Zhang, L., Zhu, Q., Li, H., and Qiu, B. (2023). Hybrid 
N-way Partial Least Squares and Random Forest Model for Brick Tea 
Identification Based on Excitation–emission Matrix Fluorescence Spec­
troscopy. Food Bioproc. Tech. 16, 1335–1342. https://doi.org/10.1007/ 
s11947-023-03006-3.

150. Li, R., Cao, G., Pu, Y., Qiu, B., Wang, X., Yan, J., and Wang, K. (2024). 
TDSC-Net: A Two-Dimensional Stellar Spectra Classification Model 
Based on Attention Mechanism and Feature Fusion. Spectrosc. Spectr. 
Anal. 44, 1968–1973. https://doi.org/10.3964/j.issn.1000-0593(2024)07- 
1968-06.

151. Duenweg, S.R., Bobholz, S.A., Lowman, A.K., Winiarz, A., Nath, B., Bar­
rett, M.J., Kyereme, F., Vincent-Sheldon, S., and Laviolette, P. (2025). 
Comparison of intensity normalization methods in prostate, brain, and 
breast cancer multi-parametric magnetic resonance imaging. Front. On­
col. 15, 1433444. https://doi.org/10.3389/fonc.2025.1433444.

152. Bi, Y., Yuan, K., Xiao, W., Wu, J., Shi, C., Xia, J., Chu, G., Zhang, G., and 
Zhou, G. (2016). A local pre-processing method for near-infrared spectra, 
combined with spectral segmentation and standard normal variate trans­
formation. Anal. Chim. Acta 909, 30–40. https://doi.org/10.1016/j.aca. 
2016.01.010.

153. Ardakani, A.A., Gharbali, A., and Mohammadi, A. (2015). Classification of 
Breast Tumors Using Sonographic Texture Analysis. J. Ultrasound Med. 
34, 225–231. https://doi.org/10.7863/ultra.34.2.225.

154. Yang, N.-C., and Sung, K.-L. (2023). Non-Intrusive Load Classification 
and Recognition Using Soft-Voting Ensemble Learning Algorithm With 
Decision Tree, K-Nearest Neighbor Algorithm and Multilayer Perceptron. 
IEEE Access 11, 94506–94520. https://doi.org/10.1109/ACCESS.2023. 
3311641.

155. Nayak, D.R., Dash, R., and Majhi, B. (2016). Brain MR image classifica­
tion using two-dimensional discrete wavelet transform and AdaBoost 
with random forests. Neurocomputing 177, 188–197. https://doi.org/ 
10.1016/j.neucom.2015.11.034.

156. Guo, Z., Zhang, B., and Zeng, Y. (2024). Study on Sugar Content Detec­
tion of Kiwifruit Using Near-Infrared Spectroscopy Combined With 
Stacking Ensemble Learning. Spectrosc. Spectr. Anal. 44, 2932–2940. 
https://doi.org/10.3964/j.issn.1000-0593(2024)10-2932-09.

157. Luo, Y., Liu, Y., Wei, Q., and Strli�c, M. (2024). NIR spectroscopy in 
conjunction with multivariate analysis for non-destructive characteriza­
tion of Xuan paper. Herit. Sci. 12, 175. https://doi.org/10.1186/s40494- 
024-01287-1.

158. Jakkan, D.A., Ghare, P., and Sakode, C. (2023). Multi-parameter Soil 
Property Prediction Incorporating Mid-infrared Spectroscopy and 
Dropout Sequential Artificial Neural Network. Water Air Soil Pollut. 234, 
694. https://doi.org/10.1007/s11270-023-06726-6.

159. Dai, B., Peng, Y., Zhang, M., Yang, M., Wu, Y., and Guo, X. (2022). Insight 
into the effects of biological treatment on the binding properties of cop­
per onto dissolved organic matter derived from coking wastewater. Eco­
toxicol. Environ. Saf. 238, 113567.

160. Zhang, T., Liu, Z., Ma, Q., Hu, D., Dai, Y., Zhang, X., and Zhou, Z. (2024). 
Identification 
of 
Dendrobium 
Using 
Laser-Induced 
Breakdown 
```

[EXTRACTION_LIMITATION: physical PDF page 040: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 040: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 041

```text
iScience
Review

Spectroscopy in Combination with a Multivariate Algorithm Model. 
Foods 13, 1676. https://doi.org/10.3390/foods13111676.

161. Capela, D., Lopes, T., Dias, F., Ferreira, M.F.S., Teixeira, J., Lima, A., 
Jorge, P.A.S., Silva, N.A., and Guimara˜ es, D. (2025). Advancing auto­
mated mineral identification through LIBS imaging for lithium-bearing 
mineral species. Spectrochim. Acta Part B At. Spectrosc. 223, 107085. 
https://doi.org/10.1016/j.sab.2024.107085.

162. Schafer, R. (2011). What Is a Savitzky-Golay Filter? IEEE Signal Process. 
Mag. 28, 111–117. https://doi.org/10.1109/MSP.2011.941097.

163. Lee, J., and Lee, W. (2024). Peak-aware adaptive denoising for Raman 
spectroscopy based on machine learning approach. J. Raman Spec­
trosc. 55, 525–533. https://doi.org/10.1002/jrs.6648.

164. Liu, X., Qiao, S., and Ma, Y. (2022). Highly sensitive methane detection 
based on light-induced thermoelastic spectroscopy with a 2.33 μm diode 
laser and adaptive Savitzky-Golay filtering. Opt. Express 30, 1304–1313. 
https://doi.org/10.1364/OE.446294.

165. Zheng, K.-Y., Zhang, X., Tong, P.-J., Yao, Y., and Du, Y.-P. (2015). Pre­
treating near infrared spectra with fractional order Savitzky-Golay differ­
entiation (FOSGD). Chin. Chem. Lett. 26, 293–296. https://doi.org/10. 
1016/j.cclet.2014.10.023.

166. Zhang, J., and Mouazen, A.M. (2023). Fractional-order Savitzky-Golay fil­
ter for pre-treatment of on-line vis-NIR spectra to predict phosphorus in 
soil. Infrared Phys. Technol. 131, 104720. https://doi.org/10.1016/j. 
infrared.2023.104720.

167. Lu, Y., Liu, W., Zhang, Y., Zhang, K., He, Y., You, K., Li, X., Liu, G., Tang, 
Q., Fan, B., et al. (2019). An Adaptive Hierarchical Savitzky-Golay Spec­
tral Filtering Algorithm and Its Application. Spectrosc. Spectr. Anal. 39, 
2657–2663. https://doi.org/10.3964/j.issn.1000-0593(2019)09-2657-07.

168. Chen, S., Tian, X., Mu, T., Yuan, J., Cao, X., and Cheng, G. (2024). 
Enhancement of Methane Detection in Tunable Diode Laser Absorption 
Spectroscopy Using Savitzky-Golay Filtering. Photonics 12, 2. https:// 
doi.org/10.3390/photonics12010002.

169. Jacob, A.M., Menten, K.M., Wiesemeyer, H., Lee, M.-Y., Gu¨ sten, R., and 
Dura´ n, C.A. (2019). Fingerprinting the effects of hyperfine structure on CH 
and OH far infrared spectra using Wiener filter deconvolution. Astron. As­
trophys. 632, A60. https://doi.org/10.1051/0004-6361/201936037.

170. Yang, S., Li, Y., Song, F., Wang, H., Wang, Y., Zheng, C., and Tittel, F.K. 
(2020). Non-differential dual-channel mid-infrared absorption spectros­
copy for CH4 detection using Wiener-Homomorphic filtering technique. 
Infrared Phys. Technol. 104, 103105. https://doi.org/10.1016/j.infrared. 
2019.103105.

171. Ibrahim, I., AlRowaily, M.H., Arof, H., and Abu Talip, M.S. (2024). Perfor­
mance Comparison of Selected Filters in Fast Denoising of Oil Palm Hy­
perspectral Data. Appl. Sci. (Basel). 14, 8895. https://doi.org/10.3390/ 
app14198895.

172. Hotra, O., Firago, V., Levkovich, N., and Shuliko, K. (2022). Investigation 
of the Possibility of Using Microspectrometers Based on CMOS Photo­
diode Arrays in Small-Sized Devices for Optical Diagnostics. Sensors 
22, 4195. https://doi.org/10.3390/s22114195.

173. Kalman, R.E. (1960). A New Approach to Linear Filtering and Prediction 
Problems. J. Basic Eng. 82, 35–45.

174. Izzetoglu, M., Chitrapu, P., Bunce, S., and Onaral, B. (2010). Motion arti­
fact cancellation in NIR spectroscopy using discrete Kalman filtering. 
Biomed. Eng. Online 9, 16. https://doi.org/10.1186/1475-925X-9-16.

175. Spotts, I., Brodie, C.H., Saeedkia, D., Gadsden, S.A., and Collier, C.M. 
(2023). Improved Terahertz Time-Domain Spectroscopy via the 
Extended Kalman Filter. IEEE J. Sel. Top. Quantum Electron. 29, 1–12. 
https://doi.org/10.1109/JSTQE.2023.3269048.

176. Li, D., Wang, D., Li, Z., and Chen, H. (2024). Application of Kalman Filter in 
Gas Detection by Cavity Ring-Down Spectroscopy. Spectrosc. Spectr. 
Anal. 44, 2727–2732. https://doi.org/10.3964/j.issn.1000-0503(2024)10- 
2727-06.

ll
OPEN ACCESS

177. Dong, X., He, Z., Yan, X., Gao, D., Jiao, J., Sun, Y., Wang, H., and Qu, H. 
(2024). Real-time model correction using Kalman filter for Raman- 
controlled cell culture processes. Chin. J. Chem. Eng. 70, 251–260. 
https://doi.org/10.1016/j.cjche.2024.03.016.

178. Lu, Y., Liu, L., Wu, Z., Xu, Z., Zhao, Z., Hao, Z., Shi, J., and He, X. (2023). 
Long-term reproducibility detection method for quantitative LIBS using 
Kalman filtering. J. Anal. At. Spectrom. 38, 2619–2624. https://doi.org/ 
10.1039/D3JA00275F.

179. Cui, X., Cui, X., Zhu, Q., Yin, S., Shi, X., Zhang, L., Yu, B., Hong, Y., and 
Chen, W. (2025). Rapid and precise measurement of atmospheric CO2 
and its isotopic ratios using a mid-infrared gas sensor. Sens. Actuators 
B Chem. 430, 137329. https://doi.org/10.1016/j.snb.2025.137329.

180. Ashkezari-Toussi, S., and Sadoghi-Yazdi, H. (2019). Robust diffusion 
LMS over adaptive networks. Signal Process. 158, 201–209. https:// 
doi.org/10.1016/j.sigpro.2019.01.004.

181. Chu, Y.J., Chan, S.C., Zhou, Y., and Wu, M. (2021). A new diffusion var­
iable spatial regularized LMS algorithm. Signal Process. 188, 108207. 
https://doi.org/10.1016/j.sigpro.2021.108207.

182. Wu, B., and Zhou, F. (2024). Application of neural network adaptive filter 
method to simultaneous detection of polymetallic ions based on ultravi­
olet-visible spectroscopy. Front. Chem. 12, 1409527. https://doi.org/10. 
3389/fchem.2024.1409527.

183. Donoho, D.L., and Johnstone, I.M. (1994). Ideal Spatial Adaptation by 
Wavelet Shrinkage. Biometrika 81, 425–455. https://doi.org/10.1093/ 
biomet/81.3.425.

184. Srivastava, M., Anderson, C.L., and Freed, J.H. (2016). A New Wavelet 
Denoising Method for Selecting Decomposition Levels and Noise 
Thresholds. IEEE Access 4, 3862–3877. https://doi.org/10.1109/AC­
CESS.2016.2587581.

185. Johnstone, I.M., and Silverman, B.W. (1997). Wavelet threshold estima­
tors for data with correlated noise. J. R. Stat. Soc. Ser. B Stat. Methodol. 
59, 319–351. https://doi.org/10.1111/1467-9868.00071.

186. Nsengiyumva, W., Zhong, S., Luo, M., and Wang, B. (2023). Terahertz 
Spectroscopic Characterization and Thickness Evaluation of Internal 
Delamination Defects in GFRP Composites. Chin. J. Mech. Eng. 36, 6. 
https://doi.org/10.1186/s10033-022-00829-7.

187. Feldman, M. (2006). Time-varying vibration decomposition and analysis 
based on the Hilbert transform. J. Sound Vib. 295, 518–530. https:// 
doi.org/10.1016/j.jsv.2005.12.058.

188. Yan, C. (2019). Research and development on Kramers-Kronig relation­
ship. Chin. Opt. 12, 179–198. https://doi.org/10.3788/CO.20191202.0179.

189. Zhao, X.Y., Liu, G.Y., Sui, Y.T., Xu, M., and Tong, L. (2021). Denoising 
method for Raman spectra with low signal-to-noise ratio based on 
feature extraction. Spectrochim. Acta Mol. Biomol. Spectrosc. 250, 
119374. https://doi.org/10.1016/j.saa.2020.119374.

190. Shukla, U.P., and Nanda, S.J. (2018). Denoising hyperspectral images 
using Hilbert vibration decomposition with cluster validation. IET Image 
Process. 12, 1736–1745. https://doi.org/10.1049/iet-ipr.2017.1234.

191. Zhao, X., Xu, M., Zhang, W., Liu, G., and Tong, L. (2021). Identification of 
zinc pollution in rice plants based on two characteristic variables. Spec­
trochim. Acta Mol. Biomol. Spectrosc. 261, 120043. https://doi.org/10. 
1016/j.saa.2021.120043.

192. Savitzky, A., and Golay, M.J.E. (1964). Smoothing + Differentiation of 
Data by Simplified Least Squares Procedures. Anal. Chem. 36, 1627– 
1639. https://doi.org/10.1021/ac60214a047.

193. Steinier, J., Termonia, Y., and Deltour, J. (1972). Smoothing and Differen­
tiation of Data by Simplified Least Square Procedure. Anal. Chem. 44, 
1906–1909. https://doi.org/10.1021/ac60319a045.

194. Madden, H.H. (1978). Comments on Savitzky-Golay Convolution Method 
for Least-Squares Fit Smoothing and Differentiation of Digital Data. Anal. 
Chem. 50, 1383–1386. https://doi.org/10.1021/ac50031a048.

iScience 28, 112759, July 18, 2025 
41 
```

## PDF Page 042

```text
Review
ll
OPEN ACCESS

195. Hao, Y., Wang, Q., and Zhang, S. (2021). Rapid Identification of Wood 
Species Based on Portable Near-Infrared Spectrometry and Chemomet­
rics Methods. Spectroscopy 36, 7–13.

196. Li, T., and Su, C. (2018). Authenticity identification and classification of 
Rhodiola species in traditional Tibetan medicine based on Fourier trans­
form near-infrared spectroscopy and chemometrics analysis. Spectro­
chim. Acta Mol. Biomol. Spectrosc. 204, 131–140. https://doi.org/10. 
1016/j.saa.2018.06.004.

197. Jong, C.Y., Tristan, G., Felix, L.J.J., Yeap, E.W.Q., Dubbaka, S.R., Rao, 
H.N., and Wong, S.Y. (2025). Systematic Assessment of Calibration Stra­
tegies in Spectroscopic Analysis: A Case Study of Paracetamol Crystal­
lization. Org. Process Res. Dev. 29, 503–520. https://doi.org/10.1021/ 
acs.oprd.4c00496.

198. Norris, K., and Williams, P. (1984). Optimization of Mathematical Treat­
ments of Raw Near-Infrared Signal in the Measurement of Protein in 
Hard Red Spring Wheat .1. Influence of Particle-Size. Cereal Chem. 61, 
158–165.

199. Asachi, M., Hassanpour, A., Ghadiri, M., and Bayly, A. (2017). Assess­
ment of Near-Infrared (NIR) spectroscopy for segregation measurement 
of low content level ingredients. Powder Technol. 320, 143–154. https:// 
doi.org/10.1016/j.powtec.2017.07.003.

200. He, N., Shan, P., He, Z., Wang, Q., Li, Z., and Wu, Z. (2022). Study on the 
Fractional Baseline Correction Method of ATR-FTIR Spectral Signal in 
the Fermentation Process of Sodium Glutamate. Spectrosc. Spectr. 
Anal. 42, 1848–1854. https://doi.org/10.3964/j.issn.1000-0593(2022)06- 
1848-07.

42 
iScience 28, 112759, July 18, 2025 

iScience

201. Zhang, S., Fei, T., Chen, Y., and Hong, Y. (2022). Estimating cadmium- 
lead concentrations in rice blades through fractional order derivatives 
of foliar spectra. Biosyst. Eng. 219, 177–188. https://doi.org/10.1016/j. 
biosystemseng.2022.04.023.

202. Song, G., Wang, Q., and Jin, J. (2023). Estimation of leaf photosynthetic 
capacity parameters using spectral indices developed from fractional-or­
der derivatives. Comput. Electron. Agric. 212, 108068. https://doi.org/ 
10.1016/j.compag.2023.108068.

203. Tian, A., Zhao, J., Tang, B., Zhu, D., Fu, C., and Xiong, H. (2021). Study on 
the Pretreatment of Soil Hyperspectral and Na+ Ion Data under Different 
Degrees of Human Activity Stress by Fractional-Order Derivatives. 
REMOTE Sens. 13, 3974. https://doi.org/10.3390/rs13193974.

204. Wang, Y., Wang, Y., Zhang, Z., Sun, L., Yang, R., Sapnken, F.E., and 
Xiao, W. (2025). A novel fractional-order kernel regularized non-homoge­
neous grey Riccati model and its application in oil reserves prediction. 
Energy (Calg.) 316, 134675. https://doi.org/10.1016/j.energy.2025. 
134675.

205. Yan, C., Cheng, Z., Cao, L., and Wen, Y. (2024). Enhanced 3-D asynchro­
nous correlation data preprocessing method for Raman spectroscopy of 
Chinese handmade paper. Spectrochim. Acta Mol. Biomol. Spectrosc. 
310, 123866. https://doi.org/10.1016/j.saa.2024.123866.

206. Yan, C., Luo, S., Cao, L., Cheng, Z., and Zhang, H. (2023). Tensor product 
based 2-D correlation data preprocessing methods for Raman spectros­
copy of Chinese handmade paper. Spectrochim. Acta Mol. Biomol. 
Spectrosc. 302, 123033. https://doi.org/10.1016/j.saa.2023.123033.
```

[EXTRACTION_LIMITATION: physical PDF page 042: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]
