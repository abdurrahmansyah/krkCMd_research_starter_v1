---
paper_id: "LIT-124"
original_filename: "2026 Hybrid image-based crack characteristic extraction in reinforced concrete experiments.pdf"
original_relative_path: "papers/2026 Hybrid image-based crack characteristic extraction in reinforced concrete experiments.pdf"
original_pdf_sha256: "411d42dde6dc22bb3641933bedcf900e9502f69c1822a8d3f2ec680cddc82f43"
title: "Hybrid image-based crack characteristic extraction in reinforced concrete experiments"
authors: "Morteza M. Hagh"
year: 2026
journal_or_conference: "Computer-Aided Civil and Infrastructure Engineering"
doi: "10.1016/j.cacaie.2026.100184"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Contents lists available at ScienceDirect

Computer-Aided Civil and Infrastructure Engineering

journal homepage: www.sciencedirect.com/journal/computer-aided- 

civil-and-infrastructure-engineering

Research Article

Hybrid image-based crack characteristic extraction in reinforced 
concrete experiments

Morteza M. Hagh a,*
, Stephen J. Foster a, Hamid Valipour a, Evan Bentz b

a Centre for Infrastructure Engineering and Safety, School of Civil and Environmental Engineering, University of New South Wales, UNSW Sydney, Australia
b Department of Civil & Mineral Engineering, University of Toronto, Toronto, Ontario, Canada

A R T I C L E I N F O

A B S T R A C T

Controlling crack widths is essential to the serviceable design of reinforced concrete structures. Yet cracking 
behaviour in concrete is inherently random, making it challenging to model its key characteristics mathemati­
cally without extensive empirical data. Recent advancements in digital image correlation (DIC) techniques 
enable high-resolution measurements that capture this variability; however, existing crack-width prediction 
models, particularly for diagonal shear cracks, are based on historical panel tests that relied on manual mea­
surements. These crack-characteristic measurements are limited in scope, often omitting key parameters such as 
crack spacing and inclination, and are insufficiently robust for serviceability studies. This study addresses these 
limitations by proposing a hybrid, image-based method that incorporates compatibility to extract crack char­
acteristics, such as spacing, inclination, and width, in a quasi-continuous manner, thereby capturing the prob­
abilistic component of cracking. The performance of the proposed algorithm is evaluated against manual 
measurements using a dataset consisting of shear panel experiments reported in the literature. Validation results 
indicate coefficients of determination (R2) of 0.91 and 0.96 for reported average crack widths and spacings, 
respectively, with coefficients of variation (CoV) of 0.20 and 0.16, respectively. The performance and scope of 
the proposed algorithm are further compared with those of existing image-based techniques, and its primary 
advantage is its ability to extract high-resolution crack data from both past and current experiments. The al­
gorithm’s viability for probabilistic serviceability studies is further demonstrated by its ability to evaluate the 
characteristic behaviour of diagonal shear cracks in reinforced concrete elements.

Keywords:
Crack width
Crack spacing
Diagonal shear crack
Serviceability
Crack characterisation
Image-based analysis
Probabilistic modelling

1. Introduction

Analysing cracking behaviour is crucial for the durable design and 
service-life assessment of reinforced concrete (RC) infrastructure. Un­
controlled cracking, in both width and frequency, can allow the ingress 
of deleterious substances and cause corrosion of the reinforcement, 
thereby compromising structural integrity (Arya & Ofori-Darko, 1996; 
Beeby, 1978; Otieno et al., 2010, 2012). Additionally, excessive cracking 
may raise concerns regarding watertightness and the appearance of 
concrete structures (Basteskår et al., 2019; Beeby, 1978). Serviceability 
design therefore restricts crack widths to permissible limits, ensuring the 
risks to service life remain acceptable. Designing for the serviceability 
limit state (SLS) therefore requires predicting crack widths in concrete 
structures using key parameters that influence cracking behaviour.

The stress and strain conditions surrounding a crack are influenced 
by the bond between steel and concrete that develops over a transfer 

* Corresponding author.
E-mail address: morty.hagh@unsw.edu.au (M.M. Hagh). 

length of So. The crack width is, therefore, only influenced by the strain 
difference between steel and concrete in this region of length 2So centred 
at the crack line, in which the reinforcing bar slips within the concrete. 
During crack formation, this transfer region is confined to a fraction of 
the actual crack spacing. As more cracks form, creating a stabilised 
pattern, the measured crack spacing, S, eventually converges to a dis­
tribution bounded by So ≤S ≤2So. In the absence of strain localisation, 
the crack spacing distribution aligns with that of crack widths during the 
stabilised cracking stage (Bal´azs et al., 2013; Borosny´oi & Bal´azs, 2005; 
Sturm et al., 2022). Under these conditions, the compatibility equation 
may be used to determine the average crack width, wavg, in a member. 
That is: 

wavg = Savg ε1
(1) 

In this formulation, Savg is the average crack spacing, and ε1 is the 
principal tensile strain of the RC member, ignoring elastic strains in 

https://doi.org/10.1016/j.cacaie.2026.100184
Received 8 April 2026; Received in revised form 10 August 2026; Accepted 10 August 2026  

Available online 11 August 2026 
1093-9687/© 2026 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license ( http://creativecommons.org/licenses/by- 
nc-nd/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

concrete. This formulation does not explicitly account for the variation 
in crack width through the depth of the concrete cover. Instead, it de­
termines crack widths at the depth where crack spacing and principal 
tensile strain are considered. With these assumptions, Eq. 1 is directly 
applicable to the stabilised cracking region, but it can also be extended 
to crack formation when substituting Savg for a design transfer length 
(fib, 2013) or by utilising the final spacing of a stabilised cracking 
pattern as an approximation (Collins & Mitchell, 1997; Susetyo, 2009).

Despite the deterministic approach outlined above, cracking 
behaviour in reinforced concrete has an inherent stochastic component 
that governs the overall cracking profile. Spatial variability of material 
properties introduces randomness into cracking behaviour that cannot 
be captured by deterministic models (Sturm et al., 2022). Further, 
deterministic values of average or maximum crack widths observed in 
isolated occurrences are of limited relevance to large infrastructure 
systems. Instead, serviceability assessments focus on the probability of 
exceedance beyond a critical threshold determined through reliability 
analysis. This probability-of-exceedance threshold is commonly set at 
5%, corresponding to the 95th percentile of the crack width distribution 
in a member (Bal´azs et al., 2013), and is referred to as the characteristic 
crack width, wk, in design standards. In existing semi-analytical models, 
this characteristic crack width is related to the average width by: 

wk = β wavg
(2) 

where β is a scalar factor derived from the statistical distribution of crack 
widths within a member. For tensile and flexural cracks in RC elements, 
this factor is commonly determined by assuming that widths follow a 
statistical distribution similar to that of crack spacings, and it is subse­
quently computed from the observed spacing data (Bal´azs et al., 2013; 
Borosny´oi & Bal´azs, 2005; BS EN 1992-1-1, 2023; CEB-FIP, 1993; Sturm 
et al., 2022).

Numerous frameworks have been proposed to describe the distri­
bution of crack spacing and widths (Beeby & Scott, 2004; Murray et al., 
2018; Sturm et al., 2022). Among the well-established analytical ap­
proaches, the Tension Chord Model defines the variation of crack 
spacing in uniaxial tension as follows: 

Sr = λSr0,
0.5 ≤λ ≤1.0
(3) 

Sr0 = fct ϕ(1 −ρs)

2τb0 ρs
= 2So
(4) 

where Sr0 represents the theoretical maximum spacing (twice the 
transfer length So) determined using the stepped rigid plastic bond-slip 
relationship in Eq. 4, in which ϕ is the reinforcing bar diameter, ρs is 
the reinforcement ratio, fct is the tensile strength of concrete, and τb0 is 
the bond shear stress prior to yield of steel (Marti et al., 1998). While this 
framework provides a theoretical upper limit governed by bond me­
chanics, it does not adequately characterise the distribution required for 
percentile-based metrics, thereby necessitating additional probabilistic 
studies, either statistical or numerical.

To address this, Murray et al. (2018) conducted a statistical analysis 
of 81 RC tension and flexural specimens and found that crack spacing is 
best represented by an inverse Gaussian distribution. For practical 
design applications, the crack spacing data are first normalised by 
dividing each spacing by the sample mean, yielding a dimensionless 
variable with a mean of 1.0 and a standard deviation of 0.31. The dis­
tribution of this normalised variable may be approximated by a normal 
distribution, which implies a ratio of 1.51 for S0.95/Savg (Murray et al., 
2018). Sturm et al. (2022) obtained a similar ratio of 1.48 through nu­
merical simulation of tensile cracking with partial-interaction 
mechanics.

While these studies have examined the distribution of crack char­
acteristics in RC tie elements, an extension to larger-scale, member-level 
behaviour of diagonal cracking has not been thoroughly investigated. 
This lack of rigorous data on diagonal crack widths can be partly 

attributed to the absence of a suitable measurement method to capture 
the relatively complex behaviour of diagonal cracks. As a result, his­
torical shear experiments have relied primarily on a limited number of 
manually recorded crack characteristics, specifically widths. Such 
measurements may be insufficient to fully describe the statistical dis­
tribution required for comprehensive probabilistic analyses comparable 
to those developed for tensile cracks.

Consequently, empirical parameters were introduced into otherwise 
analytical diagonal crack-width prediction models based on manual 
measurements (CEB-FIP, 1978; Collins & Mitchell, 1997; Deluce et al., 
2014; Kaufmann & Mata-Falc´on, 2017; Ou & Bui, 2024; Zakaria et al., 
2011). The resulting empirically derived parameter β, representing the 
ratio of characteristic to average diagonal crack width, has been shown 
to exhibit considerable variability, ranging from 1.4 (Zakaria et al., 
2009), 1.5 (CEB-FIP, 1993), 1.7 (AS 3600, 2021; BS EN 1992-1-1, 
2023; CEB-FIP, 1978; Collins & Mitchell, 1997; CSA A23.3, 2024), and 
up to 3.0 (Adebar & van Leeuwen, 1999). Given that β is largely inde­
pendent of concrete strength and reinforcement ratio in existing for­
mulations (Beeby, 1979; Borosny´oi & Bal´azs, 2005), its wide variation 
across studies suggests that the probabilistic behaviour of diagonal 
cracking cannot be reliably characterised using limited manual mea­
surements available in the literature.

2. Methods for characterisation of cracking in the literature

2.1. Manual measurements

Manual measurement techniques used to characterise cracking often 
simplify key characteristics of diagonal cracks, such as spacing and 
inclination, to average values, thereby failing to capture their full dis­
tribution. For instance, the relationship between diagonal crack spacing 
and inclination is generally expressed by Eq. 5: 

Sθ =
1
sin θcr,avg

+ cos θcr,avg

(5) 

Sx

Sy

where Sx and Sy denote unidirectional crack spacings measured in the x- 
and y-directions, respectively, and θcr,avg is the average crack inclination 
relative to the longitudinal reinforcement. This expression was origi­
nally introduced in the crack-width prediction model of the Modified 
Compression Field Theory (Collins & Mitchell, 1997; Vecchio & Collins, 
1986), and later confirmed as an upper-bound approximation to the 
exact theoretical solution for diagonal crack spacing (Dabbagh & Foster, 
2006; Kaufmann & Marti, 1998; Marti et al., 1998). In experiments 
measuring crack spacings, this framework is typically implemented 
using only average crack characteristics. For instance, in shear panel 
experiments conducted at the University of Toronto, unidirectional 
spacings (Sx and Sy) are obtained by dividing a reference length by the 
number of crossing cracks (Andr´e, 1987). A similar approach is adopted 
in other panel tests, and more broadly, in beams that exhibit diagonal 
shear cracks, where a global average inclination is also assumed 
(Gaston, 2023; Sturm et al., 2022; Susetyo et al., 2013; Vecchio & 
Collins, 1986). This simplification treats the spacing between crack 
lines and their inclination as uniformly distributed, thereby neglecting 
their local variations and the spatial heterogeneity of the cracking 
pattern.

In contrast, crack widths are usually measured locally using crack 
microscopes, PI gauges, or demountable mechanical (DEMEC) strain 
gauges, which record relative displacement between crack lips at a 
desired location, typically with an uncertainty of less than 0.01 mm. 
Although these measurements may yield a more refined distribution, 
they are often labour-intensive and therefore sparse. Recent studies have 
proposed alternative methods, such as employing grids of LVDTs to 
improve the distribution of crack-opening measurements (Campana 
et al., 2013; Ruggiero, 2015), but these require extensive 

2 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

instrumentation, which, in turn, limits their practicality in many 
experimental settings.

Thus, manual methods provide practical estimates of average crack 
geometry but neglect local variations in spacing and inclination or lack 
the required resolution for probabilistic characterisation of widths. 
Consequently, existing analytical shear models validated against 
manually obtained crack measurements often simplify crack patterns 
and assume uniform distributions to represent crack characteristics 
(Bentz, 2000; Deluce et al., 2014; Susetyo et al., 2013; Vecchio, 2000; 
Vecchio & Collins, 1986). Though broadly applicable to global strength 
predictions, this assumption’s validity may not be warranted for local 
serviceability studies.

2.2. Image-based methods

Recent studies seek to address the limitations of manual crack 
characterisation by employing automated means to extract cracking 
data from digital images of RC members. These image-based methods 
generally involve crack detection, followed by direct or indirect 
extraction of crack kinematics. Direct approaches measure crack kine­
matics from pixel intensities (Vincens et al., 2024), whereas indirect 
approaches estimate crack widths from deformation fields or employ 
other mechanics-based methods.

Among these, direct image-based methods detect cracks using tech­
niques ranging from conventional approaches, such as thresholding and 
edge detection (Abdel-Qader et al., 2003; Avenda˜no et al., 2024; Cho 
et al., 2018; Hutchinson & Chen, 2006), to advanced methods 
leveraging deep neural networks (Rezaie et al., 2020; X. Yang et al., 
2018). Regardless of the method, the outcome is typically a binary 
crack mask, in which crack width is defined as the orthogonal distance 
between the opposing crack lips. This approach therefore requires the 
crack lips to be resolved in the input image. This pixel-based measure­
ment is then converted into physical units using the known image res­
olution (Adhikari et al., 2014; Avenda˜no et al., 2024; Shan et al., 2016; 
Yamaguchi & Hashimoto, 2009). In addition to width, crack slip (i.e., 
relative sliding between opposing crack surfaces) and inclination can be 
extracted by considering local kinematic coupling (Pantoja-Rosero et al., 
2022; Y. Yang et al., 2018).
Given appropriate image inputs, these direct image-based extraction 
methods can perform localised crack kinematic measurements at the 
pixel level, offering higher spatial resolution along the crack path than 
conventional manual techniques. Yet direct approaches that extract 
crack kinematics from pixel intensities are inherently sensitive to input 
quality, with image resolution, noise level, and the choice of segmen­
tation algorithm critically affecting measurement accuracy (Mohan & 
Poobal, 2018; Munawar et al., 2021). Consequently, such methods 
typically require standardised, high-resolution digital images acquired 
under controlled lighting and surface conditions, with crack lips 
resolved, to ensure reliable performance. This requirement limits their 
applicability to high-quality imagery, which has generally been ach­
ieved only for small-scale RC specimens in recent studies.

Indirect image-based approaches analyse strain fields to detect and 
quantify cracks in larger RC members. Among these, digital image cor­
relation (DIC) provides quasi-continuous deformation measurements 
and a refined representation of the strain field, from which surface 
cracks can be identified using reference points analogous to those in a 
virtual DEMEC tool. Manual placement of reference points, however, 
can be labour-intensive, limiting the number of feasible observations 
(Zhang et al., 2024), and can be often biased toward capturing only the 
widest cracks (Gehri et al., 2020; Ruocci et al., 2016). Automated 
placement of reference points through thresholding of the DIC-measured 
surface strains has reduced this subjectivity, achieving a mean absolute 
error of 0.08 mm in crack width measurements (Ruocci et al., 2016), and 
has been subsequently extended to diagonal shear cracks with improved 
robustness to local rotations using full-field experiments (Gehri et al., 
2020).

Despite these advances, there remain challenges in probabilistic 
serviceability studies of RC members, particularly in shear. Given the 
recent emergence of DIC compared with the long history of RC labora­
tory testing, much of the available literature on shear experiments still 
includes manually measured crack data. Although models in both the 
literature and design codes emphasise the significance of crack spacing 
(Broms, 1965; CEB-FIP, 1978) and crack inclination in diagonal shear 
cracks (BS EN 1992-1-1, 2023; Collins & Mitchell, 1997; Deluce et al., 
2014; Kaufmann & Marti, 1998), earlier studies often do not report 
these key parameters. When available, the data are typically limited to 
sparse measurements that fail to capture the full statistical distribution 
of crack characteristics. In reviewing the results of RC shear panel ex­
periments reported in the literature, fewer than 55% included crack 
width measurements, approximately 20% reported crack spacings, and 
only 3% documented crack inclinations. Notably, none of the studies 
reported distributions of these crack-characteristic parameters. 
Repeating these experiments to obtain detailed crack distributions using 
advanced techniques such as DIC is neither economical nor efficient, 
given the complexity of the test setups. Moreover, the available photo­
graphic records from these historical experiments often lack the reso­
lution needed to clearly capture crack lips, also rendering existing 
image-based methods ineffective. An alternative approach is thus 
required to extract diagonal crack characteristics with a level of detail 
comparable to digital correlation techniques, while remaining appli­
cable to historical experiments and suitable for shear serviceability 
studies.

Further, manual and image-based measurement methods limit the 
study of crack development to crack widths, crack slips, and, in some 
instances, inclinations, with no standardised method for directly 
measuring crack spacing. As such, spacings, even in DIC-equipped ex­
periments, are obtained indirectly through consolidating cracks into a 
set of parallel lines with uniform spacing. This approach may be suitable 
for element-level analytical models (Gehri et al., 2023), where spacing 
distributions may be of secondary importance; however, it neglects key 
probabilistic aspects of cracking for serviceability studies. Without 
independently measured crack spacing and its variance, SLS design 
formulations are limited to simplified deterministic relationships, lead­
ing to high levels of unexplained error and uncertainty. This limitation 
impedes a comprehensive understanding of the relationship between 
crack width and spacing, particularly in complex cases such as diagonal 
shear cracking. An independent and standardised method for measuring 
crack spacing is therefore essential for developing reliable probabilistic 
crack-width prediction models.

This study proposes a crack-characterisation framework that com­
bines image-based extraction of crack geometry with compatibility- 
based evaluation of crack kinematics. Image-processing techniques are 
used to identify crack paths, inclinations, and spacings, while compati­
bility relationships are employed to derive crack widths and crack slips. 
This combination constitutes the hybrid approach adopted in the present 
framework. Its methodological novelty lies in enabling spatially 
distributed crack measurements without requiring high-resolution im­
ages or locally resolved crack lips. It also permits the characterisation of 
spatial variations in crack spacing within complex crack patterns, such 
as diagonal cracking, without reducing the cracking pattern to uni­
formly spaced, parallel cracks. By addressing the limitations of sparse 
manual measurements and existing image-based methods, the frame­
work enables detailed post-hoc characterisation of cracking in RC 
members using existing photographic records and supports the devel­
opment of probabilistic serviceability models. It is therefore particularly 
suitable for historical shear tests, as demonstrated in this study, where 
direct crack measurements are limited, and existing image-based 
methods may be inapplicable.

3 
```

## PDF Page 004

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

3. Hybrid image-based crack characteristic extraction 
framework

This section describes the crack-extraction framework developed for 
reinforced concrete panels subjected to pure shear loading. These panels 
are used because they experience uniform shear stress throughout the 
material volume, avoiding the additional complexity associated with 
flexural behaviour, such as compression regions and variations in 
bending moment along the length. The process begins by registering and 
segmenting crack lines in images and representing them as binary 
matrices. The inclination of cracks and the physical spacing between 
them are then measured to obtain a spatial distribution of these pa­
rameters. These crack characteristics are kinematically coupled to 
derive a detailed distribution of crack widths and crack slips suitable for 
probabilistic serviceability studies.

3.1. Image preprocessing and segmentation

In the preprocessing stage, full-field photographs are first digitised at 
a high resolution to preserve image fidelity. Despite this, variations in 
camera angle and distance to the specimen during image acquisition 
introduce geometric distortions that affect the spatial alignment of crack 
patterns across load stages. To ensure spatial consistency, an image 
registration procedure is implemented to correct differences in specimen 
position, orientation, scale, and perspective. Feature-based registration 
is performed using the Speeded-Up Robust Features (SURF) algorithm, a 
scale- and rotation-invariant interest point detector that identifies and 
matches distinctive local features between a reference and a moving 
image (Bay et al., 2006). In this study, the uncracked state of a specimen 
is designated as the reference, while subsequent load stages are treated as 
moving images.

Where an uncracked-state image is unavailable, an early load-stage 
image without visible cracking may be used as an alternative refer­
ence. Feature matching is primarily achieved using Zurich targets 
affixed to the specimen in a grid pattern (numbers 1–16, as shown in 
Fig. 1), providing consistent reference points across all load stages. A 
best-fit transformation matrix, derived from the matched Zurich targets, 
aligns each cracked-specimen image to its uncracked state, thereby 
eliminating geometric discrepancies due to variations in camera setup 
during acquisition.

Next, the influences of lighting or colour are removed from the image 
by converting the photographs to a binary matrix, I, where cracks are 
denoted as ones (1s) against a background filled with zeros (0s), as 
outlined by: 

{

1,
crack lines,

I(x, y) =

(6) 

0,
otherwise.

To obtain the binary representation, crack lines are segmented using 
either thresholding or more sophisticated edge-based detectors, such as 
the Canny or Fast Haar Transform (FHT) algorithms (Abdel-Qader et al., 
2003; Hutchinson & Chen, 2006). In contrast to many existing 
image-based studies, subsequent procedures in this framework do not 
directly rely on pixel intensities for crack quantification and therefore 
impose relatively relaxed requirements on the segmentation technique. 
In this study, a general thresholding approach was sufficient for seg­
menting crack lines in most of the reviewed RC members. The binary 
representation of the uncracked state is then subtracted from subsequent 
cracked stages to remove traces of instrumentation, such as LVDTs and 
Zurich targets, which remain fixed in position across all stages owing to 
prior image registration. The binary outline then undergoes morpho­
logical operations to ensure the connectivity of crack lines and to 
remove residual noise from over-segmentation, surface defects, 
non-uniform lighting, or contrast variations. Finally, crack lines are 
thinned to a single-pixel width, such that only the outline defined by the 
centreline of the crack opening remains. These morphological 

Fig. 1. Photograph of panel specimen TP1A at V = 3.15 MPa (Load Stage 5) 
tested at the University of Toronto, Canada (a), and segmented binary matrix 
representation of cracked panel TP1A (b) (Andr´e, 1987).

operations limit the influence of segmentation variations on the crack 
characteristics extracted in subsequent steps.

Fig. 1 illustrates the conversion of a cracked RC panel photograph 
into binary format for specimen TP1A, tested under pure shear stress. 
This specimen was a concrete panel measuring 889 mm × 889 mm × 70 
mm, reinforced with 6 mm conventional steel bars arranged in two 
layers to achieve longitudinal and transverse steel ratios of 2.04% and 
1.02%, respectively, with a relatively small clear cover depth of 6 mm. 
This specimen was tested in 1987 using the Shear Panel Tester at the 
University of Toronto, as part of the early experimental programs that 
contributed to the development of the Modified Compression Field 
Theory (Andr´e, 1987; Bentz, 2000; Vecchio, 2000; Vecchio & Collins, 
1986), used extensively in existing shear design guidelines (AS 3600, 
2021; CSA A23.3, 2024). For consistency, the same specimen is used 
to demonstrate subsequent extractions of crack characteristic parame­
ters in this study.

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

3.2. Determination of the crack inclination

Shear crack prediction formulations extend the bi-directional crack 
spacing concept originally developed for RC ties to diagonal cracking by 
incorporating a trigonometric function of the crack inclination, as 
shown in Eq. 5. This approach establishes inclination as a key parameter 
in the global cracking behaviour of RC elements. At the local scale, crack 
inclination is directly linked to the kinematics governing relative 
displacement rates of crack lips. An effective representation of this 
parameter must therefore consider local variability while maintaining a 
resolution suitable for global-scale modelling. This section details the 
procedure for measuring crack inclination from RC images, accounting 
for sensitivity to crack roughness and image quality.

The inclination extraction process presented herein utilises spatial 
moment-based image analysis, consistent with approaches commonly 
adopted in DIC and pixel intensity-based methods (Gehri et al., 2020; 
Pantoja-Rosero et al., 2022). In this method, first- and second-order 
spatial moments (Mpq and μpq) of each crack line are evaluated within 
a moving window to construct an equivalent ellipse that approximately 
describes the local crack geometry. The orientation of the ellipse’s major 
axis with respect to the global coordinate system defines the local crack 
inclination, which is subsequently assigned to the pixel at the centre of 
the inclination window. The window is translated pixel-by-pixel along 
the crack pattern, enabling inclination estimates for every crack pixel. 
The corresponding mathematical definitions are provided below, and 
Fig. 2 illustrates this procedure for the panel specimen under study. 

∑

∑

xpyq I(x, y)
(7) 

First-order spatial moments:
Mpq =

x

y

Ellipse centroid: x = M10

and y = M01

(8) 

M00

M00

∑

∑

(x −x)p(y −y)q I(x, y)

Second-order spatial moments: μpq =

x

y

(9) 

2tan−1
(
2μ11
μ20 −μ02

)

Major-axis orientation: θcr = 1

(10) 

Local crack inclination measurements may be represented either 

through spatial mapping or by consolidation into a statistical distribu­
tion. Fig. 3 demonstrates both the spatial and statistical representations 
for specimen TP1A. The observed scatter is well approximated by a 
normal distribution, as suggested in previous studies (Maekawa et al., 
2003; Ruggiero, 2015).
To obtain physically meaningful inclination fields from locally 
extracted measurements, some degree of spatial regularisation is 
required. Crack inclination has been characterised in earlier work using 
length-based weighting of individual crack segments (Maekawa et al., 
2003). Comparable regularisation can also be achieved implicitly 
using a moving window, as adopted here. As a result, the local crack 
inclination measurements exhibit slight sensitivity to the selected win­
dow size. A smaller window tends to yield more fluctuating local incli­
nation values, whereas a larger window smooths the measurements 
towards the global average crack inclination. The choice of window size 
should therefore reflect both the desired physical resolution and the 
quality of the input media.

With respect to physical resolution, common practice in the litera­
ture is to use a window equal to the maximum aggregate size when 
measuring local crack inclination in digital space, where high-resolution 
data on crack roughness are available (Gehri et al., 2020). In this study, 
crack lines are traced from historical photographs where such roughness 
details are often indistinct. In these cases, the resolution of the available 
media may govern the appropriate window size for the inclination.

Most of the historical panel images examined were available only as 
film negatives or photographic prints, which recorded crack traces 
rather than the actual crack lines, thereby introducing an intrinsic down- 
sampling effect. Instead of preserving the true roughness of cracks, these 
markings represent smoothed approximations of crack geometry, with 
fidelity varying according to specimen size, testing setup, and accessi­
bility. For larger specimens, in particular, crack marking is more labour- 
intensive and typically yields lower-resolution traces. For instance, in an 
experimental campaign involving specimens up to 1626 mm in size, 
crack tracing segments of approximately 20 mm were reported, 
exceeding the aggregate size (Ruggiero, 2015). Thus, in certain histor­
ical photographs where roughness details are not visible, the inclination 
window size should also account for the granularity of traced cracks 
relative to the actual crack geometry.

To assess the influence of this effect, a sensitivity study was per­
formed using high-resolution images in which both actual crack lines 

Fig. 2. Process of crack inclination measurement using a fitted ellipse in a moving window for panel TP1A.

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 3. Spatial (a) and statistical (b) representations of crack inclinations 
measured with respect to the X-axis reinforcement. A measurement window 
equal to the maximum aggregate size of 10 mm is used.

and their corresponding marked traces were visible. The results indi­
cated no significant variation in the distribution of local crack inclina­
tion for window sizes up to twice the aggregate size. Accordingly, the 
aggregate size is conservatively adopted in this study as the character­
istic window size for defining local crack inclinations, consistent with 
established DIC-based techniques. The same window size is subse­
quently used to extract other crack characteristics discussed in the 
following sections. Details of this sensitivity study are provided in the 
Supplementary Materials.

3.3. Determination of crack spacing

In the kinematic formulation of cracks at service, the physical 
spacing between crack lines is related to crack widths per Eq. 1. For 
reinforced concrete ties in direct tension, this spacing is typically 
determined by measuring the distance between adjacent cracks, often 
disregarding local variations in crack inclination. This technique can be 
considered a reasonable approach, as the measurements in such ele­
ments are generally aligned with the principal tensile strain, which is 
orientationally stable. In the case of diagonal shear cracking, however, 

the direction of the principal strain can rotate as loading progresses. This 
leads to the formation of new crack segments at angles that differ from 
those observed at earlier stages. As such, predefined measurement di­
rections, such as horizontal or other fixed-datum orientations, may no 
longer be applicable at advanced load stages. A more robust approach 
involves measuring crack spacing locally in a direction orthogonal to 
each crack line. This method ensures that the recorded measurements 
remain co-directional with the principal tensile strain at the specific load 
stage in which they are captured, thereby preserving the kinematic 
consistency of the analysis.

To obtain a crack spacing distribution, orthogonal distances between 
crack lines are measured using an exact Euclidean Distance Transform 
(EDT). The EDT computes the distance from each pixel to the nearest 
region of interest. In this study, the EDT is implemented as a vector-based 
distance transform, Dv, mapping each pixel in the binary matrix, I, to the 
nearest crack pixel as follows: 

Dv(x, y) = (i* −x, j* −y)
(11) 

where the nearest crack pixel (i*, j*) for a given point (x, y) is determined 
using the Euclidean distance metric as defined by: 

(i,j)∈Bcr
(x −i)2 + (y −j)2
√

(i*, j*) = arg min

(12) 

Bcr = {(i, j)|I(i, j) = 1}
(13) 

In a continuous domain, this ‘nearest’ criterion ensures any 
measured distance is orthogonal to the crack line at the reference point. 
In the discrete pixel space of crack images, however, orthogonality is not 
guaranteed and must be enforced using the crack inclination field. Let ̂n 
denote the unit normal vector of the crack line constructed from the 
local inclination θcr. The projected distance map orthogonal to the crack 
geometry is then given by: 

D(x, y) = Dv(x, y)⋅̂n(i*, j*)
(14) 

The above formulation is implemented in MATLAB®’s Image Pro­
cessing Toolbox™ (MathWorks, 2024) using Maurer’s EDT algorithm 
(Maurer et al., 2003). Fig. 4 shows the distance map for panel specimen 
TP1A, where the cracks correspond to local minima (troughs) of the 
distance field. In this representation, local maxima (peaks) located in the 
uncracked region between adjacent cracks indicate the points furthest 
from each crack line and are used to determine the spacing.

Segmentation of these peaks is performed using Meyer’s watershed 
transform algorithm. This computation technique treats the image as a 
topographic surface, dividing it into several catchment basins based on 
pixel intensities. Each pixel is assigned to the nearest regional minimum 
(mp) using a topographic distance metric (TD). At the boundaries be­
tween basins, ridge lines emerge, consisting of pixels equidistant from 
two or more minima (Meyer, 1994; Szeliski, 2022). In this study, crack 
lines are treated as the regional minima (mp) in Meyer’s algorithm, and 
the topographic distance metric (TD) is defined using the previously 
introduced Euclidean distance map. The resultant ridge lines correspond 
to the local maxima of map D, located at the farthest points from crack 
objects. For adjacent cracks, these local maxima are positioned 
approximately equidistant from the neighbouring cracks. 

⎧
⎨

⎫
⎬

∃p ∕= q such that

Wridge lines =

⎩(i, j)

(

)

(

)

TD

(i, j), mp

= TD

(i, j), mq

= min

r
TD((i, j), r)

⎭

(15) 

It is observed that the general watershed algorithm segments all local 
maxima, which may not be co-directional with the global crack incli­
nation. Thus, customised connectivity is further enforced in assigning 
neighbouring pixels to catchment basins. Finally, the crack spacing 
matrix S is obtained by scaling the recorded distance peaks with a 
calibration factor α. This is defined as: 

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 4. Distance transform field for panel TP1A at V = 3.15 MPa: (a) contour 
plot of the distance field, with the dotted line indicating the horizontal diago­
nal; (b) corresponding distance profile along the diagonal, highlighting the 
troughs at crack locations and the peaks between adjacent cracks.

{ α D(x, y),
if (x, y) ∈Wridge lines,

S(x, y) =

(16) 

0,
otherwise.

where the factor α accounts for the image resolution, converting pixel- 
based distances into physical crack spacings. Compared with the cali­
bration techniques used in existing image-based methods, the proposed 
approach is robust to low-resolution images because it relies on pixel 
values that capture larger spatial features, such as crack spacing, rather 
than finer details, such as crack widths, which may not be visible in 
historical images.

The resultant crack spacing is defined at the local maxima of the 
distance map within the uncracked region between adjacent cracks. It 
represents the sum of orthogonal distances from this location to the two 
neighbouring crack lines and therefore corresponds to the full local 
spacing between them. This construction accounts for the possibility 
that adjacent crack paths may be non-parallel, such that a single shortest 
distance orthogonal to both cracks may not exist. This is particularly 
evident in complex crack patterns involving branching or local varia­
tions in inclination, as commonly observed in shear cracks. In such 

cases, the shortest distance between two cracks may not be orthogonal 
to both and therefore may not accurately represent the spacing param­
eter required for local compatibility in Eq. 1. The spacing defined in Eq. 
16 instead provides a compatibility-consistent measure by combining 
the locally orthogonal distances from the midpoint of the uncracked 
region between adjacent cracks to each neighbouring crack.

The final output of the algorithm is visualised spatially as a map of 
local crack-spacing measurements. At each load stage, this map can also 
be represented as a density distribution, as shown in Fig. 5, providing 
quasi-continuous crack-spacing measurements pertinent to service­
ability analyses. Peaks in these distributions often correspond to char­
acteristic structural spacings, such as the reinforcement layout or, for 
panel elements, the spacing of shear keys where stress is applied. For 
specimen TP1A, the two characteristic spacings are 89 mm and 126 mm, 
respectively, which appear as distinct peaks in the extracted statistical 
distribution in Fig. 5.

When crack images at different load stages are available, spacing 
measurements can be consolidated to average values and used to track 
crack development across the loading regime, as demonstrated in Fig. 6. 
Sudden drops indicate the formation of new cracks, constituting the 
early stage known as crack formation. In contrast, an asymptotic 
behaviour at higher loads indicates that a stabilised crack pattern has 
been reached.

The following section outlines the procedure for extracting the 
normal and tangential components of the relative displacement of crack 
lips (i.e., crack width and crack slip) using local compatibility, thereby 
complementing the crack characteristics already obtained.

3.4. Determination of crack displacement

The cracking behaviour of concrete in RC tension ties can often be 
readily captured with Eq. 1 due to both the fixed principal strain di­
rection throughout the loading and the relatively small tie width, which 
simplifies the cracking geometry. These effects result in near-straight, 
parallel cracks with minimal variance in inclination and width along 
each line. In the case of diagonal shear cracks in large-scale panel ele­
ments, however, this behaviour is more complex. As loading progresses, 
cracks may form in the direction of the principal tensile strain, as 
determined by the member's response. As more cracks form and steel 
bars are engaged, the principal strain angle may rotate and deviate from 
the direction of existing cracks, especially when longitudinal and 
transverse reinforcement are in unequal proportions. This results in di­
agonal cracks that are globally equidirectional but exhibit significant 
local variation in both opening and inclination across the specimen, 
even along each crack line. This section describes the derivation of this 
spatial variation of crack geometry and displacement using local 
compatibility.

While the compatibility relationship in Eq. 1 is readily applicable to 
the global behaviour of inclined cracks and to the evaluation of 
consolidated average crack kinematics, it requires adjustments when 
applied locally. The principal strain orientation θε governs the direction 
of the resultant relative displacement vector δ across the crack, which 
may not coincide with the local direction of an existing crack line, θcr. In 
such cases and in general, the resultant displacement vector can be 
decomposed into normal and tangential components with respect to the 
crack surface, corresponding to the crack width (w) and crack slip (s), 
respectively, as follows: 

δn = w = δ ⋅̂ n
(17) 

δt = s = ‖ δ ×̂ n ‖
(18) 

The magnitude of the displacement vector δ at a crack pixel can be 

estimated using local compatibility. To this end, a function Sref

(x,y) is first 

defined to assign to each crack pixel (x, y) on the binary map I the 
corresponding orthogonal spacing to the adjacent crack line from the 

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 5. Spatial representation (a) and density representation (b) of crack 
spacing measurements inside Zurich targets for panel TP1A at V = 3.15 MPa, 
using a minimum spacing threshold set to the aggregate size. For comparison, 
the average manually measured spacing for this specimen is reported as 97 mm.

previously extracted spacing map S. Using the principal tensile strain 
vector ̃ ε1 derived from loading records, the normal and tangential 
components of the crack displacement at a reference point are then 
computed from the displacement contributions on both sides of a crack 
line, as given by: 

∑1

w(x, y) = I(x, y)

2 Sref
(x,y) (̃ε1⋅̂n(x, y))
(19) 

∑1

2 Sref
(x,y) ‖̃ ε1 ×̂ n(x, y) ‖
(20) 

s(x, y) = I(x, y)

The result is a spatial distribution of crack widths and crack slips, 
corresponding to the normal and tangential crack displacements. Each 
crack width or crack slip value is computed at pixel/measurement lo­
cations using the local compatibility relationship presented in Eqs. 19 
and 20, thereby yielding a pointwise crack displacement field. Crack 
displacement evolution at subsequent load stages can be obtained 
similarly by incrementing the principal tensile strain vector in these 
equations. The resulting crack width map for panel TP1A is presented in 
Fig. 7a.

Fig. 6. Crack spacing development across loading for panel TP1A, showing 
boxplot distribution of crack spacing at each load stage.

From this spatial map, the local crack-width values at all crack pixel 
locations are extracted and compiled into a measurement dataset, with 
each location contributing a single value. The empirical cumulative 
distribution function (CDF) is then obtained from this dataset, as illus­
trated in Fig. 7b. Statistical metrics relevant to serviceability studies, 
including the mean and characteristic crack widths, can subsequently be 
determined from this distribution.

4. Validation of the methodology

The proposed technique is evaluated against manual measurements 
of crack characteristics from historical experiments that did not use DIC. 
This dataset assembles images of 39 reinforced concrete panel experi­
ments across five campaigns conducted at the University of Toronto 
(Andr´e, 1987; Carnovale & Vecchio, 2014; Luo & Vecchio, 2016; 
Susetyo et al., 2013; Vecchio & Collins, 1986), where the manual 
method introduced earlier was used to measure crack characteristics. 
Binary images of cracked panels from three experimental campaigns are 
available in the literature (Davoudi et al., 2020), while the remaining 
images were retrieved, processed, and binarised for this study. From this 
set, stages with extremely sparse crack patterns, with fewer than three 
cracks, are excluded, as they are often observed in the early 
crack-formation stage or in premature edge failures. The final dataset 
contains 179 images of cracked shear panels exhibiting both crack for­
mation and stabilised patterns relevant to the serviceability limit state.

A separate validation set is used to evaluate crack-width measure­
ments from panel images. This set contains 22 experiments on reinforced 
concrete panels across six studies conducted at the University of Toronto 
(Andr´e, 1987; Meyboom, 1987; Proestos et al., 2016; Susetyo et al., 
2013; Vecchio & Collins, 1986; Xie et al., 2011). This is largely 
disjoint from the crack spacing dataset to ensure that the performance of 
the proposed algorithm in measuring widths and spacing is evaluated 
independently. Similarly, sparse crack patterns are omitted for practical 
reasons. In addition, any load stages that occur after the global onset of 
steel yielding are not relevant to the assessment of service-level loading 
and are excluded to prevent crack localisation effects from disturbing 
the strain field. A detailed list of the specimens included for validation is 
provided in Appendix A.

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 7. Spatial map (a) and cumulative distribution curve (b) of crack widths in 
panel TP1A at V = 3.15 MPa (Load Stage 5).

4.1. Results of extracted crack spacings and widths

For each specimen, the spatial map of crack spacing is first consoli­
dated into a statistical distribution, and its mean is compared with 
manually measured average values. The same crack-width dataset is 
used to validate the proposed algorithm against reported maximum 
crack widths or local measurements from photographs. Fig. 8 and Fig. 9
summarise the performance of the proposed method on the historical 
validation datasets, comparing average and maximum crack character­
istics with corresponding manually measured values reported in the 
literature, where available.

A direct comparison of average crack-spacing measurements shows 
strong agreement between the hybrid image-based and manual 
methods, with a coefficient of determination (R2) of 0.96 and a coeffi­
cient of variation (CoV) of 0.16. Similarly, average crack width mea­
surements exhibit comparable performance when evaluated against 
reported values from the independent dataset. The level of agreement is 
attributed to the algorithm’s indirect approach, in which, rather than 
pixel-based intensities, the crack width is calculated from scaled 

kinematic data, thereby yielding lower sensitivity to image resolution. 
The maximum crack width measurements, however, show a slightly 
greater scatter relative to the average kinematics. The diminished per­
formance observed in percentile-based crack-width statistics is partially 
attributed to errors introduced during segmentation. This aspect has a 
pronounced impact on individual measurements but tends to diminish 
when averaged. Further, the benchmark data are subject to uncertainty 
due to systematic measurement errors, as historical studies typically 
relied on crack comparators rather than microscopes, thereby intro­
ducing additional uncertainty into individual width measurements.

5. Discussion of results

This section compares the scope and performance of the proposed 
framework with existing image-based techniques and discusses its lim­
itations and sources of uncertainty. Building on this evaluation, two 
probabilistic studies of diagonal shear cracks are presented to demon­
strate the framework’s applicability to serviceability assessment.

5.1. Scope and performance comparison to existing methods

Lighting conditions, resolution, and contrast can introduce substan­
tial error and uncertainty into crack kinematic estimates obtained using 
image-based approaches (Mohan & Poobal, 2018; Munawar et al., 
2021). As a result, existing image-based methods that primarily rely 
on individual pixel intensities require images with uniform lighting and 
resolution and may lack sufficient accuracy when applied to photo­
graphs from historical experiments, which were not originally acquired 
for quantitative image analysis and often contain only crack markings. 
To address these limitations, the proposed framework combines 
image-based crack geometry with local crack-kinematic compatibility to 
extract spatially distributed crack measurements. This integration con­
stitutes the principal methodological novelty of the framework. By 
focusing on the overall crack outline, which exhibits significantly lower 
error than pixel intensities, the approach mitigates the effects of image 
inconsistencies in previous experiments and enables application to both 
recent and historical experiments involving low-resolution images. This 
capability is further supported by a sensitivity study examining the ef­
fect of segmenting crack markings rather than the actual crack paths in 
low-resolution historical images. For the selected specimen in the 
sensitivity study, the use of crack markings and the outline produced 
negligible differences in the extracted crack characteristics, demon­
strating the robustness of the proposed approach for analysing archival 
experimental images. Details of the sensitivity study are provided in the 
Supplementary Materials.

In the validation results, the normalised mean absolute errors 
(NMAEs) for the crack spacing and width measurements are 0.11 and 
0.23, respectively. In comparison, existing image-based studies exhibit 
higher normalised errors in estimating shear crack widths on stand­
ardised images, ranging from 0.23 to 0.30 (Avenda˜no et al., 2024; Y. 
Yang et al., 2018). Additionally, the framework extracts detailed spatial 
and statistical distributions of crack characteristics, typically making 
over 7000 observations per specimen in the validation set. This offers a 
significant advantage over conventional measurement techniques, 
which often reduce these parameters to averages and rely on a limited 
number of local observations that are insufficient to capture the full 
variability and complexity of crack statistics. This is evident in Fig. 8, 
where multiple panels from different tests all reported similar average 
crack spacing and width. By extracting local kinematics prior to aggre­
gation, the proposed approach exhibits greater sensitivity and resolution 
than manual techniques.

5.2. Limitations

Embedding kinematic compatibility within the present framework 
broadens its applicability to low-resolution images used in historical 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 8. Validation results against average crack spacing (a) and average crack 
width (b) measurements reported in the original experimental studies.

studies; however, it also introduces limitations associated with the strain 
field, damage state, and cracking stage in reinforced concrete. While 
crack inclination and spacing can be reliably extracted from images 
alone using the proposed methodology, accurate estimation of crack 
displacement requires a representative strain value for each analysed 
load stage. Continuous displacement tracking across successive images 
is not required, as each image may be analysed independently when the 
corresponding strain state is known. A limited number of load-stage 
images therefore primarily affects the temporal resolution of crack 
development and the statistical resolution of local variations in crack 
width and slip.

Additional limitations arise when the strain field is highly non- 
uniform. In the presence of strain localisation and complex strain 
fields, such as those observed in flexural elements, distributed strain 
measurements may be required to obtain reliable estimates of crack 
displacement. Similarly, local strain measurements may be needed at 
advanced load stages involving reinforcement yielding or crack local­
isation near the strength limit state. These limitations were not critical 

Fig. 9. Validation results against maximum crack width measurements re­
ported in the original experimental studies.

for the datasets considered herein, as the uniform-shear experiments 
included sufficient load stages within the serviceability range to capture 
crack development for validation and for the subsequent serviceability 
studies presented in Sections 5.3 and 5.4.

Further, the crack compatibility equations used in the method herein 
are derived for the stabilised cracking stage, which is often the basis of 
crack prediction frameworks. The serviceability limit state, however, 
may occur earlier at the crack-formation stage or, more likely, during 
the transition to a stabilised pattern (Tan et al., 2019). At these inter­
mediate stages, the measured physical spacing between cracks may 
exceed the effective transfer length surrounding each crack. Conse­
quently, directly applying the physical spacing measurement in Eq. 1 
may lead to conservative estimates of crack widths. While this effect was 
negligible for diagonal cracks in the shear panels reviewed in this study, 
the framework can be adapted accordingly when crack kinematics prior 
to the stabilised stage are of interest. In such cases, recognising that 
widths are governed by the incompatibility between steel and concrete 
strains only within the transfer length, the bond law can be employed to 
establish an appropriate upper bound on spacing measurements using a 
selected transfer length formulation (e.g., the Tension Chord Model 
presented in Eq. 4).

Despite the framework’s robustness to variations in image resolu­
tion, the primary source of error in the present framework remains the 
segmentation process, which is sensitive to input image quality. 
Accordingly, a universal minimum image resolution cannot be pre­
scribed, as segmentation quality also depends on factors such as 
contrast, lighting, and background texture. As a practical guideline, the 
smallest crack spacing of interest (e.g., the aggregate size) should be 
represented by at least five pixels in the image to ensure reliable 
performance.

While morphological operations reduce segmentation noise, some 
degree of manual preprocessing may still be necessary to ensure the 
crack outline is accurately represented in the input matrix. This chal­
lenge may be further exacerbated when the input image shows only 
markings in place of actual crack lines, as is often the case with archival 
photographs. In such instances, important geometric features, such as 
crack roughness, are lost largely due to time constraints during testing, 
introducing coarseness in inclination measurements and uncertainty in 
percentile-based crack width estimates. Further, the framework is 
limited to detecting surface cracks that are either visible or marked in 
photographic records. As a result, embedded cracks at the reinforcement 

10 
```

## PDF Page 011

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

level cannot be captured, and variations in the cracking profile through 
the depth of the concrete cover are not accounted for. Such variations 
may be influenced by the concrete cover and reinforcement arrange­
ment (Beeby & Scott, 2004; Gribniak et al., 2017), details of which are 
provided in Appendix A for all specimens considered in this study. This 
remains an inherent limitation shared by most crack characteristic 
measurement techniques reported in the literature (Mohan & Poobal, 
2018; Yao et al., 2014) and is consistent with limitations of existing 
serviceability formulations that focus only on surface crack widths 
(Beeby & Scott, 2004).

Despite these limitations, a key strength of the proposed framework 
is its ability to extract spatially dense local crack measurements (e.g., 
crack widths and spacing) from images of past experiments. This capa­
bility is particularly valuable for probabilistic serviceability studies that 
require extensive empirical data to characterise concrete cracking 
behaviour or to evaluate existing formulations. These applications are 
explored in the ensuing discussion for shear cracks using historical panel 
tests.

5.3. Characteristic-to-average crack-width ratio (β)

The ratio of characteristic-to-average width (S0.95/Savg), denoted as β 
in Eq. 2, is commonly determined for tensile and flexural cracks in RC 
elements by deriving it from observed spacing data, assuming that crack 
spacings and widths follow a similar statistical distribution. This 
approach is well-established in probabilistic studies of tensile and flex­
ural cracks, as it reduces uncertainties associated with direct width 
measurements and mitigates the influence of crack localisation in the 
resultant distribution (Bal´azs et al., 2013; Borosny´oi & Bal´azs, 2005; BS 
EN 1992-1-1, 2023; CEB-FIP, 1993; Murray et al., 2018; Sturm et al., 
2022). Unlike tensile cracking, probabilistic investigations of diagonal 
shear cracks remain scarce, largely due to the lack of detailed crack 
measurements in pre-DIC shear experiments. To address this challenge, 
the algorithm developed in this paper is used to extract density functions 
of shear crack characteristics from panel experiments, which are 
fundamental to the development of existing shear frameworks. Consis­
tent with modelling efforts for tensile and flexural cracking, this study 
emphasises the use of spacing distribution to represent cracking 
behaviour.

A database comprising 30 RC panel specimens across 154 load stages 
is compiled from the literature and processed according to the meth­
odology described herein (Andr´e, 1987; Luo & Vecchio, 2016; 
Meyboom, 1987; Proestos et al., 2016; Susetyo et al., 2013; Vecchio & 
Collins, 1986; Xie et al., 2011). Only specimens with reinforcement in 
both directions are retained for analysis. In addition, load stages asso­
ciated with early crack formation or panel edge failures are excluded to 
ensure that the extracted distributions are representative of crack-width 
profiles at the serviceability limit state, which may include both 
later-stage crack formation and stabilised cracking (Tan et al., 2019). 
Stage-specific evaluation of the characteristic-to-average cracking rela­
tionship is left for future work. Following the extraction of crack char­
acteristics, crack spacings smaller than the theoretical minimum 
governed by the bond length in Eq. 4 are removed. This filtering step 
prevents branching in complex diagonal crack patterns from distorting 
the spacing distribution that reflects the underlying crack-formation 
mechanism.

The resultant spacing distribution is then analysed to obtain proba­
bilities of exceedance at various percentiles. These percentiles are nor­
malised by the corresponding mean, yielding a homogeneous and scale- 
independent probability density for diagonal crack spacing. Fig. 10
presents the probability density function (PDF) of the aggregated data­
set, comprising all diagonal crack spacing observations in this study, 
together with the cumulative distribution functions (CDFs) for individ­
ual panel images used in the statistical characterisation. Analysis of this 
aggregated data indicates that the best-fitting distribution is the Inverse 
Gaussian, S/Savg ~ IG(1,12). For practical applications, this probability 

function can be approximated by a normal distribution centred on the 
mean crack spacing with a CoV of 0.28. On this basis, the normalised 
crack spacing distribution for diagonal cracking in RC panels may be 
represented as S/Savg ~ N(1,0.282), which closely aligns with the dis­
tributions reported for tensile and flexural cracks in earlier studies 
(Murray et al., 2018; Sturm et al., 2022).

The characteristic-to-average ratio, β, corresponding to the 95th 
percentile, is 1.50, averaged across the reviewed panels, with a CoV of 
0.09. For other percentile-based metrics, the normalised ratios at the 
99th, 90th, and 75th percentiles are 1.71, 1.38, and 1.17, respectively, 
with decreasing coefficients of variation of 0.13, 0.07, and 0.04, 
respectively. In contrast to existing probabilistic studies, these scalar 
ratios are assessed exclusively for diagonal shear cracks in RC panels. 
The characteristic ratio (β) derived for shear cracking is consistent with 
values previously reported for tensile and flexural cracks (Murray et al., 
2018; Sturm et al., 2022), and the relatively small variance supports the 
assertion that β is independent of material strength or reinforcement 
ratio, to an extent (Beeby, 1979; Borosny´oi & Bal´azs, 2005), as reflected 
in existing formulations. A detailed list of the specimens used in this 
study, along with their geometric properties and reinforcement layout, 
is provided in Appendix A.

Further, the maximum spacing derived in this study (defined at the 
99th percentile) closely matches the widely adopted empirical factor of 
1.7 used in current design codes (AS 3600, 2021; BS EN 1992-1-1, 2023; 
fib, 2024; CSA A23.3, 2024). This agreement may suggest that, prior to 
the probabilistic crack characterisation techniques discussed here, 
experimental investigations based on manual measurements may have 
reported the maximum observed crack spacing rather than the 95th 
percentile estimate. The impact of this conservative measure on the 
performance of existing crack-width prediction models is examined in 
the following section.

5.4. Evaluation of existing crack-width prediction models

Manual measurements of crack widths can be biased toward larger 
cracks and often lack the statistical information required to determine 
characteristic widths. As noted earlier, this limitation can affect both the 
evaluation and calibration of existing shear crack-width models. In 
contrast, the refined distribution of measurements obtained through the 
proposed framework enables a more rigorous assessment of existing 
prediction models, specifically targeting the probability of exceedance 
prescribed in current design standards.

Accordingly, four representative models are selected for evaluation 
in this study, as outlined in Table 1. These include two shear frame­
works, the MCFT and the CMM, featuring semi-analytical crack-width 
formulations (Collins & Mitchell, 1997; Kaufmann & Marti, 1998). In 
addition, two models from design standards are considered: the Euro­
code formulation and an extended version of the Australian Standard’s 
flexural crack width model, adapted here for estimating shear crack 
widths (AS 3600, 2021; BS EN 1992-1-1, 2023). It is acknowledged, 
however, that the mechanisms and governing parameters influencing 
shear and flexural cracks can differ significantly.

In these formulations, k1 and kb represent bond quality and are set to 
0.4 in the MCFT, 0.9 in Eurocode, and 0.8 in AS 3600. The parameters kfl 
and k2 account for strain distribution and are set to 1.0 for pure tension 
when diagonal shear-crack directional spacing parameters are consid­
ered. Longitudinal and transverse spacing parameters are then com­
bined trigonometrically using Eq. 5 to obtain the diagonal crack spacing, 
which is subsequently used to estimate crack widths according to Eq. 1. 
Among the reviewed models, the CMM and AS 3600 formulations pro­
vide characteristic crack widths directly. In contrast, the MCFT and 
Eurocode models yield average crack widths, which are then converted 
to characteristic values using Eq. 2, with β set to 1.7.

To evaluate these models, a dataset consisting of 115 load stages 
pertinent to serviceability conditions from 28 shear panel specimens 
reported in the literature is considered (Andr´e, 1987; Luo & Vecchio, 

11 
```

## PDF Page 012

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 10. Probability density function (a) and cumulative distribution function 
(b) of crack spacings from diagonal shear cracks of historical panel experiments.

2016; Meyboom, 1987; Proestos et al., 2016; Susetyo et al., 2013; 
Vecchio & Collins, 1986; Xie et al., 2011). As in the previous section, the 
analysis is limited to bidirectionally reinforced specimens at load stages 
prior to local reinforcement yielding, to ensure consistency with 
serviceability limit state assumptions. The methodology outlined in 
Section 3 is used to obtain a spatial crack-width map of each specimen 
and load stage. All valid local crack-width measurements along the 
identified crack paths are then extracted from each map and compiled 
into a measurement dataset. The characteristic crack-width, corre­
sponding to the 95th percentile of this distribution, is then obtained. In 
lieu of a standard ratio, the regression (best-fit) slope is used as a sta­
tistical measure to quantify any over- or underestimation by existing 
models, ensuring that the evaluation remains robust to the relatively 
small magnitudes of measured widths. Fig. 11 illustrates the perfor­
mance of selected models in estimating characteristic diagonal crack 
widths.

Overall, existing design standard models tend to overestimate char­
acteristic diagonal crack widths, with AS 3600 exhibiting a bias of up to 
56%. While this overestimation may be considered conservative, it can 
influence design outcomes and lead to heavier sections to meet 
serviceability requirements.

Among the analytical models in the literature, the MCFT exhibits a 
comparable but more pronounced bias, whereas the CMM performs 
well, showing nearly no bias across the full database. However, within 
the range of crack widths observed in practice, this model can yield 
unconservative estimates. Across all four formulations, the coefficient of 
variation remains relatively high, indicating a notable dispersion and 
uncertainty in predicting characteristic crack widths at service. This 
scatter is an intrinsic feature of the cracking process, arising from its 
stochastic nature and the inherent variability between nominally iden­
tical specimens.

The observed performance of existing models in predicting shear 
crack widths is likely attributable to two primary factors. First, average- 
width models such as the MCFT and Eurocode adopt a characteristic-to- 
average factor of 1.7, which is slightly greater than the 1.50 obtained in 
Section 5.3 and may partially account for the inherent overestimation. 
Second, spacing estimates in both average and characteristic diagonal 
crack models are predominantly calibrated using flexural and tensile 
cracks rather than shear cracks, for which key crack characteristics are 
often unavailable or lack sufficient resolution. Similar behaviour has 
been reported when these models are applied to shear cracks in beam 
elements (Foster et al., 2023). By providing high-resolution measure­
ments of crack characteristics, the framework developed in this study 
directly addresses these limitations and establishes a basis for improved 
prediction models for diagonal crack widths in future research.

6. Conclusions

This study proposes a hybrid, compatibility-enabled image-based 
framework for extracting spatially dense measurements of crack 
spacing, inclination, and crack opening from photographic records of 
reinforced-concrete tests, including historical experiments for which 
detailed crack measurements are unavailable or insufficiently robust for 
probability-based serviceability analyses.

The performance of the developed framework is evaluated against 
manual crack measurements from historical shear panel tests. The re­
sults show good agreement with reported measurements, achieving 
coefficients of determination (R2) of 0.91 and 0.96 in estimating average 
crack widths and spacings, respectively, with corresponding coefficients 
of variation of 0.20 and 0.16. The comparatively stronger performance 
on low-resolution media, such as historical photographic records, is 
attributed to the built-in local crack compatibility equations. While 
these equations limit the applicability of certain components of the 
framework to load stages prior to reinforcement yielding and crack 
localisation, this restriction does not affect serviceability assessments. 
The present validation was limited to the maximum or average crack 
measurements reported in the original experimental studies. Future 
work should therefore include controlled tests with spatially continuous 
measurements obtained using DIC or other distributed measurement 
techniques to provide a more comprehensive validation of the frame­
work’s capabilities.

Overall, the proposed framework demonstrates that it is a viable 
method for extracting detailed crack data from RC specimens. It retains 
the accessibility of conventional manual methods while enabling 

Table 1 
Diagonal spacing formulations in existing crack-width prediction models.

Model Name
Directional Spacing Formulation

(

c + s

)

db
ρs,eff

Collins and Mitchell (1997) / MCFT
sx,y avg = 2

+ 0.25 k1

10

BS EN 1992-1-1 (2023)
sx,y avg = 1.5 c + kfl kb

7.2
db
ρs,eff

(

1 −ρs,eff
)

Kaufmann and Marti (1998) / CMM
sx,y max = 1

4
db

ρs,eff

db
ρs,eff

Adapted AS 3600 model
sx,y max = 3.4 c + 0.3 k1k2

12 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Model Name | Directional Spacing Formulation |  |  |
| --- | --- | --- | --- |
| Collins and Mitchell (1997) / MCFT | sx,y avg = | ( s)<br>2 c + + 0.25 k1<br>10 | db<br>ρ<br>s,eff |
| BS EN 1992-1-1 (2023) | sx,y avg = | kfl kb db<br>1.5 c +<br>7.2 ρ<br>s,eff |  |
| Kaufmann and Marti (1998) / CMM<br>Adapted AS 3600 model | sx,y max =<br>sx,y max = | ( )<br>1db 1 − ρ<br>s,eff<br>4 ρ<br>s,eff<br>k1k2ρdb<br>3.4 c + 0.3<br>s,eff |  |

## PDF Page 013

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Fig. 11. Performance of existing models in predicting SLS diagonal crack widths of RC panels.

spatially dense crack measurements from historical experiments, 
thereby supporting probabilistic serviceability studies across a broader 
range of RC tests. An example presented herein is the determination of 
the characteristic-to-average ratio for diagonal cracks based on histori­
cal shear panel tests that underpin widely adopted shear frameworks 
such as the MCFT. Conforming to relationships established for tensile 
and flexural cracking, this characteristic-to-average ratio is approxi­
mately 1.50, with a coefficient of variation of 0.09. Further, the avail­
ability of the full crack-width distribution enables a more 
comprehensive evaluation of existing crack-width prediction models, 
revealing notable uncertainty and over-conservatism. In future studies, 
the standardised framework for measuring crack kinematics can serve as 
a basis for refining existing crack-width prediction models, particularly 
in shear, by leveraging the extensive body of experimental data from 
both historical and recent studies.

CRediT authorship contribution statement

Morteza M. Hagh: Writing – review & editing, Writing – original 
draft, Visualization, Validation, Software, Methodology, Investigation, 
Formal analysis, Data curation, Conceptualization. Stephen J. Foster: 

Writing – review & editing, Supervision, Formal analysis, Project 
administration, Funding acquisition, Conceptualization. Hamid Vali­
pour: Writing – review & editing, Supervision, Funding acquisition. 
Evan Bentz: Writing – review & editing, Resources, Data curation.

Declaration of competing interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

Acknowledgements

This research was supported by the Australian Research Council 
through Linkage Grant LP240201026, in partnership with InfraBuild, 
Australia. The first author was supported by a UNSW International 
Postgraduate Award and an American Australian Association Graduate 
Education Scholarship. The authors gratefully acknowledge the support 
of the Australian Research Council, InfraBuild, UNSW, and the American 
Australian Association.

13 
```

## PDF Page 014

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Supplementary Materials

Supplementary materials associated with this article can be found, in the online version, at doi:10.1016/j.cacaie.2026.100184.

Appendix A. Experimental dataset for validation and application

The following summarises the experimental datasets considered for the validation and application of the proposed crack-characteristic extraction 
framework. Table A1 outlines the purpose, specimen type, and selection criteria used in each stage of the present study. A detailed list of the spec­
imens, along with their geometric properties and reinforcement layout, is provided in the supplementary materials.

Table A1 
Experimental datasets and selection criteria used for validation and application of the proposed crack-characteristic extraction framework.

Section
Purpose
Type of Specimen
Selection Criteria
Final 
Specimens

Section 4.1 – 

Validation: 
Crack spacing

Normal or fibre-reinforced RC 
shear panels or shell elements

Fig. 8a

Section 4.1 – 

Validation: 
Average crack width

Normal RC shear panels or shell 
elements

Fig. 8b

Section 4.1 – 

Validation: 
Max. crack width

Normal RC shear panels or shell 
elements

Fig. 9

Section 5.3
Application: Characteristic-to- 
average ratio (β)

Normal RC shear panels or shell 
elements

Section 5.4
Application: Evaluation of existing 
crack-width prediction models

Normal RC shear panels or shell 
elements

Data availability

Data will be made available on request.

References

Abdel-Qader, I., Abudayyeh, O., & Kelly, M. E. (2003). Analysis of edge-detection 

techniques for crack identification in bridges. Journal of Computing in Civil 
Engineering, 17, 255–263. https://doi.org/10.1061/(ASCE)0887-3801(2003)17:4 
(255)
Adebar, P., & van Leeuwen, J. (1999). Side-face reinforcement for flexural and diagonal 

cracking in large concrete beams. ACI Structural Journal, 96, 693–705. https://doi. 
org/10.14359/722.
Adhikari, R. S., Moselhi, O., & Bagchi, A. (2014). Image-based retrieval of concrete crack 

properties for bridge inspection. Automation in Construction, 39, 180–194. https:// 
doi.org/10.1016/j.autcon.2013.06.011
Andr´e, H. M. O. (1987). Toronto/Kajima study on scale effects in reinforced concrete 

elements. University of Toronto. 
Arya, C., & Ofori-Darko, F. K. (1996). Influence of crack frequency on reinforcement 

corrosion in concrete. Cement and Concrete Research, 26, 345–353.
AS 3600. (2021). Concrete structures. Sydney, Australia: Standards Australia. 
Avenda˜no, J. C., Leander, J., & Karoumi, R. (2024). Image-based concrete crack 

detection method using the median absolute deviation. Sensors, 24, 2736. https:// 
doi.org/10.3390/s24092736
Bal´azs, G. L., Bisch, P., Borosny´oi, A., Burdet, O., Burns, C., Ceroni, F., Cervenka, V., 

Chiorino, M. A., Debernardi, P., Eckfeldt, L., El-Badry, M., Fehling, E., Foster, S. J., 
Ghali, A., Gribniak, V., Guiglia, M., Kaklauskas, G., Lark, R. J., Lenkei, P., 
Lorrain, M., Marí, A., Ozbolt, J., Pecce, M., P´erez Caldentey, A., Taliano, M., 
Tkalcic, D., Torrenti, J. M., Torres, L., Toutlemonde, F., Ueda, T., Vitek, J. L., & 
Vr´ablík, L. (2013). Design for SLS according to fib Model Code 2010. Structural 
Concrete, 14, 99–123. https://doi.org/10.1002/suco.201200060
Basteskår, M., Engen, M., Kanstad, T., & Fosså, K. T. (2019). A review of literature and 

code requirements for the crack width limitations for design of concrete structures in 
serviceability limit states. Structural Concrete, 20, 678–688. https://doi.org/ 
10.1002/suco.201800183
Bay, H., Tuytelaars, T., & Van Gool, L. (2006). SURF: Speeded Up Robust Features, (Vol. 

3951, pp. 404-417). Springer Berlin Heidelberg. https://doi.org/10.1007/11 
744023_32.
Beeby, A. W., & Scott, R. H. (2004). Insights into the cracking and tension stiffening 

behaviour of reinforced concrete tension members revealed by computer modelling. 
Magazine of Concrete Research, 56, 179–190. https://doi.org/10.1680/ 
macr.2004.56.3.179
Beeby, A. W. (1978). Cracking: What are crack width limits for? Concrete, 12(7). https://t 

rid.trb.org/View/80460.
Beeby, A.W. (1979). The prediction of crack widths in hardened concrete. The Structural 

Engineer, 57A, 9–17.

Final No. of Load 
Stages/Images

Reported crack spacing available for 
comparison.

39
179

Reported principal tensile strains and average 
crack width for comparison.

16
51

Reported principal tensile strains and max. crack 
widths for comparison.

20
47

Bi-directional reinforcement and at least three 
visible cracks.

30
154

Reported principal tensile strains, bi-directional 
reinforcement, and at least three visible cracks.

28
115

Bentz, E. C. (2000). Sectional analysis of reinforced concrete members. Toronto, ON, 

Canada: University of Toronto. 
Borosny´oi, A., & Bal´azs, G. L. (2005). Models for flexural cracking in concrete: The state 

of the art. Structural Concrete, 6, 53–62. https://doi.org/10.1680/stco.2005.6.2.53
Broms, B. B. (1965). Crack width and crack spacing in reinforced concrete members. 

Journal Proceedings, 62(10), 1237–1256.
BS EN 1992-1-1. (2023). Eurocode 2 – Design of concrete structures – Part 1-1: General 

rules and rules for buildings, bridges and civil engineering structures.
Campana, S., Fern´andez Ruiz, M., Anastasi, A., & Muttoni, A. (2013). Analysis of shear- 

transfer actions on one-way RC members based on measured cracking pattern and 
failure kinematics. Magazine of Concrete Research, 65, 386–404. https://doi.org/ 
10.1680/macr.12.00142
Carnovale, D., & Vecchio, F. J. (2014). Effect of fiber material and loading history on 

shear behavior of fiber-reinforced concrete. ACI Structural Journal, 111, 1235–1244. 
https://doi.org/10.14359/51687030
CEB-FIP. (1978). CEB-FIP Model Code 1978: Design Code. London, UK: Thomas Telford. 
CEB-FIP. (1993). CEB-FIP Model Code 1990: Design Code. London, UK: Thomas Telford. 
Cho, H., Yoon, H.-J., & Jung, J.-Y. (2018). Image-based crack detection using crack width 

transform (CWT) algorithm. IEEE Access, 6, 60100–60114. https://doi.org/10.1109/ 
ACCESS.2018.2875889
Collins, M. P., & Mitchell, D. (1997). Prestressed concrete structures. Response 

Publications. 
CSA A23.3. (2024). Design of concrete structures. Toronto, ON, Canada: CSA Group. 
Dabbagh, H., & Foster, S. J. (2006). A smeared-fixed crack model for FE analysis of RC 

membranes incorporating aggregate interlock. Advances in Structural Engineering, 9, 
91–102. https://doi.org/10.1260/136943306776232927
Davoudi, R., Miller, G. R., Calvi, P., & Kutz, J. N. (2020). Computer vision–based damage 

and stress state estimation for reinforced concrete and steel fiber–reinforced concrete 
panels. Structural Health Monitoring, 19, 1645–1665.
Deluce, J. R., Lee, S.-C., & Vecchio, F. J. (2014). Crack model for steel fiber-reinforced 

concrete members containing conventional reinforcement. ACI Structural Journal, 
111, 93–102. https://doi.org/10.14359/51686433
fib. (2013). Model Code for Concrete Structures 2010. Berlin, Germany: Ernst & Sohn. 
fib. (2024). Model Code for Concrete Structures (2020), v1.2. Lausanne, Switzerland.
Foster, S., Parvez, A., Bentz, E., Ng, A., & McGregor, G. (2023). A model for the 

calculation of shear crack widths for beams constructed using high strength steel 
stirrups. Concrete 2023: Proceedings of the 31st Biennial National Conference of the 
Concrete Institute of Australia. Perth, Australia: Concrete Institute of Australia.
Gaston, J. P. B. (2023). Shear behavior of macro-synthetic fiber-reinforced concrete panels. 

University of Washington. 
Gehri, N., Mata-Falc´on, J., & Kaufmann, W. (2020). Automated crack detection and 

measurement based on digital image correlation. Construction and Building Materials, 
256, Article 119383.
Gehri, N., Mata-Falc´on, J., & Kaufmann, W. (2023). Experimental investigation of the 

shear response of large-scale fibre-reinforced concrete panels. Engineering Structures, 
295, Article 116598.
Gribniak, V., Rimkus, A., Torres, L., & Jakstaite, R. (2017). Deformation analysis of 

reinforced concrete ties: Representative geometry. Structural Concrete, 18, 634–647. 
https://doi.org/10.1002/suco.201600105

14 
```

[EXTRACTION_LIMITATION: physical PDF page 014: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table A1

| Section | Purpose | Type of Specimen | Selection Criteria | Final | Final No. of Load |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  | Specimens | Stages/Images |
| Section 4.1 – | Validation: | Normal or fibre-reinforced RC | Reported crack spacing available for | 39 | 179 |
| Fig. 8a | Crack spacing | shear panels or shell elements | comparison. |  |  |
| Section 4.1 – | Validation: | Normal RC shear panels or shell | Reported principal tensile strains and average | 16 | 51 |
| Fig. 8b | Average crack width | elements | crack width for comparison. |  |  |
| Section 4.1 – | Validation: | Normal RC shear panels or shell | Reported principal tensile strains and max. crack | 20 | 47 |
| Fig. 9 | Max. crack width | elements | widths for comparison. |  |  |
| Section 5.3 | Application: Characteristic-to- | Normal RC shear panels or shell | Bi-directional reinforcement and at least three | 30 | 154 |
|  | average ratio (β) | elements | visible cracks. |  |  |
| Section 5.4 | Application: Evaluation of existing | Normal RC shear panels or shell | Reported principal tensile strains, bi-directional | 28 | 115 |
|  | crack-width prediction models | elements | reinforcement, and at least three visible cracks. |  |  |

## PDF Page 015

```text
M.M. Hagh et al.                                                                                                                                                                                                                                
Computer-Aided Civil and Infrastructure Engineering 50 (2026) 100184 

Hutchinson, T. C., & Chen, Z. (2006). Improved image analysis for evaluating concrete 

damage. Journal of Computing in Civil Engineering, 20, 210–216. https://doi.org/ 
10.1061/(ASCE)0887-3801(2006)20:3(210)
Kaufmann, W., & Marti, P. (1998). Structural concrete: Cracked membrane model. 

Journal of Structural Engineering, 124, 1467–1475. https://doi.org/10.1061/(ASCE) 
0733-9445(1998)124:12(1467)
Kaufmann, W., & Mata-Falc´on, J. (2017). Crack widths in structural concrete subjected to 

in-plane loading. Proc., Crack Width Calculation Methods for Large Concrete Structures, 
21–25.
Luo, J. W., & Vecchio, F. J. (2016). Behavior of steel fiber-reinforced concrete under 

reversed cyclic shear. ACI Structural Journal, 113, 75–83. https://doi.org/10.14359/ 
51687940
Maekawa, K., Okamura, H., & Pimanmas, A. (2003). Non-linear mechanics of reinforced 

concrete. CRC Press. 
Marti, P., Alvarez, M., Kaufmann, W., & Sigrist, V. (1998). Tension chord model for 

structural concrete. Structural Engineering International, 8, 287–298. https://doi.org/ 
10.2749/101686698780488875
MathWorks. (2024). MATLAB Image Processing Toolbox.
Maurer, C. R., Qi, R., & Raghavan, V. (2003). A linear time algorithm for computing 

exact euclidean distance transforms of binary images in arbitrary dimensions. IEEE 
Transactions on Pattern Analysis and Machine Intelligence, 25, 265–270.
Meyboom, J. (1987). An experimental investigation of partially prestressed, orthogonally 

reinforced concrete elements subjected to membrane shear. University of Toronto. 
Meyer, F. (1994). Topographic distance and watershed lines. Signal Processing, 38, 

113–125.
Mohan, A., & Poobal, S. (2018). Crack detection using image processing: A critical review 

and analysis. Alexandria Engineering Journal, 57, 787–798. https://doi.org/10.1016/ 
j.aej.2017.01.020
Munawar, H. S., Hammad, A. W. A., Haddad, A., Soares, C. A. P., & Waller, S. T. (2021). 

Image-based crack detection methods: A review. Infrastructures, 6, 115. https://doi. 
org/10.3390/infrastructures6080115
Murray, A., Gilbert, R. I., & Castel, A. (2018). Spacing of cracks in reinforced concrete 

based on a variable transfer length model. Journal of Structural Engineering, 144, 
Article 04018090. https://doi.org/10.1061/(ASCE)ST.1943-541X.0002095
Otieno, M. B., Alexander, M. G., & Beushausen, H. D. (2010). Corrosion in cracked and 

uncracked concrete – influence of crack width, concrete quality and crack reopening. 
Magazine of Concrete Research, 62, 393–404. https://doi.org/10.1680/ 
macr.2010.62.6.393
Otieno, M. B., Beushausen, H. D., & Alexander, M. G. (2012). Towards incorporating the 

influence of cover cracking on steel corrosion in RC design codes: The concept of 
performance-based crack width limits. Materials and Structures, 45, 1805–1816.
Ou, Y.-C., & Bui, C.-T. (2024). Shear strength and crack width control of concrete beams 

with high-strength shear reinforcement. Journal of Structural Engineering, 150(3), 
Article 04024013. https://doi.org/10.1061/JSENDH.STENG-12397
Pantoja-Rosero, B. G., dos Santos, K. R. M., Achanta, R., Rezaie, A., & Beyer, K. (2022). 

Determining crack kinematics from imaged crack patterns. Construction and Building 
Materials, 343, Article 128054. https://doi.org/10.1016/j. 
conbuildmat.2022.128054
Proestos, G. T., Bae, G.-M., Cho, J.-Y., Bentz, E. C., & Collins, M. P. (2016). Influence of 

high-strength bars on shear response of containment walls. ACI Structural Journal, 
113, 917–928.
Rezaie, A., Achanta, R., Godio, M., & Beyer, K. (2020). Comparison of crack 

segmentation using digital image correlation measurements and deep learning. 
Construction and Building Materials, 261, Article 120474. https://doi.org/10.1016/j. 
conbuildmat.2020.120474

Ruggiero, D. M. V. (2015). The behaviour of reinforced concrete subjected to reversed cyclic 

shear. University of Toronto (Canada). 
Ruocci, G., Rospars, C., Moreau, G., Bisch, P., Erlicher, S., Delaplace, A., & Henault, J.-M. 

(2016). Digital image correlation and noise-filtering approach for the cracking 
assessment of massive reinforced concrete structures. Strain, 52, 503–521. https:// 
doi.org/10.1111/str.12192
Shan, B., Zheng, S., & Ou, J. (2016). A stereovision-based crack width detection approach 

for concrete surface assessment. KSCE Journal of Civil Engineering, 20, 803–812. 
https://doi.org/10.1007/s12205-015-0461-6
Sturm, A. B., Visintin, P., & Bennett, B. (2022). A hybrid deterministic-probabilistic 

approach for the characteristic crack widths and crack spacings in reinforced 
concrete tension and flexural members. Engineering Structures, 256, Article 114071.
Susetyo, J., Gauvreau, P., & Vecchio, F. J. (2013). Steel fiber-reinforced concrete panels 

in shear: Analysis and modeling. ACI Structural Journal, 110, 285–296. https://doi. 
org/10.14359/51684408
Susetyo, J. (2009). Fibre reinforcement for shrinkage crack control in prestressed, precast 

segmental bridges (PhD thesis). University of Toronto. 
Szeliski, R. (2022). Computer vision: Algorithms and applications. Springer Nature. 
Tan, R., Hendriks, M. A., Geiker, M., & Kanstad, T. (2019). Modified cracked membrane 

model for consistent crack width predictions of reinforced concrete structures 
subjected to in-plane loading. Engineering Structures, 196, Article 109362.
Vecchio, F. J., & Collins, M. P. (1986). The modified compression-field theory for 

reinforced concrete elements subjected to shear. ACI Structural Journal, 83, 219–231.
Vecchio, F. J. (2000). Disturbed stress field model for reinforced concrete: Formulation. 

Journal of Structural Engineering, 126, 1070–1077. https://doi.org/10.1061/(ASCE) 
0733-9445(2000)126:9(1070)
Vincens, B., Corres, E., & Muttoni, A. (2024). Image-based techniques for initial and long- 

term characterization of crack kinematics in reinforced concrete structures. 
Engineering Structures, 317, Article 118492.
Xie, L., Bentz, E. C., & Collins, M. P. (2011). Influence of axial stress on shear response of 

reinforced concrete elements. ACI Structural Journal, 108, 745–754. https://doi.org/ 
10.14359/51683373
Yamaguchi, T., & Hashimoto, S. (2009). Practical image measurement of crack width for 

real concrete structure. Electronics and Communications in Japan, 92, 1–12. https:// 
doi.org/10.1002/ecj.10151
Yang, X., Li, H., Yu, Y., Luo, X., Huang, T., & Yang, X. U. (2018a). Automatic pixel-level 

crack detection and measurement using fully convolutional network. Computer-Aided 
Civil and Infrastructure Engineering, 33, 1090–1109. https://doi.org/10.1111/ 
mice.12412
Yang, Y., Wu, C., Hsu, T. T. C., Yang, H.-C., Lu, H.-J., & Chang, C.-C. (2018b). Image 

analysis method for crack distribution and width estimation for reinforced concrete 
structures. Automation in Construction, 91, 120–132. https://doi.org/10.1016/j. 
autcon.2018.03.012
Yao, Y., Tung, S.-T. E., & Glisic, B. (2014). Crack detection and characterization 

techniques—An overview. Structural Control and Health Monitoring, 21, 1387–1413. 
https://doi.org/10.1002/stc.1655
Zakaria, M., Ueda, T., Wu, Z., & Meng, L. (2009). Experimental investigation on shear 

cracking behavior in reinforced concrete beams with shear reinforcement. Journal of 
Advanced Concrete Technology, 7, 79–96.
Zakaria, M., Ueda, T., & Wu, Z. (2011). Evaluating and proposing prediction models of 

shear crack width in concrete beams. Journal of Japan Society of Civil Engineers, Ser. 
E2 (Materials and Concrete Structures), 67, 245–263.
Zhang, C., Lei, M., Chen, Y., Kuang, B., Liu, S., Ding, Y., … Xie, H. (2024). Automatic 

crack tip localization in enormous DIC images to in-situ characterize high- 
temperature fatigue crack growth behavior. International Journal of Fatigue, 185, 
108364. https://doi.org/10.1016/j.ijfatigue.2024.108364

15 
```
