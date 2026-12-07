---
paper_id: "LIT-119"
original_filename: "2026 Detection and measurement framework for surface cracks on charred layer of wood based on deep learning and image processing techniques.pdf"
original_relative_path: "papers/2026 Detection and measurement framework for surface cracks on charred layer of wood based on deep learning and image processing techniques.pdf"
original_pdf_sha256: "2b83f0a34e97eea88360f4f72a1a111a761cb9e2d4eda57a410444d7ef8e292f"
title: "Detection and measurement framework for surface cracks on charred layer of wood based on deep learning and image processing techniques"
authors: "Anyang Sun"
year: 2026
journal_or_conference: "Fire Safety Journal"
doi: "10.1016/j.firesaf.2026.104978"
pdf_page_count: 13
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Fire Safety Journal 167 (2027) 104978 

Contents lists available at ScienceDirect

Fire Safety Journal

journal homepage: www.elsevier.com/locate/firesaf

Detection and measurement framework for surface cracks on charred layer 
of wood based on deep learning and image processing techniques

Anyang Sun a,*, Kazunori Harada a,b, Daisaku Nii a, Shoma Makino c

a Department of Architecture and Architectural Engineering, Graduate School of Engineering, Kyoto University Katsura Campus, Kyoto City, Kyoto, 615-8540, Japan
b Department of Global Fire Science and Technology, Graduate School of Science and Technology, Tokyo University of Science, Shinjuku City, Tokyo, 162-8601, Japan
c Obayashi Corporation Technology Research Institute, Kiyose City, Tokyo, 204-8558, Japan

A R T I C L E I N F O

A B S T R A C T

Pyrolysis occurs after wood being exposed to elevated temperatures and leads to formation of cracks. Cracks 
serve as pathways for additional heat and mass flux and will affect internal temperature profile. Crack dimen­
sional data is therefore important for analyzing the behavior of wood under fire. However, most of the existing 
studies measure cracks after specimens cooled to room temperature. Crack size data during high temperature 
exposure is limited. This study proposes a vision-based framework for crack detection and measurement under 
high temperature exposure. The framework identifies crack regions using a deep learning model trained on 
charred crack images of GLT larch samples. Total crack area, total crack length, and crack width distribution 
were extracted from the detected crack regions by image processing techniques. Validation was conducted at 
normal temperature by comparing results of proposed vision-based measurement and independent reference 
measurement. The relative error is mostly below 10%, showing reasonable agreement. The proposed method was 
applied to video data from an ISO834 test of a GLT cedar specimen. Results show that crack occupied approx­
imately 16% of the heated surface, after 19 min of exposure. The results suggest the potential applicability of the 
proposed method for crack measurement at high temperatures.

Keywords:
Wood
Charred layer
Surface cracks
Image processing
Deep learning

1. Introduction

Wood is an environmentally friendly material with various types of 
merits like renewability and the ability of humidity control. It is widely 
used in construction in many countries. However, wood is combustible. 
Due to the flammability of wood, special attention should be paid to the 
fire safety of wood when it is used in buildings, especially for those 
engineering woods like GLT (glue laminated timber) or CLT (cross 
laminated timber) used in structural elements.

For those wood elements mentioned, fire resistance is of critical 
importance. When wood is exposed to fire, pyrolysis starts to progress 
and wood at the surface turns into char layer. Since the thermal con­
ductivity of char layer is lower than that of wood, charred surface will 
have protection effect on the virgin wood, preventing further tempera­
ture rise and delaying the progression of charring. However, volumetric 
shrinkage of wood will also progress when pyrolysis occurs [1] [2], and 
cracks will be formed due to shrinkage. These cracks compromise the 
protective effect of char layer, allowing convective and radiative heat 

flux to penetrate directly from the external environment to the interior 
of the wood [3], thereby accelerating the rise of temperature. Further­
more, during the decay phase of a fire, glowing combustion might occur 
within the cracks [4] [5]. Therefore, surface cracks generated on wood 
after fire exposure have a significant impact on the fire resistance per­
formance of wood elements.

Many researchers have conducted experimental or numerical 
research on crack behavior on wood. Shen et al. [6] conducted a heating 
experiment using cone calorimeter [7], and proposed an empirical 
equation expressing crack depth as the function of heating intensity and 
duration for pine, birth and floorboard. Li et al. [8] proposed a model to 
describe the process of crack development. It indicates that the pyrolysis 
depth and number of char blisters are in negative correlation. Harada 
et al. [9] conducted heating experiment using a small furnace. GLT larch 
wall specimens were heated according to ISO834 standard fire curve 
[10], and the shape of charred layer was measured by laser distance 
meter. There are also numerical studies describing the development 
process of cracks like Sun et al. [3].

* Corresponding author.
E-mail addresses: sun@archi.kyoto-u.ac.jp (A. Sun), harada@archi.kyoto-u.ac.jp, kazuHarada@rs.tus.ac.jp (K. Harada), nii@archi.kyoto-u.ac.jp (D. Nii), makino. 
shoma@obayashi.co.jp (S. Makino). 

https://doi.org/10.1016/j.firesaf.2026.104978
Received 1 May 2026; Received in revised form 1 September 2026; Accepted 3 October 2026  

Available online 3 October 2026 
0379-7112/© 2026 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Although numerous studies have investigated the pattern of wood 
surface cracks, most of the experimental studies mentioned above 
measured the crack size after the heating experiments. The crack 
dimensional data during crack developing stage still remains limited. 
Measurement of surface cracks is mainly based on contact-based 
methods like using ruler or vernier caliper, which is difficult to 
conduct under high temperatures. Therefore, it is necessary to develop a 
non-contact method for crack measurement.

There are several types of non-contact measurement methods, 
including laser scanning-based method, vision-based method using an 
infrared camera, or an RGB camera, etc. However, laser scanning usually 
requires relatively long data acquisition time, which makes it difficult to 
capture evolving crack patterns. Infrared cameras often have relatively 
low resolution, which may limit the measurement accuracy. Therefore, 
vision-based measurement using RGB camera is considered more suit­
able for the purpose of this study. When this approach is used, crack 
measurement can be achieved by detecting crack regions in the video or 
photograph obtained, extracting crack dimensional data, then convert­
ing pixel-based measurements to physical dimensions.

There are substantial amounts of research in the field of crack 
detection. According to the statistics reported by Wu et al. [11], the 
number of publications related to crack detection increased drastically 
from 2017 to 2023, and the total number of citations exceeding 10, 000. 
Many researchers apply deep learning methods to detect surface cracks. 
For example, Zhou et al. [12] presented a modified neuron network 
model by merging the ordinary YOLO segmentation network with edge 
detection algorithm to detect cracks on masonry structures. Li et al. [13] 
proposed a model for crack detection on pavement, and it achieved a 
high accuracy over 90%. Pandey et al. [14] proposed a model which 
requires about 80% less training images, and it can perform similar 
accuracy than the baseline DeepCrack model [15] when detecting cracks 
on asphalt and concrete using the DeepCrack dataset [15]. Other similar 
research is also reported [16] [17] [18]. However, most of the existing 
research focuses on improving model accuracy through modification of 
neuron network architecture, rather than applicating the algorithm in 
practical tasks, like quantitative measurement. Besides, the deep 
learning model in most of the studies are trained on image datasets 
containing cracks in concrete, pavement, or asphalt, while limited 
attention has been given to cracks on the charred surface of wood.

In the field of fire research, a limited number of studies have applied 
computer vision algorithms to measure crack dimensions of wood. For 
example, Chu et al. [19] conducted heating experiment under a blue 
LED source. A camera equipped with an optical filter was used to 
observe surface cracks in a small specimen heated by a cone heater. 
Images were captured at 50s intervals, and crack dimensional data were 
then extracted from the images. However, each measurement was based 
on a single image. As a result, random errors, such as false positives in 
crack detection, will have a more pronounced influence on the mea­
surement results. Aguilar et al. [20] observed the evolution of surface 
cracks during cone calorimeter heating experiments of GLT spruce 
specimens using an infrared camera. However, the resolution of the 
camera used is only 320×240, which limits the accuracy of the mea­
surement results. In addition, existing approaches have mostly applied 
to small-scale specimens. The validation of the measurement results also 
remains limited. Therefore, there remains a need for a practical and 
automated framework for crack detection and quantitative measure­
ment under high-temperature conditions.

To address the issue mentioned above, this study proposes a frame­
work for automated crack detection and measurement under high 
temperature conditions like ISO 834 fire tests. The framework integrates 
video processing, deep learning-based image segmentation, and geo­
metric analysis to extract crack area, crack length, and crack width from 
frame sequences. The proposed method is validated through comparison 
with independent reference measurement by vernier caliper and 
ImageJ, demonstrating a reasonable agreement. Furthermore, the 
framework is applied to a video clip recorded during an ISO 834 fire test. 

The result demonstrates the potential of the proposed framework for 
extracting and measuring crack dimensional data consequently in high 
temperature scenarios, like fire resistant tests.

2. Methodology

2.1. System overview and processing flow

The proposed framework is designed to detect and measure the 
surface cracks on charred layer of wood elements by integrating image 
processing algorithms and deep learning models within a pipeline. It 
takes video of the wood specimen as an input, and outputs processed 
video with the surface cracks labelled on the surface. Measurement re­
sults on surface crack including total crack area, total crack length, and 
crack width were also obtained. This framework is applicable to mea­
sure the shape and size of surface crack remotely during various kinds of 
wood-related fire tests, like the ISO 834 fire resistance test.

Fig. 1 illustrates an overview of the data processing flow in the 
proposed framework. The input video was first preprocessed to obtain a 
stabilized front-view representation, reducing the effects of camera 
motion and perspective distortion, facilitating the accuracy of subse­
quent crack detection. After that, the processed video was analyzed 
using a deep learning-based image segmentation model to identify crack 
regions in each frame. The deep learning model was trained on an in- 
house dataset composed of images of charred surfaces with visible sur­
face cracks. To improve the continuity of detected mask and reduce 
noise, hysteresis thresholding strategy with temporal smoothing was 
applied to the detected mask. Finally, crack dimensions were quantified 
from the detected crack regions using image processing techniques. The 
details of the three analysis procedures are described in the following 
sections.

2.2. Pre-processing: Extraction of the cracked surface region

In the pre-processing step, the cracked surface region was identified, 
stabilized and extracted. Hereafter, the target cracked surface region is 
referred to as the region of interest (RoI). For simplicity, all of the RoI 
was assumed to be quadrilateral in shape.

The extraction procedures were accomplished by the following steps. 
First, four vertices of RoI in the first frame were specified manually. 
Next, the locations of these four vertices are tracked throughout the 
entire video. The pyramid Lucas-Kanade optical flow method [21], [22] 
is applied in this research for vertices tracking, considering its low 
computational cost and relatively good robustness. After vertices 
tracking, a homography transformation is conducted based on the 
location of four vertices and actual physical dimension of the RoI in each 
frame, to transform the RoI in each frame of the video to a rectified front 
view version. Fig. 2 shows the workflow of the pre-processing procedure 
that rectifies the target region. It should be noted that when applying 
this method to videos recorded under challenging luminous conditions 
like high temperature environment, vertices with clear differences (e.g. 
corner points of holder in fire resistance test) from the surrounding 
should be selected whenever possible to improve the robustness of the 
tracking algorithm.

2.3. Deep learning-based crack detection

2.3.1. Model used in crack detection
The processed video frames were analyzed using a deep learning- 
based model to extract crack regions in the RoI. Since the proposed 
framework only requires pixel-level extraction and labelling of the 
entire crack region rather than clearly labelling all individual cracks, 
semantic segmentation models are more suitable for this task than 
instance-level approach. In this study, SegFormer [23], a semantic 
segmentation model, was adopted for crack region extraction. Seg­
Former was selected because it captures long-range dependencies and 

2 
```

## PDF Page 003

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Fig. 1. Overview of the data processing flow in the proposed framework.

Fig. 2. Illustration of the workflow of the pre-processing procedure for a video, using an example video from Ref. [9] for demonstration purpose.

global contextual information, which is considered to be advantageous 
for segmentation of complex crack patterns with irregular structures.

SegFormer includes several model variants with different scales, 
ranging from B0 to B5. A larger index corresponds to a greater number of 
parameters. Larger models might provide higher accuracy, but they also 
require longer training and inference time. The variant SegFormer B2 
was used in this research by considering the tradeoff between perfor­
mance and model complexity.

2.3.2. Dataset and data augmentation
The deep learning model was fine-tuned from a pre-trained Seg­
Former variant (SegFormer B2) using an in-house image dataset. The 
dataset was constructed from 86 images of charred GLT larch specimens 
with surface cracks used in previous cone calorimeter heating experi­
ments [24] [25] [26] [27], with manually annotated pixel-wise crack 
location labels. These specimens were subjected to a range of heating 
intensities (20~50 kW/m2) and heating durations (15~50 min) in the 
experiments. All images were cropped into smaller images using sliding 
window strategy with window size 512×512 pixels, and an overlap of 
128 pixels between adjacent small images. These cropped images were 
then divided into training, test and validation sets with a ratio of 6:2:2.

Data augmentation was conducted to improve the robustness of the 

model under varying illumination conditions. In this research, glare and 
illumination variation caused by high-temperature environment were 
considered and simulated. Glare was simulated by applying localized 
smoothing for those pixels with high intensity. Illumination variation 
caused by high-temperature heating was simulated by adjusting the 
intensity of RGB channels, increasing the R channel and decreasing the B 
channel. Three different levels of augmentation were applied to the 
training images. These levels differ in the intensity thresholds used for 
localized smoothing, as well as in the adjustment ratios applied to the 
RGB channel intensities. The details of the augmentation at each level 
are shown in Table 1. Level 1 corresponds to high threshold and low 
adjustment ratio. Level 2 corresponds to medium threshold and medium 

Table 1 
Details of augmentation in each level.

Level 0
Level 1
Level 2
Level 3

Smoothing threshold
255
235
215
195
R channel adjustmenta
× 1.0
× 1.5 + 5
× 2.0 + 10
× 2.5 + 20
B channel adjustment
× 1.0
× 0.8
× 0.6
× 0.4

a For pixels that intensity exceeds 255 after the intensity adjustment, the value 
is clipped to 255.

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Level 0 Level 1 Level 2 | Level 3 |
| --- | --- |
| Smoothing threshold 255 235 215 | 195 |
| R channel adjustmenta × 1.0 × 1.5 + 5 × 2.0 + 10 | × 2.5 + 20 |
| B channel adjustment × 1.0 × 0.8 × 0.6 | × 0.4 |
| a For pixels that intensity exceeds 255 after the intensity adjustment, the value |  |
| is clipped to 255. |  |

## PDF Page 004

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

adjustment ratio. Level 3 corresponds to low threshold and high 
adjustment ratio. As a reference, Level 0 is also included in this table, 
which means the original image. The smoothing threshold is defined 
based on the pixel intensity in the grayscale image. Gaussian blur is first 
applied to the entire image.

For pixels with grayscale intensity exceeds the threshold, the original 
pixel values are replaced with the corresponding values from the blurred 
image. For the R channel, a constant offset is also added to all pixels in 
addition to the overall intensity modification. This operation is to ensure 
that pixels with low initial intensity are also sufficiently modified.

An example of the augmented image is shown in Fig. 3. All three 
levels of augmented images, together with the original images, were 
used to form the final training set. The final augmented training set 
contains more than 5300 images.

2.3.3. Training and evaluation of the deep learning model
The deep learning model was trained on a workstation running 
Ubuntu 24.04.3 with an Intel U7-265K CPU, an NVIDIA GeForce RTX 
5090 GPU, and 64 GB RAM. The model was trained for 100 epochs with 
a batch size of 16 images. The batch size means the number of images 
processed in each training iteration, whereas one epoch corresponds to 
one complete pass over the training dataset. Pixel-wise cross entropy 
loss function shown in equation (1) was applied as the loss function, 
computed over all pixels in the image batch. 

Batch loss = −
1
N

∑
i=N

[yln(p) + (1 −y)ln(1 −p)]
(1) 

i=1

where N represents the total number of pixels in all images of one batch, 
y is the label of pixel in the image while y = 1 represent crack region and 
y = 0 represent non-crack region. p is the probability predicted by the 
model that this pixel belongs to crack region. The parameters in the deep 
learning model were optimized by minimizing the loss function over the 
entire training dataset. During training, the loss function was evaluated 
on both the training and validation datasets for monitoring purposes. 
These values are referred to as training loss and validation loss, 
respectively.

The intersection over union (IoU), was used to evaluate the model 
performance. This value represents the overlapping ratio between the 
predicted region A and truth region B, which can be calculated using the 
following equation. Where SA∩B represent the area of overlap, and SA∪B 
represent the area of union. It is clear that value of IoU is from 0 to 1, and 
model achieves better performance when IoU is close to 1. 

IoU = SA∩B

(2) 

SA∪B

The average IoU and epoch loss for the training and validation set are 
shown in Fig. 4. These values are computed in a batch-wised manner and 
averaged over all batches within each epoch. Average IoU in training 
and validation set increased during training. Train loss also decreased 
during the entire training procedure, while validation loss starts to in­
crease after Epoch 6 and finally reaches about 0.23 at Epoch 100. After 
training, the model with the highest validation IoU was selected. The 
training, validation, test IoU on the corresponding datasets using the 

best model are 0.960, 0.755, and 0.762, respectively.

Fig. 5 shows the comparison between the model predictions and the 
labels during the training process. An example image was selected from 
the validation set. The image was analyzed using model checkpoints 
saved after different training epochs. The prediction results from each 
checkpoint and their degree of overlap with the labels are presented. 
Green region represents the provided manual label of crack region, red 
region represents the predicted crack region, and yellow region repre­
sents the overlapped area of label and prediction. The results show that 
the overlapping area between red and green regions gradually increases 
as the number of training epochs increases. The model also gradually 
improves its detection accuracy for crack patterns, especially for small 
cracks. For example, the small crack within the white boxed region 
corresponds to epoch 91 is successfully detected. In contrast, the crack at 
the same location appears only as a discontinuous boundary at epoch 31. 
It is not detected at all at epoch 1. The model even responds to several 
crack-like regions that were not included in the manual annotation, such 
as the area indicated by the white arrow in image corresponds to epoch 
91. This region was not annotated but detected in the prediction.
As shown in Fig. 4(b), the training loss continued to decrease while 
the validation loss increased during training, whereas the metric value 
on the validation set shown in Fig. 4(a) and on the unseen case shown in 
Fig. 5 did not express an evident decline. As discussed by Guo et al. [28], 
A possible reason for this type of behavior is overfitting to the loss 
function. However, the selected model continued to show good 
task-level performance on images unseen during model fitting, without a 
significant decrease in the evaluated metric values. Based on this per­
formance, the model with the highest validation IoU value during the 
training stage was selected and used for the subsequent crack detection 
analyses.

2.4. Post-processing and crack dimension measurement

2.4.1. Temporal smoothing
Maintaining the stability of measurement results between consecu­
tive frames is considered to be very important during crack region 
extraction. Therefore, temporal smoothing was applied to the detected 
crack regions in each frame. The input for the temporal smoothing was 
the voting frequency map of current frame generated from the sliding 
window segmentation. In this map, value of each pixel is from 0 to 1, and 
a value closer to 1 indicates the pixel was classified as a crack more 
frequently among the predictions.

For the voting frequency map of each frame, the following equation 
is used to perform smoothing between the map of the current frame 
Mcurrent and that of the previous smoothed map, Mprevious. 

Msmoothed = αMcurrent + (1 −α)Mprevious
(3) 

where α is the weight of smoothing. In this study, a coefficient of α = 0.2 
was used. Considering that changes in the physical dimensions of crack 
usually occur at a relatively long-time scale, the variation in crack size 
between adjacent frames can be considered negligible. Therefore, using 
a larger weight on the previous smoothed result can improve the tem­
poral stability of the detection results, without significantly affecting the 
detection results themselves.

Fig. 3. Example of the augmented image.

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Fig. 4. Average epoch loss and IoU in training and validation set.

Fig. 5. Comparison between the manual labels and model predictions during the training process (Green: manual label, Red: prediction, Yellow: overlap between 
label and prediction, White arrow: Example of a crack-like region that was not included in the manual annotation, White box: Example of a small crack). (For 
interpretation of the references to colour in this figure legend, the reader is referred to the Web version of this article.)

After smoothing, pixels with smoothed frequencies exceeding a 
predefined activation threshold are classified into crack pixels. To pre­
vent unstable switching of the classification results when the frequency 
fluctuates near the decision boundary, a dual threshold hysteresis 
strategy is adopted. Pixels are activated using a higher threshold and 
deactivated using a lower threshold. In addition, a pixel already classi­
fied as a crack pixel will be only reclassified as a non-crack pixel when its 
smoothed frequency below the deactivation threshold for several 
consecutive frames. In this study, the activation threshold, deactivation 
threshold, and the number of consecutive frames required for reclassi­
fication are set to 0.3, 0.05, and 5.

The smoothed masks were then used for measurement of crack 
dimension data. The total crack area, total crack length, and the effective 
average crack width were measured in unit of pixel. These values were 
then converted to physical dimensions by using the real size of the RoI.

2.4.2. Crack area measurement
The pixel area of crack region Ap,crack [px2] can be easily obtained by 
counting the number of pixels within the detected crack region. After 
that, real area of crack region Ar,crack [mm2] can be obtained by the 

following equation. 

WrHr
WpHp

Ar,crack = Ap,crack

(4) 

where Wr and Hr is the width and height of RoI in real size[mm], Wp and 
Hp is the width and height of RoI in pixel[px].

2.4.3. Crack length measurement
As shown in crack images like Figs. 1 and 5, cracks have complex 
geometries with curves and branches. In this study, the total crack 
length was defined as the sum of skeleton length of the crack structure. 
The skeletonization process was conducted by Zhang-Suen thinning al­
gorithm [29], using a Python library Skimage. Example of crack skel­
etonization was shown in Fig. 6. Green area in Fig. 6(a) is detected crack 
location, and red lines in Fig. 6(b) are the crack skeleton.

After obtaining the skeleton length in pixel Lp,crack [px], the real 
length of crack Lr,crack [mm] was obtained by equation (5). 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Fig. 6. Example of the skeletonization procedure of crack region.

Wr
Wp

Lr,crack = Lp,crack

(5) 

2.4.4. Crack width estimation
Cracks have complex geometries and their width vary across 
different locations. In this study, the crack width is primarily quantified 
through a local measurement approach. The crack width at a given 
location is defined as the distance between the two intersection points of 
the normal to the centerline at that location and the crack region mask. 
Observation points are sampled at regular intervals along the extracted 
skeleton, and the width at each point is calculated to obtain the overall 
width distribution of the crack. This distribution can be used to calculate 
other statistical parameters like spatial mean width or median width.

An example of the crack width calculation is shown in Fig. 7, using 
the same image as in Fig. 6. The green region represents the detected 
crack area, the black lines denote the crack skeleton, and the red lines 
indicate the location of the crack width calculated from the normals. For 
clarity, only the width of an enlarged portion of the crack structure 
shows in the yellow box is presented here.

As shown in Fig. 7, cracks have highly complex structures, such as 
network-like patterns, branches, curvature, and junction regions. These 
complex structures may affect the calculation of the normal direction of 
the skeleton. They may also produce width measurement results that are 
larger than the actual values at the corresponding locations. To reduce 
the influence of these outliers, the upper 5% of the width measurement 
obtained in each frame was trimmed. This setting removes excessively 
large values while retaining 95% of the local width measurements in 
each frame. The remaining values were used for statistical analysis, 
including analyzing the distribution as well as calculating the average, 
standard deviation, and median.

In addition, a global effective crack width Weff,crack, defined as the 
ratio of the total crack area to the total skeleton length, is also computed 
as a reference. Among these metrics, data such as width distribution is 
important for describing crack structures in detail. In contrast, the global 
effective crack width can be used in simplified crack models, such as 
models that assume a uniform width for all cracks. 

Weff,crack = Ar,crack

(6) 

Lr,crack

Fig. 7. Example of crack width calculation.

3. Validation of the proposed method

3.1. Overview of the validation

In this chapter, validation of the proposed method was conducted by 
analyzing a short video clip of a glue laminated larch specimen used in 
an ISO834 fire resistance test [30]. This video was recorded after the 
experiment, when the specimen had been removed from the furnace and 
cooled to room temperature, using a video camera in 2160p at 30FPS. 
The measured results using the proposed method was compared with 
reference measurement results obtained using a digital vernier caliper 
for crack length and width, and a manual image-based measurement in 
ImageJ for crack area. One frame of the raw video, processed video, and 
the crack detection result on the frame are shown in Fig. 8. The region 
marked by the red box was selected as the RoI, and the RoI have a 
physical size of 280 mm width and 160 mm length. It can be observed 
that the trained model in this work can detect surface cracks with high 
accuracy.

3.2. Validation methodology

During validation, the results obtained from reference measurements 
are compared with those from the proposed vision-based method. Due to 
the complexity of crack structure, it is impractical to manually measure 
all crack regions in Fig. 8. Therefore, only small segment of the overall 
crack structure was selected as representative for analysis and validated. 
Fig. 9 shows the three selected crack regions for validation. The location 
of those regions was marked with yellow rectangles.

3.3. Vision based measurement

Results of crack measurement on three cracks using the proposed 
vision-based method show in Fig. 10. Although the measured value of 
crack area, length, and width for the three cracks exhibit slight fluctu­
ations throughout the video duration, most of the results remain overall 
stable. The summary of measurement results of three cracks shows in 
Table 2. The time-averaged value over the measurement duration was 
used as the representative result, excluding the initial 0-1 s interval 
where a gradual increase is observed due to the smoothing procedure. In 
addition to the time-averaged values over the entire duration, the tem­
poral standard deviation (TSD) and the temporal standard error (TSE) 
were also calculated and shown in the parentheses in Table 2, to char­
acterize the temporal variability of the measurements, and the uncer­
tainty of the estimated temporal mean value.

The results show that crack 1 is the largest in scale, with the greatest 
area, total length, and spatial mean width among the three. Comparing 
crack 2 and 3, crack 3 has larger area, while crack 2 is slenderer in shape, 
with a spatial mean width approximately half that of crack 3. In addi­
tion, the crack widths obtained from the spatial average of the width 
distribution are generally consistent with the effective width calculated 
as crack area divided by crack length. This indicates that the effective 
width might be possible to serve as a simple estimate of crack width.

The temporal standard deviation is relatively small and is 

6 
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 006: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Fig. 8. A frame of raw video, processed video, and crack detection result of the example video.

Fig. 9. Selected crack regions for validation.

Fig. 10. Measurement result for three selected crack regions.

0.57~6.62% of the average value, indicating a moderate level of fluc­
tuation in the measurement (percentages were calculated using 
unrounded values). However, the standard error is only 0.03~0.32% of 
the average value, suggesting that the time-averaged value is relatively 
stable and reliable. Therefore, those time-averaged values can be 
considered as a reliable estimate of the crack size obtained by the vision- 
based method.

3.4. Reference measurement

Independent reference measurement methods were employed to 
determine the area, length and width of the three cracks described 
above. For crack area, high resolution still images with a resolution of 
5440×3056 pixels were acquired using the same video camera as that 
used for the video recording mentioned in Section 3.1, operated in 
photography mode. A known physical dimension was used for spatial 
calibration. The crack areas were then measured using ImageJ. For crack 

7 
```

## PDF Page 008

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Table 2 
Time-averaged measurement results on three cracks using proposed vision- 
based method (TSD: temporal standard deviation, TSE: temporal standard 
error).

Crack 1
Crack 2
Crack 3

Area [mm2]
125.81 (TSD:0.71 
TSE:0.03)

82.46 (TSD:0.62 
TSE:0.03)
Length [mm]
30.60 (TSD:1.14 
TSE:0.06)

52.94 (TSD:0.36 
TSE:0.02)

22.06 (TSD:0.83 
TSE:0.04)
Spatial mean width 

22.89 (TSD:0.25 
TSE:0.01)

3.65 (TSD:0.11 
TSE:0.01)
Spatial median 

3.92 (TSD:0.18 
TSE:0.01)

2.19 (TSD:0.03 
TSE:0.00)

[mm]

4.03 (TSD:0.18 
TSE:0.01)
Effective width 

4.30 (TSD:0.28 
TSE:0.01)

2.09 (TSD:0.04 
TSE:0.00)

width [mm]

4.12 (TSD:0.14 
TSE:0.01)

2.31 (TSD:0.03 
TSE:0.00)

3.74 (TSD:0.13 
TSE:0.01)

(area/length) 
[mm]

length and width, contact-based measurement was conducted using a 
digital vernier caliper with a resolution of 0.01 mm. Since cracks often 
have irregular structures, the width of each crack was measured 10 
times. This was performed to capture the overall crack width distribu­
tion as much as possible. For length measurement, each crack was 
measured 3 times, as crack length is usually more stable than crack 
width.

Results of the reference measurements on crack area, length and 
width are presented in Table 3. Here, the average and standard deviation 
of the crack length and width measurements were calculated. In addi­
tion, the median crack width was also calculated because a larger 
number of width measurements were performed. It should be noted that, 
due to the irregular crack shape, the standard deviation here does not 
mainly reflect the statistical robustness of the measurement. Instead, it is 
more likely to represent the degree of irregularity in the overall crack 
shape. Crack 1 has the largest area and length among the three cracks. 
The width of crack 1 and crack 3 are about 4 mm, while crack 2 is 
approximately half as wide as cracks 1 and 3. The median of crack width 
is close to average of crack width for all three cracks.

3.5. Comparison of the results

Relative error of values in vision-based and reference measurement 
results was calculated in Table 4.

The relative error between the reference measurement and the time- 
averaged vision-based measurement results of three cracks range from 
0.95% to 16.86%, with most of the values within 10%. For the crack 
area, the difference between the results of the proposed method and 
reference method were generally small. The observed differences were 
mainly caused by the fact that crack regions manually marked in ImageJ 
are not completely the same with those automatically identified by the 
proposed method. For crack length and width, the measurement errors 
were slightly larger than those observed for the crack area. Some outliers 
can be observed in Table 4, for example, the spatial mean width of crack 
3. This may be mainly attributed to differences in the sampling locations 
used for width measurement in contact-based method and proposed 
method. The number of measurements increased as much as possible in 
the contact-based measurement, but it is still much smaller than that of 
the vision-based measurement. For cracks that width varies 

Table 3 
Reference measurement results on three cracks.

Crack 1
Crack 2
Crack 3

Area [mm2]
121.26
55.80
81.68
Length [mm]
28.42
22.44
19.33
Length standard deviation [mm]
0.20
0.64
0.50
Spatial mean width [mm]
3.99
2.03
4.39
Spatial median width [mm]
4.19
1.92
4.44
Width standard deviation [mm]
1.37
0.42
0.43

Table 4 
Relative error of crack area, crack length and crack width measurement results.

Crack 1
Crack 2
Crack 3

Area [−]
3.75%
5.13%
0.95%
Length [−]
7.67%
2.01%
14.12%
Spatial mean width [−]
1.75%
7.88%
16.86%
Spatial median width [−]
2.63%
8.85%
9.23%

substantially with location, such as crack 3, the average width can be 
affected by the selected sampling locations. Overall, the relative errors 
between the measurement results obtained using the proposed methos 
and the reference measurements are reasonably small. This indicates 
that the proposed method provides a reasonable level of measurement 
accuracy.

3.6. Extrapolation of the validation result

The validation performed under room temperature showed that the 
proposed method achieved reasonable agreement with the reference 
measurement method. However, this validation does not directly ensure 
the same level of accuracy for specimens under high temperature 
exposure. Therefore, the applicability of extrapolating the room tem­
perature validation results to high temperature conditions need to be 
discussed. When extrapolating the results, several factors that may in­
fluence the applicability should be considered. For example, high tem­
perature environments may cause optical distortion. Besides, soot 
particles and water vapor might be generated during heating. When 
these substances adhere to the observation window, the visibility of the 
specimen surface will decrease. The accuracy obtained from the room 
temperature validation can be reasonably extrapolated to high tem­
perature conditions only when the influence of these factors is limited.

4. Application of the proposed method to a simple case in high- 
temperature experiment

In Section 3, the measurement framework proposed in this study was 
validated, demonstrating that it can produce reasonable results on crack 
measurement. In this section, the method will be applied to a real video 
recorded during a fire resistance test.

4.1. Overview of target experiment

The target video analyzed in this chapter is recorded during the 
experiment conducted by Makino et al. [31]. The experiment followed 
ISO834 standard fire resistance test procedure, heating GLT cedar 
specimen for 60 min. The specimen is 250 mm (width) × 250 mm 
(height) × 100 mm (thickness) in size and was fixed on a holder made by 
gypsum. The video was recorded for 20 s at about 19 min after heating 
start using a smartphone in 1080p 30fps mode, and the furnace tem­
perature at that time was about 770◦C according to the ISO 834 standard 
fire curve [10]. Fig. 11 shows one frame in the target video. The entire 
heated surface of the specimen was analyzed using the proposed 
method. The area of the target region is 62,500 mm2 and the region was 
labelled by a yellow quadrilateral in Fig. 11(a).

4.2. Detection and measurement results

The analysis of the above video was performed on the same work­
station used for training the deep learning model. The processing speed 
is approximately 56 FPS in the pre-processing procedure and 2.5 FPS in 
the crack detection and measurement procedure. The detection and 
measurement results of the video were shown in Fig. 12. Fig. 12(a) 
shows the detection and skeletonization results in a frame as example. 
Detected crack region was expressed by white area while the skeleton­
ized crack structure was expressed by black lines. It can be observed that 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

|  | Crack 1 | Crack 2 | Crack 3 |
| --- | --- | --- | --- |
| Area [mm2] | 125.81 (TSD:0.71 | 52.94 (TSD:0.36 | 82.46 (TSD:0.62 |
|  | TSE:0.03) | TSE:0.02) | TSE:0.03) |
| Length [mm] | 30.60 (TSD:1.14 | 22.89 (TSD:0.25 | 22.06 (TSD:0.83 |
|  | TSE:0.06) | TSE:0.01) | TSE:0.04) |
| Spatial mean width | 3.92 (TSD:0.18 | 2.19 (TSD:0.03 | 3.65 (TSD:0.11 |
| [mm] | TSE:0.01) | TSE:0.00) | TSE:0.01) |
| Spatial median<br>width [mm]<br>Effective width | 4.30 (TSD:0.28<br>TSE:0.01)<br>4.12 (TSD:0.14 | 2.09 (TSD:0.04<br>TSE:0.00)<br>2.31 (TSD:0.03 | 4.03 (TSD:0.18<br>TSE:0.01)<br>3.74 (TSD:0.13 |
| (area/length) | TSE:0.01) | TSE:0.00) | TSE:0.01) |
| [mm] |  |  |  |

### Detected grid for Table 3

|  | Crack 1 | Crack 2 | Crack 3 |
| --- | --- | --- | --- |
| Area [mm2]<br>Length [mm] | 121.26<br>28.42 | 55.80<br>22.44 | 81.68<br>19.33 |
| Length standard deviation [mm] | 0.20 | 0.64 | 0.50 |
| Spatial mean width [mm] | 3.99 | 2.03 | 4.39 |
| Spatial median width [mm] | 4.19 | 1.92 | 4.44 |
| Width standard deviation [mm] | 1.37 | 0.42 | 0.43 |

### Detected grid for Table 4

|  | Crack 1 | Crack 2 | Crack 3 |
| --- | --- | --- | --- |
| Area [− ] | 3.75% | 5.13% | 0.95% |
| Length [− ] | 7.67% | 2.01% | 14.12% |
| Spatial mean width [− ] | 1.75% | 7.88% | 16.86% |
| Spatial median width [− ] | 2.63% | 8.85% | 9.23% |

## PDF Page 009

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Fig. 11. One frame of the target video (Experiment is from Ref. [31]).

Fig. 12. Detection and measurement result at high temperature.

most of the cracks on the heated surface were successfully detected by 
the proposed framework, including wider cracks located in vertical di­
rection, and smaller cracks located in horizontal direction.

A limited number of false positives were also observed. An example 
was labelled using a yellow box in Fig. 12(a). Those regions are gaps 
between the specimen and surrounding holder as a result of shrinkage 
during heating, other than surface crack. These regions exhibit visual 
characteristics similar to cracks, which may lead to ambiguity in auto­
mated detection. However, these false positives are limited in number, 
and the total detected region size of false positives is relatively small 
compared to the entire detected crack region, possibly 1% or less. 
Therefore, it is considered that these false positives have a negligible 
impact on the overall measurement results.

The measured result on total crack area and total crack length is 
shown in Fig. 12(b). Except for the initial fluctuation period for about 1s, 
which is caused by the smoothing of segmentation mask during the 
detection procedure, the measured crack area and total crack length 
remain relatively stable throughout the video. The crack area is about 
10,000 mm2, which accounts for about 16% of the original heated sur­
face area with surface of 62,500 mm2. The crack length is about 
1780 mm.

The measured crack width data during the entire duration of the 
video shows in Fig. 12(c). The spatial mean width, spatial medial width, 
and effective width (crack area/crack length) shows similar value and 
fluctuation pattern during the entire duration. The value is approxi­
mately 6 mm between 0 and 8 s, then decreases slightly after 8 s, 
reaching about 5 mm by the end of the video. The temporal average of 
the crack width is about 5.7 mm. The three crack width metrics also 
show similar results. Although phenomenon like crack closure may 
cause changes in the shape of char layer during heating, they are un­
likely to produce such large fluctuations in the overall crack measure­
ments within such a short period. Therefore, this temporal variation is 
more likely to be caused by measurement errors, such as segmentation 
drift. Time averages of measured crack dimension were summarized in 

Table 5 
Summary of the time-averaged measured crack dimensions.

Type
Area 
[mm2]

Length 
[mm]

Effective 
crack width 
[mm]

Spatial 
mean width 
[mm]

Spatial 
median 
width[mm]

Value
10056.13
1783.98
5.65
5.72
5.60

9 
```

### Detected grid for Table 5

| Type | Area<br>[mm2] | Length<br>[mm] | Effective<br>crack width<br>[mm] | Spatial<br>mean width<br>[mm] | Spatial<br>median<br>width[mm] |
| --- | --- | --- | --- | --- | --- |
| Value | 10056.13 | 1783.98 | 5.65 | 5.72 | 5.60 |

## PDF Page 010

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Table 5.

The measured crack width distribution at t = 5.0s was shown in 
Fig. 12 (d) as an example. Most of the sampled and measured crack 
width is within the range of 4.5~9.0 mm. In addition, there are a small 
number of locations where the width is less than 3.5 mm or greater then 
10 mm.

4.3. Comparison with previously reported crack dimensions

To further analyze the measured crack dimension data, the time 
averages of measured crack data was compared with previously re­
ported data on crack dimensions. However, it should be noted that it is 
difficult to conduct a direct quantitative comparison with previous 
studies. Crack dimensions are considered to depend on various kinds of 
factors. This includes factors like wood species [32], heating intensity 
[20], specimen size [32], density [33], or even air pressure [34]. It is 
difficult to find previous studies conducted under experimental condi­
tions completely identical to the experiment shown in Section 4. This 
comparison is used as a reference, to examine whether the measured 
results fall within a reasonable range.

Most existing studies on crack dimension measurement have re­
ported results on crack width. Makino et al. [31] conducted CT scanning 
on a cedar specimen after ISO 834 exposure for 60 min and measured the 
crack width. This specimen was the same one shown in the video case in 
Section 4. They found that average crack width of this specimen was 
approximately 7.8 mm. Considering that the measurements in this study 
were conducted during the experiment, the crack width obtained in this 
study can be regarded as within a reasonable range. Harun et al. [35] 
measured the crack evolution of a wood specimen longer than 4m under 
a one-sided methanol pool fire exposure. The average heat temperature 
is about 845◦C. Their results showed that the crack width increased with 
heating time. Crack width reached about 5.8 mm at 20 min and 9.2 mm 
at about 30 min. These values are in the same order of magnitude 
compared to results in this research. Harada et al. [9] measured the 
crack width of GLT larch specimen after ISO 834 exposure using laser 
distance meter. They found that the average width for a specimen under 
120 min heating and 180 min cooling is 5.8 mm. This result is also 
comparable to the result obtained in this study. For results reported in 
cone calorimeter experiments, the width is generally smaller. Chu et al. 
[19] conducted cone calorimeter heating experiment at 30 kW/m2 in­
tensity using pine specimen. They observed the specimen from circular 
opening of the cone heater. They reported an average crack width of 
about 2 mm, which is smaller than the results of this research. However, 
this difference may be mainly attributed to the smaller specimen size 
(10cm × 10 cm) used in their experiment. According to Komatsu et al. 
[36], there is a positive correlation between crack interval and side 
length for rectangular specimen. Therefore, smaller specimens may 
develop denser cracks. The smaller crack spacing reduces the displace­
ment associated with the propagation of each crack, which may result in 
smaller crack width.

Some studies have also reported measurements of crack length and 
crack area. The total crack length and crack area at the end of cone 
calorimeter experiment reported in Chu et al. [19] is about 500 mm and 
750 mm2, respectively. Since the observation area was not reported in 
Ref. [19], it was estimated assuming that the observation diameter was 
equal to the specimen side length, and the total observation area is 
approximately 78.5 cm2. Based on this assumption, the total crack area 
can be estimated to account for approximately 10% of the total obser­
vation area in their research. This ratio is comparable to that observed in 
this study. The crack length per unit area was much larger than that 
observed in this study. This may relate to the denser cracks formed in 
smaller specimens, as discussed above. The results reported by Aguilar 
[20] showed that crack area accounted for approximately 5~10% of the 
total area, and this ratio increased with increasing heating intensity. 
Yang et al. [37] also showed that wood species also had a clear influence 
on crack area ratio. At the end of cone calorimeter experiment, crack 

area ratio is about 10% for balsa and about 30% for cypress, 
respectively.

In summary, the measurement results obtained in this study are 
generally within the range reported in previous studies. This supports 
the reasonableness of the measurement results obtained in this study.

5. Discussions

The application presented in Section 4 demonstrates that the pro­
posed model is capable of measuring crack length, width, and area under 
the high-temperature condition of fire resistance tests. The values ob­
tained for all three measurements were generally within the ranges re­
ported in previous research. Among these three values, the crack length 
measurement was relatively stable, whereas the crack width and area 
measurements remain at a certain degree of temporal fluctuation. These 
fluctuations might be caused by several reasons, for example, temporal 
variations in the detected crack regions. The possible reasons for these 
fluctuations and possible methods to decrease them are discussed below.

5.1. Measurement fluctuations

Since the duration of the video analyzed in Section 4 is relatively 
short (about 20s), the crack size should, in principle, remain essentially 
constant during this period. However, the measured crack dimensions 
indicate noticeable fluctuation over time, as observed in the results 
presented in Section 4.2. Since the measurement results in Section 3.3
only shows slight fluctuation, it can be inferred that the fluctuation 
observed in Section 4.2 is mainly caused by the complex optical con­
ditions in the high-temperature environment of the fire resistance test. 
Such conditions can lead to instability in the detected crack regions, 
thereby affecting the calculated crack length and crack width derived 
from these regions.

The three kinds of measurement results differ in both the magnitude 
and pattern of fluctuations. For the total crack length calculated via 
skeletonization, since the fluctuation in the detected region primarily 
affects the boundary, the length of the skeleton representing the crack 
region remains basically unchanged. Consequently, the calculated total 
crack length exhibits only minor variation. However, fluctuations in the 
boundary position may lead to variations in the detected area. Since the 
crack width is determined by the intersection between the skeleton 
structure normal and the boundary of the crack area, fluctuations in the 
crack area will also lead to variations in the measured width.

The time-averaged measurement results, temporal standard devia­
tion (TSD), and temporal standard error (TSE) of the crack size mea­
surement results during the entire duration of the video (except for the 
initial fluctuation period 0~1s) was shown in Table 6. The results show 
that, although the measurement curves exhibit fluctuations, the stan­
dard deviation is only about 5~10% of the average, indicating that 
overall variation is within an acceptable range. Moreover, the overall 
standard error is less than 1% of the average for all measurements. This 
suggests that, even under challenging optical conditions, the temporal 
average can provide relatively reliable results. Therefore, when applying 
the proposed model to crack measurement in high-temperature envi­
ronments such as fire resistance tests, it is better to partition the mea­
surement result on entire duration to segments, and compute segment- 
wise averages to improve measurement accuracy.

Table 6 
Time-averaged measurement result.

Temporal average
TSD
TSE

Area [mm2]
10056.13
660.31
28.36
Length [mm]
1783.98
81.42
3.50
Spatial mean width [mm]
5.65
0.45
0.02
Spatial median width [mm]
5.72
0.59
0.03
Effective width [mm]
5.60
0.78
0.03

10 
```

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

|  | Temporal average | TSD | TSE |
| --- | --- | --- | --- |
| Area [mm2] | 10056.13 | 660.31 | 28.36 |
| Length [mm] | 1783.98 | 81.42 | 3.50 |
| Spatial mean width [mm]<br>Spatial median width [mm]<br>Effective width [mm] | 5.65<br>5.72<br>5.60 | 0.45<br>0.59<br>0.78 | 0.02<br>0.03<br>0.03 |

## PDF Page 011

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

5.2. Reasons for segmentation mask instability

As noted in the previous section, the fluctuations in the measurement 
results are mainly caused by fluctuation in the segmentation mask of 
surface crack region. The fluctuation in the segmentation mask might be 
attributed to the following factors.

First reason for the fluctuation in segmentation mask is considered to 
be the instability in the rectified front view RoI video after the pre­
processing step. The homography transformation is estimated based on 
optical flow feature tracking, which is sensitive to illumination change 
and image quality. As a result, slight misalignment might occur across 
frames, leading to variations in the projected region, then subsequent 
detection and measurement instability.

The limited resolution of the input video also contributes to mea­
surement fluctuations. As mentioned in Section 4.1, the video analyzed 
in this chapter was recorded using a smartphone in 1080p mode. Since 
the RoI to be extracted (yellow box in Fig. 11(a)) occupies only a small 
proportion of the entire image, the effective resolution in RoI was 
considered to be limited. Due to the low image resolution, small varia­
tions in segmentation boundaries might lead to noticeable changes in 
pixel-level measurements. To reduce measurement errors, a higher 
resolution imaging may be considered. Since the crack detection model 
is trained and inferenced using 512×512 images, the effective pixel size 
of the RoI should be larger than this scale, for example 1024×1024 
pixels, to ensure sufficient overlap and precision. Considering that the 
RoI usually occupies only a portion of the full video frame, recording the 
specimen video in 1440p or 2160p mode is recommended to ensure 
adequate spatial resolution.

Overall, the observed fluctuations can be attributed to factors like 
preprocessing instability and image resolution limitations. Despite these 
factors, the proposed method still provides reasonable measurements at 
a global scale and remains effective for practical evaluation. From a 
practical perspective, stable camera positioning and high-resolution 
imaging while recording the target video are considered to be effec­
tive to reduce fluctuations in the crack detection result, and the corre­
sponding measurements.

5.3. Limitations and future works

In previous sections, the measurement result on crack dimension by 
proposed framework showed reasonable agreement with independent 
reference method, in a video of wood specimen recorded under normal 
temperature. The proposed method also successfully extracted and 
measured crack dimension data from a video clip of specimen under 
high temperature exposure. However, there are still some limitations of 
this research that should be noted.

The first limitation is about validation under high temperature. 
Although the proposed method was validated and showed reasonable 
agreement with reference measurement, the validation was conducted 
only under room temperature. No direct validation was performed 
under high-temperature conditions, which is comparable to those in the 
intended application scenarios. Direct validation for measurement by 
proposed method under high temperature conditions was considered to 
be essential in the future work.

The second limitation is about validation of cracks with complex 
structures. In the validation process of this study, measurement for 
cracks with complex structures was not validated. Future work may 
further validate these aspects.

The third limitation is related to the application case. The application 
procedure was conducted using a short video clip obtained from a fire 
resistance test. However, this case covered only a short segment of the 
fire resistance test and did not include other stages of crack development 
during the fire resistance test experiment, such as crack initiation. 
Future work should focus on conducting fire resistance tests and 
analyzing video of specimen surface during entire duration of the 
experiment using proposed method.

The fourth limitation is related to the training dataset of the deep 
learning model. The model has been applied in Section 3 and 4 to 
specimens that are completely different from the training images and 
achieved good detection results. However, the gap between the training 
IoU and the validation/test IoU still indicates a slight possibility of 
overfitting. Therefore, future work should focus on increasing the size 
and the diversity of the training set, to further improve the generaliza­
tion ability of the deep learning model.

The fifth limitation is related to crack width measurement. An 
empirical upper tail trimming threshold of 5% was used to reduce the 
influence of unusually large width measurement results, which may 
appear near junctions and branches of the crack skeleton, due to un­
stable normal direction estimation. However, this procedure may also 
remove some valid large width measurements. Future works should 
develop reliable methods to reduce the influence of complex structures 
(e.g. junctions) on crack width measurement.

6. Conclusions

To detect and measure the surface crack on charred layer of wood, a 
vision-based framework was proposed. The proposed framework uses 
frame-wise image processing and vertices tracing to extract the region of 
interest through the duration of the entire video. Deep learning-based 
image segmentation model was then used to extract the crack region 
from the processed video, then morphological analysis was conducted to 
extract crack dimensions like crack area, length, and width.

To validate the measurement accuracy, the proposed method was 
used to measure cracks on the surface of a larch specimen under room 
temperature. This specimen had previously been subjected to a fire 
resistance test. The results were then compared with independent 
reference measurements. Most of the differences in crack area, width 
and length measurements are within 10%, indicating reasonable 
agreement.

The proposed framework was then applied to a short video clip 
recorded during a fire resistance test. The video showed the surface of a 
GLT cedar specimen at about 19 min after heating started. The mea­
surement results showed that the temporal average for crack width is 
about 5.7 mm. This value for crack area is about 10,000 mm2, ac­
counting for about 16% of the total heated surface area. These results are 
generally consistent with those reported in previous studies.

Several directions for future work remain for this topic. For example, 
additional fire resistance tests should be conducted, and the specimen 
surface can be observed and analyzed using the proposed method. 
Measurement results of the model under high-temperature conditions 
should also be validated. In addition, more images of charred surface 
and cracks can be collected and used for model training, to improve the 
generalization ability of the deep learning model in the proposed 
framework.

CRediT authorship contribution statement

Anyang Sun: Writing – review & editing, Writing – original draft, 
Validation, Software, Methodology, Investigation, Funding acquisition, 
Formal analysis, Conceptualization. Kazunori Harada: Writing – re­
view & editing, Supervision, Conceptualization. Daisaku Nii: Writing – 
review & editing, Methodology. Shoma Makino: Writing – review & 
editing, Resources.

Declaration of generative AI and AI-assisted technologies in the 
manuscript preparation process

During the preparation of this paper, the authors used ChatGPT for 
translation and language improvement. After using the tool, the authors 
reviewed and edited the content as needed and take full responsibility 
for the content of the publication.

11 
```

## PDF Page 012

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Appendix. Sensitivity analysis on the selection of RoI vertices

Acknowledgement

This research is financially supported by JSPS Grant-in-Aid for Early- 
Career Scientists, number JP 25K17732. The authors appreciate all the 
support received.

The region of interest (RoI) in this study was selected manually. Although points with clear features and easy identifiability were usually selected, 
operator-dependent errors might occur between different users. These operational errors in point selection might lead to variations in the mea­
surement results. This section analyzes the influence of operator dependent errors in vertex selection on crack measurement results.

1. Methodology

The analysis in this appendix used the same specimen video, and also the same RoI as in Section 3. Its four corner vertices were selected manually. 
After the corner vertices were selected, a random perturbation was added to each coordinate. This perturbation was conducted to simulate the 
operator-dependent errors in point selection. Three perturbation levels were used in this analysis, with range of ±5, ±10, and ±20 pixels. For each 
coordinate, the random perturbation value was generated within the corresponding range using the random number generation function in NumPy, 
the function numpy.random.randint. The perturbed coordinates were then used for tracking. Homography transformation based on perturbed co­
ordinates were applied to the video to obtain the processed video. Crack detection and crack measurement were then performed. Finally, the mea­
surement results obtained with coordinate perturbations were compared with those without perturbations.

The perturbation-and-measurement process was repeated 20 times for each kind of range. This leads to a total of 61 sets of measurement results, 
which is one without perturbation, 20 with limits of ±5 pixels, 20 with limits of ±10 pixels, and 20 with limits of ±20 pixels. The crack measurement 
results from these processed videos can be used to analyze the influence of random operator-dependent errors on the measurement results. For the 
crack dimension measurements of each video, the temporal average was calculated and used as the measurement result for that video.

2. Result and discussions

Summary of the measurement results are shown in Table A1. For the single measurement under the unperturbed condition, Table A1 reports the 
temporal average of the measurement results. For the repeated measurements under perturbed conditions, the average and standard deviation of the 
20 measurements were calculated and reported in the shape of average ± standard deviation.

Table A1 
Summary of the temporal average on crack measurement results

Perturbation
Area[mm2]
Length[mm]
Effective width[mm]
Spatial mean width [mm]
Spatial median width [mm]

0
9132.35
3857.51
2.37
2.42
1.99
±5 pixel
9114.64 ± 44.47
3825.40 ± 40.45
2.38 ± 0.02
2.42 ± 0.01
1.99 ± 0.02
±10 pixel
9083.92 ± 61.86
3808.69 ± 36.47
2.39 ± 0.02
2.42 ± 0.02
1.99 ± 0.02
±20 pixel
9062.92 ± 132.57
3777.44 ± 75.72
2.40 ± 0.02
2.44 ± 0.03
2.01 ± 0.03

The results in Table A1 show that the difference between the perturbed and unperturbed measurements generally increases as the perturbation 
range increases. However, even under the largest perturbation condition of ±20 pixel in Table A1, the relative difference from the unperturbed 
measurement is only 1~2%. Therefore, the influence of random perturbations, or the operator dependent errors simulated by these perturbations, on 
the measurement results can be considered limited.

Data availability

Data will be made available on request.

References

[1] K.O. Davidsson, J.B.C. Pettersson, Birch wood particle shrinkage during rapid 

pyrolysis, Fuel 81 (3) (2002) 263–270, https://doi.org/10.1016/S0016-2361(01) 
00169-7.
[2] M. Bellais, K.O. Davidsson, et al., Pyrolysis of large wood particles: a study of 

shrinkage importance in simulations, Fuel 82 (12) (2003) 1541–1548, https://doi. 
org/10.1016/S0016-2361(03)00062-0.
[3] A. Sun, K. Harada, et al., Numerical model investigating heat and mass transfer of 

wood during the heating and cooling period of fire, Int. J. Fire Sci.Eng. 39 (1) (Mar. 
2025) 28–44, https://doi.org/10.7731/KIFSE.f03f9a8c.
[4] K. Harada, A. Sun, et al., Burning behaviour of GLT walls during cooling period 

after ISO 834 exposure in a small furnace, Fire Technol. 60 (4) (2024) 2539–2557, 
https://doi.org/10.1007/s10694-023-01483-8.
[5] S. Renard, T. Gernay, et al., Parametric experimental study on GLT columns 

stability during natural fire tests including the cooling phase. Proceedings of the 

13th International Conference on Structures in Fire, 2024, pp. 1443–1453, no. 
June.
[6] D.K. Shen, S. Gu, et al., Analysis of wood structural changes under thermal 

radiation, Energy Fuels 23 (2) (2009) 1081–1088, https://doi.org/10.1021/ 
ef800873k.
[7] International Standard Organization, ISO5660-1 reaction-to-fire Tests — Heat 

Release, Smoke Production and Mass Loss Rate, vol 2015, 2015.
[8] K. Li, M. Mousavi, et al., Char cracking of medium density fibreboard due to 

thermal shock effect induced pyrolysis shrinkage, Fire Saf. J. 91 (April) (2017) 
165–173, https://doi.org/10.1016/j.firesaf.2017.04.027.
[9] K. Harada, A. Sun, et al., Experiments on burning and dropping of char layer of 

timber walls heated by ISO834 and cooled down (part 1-3), in: Proceeding of the 
JAFSE Annual Symposium, 2023, pp. 129–134.
[10] ISO834: Fire-Resistance Tests — Elements of Building Construction, International 

Organization for Standardization, 1999.
[11] Y. Wu, S. Li, et al., Deep learning in crack detection: a comprehensive scientometric 

review, J. Infrastruc. Intell.Resilience 4 (3) (Sep. 2025), https://doi.org/10.1016/j. 
iintel.2025.100144.
[12] Y. Zhou, Y. Wang, et al., Automatic crack detection and segmentation of masonry 

structure based on deep learning network and edge detection, Structures 76 (Jun. 
2025), https://doi.org/10.1016/j.istruc.2025.108850.

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table A1

| Perturbation | Area[mm2] | Length[mm] | Effective width[mm] | Spatial mean width [mm] | Spatial median width [mm] |
| --- | --- | --- | --- | --- | --- |
| 0 | 9132.35 | 3857.51 | 2.37 | 2.42 | 1.99 |
| ±5 pixel | 9114.64 ± 44.47 | 3825.40 ± 40.45 | 2.38 ± 0.02 | 2.42 ± 0.01 | 1.99 ± 0.02 |
| ±10 pixel | 9083.92 ± 61.86 | 3808.69 ± 36.47 | 2.39 ± 0.02 | 2.42 ± 0.02 | 1.99 ± 0.02 |
| ±20 pixel | 9062.92 ± 132.57 | 3777.44 ± 75.72 | 2.40 ± 0.02 | 2.44 ± 0.03 | 2.01 ± 0.03 |

## PDF Page 013

```text
A. Sun et al.                                                                                                                                                                                                                                      
Fire Safety Journal 167 (2027) 104978 

[13] K. Li, F. He, et al., Automatic crack detection in civil infrastructure based on a 

hybrid fine tuned MnasNet and adaptive patching, Sci. Rep. 15 (1) (Dec. 2025), 
https://doi.org/10.1038/s41598-025-28604-3.
[14] R. Pandey, A. Achara, TrueDeep: a systematic approach of crack detection with less 

data, Expert Syst. Appl. 242 (May 2024), https://doi.org/10.1016/j. 
eswa.2023.122785.
[15] Q. Zou, Z. Zhang, et al., DeepCrack: learning hierarchical convolutional features for 

crack detection, IEEE Trans. Image Process. 28 (3) (Mar. 2019) 1498–1512, 
https://doi.org/10.1109/TIP.2018.2878966.
[16] L. Zhang, F. Yang, et al., Road crack detection using deep convolutional neural 

network. IEEE International Conference on Image Processing, 2016.
[17] S. Mohammadreza, S. Alireza, SUT-Crack: a comprehensive dataset for pavement 

crack detection across all methods, Data Brief 51 (2023) 1–8.
[18] S. Kulkarni, S. Singh, et al., CrackSeg9k: a collection and benchmark for crack 

segmentation datasets and frameworks. http://arxiv.org/abs/2208.13054, Aug. 
2022.
[19] W. Chu, J. Fang, et al., A novel methodology to gauge and quantify the surface 

cracks of burning timber, Fire Technol. (2025) 0123456789, https://doi.org/ 
10.1007/s10694-025-01761-7.
[20] B. Aguilar, P. Reszka, et al., Cracking quantification of wood exposed to constant 

heat fluxes, Fire Saf. J. 158 (Dec. 2025), https://doi.org/10.1016/j. 
firesaf.2025.104546.
[21] B.D. Lucas, T. Kanade, An iterative image registration technique with an 

application to stereo vision, in: Proceedings of the 7th International Joint 
Conference on Artificial Intelligence, 1981, pp. 674–679.
[22] J.-Y. Bouguet, Pyramidal Implementation of the Lucas Kanade Feature Tracker 

Description of the Algorithm, 2000.
[23] E. Xie, W. Wang, et al., SegFormer: simple and efficient design for semantic 

segmentation with transformers, in: 35th Conference on Neural Information 
Processing Systems (Neurips2021), 2021.
[24] A. Sun, K. Harada, et al., Experimental research on moisture transfer, burning and 

charring behavior of glue laminated larch under fire heating using cone 
calorimeter, Fire Technol. 60 (4) (2024) 2559–2579, https://doi.org/10.1007/ 
s10694-024-01545-5.
[25] A. Sun, K. Harada, et al., Influence of surface slot shape on the temperature rise and 

burning behaviour of wood under intense heating, in: 13th International 
Conference on Structures in Fire, Coimbra, 2024.

[26] A. Sun, K. Harada, et al., A mechanical model for surface cracking of wood under 

fire heating due to pyrolysis, in: 16th International Conference and Exhibition on 
Fire Science and Engineering, London, Jun. 2025.
[27] A. Sun, K. Harada, et al., Experimental approach of equivalent thermal 

conductivity measurement of charred layer containing cracks using cone 
calorimeter, in: Architecture Institute of Japan, Kinki Branch, Research Reports, 
2023.
[28] C. Guo, G. Pleiss, et al., On calibration of modern neural networks, in: Proceedings 

of the 34th International Conference on Machine Learning, 2017, pp. 1321–1330.
[29] T.Y. Zhang, C.Y. Suen, A fast parallel Algorithm for thinning digital patterns, 

Commun. ACM 27 (1984) 236–239.
[30] K. Harada, A. Sun, et al., Experiments on burning and dropping of char layer of 

timber walls heated by ISO 834 and cooled down (part 4~6), in: Proceedings of 
JAFSE Annual Symposium, Tokyo, May 2024.
[31] S. Makino, K. Harada, et al., A Study on the cracking behavior of various wood GLT 

during combustion, in: Summaries of Technical Papers of Annual Meeting, 
Architectural Institute of Japan, 2026.
[32] A. Rinta-Paavola, A. Ferrantelli, et al., Experimental observation of crack 

Formation on surface of charring timber, Fire Saf. J. (Jul. 2024) 104231, https:// 
doi.org/10.1016/j.firesaf.2024.104231.
[33] T. Chu, C. Fan, et al., Effect of structural characteristics on charring shrinkage and 

cracking of densified wood under radiative heatings, Fire Saf. J. 147 (Jul. 2024), 
https://doi.org/10.1016/j.firesaf.2024.104204.
[34] K. Li, Y. Zou, et al., Pressure effects on morphology of isotropic char layer, 

shrinkage, cracking and reduced heat transfer of wooden material, Proc. Combust. 
Inst. 38 (2021) 5063–5071, https://doi.org/10.1016/j.proci.2020.07.072.
[35] G. Harun, B. Chorlton, et al., The effects of radial cracks on the fire performance of 

heritage timber, Fire Mater. 47 (3) (2023) 386–399, https://doi.org/10.1002/ 
fam.3104.
[36] Teruhisa S. Komatsu, Shin-ichi Sasa, Pattern selection of cracks in directionally 

drying fracture, Jpn. J. Appl. Phys. 36 (1997) 391–395.
[37] J. Yang, A. Hamins, et al., Experimental and computational study on the glowing 

ignition of wood, Fire Mater. 47 (5) (Aug. 2023) 638–650, https://doi.org/ 
10.1002/fam.3089.

13 
```
