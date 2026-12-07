---
paper_id: "LIT-015"
original_filename: "2019 Ridge regression combined with model complexity analysis for near infrared (NIR) spectroscopic model updating.pdf"
original_relative_path: "papers/2019 Ridge regression combined with model complexity analysis for near infrared (NIR) spectroscopic model updating.pdf"
original_pdf_sha256: "3ab3c6d96991e8b74f5c5deb3108be9d649ac46c2bd72d75ce47dd594241c6bb"
title: "Ridge regression combined with model complexity analysis for near infrared (NIR) spectroscopic model updating"
authors: "Feiyu Zhang"
year: 2019
journal_or_conference: "Chemometrics and Intelligent Laboratory Systems"
doi: "10.1016/j.chemolab.2019.103896"
pdf_page_count: 9
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

Contents lists available at ScienceDirect

Chemometrics and Intelligent Laboratory Systems

journal homepage: www.elsevier.com/locate/chemometrics

Ridge regression combined with model complexity analysis for near infrared
(NIR) spectroscopic model updating

Feiyu Zhang, Ruoqiu Zhang, Wenming Wang, Wuye Yang, Long Li, Yinran Xiong, Qidi Kang,
Yiping Du *

Shanghai Key Laboratory of Functional Materials Chemistry, School of Chemistry & Molecular Engineering, East China University of Science and Technology, Shanghai,
200237, PR China

A R T I C L E I N F O

A B S T R A C T

Near infrared (NIR) calibration models can be used to predict those samples that fall into the calibration domain.
However, unmodeled sources of variance within new samples, such as instrumental drift and sample variations,
would result in unreliable predictions of product properties. In this case, the model updating approach will be
very important. It involves the recalculation of model coefﬁcients with the addition of a few new samples to the
original calibration samples. Considering the cost of collecting new samples and their reference measurements,
normally few samples are used for model updating. Therefore, it is necessary to balance the mutual importance of
old and new samples by weighting the new samples. Compared with the weight of new samples, the model
parameter in the regression method has much more inﬂuence on the performance of an updated model. The bias/
variance tradeoff (L curve) has been applied to the selection of the model parameter. However, this approach
contains a degree of subjectivity and does not always obtain satisfactory models. To solve the model selection
problem, a new method named model complexity analysis (MCA) was proposed in this work. According to MCA,
the 2-norm of the regression coefﬁcients vector of an updated model (

Keywords:
Near infrared (NIR)
Model updating
Model complexity analysis
2-Norm

����β*��j2) should be smaller than that of the

����β
��j2). The ratio of
����β*��j2 over
����β
��j2 was deﬁned as ε, which should be in the range of 0–1. For a
given value of ε, the model parameter can be uniquely determined by the following equation:

original model (

����β*��j2 �ε�
����β
��j2ÞÞ.
The inﬂuence of the number of new samples and their representativity on the selection of ε was studied. In this
work, ridge regression (RR) was used for model updating, because it is a regression method based on 2-norm
constraint. Results show that the proposed method based on MCA could select a reliable RR parameter. RR-
MCA shows excellent performance on three NIR datasets used in this work.

minðabsð

1. Introduction

Near-infrared (NIR) spectroscopy has been widely used in agricultural
[1–4], petrochemical [5,6] and pharmaceutical [7–11] in the past few
decades, and has been proved to be a rapid, low-cost and non-destructive
analysis method [12]. Because of the low sensitivity and the serious
overlap of NIR spectral bands due to different components, some multi-
variate calibration methods, such as partial least squares (PLS) [13,14]
and principal components regression (PCR) [15] are usually used to build
multivariate calibration models in NIR spectral analysis. The develop-
ment of a reliable and accurate calibration model tends to be
time-consuming and costly. Therefore, it is of great necessity to maintain
the predictive performance of a model. However, there exist many

* Corresponding author.
E-mail address: yipingdu@ecust.edu.cn (Y. Du).

worrying situations in which a pre-built calibration model would become
invalid because of the differences in the spectra measured, including
baseline drifts, wavelength drifts and absorbance ﬂuctuations. New
sources of data variation, which are not incorporated into the calibration
model, will result in unreliable determination of the product properties
for some samples [16]. Some possible strategies could be used for the
model maintenance, including preprocessing, prediction correction,
spectral standardization and model updating. Some preprocessing
methods like derivatives and multiplicative scatter correction (MSC) [17]
could reduce the spectral ﬂuctuations. Prediction correction methods,
including simple univariate slope and bias correction (SBC) [18] and
systematic prediction error correction (SPEC) [19], maintain the model
performance by correcting the predictions. Spectral standardization

https://doi.org/10.1016/j.chemolab.2019.103896
Received 2 July 2019; Received in revised form 6 September 2019; Accepted 12 November 2019
Available online 13 November 2019
0169-7439/© 2019 Elsevier B.V. All rights reserved.
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: physical PDF page 001: 38 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 002

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

methods aim to transform the spectra measured on the secondary in-
strument into their corresponding spectra as if they were measured on
the primary instrument. Various spectral standardization methods have
been proposed [20–33], among which direct standardization (DS) [20]
and piecewise direct standardization (PDS) [20,34–37] are commonly
used. Model updating methods involve the recalculation of model co-
efﬁcients with the addition of a few new samples to the original cali-
bration samples. This study considers model updating for maintenance.

Because only few samples are used for model updating, it is necessary
to balance the mutual importance of old and new samples. Stork and
Kowalski [38] proposed a weighting scheme, in which the new samples
are weighted when they are incorporated into the calibration set. Capron
et al. [16] found that the weight of new samples has less importance than
the number of these samples and their representativity. Methods of
selecting representative samples lead to better results than the other
ones. Several linear regression methods can be used to update a model,
such as PLS, ridge regression (RR) and least absolute shrinkage and se-
lection operator (LASSO). Kalivas et al. [39,40] have used RR and LASSO
for calibration maintenance and transfer in a Tikhonov regularization
(TR) based method.

Compared with the weight of new samples, the model parameter in
PLS, RR or LASSO has much more inﬂuence on the performance of an
updated model. In the TR approach, the bias/variance tradeoff (L curve)
was applied for the selection of the model parameter. However, this
approach contains a degree of subjectivity and does not always obtain
satisfactory models. To solve the model selection problem, a new method
named model complexity analysis (MCA) was proposed in this work.
According to MCA, the 2-norm of the regression coefﬁcients vector of an
updated model (

����β*��j2) should be smaller than that of the original model
(

����β
��j2). The ratio of
����β*��j2 over
����β
��j2 was deﬁned as ε, which should be in
the range of 0–1. For a given value of ε, the model parameter can be
uniquely determined by the following equation:

����β*��j2 �ε�
����β
��j2ÞÞ

minðabsð

The inﬂuence of the number of new samples and their representa-
tivity on the selection of ε was studied. RR was used in this work for
model updating, because it is a regression method based on 2-norm
constraint.

2. Theory and algorithm

Assume Xðnc �pÞ is the spectra of calibration samples and Xnewðns �pÞ
is the spectra of standard samples. yðnc �1Þ and ynewðns �1Þ are the
observed property values of calibration and standard samples, respec-
tively.

In NIR spectral quantitative analysis, a multivariate linear regression
is usually built between X and y as Eq. (1).

y ¼ Xβ þ e
(1)

where, vector βðp �1Þ contains the model regression coefﬁcients and
vector eðnc �1Þ indicates the errors. Several methods can be used to build
the above multivariate linear model, such as PLS, RR and LASSO. In this
work, RR was studied, which solves Eq. (1) by:

�����Xβ �y
��j2
2 þ α
����β
��j2
2
�
(2)

min

The built model can be used to predict the samples that fall into the
calibration domain. When there exist new sources of variance in
incoming samples, the original model should be updated. Model
updating consists of adding new samples into the calibration samples to
build a new model. Because only few new samples are added, their
weight compared to that of samples already included in the model
might be too low. So, it’s necessary to give a higher weight to the new
samples. According to the weighting scheme proposed by Stork and
Kowalski, new samples are weighted when they are incorporated into

the calibration set:

�
X
λXnew

�
ycomb ¼

�
y
λynew

�
(3)

Xcomb ¼

where, λ is a weight value. Then, Eq. (1) turns into Eq. (4) (ignoring the e
term).

�
y
λynew

�
¼

�
X
λXnew

�
β*
(4)

where, β* represents the updated model coefﬁcients. The corresponding
RR solution turns from Eq. (2) to Eq. (5).

�����Xβ* �y
��j2
2 þ λ
����Xnewβ* �ynew
��j2
2 þ α
����β*��j2
2
�
(5)

min

From Eq. (5), it can be seen that two parameters exist in the RR so-
lution to the model updating problem. Ref [39] shows that compared
with the weight λ, the RR model parameter α has much more effects on
the performance of the updated model.

According to Eq. (1), the prediction of a single spectrum can be
expressed as:

����xi
��j2 *
����β
��j2 * cosðθÞ
(6)

byi ¼ xi

Tβ ¼

�����
��j2 signiﬁes the 2-norm. xi represents a single spectrum and byi is
the prediction of xi. θ is the angle between vector xi and β. Eq. (7) can be
obtained from Eq. (6).

where,

����

����xi

����j2cos
�
θ

�
¼ yi �ye
����β
��j2
(7)

����xi
��j2cosðθÞ is the projec-

where, ye signiﬁes the largest allowable error.

tion value of xi on vector β and yi�ye

jjβjj2 is the allowable variation range of the

projection value under model β. Hence, the calibration model would be
more sensitive to spectral variations with the increase of

����β
��j2. On the

����β
��j2 could expand the application scope
of the calibration model. For the model updating problem, the updated
model should be applicable to both odd and new samples, which means
that the application scope has been expanded. Hence, the 2-norm of the
new model (

contrary, reducing the value of

����β*��j2) should be smaller than that of the original model

����β
��j2). Then, a value of ε is deﬁned as Eq. (8), which is the ratio of
����β*��j2
over

(

����β
��j2. Because
����β*��j2 is smaller than
����β
��j2, the value of ε should be in
the range of 0 and 1.

����β*��j2
����β
��j2

�
0 < ε < 1
�
(8)

ε ¼

Then, the RR solution to the model updating problem can be
expressed as Eq. (5) and Eq. (9). The “abs” term in Eq. (9) signiﬁes the
absolute value of a number. The properties of ε have been researched and
would be shown in section 4. Eq. (9) is the result of model complexity
analysis (MCA) for the model updating problem.

����β*��j2 �ε�
����β
��j2ÞÞ
(9)

minðabsð

In this study, RR combined with MCA (RR-MCA) was studied for
model updating. In fact, PLS and LASSO can collaborate with MCA as
well. The reason why RR was chosen here is that RR is a regression
method based on 2-norm constraint, which makes the function of

����β
��j2
versus α monotonic and continuous. For PLS, the function of

����β
��j2 versus
the number of latent variables (LVs) is monotonic but not continuous. For
LASSO, the function of

����β
��j2 versus α is continuous but may not be
monotonic since it is a regression method based on 1-norm constraint.
Thus, it would be better to use RR to collaborate with MCA for model
updating.

2
```

[EXTRACTION_LIMITATION: physical PDF page 002: 230 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 003

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

3. Dataset descriptions

3.1. Tablet dataset

This publicly available dataset was downloaded from http://www.ei
genvector.com/data/tablets/index.html. It consists of 655 pharmaceu-
tical tablet samples (155 calibration samples, 40 validation samples and
460 test samples) measured on two Multitab spectrometers (FossNIR-
systems, Silverspring, MD) in the transmittance mode from 600 to
1898 nm with an interval of 2 nm. The assay values of the active ingre-
dient ranged from 151.6 to 239.1 mg.

In this study, the spectral region between 600 and 1638 nm was used
for subsequent data analysis. After mixing the calibration, validation and
test samples, outlier detection was implemented using Monte-Carlo cross
validation [41]. 22 possible outliers (no. 204, 206, 150, 489, 19, 122,
508, 127, 537, 126, 536, 340, 485, 437, 541, 149, 562, 52, 290, 530,
129, 125) were eliminated. After sorting the observed property (y) values
of remaining 633 samples in ascending order, 317 odd-numbered sam-
ples serve as the calibration samples and 316 even-numbered samples
serve as validation samples.

3.2. Ternary mixture dataset

98 samples composed of decahydronaphthalene, butyl acetate and
hexyl alcohol were prepared, according to a ternary mixture design. The
mass fraction of decahydronaphthalene, ranging from 5.54 to 100 (%),
was studied in this work. The NIR spectra were acquired on two micro
NIR spectrometers, an INSION spectrometer (INSION Co., Germany) and
a BWTEK spectrometer (B&WTEK Co., USA). The spectra obtained on
INSION were in the range of 894.2–1942.6 nm with 128 data points,
while BWTEK spectrometer produced spectra between 876.04 and
1711.2 nm with 511 data points. The INSION spectrometer was selected
as the primary instrument, while the other as the secondary instrument.
The spectral region between 894.2 and 1701.3 nm was used for further
study, containing 99 wavelength points on the primary instrument and
501 wavelength points on the secondary instrument. A linear interpola-
tion was subsequently implemented on the secondary spectra to ensure
that the primary and secondary spectra have the same number of data
points.

After sorting the observed property (y) values in ascending order, 49
odd-numbered samples serve as the calibration samples, while 49 even-
numbered samples serve as the validation samples.

3.3. Corn dataset

The corn dataset of 80 samples was downloaded from http://www.ei
genvector.com/data/Corn/index.html. The spectra were scanned on
three different NIR spectrometers in the range of 1100–2498 nm (700
points) with an interval of 2 nm. The spectra obtained on m5 (primary

Fig. 1. NIR spectra of a representative tablet sample measured on the primary
(solid line) and secondary (dashed line) instrument.

Fig. 2. Plot of the RMSEV2 values obtained by RR models updated by
different numbers of standard samples. The standard samples were
selected by KS from the calibration set. Here, the RR parameter α is set to
that of the original RR model (6.58e-4).

instrument) and mp5 (secondary instrument) were used for research and
protein was the prediction property studied in this work.

After sorting the observed property (y) values in ascending order, 40

Table 1
PLS and RR models built on the primary instrument for the tablet, ternary mixture and corn dataset.

Dataset
N
Method
LVs=α
��jβjj2
RMSECV
RMSEV1
RMSEV2

Tablet
317
PLS
14
511.4
2.4�0.3
2.3
27.2
RR
6.58e-4
580.0
2.3�0.3
2.2
17.8
Ternary mixture
49
PLS
9
164.0
0.70�0.30
0.74
11.88
RR
9.33e-5
167.3
0.69�0.32
0.72
12.22
Corn
40
PLS
14
130.8
0.143�0.044
0.125
1.117
RR
3.27e-6
141.7
0.141�0.042
0.117
1.134

N: The number of calibration samples.
LVs: The number of latent variables in PLS.
α: The 2-norm constraint in RR.
��jβjj2: The 2-norm of regression coefﬁcients of PLS or RR.
RMSECV: The root mean square error of Monte-Carlo cross validation.
RMSEV1: The root mean square error of prediction of validation samples that measured on the primary instrument.
RMSEV2: The root mean square error of prediction of validation samples that measured on the secondary instrument.

3
```

[EXTRACTION_LIMITATION: physical PDF page 003: 10 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 1

| Dataset | N | Method | LVs=α | <br>jβjj<br>2 | RMSECV | RMSEV1 | RMSEV2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tablet | 317 | PLS | 14 | 511.4 | 2.40.3 | 2.3 | 27.2 |
|  |  | RR | 6.58e-4 | 580.0 | 2.30.3 | 2.2 | 17.8 |
| Ternary mixture | 49 | PLS | 9 | 164.0 | 0.700.30 | 0.74 | 11.88 |
|  |  | RR | 9.33e-5 | 167.3 | 0.690.32 | 0.72 | 12.22 |
| Corn | 40 | PLS | 14 | 130.8 | 0.1430.044 | 0.125 | 1.117 |
|  |  | RR | 3.27e-6 | 141.7 | 0.1410.042 | 0.117 | 1.134 |

## PDF Page 004

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

odd-numbered samples serve as the calibration samples and 40 even-
numbered samples serve as the validation samples.

3.4. Data analysis

The primary spectra of calibration samples were used to build the
multivariate calibration model. The model parameters in RR and PLS
were optimized by Monte-Carlo cross validation [42]. Table 1 shows the
PLS and RR models built on the primary instrument for the tablet, ternary
mixture and corn dataset. The validation samples were used to evaluate
the performance of calibration and model updating. The standard sam-
ples for model updating were selected from calibration samples measured

on the secondary instrument by Kennard-Stone (KS) algorithm [43].

The root mean square error (RMSE) was used for model evaluation,
which is calculated by:

s

ﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃﬃ
Pn

2

i¼1ðbyi �yiÞ

RMSE ¼

n

where, byi and yi are the prediction and reference value of ith sample,
respectively. n signiﬁes the number of samples. The RMSE of calibration
samples measured on the primary instrument is denoted as RMSEC. The
RMSE of cross validation during model optimization is denoted as
RMSECV. RMSEV1 and RMSEV2 are used as the RMSE values for

Fig. 3. The impact of weight on model updating with 6 tablet standard samples selected from calibration set by KS. (a) RMSEV2 versus α under different
values of weight(1, 10, 50, 100 and 500). (b) Heat image of RMSEV2 under different values of λ (0.1~1000) and α (10�7~1000).

4
```

[EXTRACTION_LIMITATION: physical PDF page 004: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 005

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

Fig. 4. (a)Plot of RMSEV2 values versus α under different numbers (4–15) of

����β*��j2 of optimal models with smallest RMSEV2
values under the corresponding number of standard samples. The red line sig-
niﬁes the

standard samples. (b) The

����β
��j2 of the original calibration model.

validation samples measured on the primary and secondary instrument,
respectively.

X, y, Xnew and ynew are mean centered to respective means. This local
centering approach has been shown to provide improved modeling per-
formance [39,44,45]. Validation samples measured on the primary in-
strument are mean centered to the mean of X. Validation samples
measured on the secondary instrument are mean centered to the mean of
Xnew.

All the programs were written on Spyder 3.2.4 using python 2.7.

4. Results and discussions

4.1. Tablet dataset

Fig. 1 plots the spectra of a representative tablet sample measured on
two different instruments. Large differences can be observed in the range
of 600–800 nm and there are differences in some other regions. These
differences would invalidate the calibration model built on the primary
instrument when it is applied to the spectra measured on the secondary
instrument. Without model updating, the RMSEV1 and RMSEV2 ob-
tained by RR were 2.2 and 17.8, respectively. Large predictions errors
would be caused when predicting the incoming samples with new
sources of variances. Hence, it is of great necessity to update the original
calibration model to ﬁt the new variances. In this study, RR combined
with model complexity analysis was used for updating just as shown in
Eq. (5) and Eq. (9).

Fig. 2 is the plot of RMSEV2 values obtained by RR models updated by
different numbers of standard samples. With the increase of the number
from 1 to 6, the RMSEV2 value kept decreasing. However, further in-
crease of the number increased the prediction error. This might be
explained by that the samples later selected by KS are less representative
than those ﬁrstly selected. The addition of less representative samples
would inﬂuence the local centering procedure, which might increase the
prediction error. Thus, it is of great necessity to ensure the representa-
tivity of standard samples, which would be further interpreted in Fig. 6.
Kalivas et al. used 4 standard samples to update the calibration model for
the corn dataset in their publications [39,40]. Fig. 2 shows that 6
representative standard samples are better for model updating for the
tablet dataset. This number may differ from one dataset to another.
Generally, 6 representative standard samples are enough for model
updating. In this study, 6 standard samples were used in all the three

Fig. 5. Coefﬁcients of the original model (β) and new model (β*) updated by 6 standard samples, which were selected by KS from calibration samples
measured on secondary instrument.

5
```

[EXTRACTION_LIMITATION: physical PDF page 005: 12 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 006

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

datasets.

There are two parameters in Eq. (5), weight λ and RR parameter α.
Fig. 3(a) plots RMSEV2 values versus α under different values of weight
(1, 10, 50, 100 and 500) when 6 tablet standard samples were used for
model updating. The standard samples were selected by KS from cali-
bration samples measured on secondary instrument. Fig. 3(a) shows that
the RMSEV2 value of the optimal model decreased when the weight
increased from 1 to 10. Further increase of the weight had little inﬂuence
on the performance of the updated model. Fig. 3(b) is the heat image of
RMSEV2 under different values of λ (0.1–1000) and α (10�7–1000).

Fig. 6. The ε values of optimal models updated by different numbers of
standard samples. The sampling of standard samples was repeated ﬁve
times by different methods. ‘KS’ means selecting the most representative
samples by KS. ‘KS reverse’ means sorting the calibration samples by KS
algorithm and selecting the least representative samples in a reverse di-
rection. ‘Random1’, ‘Random2’ and ‘Random3’ mean randomly selecting
the standard samples. The numpy seeds in python were set to 1, 2 and 3,
respectively.

Results indicate that the RR parameter α is the major factor that in-
ﬂuences the results of updating, while the weight has little inﬂuence as
long as it is set to a relatively large value. Hence, the focus of this study is
to research on the selection of α. In this work, λ is set to the number of
calibration samples.

Fig. 4(a) plots the RMSEV2 values versus α under different numbers
(4–15) of standard samples. Fig. 4(b) shows the

����β*��j2 of optimal models
with smallest RMSEV2 values under the corresponding number of stan-
dard samples. It can be observed that the

����β*��j2 of the optimal models are

����β
��j2 of the original model, demonstrating the rationality
of Eq. (7) and Eq. (8) in section 2. Fig. 5 shows the coefﬁcients of the
original model (β) and new model (β*) updated by 6 standard samples,
which were selected by KS from calibration samples measured on sec-
ondary instrument. The shape of β* and β are similar, but the absolute
values of coefﬁcients of β* are smaller than those of β. That’s why

all smaller than

����β*��j2
is smaller than

����β
��j2. Hence, the ratio of
����β*��j2 over
����β
��j2, ε in Eq. (8),
should be in the range of 0–1.

Fig. 6 plots the ε values of optimal models updated by different
numbers of standard samples. The sampling of standard samples was
repeated ﬁve times by different methods, including ‘KS’ to select the most
representative samples, ‘KS reverse’ to select the least representative
samples in the reverse direction and 3 random samplings. The numpy
seeds in python were set to 1, 2 and 3, respectively, corresponding to
‘Random1’, ‘Random2’ and ‘Random3’. It can be seen in Fig. 6 that the
representativity of the standard samples has great inﬂuence on the ε
values of optimal updated models. The number of standard samples is the
other inﬂuence. The two main inﬂuences in model updating procedure
has been observed in Ref. [16]. The curves of ‘KS’ and ‘KS reverse’ show
that the number of standard samples has less importance than their
representativity on model updating. In this study, 6 standard samples
were used for model updating. Just as shown above, it is necessary to
ensure the representativity of the standard samples. The selection of new
samples for model updating has been studied [16]. Using the reference
method to analyze samples is usually time consuming and expensive. In
that case it is preferred to select only a few samples from the new
incoming set. Selection of samples must rely on information carried by
the spectra as the y values are unknown. Methods like KS and Duplex

Fig. 7. Six standard samples selected by ‘KS’ (blue, solid) and ‘KS reverse’ (red, dashed).

6
```

[EXTRACTION_LIMITATION: physical PDF page 006: 43 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 007

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

algorithm [46] can be used to select a few representative standard
samples and then using the reference method to analyze them. Fig. 7
plots the spectra of 6 standard samples selected by ‘KS’ and ‘KS reverse’,
indicating that representative samples should cover a wide region. To a
certain extent, the spectra of the samples can be used to judge whether
they have representativity. Fig. 6 shows that the ε value can be set to a
relatively large value when the standard samples are representative.
Otherwise, ε can be set to a relatively small value.

����β*��j2 �ε�
����β
��j2Þ versus α under
different values of ε (0.5–0.9) when 6 standard samples selected by KS
were used for model updating. Once a value of ε is given, α can be
optimized to a certain value according to Eq. (9). Thus, two parameters
exist in RR combined with model complexity analysis (MCA) for model
updating, including the weight λ and the ratio of

Fig. 8(a) plots the curves of absð

����β*��j2 over
����β
��j2 ε. The
weight has little inﬂuence on model updating and has been set to a ﬁxed
value. Hence, the parameter that should be taken into consideration is ε.
Fig. 8(b) plots the RMSEV2 values versus α. The shadow part shows the
RMSEV2 values under the α values optimized by Eq. (9) in Fig. 8(a) when
ε changes from 0.5 to 0.9. Results show that different selections of ε lead
to different RR parameters. Nevertheless, the updated models under
these parameters are all valid with small RMSEV2 values, indicating that
RR-MCA is a robust and reliable model updating method. The core of the
proposed method is that the 2-norm of the updated model (

����β*��j2) should

����β
��j2). In this case, the models

be smaller than that of the original model (

����β*��j2 �ε *
����β
��j2Þ versus α under different values of ε
(0.5~0.9). (b)Plot of RMSEV2 values versus α. The shadow part shows the
RMSEV2 values under the corresponding α optimized by Eq. (9) in plot (a)
when ε changes from 0.5 to 0.9. Six standard samples selected by KS were
used for model updating.

Fig. 8. (a)Plot of absð

Table 2
Prediction results for the tablet dataset. Six standard samples selected by KS were
used to update the model.

Method
α=LVs
����β*��j2
RMSEV2

No updating
6.58e-4
580.0
17.8
PLS
14
367.6
3.0
RR1
6.58e-4
580.0
6.8
RR2
6.58e-4
615.1
2.8
RR3
3.27e-2
34.3
5.2
RR-L curve
1.75e-5
2855.5
5.0
RR-MCA
1.52e-3 (ε¼0.8)
445.6
2.7
Recalibrate
1.15e-3
454.3
2.4

PLS: Using PLS to update the model, the weight of standard samples was the same
as that used in RR-MCA.
RR1: Secondary validation samples are mean centered to the six standard samples
and predicted by RR (local center for secondary validation set).
RR2: Using the original RR parameter α to update the model, the weight of
standard samples was the same as that used in RR-MCA.
RR3: Recalibrate by standard samples.
Recalibrate: Recalibrate by calibration samples measured on the secondary
instrument.

updated by different selections of ε are all valid and reliable.

Table 2 lists the prediction results for the tablet dataset. Without
model updating, RMSEV2 was large with a value of 17.8, indicating that
the original model became invalid for the new samples. Six standard
samples selected by KS were used to update the model. The samples were
considered to be representative because of the KS selection. Thus, the ε in
RR-MCA could be set to a relatively large value. Here, it was set to 0.8.
Fig. 9(a) plots the absð

����β*��j2 �0:8�
����β
��j2Þ values against α. According to
Eq. (9), the α value was set to 1.52e-3. Among the methods shown in
Table 2, RR-MCA performed best with a smallest RMSEV2 value of 2.7,
which is close to the value 2.4 obtained by ‘Recalibrate’. Therefore, RR-
MCA is a reliable and excellent method for model updating. PLS per-
formed well on this tablet dataset, but the RMSEV2 value obtained by PLS
is a little larger than that obtained by RR-MCA. Fig. 9(b) shows the L-
curve for the model 2-norm plotted against RMSEC, from which the
����β*��j2 value was set to 2855.5. This value selected by the trade-off be-
tween bias and variance was much larger than the 2-norm of the original
model 580.0. That is why RR combined with L-curve did not give a
satisfactory result on this tablet dataset with a relatively large RMSEV2
value of 5.0. Using the trade-off between bias and variance to select the
model parameter still contains a degree of subjectivity. RR1 used the
original RR model to predict the secondary validation samples after they
were locally mean-centered to the standard samples. Local mean-
centering is valid for the occasion that only systemic differences exist
between old and new samples. The RMSEV2 value obtained by RR1 is
large with a value of 6.8, indicating the differences between old and new
samples are not systematic. RR2 used the original α to update the model
and a small RMSEV2 value of 2.8 was obtained. Because the standard
samples selected by KS were representative, RR2 performed well. If the
samples were not so representative, then RR-MCA would perform much
better than RR2. The RMSEV2 value obtained by RR3 is large, which
shows that 6 samples are not enough to rebuild a new calibration model.

4.2. Ternary mixture dataset

Table 3 lists the prediction results for the ternary mixture dataset.
Without model updating, RMSEV2 was large with a value of 12.22. Six
standard samples selected by KS were used to update the calibration
model. The samples were considered to be representative because of the
KS selection. Thus, the ε value in RR-MCA could be set to a relatively
large value. Here, it was set to 0.8. According to Eq. (9), the α value was
optimized to 4.64e-3. Compared with other model updating methods,
RR-MCA shows the best performance with a smallest RMSEV2 value of

7
```

[EXTRACTION_LIMITATION: physical PDF page 007: 77 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 2

| Method | α=LVs |  <br>β*j<br>2 | RMSEV2 |
| --- | --- | --- | --- |
| No updating | 6.58e-4 | 580.0 | 17.8 |
| PLS | 14 | 367.6 | 3.0 |
| RR1 | 6.58e-4 | 580.0 | 6.8 |
| RR2 | 6.58e-4 | 615.1 | 2.8 |
| RR3 | 3.27e-2 | 34.3 | 5.2 |
| RR-L curve | 1.75e-5 | 2855.5 | 5.0 |
| RR-MCA | 1.52e-3 (ε¼0.8) | 445.6 | 2.7 |
| Recalibrate | 1.15e-3 | 454.3 | 2.4 |

## PDF Page 008

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

����β*��j2 �0:8 *
����β
��j2Þ versus α. (b) L-curve for the model
2-norm plotted against RMSEC.

Fig. 9. (a) Plot of absð

Table 3
Prediction results for the ternary mixture dataset. Six standard samples selected
by KS were used to update the model.

Method
α=LVs
����β*��j2
RMSEV2

No updating
9.33e-5
167.3
12.22
PLS
9
178.2
1.26
RR1
9.33e-5
167.3
7.83
RR2
9.33e-5
239.9
1.59
RR3
1.87e-2
46.7
2.31
RR-L curve
7.05e-5
252.0
1.61
RR-MCA
4.64e-3 (ε¼0.8)
135.2
0.86
Recalibrate
2.15e-4
98.2
0.54

0.86. The
����β*��j2 optimized by trade-off between bias and variance was
252.0, much larger than the 2-norm of the original model 167.3. That is
why the RMSEV2 value obtained by RR-L curve was larger than that
obtained by RR-MCA.

4.3. Corn dataset

Table 4 lists the prediction results for the corn dataset. Without model
updating, the obtained RMSEV2 value was large with a value of 1.134.
Six standard samples selected by KS were used to update the model. The ε
in RR-MCA was set to 0.8. The results obtained by PLS, RR1, RR2, RR-L
curve and RR-MCA are similar. It might be explained that the

Table 4
Prediction results for the corn dataset. Six standard samples selected by KS were
used to update the model.

Method
α=LVs
����β*��j2
RMSEV2

No updating
3.27e-6
141.7
1.134
PLS
14
119.2
0.133
RR1
3.27e-6
141.7
0.128
RR2
3.27e-6
152.5
0.124
RR3
2.66e-3
8.0
0.421
RR-L curve
9.33e-5
66.3
0.137
RR-MCA
1.00e-5 (ε¼0.8)
111.4
0.121
Recalibrate
1.75e-5
83.6
0.141

differences between the spectra measured on the two instruments are
systematic, which means the primary difference is instrumental and not
chemical and physical. In this case, local mean-centering is enough to
handle the systematic difference. That is why PLS, RR1, RR2, RR-L curve
and RR-MCA give similar predictions for this corn dataset. By compari-
son, the RMSEV2 value obtained by RR-MCA is a little smaller than those
obtained by PLS, RR1, RR2 and RR-L curve.

5. Conclusion

A new method named model complexity analysis (MCA) was pro-
posed to select a reliable model parameter for model updating. According
to MCA, reducing the 2-norm value of the regression coefﬁcients vector
could expand the application scope of the calibration model. For the
model updating problem, the updated model is applicable to both old and
new samples, which means that the application scope has been expanded.
Hence, the 2-norm of the new model (

����β*��j2) should be smaller than that
of the original model (

����β
��j2). The ratio of
����β*��j2 over
����β
��j2 was deﬁned as
ε, which should be in the range of 0–1. For a given value of ε, the model
parameter can be uniquely determined by Eq. (9). The representativity of
the standard samples has great inﬂuence on the selection of ε. The ε value
can be set to a relatively large value when the standard samples are
representative. Otherwise, ε can be set to a relatively small value.
Compared with the representativity, the number of standard samples has
less importance on model updating. It is found that six representative
standard samples are enough for model updating. Methods like KS and
Duplex algorithm can be used to select representative samples and then
using the reference method to analyze them. Results show that different
selections of ε lead to different RR parameters. Nevertheless, the updated
models under these parameters are all valid with small RMSEV2 values,
indicating that RR-MCA is a robust and reliable model updating method.
The core of the proposed method is that the 2-norm of the updated model
(

����β*��j2) should be smaller than that of the original model (
����β
��j2). In this
case, the models updated by different selections of ε are all valid and
reliable. Prediction results of three NIR datasets show that RR-MCA is an
excellent model updating method.

Acknowledgment

This work was supported by Technology Center, Shanghai Tobacco
Group Corporation, Key Laboratory of Cigarette Smoke Research of
CNTC (K2018-1-056P).

References

[1] A. Lopez, S. Arazuri, I. Garcia, J. Mangado, C. Jaren, A review of the application of

near-infrared spectroscopy for the analysis of potatoes, J. Agric. Food Chem. 61
(2013) 5413–5424.
[2] J.M. Hernandez-Hierro, J. Valverde, S. Villacreces, K. Reilly, M. Gaffney,

M.L. Gonzalez-Miret, F.J. Heredia, G. Downey, Feasibility study on the use of
visible-near-infrared spectroscopy for the screening of individual and total
glucosinolate contents in broccoli, J. Agric. Food Chem. 60 (2012) 7352–7358.

8
```

[EXTRACTION_LIMITATION: physical PDF page 008: 67 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

### Detected grid for Table 3

| Method | α=LVs |  <br>β*j<br>2 | RMSEV2 |
| --- | --- | --- | --- |
| No updating | 9.33e-5 | 167.3 | 12.22 |
| PLS | 9 | 178.2 | 1.26 |
| RR1 | 9.33e-5 | 167.3 | 7.83 |
| RR2 | 9.33e-5 | 239.9 | 1.59 |
| RR3 | 1.87e-2 | 46.7 | 2.31 |
| RR-L curve | 7.05e-5 | 252.0 | 1.61 |
| RR-MCA | 4.64e-3 (ε¼0.8) | 135.2 | 0.86 |
| Recalibrate | 2.15e-4 | 98.2 | 0.54 |

### Detected grid for Table 4

| Method | α=LVs |  <br>β*j<br>2 | RMSEV2 |
| --- | --- | --- | --- |
| No updating | 3.27e-6 | 141.7 | 1.134 |
| PLS | 14 | 119.2 | 0.133 |
| RR1 | 3.27e-6 | 141.7 | 0.128 |
| RR2 | 3.27e-6 | 152.5 | 0.124 |
| RR3 | 2.66e-3 | 8.0 | 0.421 |
| RR-L curve | 9.33e-5 | 66.3 | 0.137 |
| RR-MCA | 1.00e-5 (ε¼0.8) | 111.4 | 0.121 |
| Recalibrate | 1.75e-5 | 83.6 | 0.141 |

## PDF Page 009

```text
F. Zhang et al.
Chemometrics and Intelligent Laboratory Systems 195 (2019) 103896

[3] W. Chen, Y. Du, F. Zhang, R. Zhang, B. Ding, Z. Chen, Q. Xiong, Sampling error

proﬁle analysis (SEPA) for model optimization and model evaluation in
multivariate calibration, J. Chemom. (2017), e2933.
[4] R. Zhang, F. Zhang, W. Chen, H. Yao, J. Ge, S. Wu, T. Wu, Y. Du, A new strategy of

least absolute shrinkage and selection operator coupled with sampling error proﬁle
analysis for wavelength selection, Chemometr. Intell. Lab. Syst. 175 (2018) 47–54.
[5] M. Chen, S. Khare, B. Huang, H. Zhang, E. Lau, E. Feng, Recursive wavelength-

selection strategy to update near-infrared spectroscopy model with an industrial
application, Ind. Eng. Chem. Res. 52 (2013) 7886–7895.
[6] R.E. Morris, M.H. Hammond, J.A. Cramer, K.J. Johnson, B.C. Giordano,

K.E. Kramer, S.L. Rose-Pehrsson, Rapid fuel quality surveillance through
chemometric modeling of near-infrared spectra, Energy Fuel. 23 (2009)
1610–1618.
[7] Y. Roggo, P. Chalus, L. Maurer, C. Lema-Martinez, A. Edmond, N. Jent, A review of

near infrared spectroscopy and chemometrics in pharmaceutical technologies,
J. Pharm. Biomed. Anal. 44 (2007) 683–700.
[8] P. Li, G. Du, W. Cai, X. Shao, Rapid and nondestructive analysis of pharmaceutical

products using near-infrared diffuse reﬂectance spectroscopy, J. Pharm. Biomed.
Anal. 70 (2012) 288–294.
[9] Z. Shi, C.A. Anderson, Scattering orthogonalization of near-infrared spectra for

analysis of pharmaceutical tablets, Anal. Chem. 81 (2009) 1389–1396.
[10] M. Laasonen, T. Harmia-Pulkkinen, C. Simard, M. R€as€anen, H. Vuorela,

Development and validation of a near-infrared method for the quantitation of
caffeine in intact single tablets, Anal. Chem. 75 (2003) 754–760.
[11] R. Zhang, F. Zhang, W. Chen, Q. Xiong, Z. Chen, H. Yao, J. Ge, Y. Hu, Y. Du,

A variable informative criterion based on weighted voting strategy combined with
LASSO for variable selection in multivariate calibration, Chemometr. Intell. Lab.
Syst. 184 (2019) 132–141.
[12] M. Blanco, I. Villarroya, NIR spectroscopy: a rapid-response analytical tool, TrAC

Trends Anal. Chem. (Reference Ed.) 21 (2002) 240–250.
[13] S. Wold, A. Ruhe, H. Wold, I.W.J. Dunn, The collinearity problem in linear

regression. The partial least squares (PLS) approach to generalized inverses, SIAM J.
Sci. Stat. Comput. 5 (1984) 735–743.
[14] A. H€oskuldsson, PLS regression methods, J. Chemom. 2 (1988) 211–228.
[15] T. Næs, H. Martens, Principal component regression in NIR analysis: viewpoints,

background details and selection of components, J. Chemom. 2 (1988) 155–167.
[16] X. Capron, B. Walczak, O.E. de Noord, D.L. Massart, Selection and weighting of

samples in multivariate regression model updating, Chemometr. Intell. Lab. Syst. 76
(2005) 205–214.
[17] P. Geladi, D. MacDougall, H. Martens, Linearization and scatter-correction for near-

infrared reﬂectance spectra of meat, Appl. Spectrosc. 39 (1985) 491–500.
[18] E. Bouveresse, C. Hartmann, D. Massart, I. Last, K. Prebble, Standardization of near-

infrared spectrometric instruments, Anal. Chem. 68 (1996) 982–990.
[19] Z.P. Chen, L.M. Li, R.Q. Yu, D. Littlejohn, A. Nordon, J. Morris, A.S. Dann,

P.A. Jeffkins, M.D. Richardson, S.L. Stimpson, Systematic prediction error
correction: a novel strategy for maintaining the predictive abilities of multivariate
calibration models, Analyst 136 (2011) 98–106.
[20] Y. Wang, D.J. Veltkamp, B.R. Kowalski, Multivariate instrument standardization,

Anal. Chem. 63 (1991) 2750–2756.
[21] W. Du, Z.P. Chen, L.J. Zhong, S.X. Wang, R.Q. Yu, A. Nordon, D. Littlejohn,

M. Holden, Maintaining the predictive abilities of multivariate calibration models
by spectral space transformation, Anal. Chim. Acta 690 (2011) 64–70.
[22] W. Fan, Y. Liang, D. Yuan, J. Wang, Calibration model transfer for near-infrared

spectra based on canonical correlation analysis, Anal. Chim. Acta 623 (2008)
22–29.
[23] K. Zheng, X. Zhang, J. Iqbal, W. Fan, T. Wu, Y. Du, Y. Liang, Calibration transfer of

near-infrared spectra for extraction of informative components from spectra with
canonical correlation analysis, J. Chemom. 28 (2014) 773–784.

[24] E. Bouveresse, D.L. Massart, P. Dardenne, Modiﬁed algorithm for standardization of

near-infrared spectrometric instruments, Anal. Chem. 67 (1995) 1381–1389.
[25] L. Nørgaard, Direct standardisation in multi wavelength ﬂuorescence spectroscopy,

Chemometr. Intell. Lab. Syst. 29 (1995) 283–293.
[26] T.B. Blank, S.T. Sum, S.D. Brown, S.L. Monfre, Transfer of near-infrared

multivariate calibrations without standards, Anal. Chem. 68 (1996) 2987–2995.
[27] A. Folch-Fortuny, R. Vitale, O.E. de Noord, A. Ferrer, Calibration transfer between

NIR spectrometers: new proposals and a comparative study, J. Chemom. 31 (2017),
e2874.
[28] F. Zhang, R. Zhang, J. Ge, W. Chen, W. Yang, Y. Du, Calibration transfer based on

the weight matrix (CTWM) of PLS for near infrared (NIR) spectral analysis,
Analytical Methods 10 (2018) 2169–2179.
[29] W.R. Chen, J. Bin, H.M. Lu, Z.M. Zhang, Y.Z. Liang, Calibration transfer via an

extreme learning machine auto-encoder, Analyst 141 (2016) 1973–1980.
[30] Y. Liu, W. Cai, X. Shao, Standardization of near infrared spectra measured on multi-

instrument, Anal. Chim. Acta 836 (2014) 18–23.
[31] J. Zhang, C. Guo, X. Cui, W. Cai, X. Shao, A two-level strategy for standardization of

near infrared spectra by multi-level simultaneous component analysis, Anal. Chim.
Acta 1050 (2019) 25–31.
[32] J. Bin, X. Li, W. Fan, J.H. Zhou, C.W. Wang, Calibration transfer of near-infrared

spectroscopy by canonical correlation analysis coupled with wavelet transform,
Analyst 142 (2017) 2229–2238.
[33] J. Yang, X. Lou, H. Yang, H. Yang, C. Liu, J. Wu, J. Bin, Improved calibration

transfer between near-Infrared (NIR) spectrometers using canonical correlation
analysis, Anal. Lett. (2019) 1–15.
[34] Y. Wang, M.J. Lysaght, B.R. Kowalski, Improvement of multivariate calibration

through instrument standardization, Anal. Chem. 64 (1992) 562–564.
[35] E. Bouveresse, D. Massart, Improvement of the piecewise direct standardisation

procedure for the transfer of NIR spectra for multivariate calibration, Chemometr.
Intell. Lab. Syst. 32 (1996) 201–213.
[36] F.Y. Zhang, W.C. Chen, R.Q. Zhang, B.Y. Ding, H.M. Yao, J. Ge, L. Ju, W.Y. Yang,

Y.P. Du, Sampling Error Proﬁle Analysis for calibration transfer in multivariate
calibration, Chemometr. Intell. Lab. Syst. 171 (2017) 234–240.
[37] U. Hoffmann, F. Pfeifer, C. Hsuing, H.W. Siesler, Spectra transfer between a fourier

transform near-infrared laboratory and a miniaturized handheld near-infrared
spectrometer, Appl. Spectrosc. 70 (2016) 852–860.
[38] C.L. Stork, B.R. Kowalski, Weighting schemes for updating regression models—a

theoretical approach, Chemometr. Intell. Lab. Syst. 48 (1999) 151–166.
[39] J.H. Kalivas, G.G. Siano, E. Andries, H.C. Goicoechea, Calibration maintenance and

transfer using Tikhonov regularization approaches, Appl. Spectrosc. 63 (2009)
800–809.
[40] M.R. Kunz, J.H. Kalivas, E. Andries, Model updating for spectral calibration

maintenance and transfer using 1-norm variants of Tikhonov regularization, Anal.
Chem. 82 (2010) 3642–3649.
[41] D.S. Cao, Y.Z. Liang, Q.S. Xu, H.D. Li, X. Chen, A new strategy of outlier detection

for QSAR/QSPR, J. Comput. Chem. 31 (2010) 592–602.
[42] Q.-S. Xu, Y.-Z. Liang, Monte Carlo cross validation, Chemometr. Intell. Lab. Syst. 56

(2001) 1–11.
[43] R.W. Kennard, L.A. Stone, Computer aided design of experiments, Technometrics

11 (1969) 137–148.
[44] Y.P. Du, S. Kasemsumran, K. Maruo, T. Nakagawa, Y. Ozaki, Improvement of the

partial least squares model performance for oral glucose intake experiments by
inside mean centering and inside multiplicative signal correction, Anal. Sci. 21
(2005) 979–984.
[45] J.H. Kalivas, Learning from Procrustes analysis to improve multivariate calibration,

J. Chemom.: A Journal of the Chemometrics Society 22 (2008) 227–234.
[46] R.D. Snee, Validation of regression models: methods and examples, Technometrics

19 (1977) 415–428.

9
```
