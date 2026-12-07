---
paper_id: "LIT-053"
original_filename: "2024 CNN-Transformer hybrid network for concrete dam crack patrol inspection.pdf"
original_relative_path: "papers/2024 CNN-Transformer hybrid network for concrete dam crack patrol inspection.pdf"
original_pdf_sha256: "fea0a08a51dfcd564daeac115ce2d0473e555f28281c392f5900a184c9127613"
title: "CNN-Transformer hybrid network for concrete dam crack patrol inspection"
authors: "Mingchao Li"
year: 2024
journal_or_conference: "Automation in Construction"
doi: "10.1016/j.autcon.2024.105440"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Automation in Construction 163 (2024) 105440

Contents lists available at ScienceDirect 

Automation in Construction 

journal homepage: www.elsevier.com/locate/autcon 

CNN-Transformer hybrid network for concrete dam crack patrol inspection 

Mingchao Li a, Jingyue Yuan a, Qiubing Ren a,*, Qiling Luo b, Junen Fu c, Zhitang Li d 

a State Key Laboratory of Hydraulic Engineering Intelligent Construction and Operation, Tianjin University, Tianjin 300350, China 
b Guangdong Provincial Key Laboratory of Durability for Marine Civil Engineering, College of Civil and Transportation Engineering, Shenzhen University, Shenzhen 
518060, China 
c China Railway Construction Bridge Engineering Bureau Group Co., Ltd., Tianjin 300300, China 
d Poly Changda Engineering Co., Ltd., Guangzhou 510620, China   

A R T I C L E I N F O  

A B S T R A C T  

Regular patrol inspection of concrete dams can detect cracks at an early stage. However, conventional crack 
segmentation models based on deep learning (DL) are difficult to be deployed in resource-constrained mobile 
devices due to the large number of parameters. This paper describes a lightweight semantic segmentation model, 
termed as CrackTrNet, for images of concrete dam cracks. CrackTrNet is a hybrid U-shaped model based on 
convolutional neural network (CNN) and Vision Transformer. The CNN is adopted to extract low-level visual 
features and the Transformer focuses on learning the global contextual information. The results demonstrate that 
its segmentation accuracy can reach 97.60%, while the model size is only 34.86 MB, which is 66.12%–87.85% 
lower than that of current mainstream DL-based models. To make the model more practical, a crack inspection 
mobile application (APP) is developed using Android Studio. The integration of lightweight CrackTrNet and APP 
can effectively assist the intelligent inspection of dam cracks to ensure structural safety.   

Keywords: 
Dam patrol inspection 
Crack detection 
Lightweight hybrid network 
Transformer 
Convolutional neural network 
Mobile application 

1. Introduction 

As a large-scale civil infrastructure, the concrete dam plays an 
important and irreplaceable role in flood control and mitigation, power 
generation, ecological environmental protection, etc. However, during 
construction and long-term operation of the dam, its surface is prone to 
cracking caused by high loading capacity, irregular construction, and 
long-term exposure to the atmosphere and water environment. The 
presence of cracks can seriously affect the functionality, durability, and 
safety of dams [1]. There are numerous cases of operational accidents in 
hydraulic engineering due to cracks at home and abroad, such as the 
Tsuge Dam in China and the Dale Dyke Reservoir in the UK [2]. To 
ensure the safe operation of dams, we need to carry out safety man­
agement. Patrol inspection is an important part of dam safety manage­
ment, through which cracks can be detected in time so that remedial 
measures can be taken. In patrol inspection of the dam, cracks are 
usually manually sketched and recorded [1]. However, such method is 
time-consuming, labor-intensive, affected by the environment, and 
reliant on engineering experience, which makes it difficult to guarantee 
the reliability of the results. Additionally, paper-based records are 
cumbersome to save, check, and retrieve. Therefore, it is urgent to 
present a method to assist patrol inspection of dam cracks, which can 

* Corresponding author. 
E-mail address: qbren@tju.edu.cn (Q. Ren).  

automatically identify cracks and record crack information. 

To assist patrol inspection of dam cracks, automatic detection 
methods based on digital image processing (DIP) technology are often 
utilized in engineering practice, such as threshold segmentation [3,4] 
and edge detection algorithm [5,6]. These methods can automatically 
extract the crack shape, which improve the accuracy and efficiency of 
crack detection, while still require manual iterative adjustment of pa­
rameters [7]. When applied to practical crack detection, due to the 
interference of noise such as shadows and uneven light, DIP has poor 
robustness and generalization [8]. 

In recent years, thanks to the significant improvement of the 
computing power of the computing platform, the image segmentation 
method based on deep learning (DL) has gradually emerged, especially 
neural networks represented by convolutional neural networks (CNNs) 
have made breakthroughs in object detection, image classification, and 
semantic segmentation [9–14]. Compared with DIP, DL-based methods 
automatically perform end-to-end high-level feature extraction instead 
of the manual, which provides a great leap in performance and effec­
tiveness [15]. However, as the research progressed, it was found that 
although the efficiency and accuracy of CNN have been improved a lot, 
it has limitations in encoding long-range locations due to convolutional 
operations. If the long-range feature combination is to be encoded, you 

https://doi.org/10.1016/j.autcon.2024.105440 
Received 9 June 2023; Received in revised form 20 April 2024; Accepted 22 April 2024   

Available online 29 April 2024
0926-5805/© 2024 Elsevier B.V. All rights reserved.
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
M. Li et al.                                                                                                                                                                                                                                       

need a large convolutional kernel. The amount of computation required 
through convolution to calculate the correlation between two positions 
increases with distance, which has a great impact on the reliability of 
scene segmentation [16]. To solve this problem, the attention mecha­
nism is integrated into the neural network [17,18], and has made a 
significant breakthrough in the field of computer vision (CV). The 
combination of attention mechanism and CNN can help to fit the rela­
tionship of long-range features. This is because the attention mechanism 
can focus on the position of the given information and assign corre­
sponding weights to it, thereby enhancing the useful features in the 
feature map and weakening the relatively useless features [19]. 

Although the accuracy of the model with attention mechanism is 
improved compared with the CNN model alone, the limitation of 
convolution hinders the further improvement of the segmentation per­
formance. Therefore, in recent years, Transformer [20] has been intro­
duced into the field of CV to compensate for the shortcomings of 
convolution. Transformer contains self-attention mechanism, residual 
feedforward network, and multi-headed attention mechanism, which 
has been widely employed in the field of natural language processing 
(NLP) [21,22]. Transformer has the advantages of capturing long-range 
dependencies in feature maps, which avoids the problem of CNNs that 
do not capture enough global information due to local bias and weight 
sharing. Compared with the common attention mechanism, Transformer 
exploits an encoder-decoder framework which uses self-attention and 
feedforward for encoding and decoding. The multi-head attention 
operation is very similar to the multi-convolutional kernel mechanism, 
but the difference is that the former establishes multiple attention re­
lationships for the same knowledge source. Many studies have applied 
Transformer to image semantic segmentation, such as TransUNet [23], 
Swin-Unet [24], UTCD-Net [25], and DTrC-Net [26]. In the task of crack 
segmentation, such modeling of global information can learn more 
complex feature representations [27], which helps the network model 
better understand the shape, size, and spatial relationships of cracks 
[28], thereby improving the segmentation performance [26,29]. 

Portable devices such as personal digital assistant and mobile phone 
utilized for dam inspection have limited computing power and memory. 
Therefore, to make the model portable in mobile devices, it is necessary 
to ensure the accuracy of segmentation and avoid large-scale resource 
occupation as much as possible. The introduction of Transformer 
significantly improves the segmentation accuracy, but it is difficult to 
deploy on resource-constrained mobile terminals due to its large number 
of parameters and slow inference speed. Therefore, we need to make the 
model lighter. Lightweight models have the characteristics of small 
number of parameters, low running cost, and less operation time, which 
can be rapidly deployed to mobile devices. CNN relied on translational 
invariance and local bias, has been widely employed in CV. However, 
the limited receptive field of CNN makes it difficult to capture global 
information, while Transformer, which can capture long-range de­
pendencies, outperforms CNN in many tasks of CV, but the disadvantage 
of the latter is that there is a huge computational loss due to the 
computation of global attention. Therefore, there have been many at­
tempts to combine CNN and Transformer to increase the accuracy of 
segmentation while reducing the computational complexity as much as 
possible. Some studies have introduced Transformer into CNN, such as 
Srinivas et al. [30] by using multi-head self-attention instead of 3 × 3 
convolution in ResNet Bottleneck to improve the performance in tasks 
such as classification and object detection. Some studies also introduced 
CNN into Transformer. Xiao et al. [31] improved accuracy, stability, and 
generalization, and accelerated convergence in downstream tasks by 
utilizing multiple 3 × 3 convolution kernels instead of stems in Vision 
Transformer (ViT). Inspired by the above studies, this paper presents a 
lightweight hybrid model, termed as CrackTrNet, which combines CNN 
trained by transfer learning (TL) with Transformer. The hybrid network 
is used as the encoder, so that the network can inherit the advantages of 
CNN and Transformer and retain the global and local features to the 
greatest extent. The cascaded upsampling is exploited as the decoder. 

Automation in Construction 163 (2024) 105440

After the feature concatenation in the decoding process, the depthwise 
separable convolution (DSC) is employed to replace the original 
convolution to further reduce the model parameters. The whole hybrid 
network is “U-shaped”, taking into account the segmentation accuracy 
while making the whole model lightweight. In addition, we developed a 
crack detection mobile application (APP) based on CrackTrNet for 
practical inspection of cracks in the dam. During the patrol inspection, 
the APP collects crack images and upload the inspection data to the 
system, and the system can return crack segmentation maps and the 
results of geometric features of cracks, such as length and width. 
Compared to traditional manual inspection, the integration of 
CrackTrNet and APP is more convenient, reducing manual intervention 
and increasing work efficiency. 

The remainer of this paper is organized as follows: Section 2 briefly 
introduces the development in the field of crack segmentation. Section 3 
elaborates the architecture and each module of CrackTrNet, TL strategy, 
the joint loss function Lfoce, and the evaluation metrics utilized in this 
study. Section 4 describes the dataset preparation process, training de­
tails, experimental results, and our APP using CrackTrNet based on 
Android. In Section 5, the summary and limitations of this study are 
carried out, and future work is prospected. 

2. Literature review 

The semantic segmentation of crack images has developed from 
classical DIP to DL and is still evolving and improving today. In this 
section, the development process of crack segmentation is briefly 
introduced, which is mainly divided into two stages: traditional DIP and 
DL-based semantic segmentation methods. DL-based methods mainly 
consist of CNN-based models and Transformer-based methods. 

2.1. Traditional DIP technology 

Crack detection in dams was initially done by manual, that is, mainly 
by inspectors observing the cracks, outlining their shape, measuring and 
recording the cracks that appeared. This method is inefficient and slow 
[32], which is difficult to complete periodic crack inspections. More­
over, the accuracy is low, and the conclusion is limited by subjective 
judgment. Therefore, intelligent methods are needed to assist the crack 
inspection. 

Later, crack detection based on traditional DIP methods emerged, 
such as threshold segmentation [3,4], edge detection [5,6], and 
morphological processing [33,34]. The principle of thresholding seg­
mentation is to divide the image into different regions according to 
different pixel gray levels [35]. For example, Zhang et al. [36], based on 
the idea of thresholding segmentation, found out the best segmentation 
threshold by iterating and distinguished the cracks from the back­
ground. However, the threshold segmentation algorithm is very sensi­
tive to noise and tends to ignore details, so it is usually exploited for 
coarse extraction of cracks. The edge detection algorithm, which takes 
advantage of the feature that the edges of the object have a significant 
change in gray value, detects the edges of cracks by gradient operator, 
and then obtains the feature information of cracks. Common edge 
detection operators include Canny, Sobel, and Roberts [35]. It is fast and 
accurate, but it may not be continuous and closed because the method 
detects points. The method based on morphological processing further 
improves the extraction of crack contour and features. Tang et al. [37] 
first used the histogram thresholding method to simply segment images, 
then utilized the morphological expansion and erosion operations to fill 
the small holes of cracks and remove the noise points, and finally ob­
tained more detailed boundaries of cracks by minimizing the objective 
function of the snake model. 

With the development of artificial intelligence technology, methods 
such as support vector machine (SVM) [38] and random forest (RF) [7] 
have emerged, which have also been applied to the field of crack 
detection. For example, Mir et al. [39] analyzed the effectiveness of 

2
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
M. Li et al.                                                                                                                                                                                                                                       

machine learning and SVM-based discriminant generation in crack 
detection. Peng et al. [40] proposed a RF-based detection method for 
pavement crack, which uses channel features and pairwise disparity 
features to form block information of crack image, and then utilizes the 
method of predicting local blocks in the framework of RF to obtain 
detection results. These methods further improve the efficiency of crack 
detection and the level of intelligence. However, these methods are 
usually used for crack detection and classification, and less employed for 
pixel-level semantic segmentation of crack images. 

DIP has contributed to the development of crack detection in dams, 
as well as the research and development of image semantic segmenta­
tion for cracks. However, it can only capture some low-level features of 
the image and cannot achieve pixel-level semantic segmentation. 
Especially when solving complex crack images with a lot of background 
noise, it is difficult for DIP to obtain stable and accurate results. 

2.2. Semantic segmentation methods based on DL 

With the rapid development of computer technology, DL-based 
methods for segmenting cracks on the surface of dams have gradually 
replaced DIP, such as fully convolutional networks (FCN) [41], U-Net 
[42] and its variant two-level U-Net [43] and UNet++ [44]. These CNN- 
based methods have achieved great success in the field of image seg­
mentation by continuously deepening the network layers to learn the 
features of images. However, due to the inherent limitations of con­
volutional operations, it is difficult to learn global information [32]. In 
recent years, researchers have introduced Transformer in NLP into the 
field of crack segmentation, and constructed networks such as Tran­
sUNet [23] and Swin-Unet [24]. The powerful modeling function in 
global context allows Transformer to meet or even exceed the perfor­
mance of CNNs in various image tasks [45], providing a completely new 
idea for semantic segmentation of images. 

2.2.1. CNN-based models 
The advent of CNN has greatly promoted the development of CV. 
Semantic segmentation is an important part of CV, and pixel-level se­
mantic segmentation is to complete the type recognition of each pixel. 
Zhang et al. [46] achieved DL-based pixel-level semantic segmentation 
of images for the first time by using FCN. Since then, CNNs have formally 
entered the field of crack segmentation. Liu et al. [47] constructed a U- 
shaped model (i.e., U-Net) in the form of an encoder-decoder to achieve 
pixel-level segmentation of crack images. Inspired by the U-Net model, 
Zhang et al. [48] proposed CrackUnet, changing the number of con­
volutional layers to obtain better segmentation performance. Chen et al. 
[49] proposed a DeepLabv3+ network, with the addition of a decoder 
module for recovering the object details. At the same time, DSC is 
employed to improve the running rate and robustness of the encoder and 
decoder networks, achieving the balance of accuracy and speed of image 
segmentation. Ren et al. [15] used VGG16 as the base model, utilized the 
structure of U-Net for the network construction, and trained on a self- 
made image dataset of cracks in hydraulic engineering and finally 
realized high-precision recognition and detection of cracks. Li et al. [50] 
performed pixel-level segmentation of cracks based on SegNet and 
calculated unidirectional crack width and crack area. Li et al. [51] 
proposed a real-time pixel-level automatic segmentation and quantifi­
cation method for underwater cracks of dams based on lightweight 
segmentation network LinkNet and two-stage hybrid TL. By introducing 
TL, the modeling cost and computational burden are greatly reduced. 
These studies exhibit that CNNs can achieve high-precision extraction of 
crack images. However, due to limitation of the size of the convolutional 
kernel, the use of CNNs purely can only capture short-range information, 
ignoring the long-range correlation of different features. To capture 
dependence information between different pixels, some studies have 
introduced attention mechanisms to improve the segmentation perfor­
mance of the model. Yu et al. [52] embedded the convolutional block 
attention mechanism module based on U-Net to improve the accuracy of 

Automation in Construction 163 (2024) 105440

crack extraction. Karaaslan et al. [53] applied attention-guided tech­
niques to SegNet to improve the detection and segmentation perfor­
mance of SegNet for infrastructure damage. Cui et al. [54] introduced 
the attention gate module into U-Net and improved segmentation per­
formance of U-Net by focusing on key regions and reconstructing the 
semantic information. Qu et al. [55] proposed a detection model of 
concrete pavement crack based on attention mechanism and lightweight 
cavity convolution. The capability of feature extraction was improved 
by adding spatial attention mechanism to the low convolutional layer. 
Yan et al. [56] proposed an encoder-decoder segmentation network 
CycleADC-Net, which introduced a dual-channel extraction module and 
attention mechanism to suppress irrelevant background information, 
providing a new idea for the detection of crack images under low-light 
conditions. Wang et al. [57] combined the feature pyramidal attention 
module and the global attention upsampling module to fuse features at 
different pyramidal scales to provide accurate pixel attention, resulting 
in better results. These studies combined with attention mechanism 
compensate for the deficiencies of CNNs to some extent, with high ef­
ficiency and accuracy, and can be utilized in image segmentation of 
cracks in the dam. 

CNNs have been widely exploited in CV, but it is undeniable that the 
limited perceptual field of CNNs [58] makes them good at acquiring 
local features but lack the ability to capture long-range dependencies. 
Even with the improvement of attention mechanism, the CNN-based 
model could only focus on some more important parts of the image, 
such as channels and space. To solve the limitations of CNNs, attention 
mechanisms for CNNs need to be designed to obtain a larger and more 
balanced attention map. Therefore, Transformer [20] was introduced 
into the field of CV. 

2.2.2. Transformers in CV 
The naturally long-range feature of Transformer [20] gives it a 
powerful capability for global context modeling. The global perceptual 
field brought by self-attention can handle information from different 
distances. The multi-head attention mechanism is able to capture more 
abundant information and ensures that the network can focus on the 
relationships between the global features in the image. Compared with 
CNN, Transformer retains more spatial information than CNN. Addi­
tionally, Transformer can handle features at different scales, achieving 
the fusion of multi-scale information. This helps the network to perform 
more comprehensive analysis and segmentation of crack images at 
different scales [59,60]. Dosovitskiy et al. [45] first proposed ViT, and 
Transformer formally entered the field of CV. ViT divides the original 
image into 16 × 16 image blocks, and then maps the image into a one- 
dimensional sequence as input. The excellent results of classification 
indicate the great potential of Transformer model in the field of CV. 
Swin-Unet [24] is the first pure Transformer-based U-shaped segmen­
tation network. The input image is segmented into non-overlapping 
image blocks and input into the Transformer-based encoder. The 
decoder completes the upsampling by fusing multi-scale features from 
the encoder through skip-connection to recover the spatial resolution of 
the feature map. Experiments present that Swin-Unet can obtain better 
segmentation accuracy [24]. Although the pure Transformer-based 
method achieves better accuracy, its computational complexity is 
large, especially in shallow networks. The larger the resolution of the 
feature map, the higher the computational complexity. Moreover, 
Transformer does not have the inductive bias of CNN, which is born for 
processing images, so it often requires larger datasets or stronger data 
augmentation to achieve better results. Therefore, the hybrid model of 
CNN and Transformer is currently a better choice based on both speed 
and accuracy. Given the intrinsic biases of CNNs, Asadi Shamsabadi 
et al. [61] proposed a ViT-based framework for crack detection on 
asphalt and concrete surfaces. The inter-image multi-range de­
pendencies were shown to significantly improve crack recognition. 
Zhang et al. [25] proposed a pixel-level crack segmentation network, 
UTCD-Net, by unifying Transformer, CNN, and the attention fusion 

3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 1. CrackTrNet network structure.  

module. UTCD-Net can capture both local and global features of cracks, 
which are helpful to detect thin and long cracks. Xiang et al. [26] pro­
posed a dual-encoder network fusing Transformers and CNN, DTrC-Net. 
DTrC-Net was tested using four publicly available fracture datasets and 
was found to produce better predictions than state-of-the-art networks. 
However, the detection speed of the method is slightly slower than other 
methods. Zhao et al. [62] presented a system for detecting damages in 
concrete dams. Since the damages usually have complex background 
and blurred boundaries, Swin Transformer blocks and coordinate 
attention modules were introduced to improve the ability of feature 
extraction. The improved algorithm exhibited a reasonably robust per­
formance for both small objects and a considerable detection effect. 
According to the complementary characteristics of CNN and Trans­
former, Wang et al. [29] proposed a dual-path network for pavement 
crack segmentation and achieved better performance. Wang et al. [63] 
proposed a novel SegCrack model for pixel-level crack segmentation, 
which utilized a Transformer encoder with hierarchical structure to 
generate multi-scale features. Moreover, SegCrack progressively 
upsampled and fused features from the deepest layer of the encoder 
through a top-down pathway with lateral connections. Yadav et al. [64] 
inserted a dual-stream Transformer module into a single 2D CNN layer 
for damage identification and crack detection. Through its two-way 
routes, precise views of local and global features at the pixel level 
could be obtained. TransUNet [23] effectively combines U-Net and 
Transformer, which not only treats image features as sequences for 
global encoding, but also makes good use of low-level features through 
U-shaped hybrid architecture. The decoder can recover local spatial 
information to enhance details [65]. Some studies have displayed that 
TransUNet can generate segmentation maps that are very similar to 
annotation masks by manual, and the performance of TransUNet is 
excellent [32]. However, we find that the structure of TransUNet can 
easily reach saturation in segmentation. The size of image blocks in the 
sequence is fixed, and due to the large amount of attention calculation 
and slow inference speed, the segmentation efficiency of TransUNet 
needs to be improved. Inspired by the above work, starting from the 
practical needs of crack inspection in dams, this paper constructs 
CrackTrNet based on Transformer and CNN. 

3. Methodology 

CrackTrNet (Fig. 1) is a lightweight “U-shaped” network, consisting 
of an encoder-decoder structure. The CNN-Transformer hybrid archi­
tecture is utilized as the encoder. CNN is exploited for low-level feature 
extraction, while Transformer is employed to encode the image block 
from the CNN feature map into a sequence for extracting the global 
context. Cascaded upsampling is used as the decoder, which is then 
combined with high resolution maps from CNN for accurate localization. 
DSC could reduce model parameters after feature concatenation. Due to 
the limitation of data volume, TL strategy is utilized to train and test the 
images to achieve fast and high accuracy of crack images in dams. 

3.1. CNN-Transformer hybrid as the encoder 

This section introduces the encoder structure of the lightweight 
model CrackTrNet. The encoder of CrackTrNet has Transformer to 
enhance the modeling capability of the global context. However, due to 
the lack of attention to the bottom details, the use of Transformer simply 
cannot achieve high accuracy in the segmentation of small objects such 
as dam cracks. Thus, CrackTrNet proposes to first employ CNN to extract 
feature from the input image in the encoder and achieve more accurate 
and lighter network construction by the combination of CNN and 
Transformer. Feature extraction by CNN can be divided into three 
stages, and the task of extracting the bottom features is completed by 
each stage of downsampling. The image extracted by the second stage is 
serialized, and then the serialized blocks are input to the Transformer. 
The performance of CrackTrNet is improved by utilizing Transformer, 
obtaining long-range dependence in low-resolution images by its 
encoder-decoder structure. CrackTrNet passes features from each stage 
in the encoder to the cascaded upsampling through skip-connection. The 
existence of the skip-connection strengthens the connection between the 
encoder and decoder, restores the details lost in the downsampling, re­
tains high-level features, and improves segmentation performance. In 
fact, CrackTrNet utilizes a hybrid encoder of CNN-Transformer to 
improve the ability to segment crack images, reduce the number of 
parameters of the model, and take into account the accuracy and 
lightweight of the model. 

4
```

## PDF Page 005

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 2. VGG19 used in the encoder.  

Fig. 3. Schematic diagram of Transformer.  

3.1.1. Low-level details extracted by CNN 
CrackTrNet utilizes CNN-Transformer hybrid encoder to extract 
feature information. CNN is employed to capture the local dependencies 
in the input image through a set of trainable filters. These filters move 
over the input image and convert it into a feature map. The operation of 
convolution is shown in Eq. (1). 

( ∑

)

j
*wl
j + bl

(1) 

xl

j = f

xl−1

j

where xl−1

j 
is the output feature of the (l-1)-th layer, xl

j is the output 

feature of the l-th layer, wl

j is the convolutional weight of the l-th layer, bl

j 
is the bias of the l-th layer, * represents the operation of convolution, and 
f(⋅) represents the activation function. 

VGG19 [66] is a classic DL model with multiple convolutional and 
pooling layers, which are organized hierarchically and can gradually 
extract features at different levels of images, from low-level edges and 
textures to high-level semantic information. In this case, CrackTrNet 
chooses VGG19 and improves it to extract the bottom details of the crack 
images. VGG19 contains 19 hidden layers, including 16 convolutional 
layers and 3 fully connected (FC) layers. The structure of the network is 
very neat, and it uses 3 × 3 convolution and 2 × 2 max pooling. The 
encoder of CrackTrNet removes the FC of VGG19 and divides the 
downsampling into three stages, as illustrated in Fig. 2. The size of the 
input image is 224 × 224. The features are output at each stage and 

gradually higher-level features of the object are extracted. Finally, fea­
tures are extracted three times, and the output size of the feature maps 
are 112 × 112, 56 × 56, and 28 × 28, respectively. The number of image 
channels is adjusted to 512 by 1 × 1 convolution on the last feature map. 

Choosing VGG19 and improving it for low-level detail extraction is 
because the convolutional layer of VGG19 has excellent feature extrac­
tion capabilities, effectively capturing low-level features in images such 
as crack edges. These low-level details are crucial for crack segmentation 
tasks, as cracks typically have complex shape features. Moreover, 
VGG19 has been pre-trained on large-scale image datasets, learning rich 
representations of image features. By leveraging pre-trained weights 
through TL, training of the crack segmentation network can be accel­
erated, which helps to improve the generalization ability of the model 
and can effectively extract features of crack images. Also, the convolu­
tional layers in VGG19 employ parameter sharing, which means the 
network model has relatively fewer parameters, improving the param­
eter efficiency and transferability. 

3.1.2. Global contexts encoded by transformer 
Due to the advantage of Transformer, it can combine low-level fea­
tures more intensively and produce better segmentation accuracy. 
However, the attention mechanism brings the problem of increasing 
computation. To balance both the number of parameters and the accu­
racy of the segmentation, CrackTrNet inputs the features extracted by 

5
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 4. Depthwise separable convolution.  

the second stage of downsampling from CNN into Transformer. We carry 
out this design because CNN can obtain richer local information of the 
cracks, while Transformer after the second stage can help get global 
features from the feature map. We find that CrackTrNet can both speed 
up the inference and effectively extract global contextual information 
from the feature map. 

The schematic diagram of Transformer is illustrated in Fig. 3, 
including position encoding, multi-head attention mechanism, and layer 
normalization (LN) [20]. The embedded patches included in Trans­
former [23,45] can transform image tasks into sequence tasks, capturing 
the relationships between positions in the input sequence, and simul­
taneously considering the information from all positions in the input 
sequence [67,68]. Transformer compensates for the shortcomings of 
traditional CNN structures in capturing the relationships between 
distant pixels in images, which helps to segment accurately in cases such 
as cross and reticulated cracks. We first reshape the feature map ob­
tained in the second stage (x ∈RH × W × C, H × W = the resolution of the 
input, and C = number of channels) into flat 2D patch sequences 

({xi

p ∈Rp2⋅C| i = 1, …, N}, patch size = P × P, and N = H×W

p2 , where N is the 

number of image patches). The features are mapped into d-dimensional 
embedding space by trainable linear projection. The formula of the slice 
embedding is shown in Eq. (2). Learning positional embeddings and 
adding positional embeddings to patch embeddings can obtain infor­
mation of the spatial positional of patches. 

[

]

+ Epos
(2) 

yinput =

x1

pE; x2

pE; …; xn

pE

p is the patch extracted by 
the CNN, E is the linear projection, Epos is the location embedding, and n 
is the patch number. 

where yinput is the input of Transformer, xn

Multi-head self-attention [32] enables the model to focus on different 
parts of the image and understand the global dependencies between 
different patches. Multiple q, k, and v vectors in the multi-head form 
matrices Q, K, and V, respectively. Each combination is computed in 
parallel and then stitched together in the channel dimension [31]. In this 
attention, different heads are able to learn different kinds of features 
from different subspaces at different locations. The presence of multi- 
layer perceptron, which consists of input layer, output layer, and at 
least one hidden layer, can achieve global perception. The neurons in 
each hidden layer of the network can receive information from all the 
neurons in the preceding hidden layers, and then output the information 
to all the neurons in the subsequent hidden layers after processing. In the 
multi-layer perceptron, the neurons in adjacent layers are usually con­
nected to each other by “FC layers”. The encoder of Transformer consists 
of several multi-head self-attention (MSA) layers and several multi-layer 
perceptron (MLP) blocks (Eqs. (3) and (4)). The information of de­
pendencies between patches is finally fed into MLP to make the corre­
sponding decisions [69]. The output of Transformer of l-th layer can be 
expressed as follows: 

z'

l = MSA(LN(zl−1) ) + zl−1
(3)  

(

(

) )

z'

+ z'

l
(4) 

zl = MLP

LN

l

where MSA(⋅) is the multi-head self-attention operation, MLP(⋅) is 
the multi-layer perceptron operation, LN(⋅) is the LN, and zl is the image 
representation encoded by the l-th layer. 

3.2. Cascaded CNN as the decoder 

The decoder of the network combines high-resolution features 
skipped from the encoder and a cascaded upsampling, fusing multi-scale 
information of features to improve segmentation accuracy. Each of the 
decoder blocks consists of a 2 × upsampling, a feature fusion, a 3 × 3 
DSC, and a rectified linear unit (ReLU). Feature fusion can fuse features 
skipped from CNN and features from upsampling together, which can 
preserve the high-level features of the image and improve the perfor­
mance of image segmentation, as shown in Eq. (5). 

F' = Fskip ⊕Fde
(5)  

where Fskip and Fde are features obtained by skipped features and 
decoder, respectively. ⊕is the feature concatenate, and F' is the new 
feature. 

As the number of layers increases, the number of parameters also 
increases. To adapt to the resource-constrained mobile devices, a 3 × 3 
DSC, which is illustrated in Fig. 4, is exploited after feature fusion in the 
decoder. It decomposes the original convolution into depthwise convo­
lution and pointwise convolution. The convolution is performed sepa­
rately for each input channel by using depthwise convolution, while a 
pointwise convolution consisting of a 1 × 1 convolution combines the 
feature maps from the previous steps to generate a new feature map by 
the weighted direction of the depth, making the convolution more 
efficient. When the size of the input map is X × X × M, the size of the 
convolutional kernel is k × k, and the size of the output map is X × X ×
N, the number of parameters by using original convolution is k × k × M 
× N, while the number of parameters by using DSC is k × k × M + M × N, 
that is, the number of parameters becomes 1

k2 of the original. 
Compared to conventional convolution, DSC significantly reduces 
computational cost with little impact on accuracy [70]. Its nature of 
fewer parameters to some extent reduces the complexity of the model 
and brings some advantages in terms of floating point operations 
(FLOPs). By adopting DSC in the CrackTrNet decoder, we obtain a 
lighter model, effectively improving the computational efficiency of the 
decoder. The lightweight structure of the model facilitates the deploy­
ment of CrackTrNet on the mobile terminal to complete the patrol in­
spection of cracks in dams. 

N + 1

After each block of upsampling decoder, the length and width of the 
feature maps are doubled and the number of channels is reduced to half. 

6
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
M. Li et al.                                                                                                                                                                                                                                       

After passing all decoder blocks, the length and width are half of the 
original image. Finally, the final result is obtained by the upsampling 
layer and the 3 × 3 convolutional layer. 

3.3. Transfer learning strategy 

Model training based on DL in the field of CV usually requires a large 
amount of labeled data. However, labeled data of crack images is scarce 
in the field of image recognition and detection of dam cracks, and it also 
takes a lot of time to train a large number of images to complete the 
model construction. To solve the problem of small amount of data, 
achieve the goals of shortening training time and improving segmenta­
tion accuracy, this paper adopts the TL strategy. TL is a machine learning 
method that utilizes existing knowledge to solve problems that are 
different from the original field but related to the field [71], which is 
increasingly applied to small sample datasets [72]. In the field of CV, TL 
is usually embodied as pre-trained models, which are trained on a large 
dataset. By importing the underlying weights of the pre-trained models 
by large datasets, we can improve the accuracy of the model with small 
datasets and also significantly save training time of our model. 

In the encoding process of this study, VGG19 [73] trained by Google 
on the ImageNet dataset, is employed as the initial weight model. Since 
the number of layers and parameters of VGG19 are not changed during 
the encoding process, it does not affect the knowledge transfer of the 
pre-trained model. By using VGG19 as the feature extractor for low-level 
details of crack images in the model, and loading the weights pre-trained 
on the large-scale image dataset ImageNet, the parameters from the pre- 
trained model with feature commonality are transferred to the feature 
extraction of CNN in CrackTrNet, and some other parameters of the 
model are fine-tuned as the model is trained. The introduction of TL not 
only speeds up the training of the model, but also improves segmenta­
tion accuracy and reduces parameters. 

3.4. Joint loss function Lfoce 

The loss function is a function that measures the degree of differences 
between the predicted value f(x) and the true value of Y. The smaller the 
loss, the better the robustness of the model. Pixel-level segmentation of 
crack images is essentially a problem of binary classification of unbal­
anced samples. The loss function commonly exploited to solve such 
problems is the cross-entropy loss function. However, in crack images of 
the dam, cracks usually occupy only a small part of the image, that is, the 
number of pixels in the negative samples (i.e., the background) is much 
higher than that in the positive samples (i.e., the cracks). The presence of 
problems of class imbalance would reduce segmentation ability of the 
model. Using only one loss function will have the problem of loss 
saturation and often fail to achieve better results. The combination of 
two loss functions, however, allows diversity in the loss of segmentation, 
while enabling better learning of images for crack segmentation, 
focusing on training of difficult samples and alleviating the negative 
effects of foreground imbalance in samples. In this paper, a new joint 
loss function Lfoce is defined, which makes the loss have diversity. Lfoce 
consists of two independent loss functions, including Focal loss (Eq. (6)) 
[74] and Dice loss (Eq. (7)) [75]. The calculation of Lfoce is given by Eq. 
(8), which combines two types of loss functions to provide joint 
optimization. 

LFocal(y,̂ p) = −αt(1 −pt)γlog(pt)

{̂ p,
if y = 1

(6)  

pt =

1 −̂ p,
otherwise

LDice(y,̂ p) = 1 −
2ŷp + 1
y +̂ p + 1
(7)  

Lfoce(y,̂ p) = 0.5LFocal(y,̂ p) + 0.5LDice(y,̂ p)
(8)  

Automation in Construction 163 (2024) 105440

where LFocal and LDice are Focal loss and Dice loss, respectively, ̂p is the 
estimated probability of the model, y is the label, corresponding to 0 and 
1 in the binary classification, and Lfoce is the joint loss function we 
construct. 

3.5. Model performance evaluation 

This paper evaluates the performance of the model in terms of crack 
segmentation and model complexity. For the former, six metrics of 
quantitative evaluation include Precision (P), Recall (R), Accuracy 
(Acc), F1 score (F1), Intersection over Union (IoU), and Mean Inter­
section over Union (MIoU). The metrics are introduced as follows: 

Precision =
TP
TP + FP
(9)  

Recall =
TP
TP + FN
(10)  

Accuracy =
TP + TN
TP + FN + FP + TN
(11)  

F1 score = 2 × Precision × Recall

Precision + Recall
(12)  

IoU =
TP
TP + FN + FP = Area(SR ∩GT)

Area(SR ∪GT)
(13)  

∑
N

IoUi

i=1

N
(14)  

MIoU =

where TP, TF, FP, and FN are true positive, true negative, false positive, 
and false negative samples, respectively, which are utilized to evaluate 
correctly predicted or incorrectly predicted images with positive and 
negative labels. Area(⋅) represents the area of a specific part of the 
image, SR and GT are segmentation result and ground truth, SR ∩GT 
denotes the intersection of the image, and SR ∪GT represents the union 
of the two. N represents the category of the prediction, which is taken as 
2 (background and crack) in this paper. 
In order to measure the complexity of the model, FLOPs [76], model 
size, and model parameters (Params) are introduced in this paper. FLOPs 
can be considered as the amount of computation to measure the 
complexity of the model, which is shown in Eq. (15). The number of 
model parameters refers to how many parameters the model contains, 
which determines the size of the model and affects the amount of 
memory during model inference. The calculation of model parameters is 
shown in Eq. (16). 

FLOPs = [(Ci × kw × k) + (Ci × kw × kh −1) + 1 ] × C0 × W × H
(15)  

Params = C0 × (kw × kh × Ci + 1)
(16)  

where C0 is the number of output channels, Ci is the number of input 
channels, kw and kh denote the width and height of the convolution 
kernel, + 1 represents the bias, and W and H are the width and height of 
the feature map, respectively. 

4. Experimental study 

In this section, the experiment is described in detail. Specifically, the 
preparation process and preprocessing of the crack dataset are intro­
duced. The selection of the number of Transformer layers (NTL) and the 
parameters of the experimental hardware and software settings during 
the training are studied. The results of CrackTrNet and other models are 
discussed. In Section 4.5, the mobile APP for deploying the CrackTrNet 
to Android mobile devices is introduced, as well as the specific use of the 
APP. 

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 5. Samples of dataset and labels.  

Fig. 6. Image preprocessing.  

Table 1 
Test configuration.  

Experimental 
condition 

Detailed configuration description 

The software 

Operating system: Windows 11 Programming language: 

Python 3.6 
DL frameworks: Keras and TensorFlow 
The hardware platform 
Central Processing Unit: 12th Gen Intel® Core™ i7- 

environment 

12700F (25 M Cache) 
Single P-core Max/Base Clock Speed: 4.9/2.1 GHz 
Graphics Processing Unit: NVIDIA® GeForce RTX™ 

3060Ti (8 GB GDDR6) 
Random Access Memory Size: 16 GB Hard Disk Drive 

Capacity: 2 TB  

Table 2 
Influence of different layers of Transformer on accuracy results.  

Performance metric 
4 
6 
8 
10 
12 
14 

Acc (%) 
97.46 
97.47 
97.60 
97.37 
97.49 
97.36 
R (%) 
88.83 
88.87 
85.81 
85.74 
86.29 
87.96 
P (%) 
89.69 
89.73 
93.35 
91.61 
92.14 
89.68 
MIoU (%) 
87.88 
88.92 
89.10 
88.29 
88.79 
88.46 
IoU (%) 
80.60 
80.66 
80.87 
79.50 
80.38 
79.87 
F1 (%) 
89.26 
89.30 
89.42 
88.58 
89.12 
88.81 

Note: Boldface indicates the best performance. 

4.1. Dataset preparation and preprocessing 

To verify the performance of CrackTrNet, this paper collected 1,242 
crack images taken on the surface of a real-world concrete dam and 
made a dataset of crack images, which contained various types of cracks, 

8
```

### Detected grid for Table 1

| Experimental | Detailed configuration description |
| --- | --- |
| condition |  |
| The software | Operating system: Windows 11 Programming language: |
| environment | Python 3.6 |
|  | DL frameworks: Keras and TensorFlow |
| The hardware platform | Central Processing Unit: 12th Gen Intel® Core™ i7- |
|  | 12700F (25 M Cache) |
|  | Single P-core Max/Base Clock Speed: 4.9/2.1 GHz |
|  | Graphics Processing Unit: NVIDIA® GeForce RTX™ |
|  | 3060Ti (8 GB GDDR6) |
|  | Random Access Memory Size: 16 GB Hard Disk Drive |
|  | Capacity: 2 TB |

### Detected grid for Table 2

| Performance metric | 4 | 6 | 8 | 10 | 12 | 14 |
| --- | --- | --- | --- | --- | --- | --- |
| Acc (%) | 97.46 | 97.47 | 97.60 | 97.37 | 97.49 | 97.36 |
| R (%) | 88.83 | 88.87 | 85.81 | 85.74 | 86.29 | 87.96 |
| P (%) | 89.69 | 89.73 | 93.35 | 91.61 | 92.14 | 89.68 |
| MIoU (%) | 87.88 | 88.92 | 89.10 | 88.29 | 88.79 | 88.46 |
| IoU (%) | 80.60 | 80.66 | 80.87 | 79.50 | 80.38 | 79.87 |
| F1 (%) | 89.26 | 89.30 | 89.42 | 88.58 | 89.12 | 88.81 |

## PDF Page 009

```text
M. Li et al.                                                                                                                                                                                                                                       

Table 3 
Effect of different layers of Transformer on lightweight results.  

Performance metric 
4 
6 
8 
10 
12 
14 

FLOPs (×106) 
67.75 
77.19 
86.63 
96.06 
105.50 
114.94 
Number of epochs 

21 
20 
11 
18 
17 
23 

reaching 
convergence 

Note: Boldface indicates the best performance. 

such as diagonal cracks, cross cracks, reticulated cracks, transverse 
cracks, and wide cracks. It also contained crack images with background 
noise, uneven illumination, non-crack interference, and other complex 
scenes. The images were resized into 224 × 224 pixels and were labeled 
by LabelMe [77]. Some images in the dataset and their labels are illus­
trated in Fig. 5. 

To weaken the useless information and enhance the useful infor­
mation in the images for more accurate crack segmentation, the images 
were preprocessed before being input into the network. Specific image 
processing included histogram equalization, Gaussian filter, gamma 
correction, and data augmentation. Histogram equalization transforms 
the histogram of the original image into a balanced form, which in­
creases the dynamic range of differences in gray values between pixels, 
thereby enhancing the contrast of the images. When Gaussian filter 
smoothed pixels, pixels at different positions in the neighborhood were 
given different weights, smoothing the image while retaining more of 
the overall gray distribution characteristics of the image. The gamma 
correction was exploited to improve dark details. Simply put, through 
non-linear transformation, from the linear response of the exposure in­
tensity, the image became closer to the response of the human eyes, that 
is, the exposed or dark image was corrected to highlight the shape of the 
crack and facilitate segmentation. Data augmentation employed 
methods such as rotating, flipping, stretching, and cropping images to 
expand the dataset, and the model was trained using a larger dataset, 
which could improve the generalization ability and effectively alleviate 

Automation in Construction 163 (2024) 105440

the overfitting of the model. In this paper, the data augmentation was 
used to expand the amount of data to 9,936. Fig. 6 presents the com­
parison of images before and after preprocessing. 

4.2. Implementation details 

This experiment was implemented in the framework of Tensorflow, 
and the hardware platform and software environment are presented in 
Table 1. 

The images were resized to 224 × 224, and we divided the labeled 
dataset according to the ratio of 7:2:1 into three parts: training set, 
validation set, and test set. The batch size was set to 8, the learning rate 
of the adaptive moment estimation (Adam) optimizer was considered as 
10−3, and other parameters were in the framework. The training process 
was divided into two stages. In the first stage, the number of epochs was 
set equal to 30, the learning rate was 0.001, and the early stopping, 
which could prevent the model from over-fitting, saved the best model 
weight and generally set the listening object as “validation-loss”, was not 
employed to train the model. Based on the first stage, the number of 
epochs was set equal to 30 in the second stage, and early stopping was 
added with an initial learning rate of 0.001, while the scaled learning 
rate was set as 0.05. In cases where the training loss was not further 
reduced, the learning rate was automatically adjusted. 

Transformer mainly relies on the NTL of encoders to influence re­
sults. It is easy to cause underfitting of the algorithm when the layers are 
too shallow, and if the network is too deep, it will lead to overfitting. To 
find the optimal NTL, we set the NTL to 4, 6, 8, 10, 12, and 14 by using 
the control variable method, and tested the losses for different layers. 
The results are exhibited in Tables 2 and 3. It can be seen from Table 2 
that by changing the layers, Acc, MIoU, IoU, and F1 have increased 
between 4 and 8 layers. After 8 layers, metrics such as Acc, MIoU, IoU, 
and F1 have decreased compared to 8 layers. From Table 3, as the NTL 
increased, the value of FLOPs gradually increased and the number of 
epochs that reached convergence decreased first and then increased. 

Fig. 7. Results from different epochs.  

9
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 009: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Performance metric | 4 | 6 | 8 | 10 | 12 | 14 |
| --- | --- | --- | --- | --- | --- | --- |
| FLOPs (×106) | 67.75 | 77.19 | 86.63 | 96.06 | 105.50 | 114.94 |
| Number of epochs | 21 | 20 | 11 | 18 | 17 | 23 |
| reaching |  |  |  |  |  |  |
| convergence |  |  |  |  |  |  |

## PDF Page 010

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 8. Results from different models.  

Table 4 
Accuracy results based on different models.  

Model 
Acc 
(%) 

R (%) 
P (%) 
MIoU 

IoU 
(%) 

F1 
(%) 

(%) 

U-Net [42] 
96.94 
85.82 
88.17 
86.78 
76.96 
86.98 
FCN-8s [41] 
92.47 
89.11 
62.98 
75.03 
58.48 
73.80 
Attention U-Net 

96.51 
90.60 
81.97 
85.82 
75.55 
86.07 

[79] 

Res-UNet [78] 
97.35 
85.75 
91.43 
88.21 
79.37 
88.50 
DeepLabv3+ [49] 
97.22 
87.26 
89.19 
87.91 
78.91 
88.21 
R-FPANet [80] 
97.24 
90.31 
87.02 
88.25 
79.59 
88.63 
Swin-Unet [24] 
97.31 
87.91 
88.04 
88.08 
80.08 
87.91 
TransUNet [23] 
97.32 
84.78 
92.05 
88.01 
78.99 
88.26 
CrackTrNet (ours) 
97.60 
85.81 
93.35 
89.10 
80.87 
89.42 

Note: Boldface indicates the best performance. 

When different layers were adopted, convergence reached the fastest 
when 8 layers were taken. Therefore, when the layers of Transformer 
adopted 8, although the FLOPs value was not the smallest, it was the 
fastest to reach convergence among the experiments, which could prove 
that CrackTrNet has both high accuracy and lightweight performance. 
Therefore, we finally chose 8 as the NTL for feature extraction. 

4.3. Analysis of experimental results 

Due to the presence of early stopping, the model training was carried 
out for only 52 epochs. However, after calculating the test metrics, it was 
found that when the model trained to Epoch 11, its performance peaked 

Table 5 
Lightweight results based on different models.  

Model 
Model size 

Model parameters 

FLOPs 
(×106) 

(MB) 

(×106) 

U-Net [42] 
118.46 
31.03 
62.05 
FCN-8s [41] 
230.74 
60.37 
120.57 
Attention U-Net 

286.84 
75.06 
149.92 

[79] 

Res-UNet [78] 
209.72 
54.86 
109.56 
DeepLabv3+ [49] 
102.88 
26.83 
53.47 
R-FPANet [80] 
219.94 
57.52 
114.86 
Swin-Unet [24] 
105.53 
27.57 
92.36 
TransUNet [23] 
136.45 
35.70 
106.68 
CrackTrNet (ours) 
34.86 
9.11 
86.63 

Note: Boldface indicates the best performance. 

and remained stable, followed by a subsequent decline in performance, 
indicating that the model had reached convergence at this point. 
Compared to other existing models, the convergence time is much less. It 
could exhibit that CrackTrNet achieves a balance between accuracy and 
speed in segmentation. To verify the segmentation capability of the 
network proposed in this paper, it was tested on a test set. Acc was 
97.60%, IoU was 80.87%, MIoU was 89.10%, FLOPs was 8.66 × 106, 
and the model size was 34.86 MB. To visualize the process of training, 
several images were randomly selected from the dataset to display their 
segmentation results under Epoch 1, Epoch 3, Epoch 8, and Epoch 11, as 
illustrated in Fig. 7. It could be seen from the figure that as the model 
trained, the segmentation capability increased and the segmentation 

10
```

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| Model | Acc | R (%) | P (%) | MIoU | IoU | F1 | Model | Model size | Model parameters | FLOPs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | (%) |  |  | (%) | (%) | (%) |  | (MB) | (×106) | (×106) |
| U-Net [42] | 96.94 | 85.82 | 88.17 | 86.78 | 76.96 | 86.98 | U-Net [42] | 118.46 | 31.03 | 62.05 |
| FCN-8s [41] | 92.47 | 89.11 | 62.98 | 75.03 | 58.48 | 73.80 | FCN-8s [41] | 230.74 | 60.37 | 120.57 |
| Attention U-Net | 96.51 | 90.60 | 81.97 | 85.82 | 75.55 | 86.07 | Attention U-Net | 286.84 | 75.06 | 149.92 |
| [79] |  |  |  |  |  |  | [79] |  |  |  |
| Res-UNet [78] | 97.35 | 85.75 | 91.43 | 88.21 | 79.37 | 88.50 | Res-UNet [78] | 209.72 | 54.86 | 109.56 |
| DeepLabv3+ [49] | 97.22 | 87.26 | 89.19 | 87.91 | 78.91 | 88.21 | DeepLabv3+ [49] | 102.88 | 26.83 | 53.47 |
| R-FPANet [80] | 97.24 | 90.31 | 87.02 | 88.25 | 79.59 | 88.63 | R-FPANet [80] | 219.94 | 57.52 | 114.86 |
| Swin-Unet [24] | 97.31 | 87.91 | 88.04 | 88.08 | 80.08 | 87.91 | Swin-Unet [24] | 105.53 | 27.57 | 92.36 |
| TransUNet [23] | 97.32 | 84.78 | 92.05 | 88.01 | 78.99 | 88.26 | TransUNet [23] | 136.45 | 35.70 | 106.68 |
| CrackTrNet (ours) | 97.60 | 85.81 | 93.35 | 89.10 | 80.87 | 89.42 | CrackTrNet (ours) | 34.86 | 9.11 | 86.63 |

## PDF Page 011

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 9. Comparison of different models.  

Table 6 
Results of ablation experiments.  

Preprocessing 
TL 
Lfoce 
LDice 
LFocal 
Acc (%) 
R (%) 
P (%) 
MIoU (%) 
IoU (%) 
F1 (%) 

×
√ 
√ 
×
×
97.36 
88.03 
89.62 
88.47 
79.88 
88.81 
√ 
×
√ 
×
×
97.27 
86.51 
90.11 
87.98 
79.01 
88.27 
√ 
√ 
×
√ 
×
97.36 
88.32 
89.38 
88.49 
79.93 
88.85 
√ 
√ 
×
×
√ 
97.28 
82.08 
94.35 
87.61 
78.24 
87.79 
×
×
√ 
×
×
96.98 
88.59 
86.39 
87.18 
77.74 
87.48 
√ 
√ 
√ 
×
×
97.60 
85.81 
93.35 
89.10 
80.87 
89.42 

Note: Boldface indicates the best performance, and symbols “√” and “×” denote the use and non-use of the module, respectively. 

11
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

| Preprocessing | TL | Lfoce | LDice | LFocal | Acc (%) | R (%) | P (%) | MIoU (%) | IoU (%) | F1 (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| × | √ | √ | × | × | 97.36 | 88.03 | 89.62 | 88.47 | 79.88 | 88.81 |
| √ | × | √ | × | × | 97.27 | 86.51 | 90.11 | 87.98 | 79.01 | 88.27 |
| √ | √ | × | √ | × | 97.36 | 88.32 | 89.38 | 88.49 | 79.93 | 88.85 |
| √ | √ | × | × | √ | 97.28 | 82.08 | 94.35 | 87.61 | 78.24 | 87.79 |
| × | × | √ | × | × | 96.98 | 88.59 | 86.39 | 87.18 | 77.74 | 87.48 |
| √ | √ | √ | × | × | 97.60 | 85.81 | 93.35 | 89.10 | 80.87 | 89.42 |

## PDF Page 012

```text
M. Li et al.                                                                                                                                                                                                                                       

Table 7 
Accuracy results of the DSC strategy.  

Different strategies 
Acc 
(%) 

R (%) 
P (%) 
MIoU 

IoU 
(%) 

F1 
(%) 

(%) 

DSC in encoder 
97.43 
85.87 
92.03 
88.54 
79.93 
88.85 
DSC before and after 

decoder 
97.50 
88.40 
90.38 
89.01 
80.80 
89.38 

DSC after decoder 
97.60 
85.81 
93.35 
89.10 
80.87 
89.42 
Ordinary 
convolution 
97.49 
86.06 
92.31 
88.75 
80.30 
89.08 

Note: Boldface indicates the best performance. 

Table 8 
Lightweight results of the DSC strategy.  

Different 
strategies 

Model 
size (MB) 

Model 
parameters 

FLOPs 
(×106) 

Number of epochs 

reaching 
convergence 

(×106) 

DSC in encoder 
30.03 
7.84 
84.08 
33 
DSC before and 

after decoder 
29.65 
7.75 
83.89 
20 

DSC after 

decoder 
34.86 
9.11 
86.63 
11 

Ordinary 
convolution 
41.70 
10.90 
90.20 
33 

Note: Boldface indicates the best performance. 

results became closer to the labels. The final model could basically 
identify cracks clearly, and the boundary was generally clear and com­
plete. However, due to the limitation of the volume of the dataset and 
the receptive field of convolution, a small part of the fuzzy edges of 
cracks were not effectively segmented. In a word, the segmentation 
capability of CrackTrNet is strong and it is fast to fit and recognize. At 
the same time, it takes up very little memory, making it easy to be 
deployed on the mobile to complete real-time segmentation and assist 
patrol inspection work of cracks. 

4.4. Comparison and ablation experiments 

4.4.1. Comparison with state-of-the-art methods 
In order to prove the superiority of CrackTrNet and verify the 
robustness and generalization ability of it, this paper introduced the 
CNN-based models U-Net [42], Res-UNet [78], Attention U-Net [79], 
FCN-8s [41], DeepLabv3+ [49], and R-FPANet [80], Swin-Unet [24] 
based on purely Transformer and TransUNet [23] using CNN-ViT hybrid 
as the backbone. The performance of CrackTrNet was compared with the 
above models on the same dataset in both qualitative and quantitative 
terms. 

As shown in Fig. 8, we provide qualitative results. We randomly 
selected a few images as a reference, from which we could see that CNN- 
based methods such as U-Net, Attention U-Net, and FCN-8s were more 

Automation in Construction 163 (2024) 105440

likely to over-segment and lack attention to the dependencies between 
images. DeepLabv3+ and R-FPANet did not segment well for some de­
tails. Compared to Res-UNet, there were more FN and FP in the results of 
these models. These CNN-based models had obvious drawbacks in the 
background with noise. The Transformer-based model Swin-Unet was 
not good for thin cracks because its network did not have the ability to 
extract the features of bottom like CNNs. Especially when reticulated 
cracks appeared, the prediction of Swin-Unet was poor. TransUNet and 
our CrackTrNet were CNN-ViT based with stronger capabilities of global 
encoding and feature extraction. However, the prediction of TransUNet 
were rougher than CrackTrNet in terms of boundaries and shapes. 
Compared to other methods, our model uses CNN to extract more in­
formation about cracks, while having Transformer for attention of 
global context, which is helpful to improve the precision of segmenta­
tion. Our CrackTrNet have fewer FP, indicating that CrackTrNet is more 
advantageous than other methods and more sensitive to small objects 
such as cracks. It can accurately represent the edge of cracks, main­
taining details of them as much as possible. Tables 4 and 5 presented the 
quantitative results of several methods in terms of accuracy and light­
weight, respectively. Fig. 9 presented the results of different models in 
the form of figures. From Table 4, it can be seen that except for FCN-8s, 
the Acc of all models exceeded 96%, and the Acc of our proposed model 
reached 97.60%. The Acc measures the proportion of correct classifi­
cation of all samples by the model, so it can be considered that our 
proposed model had higher overall accuracy in the task of crack image 
segmentation. The R of Attention U-Net, FCN-8s, and R-FPANet were 
significantly higher than the other models, which were concentrated in 
the range of 84% to 88%. Higher R indicated that these models were 
better able to capture positive instances. The P of Res-UNet, TransUNet, 
and CrackTrNet were all above 90%, while our model had the highest P 
of 93.35%, indicating that the segmentation results of CrackTrNet were 
reliable. Both the IoU and MIoU of Swin-Unet and CrackTrNet were 
higher than those of other models, while the MIoU and IoU of our pro­
posed model were slightly higher than those of Swin-Unet. From Table 4, 
it can be seen that P and R mutually affected each other, which was more 
evident in Fig. 9(b) and (c). The F1 can balance the results of P and R to 
evaluate performance more comprehensively. Except for FCN-8s, the F1 
of all tested models were relatively high, with 89.42% for CrackTrNet. 
The results demonstrated that CrackTrNet had good overall 
performance. 

From Table 5, it can be found that compared to other models, our 
proposed model occupied much less memory and had fewer model pa­
rameters. This also means that CrackTrNet is more lightweight and 
resource-efficient. The FLOPs of U-Net, DeepLabv3+, Swin-Unet, and 
CrackTrNet were all less than 1 × 108, indicating that the computational 
complexity of these models was low, resulting in higher inference speed 
and lower power consumption. Although the FLOPs of our proposed 
model were not the smallest, CrackTrNet has a superior performance in 
several metrics comprehensively. Fig. 9 visually presented the results of 
different metrics of several models in the form of pictures, making it 

Fig. 10. Flowchart for using APP.  

12
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 7

| Different strategies | Acc | R (%) | P (%) | MIoU | IoU | F1 |
| --- | --- | --- | --- | --- | --- | --- |
|  | (%) |  |  | (%) | (%) | (%) |
| DSC in encoder | 97.43 | 85.87 | 92.03 | 88.54 | 79.93 | 88.85 |
| DSC before and after<br>decoder | 97.50 | 88.40 | 90.38 | 89.01 | 80.80 | 89.38 |
| DSC after decoder<br>Ordinary<br>convolution | 97.60<br>97.49 | 85.81<br>86.06 | 93.35<br>92.31 | 89.10<br>88.75 | 80.87<br>80.30 | 89.42<br>89.08 |

### Detected grid for Table 8

| Different | Model | Model | FLOPs | Number of epochs |
| --- | --- | --- | --- | --- |
| strategies | size (MB) | parameters | (×106) | reaching |
|  |  | (×106) |  | convergence |
| DSC in encoder | 30.03 | 7.84 | 84.08 | 33 |
| DSC before and<br>after decoder<br>DSC after<br>decoder | 29.65<br>34.86 | 7.75<br>9.11 | 83.89<br>86.63 | 20<br>11 |
| Ordinary<br>convolution | 41.70 | 10.90 | 90.20 | 33 |

## PDF Page 013

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 11. APP operation interface.  

more intuitive. Combining these pictures, it can be observed that 
CrackTrNet exhibited relatively good performance in terms of Acc, 
MIoU, IoU, F1, model parameters, and model size. The results compared 
with other models further confirmed that CrackTrNet could provide 
better performance in resource-constrained environments. In summary, 
from the tables and figures we can know that CrackTrNet obtained better 
results than other methods in terms of accuracy evaluation metrics. At 
the same time, our model had fewer parameters, smaller model size and 
was more lightweight. 

4.4.2. Ablation study 
Ablation experiments usually are utilized to verify the improvement 
of model performance by removing or retaining certain modules of the 
network. In this study, there are four ablation experiments, and the first 
experiment verifies the effect of the method of image preprocessing, as 
shown in Table 6. During the process of the model training, the method 
of image preprocessing proposed in this paper improved the accuracy 
and alleviated the problems of overfitting and lack of generalization 
caused by insufficient amount of data. The comparison between the first 
row and the sixth row of Table 6 exhibited the results of the experiments 
without and with the image preprocessing. The evaluation metrics of 
CrackTrNet improved significantly, with the rate of accuracy increasing 
from 97.36% to 97.60% and the IoU increasing from 79.88% to 80.87%. 
The results of the experiments presented the effectiveness of the image 
preprocessing strategy, which was necessary for the training of the 
model to prevent overfitting and enhance the generalization ability of 
the model. 

In order to test the effect of the joint loss function proposed in this 
paper, the Focal Loss, Dice Loss, and Lfoce were compared, as presented 
in the comparison of the third, fourth, and sixth rows in Table 6. The 
results of the Dice Loss and Lfoce tests were similar, but the Lfoce was a 
little better, and the Focal Loss had much lower metrics than the other 
two loss functions. Therefore, we chose Lfoce as the loss function to train 

and evaluate the model, which could effectively alleviate the problem of 
decline of segmentation ability caused by category imbalance and 
improved the accuracy of the model in the actual scene of crack 
segmentation. 

To determine the effectiveness of the TL strategy, we conducted 
ablation experiments with and without the TL strategy, and the results 
are shown in the second and sixth rows of Table 6. The results presented 
that the proposed CrackTrNet achieves better performance when the TL 
strategy was employed. This was because the prior knowledge and 
weights obtained from the pre-trained model could provide support for 
the segmentation of cracks in the hydraulic concrete. 

To verify that DSC exploited in the upsampling could help the model 
achieve lightweight, the convolutional kernels of the encoding were 
replaced by DSC in three ways: the convolutional kernels in the encoder, 
the convolutional kernels before and after the decoder and the convo­
lution kernels after the decoder. The results are shown in Tables 7 and 8. 
The results exhibited that although the number of our model parameters 
and FLOPs were the largest among the three methods, the method we 
chose has little impact on metrics such as accuracy, allowing for better 
preservation of spatial correlation and positional information of fea­
tures. Therefore, we choose the third method. Compared with the model 
using conventional convolution, the size of the model with improved 
convolution became 83.60% of the original, which proves that DSC can 
significantly reduce the computational burden of the model. In resource- 
constrained environments, our model can effectively improve the 
computational efficiency of the decoder. While maintaining crack 
feature information as much as possible, the complexity of the model is 
reduced. 

4.5. Deploying lightweight CrackTrNet on mobile 

In order to enable CrackTrNet to be applied to dam crack detection 
faster and more intelligently, this study deployed the lightweight 

13
```

## PDF Page 014

```text
M. Li et al.                                                                                                                                                                                                                                       

Automation in Construction 163 (2024) 105440

Fig. 12. Detection results by APP.  

CrackTrNet on Android mobile devices using Android Studio, devel­
oping it as a mobile APP and using it for visual inspection of a large-scale 
concrete dam in Qinghai Province, China, as illustrated in Fig. 10. We 
have made the core code of the APP public, which is available at https 
://github.com/JingyueYuan/APP. 

The mobile can take pictures of cracks in the dam or directly select 
the pictures of cracks in the phone, as illustrated in Fig. 11(a). The 
pictures would be cropped first, and then be uploaded to the PC server 
for processing the pictures. The server first preprocesses the image, and 
then uses CrackTrNet to segment the image. After obtaining the seg­
mentation, pixel-level results such as the length, width, and area of the 
crack would be calculated according to the existing methods for quan­
tifying the geometric features of the cracks [80]. The actual width of the 
crack is quantified based on the results of the pixel-based width. Using 
the principle of “light travels in a straight line”, the actual pixel size can 
be obtained when the camera parameters, the distance between the 
object and the camera (object distance), the distance between the image 
and the camera (image distance), and the image element size are known. 
If the actual size of a pixel point is known, the actual width of the crack 
would be calculated. The final result would be fed back to the terminal. 
The pictures of the skeleton of the cracks as well as the crack area, 
length, average width, and actual width (note that the first three are 
measured in pixels and the last one is in millimeters) is displayed in the 
interface, as shown in Fig. 11(b). In the interface of the result, the 
description of this crack could also be input, and we could save them 

into the database, as presented in Fig. 11(c). 

To verify the performance of the APP, we have used it to take pictures 
of the cracks on the dam surface for testing and have shown some of the 
results, as shown in Fig. 12. The cracks on the dam surface are of various 
types, such as reticulated cracks, cross cracks, and transverse cracks. We 
have used APP to take pictures of different types of cracks and conducted 
many experiments on different surfaces at different distances between 
mobile APP and the test surfaces. The results show that our APP can 
quickly get segmentation images and get detailed results of cracks, 
which is convenient for the safety management while providing a data 
base for dam safety evaluation. 

5. Conclusions and future work 

This paper describes a lightweight CrackTrNet and develops an APP 
for the patrol inspection of cracks, which provides a new idea for the 
construction of lightweight semantic segmentation and inspection. 
CrackTrNet has the advantages of both the ability of low-level feature 
extraction from CNN and global context by using Transformer and 
completes decoding by skip connection and upsampling. This U-shaped 
structure can extract the features of images better. At the same time, due 
to fewer network parameters, it is beneficial for the model to be 
deployed on the APP. The feasibility and applicability of CrackTrNet are 
validated in a self-made dataset of cracks. From the experiments, we can 
draw the following conclusions: 

14
```

## PDF Page 015

```text
M. Li et al.                                                                                                                                                                                                                                       

(1) The lightweight hybrid network, CrackTrNet, can achieve high- 

precision segmentation of cracks. The network combines CNN 
and Transformer as encoders, and the cascaded upsampling 
combines the shallow features extracted by CNN and Transformer 
from skip connection, retaining more information of features. The 
MIoU of the model is 89.10%, the IoU is 80.87%, and the number 
of parameters is 9.11 × 106. The results present that CrackTrNet 
reduces the number of parameters of the algorithm while 
improving the accuracy of crack segmentation.  
(2) The introduction of image preprocessing, TL, and DSC strategies 

effectively optimizes the model, which provides conditions for 
mobile deployment of the model. The utilization of these strate­
gies makes the IoU increase by 3.13%, while the model size is 
only 34.86 MB, which is 66.12%–87.85% less than that of com­
mon segmentation models. The convergence of the model is 
accelerated, too. In other words, the memory occupied by the 
model is greatly reduced and the performance of the model is 
improved.  
(3) Based on Android Studio, the APP for inspection is developed. 

The model is deployed on the mobile terminal for real-time crack 
segmentation, which can return the results of crack skeleton, 
length, and area to the mobile and save the results to meet the 
needs of inspection. Inspectors can employ the software to com­
plete the inspection in the hydraulic engineering easily and 
quickly. 

The present study is a meaningful exploration of the balance between 
lightweight and high precision of the segmentation model for dam crack 
images. However, this paper still has some limitations that inadequate 
and non-diverse datasets lead to lack of generalizability and robustness 
aspects of the models. Also, the mobile APP we developed is not perfect 
in practical applications. Therefore, there is still room for improvement 
in this work. We need to complement the functions of APP in future 
research and make it applicable to more application scenarios, such as 
bridges, roads, and high buildings. In addition, some work needs to be 
conducted to improve the generalization and robustness of the seg­
mentation model, so that such model can be adapted to more complex 
scenes. At the same time, CrackTrNet is also expected to be employed for 
underwater dam crack detection. The model can be further extended to 
become a promising tool that can recognize and measure complicated 
cracks in the underwater environment. 

CRediT authorship contribution statement 

Mingchao Li: Supervision, Project administration, Funding acqui­
sition, Conceptualization. Jingyue Yuan: Writing – original draft, 
Validation, Methodology, Investigation. Qiubing Ren: Writing – review 
& editing, Supervision, Project administration, Funding acquisition, 
Conceptualization. Qiling Luo: Resources, Data curation. Junen Fu: 
Resources, Data curation. Zhitang Li: Resources, Data curation. 

Declaration of competing interest 

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper. 

Data availability 

Data will be made available on request. 

Acknowledgements 

This research was jointly funded by the China Postdoctoral Science 
Foundation (Grant No. 2023M732604) and the Major Science and 
Technology Project of the Ministry of Water Resources (Grant Nos. SKS- 

Automation in Construction 163 (2024) 105440

2022028 and SKS-2022147). 

References 

[1] N.D. Hoang, Q.L. Nguyen, V.D. Tran, Automatic recognition of asphalt pavement 

cracks using metaheuristic optimized edge detection algorithms and convolution 
neural network, Autom. Constr. 94 (2018) 203–213, https://doi.org/10.1016/j. 
autcon.2018.07.008. 
[2] M. Eddleston, A. Hughes, Dale Dyke dam: Internal erosion risk assessments, Dams 

Reserv. 25 (1) (2015) 9–16, https://doi.org/10.1680/jdare.15.00010. 
[3] H. Oliveira, P.L. Correia, Automatic road crack detection and characterization, 

IEEE Trans. Intell. Transp. Syst. 14 (1) (2013) 155–168, https://doi.org/10.1109/ 
TITS.2012.2208630. 
[4] H. Kim, J. Lee, E. Ahn, S. Cho, M. Shin, S.H. Sim, Concrete crack identification 

using a UAV incorporating hybrid image processing, Sensors 17 (9) (2017), 
https://doi.org/10.3390/s17092052. Article 2052. 
[5] J.J. Dhule, N.B. Dhurpate, S.S. Gonge, G.M. Kandalkar, Edge detection technique 

used for identification of cracks on vertical walls of the building, in: 2015 
International Conference on Computing and Network Communications, IEEE, 
2015, pp. 263–268, https://doi.org/10.1109/CoCoNet.2015.7411196. 
[6] H. Zhao, G. Qin, X. Wang, Improvement of canny algorithm based on pavement 

edge detection, in: 2010 3rd International Congress on Image and Signal Processing 
2, IEEE, 2010, pp. 964–967, https://doi.org/10.1109/CISP.2010.5646923. 
[7] Y. Shi, L. Cui, Z. Qi, F. Meng, Z. Chen, Automatic road crack detection using 

random structured forests, IEEE Trans. Intell. Transp. Syst. 17 (12) (2016) 
3434–3445, https://doi.org/10.1109/TITS.2016.2552248. 
[8] K. Ji, Z. Zhang, J. Yu, J. Dang, A deep learning-based method for pixel-level crack 

detection on concrete bridges, IET Image Process. 16 (10) (2022) 2609–2622, 
https://doi.org/10.1049/ipr2.12512. 
[9] A. Krizhevsky, I. Sutskever, G.E. Hinton, ImageNet classification with deep 

convolutional neural networks, Assoc. Comp. Machin. 60 (6) (2017) 84–90, 
https://doi.org/10.1145/3065386. 
[10] O. Russakovsky, J. Deng, H. Su, J. Krause, S. Satheesh, S. Ma, Z. Huang, 

A. Karpathy, A. Khosla, M. Bernstein, A.C. Berg, F.-F. Li, ImageNet large scale 
visual recognition challenge, Int. J. Comput. Vis. 115 (3) (2015) 211–252, https:// 
doi.org/10.1007/s11263-015-0816-y. 
[11] C. Szegedy, W. Liu, Y. Jia, P. Sermanet, S. Reed, D. Anguelov, D. Erhan, 

V. Vanhoucke, A. Rabinovich, Going deeper with convolutions, in: 2015 IEEE 
Conference on Computer Vision and Pattern Recognition, IEEE, 2015, pp. 1–9, 
https://doi.org/10.1109/CVPR.2015.7298594. 
[12] K. He, X. Zhang, S. Ren, J. Sun, Deep residual learning for image recognition, in: 

2016 IEEE Conference on Computer Vision and Pattern Recognition, IEEE, 2016, 
pp. 770–778, https://doi.org/10.1109/CVPR.2016.90. 
[13] S. Bangaru, C. Wang, X. Zhou, M. Hassan, Scanning electron microscopy (SEM) 

image segmentation for microstructure analysis of concrete using U-net 
convolutional neural network, in: Automation in Construction 144, 2022, https:// 
doi.org/10.1016/j.autcon.2022.104602. Article 104602. 
[14] C. Dung, L. Anh, Autonomous concrete crack detection using deep fully 

convolutional neural network, Autom. Constr. 99 (2019) 52–58, https://doi.org/ 
10.1016/j.autcon.2018.11.028. 
[15] Q. Ren, M. Li, Y. Shen, Y. Zhang, S. Bai, Pixel-level shape segmentation and feature 

quantification of hydraulic concrete cracks based on digital images, J. Hydroelectr. 
Eng. 40 (2) (2021) 234–246 (in Chinese), 10.11660/slfdxb.20210224. 
[16] Y. Pan, G. Zhang, L. Zhang, A spatial-channel hierarchical deep learning network 

for pixel-level automated crack detection, in: Automation in Construction 119, 
2020, https://doi.org/10.1016/j.autcon.2020.103357. Article 103357. 
[17] X. Wang, R. Girshick, A. Gupta, K. He, Non-local neural networks, in: 2018 IEEE/ 

CVF Conference on Computer Vision and Pattern Recognition, IEEE, 2018, 
pp. 7794–7803, https://doi.org/10.1109/CVPR.2018.00813. 
[18] H. Zhang, I. Goodfellow, D. Metaxas, A. Odena, Self-attention generative 

adversarial networks, in: Proceedings of the 36th International Conference on 
Machine Learning, Proceedings of Machine Learning Research 97, 2019, 
pp. 7354–7363, https://doi.org/10.48550/arXiv.1805.08318. 
[19] S. Woo, J. Park, J.Y. Lee, I.S. Kweon, CBAM: Convolutional block attention module, 

in: Computer Vision-European Conference on Computer Vision 2018 11, 211, 
Springer, Cham, 2018, pp. 3–19, https://doi.org/10.1007/978-3-030-01234-2_1. 
[20] A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit, L. Jones, A.N. Gomez, L. Kaiser, 

I. Polosukhin, Attention is all you need, arXiv (2017) 6000–6010, https://doi.org/ 
10.48550/arXiv.1706.03762. 
[21] X. Zhang, D. Zhang, M. Li, D. Tian, Y. Shen, Y. Lv, Intelligent retrieval of 

construction specification for concrete dam oriented to quality inspection, 
J. Hydroelectr. Eng. 42 (4) (2023) 114–125 (in Chinese), http://kns.cnki.net/ 
kcms/detail/11.2241.TV.20221008.1123.002.html. 
[22] S. Xu, C. Zhang, D. Hong, BERT-based NLP techniques for classification and 

severity modeling in basic warranty data study, Insurance Math. Econom. 107 
(2022) 57–67, https://doi.org/10.1016/j.insmatheco.2022.07.013. 
[23] J. Chen, Y. Lu, Q. Yu, X. Luo, E. Adeli, Y. Wang, L. Lu, A.L. Yuille, Y. Zhou, 

TransUNet: Transformers make strong encoders for medical image segmentation, 
arXiv (2021), https://doi.org/10.48550/arXiv.2102.04306 preprint arXiv: 
2102.04306. 
[24] H. Cao, Y. Wang, J. Chen, D. Jiang, X. Zhang, Q. Tian, M. Wang, Swin-Unet: Unet- 

like pure transformer for medical image segmentation, in: Computer Vision- 
European Conference on Computer Vision 2022 13,803, Springer, Cham, 2023, 
pp. 205–218, https://doi.org/10.1007/978-3-031-25,066-8_9. 

15
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 015. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 016

```text
M. Li et al.                                                                                                                                                                                                                                       

[25] E. Zhang, L. Shao, Y. Wang, Unifying transformer and convolution for dam crack 

detection, in: Automation in Construction 147, 2023, https://doi.org/10.1016/j. 
autcon.2022.104712. Article 104,712. 
[26] C. Xiang, J. Guo, R. Cao, L. Deng, A crack-segmentation algorithm fusing 

transformers and convolutional neural networks for complex detection scenarios, 
Autom. Constr. 152 (2023), https://doi.org/10.1016/j.autcon.2023.104894. 
Article 104,894. 
[27] J. Dong, N. Wang, H. Fang, H. Lu, D. Ma, H. Hu, Automatic augmentation and 

segmentation system for three-dimensional point cloud of pavement potholes by 
fusion convolution and transformer, Adv. Eng. Inform. 60 (2024), https://doi.org/ 
10.1016/j.aei.2024.102378. Article 102,378. 
[28] W. Ding, H. Yang, K. Yu, J. Shu, Crack detection and quantification for concrete 

structures using UAV and transformer, Autom. Constr. 152 (2023), https://doi. 
org/10.1016/j.autcon.2023.104929. Article 104,929. 
[29] J. Wang, Z. Zeng, P.K. Sharma, O. Alfarraj, A. Tolba, J. Zhang, L. Wang, Dual-path 

network combining CNN and transformer for pavement crack segmentation, 
Autom. Constr. 158 (2024), https://doi.org/10.1016/j.autcon.2023.105217. 
Article 105,217. 
[30] A. Srinivas, T.Y. Lin, N. Parmar, J. Shlens, P. Abbeel, A. Vaswani, Bottleneck 

transformers for visual recognition, in: 2021 IEEE/CVF Conference on Computer 
Vision and Pattern Recognition, IEEE, 2021, pp. 16514–16524, https://doi.org/ 
10.1109/CVPR46437.2021.01625. 
[31] T. Xiao, M. Singh, E. Mintun, T. Darrell, P. Doll´ar, R. Girshick, Early convolutions 

help transformers see better, arXiv (2021), https://doi.org/10.48550/ 
arXiv.2106.14881 preprint arXiv: 2106.14881. 
[32] J. Shu, J. Li, H. Ma, Y. Duan, W. Jian, Crack detection method based on feature 

pyramid network for super large-scale images, J. Civ. Environ. Eng. 44 (3) (2022) 
29–36 (in Chinese), 10.11835/j.issn.2096-6717.2021.147. 
[33] I. Giakoumis, N. Nikolaidis, I. Pitas, Digital image processing techniques for the 

detection and removal of cracks in digitized paintings, IEEE Trans. Image Process. 
15 (1) (2006) 178–188, https://doi.org/10.1109/TIP.2005.860311. 
[34] S.K. Sinha, P.W. Fieguth, Segmentation of buried concrete pipe images, Autom. 

Constr. 15 (1) (2006) 47–57, https://doi.org/10.1016/j.autcon.2005.02.007. 
[35] X. Zhu, Detection and recognition of concrete cracks on building surface based on 

machine vision, Progr. Artific. Intellig. 11 (2) (2022) 143–150, https://doi.org/ 
10.1007/s13748-021-00265-z. 
[36] Y. Zhang, The design of glass crack detection system based on image preprocessing 

technology, in: 2014 IEEE 7th Joint International Information Technology and 
Artificial Intelligence Conference, IEEE, 2014, pp. 39–42, https://doi.org/ 
10.1109/ITAIC.2014.7065001. 
[37] J. Tang, Y. Gu, Automatic crack detection and segmentation using a hybrid 

algorithm for road distress analysis, in: 2013 IEEE International Conference on 
Systems, Man, and Cybernetics, IEEE, 2013, pp. 3026–3030, https://doi.org/ 
10.1109/SMC.2013.516. 
[38] C. Cortes, V. Vapnik, Support-vector networks, Mach. Learn. 20 (3) (1995) 

273–297, https://doi.org/10.1007/BF00994018. 
[39] B.A. Mir, T. Sasaki, K. Nakao, K. Nagae, K. Nakada, M. Mitani, T. Tsukada, 

N. Osada, K. Terabayashi, M. Jindai, Machine learning-based evaluation of the 
damage caused by cracks on concrete structures, Precis. Eng. 76 (2022) 314–327, 
https://doi.org/10.1016/j.precisioneng.2022.03.016. 
[40] C. Peng, M. Yang, Q. Zheng, J. Zhang, D. Wang, R. Yan, J. Wang, B. Li, A triple- 

thresholds pavement crack detection method leveraging random structured forest, 
Constr. Build. Mater. 263 (2020), https://doi.org/10.1016/j. 
conbuildmat.2020.120080. Article 120,080. 
[41] E. Shelhamer, J. Long, T. Darrell, Fully convolutional networks for semantic 

segmentation, IEEE Trans. Pattern Anal. Mach. Intell. 39 (4) (2017) 640–651, 
https://doi.org/10.1109/TPAMI.2016.2572683. 
[42] O. Ronneberger, P. Fischer, T. Brox, U-Net: Convolutional networks for biomedical 

image segmentation, in: International Conference on Medical Image Computing 
and Computer-Assisted Intervention 9351, Springer, Cham, 2015, pp. 234–241, 
https://doi.org/10.1007/978-3-319-24,574-4_28. 
[43] T. Liu, Y. Tian, S. Zhao, X. Huang, Q. Wang, Automatic whole heart segmentation 

using a two-stage U-Net framework and an adaptive threshold window, IEEE 
Access 7 (2019) 83628–83,636, https://doi.org/10.1109/ACCESS.2019.2923318. 
[44] Z. Zhou, M.M. Rahman Siddiquee, N. Tajbakhsh, J. Liang, UNet++: A nested U-Net 

architecture for medical image segmentation, in: Deep Learning in Medical Image 
Analysis and Multimodal Learning for Clinical Decision Support 11,045, Springer, 
Cham, 2018, pp. 3–11, https://doi.org/10.1007/978-3-030-00889-5_1. 
[45] A. Dosovitskiy, L. Beyer, A. Kolesnikov, D. Weissenborn, X. Zhai, T. Unterthiner, 

M. Dehghani, M. Minderer, G. Heigold, S. Gelly, J. Uszkoreit, N. Houlsby, An image 
is worth 16×16 words: Transformers for image recognition at scale, arXiv (2020), 
https://doi.org/10.48550/arXiv.2010.11929 preprint arXiv: 2010.11929. 
[46] A. Zhang, K.C.P. Wang, B. Li, E. Yang, X. Dai, Y. Peng, Y. Fei, Y. Liu, J.Q. Li, 

C. Chen, Automated pixel-level pavement crack detection on 3D asphalt surfaces 
using a deep-learning network, Comp. Aid. Civ. Infrastruct. Eng. 32 (10) (2017) 
805–819, https://doi.org/10.1111/mice.12297. 
[47] Z. Liu, Y. Cao, Y. Wang, W. Wang, Computer vision-based concrete crack detection 

using U-Net fully convolutional networks, Autom. Constr. 104 (2019) 129–139, 
https://doi.org/10.1016/j.autcon.2019.04.005. 
[48] L. Zhang, J. Shen, B. Zhu, A research on an improved Unet-based concrete crack 

detection algorithm, Struct. Health Monit. 20 (4) (2021) 1864–1879, https://doi. 
org/10.1177/1475921720940068. 
[49] L.C. Chen, Y. Zhu, G. Papandreou, F. Schroff, H. Adam, Encoder-decoder with 

atrous separable convolution for semantic image segmentation, in: Proceedings of 
the European Conference on Computer Vision, Springer, Cham, 2018, pp. 833–851, 
https://doi.org/10.1007/978-3-030-01234-2_49. 

Automation in Construction 163 (2024) 105440

[50] G. Li, Q. Liu, W. Ren, W. Qiao, B. Ma, J. Wan, Automatic recognition and analysis 

system of asphalt pavement cracks using interleaved low-rank group convolution 
hybrid deep network and SegNet fusing dense condition random field, 
Measurement 170 (2021), https://doi.org/10.1016/j.measurement.2020.108693. 
Article 108,693. 
[51] Y. Li, T. Bao, X. Huang, H. Chen, B. Xu, X. Shu, Y. Zhou, Q. Cao, J. Tu, R. Wang, 

K. Zhang, Underwater crack pixel-wise identification and quantification for dams 
via lightweight semantic segmentation and transfer learning, Autom. Constr. 144 
(2022), https://doi.org/10.1016/j.autcon.2022.104600. Article 104,600. 
[52] H. Yu, P. Jing, W. Zhang, S. Xie, Z. Hua, C. Song, Improved U-Net model for road 

crack detection by combining residuals and attention, Comput. Eng. 49 (06) (2023) 
265–273 (in Chinese), 10.19678/j.issn.1000-3428.0064952. 
[53] E. Karaaslan, U. Bagci, F.N. Catbas, Attention-guided analysis of infrastructure 

damage with semi-supervised deep learning, Autom. Constr. 125 (2021), https:// 
doi.org/10.1016/j.autcon.2021.103634. Article 103,634. 
[54] X. Cui, Q. Wang, J. Dai, Y. Xue, Y. Duan, Intelligent crack detection based on 

attention mechanism in convolution neural network, Adv. Struct. Eng. 24 (9) 
(2021) 1859–1868, https://doi.org/10.1177/1369433220986638. 
[55] Z. Qu, W. Chen, S. Wang, T. Yi, L. Liu, A crack detection algorithm for concrete 

pavement based on attention mechanism and multi-features fusion, IEEE Trans. 
Intell. Transp. Syst. 23 (8) (2022) 11710–11719, https://doi.org/10.1109/ 
TITS.2021.3106647. 
[56] Y. Yan, S. Zhu, S. Ma, Y. Guo, Z. Yu, CycleADC-Net: A crack segmentation method 

based on multi-scale feature fusion, Measurement 204 (2022), https://doi.org/ 
10.1016/j.measurement.2022.112107. Article 112,107. 
[57] W. Wang, C. Su, Convolutional neural network-based pavement crack 

segmentation using pyramid attention network, IEEE Access 8 (2020) 
206548–206,558, https://doi.org/10.1109/ACCESS.2020.3037667. 
[58] A. Garcia-Garcia, S. Orts-Escolano, S. Oprea, V. Villena-Martinez, J. Garcia- 

Rodriguez, A review on deep learning techniques applied to semantic 
segmentation, arXiv (2017), https://doi.org/10.48550/arXiv.1704.06857 preprint 
arXiv: 1704.06857. 
[59] Y. Wu, S. Li, J. Zhang, Y. Li, Y. Li, Y. Zhang, Dual attention transformer network for 

pixel-level concrete crack segmentation considering camera placement, Autom. 
Constr. 157 (2024), https://doi.org/10.1016/j.autcon.2023.105166. Article 
105,166. 
[60] D.A. Beyene, D.Q. Tran, M.B. Maru, T. Kim, S. Park, S. Park, Unsupervised domain 

adaptation-based crack segmentation using transformer network, J. Build. Eng. 80 
(2023), https://doi.org/10.1016/j.jobe.2023.107889. Article 107,889. 
[61] E. Asadi Shamsabadi, C. Xu, A.S. Rao, T. Nguyen, T. Ngo, D. Dias-da-Costa, Vision 

transformer-based autonomous crack detection on asphalt and concrete surfaces, 
Autom. Constr. 140 (2022), https://doi.org/10.1016/j.autcon.2022.104316. 
Article 104,316. 
[62] S. Zhao, F. Kang, J. Li, Concrete dam damage detection and localisation based on 

YOLOv5s-HSC and photogrammetric 3D reconstruction, Autom. Constr. 143 
(2022), https://doi.org/10.1016/j.autcon.2022.104555. Article 104,555. 
[63] W. Wang, C. Su, Automatic concrete crack segmentation model based on 

transformer, Autom. Constr. 139 (2022), https://doi.org/10.1016/j. 
autcon.2022.104275. Article 104,275. 
[64] D.P. Yadav, S. Chauhan, B. Kada, A. Kumar, Spatial attention-based dual stream 

transformer for concrete defect identification, Measurement 218 (2023), https:// 
doi.org/10.1016/j.measurement.2023.113137. Article 113,137. 
[65] Y. Liu, H. Wang, Z. Chen, K. Huangliang, H. Zhang, TransUNet+: Redesigning the 

skip connection to enhance features in medical image segmentation, Knowl.-Based 
Syst. 256 (2022), https://doi.org/10.1016/j.knosys.2022.109859. Article 109,859. 
[66] K. Simonyan, A. Zisserman, Very deep convolutional networks for large-scale 

image recognition, arXiv (2014), https://doi.org/10.48550/arXiv.1409.1556 
preprint arXiv: 1409.1556. 
[67] H. Chu, L. Deng, H. Yuan, L. Long, J. Guo, A transformer and self-cascade 

operation-based architecture for segmenting high-resolution bridge cracks, Autom. 
Constr. 158 (2024), https://doi.org/10.1016/j.autcon.2023.105194. Article 
105,194. 
[68] Z. Wang, Z. Leng, Z. Zhang, A weakly-supervised transformer-based hybrid 

network with multi-attention for pavement crack detection, Constr. Build. Mater. 
411 (2024), https://doi.org/10.1016/j.conbuildmat.2023.134134. Article 
134,134. 
[69] K. Lee, H. Chang, L. Jiang, H. Zhang, Z. Tu, C. Liu, ViTGAN: training GANs with 

vision transformers, arXiv (2021), https://doi.org/10.48550/arXiv.2107.04589 
preprint arXiv: 2107.04589. 
[70] M. Sandler, A. Howard, M. Zhu, A. Zhmoginov, L.C. Chen, MobileNetV2: Inverted 

residuals and linear bottlenecks, in: 2018 IEEE/CVF Conference on Computer 
Vision and Pattern Recognition, IEEE, 2018, pp. 4510–4520, https://doi.org/ 
10.1109/CVPR.2018.00474. 
[71] R. Zhang, N. El-Gohary, A deep neural network-based method for deep information 

extraction using transfer learning strategies to support automated compliance 
checking, Autom. Constr. 132 (2021), https://doi.org/10.1016/j. 
autcon.2021.103834. Article 103,834. 
[72] Y. Tang, D. Yang, W. Li, H.R. Roth, B. Landman, D. Xu, V. Nath, A. Hatamizadeh, 

Self-supervised pre-training of swin transformers for 3D medical image analysis, in: 
2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition, IEEE, 
2022, pp. 20698–20708, https://doi.org/10.1109/CVPR52688.2022.02007. 
[73] J. Deng, W. Dong, R. Socher, L. Li, K. Li, F. Li, ImageNet: A large-scale hierarchical 

image database, in: 2009 IEEE Conference on Computer Vision and Pattern 
Recognition, IEEE, 2009, pp. 248–255, https://doi.org/10.1109/ 
CVPR.2009.5206848. 

16
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
M. Li et al.                                                                                                                                                                                                                                       

[74] T.Y. Lin, P. Goyal, R. Girshick, K. He, P. Doll´ar, Focal loss for dense object 

detection, in: 2017 IEEE International Conference on Computer Vision, 2017, 
pp. 2999–3007, https://doi.org/10.1109/ICCV.2017.324. 
[75] C.H. Sudre, W. Li, T. Vercauteren, S. Ourselin, M. Jorge Cardoso, Generalised dice 

overlap as a deep learning loss function for highly unbalanced segmentations, in: 
Deep Learning in Medical Image Analysis and Multimodal Learning for Clinical 
Decision Support, Springer, Cham, 2017, pp. 240–248, https://doi.org/10.1007/ 
978-3-319-67,558-9_28. 
[76] P. Molchanov, S. Tyree, T. Karras, T. Aila, J. Kautz, Pruning convolutional neural 

networks for resource efficient inference, arXiv (2017), https://doi.org/10.48550/ 
arXiv.1611.06440 preprint arXiv: 1611.06440. 
[77] B. Russell, A. Torralba, K. Murphy, W. Freeman, LabelMe: A database and web- 

based tool for image annotation, Int. J. Comput. Vis. 77 (1) (2008) 157–173, 
https://doi.org/10.1007/s11263-007-0090-8. 

Automation in Construction 163 (2024) 105440

[78] X. Xiao, S. Lian, Z. Luo, S. Li, Weighted Res-UNet for high-quality retina vessel 

segmentation, in: 2018 9th International Conference on Information Technology in 
Medicine and Education (ITME), IEEE, 2018, pp. 327–331, https://doi.org/ 
10.1109/ITME.2018.00080. 
[79] O. Oktay, J. Schlemper, L.L. Folgoc, M. Lee, M. Heinrich, K. Misawa, K. Mori, 

S. McDonagh, N.Y. Hammerla, B. Kainz, B. Glocker, D. Rueckert, Attention U-Net: 
Learning where to look for the pancreas, arXiv (2018), https://doi.org/10.48550/ 
arXiv.1804.03999 preprint arXiv: 1804.03999. 
[80] J. Yuan, Q. Ren, C. Jia, J. Zhang, J. Fu, M. Li, Automated pixel-level crack detection 

and quantification using deep convolutional neural networks for structural 
condition assessment, Structures 59 (2024), https://doi.org/10.1016/j. 
istruc.2023.105780. Article 105,780. 

17
```
