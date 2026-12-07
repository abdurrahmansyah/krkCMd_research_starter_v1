---
paper_id: "LIT-067"
original_filename: "2024 Utilizing pretrained convolutional neural networks for crack detection and geometric feature recognition in concrete surface images.pdf"
original_relative_path: "papers/2024 Utilizing pretrained convolutional neural networks for crack detection and geometric feature recognition in concrete surface images.pdf"
original_pdf_sha256: "676d781c38a7b7b56528339684be8b775576504e946ebdb9807b81d8de7b697e"
title: "Utilizing pretrained convolutional neural networks for crack detection and geometric feature recognition in concrete surface images"
authors: "Su, Miao and Wan, Jingkai and Zhou, Qilin and Wang, Rong and Xie, Yuxi and Peng, Hui"
year: 2024
journal_or_conference: "Journal of Building Engineering"
doi: "10.1016/j.jobe.2024.111386"
pdf_page_count: 19
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Journal of Building Engineering 98 (2024) 111386 

Contents lists available at ScienceDirect

Journal of Building Engineering

journal homepage: www.elsevier.com/locate/jobe

Utilizing pretrained convolutional neural networks for crack 
detection and geometric feature recognition in concrete 
surface images

Miao Su a,b,c,*, Jingkai Wan c, Qilin Zhou c, Rong Wang c, Yuxi Xie d, Hui Peng a,b,c

a Key Laboratory of Safety Control of Bridge Engineering, Ministry of Education (Changsha University of Science & Technology), Changsha, 410114, 
Hunan, China
b Key Laboratory for Green Construction and Maintenance of Bridges and Buildings of Hunan Province, Changsha, 410114, Hunan, China
c School of Civil Engineering, Changsha University of Science and Technology, Changsha, 410114, Hunan, China
d Department of Civil and Environmental Engineering, University of California, Berkeley, CA, 94720, USA

A R T I C L E I N F O

A B S T R A C T

Keywords:
Computer vision
Deep learning
CNN
Neural network
Structural health monitoring

Accurate detection of concrete cracks and identification of crack geometric characteristics are 
essential for ensuring structural safety. To address this, a concrete surface crack detection method 
was developed using pretrained convolutional neural networks (CNNs). Additionally, a compre­
hensive framework was proposed that integrates the pretrained CNN as a feature extractor with 
various regression algorithms to recognize concrete crack features, including the crack area, 
maximum width, and average width. Results demonstrate that the detection accuracy and 
training speed of modified CNN models based on pretrained networks, such as VGG16 and 
MobileNet, outperform those of CNN models trained from scratch. Moreover, the established 
CNNs achieve high accuracy in handling diverse images affected by environmental disturbances 
and noise. The developed comprehensive framework successfully recognized crack geometric 
features in concrete surface images. Evaluation of four regression algorithms revealed that sup­
port vector regression (SVR) achieved R2 values of 0.863 for predicting crack area and 0.764 for 
predicting the crack average width, while the XGBoost regression algorithm yielded an R2 of 
0.782 for predicting the crack maximum width.

1. Introduction

Concrete is among the most frequently utilized materials in construction and infrastructure because of its superior compressive 
strength and durability under diverse environmental conditions [1,2]. However, its susceptibility to cracking, owing to low tensile 
strength and materials deterioration [3,4], poses a significant challenge. Such cracks can significantly affect the functionality, aes­
thetics, and long-term durability of structures [5]. Consequently, effective detection of concrete surface cracks is a crucial concern in 
practical engineering.

On the other hand, advancements in crack detection technology play a crucial role in promoting sustainable societal development 
and carry significant socio-economic implications. Identifying and evaluating concrete cracks in both newly constructed and aging 
infrastructures facilitates informed decision-making and enables prompt actions to be taken, mitigating the risk of catastrophic 

* Corresponding author. School of Civil Engineering, Changsha University of Science and Technology, Changsha, 410114, Hunan, China.
E-mail address: sumiao@csust.edu.cn (M. Su). 

https://doi.org/10.1016/j.jobe.2024.111386
Received 5 September 2024; Received in revised form 4 November 2024; Accepted 21 November 2024  

Available online 23 November 2024 
2352-7102/© 2024 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies. 
```

## PDF Page 002

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

structural failures. Timely information also frequently enables structures to implement predictive maintenance strategies and attain an 
extended service life [6,7]. This proactive maintenance approach significantly reduces maintenance costs, as addressing cracks in the 
early stages of structures is far more economical than conducting extensive repairs after severe damage has occurred [8,9].

Traditional detection and assessment of concrete cracks have primarily relied on manual visual inspection and measurement [10,
11]. In contrast, recent advancements in computer vision and deep learning technologies have led to the emergence of automated 
methods for crack recognition and feature extraction [12–14]. Deep learning has a positive impact on crack detection in various 
disciplinary fields. It was employed to quickly identify and assess pavement cracks for timely maintenance in pavement monitoring 
[15]. Similarly, in bridge health monitoring, deep learning serves as an efficient technology to detect structural damage for ensuring 
bridge safety [16]. As to aerospace structural assessment, deep learning aids in identifying cracks in critical components to enhance 
flight safety [17]. In particular, convolutional neural networks (CNNs) have proven to be a highly effective deep learning approach for 
automatically detecting cracks in concrete images [18,19]. For instance, Qiao et al. [20] developed an enhanced crack identification 
method for concrete structures using an improved U-Net convolutional neural network (CNN). Deng et al. [21] introduced a rapid 
region-based CNN designed to detect concrete cracks in real-world images with complex backgrounds. Li and Zhao [22] proposed an 
image-based crack detection approach by using a deep CNN, which simplifies the detection process and eliminating the need for 
manual feature extraction and computation. Huang et al. [23] developed an automatic detection method for concrete dams employing 
regional CNNs. Their end-to-end approach effectively identifies and localizes various types of damages in dam images, such as cracks, 
spalls, and precipitates.

Building CNN models from scratch is a time-consuming process. It involves designing and testing various network architectures, as 
well as optimizing numerous hyperparameters to enhance performance [24]. Consequently, pretrained models have recently gained 
widespread acceptance and demonstrated satisfactory results in the field of computer vision [25,26]. A pretrained model refers to a 
network that has been previously trained on a large dataset and then saved. These pretrained models serve as a starting point for 
developing models in other domains, significantly reducing the need for extensive datasets and computational resources for new tasks, 
while still achieving high levels of accuracy. For example, Gradiˇsar and Dolenc [27] proposed a method for analyzing concrete crack 
images using transfer and unsupervised learning. Their approach employs a pretrained network to extract image features and hier­
archical clustering to group image features based on similarity. Rajadurai and Kang [28] utilized the pretrained deep CNN, AlexNet, for 
vision-based crack detection and classification. Their research highlighted AlexNet’s advantages, including its fewer layers and shorter 
training time. Iraniparast et al. [29] applied a deep CNN and transfer learning approach for detecting cracks in concrete images, 
comparing the performance of various pretrained models to identify the most effective one for crack detection. In the study by Dunphy 
et al. [30], features learned from Generative Adversarial Networks (GANs) were transferred to a CNN architecture for precise image 
classification. Hou et al. [31] explored the performance of different transfer learning modes and procedures in classification and 
detection tasks using the lightweight models MobileNet and MobileNet-SSD. Paramanandham et al. [32] proposed a transfer learning 
technique for detecting cracks in concrete structures, evaluating the performance of four pretrained network architectures (i.e., 
AlexNet, VGG16, VGG19, and ResNet-50).

Existing literature demonstrates that applying pretrained models through transfer learning is a promising approach in the field of 
computer vision. In light of this, the present study investigates the performance and computational efficiency of two pretrained CNN 
models (i.e., VGG16 and MobileNet) for detecting cracks in concrete images.

On the other hand, assessing the safety of concrete structures requires not only detecting concrete cracks but also recognizing the 
key geometric features from the images, such as the area and width of cracks, as they reflect the severity of cracks [33–35]. However, 
only a few studies have conducted research on the identification of geometric features of concrete image cracks, such as [4,36,37]. 
Then, in this study, CNN models and various regression algorithms are combined together to further improve the recognition accuracy 
of crack features, where the CNN model is utilized to extract the image features. Specifically, after detecting cracks with pretrained 
CNN models, a comprehensive framework is developed to predict key geometric characteristics, including the area, maximum width, 
and average width of the cracks.

The innovation of this study lies in developing a concrete surface crack detection model by using pretrained CNNs to enhance the 
detection accuracy and training speed. Moreover, the dataset utilized includes images with various environmental disturbances, 
allowing the established CNN models to achieve high accuracy under real-world engineering conditions. In addition, the study de­
velops a framework that integrates CNN feature extraction with regression algorithms to recognize the geometric features of concrete 
cracks. Section 2 describes the methods for concrete crack detection and feature recognition, including the dataset and data labeling 
process. Section 3 compares the detection performance of two pretrained CNN models with that of models without pretraining and 
discusses the accuracy of crack feature recognition using pretrained CNNs combined with regression algorithms. Section 4 summarizes 
the main findings of the study.

2. Methodology

2.1. Concrete crack image dataset

The concrete surface image categorization data were collected from the websites (https://github.com/tjdxxhy/crack-detection, 
https://doi.org/10.15142/T3TD19), comprising a total of 6078 images with resolutions of 224 × 224 and 1372 images with reso­
lutions of 256 × 256. Among these, 4056 images depict concrete cracks, while 3394 images are crack-free. The typical original crack 
images and crack-free images are illustrated in Fig. 1.

To enhance the generalization of the CNN model and minimize overfitting, image enhancement and segmentation techniques were 

2 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 1. Original concrete surface images.

Fig. 2. Concrete surface images with various disturbances.

applied. The images were rotated by 90◦and 180◦, increasing the dataset to 12,168 crack images and 10,182 background images 
(which can be regarded as uncracked images). To enhance the CNN model’s applicability, an additional 8000 concrete surface images 
with or without cracks were incorporated into the dataset. These images include variations in lighting, Gaussian noise, salt-and-pepper 
noise, and random occlusions (i.e., shadows). Fig. 2 presents typical examples of concrete surface images with these various in­
terferences. After cropping to 64 × 64 resolution, the dataset grew to 28,336 crack images and 24,364 background images. Typical 
examples of the enhanced and segmented images are illustrated in Fig. 3. The total of 52,700 images was then divided into training and 
test sets in an 8:2 ratio, as listed in Table 1.

In addition, 687 crack images were randomly selected from the dataset to identify geometric features such as crack area, maximum 
width, and average width. The labeling process for these features is detailed in the following section.

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 3. Typical concrete surface images after the process of image enhancement and segmentation.

Table 1 
Division of the image dataset for concrete crack detection.

Data set
Category
Amount
In total

Training set
Cracked
22617
42160
Uncracked
19543
Test set
Cracked
5719
10540
Uncracked
4821

2.2. Data labeling

To label the area, maximum width, and average width of concrete cracks, the images were first converted to binarized versions. 
This process began with labeling cracks in the original images using Labelme software to extract the cracks. Subsequently, color 
thresholding and binarization were applied to isolate the red areas (which represent the cracks), resulting in binarized images as 
illustrated in Fig. 4.

Following the binarization of images, the area, maximum width, and average width of the concrete cracks in the training dataset 
were labeled using the pixel equivalent method and the maximum tangent circle method. The detailed methodology for obtaining 
these geometric features is described as follows. 

(1) Area of concrete crack

The concrete crack area is a critical geometric characteristic that reflects the size of the crack opening. To calculate the crack area 
(A), the pixel equivalent method is used. This method involves counting the number of pixels corresponding to the crack in the 
binarized image. Each pixel represents a specific area of the crack, and by summing these pixel values, the total crack area is deter­
mined [37]: 

A = Nμ2
(1) 

where N is the number of pixels occupied by the area, μ is the pixel equivalent, representing the ratio of the actual size of the image to 
the number of pixel points in the corresponding direction of the image. 

(2) Maximum width of concrete crack

The maximum internal tangent circle method [38] is utilized to determine the maximum width of concrete cracks. This approach 
involves identifying the largest circle that can be inscribed within the crack and be tangent to its boundary, as illustrated in Fig. 5. 
Particularly, a circle with a predefined diameter is placed, and its size is adjusted iteratively until it becomes tangential to the crack 
boundary. The diameter of this largest inscribed circle, which touches the crack’s edge, is then recorded as the maximum width of the 
crack.

The flowchart of the identifying maximum concrete crack width by using the maximum tangent circle method is depicted in Fig. 6. 
A Python program is employed to compute the maximum crack width of the concrete images in the dataset. The image is processed 

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Data set | Category | Amount | In total |
| --- | --- | --- | --- |
| Training set | Cracked | 22617 | 42160 |
|  | Uncracked | 19543 |  |
| Test set | Cracked | 5719 | 10540 |
|  | Uncracked | 4821 |  |

## PDF Page 005

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 4. The concrete crack images at different processes.

using morphological closure operations to find the crack contours. The coordinates of the upper-left and lower-right corners of the 
rectangular bounding box of the crack are determined based on the detected crack contour. Then, the minimum radius (r) and 
maximum radius (R) of the pixel point are assumed. The intermediate radius (m) is calculated as (R + r)/2 and used to calculate the 
coordinates of the points on the new circular outline. If all the points are inside the contour, m is equal to the initial value of R; 
Otherwise, m is equal to the initial value of r. This process iterates until R-r is less than the precision threshold (P). The precision 
threshold is obtained by dividing the diagonal length of the contour enclosing box with a large constant (213 = 8192) that is a preset 
value used to adjust the level of accuracy. 

(3) Average width of concrete crack

After identifying the maximum diameters among the crack profile in an image, the average value of these maximum diameters is 
calculated. This average value represents the average crack width.

2.3. Concrete crack detection methods

This section introduces two methods for detecting concrete surface cracks using CNN models: one method utilizes pretrained 
networks, while the other does not.

2.3.1. CNN-based direct crack detection
A CNN model was designed to detect cracks in concrete surface images. After optimization, the CNN architecture is determined, as 
depicted in Fig. 7. This CNN model includes 3 convolutional layers, 3 pooling layers, 3 dropout layers, and 2 fully connected layers. The 
input image has a pixel specification of 64 × 64 × 3, where 3 denotes the RGB channels. The first convolutional layer uses eight 3 × 3 

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 5. The maximum internal tangent circle method.

Input of binarized images

Finding of the crack contours

Extraction of the key 
coordinates for crack contours

Assumption of r and R,

and m = (R+r)/2

Are all the 
points inside the 

crack contour?

Yes
No

m = r
m = R

No

R-r<P

Yes

End

Fig. 6. Flowchart of calculating the maximum width of concrete cracks.

kernels, followed by LeakyReLU activation and 2 × 2 max pooling. A dropout layer with a 0.3 ratio is then applied to reduce over­
fitting. The number of convolution kernels increases to 16 in subsequent layers. The feature map is flattened and passed through two 
fully connected layers: the first, with 128 neurons and LeakyReLU activation, and the second, with 2 neurons and Sigmoid activation 
for binary classification.

The selection of hyperparameters, including the learning rate, batch size, optimization function, as well as their combinations, 
plays a crucial role in CNN performance. The learning rate affects convergence speed and training duration. We explored two learning 
rate approaches, denoted as L1 and L2, respectively, as shown in Fig. 8. In the L1 approach, the learning rate is halved every 5 

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 7. The structure of the CNN model for directly detecting concrete cracks.

Fig. 8. Two learning rate approaches.

Table 2 
Performance comparison of the popular CNNs.

CNN 
networks

Parameters 
(approximately)

Advantages
Disadvantages

VGG16
138 million
Easy to implement and popular for transfer 
learning

High computational cost

ResNet50
25 million
High accuracy and suitable for complex 
features

Overfitting risk on small datasets and higher computational 
demand
MobileNet
4.2 million
Lightweight design
Lower accuracy on complex tasks
EfficientNet
5.3–66 million
High accuracy and efficiency
Complex architecture

iterations, while in the L2 approach, the learning rate is multiplied by 0.1 every 10 iterations. Batch size refers to the number of 
samples processed in each iteration during neural network training and significantly affects the CNN model’s training effectiveness. In 
this study, we chose the batch sizes of 64 and 128 to capture the data features. In addition, two commonly used optimization algo­
rithms, Adam (Adaptive Moment Estimation) and RMSProp (Root Mean Square Propagation), are adopted in the CNN.

2.3.2. Pretrained network-based crack detection
Using pretrained networks can significantly enhance training efficiency and performance, particularly when working with small 
image datasets. By leveraging the knowledge from pretrained models, a newly built model can generalize better to new data. Table 2
compares the performance of four popular CNN architectures: VGG16, ResNet50, MobileNet, and EfficientNet. Their respective ad­
vantages and disadvantages in terms of accuracy and computational efficiency are surveyed [39] and analyzed. Considering that 
VGG16 has a relatively simple structure and is easy to implement, and MobileNet is lightweight in design, these two networks were 
selected as the pretrained CNNs.

Thus, we proposed two modified CNN models based on VGG16 and MobileNet networks, denoted as T1 and T2, respectively. 
VGG16 is a classical CNN consisting of 16 convolution layers and fully connected layers. VGG16’s straightforward design and 
effectiveness make it highly suitable for various computer vision tasks, particularly image classification. Fig. 9 illustrates the archi­
tecture of the proposed T1 CNN model, which is based on the pretrained VGG16 network. Firstly, the VGG16 network was loaded, and 
its fully connected and classification layers were removed, while retaining the model weights. Concrete surface images were then input 

7 
```

### Detected grid for Table 2

| CNN | Parameters | Advantages | Disadvantages |
| --- | --- | --- | --- |
| networks | (approximately) |  |  |
| VGG16 | 138 million | Easy to implement and popular for transfer | High computational cost |
| ResNet50 | 25 million | learning<br>High accuracy and suitable for complex | Overfitting risk on small datasets and higher computational |
|  |  | features | demand |
| MobileNet<br>EfficientNet | 4.2 million<br>5.3–66 million | Lightweight design<br>High accuracy and efficiency | Lower accuracy on complex tasks<br>Complex architecture |

## PDF Page 008

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 9. The proposed T1 CNN model based on the pretrained VGG16 network.

Fig. 10. The proposed T2 CNN model based on the pretrained MobileNet network.

into the convolutional and pooling layers of VGG16, with the final pooling layer serving as the feature extractor to capture the relevant 
image features. These extracted features were subsequently fed into a custom classifier for training, aimed at detecting cracks in the 
concrete images. The custom classifier transformed the features into a one-dimensional vector and passed it to a fully connected layer 
with 128 neurons, which employed the LeakyReLU activation function for non-linear transformation and incorporated a dropout rate 
of 0.3. An output layer with a Sigmoid activation function was added for binary classification.

In addition to the pretrained VGG16, the pretrained MobileNet [40] network was employed to develop another modified CNN, 
namely, the T2 CNN model, as illustrated in Fig. 10. MobileNet utilizes depthwise separable convolution layers, which decompose the 
conventional convolution operation into two steps: depthwise convolution and pointwise convolution. This approach significantly 
reduces computational cost and enhances efficiency. In the T2 CNN model, the top global average pooling layer of MobileNet was 
removed while retaining the model weights. The final pointwise convolution layer was selected as the feature extractor to capture 
features from concrete surface images. A custom classifier was then used for the classification task, distinguishing between cracked and 
non-cracked concrete surface images.

The detection performance of concrete surface cracks is evaluated using a confusion matrix. This matrix assesses the model’s 
strengths and weaknesses by quantifying the number of correct and incorrect classifications for each category. The expression for the 
confusion matrix is given in Eq [2]. 

[

]

TP
FP
FN
TN

CM =

(2) 

where TP denotes the number of actual cracked images correctly predicted as cracked, FN denotes the number of actual cracked images 
incorrectly predicted as not cracked, FP represents the number of crack-free images incorrectly predicted as cracked, and TN represents 
the number of crack-free images correctly predicted as not cracked. For a prediction model to be deemed high-performing, TP and TN 
should be maximized, while FP and FN should be minimized. Based on the confusion matrix, the performance metrics, including 
accuracy (Ac), precision (Pr), sensitivity (Se), and specificity (Sp), are defined as follows: 

8 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 11. The comprehensive framework for recognizing crack geometry features.

Table 3 
Optimized hyperparameters and the search range of the four regression algorithms.

RF algorithm
Hyperparameters
Area
Max width
Average width

Number of trees
100a (50, 100, 150)b
150 (50, 100, 150, 180)
170 (140, 150, 160, 170, 180)
Maximum depth of the tree
6 (6, 8, 10)
10 (6, 8, 10, 12)
12 (8, 10, 12, 14)
Minimum number of samples required to split 

10 (10, 20)
10 (5, 10, 20, 30)
8 (6, 8, 10, 12, 14)

internal nodes

Minimum number of samples required for 

1 (1, 3, 5)
1 (1, 3, 5, 8)
3 (3, 5, 7, 9, 11)

each leaf node

XGBoost algorithm
Hyperparameters
Area
Max width
Average width

Number of trees
150 (50, 100, 150)
180 (50, 100, 150, 180)
150 (140, 150, 160, 170, 180)
Maximum depth of the tree
6 (6, 8, 10)
10 (6, 8, 10, 12)
12 (8, 10, 12, 14)
Learning rate
0.05 (0.01, 0.05, 0.1)
0.05 (0.01, 0.05, 0.1, 0.2)
0.11 (0.01, 0.06, 0.11, 0.16)
The proportion of samples per tree trained
0.6 (0.6, 1.0, 1.5)
0.6 (0.6, 0.8, 1.0)
0.3 (0.3, 0.5, 0.7)
The proportion of features per tree trained
1 (0.6, 1.0, 1.5)
0.8 (0.6, 0.8, 1.0)
0.7 (0.5, 0.7, 0.9)

SVR algorithm
Hyperparameters
Area
Max width
Average width

Kernel function
rbf (rbf, linear)
rbf (rbf, linear)
rbf (rbf, linear, sigmoid)
Penalty term parameter
10 (0.1, 1, 10)
20 (1, 5, 8, 10, 15, 20)
10 (10, 13, 16, …, 31)
Parameter ε
0.01 (0.01, 0.1, 1)
0.3 (0.01, 0.1, 0.3, 0.5, 0.8)
0.3 (0.1, 0.15, 0.2, 0.25, 0.3)

ANN algorithm
Hyperparameters
Area
Max width
Average width

Hidden layers
[180, 80] 
{[120, 150, 180], 
[60, 75, 90]} c

[180, 60, 50] 
{[150, 160, 170, 180], [60, 70, 80, 
90], [30, 40, 50]}
Activation function
logistic (logistic, 
tanh, relu)

[200, 100, 50] 
{[180, 190, 200, 210, 220], [80, 90, 100, 
110], [40, 50, 60]}

logistic (logistic, tanh)
logistic (logistic, tanh)

L2 penalty term parameter
0.01 (0.01, 0.05, 0.1, 
0.2)
0.05 (0.03, 0.05, 0.08)
0.05 (0.03, 0.05)

Solver
lbfgs (lbfgs, sgd, 
adam)

lbfgs (lbfgs, sgd)
lbfgs (lbfgs, sgd)

Notes:

a The optimized hyperparameters.
b The numbers in the parentheses indicate the search domain of the corresponding hyperparameter.
c The numbers in the curly brackets indicate the search domain of the hidden layers of ANNs.

9 
```

### Detected grid for Table 3

| RF algorithm |  |  |  |
| --- | --- | --- | --- |
| Hyperparameters | Area | Max width | Average width |
| Number of trees | 100a (50, 100, 150)b | 150 (50, 100, 150, 180) | 170 (140, 150, 160, 170, 180) |
| Maximum depth of the tree | 6 (6, 8, 10) | 10 (6, 8, 10, 12) | 12 (8, 10, 12, 14) |
| Minimum number of samples required to split | 10 (10, 20) | 10 (5, 10, 20, 30) | 8 (6, 8, 10, 12, 14) |
| internal nodes |  |  |  |
| Minimum number of samples required for | 1 (1, 3, 5) | 1 (1, 3, 5, 8) | 3 (3, 5, 7, 9, 11) |
| each leaf node |  |  |  |
| XGBoost algorithm |  |  |  |
| Hyperparameters | Area | Max width | Average width |
| Number of trees | 150 (50, 100, 150) | 180 (50, 100, 150, 180) | 150 (140, 150, 160, 170, 180) |
| Maximum depth of the tree | 6 (6, 8, 10) | 10 (6, 8, 10, 12) | 12 (8, 10, 12, 14) |
| Learning rate | 0.05 (0.01, 0.05, 0.1) | 0.05 (0.01, 0.05, 0.1, 0.2) | 0.11 (0.01, 0.06, 0.11, 0.16) |
| The proportion of samples per tree trained | 0.6 (0.6, 1.0, 1.5) | 0.6 (0.6, 0.8, 1.0) | 0.3 (0.3, 0.5, 0.7) |
| The proportion of features per tree trained | 1 (0.6, 1.0, 1.5) | 0.8 (0.6, 0.8, 1.0) | 0.7 (0.5, 0.7, 0.9) |
| SVR algorithm |  |  |  |
| Hyperparameters | Area | Max width | Average width |
| Kernel function | rbf (rbf, linear) | rbf (rbf, linear) | rbf (rbf, linear, sigmoid) |
| Penalty term parameter | 10 (0.1, 1, 10) | 20 (1, 5, 8, 10, 15, 20) | 10 (10, 13, 16, …, 31) |
| Parameter ε | 0.01 (0.01, 0.1, 1) | 0.3 (0.01, 0.1, 0.3, 0.5, 0.8) | 0.3 (0.1, 0.15, 0.2, 0.25, 0.3) |
| ANN algorithm |  |  |  |
| Hyperparameters | Area | Max width | Average width |
| Hidden layers | [180, 80] | [200, 100, 50] | [180, 60, 50] |
|  | {[120, 150, 180], | {[180, 190, 200, 210, 220], [80, 90, 100, | {[150, 160, 170, 180], [60, 70, 80, |
|  | [60, 75, 90]} c | 110], [40, 50, 60]} | 90], [30, 40, 50]} |
| Activation function | logistic (logistic, | logistic (logistic, tanh) | logistic (logistic, tanh) |
|  | tanh, relu) |  |  |
| L2 penalty term parameter | 0.01 (0.01, 0.05, 0.1, | 0.05 (0.03, 0.05, 0.08) | 0.05 (0.03, 0.05) |
|  | 0.2) |  |  |
| Solver | lbfgs (lbfgs, sgd, | lbfgs (lbfgs, sgd) | lbfgs (lbfgs, sgd) |
|  | adam) |  |  |

## PDF Page 010

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Table 4 
Comparison of the 18 CNN models with or without pretrained networks.

No.
Model class
Learning rate approach
Optimizer
Batch Size
Ac (%)
Pr (%)
Se (%)
Sp (%)

1
CNN
L1
RMSprop
128
99.26
99.75
98.90
99.70
2
64
99.44
99.71
99.26
99.65
3
Adam
64
99.32
99.42
97.34
99.35
4
L2
RMSprop
128
99.06
99.30
98.97
99.17
5
64
99.26
99.54
99.09
99.46
6
Adam
64
98.36
99.07
97.88
98.94
7
T1 (Pretrained VGG16)
L1
RMSprop
128
99.70
99.84
99.64
99.80
8
64
99.57
99.64
99.60
99.55
9
Adam
64
99.75
99.75
99.69
99.71
10
L2
RMSprop
128
99.53
99.67
99.47
99.60
11
64
99.59
99.67
99.59
99.60
12
Adam
64
99.66
99.71
99.67
99.66
13
T2 (Pretrained MobileNet)
L1
RMSprop
128
99.11
99.33
99.00
99.22
14
64
99.17
98.98
99.51
98.78
15
Adam
64
99.28
99.21
99.17
99.08
16
L2
RMSprop
128
98.88
98.56
99.38
98.29
17
64
99.28
99.46
99.22
99.36
18
Adam
64
98.97
99.02
99.10
98.81

Ac =
TP + TN
TP + TN + FP + FN
(3) 

Pr =
TP
TP + FP
(4) 

Se =
TP
TP + FN
(5) 

Sp =
TN
TN + FP
(6) 

2.4. Concrete crack geometric features recognition method

In this study, the pretrained CNN and regression models are integrated into a comprehensive framework to recognize the crack 
geometric features of concrete surface images, including the area, maximum width, and average width of concrete cracks. This 
framework involves two steps: -(1) image feature extraction and -(2) geometric feature prediction, as depicted in Fig. 11. 

Step 1: Images feature extraction

CNNs are highly effective for extracting image features and deriving the feature representations. Therefore, the VGG16 network 
based T1 CNN is employed to extract crack features of the concrete surface images. The employed CNN architecture in this part is 
adapted from the CNN model established in Section 2.3.2. Specially, this CNN model comprises an input layer, five convolutional 
layers, five pooling layers, two fully connected layers, and one output layer. Each convolutional layer is followed by the batch 
normalization and ReLU activation functions. After the concrete surface images with cracks were input, the convolutional and pooling 
layers of the CNN extracted the relevant features.

The final extracted features can be represented as a 3-dimensional tensor, including feature image height, feature image width, and 
feature image depth. The feature image depth is the number of convolution kernels. 

Step 2: Geometric feature prediction

In this step, the extracted 3-dimensional tensor from the CNN is flattened into a 2-dimensional array with dimensions: the number 
of samples and the product of feature image height, feature image width, and the number of feature image channels. In this 2-dimen­
sional array, each row represents the image feature of a single sample. The extracted 2-dimensional arrays were then input into various 
regression models to predict the area, maximum width, and average width of the concrete cracks. The study utilized four regression 
models for the prediction process: random forest (RF), XGBoost, support vector regression (SVR), and artificial neural network (ANN).

These regression models require tuning specific hyperparameters for optimal performance. In the tuning process, the coefficient of 
determination (R2) served as the evaluation metric, and a 10-fold cross-validation approach was used to assess the performance of 
numerous parameter combinations. Table 3 lists the search ranges of the key hyperparameters for the four regression algorithms. The 
computational cost is notably high if the grid search method was adopted [41]. For instance, in this study, it required approximately 
4.5 h to identify the optimal hyperparameter combination for the RF regression model. In contrast, Bayesian optimization tuning is 

10 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| No. | Model class |  |  | Learning rate approach | Optimizer | Batch Size | Ac (%) | Pr (%) | Se (%) | Sp (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CNN |  |  | L1 | RMSprop | 128 | 99.26 | 99.75 | 98.90 | 99.70 |
| 2 |  |  |  |  |  | 64 | 99.44 | 99.71 | 99.26 | 99.65 |
| 3 |  |  |  |  | Adam | 64 | 99.32 | 99.42 | 97.34 | 99.35 |
| 4 |  |  |  | L2 | RMSprop | 128 | 99.06 | 99.30 | 98.97 | 99.17 |
| 5 |  |  |  |  |  | 64 | 99.26 | 99.54 | 99.09 | 99.46 |
| 6 |  |  |  |  | Adam | 64 | 98.36 | 99.07 | 97.88 | 98.94 |
| 7 | T1 (Pretrained VGG16) |  |  | L1 | RMSprop | 128 | 99.70 | 99.84 | 99.64 | 99.80 |
| 8 |  |  |  |  |  | 64 | 99.57 | 99.64 | 99.60 | 99.55 |
| 9 |  |  |  |  | Adam | 64 | 99.75 | 99.75 | 99.69 | 99.71 |
| 10 |  |  |  | L2 | RMSprop | 128 | 99.53 | 99.67 | 99.47 | 99.60 |
| 11 |  |  |  |  |  | 64 | 99.59 | 99.67 | 99.59 | 99.60 |
| 12 |  |  |  |  | Adam | 64 | 99.66 | 99.71 | 99.67 | 99.66 |
| 13 | T2 (Pretrained MobileNet) |  |  | L1 | RMSprop | 128 | 99.11 | 99.33 | 99.00 | 99.22 |
| 14 |  |  |  |  |  | 64 | 99.17 | 98.98 | 99.51 | 98.78 |
| 15 |  |  |  |  | Adam | 64 | 99.28 | 99.21 | 99.17 | 99.08 |
| 16 |  |  |  | L2 | RMSprop | 128 | 98.88 | 98.56 | 99.38 | 98.29 |
| 17 |  |  |  |  |  | 64 | 99.28 | 99.46 | 99.22 | 99.36 |
| 18 |  |  |  |  | Adam | 64 | 98.97 | 99.02 | 99.10 | 98.81 |
|  | A =<br>c | TP + | TP + TN<br>TN + FP + FN |  |  |  |  |  |  | (3) |
|  | P =<br>r | TP<br>TP + FP |  |  |  |  |  |  |  | (4) |
|  | S =<br>e | TP<br>TP + FN |  |  |  |  |  |  |  | (5) |
|  | S =<br>p | TN<br>TN + | FP |  |  |  |  |  |  | (6) |

## PDF Page 011

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 12. Comparison of the training duration of the three model classes.

Fig. 13. The loss history and accuracy of the CNN model class without pretrained network.

much more efficient. It builds a probabilistic model of the function [42] that maps hyperparameter values to the objective and iter­
atively evaluate promising hyperparameter configurations and update the model based on the evaluation. Bayesian optimization 
required approximately 2 h to tune the RF regression model within the same search domain as it usually obtains better results in fewer 
trials. Hence, Bayesian optimization was utilized to find the optimal hyperparameters for the four regression models within the crack 
geometry features recognition framework, and the results were also listed in Table 3.

Apart from the R2 score, mean squared error (MSE), mean absolute error (MAE), and mean absolute percentage error (MAPE) are 
also used as the metrics to evaluate the recognition performance of the crack geometric features of concrete surface images.

3. Results and discussions

3.1. Performance of crack detection

We analyze the performance of three model classes described in Section 2.3 for detecting concrete cracks: the CNN model for direct 
detection, the T1 CNN model based on the pretrained VGG16, and the T2 CNN model based on the pretrained MobileNet. The different 
combinations of hyperparameters, including the learning rate approaches (L1 and L2), the batch sizes (64 and 128), and the opti­
mization algorithms (RMSprop and Adam), were investigated. As a result, a total of 18 models were compared, as listed in Table 4.

In addition, Table 4 gives the accuracy (Ac), precision (Pr), sensitivity (Se), and specificity (Sp) of the test set. The results reveal the 
following insights: (1) CNN models based on pretrained networks demonstrate slightly higher detection accuracies compared to CNN 
models without pretrained networks. (2) With the same combination of hyperparameters, the accuracy (Ac) of the pretrained VGG-16- 

11 
```

## PDF Page 012

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 14. The loss history and accuracy of the T1 CNN model class.

Fig. 15. The loss history and accuracy of the T2 CNN model class.

based T1 CNNs exceed 99.5 % on the test set, outperforming the pretrained MobileNet-based T2 CNN models. Among the six 
hyperparameter combinations for the T1 CNN models, Model No. 7 shows superior performance across all four metrics, while Model 
No. 9 achieves the highest accuracy (99.75 %). (3) The L1 learning rate approach outperforms the L2 approach for the same prediction 
model, and the Adam optimization algorithm surpasses RMSprop, particularly for the T1 and T2 CNN models.

Fig. 12 displays the training duration of the 18 models. The model training is carried out on a standard computer (CPU: Intel Core 
i7-1355U, 3.70 GHz; RAM: 16.0 GB; and GPU: NVIDlA GeForce GTX 1650). The computational cost of the trained models in this study 
is relatively low, as image enhancement and segmentation techniques were applied prior to inputting the images. CNN models without 
pretrained networks have a training duration of approximately 9 min. In contrast, the duration is approximately 5 min for T1 CNN 
model classes and 2 min for T2 CNN model classes. This indicates that pretrained networks significantly reduce the training time and 
slightly improve detection accuracy.

Pretrained models like VGG16 and MobileNet trained on extensive natural image datasets acquire a rich set of visual features of 
images, such as edges, shapes, and textures. These learned features are highly transferable across various types of images and enable 
the models to efficiently tackle new tasks. During the fine-tuning process, when further trained on the specific concrete crack image 
dataset, these models adjust their existing feature extraction capabilities to better capture the unique characteristics and patterns of 
cracks. The pretrained and fine-tuning approach allows the CNNs to leverage foundational understanding of basic visual features while 
honing in on the specific nuances associated with crack detection. Consequently, the T1 and T2 CNN models achieve outstanding 
efficiency and accuracy in identifying concrete cracks.

Figs. 13–15 display the training loss and accuracy over time for the CNN models. It is clear that using the Adam optimization 
function facilitates rapid convergence of training loss for all CNN models. However, CNN models without pretrained networks often 
exhibit a larger final loss value and relatively lower accuracy. For the T1 CNN model, among the six parameter configurations, the L1- 

12 
```

## PDF Page 013

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 16. Confusion matrix for CNN model class without pretrained network.

Fig. 17. Confusion matrix for T1 CNN model class.

Adam-64 configuration (Model No. 9) achieves the lowest loss value and highest accuracy, reaching 99.75 %. Similarly, for the T2 CNN 
model, the L1-Adam-64 configuration (Model No. 15) also results in a lower loss value and higher accuracy.

Figs. 16–18 show the confusion matrix results for the 18 models. The upper-right and lower-left values in the confusion matrix are 
smaller when using pretrained VGG16 and MobileNet networks. Additionally, the T1 CNN model class exhibits superior detection 
performance compared to the T2 CNN model class.

Moreover, to further assess the anti-interference capability of the developed CNN models, an individual dataset comprising 1000 
concrete images with environmental disturbances (including variations in lighting, Gaussian noise, salt-and-pepper noise, and random 

13 
```

## PDF Page 014

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 18. Confusion matrix for T2 CNN model class.

Table 5 
Performance of anti-interference of the representative CNN models.

Model No.
Model class
Ac
Pr
Se
Sp

3
CNN
97.76
98.81
96.69
98.84
9
T1 (Pretrained VGG16)
98.14
99.18
97.09
99.19
17
T2 (Pretrained MobileNet)
95.15
95.74
94.50
95.79

Table 6 
Metrics for the CNN feature extractor with four regression algorithms.

Target variables
Methods
Data sets
R2
MSE
MAE
MAPE

Area
CNN + RF
Training
0.913
0.248
0.388
12.545
Test
0.770
0.771
0.711
23.262
CNN + XGBoost
Training
0.997
0.009
0.068
0.783
Test
0.811
0.633
0.626
19.590
CNN + SVR
Training
0.985
0.044
0.069
3.868
Test
0.863
0.439
0.500
13.564
CNN + ANN
Training
0.999
0.004
0.045
0.643
Test
0.830
0.548
0.558
14.517
Maximum width
CNN + RF
Training
0.911
0.244
0.389
12.829
Test
0.712
20.703
3.560
18.535
CNN + XGBoost
Training
0.996
0.234
0.228
2.055
Test
0.782
15.672
2.996
14.834
CNN + SVR
Training
0.862
8.992
1.625
8.409
Test
0.727
18.475
3.241
16.412
CNN + ANN
Training
0.946
3.552
1.261
7.076
Test
0.672
22.239
3.499
17.256
Average width
CNN + RF
Training
0.919
1.827
0.945
8.782
Test
0.738
5.843
1.809
19.586
CNN + XGBoost
Training
0.996
0.082
0.158
1.397
Test
0.729
6.058
1.828
18.514
CNN + SVR
Training
0.981
0.433
0.361
3.457
Test
0.764
5.538
1.696
17.895
CNN + ANN
Training
0.935
1.441
0.908
8.972
Test
0.600
9.402
2.285
23.215

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| Model No. | Model class | Ac | Pr | Se | Sp |
| --- | --- | --- | --- | --- | --- |
| 3 | CNN | 97.76 | 98.81 | 96.69 | 98.84 |
| 9 | T1 (Pretrained VGG16) | 98.14 | 99.18 | 97.09 | 99.19 |
| 17 | T2 (Pretrained MobileNet) | 95.15 | 95.74 | 94.50 | 95.79 |

### Detected grid for Table 6

| Target variables | Methods | Data sets | R2 | MSE | MAE | MAPE |
| --- | --- | --- | --- | --- | --- | --- |
| Area | CNN + RF | Training | 0.913 | 0.248 | 0.388 | 12.545 |
|  |  | Test | 0.770 | 0.771 | 0.711 | 23.262 |
|  | CNN + XGBoost | Training | 0.997 | 0.009 | 0.068 | 0.783 |
|  |  | Test | 0.811 | 0.633 | 0.626 | 19.590 |
|  | CNN + SVR | Training | 0.985 | 0.044 | 0.069 | 3.868 |
|  |  | Test | 0.863 | 0.439 | 0.500 | 13.564 |
|  | CNN + ANN | Training | 0.999 | 0.004 | 0.045 | 0.643 |
|  |  | Test | 0.830 | 0.548 | 0.558 | 14.517 |
| Maximum width | CNN + RF | Training | 0.911 | 0.244 | 0.389 | 12.829 |
|  |  | Test | 0.712 | 20.703 | 3.560 | 18.535 |
|  | CNN + XGBoost | Training | 0.996 | 0.234 | 0.228 | 2.055 |
|  |  | Test | 0.782 | 15.672 | 2.996 | 14.834 |
|  | CNN + SVR | Training | 0.862 | 8.992 | 1.625 | 8.409 |
|  |  | Test | 0.727 | 18.475 | 3.241 | 16.412 |
|  | CNN + ANN | Training | 0.946 | 3.552 | 1.261 | 7.076 |
|  |  | Test | 0.672 | 22.239 | 3.499 | 17.256 |
| Average width | CNN + RF | Training | 0.919 | 1.827 | 0.945 | 8.782 |
|  |  | Test | 0.738 | 5.843 | 1.809 | 19.586 |
|  | CNN + XGBoost | Training | 0.996 | 0.082 | 0.158 | 1.397 |
|  |  | Test | 0.729 | 6.058 | 1.828 | 18.514 |
|  | CNN + SVR | Training | 0.981 | 0.433 | 0.361 | 3.457 |
|  |  | Test | 0.764 | 5.538 | 1.696 | 17.895 |
|  | CNN + ANN | Training | 0.935 | 1.441 | 0.908 | 8.972 |
|  |  | Test | 0.600 | 9.402 | 2.285 | 23.215 |

## PDF Page 015

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 19. Actual vs predicted values for predicting the crack area.

occlusions) was used for testing. One representative CNN from each model class was selected to evaluate detection performance, as 
listed in Table 5. The three representative CNNs successfully identified cracks in images with environmental disturbances, achieving 
accuracies above 95 %. Notably, Model No. 9 from the T1 model class, based on the VGG16 pretrained network, achieved the highest 
accuracy (98.14 %).

In addition, ensemble learning was employed in this study. A total of 18 models within the three model classes (i.e., the direct CNN, 
T1 CNN, and T2 CNN) with optimized hyperparameters were integrated into a stacked model to identify cracks in concrete surface 
images. In the stacked model, the outputs from each individual model are concatenated to form a comprehensive representation of 
fused features, which are then processed through a fully connected layer to produce the final identification results. The stacked model 
achieved an accuracy of 99.33 %, precision of 99.47 %, sensitivity of 99.30 %, and specificity of 99.36 %. Compared to individual 
models, the stacked model demonstrated superior predictive capability across all the four performance indicators. More importantly, it 
eliminated the need for labor-intensive model selection. However, it should be noted that the stacked model requires a significantly 
longer training time (approximately 150 min in this study) due to the increased number of parameters that need to be trained.

3.2. Crack geometry feature recognition accuracy

Table 6 presents the model evaluation metrics for recognizing concrete crack features using a CNN feature extractor combined with 

15 
```

## PDF Page 016

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 20. Actual vs predicted values for predicting the maximum crack width.

four regression algorithms (RF, XGBoost, SVR, and ANN). Overall, the developed comprehensive framework effectively identifies crack 
features. The CNN combined with SVR achieving an R2 value of 0.863 for predicting crack area and 0.764 for average crack width, 
outperforming other regression algorithms. For predicting the maximum crack width, the CNN combined with XGBoost shows the 
highest R2 value of 0.782 among the methods, while the CNN combined with SVR also demonstrated a relatively high R2 value of 
0.727.
Figs. 19–21 display the scatter plots comparing predicted versus actual values. In these plots, points closer to the regression line 
reflect more accurate predictions. The combination of CNN with the SVR algorithm demonstrates higher accuracy for predicting the 
concrete crack’s area and average width, as shown in Figs. 19(c) and Fig. 21(c), where more points are situated near the regression line. 
Similarly, the CNN combined with the XGBoost or SVR algorithm, which has a higher R2 value for predicting the maximum width of 
concrete cracks, shows a concentration of points near the regression line (see Fig. 20(b) and (c).

The performance differences among the four algorithms within the comprehensive framework of predicting crack geometry fea­
tures primarily stem from their distinct approaches to handling data complexity. The RF algorithm integrates multiple decision trees, 
effectively reducing overfitting and maintaining stability when confronted with high-dimensional features and complex relationships. 
XGBoost enhances model accuracy of processing nonlinear and sparse data through a combination of gradient boosting and regula­
rization. Meanwhile, ANN leverages the multi-layer architecture to automatically extract and learn complex image features. In 

16 
```

## PDF Page 017

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

Fig. 21. Actual vs predicted values for predicting the average crack width.

contrast, SVR reduces sensitivity to outliers by incorporating penalty parameters, which is especially important for crack feature 
detection, as cracks often display irregular shapes and are affected by environmental noise. Consequently, the CNN combined with SVR 
algorithm achieves higher accuracy for recognizing the concrete crack geometry features.

4. Conclusions

In this study, CNN models were developed to detect cracks and identify crack features in concrete surface images. The performance 
and computational cost of using pretrained CNN networks were compared with those of models trained from scratch. Additionally, a 
comprehensive framework was proposed that integrates the pretrained CNN as a feature extractor with various regression algorithms 
to recognize concrete crack features, including the crack area, maximum width, and average width. The following conclusions can be 
drawn from this study. 

(1) Both the direct application of CNNs and the modified CNN models based on pretrained networks (VGG16 and MobileNet) 

successfully detected cracks in concrete surface images. The detection accuracy of the modified CNN models based on pre­
trained networks is slightly higher than that of CNN models trained from scratch. Specifically, using the VGG16 pretrained 
network, namely, the T1 CNN model, with optimal hyperparameters and learning rate, achieved the highest detection accuracy 
of 99.75 %.

17 
```

## PDF Page 018

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

(2) The training speed was significantly improved by applying pretrained networks. The training duration for the T1 CNN and T2 

CNN models was approximately 4 and 8 min shorter, respectively, compared to training CNNs from scratch. Therefore, the 
existing CNN networks trained on natural image datasets can be successfully adapted to concrete crack detection for enhancing 
both training efficiency and identification accuracy.
(3) Due to the comprehensive training datasets utilized, the established CNNs achieve high accuracy in handling diverse images 

affected by environmental disturbances and noise from practical engineering applications. Ensemble learning further enhances 
the concrete crack detection performance by integrating the multiple CNNs (with or without pretrained networks) in a stacked 
framework. However, this approach requires a longer training time.
(4) The recognition of crack geometric features in concrete surface images was successfully achieved by combining the pretrained 

CNN as a feature extractor with regression algorithms. When using SVR algorithm, the R2 values for predicting the concrete 
crack area and average width were 0.863 and 0.764 in the test set, respectively. For predicting the crack maximum width, using 
XGBoost as the regression algorithm yielded an R2 of 0.782 in the test set.

CRediT authorship contribution statement

Miao Su: Writing – review & editing, Funding acquisition, Formal analysis, Conceptualization. Jingkai Wan: Writing – original 
draft, Investigation, Data curation. Qilin Zhou: Software, Methodology. Rong Wang: Methodology. Yuxi Xie: Validation, Software. 
Hui Peng: Visualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to 
influence the work reported in this paper.

Acknowledgement

The work was supported by the National Natural Science Foundation of China (Grant No. 52178186), Changsha Natural Science 
Foundation (Grant No. kq2208233), and the Open Fund of Key Laboratory of Safety Control of Bridge Engineering, Ministry of Ed­
ucation (Changsha University of Science & Technology) (Grant No. 18KB02).

Data availability

Data will be made available on request. 

References

[1] Y. Choi, H.W. Park, Y. Mi, S. Song, Crack detection and analysis of concrete structures based on neural network and clustering, Sensors 24 (2024), https://doi. 

org/10.3390/s24061725.
[2] Z. Su, F. Zhou, J. Liang, A. Liu, J. Wang, J. Liang, et al., Fractal theory based identification model for surface crack of building structures, Eng. Struct. 305 

(2024), https://doi.org/10.1016/j.engstruct.2024.117708.
[3] X. Han, Z. Zhao, L. Chen, X. Hu, Y. Tian, C. Zhai, et al., Structural damage-causing concrete cracking detection based on a deep-learning method, Construct. 

Build. Mater. 337 (2022), https://doi.org/10.1016/j.conbuildmat.2022.127562.
[4] K.C. Laxman, N. Tabassum, L. Ai, C. Cole, P. Ziehl, Automated crack detection and crack depth prediction for reinforced concrete structures using deep learning, 

Construct. Build. Mater. 370 (2023), https://doi.org/10.1016/j.conbuildmat.2023.130709.
[5] R. Wang, X. Zhou, Y. Liu, D. Liu, Y. Lu, M. Su, Identification of the surface cracks of concrete based on resnet-18 depth residual network, Appl. Sci. 14 (2024), 

https://doi.org/10.3390/app14083142.
[6] Y. Ma, Z. Guo, L. Wang, J. Zhang, Probabilistic life prediction for reinforced concrete structures subjected to seasonal corrosion-fatigue damage, J. Struct. Eng. 

146 (2020), https://doi.org/10.1061/(asce)st.1943-541x.0002666.
[7] Y. Yang, J. Peng, C.S. Cai, Y. Zhou, L. Wang, J. Zhang, Time-dependent reliability assessment of aging structures considering stochastic resistance degradation 

process, Reliab. Eng. Syst. Saf. 217 (2022), https://doi.org/10.1016/j.ress.2021.108105.
[8] J.J. Huang, P. Tian, Y.M. Xu, C. Xing, An improved adaptive width template method for crack detection of nuclear containments, J. Survey Eng. 143 (2017), 

https://doi.org/10.1061/(ASCE)SU.1943-5428.0000233.
[9] Z.L. Wang, Z.F. Leng, Z.X. Zhang, A weakly-supervised transformer-based hybrid network with multi-attention for pavement crack detection, Construct. Build. 

Mater. 411 (2024), https://doi.org/10.1016/j.conbuildmat.2023.134134.
[10] S. Chang, B. Zheng, A lightweight convolutional neural network for automated crack inspection, Construct. Build. Mater. 416 (2024), https://doi.org/10.1016/ 

j.conbuildmat.2024.135151.
[11] M.A. Mohammed, Z. Han, Y. Li, P. Kłosowski, Exploring the detection accuracy of concrete cracks using various cnn models, Adv. Mater. Sci. Eng. 2021 (2021), 

https://doi.org/10.1155/2021/9923704.
[12] M.M.M. Islam, J.-M. Kim, Vision-based autonomous crack detection of concrete structures using a fully convolutional encoder–decoder network, Sensors 19 

(2019), https://doi.org/10.3390/s19194251.
[13] M. Sohaib, S. Jamil, J.-M. Kim, An ensemble approach for robust automated crack detection and segmentation in concrete structures, Sensors 24 (2024), https:// 

doi.org/10.3390/s24010257.
[14] M. Su, H. Peng, S. Li, A visualized bibliometric analysis of mapping research trends of machine learning in engineering (mle), Expert Syst. Appl. 186 (2021), 

https://doi.org/10.1016/j.eswa.2021.115728.
[15] W. Song, G. Jia, D. Jia, H. Zhu, Automatic pavement crack detection and classification using multiscale feature attention network, IEEE Access 7 (2019) 

171001–171012, https://doi.org/10.1109/access.2019.2956191.
[16] A. Mohammadkhorasani, K. Malek, R. Mojidra, J. Li, C. Bennett, W. Collins, et al., Augmented reality-computer vision combination for automatic fatigue crack 

detection and localization, Comput. Ind. 149 (2023), https://doi.org/10.1016/j.compind.2023.103936.

18 
```

## PDF Page 019

```text
M. Su et al.                                                                                                                                                                                                              
Journal of Building Engineering 98 (2024) 111386 

[17] C. Sun, Y. Yu, H. Li, F. Wang, D. Liu, Quantitative detection for fatigue natural crack in aero-aluminum alloy based on pulsed eddy current technique, Appl. Sci. 

14 (2024), https://doi.org/10.3390/app14104326.
[18] R. Ahila Priyadharshini, S. Arivazhagan, M. Arun, Crack recognition on concrete structures based on machine crafted and hand crafted features, Expert Syst. 

Appl. 228 (2023), https://doi.org/10.1016/j.eswa.2023.120447.
[19] K. Chaiyasarn, A. Buatik, H. Mohamad, M. Zhou, S. Kongsilp, N. Poovarodom, Integrated pixel-level cnn-fcn crack detection via photogrammetric 3d texture 

mapping of concrete structures, Autom. ConStruct. 140 (2022), https://doi.org/10.1016/j.autcon.2022.104388.
[20] W. Qiao, H. Zhang, F. Zhu, Q. Wu, P. Lonetti, A crack identification method for concrete structures using improved u-net convolutional neural networks, Math. 

Probl Eng. 2021 (2021) 1–16, https://doi.org/10.1155/2021/6654996.
[21] J. Deng, Y. Lu, V.C.S. Lee, Concrete crack detection with handwriting script interferences using faster region-based convolutional neural network, Comput. 

Aided Civ. Infrastruct. Eng. 35 (2019) 373–388, https://doi.org/10.1111/mice.12497.
[22] S. Li, X. Zhao, H.B. Ozmen, Image-based concrete crack detection using convolutional neural network and exhaustive search technique, Adv. Civ. Eng. (2019; 

2019), https://doi.org/10.1155/2019/6520620.
[23] B. Huang, S. Zhao, F. Kang, Image-based automatic multiple-damage detection of concrete dams using region-based convolutional neural networks, J. Civil 

Struct. Health Monit. 13 (2022) 413–429, https://doi.org/10.1007/s13349-022-00650-9.
[24] C.V. Dung, H. Sekiya, S. Hirano, T. Okatani, C. Miki, A vision-based method for crack detection in gusset plate welded joints of steel bridges using deep 

convolutional neural networks, Autom. ConStruct. 102 (2019) 217–229, https://doi.org/10.1016/j.autcon.2019.02.013.
[25] S. Li, X. Zhao, G. Zhou, Automatic pixel-level multiple damage detection of concrete structure using fully convolutional network, Comput. Aided Civ. Infrastruct. 

Eng. 34 (2019) 616–634, https://doi.org/10.1111/mice.12433.
[26] S. Bang, S. Park, H. Kim, H. Kim, Encoder-decoder network for pixel-level road crack detection in black-box images, Comput. Aided Civ. Infrastruct. Eng. 34 

(2019) 713–727, https://doi.org/10.1111/mice.12440.
[27] L. Gradiˇsar, M. Dolenc, Transfer and unsupervised learning: an integrated approach to concrete crack image analysis, Sustainability 15 (2023), https://doi.org/ 

10.3390/su15043653.
[28] R.-S. Rajadurai, S.-T. Kang, Automated vision-based crack detection on concrete surfaces using deep learning, Appl. Sci. 11 (2021), https://doi.org/10.3390/ 

app11115229.
[29] M. Iraniparast, S. Ranjbar, M. Rahai, F. Moghadas Nejad, Surface concrete cracks detection and segmentation using transfer learning and multi-resolution image 

processing, Structures 54 (2023) 386–398, https://doi.org/10.1016/j.istruc.2023.05.062.
[30] K. Dunphy, A. Sadhu, J. Wang, Multiclass damage detection in concrete structures using a transfer learning-based generative adversarial networks, Struct. 

Control Health Monit. 29 (2022), https://doi.org/10.1002/stc.3079.
[31] Y. Hou, H. Shi, N. Chen, Z. Liu, H. Wei, Q. Han, Vision image monitoring on transportation infrastructures: a lightweight transfer learning approach, IEEE Trans. 

Intell. Transport. Syst. 24 (2023) 12888–12899, https://doi.org/10.1109/tits.2022.3150536.
[32] N. Paramanandham, D. Koppad, S. Anbalagan, Vision based crack detection in concrete structures using cutting-edge deep learning techniques, Trait. Du. Signal 

39 (2022) 485–492, https://doi.org/10.18280/ts.390210.
[33] P. Miao, T. Srimahachota, Cost-effective system for detection and quantification of concrete surface cracks by combination of convolutional neural network and 

image processing techniques, Construct. Build. Mater. 293 (2021), https://doi.org/10.1016/j.conbuildmat.2021.123549.
[34] Y. Liu, J.K.W. Yeoh, Automated crack pattern recognition from images for condition assessment of concrete structures, Autom. ConStruct. 128 (2021), https:// 

doi.org/10.1016/j.autcon.2021.103765.
[35] X. Tan, P. Guo, X. Zou, Y. Bao, Buckling detection and shape reconstruction using strain distributions measured from a distributed fiber optic sensor, 

Measurement 200 (2022), https://doi.org/10.1016/j.measurement.2022.111625.
[36] D. Liang, X.-F. Zhou, S. Wang, C.-J. Liu, Research on concrete cracks recognition based on dual convolutional neural network, KSCE J. Civ. Eng. 23 (2019) 

3066–3074, https://doi.org/10.1007/s12205-019-2030-x.
[37] G. Yang, Y. Qi, X. Shi, Review of Bridge Crack Detection Based on Digital Image Technology, Journal of Jilin University(Engineering and Technology Edition), 

2023.
[38] J. Yuan, Q. Ren, C. Jia, J. Zhang, J. Fu, M. Li, Automated pixel-level crack detection and quantification using deep convolutional neural networks for structural 

condition assessment, Structures 59 (2024), https://doi.org/10.1016/j.istruc.2023.105780.
[39] T. Mostafid, Overview of vgg16, resnet50, xception and mobilenet neural networks, Availabe online: https://medium.com/t.mostafid/overview-of-vgg16- 

xception-mobilenet-and-resnet50-neural-networks-c678e0c0ee85. (Accessed 11 January 2024).
[40] H. Pan, Z. Pang, Y. Wang, Y. Wang, L. Chen, A new image recognition and classification method combining transfer learning algorithm and mobilenet model for 

welding defects, IEEE Access 8 (2020) 119951–119960, https://doi.org/10.1109/access.2020.3005450.
[41] M. Su, Q. Zhong, H. Peng, S. Li, Selected machine learning approaches for predicting the interfacial bond strength between frps and concrete, Construct. Build. 

Mater. 270 (2021), https://doi.org/10.1016/j.conbuildmat.2020.121456.
[42] L. Wang, Z. Hu, C. Dang, M. Beer, Refined parallel adaptive bayesian quadrature for estimating small failure probabilities, Reliab. Eng. Syst. Saf. 244 (2024), 

https://doi.org/10.1016/j.ress.2024.109953.

19 
```
