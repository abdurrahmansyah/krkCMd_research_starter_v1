---
paper_id: "LIT-056"
original_filename: "2024 Crack width and spacing measurement using deep learning and damage assessment for reinforced concrete non-structural wall.pdf"
original_relative_path: "papers/2024 Crack width and spacing measurement using deep learning and damage assessment for reinforced concrete non-structural wall.pdf"
original_pdf_sha256: "6c2ac9ccff6b066adadee7d8c08f190118cf693ee2946a93929ff4a4660c3d77"
title: "Crack width and spacing measurement using deep learning and damage assessment for reinforced concrete non-structural wall"
authors: "Kota Ohsasa"
year: 2024
journal_or_conference: "Case Studies in Construction Materials"
doi: "10.1016/j.cscm.2024.e03779"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Case Studies in Construction Materials 21 (2024) e03779 

Contents lists available at ScienceDirect

Case Studies in Construction Materials

journal homepage: www.elsevier.com/locate/cscm

Case study

Crack width and spacing measurement using deep learning and 
damage assessment for reinforced concrete non-structural wall

Kota Ohsasa a, Seiya Kamada a, Yuya Takase b,*

a College of Environmental Technology, Muroran Institute of Technology, Mizumoto 27-1, Muroran, Hokkaido, Japan
b College of Design and Manufacturing Technology, Muroran Institute of Technology, 27-1 Mizumoto 27-1, Muroran, Hokkaido, Japan

A R T I C L E I N F O

A B S T R A C T

Keywords:
Crack width
Crack spacing
Deep learning
Damage assessment
Image analysis

With technological advancements, the seismic resistance of reinforced concrete (RC) buildings 
has significantly increased. However, as the performance of structural members increases, 
damage to both structural and non-structural members becomes a severe challenge. To achieve 
sustainable development goals (SDGs) and a decarbonized society, damaged structures should be 
reused after large-scale earthquakes. In this study, deep learning (DL) was used for damage 
assessment in non-structural walls by investigating crack width and spacing. Images captured 
during previous loading tests for non-structural specimens were used as DL data. First, 12 DL 
models were designed using the parameters of a pre-trained model, a gradient descent method, 
and image extension, and these models were examined to determine the optimal model for crack 
detection. The model that used Xception and stochastic gradient descent method but not image 
extension performed better than the other models. Subsequently, a crack width measurement 
method was proposed, and the obtained values were similar to the crack widths measured using a 
crack gauge. However, the measured values were 1.67 times larger than those of the crack gauge. 
Additionally, a crack spacing measurement technique was proposed. The measured spacing was 
similar to that obtained through visual observation. However, when the distance between two 
cracks was small, the accuracy of the proposed technique decreased. Notwithstanding, the pro­
posed technique was efficient when numerous images were used. Finally, the relationship be­
tween the maximum shear force and concrete damage was investigated. The crack width was 
more affected by the rebar ratio than by the rebar spacing. By contrast, the crack spacing was 
affected more by the rebar spacing than by the rebar ratio. Additionally, the crack spacing 
significantly affected the maximum shear force. Therefore, rebar spacing should be considered in 
shear strength estimation. These results will help in damage assessment and developing a new 
shear strength equation for RC structural and non-structural walls.

1. Introduction

Technological progress has improved the seismic resistance of buildings. However, severe damage, such as cracking and spalling, 
has been reported in reinforced concrete (RC) structures following large-scale earthquakes, as shown in Fig. 1. Fig. 1(a) and (b) show 
the cracked non-structural wall and the damaged beam of the railway bridge, respectively. Such severe damage renders structures 
unusable. To ensure sustainable development goals (SDGs) and a decarbonized society, damaged structures should be reused after 

* Corresponding author
E-mail address: y.takase@muroran-it.ac.jp (Y. Takase). 

https://doi.org/10.1016/j.cscm.2024.e03779
Received 17 October 2023; Received in revised form 20 August 2024; Accepted 17 September 2024  

Available online 18 September 2024 
2214-5095/© 2024 The Author(s). 
Published by Elsevier Ltd. 
This is an open access article under the CC BY-NC license 
( http://creativecommons.org/licenses/by-nc/4.0/ ). 
```

## PDF Page 002

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

large-scale earthquakes. This requires damage assessments and repairs of damaged structures.

For damage assessment in RC structures, residual structural performance and repair effects should be investigated. Crack volume 
measurement is required for applying crack repair. Therefore, crack width and spacing are critical factors governing crack repair.

Several techniques for measuring crack widths have been proposed. For example, Silva et al. attempted to obtain accurate crack 
widths at arbitrary points on RC beams using a digital microscope with a resolution of 0.001 mm rather than a crack gauge [1]. Cheng 
et al. [2] presented a method for measuring the maximum crack width based on the horizontal displacement of earthquake-damaged 
RC columns and proposed an analytical solution for the damage index of RC columns using crack width. They also investigated the 
mechanical properties and crack resistance of RC beams via an analysis and experimental test [3]. Maio et al. analyzed crack width and 
spacing using an inter-element fracture model [4]. Tong et al. [5] measured the cracking load and shear capacity of an ultra-high 
performance concrete. Although crack gauges are generally used to measure crack widths, they can only measure cracks in local­
ized areas and are susceptible to human error. By contrast, image analysis provides quantitative and global measurements without 
human errors. Yoshitake et al. [6] developed a measurement and quantification system for concrete bugholes in tunnel-lining concrete 
using image analysis. Crack width has also been measured using image analysis by Wang and Takahashi. [7]

Nonetheless, measurement results obtained using image analysis can be affected by noise. In recent years, deep learning (DL) has 
emerged as a widely used technique in civil structures. Damage detection via DL can be classified into two types: object detection and 
semantic segmentation. In object detection [8–11], cracked and non-cracked areas are predicted, whereas in semantic segmentation, 
cracked pixels are predicted. [12–21] Herein, existing studies on object detection are reviewed. Laxman et al. [8] used a binary class 
convolutional neural network (CNN) model to detect cracks. Subsequently, crack depth was predicted using regression algorithms: 
integrating CNN, Random Forest (RF), and XGBoost. He et al. [9] detected road crack width using images from an unmanned aerial 
vehicle. Zhang et al. [10] detected tunnel defects using YOLO and calculated the prediction accuracy via model difference from 
YOLOv5 to v8. Li et al. [11] investigated the crack detection of concrete dams. Object detection is useful for detecting cracked zones or 
defects; however, crack width cannot be measured easily. Therefore, semantic segmentation is employed in this study.

Kang et al. [12] proposed an automatic crack detection, localization, and quantification method integrated for detecting cracked 
regions using a faster region convolutional neural network (Fast R-CNN) algorithm. Xiang et al. [13] proposed an automatic micro­
crack detection method based on super-resolution reconstruction and semantic segmentation. Han et al. [14] used a deep convolu­
tional neural network (DCNN) to detect cracks in concrete. Flah et al. [15] proposed an automated inspection model based on DL to 
detect defects in typically inaccessible areas of concrete structures. They subsequently achieved high accuracy in measuring the crack 
length, width, and angle of orientation. Liu et al. [16] proposed “DeepCrack,” a deep hierarchical CNN model, for pixel-wise crack 
segmentation prediction. They established an open crack detection dataset to evaluate the proposed method. Liu and Yeoh [17]
developed an automated approach to detect crack patterns for future structural condition assessments. The performance of SpeedyNet, 
which was employed for crack detection, was compared with those of CNN models, Xception, and GoogleNet [18]. DL has been used to 
detect alkali–silica reaction-induced cracks, and transfer learning methods have been employed in the training of the DL models to 
achieve enhanced performances [19]. Shi et al. detected pavement cracks using semantic segmentation. [20] Ali et al. reviewed studies 
on crack detection using DL. [21]

In addition to crack detection, DL has been applied to crack spacing and damage assessment. Elshafey et al. [22] used neural 
networks and equations that incorporated test parameters as tools to estimate crack spacing. They showed that concrete strength and 
element thickness did not affect crack spacing. Further, they proposed an equation to calculate crack spacing using three parameters: 
rebar diameter, rebar spacing, and concrete cover thickness. The meso-damage of concrete under uniaxial compression was investi­
gated using DL and X-ray computed tomography (CT). DL was employed to segment CT images, enabling accurate analyses of 
meso-damage [23].

An automated prompt method was presented for the post-earthquake assessment of reinforced concrete seismic walls (RCSW) using 

Fig. 1. Examples of damaged RC structures in Japan. These were repaired and continuously used.

2 
```

## PDF Page 003

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

the visual features of damage by Mansourdehghan et al. [24] They trained six machine learning methods, namely decision tree, RF, 
K-nearest neighbor, gradient boost, AdaBoost, and naïve Bayes, on crack pattern data to identify the performance levels of the 
damaged RCSWs. The best method was found to be RF, with an average accuracy of 81.4 %.

Rasul et al. [25] demonstrated a neural network-based prediction method for thermal crack width. They subsequently investigated 
the effects of parameters on thermal crack width. Long et al. [26] applied DCNN to predict the stress intensity factor at the crack tip. 
Pan et al. [27] developed a novel computer vision approach, referred to as a spatial channel hierarchical network (SCHNet), and used 
the Visual Geometry Group 19 (VGG19) as a CNN. Fotouhi et al. [28] used AlexNet to predict the automated classification of damage 
type and severity for laminated composite structures. Suenaga et al. [29] predicted the mechanical behavior of post-installed anchors 
using RF, XGBoost, LightGBM, and a neural network. As aforementioned, crack detection has been extensively investigated, with some 
studies investigating the effects of base models on prediction accuracy. For example, Tran et al. [30] compared Faster RCNN, ReinaNet, 
YOLOv7, and U-Net and pix2pix. Song et al. [31] used MobileNetV1, ResNet50, Deeplabv3, and U-Net. For a DL model, certain 
methods, such as a pre-trained model, a gradient descent method, and image extension, have been employed in addition to the base 
model. However, effects of a pre-trained model, a gradient descent method, and image extension have not been investigated.

In our previous studies, we tested RC non-structural walls [32–34], and the test results indicated that rebar spacing influences the 
maximum shear force. The specimens were analyzed using finite element analysis. The discrete crack model proved useful in the 
evaluation of the effect of rebar spacing. Although concrete damage assessment is crucial for evaluating the seismic performance of RC 
structures, the relationship between concrete damage and the maximum shear force has not sufficiently been investigated. Further­
more, crack width measurement techniques have been proposed in previous studies; however, crack spacing measurement techniques 
have rarely been investigated. Therefore, in this study, we proposed an optimal model for crack detection using DL and measurement 
techniques for crack width and spacing. First, we investigated the optimal DL model for crack detection using images of previous 
non-structural wall specimens. Then, measurement techniques for crack width and spacing were proposed. Finally, we discuss the 
effects of crack width and spacing on the maximum shear force of the non-structural walls.

2. Outline of loading test and proposed measurement technique

In this study, images captured in earlier tests [32] were used. This section provides a brief description of the test procedure.

2.1. Specimen and parameters

Table 1 presents the specimens, and Fig. 2 shows their dimensions and rebar arrangements. In this test, eight RC non-structural wall 
specimens with different rebar ratios and spacings were subjected to cyclic positive–negative shear loadings. We used two wall sizes: 
700 mm × 700 mm and 750 mm × 750 mm. The ranges of the rebar spacing d and rebar ratio ρ were 50–320 mm and 0.26–1.01 %, 
respectively.

2.2. Loading setup

The elevation and overall view of the loading setup are shown in Fig. 3. The L-shaped steel beam was maintained parallel during the 
application of shear forces using two vertically set actuators. The drift angles of each cycle were ±0.1, ±0.2, ±0.3, ±0.4, ±0.5, and 
±0.6 × 10–2 rad. The crack widths were measured by using a crack gauge at several points for each specimen.

2.3. Photography methods and conditions

The basic specifications of the photographs are presented in Table 2. Two normal high-resolution single-lens reflex cameras (Canon 
EOS Kiss X9) with an effective pixel count of approximately 24.2 megapixels (6000 × 4000 pixels in digital data) and an APS-C sensor 
size were used [33,34]. In addition, a standard zoom lens (Canon EF–S18–55 mm) with a variable focal length was used. Fig. 4 shows 
the conditions under which the specimens were photographed. Because the wall dimensions were 750 mm × 750 mm and 700 mm ×
700 mm, the two cameras were used to measure the crack widths between 0.1–0.2 mm. One camera was used to photograph an area of 
the wall measuring 840 mm × 560 mm, as shown in Fig. 4. Therefore, the unit length per pixel lp was 0.14 mm/pixel.

Table 1 
Specimen parameters [32].

Specimen ID
Wall Dimension (mm × mm)
Wall rebar arrangement
Rebar spacing d (mm)
Rebar ratio ρ (%)

S110
750 × 750
1-φ6
110
0.29
S220
2-φ6
220
0.29
S280
1-φ10
280
0.26
M200
2-φ6, 1-φ10
200
0.52
L130
700 × 700
1-φ13
130
1.01
M50
1-φ6
50
0.63
M320
1-φ16
320
0.62
SS180
1-φ6
180
0.18

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Specimen parameters [32]. |  |  |  |
| --- | --- | --- | --- |
| Specimen ID Wall Dimension (mm × mm) | Wall rebar arrangement | Rebar spacing d (mm) | Rebar ratio ρ (%) |
| S110 750 × 750 | 1-φ6 | 110 | 0.29 |
| S220 | 2-φ6 | 220 | 0.29 |
| S280 | 1-φ10 | 280 | 0.26 |
| M200 | 2-φ6, 1-φ10 | 200 | 0.52 |
| L130 700 × 700 | 1-φ13 | 130 | 1.01 |
| M50 | 1-φ6 | 50 | 0.63 |
| M320 | 1-φ16 | 320 | 0.62 |
| SS180 | 1-φ6 | 180 | 0.18 |

## PDF Page 004

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 2. Specimen dimensions and rebar arrangements. The left and right sides specimens are L130 and S110, respectively (unit: mm).

Fig. 3. Loading setup for testing of non-structural wall.

Table 2 
Basic specifications of photograph.

Item
Specification

Image sensor type
Dual pixel/CMOS
Imate sensor size
22.3 mm × 14.9 mm
Effective pixels
Approx. 24.2 million pixels
Total number of pixels
Approx. 25.8 million pixels
Number of recording pixels
Large: 24 million (6000 × 4000) pixels
Sensitivity
ISO AUTO/ 100–25600
Shutter speed
1/4000–30 s
Lens configuration
10 groups and 12 elements
Number of aperture blades
7
Minimum shooting distance
0.25 m
Maximum magnification
0.25 times (at 55 mm)
Other
Simplified drip-proof construction

2.4. Crack detection using deep learning

In this study, semantic segmentation was employed to detect pixels with cracks from pictures captured during the tests. Table 3
presents the training environment and programs. To efficiently measure the cracked area, the original images of the specimen, which 
had 6000 pixels per side, were divided into 500 × 500 pixels, and 200 images were created by selecting only the cracked areas from all 
the images. In these images, pixels with cracks were visually labeled. To simplify the evaluation of each model, the number of training 
cycles was set to 15,000, which is the number at which the learning loss converges uniformly.

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Item | Specification |
| --- | --- |
| Image sensor type | Dual pixel/CMOS |
| Imate sensor size | 22.3 mm × 14.9 mm |
| Effective pixels | Approx. 24.2 million pixels |
| Total number of pixels | Approx. 25.8 million pixels |
| Number of recording pixels | Large: 24 million (6000 × 4000) pixels |
| Sensitivity | ISO AUTO/ 100–25600 |
| Shutter speed<br>Lens configuration | 1/4000–30 s<br>10 groups and 12 elements |
| Number of aperture blades | 7 |
| Minimum shooting distance<br>Maximum magnification<br>Other | 0.25 m<br>0.25 times (at 55 mm)<br>Simplified drip-proof construction |

## PDF Page 005

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 4. Photography setup. The right figure shows the range by one camera (unit: mm).

Table 3 
Learning environment and programs.

Item
Specification

Software
Python
OS
Windows 11 Home 64-bit
GPU
Boosting clock1815MHz (8 GB)
CPU
3.7 GHz (20 CPUs)
Main memory (RAM)
32 GB
Classification methods
Semantic segmentation (SS)
SS method
DeeplabV3+
Source image
66 sheets
Processed images for study
200 sheets

As discussed in Section 1, we investigated the effects of a pre-trained model,a stochastic gradient descent method, and image 
extensions. Therefore, different learning conditions were employed to investigate these effects. Pre-trained models are those that have 
been trained in advance to detect image features such as straight lines and edges. In this study, Mobilenetv2 and Xception were used. 
Subsequently, a stochastic gradient descent method (SGDM) was used to converge the weight of the CNN. Adam, SGDM, and RMSprop 
as representative SGDM methods. Image extension was used to increase prediction accuracy; thus, models with and without image 
extensions were compared. Table 4 presents the combinations of the learning models. The 12 models, labeled A to L, were investigated. 
Only DeeplabV3+ was used in the base model.

2.5. Proposed method for measuring crack width

In this study, crack width was measured via image analysis. The measurement technique is shown in Fig. 5.
In existing studies, crack widths were measured using image analysis. After detecting the cracked pixels using DL, some techniques 
were proposed. Flah et al. [15] considered crack width as the horizontal and vertical distance of the boundaries of cracked pixels for 
cracks in vertical and horizontal directions, respectively. Liu and Yeoh [35] drew a circle between the boundaries of cracked pixels and 
considered the radius as the crack width. In the studies [7,31,36], many lines were drawn between the boundaries of cracked pixels, 
and the minimum length was considered the crack width. A similar method was used in our study. To scan the target pixels, all the 

Table 4 
Learning models.

Model ID
Pre-trained Model
Stochastic gradient descent method
Image extensions

A
Mobilenetv2
Adam
Employed
B
SGDM
C
RMSprop
D
Adam
Non employed
E
SGDM
F
RMSprop
G
Xception
Adam
Employed
H
SGDM
I
RMSprop
J
Adam
Non employed
K
SGDM
L
RMSprop

5 
```

### Detected grid for Table 3

| Item | Specification |
| --- | --- |
| Software | Python |
| OS | Windows 11 Home 64-bit |
| GPU | Boosting clock1815MHz (8 GB) |
| CPU | 3.7 GHz (20 CPUs) |
| Main memory (RAM)<br>Classification methods | 32 GB<br>Semantic segmentation (SS) |
| SS method | DeeplabV3+ |
| Source image | 66 sheets |
| Processed images for study | 200 sheets |

### Detected grid for Table 4

| Model ID | Pre-trained Model | Stochastic gradient descent method | Image extensions |
| --- | --- | --- | --- |
| A | Mobilenetv2 | Adam | Employed |
| B |  | SGDM |  |
| C |  | RMSprop |  |
| D |  | Adam | Non employed |
| E |  | SGDM |  |
| F |  | RMSprop |  |
| G | Xception | Adam | Employed |
| H |  | SGDM |  |
| I |  | RMSprop |  |
| J |  | Adam | Non employed |
| K |  | SGDM |  |
| L |  | RMSprop |  |

## PDF Page 006

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 5. Crack width measurement method.

Fig. 6. Overview of SMR method.

6 
```

## PDF Page 007

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

pixels in the cracked area from the image wherein the crack was identified were considered. As shown on the right side of Fig. 5, the 
crack widths of each pixel were calculated in eight directions. Subsequently, the minimum value was considered the crack width of the 
pixel. The widths of all the pixels were analyzed from the image data and the maximum width was selected from all the values.

2.6. Proposed technique for measuring crack spacing

As discussed in Section 1, Elshafey et al. [22] constructed a DL model for predicting crack spacing. In this model, concrete strength, 
diameter of rebar, rebar spacing, and concrete thickness were learned using a neural network, and the predicted spacings were 
compared with the experimental spacings. However, the technique for measuring the experimental spacing was not described. Herein, 
we proposed a technique for measuring crack spacing. Fig. 6 shows the procedure for the proposed measurement technique. The 
proposed technique is referred to as spacing measurement using a moving replicated image (SMR). Because of the positive and 
negative loadings, the walls cracked in two directions. Therefore, the cracks were extracted in the same direction, as shown in Fig. 6(b). 
Subsequently, the average angle of the crack direction was calculated using regression analysis, as shown in Fig. 6(c). Next, the images 
were replicated and overlapped with the original image. Furthermore, as shown in Fig. 6(d) and (e), the replicated images moved 
above the original image in the vertical direction of the crack. When the replicated image was moved, the cracked pixels that over­
lapped on the two images were counted. These pixels are referred to as coincidence pixels.

Fig. 7 shows an example of the number of coincidence pixels (NCP) and moving distance (δm). As shown in Fig. 7, with δm = 0, NCP is 
the largest because the two images overlap perfectly. As δm increases, NCP decreases and then increases again. In this study, the value of 
δm at the first peak is considered the crack spacing.

3. Results of test and crack measurement

3.1. Failure mode and load-deformation curves

Fig. 8 shows the test results [32]. The load–deformation curves of the specimen are shown in Fig. 8(a), with the maximum load 
marked. For S110, the peak shear load was reached at R = 0.23 × 10–2 rad. After the peak load, cracks expanded rapidly and 
deformation increased rapidly at R = 0.5 × 10–2 rad. For all the specimens, the shear load peaked at R = 0.2–0.5 × 10–2 rad and the 
specimen failed at R = 0.5 × 10–2 rad, indicating that the specimens failed in shear. For S220, the load gradually decreased after the 
peak load, indicating that the specimen failed with the compression strut. Among the specimens, SS180 had the lowest maximum shear 
stress and the lowest number of cracks.

Fig. 8(b) shows the ultimate crack patterns and crack width measurement positions. As indicated in the figures, diagonal cracks 
were generated in all the specimens. SS180, which has the lowest rebar ratio, exhibited the fewest cracks. Conversely, S110 and M50, 
which had smaller rebar spacing than the other specimens, had a greater number of cracks, resulting in a smaller distance between the 
cracks.

As aforementioned, crack widths were measured at some point using a crack gauge. The number of points selected ranged from 6 to 
22 for each specimen. In SS180, because the number of cracks was small, the number of measurement points was the lowest. 
Meanwhile, in M50, many cracks were generated, and consequently, the number of measurement points was the largest. In addition, 

Fig. 7. Cracks and coincidence pixels.

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 8. Test results.

8 
```

## PDF Page 009

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

these points were artificially selected. Thus, the blue points in Fig. 8(b) indicate the maximum crack width points; however, a wider 
crack width point may be observed in the other area.

3.2. Optimal learning model

The evaluation indices for class classification were first explained to determine the optimal model. A confusion matrix was used to 
evaluate the results of the class classification. Fig. 9 shows the confusion matrix and class classification results. The results are classified 
as true positives (TP), false negatives (FN), false positives (FP), and true negatives (TN).

The confusion matrix was used to calculate accuracy, precision, and recall, which were used to evaluate the prediction results. 
Accuracy is the percentage of correct predictions; a higher accuracy indicates better performance. The accuracy was calculated using 
the following equation: 

Accuracy =
TP + TN
TP + TN + FP + FN,
(1) 

Precision is the ratio of TP to the predicted positive value (TP + FP). As precision increases, the number that is incorrectly classified 
as positive decreases. 

Precision =
TP
TP + FP,
(2) 

Recall is the ratio of TP to actual positives. As the recall increases, the number of overlooked positives decreases. 

Recall =
TP
TP + FN,
(3) 

Fig. 10 shows the evaluation results for each model. The accuracy and precision of models G and J are extremely low. Therefore, 
these models cannot predict positive cases. In models A, B, C, and L, the values of recall were larger than those of precision because the 
number of FP was large and that of FN was small. Therefore, the oversight of the cracked pixels was high, and the prediction results 
were unreliable, rendering these models inappropriate for assessing damaged structures. By contrast, in models B, E, F, H, I, and K, the 
values of precision were larger than those of recall, indicating low oversight of cracked pixels. Model K had a good balance between 
precision and recall. Therefore, it was selected as the optimal model for this study. The results of crack detection using model K are 
shown in Fig. 11. The precision and recall values of model K were approximately 0.7. In the previous literature [20,30], these values 
were within the range of 0.56–0.84. Therefore, the prediction accuracy of model K is within the range in these studies.

Furthermore, based on these images, we proposed methods for measuring crack width and spacing.

3.3. Crack width results

Fig. 12 compares the crack width measurement results obtained via image analysis with those obtained using a crack gauge. Fig. 12
(a) shows the crack width at the location of crack gauge measurements, in which the maximum widths were recorded as shown in Fig. 8
(b). The analytical crack widths shown in Fig. 12 (b) are the maximum values in the results of image analysis.

As shown in Fig. 12 (a), the analytical crack widths are scattered with a coefficient of variation CV of 23 %. In addition, these values 
are larger or smaller than the crack width measured using the crack gauge. Meanwhile, as shown in Fig. 12 (b), most of the analytical 
crack widths are larger than the crack widths measured using the crack gauge. For the average, the analytical results are 1.67 times of 
those of the crack gauge from the regression analysis. Therefore, the values measured by the crack gauge may not represent the 
maximum crack width. By contrast, the analytical crack width obtained via image analysis had the maximum value for all pixels. 
Generally, the locations of maximum crack width cannot easily be determined; however, the maximum values can be obtained easily 
from the analytical results. Therefore, although the analytical values were slightly larger than the crack gauge values, the maximum 
values of the analytical crack widths were used in this study. In addition, the correlation coefficient (COC) between the two mea­
surement methods was 0.85, indicating that the two values were similar.

3.4. Accuracy of SMR

To verify the accuracy of the SMR, the results of the SMR were compared with those of the visual observation technique for crack 

Fig. 9. Examples of confusion matrix and class classification.

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 10. Model evaluation results.

Fig. 11. Results of crack detection using deep learning model K.

spacing, as shown in Fig. 13. For observation, the coordinates of the principal crack edges were selected, as shown in Fig. 13 (b), and 
lines were drawn through two points, as shown in Fig. 13 (c). Subsequently, a perpendicular line was drawn from the center point of 
one crack line to the other, as shown in Fig. 13 (d) and (e). The length in the perpendicular direction corresponds to the crack spacing. 
Fig. 14 shows a comparison between the SMR and visual observation. The COC of the measurements using both methods was 0.71, 
indicating that the SMR values corresponded approximately to the measurement values of the visual observation technique. However, 
for the three points in Fig. 14, the SMR results were significantly lower than those of the visual observation, with expected COCs for 
these three parameters of 0.99.

Fig. 15 shows the images wherein the SMR could not accurately measure the spacing. As shown in Fig. 15, two cracks are partially 
generated at short distances from each other. However, these cracks are considered to have been generated by the same stress. 
Therefore, in the visual observation, two distant cracks were used to measure crack spacing. The light blue arrow in Fig. 15 represents 
the spacing. In such a case, the second peak of the Ncp–δm curve is the crack spacing, which should be determined via visual 
observations.

When cracks are generated at a close distance, an SMR may not accurately measure the spacing; therefore, visual observation is 
necessary. However, for most points in Fig. 14, the SMR can reasonably measure the spacing, rendering the proposed technique useful 

10 
```

## PDF Page 011

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 12. Comparison of crack widths.

Fig. 13. Visual observation technique for crack spacing.

11 
```

## PDF Page 012

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 14. Comparison of SMR method and visual observation.

Fig. 15. Example of failure for accurately measuring crack spacing of S280.

for measuring crack spacing when many images are analyzed.

4. Discussion

4.1. Relationship between crack width and specimen parameters

Fig. 16 (a) and (b) compare the crack width with the rebar spacing and ratio for R = 0.2 and 0.4 × 10–2 rad, respectively, using the 
test results from the positive side. When R is greater than 0.2 × 10–2 rad, cracks can be detected using the DL model, however the new 
crack generation was almost complete for R = 0.4 × 10–2 rad. Therefore, these R values were used in these figures. Fig. 16 (a) shows 
that the COC for the rebar ratio and spacing are –0.75 and 0.49, respectively. In addition, the COC for the rebar ratio and spacing in 
Fig. 16 (b) are –0.90 and 0.36, respectively. These results indicate that the crack widths were more affected by the rebar ratio than by 
the rebar spacing. Based on these results and using regression analysis, we obtained the following equations: 

ω =
1.66e−0.72pforR = 0.2 × 10−2rad,
(4) 

ω =
3.10e−1.06pforR = 0.4 × 10−2rad,
(5) 

where ω is the crack width and ρ is the rebar ratio. The COCs in Eqs. (4) and (5) are 0.76 and 0.88, respectively. Thus, ω is expressed as 
an exponential function of ρ.

4.2. Relationship between crack spacing and specimen parameters

Fig. 17 (a) and (b) compare the crack spacing with the rebar ratio and the spacing with R = 0.3 and 0.4 × 10–2 rad, respectively. 

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 16. Effect of rebar ratio and spacing on crack width.

When R = 0.3 × 10–2 rad, the second crack was generated, except for SS180, enabling the measurement of the crack spacing. Fig. 17 (a) 
shows that the COCs for the rebar ratio and spacing are 0.07 and 0.75, respectively. In addition, Fig. 17 (b) shows COCs of –0.20 and 
0.66, respectively. These results suggest that rebar spacing has a greater effect on crack spacing than rebar ratio. However, the results 
for S220 were irregular. The crack spacing of S220 was narrow, although the rebar spacing was 220 mm, which was a medium value. 
Thus, the crack spacing in S220 was considered to be irregular.

As discussed in Section 4.1, using regression analysis, the following equation can be obtained for R = 0.3 and 0.4 × 10–2 rad: 

s
=
1.53d,
(6) 

where s is the crack spacing, and d is the rebar spacing. The COCs between the crack spacing and rebar spacing are 0.75 and 0.66 for R 
= 0.3 and 0.4 × 10–2 rad, respectively. In addition, except for S220, the COCs are 0.98 and 0.99 for R = 0.3 and 0.4 × 10–2 rad, 
respectively. Thus, crack spacing can be evaluated using a linear function of rebar spacing.

4.3. Verification of proposed equation

In this section, the proposed equations are discussed using all the specimens used in this study and some specimens used in previous 
studies. Fig. 18 compares the calculated values with the test results for the crack width and spacing. In Fig. 18 (a), Eq. (4) is used for R =
0.2–0.3 × 10–2 rad. and Eq. (5) is used for R = 0.4 × 10–2 rad. and higher values. For crack spacing, Eq. (6) is used for all specimens. 
Additionally, crack widths measured in previous literature [7,37–39] are included. These studies were selected because they estab­
lished the relationship between crack width and drift angle. Table 5 presents the details of previous specimens.

First, we consider Fig. 18 (a), which shows the test results for R = 0.2–0.6 × 10–2 rad. As aforementioned, cracks could be detected 

13 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 17. Effect of rebar ratio and rebar spacing on crack spacing.

using the DL model when R = 0.2 × 10–2 rad, and the second cracks were observed for R = 0.3 and 0.4 × 10–2 rad. A shear failure 
occurred at R = 0.5 and 0.6 × 10–2 rad.

At R = 0.2 × 10–2 rad, the calculated crack widths were larger than the measured value because Eq. (5) was obtained using the 
results with R = 0.4 × 10–2 rad. However, as R increases, the calculated values become consistent with the test results.

The standard deviation σ and CV of the ratio α between the calculated and test values were 0.87 and 59 %, respectively, whereas for 
only the test specimen in this study, these values were 0.18 and 19 %, respectively. Therefore, the previous specimens were shear 
walls, and on both sides of the wall, columns were attached. In addition, the wall sizes were larger than those of this study. Because of 
the difference, the crack widths of the specimens from previous studies were smaller than those of the specimens from this study. 
Therefore, the proposed crack width equations cannot easily be applied to the shear wall. However, these equations can be applied to 
non-structural walls with similar shapes as those employed in this study.

Then, Fig. 18 (b) is discussed. The proposed equation accurately estimated the test results except for S220. As mentioned in Section 
4.2, S220 has a small crack spacing to rebar spacing. As shown in Fig. 18 (b), the crack spacings measured in previous studies are also 
well estimated using the proposed equation. The standard deviation σ and CV of the ratio β between the calculated and test values are 
0.84 and 60 %, respectively, whereas, except for S220, these values are 0.41 and 40 %, respectively. Therefore, comparing the pro­
posed equation with the previous tests shows that S220 has an irregular crack spacing. In addition, the lowest value of β is 0.71 for W1. 
Thus, the proposed spacing equation can estimate an accuracy of 70 % or higher. Based on the above discussion, the proposed 
equations are useful for estimating crack spacing.

4.4. Relationship between maximum load and peak crack

As aforementioned, rebar ratio affects crack width, and rebar spacing affects crack spacing. In this section, the effects of cracking on 
Qmax are discussed. Fig. 19 compares Qmax with crack width and spacing.

Fig. 19 shows that the values for the crack ratio and spacing of COC are 0.13 and –0.77, respectively. These results indicate that, as 

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Fig. 18. Measured and calculated values of cracks.

Table 5 
Details of specimens in the previous literature [7,37–39].

Specimen ID
Wall dimension (mm × mm)
Wall rebar arrangement
Rebar spacing d (mm)
Rebar ratio ρ (%)
Wall thickness (mm)

T85-p05-D6W [37]
L1280 × H800
2-φ6
150
0.5
85
T85-p05-D6S [37]
1-φ6
75
T100-p10-D10-W [37]
2-φ10
145
1.0
100
T100-p10-D6-W [37]
2-φ6
65
S-D0 [38]
L1400 × H1000
2-φ6
40
1.32
120
W1 [39]
L2000 × H2000
2-φ6
100
0.32
200
W2 [39]
Non-ID [7]
L1350 × H780
2-φ10
100
1.43
100

Fig. 19. Maximum load and crack measurements.

the rebar ratio increases, Qmax increases slightly, and, as the rebar spacing increases, Qmax decreases significantly.

According to ACI-318 [40], the shear strength of wall Vn is expressed as follows: 

Vn
=
Vc + Vs,
(7) 

15 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| Details of specimens in the previous literature [7,37–39]. |  |  |  |  |
| --- | --- | --- | --- | --- |
| Specimen ID Wall dimension (mm × mm) | Wall rebar arrangement | Rebar spacing d (mm) | Rebar ratio ρ (%) | Wall thickness (mm) |
| T85-p05-D6W [37] L1280 × H800 | 2-φ6 | 150 | 0.5 | 85 |
| T85-p05-D6S [37] 1-φ6 75<br>T100-p10-D10-W [37] 2-φ10 145 1.0 100 |  |  |  |  |
| T100-p10-D6-W [37] 2-φ6 65<br>S-D0 [38] L1400 × H1000 2-φ6 40 1.32 120 |  |  |  |  |
| W1 [39] L2000 × H2000 | 2-φ6 | 100 | 0.32 | 200 |
| W2 [39]<br>Non-ID [7] L1350 × H780 2-φ10 100 1.43 100 |  |  |  |  |

## PDF Page 016

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

Vc
=
2λ
fcʹ
√

hdct,
(8) 

Vs
=
Avfytdct

,
(9) 

sr

where λ is the coefficient for a lightweight concrete, fc’ is specific concrete strength, h is the wall thickness, and dct is the distance from 
extreme compression fiber to the centroid of longitudinal tension reinforcement. Av is the area of the rebar, fyt is the yield strength of 
the rebar, and sr is the center-to-center spacing of the rebar. In these equations, rebar spacing is not used. However, the results obtained 
in this study show that rebar spacing also affects Qmax. Thus, we suggest that rebar spacing should be considered for accurate esti­
mation. Therefore, future studies should focus on constructing a new shear strength equation that considers rebar spacing. Additional 
tests are required to address this issue.

5. Conclusion

In this study, we proposed a DL model for detecting cracks and a technique for measuring crack spacing for non-structural RC walls. 
The accuracies of the proposed methods and the effect of damage on Qmax were discussed. The findings of this study are as follows.

1) Twelve DL models, labeled models A–L, were used for detecting cracks. Among these, model K, which used Xception and SGDM 
without image extension, was more effective than the other models.
2) A technique for measuring the crack width was proposed, and its results were compared with those obtained using a crack gauge. 
The COC between the two methods was 0.85, indicating that both methods had similar values. However, the values obtained using 
the proposed technique were 1.67 times greater than those measured using a crack gauge. Therefore, when a crack gauge is used, 
the crack widths are measured locally, resulting in possible inaccuracies.
3) In addition, we proposed a technique for measuring crack spacing and compared the results with those obtained through visual 
observation. The COCs were 0.71 and 0.99 for all test results, except for the low accurate values, respectively. Using the proposed 
technique, crack spacing could not be measured accurately when two cracks were close. Nonetheless, the proposed technique could 
analyze many images. Moreover, the proposed crack spacing equations reasonably estimated the test results of all the specimens 
used in this study and some specimens used in previous studies.
4) Unlike crack spacing, crack width was more influenced by the rebar ratio than by the rebar spacing. In addition, the proposed crack 
width equations could reasonably estimate the experimental crack width of the specimen used in this study; however, these could 
not be easily applied to the shear wall.
5) Crack spacing influenced the maximum shear force. The COC between Qmax and the spacing was –0.77 in the tests. Therefore, rebar 
spacing should be considered in shear-strength estimation. Future studies should focus on these aspects.

The findings of this study are expected to aid in damage assessment and the development of new shear strength equations for non- 
structural RC walls in the future.

CRediT authorship contribution statement

Yuya Takase: Conceptualization, Funding acquisition, Project administration, Writing – review & editing. Kota Ohsasa: Formal 
analysis, Investigation, Validation, Writing – original draft. Seiya Kamada: Formal analysis, Investigation.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to 
influence the work reported in this paper.

Data availability

The authors do not have permission to share data.

References

[1] S. Silva, H. Mutsuyoshi, E. Witchukreangkrai, Evaluation of shear crack width in i-shaped prestressed reinforced concrete beams, J. Adv. Concr. Technol. 6 

(2008) 443–458, https://doi.org/10.3151/jact.6.443.
[2] S. Cheng, H. He, B. Lan, Calculation theory and damage analysis on crack width of RC seismic-damaged columns, Structures 34 (2011) 3329–3344, https://doi. 

org/10.1016/j.istruc.2021.09.079.
[3] S. Cheng, H. He, Y. Chen, B. Lan, Capacity prediction and crack width calculation of RC beam strengthened with textile and modified concrete, J. Build. Eng. 69 

(2023) 106261, https://doi.org/10.1016/j.jobe.2023.106261.
[4] U. Maio, D, F. Greco, L. Leonetti, P. Blasi, N, A. Pranno, A cohesive fracture model for predicting crack spacing and crack width in reinforced concrete structures, 

Eng. Fail. Anal. 139 (2022) 106452, https://doi.org/10.1016/j.engfailanal.2022.106452.
[5] X. Tong, Z. Fang, X. Luo, L. Gong, Study on shear capacity of ultra-high performance concrete squat shear walls, Case Stud. Constr. Mater. 12 (2020) e00314, 

https://doi.org/10.1016/j.cscm.2019.e00314.

16 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
K. Ohsasa et al.                                                                                                                                                                                                        
Case Studies in Construction Materials 21 (2024) e03779 

[6] I. Yoshitake, T. Maeda, M. Hieda, Image analysis for the detection and quantification of concrete bugholes in a tunnel lining, Case Stud. Constr. Mater. 8 (2018) 

116–130, https://doi.org/10.1016/j.cscm.2018.01.002.
[7] Y. Wang, N. Takahashi, Evaluation of crack width distribution characteristics of RC wall using image processing, J. Struct. Constr. Eng. 86 (2021) 481–489, 

https://doi.org/10.3130/aijs.86.481.
[8] K. Laxman, C, N. Tabassum, L. Ai, Automated crack detection and crack depth prediction for reinforced concrete structures using deep learning, Constr. Build. 

Mater. 370 (2023) 130709, https://doi.org/10.1016/j.conbuildmat.2023.130709.
[9] X. He, Z. Tang, Y. Deng, G. Zhou, Y. Wang, L. Li, UAV-based road crack object-detection algorithm, Autom. Constr. 154 (2023) 105014, https://doi.org/ 

10.1016/j.autcon.2023.105014.
[10] C. Zhang, X. Chen, P. Liu, B. He, W. Li, T. Song, Automated detection and segmentation of tunnel defects and objects using YOLOv8-CM, Tunn. Undergr. Space 

Technol. 150 (2024) 105857, https://doi.org/10.1016/j.tust.2024.105857.
[11] J. Li, X. Lu, P. Zhang, Q. Li, Weak feature crack detection in high-resolution concrete dam surface image with LarkMNet, Measurement 238 (2024) 115327, 

https://doi.org/10.1016/j.measurement.2024.115327.
[12] D. Kang, S. Benipal, S, D. Gopal, L, Y.J. Cha, Hybrid pixel-level concrete crack segmentation and quantification across T complex backgrounds using deep 

learning, Autom. Constr. 118 (2020) 103291, https://doi.org/10.1016/j.autcon.2020.103291.
[13] C. Xiang, W. Wang, L. Deng, P. Shi, X. Kong, Crack detection algorithm for concrete structures based on super-resolution reconstruction and segmentation 

network, Autom. Constr. 140 (2022) 104346, https://doi.org/10.1016/j.autcon.2022.104346.
[14] X. Han, Z. Zhao, L. Chen, X. Hu, Y. Tian, C. Zhai, L. Wang, X. Huang, Structural damage-causing concrete cracking detection based on a deep-learning method, 

Constr. Build. Mater. 337 (2022) 127562, https://doi.org/10.1016/j.conbuildmat.2022.127562.
[15] M. Flah, A. Suleiman, R, M. Nehdi, L, Classification and quantification of cracks in concrete structures using deep learning image-based techniques, Cem. Concr. 

Compos. 114 (2020) 103781, https://doi.org/10.1016/j.cemconcomp.2020.103781.
[16] Y. Liu, J. Yao, J. Lu, R. Xie, L. Li, Deep Crack: A deep hierarchical feature learning architecture for crack segmentation, Neurocomputing 338 (2019) 139–153, 

https://doi.org/10.1016/j.neucom.2019.01.036.
[17] Y. Liu, J. Yeoh, K, W, Automated crack pattern detection from images for condition assessment of concrete structures, Autom. Constr. 128 (2021) 103765, 

https://doi.org/10.1016/j.autcon.2021.103765.
[18] A. Nguyen, C. Nguyen, L, V. Gharehbaghi, R. Perera, J. Brown, Y. Yu, H. Kalbkhani, A computationally efficient crack detection approach based on deep learning 

assisted by Stockwell transform and linear discriminant analysis, Structures 45 (2022) 1962–1970, https://doi.org/10.1016/j.istruc.2022.09.107.
[19] A. Nguyen, V. Gharehbaghi, N. Le, T, L. Sterling, U. Chaudhry, I, S. Crawford, ASR crack identification in bridges using deep learning and texture analysis, 

Structures 50 (2023) 494–1507, https://doi.org/10.1016/j.istruc.2023.02.042.
[20] M. Shi, H. Li, Q. Yao, J. Zeng, J. Wang, Vision based nighttime pavement cracks pixel level detection by integrating infrared visible fusion and deep learning, 

Constr. Build. Mater. 442 (2024) 137662, https://doi.org/10.1016/j.conbuildmat.2024.137662.
[21] R. Ali, J. Chuah, H, M. Talip, S, A, N. Mokhtar, A. Shoaib, M, Structural crack detection using deep convolutional neural networks, Autom. Constr. 133 (2022) 

103989, https://doi.org/10.1016/j.autcon.2021.103989.
[22] A. Elshafey, A, N. Dawood, H. Marzouk, M. Haddara, Predicting of crack spacing for concrete by using neural networks, Eng. Fail. Anal. 31 (2013) 244–359, 

https://doi.org/10.1016/j.engfailanal.2013.02.011.
[23] N. Li, Y. Zhao, Y. Xing, X. He, H. Li, Meso-damage analysis of concrete based on X-ray CT in-situ compression and using deep learning method, Case Stud. Constr. 

Mater. 18 (2023) e02118, https://doi.org/10.1016/j.cscm.2023.e02118.
[24] S. Mansourdehghan, K. Dolatshahi, M, A. Asjodi, H, Data-driven damage assessment of reinforced concrete shear walls using visual features of damage, J. Build. 

Eng. 53 (2022) 104509, https://doi.org/10.1016/j.jobe.2022.104509.
[25] M. Rasul, A. Hosoda, K. Maekawa, Prediction of maximum thermal crack width of RC abutments utilizing actual construction data and study on influential 

parameters using neural networks, Constr. Build. Mater. 260 (2020) 120477, https://doi.org/10.1016/j.conbuildmat.2020.120477.
[26] X. Long, Y, S. Zhao, K, C. Jiang, W. Li, P, C.H. Liu, Deep learning-based planar crack damage evaluation using convolutional neural networks, Eng. Fract. Mech. 

246 (2021) 107604, https://doi.org/10.1016/j.engfracmech.2021.107604.
[27] Y. Pan, G. Zhang, L. Zhang, A spatial-channel hierarchical deep learning network for pixel-level automated crack detection, Autom. Constr. 119 (2020) 103357, 

https://doi.org/10.1016/j.autcon.2020.103357.
[28] S. Fotouhi, F. Pashmforoush, M. Bodaghi, M. Fotouhi, Autonomous damage detection in visual inspection of laminated composite structures using deep learning, 

Compos. Struct. 268 (2021) 113960, https://doi.org/10.1016/j.compstruct.2021.113960.
[29] D. Suenaga, Y. Takase, T. Abe, G. Orita, S. Ando, Prediction accuracy of Random Forest, XGBoost, LightGBM, and artificial neural network for shear resistance of 

post-installed anchors, Structures 50 (2023) 1252–1263, https://doi.org/10.1016/j.istruc.2023.02.066.
[30] T. Tran, S, S. Nguyen, D, H. Lee, J, V. Tran, P, Advanced crack detection and segmentation on bridge using deep learning, Constr. Build. Mater. 400 (2023) 

132839, https://doi.org/10.1016/j.conbuildmat.2023.132839.
[31] L. Song, H. Sun, J. Liu, Z. Yu, C. Cui, Automatic segmentation and quantification of global cracks in concrete structures based on deep learning, Measurement 

199 (2022) 111550, https://doi.org/10.1016/j.measurement.2022.111550.
[32] M. Matsubayashi, Y. Takase, M. Mizoguchi, Shear strength and cracking behavior of reinforced concrete nonstructural walls, J. Asian Archit. Build. Eng. 21 

(2020) 380–392, https://doi.org/10.1080/13467581.2020.1838290.
[33] M. Takahashi, M. Matsubayashi, R. Kubota, Y. Takase, M. Mizoguchi, Assessment of crack property using image analysis for damaged estimation of RC non- 

structural wall, AIJ J. Technol. 25 (2019) 1133–1138, https://doi.org/10.3130/aijt.25.1133.
[34] S. Murakami, S. Kamada, Y. Takase, M. Mizoguchi, Consideration of crack width measurement of reinforced concrete structures by using plural deep learning 

models, AIJ J. Technol. 28 (2022) 673–678, https://doi.org/10.3130/aijt.28.673.
[35] Y. Liu, J. Yeoh, K, W, Robust pixel-wise concrete crack segmentation and properties retrieval using image patches, Autom. Constr. 123 (2021) 103535, https:// 

doi.org/10.1016/j.autcon.2020.103535.
[36] Y. Tang, Z. Huang, Z. Chen, M. Chen, H. Zhou, Novel visual crack width measurement based on backbone double-scale features for improved detection 

automation, Eng. Struct. 274 (2023) 115158, https://doi.org/10.1016/j.engstruct.2022.115158.
[37] T. Anabuki, K. Yonezawa, K. Naganuma, A quantification method of cracks on reinforced concrete shear walls, J. Struct. Constr. Eng. 86 (782) (2021) 598–607, 

https://doi.org/10.3130/aijs.86.598.
[38] T. Anabuki, K. Naganuma, A crack propagation index for reinforced concrete shear walls based on nonlinear finite element analysis, J. Struct. Constr. Eng. 87 

(793) (2022) 307–315, https://doi.org/10.3130/aijs.87.307.
[39] E. Fathalla, B. Ringeisen, M. Lenges, B. Mihaylov, Shear behaviour of full-scale squat shear walls with and without precast pre-walls, J. Adv. Concr. Technol. 22 

(2024) 86–102, https://doi.org/10.3151/jact.22.86.
[40] ACI 318–14, Building Code Requirements for Structural Concrete, American Concrete Institute, Farmington Hill, Michigan, 2014.

17 
```
