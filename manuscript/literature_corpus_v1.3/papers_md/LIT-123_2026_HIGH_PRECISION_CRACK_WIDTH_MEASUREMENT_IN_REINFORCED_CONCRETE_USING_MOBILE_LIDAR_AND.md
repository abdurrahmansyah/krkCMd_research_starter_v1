---
paper_id: "LIT-123"
original_filename: "2026 HIGH-PRECISION CRACK WIDTH MEASUREMENT IN REINFORCED CONCRETE USING MOBILE LIDAR AND POINT CLOUD ANALYSIS.PDF"
original_relative_path: "papers/2026 HIGH-PRECISION CRACK WIDTH MEASUREMENT IN REINFORCED CONCRETE USING MOBILE LIDAR AND POINT CLOUD ANALYSIS.PDF"
original_pdf_sha256: "2155e21516f34c132c2a600d47d46c8fb6bf4ac5955ddd378b136fc2b8a876e6"
title: "HIGH-PRECISION CRACK WIDTH MEASUREMENT IN REINFORCED CONCRETE USING MOBILE LIDAR AND POINT CLOUD ANALYSIS"
authors: "Özbayrak, Ahmet"
year: 2026
journal_or_conference: "Konya Journal of Engineering Sciences"
doi: "10.36306/konjes.1842017"
pdf_page_count: 22
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
Konya Mühendislik Bilimleri Dergisi, c.14, s.3, 1961-1981, 2026 
Konya Journal of Engineering Sciences, v.14, n.3, 1961-1981, 2026 

ISSN: 2667-8055 (Electronic) 
DOI: 10.36306/konjes.1842017 

 
 

HIGH-PRECISION CRACK WIDTH MEASUREMENT IN REINFORCED CONCRETE 

USING MOBILE LIDAR AND POINT CLOUD ANALYSIS 

 

1,*Ahmet ÖZBAYRAK 
 
 

1Erciyes University, Engineering Faculty, Civil Engineering Department, Kayseri, Türkiye 

1ozbayrak@erciyes.edu.tr 
 
 
Highlights 
 

• 
Apple LiDAR scanners were evaluated for sub-mm crack width measurements. 

• 
SMT-based calibration yielded ±0.5 mm accuracy in concrete surface analysis. 

• 
Canvas and RealityScan showed the highest fidelity among mobile LiDAR apps. 

• 
Overdense scans caused crack overestimation due to clustering artifacts. 

• 
A hybrid approach with calibrated photos improved measurement validation. 

 
Graphical Abstract 

 

 

 

 
Figure Mobile LiDAR Point Cloud Analysis for Crack Width Measurement Validation 

*Corresponding Author: Ahmet ÖZBAYRAK, ozbayrak@erciyes.edu.tr 
```

## PDF Page 002

```text
Konya Mühendislik Bilimleri Dergisi, c.14, s.3, 1961-1981, 2026 
Konya Journal of Engineering Sciences, v.14, n.3, 1961-1981, 2026 

ISSN: 2667-8055 (Electronic) 
DOI: 10.36306/konjes.1842017 

 
 

HIGH-PRECISION CRACK WIDTH MEASUREMENT IN REINFORCED CONCRETE USING 

MOBILE LIDAR AND POINT CLOUD ANALYSIS 

 

1,*Ahmet ÖZBAYRAK 
 
 

1Erciyes University, Engineering Faculty, Civil Engineering Department, Kayseri, Türkiye  

1ozbayrak@erciyes.edu.tr 
 
(Received: 14.12.2025; Accepted in Revised Form: 20.03.2026) 

 
ABSTRACT: This study investigates the effectiveness of consumer-grade mobile LiDAR systems for 
measuring crack widths on a laboratory-tested reinforced concrete (RC) beam specimen. The observed 
cracks correspond to flexural surface cracks formed under vertical loading. A comprehensive workflow 
was developed, incorporating geometric calibration using spatial measurement targets (SMTs), 
photogrammetric validation, and comparative analysis across six mobile LiDAR applications. 
Calibration tests demonstrated that SMT-supported scans achieved sub-millimeter accuracy, with 
average deviations around ±0.50 mm, while unreferenced scans showed errors exceeding 1.5 mm. Crack 
width measurements performed in CloudCompare and AutoCAD showed strong agreement with 
reference visual measurements, confirming the suitability of LiDAR-derived point clouds for 
quantitative crack assessment. Comparative evaluation of mobile applications revealed that Canvas, 
RealityScan, and Scaniverse produced the most accurate and homogeneous point distributions, enabling 
reliable sub-millimeter measurements. In contrast, high-density outputs from PIX4Dcatch and Sitescape 
resulted in overestimated crack widths due to point clustering and surface layering effects. The results 
highlight the importance of geometric calibration, point cloud distribution quality, and scanning 
protocols in achieving accurate and repeatable crack width measurements. Overall, the proposed 
methodology demonstrates the potential of mobile LiDAR technology as a low-cost and practical tool for 
quantitative surface crack assessment in structural health monitoring applications. 
 
Keywords: Mobile LiDAR, Crack measurement, Point cloud, RANSAC, RC elements, Mobile scanning, 
CloudCompare. 

1. INTRODUCTION 

The structural health assessment of reinforced concrete (RC) elements remains critical in civil 
engineering, especially in post-earthquake evaluations and infrastructure condition monitoring. Surface-
level defects such as cracks, delaminations, and spalling serve as early indicators of deterioration and 
compromise in structural performance [1]. Conventionally, such inspections rely on visual observations, 
manual measurements, and photogrammetry-based documentation; however, these methods are often 
limited by subjectivity, time inefficiency, and inconsistent repeatability, particularly when dealing with 
fine-scale crack widths below 1 mm [2]. 

Recent advancements in mobile sensor technologies have led to the emergence of compact LiDAR 
systems integrated into consumer-grade devices such as tablets and smartphones. These smartphone-
based LiDAR sensors have gained considerable attention due to their accessibility, portability, and ease 
of deployment in diverse environments [3], [4]. The sensor emits structured light patterns based on the 
direct time-of-flight (dToF) principle and operates in the near-infrared spectrum, capturing depth 
information via a SPAD (Single-Photon Avalanche Diode) array. Although initially designed for 
augmented reality (AR) applications, the ability to generate real-time 3D point clouds has opened up 
new opportunities for structural inspection and damage mapping [5]. 

A growing body of literature has evaluated the performance of Apple LiDAR sensors in scanning 
various objects and environments, including architectural surfaces, cultural heritage artifacts, and 

*Corresponding Author: Ahmet ÖZBAYRAK, ozbayrak@erciyes.edu.tr 
```

## PDF Page 003

```text
1962 
 
A. Özbayrak 

infrastructure components. Luetzenburg et al. demonstrated that the sensor could generate accurate 
depth maps at close range (<1.5 m), though point density decreases significantly with distance, resulting 
in reduced resolution for objects farther than 3 m [4]. Similarly, Błaszczak-Bąk et al. reported that while 
the device was capable of capturing wall deformations and surface anomalies, it struggled with sub-
millimeter features unless combined with high-resolution visual imagery [6]. Scan-based evaluations of 
mobile LiDAR systems have confirmed that device positioning, lighting conditions, and surface 
reflectivity significantly affect scanning outcomes [7]. 

To enhance the accuracy and utility of mobile LiDAR data, various studies have proposed 
integrating visual camera images, applying calibration protocols, or incorporating SMTs during data 
acquisition [6]. In particular, the alignment of LiDAR point clouds with photogrammetric masks or 
annotated image frames has shown promise in identifying crack contours and measuring crack lengths 
and widths with acceptable engineering precision [8]. Furthermore, segmentation and classification 
techniques using deep learning models such as YOLOv5 have been employed to automatically detect 
crack patterns in 2D projections derived from point clouds, which are subsequently aligned with 3D 
spatial data for precise geometric interpretation [9]. In addition to 2D projection-based approaches, 
recent studies have also explored deep learning models that operate directly on 3D point clouds, such as 
PointNet++-based architectures, which enable semantic segmentation and feature extraction without 
requiring image projection [10]. 

Mobile applications built on Apple’s ARKit platform, such as Scaniverse, Polycam, SiteScape, and 
Canvas, offer user-friendly interfaces for capturing and processing 3D scans. However, studies show 
considerable variation in point cloud density, tracking stability, and geometric fidelity. For instance, 
Askar and Sternberg compared four mobile apps on the iPhone 13 Pro and found that SiteScape 
achieved the highest point density (~204,000 points/m²), whereas 3D Scanner App produced significantly 
sparser models [5]. Özbayrak also reported that apps like PIX4Dcatch and RealityScan tend to produce 
excessive noise or artifacts in structural scans, while Canvas consistently generated cleaner outputs 
suitable for crack mapping [11].  

Despite the growing availability of mobile LiDAR applications, their implementation in structural 
engineering, particularly for quantifying fine surface cracks in reinforced concrete, remains relatively 
limited. Most existing studies focus on general surface reconstruction or large-scale building geometry 
rather than precision crack diagnostics. Accordingly, there is a notable research gap in experimentally 
validating the measurement accuracy, calibration reliability, and overall robustness of mobile LiDAR 
tools when applied to engineering-scale surface assessments [6], [7], [9]. 

In addition to surface reconstruction studies, LiDAR-based sensing has also been explored in 
structural health monitoring (SHM) applications for deformation tracking, surface irregularity detection, 
and structural geometry documentation. Previous studies have demonstrated that laser scanning 
technologies can support damage assessment and condition monitoring by capturing geometric changes 
and surface defects at different scales [4], [6], [7], [9]. However, most of these studies focus on large-scale 
geometry acquisition or surface reconstruction rather than quantitative crack-width measurement at 
sub-millimeter resolution. Therefore, the use of consumer-grade mobile LiDAR systems for precise 
crack-width quantification in reinforced concrete elements remains relatively limited.  

This study addresses that gap by developing and validating a structured methodology for crack 
width measurement on reinforced concrete beam specimens using Apple LiDAR-equipped tablets. The 
proposed workflow integrates SMTs for scan calibration, utilizes multiple mobile LiDAR applications 
for data acquisition, and applies point cloud analysis via CloudCompare for geometric assessment. In 
addition, image geometry fusion is explored to enhance the visualization and quantification of surface 
cracks. By identifying the capabilities and limitations of consumer-grade mobile LiDAR sensors, this 
study presents a repeatable and low-cost protocol for sub-centimeter crack evaluation on RC surfaces. 

In the experimental program, the investigated specimen corresponds to a reinforced concrete beam 
tested under laboratory conditions with restrained end conditions providing near-fixed support 
behavior. The observed cracks represent flexural surface cracks formed under vertical loading, which are 

 
```

## PDF Page 004

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1963 
Using Mobile LiDAR and Point Cloud Analysis 

commonly encountered in reinforced concrete structural members subjected to bending in practice. The 
primary objective of this study is not to classify crack mechanisms or evaluate structural damage levels, 
but to assess the capability of mobile LiDAR-based systems to measure visible crack widths with 
geometric accuracy. Therefore, the focus is on quantitative crack-width measurement rather than on 
structural interpretation of crack behavior.  

In contrast to previous studies that primarily focused on surface reconstruction, visual crack 
detection, or large-scale geometric modeling, the present study specifically emphasizes quantitative 
measurement of crack width in reinforced concrete elements. The novelty of the proposed approach lies 
in integrating calibration-supported mobile LiDAR scanning, cross-platform validation, and point-
cloud-based geometric analysis to evaluate measurement accuracy under controlled conditions. 
Furthermore, the study provides a systematic comparison of multiple mobile LiDAR applications 
operating on the same structural specimen, demonstrating how point distribution characteristics 
influence crack width estimation. This combined experimental and analytical framework offers a 
practical contribution to the use of low-cost mobile sensing technologies for structural damage 
assessment.  

2. DATA PROCESSING AND ANALYSIS METHODS 

The raw point cloud data acquired from Apple LiDAR-equipped tablets must undergo proper 
processing to facilitate meaningful geometric interpretation and accurate structural assessment. The 
LiDAR scans are typically exported in standard formats such as PLY, LAS, or XYZ. In this study, PLY 
files that included both spatial coordinates and RGB color attributes were employed. CloudCompare, a 
widely used open-source platform for point cloud processing, served as the primary tool for visualizing, 
cleaning, segmenting, and analyzing the LiDAR data. Upon importing the PLY file into CloudCompare, 
the software prompts users to map the X, Y, and Z coordinates along with RGB values to the 
corresponding attributes (Figure 1). This step ensures the correct rendering of 3D geometry and surface 
textures, which is essential for crack detection tasks. 

 

 
Figure 1. The "PLY File Open" interface in CloudCompare manually defines column types when 

importing an RGB-colored *.ply point cloud file. 
 
Once imported, the point cloud is visualized within CloudCompare’s 3D workspace, enabling real-
time inspection of surface conditions and the identification of environmental noise (Figure 2-a). To 
isolate the structural component, namely the beam specimen, from non-structural elements such as soil 
or debris, the Edit > Segment tool was employed manually to extract the region of interest (Figure 2-b). 
This segmentation process significantly improves the quality and accuracy of subsequent analyses by 
eliminating irrelevant data points. 

 
```

## PDF Page 005

```text
1964 
 
A. Özbayrak 

The segmentation process was performed manually using a polygon-based selection approach in 
CloudCompare. The beam specimen was visually identified within the RGB-colored point cloud, which 
also contained surrounding soil and environmental noise. A polygonal boundary was drawn around the 
beam to isolate it from non-structural elements, and the selected region was extracted as a new dataset 
for subsequent analysis. 

In a second step, the thickness of the selected region was further reduced using cross-sectional 
slicing to remove residual points beneath the beam and eliminate background interference. This ensured 
that the analysis focused specifically on the upper surface plane of the specimen, where crack patterns 
were present. The two-stage segmentation strategy minimized the influence of surrounding objects and 
ground reflections, allowing geometric and scalar-field-based crack analyses to be conducted on the 
structural element alone. More detailed technical documentation of the point cloud processing workflow 
is provided in the project report referenced in [10].  
 

(a) 

(b) 
Figure 2. (a) RGB-colored point cloud of the concrete beam displayed in CloudCompare after importing 
the *.ply file, (b) Segmentation of the beam to isolate structural data and remove background noise using 

CloudCompare [11]. 
 

The resulting segmented point cloud provided a clean three-dimensional representation of the 
reinforced concrete beam, capturing detailed surface characteristics and potential deformation zones. 
This model served as the basis for generating cross-sectional slices to investigate crack propagation. 
Using the Segmentation > Cross Section tool, planar sections were extracted along the beam’s 
longitudinal axis, enabling two-dimensional projections and quantitative crack measurements. During 

 
```

## PDF Page 006

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1965 
Using Mobile LiDAR and Point Cloud Analysis 

this process, an adjustable box interface allowed precise control of slice position and thickness along the 
X, Y, and Z directions (Figure 3), enabling accurate assessment of crack width, depth, and orientation. 
CloudCompare’s capacity to combine RGB-based surface texture analysis with geometric modeling 
offers a robust framework for evaluating damage in reinforced concrete elements. The workflow 
established in this study, including segmentation, cross-sectioning, and visual inspection, provides a 
sound basis for subsequent dimensional comparisons and automated crack analysis. 
 

 
Figure 3. Cross-sectional slicing box aligned along the beam axis, with adjustable dimensions and 

orientation controls in CloudCompare [11]. 

2.1. Surface Plane-Based Deviation Analysis 

To evaluate surface irregularities and detect crack-related deformations, a plane fitting method was 
initially applied to the LiDAR point cloud data using the Fit > Plane tool in CloudCompare. This 
procedure produced a reference surface that approximated the overall geometry of the beam specimen 
(Figure 4). The green-colored area represents the fitted plane, while deviations from this surface were 
interpreted not only as indicators of surface disruptions such as cracks or delaminations but also as signs 
of geometric irregularities, including inward depressions or loss of surface flatness in the concrete. In 
particular, in the mid-span region of the beam, the surface exhibits a slight depression along the Z-axis, 
causing the point cloud to remain locally below the fitted reference plane. As a result, a broader 
deviation zone appears in this area, which may visually give the impression of increased point 
concentration, although it is primarily associated with local surface geometry. 
 

 
Figure 4. Point cloud after plane fitting, showing alignment of surface geometry and reference deviation 

zones [11]. 

 
```

## PDF Page 007

```text
1966 
 
A. Özbayrak 

Subsequently, a transformation matrix derived from the plane orientation, obtained using the 
RANSAC (Random Sample Consensus) algorithm, was applied to align the point cloud along the 
horizontal axis. This robust fitting method isolated the dominant planar surface by minimizing the 
influence of outliers and local irregularities. The resulting spatial alignment helped standardize the 
coordinate frame and enhance the interpretability of geometric deviations. To quantify surface 
deformation, a Cloud-to-Primitive distance analysis was performed using the fitted plane as the 
reference geometry. Figure 5-a illustrates the result of the RANSAC-based plane fitting and the 
subsequent distance measurement process, where color-coded deviations from the plane are visualized 
as a scalar field. As shown in Figure 5-b, warmer colors (e.g., red, yellow) denote greater deviations, 
while cooler tones (blue, green) represent areas closely aligned with the reference plane. 
 

(a) 

(b) 
Figure 5. (a) Visualization of point-to-plane distance calculation using Cloud/Primitive Distance tool in 

CloudCompare, (b) Color-coded distance map showing deviations from the fitted plane, highlighting 

surface irregularities [11]. 
 

Figure 5-a also depicts the fitted plane obtained using the RANSAC algorithm [12] which was 
employed to robustly exclude outlier points and detect the dominant planar surface. This method 
increased the robustness of the geometric fitting process by reducing the influence of noise, edge 
discontinuities, and irregular point distributions commonly present in raw mobile LiDAR data. The 
selected inlier threshold and iteration parameters were adjusted experimentally to ensure high planar 
conformity, especially in regions where structural flatness was assumed. The derived deviation field was 
then used to assess potential bulging, depression, or misalignment in structural surfaces, thereby 
contributing to the deformation assessment workflow. 

 
```

## PDF Page 008

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1967 
Using Mobile LiDAR and Point Cloud Analysis 

2.2. Color-Based Crack Detection via Scalar Field Filtering 

Following the surface-fitting and transformation procedures, color information embedded in the 
RGB point cloud was used to enhance crack visibility through scalar-field conversion and threshold-
based filtering. This method provides an efficient approach to isolating surface discontinuities without 
relying solely on geometric deviation from fitted planes. Initially, the RGB color data was transformed 
into a scalar field within CloudCompare using the Colors > Convert to Scalar Field function. This 
conversion assigned numerical values to each point’s color intensity, enabling quantitative filtering 
based on predefined thresholds. The scalar field was then filtered to retain only the points within a 
specified value range (for example, 160 to 250), which corresponded to darker regions typically 
associated with crack patterns. This process effectively excluded irrelevant surface data and visually 
emphasized areas of potential damage (Figure 6). 
 

 
Figure 6. Threshold-based visualization of potential surface cracks using scalar field filtering in 

CloudCompare [11]. 
 

Further refinement was achieved through value-based segmentation, where only the filtered regions 
within the targeted scalar range were rendered visible. This procedure facilitated the isolation of surface 
anomalies such as cracks or localized deformations, even on geometrically complex or curved elements 
(Figure 7). Notably, the method demonstrated greater robustness compared to direct geometric distance 
filtering, particularly in scenarios where the underlying surface exhibited curvature or tilt. Such 
geometric variations often obscure crack features in traditional plane-based analyses, whereas the scalar 
filtering approach maintained higher sensitivity to surface discontinuities regardless of baseline 
geometry. 
 

Figure 7. Filtered crack pattern visualization based on scalar value range (160–250) [11]. 

 
```

## PDF Page 009

```text
1968 
 
A. Özbayrak 

Overall, the scalar field filtering approach provided an intuitive yet precise means of identifying 
cracks in reinforced concrete specimens by exploiting color variations embedded in the original point 
cloud. When combined with high-resolution LiDAR scanning, this method offers a promising pathway 
toward semi-automated damage detection within structural health monitoring workflows. 

In summary, this study adopted a dual-strategy framework for the processing and analysis of 
LiDAR-derived point cloud data from reinforced concrete elements. The first strategy involved 
geometric evaluation through best-fit plane modeling and orientation-based transformations, while the 
second relied on intensity-based filtering via scalar field conversion of RGB data. Both techniques were 
implemented using CloudCompare software, with the scalar-based method proving more effective in 
isolating localized surface cracks, particularly under conditions of geometric complexity. Together, these 
approaches constitute a complementary methodology for sub-centimeter crack detection using 
consumer-grade mobile LiDAR technology. 

3. RESULTS 

This section presents the evaluation of point cloud data acquired using LiDAR-enabled mobile 
scanners, the analysis of crack width measurement results, and the comparative assessment of different 
application performances. The findings are structured in three stages: beginning with calibration 
analyses to assess measurement accuracy, followed by the validation of crack width estimations, and 
concluding with a comparative evaluation of various mobile LiDAR applications. 

3.1. LiDAR -Based Calibration Tests and Measurement Accuracy 

In this study, the reliability of point cloud data obtained using LiDAR-supported mobile devices 
was evaluated through systematic calibration tests. Three different models were developed for this 
purpose, and measurement accuracy and repeatability were assessed for each configuration using 
controlled reference geometries. 

In the first model, an A4 calibration panel embedded with specially arranged SMTs was used. The 
panel was fixed on a flat surface and scanned using the Scaniverse application. The resulting point cloud 
was analyzed in CloudCompare, where distances between the targets were measured and compared 
against physical scale measurements. The results indicated an average error of approximately –0.50 mm 
(about 1%), which demonstrated the potential for sub-millimeter measurement precision (Figure 8). 
 

(a) 
(b) 
Figure 8. (a) Analysis of an A4 calibration panel with SMT based on LiDAR-acquired point cloud data, 

(b) Photograph of the physical calibration panel used in Model 1 [11]. 
 

In the second model, reflective target papers were used instead of printed SMTs. The stronger laser 
return from reflective surfaces resulted in denser point clouds and clearer surface definition. However, 

 
```

## PDF Page 010

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1969 
Using Mobile LiDAR and Point Cloud Analysis 

the accuracy remained comparable to the SMT panel, again showing a deviation of about –0.50 mm, 
indicating that while reflectors improve point clarity, they do not significantly outperform SMT-based 
calibration in terms of accuracy (Figure 9). 
 

 
Figure 9. Point cloud analysis of the second model using reflective paper targets [11]. 

 
The third model involved freehand scanning of an unmarked surface without any targets. In this 
case, due to the absence of defined reference points, scaling and alignment in AutoCAD introduced 
higher uncertainty. Measurement deviations reached +1.40 to +1.75 mm, revealing that unassisted scans 
were insufficient for capturing fine-scale defects like narrow cracks (Figure 12). The point cloud also 
appeared more dispersed and less defined in this setup. 
 

Figure 10. Crack width measurement based on LiDAR scan and aligned photograph of Model 1 (scan 

supported by SMT, measured width: 0.60 mm) [11]. 

 
```

## PDF Page 011

```text
1970 
 
A. Özbayrak 

Figure 11. Crack width measurement based on LiDAR scan and aligned photograph of Model 2 (scan 

supported by reflective surface, measured width: 0.25 mm) [11]. 
 

Figure 12. Crack width measurement based on LiDAR scan and aligned photograph of Model 3 (free 

scan without measurement targets, measured width: 2.0 mm) [11]. 
 

Crack width measurements were also performed for each model using LiDAR scan data and 
matched photographs. The results yielded widths of 0.60 mm for Model 1 (SMT), 0.25 mm for Model 2 
(reflective target), and 2.00 mm for Model 3 (freehand scan) (Figures 10–12). These were compared 
against a manually measured reference width of 0.70 mm using a standard scale (Figure 13).  

The findings clearly demonstrated that accurate sub-millimeter crack measurement using mobile 
LiDAR requires proper calibration and scaling. SMT-based scans provided the most consistent results 
with the manual reference, while reflective surfaces offered moderate accuracy. In contrast, freehand 
scans without reference targets resulted in significant measurement errors, highlighting the critical role 

 
```

## PDF Page 012

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1971 
Using Mobile LiDAR and Point Cloud Analysis 

of external reference geometries for precision analysis. 

 

 
Figure 13. Reference photograph with standard ruler scale used for manual measurement (manually 

measured crack width: 0.7 mm) [11]. 

3.2. Evaluation of Crack Width Measurement Accuracy 

Accurate quantification of surface cracks is essential for structural diagnostics and health 
monitoring. In this study, crack width measurements were carried out using point cloud data obtained 
from LiDAR-equipped mobile devices. The data was processed in CloudCompare, and measurements 
were validated against both AutoCAD-based geometry and on-site photographs. 

As an initial step, general crack widths were measured using the "Point Picking" tool in 
CloudCompare. From the densest cracking region at mid-span, a sample measurement between two 
selected points revealed a width of approximately 1.39 mm (Figure 14). This digital measurement was 
cross-validated using a field photograph from the same location, which showed a crack opening of 
approximately 1.20 mm using a standard visual scale. The consistency between numerical 
measurements and visual references indicates that LiDAR-derived point clouds can effectively represent 
surface-level discontinuities. 

  

 
 

 
```

## PDF Page 013

```text
1972 
 
A. Özbayrak 

Figure 13. Reference photograph with standard ruler scale used for manual measurement (manually 

measured crack width: 0.7 mm) [11]. 

 
A more detailed comparative analysis was conducted on a selected crack segment using three 
independent platforms: (a) CloudCompare point cloud data, (b) a 2D representation exported to 
AutoCAD, and (c) a calibrated field photograph (Figure 15). The crack width measured in 
CloudCompare was 1.25 mm. The same region, analyzed in AutoCAD, yielded a similar width, while 
the calibrated field photograph returned a slightly smaller measurement of 0.9 mm. These results 
suggest a high level of consistency across digital platforms and visual inspections, highlighting the 
interoperability and accuracy of the LiDAR-based workflow. 

The point cloud was exported from CloudCompare in DXF format and imported into AutoCAD 
without rescaling, preserving the original measurement units. The field photograph was then scaled 
based on the point cloud geometry, allowing comparison within the same reference framework. 

To provide a quantitative validation of the proposed methodology, nine independent crack locations 
were evaluated by comparing LiDAR-based measurements with manual reference measurements 
obtained from calibrated field photographs. Table 1 summarizes the results. The analysis yielded a Mean 
Absolute Error (MAE) of 0.15 mm and a Root Mean Square Error (RMSE) of 0.21 mm across all test 
locations. Zero-error measurements were observed in two cases, while the maximum deviation was 0.45 
mm (Table 1). These results indicate that, under reflective-target-supported calibration conditions, the 
proposed mobile LiDAR workflow can achieve millimeter-level measurement reliability and consistent 
repeatability for structural crack assessment. 
 

 

(a) CloudCompare 
(b) AutoCAD 
(c) Photograph 
Figure 15. (a) Crack width measurement performed in CloudCompare; (b) measurement on the point 
cloud imported into AutoCAD in DXF format for the same region; (c) field observation photograph [11]. 

 
```

## PDF Page 014

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1973 
Using Mobile LiDAR and Point Cloud Analysis 

Further comparative evaluations were performed for three distinct regions along the beam 
specimen: the left end, mid-span, and right end. For each region, synchronized visuals were created, 
including point cloud data imported into AutoCAD, field photographs with crack width scales, and 
composite overlays of the two data types (Figure 16). Calibration was achieved by aligning known 
reference lengths (e.g., 0.010 m scale bars) across both data sources, ensuring measurement fidelity. 
 

 
 
Figure 16. Point clouds, scaled photographs, and overlaid visualizations corresponding to three regions 

of the beam specimen   

 
In the left-end region, a crack measured at 0.0102 m in AutoCAD closely matched the 0.010 m scale 
in the photograph. Similarly, in the right-end region, both the digital and visual measurements yielded 
approximately 0.0025 m. These results confirm a strong correlation between digital and photographic 
measurements in regions with planar surfaces and adequate calibration (Figure 17). 
 

(a) 
(b) 
Figure 17. Additional crack-width measurements from the mid-span region of the same reinforced 
concrete beam: (a) calibrated photograph and corresponding point cloud of the first crack segment, (b) 

calibrated photograph and corresponding point cloud of the second crack segment 

 
```

## PDF Page 015

```text
1974 
 
A. Özbayrak 

However, minor deviations were observed in the mid-span region. The central portion of the beam 
exhibited out-of-plane curvature, which introduced geometric distortion during the overlay process. 
This misalignment led to minor inconsistencies between visual and digital crack contours, despite using 
calibrated reference points. These deviations are attributed to geometric complexity rather than data 
error, suggesting the importance of surface regularity for precise registration. 
 

Table 1. Quantitative comparison between manual reference measurements and LiDAR-based crack 

width estimates 

Measurement Location 
Manual Measurement 

LiDAR Measurement 

Absolute Error 

(mm) 

(mm) 

(mm) 

Crack 1 (Fig.10) 
0.70 
0.60 
0.10 

Crack 2 (Fig.11) 
0.70 
0.25 
0.45 

Crack 3 (Fig.14) 
1.20 
1.39 
0.19 

Crack 4 (Fig.15) 
0.90 
1.25 
0.35 

Crack 5 (Fig.16–left) 
10.0 
10.2 
0.20 

Crack 6 (Fig.16–mid) 
0.90 
0.90 
0.00 

Crack 7 (Fig.16–right) 
2.50 
2.50 
0.00 

Crack 8 (Fig.17–a) 
0.30 
0.36 
0.06 

Crack 9 (Fig.17–b) 
1.00 
1.00 
0.00 

(Mean Absolute Error (MAE): 0.15 mm, Root Mean Square Error (RMSE): 0.21 mm) 

 
The evaluation further revealed that point density and scan angle play critical roles in measurement 
accuracy. Inconsistent scanning speed or oblique angles can lead to variable point distribution and 
insufficient data density in localized crack zones. Consequently, certain cracks lacked enough point 
coverage for reliable measurement. Field photo alignment also suffered in these cases. This finding 
indicates that localized, high-density scans may provide more consistent and stable crack-width 
estimation compared to full-structure scans. 

In conclusion, the comparative analysis of digital and visual measurements demonstrated that 
mobile LiDAR point clouds can reliably capture crack geometries when properly calibrated and surface 
aligned. The integration of photographic scale bars with high-resolution point clouds enhances both the 
qualitative and quantitative understanding of crack behavior in reinforced concrete elements. 

3.3. Comparative Evaluation of Different Mobile LiDAR Applications 

To assess the reliability and performance variability of mobile LiDAR-based crack detection, 
multiple scanning applications were tested on identical concrete specimens. The primary objective was 
to evaluate each application's capability to measure crack widths and to examine the quality of point 
cloud generation, particularly within crack regions. 

As illustrated in Figure 13, six mobile applications, Canvas, RealityScan, Scaniverse, Abound, 
PIX4Dcatch, and Sitescape, were employed to scan a reference crack with a known width of 
approximately 0.7 mm. The measurements obtained from these scans varied significantly. Canvas and 
RealityScan reported crack widths of 0.6 mm, closely matching the reference. Scaniverse also yielded a 
measurement of 0.6 mm. In contrast, Abound produced a 1.0 mm reading, while PIX4Dcatch and 
Sitescape overestimated the width at 1.4 mm and 2.3 mm, respectively. 

These discrepancies are not solely attributable to point cloud resolution. In fact, PIX4Dcatch and 
Sitescape produced denser point clouds than Canvas and RealityScan. However, their high-density 

 
```

### Detected grid for Table 1

| Measurement Location | Manual Measurement<br>(mm) | LiDAR Measurement<br>(mm) | Absolute Error<br>(mm) |
| --- | --- | --- | --- |
| Crack 1 (Fig.10) | 0.70 | 0.60 | 0.10 |
| Crack 2 (Fig.11) | 0.70 | 0.25 | 0.45 |
| Crack 3 (Fig.14) | 1.20 | 1.39 | 0.19 |
| Crack 4 (Fig.15) | 0.90 | 1.25 | 0.35 |
| Crack 5 (Fig.16–left) | 10.0 | 10.2 | 0.20 |
| Crack 6 (Fig.16–mid) | 0.90 | 0.90 | 0.00 |
| Crack 7 (Fig.16–right) | 2.50 | 2.50 | 0.00 |
| Crack 8 (Fig.17–a) | 0.30 | 0.36 | 0.06 |
| Crack 9 (Fig.17–b) | 1.00 | 1.00 | 0.00 |

## PDF Page 016

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1975 
Using Mobile LiDAR and Point Cloud Analysis 

scans resulted in excessive vertical layering and overlapping point clusters, which caused artificial 
thickening of the surface and led to crack width overestimation. This suggests that higher point density 
is not inherently advantageous unless the points are evenly distributed and properly aligned with the 
scanned surface. This behavior indicates that differences in internal point-merging and surface 
reconstruction processes may significantly influence geometric consistency. Applications that prioritize 
spatial coherence and surface-constrained point distribution tend to produce more reliable crack-width 
estimations than those generating dense but overlapping point sets. 

Canvas and RealityScan, despite using fewer points, demonstrated more effective spatial coherence 
and surface alignment. These applications generated smoother point clouds with balanced distributions, 
avoiding the clustering artifacts seen in other applications. In particular, Canvas exhibited a highly 
uniform, well-focused point distribution within the crack region, which helped maintain precision along 
the crack path. 

To quantify these observations, a scoring system was developed to rate each application's crack-
internal point density and homogeneity on a 10-point scale. As summarized in Table 2, Canvas scored 
10/10, followed by Abound (9/10), RealityScan (8/10), and Scaniverse (7/10). PIX4Dcatch and Sitescape, 
despite their dense point clouds, received low scores of 2/10 and 3/10, respectively, due to excessive 
clustering and poor geometric fidelity. 
 

Table 2. Comparison of crack width measurement results and intra-crack point distribution quality 

obtained using different mobile LiDAR applications [11]. 

Intra-Crack Point 

No 
Application 

Name 
LiDAR Scan Image 
Crack Width 

Density and 
Distribution 

1 
Abound 
1.00 mm 
9/10 

2 
Canvas 
0.60 mm 
10/10 

2/10 
(Overlapping 
layered structure – 

3 
PIX4Dcatch 
1.40 mm 

accuracy 
disadvantage) 

 
```

### Detected grid for Table 2

| No | Application<br>Name | LiDAR Scan Image | Crack Width | Intra-Crack Point<br>Density and<br>Distribution |
| --- | --- | --- | --- | --- |
| 1 | Abound |  | 1.00 mm | 9/10 |
| 2 | Canvas |  | 0.60 mm | 10/10 |
|  |  |  |  | 2/10 |
|  |  |  |  | (Overlapping |
| 3 | PIX4Dcatch |  | 1.40 mm | layered structure – |
|  |  |  |  | accuracy |
|  |  |  |  | disadvantage) |

## PDF Page 017

```text
1976 
 
A. Özbayrak 

4 
Realityscan 
0.60 mm 
8/10 

3/10 
(Overlapping 
layered structure – 

5 
Sitescape 
2.30 mm 

accuracy 
disadvantage) 

6 
Scaniverse 
0.60 mm 
7/10 

 

This analysis reveals that crack width accuracy is highly sensitive to the distribution quality of the 
point cloud and the software’s surface modeling algorithm, rather than merely the total number of 
points captured. Applications that combine adequate resolution with surface-aware point filtering and 
alignment protocols offer the most accurate and repeatable results for sub-millimeter-scale 
measurements. 

In conclusion, among the tested applications, Canvas emerged as the most reliable for fine-scale 
crack detection, balancing point density, geometric fidelity, and minimal post-processing artifacts. 
RealityScan, Abound, and Scaniverse followed closely in performance. On the other hand, PIX4Dcatch 
and Sitescape, while capable of generating large data sets, require further optimization for use in 
precision structural health monitoring. 

4. DISCUSSION 

The findings of this study demonstrate that mobile LiDAR technology embedded in devices can 
offer sub-millimeter accuracy in crack width measurement, provided that a structured calibration 
protocol is applied. Among the tested methods, SMT-based calibration yielded the most consistent 
results with minimal deviation. These findings align with the conclusions of Luetzenburg et al. [4], who 
emphasized that accurate geospatial alignment and reference-based scaling substantially reduce 
measurement drift in mobile scanning workflows. However, unlike Luetzenburg et al., who relied on 
ground control points (GCPs) and post-processing alignment in photogrammetry, the proposed method 
integrates calibration into the initial acquisition, streamlining the workflow and minimizing dependency 
on post-hoc correction. 

While Błaszczak-Bąk et al. [6] reported deviations exceeding 2 mm in smartphone LiDAR-based 
scanning under uncontrolled conditions, the SMT-calibrated model in this study consistently maintained 

 
```

## PDF Page 018

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1977 
Using Mobile LiDAR and Point Cloud Analysis 

errors within ±0.5 mm. This outcome reinforces the notion that device limitations can be mitigated 
through methodological rigor, especially in controlled scanning environments. 

From a structural damage assessment perspective, the achieved measurement accuracy (±0.50 mm) 
falls within the critical range defined in post-earthquake damage classification guidelines [13]. 
According to field-based damage identification frameworks, crack widths below approximately 0.5 mm 
are generally associated with minor damage levels, whereas wider cracks are related to more advanced 
damage states and potential structural deterioration. Therefore, the proposed method’s ability to detect 
cracks within the 0–1 mm range enables the identification of early-stage damage and supports 
preliminary classification of structural condition. This level of sensitivity is particularly important for 
rapid post-earthquake inspections, where distinguishing between fine cracks and more severe damage 
indicators plays a key role in decision-making and prioritization of detailed structural evaluation. 

The quantitative comparison between LiDAR-based measurements and manual reference values 
further supports the reliability of the proposed methodology. The calculated MAE (0.15 mm) and RMSE 
(0.21 mm) indicate that the error range remains within the typical crack-width variations encountered in 
structural assessment scenarios. These findings suggest that measurement accuracy is strongly 
influenced by calibration quality and point cloud coherence, rather than being determined solely by 
sensor hardware resolution. 

From a field implementation perspective, the use of dedicated scale references is a practical 
requirement for sub-millimeter crack-width quantification. Although automatic scaling based on fixed 
objects in the environment (e.g., known element dimensions or visible boundaries) may be considered as 
an alternative, its reliability at the sub-millimeter level can be limited. In practice, the edges and 
boundary regions of structural elements are rarely perfectly straight in point clouds, and local depth 
jitter becomes more pronounced at close range, which may introduce scaling bias. Moreover, identifying 
suitable reference objects and extracting stable dimensions within the point cloud can increase post-
processing time and operator effort. Therefore, in this study, low-cost reflective targets (SMTs) were 
preferred as a controlled and repeatable reference. It should also be noted that SMT panels were not 
used solely for global scaling purposes. Crack widths were primarily measured directly between point 
pairs within the point cloud. The main contribution of SMT-based calibration was to enhance depth 
consistency and point coherence by providing a stable reflective reference surface during scanning. This 
effect improved measurement stability and repeatability, particularly in sub-millimeter evaluations. 
Environment-based automatic scaling is considered a potential direction for future algorithmic 
development. 

Scanning strategy also plays a significant role in data quality. Variations in scanning angle, distance, 
and acquisition duration directly influence point density and geometric consistency. Gradual scanning 
around the crack region from multiple viewing directions helps capture crack edges, depth, and internal 
morphology more reliably. In contrast, single-direction scans may lead to insufficient point coverage 
along crack boundaries, affecting width estimation. In this study, scanning was performed slowly and 
from varying angles, followed by a near-perpendicular pass to the surface, to ensure stable spatial 
coverage and consistent point distribution. In addition, maintaining a close acquisition distance 
contributed to higher point density and improved geometric clarity. Similar observations regarding the 
influence of acquisition geometry on LiDAR accuracy have been reported in previous studies [14]. 

In addition to scanning angle and duration, the acquisition distance also plays a critical role in point 
cloud resolution and measurement precision. In this study, scans were typically performed at close 
range (approximately 0.5–1.2 m), where mobile LiDAR systems are known to provide higher point 
density and more stable geometric representation for fine crack detection. However, for structural 
elements located at greater distances, such as upper regions of columns, bridge piers, or industrial 
structures, the reduction in resolution may limit the detection of fine cracks. In such cases, closer 
localized scanning, hybrid acquisition strategies combining general and detailed scans, or the use of 
mobile platforms (e.g., aerial systems) to approach the surface can be considered as practical 
alternatives. These aspects represent potential extensions of the methodology for large-scale field 

 
```

## PDF Page 019

```text
1978 
 
A. Özbayrak 

applications. 

Although the proposed methodology demonstrated sub-millimeter accuracy under controlled 
laboratory conditions, detecting very fine capillary cracks (0.1–0.5 mm) remains challenging for current 
mobile LiDAR technology. Measurement reliability at this scale is highly sensitive to point density, 
surface roughness, and scanning geometry. In real reinforced concrete structures, surface texture 
variability caused by formwork marks, aggregate exposure, and workmanship imperfections may 
introduce additional geometric noise, making the distinction between micro-cracks and natural surface 
irregularities more difficult. These surface-related effects may also introduce small systematic deviations 
in crack-width estimation, particularly in the sub-millimeter range. Moreover, in practical field 
conditions, structural elements are often covered with plaster, paint, or other finishing layers. In such 
cases, the LiDAR system captures the outer surface geometry rather than the underlying concrete, which 
may limit the direct detection of cracks formed within the structural material. Therefore, the proposed 
method is most suitable for exposed concrete surfaces or for cases where cracks are visible through the 
finishing layer. For very fine cracks or coated surfaces, complementary visual inspection or image-based 
techniques may be required [15]. Despite these limitations, the method provides reliable measurement 
capability for visible surface cracks within the sub-millimeter to millimeter range, which corresponds to 
typical crack widths considered in structural assessment and post-earthquake damage evaluation. 

Another key outcome concerns the variability in point cloud quality across different applications. 
Although Sitescape and PIX4Dcatch produced denser point clouds, they suffered from vertical 
clustering and layering artifacts, which resulted in significant overestimation of crack widths (e.g., up to 
2.3 mm). This observation corroborates Askar and Sternberg’s [5] argument that high density does not 
guarantee precision unless point uniformity and alignment are maintained. The artificial layering 
observed in these applications appears to be primarily related to repeated scanning over the same 
surface region rather than sensor resolution alone. During data acquisition, multiple passes over 
identical areas may result in the accumulation of slightly misaligned point layers rather than a unified 
surface representation. The results of this study indicate that this effect could not be fully corrected 
through post-processing in CloudCompare, as the overlapping layers represent geometrically distinct 
measurements. Therefore, from a practical standpoint, a more effective strategy is to avoid excessive re-
scanning of the same surface and to maintain a controlled and consistent scan path. Ideally, mobile 
scanning applications should internally merge repeated surface observations through more robust 
alignment and fusion algorithms rather than stacking them as separate point layers. In addition, basic 
point-cloud cleaning steps such as outlier removal, noise filtering, and local density-based point 
reduction may help improve geometric clarity, although they cannot fully eliminate the layering effect 
once it is formed during acquisition.  

Moreover, the performance differences between applications highlight the critical influence of 
internal algorithms on geometric fidelity. Canvas, for example, maintained consistent spacing and 
coherent surface reconstruction, even with fewer points. These observations support the findings of 
Teppati Losè et al. [3], who reported that ARKit-based applications perform better when surface 
alignment and loop closure mechanisms are prioritized over sheer point volume. 

In practical terms, this study shows that mobile LiDAR systems should not be generalized based 
solely on hardware specifications; rather, the software architecture, point filtering logic, and calibration 
practices define their effective measurement capability. Additionally, the results of this study suggest 
that environmental and surface characteristics, such as curvature and reflectivity, impact data quality, a 
notion previously discussed in the context of close-range laser scanning by Luetzenburg et al. [4]. 

Overall, integrating SMT panels, cross-platform validation, and comparative application testing 
provides a reproducible method for field engineers seeking reliable crack measurement with handheld 
LiDAR. Future works may explore dynamic SLAM-based corrections and sensor fusion with camera 
feeds to further improve real-time accuracy in uncontrolled environments. In addition, integrating IMU-
supported motion tracking may help reduce drift accumulation in long-span scans by improving spatial 
stability during acquisition. Such sensor-fusion approaches were not investigated in the present study 

 
```

## PDF Page 020

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1979 
Using Mobile LiDAR and Point Cloud Analysis 

and may be considered in future research for large-scale field applications. From a practical perspective, 
such a methodology may also support post-earthquake damage assessment workflows. Following major 
seismic events, a large number of reinforced concrete elements exhibit visible surface cracks that require 
rapid documentation and quantitative evaluation. In such scenarios, portable LiDAR-based scanning can 
provide a non-contact and repeatable means of recording crack widths, supporting digital archiving, 
condition assessment, and monitoring of damage progression over time. The proposed approach 
therefore offers potential not only for controlled laboratory studies but also for field-based inspections 
where fast, objective, and traceable crack measurements are needed. 

In addition to accuracy, the time efficiency of the proposed workflow is an important practical 
consideration. In this study, the typical duration from scanning to obtaining crack width measurements 
in CloudCompare was approximately 10–15 minutes per specimen, including data acquisition, transfer, 
segmentation, and measurement. The scanning itself required only a few minutes, while most of the 
processing time was associated with point cloud preparation and section-based measurement. 
Compared to traditional manual inspection methods, which require direct access to each crack location 
and repeated individual measurements, the proposed approach enables faster documentation and 
simultaneous digital recording of multiple cracks. This time advantage becomes particularly relevant in 
field applications, where rapid, repeatable, and well-documented condition assessments are required. 

5. CONCLUSIONS 

This study experimentally evaluated the performance of LiDAR-supported mobile devices in 
detecting and quantifying surface cracks in reinforced concrete elements. Through a structured analysis 
involving calibration, measurement validation, and comparative application testing, it was shown that: 

• 
Sub-millimeter crack measurements are achievable when proper reference geometries (such as 
SMT panels) are used. 
• 
The accuracy of crack width estimation is highly dependent on the quality of point distribution 
rather than point density. 
• 
Canvas and RealityScan provided the most reliable results in terms of point coherence and 
measurement fidelity. 
• 
Applications such as PIX4Dcatch and Sitescape produced higher-density data but were more 
prone to measurement errors due to clustering artifacts. 
• 
The combined use of LiDAR scans and calibrated photographs facilitated the interpretation of 
crack geometries and allowed cross-validation of the measurements. 
Overall, LiDAR-integrated mobile systems present a promising low-cost alternative for structural 
crack inspection, provided that careful attention is given to calibration, scanning strategy, and software 
selection. Nevertheless, some practical limitations were observed during field implementation: 

• 
Sensor performance may degrade in outdoor environments due to light reflections or material 
surface properties. 
• 
Long-span crack detection can suffer from drift accumulation in the absence of SLAM-based 
loop closure mechanisms. 
• 
None of the tested applications support real-time measurements or immediate feedback, 
requiring post-processing. 
• 
The use of calibration panels, although effective, introduces operational constraints in real-world 
field inspections. 
Future research may focus on integrating SLAM-based correction, deep learning-based crack 
segmentation, and real-time analytics to further enhance the precision and applicability of mobile 
LiDAR in structural health monitoring. 

Declaration of Ethical Standards 

The author declares that this manuscript is original and has not been published or submitted 

 
```

## PDF Page 021

```text
1980 
 
A. Özbayrak 

elsewhere. All ethical standards regarding authorship, citation, data reporting, and publication integrity 
have been followed. 

Credit Authorship Contribution Statement 

Author: Conceptualization, Methodology, Investigation, Formal analysis, Data curation, Software, 
Visualization, Writing – original draft, Writing – review & editing, Resources, Supervision, Project 
administration. 

Declaration of Competing Interest 

The author declares that there are no competing financial or personal interests that could have 
influenced the work reported in this paper. 

Funding / Acknowledgements 

This study was supported by the Scientific Research Projects Coordination Unit of Erciyes 
University under project number FAPD_2024_13963. The author sincerely thanks the Erciyes University 
BAP Unit for their financial and technical support. 

Data Availability 

The data that support the findings of this study are available from the corresponding author upon 
reasonable request. 
 
Use of Artificial Intelligence  
 

Generative artificial intelligence tools were used solely for language editing and readability 
improvement during manuscript preparation. No AI tools were used to generate scientific content, 
research data, interpretations, or analyses. The author remains fully responsible for the accuracy, 
originality, and integrity of the manuscript. 

REFERENCES 

[1] 
W. Z. Taffese and E. Sistonen, “Machine learning for durability and service-life assessment of 
reinforced concrete structures: Recent advances and future directions,” Autom. Constr., vol. 77, 
pp. 1–14, May 2017, doi: 10.1016/J.AUTCON.2017.01.016. 
[2] 
Q. ; Yuan et al., “A Review of Computer Vision-Based Crack Detection Methods in Civil 
Infrastructure: Progress and Challenges,” Remote Sensing 2024, Vol. 16, Page 2910, vol. 16, no. 16, 
p. 2910, Aug. 2024, doi: 10.3390/RS16162910. 
[3] 
L. Teppati Losè, A. Spreafico, F. Chiabrando, and F. Giulio Tonolo, “Apple LiDAR Sensor for 3D 
Surveying: Tests and Results in the Cultural Heritage Domain,” Remote Sensing 2022, Vol. 14, Page 
4157, vol. 14, no. 17, p. 4157, Aug. 2022, doi: 10.3390/RS14174157. 
[4] 
G. Luetzenburg, A. Kroon, and A. A. Bjørk, “Evaluation of the Apple iPhone 12 Pro LiDAR for an 
Application in Geosciences,” Sci. Rep., vol. 11, no. 1, p. 22221, Dec. 2021, doi: 10.1038/S41598-021-
01763-9. 
[5] 
C. Askar and H. Sternberg, “Use of Smartphone Lidar Technology for Low-Cost 3D Building 
Documentation with iPhone 13 Pro: A Comparative Analysis of Mobile Scanning Applications,” 
Geomatics 2023, Vol. 3, Pages 563-579, vol. 3, no. 4, pp. 563–579, Dec. 2023, doi: 
10.3390/GEOMATICS3040030. 

 
```

## PDF Page 022

```text
High-Precision Crack Width Measurement in Reinforced Concrete 
1981 
Using Mobile LiDAR and Point Cloud Analysis 

[6] 
W. Błaszczak-Bąk, C. Suchocki, T. Kozakiewicz, and J. Janicka, “Measurement methodology for 
surface defects inventory of building wall using smartphone with light detection and ranging 
sensor,” Measurement, vol. 219, p. 113286, Sep. 2023, doi: 10.1016/J.MEASUREMENT.2023.113286. 
[7] 
A. Murtiyoso, P. Grussenmeyer, T. Landes, and H. Macher, “First assessments into the use of 
commercial-grade solid state lidar for low cost heritage documentation,” International Archives of 
the Photogrammetry, Remote Sensing and Spatial Information Sciences - ISPRS Archives, vol. 43, no. B2-
2021, pp. 599–604, Jun. 2021, doi: 10.5194/ISPRS-ARCHIVES-XLIII-B2-2021-599-2021. 
[8] 
C. Tello-Gil, S. Jabari, L. Waugh, M. Masry, and J. McGinn, “Crack detection and dimensional 
assessment using smartphone sensors and deep learning,” Canadian Journal of Civil Engineering, 
Nov. 2024, doi: 10.1139/CJCE-2023-0570. 
[9] 
Q. Dong, S. Wang, X. Chen, W. Jiang, R. Li, and X. Gu, “Pavement crack detection based on point 
cloud data and data fusion,” Philosophical Transactions of the Royal Society A, vol. 381, no. 2254, 
Sep. 2023, doi: 10.1098/RSTA.2022.0165. 
[10] 
G. Wang, L. Wang, S. Wu, S. Zu, and B. Song, “Semantic Segmentation of Transmission Corridor 
3D Point Clouds Based on CA-PointNet++,” Electronics 2023, Vol. 12, vol. 12, no. 13, Jun. 2023, doi: 
10.3390/electronics12132829. 
[11] 
A. Özbayrak, “Determination of Damage Geometry and Crack Propagation in Reinforced 
Concrete Elements Using a Lidar Sensor,” Erciyes University-Supported Research Project 
(FAPD_2024_13963), pp. 0–42, Jun. 2025, doi: 10.48623/aperta.286104. 
[12] 
M. A. Fischler and R. C. Bolles, “Random sample consensus,” Commun. ACM, vol. 24, no. 6, pp. 
381–395, Jun. 1981, doi: 10.1145/358669.358692. 
[13] 
P. Alper İLKİ, C. Demi̇r, M. Cömert, and İ. Ömer Faruk HALICI, “Betonarme ve Yığma Binalarda 
Deprem Kaynaklı Hasarlar ve Hasar Tespiti”, Accessed: Feb. 13, 2026. [Online]. Available: 
https://deprem.afad.gov.tr/downloadDocument?id=1822 
[14] 
M. Oytun and G. Atasoy, “Effect of Terrestrial Laser Scanning (TLS) parameters on the accuracy 
of crack measurement in building materials,” Autom. Constr., vol. 144, p. 104590, Dec. 2022, doi: 
10.1016/j.autcon.2022.104590. 
[15] 
M. Yilmaz, G. Dogan, M. H. Arslan, and A. Ilki, “Categorization of Post-Earthquake Damages in 
RC Structural Elements with Deep Learning Approach,” Journal of Earthquake Engineering, vol. 28, 
no. 9, pp. 2620–2651, Jul. 2024, doi: 10.1080/13632469.2024.2302033. 
  
 
 
 
 

 
```
