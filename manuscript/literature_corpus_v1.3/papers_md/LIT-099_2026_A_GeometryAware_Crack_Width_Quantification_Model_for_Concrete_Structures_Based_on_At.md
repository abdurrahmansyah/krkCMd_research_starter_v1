---
paper_id: "LIT-099"
original_filename: "2026 A Geometry‐Aware Crack Width Quantification Model for Concrete Structures Based on Attention‐ResNet‐UNet Segmentation.pdf"
original_relative_path: "papers/2026 A Geometry‐Aware Crack Width Quantification Model for Concrete Structures Based on Attention‐ResNet‐UNet Segmentation.pdf"
original_pdf_sha256: "97873cdda1c960a7eb1fba3dd1a728ac64b5bc64d991182698c260c1d3dea0c2"
title: "A Geometry‐Aware Crack Width Quantification Model for Concrete Structures Based on Attention‐ResNet‐UNet Segmentation"
authors: "Jiehui Wang; Ziyang Chen; Hongyuan Guo; Jian-Guo Dai"
year: 2026
journal_or_conference: "Structural Control and Health Monitoring"
doi: "10.1155/stc/5802814"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Structural Control and Health Monitoring 

RESEARCH ARTICLE
OPEN ACCESS

A Geometry-Aware Crack Width Quantifcation Model for
Concrete Structures Based on
Attention-ResNet-UNet Segmentation

Jiehui Wang1
| Ziyang Chen1
| Hongyuan Guo2
| Jian-Guo Dai1,3

1Department of Architecture and Civil Engineering, City University of Hong Kong, Hong Kong, China | 2Department of Civil and Environmental
Engineering, The Hong Kong Polytechnic University, Hong Kong, China | 3Department of Civil Engineering & Research Center for Sustainable
Construction Innovation, Chulalongkorn University, Bangkok, Thailand

Correspondence: Hongyuan Guo (hong-yuan.guo@connect.polyu.hk) | Jian-Guo Dai (jiangdai@cityu.edu.hk)

Received: 14 April 2026 | Revised: 27 July 2026 | Accepted: 31 August 2026

Academic Editor: Sara Casciati

Keywords: concrete infrastructure | crack width | deep learning | pixel-level analysis | semantic segmentation | structural health monitoring

ABSTRACT
Accurate crack width quantifcation is a fundamental prerequisite for structural safety evaluation, durability assessment, and
maintenance decision-making in concrete infrastructures. However, most deep learning–based approaches primarily focus on
segmentation accuracy, while their efectiveness in downstream geometric measurement remains limited. This study proposes
a geometry-aware crack width quantifcation framework that links segmentation fdelity to measurement accuracy. This
framework integrates an attention-ResNet-UNet segmentation model with a skeleton-guided maximum inscribed circle algorithm.
An edge-guided CBAM attention mechanism is introduced to enhance feature representation of fne-scale crack boundaries and
suppress background interference, thereby improving segmentation continuity and edge precision. Building upon high-quality
segmentation outputs, a geometry-driven width extraction strategy is employed to generate spatially continuous and orientation-
invariant crack width profles along the medial axis. A comprehensive evaluation was conducted on 85 annotated crack images out
of a total of 1011 images that were reserved as an independent testing dataset, and the proposed framework was compared with two
baseline models, FCN and standard UNet, under identical training conditions. Experimental results demonstrate that the proposed
method achieves signifcantly higher accuracy in width estimation, reducing MAE and RMSE by over 40% compared with the
baselines and achieving an R2 of 0.93, markedly outperforming FCN (−1.18) and UNet (−3.71). Scatter distribution analysis further
shows tighter clustering around the ideal ftting line, indicating improved stability and robustness. The results highlight the
necessity of evaluating vision-based structural inspection methods using engineering-oriented metrics rather than segmentation
indicators alone. The proposed framework provides an efective approach for preserving crack geometry and improving pixel-level
width estimation, while further physical calibration and feld validation are required before its application to absolute crack width
measurement in real-world infrastructure.

1
| Introduction
Cracks are among the most critical indicators of deterioration in
concrete infrastructure, and their geometric properties, espe-
cially crack width, are widely used to assess structural safety,

durability, and maintenance demands [1]. International guide-
lines and engineering practice consistently rely on crack width as
a primary metric for serviceability evaluation, early degradation
identifcation,
and
maintenance
prioritization
for
bridges,

This is an open access article under the terms of the Creative Commons Attribution License, which permits use, distribution and reproduction in any medium, provided the
original work is properly cited.

Copyright © 2026 Jiehui Wang et al. Structural Control and Health Monitoring published by John Wiley & Sons Ltd.

Structural Control and Health Monitoring, 2026; 2026:5802814
1 of 15
https://doi.org/10.1155/stc/5802814
```

## PDF Page 002

```text
tunnels, pavements, and building façades [2–5]. Traditional
crack-width measurements typically rely on manual inspection
or crack gauges, which are subjective, labor-intensive, and dif-
fcult to apply over large areas or in hazardous environments [6].
With the advancement of computer vision–based techniques,
early studies mainly relied on image processing and handcrafted
feature extraction approaches, which isolate crack-sensitive re-
gions and require manual identifcation of crack characteristics.
Later, as machine learning algorithms such as support vector
machines [7], random forests [8], and neural networks [9]
emerged, automated crack identifcation progressed. In recent
years, driven by improvements in computational hardware and
vision technology, deep learning methods based on multilayer
convolutional neural networks have achieved superior accuracy
by automatically learning discriminative crack features from data
[10, 11]. Semantic segmentation approaches, in particular, have
markedly improved detection performance on complex concrete
surfaces. As these techniques become increasingly accessible and
automated, image-based crack analysis has emerged as a prom-
ising direction for structural health monitoring (SHM), ofering
noncontact, rapid, and repeatable assessments [12, 13].

Traditional machine learning–based crack detection methods
date back to 1993, with steady research progress over the years;
however, the number of related publications has only slightly
increased in the past decade. Deep learning–based crack de-
tection emerged around 2016, and the volume of research has
grown rapidly, refecting the strong efectiveness of deep learning
for this task [14]. Early deep learning models achieved notable
performance improvements by incorporating deeper backbone
networks into fully convolutional networks (FCNs) [15–18] and
employing encoder–decoder architectures with skip connections
in UNet [19, 20], thereby enhancing feature preservation and
enabling more detailed segmentation. Many studies have dem-
onstrated the efectiveness of these models in identifying cracks
across varying textures, lighting conditions, and contrast levels
[14, 21–25]. However, segmentation performance measured
solely by intersection over union (IoU) or Dice scores does not
necessarily translate into reliable crack-width accuracy. Despite
recent advances, accurately quantifying crack width remains
challenging because width, as a geometric metric derived from
segmentation outputs, is highly sensitive to boundary precision.
Even small pixel-level deviations along crack edges can result in
substantial width estimation errors, especially for fne cracks
only a few pixels wide, ultimately afecting crack-level classif-
cation and subsequent damage severity assessment.

The progress of deep learning has substantially advanced vision-
based crack detection, evolving from patch-level classifcation to
region-level detection and, ultimately, pixel-level segmentation.
Cha et al. [26] frst demonstrated the feasibility of this paradigm
using a sliding-window convolutional neural network to classify
concrete crack patches, achieving strong robustness to illumi-
nation and surface variations relative to traditional edge-based
techniques. This approach was subsequently extended to region-
level localization by Cha et al. [27], who employed a region-based
deep network (Faster R-CNN) to autonomously detect multiple
damage types—including concrete cracks and steel corro-
sion—within a unifed framework. To obtain pixel-level crack
delineation suitable for real-time inspection, Choi and Cha [28]
proposed SDDNet, a real-time semantic segmentation network
that produces accurate, background-robust crack masks at high

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

inference speed. On this basis, recent research has increasingly
focused on improving the identifcation accuracy of fne-scale
crack features and their boundaries, for which attention
mechanisms have been increasingly integrated into convolu-
tional networks. Channel attention modules such as squeeze-
and-excitation (SE) networks [29] and convolutional block at-
tention module (CBAM) [30] have been shown to efectively
amplify crack-relevant feature channels while suppressing ir-
relevant background responses. These mechanisms have shown
success in various semantic segmentation tasks and have been
applied to crack detection to better highlight low-contrast crack
regions and suppress background noise [31, 32]. Building on
these foundations, several recent studies applied attention-
enhanced architectures to concrete crack detection, demon-
strating substantial improvements in identifying low-contrast
and slender crack patterns. Kang and Cha [33] proposed a se-
mantic transform representation network (STRNet), which
employs an encoder with SE attention mechanisms and a de-
coder with multihead attention mechanisms for real-time pixel-
level crack segmentation in complex scenes, achieving strong
segmentation accuracy. Hang et al. [34] introduced an attention-
based feature fusion network (AFFNet), integrating a ResNet101
backbone enhanced with two attention modules for automatic
pixel-level crack detection. Similarly, Li et al. [35] developed
ATCrack, an attention-based convolutional neural network that
adopts a symmetric encoder–decoder architecture with chan-
nel–spatial attention to enable end-to-end crack prediction.
Further advances include transformer-based hybrid attention
models for structural surface inspection. For example, Guo et al.
[36] proposed a transformer-based semantic segmentation net-
work that integrates a Swin Transformer encoder with a UerNet
decoder, which contains an attention module to achieve robust
and accurate pixel-level pavement crack detection. Similarly, Wu
et al. [37] introduced a hierarchical architecture featuring a cross-
scale patch embedding layer and a dual attention transformer
block, enabling the generation of multiscale feature maps and the
efective fusion of global and local features. These developments
highlight the growing trend of applying attention mechanisms to
enhance crack detection performance by selectively focusing on
weak crack cues and reducing interference from complex
backgrounds. However, most existing studies focus primarily on
segmentation metrics rather than quantitatively examining how
attention modules contribute to downstream engineering mea-
surements such as crack width. The lack of systematic evaluation
leaves a research gap: whether improved segmentation quality
resulting from attention mechanisms leads to signifcantly better
crack width quantifcation. Current literature rarely addresses
this critical link between segmentation fdelity and geometric
measurement accuracy.

Another important research dimension concerns the extraction
of crack width using image processing algorithms. Classical
approaches rely on projection profles, parallel-line scanning, or
direct pixel counting, but these often fail to represent the true
width of irregular cracks [38, 39]. More robust geometric algo-
rithms, including skeletonization and distance transform, have
been explored to compute local crack width. Skeleton-based
inscribed-circle methods ofer a promising way to approximate
the maximum crack opening at each point along the crack
centerline [12]. However, the performance of such width-
extraction methods depends heavily on the accuracy and

2 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 002: ROTATED_TEXT]

## PDF Page 003

```text
continuity of the segmentation masks provided by deep learning
models. When the mask boundaries are noisy or fragmented,
width estimation errors propagate and accumulate. Thus, high-
quality segmentation remains a prerequisite for reliable crack
width quantifcation. In other words, although existing deep
learning–based crack segmentation models, particularly those
incorporating attention mechanisms, have achieved notable
improvements in pixel-level detection and boundary localization,
most evaluations remain focused on segmentation-centric met-
rics, such as whether cracks are correctly identifed and whether
the extracted contours appear visually accurate; it remains un-
clear whether such gains can consistently translate into im-
proved crack width quantifcation accuracy. Less attention has
been paid to the efectiveness of these models in accurately
quantifying crack width measurements, where boundary de-
viations are magnifed in the subsequent geometric measure-
ment. More importantly, while attention modules are expected to
enhance the representation of subtle crack features, the current
literature lacks a direct and systematic assessment that links
attention-enhanced segmentation to measurable improvements
in crack width accuracy. Engineering-oriented evaluation met-
rics, such as MAE, RMSE, and R2, are seldom employed to ex-
amine
the
reliability
of
width
estimates
derived
from
segmentation outputs. The relationship between segmentation
fdelity and downstream geometric measurement performance
has received limited attention in existing studies. As a result, the
practical value of segmentation models remains insufciently
characterized, and their ability to support downstream engi-
neering tasks, such as width-based crack severity classifcation,
structural condition assessment, or maintenance decision-
making, has not been fully validated.

To address these gaps, this study develops an improved crack
width quantifcation framework that integrates an attention-
ResNet-UNet
segmentation
model
with
a
skeleton-guided
inscribed-circle
width-extraction
algorithm.
The
attention-
enhanced segmentation network produces refned crack masks
with sharper and more coherent boundaries, while the geometric
extraction strategy computes the maximum inscribed circle at
each skeleton point to generate a high-fdelity local width profle.
The results, assessed through statistical analysis, demonstrate
that the proposed framework achieves substantially higher ac-
curacy and statistical robustness in crack width estimation.
These fndings confrm that improved segmentation fdelity di-
rectly enhances downstream pixel-level geometric estimation,
providing a reliable computational basis for automated crack
assessment. Unlike existing attention-based crack segmentation
studies that primarily focus on pixel-level segmentation accu-
racy, the present study explicitly evaluates the impact of seg-
mentation fdelity on downstream crack width quantifcation
and establishes a quantitative relationship between segmentation
quality and engineering-oriented measurement accuracy. The
remainder of this paper is organized as follows: Section 2 details
the overall methodology and provides a comprehensive de-
scription of the proposed models. Section 3 presents the model
training setup, including data preparation, baseline models, and
training details, followed by the performance evaluation in
Section 4. Section 5 presents the results and their analysis, while
Section 6 provides further discussion. Finally, Section 7 sum-
marizes the main conclusions of the study and suggests di-
rections for future research.

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

2
| Methodology

2.1 | Overall Framework

The proposed crack width quantifcation framework integrates
deep learning–based crack segmentation with geometry-driven
width extraction to enable reliable crack measurement from
concrete surface images. As illustrated in Figure 1, the overall
pipeline consists of four sequential steps:

Step 1: Image acquisition and input preparation.

A concrete surface image is provided as the input to the system.
The image may contain cracks with varying widths, orienta-
tions, and contrast levels under diferent environmental and
surface conditions. These raw images serve as the basis for
subsequent feature extraction and geometric analysis.

Step 2: Attention-enhanced crack segmentation.

The input image is processed with the proposed attention-
ResNet-UNet segmentation model, which is designed to im-
prove the detection of fne-scale and low-contrast cracks.
Unlike conventional UNet or FCN architectures, the proposed
model incorporates an edge-guided CBAM attention mecha-
nism, enabling adaptive enhancement of crack-relevant fea-
tures and suppression of background noise. This design
improves boundary sharpness, spatial continuity, and struc-
tural integrity of the predicted crack regions. As crack width
estimation is highly sensitive to boundary accuracy, this step
provides
a
reliable
geometric
basis
for
subsequent
measurement.

Step 3: Topology-preserving skeleton extraction.

The binary crack mask obtained from the segmentation stage
is transformed into a one-pixel-wide skeleton using a medial
axis transform. This skeleton preserves the topological struc-
ture, connectivity, and curvature of the crack, efectively
converting the crack representation from a pixel-based region
into a structured geometric form. This intermediate repre-
sentation reduces the infuence of local boundary noise and
enables stable geometric analysis along the crack path.

Step 4: Geometry-consistent crack width quantifcation.

Based on the extracted skeleton, local crack width is computed
using a skeleton-guided maximum inscribed circle algorithm.
For each skeleton point, the minimum distance to the crack
boundary is calculated to determine the radius of the largest
inscribed circle, and the corresponding diameter is defned as
the local crack width. This method ensures orientation in-
variance and adaptability to irregular crack geometries,
allowing accurate measurement of curved and nonuniform
cracks. The fnal crack width profle is obtained by aggregating
width values along the skeleton, from which statistical de-
scriptors such as the mean and maximum crack width can be
derived for structural assessment.

2.2 | Attention-ResNet-UNet Architecture

The attention-ResNet-UNet segmentation framework is designed
to address the inherent limitations of conventional segmentation
networks in detecting thin, low-contrast, and geometrically
complex cracks. The overall architecture of this model is illus-
trated in Figure 2a, which highlights the encoder–decoder

Structural Control and Health Monitoring, 2026
3 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

## PDF Page 004

```text
 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

Step 1
Step 2
Step 3
Step 4

Input concrete 

Enhanced segmentation 

surface image

model to identify crack

A binary crack mask with 

enhanced boundary 
sharpness and continuity

FIGURE 1
|
The overall framework of the proposed model.

structure, the integration of residual learning, and the in-
corporation of channel-wise attention modules.

The encoder employs a ResNet50 backbone, in which stacked
residual blocks facilitate the extraction of multiscale features
while mitigating gradient degradation issues common in deep
networks. Shallow layers capture fne surface texture in-
formation, whereas deeper residual blocks encode increasingly
abstract semantic distinctions between crack and background
regions. This hierarchical feature representation is particularly
advantageous for handling microcracks only a few pixels wide,
whose visibility and continuity often deteriorate under variable
lighting, noise, or surface roughness. One important modifca-
tion is the enhanced role of skip connections. As illustrated in
Figure 2a, encoder feature maps at each resolution are concat-
enated with decoder feature maps to preserve local detail and
structural information that may be lost during downsampling. In
the proposed model, attention-augmented decoder features in-
teract
more
efectively
with
encoder
features,
producing
boundary-aware and topologically coherent crack masks. This
improvement is particularly signifcant for crack width estima-
tion, where boundary misalignment of only 1-2 pixels can pro-
duce disproportionately large measurement errors.

To make the ResNet-UNet model more suitable for crack de-
tection tasks, an edge-guided CBAM attention module, which
consists of two parts, CBAM and the crack-edge attention
mechanism module, is proposed to further enhance the model’s
ability to perceive minute cracks on concrete surfaces. As shown
in Figure 2b, CBAM frst calculates channel weights using
channel attention to enhance feature channels related to cracks,
and then uses spatial attention to generate a spatial attention map
to highlight key crack regions, thus achieving dual attention
enhancement of input features. Based on CBAM, the crack-edge
attention mechanism module consists of an edge-attention
branch and an edge-guided lightweight token self-attention
module. The edge attention branch employs two complemen-
tary asymmetric convolutions (1 × 3 and 3 × 1) to efectively
capture gradient changes along diferent directions of the crack
while maintaining a low parameter count. This approach sim-
ulates the edge extraction behavior of the traditional Sobel op-
erator, allowing the network to focus more on the crack outline
and its neighborhood at the feature level. The edge-guided

Enhanced segmentation 
model to obtain a binary 

Statistical 
indicators such 
as mean width, 
maximum width, 

crack mask 

and width 
distribution

Compute the local crack 

widths by iteratively 

ﬁtting the largest 
inscribed circle at each 

skeleton point

Model
MAE
RMSE
R²

Attenti

on-
ResNet-

2.34
3.17
0.93

Unet

lightweight token self-attention module is designed to model
the long-range spatial dependencies of cracks. Specifcally, the
edge attention branch primarily targets the local shape and edge
details of cracks, and the edge-guided token self-attention
module better connects scattered crack fragments globally, en-
abling the model to further understand their spatial relationships
and signifcantly improve the overall recognition and perception
of small, fractured, and low-contrast cracks. In the edge-guided
token self-attention module, only the edge-enhanced features are
coarse-grained tokenized, and average pooling is used to divide
the feature map into several local tokens, thus signifcantly re-
ducing the spatial scale of self-attention computation. Sub-
sequently, the token features are mapped to query, key, and value
vectors, and scaled dot-product attention is computed in the
dimensionality-reduced feature space to capture the correlation
between cracks at diferent spatial locations. Through this
module, the self-attention mechanism efectively enhances the
overall consistency and continuity of the crack structure while
maintaining computational efciency. Finally, the features
produced by the self-attention mechanism are restored to the
original spatial resolution and fused with the CBAM output
features using residual connections, further improving the ro-
bustness of crack detection.

Compared with existing attention mechanisms, the edge-guided
CBAM attention module signifcantly enhances the recognition
of crack geometric features by introducing a self-attention
mechanism in the downsampled token space, which sub-
stantially reduces the computational complexity of the model
compared with traditional Transformer architectures. Further-
more, the entire module supports end-to-end training and can be
easily integrated into existing detection networks. In the atten-
tion-ResNet-UNet architecture, the edge-guided CBAM module
is positioned between the backbone output features and the
decoder. At this stage, the features have already acquired strong
semantic discriminative capability through deep residual blocks
while still retaining sufcient spatial resolution, making them
suitable for further enhancement of boundary and structural
information. Additionally, compared with standard UNet or FCN
architectures, the combined efects of deep residual encoding,
attention-enhanced decoding, and strengthened skip-connection
fusion provide several measurable advantages: (i) improved
sensitivity to hairline cracks, enabling the model to preserve thin

4 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 004: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
Output
Input

E1

D5

E2

D4

E3

D3

D2

E4

E5

D1

Edge-guided CBAM

(a)

Input feature

CBAM

Channel attention module

Spatial attention module

Crack edge attention

Edge attention

Conv2D (1 × 3)

Conv2D (3 × 1)

Conv2D (3 × 3)

Token self-attention

AvgPooling

Q
K
V

Softmax

Dense

Resize

Output feature

(b)

FIGURE 2
|
The architecture of the attention-ResNet-UNet model.
(a) Attention-ResNet-UNet architecture. (b) The architecture of edge-
guided CBAM attention.

structural patterns that baseline models frequently miss; (ii)
enhanced boundary localization, yielding more accurate binary
masks essential for crack width computation; (iii) greater ro-
bustness to background noise due to the selective channel em-
phasis introduced by the attention mechanism; and (iv) higher
segmentation fdelity, which directly translates into more reliable
geometric width measurements. These improvements lead to
signifcantly enhanced segmentation outputs, providing a robust
foundation for the crack width extraction algorithm described in
the next section.

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

2.3 | Skeleton-Based Inscribed-Circle Crack Width
Algorithm

Following segmentation, crack width quantifcation is performed
using a skeleton-guided maximum inscribed circle algorithm, as
illustrated in Figure 3. This geometric approach is adopted for its
robustness to irregular crack shapes and its ability to provide
accurate, spatially continuous width measurements along the
crack centerline.

The binary crack mask produced by the segmentation network is
frst subjected to morphological refnement to remove isolated
noise and ensure regional continuity. Firstly, the crack boundary
is extracted using contour detection, and a medial axis transform
is applied to generate a one-pixel-wide skeleton. This skeleton
maintains the crack’s topology, curvature, and branching be-
havior, providing a stable geometric representation for mea-
surement.
Local
width
estimation
is
then
performed
by
determining, for each skeleton point, the radius of the largest
inscribed circle fully contained within the crack region. Next, this
radius corresponds to the minimum distance between the
skeleton point and all boundary pixels. The crack width at that
point is, therefore, calculated as twice this radius. Because this
formulation is purely geometric and independent of crack ori-
entation, it naturally accommodates curved, angled, or irregular
crack geometries without requiring predefned measurement
directions. The fnal width profle is obtained by aggregating
width values across all skeleton points. The mean of these values
is used as the representative crack width for quantitative eval-
uation, although the full spatial width distribution can also be
used for structural diagnosis. Importantly, the accuracy of the
width computation depends strongly on the fdelity of the seg-
mentation mask. Even minor boundary noise can distort the
inscribed circle radii, whereas smoother and more accurate
boundaries, achieved through the proposed attention-enhanced
model, yield signifcantly more stable and reliable geometric
measurements.

The use of a maximum-inscribed-circle strategy ofers several
benefts: (i) shape adaptiveness, enabling accurate measurement
across varying crack widths and geometries; (ii) orientation in-
variance, eliminating the need for manual measurement di-
rection estimation; (iii) noise resilience, as the algorithm is less
sensitive to small perturbations when boundaries are cleanly
segmented; (iv) consistency, since both ground-truth widths and
predicted widths are computed using the same algorithm, en-
suring objective model comparison.

3
| Model Training Setup

The model training setup was designed to systematically evaluate
the performance of the proposed attention-ResNet-UNet seg-
mentation model and its impact on the accuracy and stability of
crack width quantifcation. All models were trained and tested
under identical conditions to ensure a fair and unbiased
comparison.

3.1 | Dataset and Ground-Truth Annotation

A dataset constructed from two public datasets was used in this
study, comprising 1011 crack images. DeepCrack [40] was frst
selected, with a total of 537 crack images with pixel-level

Structural Control and Health Monitoring, 2026
5 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 005: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

(a)
(b)
(c)

(d)
(e)

FIGURE 3
|
Workfow of the skeleton-guided crack width quantifcation process: (a) original crack image; (b) binary crack mask obtained from the
segmentation network; (c) morphologically refned crack region; (d) skeleton extraction using medial axis transform; (e) skeleton-guided inscribed-
circle crack width measurement.

annotations, covering concrete, pavement, and various real-
world scenarios. Data in DeepCrack show signifcant diversity
in shape, width, direction, and background texture, including
both obvious wide cracks and irregular fne cracks captured
under various lighting conditions, which helps the proposed
model learn crack features with strong discriminative power, as
shown in Figure 4a. However, in real-world situations, narrow
cracks often exhibit extremely small widths and low contrast,
making them prone to false or missed detections. Therefore,
relying solely on DeepCrack may not sufciently enhance the
model’s sensitivity to fne cracks. To address this problem, this
study introduces the NCCD-PF dataset ([41], Figure 4b) as
a supplementary dataset, which primarily features fne cracks,
and we selected 474 images containing cracks and merged them
with the DeepCrack dataset. Ground-truth crack widths were not
directly measured using physical instruments but were com-
puted from the annotated masks using the same maximum
inscribed circle width extraction algorithm applied during model
evaluation.
This
ensures
methodological
consistency
and
removes bias between annotation interpretation and algorithmic
measurement. The ground-truth widths represent the average
local crack widths along the extracted skeleton, providing a ro-
bust reference for evaluating model predictions. This design was
intentionally adopted to isolate the infuence of segmentation
fdelity on downstream crack width quantifcation and to ensure
a fair and controlled comparison among diferent segmentation
models. Consequently, the present study focuses on evaluating
the relative capability of diferent segmentation approaches to
preserve crack geometry for subsequent width extraction rather
than establishing absolute physical measurement accuracy. After
constructing the combined dataset, 85 images were selected
through stratifed random sampling to form an independent
testing set, ensuring that samples from both public datasets were
represented. The remaining 926 images were randomly divided
into training and validation sets at a ratio of 8:2. The independent
testing set was excluded from all training and validation pro-
cedures to ensure an unbiased evaluation of the proposed model.

3.2 | Baseline Models
To evaluate the efectiveness of the proposed architecture for
crack width quantifcation, two widely used segmentation net-
works in structural defect detection, FCN and UNet, were se-
lected as baseline models. These networks represent two
mainstream approaches, ranging from early semantic segmen-
tation to the classic encoder–decoder paradigm, and have been
extensively validated in crack detection and structural surface
defect recognition studies. FCN is one of the earliest end-to-end
semantic segmentation models, replacing fully connected layers
with convolutional layers to directly generate pixel-level pre-
dictions from input images. Owing to its encoder-dominated
structure with successive downsampling, FCN excels at cap-
turing global semantic information but often sufers from in-
sufcient spatial resolution when handling slender structures
and fne boundaries. Consequently, FCN has been widely used
for coarse crack region segmentation and large-scale damage
localization in concrete structures. For instance, an inspection
reporting system based on an integrated CNN–FCN crack de-
tection framework has been applied to the texture space of
footings, enabling efective crack inspection and visualization for
large-scale structures [42]. More recently, an FCN–attention-
integrated model has been proposed, in which attention mech-
anisms are incorporated into FCN to enhance pixel-level seg-
mentation for asphalt pavement crack detection. These studies
demonstrate that FCN-based models outperform traditional ar-
chitectures such as VGG-16, AlexNet, MobileNet, and GoogLe-
Net across multiple evaluation metrics in crack detection tasks
[43]. UNet adopts a symmetric encoder–decoder architecture
with skip connections that fuse shallow spatial details with deep
semantic features, thereby substantially improving boundary
localization accuracy. Originally proposed by Ronneberger et al.
for medical image segmentation [44], UNet has since been
successfully transferred to engineering applications, with nu-
merous studies [45–47] demonstrating its efectiveness in
extracting fne cracks and preserving crack connectivity in
concrete structures. Owing to its strong performance with limited

6 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 006: ROTATED_TEXT]

## PDF Page 007

```text
(a)
(b)

FIGURE 4
|
Sample images used in the training dataset from (a) the
DeepCrack dataset and (b) the NCCD-PF dataset.

training data, UNet has become one of the most widely adopted
networks
in
crack
detection
research
and
practical
applications [48].

Given their representativeness, maturity, and well-documented
limitations in boundary accuracy and geometric quantifcation,
FCN and UNet were selected as baseline networks, providing
a robust and convincing benchmark for systematically evaluating
the advantages of the proposed attention-ResNet-UNet in pixel-
level crack width recognition and quantifcation tasks. In this
study, both FCN and UNet were trained from scratch using the
same dataset, loss function, and optimization strategy as the
proposed model to ensure a fair comparison, allowing perfor-
mance diferences to be directly attributed to architectural en-
hancements such as residual multiscale feature representation
and attention-based feature recalibration.

3.3 | Training Environment and Hyperparameters

All experiments were conducted on a workstation equipped with
an NVIDIA GPU and the PyTorch deep learning framework.
Identical computational settings were applied across models to
ensure consistency in runtime behavior and resource usage. All
models were trained using a consistent training pipeline with
transfer learning; network weights trained on the VOC2012
dataset were adopted to initialize all models, which helped ac-
celerate convergence. Models were trained using an alternating
freeze-unfreeze training strategy proposed in this study, in which
the backbone network was frst frozen for 30 epochs to allow the
decoder time to adapt to the crack segmentation task, and then
unfrozen for another 30 epochs to fne-tune the entire model.
Then, alternate between 60 epochs of frozen training and 60
epochs of unfrozen training to give the model more time to learn
crack-related features until it fnally converges. Images were
resized and normalized before being input into the network.
Training and validation splits were generated at a ratio of 8:2 to
ensure reproducibility. Data augmentation techniques such as
random fipping, brightness perturbation, and Gaussian noise
addition were applied to enhance generalization and robustness
to variable feld conditions. The networks were trained using

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

a binary cross-entropy and Dice hybrid loss, which balances
pixel-level classifcation and overlap-based segmentation objec-
tives. Optimization was performed using the Adam optimizer
with an initial learning rate of 1e �4, which was strategically
decayed when validation performance plateaued. Mini-batch
training and early stopping were employed to prevent over-
ftting, given the moderate dataset size.

4
| Evaluation Metrics for Crack Width
Quantifcation

To comprehensively assess the efectiveness of the proposed
framework, performance evaluation was conducted at two com-
plementary levels: segmentation accuracy and crack width quan-
tifcation accuracy. For the segmentation task, conventional pixel-
level metrics were employed to evaluate the agreement between
predicted crack masks and ground-truth annotations. Mean in-
tersection over union (mIoU) was used to measure the overlap ratio
between predicted and reference crack regions, providing an in-
tuitive indication of segmentation completeness and boundary
alignment. In addition, the mean Dice similarity coefcient was
adopted to evaluate the balance between precision and recall, which
is particularly suitable for crack segmentation tasks characterized by
strong class imbalance. These segmentation metrics serve as
a necessary foundation for assessing model performance; however,
they primarily refect the quality of region detection and do not
directly capture the accuracy of geometric measurements derived
from the segmentation results.

Because segmentation evaluation alone is insufcient to charac-
terize the practical value and reliability of crack width quantifca-
tion, the predicted segmentation masks were further processed
using the same skeleton-guided width extraction algorithm applied
to the ground-truth masks, enabling a consistent and unbiased
comparison. Crack width prediction accuracy was quantitatively
evaluated using three engineering-oriented error metrics: mean
absolute error (MAE), root mean squared error (RMSE), and the
coefcient of determination (R2). MAE refects the average mag-
nitude of width estimation error and provides a direct measure of
interpretability in pixel units, while RMSE places greater emphasis
on larger deviations and thus captures error stability and robustness.
The R2 metric evaluates the degree of agreement between predicted
and ground-truth widths, indicating how well the model preserves
the underlying width variation across diferent crack samples. These
metrics can collectively capture the accuracy, robustness, and sta-
tistical consistency of the proposed framework; therefore, perfor-
mance evaluation was conducted at two complementary levels:
segmentation accuracy and crack-width quantifcation accuracy.

5
| Results and Analysis

5.1 | Crack Segmentation Performance

Table 1 summarizes the crack segmentation performance of
FCN, UNet, the representative transformer-based model Tran-
sUNet [49], and the proposed attention-ResNet-UNet on the test
dataset under identical training confgurations. TransUNet is
selected as a benchmark because it integrates the global context
modeling of vision transformers with the high-resolution spatial
details of U-Net skip connections, thereby providing a repre-
sentative state-of-the-art comparison with attention-based crack

Structural Control and Health Monitoring, 2026
7 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 007: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 007: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 008

```text
segmentation methods. The results indicate that the baseline
models, FCN and UNet, achieve relatively similar performance
levels. FCN obtains an mIoU of 74.53% and a mean Dice co-
efcient of 72.79%, while UNet achieves an mIoU of 74.34% and
a mean Dice score of 73.93%. These results suggest that although
both architectures can detect the general crack regions, they
struggle to accurately delineate fne crack boundaries and
maintain structural continuity along thin crack paths. Such
limitations are particularly evident in complex crack patterns
where cracks exhibit irregular shapes, branching structures, or
low contrast with the background. Furthermore, the evaluation
of TransUNet yields strong performance with an mIoU of 86.61%
and a mean Dice coefcient of 85.12%, confrming the powerful
feature representation capability of transformer-based hybrid
architectures due to their strong global contextual aggregation.
Among these, the proposed attention-ResNet-UNet demon-
strates substantial performance improvements in both evaluation
metrics. The mIoU increases to 90.63%, representing approxi-
mately 16 percentage points (74.53% ⟶90.63%), corresponding
to a relative improvement of approximately 21.6%, while the
mean Dice coefcient rises to 86.15%, indicating a signifcant
enhancement in segmentation consistency and boundary accu-
racy. These improvements highlight the efectiveness of in-
corporating
attention
mechanisms
and
residual
feature
extraction into the segmentation framework.

It is also worth noting that improved segmentation accuracy is
particularly important for the subsequent crack width estimation
stage. Since the geometric width extraction algorithm relies di-
rectly on the spatial boundaries of the segmented crack mask,
any boundary irregularities or segmentation noise may propagate
into the width measurement process. Therefore, the substantial
improvement in mIoU and Dice scores achieved by the proposed
model provides a stronger geometric foundation for reliable
crack width quantifcation, as further validated in the subsequent
width estimation experiments.

5.2 | Crack Width Quantifcation Estimation

Table 2 summarizes the quantitative evaluation of crack width
estimation performance for the three segmentation-based mea-
surement frameworks. The results reveal a substantial im-
provement in width estimation accuracy when the proposed
attention-ResNet-UNet is employed. Specifcally, the MAE de-
creases dramatically to 2.34, while the RMSE is reduced to 3.17,
indicating that the proposed model signifcantly suppresses large
prediction errors compared with the baseline methods. In con-
trast, the FCN and UNet models exhibit considerably larger
errors, with RMSE values of 17.64 and 25.95, respectively. More
importantly, R2 for FCN and UNet are negative, indicating that
their crack width predictions are poorly correlated with the
ground-truth measurements and even perform worse than
a simple mean-value predictor. This phenomenon highlights that
segmentation masks produced by these baseline networks con-
tain substantial boundary irregularities and structural disconti-
nuities, which severely afect the reliability of the subsequent
geometric width extraction process. For TransUNet, consistent
with its strong segmentation capability, the model achieves
a noticeable improvement over traditional CNN baselines, with
an MAE of 6.77 pixels, an RMSE of 10.77 pixels, and a positive R2

value of 0.19. Although TransUNet avoids the severe failures of
FCN and UNet by yielding a positive correlation with ground-

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

truth measurements, its width estimation accuracy remains
constrained by minor boundary uncertainties inherent to global
Transformer aggregation. The proposed attention-ResNet-UNet,
however, achieves a dramatic improvement in prediction con-
sistency, with R2 increasing to 0.93. Such a high coefcient of
determination indicates a strong linear agreement between
predicted and ground-truth crack widths. This improvement
confrms that the attention-enhanced segmentation model pro-
duces crack masks with signifcantly improved boundary fdelity
and spatial continuity. This result indicates that the proposed
model captures the underlying variation of crack width mea-
surements much more efectively than the baseline models. Since
crack width estimation in this study is derived from skeleton-
based geometric analysis of the segmentation mask, even small
boundary perturbations can propagate into width measurement
errors. By improving edge fdelity and spatial consistency in
crack segmentation, the proposed model signifcantly reduces
geometric distortion during the subsequent width extraction
process,
thereby
achieving
more
accurate
crack
width
quantifcation.

To further assess the stability of model predictions, a scatter
plot was generated to visualize agreement between predicted
and ground-truth widths; tighter clustering around the
identity line indicates higher fdelity. As illustrated in Fig-
ure 5, predictions from FCN and UNet show considerable
dispersion around the identity line, with increasing deviation
observed for medium and large crack widths. This behavior
suggests instability and scale-dependent bias in width esti-
mation when segmentation boundaries are imprecise. Tran-
sUNet demonstrates a noticeably higher degree of alignment
compared to the traditional CNN baselines; however, mild
scatter persists in regions of wider crack openings, refecting
slight geometric distortions introduced by global context
modeling. In contrast, predictions generated by the proposed
attention-ResNet-UNet exhibit a much tighter clustering
around the ideal ftting line, indicating improved precision
and reduced variance. This improved correlation confrms
that enhanced segmentation fdelity directly contributes to
more reliable geometric width estimation. Residual analysis
further highlights the superiority of the proposed approach.
The residuals associated with baseline models display wide
distributions and pronounced heteroscedasticity, with error
magnitude increasing as crack width grows. Such behavior is
undesirable in engineering applications, as it implies reduced
reliability for larger or more severe cracks. By comparison, the
residuals of the proposed model are more symmetrically
distributed around zero with a signifcantly reduced spread,
indicating lower bias and improved stability across diferent
crack-width ranges. This uniform residual behavior demon-
strates that the proposed model maintains consistent per-
formance for both fne cracks and wider crack openings. These
results verify that improved segmentation fdelity, especially
more accurate boundary delineation enabled by the attention
mechanism, plays a decisive role in enhancing geometric
width extraction.

These results highlight that the accuracy of crack width esti-
mation is fundamentally constrained by segmentation boundary
fdelity. Even small boundary perturbations can introduce geo-
metric instability in skeleton-based measurement algorithms.
Therefore, improving the representation of the crack boundary

8 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

## PDF Page 009

```text
TABLE 1
|
Evaluation results of FCN, UNet, TransUNet, and the
proposed attention-ResNet-UNet models

Mean Dice similarity

Models
mIoU (%)

coefcient (%)

FCN
74.53
72.79

UNet
74.34
73.93

TransUNet
86.61
85.12

Attention-ResNet-

90.63
86.15

UNet

through attention-guided feature learning is critical for reliable
automated crack quantifcation. These results confrm that im-
proving segmentation fdelity through attention-enhanced fea-
ture
representation
leads
to
measurable
and
statistically
validated gains in crack-width pixel-estimation accuracy. This
establishes a clear and quantifable link between segmentation
performance and downstream geometric measurement quality,
underscoring the necessity of evaluating crack segmentation
models using engineering-oriented metrics rather than seg-
mentation accuracy alone.

5.3 | Error versus Crack Width Scale Analysis

Although global metrics such as MAE, RMSE, and R2 provide an
overall evaluation of crack width estimation performance, it is
also important to investigate whether the prediction accuracy
varies with the magnitude of crack width. In real-world struc-
tural inspection scenarios, cracks can exhibit a wide range of
widths, and an efective automated measurement framework
should maintain stable prediction accuracy across diferent crack
scales. To analyze the scale-dependent behavior of prediction
errors, the relationship between ground-truth crack width and
absolute estimation error was examined for the three evaluated
models. Figure 6 illustrates the distribution of absolute errors as
a function of crack width, together with linear trendlines that
reveal the overall error growth tendency.

As shown in Figure 6, the FCN model exhibits a clear positive
correlation between crack width magnitude and prediction
error. The error increases noticeably as the crack width be-
comes larger, indicating the presence of scale-dependent error
amplifcation. This phenomenon can be attributed to irreg-
ularities in the segmentation boundary. Since crack width
estimation in this study is derived from a skeleton-guided
maximum inscribed circle algorithm, even small boundary
deviations in the segmentation mask may propagate into
geometric distortion during width computation. As the crack
becomes wider, these deviations tend to be magnifed,

TABLE 2
|
Comparison of the detection performance on the seg-
mentation results of FCN, UNet, and the proposed attention-ResNet-
UNet models.

Models
MAE (px)
RMSE (px)
R2

FCN
10.00
17.64
�1.18

UNet
12.58
25.95
�3.71

TransUNet
6.77
10.77
0.19

Attention-ResNet-UNet
2.34
3.17
0.93

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

resulting in larger prediction errors. The UNet model dem-
onstrates a similar, though slightly less pronounced trend.
Although UNet improves the segmentation performance
compared with FCN, the error still increases noticeably as
crack width increases. This result suggests that the ability of
conventional convolutional segmentation architectures is
limited in maintaining stable geometric accuracy for crack
measurement tasks, particularly when dealing with wider
cracks or more complex crack boundaries.

In
contrast,
the
proposed
attention-ResNet-UNet
shows
a substantially weaker dependence of prediction error on the
magnitude of crack width. The corresponding trendline is
signifcantly fatter than those of the baseline models, and the
absolute errors remain relatively concentrated within a lower
range even for larger cracks. This indicates that the proposed
model achieves improved scale robustness in crack width
estimation. The improved behavior can be attributed to the
attention-guided feature learning mechanism, which en-
hances the representation of crack edges and fne structural
details during segmentation. By improving crack boundary
fdelity and spatial consistency, the proposed architecture
efectively suppresses the propagation of boundary pertur-
bations into the subsequent skeleton-based geometric analy-
sis. As a result, the crack width estimation process becomes
more stable across diferent crack scales. Overall, these results
demonstrate that the proposed attention-ResNet-UNet not
only reduces the overall estimation error but also improves the
robustness of crack width quantifcation across varying crack
sizes. Such scale-invariant performance is particularly desir-
able for practical SHM applications, where cracks of diferent
magnitudes must be accurately measured to enable reliable
structural condition assessment.

5.4 | Stepwise Ablation Study for Edge-Guided
CBAM

To verify the efectiveness of each component in the proposed
edge-guided CBAM module, we constructed fve sets of
comparative models under the same training strategy and data
partitioning conditions: the basic ResNet-UNet, CBAM only,
CBAM þ Edge Attention, CBAM þ Token Self-Attention, and
the complete attention-ResNet-UNet model. The experimental
results are shown in Table 3, which demonstrates that the
model performance signifcantly improved after introducing
the CBAM module, with mIoU increasing from 74.34% to
87.61% and mean Dice increasing from 73.93% to 83.17%.
These results indicate that the channel and spatial attention
mechanisms efectively enhance the model’s ability to rep-
resent features in crack regions, especially in complex back-
grounds and scenarios with small cracks. Building upon this,
the introduction of the Edge Attention branch further im-
proved model performance to 88.25% mIoU, but the gain was
relatively limited, indicating that the edge constraint mech-
anism mainly improves the continuity and structural integrity
of crack boundaries, while its improvement in overall se-
mantic segmentation ability is relatively stable. In contrast,
the performance decreased slightly after introducing the
Token Self-Attention module (mIoU = 86.67%). This may be
due to the highly elongated and localized characteristics of the
crack structure, where global modeling may introduce un-
necessary
background
interference
under
limited
data

Structural Control and Health Monitoring, 2026
9 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 009: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 009: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
100

80

Predicted segmentation value

60

40

20

0

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

20
40
60
80
100
0
Ground truth

FCN

U-Net

TransUNet

FIGURE 5
|
Scatter plots of the detection results for each model.

conditions, thus afecting the fne representation of local
boundaries. The fnal proposed model, integrating the edge-
guided CBAM that combines all three mechanisms, achieved
the best performance (mIoU = 90.63%, Dice = 86.15%), in-
dicating that local edge modeling and attention enhancement
mechanisms are complementary, enhancing the continuity

25

20

15

Absolute error

10

5

0

Attention-ResNet-UNet

y = x

and boundary accuracy of the crack structure while main-
taining global contextual information. Overall, this ablation
experiment validates the contribution of each module to crack
segmentation performance and demonstrates the efectiveness
of the proposed edge-guided CBAM in structural modeling
and feature representation.

0
10
20
30
40
50
60
70
80
Ground-truth crack width (px)

FCN
UNet
Attention-ResNet-UNet

FCN trend
UNet trend
Attention-ResNet-UNet trend

FIGURE 6
|
Relationship between crack width magnitude and absolute prediction error for segmentation models.

10 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 010: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 010: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
TABLE 3
|
Evaluation results of the stepwise ablation study.

Mean Dice si-

mIoU

milarity
coefcient (%)

Models

(%)

UNet
74.34
73.93

UNet þ CBAM
87.61
83.17

UNet þ CBAM þ Edge

88.25
83.21

attention

UNet þ CBAM þ Token self-

88.67
81.88

attention

Attention-ResNet-UNet
90.63
86.15

6
| Discussion

6.1 | Width Prediction Improvement Using an
Attention Mechanism

The efectiveness of the proposed framework in crack width
quantifcation can be fundamentally attributed to the role of
attention mechanisms in enhancing segmentation fdelity, par-
ticularly for low-contrast and fne-scale cracks. In concrete
surface images, slender cracks often exhibit weak intensity
gradients and are easily overwhelmed by background textures,
stains, or illumination variations. Conventional convolutional
networks tend to treat all feature channels equally, potentially
diluting subtle crack cues during feature aggregation. By in-
troducing channel-wise attention into the decoder, the proposed
model adaptively amplifes crack-relevant feature responses
while suppressing background-dominated channels, enabling
the network to more efectively capture low-contrast crack
patterns that are critical for accurate width estimation.

More importantly, attention-enhanced segmentation leads to
more stable and coherent crack boundaries, which directly af-
fects the reliability of geometric width extraction. Crack width
quantifcation based on skeleton-based and inscribed-circle ge-
ometry is highly sensitive to boundary perturbations; even small
segmentation errors along the crack edges can propagate into
amplifed errors in the computed width. The improved boundary
smoothness and continuity achieved by the attention mechanism
reduce such error propagation, resulting in more consistent local
width estimates along the crack skeleton. This explains why the
proposed model not only reduces average errors but also exhibits
lower residual variance and improved statistical stability, as
demonstrated in the experimental analysis. The fndings confrm
that attention mechanisms contribute to width prediction ac-
curacy not merely by improving visual segmentation quality, but
by stabilizing the geometric representation required for down-
stream measurement.

From a statistical perspective, the superiority of the proposed
model is refected not only in lower MAE and RMSE values but
also in the behavior of residual distributions and agreement
patterns. The residual analysis indicates that baseline models
exhibit pronounced heteroscedasticity, with error magnitude
increasing as crack width grows, suggesting instability and scale-
dependent bias. In contrast, the proposed model maintains
a more uniform residual distribution centered around zero,
demonstrating improved stability across diferent crack width
ranges. This behavior is particularly important for engineering

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

applications, where reliable measurement is required for both
hairline cracks and more developed cracks. The results of paired
signifcance tests further confrm that the observed improve-
ments are not incidental but statistically robust, reinforcing the
efectiveness of integrating attention mechanisms for width-
sensitive crack analysis. The strong agreement between pre-
dicted and ground-truth widths achieved by the proposed
framework also highlights the importance of evaluating seg-
mentation models using downstream, engineering-oriented
metrics rather than relying solely on segmentation accuracy
indicators. While mIoU and Dice scores provide useful in-
formation regarding region overlap, they do not fully capture the
geometric reliability required for quantitative structural assess-
ment. The fndings of this study demonstrate that a segmentation
model with moderate improvements in pixel-level metrics can
still yield disproportionately large gains in crack width estima-
tion when boundary precision and feature discrimination are
enhanced.
This
observation
underscores
the
necessity
of
adopting application-driven evaluation strategies in SHM re-
search, where measurement accuracy is ultimately more critical
than visual segmentation quality.

To further verify the stability and reliability of the proposed
method in crack width estimation, a sample-by-sample error
statistical analysis was conducted on 85 test images. For each test
image, the absolute error between the predicted crack width and
the true value was calculated, thus obtaining the error distri-
bution of each model on the test set. The statistical results are
shown in Table 4, which shows that the proposed attention-
ResNet-UNet achieves the lowest MAE of 2.34 pixels, with
a standard deviation of only 2.14, indicating that the method not
only has higher overall prediction accuracy but also exhibits
stronger consistency and stability across diferent samples. In
contrast, the MAE of FCN is 10.00 pixels (�14.53), and the MAE
of UNet is 12.58 pixels (�22.69), both signifcantly higher than
that of the proposed method and with larger fuctuations, in-
dicating that traditional segmentation models are prone to un-
stable error performance under complex crack morphologies. To
further verify whether this improvement is statistically signif-
cant, the Wilcoxon signed-rank test was used to analyze the
signifcance of the absolute errors in paired samples. This test is
applicable to paired data with nonnormal distributions and can
efectively compare the error diferences for the same test sample
under diferent models. Experimental results show that the
proposed method achieves signifcant improvements compared
to both FCN and UNet (p < 0.001). Specifcally, the comparison
between FCN and the proposed model yields p = 1.9 × 10−5, and
the comparison between UNet and the proposed model yields
p = 1.0 × 10−6, indicating that the error reduction is statistically
highly signifcant and almost impossible to be caused by random
factors. These results demonstrate that the proposed method not
only outperforms the baseline models on average in crack width
estimation tasks but also exhibits a consistent error reduction
trend across all test samples, thus validating the reliability and
stability of the proposed method in engineering applications.

6.2 | Robustness Across Diferent Crack Scales

The error–scale analysis presented in Section 5.3 reveals an
important characteristic of automated crack width estimation
systems, namely, the scale dependency of prediction errors. The

Structural Control and Health Monitoring, 2026
11 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 011: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 011: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
TABLE 4
|
Statistical analysis results comparison.

Models
MAE
Standard deviation

FCN
10.00
14.53

UNet
12.58
22.69

Attention-ResNet-UNet
2.34
2.14

baseline FCN and UNet models show a clear tendency for
prediction errors to increase as crack width becomes larger. This
phenomenon indicates that segmentation inaccuracies can
propagate and be amplifed during the geometric width esti-
mation process. Because the crack width in this study is com-
puted using a skeleton-guided maximum inscribed circle
algorithm, the fnal width measurement depends directly on the
spatial distance between the detected crack boundaries. When
the segmentation mask contains irregular or noisy edges, even
small boundary deviations may lead to exaggerated distance
measurements, particularly for wider cracks where the boundary
geometry becomes more complex. In addition, wider cracks often
exhibit more irregular boundary shapes, branching structures,
and texture variations compared with narrow cracks. These
geometric complexities increase the difculty of accurate
boundary detection for conventional convolutional segmentation
networks. As a result, segmentation errors tend to accumulate
along the crack edges, subsequently introducing instability in the
skeleton extraction and width computation stages. This explains
the increasing error trend observed for FCN and UNet in the
error–scale analysis.

In contrast, the proposed attention-ResNet-UNet demonstrates
signifcantly improved robustness across diferent crack width
ranges. The corresponding error trendline is noticeably fatter,
indicating that prediction errors remain relatively stable even as
crack width increases. This improvement can be attributed to the
attention-guided feature learning mechanism embedded within
the network architecture. By adaptively emphasizing informative
spatial features and suppressing irrelevant background re-
sponses, the attention module enhances the representation of
crack edges and fne structural details. Consequently, the net-
work is better able to preserve the geometric continuity and
boundary fdelity of cracks during segmentation. Another im-
portant factor contributing to this robustness is the stronger
feature representation capability of the residual backbone
combined with the attention mechanism. The deeper feature
extraction layers capture multiscale contextual information,
enabling the model to recognize cracks with varying widths and
shapes more efectively. This improved representation allows the
segmentation
network
to
maintain
consistent
boundary-
detection performance across diferent crack scales, thereby
reducing the propagation of segmentation errors into the sub-
sequent geometric measurement stage. Such robustness is par-
ticularly important for practical SHM applications, where cracks
may vary signifcantly in size and morphology. A measurement
framework that maintains stable accuracy across diferent crack
scales can provide more reliable quantitative information for
structural condition assessment and deterioration monitoring.

6.3 | Practical Implications and Limitations

From an engineering perspective, reliable quantifcation of crack
width is essential for evaluating the severity of structural

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

deterioration and determining appropriate maintenance strate-
gies. In many structural inspection standards, crack width is used
as a key indicator for assessing the structural condition of
reinforced concrete members. For example, specifc crack width
thresholds are often used to classify damage severity and guide
repair decisions. Therefore, improving the accuracy and con-
sistency of crack width measurements has direct implications for
infrastructure management and maintenance planning.

The
proposed
framework
demonstrates
that
integrating
attention-enhanced crack segmentation with geometry-based
width extraction can signifcantly improve the reliability of au-
tomated
crack
measurement.
By
reducing
segmentation
boundary noise and enhancing crack-edge representation, the
proposed method provides more stable geometric inputs for the
skeleton-based width estimation algorithm. This leads to more
consistent crack-width predictions and reduces the risk of
measurement errors caused by boundary irregularities. In
practical applications, such improvements may help reduce
uncertainty associated with automated visual inspection systems
and increase the confdence of engineers in using computer
vision techniques for structural assessment. Another important
implication of this study is that segmentation accuracy alone may
not be sufcient for reliable crack quantifcation. Many previous
studies focus primarily on improving pixel-level classifcation
metrics such as mIoU or Dice score. However, the present results
demonstrate that preserving the geometric fdelity of crack
boundaries is equally important for downstream measurement
tasks. Even if a segmentation model achieves relatively high
classifcation accuracy, small boundary perturbations may still
lead to signifcant measurement errors when geometric algo-
rithms are applied. Therefore, future research on automated
crack inspection systems should consider both segmentation
accuracy and geometric consistency as key evaluation criteria.

Despite the promising results, several limitations should be ac-
knowledged. First, the crack width estimation in this study is based
on two-dimensional image measurements, which may be infu-
enced by image resolution, camera calibration, and perspective
distortion. In real inspection environments, variations in lighting
conditions, surface textures, and environmental noise may also
afect segmentation performance. Second, although FCN and UNet
were selected as representative baseline models, future studies
should incorporate recent attention-based and transformer-based
crack segmentation architectures, such as STRNet, AFFNet,
ATCrack, and Swin-based networks, to further investigate the re-
lationship between segmentation fdelity and crack width quanti-
fcation accuracy. Third, the skeleton-guided maximum inscribed
circle algorithm, while efective for most crack geometries, remains
sensitive to segmentation noise at the boundary level. Although the
proposed attention-enhanced segmentation signifcantly mitigates
this issue, residual noise or local artifacts may still infuence width
estimation
in
isolated
cases.
Additional
postprocessing
or
uncertainty-aware geometric modeling could further enhance ro-
bustness. Fourth, extremely wide cracks or cracks with complex
internal structures may require special handling. In such cases, the
assumption that a single inscribed circle adequately represents local
crack width may become less accurate, and alternative geometric
descriptors or adaptive strategies may be necessary to fully capture
crack morphology. It should also be noted that the reference crack
widths used in this study were derived from manually annotated
masks rather than direct physical measurements. While this strategy

12 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 012: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 012: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 013

```text
enables a controlled investigation of the relationship between
segmentation fdelity and crack width quantifcation, it does not
provide engineering-level validation of absolute crack width accu-
racy. Future work may address these limitations by integrating
additional sensing modalities and more advanced modeling
strategies.

7 | Conclusions

This study presents an improved crack-width quantifcation
framework that integrates an attention-ResNet-UNet segmen-
tation model with a skeleton-guided inscribed-circle width-
extraction algorithm. The proposed approach enhances the
geometric reliability of crack width estimation and provides
a more stable computational basis for structural crack assess-
ment. The main fndings of this study can be summarized as
follows:

1. The proposed attention-ResNet-UNet incorporates atten-
tion mechanisms into the decoder to strengthen the rep-
resentation of fne crack structures and boundary details.
This design signifcantly improves crack segmentation f-
delity compared with conventional architectures.

2. Compared with baseline models such as FCN and UNet, the
attention-ResNet-UNet achieves substantial performance
gains, increasing mIoU to 90.63% and the Dice similarity
coefcient to 86.15%. These results indicate that the
attention-enhanced architecture can more efectively cap-
ture fne crack structures and maintain the continuity of
crack boundaries.

3. Experimental results show that the proposed framework
reduces the MAE and RMSE to 2.34 and 3.17, respectively,
while increasing the R2 to 0.93. Scatter plots further reveal
tighter clustering around the ideal prediction line, in-
dicating stronger agreement between the predicted and
ground-truth crack widths.

4. More importantly, this study demonstrates that segmen-
tation accuracy alone is insufcient for evaluating vision-
based crack inspection systems. The results reveal that
preserving crack boundary fdelity is critical for reliable
crack width quantifcation, highlighting the importance of
engineering-oriented evaluation metrics beyond conven-
tional pixel-level segmentation measures.

These fndings highlight that preserving the geometric fdelity of
crack boundaries is a key requirement for reliable automated
crack measurement. Nevertheless, the present results are based
on
mask-derived
pixel-width
references,
and
independent
physical calibration and feld validation are required before the
framework can be used for absolute crack-width measurement.
Several promising research directions can be pursued to further
extend the proposed framework. One important avenue is the
integration of Bayesian uncertainty modeling into crack width
prediction, enabling the estimation of confdence intervals
alongside width values. Such uncertainty-aware predictions
would enhance the reliability and interpretability of automated
crack assessment, particularly in safety-critical applications.
Another potential extension involves multitask learning, where
crack segmentation and width regression are jointly optimized
within a unifed network. By explicitly supervising width-related

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

features during training, the model may further improve geo-
metric sensitivity and reduce reliance on postprocessing algo-
rithms. Considering that the current dataset comprises images
collected from diverse engineering scenarios with varying im-
aging scales, direct comparison against a unifed physical ref-
erence is not feasible. Future work will, therefore, establish an
independent physical reference using digital microscopes, crack-
width gauges, or high-resolution laser scanning systems to
evaluate the absolute measurement accuracy of the proposed
framework under real-world conditions. Beyond 2D image-based
analysis, future work may explore 3D crack profling by com-
bining multiview imaging, depth sensing, or point cloud data.
Three-dimensional crack characterization would enable a more
comprehensive assessment of crack geometry, including depth
and volume, and further strengthen the connection between
visual damage detection and structural performance evaluation.
Finally, feld deployment and real-world validation represent
essential next steps. Integrating the proposed framework into
mobile inspection platforms, UAV-based systems, or on-site
monitoring tools would facilitate large-scale crack assessment
and support data-driven maintenance decision-making for
concrete infrastructures.

Author Contributions

All authors conceived and designed the study. Conceptualization,
methodology, and original draft writing: Jiehui Wang; methodology,
validation, and editing: Ziyang Chen; conceptualization, review, and
editing: Hongyuan Guo; conceptualization, methodology, review, and
supervision: Jian-Guo Dai.

Acknowledgments

The research was supported by the City University of Hong Kong Startup
Funding “Advanced Functional Construction Materials (AFCM) for
Sustainable Built Environment” (Project code: 9380165) and a Theme-
Based Research Scheme (TRS) Project From the Research Grant Council
in Hong Kong, under project T43-101/26-N.

Funding

The study was supported by the City University of Hong Kong, 10.13039/
100007567, 9380165 and Theme-based Research Scheme (TRS) Project
from the Research Grant Council in Hong Kong, T43-101/26-N.

Disclosure

All authors have read and approved the fnal version of the manuscript to
be published.

Conficts of Interest

The authors declare no conficts of interest.

Data Availability Statement

Data will be made available on reasonable request.

References

1. A. Mohan and S. Poobal, “Crack Detection Using Image Processing: A
Critical Review and Analysis,” Alexandria Engineering Journal 57, no. 2
(2018): 787–798, https://doi.org/10.1016/j.aej.2017.01.020.

2. M. Maeda, H. Al-Washali, and K. Matsukawa, “An Overview of Post
Earthquake Damage and Residual Capacity Evaluation for Reinforced
Concrete Buildings in Japan,” in Proceedings of the 8th International
Conference on Computational Methods in Structural Dynamics and
Earthquake Engineering (Greece: Crete, June, 2019), 24–26.

Structural Control and Health Monitoring, 2026
13 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]

## PDF Page 014

```text
3. JBDPA/The Japan Building Disaster Prevention Association, Guide-
line for Post-earthquake Damage Evaluation and Rehabilitation.

4. Fib-FederationInternationale Du Beton, Fib Model Code for Concrete
Structures 2010 (John Wiley & Sons, 2013).

5. M. Basteskår, M. Engen, T. Kanstad, and K. T. Fosså, “A Review of
Literature and Code Requirements for the Crack Width Limitations for
Design of Concrete Structures in Serviceability Limit States,” Structural
Concrete
20,
no.
2
(2019):
678–688,
https://doi.org/10.1002/
suco.201800183.

6. R. Kirthiga and S. Elavenil, “A Survey on Crack Detection in Concrete
Surface Using Image Processing and Machine Learning,” Journal of
Building Pathology and Rehabilitation 9, no. 1 (2024): 15, https://doi.org/
10.1007/s41024-023-00371-6.

7. R. Wang, R. Q. Chen, X. X. Guo, J. X. Liu, and H. Y. Yu, “Automatic
Recognition System for Concrete Cracks With Support Vector Machine
Based on Crack Features,” Scientifc Reports 14, no. 1 (2024): 20057,
https://doi.org/10.1038/s41598-024-71075-1.

8. Y. Shi, L. Cui, Z. Qi, F. Meng, and Z. Chen, “Automatic Road Crack
Detection Using Random Structured Forests,” IEEE Transactions on
Intelligent Transportation Systems 17, no. 12 (2016): 3434–3445, https://
doi.org/10.1109/tits.2016.2552248.

9. M. S. Kaseko and S. G. Ritchie, “A Neural Network-Based Method-
ology for Pavement Crack Detection and Classifcation,” Transportation
Research Part C: Emerging Technologies 1, no. 4 (1993): 275–291, https://
doi.org/10.1016/0968-090x(93)90002-w.

10. Z. Chen, J. Wang, and J. G. Dai, “Attention-Enhanced Dual-Stage
Deep Learning for Automated Tunnel Crack Detection and Quantif-
cation,” Computer-Aided Civil and Infrastructure Engineering 41 (2026):
100020, https://doi.org/10.1016/j.cacaie.2026.100020.

11. J. Wang, T. Ueda, P. Wang, Z. Li, and Y. Li, “Building Damage In-
spection Method Using UAV-Based Data Acquisition and Deep Learning-
Based Crack Detection,” Journal of Civil Structural Health Monitoring 15,
no. 1 (2025): 151–171, https://doi.org/10.1007/s13349-024-00836-3.

12. J. Wang, Z. Wang, Y. Wang, and Z. Li, “Automated Multi-Type
Damage Detection Framework in Reinforced Concrete Structures via
Data Augmentation and Deep Segmentation Networks,” Journal of Civil
Structural Health Monitoring 15, no. 8 (2025): 1–24, https://doi.org/
10.1007/s13349-025-01020-x.

13. J. Wang and T. Ueda, “Automatic Damage Detection and Segmen-
tation Using Deep Learning Algorithms in Reinforced Concrete Structure
Inspections,” Structural Concrete 26, no. 5 (2025): 5511–5534, https://
doi.org/10.1002/suco.202400722.

14. Y. A. Hsieh and Y. J. Tsai, “Machine Learning for Crack Detection:
Review and Model Performance Comparison,” Journal of Computing in
Civil Engineering 34, no. 5 (2020): 04020038, https://doi.org/10.1061/
(asce)cp.1943-5487.0000918.

15. C. V. Dung and L. D. Anh, “Autonomous Concrete Crack Detection
Using Deep Fully Convolutional Neural Network,” Automation in
Construction
99
(2019):
52–58,
https://doi.org/10.1016/
j.autcon.2018.11.028.

16. Y. Ren, J. Huang, Z. Hong, et al., “Image-Based Concrete Crack
Detection in Tunnels Using Deep Fully Convolutional Networks,”
Construction and Building Materials 234 (2020): 117367, https://doi.org/
10.1016/j.conbuildmat.2019.117367.

17. S. Li, X. Zhao, and G. Zhou, “Automatic Pixel‐Level Multiple Damage
Detection of Concrete Structure Using Fully Convolutional Network,”
Computer-Aided Civil and Infrastructure Engineering 34, no. 7 (2019):
616–634, https://doi.org/10.1111/mice.12433.

18. Z. Liu, Y. Cao, Y. Wang, and W. Wang, “Computer Vision-Based
Concrete Crack Detection Using U-Net Fully Convolutional Networks,”
Automation in Construction 104 (2019): 129–139, https://doi.org/10.1016/
j.autcon.2019.04.005.

 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

19. L. Zhang, J. Shen, and B. Zhu, “A Research on an Improved Unet-
Based Concrete Crack Detection Algorithm,” Structural Health Moni-
toring
20,
no.
4
(2021):
1864–1879,
https://doi.org/10.1177/
1475921720940068.

20. C. Yu, J. Du, M. Li, Y. Li, and W. Li, “An Improved U-Net Model for
Concrete Crack Detection,” Machine Learning with Applications 10
(2022): 100436, https://doi.org/10.1016/j.mlwa.2022.100436.

21. M. Alipour and D. K. Harris, “Increasing the Robustness of Material-
Specifc Deep Learning Models for Crack Detection Across Diferent
Materials,” Engineering Structures 206 (2020): 110157, https://doi.org/
10.1016/j.engstruct.2019.110157.

22. W. Zhao, Y. Liu, J. Zhang, Y. Shao, and J. Shu, “Automatic Pixel‐Level
Crack Detection and Evaluation of Concrete Structures Using Deep
Learning,” Structural Control and Health Monitoring 29, no. 8 (2022):
e2981, https://doi.org/10.1002/stc.2981.

23. K. Ohsasa, S. Kamada, and Y. Takase, “Crack Width and Spacing
Measurement Using Deep Learning and Damage Assessment for Rein-
forced Concrete Non-Structural Wall,” Case Studies in Construction
Materials 21 (2024): e03779, https://doi.org/10.1016/j.cscm.2024.e03779.

24. P. Wang, J. Wang, Q. Liu, L. Fang, and J. Xiao, “Fusion-Based
Damage Segmentation for Multimodal Building Façade Images from
an End-to-End Perspective,” Buildings 15, no. 1 (2024): 63, https://
doi.org/10.3390/buildings15010063.

25. J. Wang, Y. Yang, Z. Wang, L. Lv, and T. Ueda, “A Scalable UAV-
Based Structural Health Monitoring Framework Using Augmented Deep
Learning for Multilevel Damage Classifcation,” Journal of Civil Struc-
tural Health Monitoring 16, no. 1 (2026): 14, https://doi.org/10.1007/
s13349-025-01050-5.

26. Y. J. Cha, W. Choi, and O. Büyüköztürk, “Deep Learning‐Based
Crack Damage Detection Using Convolutional Neural Networks,”
Computer-Aided Civil and Infrastructure Engineering 32, no. 5 (2017):
361–378, https://doi.org/10.1111/mice.12263.

27. Y. J. Cha, W. Choi, G. Suh, S. Mahmoudkhani, and O. Büyüköztürk,
“Autonomous Structural Visual Inspection Using Region‐Based Deep
Learning for Detecting Multiple Damage Types,” Computer-Aided Civil
and Infrastructure Engineering 33, no. 9 (2018): 731–747, https://doi.org/
10.1111/mice.12334.

28. W. Choi and Y. J. Cha, “SDDNet: Real-Time Crack Segmentation,”
IEEE Transactions on Industrial Electronics 67, no. 9 (2019): 8016–8025,
https://doi.org/10.1109/tie.2019.2945265.

29. J. Hu, L. Shen, and G. Sun, “Squeeze-And-Excitation Networks,” in
Proceedings of the IEEE Conference on Computer Vision and Pattern
Recognition (2018), 7132–7141.

30. S. Woo, J. Park, J. Y. Lee, and I. S. Kweon, “Cbam: Convolutional
Block Attention Module,” in Proceedings of the European Conference on
Computer Vision (ECCV) (2018), 3–19.

31. W. Song, G. Jia, D. Jia, and H. Zhu, “Automatic Pavement Crack
Detection and Classifcation Using Multiscale Feature Attention Net-
work,” IEEE Access 7 (2019): 171001–171012, https://doi.org/10.1109/
access.2019.2956191.

32. Z. Qu, W. Chen, S. Y. Wang, T. M. Yi, and L. Liu, “A Crack Detection
Algorithm for Concrete Pavement Based on Attention Mechanism and
Multi-Features Fusion,” IEEE Transactions on Intelligent Transportation
Systems
23,
no.
8
(2021):
11710–11719,
https://doi.org/10.1109/
tits.2021.3106647.

33. D. H. Kang and Y. J. Cha, “Efcient Attention-Based Deep Encoder
and Decoder for Automatic Crack Segmentation,” Structural Health
Monitoring
21,
no.
5
(2022):
2190–2205,
https://doi.org/10.1177/
14759217211053776.

34. J. Hang, Y. Wu, Y. Li, T. Lai, J. Zhang, and Y. Li, “A Deep Learning
Semantic
Segmentation
Network With
Attention
Mechanism for

14 of 15
Structural Control and Health Monitoring, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 014: ROTATED_TEXT]

## PDF Page 015

```text
 schm, 2026, 1, Downloaded from https://onlinelibrary.wiley.com/doi/10.1155/stc/5802814 by Nat Prov Indonesia, Wiley Online Library on [06/12/2026]. See the Terms and Conditions (https://onlinelibrary.wiley.com/terms-and-conditions) on Wiley Online Library for rules of use; OA articles are governed by the applicable Creative Commons License

Concrete Crack Detection,” Structural Health Monitoring 22, no. 5 (2023):
3006–3026, https://doi.org/10.1177/14759217221126170.

35. Y. Li, M. Yu, D. Wu, R. Li, K. Xu, and L. Cheng, “Automatic Pixel-
Level Detection Method for Concrete Crack With Channel-Spatial At-
tention Convolution Neural Network,” Structural Health Monitoring 22,
no. 2 (2023): 1460–1477, https://doi.org/10.1177/14759217221109496.

36. F. Guo, J. Liu, C. Lv, and H. Yu, “A Novel Transformer-Based
Network With Attention Mechanism for Automatic Pavement Crack
Detection,” Construction and Building Materials 391 (2023): 131852,
https://doi.org/10.1016/j.conbuildmat.2023.131852.

37. Y. Wu, S. Li, J. Zhang, Y. Li, Y. Li, and Y. Zhang, “Dual Attention
Transformer Network for Pixel-Level Concrete Crack Segmentation
Considering Camera Placement,” Automation in Construction 157 (2024):
105166, https://doi.org/10.1016/j.autcon.2023.105166.

38. H. Cho, H. J. Yoon, and J. Y. Jung, “Image-Based Crack Detection
Using Crack Width Transform (CWT) Algorithm,” IEEE Access 6 (2018):
60100–60114, https://doi.org/10.1109/access.2018.2875889.

39. Y. S. Yang, C. L. Wu, T. T. Hsu, H. C. Yang, H. J. Lu, and C. C. Chang,
“Image Analysis Method for Crack Distribution and Width Estimation
for Reinforced Concrete Structures,” Automation in Construction 91
(2018): 120–132, https://doi.org/10.1016/j.autcon.2018.03.012.

40. Y. Liu, J. Yao, X. Lu, R. Xie, and L. Li, “DeepCrack: A Deep Hier-
archical Feature Learning Architecture for Crack Segmentation,” Neu-
rocomputing
338
(2019):
139–153,
https://doi.org/10.1016/
j.neucom.2019.01.036.

41. K. Tomaszkiewicz and T. Owerko, “A Pre-Failure Narrow Concrete
Cracks Dataset for Engineering Structures Damage Classifcation and
Segmentation,” Scientifc Data 10, no. 1 (2023): 925, https://doi.org/
10.1038/s41597-023-02839-z.

42. K.
Chaiyasarn,
M.
Zhou,
H.
Mohamad,
S.
Kongsilp,
and
N. Poovarodom, “Integrated Pixel-Level CNN-FCN Crack Detection via
Photogrammetric 3D Texture Mapping of Concrete Structures,” Auto-
mation in Construction 140 (2022): 104388, https://doi.org/10.1016/
j.autcon.2022.104388.

43. H. Zhang, J. Liu, and G. Hu, “FCN Attention Enhancing Asphalt
Pavement Crack Detection Through Attention Mechanisms and Fully
Convolutional Networks,” Scientifc Reports 15, no. 1 (2025): 25257,
https://doi.org/10.1038/s41598-025-92971-0.

44. O. Ronneberger, P. Fischer, and T. Brox, “U-Net: Convolutional
Networks for Biomedical Image Segmentation,” in Medical Image
Computing and Computer-Assisted Intervention–MICCAI 2015. MICCAI
2015, ed. N. Navab, J. Hornegger, W. Wells, and A. Frangi, 9351 (Cham:
Springer, 2015), 234–241, https://doi.org/10.1007/978-3-319-24574-4_28.

45. B. Garg, D. C. Lohani, and B. Rana, “A Comparative Study of U-Net-
Based Segmentation Architectures for Crack Detection,” Procedia
Computer
Science
258
(2025):
3305–3314,
https://doi.org/10.1016/
j.procs.2025.04.588.

46. F. Liu and L. Wang, “UNet-Based Model for Crack Detection In-
tegrating Visual Explanations,” Construction and Building Materials 322
(2022): 126265, https://doi.org/10.1016/j.conbuildmat.2021.126265.

47. B. Li, X. Chu, F. Lin, F. Wu, S. Jin, and K. Zhang, “A Highly Efcient
Tunnel Lining Crack Detection Model Based on Mini-Unet,” Scientifc
Reports 14, no. 1 (2024): 28234, https://doi.org/10.1038/s41598-024-
79919-6.

48. M. He and T. L. Lau, “Crackham: A Novel Automatic Crack De-
tection Network Based on u-Net for Asphalt Pavement,” IEEE Access 12
(2024): 12655–12666, https://doi.org/10.1109/access.2024.3353729.

49. J. X Chen, Y. Lu, Q. Yu, et al., “Transunet: Transformers Make Strong
Encoders for Medical Image Segmentation,” (2021), arXiv preprint arXiv:
2102.04306.

Structural Control and Health Monitoring, 2026
15 of 15
```

[EXTRACTION_LIMITATION: physical PDF page 015: ROTATED_TEXT]
