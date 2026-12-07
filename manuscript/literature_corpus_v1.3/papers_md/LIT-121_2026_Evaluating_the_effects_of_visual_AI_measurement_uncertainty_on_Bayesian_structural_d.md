---
paper_id: "LIT-121"
original_filename: "2026 Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment.pdf"
original_relative_path: "papers/2026 Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment.pdf"
original_pdf_sha256: "30e4639fac641cbbb6991ffb18c4709908f235668963c8dfcc31bcb33603b115"
title: "Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment"
authors: "Guo, Hongyuan and Wang, Jiehui and Chen, Ziyang and Dong, You and Dai, Jian-Guo"
year: 2026
journal_or_conference: "Reliability Engineering &amp; System Safety"
doi: "10.1016/j.ress.2026.113459"
pdf_page_count: 24
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Reliability Engineering and System Safety 278 (2027) 113459 

Contents lists available at ScienceDirect

Reliability Engineering and System Safety

journal homepage: www.elsevier.com/locate/ress

Evaluating the effects of visual AI measurement uncertainty on Bayesian 
structural durability assessment

Hongyuan Guo a
, Jiehui Wang b,*
, Ziyang Chen b
, You Dong a
, Jian-Guo Dai b,c,*

a Department of Civil and Environmental Engineering, The Hong Kong Polytechnic University, Hong Kong, China
b Department of Architecture and Civil Engineering, City University of Hong Kong, Hong Kong, China
c GreenTech Nexus: Research Center for Sustainable Construction Innovation, Faculty of Engineering, Chulalongkorn University, Bangkok, 10330, Thailand

A R T I C L E I N F O

A B S T R A C T

Despite the increasing adoption of deep learning-based visual inspection models for automated crack width 
measurement in reinforced concrete (RC) durability assessment, the downstream impact of their measurement 
errors on probabilistic structural evaluation remains unquantified. This study incorporates AI measurement 
uncertainty as soft evidence into a Dynamic Bayesian Network (DBN). To address the limitations of traditional 
Gaussian observation models, a robust non-parametric approach (Kernel Density Estimation, KDE) is introduced 
for soft-evidence modeling. By characterizing the skewed and heavy-tailed crack-width errors of three deep- 
learning models, namely a Fully Convolutional Network (FCN), UNet, and Attention-ResNet50-UNet (Att- 
ResUNet), using 84 held-out, mask-referenced crack-containing images, the robust interquartile-range (IQR)- 
based KDE substantially reduces artificial probability leakage and improves the emission-matrix diagonal 
dominance by 37–158%, depending on the architecture. When propagated through a stochastic deterioration 
model represented by 610 weighted samples and the DBN, these measurement-error models show that Att- 
ResUNet provides the closest posterior agreement with the ideal-observation benchmark. Under the para­
metric emission assumption, FCN produces negative information gain in 10% of scenarios. A critical precision 
threshold (σr ≈0.3 for the present dynamic-node bin discretization) is analytically derived to delineate the 
boundary between beneficial and detrimental inspection regimes, providing a configuration-specific precision 
criterion for AI deployment in structural health monitoring.

Keywords:
Dynamic Bayesian network
Soft evidence
Dual emission matrix
Measurement uncertainty
Structural durability
Deep learning
Information gain

List of notations

Symbol
Definition / role
Convention
ec
Climate characteristic value controlling the 
global warming trend in the exposure model

Static parameter

Cs
Surface chloride content
Static parameter
Dc,ref
Reference chloride diffusion coefficient
Static parameter
dc
Concrete cover depth
Static parameter
Ccr
Critical chloride threshold for corrosion 
initiation

Static parameter

Rc0
Initial concrete resistivity parameter
Static parameter
C2d(t)
Chloride content state at time slice t
Time-sliced state 
node
I2d(t)
Corrosion current-density state at time slice t
Time-sliced state 
node
D2d(t)
Corrosion-depth state at time slice t
Time-sliced state 
node

(continued on next column)

(continued)

W2d(t)
Discretized crack-width state at time slice t
Time-sliced state 
node
ω
Physical crack-width variable used when 
constructing the soft-evidence likelihood and 
emission matrix

Physical variable

wobs
Observed crack-width child / realized AI crack- 
width reading; nw crack-width-observation 
outcomes plus one miss outcome

Observation

E
Emission matrix, i.e., the observation CPT 
P(ωobs|W2d)

Matrix

Λ
Likelihood vector extracted from the 
observation column of E

Vector

μr, σr
Mean and standard deviation of relative crack- 
width measurement error

Error statistics

nw
Number of crack-width/observation bins at the 
W2d soft-evidence interface

Discretization 
parameter

(continued on next page)

* Corresponding authors.
E-mail addresses: jiehwang@cityu.edu.hk (J. Wang), jiangdai@cityu.edu.hk (J.-G. Dai). 

https://doi.org/10.1016/j.ress.2026.113459
Received 25 April 2026; Received in revised form 1 September 2026; Accepted 4 September 2026  

Available online 6 September 2026 
0951-8320/© 2026 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

(continued)

Δw
Crack-width bin width, Δw = Ubw/nw
Discretization 
parameter
T
Number of temporal slices in the unrolled DBN
Time-discretization 
parameter
N
Number of GLP-PSS representative samples 
used to construct the physics prior and 
transition CPTs

Sampling parameter

Ncal
Number of calibration image pairs used to 
estimate AI crack-width error statistics

Calibration-data size

1. Introduction

The global stock of reinforced concrete (RC) infrastructure, including 
bridges and harbor facilities, is accelerating towards and beyond nom­
inal design lifetimes under the combined attack of marine chloride 
ingress, carbonation, and mechanical fatigue [1–3]. In coastal environ­
ments, 
chlorides 
penetrate 
the 
concrete 
cover 
through 
diffusion-convection coupling, depassivate the reinforcement, and 
trigger electrochemical corrosion that ultimately manifests as cover 
cracking and spalling [4,5]. Because the resulting capacity degradation 
is nonlinear, path-dependent, and highly sensitive to epistemic un­
certainties in material properties, environmental actions, and con­
struction quality, probabilistic life-cycle assessment is an indispensable 
basis for rational maintenance planning [6,7]. In response, structural 
health monitoring (SHM) is transitioning from passive, schedule-driven 
inspection towards predictive, condition-based maintenance [8,9]. 
Realizing this transition demands the seamless integration of two com­
plementary computational systems: deep-learning computer vision (CV) 
for 
automated 
quantitative 
surface-damage 
detection, 
and 
physics-consistent probabilistic models that translate sensor-derived 
observations into updated structural reliability estimates [10–13].

Three related gaps motivate this study. Current DBN frameworks for 
SHM predominantly model inspection data as perfect evidence or 
idealized Gaussian noise [2,6,14]. Deep-learning crack detectors such as 
FCNs and UNets violate these parametric assumptions by producing 
non-Gaussian, heavily skewed, and heavy-tailed measurement errors. 
This mismatch distorts probabilistic inference, yet its impact on down­
stream reliability assessment remains insufficiently quantified. A second 
gap concerns the lack of an AI-error-specific criterion for inspection 
informativeness. Inspection and sensing information are not necessarily 
informative: sufficiently dispersed or misspecified AI crack-width like­
lihoods may fail to reduce posterior uncertainty and can even produce 
entropy-increasing updates. Existing value-of-information studies 
recognize the effects of imperfect inspection [15–17], but do not provide 
a measurable threshold on AI crack-width error dispersion that distin­
guishes beneficial from detrimental updates within a DBN. A third gap is 
the disconnect between image-level metrics and system-level impact. 
Deep-learning crack detectors are commonly assessed by pixel-level 
statistics such as Intersection-over-Union (IoU), Dice, and F1, which 
do not directly reflect the structural consequences of skewed measure­
ment error. To address these gaps, this study quantifies how visual AI 
measurement uncertainty propagates through DBN and affects struc­
tural maintenance decisions.

This study examines the mechanism by which a deep-learning crack 
detector with high pixel-level overlap accuracy (IoU) can still induce a 
detrimental Bayesian update once its measurement error is propagated 
through a structural DBN. The key issue is a decoupling between pixel- 
level overlap and dimensional dispersion that operates through two 
channels. The first is an information-dilution channel: high IoU does not 
constrain the relative-width dispersion σr, because small boundary off­
sets around hairline cracks can translate into large width errors after 
skeleton-based quantification. When σr is large, the width-dependent 
observation noise flattens the emission likelihood toward near- 
uniformity over the crack-width bins, so the Bayesian update can in­
crease rather than reduce posterior entropy. The second is a probability- 
leakage channel: the heavy right tail of the error distribution inflates off- 

diagonal emission mass independently of σr, assigning probability to 
physically implausible deterioration states even when the dispersion is 
moderate. This evaluation mismatch motivates the dual emission-matrix 
formulation and the critical precision threshold derived below.

The present paper addresses all three research gaps by identifying 
the interface between visual AI crack detectors and DBN inference, 
rather than the isolated AI model, as the critical failure point. Section 2
reviews related work on AI-based crack detection, the distinction be­
tween image-level and system-level measurement uncertainty, DBN- 
based deterioration modelling, and the value of information. Section 3
develops the proposed CV-DBN framework: the soft-evidence interface 
and its information-theoretic basis, the physics-based deterioration 
DBN, the AI crack-width measurement and error characterization, and 
the parametric versus non-parametric dual emission-matrix formula­
tion. Section 4 describes the illustrative example and its experimental 
design. Section 5 reports the results, covering the Gaussian/KDE diver­
gence, detrimental-inspection characterization, the critical precision 
threshold, posterior trajectories, exceedance probability, and posterior 
PMFs. Section 6 discusses the governing mechanisms, the sensitivity of 
the threshold to discretization, and the engineering implications. 
Section 7 presents the methodological verification and boundary-case 
validation. Section 8 summarizes the principal conclusions and dis­
cusses the limitations and future research directions.

2. Related work

2.1. Deep-learning crack detection and the metric mismatch

Continuous advances in semantic segmentation have substantially 
extended the capability of automated crack detection. Fully Convolu­
tional Networks (FCN) [18], encoder-decoder frameworks with skip 
connections (UNet)[19], and attention-augmented variants combining 
channel-spatial attention [20,21] have progressively raised pixel-level 
F1 scores from approximately 0.82–0.88 for FCN-class architectures to 
0.95–0.98 for modern attention-enhanced models [22]. More recently, 
state-space models based on the Mamba architecture have been adapted 
for high-resolution unmanned-aerial-vehicle (UAV) crack measurement, 
achieving width estimation errors below 10% for sub-0.2 mm cracks 
while substantially reducing computational overhead [23]. Hybrid loss 
functions combining binary cross-entropy and Dice penalty, together 
with edge-guided convolutional block attention modules (CBAM) [21], 
further refine crack boundary localization and enable the quantification 
of hairline cracks previously beyond the reach of conventional tooling 
[20,24]. Despite this progress, a fundamental disconnect exists between 
the pixel-level metrics favored by the CV community and the informa­
tion requirements of structural reliability analysts. IoU, Dice coefficient, 
and pixel F1 quantify segmentation overlap without tracking how re­
sidual measurement errors propagate into downstream probabilistic 
assessments [20]. Empirical studies show that even models with IoU >
80% may incur 10–25% width-estimation errors for hairline cracks (<
0.2 mm) because pixel classification accuracy does not translate linearly 
into dimensional measurement accuracy [23,25,26]. Crucially, these 
error distributions are rarely Gaussian: FCN architectures exhibit char­
acteristic negative bias on sub-0.5 mm cracks due to repeated 
max-pooling smoothing, while UNet variants, though less biased, retain 
high variance under uncontrolled field conditions such as non-uniform 
illumination, wet surfaces, and textured substrates [22,26]. These 
architecture-dependent, environment-modulated error distributions 
constitute a system-level measurement uncertainty that is fundamen­
tally distinct from the per-prediction confidence intervals targeted by 
image-level uncertainty quantification.

2.2. Image-level versus system-level measurement uncertainty

A critical methodological distinction must be drawn between two 
classes of AI uncertainty that are routinely conflated in the SHM 

2 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

literature. Image-level uncertainty quantification (UQ) methods, 
including Monte Carlo Dropout (MCD) [27] and deep ensembles [28], 
estimate a model's predictive confidence for a specific input image, 
producing per-prediction credible intervals that reflect epistemic model 
uncertainty and aleatoric data uncertainty [29–31]. These per-image 
estimates are genuinely valuable for flagging ambiguous or 
out-of-distribution (OOD) inputs that require human review. In contrast, 
system-level measurement uncertainty characterizes the aggregate sta­
tistical behavior of the AI sensor model across its entire operational 
domain: the systematic bias μr and random scatter σr of the relative error 
distribution computed on a calibration dataset representative of field 
deployment conditions [32]. The two characterizations are fundamen­
tally complementary rather than competing: MCD outputs can, in 
principle, serve as inputs to the system-level error model, forming a 
cascade from image-level confidence intervals to structural decision 
impact analysis [30,31]. In engineering practice, however, AI models 
are typically delivered as black-box systems providing deterministic 
width measurements; only historical calibration error statistics are 
available, making system-level characterization the operationally 
feasible path to reliability integration. The system-level error parame­
ters (μr, σr) enable construction of a probabilistic observation model (an 
emission matrix) that encodes the stochastic mapping from latent 
structural states to AI-observed crack widths.

Injected as soft evidence, implemented here in likelihood-evidence 
form and corresponding to Pearl's virtual-evidence construction 
[33–35], this emission matrix enables downstream probabilistic 
assessment that accounts for the distributional uncertainty of AI mea­
surements rather than treating predictions as error-free hard 
observations.

2.3. Dynamic Bayesian networks and soft-evidence inference

Dynamic Bayesian Networks (DBNs) have established themselves as 
the dominant computational framework for stochastic time-variant 
deterioration modelling of engineering structures [36–38]. Straub's 
foundational formulation [1] represents deterioration processes (chlor­
ide-induced corrosion, fatigue crack growth, and carbonation) as se­
quences of conditional distributions across discrete time slices in a DBN. 
Luque and Straub [2] extended this framework to the system level 
through hierarchical structures that model inter-component spatial 
correlation; Tran et al. [39] systematically investigated the effect of 
node discretization resolution on parameter identifiability in chloride 
ingress models; and Guo et al. [40] proposed a mixed Bayesian network 
(MBN) that couples durability and load-bearing sub-networks to enable 
closed-form life-cycle reliability assessment under combined environ­
mental and mechanical actions. The effective operation of these DBN 
frameworks presupposes an accurate characterization of the observation 
model [41]. Pearl's virtual-evidence framework [33], systematized by 
Mrad et al. [34] and extended by Chan and Darwiche [35], provides the 
mathematical machinery for injecting likelihood-based evidence into BN 
inference without overriding the prior. In SHM, Straub [1] and Lee et al. 
[42] operationalized this concept by treating probability-of-detection 
(PoD) curves as likelihood functions for binary non-destructive testing 
(NDT) outcomes, while Luque and Straub [11] and recent data-driven 
prognostics embedded PoD-based updating and machine-learning pre­
dictions into a risk-based inspection optimization framework [43]. Yet 
most existing studies assume either perfect observations (hard evidence) 
or simplified observation models with manually specified Gaussian error 
terms [2,6,14]. While recent works have adopted heavy-tailed distri­
butions (e.g., Student's t) to handle outliers in conventional monitoring 
data [44], no framework has systematically addressed the Gaussian as­
sumption's failure in visual AI architectures. Because visual AI routinely 
generates skewed, heavy-tailed errors, imposing idealized Gaussian 
models induces non-physical probability leakage across discrete BN 
states, ultimately distorting downstream reliability estimates.

2.4. Value of information and detrimental inspection

The information-theoretic and economic justification for deploying 
SHM systems is rigorously formalized within the value-of-information 
(VoI) framework of Bayesian decision theory [8,9,45]. Zonta et al. [9] 
established that the monitoring value of an SHM system depends not 
only on its detection capability but also on the decision-maker's risk 
preferences and available action space. Straub [45] demonstrated effi­
cient VoI computation using structural reliability methods (the first- and 
second-order reliability methods, FORM/SORM); Th¨ons [8] compre­
hensively integrated PoD-based detection performance into life-cycle 
cost analysis; and Nielsen [46] investigated the cumulative effect of 
time-dependent SHM observations on sequential inspection intervals. 
Morato et al. [47] embedded DBN-based VoI within a partially observ­
able Markov decision process (POMDP) for multi-epoch optimal in­
spection scheduling, while Di Francesco et al. [48] developed 
decision-theoretic inspection planning that explicitly accounts for 
imperfect and incomplete data. Information-theoretic metrics such as 
Shannon entropy, Kullback-Leibler (KL) divergence, and mutual infor­
mation, underpin these frameworks by quantifying the uncertainty 
reduction achieved by each inspection event [49]. Classical Bayesian 
decision theory asserts that information cannot cause harm: for a 
rational decision-maker with a correctly specified observation model, 
VoI ≥0 [45]. This assertion, however, presupposes that the observation 
model faithfully reflects the measurement process. When this assump­
tion is violated, the posterior can be driven away from the true structural 
state, causing posterior entropy to exceed prior entropy and yielding 
negative information gain [15,16]. This phenomenon is called detri­
mental inspection, which has been recognized at the decision-theoretic 
level. Tonelli et al. [16] showed that misalignment between owner and 
manager utility functions can render SHM data economically harmful 
from the owner's perspective; Hughes [17] qualitatively discussed 
"negative transfer" in population-based SHM when source and target 
structures lack sufficient structural similarity; and Khan et al. [15] 
demonstrated through sensitivity analysis that VoI estimates are highly 
sensitive to predictive model errors. However, no prior study has 
established quantitative boundary conditions that predict when 
AI-assisted inspection transitions from beneficial to detrimental within a 
physics-driven DBN framework.

3. Proposed CV-DBN framework

This section presents a hybrid framework that couples a CV crack 
quantification pipeline with a physics-based DBN via a soft-evidence 
interface, translating AI measurement uncertainties into likelihood 
vectors [50].

3.1. Framework overview and information-theoretic basis

The proposed hybrid framework is organized into four coupled, 
color-coded modules (Fig. 1): AI crack-width measurement, physics- 
based DBN prior construction, soft-evidence interfacing, and 
reliability-oriented posterior evaluation. This modular presentation is 
intended to make the AI-to-DBN probability-transfer chain explicit 
rather than treating the visual detector and the durability model as two 
disconnected analyses.

First, the AI crack-width measurement module processes raw 
concrete-surface images using deep learning segmentation models to 
generate binary crack masks. A skeleton-guided inscribed-circle algo­
rithm then converts these masks into physical crack-width measure­
ments, denoted as ̂wmm. This module also characterizes the AI-specific 
measurement error through the relative-error parameters (μr, σr), which 
quantify the systematic bias and random scatter associated with each 
model architecture, including FCN, UNet, and Att-ResUNet.

Second, the physics-based DBN prior module constructs the prior 
deterioration distribution for reinforced-concrete durability assessment. 

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 1. Framework architecture illustrating the hybrid CV-DBN integration pipeline as four color-coded modules: AI crack-width measurement, physics-based DBN 
prior construction, the soft-evidence interface, and reliability-oriented posterior evaluation.

The chloride concentration field, represented by Cl- or C2d in the DBN, is 
propagated through the coupled physical processes of two-dimensional 
chloride transport, corrosion-current development, corrosion-depth 
accumulation, and crack-width evolution. The uncertain environ­
mental and material parameters are represented by Good-Lattice-Point- 
set-Partially Stratified-Sampling (GLP-PSS) [51] weighted samples, from 
which the DBN transition CPTs and prior marginal distributions are 
obtained.

Third, the soft-evidence interface couples the AI measurement 
branch with the DBN branch. The calibrated AI error statistics are 
mapped into the observation CPT, or emission matrix, E=P(wobs∣W2d). 
For a discretized crack-width observation wobs, the corresponding col­
umn of E defines the likelihood vector Λ, which is introduced as soft 
evidence on the crack-width node W2d.

Finally, the posterior evaluation module propagates this soft evi­
dence through the DBN using forward-backward smoothing. The update 
affects W2d and its linked latent durability states, including corrosion 
depth D2d, corrosion current I2d, and chloride content on steel bar sur­
face C2d. The downstream effect of AI measurement uncertainty is then 
quantified using the Kullback-Leibler divergence DKL, information gain 
IG, and exceedance probability Pexc. Together, these four modules define 
a unidirectional probabilistic workflow from visual crack measurement 
to reliability-relevant posterior decision metrics; the governing equa­
tions and quality metrics are detailed in the following subsections.

The DBN component is required because the research question is not 
whether KDE provides a sharper one-step observation model than a 
Gaussian likelihood, but how that observation model changes durability 
inference over time and across causally linked physical states. A single 
static Bayesian update cannot reproduce three behaviors that are central 
here: the same crack-width reading has different information value 
under the time-varying deterioration prior at t = 3, 21, or 39 yr; evi­
dence attached to W2d propagates upstream and downstream to corro­
sion depth, corrosion current, and chloride concentration through the 
physical arcs; and the resulting posterior trajectories determine life- 
cycle exceedance probabilities used for inspection and repair de­
cisions. Thus, the dual Gaussian/KDE formulation is the measurement- 

model contribution, whereas the DBN is the propagation substrate that 
converts AI measurement uncertainty into structural-reliability 
consequences.

The coupling between the CV pipeline and the DBN framework is 
grounded in the following information-theoretic principle: the value of 
an inspection is determined not by the raw detection accuracy of the 
sensor, but by the information gain (IG) it provides relative to the 
existing prior knowledge encoded in the physical model [52].

Throughout this paper, soft evidence denotes the likelihood-based 
update used to incorporate imperfect AI measurements into the DBN. 
More specifically, the update is implemented in the likelihood-evidence 
form: an unnormalized likelihood vector Λ is applied to the hidden state 
[34]. This form is the computational instance of Pearl's virtual evidence 
[33] and differs from probabilistic evidence in the sense of Chan and 
Darwiche [35], which fixes a posterior marginal rather than supplying a 
likelihood vector. The terms virtual evidence and likelihood evidence 
are therefore reserved for these specific technical senses.

Formally, let πprior denote the prior probability mass function (PMF) 
of a hidden state variable X (e.g., corrosion depth) obtained from the 
physics-based DBN, and let πpost denote the posterior PMF after injecting 
soft evidence from an AI observation. The information gained is: 

( πprior

)

( πpost

)

IG = H

−H

(1) 

where H(⋅) denotes Shannon entropy: 

∑
n

H(π) = −

πilnπi
(2) 

i=1

When the AI measurement uncertainty (σr) is sufficiently large, the 
likelihood vector Λ approaches a uniform distribution, rendering the soft 
evidence uninformative. In extreme cases, the Bayesian update can in­
crease posterior entropy (IG < 0), i.e., "detrimental inspection." This 
theoretical possibility of information loss has been recognized at the 
decision-theoretical level (Tonelli et al. [16]; Hughes [17]) and attrib­
uted to model misspecification in sensitivity analyses (Khan et al. [15]). 
The operationalization of this boundary is detailed in Section 5.4. Note 

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

that IG < 0 can also arise from physics-driven prior-observation in­
compatibility independent of AI quality; these cases are formally 
analyzed in Section 5.3.1.

3.2. Physics-based deterioration model and DBN formulation

3.2.1. Time-varying environmental action modeling
Traditional deterministic durability assessments often assume con­
stant environmental parameters, neglecting the inherent stochasticity 
and long-term trends of real-world marine exposure. Following the 
performance-based durability framework [53,54], ambient temperature 
(T), relative humidity (hRH), and surface chloride deposition (Csurf) are 
modeled as time-varying stochastic processes: 

ep(ec, t) = epsea(t) + epdai(t) + epinc(ec, t) + εep
(3) 

where the components capture seasonal variation epsea and daily vari­
ation epdai via Fourier series, the global warming trend epinc defined by 
the climate characteristic value ec, and Gaussian noise εep. The explicit 
equations for these temporal boundary conditions are deferred to 
Appendix A.1.

3.2.2. Two-dimensional chloride transport
To capture the spatial heterogeneity of chloride ingress in structural 
components such as RC beams, a two-dimensional diffusion-convection 
governing equation is employed [54,55]: 

(

)

(

)

(

)

(

)

∂Cfc

∂Cfc

∂Cfc

∂hRH

∂hRH

∂t = ∂

D∗

+ ∂

D∗

+ ∂

D∗

hCfc

+ ∂

D∗

hCfc

∂x

c

∂x

∂y

c

∂y

∂x

∂x

∂y

∂y

(4) 

c, 
D∗

where Cfc is the free chloride content (kg/m³ of pore solution), and D∗

h are the apparent diffusion coefficients for chloride and moisture. 
These coefficients are non-linearly regulated by temperature (T), hy­
dration time (te), and pore humidity (hRH) through a three-factor 
decomposition: 

c = Dc,ref⋅f1(T)⋅f2(t)⋅f3(hRH)

D∗

)
(5) 

1 + (1/we)
( ∂Cbc

/∂Cfc

h = Dh,ref⋅g1(T)⋅g2(te)⋅g3(hRH)

D∗

)
(6) 

1 + (1/we)
( ∂Cbc

/∂Cfc

where Dc,ref and Dh,ref are reference diffusion coefficients; we is the 
evaporable water content; and Cbc is the bound chloride content. The 
individual factors are: 

[

(

)]

(1) Temperature factor: f1(T) = exp

Uc
Rgas

1
Tref −
1
T

, where Uc is the 

activation energy and Rgas is the gas constant.

(

)mC

(2) Time factor: f2(t) =

tref

, capturing the aging effect on 

t

diffusivity.

(3) Humidity factor: f3(hRH) = (1−hRH)4

4, reflecting the pore saturation 

(1−href)

influence.

The conversion between free and bound chlorides is governed by the 
Langmuir isotherm, while pore humidity evolution and evaporable 
water content (we) are modeled using the BET (Brunauer-Emmett-Teller) 
three-parameter adsorption isotherm [56]. The detailed parameteriza­
tions for these formulations are deferred to Appendix A.2.

The 2D diffusion-convection PDEs are numerically solved using the 
Alternating-Direction Implicit (ADI) Finite Difference Method (FDM), 
which ensures unconditional stability with second-order spatial 
accuracy.

3.2.3. Corrosion initiation and propagation
Reinforcement corrosion initiates once the total chloride content at 
the steel surface Cbar exceeds the critical threshold Ccr. Faraday's law 
governs the subsequent radius reduction Δr: 

d(Δr)

dt
= 0.0116⋅icorr(t)
(7) 

where the coefficient 0.0116 (units: mm yr-1 per μA cm-2) follows 
directly from Faraday's law, assuming iron molar mass 55.85 g/mol, 
valence z = 2, and density 7.87 g/cm3 [57].

The corrosion current density icorr(t) follows the empirical model of 
[57] (full expression and parameters in Appendix A.3). After dis­
cretization, this continuous physical quantity is represented by the DBN 
state I2d(t). The radius reduction lowers the residual steel cross-sectional 
area, and the surface crack width ω (mm) is linked to the cross-sectional 
area loss [58] by 

ω = K(ΔAs −ΔAs0)
(8) 

where K = 0.0575 mm-1 and ΔAs0 is the area loss at crack activation. 
Once ω ≥0.1 mm, the diffusion coefficients are non-linearly enhanced, 
creating a positive feedback loop that accelerates subsequent degrada­
tion [59,60]. The residual-area relation, the crack-activation area loss 
ΔAs0, and the cracking-feedback enhancement factors are detailed in 
Appendix A.3.

3.2.4. DBN architecture and inference
The deterioration process is discretized into T = 18 time slices (Δt=3 
years), spanning 0–51 years (the 18 slices are indexed k = 0,1,…,17 at t 
= 3k years, i.e., 17 inter-slice intervals of 3 years) [61]. As illustrated in 
the plate diagram in Fig. 2, DBN comprises 10 latent variables organized 
into static parameter nodes and replicated dynamic-state nodes 
(Table 1).

The same notation in Table 1 is used consistently in the remaining 
text. W2d denotes the discretized DBN crack-width node. The symbol ω is 
used only in the soft-evidence formulation to denote the corresponding 
physical crack-width variable before discretization and does not repre­
sent an additional DBN state.

The apparent difference between the variables shown at the initial 
and subsequent slices reflects a static-parameter DBN formulation, not 
two inconsistent time-slice definitions. The six static variables (ec, Cs, Dc, 

ref, dc, Ccr, Rc0) are uncertain environmental, material, and threshold 
parameters instantiated once at the initial slice. They act as persistent 
parents of the deterioration process and are not replicated as time- 
evolving states. The four dynamic variables (C2d, I2d, D2d, W2d) are 
replicated over the service horizon and evolve through first-order 
Markov transitions. After unrolling, the model is therefore a standard 
Bayesian network with persistent parameter nodes, consistent with 
deterioration DBN formulations [1,61]. In Fig. 2, the arrows from the 
static layer to the temporal plate indicate that these parameters condi­
tion the transition CPTs of the replicated dynamic process.

The directed arcs in Fig. 2 are not empirical correlations but encode 
the causal sequence of the deterioration model. Chloride concentration 
at the steel surface governs corrosion initiation and corrosion current 
density (C2d → I2d); the corrosion current accumulated over time de­
termines corrosion penetration through Faraday's law (I2d →D2d); and 
the resulting rust expansion drives surface crack-width development 
(D2d→W2d). The corresponding environmental boundary model, 
moisture/chloride-binding relations, and corrosion/cracking constitu­
tive expressions are given in Appendices A.1–3, respectively.

Given the high non-linearity and computational cost of the ADI-FDM 
solution, direct large-scale Monte Carlo simulation is prohibitive. 
Instead, the GLP-PSS method [51] is applied to select N = 610 repre­
sentative points in the high-dimensional parameter space [61]. Each 
sample carries a non-uniform assigned probability pa,j computed from its 
Voronoi volume: 

5 
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 005: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 2. Dynamic Bayesian network plate diagram for RC structural durability assessment (Static root parameters are instantiated at t = 0 and feed the replicated 
dynamic child nodes and T = 18 denotes the number of temporal slices).

Table 1 
Summary of random variables for the physics-based deterioration DBN.

Node Cluster
Variables
Representation/cardinality

Static Root
ec, Cs, Dc,ref, dc, 
Ccr, Rc0

Persistent uncertain parameters represented by 
the N = 610 weighted GLP-PSS samples
Dynamic 

nw =18 discrete bins per dynamic variable, T =
18 temporal slices
Observation
wobs (t)
nw +1 = 19 outcomes: 18 crack-width bins plus 
one miss outcome

C2d(t), I2d(t), 
D2d(t), W2d(t)

Child

∫

pa,j =

pΘ(θ)dθ
(9) 

Ωj

The transition conditional probability tables (CPTs) of the discrete 
DBN are then estimated from these weighted GLP-PSS sample paths. For 
each pair of adjacent time slices, the simulated state trajectories are 
binned into the corresponding discrete states, and the probability 
assigned to each transition is obtained by summing the Voronoi weights 
pa,j of the samples falling in that parent-child bin pair, followed by row 
normalization. Equivalently, for a generic child node, each CPT entry is 
the normalized weighted count of the sample paths whose parent 
configuration and child state fall in the corresponding bin combination.

Since each dynamic node has 18 bins, the pairwise transition tables 
shown in Fig. 2 are formed over 18 × 18 parent-child bin combinations 
for each inter-slice transition, while the static-root parameters enter 
through the N = 610 representative points rather than through slice- 
replicated 18-state nodes. The observation CPT is the emission matrix 
E = P(wobs|W2d) ∈R18×19 constructed in Section 3.4; its 19 columns 
correspond to 18 crack-width observation bins and one miss outcome. 
Thus, the physical transition CPTs and the AI observation CPT are kept 
separate: the former encodes the deterioration prior, while the latter is 
the only location where AI crack-width measurement uncertainty enters 
DBN.

Let y1:t denote the accumulated evidence history available up to time 
slice t. The symbol yt is not a physical deterioration variable; it denotes 
the observation evidence supplied to the DBN. In this study, yt is empty 

at non-inspection slices, whereas at an inspection slice it corresponds to 
a discretized AI crack-width observation wobs,t = c (or the miss 
outcome), equivalently to the likelihood vector Λ = E:,c applied to W2d,t.

During the forward filtering (prediction) phase, the predictive dis­
tribution for the dynamic node D2d at time t is calculated by marginal­
izing over the previous states d': 

∑

(

)

(

D2d,t⃒⃒D2d,t−1 = dʹ)

(

)

P

D2d,t⃒⃒y1:t−1

P

⋅P

D2d,t−1 = dʹ⃒⃒y1:t−1

(10) 

=

dʹ

At the time of inspection (tinsp), a soft evidence update is executed. If 
the discretized observation corresponds to column c of the emission 
matrix, the likelihood vector Λ = E:,c ∈Rnw (the components of Λ index 
crack-width bins, not temporal slices) modifies the predictive distribu­
tion over the crack-width bin index i of W2d,t as follows: 

(

)

(

)

P

W2d,t= i|y1:t

∝P

W2d,t= i|y1:t−1

⋅Λi
(11) 

This updated information then propagates backward through the 
factor graph to formulate the node's posterior distribution: 

[∑

]

D,t = 1

πpost

P(Wt= j|Dt)⋅Λj

⋅πprior

D,t
(12) 

Z

j

where Z = ∑

jP(Wt = j)⋅Λj represents the marginal likelihood, or evi­

dence.

To integrate all available observations y1:T across the time horizon, 
backward smoothing is subsequently conducted utilizing the Rauch- 
Tung-Striebel (RTS) algorithm: 

(

)

P

D2d,t+1 = dʹ|y1:T

(

)

(

)

∑

(

)

P

D2d,t|y1:T

= P

D2d,t|y1:t

)⋅P

D2d,t+1 = dʹ|D2d,t

⋅

(

P

D2d,t+1 = dʹ|y1:t

dʹ

(13) 

However, this RTS backward recursion is inherently susceptible to 
numerical 
degeneracy, 
particularly 
when 
the 
denominator 
P

(

)

approaches zero for absorbing or near-absorbing 
states. For instance, in dynamic variables discretized into 18 bins, the 
upper deterioration bins (state indices 15–18) can accumulate a near- 
unity probability under severe loading histories, causing the predicted 

D2d,t+1 = dʹ⃒⃒y1:t

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Node Cluster | Variables | Representation/cardinality |
| --- | --- | --- |
| Static Root | ec, Cs, Dc,ref, dc, | Persistent uncertain parameters represented by |
|  | Ccr, Rc0 | the N = 610 weighted GLP-PSS samples |
| Dynamic | C2d(t), I2d(t), | nw =18 discrete bins per dynamic variable, T = |
| Child | D2d(t), W2d(t) | 18 temporal slices |
| Observation | wobs (t) | nw +1 = 19 outcomes: 18 crack-width bins plus<br>one miss outcome |
| ∫<br>p = p Θ(θ)dθ<br>a,j |  | (9) |
| Ωj |  |  |

## PDF Page 007

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

probabilities of the lower states to drop toward machine epsilon. To 
prevent division-by-zero errors and subsequent probability mass 
leakage, a minimum floor threshold of ϵRTS = 10−10 is applied ele­
mentwise to all predicted marginals prior to initiating the backward 
recursion. The impact of this stabilizing threshold on the final smoothed 
distributions was validated to be well below 10–7 in the l 1 norm, 
thereby ensuring rigorous numerical stability across all inference 
scenarios.

3.3. AI crack-width measurement uncertainty and error characterization

3.3.1. Att-ResUNet crack width quantification
To achieve high-fidelity crack quantification, this study employs the 
Attention-ResNet50-UNet (Att-ResUNet) architecture [62], which is 
specifically optimized for capturing hairline cracks in complex concrete 
textures.

The model couples a ResNet-50 encoder with a skip-connected 
decoder; its core innovation is an Edge-Guided CBAM followed by a 
dedicated edge-attention branch that recovers the directional gradient 
features smoothed by pooling, and it is trained with a hybrid loss 
combining Binary Cross-Entropy (BCE) and Dice terms. The full archi­
tectural equations, the channel-spatial attention map, the edge-gradient 
branch, and the hybrid BCE-Dice loss, are detailed in Appendix B.

Following segmentation, binary masks are converted into physical 
widths using an orientation-invariant skeleton-guided inscribed circle 
algorithm. This geometry-aware pipeline ensures that pixel-level seg­
mentation fidelity translates directly into dimensional measurement 
accuracy, providing the statistical basis for the subsequent Bayesian 
uncertainty characterization.

To illustrate the Att-ResUNet quantification pipeline, Fig. 3 presents 
representative outputs from the 84-image crack-containing calibration 
sample. Across the illustrated damage severities (Fig. 3a-i), the Att- 
ResUNet contours closely follow the reference-mask boundaries, 
allowing the skeleton-guided inscribed-circle procedure to estimate 
widths without obvious overflow beyond the annotated crack region. 
The examples in Fig. 3j-o also show that boundary errors can concen­
trate near crack tips and branching regions in the baseline models, and 
that a similar pixel-scale offset produces a larger relative-width error for 
a hairline crack than for a wider crack. These examples illustrate why 
width scale and morphology can act as covariates of measurement error. 
Accordingly, the pooled error density used below should be interpreted 
as a distribution marginal over the crack patterns represented in the 
calibration sample. A materially different crack population should be 
audited before the calibrated observation model is reused.

3.3.2. Relative error characterization
Let wgt denote the ground-truth crack width (pixels) and ̂w the AI 
prediction. The relative error is: 

r =̂ w −wgt

,
r ∈(−1, +∞)
(14) 

wgt

The image-level held-out test set initially contained 85 annotated 
images sampled from the merged DeepCrack and NCCD-PF data 
described in [62,63]; none was used for model training or validation. 
One all-background image contained no crack and produced zero out­
puts for all three models. Because relative width error is undefined when 
the reference width is zero, that image was excluded from width-error 
calibration, leaving 84 crack-containing image samples. Reference 
widths were computed from the human-annotated masks using the same 
maximum-inscribed-circle procedure applied to the predicted masks. 
The resulting statistics are therefore mask-referenced, image-level cali­
bration results for the evaluated data and model settings.

Finite-calibration uncertainty was evaluated by non-parametric 
resampling of the 84 image records with replacement (10,000 resam­
ples). For each model, percentile intervals were computed for the 

Fig. 3. Comprehensive visual comparison of the crack width quantification 
pipeline across three AI models: 
(a-c) raw concrete surface images containing hairline, moderate, and wide 
cracks; 
(d-f) corresponding Att-ResUNet segmentation masks with skeletonized cen­
terlines; 
(g-i) Att-ResUNet width measurements via skeleton-guided inscribed circles; 
(j-l) comparative UNet results; and 
(m-o) FCN results on the same images. (Note the severe boundary over- 
segmentation in baseline models, particularly in complex regions, which arti­
ficially inflates width estimates and generates the heavy-tailed error distribu­
tions analyzed in Section 3.3.2).

relative-error mean μr and sample standard deviation σr. The observed 
tail proportion retained the Table 2 definition |r| > 1 and was accom­
panied by an exact Clopper-Pearson binomial interval. This image-level 
analysis evaluates stability to the finite calibration sample without 
extrapolating beyond the observed errors.

The error distribution estimated in this study is conditional on the 
evaluated AI model, its training and inference settings, and the cali­
bration domain; it is not a universal property of the network 

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Table 2 
Summary of relative error characterization and performance metrics for the 
evaluated crack width quantification models.

Model
μr
σr
MAE (px)
R2
Outliers (|r| > 1)

FCN
+0.422
0.955
10.0
−1.18
13 (15.5%)
UNet
+0.591
1.387
12.6
−3.71
13 (15.5%)
Att-ResUNet
+0.069
0.193
2.3
0.93
1 (1.2%)

architecture. Transfer to a materially different imaging condition or 
crack population therefore requires a representative audit and recali­
bration when a relevant shift in bias, dispersion, or observed tail 
behavior is detected. Reference annotations or measurements are 
needed for initial calibration and periodic audit, rather than for every 
routine inspection image. Once calibrated, subsequent AI observations 
can be assimilated without image-by-image manual labeling. Because 
this recalibration updates the observation interface, E = P(wobs | W2d), 
the physics-based deterioration DBN can be retained unless the physical 
domain itself changes.

The estimated parameters across the evaluated models are summa­
rized in Table 2. The Att-ResUNet achieves a low systematic bias (̂μr = +

0.069), indicating near-zero average overestimation, compared to FCN's 
+42.2% and UNet's +59.1% systematic overwidth bias. The dispersion 
parameter ̂ σr spans nearly an order of magnitude from 0.193 (Att- 
ResUNet) to 1.387 (UNet), which directly governs the downstream 
emission matrix structure.

The bootstrap analysis further quantifies the sensitivity of the esti­
mated error statistics to the finite calibration sample. Based on 10,000 
image-level resamples, the 95% percentile intervals of σrare 
0.640–1.228 for FCN, 0.893–1.779 for UNet, and 0.131–0.260 for Att- 
ResUNet. 
The 
corresponding 
intervals 
of μrare 
0.235–0.634, 
0.319–0.903, and 0.030–0.112, respectively. The exact 95% Clopper- 
Pearson intervals for the observed tail proportion P(|r| > 1) are 
8.5–25.0% for FCN, 8.5–25.0% for UNet, and 0.03–6.46% for Att- 
ResUNet. Under calibration-sample resampling, the Att-ResUNet 
dispersion interval remains below the empirical σr ≈0.3 boundary 
identified for the present DBN configuration, whereas the FCN and UNet 
intervals remain above it. These intervals quantify finite-sample un­
certainty in the observed calibration data and are not used to extrapolate 
probabilities of unobserved extreme-tail events.

All three models formally reject the Shapiro-Wilk normality test (p <
7.33× 10–8). As illustrated by the 1D empirical distributions in Fig. 4, 
the heavy right-skewed tails of the FCN and UNet error distributions are 
driven by extreme positive outliers. By contrast, the Att-ResUNet’s 
minimal outlier rate (1.2%) demonstrates that its Edge-Guided attention 
modules effectively suppress boundary localization failures, yielding a 
much tighter measurement distribution. However, formal rejection of 
normality across all models explicitly motivates the non-parametric KDE 
approach developed in Section 3.4. The observed extreme errors further 

motivate a non-parametric representation because a symmetric 
Gaussian approximation cannot adequately reproduce the empirically 
observed skewness and heavy tails.

3.4. Soft-evidence and dual emission-matrix formulation

While conventional inspection models often assume Gaussian mea­
surement errors for mathematical convenience, the Shapiro-Wilk tests 
explicitly reject the assumption of strict normality for all three structural 
AI models (FCN, UNet, and Att-ResUNet). To systematically evaluate the 
informational impact of this assumption, two distinct soft evidence 
modeling approaches are considered and compared in this section: a 
parametric baseline and a robust non-parametric formulation.

3.4.1. Parametric baseline: truncated normal approximation
Although structurally imperfect, a truncated normal distribution 
remains a pragmatic engineering baseline. It is employed to ensure the 
modeled AI observation ̂wmm remains physically non-negative (̂wmm≥0). 
Given a true crack width wtrue, the AI-predicted observation follows: 

wmm|wtrue ∼T N (wtrue(1 + μr), |wtrue⋅σr|; a = 0)
(15) 

where the location parameter μobs=wtrue (1+μr) incorporates the AI 
model's systematic bias, and the scale parameter σobs=|wtrue⋅σr| captures 
width-dependent measurement noise. The PDF is defined as: 

(

)

1
σobs ϕ

x−μobs

σobs

fTN(x; μobs, σobs, 0) =

1 −Φ
(

),
x ≥0
(16) 

−μobs

σobs

where ϕ(⋅) and Φ(⋅) are the standard normal PDF and CDF.

Three structural deficiencies invalidate the truncated-normal emis­
sion matrix formulation. Regarding probability leakage, the width- 
proportional scale (σobs=w⋅σr) combined with high σr values (0.955 for 
FCN, 1.387 for UNet) flattens the likelihood function over the 18 state 
bins. This collapses diagonal dominance, dropping the mean diagonal 
probability to 0.092 and 0.081 versus 0.262 for Att-ResUNet, and de­
generates the likelihood vector Λ into a near-constant that prompts 
negative information updates. Furthermore, an over-confidence paradox 
arises because the symmetric Gaussian cannot accommodate the 
genuine right-skew of AI errors, leading to either diagonal over- 
concentration or severe under-weighting of heavy tails. Shapiro-Wilk 
tests formally confirm this phenotypic mismatch by rejecting 
normality across all models (p < 7.33 × 10–8). Collectively, these factors 
form an analytical failure path extending from heavy tails to likelihood 
degeneration and posterior entropy inflation, which is resolved by the 
non-parametric approach developed in Section 3.4.2.

Fig. 4. 1D empirical relative error distributions with KDE and Gaussian fits for three AI models: (a) FCN; (b) UNet; and (c) Att-ResUNet. (The robust IQR-based KDE 
faithfully captures the heavy-tailed asymmetry ignored by parametric Gaussian assumptions).

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Model | μr | σr | MAE (px) | R2 | Outliers (\|r\| &gt; 1) |
| --- | --- | --- | --- | --- | --- |
| FCN | +0.422 | 0.955 | 10.0 | − 1.18 | 13 (15.5%) |
| UNet | +0.591 | 1.387 | 12.6 | − 3.71 | 13 (15.5%) |
| Att-ResUNet | +0.069 | 0.193 | 2.3 | 0.93 | 1 (1.2%) |

## PDF Page 009

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

3.4.2. Non-parametric modeling: robust kernel density estimation (KDE)
To overcome the limitations of the Gaussian assumption, which 
smooths over multimodality and systematically underestimates heavy- 
tailed catastrophic errors (as observed for the baseline FCN model), a 
non-parametric soft-evidence formulation was proposed using Kernel 
Density Estimation (KDE).

To enforce the fundamental physical constraint that ̂wmm ≥0 (which 
corresponds to r≥−1), a reflection boundary strategy is implemented at 
r=−1. The empirical relative errors ri are augmented with their sym­
metric reflections −2-ri, and the probability density function is evalu­
ated using a Gaussian kernel: 

(

(

)2

)

f KDE(r) =
1
Nbh

∑
Nb

1
2π
√
exp

r −r∗

i

,
r ≥−1
(17) 

−

2h2

i=1

i comprises the combined datasets (original and reflected) and 
Nb=2N. Standard KDE bandwidth (h) estimators (e.g., Scott's or Silver­
man's rule) rely on the sample standard deviation. However, as 
demonstrated in Table 2, the crack-width prediction errors of the AI/CV 
models often contain extreme outliers (e.g., FCN/UNet), which artifi­
cially inflate the standard deviation, leading to excessive smoothing that 
destroys the sharp central peaks characteristic of high-precision models 
like Att-ResUNet. To resolve this, a robust interquartile range (IQR) 
bandwidth selector is applied: 

where r∗

(̂

)

σr, IQRr

h = 0.9 × min

× N−0.2
(18) 

1.349

This IQR-based robust bandwidth selector follows Silverman's Rule B 
[64], adapted to use min(̂σr, IQRr /1.349) as the scale estimator in place 
of the raw standard deviation. This choice is motivated by its resistance 
to outlier-inflated standard deviations known as the failure mode of 
Scott's rule and the standard Silverman rule for the heavy-tailed distri­
butions [65] observed in FCN and UNet error profiles (Table 2, outlier 
rates 15.5%). The Sheather-Jones [66] plug-in selector was also evalu­
ated but produced bandwidth values 2.3× larger for FCN due to its 
sensitivity to the density curvature estimate in the heavy tails, which 
artificially smoothed the central peak. The IQR-based formulation was 
therefore selected as the primary bandwidth estimator for all three 
models.

3.4.3. Probability of detection
Not every true crack is detected by the AI system. The Probability of 
Detection (PoD) models the likelihood that the AI successfully identifies 
a crack of width w. Following established probabilistic reliability 
frameworks for non-destructive examination [42], an exponential PoD 
model is adopted: 

Pdet(w) = 1 −e−λ⋅w, λ = 15mm−1
(19) 

This formulation captures that Pdet → 0 as w → 0, and Pdet → 1 for 
w≫1/λ ≈0.067 mm. The high λ value reflects the strong detection 
capability of modern deep learning models under controlled imaging 
conditions. The exponential PoD model and λ=15 mm-1 parameteriza­
tion, widely used in established non-destructive testing (NDT) reliability 
frameworks [14,47], are adopted here as a conservative engineering 
baseline for visual AI crack detection. This value ensures Pdet > 0.99 for 
cracks ≥0.5 mm, consistent with the empirical detection rates reported 
for UAV-based deep learning inspection under controlled conditions 
[23,25]. Calibration of PoD parameters against field deployment sta­
tistics covering varying illumination, surface moisture, and camera 
standoff distance, is identified as a priority for future work.

3.4.4. Dual-formulation emission matrix construction
The emission matrix, denoted as E ∈Rnw×(nw+1), encodes the likeli­
hood mapping from the hidden crack-width bins wi to the observed 
crack-width bins plus the miss outcome. To systematically evaluate the 

impact of the error distribution formulation, a dual emission-matrix 
formulation, two parallel emission matrices (EGauss and EKDE), is con­
structed based on the parametric and non-parametric density models 
defined in Sections 3.4.1–3.4.2. The term dual used in the keywords 
refers specifically to this pair of parallel parametric/non-parametric 
constructions.

Under the classical Gaussian assumption, the matrix elements are 
obtained by integrating the truncated normal PDF over the discrete 
observation boundaries [bj, bj+1]: 

⎧
⎨

∫bj+1

Pdet(wi)⋅

fTN(ξ;wi(1 + μr), |wiσr|, 0)dξ,
j = 1, …, nw

EGauss,ij =

bj

⎩

1 −Pdet(wi),
j = nw + 1(miss)

(20) 

Under the proposed robust data-driven formulation, the matrix ele­
ments are derived by integrating the KDE mapping. A Jacobian factor of 
1/wi is introduced to transform the relative error domain back into the 
absolute physical dimension: 

⎧
⎪
⎨

∫bj+1

(ξ −wi

)

1
wi

Pdet(wi)⋅

f KDE

dξ,
j = 1, …, nw

wi

EKDE,ij =

(21) 

bj

⎪
⎩

1 −Pdet(wi),
j = nw + 1(miss)

For any specific visual observation bin j, the corresponding soft- 
evidence likelihood vector is extracted as the j-th column of the emis­
sion matrix: 

Λ = E:,j ∈Rnw
(22) 

The nw entries of Λ are likelihood values over the hidden crack-width 
bins of W2d; they do not index time slices. In component form, 
Λi = P(ωobs = j|W2d = i) for crack-width bin i = 1,…,nw.

The explicit observation child wobs in Fig. 2 is therefore a graphical 
representation of the AI measurement process, not an additional dete­
rioration state. Computationally, conditioning on wobs = j is equivalent 
to attaching the likelihood vector Λ=E:,j directly to the hidden crack- 
width node W2d. In this study, W2d is the only dynamic state that re­
ceives AI soft evidence; the linked durability states (C2d, I2d, and D2d) are 
updated indirectly through the physical arcs of the DBN.

All quantities passed to the DBN are discrete. The crack-width sup­
port [0, Ubw] = [0, 0.6] mm is divided by bin edges bj = jΔw (j = 0,…, 
nw), with nw = 18 and Δw=0.0333 mm. A continuous AI reading wobs is 
not used as a real-valued DBN node; it is first assigned to the zero-based 
observation column j satisfying bj ≤wobs <bj+1, with the upper endpoint 
wobs=Ubw clipped to the final column. The corresponding column Λ =
E:,j is then used as the soft-evidence likelihood vector. Thus, the illus­
trative observations map to wobs=0.1 mm → column 3 (bin 
[0.100,0.133) mm, center 0.117 mm), wobs =0.3 mm → column 9 (bin 
[0.300,0.333) mm, center 0.317 mm), and wobs=0.6 mm → column 17 
(final bin, center 0.583 mm). The model is therefore a standard discrete 
DBN, and no real-valued-node extension is required.

As will be demonstrated in Section 5.1, the non-parametric formu­
lation EKDE rigorously maintains the sharp detection quality character­
istic of sophisticated attention networks by preserving diagonal 
dominance. Concurrently, it accurately accounts for the heavier-than- 
Gaussian error tails inherent in baseline networks, thereby reducing 
non-physical probability leakage across the discretized crack-width 
observation states.

The downstream posterior quality is assessed using four comple­
mentary metrics, KL divergence, IG, exceedance probability, and the 
precision dividend ratio (PDR), whose definitions and interpretations 
are summarized in Table 3. In this study, IG is evaluated at the inspec­
tion time slice tinsp as the difference between the prior and posterior 
entropy (i.e., IG= Hprior - Hpost). This single-time-slice IG evaluation is a 
metric-evaluation choice not a change to the two-slice DBN template in 
Fig. 2 or the static-root/dynamic-child node structure in Table 1. It is 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Table 3 
Definitions and interpretations of quantitative assessment metrics.

Metric
Definition
Interpretation

∑

KL divergence
DKL =

ipiln(pi /qi)
Posterior deviation from ideal

( πprior

)

Information gain
IG = H

Uncertainty reduction per 
inspection

−

( πpost

)

H

∑

Exceedance prob.
Pexc =

i>kπi
Risk of exceeding damage 
threshold
Precision dividend 

PDR = IGAtt/IGFCN
Relative value of upgrading AI

ratio

used here to capture the instantaneous, decision-informing value of a 
given inspection without diluting the metric by uninspected time slices, 
where the prior and posterior distributions naturally remain identical.

4. Illustrative example: experimental design

The factorial experimental design evaluates a comprehensive com­
bination of operational parameters. The construction of the transition 
CPT follows the GLP-PSS histogram-binning procedure delineated in 
Section 3.2, while the observation CPT is defined by the emission matrix 
detailed in Section 3.4. During the inference phase, a complete forward- 
backward smoothing protocol is executed for each scenario to compute 
the posterior marginal distributions. To optimize computational effi­
ciency, these inference workloads are parallelized across concurrent 
processing cores. The scenario assembly, matrix construction, and nu­
merical post-processing routines were implemented in Python utilizing 
standard scientific libraries (e.g., NumPy, SciPy, pandas, and Matplot­
lib), whereas the core durability DBN state updates were executed via a 
dedicated, in-house forward-filtering and Rauch-Tung-Striebel (RTS) 
smoothing algorithm.

The validation profile models simulated marine-exposed RC beams 
(200 × 400 mm cross-section, 25 mm concrete cover) located on the 
Yellow Sea coast. The random variables governing this deterioration 
path are categorized in Table 4. To anchor the validation in verified 
structural reliability parameters rather than uncalibrated field inputs, 
coastal-exposure parameters are derived from previous studies [53–55,
61]. Structural interventions are triggered when the posterior exceed­
ance probability Pexc reaches a critical threshold of 0.50, allowing a 
controlled analysis of how alternative AI emission formulations modify 
maintenance timelines.

As detailed in Table 5, a systematic 5 × 4 × 4 evaluation matrix 
generates 80 parametric cases by intersecting three operational di­
mensions: five discrete time horizons (3, 12, 21, 30, 39 yr) spanning the 
full lifecycle of chloride ingress; four observation states (0.1, 0.3, 0.6 
mm, and a Miss event); and four AI detection paradigms. Among these, 

Table 4 
Statistical distributions and parameters for the structural and environmental 
variables.

Parameter (Unit)
Distribution 
Type

Param 1 
(μ / Lower 
Bound)

Param 2 
(COV / Upper 
Bound)

Climate characteristic 

Uniform
0
3.5

value ( ◦C)

Surface Chloride (wt% of 

Gaussian
0.65
0.1

cement)

Diffusion Coefficient 

Lognormal
1.6
0.1

(10–11m²/s)

Cover Thickness (mm)
Gaussian
25
0.05
Critical Threshold (wt% 

Lognormal
0.4
0.1

of cement)

Resistivity (kΩ)
Lognormal
25
0.1

Note: For the Uniform distribution, Param 1 and Param 2 represent the lower 
and upper bounds, respectively. For the Gaussian and Lognormal distributions, 
they represent the mean (μ) and the coefficient of variation (COV).

Table 5 
Systematic evaluation matrix for the multi-scenario IG analysis.

Dimension
Levels
Values

Inspection year
5
3, 12, 21, 30, 39 yr
Observation type
4
0.1 mm, 0.3 mm, 0.6 mm, Miss
AI model
4
Perfect, FCN, UNet, Att-ResUNet
Total cases
80
5 × 4 × 4

the perfect sensor baseline serves as an idealized reference parameter­
ized by an identity mapping over positive crack states and a zero-mass 
miss vector. This baseline bounds the maximum attainable IG and pos­
terior fidelity, whereas its unique degeneracy during non-detection 
events is sequestered from the operational error profiles of the deploy­
able convolutional neural networks.

5. Results

5.1. Empirical evaluation of soft evidence construction: Gaussian vs non- 
parametric KDE

As established in Section 3.3.2, all evaluated AI models exhibit non- 
Gaussian error distributions with architecture-dependent bias, disper­
sion, and tail behavior. These continuous error distributions systemati­
cally distort the construction of the discrete soft-evidence likelihood 
vectors if modeled parametrically. To evaluate the impact of the emis­
sion matrix formulation, Table 6 quantifies the structural differences 
between the classical Gaussian assumption and the proposed non- 
parametric KDE approach across key matrix properties.

As demonstrated in Table 6, the robust KDE formulation substan­
tially improves the mathematical structure of the emission matrices for 
all models. For the highly precise Att-ResUNet, KDE sharpens the like­
lihood vectors by amplifying diagonal dominance by 37% and reducing 
row entropy. This precisely captures its leptokurtic error distribution, 
ensuring that physical measurement fidelity translates directly into 
high-confidence Bayesian soft evidence.

For the baseline FCN and UNet models, the non-parametric approach 
yields a different but equally important effect. While the Gaussian 
approximation artificially diffuses their error profiles, KDE significantly 
boosts their diagonal dominance (+108% for FCN; +158% for UNet), 
recovering hidden discriminative power previously obscured by para­
metric smoothing. Simultaneously, KDE correctly maintains their 
inherently high row entropy and elevated off-diagonal mass. This 
rigorously encodes their heavy-tailed outlier structure verified physi­
cally in the previous visual diagnostics, preventing the generation of 
deceptively clean but physically invalid emission matrices.

With the probability leakage mitigated, the resulting absolute KDE 
emission matrices (EKDE) are visualized in Fig. 5. The Att-ResUNet re­
alizes strict diagonal dominance, concentrating probability mass strictly 
along the physical truth diagonal. Conversely, the FCN's emission matrix 
visibly exposes its severe measurement dispersion, producing near- 
uniform rows for wider cracks that flatten likelihood vectors and 
fundamentally blunt structural IG.

Table 6 
Emission matrix quality metrics: Parametric Gaussian vs. Non-parametric KDE 
formulations.

Metric
Formulation
FCN
UNet
Att- 
ResUNet

Diagonal 

Gaussian
0.092
0.080
0.261

Dominance

(mean 

0.357 
(+37%)
Row Entropy
Gaussian
2.02
1.90
1.64
(mean, nats)
KDE
1.98 (−2%)
1.88 (−1%)
1.49 (−9%)
Max off-diagonal
Gaussian
0.71
0.75
0.58
Probability
KDE
0.58 (−18%)
0.61 (−18%)
0.57 (−2%)

KDE
0.191 
(+108%)

0.206 
(+158%)

probability)

10 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Metric | Definition | Interpretation |
| --- | --- | --- |
| KL divergence | ∑<br>DKL = ipiln(pi /qi) | Posterior deviation from ideal |
| Information gain | ( )<br>IG = Hπprior − | Uncertainty reduction per |
|  | ( )<br>Hπpost | inspection |
| Exceedance prob. | ∑<br>Pexc = i&gt;kπi | Risk of exceeding damage<br>threshold |
| Precision dividend | PDR = IGAtt/IGFCN | Relative value of upgrading AI |
| ratio |  |  |

### Detected grid for Table 4

| Parameter (Unit) | Distribution | Param 1 | Param 2 |
| --- | --- | --- | --- |
|  | Type | (μ / Lower | (COV / Upper |
|  |  | Bound) | Bound) |
| Climate characteristic | Uniform | 0 | 3.5 |
| value ( ◦C) |  |  |  |
| Surface Chloride (wt% of | Gaussian | 0.65 | 0.1 |
| cement)<br>Diffusion Coefficient<br>(10–11m²/s) | Lognormal | 1.6 | 0.1 |
| Cover Thickness (mm) | Gaussian | 25 | 0.05 |
| Critical Threshold (wt% | Lognormal | 0.4 | 0.1 |
| of cement) |  |  |  |
| Resistivity (kΩ) | Lognormal | 25 | 0.1 |

### Detected grid for Table 5

| Dimension | Levels | Values |
| --- | --- | --- |
| Inspection year | 5 | 3, 12, 21, 30, 39 yr |
| Observation type | 4 | 0.1 mm, 0.3 mm, 0.6 mm, Miss |
| AI model | 4 | Perfect, FCN, UNet, Att-ResUNet |
| Total cases | 80 | 5 × 4 × 4 |

### Detected grid for Table 6

| Metric | Formulation | FCN | UNet | Att- |
| --- | --- | --- | --- | --- |
|  |  |  |  | ResUNet |
| Diagonal | Gaussian | 0.092 | 0.080 | 0.261 |
| Dominance |  |  |  |  |
| (mean | KDE | 0.191 | 0.206 | 0.357 |
| probability) |  | (+108%) | (+158%) | (+37%) |
| Row Entropy | Gaussian | 2.02 | 1.90 | 1.64 |
| (mean, nats)<br>Max off-diagonal<br>Probability | KDE<br>Gaussian<br>KDE | 1.98 (− 2%)<br>0.71<br>0.58 (− 18%) | 1.88 (− 1%)<br>0.75<br>0.61 (− 18%) | 1.49 (− 9%)<br>0.58<br>0.57 (− 2%) |

## PDF Page 011

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 5. Observation CPT/emission matrix heatmaps, E=P(wobs∣W2d), for the evaluated structural AI models: (a) FCN; (b) UNet; and (c) Att-ResUNet.
Note: Rows correspond to the hidden crack-width state bins of W2d; columns 0–17 correspond to discretized crack-width observations, and the final column cor­
responds to non-detection ("miss").

5.2. KL divergence analysis of posterior fidelity

The structural properties of the emission matrices evaluated in 
Section 5.1 act as the direct causal mechanism for deviations in down­
stream Bayesian inference. To rigorously quantify how AI measurement 
dispersion distorts the updated structural state, Fig. 6 presents the 
Kullback-Leibler (KL) divergence between the posterior distributions 
generated by the evaluated AI models and an ideal "perfect sensor" 
baseline across the service life.

The Att-ResUNet maintains a KL divergence approaching zero across 
all evaluated scenarios (e.g., DKL = 1.11×10–4 nats at t = 21 yr for 
wobs=0.1 mm), demonstrating near-ideal posterior fidelity. This 
remarkably low divergence confirms that the tight error distribution (̂σr 

= 0.193) achieved by the Edge-Guided CBAM attention modules 
translates directly into a diagonally dominant emission matrix, fully 
preserving the discriminative power of the soft evidence.

Conversely, the baseline FCN yields DKL values that are 3 to 4 orders 
of magnitude higher (e.g., DKL = 1.64 nats at t = 21 yr for wobs=0.3 mm), 
representing a severe distortion of the dynamic deterioration assess­
ment. The standard UNet occupies an intermediate performance tier, 

though its divergence remains closer to that of the FCN than the Att- 
ResUNet, reflecting architectural similarities in their limited boundary 
detection capabilities.

Furthermore, the KL divergence exhibits a pronounced temporal 
dependency. For the baseline models, DKL peaks around t = 30 yr, which 
coincides precisely with the structure's active transition into the corro­
sion propagation phase, i.e., the period characterized by the highest 
physical uncertainty. At this critical juncture, the performance disparity 
between the AI models is maximally amplified, highlighting the neces­
sity for advanced architectures exactly when accurate inspection data is 
most vital for decision-making.

5.3. Information gain and detrimental inspection

The IG analysis (Fig. 7) across the evaluation matrix reveals the Att- 
ResUNet consistently yields positive IG across all valid scenarios, 
peaking at t = 21 yr, owing to its tight error distribution. Under the 
Gaussian emission assumption (Fig. 7a-c), FCN produces IG < 0 in 10% 
of scenarios (2/20: t = 3 yr/wobs=0.3 mm and t = 12 yr/wobs=0.6 mm), 
and UNet in 5% of scenarios (1/20: t = 3 yr/wobs=0.3 mm), due to 

Fig. 6. KL divergence heatmap (log10 scale) across inspection years and observed crack widths for three AI models: (a) FCN; (b) UNet; and (c) Att-ResUNet (The 
displayed years are 12, 21, 30, and 39 yr; the t = 3 yr cases are omitted from this KL panel because the near-zero early-life prior produces little discriminative 
posterior difference across sensors.).

11 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 7. IG heatmaps across the full scenario evaluation matrix: 
(a-c) Parametric Gaussian emission of FCN, UNet, and Att-ResUNet; and 
(d-f) Non-parametric KDE emission of FCN, UNet, and Att-ResUNet.

probability leakage into physically implausible states caused by their 
large error dispersions. Under the proposed KDE-based soft-evidence 
formulation (Fig. 7d-f), detrimental inspection is substantially reduced 
and confined exclusively to physically near-incompatible bins (wobs=0.6 
mm at early inspection years), where the observed crack width lies at the 
outer boundary of the prior support. The KDE formulation mitigates 
artificial information dilution by faithfully preserving the sharp, asym­
metric structure of the AI error distribution, ensuring that the sensor 
contributes meaningful information to the posterior rather than noise. 
Detrimental inspection occurs whenever H(πpost)>H(πprior), i.e., when 
the soft evidence increases rather than decreases posterior entropy (from 
Eqs.(1)-(2)).

Detrimental inspections are fundamentally driven by two coupled 
mechanisms: systematic bias (|μr| ≫ 0), which misdirects the likelihood 
vector Λ away from the true state, and large dispersion (σr ≫ 0), which 
flattens Λ toward uniformity and degenerates the Bayesian update. 
Under conventional Gaussian assumptions, baseline models suffer from 
both defects, yielding detrimental inspection rates of 10% for FCN and 
5% for UNet. For instance, FCN's bias (μr = 0.422) erroneously shifts a 
0.3 mm physical observation to a likelihood peak near 0.43 mm, pro­
ducing a systematically displaced posterior. In contrast, the high- 
precision Att-ResUNet effectively prevents detrimental inspections. 
The proposed KDE formulation neutralizes the dispersion-driven failure 
mode: the Gaussian model's detrimental inspections at moderate ob­
servations (wobs = 0.3 mm) are eliminated by the KDE formulation, since 
the faithful non-parametric likelihood no longer smears probability into 
implausible states. The residual negative-IG cases under KDE are 
confined to the extreme observation wobs = 0.6 mm at early-to-mid ages, 
where a severe crack reading is in genuine physical tension with the 
prior support. These residual cases reflect a prior-observation boundary 
conflict rather than a dispersion artifact, appearing only at this physical 
boundary.

5.3.1. Prior-observation incompatibility
As previewed in Section 3.1, two physical conditions can produce IG 
< 0 independently of AI model quality. These are now formally 

characterized. Two specific operational scenarios warrant targeted 
explanation due to their unique interactions with the Bayesian updating 
process: 

(1) Case I: Early-stage inspection (t = 3 yr) across all observation 

categories. At the earliest inspection year (t = 3 yr), the physics- 
based DBN prior is overwhelmingly concentrated near a corro­
sion depth of zero. At this stage, the structure is essentially newly 
constructed, and chloride ingress has barely initiated. Conse­
quently, the limited entropy-reduction headroom under this 
highly concentrated early prior intrinsically constrains the 
physical credibility of any crack reading. This sets up a prior- 
observation incompatibility (POI) rooted in physical deteriora­
tion timing. The POI alone, however, is not detrimental: a faithful 
Perfect or sharp Att-ResUNet sensor still extracts positive infor­
mation from a 0.3 mm reading at t = 3 yr (IG ≈+0.41 nats). It is 
only the broad, biased FCN/UNet emission that inverts this prior- 
observation conflict into an entropy-increasing, detrimental up­
date (IG = −0.26 and −0.04 nats, respectively). The t = 3 yr/ 
wobs=0.3 mm cases are therefore retained in the detrimental- 
inspection count as genuinely AI-attributable failures.
(2) Case II: Severe cracking (wobs = 0.6 mm) at intermediate-to-late 

inspection years. A severe crack width reading of 0.6 mm exists in 
log-likelihood tension with the mid-life DBN marginals, which 
are typically concentrated around moderate crack widths 
(0.1–0.4 mm). The resulting Bayesian update forcefully pushes 
the probability mass of the dynamic node D2d toward the upper 
tail of the distribution. The single-slice IG evaluated at the in­
spection year on D2d remains non-negative for the Perfect sensor 
model across the timeframe of t = 21 to 39 years.

However, at t = 21 yr, the Att-ResUNet can exhibit slightly negative 
IG (IGAtt ≈−0.09 nats), whereas both the Perfect sensor and the FCN 
models remain positive (IGPerfect ≈0.08 nats; IGFCN ≈0.16 nats). This 
counter-intuitive ordering stems from the entropy landscape under 
prior-observation incompatibility: a sharp Att-ResUNet likelihood 

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

concentrated near wobs=0.6 mm pulls the posterior toward a tail region 
where the mid-life prior carries little mass, whereas FCN's diffuse like­
lihood spreads probability across states that partly overlap the prior. 
Thus, a more precise but surprising likelihood can locally increase 
posterior entropy more than a noisier, partially compatible likelihood. 
By t = 30 yr, physical deterioration has progressed sufficiently such that 
the same 0.6 mm observation yields positive IG across all three models 
(IGPerfect ≈1.23 nats; IGAtt ≈0.80 nats; IGFCN ≈0.41 nats).

5.3.2. Positive information gain for "Miss" observations
Notably, a "Miss" (non-detection) observation consistently yields a 
strongly positive IG (1.09–1.61 nats between t = 12 and 39 years), 
frequently exceeding the informational value of many positive crack- 
width observations. This occurs because of the mathematical structure 
of the likelihood vector for a non-detection event. Derived from Eq.(20), 
when the observation bin corresponds to a miss (j = nw + 1), the like­
lihood column is formulated as: 

(

1 −e−λwi)
= e−λwi
(23) 

Λmiss

i
= 1 −Pdet(wi) = 1 −

This equation defines a strictly monotonically decreasing function 
with respect to the true physical crack width, wi. Specifically, a non- 
detection event is highly probable for infinitesimally small cracks (as 
w→0, Λmiss→1) and is virtually impossible for macroscopic cracks (for 
instance, at w = 0.6 mm, Λmiss = e−9 ≈1.2 × 10−4).

Because this miss likelihood depends only on the shared PoD 
parameter λ and the true crack-width state wi, the miss column is the 
same for FCN, UNet, and Att-ResUNet; the model-specific emission dif­
ferences enter only through the positive crack-width observation 
columns.

Consequently, the Bayesian update forcefully downweights the 
probabilities of all high-crack-width states while proportionately 
upweights the near-zero-crack-width states. This mechanism acts as 
highly potent negative evidence. When applied to the diffuse mid-phase 
prior of the dynamic Bayesian network, which inherently spans a 
broad spectrum of possible deterioration states, this negative evidence 
dramatically concentrates the posterior probability mass toward the 
lower boundary of the state space. This underlying probabilistic mech­
anism explains why a non-detection serves as a highly informative in­
spection outcome in durability assessments, particularly after year 12, 
when the predictive prior has naturally dispersed across a wide range of 
potential states.

5.4. Critical precision threshold

The relationship between AI model precision (specifically, the mea­
surement dispersion σr) and IG is systematically mapped in Fig. 8, 
revealing a distinct critical threshold near σr ≈0.3.

To establish a measurable and actionable deployment-guidance 
boundary, the analysis presented in this section is conducted under 
the parametric (Gaussian) emission assumption. This assumption 
currently dominates existing SHM literature [2,6,14]. Conducting this 
framework-specific analysis isolates the fundamental structural prop­
erty of the σr threshold, independent of the KDE remedial framework 
proposed in Section 3.4.2. As demonstrated in Section 5.3, the robust 
KDE formulation suppresses the parametric probability-leakage 
responsible for the majority of detrimental inspections under the 
Gaussian assumption, leaving only a small residual of physically 
grounded cases at the extreme over-confidence boundary (wobs = 0.6 
mm). Within the present dynamic-node bin discretization and observa­
tion range, the σr < 0.3 criterion provides a practical precision boundary 
below which the observation model is expected to deliver a meaning­
fully informative Bayesian update relative to the physics-based prior. 
For other discretization or observation ranges, the numerical value 
should be recomputed from the closed-form relation below.

The empirical threshold σr≈0.3 can be understood through an 
idealized single-bin analysis. Consider the crack-width variable dis­
cretized into nw=18 bins, with a reference scenario where the prior over 
the crack-width bin index is a broad Gaussian-like distribution centered 
at bin k0 with half-width η bins. For a single correct observation at bin k0, 
under the idealized case where both the prior and likelihood can be 
approximated as truncated Gaussians, the effective width of the likeli­
hood becomes: 

σ ≈σr⋅wobs

Δw
(24) 

where Δw = Ubw/nw is the crack-width bin width. At the critical 
dispersion σ∗

r , the IG exactly equals zero, i.e., Hpost = Hprior. In the limit 
where the likelihood approaches uniformity (σ≫
nw
√
), the posterior 
entropy approaches the maximum ln(nw) from below or above 
depending on the prior's concentration. Setting Hpost=Hprior and 
approximating both prior and likelihood as truncated Gaussians: 

r ≈Δw
nw
√

1

2ln(nw/e)
√
(25) 

σ∗

wobs

Fig. 8. IG versus measurement dispersion (σr) across all evaluated scenarios.
Note: A critical threshold at σr = 0.3 (vertical dashed line) cleanly demarcates the beneficial (green) and detrimental (red) inspection regimes. The three evaluated AI 
models are annotated at their characteristic σr values.

13 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

For the nominal scenario (Δw = 0.6/18 = 0.033 mm, nw = 18, wobs =
0.3 mm): 

r ≈
0.033 ×
18
√

0.3 ×
2ln(18/e)
√
≈0.24
(26) 

σ∗

r ≈0.24 is in reasonable agreement with 
the empirically observed threshold of ≈0.3 (~25% discrepancy), 
attributable to the non-uniform prior distributions at different time sli­
ces, the KDE's non-Gaussian tail structure not captured in the truncated 
Gaussian approximation, and the simplification of treating the prior as a 
single truncated Gaussian rather than the time-evolving multi-modal 
distribution used in practice.

The analytically predicted σ∗

This derivation confirms that the threshold is governed by the crack- 
width/observation-interface discretization and observation range, not 
by an arbitrary empirical cutoff or by a single global DBN state count. In 
the closed form, the relevant bin count is nw, the crack-width/ 
observation bin count that defines the likelihood vector. Holding the 
crack-width range Ubw fixed so that Δw = Ubw/nw, the closed form re­
duces to σ∗

r ≈
Ubw
wobs
nw
√⋅
1
2ln(nw/e)
√
, which decreases as the discretization is 

refined (larger nw, smaller bin width). A finer crack-width/observation 
discretization therefore requires a more precise sensor to remain bene­
ficial, whereas a coarser discretization relaxes the requirement and 
tolerates noisier sensors. The sensitivity of this threshold, and of the IG 
itself, to the discretization nw is examined quantitatively in Section 6.2. 
Table 7 summarizes the relations between these thresholds and the 
evaluated architecture.

5.5. Posterior trajectory and exceedance probability

To illustrate the detailed node-to-node propagation of AI measure­
ment uncertainty across the physical causal chain, Fig. 9 presents the 
time-series posterior trajectories for a single representative benchmark 
scenario (a moderate crack observation of wobs= 0.3 mm at an inspection 
time of t = 21 years).

The Att-ResUNet posterior trajectory tightly reproduces the virtual 
"Perfect" inspection baseline across the entire 51-year service life, with 
the 90% credible interval cleanly enveloping the ideal curve in all mean- 
trajectory panels (Fig. 9a, c, e, g). The posterior mean corrosion depth at 
t = 51 yr (Fig. 9e) deviates from the perfect inspection value by <3%, 
computationally validating that the compact emission matrix (σr =

0.193) preserves near-ideal sequence inference logic. Correspondingly, 
the uncertainty panels (Fig. 9b, d, f, h) confirm that the Att-ResUNet's 
posterior standard deviations remain tightly bounded alongside the 

Table 7 
Measurement precision versus the critical detrimental-inspection threshold.

Model / 
Threshold 
Source

Dispersion 
Metric (σr)

Condition
Diagnostic Result (Gaussian 
assumption)

Analytical 

0.242
-
Theoretical Failure Boundary

Prediction 
(σ∗

r )

Empirical DBN 

≈0.3
-
Observed IG = 0 Boundary

Threshold

Att-ResUNet
0.193
〈0.3
Beneficial (Positive IG)
FCN
0.955
> 0.3
High Risk of IG < 0 under 
Gaussian; substantially reduced 
under KDE
UNet
1.387
> 0.3
High Risk of IG < 0 under 
Gaussian; substantially reduced 
under KDE

Note: The "Diagnostic Result" column refers to the Gaussian emission assump­
tion; "Reduced under KDE" refers to detrimental cases attributable to the 
Gaussian measurement-model approximation. Residual negative-IG cases asso­
ciated with prior-observation incompatibility may remain at extreme boundary 
observations.

Perfect baseline throughout service life.

UNet (σr = 1.387) occupies an intermediate degradation regime 
between the two extremes. Its posterior mean trajectories (Fig. 9a, c, e, 
g) visibly depart from the Perfect baseline at all hidden nodes: the 90% 
credible interval for corrosion depth (D2d, Fig. 9e) at t = 51 yr is sub­
stantially wider than that of Att-ResUNet, as shown in the corresponding 
uncertainty panel (Fig. 9f), while remaining narrower than FCN. This 
partial dilution of measurement information can be deceptive in prac­
tice: while the UNet trajectory may appear superficially reasonable in 
mean-value comparisons, it carries a substantially elevated state un­
certainty that inevitably propagates downstream into maintenance 
decision-making. Critically, both FCN (σr = 0.955) and UNet exceed the 
critical threshold σr≈0.3 (Section 5.4), confirming that the threshold is a 
predictive indicator of qualitative trajectory degradation, not merely a 
statistical artifact.

By contrast, FCN's soft evidence fundamentally distorts the structural 
deterioration forecast. After the inspection year, FCN's 90% credible 
interval in the corrosion depth panel (Fig. 9e) expands to approximately 
2.5× the bandwidth of Att-ResUNet's interval, as quantified by the 
standard deviation panel (Fig. 9f), reflecting the profound entropy- 
increasing footprint characteristic of its diffuse likelihood vector. 
Furthermore, the upstream propagation of inspection information is 
visibly attenuated at each node along the causal chain: the chloride 
concentration node C2d (Fig. 9a, b), being furthest from the observation, 
receives the weakest update from FCN's diffuse likelihood, to the point 
where its FCN posterior mean is nearly indistinguishable from the No- 
Inspection baseline, representing a complete diagnostic failure at the 
root-cause level.

To systematically demonstrate that this propagation distortion is not 
an artifact of the benchmark scenario, Fig. 10 presents an early-stage 
severe boundary condition: a major crack (wobs = 0.6 mm) detected at 
an early service age (t = 12 yr). Under this early-stage scenario, prior 
uncertainty regarding corrosion is structurally at its maximum, making 
the inspection data geometrically most valuable. A 0.6 mm crack at year 
12 represents an exceptionally harsh, accelerated and localized degra­
dation that urgently demands structural intervention. Att-ResUNet, 
leveraging its highly concentrated error distribution (Table 2), effi­
ciently overrides the broad prior and aggressively concentrates proba­
bility mass into severe deterioration states for both corrosion depth (D2d, 
Fig. 10e) and upstream chloride concentration (C2d, Fig. 10a), providing 
the necessary diagnostic alarm; the corresponding uncertainty panels 
(Fig. 10b, f) confirm that posterior standard deviations are sharply 
reduced relative to the no-inspection baseline. Conversely, FCN's diffuse 
likelihood vector (Table 2) completely fails to overcome the flat prior. As 
the evidence propagates backward to D2d (Fig. 10e) and further up to C2d 
(Fig. 10a), the resultant FCN posterior mean trajectories remain virtu­
ally indistinguishable from the generic "No Inspection" baseline across 
all node panels (Fig. 10a, c, e, g). Practically, this manifests as a false- 
negative scenario: the large measurement uncertainty of the FCN ob­
scures the 0.6 mm observation, suppressing the expected update in the 
predicted chloride penetration.

The localized node-level distortions directly propagate into macro­
scopic structural safety indices. Fig. 11 illustrates the projection of these 
predictive discrepancies into posterior exceedance probabilities (Pexc) 
evaluated across distinct inspection horizons and observed crack widths. 
Because practical SHM frameworks utilize threshold-based intervention 
policies, major maintenance operations are typically triggered when Pexc 
exceeds a critical threshold, such as 0.50. During the mid-service phase 
from t = 12 to 21 yr, utilizing low-precision models such as FCN or UNet 
for a moderate crack (Fig. 11b, wobs = 0.3 mm) overestimates the 
probability mass assigned to severe deterioration states. This over­
estimation is a direct consequence of heavy-tailed measurement errors, 
which artificially drive Pexc beyond the 0.50 threshold, thereby prema­
turely triggering false-positive alarms that result in substantial, unnec­
essary asset management expenditure. Conversely, for hairline cracks 
(Fig. 11a, wobs = 0.1 mm), the diffuse nature of these emission 

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 7

| Model / | Dispersion | Condition | Diagnostic Result (Gaussian |
| --- | --- | --- | --- |
| Threshold | Metric (σr) |  | assumption) |
| Source |  |  |  |
| Analytical | 0.242 | - | Theoretical Failure Boundary |
| Prediction |  |  |  |
| (σ∗ )<br>r<br>Empirical DBN<br>Threshold | ≈0.3 | - | Observed IG = 0 Boundary |
| Att-ResUNet | 0.193 | 〈0.3 | Beneficial (Positive IG) |
| FCN | 0.955 | &gt; 0.3 | High Risk of IG &lt; 0 under |
| UNet | 1.387 | &gt; 0.3 | Gaussian; substantially reduced<br>under KDE<br>High Risk of IG &lt; 0 under<br>Gaussian; substantially reduced |
|  |  |  | under KDE |

## PDF Page 015

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 9. Posterior propagation across all DBN nodes given wobs = 0.3 mm at t = 21 yr: 
(a) C2d mean; (b) C2d uncertainty; (c) I2d mean; (d) I2d uncertainty; (e) D2d mean; (f) D2d uncertainty; (g) W2d mean; and (h) W2d uncertainty. (Note: The service-time 
axis spans 0–51 yr (18 slices indexed k = 0,⋯,17 at t = 3k yr), with endpoint ticks at 0 and 51 yr and inspection-year ticks at 3, 12, 21, 30, and 39 yr).

15 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 10. Posterior propagation across all DBN nodes given an extreme early-stage case of wobs = 0.6 mm at t = 12 yr: (a) C2d mean; (b) C2d uncertainty; (c) I2d mean; 
(d) I2d uncertainty; (e) D2d mean; (f) D2d uncertainty; (g) W2d mean; and (h) W2d uncertainty. (Note: The service-time axis spans 0–51 yr (18 slices indexed k = 0,⋯,17 
at t = 3k yr), with endpoint ticks at 0 and 51 yr and inspection-year ticks at 3, 12, 21, 30, and 39 yr).

16 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 11. Posterior exceedance probability Pexc = P(d2D≥dthreshold) at inspection time, across four AI models and four inspection years (12, 21, 30, 39 yr): 
(a) wobs = 0.1 mm; (b) wobs = 0.3 mm; and (c) wobs = 0.6 mm.

formulations induces the opposite failure mode. Specifically, FCN and 
UNet architectures fail to distinguish subtle crack signals from baseline 
background noise, causing their corresponding Pexc trajectories to align 
with the uninspected baseline rather than reflecting the true state 
captured by the perfect sensor baseline.

In the late service phases where t ≥30 yr, as demonstrated across all 
three panels in Fig. 11, the inflated variance of weak computer vision 

models mutes critical diagnostic warnings. The probability mass leaked 
into lower, benign deterioration states artificially depresses Pexc, 
yielding non-conservative reliability estimates that may delay essential 
structural retrofitting until ultimate limit state failure occurs, repre­
senting a critical false-negative risk. The severe-crack scenario (Fig. 11c, 
wobs = 0.6 mm) introduces an additional complexity rooted in the prior- 
observation incompatibility discussed in Section 5.3.1. At advanced 

Fig. 12. Posterior PMF comparison across four representative scenarios: 
(a) t = 21 yr, wobs=0.3 mm, benchmark mid-service; (b) t = 12 yr, wobs =0.3 mm, early transition highest PDR; (c) t = 30 yr, wobs =0.6 mm, late-service prior- 
observation conflict; and (d) t = 39 yr, wobs =0.1 mm, end-of-life hairline crack.

17 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

service lifetimes, even the perfect sensor yields a near-zero Pexc update 
due to a severe log-likelihood conflict, rendering this regime an extreme 
boundary-condition stress test rather than a standard operational case.

In contrast, the Att-ResUNet model serves as a highly robust proxy 
for the perfect sensor, preserving state discriminability and mitigating 
both false-positive and false-negative decision risks across all evaluated 
conditions. The apparent convergence of the profiles for wobs = 0.6 mm 
at t = 12 yr stems from a saturation effect inherent to the exceedance 
indicator, rather than indicating equivalence among the alternative 
emission models. Once a severe crack observation shifts the posterior 
mode conclusively above the damage threshold, Pexc approaches unity 
asymptotically, meaning that further refinement or sharpening of the 
likelihood function yields negligible change in the saturated probability. 
This phenomenon highlights the necessity of evaluating these frame­
works via an explicit decision threshold. For moderate and hairline 
cracks where Pexc remains unsaturated, the low-precision emissions 
derived from FCN and UNet either prematurely breach the 0.50 repair 
trigger or fail to signal necessary interventions, whereas the non- 
parametric KDE formulation applied to Att-ResUNet consistently 
tracks the optimal, perfect-sensor decision path. The long-term policy 
consequences of these decision-level distortions are systematically 
quantified in Section 6.3.

5.6. Posterior PMF comparison

Fig. 12 provides a comprehensive cross-scenario visual comparison 
of the posterior probability mass functions (PMFs) for the corrosion 
depth state variable (D2d) across four representative operating condi­
tions, offering mechanistic insight into how the detrimental inspection 
manifests under different structural states.

In Fig. 12a (Benchmark scenario, t = 21 yr, wobs = 0.3 mm), the 
perfect inspection posterior exhibits a sharply peaked, low-entropy 
distribution concentrated within 1–2 state bins, reflecting the high 
discriminative power of an ideal observation. The Att-ResUNet posterior 
closely reproduces this peaked distribution: its mode coincides with the 
perfect inspection mode, and the posterior standard deviation is only 
marginally larger, confirming that the diagonally dominant emission 
matrix (Table 6) preserves essentially all the informational content of 
the observation. The FCN and UNet posteriors are visibly "flattened"; 
their probability mass spreads across a substantially wider range of 
corrosion depth states. This flattening directly corresponds to the near- 
uniform rows of the respective emission matrices: when the likelihood 
vector Λ approaches uniformity, the Bayesian update (Eq.(12)) reduces 
to πpost∝πprior, effectively discarding the observation and reverting to the 
prior. The FCN posterior standard deviation exceeds the perfect in­
spection value by a factor of approximately 2.3×, while Att-ResUNet 
maintains a ratio close to 1.0.

In Fig. 12b (Early transition scenario, t = 12 yr, wobs = 0.3 mm), the 
scenario captures the corrosion initiation phase, where prior uncertainty 
is at its highest and Bayesian updating yields the maximum marginal 
benefit. The Precision Dividend Ratio (PDR ≈3.8, i.e., IGAtt/IGFCN) for 
this scenario is the highest across all evaluated conditions, confirming 
that the absolute advantage of high-precision AI is most pronounced 
when prior knowledge is weakest. FCN's emission matrix is particularly 
damaging here: its nearly uniform likelihood vector imposes minimal 
update, leaving the posterior barely distinguishable from the No- 
Inspection baseline. The Att-ResUNet, by contrast, concentrates the 
posterior mass into a narrow region of state space centred near the true 
corrosion initiation range, providing a decisive early warning that 
lower-precision models cannot replicate.

In Fig. 12c (Late-service prior-observation conflict scenario, t = 30 
yr, wobs = 0.6 mm), the panel visualizes a prior-observation in­
compatibility (POI)-type case: by year 30, the physics-based prior favors 
moderate corrosion states, while a 0.6 mm observation reallocates mass 
toward the upper tail of D2d. From the KDE-based DBN posterior results, 
single-slice IG on D2d at this (t, wobs) remains positive for Perfect, Att- 

ResUNet, and FCN (IGPerfect≈1.23 nats; IGAtt≈0.80 nats; IGFCN≈0.41 
nats), ordered by how sharply the observation is encoded. The counter- 
intuitive pattern in which a high-precision model exhibits lower IG than 
a diffuse model, and Att-ResUNet can even yield negative single-slice IG 
while FCN remains positive, is illustrated numerically at t = 21 yr, 
wobs=0.6 mm (Section 5.3.1, Case II). Thus, IG is not a monotonically 
model-quality-dependent metric under POI-like (t, wobs) combinations, 
and POI exclusions remain essential when benchmarking AI sensors.

In Fig. 12d (End-of-life hairline crack scenario (t = 39 yr, wobs=0.1 
mm)), this diagnostically challenging scenario features a strong 
discrepancy: a remarkably healthy observation (wobs=0.1 mm) for a 
very old structure whose prior expectation is severe deterioration. Att- 
ResUNet, acting with near-perfect precision, definitively overrides the 
deterioration-biased prior and updates the posterior down to safer 
corrosion states, correctly acknowledging that this specific structure has 
resisted severe active corrosion. FCN's uninformative emission matrix 
completely fails to register this definitive "good news". By failing to 
overcome the strongly deteriorated prior, FCN traps the posterior in 
higher damage states. This represents a classic false-positive alarm 
pathway: overriding a genuinely healthy field observation with a 
pessimistic structural prior due to poor optical sensor confidence.

Across all four scenarios, the statistical summaries (inset in each 
panel) confirm a consistent ordering: σpost (Att-ResUNet) ≈σpost (Per­
fect) ≪ σpost (UNet) < σpost (FCN) ≈σpost (No Inspection). Rather than 
being scenario-specific, this hierarchy is structurally governed by the 
diagonal dominance of the emission matrix. This hierarchy is consistent 
with the σr threshold established in Section 5.4.

Fig. 13 makes the propagation pathway explicit through a 3 × 4 
prior-versus-posterior PMF matrix at the benchmark scenario (t = 21 yr, 
wobs=0.3 mm). The rows correspond to the linked DBN nodes W2d, D2d, 
and C2d; the columns correspond to Perfect, FCN, UNet, and Att- 
ResUNet. In each panel, μ0 and μp mark the prior and posterior means. 
The update signal weakens as it propagates upstream along the causal 
chain. At the directly observed crack-width node W2d (Fig. 13a-d), the 
observation sharply concentrates the posterior: the Perfect reference 
collapses to a near-delta at the observation bin (IG = +2.58) and Att- 
ResUNet approaches it (IG = +1.56), whereas FCN and UNet recover 
far less (IG = +0.78 and +0.93) because their diffuse likelihood vectors 
spread mass across adjacent bins. One arc upstream, at the latent 
corrosion-depth node D2d (Fig. 13e-h), the same evidence arrives 
attenuated but preserves the model ranking (Perfect +2.01, Att-ResUNet 
+1.25 vs. FCN +0.77, UNet +0.89), and the AI posterior means cluster 
tightly at 0.085–0.087 mm, suggesting that the physics-based arc W2d → 
D2d partially regularizes the AI-induced dispersion. At the upstream 
chloride node C2d (Fig. 13i-l) the crack-width information has all but 
dissolved: every model, Perfect included, yields IG < 0.01 and a poste­
rior visually indistinguishable from the prior. By exhibiting a sharp 
reduction at the measurement interface that becomes negligible at the 
root driver, this graded attenuation characterizes the inferential dis­
tance between visual AI evidence and actual degradation drivers. 
Consequently, it justifies the deployment of a full DBN chain over a 
single-node Bayesian update to capture the propagation of AI mea­
surement quality through interconnected latent durability states.

6. Discussion

6.1. Mechanisms governing detrimental inspection

The results identify a single causal chain linking emission-matrix 
structure to inference quality. Detrimental inspection is driven by two 
coupled defects of the observation model: systematic bias (|μr| ≫ 0), 
which displaces the likelihood vector Λ away from the true state, and 
large dispersion (σr ≫ 0), which flattens Λ toward uniformity and col­
lapses the diagonal dominance of the emission matrix (Section 5.1). 
Under the Gaussian assumption both baseline detectors suffer from both 
defects, producing the 10% (FCN) and 5% (UNet) detrimental- 

18 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Fig. 13. Prior and posterior PMFs for sequentially linked DBN nodes (t = 21 yr, wobs=0.3 mm) evaluated under the non-parametric KDE emission formulation. Rows: 
(a-d) crack width W2d; (e-h) corrosion depth D2d; and (i-l) chloride content C2d; columns: (a, e, i) Perfect, (b, f, j) FCN, (c, g, k) UNet, and (d, h, l) Att-ResUNet.

inspection rates reported in Section 5.3. The robust KDE formulation 
substantially mitigates the dispersion-driven failure mode associated 
with the Gaussian approximation, removing the negative-IG cases at 
moderate observations (wobs = 0.3 mm) while retaining residual 
boundary cases associated with prior-observation incompatibility.

These AI-attributable failures must be distinguished from physics- 
driven prior-observation incompatibility (POI). As shown in Section 
5.3.1, a POI condition (a near-zero prior at t = 3 yr, Case I; or a severe 
0.6 mm reading against a mid-life prior, Case II) is not by itself detri­
mental: a Perfect or sharp (Att-ResUNet) sensor still extracts positive 
information (e.g., IG ≈+0.41 nats for the t = 3 yr / 0.3 mm case). It is 
only the broad, biased FCN/UNet emission that inverts the same 
observation into an entropy-increasing update; these cases are therefore 
retained, not excluded, in the detrimental-inspection counts as the most 
direct manifestation of the AI-evaluation paradox motivating this study. 
The complementary "Miss" mechanism (Section 5.3.2), in which non- 
detection acts as potent negative evidence (Λmiss

i
= e−λwi), further 
shows that the informativeness of an inspection is governed by the 
likelihood geometry rather than by detection alone.

6.2. Sensitivity of the precision threshold to discretization

Two related questions concern the discretization underlying the 
analysis: how the nw = 18 crack-width bins are defined, and how sen­
sitive the IG and the σr ≈0.3 threshold are to that choice. The crack- 
width domain [0, Ubw] = [0, 0.6] mm is partitioned into nw = 18 uni­
form bins of width Δw = Ubw/nw = 0.0333 mm; the three observation 
levels map to bins 3, 9, and 17 (0.1, 0.3, and 0.6 mm). All dynamic nodes 
share this resolution, and the transition and observation conditional 
probability tables are re-estimated by histogram binning of the same N =
610 GLP-PSS sample paths whenever nw changes, so the discretization 
can be varied without altering the underlying physics.

The closed-form threshold of Section 5.4 makes this dependence 
explicit. With the range Ubw held fixed, σ∗

r ≈
Ubw
wobs
nw
√⋅
1
2ln(nw/e)
√
decreases 

monotonically with nw (Table 8): refining the grid narrows every bin, so 
a given physical dispersion σphys = σrwobs spans more bins and degrades 
the likelihood faster, tightening the precision a sensor must meet to 
remain beneficial.

This scaling bears directly on the robustness and transferability of the 
reported conclusions. The two baseline detectors (σr = 0.955 for FCN, 
1.387 for UNet) exceed σ∗
r (nw) by a wide margin over the entire range nw 
∈[6,36], so their classification as high-risk under the Gaussian 
assumption is invariant to the discretization-the detrimental-inspection 
finding is not an artifact of the nw = 18 choice. The Att-ResUNet (σr =
0.193) sits below the threshold at nw ≤18 (σ∗
r = 0.24) but its margin 
narrows as the grid is refined and effectively vanishes near nw ≈24 (σ∗

r ≈
0.20); a sensor that is beneficial at one resolution can therefore approach 
the boundary at a substantially finer one. The σr ≈0.3 value quoted in 
the abstract is thus best read as a form-invariant criterion whose nu­
merical value is specific to the present dynamic-node bin discretization, 

Table 8 
Analytical critical dispersion threshold σ∗

r(nw) versus dynamic-node bin dis­
cretization, reported through the crack-width/observation bin count nw (fixed 
range Ubw = 0.6 mm, nominal observation wobs = 0.3 mm).

Bin count nw
Crack-width bin width Δw (mm)
Critical threshold σr*

6
0.1
0.65
9
0.067
0.43
12
0.05
0.34
15
0.04
0.28
18
0.033
0.24
24
0.025
0.2
36
0.017
0.15

19 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 8

| Bin count nw | Crack-width bin width Δw (mm) | Critical threshold σr* |
| --- | --- | --- |
| 6<br>9<br>12 | 0.1<br>0.067<br>0.05 | 0.65<br>0.43<br>0.34 |
| 15 | 0.04 | 0.28 |
| 18 | 0.033 | 0.24 |
| 24<br>36 | 0.025<br>0.017 | 0.2<br>0.15 |

## PDF Page 020

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

expressed at the crack-width observation interface by nw = 18 with Ubw 
= 0.6 mm and wobs = 0.3 mm, and should be recomputed from the closed 
form when the discretization changes.

To confirm that the full information-gain surface, not merely its 
analytical zero-crossing, follows this trend, an empirical resolution 
sweep re-runs the complete DBN inference at nw ∈{6, 9, 12, 15, 18} 
(obtained by rescaling the dynamic-node resolution while rebuilding the 
histogram CPTs from the same Monte Carlo paths) for all three emission 
models and the Perfect baseline. Table 9 reports the resulting 
detrimental-inspection count (IG < 0) for each emission model across 
the five resolutions; the denominator is 20 (5 inspection years × 4 
observation channels, including non-detection).

Two features of Table 9 are decisive for interpreting the threshold. 
First, the count does not grow monotonically with nw: for the AI de­
tectors it falls from 3–4/20 at the coarse nw = 6 grid to 0/20 at nw = 15 
before a small residual reappears at nw = 18. Inspecting the individual 
cases shows that every one of the negative-IG scenarios, for all three AI 
models at all five resolutions, falls into a prior-observation- 
incompatibility (POI) regime: either the t = 3 yr near-zero-prior condi­
tion (Case I) or the severe wobs = 0.6 mm reading against a mid-life prior 
(Case II). Not a single detrimental case arises from a mid-domain (wobs =
0.1 or 0.3 mm), mid-life observation, confirming that detrimental in­
spection under the robust-KDE encoding is governed by prior- 
observation geometry rather than by the discretization itself; at the 
working nw = 18 resolution the few residual AI negatives lie exclusively 
at the wobs = 0.6 mm boundary, consistent with Section 6.1. Second, the 
Perfect baseline registers the highest count (7–8/20) at every resolution. 
This is not a failure of an ideal sensor but an artifact of its degenerate 
definition: with a zero "miss" column, a non-detection event is out-of- 
model for a sensor that by construction never misses, so each Miss sce­
nario forces a pathological entropy-increasing update. The AI emissions, 
whose exponential PoD miss column makes non-detection a coherent 
piece of negative evidence, therefore remain the meaningful 
comparison.

Stripping away the POI-confined cases, the benchmark slice at t = 21 
yr and the nominal wobs = 0.3 mm observation (Table 10) isolates the 
pure resolution effect on a clean, compatible update.

The IG broadly increases with nw for every model because a finer grid 
resolves more crack-width information from the same compatible 
reading, but the penalty of measurement error grows faster: the gap 
between the Perfect baseline and the FCN widens from ≈0.48 nat at nw =
6 to ≈1.24 nat at nw = 18 (the Att-ResUNet gap likewise widens from 
≈0.06 to ≈0.76 nat). This is the empirical counterpart of the analytically 
decreasing σ∗

r (nw) in Table 8: as the grid is refined, the same dispersion 
spans more bins and erodes a noisy sensor's advantage more severely. 
The two findings together confirm the central claim of this section: the 
detrimental-inspection conclusion for the high-dispersion FCN/UNet is 
form-invariant across the tested discretization, while the numerical 
margin (and hence the σr* ≈0.3 threshold) is specific to the present 
dynamic-node bin discretization and must be recomputed from the 
closed form when nw changes.

6.3. Engineering implications and deployment guidance

For prior-observation combinations that are compatible with the 

Table 9 
Empirical detrimental-inspection count (IG < 0 out of 20 scenarios) versus 
dynamic-node discretization, reported through the crack-width/observation bin 
count nw, from the robust-KDE resolution sweep.

Emission model
nw = 6
nw = 9
nw = 12
nw = 15
nw = 18

FCN
4/20
3/20
1/20
0/20
1/20
UNet
4/20
4/20
1/20
0/20
2/20
Att-ResUNet
2/20
1/20
0/20
0/20
2/20
Perfect (baseline)
7/20
8/20
7/20
7/20
7/20

Table 10 
Benchmark IG (nats) at t = 21 yr, wobs = 0.3 mm versus discretization nw.

Emission model
nw = 6
nw = 9
nw = 12
nw = 15
nw = 18

Perfect (baseline)
+1.045
+1.132
+1.066
+1.804
+2.009
Att-ResUNet
+0.989
+1.083
+0.971
+1.303
+1.254
UNet
+0.647
+0.897
+0.696
+0.860
+0.886
FCN
+0.562
+0.776
+0.651
+0.758
+0.769

deterioration model, lower measurement dispersion generally yields 
more discriminative likelihoods and more informative Bayesian up­
dates. Under the Gaussian emission baseline, the present analysis iden­
tifies a configuration-specific transition near σr ≈0.3, above which the 
risk of entropy-increasing updates increases markedly. Att-ResUNet 
(σr = 0.193) lies below this boundary, whereas FCN and UNet sub­
stantially exceed it. The numerical threshold depends on the crack-width 
discretization, observation range, and calibration domain, and should 
therefore be recomputed when these elements change.

The downstream consequences are decision-level, not merely sta­
tistical. As the exceedance-probability analysis shows (Section 5.5, 
Fig. 11), a low-precision detector can drive two opposite and equally 
costly errors: during mid-service inspection its tail-heavy likelihood can 
over-state the probability mass in severe states and trigger premature 
and unnecessary maintenance intervention (a false positive), whereas in 
late service the same diffuse emission can mask a genuine warning and 
induce dangerous overconfidence (a false negative). Because a seem­
ingly acceptable degradation in a pixel-level metric such as IoU does not 
bound σr, algorithm-level CV metrics are by themselves inadequate for 
qualifying a sensor for SHM; the configuration-specific σr criterion 
supplies a system-level screening rule that should be recalculated when 
the dynamic-node bin discretization, observation range, or site-specific 
calibration changes.

7. Methodological verification and boundary-case validation

To assess the rationality and correctness of the integrated CV-DBN 
information pipeline, the framework was verified through three com­
plementary checks focused on probabilistic closure, reference-case 
consistency, and limiting behavior. 

(1) The emission matrices were required to satisfy row-stochastic 

probability closure, and the reflected-KDE construction was 
checked to preserve probability mass at the non-negative pre­
dicted-width boundary represented by r=−1 in relative-error 
space. The forward-filtering and backward-smoothing re­
cursions remained stable under the regularization described in 
Section 3.2, so numerical stabilization did not alter the posterior 
distributions at the scale relevant to the reported information- 
gain comparisons.
(2) The Perfect sensor baseline was used as an idealized, noise-free 

reference for the observation interface. It does not represent a 
deployable detector; rather, it confirms that the CV-DBN reduces 
to the expected error-free soft-evidence update when the emis­
sion matrix becomes an identity mapping.
(3) The boundary cases behave consistently with Bayesian updating: 

as σr→0, the posterior approaches the Perfect-sensor trajectory; 
as σr→∞, the likelihood becomes non-discriminative, the update 
returns to the physics-based prior, and IG→0. These checks 
validate the internal mathematical consistency of the proposed 
error-propagation framework and support the analytical preci­
sion threshold derived in Section 5.4, without claiming an addi­
tional independent field-validation dataset.

8. Conclusions

This study established an information-theoretic framework to sys­

20 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 9

| Emission model | nw = 6 | nw = 9 | nw = 12 | nw = 15 | nw = 18 |
| --- | --- | --- | --- | --- | --- |
| FCN | 4/20 | 3/20 | 1/20 | 0/20 | 1/20 |
| UNet | 4/20 | 4/20 | 1/20 | 0/20 | 2/20 |
| Att-ResUNet | 2/20 | 1/20 | 0/20 | 0/20 | 2/20 |
| Perfect (baseline) | 7/20 | 8/20 | 7/20 | 7/20 | 7/20 |

### Detected grid for Table 10

| Emission model<br>Perfect (baseline)<br>Att-ResUNet | nw = 6<br>+1.045<br>+0.989 | nw = 9<br>+1.132<br>+1.083 | nw = 12<br>+1.066<br>+0.971 | nw = 15<br>+1.804<br>+1.303 | nw = 18<br>+2.009<br>+1.254 |
| --- | --- | --- | --- | --- | --- |
| UNet | +0.647 | +0.897 | +0.696 | +0.860 | +0.886 |
| FCN | +0.562 | +0.776 | +0.651 | +0.758 | +0.769 |

## PDF Page 021

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

tematically quantify the downstream impact of visual AI measurement 
uncertainty on Bayesian structural durability assessment. By injecting 
AI-specific error distributions as soft evidence into a Dynamic Bayesian 
Network with the present dynamic-node bin discretization and nw=18 at 
the crack-width observation interface, incorporating two-dimensional 
chloride transport and time-varying environmental actions, the 
following principal conclusions are drawn: 

1. For the heavy-tailed crack-width error distributions evaluated in this 
study, the Gaussian emission approximation produces substantial 
off-diagonal probability leakage and can induce detrimental 
Bayesian updates. The non-parametric KDE formulation more faith­
fully represents the empirical error structure and improves emission- 
matrix diagonal dominance by 37–158%, depending on architecture. 
This demonstrates the importance of matching the observation 
model 
to the empirically observed AI 
measurement-error 
distribution.
2. Among the evaluated models, Att-ResUNet provides the closest 
agreement with the ideal-observation benchmark. Its substantially 
smaller relative-error dispersion (σr = 0.193) and lower outlier fre­
quency yield a more concentrated emission matrix and reduce pos­
terior divergence relative to the FCN and UNet baselines.
3. Under the Gaussian emission baseline, the present DBN configura­
tion exhibits a transition in inspection informativeness near σr ≈0.3. 
The analytical approximation and discretization study show that the 
numerical value of this boundary depends on the crack-width 
binning and observation range. Accordingly, σr ≈0.3 should be 
interpreted as a configuration-specific screening boundary.
4. More generally, the results show that pixel-level segmentation met­
rics alone are insufficient for qualifying visual AI measurements for 
reliability updating. The measurement-error distribution should be 
calibrated for the specific AI model and deployment domain and 
represented through an observation model consistent with the 
empirical error structure. The transferable contribution is therefore 
the calibration, probabilistic encoding, and threshold-evaluation 
procedure.

The calibration evidence also has finite-sample and domain-specific 
limitations. The pooled KDE is marginal over the crack patterns repre­
sented in the 84 crack-containing images and should not be assumed to 
remain invariant under a materially different crack population or im­
aging domain. Bootstrap resampling nevertheless shows that the clas­
sification of Att-ResUNet relative to the present σr ≈0.3 boundary 

remains separated from those of the FCN and UNet baselines. Finer 
characterization of rare tail events and morphology-dependent errors 
requires larger standardized benchmarks with traceable crack-width 
references, acquisition metadata, and predefined calibration/test parti­
tions [63,67].

Additional limitations arise from epistemic uncertainty in the prob­
abilistic model itself. The present study treats the estimated observation 
and transition CPTs as fixed after calibration and simulation. Future 
work may represent multinomial CPT rows using Dirichlet posteriors 
and, where sparse evidence does not justify a single precise prior, 
imprecise-Dirichlet or robust-Bayesian formulations [68–70]. Such ex­
tensions would distinguish finite-sample epistemic imprecision from the 
aleatory and non-Gaussian AI measurement variability represented by 
the KDE. Time-varying emission models and sequential inspection 
planning constitute further extensions toward life-cycle decision 
support.

CRediT authorship contribution statement

Hongyuan Guo: Writing – original draft, Methodology, Investiga­
tion, Formal analysis, Conceptualization. Jiehui Wang: Writing – re­
view 
& 
editing, 
Validation, 
Methodology, 
Investigation, 
Conceptualization. Ziyang Chen: Validation, Investigation, Data cura­
tion. You Dong: Writing – review & editing, Supervision, Methodology, 
Conceptualization. Jian-Guo Dai: Writing – review & editing, Super­
vision, Project administration, Methodology, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgement

This study has been supported by the National Natural Science 
Foundation of China (52308209), Hong Kong Polytechnic University 
(PolyU 1-BDUJ), City University of Hong Kong Startup Funding 
"Advanced Functional Construction Materials (AFCM) for Sustainable 
Built Environment" (9380165), and in part by a Theme-based Research 
Scheme (TRS) Project from the Research Grant Council in Hong Kong, 
under project T43-101/26-N.

Appendix A. Detailed environmental and moisture transport models

A.1. Time-varying environmental components

The seasonal and daily components of the environmental action ep(ec, t) in Eq. (4) are defined as: 

(

)

(

)

(

)

(

)

365
+ b2cos w2

epsea(t) = a0 + a1sin w1

365
+ b1cos w1

t −tref

365
+ a2sin w2

t −tref

t −tref

t −tref

365
(27) 

epdai(t) = a01 −a11cos (w11t) −b11sin (w11t) −a21cos (2w11t) −b21sin (2w11t)
(28) 

The global warming trend is modeled by a power-law function: 

(t −tref

)n(ec)

epinc(ec, t) = a(ec)

365

(29) 

with empirical coefficients a(ec) = 5.04 × 10−3ec2 −3.57 × 10−2ec + 6.49 × 10−2 and n(ec) = 3.59 × 10−1ec + 3.33 × 10−1 [53].

A.2. Moisture transport and chloride binding

The relationship between free and bound chloride is described by the Langmuir isotherm [71]: 

21 
```

[EXTRACTION_LIMITATION: physical PDF page 021: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 022

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

Cbc =
αLCfc
1 + βLCfc
(30) 

where αL and βL are binding constants that depend on cement composition.

The pore humidity evolution is governed by: 

(∂2hRH

)

∂we
∂hRH

∂hRH

∂x2 + ∂2hRH

∂t
= Dh

∂y2

(31) 

The evaporable water content we is evaluated using the BET (Brunauer-Emmett-Teller) three-parameter adsorption isotherm model [56]: 

we =
CBET⋅k⋅Vm⋅hRH
(1 −k⋅hRH)[1 + (CBET −1)k⋅hRH]
(32) 

where CBET = exp (855 /T), k = [(1 −
1 /Nct)CBET −
1]/(CBET −
1), and Vm = (0.068 −
0.22 /te)(0.85 + 0.45w /c)⋅Nct.

A.3. Corrosion current, section loss, and cracking feedback

The corrosion current density icorr(t) is predicted via the empirical model of [57]: 

ln(1.08icorr) = 7.89 + 0.7771ln(1.69Cbar) −3006

−0.000116Rc + 2.24t−0.215

Tc

pro
+ ε
(33) 

(

where Tc is the concrete interior temperature (K); Rc is the concrete cover resistance (Ω), tpro is the corrosion propagation time (years), and ε ∼N

0,
0.3312)
.
The residual cross-sectional area and its reduction are: 

4(d0 −2Δr)2, ΔAs = As0 −Ar
(34) 

Ar = π

The area loss ΔAs0 at crack activation is: 

[

)1/2]

1 −
(

1 −2(7.53 + 9.32ct/d0)
1000d0

ΔAs0 = πd0

(35) 

Once ω ≥0.1 mm, the diffusion coefficients can be described as [59,60]: 

(

31.61ω2 + 4.73ω + 1
)

c(t)
(36) 

Dω

⋅D∗

c =

(

1 + khω3 /
sh

)

h(t)
(37) 

Dω

⋅D∗

h =

where kh=105 mm-2 and sh is the mean crack spacing (70–300 mm).

Appendix B. Att-ResUNet architecture details

The Att-ResUNet [62] couples a ResNet-50 encoder with a skip-connected decoder. Its Edge-Guided convolutional block attention module (CBAM) 
refines the feature map F through sequential channel and spatial attention; the refined feature F' is 

Fʹ = σ(MLP(AvgPool(F)) + MLP(MaxPool(F))) ⊗F
(38) 

where σ is a sigmoid activation and ⊗denotes element-wise multiplication. A dedicated edge-attention branch extracts directional gradient features 
through asymmetric convolutions that approximate gradient operators, compensating for the boundary smoothing induced by pooling: 

(

)

Eedge = ReLU

f1×3(F) + f 3×1(F)

(39) 

The model is optimized with a hybrid loss combining Binary Cross-Entropy (BCE) and Dice terms: 

⎛

2∑

⎞

yîyi
∑

⎠
(40) 

i

⎝1 −

L = L BCE +

yi + ∑

yi

i

i

Following segmentation, binary masks are converted into physical widths using an orientation-invariant skeleton-guided inscribed-circle algo­
rithm, ensuring that pixel-level segmentation fidelity translates into dimensional measurement accuracy.

Data availability

Data will be made available on request.

References

[1] Straub D. Stochastic modeling of deterioration processes through dynamic 

bayesian networks. J Eng Mech 2009;135:1089–99. https://doi.org/10.1061/ 
(asce)em.1943-7889.0000024.
[2] Luque J, Straub D. Reliability analysis and updating of deteriorating systems with 

dynamic bayesian networks. Struct Saf 2016;62:34–46. https://doi.org/10.1016/j. 
strusafe.2016.03.004.

22 
```

[EXTRACTION_LIMITATION: physical PDF page 022: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 022. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 023

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

[3] Morato PG, Andriotis CP, Papakonstantinou KG, Rigo P. Inference and dynamic 

decision-making for deteriorating systems with probabilistic dependencies through 
bayesian networks and deep reinforcement learning. Reliab Eng Syst Saf 2023;235: 
109144. https://doi.org/10.1016/j.ress.2023.109144.
[4] Bastidas-Arteaga E, Chateauneuf A, S´anchez-Silva M, Bressolette P, Schoefs F. 

A comprehensive probabilistic model of chloride ingress in unsaturated concrete. 
Eng Struct 2011;33:720–30. https://doi.org/10.1016/j.engstruct.2010.11.008.
[5] Stewart MG, Rosowsky DV. Time-dependent reliability of deteriorating reinforced 

concrete bridge decks. Struct Saf 1998;20:91–109. https://doi.org/10.1016/ 
S0167-4730(97)00021-0.
[6] Frangopol DM, Kong JS, Gharaibeh ES. Reliability-based life-cycle management of 

highway bridges. J Comput Civ Eng 2001;15:27–34. https://doi.org/10.1061/ 
(asce)0887-3801(2001)15:1(27).
[7] Ibrahim AR, Lu Y, Makhloof DA. Safety assessment of reinforced concrete 

structures incorporating material property variability. Reliab Eng Syst Saf 2026; 
272:112658. https://doi.org/10.1016/j.ress.2026.112658.
[8] Th¨ons S. On the value of monitoring information for the structural integrity and 

risk management. Comput-Aided Civ Infrastruct Eng 2018;33:79–94. https://doi. 
org/10.1111/mice.12332.
[9] Zonta D, Glisic B, Adriaenssens S. Value of information: impact of monitoring on 

decision-making. Struct Control Health Monit 2014;21:1043–56. https://doi.org/ 
10.1002/stc.1631.
[10] Xu Y, Wei S, Bao Y, Li H. Automatic seismic damage identification of reinforced 

concrete columns from images by a region-based deep convolutional neural 
network. Struct Control Health Monit 2019;26:e2313. https://doi.org/10.1002/ 
stc.2313.
[11] Luque J, Straub D. Risk-based optimal inspection strategies for structural systems 

using dynamic bayesian networks. Struct Saf 2019;76:68–80. https://doi.org/ 
10.1016/j.strusafe.2018.08.002.
[12] Ghadimzadeh Alamdari A, Ebrahimkhanlou A. A multi-scale robotic approach for 

precise crack measurement in concrete structures. Autom Constr 2024;158: 
105215. https://doi.org/10.1016/j.autcon.2023.105215.
[13] Tang Y, Huang Z, Chen Z, Chen M, Zhou H, Zhang H, et al. Novel visual crack width 

measurement based on backbone double-scale features for improved detection 
automation. Eng Struct 2023;274:115158. https://doi.org/10.1016/j. 
engstruct.2022.115158.
[14] Schneider R, Th¨ons S, Straub D. Reliability analysis and updating of deteriorating 

systems with subset simulation. Struct Saf 2017;64:20–36. https://doi.org/ 
10.1016/j.strusafe.2016.09.002.
[15] Khan MS, Ghosh S, Caprani C, Ghosh J. Sensitivity of value of information to model 

and measurement errors. ASCE-ASME J Risk Uncertain Eng Syst Part Civ Eng 2020; 
6:04020038. https://doi.org/10.1061/AJRUA6.0001086.
[16] Tonelli D, Verzobio A, Bolognani D, Cappello C, Glisic B, Zonta D, et al. The 

conditional value of information of SHM: what if the manager is not the owner?. In: 
Proceedings SPIE 10600Health Monitoring of Structural and Biological Systems. 
XII; 2018. 106002D. https://doi.org/10.1117/12.2296614.
[17] Hughes AJ. On risk-based decision-making for structural health monitoring. PhD 

Thesis. Sheffield, UK: University of Sheffield; 2022.
[18] Long J, Shelhamer E, Darrell T. Fully convolutional networks for semantic 

segmentation. Proceedings of the IEEE Conference on Computer Vision and Pattern 
Recognition (CVPR). 2015. p. 3431–40.
[19] Ronneberger O, Fischer P, Brox T. U-Net: convolutional networks for biomedical 

image segmentation. In: Navab N, Hornegger J, Wells WM, Frangi AF, editors. Med. 
image comput. comput.-assist. interv. - MICCAI 2015. Med. image comput. 
comput.-assist. interv. - MICCAI 2015, 9351. Cham: Springer International 
Publishing; 2015. p. 234–41. https://doi.org/10.1007/978-3-319-24574-4_28.
[20] Yuan H, Jin T, Ye X. Modification and evaluation of attention-based deep neural 

network for structural crack detection. Sensors 2023;23:6295. https://doi.org/ 
10.3390/s23146295.
[21] Oktay O, Schlemper J, Le Folgoc L, Lee M, Heinrich M, Misawa K, et al. Attention 

U-Net: learning where to look for the pancreas. in: Medical Imaging withDeep 
Learning (MIDL). 2018.
[22] Kang DH, Cha Y-J. Efficient attention-based deep encoder and decoder for 

automatic crack segmentation. Struct Health Monit 2022;21:2190–205. https:// 
doi.org/10.1177/14759217211053776.
[23] Zhu Y, Shu J, Ding W, Yue C, Lu Y, Zhang J. A crack detection and quantification 

framework for high-resolution images using Mamba and unmanned devices. 
Comput-Aided Civ Infrastruct Eng 2025;40:5672–97. https://doi.org/10.1111/ 
mice.70118.
[24] AL-Qadri M, Gao P, Zhang H, Zhao Z, Chen L, Cen F, et al. Comparison of U-Net and 

fully Convolutional Networks (FCN) for concrete cracks detection using raw images 
under various conditions. J Intell Fuzzy Syst Appl Eng Technol 2025;49:527–39. 
https://doi.org/10.3233/JIFS-239709.
[25] Lee SB, Lee DH, Kim J. An exploratory study on imaging resolution, operational 

parameters, and measurement uncertainty in UAV-based crack inspection. Sensors 
2026;26:1031. https://doi.org/10.3390/s26031031.
[26] Chaiyasarn K, Buatik A, Mohamad H, Zhou M, Kongsilp S, Poovarodom N. 

Integrated pixel-level CNN-FCN crack detection via photogrammetric 3D texture 
mapping of concrete structures. Autom Constr 2022;140:104388. https://doi.org/ 
10.1016/j.autcon.2022.104388.
[27] Gal Y, Ghahramani Z. Dropout as a bayesian approximation: representing model 

uncertainty in deep learning. 33rd Int Conf Mach Learn ICML 2016 2016;3: 
1651–60.
[28] Lakshminarayanan B, Pritzel A, Blundell C. Simple and scalable predictive 

uncertainty estimation using deep ensembles. in: Advances in Neural Information 
Processing Systems 30 (NeurIPS 2017). 2017. p. 6402–13.

[29] Basora L, Viens A, Chao MA, Olive X. A benchmark on uncertainty quantification 

for deep learning prognostics. Reliab Eng Syst Saf 2025;253:110513. https://doi. 
org/10.1016/j.ress.2024.110513.
[30] Ochella S, Dinmohammadi F, Shafiee M. Bayesian neural networks for uncertainty 

quantification in remaining useful life prediction of systems with sensor 
monitoring. Adv Mech Eng 2024;16:16878132241239802. https://doi.org/ 
10.1177/16878132241239802.
[31] Nguyen KTP, Medjaher K, Gogu C. Probabilistic deep learning methodology for 

uncertainty quantification of remaining useful lifetime of multi-component 
systems. Reliab Eng Syst Saf 2022;222:108383. https://doi.org/10.1016/j. 
ress.2022.108383.
[32] Yaoyama T, Itoi T, Iyama J. Hierarchical bayesian model updating using dirichlet 

process mixtures for structural damage localization. Mech Syst Signal Process 
2026;248:114020. https://doi.org/10.1016/j.ymssp.2026.114020.
[33] Pearl J. Probabilistic Reasoning in Intelligent Systems: Networks of Plausible 

Inference. San Francisco, CA: Morgan Kaufmann; 1988. https://doi.org/10.101 
6/C2009-0-27609-4.
[34] Mrad AB, Delcroix V, Piechowiak S, Leicester P, Abid M. An explication of 

uncertain evidence in Bayesian networks: likelihood evidence and probabilistic 
evidence: uncertain evidence in Bayesian networks. Appl Intell 2015;43:802–24. 
https://doi.org/10.1007/s10489-015-0678-6.
[35] Chan H, Darwiche A. On the revision of probabilistic beliefs using uncertain 

evidence. Artif Intell 2005;163:67–90. https://doi.org/10.1016/j. 
artint.2004.09.005.
[36] Tan J-L, Fang S-E. Evolutionary safety evaluation of a truss bridge using dynamic 

bayesian networks. Reliab Eng Syst Saf 2025;262:111201. https://doi.org/ 
10.1016/j.ress.2025.111201.
[37] Wu S, Zhang Q, Li B, Zhang L, Zheng W, Li Z, et al. Reliability analysis of subsea 

wellhead system subject to fatigue and degradation during service life. Reliab Eng 
Syst Saf 2023;239:109494. https://doi.org/10.1016/j.ress.2023.109494.
[38] Bakhtiari S, Najafi MR, Goda K, Peerhossaini H. A dynamic Bayesian network 

approach to characterize multi-hazard risks and resilience in interconnected 
critical infrastructures. Reliab Eng Syst Saf 2025;257:110815. https://doi.org/ 
10.1016/j.ress.2025.110815.
[39] Tran TB, Bastidas-Arteaga E, Schoefs F. Improved bayesian network configurations 

for probabilistic identification of degradation mechanisms: application to chloride 
ingress. Struct Infrastruct Eng 2016;12:1162–76. https://doi.org/10.1080/ 
15732479.2015.1086387.
[40] Guo HY, Dong Y, Bastidas-Arteaga E. Mixed Bayesian Network for reliability 

assessment of RC structures subjected to environmental actions. Struct Saf 2024; 
106:102392. https://doi.org/10.1016/j.strusafe.2023.102392.
[41] Bismut E, Straub D. Optimal adaptive inspection and maintenance planning for 

deteriorating structural systems. Reliab Eng Syst Saf 2021;215:107891. https:// 
doi.org/10.1016/j.ress.2021.107891.
[42] Lee D, Kwon K. Dynamic bayesian network model for comprehensive risk analysis 

of fatigue-critical structural details. Reliab Eng Syst Saf 2023;229:108834. https:// 
doi.org/10.1016/j.ress.2022.108834.
[43] Campari A, Ustolin F, Alvaro A, Paltrinieri N. Inspection of hydrogen transport 

equipment: a data-driven approach to predict fatigue degradation. Reliab Eng Syst 
Saf 2024;251:110342. https://doi.org/10.1016/j.ress.2024.110342.
[44] Arcieri G, Hoelzl C, Schwery O, Straub D, Papakonstantinou KG, Chatzi E. Bridging 

POMDPs and bayesian decision making for robust maintenance planning under 
model uncertainty: an application to railway systems. Reliab Eng Syst Saf 2023; 
239:109496. https://doi.org/10.1016/j.ress.2023.109496.
[45] Straub D. Value of information analysis with structural reliability methods. Struct 

Saf 2014;49:75–85. https://doi.org/10.1016/j.strusafe.2013.08.006.
[46] Nielsen JS. Value of information of structural health monitoring with temporally 

dependent observations. Struct Health Monit 2022;21:165–84. https://doi.org/ 
10.1177/14759217211030605.
[47] Morato PG, Papakonstantinou KG, Andriotis CP, Nielsen JS, Rigo P. Optimal 

inspection and maintenance planning for deteriorating structural components 
through dynamic Bayesian networks and Markov decision processes. Struct Saf 
2022;94:102140. https://doi.org/10.1016/j.strusafe.2021.102140.
[48] Di Francesco D, Chryssanthopoulos M, Faber MH, Bharadwaj U. Decision-theoretic 

inspection planning using imperfect and incomplete data. Data-Centric Eng 2021;2: 
e18. https://doi.org/10.1017/dce.2021.18.
[49] Malings C, Pozzi M. Value of information for spatially distributed systems: 

application to sensor placement. Reliab Eng Syst Saf 2016;154:219–33. https://doi. 
org/10.1016/j.ress.2016.05.010.
[50] Schneider M, Halekotte L, Comes T, Lichte D, Fiedrich F. Emergency Response 

Inference mapping (ERIMap): a Bayesian network-based method for dynamic 
observation processing. Reliab Eng Syst Saf 2025;255:110640. https://doi.org/ 
10.1016/j.ress.2024.110640.
[51] Xu J, Dang C. A novel fractional moments-based maximum entropy method for 

high-dimensional reliability analysis. Appl Math Model 2019;75:749–68. https:// 
doi.org/10.1016/j.apm.2019.06.037.
[52] Kamariotis A, Tatsis K, Chatzi E, Goebel K, Straub D. A metric for assessing and 

optimizing data-driven prognostic algorithms for predictive maintenance. Reliab 
Eng Syst Saf 2024;242:109723. https://doi.org/10.1016/j.ress.2023.109723.
[53] Flint MM, Baker JW, Billington SL. A modular framework for performance-based 

durability engineering: from exposure to impacts. Struct Saf 2014;50:78–93. 
https://doi.org/10.1016/j.strusafe.2014.03.003.
[54] Guo HY, Dong Y, Gu XL. Durability assessment of reinforced concrete structures 

considering global warming: a performance-based engineering and experimental 
approach. Constr Build Mater 2020;233:117251. https://doi.org/10.1016/j. 
conbuildmat.2019.117251.

23 
```

## PDF Page 024

```text
H. Guo et al.                                                                                                                                                                                                                                     
Reliability Engineering and System Safety 278 (2027) 113459 

[55] Guo HY, Jiang C, Gu XL, Dong Y, Zhang WP. Time-dependent reliability analysis of 

reinforced concrete beams considering marine environmental actions. Eng Struct 
2023;288:116252. https://doi.org/10.1016/j.engstruct.2023.116252.
[56] Xi Y, Baˇzant ZP, Jennings HM. Moisture diffusion in cementitious materials 

adsorption isotherms. Adv Cem Based Mater 1994;1:248–57. https://doi.org/ 
10.1016/1065-7355(94)90033-7.
[57] Liu T, Weyers RW. Modeling the dynamic corrosion process in chloride 

contaminated concrete structures. Cem Concr Res 1998;28:365–79. https://doi. 
org/10.1016/S0008-8846(98)00259-2.
[58] Vidal T, Castel A, François R. Analyzing crack width to predict corrosion in 

reinforced concrete. Cem Concr Res 2004;34:165–74. https://doi.org/10.1016/ 
S0008-8846(03)00246-1.
[59] Kwon SJ, Na UJ, Park SS, Jung SH. Service life prediction of concrete wharves with 

early-aged crack: probabilistic approach for chloride diffusion. Struct Saf 2009;31: 
75–83. https://doi.org/10.1016/j.strusafe.2008.03.004.
[60] Bazant ZP, Sener S, Kim JK. Effect of cracking on drying permeability and 

diffusivity of concrete. ACI Mater J 1987;84:351–7. https://doi.org/10.14359/ 
1739.
[61] Guo HY, Dong Y. Dynamic Bayesian network for durability of reinforced concrete 

structures in long-term environmental exposures. Eng Fail Anal 2022;142:106821. 
https://doi.org/10.1016/j.engfailanal.2022.106821.
[62] Wang J, Chen Z, Guo H, Dai J-G. A geometry-aware crack width quantification 

model for concrete structures based on attention-ResNet-UNet segmentation. Struct 
Control Health Monit 2026. https://doi.org/10.1155/stc/5802814.

[63] Tomaszkiewicz K, Owerko T. A pre-failure narrow concrete cracks dataset for 

engineering structures damage classification and segmentation. Sci Data 2023;10: 
925. https://doi.org/10.1038/s41597-023-02839-z.
[64] Silverman BW. Density Estimation for Statistics and Data Analysis. London: 

Chapman and Hall; 1986.
[65] Schmidt MT, Liu Y. Hierarchical dirichlet processes for moment-independent 

global sensitivity analysis. Reliab Eng Syst Saf 2026;272:112656. https://doi.org/ 
10.1016/j.ress.2026.112656.
[66] Liao JG, Wu Y, Lin Y. Improving Sheather and Jones’ bandwidth selector for 

difficult densities in kernel density estimation. J Nonparametric Stat 2010;22: 
105–14. https://doi.org/10.1080/10485250903194003.
[67] Jakubowski J, Tomczak K. Dataset for developing deep learning models to assess 

crack width and self-healing progress in concrete. Sci Data 2025;12:165. https:// 
doi.org/10.1038/s41597-025-04485-z.
[68] Utkin LV, Kozine I. On new cautious structural reliability models in the framework 

of imprecise probabilities. Struct Saf 2010;32:411–6. https://doi.org/10.1016/j. 
strusafe.2010.08.004.
[69] Troffaes MCM, Walter G, Kelly D. A robust Bayesian approach to modeling 

epistemic uncertainty in common-cause failure models. Reliab Eng Syst Saf 2014; 
125:13–21. https://doi.org/10.1016/j.ress.2013.05.022.
[70] Coolen FPA. An imprecise Dirichlet model for bayesian analysis of failure data 

including right-censored observations. Reliab Eng Syst Saf 1997;56:61–8. https:// 
doi.org/10.1016/S0951-8320(96)00131-7.
[71] Luping T, Nilsson LO. Chloride binding capacity and binding isotherms of OPC 

pastes and mortars. Cem Concr Res 1993;23:247–53. https://doi.org/10.1016/ 
0008-8846(93)90089-R.

24 
```
