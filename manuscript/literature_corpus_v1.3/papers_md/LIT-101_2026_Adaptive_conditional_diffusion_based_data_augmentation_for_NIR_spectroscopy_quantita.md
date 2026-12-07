---
paper_id: "LIT-101"
original_filename: "2026 Adaptive conditional diffusion-based data augmentation for NIR spectroscopy quantitative analysis under limited labeled samples.pdf"
original_relative_path: "papers/2026 Adaptive conditional diffusion-based data augmentation for NIR spectroscopy quantitative analysis under limited labeled samples.pdf"
original_pdf_sha256: "e46d0e0d69fd23d35ec80c8613362de4db38a8ce6422f23a8b602925d8290f9c"
title: "Adaptive conditional diffusion-based data augmentation for NIR spectroscopy quantitative analysis under limited labeled samples"
authors: "Peng Li"
year: 2026
journal_or_conference: "Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy"
doi: "10.1016/j.saa.2026.128647"
pdf_page_count: 16
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Contents lists available at ScienceDirect
Spectrochimica Acta Part A:  
Molecular and Biomolecular Spectroscopy

journal homepage: www.journals.elsevier.com/spectrochimica-acta-part-a- 

molecular-and-biomolecular-spectroscopy

Adaptive conditional diffusion-based data augmentation for NIR 
spectroscopy quantitative analysis under limited labeled samples

Peng Li d, Hao Zhang c,d, Jinlong Duan a,b,c, Xin Wang e, Yao Qin a,b,c, Mingxing Li a,b,c,  
Dandan Zhai d, Xile Cheng f, Yu Yang a,b,c,d,*

a Key Laboratory of Grain Information Processing and Control, Ministry of Education, Henan University of Technology, Zhengzhou 450001, China
b Henan Key Laboratory of Grain Photoelectric Detection and Control, Henan University of Technology, Zhengzhou 450001, China
c College of Information Science and Engineering, Henan University of Technology, Zhengzhou 450001, China
d Institute for Complexity Science, Henan University of Technology, Zhengzhou 450001, China
e School of Physics and Electronic Electrical Engineering, Huaiyin Normal University, Huai'an 223300, China
f Kaifeng Hospital of Traditional Chinese Medicine, Kaifeng 475000, China

H I G H L I G H T S
G R A P H I C A L A B S T R A C T

• Proposes 
an 
Adaptive 
Conditional 
Diffusion Model (ACDM) for generating 
NIR spectra under continuous regression 
labels.
• Hybrid conditioning combines classifier- 
free guidance and FiLM to improve 
sensitivity to label variations.
• Develops a label-guided adaptive noise 
injection network (CGN) to improve 
controllability and generation accuracy.
• Incorporates SE modules to recalibrate 
spectral features, enhancing generated 
spectra fidelity.
• Demonstrates superior regression per­
formance under limited labeled samples 
across multiple datasets.

A R T I C L E I N F O

A B S T R A C T

Keywords:
Quality control
Near-infrared spectroscopy
Conditional diffusion model
Data augmentation
Quantitative regression

Accurate quantification of key chemical constituents is critical for quality control in food and pharmaceutical 
products, yet conventional analytical methods are often destructive, time-consuming, and costly. Combining 
near-infrared (NIR) spectroscopy with deep learning shows strong potential for quantitative regression. However, 
labeled spectra typically require expensive, labor-intensive reference assays, resulting in limited training data 
that constrain model training, generalization, and real-world deployment. Although data augmentation can 
mitigate small-sample issues, existing generative approaches often struggle with stable synthesis and precise 
conditional control under continuous regression labels, which may cause spectrum–label inconsistency and limit 
downstream gains. To address these challenges, we propose an Adaptive Conditional Diffusion Model (ACDM) 
for NIR spectral generation with continuous regression conditioning, designed for regression-oriented augmen­
tation. ACDM integrates robust conditioning via classifier-free guidance and Feature-wise Linear Modulation 
(FiLM), label-guided adaptive noising through a condition-guided noise injection network, spectral feature 

* Corresponding author at: Key Laboratory of Grain Information Processing and Control, Henan University of Technology, 100 Lianhua Street, Zhengzhou, Henan 
Province 450001, China.

E-mail address: yangxiangyu1168@haut.edu.cn (Y. Yang). 

https://doi.org/10.1016/j.saa.2026.128647
Received 10 June 2026; Received in revised form 19 August 2026; Accepted 22 August 2026  

Available online 23 August 2026 
1386-1425/© 2026 Published by Elsevier B.V. 
```

## PDF Page 002

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

recalibration using Squeeze-and-Excitation modules to preserve fine-grained absorption structures, and an 
improved one-dimensional U-Net tailored to NIR signals. Experiments on three representative NIR regression 
datasets (American ginseng, corn kernel, and tablet samples) show that ACDM generates spectra with high 
distributional consistency and spectral-shape fidelity. More importantly, ACDM-based augmentation consistently 
improves regression performance. Under the highest-performing predefined augmentation setting, ResNet1D 
achieves R2 values of 0.9462, 0.9370, and 0.9311 on the three datasets, with low prediction errors and stable 
residual behavior. These results demonstrate that ACDM effectively enhances NIR regression under limited 
labeled data in the three evaluated sample systems and supports its potential for regression-oriented spectral 
augmentation.

1. Introduction

Foods, pharmaceuticals, and related health products serve as essen­
tial material foundations for nutritional intake and health maintenance, 
and their quality evaluation relies heavily on the content and stability of 
key chemical constituents [1,2]. Among these, major compositional 
components such as proteins, sugars, and moisture are important in­
dicators for assessing food quality and nutritional value, whereas active 
pharmaceutical ingredients (APIs) and related quality attributes directly 
influence the efficacy and safety of pharmaceuticals and health products 
[3,4]. Traditionally, the quantitative determination of these constituents 
has relied mainly on chemical analytical methods such as high- 
performance liquid chromatography (HPLC) and mass spectrometry 
(MS) [5,6]. Although these methods offer high analytical accuracy, they 
are typically destructive and involve relatively long analytical cycles 
[7]. As the food and pharmaceutical industries increasingly move to­
ward large-scale and intelligent manufacturing, the demand for 
analytical techniques capable of enabling rapid, non-destructive, and 
highly reproducible determination of key constituents continues to 
grow.

Near-infrared spectroscopy (NIR) characterizes the chemical struc­
ture of samples by capturing molecular vibration signals associated with 
chemical bonds [8]. The quantitative analytical techniques that inte­
grate NIR spectroscopy with chemometric methods, particularly ma­
chine learning and deep learning, have been widely applied in the food 
and pharmaceutical fields [9,10]. However, the effective training of 
deep learning models typically relies on large-scale and high-quality 
labeled datasets [11]. In NIR quantitative analysis tasks, reference la­
bels are usually obtained through standardized physicochemical assays, 
which are both costly and time-consuming. Consequently, the avail­
ability of labeled NIR spectra is often practically constrained. This lim­
itation is particularly relevant to deep-learning-based quantitative 
analysis, where reliable modeling of the relationships between high- 
dimensional spectra and continuously distributed physicochemical 
properties depends strongly on the availability of sufficient labeled data.

To alleviate the data scarcity caused by limited labeled samples, 
various spectral data augmentation methods have been proposed. Con­
ventional spectral perturbation augmentation approaches are generally 
based on signal-processing operations, such as additive noise injection 
or sample interpolation [12]. Furthermore, learning-based data syn­
thesis using generative models has emerged as an important research 
direction for spectral data augmentation. Variational autoencoders 
(VAEs) generate virtual spectra by learning the latent distribution of 
spectral data, whereas generative adversarial networks (GANs) synthe­
size spectra and their corresponding labels through an adversarial 
training mechanism to approximate the real data distribution [13–15]. 
These approaches have been applied in tasks such as spectroscopic 
calibration modeling and food constituent analysis to expand training 
datasets and improve model prediction performance [16–18]. However, 
VAEs may produce over-smoothed spectra with limited fine-detail fi­
delity, while GANs may suffer from training instability and mode 
collapse, which may hinder reliable spectral generation.

Recent years have witnessed the emergence of diffusion models as a 
promising generative paradigm for continuous-label data generation. 

Compared with VAE- and GAN-based approaches, diffusion models are 
generally capable of preserving fine-grained structural details in 
generated samples while offering higher training stability and improved 
generation fidelity [19–21]. Owing to these advantages, diffusion 
models have increasingly been explored for data generation across 
various domains. For instance, Zhang et al. [22] proposed a diffusion- 
based framework for agricultural image generation to address the dif­
ficulty of acquiring agricultural datasets, while Yang et al. [23] applied 
diffusion models to NIR spectral generation and demonstrated their 
effectiveness in improving the recognition and classification of herbal 
medicine–food homologous samples. More importantly, Ding et al. [24]
extended diffusion models to continuous conditional settings, showing 
that diffusion-based generation can better model high-dimensional data 
under scalar regression labels. Nevertheless, generating NIR spectra 
under continuous regression labels still faces several challenges: 
continuous labels often exhibit subtle differences and lack clear 
boundaries; the use of a unified global noise schedule ignores label- 
dependent spectral variability and differences in learning difficulty 
across label ranges; and existing backbone networks lack the ability to 
emphasize informative absorption bands while suppressing redundant 
spectral regions.

To address these challenges, this study proposes an Adaptive Con­
ditional Diffusion Model (ACDM) for generating NIR spectra under 
continuous regression labels and supporting regression-oriented data 
augmentation. Using corn kernels, American ginseng, and pharmaceu­
tical tablets as experimental datasets, the proposed ACDM is compared 
with several representative generative models to evaluate its effective­
ness in improving regression prediction performance under limited 
labeled samples. Specifically, ACDM incorporates the following key 
designs:

(1) A conditioning mechanism that combines a classifier-free strat­
egy and Feature-wise Linear Modulation (FiLM), which enhances 
sensitivity to variations in continuous labels;

(2) A label-guided adaptive noise mechanism implemented through 
a condition-guided noise injection network (CGN);

(3) A spectral feature recalibration strategy that introduces Squeeze- 
and-Excitation (SE) modules to improve the structural fidelity of 
generated spectra;

(4) An improved one-dimensional U-Net architecture designed to 
enhance denoising capability and spectral generation quality.

2. Materials and methods

2.1. Sample preparation and data acquisition

2.1.1. Sample preparation
The American ginseng samples were obtained from Henan Zhangz­
hongjing Pharmacy Co., Ltd. (Zhengzhou, China), and their geograph­
ical origins were authenticated by specialists from the Kaifeng Hospital 
of Traditional Chinese Medicine. The samples were collected from four 
widely recognized cultivation regions: Wendeng District, Weihai City 
(Shandong, China); Baishan City (Jilin, China); Montreal (Canada); and 
Wisconsin (USA). Whole ginseng roots were cut into thin slices (~1 mm 
thick, 8.2–15.6 mm in diameter). A total of 70–75 samples were 

2 
```

## PDF Page 003

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 1. The average spectra of (a) American ginseng; (b) corn kernel; and (c) tablet.

prepared from each region, yielding 291 samples overall. Corn kernel 
samples were collected from eight agriculturally important regions in 
China with substantial geographical and climatic diversity, including 
Anyang and Hebi (Henan Province), Bozhou (Anhui Province), Heze 
(Shandong Province), Hengshui and Handan (Hebei Province), as well 
as Jiamusi and Qiqihar (Heilongjiang Province). In total, 356 bags of 
samples were prepared; all were sealed immediately after preparation 
and stored at 2 ◦C. For both the American ginseng and corn kernel 
samples, after each experimental operation, the samples were promptly 
returned to refrigerated storage to minimize environmental perturba­
tions and to maintain consistent sample conditions throughout the 
study.

In addition to the self-collected American ginseng and corn kernel 
samples, a public tablet NIR dataset was also used in this study. The 
dataset was obtained from the open spectral repository maintained by 
Eigenvector Research Inc. (https://eigenvector.com/resources/data-se 
ts/) and comprises 655 tablet samples, with the reference values cor­
responding to the APIs contents provided by the database. The intact- 
tablet spectra were acquired in diffuse-transmission mode using a Foss 
NIRSystems Multitab spectrometer. Only spectra collected using the 
second instrument were analyzed. The original tablet spectra cover 
600–1898 nm at a spectral resolution of 2 nm, yielding 650 wavelength 
variables. To reduce noise at longer wavelengths, the spectra were 
cropped by removing the 1720–1898 nm region, retaining 600–1720 nm 
for subsequent analysis. The cropped spectra were then downsampled 
using a sliding-window strategy, resulting in 280 wavelength variables 
for model development.

2.1.2. NIR spectral data acquisition
NIR spectra of the American ginseng samples were acquired using a 
DA 7250 diode-array NIR analyzer (Perten, Sweden), operating over a 
wavelength range of 950–1650 nm. Prior to measurement, the instru­
ment was warmed up for 30 min to ensure stable optical performance, 
and the samples were equilibrated at 22 ◦C for 10 min to minimize 
temperature-related spectral fluctuations. During acquisition, the 
ginseng samples were randomly placed on the sampling tray and illu­
minated by a tungsten–halogen light source. Each sample was scanned 
twice on a rotating platform to improve measurement repeatability and 
signal stability. The system provides an original spectral resolution of 
0.5 nm, yielding 1401 spectral variables per sample. To reduce data 
redundancy and improve modeling efficiency, the raw spectra were 
subsequently downsampled using a sliding-window strategy with a step 
size of 5, resulting in 280 spectral variables for subsequent analysis. NIR 
spectra of the corn kernel samples were collected using an SW2860 
spectrometer (OTO Photonics Inc., Taiwan), covering the 900–1700 nm 
wavelength range. The instrument offers an approximate spectral reso­
lution of 3.2 nm, producing 248 spectral variables per scan. Before 
spectral acquisition, all corn kernel samples were conditioned at 25 ◦C 

for at least 30 min to mitigate temperature-induced spectral variability. 
Each bag of kernels was scanned three times, and the resulting spectra 
were averaged to obtain a representative NIR spectrum for each sample.

Fig. 1 presents the mean NIR spectra of the three datasets together 
with their standard-deviation envelopes, where the blue solid line de­
notes the average spectrum and the red and green dashed lines represent 
the mean ± 1 standard deviation. From left to right, the spectra corre­
spond to American ginseng, corn kernels, and tablet samples. For the 
American ginseng samples, distinct absorption features are observed at 
approximately 1200 nm, 1466 nm, and 1571 nm, which are mainly 
associated with C–H stretching and/or bending vibrations, vibrational 
contributions from water molecules and C–H combination bands, and 
more complex functional-group vibrations such as aromatic C–H and 
O–H, respectively. Owing to the compositional complexity of ginseng, 
variations in the content and composition of major bioactive constitu­
ents (e.g., ginsenosides) among different geographical origins lead to 
differences in spectral intensities and profiles in these regions, providing 
informative signatures for origin discrimination and compositional 
characterization [25]. The mean spectra of corn kernels exhibit broad 
and well-defined absorption bands in the 960–1020 nm, 1200 nm, 
1400–1450 nm, and 1650 nm regions; the 960–1020 nm range is pri­
marily associated with O–H combination bands and higher overtones of 
water, the strong absorption near 1450 nm corresponds to the first 
overtone of O–H stretching and is sensitive to moisture content and 
water–matrix interactions, the feature around 1200 nm is commonly 
linked to C–H and O–H combination bands of carbohydrate and 
polysaccharide structures, and the band near 1650 nm can be attributed 
to combination bands and overtones of C–H and N–H stretching in 
protein- and lipid-related structures, collectively reflecting variations in 
moisture, starch, and protein contents that are critical to corn-kernel 
quality [26]. In the publicly available tablet NIR dataset, the mean 
spectrum displays multiple broadband absorption features across 
600–1720 nm, which mainly arise from the characteristic NIR absorp­
tion behavior of hydrogen-containing chemical bonds; from a physical 
perspective, these absorptions predominantly originate from overtone 
and combination bands of fundamental O–H and C–H vibrations. As 
tablets are compacted solid systems, their NIR spectra are influenced not 
only by chemical composition but also by physical factors such as par­
ticle size, compaction density, and light-scattering effects, resulting in 
relatively smooth spectral profiles with broadly distributed absorption 
bands.

2.1.3. Determination of key internal compositions
The key internal compositions of American ginseng and corn kernels 
were determined using standardized chemical analytical methods. For 
American ginseng samples, the primary compounds were identified as 
ginsenosides, and their contents were quantified using HPLC. The 
analyzed ginsenosides included protopanaxadiol-type (PPD: Rb1, Rc, 

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 2. The forward noise addition and backward denoising processes.

Rb2, Rd) and protopanaxatriol-type (PPT: Rg1, Re) compounds. After 
acquisition of the initial NIR spectra, the samples were ground and 
passed through an 80-mesh sieve. A 100 mg portion of each sample was 
extracted with 3 mL of 20% (v/v) anhydrous ethanol solution using 
ultrasonic extraction at 50 ◦C for 60 min (40 kHz, 100 W). The extracts 
were then centrifuged at 12,000 rpm for 15 min at 25 ◦C and filtered 
through a 0.45 μm membrane filter. HPLC analysis was performed using 
a Shimadzu LC-2030C 3D Plus system (Japan) equipped with an Agilent 
XDB-C18 column (4.6 × 150 mm, 5 μm). The mobile phase consisted of 
acetonitrile (A) and water (B) with a gradient elution program of 0–20 
min, 20% A; 20–35 min, 20%–35% A; and 35–42 min, 35% A. The 
column temperature was maintained at 30 ◦C, the flow rate was set to 
1.0 mL/min, the injection volume was 10 μL, and detection was carried 
out at 203 nm.

For corn kernel samples, after spectral acquisition, kernels from the 
same bag were oven-dried at 50 ◦C to constant weight. Crude protein 
content was subsequently determined using the micro-Kjeldahl method. 
Approximately 300 mg of oven-dried corn flour was digested with 3 g of 
a catalyst mixture (K₂SO₄/CuSO₄, 5:1, w/w) and 10 mL of concentrated 
H₂SO₄ until the solution became clear. After cooling, the digest was 
diluted to approximately 50 mL with distilled water and alkalized with 
40 mL of 40% NaOH. The ammonia released during distillation was 
collected in 25 mL of 4% boric acid containing a mixed indicator and 
titrated with 0.1 N HCl. Nitrogen content was calculated from the 
titration results, and crude protein content was obtained by multiplying 
the nitrogen content by 6.25 [27].

2.2. Adaptive conditional diffusion model (ACDM)

2.2.1. Classic conditional denoising diffusion generative model
Conditional denoising diffusion generative models originate from 

diffusion probabilistic modeling and nonequilibrium thermodynamics 
[28]. Their core idea is to formulate data generation as a progressive 
denoising process, in which the original data are recovered by reversing 
a gradually noised diffusion trajectory. As illustrated in Fig. 2, the 
conditional diffusion model consists of a forward diffusion process and a 
reverse denoising process. In the forward process, a clean NIR spectrum 
x0 is progressively corrupted by injecting Gaussian noise over T time­

steps, producing increasingly noisy spectra {xt}T

t=1. This corruption can 
be written as a Markov chain: 

(

)

xt;
1 −βt
√

q(xt|xt−1) = N

xt−1, βtІ

, t = 1, …, T
(1) 

where βt ∈(0, 1) denotes a predefined noise schedule. Let αt = 1 −βt 
and αt = ∏t

s=1αs. Then xt admits a closed-form expression: 

xt =
αt
√

x0 +
1 −αt
√

ϵ, ϵ ∼N (0, I)
(2) 

As t increases, the injected noise dominates and xT approaches 
N (0, I).

In the reverse process, starting from xT ∼N (0, I), the model itera­
tively denoises to generate spectra consistent with the data distribution 
under condition y. Since pθ(xt−1|xt, y) is intractable, it is parameterized 
by a conditional neural denoiser (typically a U-Net) that predicts 
ϵθ(xt, t, y) and updates: 

xt−1 = xt −
βt
√

ϵθ(xt, t, y)

1 −βt
√
(3) 

Repeating Eq. (3) from t = T down to t = 1 gradually removes noise 
and yields an NIR spectrum conforming to y.

Fig. 3. Examples of real spectra with highly similar profiles but distinctly different reference labels. (a) American ginseng; (b) Corn kernel; (c) Tablet.

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 4. Overall framework of the proposed ACDM.

Fig. 5. Key components of the proposed ACDM.

2.2.2. Limitations under continuous regression labels
The conditional diffusion model for NIR spectra proposed by Yang 
et al. [23] was primarily developed for spectral generation under 
discrete class conditions and subsequent classification. In this model, 
each discrete class is represented by a learnable embedding vector, 
which is combined with the timestep embedding and then injected into 
the residual blocks through additive modulation. Although this strategy 
is suitable for conditional generation tasks with well-defined class 
boundaries, its direct application to continuous-label NIR spectral 
regression and data augmentation has several limitations. Continuous 
reference values often differ only subtly and exhibit inherent ordinal 
relationships and local continuity, which are difficult to adequately 
represent using discrete embedding lookup and additive condition in­
jection. As illustrated in Fig. 3, highly similar spectral profiles can 
correspond to distinctly different reference values, indicating that 
quantitative information may be encoded in subtle spectral differences. 
In addition, the model in [23] applies the same predefined forward- 
noising process to all samples and does not explicitly account for dif­
ferences in spectral variability across different label conditions. Its 

residual blocks also lack an explicit feature-channel recalibration 
mechanism.

To address these issues, this study proposes ACDM, which integrates 
FiLM-based conditional embedding, CGN, SE modules, and an enhanced 
1D U-Net architecture for continuous-label NIR spectral generation.

2.2.3. The architecture of the adaptive conditional diffusion model
Fig. 4 illustrates the overall reverse-generation pipeline of the pro­
posed ACDM for NIR spectral synthesis. The reverse process is initialized 
from Gaussian noise sampled from a standard normal distribution, 
which has the same dimensionality as an NIR spectrum. At each time­
step t, the current latent variable xt and a conditioning embedding c are 
fed into the denoiser to predict the noise component and perform one- 
step denoising. Repeating this procedure from t = T down to t = 1 
yields the final generated NIR spectrum x0. The construction of the 
conditioning embedding c is illustrated in Fig. 5(b), and the denoiser 
architecture is detailed in Fig. 6.

To address the mismatch between a global noise schedule and 
continuous regression conditioning, ACDM introduces CGN (Fig. 5(a)) to 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 6. Improved 1D U-Net architecture in ACDM.

model label-dependent differences in local spectral variability. The real 
training spectra are first standardized wavelength-wise. For each refer­
ence label yi, a local neighborhood is constructed using training samples 
with nearby reference values. A wavelength-wise local linear relation­
ship between the reference labels and the standardized spectral re­
sponses is then fitted within this neighborhood, and v

(

)

is defined as 
the mean squared residual across the local spectra and wavelength 
variables after removing this local linear trend. The average residual 

yi

∑N

(

)

variability over the real training set is defined as v = 1

, where 
N denotes the number of real training samples. The target noise scaling 
factor is then defined as 

i=1 v

yi

N

(

(

√
) )

0.5,
v(y)

2.0, max

(4) 

σ*(y) = min

v

Because v(y) is defined as a mean-squared residual quantity, the 
square-root transformation converts the normalized residual-variability 
ratio into a noise-amplitude scaling factor. The lower and upper bounds 

Table 1 
The detailed architecture and parameters of the enhanced 1D-UNet in ACDM.

Layer
Kernel Size
Stride
Padding
Out Shape

Encoder
Input
–
–
–
1 × L
ResidualBlock1D (Enc1)
3
1
1
64 × L
Conv1D (Down1)
4
2
1
128 × L/2
ResidualBlock1D (Enc2)
3
1
1
128 × L/2
Conv1D (Down2)
4
2
1
256 × L/4
ResidualBlock1D (Enc3)
3
1
1
256 × L/4
Mid
3
1
1
256 × L/4
Decoder
ConvTranspose1D (Up1)
4
2
1
128 × L/2
Skip concatenation with Enc2
–
–
–
256 × L/2
ResidualBlock1D (Dec1)
3
1
1
128 × L/2
ConvTranspose1D (Up2)
4
2
1
64 × L
Skip concatenation with Enc1
–
–
–
128 × L
ResidualBlock1D (Dec2)
3
1
1
64 × L
Output
1
1
0
1 × L

of 0.5 and 2.0 prevent excessively weak or strong perturbations. During 
a separate pretraining stage, CGN learns the mapping from the reference 
label y to the target noise scaling factor σ*(y). After pretraining, the CGN 
parameters are frozen, and its output σ(y) is used to modulate the noise 
amplitude in the forward diffusion process: 

xt =
αt
√

x0 +
1 −αt
√

σ(y)ϵ, ϵ ∼N (0, I)
(5) 

where x0 denotes a clean NIR spectrum and ϵ ∼N (0, I). Compared with 
homoscedastic noising, this formulation enables heterogeneous cor­
ruption strengths across different label ranges. This scalar formulation 
was motivated by condition-dependent covariance modeling in contin­
uous conditional diffusion [24], although it does not provide a theo­
retical guarantee of optimal noise adaptation.

To reduce conditional over-reliance and improve robustness under 
continuous labels, a classifier-free strategy is adopted by randomly 
dropping the conditioning label with probability p. A binary flag f ∈
{0, 1} indicates whether the condition is retained, and the effective label 
is defined as ̃y = f⋅y. As shown in Fig. 5(b), [̃y, f] is used as the condi­
tioning input so that the denoiser learns both conditional and uncon­
ditional behaviors. Meanwhile, when the condition is dropped (f = 0), 
the noise scaling is set to σ(y) = 1, ensuring that the unconditional 
branch is consistent with the standard diffusion setting.

For condition injection, ACDM adopts FiLM instead of conventional 
concatenation (Fig. 5(b)). The timestep t is encoded using sinusoidal 
positional embedding followed by an MLP to obtain et, while the pro­
cessed condition [̃y, f] is embedded by another MLP to obtain ey. These 
embeddings are fused to form the conditioning embedding 

c = et + ey
(6) 

Given an intermediate feature map h ∈ℝB×C×L, FiLM generates 
channel-wise scale and shift parameters γ(c) and β(c) and performs 
feature-wise affine modulation: 

FiLM(h; c) = h ⊙(1 + γ(c) ) + β(c)
(7) 

where ⊙denotes channel-wise multiplication, while γ(c) and β(c) are the 

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Layer | Kernel Size | Stride | Padding | Out Shape |
| --- | --- | --- | --- | --- |
| Encoder<br>Input – – – 1 × L |  |  |  |  |
| ResidualBlock1D (Enc1) | 3 | 1 | 1 | 64 × L |
| Conv1D (Down1)<br>ResidualBlock1D (Enc2) | 4<br>3 | 2<br>1 | 1<br>1 | 128 × L/2<br>128 × L/2 |
| Conv1D (Down2) | 4 | 2 | 1 | 256 × L/4 |
| ResidualBlock1D (Enc3)<br>Mid | 3<br>3 | 1<br>1 | 1<br>1 | 256 × L/4<br>256 × L/4 |
| Decoder<br>ConvTranspose1D (Up1) 4 2 1 128 × L/2<br>Skip concatenation with Enc2 – – – 256 × L/2 |  |  |  |  |
| ResidualBlock1D (Dec1) | 3 | 1 | 1 | 128 × L/2 |
| ConvTranspose1D (Up2)<br>Skip concatenation with Enc1 | 4<br>– | 2<br>– | 1<br>– | 64 × L<br>128 × L |
| ResidualBlock1D (Dec2) | 3 | 1 | 1 | 64 × L |
| Output | 1 | 1 | 0 | 1 × L |

## PDF Page 007

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

condition-dependent scale residual and shift. The form 1 + γ(c) provides 
identity-centered modulation: because γ(c) is typically initialized near 
zero, it approximately preserves backbone features at the beginning of 
training and prevents excessive feature suppression. This does not 
weaken conditioning, because γ(c) remains learnable and uncon­
strained, while β(c) provides an additional conditional shift (Fig. 5).

In addition, ACDM incorporates an SE feature-channel attention 
module (Fig. 5(c)) into each residual block. For an intermediate feature 
tensor H ∈ℝB×C×L, B, C, and L denote the batch size, number of learned 
feature channels, and spectral-axis length, respectively. SE performs 
global average pooling along L and learns one gate per feature channel. 
The channel weights are broadcast along the spectral axis, thereby 
recalibrating learned feature channels rather than individual wave­
lengths and indirectly enhancing channels responsive to informative 
absorption structures.

As detailed in Fig. 6, the denoiser is implemented as an enhanced 1D 
U-Net backbone tailored for NIR spectra. The detailed network archi­
tecture and parameters are presented in Table 1, where L denotes the 
input spectral length. The encoder progressively downsamples the input 
using stride-2 1D convolutions, while the decoder symmetrically 
upsamples using transposed 1D convolutions. Skip connections concat­
enate encoder and decoder features at matched resolutions to preserve 
fine spectral details. Each stage consists of residual blocks equipped with 
Group Normalization, FiLM modulation driven by the conditioning 
embedding c, and SE-based channel attention for feature recalibration. 
Overall, the proposed architecture jointly improves conditional sensi­
tivity, robustness, and spectral feature fidelity, making it well suited for 
continuous-label NIR spectral generation and data augmentation.

2.3. Generated sample validation methods

2.3.1. T-distributed stochastic neighbor embedding
t-Distributed Stochastic Neighbor Embedding (t-SNE), introduced by 
van der Maaten and Hinton [29], was employed to qualitatively visu­
alize the local distributional patterns of real and generated spectra. The 
two groups of spectra were jointly projected into a three-dimensional 
embedding space, where nearby points represent similar local neigh­
borhood relationships.

2.3.2. Mahalanobis distance method
The Mahalanobis distance (MD) is used to quantify the deviation of 
generated samples from the real-data distribution while accounting for 
correlations among variables. Let μx and Σx denote the mean vector and 
covariance matrix estimated from the real samples. For a sample vector 
xi, MD is defined as: 

x (xi −μx)
√

MDi =
(xi −μx)TΣ−1

(8) 

For high-dimensional spectral data, principal component analysis 
(PCA) is applied to project spectra into a lower-dimensional score space 
for more stable covariance estimation. To detect abnormal samples, an 
outlier threshold is defined as: 

MDthr = MD + eσD
(9) 

where e controls the strictness of outlier detection. Samples with 
MDi>MDthr are regarded as outliers.

2.3.3. Distribution discrepancy and spectral similarity measures
Three metrics are used to quantify the similarity between generated 
and real spectra: Squared Maximum Mean Discrepancy (MMD2), Sliced 
Wasserstein Distance (SWD), and Spectral Angle Mapper (SAM). MMD2 

measures the distribution discrepancy between real and generated 
samples in a reproducing kernel Hilbert space [30]. SWD evaluates 
distribution differences by projecting high-dimensional spectra onto 
multiple random one-dimensional directions and computing the 

corresponding Wasserstein distances [31]. SAM quantifies spectral 
similarity by calculating the angle between spectra treated as vectors 
[32]. Smaller values of these metrics indicate better agreement between 
generated and real spectra.

2.3.4. Spectroscopic plausibility metrics
To quantitatively assess the spectroscopic plausibility of the gener­
ated spectra, four complementary metrics were used. Let Xreal ∈ℝNreal×d 

and Xgen ∈ℝNgen×d denote the real and generated spectral matrices, 
respectively, where Nreal and Ngen denote the numbers of real and 
generated spectra, respectively, and d is the number of wavelength 
variables. The percentage of negative points was defined as 

∑
Ngen

(

)

∑
d

xgen

i,j < 0

I

(10) 

i=1

j=1

Pneg =

Ngend
× 100%

For each wavelength j, the real-data envelope was defined by xmin

j
=

i,j . The percentage of generated points outside 
this envelope was calculated as 

minixreal

i,j and xmax

j
= maxixreal

∑
Ngen

(

)

∑
d

xgen

i,j < xmin

j
or xgen

i,j > xmax

I

j

(11) 

Pout =

i=1

j=1

Ngend
× 100%

where I (⋅) denotes the indicator function.

Spectral smoothness was evaluated using the root-mean-square 
(RMS) first derivative. For each spectrum, the first derivative was 
approximated using adjacent wavelength differences, and the RMS first 
derivative was calculated as 

)2
√
√
√
√
(12) 

∑
d−1

(xi,j+1 −xi,j

Di =
1
d −1

Δλ

j=1

where Δλ denotes the wavelength interval. The mean RMS first de­
rivatives of the real and generated spectra, denoted by Dreal and Dgen, 
respectively, were obtained by averaging Di over all spectra in each 
group. Their relative change was defined as 

ΔD = Dgen −Dreal

× 100%
(13) 

Dreal

Finally, label-response profile similarity was evaluated by first 
calculating the Pearson correlation between the reference labels and 
spectral responses at each wavelength, rj = corr

(

)

, where y and xj 
denote the corresponding reference labels and spectral responses of all 
samples at wavelength j, respectively, and corr(⋅,⋅) denotes the Pearson 
correlation coefficient. The resulting wavelength-wise correlation pro­
files for the real and generated spectra were denoted by rreal and rgen, 
respectively, and their similarity was calculated as Sprofile =

y, xj

(

)

. A ΔD value closer to zero indicates more similar local 
spectral smoothness, whereas an Sprofile value closer to 1 indicates better 
preservation of the wavelength-dependent label–spectrum relationship. 
These metrics provide complementary empirical assessments of spec­
troscopic plausibility rather than strict physical-validity criteria.

corr

rreal, rgen

2.3.5. Performance evaluation metrics
In this study, the coefficient of determination (R2), root mean 
squared error (RMSE), and residual predictive deviation (RPD) were 
used to evaluate the predictive performance of regression models across 
different datasets. In general, an ideal and reliable regression model 
should exhibit a higher R2, a lower RMSE, and a higher RPD. When RPD 
> 2.5, the model is generally considered to achieve satisfactory pre­
dictive performance. The evaluation metrics are computed as follows: 

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 7. Spectral curve comparison between real and generated samples. (a) American ginseng dataset; (b) Corn kernel dataset; (c) Tablet dataset.

(yi −̂ yi)2
√

RMSE =
1
n

∑
n

, RMSE ∈[0, +∞)
(14) 

i=1

∑n

i=1(yi −̂ yi)2
∑n

R2 = 1 −

i=1(yi −y)2 , R2 ∈( −∞, 1]
(15) 

i=1(yi −y)2
√̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅̅

1
n −1

∑n

RPD = SD(y)

i=1(yi −̂ yi)2
√
(16) 

RMSE =

1
n

∑n

where n denotes the number of samples, ̂yi denotes the predicted value 
of the i-th sample, yi denotes the corresponding reference value, y de­
notes the mean of the reference values, and SD(y) denotes the standard 
deviation of the reference values.

2.4. Implementation details

In this study, the ACDM was configured with 1000 diffusion time­
steps. Before denoiser training, CGN was pretrained to fit label- 
dependent noise-scale targets estimated from local conditional vari­
ability (k = 15). AdamW with a learning rate of 1 × 10−3, weight decay 
of 1 × 10−3, and cosine annealing to 1 × 10−6 was used for up to 10,000 
steps. After 5000 steps, early stopping was triggered when both the 
1000-step relative MSE improvement and the changes in σ(y) remained 
below the predefined thresholds for five consecutive checks. CGN was 
then frozen during denoiser training. After CGN pretraining, the deno­
iser was trained for 10,000 epochs with a batch size of 248, its param­
eters were optimized using the AdamW optimizer with a learning rate of 
2 × 10−4, a weight-decay coefficient of 0.01, β1 = 0.9, β2 = 0.999, and 
ϵ = 1 × 10−8. A classifier-free guidance strategy was adopted during 
training, with the condition-drop probability fixed at p = 0.1, following 
the original classifier-free guidance framework [33] and recent contin­
uous conditional diffusion studies [24]. A linear β noise schedule was 
employed, in which β increased linearly from 1 × 10−4 to 2 × 10−2. 
During inference, synthetic spectra were generated using deterministic 
DDIM sampling with 500 reverse steps.

To ensure strict separation among model development, hyper­
parameter selection, and final evaluation, all datasets were partitioned 
before training ACDM and the regression models. First, the original real 
spectra of each dataset were divided into training, validation, and test 
sets using the Kennard–Stone algorithm. The American ginseng and corn 
kernel datasets were partitioned at a ratio of 7:1:2, yielding approxi­
mately 203 and 249 real training samples, respectively. The tablet 
dataset was partitioned at a ratio of 4:3:3, resulting in 262 real training 
samples, in order to reduce the confounding effect caused by differences 
in real training-set size and to evaluate ACDM under a comparable 

labeled-data scale.

After dataset partitioning, conventional spectral perturbation 
augmentation was applied exclusively to the real spectra in the training 
set. Specifically, multiplicative scaling, additive baseline shifts, and 
linear slope variations were used to simulate changes in overall spectral 
intensity and baseline characteristics. Smoothed low-frequency drift and 
small-amplitude smoothed Gaussian noise were further introduced to 
represent nonchemical spectral variations caused by scattering effects, 
background drift, instrumental noise, and other factors encountered 
during actual measurements [12]. Each augmented spectrum retained 
the reference label of its corresponding original spectrum, and the 
augmented spectra, together with the real training samples, constituted 
the training data for ACDM. Subsequently, the trained ACDM was used 
to generate synthetic spectra, which were added only to the corre­
sponding real training subset to construct the augmented training set for 
regression modeling.

For regression evaluation, ACDM-generated spectra and conven­
tionally augmented spectra were separately added to the original 
training set at the predefined augmentation scales. SNV was applied 
independently to each spectrum. For each experimental setting, the Z- 
score parameters were estimated exclusively from the corresponding 
training set and then applied unchanged to the validation and test sets. 
The validation and test sets contained only real spectra and remained 
independent throughout model development. The validation set was 
used solely for hyperparameter selection and early stopping, whereas 
the test set was reserved for final evaluation. Each regression model was 
trained 10 times using different random seeds, and the mean perfor­
mance was reported. All deep-learning experiments were conducted on a 
server equipped with an Intel(R) Xeon(R) Platinum 8352 V CPU, 724 GB 
RAM, and an NVIDIA GeForce RTX 4090 GPU. The models were 
implemented using Python 3.9.21, PyTorch 2.6.0, and CUDA 11.5 on 
Ubuntu Linux 22.04.

3. Results and discussion

3.1. Visual and spectroscopic plausibility evaluation

Subjective evaluation was performed to assess the morphological 
realism and distributional consistency of ACDM-generated spectra. 
Fig. 7 compares five real and five generated spectra for the American 
ginseng, corn kernel, and tablet datasets, together with the max–min 
envelopes of all real and generated samples. Across all three datasets, 
the generated spectra reproduce the overall trends and major local ab­
sorption features of the real spectra without obvious over-smoothing or 
structural distortion. The substantial overlap between the real and 
generated envelopes further indicates that ACDM preserves the overall 
spectral structure while maintaining variability comparable to that of 
the real data.

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 8. Three-dimensional t-SNE visualization of real and generated spectra. (a) American ginseng dataset; (b) Corn kernel dataset; (c) Tablet dataset.

Table 2 
Quantitative assessment of the spectroscopic plausibility of ACDM-generated 
spectra.

Dataset
Negative 
points (%)

Out-of- 
envelope 
points (%)

First-derivative 
RMS change 
(%)

Label-response 
profile 
similarity r

American 

0
2.02
+0.01
0.9647

ginseng

Corn kernel
0
1.86
−4.17
0.9578
Tablet
0
2.74
−1.49
0.9946

To further visualize the local distributional patterns of the real and 
generated spectra, t-SNE was applied to jointly project the two groups 
into a three-dimensional embedding space. As shown in Fig. 8(a)–(c), 
the generated samples are broadly interspersed with the real samples 
across the three datasets, without obvious visual separation, suggesting 
that the two groups exhibit similar local neighborhood patterns in the 
embedding space. The t-SNE visualization provides a qualitative view of 
these local patterns, whereas the distributional consistency and spectral 
similarity between the real and generated spectra are quantitatively 
evaluated using MD, MMD2, SWD, and SAM in Section 3.2.

Table 2 evaluates several indicators related to the spectroscopic 
plausibility of ACDM-generated spectra. No negative values were 
observed in the original absorbance representation, indicating no 
evident violation of the non-negativity criterion. Only 1.86–2.74% of 
generated points fell outside the real-data envelopes. The small relative 
changes in the RMS first derivative suggest comparable local spectral 
smoothness between the real and generated spectra, while label­
–response profile correlations above 0.95 indicate similar wavelength- 
dependent relationships with the reference values. Collectively, these 
results support, but do not independently establish, the spectroscopic 
plausibility of the generated spectra.

3.2. Objective evaluation

3.2.1. Quality evaluation of generated samples based on MD
Fig. 9 visualizes the MD distributions of real and generated samples 
for the American ginseng, corn kernel, and tablet datasets. Following the 
outlier-detection strategy in Eq. (8), the threshold MDthr = MD + eσD 
was calculated from the MD distribution of the corresponding real 
samples. The weighting factor e was empirically fixed at 2.5 for all three 
datasets based on the value reported in the literature [18]. However, the 
resulting threshold MDthr was calculated separately for each dataset 
using the mean and standard deviation of its real-sample MD 

distribution. Samples with MDi > MDthr were regarded as potential 
outliers. As shown in Fig. 9, the MD values of the generated and real 
samples occupy broadly similar ranges across the three datasets, sug­
gesting that most ACDM-generated spectra remain close to the real- 
sample distribution in the PCA score space. In Fig. 9(c), only a small 
number of generated samples exceed the dataset-specific threshold, and 
the exceedances are limited. Overall, the PCA-based MD results indicate 
no obvious large-scale distributional deviation. However, MD provides 
only a projection-dependent assessment and does not establish statistical 
equivalence or physical validity. Therefore, these results are interpreted 
jointly with the MMD2, SWD, SAM, and spectroscopic-plausibility 
evaluations.

3.2.2. Quantitative quality assessment of generated samples using MMD2, 
SWD, and SAM

Because MD does not directly quantify distributional or spectral- 
shape differences, MMD2, SWD, and SAM were further calculated 
(Table 3). The unbiased empirical MMD2 was computed using the 
Gaussian kernel k(x, xʹ) = exp

[

−α ‖ x −xʹ‖2]

, where α was determined 
from the median within-set pairwise distance, with diagonal terms 
excluded. The Real–Generated MMD2 values were 0.0678, 0.0668, and 
0.0197 for the American ginseng, corn kernel, and tablet datasets, 
respectively. Because MMD2 has no universal acceptance threshold, full- 
sample Real–Noise comparisons were conducted using wavelength-wise 
matched random noise. The resulting values (0.1183, 0.1542, and 
0.1339) consistently exceeded the corresponding Real–Generated 
values. The SWD values were 0.0214, 0.0160, and 0.0347, while the 
SAM values were 0.0249, 0.0248, and 0.0199 rad, respectively. 
Together with the MD and visual evaluations, these results support the 
distributional and spectral-shape similarity between real and generated 
spectra without assuming a universal threshold. In addition, pointwise 
condition–spectrum alignment was independently evaluated using an 
Extra Trees regressor, with detailed methods and results provided in 
Section S1 of the Supplementary Material.

3.3. Regression performance with ACDM-based data augmentation

ACDM-based augmentation was evaluated using Gradient Boosting 
Decision Tree (GBDT), One-Dimensional Visual Geometry Group 
Network 
(VGG1D), 
and 
One-Dimensional 
Residual 
Network 
(ResNet1D), representing different nonlinear regression paradigms 
[34–36]. PLSR was additionally included as a conventional linear che­
mometric baseline [37], with the corresponding results provided in 
Section S2 of the Supplementary Material. VGG1D and ResNet1D were 

9 
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Dataset | Negative<br>points (%) | Out-of-<br>envelope<br>points (%) | First-derivative<br>RMS change<br>(%) | Label-response<br>profile<br>similarity r |
| --- | --- | --- | --- | --- |
| American<br>ginseng<br>Corn kernel | 0<br>0 | 2.02<br>1.86 | +0.01<br>− 4.17 | 0.9647<br>0.9578 |
| Tablet | 0 | 2.74 | − 1.49 | 0.9946 |

## PDF Page 010

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 9. MD distribution comparing real and generated samples. (a) American ginseng dataset; (b) Corn kernel dataset; (c) Tablet dataset.

Table 3 
Comparison of MMD2, SWD, and SAM between real and generated spectra.

Dataset
Evaluation indicators

MMD2
SWD
SAM

American ginseng
0.0678
0.0214
0.0249
Corn kernel
0.0668
0.0160
0.0248
Tablet
0.0197
0.0347
0.0199

trained from scratch without external pretraining, whereas GBDT and 
PLSR represent conventional regression approaches. Predictive perfor­
mance was assessed using R2, RMSE, and RPD (Table 4). The original 
training sets contained 203, 249, and 262 real samples for the American 
ginseng, corn kernel, and tablet datasets, respectively. Reducing these 
sets to 163, 200, and 210 samples consistently decreased R2 and RPD 
and increased RMSE, confirming that reduced training coverage 
adversely affected spectrum–label modeling.

On this basis, to further validate the effectiveness of synthetic spectra 
for data augmentation, we progressively add different numbers of 
ACDM-generated spectra (+10 to +200) to the original real training set 
to construct augmented training sets, and retrain the regression models 
under identical protocols. Table 4 shows that increasing the number of 
generated spectra generally improves prediction performance, reflected 
by higher R2, lower RMSE, and larger RPD, followed by a saturation 

trend. Notably, the performance gains do not increase monotonically 
with the augmentation scale: once the number of generated samples 
exceeds a certain level, the improvements plateau and may even slightly 
decline under some settings. Among the predefined augmentation set­
tings evaluated in this study, the highest observed performance gener­
ally occurred when the number of generated spectra was approximately 
0.3–0.5 times the corresponding real training-set size. This suggests that, 
as the proportion of synthetic samples increases, redundant synthetic 
patterns and minor residual distributional or condition–label mis­
matches may receive greater relative weight. This may cause the 
downstream regression models to fit synthetic-specific characteristics 
more strongly, thereby reducing their generalization performance.

Fig. 10 presents the highest observed ResNet1D results among the 
predefined augmentation settings. The point colors represent the signed 
residuals, calculated as the predicted value minus the reference value. 
Positive residuals indicate overestimation, whereas negative residuals 
indicate underestimation. Predictions closely follow the y = x line, with 
R2 values of 0.9462, 0.9370, and 0.9311 for the American ginseng, corn 
kernel, and tablet datasets, respectively. For context, Li et al. [25], Yang 
et al. [38], and Fu et al. [39] reported R2 values of 0.9400, 0.9046, and 
0.939 for the corresponding or closely related sample systems. Because 
the experimental protocols differ, these values provide contextual rather 
than direct benchmarks. Table 5 further shows that the ResNet1D 
improvement on the American ginseng dataset was statistically signifi­
cant. Overall, the results support the effectiveness of ACDM-based 

10 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Dataset | Evaluation indicators |  |
| --- | --- | --- |
|  | MMD2 SWD | SAM |
| American ginseng<br>Corn kernel<br>Tablet | 0.0678 0.0214<br>0.0668 0.0160<br>0.0197 0.0347 | 0.0249<br>0.0248<br>0.0199 |

## PDF Page 011

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Table 4 
Regression performance with ACDM-based data augmentation at different synthetic sample sizes.

Dataset
samples
GBDT
VGG
ResNet1D

R2
RMSE
RPD
R2
RMSE
RPD
R2
RMSE
RPD
American ginseng
163
0.8822
4.5248
2.9437
0.8754
4.6536
2.8633
0.8870
4.4040
3.0614
203
0.9107
3.9413
3.3766
0.9077
4.0058
3.3261
0.9094
3.9712
3.3513
+10
0.9175
3.7882
3.5131
0.9143
3.8609
3.4477
0.9165
3.8105
3.4925
+30
0.9250
3.6107
3.6870
0.9208
3.7122
3.5853
0.9268
3.5688
3.7290
+50
0.9334
3.4043
3.9104
0.9277
3.5476
3.7516
0.9329
3.4159
3.8979
+70
0.9380
3.2834
4.0532
0.9338
3.3930
3.9229
0.9377
3.2908
4.0493
+90
0.9414
3.1923
4.1710
0.9422
3.1693
4.2027
0.9462
3.0544
4.3681
+110
0.9373
3.3036
4.0292
0.9401
3.2278
4.1249
0.9409
3.2061
4.1561
+130
0.9338
3.3939
3.9214
0.9328
3.4198
3.8914
0.9382
3.2783
4.0640
+150
0.9289
3.5176
3.7833
0.9243
3.6289
3.6678
0.9316
3.4503
3.8581
+170
0.9228
3.6648
3.6331
0.9233
3.6532
3.6451
0.9255
3.5995
3.6976
+200
0.9198
3.7353
3.5639
0.9174
3.7905
3.5132
0.9226
3.6691
3.6281
Corn kernel
200
0.8879
0.3758
3.0139
0.8864
0.3765
3.0345
0.8849
0.3808
2.9743
249
0.9069
0.3426
3.3019
0.9037
0.3485
3.2466
0.9054
0.3454
3.2755
+10
0.9146
0.3282
3.4469
0.9097
0.3376
3.3517
0.9113
0.3344
3.3839
+30
0.9209
0.3159
3.5815
0.9158
0.3259
3.4723
0.9174
0.3228
3.5049
+50
0.9275
0.3025
3.7404
0.9234
0.3108
3.6413
0.9256
0.3063
3.6936
+70
0.9318
0.2933
3.8576
0.9273
0.3029
3.7358
0.9296
0.2981
3.7956
+90
0.9364
0.2833
3.9938
0.9341
0.2882
3.9256
0.9343
0.2879
3.9307
+110
0.9320
0.2930
3.8618
0.9358
0.2845
3.9790
0.9370
0.2818
4.0155
+130
0.9270
0.3034
3.7284
0.9322
0.2925
3.8687
0.9339
0.2887
3.9185
+150
0.9247
0.3082
3.6712
0.9273
0.3028
3.7359
0.9307
0.2955
3.8287
+170
0.9235
0.3105
3.6471
0.9233
0.3110
3.6387
0.9280
0.3014
3.7548
+200
0.9168
0.3240
3.4928
0.9167
0.3242
3.4896
0.9217
0.3142
3.6016
Tablet
210
0.8932
4.6702
3.0900
0.8838
4.8804
2.9463
0.8859
4.8353
2.9739
262
0.9054
4.4058
3.2605
0.902
4.4830
3.2046
0.9007
4.5135
3.1824
+10
0.9098
4.3025
3.3382
0.9073
4.3603
3.2942
0.9040
4.4378
3.2363
+30
0.9153
4.1680
3.4459
0.9120
4.2496
3.3798
0.9108
4.2779
3.3574
+50
0.9224
3.9888
3.6007
0.9157
4.1570
3.4556
0.9176
4.1115
3.4933
+70
0.9275
3.8565
3.7241
0.9181
4.0995
3.5040
0.9224
3.9902
3.5995
+90
0.9309
3.7659
3.8138
0.9248
3.9270
3.6578
0.9273
3.8616
3.7193
+110
0.9278
3.8497
3.7304
0.9289
3.8189
3.7621
0.9311
3.7593
3.8203
+130
0.9259
3.8985
3.6838
0.9335
3.6936
3.8899
0.9278
3.8489
3.7316
+150
0.9226
3.9859
3.6031
0.9306
3.7720
3.8092
0.9256
3.9064
3.6766
+170
0.9207
4.0331
3.5610
0.9269
3.8732
3.7087
0.9215
4.0116
3.5810
+200
0.9175
4.1147
3.4901
0.9196
4.0609
3.5372
0.9204
4.0395
3.5562

Fig. 10. Highest observed prediction results for protopanaxadiol-type ginsenosides in American ginseng, protein content in corn kernel, and active ingredients in 
tablets using the ResNet1D model. (a) American ginseng dataset; (b) Corn kernel dataset; (c) Tablet dataset.

Table 5 
Statistical significance of the ResNet1D performance improvement on the 
American ginseng dataset.

Model setting
R2(mean ±
SD)

Mean 
ΔR2

95% CI of 
ΔR2

p-value

Baseline (203 real 

0.9094 ±
0.0024
–
–
–

samples)

203 real +90 generated 
samples

0.9462 ±
0.0058
0.0369
[0.0319, 
0.0418]
<0.0001

augmentation within the three evaluated datasets and the evaluated 
from-scratch deep and conventional regression models.

3.4. Comparative analysis of different augmentation methods

ACDM was compared with cVAE, CcGAN, cDDPM, a conventional 
spectral perturbation augmentation strategy, and Mixup as a simple 
interpolation-based augmentation baseline. For Mixup, two training 

(

)

(

)

samples

xi, yi

and 

xj, yj

were randomly selected, and an augmented 

11 
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| Model setting | R2(mean ± | Mean | 95% CI of | p-value |
| --- | --- | --- | --- | --- |
|  | SD) | ΔR2 | ΔR2 |  |
| Baseline (203 real | 0.9094 ± | – | – | – |
| samples) | 0.0024 |  |  |  |
| 203 real +90 generated<br>samples | 0.9462 ±<br>0.0058 | 0.0369 | [0.0319,<br>0.0418] | &lt;0.0001 |

## PDF Page 012

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Table 6 
Quantitative comparison of generated spectra across different generative 
models.

Dataset
Method
Evaluation indicators
MMD2
SWD
SAM
American ginseng
cVAE
0.0955
0.0313
0.0346
CcGAN
0.0853
0.0325
0.0389
cDDPM
0.0723
0.0285
0.0168
ACDM
0.0678
0.0214
0.0249
Corn kernel
cVAE
0.1345
0.0359
0.0308
CcGAN
0.1147
0.0199
0.0309
cDDPM
0.0675
0.0164
0.0281
ACDM
0.0668
0.0160
0.0248
Tablet
cVAE
0.0506
0.1027
0.0272
CcGAN
0.0410
0.0554
0.0265
cDDPM
0.0293
0.0524
0.0226
ACDM
0.0197
0.0347
0.0199

sample was constructed as ̃x = λxi + (1 −λ) xj.

and ̃y = λyi + (1 −λ) yj, where λ ∼Beta(0.2, 0.2). The same number 
of augmented samples was generated as for the other augmentation 
methods, while the validation and test sets remained unchanged. 
Because visual inspection cannot reliably distinguish subtle differences 
among synthetic spectra generated by the generative methods, these 
methods were compared primarily using quantitative fidelity metrics 
and downstream regression performance, whereas Mixup and conven­
tional spectral perturbation were evaluated through downstream 
regression performance.

Table 6 summarizes the MMD2, SWD, and SAM metrics across the 
three datasets. Overall, the differences among the generation methods 
are not very pronounced, and all methods exhibit a certain degree of 
distributional consistency and spectral-shape fidelity. ACDM generally 
achieves more favorable MMD2, SWD, and SAM values in most cases. 
Notably, cDDPM obtains a lower SAM on the American ginseng dataset, 
which may be related to its discrete class-conditioning strategy that 
favors the reproduction of class-specific spectral shapes. However, 
because SAM mainly reflects angular similarity between spectral vectors 
and does not alone represent overall distributional consistency or 
downstream augmentation utility, it should be interpreted jointly with 
MMD2, SWD, and regression performance.

Table 7 further evaluates the effectiveness of different augmentation 

methods under an equal-scale setting, with the same number of 
augmented samples added to the original training set for each method, 
followed by regression model evaluation. The results show that ACDM 
consistently achieves higher R2, lower RMSE, and larger RPD in most 
cases, and provides more stable improvements across the evaluated 
from-scratch deep and conventional regression models. Although 
cDDPM achieves relatively competitive quantitative scores in Table 6, 
its augmentation gains are generally less pronounced because it treats 
regression labels as discrete conditions, limiting its ability to model 
continuously varying label–spectrum relationships. In comparison, 
CcGAN typically provides the second-best regression improvements, 
while cVAE yields comparatively modest gains. Mixup also consistently 
improved regression performance over the original training sets, con­
firming the effectiveness of this simple interpolation-based augmenta­
tion baseline. Compared with Mixup and conventional spectral 
perturbation augmentation, ACDM generally provided more pro­
nounced and consistent improvements across the evaluated datasets and 
regression models, suggesting that conditional distribution modeling 
can provide more task-relevant variability. Overall, within the evaluated 
datasets, augmentation setting, and comparison methods, ACDM ach­
ieved the most favorable combination of generation-fidelity metrics and 
downstream regression performance.

Taking the American ginseng dataset as a representative example, 
training the ACDM denoiser for 10,000 epochs with a batch size of 248 
required approximately 4.97 h on an NVIDIA GeForce RTX 4090 GPU. 
Table 8 further compares the generation efficiency and GPU memory 
consumption of different generative models. cVAE and CcGAN exhibit 
substantially lower generation costs, whereas diffusion-based models 

Table 8 
Comparison of generation efficiency and GPU memory consumption among 
different generative models using the American ginseng dataset.

Method
Time per 
spectrum (batch 
= 1)

Time for 
100 spectra
Amortized time 
per spectrum

Peak GPU 
memory

cVAE
3.37 ms
0.0042 s
0.042 ms
53.1MiB
CcGAN
3.58 ms
0.0054 s
0.054 ms
123.1MiB
cDDPM
1.648 s
2.827 s
28.27 ms
101.5MiB
ACDM
3.540 s
5.221 s
52.21 ms
189.8MiB

Table 7 
Regression performance comparison across different augmentation methods under an equal-size setting.

Dataset
Method
Multi-model Evaluation

GBDT
VGG
ResNet1D
R2
RMSE
RPD
R2
RMSE
RPD
R2
RMSE
RPD
American ginseng
Original
0.9107
3.9413
3.3766
0.9077
4.0058
3.3261
0.9094
3.9712
3.3513
Mixup
0.9187
3.7352
3.6116
0.9106
3.9426
3.3750
0.9125
3.8740
3.4808
Perturbation
0.9225
3.6690
3.6326
0.9184
3.7651
3.5399
0.9246
3.6190
3.6827
cVAE
0.9162
3.7980
3.5523
0.9140
3.8666
3.4458
0.9160
3.8213
3.4846
CcGAN
0.9310
3.4596
3.8574
0.9231
3.6513
3.6587
0.9270
3.5595
3.7481
cDDPM
0.9155
3.8342
3.4727
0.9108
3.9357
3.3867
0.9141
3.8650
3.4466
ACDM
0.9414
3.1923
4.1710
0.9422
3.1693
4.2027
0.9462
3.0544
4.3681

Original
0.9069
0.3426
3.3019
0.9037
0.3485
3.2466
0.9054
0.3454
3.2755
Mixup
0.9150
0.3273
3.4560
0.9164
0.3239
3.5080
0.9151
0.3271
3.4574
Perturbation
0.9154
0.3266
3.4665
0.9134
0.3302
3.4322
0.9160
0.3253
3.4806
cVAE
0.9135
0.3303
3.4284
0.9078
0.3410
3.3190
0.9095
0.3378
3.3520
CcGAN
0.9238
0.3096
3.6636
0.9205
0.3165
3.5768
0.9213
0.3149
3.5969
cDDPM
0.9096
0.3369
3.3717
0.9056
0.3449
3.2834
0.9111
0.3348
3.3833
ACDM
0.9364
0.2833
3.9938
0.9341
0.2882
3.9256
0.9343
0.2879
3.9307

Corn kernel

Original
0.9054
4.4058
3.2605
0.9020
4.4830
3.2046
0.9007
4.5135
3.1824
Mixup
0.9145
4.1881
3.4287
0.9140
4.1999
3.4191
0.9120
4.2475
3.3807
Perturbation
0.9158
4.1525
3.4629
0.9139
4.2028
3.4182
0.9169
4.1279
3.4794
cVAE
0.9128
4.2250
3.4046
0.9090
4.3200
3.3251
0.9080
4.3440
3.3072
CcGAN
0.9207
4.0309
3.5668
0.9188
4.0818
3.5193
0.9204
4.0400
3.5558
cDDPM
0.9105
4.2834
3.3566
0.9112
4.2676
3.3658
0.9126
4.2334
3.3941
ACDM
0.9309
3.7659
3.8138
0.9248
3.9270
3.6578
0.9273
3.8616
3.7193

Tablet

Note: Perturbation denotes conventional label-preserving spectral augmentation using scaling, baseline shift, slope variation, low-frequency drift, and Gaussian-noise 
perturbations.

12 
```

[EXTRACTION_LIMITATION: physical PDF page 012: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: Table 6 on physical PDF page 012: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 7 on physical PDF page 012: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 8

| Method | Time per | Time for | Amortized time | Peak GPU |
| --- | --- | --- | --- | --- |
|  | spectrum (batch | 100 spectra | per spectrum | memory |
|  | = 1) |  |  |  |
| cVAE | 3.37 ms | 0.0042 s | 0.042 ms | 53.1MiB |
| CcGAN | 3.58 ms | 0.0054 s | 0.054 ms | 123.1MiB |
| cDDPM | 1.648 s | 2.827 s | 28.27 ms | 101.5MiB |
| ACDM | 3.540 s | 5.221 s | 52.21 ms | 189.8MiB |

## PDF Page 013

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Table 9 
Effect of ACDM sampling steps on generation efficiency and distributional 
fidelity.

Steps
Average Batch 
Generation Time 
(s)

Average 
Speedup

American 
Ginseng 
MMD2

Corn 
Kernel 
MMD2

Tablet 
MMD2

1000
28.73
1.0×
0.0687
0.0672
0.0181
500
14.39
2.0×
0.0655
0.0621
0.0153
200
5.65
5.1×
0.0741
0.0707
0.0281
100
2.85
10.1×
0.0762
0.0779
0.0360
50
1.42
20.2×
0.0892
0.0948
0.0497
20
0.57
50.4×
0.0976
0.1045
0.0675
10
0.29
99.1×
0.1072
0.1281
0.0891

require longer sampling times. ACDM requires 3.540 s to generate a 

single spectrum and 5.221 s to generate a batch of 100 spectra, corre­
sponding to an amortized time of 52.21 ms per spectrum, with a peak 
GPU memory consumption of 189.8 MiB. These results indicate that the 
improved generation quality and downstream augmentation perfor­
mance of ACDM are accompanied by higher computational costs.

3.5. Efficiency, stability, and sensitivity analysis of ACDM

3.5.1. Effect of ACDM sampling steps on generation efficiency and quality
The effects of ACDM sampling steps on generation efficiency and 
quality were further evaluated. Synthetic spectra were generated in 
numbers equal to the corresponding real training-set sizes for each 
dataset. As the number of sampling steps decreased from 1000 to 500 
and 200, the average batch generation time decreased from 28.73 s to 
14.39 s and 5.65 s, respectively, corresponding to approximately 2.0- 

Fig. 11. Relationships between the continuous reference labels and the CGN-predicted noise scaling factors under three independent random initializations. (a) 
American ginseng; (b) Corn kernel; (c) Tablet.

Fig. 12. Convergence behavior and dataset-specific stopping points of CGN. The upper panels show the calibration MSE, while the lower panels show the minimum, 
mean, and maximum values of the label-dependent noise scaling factor during pretraining.

13 
```

### Detected grid for Table 9

| Steps | Average Batch | Average | American | Corn | Tablet |
| --- | --- | --- | --- | --- | --- |
|  | Generation Time | Speedup | Ginseng | Kernel | MMD2 |
|  | (s) |  | MMD2 | MMD2 |  |
| 1000 | 28.73 | 1.0× | 0.0687 | 0.0672 | 0.0181 |
| 500 | 14.39 | 2.0× | 0.0655 | 0.0621 | 0.0153 |
| 200 | 5.65 | 5.1× | 0.0741 | 0.0707 | 0.0281 |
| 100<br>50 | 2.85<br>1.42 | 10.1×<br>20.2× | 0.0762<br>0.0892 | 0.0779<br>0.0948 | 0.0360<br>0.0497 |
| 20 | 0.57 | 50.4× | 0.0976 | 0.1045 | 0.0675 |
| 10 | 0.29 | 99.1× | 0.1072 | 0.1281 | 0.0891 |

## PDF Page 014

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Table 10 
Sensitivity analysis of the classifier-free condition-drop probability p on ACDM 
generation performance.

Dataset
p
MMD2
SWD
SAM

American ginseng
0.0
0.0855
0.0252
0.0273
0.1
0.0678
0.0214
0.0249
0.5
0.0640
0.0192
0.0317
0.9
0.1546
0.0284
0.0339
Corn kernel
0.0
0.0322
0.0096
0.0246
0.1
0.0668
0.0160
0.0248
0.5
0.0907
0.0201
0.0235
0.9
0.1171
0.0349
0.0261
Tablet
0.0
0.0166
0.0620
0.0186
0.1
0.0197
0.0347
0.0199
0.5
0.0138
0.0499
0.0228
0.9
0.0594
0.0737
0.0246

and 5.1-fold speedups. The 500-step setting maintained generation 
quality comparable to that of 1000 steps, whereas further reductions in 
the number of sampling steps gradually increased MMD2. In particular, 
sampling with 20 and 10 steps consistently resulted in higher MMD2 

across all three datasets, indicating a clear loss of distributional fidelity. 
These results demonstrate a trade-off between sampling efficiency and 
generation quality, with detailed results provided in Table 9.

3.5.2. Stability and convergence analysis of CGN
To further evaluate the stability of CGN, the learned noise scaling 
factor σ(y) was analyzed under three independent random initializa­
tions. As shown in Fig. 11, the learned σ(y) curves are highly consistent 
across the three random seeds, indicating good reproducibility of the 
CGN calibration. Across the three independent initializations, the 
observed σ(y) ranges were 0.670–1.248, 0.589–1.527, and 0.678–1.462 
for the American ginseng, corn kernel, and tablet datasets, respectively. 
For the American ginseng and corn kernel datasets, the reference labels 
are negatively correlated with σ(y), with Pearson correlation coefficients 
of −0.632 ± 0.004 and −0.796 ± 0.005, respectively. In contrast, only 
a weak positive correlation is observed for the tablet dataset (r = 0.209 

± 0.006). The corresponding Spearman coefficients are −0.640 ±

0.002, −0.748 ± 0.015, and 0.158 ± 0.029, respectively. These results 
indicate that CGN learns dataset-dependent and nonlinear relationships 
between the reference labels and noise scaling factors rather than 
imposing a fixed monotonic relationship.

As shown in Fig. 12, the CGN calibration loss gradually decreased 
and approached a plateau during pretraining. Under the predefined 
early-stopping criterion, CGN pretraining was stopped at 9500, 9500, 
and 9700 optimization steps for the American ginseng, corn kernel, and 
tablet datasets, respectively, yielding final MSE values of 0.0090, 
0.0156, and 0.0170. Across the three datasets, the relative reduction in 
calibration MSE over the final 1000 optimization steps ranged from 
0.11% to 0.26%, further indicating that the optimization had 
approached a stable plateau. Meanwhile, the minimum, mean, and 
maximum values of σ(y) gradually stabilized and remained within the 
predefined numerical boundaries without evident boundary saturation. 
These results demonstrate the empirical convergence and numerical 
stability of CGN across the three evaluated datasets.

3.5.3. Sensitivity analysis of condition-drop probability
To evaluate the effect of the classifier-free condition-drop probabil­
ity, four values, p = 0, 0.1, 0.5, and 0.9, were tested on all three datasets 
while keeping the remaining settings unchanged. As shown in Table 10, 
the influence of p is dataset- and metric-dependent, and no single value 
consistently achieves the lowest MMD2, SWD, and SAM.

When p = 0, all training samples retain their conditioning labels and 
the unconditional branch is not learned. Consequently, the model 
cannot learn a label-independent representation of the overall spectral 
distribution through the unconditional branch, cannot benefit from joint 

Table 11 
Ablation study of ACDM components on three datasets.

Dataset
SE
FiLM
CGN
MMD2
SWD
SAM

American 

√
–
√
0.4382 ±
0.0307
0.0556 ±
0.0045
0.0651 ±
0.0046

ginseng

0.0755 ±
0.0039
0.0254 ±
0.0013
0.0281 ±
0.0014

–
√
√

0.0704 ±
0.0034
0.0297 ±
0.0017
0.0246 ± 
0.0012

√
√
–

0.0677 ± 
0.0016
0.0215 ± 
0.0007
0.0248 ±
0.0010

√
√
√

0.4926 ±
0.0363
0.0925 ±
0.0077
0.1056 ±
0.0081

√
–
√

0.0862 ±
0.0043
0.0308 
±0.0017

0.0248 ±
0.0012

–
√
√

0.0762 ±
0.0036
0.0188 ±
0.0010
0.0286 ±
0.0014

√
√
–

Corn 

0.0669 ± 
0.0019
0.0159 ± 
0.0009
0.0247 ± 
0.0008

kernel

√
√
√

0.1121 ±
0.0093
0.0959 ±
0.0074
0.0393 ±
0.0028

√
–
√

0.0434 ±
0.0022
0.0576 ±
0.0027
0.0204 ±
0.0010

–
√
√

0.0358 ±
0.0017
0.0465 ±
0.0024
0.0220 ±
0.0011

√
√
–

0.0196 ± 
0.0006
0.0346 ± 
0.0012
0.0200 ± 
0.0009

Tablet

√
√
√

conditional–unconditional learning to distinguish common spectral 
structures from label-dependent variations, and may become overly 
dependent on the conditioning input. Although p = 0 performs favor­
ably for several individual metrics, it is not consistently advantageous 
across datasets.

Moderate condition dropout introduces a trade-off between condi­
tional information preservation and unconditional learning. At p = 0.5, 
half of the labels are dropped, reducing direct label–spectrum supervi­
sion and label-dependent noise modulation. The increased uncondi­
tional component may improve some aspects of distributional 
agreement, but not all metrics simultaneously. Specifically, p = 0.5 
yields the lowest MMD2 and SWD for American ginseng but a higher 
SAM, while for tablet it achieves the lowest MMD2 but not the best SWD 
or SAM.

In contrast, p = 0.9 consistently degrades performance because 
excessive label removal substantially weakens continuous conditional 
learning and label-dependent noise modulation. Therefore, p = 0.1 was 
retained as a literature-supported fixed compromise [24,33], rather than 
a universally optimal setting.

3.6. Ablation study of ACDM

Table 11 reports the ablation results of ACDM on three datasets using 
MMD2, SWD, and SAM, showing that FiLM-based conditioning is the 
most critical component for stable conditional generation. As shown in 
Fig. 13, when FiLM is removed and replaced with concatenation, the 
generated spectra become markedly unsmooth and oscillatory, and 
distribution-related metrics deteriorate, indicating that simple concat­
enation is insufficient for injecting continuous regression conditions. 
Removing CGN results in dataset- and metric-dependent performance 
changes. For example, on the American ginseng dataset, SAM remains 
nearly unchanged whereas SWD increases markedly, indicating that 
CGN contributes mainly to improved distributional consistency. Overall, 
CGN adaptively modulates the noise strength according to continuous 
labels, providing complementary distributional regulation to FiLM- 
based conditional control. In contrast, removing the SE module leads 
to a moderate degradation, while SAM often changes only marginally, 
implying that the improved 1D U-Net backbone already captures the 
overall spectral shape well, whereas SE mainly serves as a refinement 
module that strengthens absorption-related local details and enhances 
generation stability. Overall, FiLM determines whether conditional 

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 10

| Dataset | p | MMD2 | SWD | SAM |
| --- | --- | --- | --- | --- |
| American ginseng | 0.0 | 0.0855 | 0.0252 | 0.0273 |
|  | 0.1 | 0.0678 | 0.0214 | 0.0249 |
|  | 0.5 | 0.0640 | 0.0192 | 0.0317 |
|  | 0.9 | 0.1546 | 0.0284 | 0.0339 |
| Corn kernel | 0.0 | 0.0322 | 0.0096 | 0.0246 |
|  | 0.1 | 0.0668 | 0.0160 | 0.0248 |
|  | 0.5 | 0.0907 | 0.0201 | 0.0235 |
|  | 0.9 | 0.1171 | 0.0349 | 0.0261 |
| Tablet | 0.0 | 0.0166 | 0.0620 | 0.0186 |
|  | 0.1 | 0.0197 | 0.0347 | 0.0199 |
|  | 0.5 | 0.0138 | 0.0499 | 0.0228 |
|  | 0.9 | 0.0594 | 0.0737 | 0.0246 |

### Detected grid for Table 11

| Dataset | SE | FiLM | CGN | MMD2 | SWD | SAM |
| --- | --- | --- | --- | --- | --- | --- |
| American | √ | – | √ | 0.4382 ± | 0.0556 ± | 0.0651 ± |
| ginseng |  |  |  | 0.0307 | 0.0045 | 0.0046 |
|  |  |  |  | 0.0755 ± | 0.0254 ± | 0.0281 ± |
|  | – | √ | √ | 0.0039 | 0.0013 | 0.0014 |
|  |  |  |  | 0.0704 ± | 0.0297 ± | 0.0246 ± |
|  | √ | √ | – | 0.0034 | 0.0017 | 0.0012 |
|  |  |  |  | 0.0677 ± | 0.0215 ± | 0.0248 ± |
|  | √ | √ | √ | 0.0016 | 0.0007 | 0.0010 |
|  |  |  |  | 0.4926 ± | 0.0925 ± | 0.1056 ± |
|  | √ | – | √ | 0.0363 | 0.0077 | 0.0081 |
|  |  |  |  | 0.0862 ± | 0.0308 | 0.0248 ± |
|  | – | √ | √ | 0.0043 | ±0.0017 | 0.0012 |
|  |  |  |  | 0.0762 ± | 0.0188 ± | 0.0286 ± |
|  | √ | √ | – | 0.0036 | 0.0010 | 0.0014 |
| Corn |  |  |  | 0.0669 ± | 0.0159 ± | 0.0247 ± |
| kernel | √ | √ | √ | 0.0019 | 0.0009 | 0.0008 |
|  | √ | – | √ | 0.1121 ±<br>0.0093<br>0.0434 ± | 0.0959 ±<br>0.0074<br>0.0576 ± | 0.0393 ±<br>0.0028<br>0.0204 ± |
|  | –<br>√ | √<br>√ | √<br>– | 0.0022<br>0.0358 ±<br>0.0017<br>0.0196 ± | 0.0027<br>0.0465 ±<br>0.0024<br>0.0346 ± | 0.0010<br>0.0220 ±<br>0.0011<br>0.0200 ± |
| Tablet | √ | √ | √ | 0.0006 | 0.0012 | 0.0009 |

## PDF Page 015

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

Fig. 13. Spectra generated by the ACDM variant without FiLM for the (a) American ginseng, (b) corn kernel, and (c) tablet datasets.

spectra remain smooth and well controlled, while CGN and SE provide 
complementary improvements in distribution alignment and local 
spectral fidelity.

3.7. Limitations of ACDM

Although ACDM showed consistent improvements across the three 
datasets, several limitations remain. First, diffusion-based generation 
has higher computational cost than single-pass generators, although 
ACDM is used only for offline augmentation and does not affect online 
regression latency. Second, its reliability depends on the size, coverage, 
and representativeness of labeled training data, and extrapolation 
beyond the observed label range remains unreliable. Third, although the 
same backbone was applied to all three datasets, task-specific retuning 
may still be required for different spectral ranges, resolutions, noise 
levels, and label distributions. Robustness to highly scattering media, 
severe band overlap, extreme moisture variation, instrument differ­
ences, and field conditions also remains unverified. The regression 
evaluation in this study was limited to from-scratch deep models and 
conventional regression models. Therefore, the observed augmentation 
gains should not be assumed to directly generalize to pretrained or self- 
supervised spectral regression models, which may respond differently to 
synthetic-data augmentation.

4. Conclusion

This study proposes a diffusion-based generative framework, termed 
ACDM, specifically designed for NIR spectra with continuous regression 
labels. The framework aims to enhance NIR spectral prediction through 
regression-oriented data augmentation. Across the predefined augmen­
tation settings, ACDM augmentation produced numerical improvements 
for all evaluated dataset–model combinations, although the magnitude 
of improvement varied. The improvement was most pronounced for 
ResNet1D on the American ginseng dataset, where R2 increased from 
0.9094 to 0.9462 (+0.0368). In contrast, relatively modest improve­
ments were observed for GBDT on the tablet and corn kernel datasets, 
with maximum observed R2 increases of 0.0255 and 0.0295, respec­
tively. The improvements obtained by VGG1D and ResNet1D on the 
other datasets ranged from 0.0304 to 0.0345. These results demonstrate 
that the benefit of ACDM depends to some extent on the characteristics 
of the dataset and downstream regression model. These conclusions are 
limited to the evaluated from-scratch deep regression models and con­
ventional regression models; whether comparable augmentation gains 
can be obtained with pretrained or self-supervised regression models 
remains to be investigated. Future work will focus on developing a label- 
efficient data augmentation framework. Abnormal or redundant syn­
thetic spectra will first be screened out, after which the retained samples 
will be incrementally added to the training set in small batches, with the 

augmentation scale adaptively determined according to changes in 
validation performance. In addition, broader cross-domain validation 
will be conducted, together with further investigation of physics- 
informed constraints and self-supervised regression methods.

Code availability

The source code for ACDM training and inference is publicly avail­
able at GitHub: https://github.com/hao-hz/acdm.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgements

The research has been partially supported by the National Natural 
Science Foundation of China (No. 62505077), the Key Projects of Sci­
ence and Technology Research of Henan Province (Grant No. 
242103810065), the Overseas Students Science and Technology Activ­
ities Project Merit Funding (Grant No. 221240012), the Open Project of 
Henan University of Technology Institute for Complexity Science (Grant 
No. CSKFJJ-2026-2), the Innovation and Entrepreneurship Team Project 
of Henan Academy of Sciences (Grant No. 20250109), and the Huai'an 
Basic Research Program (Grant No. HABL2023004).

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi. 
org/10.1016/j.saa.2026.128647.

Data availability

Data will be made available on request.

References

[1] V. Kumar, J. Kaur, K. Sharma, S. Kumar, R. Sharma, Role of analytical techniques 

in food quality control and safety, in: P. Chandra, P.S. Panesar (Eds.), Nanosensing 
and Bioanalytical Technologies in Food Quality Control, Springer, 2022, 
pp. 319–356, https://doi.org/10.1007/978-981-16-7029-9_12.
[2] M.R. Siddiqui, Z.A. AlOthman, N. Rahman, Analytical techniques in 

pharmaceutical analysis: a review, Arab. J. Chem. 10 (2017) S1409–S1421, 
https://doi.org/10.1016/j.arabjc.2013.04.016.
[3] S. Sethi, A. Joshi, B. Arora, O.P. Chauhan, Chemical composition of foods, in: O. 

P. Chauhan (Ed.), Advances in Food Chemistry, Springer, 2022, pp. 1–37, https:// 
doi.org/10.1007/978-981-19-4796-4_1.

15 
```

## PDF Page 016

```text
P. Li et al.                                                                                                                                                                                                                                        
Spectrochimica Acta Part A: Molecular and Biomolecular Spectroscopy 365 (2027) 128647 

[4] A. Sim˜oes, F. Veiga, C. Vitorino, Question-based review for pharmaceutical 

development: An enhanced quality approach, Eur. J. Pharm. Biopharm. 195 (2024) 
114174, https://doi.org/10.1016/j.ejpb.2023.114174.
[5] A.K. Malik, C. Blasco, Y. Pic´o, Liquid chromatography–mass spectrometry in food 

safety, J. Chromatogr. A 1217 (25) (2010) 4018–4040, https://doi.org/10.1016/j. 
chroma.2010.03.015.
[6] F. Klont, G. Hopfgartner, Mass spectrometry based approaches and strategies in 

bioanalysis for qualitative and quantitative analysis of pharmaceutically relevant 
molecules, Drug Discov. Today Technol. 40 (2021) 64–68, https://doi.org/ 
10.1016/j.ddtec.2021.10.004.
[7] G. Canpolat, ˙I. Dolak, C.G. Hussain, R. Keçili, C.M. Hussain, Introduction to green 

sample preparation, in: C.M. Hussain, J. Hernandez-Borges (Eds.), Green Sample 
Preparation Techniques: Concepts, Novel Materials and Solvents, and Applications, 
Royal Society of Chemistry, 2023, pp. 1–18, https://doi.org/10.1039/ 
BK9781839166419-00001.
[8] K.B. Be´c, J. Grabska, C.W. Huck, Interpretability in near-infrared (NIR) 

spectroscopy: current pathways to the long-standing challenge, TrAC Trends Anal. 
Chem. 189 (2025) 118254, https://doi.org/10.1016/j.trac.2025.118254.
[9] P. Mishra, D. Passos, F. Marini, J. Xu, J.M. Amigo, A.A. Gowen, J.J. Jansen, 

A. Biancolillo, J.M. Roger, D.N. Rutledge, A. Nordon, Deep learning for near- 
infrared spectral data modelling: hypes and benefits, TrAC Trends Anal. Chem. 157 
(2022) 116804, https://doi.org/10.1016/j.trac.2022.116804.
[10] X. Liu, H. An, W. Cai, X. Shao, Deep learning in spectral analysis: Modeling and 

imaging, TrAC Trends Anal. Chem. 172 (2024) 117612, https://doi.org/10.1016/j. 
trac.2024.117612.
[11] C. Daube, T. Xu, J. Zhan, A. Webb, R.A.A. Ince, O.G.B. Garrod, P.G. Schyns, 

Grounding deep neural network predictions of human categorization behavior in 
understandable functional features: the case of face identity, Patterns 2 (10) (2021) 
100348, https://doi.org/10.1016/j.patter.2021.100348.
[12] Bjerrum, E. J., Glahder, M., & Skov, T. (2017). Data augmentation of spectral data 

for convolutional neural network (CNN) based deep chemometrics. arXiv preprint 
arXiv:1710.01927. Doi:10.48550/arXiv.1710.01927.
[13] X. Li, J. Wei, C. Zhao, X. Fan, Y. Wang, Multi-domain fake news detection method 

based on generative adversarial network and graph network, Knowl.-Based Syst. 
319 (2025) 113665, https://doi.org/10.1016/j.knosys.2025.113665.
[14] L. Wu, T. Gao, C. Wen, K. Zhang, F. Kong, A high-dimensional video sequence 

completion method with traffic data completion generative adversarial networks, 
Wirel. Commun. Mob. Comput. 2021 (1) (2021) 8898681, https://doi.org/ 
10.1155/2021/8898681.
[15] X. Zhao, T. Yang, B. Li, X. Zhang, SwinGAN: a dual-domain Swin transformer-based 

generative adversarial network for MRI reconstruction, Comput. Biol. Med. 153 
(2023) 106513, https://doi.org/10.1016/j.compbiomed.2022.106513.
[16] G. Mu, J. Chen, Developing a conditional variational autoencoder to guide spectral 

data augmentation for calibration modeling, IEEE Trans. Instrum. Meas. 71 (2022) 
1–8, https://doi.org/10.1109/TIM.2022.3142060.
[17] H. Hu, Y. Mei, Y. Zhou, Y. Zhao, L. Fu, H. Xu, X. Mao, L. Huang, Optimizing starch 

content prediction in kudzu: integrating hyperspectral imaging and deep learning 
with WGAN-GP, Food Control 166 (2024) 110762, https://doi.org/10.1016/j. 
foodcont.2024.110762.
[18] Y. Huang, Z. Chen, J. Liu, Limited agricultural spectral dataset expansion based on 

generative adversarial networks, Comput. Electron. Agric. 215 (2023) 108385, 
https://doi.org/10.1016/j.compag.2023.108385.
[19] Y. Yu, W. Li, L. Bai, J. Duan, X. Zhang, UTDM: a universal transformer-based 

diffusion model for multi-weather-degraded images restoration, Vis. Comput. 41 
(6) (2025) 4269–4285, https://doi.org/10.1007/s00371-024-03659-x.
[20] Z. Li, W. Li, X. Zhang, J. Duan, L. Bai, DMMP-net: diffusion model-based missing 

part patching network for station air quality data generation completion, Int. J. 
Mach. Learn. Cybern. 16 (5) (2025) 3601–3612, https://doi.org/10.1007/s13042- 
024-02468-x.
[21] J. Wang, Y. Liang, X. Yang, M. Zhao, J. Xia, CELAT-DiffNet: channel-enhanced 

local attention transformer for underwater image enhancement based on diffusion 

models, J. Supercomput. 81 (13) (2025) 1285, https://doi.org/10.1007/s11227- 
025-07769-8.
[22] S. Zhang, L. Liu, G. Li, Y. Du, X. Wu, Z. Song, X. Li, Diffusion model-based image 

generative method for quality monitoring of direct grain harvesting, Computers 
and Electronics in Agriculture 233 (2025) 110130, https://doi.org/10.1016/j. 
compag.2025.110130.
[23] Y. Yang, H. Zhang, F. Wang, Y. Qin, Z. Yang, D. Zhai, L. Zhou, P. Li, A deep 

learning-based generative model for NIR spectral data augmentation and herbal 
medicine–food homologous classification, Infrared Phys. Technol. 153 (2026) 
106341, https://doi.org/10.1016/j.infrared.2025.106341.
[24] X. Ding, Y. Wang, K. Zhang, Z.J. Wang, CCDM: continuous conditional diffusion 

models for image generation, IEEE Trans. Multimed. 28 (2026) 4360–4372, 
https://doi.org/10.1109/TMM.2026.3660128.
[25] P. Li, S. Wang, L. Yu, A. Liu, D. Zhai, Z. Yang, Y. Qin, Y. Yang, Non-destructive 

origin and ginsenoside analysis of American ginseng via NIR and deep learning, 
Spectrochim. Acta A Mol. Biomol. Spectrosc. 334 (2025) 125913, https://doi.org/ 
10.1016/j.saa.2025.125913.
[26] L. Xu, J. Liu, C. Wang, Z. Li, D. Zhang, Rapid determination of the main 

components of corn based on near-infrared spectroscopy and a BiPLS-PCA-ELM 
model, Appl. Optics 62 (11) (2023) 2756–2765, https://doi.org/10.1364/ 
AO.485099.
[27] Y. Sharma, N. Wadhawan, S. Lakhawat, S.K. Jain, R. Babel, Analysis of nutritional 

composition of popular maize varieties, The Pharma Innovation Journal 11 (10) 
(2022) 238–241.
[28] J. Sohl-Dickstein, E. Weiss, N. Maheswaranathan, S. Ganguli, Deep unsupervised 

learning using nonequilibrium thermodynamics, in: F. Bach, D.M. Blei (Eds.), 
Proceedings of the 32nd International Conference on Machine Learning (Vol. 37, 
Pp. 2256–2265), 2015. PMLR, https://proceedings.mlr.press/v37/sohl-dickstei 
n15.html.
[29] L. Van der Maaten, G. Hinton, Visualizing data using t-SNE, J. Mach. Learn. Res. 9 

(2008) 2579–2605.
[30] Y. Xu, B. Du, L. Zhang, Can we generate good samples for hyperspectral 

classification? A generative adversarial network based method, in: In 2018 IEEE 
International Geoscience and Remote Sensing Symposium (IGARSS), IEEE, 2018, 
pp. 5752–5755, https://doi.org/10.1109/IGARSS.2018.8519295.
[31] I. Gulrajani, F. Ahmed, M. Arjovsky, V. Dumoulin, A.C. Courville, Improved 

training of Wasserstein GANs, Adv. Neural Inf. Proces. Syst. 30 (2017) 5767–5777.
[32] Q. Wang, B. Zhou, W. Hua, J. Ying, X. Liu, Y. Cheng, Weighted spectral correlation 

angle target detection method for land-based hyperspectral imaging, Front. 
Optoelectron. 16 (2023) 43, https://doi.org/10.1007/s12200-023-00100-4.
[33] Ho, J., & Salimans, T. (2021). Classifier-free diffusion guidance. NeurIPS 2021 

workshop on deep generative models and downstream applications.
[34] Y. Mu, J. Wang, W. Wei, H. Guo, L. Wang, X. Liu, Information granulation-based 

fuzzy partition in decision tree induction, Inform. Sci. 608 (2022) 1651–1674, 
https://doi.org/10.1016/j.ins.2022.07.055.
[35] L. Yang, Y. Dong, Z. Wang, F. Gao, One-dimensional CNN model of network traffic 

classification based on transfer learning, KSII Trans. Int. Info. Syst. 18 (2) (2024) 
420–437, https://doi.org/10.3837/tiis.2024.02.008.
[36] S. Pan, Z. Chang, WD-1D-VGG19-FEA: An efficient wood defect elastic modulus 

predictive model, Sensors 24 (17) (2024) 5572, https://doi.org/10.3390/ 
s24175572.
[37] Y. Li, J. Jin, J. Ma, F. Zhu, B. Jin, J. Liang, C.L.P. Chen, Imbalanced least squares 

regression with adaptive weight learning, Inform. Sci. 648 (2023) 119541, https:// 
doi.org/10.1016/j.ins.2023.119541.
[38] Y. Yang, Y. Zhang, L. Yu, P. Lv, Y. Qin, C. Cai, Z. Liu, D. Zhai, P. Li, N. Zhang, Pre- 

harvest and post-harvest plant-based food quality evaluation based on near- 
infrared spectroscopy coupled with multiscale deep ensemble learning, Food 
Chem. 508 (2026) 148344, https://doi.org/10.1016/j.foodchem.2026.148344.
[39] P.-Y. Fu, Y. Wen, Y.-K. Zhang, L.-Q. Li, H.-H. Yang, Deep learning modelling and 

model transfer for near-infrared spectroscopy quantitative analysis, Spectrosc. 
Spectr. Anal. 43 (1) (2023) 310–319, https://doi.org/10.3964/j.issn.1000-0593 
(2023)01-0310-10.

16 
```
