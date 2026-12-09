# PW08D — Targeted literature synthesis for publication v1.4

**Status:** editorial work in progress; not a systematic review or final bibliography. Source IDs are stable corpus IDs, not final citation numbers.

All 42 local additional candidates were screened against source-page text; this pass inspected the first page and identifiable conclusion passages where indicated. Three methodological online records were checked. Existing 29 references are carried conditionally. Publisher metadata, exact author lists, and all final citation-to-sentence links still require QA. No scientific execution or historical file changes.

## Selected additions and reserve decisions

### LIT-020 — SELECT
**Addressing the need for standardization of test methods for self-healing concrete: an inter-laboratory study on concrete with macrocapsules** (2020.0)
- Evidence: PDF pp. 1, 20
- Supported claim: Inter-laboratory testing of self-healing concrete identified variation in crack opening and test procedures.
- Boundary: Motivation for consistent measurement references; not an AI benchmark.
- DOI (candidate record): 10.1080/14686996.2020.1814117

### LIT-021 — SELECT
**Automated crack detection and measurement based on digital image correlation** (2020.0)
- Evidence: PDF pp. 1, 12
- Supported claim: Digital image correlation uses tensile strain fields for crack localization and displacement fields for crack width and slip.
- Boundary: Different measurement modality; no comparison of MAE.
- DOI (candidate record): 10.1016/j.conbuildmat.2020.119383

### LIT-022 — RESERVE
**Strategy for Crack Width Measurement of Multiple Crack Patterns in Civil Engineering Material Testing Using a Monocular Image Sequence Analysis** (2020.0)
- Evidence: PDF p. 1
- Supported claim: Monocular image sequences and displacement meshes enable measurement of multiple crack patterns.
- Boundary: Additional DIC-like context; redundant with LIT-021 for current story.
- DOI (candidate record): 10.1007/s41064-020-00103-2

### LIT-029 — SELECT
**A Crack Width Measurement Method of UAV Images Using High-Resolution Algorithms** (2023.0)
- Evidence: PDF pp. 1, 9
- Supported claim: UAV images acquired at a safe distance are super-resolved before binarization and pixel-to-physical width conversion.
- Boundary: Resolution problem; not evidence of our profile perturbation robustness.
- DOI (candidate record): 10.3390/su15010478

### LIT-031 — RESERVE
**Consideration of Crack Width Measurement of Reinforced Concrete Structures by Using Plural Deep Learning Models** (2022.0)
- Evidence: PDF p. 1
- Supported claim: Japanese study addresses image-based crack width measurement with multiple deep learning models.
- Boundary: Requires more detailed Japanese-language methods/results review.
- DOI (candidate record): 10.3130/aijt.28.673

### LIT-032 — RESERVE
**Intelligent Crack Detection and Quantification in the Concrete Bridge: A Deep Learning‐Assisted Image Processing Approach** (2022.0)
- Evidence: PDF pp. 1, 13
- Supported claim: The bridge method separates deep-learning crack detection from image-processing quantification.
- Boundary: Relevant but overlaps other selected stage-based methods.
- DOI (candidate record): 10.1155/2022/1813821

### LIT-033 — SELECT
**Machine learning based computational approach for crack width detection of self-healing concrete** (2022.0)
- Evidence: PDF p. 1
- Supported claim: GEP predicts post-healing width from fly ash, silica fume, limestone powder and initial width (619 literature-derived records).
- Boundary: Different regression target formulation and inputs; do not compare MAE. Metadata has incomplete author list.
- DOI (candidate record): 10.1016/j.cscm.2022.e01610

### LIT-034 — SELECT
**Novel visual crack width measurement based on backbone double-scale features for improved detection automation** (2023.0)
- Evidence: PDF pp. 1, 12
- Supported claim: A dam-crack method refines the backbone and defines width sampling from macro- and micro-scale backbone features.
- Boundary: Geometry and reference definition, not profile-only regression.
- DOI (candidate record): 10.1016/j.engstruct.2022.115158

### LIT-041 — SELECT
**Computer vision-based statistical crack quantification for concrete structures** (2023.0)
- Evidence: PDF pp. 1, 12
- Supported claim: Segmentation, branch separation and Euclidean distance transform support statistical crack-width quantification.
- Boundary: Its representative width intervals are not the same as our paired cluster-bootstrap intervals.
- DOI (candidate record): 10.1016/j.measurement.2023.112632

### LIT-042 — SELECT
**Concrete Crack Width Measurement Using a Laser Beam and Image Processing Algorithms** (2023.0)
- Evidence: PDF p. 1
- Supported claim: Projected laser geometry supports physical width conversion without attaching a scale to the surface.
- Boundary: Physical calibration is outside our pipeline.
- DOI (candidate record): 10.3390/app13084981

### LIT-043 — RESERVE
**Deep CNN-based concrete cracks identification and quantification using image processing techniques** (2023.0)
- Evidence: PDF p. 1
- Supported claim: VGG16 crack identification precedes image-processing quantification.
- Boundary: Redundant with stronger sources; detection accuracy is not width error.
- DOI (candidate record): 10.1007/s42107-022-00526-9

### LIT-045 — SELECT
**Semi-automatic 3D crack map generation and width evaluation for structural monitoring of reinforced concrete structures** (2023.0)
- Evidence: PDF pp. 1, 28
- Supported claim: Semi-automated 3D crack mapping and width evaluation encounter false negatives and positives on challenging bridge surfaces.
- Boundary: Actual inspection complexity; no direct robustness ranking.
- DOI (candidate record): 10.36680/j.itcon.2023.040

### LIT-048 — SELECT
**A Subpixel Concrete Crack Measurement Method Based on the Partial Area Effect** (2024.0)
- Evidence: PDF p. 1
- Supported claim: Partial-area-effect subpixel edge localization supports geometric width measurement along a centerline.
- Boundary: Subpixel geometry is a distinct formulation.
- DOI (candidate record): 10.3390/buildings14010151

### LIT-054 — RESERVE
**Concrete crack classification based on fourier image enhancement and convolutional neural network** (2024.0)
- Evidence: PDF p. 1
- Supported claim: Fourier enhancement and CNN improve classification in selected datasets.
- Boundary: Classification-only, not essential to width regression narrative.
- DOI (candidate record): 10.1007/s44290-024-00107-6

### LIT-055 — SELECT
**Crack width and crack spacing in reinforced and prestressed concrete elements: Data description and acquisition** (2024.0)
- Evidence: PDF p. 1
- Supported claim: A multi-program database compiles crack width and spacing measurements from 30 experimental programs.
- Boundary: Potential complementary data resource, not confirmed paired intensity profiles.
- DOI (candidate record): 10.1016/j.dib.2024.110305

### LIT-056 — SELECT
**Crack width and spacing measurement using deep learning and damage assessment for reinforced concrete non-structural wall** (2024.0)
- Evidence: PDF pp. 1, 16
- Supported claim: Non-structural RC wall analysis compares detection models and derives crack width and spacing for damage assessment.
- Boundary: Engineering use case; not the same input/target or protocol.
- DOI (candidate record): 10.1016/j.cscm.2024.e03779

### LIT-058 — SELECT
**Deep Learning for Concrete Crack Detection and Measurement** (2024.0)
- Evidence: PDF pp. 1, 14
- Supported claim: A three-stage classification, segmentation and laser-calibrated measurement approach reports width error separately from vision metrics.
- Boundary: Supports distinction between detection and measurement; not a comparable leaderboard.
- DOI (candidate record): 10.3390/metrology4010005

### LIT-067 — SELECT
**Utilizing pretrained convolutional neural networks for crack detection and geometric feature recognition in concrete surface images** (2024.0)
- Evidence: PDF pp. 1, 17
- Supported claim: Pretrained CNN feature extraction combined with regression estimates image-level crack area and average/maximum width.
- Boundary: Important direct ML-regression comparator; image features and target aggregation differ.
- DOI (candidate record): 10.1016/j.jobe.2024.111386

### LIT-068 — SELECT
**A deep learning framework for real-time multi-task recognition and measurement of concrete cracks** (2025.0)
- Evidence: PDF pp. 1, 16
- Supported claim: YOLO-DL combines recognition tasks with a local-element-grid width measurement method.
- Boundary: Different architecture and geometry, not a profile-only method.
- DOI (candidate record): 10.1016/j.aei.2025.103127

### LIT-071 — SELECT
**Accurate predictions on small data with a tabular foundation model** (2025.0)
- Evidence: PDF pp. 1, 7
- Supported claim: TabPFN illustrates in-context learning as an alternative to fitted tabular models.
- Boundary: TabPFN is not the evaluated FM03 TabICLv2; no cross-task ranking.
- DOI (candidate record): 10.1038/s41586-024-08328-6

### LIT-073 — SELECT
**An Image-Based Concrete-Crack-Width Measurement Method Using Skeleton Pruning and the Edge-OrthoBoundary Algorithm** (2025.0)
- Evidence: PDF pp. 1, 15
- Supported claim: Skeleton pruning and edge-OrthoBoundary address complex crack geometry and measurement efficiency.
- Boundary: Geometry-based comparator only.
- DOI (candidate record): 10.3390/buildings15142489

### LIT-074 — SELECT
**Automated Crack Width Measurement in 3D Models: A Photogrammetric Approach with Image Selection** (2025.0)
- Evidence: PDF pp. 1, 22
- Supported claim: Photogrammetric reconstruction projects detected 2D edges onto 3D geometry and considers camera orientation and distance.
- Boundary: Supports geometric scale limitations; outside profile study.
- DOI (candidate record): 10.3390/info16060448

### LIT-075 — SELECT
**Automated vision-based concrete crack measurement system** (2025.0)
- Evidence: PDF pp. 1, 9
- Supported claim: RGB-D depth and pose information enable pixel-to-world conversion followed by segmentation, ridge and geometric feature extraction.
- Boundary: Reference for physical measurement chain, not a competing error number.
- DOI (candidate record): 10.1016/j.measurement.2024.115858

### LIT-076 — SELECT
**Automatic tiny crack positioning and width measurement with parallel laser line‐camera system** (2025.0)
- Evidence: PDF pp. 1, 16
- Supported claim: Parallel laser line-camera system combines scale recovery, U-Net segmentation and equal-area subpixel estimation.
- Boundary: Acquisition and geometry intervention, different from estimator training.
- DOI (candidate record): 10.1111/mice.13420

### LIT-078 — RESERVE
**Crack Width Behaviour in a Concrete Retaining Wall Using Deep Learning and Image Processing Technique** (2025.0)
- Evidence: PDF pp. 1, 18
- Supported claim: Reflective target pairs are monitored over time using YOLOv5 and perspective transformation.
- Boundary: Measures target displacement rather than direct local profile width; lower priority.
- DOI (candidate record): 10.11532/jsceiiai.6.1_117

### LIT-083 — SELECT
**Directional Lighting-Based Deep Learning Models for Crack and Spalling Classification** (2025.0)
- Evidence: PDF pp. 1, 35
- Supported claim: Directional illumination and multichannel image fusion are investigated for crack/spalling classification.
- Boundary: Acquisition condition matters; not width regression evidence.
- DOI (candidate record): 10.3390/jimaging11090288

### LIT-089 — SELECT
**Intelligent Multitasking Framework for Boundary-Preserving Semantic Segmentation, Width Estimation, and Propagation Modeling of Concrete Cracks** (2025.0)
- Evidence: PDF pp. 1, 21
- Supported claim: CHM integrates boundary-preserving segmentation, transformer-based width regression and propagation modeling.
- Boundary: Especially important comparator: cannot claim other work lacks width regression or integrated assessment.
- DOI (candidate record): 10.1061/JITSE4.ISENG-2574

### LIT-090 — SELECT
**Optimised denoising-based deep learning classification for evaluating concrete surface cracks** (2025.0)
- Evidence: PDF pp. 1, 16
- Supported claim: Denoising methods are compared across pretrained CNNs for concrete crack classification.
- Boundary: Alternative input-quality intervention; classification metrics do not support our width MAE.
- DOI (candidate record): 10.36680/j.itcon.2025.064

### LIT-093 — SELECT
**TabArena: A living benchmark for machine learning on tabular data** (2025.0)
- Evidence: PDF pp. 1, 10
- Supported claim: TabArena emphasizes model versions, validation, HPO budgets and ensembling in tabular benchmarking.
- Boundary: Does not imply our benchmark is equivalent or that tree ensembles always win.
- DOI (candidate record): 10.52202/085713-0519

### LIT-098 — SELECT
**A focused review of recent advances in deep learning and computer vision for concrete crack detection and measurement** (2026.0)
- Evidence: PDF pp. 1, 13
- Supported claim: Focused review synthesizes 27 selected studies, covering detection, segmentation and physical-unit conversion.
- Boundary: Non-exhaustive expert selection, not proof of absence of prior robustness work.
- DOI (candidate record): 10.1007/s44290-026-00618-4

### LIT-099 — SELECT
**A Geometry‐Aware Crack Width Quantification Model for Concrete Structures Based on Attention‐ResNet‐UNet Segmentation** (2026.0)
- Evidence: PDF p. 1
- Supported claim: Attention-ResNet-UNet and a skeleton-guided maximum inscribed circle link boundary fidelity to width profiles.
- Boundary: Geometry-based quantitative comparator, different input.
- DOI (candidate record): 10.1155/stc/5802814

### LIT-101 — SELECT
**Adaptive conditional diffusion-based data augmentation for NIR spectroscopy quantitative analysis under limited labeled samples** (2026.0)
- Evidence: PDF pp. 1, 15
- Supported claim: Conditional diffusion augmentation for NIR spectra with continuous labels improves regression numerically across evaluated settings.
- Boundary: Cross-domain methodological analogy, not evidence of transfer to concrete or equivalent AU04.
- DOI (candidate record): 10.1016/j.saa.2026.128647

### LIT-102 — SELECT
**Adaptive deep learning framework for crack contour recognition and dimensional measurement in concrete structures** (2026.0)
- Evidence: PDF pp. 1, 16
- Supported claim: Adaptive localization and segmentation are fused with RGB-D and skeleton cross sections for dimensional measurement.
- Boundary: End-to-end geometric comparator; different scope.
- DOI (candidate record): 10.1016/j.conbuildmat.2026.145400

### LIT-106 — SELECT
**An Exploratory Study on Imaging Resolution, Operational Parameters, and Measurement Uncertainty in UAV-Based Crack Inspection** (2026.0)
- Evidence: PDF pp. 1, 18
- Supported claim: Empirical UAV flight experiments and segmentation analysis examine resolution, acquisition effort and uncertainty.
- Boundary: Physical acquisition trade-offs motivate bounded profile stress testing.
- DOI (candidate record): 10.3390/s26031031

### LIT-109 — RESERVE
**Automated Crack Segmentation and Width Quantification Using Deep Learning for Structural Health Monitoring of Reinforced Concrete Structures** (2026.0)
- Evidence: PDF pp. 1, 11
- Supported claim: Four segmentation models are compared and widths checked against laboratory RC beam measurements.
- Boundary: Relevant reserve; bibliographic verification required before inclusion.
- DOI (candidate record): 10.4038/engineer.v59i3.7760

### LIT-110 — SELECT
**Automated low-cost framework for crack measurements in RC structures using deep learning approach** (2026.0)
- Evidence: PDF pp. 1, 14
- Supported claim: A low-cost modified YOLO-V11 framework integrates crack segmentation and quantitative width measurement.
- Boundary: Alternative integrated pipeline; no numerical comparison without matched data.
- DOI (candidate record): 10.1038/s41598-026-50880-w

### LIT-124 — RESERVE
**Hybrid image-based crack characteristic extraction in reinforced concrete experiments** (2026.0)
- Evidence: PDF pp. 1, 12
- Supported claim: Hybrid compatibility-enabled image analysis extracts crack spacing, inclination and opening from historical shear tests.
- Boundary: Metadata venue/DOI needs independent verification; not included solely to reach quota.
- DOI (candidate record): 10.1016/j.cacaie.2026.100184

### LIT-132 — SELECT
**Multimodal dataset for the detection and quantification of cracks in concrete using image and spatial data** (2026.0)
- Evidence: PDF p. 1
- Supported claim: Multimodal dataset contains five specimens, 37 load stages and 74 crack-segment observations, with DIC/magnifier widths, images, scans and camera parameters.
- Boundary: Promising external validation candidate; compatibility and paired local profiles untested.
- DOI (candidate record): 10.1038/s41597-026-08662-6

### LIT-144 — RESERVE
**UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection** (2026.0)
- Evidence: PDF pp. 1, 8
- Supported claim: UAV imaging distance affects segmentation-based detection of fine cracks.
- Boundary: Detection objective and local inspection requirement; not a width tolerance standard for krkCMd.
- DOI (candidate record): 10.58286/33964

### LIT-018 — RESERVE
**Towards calibration-invariant spectroscopy using deep learning** (2019.0)
- Evidence: PDF pp. 1, 7
- Supported claim: Fully convolutional spectroscopy classification explores translation invariance to calibration shift.
- Boundary: Different physical axis, shift mechanism and task; optional analogy only.
- DOI (candidate record): 10.1038/s41598-019-38482-1

### LIT-013 — SELECT
**InceptionTime: Finding AlexNet for time series classification** (2020.0)
- Evidence: PDF pp. 1, 21
- Supported claim: InceptionTime demonstrates multiscale convolutional designs for time-series classification.
- Boundary: Architectural precedent, not the same as HY03 or evidence of superiority.
- DOI (candidate record): 10.1007/s10618-020-00710-y

### LIT-016 — SELECT
**ROCKET: exceptionally fast and accurate time series classification using random convolutional kernels** (2020.0)
- Evidence: PDF pp. 1, 18
- Supported claim: ROCKET uses random convolutional kernels and a simple classifier for sequence representation.
- Boundary: Precedent to MultiROCKET/HYDRA; not evidence for regression performance.
- DOI (candidate record): 10.1007/s10618-020-00701-z

### WEB-01 — SELECT
**Standard Normal Variate Transformation and De-Trending of Near-Infrared Diffuse Reflectance Spectra** (1989.0)
- Evidence: Publisher bibliographic/abstract record: https://doi.org/10.1366/0003702894202201
- Supported claim: Primary source for standard normal variate and detrending in NIR reflectance spectra.
- Boundary: Cite for methodological origin; do not imply empirical crack robustness.
- DOI (candidate record): 10.1366/0003702894202201

### WEB-02 — SELECT
**Optuna: A Next-generation Hyperparameter Optimization Framework** (2019.0)
- Evidence: KDD official proceedings: https://www.kdd.org/kdd2019/accepted-papers/view/optuna-a-next-generation-hyperparameter-optimization-framework
- Supported claim: Primary framework reference for Optuna.
- Boundary: Actual sampler, trial accounting and settings must come from study records.
- DOI (candidate record): 10.1145/3292500.3330701

### WEB-03 — SELECT
**Bootstrapping clustered data** (2007.0)
- Evidence: Journal bibliographic/abstract record: https://doi.org/10.1111/j.1467-9868.2007.00593.x
- Supported claim: Cluster bootstrap properties depend on data/model structure.
- Boundary: Does not validate this study’s post-selection, fixed-prediction intervals as confirmatory.
- DOI (candidate record): 10.1111/j.1467-9868.2007.00593.x