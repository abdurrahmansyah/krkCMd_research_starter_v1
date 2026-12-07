---
paper_id: "LIT-079"
original_filename: "2025 Dataset for developing deep learning models to assess crack width and self-healing progress in concrete.pdf"
original_relative_path: "papers/2025 Dataset for developing deep learning models to assess crack width and self-healing progress in concrete.pdf"
original_pdf_sha256: "333e7346c6df6691dd748ba2095011d29fd8589076161e9a204ea1d7cf1e3662"
title: "Dataset for developing deep learning models to assess crack width and self-healing progress in concrete"
authors: "Jakubowski, Jacek and Tomczak, Kamil"
year: 2025
journal_or_conference: "Scientific Data"
doi: "10.1038/s41597-025-04485-z"
pdf_page_count: 12
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
www.nature.com/scientificdata

OPEN

Dataset for developing deep 
learning models to assess crack 
width and self-healing progress in 
concrete

Data Descriptor

Jacek Jakubowski    ✉ & Kamil Tomczak   

The presented dataset comes from an experimental study on the autogenous self-healing of high-
strength concrete and the development of deep learning metasensor for crack width assessment 
and self-healing evaluation. Concrete specimens were prepared, matured, cracked, and exposed to 
self-healing. High-resolution scanning of the specimen surface and scale-invariant image processing 
were performed, multiple grid lines crossing cracks were established, and brightness degree profiles 
along grid lines were extracted. Then, reference measurements of the crack widths were obtained by 
an operator. The dataset comprises 19,098 records of brightness profiles, reference measurements, 
and benchmark measurements by deep learning and analytic models. The source images, stacked and 
marked with grid lines, are provided. The considerable number of brightness profiles coupled with 
manual reference measurements make the dataset well suited for developing an image-based deep 
CNN models or analytic algorithms for assessing crack widths in concrete. The technical validation study 
explored three factors that affect crack measurement: the specimen position in relation to the scanner, 
the surface moisture level, and the operator performing manual measurements.

Background & Summary
The detection and estimation of crack width in concrete are important in numerous applications in civil 
engineering, particularly in monitoring the structural health of bridges1–6, tunnels7–12 and pavements13–16. 
Self-healing is the process of restoring the impermeability and mechanical strength of concrete after cracking 
occurs. Studies of the self-healing of concrete are still largely in the laboratory phase rather than in the full-scale 
implementation phase, although research is progressing rapidly. Evaluating and monitoring the progression of 
the self-healing process are necessary for these studies. Numerous semiautomated and automated crack width 
measurement approaches using high-resolution images or scans of cracked surfaces have been developed17. 
Nevertheless, the visual examination of cracks at the surfaces of cementitious materials and manual crack width 
measurements remain the most common evaluation and monitoring techniques. Crack widths are assessed 
from images using analytic algorithms based on the brightness threshold1,18,19, gradients2,20,21, Fourier and wave-
let transformations21,22 or deep learning models3,4,9,10,13–16,21,23,24. A deep convolutional neural network (CNN) 
automatically extracts features from images, enabling the assessment of crack widths based on a training sample. 
In visual crack width assessment, several specific features, requirements, and factors affect the measurements.

Tomczak et al.17 presented a semiautomated crack width measurement method that combines preprocessing 
with a scale-invariant feature transform (SIFT) and an analytic edge detection algorithm (AED). The images 
acquired after the subsequent stages of self-healing are covered with a dense network of grid lines transversely 
crossing the cracks. Along the gridlines, brightness degree profiles are extracted for crack width assessment, 
and two analytic algorithms based on the first and second derivatives of the profiles are applied. This approach 
enables the self-sealing process to be monitored at many of the same locations after each subsequent observation 
stage. This is an important feature for precisely assessing self-healing progress. Recently, valuable datasets for the 
development of machine learning models to aid in the detection and assessment of crack geometry in various 
engineering structures have become available25–29. Crack features such as width or area, detection accuracy or 

Department of Civil & Geotechnical Engineering and Geomechanics, AGH University of Krakow, al.Mickiewicza 30, 
30-059, Krakow, Poland. ✉e-mail: jakubjac@agh.edu.pl

1
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

## PDF Page 002

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 1  Structure of the study showing the data extraction operations used to produce the provided dataset.

noise reduction in the images were evaluated21. Jakubowski and Tomczak30 introduced a deep learning metasen-
sor (DLM) to measure crack width from high-resolution images and brightness profiles. The DLM was trained 
and evaluated using a dataset of 19,098 brightness profiles and reference crack width measurements, and the 
proposed deployment procedure included data drift evaluation and fine-tuning. Manual reference measure-
ments were obtained with the images at the exact locations of the extracted brightness profiles. This allowed 
the coupling of brightness profiles (one-dimensional images) with reference crack width measurements, and 
the development of a metasensor for semiautomatic, multilocation, and multistage crack width measurements.

This data descriptor complements the article of Jakubowski and Tomczak30; it provides a dataset, source 
images, and technical details of the data acquisition. High-resolution images are pre-processed, brightness pro-
files are captured, and reference and benchmark measurements are performed, as shown in Fig. 1. This dataset 
is unique because of its acquisition methodology, the type of data (crack brightness profiles), and the very large 
number of manual crack width measurements. The dataset can be used to train or pre-train new deep learning 
models or analytic algorithms for assessing crack width in concrete, without requiring laboratory experiments 
and manual measurements. These studies could aid in improving the durability and sustainability of concrete 
structures by enhancing the monitoring and understanding of self-healing mechanisms. The crack width assess-
ment methodology has a range of possible applications, however, it has been designed for, and is particularly 
useful for, self-healing investigations. It provides the ability to monitor each subsequent stage of self-healing 
process in a large number of fixed locations. Thus, it enables accurate estimates and sensitive statistical inference 
on the self-healing progress.

Methods
Specimen components, curing, and cracking. 
High-strength concrete mixtures (Table 1, CMd_0.28, 
and CMd_0.23) that are 2 and 20 months old at the time of crack induction are examined. Typically, the cement 
content of high-strength concrete formulations exceeds that of conventional concrete mixtures by at least a factor 
of two. A high cement content combined with a very low water content due to the use of an admixture with a high 
water reduction range leads to the inclusion of nonhydrated cement particles in the hardened concrete. These 
nonhydrated cement particles function as substrate reservoirs, which are crucial for autogenous self-healing.

The concrete specimens are prepared in ∅ 150 mm × 30  mm cylindrical steel moulds. After 2 days of cur-
ing, the cylindrical specimens are demoulded and cured for 7 days at a temperature of 20 ± 2 °C and a relative 
humidity of 90 ± 5% under a plastic cover. Then, the specimens are placed in a water bath for 2 or 20 months at 
a temperature of 20 ± 2 °C. After the ageing period, the cylindrical specimens are cut into four slices measuring 
∅ 150 mm × 75  mm. The sidewalls of all the specimens are protected by five layers of fiberglass-reinforced 
tape. Next, crack sizes in the range of 0–800 μm are induced in a splitting test using a Controls Automax 5 
testing machine at a loading speed of 125 N/s. The material is prepared in this manner to provide diversity in 
the composition of the high-strength concrete, the age of the composites at the time of crack induction, and the 
geometry of the cracks.

2
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Component
CMd_0.28
CMd_0.23

CEM I 42.5 R
626.9
819.7

0–2 mm sand
658.3
573.8

Dolomite crushed-stone aggregate 2–8 mm
1117.6
974.5

Water
157.1
159.9

Superplasticiser – CHRYSO® Fluid Optima 185
19.0
24.6

Water-binder ratio
0.28
0.23

Table 1.  Components of the concrete mixtures and their contents [kg/m3 of concrete]30.

Initial Gaussian blur
1.6 pixels

Steps per scale octave
3

Scale-invariant interest point detector

Minimum image size
64 pixels

Maximum image size
1024 pixels

Feature descriptor size
4

Feature descriptor

Feature descriptor orientation bins
8

Closest/next closest ratio
0.92

Maximal alignment error
25 pixels

Inlier ratio
0.05

Geometric consensus filter

Expected transformation
Rigid

Output interpolation
Yes

Table 2.  Set of recommended input parameter values for adjusting images using the SIFT method in ImageJ230.

High-resolution scanning of specimen surfaces. 
Images of all the internal surfaces of the specimen 
slices are digitally recorded using an Epson Perfection V600 Photo scanner with a CCD matrix, a 6400-dpi optical 
resolution and an optical density of 3.4 Dmax. The distance between the CCD matrix and the scanned surface is 
constant, and the pixel size is 3.96875 µm. The specimens are scanned immediately after crack induction (time 
point t1 = 0) and after t = 2, 4, 7, 14, and 28 days (time points t2–t6) of the self-healing process. Between obser-
vations, the specimens are kept in water at 20 ± 2 °C to induce self-healing. Before scanning, the specimens are 
removed from the water and dried at 24 ± 2 °C for 2 h to reduce surface moisture. To eliminate the influence of 
varying ambient lighting, each scan is performed under a black matte and an opaque mat. No image correction 
is performed during scanning. If the surface image does not cover the entire brightness range (0–255), it is res-
canned. The surface scans are stored on disks as TIFF files. As a major component of the tests, a total specimen 
area of 2100 cm2 is selected for 16 specimens of CMd_0.28 and CMd_0.23.

Scale-invariant image preprocessing. 
Image preprocessing is performed using the ImageJ2 (version 
2.9.0/1.53t) programming environment31. Images of the same area on the specimen surface are recorded in a 
chronologically ordered stack. Then, the same coordinate system is applied to all the packed images using the 
SIFT method32. Stacking and processing using SIFT are performed using the recommended parameters listed 
in Table 2. This is considered important because the self-healing process alters crack appearance at each stage.

The SIFT algorithm can be divided into several stages. First, a scale-space pyramid of the obtained image is 
created. This implies that the original image is repeatedly blurred with the Gaussian filter, generating images of 
different resolutions. Moreover, this enables the detection of features at different scales, which is a fundamental 
aspect of the algorithm. The algorithm then detects extremes in scale space. At each scale, the local areas of the 
image are analysed to identify the feature points. These points are where the gradient of the image reaches its 
maximum or minimum in a specific area and at a given scale. Second, the orientation of the features is deter-
mined. For each feature point, the algorithm calculates the orientation based on the image gradient around 
the point. This allows the rotation of the object and renders the features invariant to changes in orientation. 
Finally, the algorithm generates a feature description by dividing the area around the feature point into smaller 
subregions and calculating the gradient histograms for each of these subregions. The histograms are then com-
bined into a unified vector constituting the feature description. The feature description vectors are normalised 
to ensure invariance to changes in illumination and contrast. In addition, they are reduced to a fixed length, 
making it easy to compare the features among different images.

Crack detection and region of interest determination. 
Using the procedures described by Tomczak 
et al.17, the prepared image stacks are input into an algorithm that identifies points with the minimum brightness, 
corresponding to black in crack areas. The search for points that meet the criteria is performed based on the coor-
dinate system introduced in the image. Crack detection is performed for the first image in the stack, corresponding 
to the moment immediately after crack induction. The detected points along the cracks are automatically covered 
by a grid of intersecting lines with a spacing of no less than 100 pixels between them as regions of interest (ROIs). 
Subsequently, the grid lines are automatically rotated such that they are perpendicular to the local crack axis. The 
required rotation angle is determined based on the coordinates of the next-closest detected point in the crack area. 

3
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Component | CMd_0.28 | CMd_0.23 |
| --- | --- | --- |
| CEM I 42.5 R | 626.9 | 819.7 |
| 0–2 mm sand | 658.3 | 573.8 |
| Dolomite crushed-stone aggregate 2–8 mm | 1117.6 | 974.5 |
| Water | 157.1 | 159.9 |
| ®<br>Superplasticiser – CHRYSO Fluid Optima 185 | 19.0 | 24.6 |
| Water-binder ratio | 0.28 | 0.23 |

### Detected grid for Table 2

| Scale-invariant interest point detector | Initial Gaussian blur | 1.6 pixels |
| --- | --- | --- |
|  | Steps per scale octave | 3 |
|  | Minimum image size | 64 pixels |
|  | Maximum image size | 1024 pixels |
| Feature descriptor | Feature descriptor size | 4 |
|  | Feature descriptor orientation bins | 8 |
|  | Closest/next closest ratio | 0.92 |
| Geometric consensus filter | Maximal alignment error | 25 pixels |
|  | Inlier ratio | 0.05 |
|  | Expected transformation | Rigid |
|  | Output interpolation | Yes |

## PDF Page 004

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 2  An example of a brightness profile for a crack grid line along with characteristic points visible in an 
image of the concrete surface. The width of the crack measured by the operator is marked by the yellow line;  
the orange line indicates the bevelled area of the crack edge.

Finally, the angle of rotation of each grid line is determined based on the position of the nearest preceding point. 
Subsequently, the brightness profiles of the cracks along all the grid lines at all self-healing stages are extracted. 
The results are compiled in a dataset of brightness profiles (one-dimensional images) of the crack cross-sections 
Figure 2 shows an example of a brightness degree profile with characteristic points. Figure 3 contrasts a 
specimen and brightness profiles immediately after crack induction and after 28 days of self-healing.

Reference measurements of crack widths. 
The manual measurement of crack width is based on the 
visual inspection of crack grid lines on preprocessed images. For this study, 19,098 manual measurements are 
performed using the ImageJ2 programming environment and graphical user interface31.

In general, manual measurements should be performed in the most natural way possible, under repeatable 
conditions across the test sample. For the presented dataset, the operator used a 13.3’ Retina matrix monitor 
with a resolution of 2560 × 1600 pixels, with close to full DCI-P3 gamut coverage and an average fixed screen 
brightness of 250 nits. During the measurements, the operator was positioned at a distance of approximately 
70 cm from the monitor and, due to the glossy coating of the matrix, care was taken to avoid direct light reaching 
the screen to minimize reflections of light. In ImageJ2, the default zoom level was 200%. For the dataset in this 
study, the operator aimed to search for points corresponding to the greatest gradient in brightness intensity 
along the intersection line on each side of the central part of a crack. These points represent transitions in the 
pixel intensity values that can be interpreted as the boundary between the deeper regions of a crack, typically 
characterized by darker tones, and the brighter surface of the scanned material sample. If bevelling of the crack 
edges was observed in the intersection line area, the area interpreted as bevelling (Fig. 2, orange line) would not 
be included in the crack width measurement. The distance between the detected points which meet the above 
criterion is then assessed with ImageJ2 GPU. Technically, the process involves connecting the detected charac-
teristic points, which reflect the edges of the cracks, and reading off the length of the line drawn by the operator. 
If more than one crack is found in the grid-line area, only the width of the crack located in the central part of 
the grid line is measured. The measurements should be verified and corrected until their repeatability reaches 
acceptable levels. An example of manual measurements of crack width at different test points is shown in Fig. 4.

Discussion. 
The quantitative monitoring of self-healing is challenging regardless of the technique used. 
Visual crack width measurement is the most common method for quantitative self-healing monitoring. Process 
monitoring requires the repeated high-resolution measurement of the same specimen in subsequent stages 
of self-healing, ideally at the same locations. Sufficiently precise assessments are required to detect changes in 
stage-by-stage crack widths. The measurement conditions, lighting, and surface humidity may affect the crack 
width assessment results. The self-healing material that fills a crack may appear at different crack depths, and its 
colour and brightness may change. Moreover, the edges of older cracks are less pronounced and rounder than 
the edges of fresh scratches and cracks. They are often irregularly and randomly chamfered, making their images 
and widths fuzzy. The artefacts appearing in the transformed digital images can influence the width estimation 

4
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 3  Scans of a specimen with cracks that formed immediately after induction (t1 = 0) and after self-healing 
(t6 = 28 d), along with grid lines and degree of brightness profiles. A clear change in the brightness degree 
profiles can be seen after 28 days of curing, when new material can be observed in the area of cracks.

results. The filling of a crack through self-healing reduces the crack width and could cause it to disappear. Such 
fully sealed cracks are difficult to detect with automatic methods and thus influence subsequent statistical analy-
ses when manually identified. Self-healing occurs in heterogeneous and random patterns. Notably, along the same 
crack, the crack width may decrease in some places and increase in others. Small crack widths are common and 
important for monitoring self-healing, although accurately measuring them is difficult.

Data Records
The dataset and images have been shared as a Zenodo record titled “Dataset for developing deep learning models 
to assess crack width and self-healing progress in concrete (krkCMd)”33.

The data record include:

	 1.	 krkCMd_table.csv: delimited, comma-separated text file containing a resultant dataset of 19,098 crack 

brightness degree profiles, reference crack width measurements by operator, benchmark crack width meas-
urements by the DLM metasensor and AED detector.
	 2.	 krkCMd_images.zip: archive containing source image files in folders by test series:

• 
stacked images of cracks in subsequent stages of self-healing (.tif files)
• 
zip archives assigned to image stacks and containing sets of ImageJ data files.roi,
• 
ImageJ.roi files specifying the locations of grid lines in the images.

	 3.	 krkCMd_scripts.zip: archive containing custom scripts supporting image preprocessing and computing 

benchmark variables.

The total volume of the datafiles is approximately 36 GB.
The dataset consists of 510 variables and 19,098 cases, as shown in Table 3. There are no missing data in this 
set. Variables 7–507 include the brightness degree profiles extracted from the images along the network of grid 
lines during the six self-healing stages. Variable 508 (MANwidth) includes manual crack width measurements 
for the same images and brightness profiles. Manual measurements are obtained from source images along the 
grid lines and serve as the reference values for developing new deep CNN regression models. Additionally, vari-
ables 509-510 (DLMwidth, AEDwidth) include benchmark measurements acquired from the brightness degree 
profiles obtained using the earlier built DLM and AED models. The histograms, boxplots and scatterplots in 
Figs. 5–6 characterise the crack width assessment variables 508–510. Source images and grid line data are also 
provided (.tif,.zip,.roi).

5
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 4  Operator view in ImageJ2 during manual measurements of crack width on concrete surface scans 
immediately after crack induction (t1 = 0, top panel) and after 28 days of self-healing (t6 = 28 d, bottom panel); 
red lines show the grid of intersection lines while yellow lines correspond to the lengths measured by the 
operator when determining the crack width in their area; in the case shown, the measured crack widths were 
127–302 μm for the time point t1, and 80–151 μm for the time point t6.

Technical Validation
Factors affecting the extracted brightness profiles and crack width measurements. 
In the ini-
tial stage of developing the methodology for crack width assessment, we investigate the effect of experimental 
conditions on crack measurements and their uncertainty. To improve the measurement procedure and make 
it more robust, we examine factors that could affect the measurements. For this research, a composite porous 
material with a given water absorption capacity is used; notably, differences in the moisture level of the specimen 
manifest as different changes in brightness levels in different areas. The variability in the moisture content, as well 
as the colouration of the scanned surface itself, is amplified owing to the presence of carbonate coarse aggregates 
with different water absorption and colours compared to those of the cement matrix. This creates conditions for 
greater variability in the surface brightness profiles than is the case when the exterior surface of concrete is cov-
ered with a uniform-colour cement slurry. This difference is important for determining crack widths and training 
CNNs. Moreover, self-healing processes result in the accumulation of material in the volume of cracks and their 

6
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Var. No
Var. name
Short description
Type

1
No
Case number; brightness profile number
Integer

2
Profile
Brightness profile unique label, comprising a series, image, grid line and stage labels
String

3
Series
Test series label comprising concrete mix label and self-healing duration
String

4
Image
Image number within test series
Integer

5
Grid
Grid line label
String

6
Stage
Self-healing stage number within test series
Integer

501 variables representing a 501-pixel-long digital brightness level profile, denoting the brightness 
degree of the successive pixels along the grid lines transversely crossing the crack mouth. Values 
range from 0 (black) to 255 (white). Results are interpolated by image preprocessing and stored as real 
numbers.

7 … 507
x1 … 501

Single

508
MANwidth
Manual, reference assessment of crack width by an operator [µm]
Single

509
DLMwidth
Crack width assessment by a deep CNN model30 [µm]
Single

510
AEDwidth
Crack width assessment by a threshold-based analytic edge detector [µm]
Single

Table 3.  Structure of the dataset.

Fig. 5  Histograms (top) and boxplots (bottom) of the three crack width measurements related to the 19,098 
brightness profiles: measurements by an operator, a DLM, and an AED. The boxplots indicate medians, 
quartiles, and min and max values.

vicinity, usually with a lighter colour than the surroundings (Fig. 3). Furthermore, positioning a specimen at the 
same location on the scanner is difficult when scanning the surface at different points in time, as differences could 
affect illumination angles and images of the crack mouth. Manual measurements are influenced by variations in 
operator practices and measurement procedure details. In summary, the major random factors that possibly affect 
the measurements are (1) the specimen position on the scanner, which influences crack illumination, (2) the 

7
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

### Detected grid for Table 3

| Var. No | Var. name | Short description | Type |
| --- | --- | --- | --- |
| 1 | No | Case number; brightness profile number | Integer |
| 2 | Profile | Brightness profile unique label, comprising a series, image, grid line and stage labels | String |
| 3 | Series | Test series label comprising concrete mix label and self-healing duration | String |
| 4 | Image | Image number within test series | Integer |
| 5 | Grid | Grid line label | String |
| 6 | Stage | Self-healing stage number within test series | Integer |
| 7 … 507 | x1 … 501 | 501 variables representing a 501-pixel-long digital brightness level profile, denoting the brightness<br>degree of the successive pixels along the grid lines transversely crossing the crack mouth. Values<br>range from 0 (black) to 255 (white). Results are interpolated by image preprocessing and stored as real<br>numbers. | Single |
| 508 | MANwidth | Manual, reference assessment of crack width by an operator [µm] | Single |
| 509 | DLMwidth | Crack width assessment by a deep CNN model30 [µm] | Single |
| 510 | AEDwidth | Crack width assessment by a threshold-based analytic edge detector [µm] | Single |

## PDF Page 008

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 6  Crack width measurements by a DLM (left) and an AED (right) against manual measurements at 19,098 
grid lines.

surface moisture content of the material, which influences brightness, and (3) the operator performing manual 
measurements.

Experiments and metrics used. 
To evaluate the effects of these three factors on the measurements, we 
perform three experiments, changing one factor at a time. Crack widths are measured through manual, DLM, and 
AED methods. Each experiment is performed using different specimens and grid-line sets. The data acquisition 
process and conditions (methodology, image acquisition and preprocessing, type of specimen material, scanner 
equipment and software used, and measurement instructions) are the same as or similar to those described above. 
Therefore, this work provides technical validation of the data acquisition methodology and, consequently, the 
dataset.

Each experiment is performed to assess the effect of different factor on the crack width measurements and 
measurement uncertainty. Crack widths are measured along the set of grid lines (subjects) at different factor 
levels; therefore, the measurements are considered multiple dependent samples. The first-choice schema used for 
comparison is the repeated-measures analysis of variance (ANOVA); however, the corresponding assumptions 
and the large number of observations and factor levels in this study may justify the use of a nonparametric or 
multivariate approach. For the three experiments, the repeated-measures ANOVA F-test, as well as the Friedman 
test and Wilks test, indicate statistically significant differences among the facto level groups with p-values less 
than 0.00001. Tests based on large dependent sample sets even slight differences classify as statistically signifi-
cant, therefore, we focus on effect size. To quantify effect size, generalized eta-squared34 (ηG

2) is used, which is a 
proportion of variance based index. Its values are ranging from 0 to 1 and reflect an increasing discrimination of 
measurements and increasing effect of the factor on measurements. Generalized eta-squared is appropriate for 
dependent samples analysis, allows for comparisons across different designs and can be interpreted against the 
Cohen’s benchmarks35,36, therefore, its use is justified for this study. Boxplots illustrate the measurement discrim-
ination by factor level. Scatterplots illustrate the dispersion around the subject means and the measurement 
variability not explained by the subjects. The root-mean-square deviation (RMS), which is an absolute measure 
of this variability, is used to estimate standard measurement uncertainty and reproducibility.

w
w
1
(
)

N

M

RMS

2
∑∑
=
−

j
i

NM

j

(1)
i

j

j
i
2
2

N
w
w

j
M

(
)

2
η
=
∑
−

j

(
)
(2)
G

i
N

j
M

∑∑
−

w
w

i is the crack width 
measurement for the i-th factor level along the j-th grid line; wj is the mean crack width along the j-th grid line; 
w i is the mean crack width for the i-th factor level sample; and w is the grand mean. The formulas above apply 

where N is the number of factor levels (groups); M is the number of grid lines (subjects); wj

for dependent samples (repeated measures) designs.

2
η are interpreted using 
benchmarks provided by Cohen35: small value 0.01, medium value 0.06, large value 0.14. These benchmarks we 
consider low36,37, however, they allow to distinguish qualitative descriptions of the G

Authors interpret RMS value below 20 µm as low and above as moderate. Effect sizes G

2
η values, small in this 
experiment.

8
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 7  Boxplots illustrating the group statistics for the three experiments (position, moisture, and operator). 
The medians, quartiles, minimum and maximum values of the manual measurements by factor level are 
displayed.

Fig. 8  Scatterplots by factor (position, moisture, and operator). Each point indicates the manual crack width 
measurement vs. the mean measurement along the same grid line.

1
Crack width measurement method
Manual

2
Factor
Position
Moisture
Operator

3
Sample size/number of factor levels
1134/6
1134/6
945/5

4
Generalized eta-squared ηG

2
0.0003
0.0049
0.0292

5
Root mean square deviation RMS [µm]
7.4
18.2
16.6

Table 4.  Effects of the experimental factors (specimen position on the scanner, moisture level, and operator) on 
manual measurements. Factor effect size ( G

2
η ) and dispersion statistic (RMS).

Effects of the factors on measurements. 
Three experiments are performed on the CMd_0.28 concrete 
specimens (Table 1). The first experiment is performed to assess the effect of inaccuracies in the position of the 
specimen on the scanner plate, resulting in different crack illumination levels. The specimen is scanned six times, 
with its orientation changed within an angle range of 10° and the location changed by 4 cm or less. Subsequently, 
operator performs manual crack width measurements along the grid lines (subjects) at all positions (factor levels). 
Boxplots by position show the homogeneity of the plotted group statistics (Fig. 7). However, the boxplot statistics 
do not consider group dependency, unlike the repeated-measures ANOVA. A generalized eta-squared of 0.0003 
(Table 4) indicates small effect of specimen position on the manual measurements. An RMS of 7.4 µm and a 
tightly linearly arranged scatterplot (Fig. 8) indicate low measurement uncertainty. In addition, the DLM and 
AED measurements demonstrate a small effect size and low measurement uncertainty (Table 5).

9
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

### Detected grid for Table 4

| 1 | Crack width measurement method | Manual |  |  |
| --- | --- | --- | --- | --- |
| 2 | Factor | Position | Moisture | Operator |
| 3 | Sample size/number of factor levels | 1134/6 | 1134/6 | 945/5 |
| 4 | Generalized eta-squared η2<br>G | 0.0003 | 0.0049 | 0.0292 |
| 5 | Root mean square deviation RMS [µm] | 7.4 | 18.2 | 16.6 |

## PDF Page 010

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

1
Crack width measurement method
DLM
AED

2
Factor
Position
Moisture
Position
Moisture

3
Sample size/number of factor levels
1134/6
1134/6
1134/6
1134/6

2
0.0004
0.0163
0.0008
0.0236

4
Generalized eta-squared ηG

5
Root mean square deviation RMS [µm]
7.8
25.5
11.3
29.4

Table 5.  Effects of specimen position and moisture level on DLM and AED measurements. Factor effect size 
(ηG

2) and dispersion statistic (RMS).

The second experiment is performed to evaluate the effect of specimen saturation and brightness 
on the measurements. Based on the results, the effect size is small (0.0049). Boxplots show the similar-
ities in group statistics. An RMS of 18.2 µm and the scatterplot indicate low measurement dispersion. 
Furthermore, the DLM and AED measurements show small to medium effect size and moderate measure-
ment uncertainty.

The third experiment is used to examine the measurements by the five operators for the same set of grid 
lines. The effect size is 0.0292 (Table 4), the measurement dispersion RMS is 16.6 µm. These results indicate 
small to medium differences among the operators, low uncertainty and high reproducibility of the measure-
ments. In this experiment, all operators measure the crack widths from the same scans and grid lines; there-
fore, the DLM and AED measurements do not depend on the operator and the operator effect analysis is not 
applicable.

The three experiments are used to examine the measurement methodology applied to produce the dataset. 
The methodology, spanning several stages and interim procedures, is evaluated based on the resultant measure-
ments. The results indicate that inaccuracies in positioning the specimen on the scanner and the related changes 
in illumination have a small effect on the measurements. The specimens should be carefully positioned on the 
scanner at each subsequent stage of self-healing, however, the procedure in use is sufficient.

The measurement method is based on the visual assessment of crack widths. Therefore, diverse specimen 
surface moisture levels might affect the homogeneity and dispersion of measurements. The results show that the 
effect size and uncertainty are small or small to medium. However, a more rigorous procedure for drying and 
ensuring the same surface moisture level has been used for collecting the dataset presented in the data descriptor.

Although operators clearly influence crack width measurements, the study results show that the effect size 
and measurement uncertainty are small to medium. The results show that to obtain consistent and reproducible 
results, all measurements do not need to be performed by the same operator. However, the measurements in the 
dataset are obtained by the same trained operator following the same measurement procedure. In summary, the 
results of the three experiments show that the measurement uncertainty and sensitivity considering difference 
factors is small to medium. Thus, the experiments positively validate the measurement methodology that assures 
the quality of the dataset.

Usage Notes
Using the data for training and testing deep CNNs. 
The presented dataset is suitable for developing 
deep CNN models for measuring crack widths based on crack brightness degree profiles. Brightness profiles 
and manual reference measurements are included. The stacked source images coupled with grid line files are 
provided, allowing users to repeat the procedures performed by the authors or to carry out multitude of other 
operations. This also enables users to avoid time-consuming laboratory work and manual reference measure-
ments and to focus on self-healing data analytics or deep CNN model building, hyperparameter optimisation, 
and model deployment. The same set of crack widths is measured based on the provided brightness profiles using 
the authors’ own CNN metasensors and analytic threshold-based crack edge detectors. The results are provided in 
the dataset as supplementary variables for benchmarking. Since the dataset is the result of an experimental study 
of concrete self-healing, it can also be used for self-healing studies.

Limitations. 
Based on the characteristics of the source images resulting from the use of constant lighting 
conditions and a single resolution when imaging the surface of the specimens, the results of this study may not 
align with those of analogous tests based on images using other types of equipment, such as digital cameras or 
smartphones. Furthermore, the results are based on the testing of high-strength concrete containing light- and 
dark-coloured coarse aggregates. This study did not test composites with significantly different compositions, 
such as those containing only microaggregates or reinforcing fibres. Therefore, the results may be affected by 
factors not considered in the presented study.

Code availability
Image preprocessing and crack width measurements are performed using the ImageJ2 (version 2.9.0/1.53t) 
programming environment31. The image registration process is carried out using the SIFT procedure32 
implemented in ImageJ. The set of used registry parameters is included in Table 2. The Zenodo record33 contains 
scripts supporting image preprocessing and computing benchmark variables.

Received: 8 October 2024; Accepted: 15 January 2025;
Published: xx xx xxxx

10
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

### Detected grid for Table 5

| 1 | Crack width measurement method | DLM |  | AED |  |
| --- | --- | --- | --- | --- | --- |
| 2 | Factor | Position | Moisture | Position | Moisture |
| 3 | Sample size/number of factor levels | 1134/6 | 1134/6 | 1134/6 | 1134/6 |
| 4 | Generalized eta-squared η2<br>G | 0.0004 | 0.0163 | 0.0008 | 0.0236 |
| 5 | Root mean square deviation RMS [µm] | 7.8 | 25.5 | 11.3 | 29.4 |

## PDF Page 011

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

References
	 1.	 Barkavi, T. & Natarajan, C. Processing Digital Image for Measurement of Crack Dimensions in Concrete. Civ. Eng. Infrastructures J. 

52, 11–22 (2019).
	 2.	 Dixit, A. & Wagatsuma, H. Comparison of Effectiveness of Dual Tree Complex Wavelet Transform and Anisotropic Diffusion in 

MCA for Concrete Crack Detection. in Proceedings - 2018 IEEE International Conference on Systems, Man, and Cybernetics, SMC 
2018 2681–2686, https://doi.org/10.1109/SMC.2018.00458 (Institute of Electrical and Electronics Engineers Inc., 2019).
	 3.	 Kim, B. & Cho, S. Automated vision-based detection of cracks on concrete surfaces using a deep learning technique. Sensors 

(Switzerland) 18 (2018).
	 4.	 Ni, F. T., Zhang, J. & Chen, Z. Q. Zernike-moment measurement of thin-crack width in images enabled by dual-scale deep learning. 

Comput. Civ. Infrastruct. Eng. 34, 367–384 (2019).
	 5.	 Deng, J., Lu, Y. & Lee, V. C. S. A hybrid lightweight encoder-decoder network for automatic bridge crack assessment with real-world 

interference. Meas. J. Int. Meas. Confed. 216, 112892 (2023).
	 6.	 Jang, K., Kim, N. & An, Y.-K. Deep learning–based autonomous concrete crack evaluation through hybrid image scanning. Struct. 

Heal. Monit. 18, 1722–1737 (2019).
	 7.	 Dang, L. M. et al. Automatic tunnel lining crack evaluation and measurement using deep learning. Tunn. Undergr. Sp. Technol. 124, 

104472 (2022).
	 8.	 Li, G., Ma, B., He, S., Ren, X. & Liu, Q. Automatic tunnel crack detection based on u-net and a convolutional neural network with 

alternately updated clique. Sensors (Switzerland) 20 (2020).
	 9.	 Ye, X. W., Jin, T. & Yun, C. B. A review on deep learning-based structural health monitoring of civil infrastructures. Smart Struct. 

Syst. 24, 567–585 (2019).
	10.	 Azimi, M., Eslamlou, A. & Pekcan, G. Data-Driven Structural Health Monitoring and Damage Detection through Deep Learning: 

State-of-the-Art Review. Sensors 20, 2778 (2020).
	11.	 Hu, W. et al. Machine vision-based surface crack analysis for transportation infrastructure. Automation in Construction 132, 103973 

(2021).
	12.	 Ren, Y. et al. Image-based concrete crack detection in tunnels using deep fully convolutional networks. Constr. Build. Mater. 234, 

117367 (2020).
	13.	 Fan, Z. et al. Ensemble of deep convolutional neural networks for automatic pavement crack detection and measurement. Coatings 

10 (2020).
	14.	 Huyan, J., Li, W., Tighe, S., Xu, Z. & Zhai, J. CrackU-net: A novel deep convolutional neural network for pixelwise pavement crack 

detection. Struct. Control Heal. Monit. 27 (2020).
	15.	 Nhat-Duc, H., Nguyen, Q.-L. & Tran, V.-D. Automatic recognition of asphalt pavement cracks using metaheuristic optimized edge 

detection algorithms and convolution neural network. Autom. Constr. 94, 203–213 (2018).
	16.	 Zhang, A. et al. Deep Learning–Based Fully Automated Pavement Crack Detection on 3D Asphalt Surfaces with an Improved 

CrackNet. J. Comput. Civ. Eng. 32, 04018041 (2018).
	17.	 Tomczak, K., Jakubowski, J. & Fiołek, P. Method for Assessment of Changes in the Width of Cracks in Cement Composites with Use 

of Computer Image Processing and Analysis. Stud. Geotech. Mech. 39, 73–80 (2017).
	18.	 Cho, H., Yoon, H. J. & Jung, J. Y. Effects of the ground resolution and thresholding on crack width measurements. Sensors 

(Switzerland) 18 (2018).
	19.	 Berrocal, C. G., Löfgren, I., Lundgren, K., Görander, N. & Halldén, C. Characterisation of bending cracks in R/FRC using image 

analysis. Cem. Concr. Res. 90, 104–116 (2016).
	20.	 Rivera, J. P., Josipovic, G., Lejeune, E., Luna, B. N. & Whittaker, A. S. Automated detection and measurement of cracks in reinforced 

concrete components. ACI Struct. J. 112, 397–405 (2015).
	21.	 Dorafshan, S., Thomas, R. J. & Maguire, M. Comparison of deep convolutional neural networks and edge detectors for image-based 

crack detection in concrete. Constr. Build. Mater. 186, 1031–1045 (2018).
	22.	 Zhang, D., Wang, W. & Li, V. C. Microcrack characterization of loaded Engineered Cementitious Composites via optical scans and 

photogrammetric analyses. Constr. Build. Mater. 318, 126000 (2022).
	23.	 Guo, P., Meng, W. & Bao, Y. Automatic identification and quantification of dense microcracks in high-performance fiber-reinforced 

cementitious composites through deep learning-based computer vision. Cem. Concr. Res. 148, 106532 (2021).
	24.	 Deng, J., Singh, A., Zhou, Y., Lu, Y. & Lee, V. C. S. Review on computer vision-based crack detection and quantification 

methodologies for civil structures. Construction and Building Materials 356, 129238 (2022).
	25.	 Dorafshan, S., Thomas, R. J. & Maguire, M. SDNET2018: An annotated image dataset for non-contact concrete crack detection using 

deep convolutional neural networks. Data Br. 21, 1664–1668 (2018).
	26.	 Bianchi, E. & Hebdon, M. Visual structural inspection datasets. Autom. Constr. 139, 104299 (2022).
	27.	 Zhang, L., Yang, F., Daniel Zhang, Y. & Zhu, Y. J. Road crack detection using deep convolutional neural network. in 2016 IEEE 

International Conference on Image Processing (ICIP) 3708–3712, https://doi.org/10.1109/ICIP.2016.7533052 (IEEE, 2016).
	28.	 Tomaszkiewicz, K. & Owerko, T. A pre-failure narrow concrete cracks dataset for engineering structures damage classification and 

segmentation. Sci. Data 10, 925 (2023).
	29.	 Ren, M., Zhang, X., Zhi, X., Wei, Y. & Feng, Z. An annotated street view image dataset for automated road damage detection. Sci. 

Data 11 (2024).
	30.	 Jakubowski, J. & Tomczak, K. Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete. Constr. 

Build. Mater. 422, 135768 (2024).
	31.	 Abràmoff, M. D., Magalhães, P. J. & Ram, S. J. Image processing with imageJ. Biophotonics International 11, 36–41 (2004).
	32.	 Lowe, D. G. Distinctive image features from scale-invariant keypoints. Int. J. Comput. Vis. 60, 91–110 (2004).
	33.	 Jakubowski, J. & Tomczak, K. Deposition of data for developing deep learning models to assess crack width and self-healing progress 

in concrete (krkCMd). Zenodo https://doi.org/10.5281/zenodo.11408398 (2024).
	34.	 Olejnik, S. & Algina, J. Generalized Eta and Omega Squared Statistics: Measures of Effect Size for Some Common Research Designs. 

Psychol. Methods 8, 434–447 (2003).
	35.	 Cohen, J. Statistical Power Analysis for the Behavioral Sciences (2nd ed.). https://doi.org/10.4324/9780203771587 (Routledge, 2013).
	36.	 Lakens, D. Calculating and reporting effect sizes to facilitate cumulative science: a practical primer for t-tests and ANOVAs. Front. 

Psychol. 4 (2013).
	37.	 Ferguson, C. J. An effect size primer: A guide for clinicians and researchers. Prof. Psychol. Res. Pract. 40, 532–538 (2009).

Author contributions
J.J. - Conceptualization, Data Analysis, Data Integration, Investigation, Methodology, Software, Writing - Original 
Draft, Writing - Review & Editing. K.T. - Conceptualization, Data Analysis, Data Integration, Investigation, 
Methodology, Software, Writing - Original Draft, Writing - Review & Editing.

Competing interests
The authors declare no competing interests.

11
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```

## PDF Page 012

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Additional information
Correspondence and requests for materials should be addressed to J.J.

Reprints and permissions information is available at www.nature.com/reprints.

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and 
institutional affiliations.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International 
License, which permits use, sharing, adaptation, distribution and reproduction in any medium or 
format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the 
Creative Commons licence, and indicate if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the 
material. If material is not included in the article’s Creative Commons licence and your intended use is not 
permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from 
the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.
 
© The Author(s) 2025

12
Scientific Data |          (2025) 12:165  | https://doi.org/10.1038/s41597-025-04485-z
```
