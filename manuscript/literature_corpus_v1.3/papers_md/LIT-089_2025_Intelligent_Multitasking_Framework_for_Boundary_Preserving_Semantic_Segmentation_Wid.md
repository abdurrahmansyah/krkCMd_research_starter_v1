---
paper_id: "LIT-089"
original_filename: "2025 Intelligent Multitasking Framework for Boundary-Preserving Semantic Segmentation, Width Estimation, and Propagation Modeling of Concrete Cracks.pdf"
original_relative_path: "papers/2025 Intelligent Multitasking Framework for Boundary-Preserving Semantic Segmentation, Width Estimation, and Propagation Modeling of Concrete Cracks.pdf"
original_pdf_sha256: "3131a444b4c3930d9113a9991683800a5ab873014ae64f78f734238454f3b1fb"
title: "Intelligent Multitasking Framework for Boundary-Preserving Semantic Segmentation, Width Estimation, and Propagation Modeling of Concrete Cracks"
authors: "Zaheer, Qasim and Qiu, Shi and Hassan Shah, Syed Muhammad Ahmed and Ai, Chengbo and Wang, Jin"
year: 2025
journal_or_conference: "Journal of Infrastructure Systems"
doi: "10.1061/JITSE4.ISENG-2574"
pdf_page_count: 24
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Intelligent Multitasking Framework for
Boundary-Preserving Semantic Segmentation, Width
Estimation, and Propagation Modeling of Concrete Cracks

Qasim Zaheer, S.M.ASCE1; Shi Qiu, Ph.D.2; Syed Muhammad Ahmed Hassan Shah3;

Chengbo Ai, Ph.D.4; and Jin Wang, Ph.D.5

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Abstract: Crack detection is crucial for ensuring the durability, safety, and structural integrity of civil infrastructure. Traditionally, this task
involves manual inspections and crack width measurements using a crack width comparator gauge. However, these methods are time-
consuming, subject to subjective judgment, and prone to errors in spatial measurement. While automatic crack detection algorithms have
been developed, most focus solely on a single issue using deep learning techniques. Comprehensive models that integrate crack segmentation,
width estimation, and propagation assessment—essential for thorough structural evaluation—are still lacking. This paper presents the
concrete health monitoring (CHM) system, a novel deep learning framework designed to enhance crack segmentation, width estimation,
and propagation modeling in real-world scenarios. The CHM system employs a multimodal approach to concurrently perform these tasks. For
crack segmentation, it introduces two innovations: multisource visual fusion (MVF) and attention-based hierarchical objective refinement
(AHOR), addressing current methodological limitations. Width estimation is facilitated by a vision transformer regression model, and crack
propagation is modeled using Paris’ law that correlates the crack growth rate with the stress intensity factor. Our results show that CHM
achieves superior performance on a benchmark data set, with an accuracy of 87.26%, an intersection over union (IoU) score of 80.76%, and a
recall rate of 84.51% for crack segmentation. For width estimation, it achieves a root mean squared error of 19.764. These outcomes affirm
CHM’s efficacy in real-time infrastructure safety management. DOI: 10.1061/JITSE4.ISENG-2574. © 2025 American Society of Civil
Engineers.

Author keywords: Crack width detection; Semantic segmentation; Multisource visual fusion; Crack propagation.

Introduction

The foundation of modern society rests upon a complex network of
civil infrastructure, encompassing buildings, bridges, roads, dams,
and more. The integrity of these structures is paramount for public
safety and economic prosperity (Mukrimaa et al. 2016). However,
with time and exposure to various environmental factors, these
structures inevitably experience degradation, often manifesting as
cracks and other defects. Early detection and intervention are

1Researcher and Ph.D. Candidate, School of Civil Engineering and
Center for Railway Infrastructure Smart Monitoring and Management,
Central South Univ., Changsha 410075, China. ORCID: https://orcid.org
/0000-0002-8158-6837. Email: drqasimzaheer26@csu.edu.cn

2Professor and Director, School of Civil Engineering and Center for
Railway Infrastructure Smart Monitoring and Management, Central South
Univ., Changsha 410075, China. Email: sheldon.qiu@csu.edu.cn

3Researcher, School of Civil Engineering and Center for Railway
Infrastructure Smart Monitoring and Management, Central South Univ.,
Changsha 410075, China. Email: ahmed.hassan@csu.edu.cn

4Assistant Professor, Dept. of Civil and Environmental Engineering,
Univ. of Massachusetts, Amherst, MA 01003. Email: chengbo.ai@umass
.edu

5Assistant Professor, School of Civil Engineering and Center for
Railway Infrastructure Smart Monitoring and Management, Central
South Univ., Changsha 410075, China (corresponding author). Email:
22020163@csu.edu.cn
Note. This manuscript was submitted on May 3, 2024; approved on
January 16, 2025; published online on April 23, 2025. Discussion period
open until September 23, 2025; separate discussions must be submitted
for individual papers. This paper is part of the Journal of Infrastructure
Systems, © ASCE, ISSN 1076-0342.

crucial for preventing catastrophic failures and ensuring infrastruc-
ture longevity (Luhar et al. 2021). Traditional methods for crack
detection and width measurement in civil infrastructure primarily
rely on visual inspections conducted by human personnel and some
instruments like crack-width comparator gauges. While this ap-
proach offers a direct means of assessing crack characteristics, it
suffers from several inherent limitations. First, manual inspections
are subjective and susceptible to human error. Inspectors’ visual
acuity and fatigue levels can significantly impact the accuracy
and consistency of their assessments (Breysse 2010). Second,
such inspections are often time-consuming and labor-intensive,
requiring specialized personnel and potentially shutting down
infrastructure access for extended periods (Adhikari et al. 2014).
Additionally, manual inspections can be dangerous, as they may
require inspectors to access precarious locations or navigate haz-
ardous environments (Liu and Kleiner 2013). Lastly, Instruments
traditionally used for such inspections also lack accuracy and
precision.

The limitations of traditional visual inspections have spurred the
exploration of advanced technologies for automated crack detec-
tion (Koch et al. 2015). In recent years, significant advancements
in the field of deep learning have opened doors for the development
of robust and reliable automated crack detection systems (Omar
and Nehdi 2018). Deep learning, a subfield of artificial intelligence,
empowers computers to learn and extract intricate patterns from
large data sets. This capability makes deep learning particularly
well-suited for analyzing visual data, such as images of civil infra-
structure, to identify and characterize cracks (Khalid et al. 2023;
Qiu et al. 2024). The adoption of a deep learning-based compre-
hensive crack evaluation system offers numerous advantages over

© ASCE
04025009-1
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
traditional methods (Bringsjord and Arkoudas 2007). First, these
automated systems can achieve a higher level of objectivity and
consistency compared to human inspections. Deep learning mod-
els, once trained on extensive data sets containing labeled crack
examples, can objectively identify cracks based on learned features
without introducing human bias or subjectivity (Sun et al. 2023).
Following this, automation significantly reduces the time and
resources required for crack detection. Deep learning models can
analyze large volumes of images rapidly, enabling efficient and
comprehensive infrastructure assessments. Third, these systems
can be deployed in hazardous or difficult-to-reach locations, min-
imizing safety risks associated with manual inspections (Spencer
et al. 2019).

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

The integration of deep learning into crack detection method-
ologies paves the way for a paradigm shift in civil infrastructure
maintenance practices (Hayes and Rajput 2022). Automated crack
monitoring systems can be employed for: (1) Routine monitoring:
Regularly scheduled inspections using deep learning models can
provide a more comprehensive understanding of crack develop-
ment and progression over time. This information is crucial for pro-
active maintenance planning and can facilitate interventions before
cracks compromise structural integrity (Zhang et al. 2023). (2) Post-
event assessments: Following extreme weather events or seismic
activity, rapid and automated crack evaluation can be used to assess
potential damage and prioritize repair efforts. This swift response
time can minimize downtime and expedite infrastructure restora-
tion. (3) Large-scale infrastructure networks: Deep learning models
can be efficiently deployed to analyze vast quantities of data col-
lected from large-scale infrastructure networks. This enables com-
prehensive assessments and prioritizes maintenance efforts based
on the severity and location of identified cracks (Ai et al. 2023).
Deep learning can revolutionize crack monitoring in civil infra-
structure. It can enhance safety, optimize resources, and extend life-
span. However, challenges remain in accuracy, generalizability,
cost, and real-time operation.

This paper introduces the CHM system, a novel deep learning
framework, that revolutionizes concrete structure evaluation. It
tackles three crucial tasks: highly accurate crack segmentation with
precise boundary identification, detailed crack width estimation for
accurate damage assessment, and future crack growth prediction
using established models like Paris’ law. These functionalities
empower informed decisions on infrastructure maintenance and
safety. CHM achieves this through innovative deep learning
modules. The multisource visual fusion (MVF) module integrates
diverse data sources, making crack detection robust against real-
world variations. The attention-based hierarchical objective refine-
ment (AHOR) module refines crack boundaries, preventing detail
loss during processing. Second, a vision transformer estimates
crack width with high precision. Finally, Paris’ law integration
predicts crack growth over time, aiding long-term structural health
evaluation. This comprehensive approach, powered by deep learning,
empowers proactive infrastructure management. CHM addresses
critical limitations of existing models, making key advancements
as given below:

Existing methods struggle with generalizability and boundary
preservation. CHM addresses this through MVF and AHOR, lead-
ing to significantly more accurate and reliable crack segmentation,
width estimation, and growth modeling.

CHM’s automated, real-time crack detection enables immediate
assessments and faster responses. This approach not only enhances
safety but also optimizes resource allocation by allowing personnel
to focus on critical repairs and interventions rather than routine
inspections.

In addition to segmentation and width estimation, CHM enables
accurate crack growth modeling, providing early warnings of po-
tential structural failures and supporting predictive maintenance.

CHM tackles the limitations of existing methods, aiming for
safer, more efficient, and cost-effective management. The following
sections delve deeper: the section “Related Work” reviews relevant
prior research. Section “Methodology” introduces CHM, explain-
ing its approach, crack segmentation methods, and the functional-
ities of key modules (MVF and AHOR). Sections “Results” and
“Discussion” explore findings and analysis. Section “Future Work”
outlines potential research directions, and section “Conclusion”
summarizes CHM’s contributions and the broader impact of
advancing image-based crack detection.

Related Work

Deep Learning-Based Crack Detection

The integration of deep learning methodologies has catalyzed a
transformative phase in crack detection, bringing about remarkable
improvements in accuracy and robustness. Pioneering research in
this category includes works by Bang (Bang et al. 2019), Fan (Fan
et al. 2019), and Hac (Djenouri et al. 2023), who have pioneered
the application of deep convolutional neural networks (CNNs) for
crack detection. Their models, characterized by complex architec-
tures and intricate training processes, have demonstrated excep-
tional efficacy, particularly when dealing with data sets captured
at close range. However, challenges arise when extending these
models’ data, which often captures infrastructure at greater distan-
ces and with distinct characteristics. Following this, Ye (Ye et al.
2019) conducted a comprehensive exploration of deep learning-
based structural health monitoring (SHM) techniques applicable
to diverse civil infrastructure scenarios. Their research highlighted
the need for innovative model architectures, data augmentation
strategies, and training processes to adapt to the unique attributes
of greater distance, such as lower resolution and potentially ob-
scured cracks. Azimi (Azimi et al. 2020) contributed a paper that
focused on data-driven approaches for SHM and damage detection,
predominantly leveraging deep learning techniques. Their compre-
hensive review encompassed deep learning-based, vibration-based,
and computer vision-based methods for damage detection, encom-
passing several emerging SHM technologies, such as sensor-based
and unmanned aerial vehicle based methodologies. However, deep
learning has significantly improved crack detection accuracy and
robustness. CNN-based models have achieved exceptional perfor-
mance, particularly on data sets captured at close range. Although
these models are valuable, challenges persist in achieving real-time
detection, ensuring accuracy, and extending their applicability in
real-time and to diverse data sets.

Semantic Segmentation

Semantic segmentation has significantly advanced crack detection
by providing pixel-level precision, making it highly suitable for
identifying intricate crack patterns in real-world scenarios. Pioneer-
ing models like CrackNet (Fei et al. 2020), DeepCrack (Liu et al.
2019), and UNet (Zhang et al. 2021) have steered the field toward
a more precise and granular approach to crack analysis. These
models utilize deep learning architectures to automatically learn
features from large data sets, bypassing manual feature extraction,
which has traditionally been time-consuming and error-prone (Dow
et al. 2023; El Hakea and Fakhr 2023; Kheradmandi and Mehranfar
2022; Yang et al. 2022). However, while these models have shown
promise, they are not without limitations. For instance, semantic

© ASCE
04025009-2
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 002: ROTATED_TEXT]

## PDF Page 003

```text
segmentation models often struggle with variations in crack geom-
etry, lighting conditions, and noise in the input images (Huyan et al.
2020). This sensitivity to environmental factors has led researchers
to explore more advanced architectures that can better handle
these challenges. The semantic transformer representation net-
works (STRNet), introduced by Kang and Cha (2022), is an exam-
ple of a more sophisticated model that reduces the number of
parameters while maintaining segmentation performance, making
it a viable solution for real-world applications where computational
resources may be limited (Cha et al. 2017).

Despite these advances, current models face several engineering
limitations. One critical issue is the high computational cost asso-
ciated with processing high-resolution images, which is necessary
for detecting fine cracks (Chen et al. 2018). Additionally, while
models like UNet and DeepCrack excel in controlled environments,
they often struggle when applied to real-world conditions with
noise, occlusions, or irregular crack shapes (Zhou et al. 2022).
This highlights the need for more robust models that can generalize
better across diverse data sets and conditions. Recent advancements
in attention mechanisms, such as dual attention transformers,
have attempted to address this by enhancing the model’s focus on
crack-relevant features while ignoring background noise (Chow
et al. 2020). These approaches improve the detection of complex
crack patterns but still face challenges related to the high memory
and processing demands required for practical implementation.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Weakly supervised learning techniques, like the crack attention
network proposed by Hu et al. (2024), show potential in reducing
the need for large labeled data sets, which are often a bottleneck in
developing effective deep learning models for crack detection.
However, these methods are still in their early stages, and their per-
formance on large-scale infrastructure data sets remains uncertain.
Furthermore, while semantic segmentation excels at pixel-level
precision, the accuracy of boundary detection remains a challenge.
(Zareie et al. 2020) introduced a cascade refinement extraction net-
work that improves boundary accuracy but requires additional
processing time, limiting its applicability in real-time monitoring
systems. Similarly, temperature-controlled knowledge distillation
methods have been proposed to improve training efficiency for
lightweight models, but these approaches are not yet optimized
for crack detection tasks where the strict alignment of feature maps
between teacher and student networks may not always be ideal
(Wang et al. 2023b). Therefore, while semantic segmentation mod-
els have greatly enhanced the precision of crack detection, their
application in real-world scenarios is still hindered by computa-
tional challenges, sensitivity to environmental factors, and the
need for large annotated data sets. Future research should focus
on improving the generalizability and efficiency of these models,
integrating advanced attention mechanisms, and exploring weakly
supervised and unsupervised learning approaches to reduce the
reliance on labeled data. By addressing these limitations, the engi-
neering significance of intelligent crack detection can be further
enhanced, paving the way for more robust and scalable solutions.

Crack Width and Propagation Measurement

In the realm of crack detection, a critical aspect involves quantita-
tively analyzing the degree of crack hazards, encompassing param-
eters such as crack length, width, and depth. However, the existing
methodologies for such quantitative analysis remain inadequate
(Song et al. 2024; Wang et al. 2023a, 2024a; Zaheer et al. 2022,
2023). For instance, accurately defining the width of a crack
through visual measurements and consistently performing such
measurements pose significant challenges (Wang et al. 2024a, b,
c, d, e). Traditionally, researchers have relied on the crack’s edge

or skeleton as the basis for width measurement. Yet, this approach
presents several challenges, including discrepancies between the
crack edges in local areas, difficulty in obtaining precise measure-
ment directions, and inaccuracies in defining the crack skeleton (Li
et al. 2024). Although attempts have been made to address these
challenges, the results have varied. For example, Asjod (Asjodi
et al. 2021) proposed the arc-length method for crack measurement,
while Wang (Wang et al. 2018) introduced a Laplace-based con-
tinuous explicit measurement method. However, these methods
often yield width measurements represented as curves rather than
the straight-line distances essential for engineering purposes. Other
approaches, such as those proposed by Kim (Kim et al. 2014) and
Luo (Liu et al. 2019), have focused on using specific points or di-
rections relative to the crack skeleton for width measurement.
While these methods perform adequately under ideal conditions,
they may encounter challenges with cracks exhibiting irregularities
in their edges or geometry. Furthermore, the current evaluation cri-
teria primarily rely on numerical results, lacking comprehensive
assessments of measurement methods. Moreover, while significant
attention has been devoted to road cracks, fewer studies have ad-
dressed concrete cracks, which pose unique challenges due to fac-
tors like large image noise, complex background textures, and
random locations (Cha et al. 2017; Elmorsy and Mourad 2018;
Ghadimzadeh Alamdari and Ebrahimkhanlou 2024; Kim et al.
2014; Li and Zhao 2020; Ruocci et al. 2016). Thus, there exists
a substantial scope for expanding research in machine-vision meas-
urement, particularly in the context of concrete crack detection and
analysis.

Width estimation of concrete cracks presents another crucial as-
pect addressed in the literature. Techniques such as morphological
operations, edge detection algorithms, and regression models are
commonly employed for estimating crack widths from segmented
regions (Shah et al. 2023). Some studies (Chen et al. 2024; Wang
and Cheng 2020) propose novel approaches, such as utilizing con-
ditional random fields (CRFs) or integrating width estimation into
the segmentation network as an additional task, enhancing the over-
all accuracy and efficiency of crack analysis. Propagation modeling
of concrete cracks involves predicting the future behavior and ex-
tent of cracks based on current observations (Bayar and Bilir 2019;
Sarfarazi and Haeri 2016). This task often incorporates physics-
based models, such as fracture mechanics principles, to simulate
crack propagation under varying environmental and loading con-
ditions. Machine learning algorithms, particularly recurrent neural
networks (RNNs) or long short-term memory (LSTM) networks,
are also utilized to learn temporal dependencies and predict crack
growth trajectories over time (Schwarzer et al. 2019; Yang et al.
2021). While there is a consensus on the efficacy of deep learning
approaches for crack detection and segmentation, some disagree-
ments exist regarding the most suitable methodologies for width
estimation and propagation modeling. Some researchers (Qu et al.
2024; Thieme et al. 2020; Zhang et al. 2024) argue for the integra-
tion of handcrafted features and traditional image processing tech-
niques to complement deep learning models, citing concerns about
over-reliance on data-driven approaches and limited interpretability
of deep neural networks. Conversely, proponents of deep learning
advocate for end-to-end solutions that leverage the power of neural
networks for comprehensive crack analysis without manual feature
engineering.

Therefore, all of the studies mentioned focus on isolated changes
and address only one or two causes in contrast to our approach. Our
study integrates segmentation, crack width measurement, and propa-
gation collectively. It represents the first framework of its kind with
multiple objectives aimed at addressing the shortcomings found in
existing studies.

© ASCE
04025009-3
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

## PDF Page 004

```text
Data Acquisition and Preprocessing

data set provides a rich collection of images specifically tailored
for the task of crack detection. It encompasses approximately
11,200 images depicting cracks in concrete and pavement
surfaces, which are commonly susceptible to such damage.
The data set (shown in Fig. 1) offers valuable diversity as it in-
cludes images with and without cracks, allowing for effective
training of the model to distinguish between cracked and
noncracked regions. Additionally, each image within the data
set is accompanied by a name prefix that indicates its origin
from a specific subdataset within the larger collection. This in-
formation can be beneficial for researchers interested in analyz-
ing the performance of the model on cracks from different
sources.

The success of any deep learning model hinges on the quality and
relevance of its training data. In the context of CHM, the data ac-
quisition and preprocessing stages lay the groundwork for achiev-
ing high precision crack segmentation in civil infrastructure. This
section delves into the details of how CHM gathers and prepares the
image data used to train the model for real-time crack detection.

Data Source and Characteristics

CHM leverages a publicly available data set known as the
“Crack Segmentation Data Set” hosted on Kaggle (2018). This

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 1. Data set samples.

© ASCE
04025009-4
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 004: ROTATED_TEXT]

## PDF Page 005

```text
Preprocessing Techniques for Enhanced Performance

The images extracted from the data set undergo a sequence of pre-
processing procedures aimed at optimizing their suitability for
training the segmentation module of CHM. These techniques are
employed to refine the quality and interpretability of the images,
thereby facilitating more precise crack segmentation.

Image Resizing
Images within the data set can exhibit variations in size and reso-
lution. To ensure consistency and facilitate efficient processing
within the model, all images are resized to a standard dimension.
A common choice for this standard dimension is 448 × 448 pixels.
This process ensures that each image occupies a uniform amount of
space within the model’s internal representation, allowing for fairer
comparisons and more effective learning.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Image Scaling
Beyond simple resizing, image scaling techniques can be employed
to normalize the pixel intensity values within the images. This nor-
malization ensures that all images fall within a predefined range,
typically between 0 and 1. Normalization helps to mitigate the in-
fluence of variations in lighting conditions or camera settings on
the model’s learning process. By placing all images on a level play-
ing field, the model can focus on the inherent characteristics of the
cracks themselves rather than extraneous factors related to image
acquisition.

Contrast Limited Adaptive Histogram Equalization
This technique plays a crucial role in optimizing image contrast
while minimizing the amplification of noise artifacts. Cracks are
often characterized by subtle variations in pixel intensity, and
enhancing contrast can make these features more prominent for
the model to detect. However, aggressive contrast enhancement
can also amplify noise, potentially leading to misinterpretations.
CLAHE offers a solution by applying localized contrast adjust-
ments, focusing on enhancing contrast within specific image re-
gions while maintaining an overall limit to prevent excessive noise
amplification. This targeted approach allows for improved crack
visibility without compromising image integrity.

Given the input image I with pixel values Iðx; yÞ, where x
ranges from [0, N −1] and y is the range from [0; M −1]. Where
N and M are dimensions of image I. Compute the cumulative
distribution function (CDF) of the histogram HððIðx; yÞÞ of the
entire image

X
Iðx;yÞ

HðIðx; yÞÞ
ð1Þ

CDFðIðx; yÞÞ ¼

i¼0

Following, divide the image into nonoverlapping tiles or blocks
of size NT x MT, where NT and MT are the dimensions of each tile.
For each tile, compute the CDF of the pixel values within that tile

X
Iðx;yÞ

HTðIðx; yÞÞ
ð2Þ

CDFTðIðx; yÞÞ ¼

i¼0

Next, apply histogram equalization separately to each tile using
its local CDF, let suppose the total pixels in tiles are n

Iequalizedðx; yÞ ¼ CDFTðIðx; yÞÞ −minðCDFTÞ

n
· ðL −1Þ
ð3Þ

where L = maximum pixel intensity value (e.g., 255 for 8-bit im-
ages). Further, clip the pixel values to the contrast limit L to prevent
overamplification of noise

�Iequalizedðx; yÞ;
If Iequalizedðx; yÞ < L

ICLAHEðx; yÞ ¼

ð4Þ

L
Otherwise

The result is the CLAHE-enhanced image ICLAHEðx; yÞ where
local contrast enhancement is applied to each tile while maintaining
a specified contrast limit.

The combination of these preprocessing techniques effectively
prepared the image data for the subsequent stages of the CHM
framework. By ensuring consistency, clarity, and optimized con-
trast, the preprocessed images provide a solid foundation for the
model to learn and accurately perform.

Methodology

Concrete health monitoring (CHM) systems are essential for
maintaining the structural integrity and safety of concrete infra-
structures. These systems employ a variety of techniques to de-
tect, analyze, and monitor concrete cracks, providing essential
data for timely maintenance and repair. In this study, we present
an integrated CHM system that incorporates advanced methods
for in-depth crack analysis, including semantic segmentation,
width estimation, and growth modeling. The system uses a
boundary-preserving UNet-like autoencoder algorithm for seman-
tic segmentation, precisely identifying and delineating cracks,
which is vital for assessing their severity. For width estimation,
a vision transformer regression model is utilized, effectively cap-
turing spatial dependencies in images to accurately determine
crack width, thereby enhancing structural health assessments.
Additionally, we incorporate Paris’ law for modeling crack
growth and propagation, predicting the future behavior of de-
tected cracks to aid in maintenance planning. This comprehensive
approach not only advances CHM but also provides critical in-
sights for the preservation of concrete structures. The detailed
methodology of this CHM system is illustrated in Fig. 2. This
system has three basic modules as mentioned in subsequent
subsections.

Module 1: Boundary-Preserving Crack Segmentation

The segmentation module of the CHM framework as illustrated in
Fig. 3 is critical for real-time crack detection in concrete struc-
tures using image analysis. This module features a cutting-edge
deep learning system designed to achieve precise crack segmen-
tation, an essential step in enhancing infrastructure safety.
This section explores the core functionalities of the CHM seg-
mentation module, detailing its architecture and key innovations.
Influenced by BasNet—a renowned semantic segmentation
network—the CHM segmentation module utilizes a dual-stage
architecture. This includes an initial prediction module (first
autoencoder) followed by a refinement module (second autoen-
coder). The specific components of this architecture are thor-
oughly outlined in Table 1.

However, the segmentation module of CHM introduces two key
innovations:

MVF: This block combines information from the original
image, predicted crack masks, Region of Interest (ROI) features,
and Fourier-derived features. This enriched data is then fed into
the second autoencoder for enhanced refinement.

AHOR: This process progressively refines masks generated by
the first autoencoder through hierarchical fusion. It uses an atten-
tion mechanism to prioritize crucial details during the refinement
process.

© ASCE
04025009-5
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 005: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 005: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 006

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 2. Proposed methodology of CHM system.

1. Stage 1: Prediction Module (First Autoencoder)
The first stage lays the groundwork for subsequent refine-
ment by acting as the initial processing layer. It utilizes a pre-
trained autoencoder network to extract informative features
from the input image. These features capture the essence of the
image data, specifically details relevant to crack detection.
a. ResNet-34 Backbone for Feature Extraction

CNNs: The first stage heavily relies on CNNs as the work-
horse for feature extraction. CNNs are a type of deep learning
architecture specifically designed to excel at image analysis
tasks. They achieve this by employing convolutional layers
that process the image data using filters. These filters learn to
detect specific patterns and features within the image. By ap-
plying multiple convolutional layers in sequence, the network
progressively extracts higher level features that capture in-
creasingly complex relationships between pixels.

ResNet-34 architecture: The segmentation module of
CHM leverages a pretrained ResNet-34 network as its back-
bone for feature extraction. ResNet-34 is a widely recognized

CNN architecture renowned for its efficiency and efficacy. It
introduces the concept of residual learning, which mitigates
the vanishing gradient issue encountered in deeper networks
during training. By incorporating residual connections, gra-
dients propagate more effectively, facilitating the learning of
intricate features despite the network’s relatively shallow ar-
chitecture compared to certain other CNN models.

Feature maps: The output of the convolutional layers in
the ResNet-34 backbone are referred to as feature maps.
These feature maps represent the extracted information from
the input image at various levels of abstraction. Early layers
capture low-level features like edges and textures, while later
layers learn more complex and task-specific features relevant
to crack detection.
b. UNet-like Decoder for Mask Generation

Decoding for reconstruction: Following feature extraction,
a decoder network takes center stage. Unlike encoders used for
feature extraction, decoders aim to reconstruct the input data
based on the extracted features. In the segmentation module of

© ASCE
04025009-6
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 006: ROTATED_TEXT]

## PDF Page 007

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 3. Segmentation module of CHM methodology.

Table 1. Component of CHM system

Stage 1: Prediction module
(first autoencoder)

Stage 2: Refinement module

(second autoencoder)

ResNet-34 backbone encoder
MVF
UNet-like decoder
AHOR
CHM
CHM

CHM, the decoder utilizes a UNet-like architecture specifically
tailored for semantic segmentation tasks. UNet architectures
are known for their ability to capture both spatial and contex-
tual information during the decoding process. This is crucial
for crack segmentation, as precise delineation of crack boun-
daries requires both an understanding of the overall crack

pattern and the relationship between individual pixels within
the image.

Upsampling and feature fusion: The decoder employs
upsampling layers to gradually increase the spatial resolu-
tion of the feature maps extracted by the ResNet-34 back-
bone. This upsampling allows the decoder to reconstruct an
output that matches the original image dimensions. During
upsampling, the decoder strategically fuses the upsampled
feature maps with corresponding feature maps from the
encoder pathway at shallower depths. This process leverages
the high-resolution information from the shallower layers
while maintaining the semantic context captured by the
deeper layers. By combining features from different levels,
the decoder can generate more accurate and detailed seg-
mentation masks.

© ASCE
04025009-7
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 007: ROTATED_TEXT]

### Detected grid for Table 1

| Stage 1: Prediction module<br>(first autoencoder) | Stage 2: Refinement module<br>(second autoencoder) |
| --- | --- |
| ResNet-34 backbone encoder<br>UNet-like decoder<br>CHM | MVF<br>AHOR<br>CHM |

## PDF Page 008

```text
Pixel-wise classification: The final output of the decoder is
a segmentation mask with the same dimensions as the input
image. Each pixel in the mask is assigned a probability value
indicating the likelihood of that pixel belonging to a crack.
A common approach involves using a softmax activation
function in the final layer to convert the output values into
probabilities ranging from 0 to 1. By analyzing this mask,
the model can identify potential crack regions within the
image.

The first stage effectively leverages the feature extraction
capabilities of ResNet-34 and the mask generation prowess of
the UNet-like decoder to produce an initial crack segmenta-
tion prediction. However, this initial prediction can be further
refined for enhanced accuracy. This is where the second stage
of the segmentation module of CHM comes into play.
2. Stage 2: Refinement Module (Second Autoencoder)
The second stage builds upon the initial crack segmentation
from Stage 1 to achieve even more precise crack delineation. It
accomplishes this by employing a second autoencoder network
and introducing two key innovations: MVF and AHOR. The
second stage adopts an autoencoder architecture similar to the
first stage. It utilizes a pretrained encoder network for feature
extraction and a decoder network for refinement. However, the
specific architecture of these networks may differ based on the
chosen optimization strategies for the second stage. The key ob-
jective here is to leverage the additional information provided by
MVF and AHOR to refine the initial crack segmentation masks
generated in stage 1.
a. MVF

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

MVF (shown in Fig. 4) acts as a critical component within
Stage 2, serving as an information powerhouse that enriches
the data used for refinement. It strategically fuses information

8
>
>
>
>
>
>
>
>
<

�TðPÞ;

TðMÞ;

from various sources that can significantly contribute to im-
proved crack detection:

Original image features: Essential details captured directly
from the input image, such as edge information and texture
patterns, provide valuable clues about the presence of
cracks.

Predicted crack mask features from stage 1 (AHOR): Infor-
mation regarding potential crack regions identified in the initial
segmentation mask generated by the first stage serves as a
starting point for the refinement process.

ROI Features: These features are derived by calculating
the intersection between the original image and the predicted
crack mask. By focusing on these areas with a higher like-
lihood of containing cracks, the refinement process becomes
more efficient.

Fourier-derived features: Extracted from the predicted
crack mask using frequency-based analysis, these features
are particularly useful for capturing the repetitive patterns
often exhibited by cracks. By incorporating this frequency-
domain information, MVF provides a more comprehensive
representation of the potential cracks within the image.

Each of these sources contributes 16 feature maps, result-
ing in a combined 64-channel representation fed into the sec-
ond autoencoder. The mathematical formulation of MVF is
provided in Eq. (5). The fusion process itself involves each
information source contributing a set of feature maps that are
then strategically combined by MVF using convolutional
layers. This fusion allows the model to leverage the comple-
mentary information from each source, resulting in a richer
and more informative representation of the crack features.
The following equation succinctly encapsulates the opera-
tional mechanism of MVF:

where P is an actual image

where M is AHOR mask

TðP × MÞ;
P × M is the extracted ROI

MVF ¼

>
>
>
>
>
>
>
>
:

 X
N−1

!

ð5Þ

;
Fourier features; where 0 < k < N −1

xneð−2πi

T

N Þnk

n¼0

Certainly, the transformation “T” within the MVF com-
prised convolution layers and an averaging layer, as depicted
in Fig. 4. In mathematical terms, where I represents the input
image, Conn×n signifies the convolutional operation with an
n × n kernel, and ΩΣ denotes the averaging layer, the formu-
lation is expressed as follows:

T ¼ ΩΣðCon1×1ðIÞ þ Con7×7ðCon3×3ðCon3×3ðIÞÞÞÞ
ð6Þ

b. AHOR

AHOR takes the refined feature maps generated by MVF
and employs a hierarchical fusion strategy for further refine-
ment (as shown in Fig. 5). It iteratively merges multiple
masks (often the initial mask from Stage 1 and intermediate
masks generated during the refinement process) to progres-
sively improve the final crack segmentation. During each fu-
sion step, AHOR utilizes an attention mechanism to prioritize
the most relevant details within the masks being merged. This
mechanism assigns weights to different regions of the masks

based on their importance for crack detection. By focusing on
these critical details, AHOR ensures that the refinement pro-
cess emphasizes the most informative features for accurate
crack delineation.

Let us now formulate the mathematical equations that
underpin the AHOR method, commencing with Masks M1
and M2

X

M1
�! · M2
�!
ð7aÞ

ϕ ¼

pixels

To calculate the norm of both masks

M1 ¼ kM1k
ð7bÞ

M2 ¼ kM2k
ð7cÞ

The equation employed for the calculation of cosine sim-
ilarity, which is instrumental in determining the attention
weights for mask fusion, is expressed as follows:

© ASCE
04025009-8
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 008: 3 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 009

```text
Multisource Visual Fusion

Image (P)
Mask (M)

T

T

ROI Extraction (P*M)

Transform (T)

Input

S(ω)
Time Domain

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

S(t)

Frequency Domain

Task

Fourier Transform

T

T

Fusion
(Concatenation)

Convolution 3x3, 5x5, 7x7

Kernals

Convolution 1x1
Feature
Averaging 

Fig. 4. Working process of MVF.

Fig. 5. Methodology of AHOR.

Wi ¼
ϕ
kM1k þ kM2k þ λ
ð8Þ

where Wi = attention weights; and λ = some arbitrary small
constant. Finally, we have fusion formulas that are

Mz1 ¼ kM1k þ Wi · kM2k
ð9Þ

The Mz1 = first generated mask. Indeed, the AHOR pro-
cess iterates a total of N times, contingent upon the number
of masks available. In our specific scenario, where we have

© ASCE
04025009-9
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 009: ROTATED_TEXT]

## PDF Page 010

```text
seven masks, the loop iterates seven times. As the process
unfolds, we obtain the following equation:

Mz ¼ kMz6k þ Wi · kM7k
ð10Þ

Ultimately, the culmination of the AHOR process yields
the attention-based hierarchical fused mask, denoted as Mz.

The distinctive feature of CHM’s segmentation module
lies in the synergistic interaction between the second autoen-
coder i.e., MVF, and AHOR during Stage 2. This strategic
amalgamation of techniques enables the segmentation mod-
ule to substantially enhance the accuracy of crack segmenta-
tion predictions initially generated in Stage 1. Consequently,
it facilitates a more refined and dependable identification of
cracks within concrete structures.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

The two-stage architecture of CHM’s segmentation mod-
ule presents a robust solution for real-time crack segmenta-
tion. In the initial stage, a pretrained ResNet-34 is employed
for feature extraction alongside a UNet-like decoder for pre-
liminary crack segmentation. Building upon this foundation,
the subsequent stage utilizes a second autoencoder, supple-
mented with insights from MVF and AHOR, to achieve even
greater accuracy in crack delineation. This integration of

advanced deep learning methodologies empowers CHM’s
segmentation module to provide real-time crack detection
with unparalleled precision, thereby enhancing infrastructure
safety and maintenance practices significantly.

Module 2. Concrete Crack Width Estimation

The width estimation module of CHM employs a vision trans-
former model for width prediction. Beginning with image data,
we apply straightforward processing techniques to determine the
width of cracks within the images. Subsequently, after generating
corresponding labels denoting the widths, we employ a transformer
regression model for precise width prediction. Initially, we explore
the data generation phase, outlining the manual process employed
to ascertain the width of cracks within images. Fig. 6 illustrates the
algorithm utilized for width calculation from the image data.

The algorithm described in Fig. 6 detects widths at various po-
sitions and curvatures along a crack by initially identifying the
crack’s outline, or contour, within the image. Subsequently, this
contour is approximated using a method that simplifies its shape
while retaining its essential features. This simplified contour serves

Fig. 6. Algorithm for width estimation.

© ASCE
04025009-10
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 010: ROTATED_TEXT]

## PDF Page 011

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 7. Vision transformer regressor model for width estimation module.

as a smoother representation of the crack’s path. For each point
along this simplified contour, the code calculates the perpendicular
distance to the original, more detailed contour. This distance sig-
nifies the width of the crack at that specific point. By executing this
calculation for every point along the simplified contour, the algo-
rithm accurately determines the crack widths at different positions
and curvatures along its trajectory. This approach facilitates a
thorough analysis of the crack’s width profile, offering valuable in-
sights into its characteristics and potential implications. The itera-
tive nature of the process ensures consistent and precise width
calculations across the entire length of the crack. Moving forward,
the next crucial step involves utilizing a transformer regression
model trained on data. The transformer regressor takes an input
image and predicts its width. Leveraging manually generated width
data as the target width enables straightforward optimization of the
model. Refer to Fig. 7 for an illustration of the transformer regres-
sor utilized for width estimation.

Following, the vision transformer (ViT) model processes an
input image X with H × W pixels by splitting it into patches of
size P × P. These patches are then linearly embedded into a
lower-dimensional space to create token embeddings Xembed. To
incorporate spatial information, positional encodings Xpos are
added to the token embeddings. This is done as follows:

Xpatch ¼ SplitðXÞ

Xembed ¼ LinearðXpatchÞ

Xpos ¼ PositionalEncodingðXembedÞ

where the Split function splits the image into patches, the linear
function is a linear embedding operation, and PositionalEncoding
adds positional encodings to the embeddings.

The model then applies a series of transformer blocks, each con-
sisting of a multihead self-attention mechanism followed by a feed-
forward neural network. The self-attention mechanism computes
attention scores Attention ðQ; K; VÞ based on queries Q, keys K,
and values V derived from the token embeddings

�QKT
ﬃﬃﬃﬃﬃ
dk
p

�
V
ð11Þ

AttentionðQ; K; VÞ ¼ softmax

where dk = dimension of the key vectors. “The output of the atten-
tion mechanism is then passed through a feedforward network

FFNðXinputÞ ¼ ReLUðXinputW1 þ b1ÞW2 þ b2
ð12Þ

where W1, b1, W2, and b2 = learnable parameters. The output of the
feedforward network is added back to the input embeddings using a
residual connection

Xoutput ¼ Xinput þ FFNðXinputÞ

and normalized using normalization

Xnorm ¼ LayerNormðXoutputÞ

This process is repeated for multiple layers, allowing the model
to learn hierarchical features from the image. Finally, the model
extracts the representation of the CLS token Xcls and passes it
through a linear layer to produce the final output

Output ¼ LinearðXclsÞ

The vision transformer-based regression approach offers several
advantages. First, transformers have demonstrated strong capabil-
ities in capturing long-range dependencies in sequential data, a cru-
cial aspect for comprehending the context and structure of crack
patterns in images. This capability allows the model to effectively
learn intricate relationships between different parts of the crack,
potentially resulting in more precise width predictions. Moreover,
the transformer architecture’s self-attention mechanism enables the
model to prioritize relevant parts of the input image. This adaptabil-
ity makes it proficient at handling various crack shapes, sizes, and
orientations. Consequently, the flexibility and adaptability of the
transformer regressor make it a promising choice for crack width
prediction, with the potential for enhanced accuracy and robustness
compared to traditional methods.

© ASCE
04025009-11
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 011: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 011: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 012

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 8. Algorithmic form of crack growth modeling with Paris’ law.

Module 3. Crack Growth/Propagation Modeling

In this module of CHM, we implement Paris’ law for crack growth
modeling, also known as crack propagation modeling. This law
elucidates how a crack will propagate as time (t) changes. Essen-
tially, Paris’ law is a mathematical equation utilized to describe the
rate of crack growth in a material subjected to cyclic loading. Typ-
ically, it is represented as follows:

da
dN ¼ C · ΔKm
ð13Þ

In the Paris’ law equation, C = material constant; ΔK = stress
intensity factor range (the variation between the maximum and
minimum stress intensity factors experienced during a loading
cycle); and m = material constant typically falling within the range
of 3 to 4. This equation serves as a cornerstone in the analysis of
fatigue crack growth, offering valuable insights into the prediction
of the lifespan of components subjected to cyclic loading. Fig. 8
illustrates the algorithm employed for growth modeling, while
Fig. 9 visually depicts how cracks propagate over time t, along with
stress intensity information.

The algorithm models crack growth using Paris’ law, which re-
lates the rate of crack growth (da=dt) to the stress intensity factor
(K) raised to a power m. The algorithm starts by converting the
input crack image to grayscale. It then calculates the initial crack
length and initializes the stress intensity factor. In each iteration, the
algorithm calculates the current stress intensity factor (Kcurrent) and
the crack growth rate (da=dt) using Paris’ law. The crack length
is updated based on the growth rate and the time step. Additionally,
a random value is added to the stress intensity factor to simulate
crack propagation. This process is repeated for a specified number

of steps to simulate crack growth over time. Here is its mathemati-
cal expression

Paris’ law∶da

dt ¼ C × Km

current
ð14Þ

Updated crack length∶anew ¼ aold þ da

dt × time step
ð15Þ

Updated stress intensity factor∶Knew ¼ Kcurrent þ Kthreshold ð16Þ

where da=dt = crack growth rate; aold = previous crack length;
anew = updated crack length; Kcurrent = current stress intensity fac-
tor; Knew = updated stress intensity factor; C = material property
constant; m = material property exponent; Kthreshold = threshold
value for the stress intensity factor; the time step = duration of
each simulation step; and num steps = total number of simulation
steps.

Shortly, to predict how cracks propagate over time, CHM
utilizes Paris’ law, a cornerstone of fracture mechanics. This law
relates the crack growth rate (da=dN), the stress intensity factor
(ΔK), and material properties, typically expressed as ðda=dNÞ ¼
C · ΔKm, where C and m are material constants. It is particularly
valuable for predicting how existing cracks will grow in concrete
structures under repeated stress (cyclic loading). By applying
Paris’ law, CHM can simulate the time-evolving behavior of cracks,
forecast their growth rates, and assess the structural integrity of
concrete elements over extended periods. Fig. 9 provides insights
into how a crack might propagate in cracks under cyclic loading
conditions. By visualizing the crack growth and stress intensity
factor over time, researchers and engineers can better understand
the behavior of materials and predict the remaining life of compo-
nents subjected to cyclic loading.

© ASCE
04025009-12
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 012: ROTATED_TEXT]

## PDF Page 013

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 9. Outcome simulation using Paris’ law: Shows the growth and stress intensity of cracks as time t increases.

© ASCE
04025009-13
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]

## PDF Page 014

```text
Results and Discussion

This section undertakes the performance evaluation of the CHM
system. This evaluation encompasses a detailed examination of
the crack segmentation, width estimation, and propagation model-
ing modules within the CHM framework. We will conduct a
comparative analysis against different autoencoder paradigms,
including convolutional autoencoders, variational autoencoders,
and UNet autoencoders. Additionally, the performance of the CHM
segmentation module will be benchmarked against state-of-the-art
architectural frameworks documented in current scholarly litera-
ture. We start by discussing the hyperparameters governing the op-
eration of the CHM segmentation module and the total parameter
count. This information serves two purposes: it helps us analyze the
model’s computational complexity comprehensively and provides
insight into the configuration used in our experiments. Then, we
conduct a thorough comparative analysis, comparing CHM’s seg-
mentation module with different autoencoder models and the latest
architectural constructs proposed by other researchers. For clarity,
Table 3 outlines the key hyperparameter configurations used in the
CHM segmentation module. After examining the segmentation
module, we move on to discussing the width estimation module
in detail and analyzing it against state-of-the-art methods.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Table 2 shows the fundamental hyperparameters that are initial-
ized during the training process. First, a batch size of 32 is em-
ployed, primarily driven by memory constraints; however, it is
worth noting that the batch size can be augmented to 64 or even
128 under more favorable computational resources. Second, the
Adam optimizer is selected for its virtues, specifically, its adaptive
learning rate mechanism and its reliance on momentum-based tech-
niques. These attributes contribute to expediting the neural net-
work’s learning process and enhancing its convergence toward
the optimal parameter configuration that minimizes the cost or loss
function. Furthermore, it is imperative to underscore the inclusion
of the constant λ (AHOR), which assumes significance within the
context of the AHOR method when calculating cosine similarity.
The total count of layers within the model, comprising core com-
ponents such as CNN or dense layers, is quantified at 79. Lastly, it
is imperative to mention that the training regimen extends up to 50
epochs. This prolonged training duration is adopted to facilitate
an in-depth analysis of performance metrics and trends, including
the behavior of the intersection over union (IoU) score and the
dynamics of the loss function throughout the training process.

Further, this delves into the parameter distribution of our pro-
posed model, CHM. Table 3 provides a comprehensive overview
of how these parameters are distributed across different modules.

Table 2. Hyperparameters initialization

This information holds significant value for two primary reasons.
First, it enables us to evaluate the overall complexity of the model.
Second, it illuminates the memory requirements of each module,
which is pivotal for future research endeavors aimed at optimizing
parameter usage and enhancing efficiency. Following this, we
evaluated the performance of the CHM segmentation module using
the data set prepared earlier, as outlined in the Data Acquisition and
Preprocessing Section. This evaluation included a comparison with
other autoencoder models, such as UNet. Finally, we concluded our
analysis with a comprehensive comparison between the CHM seg-
mentation module and state-of-the-art models presented in recent
research literature.

CHM Segmentation Module Performance Analysis

To provide a clearer understanding, we include visualizations of its
outcomes and associated metrics throughout the training process. In
the accompanying Fig. 10, every third row features real images,
while the second row contains ground truth annotations and model
predictions for enhanced clarity.

The comprehensive performance metrics during the training
process are depicted in Fig. 11. This figure provides insights into
the evolution of loss, accuracy, and recall as they are assessed
across epochs.

Fig. 11 provides a graphical representation of model perfor-
mance, offering a comprehensive overview of critical evaluation
metrics, including loss, accuracy, and recall. This visual depiction
serves as an invaluable resource for stakeholders seeking to delve
into the intricate details of the model’s behavior and effectiveness.
Through this graphical presentation in Fig. 12, one can discern
trends and nuances that may not be immediately evident in raw
numerical data, thereby enabling a more nuanced understanding
of the model’s performance dynamics. This visualization encapsu-
lates a multidimensional assessment, affording viewers a sophisti-
cated insight into the model’s performance across various facets. As
such, it serves as a pivotal tool for researchers, practitioners, and
decision makers, facilitating data-driven decision making processes
and fostering a deeper understanding of the model’s strengths and
areas for improvement. The inclusion of loss, accuracy, and recall
metrics in a single visual representation elevates the comprehen-
siveness and accessibility of model performance assessment,
underscoring the commitment to precision and excellence in the
field of machine learning and data analysis.

These figures offer compelling evidence for the system’s
potential to manage crack issues with exceptional precision and
efficiency. To assess the segmentation performance of the CHM

Batch size
Learning rate
Optimizer
No. of layers
λ (AHOR)
Epochs

Hyperparameters initialization: CHM segmentation module
16
0.001
Adam
79
1 × 10−8
50

Hyperparameter initialization: CHM width estimation module
16
0.001
Adam
79
1 × 10−8
50

Table 3. Overall parameters of the CHM segmentation module

Module
Prediction module
Refinement module
AHOR
MVF
Total

Trainable parameters
22,837,861
482,691
0
35,184
23,355,736
Non-trainable parameters
19,456
1,152
0
0
20,608
Overall parameters
22,857,317
483,843
0
35,184
23,376,344

© ASCE
04025009-14
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 014: ROTATED_TEXT]

### Detected grid for Table 2

| Batch size | Learning rate | Optimizer No. of layers | λ (AHOR) | Epochs |
| --- | --- | --- | --- | --- |
| 16 | 0.001 | Hyperparameters initialization: CHM segmentation module<br>Adam 79 | 1 × 10−8 | 50 |
|  |  | Hyperparameter initialization: CHM width estimation module |  |  |
| 16 | 0.001 | Adam 79 | 1 × 10−8 | 50 |

### Detected grid for Table 3

| Module | Prediction module | Refinement module | AHOR | MVF | Total |
| --- | --- | --- | --- | --- | --- |
| Trainable parameters<br>Non-trainable parameters<br>Overall parameters | 22,837,861<br>19,456<br>22,857,317 | 482,691<br>1,152<br>483,843 | 0<br>0<br>0 | 35,184<br>0<br>35,184 | 23,355,736<br>20,608<br>23,376,344 |

## PDF Page 015

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 10. Prediction and working of CHM segmentation module.

© ASCE
04025009-15
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 015: ROTATED_TEXT]

## PDF Page 016

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 11. Performance metrics.

Fig. 13. IoU curve for the CHM’s segmentation module.

system, the IoU curve offers a clear measure of accuracy by com-
paring predicted and actual crack regions. The IoU metric high-
lights the model’s precision, which is crucial for reliable crack
detection. As seen in Fig. 13, the IoU consistently improves over
50 epochs, with an uncertainty range indicating stable predictions.
This demonstrates the CHM system’s strong potential for efficient
and accurate crack management in infrastructure monitoring.

Comparative Analysis with Different Autoencoders

This section delves into a comparison of various autoencoder ar-
chitectures, including convolutional autoencoders (CAEs), varia-
tional autoencoders (VAEs), and UNet autoencoders. To ensure

Fig. 12. Model performance analysis.

© ASCE
04025009-16
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 016: ROTATED_TEXT]

## PDF Page 017

```text
a fair and informative analysis, all models will be evaluated under
identical experimental conditions with consistent hyperparameter
settings.

Convolutional Autoencoder

First, we examine CAEs. Designed for unsupervised feature learn-
ing and data compression, CAEs cleverly merge the principles of
CNNs with traditional autoencoders. In a CAE, the encoder lever-
ages convolutional layers to progressively shrink the input image’s
size while simultaneously extracting valuable features. This com-
pressed representation then serves as input for the decoder, revers-
ing the process by upsampling the information to reconstruct the
original image. CAEs find particular applications in image-related
tasks such as denoising, super-resolution, and feature extraction.
Their strength lies in handling complex visual data, making them
a cornerstone of computer vision where the ability to capture com-
pact representations of intricate visual information is crucial.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Variational Autoencoder

Next, we explore VAEs, a significant advancement in generative
modeling that extends the conventional autoencoder concept with
probabilistic elements. VAEs surpass the limitations of traditional
autoencoders by not only employing deterministic encoding and
decoding but also by elegantly modeling the distribution of latent
variables. This empowers VAEs to generate entirely new data in-
stances that faithfully adhere to the statistical properties of the train-
ing data distribution. Within the VAE architecture, the encoder
undertakes the task of mapping input data to a probability distri-
bution in the latent space, typically following a Gaussian distribu-
tion. Subsequently, the decoder samples from this distribution
to craft novel data points. VAEs hold immense value in diverse
domains encompassing generative modeling, data synthesis, and
anomaly detection. They are particularly prominent within the
unsupervised learning arena, lending their power to tasks such
as image generation and style transfer.

UNet Autoencoder

Finally, we shift our focus to UNet Autoencoders, a highly special-
ized variant tailored to excel in image semantic segmentation tasks.
The hallmark feature of a UNet autoencoder is its distinctive
U-shaped architecture that seamlessly integrates an encoder and
decoder while incorporating crucial skip connections. In practice,
the encoder portion systematically reduces the spatial dimensions
of the input image while concurrently extracting features at various
hierarchical levels. In contrast, the decoder progressively expands
these features to generate a semantic segmentation mask. The intrin-
sic incorporation of skip connections empowers the network to
adeptly retain and merge both low-level and high-level features, cul-
minating in a nuanced and precise semantic segmentation capability.
UNet autoencoders have found extensive application in the realm of
medical image analysis, where they excel at precisely delineating
structures of interest, such as organs or tumors, within medical
imagery like MRI or CT scans. Their prowess in managing multiscale
information and preserving spatial intricacies makes them indispen-
sable tools for endeavors demanding image semantic segmentation.

This comprehensive overview of these autoencoder architec-
tures describes a rigorous comparative analysis where the proposed
CHM segmentation module model will be pitted against its
counterparts. This comparative assessment will hinge on key per-
formance metrics, namely, accuracy, recall, and IoU scores. The
ensuing results of this comparison are presented in Table 4 for
further analysis.

Table 4. Comparative analysis with other architectures (Ablation studies)

Accuracy

IoU
(%)

Recall

Inferenced

Model

(%)

(%)

time (s)

UNet
82.03
80.16
79.17
0.026
VAE
78.42
77.28
73.36
0.031
CAE
79.62
78.09
81.10
0.035
CHM (segment)
87.26
80.76
84.51
0.028

Note: Bold value represents the results of our proposed model, which are
more accurate and superior than other state of the art.

The manuscript convincingly demonstrates CHM segmentation
module superiority among the evaluated models. CHM segmenta-
tion module achieves the highest accuracy (87.26%) and recall
(84.51%), showcasing its exceptional ability to identify and retrieve
positive instances accurately. Additionally, it maintains a competi-
tive IoU score (80.76%), indicating its proficiency in precise image
segmentation. These combined results solidify the CHM segmen-
tation module position as the leading model in this evaluation.
Its precision, high accuracy, and exceptional recall make it a com-
pelling choice for image semantic segmentation and classification
tasks requiring such qualities.

In contrast to CHM, Fig. 14 shows the output from other
segmentation models, i.e., UNet, convolutional autoencoder, and
variational autoencoder, where the segmentation appears less re-
fined, with minor discrepancies in crack boundaries. By comparing
these results, it becomes evident that the CHM’s segmentation
module performs with superior accuracy and detail, reinforcing
its ability to manage crack detection with greater precision than
the other models evaluated in this study.

Comparative Analysis with State-of-the-Art Models

This section presents a compelling comparison of the CHM seg-
mentation module against several cutting-edge architectures, all
evaluated using key metrics like accuracy and recall. Notably, the
CHM segmentation module, introduced in 2024, stands out as the
top performer with an impressive accuracy of 87.26% and a robust
recall of 84.51%. This achievement highlights the CHM segmen-
tation module’s effectiveness in accurately classifying and recalling
positive instances, making it a significant contribution to the field.
Even more impressive, the CHM segmentation module consistently
surpasses contemporary models like DANet, DeepLabV3, Deep-
LabV3 +, and UNet (Lee et al. 2023) in both accuracy and recall.
This solidifies its superiority in delivering exceptional classifica-
tion performance, particularly valuable for applications requiring
precision and high recall, such as medical image analysis and
object recognition. The results presented here not only solidify the
CHM segmentation module’s potential for image classification
tasks but also hint at its broader applicability beyond the realm
of computer vision. Comparative analysis is given in Table 5.

Before our work, DeepLab + ResNet held the lead with an F1
score of 0.7238 and mean intersection over union (MIoU) of
0.7712. However, the CHM segmentation module surpasses this
achievement. We employed two established metrics for semantic
segmentation evaluation: F1 score and MIoU. The chosen models—
VGG16, DeepCrack, DeepLab + ResNet, and DAU-Net—were
meticulously selected based on their prominence in research, ensur-
ing a robust evaluation. Remarkably, the CHM segmentation module
outshines all competitors, establishing itself as a leader in semantic
segmentation tasks. By achieving an exceptional F1 score of 82.22
and MIoU of 80.76, the CHM segmentation module not only sets a
new benchmark but also demonstrates its potential as a powerful tool
for complex image analysis and segmentation. These results align

© ASCE
04025009-17
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 017: ROTATED_TEXT]

### Detected grid for Table 4

|  | Accuracy | IoU | Recall | Inferenced |
| --- | --- | --- | --- | --- |
| Model | (%) | (%) | (%) | time (s) |
| UNet | 82.03 | 80.16 | 79.17 | 0.026 |
| VAE<br>CAE | 78.42<br>79.62 | 77.28<br>78.09 | 73.36<br>81.10 | 0.031<br>0.035 |
| CHM (segment) | 87.26 | 80.76 | 84.51 | 0.028 |

## PDF Page 018

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 14. Comparison of crack segmentation results.

Table 5. Comparative analysis with standard architectures on the same
data set

Accuracy

Recall

Inferenced

Name
Year

(%)

(%)

time (s)

DANet
2022
75.7
84
—
DeepLabV3
2022
59.5
81.4
0.033
DeepLabV3+
2022
81.6
85.1
0.472
UNet
2022
68.3
86.2
0.026
CHM (segment)
2024
87.26
84.51
0.028

Note: Bold value represents the performance superiority.

Table 6. Comparative analysis with modern architectures on the same
data set

F1
score
MIoU

Inferenced

Name
Ref.

time (s)

VGG16
Zhang et al. (2021)
0.3009 0.5444
0.300
DeepCrack
Liu et al. (2019)
0.3404 0.5813
0.3404
DeepLab + ResNet
Kulkarni et al. (2023)
0.7238 0.7712
0.7238
DAU-Net
Polovnikov et al. (2021) 0.5495 0.6857
0.5495
CHM (segment)
Our
0.8222 0.8076
0.028

Note: Bold value represents the performance superiority.

perfectly with the CHM segmentation module’s core objective: to
become a pioneering force in advancing semantic segmentation per-
formance and pushing the boundaries of this field. A more detailed
analysis is provided in Table 6.

Moreover, Table 7 presents a comprehensive overview of key
evaluation metrics used in segmentation and width estimation tasks,
offering insight into their formulas, explanations, and practical
utilization. The table includes both segmentation metrics such as
accuracy, recall, F1 score, IoU, and MIoU, alongside error-based
metrics like mean absolute error (MAE), root mean square error
(RMSE), and mean squared error (MSE), which are relevant for
width estimation.

Evaluation of CHM Width Measurement and
Estimation

Through rigorous evaluation, we compare the actual width mea-
surements with the predictions generated by our model. The results

are visualized in Figs. 15–18, providing insightful comparisons and
analyses. To provide a comprehensive evaluation, we analyze key
metrics including loss, MAE, root mean square error (RMSE), and
MSE across both training and testing phases. As shown in Table 8,
while the training phase exhibits relatively low loss and error met-
rics, the testing phase indicates higher values. This discrepancy
underscores the importance of model generalization and highlights
areas for improvement.

The loss metric reflects the discrepancy between the actual and
predicted values, serving as a measure of the model’s performance.
A lower loss value indicates better alignment between the predicted
and ground truth widths. The MAE represents the average magni-
tude of errors in the width predictions. It provides insight into the
overall accuracy of the model’s estimations. Root mean square
error (RMSE) calculates the square root of the average of squared
differences between predicted and actual values. It gives a mea-
sure of the model’s prediction error without direction, offering a
comprehensive assessment of its performance. Lastly, the MSE
measures the average squared differences between predicted and
actual values, providing a more granular understanding of the
model’s performance, especially regarding outliers.

Fig. 15 provides a graphical overview of the performance met-
rics associated with our width estimation module. The metrics in-
clude loss, MAE, root mean square error (RMSE), and MSE across
different phases of our model’s training and testing. By analyzing
these metrics across training and testing phases, we can discern the
model’s ability to generalize to unseen data and identify areas for
potential improvement. This graphical presentation facilitates a
comprehensive evaluation of our width estimation module’s perfor-
mance and serves as a basis for further refinement and optimization
of our framework.

Fig. 16 illustrates the comparison between actual and predicted
width values, offering a clear depiction of the model’s performance
in estimating crack widths. This graphical representation allows us
to discern any discrepancies between the ground truth measure-
ments and the model’s predictions.

Furthermore, Fig. 17 showcases the growth estimation of crack
widths over time. By analyzing the width progression, we gain
valuable insights into the evolution of cracks, aiding in the assess-
ment of structural integrity and maintenance planning.

In Fig. 18, we present the width measurement process, demon-
strating the methodology employed to accurately quantify crack

© ASCE
04025009-18
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 018: ROTATED_TEXT]

### Detected grid for Table 5

| Name | Year | Accuracy<br>(%) | Recall<br>(%) | Inferenced<br>time (s) |
| --- | --- | --- | --- | --- |
| DANet<br>DeepLabV3 | 2022<br>2022 | 75.7<br>59.5 | 84<br>81.4 | —<br>0.033 |
| DeepLabV3+ | 2022 | 81.6 | 85.1 | 0.472 |
| UNet<br>CHM (segment) | 2022<br>2024 | 68.3<br>87.26 | 86.2<br>84.51 | 0.026<br>0.028 |

### Detected grid for Table 6

|  |  | F1 |  | Inferenced |
| --- | --- | --- | --- | --- |
| Name | Ref. | score | MIoU | time (s) |
| VGG16<br>DeepCrack | Zhang et al. (2021)<br>Liu et al. (2019) | 0.3009<br>0.3404 | 0.5444<br>0.5813 | 0.300<br>0.3404 |
| DeepLab + ResNet<br>DAU-Net<br>CHM (segment) | Kulkarni et al. (2023)<br>Polovnikov et al. (2021)<br>Our | 0.7238<br>0.5495<br>0.8222 | 0.7712<br>0.6857<br>0.8076 | 0.7238<br>0.5495<br>0.028 |

## PDF Page 019

```text
Table 7. Evaluation metrics for segmentation and width estimation

Metric
Formulas
Metric
Formulas

Accuracy
Accuracy ¼
TP þ TN
TP þ TN þ FP þ FN
Proportion of correctly predicted instances.
Segmentation estimation

Recall
Recall ¼
TP
TP þ FN
Proportion of actual positives correctly identified.
Segmentation estimation

F1 score
F1 ¼ 2 Precision �Recall

Precision þ Recall
Harmonic mean of precision and recall.
Segmentation estimation

IoU
IoU ¼
TP
TP þ FP þ FN
Ratio of the intersection to the union of predicted
and actual areas.

X
n

MIoU
MIoU ¼ 1

Segmentation estimation

IoUi
Average IoU across all classes.
Segmentation estimation

n

i¼1

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

X
n

MAE
MAE ¼ 1

jxi −xj
Average of absolute differences between predicted
and actual values.

n

i¼1

ðyi −ˆyiÞ2
s

ﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃ
1
n

X
n

Width estimation

Square root of the average squared differences
between predicted and actual values.

Root mean square
error (RMSE)

RMSE ¼

i¼1

X
n

MSE
MSE ¼ 1

Width estimation

ðyi −ˆyiÞ2
Average of squared differences between predicted
and actual values.

n

i¼1

Width estimation

Fig. 15. Graphical presentation.

widths using our framework. This visual depiction enhances the
understanding of our approach and underscores the robustness of
our width estimation module. Through these visualizations and
metrics, we aim to convey the efficacy and performance of our
width estimation module within the broader context of our multi-
tasking framework for crack analysis. These results not only val-
idate the effectiveness of our approach but also lay the foundation

for future enhancements and advancements in SHM and mainte-
nance practices.

Future Work

This paper opens doors for promising future research in crack
semantic segmentation for civil infrastructure. One path forward

© ASCE
04025009-19
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 019: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 019: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 019: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 7

| Metric | Formulas | Metric | Formulas |
| --- | --- | --- | --- |
| Accuracy | TP þ TN<br>Accuracy ¼<br>TP þ TN þ FP þ FN | Proportion of correctly predicted instances. | Segmentation estimation |
| Recall | TP<br>Recall ¼<br>TP þ FN | Proportion of actual positives correctly identified. | Segmentation estimation |
| F1 score | Precision  Recall<br>F1 ¼ 2<br>Precision þ Recall | Harmonic mean of precision and recall. | Segmentation estimation |
| IoU | TP<br>IoU ¼<br>TP þ FP þ FN | Ratio of the intersection to the union of predicted<br>and actual areas. | Segmentation estimation |
| MIoU | 1Xn<br>MIoU ¼ IoU<br>n i<br>i¼1 | Average IoU across all classes. | Segmentation estimation |
| MAE<br>Root mean square<br>error (RMSE) | 1Xn<br>MAE ¼ jx −xj<br>n i<br>si¼ffi1ffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffi<br>1Xn<br>RMSE ¼ ðy −yˆ iÞ2<br>n i<br>i¼1 | Average of absolute differences between predicted<br>and actual values.<br>Square root of the average squared differences<br>between predicted and actual values. | Width estimation<br>Width estimation |
| MSE | 1Xn<br>MSE ¼ ðy −yˆ iÞ2<br>n i<br>i¼1 | Average of squared differences between predicted<br>and actual values. | Width estimation |

## PDF Page 020

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 16. Actual versus predicted width comparison.

Fig. 17. Width growth estimation.

© ASCE
04025009-20
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 020: ROTATED_TEXT]

## PDF Page 021

```text
 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Fig. 18. Width measurement.

Table 8. Comprehensive evaluation of the width estimation module

Phase
Loss
MAE
RMSE
MSE

Training
26.0981
3.2031
4.5795
26.0981
Testing
527.6441
13.4411
19.7646
527.6441

involves integrating data from additional sources beyond traditional
imaging. Infrared, thermal imaging, LiDAR sensors, and acoustic
sensors could offer a more comprehensive view of structural health,
potentially leading to not only more accurate crack detection but
also the ability to capture subsurface anomalies. Another area of
exploration lies in refining real-time monitoring capabilities. This
necessitates developing efficient algorithms and hardware solutions
that expedite data processing and facilitate timely repairs for de-
tected cracks. Achieving advanced real-time monitoring is crucial
for preventing potential structural failures, especially in critical in-
frastructure systems. Beyond crack detection, researchers might ex-
plore extending this technology to encompass the detection and
classification of various other structural defects, such as corrosion,
delamination, voids, and other integrity risks. Such a comprehen-
sive approach to defect identification would significantly bolster
the overall safety and maintenance of civil infrastructure. Overall,
this paper represents a significant milestone in crack semantic

segmentation, with implications extending to broader applications
in SHM. As researchers continue to push the boundaries of knowl-
edge and technology, the future holds the promise of even more
sophisticated and comprehensive methods for safeguarding critical
infrastructure systems, ensuring their longevity and safety in an
ever-more complex world.

Conclusion

This paper introduces CHM, a pioneering deep learning framework
that marks a significant advancement in crack semantic segmenta-
tion, width estimation, and crack propagation modeling for civil
infrastructure management. CHM addresses three critical tasks:
highly accurate crack segmentation with precise boundary identi-
fication, detailed crack width estimation for accurate damage as-
sessment, and future crack growth prediction using models like
Paris’ law. The innovative deep learning modules of CHM include
the MVF module, integrating diverse data sources to enhance crack
detection robustness against real-world variations. The AHOR
module refines crack boundaries to prevent detail loss during
processing. Additionally, a vision transformer estimates crack
width with high precision, and Paris’ law integration predicts crack
growth over time, aiding long-term structural health evaluation.

© ASCE
04025009-21
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 021: ROTATED_TEXT]

### Detected grid for Table 8

| Phase | Loss | MAE | RMSE | MSE |
| --- | --- | --- | --- | --- |
| Training<br>Testing | 26.0981<br>527.6441 | 3.2031<br>13.4411 | 4.5795<br>19.7646 | 26.0981<br>527.6441 |

## PDF Page 022

```text
This comprehensive approach, powered by deep learning, enables
proactive infrastructure management by overcoming the critical
limitations of existing models.

The exceptional performance metrics of the CHM segmentation
module validate its effectiveness. With an accuracy rate of 87.26%,
an IoU score of 80.76%, and a recall rate of 84.51%, the CHM
segmentation module surpasses current state-of-the-art models.
Beyond its performance, the CHM segmentation module has
significant practical implications for civil engineering and infra-
structure management. It highlights the transformative role of
automation in infrastructure maintenance by enabling:
•
Improved generalizability and boundary preservation, leading to
more accurate and reliable crack segmentation, width estima-
tion, and growth modeling.
•
Real-time crack detection for immediate assessments and faster
responses, enhancing infrastructure safety.
•
Cost-effective automation of the preprocessing process com-
pared to traditional manual data annotation for CHM.
•
Resource optimization by enabling personnel to focus on
critical repairs and interventions, reducing time and resource
requirements.
This research extends beyond academic contribution, paving the
way for future advancements in:
•
Integration of additional data sources to expand structural health
assessments.
•
Refinement of real-time monitoring algorithms and hardware
for more efficient crack detection and repairs.
•
Expansion of defect detection to encompass a broader range of
structural defects, bolstering overall infrastructure safety.
CHM exemplifies the potential of deep learning for infrastruc-
ture health monitoring. By surpassing limitations and achieving
superior performance, this research contributes to a future of
safer, more efficient, and cost-effective infrastructure management
practices. The crack width growth estimation module in CHM
demonstrates promising results, but future validation on real-
world data sets is essential to confirm its accuracy and reliability.
By conducting rigorous validation studies, we can further refine
the model and ensure its effectiveness in practical applications
for SHM.

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

Data Availability Statement

Some or all data, models, or code that support the findings of this
study are available from the corresponding author upon reasonable
request.

Acknowledgments

The research is supported by the National Natural Science Founda-
tion of China (No. 52178442).

References

Adhikari, R. S., O. Moselhi, and A. Bagchi. 2014. “Image-based retrieval

of concrete crack properties for bridge inspection.” Autom. Constr.
39 (Apr): 180–194. https://doi.org/10.1016/j.autcon.2013.06.011.
Ai, D., G. Jiang, S. Lam, P. He, and C. Li. 2023. “Computer vision frame-

work for crack detection of civil infrastructure—A review.” Eng. Appl.
Artif. Intell. 117 (Jan): 105478. https://doi.org/10.1016/j.engappai.2022
.105478.
Asjodi, A. H., M. J. Daeizadeh, M. Hamidia, and K. M. Dolatshahi. 2021.

“Arc Length method for extracting crack pattern characteristics.” Struct.
Control Health Monit. 28 (1): 1–14. https://doi.org/10.1002/stc.2653.

Azimi, M., A. D. Eslamlou, and G. Pekcan. 2020. “Data-driven structural

health monitoring and damage detection through deep learning: State-
of-the-art review.” Sensors 20 (10): 2778. https://doi.org/10.3390
/s20102778.
Bang, S., S. Park, H. Kim, and H. Kim. 2019. “Encoder–decoder network

for pixel-level road crack detection in black-box images.” Comput.-
Aided Civ. Infrastruct. Eng. 34 (8): 713–727. https://doi.org/10.1111
/mice.12440.
Bayar, G., and T. Bilir. 2019. “A novel study for the estimation of

crack propagation in concrete using machine learning algorithms.”
Constr. Build. Mater. 215 (Aug): 670–685. https://doi.org/10.1016/j
.conbuildmat.2019.04.227.
Breysse, D. 2010. “Deterioration processes in reinforced concrete: An over-

view.” In Non-destructive evaluation of reinforced concrete structures:
Deterioration processes and standard test methods, 28–56. Amsterdam,
Netherlands: Elsevier. https://doi.org/10.1533/9781845699536.1.28.
Bringsjord, S., and K. Arkoudas. 2007. The philosophical foundations of

artificial intelligence, 1–27. Troy, NY: Rensselaer Polytechnic Institute.
Cha, Y. J., W. Choi, and O. Büyüköztürk. 2017. “Deep learning-

based crack damage detection using convolutional neural networks.”
Comput.-Aided Civ. Infrastruct. Eng. 32 (5): 361–378. https://doi.org
/10.1111/mice.12263.
Chen, L., H. Zhu, J. Li, C. Liang, Z. Zhang, and Y. Wang. 2024. “Crack

detection via hierarchical multiscale feature learning and densely con-
nected conditional random field.” ASCE-ASME J. Risk Uncertainty
Eng. Syst. Part A: Civ. Eng. 10 (1): 04023043. https://doi.org/10.1061
/ajrua6.rueng-1102.
Chen, L. C., G. Papandreou, I. Kokkinos, K. Murphy, and A. L. Yuille.

2018. “DeepLab: Semantic image segmentation with deep convolu-
tional nets, atrous convolution, and fully connected CRFs.” IEEE Trans.
Pattern Anal. Mach. Intell. 40 (4): 834–848. https://doi.org/10.1109
/TPAMI.2017.2699184.
Chow, J. K., Z. Su, J. Wu, P. S. Tan, X. Mao, and Y. H. Wang. 2020.

“Anomaly detection of defects on concrete structures with the convolu-
tional autoencoder.” Adv. Eng. Inf. 45 (Aug): 101105. https://doi.org/10
.1016/j.aei.2020.101105.
Djenouri, Y., A. Belhadi, E. H. Houssein, G. Srivastava, and J. C. W. Lin.

2023. “Intelligent graph convolutional neural network for road crack
detection.” IEEE Trans. Intell. Transp. Syst. 24 (8): 8475–8482.
https://doi.org/10.1109/TITS.2022.3215538.
Dow, H., M. Perry, J. McAlorum, S. Pennada, and G. Dobie. 2023.

“Skeleton-based noise removal algorithm for binary concrete crack im-
age segmentation.” Autom. Constr. 151 (Jul): 104867. https://doi.org/10
.1016/j.autcon.2023.104867.
El Hakea, A. H., and M. W. Fakhr. 2023. “Recent computer vision applica-

tions for pavement distress and condition assessment.” Autom. Constr.
146 (Feb): 104664. https://doi.org/10.1016/j.autcon.2022.104664.
Elmorsy, M., and S. Mourad. 2018. “AI-based automatic concrete crack

detection using deep convolution neural networks.” Doctoral disserta-
tion, Faculty of Engineering, Cairo Univ.
Fan, R., M. J. Bocus, Y. Zhu, J. Jiao, L. Wang, F. Ma, S. Cheng, and M. Liu.

2019. “Road crack detection using deep convolutional neural network
and adaptive thresholding.” In Proc., IEEE Intelligent Vehicles Sympo-
sium, 474–479. New York: IEEE. https://doi.org/10.1109/IVS.2019
.8814000.
Fei, Y., K. C. P. Wang, A. Zhang, C. Chen, J. Q. Li, Y. Liu, G. Yang, and B.

Li. 2020. “Pixel-level cracking detection on 3D asphalt pavement im-
ages through deep-learning—Based CrackNet-V.” IEEE Trans. Intell.
Transp. Syst. 21 (1): 273–284. https://doi.org/10.1109/TITS.2019
.2891167.
Ghadimzadeh Alamdari, A., and A. Ebrahimkhanlou. 2024. “A multi-scale

robotic approach for precise crack measurement in concrete structures.”
Autom. Constr. 158 (Feb): 105215. https://doi.org/10.1016/j.autcon
.2023.105215.
Hayes, K., and A. Rajput. 2022. “NDE 4.0: Image and sound recognition.”

In Handbook of nondestructive evaluation 4.0, 403–422. Cham,
Switzerland: Springer. https://doi.org/10.1007/978-3-030-73206-6_26.
Hu, W., et al. 2024. “Hybrid pixel-level crack segmentation for ballastless

track slab using digital twin model and weakly supervised style

© ASCE
04025009-22
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 022: ROTATED_TEXT]

## PDF Page 023

```text
transfer.” Struct. Control Health Monit. 2024 (1): 8846470. https://doi
.org/10.1155/2024/8846470.
Huyan, J., W. Li, S. Tighe, Z. Xu, and J. Zhai. 2020. “CrackU-net: A novel

deep convolutional neural network for pixelwise pavement crack detec-
tion.” Struct. Control Health Monit. 27 (8): 1–19. https://doi.org/10
.1002/stc.2551.
Kaggle. 2018. “Crack segmentation dataset.” Accessed November 6, 2018.

https://www.kaggle.com/datasets/lakshaymiddha/crack-segmentation
-dataset.
Kang, D. H., and Y. J. Cha. 2022. “Efficient attention-based deep encoder

and decoder for automatic crack segmentation.” Struct. Health Monit.
21 (5): 2190–2205. https://doi.org/10.1177/14759217211053776.
Khalid, S., J. Song, M. M. Azad, M. U. Elahi, J. Lee, S.-H. Jo, and

H. S. Kim. 2023. “A comprehensive review of emerging trends in
aircraft structural prognostics and health management.” Mathematics
11 (18): 3837. https://doi.org/10.3390/math11183837.
Kheradmandi, N., and V. Mehranfar. 2022. “A critical review and compar-

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

ative study on image segmentation-based techniques for pavement
crack detection.” Constr. Build. Mater. 321 (Feb): 126162. https://doi
.org/10.1016/j.conbuildmat.2021.126162.
Kim, Y. Y., J. M. Kim, J. W. Bang, and S. J. Kwon. 2014. “Effect of

cover depth, w/c ratio, and crack width on half cell potential in cracked
concrete exposed to salt sprayed condition.” Constr. Build. Mater.
54 (Mar): 636–645. https://doi.org/10.1016/j.conbuildmat.2014.01.009.
Koch, C., K. Georgieva, V. Kasireddy, B. Akinci, and P. Fieguth. 2015. “A

review on computer vision based defect detection and condition assess-
ment of concrete and asphalt civil infrastructure.” Adv. Eng. Inf. 29 (2):
196–210. https://doi.org/10.1016/j.aei.2015.01.008.
Kulkarni, S., S. Singh, D. Balakrishnan, S. Sharma, S. Devunuri, and S. C. R.

Korlapati. 2023. “CrackSeg9k: A collection and benchmark for crack
segmentation datasets and frameworks.” In Vol. 13807 of Proc., Com-
puter Vision—ECCV 2022 Workshops. ECCV 2022. Lecture Notes in
Computer Science, 179–195. Cham, Switzerland: Springer. https://doi
.org/10.1007/978-3-031-25082-8_12.
Lee, T., J. H. Kim, S. J. Lee, S. K. Ryu, and B. C. Joo. 2023. “Improve-

ment of concrete crack segmentation performance using stacking en-
semble learning.” Appl. Sci. 13 (4): 2367. https://doi.org/10.3390
/app13042367.
Li, S., and X. Zhao. 2020. “Automatic crack detection and measurement of

concrete structure using convolutional encoder-decoder network.” IEEE
Access 8 (Jul): 134602–134618. https://doi.org/10.1109/ACCESS.2020
.3011106.
Li, Z., Y. Miao, M. E. Torbaghan, H. Zhang, and J. Zhang. 2024.

“Semi-automatic crack width measurement using an OrthoBoundary
algorithm.” Autom. Constr. 158 (Feb): 105251. https://doi.org/10.1016
/j.autcon.2023.105251.
Liu, Y., J. Yao, X. Lu, R. Xie, and L. Li. 2019. “DeepCrack: A deep

hierarchical feature learning architecture for crack segmentation.” Neu-
rocomputing 338 (Apr): 139–153. https://doi.org/10.1016/j.neucom
.2019.01.036.
Liu, Z., and Y. Kleiner. 2013. “State of the art review of inspection tech-

nologies for condition assessment of water pipes.” Measurement 46 (1):
1–15. https://doi.org/10.1016/j.measurement.2012.05.032.
Luhar, S., D. Nicolaides, and I. Luhar. 2021. “Fire resistance behaviour of

geopolymer concrete: An overview.” Buildings 11 (3): 1–30. https://doi
.org/10.3390/buildings11030082.
Mukrimaa, S. S., N. Nurdyansyah, E. F. Fahyuni, A. Yulia Citra, N. D.

Schulz, D. Nasagh, T. Taniredja, E. M. Faridli, and S. Harmianto.
2016. Construction planning, equipment, and methods. 9th ed. New
York: McGraw Hill.
Omar, T., and M. L. Nehdi. 2018. “Condition assessment of reinforced con-

crete bridges: Current practice and research challenges.” Infrastructures
3 (3): 1–23. https://doi.org/10.3390/infrastructures3030036.
Polovnikov, V., D. Alekseev, I. Vinogradov, and G. V. Lashkia. 2021.

“DAUNet: Deep augmented neural network for pavement crack seg-
mentation.” IEEE Access 9 (Sep): 125714–125723. https://doi.org/10
.1109/ACCESS.2021.3111223.
Qiu, S., Q. Zaheer, H. Ehsan, S. M. A. Hassan Shah, C. Ai, J. Wang, and

A. A. Zheng. 2024. “Multimodal fusion network for crack segmentation
with modified U-net and transfer learning—Based MobileNetV2.”

J. Infrastruct. Syst. 30 (4): 1–12. https://doi.org/10.1061/JITSE4
.ISENG-2499.
Qu, F., N. Dang, B. Furht, and M. Nojoumian. 2024. “Comprehensive

study of driver behavior monitoring systems using computer vision and
machine learning techniques.” J. Big Data 11 (1): 32. https://doi.org/10
.1186/s40537-024-00890-0.
Ruocci, G., C. Rospars, G. Moreau, P. Bisch, S. Erlicher, A. Delaplace, and

J. M. Henault. 2016. “Digital image correlation and noise-filtering ap-
proach for the cracking assessment of massive reinforced concrete
structures.” Strain 52 (6): 503–521. https://doi.org/10.1111/str.12192.
Sarfarazi, V., and H. Haeri. 2016. “A review of experimental and numerical

investigations about crack propagation.” Comput. Concr. 18 (2): 235–
266. https://doi.org/10.12989/cac.2016.18.2.235.
Schwarzer, M., et al. 2019. “Learning to fail: Predicting fracture evolution

in brittle material models using recurrent graph convolutional neural
networks.” Comput. Mater. Sci. 162 (May): 322–332. https://doi.org/10
.1016/j.commatsci.2019.02.046.
Shah, S. M. A. H., M. Q. Khan, Y. Y. Ghadi, S. U. Jan, O. Mzoughi, and M.

Hamdi. 2023. “A hybrid neuro-fuzzy approach for heterogeneous patch
encoding in ViTs using contrastive embeddings and deep knowledge
dispersion.” IEEE Access 11 (Aug): 83171–83186. https://doi.org/10
.1109/ACCESS.2023.3302253.
Song, X., W. Wang, Y. Deng, Y. Su, F. Jia, Q. Zaheer, and X. Long. 2024.

“Data-driven modeling for residual velocity of projectile penetrating re-
inforced concrete slabs.” Eng. Struct. 306 (May): 117761. https://doi
.org/10.1016/j.engstruct.2024.117761.
Spencer, B. F., V. Hoskere, and Y. Narazaki. 2019. “Advances in computer

vision-based civil infrastructure inspection and monitoring.” Engineer-
ing 5 (2): 199–222. https://doi.org/10.1016/j.eng.2018.11.030.
Sun, Z., T. Chen, X. Meng, Y. Bao, L. Hu, and R. Zhao. 2023. “A critical

review for trustworthy and explainable structural health monitoring and
risk prognosis of bridges with human-in-the-loop.” Sustainability
15 (8): 6389. https://doi.org/10.3390/su15086389.
Thieme, A., D. Belgrave, and G. Doherty. 2020. “Machine learning in

mental health: A systematic review of the HCI literature to support
the development of effective and implementable ML systems.” ACM
Trans. Comput.-Hum. Interact. 27 (5): 1–53. https://doi.org/10.1145
/3398069.
Wang, M., and J. C. P. Cheng. 2020. “A unified convolutional neural

network integrated with conditional random field for pipe defect seg-
mentation.” Comput.-Aided Civ. Infrastruct. Eng. 35 (2): 162–177.
https://doi.org/10.1111/mice.12481.
Wang, W., D. Cui, C. Ai, Q. Zaheer, J. Wang, S. Qiu, F. Li, and J. Xiong.

2023a. “Target-free recognition of cable vibration in complex back-
grounds based on computer vision.” Mech. Syst. Signal Process.
197 (Aug): 110392. https://doi.org/10.1016/j.ymssp.2023.110392.
Wang, W., C. Su, G. Han, and H. Zhang. 2023b. “A lightweight crack

segmentation network based on knowledge distillation.” J. Build.
Eng. 76 (Oct): 107200. https://doi.org/10.1016/j.jobe.2023.107200.
Wang, W., Q. Zaheer, S. Qiu, W. Wang, C. Ai, J. Wang, S. Wang, and W.

Hu. 2024a. “Digital twins in design and construction.” In Digital twin
technologies in transportation infrastructure management. Singapore:
Springer. https://doi.org/10.1007/978-981-99-5804-7_5.
Wang, W., Q. Zaheer, S. Qiu, W. Wang, C. Ai, J. Wang, S. Wang, and

W. Hu. 2024b. “Digital twins in operation and maintenance (O&P).”
In Digital twin technologies in transportation infrastructure manage-
ment, 179–203. Singapore: Springer. https://doi.org/10.1007/978-981
-99-5804-7_6.
Wang, W., Q. Zaheer, S. Qiu, W. Wang, C. Ai, J. Wang, S. Wang, and W.

Hu. 2024c. “Digital twins technologies.” In Digital twin technologies in
transportation infrastructure management. Singapore: Springer. https://
doi.org/10.1007/978-981-99-5804-7_2.
Wang, W., Q. Zaheer, S. Qiu, W. Wang, C. Ai, J. Wang, S. Wang, and

W. Hu. 2024d. “Future digital twin in infrastructure management.”
In Digital twin technologies in transportation infrastructure manage-
ment, 205–222. Singapore: Springer. https://doi.org/10.1007/978-981
-99-5804-7_7.
Wang, W., Q. Zaheer, S. Qiu, W. Wang, C. Ai, J. Wang, S. Wang, and W.

Hu. 2024e. “Transportation infrastructure management.” In Digital twin

© ASCE
04025009-23
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 023: ROTATED_TEXT]

## PDF Page 024

```text
technologies in transportation infrastructure management. Singapore:
Springer. https://doi.org/10.1007/978-981-99-5804-7_3.
Wang, W., A. Zhang, K. C. P. Wang, A. F. Braham, and S. Qiu. 2018.

“Pavement crack width measurement based on Laplace’s equation for
continuity and unambiguity.” Comput.-Aided Civ. Infrastruct. Eng.
33 (2): 110–123. https://doi.org/10.1111/mice.12319.
Yang, G., K. Liu, J. Zhang, B. Zhao, Z. Zhao, X. Chen, and B. M. Chen.

2022. “Datasets and processing methods for boosting visual inspection of
civil infrastructure: A comprehensive review and algorithm comparison
for crack classification, segmentation, and detection.” Constr. Build.
Mater. 356 (Nov): 129226. https://doi.org/10.1016/j.conbuildmat.2022
.129226.
Yang, K., Y. Cao, Y. Zhang, S. Fan, M. Tang, D. Aberg, B. Sadigh, and F.

Zhou. 2021. “Self-supervised learning and prediction of microstructure
evolution with convolutional recurrent neural networks.” Patterns 2 (5):
100243. https://doi.org/10.1016/j.patter.2021.100243.
Ye, X. W., T. Jin, and C. B. Yun. 2019. “A review on deep learning-based

 Downloaded from ascelibrary.org by Central South University on 04/23/25. Copyright ASCE. For personal use only; all rights reserved. 

structural health monitoring of civil infrastructures.” Smart Struct. Syst.
24 (5): 567–585. https://doi.org/10.12989/sss.2019.24.5.567.
Zaheer, Q., M. M. Manzoor, and M. J. Ahamad. 2023. “A review on devel-

oping optimization techniques in civil engineering.” Eng. Comput.
40 (2): 348–377. https://doi.org/10.1108/EC-01-2022-0034.

Zaheer, Q., T. Yonggang, and F. Qamar. 2022. “Literature review of bridge

structure’s optimization and it’s development over time.” Int. J. Simul.
Multi. Des. Optim. 13 (Jan): 5. https://doi.org/10.1051/smdo/2021039.
Zareie, S., A. S. Issa, R. J. Seethaler, and A. Zabihollah. 2020. “Recent

advances in the applications of shape memory alloys in civil infrastruc-
tures: A review.” Structures 27 (Oct): 1535–1550. https://doi.org/10
.1016/j.istruc.2020.05.058.
Zhang, J., X. Yang, W. Wang, J. Guan, L. Ding, and V. C. S. Lee. 2023.

“Automated guided vehicles and autonomous mobile robots for recog-
nition and tracking in civil engineering.” Autom. Constr. 146 (Feb):
104699. https://doi.org/10.1016/j.autcon.2022.104699.
Zhang, L., J. Shen, and B. Zhu. 2021. “A research on an improved Unet-

based concrete crack detection algorithm.” Struct. Health Monit. 20 (4):
1864–1879. https://doi.org/10.1177/1475921720940068.
Zhang, S., Y. Yang, C. Chen, X. Zhang, Q. Leng, and X. Zhao. 2024. “Deep

learning-based multimodal emotion recognition from audio, visual, and
text modalities: A systematic review of recent advancements and future
prospects.” Expert Syst. Appl. 237 (Mar): 121692. https://doi.org/10
.1016/j.eswa.2023.121692.
Zhou, H., C. Xu, X. Tang, S. Wang, and Z. Zhang. 2022. “A review

of vision-laser-based civil infrastructure inspection and monitoring.”
Sensors 22 (15): 5882. https://doi.org/10.3390/s22155882.

© ASCE
04025009-24
J. Infrastruct. Syst.

 J. Infrastruct. Syst., 2025, 31(3): 04025009 
```

[EXTRACTION_LIMITATION: physical PDF page 024: ROTATED_TEXT]
