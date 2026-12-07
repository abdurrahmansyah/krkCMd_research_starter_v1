---
paper_id: "LIT-144"
original_filename: "2026 UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection.pdf"
original_relative_path: "papers/2026 UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection.pdf"
original_pdf_sha256: "05171271d3effc839ac9ca77f7dca3c1bc9e80770377988bee1252abc294eca1"
title: "UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection"
authors: " and Zheng, Huijie and  and Xiong, Wen and  and Zhu, Yanjie and  and Ma, Xiangteng"
year: 2026
journal_or_conference: "e-Journal of Nondestructive Testing"
doi: "10.58286/33964"
pdf_page_count: 9
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "FULL_TEXT_REVIEWED"
---

## PDF Page 001

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

UAV-Based Data Acquisition Strategy for 0.2 mm 

Crack Detection in Bridge Inspection 

Huijie Zheng 1, Wen Xiong 1, Yanjie Zhu 1, Xiangteng Ma 1 
1 Department of Bridge Engineering, School of Transportation, Southeast University, 
Nanjing, 211189, China.  
*Corresponding author: Yanjie Zhu (Email: yanjie@seu.edu.cn) 

More info about this article: https://www.ndt.net/?id=33964

Abstract. During the service life of bridges, fine cracks with widths around 0.2 mm 
are critical indicators for structural safety and are explicitly required to be detected by 
inspection codes. However, such cracks are difficult to identify on large and 
inaccessible bridge components using UAV-based inspection at practical distances. 
To address this challenge, this study develops a UAV-based data acquisition strategy 
aligned with the 0.2 mm crack detection requirement. Controlled experiments were 
conducted on a damaged beam using a DJI Matrice 4T UAV, with imaging distances 
ranging from 2.5 m to 45.0 m. A total of 280 images were collected, annotated at the 
pixel level, and evaluated using a standard YOLO11 segmentation model without 
architectural modification. Results show that illumination variation has limited 
influence under simulated conditions, with recall above 0.80 and mIoU above 0.65. 
Notably, 0.2 mm cracks can be reliably detected when the imaging distance is within 
25.5 m, corresponding to a ground sampling distance of approximately 1.29 mm per 
pixel. These results offer a practical framework for selecting UAV flight distances 
and imaging parameters to ensure reliable detection of code-specified crack widths in 
bridge inspections. 
Keywords: bridge engineering, 0.2 mm crack detection, UAV-based, data acquisition 

1. Introduction  

During the long-term service of bridges, concrete structures inevitably develop various forms of 
cracks due to multiple factors such as repeated vehicle loading, temperature variation, material 
shrinkage and creep, and environmental erosion [1]. Cracks are not only the most direct and earliest 
external signs of structural deterioration but also an important indicator reflecting changes in internal 
stress states and degradation of durability performance. Once cracks become wide enough, corrosive 
agents like water, oxygen, and chloride ions can enter the concrete, accelerating steel corrosion and 
causing the protective layer to spall. This, in turn, leads to a deterioration in structural stiffness and a 
reduction in load-bearing capacity, thereby shortening the service life of the bridge [2]. Therefore, 
timely and accurate detection and quantitative evaluation of cracks are fundamental for ensuring safe 
bridge operation and supporting scientific maintenance decisions. 
In practical engineering, fine cracks with widths not exceeding 0.2 mm exhibit typical characteristics 
of early-stage damage. Although the immediate impact of such cracks on structural load-bearing 
capacity is limited, they often indicate the onset of durability degradation and serve as precursors to 
further crack propagation and reinforcement corrosion. Current bridge design and maintenance 
specifications commonly adopt 0.2 mm as a key threshold for crack control and durability assessment 
of concrete structures [3]. Therefore, achieving stable identification of 0.2 mm cracks is of significant 
engineering importance for establishing preventive maintenance systems and delaying the evolution 
of structural deterioration. 
Traditional bridge crack inspection primarily relies on manual close-range visual inspection, or on-
site observation using equipment such as inspection vehicles and scaffolding. This approach suffers 

 
1 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 

https://doi.org/10.58286/33964
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

from low inspection efficiency, a high degree of subjectivity, significant risks associated with 
working at height, and difficulties in digitally storing inspection results. Consequently, it is no longer 
able to meet the practical demands of large-scale networked management and precision maintenance 
of bridges. With the widespread application of UAV platforms in infrastructure inspection, UAV-
based bridge crack detection has gradually become a research hotspot. Cui et al. [4] proposed a UAV-
based bridge inspection method that enables real-time detection and localization of cracks in hard-to-
access areas. This approach shows that UAVs can enhance inspection efficiency, automate processes, 
and adapt to complex environments. Chen et al. [5] proposed a crack detection method combining 
UAV close-range image acquisition and image segmentation, showing that UAVs can efficiently 
obtain surface damage information in inaccessible areas and provide reliable data support for 
automatic crack recognition and quantitative evaluation. Na et al. [6] utilized UAV-acquired high-
resolution images combined with deep learning to detect multiple types of damage, indicating that 
UAVs offer an efficient and safe inspection approach with strong engineering applicability. Overall, 
drones offer high maneuverability, wide coverage, and relatively low cost. They capture images of 
critical bridge sections without disrupting traffic, providing a reliable foundation for automatic crack 
identification and quantitative analysis. 
With the continuous advancement of deep learning technologies, intelligent analysis based on UAV 
imagery has provided a new technical pathway for routine bridge inspection. Using UAV-acquired 
image data for deep learning-based detection is now a key method for improving inspection efficiency 
and accessibility in complex structural areas. Ni et al. [7] employed UAV imagery combined with an 
improved YOLOv11 model to achieve automatic recognition of cracks and other defects. Qi et al. [8] 
proposed a UAV-based crack detection framework integrating an improved YOLOv11 detection 
model and a SegFormer segmentation model, achieving high-precision crack identification. Kao et al. 
[9] combined UAV image acquisition with YOLOv4 detection, threshold segmentation, and edge 
detection to realize crack extraction and width quantification. Research shows that integrating UAV 
data collection with deep learning methods is a key area of development for intelligent bridge crack 
detection, offering significant potential to improve detection efficiency, recognition accuracy, and 
engineering applicability. However, such research has primarily focused on the detection of cracks 
of a general scale and under close-range imaging conditions. 
Compared with cracks of general scale, 0.2 mm micro-cracks impose higher requirements on image 
resolution, shooting distance, and imaging quality. However, existing research has paid relatively 
limited attention to the detection of such fine cracks. Li et al. [10] pointed out that UAV data acquisition 
efficiency is closely related to imaging resolution, flight height, and image overlap rate. Shorter 
shooting distances result in smaller coverage per image, requiring more waypoints and images, which 
increases flight time and data processing costs. 
Close-range acquisition captures clearer crack details but is less efficient. In contrast, increasing the 
shooting distance improves efficiency but may reduce data quality due to blurred details, scale 
distortion, or background noise, which can affect detection accuracy and the generalization of 
intelligent models. Therefore, how to construct a high-quality data acquisition strategy for 0.2 mm 
crack detection under the premise of ensuring flight safety and inspection efficiency has become a 
key technical issue in UAV-based bridge crack detection research. 
Based on the above, this study provides a preliminary engineering-oriented UAV data acquisition 
strategy under controlled experimental conditions for detecting 0.2 mm bridge cracks. Starting from 
the relationship between imaging resolution and spatial scale, the effects of camera parameters, 
shooting distance, and illumination conditions on crack detectability are systematically analyzed. An 
engineering-focused data acquisition scheme is proposed to meet micro-crack detection requirements. 
This approach provides reliable data and a foundation for future crack recognition algorithms and 
engineering applications. 

 
2 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

## PDF Page 003

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

2. Experimental Setup  

2.1 Experimental Overview 

In this experiment, a damaged bridge girder was selected as the research object. The surface cracks 
of the girder were manually measured and calibrated using a crack width comparator. Considering 
that certain errors may exist when comparing fine cracks using the comparator, typical cracks with 
widths of 0.2 mm and 0.15 mm were selected as the research targets. UAV-based image acquisition 
experiments were conducted under multiple shooting distances to analyze the influence of different 
data acquisition conditions on the recognition performance of fine cracks. 
To systematically investigate the influence of imaging distance on the recognition performance of 0.2 
mm cracks, the UAV flight path was arranged directly in front of the girder along a direction 
perpendicular to the surface. Image acquisition started at a distance of 2.5 m from the girder surface. 
The UAV then gradually moved away from the girder at intervals of 0.5 m, and two crack images 
were captured at each distance until the maximum shooting distance reached 45 m. During data 
acquisition, the UAV gimbal posture, shooting angle, and flight height remained constant. This 
approach minimized the impact of posture variations on imaging quality and crack appearance, 
ensuring data comparability across different distances. Fig. 1 illustrates the experimental setup for 
data acquisition. 

(a) Experimental setup diagram
(b) Experimental site photos

Fig. 1. Experimental setup 

The data acquisition was conducted at 15:00 under clear weather conditions to obtain relatively stable 
natural illumination. Furthermore, to analyze the influence of illumination variation on the 
recognition performance of 0.2 mm cracks, data augmentation techniques involving brightness 
enhancement and brightness reduction were applied during the model training stage to construct 
training samples under simulated brightness variations. 
Considering the practical requirement of rapid screening in bridge inspection and the general 
applicability in engineering scenarios, YOLO11 [11] was selected as the target detection model in this 
study. YOLO11 is a recently proposed object detection model by Ultralytics, featuring both high 
detection efficiency and flexibility, and can be applied to both object detection and pixel-level 
semantic segmentation tasks. 
To address the limitation of shooting distance in UAV-based crack detection, this study introduces 
the maximum recognizable imaging distance as an engineering-oriented evaluation metric. It is 
defined as the farthest distance at which cracks with widths of approximately 0.2 mm can still be 
reliably recognized under given imaging conditions and model settings. By analyzing the change 
trend of crack identification performance under different shooting distance conditions, the range of 
UAV data collection that meets the requirements of crack detection specifications can be clarified to 
provide a basis for the formulation of flight plans in actual engineering detection tasks. 
To further clarify the relationship between crack recognition performance and imaging parameters, 
ground sampling distance (GSD) is introduced as an evaluation indicator. GSD represents the actual 
physical size corresponding to one pixel and directly affects the pixel-level representation of fine 
cracks. Based on camera parameters, including focal length, sensor size, and image resolution, the 
GSD at different shooting distances is calculated and compared with crack recognition results, 
thereby establishing a quantitative relationship among crack width, imaging resolution, and maximum 
recognizable imaging distance Fig. 2 shows the principle of GSD calculation, and the corresponding 
formula (1) is given. In the formula, D represents the distance between the UAV camera and the target 

 
3 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

## PDF Page 004

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

component, f denotes the focal length, Sw represents the actual sensor width, and Rw denotes the 
horizontal image resolution. 

 

Fig. 2. GSD Calculation Principle Diagram 

D S
GSD
f
R




 
w

 
(1) 

w

Under known camera parameters, the maximum recognizable distance for cracks with widths of 0.2 
mm and above can be inversely estimated based on GSD, thereby improving UAV data acquisition 
efficiency while ensuring that cracks are not missed. 

2.2 Data acquisition equipment  

In this study, a DJI Matrice 4T UAV was used as the data acquisition platform. Fig. 3 shows the UAV, 
and Table 1 presents its technical specifications. The UAV is equipped with a visible-light imaging 
system with a true focal length of 40 mm and a sensor size of 8.29 mm × 6.23 mm, enabling the 
acquisition of high spatial resolution images of structural surfaces under medium- to long-distance 
conditions. The camera supports multiple imaging resolutions. A resolution of 4096 × 3072 was 
adopted in this experiment to meet the imaging accuracy requirements for fine cracks at various 
shooting distances. 

 

Fig. 3. DJI Matrice 4T UAV 

During image acquisition, key parameters such as focal length, image resolution, and exposure were 
kept constant. The three-axis stabilized gimbal effectively suppressed the influence of flight posture 
variations on imaging quality. By combining a long focal length lens with high-resolution imaging, 
the necessary imaging conditions were ensured for the identification and analysis of 0.2 mm micro-
cracks at different shooting distances. 

Table 1. Equipment parameters 

Item
Parameter
Maximum Effective Pixels of Camera
48 Megapixels
Experimental Image Resolution
4096×3072
Shutter Speed
2 s to 1/8000 s

Gimbal Stabilization System 
Three-axis mechanical gimbal (pitch, roll, 

yaw)

Hovering Accuracy 
Vertical: ±0.1 m 
Horizontal: ±0.1 m

RTK Positioning Accuracy 
Horizontal: 1 cm + 1 ppm 

Vertical: 1.5 cm + 1 ppm

 
4 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

[EXTRACTION_LIMITATION: physical PDF page 004: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 1

| Item | Parameter |
| --- | --- |
| Maximum Effective Pixels of Camera<br>Experimental Image Resolution<br>Shutter Speed | 48 Megapixels<br>4096×3072<br>2 s to 1/8000 s |
| Gimbal Stabilization System | Three-axis mechanical gimbal (pitch, roll,<br>yaw) |
| Hovering Accuracy | Vertical: ±0.1 m<br>Horizontal: ±0.1 m |
| RTK Positioning Accuracy | Horizontal: 1 cm + 1 ppm<br>Vertical: 1.5 cm + 1 ppm |

## PDF Page 005

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

2.3 Evaluation metrics 

2.3.1 Recall 

In bridge inspection, missed crack detection may affect structural safety assessment. Therefore, recall 
is used in this study to evaluate the crack detection capability of the model. A higher recall indicates 
a lower risk of missed detection. In the following experiments, recall is mainly used to assess the 
recognizability of 0.2 mm cracks under different illumination conditions and shooting distances. The 
calculation is given as follows: 

 
Recall
TP
TP
FN



 
(2) 

TP (True Positive) is the count of crack pixels the model correctly identifies. FN (False Negative) is 
the count of crack pixels present in the ground truth but missed by the model. 
2.3.2 Mean Intersection over Union 

To evaluate the spatial accuracy of crack segmentation results, mIoU is adopted as a supplementary 
metric. This metric reflects the spatial accuracy and continuity of crack segmentation results by 
measuring the overlap between the model-predicted and manually annotated ground-truth areas. In 
this study, mIoU is used to assess the model’s ability to preserve crack morphology under different 
data acquisition conditions. The IoU is defined as follows: 





 
o
P
G
I U
P
G

 
(3) 

where P denotes the set of predicted crack pixels and G denotes the set of ground truth crack pixels. 
The mIoU is calculated as: 

1
N

i
i
mIoU
IoU
N



 
(4) 

 

1

where N represents the number of images and IoUi denotes the IoU value of the i-th image. 

2.4 Dataset preparation and model training  

2.4.1 Dataset preparation 

Using the 280 bridge surface images collected, this paper employs the open-source image annotation 
tool LabelMe to accurately annotate cracks within them, ensuring the annotations accurately reflect 
the spatial distribution and morphological characteristics of the cracks. The dataset was then divided 
into training, validation, and test sets at a ratio of 8:1:1. Fig. 4 is a schematic diagram of some of the 
collected data. 

Fig. 4. Data collection diagram 

2.4.2 Model training 

In this study, YOLO11l-seg was adopted as the crack segmentation model and initialized with COCO-
seg pre-trained weights. The model was trained for the segmentation task with an input size of 1536 
× 1536, a batch size of 2, and 300 epochs. The early stopping patience was set to 30. AdamW was 
used as the optimizer, with an initial learning rate of 0.0005, a final learning rate decay factor of 0.01, 
a momentum of 0.937, and a weight decay of 0.05. A 3-epoch warm-up strategy was applied to 

 
5 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

[EXTRACTION_LIMITATION: physical PDF page 005: 0 replacement/control and 8 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 006

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

improve early training stability, and the IoU threshold was set to 0.7. Validation was performed during 
training, and results were saved for later analysis. 

3. Experimental Results Analysis  

3.1 Influence of illumination on model recognition performance 

In the model training stage, this paper takes the original collected image as the reference sample. By 
enhancing and weakening the brightness of the image, a set of training samples under different 
lighting conditions is constructed to simulate the complex imaging environment of strong light 
irradiation, local shadows, overall darkness and uneven brightness that may occur during bridge 
inspection. Fig. 5 shows the training samples under different brightness levels. 

(a) Baseline diagram 
(b) Simulated strong light 

conditions
(c) Simulated dark conditions 

Fig. 5. Training samples under different brightness levels 

The YOLO11 model was trained on datasets under different illumination conditions, and the resulting 
models were evaluated on corresponding crack test sets. Fig. 6 shows that under different lighting 
conditions, the recall remains above 0.80 and the mIoU remains above 0.65. 
Under the simulated brightness variations considered in this study, illumination had a limited impact 
on recognition performance. Overall, the model demonstrates good stability and robustness. 

 

Fig. 6. Changes in model recognition metrics under different brightness levels 

3.2 Analysis of recognizable distance for 0.2 mm cracks 

To evaluate the recognition capability of the trained model for 0.2 mm cracks, a test dataset was 
constructed using crack images collected at different distances. Fig. 7 is a partial schematic diagram 
of the 0.2 mm wide crack test set. This dataset was used to determine the maximum shooting distance 
at which the model can reliably recognize 0.2 mm cracks. 

 
6 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

## PDF Page 007

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

Fig. 7. Schematic diagram of a 0.2 mm wide crack test set 

The trained model was applied to this dataset, which contained crack images captured at distances 
ranging from 2.5 m to 45 m. Since each image contained only one target crack, recall was calculated 
at the image level. Specifically, an image was regarded as a true positive if the target crack was 
successfully detected and as a false negative if the crack was missed. The recall at each distance was 
then obtained by averaging the image-level detection results. 
As shown in Fig. 8, when the shooting distance does not exceed 25.5 m, the model is able to detect 
0.2 mm cracks. For images captured beyond 25.5 m, the mIoU drops below 0.5, and when the distance 
exceeds 30 m, the mIoU approaches zero. 

 

Fig. 8. Recall rate and mIoU value of 0.2 mm crack identification at different distances 

Fig. 9 further shows that the model can stably recognize and segment 0.2 mm cracks within 25.5 m, 
while the performance degrades significantly beyond this distance. Therefore, the maximum 
recognizable distance for 0.2 mm cracks is determined to be 25.5 m. 

(a) 22 m
(b) 23 m
(c) 25.5 m
(d) 26 m
(e) 27 m

Fig. 9. Visual illustration of 0.2 mm crack identification 

3.3 Analysis of recognizable distance for full cracks 

In practical bridge inspection, crack widths are generally unknown in advance. Therefore, only 
evaluating 0.2 mm cracks is insufficient to fully reflect real-world performance. To better simulate 
actual inspection scenarios, the trained model was further applied to a complete crack dataset without 
width filtering. 
As shown in Fig. 10, when the shooting distance does not exceed 26 m, all cracks in the images can 
be stably detected by the model. When the distance exceeds 26 m, the detection performance begins 
to fluctuate and gradually deteriorates. Beyond 30.5 m, cracks can no longer be effectively recognized. 
Meanwhile, the mIoU remains above 0.6 within 26 m, indicating acceptable reliability. Visualization 
results (Fig. 11) show that cracks can still be clearly detected at distances of 20 m and 25 m. 

 
7 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

## PDF Page 008

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

 

Fig. 10. Recall rate and mIoU value of complete crack identification at different distances 

(a) 20 m
(b) 25 m
(c) 27 m

Fig. 11. Visualization of recognition results 

Overall, the YOLO11 model demonstrates stable recognition performance for full cracks within 25 
m. Therefore, 25 m is determined as the maximum recognizable distance for cracks with widths of 
0.2 mm and above. The corresponding GSD at this distance is approximately 1.29 mm/pixel. 

4. Conclusion  

This study systematically investigates the relationship between imaging distance and crack 
recognition capability for UAV-based detection of 0.2 mm micro-cracks in bridges. Based on multi-
distance crack image data collected using a DJI Matrice 4T UAV and a YOLO11 segmentation model, 
quantitative analysis was conducted under different acquisition conditions. 
The results show that under the simulated brightness variations, illumination had a limited impact on 
crack recognition performance, and the model maintains stable recall and segmentation accuracy 
under different lighting conditions. In contrast, shooting distance has a significant influence. When 
the shooting distance does not exceed 25.5 m, the model can reliably recognize 0.2 mm cracks. Under 
practical conditions without predefined crack width, the stable recognition distance for full cracks is 
approximately 25 m. The corresponding GSD is about 1.29 mm/pixel, revealing a quantitative 
relationship between crack detectability and imaging resolution. 
Based on these findings, it is demonstrated that, under known camera parameters, the maximum 
shooting distance satisfying specific crack width detection requirements can be inversely determined. 
This provides a basis for UAV flight planning and data acquisition parameter configuration, achieving 
a balance between inspection efficiency and detection accuracy, and offering practical engineering 
value. 
Future research will further validate and refine these findings on different bridge surfaces, crack 
morphologies, lighting conditions, and UAV poses, thereby enhancing the generality and robustness 
of the proposed acquisition strategy. 

 
8 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```

## PDF Page 009

```text
EWSHM 2026 
12th European Workshop on Structural Health Monitoring  
________________________________________________________________________________ 
 

References  

[1] 
REN J, ZHAO G, MA Y, et al. Automatic pavement crack detection fusing attention mechanism [J]. 
Electronics, 2022, 11(21): 3622. 
[2] 
FENG G, JIN Z, ZHU D, et al. Corrosion propagation of steel reinforcement in pre-cracked mortar 
attacked by seawater using wire beam electrode [J]. Corrosion Science, 2022, 208: 110655. 
[3] 
CCCC HIGHWAY CONSULTANTS CO. L. Specifications for Design of Highway Reinforced 
Concrete and Prestressed Concrete Bridge and Culverts: JTG 3362-2018 [S]. Beijing: China Communications 
Press, 2018.  
[4] 
CUI M, YAN Y, FENG D, et al. A bridge crack detection and localization approach for unmanned 
aerial systems using adapted YOLOX and UWB sensors [J]. Structural Control and Health Monitoring, 2025, 
2025(1): 3621939. 
[5] 
CHEN Y, LI H, ZHU H, et al. Concrete Bridge Crack Detection Using Unmanned Aerial Vehicles and 
Image Segmentation [J]. Infrastructures, 2025, 10(7): 161. 
[6] 
NA Y-H, KIM D-K. Deep Learning Strategy for UAV-Based Multi-Class Damage Detection on 
Railway Bridges Using U-Net with Different Loss Functions [J]. Applied Sciences, 2025, 15(15): 8719. 
[7] 
NI J, JI Q, ZHAO Y, et al. An improved cross-dimensional collaborative bridge defect detection model 
based on UAV images [J]. Measurement Science and Technology, 2025, 36(10): 105007. 
[8] 
Qi Y, Lin P, Yang G, et al. Crack detection and 3D visualization of crack distribution for UAV-based 
bridge inspection using efficient approaches[C]//Structures. Elsevier, 2025, 78: 109075. 
[9] 
KAO S-P, CHANG Y-C, WANG F-L. Combining the YOLOv4 deep learning model with UAV 
imagery processing technology in the extraction and quantization of cracks in bridges [J]. Sensors, 2023, 23(5): 
2572. 
[10] 
LI H, LIN B, ZHU H. UAV Photogrammetry with Low Image Overlap for Panoramic Imaging and 
River Morphology Monitoring [J]. Journal of Geovisualization and Spatial Analysis, 2025, 9(2): 34. 
[11] 
Khanam R, Hussain M. Yolov11: An overview of the key architectural enhancements [J]. arXiv 
preprint arXiv:2410.17725, 2024. 
 

 
9 
Media and Publishing Partner 
This work is licensed under CC BY 4.0 
```
