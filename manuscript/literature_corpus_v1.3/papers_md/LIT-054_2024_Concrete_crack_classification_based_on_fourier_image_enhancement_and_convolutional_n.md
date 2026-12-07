---
paper_id: "LIT-054"
original_filename: "2024 Concrete crack classification based on fourier image enhancement and convolutional neural network.pdf"
original_relative_path: "papers/2024 Concrete crack classification based on fourier image enhancement and convolutional neural network.pdf"
original_pdf_sha256: "38ed346b65b1a330d3b8bc87174e663ddd221428f91721f27f6918f8d755b8bd"
title: "Concrete crack classification based on fourier image enhancement and convolutional neural network"
authors: "Sun, Xiaoli and Yang, Jun and Huang, Wei and Teng, Shuai"
year: 2024
journal_or_conference: "Discover Civil Engineering"
doi: "10.1007/s44290-024-00107-6"
pdf_page_count: 18
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Discover Civil Engineering

Case Study

Concrete crack classification based on fourier image enhancement 
and convolutional neural network

Xiaoli Sun1 · Jun Yang1 · Wei Huang2,3 · Shuai Teng4

Received: 18 July 2024 / Accepted: 8 October 2024

© The Author(s) 2024 
 
OPEN

Abstract
This paper investigates the application of Fourier image enhancement combined with Convolutional Neural Networks 
(CNNs) for detecting cracks in concrete structures. Fourier enhancement is used to preprocess crack images, improving 
their clarity and reducing noise, which in turn enhances the performance of the CNN in accurately classifying cracks. The 
results demonstrate that this combination improves the classification accuracy, with the enhanced images achieving a 
higher accuracy compared to non-enhanced images. Additionally, the study examines the effects of this preprocessing 
on CNN training time. However, accuracy varies depending on the dataset used, with one dataset reaching a maximum 
accuracy of 95% after enhancement. These findings highlight the potential of using frequency-domain image enhance-
ment techniques in conjunction with deep learning models for structural health monitoring.

Keywords  Structural health monitoring · Crack classification · Convolutional neural network · Fourier image 
enhancement · Image processing

1  Introduction

Structural Health Monitoring (SHM) is an important measure for ensuring the safety of infrastructures [1, 2]. The 
common defects of concrete structures are honeycombs, pitted surfaces, exposed rebars, cracks, etc. In particular, 
aging concrete structures are prone to cracking due to changes in load conditions and corrosion [3]. At present, the 
traditional structural detection technology is based on detection equipment or visual assessments to measure and 
assess the location, width and development of cracks, which mainly depends on the accuracy of equipment and 
experience of inspectors [4]. However, due to the accumulation of various errors, the detection results are subjec-
tive, and the detection process is time consuming and labor-intensive [5]. Furthermore, many researchers have 
adopted vibration-based damage detection methods to establish SHM systems [6, 7]. However, due to uncertain 
environmental impacts (such as noise, exicitation, etc.) and technical limitation, there are challenges to apply these 
detection methods in monitoring large-scale infrastructures. Some large SHM research has been done on full-scale 
structures [8, 9], but it requires intensive instrumentation, such as installing many sensors, data integration, and so 
on [10]. Finally, the collected signals may be influenced by structural damages, sensor system failures, noise signals, 

 *  Shuai Teng, tengs93@foxmail.com | 1Guangzhou Municipal Engineering Testing Co., Ltd., Guangzhou 510520, China. 2School 
of Civil and Transportation Engineering, Guangdong University of Technology, Guangzhou 510006, China. 3Fengshan Street Office, 
Xiangzhou District, Zhuhai 519070, China. 4Research Centre for Wind Engineering and Engineering Vibration, Guangzhou University, 
Guangzhou 510006, China.

 Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Vol.:(0123456789)
```

## PDF Page 002

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

etc., and most detection results are contaminated with the measurement errors. It is inevitable that complicated 
signals need to be processed and separated in order to obtain the useful information.

The damage detection methods based on computer vision can intuitively and effectively detect structural dam-
ages [11]. In SHM based on computer vision, researchers usually use image binarization method [12] and image gray-
ing method [13, 14]. An image of concrete cracking is converted into black and white pixels by image binarization 
method, i.e. crack and background pixels. More details of cracks can be saved by converting the image into a gray 
image using the image graying method. However, due to the influence of noise such as illumination and image dis-
tortion, this method still has certain limitations. The effective method to remove image noise is image enhancement 
[15]. Image enhancement technology is an important part of image processing. There are many methods for image 
enhancement, which can be mainly divided into two categories: spatial domain enhancement [16] and frequency 
domain enhancement [17]. Spatial domain enhancement is to operate directly on the pixel values, while frequency 
domain enhancement is to operate on the Fourier transform of the images. The commonly used spatial domain 
enhancement techniques include gray stretching, histogram equalization, neighborhood average, median filtering, 
image sharpening, etc. [18, 19]. The frequency domain enhancement is based on global crack information; while 
the spatial domain reinforcement is based on local crack information [20]. From the perspective of image effect, the 
frequency domain enhancement is ideal; From the perspective of efficiency, the frequency domain enhancement is 
more economical in computational cost than the spatial domain enhancement [19].

Artificial neural network (ANN) is a powerful data processing tool, which provides an effective method to over-
come the above problems, especially in image recognition [21]. The traditional standard neural networks (Back-
propagation) is time-consuming and liable to overfitting. The CNN [22–25] overcomes these problems by adopting 
the partial connections and pooling of neurons, which requires less computation and effectively prevents overfitting, 
making it an effective image recognition method. Recently, some researchers proposed a fast crack location method 
based on image binarization based on a CNN model [26]. By extracting images from videos, a CNN model for crack 
detection was established to detect surface cracks from asphalt pavement images [27]. For crack detection, many 
methods only classify cracks into two categories (crack images and crack-free images), which is far from enough for 
the study of crack detection [28].

Concrete cracks can be classified into transverse cracks, shear cracks and oblique cracks according to their shapes 
[29]. In traditional crack detection tasks, cracks are typically categorized simply as “crack” and “non-crack.” However, 
this research takes into account the directionality and complexity of crack morphology, which can significantly 
impact structural health assessment in real-world applications. To capture these nuances, this paper have classified 
cracks based on their angles during the labeling process. This approach allows for a more detailed representation 
of crack characteristics, as the detection difficulty can vary depending on the crack’s orientation, such as horizontal 
versus vertical cracks, which may appear differently in images and potentially lead to detection errors. By introduc-
ing angle-based labeling, this paper enhance the model’s robustness and accuracy in identifying cracks with vary-
ing orientations, and provide richer diagnostic information that aids engineers in conducting more comprehensive 
structural damage assessments. In this paper, cracks are divided into 0° Crack, 45° Crack, 90° Crack and 135° Crack, 
and Noncrack. Therefore, a CNN is proposed to detect and classify 5 categories of cracks. In traditional methods for 
crack detection, particularly those based on ANN, there are notable limitations. These methods often struggle with 
low-quality images, where reduced resolution, blurriness, or noise significantly impact their performance due to 
their reliance on high-quality input for effective feature extraction. Additionally, traditional ANN methods tend to 
underperform in complex textured backgrounds commonly found in real-world concrete surfaces, where they may 
misclassify or fail to detect cracks amidst shadows, uneven lighting, and other visual interferences. Furthermore, the 
generalization capability of ANN-based methods is often limited, as they require large, diverse datasets for training, 
which are difficult to obtain in practical engineering scenarios. In contrast, this paper proposed method leverages 
Fourier transform for image enhancement, which effectively addresses these limitations. By enhancing fine details 
in low-quality images and filtering out background noise, the Fourier-based approach significantly improves the 
accuracy of crack detection. Moreover, this method enhances the model’s ability to generalize across different sce-
narios by focusing on frequency domain features that are more robust to variations in image quality and background 
complexity. To substantiate these claims, this paper have added comparative experiments in the revised manuscript, 
demonstrating that this paper method consistently outperforms traditional ANN methods in terms of detection 
accuracy and generalization across various datasets. These results clearly highlight the advantages of proposed 
approach over conventional techniques.

Vol:.(1234567890)
```

## PDF Page 003

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

2  Method

In this paper, the crack images were enhanced by the Fourier enhancement algorithm. In order to prove that the 
method has better classification effect, a control experiment was designed to highlight the advantages of the pro-
posed method, that is, the classification accuracy was compared among the original crack images, the crack images 
enhanced by median filter, and the crack images enhanced by Fourier transform.

The process was mainly divided into three parts.
The first part was the investigation on the crack classification of the original images: the untreated training samples 
were directly input into the CNN for training and classification.

The second part was the investigation on the crack classification after Fourier image enhancement: firstly, the 
training samples were processed by Fourier enhancement, and then input into the CNN established in advance for 
training and classification.

The third part was the investigation of crack classification after median filtering enhancement: firstly, the train-
ing samples were processed by a median filter, and then input to the CNN established in advance for training and 
classification.

2.1  Training samples

Concrete cracks can be classified into transverse cracks, shear cracks and oblique cracks according to their shapes. 
In this paper, in order to visually classify cracks, cracks were divided into 5 types: 0° Crack, 45° Crack, 90° Crack, 135° 
Crack, and Noncrack. The categorization of cracks into specific angles (0°, 45°, 90°, and 135°) was chosen to simplify 
the experimental setup and provide a controlled environment for evaluating the model’s performance across varying 
crack orientations. While these specific angles may not cover all possible real-world crack scenarios, the approach 
demonstrates the model’s capability to handle directional variations. This methodology can be expanded to detect 
cracks at any orientation in future research. Therefore, the CNN was proposed to detect and classify these five types 
of cracks, as shown in Fig. 1.

The original images, the images enhanced by median filtering and the images enhanced by Fourier transform were 
trained with the CNN. The numbers of images of the five categories of cracks was shown in the Table 1.

(a) 0�Crack
(b) 45�Crack
(c) 90�Crack

(d) 135�Crack
(e) Noncrack

Fig. 1   The 5 types of cracks

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: physical PDF page 003: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 004

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Table 1   Five categories of 
crack images
Category
Num
Resolution
Bit-depth

0°Crack
530
128 × 128
8 Bit
45°Crack
575
90°Crack
574
135°Crack
569
Noncrack
580
Total
2828

2.2  Image preprocessing

Fourier image enhancement was chosen over other methods due to its ability to enhance global image features and improve 
the visibility of cracks in low-quality images. This method operates in the frequency domain, allowing for effective noise 
reduction and contrast enhancement, which were critical for accurate crack detection. In contrast, the median filter was 
selected for its simplicity and effectiveness in reducing image noise without significantly altering the image’s structural 
details. Although other methods like Histogram Equalization impose a lower computational burden, they may not provide 
the same level of feature enhancement required for this application. The combination of Fourier enhancement or median 
filtering provides a robust preprocessing pipeline that optimizes the input data for CNN training.

2.2.1  Fourier enhancement of the image

In this paper, images were pre-processed by two-dimensional discrete Fourier transform, which was an extension of one-
dimensional discrete Fourier transform. It was an important tool image processing in frequency domain. The spectra (ampli-
tude spectrum and phase spectrum) of an image were obtained by Fourier transform; the amplitude spectrum reflects the 
energy distribution of the image and the phase spectrum can roughly reflect the image contour.

There were three steps in the frequency domain enhancement (as shown in Fig. 2):

1.	 Transform the image from spatial domain to frequency domain by Fourier transform;
2.	 Multiply it with a filter function to enhance the image in frequency domain;
3.	 Finally, the inverse Fourier transform was used to transform the enhanced image from frequency domain to spatial 
domain.

The digital image was represented by f (x, y) , x = 0, 1, … , M −1;y = 0, 1, … , N −1;f (x, y) was the gray scale value of the 
corresponding pixel point (x, y) , The two-dimensional discrete Fourier transform was expressed as [30]:

M−1
∑

N−1
∑

(1)
F(u, v) =
1
MN

f(x, y) exp (−j2휋(ux∕M + vy∕N))

x=0

y=0

where

u = 0, 1, … , M −1 v = 0, 1, … , N −1

Fig. 2   The basic steps of frequency domain enhancement

Vol:.(1234567890)
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 004: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

Fig. 3   Original crack images

The inverse Fourier transform was expressed as:

M−1
∑

N−1
∑

F(u, v) exp (j2휋(ux∕M + vy∕N))

(2)
f(x, y) =

u=0

v=0

The spatial spectrum function, F(u, v) , was generally a complex function, it consists of the real part R(u, v) and the imagi-
nary part I(u, v),

(3)
F(u, v) = R (u, v) + jI (u, v) = |F(u, v)|ej휙(u,v)

(4)
�F(u, v)�=
√

R2(u, v) + I2(u, v)

(5)
휙(u, v) = arctan I (u, v)

R (u, v)

where, |F(u, v)| was the amplitude spectrum and 휙(u, v) was the phase spectrum.

After the image was transformed from the spatial domain to the frequency domain and it can be further enhanced in the 
frequency domain. There were two main methods of frequency enhancement: low-pass filtering and high-pass filtering.

Low-pass filtering can weaken or eliminate the high-frequency components of the Fourier space, while the low-frequency 
components were not affected. The high frequency components correspond to the parts of the image whose gray values 
change greatly, such as region edge and noise, and the filtering removes these components to make the image smooth.

High-pass filtering can weaken or eliminate the low-frequency components of the Fourier space, but does not affect the 
high-frequency components. The low-frequency components correspond to the regions in the image where the gray value 
changes slowly, so it was related to the overall characteristics of the image, such as the contrast and average gray scale value, 
etc. Removeing these components can make the image sharpen. High-pass and low-pass filtering have their own advantages 
and disadvantages in crack image processing. A large number of experiments [31] show that the band-stop filtering method 
can not only retain the useful information of the high frequency part of the image, but also filter out the noise in the image, 
enhance the contrast between the crack and the background, and make the whole image smooth, which can greatly improve 
the speed and effect of the crack image preprocessing.

According to the convolution theorem [32], the mathematical expression of the filter is as follows:

(6)
G (u, v) = F (u, v)H (u, v)

where F(u, v) was the Fourier transform domain of the original crack image with noise, H(u, v) was the filter function, and 
G(u, v) was the Fourier transform of the Fourier enhanced image.

The expression of band-stop filtering was:

(7)
H (u, v) =
1

]2n

]2n

]2n

1 +
[

D1
D(u,v)

[

D(u,v)

[

D1
Dh

+

+

Dh

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: physical PDF page 005: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Fig. 4   Fourier enhanced crack images

Fig. 5   Image enhancement method based on median filtering

where D1 and Dh were the cutoff frequencies (the relative values are 0.1 and 0.6, respectively), D(u, v) was the distance 
from point (u, v) to the origin of Fourier frequency domain, n was the order of the filter. Here, D1 and Dh were adaptively 
selected according to different conditions of the image. There were many methods to select image threshold [33].

The three steps of frequency domain enhancement were carried out by a in-house MATLAB program for example, the 
crack original images (in Fig. 3) were enhanced by the Fourier transform and the output images were shown in Fig. 4. The 
choice of Fourier enhancement as a preprocessing technique was driven by its unique ability to operate in the frequency 
domain, allowing it to effectively separate noise from relevant features in crack images. Unlike spatial domain techniques, 
Fourier enhancement highlights global image features and enhances fine details, which were crucial for accurate crack 
detection, especially in low-quality images. This technique enhances the visibility of crack patterns, making it easier 
for the CNN to detect and classify them accurately. By improving the clarity of the features that the CNN uses, Fourier 
enhancement directly contributes to higher detection accuracy. This interaction between Fourier enhancement and the 
CNN architecture ensures that the model was trained on images with reduced noise and enhanced contrast, leading to 
better overall performance .

2.2.2  Image enhancement method based on median filtering

Median filtering [34, 35] was a common image processing method used in many practical applications. It was a nonlinear 
smoothing technique which without decreasing the image contrast, the median filtering can reduce the effect of the 
image outliers. Meanwhile, the median filtering algorithm can effectively retain edge sharpness and image details while 
removing noise.

Median filtering can not only remove isolated point noise, but also keep the edge characteristics of the image without 
significant blurring (as shown in Fig. 5). The method was to sort the pixels in the the neighborhood according to the gray 
level, and then take the median gray scale value of the neighborhood as the gray scale value of the current pixel. The 
median filtering process was conducted using Matlab’s built-in ‘medfilt2’ function. This standard implementation was 
chosen for its ability to effectively reduce noise while preserving edge details. The steps were as follows:

1.	 The filter template (sliding window containing several points) was moved in the image and the center of the template 
coincides with the current pixel in the image;
2.	 Read the gray scale value of each corresponding pixel in the template;
3.	 Sort the gray scale values from small to large in the template;
4.	 Take the intermediate data of this column and assign it to the pixel at the center of the corresponding template.

Vol:.(1234567890)
```

## PDF Page 007

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

2.3  Convolutional neural network

The CNN was designed using the Deep Learning Toolbox in MATLAB (MathWorks Inc, Natick, MA, USA). The CNN archi-
tecture used in this paper and the schematic diagram of the CNN were shown in Figs. 6 and  7. The network model was 
a deep network with 16 layers, mainly including one input layer, three convolutional layers, two pooling layers, one fully 
connected layer, one softmax layer and one output layer.

The samples enter the neural network in the form of a matrix and pass through three convolutional layers. A convo-
lutional layer was a key step of the CNN [36]. The convolution process was shown in Fig. 8. A convolution kernel of fixed 
size was used to time and sum up each corresponding position element of the same size sub region in the input data to 
get an element in the new matrix. The convolution kernel slides in a fixed step and repeats the above process until all 
the elements of the input data were involved to form a new matrix, and then the nonlinear mapping was performed in 
the next activation function and the normalization was performed in the normalization layer.

Fig. 6   CNN architecture

Noncrack

0�Crack

45�Crack

Conv n

FC

Pooling n

90�Crack

Conv 1

Pooling 1

135�Crack

Fig. 7   Schematic diagram of convolutional neural network (FC: fully connected layer)

Output(4�4)

Input(6�6)
Subarray

Bias

Stride=1

2
0
0

3
-1
-2

0
+
2

2
0
0
4
-4
3

Receptive field

2
9
-9
-1

0
0
0

3
-1
-2
0
1
1

-1
0
1

-3
-4
7
0

0
0
0
-1
3
1

convolution

1
-1
1

-1
-2
0
3
1
0

1
4
3
2

Subarray

0
0
-2

0
5
1
-1
0
2

-1
6
1
-2

0
0
4

0
0
0
2
2
1

7
+
2

-1
-2
0

0
0
-1

Output size = (I - R) / S + 1,  I = Input size,  R = Receptive field size,  S = Stride size;  (6-3)/1+1=4

Fig. 8   Convolution process

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: physical PDF page 007: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 008

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Input(7�7)

Output(3�3)

Stride=2

2
0
2
4
-4
2

3

2
0
2

3
4
3

3
-1
-2
0
1
-1

1

Max

3
-1
-2

3

5
3
3

0
0
0

0
0
0
-1
3
1

1

5
2
3

-1
-2
0
3
1
0

0

Pooling

0
5
1
-1
0
-1

2

0.1
0.3
0.8

2
4
-4

0
0
0
2
2
0

1

0.3
0.7
0.8

Mean

-2
0
1

0.3

0.9
0.0
0.6

3
0
-1
0
-3
1
3

0
-1
3

Output size = (I - R) / S + 1,  I = Input size,  R = Pooling size,  S = Stride size;  (7-3)/2+1=3

Fig. 9   Pooling process

Fig. 10   ReLU activation func-
tion

Another important process of the CNN was the pooling in two pooling layers, which reduces the space size of the 
input matrix [37]. There were two different pooling options. They were maximum pooling and average pooling. The 
maximum pooling obtains the maximum value from the submatrix of the input matrix, while the average pooling 
obtains the average value. The pooling process was shown in Fig. 9, where the output size of the pooling layer was 
calculated by the equation in the figure. The CNN model used in this study employs maximum pooling layers, which 
were chosen for their superior performance in selecting the most relevant features from the input data. Unlike aver-
age pooling, which can dilute important feature information, maximum pooling preserves the strongest activations, 
leading to better feature extraction and improved classification accuracy.

The activation function was generally a nonlinear function. Common activation functions include Sigmod, Tanh 
and ReLU (rectified linear unit) [38]. This paper uses the ReLU activation function (Fig. 10.). ReLU was selected as the 
activation function for its computational efficiency and its ability to mitigate the vanishing gradient problem, which 
can slow down the training process when using activation functions like Sigmoid or Tanh. ReLU’s ability to accelerate 
convergence makes it particularly suitable for deep neural networks such as CNNs.

{ x, x ≥0

(8)
f(x)=

0, x < 0

After the input data passes through three convolutional layers and two pooling layers, it was fully expanded into 
a one-dimensional column vector into the full connection layer through the flattening layer, and then the softmax 
layer calculates the probability that the sample belongs to the target classification. In this study, a CNN was utilized 
to detect and classify cracks into five categories: 0°, 45°, 90°, 135°, and Noncrack. The CNN architecture used in this 
study was not newly proposed but adapted from existing deep learning frameworks known for their effectiveness in 
image classification tasks. The results of the classification were presented and analyzed, demonstrating the model’s 
ability to accurately distinguish between different crack orientations.

Vol:.(1234567890)
```

[EXTRACTION_LIMITATION: physical PDF page 008: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

2.3.1  Performance evaluation index

After image classification, it was necessary to evaluate the classification results, including Accuracy, Recall, Precision and 
F-Measure [39, 40]. In this paper, the most commonly used accuracy index was used as the evaluation standard of image 
classification. The classification accuracy was used as the evaluation index for classification of crack images.

(9)
Precision =
NTP
NTP+NFP

(10)
Recall =
NTP
NTP+NFN

(11)
F-Measure = 2 × P × R

P+R

Accuracy represents the proportion of positive and negative samples that were correctly classified. The calculation 
formula was as follows:

(12)
ACC =
NTP + NTN
NTP + NTN + NFP + NFN

where NTP (true positive instances): positive instances that were predicted to be positive instances. NFN (false nega-
tive instances): positive instances that were predicted to be negative instances. NFP (false positive instances): negative 
instances that were predicted to be positive instances. NTN (true negative instances): negative instances that were pre-
dicted to be negative instances.

3  Results and discussion

The frequency domain enhancement based on Fourier transform has a positive effect on crack processing and a more 
obvious enhancement on fuzzy and noisy crack image. In this paper, a control experiment was designed to validate the 
advantages of the proposed method. The results show that in the case of unprocessed crack images, the testing accuracy 
was only 87.5% and the training time was 100 s; however, the testing accuracy was 91.6% and the training time was 
102 s when the crack images wereprocessed with median filtering. The testing accuracy of the crack images enhanced 
by Fourier transform reach 100% and the training time was 94 s. The training time for Fourier enhanced images was 
reduced by about 7.4%.

3.1  Fourier enhanced crack images

The dataset used in this study comprises 2,828 images, sourced from both publicly available datasets and specific experi-
mental studies conducted on concrete structures. These images were captured under various conditions, including 
different lighting and environmental factors, to ensure diversity and representativeness. The dataset includes images of 
cracks from real-world concrete structures, such as beams and slabs, which were subjected to various load conditions. 
The diversity of the dataset helps ensure that the CNN model was trained and tested on a wide range of crack scenarios, 
enhancing its robustness. Although the dataset size was relatively small, it was carefully curated to cover different types 
of cracks, including those with varying orientations and widths, which were common in structural health monitoring. In 
this study, the dataset was split into training, validation, and testing sets to evaluate the model’s performance. Specifi-
cally, 70% of the data was used for training, 15% for validation, and 15% for testing. Cross-validation techniques were 
employed to ensure that the model was evaluated on a representative subset of the data, minimizing the risk of over-
fitting and ensuring that the reported performance metrics accurately reflect the model’s generalizability. The process 
was as follows: firstly, Fourier transform was applied to the image, then band-stop filtering was adopted for filtering, and 

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Fig. 11   Comparisons of 
the original image with the 
Fourier enhancement image 
(a) Original image (b) Fourier 
enhancement image

finally the Fourier enhanced image was generated by inverse Fourier transform. As shown in Fig. 11, the effect was ideal 
after the crack images were enhanced by Fourier transform. In frequency domain, the global information of cracks was 
used to enhance the classification accuracy, which can achieve higher classification effect.

3.2  Crack classification results based on convolutional neural network

In this paper, the CNN architecture described in Sect. 2.3 was used. The testing accuracy of crack images by three meth-
ods was compared.

3.2.1  Crack classification of original images

The original images were directly input into the neural network for classification. The training process was shown in 
Fig. 12, and the classification results were shown in Fig. 13.

Validation accuracy
Training accuracy

Training loss
Validation loss

Iteration
Iteration

Iteration
Iteration

Fig. 12   Training process of the original images

Vol:.(1234567890)
```

[EXTRACTION_LIMITATION: physical PDF page 010: ROTATED_TEXT]

## PDF Page 011

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

Fig. 13   classification results of the original images (the red box represents incorrect classification)

Validation accuracy
Training accuracy

Training loss
Validation loss

Iteration
Iteration

Iteration
Iteration

Fig. 14   Training process of Median filter images

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: physical PDF page 011: ROTATED_TEXT]

## PDF Page 012

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Fig. 15   Classification result of Median filter images

As can be seen from the figure above, without image processing, 3 of 24 images were wrongly detected; the testing 
accuracy was only 87.5%.

3.2.2  Crack classification after median filtering enhancement

The images that were enhanced by median filtering are input into the CNN for classification. The training process was 
shown in Fig. 14, and the classification result was shown in Fig. 15.

It can be seen from Fig. 15 that the crack images that were Median filter enhanced was trained and detected by the 
CNN, the testing accuracy was 91.67%; among the 24 images, two were wrongly detected. Compared with the original 
images classification, the classification effect has a little improvement.

3.2.3  Crack classification after Fourier enhancement

The images that were Fourier enhanced were input into the neural network for classification. The training process was 
shown in Fig. 16, and the classification result was shown in Fig. 17.

It can be seen from Fig. 17 that the crack images that were Fourier enhanced were trained and detected by the CNN, 
the testing accuracy was 100%. Compared with classification of the original images and images processed by Median 
filtering, the testing accuracy have been greatly improved.

3.2.4  Comparisons of the testing accuracy between the three methods

In Sects. 3.2.1, 3.2.2 and 3.2.3, the iteration number of the CNN was set to 380. In order to validate the best image recog-
nition effect after Fourier enhancement, this paper sets the number of iterations of the CNN as 190, 380, 570, 760, 950, 
1140, 1330, 1520, 1710 and 1900, respectively. The comparison results of testing accuracy were shown in Table 2, and 
the comparison of the CNN training time was shown in Table 3. Where, A was for the original crack image, B was for the 
crack images enhanced by median filtering, and C was for the Fourier enhanced crack images.

Table 3 shows that the testing accuracy were higher in the Fourier enhanced images. Experimental results show that 
the crack images enhanced by Fourier enhancement can improve the accuracy of crack classification effectively, and it 

Vol:.(1234567890)
```

## PDF Page 013

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

Validation accuracy
Training accuracy

Training loss
Validation loss

Iteration
Iteration

Iteration
Iteration

Fig. 16   Training process of Fourier enhanced images

Fig. 17   Classification result of Fourier enhanced images

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]

## PDF Page 014

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

Table 2   Comparisons of the 
testing accuracy of A, B and C
Iteration
190
380
570
760
950
1140
1330
1520
1710
1900

Testing accuracy (%)
A
91.67
87.50
95.83
91.67
100
95.83
91.67
95.83
95.83
87.50
B
91.67
91.67
91.67
95.83
95.83
95.83
95.83
91.67
91.67
100
C
95.83
100
100
95.83
100
100
95.83
100
100
100

Table 3   Comparisons of the 
training time of A, B and C
Iteration
190
380
570
760
950
1140
1330
1520
1710
1900

Time (s)
A
58
100
143
190
248
278
327
365
408
457
B
59
102
146
184
236
270
324
364
425
443
C
51
94
137
178
220
262
310
347
391
410
Reduction rate (%)
(A–C)/A
12.10
6.78
4.51
6.32
11.29
5.63
5.16
4.82
4.10
10.19
(B–C)/B
13.59
8.04
6.26
3.57
6.85
3.09
4.34
4.42
7.95
7.49

Fig. 18   Crack images in another data set

was better than the original images and the images processed by median filtering under all training iterations. In addi-
tion, the training time after Fourier enhanced images was reduced by about 6.8%.

3.3  Crack classification results of another data set

In order to validate that the image classification effect after Fourier enhancement was better than the original images, 
another crack data set (namely: crack-detection-master, as show in Fig. 18) was tested. In addition to the initial dataset, a 
new dataset was introduced to further validate the model’s performance. This dataset was selected to test the generaliz-
ability of the CNN model on crack images from different sources and under different conditions. The purpose of using 
this additional dataset was to ensure that the model’s high accuracy was not limited to the initial dataset but could be 
replicated across other sets of crack images. By applying the trained CNN model to this new dataset without retraining, 
this paper were able to assess its robustness and detect any potential overfitting.

Median filtering and Fourier enhancement were performed on the original images, as shown in Fig. 19.

Vol:.(1234567890)
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 015

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

Fig. 19   Original image, images after median filtering and Fourier enhancement (a) Original image (b) Image after median (c) Image after 
Fourier enhancement filtering

Table 4   Comparisons of the 
testing accuracy of A, B and C
Iteration
130
260
390
520
650
780
910
1040
1170
1300

Testing accuracy(%)
A
70.83
83.33
85.42
89.58
87.5
91.67
91.67
89.58
87.5
87.5
B
81.25
83.33
91.67
95.83
93.75
95.83
93.75
91.67
89.58
91.67
C
91.67
97.92
97.92
95.83
95.83
97.92
95.83
93.75
93.75
97.92

Table 5   Comparisons of the 
training time of A, B and C
Iteration
130
260
390
520
650
780
910
1040
1170
1300

Time(s)
A
54
84
118
153
188
225
264
293
345
373
B
53
82
116
150
184
219
253
291
337
395
C
50
78
110
142
174
204
237
271
306
358
Reduction rate(%)
(A–C)/A
8.32
7.09
6.55
7.20
7.76
9.28
10.09
7.63
11.29
3.88
(B–C)/B
5.56
4.61
4.86
4.97
5.55
6.77
6.23
6.77
9.29
9.32

Similar to Sect. 3.2, in order to validate the crack classification effect after Fourier enhancement, this paper sets 
the number of iterations of the CNN as 130, 260, 390, 520, 650, 780, 910, 1040, 1170 and 1300, respectively. The 
comparisons of the testing accuracy were shown in Table 4, and the comparison of training time of the CNN was 
shown in Table 5. Where, A, B, and C were the same as defined before.

Table5 shows that the testing accuracy was higher in the Fourier enhanced images. Experiments with another 
data set also proved that the crack images enhanced by Fourier enhancement can improve the accuracy of crack 
classification effectively, and it was better than the original images and images processed median filtering despite 
iteration times. In addition, the training time after Fourier enhanced images was reduced by about 7.2%.

The Fourier transform-based image enhancement involves several computational steps, including converting 
each image to the frequency domain, applying a filtering process, and then performing an inverse Fourier transform 
to return the image to the spatial domain. The complexity of this process was higher than traditional spatial domain 
methods, such as median filtering, which operate directly on the image pixels. While the Fourier transform adds 
some computational overhead, this trade-off was justified by the significant improvements in image enhancement 
quality, leading to better crack detection accuracy. In the CNN training process, the complexity arises from the 
operations performed in convolutional layers, pooling layers, and fully connected layers. Convolutional operations, 
in particular, require considerable computational resources as they involve multiple filters scanning over the image 
to extract features. However, we have optimized this process by using efficient pooling strategies and activation 
functions that reduce computational load and speed up the training process. The use of ReLU activation functions, 
for example, helps in faster convergence during training.

Vol.:(0123456789)
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 016

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

4  Conclusions

In this paper, a methodof crack classification based on Fourier enhancement was proposed. Firstly, the crack images 
were processed by Fourier enhancement, and then crack was detected by the CNN. Finally, the classification effect of 
crack images enhanced by median filtering and Fourier enhancement was compared. Based on the above investiga-
tions, the following conclusions were drawn:

1.	 The Fourier enhancement can effectively improve the accuracy of crack classification of the CNN, which was close 
to 100%.
2.	 Compared with the classification effect of the original crack images and the crack images enhanced by median filter-
ing, the classification effect of the Fourier enhanced crack images was about 8% higher than that of the former two 
cases.
3.	 The training time for Fourier-enhanced crack images was approximately 7% less during the CNN training phase 
compared to original or median-filtered images. However, this reduction does not account for the time required for 
preprocessing the images using Fourier transform, which should be considered when evaluating the overall efficiency 
of the method.

The model’s exceptionally high accuracy, particularly the 100% testing accuracy reported, raises concerns about 
possible overfitting. To investigate this, we conducted additional evaluations, including cross-validation and testing 
on a completely new dataset, as described in Sect. 3.3. The results confirmed that the model maintains high accuracy 
across different datasets, suggesting that the observed performance was not a result of overfitting. Additionally, 
this paper employed various performance metrics, such as precision, recall, and F1-score, along with a confusion 
matrix, to provide a more comprehensive evaluation of the model’s performance. These metrics demonstrated that 
the model effectively distinguishes between different crack categories without over-relying on specific patterns in 
the training data. However, further studies with larger and more varied datasets were recommended to ensure the 
model’s robustness across all potential crack detection scenarios.

The observed reduction in CNN training time when using Fourier-enhanced images can be attributed to the 
preprocessing step’s ability to simplify the feature space. By enhancing the clarity and contrast of relevant features, 
Fourier image enhancement reduces the complexity of the data that the CNN must process, allowing for faster 
convergence during training. As shown in Figs. 14 and 16, the convergence time without image preprocessing was 
approximately 200 iterations, while the convergence time with preprocessing was approximately 100 iterations.

The main limitations of this work include the restricted diversity of crack samples and the specific angles chosen 
for crack categorization. These factors may limit the generalizability of the results. Future work will focus on expand-
ing the dataset and exploring more generalized approaches for crack orientation detection. Deep learning requires a 
high number of samples, which requires a large number of data sets with labels to ensure the classification accuracy 
and prevent overfitting. The data set of cracks that this paper have photographed and produced so far was far from 
enough, therefore, the future research work will be mainly concentrated in the cracks expand data sets, using more 
advanced generative adversarial networks (GANs) generated by a small number of real cracks image, used to do data 
enhancement, to ensure the classification accuracy of neural network to crack.

Author contributions  X.S.: conceptualization, investigation, writing, review and validation. J.Y: investigation and validation. H.W.: conceptual-
ization, manuscript writing—review and editing. T.S.: conceptualization, supervision, and manuscript writing—review and editing. All authors 
have read and agreed to the published version of the manuscript.

Funding  This work was supported by the Science and Technology Planning Project of Guangdong Provincial Department of Housing and 
Urban–Rural Development (Grant NO.2022-K4-542862) and the Science and Technology Planning Project of Guangzhou Construction Group 
Co., Ltd. (Grant NO.2022-KJ015), China Postdoctoral Science Foundation (No. 2023M740805), Postdoctoral Fellowship Program of CPSF (No. 
GZC20230593).

Data availability  The datasets generated during and/or analyzed during the current study are available from the corresponding author on 
reasonable request.

Vol:.(1234567890)
```

## PDF Page 017

```text
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6	
Case Study

Declarations 

Competing interests  The authors declare no competing interests.

Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adapta-
tion, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, 
provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article 
are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in 
the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

References

	 1.	 Teng S, Liu Z, Chen G, Cheng L. Concrete crack detection based on well-known feature extractor model and the YOLO_v2 network. Appl 

Sci. 2021;11:813. https://​doi.​org/​10.​3390/​app11​020813.
	 2.	 Iraniparast M, Ranjbar S, Rahai M, Moghadas Nejad F. Surface concrete cracks detection and segmentation using transfer learning and 

multi-resolution image processing. Structures. 2023;54:386–98. https://​doi.​org/​10.​1016/j.​istruc.​2023.​05.​062.
	 3.	 Yu Z, Shen Y, Zhang Y, Xiang Y. Automatic crack detection and 3D reconstruction of structural appearance using underwater wall-climbing 

robot. Autom Constr. 2024;160: 105322. https://​doi.​org/​10.​1016/j.​autcon.​2024.​105322.
	 4.	 Ranjbar S, Nejad FM, Zakeri H. An image-based system for pavement crack evaluation using transfer learning and wavelet transform. Int 

J Pavement Res Technol. 2021;14:437–49. https://​doi.​org/​10.​1007/​s42947-​020-​0098-9.
	 5.	 Li M, Yuan J, Ren Q, Luo Q, Fu J, Li Z. CNN-transformer hybrid network for concrete dam crack patrol inspection. Autom Constr. 2024;163: 

105440. https://​doi.​org/​10.​1016/j.​autcon.​2024.​105440.
	 6.	 Qiao P, Lestari W, Shah MG, Wang J. Dynamics-based damage detection of composite laminated beams using contact and noncontact 

measurement systems. J Compos Mater. 2007;41:1217–52.
	 7.	 Farahani RV, Penumadu D. Damage identification of a full-scale five-girder bridge using time-series analysis of vibration data. Eng Struct. 

2016;115:129–39.
	 8.	 Kurata M, Kim J, Lynch JP. Internet-enabled wireless structural monitoring systems: development and permanent deployment at the new 

carquinez suspension bridge. J Struct Eng. 2013;139:1688–702.
	 9.	 Cho S, Jo H, Jang S, Park J, Jung H, Yun CB. Structural health monitoring of a cable-stayed bridge using smart sensor technology: deploy-

ment and evaluation. Smart Struct Syst. 2010;6:439–59.
	10.	 Nguyen KD, Ho DD, Hong DS, Kim JT. 2012. Hybrid SHM of cable-anchorage system in cable-stayed bridge using smart sensor and inter-

face. In: Proceedings of sensors and smart structures technologies for civil, mechanical, and aerospace systems 2012:83454J
	11.	 O’Byrne M, Schoefs F, Ghosh B, Pakrashi V. Texture analysis based damage detection of ageing infrastructural elements. Comput Aided 

Civil Inf Engin. 2013;28:162–77.
	12.	 Kim H, Ahn E, Cho S, Shin M, Sim SH. Comparative analysis of image binarization methods for crack identification in concrete structures. 

Cem Concr Res. 2017;99:53–61.
	13.	 Tong X, Guo J, LingY. A new image-based method for concrete bridge bottom crack detection. In: IEEE transactions on industrial electron-

ics. Hubei: IEEE; 2011:568-71.
	14.	 Shi LW, Wang DY, Xiao X, Qin X. Meso-structural characteristics of asphalt mixture main skeleton based on meso-scale analysis. Constr 

Build Mater. 2020;232:17263. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2019.​117263.
	15.	 Teng S, Liu A, Chen B, Wang J, Wu Z, Fu J. Unsupervised learning method for underwater concrete crack image enhancement and aug-

mentation based on cross domain translation strategy. Eng Appl Artif Intell. 2024;136: 108884. https://​doi.​org/​10.​1016/j.​engap​pai.​2024.​
108884.
	16.	 Qi Y, Yang Z, Sun W, Lou M, Lian J, Zhao W, Deng X, Ma Y. A Comprehensive overview of image enhancement techniques. Arch Computat 

Methods Eng. 2022;29:583-607
	17.	 Thanki RM, Kothari AM. Image enhancement in the frequency domain. Berlin: Springer; 2019:109-41.
	18.	 Jindal K, Gupta K, Jain M, Maheshwari M. Bio-medical image enhancement based on spatial domain technique. New York: IEEE; 2015:1-5.
	19.	 Jiang C, Guo L, Chen DH. Fourier translate-based band-hinder filter of fingerprint image preprocessing. Appl Res Comput. 2007;24:299–301.
	20.	 Zhang W, Sun YQ, Zhao TY. A method based on frequency domain and spatial domain combination of image enhancement method. J 

Yangtze Univ. 2013;10(19):50–2.
	21.	 Bai S, Ma M, Yang L, Liu Y. Pixel-wise crack defect segmentation with dual-encoder fusion network. Constr Build Mater. 2024;426: 136179. 

https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2024.​136179.
	22.	 Ketkar N, Moolayil J. Convolutional neural networks. In: Ketkar N, editor. Deep learning with python. Berkeley: Apress; 2021:197-242.
	23.	 Xu J, Luo X, Wang G, Gilmore H, Madabhushi A. A deep convolutional neural network for segmenting and classifying epithelial and stromal 

regions in histopathological images. Neurocomputing. 2016;191:214–23.
	24.	 Barat C, Ducottet C. String representations and distances in deep convolutional neural networks for image classification. Pattern Recogn. 

2016;54:104-115. https://​doi.​org/​10.​1016/j.​patcog.​2016.​01.​007.
	25.	 Shi B, Bai X, Yao C. Script identification in the wild via discriminative convolutional neural network. Pattern Recogn. 2016;52:448–58.

Vol.:(0123456789)
```

## PDF Page 018

```text
Case Study	
Discover Civil Engineering           (2024) 1:104  
| https://doi.org/10.1007/s44290-024-00107-6

	26.	 Chen FC, Jahanshahi RMR. NB-CNN: deep learning-based crack detection using convolutional neural network and naïve bayes data fusion. 

IEEE Trans Industr Electron. 2018;65:4392–400.
	27.	 Cha YJ, Choi W, Büyüköztürk O. Deep learning-based crack damage detection using convolutional neural networks. Comput Aided Civil 

Inf Engin. 2017;32(5):361-78. https://​doi.​org/​10.​1111/​mice.​12263.
	28.	 Bray J, Verma B, Li X, He W. A neural network based technique for automatic classification of road cracks. In proceedings of international 

joint conference on neural networks. 
	29.	 Flah M, Suleiman A, Nehdi M. Classification and quantification of cracks in concrete structures using deep learning image-based tech-

niques. Cem Concr Compos. 2020;114:103781
	30.	 Sangwine SJ. The problem of defining the Fourier transform of a colour image. In Proceedings of image processing, 1998. ICIP 98. Pro-

ceedings. 1998 international conference on.
	31.	 Koshita S, Kumamoto Y, Abe M, Kawamata M. Adaptive IIR band-pass/band-stop filtering using high-order transfer function and frequency 

transformation. Interdiscip Inf Sci. 2013;19:163–72.
	32.	 Zayed AI. Convolution and product theorem for the fractional fourier transform. Comput Stand Interfac. 1998;20:101–3.
	33.	 Sezgin M, Buelent S. Survey over image thresholding techniques and quantitative performance evaluation. J Electron Imag. 

2004;13:146–68.
	34.	 Sebastián AV, Torcida S, Gerardo GA. Median filtering. J Math Imag Vision. 2016;58:1–17.
	35.	 Kirchner M, Fridrich J. On detection of median filtering in digital images. In proceedings of media forensics & security II. 2010; 7541:7541110
	36.	 Lu X, Duan X, Mao X, Li Y, Zhang X. Feature extraction and fusion using deep convolutional neural networks for face detection. Math Probl 

Eng. 2017;2017:1376726
	37.	 Silburt A, Ali-Dib M, Zhu C, Jackson A, Valencia D, Kissin Y. Tamayo D, Menou. Lunar crater identification via deep learning. Icarus. 

2019;317:27-38
	38.	 Du SS, Lee JD, Tian Y, Poczos B, Singh A. Gradient descent learns one-hidden-layer CNN: don’t be afraid of spurious local minima. 35th 

International Conference on Machine Learning, ICML 2018;3:2142-159
	39.	 Nasertork A, Ranjbar S, Rahai M, Moghadas Nejad F. Pavement raveling inspection using a new image texture-based feature set and 

artificial intelligence. Adv Eng Inform. 2024;62: 102665. https://​doi.​org/​10.​1016/j.​aei.​2024.​102665.
	40.	 Ranjbar S, Moghadas Nejad F, Zakeri H. Image-based severity analysis of asphalt pavement bleeding using a metaheuristic-boosted fuzzy 

classifier. Autom Constr. 2024;166: 105655. https://​doi.​org/​10.​1016/j.​autcon.​2024.​105655.

Publisher’s Note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Vol:.(1234567890)
```
