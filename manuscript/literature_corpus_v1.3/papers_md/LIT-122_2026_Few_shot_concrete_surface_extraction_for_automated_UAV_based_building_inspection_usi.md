---
paper_id: "LIT-122"
original_filename: "2026 Few-shot concrete surface extraction for automated UAV-based building inspection using vision foundation models.pdf"
original_relative_path: "papers/2026 Few-shot concrete surface extraction for automated UAV-based building inspection using vision foundation models.pdf"
original_pdf_sha256: "b446c6bd1a956036d54e25fde9fd52707eef875c204fce4ee794ca94d1a2c73a"
title: "Few-shot concrete surface extraction for automated UAV-based building inspection using vision foundation models"
authors: "Seungbo Shim"
year: 2026
journal_or_conference: "Automation in Construction"
doi: "10.1016/j.autcon.2026.107162"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Automation in Construction 191 (2026) 107162 

Contents lists available at ScienceDirect

Automation in Construction

journal homepage: www.elsevier.com/locate/autcon
 

 

Few-shot concrete surface extraction for automated UAV-based building 
inspection using vision foundation models$

Seungbo Shim a
,∗, Yeongjin Kim b
, Hyeongmo Park c

a Department of Geotechnical Engineering Research, Korea Institute of Civil Engineering and Building Technology (KICT), Goyang 10223, Republic of Korea
b Department of Mechanical Engineering, Incheon National University, Incheon 22012, Republic of Korea
c R&D Center, LASTMILE Co., Ltd., Incheon 21998, Republic of Korea

A R T I C L E  I N F O

 
A B S T R A C T

Although unmanned aerial vehicle (UAV)-based building inspection requires automated extraction of concrete 
regions for end-to-end structural damage detection, existing automated inspection workflows lack this prepro-
cessing step. This paper presents a few-shot learning pipeline that reformulates pixel-wise segmentation as a 
mask-level binary classification task, enabling site-adaptive concrete-region extraction with minimal annotation 
and no site-specific retraining. The pipeline pairs a frozen segmentation foundation model for mask generation 
with a frozen self-supervised vision transformer for mask-pooled features, training only a lightweight residual 
multilayer perceptron classifier. On two UAV datasets, it matches or exceeds supervised baselines trained 
under the same annotation budget, reaching 86.3% mean intersection over union on a complex multi-material 
dataset with ten labeled images. In real UAV crack inspection, restricting detection to the extracted concrete 
regions removes false alarms on non-concrete structures, increasing the crack F1 score from 3.5% to 27.9% 
and demonstrating direct field benefit for automated inspection.

Keywords:
Concrete-surface extraction
Few-shot learning
Vision foundation models
UAV inspection
SAM

1. Introduction

Concrete is the most utilized structural material in modern building 
envelopes and, over time, develops surface defects such as cracks, 
delamination, and spalling owing to aging, environmental loading, and 
repeated mechanical stress [1]. These defects compromise structural 
safety and increase maintenance costs, making regular and systematic 
exterior wall inspections critical. However, conventional manual vi-
sual inspection has limitations, including safety risks from working at 
height, high labor and time demands, and variability owing to inspector 
subjectivity [2]. Consequently, UAV-based high-resolution imagery has 
gained considerable attention as a safer and more efficient alterna-
tive [3,4], enabling rapid capture of extensive building exterior walls. 
Despite these advantages, post-capture image analysis still relies largely 
on manual interpretation, leaving the automation and scalability of 
UAV-based inspections unresolved technical challenges.

Deep learning-based crack detection has advanced over the past 
decade, with pixel-level segmentation models based on diverse con-
volutional architectures achieving high performance on concrete sur-
faces [5]. However, the majority of studies assume homogeneous imag-
ing conditions, wherein the camera captures concrete surfaces in close 

proximity with minimal background interference. Hence, numerous 
approaches have been developed for images with uniform, single-
material backgrounds such as concrete, asphalt, or metal, limiting their 
applicability in complex exterior wall environments [6]. Such assump-
tions rarely hold true in real-world building inspection scenarios. When 
UAV imagery captures the exterior walls of high-rise buildings or large 
structures, heterogeneous materials and structural elements (windows, 
balconies, pipes, louvers, and cladding) coexist with the concrete panels 
within a single image frame. Applying crack detection models directly 
in such settings results in confusion between non-concrete textures or 
edges and crack patterns, thereby increasing false-positives and de-
grading detection reliability [7]. Furthermore, in environments where 
concrete regions are intermixed with heterogeneous background ele-
ments such as windows, balconies, and pipes, training crack detection 
models requires separate extraction of negative samples corresponding 
to non-concrete background objects and their incorporation into the 
training data, imposing additional annotation and training costs at the 
expense of crack labeling itself.

To address these limitations, existing approaches rely on large-
scale site-specific training datasets that capture complex background 

$ This work was supported by the Korea Agency for Infrastructure Technology Advancement grant funded by the Ministry of Land, Infrastructure and Transport 
(Grant RS-2025-02315537).

∗Corresponding author.

E-mail address: seungboshim@kict.re.kr (S. Shim).

https://doi.org/10.1016/j.autcon.2026.107162
Received 22 March 2026; Received in revised form 17 July 2026; Accepted 20 July 2026

Available online 28 July 2026 
0926-5805/© 2026 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
S. Shim et al.

compositions. However, pixel-level annotation of concrete regions in 
exterior wall inspection imagery is highly specialized and differs from 
simple image classification: annotators must determine the material 
at each pixel and accurately delineate boundaries. This process often 
requires several to tens of minutes per image, making the construction 
of datasets with hundreds of images labor- and time- intensive [8]. As 
background composition varies across inspection sites, data construc-
tion must be repeated for each new deployment, creating structural 
scalability limitation [9]. As the number of inspection targets increases, 
data construction costs increase linearly, constraining the scalability of 
large-scale building maintenance programs. Domain shift across sites 
presents an additional barrier to practical deployment. For similar con-
crete structure types, variations in surface finish, color, deterioration, 
and contamination patterns, coupled with inconsistent UAV imaging 
conditions, such as flight altitude, lighting angle, and camera param-
eters, introduce considerable visual variability. Consequently, models 
trained on site-specific data often experience considerable performance 
degradation when applied to new environments with different visual 
characteristics [10], necessitating separate data collection and retrain-
ing for each deployment [11]. Overall, the high per-image cost of 
pixel-level annotation, cumulative burden of site-specific dataset con-
struction, and need for repeated retraining owing to a domain shift 
collectively make it impractical to establish a universally applicable 
crack detection workflow. This limitation arises from the absence of 
an automated preprocessing step capable of separating concrete from 
non-concrete regions across diverse exterior wall scenes.

These two barriers, excessive labeling cost and cross-domain gener-
alization failure, can be mitigated using distinct technical approaches. 
The labeling burden can be addressed using few-shot learning, which 
constructs decision boundaries for new classes or domains from lim-
ited labeled examples, enabling rapid adaptation to new environments 
without site-specific large-scale datasets [12]. The domain gap problem 
can be addressed using vision foundation models (VFMs), which learn 
generalizable visual representations through large-scale unsupervised 
pre-training. DINOv2, a self-supervised vision transformer, extracts 
rich semantic features that remain robust across diverse domains, en-
abling effective representation at novel inspection sites without addi-
tional fine-tuning [13]. Segment Anything Model (SAM) likewise offers 
universal segmentation capability for arbitrary objects, providing a 
suitable foundation for extracting material boundary candidates from 
complex exterior wall imagery as a preprocessing step [14]. While 
the pairing of few-shot learning with VFMs such as SAM and DI-
NOv2 has proven effective for label-efficient segmentation in other 
domains, the application of this approach to the often overlooked task 
of concrete-region extraction in UAV-based building inspection remains 
unexplored. Thus, this is a promising research direction for the future 
refinement of practical inspection workflows.

A few-shot, VFM-based concrete region extraction method is pro-
posed to address the aforementioned challenges. This approach re-
formulates concrete region separation from conventional pixel-level 
dense prediction into a mask-level binary classification task. By treating 
candidate masks generated by a universal segmentation model as basic 
units and classifying each for concreteness, the learnable component 
is reduced to a lightweight classifier, thereby eliminating the need 
for complex encoder–decoder architectures and large labeled datasets 
required by fully supervised methods. The contributions of this paper 
are as follows. (1) Concrete region extraction, previously overlooked as 
an unautomated bottleneck in UAV-based crack-detection workflows, is 
explicitly defined as an independent prior task and formulated as a few-
shot mask classification problem, establishing a missing prerequisite 
for end-to-end automated building inspection pipelines. (2) although 
the SAM-and-DINOv2 mask-classification architecture is not presented 
as a contribution of this paper, a fully frozen instantiation of this 
pattern is configured and validated for the present task, in which 
DINOv2 patch tokens are selectively pooled within SAM-generated 

Automation in Construction 191 (2026) 107162 

mask boundaries and classified by a trainable 𝑁-block residual multi-
layer perceptron (MLP); therefore, both foundation models remain 
frozen, and only the lightweight classifier is trained. This configuration 
enables site-adaptive deployment across diverse inspection sites using 
minimal labeled data, matching or exceeding baselines trained under 
the same limited annotation budget on two UAV datasets. Further-
more, the employed configuration reveals that the optimal classifier 
depth is governed by the surface heterogeneity, a shallow classifier 
being sufficient for homogeneous scenes, whereas a deeper classifier 
is required for heterogeneous multi-material scenes;(3) a SAM-based 
semi-automated annotation tool enables annotation in approximately 
2 min per image, allowing field engineers to construct labeled support 
sets immediately on-site and enabling rapid integration of the pipeline 
as a scalable preprocessing module within fully automated UAV-based 
structural inspection workflows. (4) The practical value of the extracted 
concrete regions is demonstrated via a downstream crack-detection 
task. Specifically, restriction of a fine-tuned crack detector to the 
extracted regions suppresses false positives on non-concrete structures 
and improves the crack-detection accuracy; hence, concrete surface 
extraction is confirmed to be a beneficial preprocessing step within 
end-to-end UAV-based inspection workflows.

2. Literature review

This section reviews prior work in three areas relevant to the pro-
posed method. Section 2.1 surveys UAV-based inspection systems for 
concrete structures, Section 2.2 examines label-efficient segmentation 
approaches that reduce annotation cost, and Section 2.3 discusses the 
adaptation of vision foundation models to segmentation. The review 
then identifies the gap that motivates this paper: the absence of an auto-
mated concrete-region extraction step as a prerequisite for downstream 
damage detection.

2.1. UAV-based inspection for concrete structures

Studies integrating imaging and deep learning to detect surface 
damage in concrete structures have garnered considerable attention. Ali 
et al. [15] proposed a deep convolutional neural network for surface 
crack detection, achieving high performance across numerous public 
datasets. Shamsabadi et al. [16] introduced a vision transformer-based 
method applicable to asphalt and concrete surfaces, demonstrating 
robust generalization. Yang et al. [17] developed a multi-scale triple-
attention network for pixel-wise crack segmentation, outperforming 
mainstream models on three public datasets. These algorithms have 
been widely deployed on unmanned robotic platforms (UAVs and un-
manned ground vehicles (UGVs)) for structural inspection. Chen et al. 
[18] proposed a two-stage workflow for automatically geo-registering 
UAV imagery to a two-dimensional geographic information system 
spatial model, enabling automated documentation of exterior wall 
anomalies (cracks and corrosion). Xiang et al. [19] addressed mo-
tion blur and low-resolution challenges in UAV crack imagery by 
combining deep learning-based super-resolution reconstruction with 
semantic segmentation, achieving a 17% IoU improvement over bicubic 
interpolation at 4× upscaling. Tan et al. [20] proposed a method 
for automatically modeling defects detected using deep learning-based 
instance segmentation of high-rise building exterior walls as building 
information modeling (BIM) objects via coordinate transformation, 
demonstrating its applicability for maintenance decisions on real build-
ings. Shim et al. [21] developed an autonomous inspection robot for 
AI-based tunnel concrete damage assessment, integrating sensors, a 
manipulator, and a UGV. They quantified damage size using stereo 
vision and 3D reconstruction with a mean relative error of 0.39%. 
Jiang et al. [22] introduced a two-stage bridge coating inspection 
method using a collision-tolerant UAV system equipped with ultra-
wideband positioning and non-destructive testing sensors, achieving 
real-time defect detection within 5% error. Zhang et al. [23] proposed 

2 
```

## PDF Page 003

```text
S. Shim et al.

a three-step automated UAV image-to-BIM registration framework us-
ing virtual camera configuration and an improved generalized Hough 
transform, achieving a mean registration error of 21 mm. Feng et al. 
[24] introduced a bridge inspection method that acquires textured 
point clouds through multi-sensor fusion simultaneous localization and 
mapping and enhances crack width precision using deep learning-based 
super-resolution. He et al. [25] developed a UAV-based road crack de-
tection algorithm combining multi-scale asymmetric dual-path feature 
extraction, irregular unified feature fusion, and an enhanced sample 
assignment strategy, achieving superior detection accuracy and infer-
ence speed on a self-constructed dataset. These studies demonstrate 
that deep learning-based crack detection has advanced to practical 
deployment on unmanned robotic platforms.

2.2. Label-efficient segmentation

To address the high labeling costs in structural inspection, nu-
merous label-efficient segmentation methods have been developed, 
including semi-supervised learning, which is relevant for tasks such 
as concrete surface detection that require domain-specific annotation. 
Wang and Su [26] proposed a student-teacher EfficientUNet-based 
semi-supervised crack segmentation network, achieving near fully su-
pervised performance with only 60% labeled conditions. Gao et al. 
[27] introduced balanced batch sampling and semi-supervised learning 
for structural damage classification under low-data, class-imbalanced 
conditions. Zheng et al. [28] developed a multistage semi-supervised 
active learning framework for crack identification, segmentation, and 
measurement in bridges. Shim et al. [29] proposed road damage 
detection using super-resolution and semi-supervised learning with 
a generative adversarial network. Xiang et al. [30] proposed Semi-
Crack, a semi-supervised crack segmentation framework combining a 
CNN-transformer parallel encoder with contrastive learning and cross 
pseudo-supervision, achieving accuracy similar to fully supervised algo-
rithms using only 20% labeled data. Shamsabadi et al. [31] proposed a 
three-stage semi-supervised crack segmentation framework integrating 
consistency regularization and certainty-based pseudo-labeling, thereby 
maintaining mean intersection over union gaps within 2.6% and 4.7% 
compared to full supervision on concrete and asphalt datasets with only 
2% labeled data. Chun and Kikuta [32] proposed a self-training-based 
unsupervised domain adaptation framework that combines Bayesian 
neural network uncertainty estimation and crack spatial priors, achiev-
ing high-precision segmentation using only 100 target frames and 
demonstrating up to 0.1501 F1-score improvement when integrating 
stable diffusion few-shot generated images. Forest et al. [8] proposed a 
weakly supervised method to obtain crack segmentation masks from ex-
plainable AI explanations of a classifier without pixel-level annotation. 
Shim et al. [33] introduced a semi-supervised adversarial segmentation 
method that combines multi-scale segmentation with discriminator 
networks for underground concrete crack detection, achieving 88.94% 
mean intersection over union, and 88.79% F1 score using 1200 labeled 
and 3000 unlabeled images. These studies demonstrate that label-
efficient learning strategies, spanning semi-supervised and weakly su-
pervised approaches, substantially reduce annotation costs in structural 
inspection.

2.3. Foundation models for segmentation

Although the aforementioned label-efficient segmentation studies 
improved domain-specific learning structures, VFMs pretrained on 
large-scale data have been applied to construction structure segmen-
tation, leveraging their general-purpose representation capabilities. Ge 
et al. [34] proposed CrackSAM, which fine-tunes SAM using adapters 
and Low-Rank Adaptation (LoRA) for crack segmentation, constructing 
a dataset of 810 road and exterior wall crack images. The method 
demonstrated zero-shot generalization that considerably outperforms 
state-of-the-art models under challenging conditions, including low 

Automation in Construction 191 (2026) 107162 

light, shadows, and construction joints. Li et al. [35] introduced a semi-
supervised road damage instance segmentation method that combines 
the interactive segmentation of SAM for efficient annotation with 
DCNv3 and a lightweight segmentation head, achieving full supe-
rvision-level crack dimension measurement performance with fewer 
labels via deep transfer learning. Ye et al. [36] constructed the MCra-
ck1300 masonry inspection dataset and proposed two automated meth-
ods that fine-tune the SAM encoder using LoRA, achieving approxi-
mately 3% and 6% improvements over state-of-the-art models across all 
classes and in crack segmentation, while measuring crack dimensions 
within 10% error using Hough and Euclidean distance transforms. 
Yong et al. [37] systematically analyzed prompt engineering strategies 
for applying the CLIP zero-shot and few-shot capabilities to build-
ing defect detection, demonstrating that combining domain-specific 
definitions, complete sentences, and multimodal information achieves 
optimal performance, thereby surpassing existing supervised models. 
Liang et al. [38] proposed an algorithm combining CLIP-based few-
shot learning with ImageNet similarity caching to identify temporary 
construction site objects from limited samples, thereby improving 
baseline classification accuracy from 23.17% to 73.09% at 16-shot 
on the SODA dataset. Sirimewan et al. [39] proposed WasteXtract, a 
construction and demolition waste classification model combining a 
ViT-based encoder with class-specific mask decoders and lightweight 
adapters, demonstrating potential for reducing annotation costs with 
over 10% improvement in weighted intersection over union in skip bin 
and conveyor belt environments. These studies demonstrate that vision 
foundation models, including SAM, CLIP, and vision transformers, are 
increasingly adapted to construction-domain segmentation tasks via 
parameter-efficient fine-tuning and few-shot strategies, thereby achiev-
ing competitive or superior performance while reducing annotation 
requirements.

Beyond the construction domain, VFMs have similarly been applied 
to segmentation under minimal supervision in other fields. A recurring 
configuration in this context pairs SAM-generated masks with self-
supervised DINO/DINOv2 features for label-free, open-vocabulary, or 
few-shot segmentation and mask classification. In particular, Huang 
et al. [40] proposed DASeg, a domain-adaptive segmentation work-
flow that unifies three VFMs. In this workflow, a fine-tuned DINOv2 
model supplies attention-based point prompts, a fine-tuned Grounding 
DINO (an open-set object detector) supplies open-set box prompts, 
and a frozen SAM generates the final masks. DASeg was applied to 
post-earthquake damage detection without pixel-level annotation. Ad-
ditionally, Osco et al. [41] assessed the application of the SAM to 
remote-sensing image analysis across bounding-box, point, and text 
prompts. In that study, an automated technique was introduced that 
combined a text-prompt-derived general example with one-shot train-
ing, thereby spanning zero- to one-shot settings on aerial and or-
bital imagery while reducing the required manual annotation. Further, 
Zhao et al. [42] adapted DINOv2 and SAM 2 for retrieval-augmented 
few-shot medical-image segmentation. They used DINOv2 features to 
retrieve similar samples from limited annotated data as memories, 
which conditioned the SAM 2 memory-attention mechanism to seg-
ment the target; hence, they achieved cross-modality generalization 
without retraining or fine-tuning. The above studies, which are rel-
evant to diverse domains, share a common strategy of leveraging 
frozen or lightly adapted foundation models to achieve segmentation 
under scarce annotation. Therefore, the combination of foundation-
model mask proposals and features is well established in the context of 
label-efficient segmentation for disaster mapping, remote sensing, and 
medical imaging.

However, despite the abovementioned advances in UAV-based in-
spection, label-efficient segmentation, and foundation-model adapta-
tion, a critical gap remains. That is, existing crack-detection methods 
assume homogeneous imagery and cannot be directly applied to com-
plex, multi-material exterior wall scenes without prior concrete-region 
extraction. Although label-efficient approaches reduce the annotation 

3 
```

## PDF Page 004

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 1. Overall data flow of the proposed pipeline.

Fig. 2. Stage-wise architecture of the proposed method.

burden, they rely on pixel-level predictions that require site-specific 
retraining. Moreover, although previous foundation-model studies, in-
cluding those that paired SAM with DINO/DINOv2 features in other 
domains, have indicated strong transfer capabilities, the researchers 
segmented the target objects of interest themselves and focused on tasks 
such as crack segmentation. Thus, they did not explore the upstream 
task of isolating concrete regions from heterogeneous backgrounds 
as a prerequisite for a separate downstream analysis. To the best of 
the authors’ knowledge, no existing study explicitly treats concrete-
surface extraction as an independent, prerequisite task for UAV-based 
building inspection workflows, nor does any study address minimal 
annotation, cross-site adaptability, and complex material composition 
within a single framework. This gap motivates the approach proposed 
in the present paper.

3. VFM-based few-shot segmentation framework

This section details the proposed framework. Section 3.1 gives 
an overview of the pipeline and its data flow, and Section 3.2 de-
scribes the building exterior wall dataset. Sections 3.3–3.5 then present 
the three processing stages in turn, and Section 3.6 summarizes the 
implementation details.

3.1. Pipeline overview

Fig. 1 presents the overall data flow of the proposed method, from 
both the training and inference perspectives. The key point is that 
SAM and DINOv2 are both used in a frozen state for feature extraction 

only, with the sole trainable component being the residual MLP. At 
inference time, a query image passes through the two frozen foundation 
models for conversion into per-candidate features. The residual MLP 
classifies these features to output the concrete mask. During few-shot 
training, 𝑆 support images pass through the same frozen SAM and 
DINOv2 to produce per-candidate features, with their ground-truth 
masks assigning a concrete or non-concrete label to each candidate. 
Again, only the residual MLP is trained, while the SAM and DINOv2 
remain frozen. Therefore, the support set and query image share the 
same frozen feature-extraction path, and the training burden is confined 
to the lightweight classifier. This design allows the proposed method to 
exploit large-scale foundation models without fine-tuning them, while 
the lightweight classifier remains trainable from a few support images 
only.

Building on this data flow, the proposed pipeline decomposes con-
crete surface extraction, conventionally a dense pixel-wise predic-
tion, into a three-stage, mask-level process, as illustrated in Fig. 2. 
In Stage 1, SAM generates semantically coherent candidate masks 
{1, 2, … , 𝑀} in automatic mask generation mode. In Stage 2, 
a frozen DINOv2 ViT-G/14 encoder extracts a 1536-dimensional mask-
pooled feature vector for each candidate mask via spatial average pool-
ing over patch tokens within the mask, followed by 𝐿2-normalization. 
In Stage 3, these feature vectors are input into an 𝑁-block residual 
MLP classifier that outputs softmax probabilities for concrete and non-
concrete classes. Masks classified as concrete are merged to produce the 
final concrete segmentation result as output. By performing mask-level 
classification and composition rather than pixel-level prediction, this 
method reduces the learnable component to a lightweight classifier and 

4 
```

[EXTRACTION_LIMITATION: physical PDF page 004: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 005

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 3. Data collection and annotation.

Fig. 4. Representative example images: (a) Dataset A and (b) Dataset B.

requires only a few labeled support images, instead of the large pixel-
level annotated datasets needed to train conventional fully supervised 
segmentation models.

3.2. Building exterior wall dataset

Field data were collected using a DJI drone equipped with a
4032 × 3024-pixel onboard camera, operated manually at approxi-
mately 6–7 s intervals to ensure uniform coverage of the full building 
exterior wall as shown in Fig. 3(a). Data were acquired at two sites with 
distinct visual characteristics, referred to as Dataset A and Dataset B. 
Dataset A comprises an office building with uniform material distribu-
tion and monotonic color composition, including windows and white 
cast-in-place concrete walls. Dataset B includes numerous apartment 
buildings in a residential complex, wherein diverse structural ele-
ments such as balconies, windows, metal pipes, air conditioning units, 
and exhaust vents coexist, while exterior wall painting patterns vary, 
creating a more challenging environment for material identification. 
Dataset A contains 195 images and Dataset B contains 461 images. 
Representative images from both datasets are shown in Fig. 4; the visual 
contrast between the homogeneous walls of Dataset A and the multi-
material scenes of Dataset B is apparent. Each dataset is annotated 
for binary-concrete versus non-concrete segmentation. Note that the 
non-concrete class aggregates every non-concrete element, such as 
windows, balconies, metal fixtures, and the background.

The visual complexity of the two datasets is quantified using two 
image-level indicators: the Shannon entropy of the grayscale intensity 
histogram and the gray-level co-occurrence matrix (GLCM) entropy 
averaged over four orientations. As shown in Fig. 5, for both indicators, 
Dataset B exhibits markedly higher and more dispersed values than 
Dataset A. For Dataset B, the mean Shannon entropy is 6.69 ± 0.76 bit 
compared to the 5.96 ± 0.32 bit exhibited by Dataset A, and its mean 
GLCM entropy is 5.05±0.96 compared to 4.09±0.46. The higher intensity 
and texture entropy of Dataset B reflect the co-occurrence of diverse 
materials and structural elements, such as balconies, windows, metal 
pipes, and painted surfaces of varying color, within a single frame. This 
outcome indicates greater intensity and texture diversity within each 

image. In contrast, the uniform cast-in-place concrete walls imaged to 
compile Dataset A yield lower and more concentrated values. Together, 
these indicators provide objective evidence that Dataset B is materially 
more heterogeneous, and therefore, more challenging in the context 
of the present paper, than the homogeneous imagery on which prior 
crack-detection studies typically relied.

To obtain accurate ground-truth annotations, a dedicated semi-
automated annotation tool was developed as a standalone desktop ap-
plication as shown in Fig. 3(b). Generating pixel-level ground-truth an-
notations for high-resolution UAV imagery of complex, multi-material 
exterior walls is challenging: annotators must trace precise boundaries 
between visually similar materials, such as concrete panels, cement-
finished balcony railings, and gray metal cladding, at resolutions ex-
ceeding 4000 × 3000 pixels. Conventional polygon-based tools render 
this process prohibitively time-consuming and prone to inter-annotator 
inconsistencies. To address these challenges, the tool integrates the 
SAM ViT-H model within a fully interactive PyQt5-based graphical user 
interface (GUI). A key engineering challenge comprised ensuring that 
SAM inference, which uses a heavyweight vision transformer back-
bone, does not block the interface. This was resolved by implement-
ing a background inference thread with mutex-protected task queuing 
and wait-condition signaling, enabling real-time mask previews that 
respond immediately to each point placement without freezing the 
interface. The operator interacts entirely through point prompts: left-
click for foreground inclusion and right-click for background exclusion. 
SAM then generates numerous annotation candidates and automati-
cally selects the highest-confidence output. The resulting annotation 
is rendered as a semi-transparent overlay on the image canvas, with 
green for the active inclusion region, red for the active exclusion 
region, and orange for confirmed regions, allowing immediate visual 
verification. Confirmed masks are accumulated regionally via a multi-
stage undo system (point-level, region-level, and full reset), while the 
final composite binary mask is exported as both a PNG file and COCO-
format JSON annotation with run-length encoding. Further, the tool 
provides image list navigation with completion tracking and a real-time 
progress indicator, enabling efficient large-scale dataset management. 
Using this interface, an untrained annotator can label a single high-
resolution UAV image in approximately 2 min, a more than tenfold 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 5. Material-heterogeneity comparison between Dataset A and Dataset B: (a) Shannon entropy and (b) GLCM entropy.
Note: The triangle marks the mean and the line the median.

reduction compared to conventional polygon-based annotation, making 
it practical to construct support sets for the proposed few-shot pipeline 
immediately in the field.

3.3. SAM-based auto mask generation

The first stage of the proposed pipeline uses SAM to decompose 
a query image into a set of semantically coherent regions [14]. SAM 
is a prompt-based segmentation foundation model pretrained on over 
one billion masks, exhibiting strong zero-shot generalization across 
diverse visual domains. In this paper, the SAM ViT-H checkpoint is 
employed. While the semi-automated annotation tool uses SAM’s in-
teractive point-prompt mode to generate ground-truth annotations for 
the small number of support images, the pipeline applies SAM in au-
tomatic mask generation mode to all remaining query images without 
requiring any user input. As the spatial location of concrete surfaces in 
building exterior walls is unknown and varies across images, this mode 
segments the image without requiring user-provided geometric prompts 
by placing a 32 × 32 grid of point prompts uniformly over the image, 
generating all possible segmentation hypotheses from each point, and 
outputting the candidate mask set {1, 2, … , 𝑀}.

To ensure mask quality, multistage filtering is applied during gen-
eration and postprocessing. In the generation stage, low-confidence 
masks are removed using a predicted IoU threshold 𝜏iou = 0.88 and 
stability score threshold 𝜏stab = 0.95. Duplicate masks are suppressed 
using a box NMS threshold of 𝜏nms = 0.5. During post-processing, small 
fragment masks satisfying Eq. (1), where the mask area ratio relative 
to the total image area 𝐴img is below 𝜏area = 0.01, are further removed, 
while noisy regions with fewer than |𝑚| < 100 effective pixels within 
a mask are excluded. After these steps, the final mask set passed to 
the classifier contains a compact set of semantically coherent regions 
per image, which are then used for subsequent feature extraction and 
classification. 

𝑟𝑚= |𝑚|

< 𝜏area = 0.01
(1)

𝐴img

3.4. Mask-pooled feature extraction via DINOv2

𝑚=1 generated in Stage 1, a feature 
vector representing the surface material of each mask is extracted. 
DINOv2 ViT-G/14, pretrained through large-scale self-supervised learn-
ing, is adopted as the feature extractor [13]. It provides robust general-
purpose representations of material texture and structural patterns 

For the candidate mask set {𝑚}𝑀

without domain-specific fine-tuning. All parameters are used in the 
frozen state.

When a query image 𝐈∈R𝐻×𝑊×3 is passed through DINOv2, ViT 
divides the image into 14 × 14 patches and outputs token features for 
each patch position (𝑖, 𝑗), as defined in Eq.  (2). The resulting patch 
token set is expressed as follows: 

{

}

𝐟𝑖𝑗∈R1536 ∣𝑖= 1, … , 𝐻

14 , 𝑗= 1, … , 𝑊
14

𝐅=

(2)

To compute a representative feature vector for each candidate mask 
𝑚, the original-resolution mask is downsampled to the patch grid 

resolution to obtain a binary patch mask ̃𝑚∈{0, 1}

𝐻
14 × 𝑊
14 . Average 
pooling is then performed over the patch tokens within the mask 
region, as expressed in Eq.  (3), yielding a representative feature vector 
𝐯𝑚∈R1536 for the mask 𝑚. 

∑

𝐯𝑚=
1
|̃𝑚|

𝐟𝑖𝑗
(3)

(𝑖,𝑗)∶̃ 𝑚(𝑖,𝑗)=1

where |̃𝑚| denotes the number of valid patch tokens within the 
mask. The resulting vector captures the local material distribution 
within the mask boundary. The feature vector 𝐯𝑚 is then 𝐿2-normalized 
as expressed in Eq.  (4) to obtain the unit vector ̂𝐯𝑚, ensuring that 
magnitude variations do not affect classification. 

𝐯𝑚=
𝐯𝑚
‖𝐯𝑚‖2

(4)

Each candidate mask is represented by a 1536-dimensional nor-
malized feature vector, ̂𝐯𝑚∈R1536 obtained using Eq.  (4), which is 
used as input to the Stage  3 classifier. The complete patch token set 
expressed in 𝐅 from Eq.  (2) is computed in a single DINOv2 forward 
pass, after which mask pooling expressed in Eq.  (3) is applied to all 
candidate masks. Consequently, the encoder requires only one forward 
pass regardless of the number of masks 𝑀, providing a computational 
efficiency advantage.

3.5. Mask-wise classification using N-block residual MLP

A lightweight artificial neural network (ANN) classifier is developed 
to take the normalized feature vectors {̂𝐯𝑚}𝑀

𝑚=1 from Stage 2 and classify 
each mask as either concrete or non-concrete. The classifier adopts an 
N-block residual MLP architecture, wherein 𝑁 residual blocks, each 
comprising fully connected layers with a residual connection applied at 
the end, are followed by a single classification head. Unlike SAM and 
DINOv2, the N-block residual MLP is the only trainable component in 

6 
```

[EXTRACTION_LIMITATION: physical PDF page 006: 0 replacement/control and 12 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
S. Shim et al.

the pipeline. Each fully connected layer comprises a linear layer, batch 
normalization, ReLU activation, and dropout. At the end of each block, 
a residual connection adds a linearly projected shortcut from the block 
input 𝐡(𝓁0) to the block output as expressed in Eq.  (5). 

𝐡(𝓁) = (𝓁)(𝐡(𝓁0); 𝐖(𝓁)) + 𝐖(𝓁)

res 𝐡(𝓁0)
(5)

where (𝓁)(⋅; 𝐖(𝓁)) denotes the stacked fully connected layers in block 
𝓁, and 𝐖(𝓁)

res is a learned linear projection aligning input and out-
put dimensions. The residual design mitigates gradient vanishing dur-
ing backpropagation and preserves feature information across depths, 
ensuring stable training.

For the optimal 𝑁= 4 configuration, the network comprises four 
residual blocks with progressive dimensionality reduction: 1536 to 384 
(Block  1), 384 to 256 (Block  2), 256 to 128 (Block  3), and 128 to 
32 (Block  4). The final classification head maps the 32-dimensional 
representation to two logits using a softmax activation, as expressed in 
Eq.  (6). 

𝐲𝑚= Softmax(𝐖head 𝐡(4) + 𝐛head

) ∈R2
(6)

The output ̂𝐲𝑚= [̂𝑝nc,̂ 𝑝c] represents the predicted probabilities 
for the non-concrete and concrete classes, respectively. A mask is 
classified as concrete if ̂𝑝c > 0.5. Training minimizes the cross-entropy 
loss between the predicted probabilities ̂𝐲𝑚 and one-hot label 𝐲𝑚, as 
expressed in Eq.  (7). 

𝑀
∑

= −1

𝐲𝑚loĝ 𝐲𝑚
(7)

𝑀

𝑚=1

3.6. Implementation details

The experimental environment is as follows: Ubuntu 22.04, Intel i9-
10980XE CPU, NVIDIA RTX A6000 GPUs (2 units), and 256 GB system 
memory. The framework is PyTorch with Python 3.10. The SAM ViT-
H and DINOv2 ViT-G/14 checkpoints are used as officially released, 
with all parameters frozen and no additional training required. FP16 
mixed-precision computation is applied during feature extraction to 
optimize GPU memory usage. The trainable ANN classifier is trained 
using the AdamW optimizer with a learning rate of 1×10−3, momentum 
coefficients 𝛽1 = 0.9 and 𝛽2 = 0.999, and weight decay of 1 × 10−4. 
The dropout rate is 0.3 and batch size is 64, while training runs for 
200 epochs. To ensure training stability, 20% of the total training data 
were separated as a validation set, and early stopping was applied when 
the validation loss did not improve for 20 consecutive epochs. The 
cross-entropy loss in Eq.  (7) was used as the loss function. In few-shot 
learning experiments, support shots 𝑆 are set to 1, 3, 5, 7, and 10, with 
the classifier independently trained under the same hyperparameters 
for each setting.

4. Experiments

This section reports the experimental evaluation of the proposed 
method. Section 4.1 describes the experimental setup and comparison 
protocols, and Section 4.2 defines the performance metrics. Sections 
4.3–4.7 report the parameter-optimization study and comparisons with 
fully supervised baselines, alternative classifiers, and few-shot seg-
mentation methods, followed by a qualitative analysis. Section 4.8 
demonstrates the downstream crack-detection application.

4.1. Experiment setup

To evaluate the effectiveness of the proposed method, experiments 
are designed from four perspectives, with all evaluations conducted 
independently on Datasets A and B.

Ablation studies are conducted to jointly determine the optimal 
block depth 𝑁 and number of support shots 𝑆 for the proposed N-block 
residual MLP. Residual blocks are varied as 𝑁∈{1, 2, 3, 4} and support 

Automation in Construction 191 (2026) 107162 

shots as 𝑆∈{1, 3, 5, 7, 10}, and classification performance is evaluated 
across all combinations. As network representational capacity and over-
fitting risk vary with block depth, and the decision boundary quality 
depends on the number of support shots, the optimal configuration 
is expected to reflect the interplay between these two parameters. All 
other learning hyperparameters are fixed throughout this experiment.

The proposed method is compared to fully supervised segmen-
tation models. The underlying premise is that near fully supervised 
performance can be achieved with limited support shots. To verify 
this, four fully supervised baselines are considered: ConvNeXt-B [43], 
DeepLabv3+ [44], PoolFormer-M36 [45], and SegFormer-B0 [46]. For 
fair comparison, each baseline is trained using the same number of 
support shots as the proposed method under the five few-shot settings 
𝑆∈{1, 3, 5, 7, 10}.

The effectiveness of the proposed ANN classifier is evaluated via 
comparative experiments using DINOv2 feature vectors with different 
classifiers, including K-means, k-nearest neighbor (kNN), random forest 
(RF), and support vector machine (SVM). K-means clusters features 
without labels and subsequently assigns them to concrete and non-
concrete classes. kNN is a nonparametric method that determines class 
labels using nearest-neighbor voting based on distances to few-shot 
labeled samples, offering high structural simplicity and interpretability 
in low-shot environments. RF performs classification by aggregating 
multiple decision trees, enabling modeling of nonlinear feature inter-
actions. SVM learns a hyperplane that maximizes the margin between 
classes and is known for robust binary classification performance in 
high-dimensional feature spaces. This experiment aims to validate the 
proposed ANN classifier design by fixing the feature extraction pipeline 
and varying only the classifier.

The proposed method is compared to representative few-shot seg-
mentation baselines, including HSNet [47], BAM [48], AdaptiveFSS
[49], and VisualPromptGFSS [50]. All baseline methods use pretrained 
weights from natural image datasets and are fine-tuned on the building 
exterior wall inspection datasets under the same 𝑆∈{1, 3, 5, 7, 10} shot 
conditions as the proposed method. HSNet employs hypercorrelation 
squeeze for few-shot segmentation, BAM enhances adaptation by in-
corporating base-class knowledge, AdaptiveFSS introduces a prototype 
adaptive module that derives class-specific prototypes from support im-
ages to enhance multi-stage feature representations, and VisualPrompt-
GFSS performs generalized few-shot segmentation using multiscale vi-
sual prompts. All of these methods follow the meta-learning paradigm, 
leveraging support images to extract prototype or correlation-based 
representations for pixel-level segmentation. Through this comparison, 
the superiority of the proposed method over conventional few-shot seg-
mentation frameworks on the building exterior wall concrete extraction 
task is verified.

4.2. Performance metrics

Two metrics are used to quantitatively evaluate concrete surface 
segmentation performance: the mean intersection over union (mIoU) 
and F1 score (F1) [51]. mIoU is defined as the average IoU computed 
across all test images, as expressed in Eq.  (8) as follows: 

𝐾
∑

mIoU = 1

|𝑃𝑖∩𝐺𝑖|
|𝑃𝑖∪𝐺𝑖|
(8)

𝐾

𝑖=1

where 𝑃𝑖 and 𝐺𝑖 denote the predicted area and ground-truth area for 
the 𝑖th image, respectively, and 𝐾 the total number of query images. 
By averaging at the image level, mIoU provides a stable measure of 
segmentation quality in UAV exterior wall data environments wherein 
the proportion of concrete regions varies across images.

The F1 score is defined as the harmonic mean of precision and 
recall, as expressed in Eq.  (9) as follows: 

F1 = 2 ⋅Precision ⋅Recall

Precision + Recall
=
2 ⋅𝑇𝑃
2 ⋅𝑇𝑃+ 𝐹𝑃+ 𝐹𝑁
(9)

7 
```

[EXTRACTION_LIMITATION: physical PDF page 007: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Table 1
Parameter optimization and backbone comparison of the proposed method: ANN block depth across DINOv2 
backbones (mIoU/F1, %).
 𝑆
𝑁= 1
𝑁= 2
𝑁= 3
𝑁= 4
 
 Dataset A
 ViT-B/14
 1
84.7 ± 12.0/87.0 ± 12.7
78.9 ± 15.5/80.7 ± 16.1
72.2 ± 15.2/74.6 ± 16.7
64.6 ± 15.6/66.6 ± 17.3 
 3
84.7 ± 19.4/87.3 ± 20.3
91.0 ± 5.7/93.2 ± 6.2
85.9 ± 14.8/87.9 ± 15.4
77.7 ± 33.8/79.5 ± 34.6 
 5
96.2 ± 0.7/98.0 ± 0.4
96.0 ± 0.8/97.7 ± 0.7
96.2 ± 0.5/97.9 ± 0.4
95.2 ± 3.2/96.7 ± 3.2 
 7
96.4 ± 1.3/98.0 ± 0.9
96.5 ± 1.5/98.1 ± 1.0
95.0 ± 3.9/96.5 ± 3.9
95.7 ± 3.2/97.2 ± 3.1 
 10
96.7 ± 0.7/98.3 ± 0.4
96.9 ± 0.4/98.4 ± 0.2
94.0 ± 5.9/96.7 ± 3.3
96.9 ± 0.4/98.3 ± 0.3 
 ViT-L/14
 1
84.5 ± 13.3/87.0 ± 14.0
79.3 ± 16.8/81.5 ± 17.6
76.2 ± 15.2/78.6 ± 16.4
71.7 ± 13.2/73.8 ± 14.6 
 3
87.5 ± 13.9/89.9 ± 14.5
85.2 ± 11.8/87.3 ± 12.6
89.3 ± 4.6/91.6 ± 5.1
82.8 ± 13.7/84.8 ± 14.2 
 5
96.5 ± 0.9/98.2 ± 0.5
96.8 ± 0.4/98.3 ± 0.3
96.5 ± 1.0/98.0 ± 0.8
73.6 ± 31.9/74.7 ± 32.3 
 7
96.5 ± 1.8/97.9 ± 1.5
96.8 ± 1.2/98.3 ± 0.8
95.2 ± 4.4/96.5 ± 4.4
94.4 ± 5.7/95.8 ± 5.7 
 10
97.2 ± 0.3/98.6 ± 0.2
97.0 ± 0.7/98.4 ± 0.4
96.9 ± 0.6/98.3 ± 0.4
96.3 ± 0.6/97.8 ± 0.6 
 ViT-G/14
 1
83.5 ± 11.4/86.1 ± 12.2
81.9 ± 13.9/84.0 ± 14.6
78.1 ± 14.4/80.4 ± 15.3
75.0 ± 15.1/77.0 ± 16.0 
 3
91.2 ± 5.2/93.7 ± 5.7
92.7 ± 2.5/95.1 ± 2.7
88.7 ± 8.2/90.9 ± 8.8
85.7 ± 10.5/87.8 ± 11.2 
 5
96.3 ± 0.8/98.0 ± 0.5
96.2 ± 1.2/97.9 ± 0.7
96.7 ± 0.6/98.2 ± 0.4
95.3 ± 3.3/96.8 ± 3.1 
 7
96.7 ± 1.3/98.2 ± 0.8
96.6 ± 1.7/98.2 ± 1.0
95.0 ± 4.3/96.4 ± 4.2
94.0 ± 4.9/95.5 ± 4.9 
 10
97.1 ± 0.2/98.5 ± 0.2
97.1 ± 0.3/98.5 ± 0.2
96.6 ± 0.9/97.9 ± 0.9
96.0 ± 1.0/97.5 ± 0.9 
 Dataset B
 ViT-B/14
 1
68.3 ± 10.2/74.1 ± 10.4
74.9 ± 5.1/80.2 ± 5.7
78.6 ± 3.5/84.1 ± 4.0
80.5 ± 3.9/86.9 ± 2.8 
 3
74.5 ± 8.9/79.2 ± 8.6
77.4 ± 9.6/82.0 ± 9.2
79.8 ± 9.7/84.4 ± 9.3
81.2 ± 7.6/86.1 ± 7.5 
 5
79.4 ± 7.0/83.9 ± 6.7
82.9 ± 4.8/87.1 ± 4.6
84.5 ± 4.6/88.8 ± 4.3
85.8 ± 3.1/90.2 ± 3.0 
 7
81.2 ± 4.0/85.8 ± 4.0
83.1 ± 3.8/87.5 ± 3.8
85.2 ± 3.1/89.5 ± 2.9
86.1 ± 3.6/90.4 ± 3.5 
 10
80.7 ± 6.1/85.2 ± 6.1
82.6 ± 6.1/86.8 ± 6.0
85.0 ± 3.9/89.1 ± 3.9
85.2 ± 3.7/89.4 ± 3.6 
 ViT-L/14
 1
74.0 ± 9.9/79.2 ± 9.7
77.5 ± 6.6/82.5 ± 6.9
79.8 ± 3.9/85.5 ± 4.3
78.9 ± 4.0/85.6 ± 2.3 
 3
75.2 ± 10.6/79.9 ± 10.1
78.7 ± 7.0/83.2 ± 6.7
80.5 ± 7.8/85.0 ± 7.5
82.8 ± 4.9/87.3 ± 4.8 
 5
80.6 ± 8.1/85.0 ± 7.8
83.5 ± 5.4/87.8 ± 5.1
84.8 ± 5.1/88.9 ± 4.9
85.3 ± 3.5/89.6 ± 3.5 
 7
81.7 ± 4.2/86.0 ± 4.2
83.5 ± 3.9/87.7 ± 3.8
85.7 ± 3.2/89.9 ± 3.1
85.0 ± 4.5/89.2 ± 4.5 
 10
80.2 ± 5.3/84.7 ± 5.3
82.8 ± 4.7/87.1 ± 4.6
84.8 ± 4.7/88.9 ± 4.6
84.7 ± 4.7/88.9 ± 4.6 
 ViT-G/14
 1
76.2 ± 5.4/81.6 ± 5.6
78.4 ± 6.3/84.2 ± 5.9
80.4 ± 2.4/86.2 ± 2.9
80.7 ± 2.5/87.0 ± 1.7 
 3
77.2 ± 10.1/81.8 ± 9.8
81.4 ± 6.4/85.9 ± 6.3
82.3 ± 5.4/86.9 ± 5.1
84.8 ± 2.7/89.5 ± 2.6 
 5
84.4 ± 5.1/88.7 ± 5.0
85.3 ± 3.5/89.5 ± 3.3
86.2 ± 3.4/90.4 ± 3.2
86.1 ± 3.6/90.4 ± 3.3 
 7
85.0 ± 3.7/89.2 ± 3.6
85.2 ± 3.1/89.4 ± 3.0
86.8 ± 2.3/90.9 ± 2.2
86.5 ± 2.8/90.6 ± 2.7 
 10
84.3 ± 4.5/88.5 ± 4.4
84.9 ± 4.5/89.1 ± 4.3
86.1 ± 3.5/90.2 ± 3.3
86.3 ± 3.1/90.4 ± 3.0 

Note: Values are mean ± std over five runs (seeds 1000–1004) under stratified support sampling. 𝑆 is the number of support 
images; 𝑁 is the number of residual blocks in the 𝑁-block residual MLP classifier. For each 𝑆, the block depth with the 
highest mean mIoU is shown in bold.

where TP, FP, and FN denote the numbers of true positive, false 
positive, and false negative pixels, respectively. Because F1 simulta-
neously considers the detection sensitivity and precision for the con-
crete class, it provides a complementary perspective for evaluating the 
segmentation performance alongside mIoU.

4.3. Parameter optimization of proposed method

To determine the optimal block depth of the proposed 𝑁-block 
residual MLP classifier, the number of residual blocks is varied to 1, 
2, 3, or 4 with all other hyperparameters fixed. Each of these settings 
is evaluated across all few-shot conditions 𝑆∈{1, 3, 5, 7, 10}. Here, 𝑁
denotes the number of residual blocks in the classifier. To further ex-
amine pipeline behavior with feature extractors of different capacities, 
the same sweep is repeated for three frozen DINOv2 backbones: ViT-
B/14, ViT-L/14, and ViT-G/14. All results are reported as the mean ±
standard deviation (std) over five runs and are listed in Table 1.

On Dataset A, which is compiled for a simple and uniform mate-
rial distribution, the block depth exhibits little effect once sufficient 
support shots are available. For the ViT-G backbone and 𝑆≥5, the 
performance spread across block depths is within approximately 3%. 
However, under extremely low-shot conditions, deeper classifiers tend 
to overfit and become unstable. For ViT-G and 𝑆= 1, the mIoU value 
decreases monotonically from 83.5% for the 1-block classifier to 75.0% 
for the 4-block classifier: a gap of 8.5%. For the smaller backbones, 
even more pronounced run-to-run instability with deep classifiers is 

observed. For ViT-L, mIoU decreases to 73.6% ± 31.9 for 𝑆= 5 with the 
4-block classifier, and for ViT-B, mIoU reaches 77.7% ± 33.8 at 𝑆= 3. 
Consequently, the best configuration on Dataset A with 𝑆= 10 involves 
the moderate 2-block classifier, which yields an mIoU of 97.1% and F1 
of 98.5% with ViT-G.

On Dataset B, which is compiled using complex multi-material 
scenes, the block depth plays a far more decisive role. Moreover, 
deeper classifiers are consistently advantageous, including in the low-
shot regime. With ViT-G, the best performance is observed for the 
4-block classifier for both 𝑆
= 1 and 𝑆
= 10, with an mIoU of 
80.7% at 𝑆= 1 and an mIoU of 86.3% with an F1 of 90.4% at 
𝑆= 10; the latter reflects an improvement of 2.0% over the 1-block 
classifier. Therefore, the optimal block depth is dataset-dependent, 
with a shallower architecture being sufficient for the homogeneous 
Dataset A and a deeper architecture proving effective for heteroge-
neous Dataset B. Therefore, higher representational capacity is required 
to separate complex material distributions when sufficient support 
samples are available.

The comparison of the three frozen backbones reveals a consistent, 
complexity-dependent pattern. On the heterogeneous Dataset B, ViT-
G outperforms ViT-B and ViT-L across most support sizes and block 
depths. The advantage is most pronounced for the low-shot regime. 
Specifically, at 𝑆= 1 and with the 1-block classifier, ViT-G outperforms 
ViT-B by 7.9% in terms of mIoU. Moreover, it remains positive at the 
representative setting of 𝑆= 10 with the 4-block classifier; ViT-G 
achieves an mIoU value of 86.3% against 85.2% and 84.7% for ViT-B 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| 𝑆 𝑁= 1 | 𝑁= 2 | 𝑁= 3 | 𝑁= 4 |
| --- | --- | --- | --- |
| Dataset A |  |  |  |
| ViT-B/14 |  |  |  |
| 1 84.7 ± 12.0/87.0 ± 12.7 | 78.9 ± 15.5/80.7 ± 16.1 | 72.2 ± 15.2/74.6 ± 16.7 | 64.6 ± 15.6/66.6 ± 17.3 |
| 3 84.7 ± 19.4/87.3 ± 20.3 | 91.0 ± 5.7/93.2 ± 6.2 | 85.9 ± 14.8/87.9 ± 15.4 | 77.7 ± 33.8/79.5 ± 34.6 |
| 5 96.2 ± 0.7/98.0 ± 0.4 | 96.0 ± 0.8/97.7 ± 0.7 | 96.2 ± 0.5/97.9 ± 0.4 | 95.2 ± 3.2/96.7 ± 3.2 |
| 7 96.4 ± 1.3/98.0 ± 0.9 | 96.5 ± 1.5/98.1 ± 1.0 | 95.0 ± 3.9/96.5 ± 3.9 | 95.7 ± 3.2/97.2 ± 3.1 |
| 10 96.7 ± 0.7/98.3 ± 0.4 | 96.9 ± 0.4/98.4 ± 0.2 | 94.0 ± 5.9/96.7 ± 3.3 | 96.9 ± 0.4/98.3 ± 0.3 |
| ViT-L/14 |  |  |  |
| 1 84.5 ± 13.3/87.0 ± 14.0 | 79.3 ± 16.8/81.5 ± 17.6 | 76.2 ± 15.2/78.6 ± 16.4 | 71.7 ± 13.2/73.8 ± 14.6 |
| 3 87.5 ± 13.9/89.9 ± 14.5 | 85.2 ± 11.8/87.3 ± 12.6 | 89.3 ± 4.6/91.6 ± 5.1 | 82.8 ± 13.7/84.8 ± 14.2 |
| 5 96.5 ± 0.9/98.2 ± 0.5 | 96.8 ± 0.4/98.3 ± 0.3 | 96.5 ± 1.0/98.0 ± 0.8 | 73.6 ± 31.9/74.7 ± 32.3 |
| 7 96.5 ± 1.8/97.9 ± 1.5 | 96.8 ± 1.2/98.3 ± 0.8 | 95.2 ± 4.4/96.5 ± 4.4 | 94.4 ± 5.7/95.8 ± 5.7 |
| 10 97.2 ± 0.3/98.6 ± 0.2 | 97.0 ± 0.7/98.4 ± 0.4 | 96.9 ± 0.6/98.3 ± 0.4 | 96.3 ± 0.6/97.8 ± 0.6 |
| ViT-G/14 |  |  |  |
| 1 83.5 ± 11.4/86.1 ± 12.2 | 81.9 ± 13.9/84.0 ± 14.6 | 78.1 ± 14.4/80.4 ± 15.3 | 75.0 ± 15.1/77.0 ± 16.0 |
| 3 91.2 ± 5.2/93.7 ± 5.7 | 92.7 ± 2.5/95.1 ± 2.7 | 88.7 ± 8.2/90.9 ± 8.8 | 85.7 ± 10.5/87.8 ± 11.2 |
| 5 96.3 ± 0.8/98.0 ± 0.5 | 96.2 ± 1.2/97.9 ± 0.7 | 96.7 ± 0.6/98.2 ± 0.4 | 95.3 ± 3.3/96.8 ± 3.1 |
| 7 96.7 ± 1.3/98.2 ± 0.8 | 96.6 ± 1.7/98.2 ± 1.0 | 95.0 ± 4.3/96.4 ± 4.2 | 94.0 ± 4.9/95.5 ± 4.9 |
| 10 97.1 ± 0.2/98.5 ± 0.2 | 97.1 ± 0.3/98.5 ± 0.2 | 96.6 ± 0.9/97.9 ± 0.9 | 96.0 ± 1.0/97.5 ± 0.9 |
| Dataset B |  |  |  |
| ViT-B/14 |  |  |  |
| 1 68.3 ± 10.2/74.1 ± 10.4 | 74.9 ± 5.1/80.2 ± 5.7 | 78.6 ± 3.5/84.1 ± 4.0 | 80.5 ± 3.9/86.9 ± 2.8 |
| 3 74.5 ± 8.9/79.2 ± 8.6 | 77.4 ± 9.6/82.0 ± 9.2 | 79.8 ± 9.7/84.4 ± 9.3 | 81.2 ± 7.6/86.1 ± 7.5 |
| 5 79.4 ± 7.0/83.9 ± 6.7 | 82.9 ± 4.8/87.1 ± 4.6 | 84.5 ± 4.6/88.8 ± 4.3 | 85.8 ± 3.1/90.2 ± 3.0 |
| 7 81.2 ± 4.0/85.8 ± 4.0 | 83.1 ± 3.8/87.5 ± 3.8 | 85.2 ± 3.1/89.5 ± 2.9 | 86.1 ± 3.6/90.4 ± 3.5 |
| 10 80.7 ± 6.1/85.2 ± 6.1 | 82.6 ± 6.1/86.8 ± 6.0 | 85.0 ± 3.9/89.1 ± 3.9 | 85.2 ± 3.7/89.4 ± 3.6 |
| ViT-L/14 |  |  |  |
| 1 74.0 ± 9.9/79.2 ± 9.7 | 77.5 ± 6.6/82.5 ± 6.9 | 79.8 ± 3.9/85.5 ± 4.3 | 78.9 ± 4.0/85.6 ± 2.3 |
| 3 75.2 ± 10.6/79.9 ± 10.1 | 78.7 ± 7.0/83.2 ± 6.7 | 80.5 ± 7.8/85.0 ± 7.5 | 82.8 ± 4.9/87.3 ± 4.8 |
| 5 80.6 ± 8.1/85.0 ± 7.8 | 83.5 ± 5.4/87.8 ± 5.1 | 84.8 ± 5.1/88.9 ± 4.9 | 85.3 ± 3.5/89.6 ± 3.5 |
| 7 81.7 ± 4.2/86.0 ± 4.2 | 83.5 ± 3.9/87.7 ± 3.8 | 85.7 ± 3.2/89.9 ± 3.1 | 85.0 ± 4.5/89.2 ± 4.5 |
| 10 80.2 ± 5.3/84.7 ± 5.3 | 82.8 ± 4.7/87.1 ± 4.6 | 84.8 ± 4.7/88.9 ± 4.6 | 84.7 ± 4.7/88.9 ± 4.6 |
| ViT-G/14 |  |  |  |
| 1 76.2 ± 5.4/81.6 ± 5.6 | 78.4 ± 6.3/84.2 ± 5.9 | 80.4 ± 2.4/86.2 ± 2.9 | 80.7 ± 2.5/87.0 ± 1.7 |
| 3 77.2 ± 10.1/81.8 ± 9.8 | 81.4 ± 6.4/85.9 ± 6.3 | 82.3 ± 5.4/86.9 ± 5.1 | 84.8 ± 2.7/89.5 ± 2.6 |
| 5 84.4 ± 5.1/88.7 ± 5.0 | 85.3 ± 3.5/89.5 ± 3.3 | 86.2 ± 3.4/90.4 ± 3.2 | 86.1 ± 3.6/90.4 ± 3.3 |
| 7 85.0 ± 3.7/89.2 ± 3.6 | 85.2 ± 3.1/89.4 ± 3.0 | 86.8 ± 2.3/90.9 ± 2.2 | 86.5 ± 2.8/90.6 ± 2.7 |
| 10 84.3 ± 4.5/88.5 ± 4.4 | 84.9 ± 4.5/89.1 ± 4.3 | 86.1 ± 3.5/90.2 ± 3.3 | 86.3 ± 3.1/90.4 ± 3.0 |

## PDF Page 009

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Table 2
Comparison with fully supervised baselines under matched few-shot supervision and a full-data upper bound (mIoU/F1, %).
 𝑆
ConvNeXt-B
DeepLabv3+
PoolFormer-M36
SegFormer-B0
Proposed†
 
 Dataset A
 1
90.4 ± 2.9/94.4 ± 2.1
86.6 ± 5.7/92.1 ± 3.9
92.5 ± 1.6/96.0 ± 0.9
87.6 ± 6.5/92.5 ± 4.7
81.9 ± 13.9/84.0 ± 14.6 
 3
95.1 ± 1.1/97.4 ± 0.6
93.3 ± 1.9/96.4 ± 1.2
94.7 ± 0.8/97.2 ± 0.5
92.5 ± 0.9/96.1 ± 0.5
92.7 ± 2.5/95.1 ± 2.7 
 5
95.8 ± 0.7/97.8 ± 0.4
94.2 ± 1.7/97.0 ± 0.9
95.6 ± 0.6/97.7 ± 0.4
93.0 ± 0.8/96.3 ± 0.4
96.2 ± 1.2/97.9 ± 0.7 
 7
95.5 ± 1.4/97.6 ± 0.8
94.4 ± 2.1/97.0 ± 1.2
95.7 ± 0.7/97.8 ± 0.4
93.3 ± 1.2/96.5 ± 0.7
96.6 ± 1.7/98.2 ± 1.0 
 10
96.5 ± 1.1/98.2 ± 0.6
95.9 ± 0.9/97.9 ± 0.5
96.0 ± 0.9/97.9 ± 0.5
93.7 ± 0.6/96.7 ± 0.3
97.1 ± 0.3/98.5 ± 0.2 
 Full
97.9 ± 0.1/99.0 ± 0.0
98.0 ± 0.1/99.0 ± 0.0
97.4 ± 0.1/98.7 ± 0.0
94.7 ± 1.3/97.2 ± 0.7
–
 
 Dataset B
 1
63.0 ± 12.0/73.1 ± 11.4
62.3 ± 17.0/72.7 ± 16.6
63.4 ± 9.4/74.0 ± 8.6
60.8 ± 21.4/70.8 ± 20.0
80.7 ± 2.5/87.0 ± 1.7 
 3
78.6 ± 5.2/86.4 ± 4.0
78.5 ± 4.2/86.8 ± 2.9
77.8 ± 3.3/86.3 ± 2.3
74.0 ± 3.8/83.5 ± 3.0
84.8 ± 2.7/89.5 ± 2.6 
 5
80.1 ± 6.6/87.4 ± 4.9
80.0 ± 5.6/87.5 ± 4.3
80.2 ± 3.5/88.0 ± 2.5
76.4 ± 4.3/85.2 ± 3.4
86.1 ± 3.6/90.4 ± 3.3 
 7
83.4 ± 2.5/90.0 ± 1.7
82.5 ± 1.5/89.5 ± 1.0
82.1 ± 1.2/89.3 ± 0.9
77.1 ± 4.1/85.7 ± 3.3
86.5 ± 2.8/90.6 ± 2.7 
 10
85.0 ± 3.4/91.1 ± 2.3
83.8 ± 1.1/90.4 ± 0.7
84.2 ± 1.0/90.7 ± 0.7
79.3 ± 2.7/87.4 ± 2.0
86.3 ± 3.1/90.4 ± 3.0 
 Full
95.3 ± 0.1/97.2 ± 0.1
94.7 ± 0.0/96.9 ± 0.0
91.6 ± 0.2/95.2 ± 0.1
86.0 ± 4.5/91.8 ± 2.8
–
 

Note: Values are mean ± std over five runs (seeds 1000–1004). Baselines are trained on the same 𝑆 support images as the proposed method, while the 
row ‘‘Full’’ trains each baseline on the entire training pool as a full-data upper bound. Proposed† denotes the proposed method with the frozen ViT-G/14 
backbone and a fixed classifier depth, 𝑁= 2 on Dataset A and 𝑁= 4 on Dataset B. The best result in each row is shown in bold.

and ViT-L, respectively. On the homogeneous Dataset A, the three back-
bones are statistically comparable because the performance is already 
near saturation. At 𝑆= 10 and with the 2-block classifier, mIoU values 
of 97.1%, 97.0%, and 96.9% are obtained for ViT-G, ViT-L, and ViT-
B, respectively, where all values are within run-to-run variance. ViT-G 
is the most stable, exhibiting none of the severe collapses observed 
for the smaller backbones under deep-classifier settings. The adoption 
of a larger frozen backbone is not a research contribution in itself, 
but rather, an implementation choice based on publicly released vision 
foundation models. However, the key observation is that the proposed 
mask-classification pipeline converts this readily available capacity into 
label efficiency without any fine-tuning, and increasingly so as the 
scene heterogeneity increases.

Based on these results, ViT-G/14 is adopted as the default backbone 
of the proposed method. The overall best performance is obtained for 
𝑆= 10 with the dataset-appropriate block depth; that is, the 2- and 
4-block classifiers for Datasets A and B, respectively. Note that, in the 
subsequent comparative experiments, the block configuration set for 
each individual dataset is adopted as the representative configuration 
of the proposed method.

4.4. Comparison with fully supervised baselines

Table 2 reports the results of a comparison of the proposed method 
with four supervised segmentation baselines for 𝑆∈{1, 3, 5, 7, 10}, 
on both datasets. Two training regimes are compared. Under matched 
few-shot supervision, both the baselines and the proposed method are 
trained on the same 𝑆 support images and evaluated on a held-out test 
set. However, the full-data regime is also investigated, for which each 
baseline is trained on the entire training pool. This serves as a full-data 
upper bound. The full-data regime follows a 70% training and 30% 
test split of each dataset. Thus, as Dataset A comprises 195 images in 
total, it is divided into 136 training and 59 test images. As Dataset B 
comprises 461 images in total, it is divided into 323 training and 138 
test images. The results for the full-data regime are reported in the row 
labeled ‘‘Full’’ in Table 2. For the proposed method, the frozen ViT-
G/14 backbone is employed, with the classifier depth fixed to 𝑁= 2
and 4 on Datasets A and B, respectively.

On Dataset A, the supervised baselines are stronger in the extremely 
low-shot regime; that is, 𝑆≤3. For instance, for 𝑆= 1, an mIoU 
value of 92.5% is obtained by PoolFormer-M36, surpassing that of the 
proposed method at 81.9%. From 𝑆= 5 upward, however, the proposed 
method surpasses all matched-supervision baselines and achieves an 
mIoU/F1 result of 97.1%/98.5% for 𝑆= 10, which closely approaches 
the full-data upper bound of 98.0%/99.0%. On Dataset B, the proposed 
method outperforms the matched-supervision baselines for every sup-
port size. The margin is the largest in the low-shot regime, with an 

mIoU of 80.7% obtained for 𝑆= 1 against 63.4% for PoolFormer-M36, 
the strongest baseline. For 𝑆= 10, the margin reduces but remains pos-
itive, with the proposed method achieving an mIoU of 86.3% against 
the 85.0% exhibited by ConvNeXt-B. Therefore, with identical few-
shot supervision, the frozen-foundation-model pipeline is markedly 
more label-efficient and robust to material heterogeneity than baselines 
trained from scratch. Notably, the weakest baseline, SegFormer-B0, 
exhibits large run-to-run variance in the low-shot regime, reaching 
60.8%±21.4 for 𝑆= 1 on Dataset B. This could be because, when 
supervised models designed to converge on large-scale data are trained 
on only a few images, they may terminate before reaching a stable 
regime.

Notably, the proposed method does not exceed the full-data upper 
bound. On Dataset B, the best supervised model trained on the full 
training pool of 323 images achieves an mIoU of 95.3%, well above the 
86.3% obtained at 𝑆= 10 by the proposed method. This gap, however, 
should be interpreted together with the difference in annotation cost. 
Attaining the upper bound requires dense pixel-level annotation of the 
entire training pool, amounting to 136 and 323 images for Datasets A 
and Dataset B, respectively. Such annotation is labor-intensive and 
time-consuming, and must be repeated at every new site for which the 
material composition differs from previously labeled data. In contrast, 
the proposed method attains competitive accuracy from only 𝑆= 10
support images, implying that dense annotation is required for far fewer 
images. Therefore, the contribution of the proposed method is not that 
it can surpass fully supervised learning in absolute terms, but rather 
that it can match or exceed the performance of supervised models 
trained under the same limited annotation budget, while recovering 
most of the full-supervision accuracy at a substantially lower annota-
tion cost. This capability is the decisive factor for scalable UAV-based 
building inspection across heterogeneous sites.

To separate the contribution of the proposed method from that of 
the large-scale pretraining it inherits, the proposed method is further 
compared with a segmentation model based on both vision foundation 
and vision language models, trained on the full dataset. This segmenta-
tion model simultaneously serves as a pretraining-matched baseline and 
a genuine full-data upper bound. The model used here is MFuser [52], 
a recently proposed domain-generalized semantic segmentation frame-
work. MFuser is built on two complementary foundation models: 
DINOv2, a vision foundation model that provides fine-grained spatial 
features, and CLIP, a vision language model that provides robust 
text-aligned semantics. MFuser couples the two via Mamba-based co-
adapters that jointly adapt both encoders with linear complexity, 
together with a text-enhancement module, the embeddings of which 
serve as object queries for a Mask2Former decoder. MFuser is fine-
tuned on the entire training pool for the concrete-extraction task, with 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| 𝑆 ConvNeXt-B | DeepLabv3+ | PoolFormer-M36 | SegFormer-B0 | Proposed† |
| --- | --- | --- | --- | --- |
| Dataset A |  |  |  |  |
| 1 90.4 ± 2.9/94.4 ± 2.1 | 86.6 ± 5.7/92.1 ± 3.9 | 92.5 ± 1.6/96.0 ± 0.9 | 87.6 ± 6.5/92.5 ± 4.7 | 81.9 ± 13.9/84.0 ± 14.6 |
| 3 95.1 ± 1.1/97.4 ± 0.6 | 93.3 ± 1.9/96.4 ± 1.2 | 94.7 ± 0.8/97.2 ± 0.5 | 92.5 ± 0.9/96.1 ± 0.5 | 92.7 ± 2.5/95.1 ± 2.7 |
| 5 95.8 ± 0.7/97.8 ± 0.4 | 94.2 ± 1.7/97.0 ± 0.9 | 95.6 ± 0.6/97.7 ± 0.4 | 93.0 ± 0.8/96.3 ± 0.4 | 96.2 ± 1.2/97.9 ± 0.7 |
| 7 95.5 ± 1.4/97.6 ± 0.8 | 94.4 ± 2.1/97.0 ± 1.2 | 95.7 ± 0.7/97.8 ± 0.4 | 93.3 ± 1.2/96.5 ± 0.7 | 96.6 ± 1.7/98.2 ± 1.0 |
| 10 96.5 ± 1.1/98.2 ± 0.6 | 95.9 ± 0.9/97.9 ± 0.5 | 96.0 ± 0.9/97.9 ± 0.5 | 93.7 ± 0.6/96.7 ± 0.3 | 97.1 ± 0.3/98.5 ± 0.2 |
| Full 97.9 ± 0.1/99.0 ± 0.0 | 98.0 ± 0.1/99.0 ± 0.0 | 97.4 ± 0.1/98.7 ± 0.0 | 94.7 ± 1.3/97.2 ± 0.7 | – |
| Dataset B |  |  |  |  |
| 1 63.0 ± 12.0/73.1 ± 11.4 | 62.3 ± 17.0/72.7 ± 16.6 | 63.4 ± 9.4/74.0 ± 8.6 | 60.8 ± 21.4/70.8 ± 20.0 | 80.7 ± 2.5/87.0 ± 1.7 |
| 3 78.6 ± 5.2/86.4 ± 4.0 | 78.5 ± 4.2/86.8 ± 2.9 | 77.8 ± 3.3/86.3 ± 2.3 | 74.0 ± 3.8/83.5 ± 3.0 | 84.8 ± 2.7/89.5 ± 2.6 |
| 5 80.1 ± 6.6/87.4 ± 4.9 | 80.0 ± 5.6/87.5 ± 4.3 | 80.2 ± 3.5/88.0 ± 2.5 | 76.4 ± 4.3/85.2 ± 3.4 | 86.1 ± 3.6/90.4 ± 3.3 |
| 7 83.4 ± 2.5/90.0 ± 1.7 | 82.5 ± 1.5/89.5 ± 1.0 | 82.1 ± 1.2/89.3 ± 0.9 | 77.1 ± 4.1/85.7 ± 3.3 | 86.5 ± 2.8/90.6 ± 2.7 |
| 10 85.0 ± 3.4/91.1 ± 2.3 | 83.8 ± 1.1/90.4 ± 0.7 | 84.2 ± 1.0/90.7 ± 0.7 | 79.3 ± 2.7/87.4 ± 2.0 | 86.3 ± 3.1/90.4 ± 3.0 |
| Full 95.3 ± 0.1/97.2 ± 0.1 | 94.7 ± 0.0/96.9 ± 0.0 | 91.6 ± 0.2/95.2 ± 0.1 | 86.0 ± 4.5/91.8 ± 2.8 | – |

## PDF Page 010

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 6. Comparison of the proposed method with a full-data VFM/VLM upper bound (MFuser) on concrete IoU.
Note: The proposed method uses 𝑆= 10, with 𝑁= 2 on Dataset A and 𝑁= 4 on Dataset B. Bars are annotated with the number of labeled images used.

Table 3
Comparison of final classifiers on identical frozen DINOv2 mask-pooled features (mIoU/F1, %).
 𝑆
K-means
RF
kNN
SVM
Proposed†
 
 Dataset A
 1
55.4 ± 35.1/59.1 ± 37.0
22.0 ± 36.4/23.3 ± 38.9
7.2 ± 12.4/7.7 ± 13.3
22.2 ± 36.2/23.8 ± 39.3
81.9 ± 13.9/84.0 ± 14.6 
 3
80.5 ± 11.4/84.7 ± 12.7
23.9 ± 9.5/24.4 ± 9.7
66.8 ± 16.8/68.6 ± 17.3
65.2 ± 25.4/66.6 ± 25.9
92.7 ± 2.5/95.1 ± 2.7 
 5
77.7 ± 18.2/83.0 ± 19.1
73.7 ± 8.5/75.4 ± 8.8
91.4 ± 5.5/93.3 ± 5.7
95.3 ± 2.8/96.8 ± 2.8
96.2 ± 1.2/97.9 ± 0.7 
 7
76.3 ± 27.4/80.5 ± 29.0
72.8 ± 4.6/74.3 ± 4.7
94.6 ± 2.1/96.5 ± 2.0
94.8 ± 4.2/96.3 ± 4.1
96.6 ± 1.7/98.2 ± 1.0 
 10
89.2 ± 1.8/94.0 ± 1.0
81.1 ± 7.5/82.8 ± 7.6
95.4 ± 1.0/97.2 ± 0.8
96.5 ± 0.3/98.0 ± 0.3
97.1 ± 0.3/98.5 ± 0.2 
 Dataset B
 1
26.2 ± 25.5/32.5 ± 28.6
76.0 ± 5.1/83.8 ± 4.1
77.6 ± 6.2/85.1 ± 4.4
56.7 ± 32.3/62.4 ± 35.7
80.7 ± 2.5/87.0 ± 1.7 
 3
46.7 ± 24.2/53.6 ± 22.6
77.0 ± 3.8/82.9 ± 2.7
78.9 ± 4.0/84.9 ± 2.4
71.0 ± 6.9/76.7 ± 7.5
84.8 ± 2.7/89.5 ± 2.6 
 5
53.2 ± 25.3/59.3 ± 23.5
81.7 ± 4.3/86.2 ± 4.1
83.3 ± 3.2/87.9 ± 3.2
78.3 ± 4.4/82.7 ± 4.3
86.1 ± 3.6/90.4 ± 3.3 
 7
52.5 ± 22.5/59.1 ± 20.7
81.3 ± 3.0/85.8 ± 2.8
83.0 ± 4.0/87.6 ± 3.8
78.0 ± 1.3/82.4 ± 1.4
86.5 ± 2.8/90.6 ± 2.7 
 10
34.3 ± 22.8/41.6 ± 21.3
81.2 ± 2.5/85.7 ± 2.3
84.5 ± 2.9/88.8 ± 2.8
81.4 ± 4.0/85.5 ± 4.0
86.3 ± 3.1/90.4 ± 3.0 

Note: Values are mean ± std over five runs (seeds 1000–1004). All methods share the same SAM-and-DINOv2 feature extraction stage, computed 
once and reused, so that only the final classifier differs. Proposed† denotes the proposed residual MLP with the frozen ViT-G/14 backbone and 
a fixed classifier depth, 𝑁= 2 on Dataset A and 𝑁= 4 on Dataset B. For each row, the best result among the compared methods is shown in 
bold.

the same test set and the same concrete IoU metric as for the other 
entries. The results are shown in Fig. 6. MFuser achieves concrete 
IoU values of 96.9% and 94.8% on Datasets A and B, respectively. 
These results are consistent with the full-data upper bounds of the 
supervised baselines reported in Table 2 and confirm that the ceiling is 
well defined rather than specific to one architecture. Although MFuser 
shares the same class of large-scale pretraining as the proposed method, 
it requires the entire training pool on Dataset B to attain this ceiling, 
whereas the proposed method achieves a concrete IoU value of 86.3% 
using only ten labeled images in a fully frozen pipeline. Therefore, on 
the heterogeneous Dataset B, the few-shot result remains approximately 
8.5 percentage points below the full-data ceiling while recovering 
approximately 91% of it with two orders of magnitude fewer labels. 
Further, on the homogeneous Dataset A, the few-shot result is already 
comparable to that of the full-data model. This indicates that the strong 
performance of the proposed method stems not from the pretraining 
alone, which is shared by MFuser, but from the manner in which the 
pretrained features are exploited under limited supervision.

4.5. Comparison with alternative classifiers

Table 3 compares the final classifier of the proposed pipeline against 
four alternative classifiers: 𝑘-means, RF, kNN, and an SVM. For all 

methods, the frozen DINOv2 mask-pooled features extraction stage is 
identical, computed once and reused; thus, only the final classifier 
differs. Note that ‘‘Proposed†’’ denotes the proposed residual MLP with 
the frozen ViT-G/14 backbone and the dataset-appropriate fixed depth, 
which is 𝑁= 2 and 4 on Datasets A and B, respectively. All results in 
the table are presented as macro mIoU/F1 values, which are reported 
as mean ± std values over five runs; the best result in each row is 
formatted in bold.

The proposed residual MLP consistently outperforms the four al-
ternative classifiers for every support size and on both datasets. The 
alternative classifiers are particularly weak in the low-shot regime. 
For 𝑆= 1 on Dataset A, kNN and RF achieve mIoU values of 7.2% 
and 22.0%, respectively, and the SVM attains an mIoU of 22.2% with 
a very large run-to-run variance of ±36.2. In contrast, the proposed 
residual MLP achieves an mIoU of 81.9% under the same condition. 
Notably, 𝑘-means, which relies on unsupervised clustering, is the most 
unstable overall, with its mIoU dropping to 34.3% ± 22.8 for 𝑆= 10 on 
Dataset B. With increasing support size, the performances of kNN and 
the SVM gradually improve; however, they continue to fall short of the 
proposed residual MLP on both datasets. For 𝑆= 10 on Dataset B, the 
proposed method achieves an mIoU of 86.3% against 84.5% for kNN, 
the best-performing alternative. Further, for 𝑆= 10 on Dataset A, the 

10 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| 𝑆 | K-means | RF | kNN | SVM | Proposed† |
| --- | --- | --- | --- | --- | --- |
| Dataset A |  |  |  |  |  |
| 1 | 55.4 ± 35.1/59.1 ± 37.0 | 22.0 ± 36.4/23.3 ± 38.9 | 7.2 ± 12.4/7.7 ± 13.3 | 22.2 ± 36.2/23.8 ± 39.3 | 81.9 ± 13.9/84.0 ± 14.6 |
| 3 | 80.5 ± 11.4/84.7 ± 12.7 | 23.9 ± 9.5/24.4 ± 9.7 | 66.8 ± 16.8/68.6 ± 17.3 | 65.2 ± 25.4/66.6 ± 25.9 | 92.7 ± 2.5/95.1 ± 2.7 |
| 5 | 77.7 ± 18.2/83.0 ± 19.1 | 73.7 ± 8.5/75.4 ± 8.8 | 91.4 ± 5.5/93.3 ± 5.7 | 95.3 ± 2.8/96.8 ± 2.8 | 96.2 ± 1.2/97.9 ± 0.7 |
| 7 | 76.3 ± 27.4/80.5 ± 29.0 | 72.8 ± 4.6/74.3 ± 4.7 | 94.6 ± 2.1/96.5 ± 2.0 | 94.8 ± 4.2/96.3 ± 4.1 | 96.6 ± 1.7/98.2 ± 1.0 |
| 10 | 89.2 ± 1.8/94.0 ± 1.0 | 81.1 ± 7.5/82.8 ± 7.6 | 95.4 ± 1.0/97.2 ± 0.8 | 96.5 ± 0.3/98.0 ± 0.3 | 97.1 ± 0.3/98.5 ± 0.2 |
| Dataset B |  |  |  |  |  |
| 1 | 26.2 ± 25.5/32.5 ± 28.6 | 76.0 ± 5.1/83.8 ± 4.1 | 77.6 ± 6.2/85.1 ± 4.4 | 56.7 ± 32.3/62.4 ± 35.7 | 80.7 ± 2.5/87.0 ± 1.7 |
| 3 | 46.7 ± 24.2/53.6 ± 22.6 | 77.0 ± 3.8/82.9 ± 2.7 | 78.9 ± 4.0/84.9 ± 2.4 | 71.0 ± 6.9/76.7 ± 7.5 | 84.8 ± 2.7/89.5 ± 2.6 |
| 5 | 53.2 ± 25.3/59.3 ± 23.5 | 81.7 ± 4.3/86.2 ± 4.1 | 83.3 ± 3.2/87.9 ± 3.2 | 78.3 ± 4.4/82.7 ± 4.3 | 86.1 ± 3.6/90.4 ± 3.3 |
| 7 | 52.5 ± 22.5/59.1 ± 20.7 | 81.3 ± 3.0/85.8 ± 2.8 | 83.0 ± 4.0/87.6 ± 3.8 | 78.0 ± 1.3/82.4 ± 1.4 | 86.5 ± 2.8/90.6 ± 2.7 |
| 10 | 34.3 ± 22.8/41.6 ± 21.3 | 81.2 ± 2.5/85.7 ± 2.3 | 84.5 ± 2.9/88.8 ± 2.8 | 81.4 ± 4.0/85.5 ± 4.0 | 86.3 ± 3.1/90.4 ± 3.0 |

## PDF Page 011

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Table 4
Comparison with few-shot segmentation baselines under the same support and evaluation protocol (mIoU/F1, %). 
 𝑆
HSNet
BAM
AdaptiveFSS
VisualPromptGFSS
Proposed†
 
 Dataset A
 1
92.1 ± 0.7/95.9 ± 0.4
81.2 ± 8.5/88.3 ± 6.9
79.5 ± 7.3/87.7 ± 5.2
74.1 ± 16.6/82.8 ± 14.0
81.9 ± 13.9/84.0 ± 14.6 
 3
92.8 ± 0.6/96.2 ± 0.4
84.5 ± 4.2/89.8 ± 3.5
85.6 ± 5.3/92.0 ± 3.3
64.2 ± 15.7/74.9 ± 12.5
92.7 ± 2.5/95.1 ± 2.7 
 5
92.7 ± 0.7/96.2 ± 0.4
88.7 ± 3.3/93.3 ± 2.4
90.0 ± 0.9/94.7 ± 0.5
64.8 ± 21.5/75.1 ± 18.9
96.2 ± 1.2/97.9 ± 0.7 
 7
93.2 ± 0.6/96.5 ± 0.3
86.6 ± 4.7/91.8 ± 3.6
91.6 ± 0.8/95.6 ± 0.5
60.2 ± 9.1/72.0 ± 8.4
96.6 ± 1.7/98.2 ± 1.0 
 10
93.7 ± 0.7/96.7 ± 0.4
87.3 ± 4.4/92.4 ± 3.3
93.2 ± 0.6/96.5 ± 0.3
45.9 ± 27.7/56.1 ± 29.6
97.1 ± 0.3/98.5 ± 0.2 
 Dataset B
 1
81.8 ± 2.8/89.5 ± 1.8
56.3 ± 17.2/66.6 ± 17.9
59.6 ± 14.4/70.6 ± 14.3
54.1 ± 16.5/66.6 ± 14.8
80.7 ± 2.5/87.0 ± 1.7 
 3
81.9 ± 2.4/89.6 ± 1.4
39.2 ± 19.4/48.7 ± 20.2
71.4 ± 6.1/81.5 ± 4.6
32.3 ± 17.3/41.9 ± 20.0
84.8 ± 2.7/89.5 ± 2.6 
 5
83.2 ± 2.2/90.4 ± 1.4
47.4 ± 11.1/58.2 ± 12.3
74.6 ± 5.9/83.7 ± 4.4
35.1 ± 11.2/45.9 ± 13.5
86.1 ± 3.6/90.4 ± 3.3 
 7
84.6 ± 1.1/91.2 ± 0.7
44.5 ± 10.1/55.0 ± 10.9
77.9 ± 4.9/86.5 ± 3.6
29.9 ± 12.4/39.3 ± 14.9
86.5 ± 2.8/90.6 ± 2.7 
 10
84.5 ± 1.8/91.1 ± 1.1
40.8 ± 12.3/51.1 ± 13.7
83.3 ± 2.0/90.1 ± 1.5
30.8 ± 9.0/40.9 ± 11.1
86.3 ± 3.1/90.4 ± 3.0 

Note: Values are mean ± std over five runs (seeds 1000–1004). All methods share the same 𝑆 support images and the same test set per run. 
Proposed† denotes the proposed method with the frozen ViT-G/14 backbone and a fixed classifier depth, 𝑁= 2 on Dataset A and 𝑁= 4 on 
Dataset B. The best result in each row is shown in bold.

proposed residual MLP attains an mIoU value of 97.1% against 96.5% 
for the SVM.

These results show that the choice of final classifier governs the 
performance even when the frozen features are identical. Under low-
shot conditions, the classical classifiers are unstable or fail to converge, 
whereas the lightweight residual MLP achieves stable training and high 
accuracy using only a few support images. Therefore, the residual MLP 
classifier is a key component facilitating the exploitation of frozen 
foundation-model features under limited supervision.

4.6. Comparison with few-shot segmentation methods

Table 4 reports the results of a comparison of the proposed method 
with four few-shot segmentation baselines for 𝑆∈{1, 3, 5, 7, 10}, on 
both datasets. All methods share the same 𝑆 support images and the 
same test set in each run. The proposed method uses the frozen ViT-
G/14 backbone. The classifier depth is fixed to 𝑁
= 2 and 4 on 
Datasets A and B, respectively.

On Dataset A, HSNet is the strongest-performing method in the 
extremely low-shot regime. For 𝑆= 1, HSNet achieves an mIoU value 
of 92.1%, surpassing that of the proposed method at 81.9%. At 𝑆= 3, 
the HSNet mIoU value remains marginally higher at 92.8% against 
92.7%. However, from 𝑆= 5 upward, the proposed method surpasses 
all baselines and attains an mIoU of 97.1% at 𝑆= 10; in contrast, the 
values for HSNet and AdaptiveFSS are 93.7% and 93.2%, respectively, 
under the same conditions. A similar trend holds on Dataset B. For 𝑆=
1, the HSNet mIoU value is marginally higher at 81.8% than that of the 
proposed method at 80.7%; however, from 𝑆= 3 upward, the proposed 
method outperforms all baselines and attains the best mIoU of 86.3% 
at 𝑆= 10. Therefore, the proposed method is competitive with HSNet 
on Dataset B in the one-shot setting and achieves the best performance 
on both datasets once sufficient support images are available.

Clear differences among the baselines are apparent. HSNet is the 
most stable baseline, with small standard deviations across all support 
sizes. Notably, no collapse is observed under any shot condition in these 
experiments. AdaptiveFSS improves steadily with increasing support 
size, reaching 83.3% for 𝑆= 10 on Dataset B. BAM, in contrast, is 
sensitive to the support selection, with large standard deviations being 
apparent in the low-shot regime. For example, an mIoU value of 39.2% 
± 19.4 is obtained for 𝑆= 3 on Dataset B. Finally, VisualPromptGFSS 
is the weakest-performing method for this concrete segmentation task; 
its mIoU values remain in the low thirties across Dataset B and drop to 
45.9% ± 27.7 for 𝑆= 10 on Dataset A.
In summary, the existing few-shot segmentation methods are highly 
sensitive to the shot condition and dataset characteristics, and this 
sensitivity yields unstable performance when they are applied to UAV-
based exterior wall inspection. Thus, the proposed method achieves the 
best performance for 𝑆= 10 on both datasets and improves consistently 
with increasing support size. These results demonstrate the robustness 
of the proposed approach and its suitability for practical deployment.

4.7. Qualitative analysis

Qualitative experiments are conducted to analyze the optimal pa-
rameter configuration of the proposed N-block residual MLP classifier 
by independently varying the number of residual blocks 𝑁 and support 
shots 𝑆.

Fig. 7 shows the representative segmentation results when the sup-
port shot count 𝑆 was varied to 1, 3, 5, 7, and 10 using a fixed 4-block 
classifier. In all qualitative comparison figures, the first row shows a 
representative scene from Dataset A with a simple and uniform material 
distribution, while rows 2–4 show representative scenes from Dataset 
B with complex exterior wall environments wherein heterogeneous 
materials such as balconies, windows, and metal panels coexist. On 
Dataset A, under 𝑆= 1, non-concrete regions are occasionally misclas-
sified as concrete regions. As 𝑆 increases, the classifier progressively 
refines its concrete–non-concrete decision boundary, and at 𝑆= 10, 
the segmentation result most closely corresponds to the ground truth. 
On Dataset B, for 𝑆= 1, 3, 5, 7, over- and under-detection of concrete 
regions occurs repeatedly. This behavior arises from the inability of the 
classifier to distinguish heterogeneous materials from concrete under 
low-shot conditions, preventing stable decision boundary formation. At 
𝑆= 10, these instabilities are considerably reduced, yielding segmen-
tation results that most closely correspond to the ground truth, notably 
in terms of suppressing non-concrete regions and more accurately 
delineating concrete surface areas.

Fig. 8 shows representative segmentation results when the residual 
block count 𝑁 is varied to 1, 2, 3, 4 with the support shot count 
fixed at 𝑆= 10. On Dataset A, concrete regions are captured under 
𝑁= 1, 2, 3, but imprecision remains in detecting non-concrete objects 
such as floor areas. At 𝑁= 4, non-concrete embedded objects are 
most effectively suppressed. On Dataset B, the performance difference 
with respect to block count is more pronounced. Under 𝑁= 1, 2, 3, 
inconsistent detections are observed in regions where concrete surfaces 
exhibit diverse color appearances and painting patterns. At 𝑁= 4, con-
crete regions are consistently extracted even in complex environments, 
with more accurate boundary delineation. Combining the visual results 
from both analyses, the 𝑆= 10 and 𝑁= 4 configuration yields the 
most stable and precise segmentation across both simple and complex 
scenarios. This indicates that decision boundaries in complex material 
environments are effectively learned when network depth and shot 
count simultaneously increase.

Fig. 9 shows a qualitative comparison between the proposed method 
and four fully supervised baseline segmentation models under 𝑆=
10. On Dataset A, false detections caused by large windows and re-
flection on white concrete walls are generally observed. ConvNeXt-B, 
DeepLabv3+, and PoolFormer-M36 stably capture the major concrete 
regions, but exhibit false positives by misclassifying window reflection 

11 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| 𝑆 | HSNet | BAM | AdaptiveFSS | VisualPromptGFSS | Proposed† |
| --- | --- | --- | --- | --- | --- |
| Dataset A |  |  |  |  |  |
| 1 | 92.1 ± 0.7/95.9 ± 0.4 | 81.2 ± 8.5/88.3 ± 6.9 | 79.5 ± 7.3/87.7 ± 5.2 | 74.1 ± 16.6/82.8 ± 14.0 | 81.9 ± 13.9/84.0 ± 14.6 |
| 3 | 92.8 ± 0.6/96.2 ± 0.4 | 84.5 ± 4.2/89.8 ± 3.5 | 85.6 ± 5.3/92.0 ± 3.3 | 64.2 ± 15.7/74.9 ± 12.5 | 92.7 ± 2.5/95.1 ± 2.7 |
| 5 | 92.7 ± 0.7/96.2 ± 0.4 | 88.7 ± 3.3/93.3 ± 2.4 | 90.0 ± 0.9/94.7 ± 0.5 | 64.8 ± 21.5/75.1 ± 18.9 | 96.2 ± 1.2/97.9 ± 0.7 |
| 7 | 93.2 ± 0.6/96.5 ± 0.3 | 86.6 ± 4.7/91.8 ± 3.6 | 91.6 ± 0.8/95.6 ± 0.5 | 60.2 ± 9.1/72.0 ± 8.4 | 96.6 ± 1.7/98.2 ± 1.0 |
| 10 | 93.7 ± 0.7/96.7 ± 0.4 | 87.3 ± 4.4/92.4 ± 3.3 | 93.2 ± 0.6/96.5 ± 0.3 | 45.9 ± 27.7/56.1 ± 29.6 | 97.1 ± 0.3/98.5 ± 0.2 |
| Dataset B |  |  |  |  |  |
| 1 | 81.8 ± 2.8/89.5 ± 1.8 | 56.3 ± 17.2/66.6 ± 17.9 | 59.6 ± 14.4/70.6 ± 14.3 | 54.1 ± 16.5/66.6 ± 14.8 | 80.7 ± 2.5/87.0 ± 1.7 |
| 3 | 81.9 ± 2.4/89.6 ± 1.4 | 39.2 ± 19.4/48.7 ± 20.2 | 71.4 ± 6.1/81.5 ± 4.6 | 32.3 ± 17.3/41.9 ± 20.0 | 84.8 ± 2.7/89.5 ± 2.6 |
| 5 | 83.2 ± 2.2/90.4 ± 1.4 | 47.4 ± 11.1/58.2 ± 12.3 | 74.6 ± 5.9/83.7 ± 4.4 | 35.1 ± 11.2/45.9 ± 13.5 | 86.1 ± 3.6/90.4 ± 3.3 |
| 7 | 84.6 ± 1.1/91.2 ± 0.7 | 44.5 ± 10.1/55.0 ± 10.9 | 77.9 ± 4.9/86.5 ± 3.6 | 29.9 ± 12.4/39.3 ± 14.9 | 86.5 ± 2.8/90.6 ± 2.7 |
| 10 | 84.5 ± 1.8/91.1 ± 1.1 | 40.8 ± 12.3/51.1 ± 13.7 | 83.3 ± 2.0/90.1 ± 1.5 | 30.8 ± 9.0/40.9 ± 11.1 | 86.3 ± 3.1/90.4 ± 3.0 |

## PDF Page 012

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 7. Qualitative results of the proposed method under varying support shot conditions (𝑆∈{1, 3, 5, 7, 10}) with a fixed 4-block residual MLP classifier: (a) query 
image, (b) ground truth, (c) 𝑆=1, (d) 𝑆=3, (e) 𝑆=5, (f) 𝑆=7, and (g) 𝑆=10. Row 1: Dataset A. Rows 2–4: Dataset B.

Fig. 8. Qualitative results of the proposed method under varying residual block configurations (𝑁∈{1, 2, 3, 4}) with a fixed support shot condition of 𝑆= 10: 
(a) query image, (b) ground truth, (c) 𝑁=1, (d) 𝑁=2, (e) 𝑁=3, and (f) 𝑁=4. Row 1: Dataset A; rows 2–4: Dataset B.

areas as concrete. SegFormer-B0 exhibits the most severe reflection-
induced errors, producing irregular predictions around window bound-
aries. Contrarily, the proposed method accurately identifies window 
and reflection regions as non-concrete, thereby reducing false posi-
tives and yielding results closest to the ground truth. On Dataset B, 
where training data are limited, performance differences among fully 
supervised models are less distinct. False detection patterns resulting 
from misclassifying concrete-similar-colored materials and background 
regions, such as the sky, balconies, and adjacent buildings as con-
crete, are observed across all models. Conversely, the proposed method 
consistently extracts concrete regions even in complex environments, 
with clear boundaries between heterogeneous materials and the highest 
morphological similarity to the ground truth.

Fig. 10 shows a qualitative comparison between alternative classi-
fiers and the proposed method under 𝑆= 10. On Dataset A, K-means, 
RF, and SVM fail to accurately detect the concrete regions, exhibiting 
false detection patterns that classify the majority of regions as non-
concrete. kNN captures concrete walls to a certain extent but produces 

additional false positives, notably by misclassifying floor regions as 
concrete. Conversely, the proposed method accurately distinguishes 
concrete from non-concrete regions, yielding results closest to the 
ground truth. On Dataset B, alternative classifiers detect concrete walls 
intermittently in complex backgrounds, with considerable performance 
variation across classifier types. K-means exhibits the lowest perfor-
mance, with minimal distinction between concrete and non-concrete. 
SVM achieves higher detection accuracy among the alternatives. In the 
third-row scenes, all classifiers struggle to accurately segment concrete 
surfaces with varying colors. In the fourth-row scenes, performance 
differences become more pronounced in environments with diverse 
concrete color variations, wherein K-means and RF are overly sensi-
tive to surface patterns, resulting in incorrect predictions within the 
vertically striped concrete region. Conversely, the proposed method 
produces the most stable and precise segmentation results across both 
datasets, demonstrating robustness to variations in color and material 
composition.

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 9. Qualitative comparison between the proposed method and fully supervised baselines at 𝑆= 10: (a) query image, (b) ground truth, (c) ConvNeXt-B, 
(d) DeepLabv3+, (e) PoolFormer-M36, (f) SegFormer-B0, (g) Proposed†. Row 1: Dataset A; rows 2–4: Dataset B.

Fig. 10. Qualitative comparison between the proposed method and alternative classifiers at 𝑆= 10: (a) query image, (b) ground truth, (c) K-means, (d) RF, 
(e) kNN, (f) SVM, (g) Proposed†. Row 1: Dataset A; rows 2–4: Dataset B.

Fig. 11 illustrates a qualitative comparison between four few-shot 
segmentation baselines and the proposed method under 𝑆= 10. For the 
scenes shown here, HSNet captures the overall extent of the concrete 
extent. However, on both datasets, it outputs coarse, imprecise bound-
aries between the concrete and non-concrete regions. This performance 
is consistent with the competitive but lower mIoU of HSNet relative to 
the proposed method for 𝑆= 10 (Table 4). On Dataset A, BAM, Adap-
tiveFSS, and VisualPromptGFSS capture the overall shape of simple 
concrete walls to some extent. However, boundaries between concrete 
and non-concrete regions are often unclear, particularly around win-
dows. On Dataset B, performance differences among baselines become 
more pronounced. BAM and AdaptiveFSS partially detect concrete 
regions but exhibit false positives and negatives at boundaries with 
heterogeneous materials (balcony frames and metal cladding). Visual-
PromptGFSS performs stably in simpler environments such as Dataset A 
but fails to reliably detect concrete regions in complex multi-material 
scenes such as Dataset B. Contrarily, the proposed method consistently 
and accurately extracts concrete regions across both datasets. Even in 
complex environments, boundaries with non-concrete objects are more 

clearly delineated, yielding the highest morphological similarity to the 
ground truth.

4.8. Downstream application: Crack detection

A central motivation for separating concrete surfaces prior to crack 
detection is that crack detectors trained on close-up concrete imagery 
tend to produce false positives when applied to UAV imagery, for which 
non-concrete structures such as window frames, glazing bars, railings, 
and building boundaries exhibit thin, elongated, crack-like patterns. 
This experiment quantifies whether the extraction of the concrete 
regions by the proposed method is beneficial as a pre-processing step 
to suppress such false positives.

The crack detector used here is MFuser [52], the same domain-
generalized VFM/VLM segmentation framework that was used previ-
ously as a full-data upper bound. Because MFuser is a general seg-
mentation framework rather than a dedicated crack detector, it must 
first be adapted to crack data. MFuser is first subjected to the training 
procedure described in the original work; then, it is fine-tuned on 

13 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 11. Qualitative comparison between the proposed method and few-shot segmentation methods at 𝑆= 10: (a) query image, (b) ground truth, (c) HSNet, 
(d) BAM, (e) AdaptiveFSS, (f) VisualPromptGFSS, (g) Proposed†. Row 1: Dataset A; rows 2–4: Dataset B.

Fig. 12. Typical crack images and their pixel-level masks.

a public concrete crack dataset that provides close-up crack images 
with pixel-level crack masks [53]. Representative images and masks 
from this dataset are shown in Fig. 12. This dataset comprises cropped 
concrete surfaces in which cracks are clearly annotated, thereby pro-
viding images of the close-up crack appearance needed to fine-tune the 
detector.

Although fine-tuning on the close-up crack dataset enables MFuser 
to localize cracks accurately on concrete surfaces, this dataset does 
not contain the non-concrete structures encountered in UAV inspection 
imagery. Therefore, when applied to full UAV images, the fine-tuned 
detector is prone to false positives on visually similar non-concrete 
structures. To quantify this effect and the benefit of concrete filtering, 
the fine-tuned MFuser is applied to 48 images containing cracks, which 
are selected from the WhiteBlock dataset, and evaluated at the full 
resolution of 4032 × 3024. Two settings are compared. The first is 
the crack detection result obtained with MFuser alone. In the second 
setting, the proposed method is applied to the same image to extract the 
concrete regions, retaining only the crack predictions that are within 
these regions; predictions outside the concrete regions are treated as 

Table 5
Crack-detection performance before and after filtering its predictions with the 
concrete regions extracted by the proposed method.
 Method
crack IoU
mIoU
F1
Precision
Recall 
 MFuser
1.8
49.3
3.5
7.0
77.8 
 MFuser + Proposed†
17.9
58.8
27.9
20.3
71.3 

Note: Proposed† denotes the proposed concrete-extraction method used to filter the 
crack predictions. Metrics are the foreground crack IoU, two-class mIoU, crack F1, 
precision, and recall (%), averaged over images. For each metric, the better value is 
shown in bold.

false positives and removed. To prevent valid cracks near concrete 
boundaries from being discarded, the extracted concrete mask is eroded 
by a small margin before filtering. The performance is measured using 
the following indexes: the foreground crack IoU, two-class mIoU, and 
crack F1, averaged over the 48 images.

As reported in Table 5, filtering the crack predictions with the 
extracted concrete regions improves the crack IoU from 1.8% to 17.9%, 
and the crack F1 from 3.5% to 27.9%, with the two-class mIoU increas-
ing from 49.3% to 58.8%. This improvement is driven by the removal 
of false positives from non-concrete structures. The precision increases 
from 7.0% to 20.3%, whereas the recall decreases only modestly from 
77.8% to 71.3%. In other words, the concrete filtering removes a large 
number of spurious detections while retaining most of the true cracks, 
so the large gain in precision is obtained at only a small cost in recall.

Fig. 13 shows qualitative results, where each row presents, from 
left to right, the input image, the ground-truth crack mask, the raw 
MFuser prediction, and the prediction after filtering with the extracted 
concrete regions. In the raw MFuser predictions in column (c), cracks 
are detected on the concrete surfaces but are accompanied by numerous 
false positives along window frames, glazing bars, and building edges, 
which share the thin and elongated appearance of cracks. After filtering 
with the extracted concrete regions in column (d), these non-concrete 
false positives are removed, while the cracks lying on the concrete 
surfaces are preserved. The low absolute crack IoU of the baseline 
reflects the difficulty of crack detection on full-resolution UAV imagery 
dominated by non-concrete content, and the substantial relative im-
provement obtained by concrete filtering confirms that the extracted 
regions provide direct and practical value. These results demonstrate 
that concrete surface extraction is not only accurate in itself but also 
beneficial for a downstream inspection task, where suppressing false 
detections on non-concrete structures is essential for reliable crack 
assessment.

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| Method | crack IoU | mIoU | F1 | Precision | Recall |
| --- | --- | --- | --- | --- | --- |
| MFuser | 1.8 | 49.3 | 3.5 | 7.0 | 77.8 |
| MFuser + Proposed† | 17.9 | 58.8 | 27.9 | 20.3 | 71.3 |

## PDF Page 015

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 13. Qualitative crack-detection results on the WhiteBlock dataset.

5. Discussion

This paper presented a pipeline that leverages SAM and DINOv2 
in a frozen state to perform mask-level concrete classification. The 
experimental results demonstrate strong label-efficient segmentation 
performance for UAV-based exterior wall inspection scenarios, even 
without fine-tuning the foundation models on the construction do-
main. This indicates that the general visual representations learned 
by foundation models can be effectively transferred to material clas-
sification tasks. SAM automatically generates candidate masks aligned 
with structural boundaries of exterior walls without requiring labels. As 
the boundaries between concrete and non-concrete coincide with these 
mask boundaries, SAM is naturally suited to this application. DINOv2 
encodes each mask region into a compact feature vector that captures 
color, texture, and pattern information, enabling discrimination be-
tween heterogeneous materials without additional domain adaptation. 
In contrast to fully supervised approaches, which originally require 
large-scale labeled data and retraining for each new inspection site, 
the proposed method only requires training a lightweight classifier 
on limited support samples. This enables rapid deployment across 
new sites and highlights the practical applicability of the method in 
UAV-based inspection across diverse buildings and environments.

The sampling efficiency of the proposed method varies with the 
visual complexity of the dataset in two distinct aspects. Relative to 
the matched-supervision baselines, the proposed method is most label-
efficient precisely in the most challenging scene: on the heterogeneous 
Dataset B, it outperforms every matched-supervision baseline across 
all support sizes, with the largest margin in the low-shot regime. In 
contrast, on the homogeneous Dataset A, the baselines are already 
near saturation with very few labels. Therefore, the proposed method 
exhibits an advantage only from 𝑆
=
5 upward. From an abso-
lute perspective, however, the accuracy attainable on the complex 
Dataset B continues to increase with additional support and requires 
approximately ten shots to reach a stable, practically detectable level. 
In contrast, the simple Dataset A is essentially saturated with only 
a few shots. When viewed in isolation, the sample requirements in 
complex environments may appear to limit the practicality of few-shot 
learning. However, existing few-shot segmentation methods also fail to 
achieve an accuracy approaching 90% across 𝑆= 1, 3, 5, 7 conditions 
on Dataset B, indicating that this originates not from a limitation 
specific to the proposed method but from the inherent difficulty of 
the domain itself: complex building exterior wall environments with 
diverse mixed materials. To ensure stable performance at a practically 
detectable level, sufficient support shots must be secured regardless 
of the methodology. From this perspective, 10 images are not an un-
reasonable requirement for field operators and represent a realistically 

manageable level for actual inspection sites. Using the SAM-based semi-
automated annotation tool developed in this paper, labeled images can 
be generated in approximately 2 min per image, resulting in a total 
annotation of approximately 20 min for 10 images. Compared to the 
tens of hours required to construct hundreds of labeled images for 
fully supervised learning, the proposed method achieves practically de-
tectable performance while reducing annotation cost at new inspection 
sites, demonstrating strong field applicability.

Beyond this sampling behavior, the experiments reveal a second 
complexity-dependent regularity: the optimal classifier depth is itself 
governed by the visual heterogeneity of the surface. Thus, while a 
shallow 2-block classifier is sufficient for the homogeneous Dataset A, 
a deeper 4-block classifier is required for the heterogeneous, multi-
material Dataset B. This indicates that the representational capacity 
allocated to the trainable classifier should be matched to the scene 
complexity rather than fixed a priori. On the homogeneous Dataset A, 
the proposed method quickly reaches near-ceiling accuracy; however, 
on the heterogeneous Dataset B, it remains below the full-data upper 
bound for every support size and exhibits the lowest accuracy in the 
low-shot regime. The primary causes are as follows: Dataset B contains 
materials visually similar to concrete, such as gray metal panels, cement 
finishes, and concrete-colored balcony railings, which are distributed 
close to concrete feature vectors in the DINOv2 feature space. Under 
low-shot conditions, the classifier lacks sufficient information to accu-
rately distinguish these similar materials, resulting in unstable decision 
boundary formation and over- and under-detection. As support shots 
increase, the classifier learns more representative concrete features 
across variations in color, texture, and surface patterns, progressively 
refining the decision boundary. Under low-shot conditions, the concrete 
representations learned by the classifier do not adequately capture the 
full data diversity, resulting in degraded generalization performance. 
This limitation is particularly pronounced in environments such as 
Dataset B, where concrete surface color and texture vary considerably 
even within a similar building, making it difficult to capture such intra-
class variability with only a few support shots. In such cases, covering 
this internal variance with limited support shots alone presents a 
fundamental challenge to robust generalization. This limitation may be 
partially mitigated via more diverse support image selection or data 
augmentation of labeled samples.

Fig. 14 examines the sensitivity of the proposed method to five 
SAM automatic-mask-generation hyperparameters, where each is swept 
around its default value while the others are held fixed. The macro 
mIoU at 𝑆= 10 is reported. As shown in Fig. 14(a), the method is 
robust to the predicted IoU threshold, which varies by less than 0.3 
percentage points across the swept range on both datasets. In contrast, 
differences between the datasets are apparent for the stability score 
threshold shown in Fig. 14(b). This threshold has a stronger effect on 

15 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 14. Sensitivity of the proposed method to five SAM automatic-mask-generation hyperparameters: (a) predicted IoU threshold, (b) stability score threshold, 
(c) box NMS threshold, (d) minimum area ratio, and (e) points per side.
Note: Each parameter is swept while the others are held at their default values, indicated by the dashed line and the star marker. Results are macro mIoU as 
mean±std over five runs at 𝑆= 10.

Fig. 15. Annotation-circularity check: (a) Dataset A and (b) Dataset B.
Note: Each point is the per-image IoU of the identical frozen predictions scored against SAM-derived ground truth (𝑥-axis) versus independent manual ground 
truth (𝑦-axis).

the heterogeneous Dataset B: increasing it from 0.95 to 0.97 lowers the 
mIoU value from 86.3 to 80.1 percent. Fig. 14(c) shows that raising 
the box NMS threshold from 0.3 to 0.7 increases the mIoU value on 
Dataset B by approximately 1.5 percentage points, from 85.4 to 86.9 
percent; however, the Dataset-A value remains essentially unchanged. 
Note that the run-to-run standard deviation at the default value of 0.5 
reaches ±3.1 percentage points, which already encompasses this 1.5-
point change; therefore, the difference is not statistically significant, 
and the standard SAM default of 0.5 is retained. With regard to the 
minimum area ratio, Fig. 14(d) shows that increasing this hyperparam-
eter from 0.01 to 0.02 lowers the mIoU value on Dataset B from 86.3 
to 82.9 percent. The two sensitive parameters share the same source 
of their sensitivity; that is, discarding smaller and lower-confidence 
masks removes valid small concrete regions from the complex scenes 
of Dataset B but leaves the uniform Dataset A unaffected. Finally, Fig. 
14(e) reports the macro IoU sensitivity to the points-per-side density of 

the SAM point grid. On Dataset A, the highest mIoU is obtained for the 
default 32 × 32 grid, whereas on Dataset B, a coarser 24 × 24 grid yields 
a marginally higher mIoU than the default. However, this difference 
lies entirely within the run-to-run standard deviation, as the error bars 
of the two settings overlap; therefore, it is not statistically significant. 
Because the 32 × 32 grid is the best or statistically equivalent setting 
on both datasets and corresponds to the standard SAM default, it is 
retained throughout this paper, rather than being tuned per dataset. 
Overall, the performance does not rely on a single finely tuned configu-
ration, and the observed sensitivity follows an interpretable pattern that 
depends on the scene heterogeneity rather than arbitrary parameter 
choices.

As both the ground truth of the proposed method and the candidate 
masks are derived from the SAM, it is necessary to exclude the possi-
bility that the reported IoU reflects the structural agreement between 
the two boundaries, rather than the classification performance. To 

16 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
S. Shim et al.

Automation in Construction 191 (2026) 107162 

Fig. 16. Under-segmentation cases of SAM on Dataset B: (a) query image, (b) SAM candidate masks, (c) ground truth, (d) proposed prediction.

Table 6
End-to-end inference time and candidate-mask counts per image.
 
Dataset A
Dataset B 
 Inference time (s)
 SAM automatic mask generation
13.04
13.01
 
 DINOv2 feature extraction
0.57
1.35
 
 Standardization + filtering
0.53
1.04
 
 Residual MLP classifier
0.001
0.002
 
 Image load + mask composition
0.12
0.33
 
 End-to-end total
14.27
15.72
 
 Candidate masks (count)
 Pre-filter
28.2
54.2
 
 Post-filter
9.7
25.8
 

Note: All values are measured on a single NVIDIA RTX A6000 with SAM ViT-H and 
DINOv2 ViT-G/14. Time values are in seconds and mask counts are averages, both over 
13 sampled test images per dataset.

accomplish this, the identical predictions were fixed and re-scored after 
replacing only the ground truth. For each dataset, 30 images were 
randomly sampled from the test set. The predictions of the proposed 
method were generated once and frozen; then, they were scored against 
the SAM-derived ground truth and against an independent manual 
ground truth drawn from the raw images alone without the use of the 
SAM. As shown in Fig. 15, the per-image IoU under the two ground 
truths is on the 𝑦= 𝑥 line. The differences in image-averaged mIoU 
are +0.01% and +0.45% on Datasets A and B, respectively, and the per-
image difference is 1.4% at most. The two ground truths exhibit an 
IoU of 0.99, indicating that the boundaries drawn without access to the 
SAM are almost identical to the SAM-derived ground truth. Moreover, 
the mask-level classification accuracy is almost identical under both 
ground truths, at 98.7% on Dataset A and 96.6% on Dataset B. These 

results show that the reported IoU reflects classification performance 
rather than the manner in which the ground truth is generated.

Table 6 reports the end-to-end inference time per image together 
with the candidate-mask counts before and after filtering. The runtime 
is dominated almost entirely by the frozen foundation models: SAM 
automatic mask generation accounts for  91% and 83% of the per-
image time on Datasets A and  B, respectively, with DINOv2 feature 
extraction occupying most of the remainder. Executing the residual 
MLP classifier that constitutes the proposed contribution requires only 
0.002 s per image and is, therefore, negligible. The end-to-end time 
is 14.27 and 15.72 s per image on Datasets A and  B, respectively. 
In automatic mode, SAM produces 28.2 and 54.2 candidate masks per 
image on average on Datasets A and B, respectively, before filtering. 
After filtering, only 9.7 and 25.8 masks, respectively, are retained 
and passed to the classifier. Note that the larger number retained on 
Dataset B is consistent with its more heterogeneous, multi-material 
scenes.

For comparison, on the same GPU, the four few-shot baselines run 
their pure inference in 0.03 to 0.25 s per image; these runtimes are one 
to two orders of magnitude shorter than those of the proposed method. 
Note that this gap is structural rather than a limitation of the classifier. 
That is, the baselines perform a single lightweight segmentation for-
ward pass, whereas the proposed pipeline runs the SAM in automatic 
mode to generate and score tens of candidate masks per image via a 
much larger foundation model. However, concrete-surface extraction 
for building inspection is an offline analysis task rather than a real-time 
or embedded one, for which accuracy is more important than speed. 
This is because inaccurate segmentation can cause missed defects or 
incorrect maintenance decisions. Therefore, a per-image runtime on the 
order of seconds on a standard workstation GPU does not constrain 
the intended use. Notably, on more limited hardware, the runtime 
would increase in proportion to the dominant SAM stage; therefore, 

17 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

|  | Dataset A | Dataset B |
| --- | --- | --- |
| Inference time (s)<br>SAM automatic mask generation | 13.04 | 13.01 |
| DINOv2 feature extraction | 0.57 | 1.35 |
| Standardization + filtering<br>Residual MLP classifier | 0.53<br>0.001 | 1.04<br>0.002 |
| Image load + mask composition | 0.12 | 0.33 |
| End-to-end total | 14.27 | 15.72 |
| Candidate masks (count)<br>Pre-filter | 28.2 | 54.2 |
| Post-filter | 9.7 | 25.8 |

## PDF Page 018

```text
S. Shim et al.

substituting a lighter SAM variant is a direct method of keeping this 
runtime manageable.

The upper bound of the proposed method is set by the quality 
of the candidate masks generated by the SAM. Because the proposed 
method classifies and composes the masks produced by the SAM rather 
than predicting pixels directly, any error in the mask boundaries prop-
agates to the final result regardless of the classifier’s accuracy. The 
most consequential failure mode is undersegmentation, as illustrated 
in Fig. 16, in which a concrete region and an adjacent non-concrete 
element such as a window frame, balcony rail, or metal fixture are 
merged into one candidate mask. As shown in column (b), these merged 
masks straddle a true material boundary. Therefore, any single label 
assigned by the classifier is necessarily partly wrong, and the resulting 
error in column (d) coincides spatially with the merged mask rather 
than with a misclassification. Such undersegmentation occurs more 
frequently on the heterogeneous Dataset B, which comprises concrete 
and non-concrete materials that are visually similar and closely inter-
leaved. Moreover, this finding is consistent with the lower accuracy of 
Dataset B relative to the homogeneous Dataset A. This behavior is a 
property of the mask-generation stage rather than the classifier.

Beyond this dependence on mask quality, the proposed method has 
two more limitations. First, it assumes that the boundaries of concrete 
surfaces are sufficiently visually distinct for the SAM to separate them; 
this assumption may be increasingly flawed for scenes with ambigu-
ous boundaries or complex textures. Second, because the proposed 
approach uses a frozen SAM and DINOv2, its per-image inference cost 
is on the order of seconds, rendering it unsuitable for real-time or em-
bedded use. However, this performance limitation does not constrain 
the application of the proposed method to the offline inspection task 
of analyzing captured imagery. Note that the mask-quality limitation 
can be mitigated through the use of a finer or boundary-aware mask 
generator, and the inference cost could be reduced by adopting a lighter 
SAM variant.

From a practical deployment perspective, the most notable advan-
tage is labeling simplification. The SAM-based semi-automated annota-
tion tool developed in this paper is designed for immediate use by field 
engineers without specialized training, without reliance on professional 
annotators. Consequently, labeling can be performed directly in the 
field immediately after image acquisition, enabling model preparation 
to be completed on-site and minimizing disruption to the overall in-
spection workflow. Furthermore, the proposed method functions as a 
preprocessing module that links concrete surface extraction to subse-
quent inspection tasks. Once concrete regions are accurately identified, 
analyses such as crack detection, delamination detection, and surface 
damage assessment can be restricted to these regions, thereby im-
proving accuracy and efficiency. Hence, the proposed method serves 
as a standalone solution and core component of UAV-based building 
exterior wall inspection automation systems.

6. Conclusions

This paper presented a few-shot concrete surface extraction pipeline 
that resolves a critical unautomated bottleneck in UAV-based building 
inspection workflows: the separation of concrete regions from hetero-
geneous backgrounds prior to damage detection. Without this step, 
end-to-end automation of structural inspection, from image acquisition 
to defect localization, remains infeasible in real-world multi-material 
environments. The method reformulates pixel-level dense prediction as 
a mask-level binary classification problem, comprising a lightweight 
pipeline sequentially integrating SAM-based automatic mask genera-
tion, DINOv2-based mask-pooled feature extraction, and an N-block 
residual MLP classifier. SAM and DINOv2 are used in frozen states 
without fine-tuning, and only a lightweight classifier is trained on a few 
support shots; this approach enables adaptation to a new site without 
retraining of the foundation models.

Automation in Construction 191 (2026) 107162 

In experiments conducted on two real-world UAV datasets, param-
eter optimization identified the supporting-image number 𝑆= 10 as 
the representative configuration, with a dataset-appropriate classifier 
depth of 2 blocks for the homogeneous dataset and 4 blocks for the 
heterogeneous dataset. The proposed method achieved mIoU values 
of  97.1% and 86.3% for simple-material and complex multi-material 
environments, respectively, matching or exceeding supervised baselines 
trained under the same limited annotation budget and outperform-
ing state-of-the-art few-shot segmentation methods. These results were 
achieved while the method remained below the full-data upper bound 
that requires two orders of magnitude more labeled images. The find-
ings demonstrate that scalable automated inspection performance can 
be achieved with substantially reduced annotation cost, constituting a 
decisive advantage for large-scale building maintenance programs for 
which site-by-site dataset construction is impractical. Moreover, the 
performance of the proposed method improves consistently with the 
number of support shots, which confirms its operational reliability for 
practical deployment in automated inspection workflows.

By incorporating accurate, site-adaptive concrete-region extraction 
as a preprocessing module, the proposed method directly enables down-
stream automation of crack detection, delamination assessment, and 
surface damage quantification within end-to-end UAV-based inspec-
tion pipelines. In the experiment, restricting the crack detector to the 
extracted concrete regions raised the crack F1 score from 3.5% to 
27.9% on full-resolution UAV imagery by suppressing false positives 
on non-concrete structures; this result confirms the practical value of 
the extraction step. Future generalization of the proposed approach is 
expected to be applied to diverse robotic platforms, including UGVs 
and wall-climbing robots, as well as civil infrastructure such as bridges 
and tunnels. Thus, the proposed method will contribute to the broader 
goal of scalable, fully automated structural-condition assessment across 
diverse construction and maintenance environments.

CRediT authorship contribution statement

Seungbo Shim: Writing – review & editing, Writing – original 
draft, Validation, Software, Methodology, Investigation, Formal anal-
ysis, Data curation, Conceptualization. Yeongjin Kim: Software, Fund-
ing acquisition. Hyeongmo Park: Resources, Data curation.

Declaration of competing interest

The authors declare that they have no known competing finan-
cial interests or personal relationships that could have appeared to 
influence the work reported in this paper.

Acknowledgments

This work was supported by the Korea Agency for Infrastructure 
Technology Advancement (KAIA) grant funded by the Ministry of Land, 
Infrastructure and Transport (Grant RS-2025-02315537).

Data availability

Data will be made available on request.

References

[1] Y.J. Cha, W. Choi, O. Büyüköztürk, Deep learning-based crack damage detection 

using convolutional neural networks, Comput.-Aided Civ. Infrastruct. Eng. 32 (5) 
(2017) 361–378, http://dx.doi.org/10.1111/mice.12263.
[2] J. Seo, L. Duque, J. Wacker, Drone-enabled bridge inspection methodology and 

application, Autom. Constr. 94 (2018) 112–126, http://dx.doi.org/10.1016/j.
autcon.2018.06.006.
[3] T. Omar, M.L. Nehdi, Remote sensing of concrete bridge decks using unmanned 

aerial vehicle infrared thermography, Autom. Constr. 83 (2017) 360–371, http:
//dx.doi.org/10.1016/j.autcon.2017.06.024.

18 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
S. Shim et al.

[4] Y. Ham, K.K. Han, J.J. Lin, M. Golparvar-Fard, Visual monitoring of civil 

infrastructure systems via camera-equipped unmanned aerial vehicles (UAVs): 
a review of related works, Vis. Eng. 4 (1) (2016) 1, http://dx.doi.org/10.1186/
s40327-015-0029-z.
[5] D. Kang, S.S. Benipal, D.L. Gopal, Y.J. Cha, Hybrid pixel-level concrete crack seg-

mentation and quantification across complex backgrounds using deep learning, 
Autom. Constr. 118 (2020) 103291, http://dx.doi.org/10.1016/j.autcon.2020.
103291.
[6] K. Lee, S. Lee, H.Y. Kim, Bounding-box object augmentation with random 

transformations for automated defect detection in residential building facades, 
Autom. Constr. 135 (2022) 104138, http://dx.doi.org/10.1016/j.autcon.2021.
104138.
[7] K. Chen, G. Reichard, X. Xu, A. Akanmu, Automated crack segmentation in close-

range building facade inspection images using deep learning techniques, J. Build. 
Eng. 43 (2021) 102913, http://dx.doi.org/10.1016/j.jobe.2021.102913.
[8] F. Forest, H. Porta, D. Tuia, O. Fink, From classification to segmentation with 

explainable AI: A study on crack detection and growth monitoring, Autom. 
Constr. 165 (2024) 105497, http://dx.doi.org/10.1016/j.autcon.2024.105497.
[9] S. Shim, Self-supervised domain adaptive approach for extrapolated crack 

segmentation with fine-tuned inpainting generative model, Comput.-Aided Civ. 
Infrastruct. Eng. 40 (21) (2025) 3333–3358, http://dx.doi.org/10.1111/mice.
13517.
[10] M. Alipour, D.K. Harris, Increasing the robustness of material-specific deep 

learning models for crack detection across different materials, Eng. Struct. 206 
(2020) 110157, http://dx.doi.org/10.1016/j.engstruct.2019.110157.
[11] S. Shim, Self-training approach for crack detection using synthesized crack 

images based on conditional generative adversarial network, Comput.-Aided 
Civ. Infrastruct. Eng. 39 (7) (2024) 1019–1041, http://dx.doi.org/10.1111/mice.
13119.
[12] K. Wang, J.H. Liew, Y. Zou, D. Zhou, J. Feng, PANet: Few-shot image semantic 

segmentation with prototype alignment, in: IEEE/CVF International Conference 
on Computer Vision, IEEE, Seoul, Korea, 2019, pp. 9197–9206, http://dx.doi.
org/10.1109/ICCV.2019.00929.
[13] M. Oquab, T. Darcet, T. Moutakanni, H.V. Vo, M. Szafraniec, V. Khalidov, 

P. Fernandez, D. Haziza, F. Massa, A. El-Nouby, M. Assran, N. Ballas, W. 
Galuba, R. Howes, P.Y. Huang, S.W. Li, I. Misra, M. Rabbat, V. Sharma, G. 
Synnaeve, H. Xu, H. Jegou, J. Mairal, P. Labatut, A. Joulin, DINOv2: Learning 
robust visual features without supervision, Trans. Mach. Learn. Res. (2024) 
http://dx.doi.org/10.48550/arXiv.2304.07193.
[14] A. Kirillov, E. Mintun, N. Ravi, H. Mao, C. Rolland, L. Gustafson, T. Xiao, 

S. Whitehead, A.C. Berg, W.Y. Lo, P. Dollar, R. Girshick, Segment anything, 
IEEE/CVF International Conference on Computer Vision, IEEE, Paris, France, 
2023, pp. 4015–4026, http://dx.doi.org/10.1109/ICCV51070.2023.00371.
[15] R. Ali, J.H. Chuah, M.S.A. Talip, N. Mokhtar, M.A. Shoaib, Structural crack 

detection using deep convolutional neural networks, Autom. Constr. 133 (2022) 
103989, http://dx.doi.org/10.1016/j.autcon.2021.103989.
[16] E.A. Shamsabadi, C. Xu, A.S. Rao, T. Nguyen, T. Ngo, D. Dias da Costa, Vision 

transformer-based autonomous crack detection on asphalt and concrete surfaces, 
Autom. Constr. 140 (2022) 104316, http://dx.doi.org/10.1016/j.autcon.2022.
104316.
[17] L. Yang, S. Bai, Y. Liu, H. Yu, Multi-scale triple-attention network for pixelwise 

crack segmentation, Autom. Constr. 150 (2023) 104853, http://dx.doi.org/10.
1016/j.autcon.2023.104853.
[18] K. Chen, G. Reichard, A. Akanmu, X. Xu, Geo-registering UAV-captured close-

range images to GIS-based spatial model for building fac¸ade inspections, Autom. 
Constr. 122 (2021) 103503, http://dx.doi.org/10.1016/j.autcon.2020.103503.
[19] C. Xiang, W. Wang, L. Deng, P. Shi, X. Kong, Crack detection algorithm 

for concrete structures based on super-resolution reconstruction and segmenta-
tion network, Autom. Constr. 140 (2022) 104346, http://dx.doi.org/10.1016/j.
autcon.2022.104346.
[20] Y. Tan, G. Li, R. Cai, J. Ma, M. Wang, Mapping and modelling defect data 

from UAV captured images to BIM for building external wall inspection, Autom. 
Constr. 139 (2022) 104284, http://dx.doi.org/10.1016/j.autcon.2022.104284.
[21] S. Shim, S.W. Lee, G.C. Cho, J. Kim, S.M. Kang, Remote robotic system for 3D 

measurement of concrete damage in tunnel with ground vehicle and manipulator, 
Comput.-Aided Civ. Infrastruct. Eng. 38 (15) (2023) 2180–2201, http://dx.doi.
org/10.1111/mice.12982.
[22] S. Jiang, Y. Wu, J. Zhang, Bridge coating inspection based on two-stage 

automatic method and collision-tolerant unmanned aerial system, Autom. Constr. 
146 (2023) 104685, http://dx.doi.org/10.1016/j.autcon.2022.104685.
[23] C. Zhang, F. Wang, Y. Zou, J. Dimyadi, B.H. Guo, L. Hou, Automated UAV image-

to-BIM registration for building facade inspection using improved generalised 
hough transform, Autom. Constr. 153 (2023) 104957, http://dx.doi.org/10.1016/
j.autcon.2023.104957.
[24] C.Q. Feng, B.L. Li, Y.F. Liu, F. Zhang, Y. Yue, J.S. Fan, Crack assessment 

using multi-sensor fusion simultaneous localization and mapping (SLAM) and 
image super-resolution for bridge inspection, Autom. Constr. 155 (2023) 105047, 
http://dx.doi.org/10.1016/j.autcon.2023.105047.
[25] X. He, Z. Tang, Y. Deng, G. Zhou, Y. Wang, L. Li, UAV-based road crack object-

detection algorithm, Autom. Constr. 154 (2023) 105014, http://dx.doi.org/10.
1016/j.autcon.2023.105014.

Automation in Construction 191 (2026) 107162 

[26] W. Wang, C. Su, Semi-supervised semantic segmentation network for surface 

crack detection, Autom. Constr. 128 (2021) 103786, http://dx.doi.org/10.1016/
j.autcon.2021.103786.
[27] Y. Gao, P. Zhai, K.M. Mosalam, Balanced semisupervised generative adversarial 

network for damage assessment from low data imbalanced class regime, Comput.-
Aided Civ. Infrastruct. Eng. 36 (9) (2021) 1094–1113, http://dx.doi.org/10.
1111/mice.12741.
[28] Y. Zheng, Y. Gao, S. Lu, K.M. Mosalam, Multistage semisupervised active learning 

framework for crack identification, segmentation, and measurement of bridges, 
Comput.-Aided Civ. Infrastruct. Eng. 37 (9) (2022) 1089–1108, http://dx.doi.
org/10.1111/mice.12851.
[29] S. Shim, J. Kim, S.W. Lee, G.C. Cho, Road damage detection using super-

resolution and semi-supervised learning with generative adversarial network, 
Autom. Constr. 135 (2022) 104139, http://dx.doi.org/10.1016/j.autcon.2022.
104139.
[30] C. Xiang, V.J. Gan, J. Guo, L. Deng, Semi-supervised learning framework for 

crack segmentation based on contrastive learning and cross pseudo supervision, 
Measurement 217 (2023) 113091, http://dx.doi.org/10.1016/j.measurement.
2023.113091.
[31] E.A. Shamsabadi, S.M.H. Erfani, C. Xu, D. Dias da Costa, Efficient semi-

supervised surface crack segmentation with small datasets based on consistency 
regularisation and pseudo-labelling, Autom. Constr. 158 (2024) 105181, http:
//dx.doi.org/10.1016/j.autcon.2023.105181.
[32] P.J. Chun, T. Kikuta, Self-training with Bayesian neural networks and spatial 

priors for unsupervised domain adaptation in crack segmentation, Comput.-Aided 
Civ. Infrastruct. Eng. 39 (17) (2024) 2642–2661, http://dx.doi.org/10.1111/
mice.13315.
[33] S. Shim, J. Kim, G.C. Cho, S.W. Lee, Multiscale and adversarial learning-based 

semi-supervised semantic segmentation approach for crack detection in concrete 
structures, IEEE Access 8 (2020) 170939–170950, http://dx.doi.org/10.1109/
ACCESS.2020.3022786.
[34] K. Ge, C. Wang, Y.T. Guo, Y.S. Tang, Z.Z. Hu, H.B. Chen, Fine-tuning vision foun-

dation model for crack segmentation in civil infrastructures, Constr. Build. Mater. 
431 (2024) 136573, http://dx.doi.org/10.1016/j.conbuildmat.2024.136573.
[35] J. Li, C. Yuan, X. Wang, G. Chen, G. Ma, Semi-supervised crack detection using 

segment anything model and deep transfer learning, Autom. Constr. 170 (2025) 
105899, http://dx.doi.org/10.1016/j.autcon.2024.105899.
[36] Z. Ye, L. Lovell, A. Faramarzi, J. Ninic, SAM-based instance segmentation models 

for the automation of structural damage detection, Adv. Eng. Inform. 62 (2024) 
102826, http://dx.doi.org/10.1016/j.aei.2024.102826.
[37] G. Yong, K. Jeon, D. Gil, G. Lee, Prompt engineering for zero-shot and few-

shot defect detection and classification using a visual language pre-trained 
model, Comput.-Aided Civ. Infrastruct. Eng. 38 (11) (2023) 1536–1554, http:
//dx.doi.org/10.1111/mice.12954.
[38] Y. Liang, P. Vadakkepat, D.K.H. Chua, S. Wang, Z. Li, S. Zhang, Recognizing 

temporary construction site objects using CLIP-based few-shot learning and multi-
modal prototypes, Autom. Constr. 165 (2024) 105542, http://dx.doi.org/10.
1016/j.autcon.2024.105542.
[39] D. Sirimewan, A.F. Kineber, S. Raman, R. Garcia, M. Arashpour, Leveraging large-

scale vision foundation models for automated construction and demolition waste 
recognition, Adv. Eng. Inform. 68 (2025) 103593, http://dx.doi.org/10.1016/j.
aei.2025.103593.
[40] H. Huang, A. Zhang, D. Zhang, M.M. Roozbahani, J.D. Frost, DASeg: A domain-

adaptive segmentation pipeline using vision foundation models—earthquake 
damage detection use case, Remote. Sens. 17 (16) (2025) 2812, http://dx.doi.
org/10.3390/rs17162812.
[41] L.P. Osco, Q. Wu, E.L. De Lemos, W.N. Gonçalves, A.P.M. Ramos, J. Li, J.M. 

Junior, The segment anything model (SAM) for remote sensing applications: 
From zero to one shot, Int. J. Appl. Earth Obs. Geoinf. 124 (2023) 103540, 
http://dx.doi.org/10.1016/j.jag.2023.103540.
[42] L. Zhao, X. Chen, E.Z. Chen, Y. Liu, T. Chen, S. Sun, Retrieval-augmented few-

shot medical image segmentation with foundation models, IEEE Trans. Neural 
Netw. Learn. Syst. (2025) http://dx.doi.org/10.1109/TNNLS.2025.3528039.
[43] Z. Liu, H. Mao, C.Y. Wu, C. Feichtenhofer, T. Darrell, S. Xie, A ConvNet for the 

2020s, in: IEEE/CVF Conference on Computer Vision and Pattern Recognition, 
IEEE, New Orleans, LA, USA, 2022, pp. 11976–11986, http://dx.doi.org/10.
1109/CVPR52688.2022.01167.
[44] L.C. Chen, Y. Zhu, G. Papandreou, F. Schroff, H. Adam, Encoder–decoder with 

atrous separable convolution for semantic image segmentation, in: European 
Conference on Computer Vision, Springer, Munich, Germany, 2018, pp. 801–818, 
http://dx.doi.org/10.1007/978-3-030-01234-2_49.
[45] W. Yu, M. Luo, P. Zhou, C. Si, Y. Zhou, X. Wang, J. Feng, S. Yan, Metaformer is 

actually what you need for vision, in: IEEE/CVF Conference on Computer Vision 
and Pattern Recognition, IEEE, New Orleans, LA, USA, 2022, pp. 10819–10829, 
http://dx.doi.org/10.1109/CVPR52688.2022.01055.
[46] E. Xie, W. Wang, Z. Yu, A. Anandkumar, J.M. Alvarez, P. Luo, SegFormer: 

Simple and efficient design for semantic segmentation with transformers, in: 
Advances in Neural Information Processing Systems, Curran Associates, Inc., 
2021, pp. 12077–12090, https://proceedings.neurips.cc/paper_files/paper/2021/
file/64f1f27bf1b4ec22924fd0acb550c235-Paper.pdf.

19 
```

## PDF Page 020

```text
S. Shim et al.

[47] J. Min, D. Kang, M. Cho, Hypercorrelation squeeze for few-shot segmentation, 

in: IEEE/CVF International Conference on Computer Vision, IEEE, Montreal, 
QC, Canada, 2021, pp. 6941–6952, http://dx.doi.org/10.1109/ICCV48922.2021.
00686.
[48] C. Lang, G. Cheng, B. Tu, J. Han, Learning what not to segment: A new per-

spective on few-shot segmentation, in: IEEE/CVF Conference on Computer Vision 
and Pattern Recognition, IEEE, New Orleans, LA, USA, 2022, pp. 8057–8067, 
http://dx.doi.org/10.1109/CVPR52688.2022.00789.
[49] J. Wang, J. Li, C. Chen, Y. Zhang, H. Shen, T. Zhang, Adaptive FSS: A novel 

few-shot segmentation framework via prototype enhancement, in: Proceedings 
of the AAAI Conference on Artificial Intelligence, vol. 38, AAAI Press, 2024, pp. 
5463–5471, http://dx.doi.org/10.1609/aaai.v38i6.28355.
[50] M.R.I. Hossain, M. Siam, L. Sigal, J.J. Little, Visual prompting for generalized 

few-shot segmentation: A multi-scale approach, in: IEEE/CVF Conference on 
Computer Vision and Pattern Recognition, IEEE, Seattle, WA, USA, 2024, pp. 
23470–23480, http://dx.doi.org/10.1109/CVPR52733.2024.02216.

Automation in Construction 191 (2026) 107162 

[51] S. Shim, J. Kim, G.C. Cho, S.W. Lee, Stereo-vision-based 3D concrete crack 

detection using adversarial learning with balanced ensemble discriminator net-
works, Struct. Health Monit. 22 (2) (2023) 1353–1375, http://dx.doi.org/10.
1177/14759217221097862.
[52] X. Zhang, R.T. Tan, Mamba as a bridge: Where vision foundation models 

meet vision language models for domain-generalized semantic segmenta-
tion, in: IEEE/CVF Conference on Computer Vision and Pattern Recognition, 
IEEE, Nashville, TN, USA, 2025, pp. 14527–14537, http://dx.doi.org/10.1109/
CVPR52734.2025.01354.
[53] Ç.F. Özgenel, A.G. Sorguç, Performance comparison of pretrained convolutional 

neural networks on crack detection in buildings, in: International Symposium on 
Automation and Robotics in Construction, vol. 35, IAARC Publications, Berlin, 
Germany, 2018, pp. 693–700, http://dx.doi.org/10.22260/ISARC2018/0094.

20 
```
