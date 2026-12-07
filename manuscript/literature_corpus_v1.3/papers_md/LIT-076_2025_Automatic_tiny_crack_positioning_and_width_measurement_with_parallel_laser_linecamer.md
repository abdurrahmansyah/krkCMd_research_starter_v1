---
paper_id: "LIT-076"
original_filename: "2025 Automatic tiny crack positioning and width measurement with parallel laser line‐camera system.pdf"
original_relative_path: "papers/2025 Automatic tiny crack positioning and width measurement with parallel laser line‐camera system.pdf"
original_pdf_sha256: "254e211d18b4ecee68404a0a7e9566241067b7625d5552e314758430ccb689e5"
title: "Automatic tiny crack positioning and width measurement with parallel laser line‐camera system"
authors: "Chaobin Li"
year: 2025
journal_or_conference: "Computer-Aided Civil and Infrastructure Engineering"
doi: "10.1111/mice.13420"
pdf_page_count: 18
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Received: 9 November 2024
Accepted: 6 January 2025

DOI: 10.1111/mice.13420

R E S E A RC H A RT I C L E

Automatic tiny crack positioning and width measurement
with parallel laser line-camera system

Chaobin Li
R. K. L. Su

Department of Civil Engineering, The
University of Hong Kong, Hong Kong,
P.R. China

Abstract

Quantifying tiny cracks is crucial for assessing structural conditions. Traditional
non-contact measurement technologies often struggle to accurately measure tiny

Correspondence
R. K. L. Su, Department of Civil
Engineering, The University of Hong
Kong, Hong Kong, P.R. China.
Email: klsu@hku.hk

crack widths, especially in hard-to-access areas. To address these challenges, this
study introduces an image-based, handheld parallel laser line-camera (PLLC)

system designed for automated tiny crack localization and width measurement
from multiple angles and safe distances. Established by processing parallel laser
strips, the camera coordinate system addresses crack positioning and pixel scale

Funding information
Research Grants Council, Grant/Award
Number: HKU R7027-18

distortion challenges typical in non-perpendicular photography. The determined
pixel scale enables accurate width measurement. An improved U-Net model

automatically identifies crack pixels, enhancing detection accuracy. Addition-
ally, the newly developed Equal Area algorithm enables the sub-pixel width

measurement of tiny cracks. Comprehensive laboratory and field testing demon-
strates the system’s accuracy and feasibility across various conditions. This
PLLC system achieves quantitative tiny crack detection in one shot, significantly

enhancing the efficiency and utility of on-site inspections.

1
INTRODUCTION

Due to the low tensile strength of concrete, cracks will
inevitably appear in aging infrastructure. The onset of tiny
cracks often evolves into extensive cracking, ultimately
leading to local or global structural deficiencies over time
(Zhao et al., 2022). For instance, surface cracks acceler-
ate rebar corrosion and expansion, causing concrete cover
bulging and spalling (Su & Zhang, 2019). This significantly
undermines the structural integrity and durability of con-
crete structures. Given these detrimental effects, periodic
crack inspections become crucial for assessing the cur-
rent structural condition, allowing for preemptive actions
to mitigate and prevent further damage. Traditional crack
detection methods rely on manual visual inspection, where

inspectors assess cracks using various measurement tools,
such as crack scales. However, these methods are prone to
subjective bias and are time-consuming, labor-intensive,
and sometimes hazardous (X. Liang, 2019; Rao et al., 2021).
Inspections in hard-to-reach locations, such as ceiling sof-
fits, are often based on the examiner’s experience, making
subjective assessments potentially unreliable. To address
these challenges and improve the efficiency of visual
inspections, computer vision techniques offer a more
objective and automated solution by extracting and ana-
lyzing crack information directly from inspection images
(X. Pan et al., 2023). Geometric crack characterization—
particularly width estimation—is crucial for preliminarily
assessing the integrity and condition of a structure or ele-
ment (Tang et al., 2023). Consequently, crack tracing and

This is an open access article under the terms of the Creative Commons Attribution-NonCommercial-NoDerivs License, which permits use and distribution in any medium,
provided the original work is properly cited, the use is non-commercial and no modifications or adaptations are made.
© 2025 The Author(s). Computer-Aided Civil and Infrastructure Engineering published by Wiley Periodicals LLC on behalf of Editor.

Comput Aided Civ Inf. 2025;40:1811–1828.
wileyonlinelibrary.com/journal/mice
1811
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
1812
LI and SU

width measurement are essential components of a stan-
dard inspection protocol. Developing an efficient approach
for crack localization and quantification is highly desirable
and of great interest to stakeholders.

Over the years, numerous image processing techniques
have been developed for crack detection, offering promis-
ing alternatives to the limitations of traditional human-
based inspection methods. These techniques include
edge detection, which mainly relies on filtering methods
(Abdel-Qader et al., 2003; Alaknanda et al., 2009), and
image thresholding, which leverages statistical gray-level
features and is often combined with other methods (Fujita
& Hamamoto, 2011; Oliveira & Correia, 2009). Addition-
ally, morphological operations, such as dilation, erosion,
opening, and closing, have enhanced these approaches
(Iyer & Sinha, 2006; Merazi-Meksen et al., 2014). Some
researchers have also explored traditional image-based
object detection pipelines, using manually selected feature
extraction methods and supervised classifiers. For exam-
ple, artificial neural networks have been used to differenti-
ate between cracked and uncracked surfaces by incorpo-
rating texture-based or gradient-based features (Z. Chen
et al., 2011; O’Byrne et al., 2014). While these methods
have shown effectiveness in controlled academic settings,
particularly with curated images, they often rely on man-
ually set parameters and may underperform in complex
real-world environments. Concrete surfaces are inherently
complex, and even straightforward images of cracks may
include artificial markings, moisture, and other extrane-
ous artifacts. Moreover, environmental factors such as
variations in light intensity and uneven illumination can
further degrade image quality. These challenges suggest
that image-based feature extraction and pattern classifi-
cation methods may struggle with the well-known issue
of generalization, necessitating the development of more
robust and adaptable approaches.

In response, convolutional neural network-based deep
learning has emerged as a superior alternative due to
its excellent generalization capabilities and ability to
autonomously extract detailed features from extensive
crack datasets (Cha et al., 2017). Deep learning-based seg-
mentation methods are particularly suitable for accurately
extracting and measuring crack patterns. These methods
leverage advanced encoder–decoder models, which bene-
fit from state-of-the-art image classification architectures
(Dung & Anh, 2019; Ronneberger et al., 2015). Numerous
researchers have developed specialized models for crack
detection (Siriborvornratanakul, 2023; Ye et al., 2023). For
instance, Zou et al. (2019) created the DeepCrack net-
work based on SegNet, achieving an F-score exceeding
0.87. Z. Q. Liu et al. (2019) demonstrated that U-Net offers
higher accuracy and robustness for crack segmentation
under varying conditions, making it highly suitable for

non-contact crack measurement. Ju et al. (2020) devel-
oped the CrackU-net model, an enhanced version of U-Net
and Fully Convolutional Network (FCN), achieving 99.01%
accuracy. Similarly, L. X. Zhang et al. (2021) improved
U-Net’s performance by integrating the generalized dice
loss (GDL), enhancing crack detection accuracy and
underscoring loss functions’ influence on segmentation
outcomes. Attention mechanisms have further advanced
crack detection by facilitating multiscale feature fusion
across layers, significantly improving accuracy (G. L. Zhu
et al., 2024). Chu et al. (2022) introduced Tiny-Crack-Net,
which integrates multiscale feature fusion with attention
mechanisms and achieved a 91.4% accuracy rate for detect-
ing cracks wider than 0.05 mm. Sun et al. (2024) proposed
the tiny attention mechanism within a U-shaped network
to address the challenge of shallow tiny crack features
being easily lost during encoding. Despite these advance-
ments, these methods primarily capture local information
and are limited in modeling long-range dependencies. Self-
attention mechanisms (Vaswani et al., 2017) have been
introduced to address this limitation. For example, Ong
et al. (2023) introduced a self-guided attention refine-
ment module in a feature pyramid network to enhance
crack details and reduce noise. Yao et al. (2024) pro-
posed CrackResU-Net, a modified U-Net with ResNet-34
and pyramid region attention, for better pavement crack
recognition. Han et al. (2024) proposed MambaCrackNet,
incorporating a novel vision Mamba block that achieved
state-of-the-art performance on two publicly available con-
crete crack benchmarks. However, the high computational
cost of self-attention limits its application in real-time
scenarios. Moreover, while the semantic segmentation
method produces 2D masks indicating crack locations in
the image, it does not provide the real-world coordinates
of the crack on the actual structure. Thus, further explo-
ration is needed to accurately determine crack locations for
monitoring purposes.

Following crack segmentation, characterizing crack
properties, such as crack width, is essential for practi-
cal applications and aids practitioners in assessment and
decision-making. For instance, the American Association
of State Highway and Transportation Officials (AASHTO)
bridge inspection manual (AASHTO, 2011) defines various
crack width thresholds as condition state limits and pro-
vides guidelines for maintenance scheduling. The primary
method for width estimation involves counting the num-
ber of pixels along the perpendicular orientation across
the crack (Sohn et al., 2005). This method requires posi-
tioning the camera perpendicular to the measured surface
and accurately measuring the shooting distance. To accom-
plish this, a remote robotic arm outfitted with cameras and
ultrasonic rangefinders has been developed to assess crack
widths and lengths on bridge components (Lee et al., 2011).
```

## PDF Page 003

```text
LI and SU
1813

Similarly, Du et al. (2024) designed a ring-climbing robot
that maintains a fixed distance between a camera and the
concrete surface to accurately measure crack widths and
lengths on the surface of circular bridge piers. In addition
to crack detection and measurement, S. Y. Li et al. (2019)
quantified the defect areas for cracks, spalling, and holes
by using a laser range finder to determine the distance
between a cell phone’s camera and concrete surfaces.

Relative
measurement
approaches
are
commonly
adopted to eliminate the need for distance measurement
in pixel scale determination. For example, attaching
physical scales or markers to a concrete surface is a
common practice used to convert pixel data into actual
measurements using image processing algorithms (Sano
et al., 2004; Yamaguchi & Hasmuto, 2009). Z. H. Zhu et al.
(2011) created a system for detecting concrete columns
and measuring crack attributes relative to the detected
column, such as width, length, and direction. However,
these methods typically require specialized robotic sys-
tems or instruments, which limit camera placement
flexibility, making them cumbersome and impractical
for complex field environments. To enable more flexible
crack measurement, stereo vision systems (Park et al.,
2015; Z. H. Pan et al., 2023) and light detection and ranging
technologies (Xu et al., 2007; Yang & Xu, 2020) have been
employed to derive the precise 3D coordinates of cracks.
For instance, Y. F. Liu et al. (2016) proposed a hybrid
approach combining 2D image processing with 3D scene
reconstruction to determine the space positions of crack
boundaries on the flat concrete surface. Likewise, Torok
et al. (2014) developed a method to reconstruct 3D mesh
models from images of various building components for
detecting and measuring wide cracks. Although these
advanced techniques enable more detailed crack geome-
try analysis, they also introduce greater complexity and
higher costs.

Measuring tiny concrete cracks is critical as once
formed, they are vulnerable to environmental attack and
further deterioration. However, past research has predom-
inantly focused on estimating wider cracks. For tiny cracks
(below 5 pixels in width), the aforementioned methods
tend to produce relatively high errors (Ni et al., 2019).
Achieving low error rates in tiny crack width measure-
ment typically requires capturing images at close range,
which imposes significant operational burdens on both
human inspectors and robotic imagers. To address these
challenges, some studies have explored high-resolution
algorithms to enhance the quality of degraded images and
estimate crack width by counting the number of pixels
(Inzerillo et al., 2022; Xiang et al., 2022; Yoon et al., 2023).
Moreover, achieving sub-pixel accuracy in crack width
measurement is often essential for higher precision. Dare
et al. (2002) introduced a bilinear interpolation technique
to reach sub-pixel accuracy, which was later refined by L.

C. Chen et al. (2006) through the use of a difference of
Gaussians filter combined with quadratic curve interpola-
tion. While these methods demonstrated promising results
in controlled laboratory conditions, their robustness in
real-world field applications, where backgrounds are more
complex, remains questionable. Shan et al. (2016) intro-
duced a novel algorithm, combining the Canny algorithm
with Zernike moments for measuring 3D cracks, achiev-
ing a precision of up to 0.02 subpixels in identifying crack
edges. Nevertheless, this method’s accuracy is susceptible
to interference from varying lighting conditions.

To overcome these issues and accurately track and
measure tiny cracks, this paper presents an innovative
portable parallel laser line-camera (PLLC) system with the
following objectives:

1. automatic and accurate segmentation and localization
of tiny cracks and
2. precise width measurement of tiny cracks with sub-
pixel accuracy under diverse conditions.

The key innovations of the proposed system, compared
to previous work include the following: (1) The PLLC
setup is handheld, allowing tiny crack measurements to
be taken from a safe distance in a single shot, greatly
enhancing the utility and efficiency of on-site inspections.
(2) It utilizes parallel laser lines to construct the cam-
era’s coordinate system, enabling crack localization and
measurement without the need for distance sensors. This
approach is unaffected by the camera’s distance or angle,
effectively addressing pixel scale distortion in most mea-
surement scenarios. (3) The Equal Area (EA) method
is introduced for accurate crack width determination,
achieving sub-pixel precision in measuring tiny cracks.
This method significantly reduces algorithmic complexity
and enhances computational efficiency, compared to other
sub-pixel algorithms. (4) The system is user-friendly and
cost-effective, as the PLLC setup is portable and consists
of only a consumer-grade digital camera and laser diodes,
making it highly applicable for broader market use.

This paper is structured as follows. Section 2 discusses
the challenges of using the camera pinhole model for
field crack measurements, such as pixel distortion, and the
limitations of classic methods, including the Canny algo-
rithm and deep learning models, in measuring tiny cracks.
Section 3 describes the development of the PLLC setup
for image acquisition and the image processing strategy
for crack localization and width measurement. Section 4
experimentally validates the effectiveness of the proposed
solution using artificial cracks in the laboratory. Section 5
verifies the feasibility of the inspection system with field
crack samples under various conditions. Section 6 con-
cludes with a summary of findings, key remarks, and
suggestions for future work.
```

## PDF Page 004

```text
1814
LI and SU

F I G U R E 1
Perpendicular and non-perpendicular
photography.

2
PROBLEM OF IMAGE-BASED
CRACK MEASUREMENT

2.1
Principle of image-based
measurement system

The principle of crack measurement using computer vision
can be illustrated with a basic camera pinhole model.
When the object plane is parallel to the camera’s image
plane, ensuring perpendicular photography without dis-
tortion, the length of an object 𝐿on the object plane
projects onto the image plane as a series of image pixels
(𝑛𝑝𝑖𝑥) as shown in Figure 1. This relationship is defined as

𝐿= 𝑓∕𝐷× 𝑠× 𝑛𝑝𝑖𝑥
(1)

where 𝐷represents the measurement distance, 𝑓is the
camera’s focal length, and 𝑠denotes the real size of the
image pixel. The term 𝑓∕𝐷× 𝑠represents the pixel scale,
illustrating the ratio of an object’s representation in the
image to its actual size. However, the practical applica-
tion of this formula for crack width calculation faces three
significant challenges:

1. Accurate measurement distance. Theoretically, the mea-
surement distance (D) is the length between the camera
lens center and the object’s surface. Precisely determin-
ing this distance is challenging, introducing errors into
pixel scale determination.
2. Camera parameters and image distortions. The appli-
cation of accurate camera parameters (f, s) is essential
for the correct application of the formula. Additionally,
the camera pinhole model, an idealized linear imag-
ing model, does not account for nonlinear distortions
caused by manufacturing and installation errors, which
must be considered in real-world applications.
3. Non-perpendicular photography. In real-life scenarios,
the camera’s image plane is often not parallel to the
object plane, resulting in non-perpendicular photogra-
phy. This discrepancy leads to varying measurement

distances from different parts of the object to the camera
lens, causing non-uniform pixel scales, known as pixel
scale distortion. Figure 1 illustrates both perpendicular
and non-perpendicular photography cases. Correcting
the distorted object image to its actual dimensions is a
significant challenge due to the difficulty in obtaining
the accurate pixel scale at every location of the image.

2.2
Inaccurate crack identification
method

The Canny algorithm (Canny, 1986)—a classic edge detec-
tion method—is widely used for crack identification and
detects edges based on local gray value changes. As
an objective mathematical method, the Canny algorithm
identifies edges based on gradients calculated in the 𝑥and
𝑦directions through a first-order finite difference. How-
ever, its application to the detection of tiny cracks presents
challenges since, in real-world scenarios, such cracks are
not sufficiently prominent across the entire image. This
limitation of the Canny algorithm often leads to the
misidentification of non-crack edges as cracks, usually
resulting in noisy or discontinuous detected boundaries
due to blurred crack edges. Consequently, the detected
results may become noisy and discontinuous. Addition-
ally, the Canny algorithm measures crack widths at the
pixel level only, potentially introducing inaccuracies in the
presence of tiny cracks due to limited image resolution,
especially when images are taken from a distance (Nyathi
et al., 2023; Wang et al., 2020).

Due to the irregularity of crack shapes and the inter-
ference from background noise, deep learning algorithms
have become the preferred choice for crack detection
among researchers. The U-Net model, in particular, is
chosen for the automated segmentation of crack regions.
Given the low proportion of crack pixels relative to the
background, which could lead to sample imbalance, the U-
Net model must be further optimized for this application.
Moreover, to achieve sub-pixel accuracy in measuring tiny
crack widths, a more precise algorithm—the EA method—
has been developed to surpass the capabilities of the Canny
algorithm.

3
CRACK POSITIONING AND WIDTH
MEASUREMENT SYSTEM

This research presents a handheld inspection system
capable of automatically detecting and measuring tiny
cracks with high accuracy. The crack localization process
incorporates both crack segmentation and the creation
of a camera coordinate system. The width measurement
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
LI and SU
1815

F I G U R E 2
Process of sub-pixel crack width measurement.

F I G U R E 3
Crack measurement scenario using parallel laser
line-camera system.

process involves three critical steps (as outlined in
Figure 2): determining the pixel scale of the crack, identify-
ing the crack segment and its orientation, and calculating
the sub-pixel crack width.

3.1
Parallel laser line processing for the
establishment of camera coordinate system

The crack inspection scenario using a PLLC system is
illustrated in Figure 3, where parallel laser lines are pro-
jected onto the object plane and captured by a camera.
The measurement setup consists of two laser diodes and
a digital camera, all mounted on an inclined positioning

rod. Leveraging parallel laser lines establishes the camera
coordinate system, essential for crack positioning and pixel
scale determination. The inclined configuration reduces
the distance between the laser diodes and the object plane,
thereby enhancing the accuracy of the camera coordinate
system (C. B. Li et al., 2024). By leveraging geometric and
trigonometric relationships, the 3D coordinates of crack
pixels in the image can be determined. To illustrate this
principle, consider the 3D laser point 𝑃(𝑋𝐶, 𝑌𝐶, 𝑍𝐶) on the
object plane and its corresponding image pixel coordinates
p (𝑢, 𝑣) are taken as an example.

First, the pinhole camera model establishes the position
association between the laser point (𝑃) and its image pixel
(𝑝), as follows:

⎡
⎢
⎢
⎢
⎢⎣

⎤
⎥
⎥
⎥
⎥⎦

𝑋𝑐
𝑌𝑐
𝑍𝑐

⎡
⎢
⎢⎣

𝑢
𝑣
1

⎤
⎥
⎥⎦

[

𝐀
0
]

𝑠

=

(2)

1

where s represents a random scaling element, and 𝐀
symbolizes the camera’s intrinsic parameters in a 3 × 3
matrix, encompassing the effective focal length, sensor
size, and principal point. Meanwhile, the 3D coordinate
of the measured point 𝑃aligns with the laser plane (𝜋𝑝)
equation:

𝐴𝑖𝑋𝑐+ 𝐵𝑖𝑌𝑐+ 𝐶𝑖𝑍𝑐+ 𝐷𝑖= 0
(3)

where 𝐴𝑖, 𝐵𝑖, 𝐶𝑖, and 𝐷𝑖are the physical coefficients
that describe the single laser plane equation. Once the
camera and laser plane parameters are established, the
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
1816
LI and SU

three-dimensional coordinates of point 𝑃in the camera
coordinate system can be uniquely determined by simul-
taneously solving two equations. To address real-world
applications, it is necessary to account for nonlinear dis-
tortions caused by camera manufacturing and installation
errors, which can be minimized by performing camera
calibration (Z. Y. Zhang, 2000).

Using this approach, two sets of 3D laser point clouds are
generated, which facilitate defining the relative position
between the camera and the measurement surface—key
elements for establishing the camera coordinate system.
Once this system is established, crack location and pixel
scale information can be determined. This obtained pixel
scale information converts the measured crack width from
pixel values to physical dimensions. The implementation
steps are as follows:

Step 1: Calibration of the PLLC setup to obtain system

parameters, including camera internal parameters
and distortion coefficients, and laser plane param-
eters.
Step 2: Determination of the laser strip center using

the Steger algorithm (Steger, 1998), which is known
for its sub-pixel accuracy and robustness. The algo-
rithm employs the Hessian matrix to measure
the laser stripe’s normal orientation, allowing for
precise centroid delineation.
Step 3: Fitting the laser baseline using the Ran-

dom Sample Consensus (RANSAC) algorithm (Fis-
chler & Bolles, 1981). The Steger algorithm may
be affected by noise, and concrete surfaces often
exhibit defects such as bulging and spalling, caus-
ing distortions in the projected laser lines. The
RANSAC algorithm (Fischler & Bolles, 1981) is
well-suited for robustly recovering undistorted
laser baselines. By recognizing undistorted laser
points as inliers and other feature points as out-
liers, RANSAC effectively mitigates the impact of
error feature points on the ideal model line. The
RANSAC algorithm is performed twice to esti-
mate two baselines from the feature points. First,
RANSAC is input with the feature points to recover
the first laser baseline. A residual threshold is
set to identify model inliers. Then, the feature
points belonging to the first laser line are removed
by defining a separation threshold from the first
model. Subsequently, RANSAC is input with the
cropped feature set to recover the second laser base-
line. This approach, combined with the parameter
settings suggested by C. B. Li et al. (2024), ensures
that RANSAC robustly recovers both laser baselines
from the noisy and potentially distorted feature
points caused by uneven concrete surfaces.

Step 4: Determination of the object plane. Utilizing the

calibrated system parameters and the 2D laser base-
line coordinates in Equations (2) and (3), two sets
of 3D laser point clouds are generated. These point
clouds are then employed to determine the object
plane parameters. To address the unevenness of the
crack surface, the RANSAC algorithm is applied
to fit the object plane robustly. The resulting 3D
object plane serves as a reference for determining
the crack pixel scale.

Once the 3D object plane is established, the relationship
between any crack pixel coordinates and their corre-
sponding spatial coordinates (𝑋𝐶, 𝑌𝐶, 𝑍𝐶) in the camera
coordinate system can be determined using Equation (2).
This enables precise crack positioning once the crack pix-
els are identified. If the Global Positioning System (GPS)
coordinates of the camera are known, the world coor-
dinates of the crack can also be determined. Moreover,
this approach allows accurate calculation of the unit pixel
length across any image region, regardless of the camera’s
shooting angle, effectively resolving pixel distortion issues
on width determination.

3.2
U-Net for crack segmentation

Deep learning-based crack identification is essential for
accurate long-distance measurement. U-Net (Ronneberger
et al., 2015), known for its sensitivity to edge details, is
suitable for concrete crack segmentation. In this study,
U-Net is applied to predict masks of tiny cracks, with input
images sized at 640 × 640 pixels in Red Green Blue (RGB)
format and outputted as binary images that highlight
crack regions. The U-Net architecture comprises two
main components: the contracting path (encoder) and the
expansive path (decoder). The contracting path serves as
the encoder, extracting high-resolution features through
successive convolutional layers using a 3 × 3 kernel. These
layers reduce the spatial dimensions of the input image
while increasing feature depth, effectively compressing the
information into multi-channel feature maps. To enhance
the model’s capacity to learn complex patterns, Rectified
Linear Unit (ReLU) activation functions are applied after
each convolution, adding nonlinearity. Max-pooling oper-
ations are employed for down-sampling, which not only
help to decrease the number of parameters and reduce
the risk of overfitting but also ensure that crucial features
from the input images are preserved. The expansive path
functions as the decoder, gradually restoring the spatial
dimensions of the feature maps to their original size. This
is accomplished through up-sampling using transposed
convolutions, which enhance the resolution of the feature
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
LI and SU
1817

maps. Skip connections are also introduced, linking
feature maps from the encoder to the decoder, which
preserves fine details and spatial information crucial for
precise crack localization. The final convolutional layer
uses a 1 × 1 kernel to produce a binary segmentation map
that delineates crack regions within the image. The final
layer uses a softmax activation function to convert the clas-
sification scores into probabilities for each pixel, allowing
a clear distinction between crack and non-crack regions.

In crack detection tasks, especially when identifying tiny
cracks, data imbalance poses a significant challenge, as
crack pixels often represent a small portion of the total pix-
els in an image. To address this, the loss function, a critical
metric for evaluating the deviation between the predicted
results and ground truth, is modified. This study employs
a combination of GDL (L. X. Zhang et al., 2021) and cross-
entropy loss (CEL) to improve accuracy and address the
issue of class imbalance.

GDL is particularly effective in handling class imbal-
ance by weighting each class inversely proportional to
its frequency. This approach allows the loss function to
give more importance to the minority class (crack pixels),
thereby improving the detection of small or thin cracks.
GDL is formulated as

∑2

∑

𝑛𝑟𝑙𝑛𝑝𝑙𝑛
∑2

𝑙=1 𝑤𝑙

𝐿𝐺𝐿𝐷= 1 −2

(4)

∑

𝑙=1 𝑤𝑙

𝑛(𝑟𝑙𝑛+ 𝑝𝑙𝑛)

where 𝑟𝑙𝑛denotes the ground truth value of class 𝑙at pixel
𝑛, 𝑝𝑙𝑛is the predicted value. The weight 𝑤𝑙or each class is
calculated as

𝑤𝑙=
1
∑𝑁

(5)

𝑖=1 𝑟2

𝑙𝑛

where 𝑁is the total number of training samples. This
weighting scheme ensures that less frequent classes, such
as cracks, have a larger impact on the overall loss.

CEL measures dissimilarity between predicted probabil-
ities and actual class distribution. It penalizes incorrect
predictions proportionally to the logarithm of the pre-
dicted probability. This loss function complements GDL
by enhancing the model’s classification accuracy, ensuring
robust learning across both major and minor classes.

To effectively balance the contributions of GDL and
CEL, a combined loss function was utilized, where scal-
ing factors were applied to control the relative importance
of each loss component. Based on experimental results,
the scaling factors were set to emphasize Dice loss (with
a weight of 2) over CEL (with a weight of 1) to address the
class imbalance commonly encountered in crack detection
tasks.

The performance of the model is assessed using the
intersection over union (IoU) metric, which quantifies the
overlap between the predicted mask and the ground truth.
A higher IoU score indicates better segmentation perfor-
mance, reflecting the model’s ability to accurately capture
the targeted crack regions.

3.3
EA method for sub-pixel crack
width determination

The U-Net algorithm, while effective in segmenting
cracks, does not consistently deliver precise crack edge
detection, especially when dealing with tiny cracks. This is
due to potential imperfections in the model and inaccura-
cies in the training dataset. Crack edges are often blurred
by a gray gradient transition zone between the background
and the crack, which can lead to inaccuracies in boundary
detection. Based on this observation, a sub-pixel crack
width determination method (EA method) is proposed
and applied after U-Net segmentation, which assumes
that the ideal crack pixel will be the darkest in the image
and the entire actual crack region’s grayscale is absorbed
by the crack region in the image and the surrounding
adjacent pixels (transition area) due to the complexity of
the optical imaging system. Additionally, the EA method
takes into account the influence of uneven lighting and
background color on crack measurement. The specific
implementation process of the EA method is illustrated in
Figure 2 and explained as follows:

Step 1: Convert the identified crack region image to

a single-channel grayscale image and process the
crack mask to generate the crack skeleton and ori-
entation using classic Zhang–Suen morphological
methods (T. Y. Zhang & Suen, 1984).
Step 2: Use the RANSAC algorithm to fit the back-

ground light intensity at crack pixels in the three-
dimensional grayscale image to consider the influ-
ence of uneven lighting intensity and background
color on crack measurement, thereby obtaining the
background image.
Step 3: Subtract the grayscale crack image from

the background image to create a background-
subtracted crack image. This process isolates the
crack from variations in lighting and background
intensity.
After
obtaining
the
background-
subtracted crack image, Gaussian filter with a
small kernel size (kernel size = 3) is applied to min-
imize the influence of background noise further
and ensure that tiny cracks are more clearly dis-
tinguished. Subsequent experiments demonstrated
the advantages of applying Gaussian denoising.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
1818
LI and SU

TA B L E 1
System parameters of parallel laser line-camera system.

Camera distortion
parameters
(𝒌𝟏, 𝒌𝟐, 𝒌𝟑, 𝒑𝟏, 𝒑𝟐,)

Camera intrinsic
parameters
(𝐀)

Measurement
distance

⎡
⎢
⎢
⎢⎣

4006.3
0.81
2071.3

⎤
⎥
⎥
⎥⎦

Left laser plane equation
parameters
(𝑨𝒍, 𝑩𝒍, 𝑪𝒍, 𝑫𝒍)

Right laser plane equation
parameters
(𝑨𝒓, 𝑩𝒓, 𝑪𝒓, 𝑫𝒓)

(−0.047, 0.041,
0.003, 0.003, 0.005)
(2.511, 0.355, −1, 1647.1)
(2.476, 0.370, −1, 1460.5)

1–2 m

0
4006.9
3020.1

0
0
1

Step 4: For the background-subtracted crack image,

use the equivalent area principle to calculate the
sub-pixel crack width for each pixel row. Specif-
ically, the ratio of the sum of grayscale values
within a pixel range of the crack area to the max-
imum grayscale value is taken as the actual crack
width. This measurement method assumes that
the grayscale distribution in the theoretical crack
region is uniform, the darkest in the image, and
reflects that in the actual imaging system, light is
fully absorbed by the crack region and adjacent
pixels (considered within 5 pixels in the paper).
Subsequent experiments have demonstrated the
applicability of this measurement assumption for
tiny cracks.

With the determined pixel scale, crack orientation, and
sub-pixel crack width, the true crack width perpendicular
to the crack orientation for each pixel row can finally be
achieved. The accuracy of the width measurement of the
tiny crack is validated in subsequent sections.

4
LABORATORY VALIDATION

A series of step-by-step experiments were conducted to
comprehensively analyze the influence of errors caused by
the proposed setup, algorithms, and environmental factors
on width measurement accuracy. A laboratory artificial
crack measurement scenario is shown in Figure 4. Verifi-
cation of width measurement accuracy was conducted in
the following steps: First, the developed PLLC setup was
used to measure the grid size on the calibration board from
various distances to evaluate systematic errors in pixel
scale determination; second, standard cracks on the crack
scale were segmented using the U-Net algorithm, and mea-
sured by the EA method to validate the effectiveness of the
complete image processing algorithm. The PLLC setup fea-
tured a Sony ZV-E10 camera with an image resolution of
6000 × 4000 pixels and PGL-LF-650-20 mW-DA10287 red
laser line emitters, capable of generating line widths below
1 mm at distances under 2 m. The entire measurement pro-
cedure was developed and executed in Python 3.11 on a

F I G U R E 4
Artificial crack measurement scenario.

system equipped with an Intel i7-6700 CPU (3.40 GHz) and
16 GB of RAM.

4.1
System calibration

System calibration is a crucial step prior to data collection,
and it is not necessary to repeat it unless there are changes
in the configuration, such as altering the laser projection
angle or adjusting the camera position. This process estab-
lishes key system parameters, including those for both the
camera and the laser plane. For the camera, calibration was
conducted by positioning a checkerboard at various angles,
with intrinsic and distortion parameters derived through
a calibration toolbox that applies least squares fitting and
maximum likelihood estimations (J. Liang & Gu, 2020).
Laser plane calibration followed, using a single laser line
projected onto the checkerboard surface. By varying the
position and orientation of the checkerboard, two sets of
3D lines that defined the laser planes were determined.
The calibration outcomes are detailed in Table 1. These
system parameters are valid for the measurement range
1–2 m, and the system configuration can be adjusted for
target measurement ranges. The system was calibrated at
a distance of 1.5 m, where the images were sharp within
the range of 1–2 m. For each measurement condition, five
photos of the same crack scale were taken to ensure the
generality of the results.
```

[EXTRACTION_LIMITATION: physical PDF page 008: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
LI and SU
1819

F I G U R E 5
Measurement results of averaged grid size at
measurement distances from 1.0 to 2.0 m.

4.2
Evaluation of measurement
accuracy of PLLC setup

The PLLC setup is utilized to establish the camera coor-
dinate system for pixel scale measurement, involving
calibrated system parameters and laser strip processing.
To evaluate this accuracy, a laboratory test was conducted
by projecting parallel laser lines onto a calibration board
featuring a 6 ×4 grid with 10-mm spacing. The resulting
image of the calibration board was processed using the
corner point extraction algorithm (Z. Y. Zhang, 2020) to
identify the grid point pixels. Using the established camera
coordinate system, the pixel coordinates of each grid point
were converted into 3D coordinates, enabling the calcu-
lation of actual distances between adjacent grid points.
The mean of all measured grid size values was compared
with the true value of 10 mm to assess accuracy. Given
that the corner point extraction algorithm employed is
both mature and precise, any experimental errors largely
represent systemic inaccuracies inherent in the calibrated
measuring setup. During the experiment, the checker-
board was placed at various angles and distances ranging
from 1 to 2 m, and 10 measurements were taken at each
set distance. The results are shown in Figure 5.

The measurement results indicate that the averaged grid
size values closely match the actual value of 10 mm, with
a maximum error of 0.04 mm at a distance of 1.25 m. This
highlights the effectiveness of the calibrated PLLC system
in generating accurate pixel scale information under var-
ious measurement distances and angles. Furthermore, it
is observable that, as the measurement distance increases,
the error range in grid size measurements also increases,
with the most significant measurement error of 0.1 mm
occurring at a distance of 2 m. This may be attributable to
two factors: first, the proportion of the calibration board
in the image decreases with increasing distance, enhanc-

ing the impact of image distortion as the calibration board
may appear at different positions within the image. Sec-
ond, at greater distances, the number of pixels between
adjacent grid points reduces, thus increasing the pixel scale
and introducing more uncertainty into the results. When
the measurement distance is 2 m, the pixel scale is approx-
imately 0.25 mm/pixel, meaning the 10-mm wide grid size
corresponds to around 40 pixels. For small cracks (widths
under 10 pixels), this system error is acceptable. Overall,
the results demonstrate the reliability of the PLLC sys-
tem in determining accurate pixel scales for tiny crack
measurement.

4.3
Artificial crack width measurement

To evaluate the errors introduced by the image process-
ing algorithm and environmental factors, artificial crack
widths were measured under laboratory conditions. As
shown in Figure 4, the crack scale was affixed to the
checkerboard, which served as the measurement object
plane. The crack scale featured artificial cracks of various
widths for evaluation. The PLLC setup projected paral-
lel laser lines near the crack scale to obtain the required
images. Additionally, varying ambient lighting intensities
were measured using a lighting intensity meter.

The process of measuring artificial cracks involves deter-
mining the crack mask, calculating the sub-pixel crack
width, and applying an averaged pixel scale to convert
the actual width dimension. This section only assesses the
performance of the EA method for sub-pixel crack width
measurement. A detailed discussion on crack segmenta-
tion using U-Net is provided later. The recorded artificial
crack widths were compared to their true values, and
results were also evaluated against those obtained using
the Canny algorithm, which is a traditional edge detection
method. Various factors, such as measurement distance,
angle, and lighting conditions, were analyzed to evaluate
their effects on measurement accuracy.

Figure 6ab shows the measurement results of various
artificial cracks at a distance of 1.5 m using perpendicular
photography. These figures compare the EA method (with
and without image denoising) and the Canny method. In
Figure 6a, the horizontal axis represents the pixel row of
the crack image, while the vertical axis shows the mea-
sured crack widths for each row. The pixel scale under
this circumstance is approximately 0.2 mm/pixel. Hence,
Figure 6a presents the results for a crack approximately
5 pixels wide. The results demonstrate that actual crack
widths fall within the range of values computed by both
methods. However, the Canny method is prone to sudden
spikes and dips due to pixel-level crack edge determi-
nation, which is particularly noticeable when measuring
```

## PDF Page 010

```text
1820
LI and SU

F I G U R E 6
Measurement results for artificial cracks: (a) 1.0 mm wide artificial crack (∼5 pixels) and (b) various widths of artificial
cracks at a measurement distance of 1.5 m using perpendicular photography. EA, Equal Area.

slanted cracks. In contrast, the EA method—especially
with image denoising—produces more stable results with
more minor fluctuations, providing measurements closer
to the true values. This indicates that the EA method is bet-
ter suited to crack width measurement, offering reduced
errors.

To further validate the EA method’s effectiveness,
Figure 6b evaluates the impact of different crack widths
on measurement accuracy. The horizontal axis represents
the true crack width, while the vertical axis shows the
measured values. The pixel scale remains approximately
0.2 mm/pixel, with artificial cracks corresponding to pixel
widths of 2, 3, 5, 7, and 10 pixels. The results show that
the actual crack widths are generally within the range of
values calculated by both methods. However, error analy-
sis indicates that the Canny method tends to deviate more
significantly from the true values, especially for cracks nar-
rower than 3 pixels, where the error can reach 0.4 mm. In
contrast, the EA method—particularly when using image
denoising—provides more accurate results with errors
below 0.08 mm (around 0.4 pixels) for cracks wider than
0.6 mm (approximately 3 pixels). For cracks narrower than
3 pixels, the Canny method diverges significantly from the
actual widths, while the EA method, without denoising,
gives more accurate results. The discrepancy is likely due
to the 3 × 3 convolution kernel used in Gaussian image
denoising, which tends to obscure details for tiny cracks.
Given the complexity of real-world crack images, the EA
method with denoising is recommended. Overall, the EA
method with image denoising proves robust and precise for
measuring cracks wider than 3 pixels, with errors below 0.5
pixels. Additionally, the EA method requires no parameter
adjustments based on crack width, making it more suitable
for automated crack measurement processes.

F I G U R E 7
Measurement results for artificial cracks (1.5, 1.0,
0.6 mm) at distances from 1.0 to 2.0 m using perpendicular
photography.

As the measurement distance increases, the number
of pixels representing crack width decreases, affecting
measurement accuracy. Figure 7 compares the measured
crack widths of the same artificial cracks at distances
ranging from 1.0 to 2.0 m using perpendicular photogra-
phy. The results show that the average measured widths
closely approximate the actual crack widths and do not
significantly vary with increasing distance, demonstrat-
ing the effectiveness of the EA method. However, as the
distance increases, so does the measurement error, indi-
cating that greater distances introduce more uncertainty
into the results. A larger pixel scale at greater distances
amplifies uncertainties. At a distance of 2 m, the measure-
ment error of a 0.6-mm wide crack reaches a maximum
of 0.2 mm. At this distance, the pixel scale is approxi-
mately 0.25 mm/pixel, meaning the 0.6 mm wide crack
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
LI and SU
1821

F I G U R E 8
Measurement results for artificial cracks (1.5, 1.0,
0.6 mm) at a distance of 1.5 m across various measurement angles.

corresponds to around 2.4 pixels. The calculated width
values confirm the effectiveness of the EA method in mea-
suring cracks wider than 3 pixels, and the measured crack
widths tend to be slightly larger than the actual values
for cracks narrower than 3 pixels. The maximum calcula-
tion error results indicate that the EA method can reliably
measure cracks wider than 3 pixels with errors under 0.5
pixels.

Changes in measurement angle can alter the pixel cov-
erage of crack width and pixel scale distribution, affecting
measurement accuracy. Thus, defining an appropriate
range of measurement angles is necessary. Figure 8 shows
the measurement results for artificial cracks of 1.5, 1.0, and
0.6 mm at a distance of 1.5 m, with pixel widths of 7.5, 5, and
3 pixels, respectively. Overall, the average measured widths
closely align with the actual values, indicating the ability
of the PLLC system to effectively address pixel scale dis-
tortion. However, as the measurement angle deviates from
0◦, measurement errors increase, leading to results that
diverge further from the true values. This effect is espe-
cially pronounced for the 0.6-mm wide crack, where fewer
pixels cover the crack, making measurements more uncer-
tain. Data analysis suggests that, within a measurement
angle range of −45◦to 45◦, crack measurement results
remain stable, with errors under 0.1 mm (approximately
0.5 pixels). Therefore, the range of −45◦to 45◦is considered
the optimal operating angle range for the system.

A suitable range of lighting intensity is critical because
lower intensity hinders crack detection, while higher
intensity complicates laser strip processing. Figure 9
examines the effect of varying lighting conditions on crack
measurement results for artificial cracks with widths of 1.5,
1.0, and 0.6 mm at a distance of 1.5 m. Under high ambient
lighting intensity (greater than 150 lux), the average mea-
sured widths align closely with the actual values, meeting

F I G U R E 9
Measurement results for artificial cracks (1.5, 1.0,
0.6 mm) at a distance of 1.5 m across various lighting intensities.

the previously established precision requirement of errors
below 0.1 mm (approximately 0.5 pixels). However, when
the lighting intensity drops below 150 lux, the measured
widths tend to deviate from the true values, often resulting
in larger measurements, particularly for the 0.6 mm wide
crack. This reduction in accuracy occurs because, as the
background light intensity decreases, the contrast between
the crack and its surrounding environment diminishes,
leading to smaller grayscale differences and, ultimately,
lower effective grayscale profiles for the EA method. As a
result, finer cracks are measured as wider than they actu-
ally are. The experiments confirm that reducing ambient
light intensity significantly impacts the measurement
accuracy of finer cracks, leading to overestimated results.
Through these experiments, 150 lux is identified as the
lower lighting threshold. Excessively bright lighting, on
the other hand, can hinder laser line localization and pixel
scale determination, affecting accuracy. After analyzing
the performance under different lighting conditions,
the upper threshold for ambient light intensity is set at
2500 lux. When measuring various widths of artificial
cracks at a maximum distance of 2 m and a minimum
shooting angle of 45◦, the measurement error was found
to be within 0.5 pixels. This further confirms the suit-
ability of the specified lighting intensity range for this
measurement system. Therefore, a lighting intensity range
of 150 to 2500 lux is recommended to achieve optimal
measurement performance. Notably, the upper limit of
this range can be increased by employing higher-energy
lasers, making the system suitable for outdoor applications
such as drone-based bridge inspections.

The above experimental results indicate that main-
taining a measurement angle range of −45◦to +45◦

and ambient light intensity between 150 and 2500 lux
allows the measurement system to produce stable results,
accurately measuring cracks wider than 3 pixels with
```

## PDF Page 012

```text
1822
LI and SU

F I G U R E 1 0
Performance of U-Net model: (a) Training and validation intersection over union (IoU) curves and (b) confusion matrix.

errors below 0.5 pixels. These laboratory results validate
the system’s effectiveness under various environmental
conditions, laying a solid foundation for field crack mea-
surement. The feasibility of these measurement angles,
distances, and lighting conditions will be further con-
firmed during actual field applications. It is important to
note that actual measurement errors in physical units may
vary based on camera specifications (e.g., focal length and
resolution) and the measurement distance. For the current
setup, with a measurement distance of 2 m, the pixel scale
is approximately 0.25 mm/pixel. This allows the system
to reliably detect cracks as narrow as 0.75 mm (3 pixels)
with a physical error margin of about 0.125 mm, reflect-
ing the accuracy of the current configuration. The system’s
configuration can also be adjusted to meet diverse mea-
surement requirements. For instance, either increasing the
camera’s focal length or resolution can enhance its ability
to detect smaller cracks while modifying the PLLC setup—
such as extending the connecting rod between the lasers
and the camera—can adapt the system for longer-distance
measurements without sacrificing accuracy.

5
FIELD CRACK MEASUREMENT
TESTING

The PLLC system was employed to locate and measure
actual cracks on concrete walls to assess the feasibil-
ity of the proposed approach. The measurements were
compared to those obtained using a crack measurement
microscope, which served as the reference standard. Six
groups of standard-width cracks (0.04, 0.06, 0.8, 1, 1.5, and
2 mm) were measured to verify the accuracy of the micro-
scope, and it demonstrated reliable results with errors
within 0.01 mm. The image processing algorithm was run
on the same computer configuration as that described in
Section 4, while the U-Net model training was conducted

on Google Colab using a single T4 Graphics Processing
Unit (GPU) device.

5.1
U-Net model for concrete crack
segmentation

The U-Net model was designed for the pixel-level detec-
tion of concrete cracks. For data collection, concrete crack
images were obtained using parallel laser line scanning.
These images were sourced from various locations, includ-
ing residential buildings and car parks aged 30 to 50 years.
To enhance the model’s generalization and minimize
overfitting, images were captured from different distances
and angles, and with different lighting conditions. A total
of 350 high-resolution images (6000 × 4000 pixels) were
collected using the proposed PLLC setup. To prepare the
dataset, regions around cracks were cropped to focus on
areas of interest and then resized to 640 × 640 pixels for
standardization. For images with wider cracks, downscal-
ing was applied to ensure all cracks were within 5 pixels
wide, enabling effective training for tiny crack detection.
The final dataset included 450 cropped and resized images
derived from different patches of the original images,
ensuring diversity in crack patterns, backgrounds, and
conditions. To enrich the dataset and improve training
performance, the images were augmented to 1170 by
way of techniques such as image mirroring and random
rotation. The dataset was then divided into training,
validation, and test sets at a 6:2:2 ratio, ensuring that the
test set comprised images from locations different from
those comprised in the training set to effectively evaluate
the model’s adaptability.

The Adam optimization algorithm was used for train-
ing, and the loss function (as defined in Equation 6)
was applied to calculate loss values. Figure 10a displays
the training and validation IoU curves over the course
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
LI and SU
1823

F I G U R E 11
Field samples for crack segmentation, skeleton generation, orientation, and width determination. EA, Equal Area.

of several epochs. The curves converge tightly, indicat-
ing minimal overfitting and demonstrating that the model
successfully learned relevant features necessary for crack
detection in unseen data. During training, the model
achieved an IoU of 0.96, while the validation IoU was
slightly lower at around 0.92. To further evaluate the U-Net
model’s performance in crack segmentation, a testing set
comprising 90 images was employed. Figure 10b shows the
model’s performance through a confusion matrix, effec-
tively quantifying its ability to distinguish between crack
regions and background areas, with an IoU score of 0.94
for crack regions. The results indicate the model’s remark-
able performance in identifying and segmenting even the
smallest cracks, confirming its precision and effectiveness.

Following the U-Net model’s crack prediction, the pixel-
level crack location can be extracted from the predicted
mask. Using the established camera coordinate system
and GPS data, the pixel-level crack location is converted
into world coordinates. This process allows accurate crack
localization and is essential for the long-term monitoring
of crack propagation and width determination.

5.2
Crack width measurement results

To evaluate the performance of the PLLC system, four
crack types with different width ranges were selected:
Crack 1 (width: 0.3–0.5 mm), Crack 2 (width: 0.6–1.2 mm),
Crack 3 (width: 1.2–2.0 mm), and Crack 4 (width: 0.5–

0.7 mm). Crack 4 featured a distinct background color
and included surfaces with different materials to test
the robustness of the proposed approach. The average
width for each crack was determined using the crack
measurement microscope: 0.45 mm for Crack 1, 0.81 mm
for Crack 2, 1.56 mm for Crack 3, and 0.63 mm for Crack
4. For each measurement condition, five images of the
same crack were taken to ensure the generality of the
results. Figure 11 illustrates the entire process of crack
width measurement, beginning with U-Net segmentation
and followed by skeleton generation and crack orientation
determination. The EA method was then applied to calcu-
late the sub-pixel crack widths. Additionally, the parallel
laser lines in the crack image were processed to compute
the pixel scale. Finally, the calculated average crack
widths were compared with the true values, and the crack
boundaries determined by U-Net were used to calculate
crack widths for comparison. The results demonstrate
that U-Net accurately predicted the pixel-level structure
of tiny cracks, remaining robust against laser lines and
background marks. Furthermore, the EA method pro-
duced average crack width measurements that were closer
to the true values compared to U-Net, demonstrating its
effectiveness. Even for the more complex background con-
ditions of Crack 4, the EA method accurately determined
crack widths by creating a background-subtracted crack
image, effectively addressing the influence of background
color. Additionally, the high contrast of the laser lines
enabled accurate extraction even on surfaces with varying
```

## PDF Page 014

```text
1824
LI and SU

F I G U R E 1 2
Measurement results for Crack 2 at distances of 1.0 and 2.0 m using perpendicular photography. EA, Equal Area.

colors and materials. These results highlight the system’s
robustness and applicability across diverse surface types
and conditions.

Figure 12a–c displays the measurement results for Crack
2 across distances of 1.0 and 2.0 m using perpendicular
photography. The horizontal axis represents the pixel row
of the crack image, while the vertical axis shows the mea-
sured crack width for each row. The graphs compare the
width results from the U-Net model and the EA method
with and without image denoising.

The results indicate that the U-Net model generally
predicts crack widths that are larger than the true val-
ues, especially at longer measurement distances. This can
be attributed to the U-Net model’s reliance on pixel-level
boundary detection and the presence of grayscale transi-
tion zones at the crack edges, which make it challenging
to accurately delineate the exact edges of narrow cracks,
especially at a longer distance. The width results from the
EA method are less affected by measurement distance. In
some cases, the EA method produced slightly larger mea-
surements than the U-Net predictions, likely due to the
presence of less distinct crack edges and wider transitional
zones. Increasing the precision of crack edge determina-
tion in the U-Net model may require more accurate crack
annotations and a larger set of training samples.

The
denoised
EA
method
consistently
produced
marginally larger results than the non-denoised version,
which aligns with previous findings from laboratory exper-
iments. As measurement distance increases, variations
in measured crack widths decrease, likely due to lower
image resolution and fewer details in the same crack area.
The fluctuation in crack widths across different distances
is relatively small, affirming the effectiveness of both the
denoised and non-denoised EA methods for measurement
distances in the range 1–2 m. Given the minimal differ-

F I G U R E 1 3
Averaged crack width results for Cracks 1, 2, and
3 at distances of 1.0 to 2.0 m using perpendicular photography.

ence between these methods, the EA method with image
denoising is recommended for field measurements, as it
can mitigate uncertainties caused by uneven lighting and
background variations. Additionally, the U-Net model’s
crack width predictions can serve as upper boundaries to
further improve the reliability of EA method results.

Figure 13 presents the average crack width results
obtained using the EA method (both with and without
image denoising) for Cracks 1, 2, and 3, measured at
distances ranging from 1.0 to 2.0 m using perpendicular
photography. The dashed lines in the figure represent the
true crack widths. For all the samples, the average mea-
sured crack widths increased with measurement distance.
The results from the denoised EA method were consis-
tently slightly larger. For Cracks 2 and 3, the measurements
closely approximate the true values. However, the results
for Crack 1 (width 0.3–0.5 mm) deviate increasingly as the
measurement distance increases. When the measurement
```

## PDF Page 015

```text
LI and SU
1825

F I G U R E 14
Averaged crack width results for Cracks 2 and 3
at a distance of 1.5 m across measurement angles of −45◦to 45◦.

distance reaches 2 m, the pixel scale is approximately
0.25 mm/pixel, meaning that Crack 1 corresponds to fewer
than 2 pixels, making the EA method unsuitable for such
fine cracks. Interestingly, for Crack 1, the non-denoised
EA method produced results closer to the true width,
compared to the denoised version, with a maximum error
of 0.11 mm. For Cracks 2 and 3, which have widths wider
than 3 pixels, the denoised EA method provided results
that were closer to the true values. This suggests that the
EA method with image denoising is more appropriate for
real-world crack measurement. Crack 3 showed the most
stable measurements across different distances, with a
maximum measurement error of 0.12 mm occurring for
Crack 2 at a distance of 2 m. Overall, the measurement
errors for Cracks 2 and 3 remained within a small range
(below 0.5 pixels), indicating the high accuracy of the
algorithm in practical crack width measurement and
underscoring the nuanced impact of denoising techniques
on measurement precision.

Figure 14 displays the average crack width measurement
results for Cracks 2 and 3 using the denoised EA method
at a distance of 1.5 m, across angles ranging from −45◦

to 45◦. The results show minimal variation in measured
crack widths across different angles, with the measured
values slightly larger than the true widths. This shows the
effectiveness of the PLLC system in addressing pixel scale
distortion caused by variations in measurement angle.
Measurement error increases slightly as the angle devi-
ates from 0◦, as fewer pixels are available to represent the
crack width, leading to less precision. The maximum error
of 0.095 mm occurs at an angle of 45◦for Crack 2, which
remains well below 0.1 mm (∼0.5 pixels). These results
confirm that the system can accurately measure cracks

F I G U R E 1 5
Averaged crack width measurement results for
Cracks 2 and 3 at a distance of 1.5 m under varying ambient lighting
intensities.

wider than 3 pixels across a range of measurement angles,
maintaining an error margin within 0.5 pixels. This further
highlights the robustness and effectiveness of the PLLC
system in dealing with variations in angle during crack
width assessments.

Figure 15 shows the average crack width measurement
results for Cracks 2 and 3 at a distance of 1.5 m using
the denoised EA method under varying ambient light
intensities. When ambient lighting exceeds 150 lux, the
measurements remain stable with minimal variation. The
maximum measurement error of 0.07 mm occurs for Crack
3 at 250 lux, remaining well within the 0.1 mm (∼0.5 pixels)
error range, confirming the reliability of the system under
recommended lighting conditions. However, under low
light conditions (below 150 lux), the measurement results
deviate significantly from the true values, indicating that
the system is unsuitable for accurate crack measurement
in low-light environments. It is important to note that the
U-Net model was still able to detect cracks across both low-
and high-lighting conditions.

These experiments verify the system’s effectiveness and
identify practical, on-site measurement conditions. The
computation time for processing 50 scanned crack images
was within 2 to 4 s on the previously described sys-
tem configuration, which is acceptable for post-scanning
analysis but requires optimization for real-time detection.
Future efforts will focus on developing lightweight seg-
mentation models and faster laser processing algorithms,
as well as implementing parallel computing techniques
on high-performance hardware to accelerate the process.
Additionally, the system can measure other critical param-
eters, such as maximum crack width and length, which are
essential for comprehensive engineering inspections.
```

## PDF Page 016

```text
1826
LI and SU

6
CONCLUSION

This study presents a practical and comprehensive non-
contact method for the automatic localization and width
measurement of tiny cracks, integrating a PLLC system
with advanced image processing algorithms. The hand-
held system captures crack images in one shot and then
uses U-Net prediction and parallel laser line process-
ing for accurate localization. Sub-pixel measurements are
achieved via the EA method, surpassing traditional tech-
niques with smaller error variations and greater robustness
under diverse environmental conditions.

Extensive laboratory and field testing demonstrated that
the PLLC system can detect and measure tiny cracks wider
than three pixels, achieving high precision in real-world
applications with errors below 0.5 pixels. The optimal
parameters, including measurement angles from −45◦to
45◦and lighting conditions between 150 and 2500 lux,
have been thoroughly validated, providing reliable results
and underscoring the system’s robustness for practical
use. The flexibility, automation, efficiency, accuracy, and
cost-effectiveness of the PLLC system make it a highly
promising tool for routine infrastructure maintenance,
where it can be handheld to scan and provide rapid,
quantitative crack measurements to support condition
assessment.

Future efforts should aim to optimize and extend the
PLLC system to more advanced inspection scenarios. For
instance, PLLC components, such as laser diodes and the
camera, can be mounted on mobile vehicles for efficient
pavement crack inspections or integrated into drones for
inspecting cracks in hard-to-access locations, including
scanning walls and bridge components under challenging
conditions, such as post-disaster rapid inspections. Addi-
tionally, future developments should address factors such
as crack tortuosity, branching, and representative width
to enhance practical crack quantification (Adhikari et al.,
2014). Moreover, enhancing crack segmentation perfor-
mance is critical for managing challenging scenarios, such
as heavily stained concrete or uneven asphalt surfaces.
Techniques such as the neural dynamic classification algo-
rithm (Rafiei & Adeli, 2017), dynamic ensemble learning
algorithm (Alam et al., 2020), and finite element machine
(Pereira et al., 2020) can be explored to improve robustness
and accuracy in diverse crack detection scenarios, while
self-supervised learning (Rafiei et al., 2024) offers a promis-
ing approach to effectively utilize unlabeled crack data,
thereby extending model’s generalization capability.

AC K N OW L E D G M E N T S
The authors would like to thank the University Grants
Council for its financial support through the Research
Impact Fund (HKU R7027-18) entitled “Modular Inte-

grated Construction 2.0+” for Quality and Efficient Tall
Residential Buildings through Advanced Structural Engi-
neering, Innovative Building Materials and Smart Project
Delivery.

R E F E R E N C E S

AASHTO. (2011). Guide manual for bridge element inspection.

AASHTO.
Abdel-Qader, L., Abudayyeh, O., & Kelly, M. E. (2003). Analysis

of edge-detection techniques for crack identification in bridges.
Journal of Computing in Civil Engineering, 17(4), 255–263.
Adhikari, R. S., Moselhi, O., & Bagchi, A. (2014). Image-based

retrieval of concrete crack properties for bridge inspection.
Automation in Construction, 39, 180–194.
Alaknanda, Anand, R. S., & Kumar, P. (2009). Flaw detection

in radiographic weldment images using morphological water-
shed segmentation technique. NDT & E International, 42(1),
2–8.
Alam, K. M. R., Siddique, N., & Adeli, H. (2020). A dynamic ensemble

learning algorithm for neural networks. Neural Computing with
Applications, 32(10), 8675–8690.
Canny, J. (1986). A computational approach to edge-detection. IEEE

Transactions on Pattern Analysis and Machine Intelligence, 8(6),
679–698.
Cha, Y. J., Choi, W., & Büyüköztürk, O. (2017). Deep learning-based

crack damage detection using convolutional neural networks.
Computer-Aided Civil and Infrastructure Engineering, 32(5), 361–
378.
Chen, L. C., Shao, Y. C., Jan, H. H., Huang, C. W., & Tien, Y. M. (2006).

Measuring system for cracks in concrete using multitemporal
images. Journal of Surveying Engineering, 132(2), 77–82.
Chen, Z., Derakhshani, R. R., Halmen, C., & Kevern, J. T. (2011).

A texture-based method for classifying cracked concrete sur-
faces from digital images using neural networks, International
Joint Conference on Neural Networks (IJCNN), San Jose, CA
(pp. 2632–2637).
Chu, H. H., Wang, W., & Deng, L. (2022). Tiny-Crack-Net: A multi-

scale feature fusion network with attention mechanisms for seg-
mentation of tiny cracks. Computer-Aided Civil and Infrastructure
Engineering, 37(14), 1914–1931.
Dare, P. M., Hanley, H. B., Fraser, C. S., Riedel, B., & Niemeier, W.

(2002). An operational application of automatic feature extraction:
The measurement of cracks in concrete structures. Photogrammet-
ric Record, 17(99), 453–464.
Du, H., Wang, H. F., Zhang, X. W., Peng, H. A., Gao, R., Zheng, X.

Y., Tong, Y. X., Shan, Y. H., Pan, Z. F., & Huang, H. (2024). Auto-
mated intelligent measurement of cracks on bridge piers using a
ring-climbing vision scanning operation robot. Measurement, 237,
115197.
Dung, C. V., & Anh, L. D. (2019). Autonomous concrete crack detec-

tion using deep fully convolutional neural network. Automation in
Construction, 99, 52–58.
Fischler, M. A., & Bolles, R. C. (1981). Random sample consensus—

A paradigm for model-fitting with applications to image-analysis
and automated cartography. Communications of the ACM, 24(6),
381–395.
Fujita, Y., & Hamamoto, Y. (2011). A robust automatic crack detec-

tion method from noisy concrete surfaces. Machine Vision and
Applications, 22(2), 245–254.
```

## PDF Page 017

```text
LI and SU
1827

Han, C. J., Yang, H. D., & Yang, Y. W. (2024). Enhancing pixel-

level crack segmentation with visual mamba and convolutional
networks. Automation in Construction, 168, 105770.
Inzerillo, L., Acuto, F., Di Mino, G., & Uddin, M. Z. (2022). Super-

resolution images methodology applied to UAV datasets to road
pavement monitoring. Drones, 6(7), 171.
Iyer, S., & Sinha, S. K. (2006). Segmentation of pipe images for

crack detection in buried sewers. Computer-Aided Civil and
Infrastructure Engineering, 21(6), 395–410.
Ju, H. Y., Li, W., Tighe, S. S., Xu, Z. C., & Zhai, J. Z. (2020). CrackU-net:

A novel deep convolutional neural network for pixelwise pave-
ment crack detection. Structural Control & Health Monitoring,
27(8), e2551.
Lee, B. J., Shin, D. H., Seo, J. W., Jung, J. D., & Lee, J. Y. (2011). Intel-

ligent bridge inspection using remote controlled robot and image
processing technique. Proceedings of the International Symposium
on Automation and Robotics in Construction (ISARC), Seoul, Korea
(pp. 1426–1431).
Li, C. B., Su, R. K. L., & Pan, X. (2024). Assessment of out-of-

plane structural defects using parallel laser line scanning system.
Computer-Aided Civil and Infrastructure Engineering, 39(6), 834–
851.
Li, S. Y., Zhao, X. F., & Zhou, G. Y. (2019). Automatic pixel-

level multiple damage detection of concrete structure using fully
convolutional network. Computer-Aided Civil and Infrastructure
Engineering, 34(7), 616–634.
Liang, J., & Gu, X. Y. (2020). Development and application of a non-

destructive pavement testing system based on linear structured
light three-dimensional measurement. Construction and Building
Materials, 260, 119919.
Liang, X. (2019). Image-based post-disaster inspection of reinforced

concrete bridge systems using deep learning with Bayesian opti-
mization. Computer-Aided Civil and Infrastructure Engineering,
34(5), 415–430.
Liu, Y. F., Cho, S., Spencer, B. F., & Fan, J. S. (2016). Concrete

crack assessment using digital image processing and 3D scene
reconstruction. Journal of Computing in Civil Engineering, 30(1),
04014124.
Liu, Z. Q., Cao, Y. W., Wang, Y. Z., & Wang, W. (2019). Com-

puter vision-based concrete crack detection using U-Net fully
convolutional networks. Automation in Construction, 104, 129–139.
Merazi-Meksen, T., Boudraa, M., & Boudraa, B. (2014). Mathemat-

ical morphology for TOFD image analysis and automatic crack
detection. Ultrasonics, 54(6), 1642–1648.
Ni, F. T., Zhang, J., & Chen, Z. Q. (2019). Zernike-moment measure-

ment of thin-crack width in images enabled by dual-scale deep
learning. Computer-Aided Civil and Infrastructure Engineering,
34(5), 367–384.
Nyathi, M. A., Bai, J. P., & Wilson, I. D. (2023). Concrete crack

width measurement using a laser beam and image processing
algorithms. Applied Sciences-Basel, 13(8), 4981.
O’Byrne, M., Ghosh, B., Schoefs, F., & Pakrashi, V. (2014). Regionally

enhanced multiphase segmentation technique for damaged sur-
faces. Computer-Aided Civil and Infrastructure Engineering, 29(9),
644–658.
Oliveira, H., & Correia, P. L. (2009). Automatic road crack seg-

mentation using entropy and image dynamic thresholding. 2009
17th European Signal Processing Conference, Glasgow, Scotland
(pp. 622–626).

Ong, J. C., Lau, S. L., Ismadi, M.-Z., & Wang, X. (2023). Feature pyra-

mid network with self-guided attention refinement module for
crack segmentation. Structural Health Monitoring, 22(1), 672–688.
Pan, X., Xiao, Y., Yao, H., Yang, T. Y., & Adeli, H. (2023).

Vision-based real-time structural vibration measurement through
deep-learning-based detection and tracking methods. Engineering
Structures, 281, 115676.
Pan, Z. H., Guan, J. C., Yang, X., Fan, K., Guo, N. Q., & Wang, X.

(2023). One-stage 3D profile-based pavement crack detection and
quantification. Automation in Construction, 153, 104946.
Park, S. W., Park, H. S., Kim, J. H., & Adeli, H. (2015). 3D displacement

measurement model for health monitoring of structures using a
motion capture system. Measurement, 59, 352–362.
Pereira, D. R., Piteri, M. A., Souza, A. N., Papa, J., & Adeli, H.

(2020). FEMa: A finite element machine for fast learning. Neural
Computing and Applications, 32(10), 6393–6404.
Rafiei, M. H., & Adeli, H. (2017). A new neural dynamic classification

algorithm. IEEE Transactions on Neural Networks and Learning
Systems, 28(12), 3074–3083.
Rafiei, M. H., Gauthier, L., Adeli, H., & Takabi, D. (2024). Self-

supervised learning for electroencephalography. IEEE Transac-
tions on Neural Networks and Learning Systems, 35(2), 1457–1471.
Rao, A. S., Nguyen, T., Palaniswami, M., & Ngo, T. (2021).

Vision-based automated crack detection using convolutional neu-
ral networks for condition assessment of infrastructure. Struc-
tural Health Monitoring—An International Journal, 20(4), 2124–
2142.
Ronneberger, O., Fischer, P., & Brox, T. (2015). U-Net: Convolutional

networks for biomedical image segmentation. 18th International
Conference on Medical Image Computing and Computer-Assisted
Intervention (MICCAI), Munich, Germany (pp. 234–241).
Sano, H., Oosawa, H., Gotoh, K., & Horiuchi, H. (2004). Development

of a crack measuring system using a marked sheet and a digital
camera. Soil Mechanics and Foundation Engineering, 52, 22–24.
Shan, B. H., Zheng, S. J., & Ou, J. P. (2016). A stereovision-based crack

width detection approach for concrete surface assessment. KSCE
Journal of Civil Engineering, 20(2), 803–812.
Siriborvornratanakul, T. (2023). Pixel-level thin crack detection on

road surface using convolutional neural network for severely
imbalanced data. Computer-Aided Civil and Infrastructure Engi-
neering, 38(16), 2300–2316.
Sohn, H. G., Lim, Y. M., Yun, K. H., & Kim, G. H. (2005). Monitoring

crack changes in concrete structures. Computer-Aided Civil and
Infrastructure Engineering, 20(1), 52–61.
Steger, C. (1998). An unbiased detector of curvilinear structures. IEEE

Transactions on Pattern Analysis and Machine Intelligence, 20(2),
113–125.
Su, R. K. L., & Zhang, Y. L. (2019). A novel elastic-body-rotation

model for concrete cover spalling caused by non-uniform corro-
sion of reinforcement. Construction and Building Materials, 213,
549–560.
Sun, L. X., Yang, Y. X., Zhou, G. X., Chen, A., Zhang, Y. K., Cai, W. W.,

& Li, L. J. (2024). An integration-competition network for bridge
crack segmentation under complex scenes. Computer-Aided Civil
and Infrastructure Engineering, 39(4), 617–634.
Tang, Y. C., Huang, Z. F., Chen, Z., Chen, M. Y., Zhou, H., Zhang,

H. X., & Sun, J. B. (2023). Novel visual crack width measurement
based on backbone double-scale features for improved detection
automation. Engineering Structures, 274, 115158.
```

## PDF Page 018

```text
1828
LI and SU

Torok, M. M., Golparvar-Fard, M., & Kochersberger, K. B. (2014).

Image-based automated 3D crack detection for post-disaster build-
ing assessment. Journal of Computing in Civil Engineering, 28(5),
https://doi.org/10.1061/(ASCE)CP.1943-5487.0000334
Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez,

A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need.
In I. Guyon, U. V. Luxburg, S. Bengio, H. Wallach, R. Fergus, S.
Vishwanathan, & R. Garnet (Eds.), Advances in neural information
processing systems, 30 (pp. 5998–6008). Cambridge: MIT Press.
Wang, H. F., Zhai, L., Huang, H., Guan, L. M., Mu, K. N., & Wang,

G. P. (2020). Measurement for cracks at the bottom of bridges
based on tethered creeping unmanned aerial vehicle. Automation
in Construction, 119, 103330.
Xiang, C., Wang, W., Deng, L., Shi, P., & Kong, X. (2022). Crack detec-

tion algorithm for concrete structures based on super-resolution
reconstruction and segmentation network. Automation in Con-
struction, 140, 104346.
Yamaguchi, T., & Hasmuto, S. (2009). Practical image measure-

ment of crack width for real concrete structure. Electronics and
Communications in Japan, 92(10), 1–12.
Yang, H., & Xu, X. Y. (2020). Intelligent crack extraction based on

terrestrial laser scanning measurement. Measurement & Control,
53(3-4), 416–426.
Yao, H., Liu, Y., Lv, H. T., Ju, H. Y., You, Z. P., & Hou, Y. (2024).

Encoder-decoder with pyramid region attention for pixel-level
pavement crack recognition. Computer-Aided Civil and Infrastruc-
ture Engineering, 39(10), 1490–1506.
Ye, W., Ren, J., Zhang, A. A., & Lu, C. (2023). Automatic pixel-

level crack detection with multi-scale feature fusion for slab
tracks, Computer-Aided Civil and Infrastructure Engineering,
38(18), 2648–2665.
Yoon, J., Shin, H., Song, M., Gil, H., & Lee, S. (2023). A crack

width measurement method of UAV images using high-resolution
algorithms. Sustainability, 15(1), 478.

Zhang, L. X., Shen, J. K., & Zhu, B. J. (2021). A research on

an improved Unet-based concrete crack detection algorithm.
Structural Health Monitoring, 20(4), 1864–1879.
Zhang, T. Y., & Suen, C. Y. (1984). A fast parallel algorithm for

thinning digital patterns. Communications of the ACM, 27(3),
236–239.
Zhang, Z. Y. (2000). A flexible new technique for camera calibration.

IEEE Transactions on Pattern Analysis and Machine Intelligence,
22(11), 1330–1334.
Zhao, S. Z., Kang, F., & Li, J. J. (2022). Non-contact crack visual mea-

surement system combining improved U-Net algorithm and canny
edge detection method with laser rangefinder and camera. Applied
Sciences-Basel, 12(20), 10651.
Zhu, G. L., Liu, J. C., Fan, Z., Yuan, D., Ma, P. L., Wang, M. H., Sheng,

W. H., & Wang, K. C. P. (2024). A lightweight encoder-decoder
network for automatic pavement crack detection. Computer-Aided
Civil and Infrastructure Engineering, 39(12), 1743–1765.
Zhu, Z. H., German, S., & Brilakis, I. (2011). Visual retrieval of con-

crete crack properties for automated post-earthquake structural
safety evaluation. Automation in Construction, 20(7), 874–883.
Zou, Q., Zhang, Z., Li, Q. Q., Qi, X. B., Wang, Q., & Wang, S.

(2019). DeepCrack: Learning hierarchical convolutional features
for crack detection. IEEE Transactions on Image Processing, 28(3),
1498–1512.

How to cite this article: Li, C., & Su, R. K. L.
(2025). Automatic tiny crack positioning and width
measurement with parallel laser line-camera
system. Computer-Aided Civil and Infrastructure
Engineering, 40, 1811–1828.
https://doi.org/10.1111/mice.13420
```
