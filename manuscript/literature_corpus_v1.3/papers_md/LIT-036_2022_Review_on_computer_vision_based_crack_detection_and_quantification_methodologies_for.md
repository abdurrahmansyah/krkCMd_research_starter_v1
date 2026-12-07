---
paper_id: "LIT-036"
original_filename: "2022 Review on computer vision-based crack detection and quantification methodologies for civil structures.pdf"
original_relative_path: "papers/2022 Review on computer vision-based crack detection and quantification methodologies for civil structures.pdf"
original_pdf_sha256: "11d0d9f1cb92bc0e489ef99cde4b74c1615c5d3357eae8998399d46f05c12623"
title: "Review on computer vision-based crack detection and quantification methodologies for civil structures"
authors: "Deng, Jianghua and Singh, Amardeep and Zhou, Yiyi and Lu, Ye and Lee, Vincent Cheng-Siong"
year: 2022
journal_or_conference: "Construction and Building Materials"
doi: "10.1016/j.conbuildmat.2022.129238"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Construction and Building Materials 356 (2022) 129238

Contents lists available at ScienceDirect 

Construction and Building Materials 

journal homepage: www.elsevier.com/locate/conbuildmat 

Review 

Review on computer vision-based crack detection and quantification 
methodologies for civil structures 

Jianghua Deng a, Amardeep Singh a,b, Yiyi Zhou a, Ye Lu c,*, Vincent Cheng-Siong Lee d 

a Department of Structural Engineering, School of Civil Engineering and Architecture, Changzhou Institute of Technology, Changzhou 213032, China 
b Department of Structural Engineering, Tongji University, Shanghai 200092, China 
c Department of Civil Engineering, Monash University, Melbourne, Australia 
d Faculty of Information Technology, Monash University, Melbourne, Australia   

A R T I C L E I N F O  

A B S T R A C T  

Computer vision-based crack analysis for civil infrastructure has become popular to automatically process in­
spection imaging data for crack detection, localisation and quantification. Some literature reviews have been 
conducted, which mostly focus on qualitative damage evaluation or damage segmentation, missing the meth­
odology categorisation for applicability-oriented quantitative crack assessment. To fill the gap, this review 
provides a comprehensive overview of state-of-the-art image-based crack analysis under various conditions in 
both qualitative and quantitative aspects, particularly focusing on image processing and deep learning-based 
methodologies from image-level detection to pixel-level segmentation and quantification. The key challenges 
and research gaps are also discussed as follows, which indicate the importance of future research: (1) developing 
data model methodologies to resolve the difficulties due to the image data deficiency; (2) building a learning- 
based model capable of processing data with complex backgrounds; (3) enhancing the scene generalisation on 
different detection tasks; (4) establishing a lightweight mechanism for real-time crack analysis; (5) constructing 
learning-based systems that comprehend the local and global contexts during crack evaluation; (6) developing a 
semi-supervised mechanism for more information capturing and (7) establishing attention-based models for 
enhanced segmentation performance.   

Keywords: 
Image processing techniques 
Structural health monitoring 
Crack detection and quantification 
Deep learning 
Image segmentation 

1. Introduction 

Civil infrastructures such as bridges are of paramount significance, 
requiring timely maintenance, repair, and rehabilitation. Material 
deterioration or structural changes may result in service outages or 
represent a safety risk to structures. Damages are changes in the effective 
material properties and conditions caused by cracks, spalling, corrosion, 
delamination, voids etc. Concrete bridges, for instance, are susceptible 
to fatigue stress and cyclic loads, which often result in the formation of 
surface cracks, a loss of local stiffness and material discontinuities [1,2]. 
The type, density, width, and length of cracks on the structural surface 
indicate the early deterioration degree and strength capabilities [3]. 
According to the American Association of State Highway and Trans­
portation Officials (AASHTO) regulation, the width and length of the 
crack and the extent of the spalling region are considered criteria for 
structural element examination. For this reason, conducting structural 
health monitoring (SHM)-based condition assessments is vital to track 

* Corresponding author. 
E-mail address: ye.lu@monash.edu (Y. Lu).  

the operating status, assess the condition, and detect damage in various 
structures. For instance, nondestructive testing (e.g. infrared and ther­
mal imaging, ultrasonic testing, laser testing, and radiographic testing) 
can be used to evaluate structural integrity and conditions in civil 
infrastructure [4–6]. In addition, manual visual inspection is still widely 
applied in practice for condition evaluation, which often entails dis­
patching qualified inspectors onsite to identify cracks with physical 
markings, measuring the crack width and length with manual gauges, 
and photographing the defects [7–9]. However, nondestructive tech­
niques for SHM-based assessment are complex and require highly skilled 
individuals to perform, and the accompanying manual visual inspection 
is frequently subjective, inefficient, and unreliable due to inspectors’ 
unreliability in quantitative evaluation [10–12], not to mention the time 
and cost involved. As a result, the majority of research over the last 
decade has focused on developing an automated image-based evaluation 
system capable of performing a precise quantitative analysis of cracks, i. 
e. determining the severity of cracks (e.g. length, width and depth) in 

https://doi.org/10.1016/j.conbuildmat.2022.129238 
Received 29 June 2022; Received in revised form 6 September 2022; Accepted 17 September 2022   

Available online 30 September 2022
0950-0618/© 2022 Elsevier Ltd. All rights reserved.
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
J. Deng et al.                                                                                                                                                                                                                                     

order to assess the earliest signs of degradation and future propagation 
of defects. 

Artificial intelligence (AI) has gained importance in recent years, 
referring to the development of computer systems capable of perceiving 
and processing information. This technique is gaining interest in various 
fields, including decision-making, speech recognition, and visual pro­
cedures for identifying structural surface defects such as cracks [13]. 
Image-based SHM has garnered increased attention with the develop­
ment of low-cost, high-quality imaging sensors and the phenomenal 
improvement of computer vision technology. To overcome the limita­
tions of manual inspection, recognising and comprehending scenarios 
from images using computer vision-based approaches has become a 
critical component of SHM systems for civil infrastructure [14]. One 
major advantage of image-based techniques is that practically all visible 
structural damages are detectable from images. Vision-based SHM can 
leverage inspection image equipment installed on vehicles or unmanned 
aerial vehicles (UAVs) for quick scanning and image-based approaches 
to process large data for automated structural condition assessments 
[15–18]. For example, new generations of computer vision-based tunnel 
detecting devices, such as the mobile robot crack detection systems and 
ROBO-SPECT systems [19,20], have been developed over the past de­
cades. However, the key challenges in image-based crack detection are 
the unpredictable shape and size of cracks and random image in­
terferences such as uneven lighting conditions, shadowing, imperfec­
tions, and spall [10], which will be discussed in more detail in the 
following sections. As a result, it is crucial to evaluate the performance 
of current image-based crack detection algorithms with different envi­
ronmental conditions in civil engineering. 

This study reviews the state-of-the-art computer vision-based appli­
cations for crack detection and quantification used in SHM for civil 
infrastructure. The rest of the paper is organised as follows: Section 2 
contains a previous review of the pertinent literature. Section 3 presents 
the review methodology. Section 4 critically reviews deep learning- 
based crack detection approaches for qualitative analysis. Section 5 
conducts the review of image-based assessments for the quantitative 
evaluation of cracks. Section 6 summarises the key challenges of the 
current image-based crack detection and quantification approaches, and 
the gaps for future research directions to address these challenges are 
discussed. Finally, Section 7 provides the conclusions of this review 
paper. 

2. Previous literature review 

Numerous review articles on computer vision-based SHM for defect 
identification have been published, each focusing on a distinct compo­
nent of damage detection methodologies. For example, Koch et al. [21] 
reviewed vision-based damage detection and assessment for various 
structures, including reinforced concrete bridges, precast concrete tun­
nels, underground concrete pipes, and pavement structures. Various 
damage types were assessed in their review, such as cracking, spalling, 
delamination, etc. However, most vision-based methods for damage 
detection covered in their review were based on traditional handcrafted 
image processing techniques (IPTs), and the latest imaging-based 
methods, such as artificial neural networks (ANNs), were not covered 
in detail. Spencer et al. [22] published a review article discussing recent 
advances in computer vision, machine learning, and structural engi­
neering to assess infrastructure conditions for inspection and monitoring 
applications. IPTs, deep learning-based damage detection and material 
change detection for visible damages were briefly described for the in­
spection applications, while static and dynamic strain and displacement 
measurements for modal analysis were covered for the monitoring 
application. 

Furthermore, Ye et al. [23] conducted a comprehensive study of deep 
learning-based SHM techniques for various civil infrastructures. The 
review paper began by providing a brief history of deep learning-based 
research, application frameworks, and open-source datasets. Numerous 

Construction and Building Materials 356 (2022) 129238

computer vision-based damage detection approaches, such as convolu­
tional neural network (CNN)-based methods, transfer learning and 
generative adversarial network (GAN), were discussed across different 
structures, including bridges, tunnels, highways, railways, concrete 
buildings, steel buildings, and pipes. Azimi et al. [24] published a review 
article on data-driven approaches for SHM and damage detection using 
deep learning. They reviewed deep learning-based, vibration-based, and 
computer vision-based methods for detecting damages and some newly 
developed technologies for SHM, such as methods based on sensors and 
UAVs. Crack detection was explored in detail utilising various vision- 
based techniques, including classic edge detection, CNN-based, region- 
based, and pixel-based methods. Additionally, this review covered other 
non-vision-based techniques, such as vibration-based SHM, the software 
environment, and the database. Dong and Catbas [25] reviewed com­
puter vision-based methodologies applied at the local and global levels, 
highlighting its multiple advantages, such as non-contact, long-distance, 
quick, low cost and labour, and low interference. At the local level, 
image-based detection approaches were emphasised for localised dam­
ages such as crack, spalling, delamination, corrosion, and loose bolt 
identification. On the other hand, global applications for structural 
response and external load estimation were discussed, including 
displacement measurement, structural behaviour analysis, vibration 
serviceability, model updating, damage detection, cable force moni­
toring, load factor estimation, and structural identification using 
input–output data. Additionally, three-dimensional (3D) vision-based 
SHM approaches were explored briefly to highlight the challenges and 
opportunities in the field of civil engineering. 

Previous reviews on vision-based crack analysis were conducted in 
both qualitative and quantitative perspectives [26,27]. For instance, Hu 
et al. [26] presented an imaging-based surface crack analysis for trans­
portation infrastructure in qualitative and quantitative aspects. Five 
types of crack tasks using deep learning-based methods were discussed, 
including image classification, object detection, pixel segmentation, 
quantification and growth prediction aspects. Key opportunities and 
challenges using deep learning-based methods for crack analysis were 
presented in terms of data, network structure and feature extraction. On 
the other hand, Kheradmandi and Mehranfar [27] conducted compre­
hensive research on image segmentation-based algorithms for quanti­
tative pavement crack assessment, focusing on three primary 
approaches: thresholding-based, edge-based, and data-driven methods. 
Their review article presented information for enhanced pavement 
image segmentation tactics by comparing different image segmentation 
algorithms. 

Table 1 summarises the abovementioned review papers published in 
recent years, demonstrating different damage detection advancements 
using computer-vision-based techniques across various structures. Cur­
rent reviews have significantly aided in publicising recent advances in 
computer vision-based SHM. However, numerous critical and unique 
computer vision-based SHM components, particularly for crack detec­
tion and measurement, have not been fully investigated in the previous 
review. Many of these reviews either focused on a broader scope of the 
SHM aspect based on imaging techniques or advanced data-driven and 
model-based approaches. Furthermore, many review papers do not 
emphasise the crack quantification techniques that are crucial in 
achieving the full automation of crack damage detection. In addition, as 
depicted in Fig. 1, most review papers presented in Table 1 covered 
crack detection in four major structures, i.e. concrete, steel, tunnel and 
pavement structures, while not all aspects of crack detection approaches 
were discussed, such as details in IPTs, attention-based crack detection 
approaches and crack measurement techniques. As a result, this paper 
presents a comprehensive review of image-based approaches for crack 
detection and quantification using both traditional IPTs and deep 
learning-based techniques in common civil infrastructure, where chal­
lenges of existing approaches were highlighted and potential gaps for 
future research were discussed. 

2
```

## PDF Page 003

```text
J. Deng et al.                                                                                                                                                                                                                                     

Table 1 
The summary of recently published review papers in the literature.  

Ref. 
Damages in 
various 
structures 

Vision-based 
Methodologies 

Other contents 

Koch et al. [21] 
- Concrete 
cracks 
- Pavement 
cracks 
- Concrete 
spalling 
- Delamination 
- Pipe damage 
- Potholes 

- Threshold-based 
methods 
- Model-based 
methods 
- Pattern-based 
methods 
- Change detection  

Spencer et al. 

- Concrete 
cracks 
- Steel cracks 
- Pavement 
cracks 
- Concrete 
spalling 
- Delamination 
- Steel 
corrosion  

- Heuristic 
extraction 
methods 
- Deep learning- 
based detection 
- Change detection 

- Component 
recognition 
- Static and dynamic 
measurement of 
displacements and 
strains 

[22] 

Ye et al. [23]  
- Concrete 
cracks 
- Steel cracks 
- Pavement 
cracks 
- Tunnel cracks 
- Concrete 
spalling 
- Joint damage 
- Steel 
corrosion 
- Loosened bolt  

- Deep learning- 
based methods 
Image-based 
CNN-based 
- Transfer learning 
- GAN 

- Time-series data (e. 
g. acceleration and 
displacement)  

Azimi et al. [24] 
- Concrete 
cracks 
- Pavement 
cracks 
- Tunnel cracks 

- Edge detection 
- ANN-based 
methods 
- Deep CNNs 
- Region-based 
methods 
- Pixel-based 
methods 

- Vibration-based 
SHM through deep 
learning 
- Component 
recognition 
- Change detection 
- UAV-based SHM 
- Transfer learning 
- Databases 
- Software  

Dong and Catbas 

- Concrete 
cracks 
- Pavement 
cracks 
- Steel cracks 
- Concrete 
spalling 
- Delamination 
- Steel 
corrosion 
- Loosened bolt  

- Patch-based 
detection 
- Pixel-based 
detection 
−
3D 
reconstruction  

- Structural response 
monitoring 
Displacement 
- External load 
estimation 
Human load 
Vehicle load 

[25] 

Hu et al. [26] 
- Concrete 
cracks 
- Steel cracks 
- Pavement 
cracks 
- Tunnel cracks  

- IPT-based 
methods 
- Machine learning 
methods 
Supervised, 
unsupervised and 
semi-supervised 
- Deep learning- 
based methods  
Kheradmandi 

- Pavement 
cracks  

- Rule-driven 
based algorithms 
Edge-based 
Threshold-based 
- Data-driven 
based algorithms 
Deep learning- 
based techniques   

and Mehranfar 
[27] 

Construction and Building Materials 356 (2022) 129238

3. Review methodology 

This review will comprehensively evaluate the present literature and 
synthesise the state-of-the-art technologies available for crack identifi­
cation and quantification via vision-based approaches, as shown in 
Fig. 2. The authors summarise the state-of-the-art practice of computer 
vision-based SHM as a thriving technique. Although crack detection can 
use many image formats captured with various types of equipment, this 
evaluation will focus on photographs captured with consumer-grade 
cameras rather than specialised equipment due to their low-cost and 
widespread availability. The findings presented in this study are based 
on the literature from the online scholarly databases: Google Scholar, 
Web of Science and ScienceDirect. The criteria for the review are as 
follows:  

• The review primarily focuses on image-based approaches for crack 
detection and quantification in various structures, such as concrete, 
steel and pavement structures.  
• The reviewed work focuses on two aspects of the image-based 
methods for crack analysis: (i) deep learning-based methods for 
qualitative crack detection; (ii) traditional IPT-based and deep 
learning-based image segmentation methods for crack quantitative 
evaluation.  
• The sections for crack qualitative evaluation involve image-based 
crack classification, region-based crack localisation, and attention- 
based detection using learning-based approaches. On the other 
hand, the sections for pixel-level crack segmentation and quantifi­
cation include IPT-based crack segmentation (e.g. threshold-based, 
percolation-based, edge-based and image binarisation methods) 
and deep learning-based methods.  
• Research involves supervised and unsupervised crack detection 
methods, with emphasis on the former learning-based technique. 

4. Qualitative crack detection based on deep learning 

Deep learning-based techniques are state-of-the-art breakthroughs in 
research to address the shortcomings of manual visual inspection. Ma­
chine learning algorithms are a potential strategy for accurately 
detecting cracks while adapting to real-world settings [28]. With end-to- 
end frameworks, learning-based techniques may simultaneously iden­
tify various local damages, significantly improving the effectiveness of 
structural condition assessment [29]. This section critically examines 
the application of learning-based algorithms to qualitatively identify 
cracks in various structures, mainly concrete, pavement, and steel 
structures. 

4.1. Image-based crack detection 

Machine learning algorithms are used in cluster or classification 
research to differentiate cracks. Cluster analysis is unique from classi­
fication analysis in that it encompasses a variety of unsupervised 
learning approaches that do not require a prelabelled dataset to train 
prediction models. On the other hand, classification analysis is a 
collection of supervised learning techniques that require a prelabelled 
dataset to train the prediction model. Prelabelled datasets are composed 
of (a) raw image data and (b) labelled ground truth images. In the crack 
classification application, the classification model determines whether 
or not the images contain visible cracks by using a sliding window that 
convolves the entire image to perform an exhaustive search with a 
specified stride. The main differentiation criterium for supervised and 
unsupervised deep learning-based approaches is whether or not the 
input data is required to be prelabelled as ground truth for the algorithm 
training process. The following sections discuss image-based crack 
detection in various structures based on unsupervised and supervised 
approaches. 

3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Ref. | Damages in | Vision-based | Other contents |
| --- | --- | --- | --- |
|  | various<br>structures | Methodologies |  |
| Koch et al. [21] | - Concrete | - Threshold-based |  |
|  | cracks | methods |  |
|  | - Pavement<br>cracks<br>- Concrete | - Model-based<br>methods<br>- Pattern-based |  |
|  | spalling<br>- Delamination | methods<br>- Change detection |  |
|  | - Pipe damage |  |  |
|  | - Potholes |  |  |
| Spencer et al. | - Concrete | - Heuristic | - Component |
| [22] | cracks | extraction | recognition |
|  | - Steel cracks | methods | - Static and dynamic |
|  | - Pavement<br>cracks<br>- Concrete | - Deep learning-<br>based detection<br>- Change detection | measurement of<br>displacements and<br>strains |
|  | spalling<br>- Delamination |  |  |
|  | - Steel |  |  |
|  | corrosion |  |  |
| Ye et al. [23] | - Concrete | - Deep learning- | - Time-series data (e. |
|  | cracks | based methods | g. acceleration and |
|  | - Steel cracks<br>- Pavement<br>cracks<br>- Tunnel cracks | Image-based<br>CNN-based<br>- Transfer learning<br>- GAN | displacement) |
|  | - Concrete |  |  |
|  | spalling |  |  |
|  | - Joint damage |  |  |
|  | - Steel |  |  |
|  | corrosion<br>- Loosened bolt |  |  |
| Azimi et al. [24] | - Concrete | - Edge detection | - Vibration-based |
|  | cracks | - ANN-based | SHM through deep |
|  | - Pavement | methods | learning |
|  | cracks<br>- Tunnel cracks | - Deep CNNs<br>- Region-based | - Component<br>recognition |
|  |  | methods | - Change detection |
|  |  | - Pixel-based | - UAV-based SHM |
|  |  | methods | - Transfer learning<br>- Databases |
|  |  |  | - Software |
| Dong and Catbas | - Concrete | - Patch-based | - Structural response |
| [25] | cracks<br>- Pavement<br>cracks | detection<br>- Pixel-based<br>detection | monitoring<br>Displacement<br>- External load |
|  | - Steel cracks | − 3D | estimation |
|  | - Concrete | reconstruction | Human load |
|  | spalling |  | Vehicle load |
|  | - Delamination |  |  |
|  | - Steel |  |  |
|  | corrosion<br>- Loosened bolt |  |  |
| Hu et al. [26] | - Concrete<br>cracks<br>- Steel cracks<br>- Pavement | - IPT-based<br>methods<br>- Machine learning<br>methods |  |
|  | cracks | Supervised, |  |
|  | - Tunnel cracks | unsupervised and |  |
| Kheradmandi | - Pavement | semi-supervised<br>- Deep learning-<br>based methods<br>- Rule-driven |  |
| and Mehranfar<br>[27] | cracks | based algorithms<br>Edge-based<br>Threshold-based<br>- Data-driven<br>based algorithms<br>Deep learning- |  |
|  |  | based techniques |  |

## PDF Page 004

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 1. Crack detection in different common structures presented in the relevant review papers.  

Fig. 2. Review methodology for image-based crack detection and quantification.  

4
```

## PDF Page 005

```text
J. Deng et al.                                                                                                                                                                                                                                     

4.1.1. Unsupervised learning approaches 
Unsupervised approaches for learning features and representations 
enable deep learning architectures by increasing processing power and 
adding layers of representation. Principal components analysis (PCA) is 
an example of an unsupervised method. The primary objective of PCA is 
to decrease the dimensionality of a dataset with interconnected vari­
ables while maintaining as much of the existing variation in the dataset 
as possible. In order to achieve this reduction, the initial set of variables 
is converted into a new set that is statistically independent and arranged 
according to its relevance, with the new variables retaining the majority 
of the variance contained in the entire set of original data. Abdel-Qader 
et al. [30] created three PCA-based crack clustering algorithms for 
classifying cracks in image patches: the original PCA method, PCA with 
linear features retrieved from raw data, and PCA with features extracted 
from local areas. PCA using local area characteristics was proven to have 
the highest overall detection accuracy of these three techniques. 
Furthermore, unsupervised learning techniques are frequently used to 
detect cracks in pavement structures. For example, Xu and Huang [31] 
partitioned a pavement image into an 8 × 8 pixel patch and detected 
cracks using the boundary pixel information. The crack shape of the 
image patch was created by connecting all the crack clusters classified 
by an unsupervised learning method. The entire crack map of the 
pavement structures was created by combining all predicted image 
patches. Mathavan et al. [32] divided the pavement images into smaller 
rectangular patches and used the texture and colour features of the 
image patches combined with the unsupervised self-organising map 
(SOM) to differentiate the crack zones from the surrounding pavement 
background, as shown in Fig. 3. The unsupervised SOM network was 
employed to map a multidimensional dataset onto a 2D space through 
projection, which did not necessitate pre-categorised data. The precision 
and recall of crack detection under highly textured backgrounds in their 
study were 77 % and 73 %, respectively, which demonstrated high po­
tential in reducing the false positives in crack identification. Zou et al. 
[33] developed the CrackTree structure using tensor voting and a crack 
seed retrieved from the probability map to identify cracks at the pixel 
level. In order to generate the final crack curves, the undesirable 
branches were pruned from the tree, and minimum spanning trees were 
created to characterise the potential connections of the sampled crack 
seeds. Amhaz et al. [34] proposed a crack detection technique based on 
minimal path selection and skeleton modification to minimise artifacts, 
which was mainly based on the principle that minimal path in a crack 
would attain a lower cost function than other paths in the image 
background. 

4.1.2. Supervised learning approaches 
On the other hand, numerous supervised neural network systems 
have been developed and refined in research and industry, with CNNs 

Construction and Building Materials 356 (2022) 129238

being particularly well-suited for image recognition [35]. Compared to 
conventional ANNs, CNNs accurately captured the grid-like architecture 
of images while requiring fewer computations due to the sparsely con­
nected neurons and pooling mechanism [36]. CNNs are typically trained 
by backpropagation computations on an image dataset, where the 
weight parameters are fine-tuned for prediction and damage detection 
[37]. Deep learning-based supervised crack categorisation methods for 
various structures are reviewed and discussed as follows. 

In concrete structures, a CNN classifier was trained to detect the 
presence of cracks in small image patches (i.e. 256 × 256 pixels) using 
the sliding window techniques, as shown in Fig. 4. The final crack 
detection map was generated by keeping only crack-containing occur­
rences. The classifier outperformed traditional Canny and Sobel edge 
detection methods, with an accuracy of 98.22 % and consistent results 
regardless of lighting conditions, camera type, or distance from which 
the images were captured [36]. Moreover, Kim and Cho [38] trained a 
CNN-based crack classifier for small-sized image patches using the 
sliding windows on images, generating crack detection results and a 
probability map. The developed CNN extractor successfully recognised 
cracks, achieving the average precision and recall of 92.35 % and 89.28 
%, respectively, despite the presence of the concrete form markings, 
pipelines, and anchor openings near cracks. Chen and Jahanshahi [39] 
developed a CNN-based crack classifier that recognised cracks by sliding 
a small window across images. Data fusion was used to preserve the 
spatial–temporal coherence of cracks in moving objects and Naive Bayes 
decision-making to minimise the false-positive rate. To recognise cracks 
in image patches of varied sizes, an integrated classifier employing CNN, 
support vector machine (SVM), and nearest-neighbour was built [40]. 

In pavement structures, the datasets have different surface textures, 
contrast, load patterns, and material qualities than concrete structures. 
Therefore, many supervised learning methods were developed specif­
ically to identify cracks in pavement structures. For instance, Hu et al. 
[41] gathered texture and shape information from the pavement surface 
using translation-invariant shape descriptors and trained an SVM clas­
sifier to effectively recognise cracks in small image patches with strong 
texture background and uneven illumination. To train the classifier, 
several texture-based characteristics were inputted into the SVM. Shi 
et al. [42] constructed a classifier for detecting cracks in pavement im­
ages using random structured forest, as depicted in Fig. 5. Using k- 
Nearest Neighbour, SVM and One-Class SVM with a linear kernel, the 
proposed methods eliminated the effect of oil stains, shadows, and 
complicated backgrounds on pavement crack detection. Additionally, 
CNN-based approaches were implemented successfully in pavement 
structures. For example, Zhang et al. [43] trained a supervised CNN- 
based classifier to recognise cracks in small segments of pavement 
structures and discovered that it outperformed the typical detection 
approaches for crack classification, such as SVM and boosting classifiers. 

Fig. 3. Images of pavement before and after crack detection using SOM [32].  

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 4. Flowchart of crack detection using CNN [36].  

Fig. 5. Results of pavement crack detection under various conditions using random structured forests [42].  

Gopalakrishnan et al. [44] employed transfer learning to truncate and 
retrain the pretrained VGG-16 network on the long-term pavement 
performance database provided by the Federal Highway Administration. 
The proposed classifier demonstrated the ability to detect cracks in 
images of pavement structures. Nhat-Duc et al. [45] compared the CNN- 
based pavement crack classifier with metaheuristic edge-based tech­
niques, such as the Canny detector and the differential flower 
pollination-based Sobel detector. It was determined that the CNN-based 
classifier outperformed edge-based techniques by 12 % for crack 
detection. Tong et al. [46] developed two CNN-based crack patch 

classifiers for pavement images. The first classifier was used to ascertain 
the crack condition within image patches, while the second was 
employed to determine the crack length range within one centimeter. 

In steel structures, cracks exhibit features distinct from concrete or 
pavement structures. Most cracks in steel structures formed by fatigue 
stress are frequently confused with scratches, welding, or grind marks, 
as shown in Fig. 6. The deep learning-based techniques can identify 
cracks in steel structures using patch-based detection and classification 
strategies. For instance, Yeum and Dyke [47] employed a histogram of 
gradients (HOG), a Haar-like feature window, and a boosting technique 

6
```

## PDF Page 007

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 6. Challenges in detecting cracks from steel surface [48].  

to train a patch-based classifier to identify bolts on steel structures. 
Cracks surrounding the detected bolts were subsequently recognised 
using edge-based techniques. Chen et al. [48] have developed a patch- 
based method based on local binary patterns, SVM, and Bayesian deci­
sion theory for detecting metallic surface cracks. A framework based on 
a restricted Boltzmann machine (RBM) was proposed for identifying and 
extracting cracks from images inside steel box girders of bridges that 
contain cracks and complex backgrounds (e.g. pre-existing handwriting 
scripts, electrical wires of sensors, and desultory edges of welding joints) 
[49]. The raw images of steel structures were divided into 24 × 24 pixel- 
sized sub-image patches. The crack distribution on the surface of steel 
structures was retrieved by combining all results from the predicted sub- 
image patches. However, the size of the small patches used for catego­
risation could affect identification accuracy, and the trained RBM 
network had difficulties sustaining consistent results depending on the 
image resolution. Xu et al. [50] employed a modified fusion CNN to 
diagnose fatigue cracks from complex backgrounds in steel structures 
using 64 × 64 pixel sub-image patches. The fatigue crack distribution 
map was created by concatenating the predicted sub-images using image 
binarisation. 

4.2. Region-based crack detection 

A noteworthy aspect of computer vision is object detection, which 
refers to the ability of computer systems to locate and recognise objects 
in images. Different structural components in a given structure require 
varying degrees of inspection concentration to assess the conditions 
according to inspection standards. It is therefore recommended to spend 
additional effort on identifying critical regions of interest (RoIs). Various 
studies have been conducted using images to determine the location of 
structural defects. This section discusses the region-based crack local­
isation methods for various materials. 

Region-based crack detection approaches are frequently used in 
concrete structures. A single shot multibox detector (SSD), a typical 
region-based method, was developed as an object detector to predict 
distinct classes with bounding boxes by displacing the predetermined 
anchors [51]. Karaaslan et al. [52] retrained the VGG-16 network 
weights in SSD architecture to recognise crack regions defined by a 
bounding box and segment the cracks inside the bounding box using the 

SegNet model. SSD was also used to detect eight types of road damage 
using images taken from a smartphone, as demonstrated in Fig. 7 [53]. 
Moreover, the CNN-based architecture was used to locate certain object 
areas by utilising the region proposal directly, where the detected re­
gions had a range of sizes for the bounding boxes. The region-based CNN 
(R-CNN) was developed to detect multiple objects by proposing items as 
input via selective searches [54]. A spatial pyramid pooling network 
(SPP-net) was deployed to improve the computing performance [55]. 
Fast R-CNN trained end-to-end was designed to address the shortcom­
ings of both R-CNN and SPP-net by learning the solution to a specific 
issue from the dataset at one end and optimising the weights via back­
propagation at the other [56]. However, an external strategy (e.g. se­
lective search) was required to create the detecting regions. To 
overcome this issue, a region proposal network (RPN) was designed to 
generate object proposals, and the Faster R-CNN was constructed by 
combining the RPN with the Fast R-CNN [57]. A further adaptation of 
Faster R-CNN was presented, which could detect and localise various 
defect types such as bolt corrosion, steel delamination, and concrete 
cracks with a higher overall computation efficiency and a more flexible 
bounding box size to accommodate images of varying scales [58]. The 
identification of concrete cracks was subsequently investigated using 
real-world images with complex backgrounds, in which a modified 
Faster R-CNN was employed to discriminate true cracks from crack-like 
characteristics [59]. Liang [60] employed the Faster R-CNN to identify 
bridge piers for post-disaster inspection and structural state assessment, 
with a rectangular bounding box indicating the final detection results for 
the critical RoIs. 

Additionally, You Only Look Once (YOLO) is a single-stage object 
detection network capable of accurately predicting the position of ob­
jects via bounding boxes at a high detection rate [61,62]. For instance, 
the YOLO detection network was utilised to detect potholes and dam­
ages on a relatively clean concrete surface, encouraging results for more 
complex scenarios [63–65]. YOLO version 2 (YOLO v2) produced 
significantly higher detection rates than its predecessor (i.e. YOLO v1) 
due to the addition of anchor boxes. A modified YOLO v2 network was 
used to detect concrete cracks in real-world images with complex 
backgrounds (e.g. handwritten scripts) [66]. The results indicate that 
the proposed YOLO v2 could be employed in real-time applications for 
automated SHM with the aid of UAVs. A structural crack detection and 

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 7. Detected results on pavement structures using the SSD MobileNet [53].  

quantification approach was proposed, in which YOLO v3-tiny algo­
rithm was employed to localise the concrete cracks and laser beams with 
bounding boxes at the real-time rate of 25 Hertz [67]. Moreover, a real- 
time detection method was proposed to localise bridge cracks, which 
was based on a modified YOLO v4 model. The results showed that the 
mean average precision of the proposed network is 0.976, where the size 
and parameters in the model were decreased to 18.2 %, achieving the 
real-time processing at 119 frames per second on images of 1000 × 1000 
pixels [68]. However, single-stage region-based methods can only pro­
vide the information of damage location, while the quantitative infor­
mation cannot be obtained directly. As a result, researchers have 
proposed a two-stage damage detection framework, where the damage 
can be firstly localised by the region-based detection methods and then 
segmented by either postprocessing techniques or a segmentation neural 
network. For example, a two-step pavement crack detection approach 
was developed based on a modified YOLO v3 and U-Net, demonstrating 
higher respective F1 scores of 90.58 % and 95.75 %, respectively, than 
other methods [69]. Zhao et al. [70] proposed an automatic crack 
detection method, namely crack feature pyramid network (Crack-FPN), 

with superior feature extraction capability and reduced computational 
cost. The method was validated using two-stage crack detection on beam 
loading tests, where the crack areas were localised by YOLO v5 with 
bounding boxes and segmented by Crack-FPN. 

4.3. Attention-based crack detection 

The term “attention” refers to a technique used in neural networks to 
emulate cognitive attention [71]. The effect highlights significant por­
tions of the input data and fades out the remainder, with the concept 
that the network computing resources should be concentrated on that 
small but critical portion of the data. The deep learning-based attention 
mechanism used as a resource allocation strategy is based on this 
concept of directing one’s attention, and when processing data, it pays 
special attention to specific characteristics [72]. Attention modules are 
used to train CNNs to learn and focus on critical information rather than 
irrelevant background data information. Furthermore, the general 
framework of encoder and decoder based on recurrent neural networks 
(RNNs) aims to handle the mapping between highly configured input 

8
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 8. Encoder and decoder framework: (a) without attention mechanism, and (b) with attention mechanism [72].  

and output for the tasks of machine translation as shown in Fig. 8(a), 
where x is a variable-length source sequence, c is a fixed-length context 
vector, and y is a variable-length target sequence. However, this 
approach may be problematic since the neural network must be able to 
compress all the necessary information from source data into a fixed- 
length vector. As a result, the attention mechanism module is intro­
duced to the encoder-decoder framework to ensure that the contribu­
tions of elements in the source sequence are different when decoding 
different target elements, where c is the context vector generated by the 
attention mechanism at different times, as shown in Fig. 8(b). It is noted 
that encoder and decoder with attention mechanism can also be created 
using other architectures (i.e. not only RNNs) for a wide range of ap­
plications. An attention-guided analysis using SSD was implemented to 
conduct the damage detection and segmentation tasks, where the results 
indicated a significantly improved detection accuracy [73]. Moreover, a 
CNN model integrated with an improved attention mechanism (i.e. Att- 
Unet) consisting of an encoder, decoder and attention gate module was 
employed to extract multi-scale features of cracks by focusing on critical 
areas, demonstrating a significant improvement in terms of the evalu­
ation metrics (i.e. intersection over union of 73.65 %, pixel accuracy of 
98.01 %, precision of 75.94 %, recall of 67.77 %, and F1 score of 65.12 
%) compared to fully convolutional network (FCN) and Unet [74]. A 
deep learning-based framework that combined the attention recurrent 
residual U-Net (Attention R2U-Net) with the random forest regressor 
was proposed to detect and predict concrete crack widths with a mean 
prediction error of ± 0.31 mm for crack widths ranging from 0 to 8.95 
mm and the lowest absolute maximum error of 1.3 mm [75]. Addi­
tionally, a unique semantic transformer representation network 
(STRNet) based on an attention-based encoder and decoder was created 
for real-time pixel-level crack segmentation in complicated situations 
[76]. 

4.4. Discussion 

Significant research has been conducted in deep learning-based 
crack detection approaches, with most papers published in the last de­
cades. The development of the deep learning-based crack detection 
technology is significantly faster than that of individual IPT break­
throughs. In this section, the qualitative crack detection methodologies 
based on deep learning were reviewed, which are categorised into 
image-based, region-based and attention-based approaches. Most 
learning-based research efforts for crack identification are devoted to 
developing efficient learning mechanisms, which have shown promise in 
achieving high detection accuracy on image-based categorisation chal­
lenges. Learning-based crack detection methodologies are mostly 
trained end-to-end, enabling the information extraction from image data 
to automatically identify real-world features. The application of CNN- 
based approaches has shifted from merely image-scale classification to 

more localised damage detection using bounding boxes. The recent 
development on learning-based approaches for crack detection has 
focused on the inclusion of attention mechanisms to achieve highly 
efficient models so that the computational restraints on the network 
performance can be minimised. Several advantages of implementing 
deep learning-based techniques on crack detection are provided, such as 
complete automation of crack detection and localisation and robustness 
under various conditions (e.g. camera angles, lighting conditions, and 
background noise), which are still prevalent concerns for individual- 
based IPTs. However, when the trained CNN-based models perform 
inference on image data which are significantly different from the 
training dataset, they may perform poorly due to the issue of scene 
generalisation. As a result, the underlying dataset has a direct impact on 
the quality of a trained deep learning-based model. CNN-based models 
that have not been trained to be robust to damage-like features, such as 
grooves, joints and handwriting scripts, cannot distinguish between 
such surface textures during inference. In order to increase the percep­
tion capabilities of CNNs for automated inspections, the limited amount 
of datasets available for structural damage identification must be 
addressed. 

5. Pixel-wise crack segmentation and quantification 

Recent advances in image-based pixel-wise crack segmentation and 
quantification have resulted in the development of a plethora of auto­
mated visual monitoring systems to quantify identified damage, which is 
a significant milestone for the complete automated process of quanti­
tative damage evaluation [77,78]. IPT-based and deep learning-based 
approaches have been extensively employed to segment cracks at the 
pixel level in various structures, demonstrating the efficacy of image- 
based approaches. The following sections examine common ap­
proaches based on traditional IPTs and deep learning used for crack 
segmentation and quantification. 

5.1. Conventional IPT-based methods for crack segmentation 

In this review, IPT-based methods for crack segmentation include 
threshold-based segmentation, percolation-based methods, edge detec­
tion and image binarisation techniques. Typical algorithms and concepts 
for each method were discussed as follows. 

5.1.1. Threshold-based segmentation 
Image segmentation-based algorithms are often based on the 
discontinuity and similarity of image intensity levels [79]. Pal and Pal 
[80] defined the threshold as the lowest point between two major peaks 
for image segmentation, which was based on a histogram smoothed by 
the Gaussian function. Because threshold-based methods are easy to use 
and practical compared to many edge-based methods, they remain 

9
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
J. Deng et al.                                                                                                                                                                                                                                     

research hotspots and frequently used approaches in image segmenta­
tion [81]. In general, threshold-based methods are categorised into 
global and local (adaptive) thresholds. Global threshold-based methods 
apply a single value for the entire image, while local threshold methods 
utilise different thresholds for each pixel based on the greyscale level of 
the neighbouring pixels [82]. For example, the Otsu approach is a global 
thresholding technique that uses an image histogram to determine a 
single intensity threshold that divides pixels into two groups, i.e. fore­
ground and background [83]. Combining the Otsu approach with the 
Sobel edge detection method resulted in an image with significantly less 
noise and more precise crack identification than the other global 
threshold methods [84]. Cheng et al. [85] extracted cracks using sample 
space reduction and interpolation to estimate real-time global thresh­
olding from image intensities and image thresholding-based segmenta­
tion. On the other hand, a segmentation method based on the adaptive 
thresholding methodology and user-defined decision logic for automatic 
crack segmentation from the pavement surface was proposed [86]. 
Image segmentation was performed using an adaptive thresholding 
approach based on an equally weighted mean of pixel intensities on a 
local window size, which was capable of obtaining cracks from video 
frames with an accuracy of up to 96 %. Luo et al. [87] also presented a 
fast adaptive thresholding method to detect concrete cracks, which 
outperformed the Otsu binarisation method and the percolation model. 
A double edge extraction operator was developed to extract the potential 
crack regions, which searched the valleys and hillsides of the grayscale 
curve for an image to determine the location of the crack. Furthermore, 
an approach for crack segmentation utilised fuzzy c-means clustering 
based on the likelihood of points belonging to specific clusters [88]. As 
indicated in Fig. 9, the segmentation-based method with three pre­
defined clusters was utilised, and the clusters with crack sections were 
chosen by the clusters with lowest average brightness because cracks are 
darker than the background. 

5.1.2. Percolation-based methods 
Percolation is a physical process representing liquid penetrating 
spontaneously [89,90]. When the governing parameters approached the 
predefined termination threshold, the percolation-based clustering 
techniques used several iterative algorithms for local image filtering and 
thresholding to recognise the structural cracks [91]. For example, Zhu 
et al. [92] proposed a modified percolation-based approach that per­
formed the percolation operation exclusively on pixels with high image 
gradients. Finally, the crack width, length, and direction were deter­
mined using the skeleton configuration and the distance transform. 
Furthermore, Yamaguchi and Hashimoto [93] employed percolation- 
based techniques to extract cracks from large-size concrete structures. 
To reduce the computational costs, the percolation process was termi­
nated when the focus pixel was considered a background pixel. As 
depicted in Fig. 10, the percolation process was used to determine crack 
pixels, where each image pixel was raster-scanned with a threshold 
setting. However, the disadvantage of this technique is that the narrow 
crack pixels (i.e. crack widths between 0.1 and 0.5 mm) were 

Construction and Building Materials 356 (2022) 129238

Fig. 10. Percolation processed images in crack detection [93].  

misdiagnosed as background pixels during the skip operation, resulting 
in a decrease in crack identification accuracy. 

5.1.3. Edge-based detection 
Edge detection is a frequently used technique for pixel-level crack 
segmentation and quantification, which extracts the shapes of edges 
using manually-defined filters on images. Edges in digital images are 
defined as abrupt changes in intensity, which can be recognised and 
localised using a variety of edge detection algorithms. For example, 
Abdel-Qader et al. [94] compared four different edge detection methods 
for crack identification, including the fast Haar transform (FHT), the fast 
Fourier transform (FFT), the Sobel transform, and the Canny detector, 
and concluded that the FHT produced a more reliable result than the 
others. A sub-pixel edge detection strategy based on the sigmoid and 
curve functions was proposed to improve detection accuracy. The results 
demonstrated that this strategy was exceptionally accurate, with less 
than 0.001 % error for completed trials, compared to less than 0.01 % 
when no sub-pixel technique was used [95]. Dorafshan et al. [96] 
compared the performance of six common edge detectors and a deep 
neural network (DNN) for image-based crack detection in concrete 
structures, demonstrating that edge detectors performed relatively well, 
with the Laplacian of Gaussian (LoG) being the best method in detecting 
cracks coarser than 0.1 mm, as exemplified in Fig. 11. In comparison, 
DNN presented a significant improvement over edge detection tech­
niques in detecting finer cracks and demonstrated high potential for 
future applications. 

Furthermore, wavelet transform is useful for dealing with noisy im­
ages when used in conjunction with edge detection techniques, which 
provides an in-depth examination of spatial and frequency components 
of an image. Wavelet transform can act as a multi-resolution tool for 
image analysis by eliminating noise, resulting in a more accurate crack 
assessment [97–100]. For example, an approach for detecting concrete 
cracks in images was proposed, which combined isotropic undecimated 
wavelet transform with morphological operations, demonstrating su­
perior performance over the standard wavelet transform in translation 
invariance, isotropy, simplicity of implementation, and fast speed [101]. 
Li et al. [9] employed a wavelet transform-based technique to reduce 
image noise and a computer vision-based model with the Canny edge 
detector to segment the cracks. The results suggested that crack detec­
tion accuracy was significantly improved compared to the original 
Canny edge detector without wavelet transform. However, edge detec­
tion techniques are effortlessly impacted by illumination and distortion 
noise [102]. 

5.1.4. Image binarisation and morphological operations 
Image binarisation transforms raw images into binary images, 
resulting in an image with white sections representing cracks as an 
instance and the remainder representing the background. Numerous 
image binarisation procedures have been devised to calculate the 
threshold values, such as the Bernsen’s, Niblack’s, Sauvola’s, Wolf’s, 
Fig. 9. Segmentation method (a) the original image; (b) & (c) the background 
clusters; and (d) the crack cluster [88]. 

10
```

## PDF Page 011

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 11. Example of edge detector performance on a 0.02 mm crack (a) raw image; (b) ground truth; (c) Roberts; (d) Prewitt; (e) Sobel; (f) LoG; (g) Butterworth; and 
(h) Gaussian [96]. 

Fig. 12. Comparison of different binarisation methods: (a) Raw grayscale image; (b) Bernsen; (c) Niblack; (d) Sauvola; (e) Wolf; (f) NICK binarisation results [108].  

and NICK methods [103–107]. A comparative study among these typical 
image binarisation approaches was conducted, as demonstrated in 
Fig. 12. The results showed that the Niblack, Sauvola, and NICK methods 
could effectively identify clear and unclear cracks, but Wolf’s technique 
was more robust for detecting clear cracks in terms of the reduced 
amount of false positives. The outcome suggested that combining 
different binarisation methods would improve crack detection and 
measurement accuracy [108]. For example, Liu et al. [109] applied the 
image subtraction with a median filter and the Niblack thresholding 
approach to obtain the crack profiles. The Niblack thresholding 
approach performed the image binarisation using several thresholds and 
considered the locally non-uniform illumination shift. A crack identifi­
cation method for bridge inspection was proposed, utilising self- 
organising map optimisation integrated with IPTs, where a coloured 
image was converted to a greyscale image that passed through a filter to 
accentuate the crack edges [110]. Following that, the image was 
binarised and reduced noise with labelling. Finally, the crack features 
were obtained using a local directional pattern method, which demon­
strated an accuracy of 89 % for crack identification; however, the per­
formance varied according to the lighting conditions. 

On the other hand, morphological operations are generally employed 
following image binarisation to improve the performance of crack seg­
mentation through image filtering, image sharpening or smoothing and 
noise removal etc, as exemplified in Fig. 13 [108,111,112]. 

Morphological operations are a broad category of non-linear procedures 
for analysing images based on the shape properties, connectivity and 
curvature, which were effectively utilised to identify cracks within im­
ages captured in a noisy environment. The morphological approach for 
crack detection was generally divided into three stages. The initial stage 
increased the contrast in the acquired concrete images by enhancing the 
dark pixels from the background. The second stage employed morpho­
logical mathematics to enhance the cracks, followed by the crack seg­
mentation approaches (e.g. image binarisation). Finally, a set of filters 
with linear structuring elements were applied in the detection process to 
remove the enhanced noise patterns and tortuous crack segments [113]. 
Furthermore, Iyer and Sinha [114] used mathematical morphology (i.e. 
sum of top hats) and curvature assessment with a Laplacian filter to 
identify cracks in subterranean sewers. Sinha and Fieguth [115] pro­
posed a method for crack detection that used statistical filters with 
different window sizes and defined cracks between filtered segments by 
global cleaning and linking operations. Additionally, a Gaussian filter 
was employed to minimise the noise in greyscale images, followed by 
morphological dilation and thinning operations to ensure the connec­
tivity of crack segments [111]. The results indicate that the proposed 
technique outperformed existing techniques, such as adaptive thresh­
olding and region-increasing arithmetic. The approach was advanta­
geous since it could operate well in a complicated environment with 
inconsistent lighting. 

11
```

## PDF Page 012

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 13. Example of crack segmentation using morphological operations: (a) Raw images with vertical and horizontal cracks; (b) image after morphological op­
erations [112]. 

5.2. Deep learning-based crack segmentation 

Despite extensive research on IPT-based segmentation, the quanti­
fication information of crack features was not retrieved, and detection 
remained at the image and qualitative level. Conventional IPT-based 
approaches generate RoIs based on image pixels, which depend on 
manually preset parameters and are subject to environmental impacts in 
real-world circumstances [50]. Manual processing usually involves 
feature extraction and segmentation parameters from a specific dataset 
with restricted samples. As a result, manual IPT-based methods using the 
original settings may result in low detection accuracy in new application 
contexts. Additional human effort would be required to optimise the 
image processing parameters to achieve better results. Due to these 
constraints, many pixel-based deep learning techniques have been 
developed in which the entire image was analysed immediately, with 
the cracks separated from the background for the quantitative analysis. 
Therefore, deep learning-based techniques may be another potential 
option for pixel-level crack diagnosis with the large quantity of crack 
image data collection. The fundamental benefit of employing deep 
learning-based approaches for pixel-level segmentation is that it pro­
vides an end-to-end framework, where images can be inputted into the 
model to automatically obtain a detailed segmentation map [116]. 

5.2.1. Crack segmentation in concrete structures 
Deep learning-based pixel-wise crack detection methods for concrete 
structures have been researched extensively. For instance, a deep 
learning-based framework for automated pixel-level crack recognition 
and measurement utilised an FCN architecture to simultaneously iden­
tify and measure various cracks in concrete structures, as illustrated in 
Fig. 14 [117]. The proposed approach combined the morphological 
operations with DNNs to retrieve crack information, such as crack 
length, maximum and mean widths, without additional user input. 
However, the proposed method was relatively inaccurate and required 
refinement due to three errors, including erroneous identification of 

small cracks, junctions, and cracks near image boundaries. Additionally, 
FCN was utilised to determine the extent of damages in concrete struc­
tures, including cracks, spalling, efflorescence, and holes. This 
approach, however, required a considerable amount of image data to 
train a robust FCN algorithm, and the input images must be clean and 
free of significant background noise. Furthermore, a study was con­
ducted on the recognition of metro shield tunnel cracks using FCN, 
considering the interference caused by lighting, shadows, cement grout 
blots, segment joints, and electric wires on the structural surface [118]. 
However, images of the cracked surface of the tunnel lining were 
collected in controlled conditions. Dung and Anh [119] trained an FCN 
to extract concrete cracks from images and generated a comprehensive 
crack map with information about the shape and distribution of the 
cracks. Ni et al. [120] employed a CNN-based framework to detect 
concrete cracks at the pixel level by constructing a crack delineation 
network through convolutional feature fusion and pixel-level classifi­
cation. Chen and Jahanshahi [39] developed an FCN to detect cracks on 
the surface of nuclear power plants, in which a parametric Naive Bayes 
data fusion strategy was combined to enable high-precision real-time 
crack identification. Ren et al. proposed an improved FCN architecture, 
CrackSegNet, for pixel-wise crack segmentation in concrete tunnel sur­
faces, demonstrating high accuracy and generalisation [121]. 

5.2.2. Crack segmentation in pavement structures 
Deep learning-based techniques have also been used to detect cracks 
in pavement structures at the pixel level. For example, Feng et al. [122] 
proposed a beneficial hybrid technique based on a deep CNN that can 
conduct simultaneous identification and segmentation for pavement 
cracks, significantly enhancing the model efficiency. In this technique, 
the multitarget SSD was employed as a detection model and the U-Net 
network as a crack segmentation model. A deep learning-based crack 
detection method called ConnCrack combining conditional Wasserstein 
GAN and connectivity maps was developed to extract the pixel-level 
pavement cracks. The images were captured using a GoPro camera 

12
```

## PDF Page 013

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 14. Typical segmentation results using FCN for various concrete cracks [117].  

mounted on the rear of a vehicle traveling at a steady speed [123]. Yang 
et al. [124] trained a feature pyramid and hierarchical boosting network 
to recognise road cracks at the pixel level, which enriched the low-level 
features in a feature pyramid by combining features from high-level 
layers. Additionally, a CNN-based architecture named CrackNet was 
proposed to automatically detect pavement cracks on 3D asphalt sur­
faces at the pixel level, which did not include any pooling layers that 
reduce the output size from previous layers. As shown in Fig. 15, typical 
segmentation results were compared among Pixel-SVM, 3D shadow 
modelling, and CrackNet on some representative images, demonstrating 
that CrackNet was more accurate in reducing noises and segmenting 
small cracks. Even though the CrackNet was highly efficient, with an 
overall precision of approximately 90 %, the data revealed several false- 
positive errors produced by small-scale local disturbances or any feature 
patterns similar to cracks. The extended processing time and difficulties 
in detecting hairline cracks also revealed the downside of the proposed 

method [125]. Fei et al. [126] enhanced the CrackNet with a deeper 
architecture with fewer parameters, resulting in a new deep learning- 
based framework named CrackNet-V for pixel-level crack detection in 
3D asphalt pavement images. The CrackNet-V outperformed the original 
CrackNet, most notably in detecting fine cracks. 

5.3. Pixel-based crack quantification 

5.3.1. Crack quantification methodologies based on images 
Developing an image-based automated crack quantification system is 
vital to minimise human error and subjectivity during the inspection. An 
image pixel arrangement is equivalent to a matrix model, which can be 
used to calculate the crack properties, such as its length, orientation and 
width. For example, a technique for determining the properties of con­
crete cracks was proposed for evaluating the post-earthquake structural 
status of cracks using their topological skeletons and the distance field of 

13
```

## PDF Page 014

```text
J. Deng et al.                                                                                                                                                                                                                                     

Construction and Building Materials 356 (2022) 129238

Fig. 15. Comparison segmentation results using Pixel-SVM, 3D shadow modeling, and CrackNet [125].  

Fig. 16. Example of idealised crack structures for crack quantification [92,127].  

crack pixels on the map. The crack length was calculated by crack 
skeletonisation of the identified crack pixels following the image 
binarisation via the morphological thinning operation, as seen in Fig. 16 
(a). The Euclidean distance transform was utilised to calculate the crack 
width by computing the distance field between the crack skeleton and 
the edges [92]. A similar research study was conducted for crack 
quantification, in which the crack segment represented by clusters of 
black pixels was divided into a skeleton and edges using the thinning 
and edge detection methods, respectively. The crack skeleton offered 
information about the length and direction of the crack, whereas the 
edges presented by two groups of outside edge pixels provided infor­
mation about the crack width. Fig. 16(b) shows that the crack width was 
determined by calculating the distance between the two edge pixels 
nearest the skeleton pixel [127]. 

Furthermore, a crack detection method using the percolation method 
for the crack width measurement was proposed based on the image 
brightness of the crack scale zones [128]. A contactless crack identifi­
cation and quantification system was created, including 3D scene 
reconstruction, IPTs, and pattern recognition, where crack width was 
calculated using depth perception for images acquired from arbitrary 
distances and with any focal length or resolution [129]. An automated 

crack quantification model based on IPTs was developed for concrete 
structures, where the crack length was computed from the crack skel­
eton by considering the tortuosity of the crack [130]. A transformation 
matrix was also built in their studies to retain the geometric relation­
ships within the images when the desired image could not be acquired 
due to the distance between the acquisition point and the scene (e.g. 
orthography projection). A method for automatically measuring the 
crack length of concrete structures was proposed by generating the crack 
of a tree structure, where the crack trunk was obtained by the pruning 
method [131]. However, these techniques required handcrafted IPT- 
based approaches and lacked sufficient accuracy. A cost-effective sys­
tem for detecting and quantifying concrete cracks using CNN and IPTs 
was developed, where the crack width and length were obtained [132]. 

5.3.2. Unit conversion for crack quantification 
Direct quantification results (e.g. crack width and length) from 
imaging-based segmentation methods were generated at the pixel level, 
implying that the quantified unit of crack dimensions was determined in 
terms of pixel size rather than the true geometrical scale (e.g. mm). 
Numerous studies on unit conversion have been conducted utilising a 
georeferencing scale with known dimensions, which is embedded in 

14
```

## PDF Page 015

```text
J. Deng et al.                                                                                                                                                                                                                                     

images. For example, to obtain the actual crack size in mm, an auxiliary 
mark with known dimensions was used to calibrate the scale during 
image acquisition. The unit conversion was accomplished by an exper­
iment in which a sticky note with known dimensions was affixed to the 
surface of the concrete beam, as illustrated in Fig. 17(a). As a result, a 
relationship between the number of pixels and the actual crack di­
mensions was established [130]. Additionally, a unit conversion was 
developed to convert the pixel scale to mm for concrete cracks, as shown 
in Fig. 17(b). This conversion was performed by determining the scale 
ratio (mm/pixel) using specific grid checkerboards with grid spacing 
[133]. A calibration experiment was undertaken to assess the relation­
ship between the pixel area to the real area ratio and the distance be­
tween the mobile phone and the surface of the detected target [78]. 

Scale ratio or homography transforms simplify the projective trans­
form in practical computer vision-based SHM applications. The scale 
ratio, SR, is as follows: 

SR = L

l = D

f
(1)  

where L is the length of an object in the actual world, l denotes the length 
of an image in pixel units, D denotes the distance between the camera 
and the object, and f denotes the focal length. Applications that 
employed a scale ratio to transform the measurement unit from pixel to 
physical units were presented in papers, such as [40,134]. When the axis 
of a camera lens is perpendicular to the measuring plane, the scale ratio 
may be calculated using Eq. (1), while it must be adjusted if the camera 
axis is not perpendicular to the motion plane. According to Feng et al. 
[135], if the angle between the camera and lens axes and the normal 
direction of the motion plane is θ, the scale ratio in Eq. (1) is modified as 
SR

′ = SR/cos2θ 

5.4. Discussion 

Traditional IPT-based approaches have demonstrated excellent per­
formance and reliability in structural crack segmentation. However, 
these IPT-based crack detection strategies are ineffective when dealing 
with large collections of noisy image data. A sizable body of research has 
been devoted to recommendations for novel IPT alternatives and solu­
tions. Although implementing highly intelligent data-driven and deep 
learning-based algorithms has resulted in a quantum leap in system ef­
ficiency, traditional rule-based IPT procedures still require significant 
modification and improvement due to their simplicity and lower cost. 
Numerous researchers have proposed modifications to the morpholog­
ical operations to generate more plausible outcomes independent of 
irregular lighting circumstances, and developing an invariant IPT-based 
technique in the field of image segmentation will be a significant step 
forward. 

On the other hand, crack quantification is crucial for evaluating the 
status of civil infrastructure, which should be included in all structural 
damage assessments. Although numerous research studies have been 

Construction and Building Materials 356 (2022) 129238

conducted to detect and quantify crack damage, many recommended 
approaches still require manual postprocessing techniques to retrieve 
meaningful quantitative information. As deep learning-based techniques 
operate at the pixel level, they cannot immediately generate quantita­
tive results, such as crack width and length. The reliance on IPTs for 
image postprocessing will hinder automated crack measurement, as IPT- 
based measurement of an idealised crack profile may be time- 
consuming, subjective, and even erroneous. The postprocessing steps 
on the binary images may also result in information loss and a reduction 
in detection accuracy. As a result, research is required to understand 
how critical data can be extracted more efficiently using integrated deep 
learning-based approaches in the future. The unit conversion procedures 
are required to convert the measurement units from pixel to actual size 
to obtain more realistic and appropriate quantification results for the 
industry. Therefore, more reliable and automated unit conversion 
methods without artificial scale rulers attached to images are urgently 
required in the future. 

6. Key challenges and gaps for future research in deep learning- 
based approaches 

While studies for image-based crack detection and quantification 
approaches are considerable, this technology is still in its infancy, with 
certain challenges and gaps for future research. Despite extensive 
research in improving the robustness of image-based techniques, rele­
vant authorities for asset management consider the total automation of 
damage recognition and classification as a significant challenge. 

This section discusses the key challenges of using computer vision- 
based approaches for crack detection from various perspectives. 
Firstly, because most supervised learning-based approaches require a 
significant amount of training data to build a robust network, the 
shortage in image data for crack detection should be addressed. Sec­
ondly, the performance of existing image-based techniques in complex 
backgrounds varies significantly depending on camera configurations, 
images with low illumination, images with noisy backgrounds, and 
other environmental conditions. Thirdly, the scene generalisation of the 
neural network should be improved with images obtained under various 
situations. Fourthly, developing a lightweight architecture for real-time 
crack detection and segmentation should be further investigated. 
Fifthly, understanding the local and global context of the cracks is ur­
gently required to assess the severity of the structural damage. Sixthly, 
developing semi-supervised learning strategies would result in richer 
information captured from unlabelled data. Last but not least, an 
attention-guided mechanism should be developed for more robust crack 
detection. These research gaps must be addressed so that image-based 
crack detection methods can be employed more realistically and 
robustly in the future. 

Fig. 17. Examples of artificial targets for scale calibration; (a) sticky note [130]; (b) grid checkerboard [133].  

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
J. Deng et al.                                                                                                                                                                                                                                     

6.1. Dealing with the lack of image data 

Numerous deep learning-based algorithms have demonstrated 
excellent performance in identifying the crack defect, but these methods 
are mostly supervised approaches that require significant manual input, 
such as labelling a significant amount of image data for training. For 
instance, in crack detection, a VGG-16 requires the modification of over 
100 million parameters, necessitating the training of thousands of 
labelled images. However, raw images captured from the onsite in­
spection are unlabelled, necessitating a significant amount of collecting, 
selecting, cleaning, and labelling procedures for creating image datasets. 
It is also time-intensive, subjective, and devoid of standards for different 
individuals to prepare and annotate the dataset. Data augmentation 
techniques such as cropping, stretching, and adding noise are just a few 
methods to increase limited amounts of image data. Nevertheless, the 
amount of image data available for training DNNs for the SHM of civil 
infrastructure is still insufficient. Therefore, the image datasets should 
be made publicly available to facilitate the application of supervised 
learning methodologies and establishing shared crack image datasets for 
training deep learning-based algorithms from the efforts of all re­
searchers is significant and urgently required in the future. 

High-quality image data are often scarce due to the rarity and limited 
accessibility of damaged structures to exacerbate the problems. To deal 
with this issue, significant advancements in deep learning-based ap­
proaches using GAN have enabled the creation of photorealistic images 
over the previous decade [136–140]. In this context, synthetic data is 
generated by a deep learning-based model consisting of two networks (i. 
e. a generator and a discriminator) rather than a real-world camera 
[116]. Synthetic data was recently employed in image-based techniques 
to train DNNs for semantic segmentation of urban scenes, and models 
trained on synthetic data performed well on actual data. Numerous 
advantages accrue from using synthetic data to resolve the limitations of 
small dataset sizes. Furthermore, because any data from algorithmically 
generated graphics models can be automatically labelled at the pixel and 
image levels, the generation of synthetic data can aid in resolving the 
data labelling challenge. As a result, using GAN to generate synthetic 
crack images will be the future research direction to solve the problem 
due to the lack of image data. 

6.2. Dealing with image datasets with complicated background noise 

Structures with complex backgrounds are generally observed in real- 
life situations. Although considerable research has been undertaken on 
crack recognition using computer vision-based approaches, less 
emphasis has been paid to identifying and detecting structural cracks in 
real-world images with complex backgrounds (e.g. varied lighting, 
illumination, low contrast, handwritten scripts and stains). The ability to 
identify cracks under complex backgrounds is still in its infancy. For 
example, the pre-existing handwriting scripts on the surface of bridge 
components from previous inspections are frequently encountered near 
crack damages in real life, which presents elongated crack-like features 
that adversely affect the detection accuracy. The stains on the concrete 
surface are also prone to be mis-recognised as cracks due to their simi­
larity to the cracks. This issue can be alleviated if stains are categorised 
as different classes during network training to increase detection accu­
racy [141]. Therefore, a more robust crack detector that could 
discriminate between noise and genuine cracks is required for fully 
automated image-based SHM approaches in the future. 

6.3. The scene generalisation of different detection tasks 

It is difficult to generalise training models across various structures 
and environmental variables for automated inspections. Due to the 
unique nature of each civil infrastructure, diagnosing crack damage is 
more challenging using the same well-trained damage detection ap­
proaches. Bridges, for example, may be painted in a range of colours (a 

Construction and Building Materials 356 (2022) 129238

property that certainly affects the damage detection outcome, particu­
larly for crack detection and corrosion); hence, developing a generic 
damage detection approach that does not account for such aspects is 
problematic. Moreover, deep learning-based algorithms are optimised 
for dealing with specific image data with comparable characteristics. 
Due to the unique patterns of anomalies, a certain automated system 
may produce acceptable outputs for some structures while producing 
inappropriate results for others with different features. For example, a 
network built to identify steel cracks may struggle to detect concrete 
cracks. This is because the concrete surface will emit various noises, such 
as spalling and calcification, and its crack edge will be different from 
steel. Therefore, the transfer learning-based technique is a useful strat­
egy for improving generalisation ability of a deep learning-based model, 
which has become a promising way to develop an effective image-based 
system in automatic crack detection to address the issue of model 
generalisation. Two frequently utilised approaches in transfer learning 
are feature extractor and fine-tuning. On the other hand, choosing 
appropriate pre-trained models to extract features and learn predictive 
rules is critical for developing a more robust classifier model through 
transfer learning. Therefore, the model generalisation for crack detec­
tion is urgently required in the future. 

6.4. Developing lightweight approaches for real-time crack detection 

Algorithms that are well-adapted to image fluctuations and noise in 
the image-receiving system are often sluggish and cannot be used in real- 
time for detecting cracks using a UAV-aided imaging system [142]. For 
computational efficiency, the lightweight model can be achieved 
empirically by integrating the merit of atrous convolution, which 
adaptively enlarges receptive fields to capture contextual information 
without increasing the number of parameters or computation by keeping 
the size of the feature map unchanged [143]. The repetition of standard 
max-pooling and convolutions significantly decreases the spatial reso­
lution of the resulting feature maps, generally by a downsampling factor 
of 32 in the neural network, which can be alleviated by applying atrous 
convolution to explicitly control the spatial resolution of the feature 
extraction. However, the current version of the lightweight model still 
requires future refinement of parameters, such as different field-of-view 
sizes, kernel size and atrous sampling rate to obtain optimal perfor­
mance. Therefore, one of the most critical areas of future study will be 
the development of lightweight deep learning-based algorithms capable 
of identifying surface cracks with similar precision and effectiveness. 

6.5. Understanding the local and global context of the crack presence 

Human-performing visual inspections possess exceptional perceptive 
talents that are exceedingly challenging to duplicate with computer 
vision-based algorithms. Human inspectors who have been properly 
trained can identify important areas of the structure for assessing the 
overall condition (e.g. critical structural components, structurally sig­
nificant damage, etc.). When a structure is damaged, a qualified 
inspector can infer the structural significance of the damage based on its 
shape, size, and position and the type and relevance of the component in 
which it occurs. Additionally, the inspector can comprehend the rami­
fications of the existing damages on the structural health condition. 
Therefore, while major advancements have been made in computer 
vision-based approaches, increased precision in damage detection and 
structural component recognition is still required. Moreover, in­
vestigations on interpreting the structural relevance of identified dam­
age and integrating local data with global data to perform structure- 
level assessments are nearly non-existent in the literature. Identifying 
and overcoming these obstacles will be critical for successfully imple­
menting automated computer vision-based structural examinations. 

16
```

## PDF Page 017

```text
J. Deng et al.                                                                                                                                                                                                                                     

6.6. Developing semi-supervised learning strategies for capturing richer 
information 

In order to achieve the appropriate performance level, most existing 
crack detection methods in vision-based SHM employ supervised 
learning approaches, where large annotated structural imagery datasets 
are required. However, these datasets are expensive and labour- 
intensive to construct, and the generalisation capability of the model 
may be limited. Moreover, the rich feature information from unlabelled 
images is abundant, which may ameliorate the issue of insufficient data 
due to the lack of data quantity and feature variety. As a result, a semi- 
supervised learning mechanism using an active learning approach may 
be employed to enhance the capability of the supervised model by fully 
utilising the properties of unlabelled input data through a feature fusion 
mechanism [144,145]. In this respect, the datasets may require a small 
quantity of labelled data and a large amount of unlabelled data for a 
weakly supervised model training, which would greatly benefit the 
segmentation models, where the images are required to be annotated at 
the pixel level. 

6.7. Developing an attention-guided mechanism for more robust detection 

The imbalance of positive and negative specimens is one of the main 
concerns with the learning-based crack semantic segmentation. The 
significance of integrating the attention mechanism is to enable the 
model to concentrate on the crack area while reducing the weight of 
irrelevant regions. The attention-based detection model therefore may 
minimise the issue of data imbalance and improve the generalisation 
capability and performance. Moreover, the attention-based technique 
may improve the segmentation accuracy by alleviating the incorrectly 
extracted features during the encoding process [76]. However, the real- 
time capability of the model integrated with the attention mechanism 
still requires further studies to reduce the computational requirements. 

7. Conclusions 

This research discusses the current state-of-the-art technologies for 
image-based crack detection and quantification systems that eventually 
automate the visual inspection process for SHM. Vison-based crack as­
sessments have transitioned from manual IPTs with low-level feature 
processing capabilities to high-level feature learning-based approaches. 
Since its inception, AI-based crack detection research has evolved 
rapidly and been continuously updated as the most intriguing and 
capable technology for automated crack detection and quantification, 
which enables the execution of three independent procedures required 
in IPTs to be significantly more efficient and precise. These steps entail 
defining the required damage characteristics, developing a computa­
tional method, and ultimately utilising the computed features to 
generate quantification results. The highlight of this review is to propose 
an accurate and application-oriented system for qualitative and quan­
titative evaluation of crack analysis. The concept and methodologies of 
IPT-based and deep learning-based approaches for crack detection and 
quantification are presented along with representative research studies. 

Deep learning-based crack detection methods have demonstrated 
considerable promise in qualitative crack analysis, despite major limits 
in acquiring and storing a significant amount of image data and high- 
performance computational hardware for training and testing stages 
for supervised learning-based strategies. Regarding crack segmentation 
and quantification, standard IPT-based approaches using image seg­
mentation techniques with morphological operations are crucial in 
separating desirable cracks from background noise in images. On the 
other hand, deep-learning-based crack segmentation approaches have 
demonstrated advantages over the IPT-based methods, although they 
may cause some errors under various conditions and challenges that are 
difficult to resolve. 

Although image-based methods are the potential for automated 

Construction and Building Materials 356 (2022) 129238

visual inspection, they cannot fulfill all aspects of SHM tasks and ex­
pectations. It is noted that many influencing factors can adversely 
impact the performance of the image-based approaches. Therefore, this 
review presents a summary of the key challenges encountered by deep 
learning-based approaches for crack analysis and discusses the research 
gaps for future studies: (1) developing data model strategies to address 
the challenge of lack of image data; (2) building a robust learning-based 
model to deal with data with complex backgrounds; (3) improving the 
scene generalisation on different detection tasks; (4) developing light­
weight approaches for real-time crack analysis; (5) constructing robust 
deep learning-based systems that understand the local and global 
context during crack evaluation; (6) developing semi-supervised stra­
tegies for more information capturing and (7) establishing attention- 
guided models for enhanced segmentation performance. Studies in 
these directions with integrated AI-based techniques will aid the safety 
and maintenance of existing structures while providing real-time and 
pertinent data for structural improvement and enhancement in the 
future. 

CRediT authorship contribution statement 

Jianghua Deng: Conceptualization, Methodology, Data curation, 
Writing – original draft, Writing – review & editing, Funding acquisition. 
Amardeep Singh: Methodology, Writing – review & editing. Yiyi Zhou: 
Writing – review & editing. Ye Lu: Methodology, Writing – review & 
editing. Vincent Cheng-Siong Lee: Writing – review & editing. 

Declaration of Competing Interest 

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper. 

Data availability 

No data was used for the research described in the article. 

Acknowledgment 

This research was supported by the Changzhou Science and Tech­
nology Bureau [grant number CJ20220122]; and the Natural Science 
Research Project of Higher Education Institutions of Jiangsu Province 
[grant number 22KJB560011]. 

References 

[1] B. Budiansky, R.J. O’Connell, Elastic moduli of a cracked solid, Int. J. Solids 

Struct. 12 (1976) 81–97. doi: doi: 10.1016/0020-7683(76)90044-5. 
[2] J. Aboudi, Stiffness reduction of cracked solids, Eng. Fract. Mech. 26 (1987) 

637–650, https://doi.org/10.1016/0013-7944(87)90129-9. 
[3] B. Shan, S. Zheng, J. Ou, A stereovision-based crack width detection approach for 

concrete surface assessment, KSCE J. Civ. Eng. 20 (2016) 803–812, https://doi. 
org/10.1007/s12205-015-0461-6. 
[4] Y. Fujita, Y. Hamamoto, A robust automatic crack detection method from noisy 

concrete surfaces, Mach. Vis. Appl. 22 (2011) 245–254, https://doi.org/10.1007/ 
s00138-009-0244-5. 
[5] D. Dhital, J.R. Lee, A fully non-contact ultrasonic propagation imaging system for 

closed surface crack evaluation, Exp. Mech. 52 (2012) 1111–1122, https://doi. 
org/10.1007/s11340-011-9567-z. 
[6] M. Vagnoli, R. Remenyte-Prescott, J. Andrews, Railway bridge structural health 

monitoring and fault detection: State-of-the-art methods and future challenges, 
Struct. Heal. Monit. 17 (2018) 971–1007, https://doi.org/10.1177/ 
1475921717721137. 
[7] Y. Sen Yang, C.M. Yang, C.W. Huang, Thin crack observation in a reinforced 

concrete bridge pier test using image processing and analysis, Adv. Eng. Softw. 83 
(2015) 99–108, https://doi.org/10.1016/j.advengsoft.2015.02.005. 
[8] D. Dias-da-Costa, J. Valença, E. Júlio, H. Araújo, Crack propagation monitoring 

using an image deformation approach, Struct. Control Heal. Monit. 24 (2017) 
1–14, https://doi.org/10.1002/stc.1973. 
[9] G. Li, S. He, Y. Ju, K. Du, Long-distance precision inspection method for bridge 

cracks with image processing, Autom. Constr. 41 (2014) 83–95, https://doi.org/ 
10.1016/j.autcon.2013.10.021. 

17
```

## PDF Page 018

```text
J. Deng et al.                                                                                                                                                                                                                                     

[10] A. Mohan, S. Poobal, Crack detection using image processing: A critical review 

and analysis, Alexandria Eng. J. 57 (2018) 787–798, https://doi.org/10.1016/j. 
aej.2017.01.020. 
[11] H. Kim, E. Ahn, M. Shin, S.H. Sim, Crack and noncrack classification from 

concrete surface images using machine learning, Struct. Heal. Monit. 18 (2019) 
725–738, https://doi.org/10.1177/1475921718768747. 
[12] W. Wang, M. Wang, H. Li, H. Zhao, K. Wang, C. He, J. Wang, S. Zheng, J. Chen, 

Pavement crack image acquisition methods and crack extraction algorithms: A 
review, J. Traffic Transp. Eng. (English Ed. 6 (2019) 535–556, https://doi.org/ 
10.1016/j.jtte.2019.10.001. 
[13] S. Nishiyama, N. Minakata, T. Kikuchi, T. Yano, Improved digital 

photogrammetry technique for crack monitoring, Adv. Eng. Informatics. 29 
(2015) 851–858, https://doi.org/10.1016/j.aei.2015.05.005. 
[14] R. Zaurin, F.N. Catbas, Integration of computer imaging and sensor data for 

structural health monitoring of bridges, Smart Mater. Struct. 19 (1) (2010) 
015019. 
[15] Z. Huang, H. Fu, X. Fan, J. Meng, W. Chen, X. Zheng, F. Wang, J. Zhang, Rapid 

surface damage detection equipment for subway tunnels based on machine vision 
system, J. Infrastruct. Syst. 27 (2021) 04020047, https://doi.org/10.1061/ 
(ASCE)IS.1943-555X.0000591. 
[16] H. Huang, Y. Sun, Y. Xue, F. Wang, Inspection equipment study for subway tunnel 

defects by grey-scale image processing, Adv. Eng. Informatics. 32 (2017) 
188–201, https://doi.org/10.1016/j.aei.2017.03.003. 
[17] H. Yu, W. Yang, H. Zhang, W. He, A UAV-based crack inspection system for 

concrete bridge monitoring, in: 2017 IEEE Int. Geosci. Remote Sens. Symp., IEEE, 
2017: pp. 3305–3308. doi: 10.1109/IGARSS.2017.8127704. 
[18] A. Ellenberg, A. Kontsos, F. Moon, I. Bartoli, Bridge deck delamination 

identification from unmanned aerial vehicle infrared imagery, Autom. Constr. 72 
(2016) 155–165, https://doi.org/10.1016/j.autcon.2016.08.024. 
[19] S.N. Yu, J.H. Jang, C.S. Han, Auto inspection system using a mobile robot for 

detecting concrete cracks in a tunnel, Autom. Constr. 16 (2007) 255–261, https:// 
doi.org/10.1016/j.autcon.2006.05.003. 
[20] E. Menendez, J.G. Victores, R. Montero, S. Martínez, C. Balaguer, Tunnel 

structural inspection and assessment using an autonomous robotic system, 
Autom. Constr. 87 (2018) 117–126, https://doi.org/10.1016/j. 
autcon.2017.12.001. 
[21] C. Koch, K. Georgieva, V. Kasireddy, B. Akinci, P. Fieguth, A review on computer 

vision based defect detection and condition assessment of concrete and asphalt 
civil infrastructure, Adv. Eng. Informatics. 29 (2015) 196–210, https://doi.org/ 
10.1016/j.aei.2015.01.008. 
[22] B.F. Spencer, V. Hoskere, Y. Narazaki, Advances in Computer Vision-Based Civil 

Infrastructure Inspection and Monitoring, Engineering. 5 (2) (2019) 199–222. 
[23] X.W. Ye, T. Jin, C.B. Yun, A review on deep learning-based structural health 

monitoring of civil infrastructures, Smart Struct. Syst. 24 (2019) 567–585. doi: 
10.12989/sss.2019.24.5.567. 
[24] M. Azimi, A. Eslamlou, G. Pekcan, Data-Driven Structural Health Monitoring and 

Damage Detection through Deep Learning: State-of-the-Art Review, Data-driven 
structural health monitoring and damage detection through deep learning: State- 
ofthe- art review 20 (10) (2020) 2778. 
[25] C.Z. Dong, F.N. Catbas, A review of computer vision–based structural health 

monitoring at local and global levels, Struct. Heal. Monit. 20 (2021) 692–743, 
https://doi.org/10.1177/1475921720935585. 
[26] W. Hu, W. Wang, C. Ai, J. Wang, W. Wang, X. Meng, J. Liu, H. Tao, S. Qiu, 

Machine vision-based surface crack analysis for transportation infrastructure, 
Autom. Constr. 132 (2021), 103973, https://doi.org/10.1016/j. 
autcon.2021.103973. 
[27] N. Kheradmandi, V. Mehranfar, A critical review and comparative study on image 

segmentation-based techniques for pavement crack detection, Constr. Build. 
Mater. 321 (2022), 126162, https://doi.org/10.1016/j. 
conbuildmat.2021.126162. 
[28] Y. Lecun, Y. Bengio, G. Hinton, Deep learning, Nature. 521 (2015) 436–444, 

https://doi.org/10.1038/nature14539. 
[29] Y. Xu, S. Wei, Y. Bao, H. Li, Automatic seismic damage identification of reinforced 

concrete columns from images by a region-based deep convolutional neural 
network, Struct. Control Heal. Monit. 26 (2019) 1–22, https://doi.org/10.1002/ 
stc.2313. 
[30] I. Abdel-Qader, S. Pashaie-Rad, O. Abudayyeh, S. Yehia, PCA-Based algorithm for 

unsupervised bridge crack detection, Adv. Eng. Softw. 37 (2006) 771–778, 
https://doi.org/10.1016/j.advengsoft.2006.06.002. 
[31] B. Xu, Y. Huang, Automatic inspection of pavement cracking distress, Appl. Digit. 

Image Process. XXVIII. 5909 (2005), 590901, https://doi.org/10.1117/ 
12.613770. 
[32] S. Mathavan, M. Rahman, K. Kamal, Use of a Self-Organizing Map for Crack 

Detection in Highly Textured Pavement Images, J. Infrastruct. Syst. 21 (2015) 
04014052, https://doi.org/10.1061/(asce)is.1943-555x.0000237. 
[33] Q. Zou, Y. Cao, Q. Li, Q. Mao, S. Wang, CrackTree: Automatic crack detection 

from pavement images, Pattern Recognit. Lett. 33 (2012) 227–238, https://doi. 
org/10.1016/j.patrec.2011.11.004. 
[34] R. Amhaz, S. Chambon, J. Idier, V. Baltazart, Automatic Crack Detection on Two- 

Dimensional Pavement Images: An Algorithm Based on Minimal Path Selection, 
IEEE Trans. Intell. Transp. Syst. 17 (2016) 2718–2729, https://doi.org/10.1109/ 
TITS.2015.2477675. 
[35] D.C. Cires, U. Meier, J. Masci, L.M. Gambardella, Flexible, High Performance 

Convolutional Neural Networks for Image Classification, Proc. Twenty-Second 
Int, Jt. Conf. Artif. Intell. Flex. (2013) 1237–1242. https://www.aaai.org/ocs/ 
index.php/IJCAI/IJCAI11/paper/viewFile/3098/3425. 

Construction and Building Materials 356 (2022) 129238

[36] Y.J. Cha, W. Choi, O. Büyük¨oztürk, Deep learning-based crack damage detection 

using convolutional neural networks, Comput. Civ. Infrastruct. Eng. 32 (2017) 
361–378, https://doi.org/10.1111/mice.12263. 
[37] Z. Tong, J. Gao, H. Zhang, Recognition, location, measurement, and 3D 

reconstruction of concealed cracks using convolutional neural networks, Constr. 
Build. Mater. 146 (2017) 775–787, https://doi.org/10.1016/j. 
conbuildmat.2017.04.097. 
[38] B. Kim, S. Cho, Automated vision-based detection of cracks on concrete surfaces 

using a deep learning technique, Sensors (Switzerland). 18 (10) (2018) 3452. 
[39] F.C. Chen, M.R. Jahanshahi, NB-CNN: Deep Learning-Based Crack Detection 

Using Convolutional Neural Network and Naïve Bayes Data Fusion, IEEE Trans. 
Ind. Electron. 65 (2018) 4392–4400, https://doi.org/10.1109/ 
TIE.2017.2764844. 
[40] M.R. Jahanshahi, S.F. Masri, Adaptive vision-based crack detection using 3D 

scene reconstruction for condition assessment of structures, Autom. Constr. 22 
(2012) 567–576, https://doi.org/10.1016/j.autcon.2011.11.018. 
[41] Y. Hu, C.X. Zhao, H.N. Wang, Automatic pavement crack detection using texture 

and shape descriptors, IETE Tech, Rev. (Institution Electron. Telecommun. Eng. 
India). 27 (2010) 398–405, https://doi.org/10.4103/0256-4602.62225. 
[42] Y. Shi, L. Cui, Z. Qi, F. Meng, Z. Chen, Automatic road crack detection using 

random structured forests, IEEE Trans. Intell. Transp. Syst. 17 (2016) 3434–3445, 
https://doi.org/10.1109/TITS.2016.2552248. 
[43] L. Zhang, F. Yang, Y. Daniel Zhang, Y.J. Zhu, Road crack detection using deep 

convolutional neural network, Proc. - Int. Conf. Image Process. ICIP. (2016-Augus 
(2016)) 3708–3712, https://doi.org/10.1109/ICIP.2016.7533052. 
[44] K. Gopalakrishnan, S.K. Khaitan, A. Choudhary, A. Agrawal, Deep Convolutional 

Neural Networks with transfer learning for computer vision-based data-driven 
pavement distress detection, Constr. Build. Mater. 157 (2017) 322–330, https:// 
doi.org/10.1016/j.conbuildmat.2017.09.110. 
[45] H. Nhat-Duc, Q.L. Nguyen, V.D. Tran, Automatic recognition of asphalt pavement 

cracks using metaheuristic optimized edge detection algorithms and convolution 
neural network, Autom. Constr. 94 (2018) 203–213, https://doi.org/10.1016/j. 
autcon.2018.07.008. 
[46] Z. Tong, J. Gao, Z. Han, Z. Wang, Recognition of asphalt pavement crack length 

using deep convolutional neural networks, Road Mater. Pavement Des. 19 (2018) 
1334–1349, https://doi.org/10.1080/14680629.2017.1308265. 
[47] C.M. Yeum, S.J. Dyke, Vision-Based Automated Crack Detection for Bridge 

Inspection, Comput. Civ. Infrastruct. Eng. 30 (2015) 759–770, https://doi.org/ 
10.1111/mice.12141. 
[48] F.C. Chen, M.R. Jahanshahi, R.T. Wu, C. Joffe, A texture-Based Video Processing 

Methodology Using Bayesian Data Fusion for Autonomous Crack Detection on 
Metallic Surfaces, Comput. Civ. Infrastruct. Eng. 32 (2017) 271–287, https://doi. 
org/10.1111/mice.12256. 
[49] Y. Xu, S. Li, D. Zhang, Y. Jin, F. Zhang, N. Li, H. Li, Identification framework for 

cracks on a steel structure surface by a restricted Boltzmann machines algorithm 
based on consumer-grade camera images, Struct. Control Heal. Monit. 25 (2018) 
1–20, https://doi.org/10.1002/stc.2075. 
[50] Y. Xu, Y. Bao, J. Chen, W. Zuo, H. Li, Surface fatigue crack identification in steel 

box girder of bridges by a deep fusion convolutional neural network based on 
consumer-grade camera images, Struct. Heal. Monit. 18 (2019) 653–674, https:// 
doi.org/10.1177/1475921718764873. 
[51] W. Liu, D. Anguelov, D. Erhan, C. Szegedy, S. Reed, C.-Y. Fu, A.C. Berg, SSD: 

Single Shot MultiBox Detector, Eccv (2016) 398–413, https://doi.org/10.1007/ 
978-3-319-46448-0. 
[52] E. Karaaslan, U. Bagci, F.N. Catbas, Artificial intelligence assisted infrastructure 

assessment using mixed reality systems, Transp. Res. Rec. 2673 (12) (2019) 
413–424. 
[53] H. Maeda, Y. Sekimoto, T. Seto, T. Kashiyama, H. Omata, Road Damage Detection 

and Classification Using Deep Neural Networks with Smartphone Images, 
Comput. Civ. Infrastruct. Eng. 33 (2018) 1127–1141, https://doi.org/10.1111/ 
mice.12387. 
[54] R. Girshick, J. Donahue, T. Darrell, J. Malik, U.C. Berkeley, J. Malik, Rich feature 

hierarchies for accurate object detection and semantic segmentation, in: Proc. 
IEEE Comput. Soc. Conf. Comput. Vis. Pattern Recognit., 2014: p. 5000. doi: 
10.1109/CVPR.2014.81. 
[55] K. He, X. Zhang, S. Ren, J. Sun, Spatial Pyramid Pooling in Deep Convolutional 

Networks for Visual Recognition, in, IEEE Trans. Pattern Anal. Mach. Intell. 
(2015) 1904–1916, https://doi.org/10.1109/TPAMI.2015.2389824. 
[56] R. Girshick, Fast R-CNN, Proc. IEEE Int. Conf. Comput. Vis. 2015 Inter (2015) 

1440–1448. doi: 10.1109/ICCV.2015.169. 
[57] S. Ren, K. He, R. Girshick, J. Sun, Faster R-CNN: Towards Real-Time Object 

Detection with Region Proposal Networks, IEEE Trans. Pattern Anal. Mach. Intell. 
39 (2017) 1137–1149, https://doi.org/10.1109/TPAMI.2016.2577031. 
[58] Y.J. Cha, W. Choi, G. Suh, S. Mahmoudkhani, O. Büyük¨oztürk, Autonomous 

structural visual inspection using region-based deep learning for detecting 
multiple damage types, Comput. Civ. Infrastruct. Eng. 33 (2018) 731–747, 
https://doi.org/10.1111/mice.12334. 
[59] J. Deng, Y.e. Lu, V.-S. Lee, Concrete crack detection with handwriting script 

interferences using faster region-based convolutional neural network, Comput. 
Civ. Infrastruct. Eng. 35 (4) (2020) 373–388. 
[60] X. Liang, Image-based post-disaster inspection of reinforced concrete bridge 

systems using deep learning with Bayesian optimization, Comput. Civ. 
Infrastruct. Eng. 34 (2019) 415–430, https://doi.org/10.1111/mice.12425. 
[61] J. Redmon, S. Divvala, R. Girshick, A. Farhadi, You only look once: Unified, real- 

time object detection, in: Proc. IEEE Comput. Soc. Conf. Comput. Vis. Pattern 

18
```

## PDF Page 019

```text
J. Deng et al.                                                                                                                                                                                                                                     

Recognit., IEEE Computer Society, 2016: pp. 779–788. doi: 10.1109/ 
CVPR.2016.91. 
[62] J. Redmon, A. Farhadi, YOLO9000:Better, Faster, Stronger Joseph, in: Cvpr 2017 

(2017) 187–213. http://www.worldscientific.com/doi/abs/10.1142/978981277 
1728_0012. 
[63] S. Murao, Y. Nomura, H. Furuta, C.W. Kim, Concrete crack detection using UAV 

and deep learning, 13th Int, Conf. Appl. Stat. Probab. Civ. Eng. ICASP (2019. 
(2019).). doi: 10.22725/ICASP13.029. 
[64] L.K. Suong, K. Jangwoo, Detection of potholes using a deep convolutional neural 

network, J. Univers. Comput. Sci. 24 (2018) 1244–1257, https://doi.org/ 
10.3217/jucs-024-09-1244. 
[65] C. Zhang, C.C. Chang, M. Jamshidi, Bridge Damage Detection using a Single-Stage 

Detector and Field Inspection Images, (2018). http://arxiv.org/abs/1812.10590. 
[66] J. Deng, Y.e. Lu, V.-S. Lee, Imaging-based crack detection on concrete surfaces 

using You Only Look Once network, Struct. Heal. Monit. 20 (2) (2021) 484–499. 
[67] S.E. Park, S.-H. Eem, H. Jeon, Concrete crack detection and quantification using 

deep learning and structured light, Constr. Build. Mater. 252 (2020) 119096. 
[68] Z. Yu, Y. Shen, C. Shen, A real-time detection approach for bridge cracks based on 

YOLOv4-FPM, Autom. Constr. 122 (2021), 103514, https://doi.org/10.1016/j. 
autcon.2020.103514. 
[69] J. Liu, X. Yang, S. Lau, X. Wang, S. Luo, V.C.S. Lee, L. Ding, Automated pavement 

crack detection and segmentation based on two-step convolutional neural 
network, Comput. Civ. Infrastruct. Eng. 35 (2020) 1291–1305, https://doi.org/ 
10.1111/mice.12622. 
[70] W. Zhao, Y. Liu, J. Zhang, Y. Shao, J. Shu, Automatic pixel-level crack detection 

and evaluation of concrete structures using deep learning, Struct. Control Heal. 
Monit. (2022) 1–22, https://doi.org/10.1002/stc.2981. 
[71] M. Corbetta, G.L. Shulman, Control of goal-directed and stimulus-driven attention 

in the brain, Nat. Rev. Neurosci. 3 (2002) 201–215, https://doi.org/10.1038/ 
nrn755. 
[72] Z. Niu, G. Zhong, H. Yu, A review on the attention mechanism of deep learning, 

Neurocomputing. 452 (2021) 48–62, https://doi.org/10.1016/j. 
neucom.2021.03.091. 
[73] E. Karaaslan, U. Bagci, F.N. Catbas, Attention-guided analysis of infrastructure 

damage with semi-supervised deep learning, Autom. Constr. 125 (2021), 103634, 
https://doi.org/10.1016/j.autcon.2021.103634. 
[74] X. Cui, Q. Wang, J. Dai, Y. Xue, Y. Duan, Intelligent crack detection based on 

attention mechanism in convolution neural network, Adv. Struct. Eng. 24 (2021) 
1859–1868, https://doi.org/10.1177/1369433220986638. 
[75] A.S. Rao, T. Nguyen, S.T. Le, M. Palaniswami, T. Ngo, Attention recurrent 

residual U-Net for predicting pixel-level crack widths in concrete surfaces, Struct. 
Heal. Monit. 0 (2022) 147592172110688. doi: 10.1177/14759217211068859. 
[76] D.H. Kang, Y.-J. Cha, Efficient attention-based deep encoder and decoder for 

automatic crack segmentation, Struct. Heal. Monit. (2021), https://doi.org/ 
10.1177/ToBeAssigned. 
[77] S. Chambon, J.-M. Moliard, Automatic road pavement assessment with image 

processing: Review and comparison, Int. J. Geophys. 2011 (2011) 1–20. 
[78] S. Li, X. Zhao, G. Zhou, Automatic pixel-level multiple damage detection of 

concrete structure using fully convolutional network, Comput. Civ. Infrastruct. 
Eng. 34 (2019) 616–634, https://doi.org/10.1111/mice.12433. 
[79] R.M. Haralick, L.G. Shapiro, Image segmentation techniques, Comput. Vision, 

Graph. Image Process. 29 (1985) 100–132, https://doi.org/10.1016/S0734-189X 
(85)90153-7. 
[80] N.R. Pal, S.K. Pal, A review on image segmentation techniques, Pattern Recognit. 

26 (1993) 1277–1294. doi: doi: 10.1016/0031-3203(93)90135-J. 
[81] H. Zakeri, F.M. Nejad, A. Fahimifar, Image based techniques for crack detection, 

classification and quantification in asphalt pavement: a review, Arch. Comput. 
Methods Eng. 24 (2017) 935–977, https://doi.org/10.1007/s11831-016-9194-z. 
[82] S.S. Al-amri, N.V. Kalyankar, K. S.D, Image segmentation by using threshold 

techniques, ArXiv Prepr. ArXiv1005.4020. (2010). doi: 10.1021/bi00631a030. 
[83] N. Otsu, A threshold selection method from gray-level histograms, in, IEEE Trans. 

Syst. Man. Cybern., IEEE (1979) 62–66, https://doi.org/10.1109/ 
TSMC.1979.4310076. 
[84] A.M.A. Talab, Z. Huang, F. Xi, L. Haiming, Detection crack in image using Otsu 

method and multiple filtering in image processing techniques, Optik (Stuttg). 127 
(2016) 1030–1033, https://doi.org/10.1016/j.ijleo.2015.09.147. 
[85] H.D. Cheng, X.J. Shi, C. Glazier, Real-time image thresholding based on sample 

space reduction and interpolation approach, J. Comput. Civ. Eng. 17 (2003) 
264–272, https://doi.org/10.1061/(asce)0887-3801(2003)17:4(264). 
[86] H. Lokeshwor, L.K. Das, S. Goel, Robust method for automated segmentation of 

frames with/without distress from road surface video clips, J. Transp. Eng. 140 
(2014) 31–41, https://doi.org/10.1061/(ASCE)TE.1943-5436.0000564. 
[87] Q. Luo, B. Ge, Q. Tian, A fast adaptive crack detection algorithm based on a 

double-edge extraction operator of FSM, Constr. Build. Mater. 204 (2019) 
244–254, https://doi.org/10.1016/j.conbuildmat.2019.01.150. 
[88] Y. Noh, D. Koo, Y.M. Kang, D.G. Park, D.H. Lee, Automatic crack detection on 

concrete images using segmentation via fuzzy C-means clustering, Proc. 2017 
IEEE Int. Conf. Appl. Syst. Innov. Appl. Syst. Innov. Mod. Technol. ICASI 2017. 
(2017) 877–880. doi: 10.1109/ICASI.2017.7988574. 
[89] M. Basta, V. Picciarelli, R. Stella, An introduction to percolation, Eur. J. Phys. 15 

(1994) 97–101, https://doi.org/10.1088/0143-0807/15/3/001. 
[90] G. Grimmett, What is Percolation?, in: Percolation. Grundlehren Der Math. 

Wissenschaften, Springer, Berlin, 1999: pp. 1–31. doi: 10.1007/978-3-662- 
03981-6_1. 

Construction and Building Materials 356 (2022) 129238

[91] T. Yamaguchi, S. Nakamura, R. Saegusa, S. Hashimoto, Image-based crack 

detection for real concrete surfaces, IEEJ Trans. Electr. Electron. Eng. 3 (2008) 
128–135, https://doi.org/10.1002/tee.20244. 
[92] Z. Zhu, S. German, I. Brilakis, Visual retrieval of concrete crack properties for 

automated post-earthquake structural safety evaluation, Autom. Constr. 20 
(2011) 874–883, https://doi.org/10.1016/j.autcon.2011.03.004. 
[93] T. Yamaguchi, S. Hashimoto, Fast crack detection method for large-size concrete 

surface images using percolation-based image processing, Mach. Vis. Appl. 21 
(2010) 797–809, https://doi.org/10.1007/s00138-009-0189-8. 
[94] I. Abdel-Qader, O. Abudayyeh, M.E. Kelly, Analysis of edge-detection techniques 

for crack identification in bridges, J. Comput. Civ. Eng. 17 (2003) 255–263, 
https://doi.org/10.1061/(asce)0887-3801(2003)17:4(255). 
[95] Y. Li, Y. Liu, High-accuracy Crack Detection for Concrete Bridge Based on Sub- 

Pixel, in: 2017 IEEE Int. Conf. Real-Time Comput. Robot., IEEE, Okinawa, 2017: 
pp. 234–239. doi: 10.1109/RCAR.2017.8311866. 
[96] S. Dorafshan, R.J. Thomas, M. Maguire, Comparison of deep convolutional neural 

networks and edge detectors for image-based crack detection in concrete, Constr. 
Build. Mater. 186 (2018) 1031–1045, https://doi.org/10.1016/j. 
conbuildmat.2018.08.011. 
[97] S.G. Mallat, Multifrequency Channel Decompositions of Images and Wavelet 

Models, IEEE Trans. Acoust. 37 (1989) 2091–2110, https://doi.org/10.1109/ 
29.45554. 
[98] A. Cohen, I. Daubechies, J.-C. Feauveau, Biorthogonal Bases of Compactly 

Supported Wavelets, Commun. Pure Appl. Math. XLV (1992) 485–560, https:// 
doi.org/10.5555/uri:pii:0093775484900095. 
[99] J.C. Olivo, Automatic Threshold Selection Using the Wavelet Transform, CVGIP 

Graph. Model. Image Process. 56 (1994) 205–218, https://doi.org/10.1006/ 
cgip.1994.1019. 
[100] J. Deubler, J.C. Olivo, A wavelet-based multiresolution method to automatically 

register images, J. Math. Imaging Vis. 7 (1997) 199–209, https://doi.org/ 
10.1023/A:1008296026876. 
[101] H.-N. Nguyen, T.-Y. Kam, P.-Y. Cheng, A Novel automatic concrete surface crack 

identification using isotropic undecimated wavelet transform, in: 2012 IEEE Int. 
Symp. Intell. Signal Process. Commun. Syst. (ISPACS 2012), 2012: pp. 506–511. 
doi: 10.1109/ISPACS.2012.6473594. 
[102] D. Ziou, S. Tabbone, Edge detection techniques - an overview, Pattern Recognit. 

Image Anal. C/C Raspoznavaniye Obraz, I Anal. Izobr. 8 (1998) 537–559. htt 
ps://www.researchgate.net/publication/312890367_%27Edge_detection_techn 
iques_An_overview%27. 
[103] J. Bernsen, Dynamic thresholding of gray-level images, in: Proc. Int. Conf. Pattern 

Recognition, Berlin, 1986, 1986: pp. 1251–1255. 
[104] W. Niblack, An introduction to digital image processing, Strandberg Publishing 

Company (1985). 
[105] J. Sauvola, M. Pietik¨ainen, Adaptive document image binarization, Pattern 

Recognit. 33 (2000) 225–236, https://doi.org/10.1016/S0031-3203(99)00055-2. 
[106] C. Wolf, J.M. Jolion, Extraction and recognition of artificial text in multimedia 

documents, Pattern Anal. Appl. 6 (2004) 309–326, https://doi.org/10.1007/ 
s10044-003-0197-7. 
[107] K. Khurshid, I. Siddiqi, C. Faure, N. Vincent, Comparison of Niblack inspired 

binarization methods for ancient documents, Doc. Recognit. Retr. XVI. 7247 
(2009) 72470U, https://doi.org/10.1117/12.805827. 
[108] H. Kim, E. Ahn, S. Cho, M. Shin, S.H. Sim, Comparative analysis of image 

binarization methods for crack identification in concrete structures, Cem. Concr. 
Res. 99 (2017) 53–61, https://doi.org/10.1016/j.cemconres.2017.04.018. 
[109] Y.-F. Liu, S. Cho, B.F. Spencer, J.-S. Fan, Concrete crack assessment using digital 

image processing and 3D scene reconstruction, J. Comput. Civ. Eng. 30 (2016) 
04014124, https://doi.org/10.1061/(asce)cp.1943-5487.0000446. 
[110] J.H. Chen, M.C. Su, R. Cao, S.C. Hsu, J.C. Lu, A self organizing map optimization 

based image recognition and processing model for bridge crack inspection, 
Autom. Constr. 73 (2017) 58–66, https://doi.org/10.1016/j.autcon.2016.08.033. 
[111] X. Tong, J. Guo, Y. Ling, Z. Yin, A new image-based method for concrete bridge 

bottom crack detection, Proc. 2011 Int. Conf. Image Anal. Signal Process. IASP 
2011. (2011) 568–571. doi: 10.1109/IASP.2011.6109108. 
[112] M.R. Jahanshahi, J.S. Kelly, S.F. Masri, G.S. Sukhatme, A survey and evaluation of 

promising approaches for automatic image-based defect detection of bridge 
structures, Struct. Infrastruct. Eng. 5 (2009) 455–486, https://doi.org/10.1080/ 
15732470801945930. 
[113] P. Wang, H. Huang, Comparison analysis on present image-based crack detection 

methods in concrete structures, Proc. - 2010 3rd Int. Congr. Image Signal Process. 
CISP 2010. 5 (2010) 2530–2533. doi: 10.1109/CISP.2010.5647496. 
[114] S. Iyer, S.K. Sinha, Segmentation of pipe images for crack detection in buried 

sewers, Comput. Civ. Infrastruct. Eng. 21 (2006) 395–410, https://doi.org/ 
10.1111/j.1467-8667.2006.00445.x. 
[115] S.K. Sinha, P.W. Fieguth, Automated detection of cracks in buried concrete pipe 

images, Autom. Constr. 15 (2006) 58–72, https://doi.org/10.1016/j. 
autcon.2005.02.006. 
[116] S. Minaee, Y.Y. Boykov, F. Porikli, A.J. Plaza, N. Kehtarnavaz, D. Terzopoulos, 

Image Segmentation Using Deep Learning: A Survey, IEEE Trans. Pattern Anal. 
Mach. Intell. 8828 (2021) 1–20, https://doi.org/10.1109/TPAMI.2021.3059968. 
[117] X. Yang, H. Li, Y. Yu, X. Luo, T. Huang, X. Yang, Automatic Pixel-Level Crack 

Detection and Measurement Using Fully Convolutional Network, Comput. Civ. 
Infrastruct. Eng. 33 (2018) 1090–1109, https://doi.org/10.1111/mice.12412. 
[118] H.-W. Huang, Q.-T. Li, D.-M. Zhang, Deep learning based image recognition for 

crack and leakage defects of metro shield tunnel, Tunn. Undergr. Sp. Technol. 77 
(2018) 166–176. 

19
```

## PDF Page 020

```text
J. Deng et al.                                                                                                                                                                                                                                     

[119] C.V. Dung, L.D. Anh, Autonomous concrete crack detection using deep fully 

convolutional neural network, Autom. Constr. 99 (2019) 52–58, https://doi.org/ 
10.1016/j.autcon.2018.11.028. 
[120] F.T. Ni, J. Zhang, Z.Q. Chen, Pixel-level crack delineation in images with 

convolutional feature fusion, Struct. Control Heal. Monit. 26 (2019) 1–18, 
https://doi.org/10.1002/stc.2286. 
[121] Y. Ren, J. Huang, Z. Hong, W. Lu, J. Yin, L. Zou, X. Shen, Image-based concrete 

crack detection in tunnels using deep fully convolutional networks, Constr. Build. 
Mater. 234 (2020), 117367, https://doi.org/10.1016/j. 
conbuildmat.2019.117367. 
[122] X. Feng, L. Xiao, W. Li, L. Pei, Z. Sun, Z. Ma, H. Shen, H. Ju, M. Nakano-Miyatake, 

Pavement Crack Detection and Segmentation Method Based on Improved Deep 
Learning Fusion Model, Math. Probl. Eng. 2020 (2020) 1–22. 
[123] Q. Mei, M. Gül, A cost effective solution for pavement crack inspection using 

cameras and deep neural networks, Constr. Build. Mater. 256 (2020), 119397, 
https://doi.org/10.1016/j.conbuildmat.2020.119397. 
[124] F. Yang, L. Zhang, S. Yu, D. Prokhorov, X. Mei, H. Ling, Feature Pyramid and 

Hierarchical Boosting Network for Pavement Crack Detection, IEEE Trans. Intell. 
Transp. Syst. 21 (2020) 1525–1535, https://doi.org/10.1109/ 
TITS.2019.2910595. 
[125] A. Zhang, K.C.P. Wang, B. Li, E. Yang, X. Dai, Y. Peng, Y. Fei, Y. Liu, J.Q. Li, 

C. Chen, Automated Pixel-Level Pavement Crack Detection on 3D Asphalt 
Surfaces Using a Deep-Learning Network, Comput. Civ. Infrastruct. Eng. 32 
(2017) 805–819, https://doi.org/10.1111/mice.12297. 
[126] Y. Fei, K.C.P. Wang, A. Zhang, C. Chen, J.Q. Li, Y. Liu, G. Yang, B. Li, Pixel-Level 

Cracking Detection on 3D Asphalt Pavement Images through Deep-Learning- 
Based CrackNet-V, IEEE Trans. Intell. Transp. Syst. 21 (2020) 273–284, https:// 
doi.org/10.1109/TITS.2019.2891167. 
[127] H. Kim, J. Lee, E. Ahn, S. Cho, M. Shin, S.H. Sim, Concrete crack identification 

using a UAV incorporating hybrid image processing, Sensors (Switzerland). 17 
(2017) 1–14, https://doi.org/10.3390/s17092052. 
[128] T. Yamaguchi, S. Hashimoto, Practical image measurement of crack width for real 

concrete structure, Electron. Commun. Japan. 92 (2009) 1–12, https://doi.org/ 
10.1002/ecj.10151. 
[129] M.R. Jahanshahi, S.F. Masri, C.W. Padgett, G.S. Sukhatme, An innovative 

methodology for detection and quantification of cracks through incorporation of 
depth perception, Mach. Vis. Appl. 24 (2013) 227–241, https://doi.org/10.1007/ 
s00138-011-0394-0. 
[130] R.S. Adhikari, O. Moselhi, A. Bagchi, Image-based retrieval of concrete crack 

properties for bridge inspection, Autom. Constr. 39 (2014) 180–194, https://doi. 
org/10.1016/j.autcon.2013.06.011. 
[131] Q.Z. Huangpeng, W.W. Huang, Y. Lu, Automatic crack length measurement of 

concrete structure based on image processing, in: Adv. Mater. Res., Trans Tech 
Publications Ltd, 2014: pp. 728–731. doi: 10.4028/www.scientific.net/ 
AMR.1030-1032.728. 

Construction and Building Materials 356 (2022) 129238

[132] P. Miao, T. Srimahachota, Cost-effective system for detection and quantification 

of concrete surface cracks by combination of convolutional neural network and 
image processing techniques, Constr. Build. Mater. 293 (2021), 123549, https:// 
doi.org/10.1016/j.conbuildmat.2021.123549. 
[133] X. Xu, X. Zhang, Crack detection of reinforced concrete bridge using video image, 

J. Cent. South Univ. 20 (2013) 2605–2613, https://doi.org/10.1007/s11771-013- 
1775-5. 
[134] O. Celik, C.-Z. Dong, F.N. Catbas, Computer vision–based human comfort 

assessment of stadiums, J. Perform. Constr. Facil. 34 (2020) 04020005, https:// 
doi.org/10.1061/(asce)cf.1943-5509.0001345. 
[135] D. Feng, M.Q. Feng, E. Ozer, Y. Fukuda, A vision-based sensor for noncontact 

structural displacement measurement, Sensors (Switzerland). 15 (2015) 
16557–16575, https://doi.org/10.3390/s150716557. 
[136] S. Mahdizadehaghdam, A. Panahi, H. Krim, Sparse generative adversarial 

network, Proc. - 2019 Int. Conf. Comput. Vis. Work. ICCVW 2019. (2019) 
3063–3071. doi: 10.1109/ICCVW.2019.00369. 
[137] H. Maeda, T. Kashiyama, Y. Sekimoto, T. Seto, H. Omata, Generative adversarial 

network for road damage detection, Comput. Civ. Infrastruct. Eng. 36 (2021) 
47–60, https://doi.org/10.1111/mice.12561. 
[138] A. Radford, L. Metz, S. Chintala, Unsupervised representation learning with deep 

convolutional generative adversarial networks, 4th Int. Conf. Learn. Represent. 
ICLR 2016 - Conf. Track Proc. (2016) 1–16. doi: 10.48550/arXiv.1511.06434. 
[139] M. Mirza, S. Osindero, Conditional Generative Adversarial Nets (2014) 1–7. 

http://arxiv.org/abs/1411.1784. 
[140] N. Souly, C. Spampinato, M. Shah, Semi Supervised Semantic Segmentation Using 

Generative Adversarial Network, Proc. IEEE Int. Conf. Comput. Vis. (2017-Octob 
(2017)) 5689–5697, https://doi.org/10.1109/ICCV.2017.606. 
[141] S. Yokoyama, T. Matsumoto, Development of an Automatic Detector of Cracks in 

Concrete Using Machine Learning, Procedia Eng. 171 (2017) 1250–1255, https:// 
doi.org/10.1016/j.proeng.2017.01.418. 
[142] X. Peng, X. Zhong, C. Zhao, A. Chen, T. Zhang, A UAV-based machine vision 

method for bridge crack recognition and width quantification through hybrid 
feature learning, Constr. Build. Mater. 299 (2021), 123896, https://doi.org/ 
10.1016/j.conbuildmat.2021.123896. 
[143] L.C. Chen, G. Papandreou, I. Kokkinos, K. Murphy, A.L. Yuille, DeepLab: Semantic 

Image Segmentation with Deep Convolutional Nets, Atrous Convolution, and 
Fully Connected CRFs, in, IEEE Trans. Pattern Anal. Mach. Intell. (2018) 
834–848, https://doi.org/10.1109/TPAMI.2017.2699184. 
[144] Y. Gao, P. Zhai, K.M. Mosalam, Balanced semisupervised generative adversarial 

network for damage assessment from low-data imbalanced-class regime, Comput. 
Civ. Infrastruct. Eng. 36 (2021) 1094–1113, https://doi.org/10.1111/ 
mice.12741. 
[145] Y. Zheng, Y. Gao, S. Lu, K.M. Mosalam, Multistage semisupervised active learning 

framework for crack identification, segmentation, and measurement of bridges, 
Comput. Civ. Infrastruct. Eng. 37 (9) (2022) 1089–1108. 

20
```
