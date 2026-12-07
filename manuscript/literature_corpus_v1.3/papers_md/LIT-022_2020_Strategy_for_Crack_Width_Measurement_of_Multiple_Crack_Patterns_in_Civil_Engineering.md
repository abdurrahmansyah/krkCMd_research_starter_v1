---
paper_id: "LIT-022"
original_filename: "2020 Strategy for Crack Width Measurement of Multiple Crack Patterns in Civil Engineering Material Testing Using a Monocular Image Sequence Analysis.pdf"
original_relative_path: "papers/2020 Strategy for Crack Width Measurement of Multiple Crack Patterns in Civil Engineering Material Testing Using a Monocular Image Sequence Analysis.pdf"
original_pdf_sha256: "5bd8d5245468cab5cf56bf48fa130762bf2bc529a0d1eb5aa9fabfce60634593"
title: "Strategy for Crack Width Measurement of Multiple Crack Patterns in Civil Engineering Material Testing Using a Monocular Image Sequence Analysis"
authors: "Liebold, F. and Maas, H.-G."
year: 2020
journal_or_conference: "PFG – Journal of Photogrammetry, Remote Sensing and Geoinformation Science"
doi: "10.1007/s41064-020-00103-2"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
PFG (2020) 88:219–238 
https://doi.org/10.1007/s41064-020-00103-2

ORIGINAL ARTICLE

DGPF

Strategy for Crack Width Measurement of Multiple Crack Patterns 
in Civil Engineering Material Testing Using a Monocular Image 
Sequence Analysis

F. Liebold1 · H.‑G. Maas1

Received: 11 September 2019 / Accepted: 4 February 2020 / Published online: 26 February 2020 
© The Author(s) 2020

Abstract
An image sequence analysis procedure is developed to quantitatively analyze complex multiple crack patterns in tension tests 
of fiber-reinforced composite specimens. Planar textured surfaces of such specimens can be observed with a monocular image 
sequence using a camera of suitable spatial and temporal resolution. Due to the narrow crack paths, a dense high-precision 
displacement vector field is computed applying least-squares image matching techniques. Some uniformly distributed match-
ing points are triangulated into a mesh. To measure deformations, principal strains and crack widths are computed for each 
face. Stretched triangles presumably containing one or multiple cracks are subdivided into three new triangles in order to 
densify the mesh in critical regions. The subdivision is repeated for some iterations. The crack width computation of the 
triangles requires at least three vertices and its displacements. Due to the dense displacement vector field, there are more 
points available. In this paper, an algorithm for the crack width computation in a least-squares fit is presented.

Keywords  Crack width · Multiple crack pattern · Deformation measurement · Triangle mesh

Zusammenfassung
Strategie zur Rissbreitenmessung multipler Rissstrukturen in monokularen Bildsequenzen bei der Materialprüfung 
im Bauwesen
Zur quantitativen Untersuchung komplexer multipler Rissmuster in Dehnungsversuchen mit Probekörpern bestehend aus 
faserbewährten Kompositen wird eine auf Bildsequenzanalyse basierende Methode vorgestellt. Planare, texturierte Ober-
flächen solcher Probekörper können mit monokularen Bildsequenzen unter Nutzung einer Kamera mit geeigneter räumlicher 
und zeitlicher Auflösung beobachtet werden. Aufgrund der engen Risspfade wird ein dichtes, hochgenaues Verschiebungs-
vektorfeld mit der Punktverfolgungstechnik der Kleinsten-Quadrate-Anpassung berechnet. Eine gleichverteilte Auswahl der 
verfolgten Punkte bildet eine ausgedünnte Punktmenge, mit Hilfe derer ein Dreiecksnetz bestimmt wird. Um Deformationen 
zu messen, werden Hauptdehnungen und Rissbreiten für jede Facette berechnet. Gedehnte Dreiecke, die möglicherweise von 
einem oder mehreren Risse durchlaufen werden, werden in 3 neue Dreiecke unterteilt, um das Netz in kritischen Regionen zu 
verdichten. Die Unterteilung wird mehrfach wiederholt. Für die Rissbreitenberechnung von Dreiecken werden mindestens 3 
Punkte mit ihren Verschiebungen benötigt. Wegen des dichten Verschiebungsfeldes stehen mehr Punkte zur Verfügung. In 
dieser Publikation wird ein Algorithmus zur Rissbreitenberechnung in Form einer Ausgleichung vorgestellt.

 *	 F. Liebold 
	
frank.liebold@tu‑dresden.de

	
H.‑G. Maas 
	
hans‑gerd.maas@tu‑dresden.de

1	
Institute of Photogrammetry and Remote Sensing, 
Technische Universität Dresden, Helmholtzstr. 10, 
01069 Dresden, Germany

1  Introduction

1.1  Review of Related Work

Photogrammetry has a high potential in deformation meas-
urement in civil engineering material testing due to its high 
accuracy and high resolution. Classical methods such as 
inductive displacement transducers, inclinometers, or strain 
gauges offer only point-wise measurements. During the 

Vol.:(0123456789)
1 3
```

## PDF Page 002

```text
220
	
PFG (2020) 88:219–238

last few years, several contributions about photogrammetry 
in material testing were published. Early photogrammet-
ric applications in the field of deformation measurement 
dealt with artificial targets that were tracked in an image 
sequence of monocular or multi-ocular camera systems 
(Maas 1998; Fraser and Riedel 2000; Whiteman et al. 2002; 
Benning et al. 2004; Lange et al. 2006; Hampel and Maas 
2003; Barazzetti and Scaioni 2010). For example, Barazzetti 
and Scaioni (2009) presented a 2D image-based method for 
crack analysis using a digital camera, an orientation frame, 
and a pair of signalized supports. Other authors used digital 
image correlation techniques for tracking natural points or 
artificial random patterns on the surface of the probe (Maas 
and Hampel 2006; Hampel and Maas 2009; Koschitzki et al. 
2011; Liebold and Maas 2016, 2018). There are further pub-
lications considering image processing techniques (edge 
detection) to extract cracks as the Route-Finder algorithm 
as well as the Fly-Fisher algorithm (Dare et al. 2002; Nie-
meier et al. 2008; Detchev et al. 2012). In addition, Detchev 
et al. (2016) also used a multi-camera system to observe 
beams in a cyclic load test. There, the amplitudes and offsets 
of a sinusoidal function for each coordinate as a function 
of time were determined in a least-squares fit. Concerning 
crack movements, Lange and Benning (2006) pointed out 
that the crack opening vector has got three components. The 
first one is the crack width that is normal to the crack, the 
second one is parallel to the crack course, and the third one 
is perpendicular to the first two components (perpendicular 
to the surface). Lange and Benning (2006) also refer to Irwin 
(1958) describing several theoretical modes of fracture. Not 
all of them can be captured correctly by monocular image 
observations. In case of movements perpendicular to the 
surface (out-of-plane movements), 3D systems like stereo 
cameras have to be used. Görtz (2004) presented an algo-
rithm to compute crack widths in rectangle elements based 
on the displacement vectors of the vertices. He considered 
two components: parallel and perpendicular to the crack 
course. However, global rotations between the reference and 
the subsequent epochs are not considered.

One of the algorithms is extended and applied to analyze 
multiple crack patterns rather than single cracks. The exten-
sion includes the subdivision of the mesh in critical areas 
and a least-squares refinement for the crack width compu-
tation. Multiple crack structures appear in tension tests of 
specimens consisting of special composites (here, SHCC: 
Strain-Hardening Cement-based Composites). This multiple 
cracking ensures the ductility behaviour that is intended for 
special applications in civil engineering and the measure-
ment of crack widths is an important issue (Curosu et al. 
2017). Figure 1 shows an example of a multiple crack pattern 
of a deformed SHCC specimen.

1.2  Image Analysis—Basic Algorithm

The basic algorithm of crack detection on the basis of ana-
lyzing discontinuities in deformation vector fields deter-
mined by least-squares matching has been described in 
detail by Liebold and Maas (2018). An overview is also 
given here: a tension test is performed on an SHCC speci-
men with a planar surface. This experiment is observed by 
a monocular camera system whose optical axis is perpen-
dicular to the surface. During the whole experiment, the 
relative orientation between camera and surface must not 
change and deformations must only appear in the plane to 
be observed. In addition, the surface must show a suitable 
natural or artificial pattern, such that there is enough tex-
ture for the matching process. During the tension test, an 
image sequence is recorded whose first image under zero 
load is defined as the reference image. In this image, a set 
of points is defined. These vertices can be arranged in a 
regular grid or can be computed by an interest operator; for 
instance, the Harris operator (Harris and Stephens 1988). In 
the subsequent images, the displacements of the points are 
determined with sub-pixel accuracy by least-squares match-
ing (Ackermann 1984; Förstner 1984; Grün 1985, 2012). In 
each epoch, the vertices are triangulated into a mesh using 
the Delaunay algorithm, see Fig. 2.

Furthermore, there exist several companies offering ste-
reo systems and software using digital image correlation 
(DIC) techniques (e.g., GOM ARAMIS from GOM or VIC-
3D from Correlated Solutions, Inc.). These commercial soft-
ware packages analyze image sequences, compute displace-
ment fields, and visualize principal strains. However, actual 
metric crack widths have to be measured manually by click-
ing points to define distances that should be observed. In 
the work of Liebold and Maas (2018), three approaches for 
automatic crack width computation in triangle meshes are 
presented. These methods also consider rotations between 
the epochs of monocular image sequences and represent an 
extension to the approach of Görtz (2004). In this publica-
tion, the work of Liebold and Maas (2018) is continued. 

Fig. 1   Example of a multiple crack structure

1 3
```

## PDF Page 003

```text
221
PFG (2020) 88:219–238	

Fig. 2   Triangle mesh of interest points (according to Liebold and 
Maas 2018)

Subsequently, the triangles are analyzed for changes. 
Deformations can be detected by the computation of prin-
cipal strains (Appendix A) as shown by Liebold and Maas 
(2016). A visualization of these values is depicted in Fig. 3.

The principal strains only show deformed regions. How-
ever, there is no information about the actual crack widths 
yet.

1.3  Limitations of Monocular Observations

Monocular observations of crack patterns require some 
assumptions. If these assumptions are not fulfilled, system-
atic errors can influence the measurements:

•	 There are alignment errors if the optical axis is not per-
fectly perpendicular to the surface.
•	 Moreover, errors due to relative movements between 
camera and specimen during the experiment are possible.
•	 In addition, there are perspective errors due to out-of-
plane movements on the surface of the specimen.
•	 If the measured values are transformed from image to 
object space, scaling errors can appear.

Fig. 3   Colour-coded visualization of the principal strains

•	 There are further errors due to lens distortion which are 
minimized by camera calibration for instance using the 
Brown parameters (Brown 1971).

The projective errors of the first and the second point could 
be minimized using an orientation frame with at least four 
targets with known coordinates (similar to approach of 
Barazzetti and Scaioni 2009). The inner geometry of the 
frame has to stay constant during the load test and the frame 
has to be attached to the surface, such that it stays unde-
formed but parallel to it. The measured image coordinates 
can then be corrected using a projective transformation to 
the frame system. However, this is not applied in the experi-
ments of this publication.

1.4  Differences of Principal Strains and Crack 
Widths

This subsection explains why we use another model for the 
deformation measurement (crack width algorithm). Several 
free and commercial software packages as well as Liebold 
and Maas (2016) use the computation of principal strains 
to detect deformed areas as it is shown for triangle meshes 
in Appendix A. Another way for deformation detection 
is the determination of crack widths in triangle meshes is 
presented by Liebold and Maas (2018), a short overview is 
given in Appendix B. An important difference between both 
quantities is the underlying model. For principal strains, it is 
assumed that the surface element is deformed in a nonrigid 
way. Mathematically, the model is based on an affine trans-
formation (see Appendix A). On the other hand, the crack 
width computation assumes that the triangle is split into two 
parts and one of these parts has experienced a relative rigid 
movement, see also Appendix B, Figs. 4 and  5 for the effect 
in the mesh.

Another difference is that the principal strain is a unit-less 
quantity, whereas the crack width is a metric quantity. The 
principal strain can be interpreted as a ratio of lengths, while 

(a)
(b)
(c)

Fig. 4   Differences of models. a Reference triangle, b model of non-
rigid deformation which is assumed for principal strains, and c split-
ting the triangle into two parts at the crack front and relative rigid 
movement of the upper part (assumed for crack width computation)

1 3
```

## PDF Page 004

```text
222
	
PFG (2020) 88:219–238

(a)
(b)
(c)

Fig. 5   Differences of the models in the meshes. a Reference state 
with the crack line of a later crack, b mesh in the deformed epoch 
with nonrigid model, and c mesh in deformed epoch with the split 
triangles

Fig. 6   Effect of the triangle size 
on the strains if the crack width 
r is constant; 퐧 : crack normal; 
h: height of the triangle

the crack width represents the distance of the perpendicular 
movement between the parts left and right of the crack.

In the following, some additional considerations to the 
work of Liebold and Maas (2018) are presented. First, 
the effect of the triangle size on principle strains is con-
sidered. The principle strains are varying according to the 
size, because they represent a relative change. The follow-
ing example illustrates this effect, see Fig. 6. There are two 
triangles; the bigger one has twice the size of the smaller 
one. Due to a crack opening with the width r, the triangles 
are deformed.

We consider the simple case that the heights hi of the tri-
angles are parallel to the crack normal. Then, the principal 
strain for the smaller triangle can be computed as follows: it 
can be obtained by the stretch ratio d1 of the heights of the 
subsequent and the reference triangle:

(1)
d1 = h1 + r

.

h1

Or rather, the Cauchy strain e1 is:

(2)
e1 = d1 −1 = r

.

h1

The strain d2 of the second triangle with twice the size of 
the first triangle ( h2 = 2 ⋅h1 ) and the same crack width r is:

h1 + r

(3)
d2 = h2 + r

= 2 ⋅h1 + r

2
h1

2 ⋅h1
=

.

h2

1 3

(b)
(a)

Fig. 7   a Triangulation of the reference points (black nodes); b tri-
angulation of the points (black nodes) of the subsequent epoch with 
successful matches, matching fails for the red points. The matching 
patches are shown as grey squares

(a)
(b)
(c)
(d)

Fig. 8   Possible cases of the course of the crack if the same relative 
translation vector (red) is given: a translation of the upper part, b 
translation of the upper part but the crack is shifted, c translation of 
the upper part but the crack has another direction, and d translation 
and rotation of the upper part

And the Cauchy strain e2 is:

(4)
e2 = d2 −1 =
r
2 ⋅h1
.

The Cauchy strain is halved if the triangle edge sizes are 
doubled in this example:

(5)
e1 = 2 ⋅e2.

In particular, this effect leads to two problems: first, if there 
are different triangle sizes in a mesh, then the principal strain 
values are not comparable. Second, it is difficult to define 
thresholds for critical strains if the sizes differ. Figure 7 
depicts the latter case. In the figure, some matches fail (red 
points), because the crack runs through the corresponding 
patches (grey squares). Therefore, some triangles are larger 
in the crack region.

The computation of crack widths avoids these problems, 
as the crack width is an absolute quantity and not a ratio as 
the strain. Therefore, crack widths are used for the analysis 
in this paper. Nevertheless, the calculation of crack widths 
also has got some limits. An important intermediate result is 
the relative translation vector. Different relative movements 
within a triangle mesh could lead to the same relative trans-
lation vector of the upper point (single point on one side of 
the crack) in the triangle, see Fig. 8. The cases (a) and (b) 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
223
PFG (2020) 88:219–238	

illustrate that it is not possible to say where the crack runs 
through the triangle. It is somewhere between the baseline 
and the upper point. Moreover, it is not unambiguous which 
direction the crack has got if only the displacements of the 
triangle vertices are analyzed; compare (a) and (c). Further 
information is required. With the help of the crack normal 

�⃗n , the direction of the crack is given and the crack width can 
be computed by projecting the relative translation vector ⃗trel 
onto this normal vector �⃗n . Otherwise, only an upper limit for 
the crack width can be computed with the length of the rela-
tive translation vector. Appendix C shows the computation 
of the crack normals as shown by Liebold and Maas (2018). 
As one can see from Fig. 8d, it is possible that the upper part 
has an additional relative rotation. If only the displacements 
of the triangle vertices are given, the relative rotation can-
not be derived. In the model, it is assumed that there is no 
relative rotation.

Although the whole SHCC specimen has a ductile behav-
iour, the concrete between cracks can be considered as a stiff 
material, especially if there are multiple cracks, such that the 
model with two rigid parts inside the triangle fits better than 
the affine model using the principle strains. For other, more 
ductile materials as steel, the affine model should be used, 
especially if cracks do not appear.

2  Image Analysis for Multiple Crack Patterns

In this section, a strategy for the deformation analysis of 
multiple crack patterns is presented. The single steps are 
explained in the following subsections. Figure 9 depicts the 
steps of the presented algorithm in a flowchart. The algo-
rithm is designed hierarchically to analyze critical regions 
by a denser mesh. The workflow begins with the tracking 
of a dense point grid due to the narrow crack paths. In the 
second step, a uniformly distributed selection of these points 
is triangulated into a mesh to avoid small triangles due to 
inaccuracies in computing crack widths. Next, the mesh is 
densified in regions where cracks appear. Then, the relative 
translation vectors are computed including points inside the 
triangles from the dense point grid. At the end, crack nor-
mals and widths are calculated for deformed triangles.

2.1  Dense Displacement Field

Due to the narrow crack structures of the fiber-reinforced 
probes, a dense regular grid of points is used, such that the 
patches have a big overlap. These points are tracked using 
least-squares matching (LSM) in the following epochs. If 
cracks cross matching patches, the assumption of a linear 
patch deformation in LSM may not be justified, and either 
the standard deviation of the shifts becomes large or the 
algorithm does not converge and fails, see Fig. 10a. The first 

Fig. 9   Flowchart of the analysis. 훿 and 휖 are user-defined thresholds

(b)
(a)

Fig. 10   a Cracks are running through a grid of points (black points) 
enclosed by their matching patches. Crossed patches are labeled as 
red squares; the other patches are depicted in green. b Adaption of 
patch size in cases where cracks are running through. The crack does 
not cross the blue adapted patches (blue triangles) anymore. Some 
patches are still crossed by the crack (red rectangles)

case is typical for thin cracks and large patch sizes. In this 
approach, it is considered to be failed if the standard devia-
tions of the shifts exceed a threshold. To increase the success 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 005: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 006

```text
224
	
PFG (2020) 88:219–238

rate, the patches of the matching points where LSM fails 
can be adapted, such that the crack does not cross the patch 
anymore. LSM is repeated with different predefined patch 
sizes, but in several cases, LSM fails for all these patch sizes. 
As shown in Fig. 10b, LSM succeeds for the blue patches 
now, but it still fails for the red patches. In Fig. 10, possible 
overlap of the patches is not shown. Successful matching 
requires suitable texture within the patch in both coordinate 
directions, and, thus, requires a certain minimum patch size.

2.2  Triangle Mesh Creation and Analysis

The crack width analysis for small triangles is inaccurate. In 
addition, when using larger triangles, areas not affected by 
cracks can be detected more efficiently. Therefore, a coarse 
set of points is used for the triangulation. These points can 
be obtained as follows: all successful matching points from 
the dense grid are inserted in a regular grid with a defined 
grid size. Then, the nearest neighbours to the centers of the 
grid cells are used to define the coarse set of points, see 
also Fig. 11a. If the cell is empty (no successful matching 
points inside), it is not considered. After this, the coarse set 
of points (red encircled points in Fig. 11) is triangulated 
into a mesh using the Delaunay algorithm, see Fig. 11b. The 
blue points are the centers of the grid cells. Points where 
matching fails have a grey colour. The triangle edges of the 
thinned-out mesh are depicted in green.

Figure 12 shows a thinned-out triangle mesh of a regular 
coarse set of points from an experiment.

Next, for each triangle, the norm of the relative transla-
tion vector ||⃗trel|| is computed using the algorithm shown in 
Appendix B.

Fig. 12   Example of a thinned-out triangle mesh of the coarse set of 
points

2.3  Densification of the Mesh

Subsequently, the resolution of the mesh is increased in 
regions where cracks appear. To achieve the densifica-
tion, triangles with lengths of the relative translation vec-
tors (Appendix B) larger than a user-defined threshold 
( ||⃗trel|| > 𝛿 ) are split into three parts, see Fig. 13. The thresh-
old 훿 should be in the same order of magnitude as the preci-
sion of least-squares matching [sub-pixel precision, in bad 
cases 0.1 px (Grün 2012)]. In the experiments presented in 
this approach, a threshold 훿 of 0.075 px is used. The trian-
gle is split as follows: the new vertex for the mesh is in the 
set of successful matching points inside the triangle (green 
points in Fig. 13) and it is also the nearest neighbour to the 
triangle center (red point in Fig. 13). A triangle will not be 
subdivided if the new triangles would have too small edge 
lengths. The minimal possible edge length is set to 5 px. 
This subdivision procedure is repeated for some iterations 
(here, five iterations).

The effect of densification is visualized in Fig. 14.

2.4  Crack Width Computation in a Dense 
Displacement Field

This section deals with the refinement of the relative transla-
tion vectors, which is the central innovation of the algorithm 
presented in this paper.

2.4.1  Model

First, the displacement vectors of the matching points are 
computed as follows:

(6)
�⃗𝛥j = �⃗pj −�⃗pref,j.
Fig. 11   a Regular grid cells with the matching points inside (black, 
matching patches are not shown). The red encircled points are the 
nearest neighbours to the center of the cells (blue points). Points 
where matching fails are depicted in grey. b Triangulation (green 
edges) of those points that are the nearest neighbours of the cell cent-
ers (blue points) and that are also matched successfully

1 3

To model the crack movement, the displacement vectors are 
partitioned into two clusters (set M1 and set M2 ). Each set 
```

[EXTRACTION_LIMITATION: physical PDF page 006: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 006: 3 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
225
PFG (2020) 88:219–238	

Fig. 13   Subdivision of a triangle crossed by a crack. Points being 
inside the triangle are shown in green, for the grey points, matching 
fails, because the crack crosses their patches (patches are not shown 
here), the center point of the triangle is depicted in red, and the black 
points are outside the triangle. The nearest neighbour of the green 
points to the red center is added to the mesh

Fig. 14   Triangle mesh after densification in critical regions

Fig. 15   Sets of displacements belonging to two crack sides

belongs to one side of the crack, see Fig. 15. A method for 
clustering is described in the following subsection.

The mathematical description can be done as follows: The 
points of set M1 are transformed using a rigid transformation 
with the parameters ⃗t and 퐑 due to some movement in the 

planar space as a consequence of the application of a force to 
the specimen. For the second set ( M2 ), a relative translation 
vector ⃗trel is added to the transformation due to the crack 
opening, see Eq. (7). The presented model is a simplifica-
tion of the model used for extended finite-element method 
(Moes et al. 1999). For each triangle, there is a separate set 
of parameters:

(7)
�⃗pj =
{⃗t + 퐑⋅�⃗pref,j
∀j ∈M1
t + 퐑⋅�⃗pref,j +⃗trel
∀j ∈M2,

where �⃗pj includes the coordinates of the subsequent epoch, 

�⃗pref,j includes the coordinates of the reference epoch, ⃗t is 
the translation vector, 퐑 is the rotation matrix, and ⃗trel is the 
relative translation vector.

The rotation matrix 퐑 is parameterized with two param-
eters (c and s, see Eq. 8). They are linear in the observation 
equations, but necessitate a constraint:

( c
s
−s
c

)

subject to c2 + s2 = 1,

(8)
퐑=

where c is cos 훼 , first rotation parameter, s is sin 훼 , second 
rotation parameter, and 훼 is the rotation angle.

The first step for the computation is the cluster analysis to 
know which point belongs to which set. The next subsection 
concentrates on this.

2.4.2  Clustering

For the classification, the parameters from Appendix B ( 퐑 , 

t , ⃗trel ) derived from the three vertices of the triangle can be 
used. According to Eq. (7), it is tested for each point inside 
the triangle if the upper part or the lower part of the equation 
leads to a smaller deviation 휖i.

Equation 9 shows how to decide whether the point with 
index k is assigned to the set M1 or to the set M2:

𝜖1 = ||�⃗pj −⃗t −퐑⋅�⃗pref,j||

𝜖2 = ||�⃗pj −⃗t −퐑⋅�⃗pref,j −⃗trel||

(9)

If 𝜖1 < 𝜖2, then k ∈M1, otherwise k ∈M2.

Figure 16 shows an example from experimental data. One 
triangle is shown, and the red and blue points belong to the 
two sets of the clustering result. The crack running through 
the triangle is visible and separates the two sets.

2.4.3  Alternative Method for Clustering

There are also alternatives to partition sets. Several methods 
are known from machine learning. In our case, the unsuper-
vised k-means algorithm (Lloyd 1982) with k = 2 can be 
used. The input data for k-means are the displacement vec-
tors of the matching points. Due to the relative translation 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 007: 9 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
226
	
PFG (2020) 88:219–238

Fig. 16   Experimental example 
of the clustering method

(a)
(b)

Fig. 17   a Displacement vectors due to global translation and relative 
translation from reference to subsequent epoch. b k-means clustering 
of the displacement vector coordinates

of set M2 , the displacement vectors should differ from the 
first set. Initial centroids for the clusters can be obtained 
with k-means++ (Arthur and Vassilvitskii 2007). Figure 17a 
depicts the displacement vectors between the epochs if there 
is only a translation and a relative shift. Figure 17b shows 
the two clusters of their coordinates. The scattering is only 
caused by random errors in the matching process.

If there are global rotations, the displacement vectors will 
show according systematic effects. Figure 18a, b depict an 
example. The scattering of the vector clusters that is visible 
is only caused by the global rotation, not by random errors 
from matching. This could lead to wrong classifications if 
the relative translations are smaller than the systematic scat-
tering. In most of our experiments, global rotations were 
very small such that the effect can be ignored in the cluster-
ing with k-means.

If there are significant rotations, the k-means method can 
fail. In that case, the first presented algorithm should be pre-
ferred for clustering.

(a)
(b)

Fig. 18   a Displacement vectors due to global translation, global rota-
tion and relative translation from reference to subsequent epoch. b 
Variations of the displacement vectors of M1 (magenta) and M2 (cyan) 
due to a global rotation

1 3

2.4.4  Least‑Squares Adjustment

The dense displacement field offers the possibility to con-
sider more than the three triangle vertices for computing 
the relative translation vector. Therefore, the model is over-
determined and the parameters can be calculated in a least-
squares fit. The observation equations are derived from 
Eq. 7:

(10)
�⃗pj + �⃗vj =
{⃗t + 퐑⋅�⃗pref,j
∀j ∈M1
t + 퐑⋅�⃗pref,j +⃗trel
∀j ∈M2

where �⃗vj is the residual vector of point j.

The number of points n is equal to the cardinality (#) of 
the union of sets M1 and M2 and is also the sum of the indi-
vidual cardinalities of the sets.

(11)
n = n1 + n2 = #M1 + #M2 = #(M1 ∪M2).

The coordinates of the subsequent epoch are considered as 
observations. The translation vector ⃗t , the rotation matrix 퐑 
of the rigid body transformation and the relative translation 
vector ⃗trel are unknowns. Next, the observation equations 
have to be linearized. Only rotation parameters are linearized 
applying Taylor’s theorem because they are nonlinear in the 
constraint equation:

(12)
c2

0 + s2
0 + 2 ⋅c0 ⋅dc + 2 ⋅s0 ⋅ds = 1

where c0 and s0 are the initial values of c and s, dc and ds 
are the corrections to c and s.

If there are small global rotations, the initial value of c0 
can be set to 1 and s0 can be set to 0. The linearized observa-
tion equations can be expressed as:

{⃗t + 퐝퐑⋅�⃗pref,j
∀j ∈M1
t + 퐝퐑⋅�⃗pref,j +⃗trel
∀j ∈M2
with
lj = �⃗pj −퐑0 ⋅�⃗pref,j,

lj + �⃗vj =

(13)

( c0
s0
−s0
c0

)

( dc
ds
−ds
dc

)

퐑0 =

and 퐝퐑=

where ⃗lj is the reduced observation for �⃗pj , 퐑0 is the initial 
rotation matrix, 퐝퐑 is the matrix with corrections to 퐑.

The parameters are collected in the vector of unknowns 퐱:

(14)
퐱= (tx ty c s trel,x trel,y

)T

and it can be decomposed in the vector of initial parameters 
퐱0 and the vector of corrections to the unknowns 퐝퐱.

(15)
퐱= 퐱0 + 퐝퐱.

The initial parameter vector 퐱0 is
```

[EXTRACTION_LIMITATION: physical PDF page 008: 11 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
227
PFG (2020) 88:219–238	

(16)
퐱0 = (0 0 c0 s0 0 0)T .

The vector of corrections to the unknowns 퐝퐱 is

(17)
퐝퐱= (tx ty dc ds trel,x trel,y

)T .

In matrix notation, the linearized observation equations can 
be written as:

(18)
퐥+ 퐯= 퐀⋅퐝퐱subject to 퐁⋅퐝퐱= 퐰

where 퐥 is the reduced observation vector, 퐯 is the residual 
vector, 퐀 is the Jacobian matrix, 퐁 is the condition matrix, 
퐰 is the vector of inconsistencies.

n 0
∑n

∑n

(22)
퐰= (1 −c2

0 −s2
0
)

.

Due to the constraint, the Gauss–Markov model is extended 
with the method of the Lagrange multipliers 훌.

(23)
훺= 퐯T ⋅퐯+ 훌T ⋅(퐁⋅퐝퐱−퐰) →min

퐝퐱.

The solution of this system can be obtained with the 
extended normal equations:

(퐀T ⋅퐀퐁T

)

(퐝퐱

)

(퐀T ⋅퐥

)

⋅

=

(24)

퐁
ퟎ

퐤

퐰

where 퐤 = 1

2 ⋅훌 , vector of Lagrangian multipliers.

i=1 yref,i
n2
0

i=1 xref,i

⎛
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜⎝

n
∑n

i=1 yref,i
−∑n

⎞
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟⎠

i=1 xref,i
0
n2
∑n

ref,i)
0
∑

∑

(25)
퐀T ⋅퐀=

i∈M2 yref,i
∑n

i∈M2 xref,i

i=1(x2

ref,i + y2

i∈M2 yref,i −∑

ref,i) ∑

i=1(x2

ref,i + y2

i∈M2 xref,i

n2
0
n2

The Jacobian matrix 퐀 is

⎛
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜⎝

1 0
xref,1
yref,1
0 0
0 1
yref,1
−xref,1
0 0
⋮⋮
⋮
⋮
⋮⋮
1 0
xref,n1
yref,n1
0 0
0 1
yref,n1
−xref,n1
0 0
1 0 xref,n1+1
yref,n1+1
1 0
0 1 yref,n1+1 −xref,n1+1 0 1
⋮⋮
⋮
⋮
⋮⋮
1 0
xref,n
yref,n
1 0
0 1
yref,n
−xref,n
0 1

⎞
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟⎠

(19)
퐀=

where

n1is the number of points in set M1.
The reduced observation vector 퐥 is

⎛
⎜
⎜
⎜
⎜
⎜⎝

x1 −c0 ⋅xref,1 −s0 ⋅yref,1
y1 + s0 ⋅xref,1 −c0 ⋅yref,1

⎞
⎟
⎟
⎟
⎟
⎟⎠

(20)
퐥=

⋮
xn −c0 ⋅xref,n −s0 ⋅yref,n
yn + s0 ⋅xref,n −c0 ⋅yref,n.

The condition matrix 퐁 is

(21)
퐁= (0 0 2 ⋅c0 2 ⋅s0 0 0)

.

The vector of inconsistencies 퐰 can be written as:

where n2 is the number of points in set M2.

∑n

i=1 xi −c0 ⋅∑n

i=1 xref,i −s0 ⋅∑n

⎛
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜
⎜⎝

i=1 yref,i
∑n

⎞
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟
⎟⎠

i=1 yi −c0 ⋅∑n

i=1 yref,i + s0 ⋅∑n

i=1 xref,i
∑n

i=1(xref,i ⋅xi + yref,i ⋅yi) −c0 ⋅∑n

i=1(x2

ref,i + y2

ref,i)
∑n

퐀T ⋅퐥=

i=1(yref,i ⋅xi −xref,i ⋅yi) −s0 ⋅∑n

i=1(x2

ref,i + y2

ref,i)
∑

i∈M2 xi −c0 ⋅∑

i∈M2 xref,i −s0 ⋅∑

i∈M2 yref,i
∑

i∈M2 yi −c0 ⋅∑

i∈M2 yref,i + s0 ⋅∑

i∈M2 xref,i.

(26)

The upper part of the normal matrix 퐀T ⋅퐀 can be computed 
directly (see Eq. 25) such that it is not necessary to com-
pute the Jacobian matrix 퐀 and the observation vector 퐥 in 
order to be more efficient. The right hand side vector 퐀T ⋅퐥 
is expressed in Eq. 26.

The parameter vector 퐝퐱 is obtained by solving the 
extended normal equations (Eq. 24). The translation param-
eters ⃗t and ⃗trel can be found directly in the 퐝퐱 vector. The 
rotation parameters c and s have to be corrected:

(27)
c = c0 + dc

s = s0 + ds.

The process of the computing of the normal equations with 
the new 퐁-matrix should be repeated until the absolute cor-
rections to the unknowns dc and ds fall below a threshold. 
Considering the relative translation vector ⃗trel , it can be 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 009: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
228
	
PFG (2020) 88:219–238

decomposed in a part perpendicular to the crack and another 
part parallel to the crack. The crack width r is computed by 
the scalar projection of the relative translation vector ⃗trel 
onto the crack normal �⃗n , see Appendix B (crack width com-
putation in triangles), Appendix C (crack normal determina-
tion), Fig. 32b and Eq. 28.

(28)
r = ||�⃗nT ⋅⃗trel||

||�⃗n||
≤||⃗trel||.

The algorithm for the computation of the absolute value of 
the relative translation vector ||⃗trel|| can also be applied on 
triangles on 3D surfaces. The 3D coordinates of the vertices 
of the triangle can be transformed to a local 2D system in the 
reference and in the subsequent epoch. Then, the 2D algo-
rithm can be applied. Global translation and rotation have to 
be discarded due to the transformation to 2D.

3  Experimental Results

In this section, some results of a quasi-static tension test of 
a SHCC specimen are shown. The loading force is increased 
stepwise that leads to increasing multiple cracking. The 
resolution of the observing camera is 5184 × 2912 px. 
The width of the probe is 4 cm and the length between the 
clamps is approximately 10 cm. The following parameters 
are used for the geometric analysis:

•	 The size of the grid cells for the definition of the coarse 
subset of points is set to 150 px.
•	 The number of iterations for the densification of the mesh 
is set to 5.
•	 A triangle is subdivided if ||⃗trel|| > 𝛿= 0.075 px and if 
the side lengths of the new triangles are greater than or 
equal to 5 px.
•	 The 1st method of Sect. 2.4.2 is used for clustering in the 
least-squares method.
•	 If ||⃗trel|| > 𝜖= 0.15 px, the triangle is considered as crack 
candidate (Appendices B and C).

The crack widths r (or rather ||⃗trel|| for triangles with 
||⃗trel|| ≤𝛿 ) can be visualized in a colour-coded map. The 

triangle crack widths are depicted for four epochs of an 
experiment in Fig. 19. The increasing multiple cracking is 
shown and this behaviour is typical for SHCC. It ensures the 
ductility of the material.

Furthermore, it is possible to create 3D visualizations 
where triangles are transformed to prisms whose heights 
correspond to the crack widths in addition to the colour 
code, see Fig. 20.

Fig. 19   Colour-coded visualization of the crack widths of different 
epochs: a epoch 10, b epoch 30, c epoch 50, d epoch 80

As already described in Sect. 1.4, principal strains depend 
on triangle size, whereas the crack width values should not 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 010: 3 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
229
PFG (2020) 88:219–238	

Fig. 20   Colour-coded 3D visualization of the crack widths. The 
heights of the prisms as well as their colours correspond to the crack 
widths

Fig. 21   Upper part: visualization of principal strains in triangle 
meshes using different triangle sizes. Lower part: crack widths

change. In Fig. 21, the influence of different triangle sizes 
on the principal strains and on the crack widths is shown. In 
the right images, the edge lengths of the triangles are divided 
in half, and as expected, the strains appear much greater in 
the right image. Considering the crack widths, only small 
differences caused by discretization can be seen.

As already mentioned, the presented results in this sec-
tion show a typical behaviour of a tension test with a SHCC 
specimen. The comparison to other measuring methods is 
very difficult: Strain gauges cannot be fixed to the probe, 
because they would influence the development of the mul-
tiple cracking. Two inductive displacement transducers are 
used to measure the entire extension between the measuring 
area between the clamps, but they only give single values.

4  Detailed Test of the Algorithm on the Basis 
of Synthetic Image Data

The photogrammetric crack pattern analysis procedure as 
described above delivers results with rather high internal 
precision figures and rather high spatial resolution. As a con-
sequence, it is almost impossible to provide independent 

reference measurements which could serve for an external 
accuracy test. Therefore, we decided to use a synthetic data 
set with synthetic images containing defined deformations 
as a basis to test the developed algorithms.

Herein, precision, accuracy, and reliability are analyzed. 
Accuracy describes the deviations between the measurements 
and the true values including systematic errors, whereas pre-
cision shows how measurements differ from each other due to 
random errors. In this paper, reliability describes the robust-
ness of the algorithm, and therefore, the ratio of outliers is 
used for the evaluation. The given shifts are compared to the 
measured vectors in two ways: the first one is the analysis of 
the 2D relative translation vectors and the second one is the 
1D analysis of the computed crack widths. The following 
parameters are used for the geometric analysis:

•	 The size of the grid cells for the definition of the coarse 
subset of points is set to 75 px.
•	 The number of iterations for the densification of the mesh 
is set to 5.
•	 A triangle is subdivided if ||⃗trel|| > 𝛿= 0.075 px and if 
the side lengths of the new triangles are greater than or 
equal to 5 px.
•	 The 1st method of Sect. 2.4.2 is used for clustering in the 
least-squares method.
•	 If ||⃗trel|| > 𝜖= 0.15 px, the triangle is considered as crack 
candidate (Appendices B and C).

4.1  Generation of the Images

To get a reference image (undeformed state), a random pattern 
is generated onto a grey (almost white) background. The reso-
lution of the image is set to 300 × 2000 px. Because of sharp 
edges, the image is blurred with a Gaussian smoothing filter, 
see Fig. 22a. For the deformed state, a rotation with an angle 
of 휗= 2◦ (rotation about the image center (xc; yc

)T ) and a 
translation of ⃗t = (3 px; −1 px)T was simulated for the whole 
image. For the right part of the image, an additional relative 

Fig. 22   a Random pattern, b only relative shift in x, c relative shift in 
y, and d relative shift in x and y 

1 3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
230
	
PFG (2020) 88:219–238

translation ⃗trel is applied. The left and the right parts are trans-
formed in different ways. The grey values of the deformed 
images are computed according to the indirect method using 
bicubic interpolation, while the grey values of the crack are 
set to zero. Equation (29) shows the transformation formula 
applied to the right and the left side of the image:

For the left side of the crack:
(xref

)

(xc

)

= 퐑T ⋅�⃗𝛥+

yref

yc

For the right side of the crack:
(xref

)

(xc

)

= 퐑T ⋅�⃗𝛥+

−⃗trel,ref

yref

yc

with

(29)

�⃗𝛥=
(x

)

(xc

)

−⃗t and
(xc

−

y

yc

)

(0.5 ⋅number of columns

)

=

and

yc

0.5 ⋅number of rows

( cos 𝜗
sin 𝜗
−sin 𝜗cos 𝜗

)

퐑=

,

where xref, yref are the coordinates in the reference, xref, yref 
are the coordinates in the reference image, and x, y are the 
coordinates in the deformed image.

In addition, a zero mean Gaussian noise with a standard 
deviation of 휎Gauss = 5 is added to each pixel for each image. 
14 × 3 deformed images were generated with different rela-
tive translation vectors. Fourteen different shifts v are simu-
lated (0.2 px; 0.3 px; 0.4 px; 0.5 px; 0.6 px; 0.7 px; 0.8 px; 
0.9 px; 1 px; 1.5 px; 2 px; 3 px; 4 px; 5 px) with the three 
cases: ⃗trel,ref = (v; 0)T , ⃗trel,ref = (0; v)T and ⃗trel,ref = (v; v)T . 
Figure 22b–d shows three examples of the three different 
cases of relative translation vectors.

4.2  Measurements

For all generated images, the procedure of Sect. 2 is applied. 
For each triangle, the relative translation vector and the 
crack width are computed and the data are analyzed below. 
The test is done with the three-point algorithm (labeled with 
3p, Appendix B) where only the three vertices of the tri-
angle are used and it is done with the least-squares adjust-
ment algorithm (labeled with ls, Sect. 2.4) including also 
the matching points not belonging to the mesh inside the 
triangle. Figure 23 shows the result of the algorithm for the 
crack width computation of one of the cases. The deformed 
triangles are detected correctly.

4.3  Statistics of the Relative Translation Vectors

First, the relative translation vectors are considered. The 
relative shifts are measured in the coordinate system of the 
deformed state. To compare the given values used in the 

1 3

Fig. 23   a Colour-coded visualization of crack widths, b extracted 
crack triangles

image generation step (Sect. 4.1), these reference vectors 
have to be transformed:

(30)
�⃗𝜇= 퐑⋅�⃗𝜇ref =
( cos 𝜗
sin 𝜗
−sin 𝜗cos 𝜗

)

⋅�⃗𝜇ref,

where �⃗𝜇 is the expected relative translation vector in the 
deformed state, �⃗𝜇ref is the expected relative translation vector 
in the undeformed state.

The vectors of the measurements are composed of x and 
y coordinates:

(xi

)

(31)
trel,i =

,

yi

where i is the index of the crack triangle. The mean of the n 
relative translation vectors for all crack triangles is:

�1
n ⋅∑n

�

i=1 xi
1
n ⋅∑n

(32)
�⃗xm =

,

i=1 yi

where

n is the number of crack triangles/observations.
The empirical covariance matrix 횺 is computed as 
follows:

�s2
x sxy
sxy s2

�

횺=

y

with

x =
1
n−1 ⋅∑n

(33)

s2

i=1(xi −xm)2

y =
1
n−1 ⋅∑n

s2

i=1(yi −ym)2

sxy =
1
n−1 ⋅∑n

i=1(xi −xm) ⋅(yi −ym),

where s2

y is the vari-
ance of the y values of ⃗trel , and sxy is the covariance of x and 
y of ⃗trel.

x is the variance of the x values of ⃗trel , s2
```

[EXTRACTION_LIMITATION: physical PDF page 012: 13 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 013

```text
231
PFG (2020) 88:219–238	

To find multivariate outliers, the Mahalanobis distance 
can be used if the data is normally distributed. The squared 
Mahalanobis distance MD2 is distributed according to the 
휒2 distribution:

(34)
MD2(�⃗xi) = (�⃗xi −�⃗xm)T ⋅횺−1 ⋅(�⃗xi −�⃗xm) ∼𝜒2

b,

where b is the dimension (here b = 2).

According to the 3-휎 rule in the one-dimensional case, 
the confidence level 훾= 1 −훼 is set to 99.73% . A data vec-
tor is considered as outlier if the following condition for the 
squared Mahalanobis distance is fulfilled:

(35)
�⃗xi is an outlier if MD2(�⃗xi) > 𝜒2
b,1−𝛼,

where 훼 is the significance level.

The outlier test is done in an iterative process. The mean 
vector and the empirical covariance matrix are computed 
in each iteration and only the data vector with the high-
est Mahalanobis distance is rejected if Eq. (35) is fulfilled. 
The process is repeated until the maximum of the squared 
Mahalanobis distances is below the critical value from the 
휒2 distribution.

To evaluate the precision, an eigenvalue decomposition 
of the empirical covariance 횺 is conducted:

(s2

)

1 0
0 s2
2

(36)
횺= 퐕⋅횲⋅퐕T = 퐕⋅

⋅퐕T,

where 퐕 is the eigenvector matrix; 횲 is the eigenvalue matrix 
(diagonal).

s1 and s2 are the square roots of the eigenvalues and can be 
used as a quantity for the precision measurement.

Figure 24 shows the scatter plots for the smallest shift 
distance of v = 0.2 px computed with the three-point algo-
rithm. Table 1 depicts the relative translation vectors in the 
reference coordinate system and the corresponding vectors 
in the deformed state. On the left side of Fig. 24, some outli-
ers are visible. In the center plots, the outliers are removed 
and the confidence ellipses with a confidence level of 95 % 
(red dashed ellipses) and 99.73 % (red dotted ellipses) are 
plotted. On the right side, the histograms of the crack widths 
and the kernel density estimation (magenta dashed line) are 
depicted. There, the red dotted vertical lines mark the refer-
ence values.

Figure  25 depicts the plots for the simulated shift 
v = 0.2 px computed with the least-squares algorithm. In 
Figs. 26 and  27, there are the plots for the simulated shift 
of v = 0.6 px.

To evaluate the accuracy, the empirical covariance matrix 
횺∗ is computed using the given expected vector �⃗𝜇 used for 
the image generation:

Fig. 24   Simulated shift of v = 0.2 px with different relative transla-
tion directions (from top to bottom); left: scatter plot of relative trans-
lation vectors with the three-point algorithm for all triangles along the 
crack; center: scatter plot without outliers; blue: reference vector; red: 
mean vector and confidence ellipses with 95 % and 99.73 %; right: 
histogram of the corresponding crack widths, the expected value is 
shown as red vertical dotted line, and the kernel density estimate 
(Gaussian kernel) is depicted as magenta dashed line

Table 1   Expected relative 
translation vectors in the 
undeformed state 훍ref and 
in the deformed state 훍 with 
v = 0.2 px used for the analysis

�⃗𝜇ref
�⃗𝜇

Case 1 (

) (

)

0.2 px
0

0.20 px
−0.01 px

Case 2 (

) (

)

0
0.2 px

0.01 px
0.20 px

Case 3 (

) (

)

0.2 px
0.2 px

0.21 px
0.19 px

�s∗2
x
s∗

�

횺∗=

xy
s∗

xy s∗2

y

with

n ⋅∑n

s∗2

x = 1

i=1(xi −휇x)2

(37)

n ⋅∑n

y = 1

s∗2

i=1(yi −휇y)2

n ⋅∑n

xy = 1

s∗

i=1(xi −휇x) ⋅(yi −휇y),

where s∗2

y is the 
variance of the y values of ⃗trel , and s∗

x is the variance of the x values of ⃗trel , s∗2

xy is the covariance of 
x and y of ⃗trel.

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 013: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 013: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 014

```text
232
	
PFG (2020) 88:219–238

Fig. 25   Simulated shift of v = 0.2 px with different relative transla-
tion directions (from top to bottom); left: scatter plot of relative trans-
lation vectors with the least-squares algorithm for all triangles along 
the crack; center: scatter plot without outliers; blue: reference vector; 
red: mean vector and confidence ellipses with 95  % and 99.73  %; 
right: histogram of the corresponding crack widths; the expected 
value is shown as red vertical dotted line; the kernel density estimate 
(Gaussian kernel) is depicted as magenta dashed line

The principal standard deviations can be obtained by 
an eigenvalue decomposition of the empirical covariance 
matrix 횺∗:

(s∗

)

1
2 0
0 s∗
2
2

(38)
횺∗= 퐕∗⋅횲∗⋅퐕∗T = 퐕∗⋅

⋅퐕∗T,

where 퐕∗ is the eigenvector matrix; 횲∗ is the eigenvalue 
matrix (diagonal).

1 and s∗
2 can be used as a quantity for the accuracy meas-
urement. In addition, the accuracy can also be estimated by 
the following three quantities:

s∗

The distance from the mean to the reference vector is:

(39)
d𝜇−m = ||�⃗xm −�⃗𝜇||.

The mean distance to reference vector is:

n
∑

(40)
d𝜇= 1

||�⃗xi −�⃗𝜇||.

n

i=1

The maximum distance to reference vector is:

(41)
d𝜇= max

i (||�⃗xi −�⃗𝜇||).

To conclude the results, the precision and accuracy meas-
urements are plotted in diagrams, see Fig. 28. The plots for 

1 3

Fig. 26   Simulated shift of v = 0.6 px with different relative transla-
tion directions (from top to bottom); left: scatter plot of relative trans-
lation vectors with the three-point algorithm for all triangles along the 
crack; center: scatter plot without outliers; blue: reference vector; red: 
mean vector and confidence ellipses with 95 % and 99.73 %; right: 
histogram of the corresponding crack widths; the expected value is 
shown as red vertical dotted line; the kernel density estimate (Gauss-
ian kernel) is depicted as magenta dashed line

the precision and accuracy are very similar. The maximum 
principal standard deviations are about 0.06 px. The maxi-
mum distance between the mean and the expected value is 
max(d휇−m) = 0.026 px in case of a relative shift v = 0.2 px 
along the crack ( ⃗trel = (0.01 px; 0.20 px)T ). This devia-
tion can also be seen in Fig. 24 and in Fig. 25. It is much 
greater than the distance between the red point and the blue 
point in Figs. 26 and  27 with v = 0.6 px. Considering all the 
other experiments, the distances between the mean and the 
expected value d휇−m are below 0.015 px. The mean distance 
to the expected value is about d휇≈0.05 px in all experi-
ments. The maximum distances to the expected values ̂d𝜇 
are in a range of 0.1–0.2 px.

The reliability is evaluated with the help of the outlier 
ratio. The Gaussian noise added to the images leads to noise 
in the displacements. Sometimes, the wrong base edge is 
determined by Eq. 51 in Appendix B due to noise effects. 
In such cases, outliers appear. Figure 29 depicts the out-
lier ratios of all the experiments. The mean outlier ratio 
is approximately 2%. The highest outlier ratio appears in 
the experiment with ⃗trel = (0.05 px; 1.50 px)T . Again, the 

experiment with ⃗trel = (0.01 px; 0.20 px)T shows a special 
behaviour, too. It has one of the highest outlier ratios and it 
has a high number of crack triangles that were not detected 
```

[EXTRACTION_LIMITATION: physical PDF page 014: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
233
PFG (2020) 88:219–238	

Fig. 27   Simulated shift of v = 0.6 px with different relative transla-
tion directions (from top to bottom); left: scatter plot of relative trans-
lation vectors with the least-squares algorithm for all triangles along 
the crack; center: scatter plot without outliers; blue: reference vector; 
red: mean vector and confidence ellipses with 95  % and 99.73  %; 
right: histogram of the corresponding crack widths; the expected 
value is shown as red vertical dotted line; the kernel density estimate 
(Gaussian kernel) is depicted as magenta dashed line

Fig. 28   Precision and accuracy of the relative translation vectors 
for all reference crack widths for the three-point (3p) and the least-
squares algorithm (ls). Left: precision using principle standard devia-
tions from the empirical covariance matrix; center: accuracy using 
principle standard deviations from the covariance matrix with the 

(false negatives). In this case, the small relative shift is 
almost perpendicular to one triangle edge crossed by the 
crack, such that its length rarely changes (smaller than the 
precision of LSM). Because of that, there are two edges that 
have almost constant side lengths. In such cases, it is difficult 
for the algorithm to decide which edge is the baseline for the 
crack width computation. If the wrong side is chosen, the 
computed relative translation vector is an outlier.

In conclusion, the precision and accuracy of the rela-
tive translation vector components is below 0.06 px. Under 
suboptimal conditions, the accuracy may reach values up to 
0.2 px. The ratio of outliers as a measure of reliability is on 
average 2%, but the maximum value is about 7%.

4.4  Statistics of the Crack Widths

After computing the crack width by projecting the relative 
translation vector onto the crack normal (Eq. 28), these val-
ues can also be analyzed statistically. Because of the projec-
tion, the crack normal �⃗n is a further quantity that influences 
the scattering. It is to be expected that the accuracy of the 
crack normal �⃗n is not that high due to discretization errors 
(line fit with the center points of the crack triangle and its 
neighbours, see Appendix C), such that the accuracy of the 
crack widths should be worse than the accuracy of the rela-
tive translation vectors.

given reference shift as average; right: other quantities for accuracy 
measurement, distance from the mean to the reference relative shift, 
mean distance from the single to the reference relative translation 
vector, and maximum distance to the reference relative shift vector

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 015: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
234
	
PFG (2020) 88:219–238

Fig. 29   Reliability: outlier ratio 훽 in percent for all experiments 
[three-point algorithm (3p) and the least-squares algorithm (ls)]

The expected crack widths 휇r are the x components of the 
relative translation vector ⃗trel,ref used for image generation:

(42)
휇r = trel,ref,x.

The mean of the measured crack widths rm is:

n
∑

(43)
rm = 1

n ⋅

ri,

i=1

where ri is the crack width of the ith crack triangle; n is the 
number of crack triangles.

The standard deviation of the crack widths sr is used as a 
quantity for precision:

√
√
√
√
1
n −1 ⋅

n
∑

(44)
sr =

(ri −rm)2.

i=1

r with the reference crack width 
휇r as expected value is used as a quantity for the accuracy:

The standard deviation s∗

√
√
√
√1

n
∑

(45)
s∗

r =

n ⋅

(ri −휇r)2.

i=1

Fig. 30   Accuracy and precision 
of crack widths

1 3

Figure 30 shows the precision and accuracy of the crack 
widths of all experiments in two charts. The difference 
between the three-point and the least-squares algorithm is 
very small. Considering the experiments with the relative 
translation vector in x-direction 

(

trel,ref = (v; 0)T)

 , the preci-

sion and the accuracy values are similar and on a constant 
level at 0.03 px. In case of ⃗trel,ref = (v; v)T , the precision and 
the accuracy of the crack widths are also similar. Only the 
y-direction (⃗trel,ref = (0; v)T) is an exception, because the 
mean and the expected value differ ( sr,y < s∗

r,y ). The expected 
value 휇r,y is zero, because there are only movements along 
the crack, whereas the mean is greater than zero, because all 
computed crack widths are positive (absolute values), see 
also the histograms in the second rows of Figs. 24, 25, 26, 
and 27. The crack widths are not normally distributed. For 
the shifts in y as well as in x and y, the precision and accu-
racy values are higher in case of higher shifts v. This behav-
iour is expected due to the fluctuation in the crack normal 
estimation. Higher relative shifts should lead to higher 
deviations.

In summary, the precision and accuracy of the crack 
widths is better than 0.10 px for crack widths below 2 px. 
The accuracy and the precision depends on the crack width 
itself. Crack widths up to 5 px can lead to accuracy values 
up to 0.25 px.

4.5  Further Remarks

In real monocular experiments, there are further systematic 
errors. Some of the points are already listed in Sect. 1.3. In 
addition to these points, in case of measurements with induc-
tive displacement transducers as comparing method, clamps 
can cause occlusions.

However, the error analysis in this section only considers 
the computation of displacements as well as the geometric 
analysis and is separated from the other effects mentioned 
in Sect. 1.3 and at the begin of this subsection, although the 
results may be too optimistic.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
235
PFG (2020) 88:219–238	

5  Conclusion and Outlook

This paper presents a strategy to detect cracks and com-
pute their widths in multiple crack structures. The method 
is based on the deformation analysis of triangle meshes. The 
reliability, the precision, and the accuracy are checked using 
different simulated images with known deformations. Crack 
widths can be determined with an accuracy of better than 
0.1 px in most cases, with lesser accuracy up to 0.25 px 
under suboptimal conditions. Further work should concen-
trate on model extensions using angles obtained by least-
squares matching. Another extension could be the rotation of 
the upper part of the triangle. In addition, the accuracy can 
be determined with other reference measurements. A further 
interesting issue would be the application of the algorithm 
on triangle meshes of 3D surfaces.

Acknowledgements  Open Access funding provided by Projekt DEAL. 
The research work presented in this paper has been performed within 
the research training group GRK-2250 at TU Dresden funded by the 
German Research Council (DFG).

Open Access  This article is licensed under a Creative Commons Attri-
bution 4.0 International License, which permits use, sharing, adapta-
tion, distribution and reproduction in any medium or format, as long 
as you give appropriate credit to the original author(s) and the source, 
provide a link to the Creative Commons licence, and indicate if changes 
were made. The images or other third party material in this article are 
included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in 
the article’s Creative Commons licence and your intended use is not 
permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a 
copy of this licence, visit http://creat​iveco​mmons​.org/licen​ses/by/4.0/.

Appendix A: Computation of Principal 
Strains of Triangles

This section gives a short overview of the calculation of 
principal strains in triangle meshes according to the work 
of Liebold and Maas (2016). The principal strains of trian-
gles are computed using the coordinates of its vertices in 
the reference and in the subsequent epoch. First, the param-
eters of an affine transformation between the coordinates 
are calculated:

(x

)

(a11 + a12 ⋅xref + a13 ⋅yref

)

(46)

=

,

a21 + a22 ⋅xref + a23 ⋅yref

y

where x, y are the coordinates of the subsequent epoch; 
xref, yref are the coordinates of the reference epoch; aij are 
the affine parameters.

The deformation gradient 퐅 is composed of four of the 
affine parameters. It is a product of a symmetric matrix 퐕 
and rotation matrix 퐑:

(a12 a13

)

(47)
퐅=

= 퐕⋅퐑.

a22 a23

To compute the polar decomposition, the left Cauchy–Green 
deformation tensor 퐕2 is calculated:

(48)
퐕2 = 퐕⋅퐕= 퐕⋅퐕T = 퐅⋅퐅T.

After this, an eigenvalue decomposition of the left Cauchy-
Green deformation tensor is applied:

(휆1 0

)

(49)
퐕2 = 퐂⋅횲⋅퐂T = 퐂⋅

⋅퐂T,

0 휆2

where 퐂 is the eigenvector matrix (orthogonal matrix), 횲 
is the eigenvalue matrix (diagonal matrix), and 휆i is the ith 
eigenvalue, diagonal element of 횲.

The greater eigenvalue 휆2 is used to compute the principal 
strain s using the square root (Eq. 50). The principal strain s 
is a dimensionless quantity.

√

(50)
s =

휆2.

In case of cracks running through a triangle, there will be an 
extension and the triangle will thus have a larger principle 
strain s. The direction of the strain is given by the corre-
sponding eigenvector (column of 퐂).

Appendix B: Crack Width Computation 
in Triangles

In this appendix, a short overview of the algorithm according 
to the approach of Liebold and Maas (2018) is given. Between 
the reference and the subsequent epoch, a rigid movement for 
the three vertices of the triangle is assumed, and in case of 
a crack running through the triangle, an additional relative 
translation is added to one of the vertices. Figure 31 shows an 
example of the movement of the vertices of a crack triangle.

Fig. 31   Movement of a crack triangle

1 3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
236
	
PFG (2020) 88:219–238

First, the rigid transformation concerning all vertices has 
to be separated from the relative translation concerning only 
one vertex. For that purpose, the minimal absolute difference 
of the edge lengths between the reference and the subsequent 
epoch is determined and the corresponding edge is consid-
ered as constant base edge. The indices of the vertices cor-
responding to the edge with the minimal absolute distance 
change imin and jmin are the baseline indices b1 and b2:

b1, b2 = imin, jmin = argmin

𝛥di,j

i,j

(51)

with
𝛥di,j = ||||�⃗pj −�⃗pi|| −||�⃗pref,j −�⃗pref,i||||.

The remaining index of the triangle belongs to the upper 
point. The coordinates of the two vertices of the base edges 
in the reference and subsequent epoch are used to compute 
the parameters of the rigid body transformation ( ⃗t and 퐑):

(52)
�⃗pb1 =⃗t + 퐑⋅�⃗pref,b1
�⃗pb2 =⃗t + 퐑⋅�⃗pref,b2,

where ⃗t the translation vector; 퐑 is the rotation matrix.

The formula is extended with the relative translation vec-
tor ⃗trel for the upper vertex �⃗pup:

(53)
�⃗pup =⃗t + 퐑⋅�⃗pref,up +⃗trel.

Then, the upper vertex of the reference epoch is transformed 
in the subsequent epoch using the parameters ⃗t and 퐑 . 
According to Eq. (53), the relative translation is computed 
by the difference of the upper point in the subsequent epoch 
and transformed reference point:

(54)
trel = �⃗pup −⃗t −퐑⋅�⃗pref,up.

The relative shift ⃗trel is composed of a component perpen-
dicular to the crack and another part parallel to the crack ⃗t|| , 
see Fig. 32a, b.

(a)
(b)

Fig. 32   a Transformed reference and subsequent triangle according 
to Liebold and Maas (2018); b components of the relative translation 
vector

1 3

The crack width r is the absolute value of the part of the 
relative translation vector ⃗trel that is perpendicular to the 
crack course. It is computed by the scalar projection of the 
relative translation vector ⃗trel onto the crack normal �⃗n , see 
Eq. 55 and Fig. 32b:

(55)
r = ||⃗trel|| ⋅|| cos 𝛽|| = ||�⃗nT ⋅⃗trel||

||�⃗n||
≤||⃗trel||.

The determination of the crack normal �⃗n is described in 
Appendix C. If there is no information about the normal 
direction �⃗n , the translation along the crack ⃗t|| can be ignored; 
the crack width is approximately:

(56)
r ≈||⃗trel||.

The perpendicular part and the parallel part to the crack can-
not cancel each other out. Because of that, the absolute value 
of the relative translation vector ||⃗trel|| can be used as an 
upper bound for the crack width r because 0 ≤|| cos 훽|| ≤1 . 
The crack width r is an absolute quantity and also has a unit. 
In the image space, it is measured in pixels.

Appendix C: Crack Normal Computation

The crack normal describes the direction that is perpendicu-
lar to the crack course. As a first assumption, the princi-
pal strain direction can be used as crack normal. In case of 
mechanical shear forces, the relative movement between the 

Fig. 33   Mechanical shear forces; red: extended triangles; blue: trian-
gles with ||퐭rel|| ≤휖 ; direction of the relative translation vector 퐭rel is 
not parallel to the crack normal 퐧 anymore. This figure is according to 
Liebold and Maas (2018)
```

[EXTRACTION_LIMITATION: physical PDF page 018: 18 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 018. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 019

```text
237
PFG (2020) 88:219–238	

Fig. 34   Crack normal determination according to Liebold and Maas 
(2018)

left side and right side of the crack is composed of a perpen-
dicular part and a parallel part, see Fig. 32b. The presented 
algorithm is based on the approach of Liebold and Maas 
(2018).

In case of shear effects, the crack normal can be deter-
mined as follows:

•	 First of all, the approximate crack width is computed 
with Eq. (56) for each triangle. If the absolute value of 
the relative shift is greater than a threshold ( ||⃗trel|| > 𝜖 ), 
the triangle is considered as a critical candidate.
•	 Then, for each critical candidate, all critical triangles of 
the second-order neighbourhood (neighbours and neigh-
bours of neighbours) are determined. Triangles are con-
sidered as neighbours if they have at least one common 
vertex.
•	 After this, a line fit of the center points of the critical 
triangles is computed.
•	 The perpendicular on this line is an approximation for the 
crack normal �⃗n (Fig. 33).

In Fig. 34, the line fit is visualized.

References

Ackermann F (1984) Digital image correlation: performance and 

potential application in photogrammetry. Photogramm Rec 
11(64):429–439. https​://doi.org/10.1111/j.1477-9730.1984.tb005​
05.x
Arthur D, Vassilvitskii S (2007) K-means++ : the advantages of careful 

seeding. In: Proceedings of the eighteenth annual ACM-SIAM 
symposium on discrete algorithms. Society for Industrial and 

Applied Mathematics, Philadelphia, SODA ’07, pp 1027–1035. 
http://dl.acm.org/citat​ion.cfm?id=12833​83.12834​94
Barazzetti L, Scaioni M (2009) Crack measurement: development, 

testing and applications of an automatic image-based algorithm. 
ISPRS J Photogramm Remote Sens 64:285–296. https​://doi.
org/10.1016/j.isprs​jprs.2009.02.004
Barazzetti L, Scaioni M (2010) Development and implementation 

of image-based algorithms for measurement of deformations in 
material testing. Sensors 10:7469–7495. https​://doi.org/10.3390/
s1008​07469​
Benning W, Lange J, Schwermann R, Effkemann C, Görtz S (2004) 

Monitoring crack origin and evolution at concrete elements using 
photogrammetry. In: International archives of photogrammetry, 
remote sensing and spatial information science, vol XXXV-B5, 
pp 678–683. https​://www.isprs​.org/proce​eding​s/XXXV/congr​ess/
comm5​/paper​s/638.pdf
Brown C Duane (1971) Close-range camera calibration. Photogramm 

Eng 37(8):855–866. http://www.visio​n.calte​ch.edu/bougu​etj/calib​
_doc/paper​s/Brown​71.pdf
Curosu I, Mechtcherine V, Forni D, Cadoni E (2017) Performance 

of various strain-hardening cement-based composites (SHCC) 
subject to uniaxial impact tensile loading. Cement Concrete Res 
102:16–28. https​://doi.org/10.1016/j.cemco​nres.2017.08.008
Dare P, Hanley H, Fraser C, Riedel B, Niemeier W (2002) An opera-

tional application of automatic feature extraction: the meas-
urement of cracks in concrete structures. Photogramm Rec 
17(99):453–464. https​://doi.org/10.1111/0031-868X.00198​
Detchev I, Habib A, El-Badry M (2012) Extraction of cracks from 

concrete beam images. In: Proceedings of ASPRS 2012 annual 
conference, Sacramento
Detchev I, Habib A, Lichti D, El-Badry M (2016) Structural 3D moni-

toring using a new sinusoidal fitting adjustment. ISPRS Ann 
Photogramm Remote Sens Spatial Inf Sci III-5:3–10. https​://doi.
org/10.5194/isprs​-annal​s-III-5-3-2016. https​://www.isprs​-ann-
photo​gramm​-remot​e-sens-spati​al-inf-sci.net/III-5/3/2016/
Förstner W (1984) Quality assessment of object location and point 

transfer using digital image correlation techniques. In: Interna-
tional archives of photogrammetry, vol XXV-3A, pp 197–219. 
https​://www.isprs​.org/proce​eding​s/XXV/congr​ess/part3​/197_
XXV-part3​.pdf
Fraser CS, Riedel B (2000) Monitoring the thermal deformation of steel 

beams via vision metrology. ISPRS J Photogramm Remote Sens 
55(4):268–276. https​://doi.org/10.1016/S0924​-2716(00)00024​-1
Görtz S (2004) Zum Schubrissverhalten von Stahlbeton- und Spann-

betonbalken aus Normal- und Hochleistungsbeton. PhD thesis, 
RWTH Aachen. http://publi​catio​ns.rwth-aache​n.de/recor​d/53027​
Grün A (1985) Adaptive least squares correlation: a powerful image 

matching technique. S Afr J Photogramm Remote Sens Cartogr 
14(3):175–187. http://cites​eerx.ist.psu.edu/viewd​oc/downl​oad?d
oi=10.1.1.93.6891&rep=rep1&type=pdf
Grün A (2012) Development and status of image matching in pho-

togrammetry. Photogr Rec 27(137):36–57. https​://doi.org/10.11
11/j.1477-9730.2011.00671​.x
Hampel U, Maas HG (2003) Application of digital photogramme-

try for measuring deformation and cracks during load tests in 
civil engineering material testing. In: Proceedings of optical 3-D 
measurement techniques VI, A. Grün, vol 2, pp 80–88. https​://
tu-dresd​en.de/bu/umwel​t/geo/ipf/photo​gramm​etrie​/resso​urcen​
/datei​en/forsc​hung/publi​katio​nen/pubdo​cs/2003/2003_Hampe​
l_Maas_Opt3D​2003.pdf?lang=de
Hampel U, Maas HG (2009) Cascaded image analysis for dynamic 

crack detection in material testing. ISPRS J Photogramm 
Remote Sens 64(4):345–350. https​://doi.org/10.1016/j.isprs​
jprs.2008.12.006
Harris C, Stephens M (1988) A combined corner and edge detector. 

In: Proceedings of fourth Alvey vision conference, pp 147–151. 

1 3
```

[EXTRACTION_LIMITATION: physical PDF page 019: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 019. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 020

```text
238
	
PFG (2020) 88:219–238

http://cites​eer.ist.psu.edu/viewd​oc/downl​oad?doi=10.1.1.231.16
04&rep=rep1&type=pdf
Irwin GR (1958) Fracture. Springer, Berlin, pp 551–590. https​://doi.

org/10.1007/978-3-642-45887​-3_5
Koschitzki R, Schacht G, Schneider D, Marx S, Maas HG (2011) Inte-

gration of photogrammetry and acoustic emission analysis for 
assessing concrete structures during loading tests. In: Proceedings 
of SPIE optical metrology, International Society for Optics and 
Photonics, vol 8085. https​://doi.org/10.1117/12.88955​8
Lange J, Benning W (2006) Crack detection using photogrammetry. 

In: Proceedings of 9th European conference on non-destructive 
testing, Berlin, NDT, German Society for Non-Destructive Test-
ing, vol BB 103-CD, pp 1–8. https​://www.ndt.net/artic​le/ecndt​
2006/doc/Th.2.4.2.pdf
Lange J, Benning W, Siering K (2006) Crack detection at concrete 

construction units from photogrammetric data using image pro-
cessing procedures. In: International archives of photogrammetry, 
remote sensing and spatial information science, vol XXXVI-7, 
pp 493–496. https​://www.isprs​.org/proce​eding​s/XXXVI​/part7​/
PDF/015.pdf
Liebold F, Maas HG (2016) Advanced spatio-temporal filtering tech-

niques for photogrammetric image sequence analysis in civil 
engineering material testing. ISPRS J Photogramm Remote Sens 
111:13–21. https​://doi.org/10.1016/j.isprs​jprs.2015.10.013. http://
www.scien​cedir​ect.com/scien​ce/artic​le/pii/S0924​27161​50024​52
Liebold F, Maas HG (2018) Sub-pixel accuracy crack width determina-

tion on concrete beams in load tests by triangle mesh geometry 
analysis. ISPRS Ann Photogramm Remote Sens Spatial Inf Sci 
IV-2:193–200. https​://doi.org/10.5194/isprs​-annal​s-IV-2-193-
2018. https​://www.isprs​-ann-photo​gramm​-remot​e-sens-spati​al-
inf-sci.net/IV-2/193/2018/

1 3

Lloyd SP (1982) Least squares quantization in PCM. IEEE Trans Inf 

Theory 28(2):129–137. https​://doi.org/10.1109/TIT.1982.10564​89
Maas HG (1998) Photogrammetric techniques for deformation meas-

urements on masonry reservoir walls. In: IAG SC4 symposium 
on geodesy for geotechnical and structural engineering, Eisen-
stadt, pp 319–324. http://webar​chiv.ethz.ch/geome​th-data/stude​
nt/eg1/2006/06/nalps​_Photo​.pdf
Maas HG, Hampel U (2006) Photogrammetric techniques in civil 

engineering material testing and structure monitoring. Photo-
gramm Eng Remote Sens 72(1):39–45. https​://doi.org/10.14358​
/PERS.72.1.39
Moes N, Dolbow J, Belytschko T (1999) A finite element method 

for crack growth without remeshing. Int J Numer Methods 
Eng 46(1):131–150. https​://doi.org/10.1002/(SICI)1097-
0207(19990​910)46:1<131::AID-NME72​6>3.0.CO;2-J. https​
://onlin​elibr​ary.wiley​.com/doi/abs/10.1002/%28SIC​I%29109​
7-0207%28199​90910​%2946%3A1%3C131​%3A%3AAID​-NME72​
6%3E3.0.CO%3B2-J
Niemeier W, Riedel B, Fraser C, Neuss H, Stratmann R, Ziem E (2008) 

New digital crack monitoring system for measuring and documen-
tation of width of cracks in concrete structures. In: Proceedings of 
13th FIG international symposium on deformation measurements 
and analysis, Lisbon, pp 12–15
Whiteman T, Lichti D, Chandler I (2002) Measurement of deflections 

in concrete beams by close-range digital photogrammetry. In: 
International archives of photogrammetry, remote sensing and 
spatial information science, vol XXXIV-4. https​://www.isprs​.org/
proce​eding​s/XXXIV​/part4​/pdfpa​pers/181.pdf
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]
