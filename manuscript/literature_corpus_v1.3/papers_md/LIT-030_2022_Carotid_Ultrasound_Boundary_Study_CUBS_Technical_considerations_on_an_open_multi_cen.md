---
paper_id: "LIT-030"
original_filename: "2022 Carotid Ultrasound Boundary Study (CUBS).pdf"
original_relative_path: "papers/2022 Carotid Ultrasound Boundary Study (CUBS).pdf"
original_pdf_sha256: "7d56e66c28eea4740fe63a23e6c879292e72e941398124c874d478a206187fd0"
title: "Carotid Ultrasound Boundary Study (CUBS): Technical considerations on an open multi-center analysis of computerized measurement systems for intima-media thickness measurement on common carotid artery longitudinal B-mode ultrasound scans"
authors: "Kristen M. Meiburger"
year: 2022
journal_or_conference: "Computers in Biology and Medicine"
doi: "10.1016/j.compbiomed.2022.105333"
pdf_page_count: 18
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Computers in Biology and Medicine 144 (2022) 105333

Contents lists available at ScienceDirect 

Computers in Biology and Medicine 

journal homepage: www.elsevier.com/locate/compbiomed 

Carotid Ultrasound Boundary Study (CUBS): Technical considerations on an 
open multi-center analysis of computerized measurement systems for 
intima-media thickness measurement on common carotid artery 
longitudinal B-mode ultrasound scans 

Kristen M. Meiburger a,*, Francesco Marzola a, Guillaume Zahnd b, Francesco Faita c, 
Christos P. Loizou d, Nolann Lain´e e, Catarina Carvalho f, David A. Steinman g, Lorenzo Gibello h, 
Rosa Maria Bruno i,s, Ricarda Clarenbach j, Martina Francesconi c,i, Andrew N. Nicolaides k, 
Herv´e Liebgott e, Aur´elio Campilho f,l, Reza Ghotbi j, Efthyvoulos Kyriacou d, Nassir Navab b,m, 
Maura Griffin n, Andrie G. Panayiotou o, Rachele Gherardini i, Gianfranco Varetto h, 
Elisabetta Bianchini c, Constantinos S. Pattichis p, Lorenzo Ghiadoni i, Jos´e Rouco q,r, 
Maciej Orkisz e, Filippo Molinari a 

a Biolab, Department of Electronics and Communications, Politecnico di Torino, Torino, Italy 
b Computer Aided Medical Procedures, Technische Universit¨at München, München, Germany 
c Institute of Clinical Physiology, Italian National Research Council, Pisa, Italy 
d Department of Electrical Engineering and Computer Engineering and Informatics, Faculty of Engineering and Technology, Cyprus University of Technology, 3036, 
Limassol, Cyprus 
e Univ Lyon, Universit´e Claude Bernard Lyon 1, INSA-Lyon, CNRS, Inserm, CREATIS UMR 5220, U1294, F-69621, LYON, France 
f Institute for Systems and Computer Engineering, Technology and Science (INESC TEC), Porto, Portugal 
g Biomedical Simulation Lab, Department of Mechanical and Industrial Engineering, University of Toronto, Toronto, Canada 
h Dipartimento di Scienze Chirurgiche, University of Torino, Torino, Italy 
i Department of Clinical and Experimental Medicine, University of Pisa, Pisa, Italy 
j Helios Klinikum München West, München, Germany 
k Cyprus Cardiovascular Disease Educational Research Trust, Nicosia, Cyprus 
l Faculty of Engineering of the University of Porto (FEUP), Porto, Portugal 
m Computer Aided Medical Procedures, Johns Hopkins University, Baltimore, MD, USA 
n The Vascular Screening and Diagnostic Centre, Nicosia, Cyprus 
o Cyprus International Institute for Environmental and Public Health, Cyprus University of Technology, Limassol, Cyprus 
p Department of Computer Science and Biomedical Engineering Research Centre, University of Cyprus, Nicosia, Cyprus 
q Research Center of Information and Communication Technologies, UDC, A Coru˜na, Spain 
r Department of Computer Science, University of A Coru˜na, A Coru˜na, Spain 
s INSERM U970, Paris Cardiovascular Research Centre – PARCC and Universit´e de Paris, Paris, France   

A R T I C L E I N F O  

A B S T R A C T  

Keywords: 
Intima-media thickness 
Carotid artery 
Ultrasound imaging 
Segmentation 
Deep learning 
Open database 

After publishing an in-depth study that analyzed the ability of computerized methods to assist or replace human 
experts in obtaining carotid intima-media thickness (CIMT) measurements leading to correct therapeutic de­
cisions, here the same consortium joined to present technical outlooks on computerized CIMT measurement 
systems and provide considerations for the community regarding the development and comparison of these 
methods, including considerations to encourage the standardization of computerized CIMT measurements and 
results presentation. A multi-center database of 500 images was collected, upon which three manual segmen­
tations and seven computerized methods were employed to measure the CIMT, including traditional methods 
based on dynamic programming, deformable models, the first order absolute moment, anisotropic Gaussian 
derivative filters and deep learning-based image processing approaches based on U-Net convolutional neural 
networks. An inter- and intra-analyst variability analysis was conducted and segmentation results were analyzed 

* Corresponding author. 
E-mail address: kristen.meiburger@polito.it (K.M. Meiburger).  

https://doi.org/10.1016/j.compbiomed.2022.105333 
Received 18 December 2021; Received in revised form 2 February 2022; Accepted 16 February 2022   

Available online 20 February 2022
0010-4825/© 2022 Elsevier Ltd. All rights reserved.
```

## PDF Page 002

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

by dividing the database based on carotid morphology, image signal-to-noise ratio, and research center. The 
computerized methods obtained CIMT absolute bias results that were comparable with studies in literature and 
they generally were similar and often better than the observed inter- and intra-analyst variability. Several 
computerized methods showed promising segmentation results, including one deep learning method (CIMT 
absolute bias = 106 ± 89 μm vs. 160 ± 140 μm intra-analyst variability) and three other traditional image 
processing methods (CIMT absolute bias = 139 ± 119 μm, 143 ± 118 μm and 139 ± 136 μm). The entire 
database used has been made publicly available for the community to facilitate future studies and to encourage 
an open comparison and technical analysis (https://doi.org/10.17632/m7ndn58sv6.1).   

1. Introduction 

Carotid intima-media thickness (CIMT) is a commonly used marker 
for atherosclerotic risk assessment. The CIMT is typically measured on B- 
mode ultrasound images of the common carotid artery (CCA) by delin­
eating the intima-media complex (IMC) [1], although in some studies 
carotid Doppler images are also employed to assist CIMT measurement 
[2]. Increased CIMT values have been associated with future cardio­
vascular events in high-risk subjects [3], yet studies have also shown 
negative results on the independent predictive value of CIMT for car­
diovascular events [4]. As ultrasound imaging heavily depends on the 
clinical operator and his/her skills, a common limitation of CIMT 
measurements is the heterogeneity in technical approaches [3]. Namely, 
the CIMT value can vary based on the protocol used (e.g., single- vs. 
multiple-angles acquisition), the measurement location (e.g., distance 
from bulb), the ultrasound equipment used to acquire the image (e.g., 
transducer central frequency), and finally the image acquisition setup (e. 
g., filters, image gain, time-gain compensation, depth). This last factor 
(i.e., image acquisition setup) has been found to potentially impact the 
robustness of the CIMT measurements [5] and is in dire need of stan­
dardization when using B-mode-based systems [6]. Finally, several large 
studies focusing on the predictive value of CIMT employed manual 
measurements by the placement of calipers, which can be subject to 
inter- and intra-analyst variability and require a large amount of time 
and effort. 

A myriad of computerized methods have been proposed to extract 
the contours of the IMC and measure the CIMT in longitudinal ultra­
sound images of the CCA [7]. The problem of segmenting the CCA can be 
formally described as determining the position of the lumen-intima (LI) 
and media-adventitia (MA) anatomical interfaces. Usually, CIMT 
quantification is performed on the far wall of the CCA, as recommended 
by the Mannheim consensus [8]. A large number of segmentation 
methods have been extensively described, categorized, and compared in 
several dedicated reviews [7,9,10]. A brief summary of the major IMC 
segmentation approaches is presented hereafter. Anatomical interfaces 
have a continuous profile and are represented by abrupt changes in 
image intensity, due to the change of acoustic impedance between 
different tissue types [11]. A variety of edge detection operators have 
been proposed to analyze and identify the gradient extrema for IMC 
segmentation [11,12]. An advanced analysis of local image properties 
was moreover introduced to detect gradient regions (namely, where 
anatomical interfaces are likely to be located) as a saliency map [13]. 
Active contours, also referred to as snakes, have been exploited in 
several different approaches [14,15]. Snakes segmentation is well suited 
to the IMC geometry due to the clear double-line pattern; however, 
convergence depends on initialization conditions. Another widely used 
approach is dynamic programming, which ensures a globally optimal 
and deterministic solution [16]. Based on graph theory, this approach 
provides the minimum-cost path running from the left to the right 
borders of the image which represents the target anatomical interface. In 
the aim to further increase segmentation robustness, a scheme known as 
dual-dynamic programming was introduced to extract simultaneously 
the LI and MA interfaces from ultrasound CCA images [17] and videos 
[18,19]. The above presented techniques can be described as 
contour-based, since the focus is to extract the interfaces between the 

different anatomical regions using various edge operators. Contrarily, 
region-based methods are devised to extract entire areas based on 
texture or intensity measurements, using, for example, adaptive 
thresholding and morphological operations [17] or fuzzy C-means 
clustering [20]. Finally, machine learning approaches have been pro­
posed to segment the layers and quantify the CIMT [21], with a 
particular focus on deep learning methods in recent years [22,23], 
which is undergoing an incredible evolution and has recently shown to 
provide robust performances in several medical imaging tasks. These 
systems, known as deep neural networks, extract a high-dimensional 
representation of the image and use this information to reconstruct a 
segmentation map of the objects in the image. Deep neural networks 
perform the extraction, transformation, and interpretation of intrinsic 
image features via many multi-scale layers of operations (such as, for 
instance, convolutions), whose parameters are trained in a supervised 
manner. Deep learning approaches provide a generalization of the seg­
mentation problem, being applied for the segmentation of both the IMC 
and/or plaques [24,25]. Briefly, some of the recent works on deep 
learning and CIMT measurement include studies by Jain et al. [26–28] 
showing the feasibility of deep learning frameworks for segmentation of 
the IMC and plaques present in the common and internal carotid artery. 
Biswas et al. published a review on artificial intelligence frameworks for 
CIMT and plaque area measurements [29] and numerous studies for 
accurate CIMT measurement and joint wall thickness and plaque burden 
[24,30]. Deep neural networks benefit from a tremendously fast infer­
ence time- they can therefore also be applied for video annotation [31]. 

A literature review by Saba et al. [32] pointed out the importance of 
standardizing tools used for measurement, risk stratification and risk 
assessment, demonstrating the importance of employing full-length 
CIMT measurements using a large number of equidistant sample 
points [33]. 

We recently published a study presenting the comparison between 
five different computerized CIMT measurement methods on a common 
large clinical database [34]. In that study, the correlation with clinical 
parameters and differences in ability to predict cardiovascular events 
were confronted, where it was found that the CIMT measurements ob­
tained with a skilled analyst’s segmentation and the computerized seg­
mentation were comparable in (i) correlation with clinical parameters, 
(ii) cardiovascular events prediction through a generalized linear model, 
and (iii) the Kaplan-Meier hazard ratio, suggesting they can be used 
interchangeably for CIMT quantification and clinical outcome 
investigation. 

Here we aim to provide, for the first time in literature, a technical 
outlook on seven different computerized CIMT measurement systems on 
a unique database, in an attempt to provide considerations (such as the 
importance of how the CIMT is computed, how the segmentation results 
should be presented, and how the carotid geometry and image signal-to- 
noise-ratio influence the segmentation results) for the scientific and 
medical communities when facing the issue of computerized CIMT 
measurement systems, both in their development and in their compar­
ison with other methods. The database used in this study, including the 
ultrasound images used, manual segmentations and computerized seg­
mentations of all analyzed methods, has been made publicly available 
(https://doi.org/10.17632/m7ndn58sv6.1). 

2
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

2. Materials and methods 

2.1. Database description 

A total of 500 images were included in this study complying with the 
Declaration of Helsinki. In particular, 400 images were acquired at four 
different centers (100 per center) using different ultrasound device 
systems and probes. Table 1 shows the breakdown of the images and the 
systems/settings used at each center, and Fig. 1 shows an example image 
from each center. The Ethics Committee of each relevant center 
approved the study and all participants provided written informed 
consent. The Mannheim consensus guidelines for image acquisition was 
followed for all participants [8]. Moreover, 100 images were simulated 
using the Fast And Mechanistic Ultrasound Simulation (FAMUS) soft­
ware [35,36]. Briefly, this simulator relies on a point source/receive 
approach and combines the speed of other approximate approaches with 
the flexibility and realism of mechanistic approaches. More details can 
be found in Aguilar et al. [35,36]. In particular, the in-silico phantoms 
were defined using a binary mask where the IMC was manually drawn 
along the image width. FAMUS was subsequently used to simulate the 
final B-mode images, thus providing ground truth profiles to be used for 
comparison between both manual and computerized profiles. The di­
mensions of the simulated phantoms were 40 × 1 × 25 mm3 in the x, y 
and z (lateral, elevation and axial) directions using 30,000 scatterers (30 
scatterers/mm3). The simulated array transducer had a central fre­
quency of 7 MHz with 192 active elements, and the B-mode image was 
reconstructed using 128 scanlines. More details about the simulation 
parameters can be found in the Supplementary Materials. 

The pixel dimension of the images included in the entire dataset 
presented a mode equal to 0.060 mm/pixel, with a minimum of 0.029 
mm/pixel and a maximum of 0.099 mm/pixel. The pixel dimension, also 
referred to as the conversion factor (CF), of each image is included in the 
publicly available dataset (https://doi.org/10.17632/m7ndn58sv6.1). 

2.2. Manual and automated CIMT measurement methods 

For all 500 CCA ultrasound images investigated in this study, both 
manual and computerized measurement methods were performed, 
which are described hereafter. 

2.2.1. Manual measurements 
In order to assess the accuracy of each computerized segmentation 
method, a manual gold standard reference was generated, despite the 
lack of absolute ground truth inherent to ultrasound in-vivo data. After 
determining the full exploitable width of each image in order to (i) 
exclude regions of poor image quality if present, and to (ii) follow the 
Mannheim consensus guidelines [8], the contours of the LI and MA 
anatomical interfaces were subsequently manually traced by two ex­
perts. Manual LI and MA tracings were performed on each image by an 
experienced analyst A1 (L.G. from Torino, >10 years of experience in 
carotid sonography) and were considered the gold standard. The entire 
manual segmentation process was performed again by A1 one month 
later to assess intra-analyst variability (referred to as A1′), and by 
another expert analyst A2 (G.V. from Torino, > 25 years of experience in 
carotid sonography). The annotations performed by A1, A1′, and A2 
were blinded from each other. Manual segmentations were performed 
with care using a graphical user interface developed specifically for this 
purpose. More details of the manual segmentation GUI are provided in 
section 2 of the Supplementary Materials. 

2.2.2. Computerized measurements 
Seven computerized segmentation methods were developed by the 
authors, originating from six different research groups. For simplicity, 
each technique is named by the affiliation institution of the first author, 
with a subscript that indicates the corresponding country. The methods 
were employed on all 500 images used in this study. All methods 

Computers in Biology and Medicine 144 (2022) 105333

produce the LI and MA tracings; some require user-interaction (CNRIT, 
INESCTECPT, TUMDE, UCYCY, CREATISFR), while others (POLITOSnakes

IT, 
and POLITOUNet

IT), are completely automatic. Each method was 
employed independently, so the manually determined region-of-interest 
(ROI) in the case of semi-automatic methods could vary. Five of the 
methods are based on traditional image processing techniques (CNRIT, 
INESCTECPT, TUMDE, UCYCY, POLITOSnakes

IT), while the remaining two 
(CREATISFR, and POLITOUNet

IT) are based on deep learning convolu­
tional neural network (CNN) methods.1 Briefly, the methods are based 
on the first-order absolute moment [CNRIT] [6,11], anisotropic Gaussian 
derivative filters [INESCTECPT] [12,43], dynamic programming 
[TUMDE] [19,44], snakes [UCYCY] [14], dual snakes [POLITOSnakes

IT] 
[15], a dual-resolution U-Net [CREATISFR] [45], and a standard U-Net 
[POLITOUNet

IT]. More details of the methods are described below, and 
readers are directed to each respective reference for a complete in-depth 
presentation and validation of the computerized methods. A table 
summarizing the pros and cons of each method briefly presented here, 
along with the processing time, is provided in the Supplementary Ma­
terials (Table S4). 

2.2.2.1. Method by Consiglio Nazionale delle Ricerche (CNR) in Italy 
(CNRIT). The computerized algorithm adopted by the research group 
from the Consiglio Nazionale delle Ricerche (CNR) in Pisa, Italy [11,46] 
requires the user to specify a rectangular ROI that includes the entire 
section of the carotid (i.e., both near wall and far wall) that is to be 
analyzed, and then includes three automatic stages namely: (i) edge 
detection, (ii) heuristic search of local maxima, and (iii) identification of 
boundary regression lines. If an image sequence is analyzed, the user 
interaction is required only for the first frame and then the software 
automatically segments all subsequent frames. 

For the edge detection stage and the identification of the IMC, the 
first order absolute moment (FOAM) operator method has been imple­
mented [47] according to the following equation: 

∫∫

FOAM(x, y) =
1
AΘ

(

)⃒⃒

f(x, y) −f

x −τx, y −τy

dτxdτy  

Θ

where f(x,y) is the grey map of an image, and Θ is a circular domain with 
area AΘ whose center is the point with coordinates (x,y). The FOAM 
operator was evaluated on all pixels belonging to a manually placed ROI 
by the user of the system containing the lumen and the far wall of the 
CCA. A typical response of the FOAM operator applied to the afore­
mentioned grey-level discontinuities is minimal on pixels belonging to 
the lumen of the vessel (anechoic), and maximal when the FOAM is 
evaluated at the level of the LI and MA interfaces [11,46,48]. 

As a second step, a heuristic search was applied to every column of 
the FOAM operator output distinctly [11,46]. The search algorithm finds 
and highlights with a flag all local maxima. The first local maximum 
greater or equal to the absolute maximum of the FOAM in the column 
multiplied by a first threshold is searched for; then, a second local 
maximum, following the first, greater or equal to the first maximum 
multiplied by a second threshold is located. The first maximum iden­
tifies the position of the LI interface, while the second one pinpoints the 
presence of the MA interface. 

Subsequently, an outlier removal stage was applied to suppress all 
spurious local maxima and two regression lines were evaluated using 
first and second maxima (of all columns), respectively, to provide the 
final segmentation profiles. 

2.2.2.2. Method by INESC Technology and Science (INESCTEC) in 
Portugal (INESCTECPT). The computerized method proposed by the 

1 The POLITOIT research group developed two algorithms: one based on 
traditional image processing and the other one based on CNNs. To distinguish 
between these two, a superscript is used. 

3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Table 1 
Database description.  

Computers in Biology and Medicine 144 (2022) 105333

Center 
Number of images 
Average conversion factor (mm/pixel) 
Ultrasound scanner and probe 
Settings 

Munich 
100 
0.073 
EPIQ 7G (Philips, Amsterdam, The Netherlands) 
L12-3 12-3 MHz linear array  

- Central TGC  
- Gain 44–48 dB  
- Dynamic range: 56 dB  
- No persistence 
Pisa [37,38] 
100 
0.076 
MyLab25 (Esaote, Florence, Italy) 
LA523 4–13 MHz linear array  

- Central TGC  
- Average 96 dB dynamic range  
- No persistence  
- No filters 
Porto 
100 
0.062 
ATL HDI500 (ATL Ultrasound, Seattle, WA) 
L12-5 5–12 MHz linear array  

- Varying TGC and dynamic range  
- No persistence  
- No filters 
Torino [39–42] 
100 
0.064 
ATL HDI500 (ATL Ultrasound, Seattle, WA) 
L12-5 5–12 MHz linear array  

- Varying TGC and dynamic range  
- No persistence  
- No filters 
Toronto (FAMUS) 
100 
0.045 
Linear array with central frequency = 7 MHza  
- No TGC applied*  
- Dynamic range: 45 dB*  
- No persistence*  
- No filters*  

a For detailed simulation parameters, see Supplementary Materials. References next to Center indicate previous studies where the same dataset either in part or in 
full was employed. 

Fig. 1. Example of images from each center (A–D) in-vivo images. (E) FAMUS simulated images. (A) Munich, Germany; (B) Pisa, Italy; (C) Porto, Portugal; (D) 
Torino, Italy; and (E) Toronto, Canada. 

research group from the INESC Technology and Science (INESCTEC) in 
Porto, Portugal [12] requires the user to manually click on the top left 
corner and bottom right corner to determine the ROI in which the al­
gorithm then operates, which uses a robust method for edge extraction 
in ultrasound images [43] that is based on anisotropic Gaussian deriv­
ative filters and non-maximum suppression over the overall artery wall 
orientation in local regions. The anisotropic filters allow using a wider 
integration scale along the edges while preserving the edge location 
precision. The method also performs edge continuation, resulting in the 
connection of isolated edge points along linear segments, which is a 
valuable feature for the segmentation of the CCA wall layers. However, 
as also reported by Rouco et al. [49], this forced continuation usually 
results in false edges being detected near convex contours and isolated 
points. The non-maximum suppression over pooled local orientations 
allows for a robust estimation of the wall orientation and solves this 
issue as already proposed in a previous study [43]. The LI and MA 
boundaries are obtained using a dynamic programming optimization 
procedure over the edge maps, based on a previously introduced 
approach [12]. 

2.2.2.3. Method by Technische Universit¨at München (TUM) in Germany 
(TUMDE). The main characteristics of the computerized approach pro­
posed by an international team under the leadership of Technische 
Universit¨at München (TUM) in Germany [19,44] is to extract both 
anatomical interfaces (namely, LI and MA) in one go, as opposed to one 
after the other. This is achieved via the introduction of two key in­
gredients: an original filter bank and a specific dynamic programming 
scheme. The filter bank consists of shape-adapted filters H Δ: H Δ = ±
G’σy*M Δ, where ( *) is the convolution operator, G’σy is the first deriv­
ative of a Gaussian with standard deviation σy, M Δ is a pair of Diracs 
separated by a distance Δ, and the ± sign is positive for the near wall and 
negative for the far wall. The filters are applied column-wise, for several 
values of Δ. The output is a 3D velocity map (x, y, Δ) where the high 
positive values correspond to the points located exactly mid-way be­
tween the two contours to be extracted. The dynamic programming 
scheme consists in determining the optimal path that describes the IMC 
skeleton, more specifically: for each x coordinate, the y location of the 
point located mid-way between the two interfaces, and the local thick­
ness Δ associated. A 3D positive cost map is first directly constructed 
from the velocity map, then a front propagation along increasing values 

4
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Center | Number of images | Average conversion factor (mm/pixel) | Ultrasound scanner and probe | Settings |
| --- | --- | --- | --- | --- |
| Munich | 100 | 0.073 | EPIQ 7G (Philips, Amsterdam, The Netherlands) | - Central TGC |
|  |  |  | L12-3 12-3 MHz linear array | - Gain 44–48 dB |
|  |  |  |  | - Dynamic range: 56 dB |
|  |  |  |  | - No persistence |
| Pisa [37,38] | 100 | 0.076 | MyLab25 (Esaote, Florence, Italy) | - Central TGC |
|  |  |  | LA523 4–13 MHz linear array | - Average 96 dB dynamic range |
|  |  |  |  | - No persistence<br>- No filters |
| Porto | 100 | 0.062 | ATL HDI500 (ATL Ultrasound, Seattle, WA) | - Varying TGC and dynamic range |
|  |  |  | L12-5 5–12 MHz linear array | - No persistence<br>- No filters |
| Torino [39–42] | 100 | 0.064 | ATL HDI500 (ATL Ultrasound, Seattle, WA) | - Varying TGC and dynamic range |
|  |  |  | L12-5 5–12 MHz linear array | - No persistence<br>- No filters |
| Toronto (FAMUS) | 100 | 0.045 | Linear array with central frequency = 7 MHza | - No TGC applied* |
|  |  |  |  | - Dynamic range: 45 dB* |
|  |  |  |  | - No persistence*<br>- No filters* |

## PDF Page 005

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

of x is carried out, penalizing abrupt displacements along the two other 
directions y and Δ. The 2D optimal path is found via back-tracking, and 
the two anatomical 1D contours can be immediately deduced. 

The method is devised to fully automatically segment image se­
quences, in which case it can take advantage of local changes from one 
frame to another to define the region of interest. For still images used in 
this study, a lightweight interactive initialization process from the pre­
vious version of the method [50] was adopted, the main purpose of 
which is to select, for each image, the largest exploitable region. First, 
the left and right borders of the region were indicated (2 mouse clicks), 
then the approximate location and curvature of the far wall was pro­
vided (3 clicks), finally the rough IMT value was specified (2 clicks). The 
method is implemented within the CAROLAB platform developed 
in-house and is freely available [44]. 

2.2.2.4. Method by University of Cyprus in Cyprus (UCYCY). The 
computerized technique proposed by the research group from the Uni­
versity of Cyprus [14] is based on deformable models, also known as 
snakes. Before running the IMC snakes segmentation algorithm, an IMC 
initialization procedure was carried out for positioning the initial snake 
contour as close as possible to the area of interest [14]. At the first stage 
of the proposed initialization procedure, the user of the system selects 
two points including the ROI where the IMT will be detected. After 
several automated steps the snake converges to the final LI and MA 
borders, where the user is allowed to correct or move the snake points 
before the final snake contours are saved. The Williams & Shah snake 
segmentation method [51] was used to deform the snake and segment 
the IMC borders in each image. The snake contour, υ(s), adapts itself by a 
dynamic process that minimizes an energy function: 

Esnake[υ(s) ] = Eint(υ(s) ) + Eimage(υ(s) ) + Eext(υ(s) )

∫

=

αsEcont(υ(s) ) + βsEcurv(υ(s) ) + γsEimage(υ(s) ) + Eext(υ(s) ) ds  

s

Where Eint, Eimage(υ(s) ), Eext(υ(s) ), Econt(υ(s) ), and Ecurv(υ(s) ) are the 
internal, image, external, continuity, and curvature energies of the 
snake and αs, βs and γs are the strength, tension, and stiffness parame­
ters, respectively. This method was also proposed and evaluated in two 
other studies on different datasets: on 1104 ultrasound images of the left 
and right CCA [52] and in 100 ultrasound images of the CCA [14]. For 
the Williams & Shah snake, the strength, tension and stiffness parame­
ters were equal to 0.6, 0.4 and 2 respectively. The extracted final snake 
contours correspond to the LI and MA borders of the IMC. 

2.2.2.5. Snakes 
method 
by 
Politecnico 
di 
Torino 
in 
Italy 
(POLITOSnakes

IT). The computerized technique based on traditional 
image processing methods proposed by the research group from the 
Politecnico di Torino in Torino, Italy is completely automatic and is 
based on a first-order gaussian filtering and a multi-resolution approach 
for carotid artery identification and far adventitial wall tracing [39] and 
then a dual snake formulation for LI and MA identification, similar to the 
approach presented by Molinari et al. [15]. Both the LI and MA snakes 
are automatically initialized by placing the automatic far adventitial 
wall segmentation upwards. The dual snakes then simultaneously evolve 
using the equation as presented in the study by Molinari et al. [15]. The 
method adopted for the segmentation uses the same internal energy and 
a mutual distance energy term, but rather differs from the previously 
published approach because of its external energy term. Specifically, 
instead of using the first-order absolute moment energy contribution, a 
phase symmetry contribution was employed [53], based on the source 
code provided by Peter Kovesi [54]. A description of the energy of the 
snake to be minimized is displayed in the following equation: 

Computers in Biology and Medicine 144 (2022) 105333

∫

E[υ(s) ] =

αFint(υ(s) ) + βFext(υ(s) ) + γg ds  

s

where: 

Fint(υ(s) ) = α| υ’(s) |2 

υ(s) are the coordinates of the snake contour and υ’(s) is the first- 
order derivative of the snake contour. Fext is calculated based on an 
external force map derived from the calculation of the symmetries inside 
the image [48,49]. The last term γg is a downward (for LI) or upward (for 
MA) force to drive the convergence of the LI and MA snakes. This 
CPU-based method processes an image in about 2 s on a laptop with an 
i5 4-core CPU. The parameters used for the dual snake model are shown 
in the Supplementary Materials (Table S3). 

2.2.2.6. U-Net method by Politecnico di Torino in Italy (POLITOUNet
IT). 
The deep learning method proposed by the Politecnico di Torino team is 
based on two steps and is completely automatic, requiring no input from 
the user: (i) a rule-based algorithm for ROI extraction, and (ii) a U-Net 
[55] for the definition of the IMC segmentation mask. In the first step, 
the image is cropped to include the whole acquired US image, avoiding 
the ancillary information about the acquisition. First of all, the rows and 
columns with only zeros at the borders of the image are removed. Then, 
the entropy of each row (column) is calculated, and the steepest changes 
in two consecutive rows (columns) are detected. The image is cropped at 
those points, and then padding is performed to reach an aspect ratio 
similar for each image to avoid too much distortion in the following 
resize. Finally, the image is resized to 480 × 352 pixels to train the 
U-Net. The same procedure with cropping, padding, and resizing is 
applied on the mask created on the original image. A standard U-Net 
with a Dense201 encoder [56] and Channel “Squeeze and Excitation” 
Blocks [57] was employed. The softmax output was thresholded at 0.5 
(0–1 range) and if more than one connected area was detected, only the 
largest one was maintained. Finally, the LI and MA profiles were 
extracted from the semantic map of the image. 

2.2.2.7. Method by Universit´e Claude Bernard Lyon in France (CREA­
TISFR). The method proposed by the CREATIS team [45], like several 
state-of-the-art methods, begins by a very simple user interaction: two 
mouse clicks defining the left and right limits of the exploitable part of 
the image. The remainder is fully automatic and comprises two major 
steps: (i) extraction of a line approximately localizing the IMC of the 
arterial far wall, and (ii) precise delineation of the LI and MA interfaces 
along this line. Each of these steps first uses a deep convolutional neural 
network, actually a dilated U-Net, to predict a region, and then seeks (a) 
smooth path(s) fitting the contour(s) of the region. The first U-Net was 
trained to segment the region extending from the centreline of IMC to 
the bottom of the image; the upper boundary of the predicted region, 
approximated by a polynomial curve, is passed to the second step. The 
second U-Net was trained to segment IMC along this curve; the upper 
and lower contours of the predicted IMC constitute the output of the 
method. Both U-Nets use fixed-size overlapping windows distributed 
between the previously defined left and right limits. The predictions 
obtained within these windows are combined to produce the final seg­
mentation. The vertical extent of the windows differs between the steps: 
the first U-Net uses windows extending on the whole height of the 
image, while the height of the windows used by the second U-Net is 
restricted to a few millimetres below and above the curve localizing the 
IMC. This small height is finally upsampled to permit a sub-pixel pre­
cision. The code for this method is available at https://github.com/ 
nl3769/caroSegDeep. 

The five traditional image processing techniques (CNRIT, INESC­
TECPT, TUMDE, UCYCY, POLITOSnakes

IT) were already analyzed and 
validated on clinical images (n = 2176) in our previous study [34], 

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

whereas the two methods that rely on deep learning (i.e., CREATISFR 
and POLITOUNet

IT) were not. Hence, the training of the networks 
included also these clinical images. In particular, the entire dataset 
presented here (n = 500) and the images from the previous study (n =
2176) were mixed together and randomly divided into 5 folds, in order 
to perform a 5-fold cross validation. Hence, each of the 500 images 
considered for the results analysis belonged to the test subset of one fold 
and the corresponding segmentation results for these images were put 
together for the analysis reported here. The division of the dataset for 
each fold into training, validation, and test sets are included in the 
publicly available dataset. 

2.3. CIMT computation and common support calculation 

The computerized methods produce LI and MA profiles that contain a 
variable number of points along the image width; some methods 
(TUMDE, POLITOSnakes

IT, POLITOUNet

IT, CREATISFR) present one point 
for each image column, where the profiles are defined, while others have 
one point every three columns (CNRIT) or every 0.1 mm approximately 
(INESCTECPT). The UCYCY computerized method produces an amount of 
points that is equivalent to the manual segmentations, thus containing 
10–20 points along the image width. In order to standardize CIMT 
computation and to facilitate the definition of the common support the 
following procedure was employed. The area of the image where all the 
methods proposed in this work have properly defined the LI and MA 
profiles was firstly estimated. Then the LI and MA segmentation profiles 
were interpolated to contain one point for each image column (within 
the original width of each profile) using a shape-preserving piecewise 
cubic interpolation. It should be noted that this interpolation was not 
done for the TUMDE, POLITOSnakes

IT, CREATISFR methods 
which already presented one point for each column. 

IT, POLITOUNet

Using all manual and computerized segmentations (interpolated, if 
needed as described previously), the final CIMT values were computed 
using the polyline distance method [33]. This is based on computing the 
average distance between each point on one profile (i.e., LI or MA) and 
the distance resulting from the normal projection to the segment of the 
other profile (i.e., LI or MA, respectively) [33]. A more complete 
description of the polyline distance is reported in the Supplementary 
Materials (Fig. S3). For the statistical analyses reported in subsections 
2.4.1 and 2.4.2, two separate validations were done: first, each method 
was compared independently with the gold standard reference (i.e., A1) 
only on the common support that was found between the two considered 
segmentations. Second, a global common support was determined for all 
considered methods (i.e., three manual segmentations and seven 
computerized segmentations). More detailed information on how the 
common support was determined is reported in the Supplementary 
Materials. 

Finally, the influence of interpolating the LI and MA profiles, the 
distance metric used to compute the CIMT, and whether the CIMT is 
computed on the same portion of the image (i.e., if a common support is 
used or not) was determined. To do so, a comparison was done between 
the CIMT measurements obtained when: (i) interpolating or not inter­
polating the profiles, (ii) when using the polyline distance or the 
Euclidean distance, and (iii) when using a common support or not. 

2.4. Statistical analysis 

All statistical analyses were done employing R 4.1.2 software, on a 
laptop with an i5 4-core CPU and 16 GB of RAM. Regression plots and 
Bland Altman plots were obtained using MATLAB 2020b on the same 
machine. 

2.4.1. CIMT bias and Hausdorff distance and point-wise bias 
The signed difference (bias) and absolute bias of the CIMT values 
against the manual A1 values were computed as follows: 

Computers in Biology and Medicine 144 (2022) 105333

CIMTbias = CIMTmethod −CIMTA1
(1)  

CIMTAbsBias = |CIMTmethod −CIMTA1|
(2)  

where method refers to either the reproducibility manual CIMT values (i. 
e., A2, A1′) or the automatic CIMT measurements (i.e., UCYCY, TUMDE, 
CNRIT, INESCTECPT, POLITOSnakes

IT). A 
Wilcoxon paired signed rank sum test was also done to test for statisti­
cally significant differences between the CIMT measurements and the 
reference measure at p ≤0.05 and non-statistically significant differ­
ences at p > 0.05. 

IT, CREATISFR, POLITOUNet

A further statistical analysis was done separating the LI and MA 
profiles. In particular, the Hausdorff distance [33] between the gold 
standard LI or MA reference profile and the analyzed method LI or MA 
profile was computed (referred to as HDMLI and HDMMA, respectively). 
The Hausdorff distance was considered as it gives an overall idea of the 
worst-case scenario in terms of distance between two profiles [58–60]. 
For a visual representation of how the Hausdorff distance is computed, 
please see the Supplementary Materials (Fig. S4). The Hausdorff dis­
tance gives an estimate of the largest distance between two profiles but 
doesn’t determine if one profile is more consistently inside or outside of 
the other. To mitigate this, we analyzed each profile point-by-point and 
computed the point-wise bias. The results are reported in the Supple­
mentary Materials (Table S5). 

2.4.2. Analysis of inter- and intra-observer variability 
As briefly discussed in the Introduction section, a certain level of 
discrepancy is expected between different manual tracings and mea­
surements. This is demonstrated when two different analysts perform 
measurements on the same dataset (inter-analyst variability) or the 
same analyst performs the measurements at two different time points 
(intra-analyst variability) on the same dataset. Errors are unavoidable 
when generating gold standard references via manual measurements 
and no ground truth can be obtained when using in-vivo ultrasound 
data. It is however insightful to quantify the agreement between 
different expert analysts, and to then compare it with computerized 
methods. In order to assess this variability, the difference of CIMT values 
between A1 and A2 as well as between A1 and A1’ was computed. Then, 
a regression analysis and a Bland-Altman analysis were performed. For 
comparison purposes, the regression and Bland-Altman analyses were 
also performed comparing the computerized methods CIMT values with 
the reference A1 CIMT values. 

Moreover, to partially mitigate the issue of not having ground truth 
data when considering in-vivo ultrasound data, in this study we simu­
lated 100 images using the FAMUS software [35], as described previ­
ously. The CIMT values obtained using all three manual and seven 
computerized techniques were compared with the a-priori known CIMT 
values using the LI and MA profiles employed to simulate the images, 
which represent the ground truth boundary profiles. Specifically, a 
regression and Bland-Altman analysis were performed. 

2.4.3. Division of the dataset 
In order to provide general guidelines and recommendations, the 
original database was divided in three different ways: by carotid 
morphology, image quality, and research center. First, the 500 images 
were divided by visually inspecting the carotid morphology and dividing 
into five different classes: (i) inclined upward, (ii) inclined downward, 
(iii) straight, (iv) curved upward or (v) curved downward. Secondly, all 
images except the 100 FAMUS images were divided by taking into 
consideration the signal-to-noise ratio (SNR) of each image. For the i-th 
image, the region between the LI and MA profiles defined by A1 was 
considered the one containing the signal. The area for measuring the 
noise level was defined as the previously defined region shifted upwards 
towards the lumen by N pixels (N = 1.5 × cIMTi-th

A1). The SNR was then 
calculated as 

6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

PSignal

SNRi = 10log10

PNoise 

Three classes were defined: 

Low SNR: SNRi ≤μSNR −
σSNR  

Average SNR:μSNR −
σSNR < SNRi < μSNR + σSNR  

High SNR:SNRi ≥μSNR + σSNR  

where SNRi represents the SNR of the i-th considered image; μSNR is the 
average SNR value of all images within the dataset; σSNR is the standard 
deviation of all SNR image values. The FAMUS images were excluded 
from the SNR division to avoid bias in the average SNR estimation. This 
choice was made since the FAMUS images showed a SNR of 74.66 ±
26.05 dB, while the images acquired with the US devices had an SNR of 
33.53 ± 18.55 dB. A two-sample t-test result between the two SNR 
distributions confirmed the statistically significant difference (p <
0.001). The division of the dataset in these two ways allows for technical 
considerations to be made about when and why certain methods may 
tend to fail segmentation or produce larger bias values. Finally, the 
database was also divided by center, so as to discuss the segmentation 
results obtained using different ultrasound devices and imaging settings. 

The results obtained by dividing the dataset are presented as box 
plots, where limits of the boxes correspond to the 1st and 3rd quartile 
whereas the top and bottom whiskers end at 1.5 times above or below, 
respectively, the interquartile range (±IQR) which is defined as the 
difference between the 3rd and 1st quartile. To test if dataset division by 
morphology, SNR, and center has a significant effect on the CIMT ab­
solute bias, we performed a Kruskal-Wallis (KW) non-parametric test. If 
not conversely specified, for these tests the CIMT absolute biases from 
both manual and computerized operators together were considered. 
Then the median of each subset was compared (e.g., Low, Average, and 
High SNR for SNR division, or straight, inclined up, inclined down, 
curved up, curved down for morphology classification) using the KW 
test. 

3. Results 

3.1. Overall segmentation results 

Table 2 shows the CIMT bias results for each manual and comput­
erized segmentation method along with the number of unprocessed 
images (see second column of Table 2). The results take into consider­
ation the individual common support computed between the gold 
standard (i.e., A1) and the analyzed method. The four computerized 
methods that were able to process 100% of the images were the ones 

Computers in Biology and Medicine 144 (2022) 105333

based on deep learning (that is, CREATISFR and POLITOUNet

IT) and those 
based on deformable models (that is, POLITOSnakes

IT, and UCYCY). The 
INESCTECPT method was unable to process 113 images, whereas the 
other computerized methods ranged from not processing one (TUMDE) 
to four (CNRIT) images. 

In terms of CIMT absolute bias, three computerized methods showed 
both a lower mean and a lower standard deviation when compared to 
both the manual intra/inter-analyst results (A1’: 160 ± 140 μm, A2: 194 
± 177 μm). More specifically, the CREATISFR method showed the lowest 
absolute bias (106 ± 89 μm), followed by CNRIT (139 ± 119 μm), UCYCY 
(139 ± 136 μm), and then TUMDE (143 ± 118 μm). The INESCTECPT 
(150 ± 258 μm) computerized method showed a low mean CIMT bias 
but a rather high standard deviation, and the bias of the POLITOUNet

IT 
(178 ± 120 μm) computerized method was higher than the intra- 
observer results but lower than the inter-observer results. Only the 
POLITOSnakes

IT (224 ± 178 μm) computerized method showed both a 
higher mean and standard deviation than the manual results. From 
Table 2, it can be observed how the majority of the computerized 
methods along with both manual segmentations produce a similar 
Hausdorff distance when considering the LI and MA boundaries (i.e., 
HDMLI and HDMMA). Two computerized methods show a higher Haus­
dorff distance between the computerized and manual A1 LI profiles 
(INESCTECPT and CREATISFR) when compared to the Hausdorff distance 
between the MA profiles. The INESCTECPT method is much more sen­
sitive to noise in the lumen, showing a HDMLI over twice as high as 
HDMMA. The CREATISFR method, on the other hand, shows the lowest 
HDMMA results, differing by only approximately 16 μm when compared 
to HDMLI. The CNRIT method shows the lowest HDMLI results overall but 
has about a 45 μm difference compared to the HDMMA results. Fig. 2 
provides segmentation results on an example image. More segmentation 
results are included in the Supplementary Materials, showing the overall 
common support (Fig. S5) and an example FAMUS image (Fig. S6). 
Moreover, the fold results of both deep learning methods are shown in 
the Supplementary Materials. 

Our findings when interpolating or not interpolating the profiles, 
when using two different distance metrics (i.e., polyline distance (PDM) 
and Euclidean distance (EDM)), and when using a common support (CS) 
or not to compute the CIMT are shown in Table 3, where it can be 
observed how the CIMT absolute bias results can change in an important 
way depending on the distance metric used, if a common support is used, 
and if the profiles are interpolated if needed. The CREATISFR method 
showed the best results for all cases, except for when the Euclidean 
distance is used to compute the CIMT, there is no profile interpolation 
and a common support is defined, where the TUMDE and POLITOUNet

IT 
methods tied for the lowest CIMT absolute bias. 

Table 2 
Segmentation results (mean ± std) for all images investigated (n = 500) for all manual and automated segmentation methods investigated in this study. The methods 
are compared to expert analyst 1 (A1) on individual common supports.  

Method 
Number of unprocessed images 
CIMT (μm) 
CIMTbias (μm) 
CIMTAbsBias (μm) 
HDMLI (μm) 
HDMMA (μm) 

A1 
0 
857 ± 255 
– 
– 
– 
– 
A1′
0 
922 ± 285 
70 ± 201 
160 ± 140 
352 ± 140 
346 ± 185 
A2 
0 
895 ± 300 
46 ± 259 
194 ± 177 
327 ± 138 
338 ± 184 
CNRIT [6,11] 
4 
774 ± 205 
−69 ± 169* 
139 ± 119 
297 ± 120 
341 ± 144 
INESCTECPT [12,43] 
113 
865 ± 360 
31 ± 297* 
150 ± 258 
874 ± 986 
408 ± 545 
TUMDE [19,44] 
1 
750 ± 215 
−96 ± 159 
143 ± 118 
311 ± 148 
327 ± 148 
UCYCY [14] 
0 
765 ± 197 
−82 ± 177 
139 ± 136 
309 ± 134 
313 ± 126 
POLITOSnakes

IT [15] 
0 
849 ± 164 
−11 ± 286* 
224 ± 178 
544 ± 294 
536 ± 333 
POLITOUNet

IT 
0 
1011 ± 213 
156 ± 147 
178 ± 120 
328 ± 189 
325 ± 219 
CREATISFR [45] 
0 
861 ± 224 
4 ± 138* 
106 ± 89 
305 ± 197 
289 ± 147 

A1: Manual segmentations of analyst 1; A1’: Manual segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: Method from 
Consiglio Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; POLI­
TOSnakes

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon. CIMT: carotid intima-media 
thickness. HDM: Hausdorff distance metric. In CIMTbias, the asterisk (*) defines measurements not statistically significantly different (p ≥0.05) using the Wilcoxon 
rank sum parametric paired test with respect to A1. Bolded values indicate best performance. 

IT: Politecnico di Torino (dual snakes); POLITOUNet

7
```

[EXTRACTION_LIMITATION: physical PDF page 007: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Method | Number of unprocessed images | CIMT (μm) | CIMTbias (μm) | CIMTAbsBias (μm) | HDMLI (μm) | HDMMA (μm) |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | 0 | 857 ± 255 | – | – | – | – |
| A1′ | 0 | 922 ± 285 | 70 ± 201 | 160 ± 140 | 352 ± 140 | 346 ± 185 |
| A2 | 0 | 895 ± 300 | 46 ± 259 | 194 ± 177 | 327 ± 138 | 338 ± 184 |
| CNRIT [6,11] | 4 | 774 ± 205 | − 69 ± 169* | 139 ± 119 | 297 ± 120 | 341 ± 144 |
| INESCTECPT [12,43] | 113 | 865 ± 360 | 31 ± 297* | 150 ± 258 | 874 ± 986 | 408 ± 545 |
| TUMDE [19,44] | 1 | 750 ± 215 | − 96 ± 159 | 143 ± 118 | 311 ± 148 | 327 ± 148 |
| UCYCY [14] | 0 | 765 ± 197 | − 82 ± 177 | 139 ± 136 | 309 ± 134 | 313 ± 126 |
| POLITOSnakes IT [15] | 0 | 849 ± 164 | − 11 ± 286* | 224 ± 178 | 544 ± 294 | 536 ± 333 |
| POLITOUNet<br>IT | 0 | 1011 ± 213 | 156 ± 147 | 178 ± 120 | 328 ± 189 | 325 ± 219 |
| CREATISFR [45] | 0 | 861 ± 224 | 4 ± 138* | 106 ± 89 | 305 ± 197 | 289 ± 147 |

## PDF Page 008

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

3.2. Inter/intra-observer variability compared to computerized methods 

The first column of Fig. 3 shows the regression analysis results for 
inter- and intra-observer variability. The Spearman correlation coeffi­
cient, ρ, between A1 and A1’ was ρ = 0.6996 (see also Fig. 3a), whereas 
it decreased to ρ = 0.5942 (see also Fig. 3b), between A1 and A2. The 
second column of Fig. 3 shows the Bland-Altman analysis, where the 
CIMT bias and 95% confidence intervals can be appreciated. While the 
average bias between the two measurements (y-axis value of the middle 
horizontal line) does not exceed 0.07 mm in either cases, the bias was 
found to be statistically different from zero (p < 0.05 – see also Table 2). 

The regression and Bland-Altman analyses for all the computerized 
methods against A1 CIMT measurements are reported in Fig. 4 and Fig. 5 
respectively. Briefly, considering the regression analysis, the comput­
erized methods can be divided into three categories based on the 
Spearman correlation coefficient, ρ, as follows:  

• ρ ≥0.8: CREATISFR (ρ = 0.824) and POLITOUNet
IT (ρ = 0.813)  
• 0.75 < ρ < 0.8: TUMDE (ρ = 0.789), UCYCY (ρ = 0.747), and CNRIT 
(ρ = 0.775)  
• ρ ≤0.75: INESCTECPT (ρ = 0.617) and POLITOSnakes
IT (ρ = 0.187). 

Regarding the Bland-Altman analysis (Fig. 5), we can see how only a 
few methods did not show statistically significant differences for the 
CIMT bias (INESCTECPT, POLITOSnakes

IT and CREATISFR), but two of 
these three methods (INESCTECPT and POLITOSnakes

IT) are also the ones 
that present the highest standard deviation, in accordance with Table 2. 
None of the methods show a visible trend. 

Computers in Biology and Medicine 144 (2022) 105333

Fig. 2. Segmentation results on an example image. In 
each panel, the dotted blue and yellow profiles 
represent the manual A1 segmentations of the LI and 
MA boundaries, respectively. The solid red and green 
profiles represent on the other hand the LI and MA 
boundaries, respectively, of the compared method 
(A1′, A2, or a computerized method). The red and 
green profiles are shown in bold where the individual 
common support is found and where the CIMT bias 
results are computed (i.e., where both the examined 
method and A1 provide a segmentation). The CIMT 
values and CIMT bias results are displayed in yellow 
on each panel. (A) A1; (B) A1’; (C) A2; (D) CNRIT; (E) 
INESCTECPT; (F) TUMDE; (G) UCYCY; (H) POLITOSna­

IT; (L) CREATISFR. 
A1: Manual segmentations of analyst 1; A1’: Manual 
segmentations of analyst 1 traced one month after A1; 
A2: Manual segmentations of analyst 2; CNRIT: 
Method from Consiglio Nazionale delle Ricerche; 
INESCTECPT: INESC Technology and Science; TUMDE: 
Technische Universit¨at München; UCYCY: University 
of Cyprus; POLITOSnakes

kes

IT; (I) POLITOUNet

IT: Politecnico di Torino (dual 
snakes); POLITOUNet

IT: Politecnico di Torino (U-Net); 
CREATISFR: CREATIS lab Universit´e de Lyon.   

3.3. Division by morphology, SNR, and center 

For the in-depth analysis of segmentation results dividing the data­
base by morphology, SNR, and center, the overall common support 
between all ten considered methods (i.e., three manual and seven 
computerized) was first found and all results reported refer to those 
obtained on this overall common support. First of all, 22 images (4.4%) 
had to be discarded because the common support was found to be less 
than 1 mm between all methods (see Supplementary Materials). On the 
remaining 478 images, the LI and MA widths were found to be equal to 
8.85 ± 4.09 mm and 9.02 ± 4.03 mm, respectively. Table 4 shows the 
overall division of the dataset between the various groups that were 
analyzed. The FAMUS simulated images were not included in this table 
since they were simulated to be equally distributed in morphology and 
all with a high SNR. 

3.3.1. Morphology analysis results 
The number of images that were classified by morphology is as fol­
lows: straight (n = 199, 39.8%), inclined up (n = 117, 23.4%), inclined 
down (n = 106, 21.2%), curved up (n = 41, 8.2%), curved down (n = 37, 
7.4%). Fig. 6 illustrates an overall box plot of the CIMT absolute bias 
results for all different methods investigated, when dividing the data­
base by morphology. From the Kruskal-Wallis statistical test, it was 
found that the inclined-down morphology shows a median CIMT abso­
lute bias that is higher than the other geometries (p < 0.001). The 
complete table with all segmentation results (i.e., CIMT bias, CIMT ab­
solute bias, HDMLI, and HDMMA) can be found in the Supplementary 
Materials (Table S6). 

3.3.2. Signal-to-noise analysis results 
The number of images that were classified by SNR were as follows: 

8
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Table 3 
Segmentation bias results CIMTAbsBias (mean ± std) between the manual and the 
automated segmentation methods for all images investigated (n = 500). The 
methods are comparing interpolation, distance metric, and common support 
with respect to expert analyst 1 (A1).  

Method 
CIMTAbsBias (μm) 

PDM - 
interp - 
CS 

PDM – 
no 
interp - 
CS 

PDM – 
interp – 
no CS 

EDM - 
interp 
– CS 

EDM – 
no 
interp - 
CS 

EDM – 
interp – 
no CS 

A1′
160 ±
140 
152 ±
131 
159 ±
142 
160 ±
140 
193 ±
164 
159 ±
145 
A2 
194 ±
177 
179 ±
160 
194 ±
175 
194 ±
178 
427 ±
385 
194 ±
175 
CNRIT [6,11] 
139 ±
119 
134 ±
116 
143 ±
123 
139 ±
118 
202 ±
146 
141 ±
122 
INESCTECPT 

150 ±
258 
146 ±
259 
213 ±
326 
145 ±
245 
203 ±
236 
202 ±
308 
TUMDE [19,44] 
143 ±
118 
132 ±
117 
152 ±
129 
142 ±
118 
114 ± 
95 
152 ±
129 
UCYCY [14] 
139 ±
136 
140 ±
132 
145 ±
139 
139 ±
136 
145 ±
132 
145 ±
138 
POLITOSnakes

[12,43] 

224 ±
178 
222 ±
173 
213 ±
169 
223 ±
177 
238 ±
204 
212 ±
169 
POLITOUNet

IT 
[15] 

IT 
178 ±
120 
189 ±
119 
175 ±
125 
179 ±
120 
114 ± 
95 
175 ±
125 
CREATISFR 

106 ± 
89 
104 ± 
84 
106 ± 
88 
106 ± 
89 
168 ±
135 
105 ± 
88 

[45] 

A1: Manual segmentations of analyst 1; A1’: manual segmentations of analyst 1 
traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: 
Method from Consiglio Nazionale delle Ricerche; INESCTECPT: INESC Tech­
nology and Science; TUMDE: Technische Universit¨at München; UCYCY: Univer­
sity of Cyprus; POLITOSnakes

IT: Politecnico di Torino (dual snakes); 
POLITOUNet

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Uni­
versit´e de Lyon. CIMT: carotid intima-media thickness. HDM: Hausdorff distance 
metric. EDM: Euclidean distance metric. Bolded values indicate best 
performance. 

low SNR (n = 48, 12.00%), average SNR (n = 295, 73.75%), high SNR 
(n = 57, 14.25%). Fig. 7 presents an overall box plot of the CIMT ab­
solute bias results when dividing the database by SNR. According to the 
Kruskal-Wallis statistical test, both manual and computerized operators 
showed no statistical difference in CIMT absolute bias between the Low 
and Average SNR groups (p = 0.31), whereas when comparing the CIMT 
absolute biases in the High SNR class with respect to the rest of the 
dataset, a significant difference is observed (p < 0.001). The complete 
table with all segmentation results (i.e., CIMT bias, CIMT absolute bias, 
HDMLI, and HDMMA) is found in the Supplementary Materials 
(Table S7). 

3.3.3. Acquisition center analysis results 
Finally, the dataset was divided by acquisition center. Fig. 8 shows 
an overall box plot of the CIMT absolute bias results when dividing the 
database in this way. According to the Kruskal-Wallis statistical test, 
when comparing the CIMT absolute bias for all the segmentation 
methods, the dataset from the Torino center shows a significant differ­
ence (p = 0.039) with respect to the rest of the dataset. The complete 
table with all segmentation results (i.e., CIMT bias, CIMT absolute bias, 
HDMLI, and HDMMA) is found in the Supplementary Materials 
(Table S8). 

3.4. Simulation and ground truth results 

When considering the 100 images that were simulated using the 
FAMUS software with a-priori known CIMT values, Figs. 9 and 10 show 
the regression and Bland-Altman analysis, respectively. The Spearman 
correlation coefficients for the manual tracings were equal to 0.721, 
0.703, and 0.349 for A1, A1’ and A2, respectively. The computerized 
methods overall showed a higher correlation than the manual methods 

Computers in Biology and Medicine 144 (2022) 105333

with Spearman correlation coefficients greater than 0.845 in all cases, 
with the exception of POLITOSnakes

IT (ρ = 0.453). The Bland-Altman 
plots demonstrate how the majority of the computerized methods pre­
sent much better limits of agreement with the a-priori known CIMT 
values, showing a smaller standard deviation of the obtained biases. The 
complete table with all segmentation results (i.e., CIMT bias, CIMT ab­
solute bias, HDMLI, and HDMMA) is found in the Supplementary Mate­
rials (Table S9). 

4. Discussion 

4.1. Study findings on analyzed computerized methods 

4.1.1. Inter-/Intra-analyst variability compared to computerized methods 
This study demonstrated that CIMT measurement variability is lower 
between computerized segmentations than skilled analysts’ manual 
segmentations. The inter- and intra-analyst reproducibility of manual 
CIMT measurements often depends on analyst effort and concentration, 
representing an obstacle especially when considering large databases 
and cohort studies. In fact, the computerized methods systematically 
showed comparable and often better CIMT bias results than the inter- 
and intra-analyst variability. Hence, the results presented here are very 
promising for computerized methods, showing how they can be an 
important asset for CIMT measurement and suggesting that the 
computerized methods’ measurements are as accurate as the measure­
ment obtained using a gold standard skilled analyst’s manual segmen­
tation. Importantly, when considering both the comparison with the 
manual A1 profiles and with the a-priori known simulated images, the 
majority of the computerized methods demonstrated better results 
specifically in terms of robustness when compared to the manual seg­
mentations, showing lower standard deviations of the CIMT bias dis­
tribution and hence better limits of agreement. This can be considered 
the real added value of computerized methods, where a potential fixed 
bias can be theoretically corrected but the distribution of the bias cannot 
be corrected. 

4.1.2. Computerized methods comparison 
When comparing the computerized methods between each other, it 
can be observed how the deep learning-based CREATISFR method 
showed promising results on the entire dataset on all morphologies and 
SNR values, with a slight reduction in performance for the simulated 
images when compared with the a-priori known CIMT values. However, 
the other methods based on traditional image processing methods, in 
particular the TUMDE, CNRIT, and UCYCY methods, also demonstrated 
good performances. In fact, they typically presented slightly higher 
CIMT bias values when compared to CREATISFR, but also showed lower 
values when compared with the a-priori known CIMT values on the 
simulated images. The INESCTECPT method was unable to process a 
large number of images and also tended to show a lower robustness 
when compared to the others, presenting a higher standard deviation of 
the CIMT bias distribution. The POLITOUNet

IT method showed typically 
robust results but was generally affected by a fixed bias, tending to 
overestimate the CIMT value, and was sensitive to carotid geometry. 
Finally, the POLITOSnakes

IT method showed the highest absolute CIMT 
value, was sensitive to carotid geometry and had difficulty segmenting 
the simulated images. 

When considering the FAMUS simulated images and comparing the 
a-priori known CIMT results of the simulated images with the manual 
and computerized methods, a first observation is that the INESCTECPT 
method was unable to process 70% of the images, which explains the 
obviously lower number of points in both Figs. 9 and 10 for this method. 
Interestingly, all computerized methods showed a higher correlation 
than the manual methods except for the POLITOSnakes

IT algorithm. 
Moreover, by observing the Bland-Altman plots we can see that four 
computerized methods presented a lower average CIMT bias (solid 
horizontal line on Bland-Altman plots) than the manual methods: CNRIT, 

9
```

[EXTRACTION_LIMITATION: Table S7 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table S8 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Method | CIMTAbsBias (μm) |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | PDM - PDM – | PDM – | EDM - | EDM – | EDM – |
|  | interp - no | interp – | interp | no | interp – |
|  | CS interp - | no CS | – CS | interp - | no CS |
|  | CS |  |  | CS |  |
| A1′ | 160 ± 152 ± | 159 ± | 160 ± | 193 ± | 159 ± |
|  | 140 131 | 142 | 140 | 164 | 145 |
| A2 | 194 ± 179 ± | 194 ± | 194 ± | 427 ± | 194 ± |
|  | 177 160 | 175 | 178 | 385 | 175 |
| CNRIT [6,11] | 139 ± 134 ± | 143 ± | 139 ± | 202 ± | 141 ± |
|  | 119 116 | 123 | 118 | 146 | 122 |
| INESCTECPT<br>[12,43]<br>TUMDE [19,44] | 150 ± 146 ±<br>258 259<br>143 ± 132 ±<br>118 117 | 213 ±<br>326<br>152 ±<br>129 | 145 ±<br>245<br>142 ±<br>118 | 203 ±<br>236<br>114 ±<br>95 | 202 ±<br>308<br>152 ±<br>129 |
| UCYCY [14] | 139 ± 140 ± | 145 ± | 139 ± | 145 ± | 145 ± |
| POLITOSnakes<br>IT<br>[15]<br>POLITOUNet<br>IT | 136 132<br>224 ± 222 ±<br>178 173<br>178 ± 189 ± | 139<br>213 ±<br>169<br>175 ± | 136<br>223 ±<br>177<br>179 ± | 132<br>238 ±<br>204<br>114 ± | 138<br>212 ±<br>169<br>175 ± |
|  | 120 119 | 125 | 120 | 95 | 125 |
| CREATISFR | 106 ± 104 ± | 106 ± | 106 ± | 168 ± | 105 ± |
| [45] | 89 84 | 88 | 89 | 135 | 88 |

## PDF Page 010

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

INESCTECPT, TUMDE, and UCYIT. The other three methods showed a 
rather large fixed bias: the POLITOUNet

IT and CREATISFR methods both 
tended to overestimate the CIMT, whereas the POLITOSnakes

IT method 
underestimated it. It is interesting how both deep learning methods 
presented an important bias – this could be due to two factors: first, these 
methods were trained to mimic the reference annotation from A1, and 
therefore their results correlate well with A1 who, in turn, is approxi­
mately as far away from the a-priori ground truth values as these CNN- 
based methods; second, this bias could also be partially due to the fact 
that the simulated images are still rather visually different when 
compared to the clinical images which were much more represented, 
hence limiting how much the network can learn about the simulated 
images during the training phase. Another interesting observation from 
Fig. 10 is how the majority of the computerized methods present much 
better limits of agreement with the a-priori known CIMT values, 
showing a smaller standard deviation of the obtained biases (i.e., the 
dashed horizontal lines enclose a smaller range of bias values). In fact, 
only the POLITOSnakes

IT method shows a 95% confidence interval larger 
than the A1, A1’ and A2 manual methods. 

Moreover, the segmentation errors found in this study, and particu­
larly by the CREATISFR method (CIMTbias = 4 ± 138 μm, correlation 
coefficient = 0.82), are comparable with or better than computerized 
techniques found in literature that have been employed on other data­
bases. More specifically, in the study by del Mar Vila et al. [25], the 
CIMT estimation showed a correlation coefficient of 0.81, and a CIMT 
mean bias of 20 μm when employing a DenseNet for segmentation. 
Furthermore, in Biswas et al. [30] a CIMT error was found equal to 94 ±
64 μm with a two-stage deep learning technique on 250 images. 

Computers in Biology and Medicine 144 (2022) 105333

Fig. 3. Intra- (top row) and inter- (bottom row) an­
alyst variability analysis for all manual CIMT seg­
mentation measurements (n = 500) performed in this 
study. First column: correlation analysis. Second col­
umn: Bland-Altman analysis. 
A1: Manual segmentations of analyst 1; A1’: Manual 
segmentations of analyst 1 traced one month after A1; 
A2: Manual segmentations of analyst 2; n: Number of 
images; SSE: Sum of squared errors; rho: Spearman 
correlation rho value; SD: Standard deviation of the 
segmentation 
measurements 
differences; 
RPC: 
Reproducibility coefficient (1.96 × SD).   

4.2. Considerations and recommendations 

A main goal of this study is to not only compare the seven comput­
erized methods, but also provide considerations and recommendations 
for the research community together with an open dataset and seg­
mentation results, in the hopes that they can in the future lead to solid 
validation guidelines for CIMT computerized methods. 

4.2.1. Image acquisition settings, CIMT measurement, and results 
presentation 

4.2.1.1. Image acquisition settings. As can be observed in Fig. 1, the 
images contained in this database vary greatly among each other. This 
can be due to the different imaging settings and presets and/or to po­
tential filters (e.g., despeckling filters) that were applied on the image 
before being exported. Fig. 8 shows the CIMT absolute bias results of the 
considered methods compared to the gold standard manual segmenta­
tion A1 when dividing the database by centers. From this figure it can be 
observed that the Torino, Italy center presents the highest absolute CIMT 
bias for the manual methods, showing how it may present some features 
that make a manual segmentation more difficult. In fact, comparing the 
absolute bias for all the operators from the Torino dataset to the rest of 
the dataset using two classes, shows a significant difference (p = 0.039). 
However, it must be noted that with this division interactions between 
Center and Morphology, and Center and SNR also showed a strong 
significant difference (p < 0.001). In fact, as will be discussed in a 
further section, this difference may also be due mainly to the large 
amount of inclined-down images within the Torino center dataset, as 

10
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Fig. 4. CIMT regression and correlation analysis of the computerized techniques compared to the manual A1 segmentations (n = 500). 
A1: Manual segmentations of analyst 1; CNRIT: Method from Consiglio Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische 
Universit¨at München; UCYCY: University of Cyprus; POLITOSnakes

IT: Politecnico di Torino (U-Net); CREATISFR: 
CREATIS lab Universit´e de Lyon. n: Number of images; SSE: Sum of squared errors; rho: Spearman rho value. 

IT: Politecnico di Torino (dual snakes); POLITOUNet

Fig. 5. CIMT Bland-Altman analysis of the computerized segmentation techniques compared to the manual A1 segmentations. A1: Manual segmentations of analyst 
1; CNRIT: Method from Consiglio Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: Uni­
versity of Cyprus; POLITOSnakes

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon; SD: 
Standard deviation of the differences; RPC: Reproducibility coefficient (1.96 × SD). 

IT: Politecnico di Torino (dual snakes); POLITOUNet

11
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Table 4 
Division of the dataset between groups that were analyzed (center, SNR, morphology).     

Morphology 

Center   
Curved down 
Curved up 
Inclined down 
Inclined up 
Straight 

Munich 
SNR 
Average SNR 
4 
4 
15 
25 
17 
High SNR 
0 
0 
0 
0 
0 
Low SNR 
2 
4 
9 
12 
8 
Pisa 
Average SNR 
2 
2 
13 
9 
60 
High SNR 
0 
1 
0 
0 
2 
Low SNR 
0 
0 
1 
1 
9 
Porto 
Average SNR 
6 
1 
6 
18 
26 
High SNR 
3 
1 
4 
10 
24 
Low SNR 
0 
0 
0 
1 
0 
Torino 
Average SNR 
6 
3 
34 
15 
29 
High SNR 
1 
1 
4 
5 
1 
Low SNR 
0 
0 
0 
1 
0 

SNR: Signal to noise ratio. 

Fig. 6. Box plot of the absolute CIMT biases compared to the expert analyst A1 segmentations when dividing the database by carotid morphology. A1’: Manual 
segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; A1: Manual segmentations of analyst 1; CNRIT: Method from Consiglio 
Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; POLITOSnakes

IT: 
Politecnico di Torino (dual snakes); POLITOUNet

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon. 

can be seen in Table 4. To further demonstrate this, when considering all 
the centers (i.e., using 5 different classes (Munich, Pisa, Porto, Torino, 
FAMUS)), comparing the absolute bias does not show any statistically 
significant difference (p = 0.21). Hence, all methods generally present 
similar performances when dividing the dataset by center. The biggest 
difference can be observed for the POLITOSnakes

IT method that shows a 
high median absolute CIMT bias for the simulated images. When 
considering the in-vivo images, it can be therefore concluded that the 
basic image acquisition settings (e.g., TGC, filters) do not play a signif­
icant role in the computerized methods’ performance results. 

4.2.1.2. CIMT 
measurement. An 
often-overlooked 
issue 
when 
comparing methods for CIMT measurement is how the actual 

measurements are obtained, whether comparing a manual segmentation 
with a computerized segmentation or comparing two computerized 
segmentations. Hence, it is important to determine whether the mea­
surements are obtained on the same section of the CCA (i.e., is a common 
support used), if the segmentation profiles are interpolated, and what 
distance metric is used to compute the distance between the LI and MA 
profiles. Our analysis of this issue is reported in Table 3, where we can 
see that if interpolation is used, there is not a noticeable difference be­
tween the polyline distance and the Euclidean distance. On the other 
hand, if interpolation is not used, the PDM values are comparable be­
tween each other whereas the Euclidean distance presents a noticeable 
difference, especially with the profiles that did not present a point for 
each column (i.e., A1′, A2, CNRIT, UCYCY, INESCTECPT). When no 

12
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

|  |  |  | Morphology |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Center |  |  | Curved down | Curved up | Inclined down | Inclined up | Straight |
| Munich | SNR | Average SNR | 4 | 4 | 15 | 25 | 17 |
|  |  | High SNR | 0 | 0 | 0 | 0 | 0 |
|  |  | Low SNR | 2 | 4 | 9 | 12 | 8 |
| Pisa |  | Average SNR | 2 | 2 | 13 | 9 | 60 |
|  |  | High SNR | 0 | 1 | 0 | 0 | 2 |
|  |  | Low SNR | 0 | 0 | 1 | 1 | 9 |
| Porto |  | Average SNR | 6 | 1 | 6 | 18 | 26 |
|  |  | High SNR | 3 | 1 | 4 | 10 | 24 |
|  |  | Low SNR | 0 | 0 | 0 | 1 | 0 |
| Torino |  | Average SNR | 6 | 3 | 34 | 15 | 29 |
|  |  | High SNR | 1 | 1 | 4 | 5 | 1 |
|  |  | Low SNR | 0 | 0 | 0 | 1 | 0 |

## PDF Page 013

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Fig. 7. Box plots of the absolute CIMT biases compared to the expert analyst A1 segmentations when dividing the database by signal to noise (SNR). A1: Manual 
segmentations of analyst 1; A1’: Manual segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: Method from Consiglio 
Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; POLITOSnakes

IT: 
Politecnico di Torino (dual snakes); POLITOUNet

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon. 

common support is used, it is possible to see how the absolute CIMT bias 
values can differ greatly for some methods, and not as much for others. 
This is mainly due to the fact that some computerized methods try to 
segment on a portion of the carotid artery that is as large as possible, 
whereas others are guided by an operator and so may be limited to only 
a certain portion. It is not a goal of this study to determine if it is always 
necessary to interpolate the segmentation profiles or which distance 
metric is ideal for CIMT measurement [33], but from these results we 
can underline some important considerations on how to compute the 
CIMT: it is recommended to measure the CIMT on the same portion of 
the CCA (i.e., use a common support), and to ensure consistency when 
comparing CIMT measurements between each other (e.g., a CIMT 
measurement obtained with the polyline distance with interpolated 
profiles should not be compared with a CIMT obtained with the 
Euclidean distance with non-interpolated profiles, etc.). 

4.2.1.3. CIMT measurement results presentation. Another often over­
looked issue is how to present the results of the obtained CIMT values. 
The CIMT bias is often reported along with a statistical test (typically a 
paired Student’s t-test or paired Wilcoxon test) to determine if there is a 
statistically significant difference between the gold standard CIMT 
values (i.e., obtained with a manual segmentation) and the proposed 
computerized method’s CIMT values. What can be observed from 
Table 2 is how the Wilcoxon test is actually not very representative of 
the segmentation results, which can be inferred from the definition of 
the statistical test. In fact, the paired Wilcoxon test determines if the 
distribution of the difference can be determined as equal to zero, but 
gives no information on how wide the distribution is and does not take 
into account the standard deviation of the distribution. Hence, some 
methods do not produce a statistically significant difference when 
computing the paired Wilcoxon test (e.g., the POLITOSnakes

IT method) as 

they equally overestimate and underestimate the CIMT measurement. 
This underlines the importance of taking into consideration the standard 
deviation of the bias distribution. It is therefore recommended to not 
only compute the CIMT bias but also the absolute CIMT bias, to facilitate 
a quick interpretation of the segmentation results. 

4.2.2. Database division by morphology and SNR 

4.2.2.1. Carotid morphology analysis. When dividing the database by 
morphology (Fig. 6), many interesting observations can be done. First of 
all, when analyzing only the manual segmentations, we can see how in 
general the images representing the carotid artery as straight across the 
image are those that present the lowest median CIMT absolute bias, yet 
it also presents the most outliers shown as black circles above the 
whiskers. The morphologies that presented the most spread out distri­
butions are the inclined-up/down and the curved-down morphologies, 
showing how these morphologies may be the most difficult ones for 
operators to manually segment. When moving on to observe the box 
plots also of the computerized methods, it is interesting how at least one 
(and often more than one) computerized method always showed a lower 
median CIMT absolute bias than both of the manual segmentations. In 
particular, the CREATISFR method showed overall good performances 
on all of the considered morphologies, presenting the lowest median 
value in all cases except for the inclined-down geometry, where it is 
slightly higher, yet still very close, to the CNRIT and INESCTECPT 
methods. Overall, the inclined-down morphology shows a median CIMT 
absolute bias that is higher than the other geometries (p < 0.001), 
illustrating how the computerized methods tended to all have a more 
difficult time correctly segmenting these images. In fact, for five out of 
the seven computerized methods, the inclined-down geometry is the one 
that shows the highest median absolute CIMT bias. The two exceptions 

13
```

## PDF Page 014

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Fig. 8. Box plots of the absolute CIMT biases compared to the expert analyst A1 segmentations when dividing the database by centers. A1: Manual segmentations of 
analyst 1; A1’: Manual segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: Method from Consiglio Nazionale delle 
Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; POLITOSnakes

IT: Politecnico di Torino 
(dual snakes); POLITOUNet

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon. 

are POLITOSnakes

IT and POLITOUNet

IT which, unlike the other comput­
erized methods, show a clear difference in performance when dividing 
the database by geometry (p < 0.001). In particular, both methods show 
much higher absolute CIMT biases with the inclined-up morphology, 
whereas the POLITOSnakes

IT method also has a more difficult time seg­
menting images where the carotid artery is presented with a curved- 
down geometry. After a visual analysis, the higher CIMT absolute 
error in the inclined-down images is mainly due to two reasons. First, in 
a number of images, the IMC is clearly visible only on a limited section of 
the image, and the manual operator extrapolated where the LI and MA 
boundaries should be located. In these cases, the computerized methods 
typically underestimated the final CIMT. Second, in some cases the 
manual segmentations that were considered as gold standard were 
erroneous, and the computerized methods actually followed the visual 
boundaries in a more accurate manner than the manual segmentation. 
Hence, it can be recommended to include a large proportion of non- 
straight arteries in the training dataset for deep learning methods. For 
traditional image processing techniques, it is recommended to allow any 
potential models to differ from straight ones up to a realistic limit and to 
be sure to not include any heuristic rules that may be mainly valid for 
straight arteries within the ultrasound image. 

4.2.2.2. Image signal to noise ratio analysis. When dividing the database 
by signal to noise ratio (Fig. 7), a first observation is how the Average 
SNR group is the one that presents the most outliers, which are defined 
as absolute CIMT bias values that are more than 1.5 × IQR times further 
away from the 3rd quartile. This is most likely due to the high number of 
images included in this class. So, while the median CIMT absolute bias is 
not necessarily the highest for this group, it is the one that presents both 
the highest number of outliers for manual and for computerized 
methods. A reduction in SNR does not have a visible impact on the CIMT 

bias, since the box plots are similar in terms of median and IQR range 
between the Low and Average SNR groups and the KW test did not show 
any statistically significant differences (p = 0.31). In the High SNR 
group, we find the lowest median CIMT absolute bias for all the 
computerized methods and A2, with A1’ also showing a median com­
parable to its lowest. Moreover, a general reduction in the IQR range can 
be observed for the High SNR group. Overall, it can be observed that all 
methods, both manual and computerized, show the largest absolute 
CIMT bias range in the Low and Average SNR classes (i.e., each method 
shows the highest bias for an image classified as having a low SNR). Both 
the CIMT absolute bias median and the IQR tend to decrease when the 
SNR increases and comparing the absolute biases in the High SNR class 
with respect to the rest of the dataset shows a significant difference (p <
0.001), supporting this observation. Hence, as can be expected, it is 
recommended to limit the noise within the lumen as much as possible 
when acquiring ultrasound carotid artery images that will be analyzed 
by computerized methods. 

4.2.3. Inclusion of in-silico data 
The inclusion of the in-silico FAMUS images in this study provided an 
important analysis, especially considering the deep learning methods. In 
fact, it underlined the importance of the data that is used as ground truth 
for training deep neural networks, as the trained model is then “biased” 
to that data. This can be especially noticed with the CREATISFR algo­
rithm which provided very good segmentation results when compared to 
the manual A1 segmentations which were used for training and vali­
dating the networks, but showed a higher fixed bias for the in-silico 
simulated images. As deep learning methods have become and will 
continue to be the state-of-the-art for medical image analysis, it is 
therefore recommended to also include some data where the a-priori 
ground truth is known in order to evaluate this issue. 

14
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Fig. 9. CIMT correlation analysis for all the cIMT segmentation methods investigated in this study compared to the a-priori known FAMUS simulated image values. 
A1: Manual segmentations of analyst 1; A1’: Manual segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: Method 
from Consiglio Nazionale delle Ricerche; INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; 
POLITOSnakes

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon; n: Number of images; 
SSE: Sum of squared errors; rho: Spearman rho value. 

IT: Politecnico di Torino (dual snakes); POLITOUNet

15
```

## PDF Page 016

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

Computers in Biology and Medicine 144 (2022) 105333

Fig. 10. CIMT Bland-Altman analysis of the all methods compared to the FAMUS a-priori known simulated image values. A1: Manual segmentations of analyst 1; 
A1’: Manual segmentations of analyst 1 traced one month after A1; A2: Manual segmentations of analyst 2; CNRIT: Method from Consiglio Nazionale delle Ricerche; 
INESCTECPT: INESC Technology and Science; TUMDE: Technische Universit¨at München; UCYCY: University of Cyprus; POLITOSnakes

IT: Politecnico di Torino (dual 
snakes); POLITOUNet

IT: Politecnico di Torino (U-Net); CREATISFR: CREATIS lab Universit´e de Lyon; SD: standard deviation of the differences; RPC: reproducibility 
coefficient (1.96 × SD). 

5. Conclusions 

In this study, we presented an open database of 500 carotid ultra­
sound images acquired at four different centers and including simulated 
images with a-priori known CIMT values and LI/MA locations. Three 
manual segmentations and seven different computerized methods were 
employed to segment the LI and MA boundaries, including two deep 
learning-based methods. The segmentation results were analyzed in- 
depth, through an inter- and intra-analyst variability study, and the 
comparison between the CIMT values obtained using computerized 
methods and an expert analyst manual segmentation. 

After publishing an in-depth study comparing five different 
computerized CIMT measurement methods on a common large clinical 
database where we found that the CIMT measurements obtained with a 
skilled analyst’s segmentation and the computerized segmentations 
were comparable in numerous clinical aspects, here the same con­
sortium came together to provide a further technical analysis on 
computerized methods for CIMT measurement. Importantly, the present 
study provides a first-of-its-kind analysis on technical considerations, 
analyzing the performances based on morphology, signal to noise ratio, 
and the imaging system used to acquire images. We underline the 
importance of standardizing computerized CIMT measurements, both 
when 
comparing 
with 
manual 
segmentations 
and 
between 

computerized methods. Future aspects will aim for the development of 
explainable and reliable deep-learning methods, with a particular focus 
on the inclusion of in-silico data where the a-priori ground truth is 
known. The entire database used in this study (500 images, division by 
morphology and SNR, manual tracings and segmentation contours from 
all compared computerized methods) has been made publicly available 
for the community. It is the authors intention to facilitate future studies 
by different research groups by providing a large annotated data set, 
encouraging an open comparison and technical analysis. 

Declaration of competing interest 

Dr. Faita and Dr. Bianchini are both co-founders of Quipu Srl, Pisa, 
Italy, a spin-off company of the Italian National Research Council and 
the University of Pisa. 

Dr. Ghiadoni reports other from Quipu srl, outside the submitted 
work; Dr. Campilho, Dr. Carvalho and Dr. Rouco report ECHOCAD 
CAROTID (IGAC software registration 185/2918). 

Acknowledgments 

This work was performed within the framework of the LABEX 
PRIMES (ANR-11-LABX-0063) of Universit´e de Lyon, within the 

16
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

program “Investissements d’Avenir” (ANR-11-IDEX-0007) operated by 
the French National Research Agency (ANR); LABEX PRIMES provides 
N. Lain´e’s doctoral grant. 

Appendix A. Supplementary data 

Supplementary data to this article can be found online at https://doi. 
org/10.1016/j.compbiomed.2022.105333. 

References 

[1] J.H. Stein, C.E. Korcarz, R.T. Hurst, E. Lonn, C.B. Kendall, E.R. Mohler, et al., Use of 

carotid ultrasound to identify subclinical vascular disease and evaluate 
cardiovascular disease risk: a consensus statement from the American society of 
echocardiography carotid intima-media thickness task force endorsed by the 
society for vascular, J. Am. Soc. Echocardiogr. 21 (2008) 93–111, https://doi.org/ 
10.1016/j.echo.2007.11.011. 
[2] U. Kutbay, F. Hardalaç, M. Akbulut, Ü. Akaslan, S. Serhatlıo˘glu, A computer-aided 

diagnosis system for measuring carotid artery Intima-Media Thickness (IMT) using 
quaternion vectors, J. Med. Syst. 40 (2016) 149, https://doi.org/10.1007/s10916- 
016-0507-4. 
[3] M.W. Lorenz, L. Gao, K. Ziegelbauer, G.D. Norata, J.P. Empana, I. Schmidtmann, et 

al., Predictive value for cardiovascular events of common carotid intima media 
thickness and its rate of change in individuals at high cardiovascular risk – results 
from the PROG-IMT collaboration, PLoS One 13 (2018), e0191172, https://doi. 
org/10.1371/journal.pone.0191172. 
[4] M. Plichart, D.S. Celermajer, M. Zureik, C. Helmer, X. Jouven, K. Ritchie, et al., 

Carotid intima-media thickness in plaque-free site, carotid plaques and coronary 
heart disease risk prediction in older adults. The Three-City Study, Atherosclerosis 
219 (2011) 917–924, https://doi.org/10.1016/j.atherosclerosis.2011.09.024. 
[5] K. Potter, C.J. Reed, D.J. Green, G.J. Hankey, L.F. Arnolda, Ultrasound settings 

significantly alter arterial lumen and wall thickness measurements, Cardiovasc. 
Ultrasound 6 (2008) 6, https://doi.org/10.1186/1476-7120-6-6. 
[6] E. Bianchini, C. Giannarelli, R. Maria Bruno, S. Armenia, L. Landini, F. Faita, et al., 

Functional and structural alterations of large arteries: methodological issues, Curr. 
Pharmaceut. Des. 19 (2013) 2390–2400, https://doi.org/10.2174/ 
1381612811319130007. 
[7] K.M. Meiburger, U.R. Acharya, F. Molinari, Automated localization and 

segmentation techniques for B-mode ultrasound images: a review, Comput. Biol. 
Med. 92 (2018) 210–235, https://doi.org/10.1016/j.compbiomed.2017.11.018. 
[8] P. Touboul, M. Hennerici, S. Meairs, H. Adams, Mannheim carotid intima-media 

thickness and plaque consensus (2004–2006–2011), Cerebrovasc. Dis. 34 (2012) 
290–296. 
[9] C.P. Loizou, A review of ultrasound common carotid artery image and video 

segmentation techniques, Med. Biol. Eng. Comput. 52 (2014) 1073–1093, https:// 
doi.org/10.1007/s11517-014-1203-5. 
[10] F. Molinari, K.M. Meiburger, L. Saba, U.R. Acharya, G. Ledda, G. Zeng, et al., 

Ultrasound IMT measurement on a multi-ethnic and multi-institutional database: 
our review and experience using four fully automated and one semi-automated 
methods, Comput. Methods Progr. Biomed. 108 (2012) 946–960, https://doi.org/ 
10.1016/j.cmpb.2012.05.008. 
[11] F. Faita, V. Gemignani, E. Bianchini, C. Giannarelli, L. Ghiadoni, M. Demi, Real- 

time measurement system for evaluation of the carotid intima-media thickness 
with a robust edge operator, J. Ultrasound Med. 27 (2008) 1353–1361, https://doi. 
org/10.7863/jum.2008.27.9.1353. 
[12] R. Rocha, J. Silva, A. Campilho, Automatic segmentation of carotid B-mode images 

using fuzzy classification, Med. Biol. Eng. Comput. 50 (2012) 533–545, https://doi. 
org/10.1007/s11517-012-0883-y. 
[13] F. Molinari, U. Rajendra Acharya, G. Zeng, K.M. Meiburger, J.S. Suri, Completely 

automated robust edge snapper for carotid ultrasound IMT measurement on a 
multi-institutional database of 300 images, Med. Biol. Eng. Comput. 49 (2011) 
935–945, https://doi.org/10.1007/s11517-011-0781-8. 
[14] C.P. Loizou, C.S. Pattichis, M. Pantziaris, T. Tyllis, A. Nicolaides, Snakes based 

segmentation of the common carotid artery intima media, Med. Biol. Eng. Comput. 
45 (2007) 35–49, https://doi.org/10.1007/s11517-006-0140-3. 
[15] F. Molinari, K.M. Meiburger, L. Saba, G. Zeng, U.R. Acharya, M. Ledda, et al., Fully 

automated dual-snake formulation for carotid intima-media thickness 
measurement. A new approach, J. Ultrasound Med. 31 (2012) 1123–1136, https:// 
doi.org/10.7863/jum.2012.31.7.1123. 
[16] R. Rocha, A. Campilho, J. Silva, E. Azevedo, R. Santos, Segmentation of the carotid 

intima-media region in B-Mode ultrasound images, Image Vis Comput. 28 (2010) 
614–625, https://doi.org/10.1016/j.imavis.2009.09.017. 
[17] D.E. Ilea, C. Duffy, L. Kavanagh, A. Stanton, P.F. Whelan, Fully automated 

segmentation and tracking of the intima media thickness in ultrasound video 
sequences of the common carotid artery, IEEE Trans. Ultrason. Ferroelectrics Freq. 
Control 60 (2013), https://doi.org/10.1109/TUFFC.2013.2547. 
[18] R.-M. Mench´on-Lara, M.-C. Bastida-Jumilla, J. Morales-S´anchez, J.-L. Sancho- 

G´omez, Automatic detection of the intima-media thickness in ultrasound images of 
the common carotid artery using neural networks, Med. Biol. Eng. Comput. 52 
(2014) 169–181, https://doi.org/10.1007/s11517-013-1128-4. 
[19] G. Zahnd, K. Kapellas, M. van Hattem, A. van Dijk, A. S´erusclat, P. Moulin, et al., 

A fully-automatic method to segment the carotid artery layers in ultrasound 
imaging: application to quantify the compression-decompression pattern of the 

Computers in Biology and Medicine 144 (2022) 105333

intima-media complex during the cardiac cycle, Ultrasound Med. Biol. 43 (2017) 
239–257, https://doi.org/10.1016/J.ULTRASMEDBIO.2016.08.016. 
[20] M. Hassan, A. Chaudhry, A. Khan, M.A. Iftikhar, Robust information gain based 

fuzzy c-means clustering and classification of carotid artery ultrasound images, 
Comput. Methods Progr. Biomed. 113 (2014) 593–609, https://doi.org/10.1016/j. 
cmpb.2013.10.012. 
[21] R.-M. Mench´on-Lara, J.-L. Sancho-G´omez, Fully automatic segmentation of 

ultrasound common carotid artery images based on machine learning, 
Neurocomputing 151 (2015) 161–167, https://doi.org/10.1016/J. 
NEUCOM.2014.09.066. 
[22] R. Zhou, A. Fenster, Y. Xia, J.D. Spence, M. Ding, Deep learning-based carotid 

media-adventitia and lumen-intima boundary segmentation from three- 
dimensional ultrasound images, Med. Phys. 46 (2019) 3180–3193, https://doi.org/ 
10.1002/mp.13581. 
[23] S. Savas¸, N. Topalo˘glu, ¨O. Kazcı, P.N. Kos¸ar, Classification of carotid artery intima 

media thickness ultrasound images with deep learning, J. Med. Syst. 43 (2019) 
273, https://doi.org/10.1007/s10916-019-1406-2. 
[24] M. Biswas, V. Kuppili, T. Araki, D.R. Edla, E.C. Godia, L. Saba, et al., Deep learning 

strategy for accurate carotid intima-media thickness measurement: an ultrasound 
study on Japanese diabetic cohort, Comput. Biol. Med. 98 (2018) 100–117, 
https://doi.org/10.1016/j.compbiomed.2018.05.014. 
[25] M. del M. Vila, B. Remeseiro, M. Grau, R. Elosua, `A. Betriu, E. Fernandez-Giraldez, 

et al., Semantic segmentation with DenseNets for carotid artery ultrasound plaque 
segmentation and CIMT estimation, Artif. Intell. Med. 103 (2020), 101784, 
https://doi.org/10.1016/j.artmed.2019.101784. 
[26] P.K. Jain, N. Sharma, L. Saba, K.I. Paraskevas, M.K. Kalra, A. Johri, et al., Unseen 

artificial intelligence—deep learning paradigm for segmentation of low 
atherosclerotic plaque in carotid ultrasound: a multicenter cardiovascular study, 
Diagnostics 11 (2021) 2257, https://doi.org/10.3390/DIAGNOSTICS11122257, 
2021;11:2257. 
[27] P.K. Jain, N. Sharma, A.A. Giannopoulos, L. Saba, A. Nicolaides, J.S. Suri, Hybrid 

deep learning segmentation models for atherosclerotic plaque in internal carotid 
artery B-mode ultrasound, Comput. Biol. Med. 136 (2021), 104721, https://doi. 
org/10.1016/J.COMPBIOMED.2021.104721. 
[28] P.K. Jain, N. Sharma, L. Saba, K.I. Paraskevas, M.K. Kalra, A. Johri, et al., 

Automated deep learning-based paradigm for high-risk plaque detection in B-mode 
common carotid ultrasound scans: an asymptomatic Japanese cohort study, Int. 
Angiol. (2021), https://doi.org/10.23736/S0392-9590.21.04771-4. 
[29] M. Biswas, L. Saba, T. Omerzu, A.M. Johri, N.N. Khanna, K. Viskovic, et al., 

A review on joint carotid intima-media thickness and plaque area measurement in 
ultrasound for cardiovascular/stroke risk monitoring: artificial intelligence 
framework, J. Digit. Imag. 34 (2021) 581–604, https://doi.org/10.1007/s10278- 
021-00461-2. 
[30] M. Biswas, L. Saba, S. Chakrabartty, N.N. Khanna, H. Song, H.S. Suri, et al., Two- 

stage artificial intelligence model for jointly measurement of atherosclerotic wall 
thickness and plaque burden in carotid ultrasound: a screening tool for 
cardiovascular/stroke risk assessment, Comput. Biol. Med. 123 (2020), 103847, 
https://doi.org/10.1016/j.compbiomed.2020.103847. 
[31] Z. Zhou, J. Shin, R. Feng, R.T. Hurst, C.B. Kendall, J. Liang, Integrating active 

learning and transfer learning for carotid intima-media thickness video 
interpretation, J. Digit. Imag. 32 (2019) 290–299, https://doi.org/10.1007/ 
s10278-018-0143-2. 
[32] L. Saba, A. Jamthikar, D. Gupta, N.N. Khanna, K. Viskovic, H.S. Suri, et al., Global 

perspective on carotid intima-media thickness and plaque: should the current 
measurement guidelines be revisited? Int. Angiol. 38 (2019) 451–465, https://doi. 
org/10.23736/S0392-9590.19.04267-6. 
[33] L. Saba, F. Molinari, K.M. Meiburger, M. Piga, G. Zeng, U. Rajendra Achraya, et al., 

What is the correct distance measurement metric when measuring carotid 
ultrasound intima-media thickness automatically? Int. Angiol. (2012) 31. 
[34] K.M. Meiburger, G. Zahnd, F. Faita, C.P. Loizou, C. Carvalho, D.A. Steinman, et al., 

Carotid ultrasound boundary study (CUBS): an open multicenter analysis of 
computerized intima–media thickness measurement systems and their clinical 
impact, Ultrasound Med. Biol. 47 (2021) 2442–2455, https://doi.org/10.1016/j. 
ultrasmedbio.2021.03.022. 
[35] L. Aguilar, R.S.C. Cobbold, D. Steinman, Fast and mechanistic ultrasound 

simulation using a point source/receiver approach, Ultrason Ferroelectr Freq 
Control IEEE Trans 60 (2013) 2335–2346, https://doi.org/10.1109/ 
TUFFC.2013.6644737. 
[36] L. Aguilar, J. Wong, D.A. Steinman, R.S.C. Cobbold, FAMUS II: a fast and 

mechanistic ultrasound simulator using an impulse response approach, IEEE Trans. 
Ultrason. Ferroelectrics Freq. Control 64 (2017) 362–373, https://doi.org/ 
10.1109/TUFFC.2016.2632706. 
[37] R.M. Bruno, G. Cartoni, F. Stea, S. Armenia, E. Bianchini, S. Buralli, et al., Carotid 

and aortic stiffness in essential hypertension and their relation with target organ 
damage: the CATOD study, J. Hypertens. 35 (2017) 310–318, https://doi.org/ 
10.1097/HJH.0000000000001167. 
[38] R.M. Bruno, F. Stea, R. Sicari, L. Ghiadoni, S. Taddei, A. Ungar, et al., Vascular 

function is improved after an environmental enrichment program, Hypertension 71 
(2018) 1218–1225, https://doi.org/10.1161/HYPERTENSIONAHA.117.10066. 
[39] F. Molinari, C.S. Pattichis, G. Zeng, L. Saba, U.R. Acharya, R. Sanfilippo, et al., 

Completely automated multiresolution edge snapper-A new technique for an 
accurate carotid ultrasound IMT measurement: clinical validation and 
benchmarking on a multi-institutional database, IEEE Trans. Image Process. 21 
(2012) 1211–1222, https://doi.org/10.1109/TIP.2011.2169270. 

17
```

## PDF Page 018

```text
K.M. Meiburger et al.                                                                                                                                                                                                                          

[40] F. Molinari, K.M. Meiburger, L. Saba, G. Zeng, U.R. Acharya, M. Ledda, et al., Fully 

automated dual-snake formulation for carotid intima-media thickness 
measurement: a new approach, J. Ultrasound Med. 31 (2012). 
[41] K.M. Meiburger, F. Molinari, U.R. Acharya, L. Saba, P. Rodrigues, W. Liboni, et al., 

Automated carotid artery intima layer regional. https://doi.org/10.1088/ 
0031-9155/56/13/021, 2011, 4073. 
[42] F. Molinari, K.M. Meiburger, G. Zeng, A. Nicolaides, J.S. Suri, CAUDLES-EF: carotid 

automated ultrasound double line extraction system using edge flow, J. Digit. 
Imag. 24 (2011) 1059–1077, https://doi.org/10.1007/s10278-011-9375-0. 
[43] J. Rouco, C. Carvalho, A. Domingues, E. Azevedo, A. Campilho, A robust 

anisotropic edge detection method for carotid ultrasound image processing, 
Procedia Comput. Sci. 126 (2018) 723–732, https://doi.org/10.1016/J. 
PROCS.2018.08.006. 
[44] G. Zahnd, M. Orkisz, E.E. D´avila Serrano, D. Vray, CAROLAB – a platform to 

analyze carotid ultrasound data, IEEE Int. Ultrason. Symp. (IUS), Glasgow, UK 
(2019) 463–466, https://doi.org/10.1109/ULTSYM.2019.8925673. 
[45] N. Lain´e, G. Zahnd, H. Liebgott, M. Orkisz, Carotid artery wall segmentation in 

ultrasound image sequences using a deep convolutional neural network, ArXiv 
Prepr ArXiv (2022). https://arxiv.org/abs/2201.12152. 
[46] E. Bianchini, E. Bozec, V. Gemignani, F. Faita, C. Giannarelli, L. Ghiadoni, et al., 

Assessment of carotid stiffness and intima-media thickness from ultrasound data, 
J. Ultrasound Med. 29 (2010) 1169–1175, https://doi.org/10.7863/ 
jum.2010.29.8.1169. 
[47] M. Demi, Contour tracking with a spatio-temporal intensity moment, IEEE Trans. 

Pattern Anal. Mach. Intell. 38 (2016) 1141–1154, https://doi.org/10.1109/ 
TPAMI.2015.2478438. 
[48] F. Faita, V. Gemignani, E. Bianchini, C. Giannarelli, M. Demi, Real-time 

measurement system for the evaluation of the intima media thickness with a new 
edge detector, in: 2006 Int. Conf. IEEE Eng. Med. Biol. Soc., IEEE, 2006, 
pp. 715–718, https://doi.org/10.1109/IEMBS.2006.260450. 
[49] J. Rouco, A. Campilho, Robust common caritod artery lumen detection in B-Mode 

ultrasound images using local phase symmetry, IEEE Int. Conf. Acoust. Speech 
Signal Process. (2013) 929–933, https://doi.org/10.1109/ICASSP.2013.6637785. 

Computers in Biology and Medicine 144 (2022) 105333

[50] G. Zahnd, M. Orkisz, A. S´erusclat, P. Moulin, D. Vray, Simultaneous extraction of 

carotid artery intima-media interfaces in ultrasound images: assessment of wall 
thickness temporal variation during the cardiac cycle, Int. J. Comput. Assist Radiol. 
Surg. 9 (2014) 645–658, https://doi.org/10.1007/s11548-013-0945-0. 
[51] D.J. Williams, M. Shah, A Fast algorithm for active contours and curvature 

estimation, CVGIP Image Underst. 55 (1992) 14–26, https://doi.org/10.1016/ 
1049-9660(92)90003-L. 
[52] C.P. Loizou, A. Nicolaides, E. Kyriacou, N. Georghiou, M. Griffin, C.S. Pattichis, 

A comparison of ultrasound intima-media thickness measurements of the left and 
right common carotid artery, IEEE J. Transl. Eng. Heal. Med. 3 (2015) 1–10, 
https://doi.org/10.1109/JTEHM.2015.2450735. 
[53] P. Kovesi, Symmetry and asymmetry from local phase, Tenth Aust. Jt. Conf. Artifi 

cial Intell. (1997). 
[54] P. Kovesi, Kovesi Peter, n.d, https://www.peterkovesi.com/matlabfns/index.html. 
[55] O. Ronneberger, P. Fischer, T. Brox, U-net: convolutional networks for biomedical 

image segmentation, Lect. Notes Comput. Sci. 9351 (2015) 234–241, https://doi. 
org/10.1007/978-3-319-24574-4_28. 
[56] G. Huang, Z. Liu, L. van der Maaten, Densely connected convolutional networks 

gao, IEEE Conf. Comput. Vis. pattern Recognit. (2017) 4700–4708. 
[57] A.G. Roy, N. Navab, C. Wachinger, Recalibrating fully convolutional networks with 

spatial and Channel “squeeze and excitation” Blocks, IEEE Trans. Med. Imag. 38 
(2019) 540–549, https://doi.org/10.1109/TMI.2018.2867261. 
[58] C.P. Loizou, C.S. Pattichis, M. Pantziaris, T. Tyllis, a Nicolaides, Snakes based 

segmentation of the common carotid artery intima media, Med. Biol. Eng. Comput. 
45 (2007) 35–49, https://doi.org/10.1007/s11517-006-0140-3. 
[59] F. Molinari, K.M. Meiburger, G. Zeng, A. Nicolaides, J.S. Suri, CAUDLES-EF: carotid 

automated ultrasound double line extraction system using edge flow, J. Digit. 
Imag. 24 (2011) 1059–1077, https://doi.org/10.1007/s10278-011-9375-0. 
[60] F. Molinari, M. Meiburger K, G. Zeng, U.R. Acharya, W. Liboni, A. Nicolaides, et al., 

Carotid artery recognition system: a comparison of three automated paradigms for 
ultrasound images, Med. Phys. 39 (2012) 378, https://doi.org/10.1118/ 
1.3670373. 

18
```
