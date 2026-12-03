"""
manuscript/scripts/manuscript_content_en_v03.py

Structured English content for krkCMd Living Manuscript v0.3 (MAN-03).
Mode: INTRODUCTION_FOCUSED_NO_RESULTS.
"""

META = {
    "title": "Accuracy and Robustness of AI-Based Concrete Crack Width Estimation from Brightness Profiles: A Multi-Paradigm Benchmark",
    "authors": "Nur Ridho Abdurrahmansyah*",
    "affiliation": "Master's Program in Informatics Engineering, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
    "corresponding": "* Corresponding author. E-mail: TBD; ORCID: TBD.",
    "highlights_heading": "HIGHLIGHTS (Provisional — MAN-03 Draft)",
    "highlights": [
        "Benchmarks 22 pipelines across six AI paradigms on 19,098 concrete crack profiles.",
        "Evaluates clean accuracy vs. robustness under 16 controlled profile degradations.",
        "Isolates representation, augmentation, and hybrid CNN effects via matched controls.",
        "Enforces zero-overlap grouped validation to prevent physical-location leakage.",
    ],
    "keywords": "Concrete crack width; Brightness profile; Machine learning; Robustness; Input degradation; Multi-paradigm benchmarking; Grouped validation",
    "article_history": "Manuscript version: v0.3 (MAN-03)\nStatus: Living Draft (No Results)\nTarget journal: TBD",
    "abstract": (
        "Quantitative crack width measurement is essential for concrete condition assessment, durability monitoring, "
        "and self-healing evaluation. Although image-based pipelines reduce reliance on manual inspection, automated "
        "crack width estimates can be sensitive to variations in illumination, contrast, noise, and spatial signal quality. "
        "This study investigates the reliability of artificial intelligence (AI)-based concrete crack width estimation "
        "from one-dimensional brightness profiles under both clean and degraded input conditions, using the public krkCMd "
        "dataset (19,098 profiles across 3,183 physical location groups) as the empirical research vehicle. "
        "A unified, leakage-aware grouped evaluation framework (Protocol A and three-fold Protocol B) is established to "
        "compare 22 unique approved pipelines spanning classical tree ensembles, gradient boosting, tabular deep learning, "
        "tabular foundation models, spatial signal regression, reference baselines, and a multiscale one-dimensional "
        "convolutional architecture (HY03). Model sensitivity is assessed across one clean condition and 16 controlled "
        "profile perturbations covering photometric shifts, noise, smoothing, downsampling, and combined degradation. "
        "Furthermore, controlled input representations, training-only photometric augmentations, and matched duplication "
        "and update-budget controls are designed to isolate the mechanisms underlying robustness improvements and their "
        "trade-offs with clean-input accuracy. Because this manuscript represents an introduction- and methodology-focused "
        "checkpoint prior to final benchmark closure and inferential statistical testing, numerical model performance results "
        "and final conclusions are intentionally withheld."
    ),
}

INTRO_PARAGRAPHS = [
    # P1 (L1)
    "Concrete infrastructure—including bridges, buildings, tunnels, and retaining walls—undergoes progressive physical "
    "and environmental deterioration over its service life [1,2]. Surface cracking is among the earliest visible "
    "indicators of such deterioration, providing pathways for moisture and aggressive agents that accelerate reinforcement "
    "corrosion and material degradation [1,2]. Although the presence of surface cracks does not automatically signify "
    "imminent structural failure, systematic crack inspection is essential for condition rating, maintenance prioritization, "
    "and long-term durability management [1–3].",

    # P2 (L2)
    "Within structural inspection workflows, measuring crack width quantitatively is fundamentally distinct from merely "
    "detecting crack presence [2,3]. Quantitative crack width informs condition-state classification—such as the hairline "
    "(<=0.1 mm), small (approximately 0.2–0.3 mm), and moderate (>=1 mm) bands referenced in bridge inspection standards "
    "[3]—and directly affects downstream probabilistic durability assessments [4]. In addition, repeated width "
    "measurements at fixed physical locations are critical for evaluating autogenous self-healing and crack evolution "
    "in cementitious materials [5,6]. Consequently, measurement errors in crack width can propagate into maintenance "
    "decisions and durability models even when crack localization itself is accurate [3,4].",

    # P3 (L3)
    "Conventional manual crack width measurement using optical crack comparators, magnifiers, or calipers is "
    "labor-intensive, time-consuming, and subject to inspector variability, particularly in difficult-to-access structural "
    "locations [1,3,7]. To overcome these limitations, computer-vision and deep-learning pipelines have been developed "
    "to automate crack detection, semantic segmentation, and geometric quantification from digital images [7–13]. "
    "However, recent analysis demonstrates that high pixel-overlap scores (such as Intersection over Union or Dice) in "
    "two-dimensional segmentation do not guarantee accurate crack width estimation: uniform lateral over-segmentation "
    "by even one or two pixels can produce substantial systematic width overestimation [3]. Distinguishing upstream "
    "detection and segmentation from the quantitative width-estimation step is therefore critical (Fig. 1).",

    # P4 (L4)
    "An alternative approach represents crack-related visual information as one-dimensional (1D) spatial brightness "
    "profiles extracted transversely across gridlines intersecting the crack [5,6,14]. Formally, a brightness profile "
    "is an ordered sequence of grayscale intensity values along a spatial sampling path rather than a temporal time "
    "series, a full two-dimensional image, or an unordered set of independent tabular features [5,6]. These spatial "
    "intensity patterns encode transitions across the intact concrete surface, crack edges, and darkened crack interiors, "
    "though real profiles frequently exhibit multi-valley shapes, surface texture, and background heterogeneity rather "
    "than an idealized single valley [6,14]. In the krkCMd dataset, 19,098 501-point brightness profiles acquired at "
    "3.96875 um/px are paired with manual operator reference widths (MANwidth) across four concrete series and six "
    "observation stages [6].",

    # P5 (L5a)
    "Early brightness-profile width estimation relied on analytical edge-detection (AED) rules using intensity thresholds "
    "and spatial derivatives [14], followed by a 15-layer 1D convolutional neural network (deep learning metasensor, DLM) "
    "[5]. Beyond specialized 1D CNNs, a 501-point brightness profile can be formulated either as a high-dimensional "
    "tabular vector or as an ordered spatial signal. Across general machine learning, tree-based ensembles—including "
    "Random Forests [15], Extremely Randomized Trees (Extra Trees) [16], XGBoost [17], LightGBM [18], and CatBoost [19]—"
    "have long remained competitive on medium-scale tabular benchmarks [20]. More recently, tabular deep learning "
    "architectures such as FT-Transformer [21], RealMLP [22], and TabM [23], as well as in-context tabular foundation "
    "models such as TabPFN [24] and TabICLv2 [25], have narrowed or challenged tree-based dominance on general benchmarks "
    "[26]. Nevertheless, strong performance on heterogeneous general tabular benchmarks does not automatically establish "
    "superiority on spatially ordered concrete brightness profiles.",

    # P6 (L5b)
    "Conversely, treating brightness profiles as ordered 1D spatial signals aligns with time series extrinsic regression "
    "(TSER) [27], which maps an ordered sequence to a continuous scalar target. Random convolutional kernel transforms "
    "such as ROCKET [28] and MultiRocket [29], alongside multiscale 1D convolutional networks such as InceptionTime [30], "
    "explicitly exploit local spatial neighborhoods and multiscale receptive fields. Custom multiscale 1D CNNs can "
    "similarly combine narrow and wide kernels to capture both sharp crack-wall transitions and broader illumination "
    "gradients [5]. Comparing tabular paradigms against spatial signal paradigms under identical experimental conditions "
    "is therefore necessary to determine whether preserving spatial ordering confers tangible advantages for crack "
    "width regression.",

    # P7 (L6)
    "Beyond clean-input accuracy, practical reliability requires understanding how estimation models respond to input "
    "degradation [2,31]. Variations in surface illumination, contrast attenuation, sensor noise, smoothing, and spatial "
    "sampling can alter intensity profiles and distort learned mappings [2,32,33]. In image classification [31] and "
    "quantitative spectroscopy [32,33], high accuracy on clean data does not necessarily translate into robustness under "
    "common corruptions or calibration shifts. Although synthetic perturbations applied to extracted 1D brightness "
    "profiles do not reproduce every physical effect of field camera optics, perspective, or distance variation, they "
    "provide a controlled, reproducible testbed for probing paradigm-specific sensitivity.",

    # P8 (L7 / G1)
    "A targeted examination of existing crack-width literature reveals three closely linked gaps. First, cross-paradigm "
    "benchmarking for brightness-profile crack width estimation remains limited. Existing krkCMd studies have evaluated "
    "analytical AED rules and a single 1D CNN architecture [5,6], whereas recent external validation on krkCMd focused "
    "on two-dimensional image segmentation and post-processing [3]. Unified comparisons spanning classical tree ensembles, "
    "gradient boosting, tabular deep learning, tabular foundation models, and 1D spatial signal models under identical "
    "grouped partitions and preprocessing contracts remain scarce [5,20,26].",

    # P9 (L8 / G2 & G3)
    "Second, the relationship between clean-input accuracy and robustness under controlled input degradation has not been "
    "systematically characterized across AI paradigms for crack width regression [31,32]. Third, while spectral and "
    "signal preprocessing studies highlight trade-offs among centering, normalization, smoothing, and spatial derivatives "
    "[32,33], controlled attribution of robustness enhancement strategies—specifically isolating the effects of input "
    "representation, training-only photometric augmentation, and multiscale fusion from training sample duplication and "
    "optimizer update budgets—remains under-explored in profile-based crack width estimation.",

    # P10 (L9 / G4)
    "Evaluation reliability also requires careful treatment of hierarchical data dependence. In krkCMd, each physical "
    "crack location (defined by Series, Image, and Gridline) is scanned repeatedly across six self-healing stages [6]. "
    "Random row-wise splitting would place correlated stages from the same physical location into both training and "
    "evaluation sets, introducing optimistic data leakage [34,35]. Leakage-aware grouped validation is therefore "
    "mandatory; at the same time, generalization to unseen physical groups within known concrete series must be clearly "
    "distinguished from cross-series generalization or external dataset transfer, which require dedicated leave-one-series-out "
    "(LOSO) and external validation protocols [34].",

    # P11 (L10a)
    "To address these gaps, this study investigates the reliability of AI-based concrete crack width estimation from "
    "brightness profiles under clean and degraded conditions using the krkCMd dataset as its empirical vehicle (Fig. 3). "
    "Specifically, the research pursues four aligned objectives: (O1) to establish a consistent multi-paradigm benchmark "
    "for brightness-profile crack width regression; (O2) to characterize comparative model sensitivity to controlled "
    "input degradation and its association with clean-input accuracy; (O3) to investigate controlled representation, "
    "augmentation, and hybrid architectural strategies alongside their accuracy–robustness trade-offs; and (O4) to "
    "assess the stability of comparative findings through grouped validation and planned sensitivity analyses. These "
    "objectives correspond to four research questions: (RQ1) How do different AI paradigms compare under consistent "
    "grouped evaluation? (RQ2) How does controlled degradation affect each paradigm, and is clean accuracy associated "
    "with robustness? (RQ3) To what extent do representation, augmentation, and selected architectural strategies improve "
    "robustness, and what trade-offs arise? (RQ4, planned validation) How stable are these patterns under alternative "
    "grouped and cross-series protocols?",

    # P12 (L10b)
    "The intended contributions of this work are formulated neutrally so that the scientific conclusions remain valid "
    "regardless of which paradigm or enhancement strategy proves most effective: (1) a leakage-aware, multi-paradigm "
    "benchmarking framework across six AI families on 19,098 brightness profiles; (2) a systematic evaluation of "
    "clean-to-corrupted degradation and accuracy–robustness Pareto trade-offs across 16 controlled perturbations; and "
    "(3) a controlled attribution design that separates augmentation diversity from sample duplication and optimization "
    "budget. Consistent with the conceptual pipeline in Fig. 1, this study bounds its experimental scope strictly to "
    "AI-based width estimation from extracted brightness profiles and does not address robotic or drone inspection, "
    "2D crack detection or segmentation, camera pose or distance calibration, 3D reconstruction, or direct structural "
    "failure prediction.",
]

METHODS_SECTIONS = [
    ("2.1. Research design and experimental framework", [
        "The experimental framework links three complementary investigation tracks (Fig. 3): Track I (Idea 1) benchmarks "
        "clean-trained baseline models across six AI paradigms; Idea 2A evaluates comparative sensitivity across one clean "
        "and 16 controlled degradation conditions; and Track II (Idea 2B) evaluates controlled input representations, "
        "training-only photometric augmentations, and a multiscale 1D-CNN architecture (HY03), supplemented by matched "
        "duplication and update-budget controls.",
        "All completed procedures reported in this manuscript follow frozen governance contracts, strict training-evaluation "
        "isolation, and label-free held-out inference. Planned stability and statistical validation procedures—including "
        "five-fold sensitivity analysis, leave-one-series-out (LOSO) evaluation, Reference Track reproduction, and "
        "cluster-aware inferential testing—are explicitly distinguished as prospective steps awaiting researcher authorization.",
    ]),
    ("2.2. Dataset and problem formulation", [
        "The empirical vehicle is the public krkCMd dataset [6], comprising 19,098 observations across four high-strength "
        "concrete series (CMd_0.28 and CMd_0.23 at two specimen ages), 3,183 unique physical location groups, and six "
        "self-healing observation stages (t1 = 0 to t6 = 28 days). High-resolution surface scans were acquired using an "
        "Epson Perfection V600 Photo flatbed scanner at 6,400 dpi (3.96875 um/px) [6]. Table 1 summarizes verified dataset "
        "characteristics.",
        "Each observation is represented by a 501-point ordered spatial intensity vector x_i = [x_i1, x_i2, ..., x_i501] "
        "with grayscale values in [0, 255], paired with the manual operator reference measurement y_i = MANwidth_i in "
        "micrometers (um) (Fig. 2). The regression task learns y_hat_i = f_theta(x_i) to approximate MANwidth_i. Precomputed "
        "benchmark columns (AEDwidth and DLMwidth) are excluded from predictor features to prevent target-proxy leakage, and "
        "MANwidth is treated as an operator reference measurement rather than error-free physical ground truth.",
    ]),
    ("2.3. Data integrity and grouped evaluation protocols", [
        "Because six repeated stages share the same physical crack location (Series + Image + Gridline), Stage cannot be "
        "treated as an independent grouping unit [6,34]. Two leakage-aware partitions are used (Fig. 4, Table 3). "
        "Protocol A defines a fixed grouped split of 12,216 training, 3,060 validation, and 3,822 test observations with "
        "zero physical-group overlap. Protocol B defines a three-fold out-of-fold (OOF) cross-validation grouped by "
        "Series + Image across all 19,098 observations, ensuring zero cross-fold physical group leakage.",
    ]),
    ("2.4. Multi-paradigm model registry and candidate selection", [
        "A total of 32 candidate models across six paradigm families were cataloged and screened for technical compatibility "
        "(Table 2): Classical ML and gradient boosting (ML01–ML07), Tabular deep learning (DL01–DL05), Tabular foundation "
        "models (FM01–FM04), Spatial signal regression (SG01–SG06), Custom and hybrid approaches (HY01–HY05), and Reference "
        "benchmarks (RF01–RF05). Compatibility screening identified hardware and architectural constraints—for example, "
        "TabPFN's 500-feature limit relative to 501-point profiles and MATLAB Deep Learning Toolbox dependencies for the "
        "pretrained DLM artifact—resulting in a deduplicated Protocol B roster of 22 unique approved pipelines (13 clean-trained "
        "Track I baselines and 11 Track II enhancement pipelines, with two shared pipelines).",
    ]),
    ("2.5. Model screening and hyperparameter optimization", [
        "Representative candidates from each compatible paradigm underwent bounded inner grouped cross-validation and "
        "hyperparameter optimization (HPO) under Protocol A training/validation partitions prior to Protocol B evaluation. "
        "All hyperparameters, preprocessing contracts, and random seeds were frozen prior to Protocol B execution to "
        "prevent post-hoc retuning.",
    ]),
    ("2.6. Controlled input degradation and robustness evaluation", [
        "To evaluate comparative robustness (Idea 2A), held-out clean profiles in each Protocol B fold are evaluated across "
        "one clean condition and 16 deterministic corrupted conditions (P01–P16) generated via fixed seeds and clipped to "
        "[0.0, 255.0] (Table 4). The 16 conditions span nine perturbation mechanisms: brightness shifts (+/-20, +/-40), "
        "contrast scaling (0.6, 0.8, 1.2), additive Gaussian noise (sigma = 5, 10), Gaussian smoothing (sigma = 1.0), "
        "gamma nonlinearity (0.7, 1.5), linear illumination gradient (+/-20), impulse salt-and-pepper noise (p = 0.02), "
        "spatial downsampling with linear interpolation (factor 4), and a combined shift-contrast-noise corruption. "
        "Perturbations operate strictly on extracted 1D profiles during held-out evaluation.",
    ]),
    ("2.7. Input representation and augmentation strategies", [
        "To investigate controlled enhancement (Idea 2B, Fig. 5), six deterministic per-profile representations were "
        "implemented without label access: raw intensities (RP00, dim 501), per-profile mean centering (RP01, dim 501), "
        "Standard Normal Variate normalization (RP02, dim 501), first spatial derivative (RP03, dim 501), Gaussian-smoothed "
        "first derivative (RP04, dim 501), and raw-plus-SNV concatenation (RP05, dim 1,002). Protocol B Track II evaluates "
        "RP00, RP02, and RP05.",
        "Training-only photometric augmentation policies (AU00–AU04) are generated strictly within each fold's training "
        "partition using PCG64 and SeedSequence isolation: no augmentation (AU00), uniform brightness shift in [-40, 40] "
        "(AU01), uniform contrast scaling in [0.6, 1.4] (AU02), Gaussian noise with uniform sigma in [0, 10] (AU03), and "
        "mixed contrast-brightness-noise with single final clipping (AU04). Held-out evaluation sets remain unaugmented.",
    ]),
    ("2.8. Hybrid architecture and controlled attribution", [
        "The custom HY03 v1.1 architecture (Fig. 6) processes 501-point profiles through a multiscale 1D-CNN branch "
        "(61,056 trainable parameters per branch) comprising parallel Conv1d stems (kernel sizes 3, 7, 15; 16 channels each) "
        "with GELU activation, concatenated (48 channels) and passed through Conv1d (k=5, 64 channels), MaxPool1d (k=2), "
        "Conv1d (k=3, 64 channels), a deterministic equivalent AdaptiveAvgPool1d (250->8), and a Linear (512->64) projection. "
        "Single-stream variants (HY03_SINGLE_RAW, HY03_SINGLE_SNV; 63,169 parameters) feed a 64->32->1 regression head; "
        "dual-stream concatenation (126,273 parameters) concatenates raw and SNV branch embeddings (128->32->1); and "
        "dual-stream gated fusion (132,481 parameters) computes a sigmoid gate g = Sigmoid(Linear(128->64)) to blend "
        "h_fused = g * h_raw + (1 - g) * h_snv.",
        "To isolate augmentation diversity from increased training sample count and optimizer update exposure, matched-size "
        "clean duplication controls (CD01, concatenating one exact clean copy) and optimizer-update-matched controls "
        "(AU04_UM01, matching total gradient updates via reduced epoch budgets) were designed and evaluated under M07D "
        "inner grouped cross-validation.",
    ]),
    ("2.9. Evaluation metrics and multi-objective model comparison", [
        "Predictive accuracy is quantified using Mean Absolute Error (MAE, primary metric in um), Root Mean Squared Error "
        "(RMSE), coefficient of determination (R-squared), and Lin's Concordance Correlation Coefficient (CCC) [36], "
        "alongside zero-width and positive-width subgroup errors and absolute error tolerance rates (+/-5, +/-10, +/-20, "
        "+/-50 um). MAPE is excluded because zero-width targets (MANwidth = 0 um) occur in the dataset. Both raw and "
        "nonnegative-clipped predictions are tracked, with raw OOF metrics serving as the primary comparison basis. "
        "Robustness is summarized via mean corrupted MAE across P01–P16, worst-condition MAE, clean-to-corrupted "
        "degradation, and Pareto frontier analysis over clean MAE versus mean corrupted MAE.",
    ]),
    ("2.10. Generalization and statistical validation plan", [
        "All procedures in Sections 2.1–2.9 correspond to the executed Protocol A and Protocol B benchmark pipeline "
        "(with formal researcher acceptance of Run 27 recovery closure pending). To assess stability beyond three-fold "
        "grouped CV, four prospective extensions are planned and not yet authorized for execution: (i) five-fold "
        "Series+Image sensitivity analysis, (ii) leave-one-series-out (LOSO) cross-series generalization across the four "
        "concrete series, (iii) Reference Track comparison against retrained DLM and faithful AED implementations, and "
        "(iv) cluster-aware inferential statistical testing accounting for repeated physical-group dependence [34,35].",
    ]),
]

TABLES = [
    ("Table 1. Verified characteristics of the krkCMd dataset [6].", [
        ["Attribute", "Verified Value"],
        ["Total observations", "19,098 profiles"],
        ["Input dimensionality", "501 ordered points (0–255 grayscale)"],
        ["Physical pixel size", "3.96875 µm/px (6,400 dpi scanner)"],
        ["Physical location groups", "3,183 (Series + Image + Gridline)"],
        ["Repeated stages", "6 stages (t1 = 0 to t6 = 28 days)"],
        ["Concrete series", "4 series (CMd_0.28, CMd_0.23; 2 & 20 mo)"],
        ["Target (MANwidth)", "0.0–813.59 µm (mean 148.88, median 119.06 µm)"],
    ]),
    ("Table 2. Representative AI model paradigms in the 32-candidate registry.", [
        ["Paradigm Family", "Code Range", "Protocol B Representatives"],
        ["Classical ML & Boosting", "ML01–ML07", "Extra Trees, RF, HistGB, XGB, LGBM, CatBoost"],
        ["Tabular Deep Learning", "DL01–DL05", "RealMLP (DL03), TabM (DL05)"],
        ["Tabular Foundation Models", "FM01–FM04", "TabICLv2 (FM03)"],
        ["Spatial Signal Regression", "SG01–SG06", "InceptionTime (SG03), MultiROCKET-HYDRA (SG06)"],
        ["Custom & Hybrid", "HY01–HY05", "HY03 v1.1 Multiscale 1D-CNN"],
        ["Reference Benchmarks", "RF01–RF05", "Dummy Mean (RF01), Linear Reg (RF02)"],
    ]),
    ("Table 3. Overview of leakage-aware evaluation protocols.", [
        ["Protocol", "Grouping Key", "Partition / Status"],
        ["Protocol A", "Series+Image+Gridline", "12,216 train / 3,060 val / 3,822 test (Completed)"],
        ["Protocol B", "Series + Image", "3-fold OOF across 19,098 rows (20/22 accepted; 22/22 Run 27 pending)"],
        ["5-Fold Sens.", "Series + Image", "5-fold grouped CV (Planned, not authorized)"],
        ["Protocol C", "Series (LOSO)", "4-series leave-one-out (Planned, not authorized)"],
    ]),
    ("Table 4. Controlled degradation (P01–P16) and enhancement strategies.", [
        ["Category", "Identifier", "Specification"],
        ["Degradation", "P01–P04, P08–P10", "Brightness (+/-20, +/-40), Contrast (0.6, 0.8, 1.2)"],
        ["Degradation", "P05–P07, P14", "Gaussian noise (5, 10), Smoothing (1.0), Impulse (0.02)"],
        ["Degradation", "P11–P13, P15–P16", "Gamma (0.7, 1.5), Gradient (20), Downsample (4x), Combined"],
        ["Representation", "RP00, RP02, RP05", "Raw (501), SNV (501), Raw+SNV Concat (1,002)"],
        ["Augmentation", "AU00–AU04", "None, Bright, Contrast, Noise, Mixed (train-only)"],
        ["Attribution", "CD01, AU04_UM01", "1x Clean duplication; Update-matched budget (M07D)"],
    ]),
]

CAPTIONS = {
    1: "Fig. 1. Conceptual concrete crack inspection pipeline highlighting AI-based crack width estimation from brightness profiles as the primary experimental scope.",
    2: "Fig. 2. Brightness-profile regression formulation showing actual krkCMd spatial intensity profiles (left) and clean versus perturbed profile input (right).",
    3: "Fig. 3. Overall research framework linking multi-paradigm benchmarking (Idea 1), comparative robustness evaluation (Idea 2A), and controlled enhancement (Idea 2B).",
    4: "Fig. 4. Leakage-aware grouped partitioning (Protocol A and Protocol B) and 17-condition held-out robustness evaluation workflow.",
    5: "Fig. 5. Controlled enhancement and attribution design isolating input representation, training-only augmentation diversity, sample duplication, and optimizer update exposure.",
    6: "Fig. 6. Conceptual architecture of the HY03 v1.1 multiscale 1D-CNN variants verified against source implementation.",
}

OTHER_SECTIONS = [
    ("3. Results", [
        "[DRAFT PLACEHOLDER — INTRODUCTION_FOCUSED_NO_RESULTS: Per MAN-03 checkpoint policy, numerical model performance results are intentionally withheld from the main manuscript pending formal benchmark closure and inferential statistical validation. Verified preliminary descriptive results from Run 25 and Run 27 are maintained separately in the researcher review companion.]",
    ]),
    ("4. Discussion", [
        "[DRAFT EDITORIAL OUTLINE — Pending Final Results]",
        "4.1. Interpretation of comparative multi-paradigm performance: Discuss why tree-based, tabular deep learning, foundation, or spatial signal models exhibit distinct clean-input behavior on 501-point spatial profiles.",
        "4.2. Clean accuracy versus robustness trade-offs: Examine whether clean-input accuracy predicts robustness under controlled photometric, noise, and spatial degradations, and interpret the Pareto frontier.",
        "4.3. Comparison with previous studies: Contrast findings with analytical AED [14], DLM [5], 2D segmentation post-processing [3], and general tabular benchmarks [20,26].",
        "4.4. Effects of representation, augmentation, and controlled attribution: Interpret how SNV/concatenation, training-only photometric augmentation, and HY03 fusion behave once sample duplication and update budgets are controlled.",
        "4.5. Limitations, generalization, and future research: Address scanner-only acquisition, synthetic 1D perturbation limits, operator reference uncertainty, and planned 5-fold, LOSO, and cluster-aware statistical testing.",
    ]),
    ("5. Conclusions", [
        "[DRAFT PLACEHOLDER: Conclusions will be drafted after final benchmark acceptance, planned sensitivity analyses (5-fold and LOSO), and cluster-aware statistical validation are completed. No performance superiority or statistical significance claims are made at this stage.]",
    ]),
]

DECLARATIONS = [
    ("CRediT authorship contribution statement", "Nur Ridho Abdurrahmansyah: Conceptualization, Methodology, Investigation, Data curation, Writing – original draft, Visualization. (Provisional; subject to researcher confirmation.)"),
    ("Declaration of competing interest", "TBD — Provisional statement awaiting researcher confirmation regarding any competing financial interests or personal relationships."),
    ("Declaration of generative AI use", "During the preparation of this manuscript draft, generative AI assistance was used for literature organization, structural drafting, language refinement, and automated document formatting. All scientific claims, citations, and methodological descriptions were verified against repository sources, and the author retains full responsibility for the content."),
    ("Data availability", "The krkCMd dataset used as the empirical vehicle in this study is publicly available via Zenodo (https://zenodo.org/records/14568863) and described in [6]. Availability of research scripts and supplementary artifacts will be determined upon manuscript finalization."),
    ("Funding", "TBD."),
    ("Acknowledgements", "TBD."),
]

REFERENCES = [
    "[1] J. Deng, A. Singh, Y. Zhou, Y. Lu, V.C.-S. Lee, Review on computer vision-based crack detection and quantification methodologies for civil structures, Constr. Build. Mater. 356 (2022) 129238. https://doi.org/10.1016/j.conbuildmat.2022.129238.",
    "[2] A. Mohammad, Z. Nasrabadi, A. Mirjalili, A focused review of recent advances in deep learning and computer vision for concrete crack detection and measurement, Discov. Civ. Eng. 3 (2026) 230. https://doi.org/10.1007/s44290-026-00618-4.",
    "[3] I.H. Pradhan, R. Sarlo, A calibrated post-processing layer for tolerance-compliant crack-width measurement, Sensors 26 (2026) 5853. https://doi.org/10.3390/s26185853.",
    "[4] H. Guo, J. Wang, Z. Chen, Y. Dong, J.-G. Dai, Evaluating the effects of visual AI measurement uncertainty on Bayesian structural durability assessment, Reliab. Eng. Syst. Saf. (2026) 113459. https://doi.org/10.1016/j.ress.2026.113459.",
    "[5] J. Jakubowski, K. Tomczak, Deep learning metasensor for crack-width assessment and self-healing evaluation in concrete, Constr. Build. Mater. 422 (2024) 135768. https://doi.org/10.1016/j.conbuildmat.2024.135768.",
    "[6] J. Jakubowski, K. Tomczak, Dataset for developing deep learning models to assess crack width and self-healing progress in concrete, Sci. Data 12 (2025) 165. https://doi.org/10.1038/s41597-025-04485-z.",
    "[7] H. Bae, Y.-K. An, Computer vision-based statistical crack quantification for concrete structures, Measurement 211 (2023) 112632. https://doi.org/10.1016/j.measurement.2023.112632.",
    "[8] M.A. Nyathi, J. Bai, I.D. Wilson, Deep learning for concrete crack detection and measurement, Metrology 4 (2024) 66–81. https://doi.org/10.3390/metrology4010005.",
    "[9] M. Carrasco, G. Araya-Letelier, R. Velázquez, P. Visconti, Image-based automated width measurement of surface cracking, Sensors 21 (2021) 7534. https://doi.org/10.3390/s21227534.",
    "[10] M. Su, J. Wan, Q. Zhou, R. Wang, Y. Xie, H. Peng, Utilizing pretrained convolutional neural networks for crack detection and geometric feature recognition in concrete surface images, J. Build. Eng. (2024) 111386. https://doi.org/10.1016/j.jobe.2024.111386.",
    "[11] G. Xu, Y. Zhang, Q. Yue, X. Liu, A deep learning framework for real-time multi-task recognition and measurement of concrete cracks, Adv. Eng. Inform. (2025) 103127. https://doi.org/10.1016/j.aei.2025.103127.",
    "[12] Z. Duan, Z. Cai, Q. Li, Y. Liu, Y. Mao, X. Zhou, Adaptive deep learning framework for crack contour recognition and dimensional measurement in concrete structures, Constr. Build. Mater. (2026) 145400. https://doi.org/10.1016/j.conbuildmat.2026.145400.",
    "[13] D. Xiao, G. Wang, K. Wang, S. Liu, G. Shang, Q.-A. Wang, X. Fan, M. Hu, R. Liu, G. Chen, Z. Chen, Intelligent measurement of concrete crack width based on U-Net deep learning and binocular vision 3D reconstruction, Appl. Sci. 16 (2026) 2355. https://doi.org/10.3390/app16052355.",
    "[14] K. Tomczak, J. Jakubowski, P. Fiołek, Method for assessment of changes in the width of cracks in cement composites with use of computer image processing and analysis, Stud. Geotech. Mech. 39(4) (2017) 73–80. https://doi.org/10.1515/sgem-2017-0017.",
    "[15] L. Breiman, Random forests, Mach. Learn. 45(1) (2001) 5–32. https://doi.org/10.1023/A:1010933404324.",
    "[16] P. Geurts, D. Ernst, L. Wehenkel, Extremely randomized trees, Mach. Learn. 63(1) (2006) 3–42. https://doi.org/10.1007/s10994-006-6226-1.",
    "[17] T. Chen, C. Guestrin, XGBoost: A scalable tree boosting system, in: Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discov. Data Min., 2016, pp. 785–794. https://doi.org/10.1145/2939672.2945399.",
    "[18] G. Ke, Q. Meng, T. Finley, T. Wang, W. Chen, W. Ma, Q. Ye, T.-Y. Liu, LightGBM: A highly efficient gradient boosting decision tree, Adv. Neural Inf. Process. Syst. 30 (2017) 3146–3154.",
    "[19] L. Prokhorenkova, G. Gusev, A. Vorobev, A.V. Dorogush, A. Gulin, CatBoost: Unbiased boosting with categorical features, Adv. Neural Inf. Process. Syst. 31 (2018) 6638–6648.",
    "[20] L. Grinsztajn, E. Oyallon, G. Varoquaux, Why do tree-based models still outperform deep learning on tabular data?, Adv. Neural Inf. Process. Syst. 35 (2022) 507–520.",
    "[21] Y. Gorishniy, I. Rubachev, V. Khrulkov, A. Babenko, Revisiting deep learning models for tabular data, Adv. Neural Inf. Process. Syst. 34 (2021) 18932–18943.",
    "[22] D. Holzmüller, L. Grinsztajn, I. Steinwart, Better by default: Strong pre-tuned MLPs and boosted trees on tabular data, arXiv preprint arXiv:2407.04491 (2024).",
    "[23] Y. Gorishniy, A. Kotelnikov, A. Babenko, TabM: Advancing tabular deep learning with parameter-efficient ensembling, in: Int. Conf. Learn. Represent. (ICLR), 2025.",
    "[24] N. Hollmann, S. Müller, L. Purucker, A. Krishnakumar, M. Körfer, S.B. Hoo, R.T. Schirrmeister, F. Hutter, Accurate predictions on small data with a tabular foundation model, Nature 637 (2025) 319–326. https://doi.org/10.1038/s41586-024-08328-6.",
    "[25] J. Qu, D. Holzmüller, G. Varoquaux, M. Le Morvan, TabICLv2: A better, faster, scalable, and open tabular foundation model, arXiv preprint (2026).",
    "[26] N. Erickson, L. Purucker, A. Tschalzev, D. Holzmüller, P.M. Desai, D. Salinas, F. Hutter, TabArena: A living benchmark for machine learning on tabular data, arXiv preprint (2025).",
    "[27] C.W. Tan, C. Bergmeir, F. Petitjean, G.I. Webb, Time series extrinsic regression: Predicting numeric values from time series data, Data Min. Knowl. Discov. 35 (2021) 1032–1060. https://doi.org/10.1007/s10618-021-00745-9.",
    "[28] A. Dempster, F. Petitjean, G.I. Webb, ROCKET: Exceptionally fast and accurate time series classification using random convolutional kernels, Data Min. Knowl. Discov. 34 (2020) 1454–1495. https://doi.org/10.1007/s10618-020-00701-z.",
    "[29] C.W. Tan, A. Dempster, C. Bergmeir, G.I. Webb, MultiRocket: Multiple pooling operators and transformations for fast and effective time series classification, Data Min. Knowl. Discov. 36 (2022) 1623–1646. https://doi.org/10.1007/s10618-022-00844-1.",
    "[30] H. Ismail Fawaz, B. Lucas, G. Forestier, C. Pelletier, D.F. Schmidt, J. Weber, G.I. Webb, L. Idoumghar, P.-A. Muller, F. Petitjean, InceptionTime: Finding AlexNet for time series classification, Data Min. Knowl. Discov. 34 (2020) 1936–1962. https://doi.org/10.1007/s10618-020-00710-y.",
    "[31] D. Hendrycks, T. Dietterich, Benchmarking neural network robustness to common corruptions and perturbations, in: Int. Conf. Learn. Represent. (ICLR), 2019.",
    "[32] M. Chatzidakis, G.A. Botton, Towards calibration-invariant spectroscopy using deep learning, Sci. Rep. 9 (2019) 2126. https://doi.org/10.1038/s41598-019-38482-1.",
    "[33] C. Yan, A review on spectral data preprocessing techniques for machine learning and quantitative analysis, iScience (2025) 112759. https://doi.org/10.1016/j.isci.2025.112759.",
    "[34] D.R. Roberts, V. Bahn, S. Ciuti, M.S. Boyce, J. Elith, G. Guillera-Arroita, S. Hauenstein, J.J. Lahoz-Monfort, B. Schröder, W. Thuiller, D.I. Warton, B.A. Wintle, F. Hartig, C.F. Dormann, Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure, Ecography 40 (2017) 913–929. https://doi.org/10.1111/ecog.02881.",
    "[35] J.M. Bland, D.G. Altman, Agreement between methods of measurement with multiple observations per individual, J. Biopharm. Stat. 17(4) (2007) 571–582. https://doi.org/10.1080/10543400701329422.",
    "[36] L.I. Lin, A concordance correlation coefficient to evaluate reproducibility, Biometrics 45(1) (1989) 255–268. https://doi.org/10.2307/2532051.",
]
