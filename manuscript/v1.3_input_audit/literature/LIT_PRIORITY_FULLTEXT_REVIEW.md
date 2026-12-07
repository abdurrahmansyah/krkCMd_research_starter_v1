# Priority full-text review

This register covers 43 local PDFs. Page numbers are one-based PDF page numbers. The review used page-level Methods, Results, Discussion and conclusions, with table text and figure captions where relevant. Results and effect sizes refer to each source’s own design, metric and population. I also inspected selected visual panels and tables directly in the dataset descriptor (PDF p. 9), original DLM (p. 7), consensus-fusion (p. 16), degradation-restoration (p. 12), UAV uncertainty (p. 14) and binocular-width (p. 15) papers. External supplementary files and stand-alone reanalysis were outside this pass.

## LIT-001 · Random Forests

Breiman, Leo (2001). Machine Learning. DOI 10.1023/A:1010933404324. Local file: papers/2001 Random Forests.pdf (28 PDF pages).

**Design and evaluation, pp. 2–7, §§2–5.** Random forests combine bootstrap-trained trees with feature subsampling. Out-of-bag predictions and variable importance are developed alongside error analysis.

**Results and limitations, pp. 8–17, Tables 1–4.** Tests include 13 small UCI, three larger datasets and four simulations; one simulation uses 300 training and 3,000 test cases per run. Out-of-bag estimation in this setup does not preserve image grouping.

**Supported manuscript use.** Random Forest primary reference. Cite if used.

## LIT-002 · Extremely randomized trees

Geurts, Pierre and Ernst, Damien and Wehenkel, Louis (2006). Machine Learning. DOI 10.1007/s10994-006-6226-1. Local file: papers/2006 Extremely randomized trees.pdf (40 PDF pages).

**Design and evaluation, pp. 3–7, Tables 1–2.** Extra-Trees randomize candidate variables and split points, usually training on the whole sample. Experiments compare 12 classification and 12 regression datasets.

**Results and limitations, pp. 7–10, Fig. 1; 25–26, conclusion.** Default K near optimal on 22 of 24 studied tasks. Timing and ranking are context-specific; exact default and tuned values in this project require local records.

**Supported manuscript use.** Extra Trees primary reference. Cite if used.

## LIT-003 · Agreement Between Methods of Measurement with Multiple Observations Per Individual

Bland, J. Martin and Altman, Douglas G. (2007). Journal of Biopharmaceutical Statistics. DOI 10.1080/10543400701329422. Local file: papers/2007 Agreement Between Methods of Measurement with Multiple Observations Per Individual.pdf (13 PDF pages).

**Design and evaluation, pp. 2–10, Tables 1–3, Figs. 1–3.** Bland and Altman distinguish repeated paired changing values from stable-value replicates. Cardiac ejection fraction exemplifies paired measurements; ANOVA estimates repeat variability.

**Results and limitations, pp. 6–11, Tables 2–3.** Illustrative subject and residual mean squares 4.2091 and 0.1707. Repeat structure affects limits of agreement; the approach does not give the project’s paired bootstrap interval.

**Supported manuscript use.** Repeated observation agreement. Cite if used.

## LIT-005 · Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure

Roberts, David R. and Bahn, Volker and Ciuti, Simone and Boyce, Mark S. and Elith, Jane and Guillera‐Arroita, Gurutzeta and Hauenstein, Severin and Lahoz‐Monfort, José J. and Schröder, Boris and Thuiller, Wilfried and Warton, David I. and Wintle, Brendan A. and Hartig, Florian and Dormann, Carsten F. (2017). Ecography. DOI 10.1111/ecog.02881. Local file: papers/2016 Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure.pdf (17 PDF pages).

**Design and evaluation, pp. 2–11, Fig. 1 and structured case studies.** Ecological hierarchical, temporal, phylogenetic and spatial samples compare random versus blocked validation and assess dependency and extrapolation separately.

**Results and limitations, pp. 8–14, Figs. 2–3 and recommendations.** Phylogenetic example specifies three true parameters. Blocking can change predictive estimates and model choice. Some blocks also induce predictor-space extrapolation, so the split must match the prediction target.

**Supported manuscript use.** Image grouping and separate Series holdout. Cite if used.

## LIT-007 · XGBoost: A scalable tree boosting system

Chen, Tianqi and Guestrin, Carlos (2016). Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. DOI 10.1145/2939672.2939785. Local file: papers/2016 XGBoost A Scalable Tree Boosting System.pdf (13 PDF pages).

**Design and evaluation, pp. 2–7, objective and systems methods.** XGBoost regularizes additive trees and implements approximate split search and sparsity-aware learning. Benchmarks include classification and ranking with dataset-specific partitions.

**Results and limitations, pp. 7–11, Table 2, Fig. 10.** A timing/AUC comparison reports 0.6841 s/tree and AUC 0.8304 vs 28.51 s/tree and 0.8302 for scikit-learn. Run hardware and benchmark differ from krkCMd.

**Supported manuscript use.** XGBoost primary reference. Cite if used.

## LIT-008 · LightGBM: A highly efficient gradient boosting decision tree

Ke, Guolin and Meng, Qi and Finley, Thomas and Wang, Taifeng and Chen, Wei and Ma, Weidong and Ye, Qiwei and Liu, Tie-Yan (2017). Advances in Neural Information Processing Systems. DOI NOT_FOUND. Local file: papers/2017 LightGBM A Highly Efficient Gradient Boosting Decision Tree.pdf (9 PDF pages).

**Design and evaluation, pp. 2–6, §§2–4.** LightGBM sampling (GOSS) and bundling (EFB) reduce tree split costs in benchmarks spanning classification, ranking and other tasks.

**Results and limitations, pp. 7–8, Tables 1–4.** Table 2 Allstate iteration is 0.28 s vs 6.07 s for the LGB baseline. Timing depends on task and hardware; variable bundling need not behave the same for dense profiles.

**Supported manuscript use.** LightGBM primary reference. Cite if used.

## LIT-010 · CatBoost: Unbiased boosting with categorical features

Prokhorenkova, Liudmila and Gusev, Gleb and Vorobev, Aleksandr and Dorogush, Anna Veronika and Gulin, Andrey (2018). Advances in Neural Information Processing Systems. DOI NOT_FOUND. Local file: papers/2018 CatBoost unbiased boosting with categorical features.pdf (23 PDF pages).

**Design and evaluation, pp. 2–7, §§3–4.** CatBoost develops ordered boosting and permutation-based categorical target statistics. Public benchmarks compare tabular classifiers.

**Results and limitations, pp. 8–10, Tables 2–4, Fig. 2.** 4/5 train/tune, 1/5 test. Table 2 reports Adult CatBoost log loss 0.270 and zero-one loss 0.127. Its LightGBM comparators were 2.4% and 1.9% higher, respectively. Categorical-statistics discussion is background because project inputs are numeric.

**Supported manuscript use.** CatBoost primary reference. Cite if used.

## LIT-011 · Benchmarking neural network robustness to common corruptions and perturbations

Hendrycks, Dan and Dietterich, Thomas G. (2019). International Conference on Learning Representations (ICLR). DOI NOT_FOUND. Local file: papers/2019 Benchmarking Neural Network Robustness to Common Corruptions and Perturbations.pdf (16 PDF pages).

**Design and evaluation, pp. 2–5, Fig. 1 and corruption definitions.** ImageNet-C applies 15 corruptions across five severities to held-out image classification. ImageNet-P probes prediction stability across perturbation sequences.

**Results and limitations, pp. 6–9, Table 1, Figs. 3–6.** Corruption error is normalized to AlexNet; Table 1 gives clean error/mCE of 23.9%/76.7 for ResNet-50 and 30.2%/84.7 for ResNet-18. Neither mCE nor classification perturbation stability measures errors in µm.

**Supported manuscript use.** Clean and corrupted outcomes deserve separate reporting. Cite if used.

## LIT-013 · InceptionTime: Finding AlexNet for time series classification

Ismail Fawaz, Hassan and Lucas, Benjamin and Forestier, Germain and Pelletier, Charlotte and Schmidt, Daniel F. and Weber, Jonathan and Webb, Geoffrey I. and Idoumghar, Lhassane and Muller, Pierre-Alain and Petitjean, François (2020). Data Mining and Knowledge Discovery. DOI 10.1007/s10618-020-00710-y. Local file: papers/2019 InceptionTime Finding AlexNet for Time Series Classification.pdf (24 PDF pages).

**Design and evaluation, pp. 4–9, architecture and protocol.** InceptionTime uses parallel kernels and residual connections, then ensembles models for UCR classification.

**Results and limitations, pp. 10–21, Figs. 5–23 and conclusions.** 85 tasks in architecture comparisons; critical difference diagrams report classifier ranking. Classification performance and project regression are distinct.

**Supported manuscript use.** InceptionTime architecture. Cite if used.

## LIT-016 · ROCKET: exceptionally fast and accurate time series classification using random convolutional kernels

Dempster, Angus and Petitjean, François and Webb, Geoffrey I. (2020). Data Mining and Knowledge Discovery. DOI 10.1007/s10618-020-00701-z. Local file: papers/2019 ROCKET Exceptionally fast and accurate time series classification using random convolutional kernels.pdf (27 PDF pages).

**Design and evaluation, pp. 3–10, transform and protocol.** ROCKET transforms ordered series using random convolutions, maximum response and proportion of positive values. Linear model sees these transformed features.

**Results and limitations, pp. 10–17, Fig. 4 and results.** Author timing is 1 h 50 min over the archive compared with more than six days for InceptionTime. Runtime and accuracy reflect classification tasks and hardware.

**Supported manuscript use.** ROCKET representation. Cite if used.

## LIT-018 · Towards calibration-invariant spectroscopy using deep learning

Chatzidakis, M. and Botton, G. A. (2019). Scientific Reports. DOI 10.1038/s41598-019-38482-1. Local file: papers/2019 Towards calibration-invariant spectroscopy using deep learning.pdf (10 PDF pages).

**Design and evaluation, pp. 2–5, Figs. 1–4.** Synthetic plus digitized Mn²⁺ spectra with energy-axis shifts compare classifiers. CNN training uses artificial energy shifts and stratified 10-fold validation.

**Results and limitations, pp. 4–7, Figs. 3–5, Table 1.** 12 digitized references; shift experiments cover −5 to +5 eV. Fully convolutional robustness improved under the tested calibration challenge. Energy-axis shift differs from additive brightness or contrast.

**Supported manuscript use.** Training augmentation for one-dimensional instrument observations. Cite if used.

## LIT-023 · Image-Based Automated Width Measurement of Surface Cracking

Carrasco, Miguel and Araya-Letelier, Gerardo and Velázquez, Ramiro and Visconti, Paolo (2021). Sensors. DOI 10.3390/s21227534. Local file: papers/2021 Image-Based Automated Width Measurement of Surface Cracking_compressed.pdf (18 PDF pages).

**Design and evaluation, pp. 4–8, Figs. 2–8.** Image crack localization informs transverse intensity profiles and clustering. Fiber-reinforced and plain specimens are compared with manual measurements.

**Results and limitations, pp. 9–15, Figs. 11–13, Tables 1–2.** 30 random points in Table 1. Filtering can exclude cracks under 0.15 mm. This is a prior profile-based width method within a 2D image workflow.

**Supported manuscript use.** Direct transverse profile precedent. Cite if used.

## LIT-024 · MiniRocket: A Very Fast (Almost) Deterministic Transform for Time Series Classification

Dempster, Angus and Schmidt, Daniel F. and Webb, Geoffrey I. (2021). Proceedings of the 27th ACM SIGKDD Conference on Knowledge Discovery &amp; Data Mining. DOI 10.1145/3447548.3467231. Local file: papers/2021 MiniRocket A Very Fast (Almost) Deterministic Transform for Time Series Classification.pdf (10 PDF pages).

**Design and evaluation, pp. 3–6, Table 1 and methods.** MiniRocket simplifies convolution and uses PPV features with a nearly deterministic transform. Evaluated on standard UCR splits.

**Results and limitations, pp. 7–9, Table 2, Figs. 5–7.** 84 kernel patterns and approximately 10,000 outputs in the default transform; Table 2 compares accuracy and timing. Original task is classification.

**Supported manuscript use.** MiniRocket representation. Cite if used.

## LIT-025 · Revisiting deep learning models for tabular data

Gorishniy, Yury and Rubachev, Ivan and Khrulkov, Valentin and Babenko, Artem (2021). Advances in Neural Information Processing Systems. DOI NOT_FOUND. Local file: papers/2021 Revisiting Deep Learning Models for Tabular Data.pdf (25 PDF pages).

**Design and evaluation, pp. 3–7, Table 1, §§3–4.** Residual MLP and feature-token Transformer compare common tabular classification/regression tasks with training/validation/test partitions.

**Results and limitations, pp. 7–10, Tables 2–5, Fig. 3.** Table 2 uses 15 seeds. Across heterogeneous datasets the aggregate comparisons do not identify a universal winning solution. Grouped spatial measurement is outside the benchmark.

**Supported manuscript use.** FT-Transformer primary reference. Cite if used.

## LIT-028 · Time series extrinsic regression

Tan, Chang Wei and Bergmeir, Christoph and Petitjean, François and Webb, Geoffrey I. (2021). Data Mining and Knowledge Discovery. DOI 10.1007/s10618-021-00745-9. Local file: papers/2021 Time Series Extrinsic Regression Predicting Numeric Values from Time Series Data.pdf (29 PDF pages).

**Design and evaluation, pp. 3–10, Table 1; 16–22, methods.** Extrinsic regression maps each series to a scalar. Task archive spans five areas. Comparator SVR chooses hyperparameters with three-fold CV.

**Results and limitations, pp. 22–26, Fig. 9, Table 2.** 13 regressors compared by RMSE/ranks. Example small dataset has 140 series of length 84. Our ordered axis is spatial; do not claim time-series generalization.

**Supported manuscript use.** Signal-to-scalar regression framing. Cite if used.

## LIT-038 · Why do tree-based models still outperform deep learning on typical tabular data?

Grinsztajn, Léo and Oyallon, Edouard and Varoquaux, Gaël (2022). Advances in Neural Information Processing Systems. DOI NOT_FOUND. Local file: papers/2022 Why do tree-based models still outperform deep learning on tabular data.pdf (33 PDF pages).

**Design and evaluation, pp. 3–6, Figs. 1–3.** Tree ensembles and DL are compared under common HPO on medium-size real tabular benchmarks; rotations and irrelevant features probe inductive bias.

**Results and limitations, pp. 5–8, Figs. 1–5.** Tree variants often lead around 10,000 examples under the study’s search budgets. Generic normalized task scores do not establish profile-robustness ranking.

**Supported manuscript use.** Rationale for strong tree baselines. Cite if used.

## LIT-041 · Computer vision-based statistical crack quantification for concrete structures

Bae, Hyunjin and An, Yun-Kyu (2023). Measurement. DOI 10.1016/j.measurement.2023.112632. Local file: papers/2023 Computer vision-based statistical crack quantification for concrete structures.pdf (13 PDF pages).

**Design and evaluation, pp. 3–10, Tables 1–2, Figs. 3–12.** Statistical crack geometry/width quantification uses concrete-building imagery and measured examples as reference.

**Results and limitations, pp. 10–12, Tables 1–2, §3.2.** Crack 2–2 differs from the caliper measurement by 0.34%. These case-level measurements differ from pooled profile-wise MAE.

**Supported manuscript use.** Further quantitative image workflow precedent. Cite if used.

## LIT-051 · Automatic assessment of concrete cracks in low-light, overexposed, and blurred images restored using a generative AI approach

Guo, Pengwei and Meng, Xiangjun and Meng, Weina and Bao, Yi (2024). Automation in Construction. DOI 10.1016/j.autcon.2024.105787. Local file: papers/2024 Automatic assessment of concrete cracks in low-light, overexposed, and blurred images restored using a generative AI approach.pdf (19 PDF pages).

**Design and evaluation, pp. 5–9, §§2–3.** ARCGAN restores dark, overexposed and blurred concrete images. The 1,000-image restoration corpus splits 80/20; a separate 400-image segmentation set splits 70/20/10.

**Results and limitations, pp. 12–17, Tables 2–3 and 7.** Degraded low-light segmentation IoU 0.153 and F1 0.220 before restoration. PSNR/SSIM and segmentation assess different outcomes. Most degradations are controlled, with separate field verification and limited site diversity.

**Supported manuscript use.** Concrete image degradation affects downstream segmentation. Cite if used.

## LIT-052 · Better by default: Strong pre-tuned MLPs and boosted trees on tabular data

Holzmüller, David and Grinsztajn, Léo and Steinwart, Ingo (2024). Advances in Neural Information Processing Systems. DOI 10.18419/darus-4555. Local file: papers/2024 Better by default Strong pre-tuned MLPs and boosted trees on tabular data.pdf (82 PDF pages).

**Design and evaluation, pp. 3–7, Table 1 and methods.** Meta-train and meta-test separate datasets to develop RealMLP and tuned tree defaults. Uses tabular numeric/categorical regression and classification benchmarks.

**Results and limitations, pp. 7–10, Figs. 2–4 and limitations.** Recipe trains 256 epochs and selects the best validation epoch in the described comparison. Frozen project durations and exposure/update-matching differ.

**Supported manuscript use.** RealMLP primary reference. Cite if used.

## LIT-058 · Deep Learning for Concrete Crack Detection and Measurement

Nyathi, Mthabisi Adriano and Bai, Jiping and Wilson, Ian David (2024). Metrology. DOI 10.3390/metrology4010005. Local file: papers/2024 Deep Learning for Concrete Crack Detection and Measurement.pdf (16 PDF pages).

**Design and evaluation, pp. 3–9, Figs. 1–4, Tables 1–2.** Three stages classify and segment crack imagery, then use laser-dot calibration to convert maximum width to mm. Held-out classification and segmentation are tested separately.

**Results and limitations, pp. 9–14, Tables 3, 5–6.** 99.22% custom CNN classification accuracy. Five physical maximum-width measurements have 0.16 mm MAE and 0.01–0.47 mm error range. This small width test has a different target from local gridline regression.

**Supported manuscript use.** Physical image width calibration. Cite if used.

## LIT-059 · Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete

Jakubowski, Jacek and Tomczak, Kamil (2024). Construction and Building Materials. DOI 10.1016/j.conbuildmat.2024.135768. Local file: papers/2024 Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete.pdf (17 PDF pages).

**Design and evaluation, pp. 3–7, Fig. 1, Tables 2–3.** ~4 µm scans with SIFT registration feed transverse profiles into a supervised CNN calibrated to manual widths. AED provides the analytic comparator. Development evaluation precedes drift monitoring and fine-tuning.

**Results and limitations, pp. 7–8, Tables 4–5; 14–15, conclusions.** Development test n=3,820. Table 4 DLM vs AED MAE 14.4 vs 34.2 µm and RMS 29.0 vs 55.7 µm. Separate drift monitoring uses a random 20% deployment subset. Historical protocols differ from Protocol B.

**Supported manuscript use.** Original DLM and AED scope. Cite if used.

## LIT-065 · TabM: Advancing tabular deep learning with parameter-efficient ensembling

Gorishniy, Yury and Kotelnikov, Akim and Babenko, Artem (2025). International Conference on Learning Representations (ICLR). DOI NOT_FOUND. Local file: papers/2024 TabM Advancing Tabular Deep Learning with Parameter-Efficient Ensembling.pdf (37 PDF pages).

**Design and evaluation, pp. 3–6, Table 1, Figs. 1–2.** TabM shares most parameters across simultaneously trained MLP members. Evaluation compares tabular DL across 46 public datasets.

**Results and limitations, pp. 7–10, Figs. 3–7 and conclusion.** Performance and training-time plots contrast ensembles and model families across tasks. ICLR publication is 2025 despite the filename’s 2024. Costs are study-specific.

**Supported manuscript use.** TabM primary reference. Cite if used.

## LIT-066 · TabR: Tabular Deep Learning Meets Nearest Neighbors

Gorishniy, Yury and Rubachev, Ivan and Kartashev, Nikolay and Shlenskii, Daniil and Kotelnikov, Akim and Babenko, Artem (2024). International Conference on Learning Representations. DOI NOT_FOUND. Local file: papers/2024 TabR Tabular Deep Learning Meets Nearest Neighbors.pdf (41 PDF pages).

**Design and evaluation, pp. 3–6, Table 1, Figs. 2–4.** TabR retrieves nearest labelled training observations through a learned module. Benchmarks report classification accuracy and regression RMSE.

**Results and limitations, pp. 6–9, Tables 2–4, Figs. 5–6.** Fig. 1 compares 43 medium-size tasks (≤50,000 objects); Table 2 compares retrieval designs. Available context and retrieval overhead constrain transfer.

**Supported manuscript use.** TabR primary reference. Cite if used.

## LIT-070 · A review on spectral data preprocessing techniques for machine learning and quantitative analysis

Yan, Chunsheng (2025). iScience. DOI 10.1016/j.isci.2025.112759. Local file: papers/2025 A review on spectral data preprocessing techniques for machine learning and quantitative analysis.pdf (42 PDF pages).

**Design and evaluation, pp. 2–16, Fig. 1, Table 1.** Review organizes spectral denoising, baseline correction and normalization. SNV subtracts a within-spectrum center and scales by within-spectrum spread.

**Results and limitations, pp. 10–20, Table 1 and normalization discussion.** There is no common split or pooled SNV effect. Review examples compare disparate spectroscopic settings. Clipped photometric transformations and physical crack-width error need direct evaluation.

**Supported manuscript use.** SNV mechanism and limits. Cite if used.

## LIT-071 · Accurate predictions on small data with a tabular foundation model

Hollmann, Noah and Müller, Samuel and Purucker, Lennart and Krishnakumar, Arjun and Körfer, Max and Hoo, Shi Bin and Schirrmeister, Robin Tibor and Hutter, Frank (2025). Nature. DOI 10.1038/s41586-024-08328-6. Local file: papers/2025 Accurate predictions on small data with a tabular foundation model.pdf (23 PDF pages).

**Design and evaluation, pp. 2–5, Fig. 2; 8–15, Methods.** TabPFN pretrains on synthetic tasks then conditions on labelled table rows. Tests classification and regression on benchmark splits with size constraints.

**Results and limitations, pp. 5–7, Fig. 5; 18–21, Extended Data Tables 1–4.** 29 classification and 28 regression tasks in primary aggregate. Updates to TabPFN and the distinction from FM03 require separate provenance.

**Supported manuscript use.** TabPFN lineage. Cite if used.

## LIT-073 · An Image-Based Concrete-Crack-Width Measurement Method Using Skeleton Pruning and the Edge-OrthoBoundary Algorithm

Li, Chunxiao and Qin, Hui and Tang, Yu and Zhao, Hailiang and Pan, Shengshen and Liu, Jinbo and Luo, Wenjiang (2025). Buildings. DOI 10.3390/buildings15142489. Local file: papers/2025 An Image-Based Concrete-Crack-Width Measurement Method Using Skeleton Pruning and the Edge-OrthoBoundary Algorithm.pdf (17 PDF pages).

**Design and evaluation, pp. 4–12, Figs. 2–11.** Binary crack masks feed skeleton pruning and Edge-OrthoBoundary estimation. Uses real crack visualization and synthetic known-width tests.

**Results and limitations, pp. 13–16, Table 1 and conclusions.** EOB synthetic width RMS 2.00 px, MAE 1.72 px (R 0.99); ESD 2.73 and 2.08 px. Pixel errors with known masks differ from µm errors on manual references.

**Supported manuscript use.** Synthetic width ground truth and geometry. Cite if used.

## LIT-075 · Automated vision-based concrete crack measurement system

Giulietti, Nicola and Revel, Gian Marco and Chiariotti, Paolo (2025). Measurement. DOI 10.1016/j.measurement.2024.115858. Local file: papers/2025 Automated vision-based concrete crack measurement system.pdf (11 PDF pages).

**Design and evaluation, pp. 2–7, Figs. 2, 6–8, Tables 1–2.** Vision-based physical width pipeline varies pose and uses calibrated scale. Three crack targets enter Gauge R&R and a separate laser scanner provides comparison.

**Results and limitations, pp. 7–10, §3 and conclusions.** Repeatability 0.01 mm and reproducibility 0.02 mm SD for mean width. One example scanner 1.04 mm vs vision 1.03 mm. Uncertainty applies to this instrument/setup.

**Supported manuscript use.** Measurement repeatability and reproducibility. Cite if used.

## LIT-078 · Crack Width Behaviour in a Concrete Retaining Wall Using Deep Learning and Image Processing Technique

Boney, Afia and Akita, Shosuke and Nishiyama, Satoshi and Murakami, Osamu and Pan, Shijun and Yoshida, Keisuke (2025). Journal of JSCE, Special Issue on Artificial Intelligence and Data Science. DOI 10.11532/jsceiiai.6.1_117. Local file: papers/2025 Crack Width Behaviour in a Concrete Retaining Wall Using Deep Learning and Image Processing Technique.pdf (20 PDF pages).

**Design and evaluation, pp. 4–13, Tables 1–4, Figs. 2–13.** YOLO detections of calibration circles support perspective correction. Retaining-wall widths from Otsu and manual methods are followed in repeated real photographs. Detector uses 316 images split 66/18/16.

**Results and limitations, pp. 8, Fig. 8; 13–18, Figs. 14–16.** 416 circles in the distance test. Otsu and manual width series mostly follow similar trends, with missing timepoints where rectification fails. Single wall bounds scope.

**Supported manuscript use.** Physical re-imaging and acquisition failures. Cite if used.

## LIT-079 · Dataset for developing deep learning models to assess crack width and self-healing progress in concrete

Jakubowski, Jacek and Tomczak, Kamil (2025). Scientific Data. DOI 10.1038/s41597-025-04485-z. Local file: papers/2025 Dataset for developing deep learning models to assess crack width and self-healing progress in concrete.pdf (12 PDF pages).

**Design and evaluation, pp. 2–7, Figs. 1–5, Table 3.** Registered high-resolution scans of self-healing specimens produce 19,098 transverse brightness profiles with manual and stored AED/DLM widths. Two mixes at two ages are described.

**Results and limitations, pp. 8–10, Figs. 6–8, Table 4.** Technical experiments vary scanner position, moisture and operator. Manual dispersion RMS is 7.4, 18.2 and 16.6 µm, respectively. The checks characterize specific effects on CMd_0.28, and the data descriptor uses one trained primary operator.

**Supported manuscript use.** Dataset, original references and measurement variability. Cite if used.

## LIT-083 · Directional Lighting-Based Deep Learning Models for Crack and Spalling Classification

Sanjeetha Pennada, Jack McAlorum, Marcus Perry, Hamish Dow, Gordon Dobie (2025). Journal of Imaging. DOI 10.3390/jimaging11090288. Local file: papers/2025 Directional Lighting-Based Deep Learning Models for Crack and Spalling Classification.pdf (40 PDF pages).

**Design and evaluation, pp. 7–20, Figs. 2–12, Tables 3–5.** Directional physical lighting on laboratory and field surfaces. MobileNetV2 variants use pixelwise fusion or five-channel images. Stratified five-fold CV reports accuracy/precision/recall/F1.

**Results and limitations, pp. 21–36, Figs. 13–24, Table 6.** Left illumination reaches 93.1% accuracy in Set 1. Traditional model has 89.3–92.6% across tested exposures. Width range 0.07–0.3 mm describes detectable examples, not width errors.

**Supported manuscript use.** Physical lighting evidence for classification. Cite if used.

## LIT-094 · TabICL: A Tabular Foundation Model for In-Context Learning on Large Data

Qu, Jingang and Holzmüller, David and Varoquaux, Gaël and Le Morvan, Marine (2025). Proceedings of the 42nd International Conference on Machine Learning. DOI NOT_FOUND. Local file: papers/2025 TabICL A Tabular Foundation Model for In-Context Learning on Large Data.pdf (31 PDF pages).

**Design and evaluation, pp. 3–7, architecture and §5.1.** Original TabICL uses column embedding and row-based in-context classification. Evaluation includes up to 171 compatible tasks at 64/16/20 splits.

**Results and limitations, pp. 7–9, Figs. 5–6.** Reports 1.5× speed relative to TabPFNv2 on small and 3–10× on large tasks in its setup. v1 evidence is classification and lineage only.

**Supported manuscript use.** Optional citation for TabICL v1. Optional context.

## LIT-095 · TabPFN-2.5: Advancing the State of the Art in Tabular Foundation Models

Léo Grinsztajn and Klemens Flöge and Oscar Key and Felix Birkel and Philipp Jund and Brendan Roof and Benjamin Jäger and Dominik Safaric and Simone Alessi and Adrian Hayler and Mihir Manium and Rosen Yu and Felix Jablonski and Shi Bin Hoo and Anurag Garg and Jake Robertson and Magnus Bühler and Vladyslav Moroshan and Lennart Purucker and Clara Cornu and Lilly Charlotte Wehrhahn and Alessandro Bonetto and Bernhard Schölkopf and Sauraj Gambhir and Noah Hollmann and Frank Hutter (2025). arXiv technical report. DOI 10.48550/arXiv.2511.08667. Local file: papers/2025 TabPFN-2.5 Advancing the State of the Art in Tabular Foundation Models.pdf (35 PDF pages).

**Design and evaluation, pp. 2–6, Table 1 and benchmark setup.** TabPFN-2.5 technical report compares pretrained tabular regression/classification on TabArena(-Lite) and scaling tests. Distilled variants have different use conditions.

**Results and limitations, pp. 7–12, Figs. 3–8 and limitations.** Large-task comparison extends to around 100,000 training rows. TabPFN-2.5 timing/quality and FM03 TabICLv2 performance are separate.

**Supported manuscript use.** Use for actual TabPFN-2.5 versions only. Cite if used.

## LIT-097 · A Calibrated Post-Processing Layer for Tolerance-Compliant Crack-Width Measurement

Pradhan, Ishan Hrishikesh and Sarlo, Rodrigo (2026). Sensors. DOI 10.3390/s26185853. Local file: papers/2026 A Calibrated Post-Processing Layer for Tolerance-Compliant Crack-Width Measurement.pdf (32 PDF pages).

**Design and evaluation, pp. 4–13, Table 1, Figs. 1–3.** Parallel Consensus Fusion refines ten segmentation masks. Evaluation uses 75 caliper ROIs on 15 cracks at three standoffs (225 observations) and 19,098 external krkCMd ROIs; primary tolerance ±0.10 mm.

**Results and limitations, pp. 14–20, Figs. 5–9; 23–25, appendix.** Nine oversegmenting algorithms converge to 0.042–0.051 mm krkCMd MAE. DeepLabv3+ 95% agreement span drops from 0.653 to 0.225 mm. Operating points and physical regimes differ across datasets.

**Supported manuscript use.** Mask overlap and width tolerance are different endpoints; prior krkCMd use. Cite if used.

## LIT-106 · An Exploratory Study on Imaging Resolution, Operational Parameters, and Measurement Uncertainty in UAV-Based Crack Inspection

Lee, Suk Bae and Lee, Dong Ha and Kim, Jisung (2026). Sensors. DOI 10.3390/s26031031. Local file: papers/2026 An Exploratory Study on Imaging Resolution, Operational Parameters, and Measurement Uncertainty in UAV-Based Crack Inspection.pdf (21 PDF pages).

**Design and evaluation, pp. 3–10, flight and segmentation methods.** UAV field flights vary distance/GSD; a separate non-UAV dataset isolates pixel-level ambiguities in crack segmentation.

**Results and limitations, pp. 11–18, Results and §§4.2–4.4.** Observed pixel instability increases for thin masks. On the separate evaluation set (2,260 samples), mIoU is 0.14 at ≤3 pixels and 0.40 at ≥8 pixels (PDF p. 14, Table 5). Physical width error is unavailable in the flight arm. Motion blur and viewpoint are not quantified independently; flight geometry limits transport.

**Supported manuscript use.** Measurement uncertainty depends on resolution and protocol. Cite if used.

## LIT-121 · Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment

Guo, Hongyuan and Wang, Jiehui and Chen, Ziyang and Dong, You and Dai, Jian-Guo (2026). Reliability Engineering &amp; System Safety. DOI 10.1016/j.ress.2026.113459. Local file: papers/2026 Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment.pdf (24 PDF pages).

**Design and evaluation, pp. 3–9, Figs. 2–3, Table 2.** 84 held-out mask-referenced crack images calibrate FCN, U-Net and Att-ResUNet relative width errors. Smoothed likelihoods enter a Bayesian chloride/durability model.

**Results and limitations, pp. 10–21, Tables 3–9.** 80 scenario cases; example Att-ResUNet posterior KL discrepancy 1.11×10⁻⁴ nats at 21 yr and 0.1 mm. Mask reference and model-based propagation provide no independent site validation.

**Supported manuscript use.** Downstream impact of width-error distribution. Cite if used.

## LIT-127 · Instrument-shift-informed source-domain augmentation for calibration transfer in near-infrared spectroscopy

Ren, Taozhang and Yu, Panpan and Ji, Feng (2026). Chemometrics and Intelligent Laboratory Systems. DOI 10.1016/j.chemolab.2026.105901. Local file: papers/2026 Instrument-shift-informed source-domain augmentation for calibration transfer in near-infrared spectroscopy.pdf (10 PDF pages).

**Design and evaluation, pp. 2–4, Fig. 1, §§2–3.** Instrument transfer uses source-augmented near-IR spectra generated from paired differences and PLS regression, keeping target validation labels for evaluation.

**Results and limitations, pp. 5–9, Table 2, Figs. 4–5.** Over 60 transfer direction–budget scenarios, mean validation RMSE reduction versus direct transfer is 73.3%. The method relies on measured instrument pairs; no common corruption setup with krkCMd.

**Supported manuscript use.** Training augmentation for instrument shift. Cite if used.

## LIT-128 · Intelligent Measurement of Concrete Crack Width Based on U-Net Deep Learning and Binocular Vision 3D Reconstruction

Xiao, Dedong and Wang, Gaoxin and Wang, Kai and Liu, Shukui and Shang, Guangbin and Wang, Qi-Ang and Fan, Xiaohua and Hu, Minghui and Liu, Richeng and Chen, Guozhao and Chen, Zhihao (2026). Applied Sciences. DOI 10.3390/app16052355. Local file: papers/2026 Intelligent Measurement of Concrete Crack Width Based on U-Net Deep Learning and Binocular Vision 3D Reconstruction.pdf (19 PDF pages).

**Design and evaluation, pp. 3–14, Figs. 1–9, Table 2.** 2,000 labelled images cover varying angles and lighting. U-Net masks feed binocular matching, median filtering and calibrated 3D reconstruction.

**Results and limitations, pp. 6, Table 1; 14–17, Tables 3–5.** At 16:00 IoU/F1 are 88.6%/88.8%. Nine locations yield mean width discrepancy 0.15 mm (range 0.07–0.31). Small physical set and camera geometry limit generality.

**Supported manuscript use.** Direct physical width measurement after segmentation. Cite if used.

## LIT-141 · TabICLv2: A better, faster, scalable, and open tabular foundation model

Qu, Jingang and Holzmüller, David and Varoquaux, Gaël and Le Morvan, Marine (2026). Proceedings of the 43rd International Conference on Machine Learning. DOI NOT_FOUND. Local file: papers/2026 TabICLv2 A Better, Faster, Scalable, and Open Tabular Foundation Model.pdf (79 PDF pages).

**Design and evaluation, pp. 2–6, Figs. 2–4, §§3–5.** TabICLv2 pretrains regression/classification on diverse synthetic graphs with scalable attention and Muon schedule. Stage 3 ranges from 400 to 60,000 synthetic rows.

**Results and limitations, pp. 7–9, Figs. 5–10, §8.** TabArena subset 38 classification/13 regression. TALENT has 120 binary, 80 multiclass and 100 regression tasks and 64/16/20 splits. Large-data results do not establish contrast/noise robustness for krkCMd.

**Supported manuscript use.** Primary FM03 model paper. Cite if used.

## LIT-144 · UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection

 and Zheng, Huijie and  and Xiong, Wen and  and Zhu, Yanjie and  and Ma, Xiangteng (2026). e-Journal of Nondestructive Testing. DOI 10.58286/33964. Local file: papers/2026 UAV-Based Data Acquisition Strategy for 0.2 mm Crack Detection in Bridge Inspection.pdf (9 PDF pages).

**Design and evaluation, pp. 4–6, Fig. 4, §§2.3–2.4.** UAV testing varies distance and illumination for segmentation of nominal 0.2 mm crack targets. Reports recall/mIoU.

**Results and limitations, pp. 7–8, Figs. 7–11.** Detects target width to 25.5 m in its controlled setup; about 25 m in full-crack examples (reported GSD ~1.29 mm/px). Detection of a known width is different from estimating a physical width.

**Supported manuscript use.** Physical standoff evidence for detection only. Cite if used.

## LIT-145 · Using tabular foundation models for robust calibration of near-infrared chemical sensing data

Reiter, Robin and Cornet, Denis and Michel, Fabien and Rouan, Lauriane and Beurier, Gregory (2026). Analytica Chimica Acta. DOI 10.1016/j.aca.2026.346549. Local file: papers/2026 Using tabular foundation models for robust calibration of near-infrared chemical sensing data.pdf (18 PDF pages).

**Design and evaluation, pp. 2–7, Tables 1–2, §§2–3.** 66 NIR tasks from 32 databases (54 regression, 12 classification). TabPFN and conventional baselines compare raw/optimized preprocessing with fitting restricted to calibration subsets.

**Results and limitations, pp. 7–15, Figs. 2–7, Tables 2–4.** Best regression mean rank 1.76 among six models. Median RMSEP reductions 13–16%; transferring another family’s preprocessing raises RMSEP by up to 26.9%. Domain analogy and TabPFN version only.

**Supported manuscript use.** Preprocessing is model-dependent. Cite if used.

## LIT-085 · Edge-Enhanced CrackNet for Underwater Crack Detection in Concrete Dams"2279

Wu, Xiaobian and Zhang, Weibo and Shen, Guangze and Sheng, Jinbao (2025). Applied Sciences. DOI 10.3390/app151910326. Local file: papers/2025 Edge-Enhanced CrackNet for Underwater Crack Detection in Concrete Dams.pdf (16 PDF pages).

**Design and evaluation, pp. 9–10, §3.1, Fig. 4.** Underwater physical model images and three real underwater images supplement training/validation evidence. YOLOv11 trained on Roboflow Crack-Seg; high-frequency and edge enhancement target low visibility.

**Results and limitations, pp. 11–14, Tables 1–2, Fig. 7.** Enhanced YOLOv11 reports precision 0.995, recall 1.0, F1 0.998 and mAP@0.5 0.995 on its validation set. Small real underwater support and possible amplified noise limit use.

**Supported manuscript use.** Underwater degradation and contrast enhancement for detection only.

## LIT-090 · Optimised denoising-based deep learning classification for evaluating concrete surface cracks

Matarneh, Sandra and Elghaish, Faris and Pour Rahimian, Farzad and Abdellatef, Essam and Tezel, Algan and Mahamadu, Abdul-Majeed and Abdelmegid, Mohammed (2025). Journal of Information Technology in Construction. DOI 10.36680/j.itcon.2025.064. Local file: papers/2025 Optimised denoising-based deep learning classification for evaluating concrete surface cracks.pdf (22 PDF pages).

**Design and evaluation, pp. 9–11, §3.** Six CNN image classifiers compare five denoisers under stratified 80/10/10 train/validation/test. Outputs are crack classes.

**Results and limitations, pp. 11–16, Table 4, Fig. 4.** AlexNet F1 changes from 53.31% to 71.19% with denoising. Best Xception/SW-CNN F1 is 97.72%. Scores reflect the evaluated images and classifier/denoiser pairs, with no width error outcome.

**Supported manuscript use.** Denoising can change image classification performance.

## LIT-139 · Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection

Li, Wei and Li, Haisheng and Li, Weijie and Wang, Jiandong and Ma, Kaichen and Yang, Luming (2026). IEEE Access. DOI 10.1109/ACCESS.2026.3698869. Local file: papers/2026 Robust Lightweight Crack Classification for Real-Time AAV Bridge Inspection.pdf (13 PDF pages).

**Design and evaluation, pp. 4–7, dataset and methods.** ResNet18, attention, focal loss and augmentation classify AAV bridge inspection image tiles. 70/15/15 train/validation/test and five-fold sensitivity use tile-level partitioning.

**Results and limitations, pp. 7–11, Tables 1–4, Figs. 4–6, §J.** Mean F1 with CBAM shifts from 0.7193 to 0.7359 in the reported cross-validation. The authors explicitly identify related-tile leakage risk and suggest geographically separated groups for future testing.

**Supported manuscript use.** Tile-level validation and crack classification do not establish field width accuracy.

## External and recovered sources

HYDRA methods and results inspected via the publisher. See LC-X01. Barnes SNV full text remains unavailable. LC-X02 covers provenance only. Tomczak, Jakubowski and Fiołek (2017), Studia Geotechnica et Mechanica 39(2), 73–80. The author-posted article text was accessible. High-resolution scans, SIFT registration and brightness intersections compare two analytic width definitions. Scanner orientation uses 189 intersections × 12 states and moisture uses 276 × six states (printed pp. 76–77, Figs. 3–4). The selected DEF2 has 54.9 µm standard uncertainty for a single intersection and 7.7 µm for surface-average width (p. 78, Table 3). The single-specimen example falls from 111 to 56 µm mean width over 28 days (pp. 79–80, Table 4, Figs. 6–7). The uncertainty applies to the setup and distinct measurands, with limitations for large changes in lighting and viewing angle. https://www.researchgate.net/publication/318857351_Method_for_Assessment_of_Changes_in_the_Width_of_Cracks_in_Cement_Composites_with_Use_of_Computer_Image_Processing_and_Analysis The three previously unreadable AES files are LIT-031, LIT-078 and LIT-137. LIT-078 received a substantive review. The other two were screened for context.
