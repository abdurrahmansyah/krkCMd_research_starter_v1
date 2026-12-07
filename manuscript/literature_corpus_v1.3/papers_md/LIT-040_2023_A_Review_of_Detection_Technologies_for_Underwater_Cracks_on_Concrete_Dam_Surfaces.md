---
paper_id: "LIT-040"
original_filename: "2023 A Review of Detection Technologies for Underwater Cracks on Concrete Dam Surfaces.pdf"
original_relative_path: "papers/2023 A Review of Detection Technologies for Underwater Cracks on Concrete Dam Surfaces.pdf"
original_pdf_sha256: "af3c5a12eb883a601f4c00349c6149d1c7832fbc344b870c8504b37fea3aded4"
title: "A Review of Detection Technologies for Underwater Cracks on Concrete Dam Surfaces"
authors: "Chen, Dong and Huang, Ben and Kang, Fei"
year: 2023
journal_or_conference: "Applied Sciences"
doi: "10.3390/app13063564"
pdf_page_count: 17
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

Review
A Review of Detection Technologies for Underwater Cracks on

Concrete Dam Surfaces

Dong Chen †, Ben Huang † and Fei Kang *

School of Hydraulic Engineering, Faculty of Infrastructure Engineering, Dalian University of Technology,
Dalian 116024, China
* Correspondence: kangfei@dlut.edu.cn or kangfei2009@163.com
† These authors contributed equally to this work.

Abstract: Cracks seriously endanger the safe and stable operation of dams. It is important to
detect surface cracks in a timely and accurate manner to ensure the safety and serviceability of a
dam. The above-water crack detection technology of dams has been widely studied, but due to the
complex underwater environment, above-water crack detection technology on dam surfaces cannot
be directly applied to underwater crack detection. To adapt to the underwater detection environment
and improve the efﬁciency and accuracy of underwater crack detection, many methods have been
proposed for underwater crack detection, including sensor detection and image detection. This paper
presents a systematic overview of the development and application practices of existing underwater
crack detection technologies for concrete dams, focusing on methods that use underwater robots
as underwater mobile carriers to acquire images that are combined with digital image processing
algorithms to identify, locate, and quantify underwater cracks in dams. This method has been widely
used for underwater crack detection on dam surfaces with the advantages of being non-contact, non-
destructive, having high efﬁciency, and wide applicability. Finally, this paper looks further forward
to the development trends and research challenges of detection technologies for underwater cracks
on concrete dam surfaces, which will help researchers to complete further studies on underwater
crack detection.

Keywords: concrete dam cracks; underwater crack detection; underwater robot; underwater
image processing

Citation: Chen, D.; Huang, B.; Kang,

F. A Review of Detection

Technologies for Underwater Cracks

1. Introduction

on Concrete Dam Surfaces. Appl. Sci.

2023, 13, 3564. https://doi.org/

As one of the infrastructures of water conservancy and hydropower projects, dams
play a huge role in ﬂood control and disaster reduction, hydroelectric power generation,
the irrigation of agricultural land, and water resource allocation [1–3]. At present, most
dams are aging over a long period of use, increasing the risk of failure [3–5]. It is of great
signiﬁcance to carry out regular maintenance and inspection of dams to ensure their safe
operation and reduce the overall repair and maintenance costs of dams.

10.3390/app13063564

Academic Editor: Daniel Dias

Received: 20 February 2023

Revised: 7 March 2023

Accepted: 9 March 2023

During the long-term use of dams, there will be damages such as cracks, spalling,
erosion, voids, and wear [6]. These defects seriously affect the safe and stable operation
of the dam. Among these damages, cracks have attracted widespread attention because
of their susceptibility, hazards, and inducing effects on other disasters. Most of the cracks
originate on the surface of the structure, destroying the integrity of the structure and
reducing its capacity for bearing [7–10]. Therefore, timely and accurate detection of cracks
is an urgent problem to be solved in water conservancy and hydropower projects. At
present, most of the crack detection for dams mainly focuses on the above-water part, and
cracks are detected by technologies such as ultrasonic [11], electromagnetic wave [12], and
sensing equipment [13,14]. In recent years, unmanned aerial vehicles (UAVs) combined
with computer vision technology have been applied to dam damage detection. UAVs [15,16]

Published: 10 March 2023

Copyright:
© 2023 by the authors.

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

Appl. Sci. 2023, 13, 3564. https://doi.org/10.3390/app13063564
https://www.mdpi.com/journal/applsci
```

## PDF Page 002

```text
Appl. Sci. 2023, 13, 3564
2 of 17

are used to collect dam damage images, and computer vision methods [17,18] are used to
identify the dam’s damage through images.

Compared with the above-water concrete dam surface, the underwater concrete
dam surface is more prone to cracks due to long-term immersion in water and the long-
term coupling of temperature changes, water chemical corrosion, hydraulic fracturing,
and other factors [19–22]. The underwater cracks of concrete dams not only exists on
the surface, but also easily extend to the interior of the dam by the action of hydraulic
fracturing, thus destroying the overall stability of the dam and causing immeasurable
consequences. Therefore, it is necessary to regularly check the underwater cracks of
concrete dams to reduce the impact of underwater dam surface cracks. However, due to
the danger of underwater operation and the complexity of the underwater environment
around dams, the detection is more difﬁcult. When selecting the detection equipment, not
only the applicability of the equipment, but also the water resistance should be considered.
Existing detection methods mainly include sensor-based detection [23,24] and image-based
detection [25,26]. However, long-term underwater operation greatly limits the practical
application of embedded sensors. As an efﬁcient detection technology for concrete dam
surface cracks, the image detection method is widely used in crack detection of above-
water dams. However, biofouling, insufﬁcient light, etc., lead to complex underwater
environments; thus, it is difﬁcult for visual sensors to approach the underwater dam
surface, which increases the difﬁculty of obtaining underwater images. Therefore, this
method is also limited in use.

In recent years, some researchers have made review works of crack detection tech-
nologies and summarized the advanced technologies of crack detection. Hu et al. [27]
introduced the surface crack detection method of transportation infrastructure based on
machine vision. Yao et al. [28] summarized the crack detection technologies of civil in-
frastructures from the perspective of sensing approaches and data analysis approaches.
Zakeri et al. [29] presented crack detection, classiﬁcation, and quantiﬁcation in asphalt
pavement using image processing methods. Mohan et al. [30] reviewed concrete crack
detection technics based on image processing techniques. Hsieh and Tsai [31] organized
crack detection algorithms based on machine learning and compared the performance
of different models. The above researches systematically reviewed the crack detection
techniques for civil infrastructures. However, due to the complexity of the underwater
environment of dams, underwater crack detection technology is different from traditional
civil infrastructure crack detection methods. It is necessary to review the technologies for
underwater cracks on concrete dam surface. Therefore, this paper takes underwater dam
surface crack detection technology as the research object, summarizes various underwater
dam surface crack detection methods, and focuses on the image acquisition and image
processing of image-based underwater dam face crack detection methods. This paper is
organized as follows: Section 2 presents existing methods for underwater crack detection
on dam surfaces. Section 3 introduces the underwater crack detection of dam surfaces
using an underwater robot. Section 4 details the underwater image processing method.
Section 5 gives a summary and outlook.

2. Common Methods for Detecting Underwater Cracks in the Surface of Concrete Dams
2.1. Manual Visual Inspection

Manual visual inspection is the traditional method to detect cracks in dams. The cracks
in the underwater concrete structure of the dam were mainly observed by professional
technicians through visual inspection in the past [32]. The underwater cracks on the surface
of concrete dams were mainly detected by building a cofferdam or emptying the reservoir
water due to the backwardness of diving equipment in the early days [33–35]. However,
emptying the reservoir is a waste of water resources, and the sudden change of engineering
conditions easily causes engineering problems [36]. Additionally, most reservoir dams do
not have emptying conditions as the reservoir capacity increases. With the development
of diving technology, inspectors can use diving equipment to dive deep into the water
```

## PDF Page 003

```text
Appl. Sci. 2023, 13, 3564
3 of 17

and carry underwater detection equipment for artiﬁcial visual inspection of underwater
dam cracks. This method, which does not require too high technical requirements, only
inspects the underwater concrete by touch and observation. Therefore, it is widely used in
the early underwater crack detection of dams. However, special underwater conditions
(such as poor visibility, complex dam environment, strong current, and small operation
area) make this method inefﬁcient, time-consuming, and a serious threat to the safety of
divers [37,38]. In addition, the results of underwater crack detection heavily depend on the
subjective experience of the technician, and this method usually limits the operation of the
hydropower station and affects its normal production [32].

2.2. Intelligent Monitoring Techniques
2.2.1. Acoustic and Vibration Methods

It was found that the acoustic signal (energy attenuation, travel time of diffracted
wave, or the scattered wave ﬁeld, etc.) and vibration characteristics (frequency, mode shape,
modal damping, etc.) of the structure correspond to its mechanical properties [24,39–41], so
acoustic and vibration methods can be used to detect underwater dam cracks. The acoustic
and vibration methods mainly include ultrasonic detection, vibration-based technology,
and impact-based technology. Ultrasonic waves are applied to underwater concrete crack
detection because of their strong penetrating force, simple operation, and the absence of the
need to consider water resistance [42–44]. The cracking of a structure implies a change in
the mechanical properties of the structure, and the acoustic signal and vibration properties
are closely related to the mechanical properties of the structure. Therefore, it is feasible
to use impact-based and vibration-based techniques to detect underwater concrete cracks.
All the above methods belong to non-destructive methods, which can ensure the normal
operation of the structure while testing. However, the aforementioned methods are difﬁcult
to implement, the survey depth is shallow, and the localization error is large, which leads to
the low efﬁciency of such methods in practice. Moreover, these methods are not suitable for
large-scale control due to their high detection cost, low level of automation, susceptibility to
interference from various factors, and the need to predict crack locations in advance [45,46].

2.2.2. Electromagnetic Methods

Electromagnetic methods mainly distinguish cracks based on differences in the elec-
tromagnetic properties of the medium. At present, the commonly used electromagnetic
method for dam underwater crack detection is the ground penetrating radar test (GPR)
method [33]. GPR is a non-destructive detection technique that uses high-frequency elec-
tromagnetic waves to detect underground objects. This method detects cracks based on
the difference in dielectric constant and conductivity between the underwater crack of
the dam and the surrounding solid medium, resulting in a change in the waveform of
the electromagnetic wave as it crosses the crack. However, this method is usually used
to identify cracks in concrete structures above water due to the inﬂuence of the complex
underwater environment and the fact that the detection effect depends on parameters such
as the propagation medium, wave absorption, and reﬂection coefﬁcient. Among them,
Xu et al. [33] used GPR to detect the cracks on the auxiliary buildings of the dam in the
actual project. Besides GPR, electromagnetic methods include impedance tomography, the
high-density resistivity method, transient current method, etc. However, these methods
are rarely used for underwater dam concrete crack detection due to their high cost, limited
survey depth, and the limitations of their own use conditions.

2.2.3. Temperature Tracing Method

The temperature tracing method is based on the theory of heat conduction and identi-
ﬁes the crack according to the difference in the cooling rate of the heat source between the
crack and the surrounding medium. The schematic diagram of the temperature tracing
method is shown in Figure 1. Chen et al. [47] measured the underwater concrete cracks
according to the change of heat source cooling rate caused by the change of water content
```

## PDF Page 004

```text
Appl. Sci. 2023, 13, 3564
4 of 17

in the porous casing before and after the crack, but this method was less sensitive and could
not measure the crack width. Zhu et al. [48] proposed a temperature tracing method and
monitoring system for the detection of underwater concrete cracks in dams based on the
theory of heat conduction. Zhang et al. [49] ampliﬁed the difference in the cooling rate of
the heat source before and after crack emergence by using a hollow sleeve, and measured
the crack width using an improved monitoring system. However, these methods require a
large number of detection pipes to be pre-embedded in the underwater concrete structure,
which will have some impact on the performance of the dam during its normal use.

Figure 1. Change of medium around the measuring point before and after cracking: (a) before;
(b) after.

2.3. Digital Image Detection Method

As a low-cost and high-efﬁciency detection method, digital image crack detection is
widely used for underwater crack detection in concrete dams [25,50,51]. Digital image
detection methods can be divided into optical image detection methods and sonar image
detection methods based on different detection instruments and detection principles. Op-
tical images and sonar images are shown in Figure 2. Optical image detection methods
mainly use optical instruments such as cameras to obtain underwater images, and use
artiﬁcial or computer techniques to identify and measure cracks in the acquired images.
However, due to the presence of suspended particles in water, light is prone to refraction
and scattering underwater. Water also has certain absorption and attenuation properties of
light, and the quality of underwater image acquisition is often difﬁcult to guarantee. Sonar
image detection uses ultrasound to obtain high-resolution and wide-area images, which
can make up for the shortcomings of optical images in muddy water environments and
is an effective means to detect cracks in muddy water [52]. Digital image detection has
gradually become the dominant method for underwater crack detection due to its high
accuracy, low cost, wide applicability, and non-contact nature with the development of
computer technology [20].

Figure 2. Digital image: (a) sonar image [53] and (b) optical image.
```

## PDF Page 005

```text
Appl. Sci. 2023, 13, 3564
5 of 17

3. Dam Crack Detection Based on Underwater Robots
3.1. Underwater Robots

As the main tool for humans to explore the deep-sea environment, underwater robots
have always been valued by various countries. In recent years, they have played an impor-
tant role in the development of marine resources and deep-sea exploration [54]. At present,
according to the operating space, control mode, and power characteristics, underwater
robots can be divided into human-occupied vehicles (HOV) and unmanned underwater
vehicles (UUV). In recent years, HOVs and UUVs have played an increasingly important
role with the demands of deep and distant ocean surveys. Unmanned submersibles can be
further divided into cable remote-operated underwater vehicles (ROV) and autonomous
underwater vehicles (AUV) [35]. The classiﬁcation of underwater robots is shown in
Figure 3.

 

Figure 3. Classiﬁcation of underwater robots.

HOVs can carry researchers into the deep sea for direct observation, analysis, and
evaluation on the seabed, and can operate manipulators to carry out exploration tasks.
Since HOVs involve personal safety issues and require a complete and complex life support
system, HOVs have a large volume and weight and need to be equipped with complex
carrying, lowering, and rescue systems; they are currently mainly used for scientiﬁc research
and deep-sea investigations [55]. The symbol of the ROV is that it has an umbilical
cable, which is the link of the signal and data transmission. The power, video, data, and
control signals are connected to the control equipment through the umbilical cable, and
are remotely operated by the inspectors to complete speciﬁc underwater tasks. ROVs have
the characteristics of safety, economy, high efﬁciency, and large operating depth [56,57].
The AUVs do not need cables to control the underwater robot. The robot has a certain self-
judgment ability and carries its own power energy. Since the AUV gets rid of the umbilical
cable, the operation is more ﬂexible and the operating range is larger [35]. Underwater
robots are shown in Figure 4.

Figure 4. Underwater robot demonstration: (a) “Jiaolong” HOV [58]; (b) AUV; (c) ROV.

3.2. Application of Underwater Robots in Dam Crack Detection

In recent years, more and more underwater robots have been used in the underwater
detection of hydraulic engineering. A variety of advanced underwater detection robots
have been developed to provide economical, safe, and efﬁcient solutions for the underwater
inspection of large-scale hydraulic engineering facilities. Lan et al. [59] designed and
```

## PDF Page 006

```text
Appl. Sci. 2023, 13, 3564
6 of 17

built the “Yulong” dam maintenance submersible for underwater dam damage detection.
The submersible can carry technicians to the site to identify defects and detect surface
defects of the dam, grasp the underwater conditions of the dam in real time, and obtain
comprehensive information on the dam surface in a timely manner. Ridao et al. [60]
proposed an automated solution for the visual inspection of hydropower dams, which uses
AUV to detect dam walls automatically, shoot images and collect navigation information at
the same time, and generate high-quality geographic reference photos to realize systematic
inspection. Neto et al. [61] demonstrated an AUV system for a dam underwater inspection
task to detect and measure cracks in hydropower dams.

HOV and AUV have broad application prospects in underwater detection, but ROV
power is supplied by the umbilical cable, and the working time is not limited. The ROV
structure is mainly frame-based, and the portable equipment can be used in various
occasions. Therefore, ROV meets the needs of most water conservancy and hydropower
engineering inspections due to its advantages of good real-time performance, strong
stability, and long battery life. In practical applications, ROV is the main model for the
underwater detection of water conservancy and hydropower projects [32,57]. Venkatesh
et al. [44] used ROV to carry cameras, sonar, laser, and other sensors for the non-destructive
detection of underwater concrete structures, and veriﬁed the feasibility of non-destructive
detection of underwater structures through experiments. Cruz et al. [62] developed a
hybrid AUV/ROV called TriMARES for the inspection and regular monitoring of large
dam reservoirs in Brazil. Yang et al. [63] proposed Anchor Driver 5.2 for dam detection,
using an ROV with a camera for visual measurement of underwater concrete structures,
and conducted a ﬁeld experiment in the Amagase Dam of Japan. Shimono et al. [64]
developed an underwater detection system consisting of an unmanned surface vehicle
(USV) and an ROV suspended underwater to obtain the location of the measured point
without using any high-cost equipment. Yu et al. [65] applied ROV, sonar, and GPS to
track and detect the inclined dam wall with full coverage. Kohut et al. [66] designed an
underwater hybrid robot detection system composed of a crawler robot and an underwater
robot, which realized vision-based surface crack detection and the estimation of robot
position and attitude. Hirai et al. [67] developed an underwater detection robot for the
detection of underwater structures such as dams, which can perform video capturing,
indirect measurement using a laser, depth and heading keeping, and other functions; it has
been applied in actual dam detection, proving its effectiveness.

It is obvious that the development of underwater robots provides a safe, efﬁcient,
and economical platform for the detection of underwater structures such as dams. As an
underwater mobile carrier, the underwater robot can be equipped with cameras or sonar
to easily acquire a large number of underwater dam surface images and detect cracks on
the underwater images based on digital image processing methods. However, the current
research is still in the stage of data collection by various sensors installed on the underwater
robot and detection by the above-water inspectors; the detection is not systematic enough
and the degree of intelligence is not enough. In addition, the water environment near the
dam is complex, and the underwater steel bars, rocks, etc., threaten the safety of underwater
robots and increase the difﬁculty of underwater image acquisition. Therefore, it is necessary
to carry out targeted research of underwater robots in combination with the actual needs in
future work, and, at the same time, it is necessary to study more practical underwater robot
detection systems and develop intelligent real-time detection technology of dam surface
cracks with multivariate data, so as to improve the efﬁciency and accuracy of underwater
crack detection.

4. Application of Image Processing Techniques to Underwater Crack Detection in Dams

Underwater crack image processing refers to the full extraction of underwater crack
information through image preprocessing, image recognition, and image segmentation [30].
With the development of image processing technology, digital image detection has become
the dominant method for surface crack detection in underwater dams due to its efﬁciency,
```

## PDF Page 007

```text
Appl. Sci. 2023, 13, 3564
7 of 17

low cost, high spatial resolution, and non-contact nature. Currently, the rapid development
of underwater robotics has made underwater crack image acquisition more convenient,
which has driven the development of digital image detection. The underwater crack
detection method for a dam based on underwater robots combined with digital image
processing is illustrated in Figure 5. However, the amount of underwater detection image
data is huge, and identifying cracks by manual observation alone is time-consuming and
inaccurate. Therefore, it is necessary to develop a method suitable for the automatic
identiﬁcation and extraction of underwater crack images on dam surfaces.

 

Figure 5. Methods for underwater crack detection based on underwater robots and digital image
processing.

4.1. Problems in Underwater Image Processing

The complexity of the underwater environment and the speciﬁcity of the medium
lead to certain degradations of underwater images, such as image blur, low contrast,
color distortion, and other problems. Figure 6 is a comparison of crack images taken in
the atmosphere and in water. The two images are quite different due to the different
shooting scenarios. It can be seen that the recognition difﬁculty of underwater images is
greatly increased due to the blurred edges of the cracks and the low signal-to-noise ratio
by comparison. After years of development, signiﬁcant progress has been made in the
detection of cracks on the surface of concrete dams using image processing techniques,
mainly including traditional methods and deep learning-based methods. However, the
complex imaging environment of underwater images and the low quality of underwater
images make it difﬁcult for these methods to be directly applied to underwater crack
detection on dam surfaces.

Figure 6. Crack image: (a) crack image taken in the air; (b) crack image taken underwater.
```

## PDF Page 008

```text
Appl. Sci. 2023, 13, 3564
8 of 17

Traditional digital image processing methods have difﬁculty handling underwater
images. Traditional methods for image crack detection mainly include threshold-based
methods [68], edge detection methods [69], and methods based on local [25,70] or global
features [71]. Figure 7 shows a comparison of the characteristics of above-water and
underwater cracks on the surface of dams, with images of above-water cracks on the left
and images of underwater cracks on the right. Threshold-based methods detect cracks
by the difference between the gray value of the crack region and the surrounding region.
However, in underwater images, inhomogeneous illumination, blurring noise, and shadows
make the difference between the gray value of the crack and the background region not
obvious, which leads to the difﬁculty of crack recognition. In the image of the above-water
crack on the dam surface shown in Figure 7a, the gray values in the crack region Aat and
in the background region are quite different, while the gray values in the regions Cwt
and Dwt, far from the source, do not differ much from those in crack regions Awt and
Bwt in Figure 7b. Therefore, for underwater images, the crack region and the background
region cannot be directly distinguished based on the gray value alone. Edge detection is
performed by computing the ﬁrst or second derivative to determine the edge position based
on the principle that the gray value at the edge of the crack changes abruptly. However,
for underwater images, there is no obvious edge feature at the crack location due to the
low contrast of the image. As shown in Figure 7c,d, the edge feature of the crack area Aae
of the image in the atmosphere (Figure 7c) is obvious, while the gray value at the edge
Awe of the crack area of the underwater image (Figure 7d) has no obvious change. It is
obviously unreasonable to detect the edge of an underwater crack image directly through
an edge detection algorithm. Methods based on global or local features are also no longer
applicable due to many factors, such as underwater image noise and image distortion. As
shown in Figure 7e,f, the noise of the background areas Aac and Bac of the atmospheric
image (Figure 7e) is signiﬁcantly different from the crack features, while the underwater
image (Figure 7f) has areas similar to cracks at the background area Awc, which leads to a
misjudgment of the crack region and reduces the accuracy of crack detection.

Figure 7. Comparison of above-water and underwater crack images on the dam surface: (a) the
above-water crack image; (b) the under-water crack image; (c) the above-water crack image; (d) the
under-water crack image; (e) the above-water crack image; (f) the under-water crack image.
```

## PDF Page 009

```text
Appl. Sci. 2023, 13, 3564
9 of 17

Deep learning methods are based on massive crack data to analyze crack features
and thus detect cracks in unknown images. Most deep learning-based crack detection
methods are supervised learning methods, which require corresponding labels to extract
crack features [72,73]. However, due to the peculiarities of the underwater environment,
the images obtained by underwater devices are under-calibrated and the fracture images
are uncertain and unstable. This leads to the transmission of ambiguous information in
the crack images and labels. The crack detection effect of underwater images is uncertain.
In addition, the images in different scenes are not similar due to the complex underwater
environment, which further reduces the reliability of underwater crack detection.

In summary, the commonly used image processing methods for underwater cracks are
difﬁcult to apply directly to underwater crack image detection. Therefore, it is necessary
to develop methods for underwater crack identiﬁcation and feature extraction from dam
surfaces.

4.2. Image Processing of Underwater Cracks
4.2.1. Underwater Crack Image Preprocessing

Under the inﬂuence of inhomogeneous illumination, absorption and scattering of light
by water, nonlinear mapping of photodetectors, and other factors [68], underwater images
suffer from problems such as color distortion, low contrast, low signal-to-noise ratio, and
few details, which can affect the identiﬁcation of cracks [74]. Therefore, it is necessary to
pre-process underwater images with noise reduction and enhancement to improve image
quality and enhance crack recognition accuracy. Among them, removing inhomogeneous
illumination and enhancing image contrast are the main methods for underwater image
preprocessing.

The cancellation of inhomogeneous illumination is mainly based on the statistical
properties of the illumination in the normal regions, and the anomalous regions are pre-
processed to obtain underwater cracks under uniform illumination. Currently, methods to
eliminate inhomogeneous illumination in underwater crack images include afﬁne shadow
transform-based methods [25,32,46], coarse set-based methods [71], dark channel-based
enhancement algorithms [75], and methods based on biological principles [74,76]. Although
these methods eliminate the inﬂuence of inhomogeneous illumination in a certain way, they
are slow in processing speed and do not have real-time features, requiring multiple human
interventions. Increasing the contrast between cracks and background regions is another
direction for underwater image preprocessing. Xin et al. [46] used adaptive histogram
equalization to improve the contrast of underwater crack images; Zhang et al. [74] proposed
an adaptive enhancement method based on the principles of biological vision, introducing
a two-dimensional lateral inhibition network to highlight boundaries and designing a
boundary highlight rule to enhance the gray contrast of faint object edges at different
luminosities. Underwater image contrast is effectively enhanced by the above-mentioned
methods, but there are issues such as slow speed and manual intervention. The methods
and results used in the corresponding documents are shown in Table 1.
```

## PDF Page 010

```text
Appl. Sci. 2023, 13, 3564
10 of 17

Table 1. Preprocessing methods and results for underwater crack images.

Author and Year
Approaches/Methods
Results

Xin et al. [46],
2023
Afﬁne shadow transform-based methods

and adaptive histogram equalization
The processed image gets uniform illumination.

Ma et al. [32], 2022
Afﬁne shadow transform-based methods
The color deviation of the processed image is small and the

Wan et al. [76], 2019
Methods based on biological principles

Zhang et al. [74],
2018
Adaptive enhancement method based on

the principle of biological vision

deﬁnition of the processed image is improved.

The image adaptively homogenizes the global brightness of

the image according to its overall brightness distribution

without human intervention.

The proposed method enhances the grayscale contrast at the

edges of faint objects at different brightness conditions.

Fan et al. [71],
2018
Coarse set-based methods
Obtained an image with balanced background lighting.

Shi et al. [25],
2016
Afﬁne shadow transform-based methods

Ma et al. [75],
2016
Dark channel-based enhancement

algorithms

The proposed method eliminates the inhomogeneous
illumination and well-preserves the crack texture in the

image.

The proposed method can effectively suppress the noise
interference of underwater images and improve the clarity

of underwater dam crack images.

4.2.2. Underwater Crack Image Recognition

Image pre-processing methods can signiﬁcantly improve image quality and make
images suitable for crack recognition. In order to assess the extent of the damage to the
underwater portion of the concrete dam, it is necessary to identify cracks in pre-processed
images of underwater cracks on the dam surface, so as to realize the accurate location and
quantiﬁcation of the underwater cracks on the dam surface. Existing optical image-based
algorithms for underwater crack recognition fall into three main categories: traditional,
deep learning, and hybrid algorithms. These image-based algorithms for underwater crack
detection can be implemented programmatically using MATLAB or Python.

Traditional algorithms are mainly based on prior knowledge of cracks to identify
underwater cracks [25]: (1) the gray value of the image region where the crack is located is
smaller than the background region; (2) the crack has a slender shape; (3) the possibility
of cracks increases with the information entropy. The improved edge detection algorithm
is applied to the crack detection of underwater dam surfaces based on the above theory.
Zhang et al. [74] proposed an artiﬁcial ant colony algorithm for edge detection based on
biological principles to detect underwater cracks in dams. Chen et al. [77] proposed an
adaptive underwater dam surface edge detection algorithm based on multi-structure and
multi-scale elements. According to the differences between cracks and background regions
in pre-processed images, crack detection algorithms based on local or global features have
also been used to detect underwater cracks on dam surfaces. This approach typically
divides the pre-processed image into several image blocks on average and uses the local
features of each image block to identify crack and non-crack image blocks and further
reﬁne crack regions with global features. Mucoli et al. [20] extracted crack image patches
based on local feature clustering. This method only localizes image patches that contain
cracks and does not identify speciﬁc regions of the cracks. In order to achieve the extraction
of ﬁne cracks, Shi [25], Fan [71], and Xin [46], etc., selected crack image patches and ﬁne
remove of the non-crack information based on the local features of image patches and
the global features of connected regions, respectively. Due to the difference between the
gray scale and shape of the crack region and the background region in the pre-processed
underwater images, the researchers segmented the surface cracks of the underwater dam
based on a morphological approach. Chen et al. [78] distinguished cracks and background
regions based on the curvature properties of the 3D spatial surface transformed from a
2D gray intensity map and achieved good results. Beneﬁting from the development of
```

[EXTRACTION_LIMITATION: physical PDF page 010: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 1

| Author and Year | Approaches/Methods | Results |
| --- | --- | --- |
| Xin et al. [46],<br>2023 | Affine shadow transform-based methods<br>and adaptive histogram equalization | The processed image gets uniform illumination. |
| Ma et al. [32], 2022 | Affine shadow transform-based methods | The color deviation of the processed image is small and the<br>definition of the processed image is improved. |
| Wan et al. [76], 2019 | Methods based on biological principles | The image adaptively homogenizes the global brightness of<br>the image according to its overall brightness distribution<br>without human intervention. |
| Zhang et al. [74], | Adaptive enhancement method based on | The proposed method enhances the grayscale contrast at the |
| 2018 | the principle of biological vision | edges of faint objects at different brightness conditions. |
| Fan et al. [71],<br>2018 | Coarse set-based methods | Obtained an image with balanced background lighting. |
| Shi et al. [25],<br>2016 | Affine shadow transform-based methods | The proposed method eliminates the inhomogeneous<br>illumination and well-preserves the crack texture in the<br>image. |
| Ma et al. [75],<br>2016 | Dark channel-based enhancement<br>algorithms | The proposed method can effectively suppress the noise<br>interference of underwater images and improve the clarity<br>of underwater dam crack images. |

## PDF Page 011

```text
Appl. Sci. 2023, 13, 3564
11 of 17

preprocessing techniques for underwater crack images on dam surfaces, most preprocessed
underwater crack images conform to the prior knowledge of the crack. In addition, the
improvement over the conventional method makes it possible to identify underwater cracks
using the conventional method.

With the development of computer computing capabilities, deep learning algorithms
have been used to extract underwater cracks on dam surfaces. Deep learning methods
process unknown images based on the results of a large amount of statistical data [79].
However, due to the complexity of the underwater environment and the limitation of
underwater photography technology, there are few effective underwater crack images of
dam face, and the corresponding image label data are also lacking. Moreover, obtaining
the best performing network model is based on repeated attempts with different network
structures and repeated tuning of the parameters. Therefore, training a new network model
from scratch signiﬁcantly increases the computational burden [80]. Transfer learning [81]
perfectly solves the aforementioned problems of a small amount of data and heavy com-
putational burden by transferring the knowledge learned from the benchmark dataset
to the new problem. Fan et al. [72] applied prior knowledge obtained from the source
domain to underwater crack image segmentation by using a multi-level adversarial transfer
network to reduce the data labeling effort, and integrated an attention mechanism into the
segmentation network to achieve higher segmentation accuracy. Li et al. [37] overcame
the problem of insufﬁciently labeled data by using a two-stage hybrid transfer learning
approach and using a lightweight semantic segmentation network for real-time segmen-
tation of underwater cracks on dam surfaces. Due to the reduction of the workload of
underwater image acquisition and the calculation of network training, the application of
the above methods further advances the development of deep learning for underwater
crack detection on dam surfaces. Cao et al. [26] proposed a crack detection method to
detect large-scale underwater cracks based on graph convolutional neural network. Li
et al. [82] used a lightweight deep convolutional network to detect underwater cracks and
achieved high performance. A hybrid algorithm, which uses a deep learning algorithm
and a traditional algorithm to coarsely locate and accurately segment crack regions, not
only overcomes the problem that local features are difﬁcult to select when traditional
algorithms are used to localize the fracture area, but also solves the time-consuming and
labor-intensive problem of training image labeling when deep learning algorithms are used
for accurate crack segmentation. Qi et al. [83] used convolutional neural networks and the
Ostu algorithm to achieve accurate segmentation of underwater fracture images, but the
segmentation accuracy was insufﬁcient when the background was complex or the fracture
was small. The deep learning method has been applied to crack detection in underwater
images, which improves the accuracy and efﬁciency of the underwater crack detection
technology.

Due to the low resolution and difﬁculty in extracting effective features from sonar
images [84,85], sonar images are rarely used for underwater crack recognition and are
generally used as a complement to visual images. However, the visual image detection
of cracks in muddy water environments is limited. At this time, only sonar images can
be used to detect cracks. Shi et al. [53] proposed an underwater dam crack detection and
classiﬁcation method based on two-frequency sonar images. The proposed method can be
applied to low-resolution sonar images. This approach has been attempted for the detection
of cracks using sonar images, providing a reference for the subsequent use of sonar images
to detect underwater cracks. However, the detection speed of this method cannot achieve
the real-time effect due to the complex computational procedure [37].

As the ﬁnal result of underwater crack detection on the dam surface, the quantiﬁcation
of the cracks is another key point of the underwater crack detection on the dam surface.
There are now related studies on the underwater image mosaic [26] and spatial information
measurement of cracks [32,76]. However, the localization accuracy and processing speed of
the aforementioned methods in the crack region still have problems. Therefore, the timely
```

## PDF Page 012

```text
Appl. Sci. 2023, 13, 3564
12 of 17

and accurate quantiﬁcation of underwater cracks will be the focus of future research efforts.
The methods and results used in the corresponding documents are shown in Table 2.

Table 2. Recognition methods and results for underwater crack images.

Author and Year
Approaches/Methods
Results

Xin et al. [46],
2023
Method of combining local features with

global features

The proposed method can detect cracks well in low contrast,
complex backgrounds, and uneven illumination conditions.

Ma et al. [32],
2022
Binocular vision method
The proposed method can quickly determine the crack

An improved As-Projective-As-Possible

Cao and Li [26],
2022

algorithm and graph convolutional

neural network

Lightweight semantic segmentation
network and two-stage hybrid transfer

Li et al. [37],
2022

learning algorithm

Multilevel antagonism transfer network
and improved U-net image segmentation

Fan et al. [72],
2022

network

Qi et al. [83],
2022
Convolution neural network and Ostu

algorithm

width.

The proposed method achieves stitching of small images to

obtain the full shape of underwater cracks. The image
segmentation algorithm is highly accurate for cracks in

different regions, different water depths, and different

degrees of deformation.

The proposed method enables the construction of
pixel-by-pixel segmentation models of underwater cracks in

the presence of limited samples.

The proposed method achieves accurate segmentation of

underwater dam crack images, but its real-time

performance is poor.

The proposed method can efﬁciently detect and localize
cracks in underwater optical images at low illumination,

low signal-to-noise ratio, and low contrast.

Mucolli et al. [20],
2019
Local features: Haralick texture features
The proposed method has high accuracy, robustness to

illumination, and reasonable computational efﬁciency.

Wan et al. [76],
2019
Binocular vision method
The proposed method can obtain the spatial information of

Fan et al. [71],
2018
Methods of combining local features with

global features

Zhang et al. [74],
2018
Edge detection model based on artiﬁcial

bee colony algorithm

Shi et al. [53],
2017
Crack detection algorithm based on
clustering analysis and tensor voting

Shi et al. [25],
2016
Method of combining local features with

global features

Adaptive underwater dam surface edge

Chen et al. [77],
2012

detection algorithm based on
multi-structure and multi-scale elements

Chen et al. [78],
2012
Morphology-based method

5. Summary and Conclusions

defects.

The proposed method can effectively detect cracks in

complex environments without supervision.

The proposed method can detect dam crack defects in

complex underwater environments.

The proposed method can accurately and efﬁciently detect
and classify underwater dam cracks in complex underwater

environments based on sonar images.

The proposed method can accurately and efﬁciently detect
and classify underwater dam cracks in complex underwater

environments.

The proposed method can effectively remove noise and

maintain image edge details.

This method enables accurate and efﬁcient detection and

classiﬁcation of underwater dam cracks in complex

underwater environments.

During the long-term operation of dams, there will be cracks, erosion, spalling, leakage,
and other defects, among which cracks will destroy the integrity of the structure, reduce the
bearing capacity of the structure, and seriously threaten the safety of the dam. Therefore,
in order to ensure the safe and stable operation of dams, it is necessary to regularly
conduct comprehensive crack detection on the dam to observe the development of cracks.
However, due to the particularity and complexity of the deep-water environment, the
underwater crack detection of dam surfaces is more difﬁcult to carry out. Research on dam
crack detection for underwater environments is actively being carried out. Acoustic and
```

### Detected grid for Table 2

| Author and Year | Approaches/Methods | Results |
| --- | --- | --- |
| Xin et al. [46], | Method of combining local features with | The proposed method can detect cracks well in low contrast, |
| 2023 | global features | complex backgrounds, and uneven illumination conditions. |
| Ma et al. [32],<br>2022 | Binocular vision method | The proposed method can quickly determine the crack<br>width. |
| Cao and Li [26],<br>2022 | An improved As-Projective-As-Possible<br>algorithm and graph convolutional<br>neural network | The proposed method achieves stitching of small images to<br>obtain the full shape of underwater cracks. The image<br>segmentation algorithm is highly accurate for cracks in<br>different regions, different water depths, and different<br>degrees of deformation. |
| Li et al. [37],<br>2022 | Lightweight semantic segmentation<br>network and two-stage hybrid transfer<br>learning algorithm | The proposed method enables the construction of<br>pixel-by-pixel segmentation models of underwater cracks in<br>the presence of limited samples. |
| Fan et al. [72],<br>2022 | Multilevel antagonism transfer network<br>and improved U-net image segmentation<br>network | The proposed method achieves accurate segmentation of<br>underwater dam crack images, but its real-time<br>performance is poor. |
| Qi et al. [83],<br>2022 | Convolution neural network and Ostu<br>algorithm | The proposed method can efficiently detect and localize<br>cracks in underwater optical images at low illumination,<br>low signal-to-noise ratio, and low contrast. |
| Mucolli et al. [20],<br>2019 | Local features: Haralick texture features | The proposed method has high accuracy, robustness to<br>illumination, and reasonable computational efficiency. |
| Wan et al. [76],<br>2019 | Binocular vision method | The proposed method can obtain the spatial information of<br>defects. |
| Fan et al. [71], | Methods of combining local features with | The proposed method can effectively detect cracks in |
| 2018 | global features | complex environments without supervision. |
| Zhang et al. [74], | Edge detection model based on artificial | The proposed method can detect dam crack defects in |
| 2018 | bee colony algorithm | complex underwater environments. |
| Shi et al. [53],<br>2017 | Crack detection algorithm based on<br>clustering analysis and tensor voting | The proposed method can accurately and efficiently detect<br>and classify underwater dam cracks in complex underwater<br>environments based on sonar images. |
| Shi et al. [25],<br>2016 | Method of combining local features with<br>global features | The proposed method can accurately and efficiently detect<br>and classify underwater dam cracks in complex underwater<br>environments. |
| Chen et al. [77],<br>2012 | Adaptive underwater dam surface edge<br>detection algorithm based on<br>multi-structure and multi-scale elements | The proposed method can effectively remove noise and<br>maintain image edge details. |
| Chen et al. [78],<br>2012 | Morphology-based method | This method enables accurate and efficient detection and<br>classification of underwater dam cracks in complex<br>underwater environments. |

## PDF Page 013

```text
Appl. Sci. 2023, 13, 3564
13 of 17

vibration methods, electromagnetic methods, temperature tracing methods, and digital
image detection methods have been studied for dam underwater crack detection. However,
due to the large volume, the large detection area, and the high installation cost of the sensor
of the underwater structure of the dam, acoustic and vibration methods, electromagnetic
methods, and temperature tracing methods have great limitations and high detection
difﬁculties, which are difﬁcult to apply to the actual underwater crack detection of the dam.
An underwater robot combined with the digital image detection method can conduct a
comprehensive detection of the underwater dam surface through advanced photography
and sonar technology, which greatly reduces the difﬁculty and cost of underwater crack
detection and is more suitable for large-scale underwater dam surface detection. This paper
summarizes and reviews the existing methods for underwater crack detection on dam
surfaces, and emphatically introduces the underwater robot-based method for image data
acquisition and the underwater crack detection method based on digital image processing
techniques, aiming to provide a way for researchers to quickly and deeply understand the
underwater crack detection on dam surface.

Although image acquisition methods based on underwater robots and underwater
crack detection methods based on digital image processing techniques have greatly in-
creased the efﬁciency of crack detection and reduced the work risk, there are also many
factors that can adversely affect the results of underwater crack detection. Based on these,
this paper discusses the main future research directions from the perspective of image
acquisition and image processing, combined with the key challenges faced by underwater
crack detection:

(1) The underwater environment near the dam is complex, and the underwater steel
bars and rocks will restrict the operation of the underwater robot. In addition, due to the
professionalism of detection requirements, it is necessary to carry out targeted research
of underwater robots in combination with actual needs in future work to improve the
portability and professionalism of the equipment.

(2) The existing above-water crack detection methods cannot be directly applied to
underwater detection due to the speciﬁcities of the underwater environment. Preprocessing
can enhance the quality of underwater images and achieve better detection results in speciﬁc
situations, but is not universal. Traditional algorithms and deep learning algorithms cannot
be widely used in engineering due to their own limitations. The image detection method
of underwater cracks is the key technology for identifying underwater cracks on the dam
surface. The technical problems that need to be solved in practical applications mainly
include low crack detection efﬁciency, poor real-time recognition, and few quantitative
methods. In follow-up study, the following work can be carried out: (a) the characteristics
of optical images and sonar images can be combined to achieve the precise location of
cracks; (b) the images of underwater cracks on dam surfaces should be collected to establish
an image dataset of underwater dam cracks, which is necessary for training an underwater
crack intelligent detection neural network; (c) more advanced algorithms are needed to
improve the speed and efﬁciency of crack detection; (d) it is also important to develop
a quantitative method of underwater cracks to establish a systematic analysis system of
underwater dam cracks.

Author Contributions: D.C.: conceptualization, methodology, investigation, writing—original draft.
B.H.: conceptualization, methodology, investigation, writing—original draft. F.K.: funding acquisi-
tion, writing—review and editing. All authors have read and agreed to the published version of the
manuscript.

Funding: This research was funded by the National Key R & D Program of China (2022YFB4703404),
the National Natural Science Foundation of China (52079022, 51979027), and the Fundamental
Research Funds for Central Universities (DUT21TD106).

Institutional Review Board Statement: Not applicable.

Informed Consent Statement: Not applicable.
```

## PDF Page 014

```text
Appl. Sci. 2023, 13, 3564
14 of 17

Data Availability Statement: No new data were created or analyzed in this study. Data sharing is
not applicable to this article.

Acknowledgments: Thankful for support from National Key R & D Program of China, National
Natural Science Foundation of China and Fundamental Research Funds for Central Universities.

Conﬂicts of Interest: The authors declare no conﬂict of interest.

References

1.
Huang, L.; Li, X.; Fang, H.W.; Yin, D.Q.; Si, Y.; Wei, J.H.; Liu, J.H.; Hu, X.Y.; Zhang, L. Balancing Social, Economic and Ecological
Beneﬁts of Reservoir Operation during the Flood Season: A Case Study of the Three Gorges Project, China. J. Hydrol. 2019, 572,
422–434. [CrossRef]
2.
Ma, H.Q.; Chi, F.D. Technical Progress on Researches for the Safety of High Concrete-Faced Rockﬁll Dams. Engineering 2016, 2,
332–339. [CrossRef]
3.
Jia, J.S. A Technical Review of Hydro-Project Development in China. Engineering 2016, 2, 302–312. [CrossRef]
4.
Wang, X.L.; Zhou, Z.Y.; Sun, R.R.; Zhou, S.S. Fuzzy Hierarchy Comprehensive Evaluation on Dam-Break Risk Analysis. Adv.
Mater. Res. 2012, 383–390, 2151–2155. [CrossRef]
5.
Su, H.Z.; Ren, J.; Wen, Z.P. An Approach Using Dempster-Shafer Evidence Theory to Fuse Multi-Source Observations for Dam
Safety Estimation. Soft Comput. 2019, 23, 5633–5644. [CrossRef]
6.
Wu, Z.R.; Li, J.; Gu, C.S.; Su, H.Z. Review on Hidden Trouble Detection and Health Diagnosis of Hydraulic Concrete Structures.
Sci. China Ser. e-Technol. Sci. 2007, 50, 34–50. [CrossRef]
7.
Lin, P.; Guan, J.F.; Peng, H.Y.; Shi, J. Horizontal Cracking and Crack Repair Analysis of a Super High Arch Dam Based on Fracture
Toughness. Eng. Fail. Anal. 2019, 97, 72–90. [CrossRef]
8.
Zhong, H.; Li, H.J.; Ooi, E.T.; Song, C.M. Hydraulic Fracture at the Dam-Foundation Interface Using the Scaled Boundary Finite
Element Method Coupled with the Cohesive Crack Model. Eng. Anal. Bound. Elem. 2018, 88, 41–53. [CrossRef]
9.
Snicker, R.; Eisenbach, M.; Sesselmann, M.; Debes, K.; Gross, H.M. Improving Visual Road Condition Assessment by Extensive
Experiments on the Extended GAPs Dataset. In Proceedings of the 2019 International Joint Conference on Neural Networks
(IJCNN), Budapest, Hungary, 14–19 July 2019.
10.
Li, Z.C. Global Sensitivity Analysis of the Static Performance of Concrete Gravity Dam from the Viewpoint of Structural Health
Monitoring. Arch. Comput. Methods Eng. 2021, 28, 1611–1646. [CrossRef]
11.
Yu, Y.C.; Safari, A.; Niu, X.D.; Drinkwater, B.; Horoshenkov, K.V. Acoustic and Ultrasonic Techniques for Defect Detection and
Condition Monitoring in Water and Sewerage Pipes: A Review. Appl. Acoust. 2021, 183, 108282. [CrossRef]
12.
Coleman, Z.W.; Schindler, A.K. Investigation of Ground-Penetrating Radar, Impact Echo, and Infrared Thermography Methods
to Detect Defects in Concrete Bridge Decks. Transp. Res. Rec. 2022. Online First. [CrossRef]
13.
Tumrate, C.S.; Saini, D.K.; Gupta, P.; Mishra, D. Evolutionary Computation Modelling for Structural Health Monitoring of Critical
Infrastructure. Arch. Comput. Methods Eng. 2022, 2022, 1–15. [CrossRef]
14.
Zhang, H.; Li, J.J.; Kang, F.; Zhang, J.A. Monitoring and evaluation of the repair quality of concrete cracks using piezoelectric
smart aggregates. Constr. Build. Mater. 2022, 317, 125775. [CrossRef]
15.
Jiang, S.; Zhang, J. Real-Time Crack Assessment Using Deep Neural Networks with Wall-Climbing Unmanned Aerial System.
Comput. Civ. Infrastruct. Eng. 2020, 35, 549–564. [CrossRef]
16.
Zhao, S.Z.; Kang, F.; Li, J.J.; Ma, C.B. Structural Health Monitoring and Inspection of Dams Based on UAV Photogrammetry with
Image 3D Reconstruction. Autom. Constr. 2021, 130, 103832. [CrossRef]
17.
Ben, H.; Zhao, S.Z.; Kang, F. Image-Based Automatic Multiple-Damage Detection of Concrete Dams Using Region-Based
Convolutional Neural Networks. J. Civ. Struct. Health Monit. 2022, 2022, 1–17. [CrossRef]
18.
Wang, L.L.; Li, J.J.; Kang, F. Crack Location and Degree Detection Method Based on YOLOX Model. Appl. Sci. 2022, 12, 12572.
[CrossRef]
19.
Wu, Z.R.; Xu, B.; Gu, C.S.; Li, Z.C. Comprehensive Evaluation Methods for Dam Service Status. Sci. China-Technol. Sci. 2012, 55,
2300–2312. [CrossRef]
20.
Mucolli, L.; Krupinski, S.; Maurelli, F.; Mehdi, S.A.; Mazhar, S. Detecting Cracks in Underwater Concrete Structures: An
Unsupervised Learning Approach Based on Local Feature Clustering. In Proceedings of the OCEANS 2019 MTS/IEEE SEATTLE,
Seattle, WA, USA, 27–31 October 2019. [CrossRef]
21.
Santhanam, M.; Otieno, M. 5—Deterioration of Concrete in the Marine Environment. In; Alexander, M.G.B.T.-M.C.S., Ed.; Woodhead
Publishing: Sawston, UK, 2016; pp. 137–149.
22.
Shekarchi, M.; Ghods, P.; Alizadeh, R.; Chini, M.; Hoseini, M. Durapgulf, a Local Service Life Model for the Durability of Concrete
Structures in the South of Iran. Arab. J. Sci. Eng. 2008, 33, 77–88.
23.
Zhang, H.; Li, J.J.; Kang, F.; Zhang, J.A. Monitoring Depth and Width of Cracks in Underwater Concrete Structures Using
Embedded Smart Aggregates. Measurement 2022, 204, 112078. [CrossRef]
24.
Liang, J.C.; Chen, B.; Shao, C.F.; Li, J.M.; Wu, B.B. Time Reverse Modeling of Damage Detection in Underwater Concrete Beams
Using Piezoelectric Intelligent Modules. Sensors 2020, 20, 7318. [CrossRef] [PubMed]
```

## PDF Page 015

```text
Appl. Sci. 2023, 13, 3564
15 of 17

25.
Shi, P.F.; Fan, X.N.; Ni, J.J.; Wang, G.R. A Detection and Classiﬁcation Approach for Underwater Dam Cracks. Struct. Health
Monit. Int. J. 2016, 15, 541–554. [CrossRef]
26.
Cao, W.X.; Li, J.J. Detecting Large-Scale Underwater Cracks Based on Remote Operated Vehicle and Graph Convolutional Neural
Network. Front. Struct. Civ. Eng. 2022, 16, 1378–1396. [CrossRef]
27.
Hu, W.B.; Wang, W.D.; Ai, C.B.; Wang, J.; Wang, W.J.; Meng, X.F.; Liu, J.; Tao, H.W.; Qiu, S. Machine vision-based surface crack
analysis for transportation infrastructure. Automat. Constr. 2021, 132, 103973. [CrossRef]
28.
Yao, Y.; Tung, S.T.E.; Glisic, B. Crack detection and characterization techniques—An overview. Struct. Control Health 2014, 21,
1387–1413. [CrossRef]
29.
Zakeri, H.; Moghadas Nejad, F.; Fahimifar, A. Image Based Techniques for Crack Detection, Classiﬁcation and Quantiﬁcation in
Asphalt Pavement: A Review. Arch. Comput. Methods Eng. 2017, 24, 935–977. [CrossRef]
30.
Mohan, A.; Poobal, S. Crack detection using image processing: A critical review and analysis. Alex. Eng. J. 2018, 57, 787–798.
[CrossRef]
31.
Hsieh, Y.A.; Tsai, Y.J. Machine Learning for Crack Detection: Review and Model Performance Comparison. J. Comput. Civ. Eng.
2020, 34, 04020038. [CrossRef]
32.
Ma, Y.P.; Wu, Y.; Li, Q.W.; Zhou, Y.Q.; Yu, D.B. ROV-Based Binocular Vision System for Underwater Structure Crack Detection
and Width Measurement. Multimed. Tools Appl. 2022, 1–25. [CrossRef]
33.
Xu, X.X.; Wu, J.; Shen, J.Y.; He, Z.C. Case Study: Application of GPR to Detection of Hidden Dangers to Underwater Hydraulic
Structures. J. Hydraul. Eng. 2006, 132, 12–20. [CrossRef]
34.
KOVARI, K.; PETER, G. Continuous Strain Monitoring in the Rock Foundation of a Large Gravity Dam. Rock Mech. Rock Eng.
1983, 16, 157–171. [CrossRef]
35.
Xiang, Y.; Sheng, J.B.; Wang, L.; Cai, Y.B.; Meng, Y.; Cai, W. Research Progresses on Equipment Technologies Used in Safety
Inspection, Repair, and Reinforcement for Deepwater Dams. Sci. China-Technol. Sci. 2022, 65, 1059–1071. [CrossRef]
36.
Wu, X.B.; Li, J.; Wang, L.L. Efﬁcient Identiﬁcation of Water Conveyance Tunnels Siltation Based on Ensemble Deep Learning.
Front. Struct. Civ. Eng. 2022, 16, 564–575. [CrossRef]
37.
Li, Y.T.; Bao, T.F.; Huang, X.J.; Chen, H.; Xu, B.; Shu, X.S.; Zhou, Y.H.; Cao, Q.B.; Tu, J.Z.; Wang, R.J.; et al. Underwater Crack
Pixel-Wise Identiﬁcation and Quantiﬁcation for Dams via Lightweight Semantic Segmentation and Transfer Learning. Autom.
Constr. 2022, 144, 104600. [CrossRef]
38.
Sun, Y.S.; Wan, L.; Gan, Y.; Wang, J.G.; Jiang, C.M. Design of Motion Control of Dam Safety Inspection Underwater Vehicle. J.
Cent. South Univ. 2012, 19, 1522–1529. [CrossRef]
39.
Chen, D.D.; Montano, V.; Huo, L.S.; Song, G.B. Depth Detection of Subsurface Voids in Concrete-Filled Steel Tubular (CFST)
Structure Using Percussion and Decision Tree. Measurement 2020, 163, 107869. [CrossRef]
40.
Sevim, B.; Altunisik, A.C.; Bayraktar, A. Experimental Evaluation of Crack Effects on the Dynamic Characteristics of a Prototype
Arch Dam Using Ambient Vibration Tests. Comput. Concr. 2012, 10, 277–294. [CrossRef]
41.
Zhu, H.; Yu, J.Z.J. A summary review and advantages of vibration-based damage identiﬁcation methods in structural health
monitoring. Eng. Mech. 2011, 28, 1–11, 17. (In Chinese)
42.
Abbas, M.; Shaﬁee, M. Structural Health Monitoring (SHM) and Determination of Surface Defects in Large Metallic Structures
Using Ultrasonic Guided Waves. Sensors 2018, 18, 3958. [CrossRef]
43.
Choi, H.; Popovics, J.S. NDE Application of Ultrasonic Tomography to a Full-Scale Concrete Structure. IEEE Trans. Ultrason.
Ferroelectr. Freq. Control 2015, 62, 1076–1085. [CrossRef]
44.
Venkatesh, V.; Kodoth, K.; Jacob, A.A.; Upadhyay, V.; Ravichandran, S.; Rajagopal, P.; Balasubramaniam, K. Assessment of
Structural Integrity of Submerged Concrete Structures Using Quantitative Non-Destructive Techniques Deployed from Remotely
Operated Underwater Vehicles (ROV). In Proceedings of the OCEANS 2022—Chennai, Chennai, India, 21–24 February 2022.
[CrossRef]
45.
Yang, Z.; Huo, L.; Wang, J.; Zhou, J.; Bai, X. Feasibility Study of Percussion-Acoustic-Based Void Identiﬁcation for Underwater
Concrete. Struct. Control Health Monit. 2022, 29, e3101. [CrossRef]
46.
Xin, G.F.; Fan, X.N.; Shi, P.F.; Luo, C.M.; Ni, J.J.; Cao, Y.X. A Fine Extraction Algorithm for Image-Based Surface Cracks in
Underwater Dams. Meas. Sci. Technol. 2023, 34, 035402. [CrossRef]
47.
Chen, J.; Xiong, F.; Zhu, Y.X.; Yan, H.Q. A Crack Detection Method for Underwater Concrete Structures Using Sensing-Heating
System with Porous Casing. Measurement 2021, 168, 108332. [CrossRef]
48.
Zhu, Y.X.; Chen, J.; Zhang, Y.Y.; Xiong, F.; He, F.F.; Fang, X. Temperature Tracer Method for Crack Detection in Underwater
Concrete Structures. Struct. Control Health Monit. 2020, 27, e2595. [CrossRef]
49.
Zhang, C.Q.; Chen, J.; Luo, Y.; Xiong, F.; Xu, A.M. Crack Width Identiﬁcation for Underwater Concrete Structures Using
Temperature Tracer Method. Meas. Sci. Technol. 2021, 32, 125107. [CrossRef]
50.
Bang, S.; Park, S.; Kim, H.; Kim, H. Encoder-Decoder Network for Pixel-Level Road Crack Detection in Black-Box Images. Comput.
Civ. Infrastruct. Eng. 2019, 34, 713–727. [CrossRef]
51.
Peng, X.; Zhong, X.G.; Zhao, C.; Chen, A.H.; Zhang, T.Y. A UAV-Based Machine Vision Method for Bridge Crack Recognition and
Width Quantiﬁcation through Hybrid Feature Learning. Constr. Build. Mater. 2021, 299, 123896. [CrossRef]
52.
Zhang, Z.G.; Bian, H.Y.; Song, Z.Q. A Multi-View Sonar Image Fusion Method Based on the Morphological Wavelet and
Directional Filters. In Proceedings of the 2016 IEEE/OES China Ocean Acoustics (COA), Harbin, China, 9–11 January 2016.
```

## PDF Page 016

```text
Appl. Sci. 2023, 13, 3564
16 of 17

53.
Shi, P.F.; Fan, X.N.; Ni, J.J.; Khan, Z.; Li, M. A Novel Underwater Dam Crack Detection and Classiﬁcation Approach Based on
Sonar Images. PLoS ONE 2017, 12, e0179627. [CrossRef]
54.
Pang, Y.J.; Cao, J.; Yang, Z.Y. Design Theory and Optimization Methods of Autonomous Underwater Vehicles; Science Press: Beijing,
China, 2020. (In Chinese)
55.
Jiao, Y. Seventy Years of Chinese Dams; China Three Gorges Publishing House: Beijing, China, 2021. (In Chinese)
56.
Elvander, J.; Hawkes, G. ROVs and AUVs in Support of Marine Renewable Technologies. In Proceedings of the 2012 Oceans,
Hampton Roads, VA, USA, 14–19 October 2012. [CrossRef]
57.
LI, Y.L.; Wang, H.R.; Zhang, H. Application status and development trend of underwater robot in water and hydropower
engineering detection. J. China Inst. Water Resour. Hydropower Res. 2018, 16, 586–590. (In Chinese)
58.
Liu, Y.; Xue, J.; Yang, B.; Zhu, M.; Guo, W.; Pan, F.; Ye, C.; Wang, W.; Liang, T.; Li, X.; et al. The Acoustic System of the Fendouzhe
HOV. Sensors 2021, 21, 7478. [CrossRef]
59.
Lan, Y.; Hu, Z.; Shen, D.; Wang, L.; Yang, S.S. Design and Implementation of DMS Control System for Dam Defects Inspection
and Identiﬁcation. In Proceedings of the 2020 Chinese Automation Congress (CAC), Shanghai, China, 6–8 November 2020; pp.
3685–3690. [CrossRef]
60.
Ridao, P.; Carreras, M.; Ribas, D.; Garcia, R. Visual Inspection of Hydroelectric Dams Using an Autonomous Underwater Vehicle.
J. Field Robot. 2010, 27, 759–778. [CrossRef]
61.
Neto, E.C.; Sá, R.C.; Holanda, G.C.; da Mota, F.A.; Varela, A.T.; Araújo, A.L.; Loiola, Í.J.; De Alexandria, A.; De Albuquerque, V.
Autonomous underwater vehicle to inspect hydroelectric dams. Int. J. Comput. Appl. 2014, 101, 1–11. [CrossRef]
62.
Cruz, N.A.; Matos, A.C.; Almeida, R.M.; Ferreira, B.M.; Abreu, N. TriMARES—A Hybrid AUV/ROV for Dam Inspection. In
Proceedings of the OCEANS’11 MTS/IEEE KONA, Waikoloa, HI, USA, 19–22 September 2011. [CrossRef]
63.
Yang, Y.; Hirose, S.; Debenest, P.; Guarnieri, M.; Izumi, N.; Suzumori, K. Development of a stable localized visual inspection
system for underwater structures. Adv. Robot. 2016, 30, 1415–1429. [CrossRef]
64.
Shimono, S.; Toyama, S.; Nishizawa, U. Development of Underwater Inspection System for Dam Inspection: Results of Field
Tests. In Proceedings of the OCEANS 2016 MTS/IEEE Monterey, Monterey, CA, USA, 19–23 September 2016. [CrossRef]
65.
Yu, C.Y.; Xiang, X.B.; Zhang, J.L.; Zhao, R.; Zhou, C.K. Complete Coverage Tracking and Inspection for Sloping Dam Wall by
Remotely Operated Vehicles. In Proceedings of the OCEANS 2017—Anchorage, Anchorage, AK, USA, 18–21 September 2017.
66.
Kohut, P.; Giergiel, M.; Cieslak, P.; Ciszewski, M.; Buratowski, T. Underwater robotic system for reservoir maintenance. J. Vibroeng.
2016, 18, 3757–3767. [CrossRef]
67.
Hirai, H.; Ishii, K. Development of Dam Inspection Underwater Robot. J. Robot. Netw. Artif. Life 2019, 6, 18–22. [CrossRef]
68.
Chen, B.; Zhang, X.; Wang, R.T.; Li, Z.; Deng, W. Detect Concrete Cracks Based on OTSU Algorithm with Differential Image. J.
Eng. 2019, 2019, 9088–9091. [CrossRef]
69.
Fan, X.N.; Shi, P.F. Underwater Optical Image Enhancement and Restoration Methods and Applications; Beijing Science Press: Beijing,
China, 2019.
70.
Oliveira, H.; Correia, P.L. Automatic Road Crack Detection and Characterization. IEEE Trans. Intell. Transp. Syst. 2013, 14, 155–168.
[CrossRef]
71.
Fan, X.N.; Wu, J.J.; Shi, P.F.; Zhang, X.W.; Xie, Y.J. A Novel Automatic Dam Crack Detection Algorithm Based on Local-Global
Clustering. Multimed. Tools Appl. 2018, 77, 26581–26599. [CrossRef]
72.
Fan, X.N.; Cao, P.F.; Shi, P.F.; Chen, X.Y.; Zhou, X.; Gong, Q. An Underwater Dam Crack Image Segmentation Method Based on
Multi-Level Adversarial Transfer Learning. Neurocomputing 2022, 505, 19–29. [CrossRef]
73.
Li, G.; Li, X.Y.; Zhou, J.; Liu, D.Z.; Ren, W. Pixel-Level Bridge Crack Detection Using a Deep Fusion about Recurrent Residual
Convolution and Context Encoder Network. Measurement 2021, 176, 109171. [CrossRef]
74.
Zhang, Z.; Fan, X.N.; Xie, Y.J.; Xu, H.Y. An Edge Detection Method Based Artiﬁcial Bee Colony for Underwater Dam Crack Image.
Biomed. Imaging Sens. Conf. 2018, 10711, 199–202. [CrossRef]
75.
Ma, J.X.; Fan, X.N.; Wu, Z.X.; Zhang, X.W.; Shi, P.F.; Wang, G.R. Underwater Dam Crack Image Enhancement Algorithm Based on
Improved Dark Channel Prior. J. Image Graph. 2016, 21, 1574–1584. (In Chinese) [CrossRef]
76.
Wan, Z.; Zhang, X.; Sheng, J.; Xiang, Y.; Zhang, Z.; Li, M.; Fan, X.; Luo, C. Bionic Binocular Vision Measurement of Surface Defects
of Underwater Structures. Hydro-Sci. Eng. 2019, 2, 71–78. (In Chinese) [CrossRef]
77.
Chen, C.P.; Wang, J.; Zou, L.; Zhang, F.J. Underwater Dam Image Crack Segmentation Based on Mathematical Morpholog. Appl.
Mech. Mater. 2012, 220–223, 1315–1319. [CrossRef]
78.
Chen, C.; Wang, J.; Zou, L.; Fu, J.; Ma, C. A Novel Crack Detection Algorithm of Underwater Dam Image. In Proceedings of the
2012 International Conference on Systems and Informatics (ICSAI2012), Yantai, China, 19–20 May 2012; pp. 1825–1828. [CrossRef]
79.
Zhang, J.; Zhang, J. An Improved Nondestructive Semantic Segmentation Method for Concrete Dam Surface Crack Images with
High Resolution. Math. Probl. Eng. 2020, 2020, 5054740. [CrossRef]
80.
Li, Y.T.; Bao, T.F.; Xu, B.; Shu, X.S.; Zhou, Y.H.; Du, Y.; Wang, R.J.; Zhang, K. A Deep Residual Neural Network Framework with
Transfer Learning for Concrete Dams Patch-Level Crack Classiﬁcation and Weakly-Supervised Localization. Measurement 2022,
188, 110641. [CrossRef]
81.
Pan, S.J.; Yang, Q.A. A Survey on Transfer Learning. IEEE Trans. Knowl. Data Eng. 2010, 22, 1345–1359. [CrossRef]
82.
Li, X.F.; Sun, H.M.; Song, T.Y.; Zhang, T.; Meng, Q.H. A method of underwater bridge structure damage detection method based
on a lightweight deep convolutional network. IET Image Process 2022, 16, 3893–3909. [CrossRef]
```

## PDF Page 017

```text
Appl. Sci. 2023, 13, 3564
17 of 17

83.
Qi, Z.L.; Liu, D.H.; Zhang, J.Y.; Chen, J.J. Micro-Concrete Crack Detection of Underwater Structures Based on Convolutional
Neural Network. Mach. Vis. Appl. 2022, 33, 74. [CrossRef]
84.
Chen, Z.; Zhang, Z.; Dai, F.Z.; Bu, Y.; Wang, H.B. Monocular Vision-Based Underwater Object Detection. Sensors 2017, 17, 1784.
[CrossRef]
85.
Grote, A.B.; Bailey, M.M.; Zydlewski, J.D.; Hightower, J.E. Multibeam Sonar (DIDSON) Assessment of American Shad (Alosa
Sapidissima) Approaching a Hydroelectric Dam. Can. J. Fish. Aquat. Sci. 2014, 71, 545–558. [CrossRef]

Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual
author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to
people or property resulting from any ideas, methods, instructions or products referred to in the content.
```
