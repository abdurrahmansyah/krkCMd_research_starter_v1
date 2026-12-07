---
paper_id: "LIT-059"
original_filename: "2024 Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete.pdf"
original_relative_path: "papers/2024 Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete.pdf"
original_pdf_sha256: "cb17654390a16505cca1a9a6cbab6aeb3f17c7cbd60575af66c974d2b56e902b"
title: "Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete"
authors: "Jakubowski, Jacek and Tomczak, Kamil"
year: 2024
journal_or_conference: "Construction and Building Materials"
doi: "10.1016/j.conbuildmat.2024.135768"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Construction and Building Materials 422 (2024) 135768

Contents lists available at ScienceDirect 

Construction and Building Materials 

journal homepage: www.elsevier.com/locate/conbuildmat 

Deep learning metasensor for crack-width assessment and self-healing 
evaluation in concrete 

Jacek Jakubowski , Kamil Tomczak * 

Department of Civil & Geotechnical Engineering and Geomechanics, AGH University of Krakow, Al. Mickiewicza 30, Krakow 30-059, Poland   

A R T I C L E I N F O  

A B S T R A C T  

This study presents a deep convolutional neural network metasensor for measuring crack width from high- 
resolution images and brightness profiles. Procedures of training, testing, data drift evaluation and fine-tuning 
were proposed. The metasensor enables repeated, semi-automated crack measurements in the same set of 
multiple locations over subsequent multi-stage observations, a unique and important feature for accurately 
assessing the progress of self-healing. It was employed to investigate the autogenous self-healing of 75-month-old 
high-strength concrete samples extracted from a structural member. The crack-width measurements, aided by X- 
ray computed tomography and electron microscopy data, helped to identify differences between the self-healing 
of externally exposed and deep-lying materials as a result of the natural local porosity differentiation.   

Keywords: 
Crack width 
Convolutional neural network 
Image processing 
Self-healing 
X-ray computed tomography 
Porosity analysis 

1. Introduction 

1.1. Self-healing process evaluation and monitoring 

Self-healing is a complex and multifaceted phenomenon that has 
been the subject of extensive research over the past few decades. This 
growing field of research is crucial for creating durable and sustainable 
materials, leading to resilient infrastructure and low maintenance costs 
over time. Thus, an understanding of the different mechanisms of self- 
healing and the strategies used to enhance this process will ensure 
continuous improvement in the self-healing abilities of cement-based 
composites and other materials. 

Autogenous self-healing refers to the natural ability of a material 
made from typical components used in the production of a particular 
type of material to self-heal without external intervention in response to 
damage caused to the material [1]. Self-healing processes attempt to 
restore the original integrity and mechanical properties that are lost as a 
result of material degradation [2]. In the case of cementitious compos­
ites, this ability results from the further hydration of non-hydrated 
cement particles and the carbonation of dissolved calcium hydroxide 
[3]. Often interchangeably, this process is termed self-sealing, when 
referring only to the ability of a material to fill cracks or voids with 
newly formed material [4,5]. 

Mineral additives are commonly used to enhance the self-healing 
ability of cement composites. When mineral additives, such as 

* Corresponding author. 
E-mail address: ktomczak@agh.edu.pl (K. Tomczak).  

pozzolans [6,7], mineral-expansive materials [8], or geomaterials [9] 
are deliberately introduced into the composite, they stimulate autoge­
nous self-healing. This approach has been shown to improve the 
self-healing ability of cement composites by promoting the formation of 
calcium silicate hydrate [10], hydrated calcium aluminates [11], cal­
cium hydroxide, calcium carbonates [12], and other cementitious 
products such as ettringite [10], which can fill cracks and voids in the 
material. 

Autonomous self-healing involves the use of agents that are inten­
tionally introduced into a material structure to stimulate or extend the 
self-healing process [13]. This approach can include the encapsulation 
of mineral additives [14] or adhesives [15], the use of biomaterials such 
as bacteria [16–18] to promote self-healing, or the use of shape memory 
materials [19,20] and vascular systems [21] that can respond to external 
stimuli to reduce cracks and voids in the material. 

Standards for evaluating self-healing processes are yet to be estab­
lished. Therefore, various techniques are being intensively developed to 
observe and visualize the course of these processes and evaluate the 
durability improvement or recovery of mechanical properties [22]. The 
recovery of strength, toughness, stiffness, and/or fracture energy is 
usually examined using single or cyclic compression [23], tensile [24], 
and three- and four-point bending tests [25]. Tests based on ultrasonic 
measurements [26,27], water or gas permeability [28], chloride 
permeability [29], and electrical impedance [30] are commonly used to 
evaluate improvements in material durability. Despite the multitude of 

https://doi.org/10.1016/j.conbuildmat.2024.135768 
Received 20 November 2023; Received in revised form 31 January 2024; Accepted 6 March 2024   

Available online 13 March 2024
0950-0618/© 2024 Elsevier Ltd. All rights reserved.
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

advanced testing techniques and methods, the most commonly used 
method is the visual observation and measurement of changes in crack 
geometry during self-healing. These observations are typical of the 
sample surface and involve different measurements of the width or area 
of cracks using images from optical microscopes or cameras [31], 
high-resolution scanning [32], electron microscopy [33], or computed 
tomography [34]. 

1.2. Crack-width measurements for self-healing process evaluation in 
cement composites 

Crack detection and width estimation in concrete have many appli­
cations in civil engineering, particularly in pavements [35–38], bridges 
[39–44], tunnels [45–50], and other concrete constructions [47,51–57]. 
Among these applications, self-healing applications are specific 
[58–63]. Many manual, semi-automated, and automated crack-width 
measurement approaches have been developed in recent decades, 
following technological progress in measurement devices, computer 
power, stereology, digital recording, image processing, and analysis [42, 
49,51,54,55,59,64–66]. An apparent technique for crack-width esti­
mation involves the detection of crack edges using a digital image of the 
cracked surface. The initial image processing includes modifications of 
brightness, contrast, sharpness, smoothing, scaling, and perspective 
adjustments. The edges are identified using analytic algorithms based on 
the brightness threshold (imposed or adjusted) [39,64,67], first and 
second derivatives (gradients) [40,51,53], transformations (Fourier, 
Laplace, and wavelet) [53,68], and other criteria and approaches [47, 
65,66,69,70]. Each of these methods uses a pre-defined feature that 
identifies edges and quantifies crack width. These analytical and 
pre-defined features determine the accuracy and flexibility of the cor­
responding methods. 

Deep learning is a multilevel representation learning method that 
automatically extracts features from data. Within a supervised learning 
schema, a deep convolutional neural network (CNN) automatically 

Construction and Building Materials 422 (2024) 135768

extracts features from an image and enables the crack width to be 
approximated based on the training dataset without pre-assumed 
researcher-designed models. A considerable set of data (e.g., pictures) 
is necessary for the training and testing of CNN models. However, if 
provided, the built models may perform effectively, as demonstrated by 
their applications, including crack detection and measurement [35–38, 
41,42,47,48,52,53,71]. 
Many studies require a quantitative description of defects in the form 
of cracks on the surfaces of cementitious materials, particularly studies 
on the self-healing process of cement matrix composites, in which a 
reduction in the width of cracks is caused by the formation of self- 
healing process products. Visual inspection of the surface, direct or 
high-resolution pictures or scans [58], and crack-width measurements 
are the most common techniques for self-healing monitoring. Digital 
recording of surface images is the basis for further processing and 
analysis using computer methods. However, the prevailing number of 
published studies on self-healing relies on manual measurements of the 
crack width at a small number of arbitrarily selected positions. 

The quantitative monitoring of the self-healing process using any 
method based on visual crack-width measurements is challenging and 
has its specifics. The self-healing process occurs inside the material and 
is heterogeneous and time-dependent. Process monitoring requires 
repeated high-resolution measurements of the same sample. Moreover, 
sufficiently precise measurements are required to detect these 
differences. 

1.3. Presented approach and structure of the article 

To improve the accuracy, scalability, and reliability of crack-width 
assessment and its suitability for self-healing monitoring, the authors 
propose a novel method for monitoring the self-healing process using 
high-resolution images and a deep learning metasensor (DLM). Fig. 1 
shows a diagram of the metasensor development and deployment, 
including data drift evaluation and model fine-tuning. 

Fig. 1. Structure of the study. Deep learning metasensor development and deployment for self-healing research.  

2
```

## PDF Page 003

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

The metasensor employed a deep CNN for direct width assessment 
from preprocessed crack images. It was trained and tested using a 
unique, large database of 19098 concrete crack width manual reference 
measurements and deployed to investigate the autogenous self-healing 
of 75-month-old high-strength concrete. The results of analogous in­
vestigations on concrete aged 2 and 20 months provided a background 
for evaluating the overall efficiency of self-healing for different com­
posite aging conditions. The differences between the self-healing of the 
75-month-old concrete on the externally exposed faces and internal 
parts of the composite are discussed. 

In addition to the aforementioned studies, the effects of the self- 
healing process and the microstructure of the composites were 
observed using optical and electron microscopy as well as X-ray 
computed tomography. 

The research plan and materials provided information on the possi­
bility of self-healing in mature high-strength concrete, the influence of 
aging processes, and the microstructural properties of composites on the 
effectiveness of these processes. 

This study considers samples prepared in laboratory or extracted 
from structural elements and self-healing investigated in laboratory 
conditions. The presented method has potential for in-situ self-healing 
monitoring, however, not demonstrated in the article. For in-situ self- 
healing monitoring the image capturing and preprocessing procedures 
need to be significantly modified. 

The proposed CNN models extract features from the image and apply 
them, rather than rely on arbitrary, analytic criteria such as threshold or 
gradient methods. Deep image analysis is performed directly from im­
ages and brightness profiles. This is a novel and effective approach to 
monitoring self-healing processes, as demonstrated in this article. The 
article also reports on the ability of mature high-strength concretes to 
self-heal at different depths relative to the outer surface, which has not 
been previously reported in the literature. 

Section 2 of the article presents the materials and samples used in the 
experiments. Section 3 includes the description of the employed 
research methods and procedures: image preprocessing, metasensor 
development, X-ray computed tomography scans, and optical and 
electron microscopy observations. In Section 4, the results of measure­
ments and observations are presented, analyzed, and discussed. The 
conclusions are presented in Section 5. 

2. Materials and samples 

This study was conducted on high-strength concretes of different 
ages (Table 1). Measurements performed on CMd_0.28 and CMd_0.23 
concrete, which were 2 and 20 months old at the time of crack induction, 
respectively, were used for metasensor development. Several experi­
mental series and the corresponding set of samples used for the meta­
sensor training and testing represented a range of concrete properties. 
The method described in Section 3.1 for assessing crack width was used 
on CMb_0.23 concrete, which was 75-months old at the time of testing. 
The results of the CMd_0.23 concrete, owing to their similar composi­
tions, provide the background for the self-healing analyses of the 
CMb_0.23 concrete. Generally, the cement content in concrete mixes is 

Table 1 
Components of concrete mixtures and their content [kg/m3 of concrete].  

Component 
CMd_0.28 
CMd_0.23 
CMb_0.23 

CEM I 42.5 R 
626.9 
819.7 
809.6 
0–2 mm sand 
658.3 
573.8 
566.6 
Dolomite crushed-stone aggregate 

2–8 mm 
1117.6 
974.5 
- 

Basalt crushed-stone aggregate 2–8 mm 
- 
- 
963.0 
Water 
157.1 
159.9 
157.7 
Superplasticizer – CHRYSO® Fluid 

19.0 
24.6 
24.4 

Optima 185 

Water-binder ratio 
0.28 
0.23 
0.23  

Construction and Building Materials 422 (2024) 135768

more than two times higher by mass than that in normal-strength con­
crete. The significant reduction in water content by a high-range water- 
reducing admixture, in combination with considerable quantities of 
cement, provides a fraction of non-hydrated cement in the cured con­
crete, constituting only micro-filling of the cement matrix. 

CMd_0.28 and CMd_0.23 concrete samples were prepared in cylin­
drical steel molds measuring 150 mm × 30 mm. The CMb_0.23 concrete 
mixture was placed in rectangular molds to obtain beams of dimensions 
100 mm × 15 mm × 90 mm, thereby embed the concrete mixture in the 
structural element. After 2 d of curing, the cylindrical samples and 
beams were demolded and cured for 7 d at a temperature of 20±2 ◦C and 
relative humidity of 90±5% under a plastic cover. Subsequently, the 
samples were allowed to age for fixed periods under different humidity 
conditions. CMd_0.28 and CMd_0.23 concrete samples were placed in a 
water bath for 2 and 20 months at temperatures of 20±2◦C. CMb_0.23 
concrete beams were kept under air-dry conditions with unrestricted 
access to air, under temperatures of 10±5 ◦C, and relative humidity 
varying over a wide range for 75 months. After the aging period, core 
samples with diameters of 100 mm were extracted from the beams using 
a drill rig. The cylindrical samples were cut into four slices measuring 
150 mm × 7 mm. Subsequently, core samples were cut in half to obtain 
slices with dimensions of 100 mm × 5 mm. The sidewalls of all samples 
were protected with five layers of fiberglass-reinforced tape. Subse­
quently, crack sizes in the range of 0–800 μm were induced in a splitting 
test using a testing machine (Controls Automax 5, Italy) at a loading 
speed of 125 N/s. The primary stages of the sample preparation are 
illustrated in Fig. 2. 

Through this procedure, CMb_0.23 concrete samples with cracks 
were obtained, each of which had surfaces covered with cement paste 
exposed to carbonation during aging (Surface A) and surfaces far inside 
the beams (Surface B) at a depth of 50 mm from the outer surface. The 
method for extracting the samples from the beams is shown in Fig. 3. 

3. Methods 

3.1. High-resolution scanning of sample surfaces 

The surface images of all the sample slices were digitally recorded 
using a photo scanner (Epson Perfection V600, Japan) with a charge- 
coupled device (CCD) matrix possessing a 6400-dpi optical resolution 
and an optical density of 3,4 Dmax. The distance between the CCD matrix 
and scanned surface was constant, and the pixel size was approximately 
4.0 µm. Crack areas were scanned at intervals over the course of self- 
healing, stacking, and processing using a SIFT along with proprietary 
macrocodes in ImageJ software [6]. Using the procedures described in 
the literature [58], the cracks were automatically covered with a net of 
intersecting lines, along which the degree of brightness was determined 
and the respective crack widths were estimated. The database thus 
prepared was processed using the algorithms described in Section 3.2 to 
assess the crack width at all test points. 

The samples were scanned immediately after crack induction (time 
point t0 = 0) and after ti = 2, 4, 7, 14, and 28 d of the self-healing 
process. Between observations, the samples were kept in water at 20 
±2 ◦C to induce self-healing processes. Before the scans, the samples 
were removed from the water and dried at 24±2 ◦C for 2 h to reduce 
surface moisture. As a major part of the tests, a total area of 1728 cm2 of 
16 samples of CMb_0.23 concrete was digitally recorded at the cracked 
regions, correlating to 3552 locations of intersecting lines, resulting in 
21312 crack-width measurements. Moreover, we used 19098 manual 
measurements and data extracted from a total sample area of 2100 cm2 

of 16 samples of CMd_0.28 and CMd_0.23 concrete correlating to 3183 
locations of intersecting lines. Data were analyzed at crack width in­
tervals of 100 µm with a range of approximately 800 µm. 

3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Component | CMd_0.28 | CMd_0.23 | CMb_0.23 |
| --- | --- | --- | --- |
| CEM I 42.5 R | 626.9 | 819.7 | 809.6 |
| 0–2 mm sand | 658.3 | 573.8 | 566.6 |
| Dolomite crushed-stone aggregate<br>2–8 mm | 1117.6 | 974.5 | - |
| Basalt crushed-stone aggregate 2–8 mm | - | - | 963.0 |
| Water | 157.1 | 159.9 | 157.7 |
| Superplasticizer – CHRYSO® Fluid | 19.0 | 24.6 | 24.4 |
| Optima 185 |  |  |  |
| Water-binder ratio | 0.28 | 0.23 | 0.23 |

## PDF Page 004

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 2. Illustration of concrete self-healing research plan with key elements on a time scale, particularly the use of a deep learning metasensor to assess the width of 
cracks at successive observation stages. 

Fig. 3. Scheme for obtaining core samples from CMb_0.23 concrete beams and the surfaces with cracks being analyzed (1 – core drilling; 2 – cutting cores in half; 3 – 
covering the sides of the samples with fiberglass-reinforced tape; and 4 – crack induction by spilling test). 

3.2. Crack width metasensor 

3.2.1. Image acquisition and preprocessing 
The crack-width metasensor was used to evaluate the progress of 
self-healing by assessing the surface microcrack widths of small-size 
concrete samples in the subsequent stages of self-healing. For accurate 
and reliable self-healing estimates, the crack widths in subsequent stages 
of sample self-healing should be measured at the same locations. 

Image preprocessing was performed using the ImageJ2 (version 
2.9.0/1.53 t) programming environment [72]. Images of the same area 
on the sample surface were recorded in a chronologically ordered stack. 
Subsequently, the same coordinate system was applied to all the packed 
images using the SIFT method [73,74] (Table 2). This was not a trivial 
operation because the self-healing process modified the crack appear­
ance at each stage. The expected image transformation was free of local 
and global angular or linear deformations. 

Table 2 
Set of recommended input parameter values for adjusting images using the SIFT 
method in ImageJ2.  

Scale-invariant interest point 

Initial Gaussian blur 
1.6 pixels 
Steps per scale octave 
3 
Minimum image size 
64 pixels 
Maximum image size 
1024 
pixels 

detector 

Feature descriptor 
Feature descriptor size 
4 
Feature descriptor orientation 
bins 

8 

Closest/next closest ratio 
0.92 

Geometric consensus filter 
Maximal alignment error 
25 pixels 
Inlier ratio 
0.05 
Expected transformation 
Rigid 
Output interpolation 
Yes  

4
```

### Detected grid for Table 2

| Scale-invariant interest point | Initial Gaussian blur | 1.6 pixels |
| --- | --- | --- |
| detector | Steps per scale octave | 3 |
|  | Minimum image size | 64 pixels |
|  | Maximum image size | 1024 |
|  |  | pixels |
| Feature descriptor | Feature descriptor size | 4 |
|  | Feature descriptor orientation | 8 |
|  | bins |  |
|  | Closest/next closest ratio | 0.92 |
| Geometric consensus filter | Maximal alignment error | 25 pixels |
|  | Inlier ratio | 0.05 |
|  | Expected transformation | Rigid |
|  | Output interpolation | Yes |

## PDF Page 005

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

The prepared image packages were subjected to searching for cracks, 
and a regular grid of lines crossing the linear objects perpendicularly 
was automatically generated (Fig. 4) at predetermined intervals. Sub­
sequently, the brightness profiles of the cracks along all intersection 
lines at all stages of self-healing were extracted. They were fed into a 
database of brightness profiles (one-dimensional pictures) of the crack 
cross-sections. These brightness profiles were subjected to a width 
assessment using analytical and deep-learning models, as presented in 
the following section. 

3.2.2. Reference measurements and model evaluation metrics 
Crack-width measurement is challenging because of indistinct edges, 
multiple shapes of edges and bevels, differences in light intensity, di­
rection, and material brightness, distortions, and artifacts. The mea­
surement criteria for the crack edge and width are subject to certain 
conditions; therefore, they are indistinct regardless of the measuring 
technique (e.g., manual or automatic). This resulted in the natural 
variability of all types of crack-width measurements. 

Reference measurements were performed by an operator examining 
digital images at the locations of crack intersection gridlines. These are 
the reference values for the training and performance evaluation of 
other methods. Thus, the natural operator measurement variability af­
fects the evaluation of these methods. Manual crack-width measure­
ments depend on the operator and measurement procedure details. 
Therefore, differences among measurements by different operators, 
measurement procedures, and conditions can be noticeable. 

For this research, 23556 manual measurements were performed in 
total, 19098 for the metasensor development dataset and 4458 for the 
monitoring dataset, which was an extensive and time-consuming task. 

The following metrics were applied for the performance evaluation 
of the investigated measurement techniques against the reference 
manual measurements: mean absolute error (MAE, Eq. 1), root mean 
square error (RMS, Eq. 2), mean error (MER, Eq. 3), and coefficient of 
determination (DET , Eq. 4). 

Construction and Building Materials 422 (2024) 135768

∑
n

MAE = 1

i⃒⃒,
(1)  

wi −w∗

N

i=1

(

)1/2

∑
N

(

)2

1
N

,
(2)  

RMS =

wi −w∗

i

i=1

(

)

MER = 1

∑
N

= w −w∗,
(3)  

wi −w∗

N

j

i=1

∑
N

(

)2

wi −w∗

i

,
(4)  

i=1

DET = 1 −

∑
N

(w∗

i −w∗)2

i=1

where wi is the width measurement of the investigated method, wi* is the 
reference width measurement, w and w∗are the respective means, and N 
is the sample size. 

The MAE and RMS were used to estimate the accuracy of the total 
measurements against the reference value of a sample. MER estimates 
the systematic model bias against the reference measurements. These 
metrics were used to evaluate the deep learning metasensor. 

A threshold-based analytic edge detector (AED) [58] was applied in 
this study for the performance comparison with the proposed deep 
learning metasensor. 

3.2.3. Crack width assessment using deep learning metasensor 
This section presents the metasensor based on a deep convolutional 
neural network regression, which serves for assessing the crack width. 

Pictures and other natural signals reflect a hierarchy of lower- and 
higher-level features. A deep neural network extracts the features and 
projects the hierarchical structure of an input image. The feature layers 
are not pre-defined, i.e., they are automatically extracted using a uni­
versal learning procedure. 

Crack edge detection and parameter determination are typically 

Fig. 4. Course of change in cracks filling with self-healing products after different times of material curing and a grid of intersection lines on one of the cracks.  

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

performed using a classification model. The input for this model is a 
photo with a crack, and the output is a binary image of this photo with 
crack area extraction. Subsequently, the crack width is determined. 
Herein, a different approach was used, a regression-based approach, in 
which the input was a crack photo, the intermediate product of image 
processing was a grid of profile lines, and the output was a measure of 
the crack width at each profile line. Classification of picture pixels into 
crack/non-crack categories was not performed explicitly. 

The CNN was implemented on a MATLAB programming platform 
using its Deep Learning toolbox [75]. The parameters defining the 
constructed network and learning algorithm were selected based on 
examples, guidelines [75], and multiple configuration trials. A CNN 
represents multiple levels of features obtained by consecutive nonlinear 
transformations, starting with raw input through subsequent additional 
abstract levels. Back-propagation is a mode for weight adjustment and 
model training in the implemented network. Specifically, stochastic 
gradient descent with a momentum optimizer is used for this purpose. 
The minibatch size was set as 128, initial learning rate was 10−3, final 
learning rate was 10−5, and number of epochs was 50. The implemented 
CNN consisted of 15 layers ordered as follows: image input, convolution, 
batch normalization, nonlinearity, pooling, convolution, batch normal­
ization, nonlinearity, pooling, convolution, batch normalization, 
nonlinearity, regularization, fully connected layer, and regression layer. 
The layer parameters are listed in Table 3. 

In common applications, the model accuracy is easily assessed 
because once the model is deployed, both the response and observed 
values can be determined, and thus, the model accuracy can be assessed. 
However, this was not the case in the targeted crack-width assessment 
problem. Reference observations necessary for evaluation are available 
only if manual reference measurements are performed. 

Deploying a machine learning model for new experimental data re­
quires that development and deployment datasets are consistent and 
that important features reflected in the data do not diverge. Therefore 
we recommend to control the data drift in the course of crack-width 
measurements and self-healing evaluation. To detect and assess data 
drift, a small monitoring sample of reference measurements can be 
performed. If no data drift or an acceptably small data drift is observed, 
the primary model should be deployed. If data drift is detected, the 
following scenarios are possible: (i) model fine-tuning on the new 
monitoring sample, (ii) model fine-tuning on the merged old and new 
data samples, or (iii) building new models on the new data sample. 

Table 3 
Summary of implemented 15-layer convolutional neural network architecture 
for crack width metasensor.  

No. 
Layer 
Layer details  

1 
Image input 
501 × 1 × 1 images with normalization  
2 
Convolution 
64 4 × 1 × 1 convolutions with stride [1 1] and 
padding ’same’  
3 
Batch 
normalization 

Batch normalization with 64 channels  

4 
Nonlinearity 
ReLU  
5 
Pooling 
4 × 1 max pooling with stride [2 2] and padding [0 
0 0 0]  
6 
Convolution 
32 16 × 1 × 64 convolutions with stride [1 1] and 
padding ’same’  
7 
Batch 
normalization 

Batch normalization with 32 channels  

8 
Nonlinearity 
ReLU  
9 
Pooling 
4 × 1 max pooling with stride [2 2] and padding [0 
0 0 0]  
10 
Convolution 
32 32 × 1 × 32 convolutions with stride [1 1] and 
padding ’same’  
11 
Batch 
normalization 

Batch normalization with 32 channels  

12 
Nonlinearity 
ReLU  
13 
Regularization 
20% dropout  
14 
Fully connected 
1 fully connected layer  
15 
Regression output 
Mean squared error with response  

Construction and Building Materials 422 (2024) 135768

A practical limitation to fine-tuning new data is model forgetting, 
which involves the degradation of model performance and loss of 
generalization capabilities in the process of fine-tuning. This limitation 
can be addressed by using a balanced sample from development and 
deployment data for model fine-tuning, as in scenario (ii). 

If the experiments and data are coherent or if monitoring data are not 
available, a primary model for new experimental data must be used. The 
decision to select a specific scenario depends on the magnitude of the 
data drift, type of modeling technique, type of experiments, and purpose 
of the investigation. 

3.3. X-ray computed tomography scans 

Immediately after the induction of cracks in the material samples, X- 
ray computed tomography (X-ray CT) was performed to analyze the 
porosity and pore distribution in the cement matrix and assess the ho­
mogeneity of the material near the Surfaces A and B in the CMb_0.23 
concrete. X-ray CT analysis was performed using a GE Phoenix v-tome-x 
m (Germany) scanner on cylindrical sections with a diameter of 15 mm 
obtained from different parts of the beams. The scanning and analysis 
conditions were 130 kV and 100 μA of energy, 84 ms of exposure time, 
3000 projections over 360◦, and a scanning resolution of 14 μm/voxel. 
Beam-hardening correction was applied. Image reconstruction and 
porosity analyses were performed using the VGStudio Max (ver. 2022.1) 
software. 

Spatial resolution via micro-CT cannot effectively visualize all the 
features of concrete microstructures, including gel pores and most 
capillary pores. Consequently, the porosity of concrete is generally 
underestimated in micro-CT-based investigations compared with the use 
of mercury porosimetry [76,77]. This is because the used spatial reso­
lutions are typically significantly lower than those of the smallest pores 
[78]. Therefore, as a compromise, the size of the samples subjected to CT 
testing was selected to maximize the 3-D resolution of the reconstructed 
objects while capturing the effect of the presence of coarse aggregates on 
the assessed porosity of concrete. 

The "Porosity/inclusion analysis (From defect ROI)" procedure was 
used for pore detection and analysis. This analysis was preceded by the 
designation of the region of interest (ROI) based on volume samples 
reduced relative to their real size by an average of approximately 2 mm 
layer measured from the mechanically treated surfaces. Damaged or 
contaminated structure due to extraction of material from the beams 
could interfere with quantitative porosity assessment. The surface was 
determined based on the average distance (Isovalue 50%) between the 
positions of the maxima of the values for the background and the ma­
terial on the gray level histograms from the CT X-ray scans. The analysis 
filtered out detected cells whose probability was less than 1% and with a 
volume of less than 8 voxels. 

3.4. Optical and scanning electron microscope observations 

The microstructures of the composite fractures were observed using 
an ultrahigh-resolution scanning electron microscope (Nova NanoSEM 
200, FEI Europe Company) equipped with an EDAX energy dispersive 
spectroscope analyzer. The surfaces of the fractures were observed in the 
secondary electron mode (SE) at an accelerating voltage of 18 kV and a 
magnification of 170× to 2000×. Additionally, an optical microscope 
with digital image recordings and a maximum magnification of 300×
was used to observe the self-healing process of the tested concretes. 

4. Experimental results 

4.1. Deep learning metasensor development and deployment 

4.1.1. Training and evaluation 
A set of concrete samples was prepared, cured, cracked, and exposed 
to self-healing as described in Section 2. The self-healing progress was 

6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| No. | Layer | Layer details |
| --- | --- | --- |
| 1 | Image input | 501 × 1 × 1 images with normalization |
| 2 | Convolution | 64 4 × 1 × 1 convolutions with stride [1 1] and |
|  |  | padding ’same’ |
| 3 | Batch | Batch normalization with 64 channels |
|  | normalization |  |
| 4<br>5 | Nonlinearity<br>Pooling | ReLU<br>4 × 1 max pooling with stride [2 2] and padding [0<br>0 0 0] |
| 6 | Convolution | 32 16 × 1 × 64 convolutions with stride [1 1] and |
| 7 | Batch<br>normalization | padding ’same’<br>Batch normalization with 32 channels |
| 8 | Nonlinearity | ReLU |
| 9 | Pooling | 4 × 1 max pooling with stride [2 2] and padding [0 |
|  |  | 0 0 0] |
| 10 | Convolution | 32 32 × 1 × 32 convolutions with stride [1 1] and |
|  |  | padding ’same’ |
| 11 | Batch | Batch normalization with 32 channels |
|  | normalization |  |
| 12 | Nonlinearity | ReLU |
| 13 | Regularization | 20% dropout |
| 14<br>15 | Fully connected<br>Regression output | 1 fully connected layer<br>Mean squared error with response |

## PDF Page 007

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

captured using periodic high-resolution scans, followed by image pre­
processing, as described in Section 3.1. The dataset for the model 
training and evaluation included 19098 cases of brightness profile cases 
and their respective manual reference measurements. A deep convolu­
tional neural network regressor (deep learning metasensor, DLM) was 
trained for crack-width assessment directly from the brightness profiles, 
as described in Section 3.2.4. The incremental training process pro­
gression in the course of the training steps (epochs) is shown in Fig. 5. 
Training error and testing error generally decrease significantly with 
subsequent epochs. Both curves gradually converge. This indicates no 
overfitting or underfitting behavior of the model and proves general­
ization ability of the model. Table 4, lines 1–2 shows, that training and 
testing errors are similar, confirming the conclusion. Observations vs. 
model response scatterplot (Fig. 6, left) and histogram of residuals show 
good behavior of the model, and symmetrical, bell-shaped distribution 
of residuals. The comparison of the DLM and threshold-based AED [58] 
performance on the same testing dataset presented in Table 4, lines 2–3 
shows significantly better performance of the DLM model. 

The DLM training and testing sample statistics indicate an excellent 
model performance. It was evaluated with several other resampling 
scenarios, including 5-fold cross-validation and training on 25% of the 
dataset; all exhibited stable performance. The inaccuracy and bias of the 
proposed model were very small and satisfactory, the model was not 
overfitted and its generalization ability was confirmed. Before this 
study, we used analytic edge detectors for crack width assessment. The 
significant progress achieved with the proposed deep learning meta­
sensor is reflected by the significantly improved crack width accuracy 
and bias comparing to AED, as listed in Table 4. 

4.1.2. Drift evaluation and fine-tuning 
The developed metasensor was pretrained and tested on a large 
development dataset. It was then capable of measuring crack widths and 
monitoring self-sealing progress for future experimental series and new 
data. The goal was to deploy the metasensor for new 75-month-aged 
concrete samples and perform 21312 crack-width measurements. 

Even if a new experimental data series is collected according to the 
same formal specifications as the previous series used for model devel­
opment, the procedural details, material content details, and curing 
conditions may unintentionally change, altering some properties of the 
new experimental data and reducing model accuracy. To detect and 
assess data drift and evaluate the DLM model on a new deployment 
dataset, manual measurements of the crack width were performed on a 
random monitoring subset of 20% of the deployment dataset. 

Construction and Building Materials 422 (2024) 135768

Table 4 
Development of deep learning metasensor (DLM) for crack-width assessment 
and its performance comparison with analytic edge detector (AED).   

Model 
Evaluation 
sample 

Sample 
size 

RMS 
[µm] 

MAE 
[µm] 

MER 
[µm] 

DET 

1 
DLM 
Development set, 
training sample  

15278  
26.7  
14.1  
−
1.3  
0.964 

2 
DLM 
Development set, 
testing sample  

3820  
29.0  
14.4  
−
1.9  
0.960 

3 
AED 
Development set, 
testing sample  

3820  
55.7  
34.2  
−
23.9  
0.853  

Table 5, lines 1 and 2, summarizes the DLM model evaluation metrics 
for the development and deployment samples, reflecting the drift of data 
features recognized by the model. The models exhibited better general 
performance measured by MAE, RMS and DEV on the deployment set, 
suggesting a slightly improved data homogeneity of this set and lower 
dispersions. This reflected the actual similarity of specimens as well as 
short period of conducting reference measurements in this series. The 
MER was small but yielded higher values on the new data. The DLM 
model performed well on the deployment data with a small data drift; 
nevertheless, fine-tuning was performed to reduce bias. 

A reasonable approach, in this case, was to fine-tune the model using 
a balanced sample from the merged old and new data, to prevent the loss 
of the generalization capability (forgetting). This was implemented as 
follows: The monitoring data were merged with a random sample from 
the development data at a ratio of 1:1 to produce a fine-tuning dataset. 
Subsequently, the dataset was randomly split into training and testing 
samples. Fine-tuning was performed as a continuation of the training of 
the DLM model on the fine-tuning data. The evaluation of the resultant 
fine-tuned convolutional neural network (fine-tuned metasensor, DLM- 
ft), presented in Table 5, line 3, and Fig. 7, top row, indicates its 
excellent performance. 

To compare it with DLM-ft, we computed the AED performance 
metrics on the same testing sample, and presented in Table 5, line 4 and 
Fig. 7, bottom row. DLM-ft performed significantly better than AED. 
DLM-ft exhibits good symmetrical dispersion around the Observation =
Response line and unimodal residual histogram (Fig. 7, top row), and the 
AED model indicates bimodal residuals and a clear bias against the 
reference measurements (Fig. 7, bottom row). These results illustrate the 
excellent performance of the DLM-ft metasensor and drawbacks of AED. 

The fine-tuned metasensor performs very well on the deployment 

Fig. 5. Course of DLM training process monitored with RMS [µm]. Training sample size = 15278 and batch size = 128, 50 epochs.  

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

|  | Model | Evaluation | Sample | RMS | MAE | MER | DET |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | DLM | sample<br>Development set, | size<br>15278 | [µm]<br>26.7 | [µm]<br>14.1 | [µm]<br>− 1.3 | 0.964 |
|  |  | training sample |  |  |  |  |  |
| 2 | DLM | Development set,<br>testing sample | 3820 | 29.0 | 14.4 | − 1.9 | 0.960 |
| 3 | AED | Development set, | 3820 | 55.7 | 34.2 | − 23.9 | 0.853 |
|  |  | testing sample |  |  |  |  |  |

## PDF Page 008

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 6. Deep learning metasensor performance on testing sample (3820). Crack width observations vs. model response scatterplot (left) and histogram of residuals 
(right). Color indicates residuals within or outside [ −
50 µm, 50 µm] interval. 

Table 5 
Lines 1–2: data drift evaluation. Lines 3–4: fine-tuned metasensor (DLM-ft) 
compared with AED performance.   

Model 
Evaluation 
sample 

Sample 
size 

RMS 
[µm] 

MAE 
[µm] 

MER 
[µm] 

DET 

1 
DLM 
Development set, 
testing sample  

3820  
29.0  
14.4  
−
1.9  
0.960 

2 
DLM 
Deployment set, 
monitoring 
sample  

4458  
23.2  
11.2  
6.5  
0.969 

3 
DLM- 
ft 

Fine-tuning, 
testing sample  

2675  
25.3  
11.7  
−
1.1  
0.967 

4 
AED 
Fine-tuning, 
testing sample  

2675  
49.8  
28.9  
−
19.4  
0.883  

subsample and significantly outperforms the analytic AED algorithm. 
Therefore, it can be legitimately deployed on the entire new experi­
mental dataset. 

4.2. Evaluating the self-healing efficiency of material at different ages 

The crack-width assessment method described in Section 3.2 pro­
vided data to assess changes in the visual filling of cracks during the self- 
healing process with the newly formed material and compare these 
changes between different materials. A measure of average crack widths 
at a given observation time (wti, Eq. 5) for the entire test sample or 
within subsets of crack widths was used to assess changes within cracks. 
Additionally, a measure of the visual relative crack width change was 
used (VCRti, Eq. 6) with respect to the average initial crack width at the 
time of crack induction. 

∑M

wti = 1

m=1wti
m,
(5)  

M

VCRti = wt0 −wti

× 100%,
(6)  

wt0

where wti m is the crack-width measurement m at a time point ti, M is the 
total number of crack-width measurements of a given concrete, m = 1, 
…, M;
wti is the average width of cracks in the samples of a given 
concrete at a time point ti, and
wt0 is the average width of cracks in the 
samples of a given concrete for the state immediately after cracks were 

induced. 

The first comparison concerned the self-healing of CMd_0.23 and 
CMb_0.23 concretes, in which cracks are formed at different ages. 
Although the maximum crack width did not exceed 800 μm, the distri­
bution of crack widths in the set in the case of 2-month-old CMd_0.23 is 
noticeably different from the other cases (Fig. 8). However, in each case, 
after 28 d of care after inducing cracks, the percentage of cracks with 
widths not exceeding 100 μm significantly increased; whereas, the 
percentage of cracks with higher widths decreased. 

Fig. 9 shows the course of relative changes in crack width over time 
in concretes of different ages, analyzed in the entire test sample and the 
0–300 μm width subset. For each concrete, the primary changes 
occurred up to the 7th day after crack induction, although with different 
dynamics of self-healing processes. The highest dynamics of change after 
the first 2 d of observation was demonstrated by the 2-month-old 
CMd_0.23. The final changes in crack width in the 0–300 μm width 
subset were similar for 2- and 20-month-old CMd_0.23 (VCR28 was 
37.2% and 40.0%, respectively). The 75-month-old CMb_0.23 (VCR28 of 
50.5%) exhibited a significant reduction in crack width. These differ­
ences intensified when the changes in the entire set of crack widths were 
analyzed. Some of the changes occurring within the cracks were 
impermanent, and cases of leaching or loosening of material in the crack 
area were also observed, leading to a decrease in relative changes in 
crack widths, especially at the end of the assumed observation time. 

The course of crack sealing with the products of the self-healing 
process was incomplete in certain areas. The data presented in Fig. 10 
show that the ability to fill the cracks and the relative changes in crack 
width significantly depend on their initial widths. In addition, notice­
able differences were observed between the materials analyzed. 

For 2- and 20-month-old CMd_0.23, the maximum crack dilation in 
which complete sealing was observed reached a maximum of 400 μm; 
whereas, for 75-month-old CMb_0.23, it exceeded 500 μm. In 2-month- 
old CMd_0.23, in the area of cracks with widths exceeding 500 μm, an 
increase in width was observed as a result of the washing out of loose 
material particles that remained within the cracks after induction. 

The aforementioned differences in the course of the process and the 
final efficiency of autogenous self-healing of the analyzed concretes was 
attributed to two factors:  

(1) The different courses of the crack induction process in 2-month- 

old CMd_0.23 were compared with those in 20-month-old 
CMd_0.23 and 75-month-old CMb_0.23, leading to the 

8
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

|  | Model | Evaluation<br>sample | Sample<br>size | RMS<br>[µm] | MAE<br>[µm] | MER<br>[µm] | DET |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1<br>2 | DLM<br>DLM | Development set,<br>testing sample<br>Deployment set, | 3820<br>4458 | 29.0<br>23.2 | 14.4<br>11.2 | − 1.9<br>6.5 | 0.960<br>0.969 |
|  |  | monitoring |  |  |  |  |  |
|  |  | sample |  |  |  |  |  |
| 3 | DLM- | Fine-tuning, | 2675 | 25.3 | 11.7 | − 1.1 | 0.967 |
|  | ft | testing sample |  |  |  |  |  |
| 4 | AED | Fine-tuning,<br>testing sample | 2675 | 49.8 | 28.9 | − 19.4 | 0.883 |

## PDF Page 009

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 7. Performance of fine-tuned metasensor (top) and analytic edge detector (bottom) evaluated on deployment set, testing sample (2675). Crack width obser­
vations vs. model response scatterplots (left) and histograms of residuals (right). Colors indicate two residual classes. 

Fig. 8. Crack width histogram directly after cracking (t = 0) and after curing (t = 28 d) for measurements on the concrete samples of different ages.  

9
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 9. Relative crack width change (VCR) after 28 d of curing observed in the concrete samples of different ages. The graphs show changes relative to the state 
immediately after crack induction (t = 0) analyzed in different intervals of their width. The standard errors range between 0.44 pp and 2.39 pp. 

Fig. 10. Percentage of cases of full crack closure (bar chart) and relative change in crack width (dot plot) after 28 d of curing for concrete samples of different ages in 
the intervals of crack width. The standard errors range between 1.72 pp and 10.75 pp. 

formation of cracks with different width distributions. Although 
the maximum widths in the material samples were similar, cracks 
with large total volumes were formed in the 2-month-old 
CMd_0.23 samples. Thus, a significant accumulation of newly 
formed materials on cracked surfaces was required to achieve a 
similar self-healing efficiency.  
(2) Different material aging conditions are another factor. Samples of 

75-month-old CMb_0.23 after the first week of fabrication were 
stored in contact with only the moisture in the air, whereas 
samples of 2- and 20-month-old CMd_0.23 were in direct contact 
with water during the aging period. The first case was close to the 
real operating conditions of aboveground structures, leading to a 
low degree of cement hydration compared with concrete 
continuously exposed to direct water. These conditions may have 
caused a considerable volume of unreacted cement grains to 

remain in the cement matrix, which served as a reservoir of 
substrates for the autogenous self-healing process. 

4.3. Evaluation of the course of self-healing in different parts of the 
material 

Another comparison was performed based on assessments of crack 
widths for 75-month-old CMb_0.23 on the outer surfaces of the beams 
from which the material was obtained for testing (Surface A) and parts of 
the material lying at a depth of 50 mm from the outer surface of the 
beams (Surface B). The crack width histograms for the state immediately 
after crack induction (t = 0) and after 28 d of curing in water (t = 28 d) 
are presented in Fig. 11. 

The method of obtaining the test material and crack induction pro­
vided subsets of data with extremely good comparability in terms of the 
number of cases and distribution of cracks of a given initial width. 

10
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 11. Crack width histogram directly after cracking (t = 0) and after curing (t = 28 d) for measurements on the external (Surface A) and internal (Surface B) parts 
of concrete beams. 

Similar to the comparisons made in Section 4.2, after 28 d of care 
following crack induction, the proportion of cracks with a width of 100 
μm or less for both types of surfaces increased significantly; whereas, the 
proportion of cracks with higher widths decreased. 

Generally, the course of changes in crack width over time exhibits an 
increasing trend, although significant differences are noticeable be­
tween the dynamics of changes in the vicinity of the cracks at Surfaces A 
and B (Fig. 12). Up to the 4th day of treatment, the relative changes in 
crack width did not differ significantly between Surfaces A and B. Sub­
sequently, the dynamics of changes in the crack area at Surface B were 
maintained until the 7th day after crack induction when the maximum 
changes were reached (VCR7 was 61.9% on average for cracks with 
widths of approximately 300 μm and 50.0% for all cracks). However, 
some of these changes were impermanent, and the relative reduction in 
width after 28 d of care (VCR28) averaged 55.6% for cracks with widths 
of 300 μm and 48.4% for other crack sizes. In the case of cracks at 
Surface A after 4 d, the dynamics of changes decreased significantly and 
the relative changes in crack width peaked after 14 d of care (VCR14 was 
48.6% on average for cracks with a width of approximately 300 μm and 
42.5% for other crack sizes). The relative reduction in crack width after 
28 d of care (VCR28) at Surface A averaged 45.8% for cracks with widths 
of 300 μm and 40.2% for other crack sizes. 

Additional differences in the course of the self-healing of cracks 
around Surfaces A and B were also noticeable in the percentage of cases 
of full sealing of cracks and the relative changes analyzed in the ranges 

of crack widths (Fig. 13). 

Analysis of the data in both criteria led to the conclusion of a 
significantly low potential for the self-healing process in the case of 
material defects formed in the area close to the outer surface of the 
material to the deep parts of the material. Considering that the condi­
tions of fabrication and aging of the material, induction and geometric 
characteristics of the cracks, and care of the material after the formation 
of defects were similar, the differences in the course and efficiency of 
self-healing between the analyzed cases should be related to the differ­
ences in the microstructures of the materials at different depths from the 
outer surface. 

4.4. Microstructural analysis of materials using X-ray CT 

X-ray CT scans were performed on material sections obtained from 
different depths relative to the analyzed Surfaces A and B to investigate 
the reasons for the differences in the course and efficiency of the self- 
healing process described in Section 3.3. 

A natural and characteristic feature of the external surfaces of con­
crete structural elements is the presence of homogeneity disorders in the 
material. These disorders are related to the segregation of the concrete 
mixture in contact with the mold in which the concrete element is made, 
depending on the rheology of the fresh mixture used to make them, 
surface properties of the molds used, and method of embedding in the 
structural element. The most common expressions of these disturbances 

Fig. 12. Relative crack width change (VCR) after 28 d of curing observed in the vicinity of Surfaces A and B. The graphs show changes relative to the state 
immediately after crack induction (t = 0) analyzed in different intervals of their widths. The standard errors range between 0.66 pp and 2.41 pp. 

11
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 13. Percentage of cases of full crack closure (bar chart) and relative change in crack width (dot plot) after 28 d of curing for Surfaces A and B in the intervals of 
crack width. The standard errors range between 2.51 pp and 13.35 pp. 

are the formation of layers on the surface of the material consisting of 
the finest fractions of raw materials, water leakage from the mixture 
changing the hydration conditions of the binders in the layers near the 
outer surface of the concrete, disturbances in the distribution and 
characteristics of the pores, and irregular distribution of aggregates in 
the mixture. 

Generally, the analysis of the porosity of the material in the vicinity 
of Surfaces A and B showed differences in pore size distribution. The 
curves in Fig. 14 show that the material near both types of surfaces had 
similar maximum pore sizes (a range of 1.09–1.21 mm). However, 
numerous pores with the largest diameters were observed near Surface 
A. 

In addition, the absolute porosity of the material in areas with a 
depth of approximately 10 mm from Surfaces A and B differed signifi­
cantly. Notably, at Surface A, it averaged 5.8±0.8 (standard error), 
whereas at Surface B, it was 3.9±0.4. The variations in porosity of the 
material at different depths from Surface A are shown in Fig. 15. The 
graphs also show X-ray CT scans in cross-sections of the samples cor­
responding to characteristic points on porosity diagrams of the analyzed 
samples. 

X-ray CT scans showed the distribution of pores with different 
equivalent diameters (occurring only in the cement matrix area) and the 

distribution of grains of the fine aggregate, cement matrix, and coarse 
aggregate (according to the increase in the degree of brightness). The 
material samples obtained close to the outer surface of the beams 
exhibited three zones of variable thickness that differed in the propor­
tion of each concrete component:  

(1) An approximately 3-mm-thick layer of cement mortar with fine 

aggregates and total porosity of approximately 10% was covered 
with a cement paste with a thickness that cannot easily be 
determined at this level.  
(2) A layer of coarse aggregate accumulation with a thickness in the 

range of 3–8 mm and porosity as low as 2% was observed. 
(3) The remaining part of the material had randomly varying po­

rosities depending on the proportions of cement mortar and 
coarse aggregate. 

Samples of material extracted in the vicinity of Surface B are char­
acterized by porosity variation similar to that of layer type "3” and the 
porosity quantified at this level is attributed only to the porosity of the 
cement matrix. The porosity of the type "2" layer when the concrete 
mixture is de-aerated in the molds using high-frequency vibration may 
be critical to the effectiveness of the self-healing of the material at the 

Fig. 14. Pore size distributions in the vicinity of Surfaces A and B.  

12
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 15. Porosity variation in material at different depths relative to Surface A and the range of porosity values in the test sample; X-ray CT scans of material cross- 
sections of one of the samples at selected depths showing the distribution of pores, cement matrix, and aggregate. 

outer surface. Coarse aggregates with negligibly low porosity at this 
level are a barrier limiting the transport of substances in the material, 
thereby locally limiting the availability of substrates for the self-healing 
process. Owing to their high porosities, thin layers of type "1” will be 
characterized by a relatively high degree of cement hydration because of 
their loose structures and increased water-binder ratio compared with 
parts of the material lying deep in the structural element. In addition, 
under favorable aging conditions, these layers may be characterized by a 
degraded structure containing aggressive agents. 

Although Bossa et al. [77] focused on the properties of a cementi­
tious matrix subjected to aging processes, their micro-CT analysis 
enabled the observation of porosity heterogeneity at different depths 
from the outer surface of the material. Moreover, despite the high 

resolution of the scans (voxel size of 1.81 μm), the level of observed 
porosity near the outer surface of the cement matrix was at a similar 
level (average of 6.1%±0.3 and maximum of approximately 10%). Their 
result indicated that the increased porosity of the outer surface 
compared with that of the unaltered core is the result of cement paste 
leakage [77]. 

The influence of material porosity on the course and efficiency of 
self-healing is complex and needs to be evaluated for each case 
considering the type of porosity. Herein, the total porosity was consid­
ered; however, in terms of substrate transport, particularly in the crack 
area, only the open porosity was important. In future studies, this phe­
nomenon will be investigated. 

Fig. 16. Morphology of self-healing products at different stages of the process observed in the area of cracks at Surfaces A (a, b, and c) and B (d, e, and f).  

13
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

4.5. Optical and SEM–EDS observations of self-healing products 

Optical observations of the CMb_0.23 concrete samples showed the 
formation of products with different morphologies deposited near the 
mouth of the crack, limiting their width (Fig. 16). However, no signifi­
cant differences were observed between Surfaces A and B. In both cases, 
the reduction in crack width exhibited an irregular course along the 
length of the cracks. The crack filling of the newly formed material 
leading to the change in crack width was primarily increasing over time 
but in a non-proportional manner, depending on the time of curing and 
local crack width. 

To verify the products of the self-healing process after 28 d of care, 
SEM observations with EDS analysis of cracked surfaces close to the 
outer surfaces were analyzed (Fig. 17 and Fig. 18). 

SEM observations of the fractures of the samples in the vicinity of 
Surfaces A and B showed that in both cases, the primary product of self- 
healing was calcium carbonate aggregating approximately several mil­
limeters deep into the fracture surface. At considerable depths, a thin 
layer of calcium hydroxide crystals and insignificant amounts of a C-S-H 
phase were observed. Although a layer of cement paste was formed on 
Surface A, no noticeable distinguishing features were observed 
compared with Surface B related to the formation of the self-healing 
products in the area of the crack mouth. Similar observations were re­
ported by Edvardsen [12] and confirmed by Yang et al. [79]. According 

Construction and Building Materials 422 (2024) 135768

to Edvardsen [12], when CO2 from air dissolves in water, CO3

2- ions 
diffuse into cracks. In contrast, calcium carbonate precipitates in the 
cracks when the solution becomes supersaturated. Sisomphon et al. [80] 
indicated that the concentration of CO3

2- near the surface of the material 
was higher than that inside the cracks. Therefore, calcium carbonate 
tended to precipitate in cracks near the outer surface. Parks et al. [81] 
reached a similar conclusion by demonstrating that calcite was not 
detected in deep concrete cracks. 

5. Conclusions 

The study presented the development and deployment of a novel 
deep-learning metasensor for monitoring the self-healing process in 
concrete. A deep CNN was designed to measure crack widths captured in 
images. This method assessed the width of a crack directly from an 
image brightness profile, without explicitly indicating any width- 
explaining features or performing typical analytical crack-edge detec­
tion. The developed fine-tuned and tested metasensor was used to 
investigate the autogenous self-healing effectiveness of high-strength 
concrete obtained from structural elements after 75 months of aging. 
Optical and electron microscopy and X-ray computed tomography were 
used as auxiliaries in this study. The main conclusions are as follows: 

Fig. 17. Typical image of cracks near the outer surface of the beams (Surface A) and EDS spectra in the two micro areas from obtained images (micro-areas 1 and 2 – 
self-healing products in the various forms of calcium carbonate). 

14
```

## PDF Page 015

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Construction and Building Materials 422 (2024) 135768

Fig. 18. Typical image of cracks near the internal surface of the beams (Surface B) and EDS spectra in the three micro areas from obtained images (micro-areas 1 and 
3 – self-healing products in the various forms of calcium carbonate; 2 – brucite). 

(1) The large development dataset of 19098 manual measurements 

of crack widths in concrete provided large training and testing set 
and allowed for thorough evaluation and diagnostics of the model 
performance.  
(2) Data drift assessment and fine-tunning incorporate the ability of 

the method to perform well on new types of concrete material and 
conditions increasing the robustness and applicability of the 
metasensor. 
(3) The developed deep-learning metasensor outperformed conven­

tional crack width assessment methods in terms of its suitability 
for monitoring the self-healing process, as well as its scalability 
and accuracy. The error and bias of crack-width measurement by 
the metasensor were approximately 50% and 10% of the error 
and bias of the compared analytical method, respectively.  
(4) The research results indicated that the high effectiveness of the 

self-healing process could also be a feature of mature high- 
strength concrete. The tested 75-month-old concretes showed 
an average 50.5% reduction in cracks up to 300 μm in width after 
28 days of care in water. The occurrence of the potential for self- 
healing in high-strength concretes was the result of the air-dry 
conditions of their exploitation preventing full hydration of 
cement, even over an extended period.  
(5) The study revealed differences in the self-healing progress near 

the exposed and deep-lying surfaces. The process of self-healing 

occurred at different intensities depending on the local condi­
tions in the vicinity of the cracks, such as the presence of aggre­
gate layers blocking the flow of substances through the material 
or layers characterized by increased porosity near the exposed 
concrete surfaces, which will be easily subject to hydration pro­
cesses or degradation over time under the influence of aggressive 
environments. 

CRediT authorship contribution statement 

Jacek Jakubowski: Writing – review & editing, Writing – original 
draft, Software, Methodology, Investigation, Formal analysis, Concep­
tualization. Kamil Tomczak: Writing – review & editing, Writing – 
original draft, Software, Methodology, Investigation, Formal analysis, 
Conceptualization. 

Declaration of Competing Interest 

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper. 

15
```

## PDF Page 016

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

Data availability 

Data will be made available on request. 

References 

[1] S. van der Zwaag, An Introduction to Material Design Principles: Damage 

Prevention versus Damage Management, in: Self Heal. Mater. An Altern. Approach 
to 20 Centuries Mater. Sci., 2007: pp. 1–18. https://doi.org/10.1515/ci.2008.30 
.6.20. 
[2] Y.C. Yuan, T. Yin, M.Z. Rong, M.Q. Zhang, Self healing in polymers and polymer 

composites. Concepts, realization and outlook: a review, Express Polym. Lett. 2 
(2008) 238–250, https://doi.org/10.3144/expresspolymlett.2008.29. 
[3] K. De Rooij, N. van Tittelboom, E. Belie, Schlangen, self-healing phenomena in 

cement-based, Materials (2013), https://doi.org/10.1007/978-94-007-6624-2. 
[4] H.X.D. Lee, H.S. Wong, N.R. Buenfeld, Potential of superabsorbent polymer for self- 

sealing cracks in concrete, Adv. Appl. Ceram. 109 (2010) 296–302, https://doi. 
org/10.1179/174367609×459559. 
[5] X. Huang, J. Ge, S. Kaewunruen, Q. Su, The self-sealing capacity of 

environmentally friendly, highly damped, fibre-reinforced concrete, Materials 13 
(2020) 298, https://doi.org/10.3390/ma13020298. 
[6] A. Alyousif, M. Lachemi, G. Yildirim, M. S¸ ahmaran, Effect of self-healing on the 

different transport properties of cementitious composites, J. Adv. Concr. Technol. 
13 (2015) 112–123, https://doi.org/10.3151/jact.13.112. 
[7] G. Yildirim, M. Sahmaran, H.U. Ahmed, Influence of hydrated lime addition on the 

self-healing capability of high-volume fly ash incorporated cementitious 
composites, J. Mater. Civ. Eng. 27 (2015) 04014187, https://doi.org/10.1061/ 
(ASCE)MT.1943-5533.0001145. 
[8] T. Kishi, T. Ahn, A. Hosoda, S. Suzuki, H. Takaoka, Self-healing behaviour by 

cementitious recrystallization of cracked concrete, First Int. Conf. Self Heal. Mater. 
(2007) 1–10. 
[9] S. Nagataki, H. Gomi, Expansive admixtures (mainly ettringite), Cem. Concr. 

Compos. 20 (1998) 163–170. 
[10] S. Jacobsen, E.J. Sellevold, Self healing of high strength concrete after 

deterioration by freeze/thaw, Cem. Concr. Res. 26 (1996) 55–62, https://doi.org/ 
10.1016/0008-8846(95)00179-4. 
[11] K. Tomczak, J. Jakubowski, Ł. Kotwica, Enhanced autogenous self-healing of 

cement-based composites with mechanically activated fluidized-bed combustion 
fly ash, Constr. Build. Mater. 300C (2021), https://doi.org/10.1016/j. 
conbuildmat.2021.124028. 
[12] C. Edvardsen, Water permeability and autogenous healing of cracks in concrete, 

Acids Mater. J. 96 (1999) 448–454. 
[13] W. De Muynck, N. De Belie, W. Verstraete, Microbial carbonate precipitation in 

construction materials: a review, Ecol. Eng. 36 (2010) 118–136, https://doi.org/ 
10.1016/j.ecoleng.2009.02.006. 
[14] B. Hilloulin, D. Hilloulin, F. Grondin, A. Loukili, N. De Belie, Mechanical regains 

due to self-healing in cementitious materials: Experimental measurements and 
micro-mechanical model, Cem. Concr. Res. 80 (2016) 21–32, https://doi.org/ 
10.1016/j.cemconres.2015.11.005. 
[15] M. Maes, K. Van Tittelboom, N. De Belie, The efficiency of self-healing 

cementitious materials by means of encapsulated polyurethane in chloride 
containing environments, Constr. Build. Mater. 71 (2014) 528–537, https://doi. 
org/10.1016/j.conbuildmat.2014.08.053. 
[16] K. Van Tittelboom, N. De Belie, W. De Muynck, W. Verstraete, Use of bacteria to 

repair cracks in concrete, Cem. Concr. Res. 40 (2010) 157–166, https://doi.org/ 
10.1016/j.cemconres.2009.08.025. 
[17] J. Wang, K. Van Tittelboom, N. De Belie, W. Verstraete, Use of silica gel or 

polyurethane immobilized bacteria for self-healing concrete, Constr. Build. Mater. 
26 (2012) 532–540, https://doi.org/10.1016/j.conbuildmat.2011.06.054. 
[18] J.Y. Wang, H. Soens, W. Verstraete, N. De Belie, Self-healing concrete by use of 

microencapsulated bacterial spores, Cem. Concr. Res. 56 (2014) 139–152, https:// 
doi.org/10.1016/j.cemconres.2013.11.009. 
[19] X.F. Wang, Z.H. Yang, C. Fang, N.X. Han, G.M. Zhu, J.N. Tang, F. Xing, Evaluation 

of the mechanical performance recovery of self-healing cementitious materials – its 
methods and future development: a review, Constr. Build. Mater. 212 (2019) 
400–421, https://doi.org/10.1016/j.conbuildmat.2019.03.117. 
[20] M.M. Sherif, E.M. Khakimova, O.E. Ozbulut, D.K. Harris, H.C. Ozyildirim, Behavior 

of mortar beams with randomly distributed superelastic shape memory alloy fibers, 
J. Intell. Mater. Syst. Struct. 29 (2018) 684–695, https://doi.org/10.1177/ 
1045389×17721029. 
[21] H. Huang, G. Ye, Z. Shui, Feasibility of self-healing in cementitious materials - By 

using capsules or a vascular system? Constr. Build. Mater. 63 (2014) 108–118, 
https://doi.org/10.1016/j.conbuildmat.2014.04.028. 
[22] W. Zhang, Q. Zheng, A. Ashour, B. Han, Self-healing cement concrete composites 

for resilient infrastructures: A review, Compos. Part B Eng. 189 (2020) 107892, 
https://doi.org/10.1016/J.COMPOSITESB.2020.107892. 
[23] M. S¸ ahmaran, S.B. Keskin, G. Ozerkan, I.O. Yaman, Self-healing of mechanically- 

loaded self consolidating concretes with high volumes of fly ash, Cem. Concr. 
Compos. 30 (2008) 872–879, https://doi.org/10.1016/j. 
cemconcomp.2008.07.001. 
[24] Y. Yang, E.H. Yang, V.C. Li, Autogenous healing of engineered cementitious 

composites at early age, Cem. Concr. Res. 41 (2011) 176–183, https://doi.org/ 
10.1016/j.cemconres.2010.11.002. 

Construction and Building Materials 422 (2024) 135768

[25] S. Qian, J. Zhou, M.R. de Rooij, E. Schlangen, G. Ye, K. van Breugel, Self-healing 

behavior of strain hardening cementitious composites incorporating local waste 
materials, Cem. Concr. Compos. 31 (2009) 613–621, https://doi.org/10.1016/j. 
cemconcomp.2009.03.003. 
[26] Y. Zhu, Y. Yang, Y. Yao, Autogenous self-healing of engineered cementitious 

composites under freeze-thaw cycles, Constr. Build. Mater. 34 (2012) 522–530, 
https://doi.org/10.1016/j.conbuildmat.2012.03.001. 
[27] K. Tomczak, J. Jakubowski, Ł. Kotwica, Self-sealing process evaluation method 

using ultrasound technique in cement composites with mineral additives, Materials 
13 (2020) 3336, https://doi.org/10.3390/ma13153336. 
[28] A. Kanellopoulos, T.S. Qureshi, A. Al-Tabbaa, Glass encapsulated minerals for self- 

healing in cement based composites, Constr. Build. Mater. 98 (2015) 780–791, 
https://doi.org/10.1016/j.conbuildmat.2015.08.127. 
[29] N. Chahal, R. Siddique, A. Rajor, Influence of bacteria on the compressive strength, 

water absorption and rapid chloride permeability of fly ash concrete, Constr. Build. 
Mater. 28 (2012) 351–356, https://doi.org/10.1016/j.conbuildmat.2011.07.042. 
[30] G. Yıldırım, A.H. Khiavi, S. Yes¸ilmen, M. S¸ahmaran, Self-healing performance of 

aged cementitious composites, Cem. Concr. Compos. 87 (2018) 172–186, https:// 
doi.org/10.1016/j.cemconcomp.2018.01.004. 
[31] K. Van Tittelboom, E. Gruyaert, H. Rahier, N. De Belie, Influence of mix 

composition on the extent of autogenous crack healing by continued hydration or 
calcium carbonate formation, Constr. Build. Mater. 37 (2012) 349–359, https:// 
doi.org/10.1016/j.conbuildmat.2012.07.026. 
[32] K. Tomczak, J. Jakubowski, The effects of age, cement content, and healing time on 

the self-healing ability of high-strength concrete, Constr. Build. Mater. 187 (2018) 
149–159, https://doi.org/10.1016/j.conbuildmat.2018.07.176. 
[33] V. Achal, A. Mukerjee, M. Sudhakara Reddy, Biogenic treatment improves the 

durability and remediates the cracks of concrete structures, Constr. Build. Mater. 
48 (2013) 1–5, https://doi.org/10.1016/j.conbuildmat.2013.06.061. 
[34] S. Sangadji, E. Schlangen, Self healing of concrete structures - Novel approach 

using porous network concrete, J. Adv. Concr. Technol. 10 (2012) 185–194, 
https://doi.org/10.3151/jact.10.185. 
[35] Z. Fan, C. Li, Y. Chen, P.Di Mascio, X. Chen, G. Zhu, G. Loprencipe, Ensemble of 

deep convolutional neural networks for automatic pavement crack detection and 
measurement, Coatings 10 (2020), https://doi.org/10.3390/coatings10020152. 
[36] J. Huyan, W. Li, S. Tighe, Z. Xu, J. Zhai, CrackU-net: a novel deep convolutional 

neural network for pixelwise pavement crack detection, Struct. Control Heal. 
Monit. 27 (2020), https://doi.org/10.1002/stc.2551. 
[37] H. Nhat-Duc, Q.-L. Nguyen, V.-D. Tran, Automatic recognition of asphalt pavement 

cracks using metaheuristic optimized edge detection algorithms and convolution 
neural network, Autom. Constr. 94 (2018) 203–213, https://doi.org/10.1016/j. 
autcon.2018.07.008. 
[38] A. Zhang, K.C.P. Wang, Y. Fei, Y. Liu, S. Tao, C. Chen, J.Q. Li, B. Li, Deep 

learning–based fully automated pavement crack detection on 3D asphalt surfaces 
with an improved CrackNet, J. Comput. Civ. Eng. 32 (2018) 04018041, https:// 
doi.org/10.1061/(ASCE)CP.1943-5487.0000775. 
[39] T. Barkavi, C. Natarajan, Processing digital image for measurement of crack 

dimensions in concrete, Civ. Eng. Infrastruct. J. 52 (2019) 11–22, https://doi.org/ 
10.22059/ceij.2019.246397.1444. 
[40] A. Dixit, H. Wagatsuma, Comparison of Effectiveness of Dual Tree Complex 

Wavelet Transform and Anisotropic Diffusion in MCA for Concrete Crack 
Detection, in: Proc. - 2018 IEEE Int. Conf. Syst. Man, Cybern. SMC 2018, Institute 
of Electrical and Electronics Engineers Inc., 2019: pp. 2681–2686. https://doi. 
org/10.1109/SMC.2018.00458. 
[41] B. Kim, S. Cho, Automated vision-based detection of cracks on concrete surfaces 

using a deep learning technique, Sensors 18 (2018), https://doi.org/10.3390/ 
s18103452. 
[42] F.T. Ni, J. Zhang, Z.Q. Chen, Zernike-moment measurement of thin-crack width in 

images enabled by dual-scale deep learning, Comput. Civ. Infrastruct. Eng. 34 
(2019) 367–384, https://doi.org/10.1111/mice.12421. 
[43] J. Deng, Y. Lu, V.C.S. Lee, A hybrid lightweight encoder-decoder network for 

automatic bridge crack assessment with real-world interference, Meas. J. Int. Meas. 
Confed. 216 (2023) 112892, https://doi.org/10.1016/j. 
measurement.2023.112892. 
[44] K. Jang, N. Kim, Y.-K. An, Deep learning–based autonomous concrete crack 

evaluation through hybrid image scanning, Struct. Heal. Monit. 18 (2019) 
1722–1737, https://doi.org/10.1177/1475921718821719. 
[45] L.M. Dang, H. Wang, Y. Li, Y. Park, C. Oh, T.N. Nguyen, H. Moon, Automatic tunnel 

lining crack evaluation and measurement using deep learning, Tunn. Undergr. Sp. 
Technol. 124 (2022) 104472, https://doi.org/10.1016/J.TUST.2022.104472. 
[46] G. Li, B. Ma, S. He, X. Ren, Q. Liu, Automatic tunnel crack detection based on u-net 

and a convolutional neural network with alternately updated clique, Sensors 20 
(2020), https://doi.org/10.3390/s20030717. 
[47] Y. X.W, J. T, Y. C.B, A review on deep learning-based structural health monitoring 

of civil infrastructures, Smart Struct. Syst. 24 (2019) 567–585, https://doi.org/ 
10.12989/SSS.2019.24.5.567. 
[48] M. Azimi, A. Eslamlou, G. Pekcan, Data-driven structural health monitoring and 

damage detection through deep learning: state-of-the-art review, Sensors 20 (2020) 
2778, https://doi.org/10.3390/s20102778. 
[49] W. Hu, W. Wang, C. Ai, J. Wang, W. Wang, X. Meng, J. Liu, H. Tao, S. Qiu, Machine 

vision-based surface crack analysis for transportation infrastructure, Autom. 
Constr. 132 (2021) 103973, https://doi.org/10.1016/j.autcon.2021.103973. 
[50] Y. Ren, J. Huang, Z. Hong, W. Lu, J. Yin, L. Zou, X. Shen, Image-based concrete 

crack detection in tunnels using deep fully convolutional networks, Constr. Build. 
Mater. 234 (2020) 117367, https://doi.org/10.1016/J. 
CONBUILDMAT.2019.117367. 

16
```

## PDF Page 017

```text
J. Jakubowski and K. Tomczak                                                                                                                                                                                                              

[51] J.P. Rivera, G. Josipovic, E. Lejeune, B.N. Luna, A.S. Whittaker, Automated 

detection and measurement of cracks in reinforced concrete components, Acids 
Struct. J. 112 (2015) 397–405, https://doi.org/10.14359/51687424. 
[52] P. Guo, W. Meng, Y. Bao, Automatic identification and quantification of dense 

microcracks in high-performance fiber-reinforced cementitious composites through 
deep learning-based computer vision, Cem. Concr. Res. 148 (2021) 106532, 
https://doi.org/10.1016/J.CEMCONRES.2021.106532. 
[53] S. Dorafshan, R.J. Thomas, M. Maguire, Comparison of deep convolutional neural 

networks and edge detectors for image-based crack detection in concrete, Constr. 
Build. Mater. 186 (2018) 1031–1045, https://doi.org/10.1016/j. 
conbuildmat.2018.08.011. 
[54] C. Koch, K. Georgieva, V. Kasireddy, B. Akinci, P. Fieguth, A review on computer 

vision based defect detection and condition assessment of concrete and asphalt 
civil infrastructure, Adv. Eng. Inform. 29 (2015) 196–210, https://doi.org/ 
10.1016/j.aei.2015.01.008. 
[55] B.F. Spencer, V. Hoskere, Y. Narazaki, Advances in computer vision-based civil 

infrastructure inspection and monitoring, Engineering 5 (2019) 199–222, https:// 
doi.org/10.1016/j.eng.2018.11.030. 
[56] S. Kong, J. Fan, Y. Liu, X. Wei, X. Ma, Automated crack assessment and quantitative 

growth monitoring, Comput. Civ. Infrastruct. Eng. 36 (2021) 656–674, https://doi. 
org/10.1111/mice.12626. 
[57] W. Zhao, Y. Liu, J. Zhang, Y. Shao, J. Shu, Automatic pixel-level crack detection 

and evaluation of concrete structures using deep learning, Struct. Control Heal. 
Monit. 29 (2022), https://doi.org/10.1002/stc.2981. 
[58] K. Tomczak, J. Jakubowski, P. Fiołek, Method for assessment of changes in the 

width of cracks in cement composites with use of computer image processing and 
analysis, Stud. Geotech. Mech. 39 (2017) 73–80, https://doi.org/10.1515/sgem- 
2017-0017. 
[59] F. Althoey, M.N. Amin, K. Khan, M.M. Usman, M.A. Khan, M.F. Javed, M.M. 

S. Sabri, R. Alrowais, A.M. Maglad, Machine learning based computational 
approach for crack width detection of self-healing concrete, Case Stud. Constr. 
Mater. 17 (2022) e01610, https://doi.org/10.1016/j.cscm.2022.e01610. 
[60] G. Lefever, D. Snoeck, D.G. Aggelis, N. De Belie, S. Van Vlierberghe, D. Van 

Hemelrijck, Evaluation of the self-healing ability of mortar mixtures containing 
superabsorbent polymers and nanosilica, Materials 13 (2020) 380, https://doi.org/ 
10.3390/ma13020380. 
[61] D. Palin, V. Wiktor, H.M. Jonkers, Autogenous healing of marine exposed concrete: 

characterization and quantification through visual crack closure, Cem. Concr. Res. 
73 (2015) 17–24, https://doi.org/10.1016/j.cemconres.2015.02.021. 
[62] M.B. Ehsan Khan, L. Shen, D. Dias-da-Costa, Characterisation of autogenous 

healing in cracked mortars under marine water exposure, Mag. Concr. Res. (2021) 
1–16, https://doi.org/10.1680/jmacr.20.00162. 
[63] M. Luo, J. Bai, K. Jing, Z. Ding, D. Yang, C. Qian, Self-healing of early-age cracks in 

cement mortars with artificial functional aggregates, Constr. Build. Mater. 272 
(2021) 121846, https://doi.org/10.1016/J.CONBUILDMAT.2020.121846. 
[64] H. Cho, H.J. Yoon, J.Y. Jung, Effects of the ground resolution and thresholding on 

crack width measurements, Sensors 18 (2018), https://doi.org/10.3390/ 
s18082644. 
[65] F. Liebold, H.G. Maas, Strategy for crack width measurement of multiple crack 

patterns in civil engineering material testing using a monocular image sequence 

Construction and Building Materials 422 (2024) 135768

analysis, PFG - J. Photogramm. Remote Sens. Geoinf. Sci. 88 (2020) 219–238, 
https://doi.org/10.1007/s41064-020-00103-2. 
[66] H.W. Cho, H.J. Yoon, Comparison of crack extraction performance according to 

different edge detectors, in: Appl. Mech. Mater., Trans Tech Publications Ltd, 2014: 
pp. 669–672. https://doi.org/10.4028/www.scientific.net/AMM.607.669. 
[67] C.G. Berrocal, I. L¨ofgren, K. Lundgren, N. G¨orander, C. Halld´en, Characterisation of 

bending cracks in R/FRC using image analysis, Cem. Concr. Res. 90 (2016) 
104–116, https://doi.org/10.1016/j.cemconres.2016.09.016. 
[68] D. Zhang, W. Wang, V.C. Li, Microcrack characterization of loaded Engineered 

Cementitious Composites via optical scans and photogrammetric analyses, Constr. 
Build. Mater. 318 (2022) 126000, https://doi.org/10.1016/j. 
conbuildmat.2021.126000. 
[69] H. Kim, S.H. Sim, B.F. Spencer, Automated concrete crack evaluation using stereo 

vision with two different focal lengths, Autom. Constr. 135 (2022) 104136, 
https://doi.org/10.1016/j.autcon.2022.104136. 
[70] M.F. Smrki´c, J. Koˇs´cak, D. Damjanovi´c, Application of 2D digital image correlation 

for displacement and crack width measurement on RC elements, Gradjevinar 70 
(2018) 771–781, https://doi.org/10.14256/JCE.2407.2018. 
[71] J. Deng, A. Singh, Y. Zhou, Y. Lu, V.C.S. Lee, Review on computer vision-based 

crack detection and quantification methodologies for civil structures, Constr. Build. 
Mater. 356 (2022) 129238, https://doi.org/10.1016/j.conbuildmat.2022.129238. 
[72] M.D. Abr`amoff, P.J. Magalh˜aes, S.J. Ram, Image processing with imageJ, 

Biophotonics Int 11 (2004) 36–41. 
[73] D.G. Lowe, Distinctive image features from scale-invariant keypoints, Int. J. 

Comput. Vis. 60 (2004) 91–110, https://doi.org/10.1023/B: 
VISI.0000029664.99615.94. 
[74] P. Pawlik, S. Mikrut, Wyszukiwanie punkt´ow charakterystycznych na potrzeby 

łączenia zdję´c lotniczych, Automatyka (2006) 1–6. 
[75] MathWorks, Matlab R2019b, Deep Learning Toolbox, (2020). 
[76] S. Lu, E.N. Landis, D.T. Keane, X-ray microtomographic studies of pore structure 

and permeability in Portland cement concrete, Mater. Struct. Constr. 39 (2006) 
611–620, https://doi.org/10.1617/s11527-006-9099-7. 
[77] N. Bossa, P. Chaurand, J. Vicente, D. Borschneck, C. Levard, O. Aguerre-Chariol, 

J. Rose, Micro- and nano-X-ray computed-tomography: a step forward in the 
characterization of the pore network of a leached cement paste, Cem. Concr. Res. 
67 (2015) 138–147, https://doi.org/10.1016/j.cemconres.2014.08.007. 
[78] D.P. Bentz, S. Mizell, S. Satterfield, J. Devaney, W. George, P. Ketcham, J. Graham, 

J. Porterfield, D. Quenard, F. Vallee, E. Boller, J. Baruchel, The visible cement data 
set, J. Res. Natl. Inst. Stand. Technol. 107 (2002) 137–148, https://doi.org/ 
10.6028/jres.107.013. 
[79] Y. Yang, M.D. Lepech, E.H. Yang, V.C. Li, Autogenous healing of engineered 

cementitious composites under wet-dry cycles, Cem. Concr. Res. 39 (2009) 
382–390, https://doi.org/10.1016/j.cemconres.2009.01.013. 
[80] K. Sisomphon, O. Copuroglu, E.A.B. Koenders, Self-healing of surface cracks in 

mortars with expansive additive and crystalline additive, Cem. Concr. Compos. 34 
(2012) 566–574, https://doi.org/10.1016/j.cemconcomp.2012.01.005. 
[81] J. Parks, M. Edwards, P. Vikesland, A. Dudi, Effects of bulk water chemistry on 

autogenous healing of concrete, J. Mater. Civ. Eng. 22 (2010) 515–524, https:// 
doi.org/10.1061/(ASCE)MT.1943-5533.0000082. 

17
```
