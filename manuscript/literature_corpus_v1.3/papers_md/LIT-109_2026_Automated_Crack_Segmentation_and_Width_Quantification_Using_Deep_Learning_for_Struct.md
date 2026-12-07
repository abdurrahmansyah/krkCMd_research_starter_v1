---
paper_id: "LIT-109"
original_filename: "2026 Automated Crack Segmentation and Width Quantification Using Deep Learning for Structural Health Monitoring of Reinforced Concrete Structures.pdf"
original_relative_path: "papers/2026 Automated Crack Segmentation and Width Quantification Using Deep Learning for Structural Health Monitoring of Reinforced Concrete Structures.pdf"
original_pdf_sha256: "4a4425ba9a4a90a03e2043e65d707509b04b189f372a77bb427b5894ccbf4cc5"
title: "Automated Crack Segmentation and Width Quantification Using Deep Learning for Structural Health Monitoring of Reinforced Concrete Structures"
authors: "H.M.P.B. Ariyaratne; U.G.U.P. Samarasekara; E.M.R. Ekanayake; J.A.S.C. Jayasinghe; U. Jayasinghe; A.J. Dammika"
year: 2026
journal_or_conference: "ENGINEER, The Institution of Engineers, Sri Lanka"
doi: "10.4038/engineer.v59i3.7760"
pdf_page_count: 13
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
ENGINEER - Vol. LIX, No. 03, pp. [1-13], 2026
© The Institution of Engineers, Sri Lanka

DOI: https://doi.org/10.4038/engineer.v59i3.7760

Automated Crack Segmentation and Width 
Quantification Using Deep Learning for Structural 
Health Monitoring of Reinforced Concrete Structures 

H.M.P.B. Ariyaratne, U.G.U.P. Samarasekara, E.M.R. Ekanayake,

J.A.S.C. Jayasinghe, U. Jayasinghe and A.J. Dammika 

Abstract: 
Accurate characterization of crack geometry is critical for assessing the durability and 
serviceability of Reinforced Concrete (RC) structures. Although Deep Learning (DL) has significantly 
improved automated crack segmentation, its effectiveness in supporting engineering measurements 
such as crack width remains insufficiently explored. This study proposes an integrated image-based 
comparative study combining semantic segmentation with quantitative crack width estimation. Four 
deep learning models, U-Net, Attention U-Net, DeepLabV3+, and YOLOv8-seg were evaluated using a 
dataset of 2000 annotated crack images under consistent training conditions. Segmentation performance 
was assessed using standard pixel-level metrics, while crack width predictions were validated against 
measurements obtained from laboratory-tested RC beams. Results show that encoder–decoder 
architectures achieve superior boundary delineation, leading to more reliable width estimation. U-Net 
and Attention U-Net demonstrated the best overall performance with an Intersection over Union (IoU) 
of 0.741 and 0.740, respectively. In contrast, YOLOv8-seg exhibited significantly lower segmentation 
accuracy and higher measurement error. The findings confirm that segmentation boundary precision 
plays a critical role in extracting accurate structural parameters, highlighting the suitability of encoder–
decoder models for vision-based Structural Health Monitoring (SHM) applications. 

Keywords: 
Computer Vision, Crack Width Measurement, Deep Learning, Reinforced Concrete 
Structures, Structural Health Monitoring (SHM) 

1.
Introduction

Structural Health Monitoring (SHM) plays a 
critical 
role 
in 
modern 
infrastructure 
management by enabling early detection of 
damage and supporting maintenance decision-
making. It improves structural safety, extends 
service life, and reduces lifecycle costs through 
continuous condition assessment [1, 2]. Among 
various 
deterioration 
mechanisms, 
surface 
cracking in Reinforced Concrete (RC) structures 
is one of the most significant indicators of 
structural 
distress, 
directly 
influencing 
durability and serviceability [3, 4]. In particular, 
crack width is a key engineering parameter used 
to 
evaluate 
structural 
performance 
and 
compliance with serviceability limits. 

Conventional crack inspection methods rely on 
manual 
visual 
assessment 
and 
handheld 
measurements. Although widely used, these 
approaches are labour-intensive, subjective, and 
prone to human error, leading to inconsistent 
and 
unreliable 
results 
in 
large-scale 
infrastructure systems [5, 6]. To address these 
limitations, vision-based approaches have been 
introduced. Advances in computer vision 
enabled inspection under varying states [7, 8].  

Eng. H.M.P.B. Ariyaratne, AMIE (Sri Lanka), B.Sc. Eng. 
(Hons)(Peradeniya), Department of Civil Engineering, 
Faculty of Engineering, University of Peradeniya. 
Email: e19027@eng.pdn.ac.lk 
ORICID ID: https://orcid.org/0009-0009-3003-8716 
Eng. U.G.U.P. Samarasekara, AMIE (Sri Lanka), B.Sc. 
Eng. (Hons)(Peradeniya), Department of Civil Engineering, 
Faculty of Engineering, University of Peradeniya. 
Email: e19343@eng.pdn.ac.lk 
ORICID ID: https://orcid.org/ 0009-0008-9339-6089 
Mr. E.M.R. Ekanayake, AMIE (Sri Lanka), B.Sc. Eng. 
(Hons) (Peradeniya), Department of Civil Engineering, 
Faculty of Engineering, University of Peradeniya.  
Email: ekanayakeravindra@gmail.com  
ORCID ID: https://orcid.org/0009-0008-4911-7679 
Eng. (Dr.) J.A.S.C. Jayasinghe, AMIE (Sri lanka), B.Sc. 
Eng. (Hons)(Peradeniya), M.Eng. (AIT), Ph.D. (Tokyo), 
Senior Lecturer, Department of Civil Engineering, Faculty of 
Engineering, University of Peradeniya  
Email: supunj@eng.pdn.ac.lk  
ORCID ID: http://orcid.org/0000-0003-1054-9358 
Eng. (Dr.) U. Jayasinghe, AMIE (Sri lanka), B.Sc. Eng. 
(Hons)(Moratuwa), M.Eng. (AIT), Ph.D. (Liverpool), Senior 
Lecturer, Department of Computer Engineering, Faculty of 
Engineering, University of Peradeniya  
Email: upuljm@eng.pdn.ac.lk 
ORCID ID: http://orcid.org/0000-0001-7671-9490 
Eng. (Dr.) A.J. Dammika, AMIE (Sri lanka), B.Sc. Eng. 
(Hons)(Peradeniya), M.Eng. (AIT), Ph.D. (Saitama), Senior 
Lecturer, Department of Civil Engineering, Faculty of 
Engineering, University of Peradeniya  
Email: dammikaaj@eng.pdn.ac.lk  
ORCID ID: http://orcid.org/0000-0002-2587-3743 

01

ENGINEER
01
```

## PDF Page 002

```text
2. 
Related Work 
 
2.1 
Deep 
Learning 
Based 
Crack 
Segmentation 
DL-based semantic segmentation has become 
the dominant approach for automated crack 
detection in RC structures. Encoder–decoder 
architectures, 
particularly 
U-Net, 
have 
demonstrated strong performance due to their 
ability to preserve spatial information and 
capture fine crack boundaries [15, 16]. Attention-
based extensions further enhance segmentation 
by focusing on relevant crack regions and 
suppressing 
background 
noise, 
improving 
performance for thin and low-contrast cracks 
[17, 18]. 
 
In parallel, DeepLabV3+ incorporates multi-
scale contextual information using atrous 
convolutions, enabling robust performance 
under 
varying 
crack 
sizes 
and 
complex 
backgrounds [19, 20]. However, studies indicate 
that multi-scale approaches may be less effective 
in preserving extremely fine crack boundaries 
compared to encoder–decoder models. 
 
Detection-oriented models such as YOLO have 
also been widely applied due to their real-time 
capabilities 
and 
efficiency 
in 
large-scale 
inspections [21, 22]. Nevertheless, their object-
level representation limits their ability to 
accurately 
segment 
thin 
crack 
structures, 
making them less suitable for precise geometric 
analysis. 
 
U-Net, Attention U-Net, DeepLabV3+, and 
YOLOv8-seg 
were 
selected 
because 
they 
represent 
widely 
used 
segmentation 
architectures with different approaches to 
feature extraction, contextual representation, 
and boundary localization. To ensure that the 
comparison reflected the intrinsic characteristics 
of 
each 
architecture, 
the 
models 
were 
implemented 
using 
their 
standard 
configurations 
without 
architectural 
modifications. Consequently, this study should 
be interpreted as a comparative benchmark of 
representative baseline segmentation models for 
crack width quantification rather than an 
investigation 
of 
architecture-specific 
optimizations. 
 
2.2 
Crack Width Estimation Methods 
Beyond crack detection, structural assessment 
requires accurate quantification of crack width. 
Image-based 
methods 
commonly 
employ 
skeletonization and pixel-distance measurement 
techniques to estimate crack width from 

Recent developments in Deep Learning (DL) 
have 
further 
enhanced 
crack 
detection 
performance 
by 
enabling 
robust 
feature 
extraction and improved segmentation accuracy 
compared to traditional methods [9, 10]. 
However, most existing studies primarily focus 
on pixel-level segmentation performance using 
metrics such as Intersection over Union (IoU) 
and Dice coefficient, with limited consideration 
of their impact on engineering parameters such 
as crack width. 
 
In practice, accurate crack width estimation 
depends 
strongly 
on 
the 
precision 
of 
segmentation 
boundaries. 
Even 
minor 
deviations in boundary representation can lead 
to significant measurement errors, particularly 
for narrow cracks [11, 12]. Although boundary-
aware loss functions and evaluation metrics, 
such as Boundary Loss and Hausdorff Distance-
based measures, have been proposed to improve 
boundary localization in segmentation tasks, the 
present study focuses on comparing the inherent 
performance of widely used segmentation 
architectures 
under 
a 
common 
training 
framework. Investigation of boundary-aware 
optimization strategies represents an important 
avenue for future work, particularly for 
applications involving geometric measurements 
derived from segmentation outputs. Despite 
this, there is a lack of systematic evaluations that 
link segmentation performance with crack 
width estimation accuracy across different DL 
architectures. 
 
To address this gap, this study presents a 
comparative evaluation of four DL models: U-
Net, 
Attention 
U-Net, 
DeepLabV3+, 
and 
YOLOv8-seg, for automated crack segmentation 
and crack width quantification in RC structures. 
By integrating segmentation metrics with 
engineering-oriented measurement evaluation, 
this study aims to provide a more reliable 
comparative study for vision-based SHM 
applications. Consequently, accurate detection 
and quantification of crack geometry, especially 
crack width, are essential for reliable condition 
assessment and maintenance decision-making 
[4, 13, 14].  
 
In this paper, the term “framework” refers to the 
crack segmentation and width quantification 
pipeline, whereas the term “comparative study” 
refers to the experimental evaluation and 
comparison of the selected DL segmentation 
models. 
 

ENGINEER
02

02
```

## PDF Page 003

```text
 

3. 
Comparative Study for Crack 
Width Estimation 
 
The comparative study integrates DL-based 
crack segmentation with quantitative crack 
width estimation for RC SHM. The comparative 
study consists of six sequential stages, dataset 
preparation, preprocessing, DL-based crack 
segmentation, fixed crack width computation, 
beam wise validation and model wise error 
comparison. Figure 1 shows the flow chart for 
the comparative study. 

segmented images. These approaches extract 
crack centerlines and compute perpendicular 
distances to determine width, often combined 
with calibration procedures to convert pixel 
measurements into physical units [23, 24]. 
 
Although these methods have demonstrated 
good accuracy, their reliability is highly 
dependent on the quality of the segmentation 
output. Variations in segmentation results 
directly 
affect 
geometric 
measurements, 
highlighting the need for accurate boundary 
representation in crack masks. 
 
2.3 
Segmentation Accuracy and Boundary 
Limitations 
Several studies have shown that segmentation 
accuracy alone is insufficient for reliable crack 
width estimation. In particular, boundary 
inaccuracies such as dilation or erosion, can 
significantly 
affect 
measurement 
results, 
especially for narrow cracks [25, 26]. This 
sensitivity arises because crack width estimation 
relies on precise localization of crack edges. 
 
Furthermore, conventional evaluation metrics 
such as IoU and Dice coefficient do not 
adequately capture boundary fidelity. These 
metrics are area-based and may overlook small 
boundary deviations, leading to overestimation 
of segmentation performance in applications 
requiring geometric precision [27, 28]. 
 
Crack segmentation also belongs to the broader 
class of thin object detection problems, which are 
inherently challenging due to class imbalance, 
low contrast, and structural irregularity. These 
factors further complicate accurate boundary 
detection and contribute to measurement 
uncertainty [29, 30]. 
 
2.4 
Problem Definition 
Despite significant progress in DL-based crack 
segmentation and measurement techniques, 
existing studies primarily focus on pixel-level 
performance without systematically evaluating 
their impact on engineering parameters such as 
crack width. Additionally, comparative studies 
across different architectures under consistent 
experimental 
conditions 
remain 
limited. 
Therefore, there is a need for an integrated 
evaluation that links segmentation performance 
with crack width estimation accuracy, enabling 
more reliable application of DL models in SHM. 
 
 

 
Figure 1 – Flow Chart of the Comparative Study 
 
Four 
segmentation 
architectures 
were 
implemented and compared under a controlled 
experimental 
protocol, 
namely, 
U-Net, 
Attention U-Net, DeepLabV3+, and YOLOv8-
seg. The comparative study aims to bridge pixel-
level semantic segmentation with crack width 
quantification, a key durability indicator in RC 
structures. 
 
3.1 
Dataset Preparation 
The dataset consists of 2000 annotated crack 
images of RC elements along with their mask 
images that were stored in a public repository 
[31]. Images were separated into three sets of 
1400, 200 and 400 images for training, testing 
and 
validation, 
respectively. 
The 
dataset 
contains crack images exhibiting a wide range of 
crack morphologies, including narrow and wide 
cracks, longitudinal and transverse cracks, as 
well as branching and irregular crack patterns. 
The images were collected from RC surfaces 
under varying lighting conditions, surface 
textures, 
and 
background 
characteristics, 
providing a diverse set of crack appearances for 
model training and evaluation. However, as all 
images originate from a single public repository, 
the dataset does not fully capture the complete 
variability 
of 
structural 
member 
types, 
environmental exposure conditions, and crack 
characteristics 
encountered 
in 
practice. 
Therefore, the results should be interpreted as a 

03

ENGINEER
03
```

## PDF Page 004

```text
Table 1 – Characteristics of RC Beams Used for Crack Width Validation 

 
Beam
Cross 
Section (mm)

Span 

Concrete 
Strength (MPa)

Reinforcement
Loading 
Configuration

Crack 

Type 
Beam 
1 
300 × 400 
1.5 
30 
2Ø12 bottom, 
2Ø10 top, Ø6 
@100 mm 

(m) 

Three-point 
bending 

Shear 

Beam 
2 
300 × 400 
1.5 
30 
2Ø12 bottom, 
2Ø10 top, Ø6 
@100 mm 

Three-point 
bending 

Shear 

Beam 
3 
200 × 200 
1.5 
30 
2Ø12 bottom, 
2Ø10 top, Ø6 
@100 mm 

 

comparative assessment of model performance 
under a common benchmark dataset, while 
further validation on additional datasets would 
be 
beneficial 
to 
evaluate 
broader 
generalisability. 
 
To provide engineering validation of the crack 
width estimation framework, three laboratory-
tested RC beams containing visible cracks were 
utilized. Beams 1 and 2 had cross-sectional 
dimensions of 300 mm × 400 mm and a span of 
1.5 m, while Beam 3 had a cross section of 200 
mm × 200 mm with the same span. All beams 
were simply supported and tested under a three-
point bending configuration. The beams were 
cast using 30 MPa concrete and reinforced with 
two Ø12 mm bottom longitudinal bars, two Ø10 
mm top longitudinal bars, and Ø6 mm stirrups 
spaced at 100 mm centres. Characteristics of RC 
beams used for crack width validation are 
shown in Table 1. A total of 17 cracks were 
considered for validation. Beams 1 and 2 
primarily exhibited shear cracks, whereas Beam 
3 exhibited flexural cracks. The measured crack 
widths ranged from 0.75 mm to 1.50 mm and 
were obtained using a crack gauge with a 
minimum graduation of 0.05 mm, which was 
considered the measurement resolution of the 
reference data. These measurements were used 
as the ground truth for evaluating the crack 
width estimation accuracy of the developed 
framework.  
It should be noted that the validation dataset 
consisted of a limited number of laboratory-
generated cracks. Therefore, while the results 
provide a reliable basis for comparative 
assessment of the segmentation models, further 
validation using a wider range of structural 
elements and field-acquired crack images would 
be beneficial to evaluate broader applicability. 
 

ENGINEER
04

04

Three-point 
bending 

Flexural

Accordingly, two levels of ground truth were 
defined: 
pixel-level 
crack 
masks 
and 
experimentally measured crack widths. This 
dual-ground-truth 
strategy 
enhances 
the 
reliability and robustness of the comparative 
study for structural assessment. 
 
3.2 
Preprocessing 
To ensure fair cross model comparison, all 
images were resized according to architecture 
constraints 512 × 512 for U-Net, Attention U-Net, 
DeepLabV3+ and 960 × 960 for YOLOv8-seg. 
After that pixel normalization was applied. 
Meanwhile data augmentation was applied 
identically across models to improve robustness 
and prevent bias. The augmentation pipeline 
was kept consistent to ensure methodological 
fairness in performance comparison. 
 
3.3 
Crack Segmentation Models 
All models were trained under comparable 
conditions 
with 
architecture-specific 
hyperparameters. U-Net, Attention U-Net, and 
DeepLabV3+ used an input size of 512 × 512, 
while YOLOv8-seg used 960 × 960 images to 
match its architecture. U-Net employed a 
standard encoder–decoder structure, Attention 
U-Net 
incorporated 
attention 
gates, 
DeepLabV3+ used a MobileNetV2 backbone, 
and YOLOv8-seg was based on a CSP/C2f 
backbone. 
 
For U-Net, Attention U-Net, and DeepLabV3+, 
training used a combined BCE +Dice loss 
(0.5/0.5) with the Adam optimizer, an initial 
learning 
rate 
of 
1 
× 
10⁻³, 
and 
a 
ReduceLROnPlateau 
scheduler. 
YOLOv8-seg 
used its native segmentation loss with Stochastic 
Gradient Descent (SGD), an initial learning rate 
of 1 × 10⁻², and a cosine learning-rate scheduler. 
All models were trained for 100 epochs. The 
batch size was 8 for U-Net, Attention U-Net, and 
```

[EXTRACTION_LIMITATION: physical PDF page 004: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 1

| Beam | Cross<br>Section (mm) | Span<br>(m) | Concrete<br>Strength (MPa) | Reinforcement | Loading<br>Configuration | Crack<br>Type |
| --- | --- | --- | --- | --- | --- | --- |
| Beam<br>1 | 300 × 400 | 1.5 | 30 | 2Ø12 bottom,<br>2Ø10 top, Ø6<br>@100 mm | Three-point<br>bending | Shear |
| Beam<br>2 | 300 × 400 | 1.5 | 30 | 2Ø12 bottom,<br>2Ø10 top, Ø6<br>@100 mm | Three-point<br>bending | Shear |
| Beam<br>3 | 200 × 200 | 1.5 | 30 | 2Ø12 bottom,<br>2Ø10 top, Ø6<br>@100 mm | Three-point<br>bending | Flexural |

## PDF Page 005

```text
 

DeepLabV3+, and 16 for YOLOv8-seg. He-
normal initialization was used for the encoder–
decoder models, while YOLOv8-seg utilized 
pretrained weights. 
It should be noted that YOLOv8-seg was trained 
using a higher input resolution (960 × 960) than 
the encoder–decoder architectures (512 × 512). 
This choice was not imposed by an architectural 
constraint, as YOLOv8-seg can operate at 
different image resolutions. Instead, the higher 
resolution was adopted to preserve fine crack 
features 
and 
to 
follow 
commonly 
used 
implementation 
practices 
for 
instance 
segmentation 
models. 
Nevertheless, 
the 
difference in input resolution represents an 
additional experimental variable and should be 
considered when interpreting the comparative 
results. Also, different initialization strategies 
were adopted according to the standard training 
practices associated with each architecture. U-
Net, Attention U-Net, and DeepLabV3+ were 
trained 
from 
scratch 
using 
He 
normal 
initialization, whereas YOLOv8-seg utilized 
pretrained weights. While transfer learning may 
provide advantages in convergence and feature 
extraction, the objective of this study was to 
compare the practical performance of commonly 
used crack segmentation models under their 
typical implementation settings. Nevertheless, 
the influence of initialization strategy should be 
considered when interpreting the results and 
represents 
a 
limitation 
of 
the 
present 
comparative study. 
 
3.4 
Crack Width Computation 
Following segmentation, predicted crack masks 
were processed using a fixed crack width 
computation algorithm to ensure consistency 
across models. Initially, morphological opening 
and closing operations were applied using a 5 × 
5 square structuring elements to remove isolated 
noise and fill small discontinuities within the 
crack masks. The cleaned binary masks were 
then 
skeletonized 
using 
the 
skimage.morphology.skeletonize algorithm to 
obtain a one-pixel-wide representation of the 
crack centreline. 
 
Crack widths were estimated by computing 
perpendicular distances from skeleton pixels to 
the corresponding crack boundaries. Sub-pixel 
interpolation was employed during distance 
estimation to improve measurement precision 
and reduce discretization errors associated with 
pixel-based calculations. The resulting pixel 
measurements were converted to physical units 
using calibration factors derived from the 
known dimensions of the tested RC beams. 

For images containing multiple cracks, each 
crack was identified and processed individually. 
The estimated width of each crack was 
compared directly with the corresponding crack 
gauge measurement, and the complete set of 
crack measurements was subsequently used to 
evaluate model performance. 
 
For laboratory validation, pixel-based crack 
width measurements were converted to physical 
units using beam-specific calibration factors 
derived from known beam dimensions. All 
validation images were captured at a resolution 
of 4032 × 3024 pixels using the same camera 
setup. Calibration was performed separately for 
each 
beam 
by 
relating 
known 
physical 
dimensions of the beam to their corresponding 
image dimensions. The resulting scale factors 
were 0.43 mm/pixel for Beam 1, 0.53 mm/pixel 
for Beam 2, and 0.48 mm/pixel for Beam 3. These 
calibration factors were used to convert 
estimated 
crack 
widths 
from 
pixels 
to 
millimetres before comparison with crack gauge 
measurements. 
 
3.5 
Evaluation Metrics 
 
3.5.1 
Segmentation metrics 
Pixel-level 
segmentation 
performance 
was 
evaluated using, IoU, Dice coefficient, precision, 
recall and accuracy. These metrics quantify 
overlap accuracy, detection completeness, and 
false-positive behaviour. Eqs. (01), (02), (03), (04) 
and (05) compute accuracy, precision, recall, IoU 
and Dice scores, where TP denotes true positive, 
FP denotes false positive, FN denotes false 
negative and TN denotes true negative. 
 

Accuracy    
 = 

Precision    
 = 

TP+TN
TP+TP+FP+FN 
…(1)

Recall          
 = 

TP
TP+FP 
…(2)

Dice Score  
 = 
TP
TP+0.5 (FP+FN) 
…(4)

TP
TP+FN 
…(3)

IoU              
 = 

TP
TP+FP+FN 
…(5)

 
3.5.2 Crack width estimation metric 
To assess structural level reliability, crack 
widths were aggregated beam wise, model 
predictions were compared against crack gauge 
measurements and comparison was performed 
using three metrics, namely, Root Mean Squared 
Error (RMSE), Mean Average Error (MAE) and 
Mean Relative Error (MRE): 
 

𝑀𝑀𝑀𝑀𝑀𝑀 
 =

�
�∑
∣𝑥𝑥�−𝑥𝑥��∣
�
�=�
 
…(6)

05

ENGINEER
05
```

[EXTRACTION_LIMITATION: physical PDF page 005: 8 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅 
 = �

�
��
(𝑥𝑥�−𝑥𝑥��)�
�
�=�
 
…(7)

MRE   
 
 =

1
n �

∣xi-x�i∣

xi ×100%
n

 
…(8)

i=1

 
This dual evaluation study ensures computer 
vision performance and structural engineering 
relevance. Such integration aligns with SHM 
objectives, where AI based inspection must 
produce meaningful parameters rather than 
pixel-only metrics. 
 
4. 
Comparative Study of Trained 
Models for Crack Segmentation 
 
4.1 
Segmentation Performance Evaluation 
Table 2 presents the quantitative segmentation 
performance 
of 
U-Net, 
Attention 
U-Net, 
DeepLabV3+, and YOLOv8-seg evaluated using 
IoU, dice coefficient, accuracy, precision, and 
recall. Figure 2 shows the segmentation 
performance metric comparison bar chart. 
 
Table 2 - Quantitative Segmentation Results of 
the Models 
 

Metric 
U - 
Net 

Attent
ion U-

DeepL
abV3+ 

YOL
Ov8-

seg 
IoU
0.741
0.740
0.718
0.388
Dice
0.850
0.850
0.836
0.559
Accuracy 
0.995 
0.995 
0.995 
0.909 
Precision 
0.893 
0.899 
0.894 
0.819 
Recall
0.848
0.828
0.830
0.508
 

Net 

1.2

1

0.8

Value

0.6

0.4

0.2

0

Performance Metrics

U - Net
Attention U-Net

DeepLabV3+
YOLOv8-seg

 
Figure 2 – Crack Segmentation Performance 
Metric Visualization Bar Chart 
 
Overall, encoder–decoder architectures (U-Net, 
Attention 
U-Net, 
and 
DeepLabV3+) 
significantly outperformed YOLOv8-seg across 
all evaluation metrics. U-Net achieved the 
highest IoU (0.741) and Dice coefficient (0.850), 
closely followed by Attention U-Net, while 

ENGINEER
06

06

DeepLabV3+ demonstrated slightly lower but 
competitive performance. In contrast, YOLOv8-
seg exhibited substantially lower segmentation 
quality, particularly in recall (0.508), indicating a 
limited ability to detect thin crack pixels. 
 
4.1.1 IoU and Dice behavior 
Although IoU and Dice are both overlap-based 
metrics, they exhibit different sensitivities to 
segmentation errors. In this study, U-Net and 
Attention U-Net produced nearly identical Dice 
scores 
(0.850), 
while 
showing 
marginal 
differences in IoU. This behaviour arises because 
the Dice coefficient is more sensitive to true 
positive predictions and less penalizing of small 
boundary mismatches compared to IoU. For thin 
crack structures, where the crack region 
occupies a very small proportion of the image, 
even minor boundary deviations can lead to 
noticeable changes in IoU while having limited 
influence on Dice. As a result, Dice values may 
appear similar across models despite differences 
in boundary precision. This highlights the 
importance of interpreting IoU and Dice jointly 
rather than relying on a single metric. Figure 3 
shows the IoU curves for the four models. 
 

0.8

0.7

0.6

0.5

IoU

0.4

0.3

U-Net

0.2

Attention U-Net

0.1

DeepLabV3+

YOLOv8-seg

0

1
8
15
22
29
36
43
50
57
64
71
78
85
92
99

 
Figure 3 - IoU Curves of the Four Models 

Epochs

 
 
4.1.2 Precision – Recall tradeoff 
The comparison of precision and recall provides 
insight into model behaviour in detecting crack 
pixels. 
U-Net, 
Attention 
U-Net, 
and 
DeepLabV3+ maintained a balanced trade-off 
between 
precision 
and 
recall, 
indicating 
consistent detection of crack regions with limited 
false positives. 
 
In contrast, YOLOv8-seg exhibited relatively 
high precision (0.819) but significantly lower 
recall (0.508). This indicates that while the model 
is conservative in predicting crack pixels 
(reducing false positives), it fails to detect a 
substantial portion of true crack regions, 
particularly thin and low-contrast cracks. Such 
behaviour is undesirable in structural inspection, 
```

[EXTRACTION_LIMITATION: physical PDF page 006: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 006: 13 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 2

| Metric | U -<br>Net | Attent<br>ion U-<br>Net | DeepL<br>abV3+ | YOL<br>Ov8-<br>seg |
| --- | --- | --- | --- | --- |
| IoU | 0.741 | 0.740 | 0.718 | 0.388 |
| Dice | 0.850 | 0.850 | 0.836 | 0.559 |
| Accuracy | 0.995 | 0.995 | 0.995 | 0.909 |
| Precision | 0.893 | 0.899 | 0.894 | 0.819 |
| Recall | 0.848 | 0.828 | 0.830 | 0.508 |

## PDF Page 007

```text
 

where missing critical defects can lead to unsafe 
assessments. The superior recall performance of 
encoder–decoder models can be attributed to 
their ability to preserve fine spatial details 
through skip connections, enabling detection of 
narrow and discontinuous crack patterns. 
 
4.1.3 Effect of class imbalance on accuracy 
All encoder–decoder models achieved very high 
accuracy values (~0.995), which may initially 
suggest near-perfect segmentation performance. 
However, this metric is strongly influenced by 
class imbalance in crack segmentation tasks. In 
typical crack images, the majority of pixels 
correspond to the background, while crack pixels 
constitute only a small fraction of the image. As 
a result, a model can achieve high accuracy by 
correctly classifying background pixels, even if 
crack detection performance is suboptimal. 
Therefore, accuracy alone is not a reliable 
indicator of segmentation quality in this context. 
This limitation is evident in YOLOv8-seg, which 
achieved a relatively high accuracy (0.909) 
despite poor recall and IoU performance. 
Consequently, evaluation of crack segmentation 
models must prioritize metrics such as IoU, Dice, 
and recall, which better reflect the ability to 
capture crack regions. 
 
4.1.4 Model wise performance interpretation 
The superior performance of U-Net and 
Attention U-Net can be attributed to their 
encoder–decoder 
architecture 
with 
skip 
connections, which effectively preserve spatial 
resolution and boundary detail. Attention U-Net 
further 
enhances 
feature 
selection 
by 
suppressing irrelevant background regions, 
although its performance gain over U-Net in this 
study is marginal. 
 
DeepLabV3+, which utilizes atrous convolutions 
and multi-scale feature extraction, demonstrated 
robust 
performance 
across 
varying 
crack 
patterns. However, slight boundary smoothing 
effects may reduce its effectiveness in capturing 
extremely thin cracks. YOLOv8-seg, designed 
primarily for object-level segmentation, is less 
suited 
for 
detecting 
filament-like 
crack 
structures. Its lower recall and IoU values 
indicate difficulty in capturing fine crack details, 
leading 
to 
fragmented 
or 
incomplete 
segmentation. 
 
4.1.5 Summary of segmentation performance 
The results demonstrate that encoder–decoder 
architectures are more effective for crack 
segmentation tasks requiring high boundary 
fidelity. 
While 
DeepLabV3+ 
provides 

competitive performance, U-Net and Attention 
U-Net remain as the most reliable models for 
accurately capturing thin crack structures. 
YOLOv8-seg, although efficient for object 
detection tasks, is not well-suited for pixel-level 
crack segmentation in structural applications. 
Table 3 shows qualitative segmentation results 
for the models. 
 
Table 3 - Qualitative Performance of Crack 
Segmentation 
Models 
for 
Selected 
Two 
Samples 
 

 
Sample 1 
Sample 2 
Actual 

Image 

Annotated 

Image 

U-Net 

Attention U-

Net 

DeepLabV3+

YOLOv8-seg

 
4.2 
Crack 
Width 
Quantification 
Performance 
Crack width quantification represents the most 
critical engineering output of the comparative 
study, as it directly influences durability 
assessment and serviceability evaluation of RC 
structures. While segmentation metrics provide 
an indication of pixel-level accuracy, the 
reliability of crack width estimation depends 
fundamentally on the fidelity of predicted crack 
boundaries. 
 
4.2.1 Overall width estimation performance 
Table 4 summarizes the crack width estimation 
performance of the evaluated models using 

07

ENGINEER
07
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 007: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 008

```text
4

U-Net

3.5

Attention U-Net

Predicted Crack Width (mm)

3

DeepLabV3+

YOLOv8-seg

2.5

2

1.5

1

0.5

0

0
0.5
1
1.5
2

Actual Crack Width (mm)

Figure 4 - Actual Crack Width vs Predicted Crack Width for the Four Trained Models 

MAE, RMSE, and MRE. Among the four models, 
U-Net achieved the lowest error across all 
metrics (MAE = 0.096 mm, RMSE = 0.104 mm, 
MRE = 7.08%), closely followed by Attention U-
Net with comparable accuracy. DeepLabV3+ 
demonstrated moderate performance, 
with 
slightly 
higher errors, 
while YOLOv8-seg 

exhibited significantly larger deviations, with 
MAE exceeding 1 mm and MRE reaching 73.81%. 
 
 
 
 
 

U-Net
Attention U-Net
DeepLabv3+
YOLOv8-seg

1.6

1.4

1.2

Crack Width Error (mm)

1

0.8

0.6

0.4

0.2

0

Segmentation Models

Figure 5 – Crack Width Error Boxplot for Crack Segmentation Models

ENGINEER
08

08
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

## PDF Page 009

```text
 

Table 4 - Summary of Crack Width Estimation 
Results 
 

Metric 
U - 
Net 

Atten

Deep
LabV

YOL
Ov8-

tion 
U-Net

seg
MAE 
(mm) 

3+

0.096 
0.100 
0.142 
1.010

RMSE 

0.104 
0.108 
0.149 
1.035

(mm) 

MRE 

7.08 
7.36 
10.41 
73.81

(%) 

 
These results indicate that encoder–decoder 
architectures are more effective in preserving the 
geometric characteristics of crack patterns, 
leading to more reliable width estimation. In 
contrast, 
detection-oriented 
segmentation 
models tend to produce coarser and less precise 
crack 
boundaries, 
which 
adversely 
affect 
measurement accuracy.  
 
Figure 4 illustrates the relationship between 
actual and predicted crack widths for all models. 
U-Net and Attention U-Net predictions closely 
align with the ideal agreement line, indicating 
consistent and unbiased estimation across a 
range of crack widths. DeepLabV3+ shows 
slightly 
increased 
dispersion, 
reflecting 
moderate variability in prediction accuracy. In 
contrast, YOLOv8-seg exhibits a clear tendency 
to overestimate crack widths, particularly for 
narrower cracks. 
 
This systematic overestimation observed in 
YOLOv8-seg suggests the presence of boundary 
dilation effects in the predicted segmentation 
masks. Since crack width computation is based 
on pixel-distance measurements between crack 
edges, even small boundary expansions can 
result in significant overestimation of physical 
width. Consequently, models that fail to 

accurately localize crack boundaries produce 
disproportionately large measurement errors. 
These findings highlight that segmentation 
quality must be evaluated not only in terms of 
region overlap but also in terms of boundary 
precision, as it directly governs the accuracy of 
engineering 
measurements. 
The 
observed 
discrepancies between models motivate a deeper 
investigation into how segmentation errors 
propagate into crack width estimation, which is 
discussed in section 4.2.2. 
 
4.2.2 Error propagation from segmentation to 
width estimation 
Crack width estimation is inherently sensitive to 
segmentation boundary accuracy. The width 
computation algorithm relies on pixel-wise 
distance measurements between crack edges; 
therefore, even small deviations in predicted 
boundaries can lead to amplified errors in 
physical width. 
 
A key observation from this study is that: 

 
Boundary dilation (over-segmentation) 
results in overestimation of crack width 
 
Boundary erosion (under-segmentation) 
leads to underestimation 
 
For example, a boundary expansion of just 1–2 
pixels can translate into significant physical error 
after pixel-to-millimetre calibration, particularly 
for narrow cracks. This explains the large 
discrepancy observed in YOLOv8-seg that can be 
seen in Figures 4 and 5, where relatively poor 
boundary 
localization 
resulted 
in 
disproportionately high width errors. Figure 5 
shows the crack width error distribution box plot 
for each model which also shows how the slight 
boundary 
expansion 
can 
translate 
into 
significant 
physical 
error 
after 
pixel-to-
millimeter calibration. 
 
 

Table 5 – Qualitative Performance of one of the Best Performing Model (U-Net) on the 
Tested Beams

Actual Image 
Mask Image 

Beam 1 

Beam 2 

Beam 3 

ENGINEER
09

09
```

[EXTRACTION_LIMITATION: physical PDF page 009: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 009: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

### Detected grid for Table 4

| Metric | U -<br>Net | Atten<br>tion<br>U-Net | Deep<br>LabV<br>3+ | YOL<br>Ov8-<br>seg |
| --- | --- | --- | --- | --- |
| MAE<br>(mm) | 0.096 | 0.100 | 0.142 | 1.010 |
| RMSE<br>(mm) | 0.104 | 0.108 | 0.149 | 1.035 |
| MRE<br>(%) | 7.08 | 7.36 | 10.41 | 73.81 |

## PDF Page 010

```text
In contrast, U-Net preserves fine spatial details 
through skip connections, enabling accurate 
edge 
localization 
and 
minimizing 
error 
propagation. These observations highlight that 
crack width estimation accuracy is strongly 
influenced by segmentation boundary quality, 
which is not fully captured by conventional 
overlap-based metrics. Therefore, a deeper 
examination 
of 
the 
relationship 
between 
segmentation performance and engineering 
accuracy is required. Table 5 visualizes the 
qualitative performance of one of the best 
performing models (U-Net) with the actual 
images and mask images of the beams. 
 
4.3 
Relationship Between Segmentation 
Quality and Width Estimation  
While segmentation performance is commonly 
evaluated using pixel-level metrics such as IoU 
and Dice coefficient, the results of this study 
demonstrate that these metrics alone are 
insufficient for assessing model suitability in 
structural engineering applications. Although 
such metrics quantify the degree of overlap 
between predicted and ground truth masks, they 
do not explicitly capture boundary accuracy, 
which is critical for geometric measurements 
such as crack width. 
 
A key observation from this study is that models 
with comparable IoU and Dice values can 
produce significantly different crack width 
estimation errors. For instance, DeepLabV3+ 
achieved segmentation performance close to that 
of U-Net, yet exhibited noticeably higher width 
estimation error. This discrepancy arises because 
IoU and Dice are area-based metrics that are 
relatively 
insensitive 
to 
small 
boundary 
deviations, particularly when crack regions 
occupy only a small fraction of the image. 
 
In 
contrast, 
crack 
width 
estimation 
is 
fundamentally 
a 
boundary-dependent 
measurement. The width computation process 
relies on accurate localization of crack edges, 
meaning that even minor boundary distortions; 
such as smoothing, dilation, or fragmentation, 
can lead to significant errors in estimated width. 
Therefore, models that achieve high overlap 
scores may still produce unreliable engineering 
outputs if boundary precision is not preserved. 
This limitation is further highlighted by the 
performance of YOLOv8-seg. Despite achieving 
moderate segmentation metrics, the model 
produced substantial errors in crack width 
estimation due to its inability to accurately 
capture thin, filament-like crack structures. 
Detection-oriented 
segmentation 
tends 
to 

prioritize region-level representation over fine 
edge 
delineation, 
leading 
to 
boundary 
inaccuracies that are not adequately penalized by 
IoU or Dice metrics. 
 
These findings demonstrate that segmentation 
evaluation for SHM applications must extend 
beyond conventional computer vision metrics. 
Specifically, 
boundary 
fidelity 
should 
be 
considered a primary criterion when models are 
intended for geometric quantification tasks. The 
results 
confirm 
that 
pixel-level 
boundary 
accuracy, rather than overall region overlap, is 
the dominant factor governing the reliability of 
crack width estimation. For SHM applications, 
where crack width is directly linked to 
serviceability and durability considerations, 
segmentation models must prioritize boundary 
accuracy over detection speed. 
 
4.4 
Implications for SHM  
From a structural engineering perspective, crack 
width is a critical parameter in serviceability 
limit state assessment and durability evaluation. 
Typical allowable crack widths in RC structures 
are in the range of 0.2–0.3 mm; therefore, even 
relatively 
small 
measurement 
errors 
can 
significantly 
influence 
maintenance 
and 
rehabilitation decisions. 
 
The results indicate that U-Net and Attention U-
Net provide sufficient accuracy for practical 
SHM applications, delivering reliable width 
estimations 
within 
acceptable 
engineering 
tolerances. DeepLabV3+ demonstrates moderate 
performance and may be suitable for general 
monitoring purposes; however, its higher error 
levels 
warrant 
caution 
when 
precise 
quantification is required. In contrast, YOLOv8-
seg exhibits substantial inaccuracies, with 
average errors exceeding 1 mm, rendering it 
unsuitable 
for 
quantitative 
crack 
width 
assessment. 
 
These 
observations 
reinforce 
that 
model 
selection for SHM applications should be driven 
by engineering accuracy requirements rather 
than solely by conventional computer vision 
metrics. While detection-oriented models such as 
YOLOv8 may be advantageous for rapid crack 
localization, they fail to provide the boundary 
precision 
necessary 
for reliable 
geometric 
measurements. Conversely, encoder–decoder 
architectures consistently demonstrate superior 
capability in preserving fine crack details, 
supporting their suitability for automated crack 
monitoring systems. 
 

ENGINEER
10

10
```

## PDF Page 011

```text
 

The 
observed 
crack 
width 
estimation 
performance is consistent with the segmentation 
results discussed previously. Models 
that 
achieved superior boundary localization and 
mask quality also produced more accurate crack 
width 
measurements, 
highlighting 
the 
importance 
of 
precise 
segmentation 
for 
subsequent geometric quantification tasks [9, 
32]. 
 
5. 
Conclusions 
 
This study presented a comparative evaluation 
of four DL architectures; U-Net, Attention U-Net, 
DeepLabV3+, and YOLOv8-seg, for automated 
crack 
segmentation 
and 
crack 
width 
quantification in RC structures. A unified dataset 
and 
dual 
evaluation 
comparative 
study 
integrating segmentation metrics and crack 
width estimation errors enabled assessment of 
both 
computer 
vision 
performance 
and 
structural engineering relevance. 
 
The results demonstrate that encoder–decoder 
architectures significantly outperform detection-
oriented models for micro-crack analysis. U-Net 
and Attention U-Net achieved the best overall 
performance, 
delivering 
the 
highest 
segmentation accuracy and the lowest crack 
width estimation error. DeepLabV3+ showed 
competitive segmentation capability but slightly 
reduced accuracy in crack width estimation. In 
contrast, YOLOv8-seg exhibited substantially 
lower segmentation performance and high 
measurement error, indicating its limitations for 
precise crack quantification. 
 
A key finding is the strong dependence of crack 
width estimation accuracy on segmentation 
boundary fidelity. Conventional overlap-based 
metrics such as IoU and Dice were found 
insufficient to evaluate model suitability for 
structural applications, as small boundary 
deviations can lead to significant errors in 
geometric 
measurements. 
This 
highlights 
boundary precision as the governing factor in 
reliable vision-based crack quantification. 
 
From 
a 
SHM 
perspective, 
U-Net–based 
architectures provide a robust and reliable 
segmentation for automated crack assessment, 
supporting engineering decision-making in 
durability 
and 
serviceability 
evaluations. 
Detection-oriented models may still be suitable 
for rapid localization tasks but are not 
appropriate for quantitative analysis. 
 
Overall, this study establishes an integrated 

comparative 
study 
linking 
segmentation 
performance with engineering measurement 
accuracy and demonstrates the importance of 
boundary-preserving DL models for practical 
vision-based SHM applications. 
 
 
References 
 
1. 
Giordano, P. F., Quqa S. and Limongelli M. P., 
2023. The Value of Monitoring a Structural 
Health Monitoring System. Structural Safety, 
100(7):102280. 
https://doi.org/10.1016/j.strusafe.2022.102280. 
 
2. 
Razak, A.H.A., Abdullah, N. S., Al Junid, S. A. 
M., Halim, A. K., Idros M. F. M., Osman F. M. and 
Nazamuddin, 
F., 
2022. 
Structural 
Crack 
Detection System using Internet of Things (IoT) 
for Structural Health Monitoring (SHM): A 
Review. 
Kejuruteraan, 
34(6), 
pp.983–998. 
https://doi.org/10.17576/jkukm-2022-34(6)-01. 
 
3. 
Rosse, V., Barbosa, M.T. and Bareiro, W.G., 2022. 
Durability of Reinforced Concrete Structures: 
Comparative 
Study 
between 
Normative 
Prescriptions about Crack Control.  Civil 
Engineering and Architecture, 16, pp.13–23. 
 
4. 
Basteskår, M., Engen, M., Kanstad, T. and Fosså, 
K.T., 2019. A Review of Literature and Code 
Requirements for Crack Width Limitations for 
Design of Concrete Structures in Serviceability 
Limit States. Structural Concrete, 20(2), pp.678–
688. https://doi.org/10.1002/suco.201800183. 
 
5. 
Koch, C., Paal S. G., Rashidi, A., Zhu, Z., Konig, 
M., and Brilakis, I., 2014. Achievements and 
Challenges in Machine Vision-Based Inspection 
of Large Concrete Structures. Advances in 
Structural 
Engineering, 
17(3), 
pp.196–210. 
https://doi.org/10.1260/1369-4332.17.3.303. 
 
6. 
Mohan, A. and Poobal, S., 2017. Crack Detection 
using Image Processing: A Critical Review and 
Analysis. Alexandria Engineering Journal, 57(2), 
pp.787–798. 
https://doi.org/10.1016/j.aej.2017.01.020. 
 
7. 
Yeum, C.M. and Dyke, S.J., 2015. Vision-Based 
Automated 
Crack 
Detection 
for 
Bridge 
Inspection. 
Computer-Aided 
Civil 
and 
Infrastructure Engineering, 30(10), pp.759–770. 
https://doi.org/10.1111/mice.12141. 
 
8. 
Dong, C. and Catbas, F.N., 2020. A Review of 
Computer 
Vision–Based 
Structural 
Health 
Monitoring at Local and Global Levels. Structural 
Health 
Monitoring, 
20(2), 
pp.692–743. 
https://doi.org/10.1177/1475921720935585. 
 
9. 
Cha, Y.J., Choi, W. and Büyüköztürk, O., 2017. 
Deep Learning-Based Crack Damage Detection 
using 
Convolutional 
Neural 
Networks. 
Computer-Aided 
Civil 
and 
Infrastructure 

11

ENGINEER
11
```

## PDF Page 012

```text
Engineering, 
32(5), 
pp.361–378. 
https://doi.org/10.1111/mice.12263. 
 
10. 
Dorafshan, S., Thomas, R.J. and Maguire, M., 
2018. Comparison of Deep Convolutional Neural 
Networks and Edge Detectors for Image-Based 
Crack Detection in Concrete. Construction and 
Building 
Materials, 
186, 
pp.1031–1045. 
https://doi.org/10.1016/j.conbuildmat.2018.08.
011. 
 
11. 
Nyathi, M., Bai, J. and Wilson, I., 2024. Deep 
Learning for Concrete Crack Detection and 
Measurement. 
Metrology, 
4(1), 
66-81; 
https://doi.org/10.3390/metrology4010005. 
 
12. 
Mohamed, N., Oubelaid, A., Ghosh, A., Mohit, 
B., and Barik, R. K., 2023. Leveraging CPU 
Utilization Metrics and Zero Trust Architecture 
for APT Detection. IEEE 3rd International 
Conference on Applied Electromagnetics, Signal 
Processing, 
& 
Communication 
(AESPC), 
https://doi.org/10.1109/AESPC59761.2023.103
90161. 
 
13. 
Srinivasan, S. and Sagari, S., 2020. Effect of 
Microcracking on Strength and Durability of 
Low Water-to-Cement Ratio Concretes. UT 
Electronic 
Thesis 
and 
Dissertations, 
http://dx.doi.org/10.26153/tsw/10057. 
 
14. 
Sýkora, M., Holický, M. and Marková, J., 2018. 
Towards Optimum Design for Crack Width 
Limit 
States: 
The 
Need 
for 
Further 
Developments. High Performance and Optimum 
Design 
of 
Structures, 
175, 
pp.133–142. 
http://doi.org/10.2495/HPSM180141. 
 
15. 
Hadinata, P., Simanta, D., Eddy, L. and Nagai, 
K., 2021. Crack Detection on Concrete Surfaces 
Using Deep Encoder-Decoder Convolutional 
Neural Network: A Comparison Study Between 
U-Net and DeepLabV3+. Civil Engineering Forum, 
7(3). https://doi.org/10.22146/jcef.65288. 
 
16. 
Ji, J., Wu, L., Chen, Z., Yu, J., Lin, P. and Cheng, 
S., 2018. Automated Pixel-Level Surface Crack 
Detection Using U-Net. In: Kaenampornpan, M., 
Malaka, R., Nguyen, D., Schwind, N. (eds) Multi-
disciplinary Trends in Artificial Intelligence. 
MIWAI 2018. Lecture Notes in Computer Science(), 
11248. 
Springer, 
Cham. 
https://doi.org/10.1007/978-3-030-03014-8_6. 
 
17. 
Cui, X., Wang, Q., Dai, J., Xue, Y. and Duan, Y., 
2021. Intelligent Crack Detection Based on 
Attention Mechanism in Convolution Neural 
Network. Advances in Structural Engineering, 
24(9). 
https://doi.org/10.1177/1369433220986638. 
 
18. 
Gong, H., Tao, J., Luo, X. and Wang, F., 2025. A 
Multi-Resolution Attention U-Net for Pavement 
Distress 
Segmentation 
in 
3D 
Images: 
Architecture 
and 
Data-Driven 
Insights. 

Mathematics 
2025, 
13(17), 
2752; 
https://doi.org/10.3390/math13172752. 
 
19. 
Sun, X., Xie, Y., Jiang, L., Cao, Y. and Liu, B., 2022. 
DMA-Net: DeepLab With Multi-Scale Attention 
for 
Pavement 
Crack 
Segmentation. 
IEEE 
Transactions on Intelligent Transportation Systems, 
23, 
pp. 
18392-18403, 
Oct. 
2022, 
doi: 
10.1109/TITS.2022.3158670. 
 
20. 
Lertrusdachakul, 
T., 
and 
Leni, 
P., 
2025. 
Comparison of DeepLab v3+ Base Networks for 
Crack 
Segmentation 
Under 
Limited 
Computational Resources. Science, Engineering 
and 
Health 
Studies, 
19, 
25020009. 
https://doi.org/10.69598/sehs.19.25020009. 
 
21. 
Sohaib, M., Jamil, S. and Kim, J., 2024. An 
Ensemble Approach for Robust Automated 
Crack Detection and Segmentation in Concrete 
Structures. 
Sensors 
2024, 
24(1), 
257; 
https://doi.org/10.3390/s24010257. 
 
22. 
Fan, Y., Li, Q., Chen, Y., Yao, Z., Sun, Y. and 
Zhang, W., 2026. DAH-YOLO: An Accurate and 
Efficient Model for Crack Detection in Complex 
Scenarios. 
Applied 
Sciences 
16(2), 
900; 
https://doi.org/10.3390/app16020900. 
 
23. 
Liang, Y., Meng, Q. and Jia, R., 2022. A Novel 
Image-based 
Measurement 
of 
Crack 
Characteristics with Tree Structure. WSEAS 
TRANSACTIONS on SIGNAL PROCESSING, 18, 
https://doi.org/10.37394/232014.2022.18.14. 
 
24. 
Nyathi, M., Bai, J. and Wilson, I., 2023. Concrete 
Crack Width Measurement Using a Laser Beam 
and Image Processing Algorithms. Appl. Sci. 
2023, 
13(8), 
4981; 
https://doi.org/10.3390/app13084981. 
 
25. 
Ma, K., Hao, M., Shang, W., Liu, J., Meng, J., Hu, 
Q., He, P. and Li, S., 2024. Study on the Influence 
of Label Image Accuracy on the Performance of 
Concrete Crack Segmentation Network Models. 
Sensors 
2024, 
24(4), 
1068; 
https://doi.org/10.3390/s24041068. 
 
26. 
Cho, H., Yoon, H. and Jung, J., 2018. Effects of the 
Ground Resolution and Thresholding on Crack 
Width Measurements. Sensors 2018, 18(8), 2644; 
https://doi.org/10.3390/s18082644. 
 
27. 
Bokhovkin, A. and Burnaev, E., 2019. Boundary 
Loss for Remote Sensing Imagery Semantic 
Segmentation. IEEE Transactions on Geoscience 
and 
Remote 
Sensing, 
57(7), 
pp.4842–4852. 
https://doi.org/10.1007/978-3-030-22808-8_38. 
 
28. 
Reinke, A., Eisenmann, M., Tizabi, M.D., Sudre, 
et al. (2021). Common Limitations of Image 
Processing Metrics: A Picture Story. ArXiv, 
abs/2104.05642.2021.  
 
 

ENGINEER
12

12
```

## PDF Page 013

```text
 

29. 
Jaffari, R., Hashmani, M. A., Carlos Reyes-
Aldasoro, C., Aziz, N. and Hussain Rizvi, S. S., 
2021. 
Deep 
Learning 
Object 
Detection 
Techniques for Thin Objects in Computer Vision: 
An Experimental Investigation. 7th International 
Conference on Control, Automation and Robotics 
(ICCAR), Singapore, 2021, pp. 295-302, doi: 
10.1109/ICCAR52225.2021.9463487. 
 
30. 
Zheng, S., Zhang, T., Zhuang, J., Wang, H. and 
Liu, 
J., 
2020. 
A 
Two-Stream 
Meticulous 
Processing 
Network 
for 
Retinal 
Vessel 
Segmentation. ArXiv, abs/2001.05829. 
 
31. 
Bianchi, E. and Hebdon, M., “Concrete Crack 
Conglomerate 
Dataset,” 
Available: 
https://data.lib.vt.edu/articles/dataset/Concre
te_Crack_Conglomerate_Dataset/16625056. 
 
32. 
Zhang, L., Yang, F., Zhang, Y.D., and Zhu, Y.J. 
“Road 
Crack 
Detection 
using 
Deep 
Convolutional Neural Network,” in Proc. Int. 
Conf. on Image Processing (ICIP), pp. 3708–3712, 
2016. 
https://doi.org/ 
10.1109/ICIP.2016.7533052. 
 
 
 
 

13

ENGINEER
13
```
