---
paper_id: "LIT-033"
original_filename: "2022 Machine learning based computational approach for crack width detection of self-healing concrete.pdf"
original_relative_path: "papers/2022 Machine learning based computational approach for crack width detection of self-healing concrete.pdf"
original_pdf_sha256: "4811b5c20345d9fa58ed48f5540079fbef429282b0a96b315c43c4b220a8fa12"
title: "Machine learning based computational approach for crack width detection of self-healing concrete"
authors: "Fadi Althoey"
year: 2022
journal_or_conference: "Case Studies in Construction Materials"
doi: "10.1016/j.cscm.2022.e01610"
pdf_page_count: 20
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Case Studies in Construction Materials 17 (2022) e01610

Contents lists available at ScienceDirect 

Case Studies in Construction Materials 

journal homepage: www.elsevier.com/locate/cscm 

Case study 

Machine learning based computational approach for crack width 
detection of self-healing concrete 

Fadi Althoey a, Muhammad Nasir Amin b, Kaffayatullah Khan b, 
Mian Muhammad Usman c, Mohsin Ali Khan c,d, Muhammad Faisal Javed e,*, 
Mohanad Muayad Sabri Sabri f, Raid Alrowais g, Ahmed M. Maglad a 

a Department of Civil Engineering, Najran University, Najran, Saudi Arabia 
b Department of Civil and Environmental Engineering, College of Engineering, King Faisal University (KFU), P.O. Box 380, Al-Hofuf, Al-Ahsa 31982, 
Saudi Arabia 
c Department of Civil Engineering, CECOS University of IT and Emerging Sciences, Peshawar 25000, Pakistan 
d Department of Structural Engineering, Military College of Engineering (MCE), National University of Science and Technology (NUST), Islamabad, 
Pakistan 
e Department of Civil Engineering, COMSATS University Islamabad, Abbottabad Campus, Abbottabad 22060, Pakistan 
f Peter the Great St.Petersburg Polytechnic University, 195251 St. Petersburg, Russia 
g Department of Civil Engineering, Jouf University, Sakaka 72388, Saudi Arabia   

A R T I C L E I N F O  

A B S T R A C T  

Keywords: 
Artificial intelligence (AI) 
Machine learning (ML) 
Gene expression programming (GEP) 
Self-healing concrete 
Cracks prevention 

Concrete structures frequently experience the phenomena of crack development. The researchers 
used certain healing agents to boost the frequently observed autogenous crack-healing capacity of 
concrete. Although various artificial intelligence (AI) techniques have been used to forecast a 
number of concrete properties, the application of AI to forecast self-healing capacity of engi­
neering cementitious composites (ECC) is relatively rare. For this purpose, three gene expression 
programming (GEP) models were created to predict the potential of admixture-based concrete to 
self-heal. A total of 619 data points were extracted from the literature with four contributing 
factors i.e., amount of fly ash (FA), silica fume (SF), limestone powder (LP), and crack width 
before self-healing (CWB) in order to forecast the crack width after self-healing (CWA). The data 
points were divided into training (70%) and testing (30%) sets. Various performance indicators 
were employed to assess the efficacy of the derived GEP models, which includes coefficient-of- 
correlation (R), relative-root-mean-square-error (RRMSE), root-mean-squared-error (RMSE), 
root-mean-squared-logarithmic-error (RMSLE), Nash-Sutcliff efficiency (NSE), root-squared-error 
(RSE), mean-absolute-error (MAE), performance-index (PI), and objective-function (OBF). The 
best optimized GEP model (SHC-GEP 1), was found with R = 0.938, NSE = 0.944, RMSE = 2.799 
µm, MAE = 3.72 µm, RMSLE = 0.006 µm, RSE = 0.124 µm, and RRMSE = 0.439 µm, in the testing 
phase. While the OBF was less than 0.2 (i.e., 0.119), indicating that the model is free from 
overfitting issue. In contrary, the conventional linear regression model fails to meet this criterion 
and gives many negative predicted values. Moreover, the sensitivity analysis results indicate that 
the CWB has the greatest impact on the CWA. Also, the parametric trends between input variables 
and CWB, are in-line with the previous literature, indicating the robustness of the established 
model. Additionally, the suggested GEP model may be used as a cutting-edge alternative for 
forecasting the final crack width after concrete self-heals, helping engineers to assess the crack- 

* Corresponding author. 
E-mail address: arbabfaisal@cuiatd.edu.pk (M.F. Javed).  

https://doi.org/10.1016/j.cscm.2022.e01610 
Received 10 October 2022; Received in revised form 20 October 2022; Accepted 24 October 2022   

Available online 25 October 2022
2214-5095/©
2022
The
Author(s).
Published
by
Elsevier
Ltd.
This
is
an
open
access
article
under
the
CC
BY
license
(http://creativecommons.org/licenses/by/4.0/).
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

reduction capability. Furthermore, it is recommended to explore the crack healing capabilities of 
other supplementary cementitious material like bagasse ash, wheat straw ash, and soda glass 
powder, subjected to modeling their healing ability using AI techniques.   

1. Introduction 

After water usage, concrete is most commonly utilised in the construction industry. The primary issue with concrete is the 
development of cracks, which is a concern for the customer and the entire construction team [1]. The progressive development of 
cracks, deteriorate the structure and reduces the stiffness and strength of concrete [2,3]. Concrete has undergone a unique phe­
nomenon known as "self-healing concrete" or "self-repairing concrete" to deal with the problem of crack development, which will 
reduce the need for maintenance and repair of a structure [1]. The idea of self-healing concrete was based on the concept of the natural 
healing process that occurs in human skin. Moreover, the serviceability of concrete structures is shortened by the fact that concrete is 
weak in tension but strong under compression, fractures under persistent heavy stresses, and is further harmed by hostile environ­
mental factors. Fractures in concrete structures may form as a result of temperature variations, structural difficulties, and freeze-thaw 
cycles [4]. These cracks may eventually cause serious challenges for concrete structures and shorten their lifespan [3,5]. The dura­
bility, permeability, and strength of concrete buildings are reduced as cracks emerge [3]. The permeability keeps expanding, which 
allows water to more readily travel through it and come into contact with the reinforcement used in the concrete structure. Over time, 
corrosion results from this contact, and eventually, the concrete strength is reduced [6]. This deterioration of concrete causes harmful 
chemicals to enter it, which worsens the state of the buildings. 

Usually, extremely small fractures respond well to spontaneous or crack healing [2,3]. Natural self-healing, according to a previous 
study, can be helpful for fractures up to 0.1–0.2 mm wide [7]. Regarding the magnitude of the crack in terms of microbes or other living 
things [8], concrete may entirely self-heal with cracks between 10 µm and 300 µm wide [9–14]. The process of self-healing in concrete 
is categorized into two major phenomena autogenous healing and autonomous healing [4,7]. Self-healing concrete uses a methodology 
based on physical, chemical, and biological mechanisms to function [7,15]. The autogenous self-healing process is closely related to 
the core structure of engineering cementitious concrete (ECC), a fibre-reinforced concrete mixture [16]. To aid in self-healing, ECC has 
excellent tensile ductility with fibre content of 2% [17,18]. Moreover, because of various mineral admixture, interactions between 
composites in the concrete mixture and its relationship with the vulnerable atmosphere [15], and location of thickness, and alignment 
of the fracture, [19], the authentic and real ability of ECC is complex and difficult to predict. 

Several studies have looked into the self-healing capabilities of concrete under a variety of conditions. Earlier research has looked at 
the impact of a number of variables, including limestone powders (LP) [20,21], fly ash (FA) [22,23], hydrated lime [24], silica fume 
(SF), water to cement ratio [24], permeability [25], and various curing conditions (air, carbon dioxide, wet/dry, and water), [25] on 
the self-healing tendency of ECC. By modelling their experimental data, this research anticipates the ECC’s capacity for self-healing. It 
is very challenging to quantitatively forecast the self-healing of ECC since the interaction between many parameters is complicated and 
non-linear. Additionally, theoretical models based on actual data are often in regression forms, which cannot be utilized when the 
challenge (such as the prediction of the self-healing capability of ECC) involves an excessive number of independent factors and calls 
for more suppositions to be made [26]. 

Machine learning (ML) approaches have been applied to various civil engineering issues with numerous variables to consider the 
disadvantages of utilising conventional mathematical models [27–32]. Numerous studies have been done in the area of civil engi­
neering to predict various material qualities and complex engineering properties using ML methods. Random forest regression (RFR) 
and support vector machines (SVM) were used to estimate the compressive strength (CS) of concrete made from bagasse-ash using the 
input of five properties [33]. A comprehensive database of 320 laboratory test results was aggregated, and many algorithms, including 
RF, neural network (NN), decision tree (DT), and adaptive boost (AB), were used to estimate the impact on the mechanical charac­
teristics of concrete by partially substituting the aggregates with plastic [34]. By combining data points from 384 laboratory exper­
iments, the multi-expression programming (MEP) approach was utilised to forecast the unconfined compressive strength (UCS) in 
order to assess the impact of treating the soil with fly ash at various ratios [35]. Utilizing various AI approaches, a prediction model for 
the unconfined compressive strength of expansive soil was created, integrating nine factors as input [36]. The literature reveals the use 
of hybrid model i.e., the combination of stack tree based multi-layer-perceptron (MLP), k-nearest neighbour (KNN) and random forest. 
They predicted the rock deformation using four index tests (i.e., point load test, p-wave velocity, porosity, and Schmidt hammer), with 
R-square equals to 0.8197 [37]. Similarly, the hybridized model (combination of SVM with evolutionary RFR) was used to predict the 
back break of blasting work using five influential inputs [38]. The authors used Foury and modified Faury based particle packing 
model (PPM) and effectively predicted the CS of concrete built using and without using supplementary-cementitious-materials (SCMs) 
and recycled aggregates (RA) [39]. Furthermore, an effective performance result was achieved with the successful use of the ANN 
approach to estimate the risk sensitivity of a reinforced cement concrete (RCC) building exposed to earthquakes [40]. A model for 
forecasting the axial load capacity of a column comprising a steel tube filled with concrete was created using combination of artificial 
neural networks (ANN) and the augmented grey wolf optimizer (AGWO) [41]. The researchers tested the self-healing ability of 
concrete using the prediction model that is based on several techniques support vector regression (SVR), classification and regression 
tree (CART), back propagation neural network (BPNN) and ensemble model incorporating bagging Adaboost and stacking [42]. 
However, all the discussed methodologies are considered a black box as they do not develop a precise mathematical equation. 

On contrary, a grey box model i.e., gene expression programming (GEP) is a reliable and common evolutionary computation 

2
```

## PDF Page 003

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

technique that uses computer programs to correlate the identified input and output parameters in compliance with fitness function in 
order to achieve a maximum response of a scientific equation using the concepts of genetics and Darwin’s natural selection [43,44]. A 
small computer programme incorporates the simple and linear chromosomes of a chosen fixed-length string. In order to estimate the 
expected output based on the input data, a computer algorithm with an expression tree is created using this approach [45]. The 
advantage of the GEP method is that it allows for more accurate forecasting and easy denotation of the analytical output using a 
straightforward mathematical equation [46]. The GEP approach is now often used to analyze and forecast the characteristics of 
concrete properties [47]. The application of geopolymer concrete is a cutting-edge approach for the concrete mix, for which 298 data 
points were consolidated to forecast the CS of fly ash-based geo-polymer concrete (GPC) by using the GEP technique [48]. Similarly, in 
another study, 250 data points were employed to establish an expression that predicted the CS of concrete made with rice husk ash 
[49]. When using the GEP technique to forecast the capacity of lateral load for RCC columns exposed to earthquake or horizontal 
stresses, the value of R2 was determined to be 0.96 with at least statistical errors [50]. To analyse the impact of the bond between 
fibre-reinforced polymer (FRP) Rebars and concrete structures, 147 experiments were used to produce a formulation to estimate the 
bond strength with the aid of GEP [51]. The comparative analysis between GEP and ANN for the radiation shielding potential of high 
density concrete, portray that GEP model is more accurate, providing an equation for the in-hand future perdition [51]. Similarly, the 
performance of GEP model leads the ANN and GBT while predicting the CS of light weight form concrete [52]. 

Fig. 1. Research sequence followed for the development of machine learning models.  

3
```

## PDF Page 004

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

As the laboratory procedures are costly, time-consuming, and most importantly needs a well-qualified investigator. Therefore, in 
the context of through literature review of ML model, this study majorly focused on the development of an effective GEP model with 
varying setting parameter for the self-healing ability (i.e., crack width after the use of healing agents) of engineering cementitious 
composite (ECC) made with SCMs, considering the four most influential input parameters i.e., the amount of fly ash (FA), silica fume 
(SF), limestone powder (LP), and crack width before self-healing (CWB). The data (619 experimental results) acquired from the 
literature is pre-processed and cured to avoid the overfitting issue usually occurred in ML models. The developed models were assessed 
using a combination of several universal statistical measures. The optimal performance is cross validated via literature recommended 
statistical measures. Also, the parametric and sensitivity analysis was used to reveal the impact and importance of considered input 
variables. Thus, the developed GEP model can be used as a cutting-edge alternative for forecasting the final crack width after the 
concrete self-heals, helping engineers to assess the crack-reduction capability. 

2. Data development 

2.1. Data collection 

The consolidated dataset comprises three input variables a number of cementitious materials utilized for self-healing concrete, 
including Fly Ash (FA in kg/m3), Silica Fume (SF in kg/m3), and Limestone Powder (LP in kg/m3), while the thickness (µm) of crack 
before self-healing of concrete as a fourth input variable and crack thickness (µm) after self-healing of concrete as an output variable. 
The dataset of 619 data points was compiled from the past machine learning study employed on the self-healing concrete [42]. The 
entire dataset is provided in the supplementary material as Table S1. The complete research sequence is shown in Fig. 1. 

The quantity of cementitious material used to prepare the sample and the number of cracks observed in each mix are listed in  
Table 1. The efficiency of the model can be influenced by the distribution and dispersion of the input parameter [53]. The repre­
sentation of the data dispersion is illustrated in the histogram in Fig. 2. The statistical description of the dataset, including the range, 
mean, median, mode, and standard deviation (SD) with respect to average values of a specific parameter, are shown in Tables 2, 3, and  
4 for training, testing and total dataset, respectively. The statistical summary shows that the lowest and highest values for each 
parameter are provided. In addition, the values for the standard deviation (SD), kurtosis, and skewness are provided. When the SD is 
small, the majority of the values (CWB and CWA) are near the average, but when the SD is large, the numbers are widely dispersed (FA, 
SF, and LP) [54]. Skewness measures the asymmetry of a real-valued random variable’s probability distribution with regard to its 
average. It may be positive, zero, negative, or undefined, claimed by Sharma and Ojha [55]. Positively skewed values (FA, SF, LP, CWB, 
and CWA) indicate that the tail is on the right side of the distribution curve, whereas negative values often indicate that the tail is 
stretched on the left side. Furthermore, Brown and Greene [56] proposed that kurtosis is suitable in a range from −10 to + 10. 
Kurtosis, like skewness, clarifies how a probability distribution is shaped [57]. It assesses how heavy or light-tailed the data are in 
relation to a certain normal curve. 

2.2. Data representation 

Pre-processing data is thought to be a crucial stage in creating an AI model. It is carried out to determine the link between the 
dependent and independent variables. The multicollinearity of the variables must be assessed in order to prevent any complications in 
the evaluation of an AI model [58]. The Pearson correlation coefficient (r) was calculated [59] to examine the link between the data 
given in Table 5. Here, the correlation’s range is between −1 and + 1, with −1 denoting a high link and 0 denoting no correlation. The 
values greater than 0 shows the direct relationship between the parameters, and a value less than 0 indicates an inverse relationship 
between the parameters. The correlation values between the same parameters would always be equal to 1 [60]. It is recommended that 
the correlation values for the input variables with each other should not exceed 0.8 [61]. The python-based contour plotting shows the 
dispersion of data points with respect to the output of crack thickness after healing. The contour maps in Fig. 3 display the congestion 
and dispersion of data points of input parameters with output, the darker the colour (grey) illustrates the congestion of data points, and 
the darker the colour (red) illustrates the dispersion of data points. Seaborn command is used in python to execute the contour plotting. 

Table 1 
Data compiled sample formation and number of cracks examined.  

Sample 
Fly-Ash (kg/m3) 
Silica Fume (kg/m3) 
Limestone Powder (kg/m3) 
No. of Cracks 

1  
641.16 
174.86 
0 
88 
2  
641.16 
0 
174.86 
61 
3  
641.16 
58.29 
116.58 
34 
4  
641.16 
116.58 
58.29 
33 
5  
699.45 
116.58 
0 
88 
6  
699.45 
0 
116.58 
37 
7  
757.74 
58.29 
0 
77 
8  
757.74 
0 
58.29 
112 
9  
816.03 
0 
0 
87 
10  
816.03 
174.86 
174.86 
1 
11  
641.16 
0 
0 
1  

4
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Sample | Fly-Ash (kg/m3) | Silica Fume (kg/m3) | Limestone Powder (kg/m3) | No. of Cracks |
| --- | --- | --- | --- | --- |
| 1 | 641.16 | 174.86 | 0 | 88 |
| 2 | 641.16 | 0 | 174.86 | 61 |
| 3 | 641.16 | 58.29 | 116.58 | 34 |
| 4 | 641.16 | 116.58 | 58.29 | 33 |
| 5 | 699.45 | 116.58 | 0 | 88 |
| 6 | 699.45 | 0 | 116.58 | 37 |
| 7 | 757.74 | 58.29 | 0 | 77 |
| 8 | 757.74 | 0 | 58.29 | 112 |
| 9 | 816.03 | 0 | 0 | 87 |
| 10 | 816.03 | 174.86 | 174.86 | 1 |
| 11 | 641.16 | 0 | 0 | 1 |

## PDF Page 005

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 2. Histogram distribution of the compiled data.  

3. Methodology 

3.1. Gene expression programming overview 

Koza suggested the GP method as an alternative to the genetic algorithm (GA), which employs binary strings of fixed length [62]. 
The GP is recognized as a valid approach by the usage of non-linear parse tree structure and takes into account the data’s initial 
nonlinearity. A similar nonlinearity has already been utilized [48,62]. GP falls short because it disregards the independent genome and 

5
```

## PDF Page 006

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Table 2 
Descriptive statistics of total data.  

Descriptive Statistics 
FA 
SF 
LP 
CWB 
CWA 

Mean 
713.39 
58.38 
44.54 
31.86 
13.90 
Standard Error 
2.53 
2.62 
2.36 
0.92 
0.84 
Median 
699.45 
58.29 
0.00 
24.58 
5.61 
Mode 
641.16 
0.00 
0.00 
21.85 
0.00 
Standard Deviation 
63.03 
65.27 
58.64 
22.84 
20.82 
Sample Variance 
3972.88 
4260.56 
3439.05 
521.46 
433.56 
Kurtosis 
-1.32 
-1.10 
-0.09 
3.59 
8.21 
Skewness 
0.19 
0.61 
1.08 
1.60 
2.57 
Range 
174.87 
174.86 
174.86 
132.19 
124.01 
Minimum 
641.16 
0.00 
0.00 
3.28 
0.00 
Maximum 
816.03 
174.86 
174.86 
135.47 
124.01 
Sum 
441,586.47 
36,138.91 
27,570.55 
19,720.68 
8604.64 
Count 
619.00 
619.00 
619.00 
619.00 
619.00  

Table 3 
Descriptive statistics of train data.  

Descriptive Statistics 
FA 
SF 
LP 
CWB 
CWA 

Mean 
711.61 
58.99 
45.43 
30.32 
12.81 
Standard Error 
3.00 
3.18 
2.83 
1.06 
0.97 
Median 
699.45 
58.29 
0.00 
23.18 
4.72 
Mode 
641.16 
0.00 
0.00 
21.85 
0.00 
Standard Deviation 
61.35 
64.85 
57.70 
21.56 
19.77 
Sample Variance 
3764.03 
4205.50 
3329.72 
465.01 
390.67 
Kurtosis 
-1.26 
-1.12 
-0.16 
4.02 
8.89 
Skewness 
0.21 
0.59 
1.02 
1.69 
2.62 
Range 
174.87 
174.86 
174.86 
131.10 
124.01 
Minimum 
641.16 
0.00 
0.00 
4.37 
0.00 
Maximum 
816.03 
174.86 
174.86 
135.47 
124.01 
Sum 
296,741.88 
24,597.80 
18,943.87 
12,645.09 
5341.34 
Count 
417.00 
417.00 
417.00 
417.00 
417.00  

Table 4 
Descriptive statistics of test data.  

Descriptive Statistics 
FA 
SF 
LP 
CWB 
CWA 

Mean 
713.26 
60.31 
42.45 
29.83 
11.57 
Standard Error 
4.96 
5.19 
4.54 
1.46 
1.10 
Median 
699.45 
58.29 
0.00 
24.72 
6.55 
Mode 
641.16 
0.00 
0.00 
14.20 
0.00 
Standard Deviation 
65.21 
68.25 
59.67 
19.17 
14.47 
Sample Variance 
4252.75 
4657.50 
3560.02 
367.46 
209.30 
Kurtosis 
-1.37 
-1.26 
0.21 
-0.13 
2.55 
Skewness 
0.23 
0.57 
1.22 
0.82 
1.66 
Range 
174.87 
174.86 
174.86 
89.27 
67.73 
Minimum 
641.16 
0.00 
0.00 
3.28 
0.00 
Maximum 
816.03 
174.86 
174.86 
92.55 
67.73 
Sum 
123,394.74 
10,433.62 
7344.34 
5160.65 
2001.93 
Count 
173.00 
173.00 
173.00 
173.00 
173.00  

Table 5 
Correlation matrix of variables.  

Correlation 
Fly Ash 
Silica Fume 
Limestone Powder 
Crack Width Before 
Crack Width After 

Fly Ash 
1     
Silica Fume 
-0.60106 
1    
Limestone Powder 
-0.40543 
-0.4869 
1   
Crack Width Before 
-0.04987 
-0.1907 
0.27266223 
1  
Crack Width After 
-0.00941 
0.06269 
-0.0614058 
0.841796062 
1  

6
```

### Detected grid for Table 2

| Descriptive Statistics | FA | SF | LP | CWB | CWA |
| --- | --- | --- | --- | --- | --- |
| Mean | 713.39 | 58.38 | 44.54 | 31.86 | 13.90 |
| Standard Error | 2.53 | 2.62 | 2.36 | 0.92 | 0.84 |
| Median | 699.45 | 58.29 | 0.00 | 24.58 | 5.61 |
| Mode | 641.16 | 0.00 | 0.00 | 21.85 | 0.00 |
| Standard Deviation | 63.03 | 65.27 | 58.64 | 22.84 | 20.82 |
| Sample Variance | 3972.88 | 4260.56 | 3439.05 | 521.46 | 433.56 |
| Kurtosis | -1.32 | -1.10 | -0.09 | 3.59 | 8.21 |
| Skewness | 0.19 | 0.61 | 1.08 | 1.60 | 2.57 |
| Range | 174.87 | 174.86 | 174.86 | 132.19 | 124.01 |
| Minimum | 641.16 | 0.00 | 0.00 | 3.28 | 0.00 |
| Maximum | 816.03 | 174.86 | 174.86 | 135.47 | 124.01 |
| Sum | 441,586.47 | 36,138.91 | 27,570.55 | 19,720.68 | 8604.64 |
| Count | 619.00 | 619.00 | 619.00 | 619.00 | 619.00 |

### Detected grid for Table 3

| Descriptive Statistics | FA | SF | LP | CWB | CWA |
| --- | --- | --- | --- | --- | --- |
| Mean | 711.61 | 58.99 | 45.43 | 30.32 | 12.81 |
| Standard Error | 3.00 | 3.18 | 2.83 | 1.06 | 0.97 |
| Median | 699.45 | 58.29 | 0.00 | 23.18 | 4.72 |
| Mode | 641.16 | 0.00 | 0.00 | 21.85 | 0.00 |
| Standard Deviation | 61.35 | 64.85 | 57.70 | 21.56 | 19.77 |
| Sample Variance | 3764.03 | 4205.50 | 3329.72 | 465.01 | 390.67 |
| Kurtosis | -1.26 | -1.12 | -0.16 | 4.02 | 8.89 |
| Skewness | 0.21 | 0.59 | 1.02 | 1.69 | 2.62 |
| Range | 174.87 | 174.86 | 174.86 | 131.10 | 124.01 |
| Minimum | 641.16 | 0.00 | 0.00 | 4.37 | 0.00 |
| Maximum | 816.03 | 174.86 | 174.86 | 135.47 | 124.01 |
| Sum | 296,741.88 | 24,597.80 | 18,943.87 | 12,645.09 | 5341.34 |
| Count | 417.00 | 417.00 | 417.00 | 417.00 | 417.00 |

### Detected grid for Table 4

| Descriptive Statistics | FA | SF | LP | CWB | CWA |
| --- | --- | --- | --- | --- | --- |
| Mean | 713.26 | 60.31 | 42.45 | 29.83 | 11.57 |
| Standard Error | 4.96 | 5.19 | 4.54 | 1.46 | 1.10 |
| Median | 699.45 | 58.29 | 0.00 | 24.72 | 6.55 |
| Mode | 641.16 | 0.00 | 0.00 | 14.20 | 0.00 |
| Standard Deviation | 65.21 | 68.25 | 59.67 | 19.17 | 14.47 |
| Sample Variance | 4252.75 | 4657.50 | 3560.02 | 367.46 | 209.30 |
| Kurtosis | -1.37 | -1.26 | 0.21 | -0.13 | 2.55 |
| Skewness | 0.23 | 0.57 | 1.22 | 0.82 | 1.66 |
| Range | 174.87 | 174.86 | 174.86 | 89.27 | 67.73 |
| Minimum | 641.16 | 0.00 | 0.00 | 3.28 | 0.00 |
| Maximum | 816.03 | 174.86 | 174.86 | 92.55 | 67.73 |
| Sum | 123,394.74 | 10,433.62 | 7344.34 | 5160.65 | 2001.93 |
| Count | 173.00 | 173.00 | 173.00 | 173.00 | 173.00 |

### Detected grid for Table 5

| Correlation | Fly Ash | Silica Fume | Limestone Powder | Crack Width Before | Crack Width After |
| --- | --- | --- | --- | --- | --- |
| Fly Ash | 1 |  |  |  |  |
| Silica Fume | -0.60106 | 1 |  |  |  |
| Limestone Powder | -0.40543 | -0.4869 | 1 |  |  |
| Crack Width Before | -0.04987 | -0.1907 | 0.27266223 | 1 |  |
| Crack Width After | -0.00941 | 0.06269 | -0.0614058 | 0.841796062 | 1 |

## PDF Page 007

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 3. Contour plots of input variables with output.  

fails to build a fundamental and basic model. Ferreira proposed the GEP approach, a modified version of the GP algorithm, to fix flaws 
in the algorithm [62] with a foundation of the population evolutionary theorem. The transfer of the genome to the next generations is 
the primary alteration in GEP. Another noteworthy aspect is the development of organisms employing chromosomes, which are made 
up of various genes [63]. Each gene in GEP is derived from a terminal set of constants, parameters with defined lengths, and functions 
that perform arithmetic operations. The link between chromosomal levels and associated components is stable and dynamic. Chro­
mosomes store the crucial data needed for the development of a model, and a new language, Karva, is created in order to interpret this 
data. Fig. 4 depicts the GEP algorithm’s flow diagram. The process starts by randomly generating fixed-length chromosomes and 
genetic processes such as mutation, reproduction, and crossover are carried out for the population to repeat itself. 

3.2. Model development 

The initial step for the model generation is studying each variable in detail and select an influential input parameters that can affect 
the output parameter of self-healing concrete. Four experimental elements were used to collect data for prediction, including the 
mineral content of FA, SF, and LP as well as the crack thickness prior to self-healing (which symbolizes the self-healing influential 
variable). It is significant that the prediction modelling did not include variables like cement, sand, water-to-cement ratio, and healing 
time because they have been maintained constant. Therefore, the crack thickness after healing can be predicted with the following 
variables: 

CWA
=
f
(FA,
SF,
LP,
and
CWB)
(1) 

Several early trial runs were carried out to enhance model performance and prediction. Mean absolute error (MAE) was used to 
evaluate the consistency and quality of the data, leading to the removal of data points that were close to 5% off the overall pattern. The 
modelling approach did not take the removed data points into account. In order to improve model performance, the rest of the 590 data 

7
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 4. Flowchart of GEP algorithm.  

points (out of 619 total datapoints) were employed to generate empirical equation after the outliers were removed. The database was 
partitioned into training (413 data points i.e., 70%) and testing data sets (177 data points i.e., 30%) at random in order to build 
prediction models. Additionally, the quantity of data points employed has a considerable impact on the reliability of the models [64]. 
The ratio between 30% of the dataset to the number of influential input parameters for an effective and genuine model is a minimum 3 
and greater than 5 in an ideal case [53,65]. The current study yielding a considerably high ratio of 44.25. 

3.2.1. GEP model development 
The scientific software Gene-Xpro was utilized to build the prediction models. The GEP models were given training by utilizing the 
training set, and their effectiveness was assessed utilizing the testing or validation set. The factors that influence the performance of the 
modelling in the GEP are function and genetic settings i.e., the number of chromosomes, number of genes, head size, and the constant 
used per gene in the expression tree. When the number of genes is increased, overfitting might happen, which complicates the model 
[66]. The arithmetic operators used in an empirical equation model and the linking function utilized to link different genes are also the 
influencing the efficiency of the model. 

To acquire an optimised setting for the GEP model, a hit-and-trial strategy was employed to select these factors. After conducting 
several trials in which one particular factor was changed while the others remained the same, it was noted under which conditions the 
best effective model was created based on the fitness function root mean square error (RMSE) and coefficient of determination (R2) 
value. 

In this study, an extensive amount of GEP models were created with different combinations of settings. Some of the models that 
achieved the higher coefficient of determination (R2) value is given in Table 6. Out of these models, three of the models having the 
highest value for the coefficient of determination (R2) are assessed further by different statistical approaches and analysis. The R2 value 
obtained from the SHC-GEP 1, SHC-GEP 2 and SHC-GEP 3 models were 0.938, 0.935, and 0.922, respectively, with 2.766, 4.273, and 
3.999 are the RMSE value respectively. The genetic and operator function set employed for the best three models are given in Table 7. 

8
```

## PDF Page 009

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

3.3. Model evaluation criteria 

At first, the major criteria for the model assessment are the coefficient of determination (R2) and coefficient of correlation (R) which 
depends on the regression between the observed and forecasted outcomes of the model. The value of R and R2 normally ranges between 
0 and 1, and closer the value to 1 defines the efficiency of the model. It is suggested in the earlier studies that the minimum criteria a 
model should meet are (R > 0.8) and (R2 > 0.7) [61]. But even so, due to the complex nature, different mathematical operators and 
constants used in the equation, the model’s efficiency cannot only rely on the values of R and R2. For that reason, different statistical 
error approaches have been applied to assess the model’s performance. Mean Absolute Error (MAE), Root Square Error (RSE), 
Nash-Sutcliffe efficiency (NSE), Root Mean Square Error (RMSE), Relative Root Mean Square Error (RRMSE), and Root Mean Square 
Logarithmic Error (RMSLE) are utilized to further evaluate the models’ performance. 

Moreover, the function of RRMSE and R known as performance index (PI) have been determined [53]. In machine learning, the 
errors obtained from the training dataset may be higher as compared to the errors of testing dataset, so to overcome this overfitting, 
objective function (OBF) is utilized that incorporate the difference between number of datapoints in train and test set along with PI 
[53]. The suggested requirements for PI and OBF should be close to zero and must less than 0.2 [53]. Eqs. (2)-(10) contains the 
formulation of the considered evaluation measures. 

∑
n

|Ai −Fi|

i=1

n
(2)  

MAE =

∑
n

(Ai −Fi)2

i=1

(Ai −Fi)2
(3)  

NSE = 1 −

∑
n

i=1

∑
n

(Ai −Fi)2

(Ai −Fi)2
(4) 

RSE =

i=1

∑
n

i=1

Table 6 
All GEP developed model settings and evaluations.  

GEP 
Models 

Model Settings 
Evaluation Parameters 

Chromosomes 
Head 
Size 

Gene 
Constant / 
Gene 

Linking 
Function 

Fitness 
Function 

Model 
Function 

R2 
R 
MAE 
RMSE 

SHC- 

160 
8 
4 
6 
Addition 
RMSE 
+ , -, * , /, sqrt, 
3rt  
0.938  
0.969  
3.534  
2.766 

GEP- 
1 

SHC- 

120 
8 
4 
4 
Addition 
RMSE 
+ , -, * , /, 
avg2, 3rt  

0.935  
0.967  
4.082  
4.273 

GEP- 
2 

SHC- 

120 
8 
4 
6 
Addition 
RMSE 
+ , -, * , /, x2, 
sqrt, 3rt  

0.922  
0.961  
4.015  
3.999 

GEP- 
3 

SHC- 

125 
8 
3 
6 
Addition 
RMSE 
+ , -, * , /, x2, 
3rt  
0.907  
0.952  
4.277  
6.358 

GEP- 
4 

SHC- 

75 
8 
3 
6 
Addition 
RMSE 
+ , -, * , /, x2, 
sqrt, 3rt  

0.864  
0.930  
5.104  
7.044 

GEP- 
5 

SHC- 

50 
8 
3 
6 
Addition 
RMSE 
+ , -, * , /, x2, 
3rt  
0.904  
0.951  
4.406  
6.195 

GEP- 
6 

SHC- 

25 
8 
3 
4 
Addition 
RMSE 
+ , -, * , /, x2, 
avg2, 3rt  

0.889  
0.943  
5.306  
7.190 

GEP- 
7 

SHC- 

140 
6 
4 
6 
Addition 
RMSE 
+ , -, * , /  
0.912  
0.955  
4.534  
6.195 

GEP- 
8 

SHC- 

90 
6 
3 
4 
Addition 
RMSE 
+ , -, * , /, x2, 
sqrt, 3rt  

0.901  
0.949  
4.907  
6.852 

GEP- 
9 

SHC- 

110 
8 
5 
4 
Addition 
RMSE 
+ , -, * , /, x2, 
sqrt  

0.874  
0.935  
5.105  
7.069  

GEP- 
10 

9
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

| GEP | Model Settings |  |  |  |  |  |  | Evaluation Parameters |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Models | Chromosomes | Head | Gene | Constant / | Linking | Fitness | Model | R2 | R | MAE | RMSE |
|  |  | Size |  | Gene | Function | Function | Function |  |  |  |  |
| SHC- | 160 | 8 | 4 | 6 | Addition | RMSE | + , -, * , /, sqrt, | 0.938 | 0.969 | 3.534 | 2.766 |
| GEP- |  |  |  |  |  |  | 3rt |  |  |  |  |
| 1 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 120 | 8 | 4 | 4 | Addition | RMSE | + , -, * , /, | 0.935 | 0.967 | 4.082 | 4.273 |
| GEP- |  |  |  |  |  |  | avg2, 3rt |  |  |  |  |
| 2 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 120 | 8 | 4 | 6 | Addition | RMSE | + , -, * , /, x2, | 0.922 | 0.961 | 4.015 | 3.999 |
| GEP- |  |  |  |  |  |  | sqrt, 3rt |  |  |  |  |
| 3 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 125 | 8 | 3 | 6 | Addition | RMSE | + , -, * , /, x2, | 0.907 | 0.952 | 4.277 | 6.358 |
| GEP- |  |  |  |  |  |  | 3rt |  |  |  |  |
| 4 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 75 | 8 | 3 | 6 | Addition | RMSE | + , -, * , /, x2, | 0.864 | 0.930 | 5.104 | 7.044 |
| GEP- |  |  |  |  |  |  | sqrt, 3rt |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 50 | 8 | 3 | 6 | Addition | RMSE | + , -, * , /, x2, | 0.904 | 0.951 | 4.406 | 6.195 |
| GEP- |  |  |  |  |  |  | 3rt |  |  |  |  |
| 6 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 25 | 8 | 3 | 4 | Addition | RMSE | + , -, * , /, x2, | 0.889 | 0.943 | 5.306 | 7.190 |
| GEP- |  |  |  |  |  |  | avg2, 3rt |  |  |  |  |
| 7 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 140 | 6 | 4 | 6 | Addition | RMSE | + , -, * , / | 0.912 | 0.955 | 4.534 | 6.195 |
| GEP- |  |  |  |  |  |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 90 | 6 | 3 | 4 | Addition | RMSE | + , -, * , /, x2, | 0.901 | 0.949 | 4.907 | 6.852 |
| GEP- |  |  |  |  |  |  | sqrt, 3rt |  |  |  |  |
| 9 |  |  |  |  |  |  |  |  |  |  |  |
| SHC- | 110 | 8 | 5 | 4 | Addition | RMSE | + , -, * , /, x2, | 0.874 | 0.935 | 5.105 | 7.069 |
| GEP- |  |  |  |  |  |  | sqrt |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |  |  |  |

## PDF Page 010

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Table 7 
Details of genetic operator for optimized GEP model (SHC-GEP 1).  

General Setting 
Parameters 
Setting 

Model 
SHC-GEP-1 
SHC-GEP-2 
SHC-GEP-3 

Genetic Operators 
Gene Transportation rate  
0.00277  
0.00277  
0.00277 
Gene recombination rate  
0.00277  
0.00277  
0.00277 
Open point recombination rate  
0.00277  
0.00277  
0.00277 
RIS transportation rate  
0.00546  
0.00546  
0.00546 
Two-point recombination rate  
0.00277  
0.00277  
0.00277 
Inversion rate  
0.00546  
0.00546  
0.00546 
Mutation Rate  
0.00138  
0.00138  
0.00138 
IS Transportation rate  
0.00546  
0.00546  
0.00546  

√
√
√
√
√

∑
n

(Ai −Fi)2

i=1

(5)  

RMSE =

n

√
√
√
√
√

∑
n

(Ai −Fi)2

RRMSE = 1

i=1

(6)  

|E|

n

i [log(Fi + 1) −log(Ai + 1) ]2
√

∑n

RMSLE =
1
n

(7)  

∑
n

(Ai −Ai)(Fi −Fi)

(Fi −Fi)2
√
(8)  

i=1

R =

∑
n

(Ai −Fi)2 ∑
n

i=1

i=1

PI = σ = RRMSE

1 + R
(9)  

(ntrain −ntest

)

(ntest

)

σtest
(10)  

OBF =

σtrain + 2

ntotal

ntotal

Whereas Ai = Ith actual value, Fi = Ith forecasted value, A = mean of actual values, F = mean of forecasted values, n = total number of 
points, ntrain = total number training data points, ntest = total number testing data points, and ntotal = total number of testing data 
points. 

Additionally, some other criteria were also suggested in literature [67], which are also determined for the cross-validation of the 
GEP models performed on the testing dataset of the deployed models. The eligibility condition of an efficient model defined using the 
slope of regression lines (k or k’) is in the range of 0.85–1.15. Similarly, the determination coefficient among the actual and predicted 
values (Ro

2) or among predicted and actual values (Ro
’2) (through the origin) ought to be near 1 [68,69]. Likewise, the performance 
indexes m and n should be lower than 0.1 [70]. The formulation for the outside evaluation of the models is given in Eqs. (11)-(16). 

∑
n

(AixFi)

i=1

)
(11)  

k =

∑
n

(

A2

i

i=1

∑
n

(AixFi)

k′ =

)
(12)  

i=1

∑
n

(

F2

i

i=1

∑
n

(

)2

Fi −Ao

i

i = k xFi
(13)  

R2

o = 1 −

i=1

)2,
Ao

(

∑
n

Fi −Fo

i

i=1

10
```

[EXTRACTION_LIMITATION: Table 7 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 011

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

∑
n

(

)2

Ai −Fo

i

R′2

i=1

i = k′xAi
(14)  

o = 1 −

)2,
Fo

∑
n

(

Ai −Ao

i

i=1

Fig. 5. Statistical assessment of SHC-GEP-1 model (a) Difference graph of actual and forecasted values (b) Regression line difference of training and 
testing dataset (c) Absolute error difference between actual and forecasted values (d) Absolute percent error. 

11
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

m =
R2 −R2

o
R2
(15)  

n =
R2 −R′2

o
R2
(16)  

4. Results and discussion 

4.1. GEP based models assessment 

In this study, three of the best models were evaluated based on the highest value for R and R2 obtained. The values achieved for the 
R and R2 for the models SHC-GEP 1, SHC-GEP 2, and SHC-GEP 3 are (0.969, 0.9384), (0.967, 0.935), and (0.961, 0.923) respectively, 
in the training phase. These three models are further evaluated by measuring different statistical errors approach mentioned in the 
model evaluation criteria section. The analysis or selection for the best model is based on the least statistical errors obtained and the 
values of R and R2 nearer to 1. The other parameters, such as PI and OBF were likewise evaluated according to their best match on the 
criterion. 

The results of R and R2 obtained from the SHC-GEP 1 model for the testing dataset are 0.938 (> 0.8) and 0.880 (> 0.7), respectively, 
which itself defines the efficiency of the model. Fig. 5 (b) illustrates the difference in the slope of regression lines for the training and 
testing phase. The deviation between experimental and predicted values are presented in Fig. 5 (a), which shows that most of the 
experimental values are perfectly traced by predicted values. The difference is measured with an absolute error between the actual and 
predicted values are represented graphically in Fig. 5 (c). By further analysing the error, it is found that the average absolute percent 
error for the predicted values is below 14.8%, and around 80% of the data have an absolute percent error less than 30%, which can be 
illustrated from the absolute percent error histogram Fig. 5 (d). 

All the statistical approaches were employed on the SHC-GEP 1 model to evaluate its efficiency, which is listed in Table 8. The 
results obtained by applying different statistical errors, including MAE, RSE, NSE, RMSE, RRMSE, and RMSLE are 3.53, 0.06, 0.94, 
4.91, 0.38, and 0.02, respectively, for the training set; similarly, the values measured for the testing set are 3.72, 0.12, 0.94, 5.07, 0.43, 
and 0.006 respectively. The values calculated for the training and testing dataset are comparatively the same, which indicates the 
accuracy of the model. Performance indexes were also evaluated for the SHC-GEP 1 model, which obtained a value of 0.11 and 0.125 
for training and testing sets, respectively, which are further utilized to assess the model with the objective function, which is calculated 
as 0.119 and successfully accomplished the criteria for overfitting problem and efficiency of the model. 

Furthermore, the list of statistical results for the cross validation has been mentioned in Table 9. For the SHC-GEP 1, the value for 
the slope of regression lines k and k’ are 0.9654 and 0.9596, respectively. Likewise, Ro’2 and Ro

2 had achieved a value of 0.9452 and 
0.9452, respectively, for the testing set. Similarly, model performance indices m and n were also examined for the final verification of 
the model and hence achieved a value of −0.0737 and −0.0737, respectively. In short, the SHC-GEP 1 model has successfully 
accomplished all the criterion which describes the ability of prediction. 

The SHC-GEP 2, R and R2 values for the testing datasets are 0.919 (> 0.8) and 0.845 (> 0.7), respectively, as demonstrated in Fig. 6 
(b). Similarly, the regression analysis of SHC-GEP 3 can be seen in Fig. 7(b), with R and R2 for the testing dataset equals to 0.938 and 
0.879. The complete error analysis for SHC-GEP 2 and SHC-GEP 3 is demonstrated in Fig. 6(a, c, d) and Fig. 7(a, c, d), respectively. For 
the SHC-GEP 2, it can be seen that the average absolute percent error is below 25.5% and almost 61% of the data have an absolute 
percent error less than 30%. While for the SHC-GEP 3, the average absolute percent error is below 35.7% and around 58.4% of the data 
have an absolute percent error less than 30%. As presented in Table 8, the error statistics for models (SHC-GEP 1 and SHC-GEP 2) in 
both training and testing phase are lower and nearly equals to 0, with NSE approaching 1. Similarly, the SHC-GEP 3, satisfy the 
condition of PI and OBF and are lower than 0.2, while the SHC-GEP 2 fail to meet the prescribed criteria of PI < 0.2, in the testing 
phase. However, the cross-validation findings presented in Table 9, are in line with the suggested criteria. 

Comparatively, SHC-GEP-1 model was found to achieve maximum R and R2 and minimum error measures than SHC-GEP-2 and 
SHC-GEP-3 models. The MAE of the SHC-GEP-1 model is 13.4% (for training) and 8.9% (for testing) less than that of the SHC-GEP-2 
model, 11.9% (for training) and 13.01% (for testing) less than that of the SHC-GEP 3 model. Similarly, RMSE of the SHC-GEP-1 model 
is 35.2% (for training) and 33.9% (for testing) less than the SHC-GEP-2 model and 30.8% (for training) and 30.9% (for testing) less 
than SHC-GEP 3 model. By examining the results obtained, it is concluded that the SHC-GEP-1 model has the least statistical errors, 
making it the most reliable and accurate model. Since OBF depends on a PI, it implies that OBF for the SHC-GEP-1 model will also be 

Table 8 
GEP model statistical assessment results.  

Model 
Data type 
R 
R2 
MAE 
RSE 
RMSE 
RRMSE 
RMSLE 
NSE 
PI 
OBF 

SHC-GEP-1 
Train  
0.969  
0.938  
3.534  
0.062  
2.766  
0.384  
0.021  
0.943  
0.110  
0.119 
Test  
0.938  
0.880  
3.727  
0.124  
2.799  
0.439  
0.006  
0.944  
0.125 
SHC-GEP-2 
Train  
0.967  
0.935  
4.082  
0.065  
4.273  
0.394  
0.008  
0.940  
0.152  
0.185 
Test  
0.919  
0.845  
4.095  
0.155  
4.235  
0.522  
0.028  
0.923  
0.208 
SHC-GEP-3 
Train  
0.961  
0.922  
4.015  
0.077  
3.999  
0.419  
0.001  
0.929  
0.155  
0.161 
Test  
0.938  
0.879  
4.284  
0.121  
4.010  
0.489  
0.078  
0.935  
0.165  

12
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 012. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 8

| Model | Data type | R | R2 | MAE | RSE | RMSE | RRMSE | RMSLE | NSE | PI | OBF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SHC-GEP-1 | Train | 0.969 | 0.938 | 3.534 | 0.062 | 2.766 | 0.384 | 0.021 | 0.943 | 0.110 | 0.119 |
|  | Test | 0.938 | 0.880 | 3.727 | 0.124 | 2.799 | 0.439 | 0.006 | 0.944 | 0.125 |  |
| SHC-GEP-2 | Train | 0.967 | 0.935 | 4.082 | 0.065 | 4.273 | 0.394 | 0.008 | 0.940 | 0.152 | 0.185 |
|  | Test | 0.919 | 0.845 | 4.095 | 0.155 | 4.235 | 0.522 | 0.028 | 0.923 | 0.208 |  |
| SHC-GEP-3 | Train | 0.961 | 0.922 | 4.015 | 0.077 | 3.999 | 0.419 | 0.001 | 0.929 | 0.155 | 0.161 |
|  | Test | 0.938 | 0.879 | 4.284 | 0.121 | 4.010 | 0.489 | 0.078 | 0.935 | 0.165 |  |

## PDF Page 013

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Table 9 
External validation results of GEP models.  

Model 
SHC-GEP-1 
SHC-GEP-2 
SHC-GEP-3 

k  
0.9654  
0.8895  
0.9212 
k’  
0.9596  
1.0133  
0.9984 
Ro^2  
0.9452  
0.9123  
0.9307 
Ro’^2  
0.9452  
0.9127  
0.9307 
m  
-0.0737  
-0.0793  
-0.0585 
n  
-0.0737  
-0.0798  
-0.0586  

the lowest and nearer to zero. OBF of SHC-GEP-2 and SHC-GEP-3 model is 36% and 26% greater than SHC-GEP-1, indicating that SHC- 
GEP 1 is comparatively the robust model and completely free from overfitting problem. Thus, based on, high R and R2 value, fewest 
statistical errors, PI, and OBF, the SHC-GEP-1 model is determined to be the most efficient and accurately developed model with higher 
generalization ability. 

4.2. Formulation of SHC-GEP 1 model 

The SHC-GEP 1 model is created using FA, SF, LP, and CWB, as described in Section 3.2. Tables 6 and 7, lists a number of the hyper- 
parameters that are optimized to generate the optimal performing GEP model. The optimized model is achieved using a combination of 
basic mathematical operations (sqrt, 3rt) and arithmetic operations (+, -, *, and /) with an addition (+) as a linkage function between 
four sub-expression trees (Sub-ETs). The number of programmes in the population is determined by the population size (number of 
chromosomes). With a larger population, a run will take longer. Depending on how complicated the problem is and how many viable 
solutions there are, the ideal population size will vary. To discover models with the least amount of inaccuracy, different chromosomes 
are investigated. The programme was run until either there was no longer a discernible increase in the models’ performance, or the 
runs ended on their own. The number of heads per gene are factors in the chromosomal layouts of the models developed. The 
complexity of each term in the generated model is determined by the head size. Different sub-expression trees (sub-ETs) are encoded by 
each gene. The head size and gene count are examined at various levels. The complete ETs constituted the SHC-GEP 1, are shown in  
Fig. 8. The simplified formulation deduced from these ETs is presented in Eqs. (17)-(21), that can be used to forecast the crack width 
after ECC self-heal. 

CWA =
G1 + G2 + G3 + G4
(17)  

(CWB + 8.9487) −FA
3
√

(√

3SF + 6.1249
)

(18)  

G1 =

G2 = CWB −
CWB −0.079SF −21.0284
3√
(19)  

(̅̅̅̅̅̅̅̅̅̅̅

CWB
√

)

G3 = LP

+ CWB −14.791

−297.38 −2CWB
(20)  

(̅̅̅̅̅̅̅̅̅̅̅

CWB
√

)

G4 = −13.1188 + 10.5576

+ 5.6393

CWB
(21)  

4.3. Linear regression model (LRM) comparison and assessment 

To forecast the capability of self-healing concrete i.e., CWA, conventional linear regression models (LRM) have also been created 
based on comparable datasets, and the outcomes are compared with optimized GEP model (SHC-GEP 1). Regression analysis is a simple 
technique utilized by different researchers for creating models for predicting the materials behaviour. In current study, the multi­
variable linear least squares regression (LLSR) [71] based LRM was used to get a perspective of the GEP technique’s predictive po­
tential in contrast to the traditional statistical method. When using LLSR, the sum-of-squared residuals are minimized while taking into 
consideration any cross-equation constraints, effecting the model parameters. The empirical expression of CWA using LRM-LLSR in 
terms of FA, SF, LP, and CWB is given as Eq. (22). 

WA = 956580.8 +
(620.7807FA) + (145.165SF) + (161.04LP) + (0.8284CWA)
(22) 

The results obtained from the statistical assessment and external validation of are given in Tables 10 and 11, respectively. The 
comparative analysis for the outcomes of SHC-GEP 1 and LRM-LLSR model is shown in Fig. 9. The SHC-GEP 1 model has the lowest 
statistical parameters, such as RMSE, followed by regression models. Also, the R (training) for CWA outcomes predicted using SHC-GEP 
1 is around 5% higher. Similarly, the GEP model beats linear regression in terms of R2 during the training phase by 10%, indeed the 
statistical errors of SHC-GEP 1 are much lesser. The RMSE (training) of the LRM-LLSR model is around 176% greater than that of the 
SHC-GEP 1model, showing that conventional regression models are inaccurate at predicting the final crack thickness. The OBF of the 
GEP model is 160% lower than the OBF of the linear regression model, demonstrating the GEP’s superior performance on unseen data 

13
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 013. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 9

| Model | SHC-GEP-1 | SHC-GEP-2 | SHC-GEP-3 |
| --- | --- | --- | --- |
| k | 0.9654 | 0.8895 | 0.9212 |
| k’ | 0.9596 | 1.0133 | 0.9984 |
| Ro^2 | 0.9452 | 0.9123 | 0.9307 |
| Ro’^2 | 0.9452 | 0.9127 | 0.9307 |
| m | -0.0737 | -0.0793 | -0.0585 |
| n | -0.0737 | -0.0798 | -0.0586 |

## PDF Page 014

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 6. Statistical assessment of SHC-GEP-2 model (a) Difference graph of actual and forecasted values (b) Regression line difference of training and 
testing dataset (c) Absolute error difference between actual and forecasted values (d) Absolute percent error of forecasted values. 

(testing dataset). In fact, the OBF of LRM-LLSR model is higher than 0.2 (i.e., 0.308), showing the inappropriate and unacceptable 
prediction for the unseen data. Also, it can be clearly seen in Fig. 9, that the range of application of regression models is not clear 
because they forecast the CWA negatively since they are ineffective at capturing the self-healing ability of ECC. 

The comparative analysis between GEP based model and conventional regression model, under the same conditions, proves that 
machine learning models have the generalization capability, when applied to the fresh and unseen data and they are not just the 
correlations. While the conventional statistical regression approaches have several constraints, including the assumption that residuals 

14
```

## PDF Page 015

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 7. Statistical assessment of SHC-GEP-3 model (a) Difference graph of actual and forecasted values (b) Regression line difference of training and 
testing dataset (c) Absolute error difference between actual and forecasted values (d) Absolute percent error of forecasted values. 

are normal and that issue is connected to a projected model by a set of pre-defined relationships that might be either linear or non- 
linear [68]. Contrarily, the results of GEP-based modelling, have a substantially higher generalization ability and have recognized 
the non-linear relation between the input and output variables more effectively. 

15
```

## PDF Page 016

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 8. Expression tree for SHC-GEP-1 model.  

Table 10 
Statistical assessment results of LRM model.  

Model 
Data type 
R 
R2 
MAE 
RSE 
RMSE 
RRMSE 
RMSLE 
NSE 
PI 
OBF 

LRM-LLSR 
Train  
0.9221  
0.8502  
5.9704  
0.149  
7.64  
0.5965  
0.0258  
0.861  
0.310  
0.3089 
Test  
0.9  
0.81  
5.2389  
0.220  
6.770  
0.5851  
0.0237  
0.900  
0.307  

Table 11 
External validation results of LRM model.  

Model 
k 
k’ 
Ro2 
Ro’2 
m 
n 

LRM-LLSR  
0.895  
1.000  
0.839  
0.849  
0.013  
0.002  
1.004  
0.879  
0.903  
0.900  
-0.115  
-0.111  

4.4. Parametric and sensitivity analysis of SHC-GEP 1 model 

For all input parameters, including FA, SF, LP, and CWB, relative contribution (r) was calculated while taking the forecasting 
parameter of CWA into account using optimized GEP model (SHC-GEP 1). It was calculated to establish a solid and intuitive grasp of 
how each input variable affected the model’s outputs. Greater r values for any predictor often show a positive influence on model 
forecasts. The trends between individual input variable and the expected outcome shown in Fig. 10. The results indicate that the initial 
crack width contributes positively and significantly affects the prediction of crack width post self-healing. As shown in Fig. 10 (a-c), the 
amount of FA, SF, and LP has an inverse connection with the output variable, and their respective proportional contributions are 
0.73%, 2.91%, and 7.91%. On the other hand, as seen in Fig. 10 (d), the CWB displays a direct relationship to the output. The final 
crack width after self-healing is significantly influenced by the CWB, which contributes 87%. Additionally, the investigation shows that 
the amount of admixtures has a beneficial effect on the crack width post self-healing with cumulative percentage contribution equals to 
11.55%. Furthermore, the relative contribution of FA, SF, LP and CWB is presented in Fig. 11, showing that CWB is the most and FA is 
the least sensitive variable. 

It has been discovered that fly ash-cement paste has larger reductions of total capillary pores than cement paste. They grew in 
tandem with an increase in the fly ash replacement ratio. It can be said that the fly ash-cement mixture has the capacity to self-heal 

16
```

### Detected grid for Table 10

| Model | Data type | R | R2 | MAE | RSE | RMSE | RRMSE | RMSLE | NSE | PI | OBF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LRM-LLSR | Train | 0.9221 | 0.8502 | 5.9704 | 0.149 | 7.64 | 0.5965 | 0.0258 | 0.861 | 0.310 | 0.3089 |
|  | Test | 0.9 | 0.81 | 5.2389 | 0.220 | 6.770 | 0.5851 | 0.0237 | 0.900 | 0.307 |  |

### Detected grid for Table 11

| Model | k | k’ | Ro2 | Ro’2 | m | n |
| --- | --- | --- | --- | --- | --- | --- |
| LRM-LLSR | 0.895 | 1.000 | 0.839 | 0.849 | 0.013 | 0.002 |
|  | 1.004 | 0.879 | 0.903 | 0.900 | -0.115 | -0.111 |

## PDF Page 017

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Fig. 9. Comparison of SHC-GEP 1 and LRM model.  

Fig. 10. Parametric analysis of SHC-GEP-1 model (a) Fly ash (b) Silica fume (c) Limestone powder (d) Crack width before self-healing.  

17
```

## PDF Page 018

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

small cracks brought on by shrinking [72]. Fly ash-containing specimens create finer cracks than specimens without fly ash when 
subjected to cracking pressures. The pozzolanic reaction in fly ash has a lot of potentials to enhance the self-healing properties that 
emerge from the generation of new C-S-H compounds, which is also significant to highlight. Fly ash and un-hydrated cementitious 
materials are encouraged to hydrate in the presence of water, which in turn encourages self-healing. Specimens healed in water 
immersion accomplish higher self-healing than those treated to wet-dry cycles [73]. Wider cracks made crystalline admixture less 
efficient in self-healing, whereas cracks developed later in life, made the combination containing silica fume more successful [74]. 

The mechanical and transport properties of ECC that have been exposed to Na2SO4 solution are well restored, especially with LP. 
ECC can maintain its high durability in a sulphate environment because, after self-healing, the cracks are naturally sealed off to prevent 
outside corroding ions from reaching the matrix. It suggests that the integration of LP can enhance the self-healing behaviour of ECC 
since specimens with LP perform better in terms of self-healing than specimens without LP. The mixture with additional LP has the 
shortest crack width. And the least sorptivity coefficient, that has dropped at the fastest pace after healing. In contrast, the sorptivity 
coefficient of the specimen without LP drops at a slower rate than that of the mix with LP [75]. Furthermore, the initial crack width has 
a significant impact on the self-healing threshold and rate. After 28 days of self-healing, the specimens with initial crack widths smaller 
than 0.25 mm achieve adequate crack healing, as the damaged areas of the restored specimens create a persistent hydrated substance 
[73]. 

Thus, it can be concluded in the context of the mentioned literature, that the developed SHC-GEP 1 model is robust and efficient for 
the CWA prediction, as the parametric and sensitivity showed the in-line pattern of association of the CWA with the considered input 
variables. 

5. Conclusion 

This work demonstrated the use of gene expression programming (GEP) approach for the construction of models that is capable of 
forecasting the self-healing capability, i.e., the crack width after self-healing (CWA) of different cementitious materials, such as fly ash 
(FA), silica fume (SF), and limestone powder (LP). The suggested empirical model is based on a distributed database of various factors 
discovered via earlier experiments done in literature. Among ten different GEP models, the best model was selected based on detailed 
statistical analysis and cross-validation checks. Also, the comparison of the optimized model with the conventional linear regression 
model (LRM) based on multivariable linear least square regression (LLSR). The following are the conclusions made from the conducted 
research work: 

When compared to linear regression models, the optimized GEP model (SHC-GEP 1) exhibits the greatest R and the lowest error 
checks. The SHC-GEP 1 performs well, with R, MAE, RMSE, RSE, and PI values for the training data are 0.9687, 3.534, 2.766, 0.062, 
and 0.11, respectively, and 0.938, 3.727, 2.799, 0.124, and 0.125, respectively, for the testing data. The RMSE of the SHC-GEP 1 model 
is 55% less than that of the LRM-LLSR model, with R2 greater than 5%. 

The SHC-GEP 1 model offers improved performance in comparison to LRM-LLSR model and offers an empirical formulation that is 
free from overfitting issue and is appropriate for predicting the self-healing capacity of engineering cementitious concrete. Addi­
tionally, the GEP model precisely satisfies the requirements for external validation, but the LRM-LLSR does not match the suggested 
criteria for the PI and OBF and are greater than 0.2. 

The parametric analysis demonstrates that the suggested SHC-GEP 1 model successfully included the effect of input factors and 
accurately forecast the CWA. Indeed, the parametric trends showed the in-line pattern of association of the CWA with the considered 
input variables. According to the results of the sensitivity analysis, the crack width before self-healing (CWB) is the most and FA is the 
least sensitive variable. 

Fig. 11. Sensitivity analysis of SHC-GEP-1 model.  

18
```

## PDF Page 019

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

Funding 

The research was funded by the Ministry of Science and Higher Education of the Russian Federation as the grant Self-Healing 
Construction Materials (contract No. 075–15–2021–590 dated 04.06.2021). 

Declaration of Competing Interest 

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to 
influence the work reported in this paper. 

Data availability 

Data will be made available on request. 

Acknowledgements 

The authors are thankful to the Deanship of Scientific Research at Najran University for funding this work under the National 
Research Priorities funding programme grant code (NU/NRP/SERC/11/6). The authors also pay gratitude to CECOS University of IT 
and Emerging Science, Peshawar and National University of Science and Technology (NUST), Islamabad for providing a favorable 
research environment. 

Appendix A. Supporting information 

Supplementary data associated with this article can be found in the online version at doi:10.1016/j.cscm.2022.e01610. 

References 

[1] D. Gardner, et al., A survey on problems encountered in current concrete construction and the potential benefits of self-healing cementitious materials, Case 

Stud. Constr. Mater. 8 (2018) 238–247. 
[2] C. Karthik, R.M. Rao, Properties of bacterial-based self-healing concrete-A review, Int. J. ChemTech Res. 9 (2) (2016) 182–188. 
[3] M.G. Meharie, et al., Factors affecting the self-healing efficiency of cracked concrete structures, Am. J. Appl. Sci. Res. 3 (6) (2017) 80–86. 
[4] B. Han, et al., Smart concretes and structures: A review, J. Intell. Mater. Syst. Struct. 26 (11) (2015) 1303–1345. 
[5] Huang, H. and G. Ye, Numerical studies of the effects of water capsules on self-healing efficiency and mechanical properties in cementitious materials. Advances in 

materials science and engineering, 2016. 
[6] S. Luhar, S. Gourav, A review paper on self healing concrete, J. Civ. Eng. Res 5 (3) (2015) 53–58. 
[7] A. Talaiekhozani, M.Z. Abd, Majid, A review of self-healing concrete research development. J. Environ. Treat. Tech. 2 (1) (2014) 1–11. 
[8] M. Sahmaran, et al., Repeatability and pervasiveness of self-healing in engineered cementitious composites, Acids Mater. J. 112 (2015) 4. 
[9] M. Sahmaran, G. Yildirim, T.K. Erdem, Self-healing capability of cementitious composites incorporating different supplementary cementitious materials, Cem. 

Concr. Compos. 35 (1) (2013) 89–101. 
[10] Clear, C., The effects of autogenous healing upon the leakage of water through cracks in concrete. 1985. 
[11] C. Edvardsen, Water permeability and autogenous healing of cracks in concrete. Innovation in Concrete Structures: Design and Construction, Thomas Telford 

Publishing,, 1999, pp. 473–487. 
[12] M. S¸ ahmaran, ˙I.¨O. Yaman, Influence of transverse crack width on reinforcement corrosion initiation and propagation in mortar beams, Can. J. Civ. Eng. 35 (3) 

(2008) 236–245. 
[13] H.-W. Reinhardt, M. Jooss, Permeability and self-healing of cracked concrete as a function of temperature and crack width, Cem. Concr. Res. 33 (7) (2003) 

981–985. 
[14] S. Jacobsen, J. Marchand, H. Hornain, SEM observations of the microstructure of frost deteriorated and self-healed concretes, Cem. Concr. Res. 25 (8) (1995) 

1781–1790. 
[15] M. Wu, B. Johannesson, M. Geiker, A review: Self-healing in cementitious materials and engineered cementitious composite as a self-healing material, Constr. 

Build. Mater. 28 (1) (2012) 571–583. 
[16] T. Kamada, V.C. Li, The effects of surface preparation on the fracture behavior of ECC/concrete repair system, Cem. Concr. Compos. 22 (6) (2000) 423–431. 
[17] Li, V.C. and T. Kanda, Engineered cementitious composites for structural applications, 1998. 
[18] E. ¨Ozbay, et al., Self-Healing of Microcracks in High-Volume Fly-Ash-Incorporated Engineered Cementitious Composites, Acids Mater. J. 110 (2013) 1. 
[19] H. Huang, G. Ye, D. Damidot, Characterization and quantification of self-healing behaviors of microcracks due to further hydration in cement paste, Cem. Concr. 

Res. 52 (2013) 71–81. 
[20] A.R. Suleiman, A.J. Nelson, M.L. Nehdi, Visualization and quantification of crack self-healing in cement-based materials incorporating different minerals, Cem. 

Concr. Compos. 103 (2019) 49–58. 
[21] Zhou, J., et al. Developing engineered cementitious composite with local materials. in International conference on microstructure related durability of 

cementitious composites, Nanjing, China, 2008. 
[22] V.C. Li, E.-H. Yang, Self healing in concrete materials. Self Healing Materials, Springer,, 2007, pp. 161–193. 
[23] Z. Zhang, S. Qian, H. Ma, Investigating mechanical properties and self-healing behavior of micro-cracked ECC with different volume of fly ash, Constr. Build. 

Mater. 52 (2014) 17–23. 
[24] G. Yildirim, M. Sahmaran, H.U. Ahmed, Influence of hydrated lime addition on the self-healing capability of high-volume fly ash incorporated cementitious 

composites, J. Mater. Civ. Eng. 27 (6) (2015), 04014187. 
[25] M. Sahmaran, M. Li, V.C. Li, Transport properties of engineered cementitious composites under chloride exposure, Acids Mater. J. 104 (6) (2007) 604–611. 
[26] M.M. Alshihri, A.M. Azmy, M.S. El-Bisy, Neural networks for predicting compressive strength of structural light weight concrete, Constr. Build. Mater. 23 (6) 

(2009) 2214–2219. 
[27] S.R. Vadyala, et al., A review of physics-based machine learning in civil engineering, Results Eng. (2021), 100316. 

19
```

## PDF Page 020

```text
F. Althoey et al.                                                                                                                                                                                                        

Case Studies in Construction Materials 17 (2022) e01610

[28] A. Aldrees, et al., Multi-Expression Programming (MEP): Water Quality Assessment Using Water Quality Indices, Water 14 (6) (2022) 947. 
[29] K. Khan, et al., Prediction Models for Evaluating Resilient Modulus of Stabilized Aggregate Bases in Wet and Dry Alternating Environments: ANN and GEP 

Approaches, Materials 15 (13) (2022) 4386. 
[30] M. Ashfaq, et al., GEP tree-based computational AI approach to evaluate unconfined compression strength characteristics of Fly ash treated alkali contaminated 

soils, Case Stud. Constr. Mater. 17 (2022), e01446. 
[31] A. Abdalla, A. Salih, Mohammed, Surrogate Models to Predict the Long-Term Compressive Strength of Cement-Based Mortar Modified with Fly Ash, Arch. Comput. 

Methods Eng. (2022) 1–26. 
[32] S. Nazar, et al., Comparative study of evolutionary artificial intelligence approaches to predict the rheological properties of fresh concrete, Mater. Today 

Commun. 32 (2022), 103964. 
[33] M.I. Shah, et al., Machine learning modeling integrating experimental analysis for predicting the properties of sugarcane bagasse ash concrete, Constr. Build. 

Mater. 314 (2022), 125634. 
[34] A. Nafees, et al., Forecasting the Mechanical Properties of Plastic Concrete Employing Experimental Data Using Machine Learning Algorithms: DT, MLPNN, 

SVM, and RF, Polymers 14 (8) (2022) 1583. 
[35] K. Khan, et al., Multi Expression Programming Model for Strength Prediction of Fly-Ash-Treated Alkali-Contaminated Soils, Materials 15 (11) (2022) 4025. 
[36] F.E. Jalal, et al., Predictive modeling of swell-strength of expansive soils using artificial intelligence approaches: ANN, ANFIS and GEP, J. Environ. Manag. 289 

(2021), 112420. 
[37] M. Koopialipoor, et al., Introducing stacking machine learning approaches for the prediction of rock deformation, Transp. Geotech. 34 (2022), 100756. 
[38] Q. Yu, et al., Optimized support vector machines combined with evolutionary random forest for prediction of back-break caused by blasting operation, 

Sustainability 13 (22) (2021) 12797. 
[39] R. Kurda, et al., Mix design of concrete: Advanced particle packing model by developing and combining multiple frameworks, Constr. Build. Mater. 320 (2022), 

126218. 
[40] M.A. Bülbül, et al., A Hybrid ANN-GA Model for an Automated Rapid Vulnerability Assessment of Existing RC Buildings, Appl. Sci. 12 (10) (2022) 5138. 
[41] A. Bardhan, et al., A novel integrated approach of augmented grey wolf optimizer and ann for estimating axial load carrying-capacity of concrete-filled steel 

tube columns, Constr. Build. Mater. 337 (2022), 127454. 
[42] G. Chen, et al., Prediction of self-healing of engineered cementitious composite using machine learning approaches, Appl. Sci. 12 (7) (2022) 3605. 
[43] H.-H. Chu, et al., Sustainable use of fly-ash: Use of gene-expression programming (GEP) and multi-expression programming (MEP) for forecasting the 

compressive strength geopolymer concrete, Ain Shams Eng. J. 12 (4) (2021) 3603–3617. 
[44] P. Li, et al., Sustainable use of chemically modified tyre rubber in concrete: Machine learning based novel predictive model, Chem. Phys. Lett. (2022), 139478. 
[45] A. Nafees, et al., Predictive modeling of mechanical properties of silica fume-based green concrete using artificial intelligence approaches: MLPNN, ANFIS, and 

GEP, Materials 14 (24) (2021) 7531. 
[46] M.A. Khan, et al., Application of Gene Expression Programming (GEP) for the prediction of compressive strength of geopolymer concrete, Materials 14 (5) 

(2021) 1106. 
[47] H.A. Shah, et al., Prediction of compressive and splitting tensile strength of concrete with fly ash by using gene expression programming, Struct. Concr. 23 (4) 

(2022) 2435–2449. 
[48] M.A. Khan, et al., Compressive strength of fly-ash-based geopolymer concrete by gene expression programming and random forest, Adv. Civ. Eng. (2021) 2021. 
[49] F. Aslam, et al., Compressive strength prediction of rice husk ash using multiphysics genetic expression programming, Ain Shams Eng. J. 13 (3) (2022), 101593. 
[50] R. Asghar, et al., Predicting the Lateral Load Carrying Capacity of Reinforced Concrete Rectangular Columns: Gene Expression Programming, Materials 15 (7) 

(2022) 2673. 
[51] M.N. Amin, et al., Computational AI Models for Investigating the Radiation Shielding Potential of High-Density Concrete, Materials 15 (13) (2022) 4573. 
[52] A.A. Alabdullah, et al., Prediction of rapid chloride penetration resistance of metakaolin based high strength concrete using light GBM and XGBoost models by 

incorporating SHAP analysis, Constr. Build. Mater. 345 (2022), 128296. 
[53] A.H. Gandomi, D.A. Roke, Assessment of artificial neural network and genetic programming as predictive tools, Adv. Eng. Softw. 88 (2015) 63–72. 
[54] Y. Du, S. Li, S. Hayashi, Swelling–shrinkage properties and soil improvement of compacted expansive soil, Ning-Liang Highway, China Eng. Geol. 53 (3–4) 

(1999) 351–358. 
[55] C. Sharma, C. Ojha, Statistical parameters of hydrometeorological variables: standard deviation, SNR, skewness and kurtosis. Advances in Water Resources 

Engineering and Management, Springer,, 2020, pp. 59–70. 
[56] S.C. Brown, J.A. Greene, The wisdom development scale: Translating the conceptual to the concrete, J. Coll. Stud. Dev. 47 (1) (2006) 1–19. 
[57] M.K. Cain, Z. Zhang, K.-H. Yuan, Univariate and multivariate skewness and kurtosis for measuring nonnormality: Prevalence, influence and estimation, Behav. 

Res. Methods 49 (5) (2017) 1716–1735. 
[58] Z. Pan, F. Hiromi, T. Wee, Preparation of high performance foamed concrete from cement, sand and mineral admixtures, J. Wuhan. Univ. Technol. -Mater. Sci. 

Ed. 22 (2) (2007) 295–298. 
[59] M.-T. Puth, M. Neuh¨auser, G.D. Ruxton, Effective use of Pearson’s product–moment correlation coefficient, Anim. Behav. 93 (2014) 183–189. 
[60] A.H. Gandomi, et al., New design equations for elastic modulus of concrete using multi expression programming, J. Civ. Eng. Manag. 21 (6) (2015) 761–774. 
[61] G.N. Smith, Probability and statistics in civil engineering, Collins Prof. Tech. Books. (1986) 244. 
[62] J.R. Koza, R. Poli, Genetic programming. Search Methodologies, Springer,, 2005, pp. 127–164. 
[63] M. Sarıdemir, Genetic programming approach for prediction of compressive strength of concretes containing rice husk ash, Constr. Build. Mater. 24 (10) (2010) 

1911–1919. 
[64] A. Gholampour, A.H. Gandomi, T. Ozbakkaloglu, New formulations for mechanical properties of recycled aggregate concrete using gene expression 

programming, Constr. Build. Mater. 130 (2017) 122–145. 
[65] I.E. Frank, R. Todeschini, The Data Analysis Handbook, Elsevier,, 1994. 
[66] A.H. Gandomi, et al., A hybrid computational approach to derive new ground-motion prediction equations, Eng. Appl. Artif. Intell. 24 (4) (2011) 717–732. 
[67] V. Consonni, D. Ballabio, R. Todeschini, Evaluation of model predictive ability by external validation techniques, J. Chemom. 24 (3–4) (2010) 194–201. 
[68] A.H. Gandomi, et al., Nonlinear genetic-based models for prediction of flow number of asphalt mixtures, J. Mater. Civ. Eng. 23 (3) (2011) 248–263. 
[69] A.H. Gandomi, et al., A new prediction model for the load capacity of castellated steel beams, J. Constr. Steel Res. 67 (7) (2011) 1096–1105. 
[70] V.-N. Pham, E. Oh, D.E. Ong, Effects of binder types and other significant variables on the unconfined compressive strength of chemical-stabilized clayey soil 

using gene-expression programming, Neural Comput. Appl. 34 (11) (2022) 9103–9121. 
[71] T. Ryan, Modern Regression Method, John Willey & Sons. Inc,, New York, 1997. 
[72] P. Termkhajornkit, et al., Self-healing ability of fly ash–cement systems, Cem. Concr. Compos. 31 (3) (2009) 195–203. 
[73] P. Chindasiriphan, H. Yokota, P. Pimpakan, Effect of fly ash and superabsorbent polymer on concrete self-healing ability, Constr. Build. Mater. 233 (2020), 

116975. 
[74] D. Jaroenratanapirom, R. Sahamitmongkol, Effects of different mineral additives and cracking ages on self-healing performance of mortar. Proceedings of the 

6th Annual Concrete Conference, Phetchaburi,, Thailand, 2010. 
[75] X. Guan, et al., Effect of exposure conditions on self-healing behavior of engineered cementitious composite incorporating limestone powder, Cem. Concr. 

Compos. 114 (2020), 103808. 

20
```
