---
paper_id: "LIT-126"
original_filename: "2026 Inspect Any Crack An Automated End-to-End Crack Segmentation and Severity Assessment Framework.pdf"
original_relative_path: "papers/2026 Inspect Any Crack An Automated End-to-End Crack Segmentation and Severity Assessment Framework.pdf"
original_pdf_sha256: "2c1b1ae9aa92f5abb8efc6ec6d3161b09d9a76e495867f99554e1c167a45c46f"
title: "Inspect Any Crack: An Automated End-to-End Crack Segmentation and Severity Assessment Framework"
authors: "Ghodsiyeh Rostami; Po-Han Chen; Mahdi S. Hosseini"
year: 2026
journal_or_conference: "arXiv preprint"
doi: null
pdf_page_count: 30
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Inspect Any Crack: An Automated End-to-End Crack Segmentation and

Severity Assessment Framework

Ghodsiyeh Rostami, MSc1, Po-Han Chen, Ph.D.2, and Mahdi S. Hosseini, Ph.D.3

1PhD Candidate, Department of Building, Civil, and Environmental Engineering, Concordia
University, Montreal, Canada, H3G 1M8. Email: rose.rostami@concordia.ca
2Professor, Department of Building, Civil, and Environmental Engineering, Concordia University,
Montreal, Canada, H3G 1M8. Email: pohan.chen@concordia.ca (Corresponding author)
3Assistant Professor, Department of Computer Science and Software Engineering, Concordia
University, Montreal, Canada, H3G 1M8. Email: mahdi.hosseini@concordia.ca

arXiv:2610.14274v1  [cs.CE]  9 Oct 2026

ABSTRACT

Image-based crack analysis is essential for automated infrastructure inspection to reduce the cost,

subjectivity, and safety risks of manual surveys. Despite advances in visual crack detection, methods

that translate predictions into physically meaningful and engineering-interpretable crack condition

information remain limited. To bridge this gap, this study proposes Inspect Any Crack (IAC), an

innovative end-to-end crack recognition and condition assessment framework that automatically

derives physical geometric measurements and continuous severity scores from concrete-crack

imagery. At its core, IAC introduces SACv2-Tiny, an efficient crack segmentation model adapted

from a vision foundation model. Trained on the challenging OmniCrack30K dataset, SACv2-Tiny

achieved a 62.49%F1-score and 45.45% IoUon the test set anda mean zero-shot F1-scoreof 69.89%

across three unseen datasets, demonstrating robust segmentation that enables downstream analysis

with limited post-processing.
IAC further processes the predicted masks to quantify physical

crack width and affected area using ground-sampling-distance calibration. Validation at 41 caliper-

referenced locations yielded a mean relative width error of 7.33%. Beyond geometric quantification,

IAC introduces a novel continuous crack-condition metric, the Crack Severity Index (CSI), bounded

on [0, 100], which combines maximum crack width and affected-area ratio into a unified, standards-

informed severity measure. Through these developments, IAC advances crack inspection beyond

pixel-level recognition toward interpretable and automated infrastructure condition assessment.

1
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
PRACTICAL APPLICATIONS

Inspecting concrete infrastructure such as bridges and buildings is essential for timely main-

tenance. Meanwhile, manual surveys and contact-based crack measurements are slow, subjective,

costly, and may expose inspectors to hazards. Automated camera- and drone-based inspection can

reduce these burdens, yet most developed image-based methods stop after locating crack pixels and

do not provide the physical measurements needed for maintenance decisions. This study introduces

Inspect Any Crack (IAC), a framework that automatically segments cracks, estimates their width and

affected area, converts measurements into physical units, and produces a continuous severity score

that can be aligned with inspection standards. Tests on diverse image datasets showed robust crack

detection. At 41 measured locations, estimated widths differed from digital caliper measurements

by 7.33% on average when images met the recommended resolution. By combining maximum

crack width with affected area, the severity score distinguishes localized cracks from distributed

cracking. The framework can support consistent, traceable, and safer condition assessment using

handheld cameras, mobile robots, or drones.

INTRODUCTION

Aging bridges and buildings pose increasing safety and serviceability risks (Xiang et al., 2023;

Munawar et al., 2021). Cracks are common early indicators of distress and can accelerate rein-

forcement corrosion and spalling if untreated (Munawar et al., 2021). Routine inspection enables

timely maintenance, however, manual surveys and contact measurements are labor-intensive, costly,

subjective, and potentially hazardous (Halder and Afsari, 2023; Agnisarman et al., 2019). Auto-

mated visual inspection uses UAVs and advanced imaging to improve the safety and efficiency of

remote surveys (Peng et al., 2021; Zhang et al., 2022). In recent years, advancements in deep

semantic segmentation have progressed pixel-level crack localization (Guo et al., 2024; Iraniparast

et al., 2023), where methods based on vision foundation models such as SAC (Rostami et al.,

2026), CrackSAM (Ge et al., 2024) have improved crack segmentation accuracy and zero-shot

generalization (Guo et al., 2025; Chen et al., 2025). However, a segmentation mask alone does not

provide an engineering condition assessment, where maintenance decisions require physical crack

2
Rostami, October 14, 2026
```

## PDF Page 003

```text
measurements and interpretable severity indicators.

In structural inspection practice, crack width is a key geometric indicator used to characterize

crack condition.
ACI 224R-01 and AASHTO classify widths below 0.2 mm as hairline, 0.2-

0.5 mm as fine, 0.5-1.0 mm as medium, and above 1.0 mm as wide.
In Canada, the Ontario

Structure Inspection Manual (OSIM; MTO, 2008) uses corresponding thresholds of 0.1, 0.3, and

1.0 mm, designating the 0.1-0.3 mm class as narrow. Segmentation masks, however, still require

inspectors to measure physical widths with gauges or comparator cards, a subjective and time-

consuming follow-up (Deng et al., 2022). Few studies have combined segmentation with geometric

measurement (Yang et al., 2018; Kang et al., 2020; Ding et al., 2023; Li et al., 2024b), where

outputs often remain in pixels or depend on a fixed imaging setup. Limited studies have translated

detected cracks into condition or severity assessments Wang et al. (2021) classified track-slab crack

images into three severity levels, while the method lacks physical width measurements to enable

alignment with different inspection standards. Similarly, Shi and Luo (2025) classified concrete

surface images into four dataset-defined condition categories without producing calibrated crack

geometry. Thus, automated concrete inspection still lacks an integrated image-based method that

converts per-image calibrated crack geometry into a unified, traceable, and continuous severity

score aligned with inspection standards.

To address this gap, this study proposes Inspect Any Crack (IAC), an end-to-end crack recogni-

tion and condition assessment framework that converts field images into calibrated crack geometry

and continuous severity scores. As illustrated in Figure 1, the framework comprises three stages:

(1) crack segmentation, (2) geometric analysis and physical calibration, and (3) severity assessment.

For segmentation, Segment Any Crackv2-Tiny (SACv2-Tiny) is developed through efficient adapta-

tion and systematic evaluation of SAM2 variants, with SAM2-Tiny selected for its balance between

accuracy and computational efficiency (Rostami et al., 2026; Ravi et al., 2025). The predicted masks

are subsequently processed to estimate crack width and affected area using distance-based geomet-

ric analysis, with reference-object or ground-sampling-distance (GSD) calibration converting pixel

measurements to physical units. Finally, a continuous Crack Severity Index (CSI) combines max-

3
Rostami, October 14, 2026
```

## PDF Page 004

```text
imum crack width and affected-area ratio on a bounded [0, 100] scale, supporting both severity

ranking and standards-informed classification. SACv2-Tiny is evaluated on OmniCrack30k and

three zero-shot datasets. Physical measurements are validated against caliper-referenced concrete

cracks, and the CSI is evaluated using measured and synthetic scenarios. The contributions of the

study are as follows:

• An end-to-end automated inspection framework, Inspect Any Crack (IAC), is developed to

integrate crack segmentation, calibrated geometric measurement, and standards-informed

severity assessment, providing a complete pipeline from field imagery to a quantitative

crack severity score.

• A robust and computationally efficient crack segmentation model, Segment Any Crackv2-

Tiny (SACv2-Tiny), is developed based on SAM2 vision foundation model, which demon-

strates strong zero-shot generalization across unseen datasets.

• A calibrated crack geometry module is developed and experimentally validated against

caliper-referenced measurements, with four width estimation algorithms systematically

compared to identify the most accurate estimator.

• A novel Crack Severity Index (CSI) is proposed for surface concrete crack condition ranking,

integrating maximum crack width and affected-area measures into a continuous, bounded

score on [0, 100] whose reference width and decision thresholds can be aligned with

requirements of crack inspection manuals (i.e., ACI 224R-01, AASHTO, and OSIM criteria)

The remainder of the paper is organized as follows. Section 3 reviews related work, Section 4

describes the framework and evaluation, Section 5 presents the results, and Section 6 summarizes

the findings and future work.

RELATED WORK

Crack segmentation has progressed from CNN encoder-decoder architectures such as U-Net

(Ronneberger et al., 2015) and DeepLabv3+ (Chen et al., 2018) to transformer- and state-space-

based models, including CrackFormer (Liu et al., 2021), SegFormer (Xie et al., 2021), and Mam-

4
Rostami, October 14, 2026
```

## PDF Page 005

```text
baCrackNet (Han et al., 2024).
More recently, Vision Foundation Models (VFMs) have been

adapted to crack segmentation to improve transferability beyond task-specific networks. Segment

Anything Model (SAM) (Kirillov et al., 2023), pretrained on approximately one billion masks, has

been fine-tuned for crack detection in UAV imagery (Egodawela et al., 2024). CrackSAM (Ge

et al., 2024) and Guo et al. (2025) further explored parameter-efficient adaptation using LoRA and

adapters. Rostami et al. (2026) updated only 41K normalization parameters (0.046% of SAM-ViT-

Base) in Segment Any Crack, achieving strong zero-shot generalization while outperforming full

fine-tuning. SAM2 (Ravi et al., 2025) further replaces SAM’s ViT encoder with the hierarchical

Hiera backbone (Ryali et al., 2023), providing multiscale features and improved efficiency; however,

its use for crack analysis remains limited (Chen et al., 2025). Overall, these studies mainly focus

on predicting accurate crack masks rather than condition-assessment quantities.

Beyond segmentation, studies have combined crack extraction with geometric measurement.

Early methods relied on rule-based binarization and image processing to estimate crack length and

width (Fujita and Hamamoto, 2011; Adhikari et al., 2014; Kim et al., 2017), however, hand-crafted

crack extraction is sensitive to illumination, surface texture, and clutter. With advances in deep

learning, learned segmentation increasingly replaced these procedures (Lee et al., 2020). Yang

et al. (2018) used an FCN followed by medial-axis analysis to estimate crack length and width,

although measurements remained in pixel units and were limited by whole-pixel resolution. Ni

et al. (2019) obtained subpixel widths using a dual-scale CNN and Zernike moments, while required

high computational cost and was validated only under laboratory conditions. Kang et al. (2020)

combined Faster R-CNN, level-set segmentation, and distance-transform measurement, introducing

error propagation across multiple stages. More recently, Ding et al. (2023) integrated transformer

segmentation, edge-skeleton width estimation, sub-0.2 mm boundary refinement, and UAV-based

3D localization, whereas relied on fixed camera-specific pre-calibration. Thus, reliable conversion

from segmentation masks to physical measurements under varying imaging conditions remains

challenging.

Fewer studies have extended automated crack analysis to severity assessment. Wang et al.

5
Rostami, October 14, 2026
```

## PDF Page 006

```text
(2021) classified ballastless track-slab crack severity directly from images. However, the study

does not provide physical crack width or explicit inspection thresholds and required retraining when

severity definitions changed. Ha et al. (2022) classified five road-crack types and severity levels

using SqueezeNet, dual U-Nets, and MobileNet-SSD, achieving 91.2% accuracy, while relying on

geometric proxies rather than calibrated physical widths. Consequently, existing severity methods

are formulated as discrete classification problems, making their predictions difficult to trace to

measurable crack characteristics and regulatory thresholds.

In summary, prior work has progressively advanced from crack segmentation to geometric

quantification and severity prediction, however, these components remain disconnected. Key gaps

include: (i) limited evaluation of segmentation robustness and zero-shot generalization across di-

verse crack scenes, (ii) geometric measurements that remain pixel-based or require fixed imaging

calibration, and (iii) severity predictions that are not directly traceable to physical width and spatial-

extent criteria used in inspection practice. This study addresses these gaps by: (i) systematically

evaluating the accuracy, efficiency, and zero-shot generalization of adapted SAM2 variants, includ-

ing the effects of prompting and image resolution; (ii) converting segmentation masks into validated

physical crack-width and spatial-extent measurements using distance transforms and ground sam-

pling distance (GSD), while establishing a resolution criterion for reliable width estimation; and

(iii) integrating maximum crack width and spatial extent into a continuous, standards-informed

Crack Severity Index (CSI).

METHODOLOGY

The proposed image-based framework integrates crack segmentation, geometric measurement,

physical calibration, and quantitative severity assessment. An adapted vision foundation model first

predicts a binary crack mask, which is post-processed and skeletonized to compute local widths and

area measures in pixels. These measurements are converted to physical units using a reference object

or physics-based ground sampling distance (GSD) and combined into a continuous crack severity

index. Figure 1 summarizes the end-to-end framework. The following sections describe its six

components: crack segmentation, geometric measurement, unit conversion, severity assessment,

6
Rostami, October 14, 2026
```

## PDF Page 007

```text
datasets, and evaluation metrics.

Fig. 1. Overview of the proposed end-to-end crack assessment framework, Inspect Any Crack
(IAC). Image metadata and imaging distance provide GSD calibration, while segmentation and
mask post-processing produce a clean binary mask. Geometric analysis extracts maximum crack
width and affected area, which are converted to physical units and combined by the calibrated Crack
Severity Index (CSI) to determine the severity score and class.

Crack Segmentation

For robust and efficient crack segmentation, this study leverages Segment Anything Model 2

(SAM2), a state-of-the-art vision foundation model for segmentation (Ravi et al., 2025), using the

normalization-only fine-tuning method introduced by Rostami et al. (2026). SAM2 replaces SAM’s

monolithic vision transformer with the hierarchical Hiera encoder (Ryali et al., 2023), providing

multiscale features with improved computational efficiency. Its Tiny, Small, Base Plus, and Large

variants offer different accuracy-efficiency trade-offs, therefore, all four variants were evaluated

to identify the backbone providing the best balance of crack segmentation accuracy and inference

speed. The fine-tuning method updates only the affine scale and shift parameters of LayerNorm

modules in the Hiera encoder and mask decoder, while all remaining parameters are frozen. This

7
Rostami, October 14, 2026
```

## PDF Page 008

```text
reduces trainable parameters, training cost, and overfitting risk while obtaining strong adaptation

(Rostami et al., 2026). The approach is also consistent with Zhao et al. (2024), which demonstrated

that adapting channel-wise feature statistics can reduce domain discrepancy. For training, images

and masks were resized to 256 × 256 pixels, and the composite binary-cross-entropy and Dice loss

of Rostami et al. (2026) was employed. Optimization used AdamW with a learning rate of 5×10−4,

weight decay of 5×10−5, cosine learning-rate scheduling, and a batch size of 2. For an 𝐻×𝑊input

image, the segmentation module predicts a binary mask 𝑴∈0, 1𝐻×𝑊, where foreground pixels

represent the detected crack regions. All segmentation components were implemented in PyTorch,

and experiments were conducted on NVIDIA RTX 6000 Ada Generation GPUs.

Crack Geometric Measurement

The predicted mask is converted into geometric descriptors through post-processing, skele-

tonization, local-width estimation, and spatial-extent analysis.
Morphological closing bridges

small discontinuities, followed by removal of small few-pixel connected components as noise. The

crack centerline is then extracted using the Lee thinning (Lee et al., 1994) algorithm. Due to the

irregular and branching geometries of cracks, four width estimators were evaluated under identical

segmentation and calibration conditions: (1) Distance transform (DT) (Meijster et al., 2000): for

a skeleton pixel 𝒑, the Euclidean distance to the background, 𝐷( 𝒑), represents the local half-width,

giving 𝑊( 𝒑) = 2𝐷( 𝒑). (2) Perpendicular edge-pair scanning (PERP) (Li et al., 2024a): local

skeleton orientation is estimated by principal component analysis within an arc-length window, and

rays projected along the normal intersect the interpolated mask boundary, where the edge-to-edge

distance defines the local width. (3) Local thickness (LocThick) (Hildebrand and Rüegsegger,

1997): width is defined as the diameter of the largest disk contained within the crack and containing

𝒑. As the disk need not be centered at 𝒑, the estimate may reflect a nearby wider region. (4)

Local windowed pixel counting (LocalPix): a localized variant of the area-over-length approach

in Yang et al. (2018), where crack area within an adaptive arc-length window is divided by the

corresponding skeleton length. Figure 2 illustrates the four methods, which were compared against

caliper-referenced widths to select the lowest-error estimator.

8
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Furthermore, an 8-connected graph is constructed from the skeleton, with endpoints and junc-

tions represented as nodes and connecting chains as edges. Graph traversal provides a spatial width

profile, from which the maximum crack width, 𝑊max, is extracted. Two area descriptors are also

computed. The segmented crack area, 𝐴crack, is the foreground-pixel count, while the affected

area, 𝐴, is the convex hull of the outermost skeleton endpoints and represents the surface footprint

occupied by the crack network (Figure 3). Their normalized forms are 𝐴rel = 𝐴crack/(𝐻𝑊) and

𝜌rel = 𝐴/(𝐻𝑊). Together, 𝑊max, 𝐴rel, and 𝜌rel characterize both local crack severity and spatial

extent. All geometric analyses were implemented in Python using SciPy and scikit-image.

Fig. 2. Schematic comparison of four local crack-width estimators at skeleton pixel 𝒑: (a) distance
transform (DT)in orange, localthickness (LocThick)ingreen, and perpendicularedge-pairscanning
(PERP) in red, and (b) local windowed pixel counting (LocalPix) in brown.

Unit Conversion through GSD Calibration

Geometric measurements obtained from the mask are expressed in pixels and must be converted

to physical units using the image resolution 𝑟(mm/px) to support engineering interpretation and the

max and 𝐴mm2 = 𝑟2𝐴px2, respectively.

downstream concrete crack severity assessment: 𝑊mm

max = 𝑟𝑊px

To derive 𝑟, two calibration methods are used. If an object of known length is visible in the image,

𝑟is its physical length divided by its measured pixel length. Without a reference object, 𝑟is derived

through Ground Sampling Distance (GSD) from the pinhole-camera model using stand-off distance

and image metadata (Jahanshahi and Masri, 2013; Lee et al., 2026). Under this model (Luhmann

et al., 2020):
𝐺𝑆𝐷= 𝑝𝑠· 𝑑

𝑓
,
(1)

where 𝑓is the actual focal length (mm) and 𝑝𝑠is the sensor pixel pitch (mm/px). The 35-mm-

equivalent focal length avoids dependence on actual focal length and pixel pitch, which vary among

9
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
smartphone camera modules. For a sensor with aspect ratio 𝐴𝑅(Jahanshahi and Masri, 2013; Lee

et al., 2026; Cho et al., 2018):

𝑟= 𝐺𝑆𝐷=
43.27 𝑑

,
(2)

√

𝑓35𝑁short

𝐴𝑅2 + 1

where 𝑑is the perpendicular stand-off distance (mm), 𝑓35 is the 35-mm-equivalent focal length

from the image EXIF metadata, and 𝑁short is the pixel count along the shorter sensor dimension.

For the 4:3 sensors of the iPhone 16 Pro Max, 𝑟≈25.96𝑑/( 𝑓35𝑁short). The image-specific 𝑓35

accommodates the ultra-wide, main, and telephoto modules. When both calibrations are available,

a discrepancy exceeding 10% triggers review of stand-off distance and camera alignment or the

reference object.

Crack Severity Assessment

Concrete inspection regulations characterize surface-crack severity by maximum opening width.

However, width alone does not capture the additional risk posed by branching cracks, including

pathways for water ingress. This study therefore proposes a continuous Crack Severity Index (CSI)

that combines maximum opening width and spatial extent. Specifically, it integrates maximum

crack width, affected-area ratio, and segmented crack-area ratio, as depicted in Figure 3:

�𝑞�1 + 𝜌𝑟𝑒𝑙
2

�𝑛�1 + 𝐴𝑟𝑒𝑙
2

�𝑚
.
(3)

�
𝑊max
𝑊max + 𝑊50

CSI = 100

Where 𝑊max is expressed in mm, and 𝑊50 is one-half of the critical crack width specified by

the applicable inspection standard. The affected-area ratio 𝜌𝑟𝑒𝑙= 𝐴/(𝐻𝑊) is the affected area

normalized by the image area, while 𝐴𝑟𝑒𝑙= 𝐴crack/(𝐻𝑊) is the normalized segmented crack area,

with 𝐻and 𝑊denoting the image height and width. Positive exponents 𝑞, 𝑛, and 𝑚control

sensitivity to crack opening, affected area, and segmented occupancy, respectively.

The CSI satisfies four requirements: (i) it is bounded within [0, 100] and interpretable, (ii) it

is non-decreasing with crack width and spatial extent, (iii) it equals zero at zero width but remains

positive for a wide crack with a small footprint, and (iv) its width response is anchored to an

engineering reference. It is therefore expressed as 100 𝑓𝑊(𝑊max) 𝑓𝜌(𝜌𝑟𝑒𝑙) 𝑓𝐴(𝐴𝑟𝑒𝑙), with each factor

10
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 010: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
dimensionless and bounded by unity. The width factor, 𝑓𝑊(𝑊) = 𝑊/(𝑊+𝑊50), maps nonnegative

widths to [0, 1) and provides the half-response 𝑓𝑊(𝑊50) = 1/2.
This saturating form retains

sensitivity to small openings while bounding large widths. Direct multiplication by 𝜌𝑟𝑒𝑙or 𝐴𝑟𝑒𝑙

would nullify the CSI when either ratio is zero. Both are therefore mapped as 𝑔(𝑥) = (1 + 𝑥)/2,

increasing from 𝑔(0) = 1/2 to 𝑔(1) = 1.
The extent measures can thus modify the width-

based assessment without eliminating its contribution. These mappings ensure boundedness and

𝑊< 1 and d 𝑓𝑊/d𝑊= 𝑊50/(𝑊+ 𝑊50)2 > 0.

monotonicity. For 𝑊max ≥0 and 𝑞> 0, 0 ≤𝑓𝑞

Likewise, 2−𝑛≤𝑔(𝜌𝑟𝑒𝑙)𝑛≤1 and 2−𝑚≤𝑔(𝐴𝑟𝑒𝑙)𝑚≤1 for 𝑛, 𝑚> 0, and both extent factors

have nonnegative derivatives. Consequently, CSI equals zero only when 𝑊max = 0, increases with

all three inputs, and approaches 100 only as crack width becomes unbounded and both extent

measures approach unity. Thus, 0 ≤CSI ≤100 for all positive 𝑞, 𝑛, and 𝑚. The exponents 𝑞, 𝑛,

and 𝑚control the relative influence of crack opening, affected extent, and segmented occupancy.

Sensitivity analyses were conducted to assess their effects.

crack endpoints

crack skeleton

Acrack

A

Wmax

(a) Maximum crack width Wmax

(b) Affected area A (enclosing polygon)

(c) Segmented crack area Acrack

Fig. 3. Geometric components of the Crack Severity Index (Eq. 3): (a) maximum width 𝑊max,
the largest local width normal to the crack skeleton, (b) affected area 𝐴, the polygon enclosing
the outermost skeleton endpoints and representing network extent, and (c) segmented crack area

𝐴crack, the foreground area of the predicted mask. The normalized measures are 𝜌𝑟𝑒𝑙= 𝐴/(𝐻𝑊)
and 𝐴𝑟𝑒𝑙= 𝐴crack/(𝐻𝑊).

Datasets

OmniCrack30k was used for segmentation training, validation, and in-distribution testing (Benz

and Rodehorst, 2024). It aggregates more than 20 crack datasets and approximately 30,000 image-

mask pairs from concrete, asphalt, ceramic, masonry, and steel surfaces, with diverse resolutions,

fields of view, illumination, textures, and crack morphologies.
Zero-shot generalization was

11
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
evaluated on three datasets excluded from training: Road420, Facade390 (Ge et al., 2024), and

Concrete3k (Li et al., 2023; Wang and Su, 2022). For geometric measurement validation, a separate

dataset was collected for this study, comprising 21 images of 11 concrete crack samples acquired

using an iPhone 16 Pro Max (Fig. 4). One sample with a caliper-verified width of 𝑤∗= 1.5 mm

was imaged at eleven stand-off distances to evaluate ground sampling distance (GSD) effects on

segmentation continuity and width error (Fig. 4(a), Table 3). The remaining ten samples comprised

seven linear and three web (branching) cracks, providing 41 caliper-verified widths from 0.5 to

7.6 mm (Fig. 4(b,c)). The ten samples were imaged at 𝑑= 20 cm for the end-to-end validation

described in Section 5 and in Table 4. Table 1 summarizes the datasets and their roles.

TABLE 1.
Datasets used for segmentation development, zero-shot evaluation, and geometric
measurement validation.

Dataset
Purpose
Train
Val
Test
Image Size
OmniCrack30k
Segmentation
22,158
13,277
4,582
[81, 4608] × [116, 4608]
Road420
Zero-shot
—
—
420
448 × 448
Facade390
Zero-shot
—
—
390
448 × 448
Concrete3k
Zero-shot
—
—
3,000
500 × 500

Collected dataset (this study)
Measurement
—
—
21
3024 × 3024, 4284 × 4284
5712 × 4284

Evaluation Metrics

The framework was evaluated in terms of segmentation accuracy, computational efficiency,

and geometric measurement accuracy. Segmentation accuracy was evaluated using pixel-level

Precision, Recall, F1-score, and Intersection over Union (IoU):

Precision =
𝑇𝑃
𝑇𝑃+ 𝐹𝑃,
Recall =
𝑇𝑃
𝑇𝑃+ 𝐹𝑁,
(4)

Precision + Recall ,
IoU =
𝑇𝑃
𝑇𝑃+ 𝐹𝑃+ 𝐹𝑁,
(5)

F1 = 2 Precision Recall

Where 𝑇𝑃, 𝐹𝑃, and 𝐹𝑁denote correctly detected crack pixels, false-positive background pixels,

and missed crack pixels, respectively. F1-score and IoU were the main metrics for in-distribution

evaluation on OmniCrack30k and zero-shot evaluation on Road420, Facade390, and Concrete3k.

12
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Dataset | Purpose | Train | Val | Test | Image Size |
| --- | --- | --- | --- | --- | --- |
| OmniCrack30k | Segmentation | 22,158 | 13,277 | 4,582 | [81, 4608] × [116, 4608] |
| Road420 | Zero-shot | — | — | 420 | 448 × 448 |
| Facade390 | Zero-shot | — | — | 390 | 448 × 448 |
| Concrete3k | Zero-shot | — | — | 3,000 | 500 × 500 |
| Collected dataset (this study) | Measurement | — | — | 21 | 3024 × 3024, 4284 × 4284<br>5712 × 4284 |

## PDF Page 013

```text
Fig. 4. Image acquisition and reference-width measurement for the concrete crack dataset collected
for this study: (a) iPhone 16 Pro Max setup and representative image for the variable imaging-
distance (and GSD) experiment, (b) fixed-distance (𝑑= 20cm) imaging of linear and web cracks,
and (c) representative digital-caliper and crack-width-comparator measurements. Yellow and blue
markers indicate caliper-referenced locations on the linear and web cracks, respectively.

Computational efficiency was measured using total parameters, and inference throughput in frames

per second (FPS), reflecting field and edge deployment requirements. To jointly evaluate segmen-

tation accuracy and computational efficiency, this study defines the composite performance score

𝑆perf as the geometric mean of the normalized F1-score and FPS:

√︂

F1
F1max

×
FPS
FPSmax

𝑆perf =

,
(6)

where F1max and FPSmax are the best observed values. Thus, 𝑆perf ∈(0, 1], with 1 indicating

the highest accuracy and throughput. The geometric mean penalizes imbalance between the two

criteria. Geometric measurement accuracy is evaluated against caliper-verified widths at discrete

crack locations. At location 𝑖, 𝑤∗

𝑖and ˆ𝑤𝑖denote the reference and estimated widths in mm. Absolute

Error (AE) and Relative Error (RE) are:

��ˆ𝑤𝑖−𝑤∗
𝑖

��

��ˆ𝑤𝑖−𝑤∗
𝑖

AE𝑖=

��,
RE𝑖=

× 100% .
(7)

𝑤∗

𝑖

For 𝑁reference locations, Mean Absolute Error (MAE) and Mean Relative Error (MRE) are:

13
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 013: 8 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
𝑁
∑︁

𝑁
∑︁

MAE = 1

AE𝑖,
MRE = 1

RE𝑖.
(8)

𝑁

𝑁

𝑖=1

𝑖=1

MAE reports average physical error, while MRE enables comparison across crack widths.

RESULTS AND DISCUSSION

Input Prompt Ablation Studies

Prior to fine-tuning, an ablation study evaluated prompt type and input resolution to the Segment

Anything Model (SAM2) for crack segmentation. The untuned SAM2-Tiny model was tested on

Road420 using a bounding box around the input image or point grids of increasing density at

256 × 256, 448 × 448, 512 × 512, and 1024 × 1024 pixels. Figure 5 shows that bounding-box

prompts outperform all point-grid configurations at every resolution. Bounding-box performance

increases with resolution, reaching a 12.93% F1-score and 6.91% IoU at 1024 × 1024 pixels. At

the same resolution, the best point-based prompt, a 16 × 16 grid, achieves only 3.98% F1-score

and 2.03% IoU. Although denser point grids improve crack localization, a substantial performance

gap remains.
Furthermore, the qualitative results in Fig. 6 show that bounding boxes recover

more continuous crack regions with fewer false positives across all four resolutions. Therefore,

bounding boxes were used in all subsequent experiments. Although the untuned model performs

best at 1024 × 1024 pixels, increasing the linear resolution from 256 to 1024 raises the input pixel

count 16-fold, increasing training memory and computation. The resolution was therefore fixed

at 256 × 256 pixels for fine-tuning. The low absolute scores by the untuned model also show

that effective prompts alone are insufficient for crack segmentation, motivating the task-specific

fine-tuning evaluated in the following subsection.

Segmentation Performance

To assess the effect of backbone capacity on segmentation accuracy and computational effi-

ciency, the four SAM2 variants, including Tiny, Small, Base Plus, and Large, were fine-tuned

on OmniCrack30k using the normalization-only fine-tuning method described previously.
All

experiments used bounding-box prompts and 256 × 256-pixel inputs.

14
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
Fig. 5. Effects of prompt type and input resolution on the segmentation performance of the untuned
SAM2.1-Tiny model on Road420: (a) F1-score and (b) IoU for point grids of increasing density,
(c) segmentation performance vs image resolution using bounding box prompt, and (d) comparison
of the best point grid (16 × 16) with a bounding box. Bounding-box prompts provide the highest
F1-score and IoU at every evaluated resolution.

Fig. 6. Qualitative comparison of predictions obtained with a 16×16 point grid and a bounding-box
prompt at input resolutions from 256×256 to 1024×1024 pixels (top to bottom). Ground-truth and
predicted crack regions are shown in green and red, respectively. Bounding-box prompts recover
more continuous crack regions and produce fewer false positives at each resolution.

Table 2 and Fig. 7 show that segmentation accuracy does not increase monotonically with

model size under normalization-only fine-tuning. Large achieves the highest accuracy (68.02%

F1-score and 51.54% IoU), whereas Tiny reaches 62.49% F1-score and 45.45% IoU with 38.9

15
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
million parameters, updating only 29.8 thousand normalization parameters. Base Plus performs

similarly to Tiny (62.03% F1-score and 44.96% IoU), while Small achieves 59.52% F1-score and

42.37% IoU despite having more parameters. Thus, adaptation performance depends not only

on parameter count but also on the distribution of normalization parameters and the pretrained

representations (Tay et al., 2022; Lin et al., 2024). Tiny also provides the highest throughput on an

NVIDIA RTX 3070 GPU-equipped machine with 9.94 FPS, followed by Small (9.05 FPS), SAC

(Rostami et al., 2026) (7.37 FPS), Base Plus (6.08 FPS), and Large (3.08 FPS). Compared with

Tiny, Large improves F1-score by 5.53 percentage points but reduces throughput by 69.0% and uses

5.77 times as many total parameters. This trade-off is relevant to inspection systems constrained

by onboard memory, and processing capacity. The dimensionless performance score in Eq. (6)

balances segmentation accuracy and inference speed. Table 2 shows that Tiny achieves the highest

score (𝑆perf = 0.959), indicating that its higher throughput outweighs its 5.53-percentage-point

F1-score deficit relative to Large. Combined with its lower parameter count, this result supports

selecting SAM2-Tiny as the backbone of the proposed model, hereafter the Segment Any Crackv2-

Tiny (SACv2-Tiny). On OmniCrack30k, SACv2-Tiny improves upon the SAC baseline by 1.27

percentage points in F1-score (62.49% versus 61.22%) and 1.32 percentage points in IoU (45.45%

versus 44.13%), while reducing the total parameter count from 90.0 million to 38.9 million (56.8%)

and increasing throughput from 7.37 to 9.94 FPS (34.9%) on the same hardware. Thus, SACv2-Tiny

improves both segmentation accuracy and computational efficiency relative to SAC.

The zero-shot results in Table 2 assess generalization beyond the training domain. Across

Road420, Facade390, and Concrete3k, SACv2-Tiny achieves mean zero-shot F1-score and IoU val-

ues of 69.89±3.24% and 53.82±3.89%, respectively, compared with 67.20±6.05% and 50.93±7.07% for

SAC. Although Large achieves the highest mean accuracy (70.96±1.71% F1-score and 55.02±2.04%

IoU), SACv2-Tiny yields the highest zero-shot performance score (𝑆zs

perf = 0.992) and lower cross-

dataset variation. The results support SACv2-Tiny as the segmentation backbone for crack mea-

surement and severity assessment, balancing segmentation quality and computational cost.

16
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
TABLE 2. Accuracy, efficiency, and generalization of the fine-tuned SAM2 variants and SAC
baseline: (a) OmniCrack30k in-domain results and inference throughput, and (b) zero-shot per-
formance on Road420, Facade390, and Concrete3k. Zero-shot averages are reported as mean ±
standard deviation across the three datasets. † denotes Pareto-optimal model.

(a) OmniCrack30k accuracy and computational efficiency

FPS
𝑆perf

Model
Params
(M)

Norm
Params

Prec.
(%)

Rec.
(%)

F1 (%)
IoU
(%)

SAC (Rostami et al., 2026)
90.0
41K
64.16
58.60
61.22
44.13
7.37
0.817
Tiny† (SACv2-Tiny)
38.9
29.8K
63.81
61.23
62.49
45.45
9.94
0.959
Small
46.0
35.9K
61.37
57.78
59.52
42.37
9.05
0.893
Base Plus
80.9
53.7K
69.58
55.97
62.03
44.96
6.08
0.747
Large†
224.4
119.7K
71.76
64.66
68.02
51.54
3.08
0.557

(b) Zero-shot generalization

Model
Road420
Facade390
Concrete3k
Avg. Zero-Shot
𝑆zs

perf
F1 (%)
IoU (%)
F1 (%)
IoU (%)
F1 (%)
IoU (%)
F1 (%)
IoU (%)
SAC
64.22
47.30
61.74
44.68
75.63
60.82
67.20±6.05 50.93±7.07
0.838
Tiny†
67.76
51.24
67.45
50.89
74.47
59.32
69.89±3.24 53.82±3.89
0.992
Small
70.47
54.40
64.82
47.95
72.64
57.03
69.31±3.30 53.13±3.82
0.943
Base Plus
62.44
45.40
75.02
60.02
71.13
55.20
69.53±5.26 53.54±6.09
0.774
Large
72.53
56.90
68.58
52.18
71.77
55.97
70.96±1.71 55.02±2.04
0.557

For panel (a), 𝑆perf uses F1max = 68.02% and FPSmax = 9.94. For panel (b), 𝑆zs

perf uses F1max = 70.96% and the same
FPSmax.

Width Estimator Selection and GSD Analysis

Following segmentation, the binary crack mask is used to estimate physical crack width.

This requires two considerations: (1) selecting an accurate mask-based width estimator and (2)

determining a suitable ground sampling distance (GSD) for reliable measurement. For this purpose,

a crack with a caliper-referenced width of 𝑤∗= 1.5, mm was photographed at the same reference

location from eleven stand-off distances (𝑑= 10-120,cm), spanning GSDs of 0.036-0.303,mm/px

(Figures 4-a and 9).
The GSD of each image was computed from its EXIF metadata using

Eq. (2). Keeping the crack and measurement location fixed isolates image resolution as the main

variable, enabling direct comparison of the width estimators and quantification of GSD-dependent

measurement error.

Width Estimation Algorithm. The four width estimators described previously were evaluated

at the same reference location across all eleven images. As shown in Table 3, DT achieved the

17
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 017: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
Fig. 7. Accuracy-efficiency trade-off on OmniCrack30k, with bubble sizes proportional to the
model size.
Dashed contours denote constant performance scores 𝑆perf, and dark outer rings
identify Pareto-optimal models. SACv2-Tiny exceeds SAC in F1-score at 9.94 frames/s with 56.8%
fewer parameters. Large attains the highest F1-score while providing 69.0% lower throughput.

Fig. 8. Comparison of crack-width estimation methods across GSD range. The distance-transform
(DT) method provides the most accurate distance estimation of crack geometry, yielding the lowest
mean relative error (125.5%) and mean absolute error (1.88 mm) in crack width measurement
among the evaluated estimators.

lowest aggregate error (MAE = 1.88,mm, mean RE = 125.5%), followed by LocalPix (1.91,mm,

127.3%), PERP (2.13,mm, 141.7%), and LocThick (2.52,mm, 167.9%). DT is comparatively less

sensitive to boundary irregularities as it measures the shortest distance from the skeleton to the

crack boundary. PERP can intersect oblique or irregular boundaries, LocThick may extend into

neighboring wider regions, and LocalPix is sensitive to window size and local width variation,

leading to greater overestimation. DT was therefore selected for the proposed framework, and all

subsequent crack-width measurements use this estimator.

18
Rostami, October 14, 2026
```

## PDF Page 019

```text
TABLE 3.
Comparison of four width estimators across eleven stand-off distances at a fixed
reference point (𝑤∗=1.5 mm). The table reports estimated width and relative error by Distance
Transform (DT), Perpendicular edge-pair scanning (PERP), Local thickness (LocThick), and Local
windowed pixel counting (LocalPix). Bold values denote the best aggregate performance.

Dist.
(cm)

GSD
(mm/px)

DT
PERP
LocThick
LocalPix

ˆ𝑤
RE
ˆ𝑤
RE
ˆ𝑤
RE
ˆ𝑤
RE
(mm)
(%)
(mm)
(%)
(mm)
(%)
(mm)
(%)
10
0.036
1.50
0.0
1.64
9.3
1.65
10.0
1.44
4.0
20
0.051
1.50
0.0
1.48
1.3
1.52
1.3
1.41
6.0
30
0.076
1.52
1.3
1.85
23.3
1.97
31.3
1.83
22.0
40
0.101
2.02
34.7
2.24
49.3
2.63
75.3
2.29
52.7
50
0.126
2.78
85.3
2.84
89.3
2.78
85.3
2.65
76.7
60
0.152
3.39
126.0
3.64
142.7
3.64
142.7
3.40
126.7
70
0.177
3.69
146.0
4.26
184.0
4.95
230.0
4.00
166.7
80
0.202
3.98
165.3
4.28
185.3
4.85
223.3
3.93
162.0
90
0.227
5.00
233.3
5.34
256.0
5.68
278.7
4.78
218.7
100
0.253
5.76
284.0
5.95
296.7
6.06
304.0
5.25
250.0
120
0.303
6.06
304.0
6.32
321.3
8.48
465.3
6.22
314.7
MAE (mm)
1.88
2.13
2.52
1.91
Mean RE (%)
125.5
141.7
167.9
127.3

Recommended GSD. Table 3 and Fig. 8 show that crack-width accuracy deteriorates as GSD in-

creases. Specifically, at GSD ≤0.076,mm/px (𝑑≤30,cm), DT estimates closely match the caliper

reference, with RE below 1.3%. The error increases to 34.7% at 0.101,mm/px and reaches 304% at

0.303,mm/px, indicating substantial width overestimation at coarser resolutions. Increasing GSD

also leads to more fragmented segmentation masks (Fig. 9), where at 𝑑= 120,cm, only part of the

crack is recovered in four disconnected components. Nevertheless, the reference location remains

measurable and follows the same GSD-dependent error trend. The threshold-linear model in Fig. 8

predicts 10% RE at a GSD of 0.083,mm/px, consistent with the empirical transition between 0.076

and 0.101,mm/px. Together, these results support a recommended GSD of 0.08,mm/px or finer for

crack-width measurement with a target precision of 0.1,mm. This criterion ensures that the scene

resolution is finer than the target measurement precision. In practice, the required GSD can be

achieved by adjusting stand-off distance and focal length using Eq. (2), where a longer focal length

permits a greater stand-off distance for the same GSD, whereas a shorter focal length requires closer

imaging.

19
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 019: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 020

```text
Input Image

Predicted Binary Mask

Post-Processed Mask
Affected Area

Width Profile (mm)

5

𝑑= 10 cm

4

Width  2·D(p)  (mm)

3

2

1

441.9 mm²
(345,336 px²)
Coverage: 3.78%

142,134 px
(1.55%)

141,165 px
(1.54%)

0

0
20
40
60
80
100
Arc-length from top of image  (mm)

5

𝑑= 30 cm

4

Width  2·D(p)  (mm)

3

2

1,388.7 mm²
(241,993 px²)
Coverage: 1.32%

1

78,121 px
(0.43%)

78,079 px
(0.43%)

0

0
100
200
300
Arc-length from top of image  (mm)

5

𝑑= 60 cm

4

Width  2·D(p)  (mm)

3

2

1

1,904.4 mm²
(82,965 px²)
Coverage: 0.45%

38,008 px
(0.21%)

37,977 px
(0.21%)

0

0
100
200
300
400
Arc-length from top of image  (mm)

5

𝑑= 120 cm

Width  2·D(p)  (mm)

4

3

2

1,628.9 mm²
(17,740 px²)
Coverage: 0.10%

1

13,745 px
(0.07%)

12,753 px
(0.07%)

0

0
200
400
600
800
Arc-length from top of image  (mm)

Fig. 9. Sample crack captures with reference width photographed at different distances. The crack
width profile is obtained with distance transform. The green marker identifies the caliper reference
(𝑤∗= 1.5 mm). Increasing distance progressively fragments the mask and increases width error as
crack visibility declines.

End-to-End Crack Measurement Validation

The end-to-end measurement accuracy was evaluated using images collected for this study from

seven linear and three web (branching) cracks, shown in panels (b) and (c) of Figure 4. All images

were acquired at a 20 cm stand-off distance using the 1× ( 𝑓35 = 24 mm) setting of an iPhone 16 Pro

Max with a 12 MP macro-mode output (𝑁short = 3024 px). Equation (2) gives a physics-based GSD

of 0.072 mm/px, while an independent ruler calibration gives 0.069 mm/px, a 3.7% difference that

confirms close agreement. Across the ten cracks, 41 reference widths were measured with a digital

caliper and compared with estimates from the predicted masks. Table 4 provides the pointwise

absolute and relative errors. At GSD = 0.072 mm/px, the 29 linear-crack locations yield an MRE

of 6.62%, whereas the 12 geometrically complex web-crack locations yield an MRE of 9.05%. The

aggregate MRE is 7.33%. All three values remain below 10%, providing end-to-end validation

within the recommended GSD ≤0.08 mm/px range established in Section 5. The framework also

20
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 020: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 021

```text
TABLE 4. Pointwise reference (𝑤∗) and estimated ( ˆ𝑤) crack widths at GSD = 0.072 mm/px.
C𝑥-P𝑧denotes reference point 𝑧on crack 𝑥, whereas W𝑥-P𝑧denotes reference point 𝑧on web crack
𝑥. AE and RE denote absolute and relative error.

Ref. Point 𝑤∗(mm)
ˆ𝑤(mm) AE (mm) RE (%)
Ref. Point 𝑤∗(mm)
ˆ𝑤(mm) AE (mm) RE (%)

C1-P1
0.50
0.58
0.08
16.00
C6-P2
3.10
3.10
0.00
0.00
C1-P2
0.50
0.58
0.08
16.00
C6-P3
3.90
3.80
0.10
2.56
C1-P3
1.70
1.61
0.09
5.29
C6-P4
7.60
6.00
1.60
21.05
C1-P4
0.50
0.55
0.05
10.00
C6-P5
6.20
6.00
0.20
3.23
C2-P1
0.70
0.65
0.05
7.14
C6-P6
6.00
5.10
0.90
15.00
C2-P2
0.70
0.70
0.00
0.00
C7-P1
0.60
0.59
0.01
1.67
C2-P3
2.70
2.50
0.20
7.41
C7-P2
0.80
0.77
0.03
3.75
C2-P4
0.60
0.70
0.10
16.67
C7-P3
0.80
0.77
0.03
3.75
C3-P1
1.20
1.20
0.00
0.00
W1-P1
0.70
0.80
0.10
14.29
C3-P2
1.20
1.10
0.10
8.33
W1-P2
0.80
1.01
0.21
26.25
C3-P3
3.20
3.18
0.02
0.63
W1-P3
1.30
1.20
0.10
7.69
C3-P4
1.10
1.15
0.05
4.55
W1-P4
1.40
1.30
0.10
7.14
C4-P1
3.10
3.00
0.10
3.23
W1-P5
1.20
1.10
0.10
8.33
C4-P2
3.10
3.00
0.10
3.23
W1-P6
2.30
2.20
0.10
4.35
C4-P3
4.90
4.44
0.46
9.39
W2-P1
0.90
0.80
0.10
11.11
C4-P4
2.90
3.01
0.11
3.79
W2-P2
1.00
0.95
0.05
5.00
C5-P1
4.10
4.40
0.30
7.32
W2-P3
1.30
1.35
0.05
3.85
C5-P2
4.00
3.90
0.10
2.50
W3-P1
1.30
1.20
0.10
7.69
C5-P3
4.40
4.00
0.40
9.09
W3-P2
1.60
1.70
0.10
6.25
C5-P4
1.90
1.80
0.10
5.26
W3-P3
1.50
1.40
0.10
6.67
C6-P1
1.90
2.00
0.10
5.26

Linear Cracks 1-7: MAE = 0.19 mm; MRE = 6.62% Web cracks: MAE = 0.10 mm; MRE = 9.05%

derives geometric descriptors for severity analysis from each predicted mask. The segmented crack

area, 𝐴crack, is calculated from the foreground-pixel count, while the affected area, 𝐴, is defined

by the polygon enclosing the outermost crack endpoints. Figures 10 and 11 present these areas

with the segmentation and width results for the linear and web cracks. Sample width distributions

are shown in Figure 12, where kernel density estimation of the local width estimates characterizes

within-crack width variability. The minimum, mean, and maximum width (𝑊max) were therefore

extracted from each crack’s width distribution.

Crack Severity Assessment

The crack severity index (CSI) introduced in Equation 3 initially combines maximum crack

width (𝑊max), affected-area ratio (𝜌𝑟𝑒𝑙), and segmented crack-area ratio (𝐴𝑟𝑒𝑙). Further analysis

showed that 𝐴𝑟𝑒𝑙provided negligible discriminatory information to the CSI. The computed values

of 𝐴𝑟𝑒𝑙for the ten measured cracks were approximately within 0-2%, over which the unpowered

factor (1 + 𝐴𝑟𝑒𝑙)/2 varies only from 0.50 to 0.51. This is due to the fact that crack pixels comprise

21
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Ref. Point | 𝑤∗(mm) | 𝑤ˆ (mm) | AE (mm) | RE (%) | Ref. Point | 𝑤∗(mm) | 𝑤ˆ (mm) | AE (mm) | RE (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1-P1 | 0.50 | 0.58 | 0.08 | 16.00 | C6-P2 | 3.10 | 3.10 | 0.00 | 0.00 |
| C1-P2 | 0.50 | 0.58 | 0.08 | 16.00 | C6-P3 | 3.90 | 3.80 | 0.10 | 2.56 |
| C1-P3 | 1.70 | 1.61 | 0.09 | 5.29 | C6-P4 | 7.60 | 6.00 | 1.60 | 21.05 |
| C1-P4 | 0.50 | 0.55 | 0.05 | 10.00 | C6-P5 | 6.20 | 6.00 | 0.20 | 3.23 |
| C2-P1 | 0.70 | 0.65 | 0.05 | 7.14 | C6-P6 | 6.00 | 5.10 | 0.90 | 15.00 |
| C2-P2 | 0.70 | 0.70 | 0.00 | 0.00 | C7-P1 | 0.60 | 0.59 | 0.01 | 1.67 |
| C2-P3 | 2.70 | 2.50 | 0.20 | 7.41 | C7-P2 | 0.80 | 0.77 | 0.03 | 3.75 |
| C2-P4 | 0.60 | 0.70 | 0.10 | 16.67 | C7-P3 | 0.80 | 0.77 | 0.03 | 3.75 |
| C3-P1 | 1.20 | 1.20 | 0.00 | 0.00 | W1-P1 | 0.70 | 0.80 | 0.10 | 14.29 |
| C3-P2 | 1.20 | 1.10 | 0.10 | 8.33 | W1-P2 | 0.80 | 1.01 | 0.21 | 26.25 |
| C3-P3 | 3.20 | 3.18 | 0.02 | 0.63 | W1-P3 | 1.30 | 1.20 | 0.10 | 7.69 |
| C3-P4 | 1.10 | 1.15 | 0.05 | 4.55 | W1-P4 | 1.40 | 1.30 | 0.10 | 7.14 |
| C4-P1 | 3.10 | 3.00 | 0.10 | 3.23 | W1-P5 | 1.20 | 1.10 | 0.10 | 8.33 |
| C4-P2 | 3.10 | 3.00 | 0.10 | 3.23 | W1-P6 | 2.30 | 2.20 | 0.10 | 4.35 |
| C4-P3 | 4.90 | 4.44 | 0.46 | 9.39 | W2-P1 | 0.90 | 0.80 | 0.10 | 11.11 |
| C4-P4 | 2.90 | 3.01 | 0.11 | 3.79 | W2-P2 | 1.00 | 0.95 | 0.05 | 5.00 |
| C5-P1 | 4.10 | 4.40 | 0.30 | 7.32 | W2-P3 | 1.30 | 1.35 | 0.05 | 3.85 |
| C5-P2 | 4.00 | 3.90 | 0.10 | 2.50 | W3-P1 | 1.30 | 1.20 | 0.10 | 7.69 |
| C5-P3 | 4.40 | 4.00 | 0.40 | 9.09 | W3-P2 | 1.60 | 1.70 | 0.10 | 6.25 |
| C5-P4 | 1.90 | 1.80 | 0.10 | 5.26 | W3-P3 | 1.50 | 1.40 | 0.10 | 6.67 |
| C6-P1 | 1.90 | 2.00 | 0.10 | 5.26 |  |  |  |  |  |

## PDF Page 022

```text
Crack 1
Crack 2
Crack 3
Crack 4
Crack 5
Crack 6
Crack 7

Fig. 10. End-to-end crack recognition outputs for the linear cracks. The numbers shown on the
predicted-mask overlay identify the reference points at which the crack widths were measured (as
given in Table 4).

a small portion of the image. In OmniCrack30k, crack pixels average only 1.9% per image in the

dataset. Consequently, factor ablations showed this term changes the CSI by no more than 0.9

points over the observed range, whereas variation in 𝑊max changes it by 18-36 points (Figure 13).

In addition, 𝐴𝑟𝑒𝑙partially overlaps the spatial information represented by 𝜌𝑟𝑒𝑙. Therefore, the

segmented-area term was removed from the CSI. The resulting two-factor CSI is:

22
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 022: ROTATED_TEXT]

## PDF Page 023

```text
Web Crack 1
Web Crack 2
Web Crack 3

Fig. 11. End-to-end crack recognition outputs for the web cracks. The numbers shown on the
predicted-mask overlay identify the reference points at which the crack widths were measured (as
given in Table 4).

Min = 0.21 mm
Mean = 0.67 mm
Median = 0.64 mm
95th pct = 0.97 mm
Max = 1.61 mm

Min = 0.14 mm
Mean = 3.01 mm
Median = 2.71 mm
95th pct = 5.58 mm
Max = 6.04 mm

Min = 1.12 mm
Mean = 1.67 mm
Median = 1.60 mm
95th pct = 2.02 mm
Max = 4.74 mm

8

0.5

2.5

0.4

2.0

Density

6

Density

Density

0.3

1.5

4

0.2

1.0

2

0.1

0.5

0

0.0

0.0

0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
Crack width  (mm)

0
1
2
3
4
5
6
Crack width  (mm)

0
1
2
3
4
Crack width  (mm)

(a) Crack 1

(b) Crack 6

(c) Web Crack 3

Fig. 12. Representative crack-width distributions for Crack 1, Crack 6, and Web Crack 3, obtained
by applying kernel density estimation to the local distance-transform-based width measurements.
The distributions characterize the variation in width along each predicted crack mask and enable
the maximum crack width, 𝑊max, to be derived for each crack.

�𝑞�1 + 𝜌𝑟𝑒𝑙
2

�𝑛
,
(9)

�
𝑊max
𝑊max + 𝑊50

CSI = 100

A sensitivity analysis varied 𝑞and 𝑛over {0.5, 1, 1.5, 2, 3} to evaluate the relative influence of

crack width and affected extent. The result is given in Figure 14. Values of 𝑞< 1 prematurely

saturate the width response, whereas 𝑞> 1 suppresses the response to narrow and moderate cracks,

and 𝑛controls the influence of spatial extent. For inspection scenarios requiring consistency with

OSIM width classes, the sensitivity maps support (𝑞, 𝑛) = (1, 1) as a suitable calibration to be

examined. Under this calibration, 𝑊max remains the main severity measure, while 𝜌𝑟𝑒𝑙increases

23
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 023: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 023: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 023. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 024

```text
rel =0.0

rel =0.5

rel =1.0

CSI along Arel: 1.1
(
0.4 for observed Arel
2%)
CSI along Wmax: 18.1

CSI along Arel: 1.6
(
0.6 for observed Arel
2%)
CSI along Wmax: 27.2

CSI along Arel: 2.1
(
0.9 for observed Arel
2%)
CSI along Wmax: 36.2

100
CSI

100

100

100

80

80

80

80

60

CSI

60

CSI

60

CSI

60

40

40

40

20

20

20

40

0

0

0

0.0
0.5
1.0
1.5
2.0
2.5
3.0

0.0
0.5
1.0
1.5
2.0
2.5
3.0

0.0
0.5
1.0
1.5
2.0
2.5
3.0

Wmax (mm)

Wmax (mm)

Wmax (mm)

20

0
1
2
3
4
5

0
1
2
3
4
5

0
1
2
3
4
5

0

Arel (%)

Arel (%)

Arel (%)

Fig. 13. Ablation of the segmented crack-area term in the CSI (Eq. (3), 𝑞= 𝑛= 𝑚= 1). Across
the observed 𝐴𝑟𝑒𝑙≤2% range, changing 𝐴𝑟𝑒𝑙shifts the CSI by at most 0.4-0.9 points, indicating
negligible discriminatory contribution relative to 𝑊max.

the score for spatially distributed cracking. As shown in Figure 15, CSI thresholds of 20 and 40, for

instance, can define Low (CSI ≤20), Medium (20 < CSI ≤40), and Critical (CSI > 40) severity.

At negligible affected extent, these thresholds correspond to 𝑊max ≈0.33 and 2.0 mm, respectively,

consistent with the OSIM width classes.

Evaluation of 15 synthetic crack width and affected area combinations also confirmed that CSI

increases monotonically with both inputs and follows engineering intuition (Figure 15). Hairline

cracks remain Low, whereas a wide opening or a moderate opening with large affected extent

can reach the Critical region. Table 5 provides results for the ten measured cracks. Five wide

linear cracks were classified as Critical and the two narrowest as Medium. All three web cracks

were Critical and received the highest scores (52.4-58.7) due to their larger affected-area ratios.

By ranking branching networks above isolated cracks of comparable width, CSI captures the

contribution of affected extent. These thresholds apply to the present concrete inspection scenario.

As 𝑊50, 𝑞, 𝑛, and the decision thresholds are configurable, CSI can be recalibrated for other

inspection regulations, including pavement-specific manuals.

CONCLUSION AND FUTURE WORK

This study proposes Inspect Any Crack (IAC), an end-to-end crack recognition and condition

assessment framework integrating crack segmentation, calibrated geometric measurement, and

continuous severity assessment.
SACv2-Tiny was developed through efficient adaptation and

systematic evaluation of SAM2 variants for accurate, robust, and efficient crack segmentation. The

24
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 024: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 025

```text
n=0.5

n=1.5

100
CSI

n=1

n=2

n=3

100%

90

80

80

90

80

70

75%

80

70

60

70

60

50

q=0.5

rel (%)

80

70

60

50

40

30

50%

60

50

40

40

50

60

40

70

30

50

30

40

30

20

30

20

25%

20

10

20

10

0%

100%

90

80

80

80

70

80

70

60

75%

70

60

50

75

70

rel (%)

80

60

50

40

q=1

60

50

40

30

50%

20
30
40
50

60

70

20

30

40

10

20

30

40

10

20

30

10

20

10

50

10

25%

0%

100%

80

80

70

80

70

70

60

75%

80

70

60

50

60

50

40

rel (%)

q=1.5

60

50

40

30

70

50%

40

20

50

10

20
30
40
50

60

10

20

30

40

50

10

20

30

10

20

30

10

25%

0%

100%

80

80

70

70

70

60

80

60

50

75%

70

60

50

40

rel (%)

60

50

30

70

40

q=2

50%

10
20
30
40

50

10

20

30

50

10

20

40

10

30

20

60

40

30

20

10

25%

25

0%

100%

70

70

60

70

60

60

50

75%

60
70

50

40

60

50

rel (%)

40

30

q=3

50%

50

40

30

20

10
20
30
40

50

10
20

30

40

10

20

10

30

20

10

25%

0%

0

0.05
0.3
1
5
Wmax (mm)

0.05
0.3
1
5
Wmax (mm)

0.05
0.3
1
5
Wmax (mm)

0.05
0.3
1
5
Wmax (mm)

0.05
0.3
1
5
Wmax (mm)

Fig. 14. Sensitivity analysis of the CSI (Eq. 9) to the width exponent 𝑞(rows) and affected-area
exponent 𝑛(columns), with 𝑊50 = 0.5 mm. Labeled iso-CSI contours show the trade-off between
𝑊max and 𝜌𝑟𝑒𝑙.

model achieved a 62.49% F1-score, 45.45% IoU on OmniCrack30K, and 9.94 FPS while updating

only 29.8K parameters, and demonstrated strong zero-shot robustness across three unseen datasets.

For physical crack measurement, comparison of four width estimators identified the distance-

transform method as the most accurate, while resolution analysis established a recommended

ground sampling distance (GSD) of 0.08 mm/px or finer for reliable measurement. End-to-end

validation at 41 caliper-referenced locations yielded an aggregate MRE of 7.33%. Furthermore, an

innovative Crack Severity Index (CSI) was proposed, which combines maximum crack width and

affected-area ratio into a bounded, configurable severity score adaptable to inspection standards.

Currently, the CSI considers only crack width and spatial extent. Future work can incorporate

25
Rostami, October 14, 2026
```

[EXTRACTION_LIMITATION: physical PDF page 025: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 026

```text
Fig. 15. CSI severity map for an OSIM-aligned calibration (𝑞= 𝑛= 1, 𝑊50 = 0.5 mm): (a)
continuous CSI contours and OSIM width boundaries depicted as dashed lines, (b) Low, Medium,
and Critical regions separated at recommended CSI values of 20 and 40. Markers represent the
synthetic and measured crack samples.

TABLE 5. CSI assessment of the ten measured linear and web cracks using 𝑞= 𝑛= 1, 𝑊50 =
0.5 mm, and severity thresholds of 20 and 40.

Sample
𝑊max (mm)
𝜌𝑟𝑒𝑙(%)
Width term
Extent term
CSI
Severity
Crack 1
1.61
3.07
0.76
0.52
39.3
Medium
Crack 2
2.50
2.89
0.83
0.51
42.9
Critical
Crack 3
3.18
2.83
0.86
0.51
44.4
Critical
Crack 4
4.44
3.02
0.90
0.52
46.3
Critical
Crack 5
5.26
3.60
0.91
0.52
47.3
Critical
Crack 6
6.04
1.46
0.92
0.51
46.9
Critical
Crack 7
1.44
1.14
0.74
0.51
37.5
Medium
Web Crack 1
2.81
38.27
0.85
0.69
58.7
Critical
Web Crack 2
1.99
33.69
0.80
0.67
53.4
Critical
Web Crack 3
4.74
15.84
0.90
0.58
52.4
Critical

additional characteristics, including crack orientation and pattern type, into severity assessment.

DATA AVAILABILITY STATEMENT

Some or all data, models, or code that support the findings of this study are available from the

corresponding author upon reasonable request.

ACKNOWLEDGMENT

This research was funded by the Discovery Grant (Grant No.: RGPIN-2022-05151) of the

Natural Sciences and Engineering Research Council of Canada (NSERC).

26
Rostami, October 14, 2026
```

### Detected grid for Table 5

| Sample | 𝑊 (mm)<br>max | 𝜌 (%)<br>𝑟𝑒𝑙 | Width term | Extent term | CSI | Severity |
| --- | --- | --- | --- | --- | --- | --- |
| Crack 1 | 1.61 | 3.07 | 0.76 | 0.52 | 39.3 | Medium |
| Crack 2 | 2.50 | 2.89 | 0.83 | 0.51 | 42.9 | Critical |
| Crack 3 | 3.18 | 2.83 | 0.86 | 0.51 | 44.4 | Critical |
| Crack 4 | 4.44 | 3.02 | 0.90 | 0.52 | 46.3 | Critical |
| Crack 5 | 5.26 | 3.60 | 0.91 | 0.52 | 47.3 | Critical |
| Crack 6 | 6.04 | 1.46 | 0.92 | 0.51 | 46.9 | Critical |
| Crack 7 | 1.44 | 1.14 | 0.74 | 0.51 | 37.5 | Medium |
| Web Crack 1 | 2.81 | 38.27 | 0.85 | 0.69 | 58.7 | Critical |
| Web Crack 2 | 1.99 | 33.69 | 0.80 | 0.67 | 53.4 | Critical |
| Web Crack 3 | 4.74 | 15.84 | 0.90 | 0.58 | 52.4 | Critical |

## PDF Page 027

```text
REFERENCES

Adhikari, R. S., Moselhi, O., and Bagchi, A. (2014). “Image-based retrieval of concrete crack

properties for bridge inspection.” Automation in Construction, 39, 180–194.

Agnisarman, S., Lopes, S., Chalil Madathil, K., Piratla, K., and Gramopadhye, A. (2019). “A

survey of automation-enabled human-in-the-loop systems for infrastructure visual inspection.”
Automation in Construction, 97, 52–76.

Benz, C. and Rodehorst, V. (2024). “Omni-Crack30k: A Benchmark for Crack Segmentation and

the Reasonable Effectiveness of Transfer Learning.” 2024 IEEE/CVF Conference on Computer
Vision and Pattern Recognition Workshops (CVPRW), 3876–3886 (June).

Chen, L.-C., Zhu, Y., Papandreou, G., Schroff, F., and Adam, H. (2018). “Encoder-decoder with

atrous separable convolution for semantic image segmentation.” Proceedings of the European
Conference on Computer Vision (ECCV), Springer International Publishing, 801–818 (Septem-
ber).

Chen, X., Shi, Y., and Pang, J. (2025). “SECrackSeg: A high-accuracy crack segmentation network

based on proposed UNet with SAM2 S-Adapter and edge-aware attention.” Sensors, 25(9), 2642.

Cho, H., Yoon, H.-J., and Jung, J.-Y. (2018). “Effects of the ground resolution and thresholding on

crack width measurements.” Sensors, 18(8), 2644.

Deng, J., Singh, A., Zhou, Y., Lu, Y., and Lee, V. C.-S. (2022). “Review on computer vision-based

crack detection and quantification methodologies for civil structures.” Construction and Building
Materials, 356, 129238.

Ding, W., Yang, H., Yu, K., and Shu, J. (2023). “Crack detection and quantification for concrete

structures using UAV and transformer.” Automation in Construction, 152, 104929.

Egodawela, S., Khodadadian Gostar, A., Buddika, H. A. D. S., Dammika, A. J., Harischandra,

N., Navaratnam, S., and Mahmoodian, M. (2024). “A Deep Learning Approach for Surface
Crack Classification and Segmentation in Unmanned Aerial Vehicle Assisted Infrastructure
Inspections.” Sensors, 24(6), 1936.

Fujita, Y. and Hamamoto, Y. (2011). “A robust automatic crack detection method from noisy

concrete surfaces.” Machine Vision and Applications, 22(2), 245–254.

Ge, K., Wang, C., Guo, Y. T., Tang, Y. S., Hu, Z. Z., and Chen, H. B. (2024). “Fine-tuning vision

foundation model for crack segmentation in civil infrastructures.” Construction and Building
Materials, 431, 136573.

Guo, J., Liu, P., Xiao, B., Deng, L., and Wang, Q. (2024). “Surface defect detection of civil

structures using images: Review from data perspective.” Automation in Construction, 158,
105186.

Guo, Y., Xu, Y., Cui, H., Dang, M., and Li, S. (2025). “Segment anything model-based crack

segmentation using low-rank adaption fine-tuning.” Structural Health Monitoring.

27
Rostami, October 14, 2026
```

## PDF Page 028

```text
Ha, J., Kim, D., and Kim, M. (2022). “Assessing severity of road cracks using deep learning-based

segmentation and detection.” The Journal of Supercomputing, 78(16), 17721–17735.

Halder, S. and Afsari, K. (2023). “Robots in Inspection and Monitoring of Buildings and Infras-

tructure: A Systematic Review.” Applied Sciences, 13(4), 2304.

Han, C., Yang, H., and Yang, Y. (2024). “Enhancing pixel-level crack segmentation with visual

mamba and convolutional networks.” Automation in Construction, 168, 105770.

Hildebrand, T. and Rüegsegger, P. (1997). “A new method for the model-independent assessment

of thickness in three-dimensional images.” Journal of Microscopy, 185(1), 67–75.

Iraniparast, M., Ranjbar, S., Rahai, M., and Moghadas Nejad, F. (2023). “Surface concrete cracks

detection and segmentation using transfer learning and multi-resolution image processing.”
Structures, 54, 386–398.

Jahanshahi, M. R. and Masri, S. F. (2013). “A new methodology for non-contact accurate crack

width measurement through photogrammetry for automated structural safety evaluation.” Smart
Materials and Structures, 22(3), 035019.

Kang, D., Benipal, S. S., Gopal, D. L., and Cha, Y.-J. (2020). “Hybrid pixel-level concrete crack

segmentation and quantification across complex backgrounds using deep learning.” Automation
in Construction, 118, 103291.

Kim, H., Lee, J., Ahn, E., Cho, S., Shin, M., and Sim, S.-H. (2017). “Concrete Crack Identification

Using a UAV Incorporating Hybrid Image Processing.” Sensors, 17(9), 2052.

Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolland, C., Gustafson, L., Xiao, T., Whitehead, S.,

Berg, A. C., Lo, W.-Y., Dollár, P., and Girshick, R. (2023). “Segment anything.” Proceedings
of the IEEE/CVF International Conference on Computer Vision (ICCV), IEEE, 4015–4026
(October).

Lee, J. S., Hwang, S. H., Choi, I. Y., and Choi, Y. (2020). “Estimation of crack width based on

shape-sensitive kernels and semantic segmentation.” Structural Control and Health Monitoring,
27(4), e2504.

Lee, S. B., Lee, D. H., and Kim, J. (2026). “An exploratory study on imaging resolution, operational

parameters, and measurement uncertainty in UAV-based crack inspection.” Sensors, 26(3), 1031.

Lee, T.-C., Kashyap, R. L., and Chu, C.-N. (1994). “Building skeleton models via 3-D medial

surface/axis thinning algorithms.” CVGIP: Graphical Models and Image Processing, 56(6),
462–478.

Li, Y., Ma, R., Liu, H., and Cheng, G. (2023). “Real-time high-resolution neural network with

semantic guidance for crack segmentation.” Automation in Construction, 156, 105112.

Li, Z., Miao, Y., Torbaghan, M. E., Zhang, H., and Zhang, J. (2024a). “Semi-automatic crack width

measurement using an OrthoBoundary algorithm.” Automation in Construction, 158, 105251.

28
Rostami, October 14, 2026
```

## PDF Page 029

```text
Li, Z., Zhang, T., Miao, Y., Zhang, J., Torbaghan, M. E., He, Y., and Dai, J. (2024b). “Automated

quantification of crack length and width in asphalt pavements.” Computer-Aided Civil and
Infrastructure Engineering, 39(21), 3317–3336.

Lin, H., Huang, B., Ye, H., Chen, Q., Wang, Z., Li, S., Ma, J., Wan, X., Zou, J., and Liang, Y.

(2024). “Selecting Large Language Model to Fine-tune via Rectified Scaling Law.” Proceedings
of the 41st International Conference on Machine Learning, PMLR, 30080–30107 (July).

Liu, H., Miao, X., Mertz, C., Xu, C., and Kong, H. (2021). “CrackFormer: Transformer Network for

Fine-Grained Crack Detection.” 2021 IEEE/CVF International Conference on Computer Vision
(ICCV), 3763–3772 (October).

Luhmann, T., Robson, S., Kyle, S., and Boehm, J. (2020). Close-Range Photogrammetry and 3D

Imaging. De Gruyter, Berlin, Boston, 3rd edition.

Meijster, A., Roerdink, J. B. T. M., and Hesselink, W. H. (2000). “A general algorithm for computing

distance transforms in linear time.” Mathematical Morphology and Its Applications to Image
and Signal Processing, Vol. 18 of Computational Imaging and Vision, Springer, Boston, MA,
331–340.

Munawar, H. S., Hammad, A. W. A., Haddad, A., Soares, C. A. P., and Waller, S. T. (2021).

“Image-Based Crack Detection Methods: A Review.” Infrastructures, 6(8), 115.

Ni, F., Zhang, J., and Chen, Z. (2019). “Zernike-moment measurement of thin-crack width in images

enabled by dual-scale deep learning.” Computer-Aided Civil and Infrastructure Engineering,
34(5), 367–384.

Peng, X., Zhong, X., Zhao, C., Chen, A., and Zhang, T. (2021). “A UAV-based machine vision

method for bridge crack recognition and width quantification through hybrid feature learning.”
Construction and Building Materials, 299, 123896.

Ravi, N., Gabeur, V., Hu, Y.-T., Hu, R., Ryali, C., Ma, T., Khedr, H., Rädle, R., Rolland, C.,

Gustafson, L., Mintun, E., Pan, J., Alwala, K. V., Carion, N., Wu, C.-Y., Girshick, R., Dollár, P.,
and Feichtenhofer, C. (2025). “SAM 2: Segment anything in images and videos.” International
Conference on Learning Representations (ICLR).

Ronneberger, O., Fischer, P., and Brox, T. (2015). “U-Net: Convolutional Networks for Biomedical

Image Segmentation.” Medical Image Computing and Computer-Assisted Intervention – MICCAI
2015, N. Navab, J. Hornegger, W. M. Wells, and A. F. Frangi, eds., Cham, Springer International
Publishing, 234–241.

Rostami, G., Chen, P.-H., and Hosseini, M. S. (2026). “Segment any crack: Deep semantic

segmentation adaptation for crack detection.” Journal of Computing in Civil Engineering, 40(3),
04026020.

Ryali, C., Hu, Y.-T., Bolya, D., Wei, C., Fan, H., Huang, P.-Y., Aggarwal, V., Chowdhury, A., Pour-

saeed, O., Hoffman, J., Malik, J., Li, Y., and Feichtenhofer, C. (2023). “Hiera: A hierarchical

29
Rostami, October 14, 2026
```

## PDF Page 030

```text
vision transformer without the bells-and-whistles.” Proceedings of the 40th International Con-
ference on Machine Learning (ICML), Vol. 202 of Proceedings of Machine Learning Research,
PMLR, 29441–29454.

Shi, T. and Luo, H. (2025). “Deep learning for automated detection and classification of crack

severity level in concrete structures.” Construction and Building Materials, 472, 140793.

Tay, Y., Dehghani, M., Rao, J., Fedus, W., Abnar, S., Chung, H. W., Narang, S., Yogatama, D.,

Vaswani, A., and Metzler, D. (2022). “Scale efficiently: Insights from pretraining and finetuning
transformers.” International Conference on Learning Representations (ICLR).

Wang, W., Hu, W., Wang, W., Xu, X., Wang, M., Shi, Y., Qiu, S., and Tutumluer, E. (2021).

“Automated crack severity level detection and classification for ballastless track slab using deep
convolutional neural network.” Automation in Construction, 124, 103484.

Wang, W. and Su, C. (2022). “Automatic concrete crack segmentation model based on transformer.”

Automation in Construction, 139, 104275.

Xiang, C., Guo, J., Cao, R., and Deng, L. (2023).
“A crack-segmentation algorithm fusing
transformers and convolutional neural networks for complex detection scenarios.” Automation
in Construction, 152, 104894.

Xie, E., Wang, W., Yu, Z., Anandkumar, A., Alvarez, J. M., and Luo, P. (2021). “SegFormer:

Simple and Efficient Design for Semantic Segmentation with Transformers.” Advances in Neural
Information Processing Systems, Vol. 34, Curran Associates, Inc., 12077–12090.

Yang, X., Li, H., Yu, Y., Luo, X., Huang, T., and Yang, X. (2018). “Automatic Pixel-Level Crack

Detection and Measurement Using Fully Convolutional Network.” Computer-Aided Civil and
Infrastructure Engineering, 33(12), 1090–1109.

Zhang, C., Zou, Y., Wang, F., del Rey Castillo, E., Dimyadi, J., and Chen, L. (2022). “Towards fully

automated unmanned aerial vehicle-enabled bridge inspection: Where are we at?.” Construction
and Building Materials, 347, 128543.

Zhao, B., Tu, H., Wei, C., Mei, J., and Xie, C. (2024). “Tuning LayerNorm in attention: Towards

efficient multi-modal LLM finetuning.” International Conference on Learning Representations
(ICLR).

30
Rostami, October 14, 2026
```
