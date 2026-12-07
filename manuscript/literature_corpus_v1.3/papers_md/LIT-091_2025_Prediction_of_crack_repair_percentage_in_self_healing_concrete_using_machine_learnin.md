---
paper_id: "LIT-091"
original_filename: "2025 Prediction of crack repair percentage in self-healing concrete using machine learning.pdf"
original_relative_path: "papers/2025 Prediction of crack repair percentage in self-healing concrete using machine learning.pdf"
original_pdf_sha256: "504807c8edaf9cc7513cd15b40f219c019e3c91425b313a229b36bb174c8d1e3"
title: "Prediction of crack repair percentage in self-healing concrete using machine learning"
authors: "Hossein Khosravi; Peyman Kiani; Mohammad Bahram; Mojtaba Lezgy-Nazargah"
year: 2025
journal_or_conference: "Scientific Reports"
doi: "10.1038/s41598-025-30158-3"
pdf_page_count: 21
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
www.nature.com/scientificreports

Prediction of crack repair 
percentage in self-healing concrete 
using machine learning

OPEN

Hossein Khosravi, Peyman Kiani, Mohammad Bahram & Mojtaba Lezgy-Nazargah

Concrete is the most widely used construction material, yet it is highly susceptible to micro-crack 
formation, which can critically reduce its durability and structural performance. This challenge has 
drawn significant research interest toward the self-healing capability of concrete as a sustainable 
solution. However, the effectiveness of self-healing in concrete is still mainly evaluated through 
time-consuming and costly experimental procedures, with no universally accepted standard 
methods, limiting its practical implementation. To address this problem and harness the potential 
of artificial intelligence for modeling complex nonlinear behaviors, this study develops three hybrid 
predictive models: artificial neural network (ANN) optimized with genetic algorithm (GA), particle 
swarm optimization (PSO), and the Levenberg–Marquardt (LM) algorithm. Model performance was 
assessed using multiple statistical indices, and the results demonstrated that all three hybrid models 
outperformed the reference study by Zhuang et al., with the ANN–LM model yielding the highest 
prediction accuracy. The findings highlight that integrating optimization algorithms with ANN provides 
a robust and reliable framework for predicting the crack healing percentage in self-healing concrete, 
offering valuable insights for the design and improvement of durable and sustainable cement-based 
materials.

Keywords  Self-healing concrete, Artificial neural network, Genetic algorithm, Particle swarm optimization, 
Levenberg–Marquardt algorithm

Today, concrete and steel are considered the two dominant construction materials used in structural systems, 
with most structures being built using one or a combination of both materials1. After water, concrete ranks 
as the second most consumed substance globally, with an average of three tons used per person annually. 
The consumption of concrete in construction is nearly double the total usage of all other building materials 
combined, and it is expected to remain a primary material in the future. Due to this extensive usage, any issues 
or deficiencies related to concrete and reinforced concrete structures—particularly in terms of safety and 
maintenance costs—have become a significant public concern2. Concrete is inherently prone to cracking, which 
decreases durability and increases maintenance costs3. Its low tensile strength contributes to the formation of 
cracks, which can occur at any stage of its service life. These cracks may result from various factors such as 
thermal stresses, plastic shrinkage, settlement, drying shrinkage, weather conditions, different loading scenarios, 
or combinations thereof, whether the concrete is in a plastic or hardened state4. Initial micro-cracks are often 
undetectable due to their small size, but they can propagate under environmental exposure and mechanical 
loading5. One of the major durability issues in concrete is its permeability6, which allows the ingress of harmful 
gases and liquids through cracks7. This exposes the reinforcing steel to oxygen and moisture, leading to corrosion 
and increasing the risk of structural deterioration8.

Therefore, the concept of concrete healing has gained substantial attention over the past two decades, as 
evidenced by the number of publications on the topic increasing from 10 in 2002 to 147 in 20179. The idea of self-
healing concrete dates back to ancient Roman times, where a special lime-based mortar was used that exhibited 
self-healing characteristics10. In recent years, several studies have applied machine learning approaches to 
evaluate and predict the self-healing behavior of cement-based materials. Jakubowski and Tomczak have made 
significant contributions in this area. They developed a deep learning metasensor capable of assessing crack 
width and healing progression in concrete structures11. Additionally, they published curated datasets to support 
the training and validation of AI models for crack monitoring and self-healing evaluation12,13. These datasets 
provide high-resolution data crucial for improving the robustness and accuracy of deep learning models. In 
another study, Ravikar et al.14 proposed a machine learning-based framework for predicting the performance of 
smart self-healing concrete, emphasizing the importance of data-driven mix design optimization. Furthermore, 

Department of Civil Engineering, Hakim Sabzevari University, Sabzevar, Iran. email: h.khosravi@hsu.ac.ir

Scientific Reports |          (2026) 16:533 
1
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: physical PDF page 001: 0 replacement/control and 2 private-use glyphs. Original glyph shapes require PDF inspection.]

## PDF Page 002

```text
www.nature.com/scientificreports/

recent work by Khosravi and Bahram demonstrated the potential of hybrid AI models in predicting the 
mechanical properties of geopolymer concrete, reinforcing the importance of combining neural networks with 
evolutionary algorithms. Their findings support the approach taken in this study and offer valuable benchmarks 
for comparison15.

Despite numerous studies on self-healing concrete, conventional predictive models often struggle to 
accurately capture the complex and nonlinear relationships involved in crack healing. These models typically 
rely on simplified assumptions, limiting their predictive accuracy and practical applicability. To address these 
limitations, this study leverages the power of artificial neural networks (ANNs) integrated with optimization 
algorithms—Genetic Algorithm (GA), Particle Swarm Optimization (PSO), and Levenberg–Marquardt (LM)—
to develop hybrid models capable of accurately predicting the crack repair percentage. By combining ANN with 
these optimization techniques, the proposed approach overcomes the challenges of model parameter tuning and 
enhances prediction performance, providing a more robust and reliable tool for evaluating self-healing concrete.
However, designing an effective ANN model is a difficult task due to the need to properly tune its architecture 
and multiple parameters, such as weights and biases. To overcome this issue, integrating optimization algorithms 
with ANNs has been proposed as a solution16.

Recent studies have applied artificial neural networks (ANNs) and soft computing techniques to predict 
concrete compressive strength. For instance, Asteris and Mokos utilized ANN for predicting concrete 
compressive strength in various mixes17. Additionally, Asteris et al. provided a comparative assessment of soft 
computing techniques, including ANN, for estimating compressive strength using non-destructive tests18. A 
growing body of research has focused on the development and performance evaluation of self-healing concrete 
(SHC).Althoey et al.19 proposed a machine learning-based computational approach for detecting crack widths 
in self-healing concrete, demonstrating the potential of AI methods in monitoring and predicting healing 
performance. Anbarlouie et al.20 investigated the contribution of encapsulated polyurethane adhesives in 
improving the static torsional resistance of SHC beams, comparing it with conventional bonded FRP techniques, 
highlighting material-based strategies to enhance structural performance. Van Mullem et al.21 emphasized the 
need for standardization in test methods for SHC, conducting an inter-laboratory study on concrete containing 
macrocapsules, which is critical for ensuring reliable and reproducible assessment protocols. Pan et al.22 
focused on the self-healing performance of reinforced concrete beams using engineered aggregates, illustrating 
innovative approaches to enhance crack closure and structural recovery. Similarly, Dai et al.23 investigated 
fracture mechanisms via validated virtual tests on encapsulation-based SHC beams, providing insights into the 
mechanical behavior during healing processes. Other studies have explored biological approaches for self-healing. 
Salem et al.24 conducted finite element analyses of SHC beams using bacteria, while Prayuda25. experimentally 
demonstrated the repair of flexural cracks in reinforced SHC beams using Bacillus subtilis, showing the feasibility 
of bacterial healing mechanisms. Medeiros and Di Sarno26. proposed experimental cracking methods for SHC, 
offering standardized approaches for assessing healing efficiency. Uddin et al.27 presented smart self-healing 
bacterial concrete for sustainable infrastructure goals, emphasizing environmental benefits alongside structural 
performance.Overall, these studies highlight the growing interest in combining material innovations, biological 
agents, and computational techniques to improve the durability and self-healing capabilities of concrete. While 
each approach provides valuable insights, comprehensive evaluation and comparative studies—particularly 
integrating predictive models with standardized experimental protocols—remain critical for advancing practical 
applications of SHC.

Building upon recent studies in the field, several machine learning (ML) techniques have been applied to 
predict concrete properties with enhanced accuracy and efficiency. Inqiad et al.28 conducted a comparative 
analysis of multiple ML algorithms to forecast the 28-day compressive strength of self-compacting concrete, 
highlighting the effectiveness of ensemble and evolutionary-based models in capturing complex material 
behaviors. Similarly, Inqiad et al.29 extended these approaches to fiber-reinforced self-compacting concrete (FR-
SCC), utilizing Multi-Expression Programming (MEP) and Gene Expression Programming (GEP) to achieve 
reliable predictions of compressive strength.

Beyond concrete materials, neural networks have also been applied to geotechnical and coal-related 
applications. Qi et al.30 employed a radial basis function (RBF) neural network for spatial prediction of soil 
organic carbon in coal mining subsidence areas, demonstrating the capability of ML models to accurately capture 
spatial heterogeneity. Yang et al.31 proposed a bidirectional long short-term memory (Bi-LSTM) network to 
predict spatio-temporal occurrences of coal bursts, illustrating the effectiveness of recurrent neural networks in 
modeling sequential and time-dependent phenomena. Additionally, Inqiad et al.32 investigated soft computing 
models for predicting the strength of bentonite plastic concrete, emphasizing the advantages of hybrid and 
evolutionary ML algorithms in improving prediction accuracy for specialized cementitious materials33.

The development of self-healing concrete has attracted extensive research interest due to its potential to 
autonomously repair cracks and enhance durability. However, understanding and predicting the efficiency of crack 
repair—often expressed as the crack healing percentage—requires a multidisciplinary approach that considers 
material rheology, microstructure evolution, and mechanical behavior under various loading conditions. Yang et 
al.34 reviewed three-dimensional concrete printing technology from a rheological perspective, emphasizing the 
critical role of rheology in ensuring the workability and buildability of cementitious composites. Their insights 
into flow behavior and thixotropy are highly relevant to self-healing concrete, where the material’s ability to 
reflow or close microcracks depends on similar rheological parameters. This connection suggests that machine 
learning (ML) models predicting healing efficiency should incorporate rheological descriptors as key features.

In the field of structural performance, Wang et al.35 experimentally evaluated the axial load-bearing capacity 
of grout-lifted compressible concrete-filled steel tube (CFST) columns. Their findings revealed how internal stress 
redistribution and confinement effects contribute to enhanced load-bearing performance. Analogously, the self-
healing process can also be viewed as a stress-redistribution phenomenon in microcracked regions, indicating 

Scientific Reports |          (2026) 16:533 
2
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 003

```text
www.nature.com/scientificreports/

that similar numerical modeling approaches could be integrated into ML-based predictive frameworks. Zhang 
et al.36 conducted experimental and numerical analyses on torsional behavior of CFRP-strengthened hollow 
RC columns, demonstrating the value of coupling experimental data with simulation to understand composite 
interaction. This integration mirrors the hybrid strategy suitable for predicting crack healing, where ML models 
can be trained on both experimental and simulation-generated datasets to achieve higher accuracy. Ren et 
al.37 studied the dynamic evolution mechanism of fracture systems through hydraulic fracturing experiments 
and finite element simulations, highlighting the time-dependent propagation of cracks and their interaction. 
The temporal and spatial data from such studies inform ML models designed to capture the dynamic healing 
kinetics of self-healing materials. At the microstructural level, Zheng and Baudet38. examined the pore structure 
response of reconstituted clays under 1D compression, while Zheng et al.39 further established the relationship 
between pore-size distribution and compressibility based on fractal theory. These insights underline that healing 
efficiency in concrete is strongly governed by pore structure and its evolution. Incorporating fractal or statistical 
pore features into ML algorithms may thus significantly enhance prediction accuracy of the healing percentage. 
From a structural performance perspective, Yao et al.40 and Huang et al.41 explored seismic responses of steel-
PEC beams and strengthened RC columns, respectively, under complex loading conditions. Their studies 
provide valuable data on cyclic damage and recovery mechanisms, offering parallels to self-healing phenomena 
under repeated stress. Similarly, Yao et al.42 analyzed cyclic performance of novel composite beam-to-column 
connections, introducing the concept of energy dissipation and recovery—a framework analogous to crack 
closure and stiffness regain in self-healing systems.

Collectively, these studies form a foundation for the application of machine learning in predicting crack 
repair percentages. By leveraging insights from rheology34., mechanical response35,36, fracture evolution37., 
microstructural analysis38,39, and structural cyclic behavior40–42., a comprehensive dataset can be constructed 
to train predictive models. Such integration bridges experimental mechanics and computational intelligence, 
enabling more accurate and generalized predictions of self-healing performance in concrete materials.

Based on the aforementioned considerations, this study presents three hybrid models for predicting the crack 
healing percentage in self-healing concrete. These models are developed by combining artificial neural networks 
(ANNs) with Genetic Algorithm (GA), Particle Swarm Optimization (PSO), and Levenberg–Marquardt (LM) 
algorithm. In the proposed approach, the optimization algorithms—GA, PSO, and LM—serve as tools for 
optimizing the weights and biases of the neural network, thereby improving the network’s learning capability 
and prediction accuracy. The main objective of this research is to develop models capable of accurately predicting 
the crack healing efficiency of self-healing concrete. Additionally, the performance of the three optimization 
algorithms is evaluated and compared. Beyond their predictive capacity, these algorithms were specifically 
chosen because of their complementary characteristics: GA provides strong global search ability, PSO enhances 
convergence speed and avoids premature stagnation, and LM ensures efficient fine-tuning of the network 
parameters during training. By leveraging these strengths, the hybrid models not only achieve higher accuracy 
but also demonstrate robustness and adaptability in handling the nonlinear and complex nature of self-healing 
concrete behavior. The proposed models were implemented and programmed using MATLAB R2022a (The 
MathWorks, Inc., Natick, MA, USA), available at https://www.mathworks.com.

Research significance
Despite increasing attention to self-healing concrete, current predictive models remain limited in their ability to 
capture the highly nonlinear and complex mechanisms governing crack healing. Many conventional approaches 
are based on simplified assumptions, which restrict their predictive accuracy and reduce their reliability for 
practical applications.

The proposed hybrid models—ANN integrated with Genetic Algorithm (GA), Particle Swarm Optimization 
(PSO), and Levenberg–Marquardt (LM)—advance the state of the art by addressing these limitations. Specifically, 
the integration of optimization algorithms with neural networks improves parameter tuning, enhances learning 
capability, and significantly increases prediction accuracy compared to existing models.

The findings of this study contribute to the available knowledge by providing a robust and reliable framework 
for predicting crack repair percentage in self-healing concrete. The demonstrated superiority of the ANN–LM 
model, in particular, offers practical insights that can support the design, evaluation, and implementation of 
more durable and cost-effective concrete structures.

The remainder of this paper is organized as follows: Sect.  2 provides a description of artificial neural 
networks and the optimization algorithms used, including Genetic Algorithm, Particle Swarm Optimization, 
and Levenberg–Marquardt. Section  3 describes the dataset employed in this study. Section  4 outlines the 
methodology and the development of the proposed hybrid models. Section 5 presents and discusses the results, 
and Sect. 6 concludes the research and summarizes the main findings.

Computational methodology
Artificial neural networks, genetic algorithm, particle swarm optimization, and levenberg-marquardt
This section provides a brief introduction to Artificial Neural Networks (ANNs), the Genetic Algorithm (GA), 
Particle Swarm Optimization (PSO), and the Levenberg–Marquardt (LM) algorithm. In this study, ANNs are 
employed as predictive tools due to their high capability in forecasting and solving complex and nonlinear 
problems. Moreover, the widely-used optimization algorithms—GA, PSO, and LM—are utilized to optimize the 
weights and biases of the neural network in order to enhance its prediction performance.

Artificial neural network
One of the significant inventions in the field of soft computing is the Neural Network (NN), which is inspired 
by the biological neurons in the human brain. A neural network consists of interconnected units called neurons. 

Scientific Reports |          (2026) 16:533 
3
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 004

```text
www.nature.com/scientificreports/

Each neuron is responsible for receiving input data, processing it, and generating an output33. To compute the 
output, a neuron first calculates the weighted sum of all its inputs and adds a bias term43. Then, an activation 
function is applied to this value to produce the final output. Mathematically, the transformation of inputs to 
output in a neuron can be expressed as follows44:

∑

	
y = f(

wi.xi + b)
(1)

In Eq. (1), f is the activation function, w is the weight, x is the input variable, and b is the bias. An artificial 
neural network (ANN) has the capability to learn from and analyze past data in order to predict outcomes for 
new, unseen data with reasonable accuracy. An ANN may consist of one or more hidden layers, each containing 
multiple neurons. Every neuron receives signals either from the environment or from other neurons, sums these 
signals, and transmits the result to all connected neurons. The input signals are modulated through weighted 
connections, which can be either positive or negative, thereby inhibiting or amplifying the signals. The strength 
and transmission of the output signal are governed by a function known as the activation function. The artificial 
neuron aggregates all input signals and calculates a net input signal as a function of the associated weights. This 
net input signal serves as the input to the activation function, which computes the neuron’s output signal. Each 
neuron also includes an external bias, denoted as b. The bias b influences the net input to the activation function 
by either increasing or decreasing it, depending on whether the bias is positive or negative45,46.

Genetic algorithm
The Genetic Algorithm (GA) is a subfield of evolutionary computation. Genetic algorithms were among the 
first algorithmic models developed to simulate genetic systems. Initially introduced by Fraser47,48, and later 
extended by Bremermann49, Wriedt, and colleagues50, the concept gained widespread attention through the 
extensive work of Holland51, who is now regarded as the father of genetic algorithms45. GAs simulate the process 
of genetic evolution, wherein the characteristics of individuals are represented using genotypes. The primary 
operators in a genetic algorithm include selection (to model the survival of the fittest), and recombination, 
which merges genetic information from two existing data points—referred to as parents—using a crossover 
operator to produce offspring. In addition to crossover, mutation is applied to introduce new genetic traits into 
an individual. Mutation serves to enhance genetic diversity within the population by ensuring a wide variety of 
alleles for each gene remains accessible. It is applied with a specific mutation probability (or mutation rate) to the 
genes of the offspring to generate mutated children. Typically, the mutation rate is kept low to prevent excessive 
distortion of high-quality solutions. Genetic algorithms have been widely used to solve numerous real-world 
optimization problems45. The flowchart illustrating the Genetic Algorithm is presented in Fig. 1.

Particle swarm optimization (PSO)
Similar to the Genetic Algorithm, Particle Swarm Optimization (PSO) is a population-based algorithm. This 
algorithm simulates the navigation mechanism of birds in nature. Its main inspiration comes from the equations 

 

Fig. 1.  Flowchart of the Genetic Algorithm (GA) illustrating its main steps: initialization, selection, crossover, 
mutation, and termination.

Scientific Reports |          (2026) 16:533 
4
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
www.nature.com/scientificreports/

proposed by Reynolds in 1987, who identified three fundamental principles in bird flocking behavior: separation, 
alignment, and cohesion52.

In the PSO algorithm, each solution to a given problem is considered as a “particle” capable of moving 
through the search space. To update the position of each particle, two vectors are used: a position vector and a 
velocity vector. The position vector (x) defines the parameter values of the problem, representing the particle’s 
location in an n-dimensional space, where n is the number of variables. The velocity vector (V) determines the 
direction and magnitude of the particle’s movement. The particles’ positions are updated in each iteration of the 
optimization using the following equation:

	
Xi (t + 1) = Xi (t) + Vi(t + 1)
(2)

In this equation, Xi (t) represents the position of the ith particle at iteration t, Vi (t) and denotes the velocity 
of the ith particle at iteration t.

This equation shows that the position update is straightforward, with the velocity vector being the key 
component. The velocity vector is defined as follows:

	
Vi (t + 1) = wVi (t) + c1r1 (Pi (t) −xi (t)) + c2r2(G (t) −xi (t))
(3)

In this equation, Xi (t) represents the position of the ith particle at iteration t, and Vi (t) is the velocity of the 
ith particle at the same iteration.

Here, w is the inertia weight, C1 is the cognitive (individual) coefficient, and C2 is the social coefficient. r1 
and r2 are random vectors uniformly distributed in the range [0,1]. denotes the best Pi (t) position found by 
particle i up to iteration t, and G (t) represents the global best position found by the entire swarm up to iteration 
t.53 The flowchart illustrating the Genetic Algorithm is presented in Fig. 2.

Levenberg–marquardt algorithm
The Levenberg–Marquardt (LM) algorithm was first introduced by Kenneth Levenberg54 and later rediscovered 
by Donald Marquardt in 196355. In the early 1960 s, the algorithm was further developed to solve nonlinear 
least squares problems. Such problems typically arise when fitting a parameterized mathematical model to a 
set of data points by minimizing an objective function known as the sum of squared errors between the model 
function and the data.

This algorithm reduces the total squared error between the model’s performance and the given data points 
through a sequence of optimal updates to the model parameters. The LM algorithm effectively combines two 
numerical optimization methods: the gradient descent and the Gauss–Newton algorithm. In the gradient 

 

Fig. 2.  Flowchart of the Particle Swarm Optimization (PSO) algorithm illustrating initialization, velocity and 
position updates, and convergence criteria.

Scientific Reports |          (2026) 16:533 
5
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
www.nature.com/scientificreports/

descent method, the error is minimized by updating the parameters in the direction of the steepest descent. 
In the Gauss–Newton method, the sum of squared errors is minimized by assuming the error function is 
approximately quadratic in a local region, and the minimum of this quadratic approximation is computed.

The Levenberg–Marquardt method behaves more like a gradient descent approach when the parameters 
are far from the optimal value, and more like the Gauss–Newton method when the parameters are close to the 
optimal solution56.

In practice, the LM algorithm calculates the network output, the error vectors, and the Jacobian matrix for 
each training pattern. Then, it computes the weight adjustment ΔW using Eq. (4). After calculating ΔW, the 
algorithm recalculates the error using the updated weights w + ΔW.

If the error decreases, the parameter µ is divided by a constant β, the new weights are retained, and the next 
iteration begins. If the error does not decrease, µ is multiplied by β, ΔW is recalculated with the new µ, and the 
process is repeated57. 

[

]−1

∑

p
p=1jp(w)T jp (w)

	
∆w =

µ I +

∇E (w)
(4)

In this equation, jp (w) represents the Jacobian matrix of the error vector ep (w), evaluated at weight vector w, 

I and denotes the identity matrix. The error vector ep (w) corresponds to the network error for the pth training 
pattern, which is calculated using the following equation:

	
ep (w) = tp −op (w)
(5)

The parameter µ is adjusted at each iteration. If the error decreases, µ is divided by the factor β. Conversely, if the 
error increases, µ is multiplied by β. The flow chart of the Levenberg–Marquardt algorithm (LMA) implemented 
within the Artificial Neural Network (ANN) is illustrated in Fig. 3.

 

Fig. 3.  Flowchart of the Levenberg–Marquardt Algorithm (LMA) applied in the Artificial Neural Network 
(ANN) for optimizing weights and biases.

Scientific Reports |          (2026) 16:533 
6
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
www.nature.com/scientificreports/

 

Number 
of data 
sample

Research title

Crack healing in concrete using various biological techniques58
60

Factors affecting crack healing ability in bacteria-based concrete59
23

Immobilizing bacteria in expanded perlite for the crack self-healing in concrete60
233

Microbial network of the carbonate precipitation process induced by microbial consortia and the potential application to crack healing in concrete61
219

Quantification of chemical and biological calcium carbonate precipitation: performance of self-healing in reinforced mortar containing chemical admixtures62
27

Quantification of crack-healing in novel bacteria-based self-healing concrete63
709

Total number of data samples
1271

Table 1.  Presents the number of data samples collected from each referenced study.

 

Parameter
Mean
Median
Mode
Std Dev
Range
Min
Max

Healing %
55.41
51.15
1000
32.5
1000
0
100

RCW
185.5
120.7
0
214.97
1000
0
1000

Healing Time (day)
33.66
28
20
28.45
94
3
100

B/g
7E+08
170,000
170,000
9.9E+07
2.1E+08
0
2.1E+08

CA/C
101.61
0
0
123.67
267.56
0
267.56

FA/C
188.94
241.92
241.92
68.66
242
0
242

W/C
46.08
50
50
5.77
32.56
32.86
65.26

ICW
365.7
302.91
1000
227.728
950
50
1000

Table 2.  Statistical characteristics of the research Data. (a) statistical summary of healing performance 
parameters. (b) aggregate and bacteria-related parameters. (c) Water-cement ratio and crack parameters.

Note on the role of the Levenberg–Marquardt (LM) algorithm
The Levenberg–Marquardt (LM) algorithm is not a metaheuristic optimization technique but rather a 
deterministic training function commonly used for artificial neural networks (ANNs). In the present study, LM is 
included as a benchmark training approach to compare its performance with the metaheuristic-based models—
ANN–GA and ANN–PSO. The purpose of this inclusion is to evaluate the relative efficiency, convergence 
speed, and predictive accuracy between gradient-based (LM) and population-based (GA, PSO) optimization 
approaches. This comparison provides valuable insights into how different optimization paradigms affect ANN 
training behavior and prediction reliability.

It is important to note that the inclusion of GA, PSO, and LM algorithms in this study was intentional to 
ensure methodological consistency and to compare three distinct optimization strategies—evolutionary (GA), 
swarm intelligence (PSO), and gradient-based (LM). While newer algorithms such as XGBoost, LightGBM, and 
CatBoost offer strong predictive capabilities for structured datasets, the focus of this research was to explore 
the effectiveness of ANN-based hybrid models in capturing the nonlinear and complex behavior of self-healing 
concrete. Therefore, the use of these algorithms provides a balanced and interpretable framework for model 
comparison and evaluation.

Data
To develop and evaluate the models in this study, a dataset was compiled from several reputable previous studies 
focused on crack healing in self-healing concrete. This dataset includes a substantial number of experimental 
cases, which allow the artificial neural network to learn the relationship between crack healing and its influencing 
variables. The studies, along with the number of data points extracted from each, are presented in Table 1, and 
Table 2—divided into three parts: 2a, 2b, and 2c—shows the values of Mean, Median, Mode, Standard Deviation, 
Range, Minimum, and Maximum.

The input variables in the dataset include: initial crack width, water-to-cement ratio, fine aggregate (sand)-to-
cement ratio, coarse aggregate (gravel)-to-cement ratio, number of bacteria per gram, healing duration, healed 
crack width, and healing percentage.

Table 2 presents the following variable definitions:
ICW: Initial Crack Width, W/C: Water-to-Cement Ratio, FA/C: Fine Aggregate-to-Cement Ratio, CA/C: 
Coarse Aggregate-to-Cement Ratio, B/g: Number of Bacteria per Gram, Healing Time (days): Duration of the 
Healing Process (in days), RCW: Residual Crack Width, Healing%: Crack Healing Percentage.

Given that the aim of this study is to predict the crack healing percentage in self-healing concrete, this 
parameter is considered the target output of the predictive models, while the remaining parameters are treated 
as input variables. Accordingly, the dataset used in this research comprises 1,271 samples, each consisting of 
seven input variables and one output variable.

To further explore the relationships among the input variables, a correlation matrix heatmap was generated, 
as shown in Fig. 4.

Scientific Reports |          (2026) 16:533 
7
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 1

| Research title | Number<br>of data<br>sample |
| --- | --- |
| Crack healing in concrete using various biological techniques58 | 60 |
| Factors afefcting crack healing ability in bacteria-based concrete59 | 23 |
| Immobilizing bacteria in expanded perlite for the crack self-healing in concrete60 | 233 |
| Microbial network of the carbonate precipitation process induced by microbial consortia and the potential application to crack healing in concrete61 | 219 |
| Quantification of chemical and biological calcium carbonate precipitation: performance of self-healing in reinforced mortar containing chemical admixtures62 | 27 |
| Quantification of crack-healing in novel bacteria-based self-healing concrete63 | 709 |
| Total number of data samples | 1271 |

### Detected grid for Table 2

| Parameter | Mean | Median | Mode | Std Dev | Range | Min | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Healing % | 55.41 | 51.15 | 1000 | 32.5 | 1000 | 0 | 100 |
| RCW | 185.5 | 120.7 | 0 | 214.97 | 1000 | 0 | 1000 |
| Healing Time (day) | 33.66 | 28 | 20 | 28.45 | 94 | 3 | 100 |
| B/g | 7E+08 | 170,000 | 170,000 | 9.9E+07 | 2.1E+08 | 0 | 2.1E+08 |
| CA/C | 101.61 | 0 | 0 | 123.67 | 267.56 | 0 | 267.56 |
| FA/C | 188.94 | 241.92 | 241.92 | 68.66 | 242 | 0 | 242 |
| W/C | 46.08 | 50 | 50 | 5.77 | 32.56 | 32.86 | 65.26 |
| ICW | 365.7 | 302.91 | 1000 | 227.728 | 950 | 50 | 1000 |

## PDF Page 008

```text
www.nature.com/scientificreports/

 

Fig. 4.  Heatmap showing correlations between input features (ICW, RCW, W/C, FA/C, CA/C, B/g, Healing 
Time).

Data partitioning
The dataset used in this study for predicting crack healing percentage consists of 1,271 experimental samples 
collected from previously published research. All data were randomly divided into three subsets: training, 
validation, and testing datasets.

The training data are used to train the neural network and to adjust the weights and biases of the model. 
In contrast, the validation and testing datasets are not involved in the training process. The validation data are 
presented to the network during training as new data in order to prevent overfitting64. Finally, the testing data are 
used after the training process to evaluate the network’s generalization and prediction capability.

In this study, the data are partitioned into 70% for training, 15% for validation, and 15% for testing across all 
three hybrid models. Due to the wide range of the input parameters, all variables were normalized using Eq. (6).

(

)

(xi −MinX)
(MaxX −MinX) × 2

xiN =

−1
(6)

	

In this equation, xi represents the ith parameter, MinX and MaxX denote the minimum and maximum values 
of that parameter, respectively, and xiN is the normalized value of xi.

In this study, several measures were taken to prevent overfitting: (1) the dataset was randomly divided 
into training, validation, and testing sets (70%, 15%, 15%), (2) the validation set was used during training to 
monitor network performance and prevent overfitting, (3) an early stopping criterion based on the validation 
set performance was applied, and (4) normalization of the input variables ensured stable network learning. 
Collectively, these measures guarantee that the proposed ANN models exhibit good generalization to unseen 
data.

Model performance evaluation metrics
To evaluate the performance of the developed models, five statistical metrics and their corresponding plots 
were extracted and presented. These metrics include: Pearson’s correlation coefficient (R), Mean Squared Error 
(MSE), Root Mean Squared Error (RMSE), Coefficient of Determination (R²), Standard Deviation of errors (σ), 
and Mean Error (µ).

According to The Basic Practice of Statistics by David S. Moore65, the strength of the relationship between 
two variables based on the value of R is classified as follows:

R < 0.3 : No or very weak correlation.

	1.	 0.3 < R < 0.5 : Weak correlation.
	2.	 0.5 < R < 0.7 : Moderate correlation.

R > 0.7 : Strong correlation.

The equations for the aforementioned performance metrics are provided below.

(

) (

)

∑n

−
y
sy

−
x
sx

xi−

yi−

i=1


(7)

	
R =

n −1

In the above equation, n represents the number of samples; xi and yi denote the data points of each sample; x̄ and 
ȳ are the sample means; and sₓ and sγ are the standard deviations of the samples, which are calculated using Eq. 8.

Scientific Reports |          (2026) 16:533 
8
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
www.nature.com/scientificreports/

√

(

)2

1
n −1

∑

sx =

−x


(8)

n
i=1

xi−

	

The above equation calculates the standard deviation for the y values by replacing x with y.

	
MSE = 1

�
n
i=1(yi −�yi)2 
(9)

n

In Eq. 9, n is the number of data points; yi represents the actual experimental values, and ŷi denotes the values 
predicted by the algorithm.

�
1
n

�
n
i=1(yi −�yi)2

(10)

RMSE =

	

In this equation, n is the number of data points; yi represents the actual experimental values, and ŷi denotes the 
values predicted by the algorithm.

R2 = 1 −SSR

SY Y 
(11)

	

In Eq. 11, SSR represents the sum of squared residuals, which is calculated using the following equation53.

∑

	
SSR =

n
i=1(yi −fi)2
(12)

In Eq. 12, SY Y represents the total sum of squares of the variables, which is calculated using the following Eq66. 

(

)2

∑

	
SY Y =

−y


(13)

n
i=1

yi−

In the above equations, ȳ denotes the mean of the experimental values, yi represents the experimental values, and 
fi is the predicted value corresponding to yi.

√

(

)2
(14)

1
n

∑

σ =

−x

n
i=1

xi−

	

In the above equation, n is the population size; xi represents the value of each member of the population; and x̄ 
is the mean of the population.

∑

	
µ = 1

n
i=1 (ti −yi)
(15)

n

In the above equation, ti is the output for the ith data point, and yi is the target value for the ith data point.

In addition to R, MSE, RMSE, ME, and SD, the a20 index was also calculated as an additional performance 
metric. This index evaluates the percentage of predictions that fall within ± 20% of the actual values, providing 
an intuitive measure of predictive reliability. The following equation was used to calculate a20.

	
a20 −index = m20

M

the parameters are defined as follows:

m20​  The number of predictions that fall within ± 20% of the actual values; in other words, the number of sam­
ples for which the absolute difference between the predicted and actual values is less than or equal to 20% of the 
actual value.

M  The total number of samples in the dataset (Training, Validation, or Test).

a20-index  The percentage of predictions within ± 20% of the actual values, indicating the predictive reliability 
of the model.

Model evaluation using K-fold cross-validation
In this research, the k-fold cross-validation technique was utilized to assess the predictive performance of the 
machine learning models. In this method, the entire dataset is partitioned into k subsets of equal size. In each 
round of validation, one subset is designated as the validation set, while the remaining k–1 subsets are used 
for training. This process continues until each subset has served once as the validation set. The model’s final 
performance metrics are then calculated by averaging the results across all folds. This approach mitigates the 
likelihood of overfitting and yields a more dependable estimation of the model’s ability to generalize to unseen 
data67.

Scientific Reports |          (2026) 16:533 
9
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: physical PDF page 009: 5 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 009. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 010

```text
www.nature.com/scientificreports/

 

Fig. 5.  Flowchart of the hybrid Artificial Neural Network and optimization algorithm.

 

Parameters
Genetic algorithm
Particle swarm optimization
Levenberg-marquardt

Data
1271 × 8
1271 × 8
1271 × 8

Number of data points
1271
1271
1271

Number of inputs
7
7
7

Number of outputs
1
1
1

Training percentage
70%
70%
70%

Validation percentage
15%
15%
15%

Testing percentage
15%
15%
15%

Number of training samples
889
889
889

Number of validation samples
191
191
191

Number of testing samples
191
191
191

Multilayer Perceptron structure
[7,18,6,1]
[7,18,6,1]
[7,18,6,1]

Activation Functions
Purelin (first 3 layers), Tansig (output layer)
Purelin (first 3 layers), Tansig (output layer)
Tansig (All layer)

Table 3.  Neural network parameters of the models.

Model structure
In this study, three hybrid algorithm models are proposed. These three algorithms include Artificial Neural 
Network (ANN) combined with Genetic Algorithm (GA), ANN combined with Particle Swarm Optimization 
(PSO), and ANN combined with the Levenberg-Marquardt algorithm. In these models, the ANN is responsible 
for predicting the crack repair percentage, while the mentioned algorithms are responsible for determining and 
optimizing the weights and biases. The overall flowchart of the models developed in this paper is presented 
in Fig. 5. The correct performance and high efficiency of a hybrid model combining a neural network and an 
optimization or metaheuristic algorithm depend on selecting appropriate architectural parameters, functions, 
and constraints for execution, evaluation, and termination of the model. Therefore, to develop these models, 
various parameters and conditions for the neural network were examined, and the optimal values were chosen 
through trial and error based on the performance of the different models. Table 3 presents the parameters used 
in the neural network section of the designed models. Tables 4 and 5, and 6 respectively provide the design 
parameters for the Genetic Algorithm, Particle Swarm Optimization, and Levenberg-Marquardt algorithms.

In Table 3, under the activation function section, for the two hybrid models—ANN combined with Genetic 
Algorithm (ANN-GA) and ANN combined with Particle Swarm Optimization (ANN-PSO)—the purelin 
function was used for the first three layers and the tansig function for the output layer.

Scientific Reports |          (2026) 16:533 
10
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 3

| Parameters | Genetic algorithm | Particle swarm optimization | Levenberg-marquardt |
| --- | --- | --- | --- |
| Data | 1271 × 8 | 1271 × 8 | 1271 × 8 |
| Number of data points | 1271 | 1271 | 1271 |
| Number of inputs | 7 | 7 | 7 |
| Number of outputs | 1 | 1 | 1 |
| Training percentage | 70% | 70% | 70% |
| Validation percentage | 15% | 15% | 15% |
| Testing percentage | 15% | 15% | 15% |
| Number of training samples | 889 | 889 | 889 |
| Number of validation samples | 191 | 191 | 191 |
| Number of testing samples | 191 | 191 | 191 |
| Multilayer Perceptron structure | [7,18,6,1] | [7,18,6,1] | [7,18,6,1] |
| Activation Functions | Purelin (first 3 layers), Tansig (output layer) | Purelin (first 3 layers), Tansig (output layer) | Tansig (All layer) |

## PDF Page 011

```text
www.nature.com/scientificreports/

 

Parameters
Descriptions

Population size
50

Maximum number of generations
700

Selection method
Roulette wheel selection

Elitism rate
15%

Crossover rate
50%

Mutation rate
35%

Cost function
MSE(Ytrnetwork-YtrReal)

Table 4.  Genetic algorithm parameters in the hybrid artificial neural network and genetic algorithm Model.

 

Parameters
Descriptions

Swarm size
200

Maximum iterations
150

C1 (cognitive component)
2

C2 (social component)
4

Cost function
MSE(Ytrnetwork-YtrReal)

Table 5.  Particle swarm optimization parameters.

 

Parameter translation
Description

µ (damping factor)
0.001

Performance function
MSE

µ decrease factor
0.1

µ increase factor
10

Performance goal
0

Maximum number of training iterations
500

Table 6.  Levenberg-marquardt algorithm parameters.

Although nonlinear activation functions such as tansig are typically used in hidden layers of neural 
networks, in this study, using purelin in the first three layers significantly improved the model’s performance. 
This improvement is likely attributed to the nature of the dataset and the optimization capability of GA and 
PSO algorithms, which effectively tuned the weights and biases for this particular architecture. A similar use of 
purelin in the early layers has been reported by Khosravi and Bahram (2025) in their study on predicting the 
compressive strength of geopolymer concrete15.

Proposed explanation
Population size (50): Number of candidate solutions in each generation.

Maximum number of generations (700): The maximum iterations the GA runs.
Selection method (Roulette Wheel Selection): Method used to select parents for the next generation based 
on fitness.

Elitism rate (15%): Fraction of best individuals directly passed to the next generation.
Crossover rate (50%): Probability of combining two parents to generate offspring.
Mutation rate (35%): Probability of randomly altering genes in offspring to maintain diversity.
Cost function (MSE): Measures the performance of candidate solutions by comparing predicted vs. actual 
outputs.

The Particle Swarm Optimization (PSO) algorithm was implemented with a swarm size of 200 particles and 
a maximum of 150 iterations. The cognitive and social components were set as C1 = 2 and C2 = 4, respectively. 
The cost function minimized during training was the mean squared error (MSE) between the predicted and 
actual outputs of the training dataset. These parameter settings were selected empirically to ensure efficient 
convergence and accurate prediction performance.

The Levenberg–Marquardt (LM) algorithm was configured with a damping factor (µ) of 0.001, a performance 
function based on mean squared error (MSE), a µ decrease factor of 0.1, and a µ increase factor of 10. The 
performance goal was set to 0, with a maximum of 500 training iterations. These parameters were chosen to 
optimize the convergence rate of the algorithm while maintaining high prediction accuracy for the neural 
network.

Scientific Reports |          (2026) 16:533 
11
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 4

| Parameters | Descriptions |
| --- | --- |
| Population size | 50 |
| Maximum number of generations | 700 |
| Selection method | Roulette wheel selection |
| Elitism rate | 15% |
| Crossover rate | 50% |
| Mutation rate | 35% |
| Cost function | MSE(Ytr -Ytr )<br>network Real |

### Detected grid for Table 5

| Parameters | Descriptions |
| --- | --- |
| Swarm size | 200 |
| Maximum iterations | 150 |
| C1 (cognitive component) | 2 |
| C2 (social component) | 4 |
| Cost function | MSE(Ytr -Ytr )<br>network Real |

### Detected grid for Table 6

| Parameter translation | Description |
| --- | --- |
| µ (damping factor) | 0.001 |
| Performance function | MSE |
| µ decrease factor | 0.1 |
| µ increase factor | 10 |
| Performance goal | 0 |
| Maximum number of training iterations | 500 |

## PDF Page 012

```text
www.nature.com/scientificreports/

Results and discussion
The overall results of the models, along with the findings of Zhuang et al. (the reference study), are presented in 
Table 7.

The results of the Artificial Neural Network–Genetic Algorithm (ANN-GA) hybrid model show that, for the 
training dataset, the correlation coefficient indicates a strong relationship, as referenced in the Statistics Essentials 
Workbook49. The coefficient of determination (R²) for the output data is0.81446, indicating a moderate ability 
of the model to estimate the data. For the testing dataset, which is the most critical for model evaluation, the 
correlation coefficient is 0.8940, showing a strong correlation between the model outputs and the experimental 
results. In addition, the mean squared error (MSE), root mean square error (RMSE), mean error (ME), and 
standard deviation (SD) are all close to zero, indicating low prediction error. The coefficient of determination 
for the testing data is 0.78449, again reflecting a moderate relationship between the model’s output and the 
experimental data.

For the Artificial Neural Network–Particle Swarm Optimization (ANN-PSO) model, the correlation 
coefficient (R) for the training dataset is 0.9419, demonstrating a strong relationship between the model output 
and the target (experimental) data. The MSE is 0.0467, and the RMSE is 0.2161, both of which are near zero. 
The coefficient of determination (R²) is 0.88626, showing a strong correlation. For the testing dataset, the model 
achieved a correlation coefficient of 0.9361and an R² value of 0.87483, indicating a strong relationship between 
the model output and target values and high efficiency in predicting new data. Furthermore, the MSE of 0.0505 
and RMSE of 0.2248 highlight the model’s low error.

In addition to R², MSE, RMSE, ME, and SD, the a20 index was also calculated to assess the reliability of 
predictions within ± 20% of the true values. As observed, the ANN-LM model achieves very high a20 values 
(Training: 98.43%, Validation: 97.38%, Test: 97.91%), indicating excellent predictive accuracy. The ANN-GA 
and ANN-PSO models show lower a20 percentages, reflecting the high sensitivity of this index to predictions 
slightly outside the ± 20% range. Overall, while the LM algorithm provides more precise and stable convergence, 
GA and PSO still demonstrate reasonable predictive performance.

In the Artificial Neural Network–Levenberg-Marquardt (ANN-LM) hybrid model, both the correlation 
coefficient and the coefficient of determination for the training data are 0.99998, which is very close to 1, 
indicating an extremely strong relationship between the model output and the target values. For the testing data, 
the correlation coefficient is 0.99987, and the coefficient of determination is 0.9997, clearly showing the model’s 
high capability in predicting outcomes for new data.

The obtained results are also noteworthy when compared with recent studies on predicting self-healing 
concrete behavior. For instance, in the study by Jakubowski and Tomczak12. the primary focus was on 
developing a deep learning–based dataset to assess crack width and self-healing progress, without performing 
a comprehensive evaluation of model performance using various statistical indicators. Similarly, Ravikar et 
al.68 employed several machine learning regression methods (Random Forests, Extra Trees, Elastic Net) and 
mainly evaluated them based on cross-validation scores. While these approaches showed reasonable predictive 
accuracy, their assessment relied on a relatively limited set of performance metrics. In contrast, the hybrid ANN-
based models proposed in the present study (ANN-GA, ANN-PSO, ANN-LM) were evaluated using a broader 

 

Parameter
Reference study
ANN + GA
ANN + PSO
ANN + LM

Rtrain
0.604
0.9060
0.9419
0.99998

Rvalidation
-
0.9143
0.9261
0.99992

Rtest
0.617
0.8940
0.9361
0.99987

MSEtrain
0.072
0.0762
0.467
0.000017584

MSEvalidation
-
0.0683
0.0578
0.00006233

MSEtest
0.074
0.0870
0.0505
0.00010611

RMSEtrain
-
0.2760
0.2161
0.0041933

RMSEvalidation
-
0.2613
0.2403
0.007895

RMSEtest
-
0.2949
0.2248
0.010301

Standard deviation(σ)train
-
0.2731
0.2162
0.0041953

Standard deviation(σ)validation
-
0.2607
02408
0.007817

Standard deviation(σ)test
-
0.2867
0.2246
0.010328

µtrain
-
0.0405
0.0030
0.0000507

µvalidation
-
0.0722
0.0181
0.00061504

µtest
-
0.0722
0.0181
0.000085979

R2

train
-
0.81446
0.88626
0.9999

R2

validation
-
0.83095
0.85696
0.9998

R2

test
-
0.78449
0.87483
0.9997

a20-index train
-
0.2663
0.4135
0.9843

a20-index validation
-
0.2789
0.3632
0.9738

a20-index Test
-
0.2932
0.4293
0.9791

Table 7.  Model results, metric ANN + GA, ANN + PSO, ANN + LM.

Scientific Reports |          (2026) 16:533 
12
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 7

| Parameter | Reference study | ANN + GA | ANN + PSO | ANN + LM |
| --- | --- | --- | --- | --- |
| R<br>train | 0.604 | 0.9060 | 0.9419 | 0.99998 |
| R<br>validation | - | 0.9143 | 0.9261 | 0.99992 |
| R<br>test | 0.617 | 0.8940 | 0.9361 | 0.99987 |
| MSE<br>train | 0.072 | 0.0762 | 0.467 | 0.000017584 |
| MSE<br>validation | - | 0.0683 | 0.0578 | 0.00006233 |
| MSE<br>test | 0.074 | 0.0870 | 0.0505 | 0.00010611 |
| RMSE<br>train | - | 0.2760 | 0.2161 | 0.0041933 |
| RMSE<br>validation | - | 0.2613 | 0.2403 | 0.007895 |
| RMSE<br>test | - | 0.2949 | 0.2248 | 0.010301 |
| Standard deviation(σ)<br>train | - | 0.2731 | 0.2162 | 0.0041953 |
| Standard deviation(σ)<br>validation | - | 0.2607 | 02408 | 0.007817 |
| Standard deviation(σ)<br>test | - | 0.2867 | 0.2246 | 0.010328 |
| µ<br>train | - | 0.0405 | 0.0030 | 0.0000507 |
| µ<br>validation | - | 0.0722 | 0.0181 | 0.00061504 |
| µ<br>test | - | 0.0722 | 0.0181 | 0.000085979 |
| R2<br>train | - | 0.81446 | 0.88626 | 0.9999 |
| R2<br>validation | - | 0.83095 | 0.85696 | 0.9998 |
| R2<br>test | - | 0.78449 | 0.87483 | 0.9997 |
| a20-index<br>train | - | 0.2663 | 0.4135 | 0.9843 |
| a20-index<br>validation | - | 0.2789 | 0.3632 | 0.9738 |
| a20-index<br>Test | - | 0.2932 | 0.4293 | 0.9791 |

## PDF Page 013

```text
www.nature.com/scientificreports/

 

Fold
MSE
RMSE
R

1
0.102600
0.320300
0.883400

2
0.129600
0.360000
0.878400

3
0.180500
0.424800
0.772500

4
0.146500
0.382800
0.797000

5
0.139500
0.373500
0.809200

6
0.108000
0.328600
0.888800

7
0.152700
0.390700
0.803500

8
0.105500
0.324900
0.871300

9
0.099300
0.315100
0.882800

10
0.092200
0.303700
0.883100

Average
0.125600
0.352400
0.847000

Table 8.  10-fold cross-validation results using the genetic algorithm (GA) optimization method.

 

Fold
MSE
RMSE
R

1
0.167667
0.409472
0.860000

2
0.188334
0.433974
0.832800

3
0.122788
0.350412
0.826400

4
0.091286
0.302136
0.897400

5
0.201956
0.449395
0.819400

6
0.228115
0.477614
0.811500

7
0.191940
0.438110
0.832100

8
0.050494
0.224708
0.946200

9
0.257994
0.507931
0.764700

10
0.219408
0.468410
0.813700

Average
0.171998
0.406216
0.840400

Table 9.  10-fold cross-validation results using the particle swarm optimization (PSO) method.

 

Fold
MSE
RMSE
R

1
0.000004
0.001975
1.000000

2
0.000000
0.000374
1.000000

3
0.000001
0.000929
1.000000

4
0.000012
0.003401
1.000000

5
0.000004
0.002001
1.000000

6
0.000018
0.004277
1.000000

7
0.031439
0.177309
0.959600

8
0.000001
0.000999
1.000000

9
0.000022
0.004734
1.000000

10
0.000003
0.001692
1.000000

Average
0.003150
0.019769
0.996000

Table 10.  10-fold cross-validation results using the Levenberg–Marquardt (LM) optimization method.

set of statistical indicators, including R², MSE, RMSE, ME, SD, and the a20-index, enabling a more thorough 
analysis and greater confidence in the stability and reliability of the predictions.

In continuation, to provide a detailed evaluation of the model performance, the results obtained from 10-fold 
cross-validation for each optimization method (GA, PSO, and LM) are presented in Tables 8, 9 and 10. These 
tables report the Mean Squared Error (MSE), Root Mean Squared Error (RMSE), and the correlation coefficient 
(R) for each fold, along with the average values across all folds. This breakdown enables a clear comparison of the 
model’s robustness and generalization ability under different optimization algorithms.

As observed in Tables 8, 9 and 10, the performance of the models varied significantly depending on the 
optimization algorithm used. The GA and PSO methods yielded reasonably good results, with average R values 
of 0.8470 and 0.8404, respectively. However, the LM algorithm significantly outperformed both, achieving a 
near-perfect average R value of 0.9960 and extremely low error metrics (MSE and RMSE). These results suggest 

Scientific Reports |          (2026) 16:533 
13
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 8

| Fold | MSE | RMSE | R |
| --- | --- | --- | --- |
| 1 | 0.102600 | 0.320300 | 0.883400 |
| 2 | 0.129600 | 0.360000 | 0.878400 |
| 3 | 0.180500 | 0.424800 | 0.772500 |
| 4 | 0.146500 | 0.382800 | 0.797000 |
| 5 | 0.139500 | 0.373500 | 0.809200 |
| 6 | 0.108000 | 0.328600 | 0.888800 |
| 7 | 0.152700 | 0.390700 | 0.803500 |
| 8 | 0.105500 | 0.324900 | 0.871300 |
| 9 | 0.099300 | 0.315100 | 0.882800 |
| 10 | 0.092200 | 0.303700 | 0.883100 |
| Average | 0.125600 | 0.352400 | 0.847000 |

### Detected grid for Table 9

| Fold | MSE | RMSE | R |
| --- | --- | --- | --- |
| 1 | 0.167667 | 0.409472 | 0.860000 |
| 2 | 0.188334 | 0.433974 | 0.832800 |
| 3 | 0.122788 | 0.350412 | 0.826400 |
| 4 | 0.091286 | 0.302136 | 0.897400 |
| 5 | 0.201956 | 0.449395 | 0.819400 |
| 6 | 0.228115 | 0.477614 | 0.811500 |
| 7 | 0.191940 | 0.438110 | 0.832100 |
| 8 | 0.050494 | 0.224708 | 0.946200 |
| 9 | 0.257994 | 0.507931 | 0.764700 |
| 10 | 0.219408 | 0.468410 | 0.813700 |
| Average | 0.171998 | 0.406216 | 0.840400 |

### Detected grid for Table 10

| Fold | MSE | RMSE | R |
| --- | --- | --- | --- |
| 1 | 0.000004 | 0.001975 | 1.000000 |
| 2 | 0.000000 | 0.000374 | 1.000000 |
| 3 | 0.000001 | 0.000929 | 1.000000 |
| 4 | 0.000012 | 0.003401 | 1.000000 |
| 5 | 0.000004 | 0.002001 | 1.000000 |
| 6 | 0.000018 | 0.004277 | 1.000000 |
| 7 | 0.031439 | 0.177309 | 0.959600 |
| 8 | 0.000001 | 0.000999 | 1.000000 |
| 9 | 0.000022 | 0.004734 | 1.000000 |
| 10 | 0.000003 | 0.001692 | 1.000000 |
| Average | 0.003150 | 0.019769 | 0.996000 |

## PDF Page 014

```text
www.nature.com/scientificreports/

 

Fig. 6.  Performance of the Artificial Neural Network combined with the Genetic Algorithm (ANN-GA) on the 
testing dataset. (a) Fitting of predicted vs. observed crack healing percentages, (b) Correlation coefficient (R) 
indicating model accuracy, (c) Mean Squared Error (MSE) and Root Mean Squared Error (RMSE), (d) Mean 
(µ) and Standard Deviation (σ) of the prediction errors. The dataset consists of 1,271 samples with 7 input 
features and 1 output (Healing%), collected under controlled experimental conditions.

 

Fig. 7.  Performance of the Artificial Neural Network combined with Particle Swarm Optimization (ANN-
PSO) on the testing dataset. (a) Fitting of predicted vs. observed crack healing percentages, (b) Correlation 
coefficient (R), (c) MSE and RMSE, (d) Mean (µ) and Standard Deviation (σ) of prediction errors.

that LM offers superior generalization and precision in this particular modeling task, making it a more effective 
choice for training neural networks in this context.

Figures 6, 7 and 8 illustrate the performance of the hybrid models on the testing dataset. Specifically, Fig. 6 
presents the results for the Artificial Neural Network combined with the Genetic Algorithm (ANN-GA), Fig. 7 
for the ANN combined with Particle Swarm Optimization (ANN-PSO), and Fig. 8 for the ANN combined with 
the Levenberg-Marquardt algorithm (ANN-LM). Each figure shows: (a) fitting of predicted versus observed 
crack healing percentages, (b) correlation coefficient (R) indicating model accuracy, (c) Mean Squared Error 
(MSE) and Root Mean Squared Error (RMSE), and (d) Mean (µ) and Standard Deviation (σ) of the prediction 
errors. These figures provide a clear comparison of model performance on the testing dataset.

Scientific Reports |          (2026) 16:533 
14
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 015

```text
www.nature.com/scientificreports/

 

Fig. 8.  Performance of the Artificial Neural Network combined with the Levenberg-Marquardt algorithm 
(ANN-LM) on the testing dataset. (a) Fitting of predicted vs. observed crack healing percentages, (b) 
Correlation coefficient (R), (c) MSE and RMSE, (d) Mean (µ) and Standard Deviation (σ) of prediction errors.

 

Fig. 9.  Sensitivity analysis of input features on the predicted crack healing percentage using the ANN-LM 
model.

Sensitivity analysis of input features
To investigate the influence of input variables on the performance of the neural network model, a sensitivity 
analysis was conducted based on the optimal ANN model trained using the Levenberg–Marquardt (LM) 
algorithm, which yielded the best performance. In this analysis, small perturbations were individually applied 
to each input parameter to evaluate how sensitive the model’s output is to changes in that specific input. The 
input variables include initial crack width (ICW), water-to-cement ratio (W/C), fine aggregate-to-cement ratio 
(FA/C), coarse aggregate-to-cement ratio (CA/C), bacteria count per gram (B/g), and healing time (days). The 
results of this sensitivity analysis are illustrated in Fig. 9.

Based on the sensitivity analysis results (Fig. 9), the water-to-cement ratio (W/C) has the greatest influence 
on the predicted crack healing percentage. This is likely due to its impact on environmental moisture retention, 
bacterial viability, and the precipitation process of healing agents, all of which are critical for the self-healing 
mechanism. Following W/C, the coarse aggregate to cement ratio (CA/C) and healing time showed the next 
highest sensitivities; CA/C affects the concrete’s porosity and crack propagation paths, while healing time 
determines the duration available for bacterial activity and mineral deposition. Additionally, initial crack 
width (ICW) and bacterial concentration (B/g) demonstrated a moderate influence, reflecting their role in the 
accessibility of healing agents and the extent of crack filling. These findings highlight that a combination of 

Scientific Reports |          (2026) 16:533 
15
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 016

```text
www.nature.com/scientificreports/

 

Fig. 10.  Taylor diagram illustrating the correlation, RMSE, and standard deviation of ANN models optimized 
with LM, PSO, and GA algorithms. The LM-based ANN shows the closest agreement with the observed data.

 

Fig. 11.  SHAP summary plot showing the contribution of input features to the ANN model predictions. 
Positive values indicate features that increase the predicted output, while negative values indicate features that 
decrease it.

physical, biological, and temporal input features significantly governs the crack healing performance, which can 
be effectively utilized for optimizing the mix design of self-healing concrete.

In Fig. 10, the Taylor diagram illustrates the performance of different prediction models. As shown, the 
ANN model optimized with the LM algorithm exhibits the best performance, with a correlation coefficient 
of R = 0.99987, RMSE of 0.0103, and standard deviation σ =0.01033, indicating the closest agreement with 
the observed data. The ANN model optimized with PSO also shows acceptable performance (R = 0.9361, 
RMSE = 0.2248, σ =0.2246), but its accuracy is lower than that of the LM-based model. In contrast, the ANN 
model optimized with GA performs the worst among the three, with a lower correlation (R = 0.8940) and 
higher errors (RMSE=0.2949, σ =0.2867). These results indicate that the LM algorithm is the most suitable for 
optimizing the ANN in this study.

SHAP (SHapley Additive exPlanations) values were calculated to evaluate the contribution of each input 
feature to the predictions of the ANN model. Figure 11 presents the SHAP summary plot, which highlights the 
most influential features and their impact on the output. Positive SHAP values indicate features that increase the 
predicted value, while negative values indicate features that decrease it. This analysis provides insight into the 
internal behavior of the model and helps identify which features are driving its predictions.

To visually examine the distribution of input variables, Kernel Density Estimate (KDE) plots were generated 
for each variable (Fig. 12). These plots help to graphically observe the spread, skewness, and differences among 
variables.

Scientific Reports |          (2026) 16:533 
16
| https://doi.org/10.1038/s41598-025-30158-3
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 017

```text
www.nature.com/scientificreports/

 

Fig. 12.  KDE plots of the input variables, illustrating their distribution, spread, and skewness.

 

Feature
KS pValue
KL Divergence

ICW
7.459e-23
0.21932

RCW
2.839e-42
0.29035

W/C
1.8507e-121
1.4523

FA/C
2.6897e-143
1.3475

CA/C
2.6618e-170
1.4051

B/g
4.228e-184
1.3654

Healing Time day
5.8113e-55
0.53734

Table 11.  KS test p-values and KL divergence of input variables, assessing their deviation from normality and 
informativeness for modeling.

As shown in the KDE plots (Fig. 12), variables such as W/C, FA/C, CA/C, and B/g exhibit skewed and wide 
distributions, while ICW and RCW show relatively symmetric and near-normal distributions. These differences 
are consistent with the results in Table 11 (KS Test and KL Divergence), providing a statistical justification for 
the selection of these variables.

To examine the distribution of input variables and justify their selection, KS Test and KL Divergence were 
performed for each variable. Table 11 presents the results of these tests. This analysis helps to understand which 
variables deviate from normality and provide informative contributions to the model.

As shown in Table 11, all input variables significantly deviate from a normal distribution (very small p-values). 
Variables W/C, FA/C, CA/C, and B/g exhibit the largest deviations from normality (higher KL Divergence), 
while ICW and RCW are relatively closer to normal. These results indicate that all input variables provide diverse 
and informative features, justifying their inclusion in the modeling process.

To evaluate feature importance in a dataset comprising 1,271 samples and 7 features, three different feature 
selection methods were applied: Forward Sequential Feature Selection (FSFS), ReliefF, and Permutation 
Importance. In FSFS, features were added sequentially to optimize the model criterion, resulting in the selection 
of features 1, 2, 5, and 7 as the most influential.

The ReliefF ranking, which assesses feature sensitivity to data variations, indicated that features 2, 1, and 7 
are the most important. Similarly, the Permutation Importance analysis, which measures the decrease in model 
performance when feature values are permuted, also identified features 2, 1, and 7 as the most significant. The 
results of these feature selection methods are illustrated in Fig. 13.

As shown in Fig. 13, all three feature selection methods identified largely overlapping key features. FSFS 
selected four features stepwise, whereas ReliefF and Permutation Importance provided a ranked list of feature 
importance. The general agreement among the methods indicates the reliability of these features for modeling 
purposes and suggests that focusing on them could reduce dimensionality and potentially improve model 
performance.

To ensure that the most influential predictors are considered, a feature selection analysis was performed using 
Forward Sequential Feature Selection, ReliefF, and Permutation Importance. These approaches are consistent 

Scientific Reports |          (2026) 16:533 
17
| https://doi.org/10.1038/s41598-025-30158-3
```

### Detected grid for Table 11

| Feature | KS pValue | KL Divergence |
| --- | --- | --- |
| ICW | 7.459e-23 | 0.21932 |
| RCW | 2.839e-42 | 0.29035 |
| W/C | 1.8507e-121 | 1.4523 |
| FA/C | 2.6897e-143 | 1.3475 |
| CA/C | 2.6618e-170 | 1.4051 |
| B/g | 4.228e-184 | 1.3654 |
| Healing Time day | 5.8113e-55 | 0.53734 |

## PDF Page 018

```text
www.nature.com/scientificreports/

 

Fig. 13.  Comparison of feature importance using three feature selection methods: Forward Sequential Feature 
Selection, ReliefF, and Permutation Importance. FSFS selected features 1, 2, 5, and 7, while both ReliefF and 
Permutation Importance consistently highlight features 2, 1, and 7 as the most important.

with previous studies on concrete and soil behavior69–73, which highlight the importance of selecting key input 
variables for accurate predictive modeling.

Conclusion
In this study, several subsets of artificial intelligence—namely Artificial Neural Networks (ANN), Genetic 
Algorithm (GA), Particle Swarm Optimization (PSO), and the Levenberg–Marquardt (LM) algorithm—were 
employed to predict the crack healing percentage in self-healing concrete. Three hybrid models were developed: 
ANN-GA, ANN-PSO, and ANN-LM, and their results were analyzed and compared with each other and with 
a reference study.

The results indicate that the correlation coefficients for both training and testing datasets improved 
significantly compared to the reference study:

In the ANN-GA model, the correlation improved by 50% (training) and 45% (testing).
In the ANN-PSO model, the improvement was 56% and 52%, respectively.
In the ANN-LM model, the improvements were 65% and 62%, respectively.
The outputs derived from these models demonstrate that they are highly capable and reliable tools for 
assessing the crack healing potential in self-healing concrete, offering a time- and cost-efficient alternative to 
traditional experimental approaches.

Among the three, the ANN-LM model exhibited the highest performance and efficiency, which can be 
attributed to the dual-optimization nature of the Levenberg–Marquardt algorithm. On the other hand, the 
ANN-GA and ANN-PSO models, which rely on minimizing the mean squared error as a cost function, yielded 
relatively lower correlation and determination coefficients.

The novelty of this study lies in integrating hybrid ANN-based models with metaheuristic and advanced 
optimization techniques specifically for predicting the healing capacity of self-healing concrete, a field where 
such applications remain limited. The practical implication is that the proposed models can serve as reliable 
and cost-effective tools for predicting healing efficiency, thereby reducing the dependence on laborious and 
time-consuming experimental procedures. For future research, extending the dataset, incorporating additional 
input features, and comparing the proposed models with more advanced machine learning algorithms (e.g., 
XGBoost, LightGBM, or SHAP-based interpretability analyses) would further enhance both the accuracy and 
interpretability of the results.

Like any machine learning-based approach, the proposed ANN models have inherent limitations. Their 
performance is sensitive to the distribution and quality of input data; significant deviations from the training 
data distribution may affect prediction accuracy. Although measures such as data normalization, random 
division into training, validation, and testing sets, and early stopping were applied to enhance generalizability, 
the model’s ability to predict unseen data is inherently constrained by the range and diversity of the training 
dataset. Therefore, caution should be exercised when applying the models to data with substantially different 
features or extreme parameter values. Future research may focus on expanding the dataset, including additional 
environmental and material conditions, to further improve model robustness and generalizability. The proposed 
models can be potentially applied in the design and optimization of self-healing concrete mixtures for real-world 
construction projects, providing an efficient tool for predicting crack healing performance. Future research 
could extend these models with larger datasets, incorporate additional environmental and material parameters, 
and explore real-time monitoring of self-healing mechanisms to further enhance model accuracy and practical 
applicability.

Data availability
The datasets can be provided upon kind request of the editor.

Received: 27 August 2025; Accepted: 21 November 2025

Scientific Reports |          (2026) 16:533 
18
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 019

```text
www.nature.com/scientificreports/

References
	 1.	 Neville, A. M. & Brooks, J. J. Concrete Technology (Longman Scientific & Technical, 1987).
	 2.	 Gagg, C. R. Cement and concrete as an engineering material: an historic appraisal and case study analysis. Eng. Fail. Anal. 40, 

114–140 (2014).
	 3.	 Van Tittelboom, K. et al. Comparison of different approaches for self-healing concrete in a large-scale lab test. Constr. Build. Mater. 

107, 125–137 (2016).
	 4.	 Souradeep, G. & Kua, H. W. Encapsulation technology and techniques in self-healing concrete. J. Mater. Civ. Eng. 28 (12), 04016165 

(2016).
	 5.	 Yang, Z., Hollar, J., He, X. & Shi, X. Laboratory assessment of a self-healing cementitious composite. Transp. Res. Rec. 2142 (1), 

9–17 (2010).
	 6.	 Muhammad, N. Z., Keyvanfar, A., Abd. Majid, M. Z., Shafaghat, A. & Mirza, J. Waterproof performance of concrete: A critical 

review on implemented approaches. Constr. Build. Mater. 101, 80–90 (2015).
	 7.	 Muhammad, N. Z. et al. Tests and methods of evaluating the self-healing efficiency of concrete: A review. Constr. Build. Mater. 112, 

1123–1132 (2016).
	 8.	 Aldea, C. M., Shah, S. & Karr, A. Permeability of cracked concrete. Mater. Struct. 32 (5), 370–376 (1999).
	 9.	 Sidiq, A., Gravina, R. & Giustozzi, F. Is concrete healing really efficient? A review. Constr. Build. Mater. 205, 257–273 (2019).
	10.	 D Jackson, M. et al. Mechanical resilience and cementitious processes in imperial Roman architectural mortar. Proc. Natl. Acad. 

Sci. USA. 111 (52), 18484–18489 (2014).
	11.	 Jakubowski, J. & Tomczak, K. Deep learning metasensor for crack width assessment and self healing evaluation in concrete. Constr. 

Build. Mater. 422, 135768. https://doi.org/10.1016/j.conbuildmat.2024.135768 (2024).
	12.	 Jakubowski, J. & Tomczak, K. Dataset for developing deep learning models to assess crack width and self healing progress in 

concrete. Sci. Data. 12, 165. https://doi.org/10.1038/s41597-025-04485-z (2025).
	13.	 Jakubowski, J. & Tomczak, K. AI driven monitoring of concrete crack widths: a dataset for training deep learning models. Mater. 

Res. Data Civil Eng. (2025).
	14.	 Ravikar, A., Joshi, D., Menon, R. & Wadhwa, L. Machine learning based prediction of self healing smart concrete properties. Conf. 

– ICSTCE. 89, 04033. E3S Web. https://doi.org/10.1051/e3sconf/202455904033 (2024). 
	15.	 Khosravi, H. & Bahram, M. Prediction of geopolymer concrete compressive strength using artificial neural network and genetic 

algorithm. Results Eng. 20, 105537. https://doi.org/10.1016/j.rineng.2025.105537 (2025).
	16.	 Ahmad, F., Mat-Isa, N. A., Hussain, Z., Boudville, R. & Osman, M. K. Genetic algorithm–artificial neural network (GA–ANN) 

hybrid intelligence for cancer diagnosis. In: Proc. 2010 2nd Int. Conf. Comput. Intell. Commun. Syst. Netw., IEEE (2010).
	17.	 Asteris, P. G. & Mokos, V. G. Concrete compressive strength using artificial neural networks. Neural Comput. Appl. 32, 11807–

11826 (2020).
	18.	 Asteris, P. G., Skentou, A. D., Bardhan, A., Samui, P. & Lourenço, P. B. Soft computing techniques for the prediction of concrete 

compressive strength using Non-Destructive tests. Constr. Build. Mater. 303, 124450 (2021).
	19.	 Althoey, F. et al. Machine learning based computational approach for crack width detection of self-healing concrete. Case Stud. 

Constr. Mater. 17, e01610 (2022).
	20.	 Anbarlouie, M., Mahdikhani, M. & Maleki, A. The contribution of encapsulated polyurethane adhesive in improving the static 

torsional resistances of self-healing concrete beam comparing bonded FRP technique. Constr. Build. Mater. 191, 904–911 (2018).
	21.	 Van Mullem, T. et al. Addressing the need for standardization of test methods for self-healing concrete: an inter-laboratory study 

on concrete with macrocapsules. Sci. Technol. Adv. Mater. 21, 661–682 (2020).
	22.	 Pan, X., Gencturk, B., Aryan, H. & Zhuang, B. Self-healing performance of reinforced concrete beams using engineered aggregates. 

Eng. Struct. 295, 116829 (2023).
	23.	 Dai, Z., Tsangouri, E., Van Tittelboom, K., Zhu, X. & Gilabert, F. A. Understanding fracture mechanisms via validated virtual tests 

of encapsulation-based self-healing concrete beams. Mater. Des. 213, 110299 (2022).
	24.	 Salem, G. G., Galishnikova, V. V., Elroba, S. M., Vatin, N. I. & Kharun, M. Finite element analysis of self-healing concrete beams 

using bacteria. Mater 15, 7506 (2022).
	25.	 Prayuda, H. Repairing of flexural cracks on reinforced self-healing concrete beam using Bacillus subtillis bacteria. Int. J. Integr. Eng. 

12, 300–309 (2020).
	26.	 Medeiros, J. M. & Di Sarno, L. Cracking methods for testing of self-healing concrete: an experimental approach. Buildings 14, 1744 

(2024).
	27.	 Uddin, M. N., Tafsirojjaman, T., Shanmugasundaram, N., Praveenkumar, S. & Li, L. Z. Smart self-healing bacterial concrete for 

sustainable goal. Innov. Infrastruct. Solut. 8, 46 (2023).
	28.	 Inqiad, W. B. et al. Comparative analysis of various machine learning algorithms to predict 28-day compressive strength of Self-

compacting concrete. Heliyon 9 (11), e28310 (2023).
	29.	 Inqiad, W. B., Siddique, M. S., Ali, M. & Najeh, T. Predicting 28-day compressive strength of fibre-reinforced self-compacting 

concrete (FR-SCC) using MEP and GEP. Sci. Rep. 14 (1), 17293 (2024).
	30.	 Qi, Q., Yue, X., Duo, X., Xu, Z. & Li, Z. Spatial prediction of soil organic carbon in coal mining subsidence areas based on RBF 

neural network. Int. J. Coal Sci. Technol. 10 (1), 30 (2023).
	31.	 Yang, X. et al. Coal burst spatio-temporal prediction method based on bidirectional long short-term memory network. Int. J. Coal 

Sci. Technol. 12 (1), 11 (2025).
	32.	 Inqiad, W. B. et al. Soft computing models for prediction of bentonite plastic concrete strength. Sci. Rep. 14 (1), 18145 (2024).
	33.	 Abbod, M. F., Catto, J. W., Linkens, D. A. & Hamdy, F. C. Application of artificial intelligence to the management of urological 

cancer. J. Urol. 178 (4), 1150–1156 (2007).
	34.	 Yang, L. et al. Three-dimensional concrete printing technology from a rheology perspective: a review. Adv. Cem. Res. 36 (12), 

567–586 (2024).
	35.	 Wang, J., Wu, Z., Han, J., Wang, G. & Lv, S. Experimental study on axial load-bearing capacity of grout-lifted compressible concrete-

filled steel tube composite column. Tunn. Undergr. Space Technol. 165, 106864 (2025).
	36.	 Zhang, W. et al. Experimental and numerical study on the torsional behavior of rectangular hollow reinforced concrete columns 

strengthened By CFRP. 70, 107690. Elsevier. (2024).
	37.	 Ren, Q. Q. et al. Dynamic evolution mechanism of the fracturing fracture system—Enlightenments from hydraulic fracturing 

physical experiments and finite element numerical simulation. Pet. Sci. 21 (6), 3839–3866 (2024).
	38.	 Zheng, Y. & Baudet, B. A. Pore structure response of reconstituted Kaolin and illite-smectite mixed-layer rich clay to 1D 

compression. Appl. Clay Sci. 276, 107892 (2025).
	39.	 Zheng, Y., Zhu, T., Chen, J., Shan, K. & Li, J. Relationship between pore-size distribution and 1d compressibility of different 

reconstituted clays based on fractal theory. Fractal Fract. 9 (4), 235 (2025).
	40.	 Yao, Y. et al. Seismic performance of steel-PEC spliced frame beam. J. Constr. Steel Res. 197, 107456 (2022).
	41.	 Huang, H., Guo, M., Zhang, W. & Huang, M. Seismic behavior of strengthened RC columns under combined loadings. J. Bridge 

Eng. 27 (6), 05022005 (2022).

Scientific Reports |          (2026) 16:533 
19
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 020

```text
www.nature.com/scientificreports/

	42.	 Yao, Y., Zhou, L., Huang, H., Chen, Z. & Ye, Y. Cyclic performance of novel composite beam-to-column connections with reduced 

beam section fuse elements. InStructures 50, 842–858. Elsevier. (2023).
	43.	 Dawson, C. W. & Wilby, R. An artificial neural network approach to rainfall–runoff modelling. Hydrol. Sci. J. 43 (1), 47–66 (1998).
	44.	 Siddique, N. & Adeli, H. Computational Intelligence: Synergies of Fuzzy logic, Neural Networks and Evolutionary Computing (Wiley, 

2013).
	45.	 Engelbrecht, A. P. Computational Intelligence: an Introduction (Wiley, 2007).
	46.	 Haykin, S. Neural networks: A comprehensive foundation. Neural Netw. 2, 41 (2004).
	47.	 Fraser, A. S. Simulation of genetic systems by automatic digital computers I. Introduction Aust J. Biol. Sci. 10 (4), 484–491 (1957).
	48.	 Fraser, A. S. Simulation of genetic systems by automatic digital computers II. Effects of linkage on rates of advance under selection. 

Aust J. Biol. Sci. 10 (4), 492–500 (1957).
	49.	 Bremermann, H. J. Optimization through evolution and recombination. Self-Organizing Syst. 93, 106 (1962).
	50.	 Reed, J., Toombs, R. & Barricelli, N. A. Simulation of biological evolution and machine learning: I. Selection of self-reproducing 

numeric patterns by data processing machines, effects of hereditary control, mutation type and crossing. J. Theor. Biol. 17 (3), 
319–342 (1967).
	51.	 Holland, J. H. Adaptation in natural and artificial systems. Ann Arbor (1975).
	52.	 Reynolds, C. W. Flocks, herds and schools: A distributed behavioral model. In: Proc. 14th Annu. Conf. Comput. Graph. Interact. 

Tech. (1987).
	53.	 Mirjalili, S. Evolutionary algorithms and neural networks. Stud. Comput. Intell. 780, Springer (2019).
	54.	 Levenberg, K. A method for the solution of certain non-linear problems in least squares. Q. Appl. Math. 2 (2), 164–168 (1944).
	55.	 Marquardt, D. W. An algorithm for least-squares Estimation of nonlinear parameters. J. Soc. Ind. Appl. Math. 11 (2), 431–441 

(1963).
	56.	 Gavin, H. P. The Levenberg–Marquardt Algorithm for Nonlinear Least Squares curve-fitting Problems (Department of Civil and 

Environmental Engineering, Duke University, 2019).
	57.	 Toushmalani, R. Comparison result of inversion of gravity data of a fault by particle swarm optimization and Levenberg–Marquardt 

methods. SpringerPlus 2 (1), 1–6 (2013).
	58.	 Khaliq, W. & Ehsan, M. B. Crack healing in concrete using various bio influenced self-healing techniques. Constr. Build. Mater. 

102, 349–357 (2016).
	59.	 Luo, M., Qian, C. & Li, R. -y. Factors affecting crack repairing capacity of bacteria-based self-healing concrete. Constr. Build. Mater. 

87, 1–7 (2015).
	60.	 Zhang, J. et al. Immobilizing bacteria in expanded perlite for the crack self-healing in concrete. Constr. Build. Mater. 148, 610–617 

(2017).
	61.	 Zhang, J. et al. Microbial network of the carbonate precipitation process induced by microbial consortia and the potential 

application to crack healing in concrete. Sci. Rep. 7 (1), 14600 (2017).
	62.	 Stuckrath, C., Serpell, R., Valenzuela, L. M. & Lopez, M. Quantification of chemical and biological calcium carbonate precipitation: 

performance of self-healing in reinforced mortar containing chemical admixtures. Cem. Concr Compos. 50, 10–15 (2014).
	63.	 Wiktor, V. & Jonkers, H. M. Quantification of crack-healing in novel bacteria-based self-healing concrete. Cem. Concr Compos. 33 

(7), 763–770 (2011).
	64.	 Haykin, S. Neural Networks: A Comprehensive Foundation 1–24 (McMillan, 1999).
	65.	 Moore, D. S. & Kirkland, S. The Basic Practice of Statistics (W. H. Freeman, 2007).
	66.	 Ross, S. M. Introduction To Probability and Statistics for Engineers and Scientists (Academic, 2020).
	67.	 Emarah, D. A. Compressive strength analysis of fly ash-based geopolymer concrete using machine learning approaches. Case Stud. 

Constr. Mater. 17, 1-11 (2022).
	68.	 Ravikar, A. A. et al. Machine Learning-Based Prediction of Self-Healing Smart Concrete Properties. E3S Web of Conferences. 

89:04033. https://doi.org/10.1051/e3sconf/20248904033 (2024).
	69.	 Yang, G. et al. Prediction of restrained stress for UHPC: considering relationship between long-term and in-situ creep. Constr. 

Build. Mater. 18, 484:141722 (2025).
	70.	 Long, X., Mao, M. H., Su, T. X., Su, Y. T. & Tian, M. K. Machine learning method to predict dynamic compressive response of 

concrete-like material at high strain rates. Def. Technol. 23, 100–111 (2023).
	71.	 Sun, L., Wang, X. & Zhang, C. Three-dimensional high fidelity mesoscale rapid modelling algorithm for concrete. InStructures 70, 

107561. Elsevier. (2024).
	72.	 Zheng, Y., Li, J. & Li, J. Determination of initial void ratio of remolded clay using bayesian data fusion approach. Geotech. Test. J. 

48 (3), 346–363 (2025).
	73.	 Gong, B. & Li, H. A couple Voronoi-RBSM modeling strategy for RC structures. Struct. Eng. Mechanics: Int. J. 91 (3), 239–250 

(2024).

Author contributions
Conceptualization, methodology, validation, formal analysis, investigation, resources, data curation, writing—
original draft preparation, writing—review and editing, visualization, supervision, project administration, fund­
ing acquisition, H.K., P.K., M.B., and M.L. All authors reviewed the manuscript.

Declarations

Competing interests
The authors declare no competing interests.

Additional information
Supplementary Information The online version contains supplementary material available at ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​1​0​3​8​/​s​4​1​5​9​8​-​0​2​5​-​3​0​1​5​8​-​3​.​

Correspondence and requests for materials should be addressed to H.K.

Reprints and permissions information is available at www.nature.com/reprints.

Publisher’s note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and 
institutional affiliations.

Scientific Reports |          (2026) 16:533 
20
| https://doi.org/10.1038/s41598-025-30158-3
```

## PDF Page 021

```text
www.nature.com/scientificreports/

Open Access  This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 
4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in 
any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide 
a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have 
permission under this licence to share adapted material derived from this article or parts of it. The images or 
other third party material in this article are included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence 
and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to 
obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​
n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​-​n​c​-​n​d​/​4​.​0​/​.​

© The Author(s) 2025 

Scientific Reports |          (2026) 16:533 
21
| https://doi.org/10.1038/s41598-025-30158-3
```
