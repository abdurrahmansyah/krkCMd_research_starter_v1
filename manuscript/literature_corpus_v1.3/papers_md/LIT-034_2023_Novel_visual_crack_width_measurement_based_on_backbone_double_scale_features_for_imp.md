---
paper_id: "LIT-034"
original_filename: "2022 Novel visual crack width measurement based on backbone double-scale features for improved detection automation.pdf"
original_relative_path: "papers/2022 Novel visual crack width measurement based on backbone double-scale features for improved detection automation.pdf"
original_pdf_sha256: "8b0327ab9ee1d02fc9e7c4d77e8d050de7c614a58ab8a5017984b482f9c39fdf"
title: "Novel visual crack width measurement based on backbone double-scale features for improved detection automation"
authors: "Yunchao Tang"
year: 2023
journal_or_conference: "Engineering Structures"
doi: "10.1016/j.engstruct.2022.115158"
pdf_page_count: 16
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Engineering Structures 274 (2023) 115158

Contents lists available at ScienceDirect 

Engineering Structures 

journal homepage: www.elsevier.com/locate/engstruct 

Novel visual crack width measurement based on backbone double-scale 
features for improved detection automation 

Yunchao Tang a,b,c, Zhaofeng Huang d, Zheng Chen a,b,*, Mingyou Chen d, Hao Zhou d, 
Hexin Zhang e, Junbo Sun f 

a Guangxi Key Laboratory of Disaster Prevention and Engineering Safety, School of Civil Engineering and Architecture, Guangxi University, Nanning 530004, China 
b Key Laboratory of Disaster Prevention and Structural Safety of Ministry of Education, School of Civil Engineering and Architecture, Guangxi University, Nanning 
530004, China 
c College of Urban and Rural Construction, Zhongkai University of Agriculture and Engineering, Guangzhou, Guangdong 510006, China 
d College of Engineering, South China Agricultural University, Guangzhou, Guangdong 510642, China 
e School of Engineering and the Built Environment, Edinburgh Napier University, 10 Colinton Road, Edinburgh, Scotland, EH10 5DT, UK 
f School of Design and Built Environment, Curtin University, Perth, WA 6102, Australia   

A R T I C L E I N F O  

A B S T R A C T  

State-of-the-art machine-vision systems have limitations associated with crack width measurements. The sample 
points used to describe the crack width are often subjectively defined by experimenters, which obscures the crack 
width ground truth. Consequently, in most related studies, the uncontrollable system errors of vision modules 
result in unsatisfactory measurement accuracy. In this study, the cracks of a reservoir dam are taken as objects, 
and a new crack backbone refinement algorithm and width-measurement scheme are proposed. The algorithm 
simplifies the redundant data in the crack image and improves the efficiency of crack-shape estimation. Further, 
an effective definition of crack width is proposed that combines the macroscale and microscale characteristics of 
the backbone to obtain accurate and objective sample points for width description. Compared with classic 
methods, the average simplification rate of the crack backbone and the average error rate of direction deter­
mination are all improved. The results of a series of experiments validate the efficacy of the proposed method by 
showing that it can improve detection automation and has potential engineering application.   

Keywords: 
Concrete crack 
Image thinning 
Machine vision 
Multi-scale feature fusion 

1. Introduction 

Cracks are a common type of structural damage that jeopardize the 
health of concrete buildings (e.g., roads, bridges, tunnels, and dams) 
[1–5]. Regular inspections and repairs can reduce the risk of structural 
collapse during natural disasters (e.g., earthquakes and floods) [6–10]. 
Researchers have proposed a variety of innovative methods to replace 
traditional manual visual inspection [11–14]. However, their methods 
target larger, more complex field-environment crack detection tasks that 
are expensive, slow and susceptible to external interference [15–18]. 
Non-contact, high-precision computer-assisted visual measurement has 
shown good performance in various inspection fields [19–23] and is a 
promising method to replace human visual inspections. Researchers 
have provided a relatively complete process framework for mapping 
image pixel features to geometric dimensions in real physical space 
[24,25]. However, for complex slender and irregular targets, such as 

* Corresponding authors. 
E-mail address: chenzheng@gxu.edu.cn (Z. Chen).  

https://doi.org/10.1016/j.engstruct.2022.115158    

Available online 27 October 2022
0141-0296/© 2022 Elsevier Ltd. All rights reserved.

cracks, the current measurement applications lack geometric meaning, 
and their accuracy is not sufficient [26]. 

Regarding the identification and segmentation of cracks, researchers 
have applied the classic digital image processing (DIP) method and 
neural-network models to make the extraction of cracks more robust 
[27–32]. Kim et al. [33] compared the threshold segmentation effects of 
five classic threshold segmentation algorithms on concrete cracks and 
showed that the less robust threshold segmentation suffers background 
complexity, large changes in illumination, and inconsistencies. It is 
generally difficult to accurately detect cracks under uniform conditions. 
Other researchers have proposed semantic segmentation models that 
have been effective in solving these problems [34–37]. Many scholars 
have also proposed corresponding model structures specifically for crack 
detection. For example, Zou et al. developed the DeepCrack [27] 
network based on SegNet and achieved an F-measure greater than 0.87. 
They improved the segmentation accuracy but introduced larger scale 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
Y. Tang et al.                                                                                                                                                                                                                                    

parameters. Ju et al. developed the CrackU-net [38] model, which 
improved on U-Net and FCN and achieved an accuracy of 99.01 %. Wang 
and Cheng combined DilaSeg and RNN and proposed DilaSeg-CRF [29] 
for segmentation cracks, which achieved a 20 % to 32 % improvement 
compared to the classic semantic segmentation model. Zhang et al. 
designed CrackNet [39] without a pooling layer in an attempt to reduce 
the accuracy loss in the crack segmentation process. Then, they com­
bined it with an RNN and proposed CrackNet-R [28] to improve the 
accuracy of segmentation, subsequently obtaining a higher recall rate 
and F-measure. These neural-network methods were optimized for 
concrete cracks and provided more opportunities for improvement. 
However, increasing the network depth to improve accuracy increases 
the burden on the hardware in the application process. 

The quantitative analysis of crack-hazard degree (e.g., crack length, 
width, and depth) is presently insufficient [17,40]. For example, clearly 
defining a crack width from a visual measurement and continuously 
performing such measurements remain quite challenging [26,41,42]. 
Historically, researchers used an edge or a skeleton of the crack as the 
basis for width measurement [43], but several problems remain. For 
example, the two edges of a crack may be quite different in the local 
area, and it is difficult to obtain accurate measurement directions. The 
crack skeletons obtained by improved refinement algorithms must still 
handle redundant data, and the definition of the skeleton remains 
inaccurate. 

Researchers have attempted to use these features to define the crack- 
width visual measurement method and achieved varying results. For 
example, Asjod et al. [44] proposed the arc-length method to measure 
cracks. Further, Wang et al. [26] proposed a Laplace-based continuous 
explicit measurement method that simulates the crack as an electric field 
in a capacitor, and used the total length of the trajectory of electrons in 
the cathode and anode of a capacitor to define the width of the crack. 
However, the width obtained by their method is the length of a curve, 
not a straight-line distance needed for engineering. Kim et al. [45] 
proposed using the two edge points closest to the crack skeleton point for 
width measurement. Luo et al. [46] investigated the crack edges from 
the crack skeleton point in four directions and took the minimum dis­
tance between the two edges in the four directions as the width of the 
crack. Their method performs well with idealized cracks. However, in 
reality, the width often refers to the straight-line distance between the 
two edges in the normal direction of the crack-growth direction, and the 
crack edges often have irregular bumps. Hence, the two edges are not 
strictly symmetrical about the skeleton. 

The above methods use measurement points that do not match the 
geometric meaning of width. Therefore, the measurement correctness 
must be improved. The comprehensiveness of using only numerical re­
sults as the evaluation criteria of measurement methods needs to be 
improved. In addition, whereas many studies have focused on road 
cracks, only a few have focused on dam cracks, which have character­
istics of large image noise, complex background texture, and random 
location [47,48]. The research object needs to be expanded, thus, a large 
scope exists for machine-vision measurement research in this area. 

In this study, we selected a reservoir dam crack located in the field as 
the research object and developed a more streamlined crack backbone 
extraction algorithm, based on an improved image-refinement algo­
rithm, that enhances the backbone’s ability to describe crack shapes. 
Further, we devised a more accurate measurement direction by 
combining the backbone macroscale slope characteristics and micro­
scale neighborhood distribution characteristics. Then, defining the 
width of the crack as the straight-line distance between two measure­
ment points located at the edge of the crack in the measurement direc­
tion, we developed a crack-width measurement method. Two evaluation 
criteria are included: the measurement recall rate and direction error. 
Compared with the method proposed by Luo et al. [46], the method 
proposed here is more comprehensive, in that it has a more accurate 
visual measurement performance that aligns with the geometric mean­
ing of width. This study makes the following contributions: 

Engineering Structures 274 (2023) 115158

A detailed visual crack width measurement process is proposed that 
can provide stable and continuous measurements. 
Based on the improved image-refinement algorithm used to further 
refine the complete crack backbone, the neighborhood distribution 
types of backbone points are reduced to facilitate their use in clas­
sifying backbone points. 
Combining the macro and micro characteristics of the backbone, a 
visual crack width measurement method that is closer to the actual 
needs of the project is used to obtain a more accurate measurement 
method. 
Two evaluation measurement standards (i.e., recall rate and direc­
tion error) are added to enable a more comprehensive evaluation of 
the measurement method. 

The remainder of this article is structured as follows. The process and 
principle of the crack width measurement method are described in 
Section 2. Section 3 presents the relevant evaluation test conducted on 
the proposed method. Section 4 provides concluding remarks and out­
lines possible future study. 

2. Methods 

2.1. Visual crack-measurement process 

The basic processes of the width-measurement method proposed in 
this study include crack segmentation, backbone refining, and width 
measurement. The specific process is shown in Fig. 1. Previous studies 
have shown that the U-Net semantic segmentation model is sensitive to 
edge detail features, which also suggests that it would be suitable for 
dam-crack segmentation [49–52]. In this article, the input into U-Net 
was an RGB image and the output is a semantically segmented binary 
image. The process of semantic segmentation takes place in a code- 
decoded symmetrical U-shaped structural model, hence the name U- 
Net. The acquisition of the parameters in the U-shaped structural model 
requires convolutional inference of a large number of labeled samples, 
the result of which is then recorded in the model file. When using U-Net, 
this model file is called and the image data is passed into the model. The 
segmentation result can be obtained after calculation by U-Net, which is 
a very simple and commonly used semantic segmentation model. In this 
study, the results of the U-Net semantic segmentation model were 
therefore directly used as the input material for the pretreatment of the 
crack backbone extraction and crack width measurement. Pretreatment 
can effectively handle possible misjudgment problems in crack seg­
mentation while improving the robustness of backbone refining. 
Morphology (large) represents the morphological processing of the large 
window, which is used for the segmentation of the crack area; 
morphology (small) represents small window morphology processing, 
which is used to strengthen the connectivity of the crack binary image. 
Morphological processing here referes to dilation or erosion algorithms 
(they have opposite effects to each other), whose role is to expand the 
binarized target towards the background. Combinatorial binarization is 
the combined operation of binarization–blur–binarization, which is used 
to smooth the crack binary image and eliminate segmentation impurities 
before backbone extraction. The role of blur is also to expand the target, 
but its effect is more moderate than that of morphological processing. 

2.2. Crack backbone refinement 

To address the problem of redundant data points when the image- 
refinement algorithm extracts the crack skeleton, we refine the crack 
skeleton and the backbone of the crack using the improved image- 
refinement algorithm to mark the ends of the cracks while avoiding 
end-shortening during refinement. The refinement of the crack back­
bone removes redundant points on the branches and backbones based on 
the skeleton. 

The backbone of the crack contains information on the shape of the 

2
```

## PDF Page 003

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 1. Framework and flowchart for visual measurement.  

crack, which has the function of determining its position and providing 
the basis for measuring its width. The classic Zhang–Suen image thin­
ning algorithm [53] can be used to extract the crack skeleton, but the 
skeleton still has redundant data, which can be further streamlined to 
obtain the backbone of the crack. For the convenience of comparison 
and explanation in this work, it is stipulated that the output of the 
Zhang-Suen image thinning algorithm is called “skeleton”, and the 
output proposed for improvement and further processing based on the 
Zhang-Suen image thinning algorithm is called “backbone”. 

The input into the crack backbone refinement algorithm is a crack 
binary image with only crack and background pixels. This process in­
volves iterative refinement. In each iteration, the outermost contour is 
transformed into the background. The algorithm sets a certain crack 
pixel asP0. Starting from the pixel just aboveP0, the eight neighborhoods 
of P0 are set as P1 toP8, clockwise. The background point is assigned a 
value of either zero or one, as shown in Fig. 2. 

Detecting the edge of the crack binary image involves multiple steps. 
As shown in Fig. 2, each step with a vertex height greater than 1 pixel is 
the step corner point (SCP), which can be found according to its eight- 
neighborhood features and is used to build setCoP. Let P0(ΔP) denote 
the set ofP0’s eight neighborhoods satisfying conditionΔP. The set,CoP, 
is given by the formulaCoP = {P0|P0(ΔP) }, in which ΔP is defined by 
Eq. (1): 

∃(P1 + P2 + P3 = 3 ∧P5 + P6 + P7 + P8 = 0)

∨(P3 + P4 + P5 = 3 ∧P1 + P6 + P7 + P8 = 0)

(1) 

∨(P5 + P6 + P7 = 3 ∧P1 + P2 + P3 + P4 = 0)

∨(P7 + P8 + P1 = 3 ∧P2 + P3 + P4 + P5 = 0),
P0 ∈P0(ΔP)

InCoP, the two SCPs in the same column are recorded as a set,Ppi, and 
its midpoint,PpiM, is marked from there, as shown in Fig. 2. Then, ac­
cording to the eight-neighborhood feature, the PpiM in the left and right 
ends of the crack, which are regarded as PML andPMR, can be separated 
from the set of allPpiM. PML andPMR’s eight neighborhoods at the left and 
right ends to satisfy Eq. (2). 

(a)P6 + P7 + P8 = 0⇒PML
(b)P2 + P3 + P4 = 0⇒PMR
(2) 

The pixels in the same column as PML or PMR are the crack’s end 
points—recorded as PTL andPTR, respectively. If PTL andPTR’s eight 
neighborhoods satisfy the conditionP1 + P5 = 2, they are respectively 
recorded in sets TePL andTePR. The purpose of this move is to eliminate 
the points overlapping the edges among the endpoints during the 
refinement process. 

Let A(P0) denote the number of 01 patterns of the clockwise con­
nections in the eight neighborhoods of P0 and B(P0) denote the number 

3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 2. Feature points in crack binary graph.  

of crack pixels in the eight neighborhoods ofP0. One iteration of the 
crack backbone extraction algorithm is divided into odd- and even- 
numbered sub-iterations. In each sub-iteration, the crack pixels that 
satisfy Eq. (3) are marked as the outermost pixels, which are uniformly 
converted into background pixels before the iteration completes. In 
even-numbered sub-iterations, only conditions (c), (d), and (e) are 
respectively changed to (c’), (d’), and (e’). 

(a)A(P0) = 1

(b)2⩽B(P0)⩽6

(c)P1 × P3 × P5 = 0

(d)P3 × P5 × P7 = 0

(3) 

(e)P0 ∕∈TePR

(c

′)P1 × P3 × P7 = 0

(d

′)P1 × P5 × P7 = 0

(e

′)P0 ∕∈TePL

The algorithm iteratively thins the cracks to obtain the skeleton ac­
cording to the above rules until no crack pixels are marked as outermost 
pixels. However, there are still numerous redundant points in the skel­
eton that can be streamlined further. The streamlining process is divided 
into two steps: deleting short branches and streamlining the skeleton’s 
main body to obtain the backbone. 

To delete short branches, the skeleton’s endpoints are marked on the 
left and right sides of the image and other endpoints satisfyingB(P0) < 2, 
or B(P0) = 2 andA(P0) = 1, apart from the skeleton’s endpoints. Once 
an end point is deleted on the short branch, the connected point becomes 
the new endpoint. These operations are repeated several times until all 
short branches are deleted. The deletion process is illustrated in Fig. 3. 

The refinement of the backbone is to convert pixels in the skeleton 

line that satisfy any of the items in Eq.(4) to the background. If the image 
is scanned from the first pixel in the upper left corner to the last pixel in 
the lower right corner, then, as shown in Fig. 4, the red pixels are 
deleted. After cleaning, the backbone is obtained with the following 
features: 

The total number of backbone pixels in each point’s eight- 
neighborhood does not exceed 2. 
Its eight-neighborhood pixel distribution will show four shapes: v 
shape, linear shape, semi-Y shape of left and semi-Y shape of right. 
Plus, when each shape is rotated around the center, the number of 
neighborhood distribution types of backbone points is reduced 
toC2

4 + C1
2 + C1
4C1
2 = 16, as shown in the lower right corner of Fig. 4. 

(a)P1 + P3 = 2

(b)P1 + P7 = 2

(4) 

(c)P5 + P3 = 2

(d)P5 + P7 = 2

Fig. 5 illustrates the effect of the main crack extraction. The back­
bone extraction algorithm in this paper is more streamlined than others. 
In total, compared with the classic Zhang-Suen image thinning algo­
rithm, the crack backbone refinement algorithm in this paper has the 
following characteristics: 

The branches are removed and the shape of the end of the crack is 
retained (as shown in the upper left corner of Fig. 5a and upper right 
corner of Fig. 5b); 
The eight-neighborhood effective pixels of the backbone do not 
exceed 2 and there are only 16 types of neighborhood pixel 

4
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 3. Short branch deletion process.  

distribution (as shown in the lower right corner of Fig. 4 and the 
lower right corner of Fig. 5). 

While simplifying the amount of data, it is convenient to use the 
neighborhood distribution type to classify the backbone points, which is 
conducive to the subsequent clear definition of the crack-width 
measurement. 

2.3. Determining the crack width measurement direction 

As shown in Fig. 6, there are multiple measurement schemes that rely 
on the same measurement position, O. The measurement schemes AE, 
BF, CG and DH are the width-measurement results obtained at position 
O in different measurement directions. Notably, they are quite different 
from each other. The width is measured along the normal direction of 
the crack-growth direction according to the visual inspection method 
commonly used by engineers in practice. Evidently, the solution BF is 
more suitable for characterizing the width of the crack at position O. The 
main objective of this section is to get as many measurement points as 
possible and determine the width of the crack in the visual measurement 
along the optimum measurement direction to closely approximate the 
width obtained by the commonly used method in practice. 

This paper proposes a method for determining the direction of crack 
width measurement based on the dual-scale features of the backbone. 
The proposed method combines the slope information of the crack 
backbone at the macroscale with its neighborhood information at the 
microscale. The macroscale information is based on the trend of the 
entire backbone of the crack, whereas the microscale information is 
based on the neighborhood distribution information of each pixel of the 
crack backbone. The combined method defines eight measurement di­
rections, and then macro- and micro-scale information is matched to 
each of these eight directions. When the dual-scale information matches, 
the measurement direction can be determined and obtained. For points 
where the macroscale and microscale information do not match, the 
measurement is abandoned. Because the point where the direction is 

Fig. 4. Streamlined backbone.  

incorrect or cannot be measured will affect the reliability of the mea­
surement result. 

At the macro level, this study uses the least-squares method to fit the 
n-degree polynomial curve of the main stem into a polynomial 
function,v = f(u), as established in Eq. (5): 

⎡

⎤

⎡

⎤

⎡

⎤

⎢⎢⎢⎢⎢⎢⎢⎣

1
u1
⋯
un

⎥⎥⎥⎥⎥⎥⎥⎦

⎢⎢⎢⎢⎢⎢⎣

v1
v2

⎥⎥⎥⎥⎥⎥⎦

⎢⎢⎢⎢⎢⎢⎣

w1
w2

⎥⎥⎥⎥⎥⎥⎦

1
1
u2
⋯
un

2
⋮
⋮
⋱
⋮

=

×

(5)  

⋮

⋮

1
um
⋯
un

vm

wm

m

V
=
U
×
W

where (um, vm) is the coordinate value of the backbone point in the 
image coordinate system, W is the coefficient matrix of the polynomial 
function, m is the number of backbone points participating in the 
polynomial curve-fitting, n is the order of the highest degree of the 
curve, andn = 9. 

The least-squares method is used to solve matrixW, as shown in Eq. 
(6): 

(

)−1UTV
(6) 

W =

UTU

The first-order derivative of the function can be used to obtain the 
slope,dvm, at any point on the backbone, as shown in Eq. (7): 

∑
n

an−iun−i−1

m
(7) 

dvm =

i=1

The angle,θ, between a straight line passing through any backbone 
point and the horizontal axis represents the measurement direction. This 
study defines eight measurement directions with an interval of 22.5◦

between each. At the macro level, mapping is defined from the 
slope,dvm, of the curve,v = f(u), to the macro measurement direction,ϕ, 
as shown in Eq. (8). 

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

0◦, dvm ∈( −∞, tan101.25◦) ∪[tan78.75◦, +∞)

22.5◦, dvm ∈[tan101.25◦, tan123.75◦)

45◦, dvm ∈[tan123.75◦, tan146.25◦)

67.5◦, dvm ∈[tan146.25◦, tan168.75◦)

(8) 

ϕ =

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

90◦, dvm ∈[tan - 11.25◦, tan11.25◦)

112.5◦, dvm ∈[tan11.25◦, tan33.75◦)

135◦, dvm ∈[tan33.75◦, tan56.25◦)

157.5◦, dvm ∈[tan56.25◦, tan78.75◦)

At the microscale, there are only 16 types of eight-neighborhood 
distributions of backbone points, and the number is relatively small. 
The mapping from the backbone point to the microscale measurement 
direction,φ, can be defined according to the eight-neighbor distribution 
types, as shown in Eq. (9). 

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 5. Classic thinning algorithm (a) compared with the improved backbone refining algorithm in this study (b).  

⎧
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎨

0◦, (p1 + p5 = 2) ∨(p6 + p8 = 2) ∨(p2 + p4 = 2)

22.5◦, (p1 + p4 = 2) ∨(p5 + p8 = 2) ∨(p1 + p5 = 2)

45◦, (p4 + p8 = 2) ∨(p1 + p4 = 2) ∨(p5 + p8 = 2)

67.5◦, (p4 + p7 = 2) ∨(p3 + p8 = 2) ∨(p3 + p7 = 2)

(9) 

φ =

⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎪
⎩

90◦, (p3 + p7 = 2) ∨(p4 + p6 = 2) ∨(p2 + p8 = 2)

112.5◦, (p2 + p7) = 2) ∨(p3 + p6 = 2) ∨(p3 + p7 = 2)

135◦, (p2 + p6 = 2) ∨(p1 + p6 = 2) ∨(p2 + p5 = 2)

157.5◦, (p1 + p6 = 2) ∨(p2 + p5 = 2) ∨(p1 + p5 = 2)

In fact, using only the macro- or micro-scale information of the 
backbone for direction determination may cause a large direction error. 
On the one hand, the polynomial curve fitted at the macroscale is 
continuous and smooth, and it is difficult to accurately fit the growth 
morphology of the crack backbone, as shown in Fig. 7; the white dots 
constitute the crack’s backbone and the orange line is the smooth curve 
after fitting. They do not exactly coincide. On the other hand, at the 
microscale, as shown in the lower left corner of Fig. 4, only three pixels 
are used as the basis for direction determination at a time, which is 
insufficient to express the current growth state of the crack. In the blue 
circle in Fig. 7, manual measurement should be carried out in the 45◦

direction. However, as shown in the red circle, if microscale information 
has been used for measurements, it is measured in the vertical direction. 
Similarly, in the green circle, the vertical direction should be followed 
when taking the manual measurement. However, as shown in the yellow 
circle, if macroscale information has been used, it is still measured in the 
45◦direction. 
Therefore, the measurement direction determination method must 
be designed to avoid errors in direction determination when using 
macroscopic or microscopic scale information alone. When solving the 
microscale direction,φ, this method is a situation where there are mul­
tiple neighborhood distribution types corresponding to one direction. 
Therefore, the microscale direction φ can be seen as a constraint on the 
macroscale direction,ϕ. When the macroscale,ϕ, and microscale,φ, di­
rections of the backbone point are equal, the measurement direction,θ, 
of the point can be expressed asθ = ϕ = φ. 

2.4. Crack width measurement 

The straight line measurement,Lm, is defined according to the mea­
surement direction and the main point, and the crack point (ui, vi)
closest to Lm is found to form a point set,Pd, as in Eq. (10): 

Fig. 6. Different measurement methods on the same crack.  

Pd= {(ui, vi)||vi −(tanθ*ui + b)| < 1}
(10)  

where b is the intercept of the linear equation, which can be obtained by 
substituting the coordinates of the backbone point into the equation. 

The set Pd includes the upper edge measurement point,Pmu, and the 
lower edge measurement point,Pmd, of the crack. As shown in Fig. 8, the 
yellow dots indicate the crack’s backbone, the red dot is the measure­
ment position at that place, the blue dots arePd, and the green pixels are 
the two measurement points found according to the above method. 

The values of Pmu and Pml are shown in Eqs. (11) and (12): 

{

(umin, vmin), 90◦⩽θ < 180◦
(11)  

(umax, vmin), 0◦⩽θ < 90◦

Pmu

{

(umin, vmax), 0◦⩽θ < 90◦

(umax, vmax), 90◦⩽θ < 180◦
(12) 

Pml

As shown in Fig. 9, the blue line indicates the measurement method 
of the proposed method at this location, and the cracks covered by the 
blue lines can represent the range that can be measured on the crack 
image of this scheme. 

6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 7. Polynomial curve vs crack’s backbone.  

Fig. 8. Acquisition process for the measuring points.  

In this study, a binocular vision system is used for width-vision 
measurement, and the camera’s sight axis is set perpendicular to the 
dam surface. Before measurement, the camera must be double-targeted 
to correct distortion and to perform epipolar line correction between the 
two cameras. Template matching is used to obtain four 50 × 50 image 
blocks on the right image corresponding to the upper-left, lower-left, 
upper-right, and lower-right of the left image. A four-dimensional 

vector,uBi = [ uLi
vLi
uLi −uRi
1 ]T, is constructed for the center of 

each image block(uLi, vLi)T, representing the coordinates of the center 
point of the image block on the left image in the image coordinate 

system. uLi - uRi represents the disparity value,d, of the center point of 
the same image block on the left and right images. The triangulation 
principle,CB = Q × uB, is used to obtain the coordinates,CBi =

(XCi, YCi, ZCi, Wi)T, of the centers of the four image blocks in the camera 
coordinate system. Q is the reprojection matrix, which is obtained by the 
camera’s dual objective setting, and W is a constant. The average of the 
four depth values indicates the average depth of the camera’s optical 
center from the dam surface. Equation (13) is used to calculate the crack 
width,Wc, represented by the two measurement points, Pmu(umu, vmu)
andPmd(umd, vmd). 

x⋅π(vmu −vmd)2
√

Wc = Z

y⋅(umu −umd)2 + f 2

(13) 

f 2

fx⋅fy

Between these, fx and fy are the internal parameters of the camera, 
which represent the product of the physical focal length of the lens and 
the size of each unit in the × and y directions of the imaging device, 
respectively, which are obtained by camera calibration. 

3. Test results and analysis 

The test site of this study was Fenghuang Reservoir Dam in Conghua 
District, Guangzhou City, Guangdong Province. The dam of this reser­
voir has obvious cracks, and the samples are abundant. The test site is 
shown in Fig. 10. 

For the crack backbone extraction algorithm, we set the reduction 
rate test to illustrate the performance of the algorithm when reducing 
the amount of data. To measure the performance of the direction 
determination method, we used the two evaluation criteria proposed in 
this study: the recall rate of the direction determination and the direc­
tion error, and the corresponding judgment method. A segmentation 
performance evaluation test and a width-vision measurement accuracy 
test were conducted. For the ground truth, we referred to the experiment 
in Section 4.2 of [26]. Six researchers marked the cracks; the direction of 
the crack width was the tangent direction of the commonly used crack 
growth, and the width was the distance between two points on the edge 
of the crack in the measurement direction. 

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 9. Measurable point of a section of a crack and its measurement scheme.  

Fig. 10. Test equipment and environment.  

3.1. Segmentation performance evaluation 

A total of 5,760 sample images were used for training, all samples 
were randomly arranged, and the training, validation, and test sets were 
randomly allocated at a ratio of 6:2:2. For the training input and pre­
diction output of the model, a square image with a resolution of 400 ×
400 pixels was used. The Adam optimization algorithm was used in all 
relevant procedures. 

For the trained U-Net model, commonly used semantic segmentation 
evaluation indicators were used (i.e., pixel accuracy [PA], average pixel 
accuracy [MPA], average intersection and combination ratio [MioU], 
and frequency weight intersection and combination ratio [FWIoU]) to 
evaluate the performance of U-Net segmentation for dam-crack evalu­
ation. The evaluation was based on a test set having 1,152 images of dam 
cracks. The segmentation results of the model were decomposed to the 
original size of the test images via linear interpolation. 

To evaluate the segmentation effect of U-Net, the crack segmentation 
effects of the common semantic segmentation networks, SegNet and 
DeeplabV3+ (with Xception and MobileNetv2 as the backbone net­
works, respectively), were added for comparison. The distributions of 
their performance evaluation scores are shown in Fig. 11, while visual 
comparisons are presented in Fig. 12. The abscissa is the order of the 
graph, and the ordinate is the score. 

The statistical results of the average and standard deviations of the 
performance evaluation scores are shown in Table 1. 

The results show that U-Net has higher segmentation accuracy and 
stability in the task of segmenting dam cracks than the other networks. 
Thus, a better improvement plan based on U-Net would be worthwhile. 
Consequently, U-Net segmentation results were directly used for sub­
sequent width measurement in this study. 

3.2. Evaluation of streamlining performance of crack backbone extraction 
algorithm 

In this section, we compare the total number of backbone points (SB, 
obtained by applying the backbone extraction algorithm) and the total 
number of skeleton points (SS, obtained by applying the Zhang–Suen 
image-refinement algorithm) on the same crack segment to measure the 
streamlining performance of the crack backbone extraction algorithm 
proposed in this paper. The simplification rate of the crack backbone 
extraction algorithm relative to the Zhang–Suen image-refinement al­
gorithm isRe: 

Re = SS −SB

× 100%
(14) 

SS

Taking 100 randomly selected crack images as the samples in the 
experiment, the statistics of the results obtained are as shown in Fig. 13 
and Table 2. 

As shown in Fig. 13 and Table 2, the skeleton obtained by the crack 
backbone extraction algorithm had an average simplification rate of 
6.40 % compared with the skeleton obtained using the Zhang–Suen 
image-refinement algorithm. On the one hand, it showed that the skel­
eton obtained by the Zhang-Suen image thinning algorithm was uni­
versally spaced for further optimization. On the other hand, the 
measurement direction determination method in this paper was related 
to the eight-neighborhood pixel distribution of the backbone points, and 
the streamlining of the skeleton was conducive to the improvement of 
the matching degree of the macro- and micro-scale measurement di­
rection information of the backbone. Thus, the streamlining perfor­
mance was good. In addition, it is worth emphasizing that the crack 
backbone extraction algorithm proposed in this study had no more than 
two neighboring points for each backbone point, greatly reducing the 
number of backbone point neighborhood distribution types to only 16, 
which was convenient for classifying backbone points according to 
neighborhood distribution types. 

8
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 11. Distribution comparison of the crack segmentation performance scores.  

3.3. Recall rate of direction determination method 

The recall rate of the direction determination method refers to the 
ratio of the total length of each segment of cracks that can be visually 
measured in the width to the total length of the cracks in the image, 
which is used to investigate the recall performance of the measurement 
algorithm on the task of crack width measurement. On the other hand, 
the recall rate can also reflect the matching degree between the macro- 
and micro-scale information of the crack’s backbone in the measure­
ment direction determination problem in this method, because the 
backbone points of the macro- and micro-scale mismatch were the 
negative sample in the recall statistics. Number of pixels was used to 
approximate the length of the crack section. Using the direction deter­
mination method proposed in this study, the total number of measurable 
points,PC, was obtained, and the total number of crack main points,PS, 
was counted. The recall rate,R, is given by Eq. (15): 

R = PC

× 100%
(15) 

PS

In this study, 100 samples were randomly selected on the test set of 
U-Net crack segmentation, and the segmentation results were used as 
samples for the recall test. In addition, the control group used the same 
crack sample set, but the input of direction determination was the 

skeleton obtained by the Zhang–Suen thinning algorithm [53]. This was 
done to demonstrate the advantages of the proposed backbone extrac­
tion algorithm in the direction determination recall. The recall test re­
sults are shown in Fig. 14, where the red label represents the proposed 
method and the blue label represents the control group. The statistical 
results are listed in Table 3, where the label “Improved” represents the 
proposed method. The results show that the average recall rate of the 
proposed width-measurement direction determination method is 
approximately 74.90 %, and a standard deviation of 4 % indicated that 
the measurement was stable. They all outperformed the control group; 
the full-search performance was good overall. At the same time, the 
results show that the macro and micro information of the backbone 
points in the measurement direction determination problem were well 
matched, so that averaging three-quarters of the crack sections can make 
a more accurate measurement. More accurate here means that mea­
surements with directions as a guide were theoretically more accurate 
than the measurement method which did not distinguish between 
measurement directions. 

3.4. Orientation error of width measurement direction determination 

The direction error was used to evaluate the accuracy of the direc­
tion. We randomly selected 10 backbone points,Pmi, from the measur­

9
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 12. Visual comparison of segmentation effects.  

Table 1 
Statistics of the average and standard deviation of U-net performance evaluation scores.   

PA 
MPA 
MIoU 
FWIoU  

Average 
S.D. 
Average 
S.D. 
Average 
S.D. 
Average 
S.D. 

U-Net  
99.5 %  
0.003  
93.1 %  
0.054  
87.1 %  
0.062  
99.1 %  
0.005 
SegNet  
98.9 %  
0.009  
93.5 %  
0.084  
72.5 %  
0.153  
98.5 %  
0.010 
D + X  
98.8 %  
0.009  
92.1 %  
0.087  
70.8 %  
0.154  
98.4 %  
0.011 
D + M  
98.6 %  
0.009  
91.1 %  
0.089  
65.8 %  
0.139  
98.2 %  
0.010 

*D + X is Deeplabv3 + with the backbone network of Xception, while D + X is MobileNetv2. 

able points, and their positions were recorded and marked on the image. 
We invited three technicians to determine the measurement direction of 
the crack at the position marked on the image based on their experience, 
taking the tangential direction of the crack-growth direction as the 
measurement direction. Hence, pixel points A and B were selected on the 
two edges of the crack, and the mark point,Pm, had to be on the line 
section AB or as close to it as possible. 

The width measurement direction determination method was used to 
determine the measurement direction of the mark point,Pmi, and the 

crack-edge points, C and D, were recorded in this direction. We 

composed vectors AB
→and CD
→to find the acute angle between them. Δθ 
represents the determination error of the measurement direction, as 
shown in Eq. (16). 

⎛

⎞

⎝
AB
→⋅CD
→

⎠
(16) 

Δθ = arccos

AB
→⃒⃒⃒⋅⃒⃒⃒CD
→

From 30 sample images, 10 points were randomly selected for testing 

10
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

|  | PA |  | MPA |  | MIoU |  | FWIoU |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Average | S.D. | Average | S.D. | Average | S.D. | Average | S.D. |
| U-Net | 99.5 % | 0.003 | 93.1 % | 0.054 | 87.1 % | 0.062 | 99.1 % | 0.005 |
| SegNet | 98.9 % | 0.009 | 93.5 % | 0.084 | 72.5 % | 0.153 | 98.5 % | 0.010 |
| D + X | 98.8 % | 0.009 | 92.1 % | 0.087 | 70.8 % | 0.154 | 98.4 % | 0.011 |
| D + M | 98.6 % | 0.009 | 91.1 % | 0.089 | 65.8 % | 0.139 | 98.2 % | 0.010 |

## PDF Page 011

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 13. Reduction rate test results.  

Table 2 
Statistical results of the reduction rate test.   

Mean 
Median 
Max 
Min 
S.D. 

Reduction rate  
6.40 %  
5.82 %  
17.04 %  
2.60 % 
3 %  

and compared with the method proposed by Luo et al. [46]. Fig. 15 
shows the distribution of the test results. 

The statistical average, median, maximum, minimum, and standard 
deviation values are listed in Table 4. 

The direction error of the proposed direction determination method 
was 6.97◦, the median was 6.45◦, the standard deviation was 5.39◦, and 
the direction error did not exceed 28.10◦, which is significantly better 
than the method by Luo et al. [46]. The above experiments show that the 
proposed method to determine the width measurement direction has 
practical accuracy and stability. 

3.5. Test platform accuracy 

The spatial distance between the two corner points of the calibration 
board was calculated by visual measurement and compared with the 
actual distance, which can be used to reflect the measurement accuracy 
of the test platform in this study. The calibration board was placed on 
the dam so that both the left and right cameras could shoot all corners 
while maintaining the state to continuously collect 200 images of the 
calibration board at 2 s intervals, correct them, and select 12 diagonal 
points on the board as sample points, as shown in Fig. 16. 

The error between the visual distance measurement and the actual 

distance of each sampling point was used to determine the systematic 
error of the test device. In the experiment, the average (μB) and standard 
deviation (σB) of the error data, maximum absolute error (mB), average 
distance (RB) from all repeated sampling points to the mean, and dis­
tance (DB) between the maximum and minimum error data were used to 
evaluate the test device system error conditions. The results are pre­
sented in Table 5. 

The test results show that in the system error of the test device,μB, 
was basically zero, mB did not exceed 0.12 mm, σB did not exceed 0.014 
mm, RB did not exceed 0.057 mm, and DB did not exceed 0.13 mm. 
Thus, the test device had high accuracy and precision. 

Fig. 17 shows the distribution of the error data. The horizontal axis 
represents the sampling sequence, and the vertical axis represents the 
measurement error in millimeters. 

3.6. Field width measurement test 

The frame of the visual measurement test platform was constructed 
using aluminum profiles. The main equipment included two MV- 
EM510C industrial cameras (resolution 2,456 × 2,058), the focal 
length of the lens was 8 mm, and the distance between the camera lens 
and the dam surface was approximately 240 mm. When installed, the 
visual axis was perpendicular to the surface of the dam. A digital vernier 
caliper with an accuracy of 0.01 mm was used to measure the crack 
width on site for comparison data. The proposed algorithm for deter­
mining the measurement direction was used to obtain the measurable 
points in the crack. Then, five of the measurable points were randomly 
selected for width measurement, and the measurement position was 
marked in the real-time image of the left camera. Subsequently, the 

Fig. 14. Recall rate of the proposed width-measurement direction determination method.  

11
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

|  | Mean | Median | Max | Min | S.D. |
| --- | --- | --- | --- | --- | --- |
| Reduction rate | 6.40 % | 5.82 % | 17.04 % | 2.60 % | 3 % |

## PDF Page 012

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Table 3 
Statistical results of the recall rate of the proposed direction determination 
method.   

Mean 
Median 
Max 
Min 
S.D. 

Improved  
74.90 %  
74.73 %  
85.01 %  
66.36 % 
4 % 
Control Group  
68.53 %  
69.82 %  
82.52 %  
49.24 % 
6 %  

digital display vernier caliper was used to measure the inner diameter of 
the crack to obtain the standard value of its width at that location, as 
shown in Fig. 18. The visual measurement value was used for compar­
ison with the standard value. Referring to the experiments in previous 
studies [26,43,45], the absolute error was used to measure the accuracy 
of the proposed measurement method. 

A total of nine groups were measured in this experiment. The devi­
ation between the width value measured by the visual measurement and 
the standard value measured by the digital vernier caliper is shown in 
Fig. 19. The average absolute error,μ, and the standard deviation,σ, of 
the absolute error of each group of data are shown in Table 6. 

In Fig. 19 and Table 6, the results show that the average error of this 
test was approximately 0.32 mm, and the average variance was 0.19 
mm. This demonstrates that the visual measurement test results in this 
study are close to those of commonly used methods in engineering, 
which indicates that the proposed method can be utilized in engineering 
applications. 

4. Conclusion 

This study proposed a practical and complete visual method for 
measuring crack width using a real dam as the research object. The 
effectiveness of U-Net in the task of crack segmentation was first 

Engineering Structures 274 (2023) 115158

verified. Then, to address the problem of data redundancy in the crack 
skeleton, this study designed a more streamlined and stable crack 
backbone extraction method. The total number of eight-neighborhood 
points of each point on the backbone did not exceed two, which 
reduced the amount of backbone data and the distribution types of the 
eight neighborhoods of backbone points. The backbone’s ability to 
describe the shape of cracks was also enhanced. Furthermore, we 
designed a more accurate method for determining the direction of the 
crack width measurement by combining the slope characteristics at the 
backbone macroscale feature and the neighborhood distribution char­
acteristics at the microscale feature. We further defined the crack width 
visual measurement method according to the measurement direction. 

To evaluate the advantages and disadvantages of the measurement 
methods, two criteria (i.e., recall rate of measurement direction and 
direction error) were added to provide a technical reference for subse­
quent research. Then, we conducted a series of experiments to verify 
that the proposed crack backbone extraction algorithm has a good 
streamlining effect compared to the Zhang–Suen image-refinement al­
gorithm. Compared with the method presented by Luo et al. [46], we 
demonstrated that our proposed method obtains a more accurate width 
measurement direction. From the width measurement test, we also 

Table 4 
Direction error statistics of width measurement direction determination 
methods.   

Mean 
/◦

Median 
/◦

Max 
/◦

Mini 
/◦

S.D. 
/◦

Proposed method  
6.97  
6.45  
28.10 
0  
5.39 
Method proposed by Luo 

15.44  
15.09  
51.01 
0  
10.25  

et al.[46]  

Fig. 15. Distribution of direction errors of width measurement direction determination methods: (a) proposed method; (b) method proposed by Luo et al. [46].  

12
```

### Detected grid for Table 3

|  | Mean | Median | Max | Min | S.D. |
| --- | --- | --- | --- | --- | --- |
| Improved<br>Control Group | 74.90 %<br>68.53 % | 74.73 %<br>69.82 % | 85.01 %<br>82.52 % | 66.36 %<br>49.24 % | 4 %<br>6 % |

### Detected grid for Table 4

|  | Mean | Median | Max | Mini | S.D. |
| --- | --- | --- | --- | --- | --- |
|  | /◦ | /◦ | /◦ | /◦ | /◦ |
| Proposed method<br>Method proposed by Luo<br>et al.[46] | 6.97<br>15.44 | 6.45<br>15.09 | 28.10<br>51.01 | 0<br>0 | 5.39<br>10.25 |

## PDF Page 013

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 16. Left and right images of the calibration board at the test site.  

Table 5 
Statistical value of the system error of the test device in this study.  

Serial number 
μB 
mB 
σB 
RB 
DB 

Sampling point 1  
0.007  
0.035  
0.011  
−0.001  
0.101 
Sampling point 2  
0.006  
0.035  
0.010  
0.006  
0.058 
Sampling point 3  
−0.001  
0.024  
0.010  
−0.001  
0.076 
Sampling point 4  
0.016  
0.055  
0.009  
0.016  
0.067 
Sampling point 5  
0.016  
0.052  
0.008  
0.012  
0.059 
Sampling point 6  
0.058  
0.112  
0.011  
0.057  
0.088 
Sampling point 7  
−0.004  
0.0489  
0.013  
−0.004  
0.082 
Sampling point 8  
0.006  
0.044  
0.013  
−0.013  
0.130 
Sampling point 9  
−0.033  
−0.002  
0.007  
−0.033  
0.083 
Sampling point 10  
0.018  
0.048  
0.010  
0.018  
0.059 
Sampling point 11  
0.040  
0.071  
0.014  
0.040  
0.059 
Sampling point 12  
−0.011  
0.019  
0.005  
−0.011  
0.062  

Fig. 17. Error distribution of repeated measurement sampling.  

13
```

### Detected grid for Table 5

| Serial number | μB | mB | σB | RB | DB |
| --- | --- | --- | --- | --- | --- |
| Sampling point 1 | 0.007 | 0.035 | 0.011 | − 0.001 | 0.101 |
| Sampling point 2 | 0.006 | 0.035 | 0.010 | 0.006 | 0.058 |
| Sampling point 3 | − 0.001 | 0.024 | 0.010 | − 0.001 | 0.076 |
| Sampling point 4 | 0.016 | 0.055 | 0.009 | 0.016 | 0.067 |
| Sampling point 5 | 0.016 | 0.052 | 0.008 | 0.012 | 0.059 |
| Sampling point 6 | 0.058 | 0.112 | 0.011 | 0.057 | 0.088 |
| Sampling point 7 | − 0.004 | 0.0489 | 0.013 | − 0.004 | 0.082 |
| Sampling point 8 | 0.006 | 0.044 | 0.013 | − 0.013 | 0.130 |
| Sampling point 9 | − 0.033 | − 0.002 | 0.007 | − 0.033 | 0.083 |
| Sampling point 10 | 0.018 | 0.048 | 0.010 | 0.018 | 0.059 |
| Sampling point 11 | 0.040 | 0.071 | 0.014 | 0.040 | 0.059 |
| Sampling point 12 | − 0.011 | 0.019 | 0.005 | − 0.011 | 0.062 |

## PDF Page 014

```text
Y. Tang et al.                                                                                                                                                                                                                                    

Engineering Structures 274 (2023) 115158

Fig. 18. Field measurement test.  

Fig. 19. Deviation of the width value of the visual measurement from the standard value.  

Table 6 
Width measurement error average and standard deviation.  

Group 
Error/(mm) 
μ/(mm) 
σ/(mm) 
Group 
Error/(mm) 
μ/(mm) 
σ/(mm) 

1  
0.60  
0.61  
0.32 
6  
0.28  
0.26  
0.06  
0.52  
0.28  
0.81  
−0.23  
0.13  
0.35  
0.98  
0.18 
2  
0.43  
0.30  
0.16 
7  
0.27  
0.43  
0.10  
0.06  
0.43  
0.45  
0.50  
0.22  
0.47  
0.33  
0.51 
3  
0.24  
0.22  
0.09 
8  
−0.04  
0.16  
0.09  
0.16  
0.18  
0.15  
0.19  
0.19  
0.28  
0.34  
0.11 
4  
0.42  
0.33  
0.11 
9  
0.46  
0.27  
0.14  
0.28  
0.16  
0.19  
0.29  
0.45  
0.10  
0.32  
0.35 
5  
0.21  
0.26  
0.15 
μ mean = 0.32 mm  
0.21  
0.07  
0.47 
σ mean = 0.19 mm  
0.34  

14
```

[EXTRACTION_LIMITATION: Table 6 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
Y. Tang et al.                                                                                                                                                                                                                                    

demonstrated that it has prospects for practical engineering applica­
tions, and the intelligent degree of structural health monitoring and 
repair was improved. The proposed method also provides a reference for 
the radial vision measurements of other slender and irregular targets. 

In the future, for structural damage (e.g., cracks), research on faster, 
lighter, more accurate, and more stable image segmentation methods 
based on U-Net is needed. The visual measurement process should also 
be streamlined on the basis of the existing framework to improve the 
efficiency of the algorithm. Finally, the three-dimensional reconstruc­
tion of cracks should be explored to improve measurement accuracy and 
depth measurements so that vision systems will inherit more compre­
hensive crack-damage detection capabilities. 

CRediT authorship contribution statement 

Yunchao 
Tang: 
Conceptualization, 
Methodology. Zhaofeng 
Huang: Software, Validation. Zheng Chen: Supervision. Mingyou 
Chen: Investigation. Hao Zhou: Software. Zhang Hexin: Validation. 
Sun Junbo: Data curation. 

Appendix A. . Examples of processing procedures  

Engineering Structures 274 (2023) 115158

Declaration of Competing Interest 

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper. 

Data availability 

No data was used for the research described in the article. 

Acknowledgments 

This research was funded by the National Natural Science Founda­
tion of China(Grant No. U2006224, 52108199), China Postdoctoral 
Science Foundation (2021M690765), Science and Technology Planning 
Project of Guangzhou, China (202102080269), Natural Science Foun­
dation of Guangxi Province, China (2021GXNSFAA220045), and Sys­
tematic Project of Guangxi Key Laboratory of Disaster Prevention and 
Engineering Safety, China (2021ZDK007).  

Process 
Result 
Process 
Result 

Original 
Binarized by U-Net 

Backbone refinement 
Curve fitting in Macro scale 

Distance to measuring surface 
Width measurement 

P1(783, 1023) 
Measurement point 1: (788,1013);Measurement point 2: (778,1033); 
Measurement direction: 67.5◦Width = 1.936 mm 
P2(1742, 1143) 
Measurement point 1: (1731,1121);Measurement point 2: (1749,1158); 
Measurement direction: 112.5◦Width = 3.563 mm 
P3(1808, 1119) 
Measurement point 1: (1796,1095);Measurement point 2: (1822,1148); 
Measurement direction: 112.5◦Width = 5.112 mm 
P4(2242, 1126) 
Measurement point 1: (2242,1117);Measurement point 2: (2242,1140); 
Measurement direction: 90◦Width = 1.992 mm 
P5(2446, 1147) 
Measurement point 1: (2446,1138);Measurement point 2: (2446,1156); 
Measurement direction: 90◦Width = 1.559 mm  

References 

[1] Golewski GL. Evaluation of fracture processes under shear with the use of DIC 

technique in fly ash concrete and accurate measurement of crack path lengths with 
the use of a new crack tip tracking method. Measurement 2021;181:109632. 
[2] Kim H, Ahn E, Shin M, Sim S-H. Crack and noncrack classification from concrete 

surface images using machine learning. Struct Health Monitoring 2019;18(3): 
725–38. 
[3] Dong C-Z, Catbas FN. A review of computer vision–based structural health 

monitoring at local and global levels. Struct Health Monitoring 2021;20(2): 
692–743. 
[4] Gong Q, Zhu L, Wang Y, Yu Z. Automatic subway tunnel crack detection system 

based on line scan camera. Struct Control and Health Monitoring 2021;28(8). 
[5] Li B, Yang J, Hu D. Dam monitoring data analysis methods: A literature review. 

Struct Control and Health Monitoring 2020;27:e2501. 
[6] Chen Z, Huang X, Yu S, Cao W, Dang W, Wang Y. Risk analysis for clustered check 

dams due to heavy rainfall. Int J Sedim Res 2021;36(2):291–305. 
[7] Zhao E, Wu C. Risk probabilistic assessment of ultrahigh arch dams through 

regression panel modeling on deformation behavior. Struct Control and Health 
Monitoring 2021;28:e2716. 
[8] Proske D. Comparison of dam failure frequencies and failure probabilities. Beton- 

und Stahlbetonbau 2018;113:2–6. 

[9] Li X, Li Z, Feng R, Luo S, Zhang C, Jiang M, et al. Generating high-quality and high- 

resolution seamless satellite imagery for large-scale urban regions. Remote Sensing 
2020;12:81. 
[10] Tang Y, Zhang A, Luo L, Wang G, Yang E. Pixel-level pavement crack segmentation 

with encoder-decoder network. Measurement 2021;184:109914. 
[11] Liu Z, Gao B, Tian GY. Natural crack diagnosis system based on novel L-shaped 

electromagnetic sensing thermography. IEEE Trans Ind Electron 2020;67(11): 
9703–14. 
[12] Pang J, Zhang H, Feng C, Li L. Research on crack segmentation method of hydro- 

junction project based on target detection network. KSCE J Civ Eng 2020;24(9): 
2731–41. 
[13] Kocherla A, Duddi M, Subramaniam KVL. Embedded PZT sensors for monitoring 

formation and crack opening in concrete structures. Measurement 2021;182: 
109698. 
[14] Xu Y, Zhou Z, Zhang B. Application of bionic crack monitoring in concrete bridges. 

J Highway and Trans Res Development (English Edition) 2012;6(3):44–9. 
[15] Nguyen HN, Nguyen TY, Pham DL. Automatic measurement of concrete crack 

width in 2D multiple-phase images for building safety evaluation. In: Asian 
Conference on Intelligent Information and Database Systems. Springer; 2018. 
p. 638–48. 
[16] Yu S, Zhang J, He X. An advanced vision-based deformation measurement method 

and application on a long-span cable-stayed bridge. Meas Sci Technol 2020;31: 
065201. 

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
Y. Tang et al.                                                                                                                                                                                                                                    

[17] Lee JS, Hwang SH, Choi IY, Choi Y. Estimation of crack width based on shape- 

sensitive kernels and semantic segmentation. Struct Control and Health Monitoring 
2020;27(4). 
[18] Ferrer B, Espinosa J, Mas D. A method to measure small local strains in concrete 

surfaces using its natural texture and image cross-correlation. Struct Control and 
Health Monitoring 2019;26:e2410. 
[19] Shao X, Chen Z, Dai X, He X. Camera array-based digital image correlation for 

high-resolution strain measurement. Rev Sci Instrum 2018;89:105110. 
[20] Chi Y, Yu L, Pan B. Low-cost, portable, robust and high-resolution single-camera 

stereo-DIC system and its application in high-temperature deformation 
measurements. Opt Lasers Eng 2018;104:141–8. 
[21] Pan B. Digital image correlation for surface deformation measurement: historical 

developments, recent advances and future goals. Meas Sci Technol 2018;29:82001. 
[22] Li X, Shen H, Li H, Zhang L. Patch matching-based multitemporal group sparse 

representation for the missing information reconstruction of remote-sensing 
images. IEEE J Sel Top Appl Earth Obs Remote Sens 2016;9(8):3629–41. 
[23] Perez H, Tah J. Deep learning smartphone application for real-time detection of 

defects in buildings. Struct Control and Health Monitoring 2021;28:e2751. 
[24] Chen M, Tang Y, Zou X, Huang K, Li L, He Y. High-accuracy multi-camera 

reconstruction enhanced by adaptive point cloud correction algorithm. Opt Lasers 
Eng 2019;122:170–83. 
[25] Tang Y-C, Li L-J, Feng W-X, Liu F, Zou X-J, Chen M-Y. Binocular vision 

measurement and its application in full-field convex deformation of concrete-filled 
steel tubular columns. Measurement 2018;130:372–83. 
[26] Wang W, Zhang A, Wang KCP, Braham AF, Qiu S. Pavement crack width 

measurement based on Laplace’s equation for continuity and unambiguity. 
Comput-Aided Civ Infrastruct Eng 2018;33(2):110–23. 
[27] Zou Q, Zhang Z, Li Q, Qi X, Wang Q, Wang S. Deepcrack: Learning hierarchical 

convolutional features for crack detection. IEEE Trans Image Process 2019;28(3): 
1498–512. 
[28] Zhang A, Wang KCP, Fei Y, Liu Y, Chen C, Yang G, et al. Automated pixel-level 

pavement crack detection on 3D asphalt surfaces with a recurrent neural network. 
Comput-Aided Civ Infrastruct Eng 2019;34(3):213–29. 
[29] Wang M, Cheng JCP. A unified convolutional neural network integrated with 

conditional random field for pipe defect segmentation. Computer-Aided Civil and 
Infrastructure Eng 2020;35(2):162–77. 
[30] Rezaie A, Achanta R, Godio M, Beyer K. Comparison of crack segmentation using 

digital image correlation measurements and deep learning. Constr Build Mater 
2020;261:120474. 
[31] Hoang N-D. Detection of surface crack in building structures using image 

processing technique with an improved Otsu method for image thresholding. Adv 
Civil Eng 2018:1–10. 
[32] Y. Noh, D. Koo, Y.-M. Kang, D. Park, D. Lee, Automatic crack detection on concrete 

images using segmentation via fuzzy C-means clustering, in: 2017 International 
Conference on Applied System Innovation (ICASI), IEEE, 2017: pp. 877–880. 
[33] Kim H, Ahn E, Cho S, Shin M, Sim S-H. Comparative analysis of image binarization 

methods for crack identification in concrete structures. Cem Concr Res 2017;99: 
53–61. 
[34] A. Garcia-Garcia, S. Orts-Escolano, S. Oprea, V. Villena-Martinez, J. Garcia- 

Rodriguez, A review on deep learning techniques applied to semantic 
segmentation, ArXiv Preprint ArXiv:1704.06857. (2017). 

Engineering Structures 274 (2023) 115158

[35] Dung CV, Anh LD. Autonomous concrete crack detection using deep fully 

convolutional neural network. Autom Constr 2019;99:52–8. 
[36] Y.-J. Cha, W. Choi, Vision-based concrete crack detection using a convolutional 

neural network, in: Dynamics of Civil Structures, Volume 2, Springer, 2017: pp. 
71–73. 
[37] Cha Y-J, Choi W, Büyük¨oztürk O. Deep learning-based crack damage detection 

using convolutional neural networks. Comput-Aided Civ Infrastruct Eng 2017;32 
(5):361–78. 
[38] Ju H, Li W, Tighe S, Xu Z, Zhai J. CrackU-net: a novel deep convolutional neural 

network for pixelwise pavement crack detection. Struct Control and Health 
Monitoring 2020:e2551. 
[39] Zhang A, Wang KCP, Li B, Yang E, Dai X, Peng Yi, et al. Automated pixel-level 

pavement crack detection on 3D asphalt surfaces using a deep-learning network. 
Comput-Aided Civ Infrastruct Eng 2017;32(10):805–19. 
[40] A DA, N A, G PA. A novel approach for thermal crack detection and quantification 

in structural concrete using ripplet transform. Struct Control and Health 
Monitoring 2020;27(11). 
[41] Payab M, Abbasina R, Khanzadi M. A brief review and a new graph-based image 

analysis for concrete crack quantification. Arch Comput Methods Eng 2019;26(2): 
347–65. 
[42] Yan Y, Mao Z, Wu J, Padir T, Hajjar JF. Towards automated detection and 

quantification of concrete cracks using integrated images and lidar data from 
unmanned aerial vehicles. Struct Control and Health Monitoring 2021;28(8): 
e2757. 
[43] Qiu S, Wang W, Wang S, Wang KCP. Methodology for accurate AASHTO PP67- 

10–based cracking quantification using 1-mm 3D pavement images. J Comput Civil 
Eng 2017;31:04016056. 
[44] Asjodi AH, Daeizadeh MJ, Hamidia M, Dolatshahi KM. Arc Length method for 

extracting crack pattern characteristics. Struct Control and Health Monitoring 
2021;28(1). 
[45] Kim H, Lee J, Ahn E, Cho S, Shin M, Sim S-H. Concrete crack identification using a 

UAV incorporating hybrid image processing. Sensors 2017;17:2052. 
[46] Luo Q, Ge B, Tian Q. A fast adaptive crack detection algorithm based on a double- 

edge extraction operator of FSM. Constr Build Mater 2019;204:244–54. 
[47] Dai Bo, Gu C, Zhao E, Zhu K, Cao W, Qin X. Improved online sequential extreme 

learning machine for identifying crack behavior in concrete dam. Adv Struct Eng 
2019;22(2):402–12. 
[48] Feng C, Zhang H, Wang H, Wang S, Li Y. Automatic pixel-level crack detection on 

dam surface using deep convolutional network. Sensors 2020;20:2069. 
[49] O. Ronneberger, P. Fischer, T. Brox, U-net: Convolutional networks for biomedical 

image segmentation, in: International Conference on Medical Image Computing 
and Computer-Assisted Intervention, Springer, 2015: pp. 234–241. 
[50] Lau SLH, Chong EKP, Yang X, Wang X. Automated pavement crack segmentation 

using u-net-based convolutional neural network. IEEE Access 2020;8:114892–9. 
[51] Liu Z, Cao Y, Wang Y, Wang W. Computer vision-based concrete crack detection 

using U-net fully convolutional networks. Autom Constr 2019;104:129–39. 
[52] Zhang Z, Liu Q, Wang Y. Road extraction by deep residual u-net. IEEE Geosci 

Remote Sens Lett 2018;15(5):749–53. 
[53] Zhang TY, Suen CY. A fast parallel algorithm for thinning digital patterns. Commun 

ACM 1984;27(3):236–9. 

16
```
