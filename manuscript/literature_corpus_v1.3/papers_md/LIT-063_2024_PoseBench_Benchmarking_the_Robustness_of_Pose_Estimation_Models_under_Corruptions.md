---
paper_id: "LIT-063"
original_filename: "2024 PoseBench Benchmarking the Robustness of Pose Estimation Models under Corruptions.pdf"
original_relative_path: "papers/2024 PoseBench Benchmarking the Robustness of Pose Estimation Models under Corruptions.pdf"
original_pdf_sha256: "cefdbeb467aa1632203424e30cb33bfa301c3e013a74003c661dc91f0e3356e2"
title: "PoseBench Benchmarking the Robustness of Pose Estimation Models under Corruptions"
authors: "Sihan Ma; Jing Zhang; Qiong Cao; Dacheng Tao"
year: 2024
journal_or_conference: "arXiv technical report"
doi: null
pdf_page_count: 21
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
PoseBench: Benchmarking the Robustness of Pose

Estimation Models under Corruptions

Sihan Ma1, Jing Zhang1, Qiong Cao2, Dacheng Tao3

1The University of Sydney, Australia 2JD Explore Academy, China
3Nanyang Technological University, Singapore
sima7436@uni.sydney.edu.au
{jingzhang.cv, mathqiong2012, dacheng.tao}@gmail.com

arXiv:2406.14367v2  [cs.CV]  14 Sep 2024

https://xymsh.github.io/PoseBench/

Abstract

Pose estimation aims to accurately identify anatomical keypoints in humans and
animals using monocular images, which is crucial for various applications such
as human-machine interaction, embodied AI, and autonomous driving. While cur-
rent models show promising results, they are typically trained and tested on clean
data, potentially overlooking the corruption during real-world deployment and
thus posing safety risks in practical scenarios. To address this issue, we introduce
PoseBench, a comprehensive benchmark designed to evaluate the robustness of
pose estimation models against real-world corruption. We evaluated 60 represen-
tative models, including top-down, bottom-up, heatmap-based, regression-based,
and classification-based methods, across three datasets for human and animal pose
estimation. Our evaluation involves 10 types of corruption in four categories: 1)
blur and noise, 2) compression and color loss, 3) severe lighting, and 4) masks. Our
findings reveal that state-of-the-art models are vulnerable to common real-world
corruptions and exhibit distinct behaviors when tackling human and animal pose
estimation tasks. To improve model robustness, we delve into various design
considerations, including input resolution, pre-training datasets, backbone capacity,
post-processing, and data augmentations. We hope that our benchmark will serve
as a foundation for advancing research in robust pose estimation. The benchmark
and source code will be released at PoseBench.

1
Introduction

Pose estimation aims to locate anatomical keypoints of the human or animal body from a single
image [58, 32]. This fundamental ability to accurately interpret human movements drives advance-
ments across various fields, enabling innovative applications in healthcare, entertainment, safety,
autonomous driving, and wildlife conservation [53, 28, 18, 17, 11]. Existing pose estimation models
achieve remarkable performance on various benchmarks [23, 1, 56, 19, 45] through two typical
paradigms: top-down [27, 38, 33, 52, 46, 39, 40] and bottom-up [26, 4, 10, 40]. These paradigms
differ in whether they detect individuals at the beginning or end of the process. Based on the keypoint
prediction heads, top-down methods can further be categorized into approaches using 2D Gaussian
heatmaps centered at keypoints [33, 21, 2, 42, 39], regression of keypoint locations [20, 25], or
classification of keypoints [22]. All the paradigms have their unique advantages, e.g., in terms of
accuracy or running speed, contributing to the versatility and effectiveness of pose estimation in
diverse applications.

Despite significant advancements in pose estimation, existing models often overlook the challenges
of real-world deployment. Different from the “clean” images used during training, images from

Preprint. Technical report.
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
cameras deployed in real-world scenarios can be corrupted at various stages - during sensing, signal
transmission, or data storage - introducing natural corruptions such as motion blur, noise, low lighting,
and compression artifacts [36, 48]. These issues extend beyond the scope of current pose datasets,
making pose models trained on them vulnerable to such corruptions and raising safety concerns in
practical applications.

To address this issue, it is necessary to establish a comprehensive benchmark to assess the robustness
of current pose estimation methods and to devise an effective strategy against real-world corruptions.
Recent studies have explored robustness benchmarks for 3D perception tasks in autonomous driving,
such as depth estimation [16], 3D detection and segmentation [15]. However, the robustness of
pose estimation, a crucial location-sensitive task, remains under-explored. In 2021, [36] tested
several pose estimation methods on common corruptions. This study, however, included only four
convolutional neural networks (CNN)-based methods and did not adequately address broader pose
estimation tasks including those for animals, which is insufficient to fully validate the robustness
of current techniques, especially considering the many recent advancements in vision transformers
(ViT) [8, 24, 41, 54, 55, 39, 40, 22, 46, 42].

To fill this gap, we propose a more comprehensive robustness benchmark to evaluate existing
representative CNN-based and ViT-based pose estimation models under a range of natural corruptions.
Our benchmark assesses 60 models across various pose estimation methods, including top-down,
bottom-up, heatmap-based, regression-based, and classification-based approaches, on both human and
animal pose estimation tasks. We introduce four sets of corruptions encompassing 10 typical natural
corruptions observed in real-world scenarios. To ensure a thorough evaluation, we consider five levels
of severity for each type of corruption and report the average performance across all severity levels.
Furthermore, we delve deeper into the impact of various configurations on robustness, including
input resolution, pre-training datasets, backbone capacity, post-processing, and data augmentations.
This comprehensive evaluation enables a clear understanding of how different factors influence the
robustness of pose estimation models under real-world conditions.

Extensive experiments were conducted to evaluate robustness, yielding several valuable findings:
1) Existing pose estimation models demonstrate a notable vulnerability to corruptions, yet their
robustness is strongly correlated with performance on images without corruptions. 2) Among all the
corruptions, motion blur and contrast have the most significant impact on model robustness, while
brightness has the least impact. 3) Regression-based methods demonstrate the highest resistance to
mask corruption, even though their performance on clean images is not the best. 4) The robustness
against corruptions varies across existing datasets due to the different characteristics of the data.
Human pose models are particularly vulnerable to compression and blur, whereas animal pose models
experience the largest performance drop with contrast changes. 5) Among the various design factors,
pre-training, post-processing, and large transformer-based backbone designs significantly enhance
robustness, whereas input resolution does not have a noticeable effect.

The key contributions of this work are summarized as follows:

• We introduce PoseBench, a comprehensive benchmark for evaluating the robustness of pose
estimation models against various natural corruptions.

• We extensively evaluate 60 model variants from 15 state-of-the-art CNN-based and ViT-
based pose estimation methods, covering top-down, bottom-up, heatmap-based, regression-
based, and classification-based approaches. This includes testing their robustness against
four sets of corruptions, featuring 10 types of common real-world corruptions.

• We investigate the impact of key design and training factors, such as backbone capacity,
pre-training, input resolution, post-processing, and data augmentation. Our findings suggest
effective strategies for enhancing both performance and robustness against corruptions.

2
Related Work

2.1
Pose estimation

Pose estimation aims to localize body joint positions from a single image of a human or animal
and can be classified into two main approaches: top-down and bottom-up methods. Top-down
methods [38, 27, 38, 33, 52, 46, 42, 2, 21, 39, 40, 22] first detect individuals and then localize the

2
```

## PDF Page 003

```text
keypoints within the bounding boxes of the detected individuals, offering greater accuracy and thus
dominating the field. In contrast, bottom-up methods [26, 4, 10, 40] first localize keypoints across
the entire image, regardless of which individual they belong to, and then group these keypoints into
distinct individuals. Bottom-up methods are more efficient and scalable for crowded scenes, although
their accuracy heavily depends on the keypoint grouping technique.

Within top-down methods, image features are extracted by the backbone architecture and then
processed through the keypoint head for final prediction. Various methods, such as Hourglass [27],
HRNet [33], MSPN [21], RSN [2], and SimCC [22], utilize CNN-based backbones, including
ResNet [12], MobileNetV2 [31], and their variants. Recently, Vision Transformer (ViT)-based
architectures, such as ViTPose [39], HRFormer [46], and Poseur [25], have become widely used in
pose estimation models, proving to be effective. Pose estimation approaches can be categorized into
heatmap-based, regression-based, and classification-based methods. Heatmap-based methods [27,
39, 22, 2, 21, 42, 33, 46, 38] generate 2D Gaussian distributions centered on the ground truth
locations of keypoints, which becomes a standard practice in recent advancements. Classification-
based methods [22] discretize coordinate locations to address quantization errors and computational
upsampling processes inherent in heatmap methods. Regression-based methods [20, 25] directly
predict the coordinates of keypoints.

Animal pose estimation [57] has recently garnered significant attention with the emergence of datasets
like AP10K [45] and APT36K [43]. Existing human pose estimation models can be readily adapted
to these animal pose datasets, as the primary difference between the tasks is the skeleton structure.
However, several challenges remain. In natural environments, high-speed animal movements and
adverse weather conditions lead to significant motion blur, occlusions, and poor lighting, which
greatly impact the robustness of pose estimation models.

2.2
Robustness against corruptions

Recent studies have explored robustness in various fields such as detection [15], segmentation [15],
depth estimation [16], pose estimation [36], and action detection [48], emphasizing models’ gen-
eralization under corruptions due to safety concerns. Pose estimation robustness is particularly
challenging because it involves both the classification of different human and animal species and
pixel-level localization of keypoints. A previous seminal study [36] evaluated the performance of
four CNN-based models under corruptions like blur, noise, and lighting changes, providing valuable
insights into robust pose estimation. Nevertheless, this study, conducted three years ago, did not
include recent state-of-the-art models such as vision transformer-based methods (e.g., ViTPose [39],
TransPose [42], HRFormer [46]) and classification-based methods (e.g., SimCC [22]). Moreover, it
did not address animal pose estimation, which significantly differs from human pose estimation. To
fill these gaps, we develop a more comprehensive benchmark to assess the robustness of 60 pose
estimation models, covering 15 methods, against natural corruptions for both human and animal poses.
We also delve into various factors for improving robustness, such as backbone capacity, pre-training,
input resolution, post-processing, and data augmentation. Our findings offer interesting observations
and valuable insights, which could inform the design of robust pose estimation models in the future.

2.3
Data augmentation

Data augmentation [6, 7, 30, 47, 29, 3, 34, 59, 9] is a widely used and effective technique in computer
vision tasks to enhance model generalization and robustness. By applying various transformations to
the training data, it increases the dataset’s size and diversity without the need to collect new data,
making it easy to implement and highly effective. This process helps models learn more general
features by exposing them to diverse data variations, thereby improving their ability to generalize
to new, unseen data [48]. Common techniques include color changes, geometric transformations,
blur and noise addition, and dropout. For instance, adding Gaussian or speckle noise [30] has
been proven effective in improving generalization against various image corruptions. Research [34]
has also highlighted the impact of blur on recognition tasks. Composite techniques that combine
different transformations often yield better performance. AutoAugment [6], for example, searches
automatically for the optimal combination of augmentation policies. Additionally, methods like
Cutmix [47] and Mixup [51] enhance single images by merging them through overlapping, cutting,
and pasting. In this study, we group different augmentations into four sets to assess their effectiveness

3
```

## PDF Page 004

```text
in improving the robustness of existing pose estimation models. These sets include blur and noise,
compression and color alteration, lighting adjustments, and occlusion with dropout.

3
Benchmark

In this paper, we investigate the robustness of 60 pose estimation models, categorized into top-down
or bottom-up methods using heatmap-based, regression-based, or classification-based representations.
We examine four groups of natural corruptions, covering 10 common types that could affect the
robustness of pose estimation models in real-world scenarios, as illustrated in Figure 1. These
corruptions include blur and noise, compression and color loss, lighting, and masks. To ensure
comprehensive and fair evaluation, we evaluate human pose estimation models using the COCO [23]
and OCHuman [56] datasets, and animal pose estimation models using the AP10K [45] dataset,
which are representative datasets in the field. Each corruption type is applied at five levels of severity
to the validation sets, maintaining consistency across all methods. The results averaged over these five
severity levels form a thorough comparison. This section details the types of corruptions (Section 3.1)
and the evaluation metrics used to measure robustness (Section 3.3).

Blur & Noise

Lightning

Motion Blur
Gaussian Noise
Impulse Noise
Brightness
Darkness

Compression & Color

Lightning
Mask

Contrast
Mask
Pixelate
JPEG Compression
Color Quant

Figure 1: Visualization of the four corruption types examined in this paper.

3.1
Corruptions

Blur & Noise.
When deploying pose
estimation models in real-world scenar-
ios, it is crucial that they reliably handle
issues arising during signal capture. Ad-
dressing these challenges significantly en-
hances system reliability and robustness,
while reducing repair and maintenance
costs. These issues include motion blur
from object or sensor movement, noise
from sensor hardware malfunctions, and
noise from unstable signal transmission.
To simulate image quality degradation un-
der these conditions, we use three com-
mon types of corruption: Motion Blur,
Gaussian Noise, and Impulse Noise. The visual effects of Motion Blur at varying severity levels are
shown in the first row of Figure 2.

Severity Level

Motion Blur
Color Quant
Brightness
Mask

Figure 2: Corruption severity level. Each corruption
consists of five severity levels.

Compression & Color Loss.
Image compression and color loss pose significant challenges for
pose estimation models deployed in practical applications due to storage, transmission, and device
limitations. These issues result in reduced color detail and fidelity, along with color banding and
artifacts that impair pose estimation performance. To assess the impact, we simulate three types
of compression and color-related corruptions: Pixelate, JPEG Compression, and Color Quant. The
visual effects of Color Quant at varying severity levels are shown in the second row of Figure 2.

4
```

[EXTRACTION_LIMITATION: physical PDF page 004: ROTATED_TEXT]

## PDF Page 005

```text
Lightning.
Lighting changes, such as extremely dark environments at night, excessive brightness
from sunlight, and sensor malfunctions causing overexposure, are common issues in real-world
scenarios. These conditions impair visibility and obscure essential features needed for accurate pose
estimation. Current datasets lack representation of diverse lighting conditions, resulting in pose
estimation models that are not robust under these circumstances. To address this, we simulate various
lighting conditions using three types of corruptions: Brightness, Darkness, and Contrast. The visual
effects of Brightness at different severity levels are illustrated in the third row of Figure 2.

Mask.
While occlusion has been extensively studied in pose estimation, current datasets mainly
address occlusions caused by environments or other human bodies, which provide ample context for
inferring hidden parts. However, in real-world scenarios, occlusions can also result from data loss
during sensing, signal transmission, data processing, or privacy protection, where parts of the image
are missing without any contextual clues. To simulate this, we apply random-size masks to keypoints
to evaluate model robustness under mask corruption, as shown in Figure 2. This method enables us to
assess model performance when dealing with occlusions that lack contextual information.

3.2
Benchmark Datasets

Inspired by [15, 16, 36], our robustness benchmark for pose estimation comprises two tasks, utilizing
three datasets termed COCO-C and OCHuman-C for human body pose estimation and AP10K-C for
animal pose estimation. These datasets are created by applying four corruption sets introduced in
Section 3.1, covering 10 types of corruptions, to their original validation sets. Each corruption type
includes five levels of severity.

COCO-C Dataset.
The COCO-C dataset is constructed from the validation set of the COCO
Keypoints 2017 dataset [23], which includes over 118K labeled images for training and 5000
images for validation. The COCO [23] dataset supports a 17-keypoint annotation for human bodies,
facilitating comprehensive human body pose estimation under various scenarios.

OCHuman-C Dataset.
The OCHuman-C dataset is based on the OCHuman [56] dataset, which
contains 13,360 meticulously annotated human instances within 5,081 images. The OCHuman
dataset is considered the most complex and challenging for human pose estimation due to the heavy
occlusion of humans in this dataset.

AP10K-C Dataset.
The AP10K-C dataset is derived from the AP10K [45] dataset, which consists
of 10,015 images representing 23 animal families and 54 species, along with their high-quality
keypoint annotations. Following the COCO [23] style, the AP10K dataset supports a 17-keypoint
annotation for animal bodies.

3.3
Evaluation Metrics

In this section, we present two standard evaluation metrics for pose estimation: mean average
precision (mAP) and mean average recall (mAR). These metrics evaluate model accuracy on both
clean and corrupted test images. Additionally, following [48], we introduce the concept of relative
robustness to assess a model’s robustness.

mAP and mAR.
are two widely adopted metrics for assessing pose estimation performance.
Following [38, 27], we report mAP as the average of AP values at thresholds ranging from 0.5
to 0.95, with a step size of 0.05. We also provide “AP .5" and “AP .75", representing the AP at
thresholds of 0.5 and 0.75, respectively. “AP (M)" and “AP (L)" measure the AP for medium-sized
and large-sized objects, respectively. Similarly, we report mAR, AR .5, AR .75, AR (M), and AR (L).

Mean Relative Robustness (mRR).
Following [48], we introduce the robustness metric, mean
Relative Robustness (mRR), to evaluate how much a model’s performance drops under certain
corruptions compared to clean images. To calculate this metric, we first evaluate the model on clean
images and obtain the mean Average Precision (mAP), denoted as mAPclean. For any corruption c,
we then calculate the mAP at each severity level s, denoted as mAPc,s. The relative robustness for

5
```

## PDF Page 006

```text
Hourglass
HRNet

SimpleBaseline
TransPose

SimpleBaseline

SimpleBaseline

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#2

#2

#2

#2

#2

#2

#6

#1

#6

#1

#6

#1

#6

#1

#6

#1

#6

#1

#7

#10

#7

#10

#7

#10

#7

#10

#7

#7

#10

#10

#8
#9

#8
#9

#8
#9

#8
#9

#8
#9

#8
#9

ViTPose

Poseur

SimCC
DEKR

ViTPose

ViTPose

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#3
#4
#5

#2

#2

#2

#2

#2

#2

#6

#1

#6

#1

#6

#1

#6

#1

#6

#1

#6

#1

#10

#10

#10

#7

#7

#7

#7

#10

#7

#10

#7

#10

#8
#9

#8
#9

#8
#9

#8
#9

#8
#9

#8
#9

Figure 3: Pose estimation results in terms of mRR (%) for 10 representative models on the COCO-C,
OCHuman-C, and AP10K-C datasets. Corruptions: #1 Motion Blur, #2 Gaussian Noise, #3
Impulse Noise, #4 Pixelate, #5 JPEG Compression, #6 Color Quant, #7 Brightness, #8
Darkness, #9 Contrast, #10 Mask.

mRR

mRR

mRR

Poseur
[ViT-B]

84

95

88

SimpleBaseline
[Res152]

ViTPose
[ViT-H]

ViTPose
[ViT-L]

81

RSN
[3xRSN-50]

94.5

86

SimCC
[Res50]

ViTPose
[ViT-H]

ViTPose
[ViT-B]

94

ViTPose
[ViT-L]

84

78

Poseur
[MobileNetV2]

93.5

80
82

MSPN
[4xMSPN-50]

ViTPose
[ViT-S]

75

93

HRNet
[HRNet-W32]

72

PRTR
[Res50]

SimpleBaseline
[Res101]

HRNet
[HRNet-W32]

92
92.5

ViTPose
[ViT-B]

78

SimpleBaseline
[Res101]

SimCC
[Res50]

69

76

DEKR
[HRNet-W32]

HRFormer
[HRFormer-T]

SimpleBaseline
[Res152]

66

74

91.5

DEKR
[HRNet-W48]

SimpleBaseline
[Res50]

SimpleBaseline
[Res50]

mAP

54
56
58
60
62
64
66
68
91

mAP

72

mAP

66
68
70
72
74
76
78
80
63

68
70
72
74
76
78
80

(a) COCO-C

(b) OCHuman-C

(c) AP10K-C

Figure 4: The strong correlation between clean mAP and corruption robustness mRR (%).

corruption c and the mean Relative Robustness (mRR) are defined as follows:

5
�

C
�

RRc = 1

(1 −mAPclean −mAPc,s

), mRR = 1

RRc,
(1)

5

mAPclean

C

s=1

c=1

where c indexes the C types of corruption.

4
Experiment

4.1
Benchmark Settings

Pose Estimation Models.
In this study, we conduct a comprehensive benchmark of 15 pose estima-
tion methods and their 60 variants, representing the most significant models in the pose estimation
domain. Our evaluation encompasses a variety of approaches, including top-down [27, 33, 46, 39],
bottom-up [26, 4, 10], heatmap-based [42, 2, 21], regression-based [20, 25], and classification-
based [22] methods. The specific models assessed are Hourglass [27], SimpleBaseline [38], HR-
Net [33], MSPN [21], RSN [2], TransPose [42], HRFormer [46], LiteHRNet [44], ViTPose [39],
SimCC [22], Associative Embedding (AE) [26], HigherHRNet [4], DEKR [10], Pose Transformer
(PRTR) [20] and Poseur [25], covering both CNN-based models and ViT-based models.

Datasets.
We conduct a comprehensive evaluation using three representative datasets: the human
body datasets COCO-C and OCHuman-C, and the animal pose estimation dataset AP10K-C (Sec-
tion 3.2). Without further description, all models are trained on the original clean training sets and
evaluated on the corrupted validation sets. Notably, for the OCHuman-C dataset, models trained on
COCO [23] training set are directly evaluated without additional fine-tuning.

6
```

[EXTRACTION_LIMITATION: physical PDF page 006: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Table 1: Robustness benchmark results on the COCO-C dataset, with mRR scores presented as
percentages (%). The blocks, from top to bottom, represent top-down, bottom-up, and regression-
based methods. All methods in the top-down block are heatmap-based, except for SimCC [22].
Bold: Best in column. Underline: Second best in column. The best score of each metric across four
corruption sets is highlighted in background color.

Method
Backbone
Clean
Overall Robustness
Blur & Noise
Compression & Color
Lightning
Mask
mAP
mAR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR

Hourglass [27]
Hourglass-52
72.58
77.98
52.86
58.49
72.84
43.86
49.55
60.43
57.01
62.45
78.55
55.57
61.28
76.57
59.34
65.06
81.76
SimpleBaseline [38]
Res50
71.82
77.38
52.32
58.18
72.84
44.45
50.57
61.90
55.71
61.28
77.57
54.54
60.47
75.94
59.05
64.84
82.22
SimpleBaseline [38]
Res101
72.78
78.28
53.68
59.51
73.75
45.79
51.86
62.91
57.44
62.93
78.92
55.67
61.59
76.48
60.10
65.93
82.57
SimpleBaseline [38]
Res152
73.59
79.09
54.84
60.63
74.53
47.23
53.21
64.18
58.48
63.95
79.47
56.76
62.62
77.13
61.03
66.95
82.93
HRNet [33]
HRNet-W32
74.90
80.38
56.33
61.93
75.20
48.75
54.58
65.09
58.71
64.07
78.38
59.42
65.00
79.33
62.61
68.29
83.60
HRNet [33]
HRNet-W48
75.58
80.85
57.52
63.04
76.10
50.29
56.09
66.53
60.03
65.32
79.42
60.12
65.60
79.54
63.85
69.42
84.48
MSPN [21]
MSPN-50
72.28
78.80
52.37
59.20
72.46
43.57
50.48
60.28
56.13
62.83
77.66
55.15
62.06
76.30
59.17
65.89
81.87
MSPN [21]
2xMSPN-50
75.35
81.56
56.71
63.32
75.26
48.59
55.30
64.49
60.19
66.63
79.88
59.21
65.89
78.58
63.11
69.72
83.76
MSPN [21]
3xMSPN-50
75.85
82.06
58.12
64.81
76.63
50.52
57.34
66.61
61.85
68.34
81.55
60.34
67.06
79.55
63.12
69.85
83.22
MSPN [21]
4xMSPN-50
76.49
82.62
58.83
65.59
76.92
51.42
58.39
67.22
62.72
69.20
82.0
60.63
67.42
79.26
64.03
70.83
83.70
RSN [2]
RSN-18
70.40
77.28
51.70
58.74
73.44
43.65
50.75
62.01
55.52
62.41
78.86
54.18
61.31
76.96
56.94
64.02
80.89
RSN [2]
RSN-50
72.41
79.07
54.36
61.41
75.08
47.03
54.30
64.95
57.89
64.68
79.95
56.59
63.70
78.15
59.09
66.09
81.61
RSN [2]
2xRSN-50
74.76
81.02
57.70
64.45
77.18
50.34
57.33
67.34
61.75
68.22
82.60
59.60
66.38
79.72
61.91
68.69
82.82
RSN [2]
3xRSN-50
75.05
81.37
58.19
64.91
77.54
50.94
57.84
67.88
62.73
69.21
83.59
59.50
66.25
79.28
62.42
69.19
83.18
TransPose [42]
Res50-A3
71.54
77.03
51.54
57.19
72.04
42.57
48.33
59.50
55.46
60.86
77.52
54.38
60.15
76.01
58.17
63.89
81.30
TransPose [42]
Res50-A4
72.64
77.96
52.67
58.26
72.52
43.50
49.25
59.88
56.76
62.09
78.14
55.57
61.24
76.51
59.25
64.85
81.57
TransPose [42]
HRNet-W32
74.17
79.45
54.93
60.44
74.06
46.43
52.11
62.60
57.97
63.26
78.16
58.29
63.82
78.59
61.24
66.79
82.57
TransPose [42]
HRNet-W48-A4
75.28
80.33
56.54
61.96
75.11
47.94
53.61
63.68
59.30
64.51
78.77
60.23
65.58
80.01
63.00
68.50
83.68
TransPose [42]
HRNet-W48-A6
75.78
80.79
56.90
62.47
75.09
48.43
54.36
63.90
59.77
65.08
78.87
60.26
65.75
79.51
63.67
69.14
84.01
HRFormer [46]
HRFormer-S
73.84
79.27
54.87
60.67
74.31
47.30
53.38
64.06
57.13
62.68
77.38
57.95
63.77
78.48
61.54
67.21
83.35
HRFormer [46]
HRFormer-B
75.37
80.67
56.67
62.31
75.19
49.34
55.28
65.46
59.04
64.48
78.34
59.34
64.88
78.73
63.55
69.22
84.31
LiteHRNet [44]
LiteHRNet-18
64.16
70.45
45.80
52.11
71.39
37.15
43.58
57.91
51.20
57.28
79.81
47.57
54.01
74.15
50.20
56.48
78.25
LiteHRNet [44]
LiteHRNet-30
67.54
73.61
49.08
55.33
72.66
40.30
46.75
59.66
53.90
59.85
79.80
51.57
57.92
76.35
53.45
59.75
79.14
ViTPose [39]
ViT-S
73.92
79.24
56.73
62.56
76.75
49.58
55.72
67.07
60.38
65.92
81.69
59.01
64.78
79.83
60.43
66.29
81.75
ViTPose [39]
ViT-B
75.75
80.99
59.50
65.13
78.55
52.45
58.38
69.25
63.00
68.32
83.17
61.91
67.53
81.73
62.90
68.62
83.04
ViTPose [39]
ViT-L
78.18
83.43
63.83
69.37
81.65
57.44
63.23
73.47
67.18
72.42
85.94
66.01
71.56
84.43
66.43
72.08
84.97
ViTPose [39]
ViT-H
78.84
83.92
65.02
70.39
82.46
58.89
64.56
74.7
68.56
73.65
86.96
66.96
72.29
84.93
66.93
72.37
84.89
SimCC [22]
Res50
72.07
78.16
52.25
58.36
72.49
43.98
50.20
61.01
55.84
61.69
77.47
54.61
60.78
75.77
59.17
65.53
82.10
SimCC [22]
MobileNetV2
61.98
67.81
41.45
47.05
66.88
32.74
38.33
52.82
45.72
51.19
73.78
43.41
49.08
70.04
48.89
54.71
78.88
SimCC [22]
vipnas-mbv3
69.48
75.52
50.31
56.50
72.41
42.06
48.45
60.54
53.90
59.81
77.57
53.0
59.23
76.28
56.23
62.54
80.93

AE [26]
HRNet-W32
65.55
71.12
42.53
47.56
64.89
35.46
40.81
54.11
41.49
46.01
63.30
47.21
52.20
72.02
52.82
58.53
80.59
HigherHRNet [4]
HRNet-W32
67.66
72.38
43.71
48.15
64.60
35.86
40.50
53.00
43.21
47.24
63.87
48.63
53.06
71.88
53.95
59.14
79.74
HigherHRNet [4]
HRNet-W48
68.51
73.07
44.91
49.17
65.55
38.04
42.82
55.52
43.79
47.44
63.91
49.53
53.68
72.30
55.00
59.86
80.28
DEKR [10]
HRNet-W32
68.64
73.49
45.01
50.11
65.57
36.67
42.17
53.42
45.40
50.11
66.13
49.78
54.70
72.52
54.57
60.12
79.49
DEKR [10]
HRNet-W48
71.37
76.23
46.30
51.46
64.88
38.91
44.61
54.52
44.79
49.37
62.76
51.72
56.70
72.47
56.77
62.57
79.54

PRTR [20]
Res50
67.34
74.87
45.93
54.21
68.20
38.05
46.56
56.50
47.81
56.04
71.01
49.14
57.27
72.97
54.29
62.48
80.62
PRTR [20]
Res101
68.95
76.36
48.02
56.36
69.65
40.58
49.20
58.85
49.73
58.11
72.13
51.11
59.18
74.13
55.98
64.15
81.20
PRTR [20]
HRNet-W32
71.71
78.30
51.21
58.65
71.42
43.70
51.36
60.94
53.06
60.53
74.00
54.37
61.56
75.82
58.75
66.12
81.93
Poseur [25]
MobileNetV2
70.55
76.19
49.31
55.12
69.89
39.64
45.46
56.19
53.97
59.64
76.51
51.89
57.80
73.55
56.56
62.55
80.17
Poseur [25]
Res50
74.22
79.59
53.79
59.57
72.47
45.49
51.45
61.29
56.74
62.29
76.45
56.60
62.41
76.26
61.40
67.28
82.72
Poseur [25]
HRNet-W32
75.52
80.65
55.91
61.53
74.04
47.45
53.33
62.84
58.17
63.59
77.03
59.56
65.09
78.87
63.57
69.26
84.17
Poseur [25]
HRNet-W48
77.62
82.33
59.97
65.03
77.26
52.31
57.60
67.39
60.61
65.57
78.09
64.22
69.11
82.75
68.26
73.41
87.95
Poseur [25]
HRFormer-T
73.26
78.71
51.92
57.72
70.87
42.56
48.50
58.09
54.56
60.17
74.47
55.97
61.76
76.40
59.95
65.90
81.83
Poseur [25]
HRFormer-S
75.49
80.78
55.95
61.79
74.12
47.69
53.87
63.18
58.21
63.83
77.11
59.47
65.19
78.78
63.40
69.27
83.99
Poseur [25]
HRFormer-B
77.97
82.95
61.84
67.23
79.32
54.48
60.18
69.88
63.27
68.52
81.15
65.54
70.73
84.07
68.53
74.05
87.90
Poseur [25]
ViT-B
76.72
81.92
62.17
67.54
81.03
54.61
60.24
71.19
64.83
69.95
84.51
65.11
70.44
84.87
67.99
73.52
88.63

Evaluation Protocols.
We utilize public checkpoints and settings for our evaluations. For most
methods, we employ the MMPose open-source framework [5] and its provided public checkpoints.
However, for Poseur [25], PRTR [20], HigherHRNet [4], TransPose [42], and ViTPose [39], the
MMPose framework does not offer a complete setup and checkpoints. Therefore, we use the official
repositories open-sourced by their authors. We standardize the evaluation by exploring common
configurations across different methods, such as backbone architecture, data augmentation, input
resolution, pre-training, and post-processing. To ensure a comprehensive evaluation, we report
metrics for each corruption type by averaging results over five severity levels.

4.2
Robustness Analysis

Table 1 presents the results of 15 methods and their 60 variants evaluated on the COCO-C dataset
under four different corruption scenarios. The findings reveal that all models, regardless of being
top-down or bottom-up, heatmap-based, regression-based, or classification-based, experience varying
degrees of performance degradation across different corruption types. Figure 3 shows the corruption
robustness of 8 representative models on the COCO dataset in terms of mRR (%).

The overall relative robustness of models against all corruptions is strongly correlated with their
performance on original clean images, as shown in Figure 4a. In Table 1, models that perform better
on clean images, such as ViTPose-L and ViTPose-H [39], tend to exhibit the best robustness under
corrupted conditions. A deeper analysis of per-severity error rates, illustrated in Figure 5, supports
this conclusion. For instance, ViTPose-H [39], with a mAP of 78.84, demonstrates higher corruption
robustness than DEKR HRNet-W32 [10], which has a mAP of 68.64, across all severity levels. As the
severity level increases, all models show a greater degradation in corruption robustness, as indicated
by the mRR(%) values.

7
```

[EXTRACTION_LIMITATION: Table 1 on physical PDF page 007: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 008

```text
Figure 5: Per-Severity Error Analysis: The mRR (%) results for 10 representative methods on the
COCO-C dataset, with higher severity levels indicating greater degrees of corruption.

mRR

mRR

mRR

80
100

80
100

80
100

60

60

60

40

40

40

0
20

0
20

20

0

Motion

Gauss

Impul

Pixel

JPEG

Quant

Bright

Dark

Contr

Mask

Motion

Gauss

Impul

Pixel

JPEG

Quant

Bright

Dark

Contr

Mask

Motion

Gauss

Impul

Pixel

JPEG

Quant

Bright

Dark

Contr

Mask

(a) COCO-C

(b) OCHuman-C

(c) AP10K-C

Figure 6: Averaged mRR values of all models across various corruptions for each dataset.

Table 2: Evaluation results of heatmap-based and regression-based methods on the COCO-C dataset
under Mask corruption. Metrics are calculated on corrupted images, except for “Clean mAP”, which
is measured on the original images. The best and second-best results in each column are highlighted
in bold and underline, respectively.

Model
Backbone
Clean mAP
mAP
AP .5
AP .75
AP (M)
AP (L)
AR
AR .5
AR .75
AR (M)
AR (L)
mRR

ViTPose [39]
ViT-L
78.18
66.43
84.68
72.30
56.93
80.96
72.08
89.13
77.23
61.79
86.43
84.97
ViTPose [39]
ViT-H
78.84
66.93
84.91
72.55
57.02
82.01
72.37
89.17
77.28
61.72
87.23
84.89

Poseur [25]
HRFormer-B
77.97
68.53
85.95
74.37
60.47
80.90
74.05
89.88
79.10
65.14
86.52
87.90
Poseur [25]
ViT-B
76.72
67.99
85.69
74.57
60.38
80.34
73.52
90.10
79.22
65.08
85.43
88.63

Comparison of Corruption Types.
Table 1 shows the performance decline of various methods
across different corruption types. Robustness against each corruption type is closely correlated to
the clean AP, except in the mask category. Notably, for regression methods like PRTR [20] and
Poseur [25], despite their lower clean mAP compared to ViTPose [39], they outperform ViTPose and
show higher robustness in the presence of mask corruption. Table 2 provides a detailed comparison of
two heatmap-based models (i.e., ViTPose with the ViT-L and ViT-H backbones) and two regression-
based models (i.e., Poseur with the HRFormer-B and ViT-B backbones) under mask corruption.
Generally, regression-based models excel over heatmap-based ones under mask corruption across
most metrics, even though the reverse is true for clean images. This is possible because regression-
based methods, by directly predicting coordinates, can better integrate global context information,
aiding in the resolution of ambiguities and occlusions.

In Figure 6a, we show the averaged mRR values of all models on the COCO-C dataset for each
corruption type. Motion blur, Gaussian noise, and Impulse Noise cause the most significant perfor-
mance degradation, while Brightness and Mask corruptions have a milder impact. This difference is
likely because images with abundant global context support pose estimation models more effectively.
Local corruptions like masks, which maintain most of the contextual information, lead to smaller
performance drops compared to global corruptions like motion blur and Gaussian noise. Although

8
```

[EXTRACTION_LIMITATION: physical PDF page 008: ROTATED_TEXT]

### Detected grid for Table 2

| Model Backbone Clean mAP mAP AP .5 AP .75 AP (M) AP (L) AR AR .5 AR .75 AR (M) AR (L) mRR |  |
| --- | --- |
| ViTPose [39] ViT-L 78.18<br>ViTPose [39] ViT-H 78.84 | 66.43 84.68 72.30 56.93 80.96 72.08 89.13 77.23 61.79 86.43 84.97<br>66.93 84.91 72.55 57.02 82.01 72.37 89.17 77.28 61.72 87.23 84.89 |
| Poseur [25] HRFormer-B 77.97<br>Poseur [25] ViT-B 76.72 | 68.53 85.95 74.37 60.47 80.90 74.05 89.88 79.10 65.14 86.52 87.90<br>67.99 85.69 74.57 60.38 80.34 73.52 90.10 79.22 65.08 85.43 88.63 |

## PDF Page 009

```text
Table 3: Robustness benchmark results for the OCHuman-C dataset, with mRR values shown as
percentages (%). Bold indicates the best in each column, while the top score for each metric across
four corruption sets is highlighted with a unique background color.

Method
Backbone
Clean
Overall Robustness
Blur & Noise
Compression & Color
Lightning
Mask
mAP
mAR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR

SimpleBaseline [38]
Res50
54.76
59.30
50.04
55.03
91.37
48.10
53.35
87.84
51.74
56.52
94.48
48.80
53.91
89.11
54.45
59.01
99.44
SimpleBaseline [38]
Res101
55.79
60.64
51.26
56.33
91.87
49.29
54.55
88.34
53.19
58.03
95.34
49.87
55.07
89.38
55.52
60.33
99.52
SimpleBaseline [38]
Res152
56.97
61.53
52.44
57.30
92.05
50.56
55.62
88.74
54.42
59.08
95.52
50.99
55.95
89.50
56.52
61.03
99.20
ViTPose [39]
ViT-S
58.75
62.92
54.23
58.82
92.31
52.47
57.24
89.30
55.77
60.15
94.93
53.19
57.91
90.53
58.09
62.28
98.87
ViTPose [39]
ViT-B
61.03
65.12
56.61
61.15
92.75
54.92
59.52
89.98
58.00
62.40
95.03
55.71
60.39
91.28
60.19
64.58
98.62
ViTPose [39]
ViT-L
66.08
69.48
62.20
66.09
94.13
60.73
64.69
91.90
63.43
67.20
95.98
61.36
65.36
92.86
65.46
69.20
99.06
ViTPose [39]
ViT-H
67.85
71.04
64.28
67.74
94.73
62.65
66.23
92.33
65.61
68.98
96.70
63.50
67.06
93.58
67.50
70.61
99.47

Table 4: Robustness benchmark results for the AP10K-C dataset, with mRR values shown as
percentages (%). Bold indicates the best in each column, while the top score for each metric across
four corruption sets is highlighted with a unique background color.

Method
Backbone
Clean
Overall Robustness
Blur & Noise
Compression & Color
Lightning
Mask
mAP
mAR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR

SimpleBaseline [38]
Res50
68.06
71.77
49.47
53.51
72.68
43.16
47.33
63.41
58.87
62.76
86.50
43.84
48.0
64.41
57.08
60.91
83.87
SimpleBaseline [38]
Res101
68.27
71.92
50.12
53.99
73.42
44.85
48.90
65.69
59.38
63.16
86.98
43.73
47.48
64.05
57.34
61.29
83.99
ViTPose [39]
ViT-B
75.99
79.41
62.68
66.34
82.49
59.78
63.59
78.67
68.63
72.18
90.32
58.76
62.30
77.34
65.31
69.16
85.95
ViTPose [39]
ViT-L
79.60
82.63
69.04
72.53
86.74
66.21
69.80
83.18
73.37
76.71
92.18
67.47
70.95
84.76
69.31
72.92
87.07

brightness is a global corruption, overexposure does not substantially diminish contextual information,
resulting in better robustness against this type of corruption.

Comparison on Different Datasets.
Both COCO-C and OCHuman-C are human pose datasets,
but the robustness of pose estimation models to corruption on them differs significantly. As shown
in Table 3 and Figure 6b, models exhibit higher overall robustness on OCHuman-C. This is likely
because models were tested directly on OCHuman-C without prior training, resulting in a naturally
lower clean mAP. While models on both datasets show similar insensitivity to changes in brightness,
OCHuman-C models demonstrate notable improvements in robustness against mask and motion
blur corruptions. This is probably due to OCHuman-C’s high level of occlusion from multi-person
interactions, making additional mask and blur corruptions less impactful.

In animal pose estimation, as validated in Table 4, models show less sensitivity to image compression
corruptions like pixelate and JPEG compression on the AP10K-C dataset. However, they suffer
significant performance drops under contrast changes. This likely occurs because the monochromatic
skin and fur of animals make these pixel-level losses less impactful. Furthermore, the similarity
between animal coloration and natural environments results in poor performance under low-light
conditions, such as dark and contrast corruptions.

4.3
Robustness Enhancement

In this section, we examine various enhancement factors to improve the corruption robustness of pose
estimation models, aiming to offer valuable insights for training robust pose estimation models.

Impact of Backbones.
To assess the robustness of various architectural designs, we conducted
a thorough evaluation across multiple backbones, as detailed in Table 1. Our findings reveal that
models utilizing vision transformer (ViT) backbones, including HRFormer [46] and ViTPose [39],
consistently outperform CNN-based counterparts. As shown in Tables 1, 3, 4, the best and second
best models on clean images and overall corruption robustness are all ViT-based. Specifically,
ViTPose [39] with the ViT-H backbone achieves an impressive 78.84 mAP on clean images and 65.02
mAP on corrupted images, significantly outperforming other models. Notably, when comparing
methods available with both CNN and vision transformer backbones, such as Poseur [25], the
transformer backbone (ViT-B) exhibits superior performance over the CNN ones in both mAP and
mRR under corruptions, underscoring its significant advantage in robustness. In summary, ViT
backbones are more promising for achieving top performance in pose estimation. The advantage
stems from the scalability of vision transformer models, which can be easily expanded in terms of
layers, hidden units, and attention heads [49, 35, 8]. This scalability enhances the representation
capability of large models, enabling them to effectively learn from extensive and intricate datasets,
thereby achieving superior performance. In contrast, CNN-based methods often face performance
limitations with increasing layer depth. For example, in Table 1, MSPN [21] and RSN [2] use

9
```

### Detected grid for Table 3

| Method Backbone | Clean<br>mAP mAR | Overall Robustness<br>mAP mAR mRR | Blur &amp; Noise<br>mAP mAR mRR | Compression &amp; Color<br>mAP mAR mRR | Lightning<br>mAP mAR mRR | Mask<br>mAP mAR mRR |
| --- | --- | --- | --- | --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H | 54.76 59.30<br>55.79 60.64<br>56.97 61.53<br>58.75 62.92<br>61.03 65.12<br>66.08 69.48<br>67.85 71.04 | 50.04 55.03 91.37<br>51.26 56.33 91.87<br>52.44 57.30 92.05<br>54.23 58.82 92.31<br>56.61 61.15 92.75<br>62.20 66.09 94.13<br>64.28 67.74 94.73 | 48.10 53.35 87.84<br>49.29 54.55 88.34<br>50.56 55.62 88.74<br>52.47 57.24 89.30<br>54.92 59.52 89.98<br>60.73 64.69 91.90<br>62.65 66.23 92.33 | 51.74 56.52 94.48<br>53.19 58.03 95.34<br>54.42 59.08 95.52<br>55.77 60.15 94.93<br>58.00 62.40 95.03<br>63.43 67.20 95.98<br>65.61 68.98 96.70 | 48.80 53.91 89.11<br>49.87 55.07 89.38<br>50.99 55.95 89.50<br>53.19 57.91 90.53<br>55.71 60.39 91.28<br>61.36 65.36 92.86<br>63.50 67.06 93.58 | 54.45 59.01 99.44<br>55.52 60.33 99.52<br>56.52 61.03 99.20<br>58.09 62.28 98.87<br>60.19 64.58 98.62<br>65.46 69.20 99.06<br>67.50 70.61 99.47 |

### Detected grid for Table 4

| Method Backbone | Clean<br>mAP mAR | Overall Robustness<br>mAP mAR mRR | Blur &amp; Noise<br>mAP mAR mRR | Compression &amp; Color<br>mAP mAR mRR | Lightning<br>mAP mAR mRR | Mask<br>mAP mAR mRR |
| --- | --- | --- | --- | --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L | 68.06 71.77<br>68.27 71.92<br>75.99 79.41<br>79.60 82.63 | 49.47 53.51 72.68<br>50.12 53.99 73.42<br>62.68 66.34 82.49<br>69.04 72.53 86.74 | 43.16 47.33 63.41<br>44.85 48.90 65.69<br>59.78 63.59 78.67<br>66.21 69.80 83.18 | 58.87 62.76 86.50<br>59.38 63.16 86.98<br>68.63 72.18 90.32<br>73.37 76.71 92.18 | 43.84 48.0 64.41<br>43.73 47.48 64.05<br>58.76 62.30 77.34<br>67.47 70.95 84.76 | 57.08 60.91 83.87<br>57.34 61.29 83.99<br>65.31 69.16 85.95<br>69.31 72.92 87.07 |

## PDF Page 010

```text
Table 5: Evaluation results of different input resolutions and post processing on COCO-C dataset.

(a) Input resolution

(b) Post-processing.

Method
Backbone
Input size
Clean mAP
Corr mAP
mRR (%)

Method
Backbone
Post Processing
Clean mAP
Corr mAP
mRR (%)

SimpleBaseline [38]
Res50
256x192
71.82
52.32
72.84
SimpleBaseline [38]
Res50
384x288
73.06
51.16
70.03

HRNet [33]
HRNet-W32
-
74.90
56.33
75.20
HRNet [33]
HRNet-W32
UDP
76.11
57.22
75.18
HRNet [33]
HRNet-W32
DARK
75.72
57.00
75.28

SimpleBaseline [38]
Res152
256x192
73.59
54.84
74.53
SimpleBaseline [38]
Res152
384x288
75.07
55.28
73.64

HRNet [33]
HRNet-W48
-
75.58
57.52
76.10
HRNet [33]
HRNet-W48
UDP
76.76
58.23
75.87
HRNet [33]
HRNet-W48
DARK
76.38
58.01
75.95

HRNet [33]
HRNet-W32
256x192
74.90
56.33
75.2
HRNet [33]
HRNet-W32
384x288
76.09
57.25
75.23

HRNet [33]
HRNet-W48
256x192
75.58
57.52
76.10
HRNet [33]
HRNet-W48
384x288
76.71
57.68
75.20

Table 6: Evaluation results of ViTPose (ViT-B) with different pretraining datasets on COCO-C
dataset.

Pretrain Datasets
Clean mAP
Corr mAP
mRR (%)

COCO [23]
75.75
59.50
78.55

COCO + AIC [37] + MPII [1]
77.08 (1.33 ↑)
60.60 (1.10 ↑)
78.62 (0.07 ↑)
COCO + AIC [37] + MPII [1] + CrowdPose [19]
77.51 (1.76 ↑)
60.91 (1.41 ↑)
78.59 (0.04 ↑)
COCO + AIC [37] + MPII [1] + AP10K [45] + APT36K [43] + WholeBody [14]
76.99 (1.24 ↑)
60.74 (1.24 ↑)
78.90 (0.35 ↑)

stacked basic blocks to increase model capacity but show limited robustness, particularly in terms of
corruption resilience.

Impact of Input Resolutions.
It has been shown that training on high-resolution images leads
to the acquisition of more generalized and robust features, thereby improving performance under
corruptions [16]. However, our investigation, detailed in Table 5a, examining two input sizes
(256×192 and 384×288) across four models (i.e., SimpleBaseline [38] with the Res50 and Res152
backbones and HRNet [33] with the HRNet-W32 and HRNet-W48 backbones), reveals subtle
distinctions. While larger input resolutions indeed enhance mean average precision (mAP) on both
clean and corrupted images, the relative improvement under corruptions is not as pronounced as
on clean images, leading to a lower mean relative rank (mRR) value. Consequently, increasing
input resolution enhances model performance on clean images but also increases susceptibility to
corruptions.

Impact of Post-processing.
We investigate the impact of two commonly used post-processing
techniques for top-down methods, UDP [13] and DARK [50]. The results are presented in Table 5b.
We evaluate two models, HRNet W32 and HRNet W48, trained on COCO [23] and tested on the
COCO-C dataset, both with and without post-processing. The findings indicate that while post-
processing techniques effectively improve the mAP on both clean and corrupted images, there is a
slight degradation in corruption robustness as measured by mRR values.

Impact of Training on Multiple Datasets.
Training on diverse datasets has long been acknowl-
edged as an effective strategy for enhancing model generalization and robustness. Exposure to a wider
range of data during training enables models to learn more generalized features, thereby enhancing
performance on unseen data. To investigate the impact of pre-training datasets on corruption robust-
ness, we trained ViTPose (ViT-B) [39] on various dataset combinations, including COCO [23], AI
Challenger (AIC) [37], MPII [1], CrowdPose [19], AP10K [45], APT36K [43], and WholeBody [14].

Table 6 shows that training on multiple datasets enhances both mAP and mRR under corruptions
compared to using a single COCO dataset (Row 1). However, we observed that more datasets do not
always yield better results: the type and distribution of data also play a crucial role. For instance,
when comparing Row 3 and Row 4, we found that crowd pose data (CrowdPose [19]) significantly
improved mAP on both clean and corrupted images more than animal pose data (AP10K [45]) and
whole-body pose data (WholeBody [14]). However, the latter achieved a higher mRR, indicating a
greater improvement in robustness against corruptions relative to clean images.

Impact of Data Augmentation.
We investigated the impact of data augmentation during training to
enhance robustness against diverse natural corruptions. Utilizing the state-of-the-art ViTPose model
(ViT-B) as our base, we employed four augmentation sets: blur and noise (A), compression and color

10
```

### Detected grid for Table 5

|  | (a) Input resolution |  |  |  |  |  | (b) Post-processing. |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Method | Backbone | Input size | Clean mAP | Corr mAP | mRR (%) | Method | Backbone | Post Processing | Clean mAP Corr mAP | mRR (%) |
| SimpleBaseline [38]<br>SimpleBaseline [38] | Res50<br>Res50 | 256x192<br>384x288 | 71.82<br>73.06 | 52.32<br>51.16 | 72.84<br>70.03 | HRNet [33]<br>HRNet [33] | HRNet-W32<br>HRNet-W32 | -<br>UDP | 74.90 56.33<br>76.11 57.22 | 75.20<br>75.18 |
| SimpleBaseline [38] | Res152 | 256x192 | 73.59 | 54.84 | 74.53 | HRNet [33] | HRNet-W32 | DARK | 75.72 57.00 | 75.28 |
| SimpleBaseline [38] | Res152 | 384x288 | 75.07 | 55.28 | 73.64 | HRNet [33] | HRNet-W48 | - | 75.58 57.52 | 76.10 |
| HRNet [33]<br>HRNet [33] | HRNet-W32<br>HRNet-W32 | 256x192<br>384x288 | 74.90<br>76.09 | 56.33<br>57.25 | 75.2<br>75.23 | HRNet [33]<br>HRNet [33] | HRNet-W48<br>HRNet-W48 | UDP<br>DARK | 76.76 58.23<br>76.38 58.01 | 75.87<br>75.95 |
| HRNet [33]<br>HRNet [33] | HRNet-W48<br>HRNet-W48 | 256x192<br>384x288 | 75.58<br>76.71 | 57.52<br>57.68 | 76.10<br>75.20 |  |  |  |  |  |

### Detected grid for Table 6

| Pretrain Datasets | Clean mAP Corr mAP mRR (%) |
| --- | --- |
| COCO [23] 75.75 59.50 78.55 |  |
| COCO + AIC [37] + MPII [1]<br>COCO + AIC [37] + MPII [1] + CrowdPose [19]<br>COCO + AIC [37] + MPII [1] + AP10K [45] + APT36K [43] + WholeBody [14] | 77.08 (1.33 ↑) 60.60 (1.10 ↑) 78.62 (0.07 ↑)<br>77.51 (1.76 ↑) 60.91 (1.41 ↑) 78.59 (0.04 ↑)<br>76.99 (1.24 ↑) 60.74 (1.24 ↑) 78.90 (0.35 ↑) |

## PDF Page 011

```text
Table 7: Performance evaluation of ViTPose (ViT-B) on COCO-C dataset with varied data augmen-
tations. A: blur and noise, B: compression and color alteration, C: lighting adjustments, and D:
occlusion with dropout.

Aug Set
Clean
Overall Robustness
Blur & Noise
Compression & Color
Lightning
Mask
mAP
mAR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR
mAP
mAR
mRR

-
75.75
80.99
59.50
65.13
78.55
52.45
58.38
69.25
63.0
68.32
83.17
61.91
67.53
81.73
62.90
68.62
83.04

A
75.81
81.08
60.16
65.79
79.35
53.76
59.67
70.91
63.53
68.86
83.80
62.16
67.82
82.00
63.20
68.91
83.37
B
76.10
81.35
60.75
66.33
79.83
53.89
59.81
70.82
63.94
69.20
84.03
63.26
68.82
83.14
64.18
69.84
84.34
C
75.83
81.02
61.01
66.53
80.46
53.74
59.56
70.87
64.11
69.35
84.54
64.17
69.60
84.62
64.06
69.78
84.48
D
75.79
81.10
60.51
66.15
79.84
53.07
59.01
70.03
63.61
68.98
83.94
62.68
68.31
82.71
66.98
72.63
88.38
AB
76.01
81.26
61.24
66.76
80.56
54.86
60.59
72.17
64.34
69.56
84.65
63.60
69.15
83.67
63.99
69.66
84.18
ABC
76.00
81.22
62.05
67.55
81.65
55.25
60.99
72.69
64.82
70.07
85.28
65.28
70.71
85.89
64.52
70.23
84.89
ABCD
75.76
81.05
62.49
67.97
82.48
55.46
61.13
73.20
64.97
70.25
85.76
65.41
70.85
86.34
67.32
72.96
88.86

alteration (B), lighting adjustments (C), and occlusion with dropout (D). Detailed configurations for
each set are available in the Appendix.

Initially, we individually applied each augmentation set. As illustrated in Table 7, each augmentation
set notably improved robustness metrics against corresponding corruptions. For instance, Corrupted
mAP and mRR on motion blur increased from 59.50 and 78.55 to 60.16 and 79.35, respectively,
with the application of blur and noise augmentations during training. Furthermore, by progressively
combining more augmentation techniques (from A to a combination of A, B, C, and D), performance
substantially surpassed the baseline, showcasing the cumulative effect of multiple augmentations on
robustness.

5
Conclusion

In this study, we performed a thorough robustness benchmark for pose estimation models across
diverse real-world corruptions. We assessed 60 models derived from 15 leading pose estimation meth-
ods, covering human and animal bodies across three representative datasets: COCO-C, OCHuman-C,
and AP10K-C datasets. Our findings offer crucial insights into model reliability under corruptions
and highlight key factors that can improve robustness and generalization. We hope this study could
facilitate the development of more resilient and effective pose models and training methodologies.

References

[1] Mykhaylo Andriluka, Leonid Pishchulin, Peter Gehler, and Bernt Schiele. 2d human pose estimation: New

benchmark and state of the art analysis. In Proceedings of the IEEE Conference on computer Vision and
Pattern Recognition, pages 3686–3693, 2014. 1, 10

[2] Yuanhao Cai, Zhicheng Wang, Zhengxiong Luo, Binyi Yin, Angang Du, Haoqian Wang, Xiangyu Zhang,

Xinyu Zhou, Erjin Zhou, and Jian Sun. Learning delicate local representations for multi-person pose
estimation. In Computer Vision–ECCV 2020: 16th European Conference, Glasgow, UK, August 23–28,
2020, Proceedings, Part III 16, pages 455–472. Springer, 2020. 1, 2, 3, 6, 7, 9, 18, 19, 20

[3] Pengguang Chen, Shu Liu, Hengshuang Zhao, and Jiaya Jia. Gridmask data augmentation. arXiv preprint

arXiv:2001.04086, 2020. 3

[4] Bowen Cheng, Bin Xiao, Jingdong Wang, Honghui Shi, Thomas S Huang, and Lei Zhang. Higherhrnet:

Scale-aware representation learning for bottom-up human pose estimation. In Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition, pages 5386–5395, 2020. 1, 3, 6, 7, 18, 19, 20

[5] MMPose Contributors. Openmmlab pose estimation toolbox and benchmark. https://github.com/

open-mmlab/mmpose, 2020. 7

[6] Ekin D Cubuk, Barret Zoph, Dandelion Mane, Vijay Vasudevan, and Quoc V Le. Autoaugment: Learning

augmentation strategies from data. In Proceedings of the IEEE/CVF conference on computer vision and
pattern recognition, pages 113–123, 2019. 3

[7] Terrance DeVries and Graham W Taylor. Improved regularization of convolutional neural networks with

cutout. arXiv preprint arXiv:1708.04552, 2017. 3

[8] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas

Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, et al. An image is

11
```

### Detected grid for Table 7

| Aug Set | Clean<br>mAP mAR | Overall Robustness<br>mAP mAR mRR | Blur &amp; Noise<br>mAP mAR mRR | Compression &amp; Color<br>mAP mAR mRR | Lightning<br>mAP mAR mRR | Mask<br>mAP mAR mRR |
| --- | --- | --- | --- | --- | --- | --- |
| - | 75.75 80.99 | 59.50 65.13 78.55 | 52.45 58.38 69.25 | 63.0 68.32 83.17 | 61.91 67.53 81.73 | 62.90 68.62 83.04 |
| A<br>B<br>C<br>D<br>AB<br>ABC<br>ABCD | 75.81 81.08<br>76.10 81.35<br>75.83 81.02<br>75.79 81.10<br>76.01 81.26<br>76.00 81.22<br>75.76 81.05 | 60.16 65.79 79.35<br>60.75 66.33 79.83<br>61.01 66.53 80.46<br>60.51 66.15 79.84<br>61.24 66.76 80.56<br>62.05 67.55 81.65<br>62.49 67.97 82.48 | 53.76 59.67 70.91<br>53.89 59.81 70.82<br>53.74 59.56 70.87<br>53.07 59.01 70.03<br>54.86 60.59 72.17<br>55.25 60.99 72.69<br>55.46 61.13 73.20 | 63.53 68.86 83.80<br>63.94 69.20 84.03<br>64.11 69.35 84.54<br>63.61 68.98 83.94<br>64.34 69.56 84.65<br>64.82 70.07 85.28<br>64.97 70.25 85.76 | 62.16 67.82 82.00<br>63.26 68.82 83.14<br>64.17 69.60 84.62<br>62.68 68.31 82.71<br>63.60 69.15 83.67<br>65.28 70.71 85.89<br>65.41 70.85 86.34 | 63.20 68.91 83.37<br>64.18 69.84 84.34<br>64.06 69.78 84.48<br>66.98 72.63 88.38<br>63.99 69.66 84.18<br>64.52 70.23 84.89<br>67.32 72.96 88.86 |

## PDF Page 012

```text
worth 16x16 words: Transformers for image recognition at scale. In International Conference on Learning
Representations, 2020. 2, 9

[9] Robert Geirhos, Carlos RM Temme, Jonas Rauber, Heiko H Schütt, Matthias Bethge, and Felix A

Wichmann. Generalisation in humans and deep neural networks. Advances in neural information processing
systems, 31, 2018. 3

[10] Zigang Geng, Ke Sun, Bin Xiao, Zhaoxiang Zhang, and Jingdong Wang. Bottom-up human pose estimation

via disentangled keypoint regression. In Proceedings of the IEEE/CVF conference on computer vision and
pattern recognition, pages 14676–14686, 2021. 1, 3, 6, 7, 18, 19, 20

[11] Max Hahn-Klimroth, Tobias Kapetanopoulos, Jennifer Gübert, and Paul Wilhelm Dierkes. Deep learning-

based pose estimation for african ungulates in zoos. Ecology and evolution, 11(11):6015–6032, 2021.
1

[12] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition.

In Proceedings of the IEEE conference on computer vision and pattern recognition, pages 770–778, 2016.
3

[13] Junjie Huang, Zheng Zhu, Feng Guo, and Guan Huang. The devil is in the details: Delving into unbiased

data processing for human pose estimation. In Proceedings of the IEEE/CVF conference on computer
vision and pattern recognition, pages 5700–5709, 2020. 10

[14] Sheng Jin, Lumin Xu, Jin Xu, Can Wang, Wentao Liu, Chen Qian, Wanli Ouyang, and Ping Luo. Whole-

body human pose estimation in the wild. In Computer Vision–ECCV 2020: 16th European Conference,
Glasgow, UK, August 23–28, 2020, Proceedings, Part IX 16, pages 196–214. Springer, 2020. 10

[15] Lingdong Kong, Youquan Liu, Xin Li, Runnan Chen, Wenwei Zhang, Jiawei Ren, Liang Pan, Kai Chen,

and Ziwei Liu. Robo3d: Towards robust and reliable 3d perception against corruptions. In Proceedings of
the IEEE/CVF International Conference on Computer Vision, pages 19994–20006, 2023. 2, 3, 5

[16] Lingdong Kong, Shaoyuan Xie, Hanjiang Hu, Lai Xing Ng, Benoit Cottereau, and Wei Tsang Ooi.

Robodepth: Robust out-of-distribution depth estimation under corruptions. Advances in Neural Information
Processing Systems, 36, 2024. 2, 3, 5, 10

[17] Varun Ravi Kumar, Senthil Yogamani, Hazem Rashed, Ganesh Sitsu, Christian Witt, Isabelle Leang, Stefan

Milz, and Patrick Mäder. Omnidet: Surround view cameras based multi-task visual perception network for
autonomous driving. IEEE Robotics and Automation Letters, 6(2):2830–2837, 2021. 1

[18] Alberto Lamas, Siham Tabik, Antonio Cano Montes, Francisco Pérez-Hernández, Jorge García, Roberto

Olmos, and Francisco Herrera. Human pose estimation for mitigating false negatives in weapon detection
in video-surveillance. Neurocomputing, 489:488–503, 2022. 1

[19] Jiefeng Li, Can Wang, Hao Zhu, Yihuan Mao, Hao-Shu Fang, and Cewu Lu. Crowdpose: Efficient crowded

scenes pose estimation and a new benchmark. In Proceedings of the IEEE/CVF conference on computer
vision and pattern recognition, pages 10863–10872, 2019. 1, 10

[20] Ke Li, Shijie Wang, Xiang Zhang, Yifan Xu, Weijian Xu, and Zhuowen Tu. Pose recognition with cascade

transformers. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,
pages 1944–1953, 2021. 1, 3, 6, 7, 8, 18, 19, 20

[21] Wenbo Li, Zhicheng Wang, Binyi Yin, Qixiang Peng, Yuming Du, Tianzi Xiao, Gang Yu, Hongtao Lu,

Yichen Wei, and Jian Sun. Rethinking on multi-stage networks for human pose estimation. arXiv preprint

arXiv:1901.00148, 2019. 1, 2, 3, 6, 7, 9, 18, 19, 20

[22] Yanjie Li, Sen Yang, Peidong Liu, Shoukui Zhang, Yunxiao Wang, Zhicheng Wang, Wankou Yang, and

Shu-Tao Xia. Simcc: A simple coordinate classification perspective for human pose estimation. In
European Conference on Computer Vision, pages 89–106. Springer, 2022. 1, 2, 3, 6, 7, 18, 19, 20

[23] Tsung-Yi Lin, Michael Maire, Serge Belongie, James Hays, Pietro Perona, Deva Ramanan, Piotr Dollár,

and C Lawrence Zitnick. Microsoft coco: Common objects in context. In Computer Vision–ECCV 2014:
13th European Conference, Zurich, Switzerland, September 6-12, 2014, Proceedings, Part V 13, pages
740–755. Springer, 2014. 1, 4, 5, 6, 10

[24] Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei, Zheng Zhang, Stephen Lin, and Baining Guo. Swin

transformer: Hierarchical vision transformer using shifted windows. In Proceedings of the IEEE/CVF
international conference on computer vision, pages 10012–10022, 2021. 2

12
```

## PDF Page 013

```text
[25] Weian Mao, Yongtao Ge, Chunhua Shen, Zhi Tian, Xinlong Wang, Zhibin Wang, and Anton van den

Hengel. Poseur: Direct human pose regression with transformers. In European conference on computer
vision, pages 72–88. Springer, 2022. 1, 3, 6, 7, 8, 9, 18, 19, 20

[26] Alejandro Newell, Zhiao Huang, and Jia Deng. Associative embedding: End-to-end learning for joint

detection and grouping. Advances in neural information processing systems, 30, 2017. 1, 3, 6, 7, 18, 19, 20

[27] Alejandro Newell, Kaiyu Yang, and Jia Deng. Stacked hourglass networks for human pose estimation. In

European conference on computer vision, pages 483–499. Springer, 2016. 1, 2, 3, 5, 6, 7, 18, 19, 20

[28] Georgios Pavlakos, Luyang Zhu, Xiaowei Zhou, and Kostas Daniilidis. Learning to estimate 3d human

pose and shape from a single color image. In Proceedings of the IEEE conference on computer vision and
pattern recognition, pages 459–468, 2018. 1

[29] Carlos Rodriguez-Pardo and Elena Garces. Neural photometry-guided visual attribute transfer. IEEE

Transactions on Visualization and Computer Graphics, 29(3):1818–1830, 2021. 3

[30] Evgenia Rusak, Lukas Schott, Roland S Zimmermann, Julian Bitterwolf, Oliver Bringmann, Matthias

Bethge, and Wieland Brendel. A simple way to make neural networks robust against diverse image
corruptions. In Computer Vision–ECCV 2020: 16th European Conference, Glasgow, UK, August 23–28,
2020, Proceedings, Part III 16, pages 53–69. Springer, 2020. 3

[31] Mark Sandler, Andrew Howard, Menglong Zhu, Andrey Zhmoginov, and Liang-Chieh Chen. Mobilenetv2:

Inverted residuals and linear bottlenecks. In Proceedings of the IEEE conference on computer vision and
pattern recognition, pages 4510–4520, 2018. 3

[32] Liangchen Song, Gang Yu, Junsong Yuan, and Zicheng Liu. Human pose estimation and its application to

action recognition: A survey. Journal of Visual Communication and Image Representation, 76:103055,
2021. 1

[33] Ke Sun, Bin Xiao, Dong Liu, and Jingdong Wang. Deep high-resolution representation learning for human

pose estimation. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,
pages 5693–5703, 2019. 1, 2, 3, 6, 7, 10, 18, 19, 20

[34] Igor Vasiljevic, Ayan Chakrabarti, and Gregory Shakhnarovich. Examining the impact of blur on recognition

by convolutional networks. arXiv preprint arXiv:1611.05760, 2016. 3

[35] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz

Kaiser, and Illia Polosukhin. Attention is all you need. Advances in neural information processing systems,
30, 2017. 9

[36] Jiahang Wang, Sheng Jin, Wentao Liu, Weizhong Liu, Chen Qian, and Ping Luo. When human pose

estimation meets robustness: Adversarial algorithms and benchmarks. In Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition, pages 11855–11864, 2021. 2, 3, 5

[37] Jiahong Wu, He Zheng, Bo Zhao, Yixin Li, Baoming Yan, Rui Liang, Wenjia Wang, Shipei Zhou, Guosen

Lin, Yanwei Fu, et al. Ai challenger: A large-scale dataset for going deeper in image understanding. arXiv
preprint arXiv:1711.06475, 2017. 10

[38] Bin Xiao, Haiping Wu, and Yichen Wei. Simple baselines for human pose estimation and tracking. In

Proceedings of the European conference on computer vision (ECCV), pages 466–481, 2018. 1, 2, 3, 5, 6, 7,
9, 10, 18, 19, 20, 21

[39] Yufei Xu, Jing Zhang, Qiming Zhang, and Dacheng Tao. Vitpose: Simple vision transformer baselines for

human pose estimation. Advances in Neural Information Processing Systems, 35:38571–38584, 2022. 1, 2,
3, 6, 7, 8, 9, 10, 18, 19, 20, 21

[40] Yufei Xu, Jing Zhang, Qiming Zhang, and Dacheng Tao. Vitpose++: Vision transformer for generic body

pose estimation. IEEE Transactions on Pattern Analysis and Machine Intelligence, 2023. 1, 2, 3

[41] Yufei Xu, Qiming Zhang, Jing Zhang, and Dacheng Tao. Vitae: Vision transformer advanced by exploring

intrinsic inductive bias. Advances in neural information processing systems, 34:28522–28535, 2021. 2

[42] Sen Yang, Zhibin Quan, Mu Nie, and Wankou Yang. Transpose: Keypoint localization via transformer. In

Proceedings of the IEEE/CVF International Conference on Computer Vision, pages 11802–11812, 2021. 1,
2, 3, 6, 7, 18, 19, 20

[43] Yuxiang Yang, Junjie Yang, Yufei Xu, Jing Zhang, Long Lan, and Dacheng Tao. Apt-36k: A large-scale

benchmark for animal pose estimation and tracking. Advances in Neural Information Processing Systems,
35:17301–17313, 2022. 3, 10

13
```

## PDF Page 014

```text
[44] Changqian Yu, Bin Xiao, Changxin Gao, Lu Yuan, Lei Zhang, Nong Sang, and Jingdong Wang. Lite-hrnet:

A lightweight high-resolution network. In Proceedings of the IEEE/CVF conference on computer vision
and pattern recognition, pages 10440–10450, 2021. 6, 7, 18, 19, 20

[45] Hang Yu, Yufei Xu, Jing Zhang, Wei Zhao, Ziyu Guan, and Dacheng Tao. Ap-10k: A benchmark for

animal pose estimation in the wild. In Thirty-fifth Conference on Neural Information Processing Systems
Datasets and Benchmarks Track (Round 2), 2021. 1, 3, 4, 5, 10

[46] Yuhui Yuan, Rao Fu, Lang Huang, Weihong Lin, Chao Zhang, Xilin Chen, and Jingdong Wang. Hrformer:

High-resolution transformer for dense prediction. arXiv preprint arXiv:2110.09408, 2021. 1, 2, 3, 6, 7, 9,
18, 19, 20

[47] Sangdoo Yun, Dongyoon Han, Seong Joon Oh, Sanghyuk Chun, Junsuk Choe, and Youngjoon Yoo.

Cutmix: Regularization strategy to train strong classifiers with localizable features. In Proceedings of the
IEEE/CVF international conference on computer vision, pages 6023–6032, 2019. 3

[48] Runhao Zeng, Xiaoyong Chen, Jiaming Liang, Huisi Wu, Guangzhong Cao, and Yong Guo. Bench-

marking the robustness of temporal action detection models against temporal corruptions. arXiv preprint
arXiv:2403.20254, 2024. 2, 3, 5

[49] Xiaohua Zhai, Alexander Kolesnikov, Neil Houlsby, and Lucas Beyer. Scaling vision transformers. In

Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pages 12104–12113,
2022. 9

[50] Feng Zhang, Xiatian Zhu, Hanbin Dai, Mao Ye, and Ce Zhu. Distribution-aware coordinate representation

for human pose estimation. In Proceedings of the IEEE/CVF conference on computer vision and pattern
recognition, pages 7093–7102, 2020. 10

[51] Hongyi Zhang, Moustapha Cisse, Yann N Dauphin, and David Lopez-Paz. mixup: Beyond empirical risk

minimization. arXiv preprint arXiv:1710.09412, 2017. 3

[52] Jing Zhang, Zhe Chen, and Dacheng Tao. Towards high performance human keypoint detection. Interna-

tional Journal of Computer Vision, 129(9):2639–2662, 2021. 1, 2

[53] Jing Zhang and Dacheng Tao. Empowering things with intelligence: a survey of the progress, challenges,

and opportunities in artificial intelligence of things. IEEE Internet of Things Journal, 8(10):7789–7817,
2020. 1

[54] Qiming Zhang, Yufei Xu, Jing Zhang, and Dacheng Tao. Vitaev2: Vision transformer advanced by

exploring inductive bias for image recognition and beyond. International Journal of Computer Vision,
131(5):1141–1162, 2023. 2

[55] Qiming Zhang, Jing Zhang, Yufei Xu, and Dacheng Tao. Vision transformer with quadrangle attention.

IEEE Transactions on Pattern Analysis and Machine Intelligence, 2024. 2

[56] Song-Hai Zhang, Ruilong Li, Xin Dong, Paul Rosin, Zixi Cai, Xi Han, Dingcheng Yang, Haozhi Huang,

and Shi-Min Hu. Pose2seg: Detection free human instance segmentation. In Proceedings of the IEEE/CVF
conference on computer vision and pattern recognition, pages 889–898, 2019. 1, 4, 5

[57] Xu Zhang, Wen Wang, Zhe Chen, Yufei Xu, Jing Zhang, and Dacheng Tao. Clamp: Prompt-based

contrastive learning for connecting language and animal pose. In Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition, pages 23272–23281, 2023. 3

[58] Ce Zheng, Wenhan Wu, Chen Chen, Taojiannan Yang, Sijie Zhu, Ju Shen, Nasser Kehtarnavaz, and

Mubarak Shah. Deep learning-based human pose estimation: A survey. ACM Computing Surveys,
56(1):1–37, 2023. 1

[59] Zhun Zhong, Liang Zheng, Guoliang Kang, Shaozi Li, and Yi Yang. Random erasing data augmentation.

In Proceedings of the AAAI conference on artificial intelligence, volume 34, pages 13001–13008, 2020. 3

14
```

## PDF Page 015

```text
Table 8: Definitions of corruption and parameters used for each severity level.

Type
Parameters
Level 1
Level 2
Level 3
Level 4
Level 5

Motion Blur
(radius, sigma)
(10, 3)
(15, 5)
(15, 8)
(15, 12)
(20, 15)
Gaussian Noise
sigma
1
2
3
4
6

Impulse Noise
proportion of image pixels
3
6
9
17
27
to replace with noise (%)

Pixelate
proportion of image
60
50
40
30
25
shape to resize (%)
JPEG Compression
JPEG quality (%)
25
18
15
10
7

Color Quant
the number of bits to
5
4
3
2
1
keep for each channel

Brightness
adjustment of value
0.1
0.2
0.3
0.4
0.5
in HSV space
Darkness
adjustment of gamma
0.6
0.5
0.4
0.3
0.2
Contrast
adjustment of std
0.4
0.3
0.2
0.1
0.05

Mask
mask size for COCO-C,
5, 20, 20
10, 25, 25
15, 30, 30
20, 35, 35
25, 40, 40
OCHuman-C, AP10K-C

Appendix

This section outlines the details of corruption types and augmentations in Section A and Section B,
presents additional experimental results in Section C, and discusses the limitations and future work in
Section D.

A
Definition of Corruption and Severity Levels

The severity levels for 10 types of corruptions are detailed in Table 8. These corruptions include:

• Motion Blur: is caused by the fast movement of cameras or subjects, resulting in a blurry
appearance along the direction of motion. This is achieved by using a motion kernel with
varying radius and sigma.

• Gaussian Noise: is implemented by adding random values from a Gaussian distribution
(zero mean, varying sigma) to image pixels, creating different noise levels.

• Impulse Noise: also known as salt-and-pepper noise, is characterized by sporadic white and
black pixels. This is achieved by randomly replacing a percentage of pixels with either black
(0) or white (255) values.

• Pixelate: reduces image quality by grouping blocks of pixels and assigning a single color
value to each block, resulting in a blocky appearance. This is achieved by resizing the image
to a lower resolution and then scaling it back up using nearest-neighbor interpolation.

• JPEG Compression: reduces file size by discarding certain data components, leading to
compression artifacts. This is achieved by saving the image in JPEG format with a quality
setting below 30.

• Color Quant: reduces the number of distinct colors in an image, creating a posterized effect.
This is achieved by reducing the bit depth of each color channel.

• Brightness: uniformly increases the intensity of all pixels. It is implemented in the HSV
space by a constant factor while ensuring values remain within the range of 0 to 255.

• Darkness: uniformly decreases the intensity of all pixels. This is achieved by scaling down
pixel values by a constant factor (gamma) in a normalized space.

• Contrast: alters the difference in luminance or color to enhance object visibility. It is
implemented by scaling the variance of pixel values by a constant factor, while maintaining
the same mean and clipping values to stay within the range of 0 to 255.

• Mask: occludes parts of the image with black (255), simulating occlusion or missing data.

15
```

### Detected grid for Table 8

| Type | Parameters | Level 1 Level 2 Level 3 Level 4 Level 5 |
| --- | --- | --- |
| Motion Blur (radius, sigma) (10, 3) (15, 5) (15, 8) (15, 12) (20, 15)<br>Gaussian Noise sigma 1 2 3 4 6<br>proportion of image pixels<br>Impulse Noise 3 6 9 17 27<br>to replace with noise (%) |  |  |
| Pixelate<br>JPEG Compression<br>Color Quant | proportion of image<br>shape to resize (%)<br>JPEG quality (%)<br>the number of bits to<br>keep for each channel | 60 50 40 30 25<br>25 18 15 10 7<br>5 4 3 2 1 |
| Brightness<br>Darkness<br>Contrast | adjustment of value<br>in HSV space<br>adjustment of gamma<br>adjustment of std | 0.1 0.2 0.3 0.4 0.5<br>0.6 0.5 0.4 0.3 0.2<br>0.4 0.3 0.2 0.1 0.05 |
| Mask | mask size for COCO-C,<br>OCHuman-C, AP10K-C | 5, 20, 20 10, 25, 25 15, 30, 30 20, 35, 35 25, 40, 40 |

## PDF Page 016

```text
Table 9: Definition of augmentation sets.
Augmentation set
Augmentation Types

A: blur and noise
blur, median blur, Gaussian blur,
Gaussian noise, ISO noise, motion blur

B: compression and color alteration
color jitter, image compression, RGB shift,
to gray, pixel dropout, superpixels

random HSV, random brightness,
random contrast, random gamma,
random sun flare, random shadow,
rining overshoot

C: lighting adjustments

D: occlusion with dropout
XY masking, grid dropout, coarse dropout

B
Augmentation Definition

Table 9 provides details of the augmentation types included in each set used in Section 4.3.

C
Experiment Results

We present the detailed results for all models across each corruption type on the three datasets. Results
for the COCO-C dataset are shown in Tables 10, 11, and 12. Tables 13, 14, and 15 show results for
the OCHuman-C dataset. Results for the AP10K-C dataset are listed in Tables 16, 17, and 18. These
results further support the conclusions drawn in Section 4.

D
Limitations and Future Work

While PoseBench offers a comprehensive benchmark for evaluating the robustness of pose estimation
methods, it has several limitations:

• Score of Research Fields. Although we assess 60 pose models, all methods focus solely
on 2D pose estimation from monocular images. Evaluations on 3D skeleton-based pose
estimation models, multi-view 2D images, and videos remain unexplored.
• Limited Exploration on Mask Corruptions. We propose evaluating robustness against
occlusions and data loss by randomly occluding a fixed-size rectangle with zero values.
Future assessments should consider the occlusion’s position, such as covering specific joints.
• Real-World Scenarios. The applied corruptions are simulated, potentially creating a domain
gap between simulated images and real-world corruptions from sensor failures. Collecting
and benchmarking real-world corrupted data is essential for a more comprehensive study of
robustness.

16
```

### Detected grid for Table 9

| Augmentation set | Augmentation Types |
| --- | --- |
| A: blur and noise | blur, median blur, Gaussian blur,<br>Gaussian noise, ISO noise, motion blur |
| B: compression and color alteration | color jitter, image compression, RGB shift,<br>to gray, pixel dropout, superpixels |
| C: lighting adjustments | random HSV, random brightness,<br>random contrast, random gamma,<br>random sun flare, random shadow,<br>rining overshoot |
| D: occlusion with dropout | XY masking, grid dropout, coarse dropout |

## PDF Page 017

```text
Input
ViTPose
SimCC
DEKR
SimpleBaseline

Clean
Motion
Gaussian
Impulse
Pixelate
JPEG
Quant
Bright
Dark
Contrast
Mask

Figure 7: Visualization of human pose estimation results from various methods on the COCO-C
dataset under various corruptions.

17
```

[EXTRACTION_LIMITATION: physical PDF page 017: ROTATED_TEXT]

## PDF Page 018

```text
Table 10: The mAP scores of various models on the COCO-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

Hourglass [27]
Hourglass-52
72.58
52.86
40.64
45.18
45.76
58.00
54.63
58.39
67.88
49.55
49.28
59.34
SimpleBaseline [38]
Res50
71.82
52.32
39.18
46.92
47.27
56.21
53.23
57.71
66.71
48.61
48.30
59.05
SimpleBaseline [38]
Res101
72.78
53.68
40.05
48.92
48.40
57.95
55.01
59.37
68.09
49.40
49.51
60.10
SimpleBaseline [38]
Res152
73.59
54.84
41.14
50.26
50.28
58.67
56.29
60.49
69.08
50.06
51.14
61.03
HRNet [33]
HRNet-W32
74.90
56.33
43.27
50.86
52.13
58.46
56.51
61.16
70.65
52.74
54.86
62.61
HRNet [33]
HRNet-W48
75.58
57.52
43.73
53.05
54.10
59.94
57.73
62.42
71.62
52.61
56.14
63.85
MSPN [21]
MSPN-50
72.28
52.37
39.81
45.44
45.46
57.74
52.60
58.05
67.19
49.58
48.67
59.17
MSPN [21]
2xMSPN-50
75.35
56.71
43.88
50.89
51.01
61.69
56.80
62.09
71.18
52.21
54.23
63.11
MSPN [21]
3xMSPN-50
75.85
58.12
44.48
53.36
53.71
63.34
58.89
63.32
72.03
53.35
55.65
63.12
MSPN [21]
4xMSPN-50
76.49
58.83
44.76
54.66
54.84
64.52
59.75
63.90
72.60
53.64
55.63
64.03
RSN [2]
RSN-18
70.40
51.70
39.96
45.51
45.49
57.54
52.25
56.77
65.65
48.70
48.18
56.94
RSN [2]
RSN-50
72.41
54.36
42.02
49.51
49.57
60.11
54.35
59.21
67.87
50.61
51.29
59.09
RSN [2]
2xRSN-50
74.76
57.70
44.51
53.22
53.30
64.25
58.51
62.50
70.82
53.42
54.56
61.91
RSN [2]
3xRSN-50
75.05
58.19
44.69
54.11
54.03
64.96
60.03
63.20
71.41
53.39
53.69
62.42
TransPose [42]
Res50-A3
71.54
51.54
37.85
45.02
44.84
56.38
52.81
57.20
66.43
48.59
48.12
58.17
TransPose [42]
Res50-A4
72.64
52.67
38.68
45.79
46.02
57.31
54.55
58.42
67.65
49.61
49.45
59.25
TransPose [42]
HRNet-W32
74.17
54.93
40.64
48.68
49.96
58.55
55.24
60.12
69.37
52.36
53.14
61.24
TransPose [42]
HRNet-W48-A4
75.28
56.54
41.93
50.55
51.34
59.78
56.36
61.77
71.10
53.90
55.71
63.00
TransPose [42]
HRNet-W48-A6
75.78
56.90
41.58
51.38
52.32
60.18
57.07
62.07
71.54
53.26
55.97
63.67
HRFormer [46]
HRFormer-S
73.84
54.87
42.03
49.40
50.47
57.05
54.38
59.97
69.27
51.50
53.08
61.54
HRFormer [46]
HRFormer-B
75.37
56.67
43.08
52.07
52.87
58.19
56.53
62.41
71.38
51.72
54.92
63.55
LiteHRNet [44]
LiteHRNet-18
64.16
45.80
36.52
37.04
37.90
53.39
49.05
51.17
59.22
42.48
41.00
50.20
LiteHRNet [44]
LiteHRNet-30
67.54
49.08
38.48
40.42
42.00
55.56
51.95
54.19
63.06
45.57
46.08
53.45
ViTPose [39]
ViT-S
73.92
56.73
41.80
53.35
53.59
61.21
58.60
61.33
70.05
52.61
54.36
60.43
ViTPose [39]
ViT-B
75.75
59.50
43.29
56.97
57.09
63.75
61.30
63.95
72.33
55.03
58.38
62.90
ViTPose [39]
ViT-L
78.18
63.83
45.70
62.95
63.67
67.84
65.49
68.22
75.55
59.02
63.46
66.43
ViTPose [39]
ViT-H
78.84
65.02
46.43
64.71
65.53
69.19
66.97
69.52
76.55
59.81
64.52
66.93
SimCC [22]
Res50
72.07
52.25
38.65
46.67
46.60
56.01
53.28
58.23
67.16
48.43
48.25
59.17
SimCC [22]
MobileNetV2
61.98
41.45
31.58
33.09
33.53
46.49
43.73
46.95
55.75
38.40
36.07
48.89
SimCC [22]
vipnas-mbv3
69.48
50.31
38.29
43.35
44.54
54.82
51.40
55.47
64.63
46.94
47.43
56.23

AE [26]
HRNet-W32
65.55
42.53
33.68
35.82
36.90
40.97
34.51
48.99
59.22
39.51
42.90
52.82
HigherHRNet [4]
HRNet-W32
67.66
43.71
34.35
36.12
37.11
42.64
35.94
51.07
61.07
40.61
44.23
53.95
HigherHRNet [4]
HRNet-W48
68.51
44.91
35.05
39.10
39.96
42.49
36.96
51.91
62.04
41.08
45.48
55.00
DEKR [10]
HRNet-W32
68.64
45.01
33.49
37.56
38.96
44.85
39.00
52.34
62.62
41.52
45.19
54.57
DEKR [10]
HRNet-W48
71.37
46.30
33.79
40.80
42.14
41.79
38.34
54.25
65.03
43.00
47.14
56.77

PRTR [20]
Res50
67.34
45.93
33.72
40.15
40.26
45.88
45.47
52.10
61.39
42.93
43.08
54.29
PRTR [20]
Res101
68.95
48.02
34.73
43.44
43.56
48.62
46.64
53.93
63.19
43.98
46.16
55.98
PRTR [20]
HRNet-W32
71.71
51.21
38.20
45.58
47.32
52.91
49.54
56.73
66.43
47.27
49.41
58.75
Poseur [25]
MobileNetV2
70.55
49.31
38.18
39.82
40.91
54.77
51.61
55.53
64.88
46.24
44.54
56.56
Poseur [25]
Res50
74.22
53.79
40.57
47.87
48.02
56.62
54.15
59.46
68.97
50.57
50.26
61.40
Poseur [25]
HRNet-W32
75.52
55.91
42.93
48.98
50.45
57.62
55.72
61.17
71.17
52.75
54.77
63.57
Poseur [25]
HRNet-W48
77.62
59.97
45.07
55.51
56.34
59.15
56.95
65.73
74.43
57.89
60.35
68.26
Poseur [25]
HRFormer-T
73.26
51.92
39.88
43.39
44.42
54.45
51.52
57.70
67.79
49.82
50.31
59.95
Poseur [25]
HRFormer-S
75.49
55.95
42.65
49.85
50.59
57.90
54.98
61.74
71.06
52.81
54.53
63.40
Poseur [25]
HRFormer-B
77.97
61.84
46.08
58.52
58.84
62.40
60.02
67.38
75.15
59.37
62.11
68.53
Poseur [25]
ViT-B
76.72
62.17
45.96
58.92
58.97
64.39
63.13
66.98
73.89
59.56
61.89
67.99

18
```

### Detected grid for Table 10

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| Hourglass [27] Hourglass-52<br>SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>HRNet [33] HRNet-W32<br>HRNet [33] HRNet-W48<br>MSPN [21] MSPN-50<br>MSPN [21] 2xMSPN-50<br>MSPN [21] 3xMSPN-50<br>MSPN [21] 4xMSPN-50<br>RSN [2] RSN-18<br>RSN [2] RSN-50<br>RSN [2] 2xRSN-50<br>RSN [2] 3xRSN-50<br>TransPose [42] Res50-A3<br>TransPose [42] Res50-A4<br>TransPose [42] HRNet-W32<br>TransPose [42] HRNet-W48-A4<br>TransPose [42] HRNet-W48-A6<br>HRFormer [46] HRFormer-S<br>HRFormer [46] HRFormer-B<br>LiteHRNet [44] LiteHRNet-18<br>LiteHRNet [44] LiteHRNet-30<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H<br>SimCC [22] Res50<br>SimCC [22] MobileNetV2<br>SimCC [22] vipnas-mbv3 | 72.58 52.86<br>71.82 52.32<br>72.78 53.68<br>73.59 54.84<br>74.90 56.33<br>75.58 57.52<br>72.28 52.37<br>75.35 56.71<br>75.85 58.12<br>76.49 58.83<br>70.40 51.70<br>72.41 54.36<br>74.76 57.70<br>75.05 58.19<br>71.54 51.54<br>72.64 52.67<br>74.17 54.93<br>75.28 56.54<br>75.78 56.90<br>73.84 54.87<br>75.37 56.67<br>64.16 45.80<br>67.54 49.08<br>73.92 56.73<br>75.75 59.50<br>78.18 63.83<br>78.84 65.02<br>72.07 52.25<br>61.98 41.45<br>69.48 50.31 | 40.64 45.18 45.76 58.00 54.63 58.39 67.88 49.55 49.28 59.34<br>39.18 46.92 47.27 56.21 53.23 57.71 66.71 48.61 48.30 59.05<br>40.05 48.92 48.40 57.95 55.01 59.37 68.09 49.40 49.51 60.10<br>41.14 50.26 50.28 58.67 56.29 60.49 69.08 50.06 51.14 61.03<br>43.27 50.86 52.13 58.46 56.51 61.16 70.65 52.74 54.86 62.61<br>43.73 53.05 54.10 59.94 57.73 62.42 71.62 52.61 56.14 63.85<br>39.81 45.44 45.46 57.74 52.60 58.05 67.19 49.58 48.67 59.17<br>43.88 50.89 51.01 61.69 56.80 62.09 71.18 52.21 54.23 63.11<br>44.48 53.36 53.71 63.34 58.89 63.32 72.03 53.35 55.65 63.12<br>44.76 54.66 54.84 64.52 59.75 63.90 72.60 53.64 55.63 64.03<br>39.96 45.51 45.49 57.54 52.25 56.77 65.65 48.70 48.18 56.94<br>42.02 49.51 49.57 60.11 54.35 59.21 67.87 50.61 51.29 59.09<br>44.51 53.22 53.30 64.25 58.51 62.50 70.82 53.42 54.56 61.91<br>44.69 54.11 54.03 64.96 60.03 63.20 71.41 53.39 53.69 62.42<br>37.85 45.02 44.84 56.38 52.81 57.20 66.43 48.59 48.12 58.17<br>38.68 45.79 46.02 57.31 54.55 58.42 67.65 49.61 49.45 59.25<br>40.64 48.68 49.96 58.55 55.24 60.12 69.37 52.36 53.14 61.24<br>41.93 50.55 51.34 59.78 56.36 61.77 71.10 53.90 55.71 63.00<br>41.58 51.38 52.32 60.18 57.07 62.07 71.54 53.26 55.97 63.67<br>42.03 49.40 50.47 57.05 54.38 59.97 69.27 51.50 53.08 61.54<br>43.08 52.07 52.87 58.19 56.53 62.41 71.38 51.72 54.92 63.55<br>36.52 37.04 37.90 53.39 49.05 51.17 59.22 42.48 41.00 50.20<br>38.48 40.42 42.00 55.56 51.95 54.19 63.06 45.57 46.08 53.45<br>41.80 53.35 53.59 61.21 58.60 61.33 70.05 52.61 54.36 60.43<br>43.29 56.97 57.09 63.75 61.30 63.95 72.33 55.03 58.38 62.90<br>45.70 62.95 63.67 67.84 65.49 68.22 75.55 59.02 63.46 66.43<br>46.43 64.71 65.53 69.19 66.97 69.52 76.55 59.81 64.52 66.93<br>38.65 46.67 46.60 56.01 53.28 58.23 67.16 48.43 48.25 59.17<br>31.58 33.09 33.53 46.49 43.73 46.95 55.75 38.40 36.07 48.89<br>38.29 43.35 44.54 54.82 51.40 55.47 64.63 46.94 47.43 56.23 |
| AE [26] HRNet-W32<br>HigherHRNet [4] HRNet-W32<br>HigherHRNet [4] HRNet-W48<br>DEKR [10] HRNet-W32<br>DEKR [10] HRNet-W48 | 65.55 42.53<br>67.66 43.71<br>68.51 44.91<br>68.64 45.01<br>71.37 46.30 | 33.68 35.82 36.90 40.97 34.51 48.99 59.22 39.51 42.90 52.82<br>34.35 36.12 37.11 42.64 35.94 51.07 61.07 40.61 44.23 53.95<br>35.05 39.10 39.96 42.49 36.96 51.91 62.04 41.08 45.48 55.00<br>33.49 37.56 38.96 44.85 39.00 52.34 62.62 41.52 45.19 54.57<br>33.79 40.80 42.14 41.79 38.34 54.25 65.03 43.00 47.14 56.77 |
| PRTR [20] Res50<br>PRTR [20] Res101<br>PRTR [20] HRNet-W32<br>Poseur [25] MobileNetV2<br>Poseur [25] Res50<br>Poseur [25] HRNet-W32<br>Poseur [25] HRNet-W48<br>Poseur [25] HRFormer-T<br>Poseur [25] HRFormer-S<br>Poseur [25] HRFormer-B<br>Poseur [25] ViT-B | 67.34 45.93<br>68.95 48.02<br>71.71 51.21<br>70.55 49.31<br>74.22 53.79<br>75.52 55.91<br>77.62 59.97<br>73.26 51.92<br>75.49 55.95<br>77.97 61.84<br>76.72 62.17 | 33.72 40.15 40.26 45.88 45.47 52.10 61.39 42.93 43.08 54.29<br>34.73 43.44 43.56 48.62 46.64 53.93 63.19 43.98 46.16 55.98<br>38.20 45.58 47.32 52.91 49.54 56.73 66.43 47.27 49.41 58.75<br>38.18 39.82 40.91 54.77 51.61 55.53 64.88 46.24 44.54 56.56<br>40.57 47.87 48.02 56.62 54.15 59.46 68.97 50.57 50.26 61.40<br>42.93 48.98 50.45 57.62 55.72 61.17 71.17 52.75 54.77 63.57<br>45.07 55.51 56.34 59.15 56.95 65.73 74.43 57.89 60.35 68.26<br>39.88 43.39 44.42 54.45 51.52 57.70 67.79 49.82 50.31 59.95<br>42.65 49.85 50.59 57.90 54.98 61.74 71.06 52.81 54.53 63.40<br>46.08 58.52 58.84 62.40 60.02 67.38 75.15 59.37 62.11 68.53<br>45.96 58.92 58.97 64.39 63.13 66.98 73.89 59.56 61.89 67.99 |

## PDF Page 019

```text
Table 11: The mAR scores of various models on the COCO-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

Hourglass [27]
Hourglass-52
77.98
58.49
46.10
50.96
51.59
63.33
60.05
63.96
73.29
55.23
55.31
65.06
SimpleBaseline [38]
Res50
77.38
58.18
45.13
53.12
53.46
61.61
58.81
63.43
72.35
54.65
54.42
64.84
SimpleBaseline [38]
Res101
78.28
59.51
46.00
55.02
54.57
63.30
60.46
65.03
73.64
55.42
55.71
65.93
SimpleBaseline [38]
Res152
79.09
60.63
47.05
56.32
56.27
64.04
61.68
66.15
74.69
55.88
57.31
66.95
HRNet [33]
HRNet-W32
80.38
61.93
48.78
56.82
58.14
63.70
61.88
66.64
76.01
58.48
60.52
68.29
HRNet [33]
HRNet-W48
80.85
63.04
49.24
58.95
60.07
65.02
63.04
67.89
76.87
58.27
61.65
69.42
MSPN [21]
MSPN-50
78.80
59.20
46.07
52.65
52.72
64.29
59.29
64.91
73.85
56.69
55.64
65.89
MSPN [21]
2xMSPN-50
81.56
63.32
50.08
57.82
57.99
67.85
63.33
68.72
77.56
59.13
60.98
69.72
MSPN [21]
3xMSPN-50
82.06
64.81
50.83
60.36
60.84
69.50
65.51
69.99
78.35
60.19
62.65
69.85
MSPN [21]
4xMSPN-50
82.62
65.59
51.23
61.93
62.03
70.71
66.32
70.57
78.92
60.69
62.64
70.83
RSN [2]
RSN-18
77.28
58.74
46.26
53.01
52.99
64.25
59.12
63.86
72.54
56.01
55.39
64.02
RSN [2]
RSN-50
79.07
61.41
48.50
57.15
57.24
66.65
61.23
66.17
74.66
57.88
58.55
66.09
RSN [2]
2xRSN-50
81.02
64.45
50.99
60.45
60.54
70.47
65.10
69.10
77.16
60.38
61.61
68.69
RSN [2]
3xRSN-50
81.37
64.91
51.14
61.19
61.20
71.28
66.52
69.82
77.73
60.33
60.69
69.19
TransPose [42]
Res50-A3
77.03
57.19
43.30
50.94
50.76
61.72
58.17
62.71
71.89
54.45
54.11
63.89
TransPose [42]
Res50-A4
77.96
58.26
44.19
51.67
51.89
62.50
59.92
63.86
72.97
55.39
55.36
64.85
TransPose [42]
HRNet-W32
79.45
60.44
46.02
54.55
55.77
63.63
60.51
65.63
74.61
58.07
58.78
66.79
TransPose [42]
HRNet-W48-A4
80.33
61.96
47.33
56.36
57.13
64.83
61.60
67.12
76.17
59.44
61.13
68.50
TransPose [42]
HRNet-W48-A6
80.79
62.47
47.20
57.48
58.40
65.30
62.42
67.52
76.61
58.97
61.66
69.14
HRFormer [46]
HRFormer-S
79.27
60.67
47.70
55.68
56.76
62.38
59.97
65.70
74.81
57.49
59.02
67.21
HRFormer [46]
HRFormer-B
80.67
62.31
48.82
58.15
58.88
63.48
61.95
68.00
76.67
57.45
60.51
69.22
LiteHRNet [44]
LiteHRNet-18
70.45
52.11
42.55
43.62
44.57
59.32
55.10
57.42
65.51
48.97
47.55
56.48
LiteHRNet [44]
LiteHRNet-30
73.61
55.33
44.42
47.17
48.65
61.36
57.88
60.31
69.07
52.05
52.65
59.75
ViTPose [39]
ViT-S
79.24
62.56
47.69
59.62
59.85
66.64
64.15
66.98
75.47
58.42
60.45
66.29
ViTPose [39]
ViT-B
80.99
65.13
49.21
62.90
63.04
68.94
66.60
69.42
77.56
60.71
64.33
68.62
ViTPose [39]
ViT-L
83.43
69.37
51.80
68.58
69.32
73.01
70.64
73.60
80.77
64.63
69.27
72.08
ViTPose [39]
ViT-H
83.92
70.39
52.50
70.14
71.04
74.24
71.99
74.72
81.56
65.15
70.16
72.37
SimCC [22]
Res50
78.16
58.36
45.00
52.83
52.78
61.80
59.10
64.18
73.14
54.71
54.49
65.53
SimCC [22]
MobileNetV2
67.81
47.05
36.72
38.79
39.47
51.82
49.19
52.55
61.58
44.12
41.54
54.71
SimCC [22]
vipnas-mbv3
75.52
56.50
44.22
49.97
51.16
60.54
57.33
61.55
70.65
53.22
53.84
62.54

AE [26]
HRNet-W32
71.12
47.56
39.56
40.95
41.92
45.64
38.43
53.96
64.74
44.45
47.42
58.53
HigherHRNet [4]
HRNet-W32
72.38
48.15
39.93
40.32
41.25
46.82
39.42
55.49
65.88
44.95
48.36
59.14
HigherHRNet [4]
HRNet-W48
73.07
49.17
40.36
43.65
44.46
46.08
40.28
55.94
66.55
45.16
49.32
59.86
DEKR [10]
HRNet-W32
73.49
50.11
40.02
42.62
43.87
49.81
43.39
57.13
67.65
46.72
49.73
60.12
DEKR [10]
HRNet-W48
76.23
51.46
40.33
46.18
47.33
46.41
42.73
58.97
70.03
48.33
51.73
62.57

PRTR [20]
Res50
74.87
54.21
42.07
48.67
48.94
54.27
53.93
59.92
69.36
51.17
51.27
62.48
PRTR [20]
Res101
76.36
56.36
43.17
52.09
52.34
57.39
55.11
61.82
70.97
52.15
54.42
64.15
PRTR [20]
HRNet-W32
78.30
58.65
45.77
53.29
55.02
60.58
57.25
63.75
73.39
54.61
56.68
66.12
Poseur [25]
MobileNetV2
76.19
55.12
43.78
45.70
46.89
60.29
57.42
61.22
70.65
52.31
50.43
62.55
Poseur [25]
Res50
79.59
59.57
46.40
53.88
54.06
62.07
59.78
65.01
74.57
56.58
56.08
67.28
Poseur [25]
HRNet-W32
80.65
61.53
48.68
54.92
56.39
62.97
61.29
66.51
76.39
58.54
60.34
69.26
Poseur [25]
HRNet-W48
82.33
65.03
50.54
60.70
61.57
64.12
62.07
70.52
79.17
62.95
65.22
73.41
Poseur [25]
HRFormer-T
78.71
57.72
45.63
49.43
50.43
60.05
57.22
63.24
73.36
55.88
56.04
65.90
Poseur [25]
HRFormer-S
80.78
61.79
48.71
56.03
56.87
63.46
60.74
67.29
76.48
58.80
60.29
69.27
Poseur [25]
HRFormer-B
82.95
67.23
52.03
64.13
64.37
67.56
65.40
72.61
80.11
64.78
67.29
74.05
Poseur [25]
ViT-B
81.92
67.54
51.75
64.47
64.50
69.40
68.29
72.18
79.00
65.04
67.28
73.52

19
```

### Detected grid for Table 11

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| Hourglass [27] Hourglass-52<br>SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>HRNet [33] HRNet-W32<br>HRNet [33] HRNet-W48<br>MSPN [21] MSPN-50<br>MSPN [21] 2xMSPN-50<br>MSPN [21] 3xMSPN-50<br>MSPN [21] 4xMSPN-50<br>RSN [2] RSN-18<br>RSN [2] RSN-50<br>RSN [2] 2xRSN-50<br>RSN [2] 3xRSN-50<br>TransPose [42] Res50-A3<br>TransPose [42] Res50-A4<br>TransPose [42] HRNet-W32<br>TransPose [42] HRNet-W48-A4<br>TransPose [42] HRNet-W48-A6<br>HRFormer [46] HRFormer-S<br>HRFormer [46] HRFormer-B<br>LiteHRNet [44] LiteHRNet-18<br>LiteHRNet [44] LiteHRNet-30<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H<br>SimCC [22] Res50<br>SimCC [22] MobileNetV2<br>SimCC [22] vipnas-mbv3 | 77.98 58.49<br>77.38 58.18<br>78.28 59.51<br>79.09 60.63<br>80.38 61.93<br>80.85 63.04<br>78.80 59.20<br>81.56 63.32<br>82.06 64.81<br>82.62 65.59<br>77.28 58.74<br>79.07 61.41<br>81.02 64.45<br>81.37 64.91<br>77.03 57.19<br>77.96 58.26<br>79.45 60.44<br>80.33 61.96<br>80.79 62.47<br>79.27 60.67<br>80.67 62.31<br>70.45 52.11<br>73.61 55.33<br>79.24 62.56<br>80.99 65.13<br>83.43 69.37<br>83.92 70.39<br>78.16 58.36<br>67.81 47.05<br>75.52 56.50 | 46.10 50.96 51.59 63.33 60.05 63.96 73.29 55.23 55.31 65.06<br>45.13 53.12 53.46 61.61 58.81 63.43 72.35 54.65 54.42 64.84<br>46.00 55.02 54.57 63.30 60.46 65.03 73.64 55.42 55.71 65.93<br>47.05 56.32 56.27 64.04 61.68 66.15 74.69 55.88 57.31 66.95<br>48.78 56.82 58.14 63.70 61.88 66.64 76.01 58.48 60.52 68.29<br>49.24 58.95 60.07 65.02 63.04 67.89 76.87 58.27 61.65 69.42<br>46.07 52.65 52.72 64.29 59.29 64.91 73.85 56.69 55.64 65.89<br>50.08 57.82 57.99 67.85 63.33 68.72 77.56 59.13 60.98 69.72<br>50.83 60.36 60.84 69.50 65.51 69.99 78.35 60.19 62.65 69.85<br>51.23 61.93 62.03 70.71 66.32 70.57 78.92 60.69 62.64 70.83<br>46.26 53.01 52.99 64.25 59.12 63.86 72.54 56.01 55.39 64.02<br>48.50 57.15 57.24 66.65 61.23 66.17 74.66 57.88 58.55 66.09<br>50.99 60.45 60.54 70.47 65.10 69.10 77.16 60.38 61.61 68.69<br>51.14 61.19 61.20 71.28 66.52 69.82 77.73 60.33 60.69 69.19<br>43.30 50.94 50.76 61.72 58.17 62.71 71.89 54.45 54.11 63.89<br>44.19 51.67 51.89 62.50 59.92 63.86 72.97 55.39 55.36 64.85<br>46.02 54.55 55.77 63.63 60.51 65.63 74.61 58.07 58.78 66.79<br>47.33 56.36 57.13 64.83 61.60 67.12 76.17 59.44 61.13 68.50<br>47.20 57.48 58.40 65.30 62.42 67.52 76.61 58.97 61.66 69.14<br>47.70 55.68 56.76 62.38 59.97 65.70 74.81 57.49 59.02 67.21<br>48.82 58.15 58.88 63.48 61.95 68.00 76.67 57.45 60.51 69.22<br>42.55 43.62 44.57 59.32 55.10 57.42 65.51 48.97 47.55 56.48<br>44.42 47.17 48.65 61.36 57.88 60.31 69.07 52.05 52.65 59.75<br>47.69 59.62 59.85 66.64 64.15 66.98 75.47 58.42 60.45 66.29<br>49.21 62.90 63.04 68.94 66.60 69.42 77.56 60.71 64.33 68.62<br>51.80 68.58 69.32 73.01 70.64 73.60 80.77 64.63 69.27 72.08<br>52.50 70.14 71.04 74.24 71.99 74.72 81.56 65.15 70.16 72.37<br>45.00 52.83 52.78 61.80 59.10 64.18 73.14 54.71 54.49 65.53<br>36.72 38.79 39.47 51.82 49.19 52.55 61.58 44.12 41.54 54.71<br>44.22 49.97 51.16 60.54 57.33 61.55 70.65 53.22 53.84 62.54 |
| AE [26] HRNet-W32<br>HigherHRNet [4] HRNet-W32<br>HigherHRNet [4] HRNet-W48<br>DEKR [10] HRNet-W32<br>DEKR [10] HRNet-W48 | 71.12 47.56<br>72.38 48.15<br>73.07 49.17<br>73.49 50.11<br>76.23 51.46 | 39.56 40.95 41.92 45.64 38.43 53.96 64.74 44.45 47.42 58.53<br>39.93 40.32 41.25 46.82 39.42 55.49 65.88 44.95 48.36 59.14<br>40.36 43.65 44.46 46.08 40.28 55.94 66.55 45.16 49.32 59.86<br>40.02 42.62 43.87 49.81 43.39 57.13 67.65 46.72 49.73 60.12<br>40.33 46.18 47.33 46.41 42.73 58.97 70.03 48.33 51.73 62.57 |
| PRTR [20] Res50<br>PRTR [20] Res101<br>PRTR [20] HRNet-W32<br>Poseur [25] MobileNetV2<br>Poseur [25] Res50<br>Poseur [25] HRNet-W32<br>Poseur [25] HRNet-W48<br>Poseur [25] HRFormer-T<br>Poseur [25] HRFormer-S<br>Poseur [25] HRFormer-B<br>Poseur [25] ViT-B | 74.87 54.21<br>76.36 56.36<br>78.30 58.65<br>76.19 55.12<br>79.59 59.57<br>80.65 61.53<br>82.33 65.03<br>78.71 57.72<br>80.78 61.79<br>82.95 67.23<br>81.92 67.54 | 42.07 48.67 48.94 54.27 53.93 59.92 69.36 51.17 51.27 62.48<br>43.17 52.09 52.34 57.39 55.11 61.82 70.97 52.15 54.42 64.15<br>45.77 53.29 55.02 60.58 57.25 63.75 73.39 54.61 56.68 66.12<br>43.78 45.70 46.89 60.29 57.42 61.22 70.65 52.31 50.43 62.55<br>46.40 53.88 54.06 62.07 59.78 65.01 74.57 56.58 56.08 67.28<br>48.68 54.92 56.39 62.97 61.29 66.51 76.39 58.54 60.34 69.26<br>50.54 60.70 61.57 64.12 62.07 70.52 79.17 62.95 65.22 73.41<br>45.63 49.43 50.43 60.05 57.22 63.24 73.36 55.88 56.04 65.90<br>48.71 56.03 56.87 63.46 60.74 67.29 76.48 58.80 60.29 69.27<br>52.03 64.13 64.37 67.56 65.40 72.61 80.11 64.78 67.29 74.05<br>51.75 64.47 64.50 69.40 68.29 72.18 79.00 65.04 67.28 73.52 |

## PDF Page 020

```text
Table 12: The mRR scores of various models on the COCO-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
mRR (%)
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

Hourglass [27]
Hourglass-52
72.84
56.00
62.26
63.05
79.92
75.27
80.45
93.53
68.28
67.90
81.76
SimpleBaseline [38]
Res50
72.84
54.55
65.32
65.81
78.26
74.11
80.35
92.88
67.68
67.25
82.22
SimpleBaseline [38]
Res101
73.75
55.03
67.21
66.49
79.61
75.58
81.57
93.55
67.87
68.03
82.57
SimpleBaseline [38]
Res152
74.53
55.91
68.31
68.32
79.73
76.49
82.20
93.88
68.03
69.50
82.93
HRNet [33]
HRNet-W32
75.20
57.77
67.90
69.60
78.06
75.45
81.65
94.33
70.41
73.24
83.60
HRNet [33]
HRNet-W48
76.10
57.85
70.18
71.57
79.31
76.38
82.59
94.75
69.61
74.27
84.48
MSPN [21]
MSPN-50
72.46
55.08
62.87
62.89
79.89
72.78
80.32
92.97
68.60
67.34
81.87
MSPN [21]
2xMSPN-50
75.26
58.24
67.53
67.69
81.86
75.37
82.40
94.46
69.29
71.97
83.76
MSPN [21]
3xMSPN-50
76.63
58.65
70.35
70.82
83.50
77.65
83.48
94.97
70.33
73.37
83.22
MSPN [21]
4xMSPN-50
76.92
58.51
71.46
71.69
84.35
78.11
83.54
94.92
70.13
72.72
83.70
RSN [2]
RSN-18
73.44
56.76
64.65
64.61
81.73
74.22
80.64
93.26
69.18
68.45
80.89
RSN [2]
RSN-50
75.08
58.03
68.37
68.46
83.02
75.06
81.77
93.73
69.90
70.84
81.61
RSN [2]
2xRSN-50
77.18
59.54
71.18
71.30
85.94
78.26
83.61
94.73
71.45
72.99
82.82
RSN [2]
3xRSN-50
77.54
59.55
72.10
71.99
86.56
80.00
84.22
95.15
71.14
71.55
83.18
TransPose [42]
Res50-A3
72.04
52.91
62.92
62.68
78.81
73.81
79.95
92.85
67.92
67.26
81.30
TransPose [42]
Res50-A4
72.52
53.25
63.04
63.35
78.90
75.10
80.43
93.14
68.30
68.08
81.57
TransPose [42]
HRNet-W32
74.06
54.79
65.64
67.36
78.94
74.47
81.06
93.53
70.60
71.64
82.57
TransPose [42]
HRNet-W48-A4
75.11
55.70
67.15
68.19
79.41
74.86
82.04
94.44
71.60
74.00
83.68
TransPose [42]
HRNet-W48-A6
75.09
54.87
67.80
69.04
79.41
75.30
81.90
94.40
70.28
73.86
84.01
HRFormer [46]
HRFormer-S
74.31
56.92
66.90
68.35
77.27
73.65
81.22
93.81
69.75
71.88
83.35
HRFormer [46]
HRFormer-B
75.19
57.15
69.08
70.15
77.20
75.00
82.81
94.71
68.61
72.86
84.31
LiteHRNet [44]
LiteHRNet-18
71.39
56.93
57.73
59.07
83.22
76.45
79.76
92.31
66.22
63.90
78.25
LiteHRNet [44]
LiteHRNet-30
72.66
56.97
59.84
62.19
82.25
76.92
80.23
93.36
67.46
68.22
79.14
ViTPose [39]
ViT-S
76.75
56.56
72.17
72.49
82.81
79.28
82.97
94.77
71.17
73.54
81.75
ViTPose [39]
ViT-B
78.55
57.15
75.22
75.37
84.16
80.92
84.42
95.48
72.65
77.07
83.04
ViTPose [39]
ViT-L
81.65
58.45
80.52
81.44
86.78
83.76
87.27
96.64
75.49
81.17
84.97
ViTPose [39]
ViT-H
82.46
58.89
82.08
83.11
87.76
84.94
88.18
97.09
75.86
81.84
84.89
SimCC [22]
Res50
72.49
53.63
64.76
64.65
77.71
73.92
80.79
93.19
67.19
66.94
82.10
SimCC [22]
MobileNetV2
66.88
50.96
53.40
54.10
75.01
70.56
75.76
89.94
61.96
58.20
78.88
SimCC [22]
vipnas-mbv3
72.41
55.12
62.40
64.11
78.90
73.98
79.84
93.02
67.56
68.27
80.93

AE [26]
HRNet-W32
64.89
51.38
54.65
56.29
62.51
52.65
74.75
90.34
60.27
65.45
80.59
HigherHRNet [4]
HRNet-W32
64.60
50.77
53.38
54.84
63.01
53.11
75.47
90.26
60.01
65.36
79.74
HigherHRNet [4]
HRNet-W48
65.55
51.15
57.07
58.33
62.02
53.95
75.77
90.56
59.95
66.39
80.28
DEKR [10]
HRNet-W32
65.57
48.79
54.72
56.76
65.34
56.81
76.25
91.23
60.49
65.84
79.49
DEKR [10]
HRNet-W48
64.88
47.35
57.17
59.05
58.56
53.72
76.01
91.11
60.25
66.05
79.54

PRTR [20]
Res50
68.20
50.08
59.63
59.79
68.14
67.52
77.36
91.17
63.75
63.98
80.62
PRTR [20]
Res101
69.65
50.37
63.01
63.18
70.52
67.64
78.22
91.65
63.79
66.95
81.20
PRTR [20]
HRNet-W32
71.42
53.27
63.56
65.98
73.79
69.09
79.11
92.63
65.92
68.90
81.93
Poseur [25]
MobileNetV2
69.89
54.12
56.45
58.00
77.64
73.16
78.72
91.96
65.54
63.14
80.17
Poseur [25]
Res50
72.47
54.67
64.50
64.70
76.29
72.96
80.12
92.92
68.14
67.71
82.72
Poseur [25]
HRNet-W32
74.04
56.85
64.86
66.81
76.30
73.79
81.00
94.24
69.85
72.53
84.17
Poseur [25]
HRNet-W48
77.26
58.07
71.51
72.59
76.21
73.38
84.69
95.90
74.59
77.75
87.95
Poseur [25]
HRFormer-T
70.87
54.43
59.22
60.63
74.32
70.32
78.76
92.53
68.01
68.67
81.83
Poseur [25]
HRFormer-S
74.12
56.50
66.03
67.02
76.70
72.83
81.79
94.14
69.95
72.24
83.99
Poseur [25]
HRFormer-B
79.32
59.10
75.06
75.47
80.04
76.98
86.43
96.38
76.15
79.67
87.90
Poseur [25]
ViT-B
81.03
59.90
76.80
76.86
83.93
82.29
87.30
96.31
77.64
80.68
88.63

Table 13: The mAP scores of various models on the OCHuman-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
54.76
50.04
49.86
47.40
47.03
54.19
53.06
47.97
53.04
47.74
45.60
54.45
SimpleBaseline [38]
Res101
55.79
51.26
51.37
48.41
48.08
55.47
54.56
49.54
54.40
48.85
46.34
55.52
SimpleBaseline [38]
Res152
56.97
52.44
52.14
49.88
49.66
56.44
55.83
50.99
55.53
49.60
47.84
56.52
ViTPose [39]
ViT-S
58.75
54.23
54.26
51.61
51.52
57.90
57.05
52.36
56.82
52.00
50.73
58.09
ViTPose [39]
ViT-B
61.03
56.61
56.18
54.43
54.15
59.90
59.02
55.08
59.25
54.20
53.69
60.19
ViTPose [39]
ViT-L
66.08
62.20
61.06
60.61
60.52
65.01
64.16
61.11
64.52
59.45
60.12
65.46
ViTPose [39]
ViT-H
67.85
64.28
63.23
62.46
62.25
67.12
66.34
63.39
66.92
61.40
62.17
67.50

Table 14: The mAR scores of various models on the OCHuman-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
59.30
55.03
54.81
52.77
52.47
58.76
57.84
52.97
57.83
52.95
50.95
59.01
SimpleBaseline [38]
Res101
60.64
56.33
56.32
53.80
53.52
60.15
59.30
54.63
59.39
54.10
51.71
60.33
SimpleBaseline [38]
Res152
61.53
57.30
56.88
55.09
54.91
60.92
60.32
56.00
60.09
54.69
53.06
61.03
ViTPose [39]
ViT-S
62.92
58.82
58.67
56.52
56.52
62.07
61.36
57.01
61.27
56.94
55.53
62.28
ViTPose [39]
ViT-B
65.12
61.15
60.47
59.17
58.93
64.17
63.36
59.66
63.57
59.07
58.52
64.58
ViTPose [39]
ViT-L
69.48
66.09
64.89
64.67
64.52
68.63
67.77
65.21
68.23
63.60
64.24
69.20
ViTPose [39]
ViT-H
71.04
67.74
66.66
66.17
65.87
70.26
69.63
67.04
70.07
65.28
65.85
70.61

20
```

### Detected grid for Table 12

| Method Backbone | mRR (%) Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- |
| Hourglass [27] Hourglass-52<br>SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>HRNet [33] HRNet-W32<br>HRNet [33] HRNet-W48<br>MSPN [21] MSPN-50<br>MSPN [21] 2xMSPN-50<br>MSPN [21] 3xMSPN-50<br>MSPN [21] 4xMSPN-50<br>RSN [2] RSN-18<br>RSN [2] RSN-50<br>RSN [2] 2xRSN-50<br>RSN [2] 3xRSN-50<br>TransPose [42] Res50-A3<br>TransPose [42] Res50-A4<br>TransPose [42] HRNet-W32<br>TransPose [42] HRNet-W48-A4<br>TransPose [42] HRNet-W48-A6<br>HRFormer [46] HRFormer-S<br>HRFormer [46] HRFormer-B<br>LiteHRNet [44] LiteHRNet-18<br>LiteHRNet [44] LiteHRNet-30<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H<br>SimCC [22] Res50<br>SimCC [22] MobileNetV2<br>SimCC [22] vipnas-mbv3 | 72.84 56.00 62.26 63.05 79.92 75.27 80.45 93.53 68.28 67.90 81.76<br>72.84 54.55 65.32 65.81 78.26 74.11 80.35 92.88 67.68 67.25 82.22<br>73.75 55.03 67.21 66.49 79.61 75.58 81.57 93.55 67.87 68.03 82.57<br>74.53 55.91 68.31 68.32 79.73 76.49 82.20 93.88 68.03 69.50 82.93<br>75.20 57.77 67.90 69.60 78.06 75.45 81.65 94.33 70.41 73.24 83.60<br>76.10 57.85 70.18 71.57 79.31 76.38 82.59 94.75 69.61 74.27 84.48<br>72.46 55.08 62.87 62.89 79.89 72.78 80.32 92.97 68.60 67.34 81.87<br>75.26 58.24 67.53 67.69 81.86 75.37 82.40 94.46 69.29 71.97 83.76<br>76.63 58.65 70.35 70.82 83.50 77.65 83.48 94.97 70.33 73.37 83.22<br>76.92 58.51 71.46 71.69 84.35 78.11 83.54 94.92 70.13 72.72 83.70<br>73.44 56.76 64.65 64.61 81.73 74.22 80.64 93.26 69.18 68.45 80.89<br>75.08 58.03 68.37 68.46 83.02 75.06 81.77 93.73 69.90 70.84 81.61<br>77.18 59.54 71.18 71.30 85.94 78.26 83.61 94.73 71.45 72.99 82.82<br>77.54 59.55 72.10 71.99 86.56 80.00 84.22 95.15 71.14 71.55 83.18<br>72.04 52.91 62.92 62.68 78.81 73.81 79.95 92.85 67.92 67.26 81.30<br>72.52 53.25 63.04 63.35 78.90 75.10 80.43 93.14 68.30 68.08 81.57<br>74.06 54.79 65.64 67.36 78.94 74.47 81.06 93.53 70.60 71.64 82.57<br>75.11 55.70 67.15 68.19 79.41 74.86 82.04 94.44 71.60 74.00 83.68<br>75.09 54.87 67.80 69.04 79.41 75.30 81.90 94.40 70.28 73.86 84.01<br>74.31 56.92 66.90 68.35 77.27 73.65 81.22 93.81 69.75 71.88 83.35<br>75.19 57.15 69.08 70.15 77.20 75.00 82.81 94.71 68.61 72.86 84.31<br>71.39 56.93 57.73 59.07 83.22 76.45 79.76 92.31 66.22 63.90 78.25<br>72.66 56.97 59.84 62.19 82.25 76.92 80.23 93.36 67.46 68.22 79.14<br>76.75 56.56 72.17 72.49 82.81 79.28 82.97 94.77 71.17 73.54 81.75<br>78.55 57.15 75.22 75.37 84.16 80.92 84.42 95.48 72.65 77.07 83.04<br>81.65 58.45 80.52 81.44 86.78 83.76 87.27 96.64 75.49 81.17 84.97<br>82.46 58.89 82.08 83.11 87.76 84.94 88.18 97.09 75.86 81.84 84.89<br>72.49 53.63 64.76 64.65 77.71 73.92 80.79 93.19 67.19 66.94 82.10<br>66.88 50.96 53.40 54.10 75.01 70.56 75.76 89.94 61.96 58.20 78.88<br>72.41 55.12 62.40 64.11 78.90 73.98 79.84 93.02 67.56 68.27 80.93 |
| AE [26] HRNet-W32<br>HigherHRNet [4] HRNet-W32<br>HigherHRNet [4] HRNet-W48<br>DEKR [10] HRNet-W32<br>DEKR [10] HRNet-W48 | 64.89 51.38 54.65 56.29 62.51 52.65 74.75 90.34 60.27 65.45 80.59<br>64.60 50.77 53.38 54.84 63.01 53.11 75.47 90.26 60.01 65.36 79.74<br>65.55 51.15 57.07 58.33 62.02 53.95 75.77 90.56 59.95 66.39 80.28<br>65.57 48.79 54.72 56.76 65.34 56.81 76.25 91.23 60.49 65.84 79.49<br>64.88 47.35 57.17 59.05 58.56 53.72 76.01 91.11 60.25 66.05 79.54 |
| PRTR [20] Res50<br>PRTR [20] Res101<br>PRTR [20] HRNet-W32<br>Poseur [25] MobileNetV2<br>Poseur [25] Res50<br>Poseur [25] HRNet-W32<br>Poseur [25] HRNet-W48<br>Poseur [25] HRFormer-T<br>Poseur [25] HRFormer-S<br>Poseur [25] HRFormer-B<br>Poseur [25] ViT-B | 68.20 50.08 59.63 59.79 68.14 67.52 77.36 91.17 63.75 63.98 80.62<br>69.65 50.37 63.01 63.18 70.52 67.64 78.22 91.65 63.79 66.95 81.20<br>71.42 53.27 63.56 65.98 73.79 69.09 79.11 92.63 65.92 68.90 81.93<br>69.89 54.12 56.45 58.00 77.64 73.16 78.72 91.96 65.54 63.14 80.17<br>72.47 54.67 64.50 64.70 76.29 72.96 80.12 92.92 68.14 67.71 82.72<br>74.04 56.85 64.86 66.81 76.30 73.79 81.00 94.24 69.85 72.53 84.17<br>77.26 58.07 71.51 72.59 76.21 73.38 84.69 95.90 74.59 77.75 87.95<br>70.87 54.43 59.22 60.63 74.32 70.32 78.76 92.53 68.01 68.67 81.83<br>74.12 56.50 66.03 67.02 76.70 72.83 81.79 94.14 69.95 72.24 83.99<br>79.32 59.10 75.06 75.47 80.04 76.98 86.43 96.38 76.15 79.67 87.90<br>81.03 59.90 76.80 76.86 83.93 82.29 87.30 96.31 77.64 80.68 88.63 |

### Detected grid for Table 13

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H | 54.76 50.04<br>55.79 51.26<br>56.97 52.44<br>58.75 54.23<br>61.03 56.61<br>66.08 62.20<br>67.85 64.28 | 49.86 47.40 47.03 54.19 53.06 47.97 53.04 47.74 45.60 54.45<br>51.37 48.41 48.08 55.47 54.56 49.54 54.40 48.85 46.34 55.52<br>52.14 49.88 49.66 56.44 55.83 50.99 55.53 49.60 47.84 56.52<br>54.26 51.61 51.52 57.90 57.05 52.36 56.82 52.00 50.73 58.09<br>56.18 54.43 54.15 59.90 59.02 55.08 59.25 54.20 53.69 60.19<br>61.06 60.61 60.52 65.01 64.16 61.11 64.52 59.45 60.12 65.46<br>63.23 62.46 62.25 67.12 66.34 63.39 66.92 61.40 62.17 67.50 |

### Detected grid for Table 14

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H | 59.30 55.03<br>60.64 56.33<br>61.53 57.30<br>62.92 58.82<br>65.12 61.15<br>69.48 66.09<br>71.04 67.74 | 54.81 52.77 52.47 58.76 57.84 52.97 57.83 52.95 50.95 59.01<br>56.32 53.80 53.52 60.15 59.30 54.63 59.39 54.10 51.71 60.33<br>56.88 55.09 54.91 60.92 60.32 56.00 60.09 54.69 53.06 61.03<br>58.67 56.52 56.52 62.07 61.36 57.01 61.27 56.94 55.53 62.28<br>60.47 59.17 58.93 64.17 63.36 59.66 63.57 59.07 58.52 64.58<br>64.89 64.67 64.52 68.63 67.77 65.21 68.23 63.60 64.24 69.20<br>66.66 66.17 65.87 70.26 69.63 67.04 70.07 65.28 65.85 70.61 |

## PDF Page 021

```text
Table 15: The mRR scores of various models on the OCHuman-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
mRR (%)
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
91.37
91.06
86.57
85.89
98.96
96.89
87.59
96.87
87.18
83.28
99.44
SimpleBaseline [38]
Res101
91.87
92.08
86.77
86.19
99.42
97.79
88.80
97.51
87.57
83.06
99.52
SimpleBaseline [38]
Res152
92.05
91.52
87.55
87.16
99.07
98.00
89.50
97.46
87.06
83.97
99.20
ViTPose [39]
ViT-S
92.31
92.36
87.85
87.69
98.56
97.10
89.12
96.71
88.52
86.35
98.87
ViTPose [39]
ViT-B
92.75
92.05
89.17
88.73
98.15
96.71
90.24
97.08
88.80
87.97
98.62
ViTPose [39]
ViT-L
94.13
92.40
91.71
91.59
98.37
97.09
92.48
97.64
89.97
90.97
99.06
ViTPose [39]
ViT-H
94.73
93.18
92.06
91.75
98.92
97.77
93.42
98.63
90.49
91.62
99.47

Table 16: The mAP scores of various models on the AP10K-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
68.06
49.47
46.85
41.19
41.43
63.98
60.38
52.24
60.63
41.71
29.17
57.08
SimpleBaseline [38]
Res101
68.27
50.12
47.54
43.45
43.55
64.34
60.74
53.07
60.99
41.14
29.05
57.34
ViTPose [39]
ViT-B
75.99
62.68
62.60
58.22
58.51
72.69
69.72
63.49
72.79
55.52
47.98
65.31
ViTPose [39]
ViT-L
79.60
69.04
68.74
65.01
64.87
77.01
73.95
69.15
77.62
63.23
61.55
69.31

Table 17: The mAR scores of various models on the AP10K-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
Clean
Corr
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
71.77
53.51
50.72
45.45
45.81
67.68
64.42
56.16
64.93
46.31
32.74
60.91
SimpleBaseline [38]
Res101
71.92
53.99
51.38
47.59
47.74
67.96
64.61
56.92
64.96
45.15
32.33
61.29
ViTPose [39]
ViT-B
79.41
66.34
66.19
62.13
62.46
76.12
73.35
67.07
76.18
59.51
51.20
69.16
ViTPose [39]
ViT-L
82.63
72.53
72.13
68.66
68.61
80.13
77.35
72.65
80.73
67.09
65.02
72.92

Table 18: The mRR scores of various models on the AP10K-C dataset. Scores are presented from
left to right for clean images, all corrupted images, and images corrupted by: Motion Blur, Gaussian
Noise, Impulse Noise, Pixelate, JPEG Compression, Color Quantization, Brightness, Darkness,
Contrast, and Mask, respectively.

Method
Backbone
mRR (%)
Motion
Gauss
Impul
Pixel
JPEG
Quant
Bright
Dark
Contr
Mask

SimpleBaseline [38]
Res50
72.68
68.83
60.53
60.87
94.01
88.71
76.76
89.08
61.29
42.86
83.87
SimpleBaseline [38]
Res101
73.42
69.64
63.65
63.80
94.24
88.97
77.73
89.34
60.26
42.56
83.99
ViTPose [39]
ViT-B
82.49
82.38
76.62
77.01
95.66
91.76
83.55
95.80
73.07
63.14
85.95
ViTPose [39]
ViT-L
86.74
86.36
81.67
81.50
96.74
92.91
86.88
97.52
79.44
77.32
87.07

21
```

### Detected grid for Table 15

| Method Backbone | mRR (%) Motion | Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>SimpleBaseline [38] Res152<br>ViTPose [39] ViT-S<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L<br>ViTPose [39] ViT-H | 91.37 91.06<br>91.87 92.08<br>92.05 91.52<br>92.31 92.36<br>92.75 92.05<br>94.13 92.40<br>94.73 93.18 | 86.57 85.89 98.96 96.89 87.59 96.87 87.18 83.28 99.44<br>86.77 86.19 99.42 97.79 88.80 97.51 87.57 83.06 99.52<br>87.55 87.16 99.07 98.00 89.50 97.46 87.06 83.97 99.20<br>87.85 87.69 98.56 97.10 89.12 96.71 88.52 86.35 98.87<br>89.17 88.73 98.15 96.71 90.24 97.08 88.80 87.97 98.62<br>91.71 91.59 98.37 97.09 92.48 97.64 89.97 90.97 99.06<br>92.06 91.75 98.92 97.77 93.42 98.63 90.49 91.62 99.47 |

### Detected grid for Table 16

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L | 68.06 49.47<br>68.27 50.12<br>75.99 62.68<br>79.60 69.04 | 46.85 41.19 41.43 63.98 60.38 52.24 60.63 41.71 29.17 57.08<br>47.54 43.45 43.55 64.34 60.74 53.07 60.99 41.14 29.05 57.34<br>62.60 58.22 58.51 72.69 69.72 63.49 72.79 55.52 47.98 65.31<br>68.74 65.01 64.87 77.01 73.95 69.15 77.62 63.23 61.55 69.31 |

### Detected grid for Table 17

| Method Backbone | Clean Corr | Motion Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L | 71.77 53.51<br>71.92 53.99<br>79.41 66.34<br>82.63 72.53 | 50.72 45.45 45.81 67.68 64.42 56.16 64.93 46.31 32.74 60.91<br>51.38 47.59 47.74 67.96 64.61 56.92 64.96 45.15 32.33 61.29<br>66.19 62.13 62.46 76.12 73.35 67.07 76.18 59.51 51.20 69.16<br>72.13 68.66 68.61 80.13 77.35 72.65 80.73 67.09 65.02 72.92 |

### Detected grid for Table 18

| Method Backbone | mRR (%) Motion | Gauss Impul Pixel JPEG Quant Bright Dark Contr Mask |
| --- | --- | --- |
| SimpleBaseline [38] Res50<br>SimpleBaseline [38] Res101<br>ViTPose [39] ViT-B<br>ViTPose [39] ViT-L | 72.68 68.83<br>73.42 69.64<br>82.49 82.38<br>86.74 86.36 | 60.53 60.87 94.01 88.71 76.76 89.08 61.29 42.86 83.87<br>63.65 63.80 94.24 88.97 77.73 89.34 60.26 42.56 83.99<br>76.62 77.01 95.66 91.76 83.55 95.80 73.07 63.14 85.95<br>81.67 81.50 96.74 92.91 86.88 97.52 79.44 77.32 87.07 |
