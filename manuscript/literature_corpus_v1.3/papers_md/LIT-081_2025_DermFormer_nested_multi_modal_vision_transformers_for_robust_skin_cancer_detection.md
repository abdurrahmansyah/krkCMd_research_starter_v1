---
paper_id: "LIT-081"
original_filename: "2025 DermFormer nested multi-modal vision transformers for robust skin cancer detection.pdf"
original_relative_path: "papers/2025 DermFormer nested multi-modal vision transformers for robust skin cancer detection.pdf"
original_pdf_sha256: "5b5c33817ccd6cd6a596a71e10195f6af35a2e3db27e82faf25be71ba10204a6"
title: "DermFormer: nested multi-modal vision transformers for robust skin cancer detection"
authors: "Cockayne, Matthew J. and Ortolani, Marco and Al-Bander, Baidaa"
year: 2025
journal_or_conference: "Pattern Analysis and Applications"
doi: "10.1007/s10044-025-01572-0"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Pattern Analysis and Applications (2025) 28:194
https://doi.org/10.1007/s10044-025-01572-0

ORIGINAL ARTICLE

DermFormer: nested multi-modal vision transformers for robust skin 
cancer detection

Matthew J. Cockayne1 · Marco Ortolani1 · Baidaa Al-Bander1

Received: 3 September 2025 / Accepted: 18 October 2025 / Published online: 20 November 2025
© Crown 2025

Abstract
Deep learning shows strong potential for automated skin cancer detection, but clinical adoption requires models that 
maintain high diagnostic accuracy while demonstrating robustness to real-world data variations. Multi-modal approaches 
integrating dermoscopic images, clinical images, and patient metadata achieve superior performance compared to single-
modality methods. However, existing fusion strategies inadequately address the performance-robustness trade-off, often 
improving accuracy on lab-quality data while compromising reliability under corrupted or noisy inputs typical of real-
world clinical settings. We propose DermFormer, a transformer-based multi-modal architecture addressing this limita­
tion through entropy-weighted ensemble classification heads and a hybrid fusion mechanism that preserves uni-modal 
representations while capturing inter-modality relationships. Our method combines dermoscopic and clinical images 
with tabular metadata using hierarchical transformers and cross-attention for modality integration. The entropy-weighted 
ensemble dynamically adjusts modality contributions based on prediction confidence, enabling dynamic feature selection 
when individual modalities are corrupted. We evaluate DermFormer on the Derm7pt dataset for multi-class diagnosis and 
seven-point checklist classification under clean and corrupted conditions. DermFormer achieves state-of-the-art perfor­
mance (diagnosis accuracy: 0.779, F-score: 0.684) while maintaining superior robustness to common corruptions including 
Gaussian noise, motion blur, and JPEG compression. By maintaining performance under realistic clinical conditions, this 
work addresses a critical adoption barrier for automated diagnostic systems, enabling reliable AI-assisted dermatology 
across diverse healthcare settings and supporting earlier melanoma detection at scale. Code available at: ​h​t​t​p​s​:​/​/​g​i​t​h​u​b​.​c​
o​m​/​x​r​a​i​k​e​e​l​e​/​D​e​r​m​F​o​r​m​e​r

Keywords  Skin lesion classification · Robustness · Multi-modal learning · Cross-modal fusion · Multi-class 
classification · Transformers

1  Introduction

Skin cancer, particularly melanoma, represents a grow­
ing global health challenge with a predicted 18% increase 
in cases over the past five years [1, 2]. While automated 
diagnostic systems show promise for supporting healthcare 
professionals in meeting timeline targets, clinical adoption 
remains limited due to fundamental concerns about model 
reliability and interpretability in real-world conditions [3, 
4].

	
 Matthew J. Cockayne

m.j.cockayne@keele.ac.uk

1	
School of Computer Science and Mathematics, Keele 
University, Keele, Staffordshire ST5 5BG, UK

Current skin cancer detection systems face three critical 
limitations that hinder their use in clinical practice. Most 
existing approaches rely on just one modality, typically der­
moscopic images, disregarding the broader diagnostic con­
text in which dermatologists also consider clinical images, 
and patient metadata alongside dermoscopic features [5]. 
Strategies combining diverse input sources have been shown 
to achieve improved accuracy on laboratory-quality data, 
at the cost of substantial performance degradation when 
exposed to corrupted or noisy inputs typical of real-world 
clinical settings [6]. Finally, limited availability of labeled 
clinical feature data restricts the development of clinically 
interpretable systems that align with evidence-based diag­
nostic frameworks such as the seven-point checklist [7].

Multi-modal learning offers a pathway to address data 
scarcity by fusing complementary information across 

1 3
```

## PDF Page 002

```text
194 
Page 2 of 17

modalities, with transformer architectures showing par­
ticular promise due to their modality-agnostic attention 
mechanisms [8]. However, documented applications of 
such methods to skin cancer detection predominantly 
employ simplistic fusion strategies that fail to balance per­
formance gains with robustness requirements. When indi­
vidual modalities become corrupted, a common occurrence 
in clinical practice due to motion blur, lighting variations, or 
acquisition artifacts, these systems often experience major 
performance drops as fixed fusion weights treat unreliable 
features equally [9].

To address these limitations, we propose DermFormer, 
a transformer-based multi-modal architecture that achieves 
robust skin cancer detection through three primary contri­
butions: a hybrid fusion mechanism that constructs joint 
representations while preserving uni-modal feature integ­
rity, entropy-weighted ensemble classification heads that 
dynamically adjust modality contributions based on pre­
diction confidence, and a comprehensive evaluation frame­
work that assesses both diagnostic accuracy and robustness 
under realistic to extreme corruption scenarios. Our method 
allows reliable multi-modal diagnosis that adapts to varying 
data quality conditions while maintaining clinical interpret­
ability through joint classification of lesion diagnosis and 
seven-point checklist features.

In this paper, we introduce the following contributions:

	
●
DermFormer, a transformer-based architecture that 
combines nested vision transformers for image feature 
extraction with a vanilla transformer for tabular meta­
data, using a hybrid fusion mechanism to capture inter-
modality relationships while preserving uni-modal rep­
resentations for robustness.
	
●
An entropy-weighted ensemble classification mecha­
nism that dynamically adjusts modality contributions 
based on prediction confidence, allowing robust per­
formance when individual modalities are corrupted or 
missing, addressing the performance-robustness trade-
off in multi-modal skin cancer detection.
	
●
We present a thorough robustness evaluation protocol 
for skin lesion classifiers, demonstrating that Derm­
Former achieves SOTA performance on the Derm7pt 
dataset (diagnosis accuracy: 0.779, F-score: 0.684) 
while maintaining performance under common image 
corruptions compared to existing approaches.

The remainder of the paper is structured as follows: Sect. 2 
reviews relevant literature and existing approaches related 
to our work. Section 3 details the proposed methodology, 
including the model architecture and techniques used. 
Section 4 presents the experimental setup, dataset details, 
evaluation metrics, and results analysis. Finally, Sect.  5 

1 3

Pattern Analysis and Applications (2025) 28:194

summarizes the findings of this study and discusses poten­
tial directions for future research.

2  Related work

2.1  Multi-modal skin cancer detection

Skin cancer detection has advanced from approaches rely­
ing solely on dermoscopic images to multi-modal systems 
that can integrate diverse data sources. Earlier works have 
focused on CNN-based architectures for direct diagnosis 
classification [10, 11], achieving strong performance on 
single-modality benchmarks but lacking clinical interpret­
ability and robustness to real-world conditions.

Kawahara et al. [7] introduced the first comprehensive 
multi-modal approach, combining dermoscopic images, 
clinical images, and patient metadata for joint diagnosis and 
seven-point checklist prediction. Their InceptionV3-based 
architecture employed late-fusion concatenation of global 
average pooled features, with a multi-task loss function 
enabling predictions from any available modality subset. 
However, uniform fusion weights ignore modality reliabil­
ity at inference time, and there is no inter-modal interaction 
during feature extraction.

Recent advances have attempted to address these limi­
tations through more sophisticated fusion strategies. Bi et 
al. [12] proposed HcCNN with a shared “hyper-branch” 
for complementary feature learning, while Zhang et al. 
[13] introduced TFormer using Swin transformers with 
multi-head cross-attention for image modalities. Shu et al. 
[14] developed a hybrid approach combining ConvNext 
branches with cross-modal interaction modules. Despite 
these advances, existing methods remain limited by fixed 
fusion architectures that cannot adapt to varying data qual­
ity, insufficient evaluation of robustness under realistic cor­
ruption scenarios, and reliance on late-stage fusion that fails 
to capture optimal joint representations.

2.2  Multi-modal fusion strategies and robustness

Multi-modal fusion strategies for medical imaging can be 
categorized into early, late, and hybrid approaches, each 
presenting distinct trade-offs between performance and 
robustness [9]. Early fusion concatenates raw features 
before processing, enabling joint representation learning 
but suffering from modality misalignment and scale differ­
ences. Late fusion combines predictions from independent 
modality-specific networks, providing robustness to miss­
ing modalities but losing inter-modal interactions. Previous 
hybrid fusion methods process modalities independently 
and combine intermediate representations from inter-layer 
```

## PDF Page 003

```text
Pattern Analysis and Applications (2025) 28:194

outputs, offering a balance but often at the cost of increased 
computational complexity.

Transformer architectures have revolutionized multi-
modal learning through their modality-agnostic atten­
tion mechanisms [8]. Unlike CNNs that require carefully 
designed fusion modules, transformers can process diverse 
data types through unified attention operations. However, 
a common critical vulnerability of multi-modal transform­
ers is their decreased robustness as compared to uni-modal 
counterparts, in the presence of corrupted or missing 
modalities [6, 15]. This may prove exceedingly limiting for 
live clinical deployment, where data quality variations are 
common.

Few works have explicitly addressed robustness in multi-
modal skin cancer detection. Zuo et al. [16] introduced 
uncertainty-aware late fusion for CNN networks but did 
not comprehensively evaluate robustness under realistic 
corruption scenarios. Robust evaluation typically employs 
systematic corruption benchmarks, such as those proposed 
by Hendrycks & Dietterich [17], which simulate real-world 
image perturbations including noise, blur, weather effects, 
and compression artifacts. Methods to increase the robust­
ness of an implementation vary from the simplest approach, 
regularization strategies such as data augmentation like 
AugMix [18], to adversarial training schemes [19]. How­
ever, the scarcity of available data limits the use of complex 
augmentation and adversarial learning to prevent impact 
on the baseline training performance, therefore making it 
necessary to address robustness architecturally through the 
fusion mechanism. The lack of robustness-aware multi-
modal design represents a critical barrier to clinical adop­
tion, as healthcare systems require reliable performance 
across across real-world variations in data quality.

2.3  Real-world clinical challenges

Skin cancer diagnosis follows established clinical proto­
cols that integrate multiple information sources. The seven-
point checklist, comprising major criteria (atypical pigment 
network, blue-whitish veil, atypical vascular pattern) and 
minor criteria (irregular streaks, irregular pigmentation, 
irregular dots/globules, regression structures), provides a 
systematic framework for melanoma risk assessment [20]. 
Clinical practice inherently relies on multi-modal data inte­
gration: dermatologists examine dermoscopic images for 
fine structural details, clinical images for lesion context and 
surrounding skin, and patient history for risk factors and 
lesion evolution.

Current automated systems fail to mirror this multi-
modal diagnostic approach, creating a fundamental mis­
match between algorithmic decision-making and clinical 
workflows. This disconnect manifests in three gaps: reliance 

Page 3 of 17 
194

on single imaging modalities that ignore complementary 
information available to clinicians, lack of clinical feature 
prediction that could provide interpretable diagnostic ratio­
nale, and insufficient robustness to handle the data quality 
variations inherent in clinical practice settings. Common 
real-world data variations include motion blur from patient 
movement, lighting variations between clinical sites, arti­
facts from image capturing, and varying equipment qual­
ity across healthcare providers. The variability of data in 
real-world settings creates an urgent need for systems that 
can reliably support clinical decision-making across these 
diverse practice environments, with models being chal­
lenged to handle this quality variation absent from labora­
tory settings.

These practical considerations highlight the critical 
importance of robustness in clinical AI systems. A diagnos­
tic tool that achieves high accuracy on clean laboratory data 
but fails when faced with typical clinical conditions can­
not provide reliable support to healthcare providers. Our 
work addresses this fundamental challenge by developing 
a multi-modal architecture specifically designed to maintain 
diagnostic accuracy while demonstrating robustness to real­
istic data quality variations, as well as stress-testing with 
more extreme corruptions, enabling greater confidence and 
trust for deployment across diverse clinical environments.

2.4  Transformer architectures for medical multi-
modal learning

The adaptation of transformers to medical imaging has been 
driven by their ability to handle multiple modalities in a uni­
fied architecture. Vision Transformers (ViTs) [21] demon­
strated competitive performance with CNNs while offering 
greater flexibility for multi-modal integration. However, 
the computational demands of global attention limit their 
applicability to high-resolution medical images common in 
dermatology.

Hierarchical vision transformers address these limitations 
through local attention mechanisms. Swin Transformers 
[22] introduce window-based attention that scales linearly 
with image size, while Nested Transformers (NesT) [23] 
apply hierarchical processing to local image blocks. NesT 
architectures are particularly suited to size-limited medical 
datasets due to their data-efficient design and ability to cap­
ture multi-scale features essential for skin lesion analysis.

For tabular medical data, TabTransformer [24] provides 
an effective approach to categorical feature extraction 
through attention mechanisms. However, optimal strategies 
for integrating tabular transformers with vision transform­
ers in medical multi-modal systems were not investigated, 
particularly under robustness constraints.

1 3
```

## PDF Page 004

```text
194 
Page 4 of 17

The literature reveals three critical gaps that are a barrier 
to clinical deployment of multi-modal skin cancer detec­
tion. First, existing fusion strategies employ fixed archi­
tectures with uniform weighting that cannot adapt when 
individual modalities become corrupted [7, 13]. Second, 
despite known vulnerabilities of multi-modal transformers 
to corrupted inputs [6, 15], systematic robustness evaluation 
under realistic clinical conditions remains limited. Third, 
integration of tabular metadata with hierarchical vision 
transformers for data-efficient learning in small medical 
datasets is underexplored. DermFormer addresses these 
limitations through entropy-weighted ensemble classifica­
tion heads that dynamically adjust modality contributions 
based on prediction confidence, a hybrid fusion mechanism 
that preserves uni-modal representations while enabling 
cross-attention between modalities, and comprehensive 
evaluation under systematic corruption benchmarks. This 
robustness-aware design enables reliable multi-modal diag­
nosis across diverse clinical environments with varying data 
quality.

3  Methodology

3.1  DermFormer architecture

The proposed pure-transformer architecture for DermFormer 
is presented in Fig. 1. The Multi-branch network architecture 
combines Dermoscopic, Clinical and Meta-data branches of 
NesT, as feature extraction networks, with a Joint Represen­
tation Network. The joint representation network takes an 
early-fusion and embedding of all input modalities, which 
is later used to provide uni-modal branches with a context-
based joint feature space. This branch takes advantage of the 
increased performance achieved through modality-fusion 
while preserving uni-modal robustness in the case of miss­
ing or corrupted data for real-world generalization. Previ­
ous work has either focused on late-stage fusion, which fails 

 

Fig. 1  Proposed DermFormer 
architecture: (1) Dermoscopic 
image NesT feature extraction 
network. (2) Joint representa­
tion of dermoscopic, clinical and 
meta-data NesT feature extraction 
network. (3) Clinical image NesT 
feature extraction network. (4) 
Tabular meta-data TabTransformer 
feature extraction network. (5) 
Entropy-weighted ensemble classi­
fication heads taking output feature 
maps from each branch (e.g. fderm 
for dermoscopic branch) and per­
forming a joint classification based 
on branch uncertainty

1 3

Pattern Analysis and Applications (2025) 28:194

to capture a shared feature space, or on throughout-fusion, 
where linking the latent representations of modalities can 
increase performance at the cost of producing models less 
capable of handling real-world data scenarios, which are 
critical in this domain. DermFormer takes dermoscopic and 
clinical feature maps, performs multi-head cross-attention 
with the joint representation feature map and combines these 
into a context-aware multi-modal representation. While this 
cross-modal fusion is late-stage, the joint representation acts 
to allow modality specific features to be combined to a more 
compatible feature space. To additionally ensure the robust­
ness of DermFormer, uncertainty-aware entropy-weighted 
ensemble classification heads and dynamic moving average 
multi-task loss function are proposed.

3.2  Joint modality representation

To form a fused input to the joint representation branch, 
dermoscopic and clinical image data is combined with 
tabular meta-data by projecting the latter over the spatial 
dimensions of the image data prior to embedding, as shown 
in Eq. 2. This early fusion approach for metadata ensures 
that the categorical information (location, sex, elevation, 
etc.) is spatially embedded across the image dimensions, 
allowing the transformer to learn location-aware contextual 
relationships between patient characteristics and visual fea­
tures. This fused representation is passed through a NesT 
network, consisting of three hierarchical levels of stacked 
transformer blocks, with the output feature map being 
used to perform cross-attention. In contrast, the uni-modal 
branch outputs, fDerm and fCli, are processed indepen­
dently through separate NesT networks before late fusion 
via multi-head cross-attention layers. This late fusion strat­
egy for images preserves the distinct feature characteris­
tics of dermoscopic and clinical modalities, enabling the 
entropy-weighted ensemble to assess individual modality 
reliability. The key aspect of our hybrid approach lies in 
the cross-attention mechanism between uni-modal branches 
```

## PDF Page 005

```text
Pattern Analysis and Applications (2025) 28:194

and the joint representation. Specifically, each uni-modal 
feature map (fDerm and fCli) undergoes cross-attention with 
the joint representation feature map (fJoint), where the uni-
modal features serve as queries and the joint representation 
provides keys and values. This creates an approximation of 
the throughout-fusion effect that allows uni-modal branches 
to access inter-modal contextual information without com­
promising their individual feature integrity.

This mechanism enables each modality to selectively 
attend to relevant multi-modal context while maintaining 
its distinct representational pathway, effectively bridging 
the gap between early fusion’s joint learning capabilities 
and late fusion’s modality-specific robustness, without sac­
rificing robustness associated with throughout fusion. The 
cross-attended features are then concatenated and passed 
to attention heads consisting of linear, batch-normalization, 
ReLU and Dropout layers. The context-aware multi-modal 
representation, fContext, is then combined in a similar 
fashion with the meta-data output fmeta. Meta-data is not 
used as an independent classifier, as the available clinical 
metadata alone (location of lesion, sex, elevation, diag­
nostic difficulty and management) is not clinically useful 
independent of visual data for reliable skin lesion diagnosis. 
DermFormer is designed to use metadata as complementary 
contextual information that enhances visual feature inter­
pretation, mirroring clinical practice where dermatologists 
integrate patient demographics with dermoscopic findings. 
This choice prioritizes clinically interpretable multi-modal 
fusion over treating metadata as a standalone diagnostic 
tool, providing a reliable solution that reflects real-world 
diagnostic workflows. To mathematically represent the 
projection of tabular meta-data MetaCat into a spatially 
compatible format before fusion with image data, this trans­
formation MetaProjected is represented by a linear projec­
tion, followed by a spatial reshaping:

Linear Projection

MetaLinear = Wmeta · MetaCat + bmeta
(1)

Spatial Reshaping

MetaProjected = Reshape(MetaLinear, (N, 3, 224, 224))
(2)

Where:

MetaCat ∈RN×5
(Concatenated metadata features for batch size N)

(3)

Page 5 of 17 
194

bmeta ∈R1×150528
(Bias vector)

(5)

MetaLinear ∈RN×150528
(Projected feature vectors)

(6)

MetaProjected ∈RN×3×224×224
(Spatially organized metadata tensor)

(7)

3.3  Entropy-weighted ensemble classification 
heads (EECH)

Given that the uniform fidelity of input data to a multi-
modal model at the point of inference cannot be guaran­
teed, the weighting of each modalities’ contribution to the 
predicted outcome should be based on its relative level of 
uncertainty. In contrast to the previous work discussed, with 
the exception of Zuo et al. [16], that has combined modali­
ties uni-formally, our work dynamically weights the contri­
bution of individual modalities. The EECH modules utilize 
the entropy of the probability distributions of each branch’s 
output to weight an ensemble prediction, as shown in Eq. 10. 
The entropy of a given branch with a probability distribu­
tion p for classes in the range 1 to C, is shown in Eq. 8, 
where ϵ = 1e−8 is a small factor to prevent zero-division.

C
∑

H (p) = −

pi (log (pi + ϵ))
(8)

i=1

The entropy for each branch is used in Eq. 9 to calculate the 
branch weights WBranch from its inverse, with higher weight 
assigned to more confident branches. The entropy values are 
normalized by dividing the entropy for each branch by the 
sum of entropy across all branches. Therefore, as shown in 
Eq. 10, the ensemble prediction from all branches is given 
by the weighted sum of all branch predictions.

WBranch = 1 −HBranch

B
∑

Hb

(9)

b=1

B
∑

Wbpb

b=1

pensemble =


(10)

B
∑

Wb

b=1

Wmeta ∈R5×150528
(Learned projection matrix, where 150528 = 3 × 224 × 224)

(4)

1 3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
194 
Page 6 of 17

Given the entropy-based weights, this results in a prediction 
which is dependent on the relative confidence of constituent 
branches rather than being considered equally. The EECH 
modules provide robust classification that can adapt to real-
world data scenarios, i.e. even if clinical image data is not 
present, then the EECH module would expect to return high 
entropy values for fCli and would therefore not contribute as 
HCli ≈ 1 results in WCli ≈ 0.

3.4  Multi-modal multi-task loss

In order to assist learning in a multi-class scenario, this 
research treats this as a multi-task problem. As such, a 
dynamically weighted multi-task loss function is used to 
weight the influence of different branches based on it’s 
recent performance. This is achieved by using the mov­
ing average of each branches loss to produce weights that 
emphasize high performing branches, while being able to 
adapt throughout training.

L (xd, xc, xm, xdc, y, z; θ) = WDer · L(xd, y, z; θd)

+WCli · L(xc, y, z; θc)
+WContext · L(xd, xc, xdc, y, z; θdc),
+WMeta · L(xd, xc, xm, xdc, y, z; θdcm)


(11)

The overall loss, shown in Eq. 11, is a weighted sum of the 
dermoscopic, clinical, context and meta predictions. Indi­
vidual branch loss weights are calculated as being inversely 
proportional to moving average of branch losses, allowing 
for stable learning by assigning greater weight to more reli­
able branches and can shift focus if a branch later becomes 
more reliable. This is shown in eq. 12 where ϵ = 1e−8 is a 
small constant to prevent zero division.

1
MABranch+ϵ
∑

WBranch =

1
MAb+ϵ 
(12)

b

This form of moving average loss has seen success in multi-
task learning, where task difficulty is not homogeneous. 
Given that dermoscopic data may be the preferred format for 
detecting finer detail features, such as vascular structures, 
the dermoscopic branch may initially be more effective than 
the clinical branch. Therefore, assuming these tasks are of 

Table 1  Class distribution across diagnosis (DIAG) in the derm7pt 
dataset
Label Name
Abbreviation
Count
Melanoma
MEL
252
Nevus
NEV
575
Seborrheic Keratosis
SK
45
Basal Cell Carcinoma
BCC
42
Miscellaneous
MISC
97

1 3

Pattern Analysis and Applications (2025) 28:194

varying difficulty for each branch, the model focuses more 
on the high-performing branch while not shutting down the 
under-performing branch entirely, allowing it to learn.

MA(t)

Branch = α · MA(t−1)

Branch + (1 −α) · L(t)

Branch
(13)

Where t represents the current training step, α is a smooth­
ing factor set to 0.8 for stability, L(t)

Branch is the loss at time 

step and the initial value of the branch moving average loss 
MA(t)

Branch is defined as the branch loss L(t)

Branch.

4  Experiments and results

In this section, the dataset, implementation details, evalu­
ation metrics as well as both performance and robustness 
experiments are introduced. Our benchmarking experiments 
involve an ablation study of uni-modal and multi-modal 
variations of the DermFormer model as well as compari­
son to existing state-of-the-art implementations. From the 
viewpoint of robustness, two sets of experiments are con­
ducted to replicate potential real-world data scenarios: The 
first, simulating missing or corrupted data by replacing an 
increasing percentage of the test data with random noise 
for each combination of the multi-modal data. The second, 
imposing corruptions of 17 varying types and severity to 
the test set.

4.1  Dataset

This work uses the publicly available derm7pt,1 a multi-
modal dataset containing 1011 skin lesion cases with each 
case having clinical and dermoscopic image data as well as 
patient metadata. Following the procedure of Kawahara et 
al. [7], data splitting is handled by using provided indices 
into three sets of 413 training cases, 203 validation cases, 
and 395 test cases. In addition, the class imbalance of the 
dataset is considerable and requires the use of regularization 
techniques to reduce overfitting.

The dataset comprises a combination of two distinct clas­
sification tasks with different output structures. The diag­
nosis task is a multi-class classification problem with five 
mutually exclusive diagnosis categories (melanoma, nevus, 
basal cell carcinoma, etc.) shown in Table 1. The seven-
point checklist task is a multi-label classification problem 
where each lesion has dermatologist evaluated labels for 
the presence of seven clinical features (pigment network, 
blue-whitish veil, vascular structure, etc.) shown in Table 2. 
This dual-task formulation of where each patient case has 

1  Dataset available at: ​h​t​t​p​s​:​/​/​d​e​r​m​.​c​s​.​s​f​u​.​c​a​/​W​e​l​c​o​m​e​.​h​t​m​l.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Label Name | Abbreviation | Count |
| --- | --- | --- |
| Melanoma | MEL | 252 |
| Nevus | NEV | 575 |
| Seborrheic Keratosis | SK | 45 |
| Basal Cell Carcinoma | BCC | 42 |
| Miscellaneous | MISC | 97 |

## PDF Page 007

```text
Pattern Analysis and Applications (2025) 28:194

Table 2  Class distribution across seven-point checklist in the derm7pt 
dataset
Label Name
Abbreviation
Count
Pigment Network (PN)
   Absent
ABS
400
   Typical
TYP
381
   Atypical
ATP
230
Vascular Structures (VS)
   Absent
ABS
823
   Regular
REG
117
   Irregular
IR
71
Blue Whitish Veil (BWV)
   Absent
ABS
816
   Present
PRS
195
Pigmentation (PIG)
   Absent
ABS
588
   Regular
ABS
118
   Irregular
IR
305
Streaks (STR)
   Absent
ABS
653
   Regular
REG
107
   Irregular
IR
251
Dots and Globules (DaG)
   Absent
ABS
229
   Regular
REG
334
   Irregular
IR
448
Regression Structures (RS)
   Absent
ABS
758
   Present
PRS
253

8 labels representing a diagnosis category sub-class label 
and seven clinical feature sub-class labels reflects the multi-
class multi-label nature of this problem.

4.2  Implementation details

All work was performed using Python and Pytorch to imple­
ment DermFormer, which was trained and tested on an 
Ubuntu OS PC with a NVIDIA GeForce RTX 3060 GPU 
and 12 GB of VRAM. Additionally a high-performance 
computing (HPC) cluster was used for repeat experiments. 
Each compute node was equipped with 64 Intel CPU cores 
(2 × Intel Xeon Gold 6430, 32 cores per processor, 2.1 
GHz), 512 GB of RAM, and 4 NVIDIA L40 GPUs with 48 
GB of VRAM each, connected via PCIe. The HPC environ­
ment provided access to the NVIDIA HPC SDK which was 
used to enable CUDA 12.0 support. Across all experiments, 
the memory footprint remained below 15 GB of system 
RAM per process. Our implementation utilizes Nested hier­
archical Transformers (NesT) [23] as the backbone feature 
extraction networks for DermFormer and are loaded with 
pre-trained weights from ImageNet-1K. The dataset is aug­
mented using vertical flip, horizontal flip, random 45 degree 
rotations and dropout of twenty 1x1 pixels with zero values. 

Page 7 of 17 
194

For training, the batch size was set to 16. For optimizer and 
learning rate scheduler, we use AdamW and cosine anneal­
ing with initial values of 1e−4 for both learning rate and 
weight decay. Each experiment is trained for 200 epochs 
with a patience of 25 epochs, and the model with the highest 
average accuracy on the validation set is saved for testing.

4.3  Evaluation metrics

The performance evaluation metrics used in this work are 
common benchmarking metrics. This includes accuracy 
(ACC), precision (PRE), sensitivity (SEN), specificity 
(SPE) and F-score. Given that the dataset used is highly 
imbalanced, models were evaluated using F-score, while 
a number of previous works have presented AUC-ROC [7, 
12, 16]. F-score is used due to the importance of assessing 
false positives and false negatives for skin lesion diagnosis. 
This is so the appropriate performance quality for practical 
use in medical imaging is evaluated, given the majority of 
the data represents healthy cases rather than diagnosed con­
ditions, as the minority classes are of greater importance. As 
AUC gives equal weight to all considered classes, it may not 
highlight poor performance on the minority class, meaning 
it may still report a high AUC value and thereby give a mis­
leading indication to clinicians.

4.4  Derm7pt benchmarking

In order to validate the performance of our approach, a 
series of benchmarking experiments are performed for the 
derm7pt dataset. These experiments consist of two parts: 
variations of modality and fusion strategies for NesT back­
bone models and comparison to SOTA approaches. The 
experiments to show the effect on performance of utilizing 
multi-modal data and the ways in which their features are 
fused are shown in Table 3. For meaningful comparison, the 
data-augmentation is consistent for all variations as previ­
ously described and the loss function used is cross-entropy.

The first experiment compares the performance of classi­
fication accuracy for variations of NesT architectures using 
combinations of modality inputs to classify diagnosis and 7pt 
checklist features. The experiment results shown in Table 3 
consist of the average results following 10 experiments each 
with a different batch sampling random seed, but the same 
train, test and validation partitions used by Kawahara et al. 
[7]. The errors consist of 95% confidence intervals. For uni-
modal performance, a single backbone of NesT for feature 
extraction is used and demonstrates that the dermoscopic 
images are the most information-rich for learning, with an 
average accuracy across tasks of 76.07% ± 0.73%, which 
outperforms uni-modal clinical and meta data models by 
9.08% and 7.61% respectively.

1 3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Label Name | Abbreviation | Count |
| --- | --- | --- |
| Pigment Network (PN) |  |  |
| Absent | ABS | 400 |
| Typical | TYP | 381 |
| Atypical | ATP | 230 |
| Vascular Structures (VS) |  |  |
| Absent | ABS | 823 |
| Regular | REG | 117 |
| Irregular | IR | 71 |
| Blue Whitish Veil (BWV) |  |  |
| Absent | ABS | 816 |
| Present | PRS | 195 |
| Pigmentation (PIG) |  |  |
| Absent | ABS | 588 |
| Regular | ABS | 118 |
| Irregular | IR | 305 |
| Streaks (STR) |  |  |
| Absent | ABS | 653 |
| Regular | REG | 107 |
| Irregular | IR | 251 |
| Dots and Globules (DaG) |  |  |
| Absent | ABS | 229 |
| Regular | REG | 334 |
| Irregular | IR | 448 |
| Regression Structures (RS) |  |  |
| Absent | ABS | 758 |
| Present | PRS | 253 |

## PDF Page 008

```text
194 
Page 8 of 17

Pattern Analysis and Applications (2025) 28:194

In order to validate the benefit of multi-modal learning 
in this instance, experiments for variations of input modali­
ties with individual NesT feature extraction networks and 
late-stage fusion through concatenation were performed. 
The results further validate that the dermoscopic images 
contribute the most to higher model performance. The aver­
age result for models in which dermoscopic images along 
with meta data were used was 77.23%, compared to 71.47% 
for the combination of clinical images along with meta data. 
The highest average results from late-stage fusion are from 
the combination of dermoscopic and meta-data. While this 
two-modality combination achieves the best performance 
among simple concatenation approaches, the relatively 
small improvement over the dermoscopic-only model 
(1.16% absolute gain) and the overlap in confidence inter­
vals suggest that late-stage fusion alone does not fully lever­
age the complementary information present across all three 
modalities. These results indicate that more sophisticated 
fusion strategies, such as the hybrid approach employed in 
DermFormer, are necessary to effectively integrate clinical 
images with dermoscopic and metadata modalities.

Single Modality
x
76.03 ± 3.49
71.39 ± 5.72
87.59 ± 2.03
81.86 ± 1.17
71.73 ± 1.34
76.20 ± 2.90
63.63 ± 2.84
80.08 ± 0.97
76.07 ± 0.73
x
66.41 ± 3.27
60.17 ± 2.29
85.65 ± 1.94
79.41 ± 1.50
61.94 ± 4.32
68.61 ± 0.93
56.29 ± 0.54
74.77 ± 5.39
69.16 ± 0.95
x
72.49 ± 2.39
59.92 ± 0.97
84.98 ± 3.49
78.82 ± 1.34
60.17 ± 3.10
73.08 ± 2.10
61.27 ± 1.68
71.56 ± 0.27
70.28 ± 0.84
Multi-modal
x
x
73.25 ± 4.97
71.65 ± 1.68
88.86 ± 0.47
81.35 ± 1.34
71.06 ± 0.98
75.02 ± 2.95
66.16 ± 3.76
80.00 ± 3.72
75.92 ± 0.57
x
x
79.88 ±0.63
71.98 ± 2.39
89.03 ± 1.76
79.92 ± 4.97
71.24 ± 1.78
 77.47 ±2.03
67.26 ±1.63
81.02 ±1.22
77.23 ± 1.11
x
x
72.24 ± 0.71
64.64 ± 5.29
84.98 ± 0.27
81.10 ± 2.84
63.71 ± 2.29
71.14 ± 1.68
59.92 ± 4.20
74.01 ± 0.27
71.47 ± 0.72
x
x
x
76.29 ± 3.43
72.91 ± 0.81
88.78 ± 2.15
81.69 ± 0.71
70.89 ± 0.47
76.12 ± 1.42
64.14 ± 3.90
80.34 ± 3.52
76.39 ± 1.23
DermFormer
x
x
x
77.50 ± 0.58
73.38 ±1.09
90.05 ±1.05
82.57 ±0.69
71.32 ±1.30
76.49 ± 0.77
66.08 ± 1.63
80.36 ± 0.80
77.33 ± 0.40
Bold values indicate best performance for each metric

Method
Der
Cli
Meta
DIAG
PN
BWV
VS
PIG
STR
DaG
RS
AVG.

Table 3  Comparison of accuracy for varying modality inputs. (Der: Dermoscopic images, Cli: Clinical images, Meta: Tabular meta-data)

This hypothesis is validated when all three modalities are 
used to train the DermFormer architecture described in the 
previous section. DermFormer achieves the highest aver­
age accuracy of 77.33% ± 0.40% across all target classes 
while demonstrating substantially improved stability with 
an approximately 64% reduction in standard error compared 
to the best late-fusion baseline.The next set of experiments 
aim to compare DermFormer to previous SOTA implemen­
tations, and to show that the model’s performance with lab 
condition data is equivalent to existing benchmarks. In other 
words, the primary goal of improving robustness in real-
world conditions can be met without compromising per­
formance. The results presented in Table 4 consist of the 
highest performing model of each method.

As shown in Table 4, DermFormer achieves an average 
accuracy of 77.9% and F-score of 68.4%, representing a 
0.9% improvement in accuracy and 3.4% improvement in 
F-score compared to the best performing baseline, Coscat­
Net-w/-Uncertainty-FS [16], which achieved 77.0% accu­
racy and 65.0% F-score (see Table 4, AVG. column). While 
CoscatNet demonstrates strong performance on individual 
tasks, particularly achieving the highest diagnosis accuracy 
(77.6% in Table  4, DIAG column), DermFormer shows 
more consistent performance across all tasks and achieves 
superior results on critical clinical features such as Blue 
Whitish Veil (BWV) detection (92.4% vs 87.2% in Table 4, 
BWV column). When compared to TFormer [13], Derm­
Former shows substantial improvements of 4.4% in accu­
racy (77.9% vs 73.5% in Table 4, AVG. column) and 8.4% 
in F-score (68.4% vs 60.0% in Table 4, AVG. F-score), vali­
dating the effectiveness of our hybrid fusion approach over 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 008: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Pattern Analysis and Applications (2025) 28:194

Page 9 of 17 
194

Table 4  Performance metrics across tasks for DermFormer and SOTA models. Bold indicates best performance and italic indicates second best 
for each metric
Method
Metric
DIAG
PN
BWV
VS
PIG
STR
DaG
RS
AVG.
Inception-combine
ACC
0.742
0.709
0.871
0.797
0.661
0.742
0.600
0.772
0.737
[7]
PRE
0.696
0.693
0.787
0.544
0.577
0.663
0.595
0.716
0.659
SEN
0.604
0.680
0.834
0.493
0.555
0.639
0.692
0.737
0.654
SPE
0.910
0.851
0.834
0.783
0.798
0.830
0.798
0.737
0.818
F-score
0.647
0.686
0.809
0.517
0.566
0.651
0.639
0.726
0.655
HcCNN
ACC
0.699
0.706
0.871
0.848
0.686
0.716
0.656
0.808
0.749
[12]
PRE
0.628
0.623
0.919
0.500
0.651
0.524
0.696
0.816
0.670
SEN
0.584
0.409
0.922
0.200
0.557
0.351
0.802
0.952
0.597
SPE
0.881
0.924
0.653
0.984
0.863
0.900
0.716
0.415
0.792
F-score
0.605
0.494
0.920
0.286
0.600
0.420
0.745
0.879
0.623
TFormer
ACC
0.711
0.681
0.851
0.792
0.678
0.749
0.633
0.785
0.735
[13]
PRE
0.521
0.671
0.777
0.555
0.599
0.747
0.617
0.767
0.657
SEN
0.531
0.640
0.678
0.521
0.582
0.534
0.621
0.632
0.592
SPE
0.897
0.833
0.678
0.797
0.807
0.793
0.818
0.632
0.782
F-score
0.491
0.642
0.708
0.534
0.589
0.571
0.617
0.649
0.600
CoscatNet-w/-Uncertainty-FS
ACC
0.776
0.728
0.872
0.811
0.724
0.752
0.688
0.805
0.770
[16]
PRE
0.760
0.728
0.833
0.529
0.685
0.720
0.697
0.819
0.723
SEN
0.572
0.709
0.712
0.387
0.602
0.537
0.659
0.658
0.590
SPE
0.891
0.861
0.712
0.705
0.821
0.793
0.839
0.658
0.803
F-score
0.653
0.718
0.768
0.447
0.641
0.615
0.677
0.730
0.650
DermFormer (ours)
ACC
0.762
0.739
0.924
0.828
0.716
0.767
0.686
0.810
0.779
PRE
0.714
0.733
0.882
0.674
0.675
0.692
0.674
0.781
0.728
SEN
0.583
0.714
0.866
0.459
0.578
0.608
0.651
0.697
0.645
SPE
0.916
0.865
0.866
0.755
0.815
0.829
0.836
0.697
0.822
F-score
0.642
0.723
0.874
0.546
0.623
0.647
0.662
0.737
0.684

previous transformer-based methods. These results confirm 
that forming a joint-representation while keeping uni-modal 
representations intact as in DermFormer can outperform 
previous benchmark methods in this domain.

4.5  Multi-modal robustness

The primary objective of our work is to investigate and 
mitigate performance loss of SOTA multi-modal models 
when applied to real-world conditions. Previous works have 
shown that while multi-modal learning can yield compara­
tively greater lab condition performance to the uni-modal 
case, they are more susceptible to noisy or corrupt data. This 
poses a challenge for a critical domain such as CAD systems 
for skin cancer, as both performance and robustness are 
integral to building the trust required to implement them. In 
order to determine if the modules proposed for DermFormer 
can preserve performance in comparison to uni-modal, late-
stage concatenation and inter-layer fusion models, a series 
of robustness experiments are performed. These robustness 
experiments consist of two parts, simulating corrupted data 
and applying real-world distortions.

4.5.1  Noise corruption experiments

The first set of experiments is to simulate the effect of 
imperfect/corrupt data that can occur from real-world con­
ditions such as transmission errors, faulty image sensors or 
low-light levels. These experiments consist of replacing a 
percentage of pixels in the input images with random noise, 
where the percentage of random pixels replaced is a range 
from 0% −100% in steps of 5%, as shown in Fig. 2. An 
experiment is performed for each variation of noise for the 
input modalities, i.e. clinical data noise, dermoscopic data 
noise and combined clinical-dermoscopic data noise, to 
showcase robustness and modality-importance for Derm­
Former in comparison to other fusion strategies. The models 
in these experiments are DermFormer, Multi-modal NesT 
with late-stage concatenation, uni-modal NesT models 
for dermoscopic and clinical images, as well as TFormer 
[13]. Note that CoscatNet-w/-Uncertainty-FS [16] was not 
included in the robustness experiments as their implementa­
tion code was not available during the experimental phase 
of this work, though it has since been released. The robust­
ness evaluation thus focuses on comparing our approach 
against established fusion strategies and the most widely 
cited transformer-based method in this domain. The results 
presented in Figs. 3 to 7 outline the relative robustness of the 

1 3
```

### Detected grid for Table 4

| Method | Metric | DIAG | PN | BWV | VS | PIG | STR | DaG | RS | AVG. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Inception-combine | ACC | 0.742 | 0.709 | 0.871 | 0.797 | 0.661 | 0.742 | 0.600 | 0.772 | 0.737 |
| [7] | PRE | 0.696 | 0.693 | 0.787 | 0.544 | 0.577 | 0.663 | 0.595 | 0.716 | 0.659 |
|  | SEN | 0.604 | 0.680 | 0.834 | 0.493 | 0.555 | 0.639 | 0.692 | 0.737 | 0.654 |
|  | SPE | 0.910 | 0.851 | 0.834 | 0.783 | 0.798 | 0.830 | 0.798 | 0.737 | 0.818 |
|  | F-score | 0.647 | 0.686 | 0.809 | 0.517 | 0.566 | 0.651 | 0.639 | 0.726 | 0.655 |
| HcCNN | ACC | 0.699 | 0.706 | 0.871 | 0.848 | 0.686 | 0.716 | 0.656 | 0.808 | 0.749 |
| [12] | PRE | 0.628 | 0.623 | 0.919 | 0.500 | 0.651 | 0.524 | 0.696 | 0.816 | 0.670 |
|  | SEN | 0.584 | 0.409 | 0.922 | 0.200 | 0.557 | 0.351 | 0.802 | 0.952 | 0.597 |
|  | SPE | 0.881 | 0.924 | 0.653 | 0.984 | 0.863 | 0.900 | 0.716 | 0.415 | 0.792 |
|  | F-score | 0.605 | 0.494 | 0.920 | 0.286 | 0.600 | 0.420 | 0.745 | 0.879 | 0.623 |
| TFormer | ACC | 0.711 | 0.681 | 0.851 | 0.792 | 0.678 | 0.749 | 0.633 | 0.785 | 0.735 |
| [13] | PRE | 0.521 | 0.671 | 0.777 | 0.555 | 0.599 | 0.747 | 0.617 | 0.767 | 0.657 |
|  | SEN | 0.531 | 0.640 | 0.678 | 0.521 | 0.582 | 0.534 | 0.621 | 0.632 | 0.592 |
|  | SPE | 0.897 | 0.833 | 0.678 | 0.797 | 0.807 | 0.793 | 0.818 | 0.632 | 0.782 |
|  | F-score | 0.491 | 0.642 | 0.708 | 0.534 | 0.589 | 0.571 | 0.617 | 0.649 | 0.600 |
| CoscatNet-w/-Uncertainty-FS | ACC | 0.776 | 0.728 | 0.872 | 0.811 | 0.724 | 0.752 | 0.688 | 0.805 | 0.770 |
| [16] | PRE | 0.760 | 0.728 | 0.833 | 0.529 | 0.685 | 0.720 | 0.697 | 0.819 | 0.723 |
|  | SEN | 0.572 | 0.709 | 0.712 | 0.387 | 0.602 | 0.537 | 0.659 | 0.658 | 0.590 |
|  | SPE | 0.891 | 0.861 | 0.712 | 0.705 | 0.821 | 0.793 | 0.839 | 0.658 | 0.803 |
|  | F-score | 0.653 | 0.718 | 0.768 | 0.447 | 0.641 | 0.615 | 0.677 | 0.730 | 0.650 |
| DermFormer (ours) | ACC | 0.762 | 0.739 | 0.924 | 0.828 | 0.716 | 0.767 | 0.686 | 0.810 | 0.779 |
|  | PRE | 0.714 | 0.733 | 0.882 | 0.674 | 0.675 | 0.692 | 0.674 | 0.781 | 0.728 |
|  | SEN | 0.583 | 0.714 | 0.866 | 0.459 | 0.578 | 0.608 | 0.651 | 0.697 | 0.645 |
|  | SPE | 0.916 | 0.865 | 0.866 | 0.755 | 0.815 | 0.829 | 0.836 | 0.697 | 0.822 |
|  | F-score | 0.642 | 0.723 | 0.874 | 0.546 | 0.623 | 0.647 | 0.662 | 0.737 | 0.684 |

## PDF Page 010

```text
194 
Page 10 of 17

 

Fig. 2  Visualization of the effect 
of adding increasing severities 
of random noise to an example 
dermoscopic input image

Fig. 3  Accuracy vs percentage of 
dermoscopic image pixels replaced 
with random noise for various 
models

 

tested models, the importance of modalities in model learn­
ing, as well as revealing the importance of transparency in 
CAD models from the presented phenomena of erroneous 
performance linked to noise.

As shown in the derm7pt benchmarking experiments, the 
primary modality (that which has the most impact on model 
performance) is the dermoscopic images. This is further 
shown in Figs. 3 and 4, with a greater effect on performance 
being seen across all models when noise is applied to the 
dermoscopic images over the clinical images. When exam­
ining the effect on model performance with increasing noise 
in dermoscopic image data, Fig. 3 shows that DermFormer 
maintains the greatest level of performance across the noise 
severity levels and is therefore more robust to corruption 
of that data. The relative drops in accuracy between zero 
and maximum applied noise for DermFormer, NesT-MMC, 

1 3

Pattern Analysis and Applications (2025) 28:194

TFormer and NesT-Der were 15.51%, 16.64%, 17.18% and 
21.20% respectively, demonstrating clear advantages in this 
corruption scenario.

In comparison to the dermoscopic data, Fig. 4 reveals that 
across all models, except the uni-modal NesT for clinical 
data, the effect on performance for even extreme noising of 
clinical data is minimal. This would indicate that the models 
are not effectively extracting meaningful features from the 
clinical data. While DermFormer also follows this trend, it 
shows an improved ability to learn from clinical images as 
compared to the other models tested. This is also evident 
by looking at the accuracy heat-map of DermFormer versus 
Nest-MMC shown in Fig. 5. Finally, when applying increas­
ing noise to both input image modalities, the models show 
a comparably steep decline in performance, as expected, as 
```

## PDF Page 011

```text
Pattern Analysis and Applications (2025) 28:194

 

Fig. 4  Accuracy vs percentage of 
clinical image pixels replaced with 
random noise for various models

 

Page 11 of 17 
194

Fig. 5  Heat-map of accuracy vs percentage of dermoscopic and clinical image pixels replaced with random noise for DermFormer and NesT-MMC

all meaningful features are replaced by noise. This decline 
in performance can be seen in Fig. 6.

When examining the performance of models with 
increasing dermoscopic noise, an interesting phenomenon is 
observed in Fig. 3 showing that increasing the threshold noise 
level past 35% results in an increase of the performance of 
the NesT model with late stage concatenation (NesT-MMC), 
which reaches a relative maximum for a threshold value of 
approximately 55% before starting decreasing again. This 
is further shown from examining the loss of the models in 
Fig. 7. It is notably observed that, for both NesT-MMC and 
NesT-Der, besides gaining back in terms of performance as 

in the accuracy plot, the noise levels at which these models 
perform the worse is not the maximum amount of noise but 
the much lower value of 35%. This 35% noise level is the 
threshold amount before the models appear to improve in 
performance, but they additionally do not at any subsequent 
noise level perform as poorly or worse, even for complete 
random noise of 100%. This performance behavior appears 
to be linked to the dermoscopic images, this may be due 
to it being the primary modality for learning as behavior is 
not observed in the clinical image experiments. The cause 
of this behavior is unclear and requires further research 
in order to understand the susceptibility of uni-modal and 

1 3
```

## PDF Page 012

```text
194 
Page 12 of 17

 

Fig. 6  Accuracy vs percentage of 
dermoscopic and clinical image 
pixels replaced with random noise 
for various models

Fig. 7  Loss vs percentage of 
dermoscopic image pixels replaced 
with random noise for various 
models

 

multi-modal classifiers to erroneous interpretation of ran­
dom noise, as this could prevent implementing such models 
in high-impact real-world domains such as healthcare.

4.5.2  Distortion experiments

The second stage of the robustness experiments involved 
further simulating real-world data corruptions to validate 
that our implementation represents an improvement in both 
performance and generalization over uni-modal and other 
modality fusion strategies. These experiments followed 

1 3

Pattern Analysis and Applications (2025) 28:194

those of Hendrycks & Dietterich [17], in which a set of sim­
ulated corruptions, as shown in Fig. 8 are applied to the test 
data and the relative drop in performance is used to give a 
measure of robustness. These experiments involved apply­
ing the corruptions to variations of the modalities as in the 
previous experiments. Shown in Fig. 9 are the results for the 
primary modality, dermoscopic images. The average perfor­
mance across the corruptions for DermFormer, NesT-MMC, 
NesT-Der, Nest-Cli and TFormer was 74.18%, 73.86%, 
72.00%, 68.70% and 70.17% respectively.
```

## PDF Page 013

```text
Pattern Analysis and Applications (2025) 28:194

 

Fig. 8  Visualization of the effect 
of a variety of distortions to an 
example dermoscopic input image

 

Fig. 9  The effect of 17 data corrup­
tions applied to dermoscopic image 
data on model performances

While DermFormer achieves the highest average perfor­
mance across distortion types, the improvement over NesT-
MMC (0.32%) is modest, suggesting that both multi-modal 
approaches provide similar robustness benefits under these 
specific corruption scenarios. However, DermFormer demon­
strates more consistent performance across individual corrup­
tion types, with notably better resilience to certain distortions 
such as motion blur and compression artifacts that are particu­
larly relevant in clinical settings. The key advantage of Derm­
Former lies in its adaptive fusion mechanism, which provides 
more stable performance when multiple modalities are simul­
taneously corrupted, as demonstrated in the noise corruption 
experiments (Sect.  4.5.1) where DermFormer showed more 

Page 13 of 17 
194

substantial improvements. These results indicate that archi­
tectural robustness improvements become more pronounced 
under realistic multi-modal corruption scenarios rather than 
single-modality distortions. These results indicate that clinical 
images data is under-utilized in model training and to address 
this as well as increase general performance, it is necessary to 
collect and label a greater amount of data to promote future 
research in this domain. More results are provided in Appen­
dix A, such as 10, 11, and 12, these results include analysis 
of loss for clinical images and combined images noise experi­
ments as well as the accuracy results for distortions applied to 
clinical images.

1 3
```

## PDF Page 014

```text
194 
Page 14 of 17

5  Conclusion and future work

We have demonstrated in this work the importance of consid­
ering the performance of CAD systems to both lab (control 
environment) and real-world data conditions in order to ensure 
sufficient generalization for clinical-use. The results of robust­
ness experimentation with Gaussian noise and common visual 
distortions support the results of previous work, indicating that 
transformers are vulnerable to missing and corrupted modal­
ity data and additionally that fusing modality representations 
increases the effect of corruptions on model performance. The 
proposed robustness-aware model, DermFormer, demonstrated 
that with architecture modules the impact of real-world data 
can be reduced, such as preserving uni-modal feature separa­
tion and considering the prediction as an ensemble of classifi­
ers. This resulted in our implementation producing benchmark 
results in both the lab-quality data environment and real-world 
conditions in comparison to previous SOTA implementations 
on the derm7pt dataset.

The limitations of this work include data availability 
constraints that reduce learning capability and lead to more 
complex optimization requirements to prevent overfitting. 
Additionally, the robustness evaluation was limited to meth­
ods with available implementations during the experimen­
tal phase, which excluded some recent approaches such as 
CoscatNet-w/-Uncertainty-FS. While DermFormer demon­
strates clear advantages in noise corruption scenarios and 
clean data performance, the improvements under systematic 
distortions are more modest, indicating that robustness gains 
are most pronounced when the entropy-weighted ensemble 
mechanism can effectively distinguish between reliable and 
unreliable modality predictions. Another limitation involves 
the processing of clinical images, which often contain back­
ground artifacts, clothing, and environmental factors that 
may introduce confounding variables. Our approach relies 
on the transformer architecture’s attention mechanisms to 
focus on relevant lesion features, but explicit preprocessing 
techniques to remove background elements could poten­
tially improve clinical image utilization and reduce noise 
from irrelevant contextual information. This suggests that 
future work should focus on developing more sophisticated 
corruption-aware fusion strategies that can better leverage 
multi-modal redundancy under diverse distortion types, as 
well as investigating preprocessing techniques for clinical 
image background suppression and the effect of artifacts 
on performance as well as modality utilization. Future 

1 3

Pattern Analysis and Applications (2025) 28:194

comparative robustness studies would benefit from includ­
ing these methods as their implementations become avail­
able. Future work is planned to explore the demonstrated 
performance behavior of uni-modal and multi-modal mod­
els with the addition of Gaussian noise, to further investi­
gate the abnormal behaviour found in this study, as well as 
explainability methods to ensure non-counterfactual clas­
sification reasoning. The results of this work leaves prom­
ising avenues for future research in skin cancer detection, 
robustness and explainability. The focus of this research 
was primarily in demonstrating the increase of performance 
from utilizing all available modalities of data in classifica­
tion training, however it was necessary for DermFormer to 
be designed and optimized to overcome the limitation of 
small amounts of available data. Therefore future research 
into multi-modal skin lesion detection would greatly benefit 
from the collection and curation larger amounts of publicly 
available data with access to both diagnosis and clinical fea­
ture labels.

This work highlighted unusual behavior of models when 
increasing levels of random noise is applied to the input 
data to simulate data corruption, which could be further 
explored. The results showed that several models had an 
increase in performance after a threshold noise value, and 
counterintuitively did not show the poorest performance 
when input data was completely noised out. Therefore, fur­
ther research into understanding the cause and mitigating 
the effect of this behavior would benefit responsible CAD 
development. Finally, the phenomena of increasing model 
performance with degrading input features demonstrates 
that the black-box nature of models can lead to the misinter­
pretation of performance metrics to imply a given model is 
performing well, when in reality the prediction is based on 
counterfactual information (in this instance random noise). 
The demonstrated behavior motivates research into model 
explainability, with methods that can validate whether a 
model’s prediction is accurate as well as if it is informed 
from humanly interpretable input features.

Appendix A

Additional results

See Figs. 10, 11 and 12 below
```

## PDF Page 015

```text
Pattern Analysis and Applications (2025) 28:194

Page 15 of 17 
194

 

Fig. 10  Loss vs percentage of 
clinical image pixels replaced with 
random noise for various models

 

Fig. 11  Loss vs percentage of both 
dermoscopic and clinical image 
pixels replaced with random noise 
for various models

1 3
```

## PDF Page 016

```text
194 
Page 16 of 17

 

Fig. 12  The effect of 17 data cor­
ruptions applied to clinical image 
data on model performances

Acknowledgements  The authors acknowledge the GreenHPC Facility 
at Keele University supported by a Wolfson foundation funding for 
places grant.

Author contributions  M.J.C. was responsible for the conceptualiza­
tion and implementation of the proposed framework, conducting ex­
periments, and analyzing the results. M.O. provided technical insights, 
reviewed the methodology, and assisted in refining the manuscript. 
B.A. supervised and led the project, contributed to the conceptualiza­
tion of the methodology, guided the research. All authors contributed 
to manuscript writing, editing, and final revisions.

Data availability  The derm7pt dataset allows for research use and is 
licensed under the CC BY-NC-ND: Creative Commons Attribution-
NonCommercial-NoDerivatives 4.0 International. Dataset available at: ​
h​t​t​p​s​:​/​/​d​e​r​m​.​c​s​.​s​f​u​.​c​a​/​W​e​l​c​o​m​e​.​h​t​m​l.

Declarations

Conflict of interest  The authors declare no Conflict of interest.

Open Access  This article is licensed under a Creative Commons 
Attribution 4.0 International License, which permits use, sharing, 
adaptation, distribution and reproduction in any medium or format, 
as long as you give appropriate credit to the original author(s) and the 
source, provide a link to the Creative Commons licence, and indicate 
if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless 
indicated otherwise in a credit line to the material. If material is not 
included in the article’s Creative Commons licence and your intended 
use is not permitted by statutory regulation or exceeds the permitted 
use, you will need to obtain permission directly from the copyright 
holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​
r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/.

References

1.	
MelanomaUK: Melanoma Report. ​h​t​t​p​s​:​/​/​w​w​w​.​m​e​l​a​n​o​m​a​u​k​.​o​r​g​.​
u​k​/​2​0​2​0​-​m​e​l​a​n​o​m​a​-​s​k​i​n​-​c​a​n​c​e​r​-​r​e​p​o​r​t. [Online; Accessed 20 Jun 
2025] (2020)
2.	
Melarkode N, Srinivasan K, Qaisar SM, Plawiak P (2023) AI-
powered diagnosis of skin cancer: a contemporary review, open 

1 3

Pattern Analysis and Applications (2025) 28:194

challenges and future research directions. Cancers 15(4):1183. ​h​t​
t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​9​0​/​c​a​n​c​e​r​s​1​5​0​4​1​1​8​3
3.	
National Institute for Health and Care Excellence (NICE): sus­
pected cancer: recognition and referral. national institute for 
health and care excellence (NICE). [Online; Accessed 20 Jun 
2025] (2015). ​h​t​t​p​s​:​/​/​w​w​w​.​n​i​c​e​.​o​r​g​.​u​k​/​g​u​i​d​a​n​c​e​/​n​g​1​2
4.	
Steerling E, Siira E, Nilsen P, Svedberg P, Nygren J (2023) Imple­
menting AI in healthcare-the relevance of trust: a scoping review. 
Front health serv 3:1211150. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​8​9​/​f​r​h​s​.​2​0​2​3​.​1​
2​1​1​1​5​0
5.	
Wen D, Khan SM, Xu AJ, Ibrahim H, Smith L, Caballero J, 
Zepeda L, Blas Perez C, Denniston AK, Liu X et al (2022) Char­
acteristics of publicly available skin cancer image datasets: a sys­
tematic review. Lancet Digit Health 4(1):64–74. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​1​0​1​6​/​s​2​5​8​9​-​7​5​0​0​(​2​1​)​0​0​2​5​2​-​1
6.	
Ma M, Ren J, Zhao L, Testuggine D, Peng X (2022) Are multi­
modal transformers robust to missing modality? In: proceedings 
of the IEEE/CVF conference on computer vision and pattern rec­
ognition (CVPR), pp 18177–18186. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​C​V​P​
R​5​2​6​8​8​.​2​0​2​2​.​0​1​7​6​4
7.	
Kawahara J, Daneshvar S, Argenziano G, Hamarneh G (2018) 
Seven-point checklist and skin lesion classification using mul­
titask multimodal neural nets. IEEE J Biomed Health Inform 
23(2):538–546. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​J​B​H​I​.​2​0​1​8​.​2​8​2​4​3​2​7
8.	
Xu P, Zhu X, Clifton DA (2023) Multimodal learning with trans­
formers: a survey. IEEE Trans Pattern Anal Mach Intell. ​h​t​t​p​s​:​/​/​d​
o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​T​P​A​M​I​.​2​0​2​3​.​3​2​7​5​1​5​6
9.	
Baltrušaitis T, Ahuja C, Morency L-P (2018) Multimodal machine 
learning: a survey and taxonomy. IEEE Trans Pattern Anal Mach 
Intell 41(2):423–443. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​T​P​A​M​I​.​2​0​1​8​.​2​7​9​8​
6​0​7
10.	 Gessert N, Nielsen M, Shaikh M, Werner R, Schlaefer A (2020) 
Skin lesion classification using ensembles of multi-resolution 
efficientnets with meta data. MethodsX 7:100864. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​0​1​6​/​j​.​m​e​x​.​2​0​2​0​.​1​0​0​8​6​4
11.	 Tô TD, Lan DT, Nguyen TTH, Nguyen TTN, Nguyen H-P, 
Nguyen TZ, et al (2019) Ensembled skin cancer classification 
(ISIC 2019 Challenge Submission). PhD thesis, ISIC2019
12.	 Bi L, Feng DD, Fulham M, Kim J (2020) Multi-label classifica­
tion of multi-modality skin lesion via hyper-connected convolu­
tional neural network. Pattern Recognit 107:107502. ​h​t​t​p​s​:​/​/​d​o​i​.​o​
r​g​/​1​0​.​1​0​1​6​/​j​.​p​a​t​c​o​g​.​2​0​2​0​.​1​0​7​5​0​2
13.	 Zhang Y, Xie F, Chen J (2023) Tformer: a throughout fusion 
transformer for multi-modal skin lesion diagnosis. Comput Biol 
Med 157:106712. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​c​o​m​p​b​i​o​m​e​d​.​2​0​2​3​.​1​0​
6​7​1​2
```

## PDF Page 017

```text
Pattern Analysis and Applications (2025) 28:194

Page 17 of 17 
194

14.	 Shu C, Yu L, Tian S, Shi X (2024) MSMA: a multi-stage and 
multi-attention algorithm for the classification of multimodal skin 
lesions. Biomed Signal Process Control 93:106180. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​0​1​6​/​j​.​b​s​p​c​.​2​0​2​4​.​1​0​6​1​8​0
15.	 Jiao T, Guo C, Feng X, Chen Y, Song J (2024) A comprehensive 
survey on deep learning multi-modal fusion: methods, technolo­
gies and applications. Comput Mater Contin. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​
2​6​0​4​/​c​m​c​.​2​0​2​4​.​0​5​3​2​0​4
16.	 Zuo L, Wang Z, Wang Y (2025) A multi-stage multi-modal learn­
ing algorithm with adaptive multimodal fusion for improving 
multi-label skin lesion classification. Artif Intell Med 161:103091. ​
h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​a​r​t​m​e​d​.​2​0​2​5​.​1​0​3​0​9​1
17.	 Hendrycks D, Dietterich T (2019) Benchmarking neural network 
robustness to common corruptions and perturbations. arXiv pre­
print arXiv:1903.12261​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​4​8​5​5​0​/​a​r​X​i​v​.​1​9​0​3​.​1​2​2​
6​1
18.	 Hendrycks D, Mu N, Cubuk ED, Zoph B, Gilmer J, Lakshmina­
rayanan B (2020) AugMix: a simple data processing method to 
improve robustness and uncertainty. Proceedings of the interna­
tional conference on learning representations (ICLR)
19.	 Kireev K, Andriushchenko M, Flammarion N (2022) On the 
effectiveness of adversarial training against common corruptions. 
In: uncertainty in artificial intelligence, 1012–1021. PMLR
20.	 Walter FM, Prevost AT, Vasconcelos J, Hall PN, Burrows NP, 
Morris HC, Kinmonth AL, Emery JD (2013) Using the 7-point 
checklist as a diagnostic aid for pigmented skin lesions in 

general practice: a diagnostic validation study. Br J Gen Pract 
63(610):345–353. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​9​9​/​b​j​g​p​1​3​x​6​6​7​2​1​3
21.	 Dosovitskiy A, Beyer L, Kolesnikov A, Weissenborn D, Zhai X, 
Unterthiner T, Dehghani M, Minderer M, Heigold G, Gelly S, et 
al (2020) An image is worth 16x16 words: transformers for image 
recognition at scale. arXiv preprint arXiv:2010.11929​h​t​t​p​s​:​/​/​d​o​i​.​
o​r​g​/​1​0​.​4​8​5​5​0​/​a​r​X​i​v​.​2​0​1​0​.​1​1​9​2​9
22.	 Liu Z, Lin Y, Cao Y, Hu H, Wei Y, Zhang Z, Lin S, Guo B (2021) 
Swin transformer: hierarchical vision transformer using shifted 
windows. In: proceedings of the IEEE/CVF international confer­
ence on computer vision, 10012–10022. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​I​
C​C​V​4​8​9​2​2​.​2​0​2​1​.​0​0​9​8​6
23.	 Zhang Z, Zhang H, Zhao L, Chen T, Arik SÖ, Pfister T (2022) 
Nested hierarchical transformer: towards accurate, data-efficient 
and interpretable visual understanding. In: proceedings of the 
AAAI conference on artificial intelligence, 36: 3417–3425. ​h​t​t​p​s​:​
/​/​d​o​i​.​o​r​g​/​1​0​.​1​6​0​9​/​a​a​a​i​.​v​3​6​i​3​.​2​0​2​5​2
24.	 Huang X, Khetan A, Cvitkovic M, Karnin Z (2020) Tabtrans­
former: tabular data modeling using contextual embeddings. 
arXiv preprint arXiv:2012.06678. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​4​8​5​5​0​/​a​r​X​i​v​
.​2​0​1​2​.​0​6​6​7​8

Publisher's Note  Springer Nature remains neutral with regard to juris­
dictional claims in published maps and institutional affiliations.

1 3
```
