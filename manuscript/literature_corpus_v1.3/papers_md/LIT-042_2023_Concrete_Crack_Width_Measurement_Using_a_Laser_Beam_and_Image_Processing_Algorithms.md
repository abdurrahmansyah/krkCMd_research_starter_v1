---
paper_id: "LIT-042"
original_filename: "2023 Concrete Crack Width Measurement Using a Laser Beam and Image Processing Algorithms.pdf"
original_relative_path: "papers/2023 Concrete Crack Width Measurement Using a Laser Beam and Image Processing Algorithms.pdf"
original_pdf_sha256: "e32f3103f27310c6c6bbe1a0cd398804e6c5bfd01ca64b440fd103b9382b12b4"
title: "Concrete Crack Width Measurement Using a Laser Beam and Image Processing Algorithms"
authors: "Nyathi, Mthabisi Adriano and Bai, Jiping and Wilson, Ian David"
year: 2023
journal_or_conference: "Applied Sciences"
doi: "10.3390/app13084981"
pdf_page_count: 13
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
applied  
sciences

Article
Concrete Crack Width Measurement Using a Laser Beam and
Image Processing Algorithms

Mthabisi Adriano Nyathi
, Jiping Bai *
and Ian David Wilson

Faculty of Computing, Engineering and Science, University of South Wales, Pontypridd CF37 1DL, UK
* Correspondence: jiping.bai@southwales.ac.uk

Abstract: The presence of concrete cracks in structures indicates possible structural deterioration,
but it is quite difﬁcult to measure crack width accurately. While much research has been conducted
on crack detection using image processing, there is a gap in the accurate quantiﬁcation of crack
width in millimeters. Current methods either measure in pixels or require the attachment of scales
or markers onto a measured surface, which can pose safety hazards in hard-to-reach areas. This
paper addresses these issues by proposing a novel image-based method for measuring concrete crack
width in millimeters using a laser beam and image processing. The proposed method was validated
in the laboratory by capturing images of concrete cracks with two cameras of different resolutions,
each attached with lasers. The lasers projected a circular laser beam onto the surface of the concrete
under inspection. The images were then pre-processed, segmented, and skeletonized for crack width
measurement in pixels. The relationship between the laser diameter and camera distance from the
surface was used to convert the measured crack width from pixels to millimeters. The method was
performed with high accuracy, as indicated by the absolute error. The largest absolute error was
0.57 mm, while the smallest absolute error was 0.02 mm. The proposed method allows real-world
interpretation of results in millimeters. As a result, measured crack widths can easily be compared to
allowable limits in international standards, which are typically expressed in metric or SI units. The
proposed method can also promote safer inspections in areas of low accessibility by attaching the
laser to devices such as drones.

Keywords: crack detection; crack width measurement; laser beam; image processing

Citation: Nyathi, M.A.; Bai, J.;

Wilson, I.D. Concrete Crack Width

Measurement Using a Laser Beam

and Image Processing Algorithms.

1. Introduction

Appl. Sci. 2023, 13, 4981. https://

doi.org/10.3390/app13084981

Concrete structures are increasingly experiencing deterioration due to various factors
such as aging, increased trafﬁc loads, and extreme weather conditions [1,2]. While concrete
structures experience various kinds of damage, cracks are typically one of the most common
indicators of the presence of damage. The presence of cracks does not always indicate
imminent collapse; however, they often lead to reduced structural integrity. Cracks weaken
structures by leading to issues such as corrosion of internal rebar and reduced loading
capacity [3]. It is important to detect and measure cracks in a timely manner in order
to infer decisions on necessary repairs and maintenance [4]. Failure to do so can lead to
catastrophic failures with a high cost to human life and the economy [5]. It is worth noting
that it is common for concrete to crack, and not all cracks are a cause of concern. The width
of cracks is typically a good indicator of the severity of the cracks.

Academic Editor: Dario De

Domenico

Received: 23 March 2023

Revised: 10 April 2023

Accepted: 13 April 2023

Published: 15 April 2023

Copyright:
© 2023 by the authors.

The conventional method for detecting and measuring concrete cracks has been
through visual inspections performed by trained professionals on-site. However, this
method has limitations such as a potential for human error, high costs of operation, disrup-
tions to trafﬁc, and access limitations [2,6]. Crack widths are typically recorded manually
during the visual inspection using crack-width comparator gauges [7], crack scales, or
specialized bridge inspection vehicles.

Licensee MDPI, Basel, Switzerland.

This article is an open access article

distributed
under
the
terms
and

conditions of the Creative Commons

Attribution (CC BY) license (https://

creativecommons.org/licenses/by/

4.0/).

Appl. Sci. 2023, 13, 4981. https://doi.org/10.3390/app13084981
https://www.mdpi.com/journal/applsci
```

## PDF Page 002

```text
Appl. Sci. 2023, 13, 4981
2 of 13

Extensive research has been conducted on image-based crack detection methods.
The images of the concrete surfaces are captured using a variety of image acquisition
devices. The most common devices include DSLR cameras [6,8–10], unmanned aerial ve-
hicles [6,8,11,12], and smartphones [9,13,14]. Other techniques include infrared cameras,
3D laser microscopes [15], and stereovision [16]. Early works looked at the use of image-
processing techniques that used threshold-based methods [17]. Threshold-based methods
rely on pixel intensity information for the detection of cracks. Fujita and Hamamoto [18]
proposed a method for the detection of cracks on noisy concrete surfaces which applied
locally adaptive thresholding to an image that had undergone pre-processing and proba-
bilistic relaxation. Kim et al. [19] detected cracks using a hybrid image processing method
that used the image binarization technique by Sauvola [20]. The technique was initially
designed for detecting text in noisy backgrounds. The detected cracks were then skele-
tonized, allowing crack width to be measured as the distance between the two extreme
ends of the crack skeleton. Ioli et al. [21] also used binarization and skeletonization based
on medial axis transform and the Canny edge detection algorithm for crack detection
and measurement. Yang et al. [4] measured crack widths in pixels by using a medial axis
transform for the skeletonization of cracks. Thus, representing the cracks as single-pixel
wide crack representations. The use of morphological operations prior to skeletonization
is a widely adopted technique in image-based concrete crack detection. Common mor-
phological operations include thinning, edge detection, closing, opening, erosion, and
dilation. This step is often applied to improve the accuracy of the results [4,19]. Other
skeletonization algorithms have been proposed, such as the Hilditchs approach [22]
and the 3D medial axis thinning algorithm [23,24]. However, these methods tend to be
computationally demanding due to their iterative nature [4].

The majority of existing studies in the literature measure concrete crack width in
pixels and do not provide a direct understanding of the extent of damage in the real world.
Recent studies have explored methods for measuring concrete crack width in millimeters
from images. Tomczak et al. [25] measured the change in crack width in millimeters
by keeping the distance between the concrete surface and the image scanner of known
resolution constant. The estimated standard uncertainty of average crack width was found
to be ±0.008 mm. Ito et al. [26] attached a transparent scale to the surface of a concrete
block being measured and used image processing techniques such as thresholding and
sub-pixel interpolation for crack width measurement in millimeters. Peng et al. [6] were
able to measure the width of cracks on images in millimeters by utilizing a rangeﬁnder and
three laser points projected onto the measured surface, which were used to calculate the
corrected angle of the measured plane, cosθ. Peng et al. [6] then used the corrected angle of
the measured plane in Equation (1) to ﬁnd the ratio of actual width and pixel width (J).

J = (L −f )·d

f ·D
cosθ (mm/pixel)
(1)

where L is distance, f is the focal length, d is the longest dimension of the image sensor,
and D is the number of pixels along the long side of the image sensor.

Li and Zhao [13] measured the maximum crack width using the Euclidean distance
transform and the least squares principle. The maximum crack width was measured in
millimeters by using the relation between pixel distance and real distance, acquired using a
laser range ﬁnder, camera ﬁeld of view, and camera distance to the surface. Kim et al. [19]
and Kim and Cho [27] converted the crack widths measured in pixels to millimeters by
using the camera pinhole model [28], as shown in Equation (2).

Wr = DpWp = 10 DwWp

(2)

PcL f

where Wr is the real crack width in millimeters, Dp is the camera resolution, Wp is the crack
width in pixels, Dw is the working distance in mm, Pc is the pixels per centimeter of the
camera and L f is the focal length of the camera in mm.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
Appl. Sci. 2023, 13, 4981
3 of 13

Jeong et al. [29] used Otsu image processing to measure crack width in pixels. The
crack width was converted to millimeters using a proposed equation shown in Equation (3).

�L −f
f
× SS

�
× Nm
(3)

CW = GSD × Nm =

SR

where CW is the crack width in millimeters, GSD is the ground sample distance, Nm is
the number of measured pixels, L is the working distance, f is the focal length, SS is the
horizontal dimensions of the sensor, SR is the horizontal or vertical resolution values in
pixels of the sensor.

Previous methods for measuring concrete crack width are effective, but they are
not without limitations. The need for knowledge of key parameters such as the camera
properties such as resolution and focal length has a direct impact on accuracy. The use of
incorrect parameters can lead to inaccurate measurements. Other methods face limitations,
such as the requirement for markers or scales to be attached to the measured surface. These
methods pose signiﬁcant safety hazards in areas of low accessibility.

The aim of this paper is to overcome these limitations by developing a novel concrete
crack width measurement method. This is achieved by proposing an affordable and highly
ﬂexible approach that utilizes laser beam and image processing algorithms. The crack
width is measured in millimeters without the need to know any camera parameters or
the need to attach markers or scales to the structure. The effectiveness of this approach is
demonstrated through a laboratory experiment and images captured in the real world. The
advantages of this method include its ease of application, promotion of safer inspections in
hazardous cases, and the ability to measure crack width in millimeters. This method will
allow inspectors to interpret results and compare them to allowable limits in international
guidelines and codes typically stated in SI or metric units.

2. Materials and Methods
2.1. Overview of Proposed Method

The proposed crack width measuring technique uses a laser beam and image process-
ing algorithms to accurately measure concrete crack widths in millimeters. An overview of
the proposed method is illustrated in the ﬂow chart shown in Figure 1. The steps involved
in the crack width measurement process, such as image acquisition, crack segmentation,
morphological operations, and skeletonization, are presented in the subsequent sections.

2.2. Determining the Pixel to Millimeter Conversion Factor Using the Laser Beam

The laser beam is a key factor in the ability of the proposed method to accurately
measure concrete crack width in millimeters. A circular laser beam was chosen because it
is easier to detect and measure its diameter more accurately using image processing algo-
rithms. Prior to crack width measurement, the relationship between the laser diameter and
the distance to the measuring plane was ﬁrst established. Knowledge of this relationship
is essential because the diameter of the laser beam projected onto the measuring plane
changes with distance. Understanding the behavior of this change in diameter allowed
the calculation of a conversion factor, αc. The conversion factor converts concrete crack
widths from pixels to millimeters. An indoor experiment was conducted to establish this
relationship. A camera with an attached laser was placed at varying distances from the
measured plane, ranging from 50 mm to 1800 mm. The distance and diameter of the laser
beam were recorded for each instance and plotted, as shown in Figure 2. The relationship
between the diameter of the laser beam and the distance to the measured plane was found
to be directly proportional. The relationship is deﬁned by Equation (4).

∅real = 0.055D + 2.644 (mm)
(4)

where ∅real is the actual diameter of the laser in millimeters, and D is the distance to the
measuring plane in millimeters.
```

[EXTRACTION_LIMITATION: physical PDF page 003: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
Appl. Sci. 2023, 13, 4981
4 of 13

Figure 1. Flowchart showing the crack width measurement process.

Figure 2. Relationship between distance to measuring plane and laser beam diameter.
```

## PDF Page 005

```text
Appl. Sci. 2023, 13, 4981
5 of 13

Using this relationship, in conjunction with the diameter of the laser beam measured
in pixels, the conversion factor, αc, is deﬁned by Equation (5).

αc = ∅real

∅px (mm/px)
(5)

where αc is the conversion factor, ∅real is the actual diameter of the laser in millimeters and
∅px is the diameter of the laser in the image measured in pixels.

2.3. Image Acquisition

In order to develop and validate the proposed crack width measurement method,
reinforced concrete beams were subjected to four-point bending loading until failure in the
laboratory. The width of the cracks on the beams was manually measured in millimeters.
Images of the cracks were captured using two different image acquisition devices. The ﬁrst
device was an iPhone 11 Pro Max smartphone equipped with a 12 mega-pixel f/1.8 aperture
wide lens. The second device was a Trust webcam with a resolution of 640 × 480 pixels.
The reason for choosing these two devices was their difference in image resolution, with
the iPhone producing high-quality images while the Trust webcam produced low-quality
images. The distance at which some of the images were captured is shown in Table 1, along
with details of the image acquisition devices. This measurement and acquisition process
was repeated on cracks in buildings for validation purposes.

Table 1. Some of the images of cracks were captured using two different devices.

Images
Distance to Measuring Plane (mm)
Acquisition Device

250
iPhone Pro Max 11

 

460
Trust Webcam

 

1150
iPhone Pro Max 11

 

2.4. Image Processing

Image processing algorithms were applied to the captured images using Python.
Libraries such as NumPy, and Matplotlib were used, but the main library used for the
image processing was the Open Computer Vision (OpenCV) Library [30].

Before the crack width could be measured, it was necessary to pre-process the images.
Image processing was carried out in two stages: (1) detecting the laser beam in the image
and measuring its pixel diameter and (2) further image processing to segment cracks and
measure their respective crack widths. The steps taken in carrying out these operations are
brieﬂy explained below:
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Images | Distance to Measuring Plane (mm) | Acquisition Device |
| --- | --- | --- |
|  | 250 | iPhone Pro Max 11 |
|  | 460 | Trust Webcam |
|  | 1150 | iPhone Pro Max 11 |

## PDF Page 006

```text
Appl. Sci. 2023, 13, 4981
6 of 13

•
Cropping: The images were cropped based on the region of interest, which was
the area with the crack pattern that was to be measured. This was conducted to
remove unnecessary information from the image that might affect the accuracy of
measurements or lead to increased computation costs.
•
Laser beam detection and diameter measurement: In order to detect the presence of
the laser beam in the images captured in the laboratory and in the ﬁeld, a color ﬁltering
technique was used to isolate the color red in the image. The projected laser beam
was red in color, as shown in Figure 3a. The color ﬁltering approach allowed for red
pixels in the image to be identiﬁed, as shown in Figure 3b. Hough Circle Transform, a
technique commonly used in computer vision for the task of circle detection, was then
applied to the ﬁltered image. Hough Circle Transform is deﬁned by Equation (6) and
detects circles by searching for points (x, y) in the image that satisfy Equation (6) for a
given set of values of (x0, y0) and r. Figure 3c shows the detected circle and the center
of the circle.

(x −x0)2 + (y −y0)2 = r2
(6)

The radius of the detected circle can then be used to determine the diameter of the
circle in pixels, ∅px, which is inputted into Equation (5), enabling the conversion factor,
αc, to be calculated. This speciﬁc approach was chosen because the Hough Circle
Transform is a well-established method for detecting circular shapes in images, and it
has been widely used in various applications [8,31–33]. Additionally, ﬁltering out the
color red was the most effective approach in eliminating the chance of other objects
that might resemble circles from being falsely detected.
•
BGR to grayscale conversion: Images are made up of thousands of pixels, which are
typically represented by three color components; red (R), green (G), and blue (B),
commonly referred to as RGB. Each pixel has an R, G, and B value between 0 and 255.
However, OpenCV reads images in BGR format. Converting the images from BGR
to Grayscale simpliﬁes the representation of the pixels into a single value between
0 (black) and 255 (white). The BGR images are converted to grayscale by Equation (7).

Gray_image = 0.114 B + 0.587 G + 0.299 R
(7)

•
Edge detection and morphological operations: Some of the images containing text
on the surface needed removal of the text, as it could easily be mistaken for a crack.
The image’s noise was reduced through image ﬁlters to improve the visibility of the
cracks. These ﬁlters were chosen because they are effective in removing noise while
preserving the edges of the cracks. The speciﬁc parameter values for the ﬁlters were
chosen through trial and error to achieve the best results. The canny edge detection
algorithm [34] was used to detect the cracks in the images by identifying gradient
changes in the image intensity. After successful edge detection, morphological opening
and closing operations were performed on the image to remove noise and ﬁll small
holes in the image. The initial kernel sizes used for each image differed and were
chosen at random and ﬁne-tuned until satisfactory results were achieved.

 
(a) 
(b) 
(c) 

Figure 3. (a) Original image; (b) color ﬁltered image (c) grayscale image with laser detected and
center marked.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Appl. Sci. 2023, 13, 4981
7 of 13

2.5. Crack Width Calculation

The images resulting from the image processing step are then further processed by
skeletonization of the crack. Skeletonization is conducted using a method known as medial
axis transform, which converts an object shape into a single-pixel-wide representation, thus
clearly outlining the crack’s topology. The maximum crack width is measured in pixels as
the maximum distance from the center of the medial axis to the two edges of the crack on
either side of the medial axis, as shown in Figure 4.

 

Figure 4. Calculation of maximum crack width based on medial axis.

The medial axis is calculated by using the distance transform a technique that assigns
to each pixel in the image the minimum distance to the nearest non-zero pixel. The crack
width in pixels is converted to millimeters by multiplying it by the conversion factor
derived in Equation (5), as shown in Equation (8).

Cw (mm) = Cwp × αc = Cwp × ∅real

(8)

∅px

where Cw is the crack width in millimeters, Cwp is the crack width in pixels and αc is the
conversion factor in (mm/pixels).

Table 2 shows a comparison of the necessary parameters required by different methods
to calculate crack width in millimeters. It can be seen that the proposed method only
depends on one parameter, which is the distance to the measuring plane. The distance to
the measuring plane is unaffected by lens size and zooming, unlike focal length, which
is used in other studies. Therefore, this promotes ﬂexibility and higher accuracy as this
minimizes accumulative error due to multiple parameters, which may not also be readily
known. The proposed method allows the quick use of any available camera device to
capture images with cracks.

Table 2. Comparison of image-based crack width measurement methods.

References
Method
User Parameters

[6]
CW (mm) = Pixel width × (L−f )·d

f ·D
cosθ
[L, f, d, D,θ] 1

[19,27]
Wr(mm) = DpWp = 10 DwWp

PcL f
[Dw, Pc, Lf] 2

�L−f
f
× SS

�
× Nm
[L, f, Ss, SR] 3

[29]
CW (mm) =

SR

Proposed method in

this paper
Crack width (mm) = Cwp × αc
Distance to measuring plane

(used to calculate αc)

1 Where L = distance, f = focal length, d = longer dimension of image sensor, D = number of pixels along long
side of image sensor, θ = corrected angle of measuring plane. 2 Where Dw = Working distance, Pc = pixels per
centimeter of camera, Lf = focal length. 3 Where L = Working distance, f = focal length, Ss = horizontal or vertical
dimensions of sensor, SR = horizontal or vertical resolution of sensor.
```

[EXTRACTION_LIMITATION: physical PDF page 007: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| References | Method | User Parameters |
| --- | --- | --- |
| [6] | (L−f )·d<br>CW (mm) = Pixel width × cosθ<br>f ·D | [L, f, d, D,θ] 1 |
| [19,27] | Wr(mm) = DpWp = 10 PD cLw fWp | [Dw, Pc, L f] 2 |
| [29] |  <br>CW (mm) = L− f × SS RS × Nm<br>f | [L, f, Ss, S R] 3 |
| Proposed method in<br>this paper | Crack width (mm) = Cwp × αc | Distance to measuring plane<br>(used to calculate αc) |

## PDF Page 008

```text
Appl. Sci. 2023, 13, 4981
8 of 13

3. Results and Discussion

This section presents and discusses the results obtained from the proposed method.
The results of the crack segmentations, which were achieved through image processing
techniques, are presented ﬁrst. Their impact on the accuracy of crack width measurement
and the overall performance of the method are then discussed. Finally, the results of
the concrete crack width measurement are presented, discussed, and compared to other
approaches in the literature.

3.1. Crack Segmentation

Figure 5 shows the image processing steps that were applied to the images to create a
crack mask through segmentation. The crack masks, seen after the morphological closing
stage, were used for the maximum crack width measurement.

Figure 5. Segmentation of cracks using image processing algorithms.
```

## PDF Page 009

```text
Appl. Sci. 2023, 13, 4981
9 of 13

The proposed implementation of the image processing algorithms achieved reason-
ably accurate crack segmentation. The initial parameters used in the image processing
algorithms were manually speciﬁed and ﬁne-tuned until satisfactory results were achieved.
The reliance on the user to specify the initial parameters means the efﬁciency can vary
depending on the experience of the user specifying the initial parameters. Kim et al. [19]
also highlighted how this could affect the overall accuracy of methods relying on manual
parameter selection.

Although this study does not focus on the measurement of crack lengths, it can be seen
from Figure 5 that the lengths of cracks A, C, and D are shorter than before segmentation.
Crack A and crack D were the most affected, followed by crack C. Crack B retained its
length even after segmentation. This is a common problem. Kim et al. [19] found there to
be a conﬂict between obtaining high accuracy for both crack width and crack length and,
as a result, proposed a hybrid method [19]. There are several factors that generally lead
to this when using image processing algorithms for segmentation, such as image quality,
lighting conditions, and distance from the surface [5,35]. These factors also have a direct
effect on the accuracy of crack width measurement.

3.2. Maximum Crack Width Measurement

The proposed method was validated on a total of eight images with cracks, four of
which were captured indoors in a laboratory, while the other four were captured outdoors
on a sunny day. Table 3 presents the results of the maximum crack width measurements
obtained from the images.

Table 3. Measured maximum crack widths.

Crack ID
Distance to
Surface (mm)
αc (mm/Pixels)
Pixel Width

Converted
Width (mm)

Actual Width

Absolute
Error (mm)

Relative Error

(Pixels)

(mm)

(RE) (%)

IndoorsA
250
0.391
10.8
4.23
4.19
0.04
0.95
B
250
0.205
21.0
4.39
4.03
0.26
6.56
C
460
1.071
3.162
3.39
3.54
0.15
4.30
D
460
1.071
1.00
1.07
1.14
0.07
6.02

OutdoorsE
330
0.138
6.00
0.83
0.85
0.02
2.56
F
1150
0.357
7.00
2.50
2.00
0.50
25.0
G
1350
0.507
11.0
5.57
5.00
0.57
11.45
H
950
0.351
18.86
6.62
7.10
0.48
6.82

3.2.1. Accuracy

It can be observed from Table 3 that the method was capable of measuring crack widths
as small as 0.85 mm, as observed with crack E. The overall performance of the method by
calculating the mean absolute error (MAE) by taking a summation of the absolute errors
and dividing it by the number of measured cracks. The MAE was found to be 0.26 mm; this
means that, on average, our method will tend to measure crack widths to a value ±0.26 mm
away from the true value. Park et al. [2] also used lasers to measure maximum crack width
and achieved results with errors of less than 1.5 mm. While Yang et al. [4] had a relative
error of between −13.27% and 24.01%. The results are within a reasonable error margin
compared to previous studies.

The smallest absolute error was observed for crack E, with a converted maximum
crack width of 0.83 mm, which was an underestimation of 0.02 mm. Crack G, measured to
be 5.57 mm instead of 5.00 mm, had the largest observed absolute error of 0.57 mm, which
was an overestimation.

3.2.2. Effect of Distance Away from Measuring Plane

Figure 6a shows the relative error (RE) is sensitive to the distance away from the
measuring surface. Crack F, captured at a distance of 1150 mm from the surface, had an RE
of 25% which was higher than that of crack G, 13.5%, captured at 1350 mm. The larger error
of crack F is most likely due to image processing error in the segmentation stage, more than
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Crack ID | Distance to<br>Surface (mm) | αc (mm/Pixels) | Pixel Width<br>(Pixels) | Converted<br>Width (mm) | Actual Width<br>(mm) | Absolute<br>Error (mm) | Relative Error<br>(RE) (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| IndoorsA | 250 | 0.391 | 10.8 | 4.23 | 4.19 | 0.04 | 0.95 |
| B<br>C<br>D | 250<br>460<br>460 | 0.205<br>1.071<br>1.071 | 21.0<br>3.162<br>1.00 | 4.39<br>3.39<br>1.07 | 4.03<br>3.54<br>1.14 | 0.26<br>0.15<br>0.07 | 6.56<br>4.30<br>6.02 |
| OutdoorsE | 330 | 0.138 | 6.00 | 0.83 | 0.85 | 0.02 | 2.56 |
| F<br>G<br>H | 1150<br>1350<br>950 | 0.357<br>0.507<br>0.351 | 7.00<br>11.0<br>18.86 | 2.50<br>5.57<br>6.62 | 2.00<br>5.00<br>7.10 | 0.50<br>0.57<br>0.48 | 25.0<br>11.45<br>6.82 |

## PDF Page 010

```text
Appl. Sci. 2023, 13, 4981
10 of 13

it is due to the distance away from the surface. Figure 6b shows that the absolute error
is affected by the distance to the measuring plane. The R2 value of 0.827 shows that the
absolute error is highly dependent on the distance to the measuring plane. The high level
of variability can be explained by other factors that can affect the accuracy of the proposed
method, such as the camera quality and parameter selection in segmentation processing. If
a camera of low resolution is used, there will be an increase in errors with an increase in
the distance away from the surface increases, especially for smaller cracks. This is in line
with the study by Kim et al. [23] that found when measuring smaller crack widths, larger
errors can be expected.

 
(a) 
(b) 

Figure 6. (a) Effect of distance to measuring plane on the relative error; (b) Effect of distance to
measuring plane on the absolute error.

3.2.3. Performance in Outdoor Scenarios

To evaluate the method’s suitability for use in outdoor scenarios, images for crack E to
crack H were captured outside on a sunny day, as shown in Figure 7. The yellow bounding
boxes in the images show how the images were cropped to focus on the critical regions that
need measuring. Cropping or resizing an image does not affect the accuracy of the laser
measurement method if the distance from the camera to the measurement surface is known.
The proposed method in this study only requires knowledge of the camera-to-surface
distance and uses image processing techniques to calculate other necessary parameters.
This makes it usable with any camera without the need to know its speciﬁcations, unlike
other methods [6,19] that require additional information such as focal length and the
number of pixels. It can be seen from Table 3 that the proposed method achieves results of
low absolute error and low mean relative error even for outdoor scenarios. The MAE for
cracks measured indoors was 0.13 mm, while the MAE for cracks measured outdoors was
0.39 mm. Maximum crack widths measured on images captured outdoors had higher MAE
mainly because the images captured outdoors were captured from long distances away
from the surface being measured. The absolute error increases as the distance away from
the measuring plane increases, as shown in Figure 6b.

 

Figure 7. Application of the laser method in outdoor scenarios.
```

## PDF Page 011

```text
Appl. Sci. 2023, 13, 4981
11 of 13

The conversion factor developed using the laser beam is effective in converting the
results of the maximum crack width from pixels to millimeters. We achieved this by
attaching a laser to the image acquisition devices. Kim et al. [36] measured crack width
in millimeters by using planer markers which needed to be physically attached to the
surface being measured. Good results with a 1–2% relative error were achieved. However,
the attachment of markers to structures with low accessibility poses a safety hazard. The
proposed method does not require any physical attachment of markers onto the surface of
the structure being measured and thus promoting safety. The laser is easily attachable to
any image acquisition device; attaching it to an unmanned aerial vehicle will promote safer
inspections of structures.

4. Conclusions and Recommendations

This paper presented a novel method for measuring crack width in millimeters using
image processing algorithms coupled with a unique laser beam technique. The main
contribution of this method is the use of the laser beam projected onto the measuring
surface to allow for the conversion of the crack width measured in pixels to millimeters.
The following conclusions can be drawn from the study:
•
The relationship between the distance to the measurement plane and the diameter of
the laser beam is well established.
•
The conversion factor, αc, is deﬁned and can be obtained using the established rela-
tionship between the distance to the plane of the measurement and the laser beam
diameter, in conjunction with the laser beam diameter in pixels resulting from image
processing algorithms.
•
A unique method for determining the width of concrete cracks in millimeters has
been devised using a laser beam and image processing algorithms through the conver-
sion factor.
•
The developed method is innovative and produced highly accurate ﬁndings that were
closely in agreement with the actual crack width.
•
The outcomes obtained through this method are suitable for verifying compliance
with the allowable limits established in international standards, which are commonly
expressed in metric or SI units.

It is expected further work could maximize the effective use of the developed method,
such as expanding the image database for reﬁned deep learning for the binarization and
segmentation process and acquiring images by attaching the laser to a drone with cameras.
Moreover, it is highly desirable to automate the process of performing calculations and
crack segmentations on acquired images.

Author Contributions: Conceptualization, M.A.N., J.B. and I.D.W.; methodology, M.A.N., J.B. and
I.D.W.; software, M.A.N.; validation, J.B. and I.D.W.; investigation, M.A.N.; resources, J.B.; data
curation, M.A.N.; writing—original draft preparation, M.A.N.; writing—review and editing, J.B. and
I.D.W.; visualization, M.A.N.; supervision, J.B. and I.D.W.; project administration, J.B. and I.D.W.;
funding acquisition, J.B. All authors have read and agreed to the published version of the manuscript.

Funding: This research received no external funding.

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.

Data Availability Statement: Not applicable.

Conﬂicts of Interest: The authors declare no conﬂict of interest.
```

## PDF Page 012

```text
Appl. Sci. 2023, 13, 4981
12 of 13

References

1.
Choudhary, G.K.; Dey, S. Crack Detection in Concrete Surfaces Using Image Processing, Fuzzy Logic, and Neural Networks.
In Proceedings of the 2012 IEEE 5th International Conference on Advanced Computational Intelligence, ICACI 2012, Nanjing,
China, 18–20 October 2012; pp. 404–411. [CrossRef]
2.
Park, S.E.; Eem, S.H.; Jeon, H. Concrete Crack Detection and Quantiﬁcation Using Deep Learning and Structured Light. Constr.
Build. Mater. 2020, 252, 119096. [CrossRef]
3.
Chen, J.; Xiong, F.; Zhu, Y.; Yan, H. A Crack Detection Method for Underwater Concrete Structures Using Sensing-Heating System
with Porous Casing. Measurement 2020, 168, 108332. [CrossRef]
4.
Yang, X.; Li, H.; Yu, Y.; Luo, X.; Huang, T.; Yang, X. Automatic Pixel-Level Crack Detection and Measurement Using Fully
Convolutional Network. Comput.-Aided Civ. Infrastruct. Eng. 2018, 33, 1090–1109. [CrossRef]
5.
Munawar, H.S.; Hammad, A.W.A.; Haddad, A.; Soares, C.A.P.; Waller, S.T. Image-Based Crack Detection Methods: A Review.
Infrastructures 2021, 6, 115. [CrossRef]
6.
Peng, X.; Zhong, X.; Zhao, C.; Chen, A.; Zhang, T. A UAV-Based Machine Vision Method for Bridge Crack Recognition and Width
Quantiﬁcation through Hybrid Feature Learning. Constr. Build. Mater. 2021, 299, 123896. [CrossRef]
7.
Carrasco, M.; Araya-letelier, G.; Velázquez, R.; Visconti, P. Image-Based Automated Width Measurement of Surface Cracking.
Sensors 2021, 21, 7534. [CrossRef]
8.
Dobson, R.J.; Brooks, C.; Roussi, C.; Colling, T. Developing an Unpaved Road Assessment System for Practical Deployment
with High-Resolution Optical Data Collection Using a Helicopter UAV. In Proceedings of the 2013 International Conference on
Unmanned Aircraft Systems, ICUAS 2013-Conference Proceedings, Atlanta, GA, USA, 28–31 May 2013; pp. 235–243. [CrossRef]
9.
Kim, B.; Cho, S. Automated Vision-Based Detection of Cracks on Concrete Surfaces Using a Deep Learning Technique. Sensors
2018, 18, 3452. [CrossRef]
10.
Chaiyasarn, K.; Buatik, A.; Mohamad, H.; Zhou, M.; Kongsilp, S.; Poovarodom, N. Integrated Pixel-Level CNN-FCN Crack
Detection via Photogrammetric 3D Texture Mapping of Concrete Structures. Autom. Constr. 2022, 140, 104388. [CrossRef]
11.
Sankarasrinivasan, S.; Balasubramanian, E.; Karthik, K.; Chandrasekar, U.; Gupta, R. Health Monitoring of Civil Structures with
Integrated UAV and Image Processing System. Procedia Comput. Sci. 2015, 54, 508–515. [CrossRef]
12.
Yoon, J.; Shin, H.; Song, M.; Gil, H.; Lee, S. A Crack Width Measurement Method of UAV Images Using High-Resolution
Algorithms. Sustainability 2022, 15, 478. [CrossRef]
13.
Li, S.; Zhao, X. Automatic Crack Detection and Measurement of Concrete Structure Using Convolutional Encoder-Decoder
Network. IEEE Access 2020, 8, 134602–134618. [CrossRef]
14.
Zhao, W.; Liu, Y.; Zhang, J.; Shao, Y.; Shu, J. Automatic Pixel-Level Crack Detection and Evaluation of Concrete Structures Using
Deep Learning. Struct. Control Health Monit. 2022, 29, e2981. [CrossRef]
15.
Khosravani, M.R.; Silani, M.; Weinberg, K. Fracture Studies of Ultra-High Performance Concrete Using Dynamic Brazilian Tests.
Theor. Appl. Fract. Mech. 2018, 93, 302–310. [CrossRef]
16.
Kim, H.; Sim, S.H.; Spencer, B.F. Automated Concrete Crack Evaluation Using Stereo Vision with Two Different Focal Lengths.
Autom. Constr. 2022, 135, 104136. [CrossRef]
17.
Ai, D.; Jiang, G.; Lam, S.K.; He, P.; Li, C. Computer Vision Framework for Crack Detection of Civil Infrastructure—A Review. Eng.
Appl. Artif. Intell. 2023, 117, 105478. [CrossRef]
18.
Fujita, Y.; Hamamoto, Y. A Robust Automatic Crack Detection Method from Noisy Concrete Surfaces. Mach. Vision Appl. 2010, 22,
245–254. [CrossRef]
19.
Kim, H.; Lee, J.; Ahn, E.; Cho, S.; Shin, M.; Sim, S.H. Concrete Crack Identiﬁcation Using a UAV Incorporating Hybrid Image
Processing. Sensors 2017, 17, 2052. [CrossRef]
20.
Sauvola, J.; Pietikäinen, M. Adaptive Document Image Binarization. Pattern Recognit. 2000, 33, 225–236. [CrossRef]
21.
Ioli, F.; Pinto, A.; Pinto, L. UAV PHOTOGRAMMETRY FOR METRIC EVALUATION OF CONCRETE BRIDGE CRACKS. Int.
Arch. Photogramm. Remote Sens. Spat. Inf. Sci. 2022, XLIII-B2-2, 1025–1032. [CrossRef]
22.
Naccache, N.J.; Shinghal, R. An Investigation into the Skeletonization Approach of Hilditch. Pattern Recognit. 1984, 17, 279–284.
[CrossRef]
23.
Lee, T.C.; Kashyap, R.L.; Chu, C.N. Building Skeleton Models via 3-D Medial Surface Axis Thinning Algorithms. CVGIP Graph.
Model. Image Process. 1994, 56, 462–478. [CrossRef]
24.
Zhang, T.Y.; Suen, C.Y. A Fast Parallel Algorithm for Thinning Digital Patterns. Commun. ACM 1984, 27, 236–239. [CrossRef]
25.
Tomczak, K.; Jakubowski, J.; Fiołek, P. Method for Assessment of Changes in the Width of Cracks in Cement Composites with
Use of Computer Image Processing and Analysis. Stud. Geotech. Mech. 2017, 39, 73–80. [CrossRef]
26.
Ito, A.; Aoki, Y.; Hashimoto, S. Accurate Extraction and Measurement of Fine Cracks from Concrete Block Surface Image. IECON
Proc. (Ind. Electron. Conf.) 2002, 3, 2202–2207. [CrossRef]
27.
Kim, B.; Cho, S. Image-Based Concrete Crack Assessment Using Mask and Region-Based Convolutional Neural Network. Struct.
Control Health Monit. 2019, 26, e2381. [CrossRef]
28.
Kim, H.; Ahn, E.; Cho, S.; Shin, M.; Sim, S.H. Comparative Analysis of Image Binarization Methods for Crack Identiﬁcation in
Concrete Structures. Cem. Concr. Res. 2017, 99, 53–61. [CrossRef]
29.
Jeong, H.; Jeong, B.; Han, M.; Cho, D. Analysis of Fine Crack Images Using Image Processing Technique and High-Resolution
Camera. Appl. Sci. 2021, 11, 9714. [CrossRef]
```

## PDF Page 013

```text
Appl. Sci. 2023, 13, 4981
13 of 13

30.
Culjak, I.; Abram, D.; Pribanic, T.; Dzapo, H.; Cifrek, M. A Brief Introduction to OpenCV. In Proceedings of the 2012 Proceedings
of the 35th International Convention MIPRO, Opatija, Croatia, 21–25 May 2012.
31.
Supriyanti, R.; Setiawan, B.; Widodo, H.B.; Murdyantoro, E. Detecting Pupil and Iris under Uncontrolled Illumination Using
Fixed-Hough Circle Transform. Int. J. Signal Process. 2012, 5, 175–188.
32.
Cornelia, A.; Setyawan, I. Ball Detection Algorithm for Robot Soccer Based on Contour and Gradient Hough Circle Transform.
In Proceedings of the 2017 4th International Conference on Information Technology, Computer, and Electrical Engineering,
ICITACEE 2017, Semarang, Indonesia, 18–19 October 2017; pp. 136–141. [CrossRef]
33.
Liu, T.; Lei, Y.; Mao, Y. Computer Vision-Based Structural Displacement Monitoring and Modal Identiﬁcation with Subpixel
Localization Reﬁnement. Adv. Civ. Eng. 2022, 2022, 5444101. [CrossRef]
34.
Canny, J. A Computational Approach to Edge Detection. IEEE Trans. Pattern Anal. Mach. Intell. 1986, PAMI-8, 679–698. [CrossRef]
35.
Dorafshan, S.; Thomas, R.J.; Maguire, M. Benchmarking Image Processing Algorithms for Unmanned Aerial System-Assisted
Crack Detection in Concrete Structures. Infrastructures 2019, 4, 19. [CrossRef]
36.
Kim, I.H.; Jeon, H.; Baek, S.C.; Hong, W.H.; Jung, H.J. Application of Crack Identiﬁcation Techniques for an Aging Concrete
Bridge Inspection Using an Unmanned Aerial Vehicle. Sensors 2018, 18, 1881. [CrossRef] [PubMed]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
```
