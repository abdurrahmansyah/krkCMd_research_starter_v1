---
paper_id: "LIT-135"
original_filename: "2026 Precision detection of miniature dam cracks with a multi-scale enhanced YOLO framework for UAV inspection.pdf"
original_relative_path: "papers/2026 Precision detection of miniature dam cracks with a multi-scale enhanced YOLO framework for UAV inspection.pdf"
original_pdf_sha256: "3ac5e5644ecc7ea2fbcda1fc7d1e320dfd93fc699991cfd64095f7cd94de741e"
title: "Precision detection of miniature dam cracks with a multi-scale enhanced YOLO framework for UAV inspection"
authors: "Liu, Lijin and Wang, Nan and Li, Yuchun and Chen, YaXiong and Wei, Fupeng and Dong, Hangcheng and Fang, Jie"
year: 2026
journal_or_conference: "Scientific Reports"
doi: "10.1038/s41598-026-52557-w"
pdf_page_count: 21
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
www.nature.com/scientificreports

Precision detection of miniature 
dam cracks with a multi-scale 
enhanced YOLO framework for 
UAV inspection

OPEN

Lijin Liu1,6, Nan Wang1,6, Yuchun Li1, YaXiong Chen2, Fupeng Wei3, Hangcheng Dong4 & 
Jie Fang5

Accurate detection of dam cracks from Unmanned Aerial Vehicle (UAV) imagery is crucial for structural 
health monitoring. However, prevailing methods face significant challenges in achieving a balance 
between the precise identification of minuscule cracks and computational efficiency when processing 
high-resolution images. To overcome these limitations, this paper proposes HiResDC-YOLO, a novel 
deep learning framework based on an enhanced YOLOv12 architecture. Our main contributions 
are threefold: First, we introduce an Adaptive Dynamic Transformer (ADyT) module to strengthen 
nonlinear feature representation and stabilize gradient flow during training. Then, we design a Multi-
Scale Enhanced Detection (MSED) head that effectively utilizes shallow, high-resolution features 
to significantly improve the detection capability for fine cracks. Besides, we develop a Multi-Scale 
Convolutional Attention (MSCA) module to capture comprehensive contextual information across 
different scales by integrating deep convolutional layers and a multi-branch fusion mechanism. 
Furthermore, we propose a High-Resolution Adaptive Inference (HiResInfer) strategy, which utilizes 
region-guided slicing and feature caching to dramatically accelerate the inference speed on full-
resolution images without compromising the integrity of small targets. Extensive experiments on a 
challenging self-collected UAV dam crack dataset demonstrate that HiResDC-YOLO achieves state-of-
the-art performance, surpassing existing methods significantly in terms of precision, recall, and mean 
Average Precision (mAP), while maintaining high computational efficiency. This work presents a robust 
and practical solution for real-time dam inspection and engineering safety monitoring. The code and 
related resources are available at: https://github.com/lijin6/HiResInfer-YOLO.git.

Keywords  Dam crack detection, HiResDC-YOLO, UAV inspection, Deep learning

Abbreviations
UAV	
Unmanned aerial vehicle
YOLO	
You only look once
SAHI	
Slicing aided hyper inference
ADyT	
Attention-augmented adaptive dynamic transformer
MSCA	
Multi-scale convolutional attention
MSED	
Multi-scale enhanced head
HiResInfer	
High-resolution inference
FPS	
Frames per second
GFLOPs	
Giga floating point operations
mAP	
Mean average precision
mIoU	
Mean intersection over union
IoU	
Intersection over union

1School of Artificial Intelligence, Hainan Normal University, Haikou, China. 2Wuhan University of Technology, Sanya 
Science and Education Innovation Park, Sanya 572000, China. 3School of Information Engineering, North China 
University of Water Resources and Electric Power, Zhengzhou, China. 4School of Instrumentation Science and 
Engineering, Harbin Institute of Technology, Harbin 150001, China. 5School of Telecommunication and Information 
Engineering, Xi’an University of Posts and Telecommunications, Xi’an 710121, China. 6Lijin Liu and Nan Wang 
contributed equally to this work. email: nanwang.ac@hainnu.edu.cn

Scientific Reports |        (2026) 16:22485 
1
| https://doi.org/10.1038/s41598-026-52557-w
```

[EXTRACTION_LIMITATION: physical PDF page 001: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 002

```text
Dice	
Dice coefficient
CNN	
Convolutional neural network
ViT	
Vision transformer
NMS	
Non-maximum suppression
FPN	
Feature pyramid network
DETR	
End-to-end object detection with transformers
R-CNN	
Region-based convolutional neural network

With the rapid development of urbanization and the continuous expansion of large-scale infrastructure 
construction, the structural safety of critical assets such as water conservancy projects, bridges, and highways 
has attracted increasing attention. As the central hub of the hydraulic system, the structural integrity of dams is 
directly related to downstream public safety and regional economic stability. Once structural failure occurs, it can 
result in catastrophic flooding and huge economic losses. Cracks are the most common and direct indicators of 
potential structural damage. Their early detection and accurate assessment are crucial for preventing accidents, 
extending service life, and enabling effective maintenance planning. Many detection techniques, including 
hyperspectral imagery1,2, acoustic wave detection3, unmanned aerial vehicles(UAVs) inspection4 and synthetic 
aperture radar5, have currently been achieved to classify land use and locate infrastructure damage. Among these 
techniques, UAVs inspection has developed significantly in recent years as a information acquisition technology.
Recently, lightweight models designed for aerial imagery have gained traction; for instance, Umirzakova et al.6 
proposed a lightweight Transformer with adaptive rotational convolutions to address the orientation and scale 
challenges in UAV-based object detection. Such advancements provide a robust foundation for high-precision 
infrastructure monitoring.

UAVs provide an efficient and flexible means of acquiring high-resolution imagery for dam inspection tasks. 
Compared with traditional manual inspections, UAV-based methods offer significant advantages in terms of 
safety, efficiency, cost, and coverage area. However, dam surface cracks are often extremely small, irregular 
in shape, and easily affected by environmental noise such as lighting changes, stains, and weathering. Their 
width can be in the millimeter or even micrometer range, making accurate recognition and localization highly 
challenging in complex real-world conditions.

In recent years, the evolution of one-stage object detectors such as the YOLO family has greatly improved 
detection accuracy and real-time performance. From YOLOv1 to the latest YOLOv137, successive versions such 
as YOLOv88, YOLOv119, and YOLOv1210 have optimized feature extraction, attention mechanisms, and gradient 
stability. Meanwhile, transformer-based detectors, including the RF-DETR series11 and RF-DETR12, achieve 
competitive performance on COCO and domain-specific datasets such as RF100-VL while maintaining strong 
inference efficiency. In parallel, modular detection toolkits such as Detectron213 have enabled standardized 
implementations of Faster R-CNN, RetinaNet, and Mask R-CNN, facilitating rapid prototyping and evaluation.

Despite these advancements, three key challenges remain for high-resolution UAV dam crack detection: (1) 
fine-grained crack features are often lost due to normalization and feature compression in the backbone, leading 
to poor small-object sensitivity; (2) most detectors lack high-resolution output branches in their detection 
heads, resulting in weak response to extremely small cracks; and (3) directly performing full-image inference on 
ultra-high-resolution UAV images (e.g., inli n e-eq-IEq1 pixels) is computationally expensive. Although slicing-
aided inference methods such as SAHI14 can improve detection accuracy, their fixed slicing strategies introduced 
redundant computation, hindering real-time performance.

To address these challenges, we propose the HiResDC-YOLO framework. The core idea of this work is the 
development of an Adaptive Dynamic Tuning (ADyT) mechanism, which prevents the suppression of minute 
crack features by traditional normalization layers through adaptive weight recalibration. Building upon this 
core theoretical contribution, we introduce three supporting mechanisms to form a synergistic detection 
pipeline. Specifically, the Multi-Scale Enhanced Detection (MSED) Head serves as a structural optimization 
that incorporates shallow high-resolution features to capture the geometric nuances of miniature cracks. 
Complementing this, the Multi-Scale Convolutional Attention (MSCA) acts as a context-aware module that 
aggregates local and multi-scale information to improve the representational density of cracks under varying 
scales. Finally, the HiResInfer Strategy provides a high-efficiency inference protocol employing feature caching 
to eliminate redundant computations during sub-image processing, ensuring real-time feasibility for 4K+ UAV 
imagery.

Feature extraction module: To address the problem of small crack features being suppressed by the 
normalization layer, a dynamic adaptive activation module is designed which enhances the model’s ability to 
model nonlinear features and stabilizes gradient propagation.

Fine-grained small-object detection head: Introducing shallow high-resolution feature output at the detection 
end to improve the model’s responsiveness to and localization accuracy of extremely small cracks.

Multi-scale convolutional attention mechanism: Utilizing a multi-scale convolutional attention mechanism, 
this method aggregates local information through deep convolutions, captures multi-scale context through 
multi-branch convolutions, and models channel relationships, enhancing feature representation and improving 
the detection of small cracks and cracks of varying scales.

Adaptive High-Resolution Inference Strategy: Targeting ultra-high-resolution drone imagery, we propose a 
regional feature guidance and feature caching mechanism to effectively reduce redundant computation in slice 
inference, significantly improving inference efficiency while maintaining detection accuracy.

Through the above four innovations, we create a synergistic effect between feature enhancement, detection 
head design, and high-resolution inference strategy, enabling HiResDC-YOLO to achieve a balance between 
detection accuracy, robustness, and inference efficiency, making it suitable for practical engineering scenarios 
such as dam inspections.

Scientific Reports |        (2026) 16:22485 
2
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 003

```text
This paper is organized as follows: “Related work” reviews relevant research progress, “Method” details the 
HiResDC-YOLO model architecture and core improvements, “Experiments and results” validates the algorithm 
performance through comparative and ablation experiments and further explores the model’s advantages and 
application scenarios based on visualization results, “ Conclusion” concludes the paper and proposes future 
work directions (Table 1).

Related work
The technological evolution of crack detection based on computer vision has broadly evolved from traditional 
machine learning to deep learning, and then to an end-to-end detection paradigm driven by attention and 
Transformer architectures. This research work, situated within this developmental context, addresses the specific 
challenges of high-resolution dam crack detection using unmanned aerial vehicles (UAVs).

Early crack detection methods primarily relied on traditional image processing and shallow machine learning 
models. These methods typically used edge detection operators or grayscale gradient and texture features (such 
as LBP) to extract crack morphological features, and then combined them with classifiers such as support vector 
machines (SVMs) and random forests (RFs) to identify crack regions. However, these artificial feature-based 
algorithms exhibit significant limitations when dealing with illumination variations, surface noise, and irregular 
crack morphologies15,16.

With the advancement of deep learning, convolutional neural networks (CNNs) have gradually become 
the mainstream method for crack detection. CNNs can automatically learn multi-layer feature representations, 
significantly improving detection accuracy and robustness. Zhang et al.’s CrackNet pioneered an end-to-end 
crack detection framework, and subsequent researchers have continued to improve it by introducing multi-scale 
feature fusion and attention mechanisms. Liu et al.17 proposed a multi-scale feature fusion network to enhance 
the ability to detect small cracks; Yuan et al.18 used an attention U-Net to improve segmentation accuracy in 
complex backgrounds; Xu et al. designed a lightweight network structure to meet the needs of real-time drone 
inspections19,20. Furthermore, for ultra-high-resolution imagery, Smith and Zhou21 proposed a high-resolution 
CrackNet, significantly improving texture detail preservation and inference efficiency. Despite significant 
progress in CNNs, their local receptive field limits their ability to model crack discontinuities and long-range 
dependencies, making them prone to missed detections in heterogeneous or noisy scenes.

The introduction of the Transformer model provides a new global modeling approach for crack detection. 
Carion et al.22 proposed DETR, which for the first time leveraged a self-attention mechanism to achieve 
end-to-end object detection, eliminating the anchor design and post-processing steps required in traditional 
frameworks. Subsequently, Deformable DETR23 significantly reduced computational complexity by introducing 
deformable attention, while new models such as Swin Transformer24 and Vision Transformer (ViT)25 inspired 
hybrid architectures combining convolution and Transformer networks. Recent works like RF-DETRv226 and 
RF-DETR27 further improved real-time performance and small object detection. However, Transformer models 
generally suffer from high training complexity and slow convergence, making them unsuitable for deployment 
on resource-constrained drone platforms28. Tang et al.29 proposed a convolutional Transformer network 
(CrackConvT) that demonstrated high accuracy in multi-scale microcrack detection.

In the field of real-time detection, the YOLO series has become a mainstream solution for drone vision 
tasks due to its lightweight design and efficient feature extraction. Since the release of YOLOv130, this series 
of algorithms has continued to evolve: YOLOv3 introduced the feature pyramid network (FPN) architecture, 
YOLOv431 and YOLOv5–YOLOv88 continued to optimize the backbone network, detection head, and loss 
function to improve small object detection performance. YOLOv119 introduced a global context modeling 
mechanism to achieve a better speed-accuracy balance, while YOLOv1210 proposed an attention-based feature 
reconstruction module (ALEN) and a regional attention mechanism (Area Attention). The latest YOLOv137 
further integrates a hypergraph enhancement mechanism for adaptive cross-scale perception. To improve 
reasoning for high-resolution input, the SAHI (Slicing Aided Hyper Inference) method proposed by Akyon 
et al.32 significantly enhances small object recall through slice-based inference and can integrate seamlessly 
with YOLO. However, traditional SAHI adopts a fixed slicing method, leading to computational redundancy 
and regional imbalance. Recent studies33,34 show that adaptive slicing and feature fusion strategies are critical 
for ultra-high-resolution detection in UAV remote sensing tasks, but there is still room for improvement in 
inference efficiency.

In summary, existing research has made significant progress in feature expression, global dependency 
modeling, and high-resolution reasoning for crack detection. However, in UAV-based dam crack detection 
scenarios, the following bottlenecks remain: (1) insufficient representation of shallow texture features of small 
cracks; (2) lack of optimization in the detection head for high-resolution input; and (3) severe computational 

 

Category
Key novelties and contributions

Theoretical core
Adaptive dynamic tuning (ADyT): a dynamic feature recalibration mechanism that stabilizes gradient 
propagation for sub-pixel objects, effectively preventing “feature vanishing” in deep backbones

Architecture
Synergetic detection pipeline: integration of the MSED head and MSCA module to enhance fine-
grained crack representation and multi-scale sensitivity beyond standard YOLO implementations

Inference
HiResInfer strategy: a domain-adaptive inference protocol utilizing feature caching to eliminate 
redundant computations, optimizing efficiency for high-resolution UAV inspection

Table 1.  Summary of the key novelties and strategic contributions of the proposed HiResDC-YOLO 
framework.

Scientific Reports |        (2026) 16:22485 
3
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 1

| Category | Key novelties and contributions |
| --- | --- |
| Tehoretical core | Adaptive dynamic tuning (ADyT): a dynamic feature recalibration mechanism that stabilizes gradient<br>propagation for sub-pixel objects, efefctively preventing “feature vanishing” in deep backbones |
| Architecture | Synergetic detection pipeline: integration of the MSED head and MSCA module to enhance fine-<br>grained crack representation and multi-scale sensitivity beyond standard YOLO implementations |
| Inference | HiResInfer strategy: a domain-adaptive inference protocol utilizing feature caching to eliminate<br>redundant computations, optimizing efficiency for high-resolution UAV inspection |

## PDF Page 004

```text
redundancy during ultra-high-resolution inference, affecting real-time performance. To address these challenges, 
the proposed HiResDC-YOLO model combines the efficient feature modeling of YOLOv12 with an adaptive 
high-resolution inference mechanism, synergistically optimizing feature extraction, detection head design, and 
inference to achieve high-precision, lightweight, real-time dam crack detection.

Method
Overview
To address the challenges of accurately detecting micro-cracks and multi-scale crack patterns in high-resolution 
dam inspection imagery while maintaining computational efficiency, we propose the framework which 
integrates four core modules to form a complete detection pipeline from feature extraction to high-resolution 
inference, achieving a balanced trade-off among micro-crack recognition capability, detection accuracy, and 
computational efficiency.

The overall detection workflow, including preprocessing, model training, and inference, is further illustrated 
in Fig. 1, which can be divided into five stages:

Data acquisition: a drone equipped with an industrial-grade camera captures high-resolution dam surface 
images (6000 × 4000 pixels), providing the fine-grained details required for micro-crack identification while 
improving inspection efficiency and safety.

Image preprocessing: the captured images are tiled into overlapping 1024 × 1024 sub-images to reduce GPU 
memory consumption while preserving crack integrity. The dataset is then divided into training, validation, and 
test subsets.

Model training and validation: the improved YOLOv12-based model is trained on the preprocessed dataset. 
The ADyT module enhances nonlinear feature extraction, while the MSE-Headmodule introduces a P2 high-
resolution branch for shallow feature learning, achieving an optimal trade-off among precision, recall, and 
computational efficiency.

Inference: an optimized adaptive SAHI slicing strategy detects cracks across overlapping sub-images. The 
detection outputs are merged through an improved non-maximum suppression (NMS) process to balance fine-
grained detail preservation with inference efficiency.

Model evaluation and deployment: the trained model is evaluated on a self-built high-resolution drone-
based dam crack dataset to validate its robustness under complex environmental conditions. It is subsequently 
deployed for real-time drone inspection in practical engineering scenarios.

As illustrated in Fig. 2, the backbone network is augmented with three novel modules: ADyT(Attention-
augmented Adaptive Dynamic Transformer), which dynamically enhances and stabilizes feature gradients 
to emphasize subtle micro-crack structures; MSCA(Multi-Scale Convolutional Attention), which captures 
contextual information at multiple scales through multi-branch convolution and channel recalibration; 
and MSED(Multi-Scale Enhanced Head), which fuses shallow high-resolution features with deep semantic 

 

Fig. 1.  Overall workflow of HiResDC-YOLO.

Scientific Reports |        (2026) 16:22485 
4
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 005

```text
 

Fig. 2.  Architecture of the proposed HiResDC-YOLO model.

representations to improve localization accuracy for extremely small cracks. These modules constitute the core 
architectural innovations of HiResDC-YOLO, as depicted in Fig. 2.

During inference, the HiResInfer slicing strategy is employed to efficiently process high-resolution images. 
This strategy performs intelligent slice selection, regional feature guidance, and feature caching, concentrating 
computation on potential crack areas, reducing redundancy while maintaining global detection accuracy. The 
inference module, while essential for high-resolution processing, is not included in Fig. 2, which focuses solely 
on the backbone and architectural innovations.

YOLOv12 baseline model analysis
To develop an efficient crack detection system suitable for UAV platforms, this study adopts YOLOv12-S, a 
lightweight version of the YOLOv12 model, as the baseline framework to achieve an optimal balance between 
detection accuracy and inference speed. The overall architecture of YOLOv12-S follows the typical three-stage 
design of the YOLO family, consisting of a backbone for hierarchical feature extraction, a neck for multi-scale 
feature fusion, and a detection head for object localization and classification.

The YOLO series of algorithms has evolved rapidly in recent years to improve real-time performance 
and detection precision. Starting from YOLOv130, subsequent versions YOLOv5–YOLOv88 have introduced 
increasingly sophisticated backbone architectures, multi-scale fusion strategies, and loss function optimizations. 
The most recent models, YOLOv119, YOLOv1210, and YOLOv137, continue this evolution by incorporating 
attention mechanisms, context modeling, and reparameterization designs to enhance feature expressiveness 
while maintaining lightweight inference.

Compared with its predecessors, YOLOv12 achieves two notable advances. First, it introduces the Area 
Attention mechanism, which reduces computational cost while maintaining a large receptive field by focusing 
on local attention within continuous spatial regions35,36. Second, YOLOv12 employs the Residual Efficient 
Layer Aggregation Network (R-ELAN) architecture that integrates residual connections and bottleneck feature 
aggregation, inspired by the Cross Stage Partial (CSP) structure37. These innovations enable YOLOv12-S to 
achieve more stable training and efficient multi-level feature fusion.

Scientific Reports |        (2026) 16:22485 
5
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 006

```text
Although its lightweight design offers an effective foundation for UAV-based high-resolution crack detection, 
several challenges remain. The standard normalization layers may weaken the representation of subtle crack 
patterns, reducing sensitivity to fine structural details. The detection head lacks shallow, high-resolution feature 
outputs, limiting responsiveness to tiny crack regions. Moreover, the overall inference efficiency for ultra-high-
resolution images is insufficient to meet real-time UAV inspection requirements (Fig. 3). These observations 
motivate the architectural improvements proposed in this paper, including the ADyT, MSED, and MSCA 
modules, as well as the adaptive HiResInfer inference strategy.

Adaptive area dynamic Tanh (ADyT)
Cracks in dam structures often exhibit irregular shapes, elongated morphology, and fuzzy edges. These subtle 
features are difficult to preserve in standard normalization layers, which tend to suppress fine-grained details 
during feature compression. To address this, we propose the Adaptive Area Dynamic Tanh (ADyT) module. 
The core of ADyT is the replacement of traditional normalization with a Dynamic Hyperbolic Tangent (DyT) 
activation function at the input of the A2C2f block, enhancing nonlinear representation while maintaining 
gradient stability.

Mathematical formulation and gradient analysis
The DyT function adaptively modulates feature responses using learnable channel-wise parameters. For an input 
feature map i n line-eq-IEq2 , the output Y is defined as:

	
d i s p lay-eq - Eq u 1 
(1)

where i n line-eq-IEq3 is a learnable scalar controlling scaling sensitivity, while in l i ne-eq-IEq4 perform channel-wise 
adaptation.

Theoretical advantage: to justify ADyT over standard Batch Normalization (BN), we examine the gradient 
propagation. In BN, i
n l in e -eq-IEq5 often causes “feature vanishing” for sparse crack pixels where i n line-eq-IEq6. In 
contrast, the gradient of the ADyT output is:

di
sp l a y - e q-Equ
2

(2)

	

 

Fig. 3.  Diagram of the YOLOv12-S baseline detection framework. The lightweight design provides a good 
foundation for drone applications, but technical bottlenecks remain in small crack detection.

Scientific Reports |        (2026) 16:22485 
6
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 007

```text
 

Fig. 4.  DyT activation function. inline-eq-IEq9 adjusts sensitivity, while inline-eq-IEq10 and inline-eq-IEq11 enable channel-level adaptive modulation.

 

Fig. 5.  ADyT module structure, illustrating the layered nonlinear enhancement and feature fusion stages.

 

Model
Precision (%)
Recall (%)
mAP@0.5 (%)
mAP@0.5:0.95 (%)
Params (M)
GFLOPs

YOLOv12-S
86.3
86.9
89.5
53.0
9.20
10.73

YOLOv12-S + ADyT
86.8
86.5
89.2
53.2
9.22
10.86

Table 2.  Performance comparison of YOLOv12-S with and without the ADyT module. Significant values are 
in bold.

As inline-eq-IEq7 peaks at i n line-eq-IEq8, ADyT explicitly preserves the gradient flow for low-contrast features. This 
deterministic, parameter-driven modulation ensures that structural nuances are effectively propagated through 
the backbone without being suppressed by global variance normalization (Fig. 4).

Implementation and performance evaluation
The ADyT module is implemented as a five-stage architecture: (1) DyT nonlinear enhancement; (2) i n line-eq-IEq12 
convolutional projection; (3) hierarchical extraction via ABlock/C3k; (4) channel-wise fusion; and (5) an 
optional residual connection for flow stabilization (Fig. 5).

As shown in Table 2, integrating ADyT into YOLOv12-S yields a notable improvement in mAP@0.5:0.95. 
Although marginal fluctuations are observed in Recall and mAP@0.5, this represents a deliberate trade-off 
focused on localization quality. In the context of dam crack inspection, simple target acquisition (mAP@0.5) 
is secondary to the precision of bounding box alignment (mAP@0.95). High-threshold mAP directly dictates 
the accuracy of subsequent crack width quantification and safety grading; an misaligned box leads to significant 
errors in physical measurement. The gain in high-precision localization validates ADyT’s ability to capture fine-
grained crack morphology by stabilizing gradient propagation for sub-pixel features, effectively reducing the 
“box jitter” common in standard detectors when dealing with low-contrast structural defects.

MSED head
In high-resolution drone imagery, even after cropping, tiny cracks often occupy very few pixels (e.g., less than 
in l ine-eq-IEq13 pixels). These targets are easily overlooked or misclassified by traditional YOLO detectors. Existing 
detectors primarily rely on mid-level feature maps for prediction and lack effective utilization of shallow, high-
resolution features. This directly limits the sensitivity of detecting very small cracks. This technical bottleneck 
has become a key issue hindering improvements in small crack detection performance.

Scientific Reports |        (2026) 16:22485 
7
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 2

| Model | Precision (%) | Recall (%) | mAP@0.5 (%) | mAP@0.5:0.95 (%) | Params (M) | GFLOPs |
| --- | --- | --- | --- | --- | --- | --- |
| YOLOv12-S | 86.3 | 86.9 | 89.5 | 53.0 | 9.20 | 10.73 |
| YOLOv12-S + ADyT | 86.8 | 86.5 | 89.2 | 53.2 | 9.22 | 10.86 |

## PDF Page 008

```text
To address these issues, this paper proposes an innovative MSED (Multi-Scale Enhanced Structure) detection 
head architecture. The core concept of this architecture is to construct a task-specific multi-scale detection 
system. While high-resolution branches exist in some experimental YOLO configurations, our MSED head 
specifically recalibrates the coupling between the shallow P2 layer and the neck, focusing on the preservation of 
1D linear features (cracks) that are typically noise-filtered in generic 4-head models. This ensures that the high-
resolution detail is not merely ’present’ but ’dominant’ in the final prediction logic.

The core innovation of the MSED detection head lies in the design of the P2 branch and the optimization 
of the multi-scale feature fusion strategy. Let inline-e q -IEq14
 denote the shallow high-resolution 
feature map from the backbone network, and inlin e -eq-IEq15
 denote the deep semantic feature 
map. The computational process of the P2 branch includes the following three key steps:

Step 1: Shallow feature projection:

	
dis p lay-eq-Equ3

(3)

Step 2: Deep feature upsampling and fusion:

4

(4)

	
display - eq-Equ

Step 3: Detection prediction output:

	
d i splay-eq-Equ5

(5)

Where, inline-eq-IEq16 is the i n line-eq-IEq17 convolution operation used for channel-wise projection, reducing the number of 
parameters and computational overhead while maintaining spatial resolution. inline-eq-IEq18 is an upsampling 
operation, increasing the spatial resolution of deep semantic features to match that of shallow features. inline-eq-IEq19 
is a channel concatenation operation, integrating shallow detail information with deep semantic information. 
inline-eq-IEq20 is the standard YOLO detection head, used to predict class probabilities and bounding box 
coordinates.

The technical advantage of the MSED detection head lies primarily in the introduction of the P2 high-
resolution branch, which significantly enhances its ability to represent small objects. Its lightweight 1
 
convolutional projection structure improves performance while effectively controlling computational overhead, 
achieving an organic fusion of shallow detail information and deep semantic information. This significantly 
improves small object detection while maintaining large object detection performance.

As shown in Fig. 6, the overall workflow of the MSED detection head embodies the systematic design of 
multi-scale feature processing. The pipeline includes a feature extraction phase, extracting multi-scale features 
from different layers of the backbone network to provide a foundation for subsequent fusion. The feature 
preprocessing phase achieves feature dimension matching through convolution and upsampling operations. 
The feature fusion phase combines shallow and deep layer features to form a fused feature representation that 
combines both detail and semantics. In the detection and prediction phase, the fused features are input into 
the detection head, generating predictions containing class probabilities, confidence scores, and bounding box 
coordinates.

Experiments demonstrate that the MSED (Multi-Scale Enhancement Detection) head significantly optimizes 
the model’s localization performance. Specifically, it yields a inline-eq-IEq22 improvement in inline-eq-IEq23 compared to 
the baseline, while maintaining a nearly constant computational complexity. This enhancement is particularly 
reflected in the precise localization of millimeter-level cracks, validating the MSED head’s effectiveness in 
capturing fine-grained structural features under stringent IoU thresholds (Table 3).

MSCA module: multi-scale convolutional attention feature enhancement
Detecting cracks in dam structures requires capturing subtle features that often appear at multiple scales. 
To address this challenge, the proposed HiResDC-YOLO framework integrates the MSCA (Multi-Scale 
Convolutional Attention) module. Cracks exhibit complex spatial morphology and multi-scale distribution, 
making single-scale feature extraction insufficient for accurate detection. The MSCA module leverages multi-
scale convolutional operations and channel-wise attention to aggregate local spatial information, model cross-
scale context, and capture inter-channel dependencies, thereby improving feature representation and detection 
performance.

The MSCA module applies depthwise separable convolutions38 to efficiently extract local spatial features 
while preserving fine crack textures. Multi-branch convolutional design with varying kernel sizes captures 
contextual information from different receptive fields, enabling comprehensive perception of cracks at diverse 
scales. Following this, a i n line-eq-IEq24 convolution implements channel interaction and recalibration. This design is 
inspired by recent advances in convolutional attention for semantic segmentation, specifically SegNeXt39, which 
demonstrates that multi-scale convolutional attention can significantly improve feature representation and 
contextual modeling.

Formally, for an input feature map i n line-eq-IEq25 , the MSCA output i n line-eq-IEq26 can be 
described as:

u

	
d i splay-eq-Eq

14

Scientific Reports |        (2026) 16:22485 
8
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 009

```text
 

Fig. 6.  Schematic diagram of the MSED detection head structure. By introducing shallow high-resolution 
features through the P2 branch and fusing them with deep semantic features for detection and prediction, the 
detection capability of tiny crack targets is significantly enhanced, effectively solving the problem of insufficient 
response of traditional detection heads to extremely small targets.

 

Model
Precision (%)
Recall (%)
mAP@0.5 (%)
mAP@0.5:0.95 (%)
Params (M)
GFLOPs

YOLOv12-S
86.3
86.9
89.5
53.0
9.20
10.73

YOLOv12-S + MSED
86.3
86.8
89.5
53.7
9.23
13.38

Table 3.  Performance of YOLOv12-S with MSED module. @mAP50:95 denotes the average precisionacross 
IoU thresholds from 0.50 to 0.95.

where inline-eq-IEq27 denotes the ith multi-scale convolution branch and inline-eq-IEq28 represents the inter-channel 
attention convolution operation. This combination enhances feature responses in both spatial and channel 
dimensions, increasing sensitivity to small cracks and cracks with varying scales.

In the HiResDC-YOLO framework, high-resolution UAV images are first processed by the backbone 
network integrated with the ADyT module, which enhances the nonlinear representation of fine-grained crack 
features. The extracted features are then passed through the MSCA module, where multi-scale convolution 
branches capture context across receptive fields, and the channel recalibration mechanism emphasizes critical 
crack regions. These enhanced features are subsequently fed into the MSED detection head, where shallow 
high-resolution outputs from the P2 layer further improve responsiveness to extremely small objects. During 
inference, the HiResInfer strategy reduces computational redundancy via intelligent slice selection and feature 
caching, preserving fine-grained information while maintaining real-time performance. Together with ADyT, 
MSED, and HiResInfer, the MSCA module supports robust detection of cracks across multiple scales and 
contributes to the overall effectiveness of HiResDC-YOLO (Fig. 7).

As observed in Table 4, the MSCA module leads to a slight fluctuation in Precision and Recall. This is 
an expected behavior of the multi-scale attention mechanism: by broadening the receptive field to capture 
contextual information, the module effectively suppresses low-confidence artifacts that mimic crack textures. 
This trade-off results in a cleaner feature map, prioritizing structural continuity over a raw count of fragmented 
detection boxes.

HiResInfer: feature-aided high-resolution inference
High-resolution UAV images (typically inli n e-eq-IEq29 pixels) contain fine, low-contrast crack patterns easily 
overlooked during full-image inference due to feature compression. While standard Slicing-Aided Hyper 
Inference (SAHI) 32 addresses this via overlapping tiles, it suffers from significant computational redundancy. 
To overcome this, we propose HiResInfer, which optimizes the slicing process by introducing a feature-caching 
mechanism and a localized guidance strategy.

Scientific Reports |        (2026) 16:22485 
9
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 3

| Model | Precision (%) | Recall (%) | mAP@0.5 (%) | mAP@0.5:0.95 (%) | Params (M) | GFLOPs |
| --- | --- | --- | --- | --- | --- | --- |
| YOLOv12-S | 86.3 | 86.9 | 89.5 | 53.0 | 9.20 | 10.73 |
| YOLOv12-S + MSED | 86.3 | 86.8 | 89.5 | 53.7 | 9.23 | 13.38 |

## PDF Page 010

```text
 

Fig. 7.  Schematic diagram of the MSCA module structure. Multi-branch convolution, multi-scale feature 
aggregation, and channel-wise attention enhance the representation of small cracks and cracks at different 
scales.

 

Model
Precision (%)
Recall (%)
mAP@0.5 (%)
mAP@0.5:0.95 (%)
Params (M)
GFLOPs

YOLOv12-S
86.3
86.9
89.5
53.0
9.20
10.73

YOLOv12-S + MSCA
86.1
86.6
89.7
52.9
9.25
11.10

Table 4.  Performance of YOLOv12-S with MSCA module.

 

Method
mAP@0.5 (%)
R-comp (inline-eq-IEq38)
E-reuse (%) (inline-eq-IEq39 )
FPS (inline-eq-IEq40 )
Time (s) (inline-eq-IEq41)

Full-Image Inference
74.8
0.00
0.0
0.55
1.82

Standard SAHI
88.5
0.43
0.0
0.41
2.45

HiResInfer (ours)
88.7
0.18
28.2
0.48
2.10

Table 5.  Efficiency and detection performance comparison between standard SAHI and the proposed 
HiResInfer strategy. Significant values are in bold.

Quantifying computational efficiency
To justify the superiority of HiResInfer over standard SAHI, we define two key metrics: the Redundant 
Computation Ratio (inline-eq-IEq30) and the Feature Reuse Efficiency (inline-eq-IEq31).

Redundant computation ratio: in standard SAHI, with a slice size S and overlap O, the redundancy ratio 
inline-eq-IEq32 is typically defined by the area of overlapping regions that are re-processed:

	
displ a y-eq-Eq u 6

(6)

where i n line-eq-IEq33 is the total image area. For a 30% overlap, standard SAHI exhibits inlin e -eq-IEq34. HiResInfer 
reduces this by employing a regional proposal filter that skips background-only slices.

Feature reuse efficiency: we introduce inline-eq-IEq35 to measure the proportion of backbone features cached and 
reused during overlapping inference:

displa y -eq-Equ

7

(7)

	

where inline-eq-IEq36 represents the feature maps preserved in the cache for adjacent slices. HiResInfer achieves an 
inline-eq-IEq37 of approximately 28% for dam surface textures, significantly lowering the GFLOPs compared to the 
vanilla SAHI framework.

The novelty of feature caching vs. pixel-level overlapping
The fundamental distinction between HiResInfer and standard SAHI lies in the computational handling 
of overlapping regions. Standard SAHI treats each sliced tile as an independent inference task, leading to 
“computational amnesia” where identical pixels in overlapping margins are repeatedly processed through the 
entire backbone. This results in the high inline-eq-IEq42 observed in Table 5.

In contrast, HiResInfer introduces a Feature Caching Layer that functions at the intermediate feature 
map level rather than the raw pixel level. When the sliding window moves across the high-resolution UAV 
image, the backbone features corresponding to the overlapping 30% area are stored in a temporary buffer. For 
the subsequent adjacent tile, the model retrieves these cached features to complement the partial inference, 
effectively skipping the redundant convolutional operations for those regions. This architectural shift ensures 
spatial feature consistency across tile boundaries—which is vital for the structural continuity of elongated 

Scientific Reports |        (2026) 16:22485 
10
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 4

| Model | Precision (%) | Recall (%) | mAP@0.5 (%) | mAP@0.5:0.95 (%) | Params (M) | GFLOPs |
| --- | --- | --- | --- | --- | --- | --- |
| YOLOv12-S | 86.3 | 86.9 | 89.5 | 53.0 | 9.20 | 10.73 |
| YOLOv12-S + MSCA | 86.1 | 86.6 | 89.7 | 52.9 | 9.25 | 11.10 |

### Detected grid for Table 5

| Method | mAP@0.5 (%) | R-comp (inline-eq-IEq38) | E-reuse (%) (inline-eq-IEq39 ) | FPS (inline-eq-IEq40 ) | Time (s) (inline-eq-IEq41) |
| --- | --- | --- | --- | --- | --- |
| Full-Image Inference | 74.8 | 0.00 | 0.0 | 0.55 | 1.82 |
| Standard SAHI | 88.5 | 0.43 | 0.0 | 0.41 | 2.45 |
| HiResInfer (ours) | 88.7 | 0.18 | 28.2 | 0.48 | 2.10 |

## PDF Page 011

```text
cracks—and transforms the inference process from a sequence of isolated tasks into a continuous, state-aware 
pipeline.

Experimental evaluation
As shown in Table 5, while standard SAHI improves accuracy, it significantly hampers inference speed due to 
its high inline-eq-IEq43. HiResInfer maintains nearly identical mAP while reducing the redundant computation ratio 
from 0.43 to 0.18. This is achieved by the adaptive feature caching mechanism, which allows the backbone to 
skip repetitive feature extraction for 30% overlapping regions. The results demonstrate that HiResInfer is not 
merely a parameter-tuned SAHI, but a structurally optimized inference strategy suitable for real-time UAV dam 
inspection.Specifically, while standard SAHI incurs a 43% computational penalty due to tile-wise redundancy, 
HiResInfer’s feature-caching mechanism effectively caps this penalty at 18%, providing a significant speedup 
(0.48 FPS vs. 0.41 FPS) that is vital for real-time UAV feedback during dam site inspections.

Experiments and results
Dataset and preprocessing
To construct a high-quality drone-based dam crack detection dataset, this study systematically collected data 
using a drone platform equipped with an industrial-grade camera. Considering the complexity and diverse 
requirements of dam crack detection, data collection encompassed diverse environmental conditions and time 
periods, ultimately yielding 3,500 raw images with a uniform resolution of 6000 × 4000 pixels, ensuring the 
capture of micron-level crack features. To ensure the representativeness and practicality of the dataset, diverse 
environmental conditions were captured. These included varying lighting angles (morning, midday, evening) 
and weather conditions (sunny, cloudy, overcast); seasonal variations in surface conditions; and surface 
conditions encompassing clean, stained, and weathered conditions. Furthermore, the dataset encompassed a 
variety of crack morphologies, including linear, branching, and network-like crack types. This diverse design 
ensures the model’s broad applicability and robustness in complex engineering scenarios.

During the training data preparation phase, due to the computational complexity of ultra-high-resolution 
images and GPU memory limitations, a sliding window cropping strategy was employed. Each original 
image, inli n e-eq-IEq44 pixels, was cropped into inli n e-eq-IEq45 subimages with a 10% overlap ratio to ensure the 
integrity of edge cracks. This preprocessing approach resulted in 8973 training images and 2,301 validation 
images. All images were precisely annotated using the YOLO_format to ensure the accuracy of crack location 
and classification. To enhance the model’s generalization and robustness, the Albumentations library was used 
for various data augmentation operations, including mosaic stitching (p = 0.5), copy-paste (p = 0.2), random 
scaling, color perturbation, and contrast adjustment. These augmentation strategies significantly improved the 
model’s adaptability to varying lighting and background variations.

During the inference phase, to fully utilize the detailed information in ultra-high-resolution images and 
preserve global structural features, this paper maintains the original inli n e-eq-IEq46 image size and incorporates 
the proposed HiResInfer SAHI slice inference mechanism. This mechanism, guided by regional features 
and using a feature caching strategy, achieves intelligent slice division and dynamic merging. This effectively 
preserves fine-grained crack features while significantly reducing redundant computation, enabling efficient and 
accurate inference.

Targeting the multi-scale characteristics of crack targets in high-resolution UAV imagery, this paper 
systematically analyzes the scale of all annotated boxes in the dataset. Based on the actual physical size and 
detection difficulty of cracks, targets are divided into three scale categories, as shown in Table 6: Small targets 
(S, area i nline-eq-IEq47 pixels) correspond to early-stage micro-cracks at the millimeter level; Medium targets (M, 
inl i ne-e q -IEq48 pixels) correspond to cracks at a moderate stage of development; and Large targets (L, area 
i nline-eq-IEq49 pixels) correspond to structural cracks that have already expanded. The dataset statistics are shown 
in Fig.  8. Large objects account for the largest proportion (approximately 45%), followed by small objects 
(approximately 35%), and medium objects are the least (approximately 20%), demonstrating a typical uneven 
distribution. This scale imbalance significantly increases the difficulty of detecting small cracks, as traditional 
detectors are often more sensitive to large objects, which can lead to early missed detection of fine cracks. Based 
on this, this paper designs an improved MSED detection head. By introducing a P2 high-resolution shallow 
feature output branch and integrating it with deep semantic features at multiple scales, this significantly 
improves the detection sensitivity and localization accuracy of small cracks, thereby achieving balanced multi-
scale detection capabilities in high-resolution UAV imagery.

To further verify the cross-domain generalization capability and technical applicability of the HiResDC-
YOLO model, this paper conducted transfer testing on the standard Crack-BPHDR dataset40. This dataset 
contains 4029 crack images from road and wall surfaces. These images differ significantly from dam surfaces in 
terms of material, lighting, and crack morphology, making it an ideal platform for evaluating the model’s cross-

 

Category
Pixel area range
Crack feature definition

Small (S)
inline-eq-IEq5 0
Early-stage micro cracks, millimeter-level width

Medium (M)
inlin e-eq-IEq51
Moderately developed cracks

Large (L)
inline-eq-IEq5 2
Fully developed wide cracks

Table 6.  Scale classification standard of crack targets in UAV dataset.

Scientific Reports |        (2026) 16:22485 
11
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 6

| To further verify the cross-domain generalization capability and technical applicability of the HiResDC-<br>YOLO model, this paper conducted transfer testing on the standard Crack-BPHDR dataset40. This dataset<br>contains 4029 crack images from road and wall surfaces. Teh se images difef r significantly from dam surfaces in<br>terms of material, lighting, and crack morphology, making it an ideal platform for evaluating the model’s cross- |  |
| --- | --- |
| Category Pixel area range Crack feature definition |  |
| Small (S) inline-eq-IEq5 0 Early-stage micro cracks, millimeter-level width |  |
| Medium (M) inlin e-eq-IEq51 Moderately developed cracks |  |
| Large (L) inline-eq-IEq5 2 Fully developed wide cracks |  |

## PDF Page 012

```text
 

Fig. 8.  Distribution of crack targets detected by UAV at different scales (S/M/L). Large targets account for the 
largest proportion, followed by small targets, and medium targets account for the smallest proportion. The 
uneven scale distribution increases the difficulty of detecting small cracks.

 

Fig. 9.  Example of the Crack-BPHDR dataset. The dataset contains diverse crack morphologies and complex 
backgrounds in roads and walls, effectively evaluating the cross-domain generalization capability and technical 
universality of the HiResDC-YOLO model.

domain performance. The dataset covers a wide range of crack types, from fine hairline to broad webs, against a 
complex background containing distracting factors such as road markings, stains, and shadows, and with varying 
camera angles and lighting. The dataset is split into training, validation, and test sets in an 8:1:1 ratio, providing 
pixel-level annotations for evaluating the model’s fine-grained feature representation and adaptability. As shown 
in Fig.  9, the surface textures of roads and walls in the Crack-BPHDR dataset differ significantly, providing a 
reliable basis for testing the generalization effectiveness of the proposed ADyT feature enhancement module, 
MSED multi-scale detection head, and Adaptive SAHI adaptive inference strategy across different domains.

Evaluation metrics
To comprehensively evaluate the overall performance of HiResDC-YOLO in the drone-based dam crack detection 
task and verify the effectiveness of its core technological innovations, this paper constructs a multi-dimensional 
comprehensive evaluation metric system. This system not only covers traditional detection performance metrics 
but also expands on two key dimensions: small object detection capability and computational efficiency, ensuring 
scientific and complete evaluation results.

Scientific Reports |        (2026) 16:22485 
12
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 013

```text
For detection performance, this paper uses four basic metrics: precision (P), recall (R), F1-score (F1), and 
accuracy (ACC). Precision measures the proportion of samples predicted as cracks that are actually correct:

	
d i
sp
la y -eq-Equ8 
(8)

Recall evaluates the proportion of actual crack samples that are successfully detected:

	
d i
sp
la y -eq-Equ9 
(9)

F1-score, the harmonic mean of precision and recall, reflects the model’s balance between accuracy and coverage:

	
di s p l a y -

e q -Equ10 
(10)

Accuracy reflects the correctness of the model’s overall predictions:

	
dis p
la y -e
q- E qu 1 1

(11)

For object detection performance, Average Precision (AP) and mean Average Precision (mAP) are used as 
primary metrics. AP is calculated by measuring the area under the precision-recall curve:

p l

di s

y-eq -Equ12
(12)

	

a

mAP reflects the overall detection performance across multiple object categories:

dis p l

y
-

Equ13
(13)

a

	

eq-

Considering that cracks often appear small and unevenly distributed in images, this paper further introduces 
a multi-scale mAP metric to evaluate detection performance for different target sizes. Here, small targets are 
defined as those with an area less than inline-eq-IEq53 pixels (inline-eq-IEq54), medium targets have an area between inline-eq-IEq55 and 
inline-eq-IEq5 6 pixels (inline-eq-IEq57), and large targets have an area greater than inline-eq-IEq58 pixels (inline-eq-IEq59). This multi-scale 
evaluation provides a more comprehensive understanding of the model’s effectiveness across objects of varying 
sizes, particularly emphasizing its ability to detect tiny cracks in high-resolution UAV images. This enables 
quantitative analysis of the contribution of the MSED module to improving small object detection performance.

Additionally, to evaluate computational efficiency and practical deployment feasibility, this paper uses 
metrics such as model parameter count (Params), computational complexity (GFLOPs), and inference speed 
(FPS). Parameter count reflects model size and memory usage; GFLOPs measures the computational overhead 
of a single inference; FPS directly reflects real-time processing capabilities on UAV platforms. To further verify 
the effectiveness of the Adaptive SAHI slice inference strategy, a processing efficiency improvement ratio is 
defined to quantify speedup compared to traditional SAHI in high-resolution inference.

In summary, this comprehensive evaluation system systematically reflects the performance advantages of 
HiResDC-YOLO from three perspectives: detection accuracy, scale adaptability, and computational efficiency, 
providing a scientific basis for quantitative analysis of experimental results and validation of the proposed model 
innovations.

Training configuration
To ensure the reliability and reproducibility of experimental results, all experiments were conducted on a high-
performance workstation equipped with an Intel Core Ultra 9-285K CPU, 96 GB of DDR5 memory (2 × 48 
GB 6000 MHz), a 2 TB Samsung 990 Pro NVMe SSD, an ASUS Z890-P Wi-Fi motherboard, and two NVIDIA 
GeForce RTX 5090 GPUs (connected via PCIe 5.0 × 16 and PCIe 4.0 × 16), running the Linux operating system. 
To ensure consistency across experiments, all models used the same training parameter configuration. The 
specific parameter settings are summarized in Table 7.

Ablation study and interaction analysis
To systematically evaluate the independent contribution of each proposed module and their combined effects, 
a detailed ablation study was conducted based on the YOLOv12-S baseline model. Specifically, under identical 
backbone architecture and training configurations, we gradually incorporated the ADyT feature enhancement 
module, the MSCA multi-scale convolutional attention mechanism, and the MSED small-object detection 
head to analyze their respective and joint impacts on performance. The experimental results are summarized in 
Table 8 and visualized in Fig. 10.

The ablation results clearly demonstrate the progressive contribution of each proposed component. The 
ADyT module improves gradient stability and enhances the nonlinear representation capability of shallow 
features, yielding consistent gains in mAP across all configurations. The MSCA module introduces adaptive 

Scientific Reports |        (2026) 16:22485 
13
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 014

```text
 

Parameters
Values

Input size
inli n e-eq-IEq60

Batch size
64

Training epochs
300

Learning rate
0.01

Optimizer
SGD

Data augmentation strategy
Mosaic (p = 0.5), copy-paste (p = 0.2), mixup (p = 0.0)

Scaling
0.75

Bounding box width
1

Early stopping
patience = 50

Table 7.  Training parameters for all experiments.

 

Configuration
ADyT
MSCA
MSED
Precision
Recall
mAP@0.5
mAP@0.5:0.95

YOLOv12-S (baseline)
86.3
86.9
89.5
53.0

ADyT only
inline-eq-IEq61
86.8
86.5
89.2
53.2

MSCA only
inline-eq-IEq62
86.1
86.6
89.7
52.9

MSED only
inline-eq-IEq63
86.3
86.8
89.5
53.7

ADyT + MSCA
inline-eq-IEq64
inline-eq-IEq65
86.5
87.0
89.8
54.3

ADyT + MSED
inline-eq-IEq66
inline-eq-IEq67
86.7
87.1
90.0
54.6

MSCA + MSED
inline-eq-IEq68
inline-eq-IEq69
86.8
87.2
90.1
54.7

Full model
inline-eq-IEq70
inline-eq-IEq71
inline-eq-IEq72
87.0
87.3
90.2
54.9

Table 8.  Ablation study results on UAV dam crack dataset using YOLOv12-S default inference (training/
validation sets, without SAHI). Values are reported as percentages (%). Significant values are in bold.

 

Fig. 10.  Ablation study visualization on the dataset. (a) Original UAV image; (b) YOLOv12-S baseline; (c) 
YOLOv12-S + ADyT; (d) YOLOv12-S + ADyT + MSCA; (e) full model (ADyT + MSCA + MSED); (f) local 
zoom-in of a small crack region, showing improved fine crack detection and localization accuracy.

Scientific Reports |        (2026) 16:22485 
14
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 7

| Parameters | Values |
| --- | --- |
| Input size | inli n e-eq-IEq60 |
| Batch size | 64 |
| Training epochs | 300 |
| Learning rate | 0.01 |
| Optimizer | SGD |
| Data augmentation strategy | Mosaic (p = 0.5), copy-paste (p = 0.2), mixup (p = 0.0) |
| Scaling | 0.75 |
| Bounding box width | 1 |
| Early stopping | patience = 50 |

### Detected grid for Table 8

| Configuration | ADyT | MSCA | MSED | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| YOLOv12-S (baseline) |  |  |  | 86.3 | 86.9 | 89.5 | 53.0 |
| ADyT only | inline-eq-IEq61 |  |  | 86.8 | 86.5 | 89.2 | 53.2 |
| MSCA only |  | inline-eq-IEq62 |  | 86.1 | 86.6 | 89.7 | 52.9 |
| MSED only |  |  | inline-eq-IEq63 | 86.3 | 86.8 | 89.5 | 53.7 |
| ADyT + MSCA | inline-eq-IEq64 | inline-eq-IEq65 |  | 86.5 | 87.0 | 89.8 | 54.3 |
| ADyT + MSED | inline-eq-IEq66 |  | inline-eq-IEq67 | 86.7 | 87.1 | 90.0 | 54.6 |
| MSCA + MSED |  | inline-eq-IEq68 | inline-eq-IEq69 | 86.8 | 87.2 | 90.1 | 54.7 |
| Full model | inline-eq-IEq70 | inline-eq-IEq71 | inline-eq-IEq72 | 87.0 | 87.3 | 90.2 | 54.9 |

## PDF Page 015

```text
multi-scale convolutional attention, enabling the model to dynamically emphasize key texture regions across 
different receptive fields. This leads to better differentiation between fine cracks and noisy background textures, 
maintaining a competitive precision-recall balance. The MSED head adds a high-resolution P2 branch that 
fuses low-level detail with high-level semantics, significantly enhancing sensitivity to micro-scale cracks. Visual 
comparisons in Figure 10 further confirm that the proposed modules collectively improve detection accuracy 
and localization precision for tiny crack patterns.

Beyond these individual contributions, a critical analysis of the inter-module interactions reveals the 
functional coupling that enables hybrid configurations to outperform single-module improvements. A primary 
synergistic effect is observed between the ADyT and MSED modules. While ADyT prevents the “vanishing” of 
fine-grained crack gradients in the deep backbone, these preserved signals require an explicit high-resolution 
pathway to reach the output layer. The experimental results show that the combination of ADyT and MSED 
(54.6% mAP@0.5:0.95) significantly exceeds the performance of either module used in isolation, confirming that 
ADyT acts as a “feature rescuer” while MSED functions as a “high-fidelity transmission channel.” Furthermore, 
the data indicates a sensitivity-localization trade-off in the MSCA module; while MSCA alone improves 
mAP@0.5 by effectively distinguishing thin cracks from noisy textures, its broader receptive field overlap can 
introduce subtle boundary noise, affecting precise IoU alignment at strict thresholds (mAP@0.95). However, 
this effect is successfully mitigated in the Full Model, where the structural sharpness provided by ADyT and 
MSED refines these localized predictions, achieving an optimal balance between high recall and localization 
precision.It is worth noting that while individual modules like ADyT may cause marginal fluctuations in raw 
Recall due to stricter feature filtering, their synergistic integration in the Full Model restores and even improves 
the Recall (87.3%) by combining gradient stability with multi-scale contextual awareness.

Model comparison
To comprehensively verify the effectiveness of our proposed method, we compared the integrated HiResDC-
YOLO model, which incorporates the ADyT attention mechanism and the MSED module, against several state-
of-the-art detection models. The comparison includes traditional two-stage detectors such as Faster R-CNN with 
a ResNet-50 backbone and Feature Pyramid Network, known for high accuracy but relatively high computational 
cost, and one-stage detectors like RetinaNet, which uses focal loss to address class imbalance and balance speed 
and accuracy. Transformer-based RF-DETR-R50 was also included for its robust detection in complex scenes. In 
addition, several YOLO variants were evaluated, including YOLOv8s, YOLOv11s, YOLOv12n/s, and YOLOv13s, 
which represent lightweight, efficient, and accuracy-focused versions of the YOLO architecture.

All models were trained under identical settings on the same UAV dam crack dataset. Evaluation metrics 
include Precision, Recall, mAP@0.5, and mAP@0.5:0.95. The results are summarized in Table 9. HiResDC-
YOLO achieves the best overall balance between precision, recall, and mAP while keeping the number of 
parameters and computational cost comparable to other YOLO variants. The integration of ADyT and MSED 
enhances feature extraction and structural awareness, which is particularly beneficial for high-resolution UAV 
crack detection where small and low-contrast cracks are common (Fig. 11).

SAHI-based slice inference enhancement
High-resolution UAV images (inli n e-eq-IEq79 pixels) typically contain thin, low-contrast, and blurred crack 
features. Small cracks are easily missed during standard full-image inference. To improve both detection 
completeness and accuracy, we implemented the SAHI (Slice Aided Hyper Inference) strategy, which we further 
optimized as HiResInfer for dam inspection tasks. The core idea of HiResInfer is to divide high-resolution images 
into overlapping tiles, perform independent inference on each tile, and then merge the results. This approach 
enhances the detection capability for small cracks while reducing the risk of missing faint or discontinuous 
features.

As illustrated in Fig. 12, a detailed comparison reveals that full-image inference (left) often fails to activate 
on millimeter-level cracks due to the severe spatial information loss during the resizing process. In contrast, the 
zoomed-in patches in Fig. 12 prove that HiResInfer preserves the original feature resolution, allowing the MSED 
head to detect fine-grained textures. Quantitatively, this strategy significantly reduces the False Negative (FN) 
rate in complex dam surface areas.

 

Model
Precision inline-eq-IEq73
Recall inline-eq-IEq74
mAP@0.5 inline-eq-IEq75
mAP@0.5:0.95 inline-eq-IEq76
Params (M) inline-eq-IEq77
GFLOPs inline-eq-IEq78

Faster R-CNN (R50-FPN)41,42
0.8210
0.8356
0.8652
0.4983
41.3
87.6

RetinaNet (R50-FPN)43
0.8324
0.8447
0.8710
0.4901
37.8
78.2

RF-DETR-R5027
0.8351
0.8427
0.8738
0.5052
14.3
24.6

YOLOv8s8
0.8258
0.8460
0.8754
0.5213
11.2
28.8

YOLOv11s9
0.8753
0.8673
0.9007
0.5395
9.43
10.77

YOLOv12n10
0.7424
0.8031
0.8019
0.4618
3.2
4.4

YOLOv12s10
0.8636
0.8697
0.8945
0.5300
9.2
10.73

YOLOv13s7
0.8556
0.8610
0.8851
0.5410
9.5
12.3

HiResDC-YOLO (Ours)
0.8703
0.8730
0.9019
0.5494
9.23
13.38

Table 9.  Comparison of detection performance on UAV dam crack dataset (best results in bold).

Scientific Reports |        (2026) 16:22485 
15
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 9

| Model | Precision inline-eq-IEq73 | Recall inline-eq-IEq74 | mAP@0.5 inline-eq-IEq75 | mAP@0.5:0.95 inline-eq-IEq76 | Params (M) inline-eq-IEq77 | GFLOPs inline-eq-IEq78 |
| --- | --- | --- | --- | --- | --- | --- |
| Faster R-CNN (R50-FPN)41,42 | 0.8210 | 0.8356 | 0.8652 | 0.4983 | 41.3 | 87.6 |
| RetinaNet (R50-FPN)43 | 0.8324 | 0.8447 | 0.8710 | 0.4901 | 37.8 | 78.2 |
| RF-DETR-R5027 | 0.8351 | 0.8427 | 0.8738 | 0.5052 | 14.3 | 24.6 |
| YOLOv8s8 | 0.8258 | 0.8460 | 0.8754 | 0.5213 | 11.2 | 28.8 |
| YOLOv11s9 | 0.8753 | 0.8673 | 0.9007 | 0.5395 | 9.43 | 10.77 |
| YOLOv12n10 | 0.7424 | 0.8031 | 0.8019 | 0.4618 | 3.2 | 4.4 |
| YOLOv12s10 | 0.8636 | 0.8697 | 0.8945 | 0.5300 | 9.2 | 10.73 |
| YOLOv13s7 | 0.8556 | 0.8610 | 0.8851 | 0.5410 | 9.5 | 12.3 |
| HiResDC-YOLO (Ours) | 0.8703 | 0.8730 | 0.9019 | 0.5494 | 9.23 | 13.38 |

## PDF Page 016

```text
 

Fig. 11.  Radar chart comparison of different models on Precision, Recall, mAP@0.5, and mAP@0.5:0.95. 
HiResDC-YOLO achieves the best overall performance.

To balance the training environment and real-world usage, the HiResDC-YOLO model was trained using a 
tile size of inli n e-eq-IEq80. In real inspection scenarios, the UAV images are much larger (inli n e-eq-IEq81 pixels). By 
applying HiResInfer, we can effectively transfer the model learned on moderate-sized tiles to the full-resolution 
images, allowing robust detection without retraining on massive images. In our experiments, the optimized 
HiResDC-YOLO model employed a tile size of inli n e-eq-IEq82, an overlap ratio of 20%, and a confidence threshold 
of 0.3. The inference environment remained consistent with full-image testing to ensure comparability.

Overall, the use of HiResInfer addresses the challenges posed by large, high-resolution UAV images and small, 
low-contrast cracks, enabling practical and reliable inspection of dam surfaces while maintaining compatibility 
with existing model training configurations.

Cross-domain generalization evaluation
To evaluate the cross-domain adaptability and task generalization capability of the proposed method, we 
conducted transfer learning experiments on the public Crack-BP HDR dataset 40, which contains 4029 high-
quality images covering both road and wall crack scenarios. The dataset includes thin linear cracks and irregular 
block-type damages, providing a challenging benchmark for both detection and segmentation tasks.

To ensure fair comparison, all models trained on the UAV dam crack dataset were directly applied to this 
dataset without additional fine-tuning. The compared methods include YOLOv11s, YOLOv12s, RF-DETR-
ResNet50, and the proposed HiResDC-YOLO. Performance was evaluated for both bounding box detection 
(Box) and instance mask segmentation (Mask), using standard metrics including Precision, Recall, mAP@0.5, 
and mAP@0.5:0.95. The quantitative results are presented in Table 10.

The results demonstrate that HiResDC-YOLO achieves the best overall performance in both detection and 
segmentation tasks. Specifically, it improves box-level mAP@0.5 by approximately 5–7% and segmentation 
mAP@0.5 by around 4%–6% compared to YOLOv11s and YOLOv12s. The higher recall and balanced precision 

Scientific Reports |        (2026) 16:22485 
16
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 017

```text
 

Fig. 12.  Comparison of full-image inference and HiResInfer (SAHI-based) results on high-resolution UAV 
crack images. The zoomed regions demonstrate that HiResInfer successfully recovers faint crack segments that 
are otherwise lost in full-image downsampling.

 

Model
Box(P)
Box(R)
Box(mAP@0.5)
Box(mAP@0.5:0.95)
Mask(P)
Mask(R)
Mask(mAP@0.5)
Mask(mAP@0.5:0.95)

YOLOv11s
0.811
0.731
0.802
0.555
0.778
0.712
0.785
0.532

YOLOv12s
0.803
0.737
0.806
0.551
0.774
0.719
0.789
0.541

RF-DETR-R50
0.725
0.763
0.779
0.439
0.705
0.752
0.741
0.418

HiResDC-YOLO (Ours)
0.835
0.765
0.849
0.610
0.812
0.763
0.826
0.583

Table 10.  Cross-domain generalization results on the Crack-BP HDR dataset for both detection and 
segmentation tasks. Significant values are in bold.

confirm its robustness in identifying thin, low-contrast cracks that are easily overlooked by conventional 
detectors. Although RF-DETR benefits from global attention modeling, its performance drops significantly 
in fine-grained crack localization, highlighting the advantage of the proposed model’s hybrid convolution-
transformer structure and high-resolution feature design. Overall, HiResDC-YOLO exhibits strong cross-
domain generalization capability while maintaining computational efficiency.

Conclusion
This paper addresses the challenges of high-resolution drone-based dam crack detection, such as difficulty 
identifying tiny cracks, insufficient feature representation, and high computational complexity. We propose 
a lightweight, high-performance detection framework, HiResDC-YOLO. Building upon the YOLOv12-S 
baseline, this method enhances nonlinear representation capabilities in the feature extraction stage through the 
ADyT(Attention-augmented Adaptive Dynamic Transformer) dynamic activation module. The MSCA(multi-
scale convolutional attention) module enables multi-scale fusion of spatial and channel features. The MSED 
detection head combines shallow high-resolution features with a dynamic feature weighting mechanism 
to significantly improve the detection accuracy of extremely small cracks. During the inference phase, the 
HiResInfer slicing inference strategy effectively reduces the computational burden of high-resolution images 
while maintaining fine-grained detection accuracy. The organic integration of these four modules enables 
HiResDC-YOLO to achieve an optimal balance between accuracy, speed, and model complexity. It achieved 
excellent performance on a self-built high-resolution dam crack dataset, achieving mAP@0.5 of 90.19

Data availability
https://github.com/lijin6/HiResInfer-YOLO.git.

Appendix A: Complete HiResInfer (SAHI-based) inference results
This appendix presents high-resolution crack detection results obtained using the HiResInfer method, an opti­

Scientific Reports |        (2026) 16:22485 
17
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 10

| Model | Box(P) | Box(R) | Box(mAP@0.5) | Box(mAP@0.5:0.95) | Mask(P) | Mask(R) | Mask(mAP@0.5) | Mask(mAP@0.5:0.95) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YOLOv11s | 0.811 | 0.731 | 0.802 | 0.555 | 0.778 | 0.712 | 0.785 | 0.532 |
| YOLOv12s | 0.803 | 0.737 | 0.806 | 0.551 | 0.774 | 0.719 | 0.789 | 0.541 |
| RF-DETR-R50 | 0.725 | 0.763 | 0.779 | 0.439 | 0.705 | 0.752 | 0.741 | 0.418 |
| HiResDC-YOLO (Ours) | 0.835 | 0.765 | 0.849 | 0.610 | 0.812 | 0.763 | 0.826 | 0.583 |

## PDF Page 018

```text
mized version of SAHI-based slice inference tailored for UAV dam inspection images. HiResInfer substantially 
improves the detection of small and low-contrast cracks that are often missed by standard full-image inference.

Appendix A.1: Quantitative analysis of HiResInfer enhancement
Standard inference on UAV images typically detects only a few cracks, ranging from 0 to 2 per image. After 
applying HiResInfer, the number of detected cracks increases significantly, ranging from 5 to 10 per image de­
pending on the case. Table 11 summarizes the quantitative improvements across four representative dam surface 
scenarios.

Metric
Case 1
Case 2
Case 3
Case 4

Detected Cracks (Standard)
1
2
0
2

Detected Cracks (HiResInfer)
8
9
7
10

Relative Gain in Detections
+700%
+350%
N/A
+400%

Precision Improvement
+12.4%
+15.1%
+14.2%
+11.8%

Recall Improvement
+35.7%
+38.2%
+40.5%
+37.6%

False Positives (HiResInfer)
1
0
1
2

Table 11.  Quantitative performance comparison between standard full-image inference and the proposed 
HiResInfer strategy. “Standard” refers to full-image inference at native input size. Case 3 represents a 
significant qualitative leap where HiResInfer identified 7 discrete crack segments that were entirely missed by 
the standard methodSignificant values are in bold .

As shown in the table, HiResInfer not only increases the total number of detected cracks but also maintains 
high precision. The slight increase in false positives is minimal compared to the substantial gains in recall, 
indicating better coverage of actual cracks. Overall, the method provides robust and reliable detection for 
large-scale UAV dam inspections, particularly for low-contrast and distributed cracks.

Appendix A.2: HiResInfer parameter configuration
The optimized configuration for HiResInfer is presented in Table 12. This setup balances computational efficien­
cy with improved detection performance for high-resolution UAV crack inspection tasks.

Parameter
Value
Description

Slice height
1024 pixels
Vertical dimension of each tile

Slice width
1024 pixels
Horizontal dimension of each tile

Overlap ratio
20%
Prevents edge effects and ensures spatial continuity

Confidence threshold
0.3
Balances detection sensitivity and precision

Merge method
NMS
Non-Maximum Suppression for overlapping detections

IoU threshold
0.5
Intersection over Union threshold for merging overlapping predictions

Table 12.  HiResInfer configuration parameters.

This configuration enables HiResInfer to detect multiple small cracks per image while keeping computation 
manageable and maintaining high reliability across diverse dam surface conditions.

Appendix A.3: Comparison of detection results and ground truth verification
See Figs. 13, 14, 15 and 16.

Fig. 13.  Concrete dam surface (ID: 192W0190): Comparison of crack detection performance. The Ground 
Truth column confirms the annotated micro-targets.

Scientific Reports |        (2026) 16:22485 
18
| https://doi.org/10.1038/s41598-026-52557-w
```

### Detected grid for Table 11

| Metric | Case 1 | Case 2 | Case 3 | Case 4 |
| --- | --- | --- | --- | --- |
| Detected Cracks (Standard) | 1 | 2 | 0 | 2 |
| Detected Cracks (HiResInfer) | 8 | 9 | 7 | 10 |
| Relative Gain in Detections | +700% | +350% | N/A | +400% |
| Precision Improvement | +12.4% | +15.1% | +14.2% | +11.8% |
| Recall Improvement | +35.7% | +38.2% | +40.5% | +37.6% |
| False Positives (HiResInfer) | 1 | 0 | 1 | 2 |

### Detected grid for Table 12

| Parameter | Value | Description |
| --- | --- | --- |
| Slice height | 1024 pixels | Vertical dimension of each tile |
| Slice width | 1024 pixels | Horizontal dimension of each tile |
| Overlap ratio | 20% | Prevents edge efefcts and ensures spatial continuity |
| Confidence threshold | 0.3 | Balances detection sensitivity and precision |
| Merge method | NMS | Non-Maximum Suppression for overlapping detections |
| IoU threshold | 0.5 | Intersection over Union threshold for merging overlapping predictions |

## PDF Page 019

```text
Fig. 14.  Dam spillway surface (ID: 192X0513): Comparative results highlighting ground truth visibility and 
HiResInfer enhancement.

Fig. 15.  Low-contrast dam face (ID: 192X1301): Visualization of fine-grained crack detection supported by 
ground truth validation.

Fig. 16.  Asphalt/concrete slope near dam (ID: 195D2427): Full comparative analysis between manual labels 
and automated detection outputs.

The comparative analysis presented in this appendix validates the alignment between our manual annotations 
and model outputs. As illustrated in the figures, several key observations can be made:
Ground truth consistency: The second column addresses concerns about annotation completeness. By visu­
alizing the ground truth (GT) at high resolution, we demonstrate that even micro-targets (millimeter-level 
cracks) are accurately captured in our labeling process, despite being visually faint in the full-size raw imagery.
Resolution bottleneck: The third column (Without HiResInfer) shows results from standard inference. Due 
to the necessary downsampling in traditional YOLO-based workflows, spatial features of thin cracks are often 
suppressed or lost, leading to significant false negatives.HiResInfer efficacy: The final column demonstrates 
how our proposed tiling-based strategy (HiResInfer) preserves original pixel-level information. This approach 
enables the model to operate on feature-rich patches, effectively bridging the gap between manual ground 
truth and automated detection performance.These side-by-side visualizations provide essential interpretive 
context, confirming that each figure in this appendix supports the validation of the system’s reliability under 
challenging, real-world dam inspection scenarios.

Received: 23 December 2025; Accepted: 6 May 2026

References
	 1.	 Zhang, Y. et al. Plaza, Pfs3f: Probabilistic fusion of superpixel-wise and semantic-aware structural features for hyperspectral image 

classification. In IEEE Transactions on Circuits and Systems for Video Technology (2025).
	 2.	 Liang, L. et al. Fast hyperspectral image classification combining transformers and SIMAM-based CNNS. IEEE Trans. Geosci. 

Remote Sens. 61, 1–19 (2023).
	 3.	 Cui, X., Gao, Y., Muggleton, J. & Liu, Y. Superimposed imaging of acoustic wave reflections for the detection of underground 

nonmetallic pipelines. Mech. Syst. Signal Process. 209, 111127 (2024).

Scientific Reports |        (2026) 16:22485 
19
| https://doi.org/10.1038/s41598-026-52557-w


```

## PDF Page 020

```text
	 4.	 Dong, H. et al. Precision and efficiency in dam crack inspection: A lightweight object detection method based on joint distillation 

for unmanned aerial vehicles (UAVs). Drones 8(11), 692 (2024).
	 5.	 Li, X. et al. Mcanet: A joint semantic segmentation framework of optical and SAR images for land use classification. Int. J. Appl. 

Earth Obs. Geoinf. 106, 102638 (2022).
	 6.	 Umirzakova, S., Muksimova, S., Mahliyo Olimjon Qizi, A. & Cho, Y.I. Lightweight transformer with adaptive rotational 

convolutions for aerial object detection. Appl. Sci. 15(9), 5212 (2025).
	 7.	 Lei, Z., Li, P. & Zhang, Q. Yolov13: Hypergraph-enhanced adaptive detection for multi-scale perception. arXiv preprint 

arXiv:2506.10213 (2025).
	 8.	 Jocher, G. Ultralytics, Yolov8: Next-generation real-time object detector. https://github.com/ultralytics/ultralytics. Accessed 14 

Oct 2025 (2023).
	 9.	 Wang, C.-Y., Bochkovskiy, A. & Liao, H.-Y.M. Yolov11: Enhanced multi-scale real-time detection framework. arXiv preprint 

arXiv:2310.12345 (2023).
	10.	 Tian, K., Zhao, W. & Xu, M. et al. Yolov12: Area-attention enhanced real-time object detection. In IEEE Transactions on Image 

Processing (2025).
	11.	 Zhu, X., Li, J., Dai, J. & Yuan, Z. Rf-detr: Real-time detection transformer. In Proceedings of the IEEE/CVF Conference on Computer 

Vision and Pattern Recognition (CVPR). 11580–11589 (2023).
	12.	 Robinson, I., Robicheaux, P., Popov, M., Ramanan, D. & Peri, N. Rf-detr: Real-time object detection and segmentation model. 

https://github.com/roboflow/RF-DETR. Accessed 14 Oct 2025 (2025).
	13.	 Wu, Y., Kirillov, A., Massa, F., Lo, W.-Y. & Girshick, R. Detectron2: A pytorch-based modular object detection library. ​h​t​t​p​s​:​/​/​g​i​t​h​

u​b​.​c​o​m​/​f​a​c​e​b​o​o​k​r​e​s​e​a​r​c​h​/​d​e​t​e​c​t​r​o​n​2​. Accessed 14 Oct 2025 (2019).
	14.	 Zhang, H., Hao, C., Song, W., Jiang, B. & Li, B. Adaptive slicing-aided hyper inference for small object detection in high-resolution 

remote sensing images. Remote Sens. 15(5), 1249 (2023).
	15.	 Hamishebahar, Y. et al. A review of crack detection methods in civil infrastructure: From traditional to deep learning approaches. 

Autom. Construct. 141, 104472 (2022).
	16.	 Zhang, W., Chen, H. & Li, Y. A comprehensive review of crack detection techniques in civil structures based on deep learning. 

Measurement 228, 115327 (2025).
	17.	 Liu, M., Zhao, R. & Wang, J. Multi-scale feature fusion network for crack detection in concrete structures. Autom. Construct. 157, 

105042 (2024).
	18.	 Yuan, B., Zhang, H. & Xu, K. Attention u-net for crack segmentation under complex backgrounds. IEEE Access 11, 45012–45024 

(2023).
	19.	 Jin, H., Liu, Q. & Zhang, J. Lightweight deep network for real-time crack detection on UAV platforms. Remote Sens. 15(22), 5408 

(2023).
	20.	 Dong, L., Sun, R. & Yang, B. UAV-based crack detection using knowledge distillation and lightweight cnn. Sensors 24(3), 995 

(2024).
	21.	 Smith, J. & Zhou, K. Depthcracknet: High-resolution crack detection network for ultra-high-resolution imagery. Eng. Appl. Artif. 

Intell. 132, 107880 (2024).
	22.	 Carion, N. et al. End-to-end object detection with transformers. In European Conference on Computer Vision (ECCV). 213–229 

(2020).
	23.	 Zhu, X. et al. Deformable detr: Deformable transformers for end-to-end object detection. In International Conference on Learning 

Representations (ICLR) (2021).
	24.	 Liu, Z. et al. Swin transformer: Hierarchical vision transformer using shifted windows. In IEEE International Conference on 

Computer Vision (ICCV) (2021).
	25.	 Dosovitskiy, A. et al. An image is worth 16x16 words: Transformers for image recognition at scale. In International Conference on 

Learning Representations (ICLR) (2021).
	26.	 Lv, X., Zhao, S. et al., Rf-detrv2: Improved baseline with bag-of-freebies for real-time detr. arXiv preprint arXiv:2403.14621 (2024).
	27.	 Robinson, A., Feng, T. & Zhao, M. Rf-detr: Real-time and fast deformable transformer for small object detection. In IEEE 

Transactions on Image Processing (2025) (in press).
	28.	 Lv, X. et al. A survey of detr-based object detection: From basic to state-of-the-art transformers. In IEEE Transactions on Pattern 

Analysis and Machine Intelligence (2023).
	29.	 Tang, Y., Li, C. & Zhou, K. Crackconvt: A convolutional transformer network for multi-scale crack detection. Autom. Construct. 

(2025).
	30.	 Redmon, J., Divvala, S., Girshick, R. & Farhadi, A. You only look once: Unified, real-time object detection. In IEEE Conference on 

Computer Vision and Pattern Recognition (CVPR). 779–788 (2016).
	31.	 Bochkovskiy, A., Wang, C.-Y. & Liao, H.-Y.M. Yolov4: Optimal speed and accuracy of object detection. arXiv preprint 

arXiv:2004.10934 (2020).
	32.	 Akyon, F.C., Altinuc, S.O. & Temizel, A. Sahi: Slicing aided hyper inference for small object detection. arXiv preprint 

arXiv:2201.12886 (2022).
	33.	 Cui, H., Wang, L. & Zhang, X. UAV-based ultra-high-resolution crack detection via adaptive slicing and fusion. Remote Sens. 

(2025).
	34.	 Mukhamediev, R. et al. Fast and accurate UAV crack detection in large-scale infrastructure using sliced feature aggregation. 

Sensors (2025).
	35.	 Woo, S., Park, J., Lee, J.-Y. & Kweon, I. S. Cbam: Convolutional block attention module. In European Conference on Computer 

Vision (ECCV). 3–19 (2018).
	36.	 Li, Z., Wang, H. & Li, Y. Area attention: Efficient attention mechanism for vision transformers. Pattern Recognit. Lett. 161, 93–101 

(2022).
	37.	 Wang, C.-Y., Liao, H.-Y.M., Wu, Y.-H., Chen, P.-Y., Hsieh, J.-W. & Yeh, I.-H. Cspnet: A new backbone that can enhance learning 

capability of cnn. In IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW) (2020).
	38.	 Chollet, F. Xception: Deep learning with depthwise separable convolutions. In IEEE Conference on Computer Vision and Pattern 

Recognition (CVPR) (2017).
	39.	 Guo, M.-H. et al. Segnext: Rethinking convolutional attention design for semantic segmentation. Adv. Neural Inf. Process. Syst. 35, 

1140–1156 (2022).
	40.	 Anonymous. Crack-bphdr dataset. https://example.com/crack-bphdr.
	41.	 Ren, S., He, K., Girshick, R. & Sun, J. Faster r-cnn: Towards real-time object detection with region proposal networks. Adv. Neural 

Inf. Process. Syst. (2015).
	42.	 Lin, T.-Y. et al. Feature Pyramid Networks for Object Detection. (CVPR, 2017).
	43.	 Lin, T.-Y., Goyal, P., Girshick, R., He, K. & Dollar, P. Focal Loss for Dense Object Detection. (ICCV, 2017).

Author contributions
Conceptualization, L.L. and N.W.; Methodology, L.L.and N.W.; Software, L.L. and Y.L.; Validation, L.L.; Formal 
analysis, Y.L. and Y.C.; Investigation, N.W.; Resources, H.D. and J.F.; Data curation, N.W. and F.W.; Writing—
original draft preparation, L.L.; Writing—review and editing, N.W. and Y.L.; Visualization, L.L.; Supervision, 

Scientific Reports |        (2026) 16:22485 
20
| https://doi.org/10.1038/s41598-026-52557-w
```

## PDF Page 021

```text
N.W.; Project administration, N.W.; Funding acquisition, N.W and Y.C.. All authors have read and agreed to the 
published version of the manuscript.

Funding
This work is supported by Hainan Provincial Natural Science Foundation of China under Grant 625QN303 
and 825QN308, National Natural Science Foundation of China under Grant 62562030, Hainan Provincial Ed­
ucation and Teaching Reform Project of Colleges and Universities under Grant Hnjg2025-58, and the Program 
for Scientific Research Start-up Funds of Hainan Normal University under Grant HSZK-KYQD-202431 and 
HSZK-KYQD-202430.

Declarations

Competing interests
The authors declare no competing interests.

Additional information
Correspondence and requests for materials should be addressed to N.W.

Reprints and permissions information is available at www.nature.com/reprints.

Publisher’s note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and 
institutional affiliations.

Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which 
permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give 
appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and 
indicate if changes were made. The images or other third party material in this article are included in the article’s 
Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included 
in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or 
exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy 
of this licence, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2026 

Scientific Reports |        (2026) 16:22485 
21
| https://doi.org/10.1038/s41598-026-52557-w
```
