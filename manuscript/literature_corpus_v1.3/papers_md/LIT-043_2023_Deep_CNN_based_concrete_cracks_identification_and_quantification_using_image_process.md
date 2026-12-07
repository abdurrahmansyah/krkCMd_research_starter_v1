---
paper_id: "LIT-043"
original_filename: "2023 Deep CNN-based concrete cracks identification and quantification using image processing techniques.pdf"
original_relative_path: "papers/2023 Deep CNN-based concrete cracks identification and quantification using image processing techniques.pdf"
original_pdf_sha256: "fe5007f84cf12e1305d62d062f004aa704c43ea28c35dd59ee03c4ebce3d8743"
title: "Deep CNN-based concrete cracks identification and quantification using image processing techniques"
authors: "Madhuri Gonthina; Renuka Chamata; Jhanshi Duppalapudi; Venkat Lute"
year: 2023
journal_or_conference: "Asian Journal of Civil Engineering"
doi: "10.1007/s42107-022-00526-9"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Asian Journal of Civil Engineering (2023) 24:727–740 
https://doi.org/10.1007/s42107-022-00526-9

RESEARCH

Deep CNN‑based concrete cracks identification and quantification 
using image processing techniques

Madhuri Gonthina1 · Renuka Chamata1 · Jhanshi Duppalapudi1 · Venkat Lute1

Received: 22 August 2022 / Accepted: 15 October 2022 / Published online: 29 October 2022 
© The Author(s), under exclusive licence to Springer Nature Switzerland AG 2022

Abstract
In evaluating the quality of concrete structures, cracks play a significant role in determining the structure’s safety, applica-
tion, and durability. Manual quality checks are more susceptible to human error and take longer to complete. As a result, 
utilizing computer algorithms to see fissures and identify problems in concrete structures is now the recommended method. 
The current research focuses on developing the deep convolutional neural network (CNN) model to identify the crack/defect. 
Subsequently, the quantification of cracks has been determined using the image processing method by building the Python 
source code. The suggested CNN architecture is developed using the VGG16 model and was trained on a pre-build-up dataset 
of 40,000 images of the pixel size of 227 × 227; the results are obtained with an accuracy of 94.6%. Manually 280 images 
are collected irrespective of pixel size and distance between the surface and the source with known crack width are utilized 
in an image processing technique. The comparison between the test results of this technique and the measurements obtained 
by actual physical use of a crack microscope is considered to ensure the effectiveness of the planned digital image processing 
(DIP) systems. The quantification results obtained through Image processing with the percentage of accuracy vary from 65 
to 98% by comparison with the measurements gained by the real physical way.

Keywords  Crack detection · Deep learning · Convolutional Neural Network (CNN) · VGG16 · Width measurement · 
Python

Introduction

Engineering structures like buildings, bridges, and towers 
are often subjected to cyclic loading resulting in fatigue 
stress, which leads to the cracks that usually initiate at the 
microscopic level on the structure’s surface (Mohan & 
Poobal, 2018). Conventional human-based crack detection 
method relies on trained inspectors to find cracks on the 
surface of a concrete structure based on their expertise and 
years of experience (Li & Zhao, 2019). For concrete bridges 
to remain structurally sound and reliable, it is essential to 
detect cracks on bridge decks (Prasanna et al., 2014). Cracks 
in reinforced concrete significantly impact its lifespan 
because they provide an accessible channel for aggressive 
chemicals to reach the reinforcement and initiate corro-
sion. Therefore, crack identification is an important part 

 *	 Madhuri Gonthina 
	
gonthina.madhuri@gvpce.ac.in

1	
Department of Civil Engineering, Gayatri Vidya Parishad 
College of Engineering (A), Visakhapatnam 530048, India

of damage evaluation (Silva et al., 2018). Computer vision 
techniques have been proven effective in automated image-
based crack detection approaches for their non-contact, high 
precision, and good real-time performance. Their use has 
become a research issue in recent decades (Soni 2019).

Deep learning has sparked much interest in recent years. 
The development of deep learning architectures, which offer 
greater and higher levels of representation, was made possi-
ble by rising computing capability (Arel et al., 2010). Kaveh 
& A Khalegi (1998) used artificial neural networks for dif-
ferent types of concrete mixtures to predict the strength of 
concrete. Kaveh and Servati (2001) employed a backpropa-
gation algorithm evaluation of the maximum deflection, 
weight, and design of double-layer grids. Iranmanesh and 
Kaveh (1999) also employed gradient‐based neural networks 
for structural optimization. Kaveh et al., (2001) studied the 
prediction of moment-rotation characteristics for semi-rigid 
connections using BP neural networks. Kaveh et al., (2001) 
used neural networks and genetic algorithms for the opti-
mal design of transmission towers. Rofooei et al., (2011) 

Vol.:(0123456789)
1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
728
	
Asian Journal of Civil Engineering (2023) 24:727–740

Fig. 1   AI, ML, DL and CNN

estimated the vulnerability of the concrete moment resisting 
frame structures using artificial neural networks.

A neural network architecture specifically designed for 
image recognition is the convolutional neural network 
(CNN) (LeCun et al., 1998). The MNIST handwritten 
digit identification benchmark (Ciregan et al., 2012), the 
Google StreeView house number (SVHN) data set (Good-
fellow et al., 2013), and the German traffic sign recognition 
benchmark (Cireşan et al., 2011) are only a few benchmark 
problems where outstanding performance of CNNs has been 
reported. CNNs are multilayer neural network architectures 
that employ convolutional layers for local receptive fields 
and pooling layers for invariance with respect to small geo-
metric deformations.

Convolutional neural networks have shown a strong capa-
bility for feature extraction and target detection and have 
been used in structural health monitoring (SHM) (Oliveira 
et al., 2012). CNN, in general, is a more powerful and accu-
rate method of solving classification problems (Avendaño 
2020), whereas other NNs are used for regression problems. 
Figure 1 shows the representation of artificial intelligence 
(AI), machine learning (ML), deep learning (DL), and con-
volution neural network (CNN).

Digital image processing has a broad spectrum. It has 
varied applications, such as remote sensing via satellites 
and other spacecraft image transmission. It automates the 
inspection of industrial path storage for business appli-
cations, medical processing, radars, and acoustic image 
processing robotics. Digital image is composed of a finite 
number of elements, each of which has a particular value 
at a particular location (Munawar et al., 2021). These 

1 3

elements are referred to as picture elements, image ele-
ments, and pixels. A pixel is most widely used to denote 
the elements of a digital image. It provides accurate results 
compared to the conventional manual method (Feng et al., 
2017). Image classification and segmentation are applied 
through multiple techniques, e.g., object detection, local-
ization, or recognition tasks in many applications, such 
as face recognition. Civil structure damage detection is 
also one of the most important research areas of image 
classification and segmentation (Ali et al., 2022). Many 
methods have been established based on image processing 
techniques, including edge detection, Hough transform, 
image segmentation, identification and detection of feature 
points, the digital image correlation (DIC) method, and 
photogrammetry (Hamishebahar et al., 2022). Therefore, 
in the present study, the application of CNNs has been 
used for crack detection, whereas crack quantification is 
measured by image processing technique.

Organization

The outline of this paper is as follows: Sect. 1 antici-
pates the significance of DL in crack detection. Section 2 
describes an overview of related work in crack detec-
tion. Section 3 elaborates on structural health monitoring 
and methodology adopted for crack detection. Sect. 3.1 
discusses crack detection using CNN architecture, Sec-
tion  3.1.1 discusses details of the dataset used, and 
Sect. 3.1.2 discusses the VGG16 model in CNN. Sec-
tion 3.2 provides information regarding cracks, Sect. 3.2.1 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 003

```text
729
Asian Journal of Civil Engineering (2023) 24:727–740	

explains crack width measurement, and Sect. 3.2.2 dis-
cusses the image processing technique and width meas-
urement. Sect. 4 provides the results and discussion, and 
Sect. 5 provides the conclusion and future scope.

Related work

Yuan et al., (2021) proposed a framework based on CNN 
(convolutional neural network) and digital image processing 
to monitor crack propagation length. A crack tip-detection 
algorithm was established to locate the crack tip accurately 
and was used to calculate the length of the crack. Silva and 
Lucena, (2018) presented a review of CNN implementation on 
civil structure crack detection. Dong et al., (2020) established 
a CNN model to accurately identify microseismic events and 
blasts. Dais et al., (2021) examined deep learning techniques 
for crack detection on images from masonry walls. It is the first 
implementation of deep learning for pixel-level crack segmen-
tation on masonry surfaces. Mohammed (2021) focused on 
developing three open-source CNN models, and it is trained 
using 40,000 images and tested for crack detection. The per-
formance of three different convolutional neural networks 
(CNN) models was subsequently assessed. Yiyang (2014) have 
proposed a crack detection algorithm based on digital image 
processing technology. They obtained information about the 
crack image by pre-processing, image segmentation, and fea-
ture extraction.

Alazani et al., (2021) have used DIP (digital image process-
ing) to perform crack detection and geometry measurements 
like angle, length, and width by building a MATLAB code. 
Image processing and failure pattern recognition techniques 
were employed by suitable machine learning algorithms and 
validated the techniques using Python programming (Aravind 
et al., 2021). The images were used from basalt fiber-rein-
forced polymer/glass fiber-reinforced polymer and steel bar 
beams when subjected to a four-point static bending test. They 
employed six machine learning classifiers, and the failures in 
the structures were classified into three classes: flexure, shear, 
and compression. It was found that among the six classifiers 
used, the support vector classifier gave the best performance 
with 100% accuracy in identifying the failure patterns.

Many researchers used CNN for feature extraction and tar-
get detection in structural health monitoring. The present novel 
technique combines target detection with the quantification 
of a given crack. The novel system will effectively monitor 
civil infrastructure’s structural health since crack identification 
is insufficient in most structures. In the present work, crack 
detection is done using deep CNN with 40,000 images, and 
subsequently, crack quantification is measured by image pro-
cessing. Thus, measured crack width is validated with manu-
ally collected 280 images measured by crack microscope.

Methodology

SHM (structural health monitoring) is a routine inspection 
procedure used to track the performance and qualities of 
civil structures. Its primary purpose is to assess changes 
in the civil structure, develop a maintenance strategy, and 
take appropriate action in response to structural anoma-
lies. However, there are numerous methods for monitoring 
structural health. Damage detection is a physical distur-
bance that affects and weakens the features of the struc-
ture. A crack is typically seen as a flaw capable of caus-
ing considerable delamination and implications. Cracks 
are one of the factors that impact the structural condition 
of highways, subways, bridges, buildings, dams, tunnels, 
monuments, and other structures (Li & Zhao, 2019).

This paper uses advanced computer techniques such as 
deep convolutional neural networks to detect cracks. In 
addition, to crack identification, the width of the crack is 
measured using images taken by a crack microscope and 
image processing. These photos have cracks and crack-
like noise, which is minimized using CNN techniques 
in Python software. Then, a CNN network was trained 
on a huge dataset of tagged crack images to accomplish 
reliable crack identification and utilized to determine the 
crack region. A step-by-step procedure of crack detection 
by CNN is explained in Fig. 2. The suggested model's 
architecture is described in Sect. 3, and the procedure of 
preparing training datasets and crack area detection results 
are discussed. Following that, image processing is used to 
determine the crack width.

Crack detection using deep convolutional neural 
networks

The convolutional neural network (CNN), invented in 
the 1980s, is one of the most established, advanced, and 
commonly used deep learning (DL) techniques. However, 
the concept gained a foothold as machines' processing 
power in computation and database retrieval and storage 
improved. Later, CNNs were effectively utilized for clas-
sifiers and surpassed computer vision applications. They 
are a feed-forward network with numerous convolutional, 
pooling, and fully connected layers that require many data 
to train. In computer vision, CNN identifies characteris-
tics by integrating values from the image pixels. CNN, 
in general, is a more powerful and accurate method of 
solving classification problems. For cases where datasets 
are restricted, and image inputs are not required, ANN 
remains dominating. The limitation of CNN is that it 
requires parameter tuning.

CNN architecture

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 004

```text
730
	
Asian Journal of Civil Engineering (2023) 24:727–740

Fig. 2   The methodology adopted for crack detection using DCNN

Fig. 3   CNN architecture

The CNN architecture comprises convolution, pooling, 
and full connection layers. The CNN architecture is shown 
in Fig. 3.

	 (i)	 Convolution layer. The objective of the convolu-

tional layer is to recognize and examine the proper-
ties of the input. They can allow them to distinguish 
between low-level elements like edges and lines and 
high-level features like objects and shapes. The first 
layer’s extract edges and patterns, which are inferior 
characteristics.

1 3

	 (ii)	 Pooling layer. The pooling layer, sandwiched 

between two convolutional layers, functions as a fun-
nel, reducing the amount of reporting and disclosure. 
The middle layers extract features such as object 
shape and color, whereas the higher layers extract 
features such as full objects. Since their purpose is to 
produce a result concerning message categorization 
(using the output data from the pooling/convolutional 
layer), there might be numerous layers depending on 
how sophisticated the system needs.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 005

```text
731
Asian Journal of Civil Engineering (2023) 24:727–740	

	 (iii)	 Full Connection layer: The fully connected layers 

are usually the last few layers used to summarize 
information. The features extractor layer's final out-
put is fed into a fully connected neural network for 
classification or a bounding box and pixel classifica-
tion layer for segmentation.

Building the dataset

CNN is a data-driven methodology in which to acquire 
the desired findings, a large amount of data are required. 
Before training the CNN model, the researchers used an 
online source to retrieve pre-built crack images on concrete 
surfaces, including huge fissures and photos with minor 
cracks. This dataset contains 40,000 images, comprising 
20,000 crack images as shown in Fig. 4 and 20,000 non-
crack images as shown in Fig. 5, each measuring 227 × 227 
pixels. The procedure is split into three parts, the training 
step, the validation step, and the test step. To deploy the 
cross-validation concept of 80% for training and 20% for val-
idation, these crack images were separated into two groups: 
positive (crack images) and negative (non-crack images). 

Training the model  During training, batches of data pass 
through the model according to a set batch size from input 
to output through the hidden layers. When all the batches of 
the training set have gone through the model, it is said that 
the model has completed an epoch. (Mohammed, 2021). 
After this, the model provides an output in the form of a 
probability. This probability represents the likelihood of 
the image being part of the "positive" labeled group or the 
"negative" labeled group. The error between the prediction 
and the true label is the loss. To study the loss of all the ele-
ments, we use a loss function.

Fig. 4   Sample images of 20,000 crack images (positive)

Validation step  The validation step uses different data (vali-
dation set) from that used to train the model and performs a 
similar action as in training. The model creates predictions 
on the data and compares the results to the actual labels. The 
validation step results give metrics for the network's loss 
and accuracy after each epoch to evaluate how the model is 
progressing.

The images from the structure were captured using a 
phone camera and subjected to the image pre-processing 
process and further analysis. About 280 photos are manually 
taken using a crack microscope to measure crack width and 
resized into 227 × 227 pixels.

VGG16 architecture

Because of its uniform architecture, VGG16 has been iden-
tified as the highest-performing model in CNN for image 
processing. VGGNet-16 is a model in CNN that consists of 
16 layers in total, as shown in Fig. 6, including 13 convo-
lutional layers and three fully connected layers. The image 
dimension that is fed into the network is 227 × 227x3. The 
first two layers have 64 channels of 3 × 3 filter size as pad-
ding, followed by a max pool layer of stride (2,2), two layers 
with 256 filter size convolution layers, and filter size (3, 3). 
All of that is followed by a stride (2, 2) max pooling layer 
that is the same as the preceding layer. There are two con-
volution layers with filter sizes of 3 and 3 and a 256 filter. 
Following it, there are two sets of three convolution layers 
and a max pool layer. Each has 512 filters of the same size 
(3, 3) and padding. This image is then fed into a two-layer 
convolution stack.

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
732
	
Asian Journal of Civil Engineering (2023) 24:727–740

Fig. 5   Sample images of 20,000 non-crack images (negative)

Cracks

Cracks are small dark lines that emerge on the surface of a 
solid material where it has split but has not separated. Mate-
rial shrinkage and expansion, shifting foundations, prema-
ture drying, overloading, hydrostatic pressure, uneven blend, 
swelling soil, inadequate soil bearing, creep damage, settle-
ment, and farming can all cause cracks on any concrete sur-
face. Fatigue cracks, block cracks, edge cracks, longitudinal 
cracks, transverse cracks, and reflection cracks are the most 
common types of cracks. The naked eye can see cracks as 

Fig. 6   VGG16 architecture

1 3

simple flaws. However, a tiny crack might grow into a larger 
and more dangerous problem. Because of the complicated 
texture pattern in the background, some cracks are difficult 
to see. As shown in Table 1, different types of cracks have 
different diameters, such as hairline cracks, which have a 
width of 0.1 mm and can be spotted on a clean background 
but are hard to observe with lighting variation. According to 
the IS 456:2000 code width conditions, the risk groups are 
classified below. If the width exceeds 0.3 mm, maintenance 
work will begin, and if the width is between 0.3 mm and 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 007

```text
733
Asian Journal of Civil Engineering (2023) 24:727–740	

Table 1   Classification of cracks based on width IS:456-2000

Type of cracks
Width of cracks
Risk type

Thin
 < 0.2 mm
Low risk
Medium
0.2 mm–0.3 mm
Medium risk
Wide
 > 0.3 mm
High risk

0.2 mm, we will monitor the trend. Cracks that are less than 
0.2 mm in diameter are deemed low risk.

Manual crack width measurement

Observing crack width changes is one of the techniques 
used to monitor structural damages due to ground move-
ments, and several instruments are used to monitor crack 
width changes. A crack microscope is a high-quality product 
measuring crack widths in concrete and other materials. It 
is a very simple, graduated × 50 microscope with internal 
illumination. It allows the user to quickly determine width 
by counting the number of graduated graticules on the scaled 
lens and calculating the value. The instrument is a micro-
scope that has a calibrated graticule (scale). The graticule is 
seen through the eyepiece when the instrument is focused 

Fig. 7   Images collected using a crack microscope

on the concrete surface; it appears as though the scale is on 
the crack, allowing the user to precisely measure the crack's 
width. Figure 7 shows the images collected for measuring 
crack width using the crack microscope.

Image processing technique used for crack detection 
and width measurement

The basic architecture for crack detection via image pro-
cessing presented in this section is represented in Fig. 8. 
The main advantage of image-based crack detection is 
that it offers more accurate results than traditional manual 
approaches.

The difficulty of crack detection processing is entirely 
dependent on the image size. The steps in the image pro-
cessing technique are as follows: (1) High-resolution images 
of the target component are first obtained using a camera 
or other imaging tool. (2) After the image acquisition, 
the images are subsequently pre-processed, including fil-
ters, segmentation, and other techniques to remove noise 
and shadows. (3) The image is then converted to grayscale 
or binary form if the specific crack detection method is 
required. (4) The resultant image is applied to the crack 

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Type of cracks | Width of cracks | Risk type |
| --- | --- | --- |
| Thin | &lt; 0.2 mm | Low risk |
| Medium | 0.2 mm–0.3 mm | Medium risk |
| Wide | &gt; 0.3 mm | High risk |

## PDF Page 008

```text
734
	
Asian Journal of Civil Engineering (2023) 24:727–740

Fig. 8   Sequence of steps in image processing

Fig. 9   The results of image binarization

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 009

```text
735
Asian Journal of Civil Engineering (2023) 24:727–740	

Fig. 10   The results of skeletonization

detection procedure, which uses image processing tech-
niques like edge detection, segmentation, or pixel analysis 
to highlight or segment the cracked part in the image. (5) 
Parameter estimation involves calculating the specific prop-
erties of the detected crack, such as its width. Such measures 
help in making decisions regarding the severity of a crack.

Crack width measurement and  classification by  sever‑
ity  Image binarization Fig. 9 shows the results of image bina-
rization. It divides the image into black/white pixels to sepa-
rate the cracks and non-cracks within the image.

Skeletonize Fig. 10 shows the results of the skeletoniza-
tion. It extracts the central skeleton of the crack. The crack’s 
progression is visible. By drawing a line parallel to the crack’s 
direction of propagation at the pixel on the skeleton, the 
crack’s width can be determined.

Edge detection In edge detection, it extracts the outline of 
the crack. In the skeleton, a line perpendicular to the crack 
propagation direction and the crack outline is used to find the 
crack width.

Results and discussion

Detection of the crack using CNN

This section consists of the results of the evaluation of the pro-
posed method for crack detection using deep CNN architecture 
in Python source code. Table 2 summarizes the architecture 
and its related model used for crack detection. The important 
parameters used to assess the performance of network designs 
are F1-Score, precision, and recall. These metrics are used to 
measure the accuracy of crack classification. The accuracy of 
CNN is highly related to the depth of the network.

The evaluation of the network is based on the values of 
precision, recall, and F1 score. These metrics are given as:

Table 2   Deep convolutional neural network method for crack detection

Precision =
TP
TP + FP,

Precision =
TP
TP + FN ,

F1Score = 2 × Precision × Recall

Precision + Recall
,

where TP, FP, TN, and FN correspond to true positive, 
false positive, true negative, and false negative, respectively. 
Figure 11 shows the results of the images that detect cracks 
using deep CNN architecture.

Quantification of crack width using microscope 
and image processing technique

The manual measurement of micro-cracks relies on the skill 
and experience of the inspector, thus being a subjective 
measurement to some extent. The measurements manually 
made have an error caused by the human factor. By com-
paring the measured and the estimated values, the error is 
expected to decrease with increasing crack width. Table 3 
shows the results of the crack detection using original 
images for some sample images. After crack detection the 
crack width has been given by image processing technique. 
The % accuracy has been showed for best images. The quan-
tification of cracks has been done through a technique called 
image processing using Python code. The features extracted 
are crack detection and crack width for different concrete 
surfaces. A total of 280 images have been captured through 
Mobile Camera.

Table 4 shows the information regarding the image pro-
cessing method. The accuracy for determining the crack 
width measurement is in the range of 65–98%. The accuracy 

Method
Features
Domain
Dataset
Device/Source
Results

CNN
Crack Detection
Concrete
20,000 crack and 20,000 non-crack images,
222 × 227 Pixels
Public Dataset
Precision = 84.13%
Recall = 92.09%
F-measure = 87.9%

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 2

| Method | Features | Domain | Dataset | Device/Source | Results |
| --- | --- | --- | --- | --- | --- |
| CNN | Crack Detection | Concrete | 20,000 crack and 20,000 non-crack images,<br>222 × 227 Pixels | Public Dataset | Precision = 84.13%<br>Recall = 92.09%<br>F-measure = 87.9% |

## PDF Page 010

```text
736
	
Asian Journal of Civil Engineering (2023) 24:727–740

Fig. 11   Sample images that show the detection of cracks through deep CNN

is less due to varied distance between the concrete surface 
and camera.

Table 5 summarizes the results of crack width of the 
sample image through image processing w.r.to the change 
in the distance between the camera and the surface and 

1 3

constant pixel size. The result shows that there is a vari-
ation in the error w.r.to change in the distance between 
camera and the surface. Therefore, it is concluded that 
error can be reduced with constant pixel size and a fixed 
distance between the concrete surface and camera. Thus, 

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 011

```text
737
Asian Journal of Civil Engineering (2023) 24:727–740	

Table 3   Results of crack detection and crack width using image processing

Original 
crack width 

Crack width 

by using 

% 
Accuracy 

Original Image 
Crack Detected Image 

by 
Microscope 

image 
processing 

(mm) 

(mm) 

 

0.6 
0.57 
95.0 

 

 

0.99 
0.96 
97.0 

 

 

0.86 
0.81 
94.2 

 

1.4 
1.3 
92.9 

  

 

0.78 
0.76 
97.4 

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

### Detected grid for Table 3

| Original Image | Crack Detected Image | Original<br>crack width<br>by<br>Microscope<br>(mm) | Crack width<br>by using<br>image<br>processing<br>(mm) | %<br>Accuracy |
| --- | --- | --- | --- | --- |
|  |  | 0.6 | 0.57 | 95.0 |
|  |  | 0.99 | 0.96 | 97.0 |
|  |  | 0.86 | 0.81 | 94.2 |
|  |  | 1.4 | 1.3 | 92.9 |
|  |  | 0.78 | 0.76 | 97.4 |

## PDF Page 012

```text
738
	
Asian Journal of Civil Engineering (2023) 24:727–740

Table 3   (continued)

 

0.46 
0.43 
93.5 

 

 

 

0.5 
0.46 
92.0 

 

 

 

 

0.82 
0.8 
97.6 

 

 

 
0.56 
0.51 
91.1 

 

 

0.38 
0.34 
89.5 

 

 

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 012: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 013

```text
739
Asian Journal of Civil Engineering (2023) 24:727–740	

Table 4   The information regarding the proposed method

Method
Features
Domain
Dataset
Device/Source
Results

Image Processing
Crack detection and width measurement
Concrete
280 images
Mobile Camera
Accuracy = 65–98%

the proposed method can further be developed by consid-
ering more parameters like pixel size, distance between 
the camera and surface of the concrete, day light etc., to 
improve its accuracy.

Conclusion and future scope

Crack identification is carried out using a deep convolution 
neural network, and a concrete crack is quantified using 
image processing. The conclusion of the study is as follows:

1.	 The accuracy obtained through the algorithm proves that 
a CNN is especially powerful in image classification as 
it can automatically learn certain features from many 
images. The accuracy of the CNN has yet to be improved 
to reduce the number of false positives.
2.	 The quantification shows that the percentage of accuracy 
obtained through image processing varies from 65 to 
98% in comparison with the actual physical measure-
ments.
3.	 To increase the accuracy, few images were collected 
with constant pixel size and a fixed distance between 
the concrete surface and camera. It has resulted in better 
accuracy. The proposed method can further be devel-
oped by considering more parameters to improve its 
accuracy.

Future scope

The extension for this project in the future is followed by 
gathering a huge number of datasets with different crack 
widths to train and test the CNN algorithm for accurate 
results. Estimating parameters like length and depth of 

Table 5   Results of images that are collected w.r.to pixel size and dis-
tance

Distance between 
the camera and 
surface (m)

Original width by 
microscope (mm)

Width by image 
processing (mm)

% Error

0.1
0.6
0.7
16.6
0.25
0.72
20
0.5
0.54
10
0.75
0.44
26.66
1
0.6
0

cracks plays a major role in detailing the severity of cracks 
on the concrete surface.

Author contributions  Authors 1, 2, 3 and 4 wrote the entire manu-
script. All authors reviewed the manuscript

Funding  There is no funding for this work.

Declarations 

Competing interests  The authors declare no competing interests.

Conflict of interest  On behalf of all co-authors, the corresponding au-
thor hereby confirms that there is no conflict of interest.

References

Alazawi, D. A., Hammoudi, Z. S., & Mohammed, M. N. (2021). 

Crack detection and geometry measurements using digital 
image processing. Diyala Journal of Engineering Sciences, 
14(1), 11–23.
Ali, R., Chuah, J. H., Talip, M. S. A., Mokhtar, N., & Shoaib, M. 

A. (2022). Structural crack detection using deep convolutional 
neural networks. Automation in Construction, 133, 103989.
Aravind, N., Nagajothi, S., & Elavenil, S. (2021). Machine learning 

model for predicting the crack detection and pattern recogni-
tion of geopolymer concrete beams. Construction and Building 
Materials, 297, 123785.
Arel, I., Rose, D. C., & Karnowski, T. P. (2010). Deep machine learn-

ing-a new frontier in artificial intelligence research [research fron-
tier]. IEEE Computational Intelligence Magazine, 5(4), 13–18.
Avendaño, J. C. (2020). Identification and quantification of concrete 

cracks using image analysis and machine learning.
Cireşan, D., Meier, U., Masci, J., & Schmidhuber, J. (2011). A Com-

mittee of Neural Networks for Traffic Sign Classification. The 
2011 International Joint Conference on Neural Networks (pp. 
1918–1921). IEEE: Piscataway.
Ciregan, D., Meier, U., & Schmidhuber, J. (2012). Multi-Column 

Deep Neural Networks for Image Classification. 2012 IEEE 
Conference on Computer Vision and Pattern Recognition (pp. 
3642–3649). IEEE: Piscataway.
Dais, D., Bal, I. E., Smyrou, E., & Sarhosis, V. (2021). Automatic 

crack classification and segmentation on masonry surfaces using 
convolutional neural networks and transfer learning. Automation 
in Construction, 125, 103606.
Dong, L. J., Tang, Z., Li, X. B., Chen, Y. C., & Xue, J. C. (2020). 

Discrimination of mining microseismic events and blasts using 
convolutional neural networks and original waveform. Journal 
of Central South University, 27(10), 3078–3089.
Feng, C., Liu, M. Y., Kao, C. C., & Lee, T. Y. (2017). Deep active 

learning for civil infrastructure defect detection and classifica-
tion. Computing in Civil Engineering, 2017, 298–306.

1 3

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Method | Features | Domain | Dataset | Device/Source | Results |
| --- | --- | --- | --- | --- | --- |
| Image Processing | Crack detection and width measurement | Concrete | 280 images | Mobile Camera | Accuracy = 65–98% |

### Detected grid for Table 5

| Distance between<br>the camera and<br>surface (m) | Original width by<br>microscope (mm) | Width by image<br>processing (mm) | % Error |
| --- | --- | --- | --- |
| 0.1 | 0.6 | 0.7 | 16.6 |
| 0.25 |  | 0.72 | 20 |
| 0.5 |  | 0.54 | 10 |
| 0.75 |  | 0.44 | 26.66 |
| 1 |  | 0.6 | 0 |

## PDF Page 014

```text
740
	
Asian Journal of Civil Engineering (2023) 24:727–740

Goodfellow, I. J., Bulatov, Y., Ibarz, J., Arnoud, S., & Shet, V. 

(2013). Multi-digit number recognition from street view 
imagery using deep convolutional neural networks. arXiv. 
https://​doi.​org/​10.​48550/​arXiv.​1312.​6082
Hamishebahar, Y., Guan, H., So, S., & Jo, J. (2022). A comprehen-

sive review of deep learning-based crack detection approaches. 
Applied Sciences, 12(3), 1374.
Iranmanesh, A., & Kaveh, A. (1999). Structural optimization by gradi-

ent-based neural networks. International Journal for Numerical 
Methods in Engineering, 46(2), 297–311.
Kaveh, A., & Khalegi, A. (1998). Prediction of strength for concrete 

specimens using artificial neural networks. Advances in engineer-
ing computational technology. 165–171.
Kaveh, A., & Servati, H. (2001). Design of double layer grids using 

backpropagation neural networks. Computers & Structures, 
79(17), 1561–1568.
Kaveh, A., Elmieh, R., Servati, H. (2001). Prediction of moment-rota-

tion characteristic for semi-rigid connections using BP neural 
networks.
LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-

based learning applied to document recognition. Proceedings of 
the IEEE, 86(11), 2278–2324.
Li, S., & Zhao, X. (2019). Image-based concrete crack detection using 

convolutional neural network and exhaustive search technique. 
Advances in Civil Engineering, 2019, 1.
Mohammed, M. A., Han, Z., & Li, Y. (2021). Exploring the detection 

accuracy of concrete cracks using various CNN models. Advances 
in Materials Science and Engineering, 2021, 1.
Mohan, A., & Poobal, S. (2018). Crack detection using image pro-

cessing: a critical review and analysis. Alexandria Engineering 
Journal, 57(2), 787–798.
Munawar, H. S., Hammad, A. W., Haddad, A., Soares, C. A. P., & 

Waller, S. T. (2021). Image-based crack detection methods: a 
review. Infrastructures, 6(8), 115.

1 3

Oliveira, H., & Correia, P. L. (2012). Automatic road crack detection 

and characterization. IEEE Transactions on Intelligent Transpor-
tation Systems, 14(1), 155–168.
Prasanna, P., Dana, K. J., Gucunski, N., Basily, B. B., La, H. M., Lim, 

R. S., & Parvardeh, H. (2014). Automated crack detection on 
concrete bridges. IEEE Transactions on Automation Science and 
Engineering, 13(2), 591–599.
Rofooei, F. R., Kaveh, A., & Farahani, F. M. (2011). Estimating the 

vulnerability of the concrete moment resisting frame structures 
using artificial neural networks. Intrenational Journal of Optimi-
zation in Civil Engineering., 1(3), 433–448.
Silva, W. R. L. D., & Lucena, D. S. D. (2018). Concrete cracks detec-

tion based on deep learning image classification. Proceedings, 
2(8), 489.
Soni, A. N. (2019). Crack detection in buildings using convolutional 

neural Network. Journal for Innovative Development in Pharma-
ceutical and Technical Science, 2(6), 54–59.
Yiyang, Z. (2014). The Design of Glass Crack Detection System Based 

on Image Preprocessing Technology. 2014 IEEE 7th Joint Inter-
national Information Technology and Artificial Intelligence Con-
ference (pp. 39–42). IEEE: Piscataway.
Yuan, Y., Ge, Z., Su, X., Guo, X., Suo, T., Liu, Y., & Yu, Q. (2021). 

Crack length measurement using convolutional neural networks 
and image processing. Sensors, 21(17), 5894.

Publisher's Note  Springer Nature remains neutral with regard to 
jurisdictional claims in published maps and institutional affiliations.

Springer Nature or its licensor (e.g. a society or other partner) holds 
exclusive rights to this article under a publishing agreement with the 
author(s) or other rightsholder(s); author self-archiving of the accepted 
manuscript version of this article is solely governed by the terms of 
such publishing agreement and applicable law.

Content courtesy of Springer Nature, terms of use apply. Rights reserved.
```

## PDF Page 015

```text
Terms and Conditions
 
Springer Nature journal content, brought to you courtesy of Springer Nature Customer Service Center GmbH (“Springer Nature”).
 
Springer Nature supports a reasonable amount of sharing of  research papers by authors, subscribers and authorised users (“Users”), for small-
scale personal, non-commercial use provided that all copyright, trade and service marks and other proprietary notices are maintained. By
accessing, sharing, receiving or otherwise using the Springer Nature journal content you agree to these terms of use (“Terms”). For these
purposes, Springer Nature considers academic use (by researchers and students) to be non-commercial.
 
These Terms are supplementary and will apply in addition to any applicable website terms and conditions, a relevant site licence or a personal
subscription. These Terms will prevail over any conflict or ambiguity with regards to the relevant terms, a site licence or a personal subscription
(to the extent of the conflict or ambiguity only). For Creative Commons-licensed articles, the terms of the Creative Commons license used will
apply.
 
We collect and use personal data to provide access to the Springer Nature journal content. We may also use these personal data internally within
ResearchGate and Springer Nature and as agreed share it, in an anonymised way, for purposes of tracking, analysis and reporting. We will not
otherwise disclose your personal data outside the ResearchGate or the Springer Nature group of companies unless we have your permission as
detailed in the Privacy Policy.
 
While Users may use the Springer Nature journal content for small scale, personal non-commercial use, it is important to note that Users may
not:
  

use such content for the purpose of providing other users with access on a regular or large scale basis or as a means to circumvent access
control;
use such content where to do so would be considered a criminal or statutory offence in any jurisdiction, or gives rise to civil liability, or is
otherwise unlawful;
falsely or misleadingly imply or suggest endorsement, approval , sponsorship, or association unless explicitly agreed to by Springer Nature in
writing;
use bots or other automated methods to access the content or redirect messages
override any security feature or exclusionary protocol; or
share the content in order to create substitute for Springer Nature products or services or a systematic database of Springer Nature journal
content.
 
In line with the restriction against commercial use, Springer Nature does not permit the creation of a product or service that creates revenue,
royalties, rent or income from our content or its inclusion as part of a paid for service or for other commercial gain. Springer Nature journal
content cannot be used for inter-library loans and librarians may not upload Springer Nature journal content on a large scale into their, or any
other, institutional repository.
 
These terms of use are reviewed regularly and may be amended at any time. Springer Nature is not obligated to publish any information or
content on this website and may remove it or features or functionality at our sole discretion, at any time with or without notice. Springer Nature
may revoke this licence to you at any time and remove access to any copies of the Springer Nature journal content which have been saved.
 
To the fullest extent permitted by law, Springer Nature makes no warranties, representations or guarantees to Users, either express or implied
with respect to the Springer nature journal content and all parties disclaim and waive any implied warranties or warranties imposed by law,
including merchantability or fitness for any particular purpose.
 
Please note that these rights do not automatically extend to content, data or other material published by Springer Nature that may be licensed
from third parties.
 
If you would like to use or distribute our Springer Nature journal content to a wider audience or on a regular basis or in any other manner not
expressly permitted by these Terms, please contact Springer Nature at
  

1.

2.

3.

4.
5.
6.

onlineservice@springernature.com
 
```
