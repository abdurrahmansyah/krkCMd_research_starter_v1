---
paper_id: "LIT-092"
original_filename: "2025 Semantic segmentation and deep CNN learning vision-based crack recognition system for concrete surfaces development and implementation.pdf"
original_relative_path: "papers/2025 Semantic segmentation and deep CNN learning vision-based crack recognition system for concrete surfaces development and implementation.pdf"
original_pdf_sha256: "bf9d5819f406b3db09aad947ae8bc24451b09005286524d565811056d070efbb"
title: "Semantic segmentation and deep CNN learning vision-based crack recognition system for concrete surfaces: development and implementation"
authors: "Abbas, Yassir M. and Alghamdi, Hussam"
year: 2025
journal_or_conference: "Signal, Image and Video Processing"
doi: "10.1007/s11760-025-03913-2"
pdf_page_count: 15
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Signal, Image and Video Processing (2025) 19:339
https://doi.org/10.1007/s11760-025-03913-2

ORIGINAL PAPER

Semantic segmentation and deep CNN learning vision-based crack
recognition system for concrete surfaces: development
and implementation

Yassir M. Abbas1 · Hussam Alghamdi1

Received: 11 December 2024 / Revised: 22 January 2025 / Accepted: 1 February 2025 / Published online: 24 February 2025
© The Author(s), under exclusive licence to Springer-Verlag London Ltd., part of Springer Nature 2025

Abstract
The enhancement of machine learning (ML) models relies heavily on the volume and integrity of data, emphasizing the
importance of efﬁcient data collection and rigorous ground-truth labeling. While deep learning, particularly its subset con-
volutional neural network (CNN), has shown promise in crack detection, there remains a need for sophisticated algorithms
to identify structural defects accurately. This study presents a novel deep CNN model tailored for the binary classiﬁcation of
concrete surfaces, addressing a signiﬁcant need in infrastructure engineering. The deep CNN model was developed using a
comprehensive dataset (40,000 images each measuring 227 × 227 pixels). Various metrics, including precision, sensitivity,
binary accuracy, and F1 score, were utilized to evaluate the model’s performance. Additionally, the model’s generalization
capability was assessed by testing its proﬁciency in accurately classifying unseen data. The study demonstrates that the
model’s predictive performance improves with additional epochs, indicating enhanced learning over learning cycles. Valida-
tion metrics suggest potential generalization capability despite slight accuracy declines, showcasing the model’s robustness
in accurately classifying positive instances. The ﬁndings reveal signiﬁcant advancements in deep CNN models for concrete
material classiﬁcation, surpassing previous comparable models. Employing CNN models holds promising outcomes for qual-
ity control and repair processes in infrastructure engineering applications. Future research directions include exploring the
application of the deep CNN model to classify alternative materials and assessing its generalization capability using larger
and more diverse datasets. Overall, this study contributes to the advancement of ML techniques in infrastructure engineering,
with implications for optimizing material classiﬁcation processes and enhancing infrastructure repair outcomes.

Keywords Concrete surface classiﬁcation · Convolutional neural network · Deep learning · Image recognition · Machine
learning

1 Introduction

Crack formation in structures such as buildings, bridges,
and roads signals an urgent need for maintenance, as these
cracks can signiﬁcantly hasten the deterioration of these
structures. The identiﬁcation and evaluation of these cracks
are critical for ensuring public safety. Traditional methods,
primarily manual inspections, are often hampered by a lack

B Yassir M. Abbas

yabbas@ksu.edu.sa

Hussam Alghamdi
hsghamdi@ksu.edu.sa

1
Department of Civil Engineering, College of Engineering,
King Saud University, 12372 Riyadh, Saudi Arabia

of consistency in both repeatability and precision, are time-
consuming, labor-intensive, and pose risks to the safety of
inspectors. The subjective nature of human assessment fur-
ther contributes to inconsistent outcomes [1]. To address
these issues, there has been considerable progress in develop-
ingautomatedmethodsforcrackdetectionandanalysis.Such
automation is typically divided into three key phases: (i) data
acquisition: where either 2D or 3D data is collected; (ii) crack
detection: where this data is analyzed using sophisticated
algorithms to identify cracks with reduced human input; and
(iii) crack analysis: which involves categorizing the detected
cracks by type, severity, and extent to inform maintenance
decisions [2]. This automated approach is increasingly seen
as a solution to the drawbacks of manual inspections, offer-
ing more objective, efﬁcient, and safer methods for structural
health monitoring.

123
```

## PDF Page 002

```text
339
Page 2 of 15
Signal, Image and Video Processing (2025) 19 :339

Machine learning (ML), renowned for its versatility and
exceptional efﬁcacy, has gained immense popularity across
diverse domains. This technology thrives on large datasets,
from which it extracts implicit patterns and relationships
inherent in the data. Traditional ML methods typically neces-
sitate a preliminary stage of feature extraction to simplify the
data and enhance the visibility of patterns for the algorithms
[3, 4]. This requirement, however, can constrain the models’
performance, even when supplemented with additional data.
In contrast, deep learning (DL), an advanced branch of ML
characterized by multi-layered neural networks, has shown
remarkable growth in recent years [5–7]. During the train-
ing process, DL is superior in its capacity to independently
acquire data features, thus removing the requirement for pre-
established feature selection. This characteristic fosters the
creation of models that are both adaptable and resilient, par-
ticularly as the volume of data integrated into the system
increases.

The identiﬁcation of cracks on concrete surfaces through
deep CNN learning stands to beneﬁt signiﬁcantly from the
extraction of discriminative features. Recent investigations
have illustrated the efﬁcacy of DL architectures, including
CrackSN [8], CrackDenseLinkNet [9], and SwinUNet [10],
in achieving remarkable accuracy levels in crack detection.
Additionally, Kim et al. [11] demonstrates the effectiveness
of advanced deep learning models in accurately detecting
cracks in complex visual environments that highlights the
importance of feature extraction in enhancing detection capa-
bilities. These models utilize various methodologies (e.g.,
image processing, semantic segmentation, and transformer
architecture) to autonomously learn and classify cracks.
Moreover, pre-trained models such as ResNet50, VGG16,
and VGG19 have undergone evaluation for crack detection,
yielding promising outcomes [7]. Employing techniques
like Contrast Limited Adaptive Histogram Equalization
(CLAHE) enhancement and dataset augmentation can fur-
ther enhance the efﬁcacy of model training [12, 13]. Thus, the
hybridization of DL models, sophisticated architectures, and
appropriate preprocessing methodologies holds the potential
to signiﬁcantly improve the effectiveness of feature extrac-
tion for crack recognition on concrete surfaces.

Deep neural networks have demonstrated remarkable efﬁ-
cacy in accurately identifying and categorizing cracks on
concrete surfaces through computer vision techniques. For
instance, Li et al. [14] introduced an intelligent detection
approach for identifying cracks on concrete dam surfaces,
employing a two-stage transfer learning strategy. Their
ﬁndings illustrate that this method attains optimal mean inter-
section over union and mean pixel accuracy rates of 88.3 and
92.7%, respectively, surpassing numerous advanced seman-
tic segmentation models. Additionally, Savino and Tondolo
[15] proposed a pixel-wise classiﬁcation methodology to
automatically recognize and quantify concrete defects in

123

images via a semantic segmentation network utilizing the
Deeplabv3+ architecture, initialized with pre-trained neural
network weights, and employing a dataset of 1250 images.
Their experimental outcomes demonstrate training and val-
idation global accuracies of 93.4% and 91.0%, respectively.
Furthermore, Liu and Gao [16] developed a technique based
on the baseline model of the visual characteristics of images
(BMVCI) to identify cracks within concrete structures. Their
approach involves applying Gaussian convolution to gener-
ate image visual characteristics, followed by implementing a
kernel principal component analysis-based method to estab-
lish the BMVCI.

Cutting-edge DL methodologies employed in vision-
based crack detection systems for concrete surfaces encom-
pass the utilization of DenseNet and a customized ver-
sion of LinkNet architecture termed “CrackDenseLinkNet”
[9]. Furthermore, methodologies such as Visual Geometry
Group (VGG19), ResNet50, and InceptionV3 serve as CNN-
classiﬁers, while U-Net and pyramid scene parsing network
architecture function as encoder-decoder models for seman-
tic segmentation [17]. Transfer learning emerges as a pivotal
strategy, facilitating image classiﬁcation even with limited
data, thereby outperforming conventional CNN approaches
[18]. Notably, the integration of the YOLOv7 model with
attention mechanisms has facilitated rock crack detection on
the surfaces of rock formations [19]. Moreover, the adoption
of EfﬁcientNet-B7 as the encoder and a modiﬁed expan-
sion path derived from U-Net as the decoder has enabled
automated crack detection on concrete surfaces, yielding
impressive F1 scores [20].

Deep CNN learning applied to vision-based crack recog-
nition systems encounters challenges related to memory con-
sumption and processing time. These challenges stem from
the scarcity of available defect image databases and decisions
regarding the depth of DL networks [6, 17, 21, 22]. Address-
ing the computational complexity of these models involves
optimizing network architecture and reducing the number
of ﬂoating-point operations (FLOPs) [10, 23–25]. Further-
more, automatic crack localization poses difﬁculties due to
the scarcity of positive samples, complex crack conﬁgura-
tions, varying lighting conditions, and complicated concrete
backgrounds. Moreover, the scarcity of crack images and
the diversity of backgrounds in these images present hur-
dles in developing precise CNN models [26]. A critical
research gap lies in deep CNN learning for vision-based
crack recognition systems on concrete surfaces, particularly
in enhancing the ability to detect ﬁne cracks and preserve
high-resolution details. Current CNN models often sacriﬁce
high-resolution details, resulting in blurred object boundaries
and reduced performance, particularly for crack images with
complex backgrounds [27]. Additionally, the lengthy train-
ing time required for DL-based crack segmentation CNNs
poses a challenge, necessitating the development of more
```

## PDF Page 003

```text
Signal, Image and Video Processing (2025) 19 :339
Page 3 of 15
339

efﬁcient networks capable of achieving high accuracy with
fewer trainable parameters [9]. Another gap in research per-
tains to the scarcity of available defect image databases and
the selection of optimal CNN network depth for real-time
deployment of DL-based computational methods for visual
damage detection in infrastructure [17]. Ultimately, there is a
pressing need for a DL model capable of effectively detecting
ﬁne cracks on concrete surfaces, even with limited training
data, while maintaining high accuracy [20].

From the earlier bibliography review, it is evident that the
enhancement of ML models is signiﬁcantly inﬂuenced by
the volume and integrity of data. The efﬁciency, reliability,
and precision of data collection, coupled with the rigorous
process of ground-truth labeling, necessitate advancements.
These improvements are crucial in bolstering the foun-
dational data sets that underpin the effectiveness of ML
algorithms. It is essential to prioritize the development of
methodologies that not only expedite data gathering but also
ensure its accuracy and relevance, thereby facilitating the
reﬁnement of ML models. The ﬁeld of ML (particularly its
subset DL) has seen a signiﬁcant surge in its application to
crack detection. This trend has led to a substantial research
initiative focused on leveraging these advanced techniques
for the development of sophisticated algorithms in crack
detection. This technological shift has positioned DL at the
forefront of innovation in this area, marking a new era in
the development of more efﬁcient and accurate methods
for identifying structural weaknesses. In this study, a novel
deep CNN model is developed for the binary classiﬁcation
of concrete surfaces. This study introduces a novel deep
CNN model designed for the binary classiﬁcation of con-
crete surfaces. The research utilizes a comprehensive dataset
consisting of 40,000 images, each measuring 227 × 227 pix-
els. The model’s performance was evaluated using various
metrics and compared to previous studies. Furthermore, the
generalizationcapabilityofthemodelwasassessedbytesting
its ability to classify previously unseen data. The workﬂow
diagram depicted in Fig. 1 provides a detailed overview of
the research methodology employed throughout the study.
This approach incorporates several key stages, including the
acquisition and preprocessing of data, followed by the devel-
opment, testing, and eventual implementation of the model. It
is important to highlight that all programming tasks involved
in this study were executed using Python (version 3.13). This
language was chosen for its versatility and efﬁciency, and it
enabled the implementation of advanced algorithms essential
for data analysis. We have also detailed the speciﬁc libraries
and tools used, including TensorFlow, NumPy, Pandas, and
Matplotlib, which were integral to data manipulation, sta-
tistical analysis, and visualization throughout the research
process. The code developed during this study has been made
available as supplementary material accompanying this arti-
cle.

2 Machine learning

2.1 Conventional machine learning techniques

UnlikeDLapproaches,traditionalMLmethodsemployalter-
native techniques for processing data. When handling vast
amounts of unstructured image data, these methods typi-
cally necessitate an initial stage of feature extraction before
model training. This approach, with its origins tracing back
to the early 1990s (e.g., Kaseko and Ritchie [28]), has been
a consistent area of research over the past three decades.
This ongoing study underscores the enduring relevance of
these conventional ML techniques in the ﬁeld. In this context,
support vector machines (e.g., [29–31]) and artiﬁcial neural
networks (e.g., [32–34]) emerge as the most prominent tech-
niques. Alongside these, other methods like random forest
[35] also play a signiﬁcant role. These techniques are pri-
marily employed for (i) detecting cracks and (ii) classifying
their types, as well as ﬁne-tuning parameters for non-ML-
based crack detection methods, such as setting threshold
values [36]. Essential to these traditional ML approaches is
the step of image processing, which involves predeﬁned fea-
ture extraction. In various research efforts, diverse features
have been utilized, including statistical image values, verti-
cal and horizontal projections of feature maps, and attributes
of identiﬁed crack objects [37]. A notable limitation of these
traditional ML methods is their reliance on shallow learning
techniques, which are less effective in handling the complex
information present in images. This shortcoming becomes
particularly evident when dealing with variable factors like
illumination and environmental conditions.

2.2 Advanced deep learning techniques

DL techniques, which employ complex multilayer neural
networks, have revolutionized the way features are learned
directly from data. Particularly in computer vision, con-
volutional neural networks (CNNs, a specialized form of
DL models featuring convolutional layers) have gained
widespread adoption [38–40]. The application of DL in crack
detection can be categorized into three main types [i.e., (i)
classiﬁcation: negative or positive, (ii) detection: generating
bounding boxes to highlight regions exhibiting cracks, and
(iii) segmentation: categorizing individual pixels as either
“positive” or “negative”], as illustrated in Fig. 2. In the sub-
sequent subsection, a thorough and critical analysis of the
literature relevant to these categories is presented.

2.2.1 Crack classiﬁcation

In image analysis, the main aim of classiﬁcation lies in deter-
mining the existence of cracks within an image or a particular
image segment and then classifying them accordingly. The

123
```

## PDF Page 004

```text
339
Page 4 of 15
Signal, Image and Video Processing (2025) 19 :339

Fig. 1 A comprehensive workﬂow diagram for the entire research methodology

Fig. 2 Categories of application of DL in crack recognition: a classiﬁcation [negative (black) as uncracked]; b detection; c segmentation

use of DL for this purpose, although in its nascent stages,
has been noteworthy since its development, as evidenced by
research from Zhang et al. [41] and Schmugge et al. [42], DL
had emerged as the predominant method in this area. Typi-
cally, convolutional neural network (CNN) models equipped
with fully connected (FC) layers are employed, with a prefer-
ence for lightweight models comprising fewer than 10 layers,
considering that the task is generally a straightforward binary
classiﬁcation [43, 44].

Some studies have adopted an image-level classiﬁca-
tion approach (e.g., [45, 46]), categorizing entire images
from datasets. In contrast, patch-level classiﬁcation [32, 41,
47–52], which involves dividing each image into smaller
segments, is more commonly used due to its dual beneﬁts.
Firstly, this technique generates a larger dataset by break-
ing down images into smaller patches. Secondly, it allows

123

for the identiﬁcation of crack locations within the original
image, as each small segment is classiﬁed individually [see
Fig. 2a]. The insights gained from patch-level classiﬁcation
are valuable for further categorizing types of cracks. For both
research and practical engineering applications, it is crucial
to understand the detailed features of cracks (i.e., length,
width, branching patterns, …etc.). While patch-level classi-
ﬁcation offers some localization information, its results are
often too general and lack the precision needed for accurate
feature estimation. Consequently, recent research has shifted
towards pixel-wise prediction to provide more detailed and
accurate assessments of crack characteristics.
```

## PDF Page 005

```text
Signal, Image and Video Processing (2025) 19 :339
Page 5 of 15
339

2.2.2 Crack detection

In the ﬁeld of crack detection, bounding boxes [48, 53, 54]
are crucial for deﬁning areas of crack concentration (Fig. 2b).
This process typically involves classifying the type of crack
within each bounding box. Pioneering models in this domain,
notably Faster R-CNN [55] and single shot multi-box detec-
tor (SSD) [56] have been extensively utilized. These models
have been further explored through various experiments
focusing on their backbone networks, such as VGG [57] and
ResNet[7],alongwithdiversetrainingmethodologies.While
object detection is adept at providing localization details for
cracks, akin to patch-level classiﬁcation, it falls short in esti-
mating certain critical characteristics of the cracks based
solely on the information within the bounding boxes [38].
This limitation underscores the need for continued advance-
ments in detection techniques to enhance feature extraction
and accuracy in crack identiﬁcation.

2.2.3 Crack segmentation

Crack segmentation plays a pivotal role in the accurate pixel-
level identiﬁcation of cracks [Fig. 2c]. This technique enables
each pixel to be distinctly categorized as part of a crack or
not, facilitating a detailed analysis of crack characteristics
and types [58]. The advancements in high-resolution 2D and
3Dimagingtechnologieshavesigniﬁcantlybolsteredtheefﬁ-
cacy of this method, making crack segmentation a forefront
technique in DL for crack detection [6]. Notably, ﬁve distinct
methodologies have emerged in DL crack segmentation.

A prevalent method involves adapting encoder-decoder
models [59–61] with notable examples being the fully convo-
lutional network (FCN) [62] and SegNet [58]. These models
are integral for semantic segmentation tasks, with ongo-
ing research focusing on maintaining spatial resolution in
hidden layers to mitigate the spatial information loss typi-
cally associated with down-sampling. In another innovative
approach, models eschewing pooling layers are employed
[63], to better preserve spatial resolution, crucial for detailed
crack analysis. A third strategy combines convolutional neu-
ral network (CNN) models with fully connected (FC) layers
forclassiﬁcationtasks,augmentingthemwithtechniqueslike
adaptive thresholding [64] for enhanced segmentation efﬁ-
cacy. Additionally, recurrent neural networks (RNNs) [65]
have found applications in this ﬁeld, offering a different per-
spective on crack segmentation. Lastly, the use of generative
adversarial networks (GANs) for self-supervised structure
learning [66] represents a cutting-edge approach to achieving
sophisticated crack segmentation. These diverse methodolo-
gies underscore the dynamic evolution of DL techniques in
addressing complex segmentation challenges in crack detec-
tion.

Fig. 3 Examples of images utilized in this research

123
```

## PDF Page 006

```text
339
Page 6 of 15
Signal, Image and Video Processing (2025) 19 :339

3 Methodology

3.1 Data collection and preparation

In this research, the dataset comprises images depicting
concrete surfaces exhibiting cracks, sourced from various
buildings within the METU Campus. This dataset is bifur-
cated into two categories: negative and positive crack images,
speciﬁcally curated for image classiﬁcation. Each class con-
sists of 20,000 images, amounting to a total of 40,000
images, all sized at 227 × 227 pixels and featuring RGB
(red, green, and black) channels. The dataset originates from
the processing of 458 high-resolution images, each measur-
ing 4032 × 3024 pixels, using the methodology outlined
by Zhang et al. [41] and executed by Özgenel [67]. These
high-resolution images exhibit variations in surface ﬁnish
and illumination conditions. It is crucial to note that no data
augmentation techniques (e.g., random rotation or ﬂipping)
have been applied. Figure 3 illustrates several instances of
images employed in this study.

3.2 Data preprocessing

The research carried out data preprocessing in three distinct
phases, outlined as follows:

(I)
Prepare the dataset for the ML model by creating an
iterator to efﬁciently access and process the data in
batches, which is often beneﬁcial for handling large
datasets. The provided data represents a collection
of images, each described as a matrix of pixel val-
ues. These matrices are organized in an array, and
each image has associated labels indicating whether it
belongs to class 0 (negative or cracked) or class 1 (posi-
tive or cracked). The data is structured as an array with
three dimensions: (i) different images in the dataset,
(ii) rows in each image, and (iii) columns (pixels) in
each row. Each pixel in the matrix is represented by
three values, indicating the intensity of the Red, Green,
and Blue (RGB) color channels. Thus, the data con-
sists of images, each represented as a 3D array of pixel
values, and it’s associated with binary labels indicat-
ing the class of each image (0 or 1). In this research,
the image data were divided into 1250 channels (32
images in each channel), some samples in one channel
are shown in Fig. 4.
(II)
Conduct a mapping operation applied to each element
in the dataset. This process takes an image (x) and its
label (y) as input and returns a tuple where the image
values are divided by 255. The division by 255 is a
common normalization technique for pixel values in

123

images, which typically range from 0 to 255. Nor-
malizing to the range [0, 1] can help the ML model
converge faster and improve its generalization.
(III) The process involves dividing the data into train-

ing, validation, and test sets for the machine learning
model. In this procedure, 75% of the total data is allo-
cated to the training set, while the remaining 25% is
distributed evenly between the validation and test sets.
The training data is utilized to train the model, whereas
the validation set serves the purpose of ﬁne-tuning
hyperparameters and evaluating the model’s perfor-
mance during the training phase. Subsequently, the test
set is reserved for assessing the model’s performance
on unseen data post-training.

3.3 Development of the deep CNN model

Figure 5 depicts the architecture of the deep CNN model
developed in this study. Below are the key steps that outline
the various phases involved in developing the DL model. It is
noteworthy that the current conﬁguration optimizes memory
utilization by harnessing available Google GPU resources in
cloud computing.

(I)
Initializing a neural network model utilizing the
Sequential API from the TensorFlow Keras library
[68]. The term “Sequential” indicates that the model
comprises a linear stack of layers. Notably, Tensor-
Flow is a widely used open-source machine learning
library, while Keras serves as a high-level neural net-
works API built on top of TensorFlow, facilitating
easy construction and experimentation with neural net-
works. This phase marks the creation of a blank canvas
for constructing the neural network (Fig. 5).
(II)
Developing the CNN for image classiﬁcation begins
with convolutional layer with 16 ﬁlters, each with
a size of (3, 3), utilizing the ReLU (rectiﬁed linear
unit) activation function [refer to Fig. 6a]. This layer
is designed to process input images of dimensions
(256, 256, 3). Subsequently, a max-pooling layer is
incorporated with a pool size of (2, 2), facilitating the
reduction of spatial dimensions from the preceding
layer. Following this, another layer is introduced to
ﬂatten the output generated by the preceding layers
into a one-dimensional array, thus preparing the data
for the fully connected layers. Ultimately, two fully
connected (dense) layers are appended. The ﬁrst layer
comprises 256 neurons with a ReLU activation func-
tion, while the second layer consists of a single neuron
employing a sigmoid activation [see Fig. 6b]. The sig-
moid activation function is commonly used for binary
classiﬁcation tasks.
```

## PDF Page 007

```text
Signal, Image and Video Processing (2025) 19 :339
Page 7 of 15
339

Fig. 4 Examples of processed images in one pipeline of the dataset

Fig. 5 Architecture of the deep convolutional neural network (CNN) developed for the classiﬁcation of concrete cracks

(III)
Compiling the neural network model with the desig-
nated optimizer, loss function, and evaluation metric.
In this instance, the Adaptive Moment Estimation
(Adam) optimizer is employed for training purposes.
Adam stands out as an exceptionally efﬁcient adap-
tive optimization algorithm, dynamically adjusting
the learning rate for each parameter. This adjustment
is made through the exponential moving average of
both the squared gradient and the gradient itself [69].
Throughout this phase, it is essential to highlight the
simultaneous consideration of both the loss, which
gauges the deviation between the actual labels and
the predicted ones, and the performance metric, which
evaluates the ratio of accurately predicted instances
to the total number of instances. Throughout train-
ing, vigilant monitoring of the model’s performance
is upheld, with a predominant emphasis on accuracy.
(IV) Training the DL model for a span of 20 epochs, during

which the model’s parameters are adjusted to enhance
prediction accuracy. Throughout this phase, valida-
tion data is utilized to assess the model’s performance,
ensuring its ability to generalize effectively to unseen
data.

4 Results and discussion

4.1 Performance analysis

Figure 7 illustrates the loss and accuracy metrics for both
the training and validation datasets across different learn-
ing cycles (epochs). It can be observed that generally, the
model’s prediction performance improves with an increase
in the number of epochs, indicating enhanced learning over
time. After the 20th epoch, a slight drop in validation accu-
racy was observed, even though training accuracy continued
to improve. This pattern suggests the early signs of overﬁt-
ting, where the model becomes overly tailored to the training
dataset, compromising its ability to generalize to unseen data.
To reduce this risk and preserve the model’s robustness, train-
ing was limited to 20 epochs in this study. This selection
also aligns with the principle of computational efﬁciency, as
additional training cycles offered no performance gains while
increasing computational costs. The choice of hyperparame-
ters,includingthenumberofepochs,wasdeterminedthrough
iterative experimentation, balancing model optimization and
generalization capacity. It is worth noting that other tech-
niques, such as dropout regularization, data augmentation,
or early stopping, could further address overﬁtting, offering
alternative pathways to enhance model performance while
maintaining generalization across diverse datasets.

Moreover, within this investigation, an array of metrics
such as precision (P), sensitivity (S), binary accuracy (BA),
and F1 score were employed to assess the model’s perfor-
mance. These metrics, elucidated by Eqs. (1)–(4), stand as

123
```

## PDF Page 008

```text
339
Page 8 of 15
Signal, Image and Video Processing (2025) 19 :339

Fig. 6 Activation functions used in the model: a Rectiﬁed linear unit (ReLU); b sigmoid

Fig. 7 Training metrics for the model: a loss; b accuracy over the training period

reliable measures of the model’s effectiveness in predicting
outcomes. In these formulas, TP refers to true positives, FP
stands for false positives, TN represents the total negatives,
and N signiﬁes the total number of instances under consid-
eration. Precision quantiﬁes the ratio of accurately predicted
positive instances among all instances classiﬁed as positive.
Sensitivity (also known as recall) assesses the ratio of cor-
rectly predicted positive instances among all truly positive
instances. Binary accuracy gauges the general ratio of cor-
rectly predicted instances, irrespective of their classiﬁcation.
The F1 score, a harmonious amalgamation of precision and
sensitivity, offers a balanced assessment of both metrics.
These evaluation criteria play a pivotal role in assessing the
accuracy and efﬁcacy of models deployed in classiﬁcation
endeavors [70, 71].

P �
T P
T P + F P
(1)

123

S �
T P
T P + F N
(2)

B A �T P + T N

N
(3)

�PS
P + S

�
(4)

F1 �2

The precision value exhibited by the model stands at
0.9905, denoting that around 99.05% of instances predicted
as positive by the model were accurately categorized as
such. Additionally, sensitivity evaluates the model’s capabil-
ity to correctly discern positive instances. A sensitivity value
of 0.9945 was obtained which means that the model cor-
rectly identiﬁed approximately 99.45% of all actual positive
instances. Moreover, binary accuracy is a measure of over-
all correctness in binary classiﬁcation. The developed model
exhibited a binary accuracy of 0.9926 indicating that the
```

[EXTRACTION_LIMITATION: physical PDF page 008: 6 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 009

```text
Signal, Image and Video Processing (2025) 19 :339
Page 9 of 15
339

Fig. 8 Confusion matrix (testing dataset)

model made correct predictions for approximately 99.26% of
all instances. Additionally, the F1 score is a harmonic mean
ofprecisionandprecision.Themodeldemonstratesascoreof
99.25%, indicating a harmonious balance between precision
and recall, with a higher score reﬂecting strong performance
in both areas. Conclusively, the high precision, sensitivity,
binary accuracy, and F1 score collectively suggest that the
model is performing very well in correctly classifying pos-
itive instances. The F1 score, in particular, indicates a good
balance between precision and recall. The binary accuracy
reinforces the overall correctness of the model, consider-
ing both positive and negative predictions. Thus, the model
appears to have strong performance based on these metrics,
particularly in binary classiﬁcation tasks where identifying
positive instances is crucial. Nevertheless, it is imperative
to take into account the particular context of the application
and the potential implications of both false positives and false
negatives. Figure 8 displays the confusion matrix that offers
further insights into the model’s performance by highlight-
ing T P, T N, and F P as resulting from the analysis of the
testing dataset.

4.2 Evaluation with existing literature

Table 1 presents a comprehensive comparison between the
developed model and those documented in prior litera-
ture. It is important to note that the comparison in this
table includes studies utilizing different datasets, image res-
olutions, and preprocessing methods. Whereas, this study
exclusively applied the deep CNN technique to a dataset of
40,000 processed images with a resolution of 254 × 254
pixels. Upon scrutinizing our model against previous stud-
ies, notable advancements become apparent. Speciﬁcally, our
Deep CNN model achieved exceptional performance met-
rics, boasting a precision of 0.9905, a recall of 0.9945, and

an F1 score of 0.9925. These results surpass numerous earlier
investigations utilizing analogous CNN architectures, under-
scoring the efﬁcacy of our approach in accurately classifying
concrete surfaces. The substantial size and high resolution of
the current dataset, combined with the advanced deep CNN
architecture, signiﬁcantly contributed to the enhanced perfor-
mance and robustness of the proposed model. The utilization
ofhigherimageresolutionsandadvancedCNNarchitectures,
such as Deep CNN, signiﬁcantly contributed to the enhanced
performance and robustness of our model. In conclusion, our
ﬁndings highlight the effectiveness of employing machine
learning techniques, particularly CNN models, for concrete
material classiﬁcation. The developed Deep CNN model,
trained on a substantial dataset comprising high-resolution
images, exhibited superior performance metrics compared to
previous literature. However, it is acknowledged that direct
comparisons between ML methods require evaluations on
the same dataset, which remains a limitation due to the het-
erogeneity of datasets used in prior studies. These ﬁndings
hold substantial implications for reﬁning material classiﬁca-
tion processes in civil engineering applications, potentially
resulting in enhanced quality control and repair outcomes.

4.3 Distinctive contributions of this research

The proposed deep CNN model exhibits a remarkable
enhancement in performance compared to existing studies,
achieving precision, recall, and F1 scores of 99.05, 99.45,
and 99.25%, respectively (Table 1). These exceptional met-
rics not onlysurpass establishedbenchmarks but alsoconﬁrm
the model’s robustness in accurately classifying concrete
surfaces. Such advancements are attributed to several crit-
ical factors: (i) the integration of high-resolution images, (ii)
the deployment of an advanced CNN framework, and (iii)
the use of an extensive dataset comprising 40,000 images,
each with a resolution of 227 × 227 pixels. Furthermore,
a distinctive feature of this research is its rigorous evalu-
ation of the model’s generalization capability that ensures
reliable performance on unseen data. This systematic val-
idation enhances the model’s versatility and highlights its
potential for deployment in diverse practical applications.
By addressing key limitations in prior studies, such as lim-
ited dataset size and inadequate generalization assessment,
this work sets a new standard for concrete surface classiﬁ-
cation. These innovations carry profound implications for
advancing quality control and optimizing repair method-
ologies in infrastructure engineering, paving the way for
improved material diagnostics and management systems.

4.4 Practical applications

In this study, further validation of the developed model
was conducted through the acquisition of a high-resolution

123
```

## PDF Page 010

```text
339
Page 10 of 15
Signal, Image and Video Processing (2025) 19 :339

Table 1 Comparison of the developed model against those reported in the literature

References
Sample images
Applied ML
method

Performance metrics

Total number
Size (pixels)
P
S
F1

Raw
Processed
Raw
Processed

[41]
500
100,000
3264 ×
2448
99 × 99
SVM1
0.8112
0.6734
0.7359

Boosting
0.7360
0.7587
0.7472

CNN
0.8696
0.9251
0.8965

[72]
500
40,000
4032 ×
3024
224 × 224
CNN
0.54–0.995
–
0.669–0.980

[73]
45
30,420
5184 ×
3456
384 × 256
Mask rapid

0.9915
0.7881
0.4862

CNN

[74]
851
3500
756 ×
756
256 × 256
CNN
0.9227
–
–

[49]
4284
150,000
–
227 × 227
AlexNet

0.9702
0.8928
–

(CNN)

[75]
200
4500
3376 ×
2704
13 × 13
CNN
0.577
0.672
0.621

[76]
–
330,000
–
– –
CNN
0.980
–
–

[77]
–
40,000
4032 ×
3024
227 × 227
Shallow CNN
0.998
0.998
0.998

[78]
–
20,000
–
227 × 227
Deep CNN
0.990
0.990
0.990

[79]
–
46,069
–
224 × 224 & 227 × 227
Deep CNN
0.9162
–
–

[80]
500
3000
4160 ×
3120
256 × 256
CNN
0.9223
–
–

This study
458
40,000
4032 ×
3024
254 × 254
Deep CNN
0.9905
0.9945
0.9925

1SVM, support vector machine

Fig. 9 Example of cracked concrete images: a sample cracked concrete image (1140 × 1140 pixels) obtained from a Google search; b segmented
images (380 × 380 pixels)

123
```

### Detected grid for Table 1

| References | Sample images |  | Applied ML | Performance metrics |  |
| --- | --- | --- | --- | --- | --- |
|  | Total number | Size (pixels) | method | P S | F1 |
|  | Raw Processed | Raw Processed |  |  |  |
| [41] | 500 100,000 | 3264 × 99 × 99 | SVM1 | 0.8112 0.6734 | 0.7359 |
|  |  | 2448 | Boosting | 0.7360 0.7587 | 0.7472 |
|  |  |  | CNN | 0.8696 0.9251 | 0.8965 |
| [72] | 500 40,000 | 4032 × 224 × 224 | CNN | 0.54–0.995 – | 0.669–0.980 |
|  |  | 3024 |  |  |  |
| [73] | 45 30,420 | 5184 × 384 × 256 | Mask rapid | 0.9915 0.7881 | 0.4862 |
|  |  | 3456 | CNN |  |  |
| [74] | 851 3500 | 756 × 256 × 256<br>756 | CNN | 0.9227 – | – |
| [49] | 4284 150,000 | – 227 × 227 | AlexNet | 0.9702 0.8928 | – |
|  |  |  | (CNN) |  |  |
| [75] | 200 4500 | 3376 × 13 × 13 | CNN | 0.577 0.672 | 0.621 |
|  |  | 2704 |  |  |  |
| [76] | – 330,000 | – – – | CNN | 0.980 – | – |
| [77] | – 40,000 | 4032 × 227 × 227 | Shallow CNN | 0.998 0.998 | 0.998 |
|  |  | 3024 |  |  |  |
| [78] | – 20,000 | – 227 × 227 | Deep CNN | 0.990 0.990 | 0.990 |
| [79] | – 46,069 | – 224 × 224 &amp; 227 × 227 | Deep CNN | 0.9162 – | – |
| [80] | 500 3000 | 4160 × 256 × 256 | CNN | 0.9223 – | – |
|  |  | 3120 |  |  |  |
| This study | 458 40,000 | 4032 × 254 × 254 | Deep CNN | 0.9905 0.9945 | 0.9925 |
|  |  | 3024 |  |  |  |

## PDF Page 011

```text
Signal, Image and Video Processing (2025) 19 :339
Page 11 of 15
339

(a)
(b)
Model Class: Positive (1)

Fig. 10 Test image #1: a original image; b resized image

(a)
(b)
Model Class: Positive (1)

Fig. 11 Test image #2: a original image; b resized image

(a)
(b)
Model Class: Positive (1)

Fig. 12 Test image #3: a original image; b resized image

concretesurfaceimageviaaGooglesearch(seeFig.9a).Sub-
sequently, this image was segmented into nine pictures using
anonlineimagesegmentationtool(Fig.9b).Themodel’spre-
dictions are showcased in Fig. 10, 11, 12, 13, 14, 15, 16, 17,
18, illustrating both the original and resized images alongside
the model’s classiﬁcations. It is evident from these ﬁgures
that the developed deep-CNN model successfully classiﬁed
all nine pictures, with predictions either closely approximat-
ing one or zero in each instance. This ﬁnding supports the
reasonable generalization capability of the developed model,
as it effectively predicted concrete surface classes even for
previously unseen data.

(a)
(b)

Model Class: Negative (2.52×10-6)

Fig. 13 Test image #4: a original image; b resized image

(a)
(b)

Model Class: Cracked (1.0)

Fig. 14 Test image #5: a original image; b resized image

(a)
(b)

Model Class: Cracked (1.0)

Fig. 15 Test image #6: a original; b resized

5 Conclusion, limitations, and future
directions

This study presents a new deep CNN model tailored for
the binary classiﬁcation of concrete surfaces using a com-
prehensive dataset comprising 40,000 images, each sized at
227 × 227 pixels. The research explores the model’s efﬁ-
cacy through diverse metrics (precision, sensitivity, binary
accuracy, and F1 score metrics) and compares it with that
of previous investigations. Additionally, the study explores

123
```

## PDF Page 012

```text
339
Page 12 of 15
Signal, Image and Video Processing (2025) 19 :339

(a)
(b)

Model Class: Negative (1.87×10-6)

Fig. 16 Test image #7: a original image; b resized image

(a)
(b)

Model Class: Positive (0.97)

Fig. 17 Test image #8: a original image; b resized image

(a)
(b)

Model Class: Positive (1.0)

Fig. 18 Test image #9: a original image; b resized image

the model’s generalization capability, gauging its proﬁciency
in accurately classifying unobserved data by the model.
The study is limited to the binary classiﬁcation of con-
crete surfaces and may not generalize to other materials
or classiﬁcation tasks. The dataset size and image resolu-
tion may inﬂuence model performance, and results may vary
with different datasets or image characteristics. The study
primarily focuses on evaluating the model’s performance
using quantitative metrics and may beneﬁt from qualitative
analysis or user feedback. The evaluation of generalization

123

capability extends only as far as the dataset utilized, and out-
comes may vary when applied to different or more extensive
datasets. Notably, the examination does not explore poten-
tial biases existing within the dataset or model, factors that
could potentially inﬂuence the trustworthiness and relevance
of the outcomes. Conclusions drawn from the current study
are outlined as follows:

1) The model’s predictive performance generally enhances
with additional epochs, signifying improved learning
over time. Although a slight decline in accuracy at the
20th epoch may hint at the onset of overﬁtting, com-
parable metrics for validation data suggest potential
generalization capability.
2) Validationmetricsindicatepotentialgeneralizationcapa-
bility, despite a slight accuracy decline at the 20th epoch,
possibly indicating early overﬁtting signs.
3) Precision, sensitivity, binary accuracy, and F1 score
metrics (99.05%, 99.45%, 99.26%, and 99.25%, respec-
tively) collectively showcase the model’s robust perfor-
mance in accurately classifying positive instances.
4) Through a comprehensive comparison with prior liter-
ature, signiﬁcant advancements are revealed. The cur-
rent deep CNN model exhibits exceptional precision,
recall, and F1 score, surpassing previous investigations.
Higher image resolutions and advanced CNN architec-
tures contribute to enhanced model performance. Thus,
employing CNN models for concrete material classiﬁ-
cation holds promising outcomes for quality control and
repair processes in infrastructure engineering applica-
tions.
5) Validation of the developed model entailed acquiring
high-resolution concrete surface images and segmenting
them into nine pictures. Model predictions successfully
classify all processed pictures. Hence, the proposed
deep CNN model demonstrates reasonable generaliza-
tion capability, effectively classifying concrete surface
classes, even with unseen data.

In forthcoming studies, researchers could explore apply-
ing the deep CNN model to categorize alternative mate-
rials such as asphalt, timber, and composite materials.
Additionally, investigating how varying dataset sizes and
image resolutions affect model performance can aid in
planning strategies to optimize performance across diverse
datasets and image characteristics. Furthermore, assessing
the model’s generalization capability using larger and more
diverse datasets can validate its effectiveness across a wider
range of concrete surfaces. Another promising avenue for
future research involves investigating the sensitivity of the
deep CNN model in distinguishing between macro-scale and
micro-scale cracks in concrete. Such an exploration could
```

## PDF Page 013

```text
Signal, Image and Video Processing (2025) 19 :339
Page 13 of 15
339

enhance the model’s utility in addressing diverse crack clas-
siﬁcation scenarios, thereby broadening its applicability to
advanced structural health monitoring systems. Moreover,
future research should also focus on testing the model’s
robustness in identifying cracks in practical cases, including
varying backgrounds, lighting conditions, and complex dam-
age patterns. These investigations will further enhance the
model’s real-world applicability and adaptability to diverse
environmental conditions. Additionally, a comparative eval-
uationofdifferentCNNbackbones(e.g.,ResNet,MobileNet,
and EfﬁcientNet) could provide critical insights into select-
ing the most efﬁcient architecture for crack detection tasks.
This would help optimize performance, computational efﬁ-
ciency, and adaptability to diverse datasets.

Supplementary Information The online version contains supplemen-
tary material available at https://doi.org/10.1007/s11760-025-03913-2.

Acknowledgements The
authors
extend
their
appreciation
to
Researchers
Supporting
Project
number
(RSP2025R433),
King
Saud University, Riyadh, Saudi Arabia.

Author contributions Abbas made substantial contributions to the con-
ception and design of the study. Abbas and Alghamdi were responsible
for data acquisition, analysis, and interpretation. Abbas conducted the
machine learning modeling and statistical analyses. Alghamdi con-
tributed to the development of the validation framework and supervised
the research process. Abbas drafted the manuscript, and Alghamdi crit-
ically revised it for important intellectual content. All authors reviewed
the manuscript, approved the version to be published, and agreed to be
accountable for all aspects of the work, ensuring that questions related
to the accuracy or integrity of any part of the work are appropriately
investigated and resolved.

Data availability The data used to support the ﬁndings of this study are
included within the article.

Declarations

Conﬂict of interest The authors declare no competing interests.

Ethical approval Not applicable.

References

1. Deng, J., Singh, A., Zhou, Y., Lu, Y., Lee, V.C.-S.: Review on
computer vision-based crack detection and quantiﬁcation method-
ologies for civil structures. Constr. Build. Mater. 356, 129238
(2022). https://doi.org/10.1016/j.conbuildmat.2022.129238
2. Hsieh, Y.-A., Tsai, Y.J., Asce, M.: Machine learning for crack
detection: review and model performance comparison. J. Comput.
Civil Eng. (2020). https://doi.org/10.1061/(ASCE)
3. Baduge, S.K., Thilakarathna, S., Perera, J.S., Arashpour, M.,
Sharaﬁ, P., Teodosio, B., Shringi, A., Mendis, P.: Artiﬁcial intelli-
gence and smart vision for building and construction 40: Machine
and deep learning methods and applications. Autom. Constr. 141,
104440 (2022). https://doi.org/10.1016/j.autcon.2022.104440
4. Yuan, Q., Shen, H., Li, T., Li, Z., Li, S., Jiang, Y., Xu, H., Tan,
W., Yang, Q., Wang, J., Gao, J., Zhang, L.: Deep learning in envi-
ronmental remote sensing: achievements and challenges. Remote

Sens. Environ. 241, 111716 (2020). https://doi.org/10.1016/j.rse.
2020.111716
5. Mohan,A.,Singh,A.K.,Kumar,B.,Dwivedi,R.:Reviewonremote
sensing methods for landslide detection using machine and deep
learning. Trans. Emerg. Telecommun. Technol. (2021). https://doi.
org/10.1002/ett.3998
6. Sarkar, K., Shiuly, A., Dhal, K.G.: Revolutionizing concrete analy-
sis: an in-depth survey of AI-powered insights with image-centric
approaches on comprehensive quality control, advanced crack
detection and concrete property exploration. Constr. Build. Mater.
411, 134212 (2024). https://doi.org/10.1016/j.conbuildmat.2023.
134212
7. Ali, R., Chuah, J.H., Talip, M.S.A., Mokhtar, N., Shoaib, M.A.:
Structural crack detection using deep convolutional neural net-
works. Autom. Constr. 133, 103989 (2022). https://doi.org/10.
1016/j.autcon.2021.103989
8. Wang, L.: Automatic detection of concrete cracks from images
using Adam-SqueezeNet deep learning model. Frattura ed Integrità
Strutturale. 17, 289–299 (2023). https://doi.org/10.3221/IGF-
ESIS.65.19
9. Manjunatha, P., Masri, S.F., Nakano, A., Wellford, L.C.: Crack-
DenseLinkNet: a deep convolutional neural network for semantic
segmentation of cracks on concrete surface images. Struct. Health
Monit. 23, 796–817 (2024). https://doi.org/10.1177/1475921723
1173305
10. Han, X., Zheng, J., Chen, L., Chen, Q., Huang, X.: Semantic seg-
mentation model for concrete cracks based on parallel Swin-CNNs
framework. Struct. Health Monit. (2024). https://doi.org/10.1177/
14759217241228532
11. Kim, J.T., Ta, Q.B., Dang, N.L., Kim, Y.C., Kam, H.D.: Seman-
tic crack-image identiﬁcation framework for steel structures using
atrousconvolution-basedDeeplabv3+ Network.Smart Struct.Syst.
Int. J. 30, 17–34 (2022)
12. Liu, J., Zhao, Z., Lv, C., Ding, Y., Chang, H., Xie, Q.: An image
enhancement algorithm to improve road tunnel crack transfer
detection. Constr. Build. Mater. 348, 128583 (2022). https://doi.
org/10.1016/j.conbuildmat.2022.128583
13. Wang, X., Wang, T., Li, J.: Advanced crack detection and quan-
tiﬁcation strategy based on CLAHE enhanced DeepLabv3+. Eng.
Appl. Artif. Intell. 126, 106880 (2023). https://doi.org/10.1016/j.
engappai.2023.106880
14. Li, J., Lu, X., Zhang, P., Li, Q.: Intelligent detection method for
concrete dam surface cracks based on two-stage transfer learn-
ing. Water (Basel). 15, 2082 (2023). https://doi.org/10.3390/w151
12082
15. Savino, P., Tondolo, F.: Civil infrastructure defect assessment using
pixel-wise segmentation based on deep learning. J. Civ. Struct.
Health Monit. 13, 35–48 (2023). https://doi.org/10.1007/s13349-
022-00618-9
16. Liu, Y., Gao, M.: Detecting cracks in concrete structures with the
baselinemodelofthevisualcharacteristicsofimages.Comp.Aided
Civil and Infrastruct. Eng. 37, 1891–1913 (2022). https://doi.org/
10.1111/mice.12874
17. Araﬁn, P., Billah, A.M., Issa, A.: Deep learning-based concrete
defects classiﬁcation and detection using semantic segmentation.
Struct. Health Monit. 23, 383–409 (2024). https://doi.org/10.1177/
14759217231168212
18. Chen, Y., Zhu, Z., Lin, Z., Zhou, Y.: Building surface crack detec-
tion using deep learning technology. Buildings 13, 1814 (2023).
https://doi.org/10.3390/buildings13071814
19. Li, J., Tian, Y., Chen, J., Wang, H.: Rock crack recognition tech-
nology based on deep learning. Sensors. 23, 5421 (2023). https://
doi.org/10.3390/s23125421
20. Mousavi, M., Bakhshi, A.: Optimized U-shape convolutional neu-
ral network with a novel training strategy for segmentation of

123
```

## PDF Page 014

```text
339
Page 14 of 15
Signal, Image and Video Processing (2025) 19 :339

concrete cracks. Struct. Health Monit. 22, 1211–1224 (2023).
https://doi.org/10.1177/14759217221105647
21. Cha,Y.-J.,Ali,R.,Lewis,J.,Büyük¨oztürk,O.:Deeplearning-based
structural health monitoring. Autom. Constr. 161, 105328 (2024).
https://doi.org/10.1016/j.autcon.2024.105328
22. Jakubowski, J., Tomczak, K.: Deep learning metasensor for crack-
width assessment and self-healing evaluation in concrete. Constr.
Build. Mater. 422, 135768 (2024). https://doi.org/10.1016/j.conb
uildmat.2024.135768
23. Lee, H., Yoo, J.: Fast attention CNN for ﬁne-grained crack seg-
mentation. Sensors. 23, 2244 (2023). https://doi.org/10.3390/s230
42244
24. Kumar, P., Sharma, A., Kota, S.R.: Automatic multiclass instance
segmentation of concrete damage using deep learning model. IEEE
Access. 9, 90330–90345 (2021). https://doi.org/10.1109/ACCESS.
2021.3090961
25. Wang, J., Liu, Y., Nie, X., Mo, Y.L.: Deep convolutional neural net-
works for semantic segmentation of cracks. Struct. Control Health
Monit. (2022). https://doi.org/10.1002/stc.2850
26. Hou, Y., Liu, S., Cao, D., Peng, B., Liu, Z., Sun, W., Chen, N.:
A deep learning method for pavement crack identiﬁcation based
on limited ﬁeld images. IEEE Trans. Intell. Transp. Syst. 23,
22156–22165 (2022). https://doi.org/10.1109/TITS.2022.3160524
27. Liu, G., Ding, W., Shu, J., Strauss, A., Duan, Y.: Two-stream
boundary-aware neural network for concrete crack segmentation
and quantiﬁcation. Struct. Control. Health Monit. 2023, 1–17
(2023). https://doi.org/10.1155/2023/3301106
28. Kaseko, M.S., Ritchie, S.G.: A neural network-based methodology
for pavement crack detection and classiﬁcation. Transp Res Part C
Emerg Technol. 1, 275–291 (1993). https://doi.org/10.1016/0968-
090X(93)90002-W
29. Li, G., Zhao, X., Du, K., Ru, F., Zhang, Y.: Recognition and eval-
uation of bridge cracks with modiﬁed active contour model and
greedy search-based support vector machine. Autom. Constr. 78,
51–61 (2017). https://doi.org/10.1016/j.autcon.2017.01.019
30. Fan, C.: Detection of multidamage to reinforced concrete using
support vector machine-based clustering from digital images.
Struct. Control Health Monit. (2021). https://doi.org/10.1002/stc.
2841
31. Hoang, N.-D., Nguyen, Q.-L., Tien Bui, D.: Image processing-
based classiﬁcation of asphalt pavement cracks using support
vector machine optimized by artiﬁcial bee colony. J. Comput.
Civil Eng. (2018). https://doi.org/10.1061/(ASCE)CP.1943-5487.
0000781
32. Li,S.,Zhao,X.:Image-basedconcretecrackdetectionusingconvo-
lutional neural network and exhaustive search technique. Adv. Civil
Eng. 2019, 1–12 (2019). https://doi.org/10.1155/2019/6520620
33. Kim, J.J., Kim, A.-R., Lee, S.-W.: Artiﬁcial neural network-based
automated crack detection and analysis for the inspection of con-
crete structures. Appl. Sci. 10, 8105 (2020). https://doi.org/10.
3390/app10228105
34. Dorafshan, S., Thomas, R.J., Maguire, M.: Comparison of deep
convolutional neural networks and edge detectors for image-based
crack detection in concrete. Constr. Build. Mater. 186, 1031–1045
(2018). https://doi.org/10.1016/j.conbuildmat.2018.08.011
35. Shi, Y., Cui, L., Qi, Z., Meng, F., Chen, Z.: Automatic road
crack detection using random structured forests. IEEE Trans. Intell.
Transp. Syst. 17, 3434–3445 (2016). https://doi.org/10.1109/TITS.
2016.2552248
36. Cheng, H.D., Wang, J., Hu, Y.G., Glazier, C., Shi, X.J., Chen, X.W.:
Novel approach to pavement cracking detection based on neural
network.Transp.Res.RecordJ.Transp.Res.Board.1764,119–127
(2001). https://doi.org/10.3141/1764-13
37. Kheradmandi, N., Mehranfar, V.: A critical review and comparative
study on image segmentation-based techniques for pavement crack

123

detection. Constr. Build. Mater. 321, 126162 (2022). https://doi.
org/10.1016/j.conbuildmat.2021.126162
38. Dais, D., Bal, ˙IE., Smyrou, E., Sarhosis, V.: Automatic crack classi-
ﬁcation and segmentation on masonry surfaces using convolutional
neural networks and transfer learning. Autom. Constr. 125, 103606
(2021). https://doi.org/10.1016/j.autcon.2021.103606
39. Chen, L., Chen, W., Wang, L., Zhai, C., Hu, X., Sun, L., Tian, Y.,
Huang, X., Jiang, L.: Convolutional neural networks (CNNs)-based
multi-category damage detection and recognition of high-speed
rail (HSR) reinforced concrete (RC) bridges using test images.
Eng. Struct. 276, 115306 (2023). https://doi.org/10.1016/j.engstr
uct.2022.115306
40. Qayyum, W., Ehtisham, R., Bahrami, A., Camp, C., Mir, J., Ahmad,
A.:Assessmentofconvolutionalneuralnetworkpre-trainedmodels
for detection and orientation of cracks. Materials. 16, 826 (2023).
https://doi.org/10.3390/ma16020826
41. Zhang, L., Yang, F., Daniel Zhang, Y., Zhu, Y.J.: Road crack detec-
tion using deep convolutional neural network. In: 2016 IEEE Inter-
national Conference on Image Processing (ICIP). pp. 3708–3712.
IEEE (2016)
42. Schmugge, S.J., Rice, L., Lindberg, J., Grizziy, R., Joffey, C., Shin,
M.C.:Cracksegmentationbyleveragingmultipleframesofvarying
illumination. In: 2017 IEEE Winter Conference on Applications of
Computer Vision (WACV). pp. 1045–1053. IEEE (2017)
43. Forkan, A.R.M., Kang, Y.-B., Jayaraman, P.P., Liao, K., Kaul, R.,
Morgan, G., Ranjan, R., Sinha, S.: CorrDetector: a framework for
structural corrosion detection from drone images using ensemble
deep learning. Expert Syst. Appl. 193, 116461 (2022). https://doi.
org/10.1016/j.eswa.2021.116461
44. Xu, Z., Cheung, R.C.C.: Binary convolutional neural network
acceleration framework for rapid system prototyping. J. Syst.
Architect. 109, 101762 (2020). https://doi.org/10.1016/j.sysarc.
2020.101762
45. Gopalakrishnan, K., Khaitan, S.K., Choudhary, A., Agrawal, A.:
Deep convolutional neural networks with transfer learning for com-
puter vision-based data-driven pavement distress detection. Constr.
Build. Mater. 157, 322–330 (2017). https://doi.org/10.1016/j.conb
uildmat.2017.09.110
46. Xu, H., Su, X., Wang, Y., Cai, H., Cui, K., Chen, X.: Automatic
bridge crack detection using a convolutional neural network. Appl.
Sci. 9, 2867 (2019). https://doi.org/10.3390/app9142867
47. Schmugge, S.J., Rice, L., Nguyen, N.R., Lindberg, J., Grizzi, R.,
Joffe, C., Shin, M.C.: Detection of cracks in nuclear power plant
using spatial-temporal grouping of local patches. In: 2016 IEEE
Winter Conference on Applications of Computer Vision (WACV).
pp. 1–7. IEEE (2016)
48. Cha, Y., Choi, W., Büyüköztürk, O.: Deep learning-based crack
damage detection using convolutional neural networks. Comput.
Aided Civil Infrastr. Eng. 32, 361–378 (2017). https://doi.org/10.
1111/mice.12263
49. Kim, B., Cho, S.: Automated vision-based detection of cracks on
concrete surfaces using a deep learning technique. Sensors (Switz.)
(2018). https://doi.org/10.3390/s18103452
50. Li, N., Hou, X., Yang, X., Dong, Y.: Automation recognition of
pavement surface distress based on support vector machine. In:
2009 Second International Conference on Intelligent Networks and
Intelligent Systems. pp. 346–349. IEEE (2009)
51. Chen, K., Yadav, A., Khan, A., Meng, Y., Zhu, K.: Improved crack
detection and recognition based on convolutional neural network.
Modell. Simul. Eng. 2019, 1–8 (2019). https://doi.org/10.1155/
2019/8796743
52. Park, S., Bang, S., Kim, H., Kim, H.: Patch-based crack detection in
black box images using convolutional neural networks. J. Comput.
Civil Eng. (2019). https://doi.org/10.1061/(ASCE)CP.1943-5487.
0000831
```

## PDF Page 015

```text
Signal, Image and Video Processing (2025) 19 :339
Page 15 of 15
339

53. Cheng, J.C.P., Wang, M.: Automated detection of sewer pipe
defects in closed-circuit television images using deep learning
techniques. Autom. Constr. 95, 155–171 (2018). https://doi.org/
10.1016/j.autcon.2018.08.006
54. Maeda, H., Sekimoto, Y., Seto, T., Kashiyama, T., Omata, H.: Road
damage detection and classiﬁcation using deep neural networks
with smartphone images. Comput. Aided Civil Infrastruct. Eng.
33, 1127–1141 (2018). https://doi.org/10.1111/mice.12387
55. Li, R., Yu, J., Li, F., Yang, R., Wang, Y., Peng, Z.: Automatic bridge
crack detection using unmanned aerial vehicle and Faster R-CNN.
Constr. Build. Mater. 362, 129659 (2023). https://doi.org/10.1016/
j.conbuildmat.2022.129659
56. Yan, K., Zhang, Z.: Automated asphalt highway pavement crack
detection based on deformable single shot multi-box detector under
a complex environment. IEEE Access. 9, 150925–150938 (2021).
https://doi.org/10.1109/ACCESS.2021.3125703
57. Que, Y., Dai, Y., Ji, X., Kwan Leung, A., Chen, Z., Jiang, Z.,
Tang, Y.: Automatic classiﬁcation of asphalt pavement cracks using
a novel integrated generative adversarial networks and improved
VGG model. Eng. Struct. 277, 115406 (2023). https://doi.org/10.
1016/j.engstruct.2022.115406
58. Zhou, S., Canchila, C., Song, W.: Deep learning-based crack seg-
mentation for civil infrastructure: data types, architectures, and
benchmarked performance. Autom. Constr. 146, 104678 (2023).
https://doi.org/10.1016/j.autcon.2022.104678
59. Dong, C., Li, L., Yan, J., Zhang, Z., Pan, H., Catbas, F.N.: Pixel-
level fatigue crack segmentation in large-scale images of steel
structures using an encoder–decoder network. Sensors. 21, 4135
(2021). https://doi.org/10.3390/s21124135
60. Zhou, S., Song, W.: Concrete roadway crack segmentation using
encoder-decoder networks with range images. Autom. Constr. 120,
103403 (2020). https://doi.org/10.1016/j.autcon.2020.103403
61. Bang, S., Park, S., Kim, H., Kim, H.: Encoder–decoder network
for pixel-level road crack detection in black-box images. Comput.
Aided Civil Infrastruct. Eng. 34, 713–727 (2019). https://doi.org/
10.1111/mice.12440
62. Wang, J., Zeng, Z., Sharma, P.K., Alfarraj, O., Tolba, A., Zhang, J.,
Wang, L.: Dual-path network combining CNN and transformer for
pavement crack segmentation. Autom. Constr. 158, 105217 (2024).
https://doi.org/10.1016/j.autcon.2023.105217
63. Islam,M.M.M.,Kim,J.-M.:Vision-basedautonomouscrackdetec-
tion of concrete structures using a fully convolutional encoder–de-
coder network. Sensors. 19, 4251 (2019). https://doi.org/10.3390/
s19194251
64. Xiang, C., Guo, J., Cao, R., Deng, L.: A crack-segmentation algo-
rithm fusing transformers and convolutional neural networks for
complex detection scenarios. Autom. Constr. 152, 104894 (2023).
https://doi.org/10.1016/j.autcon.2023.104894
65. Zhang, A., Wang, K.C.P., Fei, Y., Liu, Y., Chen, C., Yang, G.,
Li, J.Q., Yang, E., Qiu, S.: Automated pixel-level pavement crack
detection on 3D asphalt surfaces with a recurrent neural network.
Comput. Aided Civil Infrastruct. Eng. 34, 213–229 (2019). https://
doi.org/10.1111/mice.12409
66. Pan, Z., Lau, S.L.H., Yang, X., Guo, N., Wang, X.: Automatic
pavement crack segmentation using a generative adversarial net-
work (GAN)-based convolutional neural network. Results Eng. 19,
101267 (2023). https://doi.org/10.1016/j.rineng.2023.101267
67. Özgenel, C.F.: Concrete crack images for classiﬁcation. Mendeley
Data. (2018). https://doi.org/10.17632/5y9wdsg2zt.2
68. Abadi, M., Agarwal, A., Barham, P., Brevdo, E.: TensorFlow:
large-scalemachinelearningonheterogeneousdistributedsystems.
arXiv preprint arXiv:1603.04467 (2016)

69. Reyad, M., Sarhan, A.M., Arafa, M.: A modiﬁed Adam algo-
rithm for deep neural network optimization. Neural Comput. Appl.
35, 17095–17112 (2023). https://doi.org/10.1007/s00521-023-08
568-z
70. Carrington, A.M., Manuel, D.G., Fieguth, P.W., Ramsay, T.,
Osmani, V., Wernly, B., Bennett, C., Hawken, S., Magwood, O.,
Sheikh, Y., McInnes, M., Holzinger, A.: Deep ROC analysis and
AUC as balanced average accuracy, for improved classiﬁer selec-
tion, audit and explanation. IEEE Trans. Pattern Anal. Mach.
Intell. 45, 329–341 (2023). https://doi.org/10.1109/TPAMI.2022.
3145392
71. Chen, D., Lu, Y., Hsu, C.-Y.: Measurement invariance investiga-
tion for performance of deep learning architectures. IEEE Access.
10, 78070–78087 (2022). https://doi.org/10.1109/ACCESS.2022.
3192468
72. Özgenel, F., Gönenç Sorguç, A.: Performance comparison of pre-
trained convolutional neural networks on crack detection in build-
ings. In: ISARC 2018—35th International Symposium on Automa-
tion and Robotics in Construction and International AEC/FM
Hackathon: The Future of Building Things. International Asso-
ciation for Automation and Robotics in Construction I.A.A.R.C)
(2018)
73. Yamane, T., Chun, P.J.: Crack detection from a concrete surface
image based on semantic segmentation using deep learning. J. Adv.
Concr. Technol. 18, 493–504 (2020). https://doi.org/10.3151/jact.
18.493
74. Silva, W.R.L.D., Lucena, D.S.D.: Concrete cracks detection based
on deep learning image classiﬁcation. Presented at the July 2 (2018)
75. Protopapadakis, E., Voulodimos, A., Doulamis, A., Doulamis, N.,
Stathaki, T.: Automatic crack detection for tunnel inspection using
deep learning and heuristic image post-processing. Appl. Intell. 49,
2793–2806 (2019). https://doi.org/10.1007/s10489-018-01396-y
76. Park, S.E., Eem, S.H., Jeon, H.: Concrete crack detection and quan-
tiﬁcation using deep learning and structured light. Constr Build
Mater. 252, 119096 (2020). https://doi.org/10.1016/j.conbuildmat.
2020.119096
77. Kim, B., Yuvaraj, N., Sri Preethaa, K.R., Arun Pandian, R.: Surface
crack detection using deep learning with shallow CNN architecture
for enhanced computation. Neural Comput. Appl. 33, 9289–9305
(2021). https://doi.org/10.1007/s00521-021-05690-8
78. Rajadurai, R.S., Kang, S.T.: Automated vision-based crack detec-
tion on concrete surfaces using deep learning. Appl. Sci. (Switz).
(2021). https://doi.org/10.3390/app11115229
79. Pu, R., Ren, G., Li, H., Jiang, W., Zhang, J., Qin, H.: Autonomous
concrete crack semantic segmentation using deep fully convolu-
tional encoder–decoder network in concrete structures inspection.
Buildings. (2022). https://doi.org/10.3390/buildings12112019
80. Kim, J.H., Lee, J.: Efﬁcient dataset collection for concrete
crack detection with spatial-adaptive data augmentation. IEEE
Access. 11, 121902–121913 (2023). https://doi.org/10.1109/AC
CESS.2023.3328243

Publisher’s Note Springer Nature remains neutral with regard to juris-
dictional claims in published maps and institutional afﬁliations.

Springer Nature or its licensor (e.g. a society or other partner) holds
exclusive rights to this article under a publishing agreement with the
author(s) or other rightsholder(s); author self-archiving of the accepted
manuscript version of this article is solely governed by the terms of such
publishing agreement and applicable law.

123
```
