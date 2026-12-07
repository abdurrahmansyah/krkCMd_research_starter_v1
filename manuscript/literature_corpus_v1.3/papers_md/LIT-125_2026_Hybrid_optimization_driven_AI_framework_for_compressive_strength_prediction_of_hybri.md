---
paper_id: "LIT-125"
original_filename: "2026 Hybrid optimization-driven AI framework for compressive strength prediction of hybrid fiber-reinforced recycled aggregate concrete.pdf"
original_relative_path: "papers/2026 Hybrid optimization-driven AI framework for compressive strength prediction of hybrid fiber-reinforced recycled aggregate concrete.pdf"
original_pdf_sha256: "ed6b71234f3271ed3fb2ce1fe0613bd15012e39b5c20c1708480451827b75a2b"
title: "Hybrid optimization-driven AI framework for compressive strength prediction of hybrid fiber-reinforced recycled aggregate concrete"
authors: "Vishnuvardan Narayanamurthi"
year: 2026
journal_or_conference: "Next Materials"
doi: "10.1016/j.nxmate.2026.102416"
pdf_page_count: 19
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Next Materials 12 (2026) 102416 

Contents lists available at ScienceDirect

Next Materials

journal homepage: www.sciencedirect.com/journal/next-materials

Research article

Hybrid optimization-driven AI framework for compressive strength 
prediction of hybrid fiber-reinforced recycled aggregate concrete

Vishnuvardan Narayanamurthi a
, Upendra R Darla b, Madhava Krishna Reddy Gaddam b,  
Supriya Purumani c
, V Vinay d, B Visweswara Reddy e, Angoth Anurag f,  
Tejeswara Rao Maganti g,*

a Department of Civil Engineering, Easwari Engineering College, Chennai, Tamil Nadu, India
b Department of Civil Engineering, GMR Institute of Technology (GMRIT) - Deemed to be University, Rajam, Andhra Pradesh 532127, India
c Department of Civil Engineering, Geethanjalli College of Engineering and Technology, Cheeryal, Keesara, Medchal, Telangana, India
d Department of Civil Engineering, MVGR College of Engineering, Vizianagaram, Andhra Pradesh 535005, India
e Department of Civil Engineering, Aditya Institute of Technology and Management, Srikakulam, Tekkali, Andhra Pradesh 532201, India
f Department of Civil Engineering, University College of Engineering Kakinada (A), J.N.T.U.K., Kakinada, Andhra Pradesh, India
g Department of Civil Engineering, Dr. RVR NRI Institute of Technology – Deemed to be University, Agiripalli, Andhra Pradesh, India

A R T I C L E I N F O

A B S T R A C T

The optimization of fiber-reinforced high-strength concrete (FR-HSC) remains challenging due to complex 
nonlinear interactions among binder composition, fiber content, and mix proportions. This study proposes a 
hybrid optimization-driven AI framework integrating machine learning (ML), deep learning (DL), and hybrid 
optimization for accurate strength prediction and efficient mix design. A dataset of 392 samples, comprising 32 
experimental and 360 literature-based data points, was developed covering a wide range of material composi­
tions. Experimental results showed that the hybrid mix with 1.0% steel fiber and 0.45% polypropylene fiber 
achieved the highest 28-day compressive strength of 111.96 MPa, demonstrating the synergistic effect of fiber 
hybridization. Multiple ML models (SVR, RF, XGB-RR) and DL models (ANN, DCN, CNN-LSTM) were trained and 
optimized using a hybrid Genetic Algorithm–Bayesian Optimization (GA–BO) approach. Among all models, XGB- 
RR achieved the best performance with R² = 0.998 and RMSE = 1.397 MPa in training, and R² = 0.901 in testing, 
indicating strong predictive accuracy and generalization. SHAP analysis identified solution-to-binder ratio, steel 
fiber content, cement content, and superplasticizer dosage as the most influential parameters governing strength. 
An interactive GUI was also developed for real-time prediction and optimization. The proposed framework 
demonstrates high accuracy, interpretability, and practical applicability for sustainable FR-HSC mix design.

Keywords:
Machine learning
Deep learning
Hybrid optimization
Genetic algorithm
Bayesian optimization
SHAP
CNN–LSTM model

1. Introduction

The demand for high-performance and durable construction mate­
rials has led to significant advancements in concrete technology. High- 
strength concrete has gained attention due to its superior mechanical 
properties, making it suitable for infrastructure requiring enhanced 
strength and durability. The incorporation of fiber reinforcement further 
improves its mechanical performance by enhancing toughness, crack 
resistance, and impact resistance [1,2] However, optimizing the mix 
proportions of fiber-reinforced high-strength concrete remains a chal­
lenge due to the complex interactions between material components and 
their 
influence 
on 
mechanical 
properties 
[3]. 
Traditionally, 

* Corresponding author.
E-mail address: tejeswar.m@nriit.edu.in (T.R. Maganti). 

trial-and-error experimental methods have been employed to determine 
optimal mix designs, but these approaches are labor-intensive, time-­
consuming, and material-intensive [4,5]. In recent years, machine 
learning and deep learning techniques have emerged as powerful tools 
for predicting mechanical properties and optimizing mix designs in 
cementitious 
materials [6−8]. 
However, their 
application in 
fiber-reinforced high-strength concrete mix optimization is still in its 
early stages, with significant gaps that require further exploration.

Several studies have explored machine learning-based strength pre­
diction models for conventional and high-strength concrete [9−12]. 
Brahmeswari et al. [13] applied artificial neural networks and support 
vector machines to predict compressive strength based on mix 

https://doi.org/10.1016/j.nxmate.2026.102416
Received 18 April 2026; Received in revised form 19 May 2026; Accepted 1 June 2026  

Available online 4 June 2026 
2949-8228/© 2026 The Author(s). Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license ( http://creativecommons.org/licenses/by- 
nc-nd/4.0/ ). 
```

[EXTRACTION_LIMITATION: physical PDF page 001: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 001. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 002

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

composition, achieving higher accuracy than regression-based methods. 
Similarly, Kumar et al. [14] developed an extreme gradient boosting 
model, demonstrating its superior predictive capability over random 
forest and decision tree models. While these studies highlight the 
effectiveness of machine learning for predicting concrete strength, they 
primarily focus on conventional concrete, with limited applications in 
fiber-reinforced high-strength concrete, where the influence of fibers 
adds another layer of complexity to mix design optimization [15−18]. 
The presence of fibers alters mechanical properties by influencing stress 
distribution, crack propagation, and failure mechanisms [19−23], 
making it essential to incorporate advanced modelling techniques that 
can capture these complex interactions [24−27].

Jakubowski et al. [28] integrated artificial neural networks and 
random forest models to predict the mechanical behavior of 
steel-fiber-reinforced concrete, showing that ensemble models provide 
more reliable predictions. However, while ensemble models improve 
accuracy, they lack the ability to model time-dependent strength evo­
lution. Recent advancements in deep learning [29−31], such as long 
short-term memory networks, have proven effective in capturing 
time-series behavior in engineering applications [32,33]. Sharma et al. 
[34] applied long short-term memory models for strength evolution 
modelling, demonstrating their ability to capture curing-dependent 
strength gains more effectively than traditional machine learning 
models. Despite these advancements, deep learning approaches have not 
been widely explored in fiber-reinforced high-strength concrete, 
particularly in modelling how strength evolves over different fibers [35, 
36]. The lack of studies using hybrid deep learning models, such as 
convolutional neural network long short-term memory models, which 
combine spatial and temporal learning, highlights a key research gap in 
predicting time-dependent strength behavior in complex concrete 
mixes.

Another major challenge in concrete mix optimization is the reliance 
on conventional optimization techniques that may not efficiently handle 
the nonlinear relationships governing mechanical properties. While 
response surface methodology has been widely used for mix proportion 
optimization [37,38], its ability to explore complex, high-dimensional 
design spaces is limited. In recent years, genetic algorithms and 
Bayesian optimization have emerged as promising alternatives for 
optimizing concrete mix designs [39−41]. Rahman et al. [42] applied 
genetic algorithms to optimize self-compacting concrete mixes, while 
Chen et al. [43] used Bayesian optimization to fine-tune mix parameters 
for maximum compressive strength. While these studies [44−47]
highlight the potential of artificial intelligence-driven optimization 
techniques, they primarily focus on a single optimization method. Ge­
netic algorithms provide strong global search capabilities but may 
converge to suboptimal solutions due to randomness in their evolution 
process [48,49]. Bayesian optimization, on the other hand, efficiently 
fine-tunes parameters but may struggle with global search in 
high-dimensional spaces [50,51]. The combination of genetic algo­
rithms and Bayesian optimization has not been widely explored in 
concrete mix design, presenting an opportunity to leverage both global 
search and local refinement capabilities to identify optimal mix pro­
portions efficiently.

A critical limitation in current machine learning applications in 
concrete mix design is the lack of interpretability. Most studies focus on 
achieving high prediction accuracy without providing insights into the 
influence of individual mix components on mechanical performance. 
Machine learning models often function as black boxes, making it 
difficult to extract meaningful information about how each mix pro­
portion affects strength. The integration of explainable artificial intel­
ligence methods, such as SHapley additive explanations [52,53], has the 
potential to address this issue by ranking the importance of different 
input parameters and their contributions to predicted strength values 
[54,55]. Few studies [56−58] have incorporated explainable artificial 
intelligence in concrete mix optimization, limiting the ability of re­
searchers and engineers to make informed material selection and mix 

proportion adjustments.

Despite the advancements in artificial intelligence-driven concrete 
mix design, there is still a lack of real-world implementation of machine 
learning models in practical engineering tools. Most studies remain 
confined to academic research, with limited efforts to develop user- 
friendly platforms that can assist engineers in mix proportion selec­
tion. The development of a graphical user interface that integrates ma­
chine learning, deep learning, and hybrid optimization techniques 
would provide a practical decision-support tool, bridging the gap be­
tween research and field applications. An interactive system that allows 
users to input mix parameters, obtain machine learning-based strength 
predictions, optimize mix proportions using genetic algorithm and 
Bayesian optimization, and visualize feature importance through 
SHapley additive explanations analysis would significantly enhance the 
applicability of artificial intelligence in concrete technology.

1.1. Research contribution

To address the limitations, this study presents a hybrid optimization- 
driven framework integrating machine learning, deep learning, and 
advanced optimization techniques for fiber-reinforced high-strength 
concrete mix design. The research contributions of this study are as 
follows:

1.1.1. Advanced AI-driven strength prediction
This study develops a hybrid AI framework that integrates both 
machine learning and deep learning to improve the accuracy and reli­
ability of strength prediction for fiber-reinforced high-strength concrete. 
By incorporating both static and time-dependent modelling approaches, 
the framework enhances predictive capabilities beyond conventional 
models.

1.1.2. Hybrid optimization for improved prediction accuracy
A novel integration of genetic algorithms and Bayesian optimization 
is used to fine-tune AI models, ensuring optimal hyperparameter selec­
tion for better strength estimation. This hybrid approach enhances 
model efficiency and accuracy by combining global search with local 
refinement strategies.

1.1.3. Deep learning for strength evolution modelling
The study introduces an AI-based method to capture time-dependent 
strength development trends, providing insights into curing effects. 
Unlike conventional methods, this approach effectively models strength 
gain over different curing ages, offering a more dynamic prediction 
framework.

1.1.4. Explainable AI for model interpretability
To enhance transparency in AI-based predictions, SHAP analysis is 
incorporated, enabling engineers to understand the contribution of each 
mix component to the predicted mechanical properties. This interpret­
ability ensures that AI models are not just black-box predictors but also 
provide valuable insights for material selection.

1.1.5. Development of a decision-support system for practical 
implementation

A graphical user interface is designed to integrate AI-based strength 
prediction and parameter analysis into a user-friendly platform. This 
system allows engineers and researchers to input mix proportions, 
obtain real-time strength predictions, and analyze influencing parame­
ters, bridging the gap between AI research and industry application.

This study establishes a new benchmark for AI-driven strength pre­
diction in concrete mix design by integrating hybrid optimization, deep 
learning innovations, explainable AI, and a real-world decision-support 
tool for engineering applications.

2 
```

## PDF Page 003

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

1.2. Novelty of the study

The key novelty and contributions of the present study are summa­
rized as follows: (i) A unified hybrid optimization-driven artificial in­
telligence framework is proposed by integrating machine learning, deep 
learning, and a combined Genetic Algorithm–Bayesian Optimization 
(GA–BO) strategy for predicting the compressive strength of fiber- 
reinforced high-strength concrete. (ii) Unlike existing studies that rely 
on a single optimization or learning approach, this work systematically 
compares multiple ML and DL models and demonstrates the superiority 
of a GA–BO-optimized XGB–RR model for strength prediction. (iii) The 
study incorporates hybrid fiber-reinforced experimental data along with 
an extensive literature database, improving model robustness and 
generalization across a wide range of mix compositions. (iv) Explainable 
artificial intelligence using SHAP is employed to quantitatively interpret 
the influence of key mix parameters, bridging the gap between data- 
driven prediction and physical understanding of concrete behavior. (v) 
A practical graphical user interface (GUI) is developed to translate the 
proposed framework into a real-time decision-support tool for mix 
design optimization, enhancing its applicability in engineering practice.

2. Integrated modeling and proposed framework

2.1. Methodology

This study proposes a hybrid optimization-driven machine learning 
and deep learning framework for predicting the mechanical strength and 
optimizing the mix design of fiber-reinforced high-strength concrete 
(HSC). The workflow systematically integrates data preparation, model 
development, optimization, interpretability, and deployment stages to 
ensure both predictive reliability and practical usability. The process 
begins with comprehensive data collection and preprocessing, where 
both experimental and literature-based datasets were compiled, 
cleaned, and normalized to maintain dimensional consistency. 
Following this, correlation analysis and descriptive statistical evaluation 
were carried out to identify relationships among input parameters and to 
ensure the data distribution was realistic and balanced. These analyzes 
helped to reveal the interdependence between binder composition, ag­
gregates, and fiber content with compressive strength, ensuring the 
reliability of input features used for modelling.

The refined dataset was then utilized to train several machine 
learning (SVR, RF, XGB) and deep learning models (ANN, DCN, and 
CNN–LSTM) to predict the compressive strength of HSC. Optimal model 
configurations were determined through hyperparameter tuning using a 
combination of Genetic Algorithm (GA) and Bayesian Optimization 
(BO), enhancing convergence speed and global search accuracy. The 
selected best-performing model from this optimization phase was then 
evaluated using multiple statistical performance indicators such as R², 
RMSE, MAE, and MAPE, to ensure accuracy, robustness, and general­
ization capability. After model calibration, the predictive results were 
compared between experimental and modeled outputs for both training 
and testing datasets. Further, absolute error distribution analysis was 
performed to visualize the deviation between predicted and experi­
mental strengths, highlighting the model consistency across the strength 
range. To ensure interpretability and to understand the influence of each 
input, SHAP (SHapley Additive Explanations) analysis was conducted, 
quantifying the contribution of each variable, such as binder content, 
fiber dosage, and admixture proportion, toward the final strength pre­
diction. This interpretability step provided clear insights into material 
design sensitivity and confirmed that the model decisions aligned with 
physical and engineering expectations.

Finally, a graphical user interface (GUI) was developed to provide an 
interactive platform integrating the trained models, optimization mod­
ules, and visualization tools. The GUI enables users to input mix pa­
rameters, predict compressive strength in real-time, perform 
GA–BO–based optimization for strength or cost objectives, and generate 

downloadable mix reports. The proposed framework not only advances 
the practical implementation of data-driven modelling in concrete mix 
design but also provides an efficient and transparent decision-support 
tool for sustainable and high-performance HSC development.

2.2. Machine learning and deep learning models

This study employs a combination of machine learning (ML) and 
deep learning (DL) models to predict the mechanical properties of fiber- 
reinforced high-strength concrete (FR-HSC). The selected models 
include traditional ML models, hybrid models, and advanced DL models 
to capture both static and time-dependent strength behavior.

2.2.1. Support vector regression (SVR)
SVR is a kernel-based supervised learning method that constructs a 
regression function by mapping input data into a higher-dimensional 
feature space. The model aims to find an optimal hyperplane that fits 
the data with minimal error within an ε-insensitive margin. The 
regression function is defined as 

f(x) =
< w
.
φ (x)
>
+ b 

where ϕ(x) represents the nonlinear mapping, www the weight vector, 
and b the bias term. The optimization problem minimizes both the 
model complexity and prediction error: 

⎧
⎨

yj −f(xi) ≤
ε + εi
f(xi) −
yj ≤
ε +
εi

1
2‖ w ‖2 + C
∑
n

*) s.t

*

(εi −εi

⎩

εi ≥0,
εi

* ≥0 

i=1

where C is the regularization parameter, and ξi,ξi* are slack variables. 
The radial basis function (RBF) kernel was used to capture nonlinear 
relationships, and parameters C, γ, and ε were tuned using Bayesian 
optimization.

2.2.2. Random forest (RF)
RF is an ensemble learning method that aggregates multiple decision 
trees to improve robustness and prediction accuracy. Each tree is trained 
on a bootstrap sample of the data, and the final prediction is obtained by 
averaging the individual tree outputs: 

y =
1
T

∑
T

ht (x)

t=1

where ht(x) denotes the prediction from the tth tree and T is the number 
of trees in the ensemble. The stochastic nature of RF minimizes over­
fitting and enhances generalization. The number of trees, maximum 
depth, and minimum sample split were optimized for the best balance 
between model bias and variance. The RF model also provides inherent 
feature importance, which supports interpretability of variable 
contributions.

2.2.3. Extreme gradient boosting with ridge regularization (XGB-RR)
XGB-RR is an advanced boosting algorithm that builds decision trees 
sequentially, where each new tree corrects the residuals of previous it­
erations. Ridge regularization was incorporated to control overfitting 
and stabilize model weights. The objective function is 

∑
n

∑
K

1
2 ‖ w ‖2 

L =

l(yi, ˆyi) +
λ

i=1

k=1

where l(yi,ˆyi) is the loss function (squared error), λ is the ridge regula­
rization coefficient, and wk are the leaf weights of tree k. In each 
boosting round, the model minimizes both first- and second-order gra­
dients of the loss function, leading to faster and more accurate conver­
gence. The learning rate, maximum depth, subsampling ratio, and 
number of estimators were optimized through GA–BO hybrid search to 

3 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

enhance predictive performance and avoid overfitting.

2.2.4. Artificial neural network (ANN)
The ANN model consisted of an input layer, two hidden layers, and 
one output layer configured in a feedforward architecture. Each neuron 
performs a weighted summation followed by an activation function: 

( ∑
n

)

(

)

y
=
f

wij xi + bj

i=1

where f(⋅)is the activation function (ReLU for hidden layers and linear 
for output), wij represents the connection weights, and b is the bias term. 
The network was trained using the backpropagation algorithm with 
Adam optimization to minimize the mean squared error (MSE). The 
number of neurons and layers was determined through Bayesian opti­
mization. ANN effectively captured complex nonlinear dependencies 
and interactions between variables that traditional regression models 
fail to represent.

2.2.5. Deep convolutional network (DCN)
The DCN was developed to extract spatial and hierarchical feature 
representations from the input variables. Each convolutional layer 
computes feature maps using 

( ∑
n

)

(

)

hj =
f

wij*
xi + bj

i=1

where * denotes convolution and f is the ReLU activation. Batch 
normalization and dropout layers were introduced to prevent overfitting 
and stabilize training. The flattened feature maps were passed to dense 
layers for final regression. The DCN captured complex multi-feature 
interactions, improving generalization in high-dimensional data.

2.2.6. CNN–LSTM hybrid model
The CNN–LSTM model combined the local feature extraction ability 
of CNN with the sequence learning capability of LSTM networks. The 
LSTM unit dynamically updated its cell and hidden states as 

ht = Ot tanh ⊙(ct), ct =
ft ⊙ct −1 + it ƈt 

where it, ft,Ot are input, forget, and output gates, respectively, and ⊙
denotes element-wise multiplication. The CNN layers first captured 
inter-feature spatial correlations, while the LSTM layers modeled long- 
range dependencies and memory patterns. The network was trained 
using the Adam optimizer with early stopping to avoid overfitting. This 
hybrid architecture achieved superior accuracy by effectively combining 
deep spatial and temporal representations.

2.3. Optimization and hyperparameter tuning

The predictive performance and generalization capability of ma­
chine learning and deep learning models largely depend on the appro­
priate selection of hyperparameters. In this study, a hybrid optimization 
strategy combining the Genetic Algorithm (GA) and Bayesian Optimi­
zation (BO) was adopted to determine the optimal hyperparameter 
configurations for all models, including SVR, RF, XGB-RR, ANN, DCN, 
and CNN–LSTM. This two-stage optimization ensured efficient explo­
ration of the high-dimensional search space and prevented premature 
convergence, resulting in improved model stability and accuracy. To 
ensure model robustness and prevent overfitting during tuning, a 5-fold 
cross-validation (CV) technique was used in each optimization stage. 
The dataset was divided into five subsets; four subsets were used for 
training and one for validation in each iteration, ensuring that all data 
points contributed to both training and testing. The average validation 
performance across folds was used as the fitness measure for optimiza­
tion, promoting generalizable parameter selection rather than dataset- 

specific fitting.

2.3.1. Genetic algorithm (GA) optimization
The GA is an evolutionary optimization method inspired by natural 
selection that iteratively evolves a population of candidate solutions 
based on their fitness. Each individual in the population represents a set 
of model hyperparameters such as learning rate, number of estimators, 
maximum depth, and regularization constants. The algorithm applies 
three main operators: selection, crossover, and mutation, which mimic 
natural evolution to explore new combinations.

The fitness of each individual was determined using the model’s 
coefficient of determination (R²) and Root Mean Square Error (RMSE). 
The selection process favored individuals with higher fitness, while 
crossover and mutation introduced variation for exploration. The evo­
lution of the population across generations is mathematically repre­
sented as 

Pt = Selection(Crossover(Pt) ) + Mutation(Pt)

and the fitness function was defined as F = α R2 −
βRMSE
where α and β are weighting coefficients balancing accuracy and 
error minimization. The GA thus provided a globally distributed set of 
high-quality hyperparameter combinations that served as initial candi­
dates for Bayesian Optimization.

2.3.2. Bayesian optimization (BO) refinement
In the second stage, BO was employed to fine-tune the hyper­
parameters obtained from the GA. BO constructs a probabilistic surro­
gate model, typically Gaussian Process (GP) regression, that estimates 
the objective function based on prior evaluations. It uses an acquisition 
function, denoted as a(x), to decide which hyperparameter combination 
to test next. At each iteration, BO selects the point x* that maximizes the 
acquisition function: 

x* = arg max

x
a(x∣D1:t)

where D1:t= {(xi,f(xi))}t

i=1 represents previously evaluated parameter­
–performance pairs. The expected improvement (EI) acquisition func­
tion was used: 

EI(x) = E[max(0,
f(x+) )]

where f(x+) is the best performance value found so far. This allows BO to 
balance exploration of uncertain regions and exploitation of promising 
areas identified by GA.

2.3.3. Hybrid GA–BO framework
The integration of GA and BO provided both global exploration and 
local refinement. GA identified broad regions of high potential in the 
parameter space, while BO refined these regions using probabilistic 
sampling. The hybrid process ensured that the models converged toward 
the best hyperparameter configurations efficiently and with minimal 
computational overhead. The hybrid GA–BO optimization procedure 
can be summarized as follows: 

i. Generate an initial population of hyperparameter sets using GA.
ii. Evaluate model fitness using the 5-fold cross-validated 

performance.
iii. Select top-performing configurations as initial priors for BO.

iv. BO refines these configurations by maximizing the acquisition 

function (EI).
v. Adopt the final optimal hyperparameters for model training and 

evaluation.

This integrated GA–BO tuning approach improved convergence rate, 
accuracy, and consistency across all models. The optimized parameters 
obtained from this stage were used for final model training, and their 

4 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

predictive performance metrics are discussed in the following section.

2.4. Performance evaluation metrics

The predictive accuracy and generalization capability of the devel­
oped machine learning and deep learning models were assessed using 
standard statistical performance indicators. These metrics quantify the 
deviation between the predicted and experimentally observed 
compressive strength values, thereby evaluating the model’s accuracy 
and reliability. The performance of all models was evaluated using the 
coefficient of determination (R²), mean square error (MSE), root mean 
square error (RMSE), mean absolute error (MAE), and mean absolute 
percentage error (MAPE). The mathematical expressions and interpre­
tation ranges of these indices are summarized in Table 1.

These statistical indicators provide a comprehensive evaluation of 
the model’s predictive efficiency. A higher R² value indicates a stronger 
correlation between experimental and predicted results, whereas lower 
MSE, RMSE, MAE, and MAPE values denote smaller deviations and 
enhanced prediction accuracy.

2.5. Interpretation of machine learning models with SHAP

To enhance the interpretability and transparency of the developed 
machine learning models, the SHapley Additive exPlanations (SHAP) 
method was employed. SHAP is a game-theoretic approach that assigns 
an importance value to each input feature based on its contribution to 
the model output. It explains the prediction of a model by computing the 
marginal contribution of each feature, considering all possible combi­
nations of feature interactions. The SHAP framework is derived from 
Shapley values in cooperative game theory, where the overall model 
prediction f(x) is represented as the sum of the average prediction and 
the contribution of each input feature: 

∑
M

f(x) =
∅0 +

∅i 

i=1

where ∅0 is the baseline value (mean prediction of the model over all 
samples), ∅i is the SHAP value representing the contribution of feature i, 
and M is the total number of features.

The Shapley value for each feature i is calculated as: 

[

]

∑

|S|!(M −|S| −1 )!

(

)

fS∪{i}

xS∪{i}

−fS(xS)

∅i =

M!

S⊆F\{i}

where F is the set of all input features, S is a subset of features that does 
not include i, fS(xS) is the model prediction using only features in subset 
S, and fS∪{i}

(

)

is the prediction after adding feature i to that 
subset.

xS∪{i}

This formulation ensures a fair distribution of feature importance by 
considering all possible permutations of input variables. A positive ∅i 
indicates that feature i increases the predicted strength, while a negative 
∅i indicates a decreasing influence.

Table 1 
Mathematical expression and interpretation range of model metrics.

Name of criterion
Mathematical expression
Interpretation/range

R²

∑n

i=1(yi −ˆyi)2
∑n

0–1 (1 = perfect)

R2 = 1 −

i=1(yi −ȳi)2

MSE
MSE = 1

∑n

i=1(yi −ˆyi)2
≥0 (lower is better)

n

i=1(yi −ˆyi)2
√
≥0 (lower is better)

RMSE

RMSE =
1
n

∑n

MAE
MSE = 1

∑n

i=1|yi −
ˆyi|
≥0 (lower is better)

n

MAPE
MAPE = 100

∑n

|yi −ˆyi|

0–100% (0% = perfect)

n

i=1

yi

3. Data and preprocessing

3.1. Dataset description

The dataset employed in this study comprises an integrated collec­
tion of mix proportions representing high-strength concrete systems 
with hybrid fiber reinforcement. The combined data include a diverse 
range of mix designs prepared from experimental investigations and 
validated reference sources. This integration enhances the comprehen­
siveness and variability of input parameters, supporting the develop­
ment of reliable and generalizable predictive models. Each record within 
the dataset represents an individual concrete mix characterized by its 
constituent proportions and corresponding compressive strength values. 
The variables encompass binder constituents, aggregate fractions, 
admixture dosages, and hybrid fiber parameters, ensuring that both 
material composition and performance-related attributes are captured 
effectively. The compressive strength serves as the dependent variable, 
reflecting the mechanical performance of the developed concrete mixes.

To ensure consistency, all data were standardized to a uniform sys­
tem of measurement units and subjected to rigorous quality checks. 
Missing or inconsistent entries were carefully addressed through data 
cleaning and imputation strategies, maintaining statistical integrity 
without compromising variability. Outlier detection was performed 
using interquartile range analysis, and records outside acceptable 
physical limits were excluded. The final dataset, after preprocessing, 
provides a balanced distribution of mix designs across varying strength 
grades, binder compositions, and fiber configurations.

3.2. Experimental program

3.2.1. Materials
Ordinary Portland Cement (OPC) of 53 grade, conforming to IS 
12269, was used as the main binder. The cement was procured from a 
commercial batch manufactured near Visakhapatnam and exhibited a 
specific gravity of 3.15 and a Blaine fineness of 330 m²/kg. Fly ash, 
obtained from the NTPC Simhadri thermal power station, was used as a 
partial cement replacement. The fly ash satisfied the requirements of IS 
3812 (Part 1) and had a specific gravity of 2.20 with a fineness of 
280 m²/kg. Silica fume, sourced from GPR Industries, Visakhapatnam, 
had a specific gravity of 2.22 and a mean particle size below 1 µm. The 
chemical compositions of these materials are presented in Table 2.

Fine aggregate was obtained from the Godavari river basin and 
satisfied Zone II grading requirements as per IS 383. It possessed a 
specific gravity of 2.64, fineness modulus of 2.65, and water absorption 
of 0.8 %. Coarse aggregate was sourced from the Pathipadu quarries 
near Kakinada and had a nominal maximum size of 20 mm, specific 
gravity of 2.70, and water absorption of 0.6 %. Recycled coarse aggre­
gate (RCA) was produced from processed construction and demolition 
waste collected in the Kakinada region. The RCA was manually segre­
gated, crushed, washed, and sieved in the laboratory to obtain a 20 mm 
nominal size fraction with a specific gravity of 2.50 and water absorp­
tion of 2.8 %. All aggregates were used in saturated surface-dry condi­
tion. 
A 
polycarboxylate-ether-based 
high-range 
water-reducing 

Table 2 
Chemical composition of binders.

Oxide (%)
OPC
Fly Ash
Silica Fume

SiO₂
21.35
59.48
93.2
Al₂O₃
5.82
26.95
0.74
Fe₂O₃
2.21
4.65
0.9
CaO
63.72
2.05
0.52
MgO
1.95
0.7
0.65
Na₂O
0.22
0.95
0.28
K₂O
0.68
1.3
1.18
SO₃
2.05
0.35
0.1
LOI
2.3
0.42
1.82

5 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 1

| Name of criterion | Mathematical expression |  | Interpretation/range |
| --- | --- | --- | --- |
| R² | R2 = 1 − | ∑<br>∑n i=1(y − yˆ i)2<br>i<br>n i=1(y − ȳ i)2<br>i | 0–1 (1 = perfect) |
| MSE | 1<br>MSE =<br>n | ∑<br>n i=1(y − yˆ i)2<br>i | ≥0 (lower is better) |
| RMSE | √<br>RMSE = 1 n∑ n i=1(y − yˆ i)2<br>i |  | ≥0 (lower is better) |
| MAE | 1<br>MSE =<br>n | ∑<br>n i=1\|y − yˆ i\|<br>i | ≥0 (lower is better) |
| MAPE | MAPE = | 100∑ n \|y i − yˆ i\|<br>n i=1 y<br>i | 0–100% (0% = perfect) |

### Detected grid for Table 2

| Oxide (%) | OPC | Fly Ash | Silica Fume |
| --- | --- | --- | --- |
| SiO₂ | 21.35 | 59.48 | 93.2 |
| Al₂O₃ | 5.82 | 26.95 | 0.74 |
| Fe₂O₃ | 2.21 | 4.65 | 0.9 |
| CaO | 63.72 | 2.05 | 0.52 |
| MgO | 1.95 | 0.7 | 0.65 |
| Na₂O | 0.22 | 0.95 | 0.28 |
| K₂O | 0.68 | 1.3 | 1.18 |
| SO₃ | 2.05 | 0.35 | 0.1 |
| LOI | 2.3 | 0.42 | 1.82 |

## PDF Page 006

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

admixture (Auramix 450, procured from FOSROC, Kakinada) was used 
at a constant dosage of 1.0 % by weight of binder. The admixture 
complied with IS 9103 and helped maintain the desired workability for 
the fixed solution-to-binder ratio. The hybrid fiber system consisted of 
hooked-end steel fibers and monofilament polypropylene fibers, both 
procured from Astra fibers, Chennai. The steel fibers had a length of 
30 mm and diameter of 0.55 mm with an aspect ratio of 55, while the 
polypropylene fibers were 12 mm long and 0.026 mm in diameter with 
an aspect ratio of 460. The mechanical and physical properties of the 
fibers are summarized in Table 3.

3.2.2. Methodology
The experimental program was formulated to generate a reliable 
dataset of hybrid fiber-reinforced high-strength concrete (HFR-HSC) 
mixtures with controlled variations in hybrid fiber proportions. A total 
of sixteen distinct mix combinations were produced, enabling systematic 
evaluation of the influence of recycled aggregate and fiber hybridization 
on the compressive strength of high-performance concrete. The mix 
design was developed following a factorial approach under fixed binder 
and water contents. The total binder content was maintained at 550 kg/ 
m³, comprising 70 % cement (385 kg/m³), 20 % fly ash (110 kg/m³), 
and 10 % silica fume (55 kg/m³). The solution-to-binder ratio (S/B) was 
kept constant at 0.40, corresponding to a water content of 220 kg/m³. A 
superplasticizer dosage of 1.0 % of binder weight (about 5.5 kg/m³) was 
used uniformly across all mixes to ensure consistent workability without 
bleeding or segregation. The fine aggregate content was fixed at 850 kg/ 
m³, representing well-graded natural river sand conforming to Zone II. 
The total coarse aggregate content was maintained at 1150 kg/m³, of 
which 25 % were replaced by RCA on a weight basis. The recycled 
aggregate was pre-soaked and surface-dried prior to batching to main­
tain consistent effective water–binder interaction. Hybrid fiber rein­
forcement consisted of steel fibers and polypropylene fibers. The steel 
fibers were incorporated at 0.5, 1.0, and 1.5 % by volume, while the 
polypropylene fibers were added at 0.3, 0.45, and 0.6 % by volume, 
producing nine hybrid fiber combinations. All materials were weighed 
accurately and mixed in a mechanical pan mixer to ensure uniform 
distribution of fibers and homogeneous paste coating. Fresh concrete 
was placed in 150 mm cube moulds in two layers, compacted using a 
vibrating table, and covered to prevent surface drying. After 24 ± 2 h, 
specimens were demoulded and transferred to a water-curing tank 
maintained at 27 ± 2 ◦C until the testing age.

3.2.3. Mix design
The mix design for the hybrid fiber-reinforced high-strength concrete 
(HFR-HSC) was developed based on established guidelines reported in 
the literature to achieve a balance between strength, workability, and 
effective fiber dispersion. A total binder content of 550 kg/m³ was 
selected to ensure sufficient paste volume for high-strength performance 
and uniform distribution of hybrid fibers within the matrix. The binder 
composition consisted of 70% cement, 20% fly ash, and 10% silica fume, 
which improved particle packing, pozzolanic reactivity, and matrix 
densification.

The solution-to-binder (S/B) ratio was maintained at 0.40 to achieve 
an optimal balance between compressive strength and workability. This 
ratio was selected to prevent fiber balling, segregation, and inadequate 
compaction that may occur at lower liquid contents. A polycarboxylate- 
based superplasticizer was used at a constant dosage of 1.0% by weight 
of binder to ensure uniform workability across all mixes and to isolate 
the influence of fiber hybridization on mechanical performance. The 

Table 3 
Physical properties of fibers.

fine and coarse aggregate contents were kept constant to maintain 
consistent grading and packing density. Recycled coarse aggregate 
(RCA) was incorporated at a replacement level of 25% based on previous 
studies indicating that moderate replacement improves sustainability 
without significantly affecting mechanical properties. Higher replace­
ment levels were avoided to minimize the adverse effects of increased 
porosity and weaker interfacial transition zones.

Hybrid fiber reinforcement was incorporated using steel fibers and 
polypropylene fibers at varying volume fractions. The selected fiber 
dosages were based on prior experimental evidence demonstrating their 
effectiveness in enhancing crack resistance, ductility, and compressive 
strength. The combined use of steel fibers for macrocrack bridging and 
polypropylene fibers for microcrack control provides a synergistic 
improvement in matrix integrity and load transfer capacity. All mate­
rials were mixed in a mechanical pan mixer to ensure uniform fiber 
dispersion and homogeneous matrix formation. The fresh concrete was 
cast into moulds, compacted using a vibrating table, demoulded after 
24 ± 2 h, and cured in water at 27 ± 2 ◦C until the testing age to ensure 
proper hydration and strength development.

3.2.4. Testing procedure
After 28 days of continuous water curing, the cube specimens were 
removed from the curing tank, surface-dried, and prepared for testing. 
Compressive strength tests were carried out in accordance with the 
procedure specified in IS 516 (Part 1):2021. A calibrated compression 
testing machine with a capacity of 2000 kN was used for all tests. The 
loading rate was maintained at 140 kg/cm² per minute to ensure a 
uniform and gradual application of load until failure. For each mix, three 
specimens were tested, and the average value of the obtained 
compressive strength was reported as the representative strength of that 
mix. The variations among the three readings were limited to within ±5 
% of the mean, ensuring acceptable repeatability.

3.2.5. Experimental results
The control concrete attained a 28-day compressive strength of 
65.28 MPa, which served as the baseline for comparison (Fig. 1). When 
steel fibers were incorporated, a clear upward trend in strength was 
observed with increasing dosage. The 28-day strength increased from 
85.25 MPa at 0.5% to 104.64 MPa at 1.5%, representing a 60% 
improvement over the control mix. This remarkable gain can be 
attributed to the bridging capability of steel fibers, which effectively 

Fig. 1. Compressive strength results for control, monofiber and HFRC.

Types of fiber
Shape
Length (mm)
Diameter (mm)
Aspect ratio
Tension Strength (MPa)
Elastic modulus (GPa)
Density (g/cm3)
Elongation (%)

Steel
Hooked
30
0.55
55
1250
210
7.85
2.8
Polypropylene
Straight
12
0.026
460
550
3.8
0.92
17.5

6 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Types of fiber | Shape | Length (mm) | Diameter (mm) | Aspect ratio | Tension Strength (MPa) | Elastic modulus (GPa) | Density (g/cm3) | Elongation (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Steel | Hooked | 30 | 0.55 | 55 | 1250 | 210 | 7.85 | 2.8 |
| Polypropylene | Straight | 12 | 0.026 | 460 | 550 | 3.8 | 0.92 | 17.5 |

## PDF Page 007

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

restrained the propagation of microcracks and delayed crack widening 
under compressive loading. The uniform dispersion of steel fibers 
enhanced the load transfer mechanism and improved the confinement 
effect within the matrix, leading to a stiffer and stronger composite 
structure. The 7-day results also reflected a similar trend, confirming 
that steel fibers contributed to early strength development through 
improved crack control and hydration continuity.

In contrast, concretes reinforced with polypropylene fibers exhibited 
a moderate increase in compressive strength compared to the control 
mix. The 28-day compressive strength ranged between 76.16 MPa and 
84.25 MPa, corresponding to an approximate improvement of 29%. This 
improvement is primarily associated with the ability of polypropylene 
fibers to bridge fine microcracks, reduce shrinkage-induced cracking, 
and maintain matrix integrity under stress. However, it was also 
observed that at higher polypropylene dosages (0.6%), the strength 
slightly decreased, likely due to reduced workability and fiber agglom­
eration, which may have hindered uniform stress distribution within the 
matrix [59]. Despite the lower gain compared to steel fibers, the poly­
propylene fibers contributed significantly to improving the ductility and 
energy absorption capacity of the concrete [60].

A substantial enhancement was observed in the case of hybrid fiber 
concretes, where both steel and polypropylene fibers were incorporated 
in combination. The hybrid series exhibited compressive strengths 
ranging from 88.72 MPa to 111.96 MPa, showing an overall improve­
ment of about 72% over the control mix. The mix containing 1.5% steel 
and 0.45% polypropylene fibers achieved the highest compressive 
strength of 111.96 MPa, confirming the synergistic benefit of fiber hy­
bridization. The dual mechanism of crack control where steel fibers 
resisted major crack widening while polypropylene fibers arrested 
microcracks resulted in a denser and more cohesive matrix with 
enhanced load-bearing capacity and improved post-cracking behavior 
[61,62].

3.3. Data preprocessing

The dataset used in this study was compiled from two sources: (i) 32 
experimentally generated hybrid fiber-reinforced high-strength con­
crete mixes produced under controlled laboratory conditions, and (ii) 
360 data records collected from published literature (Table 4). To 
minimize inter-study variability, all literature-derived data were care­
fully standardized before integration. Material quantities were con­
verted to consistent SI units, and only datasets reporting comparable 
compressive strength tests under standard curing regimes were consid­
ered. Records with incomplete mix information, inconsistent testing 
procedures, or physically unrealistic proportions were excluded. To 
further reduce variability arising from different mix-design conventions, 
derived parameters such as total binder content and solution-to-binder 
ratio were introduced, enabling a unified representation of mixes with 
varying 
binder 
chemistries 
and 
component 
proportions. 
The 

experimental dataset was retained as a reference subset to anchor the 
combined database with internally consistent behavior, while the liter­
ature data were used to enhance variability and generalization across a 
wider range of practical mix compositions.

The collected datasets were initially subjected to a detailed quality 
assessment to ensure completeness, dimensional uniformity, and phys­
ical consistency. All material quantities were standardized to SI units, 
with binder and aggregate components expressed in kilograms per cubic 
meter (kg/m³), fiber volumes expressed as percentages by total volume 
(%), and compressive strength values maintained in MPa. Each record 
was carefully verified to confirm that the total binder content, derived 
from the sum of cement, fly ash, and silica fume, was within realistic 
limits and that the fine-to-coarse aggregate proportions corresponded to 
dense and workable mixtures. Data entries with missing values, incon­
sistent units, or physically implausible quantities were removed. In cases 
where a particular constituent was intentionally excluded from a mix, a 
value of zero was assigned to preserve structural uniformity across all 
records.

To improve the representativeness and reliability of the dataset, two 
derived parameters were introduced. The binder content (B = C + F + S) 
was computed to capture the overall cementitious fraction, while the 
solution-to-binder ratio (S/B) was defined as the governing parameter 
describing the liquid-to-solid phase interaction. Continuous input vari­
ables were normalized using the Min–Max scaling technique, bringing 
all features into a comparable range and ensuring balanced influence 
during model training. The dependent variable, compressive strength, 
was retained in its original scale to maintain its engineering interpret­
ability. The details of these parameters and their respective units are 
presented in Table 5.

3.4. Correlation analysis

A detailed correlation analysis was carried out to understand the 
interrelationship between the input variables and the target output, CS. 
Pearson correlation coefficient was employed to quantify the degree of 
linear association between each pair of variables. The corresponding 
correlation heatmap illustrates both the strength and direction of these 
associations through a color gradient, enabling quick identification of 
significant influencing parameters.

The results revealed (Fig. 2) that cement and water showed a strong 
positive correlation with compressive strength, indicating their domi­
nant role in hydration and matrix densification. The S/B ratio also 
demonstrated a consistent positive influence, reflecting the balance 
between the available binder and solution content that governs strength 
development. In contrast, supplementary materials such as fly ash and 
silica exhibited a moderate negative correlation with CS. This can be 
attributed to their slower pozzolanic reaction rate and delayed strength 
contribution at early curing ages. Aggregates, particularly NFA and 
NCA, showed moderate correlations, suggesting a more indirect role 
through packing density and interfacial bonding. The RCA displayed a 
weak negative correlation with CS, which aligns with its higher porosity 
Table 4 
Literature data for the model performance.

No.s
Data Collected Numbers
Data Percentage (%)
Ref.

1
18
5.00
[63] (2020)
2
24
6.67
[64] (2015)
3
8
2.22
[65] (2023)
4
8
2.22
[66] (2022)
5
48
13.33
[67] (2021)
6
12
3.33
[68] (2023)
7
32
8.89
[69] (2019)
8
30
8.33
[70] (2018)
9
54
15.0
[71] (2024)
10
36
10.0
[72] (2022)
11
18
5.00
[73] (2023)
12
24
6.67
[74] (2023)
13
18
5.00
[75] (2018)
14
30
8.33
[76] (2024)

Table 5 
Input and output parameters used for model development.

Parameter
Symbol
Unit
Category

Cement
C
kg/m³
Input
Fly ash
F
kg/m³
Input
Silica fume
S
kg/m³
Input
Natural fine aggregate
NFA
kg/m³
Input
Natural coarse aggregate
NCA
kg/m³
Input
Recycled coarse aggregate
RCA
kg/m³
Input
Solution-to-binder ratio
S/B
–
Input
Water
W
kg/m³
Input
Superplasticizer
SP
%
Input
Steel fiber
SF
%
Input
Polypropylene fiber
PF
%
Input
Compressive strength
CS
MPa
Output

7 
```

[EXTRACTION_LIMITATION: physical PDF page 007: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 4

| No.s | Data Collected Numbers | Data Percentage (%) | Ref. |
| --- | --- | --- | --- |
| 1 | 18 | 5.00 | [63] (2020) |
| 2 | 24 | 6.67 | [64] (2015) |
| 3 | 8 | 2.22 | [65] (2023) |
| 4 | 8 | 2.22 | [66] (2022) |
| 5 | 48 | 13.33 | [67] (2021) |
| 6 | 12 | 3.33 | [68] (2023) |
| 7 | 32 | 8.89 | [69] (2019) |
| 8 | 30 | 8.33 | [70] (2018) |
| 9 | 54 | 15.0 | [71] (2024) |
| 10 | 36 | 10.0 | [72] (2022) |
| 11 | 18 | 5.00 | [73] (2023) |
| 12 | 24 | 6.67 | [74] (2023) |
| 13 | 18 | 5.00 | [75] (2018) |
| 14 | 30 | 8.33 | [76] (2024) |

### Detected grid for Table 5

| Parameter | Symbol | Unit | Category |
| --- | --- | --- | --- |
| Cement | C | kg/m³ | Input |
| Fly ash | F | kg/m³ | Input |
| Silica fume<br>Natural fine aggregate | S<br>NFA | kg/m³<br>kg/m³ | Input<br>Input |
| Natural coarse aggregate | NCA | kg/m³ | Input |
| Recycled coarse aggregate | RCA | kg/m³ | Input |
| Solution-to-binder ratio | S/B | – | Input |
| Water | W | kg/m³ | Input |
| Superplasticizer<br>Steel fiber<br>Polypropylene fiber | SP<br>SF<br>PF | %<br>%<br>% | Input<br>Input<br>Input |
| Compressive strength | CS | MPa | Output |

## PDF Page 008

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 2. Correlation heatmap for the input and output variables.

and weaker interfacial transition zone compared to natural aggregates.

The pairwise scatter matrix (Fig. 3) provided a deeper visual insight 
into the combined effect of variables. Each subplot in the matrix shows 
the distribution of data points and the linear regression trend for the 
corresponding pair of parameters. The diagonal plots illustrate the sta­
tistical density of each variable with the mean and standard deviation 
lines, giving a clear picture of variability across the dataset.

A dense clustering of points in the upper regions for combinations 
involving cement, water, and S/B ratio confirms their stronger influence 
on compressive strength. Conversely, a wider scatter for the mixes with 
higher levels of fly ash, slag, or RCA suggests variability due to material 
heterogeneity and replacement effects. This integrated analysis offered 
both quantitative and graphical understanding of variable interactions. 
It established a clear basis for identifying the dominant parameters 
influencing compressive strength and ensured reliable input selection 
for subsequent model development and prediction stages.

This statistical summary (Table 6) represents the finalized dataset 
used for model development. The values confirm data consistency, 
acceptable variability, and realistic ranges across all input and output 
parameters. With the dataset standardized and validated, the next phase 
focuses on evaluating the predictive performance of machine learning 
and deep learning models.

4. Results and discussions

4.1. Optimization and hyperparameter tuning

The dataset used in this study consisted of a comprehensive collec­
tion of experimental and literature-based data, totaling 392 samples. 
The dataset incorporated both single and hybrid fiber-reinforced high- 
strength concrete (HSC) mixes, ensuring a diverse representation of mix 
compositions, strength ranges, and material characteristics. Prior to 
model development, the dataset was carefully examined for missing 
entries, outliers, and dimensional consistency. Quantitative attributes 
were standardized into uniform SI units, and any missing or anomalous 
data points were excluded to maintain data integrity.

After preprocessing, the dataset was divided into two subsets: 80 % 
of the data was used for model training and 20 % for testing. This 80:20 
split ensured that the trained models could be effectively validated on 
unseen data, allowing a fair assessment of their predictive capability and 
generalization potential. To further enhance robustness and reduce the 
effects of random data partitioning, a five-fold cross-validation (5-fold 
CV) approach was employed during model training. In this procedure, 
the dataset was randomly divided into five equal portions, of which four 
were used for training and one for validation. The process was repeated 
five times, each time using a different subset for validation. The mean 
accuracy across all folds was taken as the final validation performance. 
This technique not only ensured fair evaluation but also minimized 
overfitting, providing models that generalized well across varying data 
distributions. Each machine learning and deep learning model used in 
this study required careful adjustment of hyperparameters that govern 
the model’s learning behavior, complexity, and convergence. Initially, a 
wide range of values was selected for each parameter to allow explo­
ration of the entire search space. Successive iterations gradually refined 
these ranges to identify the most promising configurations. The opti­
mization objective was to achieve the maximum coefficient of deter­
mination while minimizing error indices such as the RMSE and MSE.

To effectively balance the trade-off between global exploration and 
local refinement, a hybrid optimization framework integrating the GA 
and BO was developed. The GA was employed as the first stage to 
perform a broad global search. It initialized a population of candidate 
hyperparameter sets and evolved them iteratively based on fitness scores 
derived from model accuracy and error measures. The main evolu­
tionary operators selection, crossover, and mutation were used to retain 
high-performing individuals and introduce diversity in each generation. 
The GA phase efficiently explored the high-dimensional hyperparameter 
space and avoided premature convergence by maintaining a balance 
between exploration and exploitation.

The best-performing solutions from the GA were then supplied as 
prior samples to the BO stage for fine-tuning. BO constructed a proba­
bilistic surrogate model that approximated the objective function, 
guiding the search towards hyperparameter regions that were most 

8 
```

## PDF Page 009

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 3. Pairwise plot results for input and output variables.

Table 6 
Statistical summary of the finalized data set for model performance.

Variable
Min
25%
50%
75%
Max
Range
StdDev
CV(%)
Skewness
Kurtosis

C
290.0
440.0
500.0
800.0
833.0
543.0
169.2
28.8
0.337
1.416
F
66.0
120.0
150.0
150.0
190.0
124.0
30.0
22.3
−1.217
3.485
S
25.0
44.0
50.0
50.0
95.0
70.0
13.7
27.6
1.364
6.546
NFA
574.8
700.0
778.0
865.0
1220.0
645.2
186.0
22.4
1.023
3.014
NCA
183.0
519.0
763.0
1089.0
1245.0
1062.0
317.3
42.6
0.063
1.623
RCA
183.0
183.0
330.0
519.0
1042.0
859.0
158.1
42.6
0.635
3.506
S/B
0.2
0.2
0.3
0.4
0.6
0.4
0.1
33.0
−0.118
2.454
W
150.0
160.0
175.0
186.0
242.0
92.0
18.1
10.2
0.927
4.282
SP
1.1
3.9
14.9
30.0
37.0
35.9
11.4
78.5
0.289
1.395
SF
0.0
1.0
1.5
2.0
4.9
4.9
0.7
49.8
0.961
6.969
PF
0.0
0.1
0.2
0.2
2.0
2.0
0.3
136.8
2.869
10.853
CS
11.4
54.1
60.2
95.1
165.7
154.3
30.3
41.5
0.987
3.224

likely to yield improvement. Using an acquisition function based on 
expected improvement (EI), BO iteratively selected new hyperparameter 
combinations that optimized model performance. This sequential 
refinement enhanced the overall precision of the tuning process, 
allowing faster convergence toward optimal parameter sets. The GA–BO 
hybrid strategy thus combined the exploratory capability of evolu­
tionary algorithms with the adaptive learning power of Bayesian 
methods, resulting in highly optimized models that achieved high 

prediction accuracy with stable convergence. The optimized hyper­
parameters obtained through this two-stage GA–BO framework for each 
model are summarized in Table 7.

Following optimization, each model was retrained using the optimal 
hyperparameters obtained from the GA–BO framework. The final per­
formance evaluation was conducted using both the training and testing 
datasets. The statistical indicators including R², RMSE, MSE, MAE, and 
MAPE were calculated to comprehensively assess the prediction 

9 
```

### Detected grid for Table 6

| Variable | Min | 25% | 50% | 75% | Max | Range | StdDev | CV(%) | Skewness | Kurtosis |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | 290.0 | 440.0 | 500.0 | 800.0 | 833.0 | 543.0 | 169.2 | 28.8 | 0.337 | 1.416 |
| F | 66.0 | 120.0 | 150.0 | 150.0 | 190.0 | 124.0 | 30.0 | 22.3 | − 1.217 | 3.485 |
| S | 25.0 | 44.0 | 50.0 | 50.0 | 95.0 | 70.0 | 13.7 | 27.6 | 1.364 | 6.546 |
| NFA | 574.8 | 700.0 | 778.0 | 865.0 | 1220.0 | 645.2 | 186.0 | 22.4 | 1.023 | 3.014 |
| NCA | 183.0 | 519.0 | 763.0 | 1089.0 | 1245.0 | 1062.0 | 317.3 | 42.6 | 0.063 | 1.623 |
| RCA | 183.0 | 183.0 | 330.0 | 519.0 | 1042.0 | 859.0 | 158.1 | 42.6 | 0.635 | 3.506 |
| S/B | 0.2 | 0.2 | 0.3 | 0.4 | 0.6 | 0.4 | 0.1 | 33.0 | − 0.118 | 2.454 |
| W | 150.0 | 160.0 | 175.0 | 186.0 | 242.0 | 92.0 | 18.1 | 10.2 | 0.927 | 4.282 |
| SP | 1.1 | 3.9 | 14.9 | 30.0 | 37.0 | 35.9 | 11.4 | 78.5 | 0.289 | 1.395 |
| SF | 0.0 | 1.0 | 1.5 | 2.0 | 4.9 | 4.9 | 0.7 | 49.8 | 0.961 | 6.969 |
| PF | 0.0 | 0.1 | 0.2 | 0.2 | 2.0 | 2.0 | 0.3 | 136.8 | 2.869 | 10.853 |
| CS | 11.4 | 54.1 | 60.2 | 95.1 | 165.7 | 154.3 | 30.3 | 41.5 | 0.987 | 3.224 |

## PDF Page 010

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Table 7 
Optimized hyperparameters and their optimal values using GA–BO.

Model
Optimized 
Hyperparameters

Optimization 
Range/ 
Description

Optimal Value 
(GA–BO)

SVR
Kernel, Regularization 
(C), Epsilon (ε), 
Gamma

Kernel ∈{‘rbf’, 
‘poly’}, C ∈[1, 
200], ε ∈[0.01, 
0.3], γ ∈[0.0001, 
1]

Kernel = RBF, C 
= 50, ε = 0.10, γ 
= 0.052

RF
Number of Estimators 
(n_estimators), Max 
Depth, Min Samples 
Split

n_estimators ∈
[100, 1000], 
Depth ∈[5, None], 
Min Samples ∈[2, 
10]

n_estimators 
= 600, Max Depth 
= None, Min 
Samples Split = 2

XGB–RR
Learning Rate (η), 
n_estimators, Max 
Depth, Subsample, 
Colsample, λ (L2), α 
(L1)

η = 0.03, 
n_estimators 
= 1200, Depth = 6, 
Subsample = 0.8, 
Colsample = 0.8, λ 
= 5.0, α = 0
ANN
Neurons per layer, 
Learning Rate, Batch 
Size, Dropout Rate

η ∈[0.01, 0.3], 
Depth ∈[3, 10], λ 
∈[0, 10]

Neurons ∈
[32–256], LR ∈
[1e−4, 1e−2], 
Dropout ∈[0–0.5]

[128–64–1], LR 
= 0.001, Dropout 
= 0.1, Batch = 32

DCN
Filters, Kernel Size, 
Learning Rate, 
Dropout

Filters ∈
[32–128], Kernel 
= {3, 5, 7}, LR ∈
[1e−4, 1e−2]

Filters = 64, Kernel 
= 3, LR = 0.001, 
Dropout = 0.2

CNN–LSTM
Conv Filters, Pool Size, 
LSTM Units, Learning 
Rate, Dropout

Filters ∈
[32–128], LSTM 
Units ∈[32–128], 
LR ∈[1e−4, 
1e−2]

Conv Filters = 64, 
Pool = 2, LSTM 
Units = 64, LR 
= 0.001, Dropout 
= 0.2

accuracy and generalization capacity of the models. These metrics 
provided insights into model precision and the extent of deviation from 
experimental results.

The results summarized in Table 8 show that all models achieved 
satisfactory performance, with high R² values and reasonably low error 
indices. The XGB–RR model exhibited the best overall performance, 
achieving the lowest RMSE (1.397 MPa) and MSE (1.95 MPa²) during 
training, while maintaining a strong predictive accuracy during testing. 
The ANN and RF models also demonstrated consistent and reliable 
predictions with balanced accuracy and generalization. Deep learning 
models such as DCN and CNN–LSTM achieved competitive results, 
though with slightly higher errors attributed to their greater complexity 
and sensitivity to data distribution.

4.2. Model performance analysis

The predictive performance of the optimized models was analyzed 
by comparing the experimental compressive strength values with those 
predicted by the machine learning and deep learning models. Fig. 4
presents the regression plots for both training and testing datasets, 

Table 8 
Model performance metrics for training and testing datasets (GA-BO).

Model
Phase
R²
RMSE
MSE
MAE
MAPE (%)

SVR
Training
0.992
2.504
6.27
1.98
3.4
Testing
0.911
8.411
70.73
6.52
7.9
RF
Training
0.992
2.577
6.64
2.06
3.6
Testing
0.916
8.172
66.78
6.41
7.5
XGB-RR
Training
0.998
1.397
1.95
1.1
2.1
Testing
0.901
8.906
79.35
6.83
8.3
ANN
Training
0.967
5.261
27.68
3.89
5.9
Testing
0.93
7.454
55.58
5.61
7.8
DCN
Training
0.963
5.643
31.83
4.12
6.2
Testing
0.926
7.685
59.08
5.82
8
CNN-LSTM
Training
0.934
7.48
55.96
5.43
7.4
Testing
0.862
7.784
60.25
7.96
10.5

where each point represents a mix sample, and the red and blue lines 
correspond to the linear fits for the training and testing phases, 
respectively. The proximity of data points to the 45◦line indicates the 
degree of agreement between experimental and predicted results, while 
the ±10% and ±20% bands provide a visual indication of acceptable 
prediction deviation.

All models demonstrated satisfactory predictive behavior, confirm­
ing that the selected features and hybrid optimization approach effec­
tively captured the nonlinear interactions among material constituents. 
The SVR and RF models achieved high correlation with the experimental 
data, exhibiting R² values of 0.992 and 0.991 during training and 0.911 
and 0.916 during testing, respectively. The SVR model exhibited slightly 
higher variance in the testing set, which may be attributed to the 
sensitivity of kernel-based methods to data scaling and sparse feature 
interactions. The RF model, on the other hand, displayed stable per­
formance due to its ensemble-based structure that reduces overfitting 
through bootstrap aggregation.

Among all models, the hybrid Extreme Gradient Boosting with Ridge 
Regularization the best overall predictive performance. The training 
phase produced the lowest RMSE of 1.397 MPa and the highest R² of 
0.998, indicating an almost perfect fit between predicted and experi­
mental compressive strengths. During testing, the model maintained a 
strong predictive capability (R² = 0.901) while effectively minimizing 
prediction error, demonstrating its robustness and ability to generalize 
to unseen data. The inclusion of ridge regularization in XGB helped 
prevent overfitting by penalizing complex model weights, which 
contributed to its superior accuracy and stability.

The ANN also exhibited strong performance, with testing R² and 
RMSE values of 0.93 and 7.454 MPa, respectively. This indicates that the 
ANN was able to learn the nonlinear dependencies among input pa­
rameters such as cement, water, fibers, and recycled aggregates. The 
model’s slightly higher testing error compared to XGB–RR is likely due 
to its dependence on the size and balance of the training data, which 
affects the stability of weight updates during optimization. The DCN and 
the hybrid CNN–LSTM models further explored the deep learning 
domain to identify complex feature hierarchies and sequential de­
pendencies. The DCN achieved R² values of 0.963 and 0.926 in training 
and testing, respectively, confirming its capability to extract spatial re­
lationships among input variables. The CNN–LSTM model, which com­
bines convolutional feature extraction with temporal sequence learning, 
demonstrated R² values of 0.934 and 0.862 in training and testing, 
respectively. Although the testing RMSE of 7.784 MPa was slightly 
higher than other models, the CNN–LSTM provided a more detailed 
understanding of how cumulative feature patterns influence the pre­
dicted compressive strength. All models produced R² values greater than 
0.86 and RMSE values below 9 MPa in testing, indicating reliable pre­
diction accuracy and robust generalization performance. The minor 
deviation observed in deep learning models is primarily attributed to 
their larger parameter count and the relatively limited dataset size, 
which increases the sensitivity of model training.

4.2.1. Best model selection
To complement the regression plots, the absolute error distribution 
for all six models is presented in Fig. 5 and Fig. 6. These plots illustrate 
the variation between predicted and experimental compressive strength 
values across the entire dataset, distinguishing training and testing 
samples. The absolute error (|y_pred – y_actual|) serves as a direct in­
dicator of model reliability and consistency.

Across all models, the training absolute error remained within 
2–6 MPa for most data points, confirming high accuracy in learning the 
relationships within the training dataset. During testing, the average 
absolute errors ranged between 5 and 7 MPa, indicating good general­
ization. The XGB–RR model achieved the lowest mean absolute error 
(MAE = 2.45 MPa in training and 5.08 MPa in testing), highlighting its 
superiority in maintaining prediction stability. In contrast, SVR and RF 
exhibited slightly higher testing errors due to minor sensitivity to 

10 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 010. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 7

| Model | Optimized | Optimization | Optimal Value |
| --- | --- | --- | --- |
|  | Hyperparameters | Range/ | (GA–BO) |
|  |  | Description |  |
| SVR | Kernel, Regularization | Kernel ∈{‘rbf’, | Kernel = RBF, C |
|  | (C), Epsilon (ε), | ‘poly’}, C ∈[1, | = 50, ε = 0.10, γ |
|  | Gamma | 200], ε ∈[0.01, | = 0.052 |
| RF | Number of Estimators | 0.3], γ ∈[0.0001,<br>1]<br>n_estimators ∈ | n_estimators |
|  | (n_estimators), Max | [100, 1000], | = 600, Max Depth |
|  | Depth, Min Samples | Depth ∈[5, None], | = None, Min |
| XGB–RR | Split<br>Learning Rate (η), | Min Samples ∈[2,<br>10]<br>η ∈[0.01, 0.3], | Samples Split = 2<br>η = 0.03, |
|  | n_estimators, Max<br>Depth, Subsample,<br>Colsample, λ (L2), α | Depth ∈[3, 10], λ<br>∈[0, 10] | n_estimators<br>= 1200, Depth = 6,<br>Subsample = 0.8, |
| ANN | (L1)<br>Neurons per layer, | Neurons ∈ | Colsample = 0.8, λ<br>= 5.0, α = 0<br>[128–64–1], LR |
|  | Learning Rate, Batch | [32–256], LR ∈ | = 0.001, Dropout |
|  | Size, Dropout Rate | [1e− 4, 1e− 2], | = 0.1, Batch = 32 |
| DCN | Filters, Kernel Size,<br>Learning Rate, | Dropout ∈[0–0.5]<br>Filters ∈<br>[32–128], Kernel | Filters = 64, Kernel<br>= 3, LR = 0.001, |
|  | Dropout | = {3, 5, 7}, LR ∈ | Dropout = 0.2 |
| CNN–LSTM | Conv Filters, Pool Size,<br>LSTM Units, Learning | [1e− 4, 1e− 2]<br>Filters ∈<br>[32–128], LSTM | Conv Filters = 64,<br>Pool = 2, LSTM |
|  | Rate, Dropout | Units ∈[32–128],<br>LR ∈[1e− 4, | Units = 64, LR<br>= 0.001, Dropout |
|  |  | 1e− 2] | = 0.2 |

### Detected grid for Table 8

| Model | Phase | R² | RMSE | MSE | MAE | MAPE (%) |
| --- | --- | --- | --- | --- | --- | --- |
| SVR | Training | 0.992 | 2.504 | 6.27 | 1.98 | 3.4 |
|  | Testing | 0.911 | 8.411 | 70.73 | 6.52 | 7.9 |
| RF | Training | 0.992 | 2.577 | 6.64 | 2.06 | 3.6 |
| XGB-RR<br>ANN | Testing<br>Training<br>Testing<br>Training | 0.916<br>0.998<br>0.901<br>0.967 | 8.172<br>1.397<br>8.906<br>5.261 | 66.78<br>1.95<br>79.35<br>27.68 | 6.41<br>1.1<br>6.83<br>3.89 | 7.5<br>2.1<br>8.3<br>5.9 |
| DCN | Testing<br>Training | 0.93<br>0.963 | 7.454<br>5.643 | 55.58<br>31.83 | 5.61<br>4.12 | 7.8<br>6.2 |
|  | Testing | 0.926 | 7.685 | 59.08 | 5.82 | 8 |
| CNN-LSTM | Training | 0.934 | 7.48 | 55.96 | 5.43 | 7.4 |
|  | Testing | 0.862 | 7.784 | 60.25 | 7.96 | 10.5 |

## PDF Page 011

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 4. Model performance prediction of all model using both training and testing data.

extreme data points, although their overall trends followed the experi­
mental data closely.

The deep learning models, particularly the DCN and CNN–LSTM, 
demonstrated strong consistency between predicted and actual 
strengths, with average absolute errors comparable to the ANN model. 
The CNN–LSTM model showed better adaptation to the nonlinear trends 
across mixed datasets, achieving lower maximum absolute error values 
than conventional models. This indicates that hybrid deep architectures 
can effectively capture both local and global dependencies in the 
dataset.

The minimum, average, and maximum absolute error values anno­
tated on each plot confirm the models predictive stability. Among them, 

XGB–RR recorded the narrowest error band (train min = 0.004 MPa, 
max = 6.245 MPa; test min = 0.064 MPa, max = 8.158 MPa), followed 
by RF and ANN. This behavior reinforces the observation that ensemble 
and hybrid-regularized learners outperform purely neural or kernel- 
based models in prediction precision and consistency.

4.2.2. Comparison with existing studies
To further evaluate the effectiveness of the proposed framework, the 
model performance was compared with existing studies on fiber- 
reinforced concrete reported in the literature. Previous studies 
employing machine learning models for strength prediction have re­
ported R² values typically in the range of 0.87–0.91, depending on 

11 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 011. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 012

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 5. Absolute error plots of a) SVR, b) RF and c) XGB-RR.

dataset size, fiber type, and modelling approach. In the present study, 
the XGB–RR model achieved a test R² value of 0.901 with a low pre­
diction error, demonstrating competitive and reliable performance.

The improved accuracy can be attributed to the integration of hybrid 
fiber systems and the hybrid GA–BO optimization strategy, which en­
hances the model’s ability to capture complex nonlinear interactions 
among mix constituents. Compared to conventional models such as ANN 
and RF reported in earlier studies, the proposed framework provides 
improved generalization and robustness. This indicates that the devel­
oped approach is effective for strength prediction of hybrid fiber- 
reinforced recycled aggregate concrete and is consistent with trends 
reported in the literature (Table 9).

These findings are also consistent with previous studies on fiber- and 
filler-based composite systems, where hybrid reinforcement and 

optimized material composition have been shown to enhance mechan­
ical performance. The present results further confirm that the combined 
use of hybrid fibers and advanced optimization techniques can effec­
tively improve both material behavior and predictive modeling 
accuracy.

4.3. SHAP-based model interpretation

Following the evaluation of model performance, the interpretability 
of the best-performing XGB–RR model was analyzed using SHAP. This 
analysis aimed to understand how each input parameter influenced the 
predicted CS of FR-HSC. Fig. 7 shows the mean absolute SHAP values, 
ranking the relative influence of the input features on the model pre­
dictions. The solution-to-binder ratio (S/B) exhibited the highest SHAP 

12 
```

## PDF Page 013

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 6. Absolute error plots of a) ANN, b) DCN and c) CNN-LSTM.

Table 9 
Comparison of model performance with existing studies on fiber-reinforced concrete.

Approach
Fiber Type
R²
RMSE (MPa)
Key Observation
Study

ML-based model
Steel fiber
0.88
9.8
Moderate prediction accuracy
[77] (2021)
Ensemble ML
Hybrid fiber
0.9
8.5
Improved performance with hybrid fibers
[78] (2022)
RF model
Steel fiber
0.89
9.1
Stable but limited generalization
[79] (2025)
ANN model
Hybrid fiber
0.87
10.2
Sensitive to dataset size
[80] (2026)
ML model
Polypropylene fiber
0.91
8.3
Good prediction performance
[31] (2023)
GA–BO optimized XGB-RR
Hybrid fiber
0.901
8.9
High accuracy with improved generalization
Present Study

magnitude, indicating its strong influence on the predicted compressive 
strength. Steel fiber content and cement content were the next most 

13 
```

### Detected grid for Table 9

| Approach | Fiber Type | R² | RMSE (MPa) | Key Observation | Study |
| --- | --- | --- | --- | --- | --- |
| ML-based model<br>Ensemble ML<br>RF model<br>ANN model<br>ML model<br>GA–BO optimized XGB-RR | Steel fiber<br>Hybrid fiber<br>Steel fiber<br>Hybrid fiber<br>Polypropylene fiber<br>Hybrid fiber | 0.88<br>0.9<br>0.89<br>0.87<br>0.91<br>0.901 | 9.8<br>8.5<br>9.1<br>10.2<br>8.3<br>8.9 | Moderate prediction accuracy<br>Improved performance with hybrid fibers<br>Stable but limited generalization<br>Sensitive to dataset size<br>Good prediction performance<br>High accuracy with improved generalization | [77] (2021)<br>[78] (2022)<br>[79] (2025)<br>[80] (2026)<br>[31] (2023)<br>Present Study |

## PDF Page 014

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 7. Feature importance of mean absolute SHAP.

influential variables, followed by superplasticizer dosage, reflecting 
their importance in the learned model response. Natural fine and coarse 
aggregates showed moderate SHAP contributions, while recycled coarse 
aggregate exhibited a slight negative influence, consistent with its 
higher porosity. Polypropylene fiber had a moderate contribution, 
indicating its limited role in compressive strength prediction. The 
remaining variables, including fly ash, silica fume, and water, displayed 
lower SHAP magnitudes, suggesting secondary but stabilizing contri­
butions through interaction with dominant parameters such as cement, 
steel fiber, and S/B.

Fig. 8 further visualizes the SHAP summary and heatmap distribu­
tions, illustrating how feature values (color-coded from low to high) 
affect the model output. The summary plot shows that higher S/B and SF 
values shift SHAP impacts positively, leading to higher CS predictions, 
whereas increased RCA and W values reduce predicted strength. The 
clustering of data points near zero for lower-ranked variables indicates 
stable but limited variation in their contribution across the dataset. The 
SHAP heatmap provides a holistic view of the interaction between 
variables across multiple samples. The dominant red shades in the top 
bands (S/B and SF) confirm their strong positive impact, while light blue 
gradients in RCA and W highlight their negative influence. The rela­
tively smooth transition of color across SP, NFA, and PF suggests these 
parameters consistently modulate strength without abrupt variations. 
This clear visualization supports that the XGB–RR model effectively 
captured both direct and combined effects of multiple material 
parameters.

4.3.1. SHAP dependence analysis
To further explore the nonlinear relationships between key mix 
design parameters and the predicted compressive strength, SHAP 
dependence plots were analyzed for all major features (Fig. 9). Each plot 
shows how changes in a specific variable affect its SHAP value, repre­
senting its direct influence on the model output. The blue dashed curves 
indicate the trend of feature impact, while the red points represent in­
dividual sample contributions. The dependence trend for C shows a 
gradual positive increase in SHAP value with rising cement content up to 
around 700–800 kg/m³, suggesting that higher cement quantities 
contribute positively to strength development.

For the admixture parameters, SF displayed a strong positive trend, 
confirming its significant enhancement of CS through micro-filling and 
pozzolanic reactions. The steady rise in SHAP value with SF content 
indicates that its addition continuously benefits matrix refinement. The 
SP also showed a positive monotonic relation, where higher dosage 
improved workability and compaction, thereby increasing SHAP values. 
Finally, the PF exhibited a mild U-shaped relationship, with low SHAP 
influence at small contents and a slight increase beyond 0.8%. This 
implies that fibers improve structural integrity mainly at higher pro­
portions, contributing to ductility and crack resistance rather than 
compressive gain.

4.3.2. SHAP waterfall interpretation
To further interpret individual model predictions, SHAP waterfall 
plots were generated for two representative cases: one with low pre­
diction error (Fig. 10a) and another with median error (Fig. 10b). These 
plots illustrate how each variable contributes to increasing or decreasing 
the predicted CS relative to the model’s mean output. In the low-error 
case, the predicted CS (f(x) = 68.81 MPa) closely matched the experi­
mental value. The S/B showed the strongest negative influence (−7.71), 
while C and SF provided major positive contributions (+2.72 and 
−2.65). Other parameters such as NFA, F, and NCA had minor effects, 
indicating a balanced mix design and a well-calibrated model response.

For the median-error case (f(x) = 39.43 MPa), S/B again dominated 
with a strong negative contribution (−28.82), significantly lowering the 
predicted strength. SF, C, and SP also contributed negatively, while NFA 
and F slightly increased the prediction. This reflects an unbalanced mix 
with excessive sand content and under-optimized binder proportions. 
Overall, the waterfall analysis confirmed that deviations in S/B and 
binder composition are the main sources of prediction variation, while 
other factors contribute moderately. The consistent dominance of S/B 
and SF across samples reinforces their critical role in governing 
compressive strength and validates the interpretability of the GA–BO- 
optimized XGB–RR model.

Fig. 8. SHAP feature plot and heatmap distribution.

14 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 014. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 015

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 9. SHAP dependence plot for all input features.

4.4. GUI development

A user-interactive graphical user interface (GUI) was developed to 
integrate the complete hybrid AI–optimization framework into a single, 
practical platform for real-time prediction and mix optimization of FR- 
HSC. The GUI acts as a front-end system that connects the trained ma­
chine learning and deep learning models with the GA–BO hybrid opti­
mization framework, enabling automatic prediction, evaluation, and 
mix proportion tuning. The GUI framework (Fig. 11) was designed using 
Python Tkinter library, ensuring a simple, responsive, and technically 
efficient interface. It links directly with the optimized models including 

SVR, RF, XGB-RR, ANN, DCN, and CNN–LSTM, allowing comparative 
evaluation of model performance in a single environment. Each model 
operates using the tuned hyperparameters obtained from the GA–BO 
optimization stage, ensuring accurate and consistent prediction results.

During execution, the GUI initiates the GA–BO module, where the 
Genetic Algorithm performs global parameter exploration and the 
Bayesian Optimization stage refines the solutions through local proba­
bilistic search. The system automatically identifies the optimal config­
uration that yields the highest compressive strength while maintaining 
material efficiency. The final prediction results are displayed on the 
interface, highlighting the best-performing model, typically the XGB- 

15 
```

## PDF Page 016

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

Fig. 10. SHAP waterfall for a) low prediction error, b) median prediction error.

Fig. 11. GUI framework for compressive strength prediction using hybrid AI–optimization models.

RR, due to its stable and high-accuracy output.

The interface includes a full application window with minimize, 
maximize, and close controls for a realistic desktop appearance. It pro­
vides a smooth workflow between model computation, optimization, 
and result visualization without requiring additional coding or manual 
setup. This GUI serves as a decision-support platform that translates 
complex computational algorithms into a practical engineering tool, 
capable of assisting researchers and engineers in designing, analysing, 
and optimizing FR-HSC mixes efficiently.

4.5. Potential engineering applications

The developed HFR-RAC demonstrates strong potential for advanced 
structural applications, supported by both superior mechanical perfor­
mance and reliable AI-based prediction. The achieved compressive 
strength of 111.96 MPa confirms its suitability for high-strength ele­
ments such as columns, shear walls, and high-rise structural systems. 
The synergistic action of steel fibers (macrocrack bridging) and poly­
propylene fibers (microcrack control) enhances crack resistance, stress 
distribution, and overall matrix integrity.

From a modelling perspective, the proposed framework achieved 

16 
```

## PDF Page 017

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

high prediction accuracy (R² = 0.901 in testing), indicating reliable 
performance across varying mix compositions. The integration of 
GA–BO optimization improves parameter tuning and model robustness, 
enabling efficient and performance-based mix design with reduced 
experimental effort. The improved crack resistance and energy absorp­
tion capacity make the material suitable for impact- and blast-resistant 
structures, industrial flooring, and protective infrastructure. The use of 
25% recycled coarse aggregate further supports sustainable construction 
without significant loss of performance.

Beyond conventional applications, the developed material system 
also shows promise for specialized and high-risk environments such as 
nuclear shielding and radiation-resistant concrete systems. In such 
cases, long-term durability and resistance to degradation mechanisms, 
including radiation-induced damage and water radiolysis in hydrated 
cementitious systems, become critical factors. Although these effects 
were not directly investigated in the present study, the achieved high 
strength, dense matrix structure, and controlled crack propagation 
indicate the potential of the proposed system for extension into such 
advanced applications.

Furthermore, the developed AI-based framework is not limited to 
compressive strength prediction but can be extended to multiple do­
mains, including durability assessment, life-cycle performance predic­
tion, and multi-objective optimization of concrete materials. This makes 
the approach highly adaptable for various engineering fields such as 
infrastructure design, precast manufacturing, smart construction sys­
tems, and digital material engineering. Overall, the combination of high- 
performance material design and robust AI-driven prediction provides a 
scalable 
and 
efficient 
solution 
for 
next-generation 
concrete 
technologies.

5. Conclusions and future directions

The present study developed and validated a hybrid optimization- 
driven machine learning and deep learning framework to predict the 
compressive strength of hybrid-fiber-reinforced high-strength concrete. 
The findings emphasize that combining data-driven learning with 
interpretable optimization enhances the predictive understanding of 
concrete performance. 

1. Feature selection through correlation, pairwise, and statistical 
analysis showed that C, W, and S/B had strong positive effects 
(r > 0.7) on CS, while F and RCA showed mild negative influence. 
Data were consistent with C (290–833 kg/m³), S/B (0.2–0.6), and CS 
(11.4–165.7 MPa).
2. The hybrid GA–BO approach effectively optimized model hyper­
parameters, improving prediction accuracy and generalization. 
Among all models, the optimized XGB–RR model achieved the lowest 
error levels, with MAE values of 1.1 MPa for training and 6.8 MPa for 
testing.
3. The XGB–RR model demonstrated the best overall predictive per­
formance, achieving R² = 0.998 and RMSE = 1.397 MPa during 
training, and R² = 0.901 during testing, indicating strong general­
ization capability.
4. Absolute error analysis showed that most predictions fell within 
±10% of experimental values, with XGB–RR exhibiting the lowest 
maximum absolute errors in both training (6.24 MPa) and testing 
(8.15 MPa).
5. SHAP-based interpretation identified solution-to-binder ratio, steel 
fiber content, cement content, and superplasticizer dosage as the 
most influential variables. Dependence analysis indicated optimal 
solution-to-binder ratios of 0.25–0.35 and steel fiber contents of 
1–2% for higher predicted strengths.
6. The developed hybrid fiber-reinforced recycled aggregate concrete 
demonstrates strong potential for use in high-strength structural el­
ements such as columns, shear walls, and impact-resistant 

infrastructure, supported by its high compressive strength and 
improved crack resistance.

6. Future directions

Future research can focus on expanding the current hybrid 
AI–optimization framework by incorporating larger and more diverse 
datasets covering different curing ages, environmental exposures, and 
waste-based supplementary materials. Integrating multi-objective opti­
mization can help simultaneously improve strength, durability, and 
sustainability parameters. Advanced deep learning architectures such as 
Transformer-based or attention-driven networks could further enhance 
prediction accuracy and feature interaction understanding. Addition­
ally, extending the developed GUI into a cloud-based platform or mobile 
application can facilitate real-time implementation of mix design opti­
mization for field engineers and researchers. Furthermore, future studies 
may explore the applicability of the proposed framework to specialized 
systems such as radiation-resistant or nuclear-grade concrete, where 
long-term degradation mechanisms, including water radiolysis, may 
influence material performance.

7. Limitations

Despite the applied data standardization procedures, the authors 
acknowledge that combining experimental and literature-based datasets 
may introduce unavoidable bias due to differences in binder chemistry, 
curing age, specimen geometry, and testing protocols across studies. The 
relatively small size of the experimentally generated dataset also limits 
the feasibility of conducting statistically robust analyses such as 
experimental-only model training, confidence interval estimation, 
bias–variance decomposition, and learning curve evaluation. Therefore, 
the reported results should be interpreted as demonstrating the general 
predictive capability and comparative performance of the proposed 
framework rather than absolute accuracy for a single standardized mix 
system. Future work will focus on expanding experimentally generated 
datasets under uniform testing conditions to enable more rigorous un­
certainty, sensitivity, and statistical reliability analyses.

CRediT authorship contribution statement

Vishnuvardan Narayanamurthi: Data curation. Angoth Anurag: 
Visualization, Methodology, Investigation. B VISWESWARA REDDY: 
Investigation, Data curation. Tejeswara Rao Maganti: Writing – review 
& editing, Writing – original draft, Visualization, Validation, Supervi­
sion, Conceptualization, Data curation, Formal analysis, Investigation, 
Methodology, Project administration, Resources. Madhava Krishna 
Reddy Gaddam: Investigation, Data curation. Upendra R Darla: Data 
curation, Conceptualization. V Vinay: Data curation, Conceptualiza­
tion. Supriya Purumani: Writing – review & editing, Methodology, 
Investigation, Data curation.

Declaration of Competing Interest

The authors declare that they have no known competing financial 
interests or personal relationships that could have appeared to influence 
the work reported in this paper.

References

[1] T.R. Maganti, K.R. Boddepalli, Optimization of mechanical and impact resistance 

of high strength glass fiber reinforced alkali activated concrete containing silica 
fume: an experimental and response surface methodology approach, Case Stud. 
Constr. Mater. (2025) e04343, https://doi.org/10.1016/j.cscm.2025.e04343.
[2] T.R. Maganti, K.R. Boddepalli, Synergistic enhancement of compressive strength 

and impact resistance in alkali-activated fiber-reinforced concrete through silica 
fume and hybrid fiber integration, Constr. Build. Mater. 471 (2025) 140702, 
https://doi.org/10.1016/j.conbuildmat.2025.140702.

17 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 017. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 018

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

[3] T.-D. Phan, M.-T. Nguyen, N.-T. Tran, K. Le-Trung, D.-L. Nguyen, 

Electromechanical behavior and fracture energy of high-performance fiber- 
reinforced concrete under cyclic bending, J. Mater. Eng. Perform. (2025), https:// 
doi.org/10.1007/s11665-025-12107-3.
[4] T.R. Maganti, K.R. Boddepalli, Mechanical and microstructural properties of 

sustainable ternary blended alkali-activated concrete, Sustainability 6 (2025) 
100122, https://doi.org/10.1016/j.nxsust.2025.100122.
[5] T.R. Maganti, H.K. Reddy Gopireddy, K.R. Boddepalli, Enhanced flexural 

performance and crack control in hybrid fiber ECC-ACC beams, Ain Shams Eng. J. 
16 (7) (2025) 103451, https://doi.org/10.1016/j.asej.2025.103451.
[6] M. Ebad, S. Vyas, Predicting crack propagation rate in reinforced concrete 

structures using classical and ensemble machine learning with SHAP-based 
interpretability, Asian J. Civ. Eng. (2025), https://doi.org/10.1007/s42107-025- 
01567-6.
[7] G.C. Gandhi, P. Mehta, A. Sodha, Optimization of CNT–GGBS–fly ash blends for 

enhanced strength and durability of cementitious concrete, Asian J. Civ. Eng. 
(2025), https://doi.org/10.1007/s42107-025-01564-9.
[8] H.K. Singh, A. Verma, S.K. Gupta, D. Singh, D.V.P. Suman, Machine learning- 

driven optimization of concrete mixes incorporating treated sludge, Asian J. Civ. 
Eng. 26 (9) (2025) 3889–3899, https://doi.org/10.1007/s42107-025-01404-w.
[9] F. Kechroud, A. Benzaamia, M. Ghrici, Optimized regression-based machine 

learning models for predicting chloride diffusion in concrete, Asian J. Civ. Eng. 26 
(6) (2025) 2513–2526, https://doi.org/10.1007/s42107-025-01326-7.
[10] M. Sudheer, B. Rao, Machine learning based boosting models for predicting 

flexural strength of steel fiber reinforced concrete, Asian J. Civ. Eng. 26 (8) (2025) 
3507–3517, https://doi.org/10.1007/s42107-025-01384-x.
[11] S.S. Kumar, P. Shyamala, V. Vignesh, M.I. Ammarullah, Experimental 

characterisation and machine learning (ML)-based tensile strength prediction of 
sugarcane bagasse, hemp and flax fibre hybrid composites for potential biomedical 
applications, Mater. Technol. 41 (1) (2026), https://doi.org/10.1080/ 
10667857.2026.2618229.
[12] V. Vignesh, S.S. Kumar, A.M.A. Mohan, I.V. Arasu, N. Nagaprasad, R. Krishnaraj, 

Machine learning-based estimation and optimization of Phoenix dactylifera seed 
powder reinforced vinyl ester bio-composites, Sci. Rep. 16 (1) (2026) 6663, 
https://doi.org/10.1038/s41598-026-37202-w.
[13] L. Brahmeswari, B. Rao, Ultra-high performance concrete compressive strength 

prediction using machine learning boosting algorithms, Asian J. Civ. Eng. 26 (12) 
(2025) 5139–5154, https://doi.org/10.1007/s42107-025-01476-8.
[14] A. Kumar, S. Sen, M.P. Singh, S. Sinha, B. Kumar, Explainable machine learning 

models for predicting compressive strength of high-volume fly ash concrete, Asian 
J. Civ. Eng. 26 (11) (2025) 4753–4773, https://doi.org/10.1007/s42107-025- 
01454-0.
[15] D.-L. Nguyen, T.-D. Phan, Self-sensing capacity of strain-hardening fiber-reinforced 

cementitious composites: machine learning prediction and experimental 
validation, Asian J. Civ. Eng. 26 (4) (2025) 1801–1818, https://doi.org/10.1007/ 
s42107-025-01291-1.
[16] N.B.K. Babu, et al., Effect of natural hybrid fillers reinforced vinyl ester composites 

on mechanical and physical properties, Mater. Res. Express 11 (10) (2024) 105504, 
https://doi.org/10.1088/2053-1591/ad8105.
[17] J. David Gnanaraj, et al., Investigation into mechanical, thermal and water 

absorption behaviors of Cocos nucifera shell filler reinforced vinyl ester polymeric 
composites, J. Polym. Environ. 30 (5) (2022) 2142–2154, https://doi.org/ 
10.1007/s10924-021-02343-8.
[18] S.S. Kumar, R. Muthalagu, V. Vignesh, G.T. Mahesha, Performance evaluation of 

hybrid kenaf–pineapple leaf–flax fiber reinforced vinyl ester composites: 
mechanical and thermal characteristics for diverse engineering prototype 
applications, J. Nat. Fibers 23 (1) (2026), https://doi.org/10.1080/ 
15440478.2026.2629564.
[19] Q. Xu, et al., Experimental study on residual mechanical properties of steel-PVA 

hybrid fiber high performance concrete after high temperature, Constr. Build. 
Mater. 458 (2025) 139735, https://doi.org/10.1016/j.conbuildmat.2024.139735.
[20] S. Sivakumar, V. Vignesh, I.V. Arasu, G. Venkatesan, B.R. Mohamed Rabi, M. Adam 

Khan, Experimental investigation on tensile and flexural properties of randomly 
oriented treated palmyra fibre reinforced polyester composites, Mater. Today Proc. 
46 (2021) 7556–7560, https://doi.org/10.1016/j.matpr.2021.01.511.
[21] A. Stalin, S. Mothilal, V. Vignesh, K.J. Nagarajan, T. Karthick, Mechanical 

properties of Typha Angustata/vetiver/banana fiber mat reinforced vinyl ester 
hybrid composites, J. Nat. Fibers 19 (13) (2022) 5227–5238, https://doi.org/ 
10.1080/15440478.2021.1875366.
[22] S.S. Kumar, V.M. Raja, S. Sudhagar, G. Kanagaraj, V. Vignesh, P. Manimaran, 

Static, dynamic mechanical and thermal characteristics of Luffa, Morinda tinctoria, 
and Myrobalan reinforced epoxy hybrid biocomposites, Fibers Polym. 24 (6) 
(2023) 2093–2105, https://doi.org/10.1007/s12221-023-00196-7.
[23] D. G. J, V. V, M. Hashem, H. Fouad, Statistical approach to explore sustainable 

characteristics of cellulosic Desmostachya bipinnata fiber and its chemically 
modified conditions, Mater. Res. Express 11 (9) (2024) 095302, https://doi.org/ 
10.1088/2053-1591/ad7446.
[24] V. Vignesh, et al., Cellulosic fiber based hybrid composites: a comparative 

investigation into their structurally influencing mechanical properties, Constr. 
Build. Mater. 271 (2021) 121587, https://doi.org/10.1016/j. 
conbuildmat.2020.121587.
[25] D. Manikandan, V.C. Sathish Gandhi, R. Kumaravelan, V. Vignesh, Effect of hybrid 

filler loading (Polyalthia longifolia seed and graphite) on the mechanical and 
thermal properties of vinyl ester composites, Polym. Compos. 45 (7) (2024) 
6318–6331, https://doi.org/10.1002/pc.28199.

[26] V. Vignesh, et al., Development of hybrid fiber-reinforced vinyl ester composites 

for civil and automotive applications, Sci. Rep. 15 (1) (2025) 37174, https://doi. 
org/10.1038/s41598-025-21314-w.
[27] G. Rajeshkumar, V. Vignesh, A.M.A. Mohan, S.V.N. Prasaadh, A. Poovarasan, M. 

I. Ammarullah, Performance analysis of NaOH-treated randomly oriented Bauhinia 
purpurea L fiber/epoxy (BPFE) composites: mechanical and free vibration studies 
for biomedical applications, J. Nat. Fibers 22 (1) (2025), https://doi.org/10.1080/ 
15440478.2025.2543119.
[28] J. Jakubowski, K. Tomczak, Dataset for developing deep learning models to assess 

crack width and self-healing progress in concrete, Sci. Data 12 (1) (2025) 165, 
https://doi.org/10.1038/s41597-025-04485-z.
[29] A. Hosseinzadeh, M. Dehestani, Intelligent low carbon reinforced concrete beam 

design optimization via deep reinforcement learning, Sci. Rep. 15 (1) (2025) 
33143, https://doi.org/10.1038/s41598-025-18543-4.
[30] S.A. El-aal, A. Deifalla, N.I. Ghali, A.A. Naim, A deep learning model for the 

punching shear strength of prestressed concrete slabs, Int. J. Mach. Learn. Cybern. 
16 (10) (2025) 7809–7828, https://doi.org/10.1007/s13042-025-02687-w.
[31] T.R. Maganti, R. Dugalam, G. Patnaik, G.N. Babu, Development of a machine 

learning algorithm for predicting compressive strength of alkali-activated recycled 
concrete, J. Sustain. Cem. Based Mater. (2026) 1–22, https://doi.org/10.1080/ 
21650373.2026.2617175.
[32] B.P. Nandurkar, et al., Optimization and predictive performance of fly ash-based 

sustainable concrete using integrated multitask deep learning framework with 
interpretable machine learning techniques, Sci. Rep. 15 (1) (2025) 30820, https:// 
doi.org/10.1038/s41598-025-16678-y.
[33] R.K. Tipu, A. Goyal, D. Singh, A.K.A. Kumar, Integrated deep learning and Bayesian 

optimization approach for enhanced prediction of high-performance concrete 
strength, Asian J. Civ. Eng. 26 (6) (2025) 2371–2390, https://doi.org/10.1007/ 
s42107-025-01313-y.
[34] N. Sharma, Seema, S. Paruthi, R.K. Tipu, Interpretable GA-PSO-optimised deep 

learning for multi-objective geopolymer concrete strength prediction, Asian J. Civ. 
Eng. 26 (11) (2025) 4679–4706, https://doi.org/10.1007/s42107-025-01450-4.
[35] S.X. Zhou, Y. Pan, J. Guan, Q. Wang, Multi-band feature images concrete crack 

segmentation framework using deep learning, KSCE J. Civ. Eng. 28 (9) (2024) 
3902–3912, https://doi.org/10.1007/s12205-024-2284-9.
[36] M. Gupta, I. Thapa, S. Ghani, S. Prakash, Integrated modeling approach for 

assessing sustainable concrete incorporating waste glass powder: a finite element 
and deep learning perspective, Environ. Sci. Pollut. Res. (2025), https://doi.org/ 
10.1007/s11356-025-36767-9.
[37] N. Bheel, A. Waqar, D. Radu, O. Benjeddou, M. Alwetaishi, H.R. Almujibah, 

A comprehensive study on the impact of nano-silica and ground granulated blast 
furnace slag on high strength concrete characteristics: RSM modeling and 
optimization, Structures 62 (2024), https://doi.org/10.1016/j. 
istruc.2024.106160.
[38] M. Guo, Y. Guo, G. Sun, C. Yang, D. Luo, Preparation and evaluation of 

compatibilized SBS/CR composite-modified asphalt by exploiting CCD-RSM: a 
higher value utilization pathway for waste rubber, Constr. Build. Mater. 493 
(2025) 143166, https://doi.org/10.1016/j.conbuildmat.2025.143166.
[39] V.H.P. Silva, C.L.E. Pessoa, D. dos S. Sousa, R. Stefani, Using synthetic data to 

develop machine learning models to predict the performance of fiber-reinforced 
concrete, Asian J. Civ. Eng. 26 (5) (2025) 2209–2221, https://doi.org/10.1007/ 
s42107-025-01308-9.
[40] S. Patil, G. Niveda, B.J.P. Babu, G.M. Jayashree, Anigowda, S.S. Chandra, 

Sustainable concrete incorporating banana leaf ash: strength prediction and 
optimisation using advanced machine learning algorithms, Asian J. Civ. Eng. 
(2025), https://doi.org/10.1007/s42107-025-01527-0.
[41] Md.H.R. Sobuz, M. Khatun, Md.K.I. Kabbo, N.M. Sutan, An explainable machine 

learning model for encompassing the mechanical strength of polymer-modified 
concrete, Asian J. Civ. Eng. 26 (2) (2025) 931–954, https://doi.org/10.1007/ 
s42107-024-01230-6.
[42] T. Rahman, P. Zheng, S. Sultana, Bayesian optimized LightGBM model for 

predicting the fundamental vibrational period of masonry infilled RC frames, 
Front. Struct. Civ. Eng. 18 (7) (2024) 1084–1102, https://doi.org/10.1007/ 
s11709-024-1077-z.
[43] Y. Chen, Q. Fu, W. Zheng, Interpretable machine learning model for forecasting 

compressive strength of aeolian sand concrete, Front. Struct. Civ. Eng. (2025), 
https://doi.org/10.1007/s11709-025-1227-y.
[44] T.-D. Phan, M.T. Nguyen, D.-L. Nguyen, Resistance of concrete-filled stainless steel 

tubular columns with novel hybrid XGB–TO model, Mag. Concr. Res. 77 (23–24) 
(2025) 1363–1390, https://doi.org/10.1680/jmacr.25.00022.
[45] D.-L. Nguyen, T.-D. Phan, Investigation on compressive strength of hollow concrete 

prisms using data-driven approaches and parametric analyses, Innov. Infrastruct. 
Solut. 10 (6) (2025) 268, https://doi.org/10.1007/s41062-025-02047-1.
[46] D.-L. Nguyen, T.-D. Phan, Enhanced prediction of compressive strength in high- 

strength concrete using a hybrid adaptive boosting - particle swarm optimization, 
Asian J. Civ. Eng. 26 (3) (2025) 1059–1076, https://doi.org/10.1007/s42107-024- 
01233-3.
[47] T.-D. Phan, D.-L. Nguyen, Data-driven approaches for predicting and optimizing 

the compressive strength of self-compacting concrete, Mater. Today Commun. 42 
(2025) 111298, https://doi.org/10.1016/j.mtcomm.2024.111298.
[48] P. Qu´eva, L. Jason, G. Arnaud, G. Sarazin, Tailored genetic algorithms for the 

detailed design optimization of reinforced concrete structures: case study on a 
flexural beam, Struct. Multidiscip. Optim. 68 (8) (2025) 161, https://doi.org/ 
10.1007/s00158-025-04092-x.

18 
```

## PDF Page 019

```text
V. Narayanamurthi et al.                                                                                                                                                                                                                     
Next Materials 12 (2026) 102416 

[49] S. Zuo, B. Liu, Optimization design of concrete mix proportion based on support 

vector machine regression and enhanced genetic algorithm, Discov. Appl. Sci. 7 (3) 
(2025) 200, https://doi.org/10.1007/s42452-025-06603-3.
[50] M.M. Alsaadawi, M.K. Elshaarawy, A.K. Hamed, Concrete compressive strength 

classification using hybrid machine learning models and interactive GUI, Innov. 
Infrastruct. Solut. 10 (5) (2025) 198, https://doi.org/10.1007/s41062-025-01983- 
2.
[51] M.U. Gazi, Md.T. Hasan, P. Debnath, Few-shot meta-learning for concrete strength 

prediction: a model-agnostic approach with SHAP analysis, AI Civ. Eng. 4 (1) 
(2025) 20, https://doi.org/10.1007/s43503-025-00064-8.
[52] A. Tiwari, A.K. Gupta, T. Gupta, A robust approach to shear strength prediction of 

reinforced concrete deep beams using ensemble learning with SHAP 
interpretability, Soft Comput. 28 (7–8) (2024) 6343–6365, https://doi.org/ 
10.1007/s00500-023-09495-w.
[53] M.N. Uddin, L.-Z. Li, B.-Y. Deng, J. Ye, Interpretable XGBoost–SHAP machine 

learning technique to predict the compressive strength of environment-friendly 
rice husk ash concrete, Innov. Infrastruct. Solut. 8 (5) (2023) 147, https://doi.org/ 
10.1007/s41062-023-01122-9.
[54] M.S. Mahmood, et al., Machine learning prediction and explainability analysis of 

high strength glass powder concrete using SHAP PDP and ICE, Sci. Rep. 15 (1) 
(2025) 22089, https://doi.org/10.1038/s41598-025-04762-2.
[55] S.O. Abioye, Y.O. Babatunde, O.A. Abikoye, A.N. Shaibu, B.J. Bankole, Optimized 

machine learning algorithms with SHAP analysis for predicting compressive 
strength in high-performance concrete, AI Civ. Eng. 4 (1) (2025) 16, https://doi. 
org/10.1007/s43503-025-00061-x.
[56] M.M. Islam, et al., Prediction of compressive strength of high-performance 

concrete using optimization machine learning approaches with SHAP analysis, 
J. Build. Pathol. Rehabil. 9 (2) (2024) 94, https://doi.org/10.1007/s41024-024- 
00445-z.
[57] X. Wang, et al., Compressive strength prediction of basalt fiber reinforced concrete 

based on interpretive machine learning using SHAP analysis, Iran. J. Sci. Technol. 
Trans. Civ. Eng. 49 (3) (2025) 2461–2480, https://doi.org/10.1007/s40996-024- 
01594-4.
[58] R. Shanthi Vengadeshwari, et al., SHAP-based prediction and optimization of 

compressive strength in M30 concrete with dry sewage sludge as fine aggregate 
replacement, Discov. Mater. 5 (1) (2025) 183, https://doi.org/10.1007/s43939- 
025-00383-8.
[59] T.R. Maganti, C.S. Kandikuppa, H.K.R. Gopireddy, R. Dugalam, K.R. Boddepalli, 

Enhanced compressive strength and impact resistance in hybrid fiber reinforced 
ternary-blended alkali-activated concrete: an experimental, weibull analysis and 
finite element simulation, Compos. Part. C: Open. Access. 17 (2025) 100629, 
https://doi.org/10.1016/j.jcomc.2025.100629.
[60] T.R. Maganti, A. Angoth, S. Purumani, L.L. Damaraju, L. Chowdary, P. Yendava, 

Development and optimization of sustainable self-compacting alkali-activated 
concrete incorporating rice husk ash and fly ash–based artificial coarse aggregates, 
Sustain. Chem. Pharm. 51 (2026) 102375, https://doi.org/10.1016/j. 
scp.2026.102375.
[61] P.A. Sudam, et al., Mechanical and durability enhancement of hybrid fiber- 

reinforced quaternary blend geopolymer composites through response surface 
methodology modelling, Structures 88 (2026) 111787, https://doi.org/10.1016/j. 
istruc.2026.111787.
[62] G.D.R. Naidu, M.K.R. Gaddam, T.R. Maganti, A. Anurag, L. Chowdary, Energy- 

efficient ternary blended alkali-activated hybrid fiber reinforced concrete with 
recycled aggregates and phase change materials, J. Build. Pathol. Rehabil. 11 (1) 
(2026) 25, https://doi.org/10.1007/s41024-025-00707-4.
[63] E.A.H. Alwesabi, B.H.A. Bakar, I.M.H. Alshaikh, H.M. Akil, Experimental 

investigation on mechanical properties of plain and rubberised concretes with 
steel–polypropylene hybrid fibre, Constr. Build. Mater. 233 (2020) 117194, 
https://doi.org/10.1016/j.conbuildmat.2019.117194.
[64] L. Huang, L. Xu, Y. Chi, H. Xu, Experimental investigation on the seismic 

performance of steel–polypropylene hybrid fiber reinforced concrete columns, 

Constr. Build. Mater. 87 (2015) 16–27, https://doi.org/10.1016/j. 
conbuildmat.2015.03.073.
[65] T. Cui, B. Ning, X. Shi, J. Li, Flexural fatigue behavior of hybrid steel- 

polypropylene fiber reinforced high-strength lightweight aggregate concrete, 
Constr. Build. Mater. 377 (2023) 131079, https://doi.org/10.1016/j. 
conbuildmat.2023.131079.
[66] P. Zhao, Y. Huang, Z. Liu, Y. Lu, H. Wang, Experimental study on seismic 

performance of hybrid steel-polypropylene fiber-reinforced recycled aggregate 
concrete-filled circular steel tube columns, Constr. Build. Mater. 359 (Dec. 2022) 
129418, https://doi.org/10.1016/j.conbuildmat.2022.129418.
[67] H. Guo, L. Jiang, J. Tao, Y. Chen, Z. Zheng, B. Jia, Influence of a hybrid 

combination of steel and polypropylene fibers on concrete toughness, Constr. 
Build. Mater. 275 (2021) 122132, https://doi.org/10.1016/j. 
conbuildmat.2020.122132.
[68] T. Cui, B. Ning, X. Shi, J. Li, A. Li, Axial tensile behavior of hybrid steel- 

polypropylene fiber reinforced high-strength lightweight concrete, Case Stud. 
Constr. Mater. 18 (2023) e02134, https://doi.org/10.1016/j.cscm.2023.e02134.
[69] Y. Li, K.H. Tan, E.-H. Yang, Synergistic effects of hybrid polypropylene and steel 

fibers on explosive spalling prevention of ultra-high performance concrete at 
elevated temperature, Cem. Concr. Compos. 96 (2019) 174–181, https://doi.org/ 
10.1016/j.cemconcomp.2018.11.009.
[70] B. Li, Y. Chi, L. Xu, Y. Shi, C. Li, Experimental investigation on the flexural 

behavior of steel-polypropylene hybrid fiber reinforced concrete, Constr. Build. 
Mater. 191 (2018) 80–94, https://doi.org/10.1016/j.conbuildmat.2018.09.202.
[71] J. Li, et al., Research on mechanical properties of steel-polypropylene fiber 

concrete and application of beam structure, Front. Mater. 11 (2024), https://doi. 
org/10.3389/fmats.2024.1440466.
[72] M. Tawfik, A. El-said, A. Deifalla, A. Awad, Mechanical properties of hybrid steel- 

polypropylene fiber reinforced high strength concrete exposed to various 
temperatures, Fibers 10 (6) (2022) 53, https://doi.org/10.3390/fib10060053.
[73] S. Khaleel Ibrahim, N. Abbas Hadi, M. Movahedi Rad, Experimental and numerical 

analysis of steel-polypropylene hybrid fibre reinforced concrete deep beams, 
Polymers 15 (10) (2023) 2340, https://doi.org/10.3390/polym15102340.
[74] M.A. Memon, N.A. Memon, B.A. Memon, A.H. Memon, A.Q. Memon, Workability 

and mechanical behavior of steel fiber reinforced self-compacting concrete with 
supplementary cementitious materials, Compos. Interfaces 30 (7) (2023) 729–748, 
https://doi.org/10.1080/09276440.2022.2164424.
[75] F.B. Varona, F.J. Baeza, D. Bru, S. Ivorra, Influence of high temperature on the 

mechanical properties of hybrid fibre reinforced normal and high strength 
concrete, Constr. Build. Mater. 159 (2018) 73–82, https://doi.org/10.1016/j. 
conbuildmat.2017.10.129.
[76] A.M. Yassin, M. Mohie Eldin, M.A. Hafez, M.A. Elnaggar, The flexural behavior and 

mechanical properties of super high-performance concrete (SHPC) reinforced using 
the hybridization of micro polypropylene and macro steel fibers, Buildings 14 (7) 
(2024) 1887, https://doi.org/10.3390/buildings14071887.
[77] R. Alyousef, et al., Machine learning-driven predictive models for compressive 

strength of steel fiber reinforced concrete subjected to high temperatures, Case 
Stud. Constr. Mater. 19 (2023) e02418, https://doi.org/10.1016/j.cscm.2023. 
e02418.
[78] Y. Li, et al., Compressive strength of steel fiber-reinforced concrete employing 

supervised machine learning techniques, Materials 15 (12) (2022) 4209, https:// 
doi.org/10.3390/ma15124209.
[79] M.A. Saleh, F. Kazemi, H.S. Abdelgader, H.F. Isleem, Optimization-based 

multitarget stacked machine-learning model for estimating mechanical properties 
of conventional and fiber-reinforced preplaced aggregate concrete, Arch. Civ. 
Mech. Eng. 25 (4) (2025) 185, https://doi.org/10.1007/s43452-025-01236-0.
[80] R. Aayaz, I. Jahan, Application of genetic machine learning for predicting, 

interpreting, and optimizing the strength and sustainability of fiber-reinforced 
concrete, Mater. Today Commun. 50 (2026) 114288, https://doi.org/10.1016/j. 
mtcomm.2025.114288.

19 
```
