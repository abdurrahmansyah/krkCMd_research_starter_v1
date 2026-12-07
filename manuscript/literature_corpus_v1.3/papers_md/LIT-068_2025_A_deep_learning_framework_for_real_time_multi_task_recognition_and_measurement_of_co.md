---
paper_id: "LIT-068"
original_filename: "2025 A Deep Learning Framework for Real-Time Multi-Task Recognition and Measurement of Concrete Cracks.pdf"
original_relative_path: "papers/2025 A Deep Learning Framework for Real-Time Multi-Task Recognition and Measurement of Concrete Cracks.pdf"
original_pdf_sha256: "3f31c8360b02dd7bc5959f7e217a91c01ede8498a4efe467b2db222d5b6bd44b"
title: "A deep learning framework for real-time multi-task recognition and measurement of concrete cracks"
authors: "Xu, Gang and Zhang, Yingshui and Yue, Qingrui and Liu, Xiaogang"
year: 2025
journal_or_conference: "Advanced Engineering Informatics"
doi: "10.1016/j.aei.2025.103127"
pdf_page_count: 19
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Advanced Engineering Informatics 65 (2025) 103127 

Contents lists available at ScienceDirect

Advanced Engineering Informatics

journal homepage: www.elsevier.com/locate/aei

Full length article

A deep learning framework for real-time multi-task recognition and 
measurement of concrete cracks

Gang Xu a,b, Yingshui Zhang a, Qingrui Yue a,b, Xiaogang Liu a,*

a Research Institute of Urbanization and Urban Safety, School of Civil and Resource Engineering, University of Science and Technology Beijing, Beijing 100083, China
b College of Civil Engineering, Xi’an University of Architecture and Technology, Xi’an Shaanxi, 710055, China

A R T I C L E I N F O

A B S T R A C T

This study presents an innovative deep learning framework, YOLO-DL, for automatic multi-task recognition of 
concrete cracks. The framework integrates the You Only Look Once (YOLO) object detection algorithm with the 
encoder-decoder architecture of the DeepLabv3 + model, incorporating an attention mechanism and a cali­
bration module, resulting in three distinct branches for crack classification, localization detection, and semantic 
segmentation. The YOLO-DL model achieves a detection precision of 84.87 %, an mAP@0.5 of 83.55 %, and a 
mean intersection-over-union (mIoU) of 94.94 % for crack segmentation. The model’s segmentation inference 
time is significantly shorter than that of the DeepLabv3+, fully convolutional networks (FCN), U-Net, and SegNet 
models, making it suitable for real-time concrete crack recognition. The model effectively handles classification, 
detection, and segmentation tasks, demonstrating enhanced performance and robustness, particularly with the 
inclusion of the attention mechanism. Additionally, a novel crack width measurement method based on the local 
element grid method is presented, achieving sub-pixel precision. This method provides comprehensive crack 
width information, including the maximum width of each crack and its corresponding location, with a maximum 
relative error of less than 10 %. The findings highlight the model’s strong inference performance, robust 
generalization ability, and promising real-time crack recognition capabilities.

Keywords:
Deep Learning
YOLO-DL model
Concrete crack
Multi-task recognition
Crack width measurement

1. Introduction

Concrete structures are susceptible to various forms of damage under 
long-term load and environmental conditions, with cracks being a 
common manifestation. Currently, the detection of concrete cracks pri­
marily relies on manual visual inspection, occasionally assisted by tools 
such as tape measures and crack test instruments. Practical experience 
has demonstrated that this approach suffers from drawbacks including 
inaccurate measurements and low efficiency, thus failing to meet the 
engineering requirements for practical decision-making [1].

To address the shortcomings of these human-based methods, various 
vision-based techniques for recognizing concrete cracks have been 
proposed in recent years. Image processing techniques utilize features 
that humans can directly extract from crack images [2,3]. However, 
these methods are limited to features that can be summarized as specific 
rules, and these features are not universally applicable due to the 
random selection of parameters. Additionally, detection results can be 
significantly impacted by noise in the surrounding environment, as there 
is often debris around the cracks in actual engineering environments. 

* Corresponding author.
E-mail address: liuxiaogang@ustb.edu.cn (X. Liu). 

Nowadays, due to the success of deep learning in the field of computer 
vision, deep learning algorithms have been adopted to address difficult 
issues in infrastructure construction, operation, and maintenance [4], 
particularly in earthquake warning [5] and structural damage detection 
[6].

The most common approach for deep learning-based detection is the 
convolutional neural network (CNN), which learns and extracts crack 
characteristics from extensive datasets instead of relying on pre-defined 
features. This significantly expands the algorithm’s potential applica­
tions. Hsieh et al. [7] further classified deep learning algorithms into 
three types, including classification, object detection, and image seg­
mentation. Within object detection, there are two primary types of al­
gorithms: single-stage and two-stage neural networks. The former is 
mainly represented by the YOLO network series [8–11], while the latter 
is predominantly represented by the series of region convolutional 
neural network [12]. Recent research on crack detection using deep 
learning has focused on improving methods based on single-stage neural 
networks [13–15] and two-stage neural networks [16]. Single-stage 
networks, unlike two-stage networks, eliminate the need for 

https://doi.org/10.1016/j.aei.2025.103127
Received 17 August 2024; Received in revised form 3 January 2025; Accepted 8 January 2025  

Available online 17 January 2025 
1474-0346/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 1. Methodology framework of this study.

developing candidate regions, enabling direct object categorization and 
localization. This approach offers significant advantages in detection 
speed, although it generally has lower object identification accuracy 
compared to the two-stage approach [17]. Additionally, some re­
searchers have applied Transformer technology to the task of detecting 

concrete cracks [18,19]. However, compared to single-stage detection 
models, the inference speed of Transformer-based models is relatively 
slower.

However, pixel-level cracks cannot be extracted directly using clas­
sification or object detection methods. Since the introduction of fully 

2 
```

## PDF Page 003

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

convolutional networks (FCN) [20], segmentation algorithms have 
gradually been adopted for crack recognition. These algorithms can 
extract crack information from the original image at the pixel level 
without requiring additional digital image processing techniques. In the 
field of concrete crack recognition, image segmentation has recently 
become a research hotspot. Current research on crack segmentation 
mainly focuses on improving methods based on FCNs [21–26], Trans­
former technology [27–30], and Generative Adversarial Network (GAN) 
[31]. Although these methods have shown promising results, practical 
applications still face several challenges. Firstly, the diversity and 
quality of annotated datasets are insufficient [32]. Existing datasets are 
small in scale and have low variability among samples, making it diffi­
cult to fully represent various crack conditions in real environments. The 
annotation process also requires a significant amount of manpower and 
time, leading to inconsistent dataset quality. Secondly, the diversity of 
concrete crack features and the complexity of backgrounds pose signif­
icant challenges for the models. Crack shapes, widths, lengths, and di­
rections vary greatly, and images often contain background 
interferences such as lighting changes, shadows, and stains, which affect 
the segmentation performance. Especially for narrow cracks, the SAM 
segmentation vision models based on Transformer technology struggle 
to segment effectively [33]. Additionally, the current output of these 
segmentation models is a binary mask of the target object, which cannot 
achieve precise localization like object detection models.

Besides, most of the algorithms in the aforementioned studies are 
designed for specific tasks within crack recognition, such as object 
detection or segmentation, serving a single function. Although the 
technique presented in Mask RCNN [34] can handle dual-target tasks, it 
struggles to achieve real-time detection due to the addition of FCN to the 
two-stage neural network of Faster R-CNN, resulting in computational 
inefficiency. Furthermore, some researchers have also implemented 
crack recognition in two steps by simply combining a classification or 
object detection algorithm with a segmentation algorithm [35–38]. In 
the first step, a classification or object detection algorithm is applied to 
detect cracks in the input image. A classification model can determine 
whether the image contains a crack, while an object detection model can 
label cracks with rectangular bounding boxes. In the second step, cracks 
identified in the previous step are segmented at the pixel level using 
deep learning or digital image processing techniques. However, the two- 
step method is similarly plagued by the issue of missing detection. If the 
crack image is incorrectly identified by the classification or object 
detection algorithm in the first step, the second step will fail to segment 
properly. Furthermore, although the methods described above can 
detect cracks with high precision under various conditions, most of their 
inference speeds cannot exceed ten predictions per second due to the 
complexity and computational effort of these models.

Once a crack is identified, the next crucial task is to measure its width 
rapidly and accurately from the recognized crack masks. In recent years, 
numerous studies have focused on developing image-based methods for 
crack width measurement. These methods include: crack width based on 
the centerline plumb line [39,40], crack width derived from the mini­
mum distance to the edge line [37], local average crack width [41], and 
crack width estimation using grayscale intensity value [42]. Other ap­
proaches involve calculating crack width using the maximum inscribed 
circle [43], filter-based quantification algorithms [44], and ridge de­
tector algorithms [45]. However, these techniques encounter several 
issues when used for actual calculations. (i) Crack width calculation 
primarily relies on the entire pixel level. (ii) Traditional crack edge line 
and skeleton line algorithms, which are applied to calculate crack width, 
contain significant inaccuracies, especially at the abrupt and terminal 
edge areas of cracks. (iii) Some techniques require pre-processing steps, 
such as rotating the image, which adds complexity to the process.

To address these problems, this paper proposes an automatic multi- 
task recognition model for concrete cracks using an innovative deep 
learning framework. This framework includes crack classification, 
localization detection, segmentation, and quantification of crack width 

parameters. The proposed method can achieve real-time classification, 
detection, and segmentation of cracks with high precision, as well as 
rapid measurement of crack width, thus providing a comprehensive 
process from real-time multi-task identification of cracks to quantifica­
tion of crack width. The contributions of this paper are summarized as 
follows: (i) The integration of the YOLO network [46] with the encoder- 
decoder architecture of the DeepLabv3 + algorithm [47], an attention 
mechanism, and a calibration module has been enhanced to develop a 
real-time multi-task recognition model for detecting concrete cracks. (ii) 
The accuracy and speed of the proposed model are further optimized by 
varying the width and depth of the model channels. (iii) Based on the 
pixel-level inference results of crack images, a refined evaluation 
method is proposed, which quantifies the effectiveness of crack pixel- 
level segmentation by the row or column where the crack is located. 
(iv) A crack width measurement method using the local element grid 
method is proposed to quantify crack width parameters and provide 
detailed crack information.

2. Methodology

As shown in Fig. 1, the proposed framework consists of two primary 
modules: real-time multi-task crack recognition and crack width mea­
surement. Specifically, the framework incorporates the encoder and 
decoder modules of the DeepLabv3 + segmentation model, an attention 
mechanism, and a calibration module, enhancing the single-stage object 
detection algorithm YOLO network. This integration allows the model to 
classify cracks, detect their locations, and perform semantic segmenta­
tion in real-time. Furthermore, a crack width calculation method based 
on the local element grid method is proposed, which converts the binary 
mask of cracks output by the integrated model into specific crack width 
parameters and visually represents these measurements.

The specific implementation process is as follows: Firstly, the orig­
inal image is processed through the Backbone and Neck networks of the 
YOLO model to extract crack feature information. Next, an encoder- 
decoder architecture from the DeepLabv3 + model, enhanced with an 
attention mechanism, is introduced after the Neck network to enable 
segmentation. The crack feature information extracted by the Neck 
network is simultaneously fed into both the Detection Head network and 
the encoder-decoder architecture of the DeepLabv3 + model. Subse­
quently, the Detection Head network outputs crack classification and 
localization results, which are employed to produce crack object 
detection and localization maps, while the encoder-decoder architecture 
yields segmentation results. Finally, the calibration module is used to 
align the connected domain from the object detection and localization 
maps with the semantic segmentation output.

The basic principle of the calibration module is to match the 
bounding box information of the connected domains from the segmen­
tation module with the crack detection box information from the 
detection module. If the center coordinates and rectangular area of a 
connected domain closely match those of the localization map, it is 
identified as a crack; otherwise, it is considered noise and removed, 
retaining only the connected domains containing cracks. Through this 
process, the integrated algorithm achieves high-precision, real-time 
classification, detection, and segmentation of crack images in a multi- 
task integrated manner. Additionally, the crack width calculation 
method, based on the local element grid approach, converts the binary 
mask of cracks produced by the integrated model into specific crack 
width parameters and visualizes them. The method for measuring crack 
parameters will be detailed in Section 4.

3. Crack recognition

3.1. YOLO-DL structure

A search on Google Scholar for keywords related to YOLO series 
object detection reveals over 38,000 results associated with the YOLOv5 

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 2. Overall architecture of the YOLO-DL model.

Fig. 3. Structure of SPPF and C3.

Fig. 4. Encoder and decoder structures of the Segmentation Head network.

4 
```

## PDF Page 005

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 5. Encoder and decoder structures of the segmentation head network with attention mechanism.

model. This model has undergone multiple iterations, progressively 
enhancing its accuracy and performance. Consequently, YOLOv5 is 
considered a classic in the realm of single-stage object detection models, 
renowned for its efficiency and robustness [48]. To achieve real-time 
multi-task recognition of concrete cracks, this paper selects the 
YOLOv5 object detection model as the base model and integrates the 
encoder-decoder modules of the DeepLabv3 + segmentation model, an 
attention mechanism, and a calibration module to form a multi-task 
real-time crack recognition model. This integrated model establishes 
distinct branches for classification, localization detection, and segmen­
tation to accomplish tasks such as crack classification, localization 
detection, and segmentation. This enhanced model is referred to as the 
YOLO-DL model. The YOLO-DL model primarily consists of the Back­
bone network, Neck network, Detection Head network, Segmentation 
Head network, and calibration module. Fig. 2 depicts the overall ar­
chitecture of the YOLO-DL model, while Fig. 3 and Fig. 4 respectively 
illustrate the architecture of the Spatial Pyramid Pooling-Fast (SPPF), 
C3, and Segmentation Head networks. The following outlines the pri­
mary processes of the YOLO-DL model.

In the Backbone module, the Conv composite convolution, C3, and 
SPPF structures are primarily employed. Specifically, the C3 module 
splits the input into two channels. One channel undergoes further 
feature extraction through the Bottleneck structure and is then concat­
enated with the other channel. The Bottleneck applies 1 × 1 and 3 × 3 
convolutions sequentially, merging the extracted features with the input 
using residual connections to enhance feature extraction. This residual 
network design not only maintains a lightweight architecture but also 
improves the algorithm’s learning capacity. By integrating the Bottle­
neck architecture, the C3 module reduces computational demands, de­
creases memory usage, and effectively addresses the vanishing gradient 
problem. Unlike the Spatial Pyramid Pooling (SPP) [49] used in earlier 
versions, the SPPF [50] achieves partial multi-scale object fusion, 
significantly reducing computation time while preserving consistent 
computational outcomes.

In the Neck module, the architectures of the feature pyramid network 
(FPN) [51] and the path aggregation network (PAN) [52] are fused to 
enhance semantic representation across multi-scale feature layers. 
Typically, feature maps from deeper layers contain richer semantic in­
formation but provide less precise localization, while the opposite is true 
for shallower layers. FPN facilitates the transfer of semantic information 
from deeper to shallower feature maps, enhancing the overall semantic 

detail in the shallow layers. Conversely, PAN enables the transfer of 
localization information from shallower to deeper layers. This combi­
nation significantly improves the network’s feature fusion capability by 
allowing parameters to be merged from various backbone layers to 
different detection layers, thus enhancing both semantic representation 
and localization accuracy.

In the Detection Head module, the system can identify whether an 
object is recognizable and whether its class matches those predefined in 
the three feature layers corresponding to the previous three frames. This 
process outputs the classification results. Additionally, non-maximum 
suppression (NMS) and loss functions are applied to refine the final 
prediction boxes, from which the target detection results are derived.

In the Segmentation Head module, an encoder-decoder architecture 
from the DeepLabv3 + network is utilized to generate pixel-level seg­
mentation results. The crack features extracted from the FPN and PAN 
structures of YOLOv5 are passed to the encoder and decoder, respec­
tively. The encoder module primarily includes an Atrous Spatial Pyra­
mid Pooling (ASPP) module, which performs parallel atrous 
convolutions with various dilation rates and a global average pooling. 
Specifically, when the spatial resolution ratio between the input feature 
map and its output is 16, one 1 × 1 convolution and three 3 × 3 con­
volutions are executed with dilation rates of 1, 6, 12, and 18, respec­
tively. These dilation rates expand the receptive field and capture 
multiscale information from the input feature map. The five resulting 
features are then concatenated to fully integrate the multiscale infor­
mation. In the decoder module, the output features from the encoder are 
first bilinearly upsampled by a factor of 2, then concatenated with fea­
tures obtained from FPN using one 1 × 1 convolution and one 3 × 3 
convolution. Since the low-level features contain richer spatial infor­
mation, this fusion enhances segmentation accuracy. Subsequently, two 
3 × 3 convolutions and one 1 × 1 convolution are applied to refine the 
features, followed by a final bilinear upsampling by a factor of 6 to 
produce the output segmentation results.

Finally, the outputs from both the Detection Head and Segmentation 
Head are calibrated using the calibration module, the fundamental 
principles of which are thoroughly explained in Section 2. This module 
enhances the accuracy of the YOLO-DL model while effectively reducing 
noise and improving anti-interference performance.

The environment in which cracks are found is notably complex due 
to factors such as lighting variations and shadows. Additionally, cracks 
typically occupy a relatively small portion of the overall pixel area, 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

making it challenging for traditional CNN algorithms to accurately 
localize and segment crack regions of varying shapes. To address this 
issue, the attention refinement module (ARM) [53] is introduced in this 
study. ARM is a channel attention mechanism that utilizes global 
average pooling to capture global contextual information. It optimizes 
output features at a low computational cost by computing attention 
vectors. Consequently, the attention mechanism can also be incorpo­
rated into the decoder module of the Segmentation Head network to 
enhance model segmentation accuracy and computational efficiency. 
The architecture of the Segmentation Head with the attention mecha­
nism is depicted in Fig. 5.

3.2. Implementation details

3.2.1. Loss function
The loss function utilized in this paper consists of two primary 
components: one for classification and object detection, and the other 
for segmentation. The first component is further divided into three parts: 
(i) the bounding box loss function, (ii) the classification loss function, 
and (iii) the confidence loss function. The bounding box loss function 
measures the accuracy of the predicted size and location of the object. 
The classification loss function categorizes the object, with this study 
focusing on a single class of cracks. To improve the model’s stability 
during training, a label smoothing technique is applied, as described in 
Eq. (1). 

Labelsmooth = Label × (1 −α) + α
(1) 

where α represents the smoothing coefficient, whose value ranges from 
0 to 1, and it is set to 0.1 in this study.
The second loss function, used for image segmentation, is cross- 
entropy loss. Since crack pixels constitute only a small portion of the 
entire image, the training process is heavily influenced by the back­
ground pixels. To address this imbalance, a weighted average is incor­
porated into the pixel-level cross-entropy loss function. The weighted 
cross-entropy loss function Lwce is calculated as follows: 

Lwce = −1

∑
N

∑
2

wc × log
exp(yn,c)
∑2

×yʹ

n,c
(2) 

N ×

i=1exp(yn,i)

n=1

c=1

where y denotes the input, yʹ denotes the target, and w indicates the 
weight. N spans the minibatch dimension, which is set to 8 in this study.

3.2.2. Optimizer
The primary function of an optimizer in deep learning is to update 
the model’s trainable parameters and minimize the loss between pre­
dictions and targets during training. Stochastic gradient descent with 
momentum (SGDM) [54] has been widely used in various machine 
learning tasks due to its effectiveness. SGDM typically employs dynamic 
step sizes and momentum weights to improve convergence speed and 
stability. In this study, SGDM is used as the optimizer for training the 
model. The following equation describes the parameter update process 
using SGDM: 

θt = θt−1 −ηt × mt
(3) 

mt = ρ × mt−1 + ∇θL(θt−1)
(4) 

(

1 −
Tcur
Tmax

)0.9

+ ηmin
(5) 

ηt = (ηinitial −ηmin) ×

Table 1 
Number of images in the dataset.

Module
Total number
Training set
Validation set

Crack detection
13,688
13,216
472
Segmentation
2360
1888
472

where θt denotes the optimized parameter, ηt is the learning rate, and mt 
indicates the first moment of gradient. ρ represents momentum with a 
value of 0.9, and L(θt−1) is a loss function. ηinitial, ηmin, Tcur, and Tmax 
denote the initial learning rate, minimum learning rate during iteration, 
iterations of current epoch, and iterations of total epochs, respectively.

3.2.3. Evaluation metrics
To evaluate the performance of the trained model, precision (P), 
mean average precision (mAP), inference time, and frames per second 
(FPS) are used as evaluation metrics for crack detection. Additionally, 
inference time and mean intersection over union (mIoU) are employed 
to assess the performance of crack segmentation. The calculation process 
for each metric related to crack detection is provided by the following 
formulas: 

P =
TP
TP + FP
(6) 

mAP = 1

∑
k

∫1

0
PdR
(7) 

k

i=1

FPS = Nimg

(8) 

Ttol

R =
TP
TP + FN
(9) 

where P and R stand for the detection correctness and completeness of 
model, respectively. True positive (TP) refers to the amount of cracks 
that are correctly detected, false positive (FP) refers to the amount of 
backgrounds detected as cracks, false negative (FN) refers to the amount 
of cracks, and k represents the number of crack categories, which is set 
to 1 in this study. Nimg is the total number of image detection, and Ttol is 
the total time of image detection.

IoU is a crucial metric that must be calculated before determining the 
average precision. IoU measures the ratio between the area of overlap 
and the area of union of the predicted bounding box and the ground 
truth box. There are two types of mean average precision (mAP): (i) 
mAP@0.5, which represents the average mAP with an IoU threshold of 
0.5, and (ii) mAP@0.5:0.95, which calculates the average mAP across 
various IoU thresholds ranging from 0.5 to 0.95 in increments of 0.05. 
The detailed formulas for calculating crack segmentation metrics are as 
follows: 

mIoU =
1
k + 1

∑k

pii
∑k

(10) 

j=0pij + ∑k

i=0

j=0pji −pii

where pii indicates the number of pixels of class i that are predicted as 
class i, pij indicates the number of pixels of class i that are predicted as 
class j, and pji refers to equally well to pij symbol in the formula.

3.3. Dataset of concrete cracks

The crack dataset used in this paper consists of two parts: one for 
crack detection and the other for image segmentation. The dataset 
originates from photographs of concrete cracks collected by Xu et al. 
[32], containing 2,360 high-resolution images, each with a resolution of 
640 × 640 pixels and precise segmentation annotations. The dataset 
includes original annotation files, with annotation quality also quanti­
fied. The images feature various types of noise similar to cracks found in 
real engineering environments, such as spots, shadows, chromatic ab­
erration, and wires. The dataset is divided into training and test sets in 
an 8:2 ratio. Additionally, the segmentation images in the crack dataset 
are converted into object detection samples, and data augmentation 
techniques such as rotation, flipping, illumination adjustments, and 
noise introduction are applied to the training set to enhance the model’s 

6 
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 6. Schematic diagram of crack connected component labels.

generalization and robustness. The number of images in the dataset is 
detailed in Table 1.

4. Crack width measurement

The width of a concrete crack is a critical characteristic, significantly 
influencing the assessment of the crack’s severity and its impact on the 
structural safety of concrete. Section 3.1 demonstrates that the proposed 
model generates a binary mask of the crack image, with crack pixels 
marked as 1 and background pixels marked as 0. Inspired by the finite 
element method, this paper introduces a method for rapidly calculating 
crack width using the local element grid method, achieving sub-pixel 
accuracy. The calculation steps are as follows:

First, the connected component labeling function is used to mark 
each connected component in the binarized mask of the crack output 
from the integrated model. Labels are assigned sequentially from 

smallest to largest based on the top-left coordinates of the bounding box 
of each connected component, with label numbers i (where i = 1, 2,⋯,

N), as shown in Fig. 6. The basic principle of label assignment is to first 
assign based on the minimum value of the y-axis coordinates. If the y- 
axis coordinates are the same, then sort according to the minimum value 
of the x-axis coordinates. Second, a local element grid is divided for each 
labeled connected component, with grid numbers (i, j) (where j = 1, 2,⋯ 
, M), as shown in Fig. 7. The basic principle of grid division is to first 
perform a least-squares linear fit on all pixel coordinates within the 
connected component corresponding to the label. When the angle be­
tween the fitted line and the positive x-axis is between 45◦and 135◦, the 
bounding box of the connected component is divided into M rows and 1 
column; when the angle between the fitted line and the positive x-axis is 
less than 45◦or greater than 135◦, the bounding box of the connected 
component is divided into 1 row and M columns.

Next, the local coordinates (xʹ

ij, yʹ

ij) of the center point Pij within the 

crack element are calculated and transferred into the global coordinate 
(xij,yij). Similarly, the local coordinates of the edge points on both sides 
of the element are also transferred into the global coordinates. All pixel 
coordinates on the element edges are then interpolated using the bicubic 
spline interpolation method to achieve sub-pixel accuracy. Two straight 
lines are derived by fitting the sub-pixel coordinates on both element 
edges using the least squares method. Additionally, the slope kij of the 
fitted line is determined by fitting all pixels within the element using the 
least square method. The intersection points of the line passing through 
the element center point Pij with slope −1/kij and the two edge fitting 
lines are denoted as Aij and Bij, respectively. Subsequently, the crack 
width dij of the local element is defined as the Euclidean distance be­
tween Aij and Bij, as shown in Fig. 7. The specific calculation process is 
detailed in Equations (11) to (15). 

dij =
(xAij −xBij)2 + (yAij −yBij)2
√

× δ
(11) 

xAij = xij + kij × kAij × xA0 + kij × (yij −yA0)

kij × kAij + 1
(12) 

yAij = kAij × (xij −xA0) + kij × kAij × yij + yA0

kij × kAij + 1
(13) 

xBij = xij + kij × kBij × xB0 + kij × (yij −yB0)

kij × kBij + 1
(14) 

yBij = kBij × (xij −xB0) + kij × kBij × yij + yB0

kij × kBij + 1
(15) 

where (xAij, yAij) and (xBij, yBij) represent the coordinates of the 

Fig. 7. Diagram of the local element grid division and calculation method for the crack mask.

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 8. Procedure of crack width calculation.

8 
```

## PDF Page 009

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 2 
Comparison of evaluation metrics across different models.

Network
Evaluation metrics of crack detection
Evaluation metrics of crack 
segmentation

Average training time (h/ 
epoch)

P
mAP@0.5
mAP@0.5: 
0.95
Inference time 
(ms)

FPS (f/ 
s)

mIoU
Inference time 
(ms)

YOLOv5
0.824
0.83
0.689
4.9
156
−
−
0.070
DeepLabv3+ (Xception)
−
−
−
−
−
0.9058
3360
0.132
DeepLabv3+ (Mobilenetv2)
−
−
−
−
−
0.9438
3620
0.102
YOLO-DL 

0.8366
0.8406
0.6836
8.9
95
0.9490
74.6
0.185

(without attention 
mechanism)

FCN
−
−
−
−
−
0.85
5671
0.272
U-Net
−
−
−
−
−
0.93
5455
2.485
SegNet
−
−
−
−
−
0.92
5419
0.992
YOLO-DL
0.8487
0.8355
0.6761
9.1
93
0.9494
82.7
0.168

Note: Due to variations in convergence times across models during training, the total number of epochs differs. Consequently, the comparison is based on the average 
training time.

intersection points Aij and Bij, respectively. (xA0, yA0) and (xB0, yB0) 
denote the coordinates of any point on the two fitted edge straight lines. 
kAij and kBij indicate the slopes of the two fitted edge straight lines, 
respectively. The parameter δ is a calibration value that converts pixel 
units into physical information units. This value can be calculated using 
the object distance and the camera’s internal memory, or by converting 
the standard object dimensions on the surface of the measured structure.

Subsequently, all local element grids corresponding to each labeled 
connected component are traversed in sequence, and the crack width 
value at each grid position is calculated. The crack width value for each 
labeled connected component is denoted as Di, and the maximum crack 
width dimax and its specific location within each label can also be quickly 
obtained, as shown in Equations (16) and (17). Finally, the crack width 
in each local element grid is visualized using a contour plot where 
different colors represent different widths. Fig. 8 illustrates the overall 
process of crack width calculation. 

{

}

Di =

dij|(i, j), j = 1, 2, ⋯, M

(16) 

dimax = max(Di)
(17) 

5. Results and discussion

The Python 3.8 programming language is employed to implement 
the proposed algorithm. The runtime is measured using workstation 
equipped with a high-performance GPU (NVIDIA RTX A5000, 24 GB) 
and the PyTorch-1.11.0 framework. The training epoch is set to 400 to 
ensure the convergence of the model training.

5.1. Analysis of model training results

To validate the effectiveness of the proposed crack recognition 
method and the improved strategy introduced in this paper, a compar­
ative analysis of concrete crack recognition performance is conducted. 
Specifically, the proposed YOLO-DL model is compared with its version 
without attention mechanism in the segmentation head decoding mod­
ule, the YOLOv5 model, and the DeepLabv3 + models using Xception 
[55] and Mobilenetv2 [56] as backbone networks. Additionally, the 
analysis included comparisons with FCN [20], U-Net [57], and SegNet 
[58]. The results of these comparisons are summarized in Table 2.

As shown in Table 2, the YOLO-DL model demonstrates excellent 
performance in both object detection and semantic segmentation. It 
effectively detects and segments concrete cracks, satisfying the re­
quirements for real-time crack classification, localization, and semantic 
segmentation with millisecond-level inference times. Specifically, 
compared to the YOLOv5 model, the YOLO-DL model incurs a 4.2-milli­
second increase in inference time for object detection but achieves a 3 % 
improvement in accuracy. When compared to DeepLabv3 + models 
using Xception and Mobilenetv2 as backbone networks, as well as FCN, 
U-Net, and SegNet, the YOLO-DL model delivers superior segmentation 
accuracy and the shortest inference times, consistently within the 
millisecond range. Additionally, the YOLO-DL model outperforms its 
variant without the attention mechanism in the segmentation head 
decoding module, achieving better object detection and segmentation 
accuracy, albeit with a slight increase in inference time. The most 
notable benefit of the attention mechanism is its significant reduction in 

Fig. 9. Histogram of mIoU and inference time.

9 
```

[EXTRACTION_LIMITATION: physical PDF page 009: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Network | Evaluation metrics of crack detection |  |  |  | Evaluation metrics of crack |  | Average training time (h/ |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  | segmentation |  | epoch) |
|  | P | mAP@0.5 mAP@0.5: | Inference time | FPS (f/ | mIoU | Inference time |  |
|  |  | 0.95 | (ms) | s) |  | (ms) |  |
| YOLOv5 | 0.824 | 0.83 0.689 | 4.9 | 156 | − | − | 0.070 |
| DeepLabv3+ (Xception) | − | − − | − | − | 0.9058 | 3360 | 0.132 |
| DeepLabv3+ (Mobilenetv2) | − | − − | − | − | 0.9438 | 3620 | 0.102 |
| YOLO-DL | 0.8366 | 0.8406 0.6836 | 8.9 | 95 | 0.9490 | 74.6 | 0.185 |
| (without attention |  |  |  |  |  |  |  |
| mechanism) |  |  |  |  |  |  |  |
| FCN | − | − − | − | − | 0.85 | 5671 | 0.272 |
| U-Net | − | − − | − | − | 0.93 | 5455 | 2.485 |
| SegNet | − | − − | − | − | 0.92 | 5419 | 0.992 |
| YOLO-DL | 0.8487 | 0.8355 0.6761 | 9.1 | 93 | 0.9494 | 82.7 | 0.168 |

## PDF Page 010

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 3 
Visualization and comparison of crack detection results across different models (I).

Crack detection results across different models

DeepLabv3+

No.
Original image

YOLOv5

DeepLabv3+

YOLO-DL

(Xception)

1

2

3

4

5

6

average training time. By enabling the model to focus on more relevant 
features, the attention mechanism accelerates convergence during 
training, thereby reducing the overall training time.

Fig. 9 presents the comparative results of segmentation metrics and 
inference times for the YOLO-DL model, the YOLO-DL model without the 
attention mechanism in the segmentation head decoding module, 
DeepLabv3 + models, as well as FCN, U-Net, and SegNet. As shown in 

(Mobilenetv2)

Fig. 9, the YOLO-DL model achieves the highest mIoU. Additionally, the 
inference times for both the YOLO-DL model and the YOLO-DL model 
without the attention mechanism are significantly shorter, nearly two 
orders of magnitude less than those of the DeepLabv3 + models, FCN, U- 
Net, and SegNet. These results indicate that employing the YOLO algo­
rithm with a backbone network to extract crack features, followed by 
using the encoder-decoder architecture of the DeepLabv3 + model for 

10 


```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 4 
Visualization and comparison of crack detection results across different models (II).

Crack detection results across different models

No.
Original image

FCN
U-Net
SegNet
YOLO-DL

1

2

3

4

5

6

semantic segmentation, significantly enhances segmentation accuracy 
while reducing inference time. Moreover, the attention mechanism 
positively impacts crack segmentation, particularly by reducing training 
time. Due to the low percentage of crack pixels, the segmentation 
network requires more time to learn effective crack features. The 
attention mechanism helps by directing the network’s focus towards the 
crack pixels, thereby accelerating the learning process.

Table 3 and Table 4 provide a visual comparison of crack recognition 
results using the YOLO-DL integrated model and baseline models, 
including YOLOv5, and DeepLabv3 + with Xception and Mobilenetv2 as 
backbone networks, as well as FCN, U-Net, and SegNet. These results are 
based on images collected from real-world engineering projects. It is 
important to note that all the images displayed are photographs of 
cracks from various projects and are not part of the training dataset. 

11 


```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 011: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 10. Visualization and comparison of crack detection results between YOLO-DL model and YOLO-DL model without attention mechanism.

These images contain various background noises, such as uneven 
lighting conditions, debris resembling cracks, and holes. Additionally, 
they feature cracks of different pixel sizes, including fine, narrow, and 
wide cracks. The visualization results indicate that the YOLOv5 model 
can only provide crack classification and localization information. 
However, it incorrectly predicts a larger bounding box for the crack on 
the right side in image 1, falsely identifies the outer contour as a crack in 
image 3, and mistakenly recognizes holes as cracks in image 5. 
Furthermore, the DeepLabv3 + models with Xception and Mobilenetv2 
backbones only output segmentation results, lacking classification and 
localization information. Both DeepLabv3 + models show poor perfor­
mance in segmenting all images, with issues such as missing fine cracks 
and misclassifying holes and surface impurities as cracks. Similarly, 
FCN, U-Net, and SegNet also exhibit poor segmentation performance 
across all images, particularly for fine cracks and images with complex 
backgrounds. In contrast, the proposed YOLO-DL integrated model 
effectively classifies, detects, locates, and segments cracks in all images, 
providing comprehensive task information and significant recognition 
results.

Furthermore, to validate the benefit of incorporating the attention 
mechanism in the decoding module of the integrated model, the YOLO- 
DL model without the attention mechanism is employed to identify 
cracks in the images listed in Table 3. It is observed that half of these 
images result in missed detections and false detections, as illustrated in 
the visualization results in Fig. 10. For instance, in Image 1 (No.1), the 
model fails to detect cracks in the lower-left corner. In Image 2 (No.2), 
the rough background causes nearly all cracks to be missed. Addition­
ally, in Image 3 (No.3), the model mistakenly detects holes as cracks. 
These issues underscore the limitations of the model without the 
attention mechanism in accurately detecting and distinguishing cracks 
in challenging conditions. In contrast, the inclusion of the attention 
mechanism enables the model to focus on critical regions, resulting in 
significantly improved detection accuracy and robustness. Conse­
quently, the model exhibits fewer missed detections and false positives, 

Table 5 
Division list of model size.

ID
Model
Amplification factor 
of channel depth

Amplification factor 
of channel width

Parameter 
(M)

1
YOLO- 
DL

0.33
0.50
10.63
2
0.67
0.75
28.90
3
1.00
1.00
64.52
4
1.33
1.25
138.48

highlighting the effectiveness of the attention mechanism in enhancing 
overall performance.

5.2. Comparison of model size

In this paper, the channel depth and width of the YOLO-DL model are 
scaled in different proportions to investigate the trade-off between 
model accuracy and speed. The scaling factors are detailed in Table 5. 
The computational parameters for the scaled models are 10.63 M, 28.90 
M, 64.52 M, and 138.48 M, respectively.

Table 6 presents the evaluation results for the YOLO-DL model after 
training for 400 epochs. As shown in Table 6, the differences between 
the maximum and minimum values for the evaluation metrics P, 
mAP@0.5, mAP@0.5:0.95, and mIoU are 3.22 %, 1.13 %, 8.88 %, and 
0.36 %, respectively. These results indicate that variations in model size 
significantly impact the evaluation metrics for crack detection, while 
having a lesser effect on crack segmentation metrics. Since computa­
tional parameters correlate with model size scaling factors, the number 
of parameters is used as a variable instead of the scaling factor in the 
subsequent analysis for simplicity. Fig. 11 illustrates the evaluation 
metric curves for the YOLO-DL model. As depicted in Fig. 11, the eval­
uation metrics for crack detection increase rapidly with the number of 
parameters, particularly when the number is less than 64.52 M. In 
contrast, the metrics for crack segmentation show a more gradual in­
crease. When the parameter count exceeds 64.52 M, the evaluation 

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| ID | Model | Amplification factor<br>of channel depth | Amplification factor<br>of channel width | Parameter<br>(M) |
| --- | --- | --- | --- | --- |
| 1<br>2<br>3<br>4 | YOLO-<br>DL | 0.33<br>0.67<br>1.00<br>1.33 | 0.50<br>0.75<br>1.00<br>1.25 | 10.63<br>28.90<br>64.52<br>138.48 |

## PDF Page 013

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 6 
Comparison on evaluation metrics of different model sizes.

ID
Evaluation metrics of crack detection
Evaluation metrics of crack segmentation
Training time (h)

P
mAP@0.5
mAP@0.5: 0.95
Inference time (ms)
FPS (f/s)
mIoU
Inference time (s)

1
0.8222
0.8332
0.6263
6.1
130
0.9463
0.0671
56.951
2
0.8309
0.8426
0.6603
8.3
100
0.9483
0.0797
62.004
3
0.8487
0.8355
0.6761
9.1
93
0.9494
0.0827
67.033
4
0.8389
0.8374
0.6819
12.2
73
0.9497
0.0886
76.672

Fig. 11. Evaluation metrics of the model for different parameters.

Fig. 12. Inference time and FPS of crack detection for different parameters.

metrics for both crack detection and crack segmentation either stabilize 
or slightly decrease.

As shown in Fig. 12, the inference time for both crack detection and 
segmentation increases with the number of parameters, with a more 
pronounced increase observed in crack detection. However, the FPS for 
both tasks decreases as the number of parameters grows, with a more 
notable reduction seen in crack detection than in crack segmentation. 
The minimum FPS for crack detection and segmentation are at least 70f/ 
s and 10f/s, respectively. Additionally, as depicted in Fig. 13, the 
model’s training time increases linearly with the number of parameters.

In conclusion, the results demonstrate that larger model sizes 
generally yield better performance across all metrics, but at the cost of 
reduced inference speed. Balancing accuracy and speed, the YOLO-DL 

Fig. 13. Training time of the model for different parameters.

model achieves optimal performance when the amplification factors 
for channel depth and width are set to 1.00. Furthermore, the YOLO-DL 
model’s inference speeds for crack detection and segmentation are 93f/s 
and 12f/s, respectively, meeting the requirements for real-time crack 
recognition and monitoring.

5.3. A detailed analysis of the model inference results

In this section, five crack images with a resolution of 640 × 640 
pixels are selected for inference to evaluate the robustness of the pro­
posed model. These images possess the following characteristics: (i) 
cracks of varying widths, (ii) the presence of surface noises such as 
pockmarks and holes, and (iii) backgrounds that share the same color as 
the cracks. These characteristics closely resemble the actual conditions 
of concrete structures.

The inference results for the five crack images are shown in Table 7. 
These results demonstrate that the YOLO-DL model can perform real- 
time crack classification, detection, and pixel-level segmentation. Due 
to the narrow and irregular shapes of concrete cracks, it is crucial to 
quantify their width in practical engineering applications, making the 
segmentation of crack edges particularly important. Although the crack 
images shown in Table 7. are well segmented by the model, the seg­
mentation performance of the crack edge regions remains difficult to 
assess. Additionally, the mIoU metric is primarily suited for evaluating 
the overall segmentation performance of an entire image and is not 
effective for evaluating the segmentation quality of the crack edges 
specifically. To address this limitation, a refined evaluation method is 
employed in this paper to better quantify the crack segmentation per­
formance of the YOLO-DL model. This method evaluates the segmen­
tation accuracy row by row or column by column, providing a more 
detailed assessment of crack segmentation. It not only offers a clearer 
and more accurate evaluation of segmentation but also helps quickly 
pinpoint areas with frequent segmentation errors. Compared to the 
traditional mIoU metric, which may not adequately reflect errors in the 

13 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

| ID | Evaluation metrics of crack detection |  |  | Evaluation metrics of crack segmentation | Training time (h) |
| --- | --- | --- | --- | --- | --- |
|  | P mAP@0.5 mAP@0.5: 0.95 | Inference time (ms) | FPS (f/s) | mIoU Inference time (s) |  |
| 1 | 0.8222 0.8332 0.6263 | 6.1 | 130 | 0.9463 0.0671 | 56.951 |
| 2 | 0.8309 0.8426 0.6603 | 8.3 | 100 | 0.9483 0.0797 | 62.004 |
| 3 | 0.8487 0.8355 0.6761 | 9.1 | 93 | 0.9494 0.0827 | 67.033 |
| 4 | 0.8389 0.8374 0.6819 | 12.2 | 73 | 0.9497 0.0886 | 76.672 |

## PDF Page 014

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 7 
Inference results of the YOLO-DL model.

Ground truth of 

Ground truth of 

No.
Original image

Predicted results
Output results

segmentation

detection

1

2

3

4

5

crack edge regions, this refined method is more effective in assessing the 
precise segmentation of cracks, which is vital for tasks like crack width 
measurement and structural analysis. The detailed steps are as follows:

First, the connected component analysis method is used to extract 
pixel coordinates from the binary mask generated by the proposed 
model. Subsequently, a least squares linear fit is applied to all pixels 
within the mask. When the angle between the fitted line and the positive 
x-axis ranges from 45◦to 135◦, the entire row of pixels from the inferred 
binarization mask is compared with the corresponding row from the 
actual crack image. This comparison quickly determines whether the 
pixels in that row are accurately segmented. If the pixels are correctly 

segmented, the inference result for that row is considered unbiased. 
Conversely, if the pixels are incorrectly segmented, all column pixels 
within the row are further compared with the actual crack image’s 
binarization mask to ascertain the number of incorrectly segmented 
pixels. This process is repeated for each row containing the crack. A 
statistical metric is then used to quantify the pixel distribution of seg­
mentation errors across all rows. Additionally, the pixel distribution 
characteristics of segmentation errors within each row are visually 
represented using point density plots. When the angle between the fitted 
line and the positive x-axis is less than 45◦or greater than 135◦, the steps 
are adjusted to compare the columns where the crack is located.

14 


```

[EXTRACTION_LIMITATION: Table 7 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 015

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Table 8 
Quantitative results of crack segmentation error.

ID
Pixels of segmentation error for rows (px)
Number of rows corresponding to 
segmentation error

Number of rows corresponding to correct segmentation pixels

Interval
Mean value
Coefficient of variation
1 px
2 px
3 px
4 px

1
[0, 4]
0.99
0.83
253
127
20
1
173
2
[0, 4]
0.77
0.94
270
81
3
2
226
3
[0, 3]
0.95
0.82
303
126
17
−
194
4
[0, 4]
0.91
0.99
252
118
19
10
241
5
[0, 4]
1.04
0.86
289
120
36
7
188

Fig. 14. Pixel density maps of segmentation error.

15 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 8

| ID | Pixels of segmentation error for rows (px) | Number of rows corresponding to |  |  | Number of rows corresponding to correct segmentation pixels |
| --- | --- | --- | --- | --- | --- |
|  | Interval Mean value Coeffci ient of variation | segmentation error<br>1 px 2 px 3 px |  | 4 px |  |
| 1 | [0, 4] 0.99 0.83 | 253 | 127 20 | 1 | 173 |
| 2 | [0, 4] 0.77 0.94 | 270 | 81 3 | 2 | 226 |
| 3 | [0, 3] 0.95 0.82 | 303 | 126 17 | − | 194 |
| 4 | [0, 4] 0.91 0.99 | 252 | 118 19 | 10 | 241 |
| 5 | [0, 4] 1.04 0.86 | 289 | 120 36 | 7 | 188 |

## PDF Page 016

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 15. Distribution of crack width measuring points.

The statistical parameters primarily include the interval, mean value, 
coefficient of variation, and the number of rows corresponding to 
different segmentation error pixels. The upper and lower limits of the 
interval correspond to the minimum and maximum values of the number 
of pixels with segmentation errors in the rows containing the crack. The 
mean value represents the average number of pixels with segmentation 
errors across all rows, while the coefficient of variation measures the 
dispersion of these errors as a normalized measure. The number of rows 
with segmentation error pixels indicates the total number of rows con­
taining pixels with segmentation errors. Similarly, the number of rows 
with correct segmentation refers to the total number of rows where the 
segmentation error pixel count is 0.

As shown in Table 8, the upper limits of the segmentation error in­
terval are 4 pixels for four cracks and 3 pixels for one crack among the 
five crack images. The mean values of row segmentation errors for all 
cracks are around 1 pixel, and the coefficients of variation are similar, 
indicating that the YOLO-DL model exhibits good robustness. Further­
more, the total number of rows with correct segmentation exceeds 29 %, 
while more than 74 % of rows have segmentation errors within 1 pixel. 
The total number of rows with segmentation errors within 2 pixels ex­
ceeds 93 %, and the total number of rows with segmentation errors 
greater than 4 pixels is less than 2 %. Therefore, the YOLO-DL model 
demonstrates superior inference capability, validating the model’s 
ability to accurately extract crack features.

Fig. 14 shows the density maps of segmentation errors for the 
inference results of the five crack images. The results indicate that the 
row segmentation errors for the five cracks are predominantly distrib­
uted at 0 pixels, 1 pixel, and 2 pixels, with a higher concentration of 
errors at 1 pixel. Additionally, only a small percentage of row segmen­
tation errors occur at 4 pixels, primarily located at abrupt changes or the 
end edges of the crack curves.

Therefore, the YOLO-DL model is used to infer crack images with 
various features, and the inference results are evaluated using a refined 
evaluation method based on the row or column where the crack is 
located. This method provides an intuitive and accurate assessment of 
the inference quality for cracks and quickly identifies specific locations 
with significant segmentation errors. The results demonstrate that the 
YOLO-DL model delivers strong overall inference performance, robust 
generalization ability, and good robustness.

5.4. Crack width measurement

To verify the accuracy of the crack width calculation method pro­
posed in this paper, twelve measurement points are selected from two 

Table 9 
Results of the crack width and comparison with measured data (Unit: mm).

Crack 
number

Measured 
width

Calculated 
width

Error
Relative error 
(%)

1
0.88
0.855
−0.025
−2.84
2
0.79
0.865
0.075
9.49
3
0.71
0.766
0.056
7.89
4
0.71
0.719
0.009
1.27
5
0.49
0.521
0.031
6.33
6
0.44
0.477
0.037
8.41
7
0.31
0.322
0.012
3.87
8
1.24
1.243
0.003
0.24
9
1.06
1.055
−0.005
−0.47
10
1.06
1.019
−0.041
−3.87
11
0.82
0.877
0.067
8.27
12
0.80
0.755
−0.045
−5.63

crack images for verification, as shown in Fig. 15. The actual crack width 
at each measurement point is measured using a crack width meter, and 
these measurements are served as verification benchmarks. A camera is 
then used to photograph the concrete cracks from a distance of 500 mm 
in high-resolution mode. The pixel calibration value δ is calculated 
based on the measurements and calibration data obtained from the 
images. Using Equations (11) to (17), the crack width calculations 
derived from the proposed element method are presented in Table 9.

In this experiment, Table 9 shows that the maximum relative error in 
the crack width calculation is less than 10 %. In contrast, the maximum 
relative errors reported in references [37] and [40] are 14.57 % and 
35.40 %, respectively. Compared to the methods, the local element grid 
method proposed in this paper demonstrates superior accuracy in 
calculating crack widths. Fig. 16 also presents a crack width cloud dia­
gram, which visually displays the crack width for each part of the image.

6. Conclusions

This paper employs the single-stage object detection algorithm YOLO 
as the backbone network, integrating it with the encoder-decoder ar­
chitecture of the DeepLabv3 + model, an attention mechanism, and a 
calibration module. This combination establishes three distinct branches 
for crack classification, localization detection, and semantic segmenta­
tion. The resulting integrated model, YOLO-DL, enables real-time clas­
sification, localization detection, and semantic segmentation of cracks. 
Additionally, inspired by the finite element method, a crack width 
measurement method based on the local element grid method is pro­
posed, achieving sub-pixel precision. These research findings contribute 

16 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 9

| Crack<br>number | Measured<br>width | Calculated<br>width | Error | Relative error<br>(%) |
| --- | --- | --- | --- | --- |
| 1<br>2<br>3<br>4 | 0.88<br>0.79<br>0.71<br>0.71 | 0.855<br>0.865<br>0.766<br>0.719 | − 0.025<br>0.075<br>0.056<br>0.009 | − 2.84<br>9.49<br>7.89<br>1.27 |
| 5 | 0.49 | 0.521 | 0.031 | 6.33 |
| 6 | 0.44 | 0.477 | 0.037 | 8.41 |
| 7<br>8 | 0.31<br>1.24 | 0.322<br>1.243 | 0.012<br>0.003 | 3.87<br>0.24 |
| 9 | 1.06 | 1.055 | − 0.005 | − 0.47 |
| 10 | 1.06 | 1.019 | − 0.041 | − 3.87 |
| 11<br>12 | 0.82<br>0.80 | 0.877<br>0.755 | 0.067<br>− 0.045 | 8.27<br>− 5.63 |

## PDF Page 017

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

Fig. 16. Cloud map of crack width.

to a novel deep learning framework for the automatic multi-task 
recognition of concrete cracks. The main conclusions of this study are 
as follows: 

(1) The YOLO-DL model achieves a precision of 84.87 %, an 

mAP@0.5 of 83.55 % for crack detection, and an mIoU of 94.94 
% for crack segmentation. Its segmentation inference time is 
nearly two orders of magnitude faster than that of the Deep­
Labv3+, FCN, U-Net, and SegNet models, making it suitable for 
real-time concrete crack recognition. The visualization results 
demonstrate that, compared to the baseline models YOLOv5, 
DeepLabv3+, FCN, U-Net, and SegNet, the integrated YOLO-DL 
model effectively classifies, detects, locates, and segments 
cracks in all images, providing comprehensive task information 
and significantly improved recognition results. Additionally, the 
inclusion of the attention mechanism in the integrated model 
significantly enhances crack recognition performance and im­
proves robustness.
(2) Model size has a greater impact on the performance of crack 

detection than on crack segmentation. The minimum FPS for 
crack detection and segmentation are at least 70f/s and 10f/s, 
respectively. To achieve real-time crack recognition, an appro­
priately sized model can be selected based on the trade-off be­
tween performance and inference speed.
(3) The model’s inference results are validated using a refined eval­

uation method. This method not only provides an intuitive and 
accurate assessment of the inference quality for cracks but also 
quickly identifies the specific locations of cracks with significant 
segmentation errors. The mean row segmentation errors for the 
inference results are around 1 pixel, and more than 93 % of the 
rows have segmentation errors within 2 pixels. The inference 
results demonstrate that the proposed model exhibits strong 
overall inference performance, robust generalization ability, and 
good robustness.
(4) A crack width measurement algorithm based on the local element 

grid method is proposed to obtain quantitative measurements of 
crack width. This method can simultaneously provide the crack 
width at any position in the image, as well as the maximum width 
of each crack and its corresponding location. The proposed 
method has been validated at several measurement points, and 

the results indicate that the maximum relative error in the crack 
width calculation is less than 10 %.

It should be noted that the proposed model has some inherent limi­
tations. For instance, the inference time for crack segmentation is longer 
than that for crack detection, which may affect real-time performance in 
large-scale applications. Future work should focus on developing a more 
efficient network for the crack segmentation module. Additionally, the 
proposed network has the potential for expansion into other real-time 
applications beyond concrete defect detection, such as detecting struc­
tural damage in other materials, where speed and accuracy are critical. 
For such cases, future research could explore hybrid architectures that 
balance segmentation accuracy with real-time performance, along with 
integrating edge computing techniques for deployment in resource- 
constrained environments.

CRediT authorship contribution statement

Gang Xu: Writing – review & editing, Writing – original draft, 
Visualization, Software, Methodology, Investigation, Formal analysis, 
Data curation, Conceptualization. Yingshui Zhang: Visualization, 
Software, Investigation, Formal analysis, Data curation. Qingrui Yue: 
Supervision, Project administration, Methodology, Funding acquisition, 
Conceptualization. Xiaogang Liu: Writing – review & editing, Super­
vision, 
Methodology, 
Funding 
acquisition, 
Formal 
analysis, 
Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgments

This work was supported by the Major Program of National Natural 
Science Foundation of China (No. 52192663, 52192662).

Data availability

Data will be made available on request.

17 
```

## PDF Page 018

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

References

[1] Y.F. Liu, J.S. Fan, J.G. Nie, S.Y. Kong, Y. Qi, Review and prospect of digital-image- 

based crack detection of structure surface, Chin. Civil Eng. J. 54 (6) (2021) 79–98, 
https://doi.org/10.15951/j.tmgcxb.2021.06.008.
[2] F. Nayyeri, L. Hou, J. Zhou, H. Guan, Foreground-background separation technique 

for crack detection, Comput. Aided Civ. Inf. Eng. 34 (6) (2019) 457–470, https:// 
doi.org/10.1111/mice.12428.
[3] M.A.M. Khan, S.H. Kee, A.S.K. Pathan, A.A. Nahid, Image processing techniques for 

concrete crack detection: A scientometrics literature review, Remote Sens. (Basel) 
15 (9) (2023) 2400, https://doi.org/10.3390/rs15092400.
[4] G.B. Martins, J.P. Papa, H. Adeli, Deep learning techniques for recommender 

systems based on collaborative filtering, Expert Systems 37 (6) (2020) e12647, doi: 
10.1111/exsy.12647.
[5] H. Wang, L. Xu, X. Xie, G. Zhang, Improvement of the seismic resilience of regional 

buildings: A multi-objective prediction model for earthquake early warning, Soil 
Dyn. Earthq. Eng. 179 (2024) 108545, https://doi.org/10.1016/j. 
soildyn.2024.108545.
[6] J.A. Park, C.M. Yeum, T.D. Hrynyk, Learning-based image scale estimation using 

surface textures for quantitative visual inspection of regions-of-interest, Comput. 
Aided Civ. Inf. Eng. 36 (2) (2021) 227–241, https://doi.org/10.1111/mice.12613.
[7] Y.A. Hsieh, Y.J. Tsai, Machine learning for crack detection: Review and model 

performance comparison, J. Comput. Civ. Eng. 34 (5) (2020) 04020038, https:// 
doi.org/10.1061/(ASCE)CP.1943-5487.0000918.
[8] J. Redmon, S. Divvala, R. Girshick, A. Farhadi, You only Look once: Unified, real- 

time object detection, in, IEEE Conference on Computer Vision and Pattern 
Recognition (CVPR) 2016 (2016) 779–788, https://doi.org/10.48550/ 
arXiv.1506.02640.
[9] J. Redmon, A. Farhadi, YOLO9000: Better, faster, stronger, in: Proceedings of the 

IEEE Conference on Computer Vision and Pattern Recognition, 2017, pp. 7263- 
7271, doi: 10.48550/arXiv.1612.08242.
[10] J. Redmon, A. Farhadi, Yolov3: An incremental improvement, arXiv (2018), doi: 

10.48550/arXiv.1804.02767 preprint arXiv:1804.02767.
[11] A. Bochkovskiy, C.Y. Wang, H.Y.M. Liao, Yolov4: Optimal speed and accuracy of 

object detection, arXiv (2020), doi: 10.48550/arXiv.2004.10934 preprint arXiv: 
2004.10934.
[12] S. Ren, K. He, R. Girshick, J. Sun, Faster R-CNN: Towards real-time object detection 

with region proposal networks, IEEE Trans. Pattern Anal. Mach. Intell. 39 (6) 
(2017) 1137–1149, https://doi.org/10.1109/TPAMI.2016.2577031.
[13] S. Duan, M. Zhang, S. Qiu, J. Xiong, et al., Tunnel lining crack detection model 

based on improved YOLOv5, Tunn. Undergr. Space Technol. 147 (2024) 105713, 
https://doi.org/10.1016/j.tust.2024.105713.
[14] G. Ye, J. Qu, J. Tao, W. Dai, Y. Mao, Q. Jin, Autonomous surface crack 

identification of concrete structures based on the YOLOv7 algorithm, Journal of 
Building Engineering 73 (2023) 106688, https://doi.org/10.1016/j. 
jobe.2023.106688.
[15] X. Ma, Y. Li, Z. Yang, S. Li, Y. Li, Lightweight network for millimeter-level concrete 

crack detection with dense feature connection and dual attention, Journal of 
Building Engineering 94 (2024) 109821, https://doi.org/10.1016/j. 
jobe.2024.109821.
[16] J. Li, X. Lu, P. Zhang, Q. Li, Intelligent detection method for concrete dam surface 

cracks based on two-stage transfer learning, Water 15 (11) (2023) 2082, https:// 
doi.org/10.3390/w15112082.
[17] Z. Zhou, J. Zhang, C. Gong, Automatic detection method of tunnel lining multi- 

defects via an enhanced You Only Look Once network, Comput. Aided Civ. Inf. 
Eng. 37 (6) (2022) 762–780, https://doi.org/10.1111/mice.12836.
[18] H. Wan, L. Gao, Z. Yuan, et al., A novel transformer model for surface damage 

detection and cognition of concrete bridges, Expert Syst. Appl. 213 (2023) 119019, 
https://doi.org/10.1016/j.eswa.2022.119019.
[19] M. Dang, H. Wang, T.H. Nguyen, et al., CDD-TR: Automated concrete defect 

investigation using an improved deformable transformers, Journal of Building 
Engineering 75 (2023) 106976, https://doi.org/10.1016/j.jobe.2023.106976.
[20] J. Long, E. Shelhamer, T. Darrell, Fully convolutional networks for semantic 

segmentation, in, in: Proceedings of the IEEE Conference on Computer Vision and 
Pattern Recognition, 2015, pp. 3431–3440, https://doi.org/10.1109/ 
CVPR.2015.7298965.
[21] W. Wang, C. Su, G. Han, H. Zhang, A lightweight crack segmentation network 

based on knowledge distillation, Journal of Building Engineering 76 (2023) 
107200, https://doi.org/10.1016/j.jobe.2023.107200.
[22] H. Li, K. Gao, H. Liang, H. Zhu, Z. Yang, Q. Wang, An efficient out-of-distribution 

pixel-level crack detection framework using prior knowledge, Journal of Building 
Engineering 94 (2024) 109827, https://doi.org/10.1016/j.jobe.2024.109827.
[23] H. Zoubir, M. Rguig, M. El Aroussi, R. Saadane, A. Chehri, Pixel-level concrete 

bridge crack detection using convolutional neural networks, gabor filters, and 
attention mechanisms, Eng. Struct. 314 (2024) 118343, https://doi.org/10.1016/j. 
engstruct.2024.118343.
[24] W. Ye, J. Ren, A.A. Zhang, C. Lu, Automatic pixel-level crack detection with multi- 

scale feature fusion for slab tracks, Computer-aided Civil and Infrastructure 
Engineering 38 (18) (2023) 2648–2665, https://doi.org/10.1111/mice.12984.
[25] Z.X. Lan, X.M. Dong, MiniCrack: A simple but efficient convolutional neural 

network for pixel-level narrow crack detection, Comput. Ind. 141 (2022) 103698, 
https://doi.org/10.1016/j.compind.2022.103698.
[26] H. Chu, W. Chen, L. Deng, Cascade operation-enhanced high-resolution 

representation learning for meticulous segmentation of bridge cracks, Adv. Eng. 
Inf. 61 (2024) 102508, https://doi.org/10.1016/j.aei.2024.102508.

[27] Y. Wu, S. Li, J. Zhang, Y. Li, Y. Li, Y. Zhang, Dual attention transformer network for 

pixel-level concrete crack segmentation considering camera placement, Autom. 
Constr. 157 (2024) 105166, https://doi.org/10.1016/j.autcon.2023.105166.
[28] J. Quan, B. Ge, M. Wang, CrackViT: A unified CNN-transformer model for pixel- 

level crack extraction, Neural Comput. & Applic. 35 (15) (2023) 10957–10973, 
https://doi.org/10.1007/s00521-023-08277-7.
[29] H. Li, H. Zhang, H. Zhu, K. Gao, H. Liang, J. Yang, Automatic crack detection on 

concrete and asphalt surfaces using semantic segmentation network with 
hierarchical Transformer, Eng. Struct. 307 (2024) 117903, https://doi.org/ 
10.1016/j.engstruct.2024.117903.
[30] J. Dong, N. Wang, H. Fang, W. Guo, B. Li, K. Zhai, MFAFNet: An innovative crack 

intelligent segmentation method based on multi-layer feature association fusion 
network, Adv. Eng. Inf. 62 (2024) 102584, https://doi.org/10.1016/j. 
aei.2024.102584.
[31] Y. Liu, J. Chen, J. Hou, Learning position information from attention: End-to-end 

weakly supervised crack segmentation with GANs, Comput. Ind. 149 (2023) 
103921, https://doi.org/10.1016/j.compind.2023.103921.
[32] G. Xu, Q. Yue, X. Liu, H. Chen, Investigation on the effect of data quality and 

quantity of concrete cracks on the performance of deep learning-based image 
segmentation, Expert Syst. Appl. 237 (2014) 121686, https://doi.org/10.1016/j. 
eswa.2023.121686.
[33] M. Ahmadi, A.G. Lonbar, A. Sharifi, A.T. Beris, M. Nouri, A.S. Javidi, Application of 

segment anything model for civil infrastructure defect assessment, arXiv (2023), 
doi: 10.48550/arXiv.2304.12600 preprint arXiv: 2304.12600.
[34] K. He, G. Gkioxari, P. Doll´ar, R. Girshick, Mask R-CNN, arXiv (2017), doi: 

10.48550/arXiv.1703.06870 preprint arXiv: 1703.06870.
[35] J. Liu, X. Yang, S. Lau, X. Wang, S. Luo, V.C.S. Lee, L. Ding, Automated pavement 

crack detection and segmentation based on two-step convolutional neural network, 
Comput. Aided Civ. Inf. Eng. 35 (11) (2020) 1291–1305, https://doi.org/10.1111/ 
mice.12622.
[36] S. Meng, Z. Gao, Y. Zhou, B. He, A. Djerrad, Real-time automatic crack detection 

method based on drone, Comput. Aided Civ. Inf. Eng. 38 (7) (2023) 849–872, 
https://doi.org/10.1111/mice.12918.
[37] Y. Zheng, Y. Gao, S. Lu, K.M. Mosalam, Multistage semisupervised active learning 

framework for crack identification, segmentation, and measurement of bridges, 
Comput. Aided Civ. Inf. Eng. 37 (9) (2022) 1089–1108, https://doi.org/10.1111/ 
mice.12851.
[38] Z. He, C. Su, Y. Deng, A novel MO-YOLOv4 for segmentation of multi-class bridge 

damages, Adv. Eng. Inf. 62 (2024) 102586, https://doi.org/10.1016/j. 
aei.2024.102586.
[39] M. Payab, R. Abbasina, M. Khanzadi, A brief review and a new graph-based image 

analysis for concrete crack quantification, Arch. Comput. Meth. Eng. 26 (2019) 
347–365, https://doi.org/10.1007/s11831-018-9263-6.
[40] S.Y. Kong, J.S. Fan, Y.F. Liu, X.C. Wei, X.W. Ma, Automated crack assessment and 

quantitative growth monitoring, Comput. Aided Civ. Inf. Eng. 36 (5) (2021) 
656–674, https://doi.org/10.1111/mice.12626.
[41] S. Sreedhara, T.J. Sorensen, A. Poursaee, B.E. Ross, Practical application of digital 

image processing in measuring concrete crack widths in field studies, Pract. Period. 
Struct. Des. Constr. 28 (1) (2023) 05022006, https://doi.org/10.1061/(ASCE) 
SC.1943-5576.0000735.
[42] F.T. Ni, J. Zhang, Z.Q. Chen, Zernike-moment measurement of thin-crack width in 

images enabled by dual-scale deep learning, Comput. Aided Civ. Inf. Eng. 34 (5) 
(2019) 367–384, https://doi.org/10.1111/mice.12421.
[43] W. Tang, L. Tang, X. Kong, X. Ling, Z. Rong, Y. Zhang, C. Yao, Extraction and 

measurement of recessive and conventional cracks in underground engineering 
concrete structures, Journal of Building Engineering 94 (2024) 110010, https:// 
doi.org/10.1016/j.jobe.2024.110010.
[44] X. Ji, Z. Miao, R. Kromanis, Vision-based measurements of deformations and cracks 

for RC structure tests, Eng. Struct. 212 (2020) 110508, https://doi.org/10.1016/j. 
engstruct.2020.110508.
[45] N. Giulietti, G.M. Revel, P. Chiariotti, Automated vision-based concrete crack 

measurement system, Measurement 242 (2025) 115858, https://doi.org/10.1016/ 
j.measurement.2024.115858.
[46] G. Jocher, YOLOv5 (2022), https://github.com/ultralytics/yolov5.
[47] L.C. Chen, Y. Zhu, G. Papandreou, F. Schroff, H. Adam, Encoder-decoder with 

atrous separable convolution for semantic image segmentation, arXiv (2018), 
https://doi.org/10.48550/arXiv.1802.02611 preprint arXiv: 1802.02611.
[48] H. Yao, Y. Fan, Y. Liu, et al., Development and optimization of object detection 

technology in civil engineering: A literature review, Journal of Road Engineering 4 
(2) (2024) 163–188, https://doi.org/10.1016/j.jreng.2024.01.006.
[49] K. He, X. Zhang, S. Ren, J. Sun, Spatial pyramid pooling in deep convolutional 

networks for visual recognition, IEEE Trans. Pattern Anal. Mach. Intell. 37 (9) 
(2015) 1904–1916, https://doi.org/10.1109/TPAMI.2015.2389824.
[50] K. Xia, Z. Lv, C. Zhou, G. Gu, Z. Zhao, K. Liu, Z. Li, Mixed receptive fields 

augmented YOLO with multi-path spatial pyramid pooling for steel surface defect 
detection, Sensors 23 (11) (2023) 5114, https://doi.org/10.3390/s23115114.
[51] T.Y. Lin, P. Doll´ar, R. Girshick, K. He, B. Hariharan, S. Belongie, Feature pyramid 

networks for object detection, in, IEEE Conference on Computer Vision and Pattern 
Recognition 2017 (2017) 2117–2125, https://doi.org/10.1109/CVPR.2017.106.
[52] S. Liu, L. Qi, H. Qin, J. Shi, J. Jia, Path aggregation network for instance 

segmentation, in, IEEE/CVF Conference on Computer Vision and Pattern 
Recognition 2018 (2018) 8759–8768, https://doi.org/10.1109/CVPR.2018.00913.
[53] C. Yu, J. Wang, C. Peng, C. Gao, G. Yu, N. Sang, Bisenet: Bilateral segmentation 

network for real-time semantic segmentation, in: Proceedings of the European 
conference on computer vision (ECCV), 2018, pp. 325-341, doi: 10.1007/978-3- 
030-01261-8_20.

18 
```

## PDF Page 019

```text
G. Xu et al.                                                                                                                                                                                                                                       
Advanced Engineering Informatics 65 (2025) 103127 

[54] Y. Liu, Y. Gao, W. Yin, An improved analysis of stochastic gradient descent with 

momentum, arXiv (2020), doi: 10.48550/arXiv.2007.07989 preprint arXiv: 
2007.07989.
[55] F. Chollet, Xception: Deep learning with depthwise separable convolutions, in, in: 

Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, 
2017, pp. 1251–1258, https://doi.org/10.1109/CVPR.2017.195.
[56] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, L.C. Chen, Mobilenetv2: Inverted 

residuals and linear bottlenecks, in, in: Proceedings of the IEEE Conference on 

Computer Vision and Pattern Recognition, 2018, pp. 4510–4520, https://doi.org/ 
10.1109/CVPR.2018.00474.
[57] O. Ronneberger, P. Fischer, T. Brox, U-Net: Convolutional networks for biomedical 

image segmentation, in: Proceedings of the 18th international conference on 
medical image computing and computer-assisted intervention–MICCAI 2015, 
2015, pp. 234-241, doi: 10.1007/978-3-319-24574-4_28.
[58] V. Badrinarayanan, A. Kendall, R. Cipolla, SegNet: A deep convolutional encoder- 

decoder architecture for image segmentation, IEEE Trans. Pattern Anal. Mach. 
Intell. 39 (12) (2017) 2481–2495, https://doi.org/10.1109/TPAMI.2016.2644615.

19 
```
