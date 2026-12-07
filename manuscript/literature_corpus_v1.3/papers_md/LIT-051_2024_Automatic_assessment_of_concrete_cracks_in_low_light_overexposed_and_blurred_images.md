---
paper_id: "LIT-051"
original_filename: "2024 Automatic assessment of concrete cracks in low-light, overexposed, and blurred images restored using a generative AI approach.pdf"
original_relative_path: "papers/2024 Automatic assessment of concrete cracks in low-light, overexposed, and blurred images restored using a generative AI approach.pdf"
original_pdf_sha256: "fcd1bdd6a3844491d7e629ff79aea613429b5d4df6ca4d2b6a05ab8f4764ceb6"
title: "Automatic assessment of concrete cracks in low-light, overexposed, and blurred images restored using a generative AI approach"
authors: "Guo, Pengwei and Meng, Xiangjun and Meng, Weina and Bao, Yi"
year: 2024
journal_or_conference: "Automation in Construction"
doi: "10.1016/j.autcon.2024.105787"
pdf_page_count: 19
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Automation in Construction 168 (2024) 105787 

Contents lists available at ScienceDirect

Automation in Construction

journal homepage: www.elsevier.com/locate/autcon

Automatic assessment of concrete cracks in low-light, overexposed, and 
blurred images restored using a generative AI approach

Pengwei Guo a, Xiangjun Meng b, Weina Meng a, Yi Bao a,*

a Department of Civil, Environmental and Ocean Engineering, Stevens Institute of Technology, Hoboken, NJ 07030, United States
b Department of Electrical, Computer, and Biomedical Engineering, The University of Rhode Island, Kingston, RI 02881, United States

A R T I C L E I N F O

A B S T R A C T

Deep learning-based computer vision techniques have high efficiency in assessing concrete cracks from images, 
and the assessment can be automated using robots for higher efficiency. However, assessment accuracy is often 
compromised by low-quality images. This paper presents a Conditional Generative Adversarial Network (CGAN)- 
based approach to restore low-light, overexposed, and blurred images. The approach integrates attention 
mechanisms and residual learning and uses Wasserstein loss with gradient penalty. Crack assessment results 
show that the proposed approach outperforms state-of-the-art methods, regarding structural similarity (SSIM: 
0.78 for deblurring, 0.95 for low-light enhancement, and 0.96 for overexposure correction) and peak signal-to- 
noise ratio (PSNR: 28.6 for deblurring, 31.4 for low-light enhancement, and 31.6 for overexposure correction). 
Restored images have been used to train a deep learning model for assessing concrete cracks. The Intersection 
over Union (IoU) and F1 score of crack segmentation are higher than 0.98 and 0.99, respectively, revealing high 
accuracy in crack assessment tasks.

Keywords:
Blurred image
Computer vision
Conditional Generative Adversarial Network 
(CGAN)
Crack inspection
Deep learning
Generative AI
Image restoration
Low-light image
Overexposed image

1. Introduction

Concrete cracks can largely compromise the safety and longevity of 
civil infrastructure [1]. In real-world concrete structures, it is difficult to 
avoid cracks because there are numerous casual factors such as me­
chanical and thermal effects in addition to internal factors such as 
shrinkage [2]. Identifying cracks at an early age via timely structural 
inspection is an effective and efficient way to improving safety while 
reducing maintenance cost [3]. Traditional visual inspection methods 
are labor-intensive, time-consuming, and prone to human errors [4]. 
With the advances in robotic systems (hardware) and machine learning 
(software), intelligent systems have been developed to automate con­
crete inspection tasks. Robots such as drones have been utilized to carry 
cameras for image collection [5], and the collected images are then 
analyzed using advanced machine learning programs for crack 
evaluation.

In recent years, deep learning-based computer vision technology has 
been developed to enable automatic analysis of concrete images [6,7]. In 
particular, semantic segmentation techniques have been developed to 
identify, locate, and quantify concrete cracks [8,9]. The idea is that a 
deep learning model is trained using annotated images of concrete, 

* Corresponding author.
E-mail address: yi.bao@stevens.edu (Y. Bao). 

enabling the model to recognize pixels that represent concrete cracks, 
and the physical dimensions of the pixels are used to quantify the cracks 
[10,11]. Following this idea, various deep learning models have been 
developed and applied using different algorithms, such as SCHNet [12], 
U-Net [13], DeepLabv3+ [14]. Based on early research, efforts have 
been made to improve the accuracy and efficiency of analysis using 
advanced techniques. For example, self-attention mechanisms were 
incorporated to improve segmentation performance in terms of robust­
ness and reliability [15]; and transformer-based models like Vision 
Transformers [16] and SegFormer [17] were developed to improve ac­
curacy in detecting dense and microcracks [18].

Despite the promising results, previous deep learning models were 
primarily developed and applied to high-quality images. However, real- 
world images usually have low quality. For instance, it is common to 
collect low-light, overexposed, and blurred images of concrete struc­
tures, making it challenging to accurately assess the condition of con­
crete [19–21]. The use of low-quality images can largely reduce the 
accuracy and reliability of deep learning models. It is significantly 
important to develop effective methods for improving image quality.

Typical deblurring methods for images include Maximum Likelihood 
Estimation [22], sparse representation-based techniques [23], and 

https://doi.org/10.1016/j.autcon.2024.105787
Received 10 July 2024; Received in revised form 11 September 2024; Accepted 16 September 2024  

Available online 21 September 2024 
0926-5805/© 2024 Elsevier B.V. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 1. Research Methodology.

Fig. 2. Histogram plots of pixel value distributions for impaired images: (a) blurred image; (b) low-light image; and (c) overexposed image.

Fig. 3. Flowchart for identifying low-quality images based on Laplacian variance and brightness.

2 
```

## PDF Page 003

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 4. Architecture of AttentionResidualUNet.

Table 1 
Summary of network architecture for AttentionResidualUNet.

Name
Networks
Input channels
Output channels

Down1
RB
3
64
Down2
RB
64
128
Down3
RB
128
256
Down4
RB
256
512
Bridge
Multi-head self-attention
512
512
Up1
Dconv2d + RB + Conv2D
512
256
Up2
Dconv2d + RB + Conv2D
256
128
Up3
Dconv2d + RB + Conv2D
128
64
Up4
Dconv2d + RB + Conv2D
64
64
Output
Conv2D
64
3

Variational Bayesian methods [23]. Common low-light enhancement 
methods encompass dynamic histogram equalization [24], low-light 
illumination map estimation [25], and Retinex-based approaches [26]. 
For overexposure correction, typical methods are Color Clipping [27], 
Curve Adjustment [28], and Tone-Mapping [29]. Conventional image 
restoration methods have drawbacks [23,30,31]: (1) They are compu­
tationally intensive, especially for large images. (2) The performance is 
sensitive to parameter choices. (3) Each method is usually applicable to 
a single type of low-quality image. (4) They can result in other impair­
ments, such as the reduction of contrast and detailed information and 
the introduction of noise. Given the limitations of conventional image 
restoration methods, it is essential to develop more advanced techniques 
to overcome the above challenges.

Recently, generative artificial intelligence (AI) methods such as 
Generative Adversarial Networks (GANs) have emerged as powerful 
tools for image restoration [32,33]. Particularly, Conditional GANs 
(CGANs) have shown remarkable success in generating high-quality 
images by leveraging adversarial training [34]. However, the effect of 
image restoration on concrete crack images remains unknown. Concrete 

images present unique challenges, including low pixel contrast between 
cracks and surrounding surfaces, making it difficult for CGANs to 
distinguish cracks accurately [35]. Unlike natural images with high- 
contrast objects, concrete cracks are often narrow, requiring the model 
to capture subtle details for accurate restoration and segmentation [36]. 
In addition, the uniform texture of concrete surfaces makes it difficult 
for CGANs to generate realistic restorations without introducing arti­
facts [37]. The lack of large, annotated datasets for concrete image 
restoration also hinders the training of robust CGANs.

To overcome the aforementioned challenges, this paper presents an 
approach to identify low-quality images and improve image quality 
using an innovative Conditional Generative Adversarial Network-based 
framework, called Attention and Residual Learning Enhanced CGAN 
(ARCGAN), which integrates self-attention mechanisms and residual 
learning into a CGAN. This research has three primary research objec­
tives: (1) To develop a multi-stage framework for identifying impaired 
images such as low-light, overexposed, and blurred images, enabling 
accurate classification of images for selecting appropriate image pro­
cessing techniques. (2) To develop an approach for improving the 

Fig. 6. Illustration of MSHA.

Fig. 5. Self-attention mechanism.

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Name | Networks | Input channels | Output channels |
| --- | --- | --- | --- |
| Down1 | RB | 3 | 64 |
| Down2 | RB | 64 | 128 |
| Down3 | RB | 128 | 256 |
| Down4 | RB | 256 | 512 |
| Bridge | Multi-head self-attention | 512 | 512 |
| Up1 | Dconv2d + RB + Conv2D | 512 | 256 |
| Up2 | Dconv2d + RB + Conv2D | 256 | 128 |
| Up3 | Dconv2d + RB + Conv2D | 128 | 64 |
| Up4 | Dconv2d + RB + Conv2D | 64 | 64 |
| Output | Conv2D | 64 | 3 |

## PDF Page 004

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 7. Dataset used to train GAN and semantic segmentation models: (a) normal images; (b) low-light images; (c) overexposed images; (d) blurred images; and (e) 
ground truth mask.

Fig. 8. Analysis results of: (a) the average Laplacian variance; (b) the average pixel value; and (c) confusion matrix for estimating the identification accuracy.

quality of impaired images of concrete based on the ARCGAN, inte­
grating attention layers and residual blocks for enhancing the ability of 
CGAN to learn complex mappings and handle low contrast, fine detail, 
and uniform textures of concrete images. (3) To implement and evaluate 
the performance of the proposed approach for improving image quality 
and concrete crack inspection. A dataset of impaired images has been 
created, including low-light, overexposed, and blurred images of con­
crete, and utilized to evaluate, implement, and evaluate the perfor­
mance of the approach in image processing and crack inspection tasks.

The remainder of the paper is organized as follows: Section 2 pre­
sents the methodology, including the construction of dataset, the multi- 
stage framework for identifying impaired images, and ARCGAN. Section 
3 elaborates the implementation and performance evaluation of 

ARCGAN. Section 4 discusses the results. Section 5 summarizes the 
conclusions and future work.

2. Methodology

The flowchart of the proposed research is shown in Fig. 1. The 
methodology is presented in four sections: (1) A dataset of concrete 
images is constructed using high-quality images (Section 2.1). High- 
quality images are processed to generate low-quality images, 
including low-light images, overexposed images, and blurred images. 
Low quality images are used to develop and evaluate the image resto­
ration approach. The normal images are annotated to train and assess 
the segmentation models. (2) A multi-stage framework is developed to 

4 
```

## PDF Page 005

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 9. Training curves of the ARCGAN model for restoring low-light images: (a) training losses; and (b) image quality metrics. An epoch is one complete pass 
through the entire training dataset.

Fig. 10. Training curves of the ARCGAN model for restoring overexposed images: (a) training losses; and (b) image quality metrics.

Fig. 11. Training curves of the ARCGAN model for restoring blurred images: (a) training losses; and (b) image quality metrics.

identify and classify low-quality images into low-light, overexposed, and 
blurred images (Section 2.2). (3) The ARCGAN approach is developed 
for image restoration (Section 2.3). (4) The restored images are analyzed 
using a crack segmentation program for automatic crack inspection 
(Section 2.4).

2.1. Dataset construction

A comprehensive dataset of concrete images with cracks was con­
structed by combining two datasets, which are a dataset of normal 
concrete crack images available online and a dataset of complex dense 
cracks collected by the authors. The second dataset was collected to 
introduce complex crack patterns, aiming to improve the comprehen­
sibility of the dataset. Masks were generated using the Labelme Toolbox 
[38]. The images were then processed to generate low-quality images to 
train the ARCGAN model. The low-quality images include low-light 
images, overexposed images, and blurred images. The low-quality 

images simulate common issues in drone-captured images: (1) Low-light 
images are images captured in environments with insufficient illumi­
nation. These images suffer from various quality issues due to the lack of 
adequate light. (2) Overexposed images are images where too much 
light has entered the camera sensor, resulting in parts or the entire image 
appearing excessively bright, washed out, or white. (3) Blurred images 
are images in which the details are not sharp, and the boundaries be­
tween different parts of the image are less distinct or smeared. Blurring 
can occur due to various reasons, such as camera shake, moving sub­
jects, or incorrect focus, and results in a loss of high-frequency details 
and less clarity. The low-quality images are generated using the 
following methods:

Low-light images (ILL) were generated by scaling down the pixel 
values according to Eq. (1). 

ILL(x, y) = A⋅I(x, y)
(1) 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 12. Representative results of restoring low-light images using the ARCGAN model.

where I(x, y) is the original pixel value at position (x, y); A is a scaling 
factor less than 1.

Overexposed images (IOP) were created using Eq. (2). 

IOP(x, y) = I(x, y) + B
(2) 

where B is a constant value added to each pixel. A constraint is added to 
ensure pixel values remain within the valid range, where IOP(x, y) =

min(I(x, y) + B , 255).

Blurred images were generated using a Gaussian blur filter [39]. The 
image was convolved with a Gaussian kernel, represented by a matrix of 
the Gaussian function G(X, Y) in Eq. (3). 

G(X, Y) =
1
2πσ2e
X2+Y2

2σ2
(3) 

where σ is the standard deviation, commonly set to 1; X and Y are the 
horizontal and vertical distances from the kernel center, determined by 
kernel size (e.g., for a 3 × 3 kernel, X and Y are −1, 0, 1). Each element in 
the kernel is a weight based on its distance from the center. The Gaussian 
kernel works as a sliding window and convolves with the image, cal­
culates a weighted sum of the neighboring pixels and replace the orig­
inal pixel value with the calculated results.

2.2. Identification of low-quality images

Low-quality images were identified using Laplacian variance and 
brightness: (1) The Laplacian variance was used to identify blurred 
images [40]. First, an RGB image was converted to grayscale. Then, the 
Laplacian operator was applied to highlight regions with rapid intensity 
changes. Finally, the Laplacian variance was calculated. High variance 
represents a sharp image, and low variance represents a blurred image. 
(2) The brightness of an image was evaluated with the average pixel 
value. An RGB image was converted to grayscale, and the pixel values 

(0–255) were averaged. The pixel value distributions of images gener­
ated in Section 2.1 are shown in Fig. 2. Low-light images have low pixel 
values, and overexposed images have high pixel values, allowing for 
threshold-based identification of low-quality images.

Based on the evaluation of Laplacian variance and brightness, an 
approach for identifying low-quality images is proposed, and the flow­
chart is shown in Fig. 3. Frist, the average Laplacian variance (L) of an 
image is calculated. If L is below the threshold (T1), the image is blurred; 
Otherwise, if the L value is above the threshold (T1), the image is a sharp 
image. Then, the average pixel value (P) is calculated. If the P value is 
below the threshold (T2), the image is a low-light image; if the P value is 
above the threshold (T3), the image is overexposed; otherwise, if the P 
value is between thresholds T2 and T3, the image is a normal image.

2.3. Improvement of image quality

In this research, the Pix2Pix-based CGAN [34] was improved by 
replacing the generator with the AttentionResidualUNet and using the 
Wasserstein loss with a gradient penalty (WGP) as the loss function. 
Enhancing the generator often yields significant and immediate im­
provements in GAN-based models, as stated in references [41]. 
Improving the loss function, such as using the WGP loss, enhances the 
performance of GAN by ensuring smoother and more reliable gradient 
updates, thereby leading to more effective convergence [42].

2.3.1. Generator
An advanced AttentionResidualUNet was designed as generator, 
integrating residual blocks (RB), self-attention (SA), and multi-head self- 
attention mechanisms (MHSA), as illustrated in Fig. 4. It includes a 
down-sampling path with RB for feature extraction, a bottleneck with 
MHSA to capture long-range dependencies, and an up-sampling path 
incorporates SA to refine features. Skip connections between 

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 13. Representative results of SSIM maps for the restoration of low-light images.

corresponding layers in the down-sampling and up-sampling paths 
preserve spatial information, allowing the model to focus on important 
regions and enhance detailed feature extraction. A summary of the 
model structure is shown in Table 1. The network architecture begins 
with down-sampling blocks (Down1 to Down4), that increase channels 
from 3 to 512 using residual blocks, followed by a MHSA maintaining 
512 channels. The up-sampling process (Up1 to Up4) combines decon­
volutional layers and RB, reducing channels from 512 to 64, with skip 
connections (Skip1 to Skip4) incorporating feature maps from the cor­
responding down-sampling layers. The final output layer is a convolu­
tional layer that reduces the channels from 64 to 3.

A RB is a fundamental component in deep learning models, featuring 
skip connections that bypass one or more layers [43]. Skip connections 
preserves important features, enhances network performance and ac­
curacy, and maintain fine details for image restoration.

Self-attention allows a model to consider different parts of the input 
data, rather than relying solely on fixed patterns [44]. As shown in 
Fig. 5, an input image is converted into a feature map (F) with dimension 
of B × C × W × H through convolutional layers. H and W are the height 
and width of the feature map, B is the batch size, and C is the number of 
channels. F is linearly transformed into three matrices: Query (Q), Key 
(K), and Value (V) using 1 × 1 convolutions. Attention scores (QKT) are 
computed by multiplying the Q with the K using a scaled dot-product. 
The Softmax function is then applied to the attention scores to convert 
them into a probability distribution, forming the attention matrix. The V 
and the transposed attention matrix are then multiplied, resulting in an 
output feature map with a dimension of B × C × (W × H). Finally, the 
feature map is reshaped to original shape of B × C × W × H. This 
mechanism enables models to capture global dependencies within the 
input data, enhancing their ability to process complex patterns in the 

images, such as low contrast and fine details within concrete cracks.

MHSA enhances the self-attention mechanism by employing multiple 
self-attention heads in parallel [45]. The input is projected into several 
sets of Q, K, and V matrices, with each set representing a distinct 
attention head. Each head computes self-attention independently, pro­
ducing different attention scores and outputs. The outputs are then 
concatenated and undergo a final linear transformation to merge the 
information from all heads into a single output representation. This 
approach allows the model to capture various aspects of the input data, 
resulting in richer nuanced representations. An illustration of MSHA is 
shown in Fig. 6.

2.3.2. Discriminator
PatchGAN is a discriminator that classifies patches of an image 
rather than the entire image [46]. It consists of a series of convolutional 
layers followed by normalization and activation functions, with the final 
layer outputting a classification score for each patch. PatchGAN is 
effective for tasks such as image-to-image translation because it en­
courages the generator to produce fine-grained details, aiming at 
improving the overall quality of the generated images.

2.3.3. Loss function
Instead of binary cross-entropy loss, ARCGAN uses the Wasserstein 
loss with gradient penalty term (WGP) as its loss function. Gradient 
penalty term is used to penalize the model if the gradient norm deviates 
from 1. This helps maintain the stability of the training process. The 
discriminator loss (DLoss) uses WGP loss to distinguish between real and 
generated images. The generator loss (GLoss) measures the difference 
between the ground truth and generated images. By combining these 
two losses, ARCGAN balances generating visually convincing images 

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 14. Representative results of restoring overexposed images using the ARCGAN model.

with maintaining high fidelity to the original input, which is crucial for 
image-to-image translation. The loss functions for the generator and 
discriminator are shown in Eq. (4) and Eq. (5), respectively. 

[(

)2 ]

DLoss = Ex∼Pr[D(x) ] −Ez∼Pz[D(G(z) ) ] + λEˆx∼Pˆx

||∇ˆxD(̂x) | |2 −1

(4) 

GLoss = −Ez∼pz[D(G(z) ) ]
(5) 

2.4. Semantic segmentation

LinkNet is a deep neural network designed for semantic segmenta­
tion [47], has shown strong performance on crack segmentation 
[48,49]. In this research, LinkNet was used to test the effectiveness of 
image restoration with ARCGAN.

2.5. Performance metrics

The Peak Signal-to-Noise Ratio (PSNR), defined in Eq. (6), was 
adopted to evaluate image quality [50]. PSNR quantifies the logarithmic 
value of the Mean Square Error (MSE) between the original image and 
reconstructed image relative to the maximum possible pixel value. A 
high PSNR means higher image quality and lower distortion. 

( MAXI

)

PSNR = 20log10

(6) 

MSE
√

where MAXI is the maximum pixel value of the original image; and MSE 
is the average squared difference between the pixel values of the original 
and reconstructed image.

The Structural Similarity Index (SSIM), as defined in Eq. (7), is a 

metric for assessing the similarity between two images [50]. SSIM 
evaluates image quality based on three components: luminance, 
contrast, and structure. SSIM values range from 0 to 1, and 1 indicates 
the best quality. The SSIM was calculated using a sliding window 
approach. For each calculation, an N × N window was taken from the 
target and reference images to calculate SSIM index. 

(

2μxμxy + C1
)(

2σxy + C2
)

SSIM(x, y) =

)
(7) 

(

)(

μ2

x + μ2

y + C1

σ2

x + σ2

y + C2

where x is the matrix data from a window in the target image; y is the 
matrix data from a window in the reference image; C1 and C2 are small 
constants introduced to avoid division by zero, with C1 = 0.0001 and C2 
= 0.0009; μx and μy are the mean values of x and y, respectively; σx and 
σy are the variances of x and y, respectively; and σxy is the covariance 
between x and y.

A normalized confusion matrix is used to evaluate the performance 
of low-quality images identification approach in Section 2.2 [51]. It 
visualizes classification accuracy by showing the frequency of correct 
and incorrect classifications, divided by the total samples in each cate­
gory. Each row represents the actual classes, and each column represents 
predicted classes. The matrix size is n × n, where n is the number of 
classes.

Crack segmentation accuracy was evaluated using the Intersection 
over Union (IoU) and the Dice Coefficient (F1), as defined in Eq. (8) and 
Eq. (9) [52]: 

IoU = Predicted results ∩Ground truth

Predicted results ∪Ground truth
(8) 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 15. Representative results of SSIM maps for the restoration of overexposed images.

F1 =
2TP
2TP + FP + FN
(9) 

where TP, FP, and FN are true positive, false positive, and false negative, 
respectively. Both IoU and F1 range from 0 to 1, with 1 indicating the 
highest accuracy.

3. Implementation and performance evaluation

3.1. Dataset preparation

Representative images are shown in Fig. 7. The ARCGAN models for 
image restoration are trained on images shown in Fig. 7(a) to Fig. 7(d). A 
dataset of 1000 normal images, including 500 open-source [53] and 500 
collected by the authors was used. From these, 3000 low-quality images 
were generated: 1000 low-light, 1000 overexposed, and 1000 blurred. 
The dataset was split into a training set (80 %) and a testing set (20 %). 
Low-light images were created with scaling factors of 0.3 to 0.5, over­
exposed images with constant values of 45 to 55, and blurred images 
with kernel sizes of 3 × 3, 5 × 5, and 7 × 7.

The images in Fig. 7(a) and Fig. 7(e) were utilized to train a seg­
mentation model. The dataset included 400 images of concrete cracks 
extracted from normal-image dataset, comprising 200 images of normal 
concrete cracks and 200 images of complex cracks. Each image was 
resized to 256 × 256 pixels prior to the training of deep learning models. 
The dataset was randomly divided into a training set (70 %), a validation 
set (20 %), and a testing set (10 %).

3.2. Determination of thresholds

The average Laplacian variance results of 1000 normal, 1000 low- 

light, 1000 overexposed, and 1000 blurred images were 277.8, 12.6, 
219.2, and 1.6, respectively, as shown in Fig. 8(a). The Laplacian vari­
ance method was used to quantify the blurriness of an image based on 
the rapid intensity change. The results reveal that the low-light images 
obscured some edge features due to poor contrast; the overexposed 
images retained edge features; and the blurred images lost edge features. 
The results of the average pixel value for 1000 normal, 1000 low-light, 
1000 overexposed, and 1000 blurred images were 164.3, 32.2, 222.1, 
and 164.3, respectively, as shown in Fig. 8(b). The pixel value of an 
image is affected by various lighting conditions. The results show that 
the low-light images had low average pixel values; the overexposed 
images had high average pixel values; and the blurred images had the 
same average pixel values as sharp images.

Based on the above results and observations, the thresholds can be 
determined as follows: (1) The threshold (T1) for average Laplacian 
variance is set at 2. Images with a variance lower than 2 are considered 
blurred. (2) The lower threshold (T2) and upper threshold (T3) for 
average pixel value are 50 and 200, respectively. Images with an 
average pixel value below 50 are considered low-light, and those above 
200 are considered overexposed. After setting the thresholds, the 
developed method was tested on 500 low-light images, 500 overexposed 
images, 500 blurred images, and 500 normal images extracted from the 
dataset. The overall identification accuracy exceeded 94 %, demon­
strating the effectiveness of the proposed method, as shown in Fig. 8(c).

3.3. Training process

The proposed generative approach has been implemented using 
Python 3.10.2 and PyTorch 1.13. The ARCGAN models were trained on 
an RTX-4090 GPU (24 GB memory). In the training process, the Adam 
optimizer with a learning rate of 2 × 10−4 was applied to update the 

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 16. Representative results of restoring blurred images using the ARCGAN model.

parameters. The batch size used in training was 4, and the training was 
performed for 200 epochs.

The training losses of the ARCGAN model for restoring low-light 
images are shown in Fig. 9(a). During training, the generator loss (G 
loss) and discriminator loss (D loss) decreased overall. In the final epoch, 
the G loss and D loss were 0.47 and 0.13, respectively, indicating 
improvement in generating realistic images and identifying generated 
images. Fluctuations in losses between the generator and discriminator 
are typical in the training of GAN models. The results of SSIM and PSNR 
scores are shown in Fig. 9(b). The SSIM score measures the similarity 
between generated and real images. The sliding window size of SSIM 
metrics was 11 (default), consistent with [54]. The SSIM increased from 
0.66 to 0.95. The PSNR score measures the quality of the generated 
images in terms of the ratio of signal power to noise power, and the 
PSNR score increased from 16 to 31.4. The significant increase reflects 
notable enhancement of image quality.

The training losses of the ARCGAN model for restoring overexposed 
images is shown in Fig. 10(a). During training, the G loss and D loss 
decreased overall. In the final epoch, both the generator loss and 
discriminator loss were 0.1, showing that the generator has improved 
the ability to create realistic images and the discriminator has improved 
the ability to identify generated images. The results of SSIM and PSNR 
scores are shown in Fig. 10(b). The SSIM increased from 0.77 to 0.96. 
The PSNR score increased from 20.2 to 31.6. The results of high SSIM 
and PSNR values indicate the efficacy of the ARCGAN model in restoring 
overexposed images.

The training losses of the ARCGAN model for restoring blurred im­
ages is shown in Fig. 11(a). Throughout training, G loss and D loss 
decreased overall. By the final epoch, both losses were 0.1, indicating 
improved abilities in generating images and identifying generated im­
ages. Fig. 11(b) shows SSIM and PSNR scores. SSIM increased from 0.43 
to 0.78, and PSNR increased from 16.9 to 28.6. The significant increase 

reflects notable enhancement of image quality.

Compared with the SSIM and PSNR scores of the ARCGAN models for 
restoring low-light and overexposed images, the scores for restoring 
blurred images are relatively low. The lower SSIM and PSNR scores are 
attributed to the ambiguity and loss of spatial information of blurred 
images, making it challenging for the ARCGAN model to reconstruct 
sharp edges and textures.

3.4. Results

3.4.1. Low-light images
Representative results of the ARCGAN model for restoring low-light 
images are shown in Fig. 12. “Normal” means the original images of 
cracked concrete; “Mask” means the images with annotated cracks; 
“Low light” means images processed to simulate low light; “Segmented” 
means crack segmentation on low-light images using LinkNet; 
“Restored” means low-light images restored by the ARCGAN model; and 
“Segmented-1” means crack segmentation on restored images using 
LinkNet.

Segmentation of low-light images is challenging because poor 
lighting makes it difficult to distinguish features. After image restora­
tion, segmentation performance greatly improves. Restored images 
show minimal differences compared to original images. Segmentation 
on restored images achieves an IoU of 0.989 and an F1 of 0.994, 
revealing the efficacy of the ARCGAN.

The SSIM map used to compare the original image and restored 
images are shown in Fig. 13. The numbers show the average SSIM score 
across the sliding windows. The left column shows the original images, 
which are used to evaluate the restored images, and the middle column 
shows the restored images. The SSIM map shows the effectiveness of the 
ARCGAN model in preserving essential features and details in the 
restoration process. The high SSIM values indicate that the restored 

10 
```

## PDF Page 011

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 17. Representative results of SSIM maps for the restoration of blurred images.

Fig. 18. Field verification of the approach for identifying and restoring low- 
quality images.

images are very similar to the original high-quality images.

3.4.2. Overexposed images
Representative segmentation results for overexposure correction 
using ARCGAN are shown in Fig. 14. The segmentation performance on 
overexposed images is poor due to the difficulties in distinguishing 

features from overexposed images. The segmentation model was largely 
improved after the images were improved with the ARCGAN. The 
restored images have minimal differences in resolution, color, and other 
aspects compared with the original high-quality images, achieving high 
SSIM and PSNR values. Segmentation with the improved images ach­
ieved excellent results, with an IoU score of 0.989 and an F1 score of 
0.994, showing high efficacy of the ARCGAN.
SSIM maps used to compare the original and restored overexposed 
images are shown in Fig. 15, highlighting the efficacy of ARCGAN in 
preserving essential features. The high SSIM values (yellow areas) 
indicate that the restored images closely resemble the original over­
exposed images. The comparison underscores the ability of ARCGAN to 
maintain high fidelity in restoring images, ensuring that critical infor­
mation, such as edges, textures, and details, are accurately restored. The 
SSIM map serves as a visual representation of the quality of restoration, 
with high SSIM values reflecting the mitigation of overexposure artifacts 
and the retention of the original integrity.

3.4.3. Blurred images
Representative segmentation results for image deblurring using 
ARCGAN are shown in Fig. 16. The initial segmentation on blurred 
images is poor due to the significant ambiguity and loss of spatial in­
formation caused by blurring. Although ARCGAN improves the seg­
mentation performance, the quality of the restored images remains 
lower than original high-quality images. The restored images exhibit 
some differences in resolution. Despite these challenges, segmentation 
on restored images achieves reasonable results, with an IoU score of 
0.982 and an F1 score of 0.991. This demonstrates the efficacy of 
ARCGAN in deblurring tasks.

Fig. 17 shows the SSIM map for comparing the original and 

11 
```

## PDF Page 012

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Table 2 
Representative crack segmentation results on low-light, overexposed, and blurred images.

Normal
Mask
Low-light
Prediction
Overexposed
Prediction
Blurred
Prediction

F1: 0.220
-
IoU: 0.934

Accuracy
-
-
IoU: 0.153

Table 3 
ARCGAN evaluation on degraded images and segmentation performance.

Image type
Segmentation accuracy

F1 score
IoU

Low-light images
0.220
0.153
Overexposed images
0.934
0.941
Blurred image
0.895
0.891

Low quality images

Low-light enhanced images
0.989
0.994
Overexposed corrected images
0.989
0.994
Deblurred images
0.982
0.991

Restored images

deblurred images. For deblurring task, the SSIM map shows lower per­
formance compared to low-light enhancement and overexposed 
correction tasks. Dark regions indicate lower SSIM values, suggesting 
ARCGAN struggles to fully restore the sharpness and fine details. Despite 
this, deblurred images exhibit improved clarity compared to the blurred 
ones, though the structural fidelity is not as high as in the other tasks. 
This highlights the challenges in deblurring, where restoring intricate 
details and textures is more complex compared to enhancing low-light 
or correcting overexposed images.

3.5. Field verification

The proposed approach was verified though field testing on 30 low- 
quality images collected from an in-service concrete bridge deck: Low- 

F1: 0.941
-
IoU: 0.895

F1: 0.891

light images were captured in the evening when the light was weak; 
overexposed images were captured with strong lighting on the concrete 
surface; and blurred images were captured by moving the camera close 
to the concrete surface, leading to a poor focusing result. The low- 
quality images were analyzed using the proposed identification 
approach. The results showed that low-quality images were identified 
using the selected thresholds (see Section 3.2). These images were then 
processed with ARCGAN models, and the restored images were analyzed 
for crack assessment using the deep learning model, as shown in Fig. 18.

The analysis results showed that ARCGAN models were able to 
restore all low-quality images, despite the presence of noises from field 
testing. Furthermore, crack segmentation results revealed that the deep 
learning model was able to assess cracks from the restored images with 
high accuracy.

4. Discussion

4.1. Evaluation of low-quality images

Crack segmentation performance was evaluated using 400 low-light 
images, 400 overexposed images, and 400 blurred images with corre­
sponding masks. For the low-light images, the IoU was 0.153, and the F1 
score was 0.220. For the overexposed images, the IoU was 0.934, and the 
F1 score was 0.941. For the blurred images, the IoU was 0.895, and the 
F1 score was 0.891. The results are listed in Table 2. The ultra-low 
segmentation accuracy when using low-light images to test the 

12 
```

[EXTRACTION_LIMITATION: physical PDF page 012: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 2

| Normal | Mask | Low-light | Prediction | Overexposed | Prediction | Blurred | Prediction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Accuracy | - | - | IoU: 0.153<br>F1: 0.220 | - | IoU: 0.934<br>F1: 0.941 | - | IoU: 0.895<br>F1: 0.891 |

### Detected grid for Table 3

| Low quality images | Image type<br>Low-light images<br>Overexposed images | Segmentation accuracy<br>F1 score IoU<br>0.220 0.153<br>0.934 0.941 |
| --- | --- | --- |
|  | Blurred image | 0.895 0.891 |
|  | Low-light enhanced images | 0.989 0.994 |
| Restored images | Overexposed corrected images<br>Deblurred images | 0.989 0.994<br>0.982 0.991 |

## PDF Page 013

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Table 4 
Blured, low-light, and overexposed images restoration using various models under different epochs.

Image type
Model
0 epoch
10 epochs
50 epochs
100 epochs
200 epochs

P2P

PSNR
14.4
18.2
19.1
20.6
21.5
SSIM
0.204
0.324
0.374
0.523
0.604

P2P-WGP

Blured

PSNR
17.3
22.7
23.4
24.3
25.7
SSIM
0.333
0.587
0.604
0.625
0.713

ARCGAN

PSNR
16.9
22.6
24.7
26.8
28.6
SSIM
0.429
0.591
0.644
0.715
0.782

P2P

PSNR
13.3
16.2
16.8
17.9
18.0
SSIM
0.243
0.651
0.690
0.721
0.718

P2P-WGP

Low-light

PSNR
13.8
18.4
19.2
20.1
21.4
SSIM
0.380
0.74
0.767
0.785
0.803

ARCGAN

PSNR
16.0
23.9
27.1
29.1
30.9
SSIM
0.658
0.813
0.867
0.902
0.937

P2P

PSNR
15.8
21.1
24.8
26.7
28.4
SSIM
0.368
0.472
0.693
0.845
0.893

P2P-WGP

Overexposed

PSNR
17.7
25.6
27.6
28.4
29.7
SSIM
0.511
0.831
0.886
0.907
0.921

ARCGAN

PSNR
20.2
27.9
30.0
30.9
31.4
SSIM
0.766
0.932
0.949
0.954
0.959

13 
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 013: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 014

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Fig. 19. Comparison of different generators used in ARCGAN. RU: ResUNet; DU: DenseUNet.

segmentation model can be attributed to poor contrast between cracks 
and the intact concrete, making it difficult for the model to distinguish 
different regions [55]. In contrast, for overexposed and blurred images, 
the contrast between cracks and the concrete background remains 
discernible, and edge definitions are better preserved compared to low- 
light images. However, there is some accuracy loss for these low-quality 
images. The low accuracy of crack segmentation using low-quality im­
ages highlights the significance of image restoration.

The evaluation results of the ARCGAN model on blurry, low-light, 
and overexposed images are listed in Table 3. The results show that 
ARCGAN can effectively restore image clarity and detail in blurry im­
ages, enhance visibility in low-light conditions, and correct over­
exposure issues. The segmentation accuracy results show remarkable 
improvements. For low-light images, the F1 score increased from 0.220 
to 0.989, and the IoU score increased from 0.153 to 0.994. Similarly, 
improvements were observed from overexposed images, with the F1 
score increasing from 0.934 to 0.989 and the IoU score increasing from 
0.941 to 0.994. For blurry images, the F1 score increased from 0.895 to 
0.982, and the IoU score increased from 0.891 to 0.991. These results 
confirm the efficacy of ARCGAN-generated images for crack 
segmentation.

4.2. Data generation process

The comparison between the baseline model Pix2Pix (P2P), Pix2Pix 
model with WGP loss (P2P-WGP), and AGCGAN is shown in Table 4. 
When the Pix2Pix model was used to restore blurred images, many ar­
tifacts appeared on the concrete surface due to reduced sharpness and 
contrast, making feature extraction difficult. The lack of effective fea­
tures also led to gradient vanishing, resulting in limited varieties of the 
output images. As shown in Table 4, the artifacts persist from the 
beginning to the end of training. However, when overexposed and low- 
light images were used, this issue was avoided due to the more distinct 
contrast.

Applying WGP loss improved training stability compared with the 
binary loss used in the original Pix2Pix model. WGP loss introduced a 
smoother loss landscape, which helped the model converge more reli­
ably. The gradient penalty term in WGP enforced the Lipschitz 
constraint, ensuring bounded gradients for the discriminator. This 
reduced the risk of artifacts and enhanced the quality of the generated 
images. Additionally, incorporating residual learning and attention 
mechanisms in ARCGAN increased the complexity of the model, 
enabling it to handle more intricate details and significantly improving 
the quality of the generated images.

4.3. Comparison between different generators

The ARCGAN generator has been compared with representative 
generators, including Unet [34], ResUNet [56], and DenseUNet [57]. 
The comparison results are shown in Fig. 19, showing that the ARCGAN 

generator outperforms the Unet, ResUNet, and DenseUNet generators. 
For low-light images, ARCGAN achieved the highest PSNR (31.4) and 
SSIM (0.95), outperforming Unet (PSNR 22.9, SSIM 0.66), ResUNet 
(PSNR 24.6, SSIM 0.88), and DenseUNet (PSNR 23.1, SSIM 0.72). For 
overexposed images, ARCGAN achieved the highest PSNR (31.6) and 
SSIM (0.96), outperforming Unet (PSNR 22.9, SSIM 0.68), ResUNet 
(PSNR 24.6, SSIM 0.87), and DenseUNet (PSNR 26.1, SSIM 0.89). For 
the blurred images, ARCGAN achieved the highest PSNR (28.6) and 
SSIM (0.78), outperforming Unet (PSNR 22.5, SSIM 0.63), ResUNet 
(PSNR 21.5, SSIM 0.58), and DenseUNet (PSNR 21.7, SSIM 0.63).

The AttentionResidualUNet outperforms Unet, ResUNet, and Den­
seUNet due to the enhanced feature extraction ability and attention 
mechanisms. The key differences between the algorithms include: (1) 
Self-attention mechanisms in skip-connection allow the network to focus 
on the most relevant parts of the image, refining important features and 
enhancing the overall quality of the generated images [58]. Self- 
attention enables the model to capture dependencies between 
different parts of the image, leading to more realistic outputs. (2) MHSA 
in the bottleneck layer helps capture long-range dependencies and in­
teractions within the image, which are essential for generating detailed 
and high-quality images. (3) Residual blocks help mitigate the vanishing 
gradient problem, allowing for efficient trainings of deeper networks. By 
integrating attention mechanisms with residual learning, the Atten­
tionResidualUNet effectively combines the strengths of both ap­
proaches, resulting in more efficient feature extraction and utilization, 
thereby leading to improved performance over models that use either 
technique alone.

Table 5 shows the restored images generated using various genera­
tors, including Unet, ResUNet, DenseUNet, and ARCGAN. For low-light 
enhancement and overexposure correction, all models achieve good 
visual results. However, Unet exhibites relative losses in color accuracy 
and grid patterns. For deblurring, ResUNet and DenseUNet perform 
worse than other models. While Unet produces relatively better results 
for deblurring, the presence of significant noise reduces its overall SSIM 
and PSNR scores. Notably, the ARCGAN method achieves the highest 
performance across various tasks, as evidenced by the highest PSNR and 
SSIM values, indicating superior image quality and restoration 
capabilities.

4.4. Comparison of segmentation performance

The ARCGAN generator has been compared with state-of-the-art 
image-to-image translation models, including Pix2Pix [34], Pix2PixHD 
[59], DeblurGAN [32], and Only Need Adversarial Supervision for Se­
mantic Image Synthesis (OASIS) [59]. The comparison results show that 
the ARCGAN consistently achieves the highest Peak Signal-to-Noise 
Ratio (PSNR) and Structural Similarity Index Measure (SSIM) values 
across tasks such as image deblurring, low-light enhancement, and 
overexposed correction, as shown in Table 6. The superior performance 
of ARCGAN can be attributed to two key factors: First, the use of 

14 
```

## PDF Page 015

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Table 5 
Representaive results of image restoration using various generators.

Original
Low-quality
Unet
ResUnet
DenseUnet
ARCGAN

Low-light 

Overexposed

Blurred

Wasserstein GAN with Gradient Penalty (WGP) loss stabilizes the 
training process by providing accurate gradient estimation and over­
coming collapse. Second, the integration of attention mechanisms al­
lows the network to focus on the most relevant parts of the input image, 
enhancing feature extraction and capturing fine details. These advanced 
techniques enable ARCGAN to outperform other models, making it 
highly effective for challenging image-to-image translation tasks.

Table 7 shows the crack segmentation results on restored images 
using different CGAN models. AGCGAN outperforms the others due to 
the higher quality of its generated images, achieving superior segmen­
tation accuracy with an F1 score of 0.994 and an IoU score of 0.991. This 
proves the abiltiy of the model to accurately segment cracks using 

restored images.

4.5. Furture research

The following research opportunities have been identified: (1) The 
accuracy of the model for deblurring is lower than that of low-light 
enhancement and overexposure correction, and fine-tuning the model 
is necessary to further improve the accuracy. (2) The simulation in a 
laboratory environment is relatively simple. The generalization perfor­
mance of the proposed method needs to be verified. For instance, the 
dataset used in this study is based on concrete surface cracks. Due to 
variations in texture and contrast between cracks and the material 

15 
```

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 016

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Table 6 
Representative results of image restoration using different CGAN models.

Normal
Pix2Pix
Pix2PixHD
DeblurGAN
OASIS
ARCGAN

Blurred

PSNR
-
22.5
24.5
20.8
25.4
28.6
SSIM
-
0.63
0.67
0.54
0.72
0.78

Low-Light

PSNR
-
22.9
27.5
24.7
28.5
31.4
SSIM
-
0.66
0.88
0.78
0.90
0.95

Overexposed

PSNR
-
22.9
20.5
23.3
26.2
31.6
SSIM
-
0.68
0.67
0.82
0.88
0.96

surface, the performance of proposed may not be as effective on pave­
ment cracks, which have different characteristics. (3) The effectiveness 
in complex scenes requires further validation, such as images containing 
multiple types of impairment simultaneously. (4) The blurry considered 
in this study primarily focuses on Gaussian blurry for simulating camera 
focus blurry. However, motion blurry can be a major source of blurry 
when robots are employed to capture images. Motion blurry occurs 
when there is relative movement between the camera and the subject 
during exposure, differing significantly from Gaussian blurry and pre­
senting additional challenges. Additionally, obtaining sufficient motion 
blur datasets is a problem that needs to be addressed.

5. Conclusions

This paper presented a generative computer vision approach to 
restore low-quality images of cracked concrete. The approach utilizes 

ARCGAN models, which integrate attention mechanisms and residual 
networks to improve the performance of CGAN. The developed ARCGAN 
models can be utilized to restore low-light images, overexposed images, 
and blurred images. Based on the above investigations, the following 
conclusions are drawn:

• The ARCGAN approach can generate high-quality artificial images 
for image restoration tasks, including low-light enhancement, over­
exposure correction, and deblurring. When 1000 impaired images 
were used to train the ARCGAN model, the SSIM and PSNR values for 
low-light enhancement reached 0.95 and 31.4, respectively. The 
restored images tested on segmentation models achieved IoU scores 
of 0.989 and 0.994. For the overexposure correction task, the SSIM 
and PSNR values were 0.96 and 31.6, respectively, with the restored 
images achieving IoU scores of 0.989 and 0.994 on segmentation 
models. For the deblurring task, the SSIM and PSNR values were 0.78 

16 
```

### Detected grid for Table 6

|  | Normal | Pix2Pix | Pix2PixHD | DeblurGAN | OASIS | ARCGAN |
| --- | --- | --- | --- | --- | --- | --- |
| Blurred |  |  |  |  |  |  |
| PSNR | - | 22.5 | 24.5 | 20.8 | 25.4 | 28.6 |
| SSIM | - | 0.63 | 0.67 | 0.54 | 0.72 | 0.78 |
| Low-Light |  |  |  |  |  |  |
| PSNR | - | 22.9 | 27.5 | 24.7 | 28.5 | 31.4 |
| SSIM | - | 0.66 | 0.88 | 0.78 | 0.90 | 0.95 |
| Overexposed |  |  |  |  |  |  |
| PSNR | - | 22.9 | 20.5 | 23.3 | 26.2 | 31.6 |
| SSIM | - | 0.68 | 0.67 | 0.82 | 0.88 | 0.96 |

## PDF Page 017

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

Table 7 
Crack segmentation on restorated images generated through different CGAN models.

Mask
Pix2Pix
Pix2PixHD
DeblurGAN
OASIS
ARCGAN

Blurred

F1 score
-
0.514
0.787
0.735
0.975
0.982

IoU score
-
0.452
0.802
0.744
0.983
0.991

Low-Light

F1 score
-
0.954
0.974
0.971
0.972
0.989

IoU score
-
0.961
0.978
0.973
0.976
0.994

Overexposed

F1 score
-
0.949
0.945
0.967
0.982
0.989

IoU score
-
0.953
0.947
0.965
0.986
0.994

and 28.6, respectively, with IoU scores of 0.982 and 0.991 for the 
restored images. Among these tasks, deblurring proved to be the 
most challenging. The developed ARCGAN generator was further 
compared with various typical generators (Unet, ResUNet, and 
DenseUNet) and virous CGAN models (Pix2Pix, Pix2PixHD, Deblur­
GAN, OASIS), and achieved the highest PSNR and SSIM scores. The 
trained models are also successfully applied to photos taken in the 
real world and performed well.
• The blurred images are generated using Gaussian blur, while the low- 
light and overexposed images are created by adjusting the pixel 
values. The impaired images demonstrate low performance in the 
crack segmentation task. Specifically, the low-light images achieved 
an IoU score of 0.153 and an F1 score of 0.220, the overexposed 
images achieved an IoU score of 0.934 and an F1 score of 0.941, and 
the blurred images achieved an IoU score of 0.895 and an F1 score of 
0.891. Among these, the low-light images prove to be the most 

challenging for crack segmentation, as the pixel value difference 
between cracks and the concrete surface is minimal under low light 
conditions.
• The low-light images, overexposed images, and blurred images can 
be identified by setting thresholds for Laplacian variance and pixel 
value on a target image. In this research, a Laplacian variance of less 
than 2 indicates a blurred image, an average pixel value of less than 
50 indicates a low-light image, and an average pixel value greater 
than 200 indicates an overexposed image. The impaired images 
identification module achieves 100 % accuracy in experimental 
testing.

Further research can be conducted to improve the performance of 
ARCGAN for deblurring and validating its generalization in field testing. 
The field testing should involve diverse datasets, such as pavement 
cracks with varying textures and contrasts, and complex scenes with 

17 
```

### Detected grid for Table 7

|  | Mask | Pix2Pix | Pix2PixHD | DeblurGAN | OASIS | ARCGAN |
| --- | --- | --- | --- | --- | --- | --- |
| Blurred |  |  |  |  |  |  |
| F1 score | - | 0.514 | 0.787 | 0.735 | 0.975 | 0.982 |
| IoU score | - | 0.452 | 0.802 | 0.744 | 0.983 | 0.991 |
| Low-Light |  |  |  |  |  |  |
| F1 score | - | 0.954 | 0.974 | 0.971 | 0.972 | 0.989 |
| IoU score | - | 0.961 | 0.978 | 0.973 | 0.976 | 0.994 |
| Overexposed |  |  |  |  |  |  |
| F1 score | - | 0.949 | 0.945 | 0.967 | 0.982 | 0.989 |
| IoU score | - | 0.953 | 0.947 | 0.965 | 0.986 | 0.994 |

## PDF Page 018

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

multiple impairments. Additionally, addressing the challenges posed by 
motion blur, which differs from Gaussian blur, is also essential for 
practical applications when robots are utilized to collect images.

CRediT authorship contribution statement

Pengwei Guo: Writing – original draft, Software, Methodology, 
Investigation, Formal analysis, Data curation. Xiangjun Meng: Writing 
– review & editing, Visualization, Validation, Investigation, Data cura­
tion. Weina Meng: Writing – review & editing, Resources, Project 
administration, Methodology, Funding acquisition. Yi Bao: Writing – 
review & editing, Supervision, Resources, Project administration, 
Methodology, Funding acquisition, Conceptualization.

Declaration of competing interest

The authors declare the following financial interests/personal re­
lationships which may be considered as potential competing interests:

Weina Meng received funding from the National Science Foundation 
of the United States. Yi Bao received funding from the Department of 
Transportation and the National Science Foundation of the United 
States.

Data availability

Data will be made available on request.

Acknowledgement

This research was funded by the United States National Science 
Foundation [award numbers: CMMI-2046407 and CPS-2305882] and 
the United States Department of Transportation [award number: 
693JK32310008POTA].

References

[1] D. Straub, V. Malioka, M.H. Faber, A framework for the asset integrity management 

of large deteriorating concrete structures, Struct. Infrastruct. Eng. 5 (3) (2009) 
199–213, https://doi.org/10.1080/15732470601017369.
[2] M.H. Faber, J.D. Sorensen, Indicators for inspection and maintenance planning of 

concrete structures, Struct. Saf. 24 (2–4) (2002) 377–396, https://doi.org/ 
10.1016/S0167-4730(02)00033-4.
[3] X. Tan, J. Du, Q. Zhang, W. Meng, Y. Bao, Monitoring restrained shrinkage and 

cracks of ultra-high-performance concrete (UHPC) using distributed fiber optic 
sensors, Constr. Build. Mater. 422 (2024) 135789, https://doi.org/10.1016/j. 
conbuildmat.2024.135789.
[4] B. Kim, S. Cho, Image-based concrete crack assessment using mask and region- 

based convolutional neural network, Struct. Control. Health Monit. 26 (8) (2019) 
e2381, https://doi.org/10.1002/stc.2381.
[5] Y. Liu, M. Hajj, Y. Bao, Review of robot-based damage assessment for offshore wind 

turbines, Renew. Sust. Energ. Rev. 158 (2022) 112187, https://doi.org/10.1016/j. 
rser.2022.112187.
[6] Y. Liu, Y. Bao, Review on automated condition assessment of pipelines with 

machine learning, Adv. Eng. Inform. 53 (2022) 101687, https://doi.org/10.1016/j. 
aei.2022.101687.
[7] S. Poorghasem, Y. Bao, Review of robot-based automated measurement of 

vibration for civil engineering structures, Measurement 207 (2023) 112382, 
https://doi.org/10.1016/j.measurement.2022.112382.
[8] S. Tavasoli, S. Poorghasem, X. Pan, T.Y. Yang, Y. Bao, Autonomous post-disaster 

indoor navigation and survivor detection using low-cost micro aerial vehicles, 
Comput. Aided Civ. Inf. Eng. (2024) 1–15, https://doi.org/10.1111/mice.13319.
[9] Z. Hao, C. Lu, Z. Li, Highly accurate and automatic semantic segmentation of 

multiple cracks in engineered cementitious composites (ECC) under dual pre- 
modification deep-learning strategy, Cem. Concr. Res. 165 (2023) 107066, https:// 
doi.org/10.1016/j.cemconres.2022.107066.
[10] R. Kirthiga, S. Elavenil, A survey on crack detection in concrete surface using image 

processing and machine learning, J. Build. Pathol. Rehabil. 9 (1) (2024) 15, 
https://doi.org/10.1007/s41024-023-00371-6.
[11] M. Gomera, Y. Ballim, An artificial intelligence approach to detection and 

assessment of concrete cracks based on visual inspection photographs, in: 
International Conference on Concrete Repair, Rehabilitation and Retrofitting 364, 
2022, p. 05020, https://doi.org/10.1051/matecconf/202236405020.
[12] Y. Pan, G. Zhang, L. Zhang, A spatial-channel hierarchical deep learning network 

for pixel-level automated crack detection, Autom. Constr. 119 (2020) 103357, 
https://doi.org/10.1016/j.autcon.2020.103357.

[13] Z. Liu, Y. Cao, Y. Wang, W. Wang, Computer vision-based concrete crack detection 

using U-net fully convolutional networks, Autom. Constr. 104 (2019) 129–139, 
https://doi.org/10.1016/j.autcon.2019.04.005.
[14] H. Fu, D. Meng, W. Li, Y. Wang, Bridge crack semantic segmentation based on 

improved Deeplabv3+, J. Mar. Sci. Eng. 9 (6) (2021) 671, https://doi.org/ 
10.3390/jmse9060671.
[15] X. Sun, Y. Xie, L. Jiang, Y. Cao, B. Liu, DMA-net: DeepLab with multi-scale 

attention for pavement crack segmentation, IEEE Trans. Intell. Transp. Syst. 23 
(10) (2022) 18392–18403, https://doi.org/10.1109/TITS.2022.3158670.
[16] E.A. Shamsabadi, C. Xu, A.S. Rao, T. Nguyen, T. Ngo, D. Dias-da-Costa, Vision 

transformer-based autonomous crack detection on asphalt and concrete surfaces, 
Autom. Constr. 140 (2022) 104316, https://doi.org/10.1016/j. 
autcon.2022.104316.
[17] H. Li, H. Zhang, H. Zhu, K. Gao, H. Liang, J. Yang, Automatic crack detection on 

concrete and asphalt surfaces using semantic segmentation network with 
hierarchical transformer, Eng. Struct. 307 (2024) 117903, https://doi.org/ 
10.1016/j.engstruct.2024.117903.
[18] Z. Hao, C. Lu, User-friendly end-to-end fiber identification for fiber-reinforced 

cementitious composites (FRCC) through deep learning, Constr. Build. Mater. 403 
(2023) 133169, https://doi.org/10.1016/j.conbuildmat.2023.133169.
[19] M. Chang, H. Feng, Z. Xu, Q. Li, Low-light image restoration with short-and long- 

exposure raw pairs, IEEE Trans. Multimed. 24 (2021) 702–714, https://doi.org/ 
10.1109/TMM.2021.3058586.
[20] A. Munasinghe, K. Chathumini, Motion deblurring through autoencoder-based 

image restoration, in: 2024 4th International Conference on Advanced Research in 
Computing (ICARC), 2024, pp. 137–142, https://doi.org/10.1109/ 
ICARC61713.2024.10499706.
[21] Z. Zhang, S. Zhang, R. Wu, Z. Yan, W. Zuo, Bracketing is all you need: Unifying 

image restoration and enhancement tasks with multi-exposure images, ArXiv 
Preprint arXiv:.00766, 2024, https://doi.org/10.48550/arXiv.2401.00766.
[22] Y. Vardi, D. Lee, From image deblurring to optimal investments: maximum 

likelihood solutions for positive linear inverse problems, J. R. Stat. Soc. Ser. B (Stat 
Methodol.) 55 (3) (1993) 569–598, https://doi.org/10.1111/j.2517-6161.1993. 
tb01925.x.
[23] R. Wang, D. Tao, Recent progress in image deblurring, ArXiv Preprint arXiv: 

.00045, 2014, https://doi.org/10.48550/arXiv.1409.6838.
[24] P.P. Banik, R. Saha, K.-D. Kim, Contrast enhancement of low-light image using 

histogram equalization and illumination adjustment, in: 2018 International 
Conference on Electronics, Information, and Communication, 2018, pp. 1–4, 
https://doi.org/10.23919/ELINFOCOM.2018.8330564.
[25] X. Guo, Y. Li, H. Ling, LIME: low-light image enhancement via illumination map 

estimation, IEEE Trans. Image Process. 26 (2) (2016) 982–993, https://doi.org/ 
10.1109/TIP.2016.2639450.
[26] E.H. Land, J.J. McCann, Lightness and retinex theory, Josa 61 (1) (1971) 1–11, 

https://doi.org/10.1364/JOSA.61.000001.
[27] M.A. Abebe, T. Pouli, J. Kervec, C. Larabi, Color clipping and over-exposure 

correction, Rendering - Experimental Ideas Implement. (2015) 75–86, https://doi. 
org/10.2312/sre.20151169.
[28] L. Yuan, J. Sun, Automatic exposure correction of consumer photographs, in: 12th 

European Conference on Computer Vision (ECCV), 2012, pp. 771–785, https://doi. 
org/10.1007/978-3-642-33765-9_55.
[29] M.A. Abebe, A. Booth, J. Kervec, T. Pouli, M.-C. Larabi, Towards an automatic 

correction of over-exposure in photographs: application to tone-mapping, Comput. 
Vis. Image Underst. 168 (2018) 3–20, https://doi.org/10.1016/j. 
cviu.2017.05.011.
[30] M.T. Rasheed, D. Shi, H. Khan, A comprehensive experiment-based review of low- 

light image enhancement methods and benchmarking low-light image quality 
assessment, Signal Process. 204 (2023) 108821, https://doi.org/10.1016/j. 
sigpro.2022.108821.
[31] M. Li, J. Liu, W. Yang, X. Sun, Z. Guo, Structure-revealing low-light image 

enhancement via robust retinex model, IEEE Trans. Image Process. 27 (6) (2018) 
2828–2841, https://doi.org/10.1109/TIP.2018.2810539.
[32] O. Kupyn, V. Budzan, M. Mykhailych, D. Mishkin, J. Matas, Deblurgan: blind 

motion deblurring using conditional adversarial networks, Proc. IEEE Conf. 
Comput. Vis. Pattern Recognit. (2018) 8183–8192, https://doi.org/10.1109/ 
CVPR.2018.00854.
[33] J. Liu, W. Sun, M. Li, Recurrent conditional generative adversarial network for 

image deblurring, IEEE Access 7 (2018) 6186–6193, https://doi.org/10.1109/ 
ACCESS.2018.2888885.
[34] P. Isola, J.-Y. Zhu, T. Zhou, A.A. Efros, Image-to-image translation with conditional 

adversarial networks, in: Proceedings of the IEEE Conference on Computer Vision 
and Pattern Recognition, 2017, pp. 1125–1134, https://doi.org/10.1109/ 
CVPR.2017.632.
[35] H. Chu, L. Deng, H. Yuan, L. Long, J. Guo, A transformer and self-cascade 

operation-based architecture for segmenting high-resolution bridge cracks, Autom. 
Constr. 158 (2024) 105194, https://doi.org/10.1016/j.autcon.2023.105194.
[36] P. Guo, W. Meng, Y. Bao, Automatic identification and quantification of dense 

microcracks in high-performance fiber-reinforced cementitious composites through 
deep learning-based computer vision, Cem. Concr. Res. 148 (2021) 106532, 
https://doi.org/10.1016/j.cemconres.2021.106532.
[37] A. Valikhani, A. Jaberi Jahromi, S. Pouyanfar, I.M. Mantawy, A. Azizinamini, 

Machine learning and image processing approaches for estimating concrete surface 
roughness using basic cameras, Comput. Aided Civ. Inf. Eng. 36 (2) (2021) 
213–226, https://doi.org/10.1111/mice.12605.
[38] Labelme Toolbox. https://github.com/labelmeai/labelme.

18 
```

## PDF Page 019

```text
P. Guo et al.                                                                                                                                                                                                                                     
Automation in Construction 168 (2024) 105787 

[39] M.E. Osadebey, M. Pedersen, D.L. Arnold, K.E. Wendel-Mitoraj, Blind blur 

assessment of MRI images using parallel multiscale difference of Gaussian filters, 
Biomed. Eng. Online 17 (2018) 1–22, https://doi.org/10.1186/s12938-018-0514- 
4.
[40] R. Bansal, G. Raj, T. Choudhury, Blur image detection using Laplacian operator and 

Open-CV, in: 2016 International Conference System Modeling & Advancement in 
Research Trends (SMART), IEEE, 2016, https://doi.org/10.1109/ 
SYSMART.2016.7894491.
[41] L. Fetty, T. L¨ofstedt, G. Heilemann, H. Furtado, N. Nesvacil, T. Nyholm, D. Georg, 

P. Kuess, Investigating conditional GAN performance with different generator 
architectures, an ensemble model, and different MR scanners for MR-sCT 
conversion, Phys. Med. Biol. 65 (10) (2020) 105004, https://doi.org/10.1088/ 
1361-6560/ab857b.
[42] J. Zhong, J. Huyan, W. Zhang, H. Cheng, J. Zhang, Z. Tong, X. Jiang, B. Huang, 

A deeper generative adversarial network for grooved cement concrete pavement 
crack detection, Eng. Appl. Artif. Intell. 119 (2023) 105808, https://doi.org/ 
10.1016/j.engappai.2022.105808.
[43] K. He, X. Zhang, S. Ren, J. Sun, Deep residual learning for image recognition, in: 

Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition, 
2016, pp. 770–778, https://doi.org/10.1109/cvpr.2016.90.
[44] H. Zhao, J. Jia, V. Koltun, Exploring self-attention for image recognition, in: 

Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern 
Recognition, 2020, pp. 10076–10085, https://doi.org/10.1109/ 
CVPR42600.2020.01009.
[45] F. Alamri, A. Dutta, Multi-head self-attention via vision transformer for zero-shot 

learning, ArXiv Preprint arXiv:.00045, 2021, https://doi.org/10.48550/ 
arXiv.2108.00045.
[46] U. Demir, G. Unal, Patch-based image inpainting with generative adversarial 

networks, ArXiv Preprint arXiv:.07422, 2018, https://doi.org/10.48550/ 
arXiv.1803.07422.
[47] A. Chaurasia, E. Culurciello, Linknet: Exploiting encoder representations for 

efficient semantic segmentation, in: IEEE Visual Communications and Image 
Processing, 2017, pp. 1–4, https://doi.org/10.1109/VCIP.2017.8305148.
[48] P. Guo, X. Meng, W. Meng, Y. Bao, Monitoring and automatic characterization of 

cracks in strain-hardening cementitious composite (SHCC) through intelligent 

interpretation of photos, Compos. Part B Eng. 242 (2022) 110096, https://doi.org/ 
10.1016/j.compositesb.2022.110096.
[49] P. Guo, W. Meng, Y. Bao, Intelligent characterization of complex cracks in strain- 

hardening cementitious composites based on generative computer vision, Constr. 
Build. Mater. 411 (2024) 134812, https://doi.org/10.1016/j. 
conbuildmat.2023.134812.
[50] A. Hore, D. Ziou, Image quality metrics: PSNR vs. SSIM, in: 20th International 

Conference on Pattern Recognition, 2010, pp. 2366–2369, https://doi.org/ 
10.1109/ICPR.2010.579.
[51] F.A. Batarseh, R. Yang, Data Democracy: At the Nexus of Artificial Intelligence, 

Software Development, and Knowledge Engineering, 2020, https://doi.org/ 
10.1016/C2018-0-04003-7.
[52] D. Dais, I.E. Bal, E. Smyrou, V. Sarhosis, Automatic crack classification and 

segmentation on masonry surfaces using convolutional neural networks and 
transfer learning, Autom. Constr. 125 (2021) 103606, https://doi.org/10.1016/j. 
autcon.2021.103606.
[53] Concrete Crack Images for Classification, Link, https://www.kaggle.com/datasets 

/arnavr10880/concrete-crack-images-for-classification.
[54] Structural similarity index measure (SSIM), Link, https://lightning.ai/docs/torch 

metrics/stable/image/structural_similarity.html.
[55] S.W. Cho, N.R. Baek, J.H. Koo, M. Arsalan, K.R. Park, Semantic segmentation with 

low light images by modified CycleGAN-based image enhancement, IEEE Access 8 
(2020) 93561–93585, https://doi.org/10.1109/ACCESS.2020.2994969.
[56] Z. Zhang, Q. Liu, Y. Wang, Road extraction by deep residual u-net, IEEE Geosci. 

Remote Sens. Lett. 15 (5) (2018) 749–753, https://doi.org/10.1109/ 
LGRS.2018.2802944.
[57] S. Cai, Y. Tian, H. Lui, H. Zeng, Y. Wu, G. Chen, Dense-UNet: a novel multiphoton 

in vivo cellular image segmentation model based on a convolutional neural 
network, Quant. Imaging Med. Surg. 10 (6) (2020) 1275, https://doi.org/ 
10.21037/qims-19-1090.
[58] J. Deng, W. Song, D. Liu, Q. Li, G. Lin, H. Wang, Improving the spatial resolution of 

solar images using generative adversarial network and self-attention mechanism, 
Astrophys. J. 923 (1) (2021) 76, https://doi.org/10.3847/1538-4357/ac2aa2.
[59] S. Li, X. Zhao, High-resolution concrete damage image synthesis using conditional 

generative adversarial network, Autom. Constr. 147 (2023) 104739, https://doi. 
org/10.1016/j.autcon.2022.104739.

19 
```
