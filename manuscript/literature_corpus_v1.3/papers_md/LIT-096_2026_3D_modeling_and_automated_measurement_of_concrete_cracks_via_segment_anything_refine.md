---
paper_id: "LIT-096"
original_filename: "2026 3D modeling and automated measurement of concrete cracks via segment anything refinement and visual inertial LiDAR fusion.pdf"
original_relative_path: "papers/2026 3D modeling and automated measurement of concrete cracks via segment anything refinement and visual inertial LiDAR fusion.pdf"
original_pdf_sha256: "bffffa40b9ce916b421015c5c3caed90aa76c0e067c3dc2dca3f4a8fcba0a852"
title: "3D modeling and automated measurement of concrete cracks via segment anything refinement and visual inertial LiDAR fusion"
authors: "Pengru Deng"
year: 2026
journal_or_conference: "Computer-Aided Civil and Infrastructure Engineering"
doi: "10.1016/j.cacaie.2026.100019"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Contents lists available at ScienceDirect

Computer-Aided Civil and Infrastructure Engineering

journal homepage: www.sciencedirect.com/journal/computer-aided-civil-and-infrastructure-engineering 

 

Research article

3D modeling and automated measurement of concrete cracks via segment 
anything refinement and visual inertial LiDAR fusion

Pengru Deng a, b,∗, Jiapeng Yao a iD, Chun Li c, Su Wang d, Xinrun Li e,∗∗, Varun Ojha e, Xuhui He a, b

a School of Civil Engineering, Central South University, Changsha, China
b Hunan Provincial Key Laboratory for Disaster Prevention and Mitigation of Rail Transit Engineering Structures, Changsha, China
c Carizon, Shanghai, China
d Nvidia, Shanghai, China
e School of Computing, Newcastle University, Tyne and Wear, United Kingdom

A R T I C L E  I N F O

A B S T R A C T

In practical applications, AI-based concrete crack inspection still suffers from performance degradation in 
few-shot, unfamiliar scenarios and lacks the capability for high-precision, synchronized quantification of three-
dimensional (3D) crack geometry and location without manual post-processing. To address these limitations, a 
systematic methodology for crack segmentation, 3D reconstruction, and automated measurement is proposed, 
grounded in computer vision and Simultaneous Localization and Mapping (SLAM) techniques. First, a novel 
prompt generation strategy and a tailored segmentation quality assessment module are developed to improve the 
performance of the Segment Anything Model (SAM), enabling few-shot crack segmentation with strong general­
ization across diverse and unseen scenarios. Second, a comprehensive concrete crack reconstruction within a 3D 
representation is achieved through a newly proposed Visual Inertial LiDAR (VIL) SLAM-based fusion approach. 
By integrating multi-frame RGB images, LiDAR point clouds, and inertial measurements, the method enables 
precise alignment of crack segmentation masks with 3D structural geometry, generating high-precise, dense, and 
semantically enriched point clouds that capture fine-grained crack details at real-world scale. Furthermore, an 
automated measurement module is introduced to directly quantify detailed crack geometrical and spatial in­
formation from the established 3D representation, eliminating manual post-processing and advancing beyond 
traditional image-based methods. Finally, extensive experiments are successfully conducted on diverse concrete 
structures validating the accuracy, robustness, and effectiveness of the proposed method in complex, non-planar, 
and cluttered environments.

Keywords:
Crack inspection
Crack segmentation
3D reconstruction
SAM
Multi-modal fusion
SLAM

1 . Introduction

With the extended service life of infrastructure such as bridges and 
tunnels, structural aging caused by accumulated loads and environmen­
tal exposure has become a critical concern. This increases the demand 
for regular inspection and maintenance (Spencer et al., 2019). Among 
various damage symptoms, surface cracking is one of the most common 
and visually apparent phenomena observed during inspection and is of­
ten used as an important indicator for condition assessment (Yang et 
al., 2018). Mechanically, the width and number of cracks are critical 
markers for assessing the structural integrity and predicting changes in 
permeability as the structure deteriorates. The spatial distribution and 
orientation of cracks provide insights into their types, whether they are 

structural or non-structural, and their underlying causes (Zeng et al., 
2024). The coupled characterization of the width and position of the 
crack serves as a vital input for the simulation of the damage state, 
the stress redistribution model, and the precise evaluation of structural 
health. Thus, the objective and simultaneous measurement of three-
dimensional (3D) geometry and distribution of cracks is a prerequisite 
for comprehensive crack analysis.

Manual crack inspections, particularly in elevated or complex struc­
tural components, are often inconsistent, subjective, and spatially lim­
ited (Spencer et al., 2019). These limitations have driven interest in 
automated methods that offer scalable, consistent, and objective so­
lutions for crack detection and measurement. Typically, such systems 
perform two core tasks: crack identification and the quantification 

∗Corresponding author at: School of Civil Engineering, Central South University, No. 932 South Lushan Road, Changsha, Hunan, China.
∗∗Corresponding author at: School of Computing, Newcastle University, Tyne and Wear, NE4 5TG, United Kingdom.
 
Email addresses: pengrudeng@csu.edu.cn (P. Deng), xinrun.li@ncl.ac.uk (X. Li).

https://doi.org/10.1016/j.cacaie.2026.100019
Received 11 August 2025; Accepted 9 February 2026

Available online 22 April 2026 
1093-9687/© 2026 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
P. Deng, J. Yao, C. Li et al.

of geometric features such as width and position. For these methods 
to be widely applicable, they must generalize well across real-world 
conditions and accurately integrate spatial geometry with semantic 
understanding of cracks.

To develop generalizable crack detection methods, research has 
evolved from task-specific deep learning models to foundation models. 
Inspired by the success of deep learning algorithms in medical computer 
vision, Zhang et al. (2016) pioneered the application of convolutional 
neural networks (CNNs) for crack classification in asphalt pavements. 
Since then, numerous scholars have explored the field of crack image 
recognition, focusing primarily on three key areas: crack detection, crack 
classification, and pixel-level segmentation. Early CNN-based methods 
focused on basic crack classification and detection (Cha et al., 2017;
Chaiyasarn et al., 2018; Silva & Lucena, 2018), but they lacked preci­
sion in capturing crack morphology. This limitation prompted a shift 
toward pixel-level segmentation approaches (Zhang & Yuen, 2021). 
Subsequent work enhanced segmentation accuracy by adopting more 
complex neural network architectures and improved training efficiency 
through network structure optimization (Chun & Kikuta, 2024; Sun 
et al., 2024; Zhou et al., 2022, 2023).

Despite these advances, crack segmentation is still far from mature 
when generalization requirements in real-world engineering scenarios 
are considered. Most task-specific deep learning models, such as the 
crack segmentation small model, are trained on fixed datasets, and their 
performance often degrades markedly when applied to unseen scenarios 
due to data scarcity and environmental variability. In practical engi­
neering inspections, each task typically represents a new scene, making 
large-scale manual annotation and retraining impractical. Existing meth­
ods mainly emphasize pixel-wise accuracy on benchmark datasets, while 
overlooking the fact that crack segmentation in real applications is inher­
ently a cross-domain problem. New inspection scenes usually exhibit dif­
ferent surface tones, textures, illumination conditions, and background 
interferences from non-concrete components. Under such domain shifts, 
the performance of task-specific segmentation networks tends to deterio­
rate substantially in the absence of scenario-specific annotated data and 
retraining. Therefore, in most existing practical engineering crack mea­
surement tasks, the crack segmentation part is annotated and trained 
with additional image data from detection scenarios (Deng et al., 2023;
Ding et al., 2023; Zhao et al., 2024). This limitation has been widely ob­
served in practical applications and strongly motivates the development 
of crack segmentation methods with improved generalization capability.

More recently, the advent of foundation models, such as Segment 
Anything Model (SAM), has introduced new possibilities for enhanc­
ing segmentation generalization. Teng et al. (2025) explored a fractal 
dimension matrix prompt with SAM to enhance segmentation general­
ization in local images of concrete cracks. Although foundation models 
offer a new approach to this challenge, their segmentation accuracy 
in complex scenes is inconsistent. A key limitation is their reliance 
on prompts: simple image-processing-based prompts—such as those de­
rived from a fractal dimension matrix—often lack feature specificity and 
activate both relevant and irrelevant features, including noise, stains, 
and non-concrete elements. Therefore, achieving reliable crack segmen­
tation in full-scene images under realistic conditions, where the surface 
appearance is disturbed by stains, markings, and background clutter, 
remains an unresolved challenge.

The next critical step in crack inspection involves the simultaneous 
measurement of crack width and spatial position. Accurate 3D sensing 
and measurement have long been recognized as an important enabler 
for structural assessment and monitoring (Oh et al., 2017; Park et al., 
2007, 2015). As described in Table 1, early research efforts primar­
ily relied on the image from the fixed camera to reconstruct crack 
skeletons and estimate the width (Shokri et al., 2022; Zhang et al., 
2023). With the growing availability of 3D sensing, bridge inspection 
research has increasingly moved toward combining 3D geometry with 
semantic understanding. Lin et al. (2025) performed point cloud seg­
mentation on the semantic information of different bridge components; 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Lin et al. (2025) located corrosion damage in the reconstructed model. 
Building on this trend, crack-oriented studies have further explored 
3D reconstruction techniques to enable crack localization and mea­
surement, among which Structure-from-Motion (SfM)-based approaches 
have been widely investigated. For example, Kim et al. (2022) used 
a dual lens system that combined wide-angle and telephoto cameras 
to achieve the location and measurement of the crack. Ding et al. 
(2023) utilized Unmanned Aerial Vehicles (UAVs) equipped with cam­
eras and laser rangefinders to measure crack width, while Zhao et al. 
(2024) applied UAV-based photogrammetry to generate 3D models of 
dam surfaces for crack data extraction. Another prominent direction 
involves Simultaneous Localization and Mapping (SLAM) techniques. 
Deng et al. (2023) developed a binocular visual SLAM (V-SLAM) frame­
work that enables 3D localization of cracks and measurement of their 
lengths. More recently, multi-modal fusion strategies have been pro­
posed to address the limitations of conventional methods. Hu et al. 
(2024) achieved localized width estimation using single-frame fusion, 
relaxing the typical planarity constraints. Feng et al. (2023) imple­
mented a multi-frame multi-modal SLAM framework that achieves 3D 
crack localization and estimates width by extracting crack boundaries 
directly from high-resolution image data.

However, current methods fall short of achieving high-precision 
fusion between crack semantic information and 3D geometric data, 
thereby preventing the direct and simultaneous extraction of crack 
width and spatial position from a fused 3D crack semantic point cloud. 
Techniques based on SfM and V-SLAM rely on bundle-adjusted feature 
point reconstruction but often suffer from limited geometric accuracy 
and substantial loss of fine image details during point cloud generation. 
Meanwhile, SfM-based methods still face significant limitations when 
applied to real-world engineering structures, particularly in terms of re­
construction quality, detection efficiency, and measurement constraints. 
Although SfM-based methods are applicable to general 3D reconstruc­
tion, their geometric accuracy is typically at the centimeter level, which 
is insufficient to meet the requirements of detecting cracks at the 
millimeter scale. Furthermore, SfM, feature-point-based reconstruction 
methods require substantial image overlap and precise trajectory plan­
ning, posing challenges in dynamic or large-scale environments. These 
methods also struggle with real-time processing due to computational 
demands. More importantly, crack width in SfM-based methods is usu­
ally measured in the image domain under planarity assumptions, which 
decouples width measurement from its true 3D spatial location (Ding 
et al., 2023; Zhao et al., 2024). This limitation prevents the direct con­
struction of damage-informed structural models that require spatially 
localized crack width information. In contrast, while multi-modal SLAM 
methods offer improved geometric fidelity, they often fail to preserve 
clear semantic delineation of cracks. Consequently, current methods di­
rectly estimate the crack width from two-dimensional (2D) semantic 
cues or a single-frame point cloud, resulting in fragmented, localized 
measurements that cannot capture the coupled relationship between 
width and spatial position.

To address the above challenges, as shown in Fig. 1, this study 
pioneers a novel method that features high-generalization crack seg­
mentation, 3D reconstruction of concrete with cracks, and automated 
extraction of 3D crack geometry and spatial information. First, the gen­
eralization capability of the segmentation foundation model SAM is 
effectively extended to concrete crack identification through a newly 
proposed prompt generation strategy that incorporates crack awareness 
via a dedicated deep learning model. To further enhance robustness, 
a segmentation quality assessment module is introduced. These im­
provements allow the proposed method to perform reliably even in 
complex crack environments. Second, a crack-oriented, multi-frame, 
multi-modal fusion framework is proposed based on Light Detection 
and Ranging (LiDAR)-SLAM reconstruction, achieving precise alignment 
between crack semantics and 3D geometric structures. This framework 
supports 3D structural reconstruction at real-world scale, enriched with 
high-precision semantic crack information. Furthermore, the objective 

2 
```

## PDF Page 003

```text
P. Deng, J. Yao, C. Li et al.

Table 1 
Comparative analysis of crack width measurement methods.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Methods
Crack Width Measurement Accuracy
Support Non-planar Surfaces
3D Position & Width Sync
Automated Measurement

Mean error < 0.1 mm
Acquisition requirements

Yes
Fixed Camera
No
No
No

Single-frame Image
(Zhang et al., 2023)

No
High-overlap Images
No
No
No

UAV photogrammetry
(Zhao et al., 2024)

No
Known-size Marker
No
No
No

SfM & Reference Marker
(Liu et al., 2020)

UAV & Laser Rangefinder
(Ding et al., 2023)

Yes
Full-field Scale 
Calibration

Binocular V-SLAM
(Deng et al., 2023)

No
Only supports crack 
length measurement

No
No
No

Yes
No
No

Yes
None
Yes
No
No

SLAM & Single-frame Fusion
(Hu et al., 2024)

No
None
Yes
No
No

Multi-sensor SLAM
(Feng et al., 2023)

Proposed Method
Yes
None
Yes
Yes
Yes

Notes: “Yes” indicates that the method supports the capability; “No” indicates it does not; “None” means no specific requirement for data acquisition. The Binocular 
V-SLAM method supports 3D localization and crack length measurement, but does not provide width estimation.

Fig. 1. Overview of the proposed crack modeling & automated measurement methodology, consisting of two key stages: identification and measurement. In the 
identification stage, crack masks are obtained through refinement of a foundation model SAM. These masks, along with the 3D point cloud, are integrated using a 
multi-frame, multi-modal fusion strategy to perform automatic measurement.

and comprehensive quantification of 3D crack characteristics, such 
as width and spatial location, is achieved by a proposed automatic 
pipeline based on the 3D semantic point cloud. Finally, extensive exper­
iments on real-world concrete structures demonstrate the effectiveness 
of the proposed method, yielding a 6% improvement in Intersection 
over Union (IoU) compared to state-of-the-art task-specific models, and 
achieving a mean crack width estimation error below 0.1 mm in 3D
measurement.

2 . Generalized concrete crack segmentation

Task-specific crack segmentation methods typically rely on train­
ing and testing within fixed datasets, but their performance often 
degrades significantly when transferred to novel scenes, necessitating 
additional annotations. In contrast, foundation models exhibit excep­
tional generalization abilities but heavily rely on the quality and 
relevance of crack prompts. To address this gap, this study formu­
lates a novel segmentation approach that bridges the crack-specific 
perception of deep learning models with the generalization capabili­
ties of foundation models, enabling robust performance across novel 
scenes. Specifically, a crack-specific segmentation prompt is developed 
and optimized. A sampling algorithm is designed to extract skeletal 
points from the base crack mask. These points serve as prompts for 
the appropriate resolution, enabling the foundation model to refine 

segmentation results with high precision. Furthermore, to address po­
tential post-refinement issues, a quality assessment module identifies 
and rejects outputs that do not align with the input topology or
distribution.

2.1 . Task definition and few-shot segmentation protocol

The 2D segmentation pipeline aims to obtain accurate crack segmen­
tation masks over images from previously unseen scenarios. Following 
the few-shot learning framework established by Wang et al. (2019), a 
training and testing protocol is adopted that distinguishes between seen 
and unseen domains.

Given a set of images for a single class 𝐶, the dataset is partitioned 
into seen and unseen scenarios, each with associated ground truth (GT) 
annotations. The training set 𝐷train includes images from the seen sce­
narios, and the test set 𝐷test includes images from the unseen scenarios. 
The segmentation model 𝑀 is trained on 𝐷train and evaluated on 𝐷test
(𝐷test ∩𝐷train = ∅).

During the test phase for 𝐾-shot supervised segmentation, 𝐾 samples 
are randomly drawn from the unseen scenarios. These samples include 
𝐾⟨image, mask⟩ pairs representing 𝐾 different variations or instances 
of class 𝐶. The model first extracts knowledge from these samples and 
then applies this knowledge to perform segmentation on the rest of the 
data 𝐷test. After training, the segmentation model 𝑀 is evaluated for its 
𝐾-shot segmentation performance on the test set 𝐷test.

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Methods | Crack Width Measurement Accuracy |  | Support Non-planar Surfaces | 3D Position &amp; Width Sync | Automated Measurement |
| --- | --- | --- | --- | --- | --- |
|  | Mean error &lt; 0.1 mm | Acquisition requirements |  |  |  |
| Single-frame Image | Yes | Fixed Camera | No | No | No |
| (Zhang et al., 2023) |  |  |  |  |  |
| UAV photogrammetry | No | High-overlap Images | No | No | No |
| (Zhao et al., 2024) |  |  |  |  |  |
| SfM &amp; Reference Marker | No | Known-size Marker | No | No | No |
| (Liu et al., 2020) |  |  |  |  |  |
| UAV &amp; Laser Rangefinder | Yes | Full-field Scale | No | No | No |
| (Ding et al., 2023) |  | Calibration |  |  |  |
| Binocular V-SLAM | No | Only supports crack | Yes | No | No |
| (Deng et al., 2023) |  | length measurement |  |  |  |
| SLAM &amp; Single-frame Fusion | Yes | None | Yes | No | No |
| (Hu et al., 2024) |  |  |  |  |  |
| Multi-sensor SLAM | No | None | Yes | No | No |
| (Feng et al., 2023) |  |  |  |  |  |
| Proposed Method | Yes | None | Yes | Yes | Yes |

## PDF Page 004

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 2. Overview of the proposed segmentation refinement via SAM framework, composed of three stages: prompt generation, SAM inference, and quality assessment.

In this study, the model was pre-trained using publicly available 
datasets. Evaluations are performed under 0-shot, 10-shot, and 110-shot 
configurations to assess generalization performance in our dataset.

2.2 . Segmentation refinement via SAM

Even though previous crack segmentation methods have shown 
effectiveness in controlled scenarios, they often struggle under unseen 
conditions and varying environmental factors. This challenge, known as 
domain shift, arises from changes in camera intrinsic parameters, hard­
ware properties, and environmental factors such as semantic context and 
illumination. Recent foundation models built on large-scale datasets like 
SAM (Kirillov et al., 2023) have shown zero-shot performance across 
different segmentation tasks. However, when tested on concrete cracks, 
they struggle to achieve the expected results because cracks often con­
flict with salient objects in the scene and typically appear at the edges 
of these objects.

In this framework, the base segmentation model is not expected 
to provide complete or final crack masks. Its primary role is to gen­
erate coarse and possibly fragmented crack cues, which serve as spa­
tial prompts to activate the global reasoning capability of SAM. A 
2D crack segmentation refinement pipeline—illustrated in Fig. 2 and 
detailed in Algorithm 1—is proposed to address the generalization is­
sues. The pipeline refines segmentation masks by converting imperfect 
outputs from the base model into point prompts, which are then pro­
cessed by foundation model SAM. A quality assessment module ensures 

Algorithm 1 Perform SAM Inference.

1: procedure Inference(𝑖𝑚𝑎𝑔𝑒)
2: 
Input: 𝑖𝑚𝑎𝑔𝑒
⊳ raw image
3: 
Output: 𝑓𝑖𝑛𝑎𝑙𝑅𝑒𝑠𝑢𝑙𝑡𝑠
⊳ Refined segmentation results
4: 
𝑚𝑎𝑠𝑘←DeeplabSegmentation(𝑖𝑚𝑎𝑔𝑒)
5: 
Crop 𝑖𝑚𝑎𝑔𝑒 and corresponding 𝑚𝑎𝑠𝑘 into 𝑃𝑎𝑖𝑟𝑒𝑑𝐵𝑎𝑡𝑐ℎ𝑒𝑠
6: 
for 𝑏𝑎𝑡𝑐ℎ in 𝑃𝑎𝑖𝑟𝑒𝑑𝐵𝑎𝑡𝑐ℎ𝑒𝑠 do
7: 
𝑚𝑎𝑠𝑘𝑐𝑟𝑜𝑝, 𝑖𝑚𝑎𝑔𝑒𝑐𝑟𝑜𝑝←𝑏𝑎𝑡𝑐ℎ
8: 
𝑠𝑘𝑒𝑙𝑒𝑡𝑜𝑛←EuclideanDistanceTransform(𝑚𝑎𝑠𝑘𝑐𝑟𝑜𝑝)
9: 
𝑘𝑒𝑦𝑃𝑜𝑖𝑛𝑡𝑠←TopKPoints(𝑠𝑘𝑒𝑙𝑒𝑡𝑜𝑛)
10: 
𝑠𝑎𝑚𝑝𝑙𝑒𝑑𝑃𝑜𝑖𝑛𝑡𝑠←DistanceBasedSampling(𝑘𝑒𝑦𝑃𝑜𝑖𝑛𝑡𝑠)
11: 
𝑝𝑟𝑜𝑚𝑝𝑡𝑃𝑜𝑖𝑛𝑡𝑠←GeneratePrompts(𝑠𝑎𝑚𝑝𝑙𝑒𝑑𝑃𝑜𝑖𝑛𝑡𝑠)
12: 
𝑟𝑒𝑓𝑖𝑛𝑒𝑑𝑚𝑎𝑠𝑘𝑐𝑟𝑜𝑝←ApplySAM(𝑖𝑚𝑎𝑔𝑒𝑐𝑟𝑜𝑝, 𝑝𝑟𝑜𝑚𝑝𝑡𝑃𝑜𝑖𝑛𝑡𝑠)
13: 
Append 𝑟𝑒𝑓𝑖𝑛𝑒𝑑𝑚𝑎𝑠𝑘𝑐𝑟𝑜𝑝 to 𝑟𝑒𝑓𝑖𝑛𝑒𝑑𝑅𝑒𝑠𝑢𝑙𝑡𝑠
14: 
end for
15: 
𝑞𝑢𝑎𝑙𝑖𝑡𝑦𝑆𝑐𝑜𝑟𝑒𝑠←AssessQuality(𝑟𝑒𝑓𝑖𝑛𝑒𝑑𝑅𝑒𝑠𝑢𝑙𝑡𝑠)
16: 
𝑓𝑖𝑛𝑎𝑙𝑅𝑒𝑠𝑢𝑙𝑡𝑠←RejectPoorResults(𝑟𝑒𝑓𝑖𝑛𝑒𝑑𝑅𝑒𝑠𝑢𝑙𝑡𝑠, 𝑞𝑢𝑎𝑙𝑖𝑡𝑦𝑆𝑐𝑜𝑟𝑒𝑠)
17: 
return 𝑓𝑖𝑛𝑎𝑙𝑅𝑒𝑠𝑢𝑙𝑡𝑠
18: end procedure

the reliability of the refined masks. The process includes two core 
components: crack-aware prompt generation and quality assessment, as 
outlined in Sections 2.2.1 and 2.2.2. 

4 
```

## PDF Page 005

```text
P. Deng, J. Yao, C. Li et al.

2.2.1 . Crack-aware prompt generation
Existing segmentation networks such as DeepLabv3+ (Chen et al., 
2018) often produce masks that, while achieving high accuracy (95%) 
on seen data, become incomplete and fragmented in novel scenarios. 
Importantly, in real-world crack inspection, performance degradation in 
novel scenes is rarely caused by complete missed detection. Instead, the 
dominant failure mode lies in incomplete and fragmented crack segmen­
tation, where cracks are detected as sparse or discontinuous responses 
due to domain shifts in surface appearance, illumination, and back­
ground clutter. Even under such conditions, these partial crack responses 
usually preserve sufficient spatial and topological cues to indicate crack 
existence and continuity, and can therefore be exploited as effective 
prompts for subsequent refinement. Therefore, these base masks seg­
mented by the base model can serve as high-quality prompts for the 
foundation model SAM. In this work, these base masks are converted 
into SAM point prompts through a two-step automated process: first, 
their skeleton is extracted using a Euclidean Distance Transform (EDT), 
which generates a distance map; second, distance-based sampling on 
this map is performed to select the top-k points automatically. To mini­
mize noise and false positives, clustering algorithms are applied to group 
spatially close prompt points referred to as key areas. The raw image is 
then automatically cropped into smaller regions centered around key 
areas, with dilation used to ensure coverage of critical regions. These 
cropped images are encoded into image embeddings via SAM’s image 
encoder, and the above sampled top-k points are converted into prompt 
input using SAM’s prompt encoder. During inference, SAM’s mask de­
coder generates refined masks from the image and prompt embeddings. 
The process of generating prompt embeddings is fully automated. No 
manual input is required from the operator.

2.2.2 . Quality assessment
Due to the inherent randomness of prompt sampling and the semantic 
complexity of real-world scenes, the masks produced by SAM may occa­
sionally exhibit unstable behaviors, most notably excessive thickening or 
leakage into non-crack regions. To mitigate this issue, a lightweight qual­
ity assessment and rejection mechanism is introduced to filter unreliable 
SAM-refined masks using crack-specific geometric priors. In the current 
implementation, the quality assessment focuses on a width consistency 
constraint derived from the EDT.

For each cropped region, the EDT is computed for both the baseline 
crack mask and the SAM-refined mask. Let 𝑑SAM

max and 𝑑base

max denote the 
maximum EDT values of the SAM-refined mask and the baseline mask 
within the same cropped region, respectively. Since the EDT maximum 
is proportional to the local crack width scale, this measure provides 
a robust geometric prior for detecting abnormal mask expansion. The 
SAM-refined mask is rejected if 

𝑑SAM

max > 𝜏𝑤𝑑base

max
(1)

where 𝜏𝑤= 2 is empirically determined and fixed across all experiments. 
This constraint effectively suppresses failure cases where SAM produces 
overly thick or blob-like regions that are inconsistent with the baseline 
crack geometry.

Next, a contour detection algorithm is used to extract all contours 
𝐶= {𝑐1, 𝑐2, … , 𝑐𝑛}. These contours are analyzed hierarchically: a contour 
𝑐𝑖 is identified as a hole if it is nested within another contour, i.e., it has 
a valid parent in the contour hierarchy. Let 𝑃(𝑐𝑖) denote the parent index 
(ID) of contour 𝑐𝑖, where 𝑃(𝑐𝑖) = −1 indicates that 𝑐𝑖 has no parent. The 
total number of holes 𝐻 in the mask is then calculated as follows: 

𝑛
∑

I(𝑃(𝑐𝑖) ≠−1)
(2)

𝐻=

𝑖=1

where I(⋅) denotes the indicator function, which returns 1 if the con­
dition is true and 0 otherwise. These quality metrics are subsequently 
used to assess whether the segmentation results should be retained or 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

discarded. This process helps ensure that only topologically and geo­
metrically consistent masks are used to refine the final segmentation 
output. If a SAM-refined mask is rejected, it is not removed from eval­
uation and is not replaced by an empty mask. Instead, the system falls 
back to the corresponding baseline prediction for that region. As a re­
sult, each test image always contributes exactly one final segmentation 
result. This design ensures fair comparison across methods and prevents 
artificial performance degradation due to rejection.

3 . 3D semantic and colorized crack model reconstruction and 
automatic measurement

Current methods remain unable to simultaneously characterize crack 
width and spatial position due to a core challenge: the lack of high-
precision fusion between crack semantic information and 3D geometric 
data. Recent multi-modal SLAM-based approaches attempt to address 
this by aligning semantic cues from Visual-Inertial Odometry (VIO) 
with geometric data from LiDAR-Inertial Odometry (LIO) to generate 
colorized point cloud (Feng et al., 2023). While this method enables 
high-accuracy structural reconstruction, the integration of crack seman­
tics into the point cloud remains suboptimal. This is primarily because 
the fusion process heavily relies on high-frame-rate visual input, and 
the performance of VIO degrades significantly at lower frame rates. In 
practical scenarios, capturing sub-millimeter cracks—particularly from 
medium or long distances—requires high-resolution cameras. However, 
due to bandwidth and hardware constraints, such cameras typically 
operate at low frame rates, making it difficult for VIO to maintain perfor­
mance on par with LIO. This mismatch introduces significant temporal 
synchronization errors and spatial misalignment between the visual and 
LiDAR modules, often manifesting as localized semantic distortions in 
the point cloud. For sub-millimeter cracks, even minor projection or reg­
istration inaccuracies can result in severe semantic ambiguity, including 
blurred boundaries and distorted contours.

To address these challenges while maintaining compatibility with 
low-frame-rate, high-resolution cameras, a crack-oriented, multi-frame 
multi-modal fusion framework is proposed. This method utilizes pre­
cisely estimated camera poses from LIO and calibrated sensor extrinsic 
to achieve accurate alignment between image pixels and 3D point cloud, 
enabling robust fusion of crack semantics into the reconstructed point 
cloud.

This section presents a framework for high-precision 3D crack mea­
surement, comprising four core components: multi-sensor calibration, 
structure reconstruction, multi-frame multi-modal fusion, and auto­
mated geometric measurement. The proposed method enables accurate 
fusion of multi-frame multi-modal data, aligning image-based crack se­
mantic masks with LiDAR-generated structural geometry. Additionally, 
the system supports fully automated extraction of crack properties, in­
cluding width and 3D position, which are essential for quantitative 
assessment and structural diagnostics.

3.1 . Multi-sensor calibration

Accurate extrinsic calibration is critical for reliable data fusion 
among LiDAR, camera, and Inertial Measurement Unit (IMU) sen­
sors. For both camera-IMU and camera-LiDAR setups, the goal is to 
estimate the rigid transformation—rotation and translation—between 
sensor frames.

Camera-IMU calibration is conducted using the Kalibr tool­
box (Furgale et al., 2012, 2013), which applies full-batch optimization 
with spline-based motion modeling to jointly estimate temporal poses 
and extrinsic parameters.

For camera-LiDAR calibration, the objective is to compute the trans­
formation 𝐓𝐶

𝐿∈R3. A LiDAR 
point 𝐏𝐿 is transformed to the camera frame as:

𝐿= [𝐑𝐶

𝐿| 𝐭𝐶

𝐿], where 𝐑𝐶

𝐿∈SO(3) and 𝐭𝐶

𝐏𝐶= 𝐑𝐶

𝐿𝐏𝐿+ 𝐭𝐶

𝐿
(3)

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
P. Deng, J. Yao, C. Li et al.

Fig. 3. Calibration results show the alignment between the reference image and 
the corresponding LiDAR point cloud using a chessboard target.

and projected onto the image plane via the intrinsic matrix 𝐊 as:

𝐿= 𝐊[(𝐑𝐶

) ∕𝑍𝐶

]
(4)

𝐏𝑢𝑣

𝐿𝐏𝐿+ 𝐭𝐶

𝐿

To enhance calibration robustness, the Direct Visual-LiDAR (DVL) 
method (Koide et al., 2023) is used, which consists of end-to-end key­
point detection and Graph Matching Networks (Li et al., 2019). A dense 
point cloud is first reconstructed to support geometric alignment be­
tween LiDAR and image data. Initial extrinsic estimates are obtained via 
SuperGlue (Sarlin et al., 2020), which establishes keypoint correspon­
dences between LiDAR intensity maps and images using attention-based 
graph matching. To refine these estimates, the Normalized Information 
Distance (NID) (Stewart & Newman, 2012) is minimized, improving 
alignment by maximizing mutual information between the two sen­
sor modalities. Final optimization is performed using the Nelder-Mead 
method (Nelder & Mead, 1965), yielding accurate and robust extrin­
sic calibration results as shown in Fig. 3, which illustrates the spatial 
alignment between the camera and LiDAR sensors. 

3.2 . 3D structure reconstruction and denoise

To enhance structure reconstruction accuracy, several improvements 
have been implemented.

First, FastLIO2 (Xu et al., 2022), a state-of-the-art LiDAR-Inertial 
Odometry (LIO) framework that combines an iterative Kalman filter 
with an incremental k-dimensional tree (IKD-Tree) for real-time and 
high-fidelity mapping is adopted to generate dense point cloud and 
LiDAR poses. The first IMU frame is designated as the global frame 𝐺, 
and the extrinsic transformation between LiDAR and IMU is defined as 
𝐼𝑇𝐿= (𝐼𝑅𝐿, 𝐼𝑡𝐿), where 𝐼𝑅𝐿∈SO(3) and 𝐼𝑡𝐿∈R3 represent rota­
tion and translation. The IMU motion is modeled using the following 
continuous-time state transition equations:

𝐺̇𝑅𝐼= 𝐺𝑅𝐼[𝜔𝑚−𝑏𝜔−𝑛𝜔]∧,
𝐺̇𝑝𝐼= 𝐺𝑣𝐼

(5)

𝐺̇𝑣𝐼= 𝐺𝑅𝐼(𝑎𝑚−𝑏𝑎−𝑛𝑎) + 𝐺𝑔

where 𝐺𝑅𝐼∈SO(3) and 𝐺𝑝𝐼∈R3 denote the IMU orientation and po­
sition in the global frame; 𝐺𝑣𝐼∈R3 is the velocity; 𝑎𝑚, 𝜔𝑚∈R3 are 
the measured acceleration and angular velocity; 𝑏𝑎, 𝑏𝜔∈R3 are the cor­
responding IMU biases; and 𝑛𝑎, 𝑛𝜔∈R3 represent zero-mean Gaussian 
noise. 𝐺𝑔∈R3 is the gravity vector, and [⋅]∧ denotes the skew-symmetric 
operator mapping R3 to so(3).

FastLIO2 uses the IKD-Tree (Xu et al., 2022) to incrementally man­
age large-scale LiDAR data, enabling efficient map construction without 
sacrificing accuracy. Its integration with Kalman-based state estimation 
ensures robust and consistent LiDAR pose estimation, which is essential 
for dense reconstruction.

Furthermore, to recover camera poses aligned with LiDAR frames, 
timestamp synchronization is first performed. The camera’s pose in SE(3)

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

is then interpolated from adjacent LiDAR poses using spherical linear 
interpolation (Slerp). Given two poses 𝑝0, 𝑝1 ∈SE(3) and a normalized 
time parameter 𝑡∈[0, 1], the interpolated pose is given by:

slerp(𝑝0, 𝑝1; 𝑡) = sin[(1 −𝑡)Ω]

sin Ω
𝑝0 + sin[𝑡Ω]

sin Ω 𝑝1
(6)

where Ω = cos−1(𝑝0 ⋅𝑝1) is the angle between the unit quaternions 
representing the poses. This method provides smooth, continuous cam­
era trajectories aligned with the LiDAR-based reconstruction, supporting 
precise texture projection and crack localization.

Then, to mitigate the noise in the point cloud, a two-step approach 
is proposed, consisting of denoising and smoothing. First, a Statistical 
Outlier Removal (SOR) filter from the Point Cloud Library (PCL) is 
used to remove outliers based on the distance distribution to 𝐾-nearest 
neighbors, using a sigma-based threshold (Balta et al., 2018):

𝑟𝑖(𝐾) > 𝜇𝑟+ 𝑁⋅𝜎𝑟
(7)

where 𝑟𝑖(𝐾) is the mean distance to neighbors, and 𝜇𝑟, 𝜎𝑟 are the global 
mean and standard deviation. Typical settings (𝐾= 60, 𝑁= 1) ensure 
68% inlier retention under normality assumptions.
Next, the Moving Least Squares (MLS) method (Ahn et al., 2005) is 
employed to reconstruct smooth surfaces from unstructured point sam­
ples. Given a set of points 𝑆= {(𝑥𝑖, 𝑓𝑖)}, MLS fits a polynomial ̃𝑝(𝑥) of 
degree 𝑚 by minimizing:

∑

[𝑝(𝑥𝑖) −𝑓𝑖]2𝜃(‖𝑥−𝑥𝑖‖)
(8)

𝑝(𝑥) = arg min
𝑝

𝑖

where 𝜃(𝑠) = 𝑒−𝑠2 gives higher weights to nearby samples. The smoothed 
surface is used to project original points, producing a refined and 
coherent point cloud.

This pipeline enables extraction of clean structural regions and sup­
ports downstream tasks such as coloring, crack segmentation, and 3D 
geometry computation. 

3.3 . Crack-oriented multi-frame multi-modal fusion

To achieve accurate fusion of crack semantic information from 
multiple image frames into a coherent 3D structural point cloud, the 
core challenge in this process is to precisely align 2D image pixels 
with 3D point cloud. To overcome this, a crack-oriented, multi-frame 
multi-modal fusion framework is proposed, as illustrated in Fig. 4. The 
overall pipeline in Fig. 4 consists of (i) standard geometric processing 
blocks commonly used in multi-view point-cloud projection (pose in­
terpolation, visibility filtering, and perspective projection), and (ii) a 
crack-oriented view scoring and weighting strategy proposed in this 
study to select the most informative frames for crack-aware color and 
semantic fusion. The latter is specifically designed to favor observa­
tions that best preserve fine crack details under practical inspection 
conditions.

The fusion process begins by converting the 3D LiDAR point cloud 
into the camera coordinate system for each image frame. This transfor­
mation leverages the camera pose estimated through Slerp in the SE(3) 
Lie group (Pennec, 1998), along with the extrinsic calibration parame­
ters of camera-LiDAR. This ensures spatial alignment of the LiDAR points 
with the corresponding camera perspective. To identify which points 
are visible from the current camera pose, the Hidden Point Removal 
(HPR) operator (Katz et al., 2007) is utilized. This visibility determina­
tion involves two key steps: a spherical inversion followed by convex 
hull construction. For each point 𝐏𝑖∈𝑃, an inversion is applied relative 
to a sphere of radius 𝑅 centered at the camera position 𝐂, expressed as: 

𝐏𝑖= 𝐏𝑖+ 2(𝑅−‖𝐏𝑖−𝐂‖) 𝐏𝑖−𝐂

‖𝐏𝑖−𝐂‖
(9)

where ‖𝐏𝑖−𝐂‖ denotes the Euclidean norm of the vector 𝐏𝑖−𝐂, i.e., the 
Euclidean distance from 𝐏𝑖 to the camera center 𝐂.

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 4. Workflow of the proposed crack-oriented multi-frame and multi-modal fusion, integrating image and LiDAR data to generate a 3D colorized & semantic crack 
model.

The set of inverted points ̂𝑃= {̂𝐏𝑖} ∪{𝐶} is then used to compute 
the convex hull. A point is marked as visible if its inverted counterpart 
lies on this convex hull, effectively filtering out occluded points from the 
camera’s view. The resulting visible points, denoted in the camera co­
ordinate frame as 𝐏𝐶= [𝑋𝐶, 𝑌𝐶, 𝑍𝐶]𝑇, are projected onto the 2D image 
plane using the camera intrinsic matrix 𝐊:

𝐩𝑢𝑣= 𝐊[

]𝑇
(10)

𝑋𝐶∕𝑍𝐶𝑌𝐶∕𝑍𝐶1

where 𝐩𝑢𝑣= [𝑢, 𝑣]𝑇 are the pixel coordinates corresponding to the 
projected 3D point. Color information from each image frame is then 
assigned to the projected 3D points.

As the fusion proceeds across all frames, each point aggregates mul­
tiple color observations. To determine the most suitable image sources 
for crack-aware fusion, a crack-oriented frame weighting scheme is 
designed. The approach prioritizes views with (i) favorable viewing di­
rection and (ii) an appropriate observation range, which empirically 
helps preserve thin crack textures and reduces background contamina­
tion in the fused crack semantics. The first score assesses the angular 
alignment between the point-to-camera vector 𝐃ptc,𝑖 and the camera 
optical axis 𝐍cpn,𝑖 in the 𝑖-th frame, reflecting view orientation: 

𝐃ptc,𝑖⋅𝐍cpn,𝑖
‖𝐃ptc,𝑖‖‖𝐍cpn,𝑖‖
(11)

Score1,𝑖= cos(𝜃𝑖) =

The second score evaluates the spatial proximity of the point to the cam­
era in the 𝑖-th frame, favoring observations at an ideal range (e.g., 2 
meters): 

(

)

(‖𝐃ptc,𝑖‖ −2)2

Score2,𝑖= exp

−

(12)

2𝜎2

where 𝜎 is a user-defined parameter controlling the decay rate with re­
spect to distance deviation. The final weight assigned to the 𝑖-th frame 
is calculated as a linear combination of the two scores: 

𝑤𝑖= 𝜆1 ⋅Score1,𝑖+ 𝜆2 ⋅Score2,𝑖
(13)

with 𝜆1 and 𝜆2 controlling the balance between angular and distance 
preferences. For each 3D point, the top 𝑁 frames with the highest 
weights are selected. In this study, the weighting parameters are set 
empirically. Specifically, equal weights (𝜆1 = 𝜆2) are assigned based 
on preliminary experiments across different inspection scenes, which 
were found to provide stable and visually consistent fusion results. This 
choice reflects that view orientation and observation distance play simi­
larly important roles in ensuring reliable color assignment and semantic 

projection for crack-related points. It is also observed that the fusion re­
sults are not highly sensitive to moderate variations of 𝜆1 and 𝜆2. This 
robustness is mainly because the weighting strategy only affects the rela­
tive ranking of candidate views, and small changes in the weights rarely 
alter the selected top 𝑁 frames.

The final color is then computed as a weighted average of RGB values 
from these selected frames:

∑𝑁

𝑖=1 𝑤𝑖⋅Color𝑖

Colorfinal =

(14)

∑𝑁

𝑖=1 𝑤𝑖

where Color𝑖 denotes the RGB value retrieved from the 𝑖-th image. This 
fusion mechanism ensures that color assignment originates from geo­
metrically optimal views, thereby enhancing both the visual fidelity and 
semantic clarity of the reconstructed point cloud. By aligning multi-
frame image data with the reconstructed geometry, a 3D colorized 
structural model is generated. Simultaneously, incorporating segmen­
tation masks enables the construction of a high-precision 3D semantic 
crack model. The integration of these two components results in a 
unified 3D colorized and semantic crack model, enabling accurate 
restoration of surface textures and detailed crack characterization, and 
providing a robust foundation for automated geometric measurement. 

3.4 . Automatic measurement of crack geometric properties

After obtaining a 3D point cloud enriched with semantic crack la­
bels and real-world scale, the next step is the automatic measurement of 
crack width and spatial location. While direct manual measurement by 
selecting crack edge points is possible, this approach is subjective and 
time-consuming, especially when evaluating numerous cracks. More im­
portantly, the reconstructed point cloud has a precision at the millimeter 
level, and the uncertainty caused by its discretization introduces mea­
surement errors, which cannot guarantee that crack measurements meet 
millimeter-level precision. To overcome these limitations, as illustrated 
in Fig. 5, a novel fully automated measurement pipeline is developed. 
The proposed framework extracts crack skeletons and edge points from 
2D segmentation masks and maps them back to 3D space using cali­
brated camera parameters. A local crack surface is estimated through 
surface fitting, and the projected edge information is used to determine 
accurate 3D coordinates for width measurement. The final crack width 
is defined as the Euclidean distance between the corresponding 3D edge 
points.

The process starts with estimating the direction of the crack skele­
ton. A local neighborhood around each skeleton point is selected and 
smoothed using a Gaussian filter. The Sobel operator is then applied to 
compute local image gradients, and the averaged gradient yields the 

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 5. Workflow for automatic measurement of crack geometric properties from the 3D semantic crack model, including spatial localization and width estimation.

crack direction vector, which is normalized and used for subsequent 
edge tracing.

Next, the direction vector and its perpendicular direction are em­
ployed to iteratively trace and identify the left and right crack edge 
points in the 2D segmentation mask. To improve the accuracy of 3D edge 
localization, a local surface plane is estimated by least-squares fitting 
to a small neighborhood of the reconstructed 3D semantic point cloud 
around the crack measurement location. The fitted plane is represented 
as 

𝑎𝑥+ 𝑏𝑦+ 𝑐𝑧+ 𝑑= 0
(15)

where 𝐧= [𝑎, 𝑏, 𝑐]⊤ denotes the plane normal vector. Two orthonor­
mal basis vectors 𝐮 and 𝐯 are then constructed such that 𝐮⟂𝐧, 𝐯⟂𝐧, 
and 𝐮⟂𝐯. Using the neighborhood center 𝐩0, which corresponds to the 
crack measurement location, candidate points on the fitted plane are 
generated through a local 2D parameterization: 

𝐩(𝑠, 𝑡) = 𝐩0 + 𝑠𝐮+ 𝑡𝐯
(16)

where 𝐮 and 𝐯 span the local plane.

These sampled points form a constrained candidate set for crack edge 
localization. Using the known camera poses and intrinsic parameters, 
the 2D crack boundary points are mapped into 3D space via inverse per­
spective mapping (IPM) (Bertozz et al., 1998), yielding 3D coordinates 
constrained to the fitted plane. The sampled candidate points are also 
projected onto the fitted plane, and the optimal matching point is iden­
tified based on a minimum-error criterion between the projected crack 
boundary points and the candidate set. The 3D coordinates of the crack 
edge points are thus determined from the matched candidate points, and 
the crack width is computed as the Euclidean distance between the left 
and right edge points.

The proposed automated framework provides a reliable and re­
peatable solution for simultaneously extracting crack width and 3D 
positional information from semantically segmented point clouds. This 
significantly improves processing efficiency and enables comprehensive 
crack analysis and quantitative evaluation.

4 . Experiment setup

4.1 . Platforms

This study presents a state-of-the-art 3D reconstruction system based 
on SLAM technology, specifically designed for crack detection and mea­
surement in concrete structures. By seamlessly integrating LiDAR point 
cloud and image data, the system significantly enhances data accu­
racy, enabling precise crack measurements and efficient real-time 3D 
reconstruction. To facilitate real-world applications, a handheld device 

(Fig. 6a) equipped with a global shutter camera, lens, LiDAR, and IMU 
was developed, as detailed in Table 2.

The LiDAR captures precise point-cloud data while the camera is 
utilized for high-resolution image acquisition. The IMU records the high-
frequency motion changes of the device, and the industrial computer 
coordinates system operations and stores the collected data. The de­
vice is powered by an Intel i7-1265UE CPU with 32 GB of RAM and 
an integrated power supply. This integration of components ensures 
both precision in crack quantification and the robustness of the 3D 
reconstruction process. 

4.2 . Model implementation

All segmentation and reconstruction tasks were executed on a work­
station running Ubuntu 22.04 LTS, configured with an Intel i9-13900K 
CPU, 128 GB of RAM, and an NVIDIA RTX 4090 GPU with 24 GB VRAM. 
All deep learning models were implemented using PyTorch 2.0.0 and 
CUDA 11.5.119. The segmentation pipeline followed a two-stage train­
ing strategy: pre-training followed by fine-tuning. In the pre-training 
phase, ten open-source datasets (listed in Table 3) were aggregated and 
partitioned into training and validation sets using an 8:2 split. A batch 
size of 32 was used, with an initial learning rate of 0.01, for 50 training 
iterations. The model checkpoint with the best validation performance 
was retained for subsequent tuning. For the few-shot evaluation in the 
unseen scenario, the manually labeled subset was split into a training 
pool and a fixed test set with a 7:3 ratio. The 10-shot setting randomly 
samples 10 images from the 110-image training pool, the 110-shot set­
ting uses all 110 training-pool images, and the 0-shot setting uses no 
labeled images from the unseen scenario.

Training was conducted with a batch size of 4 and an initial learning 
rate of 0.001, for a total of 200 iterations. After both stages, segmenta­
tion results were further refined by SAM to improve spatial consistency 
and segmentation accuracy. To enhance generalization and reduce 
overfitting, standard data augmentation techniques such as random hor­
izontal and vertical flips, random rotations, and Gaussian blurring were 
applied during training.

The segmentation accuracy was evaluated using the Intersection over 
Union (IoU) of the crack, which measures the pixel-level overlap be­
tween the predicted crack mask and the ground-truth crack mask. It is 
defined as: 

|Mpred ∩Mgt|

IoU =

|Mpred ∪Mgt|
(17)

where Mpred and Mgt denote the sets of pixels labeled as cracks in the 
predicted and ground-truth masks, respectively.

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
P. Deng, J. Yao, C. Li et al.

Fig. 6. Overview of experimental setup and test specimens used in the study.

Table 2 
Specifications of the primary sensors used in the experiments.

Sensor
Type
Specification

LiDAR
Hesai
XT32-M2X

FOV: 360◦× 40.3◦

Angular Res.: 0.18◦× 1.3◦

Ranging Accuracy: 0.5 cm (1𝜎)
Range: 0.5–300 m
Camera
HikRobot
MV-CH120-10GC

Resolution: 4096 × 3000

Lens
HikRobot
MVL-KF1628M-12MPE

Focal Length: 16 mm

IMU
WitMotion
HWT905

Accuracy: 0.05◦

Notes: “FOV” means Field of View; “Res.” means Resolution.

4.3 . Crack segmentation datasets

The experimental dataset used in this work comprises 10 open-source 
datasets, as detailed in Table 3. This dataset contains 9260 RGB im­
ages of varying sizes captured in diverse environments, all annotated 
at the pixel level for cracks. The training and testing datasets for pre­
viously unseen scenarios consist of images captured using a handheld 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Table 3 
Dataset composition.

Crack Dataset
Size
Resolution

Ceramic-Cracks
100
256×256
CFD
118
480×320
Crack500
50
400×400
CrackTree200
206
800×600
DeepCrack
527
544×384
GAPS
544
1920×1080
Masonry
240
224×224
Rissbilder
5591
448×448
Volker
990
448×448
CCSS-DATA
670
544×384
Our dataset
150
4096×3000

device in our experimental setup. Each image was manually annotated 
using the PixelAnnotationTool (Bréhéret, 2017). They have a resolution 
of 4096×3000 pixels and vary in shooting angles, distances, and levels 
of blurriness. The dataset also includes artifacts such as reflective tags, 
shadows, stains, and miscellaneous background objects.

4.4 . Data acquisition from field experiments

The effectiveness of the proposed system for crack detection, lo­
calization, and width measurement was validated through experiments 
conducted on a concrete block and a pedestrian walkway slab along 
railroad tracks (reinforced concrete slab). The experimental subjects are 
shown in Fig. 6(b). The cracks that developed are mainly located at the 
center of the slab, with dimensions of 1580 mm × 300 mm × 80 mm. 
Fig. 6(c) illustrates the concrete block, which is a standard cube with di­
mensions of 300 mm × 300 mm × 300 mm, placed on a trolley. Cracking 
occurred due to bolt pull-out.

During data collection from the pedestrian walkway slab, a self-
developed handheld device, as described in Section 4.1, was directed at 
the pedestrian walkway slab. The data were recorded by rotating around 
the slab in a counterclockwise direction, with the image capture path de­
picted in Fig. 6(d). During data recording, the LiDAR point cloud was 
collected at 10 Hz, IMU data at 200 Hz, and images at approximately 
5 Hz. The total recording time was about 2 minutes. The same proce­
dure was used to collect data from the concrete block. Additionally, to 
verify the feasibility of the crack width measurement method, four ma­
jor cracks were selected on the pedestrian walkway slab. These cracks 
traversed all four faces of the slab.

At intervals of approximately 10 mm along the crack direction, the 
actual crack width was measured using a Dino-Lite AF4915 microscope. 
The measured values were then compared with the 3D crack width in­
formation obtained by the proposed method. To facilitate the matching 
of the actual crack measurements with the corresponding locations in 
the 3D reconstruction results, yellow reflective markers were placed at 
the measurement points, as shown in Fig. 6(b). These markers were used 
only to relocate the microscope measurement points for evaluation and 
were not used in any step of the proposed pipeline. They are not neces­
sary to achieve the reported accuracy and may introduce visual artifacts 
that can even degrade the segmentation of baseline models.

In subsequent experiments, as shown in Fig. 7(a), the markers in the 
scene were kept to reflect realistic surface interference. Although they 
significantly affected the segmentation results of the baseline model, 
the SAM-based refinement maintained stable performance. This enabled 
the automated crack width measurement results to retain submillimeter-
level accuracy, demonstrating the robustness of the proposed method. 
This will be fully demonstrated in Sections 5.1 and 5.2.

5 . Experiment results

5.1 . Results of Image Crack Segmentation

This section first evaluates the effectiveness of the proposed segmen­
tation refinement via SAM approach across various baseline segmen­
tation models. Additionally, an ablation study is presented to analyze 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Sensor | Type | Specification |
| --- | --- | --- |
| LiDAR | Hesai | FOV: 360◦× 40.3◦ |
|  | XT32-M2X | Angular Res.: 0.18◦× 1.3◦ |
|  |  | Ranging Accuracy: 0.5 cm (1𝜎) |
|  |  | Range: 0.5–300 m |
| Camera | HikRobot<br>MV-CH120-10GC | Resolution: 4096 × 3000 |
| Lens | HikRobot | Focal Length: 16 mm |
|  | MVL-KF1628M-12MPE |  |
| IMU | WitMotion<br>HWT905 | Accuracy: 0.05◦ |

### Detected grid for Table 3

| Crack Dataset | Size | Resolution |
| --- | --- | --- |
| Ceramic-Cracks | 100 | 256×256 |
| CFD | 118 | 480×320 |
| Crack500 | 50 | 400×400 |
| CrackTree200 | 206 | 800×600 |
| DeepCrack | 527 | 544×384 |
| GAPS | 544 | 1920×1080 |
| Masonry | 240 | 224×224 |
| Rissbilder | 5591 | 448×448 |
| Volker | 990 | 448×448 |
| CCSS-DATA | 670 | 544×384 |
| Our dataset | 150 | 4096×3000 |

## PDF Page 010

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 7. Examples of result comparisons for crack segmentation tasks. Red boxes indicate areas where our method significantly outperforms compared methods.

the contributions of the proposed modules, including prompt generation 
strategies and the segmentation quality assessment mechanism.

First, DeepLabv3+ (Chen et al., 2018), TransUnet (Iglovikov & 
Shvets, 2018), Swin-Transformer (Liu et al., 2021), and TernausNet 
(Iglovikov & Shvets, 2018; Pantoja-Rosero et al., 2022) were selected as 
baseline models to assess the improvement brought by segmentation re­
finement via SAM. In practical engineering structure damage detection, 
crack image segmentation tasks often require the segmentation model to 
perform pixel-level segmentation of concrete cracks in diverse environ­
ments. To meet these demands, the performance of the networks was 
evaluated and compared under zero-shot, 10-shot, and 110-shot con­
ditions. Table 4 summarizes the IoU scores before and after applying 
segmentation refinement via SAM. The results show that segmentation 
refinement via SAM consistently improves performance across all base­
line models. Under zero-shot conditions, an average improvement of 
approximately 7% in IoU was observed, while under 10-shot condi­
tions, an average improvement of about 5% was achieved. Even under 
110-shot settings, refinement maintained performance gains.

Among all models, DeepLabv3+ combined with SAM refinement 
achieved the highest IoU score of 62.25%. Fig. 7(a) illustrates repre­
sentative segmentation outputs from this configuration. To improve the 
clarity of visual presentation, all examples shown were cropped local 
regions from the original full-resolution images captured by the ac­
quisition device. Despite the presence of challenging conditions such 
as yellow crack labels that negatively impact baseline performance, 
the refined model maintained stable segmentation. Meanwhile, SAM 
effectively enhances segmentation across a range of complex scenar­
ios, including concrete surfaces with crack-like noise, overexposure, 
branching or inclined cracks, sub-pixel-width cracks, occlusions, and 
stain interference. The improvements are particularly pronounced in 
zero-shot and 10-shot settings.

Overall, the integration of foundation models with task-specific mod­
els results in enhanced segmentation quality, reduced reliance on labeled 
data, and increased generalizability to unseen environments (up to 7% 
in IoU). From a practical standpoint, this reduces deployment costs 
and enhances the method’s applicability in engineering contexts. Based 

10 
```

## PDF Page 011

```text
P. Deng, J. Yao, C. Li et al.

Table 4 
Base model segmentation and segmentation refinement via SAM under different 
few-shot settings.

# Shots
Method
IoU (%)
Our refined

Baseline
SAM-refined
IoU gain (%)

0
Swin-Transformer
36.77
44.15
+7.38
TernausNet
42.13
49.92
+7.79
TransUnet
45.28
52.04
+6.76
DeepLabv3+
46.61
53.21
+6.60

10
Swin-Transformer
41.29
45.59
+4.30
TernausNet
45.51
50.83
+5.32
TransUnet
49.77
53.55
+3.78
DeepLabv3+
50.13
55.27
+5.14

110
Swin-Transformer
50.01
54.73
+4.72
TernausNet
57.24
59.18
+1.94
TransUnet
60.38
61.30
+0.92
DeepLabv3+
61.41
62.25
+0.84

Table 5 
Ablation study of proposed modules.

Setting
Prompt
QA
IoU (%)

a
None
×
2.0
b
Fractal Dimension Matrix
×
<5.0
c
Our prompt
×
22.9
d
Our prompt
✓
53.2

Notes: “QA” means quality assessment.

on these findings, DeepLabv3+ was selected as the base model for 
subsequent field experiments.

In addition, to further evaluate the proposed modules, a zero-shot 
ablation study was conducted using four SAM configurations: (a) no 
prompt, (b) fractal dimension matrix-based prompt, (c) pre-training 
based crack-aware prompts without the segmentation quality assess­
ment module, and (d) pre-training based crack-aware prompts with the 
proposed quality assessment module. The results are shown in Table 5.

In the configuration without prompts, SAM failed to identify cracks in 
full-scene images containing diverse background elements. The segmen­
tation output only distinguished between major structural components 
and non-concrete regions, but was unable to detect cracks embedded 
within concrete surfaces due to their subtle and context-dependent 
nature, resulting in an IoU of 2%. As shown in Fig. 7(b), the frac­
tal dimension matrix-based prompt achieves acceptable segmentation 
performance on localized images that contain only cracks and homoge­
neous concrete surfaces. However, in more complex scenes—including 
structural edges, stains, occlusions, or background clutter—this method 
lacks feature selectivity. In such cases, the prompts often activate on 
both crack and non-crack features (e.g., surface noise or unrelated ob­
jects), resulting in segmentation failure (<5% in IoU). These findings 
highlight the limitations of prompt strategies based on full-scene im­
age pre-processing in real-world applications. In contrast, crack-aware 
prompts generated via pre-trained models exhibit greater sensitivity to 
crack-relevant patterns. Nevertheless, without a dedicated quality as­
sessment mechanism, these prompts may cause over-segmentation in 
scenarios involving parallel cracks or interfering features, resulting in 
an IoU of 22.9%. The integration of a segmentation quality assessment 
module significantly mitigates this issue, resulting in more precise and 
reliable crack masks (53.2% in IoU).

In general, it can be noticed that the proposed methods achieve a 
significant performance improvement (up to 50% IoU compared with 
foundation model SAM without special designs). The combined design of 
crack-aware prompting and quality evaluation enables SAM to perform 
effective crack segmentation not only in localized regions, but also in 
full-scene images that include occlusions, stains, and surrounding struc­
tural elements. The proposed prompts are selectively responsive to crack 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

features, effectively suppressing irrelevant background interference and 
enhancing segmentation robustness under complex field conditions.

5.2 . Results of crack localization and automated crack measurement

This section presents the field experiment results for 3D recon­
struction, crack localization, and automated width measurement. As 
described in Section 3, the reconstruction process begins with large-scale 
scene mapping using LiDAR-SLAM, followed by point cloud filtering and 
smoothing using SOR and MLS. Fig. 8(a) illustrates the full reconstruc­
tion pipeline. For targeted evaluation, the reconstructed point cloud was 
cropped to include only the concrete specimens.

Subsequently, multi-sensor fusion was performed following the pro­
cedure detailed in Section 3.3. Keyframes were automatically selected, 
and corresponding images were projected onto the point cloud to gener­
ate a 3D colorized structure model. Crack masks were also projected in 
the same manner to segment crack regions, resulting in a 3D seman­
tic crack model. The final result, shown in Fig. 8(b), is a combined 
3D semantic and colorized crack model that enables precise spatial 
localization of crack information.

With the 3D semantic crack model established, the widths of 15 an­
notated cracks were measured using three approaches: (1) microscope-
based manual measurements as reference values, (2) manual measure­
ment on the point cloud, and (3) automated measurement following the 
workflow described in Section 3.4. A visual comparison of the results is 
presented in Fig. 8(c).

Table 6 summarizes the automated measurement results against the 
reference values. Overall, the proposed framework achieved high mea­
surement accuracy, with an average absolute error below 0.1 mm and an 
average relative error under 15%. The maximum relative error (33.92%) 
was observed for Crack #9, whose reference width was only 0.45 mm, 
corresponding to an absolute error of 0.15 mm. Such large relative errors 
are mainly associated with very small reference widths, where even mi­
nor absolute deviations can lead to inflated percentage errors. For cracks 
narrower than 0.5 mm (e.g., #3, #8, #9, #10, and #13), relative errors 
are therefore higher due to the small denominators, while all absolute 
errors remain below 0.2 mm. These results confirm the feasibility and 
effectiveness of the proposed method for automated crack localization 
and geometric measurement in practical engineering scenarios.

From a methodological perspective, residual measurement errors 
arise from accumulated uncertainties in pixel-level segmentation, 
SLAM-based localization, projection alignment, and algorithmic in­
ference. In addition, the achievable measurement precision is inher­
ently constrained by image spatial resolution at the crack location, 
which is distance-dependent. With the 4096×3000 imaging setup used 
in this study, the horizontal sampling resolution is approximately 
0.069 mm/pixel at an acquisition distance of 0.3 m and decreases to 
approximately 0.113 mm/pixel at 0.5 m. This indicates that long-range 
image acquisition will reduce the attainable sub-millimeter precision 
unless higher optical resolution is employed. Meanwhile, adverse imag­
ing conditions such as motion blur or insufficient illumination in real 
environments may affect the accuracy of crack segmentation. This can 
lead to inaccurate localization of crack boundaries in images, which may 
subsequently propagate into width estimation.

5.3 . Comparative analysis of 3D reconstruction methods

To evaluate the performance of the proposed multi-sensor fusion 
framework in terms of geometric accuracy and robustness, a com­
parative analysis was conducted using the same dataset across three 
representative 3D reconstruction methods: (1) the SfM pipeline imple­
mented via COLMAP (Schönberger & Frahm, 2016; Schönberger et al., 
2016; Zeng et al., 2024), (2) the LiDAR Odometry and Mapping (LOAM) 
method (Zhang & Singh, 2014), and (3) the proposed method integrat­
ing LiDAR, camera, and IMU data. The comparison, detailed in Table 7, 
focuses on four core metrics: geometric accuracy, point cloud density, 

11 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| # Shots | Method | IoU (%) |  | Our refni ed |
| --- | --- | --- | --- | --- |
|  |  | Baseline | SAM-refined | IoU gain (%) |
| 0 | Swin-Transformer<br>TernausNet<br>TransUnet | 36.77<br>42.13<br>45.28 | 44.15<br>49.92<br>52.04 | +7.38<br>+7.79<br>+6.76 |
|  | DeepLabv3+ | 46.61 | 53.21 | +6.60 |
| 10 | Swin-Transformer | 41.29 | 45.59 | +4.30 |
|  | TernausNet | 45.51 | 50.83 | +5.32 |
|  | TransUnet | 49.77 | 53.55 | +3.78 |
|  | DeepLabv3+ | 50.13 | 55.27 | +5.14 |
| 110 | Swin-Transformer | 50.01 | 54.73 | +4.72 |
|  | TernausNet | 57.24 | 59.18 | +1.94 |
|  | TransUnet<br>DeepLabv3+ | 60.38<br>61.41 | 61.30<br>62.25 | +0.92<br>+0.84 |

### Detected grid for Table 5

| Setting | Prompt | QA | IoU (%) |
| --- | --- | --- | --- |
| a | None | × | 2.0 |
| b | Fractal Dimension Matrix | × | &lt;5.0 |
| c | Our prompt | × | 22.9 |
| d | Our prompt | ✓ | 53.2 |

## PDF Page 012

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 8. Schematic of structural reconstruction, crack semantic fusion and crack measurement.

surface roughness, and on-site operational efficiency. It should be em­
phasized that these methods rely on different sensing modalities by 
design. The goal of this comparison is not to claim superiority due to the 
use of additional sensors, but to analyze how different sensing paradigms 
affect reconstruction fidelity and practicality under comparable data 
acquisition conditions.

In terms of geometric accuracy, precise reconstruction is essential 
for effective crack localization and measurement. A pedestrian walkway 
slab width was measured from each reconstructed point cloud and com­
pared with manual ground-truth measurements. As indicated in Table 7, 
the SfM approach lacks absolute scale calibration, rendering geometric 
comparisons infeasible. In contrast, the proposed method demonstrates 

12 
```

## PDF Page 013

```text
P. Deng, J. Yao, C. Li et al.

Table 6 
Automatic crack width measurement results.

Crack ID
(#)

Calculated value
(mm)

Reference value
(mm)

AE
(mm)

RE
(%)

#1
0.59
0.65
0.06
9.09
#2
0.86
0.91
0.05
5.49
#3
0.38
0.56
0.18
32.26
#4
1.18
1.23
0.05
4.22
#5
0.96
0.92
0.04
4.80
#6
1.72
1.43
0.29
20.11
#7
0.66
0.67
0.01
1.49
#8
0.40
0.58
0.18
30.80
#9
0.30
0.45
0.15
33.92
#10
0.20
0.29
0.09
30.56
#11
0.75
0.86
0.11
12.28
#12
1.41
1.49
0.08
5.24
#13
0.32
0.28
0.04
15.94
#14
0.85
0.91
0.06
6.80
#15
0.51
0.52
0.01
2.49

ME
–
–
0.09
14.37

Notes: “AE” means absolute error; “RE” means relative error; “ME” 
means mean error.

Table 7 
Comparison of 3D reconstruction performance across SfM, LOAM, and the 
proposed approach.

Evaluation Metric
SfM
LOAM
Ours

Point Cloud Quality
Point surface density1 ↑ (pts/m2)
165,208.47
1,471,886.13
3,173,144.75
Surface roughness ↓ (mm)
0.279
1.556
0.494
Geometry Accuracy
Geometric dimension (mm)
N/A
393.9
380.5
Mean error ↓ (%)
N/A
3.66
0.13
Efficiency
Computational time ↓ (min)
300.32
11.2
35.13
On-site Inspection
Sensor types
Camera
LiDAR & IMU
Camera & 
LiDAR & IMU
Real-time reconstruction
No
Yes
Yes

1 Surface density is computed with a neighborhood radius of 10 mm.

superior fidelity, achieving sub-millimeter accuracy and outperforming 
the LOAM-based method.

Point cloud density influences the detectability of fine crack de­
tails. SfM reconstructions depend heavily on image resolution, while 
LOAM lacks semantic crack information due to its LiDAR-only setup. 
The proposed method integrates high-resolution image and LiDAR data, 
resulting in a significantly denser and semantically rich point cloud. The 
visual improvements in density are illustrated in Fig. 9. This improve­
ment does not stem from using more sensors per se, but from leveraging 
complementary sensing characteristics: LiDAR provides accurate metric 
geometry, while images contribute high-resolution semantic details.

Surface roughness was assessed by computing the deviation of each 
point from the best-fit plane derived from its local neighborhood. This 
metric reflects local geometric consistency and directly affects crack 
width estimation reliability. The results in Table 7 indicate that the pro­
posed method achieves smoothness on par with SfM, while significantly 
outperforming LOAM.

Regarding on-site efficiency, the proposed method supports real-time 
sparse reconstruction through tightly integrated LiDAR and IMU sensors. 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

This capability significantly reduces the risk of reconstruction failure 
and eliminates the need for re-acquisition in field environments. In 
contrast, SfM methods require dense image overlap and controlled data 
capture, making them sensitive to acquisition conditions and limiting 
their robustness in complex engineering scenarios.

Overall, this comparison highlights the practical trade-offs among 
image-only, LiDAR-only, and multi-modal crack reconstruction 
paradigms in the context of crack inspection. The results demonstrate 
that LiDAR-image fusion provides a favorable balance between geomet­
ric accuracy, semantic richness, and field robustness for millimeter-level 
crack measurement tasks.

6 . Conclusions

This study presents a field-deployable framework for high-
precision crack inspection in concrete structures by integrating robust 
crack segmentation, multi-modal sensing, and 3D geometric analysis. 
Implemented on a portable platform combining a camera, LiDAR, and 
IMU, the proposed system enables accurate and automated crack inspec­
tion under complex real-world conditions. The main contributions are 
summarized as follows:

1. A crack-aware prompt generation strategy with a segmenta­
tion quality assessment module is proposed to effectively extend 
foundation models to crack segmentation, improving robustness 
and generalization in complex and unseen scenarios. Extensive 
experiments on real scene demonstrate a 6% improvement in 
segmentation IoU under zero-shot conditions.
2. A crack-oriented, multi-frame multi-modal fusion framework is 
proposed for 3D crack reconstruction. By integrating RGB im­
agery and LiDAR point clouds, the framework generates dense 
and semantically enriched point clouds at real-world scale, cap­
turing crack geometry and spatial distribution with high fidelity.
3. An automated 3D measurement pipeline is introduced to directly 
quantify crack width and spatial location coordinates from the re­
constructed semantic point cloud, achieving a mean crack width 
estimation error below 0.1 mm.

Overall, the proposed framework represents a meaningful step to­
ward scalable, high-precision, and field-ready crack inspection for con­
crete infrastructure. Despite the encouraging results, several directions 
remain for future research.

First, while the current system is implemented on a handheld plat­
form to verify feasibility, future work will explore deployment on UAVs 
to improve accessibility and efficiency for large-scale structures such as 
bridges and tunnels.

Second, to address challenging imaging conditions commonly en­
countered in practice such as low illumination and camera shake, future 
studies will investigate the integration of hardware-level stabilization, 
adaptive exposure control, and enhanced segmentation robustness.

Third, the achievable accuracy of crack width measurement is inher­
ently constrained by the acquisition distance. For large-scale structures, 
exhaustive close-range scanning of the entire structure is inefficient. 
Future work will therefore explore adaptive scanning and path-planning 
strategies that combine coarse global reconstruction with locally refined 
data acquisition, enabling efficient multi-scale structural modeling.

Finally, while crack width and spatial location can be accurately 
measured within the current framework, crack length is not explicitly 
quantified. Since the engineering significance of crack length mainly lies 
in its temporal evolution, future research will focus on long-term crack 
tracking strategies to characterize crack propagation behavior over time.

13 
```

### Detected grid for Table 6

| Crack ID | Calculated value | Reference value | AE | RE |
| --- | --- | --- | --- | --- |
| (#) | (mm) | (mm) | (mm) | (%) |
| #1 | 0.59 | 0.65 | 0.06 | 9.09 |
| #2 | 0.86 | 0.91 | 0.05 | 5.49 |
| #3 | 0.38 | 0.56 | 0.18 | 32.26 |
| #4<br>#5 | 1.18<br>0.96 | 1.23<br>0.92 | 0.05<br>0.04 | 4.22<br>4.80 |
| #6 | 1.72 | 1.43 | 0.29 | 20.11 |
| #7 | 0.66 | 0.67 | 0.01 | 1.49 |
| #8 | 0.40 | 0.58 | 0.18 | 30.80 |
| #9 | 0.30 | 0.45 | 0.15 | 33.92 |
| #10 | 0.20 | 0.29 | 0.09 | 30.56 |
| #11 | 0.75 | 0.86 | 0.11 | 12.28 |
| #12 | 1.41 | 1.49 | 0.08 | 5.24 |
| #13<br>#14 | 0.32<br>0.85 | 0.28<br>0.91 | 0.04<br>0.06 | 15.94<br>6.80 |
| #15 | 0.51 | 0.52 | 0.01 | 2.49 |
| ME | – | – | 0.09 | 14.37 |

### Detected grid for Table 7

| Evaluation Metric | SfM | LOAM | Ours |
| --- | --- | --- | --- |
| Point Cloud Quality<br>Point surface density1 ↑ (pts/m2) | 165,208.47 | 1,471,886.13 | 3,173,144.75 |
| Surface roughness ↓ (mm) | 0.279 | 1.556 | 0.494 |
| Geometry Accuracy |  |  |  |
| Geometric dimension (mm) | N/A | 393.9 | 380.5 |
| Mean error ↓ (%) | N/A | 3.66 | 0.13 |
| Efficiency<br>Computational time ↓ (min) | 300.32 | 11.2 | 35.13 |
| On-site Inspection |  |  |  |
| Sensor types | Camera | LiDAR &amp; IMU | Camera &amp; |
|  |  |  | LiDAR &amp; IMU |
| Real-time reconstruction | No | Yes | Yes |

## PDF Page 014

```text
P. Deng, J. Yao, C. Li et al.

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Fig. 9. Comparison of 3D reconstruction results between our method and the SfM-based COMLAP method.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgment

This work was supported by National Natural Science Foundation 
of China (Project No. 52308225, 2022HWYQ04) and Natural Science 
Foundation of Hunan Province, China (Project No. 2023JJ40721). Their 
support is gratefully acknowledged. The authors also acknowledge Prof. 
Takashi Matsumoto from Hokkaido University for fruitful discussions.

References

Ahn, S. J., Yoo, J., Lee, B. G., & Lee, J. J. (2005). 3D surface reconstruction from scat­

tered data using moving least square method. In F. Roli, & S. Vitulano (Eds.), Image 
analysis and processing – ICIAP 2005 (pp. 719–726). Berlin, Heidelberg: Springer Berlin 
Heidelberg.
Balta, H., Velagic, J., Bosschaerts, W., Cubber de, G., & Siciliano, B. (2018). Fast statistical 

outlier removal based method for large 3 point clouds of outdoor environments. Ifac-
papersonline, 51(22), 348–353. https://doi.org/10.1016/j.ifacol.2018.11.566
Bertozz, M., Broggi, A., & Fascioli, A. (1998). Stereo inverse perspective mapping: Theory 

and applications. Image and Vision Computing, 16(8), 585–590.
Bréhéret, 
A. 
(2017). 
Pixel 
annotation 
tool. 
https://github.com/abreheret/
PixelAnnotationTool. 
Cha, Y. J., Choi, W., & Büyüköztürk, O. (2017). Deep learning-based crack damage de­

tection using convolutional neural networks. Computer-Aided Civil and Infrastructure 
Engineering, 32(5), 361–378. https://doi.org/10.1111/mice.12263. 
Chaiyasarn, K., Khan, W., Ali, L., Sharma, M., Brackenbury, D., & Dejong, M. (Jul 2018). 

Crack detection in masonry structures using convolutional neural networks and sup­
port vector machines. In J. Teizer (Ed.), Proceedings of the 35th International Symposium 
on Automation and Robotics in construction (ISARC) (pp. 118–125). Taipei, Taiwan: 
International Association for Automation and Robotics in Construction (IAARC). ISSN: 
2413-5844.
Chen, L. C., Zhu, Y., Papandreou, G., Schroff, F., & Adam, H. (2018). Encoder-decoder 

with atrous separable convolution for semantic image segmentation. In V. Ferrari, 
M. Hebert, C. Sminchisescu, & Y. Weiss (Eds.), Computer vision – ECCV 2018 (pp. 
833–851). Cham: Springer International Publishing.
Chun, P. J., & Kikuta, T. (2024). Self-training with Bayesian neural networks and spa­

tial priors for unsupervised domain adaptation in crack segmentation. Computer-Aided 
Civil and Infrastructure Engineering, 39(17), 2642–2661. https://doi.org/10.1111/mice.
13315. 

Deng, L., Sun, T., Yang, L., & Cao, R. (2023). Binocular video-based 3D reconstruction and 

length quantification of cracks in concrete structures. Automation in Construction, 148, 
104743. https://doi.org/10.1016/j.autcon.2023.104743. 
Ding, W., Yang, H., Yu, K., & Shu, J. (2023). Crack detection and quantification for concrete 

structures using UAV and transformer. Automation in Construction, 152, 104929. https:
//doi.org/10.1016/j.autcon.2023.104929. 
Feng, C. Q., Li, B. L., Liu, Y. F., Zhang, F., Yue, Y., & Fan, J. S. (2023). Crack assessment 

using multi-sensor fusion simultaneous localization and mapping (SLAM) and image 
super-resolution for bridge inspection. Automation in Construction, 155, 105047. https:
//doi.org/10.1016/j.autcon.2023.105047. 
Furgale, P., Barfoot, T. D., & Sibley, G. (2012). Continuous-time batch estimation us­

ing temporal basis functions. In 2012 IEEE International Conference on Robotics and 
Automation (pp. 2088–2095).
Furgale, P., Rehder, J., & Siegwart, R. (2013). Unified temporal and spatial calibration for 

multi-sensor systems. In 2013 IEEE/RSJ International Conference on Intelligent Robots 
and Systems (pp. 1280–1286).
Hu, K., Chen, Z., Kang, H., & Tang, Y. (2024). 3D vision Technologies for a self-developed 

structural external crack damage recognition robot. Automation in Construction, 159, 
105262. https://doi.org/10.1016/j.autcon.2023.105262. 
Iglovikov, V., & Shvets, A. (2018). Ternausnet: U-net with vgg11 encoder pre-trained on 

Imagenet for image segmentation. ArXiv e-prints.
Katz, S., Tal, A., & Basri, R. (2007). Direct visibility of point sets. In ACM SIGGRAPH 

2007 papers (pp. 24–es). Association for Computing Machinery, New York, NY, USA. 
https://doi.org/10.1145/1276377.1276407. 
Kim, H., Sim, S. H., & Spencer, B. F. (2022). Automated concrete crack evaluation using 

stereo vision with two different focal lengths. Automation in Construction, 135, 104136. 
https://doi.org/10.1016/j.autcon.2022.104136
Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolland, C., Gustafson, L., Xiao, T., Whitehead, 

S., Berg, A. C., Lo, W. Y., Dollár, P., & Girshick, R. (2023). Segment anything. 
In Proceedings of the IEEE/CVF International Conference on Computer vision (pp. 
4015–4026).
Koide, K., Oishi, S., Yokozuka, M., & Banno, A. (2023). General, single-shot, target-less, 

and automatic lidar-camera extrinsic calibration toolbox. In 2023 IEEE international 
conference on Robotics and Automation (ICRA) (pp. 11301–11307). IEEE.
Li, Y., Gu, C., Dullien, T., Vinyals, O., & Kohli, P. (2019). Graph matching networks for 

learning the similarity of graph structured objects.
Lin, C., Abe, S., Zheng, S., Li, X., & Chun, P. J. (2025). A structure-oriented loss function 

for automated semantic segmentation of bridge point clouds. Computer-aided Civil and 
Infrastructure Engineering, 40(6), 801–816.
Lin, C., Chen, Y., Itakura, K., Maharjan, S., & Chun, P. J. (2025). Bridge inspection using 

image–point cloud fusion with image filtering, damage detection and 3D registration. 
Automation in Construction, 180, 106538.
Liu, Y. F., Nie, X., Fan, J. S., & Liu, X. G. (2020). Image-based crack assessment of bridge 

piers using unmanned aerial vehicles and three-dimensional scene reconstruction. 
Computer-Aided Civil and Infrastructure Engineering, 35(5), 511–529. https://doi.org/
10.1111/mice.12501. 

14 
```

## PDF Page 015

```text
P. Deng, J. Yao, C. Li et al.

Liu, Z., Lin, Y., Cao, Y., Hu, H., Wei, Y., Zhang, Z., Lin, S., & Guo, B. (2021). Swin trans­

former: Hierarchical vision transformer using shifted windows. In Proceedings of the 
IEEE/CVF international conference on computer vision (ICCV).
Nelder, J. A., & Mead, R. (1965). A simplex method for function minimization. The 

Computer Journal, 7(4), 308–313. https://doi.org/10.1093/comjnl/7.4.308. 
Oh, B. K., Kim, K. J., Kim, Y., Park, H. S., & Adeli, H. (2017). Evolutionary learning based 

sustainable strain sensing model for structural health monitoring of high-rise buildings. 
Applied Soft Computing, 58, 576–585.
Pantoja-Rosero, B. G., Oner, D., Kozinski, M., Achanta, R., Fua, P., Perez-Cruz, F., & 

Beyer, K. (2022). Topo-Loss for continuity-preserving crack detection using deep 
learning. Construction and Building Materials, 344, 128264. https://doi.org/10.1016/j.
conbuildmat.2022.128264. 
Park, H. S., Lee, H. M., Adeli, H., & Lee, I. (2007). A new approach for health moni­

toring of structures: Terrestrial laser scanning. Computer-aided Civil and Infrastructure 
Engineering, 22(1), 19–30.
Park, S. W., Park, H. S., Kim, J. H., & Adeli, H. (2015). 3D displacement measurement 

model for health monitoring of structures using a motion capture system. Measurement, 
59, 352–362.
Pennec, X. (1998). Computing the mean of geometric features application to the mean rotation

(Ph.D. thesis). INRIA.
Sarlin, P. E., DeTone, D., Malisiewicz, T., & Rabinovich, A. (Jun 2020). Superglue: Learning 

feature matching with graph neural networks. In Proceedings of the IEEE/CVF conference 
on computer vision and pattern recognition (CVPR).
Schönberger, J. L., & Frahm, J. M. (2016). Structure-from-motion revisited. In Conference 

on computer vision and pattern recognition (CVPR).
Schönberger, J. L., Zheng, E., Pollefeys, M., & Frahm, J. M. (2016). Pixelwise view selection 

for unstructured multi-view stereo. In European conference on computer vision (ECCV).
Shokri, P., Shahbazi, M., & Nielsen, J. (2022). Semantic segmentation and 3D recon­

struction of concrete cracks. Remote Sensing, 14(22), 5793. https://doi.org/10.3390/
rs14225793. 
Silva, W. R. L. d., & Lucena, D. S. d. (2018). Concrete cracks detection based on deep learn­

ing image classification. Proceedings, 2(8), 489. Multidisciplinary Digital Publishing 
Institute. https://doi.org/10.3390/ICEM18-05387. 
Spencer, B. F., Hoskere, V., & Narazaki, Y. (2019). Advances in computer vision-based civil 

infrastructure inspection and monitoring. Engineering, 5(2), 199–222. https://doi.org/
10.1016/j.eng.2018.11.030. 
Stewart, A. D., & Newman, P. (2012). Laps - localisation using appearance of prior 

structure: 6-dof monocular camera localisation using prior pointclouds. In 2012 IEEE 
international conference on Robotics and Automation (pp. 2625–2632).
Sun, L., Yang, Y., Zhou, G., Chen, A., Zhang, Y., Cai, W., & Li, L. (2024). An integration–

competition network for bridge crack segmentation under complex scenes. Computer-
Aided Civil and Infrastructure Engineering, 39(4), 617–634. https://doi.org/10.1111/
mice.13113. 

Computer-Aided Civil and Infrastructure Engineering 45 (2026) 100019 

Teng, S., Liu, A., Situ, Z., Chen, B., Wu, Z., Zhang, Y., & Wang, J. (2025). Plug-and-play 

method for segmenting concrete bridge cracks using the segment anything model with 
a fractal dimension matrix prompt. Automation in Construction, 170, 105906. https:
//doi.org/10.1016/j.autcon.2024.105906. 
Wang, K., Liew, J. H., Zou, Y., Zhou, D., & Feng, J. (2019). Panet: Few-shot image semantic 

segmentation with prototype alignment. In Proceedings of the IEEE/CVF international 
conference on computer vision (pp. 9197–9206).
Xu, W., Cai, Y., He, D., Lin, J., & Zhang, F. (2022). FAST-LIO2: Fast direct LiDAR-inertial 

odometry. IEEE Transactions on Robotics, 38(4), 2053–2073. https://doi.org/10.1109/
TRO.2022.3141876. 
Yang, X., Li, H., Yu, Y., Luo, X., Huang, T., & Yang, X. (2018). Automatic pixel-level 

crack detection and measurement using fully convolutional network. Computer-Aided 
Civil and Infrastructure Engineering, 33(12), 1090–1109. https://doi.org/10.1111/mice.
12412. 
Zeng, Q., Fan, G., Wang, D., Tao, W., & Liu, A. (2024). A systematic approach to pixel-level 

crack detection and localization with a feature fusion attention network and 3D re­
construction. Engineering Structures, 300, 117219. https://doi.org/10.1016/j.engstruct.
2023.117219. 
Zhang, J., & Singh, S. (2014). Loam: Lidar odometry and mapping in real-time. In Robotics: 

Science and systems (Vol. 2).
Zhang, L., Yang, F., Daniel Zhang, Y., & Zhu, Y. J. (Sep 2016). Road crack detection us­

ing deep convolutional neural network. In 2016 IEEE international conference on image 
processing (ICIP) (pp. 3708–3712. ISSN: 2381-8549.
Zhang, Y., & Yuen, K. V. (2021). Crack detection using fusion features-based broad learn­

ing system and image processing. Computer-aided Civil and Infrastructure Engineering, 
36(12), 1568–1584. https://doi.org/10.1111/mice.12753
Zhang, Z., Shen, Z., Liu, J., Shu, J., & Zhang, H. (2023). A binocular vision-based crack de­

tection and measurement method incorporating semantic segmentation. Sensors, 24(1), 
3. https://doi.org/10.3390/s24010003. 
Zhao, S., Kang, F., & Li, J. (2024). Intelligent segmentation method for blurred cracks 

and 3D mapping of width nephograms in concrete dams using UAV photogramme­
try. Automation in Construction, 157, 105145. https://doi.org/10.1016/j.autcon.2023.
105145. 
Zhou, Z., Zhang, J., & Gong, C. (2022). Automatic detection method of tunnel lin­

ing multi-defects via an enhanced you only look once network. Computer-Aided
Civil and Infrastructure Engineering, 37(6), 762–780. https://doi.org/10.1111/mice.
12836. 
Zhou, Z., Zhang, J., & Gong, C. (2023). Hybrid semantic segmentation for tunnel lining 

cracks based on swin transformer and convolutional neural network. Computer-Aided 
Civil and Infrastructure Engineering, 38(17), 2491–2510. https://doi.org/10.1111/mice.
13003. 

15 
```
