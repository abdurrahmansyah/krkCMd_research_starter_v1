---
paper_id: "LIT-132"
original_filename: "2026 Multimodal dataset for the detection and quantification of cracks in concrete using image and spatial data.pdf"
original_relative_path: "papers/2026 Multimodal dataset for the detection and quantification of cracks in concrete using image and spatial data.pdf"
original_pdf_sha256: "b4b769e9b339213dc6b8b2c63b1ab316a26ed75596326b9a0b773d8fbc39dd9d"
title: "Multimodal dataset for the detection and quantification of cracks in concrete using image and spatial data"
authors: "Krefft, Lorenz and Fröhlich, Daniel and Hoegner, Ludwig and Dauberschmidt, Christoph"
year: 2026
journal_or_conference: "Scientific Data"
doi: "10.1038/s41597-026-08662-6"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
www.nature.com/scientificdata

OPEN

Multimodal dataset for the 
detection and quantification of 
cracks in concrete using image and 
spatial data

DATA DESCRIPTOR

Lorenz Krefft   1 ✉, Daniel Fröhlich   2, Ludwig Hoegner1 & Christoph Dauberschmidt2

This dataset documents experimentally induced cracks in reinforced concrete test specimens produced 
under controlled laboratory conditions. It comprises five reinforced concrete specimens, each tested 
as one experimental series under stepwise three-point bending in a hydraulic loading frame, resulting 
in 37 load stages and 74 crack-segment observations. Crack widths were measured using Digital Image 
Correlation and a crack magnifier. The measurements are complemented by photographic images 
and laser scans. The dataset contains classified and colored point clouds. In addition, quantitative 
information on crack lengths, crack widths, and the coordinates of the crack centerlines is provided. 
The dataset also includes the captured images together with the corresponding intrinsic and extrinsic 
camera parameters. By linking image data with registered 3D point clouds, the dataset supports metric 
analysis of crack geometry and the evaluation of methods for automated crack detection on concrete 
surfaces. Compared to existing datasets, it combines image-based and point-cloud-based data and 
enables metric quantification of cracks.

Background & Summary
The early detection and quantification of cracks is central to assessingthe structural integrity of buildings1. In 
recent years, structural health monitoring has increasingly shifted from manual visual inspections to automated, 
sensor- and data-driven methods2,3.

For automated crack detection, image-based, point-cloud-based, or hybrid approaches are used mainly4. 
Image-based methods enable pixel-accurate segmentation of damaged areas, for example using semantic or 
instance-based segmentation models5,6. Point cloud-based methods, on the other hand, allow the metric locali­
zation of damage in three-dimensional space7,8. Nevertheless, both approaches have limitations. While 2D image 
data has no metric reference, fine crack structures in 3D point clouds are often only detectable to a limited extent 
and require extensively annotated training datasets for AI-based methods9.

Therefore, current studies combine high-resolution RGB image data with calibrated 3D geometries to 
achieve pixel-accurate segmentation combined with metric quantification10,11. However, there are still only a 
few publicly available datasets that provide image data, co-registered point clouds, and metric information on 
crack lengths and widths. Existing benchmark datasets focus primarily on the 2D segmentation of cracks12,13 and 
do not allow a direct evaluation of metric quantification methods.

To contextualize the scope of the CrackQuant dataset presented here, Table 1 compares it with selected pub­
licly available crack datasets. The comparison is based on the data products documented in the corresponding 
publications and dataset repositories. It considers the availability of 2D crack masks, metric 2.5D or 3D geom­
etry, calibrated images and camera poses, pointwise 3D crack annotations, 3D crack centerlines, quantitative 
crack-width measurements, and repeated acquisition states. 

Table 1 shows the selected datasets address complementary aspects of the crack-analysis workflow. Among 
the datasets included in this comparison, CrackQuant provides a particularly comprehensive combination of 
calibrated image and geometric data, cross-modal 2D and 3D annotations,crack-width measurements, and 
repeated acquisition states.

1Department of Geoinformatics, Munich University of Applied Sciences, Munich, Germany. 2Department of Civil 
Engineering, Munich University of Applied Sciences, Munich, Germany. ✉e-mail: lorenz.krefft@hm.edu

1
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

## PDF Page 002

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

2D 
crack 
masks

Metric 
2.5D / 3D 
geometry

Calibrated 
images and 
camera poses

Pointwise 
3D crack 
annotations

Quantitative 
crack-width 
data

Repeated 
acquisition 
states

3D crack 
centerlines

Dataset scope and data 
products

Dataset
Material / setting

dacl10k24
Reinforced-concrete 
bridges Field 
inspections

✓
—
—
—
—
—
—
Multi-class 2D damage 
segmentation.

NCCD-PF28
Reinforced-concrete 
structures Field 
inspections

2D annotations 
including narrow 
cracks below 0.3 mm.

✓
—
—
—
—
—
—

FIND31
Concrete/asphalt 
decks and roadways 
Laser scanning

✓
✓
—
—
—
—
—
Pixel-aligned intensity 
and range images.

krkCMd27
Concrete specimens 
Self-healing laboratory 
study

Repeated scans and 
manual crack-width 
measurements.

—
—
—
—
—
✓
✓

Multi-temporal 
Crack Segmentation 
Dataset26

Reinforced-concrete 
plate Controlled 
loading

Temporal image 
sequences with crack 
masks.

✓
—
—
—
—
—
✓

Image- PointClouds 
Multimodal Crack 
Segmentation 
Dataset30

Concrete, rock and 
pavement Depth 
camera

✓
✓
—
—
—
—
—
Synchronized image 
and point-cloud data.

DamCrack25
Concrete dam Drone 
and smartphone 
imagery

✓
✓
—
—
—
—
—
Annotated imagery and 
3D model data.

MetroDef3D Simple 
Concrete Crack 
v1.029

Synthetic metric 
geometry and 
metrology labels.

Synthetic rendered 
concrete surfaces
✓
✓
—
—
✓
✓
—

Calibrated imagery, 
registered point 
clouds, cross-modal 
annotations, 3D 
centerlines, crack-width 
measurements, and 
repeated load stages.

Reinforced-concrete 
beams Controlled 
three-point bending 
tests

CrackQuant18

✓
✓
✓
✓
✓
✓
✓

Table 1.  Comparison of selected publicly available crack datasets and their documented data products, 
based on publications and dataset repositories accessed in July 2026. footnoteA check mark indicates that the 
corresponding data product was identified in the available documentation, a dash indicates that it was not 
identified.

The CrackQuant dataset is a multimodal laboratory dataset comprising artificially induced cracks in rein­
forced concrete test specimens. It provides calibrated multiview imagery, photogrammetrically reconstructed 
and metrically referenced 3D point clouds, crack width measurements obtained using Digital Image Correlation, 
and 3D crack centerlines. These complementary data products enable the validation of methods for crack 
detection, segmentation, and metric quantification, as well as the investigation of multimodal sensor-fusion 
approaches.

CrackQuant was deliberately designed as a laboratory dataset. Standardized specimens and loading accord­
ing to DIN EN 12390-1:2021-09 and DIN EN 12390-5:2019-10 ensure reproducible crack formation and 
controlled crack propagation, and enable reference measurements of crack width at defined load stages, comple­
mented by image-based reference data on crack location and length, which can hardly be obtained on real struc­
tures. The dataset can therefore be used to validate image-based, point-cloud-based and multimodal methods 
for detecting and quantifying cracks on concrete surfaces, with a focus on metric quantification.

As a consequence of this design, all observations originate from five specimens of identical geometry and 
loading configuration. Observations of the same specimen at different load stages are correlated, so the num­
ber of statistically independent samples corresponds to the number of specimens rather than to the number of 
experiments or crack-segment observations. In addition, a domain gap exists with respect to real structures, 
where surface contamination, material heterogeneity and challenging illumination can substantially complicate 
crack detection. Transferring results to field conditions therefore requires additional validation.

Methods
In five series of tests, the test specimens were placed in a hydraulic testing machine and subjected to increasing 
loads. This method allows cracks to be induced in the test specimens under controlled conditions. The cracks on 
the test specimens were recorded using four different sensors. The front side of the test specimens was recorded 
using a Digital Image Correlation system. On the rear side, the cracks were documented using a crack magnifier 
and a photogrammetric scan. The recordings were complemented by measurements taken with a handheld laser 
scanner.

Each test series corresponds to one physical specimen. Within a series, the same specimen was recorded at 
several successive load stages. Each load stage is referred to as an experiment. A crack segment observed at sev­
eral load stages therefore appears multiple times in the dataset.

With the exception of the camera used for photogrammetric image acquisition, all five test series were con­
ducted using the same experimental setup, loading procedure, and specimen geometry. A smartphone camera 

2
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

### Detected grid for Table 1

| Dataset | Material / setting | 2D<br>crack<br>masks | Metric<br>2.5D / 3D<br>geometry | Calibrated<br>images and<br>camera poses | Pointwise<br>3D crack<br>annotations | 3D crack<br>centerlines | Quantitative<br>crack-width<br>data | Repeated<br>acquisition<br>states | Dataset scope and data<br>products |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dacl10k24 | Reinforced-concrete<br>bridges Field<br>inspections | ✓ | — | — | — | — | — | — | Multi-class 2D damage<br>segmentation. |
| NCCD-PF28 | Reinforced-concrete<br>structures Field<br>inspections | ✓ | — | — | — | — | — | — | 2D annotations<br>including narrow<br>cracks below 0.3 mm. |
| FIND31 | Concrete/asphalt<br>decks and roadways<br>Laser scanning | ✓ | ✓ | — | — | — | — | — | Pixel-aligned intensity<br>and range images. |
| krkCMd27 | Concrete specimens<br>Self-healing laboratory<br>study | — | — | — | — | — | ✓ | ✓ | Repeated scans and<br>manual crack-width<br>measurements. |
| Multi-temporal<br>Crack Segmentation<br>Dataset26 | Reinforced-concrete<br>plate Controlled<br>loading | ✓ | — | — | — | — | — | ✓ | Temporal image<br>sequences with crack<br>masks. |
| Image- PointClouds<br>Multimodal Crack<br>Segmentation<br>Dataset30 | Concrete, rock and<br>pavement Depth<br>camera | ✓ | ✓ | — | — | — | — | — | Synchronized image<br>and point-cloud data. |
| DamCrack25 | Concrete dam Drone<br>and smartphone<br>imagery | ✓ | ✓ | — | — | — | — | — | Annotated imagery and<br>3D model data. |
| MetroDef3D Simple<br>Concrete Crack<br>v1.029 | Synthetic rendered<br>concrete surfaces | ✓ | ✓ | — | — | ✓ | ✓ | — | Synthetic metric<br>geometry and<br>metrology labels. |
| CrackQuant18 | Reinforced-concrete<br>beams Controlled<br>three-point bending<br>tests | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | Calibrated imagery,<br>registered point<br>clouds, cross-modal<br>annotations, 3D<br>centerlines, crack-width<br>measurements, and<br>repeated load stages. |

## PDF Page 003

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Property
Value

Physical specimens (Test series)
5

Load stages (Experiments)
37

Crack-segment observations (all load stages)
74

Images
649

Point clouds
116

Crack width range
0.04 mm - 0.29 mm

Crack length range
0.02 m - 0.20 m

Table 2.  Data Set Overview.

Test series
R1
R2
R3
R4
R5

Number of crack segment observations
14
6
15
22
17

Table 3.  Number of crack segment observations per test series.

Fig. 1  Distributions of the median crack widths and crack lengths across all crack segment observations in the 
dataset. (a) Histogram of the median crack widths. (b) Histogram of the median crack lengths.

was used for the first 13 experiments, while a Sony Alpha 6400 was used for the subsequent experiments. Further 
details on the camera systems and photogrammetric acquisition are provided in Section Images. The experi­
mental series do not represent different experimental categories. Variations between the series result from the 
individual crack formation processes and are reflected in the number, position, length, and width of the detected 
cracks.

Table 2 provides an overview of the CrackQuant dataset, including the numbers of test series, experiments, 
crack segment observations, images, and available point clouds, as well as the observed ranges of crack widths 
and crack lengths. Table 3 shows how many crack segment observations are included in a series of tests. Figure 1 
supplements this overview by showing the distributions of median crack widths and crack lengths across the 
dataset.

Construction of the test specimens. 
The geometry of the test specimens was selected in accordance with 
DIN EN 12390-1:2021-09. For square-based prisms, d1 = d2 and L≥2d, where d denotes the side length of the 
square cross-section. Accordingly, reinforced concrete beams with a cross-section of 150 mm × 150 mm (d1 × d2) 
and a length of L = 660 mm were cast.

The beams were constructed without internal stirrup reinforcement. A lower reinforcement layer of reinforc­
ing steel with 2
8 mm
× ∅
 was installed as longitudinal reinforcement. The concrete cover and bar spacing are 
shown in Fig. 2. The shear reinforcement was installed as external reinforcement.

Loading procedure. 
The tests were carried out as three-point bending tests in accordance with DIN EN 
12390-5:2019-10, as schematically illustrated in Fig. 2 (support span l = 580 mm). A total of n = 5 specimens were 
prepared and tested. The test specimens were neither preloaded nor pre-damaged.

To ensure crack initiation at midspan, a saw notch was introduced on the tension side as a local 
cross-sectional weakening (4 mm × 5 mm, width  × depth; location: midspan; see Fig. 2). Loading was applied 
under displacement control and increased stepwise until the target crack-width stage RWn was reached and held 
for static image acquisition. An Epsilon clip gauge (model 3541 gauge length 5 mm, travel length 7 mm) was 
mounted across the notch.

For evaluation, discrete target crack-width stages RWn were defined as primary comparison states, rather 
than fixed load levels. The notation RWn refers to the n-th prescribed crack width, with 

3
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 003: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 003: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 2  Geometry reinforcement layout and test setup of the beam specimen, including the saw notch and 
external shear reinforcement (dimensions in mm).

RW
{0 10, 0 15, 0 20, 0 25, 0 30, 0 35, 0 40, 0 50, 0 60, 0 70} mm
n ∈
.
.
.
.
.
.
.
.
.
.
.

Digital Image Correlation System. 
Prior to testing, the measurement area on each specimen was pre­
pared for digital image correlation (DIC). For this purpose, a 300 mm strip centered in the middle of the span 
(±150 mm) was coated with a white base layer and sprayed with a random black speckle pattern. DIC meas­
urements were performed using a Me-go Standard-5M camera with a sensor resolution of 2592  × 2048 pixels. 
The camera was equipped with a fixed-focal-length 50-mm lens providing a nominal angular field of view of 
14.5°. It was positioned at the same elevation as the specimen, with its optical axis passing through the center of 
the prepared measurement area. The specimen surface was illuminated from the front using an external light 
source equipped with a diffusor. Image evaluation was performed using GOM Correlate 2020 (Carl Zeiss GOM 
Metrology GmbH, Braunschweig, Germany).

The DIC evaluation was based on multiple profile sections arranged parallel to the longitudinal axis of the 
specimen and analysed line by line. For each evaluation line, the displacement component along the specimen 
length was considered.Local discontinuities in the displacement profile were interpreted as crack positions. In 
the outer regions 1 and 3, the measured displacement jump was projected onto the crack-normal direction to 
obtain the effective crack opening in accordance with the crack-kinematics approach described by Gehri et al.14.

Crack magnifier. 
Cracks on the rear face of the test specimens were recorded using a conventional crack 
magnifier and a camera after the respective target deformation level had been reached and held constant. A refer­
ence scale was placed coplanar to the specimen surface, and all images were acquired at a fixed working distance. 
Where possible, measurements of the crack width were taken at three points along its height, corresponding to 
the lower, middle, and upper thirds, for each crack. This procedure was applied sequentially for each crack, with 
all three measurement points being recorded before moving to the next crack.

Laserscanner and camera. 
The first experiment of each test series was recorded using a Lixel L2 Pro laser 
scanner. The laser scan data was then processed using LixelStudio 3.5.1.0_en software. In addition, the first exper­
iment in each series, as well as all subsequent experiments, were documented photographically.

Thirteen experiments were recorded using the camera of a Huawei P20 Pro smartphone with a resolution 
of 5472  × 7296 px. The remaining 24 experiments were documented using a Sony Alpha 6400 equipped with a 
35-mm fixed-focal-length lens. The images were captured at a resolution of 6000  × 4000 px.
The images from each experiment were used for photogrammetric analysis. Analysis was performed using 
Agisoft Metashape Professional 2.2.1. The corresponding reports for each analysis are stored in the respective 
directories. The results of the photogrammetric evaluations are 3D point clouds, which are only determined up 
to a scale factor.

To resolve this scale ambiguity, the first experiment of each series was also captured using a laser scanner, 
as mentioned earlier. The resulting point cloud is true to scale and is represented in a local coordinate system 
with the unit of measurement being meters. The photogrammetrically generated point cloud of the first test was 
therefore registered with the corresponding point cloud from the laser scan. Initial registration was performed 
using corresponding 3D points, while fine registration was carried out using an Iterative Closest Point algorithm.

Using this method, rotation, translation, and scaling were determined to transform the photogrammetric 
point cloud into the coordinate system of the laser scan. All further photogrammetric analyses of a test series 
are now transformed into the system of the registered photogrammetric point cloud from the first test of a test 
series using the same method, initially via corresponding points and fine registration using the Iterative Closest 
Point algorithm. In this way, all tests in a test series are available in one coordinate system with the unit of meas­
urement being meters.

As part of the photogrammetric analysis, the Distortion parameters as well as the internal and external cam­
era parameters are also determined. The previously calculated transformation parameters are applied not only 
to the point clouds but also to the external camera parameters. These describe the transformation from the 
common world coordinate system to the respective camera coordinate system. The determined camera parame­
ters are stored in the Cameras.json file. More detailed information on this is provided in the following chapters.

4
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 3  The point cloud from a representative experiment, in which 3D points representing cracked areas are 
coloured red.

Extraction of the center axes of cracks and classification of the point cloud. 
The 3D coordinates 
of the centerlines of the cracks are extracted using an image-based approach. For this purpose, the cracks in the 
corresponding images were manually annotated. Label Studio (version 1.15.0) was used for the annotation. The 
primary annotations were produced by one annotator in polygon format at the original image resolution.

The annotation target was defined as the visually identifiable open crack area. Polygon boundaries were 
placed along the outermost visible crack edges and included all visually distinguishable branches connected to 
the respective crack segment. Shadows, stains, pores, aggregate boundaries, surface texture, and other linear fea­
tures were not included. Crack paths were annotated only where they were visible in the image. No continuation 
was interpolated across occluded, strongly blurred, or otherwise non-assessable regions.

Each image was annotated independently. Based on these annotations, binary masks were generated in 
which cracked areas are marked in white. For each experiment, a sufficient number of images were annotated to 
ensure that all cracked areas were fully captured.

These masks are used to project the point cloud from an experiment onto the image plane and to determine 
which of the projected points lie within a mask. The model of a pinhole camera is used for the projection15. 
To ensure that only 3D points that are actually within the camera’s field of view and are not obscured by other 
objects are projected onto the image plane, a visibility check is performed according toKatz et al.16. Using this 
approach, the point cloud of the photogrammetric scan can be classified. The classification results are stored 
in the file ClassifiedPointCloud.las. In this file, 3D points located within a crack mask are coloured red and 
additionally saved as a separate class. Figure 3 shows an example of a colored point cloud. The points classified 
in this way are also used to determine the centerlines of the individual crack segments according to the method 
described in Krefft et al.17.

The end points of a crack centerline are determined by the extent of the crack classified 3D points, which in 
turn follows from the image annotations. Since cracks were annotated only where they were visible in the images 
and no continuation was interpolated across non-assessable regions, the crack extent is limited to the visually 
identifiable crack area. The start and end points of the centerline are given by the crack-classified points with 
the extreme coordinates along the crack direction. For tapering or gradually fading crack ends, the centerline 
therefore ends where the crack is no longer distinguishable in the images.

The calculated crack lengths and the 3D coordinates of the centerlines of the individual crack segments 
are saved in the GroundTruth.json file. In addition, the centerlines of the crack segments are exported in DXF 
format.

Data Records
The experimental dataset is freely available on the Zenodo platform18. The folder structure of the dataset is 
organized according to the experimental series. In total, the dataset comprises five experimental series (R1 
through R5). Each folder for an experimental series contains several subfolders that contain the data from the 
respective experiments under different load levels.

In Fig. 4, n denotes the test series and mmm the load stage within a series. The load stages are numbered 
in ascending order, so that the order of the experiment folders within a series reproduces the chronological 
sequence of the stepwise loading.

Crack segments Naming. 
The naming of crack segments in a test follows a uniform naming scheme across 
all test series. A maximum of three crack segments may occur per test specimen. The segments are numbered 
from left to right with the indices 1, 2, and 3, in accordance with the system shown in the following Figure 5.

Cameras.json. 
The internal and external camera parameters are stored in the Cameras.json file. The 
Intrinsics section contains the camera matrix K and the distortion parameters dist. These are structured accord­
ing to the definitions below in equations (1) and (2).



f
c

0




K



x
x

=

0

f
c

y
y

0
0
1
(1)





5
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: physical PDF page 005: 0 replacement/control and 12 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 4  Folder Structure of the Repository.

Fig. 5  Schema naming crack segments.

=
dist
k
k
p
p
k
( 1,
2,
1,
2,
3)
(2)

where
,
Focal Length

f
f

=

x
y

c
c

,
Principal point

=

x
y

k
k
k
p
p

1,
2,
3
Parameters of radial distortion
1,
2
Parameters of tangential distortion

=
=

For the external camera parameters, rotation and translation information is provided for each camera. These 
describe the transformation from the world coordinate system to the camera coordinate system. The rotation is 
described by a rotation matrix (3). The translation is defined by a translation vector (4). The cameras are named 
according to their corresponding images.

6
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 6  Structure of cameras.json.



r
r
r
r
r
r
r
r
r
(3)



11
12
13


=
Rotation



21
22
23



31
32
33





t
t
t
(4)




=



x

Translation

y



z



Figure 6 shows the structure of the JSON file in which the internal and external camera parameters are 
stored.

Laser_Reference.las. 
Each test series was initially recorded using a laser scanner. The corresponding point 
cloud is stored in the respective folder for that test series. The point cloud includes the intensity values from the 
laser scan. The laser scanner point cloud serves as the metric reference of a test series. It is used to determine the 
scale and position of the photogrammetric point clouds through registration. For quantitative crack analyses, the 
photogrammetric point clouds should be used, as they are available for every experiment and form the basis of 
the reference data in GroundTruth.json.

PointCloud.ply. 
This point cloud file is located in the folder for each individual experiment. It contains the 
3D point cloud from the photogrammetric scan. The point clouds are colored. In addition, the point clouds of 
each experiment are registered to the first experiment in a series, which is registered to the Laser_Reference.las 
point cloud.

In the scalar values of the point clouds are also stored the cloud-to-cloud distances from the registration, 
which describe the deviation of a test’s photogrammetric point cloud from the reference point cloud of that test.

PointCloud_cropped.ply. 
PointCloud_cropped.ply is derived from PointCloud.ply and contains only the 
points located within a crack-relevant region of interest. The region of interest is determined separately for each 
experiment using the crack classified points in ClassifiedPointCloud.las.

A local plane is fitted to the crack-classified points using principal component analysis. An oriented bound­
ing box aligned with this plane is subsequently defined. Along the two directions within the fitted plane, the lim­
its of the bounding box correspond to the minimum and maximum coordinates of the crack-classified points.

All points of PointCloud.ply located within this bounding box are retained in PointCloud_cropped.ply. 
The original scalar values, including the cloud-to-cloud distances described in Section Point-Cloud.ply, are 
preserved.

Images. 
The “Images” folder contains the images taken for each experiment. For the first 13 tests, the camera 
of a Huawei P20 Pro smartphone with a resolution of 5472  × 7296 px was used. For the remaining 24 tests, a Sony 
Alpha 6400 with a resolution of 6000  × 4000 px was used. A lens with a fixed focal length of 35 mm was used for 
this.

7
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: physical PDF page 007: 0 replacement/control and 22 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 7  Structure of GroundTruth.json.

GroundTruth.json. 
This file contains the reference data for the cracks. This data includes the coordinates of 
the cracks’ centerlines, the crack widths, and the crack lengths. The file structure is shown in Fig. 7.

The crack segments of an experiment, as shown in the previous graphic, as i, j, and …, are named individu­
ally. The naming follows the scheme described in Fig. 5. This means that a test specimen has a maximum of three 
crack segments. The cracks are numbered sequentially from left to right. The crack on the far left is numbered 1, 
the crack in the middle of the test specimen is numbered 2, and the crack on the far right is numbered 3.

The crack widths of a segment are derived from the DIC measurements. Three summary statistics of the 
crack-width measurements are provided. The median crack width, the 5th percentile, and the 95th percen­
tile. These statistics characterize the distribution of the DIC-based crack-width measurements assigned to the 
respective crack segment. The median provides a robust representative value for the crack segment, while the 5th 
and 95th percentiles characterize the spread of the measured crack openings and describe the central 90% of the 
observed values without relying on potentially extreme minimum and maximum values, for example at strongly 
tapered crack ends or locations of local crack widening.

An empirical cross-method and cross-surface agreement assessment between the DIC measurements and 
crack-magnifier measurements is presented in Section Section Cross-method and crosssurface agreement of 
crack-width measurements. The observed 95% limits of agreement were −0.024 to 0.030 mm. These limits char­
acterize the combined deviations between the two measurement modalities and specimen surfaces.

The coordinates of the centerlines of the individual crack segments are derived from the annotated images. 
They are expressed in meters and are in the same coordinate system as the PointCloud.ply file. The crack lengths 
are calculated from these centerline coordinates and are likewise expressed in meters.

Crack widths and centerline geometry are linked at the level of individual crack segments via the crack 
numbering shown in Fig. 5. No point-wise correspondence between width values and centerline coordinates is 
provided.

Table 4 summarizes the origin of the quantities stored in GroundTruth.json and the analyses used to assess 
them. Only the crack widths are based on direct measurements and were compared with an independent meas­
urement method. The centerline coordinates and crack lengths are derived from manual image annotations and 
were assessed for internal consistency. No independent reference measurement is available for them.

ClassifiedPointCloud.las. 
This point cloud is based on the PointCloud.ply file. In this version, the 3D 
points located in areas with cracks are colored red and additionally marked via a classification. Coordinates 
belonging to cracks are assigned to class 2, while all other points are assigned to class 1.

CenterAxesDxf. 
This folder contains the centerlines of the crack segments saved as DXF files. The individual 
crack segments are named according to the naming convention described in graphic Fig. 5.

Evaluation_example.json. 
The file Evaluation_example.json is only included in experiment R5_060, 
R5_050, R4_060 and R4_050. These files are provided only as sample evaluation files. Their structure corresponds 
to that of the JSON files described in the GroundTruth section. Unlike the reference data, these files contain 
fictional crack parameters and are intended solely to demonstrate the evaluation procedure described in Section 
Usage Notes.

Binary masks. 
This folder contains the binary masks of the individual experiments as PNG files named after 
the corresponding image files. Areas with cracks are shown in white. For each experiment, enough masks are 
provided to fully cover all areas with cracks. The masks were generated by rasterizing the manually annotated 
polygons at the original image resolution. No further processing, such as morphological operations, smoothing 
or removal of isolated pixels, was applied. The masks therefore contain only the visually identifiable crack regions 
as defined by the annotation guidelines.

8
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

## PDF Page 009

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Field
Source
Type
Assessment

width_mm_median, width_
mm_q05, width_mm_q95
DIC, front face
Measured
Cross-method and crosssurface agreement of 
crack-width measurements

Consistency of Annotations Geometric accuracy of 
3D reconstruction Consistency check of extracted 
crack centerlines

coordinates, length_m
Manually annotated binary masks, 
photogrammetry, point-cloud registration
Derived

Table 4.  Origin and assessment of the reference quantities provided in GroundTruth.json.

GOM.gsnap. 
This file contains the statically acquired images of the individual experiments used for the DIC 
evaluation. The data are provided in the proprietary GOM .gsnap format.

CrackMagnifier.xlsx. 
The CrackMagnifier.xlsx file contains the crack widths measured using the crack mag­
nifier. The file contains worksheets R1 through R5, which represent the test series. Each worksheet has 4 columns. 
The “Test series” column contains an individual test series. The “Experiment” column identifies the individual 
experiment. The following column, “Crack Number,” refers to the crack number according to the naming conven­
tion from Fig. 5. The last column, “Crack width [mm]” lists the crack widths in millimeters.

DICCrackWidth.csv. 
The DICCrackWidth.csv file contains the results of crack width measurements taken 
by the DIC system. The file contains 4 columns. The first two columns, “x_coordinate_mm” and “y_coordinate_
mm”, list the positions of the crack widths. These are image coordinates from the DIC measurements, but are 
already specified in millimeters. The “crackopening_mm” column specifies the crack width in mm. In the last 
column, “Crack_Number”, the measurements are assigned to a crack segment and named according to the Fig. 5 
naming convention.

PhotogrammetricScanReport.pdf. 
The file PhotogrammetricScanReport.pdf provides details on the 
photogrammetric analysis. The report contains all necessary information regarding the photogrammetric analy­
sis, such as details on camera calibration, Reprojection errors, and processing parameters.

Accuracy of photogrammetric point clouds.csv. 
This file summarizes the quality of the photogrammet­
ric reconstructions and point-cloud registrations described in Section Geometric accuracy of 3D reconstruction.

Consistency of the extracted crack centerlines.csv. 
This file contains the results of the consistency 
assessment of the extracted crack centerlines described in Section Consistency check of extracted crack center­
lines. Each row corresponds to one experiment. The columns Test series and Experiment identify the experiment. 
For each crack segment (Crack 1 to Crack 3, numbered according to Fig. 5), the mean distance between the 
reprojected centerline and the crack pixels of the corresponding binary mask is given in pixels and in millimeters. 
Empty cells indicate that the respective crack segment does not exist in that experiment.

Overview of available files. 
Table 5 provides an overview of the files included in the CrackQuant dataset. 
It lists the file types and provides a brief description of each file.

Technical Validation
This chapter describes the quality, consistency, and uncertainty of the CrackQuant dataset. It evaluates the con­
sistency of the manual crack markings, the geometric quality of the photogrammetric 3D reconstructions and 
point cloud registrations, the agreement between crack width measurements determined using DIC and the crack 
magnifier, and the internal consistency of the extracted crack centerlines with the underlying binary crack masks. 
The analyses presented in this section are intended to characterize the reliability and limitations of the provided 
data products, not to independently validate or methodologically compare the underlying measurement methods.

Consistency of Annotations. 
To assess the consistency of the manual annotations, 30% of the binary 
masks (15 of 50 images) were annotated independently by a second annotator who had no access to the first 
annotation. The images of the subset were selected such that each combination of camera and test series is rep­
resented in proportion to its share of the dataset, resulting in 10 Sony and 5 Huawei images and 2, 2, 3, 3 and 5 
images from test series 1 to 5. Both annotators followed the same annotation guidelines. No adjudication was 
performed. The first annotation remains the published reference data, and the second annotation was used solely 
to check inter-annotator agreement.

The agreement between the two annotation sets was quantified at the pixel level using precision, recall, and 
F1 score. These metrics were calculated globally across all masks in the analyzed subset by first aggregating the 
true positives, false positives, and false negatives of all masks and then determining the corresponding metrics.

Since the annotated cracks are very narrow structures, even minor spatial deviations of one pixel can lead to 
a significant reduction in strict pixel-by-pixel matching. Therefore, the metrics were calculated both based on 
strict pixel-by-pixel matching and by taking into account a spatial tolerance of one pixel. In the tolerance-based 
evaluation, a crack pixel was considered a match if a corresponding crack pixel from the other annotation was 
located within a radius of one pixel.

As Table 6 shows, a precision of 0.91, a recall of 0.64, and an F1 score of 0.75 were achieved using a strict 
pixel-by-pixel evaluation. The high precision indicates that nearly all crack pixels marked in the second annota­
tion were also present in the reference. The comparatively low recall shows that the second annotation did not 
capture part of the reference crack pixels.

9
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

### Detected grid for Table 4

| Field | Source | Type | Assessment |
| --- | --- | --- | --- |
| width_mm_median, width_<br>mm_q05, width_mm_q95 | DIC, front face | Measured | Cross-method and crosssurface agreement of<br>crack-width measurements |
| coordinates, length_m | Manually annotated binary masks,<br>photogrammetry, point-cloud registration | Derived | Consistency of Annotations Geometric accuracy of<br>3D reconstruction Consistency check of extracted<br>crack centerlines |

## PDF Page 010

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

File
Short description

Cameras.json
A JSON file that contains the internal and external camera parameters.

Laser_Reference.las
Point cloud from a laser scan.

PointCloud.ply
Photogrammetric point cloud with RGB values and cloud-to-cloud distances in the 
scalar values.

PointCloud_cropped.ply
Photogrammetric point cloud with RGB values and cloud-to-cloud distances in the 
scalar values. This point cloud is cropped to the cracked area of a test specimen.

Images
Directory containing images from an experiment for photogrammetric analysis.

GroundTruth.json
A JSON file containing information about crack location, crack width, and crack 
length.

ClassifiedPointCloud.las
Point cloud based on the photogrammetric point cloud. Areas affected by cracks are 
colored red and classified as Class 2.

CenterAxesDxf
A directory containing the centerlines of cracks as DXF files.

Evaluation_example.json
Sample JSON file containing information about cracks. This file can be used for an 
illustrative evaluation against a GroundTruth.json file.

Binary masks
Directory containing binary masks of cracks.

GOM.gsnap
This file contains the statically acquired images of the individual experiments used for 
the DIC evaluation.

CrackMagnifier.xlsx
XLSX file containing the measurement results from the measurements taken with the 
crack magnifier.

DICCrackWidth.csv
The DICCrackWidth.csv file contains the results of crack width measurements taken 
by the DIC system.

PhotogrammetricScanReport.pdf
These PDF documents contain the reports of the photogrammetric analyses.

Accuracy of photogrammetric point clouds.csv
This file provides an overview of the point-cloud registrations and the quality of the 
photogrammetrically reconstructed point clouds.

This file provides the mean distances between the reprojected crack centerlines 
and the corresponding binary crack masks for each crack segment, in pixels and 
millimeters.

Consistency of the extracted crack centerlines.csv

Table 5.  Overview and short description of the files included in the CrackQuant dataset.

Precision (strict)
Recall (strict)
F1 (strict)
Precision (1-pixel tolerance)
Recall (1-pixel tolerance)
F1 (1-pixel tolerance)

0.91
0.64
0.75
0.96
0.79
0.87

Table 6.  Agreement Metrics of Consistency Checks of Manual Annotations.

When accounting for a spatial tolerance of one pixel, precision increased to 0.96, recall increased to 0.79, 
and the F1 score increased to 0.87. This improvement suggests that a substantial proportion of the disagreement 
observed under strict pixel-wise matching was associated with minor spatial shifts, differences in annotated 
crack width, or deviations along the crack boundaries.

Geometric accuracy of 3D reconstruction. 
The Accuracy of photogrammetric point clouds.csv provides 
an overview of the point-cloud registrations and the quality of the photogrammetrically reconstructed point 
clouds. The first column identifies the test series, while the second column lists the individual experiments. The 
third column (RMS Registration) reports the root mean square error of the Iterative Closest Point (ICP) regis­
tration. For the first experiment of each test series, the photogrammetric point cloud was registered to the corre­
sponding laser-scanner point cloud. For all subsequent experiments within the same series, the photogrammetric 
point cloud was registered to the photogrammetric point cloud of the first experiment of that series. In addition 
to the registration RMS, cloud-to-cloud (C2C) distances were evaluated. Two sets of C2C statistics are reported. 
The original values were calculated using the complete point clouds, whereas the cropped values were calculated 
only within a crack-relevant region of interest (ROI). The C2C distances themselves are stored as scalar values in 
the corresponding PointCloud.plyand PointCloud_cropped.ply files.

The “Camera Stations” column indicates the number of images used for the photogrammetric reconstruc­
tion. “RMS Reprojection Error” reports the root mean square reprojection error of the tie points in pixels, while 
the final column gives the number of points in the photogrammetrically reconstructed point cloud.

The comparison between the original and cropped C2C statistics shows that the relatively large distances 
observed for several complete point clouds are substantially reduced when the analysis is restricted to the 
crack-relevant specimen region. This indicates that the global C2C statistics are strongly influenced by regions 
outside the area used for crack analysis, particularly peripheral parts of the reconstructed scene. Furthermore, 
for experiments acquired at different loading stages, the C2C distances may contain not only reconstruction 
and registration discrepancies but also actual geometric changes caused by deformation of the specimen. 
Consequently, the global C2C values should not be interpreted solely as measures of photogrammetric recon­
struction accuracy.

The DIC-based crack-width measurements are independent of the photogrammetric point-cloud registra­
tion. In contrast, the 3D crack-centerline coordinates and the crack lengths derived from them depend on the 
metric transformation of the photogrammetric reconstruction. Since this transformation includes rotation, 

10
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

### Detected grid for Table 5

| File | Short description |
| --- | --- |
| Cameras.json | A JSON file that contains the internal and external camera parameters. |
| Laser_Reference.las | Point cloud from a laser scan. |
| PointCloud.ply | Photogrammetric point cloud with RGB values and cloud-to-cloud distances in the<br>scalar values. |
| PointCloud_cropped.ply | Photogrammetric point cloud with RGB values and cloud-to-cloud distances in the<br>scalar values. This point cloud is cropped to the cracked area of a test specimen. |
| Images | Directory containing images from an experiment for photogrammetric analysis. |
| GroundTruth.json | A JSON file containing information about crack location, crack width, and crack<br>length. |
| ClassifiedPointCloud.las | Point cloud based on the photogrammetric point cloud. Areas afefcted by cracks are<br>colored red and classified as Class 2. |
| CenterAxesDxf | A directory containing the centerlines of cracks as DXF files. |
| Evaluation_example.json | Sample JSON file containing information about cracks. This file can be used for an<br>illustrative evaluation against a GroundTruth.json file. |
| Binary masks | Directory containing binary masks of cracks. |
| GOM.gsnap | This file contains the statically acquired images of the individual experiments used for<br>the DIC evaluation. |
| CrackMagnifier.xlsx | XLSX file containing the measurement results from the measurements taken with the<br>crack magnifier. |
| DICCrackWidth.csv | Teh DICCrackWidth.csv file contains the results of crack width measurements taken<br>by the DIC system. |
| PhotogrammetricScanReport.pdf | Tehse PDF documents contain the reports of the photogrammetric analyses. |
| Accuracy of photogrammetric point clouds.csv | This file provides an overview of the point-cloud registrations and the quality of the<br>photogrammetrically reconstructed point clouds. |
| Consistency of the extracted crack centerlines.csv | This file provides the mean distances between the reprojected crack centerlines<br>and the corresponding binary crack masks for each crack segment, in pixels and<br>millimeters. |

### Detected grid for Table 6

| Precision (strict) | Recall (strict) | F1 (strict) | Precision (1-pixel tolerance) | Recall (1-pixel tolerance) | F1 (1-pixel tolerance) |
| --- | --- | --- | --- | --- | --- |
| 0.91 | 0.64 | 0.75 | 0.96 | 0.79 | 0.87 |

## PDF Page 011

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

translation, and scaling, uncertainty in the estimated scale factor can propagate into the metric crack lengths, 
while uncertainties in rotation and translation primarily affect the absolute position and alignment of the crack 
centerlines.

Cross-method and cross-surface agreement of crack-width measurements. 
Crack-width meas­
urements were performed using the Me-go Standard-5M camera in combination with GOM Correlate. The 
manufacturer specifies a typical measurement noise for the Me-go 2D system on the order of 1/100, 000 of the 
measurement field width19. However, no single absolute accuracy value was assumed for all crack-width measure­
ments, since the actual uncertainty of 2D-DIC depends strongly on the optical setup, field of view, speckle quality, 
image noise, correlation settings, and possible out-of-plane motion20,21.

Previous investigations using synchronized DIC measurements on both faces of notched concrete beams 
have shown that the surface crack paths may differ because of the heterogeneous and three-dimensional nature 
of concrete cracking, whereas the corresponding crack-opening profiles can remain similar at the same loading 
stage22. Accordingly, identical local crack widths on the front and rear faces were not assumed in the present 
study. Instead, the measurements were treated as corresponding observations of the same crack system at the 
same held deformation stage.

To enable comparison between the different measurement modalities, each deformation state was linked 
to a static image recorded with the DIC camera. Subsequently, the crack opening displacement measured by 
the COD gauge were documented. Finally, the crack widths on the rear face were determined from the images 
obtained with the digital crack magnifier.

The evaluation followed the subsequent workflow: (a) determination of crack widths for visually identifiable 
primary and secondary cracks using a reference scale and pixel-accurate measurements; (b) evaluation of crack 
width in GOM Correlate, including alignment with the COD-gage values in the predefined crack width stages 
RWn; and (c) comparison of crack magnifier and DIC crack widths using the mean difference, standard devia­
tion, and limits of agreement.

The crack magnifier measurements were then compared with the results of the image correlation anal­
ysis. Individual measurement positions were assigned to each other. For each position, the deviation of the 
DIC-based crack-width determination from the crack magnifier measurement was calculated and documented. 
This was followed by a statistical evaluation of all deviation values.

A comparison of the paired crack-width measurements showed a linear relationship between the DIC and 
crack magnifier results for all test specimens, with a mean R2 = 0.987 over all experiments. The comparisons of 
the individual crack width measurements between DIC and the crack magnifier are shown in Fig. 8. The regres­
sion equations indicate an almost proportional agreement between both methods. The slightly smaller slope 
(<1) observed for most specimens suggests that, for larger crack widths, the crack magnifier values tend to be 
slightly lower than the corresponding DIC values. Although individual outliers are present, they do not affect the 
overall picture of high consistency between the two measurement techniques.

For each paired observation, the deviation was calculated as 

w
w
w
,
DIC
RL
Δ
=
−

where positive values indicate larger crack widths determined by DIC. In total, N = 220 paired measurements 
from n = 5 specimens were evaluated. The deviation distribution was centred close to zero, with a mean value 
of μ = 0.0030 mm and a standard deviation of σ = 0.0136 mm. In the present dataset, 85% of all observations lie 
within  ± σ (±0.0136 mm) around the mean. The corresponding 95% limits of agreement, defined as μ ± 1.96σ, 
are approximately 

−.
.
.
[ 0 024, 0 030] mm

The reported deviations include both actual front-to-rear variability and differences between the measure­
ment methods. Consequently, the 95% limits of agreement of approximately −0.024 to 0.030 mm represent the 
combined deviation arising from surface-related variability, measurement-method differences, spatial matching 
uncertainty, and possible residual changes during the static holding period. This comparison therefore charac­
terizes the agreement between the two measurement modalities and specimen surfaces. It does not provide an 
independent validation of the absolute accuracy of the DIC-based crack widths.

Consistency check of extracted crack centerlines. 
The following analysis assesses the internal consist­
ency of the reduced centerline representation with respect to the binary crack masks from which the centerlines 
were derived. Since the centerlines originate from these masks, the analysis is not intended to provide an inde­
pendent validation of their absolute geometric accuracy. Instead, it quantifies how closely the simplified center­
line representation reproduces the spatial course of the underlying crack annotations.

The consistency of the extracted centerlines was assessed in two complementary ways. First, the centerlines 
were visually inspected together with the corresponding photogrammetric point clouds. For this purpose, the 
centerlines provided as DXF files were overlaid with the PointCloud.ply data, for example using CloudCompare. 
This visual inspection was used as a qualitative plausibility check of whether the extracted centerlines followed 
the visually apparent crack course in the corresponding photogrammetric point clouds.

Second, a quantitative consistency assessment was performed by projecting the 3D coordinates of the center­
lines back onto the image plane of the corresponding binary masks. The distance between the projected center­
line and the crack pixels of the underlying mask was then evaluated.

Because the centerlines are derived from the binary masks, their control points generally lie within the cor­
responding annotated crack regions. However, the centerlines represent a geometrically reduced description of 
the crack path and therefore do not preserve the full level of detail contained in the pixel-wise masks. Curved 

11
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 8  Comparison of crack-width measurements by DIC and crack magnifier for five specimens. Scatter plots 
for specimens R1–R5 are shown in panels (a)–(e). Each marker represents one paired measurement (DIC value 
on the x-axis, crack magnifier value on the y-axis). The dashed line indicates the identity relation (y = x), and the 
solid line shows the least-squares linear fit. For each specimen, the fitted equation, coefficient of determination 
(R2), and sample size (N) are reported in the panel.

sections, local irregularities, and small branches may, for example, be approximated by straight line segments 
between consecutive control points. Consequently, parts of the projected centerline may locally lie outside the 
annotated crack region even though the overall crack course is represented consistently.

For the quantitative assessment, the 3D control points of each centerline were projected onto the correspond­
ing image plane using the calibrated camera parameters. A 1-pixel-wide polyline was then generated between 
the projected control points. For every pixel (p) belonging to this polyline, the minimum Euclidean distance to 
the set of crack pixels (M) in the corresponding binary mask was calculated as shown in equation (5).

=
∥
−
∥
∈
d p M
p
q
( ,
)
min
(5)
q M
2

=
=
=
∣∣
−
∣∣=

p
M
q

where
Pixel ofthe projected centerline
Set ofcrack pixels in the corresponding binary mask
A crack pixel fromthe corresponding binary mask

p
q

Euclidean distance
2

p
A R T P
[
]
(6)
w
=
∣

=
=

where
Projected point on the image plane
Internal camera parameters
,
Rotation and translation describe the
change fromthe world coordinate systemto
the camera coordinate system

p
A
R T

=

P

3D coordinates in the world coordinate system
w

=

12
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

Fig. 9  Visualization of the consistency assessment of the extracted crack centerline.

The arithmetic mean of these minimum distances was used as a measure of the discrepancy between the 
reduced centerline representation and the underlying crack mask. This metric therefore characterizes rep­
resentation consistency rather than an independent positional accuracy of the crack centerline.

To approximate the corresponding distances in metric units, an average local scale factor was determined 
along each projected centerline. The distances between consecutive 3D control points and their corresponding 
projected image points were used to derive an average scaling factor in millimeters per pixel. This factor was 
subsequently used to express the mean centerline-to-mask distance in millimeters.

Figure 9 illustrates the assessment procedure for an exemplary crack. The binary crack mask is shown 
together with the projected centerline control points and the resulting 1-pixel-wide polyline. The corresponding 
evaluation script is provided in the accompanying GitHub repository23.

Across the evaluated crack segments, the mean centerline-to-mask distance was 0.118 mm, with a median of 
0.048 mm and a standard deviation of 0.221 mm. The maximum observed mean distance for an individual crack 
segment was 1.314 mm. These values should not be interpreted as the absolute geometric accuracy of the crack 
reference data, because the centerlines and the reference masks are not independent. Instead, they quantify the 
degree to which the reduced centerline representation remains consistent with the pixel-wise crack annotations 
from which it was generated.

In addition, the internal consistency of the exported crack lengths was assessed. The crack lengths stored in 
GroundTruth.json are calculated from the coordinates of the respective centerlines, and the same coordinates 
are used to generate the exported DXF polylines. Comparison of the resulting polyline lengths showed numeri­
cal agreement between the two representations.

Usage Notes
The dataset presented here is intended for validating methods for the evaluation of cracks on concrete surfaces 
and should be treated as a test dataset in its entirety. Owing to its limited size and the repeated acquisition of 
the same specimens at different load stages, it is not intended for training models, and no data splits are there­
fore provided. If the data are nonetheless used for training or fine-tuning, splits should be made at the level of 
test series rather than at the level of individual images to avoid leakage between acquisition states of the same 
specimen.

The crack widths in GroundTruth.json were measured by DIC on the front face of the specimens, whereas the 
images, point clouds and centerlines refer to the rear face. Crack widths estimated from the rear-face data there­
fore cannot be expected to agree with the reference values more closely than the limits of agreement between the 
front-face DIC and the rear-face crack-magnifier measurements (−0.024 to 0.030 mm, Section Cross-method 
and cross-surface agreement of crack-width measurements).

A GitHub repository is available at https://github.com/LKrefft/CrackQuant23 that contains Python scripts 
designed to make it easier to work with the dataset.

The Projection_example.py script demonstrates how to load a given point cloud and the associated Cameras.
json file. The information contained therein is then used to project the point cloud onto the image plane. In 
addition, this script visualizes the individual camera poses and highlights those 3D points that are within the 
field of view of the respective camera.

The Evaluation_example.py script can be used to compare predicted crack parameters with the reference data 
provided in GroundTruth.json. The prediction JSON file must follow the structure described for GroundTruth.
json and contain, for each evaluated crack segment, the median crack width, crack length, and 3D centerline 
coordinates. The naming of the individual crack segments is irrelevant. Each segment in the prediction file is 
independently assigned to the reference segment with the smallest symmetric mean point-to-polyline distance, 
as defined below.

The Evaluation_example.py script supports both single-experiment and batch evaluation. In 
single-experiment mode, –data_path specifies an individual experiment directory, and the script compares 
the corresponding Evaluation_example.json with GroundTruth.json. For each evaluated crack segment, the 
symmetric centerline distance, the absolute difference in median crack width, and the absolute difference in 
crack length are reported, together with a 3D visualization of the predicted and reference centerlines. In batch 
mode, –data_path specifies the root directory of the CrackQuant dataset. The script recursively evaluates all 

13
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

## PDF Page 014

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

experiments containing an Evaluation_example.json file and summarizes the segment-level metrics by their 
mean and median values for each experiment, each test series, and across all evaluated experiments.

To quantify the geometric discrepancy, point-to-polyline distances are calculated. This involves examining 
the 3D coordinates of the crack centerlines, which are in the same coordinate system. The coordinates of a 
centerline from the Evaluation_example.json file are referred to as A, as shown in (7), while the coordinates from 
GroundTruth.json are referred to as B.

A
a
a

=
…
⊂

(
,
,
)

1
3


1
3

n

B
b
b

=
…
⊂

(
,
,
)
(7)



m

As shown in Equation (8), first line segments are generated along A between successive coordinate points on 
the centerline.

P
a
a
j
n

=
∣=
…
−

{[ ,
]
1,
,
1}

A
j
j

+

1

P
b b
j
m

=
∣=
…
−

{[ ,
]
1,
,
1}
(8)

+

B
j
j

1

Equation (9) calculates, for each point in B, the minimum distance to one of these line segments.

d a
B
a
b b
i
n

( ,
)
min
dist( , [ ,
]),
1,
,

=
=
…

i
j
m
i
j
j

=
…
−
+

1,
,
1
1

d b A
b
a
a
i
m

( ,
)
min
dist( , [ ,
]),
1,
,

=
=
…

i
j
n
i
j
j

=
…
−
+

1,
,
1
1

(9)

This process is repeated for all points in B, and then, as shown in (10), the mean of the resulting minimum dis­
tances is calculated.

n

(
)
1
( ,
)

∑

→
=

D A
B
n
d a
B

i

i

=

1

m

(
)
1
( ,
)

∑

D B
A
m
d b A

→
=

j

(10)

i

=

1

Similarly, the distance from A to B is determined. In this case, line segments are drawn along B, and for each 
point on A, the shortest distance to the line segments on B is calculated. Here, too, the average of the minimum 
distances is calculated. Of the two resulting mean values for the minimum distances, the larger value is ulti­
mately used (11).

=
→
→
D A B
D A
B
D B
A
( ,
)
max( (
),
(
))
(11)

Data availability
The dataset is freely available on the Zenodo platform18 under the Creative Commons Attribution 4.0 
International (CC BY 4.0) license. The complete dataset has an approximate size of 22 GB.

Code availability
A GitHub repository contains three Python scripts designed to simplify the handling and evaluation of the dataset 
(available at https://github.com/LKrefft/CrackQuant23). The files are publicly available under the MIT License. 
The scripts were tested with Python 3.12 and the packages NumPy, Matplotlib, OpenCV-Python, and Open3D. 
Detailed installation instructions are provided in the requirements.txt file and the repository README23. For 
first-time users, we recommend first exploring the dataset structure and the GroundTruth.json and Cameras.
json files. The Projection_example.py script provides an example of projecting the 3D point cloud into the 
corresponding image plane, while Evaluation_example.py demonstrates how predicted crack parameters can be 
compared with the provided reference data. Further instructions on usage are provided in Section Usage Notes, 
the repository README, and within the individual scripts.

Received: 20 April 2026; Accepted: 26 October 2026;
Published: xx xx xxxx

References
	
	 Zhang, Y., Nie, G. & Wang, D. Structural health monitoring based on three-dimensional point cloud technology: A systematic 

review. Results Eng. 27, 106552 https://doi.org/10.1016/j.rineng.2025.106552 (2025).
	
	 Faraji Zonouz, E., Pan, X., Hsu, Y.-C. & Yang, T. 3D vision-based structural masonry damage detection. arXiv:2308.16380 https://

arxiv.org/abs/2308.16380 (2023).
	
	 Xu, H., Su, X., Xu, H. & Li, H. Autonomous Bridge Crack Detection Using Deep Convolutional Neural Networks. In: Proc. ICCIA 

https://doi.org/10.2991/iccia-19.2019.42 (2019).
	
	 Mohan, A. & Poobal, S. Crack detection using image processing: A critical review and analysis. Alexandria Eng. J. 57(2), 787–798 

https://doi.org/10.1016/j.aej.2017.01.020 (2018).
	
	 Jahanshahi, M. R. & Masri, S. F. Adaptive vision-based crack detection using 3D scene reconstruction. Autom. Constr. 22, 567–576 

https://doi.org/10.1016/j.autcon.2011.11.018 (2012).
	
	 Wang, J., Wang, Z., Wang, Y. & Li, Z. Automated multi-type damage detection in reinforced concrete structures. J. Civil Struct. 

Health Monit. 15, 3861–3884 https://doi.org/10.1007/s13349-025-01020-x (2025).

14
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```

[EXTRACTION_LIMITATION: physical PDF page 014: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
www.nature.com/scientificdata
www.nature.com/scientificdata/

	
	 Azhari, F., Sennersten, C., Milford, M. & Peynot, T. PointCrack3D. arXiv:2111.11615 https://arxiv.org/abs/2111.11615 (2021).
	
	 Lou, Y., Meng, S. & Zhou, Y. Deep learning-based 3D crack detection using point clouds. Struct. Health Monit. 24, 657–675 https://

doi.org/10.1177/14759217241236929 (2024).
	
	 Park, S., Fu, L. & Seo, H. Automatic Damage Detection in Heritage Buildings. Dev. Built Environ. 24, 100799 https://doi.

org/10.1016/j.dibe.2025.100799 (2025).
	
	 Majidi, S., Omidalizarandi, M. & Sharifi, M. A. Intelligent 3D Crack Reconstruction. ISPRS Ann. Photogramm. Remote Sens. Spatial 

Inf. Sci. X-4/W1-2022, 443–450 https://doi.org/10.5194/isprs-annals-X-4-W1-2022-443-2023 (2023).
	
	 Hu, X. et al. 3D vision technologies for crack recognition robots. Autom. Constr. 159, 105262 https://doi.org/10.1016/j.

autcon.2023.105262 (2024).
	
	 Flotzinger, J., Rösch, P. J. & Braml, T. dacl10k dataset. arXiv:2309.00460 https://arxiv.org/abs/2309.00460 (2023).
	
	 Benz, C. & Rodehorst, V. OmniCrack30k Benchmark. In: CVPR Workshops (2024).
	
	 Gehri, N., Mata-Falcón, J. & Kaufmann, W. Crack Detection Based on Physical Principles. Constr. Build. Mater. 256, 119383 https://

doi.org/10.1016/j.conbuildmat.2020.119383 (2020).
	
	 Zhang, Z. A flexible new technique for camera calibration. IEEE Trans. Pattern Anal. Mach. Intell. 22, 1330–1334 https://doi.

org/10.1109/34.888718 (2000).
	
	 Katz, S., Tal, A. & Basri, R. Direct visibility of point sets. ACM Trans. Graph. 26 https://doi.org/10.1145/1275808.1276407 (2007).
	
	 Krefft, L. & Hoegner, L. A Method for Crack Detection and Quantification in Masonry. ISPRS Ann. Photogramm. Remote Sens. 

Spatial Inf. Sci. X-4/W6-2025, 113–119 https://doi.org/10.5194/isprs-annals-X-4-W6-2025-113-2025 (2025).
	
	 Krefft, L., Fröhlich, D., Hoegner, L. & Dauberschmidt, C. CrackQuant: Multimodal dataset for the detection and quantification of 

cracks in concrete using image and spatial data. Zenodo https://doi.org/10.5281/zenodo.18770146 (2026).
	
	 Me-go GmbH. Me-go 2D-Messsystem — Technische Details https://www.me-go.de/messsysteme/me-go-2d-messsystem/

technische-details/ (2026).
	
	 Sutton, M. A. et al. Effect of out-of-plane motion on DIC measurements. Opt. Lasers Eng. 46(10), 746–757 https://doi.org/10.1016/j.

optlaseng.2008.05.005 (2008).
	
	 Haddadi, H. & Belhabib, S. Error analysis of DIC measurements. Opt. Lasers Eng. 46(2), 185–196 https://doi.org/10.1016/j.

optlaseng.2007.05.008 (2008).
	
	 Alam, S. Y., Loukili, A. & Grondin, F. Monitoring size effect on crack opening in concrete by digital image correlation. Eur. J. 

Environ. Civ. Eng. 16, 818–836 https://doi.org/10.1080/19648189.2012.672211 (2012).
	
	 Krefft, L. CrackQuant (v1.0). GitHub https://github.com/LKrefft/CrackQuant (2026).
	
	 Flotzinger, J. et al. DACL-Challenge: Semantic Segmentation during Visual Bridge Inspections. In: 2024 IEEE/CVF Winter 

Conference on Applications of Computer Vision Workshops (WACVW), pp. 716–725. IEEE (2024).
	
	 Gharehbaghi, V. & Li, J. DamCrack: A Drone and Smartphone Image Dataset for 2D/3D Damage Assessment in Concrete Dams. 

Data in Brief. Elsevier https://doi.org/10.5281/zenodo.17274707 (2025).
	
	 Harb, S., Achanccaray Diaz, P. M., Maboudi, M. & Gerke, M. Multi-Temporal Crack Segmentation Dataset. Zenodo https://doi.

org/10.5281/zenodo.15187675 (2025).
	
	 Jakubowski, J. & Tomczak, K. Dataset for Developing Deep Learning Models to Assess Crack Width and Self-Healing Progress in 

Concrete. Scientific Data 12(1), 165 https://doi.org/10.1038/s41597-025-04485-z (2025).
	
	 Tomaszkiewicz, K. & Owerko, T. A pre-failure narrow concrete cracks dataset for engineering structures damage classification and 

segmentation. Scientific Data 10(1), 925 https://doi.org/10.1038/s41597-023-02839-z (2023).
	
	 Vennikas, H. MetroDef3D Simple Concrete Crack Dataset v1.0 (Seeds 1–10,000). Zenodo https://doi.org/10.5281/zenodo.21340378 

(2026).
	
	 Xu, X. Image-PointClouds Multimodal Crack Segmentation Dataset. Mendeley Data, Version 1 https://doi.org/10.17632/

zs3t38sxds.1 (2025).
	
	 Zhou, S., Canchila, C. & Song, W. Fused Image Dataset for Convolutional Neural Network-Based Crack Detection (FIND). Zenodo 

https://doi.org/10.5281/zenodo.6383044 (2022).

Acknowledgements
This work was supported by the NEMETSCHEK Innovationsstiftung.

Funding
Open Access funding enabled and organized by Projekt DEAL.

Competing interests
The authors declare no competing interests.

Additional information
Correspondence and requests for materials should be addressed to L.K.

Reprints and permissions information is available at www.nature.com/reprints.

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and 
institutional affiliations.

Open Access This article is licensed under a Creative Commons Attribution 4.0 International 
License, which permits use, sharing, adaptation, distribution and reproduction in any medium or 
format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Cre­
ative Commons licence, and indicate if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the 
material. If material is not included in the article’s Creative Commons licence and your intended use is not per­
mitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the 
copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.


© The Author(s) 2026

15
SCIENTIFIC DATA |  (2026) 13:1725 
 | https://doi.org/10.1038/s41597-026-08662-6
```
