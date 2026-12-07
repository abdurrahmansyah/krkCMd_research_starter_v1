---
paper_id: "LIT-050"
original_filename: "2024 Automated quantification of crack length and width in asphalt pavements.pdf"
original_relative_path: "papers/2024 Automated quantification of crack length and width in asphalt pavements.pdf"
original_pdf_sha256: "19e459c76f2e0dc419c51f51b82a633a8780ebc1ca07bcf0a7ef0c30038eb2d8"
title: "Automated quantification of crack length and width in asphalt pavements"
authors: "Li, Zhe and Zhang, Tuo and Miao, Yi and Zhang, Jiupeng and Torbaghan, Mehran Eskandari and He, Yinzhang and Dai, Jiasheng"
year: 2024
journal_or_conference: "Computer-Aided Civil and Infrastructure Engineering"
doi: "10.1111/mice.13344"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Received: 1 May 2024
Accepted: 5 September 2024

DOI: 10.1111/mice.13344

R E S E A RC H A RT I C L E

Automated quantification of crack length and width in
asphalt pavements

Zhe Li1,2,3
Tuo Zhang4
Yi Miao4
Jiupeng Zhang1,2

Mehran Eskandari Torbaghan3
Yinzhang He1,2
Jiasheng Dai1

1School of Highway, Chang’an University,
Xi’an, China

Abstract
Rapid, accurate, and fully automated estimation of both length and width of

2The Key Laboratory of intelligent
Construction and Maintenance of CAAC,
Xi’an, China

asphalt pavement cracks, essential for achieving a proactive asset management,
presents a significant challenge, primarily due to limitations in the effective-

3Department of Civil Engineering, School
of Engineering, University of
Birmingham, Birmingham, UK

ness of automatic image segmentation and the accuracy of crack width and
length estimation algorithms. To address this challenge, this paper introduces the
Branch Growing (BG) algorithm, specifically designed for crack length estima-

4School of Computer Science, University
of Birmingham, Birmingham, UK

tion in asphalt pavements, along with an optimized OrthoBoundary algorithm
tailored for crack width estimation. Leveraging four widely adopted deep learn-

Correspondence
Jiupeng Zhang, School of Highway,
Chang’an University, Xi’an 710064, China.
Email: JiupengZhang@chd.edu.cn

ing models for asphalt pavement crack segmentation, four distinct sets of image
segmentation results have been produced. Subsequently, a comprehensive eval-

uation has been conducted to assess the effectiveness of both crack dimensions
estimation algorithms. The findings demonstrate that the integration of the

Mehran Eskandari Torbaghan,
Department of Civil Engineering, School
of Engineering, University of
Birmingham, Edgbaston, Birmingham
B15 2TT, UK.
Email: m.eskandaritorbaghan@bham.
ac.uk

BG algorithm, the optimized OrthoBoundary algorithm, and the fully convo-
lutional network with the HRNet backbone achieve a prediction accuracy of
80.21% for crack length estimation and 84.32% for average width estimation.

Moreover, the image processing speed, at a resolution of 3024 × 3024, can be
maintained at approximately 5 s, with average width estimation observed to be up

Funding information
National Natural Science Foundation of
China, Grant/Award Number: U2333216

to 9.1-fold faster than the unoptimized OrthoBoundary algorithm. These results
signify advancements in automated crack quantification methodologies, with

implications for enhancing civil infrastructure maintenance practices.

1
INTRODUCTION

Pavement cracks pose significant challenges to transporta-
tion infrastructure worldwide, which are particularly con-
cerning due to their association with traffic accidents and
accelerated deterioration of road surfaces, hence affect-
ing both driving safety and road durability (Du et al.,
2023; Eskandari Torbaghan et al., 2019). Precise and multi-
centrically inspection through accurate width and length

measurement help to evaluate the severity of pavement
cracks, which is critical in assessing the severity and prop-
agation trends of cracks, allowing timely and appropriate
maintenance strategy decision-making, reducing the risk
of accidents and road maintenance costs (Li, Eskandari
Torbaghan, et al., 2024).

The morphological characteristics of pavement cracks
are highly complex, exhibiting irregular and asymmetri-
cal extensions explained by the nucleation theory (C. Tang,

This is an open access article under the terms of the Creative Commons Attribution License, which permits use, distribution and reproduction in any medium, provided the
original work is properly cited.
© 2024 The Author(s). Computer-Aided Civil and Infrastructure Engineering published by Wiley Periodicals LLC on behalf of Editor.

Comput Aided Civ Inf. 2024;39:3317–3336.
wileyonlinelibrary.com/journal/mice
3317
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
3318
LI et al.

1997), resulting from the interplay of traffic loading, and
environmental factors (Li, Miao, et al., 2024). The complex-
ity coupled with cracks dense distribution and multitude,
present challenges to traditional manual onsite measure-
ment, including subjectivity, inefficiency, costliness, safety
concerns, and potential inaccuracies (Payab et al., 2019).
However, in recent years, there has been notable advance-
ment in the automation of asphalt pavement’s cracks
assessment.

Fully automated measurement of asphalt pavement
crack’s length and width typically involves the following
two stages. Initially, feature extraction and image seg-
mentation techniques are performed to convert colored
images into binary representations. Subsequently, various
algorithms are utilized to compute the crack dimensions.
Relevant literature in this domain includes Moussa and
Hussain (2011), who employed the watershed algorithm-
based image segmentation technique and threshold-based
feature extraction method to acquire the binary image of
flexible pavement cracks. Despite achieving an average
crack width prediction accuracy (PA) of 95%, the outcomes
lacked appropriate feature extraction, while the retained
image segmentation results were suboptimal. Oliveira and
Correia (2013) proposed a CrackIT system, employing edge
detection technology based on threshold segmentation for
flexible pavement crack feature extraction. Nonetheless,
this method encountered challenges when applied to
diverse pavement crack image scenarios. In contrast, Y.
Zhang et al. (2018) introduced a methodology based on lon-
gitudinal pavement section and employed 3D point cloud
reconstruction to estimate dimensions, including crack
width, length, and depth at the resolution of 640 × 480 pix-
els. However, the Microsoft Kinect device employed in this
study lacks sensitivity to the subtle surface roughness of
asphalt pavement cracks and variations in overall contour,
posing challenges in achieving high-precision contour
reconstruction. These limitations significantly impact the
calculation of other crack parameters, such as its severity.

Regarding the challenges in image segmentation and
feature extraction, deep learning (DL) technology based on
convolutional neural networks (CNNs) offers a promising
solution by comprehensively learning and extracting crack
characteristics. This approach enables crack segmentation
closer to real-world scenarios, thereby enhancing the
accuracy of automated crack measurement (J. Liu et al.,
2020; A. A. Zhang et al., 2022). Current research efforts are
particularly focused on quantifying crack parameters in
cement concrete. For instance, Ni et al. (2019) developed
a dual-scale CNN utilizing the Zernike moment operator
(ZMO) method. The ZMO was selectively applied on the
orthogonal skeleton algorithm to calculate varying crack
widths. This approach successfully achieved automatic
segmentation and measurement of cement concrete

cracks in laboratory settings. Zheng et al. (2022) evalu-
ated seven DL models, recommending Mask-R-CNN for
segmenting 175 bridge column specimens. Subsequently,
they employed the Sobel operator to detect crack edges
and calculated crack width using the minimum distance
method, achieving less than 10% maximum recognition
error based on two field case studies. Y. Tang et al. (2023)
adopted four DL models for reservoir dam crack segmen-
tation and proposed a method with pruning crack eight
neighborhoods while defining microscale directions of
the skeleton to calculate reservoir dam crack width. The
results demonstrated promising results for practical engi-
neering applications. Kim and Cho (2019) employed the
Mask-R-CNN DL framework to detect cracks and imple-
mented a custom multi-step quantification procedure on
the detection results. Their approach successfully quanti-
fied the width of cement wall cracks wider than 3 mm. In
conclusion, the review of literature highlights the appli-
cability of CNNs for segmenting concrete cracks, thereby
providing binary images for various width measurement
methods. This presents a theoretical pathway toward fully
automated measurement of asphalt concrete cracks.

Notably, the speed of fully automated methods for
asphalt pavement crack width estimation has received
limited attention in previous studies. To facilitate com-
parative analysis of methodological speed, a summary
is presented in Table 1. Currently, few studies demon-
strate that fully automated asphalt pavement crack width
measurement achieves high accuracy and efficiency, par-
ticularly for high-resolution images. Therefore, further
algorithm upgrades and optimizations are essential.

In addition, for automatic crack length measurement,
the literature highlights a current trend of using shape
matching techniques to extract a topological skeleton that
represents the morphological characteristics of a crack.
This skeleton serves as the basis for estimating crack
length. Common skeleton extraction algorithms include
morphology-based methods such as T. Y. Zhang and Suen’s
(1984) algorithm, distance transform-based methods such
as the medial axis transform (MAT) method (Choi et al.,
1997), and graph theory and geometry-based approaches,
such as the Voronoi diagram algorithms (Beristain et al.,
2012). However, these algorithms often produce overly
intricate skeletons for high-complexity asphalt pavement
crack images unless pruning is applied.

Regarding pruning methods, one type of it involves
boundary
smoothing,
aimed
at
simplifying
graphic
boundary features to reduce complexity and to obtain a
streamlined skeleton. For example, Van Eede et al. (2006)
suggested a method that balances reconstruction error
with branch complexity to partially eliminate redundant
both external and internal branches, by setting a recon-
struction threshold. Bai et al. (2007) introduced a skeleton
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
LI et al.
3319

TA B L E 1
Analysis of speed in fully automated crack width estimation for asphalt pavements.

Method/algorithm
Image resolution
Processing time per image

CrackIT system (Oliveira & Correia, 2013)
Not specified
About 2 min for 56 images

Kinect-based approach (Y. Zhang et al., 2018)
Not specified
Relatively slow

4000 × 6000
Detection and segmentation: 3–5 min.
Width measurement: 0.01 s per image

Zernike-moment operator-based method (Ni
et al., 2019)

200 × 1000
About 2.7 s per crack blob (including 2.4 s for
skeletonization and 0.3 s for width measurement)

Laplace’s equation-based method (Wang
et al., 2018)

OrthoBoundary algorithm (Li et al., 2024)
3024 × 3024
About 2 min per image

pruning approach based on contour partitioning, treating
the image contour as a polygon before simplifying it to
obtain a topological skeleton. Theoretical analysis and
experimental results confirm that the obtained skeletons
align with human visual perception and exhibit stability.
Beristain et al. (2012) proposed an algorithm for pruning
Voronoi diagram skeletons using discrete curve evolution
algorithm, demonstrating efficient skeleton pruning in
experiments while retaining main structural features and
ensuring stability. Wieser et al. (2017) proposed an adap-
tive pre-processing technique specialized for petroglyph
shapes. Several predominant skeletonization algorithms
were enhanced to minimize the number of endpoints
in the resultant skeletons. The findings showed that the
proposed pre-processing method and improvements in
recent skeletonization techniques successfully tackled
challenges associated with complex and noisy real-world
petroglyph shape data. These approaches achieved a
success rate of over 86% across the analyzed shapes.
However, the boundary smoothing technique may result
in detail loss or blurring at skeleton boundaries, difficulty
in parameter selection, and over-pruning of the skeleton.
For example, the primary skeleton of a crack, that is, the
longest branch, also undergoes some degree of shortening
during the process, leading to underestimating the length
of the real target shape. In addition, this may increase
computational cost and time, particularly for complex-
shaped high-resolution asphalt pavement crack images.
For instance, Shen et al. (2013) reported an average of
about 7 s for one skeleton pruning.

The second pruning method involves skeleton pruning,
which directly refines the initial skeleton to achieve a
morphologically simpler structure. For instance, Bai and
Latecki (2007) introduced the discrete skeleton evolution
algorithm, which removes skeleton end branches deemed
least relevant for shape reconstruction. This approach
calculates
branch
relevance
iteratively
by
assigning
weights to edges between endpoints and branching points,
deleting edges with weights below a threshold. Subse-
quently, Duan et al. (2008) conducted a contour length
significance measure (CLSM) analysis on various crack
skeleton segments, pruning the skeleton based on a CLSM

threshold. This method’s efficiency was evident in the
tests run on the MPEG7 CE-Shape-1 dataset (Shen et al.,
2011). Additionally, H. Liu et al. (2013) proposed a skeleton
pruning based on the information fusion algorithm, which
integrates information from redundant branch length,
region reconstruction, contour reconstruction, and local
salience degree using various fusion strategies to generate
a multi-scale skeleton. However, skeleton pruning, as
discussed earlier, may also encounter challenges such
as information loss, over-pruning, algorithm complexity,
time consumption, and difficulties in batch processing
(Bai et al., 2007). Moreover, the majority of tests are
conducted on relatively low-complexity graphics datasets,
including articulated shape skeletons dataset, Columbia
Object Image Library dataset (Acosta-Mendoza et al.,
2016), MPEG-7 Core Experiment (CE) CE-Shape-1 dataset
(Shen et al., 2011), Kimia’s dataset (Sebastian et al., 2004),
Tari’s dataset (Asian & Tari, 2005), Krinidis’ dataset (Krini-
dis & Chatzis, 2009), and various concrete datasets (Asadi
Shamsabadi et al., 2022; Krinidis & Chatzis, 2009), among
others.

Furthermore, the accurate estimation of asphalt pave-
ment crack skeleton length necessitates the pixel point
fitting. Currently, three main estimation methods are
employed. The first method directly counts the number of
pixels and multiplies the real length corresponding to one
pixel to obtain the total crack length (Y. Tang et al., 2023).
However, this approach yields significant errors when cal-
culating the length of non-adjacent pixels in the skeleton.
The second method involves pixel distance accumula-
tion, as demonstrated by Qiu et al. (2017), who defined
crack length as the geodesic distance between endpoints
of the cracking skeleton derived from each cracking blob.
Quasi-Euclidean distance is then utilized to measure the
distance between each point pair. The third method, used
by Weng et al. (2019) and Chen et al. (2021), segments the
crack length distance, before decomposing the crack cen-
tral axis into multiple small segments. It then calculates the
Euclidean distance between the endpoints of each small
segment and accumulates these distances to determine the
crack length. However, neither of these methods achieves
skeleton smoothing.
```

[EXTRACTION_LIMITATION: physical PDF page 003: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
3320
LI et al.

In summary, although current approaches for crack
width and length estimation have shown effectiveness,
challenges remain in assessing asphalt pavement cracks,
which are characterized by high complexity. The reviewed
literature highlights several gaps: (1) the integration of DL
models with image segmentation techniques and quantita-
tive algorithms for asphalt pavement crack parameters; (2)
the need for optimizing a high-accuracy, high-speed crack
width estimation algorithm specific to asphalt pavements;
(3) the development of a skeleton pruning algorithm
considering the morphological characteristics of asphalt
pavement cracks; (4) the application of nonlinear fitting
algorithms for single-pixel skeleton topology; and (5) the
creation of a fully automated algorithm for high-resolution
asphalt pavement cracks, ensuring high-speed, accuracy,
and robustness in width and length estimation.

To address these research gaps, this paper introduced
a novel Branch Growing (BG) algorithm and a speed-
optimized OrthoBoundary algorithm. Both algorithms
were integrated into four distinct image segmentation
models to form four hybrid models. Subsequently, the
efficiency of these four hybrid models was evaluated.
The paper is organized as follows: Section 2 presents the
employed research methodology. Section 3 introduces
a novel algorithm specific for estimating the length of
asphalt pavement cracks. Section 4 presents the optimiza-
tion of the OrthoBoundary algorithm for measuring the
width of asphalt pavement cracks. In Section 5, the perfor-
mance of four distinct DL image segmentation algorithms
is compared. Section 6 outlines the research findings and
engages in discussion. Finally, the conclusions are drawn
in Section 7.

2
RESEARCH METHODOLOGY

In this paper, crack dimensions were acquired from eight
campus road sections at the University of Birmingham.
A total of 761 cracks were surveyed, compressing 280
transverse, 225 longitudinal, and 256 net-shaped cracks.
The factors contributing to the diversity of the dataset
including road section characteristics, weather conditions,
and pavement information are summarized in Table 2.

This survey included both width measurements and
image acquisition. Referring to the study by (Li, Eskandari
Torbaghan, et al., 2024), in this study, the width of a crack
at any given point is defined as the Euclidean distance
between the two intersection points where a line, drawn
perpendicular to the crack’s propagation direction at
that specific location, intersects the crack’s boundaries.
Following this definition, crack widths were measured
using a caliper, with 10 or 20 readings per crack based
on its visual length. For transverse and longitudinal

TA B L E 2
Dataset summary: Crack and pavement conditions
across various road sections and weather conditions.

Pavement condition
Road
section
Weather
Crack
Background

Number of
images collected

1
Sunny
Wet
Wet
49

2
Sunny
Dry
Dry
41

3
Sunny
Wet
Dry
80

4
Sunny
Wet
Dry
177

5
Cloudy
Wet
Wet
74

Sunny
Dry
Dry
47

Cloudy
Wet
Dry
36

6
Cloudy
Wet
Dry
47

7
Cloudy
Dry
Dry
50

8
Sunny
Dry
Dry
101

Cloudy
Dry
Dry
59

cracks, a tape measure was aligned along the linear path
of the crack, which was then divided into 10 or 20 equal
segments based on the crack length. A random point
within each segment was selected, and the crack width
was measured perpendicular to its orientation using
a caliper. For net-shaped cracks, measurement points
were proportionally distributed along each branch and
the main skeleton based on their respective lengths,
with width measured conducted according to the same
principles applied to transverse and longitudinal cracks
(Li et al., 2024). It is worth noting that to address potential
subjectivity and instrument error, particularly in the mea-
surement of small cracks, a standardized measurement
procedure was implemented, and multiple measurements
were taken for each crack during the field experiment
to minimize these errors. The data taken were saved in
Excel.

Image acquisition was conducted using an iPhone 11
camera mounted on a height-fixed tripod. The images
were stored in a shared folder and subsequently anno-
tated utilizing the Image Segmentation Annotation Tool
(yatengLG et al., 2023), with resulting information stored
in .json format before being converted into binary images
by incorporating ground truths.

To facilitate image segmentation of the collected data,
the following four DL models were employed: Mask-
Former with Swin Transformer backbone (MaskFormer-
ST), Fully Convolutional Networks (FCN) utilizing HRNet
backbone (FCN-HRNet), FCN utilizing UHRNet back-
bone (FCN-UHRNet), and PPLiteSeg with STDC2 back-
bone (PPLiteSeg-STDC2). Subsequently, a skeleton prun-
ing algorithm named BG algorithm was introduced to
calculate crack length. The BG algorithm facilitated length
estimation on both ground truth images and automatic
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
LI et al.
3321

F I G U R E 1
The adopted methodology for automated quantification of asphalt pavement crack dimensions. BG, Branch Growing;
FCN-HRNet, FCN utilizing HRNet backbone; FCN-UHRNet, FCN utilizing UHRNet backbone.

segmentation outputs, with resultant measurements com-
pared to ascertain algorithmic performance.

Furthermore,
enhancements
were
made
to
the
OrthoBoundary algorithm, reported in Li et al. (2024),
primarily targeting its computational efficiency. A com-
parative analysis of the algorithm’s performance was
conducted across images derived from automatic seg-
mentation and manually measured crack widths. A
comprehensive evaluation of the optimized OrthoBound-
ary algorithm’s performance was then conducted. This
procedure is described in Figure 1.

3
LENGTH ESTIMATION FOR
ASPHALT PAVEMENT CRACKS

3.1
Development of BG algorithm

The definition of asphalt pavement cracks’ length has
been introduced in various studies. For instance, Tsai
et al. (2014) defined the crack length as the length of the
major axis of an ellipse with normalized second central
moments matching those of a cluster of crack curves in a
crack fundamental element. Qiu et al. (2017) defined it as
the geodesic distance between endpoints of the cracking
skeleton derived from individual cracking blobs. These def-
initions paved the way for the development of crack length
algorithms for asphalt pavements in this study.

Additionally, in morphology, the trunk serves as the
foundation of the entire crack structure and is defined
as the path distance between the two longest pixel
points in the crack skeleton. When a “cycle” structure
is encountered along this path, the length of the cycle is
also included in the trunk length. Branches are secondary

structures that emerge from the trunk (Hallé et al., 1978).
The number and shape of branches are influenced by
various factors such as meteorological and climatic con-
ditions, vehicle loads, pavement materials and structures,
and road construction techniques. In this study, the total
crack length is defined as the sum of the trunk length and
the lengths of its branches.

Furthermore, inspired by the structural significance
observed in various natural systems, such as botanical
anatomy (Khan et al., 2020), vascular networks (Drechsler
and Laura, 2010), and river networks (Karimipour et al.,
2013), the backbone typically represents the longest and
most critical part of the entire system. Branches in these
systems are considered equally important, differing pri-
marily in their length. Consequently, during the skeleton
pruning process, the width of onsite crack branches can
be disregarded, with only their length serving as the
sole feature for reconstruction. Figure 2 summarizes the
algorithm developed for estimating the length of asphalt
pavement cracks.

As part of the image processing demonstrated in
Figure 2, MAT is initially employed to extract a single-
pixel-width preliminary hairy skeleton from a binary
image. Subsequently, after multi-processes, an opti-
mized
connection
matrix
is
established
to
present
the relationship between pixels in the skeleton, reduce
computational complexity, and improve computational
efficiency. Furthermore, an unbiased detector is employed
to fit the skeleton, and the backbone with the longest
length, named trunk, is extracted. Moreover, a threshold
that describes the relationship between the length of the
trunk and the branches is defined to determine which
branches can be inserted into the trunk. Finally, the
selected trunk and branches contribute to the pruned
```

## PDF Page 006

```text
3322
LI et al.

F I G U R E 2
Structure of the proposed Branch Growing (BG)
algorithm. (The single-pixel skeleton is thickened to better
demonstrate the visualization results.) MAT, medial axis transform.

skeleton of an asphalt pavement crack, and the length of
the pruned skeleton is obtained.

The details of some modules in the BG algorithm are
explained in the following subsections.

3.1.1
Basic principle of MAT algorithm

In the context of binary crack images, where the boundary
is represented by “B” and is represented by “S,” Equa-
tion (1) operates. It analyzes the medial axis “M,” defined
as the set of circle centers within “S,” using the function
“v (x, y, r)” to describe circles with center coordinates (x, y)
and radius “r.”

𝑀∶{𝑣(𝑥, 𝑦, 𝑟) |𝑣(𝑥, 𝑦, 𝑟) ⊆𝐵, ∀𝑣′ (

𝑥, 𝑦, 𝑟′)

⊆𝐵, 𝑣′ ≤𝑣}

(1)

F I G U R E 3
Illustration of a pixel eight-neighborhood.

F I G U R E 4
Special 2 × 2 skeleton structure. (Note: The pink
and green colors are utilized solely to highlight the diagonal pixels,
the colors themselves do not carry any intrinsic meaning.)

The skeleton obtained by MAT can be considered as the
medial axis M for each input shape S. M has the same
topology as S, and all end branches of M terminate on the
contour of S.

3.1.2
Construction of connection matrix

Skeleton traversal refers to the process of obtaining the
coordinates of non-zero pixels in the skeleton image, rep-
resenting the existence of pixels in the skeleton. While
pixel connection checking involves representing each pixel
in the skeleton as a node in the connection matrix, this
method checks whether each pair of nodes is adjacent
horizontally, vertically, or diagonally. If adjacent, the cor-
responding position in the connection matrix is marked as
one, indicating a connection between the two nodes; oth-
erwise, it is marked as zero, indicating no connection. For
the central pixel, all pixels within its eight neighborhoods
are identified as connected pixels as depicted in Figure 3.

Furthermore, concerning the unique 2 × 2 structure
in the skeleton depicted in Figure 4, any green pixel is
deemed connected to others. However, if a pink pixel
presents on the skeleton simultaneously, it implies con-
nectivity between two green pixels and one pink pixel.
Such occurrences during pixel connection checking led
to a disordered skeleton structure. Hence, the connection
between green pixels should be severed in such cases.

Figure 5 illustrates three typical skeleton structures
before and after disconnection. When these special struc-
tures emerge, corresponding values in the connection
matrix are set to zero based on their positions, denoting
the absence of a connection relationship between these
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
LI et al.
3323

F I G U R E 5
Special skeleton processing visualization for
Situations 1–3: Green-shaded grid denotes pixels, while the red line
segment illustrates skeleton connection determinations.

points. This adjustment aids in establishing the correct
connectivity matrix.

Additionally, self-connection processing, as depicted in
Figure 5, involves setting the diagonal elements (self-
connections) in the connection matrix to zero.

3.1.3
Graph converting

The graph, comprising nodes, transforms via a connec-
tion matrix. Initially, the connection matrix defines the
node’s degree as the sum of numbers in the correspond-
ing rows, with nodes having a degree over zero designated
as skeleton points. Subsequently, endpoints (t), relay points
(r), and intersection points (j) are, respectively, defined as
points with degrees one, two, and greater than two.

Next, the connection matrix is converted into a chain
interconnected by endpoints and intersections. Relay
points fill the chain, excluding its two ends. By consider-

F I G U R E 6
Construction of a weighted multigraph.

F I G U R E 7
Construction of a directed simple graph.

ing endpoints and relay points as nodes, chains as edges,
and the chain’s length as weights, the original skeleton
is converted into a weighted multigraph. The conversion
process is depicted in Figure 6.

3.1.4
Definition and treatment of cycles

This study defines a cycle as comprising all nodes and
edges originating from a node and capable of returning
to this node without traversing repeated edges. Addition-
ally, a chain featuring the same node at both ends is also
designated as a cycle. Following this definition, cycles are
treated as special nodes, ci (i = 1, 2, ..., n). Then replace
all nodes along the cycle and assign the total length of the
cycle to the edge terminating at the cycle’s node, thereby
forming a directed simple graph, as illustrated in Figure 7.

3.1.5
Unbiased detector

Each edge in Figure 7 encapsulates pixel information from
the original binary image. However, the pixel information
needs to be converted into length information to determine
the main structure. To achieve this, an unbiased detec-
tor module of a curvilinear structure proposed by Steger
(1998) was adopted to fit a skeleton. Three optional relevant
parameters and their calculation equations according to
the single-pixel-width skeleton information are as follows:
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
3324
LI et al.

Line width (w): The line diameter in pixels. It estimates
the mandatory parameter “sigma” by:

𝜎=
𝑤

3
+ 0.5
(2)

2
√

High contrast (bupper): Highest grayscale value of the
line. It estimates the mandatory parameter “upper thresh-
old” by:

0.17 ⋅
2 ⋅𝑏𝑢𝑝𝑝𝑒𝑟⋅𝑤

2 )
2

⎢
⎢
⎢⎣

2𝜋𝜎3
𝑒−( 𝑤

2𝜎2
⎥
⎥
⎥⎦

2
√

𝑇𝑈=

(3)

Low contrast (blower): Lowest grayscale value of the line.
It estimates the mandatory parameter “lower threshold”
by:

0.17 ⋅
2 ⋅𝑏𝑙𝑜𝑤⋅𝑤

⎢
⎢
⎢⎣

2𝜋𝜎3
𝑒−( 𝑤

2𝜎2
⎥
⎥
⎥⎦

2 )
2

2
√

𝑇𝐿=

(4)

Because the crack skeleton is one pixel wide, this
paper selected w = 0.5 (half the width), high contract
bupper = 255, and low contract blower = 0. Put the parameters
w = 0.5, bupper = 255, and blower = 0 into Equations (2)–
(4). The calculation results give σ = 0.64, TU = 29.92, and
TL = 0.

3.1.6
Threshold definition

In this study, the backbone is defined as the diameter
of the graph, denoted by Lt. Branches are nodes on the
trunk that extend in a non-trunk direction, forming a tree-
like structure. The longest branch is represented by the
height of a tree. The threshold σ in this study is defined
by Equation (5).

𝜎= 𝐿𝑏

(5)

𝐿𝑡

To ensure that every branch exceeding the threshold is
detected and incorporated into the main skeleton, the algo-
rithm iterates through all nodes on the existing skeleton.
If a branch surpasses the threshold but is not inserted,
it indicates that the branch is not directly connected to
the current skeleton. However, since all branches are
eventually connected to the skeleton, there must be a
longer branch that is already connected to the skeleton
and has been incorporated. This recursive connection pro-
cess ensures that all branches exceeding the threshold
are automatically added to the main skeleton without
omission.

TA B L E 3
Classification of skeleton pruning results into three
levels by 10 evaluators.

Threshold
Perfect
Acceptable
Unacceptable

0.050
438
292
31

0.075
481
264
16

0.100
411
321
29

0.125
396
322
43

0.150
361
355
45

The determination of the threshold is critical in initiat-
ing or terminating the pruning process. A low threshold
may prematurely remove significant branches, whereas a
high threshold may result in the persistence of numer-
ous spurious branches (Wieser et al., 2017). Through batch
pruning of 761 asphalt pavement crack skeletons at a reso-
lution of 3024 × 3024 with a fixed threshold, the threshold
of 0.050, 0.075, 0.100, 0.125, and 0.150 was selected based
on the following judgment criteria to achieve optimal
visualization results:

1. The skeleton preserves the full structure of the shape.
2. It exhibits branches for all important parts of the shape.
3. It does not have remaining spurious branches.

The skeleton pruning results were categorized into
three levels: perfect, acceptable, and unacceptable. The
classifications and the counts for each category were
assessed and recorded based on the judgments of 10
individuals following the specified criteria as shown in
Table 3.

From Table 3, it is evident that the recommended thresh-
old value of 0.075 for the BG algorithm can be easily
selected. Some visualization results of the streamlined
skeleton generated by the BG algorithm are shown in
Figure 8. Additionally, comparation results between the
BG algorithm and one of the representative traditional
methods, Discrete Skeleton Evolution (DSE) (Bai et al.,
2007), at various thresholds are demonstrated in Figure 9.
Notably, the BG algorithm applies a uniform threshold
to all images in the dataset by default, offering user-
friendly operation and ensuring fast computation. This
is an essential feature for processing large datasets of
crack images during on-site asphalt pavement inspec-
tions. However, as highlighted by the red circle in
Figure 8, using a single threshold across the entire
dataset can sometimes result in the loss of critical fea-
tures in certain cracks, leading to inaccurate crack length
estimation.

Figure 9 shows that as the threshold increases, the BG
algorithm retains the backbone of the skeleton more accu-
rately than the traditional DSE algorithm, demonstrating
the superiority of the BG algorithm.
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 008: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
LI et al.
3325

F I G U R E 8
Streamlined skeletons generating process from
field colorful images.

F I G U R E 9
Performance comparison between BG and DSE
algorithms at various thresholds.

3.2
Evaluation criteria

This study employs root mean square error (RMSE; Alam
et al., 2020), mean absolute error (MAE; Mousavi et al.,
2022), mean bias error (MBE; Chowdhury et al., 2023), and

PA (Tong et al., 2023) as evaluation metrics to assess the
performance of the BG algorithm in measuring asphalt
pavement crack length. RMSE typically provides insights
into the mean error within a system, while MAE evaluates
the predictive power and accuracy of a model. MBE repre-
sents the bias of the model, and PA quantifies its predictive
performance. To ensure a fair and objective comparison
of model performance across different data ranges, the
normalization method is utilized to convert RMSE into
normalized RMSE (NRMSE). The calculation method for
PA is presented in Equation (6).

PA =
MAE
(𝑥1 + 𝑥2 + ⋯+ 𝑥𝑛)∕𝑛× 100%
(6)

where xi (i = 1, 2, ..., n) denotes the real value of the
length of asphalt pavement cracks. n denotes the number
of samples.

4
CRACK WIDTH ESTIMATION

4.1
Optimizing process of
OrthoBoundary algorithm

When examining numerous asphalt pavement crack image
segmentation outcomes, it is common to observe that
individual images contain multiple non-connected compo-
nents of varying sizes. The unoptimized OrthoBoundary
algorithm (Li et al., 2024) employs projection coeffi-
cients in conjunction with principal component analysis to
identify and locate boundary points for measurement, sub-
sequently calculating crack width. In this process, Canny
edge detection serves to identify crack edges for each skele-
ton point, with the detection outcome representing the
edge of the connected component associated with that
skeleton point.

However, when skeleton points are situated within the
same connected component, their edge detection out-
comes are identical, leading to redundant computations
and a significant reduction in computational efficiency.
Figure 10 provides a visual representation of the Canny
edge detection results for different connected components
and various skeleton points corresponding to the edges of
the same connected component.

To optimize the algorithm, the following three strategies
were implemented:

1. Spatial locality optimization—Initially, a spatial locality
optimization approach was integrated to avoid redun-
dant edge detection operations on skeleton points
within the same connected component. By identi-
fying whether the current skeleton point and its
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
3326
LI et al.

F I G U R E 1 0
Connectivity analysis and edge detection of
different skeleton points in the same connection component.

adjacent points reside within the same connected
component, unnecessary calculations were effectively
reduced. Empirical testing revealed that most 3024 ×
3024 resolution crack images typically exhibit four to
five connected components (subject to crack’s density),
enabling the saving of a substantial number of edge
detection computations.
2. Function replacement—While the original used “Canny
edge detection” is designed to identify edges, includ-
ing all regions with intensity changes, this approach
incurs additional computational cost due to the need for
gradient calculations. In contrast, “contour detection”
is more efficient as it identifies connected compo-
nents, making it particularly well-suited for boundary
detection, especially for binary images. As a further
enhancement, the Canny edge detection function was
substituted with the “find contours” function.
3. Parallel computing—Leveraging parallel computing,
the multiprocessing pool function was employed to
distribute tasks associated with skeleton points across
10 central processing unit execution processes. This
approach facilitates parallel computation at both the
image and skeleton point levels, thereby enhancing
overall processing speed and efficiency.

Notably, since input crack images exhibit sharp transi-
tions around boundaries, using the Canny edge detection
function would result in redundant computation with-
out improving boundary detection accuracy compared
to the contour detection method. Therefore, replacing
the “Canny edge detection” with the “contour detection”
function does not compromise the accuracy of width
measurements.

4.2
Evaluation criteria

During the assessment of the accelerated algorithm’s
performance, varied sampling interval parameters were
configured for both pre- and post-acceleration algorithms,

meticulously recording their respective execution times.
Furthermore, drawing inspiration from the length eval-
uation index, NRMSE, MAE, MBE, and PA were used
to evaluate the efficacy of the optimized OrthoBoundary
algorithm in width measurement.

5
TRAINING PROCESS FOR IMAGE
SEGMENTATION MODELS

5.1
Model selection

In this study, four DL models were utilized for pixel-level
segmentation of asphalt pavement cracks, serving as an
example to demonstrate the embedding of proposed BG
and OB algorithms, enabling fully automated crack dimen-
sion estimation. The models used were MaskFormer-ST,
FCN-HRNet, FCN-UHRNet, and PPLiteSeg-STDC2. These
models adopt an end-to-end training strategy, learning
features directly from raw images to achieve accurate
pixel-level crack segmentation.

For MaskFormer-ST model, the Swin Transformer was
selected as its backbone. The Swin Transformer incorpo-
rates a self-attention mechanism, facilitating the capture
of both global and local features. This aids in enhanc-
ing the model’s understanding of pavement structure
and crack morphological characteristics. Additionally,
the Swin Transformer backbone efficiently handles long-
distance dependencies in images, aligning well with the
features of asphalt pavement cracks.

For the FCN-HRNet model, the HRNet backbone is
competent in high-resolution feature extraction, effec-
tively capturing subtle features and texture information in
asphalt pavement images, thereby enhancing crack bound-
ary segmentation accuracy. On the other hand, for the
FCN-UHRNet model, the UHRNet backbone, based on the
U-Net encoder–decoder structure, is a lightweight high-
resolution network suitable for resource-constrained envi-
ronments. It efficiently captures local and global features
in images and performs feature fusion and up-sampling
in the decoder stage, further improving crack boundary
segmentation accuracy.

PPLiteSeg-STDC2 model utilizes the Pixel-Parallel Lite
structure, enabling efficient feature extraction and seg-
mentation operations through pixel parallel processing.
This structure enhances model inference speed while
maintaining segmentation accuracy, making it particu-
larly suitable for crack segmentation tasks in large-scale
scenes. Its STDC2 backbone is a lightweight network with
reduced model parameters and computational complexity.
This backbone reduces computational costs while preserv-
ing superior performance, making it suitable for image
segmentation tasks in resource-constrained environments.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
LI et al.
3327

TA B L E 4
Performance comparison of image segmentation models on various datasets.

Model/method
Dataset
Results

METUCrack
MIoU = 55.19%, precision = 71.13%, recall = 72.87%

BiseNet V2 + HSegModel (Meng
et al., 2023)

SBGCrack
MIoU = 78.69%, precision = 88.07%, recall = 88.30%

CrackTree260
F-measure = 94.48%

ThinCrack U-Net
(Siriborvornratanakul, 2023)

SCDeepLab (Zhou et al., 2023)
Proprietary tunnel lining crack dataset
MIoU = 77.41%, mean pixel accuracy = 84.42%

STCNet II (Ye et al., 2023)
Proprietary slab track damage dataset
Training set IOU = 84.94%, validation set IOU = 84.94%,
test set IOU = 81.07%

Pavementscape
PA = 75.67%, MIoU = 60.34%, ECE = 17.04%

Evidential segmentation
transformer (Tong et al., 2023)

Crack500
PA = 82.84%, MIoU = 65.98%, ECE = 11.24%

CrackDataset
PA = 99.32%, MIoU = 86.51%, ECE = 2.64%

Abbreviations: MIoU, mean intersection over union; PA, prediction accuracy.

During the model selection process, the models’ fea-
ture capture capabilities, computational efficiency, and
suitability for various scenarios were comprehensively
evaluated to ensure accurate segmentation of cracks.

Notably, a review of recent literature reveals that numer-
ous proposed image segmentation models have demon-
strated exceptional performance across various crack
datasets. Table 4 presents the top results from some of
these representative studies. In this context, the BG and
OB algorithms introduced in this study are designed
to integrate seamlessly with these segmentation models.
Consequently, if a more effective segmentation model is
identified for a specific dataset, either now or in the
future, it is recommended to replace the models used
here with that model to enhance crack segmentation
accuracy.

5.2
Data pre-processing

First, the “cracks” in 761 images obtained from the on-site
crack survey were labeled, and these annotations served as
the sole identification labels in model training. To elimi-
nate potential or any subjective bias from manual dataset
division, the data were randomly arranged and allocated
to the training, validation, and test sets in a ratio of 8:1:1.
To enhance data diversity, prevent model overfitting, and
improve the model’s generalization and adaptability, a
standardized set of image augmentation techniques was
applied to the dataset. These operations were detailed
in Table 5. Following the augmentation procedures out-
lined in Table 5, the dataset was fed into four models for
training. Notably, many augmentation steps were executed
with probabilities below 100%, leading to variations in the
training data input during each iteration. The final seg-
mentation results were averaged across multiple training
sessions.

5.3
Training parameters and process

The MaskFormer-ST model was trained using the AdamW
optimizer (Loshchilov & Hutter, 2019), a variant of the
Adam optimizer that integrates a weight attenuation term
to mitigate overfitting. With a learning rate of 6.0e−5 and
a weight decay rate of 0.01, the model parameters are
heavily regularized during optimization to control model
complexity and prevent overfitting. Additionally, a polyno-
mial decay learning rate scheduler was employed, which
initially linearly increases the learning rate from a small
value to the specified initial learning rate, aiding in stabi-
lizing the model’s learning process during the initial stages
of training. The initial learning rate gradually rose from
6.0e−11 to 6.0e−5 and then decayed to zero with a power of
0.9. This strategy allows for finer parameter adjustments in
later training stages, facilitating convergence toward opti-
mal solutions. The utilized loss function was MaskFormer-
Loss, comprising two categories of losses and a terminator
loss, catering to tasks necessitating sequence classification
and termination determination. By setting the terminator
coefficient to 0.1, a balanced weighting between category
loss and terminator loss during training was achieved,
effectively guiding the model learning process.

For the FCN and PPLiteSeg-STDC2 models, stochas-
tic gradient descent served as the optimizer, with a
momentum set to 0.9 to enhance stability and expedite
convergence during parameter updates. The weight decay
rate was set to 4.0e−5. The learning rate scheduler adopted
the PolynomialDecay (Borichev & Tomilov, 2010) strategy,
gradually reducing the learning rate through power
decay and facilitating gradual convergence to optimal
solutions during training. The initial learning rate started
at 0.01 and decayed to zero as the number of training
steps increased with a power of 0.9. The employed loss
function was CrossEntropyLoss (Ho & Wookey, 2020),
well-suited for image segmentation tasks as it effectively
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
3328
LI et al.

TA B L E 5
Summary of data augmentation techniques and execution probabilities.

Data augmentation step
Specific operation
Execution probability

Random scaling
Scale images within a range of 50% to 200%
100%

Random cropping
Randomly crop images to a size of 1024 × 512 pixels
100%

Random horizontal flipping
Flip images horizontally
50%

Brightness adjustment
Adjust brightness within the range of 60% to 140%
50%

Contrast adjustment
Adjust contrast within the range of 60% to 140%
50%

Saturation adjustment
Adjust saturation within the range of 60% to 140%
50%

Normalization
Apply mean and standard deviation normalization
100%

measures the disparity between model output and real
labels, aiding the model in learning accurate segmentation
boundaries.

Moreover, a uniform batch size of two and a maxi-
mum of 20,000 iterations were set for all models to ensure
sufficient training duration for enhanced performance.

5.4
Evaluation criteria

The common object detection performance metrics were
employed to evaluate the performance of the four image
segmentation models, encompassing precision, recall, F1-
score, and mean intersection over union (MIoU; Ni et al.,
2019). These metrics are specifically designed to assess
the model’s capability in accurately classifying pixels or
regions of interest, considering true positives, false posi-
tives, true negatives, and false negatives. By utilizing these
evaluation indicators, the objective was to comprehen-
sively assess the performance of each model and select the
image segmentation model that best aligns with our task
requirements.

6
RESULTS AND DISCUSSION

In this section, a comparative analysis of the segmentation
performance of the four DL models is presented. Addition-
ally, the calculation capability of length and width utilizing
both the BG algorithm and the enhanced OrthoBoundary
algorithm was analyzed, based on the outcomes of image
segmentation.

6.1
Performance of four DL models

For clarity, the DL models were denoted as follows:
Model 1 (MaskFormer-ST), Model 2 (FCN-HRNet), Model
3 (FCN-UHRNet), and Model 4 (PPLiteSeg-STDC2). This
subsection highlighted several representative visualization
results of crack image segmentation achieved by the four

F I G U R E 11
Typical samples segmented by four machine
learning models, (a) and (b) represent transverse cracks, (c)
represents a longitudinal crack, (d)–(f) represent net-shaped cracks.
For the background, (a)–(c) and (f) include several leaves, (b)
includes yellow traffic lines, and (c) includes a slender shadow.

distinct models as illustrated in Figure 11. Additionally, the
evaluation metrics are detailed in Table 6.

The image segmentation’s visual features depicted in
Figure 11 reveal that all four models exhibit a relatively
accurate elimination of background from various impuri-
ties in the background image on crack features. However,
each model exhibits varying degrees of feature loss or
recognition errors. Notably, Model 1, with its transformer-
based architecture, effectively captures global context but
tends to lose finer details necessary for accurate crack iden-
tification. In contrast, Model 4 may introduce redundant
features due to its lightweight structure, which prioritizes
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
LI et al.
3329

TA B L E 6
Performance comparison of four image
segmentation models on the crack’s test dataset.

Criteria
Model
Precision
Recall
F1-score
MIoU

Model 1
0.833
0.848
0.841
0.755

Model 2
0.901
0.854
0.877
0.780

Model 3
0.871
0.846
0.858
0.802

Model 4
0.858
0.807
0.829
0.745

Abbreviations: MIoU, mean intersection over union.

speed over detailed feature extraction. This can lead to less
precise segmentation in complex backgrounds.

Benefiting from high-resolution and U-shaped architec-
tures, Models 2 and 3 retain balanced features. Considering
that the dataset encompasses eight different road sections,
varying lighting conditions, viewing angles, and dry and
wet backgrounds, along with interference from lane lines,
leaves, shadows, and other impurities, it is evident that
Models 2 and 3 demonstrate superior robustness compared
to Models 1 and 4.

Model 3, which builds on Model 2’s framework with
a U-shaped architecture similar to U-Net, enhances the
model’s ability to integrate global and local features across
multiple scales. This structure allows it to capture fine
details more effectively, resulting in the highest MIoU.
However, this emphasis on detail might come at a slight
cost to precision and F1-score, suggesting that Model 3
is particularly well-suited for applications requiring pre-
cise pixel-level segmentation, such as quantifying asphalt
pavement crack dimensions.

While Models 1 and 4 also perform commendably, they
fall slightly behind Models 2 and 3 in key metrics, empha-
sizing the importance of advanced architectural designs
like high-resolution networks and U-shaped structures in
robust crack detection. This conclusion aligns with the
results depicted in Figure 11 and suggests potential areas
for further refinement in Models 1 and 4.

6.2
Length measurement

6.2.1
Performance evaluation for crack
length prediction

This study compares the performance of the BG algo-
rithm across results obtained from four image seg-
mentation models: MaskFormer-ST, FCN-HRNet, FCN-
UHRNet, and PPLiteSeg-STDC2. For clarity, the DL mod-
els integrated BG algorithm were denoted as follows:
Model 1-BG (MaskFormer-ST-BG), Model 2-BG (FCN-
HRNet-BG), Model 3-BG (FCN-UHRNet-BG), and Model
4-BG (PPLiteSeg-STDC2-BG).

Evaluation metrics including NRMSE, MAE, MBE, and
PA are utilized as evaluation indicators, with the width
estimation results presented in Table 7. Additionally, to fur-
ther investigate the impact of various asphalt pavement
crack types on fully automated length estimation results,
asphalt pavement cracks were categorized into three
types (transverse cracks, longitudinal cracks, and network
cracks). Subsequently, NRMSE, MAE, MBE, and PA were
employed as evaluation indices to investigate the impact
of the “type + model” factor on the fully automated length
measurement facilitated by the integrated algorithms. The
comprehensive results are outlined in Table 8.

As observed from Table 7, Model 1-BG demonstrates
superior performance in terms of NRMSE, MAE, and
PA metrics. However, its largest positive MBE value sug-
gests a tendency to overestimate the true value, compared
to other models. This indicates that Model 1-BG might
have prioritized prediction ability and accuracy, poten-
tially leading to systematic bias. This outcome is attributed
to the self-attention mechanism, Swin Transformer archi-
tecture, embedded within Model 1-BG, enabling better
capture of long-range dependencies in the image, and
thereby enhancing crack length estimation accuracy. How-
ever, this may have led to overfitting of the data, resulting
in a slightly higher systematic bias, as indicated by the
large positive MBE value.

Conversely, Model 4-BG exhibits poorer performance
across NRMSE, MAE, and PA metrics. This could be
attributed to its adoption of a lightweight network struc-
ture, facilitating more accurate segmentation and mea-
surement at crack edges. However, due to its lower com-
plexity, Model 4-BG might struggle to effectively capture
global features in the image, resulting in overall perfor-
mance slightly inferior to other models. Notably, Model
4-BG demonstrates a small MBE of 23.1, indicating rel-
atively accurate predictions at the average level without
significant systematic deviation.

In contrast, Models 2-BG and 3-BG achieve a balance
across the four evaluation indicators, showing stable per-
formance. This balance could stem from their effective
extraction of both local and global features and their adapt-
ability to cracks of varying scales. Consequently, Models
2-BG and 3-BG do not sacrifice significant systematic devi-
ation in pursuit of higher PA and stability. Moreover,
as neither Model 2-BG nor Model 3-BG exhibit signs of
overfitting, they do not demonstrate strong systematic bias.

In Table 8, the running results of the integrated algo-
rithms reveal notable observations regarding crack length
measurement accuracy. Particularly, models 2-BG, 3-BG,
and 4-BG demonstrate higher precision in PA for net-
shaped cracks, compared to transverse and longitudinal
cracks. Although model 1-BG does not exhibit the highest
PA for net-shaped cracks, its accuracy still reaches a
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
3330
LI et al.

TA B L E 7
Performance comparison of four crack length measurement models based on image segmentation results.

Mean absolute
error (MAE)

Criteria
Model

Normalized root mean
square error (NRMSE)

Mean bias error
(MBE)

Prediction
accuracy (PA)

Model 1-BG
0.077
667.7
404.4
82.71%

Model 2-BG
0.092
803.1
−108.2
80.21%

Model 3-BG
0.103
867.1
−165.1
78.55%

Model 4-BG
0.110
957.1
23.1
76.22%

TA B L E 8
Comparison of the length measurement
performance of the models for different types of cracks.

Criteriaa Model
and type
NRMSE
MAE
MBE
PA

Model 1-BG
T
0.102
549.60
385.42
82.25%

L
0.124
498.37
193.27
85.44%

N
0.090
850.51
476.96
83.44%

Model 2-BG
T
0.123
746.11
−80.13
75.90%

L
0.203
760.09
−410.00
77.69%

N
0.100
940.73
−129.48
82.84%

Model 3-BG
T
0.123
722.35
−118.00
76.00%

L
0.270
1139.28
−238.13
78.14%

N
0.113
1027.95
123.67
81.46%

Model 4-BG
T
0.172
857.39
−356.95
72.31%

L
0.295
1290.68
−39.81
75.23%

N
0.125
1162.78
131.06
78.78%

aT represents transverse crack, L represents longitudinal crack, and N
represents net-shaped crack.

notable 83.44%. This phenomenon can be attributed to
the characteristics of net-shaped cracks, which typically
emerge during the further deterioration of transverse
or longitudinal cracks. Consequently, net-shaped cracks
tend to be longer, and wider, and possess more distinct
features in images, facilitating easier segmentation and
measurement.

Furthermore, the performance of integrated algorithms
indicates higher length measurement accuracy for longi-
tudinal cracks compared to transverse cracks. This trend
could be explained by the common occurrence of longitu-
dinal cracks at construction joints, where lower strength
often leads to wider and more severe longitudinal cracks.
In image processing, wider cracks tend to yield more
favorable segmentation outcomes.

Additionally, the NRMSE for longitudinal cracks tends
to be larger than that of other crack types, emerging as a
primary factor influencing model average error. This vari-
ation may stem from the smaller number of longitudinal
cracks in the dataset, compared to other types, resulting
in insufficient diversity during training and consequently
larger average errors in measurement outcomes.

Overall, Model 1-BG exhibits the lowest MAE, indicat-
ing its superior performance and resilience to outliers.

However, the influence of crack type on length estimation
offset, as indicated by MBE, appears to be irregular.

In conclusion, different models highlight distinct advan-
tages for diverse types of cracks. In particular, Model
1-BG demonstrates the most comprehensive performance
in measuring different crack lengths. While all the models
perform better in measuring longitudinal and net-shaped
cracks than transverse cracks, enhancing sample diversity
during training could further improve its accuracy.

To highlight the crack length prediction abilities of vari-
ous BG algorithms integrated DL models, the comparison
between four sets of measurement values and true values
was graphically shown in Figure 12.

6.2.2
Speed testing

In this study, crack length calculations were conducted uti-
lizing a laptop with an AMD Ryzen 7 Mobile 4800 driver,
8 GB of random access memory, a 512 GB solid-state drive,
and an RTX 2060 graphics adapter. To evaluate the com-
putational cost and time of the BG algorithm, tests were
performed on 10 datasets with different resolutions, each
containing 761 crack images. The average speed of length
estimation for each image is shown in Figure 13.

As depicted in Figure 13, the time required for length
estimation increases with image resolution. While the
algorithm currently encounters challenges in real-time
processing of high-resolution images, it has demonstrated
potential for real-time crack length quantification in low-
resolution datasets, surpassing other methods (Shen et al.,
2011, 2013). Furthermore, the efficient performance of the
BG algorithm on low-end devices highlights its practicality
and scalability, indicating broader potential for real-world
applications.

6.3
Width measurement

6.3.1
Speed of optimized OrthoBoundary
algorithm

Crack width estimation was carried out utilizing the
same computer configuration employed for crack length
```

[EXTRACTION_LIMITATION: physical PDF page 014: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 015

```text
LI et al.
3331

F I G U R E 1 2
Crack length estimations using various BG algorithm integrated deep learning (DL) models.

estimation. The utilized dataset consisted of 761 binary
images of asphalt pavement cracks with a resolution of
3024 × 3024 pixels. Subsequently, the performance of the
OrthoBoundary algorithm was evaluated both before and
after optimization across various sampling intervals. The
results are illustrated in Figure 14.

The sampling interval parameter represents the fre-
quency at which principal component analysis conducts
width estimations along crack skeleton points, thereby reg-
ulating the number of width estimations performed (Li
et al., 2024). As described in Figure 14, the accelerated
OrthoBoundary algorithm significantly reduces computa-
tion time, leading to a marked enhancement in compu-
tational efficiency. Notably, the algorithm demonstrates
a speed improvement of up to 9.1 times when employ-

ing smaller sampling intervals. However, as the sampling
interval increases, there is a slight diminishing return on
the optimization effect of the algorithm. This phenomenon
is due to certain fixed time-consuming image process-
ing routines that cannot be fully optimized. Nonethe-
less, the optimized algorithm consistently achieves a
speedup of no less than 1.7 times, even in the worst-case
scenario.

In summary, the optimized OrthoBoundary algorithm
primarily benefits from reduced algorithmic complex-
ity, resulting in substantial savings in computational
resources. This enhancement notably accelerates the exe-
cution speed of the algorithm in crack detection and
assessment, crucial for meeting the rapid batch process-
ing demands of the extensive crack data accumulated
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
3332
LI et al.

F I G U R E 1 3
Processing time as a function of image resolution.

F I G U R E 14
Speed comparison before and after
OrthoBoundary algorithm optimization, the numbers in the circle
indicate relative speed improvement after each optimization.

by current road inspection departments. Additionally, the
optimized algorithm contributes to energy conservation,
thereby promoting efficient management practices in road
engineering endeavors.

6.3.2
Practical application of measuring
asphalt pavement cracks’ average width

In engineering practice, it is common to manually mea-
sure the width of cracks at multiple locations and then
calculate the average width to determine the mean width
of a crack. Despite the inherent subjectivity and potential
measurement errors associated with this method, it is
still widely regarded as an effective means of obtaining
the true average width of cracks. Building upon this the-

TA B L E 9
OrthoBoundary algorithm width measurement
performance based on different image segmentation results.

Criteria
Model
NRMSE
MAE
MBE
PA

Model 1-OB
0.026
7.685
−6.186
75.92%

Model 2-OB
0.023
4.883
1.671
84.32%

Model 3-OB
0.020
4.489
−0.029
85.55%

Model 4-OB
0.034
7.361
6.121
76.92%

oretical assumption, this study adopted a fully automated
approach to measure crack widths. Initially, the four DL
models were employed to segment 761 images of cracks
from eight road sections. Subsequently, the optimized
OrthoBoundary algorithm was utilized to compute the
crack widths automatically. The automated measurements
were then compared against manual measurements to
evaluate the performance of the fully automated width
measurement model. For clarity, the DL models integrated
optimized OrthoBoundary algorithm were denoted as
follows: Model 1-OB (MaskFormer-ST-OrthoBoundary),
Model 2-OB (FCN-HRNet-OrthoBoundary), Model 3-
OB (FCN-UHRNet-OrthoBoundary), and Model 4-OB
(PPLiteSeg-STDC2-OrthoBoundary).
The
associated
results are presented in Table 9.

It is evident from Table 9 that both Model 2-OB and
Model 3-OB exhibit superior performance, compared to
Model 1-OB and Model 4-OB, with all indicator’s signifi-
cant advantages over the latter two models. It is observed
upon comparing Model 2-OB with Model 3-OB that all
indicators of Model 3-OB are slightly better than those
of Model 2-OB. Notably, the absolute value of MBE for
Model 3-OB is the smallest, indicating the smallest overall
deviation in the width data calculated by Model 3-OB.

These results can be attributed to the utilization of
HRNet and UHRNet structures in Model 2-OB and Model
3-OB, respectively. These structures enable the models
to effectively process high-resolution images, and cap-
ture subtle features and texture information in asphalt
pavement crack images, thereby enhancing segmenta-
tion accuracy. Additionally, the flexibility of HRNet and
UHRNet network structures allows them to adapt bet-
ter to diverse types and shapes of cracks, compared
to Model 1-OB and Model 4-OB. These structures pos-
sess stronger feature extraction and learning capabili-
ties, enabling them to capture the complex morpholog-
ical characteristics of cracks and improve segmentation
effectiveness.

To highlight the crack width prediction abilities of var-
ious OrthoBoundary algorithm integrated DL models, the
comparison between predicted values and actual values
for various models with test datasets is shown in Figure 15.
It is worth mentioning that the fully automated width
```

## PDF Page 017

```text
LI et al.
3333

F I G U R E 1 5
Average crack width estimations using various optimized OrthoBoundary algorithm integrated DL models.

estimation model may be subject to two potential sources
of error: (1) image segmentation error and (2) BG width
estimation algorithm error. The average accuracy of the OB
algorithm has been quantified at 90.10% (Li et al., 2024).

7
CONCLUSION

The study commenced by developing a novel BG algo-
rithm, designed specifically for the rapid and accurate
estimation of asphalt pavement crack lengths. Subse-
quently, optimization efforts are directed toward the speed
enhancement of the OrthoBoundary algorithm, originally
proposed by Li et al. (2024), intended for highly complex
crack quantification. This optimization facilitated rapid
and accurate estimation of asphalt pavement crack widths.

Integrating these two algorithms into the MaskFormer-
ST, FCN-HRNet, FCN-UHRNet, and PPLiteSeg-STDC2
models separately, four hybrid models were yielded. These
models were then utilized to assess the performance of
BG and OrthoBoundary algorithms based on four distinct
image segmentation outcomes.

To support this study, a dataset comprising 761 images of
cracks from eight flexible asphalt pavement sections was
collected, alongside on-site manual width measurements
for each crack. The following conclusions were drawn from
the results:

Regarding the selection of image segmentation models
for crack length estimation, the MaskFormer-ST model is
recommended as it exhibited the best visual effects among
the segmentation results, achieving a length estimation
accuracy of 82.71% when combined with the BG algorithm.
```

## PDF Page 018

```text
3334
LI et al.

Second, the FCN-HRNet model is suggested, as its PA
exceeds 80% when combined with the BG algorithm.

For crack width estimation, it is recommended to
utilize the FCN-HRNet and FCN-UHRNet models, which
achieved prediction accuracies of 84.32% and 85.55%,
respectively, and achieved superior performance across
key evaluation metrics such as NRMSE, MAE, and MBE
when integrated with the optimized OrthoBoundary
algorithm.

Moreover, the development of the BG algorithm and
the optimization of the OB algorithm were designed with
future integration in mind, allowing for seamless fusion
with other image segmentation models. This approach
ensures that if a more effective segmentation model is iden-
tified, either presently or in the future, it can be substituted
for the models currently employed to further enhance the
accuracy of crack segmentation and dimension estimation.

With the foundational goal of refining automated crack
dimensions estimation, our forthcoming research endeav-
ors will concentrate on enhancing accuracy, augmenting
processing speed, and achieving real-time quantification.
Future research can be divided into the following two
primary directions:

1. Persistent optimization of the computational efficiency
of the OrthoBoundary algorithm and BG algorithm.
2. Acknowledging the substantial impact of image seg-
mentation quality on algorithmic accuracy, the focus
can be on exploring more precise asphalt pavement
image segmentation algorithms to enhance the accu-
racy of a fully automated estimation process.

AC K N OW L E D G M E N T S
This study was supported by the National Natural Sci-
ence Foundation of China (No. U2333216). The authors
gratefully acknowledge their financial support.

R E F E R E N C E S

Acosta-Mendoza, N., Gago-Alonso, A., Carrasco-Ochoa, J. A.,

Martínez-Trinidad, J. F., & Medina-Pagola, J. E. (2016). Improv-
ing graph-based image classification by using emerging patterns
as attributes. Engineering Applications of Artificial Intelligence, 50,
215–225.
Alam, K. M. R., Siddique, N., & Adeli, H. (2020). A dynamic ensem-

ble learning algorithm for neural networks. Neural Computer &
Application, 32, 8675–8690.
Asadi Shamsabadi, E., Xu, C., Rao, A. S., Nguyen, T., Ngo, T., &

Dias-da-Costa, D. (2022). Vision transformer-based autonomous
crack detection on asphalt and concrete surfaces. Automation in
Construction, 140, 104316.
Asian, C., & Tari, S. (2005). An axis-based representation for recog-

nition. Tenth IEEE International Conference on Computer Vision
(ICCV’05) Volume 1, Beijing, China (pp. 1339–1346).

Bai, X., & Latecki, L. J. (2007). Discrete skeleton evolution. In A.

L. Yuille, S.-C. Zhu, D. Cremers, & Y. Wang (Eds.) Energy mini-
mization methods in computer vision and pattern recognition (pp.
362–374). Springer Berlin Heidelberg.
Bai, X., Latecki, L., & Liu, W. (2007). Skeleton pruning by con-

tour partitioning with discrete curve evolution. IEEE Transac-
tions on Pattern Analysis and Machine Intelligence, 29(3), 449–
462.
Beristain, A., Graña, M., & Gonzalez, A. I. (2012). A pruning

algorithm for stable Voronoi skeletons. Journal of Mathematical
Imaging and Vision, 42(2-3), 225–237.
Borichev, A., & Tomilov, Y. (2010). Optimal polynomial decay of func-

tions and operator semigroups. Mathematische Annalen, 347(2),
455–478.
Chen, Q., Huang, Y., Sun, H., & Huang, W. (2021). Pavement

crack detection using hessian structure propagation. Advanced
Engineering Informatics, 49, 101303.
Choi, H. I., Choi, S. W., & Moon, H. P. (1997). Mathematical theory of

medial axis transform. Pacific Journal of Mathematics, 181, 57–88.
Chowdhury, S., Li, F., Stubbings, A., New, J., Garg, A., Correa, S.,

& Bacabac, K. (2023). Bias correction in urban building energy
modeling for Chicago using machine learning. 2023 Fourth Inter-
national Conference on Intelligent Data Science Technologies and
Applications (IDSTA), Kuwait, Kuwait (pp. 91–98).
Drechsler, K., & Laura, C. O. (2010). Hierarchical decomposition of

vessel skeletons for graph creation and feature extraction. 2010
IEEE International Conference on Bioinformatics and Biomedicine
(BIBM), Hong Kong, China (pp. 456–461).
Du, H., Wei, L., Dimitrova, V., Magee, D., Clarke, B., Collins, R.,

Entwisle, D., Eskandari Torbaghan, M., Curioni, G., Stirling, R.,
Reeves, H., & Cohn, A. G. (2023). City infrastructure ontologies.
Computers, Environment and Urban Systems, 104, 101991.
Duan, H., Wang, J., Liu, X., & Liu, H. (2008). A scheme for morpho-

logical skeleton pruning. 2008 IEEE International Symposium on
IT in Medicine and Education, Xiamen, China (pp. 1112–1117).
Eskandari Torbaghan, M., Kaddouh, B., Abdellatif, M., Metje, N.,

Liu, J., Jackson, R., Rogers, C. D. F., Chapman, D. N., Fuentes,
R., Miodownik, M., Richardson, R., & Purnell, P. (2019). Robotic
and autonomous systems for road asset management: A posi-
tion paper. Proceedings of the Institution of Civil Engineers—Smart
Infrastructure and Construction, 172(2), 83–93.
Hallé, F., Oldeman, R. A. A., Tomlinson, P. B., & Tomlinson, P.

B. (1978). Tropical trees and forests: An architectural analysis.
Springer.
Ho, Y., & Wookey, S. (2020). The real-world-weight cross-entropy loss

function: Modeling the costs of mislabeling. IEEE Access, 8, 4806–
4813.
Karimipour, F., Ghandehari, M., & Ledoux, H. (2013). Watershed

delineation from the medial axis of river networks. Computers &
Geosciences, 59, 132–147.
Khan, N. A., Lyon, O. A. S., Eramian, M., & McQuillan, I. (2020). A

novel technique combining image processing, plant development
properties, and the Hungarian algorithm, to improve leaf detec-
tion in maize. 2020 IEEE/CVF Conference on Computer Vision and
Pattern Recognition Workshops (CVPRW), Seattle, WA, USA (pp.
330–339). https://doi.org/10.1109/CVPRW50498.2020.00045
Kim, B., & Cho, S. (2019). Image-based concrete crack assess-

ment using mask and region-based convolutional neural network.
Structural Control and Health Monitoring, 26(6), e2381.
```

## PDF Page 019

```text
LI et al.
3335

Krinidis, S., & Chatzis, V. (2009). A skeleton family generator via

physics-based deformable models. IEEE Transactions on Image
Processing, 18(1), 1–11.
Li, Z., Miao, Y., Eskandari Torbaghan, M., Zhang, H., & Zhang,

J. (2024). Semi-automatic crack width measurement using an
OrthoBoundary algorithm. Automation in Construction, 158,
105251.
Li, Z., Eskandari Torbaghan, M., Zhang, T., Qin, X., Li, W., Li, Y., &

Zhang, J. (2024). An automated 3D crack severity assessment using
surface data for improving flexible pavement maintenance strate-
gies. IEEE Transactions on Intelligent Transportation Systems,
25(9), 1–14.
Liu, H., Wu, Z.-H., Zhang, X., & Hsu, D. F. (2013). A skeleton prun-

ing algorithm based on information fusion. Pattern Recognition
Letters, 34(10), 1138–1145.
Liu, J., Yang, X., Lau, S., Wang, X., Luo, S., Lee, V. C., &

Ding, L. (2020). Automated pavement crack detection and seg-
mentation based on two-step convolutional neural network.
Computer-Aided Civil and Infrastructure Engineering, 35(11), 1291–
1305.
Loshchilov, I., & Hutter, F. (2019). Decoupled weight decay regulariza-

tion. https://doi.org/10.48550/arXiv.1711.05101
Meng, S., Gao, Z., Zhou, Y., He, B., & Djerrad, A. (2023).

Real-time automatic crack detection method based on drone.
Computer-Aided Civil and Infrastructure Engineering, 38, 849–
872.
Mousavi, M., Manshadi, M. D., Soltani, M., Kashkooli, F. M.,

Rahmim, A., Mosavi, A., Kvasnica, M., Atkinson, P. M., Kovács,
L., Koltay, A., Kiss, N., & Adeli, H. (2022). Modeling the efficacy of
different anti-angiogenic drugs on treatment of solid tumors using
3D computational modeling and machine learning. Computers in
Biology and Medicine, 146, 105511.
Moussa, G., & Hussain, K. (2011). A new technique for automatic

detection and parameters estimation of pavement crack. 4th Inter-
national Multi-Conference on Engineering Technology Innovation,
Orlando, FL.
Ni, F., Zhang, J., & Chen, Z. (2019). Zernike-moment measurement of

thin-crack width in images enabled by dual-scale deep learning.
Computer-Aided Civil and Infrastructure Engineering, 34(5), 367–
384.
Oliveira, H., & Correia, P. L. (2013). Automatic road crack detection

and characterization. IEEE Transactions on Intelligent Transporta-
tion Systems, 14(1), 155–168.
Payab, M., Abbasina, R., & Khanzadi, M. (2019). A brief review and a

new graph-based image analysis for concrete crack quantification.
Archives of Computational Methods in Engineering, 26(2), 347–
365.
Qiu, S., Wang, W., Wang, S., & Wang, K. C. P. (2017). Methodol-

ogy for accurate AASHTO PP67-10–based cracking quantification
using 1-mm 3D pavement images. Journal of Computing in Civil
Engineering, 31(2), 04016056.
Sebastian, T. B., Klein, P. N., & Kimia, B. B. (2004). Recognition of

shapes by editing their shock graphs. IEEE Transactions on Pattern
Analysis and Machine Intelligence, 26(5), 550–571. https://doi.org/
10.1109/TPAMI.2004.1273924
Shen, W., Bai, X., Hu, R., Wang, H., & Jan Latecki, L. (2011). Skele-

ton growing and pruning with bending potential ratio. Pattern
Recognition, 44(2), 196–209.

Shen, W., Bai, X., Yang, X., & Latecki, L. J. (2013). Skeleton pruning

as trade-off between skeleton simplicity and reconstruction error.
Science China Information Sciences, 56(4), 1–14.
Siriborvornratanakul, T. (2023). Pixel-level thin crack detection on

road surface using convolutional neural network for severely
imbalanced data. Computer-Aided Civil and Infrastructure Engi-
neering, 38, 2300–2316.
Steger, C. (1998). An unbiased detector of curvilinear structures. IEEE

Transactions on Pattern Analysis and Machine Intelligence, 20(2),
113–125.
Tang, C. (1997). Numerical simulation of progressive rock failure and

associated seismicity. International Journal of Rock Mechanics and
Mining Sciences, 34(2), 249–261.
Tang, Y., Huang, Z., Chen, Z., Chen, M., Zhou, H., Zhang, H., & Sun,

J. (2023). Novel visual crack width measurement based on back-
bone double-scale features for improved detection automation.
Engineering Structures, 274, 115158.
Tong, Z., Ma, T., Zhang, W., & Huyan, J. (2023). Evidential trans-

former for pavement distress segmentation. Computer-Aided Civil
and Infrastructure Engineering, 38, 2317–2338.
(James) Tsai, Y.-C., Jiang, C., & Huang, Y. (2014). Multiscale

crack fundamental element model for real-world pavement crack
classification. Journal of Computing in Civil Engineering, 28(4),
04014012.
Van Eede, M., Macrini, D., Telea, A., Sminchisescu, C., & Dickinson,

S. S. (2006). Canonical skeletons for shape matching. 18th Interna-
tional Conference on Pattern Recognition (ICPR’06), Hong Kong,
China (pp. 64–69).
Wang, W., Zhang, A., Wang, K. C. P., Braham, A. F., & Qiu, S. (2018).

Pavement crack width measurement based on Laplace’s equa-
tion for continuity and unambiguity. Computer-Aided Civil and
Infrastructure Engineering, 33(2), 110–123.
Weng, X., Huang, Y., & Wang, W. (2019). Segment-based pave-

ment crack quantification. Automation in Construction, 105,
102819.
Wieser, E., Seidl, M., & Zeppelzauer, M. (2017). A study on skele-

tonization of complex petroglyph shapes. Multimedia Tools and
Applications, 76(6), 8285–8303.
yatengLG, Alias-z, & horffmanwang. (2023). ISAT with segment any-

thing: Image segmentation annotation tool with segment anything.
https://github.com/yatengLG/ISAT_with_segment_anything
Ye, W., Ren, J., Zhang, A. A., & Lu, C. (2023). Automatic pixel-

level crack detection with multi-scale feature fusion for slab
tracks. Computer-Aided Civil and Infrastructure Engineering, 38,
2648–2665.
Zhang, A. A., Wang, K. C. P., Liu, Y., Zhan, Y., Yang, G., Wang, G.,

Yang, E., Zhang, H., Dong, Z., He, A., Xu, J., & Shang, J. (2022).
Intelligent pixel-level detection of multiple distresses and surface
design features on asphalt pavements. Computer-Aided Civil and
Infrastructure Engineering, 37(13), 1654–1673.
Zhang, Y., Chen, C., Wu, Q., Lu, Q., Zhang, S., Zhang, G.,

& Yang, Y. (2018). A kinect-based approach for 3D pave-
ment surface reconstruction and cracking recognition. IEEE
Transactions on Intelligent Transportation Systems, 19(12), 3935–
3946.
Zhang, T. Y., & Suen, C. Y. (1984). A fast parallel algorithm for thin-

ning digital patterns. Image Processing and Computer Vision, 27(3),
236–239.
```

## PDF Page 020

```text
3336
LI et al.

Zheng, Y., Gao, Y., Lu, S., & Mosalam, K. M. (2022). Multi-

stage semisupervised active learning framework for crack
identification,
segmentation,
and
measurement
of
bridges.
Computer-Aided Civil and Infrastructure Engineering, 37(9),
1089–1108.
Zhou, Z., Zhang, J., & Gong, C. (2023). Hybrid semantic segmentation

for tunnel lining cracks based on Swin Transformer and convo-
lutional neural network. Computer-Aided Civil and Infrastructure
Engineering, 38(17), 2491–2510.

How to cite this article: Li, Z., Zhang, T., Miao,
Y., Zhang, J., Torbaghan, M. E., He, Y., & Dai, J.
(2024). Automated quantification of crack length
and width in asphalt pavements. Computer-Aided
Civil and Infrastructure Engineering, 39, 3317–3336.
https://doi.org/10.1111/mice.13344
```
