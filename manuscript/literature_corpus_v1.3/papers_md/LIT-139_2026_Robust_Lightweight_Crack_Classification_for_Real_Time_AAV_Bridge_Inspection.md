---
paper_id: "LIT-139"
original_filename: "2026 Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection.pdf"
original_relative_path: "papers/2026 Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection.pdf"
original_pdf_sha256: "cc934be03c3388dad2638aaf3c46e9d82d7c848efb9ee97f8ea73fb86386f74c"
title: "Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection"
authors: "Li, Wei and Li, Haisheng and Li, Weijie and Wang, Jiandong and Ma, Kaichen and Yang, Luming"
year: 2026
journal_or_conference: "IEEE Access"
doi: "10.1109/ACCESS.2026.3698869"
pdf_page_count: 13
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Received 7 May 2026, accepted 28 May 2026, date of publication 1 June 2026, date of current version 1 July 2026.

Digital Object Identifier 10.1109/ACCESS.2026.3698869

Robust Lightweight Crack Classification for
Real-Time AAV Bridge Inspection

WEI LI
1, HAISHENG LI2, WEIJIE LI1, JIANDONG WANG2, KAICHEN MA1, AND LUMING YANG2

1Greater Bay Area Super Bridge Maintenance Technology Center, Guangdong Provincial Highway Construction Company Ltd., Guangzhou, Guangdong 510623,
China
2Guangdong AIHISUN Technology Company Ltd., Guangzhou, Guangdong 510663, China

Corresponding author: Wei Li (562935304@qq.com)

This work was supported by the Science and Technology Project of Guangdong Provincial Communication Group Company Ltd.,
under Grant JT2025YB03.

ABSTRACT With the widespread application of Autonomous Aerial Vehicles (AAVs) in bridge structural
health monitoring, deep learning-based automatic crack detection has become a major research focus.
However, practical AAV inspections still face four key challenges: weak crack features, degraded imaging
conditions, severe class imbalance, and limited computational resources for practical AAV inspection
workflows. To address these issues, this paper proposes a unified lightweight convolutional neural network
framework composed of four synergistic components: a lightweight backbone network, a Convolutional
Block Attention Module (CBAM) for channel and spatial enhancement, a directed robust augmentation
strategy based on inspection-scene priors, and Focal Loss for hard-sample learning under class imbalance.
Experiments on the SDNET2018 bridge deck dataset show that the proposed method achieves an inference
speed of 825 FPS with only 11.21M parameters and 1.82G FLOPs. Compared with the baseline model,
the complete framework improves the F1-score by 2.51% and recall by 3.95%. In addition, Grad-CAM
visualizations indicate that the introduced attention module shifts the model’s focus from scattered regions
to precise tracking along crack trajectories. Overall, this study achieves a strong balance among accuracy,
speed, and robustness, providing a practical solution for ground-station assisted real-time deployment in
AAV bridge inspections. The source code is available at: https://github.com/skylynf/AttXNet

INDEX TERMS AAV bridge inspection, crack classification, lightweight CNN, attention, robust training.

I. INTRODUCTION
Bridges are indispensable components of modern transporta-
tion networks and play a fundamental role in sustaining
regional connectivity, economic activity, and public safety.
As bridge networks continue to age under long-term service
conditions, routine condition assessment and structural
health monitoring have become central tasks in bridge
asset management. In practical engineering, local surface
defects are often the most direct and accessible indicators
of structural condition, among which concrete cracking
is one of the most common and visually observable
forms of deterioration. Crack information is of considerable
importance for evaluating durability, identifying potential

The associate editor coordinating the review of this manuscript and

approving it for publication was Jeon Gwanggil
.

damage evolution, and supporting maintenance and rehabili-
tation decisions [1], [2].

For decades, bridge inspection has relied primarily on close
visual examination supported by auxiliary access equipment.
At the same time, non-destructive evaluation and structural
health monitoring technologies have continuously expanded
the technical toolkit available for bridge assessment. Within
this broader development, computer vision has emerged as
an attractive complement to conventional inspection because
it enables remote, non-contact, and data-rich observation of
structural surfaces and responses. Recent reviews have shown
that vision-based approaches are now used not only for local
defect identification, such as cracks, spalling, corrosion, and
delamination, but also for broader monitoring tasks including
displacement measurement, vibration analysis, and structural
behavior characterization [1], [2]. This evolution has laid an
important foundation for image-based damage assessment.

97790
 2026 The Authors. This work is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 License.

For more information, see https://creativecommons.org/licenses/by-nc-nd/4.0/
VOLUME 14, 2026
```

## PDF Page 002

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

The rapid development of Autonomous Aerial Vehicles
(AAVs) has further accelerated this transformation. Early
studies already demonstrated the feasibility of using AAV
platforms for bridge-oriented sensing and visual servoing,
showing that aerial systems could approach bridge surfaces
and maintain appropriate viewpoints for inspection tasks [3].
Subsequent field investigations confirmed that AAVs can
collect imagery suitable not only for qualitative observation
but also for quantitative infrastructure evaluation, including
crack visibility analysis, deformation-related measurement,
and three-dimensional information acquisition [4]. With
continuing advances in flight control, onboard stabilization,
camera resolution, and mission planning, AAVs have become
an increasingly practical platform for bridge inspection,
especially in areas that are difficult, hazardous, or inefficient
to access by traditional means [5], [6], [7].

Beyond simple image capture, AAV-based bridge inspec-
tion has gradually expanded toward multi-source and
digitalized data acquisition. Existing studies and reviews
have reported the use of RGB imaging, infrared ther-
mography, LiDAR, photogrammetry, and three-dimensional
reconstruction for bridge condition assessment, enabling
richer descriptions of decks, girders, piers, bearings, and
other structural components [2], [6], [7]. In this context, AAV
inspection is no longer viewed merely as a tool for visual
documentation, but as an important carrier of high-quality
sensing data for automated bridge evaluation.

In parallel with advances in data acquisition, automated
crack recognition has evolved rapidly from handcrafted
image processing methods to data-driven deep learning
approaches. In the field of civil infrastructure inspection,
convolutional neural networks and their derivatives have
significantly improved the ability to learn crack-related
texture, morphology, and contextual information directly
from images. As a result, deep learning has been widely
adopted for image-level crack classification, object-level
defect detection, and pixel-level crack segmentation [1],
[8], [9]. Compared with traditional thresholding-, filtering-,
or edge-based techniques, deep networks provide a more
unified learning framework for extracting discriminative
crack features from complex concrete surfaces.

The maturation of public benchmark datasets has further
promoted this research direction. A representative example
is SDNET2018, which contains more than 56,000 annotated
images of cracked and non-cracked concrete surfaces from
bridge decks, walls, and pavements, and has become one
of the most widely used datasets for evaluating concrete
crack detection algorithms [10]. With such datasets, the
research community has been able to systematically compare
different model architectures and training paradigms, thereby
accelerating the development of practical crack inspection
methods for real engineering scenarios.

Overall, the convergence of bridge structural health
monitoring, computer vision, AAV-based sensing, and deep
learning has created a strong technical basis for automated
bridge crack inspection. From the perspective of bridge

maintenance practice, AAV platforms provide efficient
access to visual data; from the perspective of intelligent per-
ception, deep neural networks provide increasingly powerful
tools for extracting crack-related information from those data.
This integration has made automated crack classification
an important research direction for next-generation bridge
inspection systems and an essential step toward more
intelligent bridge management.

Although Convolutional Neural Network (CNN)-based
visual detection methods have made substantial progress,
practical AAV bridge inspection still faces four major
challenges [11], [12]:

1) Difficulty in Extracting Crack Features: Early-stage
cracks are usually thin and low-contrast, and are there-
fore easily confused with background scratches, water
stains, and natural bridge-deck textures [13], [14].
2) Poor Robustness to Imaging Environments: Image
quality often degrades due to AAV flight vibration,
autofocus shifts [15], and outdoor factors such as
backlighting, shadows, and haze [16].
3) Limited Edge-Computing Resources: AAV onboard
platforms have strict constraints on power and compu-
tation, making parameter-heavy and computationally
intensive models difficult to deploy.
4) Severe Class Imbalance: In large-scale inspection
datasets, crack samples account for only a small
proportion, causing models to be biased toward the
majority non-crack class during training.

Existing methods often fail to balance these constraints
effectively: heavyweight models provide high accuracy but
cannot support real-time onboard inference; lightweight
models are efficient but frequently lack sufficient represen-
tation capacity for weak crack features; and generic aug-
mentation pipelines are rarely tailored to inspection-specific
degradation patterns [17].

To address these practical limitations, this paper proposes
a unified lightweight crack-classification framework for
AAV-based bridge inspection, targeting an effective balance
among accuracy, speed, and robustness. Rather than claiming
a fundamentally new architecture, this work emphasizes
deployable engineering integration. The main contributions
are summarized as follows:

• Unified Deployment Framework for AAV Inspec-
tion: We develop a highly integrated lightweight
framework for AAV bridge inspection. By combining
a lightweight backbone, attention, robust augmentation,
and Focal Loss, the system satisfies real-time deploy-
ment constraints in a ground-station assisted workflow.

• Directed Augmentation for Inspection Degradation:
We design a directed data-augmentation strategy guided
by real inspection-scene priors to simulate typical
degradation patterns, thereby reducing the distribution
gap between training and deployment environments.

• Systematic Empirical Study on Module Synergy:
We provide systematic empirical analysis of the

VOLUME 14, 2026
97791
```

## PDF Page 003

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

functional roles and synergy among Robust Augmenta-
tion (RA), Focal Loss (FL), and CBAM. In particular,
we identify the practical exclusivity between FL and
class sampling, and show that a unified mechanism can
handle both class imbalance and hard-sample mining.

• Deployable Performance under Lightweight Con-
straints: We demonstrate robust and practical perfor-
mance as shown in Figure 1 under strict lightweight
constraints. Extensive ablation studies, cross-backbone
generalization, and Grad-CAM interpretability analysis
verify both reliability and precise crack-trajectory track-
ing capability in real engineering scenarios.

FIGURE 1. Three-dimensional comparison of FPS, test F1 score, and
number of parameters (model size) among the baseline, our method, and
untested references. Our framework achieves a favorable balance
between efficiency and accuracy, improving overall model performance.

II. RELATED WORK
A. AAV-BASED INFRASTRUCTURE INSPECTION
AND DEEP LEARNING
The integration of AAVs and deep learning has revolutionized
structural health monitoring. Traditional manual inspections
are increasingly being replaced by AAV platforms equipped
with high-definition cameras, which offer superior safety and
efficiency. Recent studies have extensively explored Convo-
lutional Neural Networks (CNNs) [18] for crack detection
in AAV imagery. For instance, Li et al. [11] demonstrated
the efficacy of Faster R-CNN for automatic bridge crack
detection using AAVs, highlighting the importance of stable
imaging distances. More recent studies further broaden
the technical landscape of AAV-enabled inspection and
analysis. In addition to vision-based crack recognition, radar-
assisted deep learning has been introduced for predictive
beamforming and trajectory-aware AAV coordination in
dynamic environments [19], while graph neural networks
and deep unfolding have been adopted for intelligent multi-
AAV 3D trajectory and resource control [20]. In geotechnical
and hazard-monitoring scenarios, AAV photogrammetry has
also been integrated with advanced numerical modeling
to characterize rockfall evolution and high-steep slope
instability [21]. These latest studies show that current AAV

research is moving toward tighter integration among percep-
tion, decision-making, and deployment-aware intelligence,
which provides an important context for lightweight visual
inspection systems.

B. LIGHTWEIGHT NETWORKS AND EDGE DEPLOYMENT
A major bottleneck in real-time AAV inspection is the limited
computational capacity and power supply of onboard edge
devices [22], [23]. Consequently, deploying heavyweight
models is often impractical. Zhou et al. [24] utilized a
lightweight transfer-learning approach with EfficientNetB0
for real-time autonomous crack detection on drones. Sim-
ilarly, Xiang et al. [25] proposed a lightweight detec-
tor specifically optimized for AAV road crack detection,
significantly reducing model parameters while maintain-
ing performance. Recent 2024–2026 studies have further
strengthened this direction. Yao et al. [14] proposed a
few-shot low-light crack segmentation model for AAV
inspection, showing the importance of efficiency under
adverse illumination. Wang et al. [23] developed an improved
MobileNetV3-based crack recognition model, and Pan and
Zhang [22] reported a real-time lightweight network tai-
lored to transportation-oriented crack detection. Beyond
crack inspection, lightweight hybrid vision transformers
with attention have also shown strong representational
efficiency in visual classification tasks, indicating the
growing value of transformer-assisted compact models
for resource-constrained platforms [26]. In this paper,
we evaluate mainstream lightweight backbones, selecting
ResNet18 [18] as the optimal baseline due to its high
inference speed and structural simplicity, which facil-
itates the independent evaluation of external attention
modules.

C. ATTENTION MECHANISMS FOR WEAK
FEATURE EXTRACTION
Early-stage cracks are often thin and exhibit low con-
trast, making them difficult to distinguish from natural
concrete textures or scratches. The Convolutional Block
Attention Module (CBAM) [27] is a prominent technique
that sequentially infers attention maps along channel and
spatial dimensions, effectively highlighting salient features
while suppressing irrelevant background noise. Recent
applications, such as the attention mechanisms explored
by Ji et al. [28] for concrete crack detection, further
validate the necessity of attention modules in complex
structural environments. At the same time, transformer-
based visual modeling has become an increasingly important
direction because it captures long-range dependencies and
global structural context more effectively than purely local
convolutions. Hybrid lightweight transformer architectures
with attention have recently achieved strong performance
in visual feature extraction and classification [26], sug-
gesting promising potential for crack inspection tasks
where both local fine textures and broader contextual cues

97792
VOLUME 14, 2026
```

## PDF Page 004

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 2. Overview of the proposed AAV-based bridge crack detection framework. Raw bridge surface images are first processed through a data
augmentation module that simulates realistic environmental disturbances, including motion blur, shadow, low illumination, fog, defocus blur, perspective
distortion, and contrast degradation. The augmented images are then fed into a ResNet18 backbone for hierarchical feature extraction. A Convolutional
Block Attention Module (CBAM) is integrated to refine feature representation through sequential channel attention and spatial attention mechanisms.
The refined feature tensor is passed through global average pooling and a fully connected layer to produce a binary classification result (crack /
non-crack). Focal Loss is employed to address class imbalance and emphasize hard samples. Grad-CAM visualization is used to highlight crack
localization and enhance model interpretability.

are important. Our framework integrates CBAM to precisely
track crack trajectories without introducing significant com-
putational overhead, while remaining compatible with future
lightweight transformer extensions.

D. CLASS IMBALANCE AND ROBUST TRAINING
In real-world inspection datasets, such as the widely used
SDNET2018 dataset [29], the ratio of crack to non-crack
samples is extremely imbalanced. Standard cross-entropy
loss often leads to models that are biased toward the
majority background class. To counter this, Lin et al. [30]
introduced Focal Loss, which dynamically scales the loss
based on prediction confidence, forcing the model to focus
on hard-to-classify examples. Furthermore, while generic
data augmentation is common, it often fails to capture the
specific degradations of AAV inspections. Recent studies
have increasingly emphasized robust defect analysis under
challenging acquisition conditions, including low-light crack
inspection [14], motion-blur enhancement in AAV concrete

imagery [16], and no-reference image-quality-guided opti-
mization for mobile tunnel crack detection [15]. Robust
geometric and structural analysis has also advanced rapidly
in adjacent inspection domains: AAV photogrammetry has
been combined with cone complementary-based 3D-DDA
to analyze rockfall evolution [21], and 3D laser scanning
has been integrated with discontinuity identification and
DDA simulation to improve reliability in hazard characteriza-
tion [31]. Together, these developments highlight that modern
defect analysis is evolving toward robust, multi-condition,
and deployment-aware systems. Our directed augmentation
strategy follows the same practical motivation by simulating
typical AAV imaging degradations and working synergis-
tically with Focal Loss to achieve robust performance in
real-world deployments [32], [33].

III. METHODOLOGY
The overall pipeline of the proposed lightweight deep
learning framework for AAV bridge crack recognition is
as follows (as shown in Figure 2): the input image first

VOLUME 14, 2026
97793
```

## PDF Page 005

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

passes through a lightweight backbone network to extract
basic feature maps, followed by adaptive weighting via an
attention module. Finally, the features are passed through
global pooling and a fully connected classifier to output a
binary classification result (crack/non-crack).

A. LIGHTWEIGHT BACKBONE
To meet the real-time requirements of AAV onboard deploy-
ment, this paper evaluates three mainstream lightweight
CNNs as feature extraction backbones: ResNet18 [18],
MobileNetV3-Small [34], and EfficientNet-B0 [35].

In subsequent core ablation experiments, ResNet18 is
selected as the baseline backbone. The primary rationale
is that ResNet18 possesses an extremely high inference
speed (up to 928 FPS for the pure backbone) and its native
architecture does not contain built-in attention mechanisms
(unlike MobileNetV3 and EfficientNet-B0, which include
Squeeze-and-Excitation modules). This characteristic allows
the gains from the external attention module (CBAM)
[27] to be observed independently and clearly, avoiding
functional redundancy. All backbone networks are ini-
tialized with ImageNet pre-trained weights to accelerate
convergence.

B. ATTENTION ENHANCEMENT MODULE (CBAM)
To enhance the model’s ability to capture weak crack features,
a Convolutional Block Attention Module (CBAM) is inserted
after the final feature map output by the backbone network
(e.g., the layer4 output of ResNet18, which has 512 channels
and a 7 × 7 spatial resolution). CBAM consists of two
sequential sub-modules:

1) Channel Attention: Global average pooling and global
max pooling are applied separately along the spatial
dimensions of the feature map. The two resulting
vectors pass through a shared two-layer Multi-Layer
Perceptron (MLP, with dimension changes 512 →
32 →512). The outputs are summed and activated by
a Sigmoid function to obtain a channel weight vector,
which is element-wise multiplied with the original
feature map. This enables the network to adaptively
focus on ‘‘which feature channels are most sensitive to
cracks.’’
2) Spatial Attention: Mean and max aggregations
are performed along the channel dimension. The
concatenated result is reduced to a single channel via a
7 × 7 convolution, followed by Sigmoid acti-
vation
to
generate
a
spatial
weight
map.
This
map is element-wise multiplied with the channel
attention
output,
allowing
the
network
to
pre-
cisely locate ‘‘where cracks exist in the spatial
dimensions.’’

It is worth emphasizing that introducing the CBAM module
only adds 0.03M parameters (a 0.27% increase), and the
FLOPs remain almost unchanged, making its impact on
inference speed negligible.

C. FOCAL LOSS FOR HARD SAMPLE OPTIMIZATION
In practical inspection data, the ratio of crack to non-crack
samples is extremely imbalanced (approximately 1 : 5.7 in
our dataset). Standard Cross-Entropy (CE) loss treats all sam-
ples equally, causing the model to bias toward the majority
class. Therefore, this paper introduces Focal Loss [30]:

FL(pt) = −αt(1 −pt)γ log(pt)

Here, the class balancing factor α = 0.75 is assigned to
the minority class (cracks) to directly compensate for class
imbalance. The focusing parameter γ = 2.0 ensures that the
(1 −pt)γ term significantly down-weights the loss of high-
confidence, easily classified samples. This mechanism forces
the model to automatically focus on hard-to-distinguish,
blurry cracks and difficult samples corrupted by degradation
during training.

D. INSPECTION-SCENE ROBUST TRAINING STRATEGY
In this study, domain shift primarily refers to the covariate
shift in visual appearance between images of reference
concrete surfaces and actual images captured during AAV
inspections. Typical sources of shift include lighting varia-
tions, low contrast, motion blur, defocus, haze-like degrada-
tion, shadows, perspective distortion, and image noise. The
robust enhancement strategy proposed in this paper explicitly
randomizes these factors during the training process, thereby
improving the model’s robustness to actual AAV imaging
conditions.

Unlike generic data augmentation methods, this paper
designs a directed simulation strategy targeting 7 typical
imaging degradations common in AAV bridge inspections,
aiming to narrow the distribution gap between training data
and real-world images:

1) Uneven
Illumination/Contrast
Drop
(Probabil-
ity 0.5): Simulates backlit or shaded shooting.
2) Motion Blur (3-7px, Probability 0.3): Simulates AAV
flight vibrations.
3) Mild Defocus (3-5px, Probability 0.2): Simulates
autofocus shifts.
4) Fog/Dust (Probability 0.2): Simulates dusty or foggy
environments.
5) Random Shadows (Probability 0.25): Simulates pro-
jections from the bridge structure itself.
6) Perspective Distortion (3-8%, Probability 0.2): Simu-
lates non-orthogonal viewing angles.
7) Color Jitter/Low Light (Probability 0.3/0.2): Simu-
lates evening or cloudy lighting conditions.

E. REAL-WORLD WORKFLOW AND
DEPLOYMENT SETTING
It should be noted that the proposed network is designed as
a patch-level crack classification module rather than a stan-
dalone object detection, segmentation, or crack quantification
system. Given a cropped bridge-surface image patch, the
model outputs a binary prediction, i.e., crack or non-crack.
To bridge the gap between patch-level classification and

97794
VOLUME 14, 2026
```

## PDF Page 006

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 3. Practical ground-station-assisted AAV bridge inspection workflow. The AAV continuously acquires high-resolution bridge
images along a pre-planned route. The photos show our actual deployment scenario.

full-scene AAV bridge inspection, this module is embedded
into a ground-station-assisted AAV inspection workflow,
as illustrated in Fig. 3.

During field inspection, the AAV follows a pre-planned
continuous scanning route along the bridge surface or
underside. The AAV does not hover at each suspicious
crack location for immediate human confirmation. Instead,
it continuously acquires high-resolution images with suffi-
cient overlap, thereby improving data acquisition efficiency
and reducing field operation complexity. In the practical
inspection experiment, the AAV maintained an approximate
stand-off distance of 5 m from the inspected bridge surface.
The forward overlap and side overlap were approximately
70% and 50%, respectively. A short exposure time greater
than 1/1000 s was adopted to reduce motion blur caused by
AAV vibration and platform movement. Under this imaging
configuration, the estimated ground sampling distance was
approximately 0.1 ∼0.2 mm/pixel, which is sufficient for
observing fine surface cracks in local image patches.

The image acquisition strategy follows a photogrammetry-
level multi-scale receptive-field design. Wide-angle images
provide global structural context and can support panoramic
stitching or three-dimensional reconstruction, while close-
range or telephoto images provide local high-resolution
details for crack recognition. After image acquisition,
full-resolution AAV images are transmitted to a ground
workstation for near-real-time or near-offline batch pro-
cessing. Therefore, the reported high-speed inference in
this study corresponds to a ground-station deployment
setting rather than fully validated onboard AAV edge
inference.

In the ground-station processing stage, full-resolution
AAV images are automatically divided into fixed-size patches
using a sliding-window tiling strategy. Thus, candidate
regions are generated automatically rather than manually
selected. The proposed lightweight classifier is then applied
to these patches in batch mode. Patches predicted as
crack-positive are retained as candidate crack regions,
while non-crack patches are discarded or assigned a lower
inspection priority.

Finally, each positive patch is mapped back to the original
full-resolution image according to its cropping coordinates.
If panoramic stitching or photogrammetric reconstruction is
available, the same coordinate relationship can also be used to
project candidate crack regions onto the reconstructed bridge
surface model. Although the network itself performs binary
patch classification, this coordinate-mapping step enables
full-image-level crack-candidate localization. Inspectors can
then review the automatically screened candidate regions for
verification and maintenance decision support. Therefore,
the proposed method should be understood as a lightweight
crack-screening and localization-support module within a
practical AAV bridge inspection pipeline, rather than as a
complete crack detection or quantification system.

F. OVERALL TRAINING ALGORITHM
The overall training procedure is summarized in Algorithm 1.

IV. EXPERIMENTS AND RESULTS ANALYSIS
A. EXPERIMENTAL SETUP
Experiments are conducted on the deck category (D) of the
public SDNET2018 dataset [29]. The dataset contains 2,025

VOLUME 14, 2026
97795
```

## PDF Page 007

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

Algorithm 1 Bridge Crack Classification Training
Require: Training images X, labels Y
Ensure: Trained model M

1: Load ResNet18 pretrained on ImageNet as backbone B

2: Attach CBAM module after B.layer4

3: Attach classifier head: GlobalAvgPool →Dropout(0.2)
→FC(512 →2)

4: Define loss: FocalLoss(α = 0.75, γ = 2.0)

5:
Define
optimizer:
AdamW(lr=1e
−
3,
weight_decay=1e −4)

6:
Define scheduler: CosineAnnealing + 3-epoch Linear-
Warmup

7: for epoch = 1to40 do

8:
for each batch (x, y) in train_loader do

9:
˜x ←RobustAugmentation(x)
▷7-type
degradation

10:
f ←B.forward_features(˜x)
▷(B, 512, 7, 7)
11:
f ←CBAM(f )
▷Attention-weighted features
12:
ˆy ←Classifier(GlobalAvgPool(f ))
13:
L ←FocalLoss(ˆy, y)

14:
Backpropagate and update weights
15:
end for
16:
Evaluate on validation set, save best model by F1-
score
17: end for
18: Test on held-out test set

crack images and 11,595 non-crack images (a ratio of 1 : 5.7).
The data is split into 70% training, 15% validation, and
15% testing sets using stratified sampling. Input images are
uniformly resized to 224 × 224 resolution. Training utilizes
the AdamW optimizer [36] (learning rate 1e-3, weight decay
1e-4) with a cosine annealing learning rate scheduler and a
3-epoch warmup [37]. The total number of training epochs is
40, with a batch size of 64. The hardware platform is equipped
with 3 × NVIDIA RTX 4090 (24GB) GPUs.

B. LIGHTWEIGHT BACKBONE COMPARISON
As shown in Figure 4, all three lightweight backbones
achieve over 90% accuracy, indicating that transfer learning
with pre-trained weights is highly effective for bridge
crack classification. EfficientNet-B0 yields the best overall
performance (F1 = 0.7406) but has the slowest inference
speed (211.4 FPS). Considering the strict real-time require-
ments of AAV onboard deployment, ResNet18 provides the
optimal speed-accuracy trade-off, achieving an inference
speed of 719.4 FPS (3.4 times faster than EfficientNet)
and an F1-score of 0.7249. Therefore, it is selected as the
baseline backbone for subsequent ablation studies. Although
MobileNetV3 has extremely few parameters, its shallow
feature dimensions lead to suboptimal performance on
this dataset.

C. CORE ABLATION AND IMBALANCE-HANDLING STUDY
To verify the effectiveness of each component and to
further examine the influence of different imbalance-
handling strategies, we conducted a step-by-step ablation
study based on the ResNet18 baseline, as shown in Table 1.
The evaluated variants include single-component settings,
alternative class-imbalance strategies, and the progressively
combined versions of the proposed framework.

Compared with the baseline cross-entropy model, using
Robust Augmentation (RA) alone increases the Recall from
0.6414 to 0.7467, achieving the highest Recall among all
variants. This indicates that the degradation simulation used
in RA effectively improves the model’s sensitivity to crack
regions under non-ideal inspection conditions. However, this
improvement is accompanied by a clear decrease in Precision,
from 0.8333 to 0.7276, suggesting that RA also introduces
more false positives.

Focal Loss (FL) alone does not improve the overall
F1-score over the baseline, obtaining an F1-score of 0.7138.
This suggests that imbalance-aware loss reweighting by
itself is insufficient when the model has not yet learned
sufficiently robust crack representations. In contrast, when
FL is combined with RA, the F1-score increases to 0.7548,
which is the best F1-score in the ablation study and represents
a 2.99 percentage-point improvement over the baseline.
This result shows that RA and FL are complementary:
RA enhances crack sensitivity, while FL helps suppress
easy or dominant samples and improves the Precision–Recall
trade-off.

We
also
compare
FL
with
two
commonly
used
imbalance-handling alternatives: inverse-frequency weighted
cross-entropy and weighted sampling. Weighted cross-
entropy improves the F1-score to 0.7324, while weighted
sampling further improves it to 0.7446. Both methods
outperform the baseline, confirming the importance of
addressing class imbalance. Nevertheless, they remain
inferior to the RA + FL configuration, demonstrating that the
proposed combination provides a stronger balance between
robustness and class-imbalance mitigation.

Finally, adding the CBAM attention module to RA +
FL further increases Accuracy to 0.9325 and Precision to
0.8347, both of which are the highest values among all
variants. Although the F1-score slightly decreases from
0.7548 to 0.7500 due to a reduction in Recall, the
resulting model provides a more conservative and precise
prediction behavior. In practical bridge inspection scenar-
ios, such high Precision is valuable because it reduces
false alarms and lowers the manual verification burden.
Therefore, while RA + FL achieves the highest F1-score,
the final model with CBAM is selected as a deployment-
oriented trade-off among Precision, interpretability, and
robustness.

The role of each component can be summarized as follows:
1) Robust Augmentation (RA) improves crack sensitiv-
ity and substantially increases Recall by simulating

97796
VOLUME 14, 2026
```

## PDF Page 008

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 4. Comparison of resource consumption, inference efficiency, and classification performance of three backbone
networks (bar chart matrix). ResNet18, MobileNetV3, and EfficientNet-B0 are compared in terms of Parameters, FLOPs,
inference speed (FPS), inference latency (Latency), and five classification metrics including Accuracy, Precision, Recall,
F1-score, and 1 −Test Loss. The bar chart matrix provides a comprehensive evaluation of the backbone networks from
three perspectives: resource consumption, computational efficiency, and predictive performance.

TABLE 1. Ablation study based on ResNet18.

realistic inspection degradations such as illumination
variation and image quality deterioration.
2) Focal Loss (FL) is most effective when combined
with RA. It helps balance the Precision–Recall trade-
off by reducing the dominance of easy majority-
class samples, leading to the best F1-score in the
ablation study.
3) CBAM
Attention
improves
the
reliability
and
compactness of crack-related feature localization.
It achieves the highest Precision and Accuracy, making
the final model more suitable for deployment scenarios
where false alarms should be minimized.

D. ATTENTION MODULE COMPARISON
Table 2 compares the effects of different attention mecha-
nisms. CBAM achieves the best results in both Accuracy

(0.9325) and Precision (0.8347), demonstrating that its dual
channel-spatial attention mechanism can more accurately
locate discriminative crack features. In contrast, Coordinate
Attention (CA) approaches the no-attention baseline in Recall
but lacks sufficient Precision. Considering the importance of
high Precision in actual deployment, CBAM is the superior
choice. See comparisons in Figure 6.

To further evaluate the robustness of the proposed method,
we conducted five-fold cross-validation and performed
paired statistical tests between the baseline ResNet18
model and the CBAM-enhanced ResNet18 model, as shown
in Figure 5.

Across all folds, the CBAM-enhanced ResNet18 consis-
tently outperformed the baseline model. Specifically, the
average F1-score improved from 0.7193 to 0.7359, while the
recall increased more substantially from 0.6479 to 0.6835.

VOLUME 14, 2026
97797
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 008: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 009

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 5. Comparison of baseline ResNet18 and CBAM-enhanced
ResNet18 under five-fold cross-validation. Bars represent mean
performance (F1-score and Recall), dots indicate individual fold results,
and error bars denote standard deviation. Statistical significance
annotations are included.

TABLE 2. Comparison of attention modules.

Paired statistical analysis demonstrated a significant
improvement in recall, as confirmed by a paired t-test
(p = 0.0076) and a large effect size (Cohen’s d = 2.23). The
F1-score also showed a clear improvement trend, supported
by the Wilcoxon signed-rank test (p = 0.0625). Since there
are only five folds, p = 0.0625 is the smallest p possible.

These findings indicate that the CBAM module primarily
enhances the sensitivity to crack-positive samples without
negatively affecting overall classification stability.

E. CROSS-BACKBONE GENERALIZATION
Table 3 proves the universality of our framework. The com-
plete method demonstrates consistent performance improve-
ments across all three lightweight backbones, with F1-score
increases ranging from 2.51% to 5.01% and Recall increases
from 3.95% to 6.91%. Notably, even on architectures
with built-in SE channel attention like MobileNetV3 and
EfficientNet-B0, our method still yields significant improve-
ments. This is attributed to the spatial attention dimension
provided by CBAM, while the SE module only focuses
on which channels are important, CBAM simultaneously
focuses on where it is important spatially, forming an
excellent complement.

F. PARAMETER ANALYSIS
The results (Figure 7) show that the model performance
remains stable within a reasonable parameter range. In par-
ticular, γ = 3.0 and α = 0.75 provide a favorable balance
between recall improvement and precision preservation under
the observed class imbalance ratio. Excessively small γ
weakens hard-sample mining, whereas excessively large γ
may overemphasize difficult or noisy samples and reduce pre-
cision. Similarly, excessively aggressive augmentation may
degrade visual discriminability, while moderate AAV-scene
augmentation improves robustness.

FIGURE 6. Comparison of F1-score and precision between the baseline
and our method on three backbone networks. The annotated values
indicate the percentage improvement (�%) over the baseline. Recall
results are reported separately in the table below.

TABLE 3. Cross-backbone generalization validation.

FIGURE 7. Parameter comparison on Focal loss γ under ResNet18 +
CBAM + RA.

G. COMPUTATIONAL COMPLEXITY ANALYSIS
As shown in Table 4, the proposed ResNet18+CBAM
method requires only 11.21M parameters and 1.82G FLOPs,
which is less than half the parameters of ResNet50 and
one-quarter of ResNet101, while achieving an extremely
high inference speed of 825 FPS (latency of only 1.21ms).
The CBAM module introduces merely 0.03M additional
parameters, providing significant performance enhancements
with almost no impact on inference efficiency.

With a fixed input resolution of 224 × 224, we decompose
each network into a backbone, an external attention module,
and a linear classifier head. The results shown in Figure 8
indicate that the backbone dominates in terms of both
parameter count and MACs. The classifier head contributes
only a parameter share of approximately 10−4 ∼10−3, while
its contribution to MACs is negligible. Compared to their
corresponding attention-free baselines, CBAM introduces
only a limited increase in parameters, and the relative
increase in MACs across all tested backbones remains below
approximately 0.6%. These results demonstrate that the pro-
posed attention-enhanced lightweight framework improves

97798
VOLUME 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 009: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 010

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 8. Comparison of attention overhead across different backbones.
The top figure shows the parameter and MAC increase introduced by the
attention module (boxplot), the bottom heatmap illustrates the relative
parameter and MAC shares of backbone, attention module, and classifier
head.

TABLE 4. Computational complexity comparison.

crack recognition performance while maintaining practical
inference efficiency.

H. TRAINING DYNAMICS ANALYSIS
Observations of the training curves (Figure 9 and 11) indicate
that both the baseline model and the proposed method
converge stably within 40 epochs without signs of overfitting.
Notably, the training-validation accuracy gap of the complete
method (approx. 3%) is smaller than that of the baseline
model (approx. 5%). This suggests that the inspection-scene
robust augmentation strategy not only increases data diversity
but also acts as an implicit regularizer, effectively enhancing
the model’s generalization performance.

After incorporating our method particularly with the
inclusion of RA, the training and validation curves exhibit

FIGURE 9. Training and validation loss/accuracy curves of the baseline
and our method on ResNet18. The star marker denotes the automatically
selected best epoch (final checkpoint). The test accuracy at this epoch is
also annotated.

noticeably larger oscillations. This behavior is expected
and reasonable. RA introduces stronger stochastic perturba-
tions to the input data, effectively increasing the diversity
and difficulty of training samples at each epoch. As a
result, the optimization process is exposed to continu-
ously varying data distributions, which leads to higher
variance in intermediate performance metrics. However,
this increased fluctuation reflects enhanced regularization
rather than instability. By preventing the model from
overfitting to specific patterns and encouraging it to learn
more robust and generalized representations, RA ultimately
contributes to improved generalization performance on
the test set.

I. GRAD-CAM INTERPRETABILITY ANALYSIS
To further investigate the working mechanism of the
attention module, Grad-CAM visualizations (Figure 10)
were extracted from the final feature map of the network.
Compared with the baseline model, the network optimized
with CBAM demonstrates substantially improved attention
distribution in several aspects:

1) Directional Tracking Capability: The baseline model
tends to concentrate attention on isolated local
points, whereas the proposed method expands atten-
tion along the crack trajectory, effectively cover-
ing the entire crack path and preserving structural
continuity.
2) Multi-Target Sensitivity: While the baseline model
typically responds to only a single local region, the
proposed method produces strong activations across
multiple potential crack regions, thereby enhancing the
detection of weak and subtle cracks.
3) Precise Localization and Background Suppression:
The attention maps generated by the proposed method
exhibit clearer and more compact boundaries, effec-
tively suppressing irrelevant background activations
and improving spatial focus.

These qualitative observations provide a clear explana-
tion for the substantial improvement in Precision (from
0.8007 to 0.8347) observed in the quantitative evaluation.
More accurate attention localization directly reduces false

VOLUME 14, 2026
97799
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 011

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

FIGURE 10. Grad-CAM visualizations comparing the baseline model and the proposed AttX-Net. The attention maps demonstrate precise tracking along
the crack trajectory and effective background suppression.

FIGURE 11. Validation F1-score and precision across epochs for different
ablation stages. The star marker indicates the automatically selected best
epoch used for final evaluation. The inset summarizes the test results at
that epoch.

positive predictions, thereby enhancing overall detection
reliability.

J. LIMITATIONS
Although
Grad-CAM
visualizations
suggest
improved
attention localization and background suppression, our
interpretability analysis remains primarily qualitative. The
absence
of
pixel-level
annotations
prevents
us
from
conducting quantitative faithfulness or localization-based
interpretability evaluations.

Although stratified tile-level splitting is commonly used
for benchmarking evaluation on SDNET2018, it may not
completely eliminate potential spatial correlations between
visually similar regions. For future AAV-based datasets that
include explicit bridge location metadata, structure-level or
inspection-region-level splitting should be adopted to more

rigorously evaluate generalization across physically distinct
locations.

V. CONCLUSION
To address key practical challenges in AAV-based bridge
inspection, this paper presents a lightweight attention-
augmented convolutional neural network framework (AttX-
Net). By integrating a lightweight backbone, CBAM dual
attention, Focal Loss, and a robust training strategy guided
by real-world degradation priors, the proposed framework
achieves a favorable trade-off between accuracy and com-
putational cost. Experimental results show that, with only
11.21M parameters and an inference speed of 825 FPS,
the method improves crack-recognition F1-score by 2.51%
and recall by 3.95% over the baseline, satisfying real-time
processing requirements in a ground-station assisted AAV
inspection workflow. Grad-CAM visualizations further con-
firm that the model can track crack trajectories more precisely
and suppress irrelevant background responses.

Future work will proceed in three directions: (1) extend-
ing the lightweight framework to pixel-level crack seg-
mentation, (2) introducing multi-task learning to jointly
model crack-type classification and severity assessment, and
(3) validating long-term closed-loop performance through
deployment on physical AAV platforms.

ACKNOWLEDGMENT
The authors would like to sincerely thank Haiyun Li for
his valuable assistance and support in the preparation of

97800
VOLUME 14, 2026
```

## PDF Page 012

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

this manuscript. The language was polished using GPT-5.2,
GPT-5.4, and Gemini-3.1-pro [38], [39], [40]. In addition,
Nano-Banana-Pro was used for image enhancement [41].

CODE AND DATA AVAILABILITY
The implementation details, training configuration, data-
splitting scripts, and Grad-CAM visualization code will be
released at https://github.com/skylynf/AttXNet upon publica-
tion. The SDNET2018 dataset used in this study is publicly
available. Additional real AAV inspection images used
for workflow verification are not publicly released due to
engineering-site restrictions, but representative examples and
processing procedures are provided in the revised manuscript.

REFERENCES

[1] C.-Z. Dong and F. N. Catbas, ‘‘A review of computer vision–based

structural health monitoring at local and global levels,’’ Structural Health
Monitor., vol. 20, no. 2, pp. 692–743, Mar. 2021.
[2] K. Luo, X. Kong, J. Zhang, J. Hu, J. Li, and H. Tang, ‘‘Computer vision-

based bridge inspection and monitoring: A review,’’ Sensors, vol. 23,
no. 18, p. 7863, Sep. 2023.
[3] N. Metni and T. Hamel, ‘‘A UAV for bridge inspection: Visual servoing

control law with orientation limits,’’ Autom. Construction, vol. 17, no. 1,
pp. 3–10, Nov. 2007.
[4] A. Ellenberg, L. Branco, A. Krick, I. Bartoli, and A. Kontsos, ‘‘Use

of unmanned aerial vehicle for quantitative infrastructure evaluation,’’
J. Infrastructure Syst., vol. 21, no. 3, Sep. 2015, Art. no. 04014054.
[5] Y. Ham, K. K. Han, J. J. Lin, and M. Golparvar-Fard, ‘‘Visual monitoring of

civil infrastructure systems via camera-equipped unmanned aerial vehicles
(UAVs): A review of related works,’’ Visualizat. Eng., vol. 4, no. 1, p. 1,
Dec. 2016.
[6] S. Feroz and S. Abu Dabous, ‘‘UAV-based remote sensing applications

for bridge condition assessment,’’ Remote Sens., vol. 13, no. 9, p. 1809,
May 2021.
[7] C. Zhang, Y. Zou, F. Wang, E. del Rey Castillo, J. Dimyadi, and L.

Chen, ‘‘Towards fully automated unmanned aerial vehicle-enabled bridge
inspection: Where are we at?’’ Construction Building Mater., vol. 347,
Sep. 2022, Art. no. 128543.
[8] C. V. Dung and L. D. Anh, ‘‘Autonomous concrete crack detection using

deep fully convolutional neural network,’’ Autom. Construction, vol. 99,
pp. 52–58, Mar. 2019.
[9] M.
M.
M.
Islam
and
J.-M.
Kim,
‘‘Vision-based
autonomous
crack detection of concrete structures using a fully convolutional
encoder–decoder
network,’’
Sensors,
vol.
19,
no.
19,
p. 4251,
Sep. 2019.
[10] S. Dorafshan, R. J. Thomas, and M. Maguire, ‘‘SDNET2018: An

annotated image dataset for non-contact concrete crack detection using
deep convolutional neural networks,’’ Data Brief, vol. 21, pp. 1664–1668,
Dec. 2018.
[11] R. Li, J. Yu, F. Li, R. Yang, Y. Wang, and Z. Peng, ‘‘Automatic bridge crack

detection using unmanned aerial vehicle and faster R-CNN,’’ Construction
Building Mater., vol. 362, Jan. 2023, Art. no. 129659.
[12] L. Zhou, Y. Jiang, H. Jia, L. Zhang, F. Xu, Y. Tian, Z. Ma, X. Liu,

S. Guo, Y. Wu, Z. Zhao, and H. Zheng, ‘‘UAV vision-based crack
quantification and visualization of bridges: System design and engineering
application,’’ Structural Health Monitor., vol. 24, no. 2, pp. 1083–1100,
Mar. 2025.
[13] T. Jiang, L. Liu, C. Hu, L. Li, and J. Zheng, ‘‘An advanced method for

surface damage detection of concrete structures in low-light environments
based on image enhancement and object detection networks,’’ Adv. Bridge
Eng., vol. 5, no. 1, p. 33, Dec. 2024.
[14] Z. Yao, J. Xu, S. Hou, and M. C. Chuah, ‘‘CrackNex: A few-shot

low-light crack segmentation model based on retinex theory for UAV
inspections,’’ in Proc. IEEE Int. Conf. Robot. Autom. (ICRA), May 2024,
pp. 11155–11162.
[15] C. Lee, D. Kim, and D. Kim, ‘‘Optimizing deep learning-based

crack detection using no-reference image quality assessment in a
mobile tunnel scanning system,’’ Sensors, vol. 25, no. 17, p. 5437,
Sep. 2025.

[16] Y. Liu, J. K. W. Yeoh, and D. K. H. Chua, ‘‘Deep learning–based

enhancement of motion blurred UAV concrete crack images,’’ J. Comput.
Civil Eng., vol. 34, no. 5, Sep. 2020, Art. no. 04020028.
[17] H.-Y. Hsieh, K.-Y. Liu, and S. Kang, ‘‘Development of an automated

surface crack detection and BIM-integrated management system for
concrete bridges,’’ J. Civil Eng. Manage., vol. 31, no. 7, pp. 710–728,
Sep. 2025.
[18] K. He, X. Zhang, S. Ren, and J. Sun, ‘‘Deep residual learning for image

recognition,’’ in Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR),
Jun. 2016, pp. 770–778.
[19] R. Yin, J. Peng, Y. Cai, C. Wu, B. Champagne, and N. Al-Dhahir, ‘‘Radar-

assisted predictive beamforming for UAV-aided networks: A deep-learning
solution,’’ IEEE Trans. Veh. Technol., vol. 74, no. 10, pp. 16079–16093,
Oct. 2025.
[20] R. Yin, J. Peng, Y. Cai, C. Wu, B. Champagne, and N. Al-Dhahir,

‘‘Intelligent 3D trajectory and resource control for multi-UAV 6G
networks via GNN and deep unfolding,’’ IEEE Trans. Commun., p. 1,
2026, doi: 10.1109/TCOMM.2026.3655771.
[21] G. Liu, J. Liu, H. Fan, S. He, W. Bo, C. Yang, and J. Miao, ‘‘Insights into

evolution of rockfalls on a high-steep slope using UAV photogrammetry
and cone complementary-based 3D-DDA,’’ Can. Geotechnical J., vol. 63,
pp. 1–25, Jan. 2026.
[22] R. Pan and Y. Zhang, ‘‘CrackLite-net: A sustainable transportation-

oriented real-time lightweight network for adaptive road crack detection,’’
Sustainability, vol. 17, no. 24, p. 10973, Dec. 2025.
[23] R. Wang, R. Chen, H. Yan, and X. Guo, ‘‘Lightweight concrete crack

recognition model based on improved MobileNetV3,’’ Sci. Rep., vol. 15,
no. 1, p. 15704, May 2025.
[24] C. Zhou, M. Dai, F. Wang, Y. Dong, X. Chen, and C. He, ‘‘An innovative

UAV and deep learning-based framework for automatic bridge crack
detection and measurement,’’ J. Supercomput., vol. 81, no. 15, p. 1410,
Oct. 2025.
[25] X. Xiang, H. Hu, Y. Ding, Y. Zheng, and S. Wu, ‘‘GC-YOLOv5s: A

lightweight detector for UAV road crack detection,’’ Appl. Sci., vol. 13,
no. 19, p. 11030, Oct. 2023.
[26] A. Wahid, H. U. Khan, A. Naz, and F. K. Alarfaj, ‘‘Hybrid lightweight

vision transformers with attention mechanism for feature extraction and
classification of product designs,’’ PLoS ONE, vol. 21, no. 3, Mar. 2026,
Art. no. e0343510.
[27] S. Woo, J. Park, J.-Y. Lee, and I. S. Kweon, ‘‘CBAM: Convolutional

block attention module,’’ in Proc. Eur. Conf. Comput. Vis. (ECCV), 2018,
pp. 3–19.
[28] H. S. Ji, Z. Zeng, and X. Dong, ‘‘Lightweight concrete crack detection

for urban intelligent management and maintenance,’’ Proc. Inst. Civil
Engineers-Transport, vol. 179, no. 4, pp. 294–309, 2025.
[29] S. Dorafshan, R. J. Thomas, and M. Maguire, ‘‘SDNET2018: An

annotated image dataset for non-contact concrete crack detection using
deep convolutional neural networks,’’ Data Brief, vol. 21, pp. 1664–1668,
2018, doi: doi: 10.1016/j.dib.2018.11.015.
[30] T.-Y. Lin, P. Goyal, R. Girshick, K. He, and P. Dollár, ‘‘Focal loss for dense

object detection,’’ in Proc. IEEE Int. Conf. Comput. Vis. (ICCV), Oct. 2017,
pp. 2999–3007.
[31] G. Liu, J. Kang, T. Ye, S. Wang, W. Bo, D. Duoji, and Y. Tian,

‘‘Three-dimensional (3D) laser scanning–based identification of rock
mass discontinuities for rockfall modeling using 3D discontinuous
deformation analysis,’’ Int. J. Rock Mech. Mining Sci., vol. 202, Jun. 2026,
Art. no. 106484.
[32] Y. Ma, Q. Li, L. Chu, Y. Zhou, and C. Xu, ‘‘Real-time detection and spatial

localization of insulators for UAV inspection based on binocular stereo
vision,’’ Remote Sens., vol. 13, no. 2, p. 230, Jan. 2021.
[33] C. Seibold, A. Hilsmann, and P. Eisert, ‘‘Model-based motion blur

estimation for the improvement of motion tracking,’’ Comput. Vis. Image
Understand., vol. 160, pp. 45–56, Jul. 2017.
[34] A. Howard, M. Sandler, B. Chen, W. Wang, L.-C. Chen, M. Tan, G. Chu,

V. Vasudevan, Y. Zhu, R. Pang, H. Adam, and Q. Le, ‘‘Searching for
MobileNetV3,’’ in Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV),
Oct. 2019, pp. 1314–1324.
[35] M. Tan and Q. V. Le, ‘‘EfficientNet: Rethinking model scaling for

convolutional neural networks,’’ in Proc. Int. Conf. Mach. Learn., 2019,
pp. 6105–6114.
[36] I. Loshchilov and F. Hutter, ‘‘Decoupled weight decay regularization,’’

2017, arXiv:1711.05101.

VOLUME 14, 2026
97801
```

## PDF Page 013

```text
W. Li et al.: Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

[37] I. Loshchilov and F. Hutter, ‘‘SGDR: Stochastic gradient descent with

warm restarts,’’ 2016, arXiv:1608.03983.
[38] GPT-5.2, OpenAI, San Francisco, CA, USA, 2026.
[39] GPT-5.4, OpenAI large language model, San Francisco, CA, USA, 2026.
[40] Gemini 3.1 Pro, Google DeepMind, Google Gemini Large Language

Model, London, U.K., 2026.
[41] Nano-Banana-Pro, Nano Banana, AI Image Enhancement Model, London,

U.K., 2026.

WEI LI received the B.S. degree from China University of Geosciences.
He is currently a Senior Engineer with Greater Bay Area Super Bridge Main-
tenance Technology Center, Guangdong Provincial Highway Construction
Company Ltd.

HAISHENG LI received the Ph.D. degree from South China University of
Technology. He is currently an Associate Professor. His research interests
include automation and intelligent systems.

WEIJIE LI received the M.S. degree from Tsinghua University. He is
currently an Engineer with Greater Bay Area Super Bridge Mainte-
nance Technology Center, Guangdong Provincial Highway Construction
Company Ltd.

JIANDONG WANG received the M.S. degree from Ningxia University. He is
currently an Engineer with Guangdong AIHISUN Technology Company
Ltd. His research interests include highway and bridge engineering.

KAICHEN MA received the M.S. degree from Dalian University of
Technology. He is currently an Engineer with Greater Bay Area Super
Bridge Maintenance Technology Center, Guangdong Provincial Highway
Construction Company Ltd.

LUMING YANG is currently an Independent Research Scientist with
Guangdong AIHISUN Technology Company Ltd., China. He has been
actively involved in research and development in the field of autonomous
aerial systems (AAS) and their engineering applications. His work focuses on
drone-based technologies for structural inspection, with particular emphasis
on building and bridge inspection systems. He has contributed to research
efforts aimed at improving the efficiency, safety, and intelligence of
infrastructure monitoring through advanced aerial sensing and data analysis
techniques.

97802
VOLUME 14, 2026
```
