---
paper_id: "LIT-098"
original_filename: "2026 A focused review of recent advances in deep learning and computer vision for concrete crack detection and measurement.pdf"
original_relative_path: "papers/2026 A focused review of recent advances in deep learning and computer vision for concrete crack detection and measurement.pdf"
original_pdf_sha256: "747e8dbbce63c9a6dcb22fb8bee9907704702b5106764f8a321f5d77447844cd"
title: "A focused review of recent advances in deep learning and computer vision for concrete crack detection and measurement"
authors: "Mohammad, Amir and Nasrabadi, Zamanzade and Mirjalili, Alireza"
year: 2026
journal_or_conference: "Discover Civil Engineering"
doi: "10.1007/s44290-026-00618-4"
pdf_page_count: 16
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_PUBLISHER_OR_PROCEEDINGS_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Discover Civil Engineering
Mohammad et al. Discover Civil Engineering           (2026) 3:230 
https://doi.org/10.1007/s44290-026-00618-4

REVIEW
Open Access

A focused review of recent advances in deep 
learning and computer vision for concrete crack 
detection and measurement

Amir Mohammad1, Zamanzade Nasrabadi1 and Alireza Mirjalili2*

*Correspondence:
Alireza Mirjalili
alireza.mirjalili@iau.ac.ir
1Department of Civil Engineerinf, 
Ya.C, Islamic Azad University, Yazd, 
Iran
2Department of Civil Engineering, 
Ya.C, Islamic Azad University, Yazd, 
Iran

Abstract
Concrete cracking is one of the most prevalent indicators of structural deterioration, 
posing significant risks to the safety, serviceability, and longevity of civil infrastructure. 
Traditional manual visual inspections are labor-intensive, subjective, and prone to 
human error, making them inadequate for large-scale structural health monitoring 
(SHM). In recent years, computer vision and deep learning (DL) have emerged as 
transformative, automated alternatives. This paper presents a focused review of 
recent advancements in vision-based concrete crack detection and measurement, 
synthesizing findings from 27 representative and influential studies selected through 
an expert-driven, non-exhaustive screening process rather than a fully systematic 
protocol. The review traces the technological evolution from traditional image 
processing to advanced deep learning architectures, categorizing methodologies 
into image classification, real-time object detection, and pixel-level semantic 
segmentation. Furthermore, it highlights novel approaches for translating pixel-based 
detections into practical physical measurements (millimeters) using laser calibration 
and RGB-D cameras. The study also addresses critical challenges, such as domain 
gaps, data imbalance, and environmental noise, while outlining future research 
directions, including lightweight edge-computing models and multi-modal sensor 
fusion.
Keywords  Convolutional neural networks, Crack segmentation, Crack measurement, 
Structural health monitoring, Transfer learning

1  Introduction
Civil infrastructure, including bridges, tunnels, dams, and high-rise buildings, is pre-
dominantly constructed using concrete due to its durability and cost-effectiveness. How-
ever, over time, these structures are subjected to environmental stressors, cyclic loading, 
and material aging, leading to the initiation and propagation of cracks [1, 2]. These 
cracks can originate from a range of underlying mechanisms, including plastic shrinkage 
during early-age curing [3, 4], restrained drying shrinkage and other early-age effects [5], 
and the natural progression of micro-cracks into macro-scale defects under sustained 

© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the 
source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article 
are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the 
article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to 
obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 002

```text
Page 2 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

loading [6]. As shown in Fig. 1, these cracks can be broadly classified into structural and 
non-structural categories based on their underlying causes and mechanisms.

Historically, crack detection has relied on manual visual inspections conducted 
by trained engineers. While straightforward, this method is highly subjective, time-
consuming, and heavily dependent on the inspector’s experience and the accessibility 
of the structure [7]. To overcome these limitations, the civil engineering community 
has increasingly turned to automated, non-destructive evaluation (NDE) techniques. 
Among these, vision-based methods coupled with artificial intelligence (AI) have shown 
the most promise due to their scalability, speed, and non-contact nature [8].

This paper provides a focused review of image-based crack detection techniques, with 
particular emphasis on the transition from traditional image processing and machine 
learning to deep learning models. By analyzing 27 pivotal studies, this review catego-
rizes existing methodologies, evaluates their performance, and identifies the gaps that 
future research must address to achieve fully autonomous structural health monitoring. 
It is also worth situating this review’s scope relative to a related but distinct literature: 
beyond vision-based crack detection, a growing body of work applies hybrid artificial 
neural network (ANN) models — optimized with genetic algorithms, particle swarm 
optimization, or gradient-based training — to predict concrete’s mechanical and dura-
bility properties directly from mix-design parameters, including compressive strength 
[9–11], impact resistance [12], and crack-healing percentage in self-healing concrete 
[13]. These studies address a complementary problem: anticipating a structure’s material 
performance and susceptibility to cracking, rather than detecting and measuring cracks 
once they occur. The present review is deliberately scoped to the latter, while noting 
that future work could integrate such property-prediction models with the vision-based 
monitoring systems discussed here to build end-to-end pipelines spanning design, pre-
diction, and in-service inspection.

 

Fig. 1  Classification framework of concrete cracks based on underlying causes and structural mechanisms (origi-
nal figure by the authors)

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 003

```text
Page 3 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

2  Methodology of the review

2.1  Search strategy
To ensure a structured and transparent evaluation, this review follows a methodology 
inspired by established review frameworks [8]. The literature search was conducted 
across major academic databases, including IEEE Xplore, Scopus, ScienceDirect, and 
MDPI, using keywords such as ‘concrete crack detection,’ ‘deep learning,’ ‘convolutional 
neural networks,’ ‘semantic segmentation,’ and ‘crack measurement’. The search was lim-
ited to peer-reviewed journal articles and conference proceedings published between 
2016 and 2026, with a primary emphasis on studies from 2020 onward to capture the 
most recent advances in the field. Candidate records identified through this search 
were screened by title, abstract, and full text against the inclusion and exclusion criteria 
below, and the 23 studies retained after this screening form the core basis of the review. 
During the revision process, four additional studies meeting the same inclusion crite-
ria were incorporated: one addressing hybrid pixel-level crack segmentation [14], and 
three employing Transformer-based architectures [15–17] that were added specifically 
to broaden the architectural coverage discussed in Sect. 6. This brings the total number 
of core reviewed studies to 27. This selection process was expert-driven and narrative in 
nature rather than a fully systematic review conducted under a formal protocol such as 
PRISMA; consequently, the resulting 27 studies are presented as a representative, non-
exhaustive sample of the field rather than an exhaustive census of the literature.

2.2  Inclusion and exclusion criteria
The inclusion criteria for the 27 selected papers were: (1) Publication between 2016 
and 2026, with a strong emphasis on recent advancements (2020–2026); (2) Focus on 
concrete or reinforced concrete structures; (3) Utilization of computer vision, machine 
learning, or deep learning techniques; (4) Provision of quantitative performance met-
rics (e.g., Accuracy, Precision, Recall, F1-Score, mAP). Studies were excluded if they: (a) 
addressed only non-concrete materials such as asphalt or masonry without comparison 
to concrete; (b) lacked quantitative evaluation of model performance; or (c) focused 
solely on subsurface defects detected by non-visual sensors (e.g., ground-penetrating 
radar, ultrasonic testing) without integration of image-based methods.

2.3  Classification framework
The selected studies were categorized into three primary methodological groups based 
on the level of spatial detail they provide: (1) image-level classification, which determines 
the presence or absence of a crack in an image patch; (2) object-level detection, which 
localizes cracks using bounding boxes and is suitable for real-time applications; and (3) 
pixel-level semantic segmentation, which assigns a crack or background label to each 
pixel and enables precise morphological analysis. In addition, studies addressing physi-
cal crack measurement and structural damage assessment using crack pattern features 
were reviewed as a specialized application category. Throughout this review, the follow-
ing standard performance metrics are reported as used in the source studies: Accuracy 
(proportion of correct predictions), Precision (proportion of predicted cracks that are 
true cracks), Recall (proportion of true cracks correctly identified), F1-score (harmonic 
mean of Precision and Recall), Intersection over Union (IoU, spatial overlap between 
predicted and ground-truth crack regions), mean Average Precision (mAP, precision 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 004

```text
Page 4 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

averaged across recall levels and/or object classes), Mean Absolute Error (MAE, average 
absolute difference between predicted and measured physical crack dimensions), and 
Frames Per Second (FPS, inference throughput).

3  Evolution: from traditional image processing to deep learning
Early automated crack detection relied heavily on traditional image processing (IPT) 
techniques. These methods typically involved a pipeline of image acquisition, prepro-
cessing, and feature extraction using operators like Canny edge detection, Sobel filters, 
or Otsu’s thresholding [18, 19]. Figure 2 illustrates the macroscopic crack patterns that 
typically arise in reinforced concrete elements under different loading conditions, which 
these detection techniques aim to identify.

While computationally lightweight, IPT methods are highly sensitive to environmental 
variations. Factors such as shadows, water stains, rough concrete textures, and uneven 
lighting often lead to high rates of false positives [7]. To improve robustness, early 
machine learning (ML) approaches were introduced, combining hand-crafted features 
with classifiers like Support Vector Machines (SVM) or Random Forests [20]. However, 
these methods still struggled to generalize across diverse, real-world conditions because 
they relied on manually engineered features.

The advent of Deep Learning (DL), particularly Convolutional Neural Networks 
(CNNs), marked a paradigm shift. DL models automatically learn discriminative fea-
tures directly from raw image data, eliminating the need for manual feature extraction 
and significantly improving generalization and accuracy [21]. A systematic bibliometric 
review by Munawar et al. [8] of 30 studies published between 2010 and 2020 quanti-
fied this transition: 67% of studies employed machine learning methods while only 33% 

 

Fig. 2  Typical crack patterns in reinforced concrete members subjected to different loading mechanisms (original 
figure by the authors)

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 005

```text
Page 5 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

relied on image processing alone, with CNN identified as the single most dominant 
model across all reviewed work. This review further noted that the majority of studies 
(16 out of 30) focused solely on crack detection, with only 10 addressing crack measure-
ment and just 4 incorporating crack classification, revealing a persistent gap in compre-
hensive, end-to-end solutions.

4  Deep learning architectures for crack detection

4.1  Image classification and transfer learning
Image classification determines the presence or absence of a crack within a given image 
patch. Training deep networks from scratch requires massive, annotated datasets and 
high computational power. To mitigate this, Transfer Learning (TL) has become the 
standard approach. TL involves fine-tuning pre-trained models (e.g., VGG, ResNet, 
Inception) that have already learned robust features from large datasets like ImageNet.

Ranjbar et al. [22] demonstrated that lightweight pre-trained models like SqueezeNet 
offer an optimal balance between high accuracy (F-score up to 0.99) and fast process-
ing speeds. Similarly, Rajadurai and Kang [23] utilized a fine-tuned AlexNet model, 
achieving a 99.9% accuracy. Ali et al. [21] found that model performance is heavily influ-
enced by data heterogeneity rather than sheer dataset size. A customized, lightweight 
CNN achieved superior localization and classification on smaller, diverse datasets while 
requiring 40 times less computational time than VGG-16.

One of the foundational works in deep learning-based concrete crack detection was 
established by Cha et al. [24], who designed a custom CNN trained on 40,000 images of 
256 × 256 pixel resolution, achieving training and validation accuracies of 98.22% and 
97.95%, respectively. Critically, the model was evaluated on 55 large-scale test images 
taken from a structurally different building under uncontrolled conditions — including 
shadows, strong lighting spots, and very thin cracks — yielding a consistent 97% accu-
racy. A comparative study demonstrated clear superiority over traditional Canny and 
Sobel edge detectors, which failed to extract meaningful crack information under the 
same challenging conditions. This work also established that a minimum of 10,000 anno-
tated images is required to train a robust CNN classifier for concrete crack detection.

Building upon such foundations, Le et al. [25] developed a 10-layer CNN trained on 
the widely used METU dataset comprising 40,000 images of concrete surfaces captured 
under varying illumination and surface finish conditions. The model achieved 99.7% 
accuracy and 99.5% precision on the training set, and 97.7% accuracy with 96.5% pre-
cision on the test set, confirming its generalization capability. Failure analysis revealed 
three primary sources of misclassification: cracks located at image corners, images with 
low resolution, and images containing very fine hairline cracks — in all cases attributed 
to insufficient contrast between crack and background.

A systematic comparative evaluation of four pre-trained architectures — VGG19, 
ResNet50, InceptionV3, and EfficientNetV2 — fine-tuned for binary crack classification 
on the same METU dataset was conducted by Shomal Zadeh et al. [26]. EfficientNetV2 
emerged as the top performer with 99.6% accuracy, 99.3% precision, and a perfect recall 
of 1.0, demonstrating exceptional capacity to capture all true crack instances while mini-
mizing false positives. ResNet50 followed closely with 99.4% accuracy and an F1-score 
of 99.2, while VGG19 recorded the weakest performance at 92.2% accuracy. Statistical 
analysis of variance (ANOVA) confirmed that the differences in performance between 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 006

```text
Page 6 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

all four models were statistically significant (p < 0.05), underscoring the importance of 
architecture selection in practical deployment. Notably, EfficientNetV2’s superior per-
formance was achieved with only 25.7 million parameters — considerably fewer than 
VGG19’s 143 million — highlighting the advantage of modern efficient architectures.

More recently, Alkannad et al. [27] introduced CrackVision, an advanced trans-
fer learning framework employing ResNet50, Xception, and InceptionV3 evaluated on 
both the METU and SDNET2018 datasets. ResNet50 achieved a 99.95% accuracy on 
METU and consistently exceeded 97% accuracy across all structural categories in the 
SDNET2018 multi-class classification scenario, which encompasses bridge decks, walls, 
and pavements. A key contribution of this work was the systematic handling of class 
imbalance using random oversampling and undersampling strategies. Five-fold cross-
validation confirmed ResNet50’s robustness, yielding a mean accuracy of 99.88% (± 
0.04%) on METU. Furthermore, ResNet50 demonstrated superior computational effi-
ciency, achieving convergence in 3.5 h compared to 4.2 h for InceptionV3, and an infer-
ence time of 9.6 ms per image — making it a strong candidate for real-time structural 
inspection pipelines. Failure cases identified in CrackVision include textured surfaces 
causing false positives, fine cracks below detection resolution, and misclassification 
under extreme or angled lighting — challenges that remain open for future investigation 
[27].

4.2  Real-time object detection
For practical field applications, especially those involving Unmanned Aerial Vehicles 
(UAVs), real-time object detection is required. Single-stage detectors, particularly the 
You Only Look Once (YOLO) series, have become the standard due to their speed-accu-
racy balance.

Yao et al. [29] proposed a lightweight, improved YOLOv4 model. By replacing stan-
dard convolutions with separable convolutions, they significantly reduced the model’s 
parameter count, enabling real-time detection on embedded edge devices. Dong et al. 
[28] introduced YOLOv8-CD, integrating a Large Separable Kernel Attention (LSKA) 
module and Ghost module. This architecture reduced computational complexity by 3.6% 
while increasing mAP by up to 15.2%, achieving 88 FPS. The network architecture of this 
improved YOLOv8-CD algorithm is shown in Fig. 3.

4.3  Semantic segmentation
For applications requiring precise crack morphology, semantic segmentation, which 
classifies every individual pixel as either ‘crack’ or ‘background’, is the preferred meth-
odology. The U-Net architecture dominates this space. Mousavi and Bakhshi [30, 31] 
integrated powerful pre-trained encoders (ResNet-101 and EfficientNet-B3) into the 
U-Net framework, achieving an F1-score of over 0.91. Yu et al. [32] compared Mask 
R-CNN and U-Net, finding that U-Net provided superior pixel-level accuracy and was 
substantially faster (44 FPS vs. 1.4 FPS), while Mask R-CNN excelled at detecting very 
thin cracks, as visually demonstrated in Fig. 4. Addressing the limitations of purely deep-
learning-based segmentation under complex backgrounds, Kang et al. [14] proposed 
a hybrid pixel-level approach that combines a Faster R-CNN detector with a modified 
tubularity flow field (TuFF) image-processing method, achieving 95% average precision 
for crack localization, 83% intersection over union (IoU) for pixel-level segmentation, 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 007

```text
Page 7 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

 

Fig. 3  Schematic architecture of the improved YOLOv8-CD framework for concrete crack detection. (redrawn by 
the authors based on the architecture reported in [28])

and 93% length/thickness measurement accuracy across cluttered scenes containing 
windows, corrosion, and other visual noise.

Table 1 presents a synthesized comparative overview of crack detection methodolo-
gies, compiled from the broader non-destructive evaluation (NDE) and structural health 
monitoring literature [7, 8, 33]. While this review focuses specifically on vision-based 
deep learning approaches, non-visual techniques (e.g., ultrasonic testing, acoustic emis-
sion, thermography, ground-penetrating radar) are included here for comparative con-
text to position vision-based methods within the wider landscape of crack detection 
technologies. The accuracy ranges listed should not be read as a like-for-like ranking 
across rows: each method category was evaluated in its source studies on different data-
sets, crack types, and output tasks (e.g., image-level classification versus pixel-level seg-
mentation), so the table is intended to convey the broad qualitative positioning of each 
approach — typical strengths, limitations, and suitable applications — rather than to 
support a numerical claim that one category strictly outperforms another.

4.4  Datasets, annotation, and data-splitting practices
The reviewed studies rely on a relatively small pool of recurring public benchmarks — 
most prominently METU (40,000 images, 227 × 227 to 256 × 256 pixel resolution) and 
SDNET2018 (56,000 + images spanning bridge decks, walls, and pavements) — alongside 
custom datasets collected by individual research groups, such as the 40,000-image data-
set used by Cha et al. [24]. Annotation is predominantly performed at the image-patch 
level for classification tasks and via pixel-level or bounding-box masks for segmentation 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 008

```text
Page 8 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

 

Fig. 4  Illustrative comparison of crack segmentation outputs using Mask R-CNN and U-Net (original figure by the 
authors)

and detection tasks, respectively; however, few of the reviewed studies report inter-
annotator agreement or the specific annotation protocol used to establish ground truth 
for crack boundaries, which are often visually ambiguous at sub-pixel scale. Class imbal-
ance is common and, as discussed above, was explicitly quantified in only one reviewed 
study [27] (2,025 cracked vs. 11,595 uncracked images). A further methodological con-
cern, not always addressed explicitly in the primary studies, is the risk of data leakage 
when large images are cropped into overlapping patches prior to train/test splitting: if 
patches from the same source image appear in both sets, reported accuracy can be opti-
mistically biased. Readers should treat headline accuracy figures with this caveat in mind 
where the primary studies do not confirm image-level (rather than patch-level) splitting.

5  Advanced applications: crack measurement and structural assessment

5.1  Physical crack measurement
A critical limitation of most DL models is that they output crack dimensions in pixels. 
Nyathi et al. [33] proposed a novel three-stage approach combining CNN classification, 
U-Net segmentation, and laser calibration, achieving a mean absolute error (MAE) of 
only 0.16 mm; the calibration step projects a known laser-line reference of fixed physi-
cal spacing onto the imaged surface, allowing the pixel-to-millimeter conversion ratio 
to be computed directly from the known distance between laser points, which also cor-
rects for perspective distortion introduced by the camera-to-surface viewing angle. The 
overall workflow of this three-stage methodology is summarized in Fig. 5. Giulietti et 
al. [34] developed a Red-Green-Blue-Depth (RGB-D) camera system using DeepLabV3 
+ and Steger’s sub-pixel ridge detection, achieving a repeatability standard deviation of 
0.01 mm; this approach first segments the crack region at pixel resolution, then applies 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 009

```text
Page 9 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

Table 1  Comparison of different crack detection methods in concrete structures
Method
Technique
Advantages
Limitations
Best Application
Manual Visual 
Inspection

Small-scale 
structures
Image Processing Edge detection 

Human 
observation

Low cost, no equip-
ment needed

Time-consuming, 
subjective

Automated, objective
Sensitive to lighting, noise
Surface crack 
detection
Image Processing Thresholding & 

(Canny, Sobel)

Controlled 
environments
Traditional ML
SVM, Random 
Forest

Simple implementation
Limited to high-contrast 
images

binarization

Medium-scale 
projects
Deep Learning
CNN (VGG, 
ResNet)

Good generalization
Requires feature 
engineering

Large-scale auto-
mated inspection
Deep Learning
YOLO (v5, v7, v8)
Real-time detection, 
high speed

High accuracy, auto-
matic feature extraction

Requires large datasets, 
high computational cost

Real-time 
monitoring
Deep Learning
U-Net, Fully 
Convolutional 
Network (FCN)

Complex training, GPU 
required

Pixel-level 
segmentation

High memory requirement
Precise crack 
measurement

Transfer Learning
Pre-trained CNN
Less data required, 
faster training

May not generalize well
Limited data 
scenarios
Ultrasonic Testing Pulse-echo 

Internal defect 
detection
Acoustic 
Emission

Detects internal cracks
Requires coupling me-
dium, skilled operator

method

Complex signal analysis
Structural health 
monitoring
Thermography
Infrared imaging
Non-contact, fast 
scanning

AE monitoring
Real-time monitoring, 
early detection

Large area 
inspection
Digital Image 
Correlation

Affected by environmental 
conditions

Laboratory 
testing
X-ray/Neutron 
Radiography

DIC technique
Full-field measurement, 
high precision

Expensive equipment, 
complex setup

Safety concerns, expensive
Critical 
infrastructure
Ground Penetrat-
ing Radar

Radiographic 
imaging

Internal structure 
visualization

GPR
Subsurface detection
Limited depth, data 
interpretation

Bridge deck 
inspection

Accuracy ranges are approximate and synthesized from multiple sources across the broader crack detection literature [7, 8, 
21, 33]; non-vision-based methods are included for comparative context and are outside the primary scope of this review

 

Fig. 5  General workflow of the proposed three-stage crack measurement framework. (redrawn by the authors 
based on the method reported in [33])

Steger’s algorithm — a skeletonization-like method that locates the ridge line of the 
crack profile with sub-pixel precision by fitting a local quadratic function to the inten-
sity profile perpendicular to the crack — before using the depth channel of the RGB-D 
sensor to convert the resulting skeleton and width measurements from pixel to physical 
units without requiring a separate calibration target. Neither study reports formal mea-
surement-uncertainty bounds beyond repeatability statistics, which remains an open 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

### Detected grid for Table 1

| Method | Technique | Advantages | Limitations | Best Application |
| --- | --- | --- | --- | --- |
| Manual Visual | Human | Low cost, no equip- | Time-consuming, | Small-scale |
| Inspection | observation | ment needed | subjective | structures |
| Image Processing | Edge detection | Automated, objective | Sensitive to lighting, noise | Surface crack |
|  | (Canny, Sobel) |  |  | detection |
| Image Processing | Thresholding &amp; | Simple implementation | Limited to high-contrast | Controlled |
|  | binarization |  | images | environments |
| Traditional ML | SVM, Random | Good generalization | Requires feature | Medium-scale |
|  | Forest |  | engineering | projects |
| Deep Learning | CNN (VGG, | High accuracy, auto- | Requires large datasets, | Large-scale auto- |
|  | ResNet) | matic feature extraction | high computational cost | mated inspection |
| Deep Learning | YOLO (v5, v7, v8) | Real-time detection, | Complex training, GPU | Real-time |
|  |  | high speed | required | monitoring |
| Deep Learning | U-Net, Fully | Pixel-level | High memory requirement | Precise crack |
|  | Convolutional | segmentation |  | measurement |
|  | Network (FCN) |  |  |  |
| Transfer Learning | Pre-trained CNN | Less data required, | May not generalize well | Limited data |
|  |  | faster training |  | scenarios |
| Ultrasonic Testing | Pulse-echo | Detects internal cracks | Requires coupling me- | Internal defect |
|  | method |  | dium, skilled operator | detection |
| Acoustic | AE monitoring | Real-time monitoring, | Complex signal analysis | Structural health |
| Emission |  | early detection |  | monitoring |
| Thermography | Infrared imaging | Non-contact, fast | Afef cted by environmental | Large area |
|  |  | scanning | conditions | inspection |
| Digital Image | DIC technique | Full-field measurement, | Expensive equipment, | Laboratory |
| Correlation |  | high precision | complex setup | testing |
| X-ray/Neutron | Radiographic | Internal structure | Safety concerns, expensive | Critical |
| Radiography | imaging | visualization |  | infrastructure |
| Ground Penetrat- | GPR | Subsurface detection | Limited depth, data | Bridge deck |
| ing Radar |  |  | interpretation | inspection |

## PDF Page 010

```text
Page 10 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

 

Fig. 6  Relationship between predicted and observed peak drift ratios based on fractal crack pattern analysis. 
(redrawn by the authors based on results reported in [35])

methodological gap for translating these techniques into code-compliance workflows 
that require traceable measurement accuracy.

5.2  Structural damage assessment
Beyond detection, some studies link visual crack patterns directly to structural integrity. 
Hamidia et al. [35] utilized fractal analysis of surface crack patterns in reinforced con-
crete shear walls. Using symbolic regression, they developed empirical equations that 
accurately predict the peak drift ratio experienced during an earthquake, with the result-
ing correlation between predicted and observed drift ratios shown in Fig. 6.

Furthermore, Bigdeli et al. [36] developed a customized deep neural network specifi-
cally designed to classify bifurcated (branching) cracks. This specialized model achieved 
99.3% accuracy in distinguishing them from simple cracks, demonstrating the value of 
fine-grained classification in SHM.

6  Current challenges and limitations
Domain Gap and Generalization: Models trained on clean, laboratory datasets often suf-
fer a severe drop in performance when deployed in real-world environments with differ-
ent concrete textures, lighting, and camera angles [21]. This limitation was empirically 
demonstrated by Cha et al. [24], whose model was specifically tested on a structurally 
different building from the one used for training, with results confirming that robust 
generalization requires highly diverse training datasets capturing wide variations in sur-
face texture, lighting intensity, and camera distance.

Data Imbalance: Crack pixels constitute a tiny fraction of total pixels. This class imbal-
ance can bias models toward the background, requiring advanced techniques like Focal 
Loss or data augmentation [33]. A practical solution demonstrated by Alkannad et al. 
[27] through the CrackVision framework involved combined random oversampling and 
undersampling strategies applied to the SDNET2018 dataset, where cracked images 
represented a significant minority — for example, only 2,025 cracked versus 11,595 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 011

```text
Page 11 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

uncracked bridge deck images. After resampling, model performance improved substan-
tially, reducing both false positives and false negatives.

Environmental Noise: Shadows, water ponding, oil stains, and surface roughness con-
tinue to cause false positives. Multi-class training helps but remains a persistent issue 
[7]. Munawar et al. [8] confirmed this as a cross-cutting limitation across both image 
processing and machine learning approaches, noting that even state-of-the-art CNN 
models produce false positives when facing non-crack surface features that visually 
resemble cracks. The CrackVision framework [27] specifically documented that complex 
textured backgrounds caused false positive rates to rise to 8.7% under standard condi-
tions, a figure that increased further under extreme lighting angles.

Computational Constraints: High-accuracy models require significant Graphics Pro-
cessing Unit (GPU) power, making them difficult to deploy on edge devices or UAVs 
without model compression [28]. A direct quantitative comparison provided by Alkan-
nad et al. [27] illustrated this trade-off clearly: while traditional Canny edge detection 
achieves inference in just 1.5 ms per image, it lacks accuracy and robustness; ResNet50 
requires 9.6 ms per image but achieves 99.95% accuracy. Architectures such as VGG19, 
despite high accuracy, demand 143 million parameters compared to EfficientNetV2’s 
25.7 million, making the latter a more viable candidate for deployment in resource-con-
strained platforms. Munawar et al. [8] further emphasized that GPU dependency and 
long processing times represent systemic barriers to real-time crack detection at scale.

7  Future directions
Vision Transformers (ViTs): Exploring hybrid CNN-Transformer architectures to better 
capture long-range dependencies and complex crack topologies.

Semi-Supervised Learning: Reducing reliance on extensive pixel-level annotation 
by leveraging self-supervised techniques, motivated by the substantial annotated-data 
requirements observed across the reviewed studies (e.g., the 10,000-image minimum 
identified by Cha et al. [24] and the 40,000-image datasets used in [24, 25]), which limit 
applicability in data-scarce field settings.

Multi-Modal Sensor Fusion: Combining RGB imagery with depth, thermal, or acoustic 
data to detect subsurface defects, a direction supported by the persistent environmental-
noise false positives documented in Sect. 6 (e.g., the 8.7% false-positive rate reported 
by Alkannad et al. [27] under textured backgrounds), which purely RGB-based methods 
have not fully resolved.

Edge AI and Digital Twins: Optimizing lightweight models for seamless integra-
tion with autonomous drones and Building Information Modeling (BIM) frameworks, 
directly motivated by the computational-constraint trade-offs quantified in Sect. 6, 
where lightweight architectures such as EfficientNetV2 (25.7 M parameters) already 
match or exceed heavier models such as VGG19 (143 M parameters) in accuracy [26, 
27], suggesting further efficiency gains are achievable without sacrificing performance.

8  Discussion
Taken together, the 27 reviewed studies confirm that deep learning has increasingly 
become a dominant approach in automated concrete crack detection, although con-
ventional image-processing techniques remain important for preprocessing, post-pro-
cessing, and quantitative crack measurement. However, the headline accuracy figures 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 012

```text
Page 12 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

reported on curated benchmarks such as METU and SDNET2018 — frequently exceed-
ing 97–99% [23, 24, 26, 27] — should be interpreted with caution when extrapolating to 
field readiness. Most of these figures were obtained under closed-set evaluation on data-
sets that share similar acquisition conditions with the training data; the sharper drop in 
performance reported whenever a model was tested on an out-of-distribution structure, 
as in Cha et al. [24], indicates that benchmark accuracy is a necessary but not sufficient 
indicator of real-world reliability.

The choice of methodological category is not simply a matter of which model achieves 
the highest accuracy, but of which output format matches the intended use. Image-level 
classification is attractive for rapid triage of large photo sets but cannot localize dam-
age; object detection frameworks such as YOLOv8-CD [28] fit UAV-based rapid screen-
ing where speed and approximate localization matter more than pixel-level precision; 
and segmentation models such as U-Net variants [30–32] are indispensable when the 
end goal is quantitative crack-width or length measurement. This review suggests that, 
rather than searching for a single ‘best’ architecture, practitioners should select method-
ologies according to the granularity of information required downstream, a point that is 
often understated in individual primary studies that benchmark only within one meth-
odological category.

A second point of discussion concerns the persistent gap between pixel-based detec-
tion and engineering-relevant, physical measurement. Only a small subset of the 
reviewed studies [33, 34] translate detections into calibrated millimeter-scale measure-
ments, despite this being the information structural engineers ultimately need to assess 
crack severity against code-based thresholds. The comparatively small number of studies 
addressing this translation step, relative to the much larger body of work on detection 
and classification alone, points to an under-explored area where further methodologi-
cal development — and stronger collaboration between computer vision researchers and 
structural engineers — could yield disproportionate practical benefit.

The trade-off between accuracy and computational cost also warrants discussion. 
While early consensus favored deeper, heavier backbones for maximum accuracy, more 
recent comparative studies [26, 27] show that carefully designed lightweight architec-
tures such as EfficientNetV2 can match or exceed the accuracy of substantially larger 
models while requiring a fraction of the parameters. This trend is encouraging for edge 
and UAV deployment, but it also means that comparisons across studies must control 
for both accuracy and efficiency metrics simultaneously; a model reported as ‘state of 
the art’ on accuracy alone may not be state of the art once inference speed and hardware 
constraints are considered.

Finally, several limitations of this review itself should be acknowledged. The synthe-
sis is based on 27 studies — the 23 identified through the original database search plus 
4 incorporated during revision (see Sect.  2.1) — drawn primarily from four databases 
and predominantly English-language, peer-reviewed sources, which may under-repre-
sent relevant work published in regional or non-English venues. Because studies were 
selected partly on the basis of reporting quantitative performance metrics, the review 
may also be subject to a degree of publication bias toward favorable results, since stud-
ies reporting weaker performance are less likely to be published or indexed with promi-
nence. These constraints should be kept in mind when generalizing the conclusions 
drawn from the reviewed literature.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 013

```text
Page 13 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

9  Conclusion

9.1  Key findings
This review has traced the evolution of vision-based concrete crack detection across 
27 studies published between 2016 and 2026. Deep learning has increasingly become a 
dominant approach in this field (Sect. 3), with modern architectures substantially out-
performing the traditional-IPT and traditional-ML baselines summarized in Table 1. 
Conventional image-processing techniques nonetheless remain important for prepro-
cessing, post-processing, and quantitative crack measurement. Transfer learning has 
been a particularly consistent enabler of this shift, allowing lightweight, pre-trained 
architectures to achieve high accuracy with limited labeled data and reduced computa-
tional cost (Sect. 4.1). A bibliometric analysis of the broader field [8] corroborates this 
trend at scale, establishing CNN as the most frequently applied architecture and dataset 
diversity — rather than raw size alone — as a key driver of generalization [24].

9.2  Comparative performance of methodologies
As detailed in Sects.  4 and 8, the three primary methodological categories reviewed 
involve a consistent trade-off between spatial precision and computational demand: 
image classification is fastest but provides no localization; object detection (particularly 
YOLO-based) balances real-time speed with approximate localization, suiting UAV-
based screening; and semantic segmentation delivers the highest spatial fidelity, mak-
ing it the preferred choice where precise crack morphology or width measurement is 
required. Building on segmentation outputs, the calibration-based measurement tech-
niques reviewed in Sect.  5.1 have pushed physical measurement accuracy to sub-milli-
meter levels, closing much of the gap between pixel-based detection and the quantitative 
information structural engineers require for code-based severity assessment.

9.3  Open challenges and research gaps
Despite these advances, several critical gaps remain unresolved. Domain generalization 
continues to be a fundamental obstacle: models trained on controlled laboratory data-
sets consistently underperform in real-world field conditions where lighting variability, 
surface contamination, and camera perspective differ substantially from training data 
[21]. The severe class imbalance inherent to crack segmentation tasks — where crack 
pixels may represent less than 1% of total image area — biases models toward predict-
ing background and requires careful mitigation through techniques such as Focal Loss 
or weighted sampling [33]. Furthermore, the computational demands of high-accuracy 
models remain incompatible with edge deployment without significant model com-
pression, limiting real-time autonomous inspection on resource-constrained platforms. 
While the majority of the 27 reviewed studies are built on CNN, YOLO, and U-Net-
family architectures, a smaller number do incorporate Transformer-based components 
— including a Vision Transformer (ViT) approach combined with classical edge-detec-
tion preprocessing [15], a Swin Transformer-based segmentation model (iSwin-Unet) 
for pixel-level crack segmentation [16], and a lightweight hybrid combining Mobile-
NetV3 with a Transformer module (TF-MobileNet) [17]; foundation segmentation 
models such as SegFormer or the Segment Anything Model (SAM) were not found 
among the reviewed studies and are discussed only as a future direction (Sect. 7). The 
absence of standardized evaluation protocols and diverse, publicly available benchmark 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 014

```text
Page 14 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

datasets further complicates direct comparison across studies, as each work tends to 
report results on different, often proprietary datasets under varying conditions.

9.4  Conclusions and outlook
The field of automated concrete crack detection has matured considerably, progressing 
from rudimentary edge-detection pipelines to intelligent, end-to-end systems capable 
of both detecting and physically measuring cracks with engineering-grade precision. 
Transfer learning and lightweight architectures currently offer the best trade-off between 
accuracy and computational efficiency for practical deployment. Looking ahead, the 
convergence of Vision Transformers (ViTs), semi-supervised learning, multi-modal sen-
sor fusion, and edge AI represents the most promising research trajectory. Systems that 
integrate visual crack detection with structural models, digital twins, and autonomous 
inspection platforms will define the next generation of structural health monitoring — 
enabling proactive, data-driven maintenance of civil infrastructure at a scale and reliabil-
ity that manual inspection can never achieve.

Author contributions
Amir Mohammad Zamanzade Nasrabadi: Conceptualization; Data curation; Investigation; Methodology; Writing – 
original draft. Alireza Mirjalili: Supervision; Validation; Writing – review & editing.

Funding
This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

Data availability
No datasets were generated or analysed during the current study.

Code availability
Not applicable.

Materials availability
Not applicable.

Declarations

Ethics approval and consent to participate
Not applicable.

Consent for publication
Not applicable.

Competing interests
The authors declare no competing interests.

Received: 2 July 2026 / Accepted: 16 September 2026

References
1.	
Golewski GL. The phenomenon of cracking in cement concretes and reinforced concrete structures: A review. Buildings. 
2023;13(3):765. https://doi.org/10.3390/buildings13030765.
2.	
Askar MK, Al-Kamaki Y, Ferhadi R, Majeed HK. Cracks in concrete structures causes and treatments: A review. J Univ Duhok. 
2023;26(2):148–65.
3.	
Ghoddousi P, Alizadeh Kharazi B, Sobhkhiz Foroghi Ghomi S, Zarean Dowlat Abadi A, Ghoddousi S. Prediction of plastic 
shrinkage cracking of self-compacting concrete. Adv Civil Eng. 2019;2019:1296248. https://doi.org/10.1155/2019/1296248.
4.	
Moelich GM, Kruger J, Combrinck R. Plastic shrinkage cracking in 3D printed concrete. Compos Part B: Eng. 
2020;200:108313. https://doi​.org/10.101​6/j.composi​tesb.202​0.108313.
5.	
Safiuddin M, Kaish ABMA, Woon CO, Raman SN. Early-age cracking in concrete: causes, consequences, remedial measures, 
and recommendations. Appl Sci. 2018;8(10):1730. https://doi.org/10.3390/app8101730.
6.	
Słowik M. Crack mechanisms in concrete—from micro to macro scale. Budownictwo i Architektura. 2020;19(1):5–18. 
https://doi.org/10.35784/bud-arch.2147.
7.	
Kim B, Cho S. Automated vision-based detection of cracks on concrete surfaces using a deep learning technique. Sensors. 
2018;18(10):3452. https://doi.org/10.3390/s18103452.
8.	
Munawar HS, Hammad AWA, Haddad A, Soares CAP, Waller ST. Image-based crack detection methods: A review. Infrastruc-
tures. 2021;6(8):115. https://doi​.org/10.339​0/infrastru​ctures60​80115.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 015

```text
Page 15 of 15
Mohammad et al. Discover Civil Engineering           (2026) 3:230 

9.	
Bahram M, Khosravi H. Machine learning-based prediction of geopolymer concrete compressive strength using boosting 
and SVR models. Appl Eng Sci. 2026;25:100307. https://doi.org/10.1016/j.apples.2026.100307.
10.	 Khosravi H, Bahram M. Prediction of geopolymer concrete compressive strength using artificial neural network and 
genetic algorithm. Results Eng. 2025;27:105537. https://doi.org/10.1016/j.rineng.2025.105537.
11.	 Khosravi H, Mohammadi Pour M, Bahram M. Prediction of compressive strength of recycled concrete cylinders reinforced 
with fiber-reinforced polymer using a combined genetic algorithm and neural network approach. Sci Rep. 2026;16:20323. 
https://doi.org/10.1038/s41598-026-50254-2.
12.	 Khosravi H, Mohammadi M, Bahram M. A multi-fiber data-driven framework for predicting impact resistance of fiber-
reinforced concrete using hybrid ANN optimization. Eng Rep. 2026;8:e70781. https://doi.org/10.1002/eng2.70781.
13.	 Khosravi H, Kiani P, Bahram M, Lezgy-Nazargah M. Prediction of crack repair percentage in self-healing concrete using 
machine learning. Sci Rep. 2025;16:533. https://doi.org/10.1038/s41598-025-30158-3.
14.	 Kang D, Benipal SS, Gopal DL, Cha YJ. Hybrid pixel-level concrete crack segmentation and quantification across complex 
backgrounds using deep learning. Autom Constr. 2020;118:103291. https://doi.org/10.1016/j.autcon.2020.103291.
15.	 Shahin M, Chen FF, Maghanaki M, Hosseinzadeh A, Zand N, Koodiani HK. Improving the concrete crack detection process 
via a hybrid Visual Transformer algorithm. Sensors. 2024;24(10):3247. https://doi.org/10.3390/s24103247.
16.	 Chen X, Gao C, Zhao M, Yu H. Pavement crack detection based on the improved Swin-Unet model. Buildings. 
2024;14(5):1442. https://doi.org/10.3390/buildings14051442.
17.	 Yu J, Qian S, Chen C. Lightweight crack automatic detection algorithm based on TF-MobileNet. Appl Sci. 2024;14(19):9004. 
https://doi.org/10.3390/app14199004.
18.	 Zhang L, Yang F, Zhang YD, Zhu YJ. Road crack detection using deep convolutional neural network. IEEE International 
Conference on Image Processing (ICIP). 2016:3708–3712.
19.	 Golding VP, Gharineiat Z, Munawar HS, Ullah F. Crack detection in concrete structures using deep learning. Sustainability. 
2022;14(13):8117. https://doi.org/10.3390/su14138117.
20.	 Kim H, Ahn E, Shin M, Sim SH. Crack and noncrack classification from concrete surface images using machine learning. 
Struct Health Monit. 2018;18(3):725–38. https://doi.org/10.1177/1475921718768747.
21.	 Ali L, Alnajjar F, Al Jassmi H, Gocho M, Khan W, Serhani MA. Performance evaluation of deep CNN-based crack detection 
and localization techniques for concrete structures. Sensors. 2021;21(5):1688. https://doi.org/10.3390/s21051688.
22.	 Ranjbar S, Moghadas Nejad F, Zakeri H. Pavement cracks detection and classification using deep convolutional networks. 
Amirkabir J Civil Eng. 2020;52(9):555–8.
23.	 Rajadurai RS, Kang ST. Automated vision-based crack detection on concrete surfaces using deep learning. Appl Sci. 
2021;11(11):5229. https://doi.org/10.3390/app11115229.
24.	 Cha YJ, Choi W, Büyüköztürk O. Deep learning-based crack damage detection using convolutional neural networks. 
Computer-Aided Civ Infrastruct Eng. 2017;32(5):361–78. https://doi.org/10.1111/mice.12263.
25.	 Le TT, Nguyen VH, Le MV. Development of deep learning model for the recognition of cracks on concrete surfaces. Appl 
Comput Intell Soft Comput. 2021;2021:8858545. https://doi.org/10.1155/2021/8858545.
26.	 Shomal Zadeh S, Aalipour Birgani S, Khorshidi M, Kooban F. Concrete surface crack detection with convolutional-based 
deep learning models. Int J Novel Res Civil Struct Earth Sci. 2023;10(3):25–35. https://doi.org/10.5281/zenodo.10061654.
27.	 Alkannad AA, Al Smadi A, Yang S, Al-Smadi MK, Al-Makhlafi M, Feng Z, Yin Z. CrackVision: Effective concrete crack detec-
tion with deep learning and transfer learning. IEEE Access. 2025;13:29554–76. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​A​C​C​E​S​S​.​2​0​2​5​.​3​5​4​0​8​
4​1​.​
28.	 Dong X, Liu Y, Dai J. Concrete surface crack detection algorithm based on improved YOLOv8. Sensors. 2024;24(16):5252. 
https://doi.org/10.3390/s24165252.
29.	 Yao G, Sun Y, Wong M, Lv X. A real-time detection method for concrete surface cracks based on improved YOLOv4. Sym-
metry. 2021;13(9):1716. https://doi.org/10.3390/sym13091716.
30.	 Mousavi M, Bakhshi A. Detection of cracks in concrete members using encoder-decoder models based on deep learning. 
Sharif J Civil Eng 2022.
31.	 Mousavi M, Bakhshi A. Crack detection in masonry structures using computer vision based on deep learning. Iranian 
Conference on Artificial Intelligence. 2022.
32.	 Yu H, Zhu L, Li D, Wang Q, Liu X, Shen C. Comparative study on concrete crack detection of tunnel based on different deep 
learning algorithms. Front Earth Sci. 2022;9:817785. https://doi.org/10.3389/feart.2021.817785.
33.	 Nyathi MA, Bai J, Wilson ID. Deep learning for concrete crack detection and measurement. Metrology. 2024;4(1):66–81. 
https://doi.org/10.3390/metrology4010005.
34.	 Giulietti N, Revel GM, Chiariotti P. Automated vision-based concrete crack measurement system. Measurement. 
2024;242:115858. https:​//d​oi.​or​g/10​.​1016/j.meas​urem​ent.2024.115858.
35.	 Hamidia M, Shahoveisi S, Momeni H, Dolatshahi KM. Damage assessments of reinforced concrete shear walls using visual 
features of surface crack patterns. J Struct Constr Eng. 2022;9(8):20–39.
36.	 Bigdeli N, Jabbari H, Shojaei M. An intelligent method for crack classification in concrete structures based on deep neural 
networks. Amirkabir J Civil Eng. 2021;53(8):707–10.

Publisher’s note
Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 016

```text
Terms and Conditions

Springer Nature journal content, brought to you courtesy of Springer Nature Customer Service Center GmbH ("Springer Nature"). 
Springer Nature supports a reasonable amount of sharing of research papers by authors, subscribers and authorised users ("Users"), for
small-scale personal, non-commercial use provided that all copyright, trade and service marks and other proprietary notices are maintained. By
accessing, sharing, receiving or otherwise using the Springer Nature journal content you agree to these terms of use ("Terms"). For these
purposes, Springer Nature considers academic use (by researchers and students) to be non-commercial. 
These Terms are supplementary and will apply in addition to any applicable website terms and conditions, a relevant site licence or a personal
subscription. These Terms will prevail over any conflict or ambiguity with regards to the relevant terms, a site licence or a personal subscription
(to the extent of the conflict or ambiguity only). For Creative Commons-licensed articles, the terms of the Creative Commons license used will
apply. 
We collect and use personal data to provide access to the Springer Nature journal content. We may also use these personal data internally within
ResearchGate and Springer Nature and as agreed share it, in an anonymised way, for purposes of tracking, analysis and reporting. We will not
otherwise disclose your personal data outside the ResearchGate or the Springer Nature group of companies unless we have your permission as
detailed in the Privacy Policy. 
While Users may use the Springer Nature journal content for small scale, personal non-commercial use, it is important to note that Users may
not: 

1. use such content for the purpose of providing other users with access on a regular or large scale basis or as a means to circumvent access

control; 

2. use such content where to do so would be considered a criminal or statutory offence in any jurisdiction, or gives rise to civil liability, or is

otherwise unlawful; 

3. falsely or misleadingly imply or suggest endorsement, approval , sponsorship, or association unless explicitly agreed to by Springer Nature

in writing; 

4. use bots or other automated methods to access the content or redirect messages 

5. override any security feature or exclusionary protocol; or 

6. share the content in order to create substitute for Springer Nature products or services or a systematic database of Springer Nature journal

content. 

In line with the restriction against commercial use, Springer Nature does not permit the creation of a product or service that creates revenue,
royalties, rent or income from our content or its inclusion as part of a paid for service or for other commercial gain. Springer Nature journal
content cannot be used for inter-library loans and librarians may not upload Springer Nature journal content on a large scale into their, or any
other, institutional repository. 
These terms of use are reviewed regularly and may be amended at any time. Springer Nature is not obligated to publish any information or
content on this website and may remove it or features or functionality at our sole discretion, at any time with or without notice. Springer Nature
may revoke this licence to you at any time and remove access to any copies of the Springer Nature journal content which have been saved. 
To the fullest extent permitted by law, Springer Nature makes no warranties, representations or guarantees to Users, either express or implied
with respect to the Springer nature journal content and all parties disclaim and waive any implied warranties or warranties imposed by law,
including merchantability or fitness for any particular purpose. 
Please note that these rights do not automatically extend to content, data or other material published by Springer Nature that may be licensed
from third parties. 
If you would like to use or distribute our Springer Nature journal content to a wider audience or on a regular basis or in any other manner not
expressly permitted by these Terms, please contact Springer Nature at 

onlineservice@springernature.com
```
