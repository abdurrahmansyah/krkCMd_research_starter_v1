---
paper_id: "LIT-047"
original_filename: "2023 Vision-based measurement method with segmentation for concrete tunnel crack inspection.pdf"
original_relative_path: "papers/2023 Vision-based measurement method with segmentation for concrete tunnel crack inspection.pdf"
original_pdf_sha256: "4aa053e2e6991d23a22f373f6590b89298ca5f835f05c6342d393a73bde746ee"
title: "Expanding Underground - Knowledge and Passion to Make a Positive Impact on the World; First Edition"
authors: "Georgios Anagnostou"
year: 2023
journal_or_conference: "Expanding Underground (conference proceedings)"
doi: null
pdf_page_count: 9
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Expanding Underground. Knowledge and Passion to Make a Positive Impact  

on the World – Anagnostou, Benardos & Marinos (Eds) 

© 2023 The Author(s), ISBN 978-1-003-34803-0 
Open Access: www.taylorfrancis.com, CC BY-NC-ND 4.0 license

Vision-based measurement method with segmentation for concrete 
tunnel crack inspection

J. Kim, J. Park & G.C. Cho
Department of Civil and Environmental Engineering, Korea Advanced Institute of Science and Technology 
(KAIST), Daejeon, Republic of Korea

S. Shim
Department of Geotechnical Engineering Research, Korea Institute of Civil Engineering and Building Tech­
nology (KICT), Goyang, Republic of Korea

ABSTRACT: Many underground infrastructures have been built as technology has advanced, 
and today, after 30 years or more, they are in a state of deterioration, necessitating safety man­
agement. As the necessity is emphasized, many studies using computer vision are being con­
ducted to overcome problems such as the high cost and lack of objectivity of the conventional 
method that relies on manpower. Many studies are focused on deep learning-based crack detec­
tion, and research on crack quantification essential for inspection is still insufficient. In this 
study, a method to obtain the crack width of a concrete surface based on computer vision was 
proposed through a lab-scale experiment and compared with the previously studied method. 
Methods to increase applicability by overcoming the limitations of RGB-D cameras were add­
itionally presented and analyzed. The results of this study are expected to play a significant role 
in the future development of automated systems for concrete tunnel cracks.

1 INTRODUCTION

People’s interest in underground space expanded as industry and technology advanced. In par­
ticular, the necessity of active use of underground space has been emphasized in Korea due to its 
narrow land area and high population density (Shin, 2013). As a result, the underground space 
was utilized for a variety of geotechnical infrastructures, including utility tunnels, energy storage, 
and transportation tunnels. The constructed structures deteriorate with time due to environmen­
tal conditions and external events, and the process of deterioration is caused by a combination of 
numerous elements (Frangopol and Liu, 2007; Menendez et al., 2018). Understanding the degree 
of deterioration of structures is important both in the aspects of service and safety, thus safety 
management is conducted in accordance with standards in each country. In the case of Korea, 
safety management of tunnels and utility tunnels is carried out according to the detailed guide­
lines for the safety inspection and precise safety diagnosis (2017) prepared by the Korea Facilities 
Safety Corporation. Although there are differences in the types of inspection parameters depend­
ing on the degree of aging of the structure, it is basically determined whether the necessity of 
repair or reinforcement by detecting cracks, leaks, chemical deterioration, and the others. 
Among those parameters, cracks are an early indicator of a structure’s deterioration (Ren et al., 
2020), and information on the formation and progression of cracks must be monitored for the 
purposes of safety management. Methods for detecting cracks include ultrasonic inspection, 
crack measuring, visual inspection, etc. In particular, the crack width refers to the length meas­
ured in a direction perpendicular to the crack direction, and the length is determined using 

DOI: 10.1201/9781003348030-294

2446
```

## PDF Page 002

```text
measurement equipment such as a crack ruler and a crack microscope. As such, the measured 
values of cracks according to the guidelines are based on visual inspection, therefore the subject­
ivity of the inspector tends to reduce objectivity (Dang et al., 2022; Kim et al., 2021).

Numerous studies using image processing and deep learning technologies are being con­
ducted to address this issue. In order to replace the conventional method, research is required 
on two important technologies: crack detection and measurement in real-scale. First, in the 
case of crack detection, studies using methodologies such as image processing, machine learn­
ing, and deep learning have been undertaken (Li et al., 2019; Mohan and Poobal, 2018; Muna­
war et al., 2021). There are still some limitations that must be addressed, such as the inability 
to remove several noises or dependency on the characteristics of the dataset, but a significant 
number of cracks can be objectively detected. Also, it is necessary to derive quantitative infor­
mation such as crack width and length from the detected crack. It is hard to infer real-scale 
values from only 2D images due to the characteristics of image processing technologies. 
Therefore, in order to replace the conventional method, it is essential to study the measure­
ment method following crack detection. However, research on measurement accuracy is still 
insufficient (Jung et al., 2019), and the majority of studies have focused on pixel-level meas­
urement rather than real-scale measurement (Dang et al., 2022; Fan et al., 2022).

Therefore, in this study, a computer vision-based method for determining the crack width 
of a concrete surface that can be employed in a tunnel was provided and evaluated in terms of 
applicability and performance. The proposed measurement method was given to overcome 
the limitations of the RGB-D camera and to increase its usability, and it was compared and 
examined in terms of application and performance with the conventional approach.

2 MEASUREMENT METHODS

2.1  Measurement procedure based on segmentation

Computer vision-based crack measurement basically consists of four steps: image acquisition, 
crack detection, classification, and measurement (Figure 1). The obtained image is divided into 
crack and non-crack parts through a segmentation algorithm. When two or more cracks are 
detected in a single screen, they are classified so that the thickness of each can be obtained. The 
thickness of the classified crack is derived through image processing based on skeletonization.

Figure 1.  Schematic process for crack measurement.

In order to accurately obtain the measured values from crack detection results, two pro­
cesses are required. The first step is image distortion removal and conversion to a front image. 
The target wall is a three-dimensional space, however, obtained image for use in the measure­
ment method is two-dimensional. In this manner, the result of transforming a 3D space into 
a 2D image depends on the shooting angle and the degree of distortion of the camera. There­
fore, it is necessary to transform a three-dimensional space into a two-dimensional plane by 
minimizing distortion. The second step is the calculation of the pixel’s actual size. Since 
a digital image consists of an array of N by M pixels, it is difficult to obtain the horizontal 

2447
```

## PDF Page 003

```text
and vertical actual length of a single pixel from the image without any reference. Therefore, it 
is important to determine the size of a pixel using external factors addition.

2.2  Method for using Field of view (FOV)

One of the easiest conventional methods to utilize is the method using working distance. It is 
feasible to estimate the size of a pixel based on the FOV and shooting conditions of the 
camera. The camera presents an image with the same resolution regardless of the distance, 
and as the distance increases, the image contains a wider real-scale area. For example, if a 1m 
× 1m wall is captured from a specific distance using a camera with a resolution of 3,024 × 
3,024 pixels, the size of the area occupied by one pixel can be mathematically determined. The 
main assumption that must be absolutely adhered to in this method is that the image must be 
obtained from the exact front.

For this purpose, additional equipment such as a laser or ultrasonic rangefinder was utilized 
to enable measurement at the same distance, and crack detection was performed by acquiring 
an image inside the tunnel (Kim and Lee, 2018). In summary, the method for using FOV is to 
derive the actual size of one pixel using the relation between the working distance and reso­
lution and then multiplying the width in pixels obtained from the results of image processing 
to achieve the actual crack width.

2.3  Proposed measurement method

Regarding the spatial specificity of the tunnels, the method using the FOV has limitations. 
First, the method using FOV has strengths in terms of investigation speed and convenience of 
application. However, since the analysis is performed on the assumption that the photograph 
is taken from the front, there is a problem in that the measurement accuracy varies greatly 
depending on the shooting angle and the working distance. To address issues, it is required to 
develop a crack quantification method that is less affected by shooting conditions without 
installing additional instruments.

Therefore, in this study, a measurement method based on an RGB-D camera is presented. 
Intel® RealSense™ D435i (Figure 2), which provides RGB and depth images simultaneously, 
was used. The procedure for obtaining the crack width through this camera is shown in Figure 3.

Figure 2.  Intel® RealSense™ D435i.

The RGB image defines the location of the cracks, and the depth image serves to convert 
the 2D RGB image to 3D. Therefore, it is possible to measure the crack width in real scale by 
using these two images and transforming them into 3D coordinates. In specific, for crack 
quantification, a segmentation process for crack detection and a three-dimensional coordinate 
transformation process for calculating actual values of cracks should be performed. First, the 
detecting cracks process refers to the process of separating cracks and background areas using 
computer-vision (CV) based deep learning algorithms. Considering the morphological charac­
teristics of cracks, a segmentation algorithm suitable for the cracks can be used. Second, 

2448
```

## PDF Page 004

```text
Figure 3.  Crack quantification flowchart.

convert three-dimensional coordinate process means converting (u, v) coordinates from RGB 
image and (d) coordinate from depth image into three-dimensional (x, y, z) coordinates. The 
converted coordinates are defined as:

where cx, cy = camera principle point; fx, fy = camera focal length.

Those four types of parameters are camera intrinsic parameters. For the quantification of 
cracks, coordinate information of points other than cracks is not required, so a filtering pro­
cess is performed based on the segmentation result. Finally, all coordinates of the points cor­
responding to the crack part can be obtained, and the distance between the two points can be 
calculated through commercial software such as cloudcompare. Additionally, it is possible to 
derive the width, which is a crack evaluation factor, through image processing such as edge 
extraction, skeletonization.

However, given that the minimum width of a crack to be identified in a tunnel for condition 
evaluation is 0.1mm, the inadequate resolution of the equipment used in this study must be 
addressed. Therefore, in this study, we propose a method to improve measurement accuracy 
by increasing resolution to both the RGB image and the depth image. First, in the case of 
RGB images, it is essential to distinguish between the crack and the background. Figure 4 is 
a concrete crack image with a resolution of 256 �256 pixels, which was used for training 
deep-learning algorithm. As shown in Figure 4, most crack images have non-linear character­
istics, with the boundary between the crack and the background being difficult to define. 
Accurate crack measurement necessitates highly accurate crack detection. As a result, the 
SRGAN (Ledig et al., 2017), which helps to increase resolution with high quality, was applied 

2449
```

[EXTRACTION_LIMITATION: physical PDF page 004: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 005

```text
Figure 4.  Schematic RGB crack image in the concrete tunnel.

for non-linear interpolation. Through this, the boundary between the crack and the back­
ground was further accurately identified. On the other hand, in the case of the depth image, 
since the inspection target is a concrete wall, linear interpolation was applied to supplement 
the quantification method.

3 EXPERIMENTS

3.1  Experimental setup for training networks

To implement the measurement method proposed in this study, it is necessary to train the seg­
mentation algorithm and the SRGAN. DeepCrack (Liu et al., 2019), SDNET2018 (Maguire 
et al., 2018), Mendeley datasets (Özgenel, 2018), CSSC database (Yang et al., 2017), Eugen­
Muller dataset (Morgenthal and Hallermann, 2014), Volker dataset (Volker et al., 2015) 
includes a variety of concrete crack RGB images and labeled data. The presented dataset was 
used for training, and software such as ImageAnnotation was used for datasets lacking label 
data. Each algorithm was trained and verified with a handout-type training method using 
a total of 5,356 concrete RGB images and labeled images.

3.2  Experimental setup for validation

The RGB-D camera utilized in this study is a combination of an infrared and an RGB 
camera, and there is a difference in the resolution of the two outputs. The resolution of the 
RGB image is 1920 × 1080, and the resolution of the depth map derived through the infrared 
camera is 1280 × 720. For coordinate transformation, the size of the image was adjusted 
according to the depth map, and a method using the provided resolution was defined as 
a baseline.

The experiment was performed on the same crack by defining a total of three methods: 
Baseline, Method-1, and Method-2. Method-1 is a methodology to improve resolution by 
applying linear-interpolation to both RGB image and depth image based on the Baseline. In 
addition, the method of applying non-linear interpolation to the RGB image proposed in this 
study and applying linear-interpolation to the depth image was defined as Method-2.

4 RESULTS AND DISCUSSIONS

This study aimed to propose a measurement method with a low error rate by using an RGB- 
D camera. Since the quantification method includes a filtering procedure based on the crack 
detection result, the segmentation network used CGNet (Wu et al., 2019) to compare the per­
formance of each method. The segmentation accuracy of each method is shown in Table 1. 
The segmentation accuracy was evaluated using the indexes of pixel accuracy, mean accuracy, 
and mean intersection over union (IoU), and the crack IoU was additionally considered to 
determine the detection accuracy of the crack area. Through these results, it can be confirmed 

2450
```

## PDF Page 006

```text
that super-resolution is helpful in improving crack detection accuracy. And the results of 
applying each method to improve resolution on the equipment used in this study are shown in 
Figure 5. It can be confirmed that Method-2, which applied non-linear interpolation to RGB 
images and linear interpolation to depth images, generated more accurate results than the 
other two approaches.

Figure 5.  Crack segmentation results of each method.

Table 1. Crack segmentation accuracy of each method.

Method
Pixel accuracy
Mean accuracy
Mean IoU
Crack IoU

Baseline
98.259
91.394
84.295
70.405
Baseline+SR
98.574
92.757
86.732
74.953

Figure 6.  Point cloud result of the crack area.

Since the 3D coordinates for the crack area are derived based on the crack detection results, 
segmentation performance must be ensured preferentially. In the case of the Baseline, it can 
be seen that the detection performance for micro-cracks is poor. This is because there are not 
enough pixels allocated to the micro-cracks. By increasing the resolution, it can be solved by 
increasing the number of pixels allocated to small objects. However, if the resolution is 
enhanced using the linear-interpolation method, the interface between the crack and the back­
ground may be difficult to detect, resulting in crack overestimation or underestimation. There­
fore, for precise crack quantification, it is necessary to apply a crack detection process based 
on a non-linear interpolation method. The difference in the interpolation method of the RGB 
image ultimately causes the difference in the crack width as shown in Figure 6. In addition, 
through experiments, it was confirmed that the size of one pixel in the Baseline was 

2451
```

### Detected grid for Table 1

| Method | Pixel accuracy | Mean accuracy | Mean IoU | Crack IoU |
| --- | --- | --- | --- | --- |
| Baseline<br>Baseline+SR | 98.259<br>98.574 | 91.394<br>92.757 | 84.295<br>86.732 | 70.405<br>74.953 |

## PDF Page 007

```text
approximately 0.47 mm, whereas, in the case of methods using interpolation (Method-1, 
Method-2), the size of one pixel was reduced to about 0.24 mm. This leads to the effect of 
lowering measurement error when using this equipment.

To confirm the quantitative performance of each method, an experiment was conducted on 
a virtual crack with a known crack width. Specifically, the experiment was performed by 
defining two cases for the crack shape and crack width, respectively. The results of applying 
each method for a total of four crack cases are shown in Figure 7, and the crack widths 
derived when each method, including the FOV method, is applied are shown in Table 2. 

Figure 7.  Crack quantifying results (B: Baseline, M-1: Method-1, M-2: Method-2).

Table 2. Maximum crack width results.

Target crack width
0.5 mm
1 mm

Measurement Method
F
B
M-1
M-2
F
B
M-1
M-2
Case 1
Width [mm]
1.92
1.89
1.42
0.71
2.40
2.35
2.12
1.18
Case 2
Width [mm]
2.799
2.514
2.038
0.721
2.799
2.514
2.471
1.414

* F: FOV method, B: Baseline, M-1: Method-1, M-2: Method-2

The crack width in the input image is derived through the number of allocated pixels and the 
size of each pixel. The smaller the size of one pixel, the more the number of allocated pixels can 
be increased, which directly affects the accuracy of crack quantification. First, there is 
a difference in the size of one pixel depending on the method used for measurement. The size of 
one pixel in the method using FOV can be derived by considering the camera resolution and the 
working distance of 40 cm, and the size is 0.48 mm. This showed a value similar to the baseline 
in this experimental condition taken from the front, and when there is a change in the shooting 
angle, the error increases. In addition, since the difference between this and baseline is the 
method of deriving one-pixel size, the width is calculated by multiplying the number of pixels 
corresponding to the width by the size of one pixel based on the segmentation result of the base­
line. Next, baseline, method-1, and method-2 are methods of deriving a single pixel size using 
a depth map. There is a slight difference in the size of one pixel depending on the position, but 
on average, the size of one pixel of the baseline is 0.47 mm, and the one-pixel size of the other 
methods is approximately 0.24 mm. This difference in size of one pixel affects the measurement 
accuracy and margin of error, which is also related to the number of pixels assigned to the width.

Second, depending on the resolution of the input image used for segmentation, there is 
a difference in the number of pixels allocated to the width and the precision. Based on the 
same detection target, more pixels are assigned to the crack width in the high-resolution input 
image, which can also be confirmed through the baseline and method-1 width results. Both 
methods were overestimated compared to real cracks in terms of detection, but the margin of 
error was reduced in method-1 by the difference in assigned pixel size. In addition, the reso­
lution improvement using non-linear interpolation contributed to the improvement of segmen­
tation accuracy, which means that the number of pixels assigned to the width of the detection 

2452
```

### Detected grid for Table 2

| Target crack width |  | 0.5 mm |  |  | 1 mm |  |
| --- | --- | --- | --- | --- | --- | --- |
| Measurement Method | F | B M-1 | M-2 | F | B M-1 | M-2 |
| Case 1 Width [mm]<br>Case 2 Width [mm] | 1.92<br>2.799 | 1.89 1.42<br>2.514 2.038 | 0.71<br>0.721 | 2.40<br>2.799 | 2.35 2.12<br>2.514 2.471 | 1.18<br>1.414 |

## PDF Page 008

```text
target is derived more accurately. As such, it can be confirmed that the measurement method 
using depth map-based non-linear interpolation proposed in this study not only improves 
detection performance, but also reduces the measurement error range by increasing the 
number of assigned pixels for cracks.

5 CONCLUSIONS

Continuous safety management of various geotechnical infrastructures is essential for the 
long-term use of structures and the safety of users. To improve the objectivity of this work, 
not only computer vision-based crack detection but also an effective crack quantification 
approach must be researched. In this study, a method to obtain the crack width of a concrete 
surface based on computer vision that can be used in a tunnel is presented and reviewed in 
terms of performance and applicability. A method for decreasing measurement error by boost­
ing the resolution of the input image was proposed to overcome the limits of the utilized meas­
uring equipment and increase usability. Non-linear interpolation performed better at crack 
segmentation in RGB images, indicating the prospect of more precise measurements.

The method used in this study confirmed that the performance improved through visual 
comparison and comparative study of measured values through crack width. However, since 
comparison with the actual crack width is not performed, additional verification through 
quantitative performance comparison is required. Therefore, an experimental approach to the 
measurement accuracy and precision of the measuring method given in this work is required 
in future studies. Furthermore, the measurement accuracy shows a result dependent on the 
segmentation result. Therefore, in order to improve crack measuring accuracy, crack detection 
performance must be supplemented, and additional research on a strategy to further reduce 
the size of one pixel is required.

ACKNOWLEDGEMENT

This work is supported by “Ministry of the Interior and Safety” R&D program (20018374). 
And the first and third authors are supported by the Innovated Talent Education Program for 
Smart City from MOLIT

REFERENCES

Dang, L.M., Wang, H., Li, Y., Park, Y., Oh, C., Nguyen, T.N., Moon, H., 2022. Automatic tunnel 

lining crack evaluation and measurement using deep learning. Tunn. Undergr. Space Technol. 124, 
104472. https://doi.org/10.1016/j.tust.2022.104472
Fan, Z., Lin, H., Li, C., Su, J., Bruno, S., Loprencipe, G., 2022. Use of Parallel ResNet for 

High-Performance Pavement Crack Detection and Measurement. Sustainability 14, 1825. https://doi. 
org/10.3390/su14031825
Frangopol, D.M., Liu, M., 2007. Maintenance and management of civil infrastructure based on condi­

tion, safety, optimization, and life-cycle cost. Struct. Infrastruct. Eng. 3, 29–41. https://doi.org/ 
10.1080/15732470500253164
Jung, S.-Y., Lee, S.-K., Park, C.-I., Cho, S.-Y., Yu, J.-H., 2019. A Method for Detecting Concrete 

Cracks using Deep-Learning and Image Processing. J. Archit. Inst. Korea Struct. Constr. 35, 163–170. 
https://doi.org/10.5659/JAIK_SC.2019.35.11.163
Kim, I., Lee, C., 2018. Development of Video Shooting System and Technique Enabling Detection of 

Micro Cracks in the Tunnel Lining while Driving. J. Korean Soc. Hazard Mitig. 18, 217–229. https:// 
doi.org/10.9798/KOSHAM.2018.18.5.217
Kim, J., Shim, S., Cha, Y., Cho, G.-C., 2021. Lightweight pixel-wise segmentation for efficient concrete 

crack detection using hierarchical convolutional neural network. Smart Mater. Struct. 30, 045023. 
https://doi.org/10.1088/1361-665X/abea1e
Ledig, C., Theis, L., Huszar, F., Caballero, J., Cunningham, A., Acosta, A., Aitken, A., Tejani, A., 

Totz, J., Wang, Z., Shi, W., 2017. Photo-Realistic Single Image Super-Resolution Using a Generative 

2453
```

## PDF Page 009

```text
Adversarial Network. Presented at the Proceedings of the IEEE Conference on Computer Vision and 
Pattern Recognition, pp. 4681–4690.
Li, Q., Zou, Q., Liao, J., Yue, Y., Wang, S., 2019. Deep Learning with Spatial Constraint for Tunnel 

Crack Detection 393–400. https://doi.org/10.1061/9780784482438.050
Liu, Y., Yao, J., Lu, X., Xie, R., Li, L., 2019. DeepCrack: A deep hierarchical feature learning architec­

ture for crack segmentation. Neurocomputing 338, 139–153. https://doi.org/10.1016/j. 
neucom.2019.01.036
Maguire, M., Dorafshan, S., Thomas, R., 2018. SDNET2018: A concrete crack image dataset for 

machine learning applications. Browse Datasets. https://doi.org/10.15142/T3TD19
Menendez, E., Victores, J.G., Montero, R., Martínez, S., Balaguer, C., 2018. Tunnel structural inspection 

and assessment using an autonomous robotic system. Autom. Constr. 87, 117–126. https://doi.org/ 
10.1016/j.autcon.2017.12.001
Mohan, A., Poobal, S., 2018. Crack detection using image processing: A critical review and analysis. 

Alex. Eng. J. 57, 787–798. https://doi.org/10.1016/j.aej.2017.01.020
Morgenthal, G., Hallermann, N., 2014. Quality Assessment of Unmanned Aerial Vehicle (UAV) Based 

Visual Inspection of Structures. Adv. Struct. Eng. 17, 289–302. https://doi.org/10.1260/1369- 
4332.17.3.289
Munawar, H.S., Hammad, A.W.A., Haddad, A., Soares, C.A.P., Waller, S.T., 2021. Image-Based Crack 

Detection Methods: A Review. Infrastructures 6, 115. https://doi.org/10.3390/infrastructures6080115
Özgenel, Ç.F., 2018. Concrete Crack Images for Classification 1. https://doi.org/10.17632/5y9wdsg2zt.1
Ren, Y., Huang, J., Hong, Z., Lu, W., Yin, J., Zou, L., Shen, X., 2020. Image-based concrete crack detec­

tion in tunnels using deep fully convolutional networks. Constr. Build. Mater. 234, 117367. https://doi. 
org/10.1016/j.conbuildmat.2019.117367
Shin, H.-S., 2013. Underground Space Development and Strategy in Korea. Tunn. Undergr. Space 23, 

327–336. https://doi.org/10.7474/TUS.2013.23.5.327
Volker, A., Pahlavan, L., Blacquiere, G., 2015. Crack depth profiling using guided wave angle dependent 

reflectivity. AIP Conf. Proc. 1650, 785–791. https://doi.org/10.1063/1.4914681
Wu, T., Tang, S., Zhang, R., Zhang, Y., 2019. CGNet: A Light-weight Context Guided Network for 

Semantic Segmentation. https://doi.org/10.48550/arXiv.1811.08201
Yang, L., Li, B., Li, W., Zhaoming, L., Yang, G., Xiao, J., 2017. Deep Concrete Inspection Using 

Unmanned Aerial Vehicle Towards CSSC Database.

2454
```
