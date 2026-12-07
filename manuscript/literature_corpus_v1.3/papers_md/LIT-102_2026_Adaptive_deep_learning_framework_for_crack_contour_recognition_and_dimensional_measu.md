---
paper_id: "LIT-102"
original_filename: "2026 Adaptive Deep Learning Framework for Crack Contour Recognition and Dimensional Measurement in Concrete Structures.pdf"
original_relative_path: "papers/2026 Adaptive Deep Learning Framework for Crack Contour Recognition and Dimensional Measurement in Concrete Structures.pdf"
original_pdf_sha256: "30f55facbcd52c468e6bc859d8998fd7523901fc5ead0aadc33b8ab48110b7eb"
title: "Adaptive deep learning framework for crack contour recognition and dimensional measurement in concrete structures"
authors: "Duan, Zhijie and Cai, Zhen and Li, Quanming and Liu, Yiding and Mao, Yuxiang and Zhou, Xiaorong"
year: 2026
journal_or_conference: "Construction and Building Materials"
doi: "10.1016/j.conbuildmat.2026.145400"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Construction and Building Materials 512 (2026) 145400 

Contents lists available at ScienceDirect

Construction and Building Materials

journal homepage: www.elsevier.com/locate/conbuildmat

Adaptive deep learning framework for crack contour recognition and 
dimensional measurement in concrete structures

Zhijie Duan a,c, Zhen Cai a, Quanming Li a,*, Yiding Liu a, Yuxiang Mao b, Xiaorong Zhou d

a School of Civil Engineering, North China University of Technology, Beijing 100144, China
b Wuhan University, Wuhan, Hubei 430072, China
c Sichuan Energy Internet Research Institute, Tsinghua University, Chengdu 610213, China
d Nanchang University, Nanchang, Jiangxi 330031, China

A R T I C L E I N F O

A B S T R A C T

Cracks in concrete structures are key indicators of deterioration, yet reliable recognition across scales, from mm- 
scale hairline cracks to cm-scale fractures, remains difficult due to pronounced cross-scale appearance variation 
and topological complexity. This study presents an adaptive deep-learning framework that unifies crack locali­
zation, contour segmentation, and dimensional measurement. For efficient localization, deformable convolutions 
are integrated into YOLOv8 to form DCNv4-YOLOv8, improving sensitivity to slender and irregular cracks. For 
contour delineation, a CM-DeepLabv3 + network is proposed by embedding a multi-scale magnification atten­
tion module (MSA) and a continuity-aware module (CAM), enabling instance-adaptive scale emphasis and 
connectivity-preserving refinement. The resulting masks are fused with RGB-D data through 2D-to-3D back- 
projection, and the reconstructed crack point clouds are subsequently refined by point densification and sta­
tistical outlier removal. Crack length and aperture are then quantified from the extracted crack skeleton and its 
orthogonal cross sections. Experiments show that DCNv4-YOLOv8 improves mAP50–95 by 5.4 % over the 
YOLOv8 baseline, while CM-DeepLabv3 + increases mIoU from 72.6 % to 80.5 %. Field and laboratory specimen 
validations confirm millimeter-level aperture estimation and centimeter-level length measurement accuracy, 
demonstrating robust performance across diverse crack scales and scenarios.

Keywords:
Crack detection
Image segmentation
Attention-guided multi-scale magnification
3D point cloud
Concrete structures

1. Introduction

Cracking in concrete is a core concern in the structural health 
monitoring of concrete structures (e.g., tunnels, bridges, buildings), as it 
directly affects the long-term operational safety of structures. The 
occurrence of cracks signals reductions in structural strength and 
durability and may ultimately lead to diminished safety and a shortened 
service life of the structure [1]. Under the combined effects of sustained 
gravity loads, fluctuating water levels, and material aging, the formation 
of cracks is almost inevitable. Crack detection is therefore an essential 
component of structural safety monitoring [2]. Cracks exhibit significant 
variation in both morphology and size. Morphologically, crack propa­
gation accompanied by stress redistribution is inherently stochastic, 
yielding diverse crack topologies (e.g., discontinuities and intersections) 
and typically irregular, randomly distributed shapes [3]. From a 
dimensional perspective, the planar dimensions of an individual crack 
(e.g. its length and trace width) are much greater than its aperture, 

* Corresponding author.
E-mail address: lqmncut@163.com (Q. Li). 

evidencing pronounced multiscale behavior. In practice, cracks can 
range from clearly visible macro-cracks to very fine cracks with small 
apertures, posing severe challenges for accurate identification and 
measurement.

Traditionally, crack data acquisition has relied primarily on manual, 
contact measurements, such as scanline sampling [4] and window 
sampling [5,6]. However, these methods are time-consuming and inef­
ficient, and their accuracy depends heavily on inspectors’ expertise and 
subjective judgment [7]. To overcome the limitations of manual mea­
surement, computer vision-based automatic recognition algorithms 
have advanced rapidly in recent years and can be broadly categorized 
into edge-detection methods and modern deep-learning approaches [8, 
9]. Classical edge detectors, such as the Canny algorithm [10] and the 
Laplacian operator [11], delineate object boundaries by identifying 
salient changes in pixel intensity [12]. Although such algorithms are 
structurally simple and computationally efficient, they typically require 
repeated, image-specific parameter tuning to accommodate background 

https://doi.org/10.1016/j.conbuildmat.2026.145400
Received 4 November 2025; Received in revised form 19 December 2025; Accepted 22 January 2026  

Available online 27 January 2026 
0950-0618/© 2026 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

variations [13], and their performance often degrades under uneven 
illumination, shadow interference, and in the presence of hairline 
cracks. Consequently, they are often inadequate for robust crack seg­
mentation in complex scenes [14].

With the rapid advancement and widespread adoption of machine 
learning, deep learning algorithms, particularly those based on con­
volutional neural networks (CNNs), have provided a powerful theoret­
ical framework and technical support to address the aforementioned 
challenges [15]. Deep learning has been widely applied to object 
detection tasks in computer vision, enabling precise identification and 
localization of specific objects in images, and markedly improving the 
accuracy and efficiency of recognition systems. In the field of concrete 
structural health monitoring, deep learning methods have been 
employed for real-time detection of damage or anomalous regions (such 
as cracks) in infrastructures such as bridges and buildings. For example, 
the R-CNN family of algorithms [16] and its subsequent improvements, 
Faster R-CNN [17]
and Mask R-CNN [18], constitute region 
proposal-based two-stage detectors that excel in detection accuracy. In 
contrast, single-stage approaches such as RetinaNet [19] and the YOLO 
series [20] offer superior detection speed. Gavilan [21] employed 
multi-directional non-maximum suppression to extract candidate crack 
targets and developed a linear support vector machine (SVM) classifier 
to categorize different crack types. Prasanna [22] proposed a machine 
learning-based approach integrating multiple features to design a 
spatially demodulated multi-feature classifier for concrete bridge cracks, 
achieving high classification accuracy. Li [23]
introduced a 
texture-based nonlinear SVM, providing a more comprehensive 
approach to crack analysis. Liu [24] designed a YOLOv8-based damage 
detection algorithm for wind turbines, achieving an average accuracy of 
79.9 %.
Nevertheless, owing to the diversity of application scenarios and 
differences in task requirements, general-purpose object detection al­
gorithms still require targeted optimization during design and deploy­
ment. Dung [25] employed a Fully Convolutional Network (FCN) for 
pixel-level crack detection. Although this method performed well for 
large cracks, it is insensitive to fine details and often fails to accurately 
capture subtle cracks. Liu [26] proposed a U-Net-based crack detection 
model, showing that the encoder architecture and network depth 
significantly influence accuracy and can be adapted to different crack 
types. Li [27] defined faint cracks with inconspicuous gaps and widths 
smaller than 0.5 mm as weak-feature cracks, which account for less than 
1 % of the total pixels in high-resolution images; detecting such 
sub-millimeter cracks remains challenging due to their small feature 
scale, low contrast against the background, and severe class imbalance 
[3,28]. However, the cracks in our field data mainly span the 
millimeter-to-centimeter range; therefore, in this paper we use the term 
hairline cracks to refer to millimeter-scale cracks with weak visual cues, 
and sub-millimeter micro-cracks are not explicitly investigated. To 
enhance feature perception, attention mechanisms have been incorpo­
rated into deep learning frameworks, and refined crack-contour seg­
mentation methods have been developed, such as DenseNet [29] and 
ARD U-Net [30]. However, these approaches predominantly capture 
local crack cues and cannot adequately represent global crack continu­
ity, leading to fragmented and discontinuous contours. Vaswani [31]
introduced Transformer architectures into crack segmentation tasks, 
improving performance via enhanced global context modeling and 
long-range dependency handling. Similarly, Wang [32] employed a hi­
erarchical Transformer encoder to extract multi-scale features and a 
top-down decoder with lateral connections for feature fusion, enabling 
more accurate concrete crack segmentation. Despite these advances, 
recognizing thin cracks with weak visual cues and preserving their 
continuity under cross-scale conditions remain challenging. In partic­
ular, developing models with strong robustness and generalization 
capability continues to be a key issue requiring breakthroughs. In this 
context, Yao [33] proposed a multi-level defect fusion segmentation 
network (MDFNet) that improves surface-defect recognition through a 

detection segmentation synergy framework. Their method integrates a 
YOLO-based detection branch with a U-shaped segmentation branch and 
enhances detection 
robustness via prediction-box fusion and 
copy-pasting region augmentation, while attention mechanisms are 
incorporated to strengthen multi-scale feature representation and 
boundary characterization. Although such detection and segmentation 
pipelines achieve strong performance in 2D defect detection and seg­
mentation, they still primarily focus on producing 2D recognition out­
puts and do not explicitly address the coupled requirements of 
cross-scale crack continuity preservation and quantitative geometric 
measurement in metric units, which are essential for engineering 
assessment.

In addition to crack contour recognition, accurately determining 
crack dimensions is critical in practice for devising and implementing 
effective repair interventions. Although crack detection methods based 
on two-dimensional (2D) images combined with deep learning offer 
high cost-effectiveness, the lack of depth information limits their ability 
to quantitatively evaluate crack dimensions. An RGB-D camera, 
composed of an RGB imager and a depth sensor unit, can simultaneously 
acquire color and depth information of a scene. Owing to its ability to 
rapidly and accurately acquire three-dimensional (3D) scene data, it has 
been widely applied in robotics, autonomous driving, and structural 
health monitoring [34,35]. In object size measurement tasks, ap­
proaches that fuse depth information generally outperform conventional 
segmentation-only methods [36]. Giulietti [37] developed a concrete 
surface crack measurement system based on RGB-D imaging and se­
mantic segmentation for high-precision assessment. Beckman [38]
presented an RGB-D and R-CNN based method for detecting and quan­
tifying concrete spalling damage, enabling effective estimation of both 
damage volume and its maximum depth of structural deterioration. 
Despite these advances, accurately mapping 2D crack contours obtained 
via image segmentation onto 3D point cloud models for subsequent 
dimensional metrology remains a key technique under active develop­
ment. Accordingly, it is necessary to develop an integrated approach 
that fuses 2D crack contours with 3D depth information to enable pre­
cise measurement of geometric quantities such as crack length and 
aperture.

To address the challenge of accurate cross-scale crack recognition 
and quantitative assessment, this study proposes a holistic adaptive deep 
learning framework. Moving beyond isolated segmentation algorithms, 
this work integrates “fast localization and fine-grained segmentation” 
into a unified pipeline tailored for engineering practicality. By intro­
ducing deformable convolution kernels, a deep learning model capable 
of adaptively capturing irregular crack locations is constructed. In tan­
dem, we design an attention guided adaptive multi scale magnification 
strategy and a continuity aware module to achieve fine segmentation of 
crack contours. The proposed system enables automated, millimeter- 
level dimensional measurement of cracks ranging from hairline (milli­
meter-scale) cracks to large fractures, significantly enhancing the reli­
ability of infrastructure safety assessment.

2. Methodology

2.1. Motivation for the Adaptive Multi-Scale Magnification Strategy

In the analysis of structural surface crack images, a principal chal­
lenge lies in the inherent multi-scale characteristics of cracks. Small 
cracks (with apertures at the millimeter scale) represent microscale 
features, whereas large cracks (with apertures ranging from centimeters 
to meters) correspond to macroscale features. This significant variation 
in scale poses considerable difficulty in accurate feature extraction and 
data annotation across different crack sizes. Witkin [39] introduced the 
scale-space theory, wherein an image is progressively smoothed to 
construct a multi-level scale space and features are analyzed at different 
scales to achieve a more comprehensive understanding of the target 
structure, as in Eq. (1): 

2 
```

## PDF Page 003

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

L(x, y, σ) = g(x, y, σ)⋅f(x, y)
(1) 

In Eq. (1), the scale space of an image f(x, y) is defined as a function 
L, where x and y denote the spatial coordinates of the image, and σ is the 
scale-space factor. At small scales (corresponding to higher magnifica­
tion levels), fine details of the image such as crack edges and surface 
textures become perceptible. In contrast, larger scales capture the 
overall structure of the image, including shape and contour. The scale- 
space approach is biologically inspired and resembles the receptive- 
field organization of biological visual systems [40], enabling feature 
capture across hierarchical levels and thereby avoiding “seeing only 
details and losing the whole” or “retaining only the whole while ignoring 
details” [41].

Fig. 1 illustrates the multi-scale space effects of cracks with varying 
sizes. As shown in Fig. 1(a), the image at native resolution contains 
numerous tiny and dense cracks. These early-stage cracks have 
extremely low visibility, making their contours difficult to delineate 
accurately and thereby degrading dataset annotation quality.

An intuitive remedy is to uniformly magnify the entire image to 
improve the clarity of these minute features. However, magnification is 
not a tool that can be used indefinitely. Fig. 1(c) demonstrates the visual 
effects of enlarging a single crack at different magnification levels, i.e., 
at different pixel scales. It can be observed that continuous magnifica­
tion beyond a certain threshold leads to severe pixilation and artifacts, 
which instead blur the crack edges and interfere with accurate feature 
recognition. By studying images of geological discontinuities across 
scales, Wang [28] showed that increasing image detail capacity (e.g., 
resolution, PPM) does not always benefit semantic segmentation 
models. As image magnification increases, noise is amplified as well, 
leading to more false positives. They further pointed out that applying a 
scale-space factor slightly below a critical value (σc) for multi-scale 
processing can improve feature learning and recognition accuracy.

To mitigate the influence of multi-scale space effects in images, some 
researchers have adopted scale-hybrid data augmentation techniques to 
improve the recognition of narrow and elongated geometric boundaries 
[42,43]. From the training perspective of deep learning models, the 
closer the image scale and feature encountered during training are to 
those of the test data, the stronger the model’s predictive capability will 
be. Although data augmentation typically enhances generalization in 
data-scarce regimes, its benefits often exhibit rapidly diminishing 
returns as augmentation strength or dataset size increases [44]. More­
over, aggressive augmentation strategies, while reducing generalization 

error, may introduce discrepancies from the real data distribution [45], 
thereby limiting attainable gains in predictive accuracy. Consequently, 
augmentation alone is insufficient to address the recognition challenges 
caused by the multi-scale space effects in images.

The multi-scale nature introduces a trade-off among feature visibil­
ity, computational cost, and image fidelity [46–48], necessitating 
identification of an optimal magnification factor and its applicable 
range. Moreover, crack complexity is not invariably global. As illus­
trated in Fig. 1(b), specific segments of a primary crack may branch into 
intricate and fine sub-cracks. In such cases, globally magnifying the 
entire image not only leads to unnecessary computational overhead but 
may also cause the loss of crucial global contextual information sur­
rounding the crack. This observation suggests that a superior strategy is 
local magnification [49,50], focusing attention exclusively on regions of 
interest that contain complex details. Based on this insight, we propose a 
content-aware adaptive multi-scale magnification strategy that adap­
tively selects between global and local magnification and assigns 
appropriate scale weights to different regions.

2.2. Overall Architecture

Based on the adaptive multi-scale magnification strategy, we develop 
a novel method for crack contour recognition and dimensional mea­
surement in concrete structures. The overall framework is shown in 
Fig. 2, which consists of four main stages:

Stage 1: Localization and Detection.
A DCNv4-YOLOv8 model is constructed by incorporating deformable 
convolution to leverage the detection speed advantage of the YOLO 
series. The model performs rapid localization of potential crack regions 
on global images. The candidate regions are then divided into patches, 
where pure background blocks are removed, and only valid sub-images 
containing cracks are retained.

Stage 2: Contour Segmentation.
A CM-DeepLabv3 + segmentation model integrating the proposed 
adaptive multi-scale magnification strategy and a continuity-aware 
module is developed. The filtered sub-images together with their cor­
responding global coordinates are input to perform fine local segmen­
tation and produce pixel-level binary masks. After segmentation, the 
local masks are spatially registered and stitched according to their 
original coordinates and adaptive magnification factors to reconstruct 
the global crack contour image.

Fig. 1. Multi-scale space effects of cracks with different sizes.

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 2. Overall framework of the crack detection and dimensional measurement method.

4 
```

## PDF Page 005

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Stage 3: Point Cloud Fusion.
Using an RGB-D camera, color and depth data are synchronously 
acquired. With pre-calibrated camera intrinsic and extrinsic parameters, 
crack contour pixels in the 2D masks are back-projected into the 3D 
coordinate system to generate a point cloud model. To enhance point 
cloud quality, radial basis function interpolation and statistical outlier 
removal filtering are applied for densification and denoising, yielding a 
high-density, low-noise crack point cloud model.

Stage 4: Dimensional Measurement.
Based on the reconstructed point cloud model, skeleton extraction 
and orthogonal cross-section analysis is performed to quantify geometric 
parameters such as crack length and aperture.

2.3. DCNv4-YOLOv8 algorithm for rapid crack localization and detection

When processing large-format, high-resolution images, performing 
pixel-level fine segmentation directly on the entire image is computa­
tionally prohibitive and inefficient [46,50]. Considering that most re­
gions are background while cracks occupy only a small portion, Stage 1 
adopts a rapid crack localization strategy to identify candidate crack 
regions, enhance the detection of subtle cracks, and reduce redundant 
computation.

Fig. 4. Deformable convolution sampling method.

In the standard YOLOv8 architecture, the backbone’s C2f module is 
limited in modeling non-rigid, elongated, and geometrically irregular 
crack patterns, mainly because conventional convolutions rely on fixed 
regular sampling grids, which restrict feature representation for fine- 
grained edges and weak crack cues [51]. To improve geometric adapt­
ability, deformable convolution introduces learnable sampling offsets, 
enabling the effective receptive field to adjust with local structure var­
iations [52]. Accordingly, we integrate DCNv4 into the C2f bottleneck 
and construct an enhanced feature extraction unit (DC2f), forming the 
DCNv4-YOLOv8 framework in Fig. 3.

As illustrated in Fig. 4~5, DCNv4 predicts sampling offsets to relo­
cate convolution sampling points from a fixed grid to structure-adaptive 
positions, which helps maintain stable responses along slender and 
curved crack trajectories. Compared with regular convolution, it reduces 
feature dilution caused by background-dominated sampling near thin 
cracks and contour bending regions, and improves localization 

Fig. 5. Standard convolution kernels versus deformable convolution ker­
nels (DCNv4).

Fig. 3. Schematic of the DCNv4-YOLOv8 framework.

5 
```

## PDF Page 006

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

robustness under scale variation. This produces more reliable bounding- 
box proposals for irregular and fine-scale cracks, which is crucial for 
constructing high-quality ROIs for subsequent segmentation. Based on 
the predicted bounding boxes, the localized crack regions are further 
organized into ROI patches via block-based regional selection: pure- 
background blocks are removed and only crack-related sub-images are 
retained. These ROI patches, together with their global coordinates, are 
directly passed to Stage 2 for fine-grained contour segmentation, 
enabling efficient local refinement while preserving global spatial 
consistency.

2.4. Crack contour segmentation model integrating adaptive multi-scale 
magnification strategy and continuity-aware module

YOLO-based detectors can only output bounding boxes of cracks but 
fail to provide precise contour information. DeepLabv3 + [53] is a se­
mantic segmentation model based on an encoder-decoder architecture, 
which introduces a decoder module into DeepLabv3 and incorporates 
Atrous Spatial Pyramid Pooling (ASPP) to achieve multi-scale feature 
fusion, thereby improving segmentation accuracy, particularly in 
boundary regions. To address the challenge of diverse crack sizes, we 

propose an attention module for adaptive multi-scale magnification 
(MSA) together with a continuity-aware module (CAM), and construct 
the CM-DeepLabv3 + segmentation network, as illustrated in Fig. 6.

2.4.1. Adaptive Multi-Scale Magnification Attention Module (MSA)
We propose an adaptive multi-scale magnification strategy driven by 
crack-specific information. Unlike conventional methods that select a 
fixed or single magnification level prior to image input, the proposed 
method embeds scale adaptability as a learnable function within the 
deep learning network. This design enhances the model’s capability to 
detect cracks across multiple scales, particularly improving the recog­
nition of hairline cracks. The key challenge in this process lies in 
adaptively determining the optimal magnification factor for each image.

To quantitatively analyze the influence of input image scaling on 
crack segmentation accuracy and to evaluate the upper bound of seg­
mentation performance under ideal conditions, 600 randomly selected 
crack images were segmented using the traditional DeepLabv3 + model 
under various magnification factors. The segmentation performance and 
computational efficiency were assessed using the Intersection over 
Union (IoU) metric and computational cost, respectively. IoU measures 
the ratio between the intersection and union of the predicted crack 

Fig. 6. CM-DeepLabv3 + network architecture integrating an adaptive multi-scale magnification strategy (MSA) and a continuity-aware module (CAM).

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

region and the ground-truth region and serves as one of the most 
essential evaluation metrics in segmentation tasks. The dataset of 600 
images includes cracks from diverse concrete structures covering a wide 
range of crack scales from millimeter-scale fine cracks to centimeter- 
level large cracks. A detailed description of the dataset is provided in 
Section 3.1.

Based on ground-truth crack contour annotations, let the evaluation 
functionE(I, s) be defined as in Eq. (2). 

E(I, s) = IoU(f(Rs(I)), G), s ∈Seval
(2) 

where, the input image is denoted as I; Seval = {1, 2, 4, 6, 8, 10}is the 
candidate scale set used only for this upper-bound study; Rs(⋅) denotes 
bicubic interpolation for upscaling; f(⋅) denotes the baseline Deep­
Labv3 + model; and Gis the ground-truth contour mask. For each image, 
the model performs an independent forward prediction under each 
magnification factor s. Several evaluation metrics are computed, 
including Precision, Recall, IoU, and Time per Image. This process 
functions as an “ideal scale selector” with prior knowledge of ground- 
truth labels, serving solely for upper-bound analysis of segmentation 
accuracy under different magnification scales.

The results are shown in Fig. 7. Across these 600 images, the mean 
IoU first increases and then decreases as the magnification scale grows, 
reaching the peak segmentation accuracy (mean IoU ≈0.86) within the 
range of 4 × ~ 6 ×and gradually declining at higher scales. Meanwhile, 
the inference time per image increases approximately quadratically with 
magnification, resulting in significant latency and GPU memory con­
sumption. Therefore, to achieve an optimal trade-off between segmen­
tation accuracy and computational cost, the operational magnification 
set in the proposed MSA module is fixed to S
= 1,2,4,6in the following 
design.

Based on the preliminary findings, we internalize the “optimal scale 
selection” as an end-to-end capability within the segmentation network. 
Specifically, within the DeepLabv3 + framework, a Multi-Scale Atten­
tion (MSA) module is embedded after the ResNet50 backbone. The 
working mechanism of MSA consists of three sequential stages: crack 
morphology quantification, adaptive weight generation, and multi-scale 
feature fusion.

Crack Morphology Quantification. The first step is to approxi­
mately and explicitly quantify the aperture of cracks in the feature 
space. During the forward pass, the detector produces Regions of In­
terest (ROIs). For the operational scale set S
= 1, 2, 4, 6, each ROI is 
resized by s ∈S . Based on the gray-level distribution, let the normal­
ized crack probability map Ps(x) be defined as in Eq. (3). 

Ps(x) ∈[0, 1], x ∈RH×W
(3) 

We then binarize Ps(x)to obtain a preliminary crack mask. Let the 
preliminary crack mask Bs(x) be defined as in Eq. (4). 

Bs(x) = [Ps(x) > τw]
(4) 

where τw is a global threshold.

A Euclidean distance transform DT(⋅) is then applied within the crack 
region Ωs = {x|Bs(x) = 1} to estimate the average half-width. Let the 
mean crack width proxy Wsand the normalized relative-width indicator 
ρs be defined as in Eq. (5). Since the distance transform yields the dis­
tance to the nearest background pixel (i.e., half-width), we multiply it by 
2 to obtain a width proxy. 

Ws = 2

∑

DT(Bs)(x), ρs =
Ws
maxu∈SWu

(5) 

|Ωs|

x∈Ωs

here, Ws denotes the estimated mean crack width proxy under scale 
s, and ρs ∈(0,1]is a normalized relative-width indicator for cross-image 
and cross-scale comparison.

Adaptive weight generation. The core of MSA is to map the 
morphology indicator ρs in Eq. (5) to scale-wise attention scores. We 
divide Sinto a low-scale group S low = {1, 2} (context mode) and a high- 
scale group S high = {4, 6} (detail mode). Let the initial scale score­

W(0)

s be defined as in Eq. (6). 

{ s⋅ρs

W(0)

s⋅(1 −ρs)⋅a s ∈Shigh

s∈Slow
(6) 

s
=

where a > 1 is a coefficient mildly favoring high-scale magnification. 
Eq. (6) implements a “Visibility–Resolution Trade-off”: for wide cracks 
(large ρs), low scales receive higher scores to preserve global context; for 
hairline cracks with weak visual cues (small ρs), high scales receive 
higher scores to enhance fine-grained visibility.

To make the weighting learnable while keeping the above physics- 
inspired prior, we introduce a lightweight residual refinement. Let the 
refined scale score Wsand the residual correction ΔWs be defined as in 
Eq. (7). 

Ws = W(0)

s
+ ΔWs, ΔWs = gθ(ρ, es)
(7) 

∑

here ρ = 1

u∈Sρu is an ROI-level morphology descriptor,es is a 

|S|

learnable embedding (or one-hot code) indicating the scale s, and gθ(⋅)is 
a small MLP that outputs a scalar correction for each scale branch.

Let the final scale-attention weights as be defined as in Eq. (8). 

as =
exp(Ws)
∑

u∈Sexp(Wu), s ∈S
(8) 

Multi-scale feature fusion. Given the feature map gs(F)extracted 
from the scale branch s, we perform weighted fusion using the scalar 
weights as. Let the fused feature map Y be defined as in Eq. (9). 

∑

Y =

as⋅gs(F)
(9) 

s∈S

where Y denotes the final fused feature map fed into the decoder. Note 
that as is shared across spatial positions within a ROI, which explicitly 
realizes an instance-adaptive “zoom-in/zoom-out” behavior driven by 
crack morphology.

It is important to distinguish the proposed MSA from traditional 
structures like Feature Pyramid Networks (FPN). FPN employs a static, 
fixed hierarchical architecture that processes all images identically. In 
contrast, MSA is a dynamic, instance-aware mechanism driven by 
physical priors: by explicitly calculating ρsin Eq. (5) and generating 
asthrough Eq. (6)~Eq. (9), MSA adaptively reweights multi-scale fea­
tures at inference time, functionally “zooming in” for hairline cracks 
with weak visual cues and “zooming out” for wider cracks based on their 
Fig. 7. Performance evaluation of DeepLabv3 + for crack contour segmenta­
tion at different image magnification scales.

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

specific morphology.

2.4.2. Continuity-Aware Module（CAM）
To address the issue of contour fragmentation caused by slender 
crack morphology, fragile edges, and locally weak textures, a 
Continuity-Aware Module (CAM) is proposed following the MSA mod­
ule. Unlike the parallel design of MSA, CAM employs a lightweight 
sequence of dilated convolutions. By progressively expanding the 
receptive field across multiple scales, CAM bridges discontinuities and 
preserves through-continuity, thereby improving the topological integ­
rity of the segmented crack regions.

Mathematically, CAM consists of three cascaded 3 × 3 atrous con­
volutions with dilation rates d ∈{1,2,4}. Each layer is followed by batch 
normalization (BN) and ReLU activation. Let an atrous convolution with 
dilation d be denoted by ∗d, and the receptive position P be defined as in 
Eq. (10): 

∑

(W ∗d)(P) =

W(q)Z(p + dq)
(10) 

q∈R

The progressive propagation scheme of CAM is expressed in Eq. (11), 
where R denotes a 3 × 3 regular sampling domain, and the final output 
feature is y = Z(3). 

Z(0) = P(x) x ∈RB×C×H×W 

Z(1) = σ(BN1(W1 ∗1Z(0)))

Z(2) = σ(BN2(W2 ∗2Z(1)))

Z(3) = σ(BN3(W3 ∗4Z(2)))
(11) 

where x is the input feature map fused by the CAM module; P(⋅) is a 1 ×

1 convolution used for channel alignment; W denotes the weights of the 
3 × 3 convolution kernel; ∗1, ∗2, ∗4 indicate atrous convolutions with 
dilation rates 1, 2, and 4, respectively; BN denotes batch normalization 
applied across channels; and σ(⋅) is the nonlinear activation function.

We adopt this specific cascaded configuration with dilation rates 
{1, 2, 4} based on three considerations. First, the rates form a simple 
geometric progression widely used in DeepLab-style architectures [53]. 
This balances local detail extraction with global context modeling while 
avoiding the “gridding” artifacts that typically appear with larger or 
irregular dilation patterns. Second, and most importantly, CAM adopts a 
“relay-style” topological repair mechanism. The serial connection en­
sures that local connectivity recovered by the lower dilation layer (d =

1) serves as the refined input for the subsequent higher dilation layers (d 
= 2and d = 4). This effectively enables the model to trace and bridge 
slender crack discontinuities step-by-step, ensuring superior topological 
integrity compared to simple parallel fusion. Third, using powers of two 
ensures that the receptive fields of successive layers partially overlap but 
are not redundant, expanding the effective receptive field layer-by-layer 
without introducing additional model parameters.

The features extracted by the MSA and CAM modules are finally fed 
to the decoder to obtain the crack contour within each ROI. Overall, the 
synergy between the multi-scale attention strategy and structural con­
tinuity awareness ensures robust segmentation.

2.5. 3D point cloud-based crack size measurement

2.5.1. RGB-D fusion
An RGB-D camera is used to synchronously capture RGB color images 
and depth data in order to achieve more accurate crack size measure­
ment. The previously segmented crack-contour masks are mapped into 
3D space through RGB-D data registration, 2D-to-3D coordinate map­
ping, and point-cloud optimization, resulting in a high-quality 3D crack 
point cloud model.

In our experimental setup, the RGB-D camera intrinsics are fx ≈fy ≈

391.45 with principal point (cx,cy) = (325.17, 239.66). These parame­
ters are used in the pinhole camera model for pixel-to-3D back-projec­
tion (Eq. (13)). In addition, the rigid extrinsic transformation between 
the depth and RGB sensors is denoted as T in Eq. (12), which aligns the 
two modalities before point cloud generation.

Since there exists an inherent physical displacement between the 
RGB camera and the depth sensor, a pre-calibrated rigid transformation 
matrix T is used to transform the point cloud Pdepth from the depth 
camera coordinate system to the RGB camera frame PRGB (Eq. (12)), 
achieving spatial alignment between the two modalities. 

PRGB = T⋅Pdepth
(12) 

⎛

⎞

⎡

⎤

s⋅cy −cx⋅fy

1
fx

−
s
fxfy

⎡

⎤

⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎝

⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎠

⎢⎢⎢⎢⎢⎢⎢⎣

fxfy

⎥⎥⎥⎥⎥⎥⎥⎦

⎡

⎤

X
Y
Z

u
v
1

⎣

⎦= d

u, v

0
1
fy

−cy

⎣

⎦
(13) 

⋅

fy

0
0
1

After spatial alignment, the 2D crack mask can be converted to a 3D 
point cloud using the pinhole camera model. For each pixel coordinate 
(u, v) in the mask, its corresponding depth d is extracted from the 
registered depth image combined with the camera’s intrinsic parameters 
(focal lengthsfx,fyand principal point cx,cy). The 3D coordinate (X, Y, Z) 
in the camera frame are obtained by back-projection using Eq. (13), 
where s denotes the coordinate axis skew coefficient. By iterating 
through all pixels in the mask, the initial 3D crack point cloud set can be 
generated using Eq. (14). 

P i = {(xj, yj, zj)|(uj, vj) ∈Ri, zj = Daligned(uj, vj)}
(14) 

where, P i denotes the 3D point cloud set generated for the i-th crack 
region. (xj, yj, zj) denotes the 3D coordinates of the j-th point in the point 
cloud. Ri denotes the i-th detected crack region, i.e., the set of pixel 
coordinates. Daligned is the depth map that has been registered and 
aligned with the RGB image. Daligned(uj, vj) is the depth value at pixel (uj,
vj) in the registered depth image.

The converted 3D point cloud is then optimized to improve 
completeness and accuracy. To address sparse or hollow areas in the raw 
depth data, a radial basis function (RBF) interpolation algorithm (Eq. 
(15)) is employed to densify the point cloud and reconstruct fine geo­
metric details of the crack. To remove outliers induced by measurement 
noise, a statistical outlier removal (SOR) filter is applied, which exam­
ines the distance distribution between each point and its neighbors (Eq. 
(16)~(17)) to identify and discard statistically inconsistent samples. 
After these processes, a complete and high-density 3D crack point cloud 
model is obtained, as illustrated in Fig. 8. 

∑
n

z(x, y) =

λiϕ(|P −(xi, yi)|)
(15) 

i=1

μd = 1

∑
k

di,j
(16) 

k

j=1

d = 1

∑
k

σ2

(di,j −μd)2
(17) 

k

j=1

where di,j is the distance from point Pi to its j-th nearest neighbor; μd is 
the mean distance from Pi to its k nearest neighbors; σ2

d is the variance of 
these distances, quantifying dispersion. A point Pi is labeled an outlier 
when di > μd + α⋅σd.

In this study, the RBF step is used primarily to fill local holes caused 
by missing RGB-D depth samples and to improve point-cloud 
completeness, rather than to alter crack-aperture geometry. To reduce 
non-physical “bridging” across opposite crack lips, the interpolation is 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 8. 3D point-cloud generation method for cracks.

applied with local support (restricted neighborhoods) on the crack point 
set extracted from the crack-mask back-projection. In addition, to 
minimize potential bias in metric aperture estimation, the aperture 
measurement in Section 2.5.2 is computed from the SOR-filtered point 
cloud for each orthogonal cross-section, while the RBF-densified points 
are mainly used to stabilize completeness and visualization of the 
reconstructed crack point cloud.

2.5.2. Measurement of crack dimension
Based on the reconstructed crack point cloud, we quantify crack 
length and aperture in metric units. Specifically, length is computed as a 
skeleton-based 3D geodesic distance, and aperture is estimated via 
orthogonal cross-section analysis using the SOR-filtered (non-interpo­
lated) points to minimize potential interpolation bias.

In structural safety analysis, accurately quantifying crack dimensions 
is critical. We adopt a skeleton-based crack length measurement 
method. First, the medial axis of the crack point cloud is extracted to 
form a skeleton S = {p1,p2,…,pk}, where pi = (Xi, Yi, Zi) represents the 
ordered coordinates of the skeleton nodes sorted along the crack tra­
jectory. The total physical length L is then computed as the cumulative 
Euclidean distance along the skeleton path, as formulated in Eq. (18): 

∑
k−1

∑
k−1

(Xi+1 −Xi)2 + (Yi+1 −Yi)2 + (Zi+1 −Zi)2
√

L =

(pi+1 −pi)2 =

i=1

i=1

(18) 

This method accurately captures the true arc length of the crack 
regardless of its orientation or tortuosity.

The crack aperture is a local property that varies dynamically along 
the propagation direction. Guided by the extracted skeleton, an 
orthogonal cross-section analysis is adopted. For each skeletal point pi, a 

local tangent vector t→is computed, and a normal plane perpendicular to 

t→is constructed. Intersecting this plane with the SOR-filtered (non- 
interpolated) crack point cloud yields a cross-sectional profile reflecting 
the local morphology. The width of this cross-section represents the 
local aperture wi at point pi. By traversing all key points along the 
skeleton path, the mean aperture w along the entire extension path is 
determined. Fig. 9 illustrates the reconstructed 3D crack model with 
precise dimensional annotations.

3. Experimental setup and evaluation metrics

This section describes the construction of the crack dataset, 

Fig. 9. Method for measuring crack dimension.

experimental environment, evaluation metrics, and the design of base­
line and ablation experiments.

3.1. Dataset and experimental environment

Crack images were collected from concrete structures, including a 
3.0 km underground utility tunnel (a typical concrete structure) in 
Wuhan, China, using a self-developed unmanned inspection vehicle. The 
tunnel environment exhibits challenging real-world conditions, 
including dust-covered concrete surfaces, damp areas with water stains, 
and non-uniform illumination. The ambient illuminance typically 
ranges from 15 to 50 lux. An Intel RealSense D435i depth camera, 
integrating an RGB sensor, stereo imagers, and an infrared projector, 
was rigidly mounted on the vehicle roof (Fig. 10a).

After unified intrinsic and extrinsic calibration, the camera was fixed 
at a constant height and pitch angle, and the vehicle moved steadily 
along the linear tunnel to ensure consistent viewpoints and imaging 
geometry. During the inspection, RGB and depth streams were syn­
chronously recorded. The RGB images of these concrete structures were 
used for crack localization and contour segmentation model training, 
while the depth data were utilized for subsequent geometric metrology.

A total of 400 original crack images were self-collected from an 
underground comprehensive utility tunnel in Wuhan, covering 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 10. Underground utility tunnel inspection vehicle and crack datasets.

10 
```

## PDF Page 011

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

millimeter-scale cracks, large cracks, and intersecting cracks on concrete 
surfaces. The collected images cover a wide range of crack scales, from 
millimeter-scale cracks (< 1 cm) to centimeter-scale cracks, which are 
used for scale category reporting in qualitative comparisons. In addition, 
7499 crack images were gathered from online sources spanning multiple 
scenarios, including building structures, bridge main structures, pave­
ments/roads, and other concrete-surface environments. As summarized 
in Fig. 10(b), the detection dataset contains 7899 images in total, 
including 400 utility-tunnel images (5.1 %), 3106 building-structure 
images (39.3 %), 865 bridge-structure images (11.0 %), 2956 images 
from other concrete-surface scenarios (37.4 %, including pavements/ 
roads and general concrete surfaces), and 572 images exhibiting com­
plex reticular crack patterns (7.2 %). The reticular-pattern subset is re­
ported as a morphology category to highlight complex topology, rather 
than a standalone acquisition scenario. The 400 utility-tunnel images 
were acquired using an Intel RealSense D435i under relatively consis­
tent imaging geometry, whereas the online-sourced images were 
collected under heterogeneous devices and environmental conditions to 
broaden domain coverage and improve generalization. The detection 
dataset was split at the image level into 5792 images for training, 1057 
images for validation, and 1050 images for testing (see Fig. 10b).

For the second-stage crack contour segmentation, a dataset of 32,585 
crack images at different magnification scales was constructed. Among 
them, 600 original-scale images were used, including 400 crack images 
collected from concrete structures (including the underground 
comprehensive utility tunnel in Wuhan) and 200 crack images from 
other structural scenarios. All images were manually annotated with 
precise crack contours. To avoid data leakage and ensure independence 
across magnification levels, the train/validation/test split was per­
formed at the original-image level, and all multi-scale augmented vari­
ants derived from the same original image were kept within the same 
subset, yielding 32,585 labeled samples overall (22,809 for training, 
6517 for validation, and 3259 for testing).
The experiments were implemented in PyCharm under Windows 11, 
using an NVIDIA GeForce RTX 4060 Laptop GPU for model training and 
validation. The framework automatically selected the most suitable 
optimizer for training. Detailed image parameters and network hyper­
parameters used for model training are summarized in Table 1.

3.2. Evaluation metrics

Multiple key metrics were adopted to comprehensively evaluate the 
proposed crack detection and localization model, and the contour seg­
mentation algorithms. For crack object detection, the evaluation was 
based on Precision, Recall, and mean Average Precision (mAP), as 
defined below: 

Precision =
TP
TP + FP
(19) 

Recall =
TP
TP + FN
(20) 

∑
n

APi

i=1

mAP =

n
(21) 

Table 1 
Hyperparameter settings for network training.

Crack Detection Stage
Crack Contour Segmentation Stage

Parameter
Configuration
Parameter
Configuration
Image Size
640 × 640
Image Size
256 × 256
Batch Size
16
Batch Size
8
Epoch
225
Epoch
100
Optimizer
Auto
Optimizer
Auto
Initial Learning Rate
0.01
Initial Learning Rate
0.001
Final Learning Rate
0.01
Final Learning Rate
0.001

where, TP denotes the number of positive instances correctly predicted 
as positive, whereas FP denotes the number of negative instances 
incorrectly predicted as positive. FN denotes the number of positive 
instances incorrectly predicted as negative.

For contour segmentation, pixel-level metrics were adopted to assess 
the accuracy of crack region delineation. The mean Intersection over 
Union (mIoU) measures the model’s segmentation performance across 
all images. The Dice coefficient, as the harmonic mean of Precision and 
Recall, jointly reflects the accuracy and completeness of the predicted 
region, which is especially important for slender and irregular crack 
structure. Additionally, the Boundary F1-score quantifies the consis­
tency between the predicted and ground-truth boundaries. It is calcu­
lated by extracting contour boundaries from both the predicted and 
reference segmentation masks, computing the distance to the nearest 
point on the ground truth, and then deriving the harmonic mean of 
boundary-level Precision and Recall. The corresponding formulas are as 
follows: 

mIoU =
1
k + 1

∑
k

TP
FN + FP + TP
(22) 

i=0

Dice =
2TP
2TP + FP + FN
(23) 

Boundary F1 = 2 × Precision × Recall

Precision + Recall
(24) 

3.3. Ablation experiment design

Based on the YOLOv8 backbone integrated with DCNv4, an ablation 
experiment matrix (A0~A3) for crack location and detection model was 
proposed. 
In 
addition, 
by 
introducing 
the 
CM-Deep­
Labv3 + segmentation model, a two-stage comparison ablation experi­
mental framework was constructed. Except for model structural 
differences, all other training settings including data partition, input 
scale, training epochs, optimizer, and learning rate were kept consistent.

3.3.1. Ablations for crack localization and detection model
To verify the effectiveness of the proposed DC2f module in 
enhancing YOLO model’s ability to extract multi-scale crack features, 
four progressive model configurations (A0~A3) were constructed (see 
Fig. 11). With the YOLOv8 backbone and training scheme fixed, the 
DC2f module was inserted into different levels of feature pyramid: P3 
(small scale), P4 (medium scale), and P5 (large scale) to analyze the 
performance improvements at each level:

A0 model: No DC2f module in P3, P4, P5 level (i.e. baseline 
YOLOv8).

A1 model: DC2f module applied only at the P5 level.
A2 model: DC2f modules applied at P4 and P5 levels.
A3 model: DC2f modules applied at all P3, P4, and P5 levels.
Except for the module configurations, all other experimental condi­
tions were kept identical. In addition, to provide a comprehensive per­
formance comparison, several representative detection models: Faster 
R-CNN [16], SSD, RetinaNet [19], and YOLOv5 [54], were adopted for 
horizontal benchmarking.

3.3.2. Ablations for crack contour segmentation model
The standard DeepLabv3 + network was adopted as the baseline 
model, and the Multi-Scale Attention (MSA) module and Continuity- 
Aware Module (CAM) were progressively integrated to evaluate their 
synergistic effects on crack contour segmentation. In addition, several 
representative edge segmentation models, including FCN [55], U-Net 
[56], YOLOv8-segment, and the traditional Canny algorithm, were 
employed for horizontal comparison. All models were evaluated on the 
same dataset under identical conditions, and the inference time was 
measured as the average processing time per image to ensure 

11 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Crack Detection Stage<br>Parameter<br>Image Size<br>Batch Size | Configuration<br>640 × 640<br>16 | Crack Contour Segmentation Stage<br>Parameter Configuration<br>Image Size 256 × 256<br>Batch Size 8 |  |
| --- | --- | --- | --- |
| Epoch | 225 | Epoch | 100 |
| Optimizer | Auto | Optimizer | Auto |
| Initial Learning Rate<br>Final Learning Rate | 0.01<br>0.01 | Initial Learning Rate<br>Final Learning Rate | 0.001<br>0.001 |

## PDF Page 012

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 11. DCNv4-YOLOv8 model modification modules.

consistency in performance assessment.

4. Experimental results and analysis

4.1. Crack localization and detection: Ablation results and analysis

Fig. 12 presents the ablation results for inserting DC2f module into 
different feature pyramid levels in YOLOv8 model. Compared with the 
baseline model A0, the A3 configuration, which fully integrates DC2f 
module across all pyramid layers, achieves a 5.4 % improvement in 
mAP50–95 and reaches a Precision of 89 %. The performance gains from 
deformable convolution kernels exhibit a progressive yet nonlinear in­
crease. Notably, when DC2f module is deployed on the P3 layer, which is 
responsible for detecting small-scale targets, the model achieves the 
largest single-step improvement (+2.6 % in mAP50–95), indicating that 
the adaptive receptive field of deformable convolution provides a sub­
stantial advantage in handling fine-grained and irregular crack patterns. 
These findings confirm the necessity and effectiveness of incorporating 
DC2f module across multi-scale feature layers.

Table 2 summarizes validation metrics of various crack location and 
detection 
models. 
The 
proposed 
DCNv4-YOLOv8 
outperforms 
competing models in Precision, with a particularly notable improvement 
in mAP50–95, demonstrating superior detection performance and better 
generalization to cracks of varying scales and morphologies. As illus­
trated in Fig. 13, DCNv4-YOLOv8 maintains a higher proportion of 

Table 2 
Evaluation results for different crack detection and localization model.

Model
Precision(%)
mAP50(%)
mAP50-95(%)
Recall (%)

Faster R-CNN
83.8
77.1
48.3
75.9
SSD
80.1
72.6
44.2
70.8
RetinaNet
82.6
75.8
47.5
74.3
YOLOv5
84.1
78.3
49.8
78.0
YOLOv8
86.7
81
58.9
76.0
DCNv4–YOLOv8
89
83.9
64.2
77.9

detections in the high confidence score for test samples Image1~5, and 
uniquely identifies a hairline crack in Image2 that are missed by other 
models. For the representative sample Image3, DCNv4-YOLOv8 ach­
ieves a maximum confidence score of 0.90, underscoring the model’s 
superior bounding box quality and detection reliability compared to 
baseline and conventional methods.

4.2. Crack contour segmentation: Ablation results and analysis

The ablation results for the crack contour segmentation model are 
presented in Table 3 and Fig. 14. The baseline DeepLabv3 + achieves an 
mIoU of 72.6 %, a Dice score of 79.5 %, and a Boundary F1 of 81.8 %. 
With the introduction of the MSA module, the segmentation perfor­
mance improves markedly: the mIoU increases to 79.1 % (+6.5 %), 

Fig. 12. Ablation results for stage-wise integration of the DC2f module.

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Model | Precision(%) | mAP50(%) | mAP50-95(%) | Recall (%) |
| --- | --- | --- | --- | --- |
| Faster R-CNN | 83.8 | 77.1 | 48.3 | 75.9 |
| SSD | 80.1 | 72.6 | 44.2 | 70.8 |
| RetinaNet | 82.6 | 75.8 | 47.5 | 74.3 |
| YOLOv5 | 84.1 | 78.3 | 49.8 | 78.0 |
| YOLOv8 | 86.7 | 81 | 58.9 | 76.0 |
| DCNv4–YOLOv8 | 89 | 83.9 | 64.2 | 77.9 |

## PDF Page 013

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 13. Comparative results of different crack localization and detection models.

while the Dice score and Boundary F1 reach 83.9 % and 84.3 %, 
respectively. The CAM module further enhances the network’s sensi­
tivity to elongated and fragile crack structures, improving mIoU to 
79.6 %, Boundary F1–84.6 %, and achieving the highest Recall 
(86.2 %), indicating improved structural continuity and completeness 
for slender structures. The combined CM-DeepLabv3 + model delivers 
the best performance across all metrics. Meanwhile, although the 

average inference time per image increases slightly to 20.18 ms (a 
66.2 % increase), this trade-off remains acceptable considering the 
substantial gains in segmentation accuracy and boundary precision.

Table 4 presents the comparative performance results of the pro­
posed CM-DeepLabv3 + model and several mainstream segmentation 
models on the test dataset. It can be observed that CM-Deep­
Labv3 + achieves the best results across all major accuracy metrics. 

13 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Table 3 
Evaluation results of the improved modules for crack contour segmentation.

Model
DeepLabv3 +
Multi-Scale 
Attention 
Module

Continuity- 
Aware Module

CM- 
DeepLabv3 +

mIoU (%)
72.6
79.1
79.6
80.5
Dice (%)
79.5
83.9
83.6
84.5
Precision 

77.1
85.2
85.4
85.3

(%)

Recall (%)
83.0
85.1
86.2
86.8
Boundary 

81.8
84.3
84.6
84.9

F1 (%)

Time (ms)
12.12
14.94
13.97
20.18

Compared with the baseline DeepLabv3 + , the mIoU and Dice scores 
improve by 7.9 % and 5 %, respectively. Although YOLOv8-segment 
exhibits lower inference latency, its mIoU and Recall are markedly 
inferior to the proposed method, indicating insufficient pixel-level seg­
mentation capability for fine cracks. The classical Canny algorithm of­
fers the highest inference speed, yet its segmentation accuracy is far 
below that of deep learning-based approaches, making it inadequate for 
engineering applications under complex background conditions. In 
terms of computational efficiency, CM-DeepLabv3 + incurs slightly 
higher inference cost due to the inclusion of additional feature fusion 
and structure-aware branches. Nevertheless, in industrial inspection 
scenarios requiring high reliability, such a modest latency increase is a 
reasonable engineering trade-off for substantial accuracy gains. Fig. 14
(b) illustrates the overall performance across multiple metrics of 

different segmentation models, where CM-DeepLabv3 + encloses the 
largest area, reflecting its balanced performance and overall superiority.

4.3. Analysis of recognition and contour segmentation results for cracks 
at different scales

To further validate the applicability and robustness of the proposed 
adaptive deep learning framework of “fast localization and fine-grained 
segmentation” for cracks of varying scales and morphologies, four 
representative cases were selected from the test dataset for comparative 
evaluation. These correspond to:

(1) mm-scale cracks (Case 1),
(2) cross-scale cracks spanning mm to cm (Case 2),
(3) cm-scale large cracks (Case 3), and
(4) cracks with complex topological structures (Case 4).
The contour segmentation performance of the proposed CM-Deep­
Labv3 + model is compared against DeepLabv3 + (baseline), M-Deep­
Labv3 + (baseline with MSA module), C-DeepLabv3 + (baseline with 
CAM module), YOLOv8-segment, CrackFormer [57], and the traditional 
Canny algorithm.

(Cases 1–2) As shown in Fig. 15(a~b), mm-scale cracks and cross- 
scale patterns are characterized by strong scale ambiguity and 
frequent contour breakpoints. In Case 1, compared with DeepLabv3 +
(62.5/68.7 in IoU/Boundary F1), CrackFormer and YOLOv8-segment 
show more pronounced discontinuities and breakpoints (13.2/15.6 
and 57.1/62.3), while the baseline still presents noticeable contour in­
terruptions on subtle crack regions. After introducing the proposed MSA 

Fig. 14. Ablation study results of the CM-DeepLabv3 + crack contour detection model.

Table 4 
Comparative evaluation of different crack contour segmentation models.

Model
mIoU (%)
Dice (%)
Precision (%)
Recall (%)
Boundary F1
Time (ms)

FCN
68.5
76.6
74.1
79.3
78.2
10.5
U-Net
70.1
78.7
76.5
81.2
80.1
9.8
YOLOv8-segment
64.1
74.1
80.4
68.5
75.1
8.5
DeepLabv3 +
72.6
79.5
77.1
83.0
81.8
12.1
Canny
60.1
None
None
None
None
3.5
CM-DeepLabv3 +
80.5
84.5
85.3
86.8
84.9
20.2

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Model | DeepLabv3 + | Multi-Scale | Continuity- | CM- |
| --- | --- | --- | --- | --- |
|  |  | Attention | Aware Module | DeepLabv3 + |
|  |  | Module |  |  |
| mIoU (%) | 72.6 | 79.1 | 79.6 | 80.5 |
| Dice (%) | 79.5 | 83.9 | 83.6 | 84.5 |
| Precision<br>(%)<br>Recall (%)<br>Boundary<br>F1 (%) | 77.1<br>83.0<br>81.8 | 85.2<br>85.1<br>84.3 | 85.4<br>86.2<br>84.6 | 85.3<br>86.8<br>84.9 |
| Time (ms) | 12.12 | 14.94 | 13.97 | 20.18 |

### Detected grid for Table 4

| Model | mIoU (%) | Dice (%) | Precision (%) | Recall (%) | Boundary F1 | Time (ms) |
| --- | --- | --- | --- | --- | --- | --- |
| FCN | 68.5 | 76.6 | 74.1 | 79.3 | 78.2 | 10.5 |
| U-Net | 70.1 | 78.7 | 76.5 | 81.2 | 80.1 | 9.8 |
| YOLOv8-segment | 64.1 | 74.1 | 80.4 | 68.5 | 75.1 | 8.5 |
| DeepLabv3 + | 72.6 | 79.5 | 77.1 | 83.0 | 81.8 | 12.1 |
| Canny | 60.1 | None | None | None | None | 3.5 |
| CM-DeepLabv3 + | 80.5 | 84.5 | 85.3 | 86.8 | 84.9 | 20.2 |

## PDF Page 015

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 15. Analysis of recognition and segmentation results for cracks at different scales.

15 
```

## PDF Page 016

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

module, M-DeepLabv3 + improves hairline cracks with weak visual 
cues delineation to 73.5/79.3, indicating that adaptive scale re- 
weighting is essential for mm-scale cracks. Furthermore, when CAM 
module is incorporated, contour continuity is further strengthened, 
where C-DeepLabv3 + and CM-DeepLabv3 + achieve 86.2/90.6 and 
92.8/95.7, respectively. A similar observation can be made in Case 2. 
YOLOv8-segment (54.5/46.9) and CrackFormer (50.5/52.6) exhibit 
evident breakpoints at intersections and thin branches, and Deep­
Labv3 + reaches only 60.4/54.8; with MSA module, performance in­
creases 
markedly 
to 
76.5/80.3, 
and 
the 
complete 
CM- 
DeepLabv3 + further reaches 91.8/94.7, enabling stable recovery of 
thin branches and cross-scale structures.

(Cases 3–4) As shown in Fig. 15(c~d), adverse appearance condi­
tions and complex topology further highlight the necessity of continuity- 
aware modeling. In Case 3 with low contrast and noise, YOLOv8- 
segment and CrackFormer present discontinuous contours with dense 
breakpoints (27.6/35.8 and 19.5/14.8), and DeepLabv3 + also exhibits 
severe contour breakage (20.5/29.7). Although MSA module alone im­
proves the results (53.6/50.9), breakpoints still remain. In contrast, 
CAM module provides a decisive improvement by suppressing break­
points 
and 
stabilizing 
long-range 
contours, 
where 
C-Deep­
Labv3 + reaches 93.5/92.1 and CM-DeepLabv3 + maintains the same 
high IoU (93.5) with strong boundary consistency (90.1). In Case 4 with 
topological complexity, YOLOv8-segment and CrackFormer fail to pre­
serve junction connectivity (35.5/40.1 and 24.8/14.4), while M-Deep­
Labv3 + improves to 81.7/85.4; with CAM, connectivity is substantially 
enhanced.

Overall, these results verify a clear contribution chain: MSA module 
mainly alleviates scale ambiguity and enhances representation of subtle 
cracks, CAM module mainly reduces contour breakpoints and preserves 
topological connectivity, and their combination (CM-DeepLabv3 +) 
achieves the most robust and consistently accurate performance across 
scales and challenging conditions.

5. Field testing in concrete structures

5.1. Cross-scale validation using 3D-printed crack specimens

To verify that the proposed method can reliably measure crack ap­
ertures spanning the centimeter-to-millimeter scale, a controlled labo­
ratory validation using a 3D-printed crack specimen was conducted. 
Specifically, several crack-like surface models were fabricated using a 
Kings JS-FGF 4500 3D printer with a nominal printing tolerance of 
±0.1 mm. Each specimen had an overall size of 50 cm × 50 cm and was 
printed using resin material, as shown in Fig. 16.

To simulate the appearance of concrete structures, the specimen 
surface was coated with a concrete-like color, making the visual char­
acteristics closer to those of real concrete backgrounds. A representative 
cross-scale crack, whose aperture transitions from the centimeter level 
to the millimeter level, was selected for validation.

The crack aperture ground truth was extracted directly from the 
digital geometry of the 3D-printed specimen. Specifically, the CAD 
model was imported into Materialise Magics, where aperture values can 
be read accurately at user-specified locations. To capture the cross-scale 
transition in aperture variation, 14 representative sampling points were 
selected along the aperture-varying segment, with denser sampling near 
inflection regions where the aperture changes rapidly. These reference 
values were compared with the aperture profile estimated by the pro­
posed method. The same pipeline as in the validation was applied: crack 
masks were generated by the segmentation model, back-projected to 
reconstruct a crack point cloud, and measured via skeleton extraction 
and orthogonal cross-section analysis (see Fig. 17).

Quantitatively, the reconstructed crack length was 56.2 cm, whereas 
the physical specimen length was 51.7 cm (absolute difference: 4.5 cm). 
To better describe the pronounced transition around a crack aperture of 
10 mm, the aperture profile was partitioned into two regimes corre­
sponding to cm-scale cracks (Regime I) and mm-scale cracks (Regime II). 
In Regime I, the maximum extreme error, mean absolute error, and 
relative error percentage were 1.63 mm, 0.67 mm, and 4.08 %, 
respectively. In Regime II, the corresponding values were 2.54 mm, 
0.59 mm, and 8.59 %, respectively.
Overall, the reference samples are highly consistent with the esti­
mated aperture curve. The proposed method accurately reconstructs the 
decreasing aperture pattern and clearly delineates the cross-scale 
transition.

5.2. Field Testing in an underground comprehensive utility corridor

Two representative cracks were selected for on-site testing in an 
underground comprehensive utility tunnel in Wuhan. RGB images and 
depth data were synchronously acquired using an RGB-D camera. 
Manual measurements of crack dimensions were conducted using a 
vernier caliper. The local aperture was measured at multiple positions 
along the crack trajectory, and the crack length was recorded for com­
parison (Fig. 18).

As shown in Fig. 18(a), Crack 1 exhibits aperture fluctuations along 
its trajectory. The total crack length estimated by the proposed method 
is 25.1 cm, whereas the on-site manual measurement is 19.2 cm, 
showing a certain discrepancy. This discrepancy is mainly related to the 
practical difficulty of manually tracing a tortuous crack path in the field. 
Considering that crack aperture is typically the more critical quantita­
tive indicator for engineering assessment, we primarily validate the 
method by comparing the aperture profile and summary statistics. In 
terms of aperture, the predicted variation trend agrees well with the 
manual measurements, indicating that the proposed method can reliably 
capture local aperture variations along the crack trajectory. For Crack 2 
in Fig. 18(b), the aperture variation is relatively small, and the estimated 
mean aperture is 2.34 mm, close to the manually measured mean value 
of 2.23 mm. These results indicate that the proposed approach enables 
stable crack aperture measurement in real concrete structure scenarios 
and is feasible for practical engineering applications.

6. Conclusions

This study addresses the automated, high-precision identification 
and dimensional measurement of structural cracks in concrete struc­
tures. Considering the pronounced cross-scale characteristics of cracks, 
we propose an adaptive deep learning framework centered on “fast 
localization and fine-grained segmentation”. The main findings and 
conclusions are as follows:

(1) An end-to-end pipeline is developed to integrate crack localiza­
tion, contour segmentation, and dimension measurement, enabling 
automated estimation of crack aperture and length in practical struc­
tural assessments. The proposed MSA module embeds ROI-wise, multi- 
scale magnification attention to adaptively reweight features across 
crack scales, while the CAM module applies cascaded, continuity-aware 
Fig. 16. 3D-printed cross-scale crack specimen and laboratory test setup.

16 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 17. Quantitative comparison between the proposed method and digital-geometry reference values.

17 
```

## PDF Page 018

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

Fig. 18. Comparison between manual measurements and intelligent dimensional measurement results for utility tunnel cracks.

18 
```

## PDF Page 019

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

refinement to suppress breakpoints and preserve contour connectivity. 
These properties are essential for subsequent skeleton extraction and 
orthogonal cross-section measurement.

(2) For crack detection, the proposed localization and detection 
model improves mAP50–95 by 5.4 % over the YOLOv8 baseline, effec­
tively enhancing modeling capability for irregular and small-scale tar­
gets. For crack contour segmentation, the synergistic design of the MSA 
and CAM modules enables the CM-DeepLabv3 + model to achieve an 
mIoU of 80.5 % on the test set, significantly outperforming Deep­
Labv3 + and other comparison methods. The model demonstrated 
strong performance in detecting hairline cracks with weak visual cues, 
maintaining contour integrity, boundary adherence, and cross-scale 
robustness, effectively mitigating discontinuities and missed detections.

(3) The proposed method is validated on both field data and 3D- 
printed laboratory specimens, demonstrating its capability to provide 
reliable quantitative information beyond qualitative visual inspection. 
First, a controlled laboratory test was conducted using a 3D-printed 
cross-scale crack specimen, where aperture reference values were ob­
tained directly from the specimen’s CAD geometry (Materialise Magics). 
Quantitative comparisons at 14 representative locations spanning the 
centimeter-to-millimeter transition show that the proposed reconstruc­
tion and orthogonal cross-section analysis can reliably capture the 
along-crack aperture variation across scales. Second, field tests in an 
underground utility tunnel in Wuhan further demonstrate that the 
proposed approach enables stable crack aperture measurement in real 
concrete structure scenarios and is feasible for practical engineering 
applications.

Future work will extend validation to a broader range of structures 
(e.g., long-span bridges and high-rise facades) to assess robustness under 
diverse conditions. We will also investigate deployment-oriented ac­
celeration (e.g., INT8 quantization and structured pruning) for real-time 
UAV/robot inspection. Notably, RGB-D reconstruction can be chal­
lenged by depth-resolution limits and abrupt geometric discontinuities, 
which may lead to sparse or noisy point clouds in extremely thin 
openings or high-curvature regions. Finally, we will explore edge- 
preserving and discontinuity-aware 3D reconstruction to further 
reduce potential bias in extremely thin or crack regions with high 
curvature.

CRediT authorship contribution statement

Yuxiang Mao: Validation, Supervision. Xiaorong Zhou: Supervi­
sion, Project administration. Zhijie Duan: Writing – review & editing, 
Resources, Funding acquisition, Data curation. Zhen Cai: Writing – 
original draft, Validation, Software, Methodology. Quanming Li: Su­
pervision, Project administration, Methodology. Yiding Liu: Visualiza­
tion, Validation, Methodology.

Funding

This work was supported by the Outstanding Young Scientists Pro­
gram for Beijing Universities (No.: JWZQ20240101017), National Nat­
ural Science Fund of China (grant number 52304202), the National Key 
R&D Program of China under Grant 2023YFB4704404, the Key Science 
and Technology Project of POWERCHINA Ltd (No.: DJ-ZDXM-2024–45), 
and the Research Start-up Fund of North China University of 
Technology.

Declaration of Competing Interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Data availability

Data will be made available on request.

References

[1] Z. O’Brien, O. Darragh, A. Osborne, J. John, E. P´erez Due˜nas, R. Cunningham, 

Y. Li, Automated crack classification for the CERN underground tunnel 
infrastructure using deep learning, Tunn. Undergr. Space Technol. 131 (2022) 
104668, https://doi.org/10.1016/j.tust.2022.104668.
[2] J. Lü, X. Wang, F. Kan, D. Zhang, C. Liu, N. Qi, H. Kan, B. Wang, Building 

environment monitoring system based on BIM, Adv. Comput. Sci. Res. (2016) 
1107–1110, https://doi.org/10.2991/emcs-16.2016.272.
[3] Y. Wen, L. Xin, Y. Shuo, H. Hao, Multi-scale context feature and cross-attention 

network-enabled system and software-based for pavement crack detection, Eng. 
Appl. Artif. Intell. 127 (2024) 107328, https://doi.org/10.1016/j. 
engappai.2023.107328.
[4] T.R. Park, H.J. West, Sampling bias of discontinuity orientation caused by linear 

sampling technique, Eng. Geol. 66 (1) (2002) 99–110, https://doi.org/10.1016/ 
S0013-7952(02)00034-0.
[5] H.K. Xia, C. Zhang, H. Zhou, J. Hou, G. Su, Y. Gao, N. Liu, N. Singh, Mechanical 

behavior of structurally reconstructed irregular columnar jointed rock mass using 
3D printing, Eng. Geol. 268 (2020) 105509, https://doi.org/10.1016/j. 
enggeo.2020.105509.
[6] Y. Zhang, Q. Wang, J. Chen, Y. Li, Y. Ruan, Estimation of mean trace length by 

setting scanlines in rectangular sampling window, Int. J. Rock. Mech. Min. Sci. 84 
(2016) 74–79, https://doi.org/10.1016/j.ijrmms.2016.02.002.
[7] Y. Zaki, A. Ahmad, L. Murdiansyah, J. Jusman, Cracks evaluation of reinforced 

concrete structure: a review, J. Phys. Conf. Ser. 1783 (1) (2021) 012091, https:// 
doi.org/10.1088/1742-6596/1783/1/012091.
[8] L. Garcia Lamont, J. Cervantes, A. L´opez, L. Rodriguez, Segmentation of images by 

color features: a survey, Neurocomputing 292 (2018) 1–27, https://doi.org/ 
10.1016/j.neucom.2018.01.091.
[9] M. Yu, Y. Wang, C. Fu, Q. Kou, R. Huang, F. Yang, B. Yang, T. Gao, Techniques and 

challenges of image segmentation: a review, Electronics 12 (5) (2023) 1199, 
https://doi.org/10.3390/electronics12051199.
[10] A. Leng, B. Yang, H. Hou, A. Lyamin, Rock mass trace line identification 

incorporated with grouping algorithm at tunnel faces, Tunn. Undergr. Space 
Technol. 110 (2021) 103810, https://doi.org/10.1016/j.tust.2021.103810.
[11] C. Liu, C. Ren, Research on coal rock fracture image edge detection based on 

Tikhonov regularization and fractional order differential operator, J. Electr. 
Comput. Eng. 2019 (2019) 1–13, https://doi.org/10.1155/2019/9594301.
[12] C. Jing, J. Liu, S. Wang, G. Zhang, W. Sun, Recent advances on image edge 

detection: A comprehensive review, Neurocomputing 503 (2022) 259–271, 
https://doi.org/10.1016/j.neucom.2022.06.083.
[13] P.K. Swargha, K. Rodrigues, Performance amelioration of edge detection 

algorithms using concurrent programming, Procedia Eng. 38 (2012) 2824–2831, 
https://doi.org/10.1016/j.proeng.2012.06.331.
[14] J.J. Lee, Y.K. Kim, J. Choi, C.S. Song, Semi-automatic calculation of joint trace 

length from digital images based on deep learning and data structuring techniques, 
Int. J. Rock. Mech. Min. Sci. 149 (2022) 104981, https://doi.org/10.1016/j. 
ijrmms.2021.104981.
[15] H. Ajmal, S. Rehman, U. Farooq, Q.U. Ain, F. Riaz, A. Hassan, Convolutional neural 

network based image segmentation: A review, 106490N, Proc. SPIE 10649 (2018), 
https://doi.org/10.1117/12.2304711.
[16] R. Girshick, J. Donahue, T. Darrell, J. Malik, Rich feature hierarchies for accurate 

object detection and semantic segmentation, in: Proc, IEEE Conf. Comput. Vis. 
Pattern Recognit. (CVPR) (2014) 580–587, https://doi.org/10.1109/ 
CVPR.2014.81.
[17] S. Ren, K. He, R. Girshick, J. Sun, Faster R-CNN: towards real-time object detection 

with region proposal networks, IEEE Trans. Pattern Anal. Mach. Intell. 39 (6) 
(2017) 1137–1149, https://doi.org/10.1109/TPAMI.2016.2577031.
[18] K. He, G. Gkioxari, P. Doll´ar, R. GirshickMask R-CNN Proceedings of the IEEE 

International Conference on Computer Vision (ICCV)2017, 2980298810.1109/ 
ICCV.2017.322.
[19] T.Y. Lin, P. Goyal, R. Girshick, K. HeFocal loss for dense object detection, in: Proc. 

IEEE Int. Conf. Comput. Vis. (ICCV), 2017, pp. 2999–3007, doi:10.1109/ 
ICCV.2017.3242017, 2999300710.1109/ICCV.2017.324.
[20] J. Redmon, S. Divvala, R. Girshick, A. FarhadiYou only look once: Unified, real- 

time object detection Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR), 
2016, pp. 779–788, doi:10.48550/arXiv.1506.026402016.
[21] M. Gavil´an, D. Balcones, O. Marcos, D.F. Llorca, M.A. Sotelo, I. Parra, M. Oca˜na, 

P. Aliseda, P. Yarza, A. Amírola, Adaptive road crack detection system by 
pavement classification, Sensors 11 (10) (2011) 9628–9657, https://doi.org/ 
10.3390/s111009628.
[22] P. Prasanna, K.J. Dana, N. Gucunski, B.B. Basily, H.M. La, R.S. Lim, H. Parvardeh, 

Automated crack detection on concrete bridges, IEEE Trans. Autom. Sci. Eng. 13 
(2) (2016) 591–599, https://doi.org/10.1109/TASE.2014.2354314.
[23] Y. Li, G. Zhao, X. Du, K. Ru, F. Zhang, Recognition and evaluation of bridge cracks 

with modified active contour model and greedy search based support vector 
machine, Autom. Constr. 78 (2017) 51–61, https://doi.org/10.1016/j. 
autcon.2017.01.019.

19 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 020

```text
Z. Duan et al.                                                                                                                                                                                                                                    
Construction and Building Materials 512 (2026) 145400 

[24] S. Liu, L. Li, P. Wang, D. Zhu, A wind turbine damage detection algorithm designed 

based on YOLOv8, Appl. Soft Comput. 154 (2024) 111364, https://doi.org/ 
10.1016/j.asoc.2024.111364.
[25] L.D. Dung, D.V. Anh, Autonomous concrete crack detection using deep fully 

convolutional neural network, Autom. Constr. 99 (2019) 52–58, https://doi.org/ 
10.1016/j.autcon.2018.11.028.
[26] L. Liu, F. Wang, UNet based model for crack detection integrating visual 

explanations, Constr. Build. Mater. 322 (2022) 126265, https://doi.org/10.1016/j. 
conbuildmat.2021.126265.
[27] J. Li, X. Lu, P. Zhang, Q. Li, Weak feature crack detection in high-resolution 

concrete dam surface image with LarkMNet, Measurement 238 (2024) 115327, 
https://doi.org/10.1016/j.measurement.2024.115327.
[28] Z. Wang, Z. Leng, Z. Zhang, A weakly supervised transformer based hybrid network 

with multi-attention for pavement crack detection, Constr. Build. Mater. 411 
(2024) 134134, https://doi.org/10.1016/j.conbuildmat.2023.134134.
[29] G. Huang, Z. Liu, L. van der Maaten, K.Q. Weinberger, Densely connected 

convolutional networks, in: Proc, IEEE Conf. Comput. Vis. Pattern Recognit. 
(CVPR) (2017) 2261–2269, https://doi.org/10.1109/CVPR.2017.243.
[30] Y. Gao, H. Cao, W. Cai, G. Zhou, Pixel-level road crack detection in UAV remote 

sensing images based on ARD-Unet, Measurement 219 (2023) 113252, https://doi. 
org/10.1016/j.measurement.2023.113252.
[31] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A.N. Gomez, Ł. Kaiser, 

I. Polosukhin, Attention is all you need, Adv. Neural Inf. Process. Syst. 30 (2017) 
5998–6008, https://doi.org/10.48550/arXiv.1706.03762.
[32] C. Wang, W. Su, Automatic concrete crack segmentation model based on 

transformer, Autom. Constr. 139 (2022) 104275, https://doi.org/10.1016/j. 
autcon.2022.104275.
[33] Z. Yao, Y. Li, H. Fu, J. Tian, Y. Zhou, C.-L. Chin, C.-K. Ma, Research on concrete 

crack and depression detection method based on multi-level defect fusion 
segmentation network, Buildings 15 (10) (2025) 1657, https://doi.org/10.3390/ 
buildings15101657.
[34] M.B. Shaikh, D. Chai, RGB-D data based action recognition: A review, Sensors 21 

(12) (2021) 4246, https://doi.org/10.3390/s21124246.
[35] E. Cippitelli, F. Fioranelli, E. Gambi, S. Spinsante, Radar and RGB depth sensors for 

fall detection: A review, IEEE Sens. J. 17 (12) (2017) 3585–3604, https://doi.org/ 
10.1109/JSEN.2017.2697077.
[36] A. Gulati, J. Qin, C.C. Chiu, N. Parmar, Y. Zhang, J. Yu, W. Han, S. Wang, Z. Zhang, 

Y. Wu, R. Pang, 2020, Conformer: Convolution-augmented transformer for speech 
recognition, arXiv [Preprint] (2020) arXiv:2005.08100, doi:10.48550/ 
arXiv.2005.08100.
[37] P. Giulietti, G.M. Revel, N. Chiariotti, Automated vision based concrete crack 

measurement system, Measurement 242 (2025) 115858, https://doi.org/10.1016/ 
j.measurement.2024.115858.
[38] Y.J. Beckman, H. Gustavo, D. Polyzois, Y.J. Cha, Deep learning based automatic 

volumetric damage quantification using depth camera, Autom. Constr. 99 (2019) 
114–124, https://doi.org/10.1016/j.autcon.2018.12.006.
[39] A.P. Witkin, Scale-space filtering, Read. Comput. Vis. (1987) 329–332, https://doi. 

org/10.1016/B978-0-08-051581-6.50036-2.
[40] T. Lindeberg, Scale-space theory: A basic tool for analyzing structures at different 

scales, J. Appl. Stat. 21 (1–2) (1994) 225–270, https://doi.org/10.1080/ 
757582976.

[41] F. Landi, L. Baraldi, M. Cornia, M. Corsini, R. Cucchiara, Multimodal attention 

networks for low-level vision-and-language navigation, Comput. Vis. Image Under 
210 (2021) 103255, https://doi.org/10.48550/arXiv.1911.12377.
[42] M. Wang, E. Wang, X. Liu, C. Wang, Scale-space effect and scale hybridization in 

image intelligent recognition of geological discontinuities on rock slopes, J. Rock. 
Mech. Geotech. Eng. 16 (4) (2024) 1315–1336, https://doi.org/10.1016/j. 
jrmge.2023.08.015.
[43] Z. Zhou, M.M.R. Siddiquee, N. Tajbakhsh, J. LiangUNet++: A nested U-Net 

architecture for medical image segmentation Int. Workshop Deep Learn. Med. 
Image Anal.2018, 31110.1007/978-3-030-00889-5_1.
[44] Z. He, L. Xie, X. Chen, Y. Zhang, Y. Wang, Q. Tian, Data augmentation revisited: 

Rethinking the distribution gap between clean and augmented data, arXiv 
[Preprint] (2019) arXiv:1909.09148, doi:10.48550/arXiv.1909.09148.
[45] J. Xiao, W. Guo, J. Liu, M. LiGeneralization gap in data augmentation: Insights 

from illumination Int. Conf. Pattern Recognit.2024, 19020510.48550/ 
arXiv.2404.07514.
[46] M. Rodríguez-Martín, S. Lagüela, D. Gonz´alez-Aguilera, J. Martínez, 

Thermographic test for the geometric characterization of cracks in welding using 
IR image rectification, Autom. Constr. 61 (2016) 58–65, https://doi.org/10.1016/ 
j.autcon.2015.10.012.
[47] W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.Y. Fu, A.C. BergSSD: Single 

shot multibox detector 2016 Comput. Vis. ECCV2016, 213710.1007/978-3-319- 
46448-0_2.
[48] B.Y. Liu, H.X. Chen, Z. Huang, X. Liu, Y.Z. Yang, ZoomInNet: A novel small object 

detector in drone images with cross-scale knowledge distillation, Remote Sens 13 
(6) (2021) 1198, https://doi.org/10.3390/rs13061198.
[49] M. Gao, R. Yu, A. Li, V.I. Morariu, L.S. Davis, Dynamic zoom-in network for fast 

object detection in large images. in: Proc, IEEE Conf. Comput. Vis. Pattern 
Recognit. (CVPR, 2018, pp. 6926–6935, https://doi.org/10.1109/ 
CVPR.2018.00724.
[50] B. Singh, M. Najibi, A. Sharma, L.S. Davis, Scale normalized image pyramids with 

autofocus for object detection, IEEE Trans. Pattern Anal. Mach. Intell. 44 (7) 
(2021) 3749–3766, https://doi.org/10.1109/TPAMI.2021.3058945.
[51] W. Wang, Y. Meng, H. Li, G. Chang, S. Li, C. Zhang, Enhancing geometric modeling 

in convolutional neural networks: limit deformable convolution, Complex Intell. 
Syst. 11 (4) (2025) 202, https://doi.org/10.1007/s40747-025-01799-8.
[52] Y. Ji, S. Song, W. Zhang, Y. Li, J. Xue, J. Chen, Automatic identification of rock 

fractures based on deep learning, Eng. Geol. 345 (2025) 107874, https://doi.org/ 
10.1016/j.enggeo.2024.107874.
[53] L.C. Chen, Y. Zhu, G. Papandreou, F. Schroff, H. AdamEncoder-decoder with atrous 

separable convolution for semantic image segmentation, Proc. Eur. Conf. Comput. 
Vis. (ECCV), 2018, pp. 801–818, doi:10.1007/978-3-030-01234-2_492018.
[54] R. Khanam, M. Hussain, What is YOLOv5: A deep look into the internal features of 

the popular object detector, arXiv [Preprint] (2024) arXiv:2407.20892, 
doi:10.48550/arXiv.2407.20892.
[55] J. Long, E. Shelhamer, T. Darrell, Fully convolutional networks for semantic 

segmentation, in: Proc, IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR) (2015) 
3431–3440, https://doi.org/10.1109/CVPR.2015.7298965.
[56] O. Ronneberger, P. Fischer, T. Brox, 2015, UNet Convolutional Netw. Biomed. 

Image Segm. arXiv [Prepr. ]10.48550/arXiv.1505.04597arXiv:1505.04597,.
[57] H. Liu, J. Yang, X. Miao, C. Mertz, H. Kong, CrackFormer network for pavement 

crack segmentation, IEEE Trans. Intell. Transp. Syst. 24 (9) (2023) 9240–9252, 
https://doi.org/10.1109/TITS.2023.3266776.

20 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]
