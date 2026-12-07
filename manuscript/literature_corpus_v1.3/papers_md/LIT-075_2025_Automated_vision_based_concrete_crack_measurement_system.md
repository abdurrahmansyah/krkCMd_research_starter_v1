---
paper_id: "LIT-075"
original_filename: "2025 Automated vision-based concrete crack measurement system.pdf"
original_relative_path: "papers/2025 Automated vision-based concrete crack measurement system.pdf"
original_pdf_sha256: "41110e02adf59d1b356fd41dfb8bf758a77aa0618004f4fcb4569147e274eb44"
title: "Automated vision-based concrete crack measurement system"
authors: "Giulietti, Nicola and Revel, Gian Marco and Chiariotti, Paolo"
year: 2025
journal_or_conference: "Measurement"
doi: "10.1016/j.measurement.2024.115858"
pdf_page_count: 11
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
Measurement 242 (2025) 115858 

Contents lists available at ScienceDirect

Measurement

journal homepage: www.elsevier.com/locate/measurement

Automated vision-based concrete crack measurement system

Nicola Giulietti a,∗, Gian Marco Revel b, Paolo Chiariotti c

a Dipartimento di Ingegneria Industriale e dell’Informazione, Università di Pavia, Via Adolfo Ferrata 5, Pavia, 27100, Italy
b Department of Industrial Engineering and Mathematical Science, Università Politecnica delle Marche, Via Brecce Bianche 12, Ancona, 60131, Italy
c Department of Mechanical Engineering, Politecnico di Milano, Via La Masa 1, Milan, 20156, Italy

A R T I C L E
I N F O

A B S T R A C T

Maintaining and ensuring the safety of ageing infrastructures is becoming of uttermost importance. This is
particularly critical in Europe, where several infrastructures like tunnels and bridges are approaching their
end-of-life. Such a condition justifies the need for a prompt recognition of the deterioration status of these
structures as well as the identification of strategies for effective inspection and monitoring operations. This
paper focuses on cracks, and proposes a vision-based measurement system aimed at precisely and accurately
detecting cracks on concrete surfaces and measuring their geometric features. The system mainly leverages
RGB-D cameras to make the pixel to real world measurement units conversion possible (by assessing the camera
to target relative distance and pose), and exploits an image processing pipeline consisting of the following
steps: (a) an artificial intelligence-based semantic segmentation model for identifying cracks on the target
structure; (b) a ridge detection algorithm for identifying the centre line of the cracks; (c) a geometric feature
extraction algorithm to extract key metrics of the crack, like its width and length. Variance analysis of the
crack mean width measurement shows a repeatability standard deviation of 0.01 mm and a reproducibility
standard deviation of 0.02 mm, with a Type A expanded uncertainty of 0.004 mm. The system performance
is discussed in the paper referring both to lab testing activities, targeted to the assessment of its metrological
characteristics, and to a real field application, i.e. concrete inspection in a tunnel. This latter application is of
particular interests as it is targeted to demonstrate the robustness of the approach in harsh environments (i.e.,
strong presence of dust, total absence of natural light) and on surfaces whose roughness generates important
light gradients and shadows (e.g., sprayed concrete).

Keywords:
Vision-based measurement system
Concrete crack measurement
Concrete crack detection
Surface crack geometric feature extraction
Uncertainty analysis

1. Introduction

To ensure the safety of users, transport infrastructures require effi-
cient and preventive maintenance. Due to the ageing and approaching
end of life of many European infrastructures, European countries are
forced to devote significant resources to maintain their functionality
throughout their lifetime [1]. There is an urgent need to develop
faster and more reliable monitoring and inspection methods in or-
der to prevent potential hazardous situations caused by the state of
the infrastructure. The appearance of cracks on concrete surfaces,
despite normal, given the nature of concrete, is often considered an
early sign of structural deterioration. Therefore, it becomes crucial to
identify and monitor the geometric characteristics of cracks, such as
their width and length, over time [2]. The maximum allowed crack
width in concrete structures depends on various factors, such as the
concrete exposure class, load combination, and others. The EN 1992-1-
1:2005 [3,4] addresses the maximum allowed crack width according
to these factors. However, the value of this maximum crack width

∗Corresponding author.

E-mail address: nicola.giulietti@unipv.it (N. Giulietti).

differs on a country-by-country basis (that is why National Annexes
report these values). Despite this variability, a target value of 0.3 mm
is commonly recognized as a threshold value for labelling the crack
as one to be monitored. This strict limitation requires the use of mea-
surement systems that guarantee high precision and accuracy in their
metrological performance. A considerable measurement-related uncer-
tainty would lead to an incorrect categorization of the crack status,
which is unacceptable. Optical triangulation is an approach commonly
discussed in the literature to measure crack status. In this method, a
laser line is projected onto a target surface while a camera records the
light scattered from the surface at a known angle. Many studies have
investigated surface crack detection using laser triangulation, which
has been successfully implemented on a variety of surfaces such as
concrete, asphalt and chip seal pavements. Using high-speed cameras,
laser line projectors and 3D reconstruction algorithms, this method can
accurately identify the crack profile with proper precision and accu-
racy [5]. Although laser triangulation is a well-established technique,

https://doi.org/10.1016/j.measurement.2024.115858
Received 23 May 2024; Received in revised form 25 September 2024; Accepted 30 September 2024

Available online 5 October 2024 
0263-2241/© 2024 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license ( http://creativecommons.org/licenses/by/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 002

```text
N. Giulietti et al.

it can be difficult to use in those applications where the target is not
easily accessible, such as bridge pylons, offshore structures, inaccessible
building surfaces and all those scenarios where it is not possible to bring
all the necessary equipment to the inspection site. The main inspection
methods currently adopted and accepted by the standards are based on
visual inspection and labelling, followed by dimensional measurements
by rulers [6]. This is a time-consuming and cumbersome activity,
prone to errors and lacking in objectivity. In fact, the results depend
strongly on the experience and expertise of the operator performing the
inspection. To overcome these challenges, several automated concrete
crack assessment techniques based on Artificial Intelligence (AI) and
analytical Computer Vision (CV) approaches have been presented in
recent years. However, most of the proposed approaches are limited
to crack identification and not to the measurement of its geometric
characteristics, i.e. length, average width and maximum width [7–14].
Canon Inc. recently introduced an application to detect and classify
cracks depending on their width [15], but no details on the metrolog-
ical performance of their system is provided. An interesting review on
image-based solutions for crack detection and quantification has been
recently proposed by Deng et al. [16]. Their paper clearly demonstrates
the increased focus on crack quantification methodologies with respect
to previous years, where the target was the sole crack identifica-
tion [17]. Indeed, crack quantification (i.e. the maximum width and
extension length) is of uttermost importance. This concept is widely
discussed in the UNI EN 1992-1-1:2005 standard and it is presented as
a fundamental parameter for assessing the health status of the structure
under inspection, given also the correlation characterizing crack width
with fatigues levels acting on the structure [18]

As a further disadvantage of current procedures, it must be remem-
bered that almost all available techniques do not measure the crack
width perpendicular to the crack centre-line. This could introduce non-
negligible errors in the case of cracks characterized by large curvature.
Additionally, if these techniques are utilized, they typically operate on
binary images, losing the ability to perform sub-pixel measurements
utilizing grey scale scales. This limitation consequently restricts the
resolution of the system to that of the sensor, potentially impacting the
accuracy and detail of crack quantification [19]. The task of detecting
curvilinear structures in image processing is generally addressed by
exploiting two main image filtering approaches: edge detection and
ridge detection. Although they appear similar at first glance, they
involve important differences that preclude the use of one approach
over the other in certain applications. An edge filter is typically a first
derivative operator, which measures the speed at which the level of
light intensity changes across the entire image. On the one hand, these
filters (e.g. Sobel, Canny, Roberts, etc. [20]) detect the boundaries
between areas with high and low light intensity values well; on the
other hand, the output generates a double line, one for each side of
the line. In contrast, ridge detection algorithms detect thin lines that
are darker or brighter than neighbouring pixels and work as second
derivative operators. This characteristic has made ridge detectors very
suitable not only for locating curved features in images, but also for
evaluating their geometric characteristics, as they identify the posi-
tion of the centre of the line with high accuracy. For these reasons,
ridge detection algorithms outperform edge detection solutions when
dealing with the problem of measuring the geometric characteristics
of cracks on concrete surfaces. However, when the target surface is
characterized by the presence of other curvilinear elements besides
cracks (e.g. objects, scratches on the wall...), ridge detection algorithms
may fail to correctly detect the position and geometric characteristics
of cracks if the cracks themselves are not properly isolated in the scene.
It is therefore necessary to find an approach to isolate in the acquired
image the areas of the surface that contain the crack, so that the ridge-
detection algorithms can work more smoothly. The well-known Steger’s
line detector is an established ridge detection algorithm that can locate,
connect and measure geometrical features of lines (e.g., width, length,
normal and tangential vectors along the line evolution) [21,22]. This

Measurement 242 (2025) 115858 

algorithm has been widely used in several application contexts since
1998. However, despite its wide use, it still embeds some limitations.
Indeed, this algorithm requires an accurate choice of its input parame-
ters: the 𝜎value, i.e., the size of the Gaussian convolution kernel filter,
which depends on the order of magnitude of the target curvilinear
feature, and line contrast ℎ. Giulietti et al. [23] proposed a strategy that
overcomes these limitations through an automatic parameter selection
strategy, effectively making the algorithm useable in measurement
applications involving curvilinear features (e.g. cracks on surfaces).
Through an iterative algorithm, it is then possible to identify the value
of the 𝜎parameter without requiring prior knowledge of the curvilinear
feature to be identified and measured. The developed strategy was
tested on images of real curvilinear structures with thicknesses ranging
from 0.1 mm to 2.5 mm obtaining an absolute mean error of 0.015 mm
in the line mean width calculation. The developed method was further
validated on surface cracks obtaining a type A expanded uncertainty
of 0.0038 mm (coverage factor k = 2) over 100 repeated tests on the
same crack. The approach used, although achieving promising results
from a metrological point of view, only works in contexts where it
is easy to obtain the value of the contrast ℎof the line against the
background. The contrast of the curvilinear feature under consideration
can be obtained, as proposed in the mentioned work, by studying the
image histogram in a ROI (Region of Interest) comprising only the
curvilinear structure and its surrounding background. In the field of
crack measurement on concrete surfaces, however, this is not always
possible. In fact, the operator carrying out the measurement is not
always able to isolate the crack from the rest of the scene. In real
operating conditions, with varying scenarios, disturbing elements are
always present in the image, thus making the use of histogram-based
techniques for crack-to-background contrast assessment highly difficult.
In this context, the aim of the present work is to overcome all the
limitations seen so far by realizing a complete measurement system
for measuring cracks on concrete surfaces. The present work aims
to overcome the problems previously described by proposing a new
robust and automatic measurement system based on the acquisition of
a single RGB-D image, capable of localizing cracks on concrete surfaces
and measuring their geometric characteristics in full compliance with
the constraints imposed by the UNI EN 1992-1-1:2005 standard. Deep
Learning (DL) techniques are exploited to automatically perform a
binary semantic segmentation of the crack, leading to the application
of the ridge measurement algorithm to that ROI in a way that speeds
up its use, avoids the measurement of artefacts or noise elements,
and automatically calculates the required parameters (i.e., contrast and
thickness), taking advantage of the preliminary results obtained in [23].

The pixel to real world measurement units conversion is performed
by exploiting a single RGB-D image, which makes it possible to con-
tinuously assess the camera to target relative distance and pose (hence
correcting perspective distortion). The proposed measurement method
was deployed on a commercial device (i.e., an Intel RealSense [24])
and a graphical user interface was specifically developed as an Android
application to ease operators in operating the system. As the main
target of the activity was also the metrological characterization of
the system, Gauge Repeatability and Reproducibility as well as two-
way ANOVA analyses were performed. The results were compared
with those provided by a laser triangulation device of higher nomi-
nal accuracy. To finally demonstrate the robustness of the system in
operational conditions, the whole solution was tested in an inspection
campaign in a coal mine tunnel in the north of Spain. The paper is
organized as follows. Section 2 presents the measurement system, while
Section 3 discusses the main results achieved in an experimental testing
campaign and presents the measurement system analysis.

2. Material and methods

2.1. Vision-based measurement system

The Intel RealSense D435i depth camera, which is widely used in
applications such as robotics or augmented and virtual reality [24,25],

2 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 002. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 003

```text
N. Giulietti et al.

Fig. 1. Camera to target relative pose. Pitch and Yaw angles are indicated with respect
to camera optical axis (dashed line).

is exploited as core device for the measurement system developed due
to its portability and easy integration with embedded systems. The
Intel RealSense D435i is composed of a camera with an RGB sensor
(1920 × 1080 pixel), two monochrome sensors (1280 × 720 pixel)
and an Infra-Red (IR) projector for extracting depth map via Active IR
Stereo technology. The RGB module is equipped with a lens ensuring a
69◦×42◦(±3◦) Angular Field of View (AFOV). Through Active IR Stereo
technology, after proper calibration with a custom calibration target
provided by Intel, a calibrated depth layer (1280 × 720 pixel) can be
obtained. Each single pixel value in the depth-working mode represents
the distance in millimetres between that pixel and re-projected real-
world surface with a depth accuracy less than 2% in the range of
0.1–2 m. With a proper internal algorithm, the RGB and Depth layers
are matched, resulting in an RGB-D image. The Depth layer can then be
used to perform the pixel-to-mm conversion in the RGB image and to
verify the relative pose of the camera with respect to the target surface
(e.g., verify parallelism between sensor surface and target surface and
correct for perspective distortions) (Fig. 1). In principle, the RGD-B
camera can be replaced by a single 2D camera, if fiduciary targets of
known dimensions are attached to the target. However, this topic is not
covered in the present paper, as the use of RGB-D camera guarantees
more flexibility (e.g., use with remotely operated systems like drones)
because no fiduciary targets are to be used.

2.2. AI-based crack binary semantic segmentation

As mentioned in Section 1, the Steger’s ridge detection algorithm
optimization method proposed by Giulietti et al. in [23] is exploited to
identify the crack on the input image and assess its width in each iden-
tified line point. The algorithm is based a second derivative operator-
based ridge detector able to locate, link, and measure the geometrical
features of curvilinear structures. Particularly, the line width is calcu-
lated with sub-pixel accuracy and perpendicularly with respect to its
centre-line [21]. The Steger’s algorithm does not distinguish between
lines of different types in an image as elements of similar shape and
contrasts are labelled as lines. Consequently, the algorithm cannot dis-
tinguish cracks from other line-looking features, like sketches, surface
textures (e.g. marble) elements of similar shape and contrast in the
image. To overcome this problem, a pre-processing step exploiting a
DL-based binary semantic segmentation technique was used to isolate
the cracks framed in the input image. Semantic segmentation of cracks
in the image was obtained by a neural network-based model that
receives as input the acquired RGB image and returns as output a binary
image where a value of 1 is assigned to the pixels belonging to the
crack, and 0 to everything else.

Measurement 242 (2025) 115858 

The seminal literature reports several Deep Learning architectures
targeted also to binary semantic segmentation applications. Among
them, the Unet++ [26], DeepLabV3+ [27], MAnet [28] and PAN [29]
proved to be very effective. These types of architecture consist mainly
of two distinct parts. In the first part, an input image is encoded through
a Convolutional Neural Network (CNN) architecture (i.e. contraction
path), which constitutes the backbone of the model and can consists
of different designs; at this stage, spatial information is reduced and
image feature information is increased. Next comes an expansion path,
where an up-sampling (decoding) is performed to obtain an output
segmentation mask [30]. These architectures are proven to be effec-
tive in semantic segmentation in numerous fields of application [31],
but specifically has been successfully used in the binary semantic
segmentation of concrete cracks by Lin et al. in [32]. The Bayesian
optimization approach described in [33] was adopted to select the
best model backbone and hyper-parameters that minimizes the target
loss function. This technique has already been used extensively and
successfully for tuning hyperparameters in complex problems [34,35].
The Dice loss is typically used in CV application where it is necessary
to calculate the similarity between two images and it is largely used as
metric to evaluate binary semantic segmentation results. Let 𝑦and 𝑝be
the ground truth (e.g., manually labelled mask) and predicted mask,
respectively. The Dice loss is given by Eq. (1), wherein the constant
term 1 is added to ensure that the function works well even if 𝑦and 𝑝
are both null. In this specific case of binary segmentation problem, 𝑝∈
{0, 1} and 𝑦∈{0, 1}. While the denominator is the sum of total crack
pixels and always grow as the crack grow, the numerator increments
its value only when the prediction and the ground truth match.

𝐷𝑖𝑐𝑒𝐿𝑜𝑠𝑠(𝑦, 𝑝) = 1 −2𝑦𝑝+ 1

𝑦+ 𝑝+ 1
(1)

The Focal Loss derives from the Binary Cross Entropy Loss function
and its purpose is to increase the contribution and focus the model on
hard example, i.e., finding pixels belonging to crack regions, and down-
weight the contribution of easy examples, i.e., find no-crack pixels [36].
The Focal Loss in then defined by Eq. (2), where 𝛾= 2 and 𝛼= 1 for
training [37].

𝐹𝑜𝑐𝑎𝑙𝐿𝑜𝑠𝑠(𝑦, 𝑝) = −(𝛼⋅𝑦⋅𝑝𝛾𝑙𝑜𝑔(1 −𝑝) + 𝛼(1 −𝑦)(1 −𝑝)𝛾𝑙𝑜𝑔(𝑝))
(2)

Focal and Dice Loss can be summed in order to take the advantages
of both techniques [38], in this way is possible to train the model
to the hard-negative examples instead of overlooking that class and
getting an arbitrarily high accuracy. Since the data-imbalanced nature
of this binary segmentation problem (e.g., pixels belonging to the crack
represent on average 0.004% of the total pixels in the image in the
proposed dataset) the Dice Focal Loss (DFL) is chosen for training
the model, obtained by the weighted sum of the Focal loss and Dice
loss [37]. The Jaccard Index, also know as Intersection Over Union
(IOU), and the Dice Coefficient, also known as F1-score, were used
as metric for segmentation model evaluation. Both metrics range from
0 (no overlap) to 1 (perfect overlap). The F1-score typically gauges
performance as an average, whereas the IOU score assesses the model
based on its worst-case performance. [38].

The cost function to be minimized is given by Eq. (3), where 𝑥is the
input image and 𝑦is the binary mask (e.g., manually labelled ground
truth) and DFL is the Dice loss summed with Focal loss function.

𝐷𝐹𝐿= 𝐷𝐹𝐿(𝑥, 𝑦, 𝑏𝑠, 𝑜, 𝑙𝑟, 𝑏𝑏, 𝑎)
(3)

The input parameters of the function (3) that were made to vary in such
a way as to minimize the DFL loss function were:

• Batch size 𝑏𝑠, that defines the number of training images that will
be propagated through the network at the same time. The batch
size was varied between 2 and 16.
• Optimizer 𝑜, that defines the algorithm exploited to decrease the
DF loss function modifying weights of the architecture during
training phase. The optimizer were chosen among SGD, Adam,
RMSprop, Adadelta, and Adagrad [39].

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
N. Giulietti et al.

Fig. 2. Workflow for measuring crack geometrical features on concrete.

• Learning rate 𝑙𝑟, that defines how severe the model will change
weights values in response to the estimated DFL validation loss
each time the model weights are updated by the optimizer. The
learning rate was varied between 0.0001 and 0.1.
• Backbone
𝑏𝑏,
that
can
be
selected
among
efficientnet-b7,
efficientnet-b6, efficientnet-b5, inceptionv4, vgg19, vgg16 and
mobilenet.
• Architecture 𝑎, that can be selected among Unet++, DeepLabV3+,
MAnet and PAN.

Finally, data augmentation techniques (horizontal and vertical flip,
random shift, random rotation, Gaussian noise and perspective transfor-
mation, just to mention some ...) were used in order to increase training
performances [40]. Data augmentation serves as a solution for the issue
of limited data availability by enhancing the size and quality of training
datasets, thus preventing overfitting. Overfitting occurs when a net-
work produces predictions that closely match or precisely fit a specific
dataset, thereby potentially failing to make accurate predictions beyond
the training dataset [41]. Extensive evidence supports the notion that
effective data augmentation can significantly enhance performance in
classification and semantic segmentation tasks [42].

2.3. Crack measuring workflow

The workflow for measuring concrete crack geometrical features
is shown in Fig. 2 and can be described as follows. The operator
approaches the target surface and the camera start streaming RGB-
D data (a). Each depth frame acquired is used for estimating the 𝛼𝑥
(i.e., yaw) and 𝛼𝑦angles (i.e., pitch) characterizing the camera-to-
target relative pose. If one of them is higher than a target user-defined
angular threshold 𝛼𝑇, the frame is rejected and the camera continue
the streaming loop until an RGB-D frame with yaw 𝛼𝑥and pitch 𝛼𝑦
angles lower than target angular threshold is acquired. To do this, the
operator performing the measurement is aided by a graphical feedback
indicating the current angle of misalignment on the screen through a
dedicated graphic user interface (b). The RGB-D frame is stored (Fig. 3-
a) and the area containing the crack is identified exploiting the trained
binary segmentation model (c) (Fig. 3-b). Obtaining the binary crack
mask offers two types of advantages. Firstly, it allows the minimum
region of the image framing the crack to be identified (Fig. 3-c).
Secondly, it makes it possible to isolate the grey scale intensity values
of the pixels belonging to the crack (Fig. 3-d). In this way, it will be easy
to identify two distinct peaks in the corresponding intensity histogram
(Fig. 4-a): on the left the one representing the grey scale intensity of the
ℎ𝑐crack, and on the right the one representing the grey scale intensity
of the surface immediately surrounding the crack ℎ𝑏. The crack contrast

Measurement 242 (2025) 115858 

will be obtained by the difference between these two values Eq. (4). As
already pointed out, the number of pixels belonging to the crack in
an image constitutes only a small percentage of the total pixels of an
image, making it impossible to identify the grey scale intensity of the
crack within the image for the purpose of contrast calculation (Fig. 4-b).

ℎ= ℎ𝑏−ℎ𝑐
(4)

Once the crack contrast ℎhas been obtained, the 𝜎value must be
calculated in order to apply the ridge detector. This is done by applying
the iterative Steger optimization process developed in [23] obtaining
as output the optimal 𝜎value (d). The algorithm will be applied on
the portion of the image belonging to the crack (Fig. 3-c). This will
make the calculation much faster and reduce the possibility of finding
disturbing curvilinear elements with similar contrast and thickness
within the image. In addition, all lines identified in the iterative process
outside the binary mask (Fig. 3-d) are automatically discarded. Once 𝜎
and ℎare computed, the ridge detector algorithm can be then applied
to the obtained image to extract geometrical features of the target
concrete crack (e).

3. Results and discussion

This Section is organized as follows. The first part shows the results
obtained in training an AI-based model for enabling the binary semantic
segmentation of cracks on concrete surfaces. In the second part the
metrological analysis on the whole solution (i.e., crack recognition,
ridge detection for crack isolation and geometric feature assessment)
will be carried out in a context of real and uncontrolled environment.
The metrological performance of the proposed measurement system in
a real demonstrator is assessed in terms of precision and accuracy.

3.1. AI-based crack binary semantic segmentation model training

The training dataset consisted of a total of 5000 images of surface
cracks taken in different scenarios, with different cameras and by differ-
ent operators. The diversity in scenarios, cameras, and operators were
intentionally introduced to ensure the robustness and generalizability
of the model across various real-world conditions, reducing the likeli-
hood of over-fitting to specific environments or equipment. The cracks
in each acquired image were manually segmented by five different
operators in order to provide the model with a set of 5000 binary
masks to be used as ground truth during training. The use of multiple
operators prevents the model from over-fitting to the behaviour of
a single operator in crack segmentation. The resulting dataset was
randomly divided into training, validation and test datasets according
to the scheme 8:1:1, so that there were 4000 images in the training
set, 500 images in the validation set and 500 images in the test set.
The training dataset is used to train the model, while the validation
dataset is used to impartially evaluate the model’s performance on the
training data and adjust its weights accordingly. The test dataset, on
the other hand, serves as an unbiased benchmark to assess how well
the final model fits the training dataset. As previously described in
Section 2, the architecture, the backbone and hyper-parameters for
model training were selected through a Bayesian optimization approach
in order to minimize the DFL function. The model was trained on
a Ubuntu 22.04 desktop equipped with 11th Gen Intel(R) Core(TM)
i7-11700 @ 2.50 GHz and 2 NVIDIA GPU RTX 3090 (i.e., total of
48 GB GPU memory) and Python 3.10, PyTorch (PT) 2.3.1 and CUDA
12.1. The trained model achieved an IOU and F1-scores of 0.999 using
DeepLabV3+ as architecture, efficientnet-b7 as backbone, learning rate
of 0.0001, Adam as optimizer and batch size = 4. The model achieves
a standard deviation of IOU and F1-scores less than 0.001 [43] if
cross-validated by k-fold approach (5 folds). To test the generaliza-
tion capabilities of the trained model, it was further tested on two
publicly accessible datasets used in the literature CRACK500 [44] and

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
N. Giulietti et al.

Measurement 242 (2025) 115858 

Fig. 3. (a) Acquired RGB image; (b) crack binary semantic segmentation on the original image. (c) The line detection algorithm is then applied to the smallest image region
comprising the entire crack detected. (d) The line contrast ℎvalue is calculated automatically by studying the histogram of only the pixels around the crack.

Fig. 4. (a) Histogram of pixels belonging to the crack; (b) histogram of the entire image.

DeepCrack [45], obtaining an F1-score of 0.994 and 0.985 respectively,
proving to be competitive with the results found in the literature [46].
These datasets were chosen given their public availability and the
variety of the images contained in terms of target surface, illumination
conditions, extra features that can be confused with cracks (e.g., marble
veins) etc. Examples of the trained crack binary segmentation model
inference results on newly framed image are shown in Fig. 5.

3.2. Measurement system analysis

A crossed Gauge Repeatability and Reproducibility (R&R) study [47]
was performed by asking 3 different operators to measure, 10 times
each, 3 different target cracks on concrete surface (Fig. 6) (i.e., 90 total
measurement), following the crack measuring workflow explained in
Section 2.3. In order to evaluate the effect of 𝛼𝑦(yaw) and 𝛼𝑥(pitch)
angles in terms of repeatability and reproducibility, the R&R study was
repeated six times using different angular thresholds 𝛼𝑇(equal for pitch
and yaw angles) of 5◦, 10◦, 15◦, 20◦, 25◦and 30◦. As explained in 2.3,
the imposition of an 𝛼𝑇ensures that the camera-to-target relative pose
lies within proper acceptability ranges ensuring pseudo-parallelism
between the camera and the plane containing the crack. A two-way
ANOVA [48] analysis was performed on the collected data in the six

different angular scenarios to examine the effect of operator, crack type
and angular threshold. Results are reported in Tables 1 and 2.

The results show there is a significant interaction between the target
crack (i.e., Crack ID) and the operator (i.e., 𝑝< 0.05, considering sig-
nificance threshold level of 0.05), the null hypothesis can be rejected,
and the test is statistically significant considering all angular scenarios.
The Type A uncertainty associated to the measurements is estimated to
be 0.002 mm. If a coverage factor 𝑘= 2 is considered, an expanded
uncertainty value of 0.004 mm can be identified. These results align
closely with those obtained in [23] in terms of Type A expanded uncer-
tainty, where a significantly more advanced image acquisition system
with professional optics (i.e., CMOS RGB image sensor 6000 × 4000
pixel vs CMOS RGB image sensor 1920 × 1080 pixel) was used. This
similarity is likely due to the controlled alignment of the surfaces,
which compensates for the disparities in image acquisition systems.
The Variance analysis shows that the repeatability standard deviation is
quite small (0.01 mm) if compared with the reproducibility (0.02 mm)
where 𝛼𝑇= 5◦. As shown in Fig. 7 this difference grows as 𝛼𝑇increases.
Indeed, by increasing the 𝛼𝑇value, the standard deviation associated
to the reproducibility increases as well. As shown in Fig. 8, the percent
contribution of Variance associated to the Total Gauge R&R is less than
1% where 𝛼𝑇
= 5◦. Increasing 𝛼𝑇, the contribution % of Variance

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Measurement 242 (2025) 115858 

N. Giulietti et al.

Fig. 5. Results of the trained model’s inference on new framed images (i.e., not belonging to the original dataset). On the left is the input image; on the right is the output binary
mask.

Fig. 6. Concrete crack targets (Crack ID1, ID2, ID3) chosen for the repeatability and reproducibility test.

6 
```

## PDF Page 007

```text
N. Giulietti et al.

Table 1
ANOVA Tables for angular thresholds 𝛼𝑇of 5◦, 10◦, 15◦. Results expressed in mm.

ANOVA TABLE 𝛼𝑇= 5◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
654.103
0.000
Total Gauge R&R
0.02
Operator
2
4.274
0.102
Repeatability
0.01
Interaction
4
20.523
0.000
Reproducibility
0.02
Repeatability
81
Operator
0.01
Total
89
Interaction
0.01
Part to Part
0.16
Total Variation
0.16

ANOVA TABLE 𝛼𝑇= 10◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
799.031
0.000
Total Gauge R&R
0.02
Operator
2
7.743
0.042
Repeatability
0.01
Interaction
4
26.053
0.000
Reproducibility
0.02
Repeatability
81
Operator
0.02
Total
89
Interaction
0.01
Part to Part
0.18
Total Variation
0.18

ANOVA TABLE 𝛼𝑇= 15◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
122.811
0.000
Total Gauge R&R
0.03
Operator
2
2.119
0.236
Repeatability
0.01
Interaction
4
36.601
0.000
Reproducibility
0.03
Repeatability
81
Operator
0.01
Total
89
Interaction
0.02
Part to Part
0.15
Total Variation
0.15

Table 2
ANOVA Tables for angular thresholds 𝛼𝑇of 20◦, 25◦and 30◦. Results expressed in mm.

ANOVA TABLE 𝛼𝑇= 20◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
46.354
0.002
Total Gauge R&R
0.05
Operator
2
2.983
0.161
Repeatability
0.02
Interaction
4
64.894
0.000
Reproducibility
0.05
Repeatability
81
Operator
0.03
Total
89
Interaction
0.04
Part to Part
0.16
Total Variation
0.17

ANOVA TABLE 𝛼𝑇= 25◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
93.356
0.000
Total Gauge R&R
0.04
Operator
2
2.367
0.210
Repeatability
0.02
Interaction
4
14.077
0.000
Reproducibility
0.03
Repeatability
81
Operator
0.02
Total
89
Interaction
0.03
Part to Part
0.15
Total Variation
0.16

ANOVA TABLE 𝛼𝑇= 30◦

Source
DoF
f ratio
p value
Source
SD [mm]
Crack ID
2
28.075
0.004
Total Gauge R&R
0.06
Operator
2
1.571
0.314
Repeatability
0.02
Interaction
4
70.439
0.000
Reproducibility
0.05
Repeatability
81
Operator
0.02
Total
89
Interaction
0.05
Part to Part
0.15
Total Variation
0.16

associated to the Total Gauge R&R increases significantly. According
to the acceptance criteria reported in [47], the scenario with 𝛼𝑇= 5◦

is the only that can be considered acceptable. These results underline
the importance of assessing the parallelism between sensor and target
surface plane.

The precision of the measurement system was evaluated using
Gauge R&R studies, while the accuracy was assessed by performing
comparative measurements with a 2D laser profile scanner (Wenglor
MLSL132). The laser profile scanner has a minimum lateral resolution
of 33 μm, which is achieved at the shortest working distance from the

Measurement 242 (2025) 115858 

Fig. 7. Repeatability and reproducibility standard deviation over yaw/pitch angle.

Fig. 8. Total Gauge R&R % Contribution of Variance over yaw/pitch angle.

target to the device, i.e., 65 mm. As illustrated in Fig. 9, the laser profile
scanner (7) was mounted on an electronically controlled micro-stage
positioning system (6) that was placed on a tripod (5). The laser scanner
was connected to a laptop (1), and data were streamed using the GigE
Vision standard (4). The micro-stage system was remotely operated
by its serial controller (2), which was connected to the laptop via a
serial cable (3). A LabVIEW Virtual Instrument (VI) was specifically
developed to control the micro-stage positioning system.

The measurement was performed at the minimum working distance
(i.e., 65 mm) to achieve the smallest lateral resolution. Measurements
were conducted on ‘‘Crack ID 3’’ of Fig. 6, with the 2D laser profile
scanner moving vertically along the entire length of the crack. The step
size of the micro-stage in this direction was set to 0.1 mm, with the laser
line oriented perpendicularly to the movement direction of the micro-
stage. The micro-stage was halted after each vertical step to ensure that
data were acquired in a vibration-free condition (i.e., after damped free
vibrations had subsided). Finally, the crack width for all the acquired
laser line profiles was calculated using the same approach proposed
in [49].

Fig. 10 shows the crack width values measured by the two instru-
ments and the portion of the crack inspected. Note that the image is
rotated 90 degrees and the different travel locations of the laser profile

7 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| ANOVA TABLE 𝛼 = 5◦<br>𝑇 |  |  |  |
| --- | --- | --- | --- |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 654.103 | 0.000 | Total Gauge R&amp;R | 0.02 |
| Operator 2 4.274 | 0.102 | Repeatability | 0.01 |
| Interaction 4 20.523 | 0.000 | Reproducibility | 0.02 |
| Repeatability 81 |  | Operator | 0.01 |
| Total 89 |  | Interaction | 0.01 |
|  |  | Part to Part | 0.16 |
|  |  | Total Variation | 0.16 |
| ANOVA TABLE 𝛼 = 10◦<br>𝑇 |  |  |  |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 799.031 | 0.000 | Total Gauge R&amp;R | 0.02 |
| Operator 2 7.743 | 0.042 | Repeatability | 0.01 |
| Interaction 4 26.053 | 0.000 | Reproducibility | 0.02 |
| Repeatability 81 |  | Operator | 0.02 |
| Total 89 |  | Interaction | 0.01 |
|  |  | Part to Part | 0.18 |
|  |  | Total Variation | 0.18 |
| ANOVA TABLE 𝛼 = 15◦<br>𝑇 |  |  |  |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 122.811 | 0.000 | Total Gauge R&amp;R | 0.03 |
| Operator 2 2.119 | 0.236 | Repeatability | 0.01 |
| Interaction 4 36.601 | 0.000 | Reproducibility | 0.03 |
| Repeatability 81 |  | Operator | 0.01 |
| Total 89 |  | Interaction | 0.02 |
|  |  | Part to Part | 0.15 |
|  |  | Total Variation | 0.15 |

### Detected grid for Table 2

| ANOVA TABLE 𝛼 = 20◦<br>𝑇 |  |  |  |
| --- | --- | --- | --- |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 46.354 | 0.002 | Total Gauge R&amp;R | 0.05 |
| Operator 2 2.983 | 0.161 | Repeatability | 0.02 |
| Interaction 4 64.894 | 0.000 | Reproducibility | 0.05 |
| Repeatability 81 |  | Operator | 0.03 |
| Total 89 |  | Interaction | 0.04 |
|  |  | Part to Part | 0.16 |
|  |  | Total Variation | 0.17 |
| ANOVA TABLE 𝛼 = 25◦<br>𝑇 |  |  |  |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 93.356 | 0.000 | Total Gauge R&amp;R | 0.04 |
| Operator 2 2.367 | 0.210 | Repeatability | 0.02 |
| Interaction 4 14.077 | 0.000 | Reproducibility | 0.03 |
| Repeatability 81 |  | Operator | 0.02 |
| Total 89 |  | Interaction | 0.03 |
|  |  | Part to Part | 0.15 |
|  |  | Total Variation | 0.16 |
| ANOVA TABLE 𝛼 = 30◦<br>𝑇 |  |  |  |
| Source DoF f ratio | p value | Source | SD [mm] |
| Crack ID 2 28.075 | 0.004 | Total Gauge R&amp;R | 0.06 |
| Operator 2 1.571 | 0.314 | Repeatability | 0.02 |
| Interaction 4 70.439 | 0.000 | Reproducibility | 0.05 |
| Repeatability 81 |  | Operator | 0.02 |
| Total 89 |  | Interaction | 0.05 |
|  |  | Part to Part | 0.15 |
|  |  | Total Variation | 0.16 |

## PDF Page 008

```text
N. Giulietti et al.

Measurement 242 (2025) 115858 

Fig. 9. Measurement setup of the laser profile scanner-based crack width assessment system.

Fig. 10. Crack measured with laser profile scanner and proposed method in the crack portion shown.

scanner are converted to pixels for easing the comparison between the
two systems. The crack measurements match quite well, with the ex-
ception of the first section (from 0 to about 300 pixels), where the laser
profile scanner tends to overestimate the crack’s width. Indeed, this
issue is a direct consequence of the operating conditions of this device.
Indeed, the laser profile scanner can extract geometrical features only
on the profile reconstructed from the laser line impinging on the target
object. Therefore, a misalignment between the normal to the crack
centre-line and the laser line, i.e. the 𝜙in Fig. 11, can highly impact the
final crack width, whose value is increased, with respect to the actual
one, by a factor of 1∕𝑠𝑖𝑛(𝜙) for 𝜙> 0. The light of the above, it is clear
that the oblique evolution of the crack within the first 400 pixels of
the vertical position is the main cause of the higher difference between
the crack width values provided by the two measurement systems.
When the direction of the crack gets to a less oblique orientation, the
two systems provide very similar results. However, when performing
a spatial average over the two profiles length, the mean crack width
measured by the laser profile scanner is 1.04 mm while the mean crack

width measured with the approach proposed in this paper is 1.03 mm.
The difference between the two values falls within the lateral resolution
of the laser profile scanner (33 μm).

3.3. In-field testing

The proposed measuring system was tested on a cracks of the inter-
nal concrete surfaces of a coalmine near Leon, Spain (e.g., facility of an
EnDurCrete project partner, the Santa Barbara Foundation). There, the
conditions for operating were very adverse for several reasons:

• strong presence of dust, leading to difficulties in focusing;
• total absence of natural light, compensated by the presence of
construction lights. This generates very strong light gradients that
makes it difficult to focus, set a correct exposure, but above
all creates severe shadows that could strongly jeopardize the
identification of cracks and the measurement of their geometric
features;

8 
```

## PDF Page 009

```text
N. Giulietti et al.

Fig. 11. Effect of laser line misalignment with respect to normal to crack centre-line:
the measured crack width value is higher than the actual one.

• surface characterized by sprayed concrete, which generates strong
light gradients and shadows, as is easily seen in detail in Figs. 13
and 14.

All crack images were acquired by the operator exploiting a dedicated
application specifically developed for Android tablets (Fig. 12). Fig. 13
shows the result of the different steps of the processing algorithm
when applied on a crack. Once the image is acquired (a), the binary
segmentation step isolates the crack from the rest of the background
(b), then the ridge detection step extracts the geometrical features of
the crack (c), which result in a crack mean width equal to (0.463 ±
0.004) mm.
Fig. 14 shows how the ridge detector confuses any other curvilin-
ear element of similar contrast and width with the crack, when the
pre-processing segmentation step is not performed.

4. Conclusions

The work discusses a vision-based measurement system capable
of locating cracks in concrete and measuring their geometrical fea-
tures. The system utilizes an Intel RealSense RGB-D device as the core
element of the vision system. The measurement process consists of
three main steps. First, the image acquisition device captures an RGB-
D image of the crack to be measured; the depth frame is used to
calibrate the image (pixel-to-world dimensional units) and ensure that
the image is acquired with parallelism (within an angular threshold
𝛼𝑇) between the camera sensor plane and the measurement plane
(thus making perspective correction less invasive). Secondly, the AI-
based semantic segmentation model isolates the cracks in the framed
image. The trained model demonstrated to achieve an IOU of 0.999
and an F1-score of 0.999 in crack binary segmentation. Once the ROI
is identified, a ridge detector leveraging Steger’s algorithm is used to
measure the crack’s geometrical characteristics (i.e., width and length).
Through repeatability and reproducibility analyses, it has been shown
that ensuring parallelism between the image plane and the target
plane is of paramount importance to achieve adequate metrological
performance in accordance with reference standards. The system is
found to be comparable, in terms of type A expanded uncertainty, to
even superior acquisition systems in terms of optics and resolution [23].
A maximum allowed misalignment angle of 5◦results in a crack mean
width standard deviation of 0.01 mm in terms of repeatability and

Measurement 242 (2025) 115858 

Fig. 12. Human operator performing a crack inspection with the vision-based measure-
ment system developed. Application on the internal surface of a coalmine near Leon,
Spain.

0.02 mm in terms of reproducibility. The Type A expanded uncertainty
associated with the crack width measurement is 0.004 mm (coverage
factor k = 2). A comparative measurement performed in lab conditions
with a laser profile scanner on a real crack yielded a difference of
0.01 mm in the average crack width measurement. The system was
indeed successfully tested in a hostile, dirty, and poorly illuminated
environment, i.e., a real coal mine tunnel, demonstrating its extreme
usefulness in wall inspections. It should be recalled that the developed
approach is suitable for inspections performed either by human opera-
tors or through remotely controlled devices like drones. For this reason,
among future applications, the system could be used for infrastructure
monitoring. For example, it could be integrated into periodic inspec-
tions of bridges, providing accurate and consistent crack measurements
to assess structural health over time. Another area of application is
remote and automated inspection. The system could be mounted on
drones to perform remote inspections of hard-to-reach or hazardous
locations, allowing real-time data collection without risking the safety
of operators. In addition, it could be adapted for use in autonomous or
remotely controlled robots that could conduct inspections in dangerous
spaces. Finally, it is important to note that the application of the
proposed system can be extended to any type of surface, even other
than a concrete one. In fact, it will only be necessary to change the
binary semantic segmentation dataset, which as of now is only focused
on concrete surfaces.

9 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
N. Giulietti et al.

Measurement 242 (2025) 115858 

Fig. 13. Processing steps of the measuring system: image acquisition (a); semantic segmentation (b); line extraction (c).

Fig. 14. Acquired image (a), ridge detector algorithm applied on the ROI identified exploiting the crack binary segmentation model (b), ridge detector applied with no segmentation
step (c).

CRediT authorship contribution statement

Nicola Giulietti: Writing – review & editing, Writing – original
draft, Visualization, Validation, Software, Methodology, Investigation,
Formal analysis, Data curation, Conceptualization. Gian Marco Revel:
Project administration, Funding acquisition. Paolo Chiariotti: Writing
– review & editing, Writing – original draft, Visualization, Validation,
Supervision, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing finan-
cial interests or personal relationships that could have appeared to
influence the work reported in this paper.

Data availability

Data will be made available on request.

Acknowledgements

This research activity was carried out within the EnDurCrete (New
Environmental friendly and Durable conCrete, integrating industrial

by-products and hybrid systems, for civil, industrial and offshore ap-
plications) project, funded by the European Union’s Horizon 2020
research and innovation program under grant agreement no 760639.

References

[1] K. Gkoumas, F. Marques Dos Santos, M. Van Balen, A. Tsakalidis, A. Or-

tega Hortelano, M. Grosso, G. Haq, F. Pekár, Research and Innovation in Bridge
Maintenance, Inspection and Monitoring, Publications Office of the European
Union, 2019.
[2] C. Information, Types and Causes of Concrete Deterioration, Tech. rep, Portland

Cement Association, 2002.
[3] E.I. di Normazione, Progettazione Delle Strutture Di Calcestruzzo - Parte 1-1:

Regole Generali E Regole Per Gli Edifici. European Standard, The European
Union Per Regulation, 2005.
[4] T. E. U. P. Regulation, eurocode 2: Design of concrete structures - part 1-1:

General rules and rules for buildings., European standard, 2004, The European
Union Per Regulation 305/2011, Directive 98/34/EC, Directive 2004/18/EC.
[5] S. Yehia, O. Abudayyeh, S. Nabulsi, I. Abdelqader, Detection of common defects

in concrete bridge decks using nondestructive evaluation techniques, J. Bridge
Eng. 12 (2) (2007) 215–225, http://dx.doi.org/10.1061/(ASCE)1084-0702(2007)
12:2(215).
[6] Haavik J. Douglas, Evaluating concrete cracking by measuring crack width,

Concr. Construct. 35 (1990) 553–554.
[7] H. Kim, E. Ahn, S. Cho, M. Shin, S.-H. Sim, Comparative analysis of image

binarization methods for crack identification in concrete structures, Cem. Concr.
Res. 99 (2017) 53–61, http://dx.doi.org/10.1016/j.cemconres.2017.04.018.

10 
```

## PDF Page 011

```text
N. Giulietti et al.

[8] A. Rimkus, A. Podviezko, V. Gribniak, Processing digital images for crack

localization in reinforced concrete members, Proc. Eng. 122 (2015) 239–243,
http://dx.doi.org/10.1016/j.proeng.2015.10.031.
[9] Y.-J. Cha, W. Choi, G. Suh, S. Mahmoudkhani, O. Buyukozturk, Autonomous

structural visual Inspection Using Region-based deep learning for detecting
multiple damage types, Comput.-Aided Civ. Infrastruct. Eng. (4) (2017) 1–17,
http://dx.doi.org/10.1111/mice.12334.
[10] A. Mohan, S. Poobal, Crack detection using image processing: A critical review

and analysis, Alex. Eng. J. 57 (2) (2018) 787–798.
[11] S. Li, X. Zhao, Convolutional neural networks-based crack detection for real

concrete surface, in: Sensors and Smart Structures Technologies for Civil,
Mechanical, and Aerospace Systems 2018 10598, SPIE, 2018, pp. 955–961.
[12] D. Joshi, T.P. Singh, G. Sharma, Automatic surface crack detection using

segmentation-based deep-learning approach, Eng. Fract. Mech. 268 (2022)
108467.
[13] H. Li, W. Wang, M. Wang, L. Li, V. Vimlund, A review of deep learning methods

for pixel-level crack detection, J. Traffic Transp. Eng. (English Ed.) 9 (6) (2022)
945–968.
[14] X. Xu, M. Zhao, P. Shi, R. Ren, X. He, X. Wei, H. Yang, Crack detection and

comparison study based on faster r-cnn and mask r-cnn, Sensors 22 (3) (2022)
1215.
[15] Canon Inc, Detecting cracks with ai technology, 2019, https://global.canon/en/

technology/crack2019.html. (Accessed: 14 May 2024).
[16] J. Deng, A. Singh, Y. Zhou, Y. Lu, V.C.-S. Lee, Review on computer vision-based

crack detection and quantification methodologies for civil structures, Constr.
Build. Mater. 356 (2022) 129238.
[17] R. Adhikari, O. Moselhi, A. Bagchi, Image-based retrieval of concrete crack

properties for bridge inspection, Automat. Construct. 39 (2014) 180–194.
[18] H. Sun, L. Song, Z. Yu, Assessing the fatigue damage of concrete structures

using automatically classified crack severity level information, Int. J. Fatigue
179 (2024) 108071.
[19] H. Kim, J. Lee, E. Ahn, S. Cho, M. Shin, S.-H. Sim, Concrete crack identification

using a uav incorporating hybrid image processing, Sensors 17 (9) (2017) 2052.
[20] S.K. Katiyar, P.V. Arun, Comparative analysis of common edge detection

techniques in context of object extraction, 2014.
[21] C. Steger, An unbiased detector of curvilinear structures, IEEE Trans. Pat-

tern Anal. Mach. Intell. 20 (2) (1998) 113–125, http://dx.doi.org/10.1109/34.
659930.
[22] C. Steger, Unbiased extraction of lines with parabolic and Gaussian profiles,

Comput. Vis. Image Understand. 117 (2) (2013) 97–112, http://dx.doi.org/10.
1016/j.cviu.2012.08.007.
[23] N. Giulietti, P. Chiariotti, G.M. Revel, Automated measurement of geometric

features in curvilinear structures exploiting steger’s algorithm, Sensors 23 (8)
(2023) 4023.
[24] V. Tadic, A. Odry, I. Kecskes, E. Burkus, Z. Kiraly, P. Odry, Application of

intel realsense cameras for depth image generation in robotics, WSEAS Transac.
Comput. 18 (2019) 2224–2872.
[25] A. Zabatani, V. Surazhsky, E. Sperling, S.B. Moshe, O. Menashe, D.H. Silver,

Z. Karni, A.M. Bronstein, M.M. Bronstein, R. Kimmel, Intel® realsense sr300
coded light depth camera, IEEE Trans. Pattern Anal. Mach.intell. 42 (10) (2019)
2333–2345.
[26] Z. Zhou, M.M. Rahman Siddiquee, N. Tajbakhsh, J. Liang, Unet++: A nested u-

net architecture for medical image segmentation, in: Deep Learning in Medical
Image Analysis and Multimodal Learning for Clinical Decision Support: 4th
International Workshop, DLMIA 2018, and 8th International Workshop, ML-CDS
2018, Held in Conjunction with MICCAI 2018, Granada, Spain, September 20
2018, Proceedings 4, Springer, 2018, pp. 3–11.
[27] L.-C. Chen, Y. Zhu, G. Papandreou, F. Schroff, H. Adam, Encoder–decoder with

atrous separable convolution for semantic image segmentation, in: Proceedings
of the European Conference on Computer Vision, ECCV, 2018, pp. 801–818.

Measurement 242 (2025) 115858 

[28] T. Fan, G. Wang, Y. Li, H. Wang, Ma-net: A multi-scale attention network for

liver and tumor segmentation, IEEE Access 8 (2020) 179656–179665.
[29] H. Li, P. Xiong, J. An, L. Wang, Pyramid attention network for semantic

segmentation, 2018, arXiv preprint arXiv:1805.10180.
[30] O. Ronneberger, P. Fischer, T. Brox, U-net: Convolutional networks for biomed-

ical image segmentation, 2015, http://dx.doi.org/10.48550/arXiv.1505.04597,
arXiv arXiv:1505.04597.
[31] Y. Mo, Y. Wu, X. Yang, F. Liu, Y. Liao, Review the state-of-the-art technologies

of semantic segmentation based on deep learning, Neurocomputing 493 (2022)
626–646.
[32] F. Lin, J. Yang, J. Shu, R.J. Scherer, Crack semantic segmentation using the u-net

with full attention strategy, 2021, arXiv preprint arXiv:2104.14586.
[33] T. Akiba, S. Sano, T. Yanase, T. Ohta, M. Koyama, Optuna: A next-generation

hyperparameter optimization framework, in: Proceedings of the 25th ACM
SIGKDD International Conference on Knowledge Discovery & Data Mining, 2019,
pp. 2623–2631.
[34] N. Giulietti, A. Caputo, P. Chiariotti, P. Castellini, Swimmernet: Underwater 2d

swimmer pose estimation exploiting fully convolutional neural networks, Sensors
23 (4) (2023) 2364.
[35] N. Giulietti, S. Discepolo, P. Castellini, M. Martarelli, Correction of substrate

spectral distortion in hyper-spectral imaging by neural network for blood stain
characterization, Sensors 22 (19) (2022) 7311.
[36] S. Jadon, A survey of loss functions for semantic segmentation, in: 2020 IEEE

Conference on Computational Intelligence in Bioinformatics and Computational
Biology, CIBCB, IEEE, 2020, pp. 1–7.
[37] H. Nguyen-Truong, Q.-D. Pham, Dice focal loss with resnet-like encoder–

decoder architecture in 3d brain tumor segmentation, in: International MICCAI
Brainlesion Workshop, Springer, 2022, pp. 97–105.
[38] C.H. Sudre, W. Li, T. Vercauteren, S. Ourselin, M.J. Cardoso, Generalised dice

overlap as a deep learning loss function for highly unbalanced segmentations,
in: Deep Learn. Med. Image Anal. Multimodal Learn. Clin. Decis. Support
(2017) Is (Support), 2017, http://dx.doi.org/10.1007/978-3-319-67558-928,
arXiv:34104926.
[39] S. Sun, Z. Cao, H. Zhu, J. Zhao, A survey of optimization methods from a

machine learning perspective, IEEE Trans. Cybern. 50 (8) (2019) 3668–3681,
http://dx.doi.org/10.48550/arXiv.1906.06821.
[40] A. Mikołajczyk, M. Grochowski, Data augmentation for improving deep learn-

ing in image classification problem, in: 2018 International Interdisciplinary
PhD Workshop, IIPhDW, IEEE, 2018, pp. 117–122, http://dx.doi.org/10.1109/
IIPHDW.2018.8388338.
[41] C. Shorten, T.M. Khoshgoftaar, A survey on image data augmentation for deep

learning, J. Big Data 6 (1) (2019) 1–48.
[42] L. Perez, J. Wang, The effectiveness of data augmentation in image classification

using deep learning, 2017, arXiv preprint arXiv:1712.04621.
[43] P. Refaeilzadeh, L. Tang, H. Liu, Cross-validation, Encycl. database syst. 5 (2009)

532–538.
[44] F. Yang, L. Zhang, S. Yu, D. Prokhorov, X. Mei, H. Ling, Feature pyramid and

hierarchical boosting network for pavement crack detection, IEEE Trans. Intell.
Transp. Syst. 21 (4) (2019) 1525–1535.
[45] Y. Liu, J. Yao, X. Lu, R. Xie, L. Li, Deepcrack: A deep hierarchical feature learning

architecture for crack segmentation, Neurocomputing 338 (2019) 139–153.
[46] W. Wang, C. Su, Semi-supervised semantic segmentation network for surface

crack detection, Autom. Constr. 128 (2021) 103786.
[47] C.G. LLC, Measurement Systems Analysis Reference Manual, Tech. rep, Ford

Motor Company, General Motors Corporation, 2010.
[48] R.A. Fisher, Statistical methods for research workers, in: Breakthroughs in

Statistics, Springer, 1992, pp. 66–70.
[49] K. Long, Q. Xie, D. Lu, Q. Wu, Y. Liu, J. Wang, Aircraft skin gap and flush

measurement based on seam region extraction from 3d point cloud, Measurement
176 (2021) 109169, http://dx.doi.org/10.1016/j.measurement.2021.109169.

11 
```
