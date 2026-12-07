---
paper_id: "LIT-129"
original_filename: "2026 Joint Classification and Generation on Tabular Data an Empirical Study.pdf"
original_relative_path: "papers/2026 Joint Classification and Generation on Tabular Data an Empirical Study.pdf"
original_pdf_sha256: "b941970159f1c2b981c3d7e8017dfaea027481d267b8b128fabf288f0d2b2083"
title: "Joint Classification and Generation on Tabular Data: an Empirical Study"
authors: "Tim d'Hondt; Oleksii Furman; Damian Kwolek; Jan Poręba; Maciej Zieba; Mykola Pechenizkiy"
year: 2026
journal_or_conference: "Preprint"
doi: null
pdf_page_count: 29
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
JOINT CLASSIFICATION AND GENERATION ON TABULAR DATA:

AN EMPIRICAL STUDY

PREPRINT

Tim d’Hondt
Eindhoven University of Technology

t.dhondt@tue.nl

arXiv:2611.32225v1  [cs.LG]  24 Nov 2026

Damian Kwolek
Wroclaw University of Science and Technology

272721@student.pwr.edu.pl

Maciej Zieba
Wroclaw University of Science and Technology

Tooploox Sp. z o.o.
maciej.zieba@pwr.edu.pl

Oleksii Furman
Wroclaw University of Science and Technology

oleksii.furman@pwr.edu.pl

Jan Por˛eba
Wroclaw University of Science and Technology

268446@student.pwr.edu.pl

Mykola Pechenizkiy
Eindhoven University of Technology

m.pechenizkiy@tue.nl

November 25, 2026

ABSTRACT

Many applications of machine learning on tabular data need both a classifier and a generator of
realistic records. The default is to train two separate models, whereas a single joint model promises
both from one set of weights. Several families of tabular deep learning models can be turned into such
a joint model, which raises the question of which joint model is preferable at which computational
budget. In this empirical study, we introduce and compare joint models based on four state-of-the-art
tabular data modeling families (energy-based models, probabilistic circuits, tabular foundation models
and tabular diffusion models) against measured FLOPs and wall-clock time, on 29 classification
datasets. Methods are evaluated based on two defined aggregate scores that take into account different
aspects of prediction and generation. We then also compare these joint models with every pair of a
separate classifier and generator at different computational budgets, to see when a joint model may be
a defendible choice against the regular practice of keeping a separate classifier and generator. We find
that the best joint model is a probabilistic circuit at the smallest budgets and, beyond that, a tabular
foundation model that generates column by column using a regressor (TabICL). Compared with pairs
of separate models, this study finds a joint model is rarely preferable but often very close to the best
pair, without the hassle of training and maintaining two separate models.

Keywords Joint models · Tabular data · Energy-based models · Foundation models · Probabilistic circuits · Synthetic
data · Diffusion models · resource efficiency

1
Introduction

In applications of machine learning on tabular data, it is not uncommon to require a generative model of realistic records
in addition to a classifier. Such a generator can augment or rebalance small and incomplete training sets [Cui et al.,
2024, Jäger et al., 2021], support out-of-distribution detection, selective prediction and calibration [Liu et al., 2020,
Geifman and El-Yaniv, 2017, Grathwohl et al., 2019], and produce realistic counterfactual explanations and feature
attributions [Redelmeier et al., 2024, Aas et al., 2021]. The straightforward way to achieve this is to train two separate
models: the best available classifier and the best available generator. However a single joint model p(x, y) could in
```

[EXTRACTION_LIMITATION: physical PDF page 001: ROTATED_TEXT]

## PDF Page 002

```text
Joint Classification and Generation on Tabular Data

theory offer both in a single training run and a single set of weights to maintain, which is an attractive proposal in
resource-constrained settings.

The past few years have brought a wave of powerful deep learning methods for tabular data, of which we show some can
be turned into such a joint model with little or no modification. Tabular foundation models are transformers pre-trained
on millions of synthetic datasets that classify a new table in context and match or outperform tuned gradient-boosted
trees on small and medium-sized tables [Hollmann et al., 2025, Qu et al., 2025, Kong et al., 2026]. Because any column
in a mixed-type table, with numerical and categorical features, can be their prediction target, the chain rule can turn
them into generators of whole rows, with the label drawn last from the classifier itself [Hollmann et al., 2025]. Tabular
diffusion models are the state-of-the-art in tabular data generation [Zhang et al., 2024, Shi et al., 2025] and can define a
classifier through Bayes’ rule, as diffusion classifiers do for images [Li et al., 2023]. Deep probabilistic circuits model
the joint distribution of mixed-type data natively and have recently been shown to match these generators [Scassola
et al., 2026]. Finally, energy-based models can now be trained on mixed-type data without the costly sampling loop of
maximum likelihood [Schröder et al., 2023b, 2024], which makes Joint Energy-based Models (JEMs) [Grathwohl et al.,
2019] applicable to tables.

We observe that many of these modern tabular methods have been studied in isolation on either classification or
generation, but no work exists that compares their capabilities as joint models on both tasks at the same time, and at
what computational cost [van Breugel and van der Schaar, 2024]. These costs also sit in different places and differ
by orders of magnitude: a foundation model is pretrained once but pays at inference with a forward pass over its
entire context, a diffusion model is trained on each new dataset for thousands of epochs and needs multiple denoising
passes for every class to make one prediction, and an energy-based model pays for sampling during both training and
generation. Moreover, a joint model should not only be compared with other joint models. The natural alternative is to
train two separate models, and a joint model is only worth using if it is at least as good as the best such pair at the same
cost. We therefore ask:

Which joint model of tabular data is preferable at which computational budget, and how does it

compare with two separate models?

In this empirical study, we aim to answer this question by comparing different deep tabular joint modeling methods on
a set of predictive and generative metrics, at different compute budgets, on 29 classification datasets from UCI and
OpenML-CC18. For every method we sweep the hyperparameter that primarily controls its compute budget and record
predictive and generative performance against the amount of FLOPs measured to fit, perform inference and generate
samples. Next to this we also evaluate the performance of state-of-the-art non-joint tabular classification and generation
models, and compare the best joint model with the best pair of specialist models at each compute budget.

We find that a probabilistic circuit is the best joint model at the smallest budgets and TabICL, a tabular foundation
model, at larger budgets. The families differ in characteristic ways: the foundation models are the strongest classifiers
but are limited by their context on large tables, the probabilistic circuit and the diffusion models are the best generators
on large tables, and the energy-based models classify competitively but generate less realistic samples. Compared with
two separate models, a joint model is rarely preferable. It beats every pair only on small tables at medium budgets,
where TabICL’s own classifier is the best one affordable. Elsewhere a pair is at least as good, and the best pair often
keeps the generator of a joint model next to a cheap separate classifier.

Our contributions are:

• A cost-aware comparison of joint models for tabular data To our knowledge, this is the first study that
compares joint tabular classifiers and generators from four modern deep learning model families, and the first
to ask whether a single joint model beats the best pair of separate models at a certain compute budget. We
measure for every method the FLOPs used in fitting, prediction and sampling by counting every floating-point
operation they execute. We use an aggregated score for prediction and generation of multiple metrics that are
all scaled between a trivial floor and real data.

• New joint tabular models from published components We define joint models of mixed-type tables that,
to our knowledge, have not been evaluated before: JEMs [Grathwohl et al., 2019] whose marginal energy is
trained with energy discrepancy and the mixed-type perturbation kernel of Schröder et al. [2024] (JEM-ED), or
with SGLD and exact Gibbs updates of categorical features (JEM-SGLD). We also evaluate diffusion classifiers
[Li et al., 2023], built on the tabular diffusion models TabDiff and TabSyn. Finally, we use column-by-column
generators for the foundation models TabPFN and TabICL, following Hollmann et al. [2025] and the TabICL
package [Qu et al., 2025]. We give the first quantitative evaluation of each as both a classifier and a generator.

2
```

## PDF Page 003

```text
Joint Classification and Generation on Tabular Data

2
Background

We consider tabular classification data (x, y) with x = (xnum, xcat) ∈Rdn×�dc

j=1{1, . . . , Cj} containing dn numerical
and dc categorical features, and a label y ∈{1, . . . , K}. We call such data mixed-type; purely categorical tables (dn = 0)
are included as a special case. This section introduces the four model families we consider in our study in their original
form. How we use each of them as a joint model of (x, y) is the subject of Section 3.

2.1
Energy-based models

An energy-based model (EBM) defines a probability density through an energy function Eθ : X →R, typically a
neural network with parameters θ ∈RP , as

pθ(x) = exp(−Eθ(x))

�

,
Zθ =

exp(−Eθ(x)) dx,
(1)

Zθ

X

where the integral becomes a sum on discrete spaces. EBMs place no structural constraints on Eθ [LeCun et al., 2006],
but the intractable normalising constant Zθ makes maximum likelihood estimation difficult. The gradient of the negative
log-likelihood takes the contrastive form

∇θ Epdata[−log pθ(x)] = Epdata(x)[∇θEθ(x)] −Epθ(x′)[∇θEθ(x′)],
(2)

which requires samples x′ from the model itself [Song and Kingma, 2021]. These are usually approximated with a few
steps of Markov chain Monte Carlo (MCMC), in contrastive divergence [Hinton, 2002] and its persistent [Tieleman,
2008] and short-run [Nijkamp et al., 2019] variants. For continuous data the standard sampler is stochastic gradient
Langevin dynamics (SGLD) [Welling and Teh, 2011], which needs an input gradient ∇xEθ at every step; for discrete
data, Gibbs updates or gradient-informed proposals can be used instead [Grathwohl et al., 2021b]. Each parameter
update therefore contains an inner sampling loop, which dominates the cost of training, and truncated chains give biased
gradients that are a well-documented source of instability [Du and Mordatch, 2019, Nijkamp et al., 2019, Song and
Kingma, 2021].

Energy discrepancy
Energy discrepancy (ED) [Schröder et al., 2023b] is an EBM training objective that needs
neither samples from the model nor its score. Given a perturbation kernel q(y | x), define the contrastive potential
Eq(y) := −log

�
q(y | x) exp(−E(x)) dx. The energy discrepancy between pdata and an energy E is

EDq(pdata, E) := Epdata(x)[E(x)] −Epdata(x)Eq(y|x)[Eq(y)].
(3)

Under mild conditions on q, EDq is minimised, uniquely up to a constant, by the energy E∗with pdata ∝exp(−E∗)
[Schröder et al., 2023b]. (Schröder et al. [2023b] denote the energy by U; we write E throughout.) For a Gaussian
perturbation y = x +

√

t ξ, the symmetry of the kernel gives the practical estimator



�


N
�

M
�

√

√

Lt,M,w(θ) = 1

w

M + 1

�
Eθ(xi) −Eθ(xi +

t ξi +

log

exp

t ξ′ i,j)

,
(4)

N

M

i=1

j=1

with ξi, ξ′ i,j ∼N(0, I), M negative particles per data point, and a stabilisation offset w that controls the variance
of the estimate [Schröder et al., 2023b]. Evaluating equation 4 costs M+1 parallel energy evaluations and a single
backward pass per data point, with no sequential sampling loop and no gradients with respect to the inputs, as opposed
to contrastive divergence. The construction carries over to discrete and mixed-type data by replacing the Gaussian with
Bernoulli or neighbourhood-based perturbations [Schröder et al., 2023a], or with the solution of a heat equation on a
graph over each variable’s states, which also gives a factorised kernel for mixed-type data [Schröder et al., 2024]. In the
form we use numerical features receive Gaussian noise with standard deviation tnum, and each categorical feature is
kept with probability e−tcat and otherwise redrawn uniformly from its Cj levels.

dn
�

�
dc
�

quni(yj | xj),
quni(yj | xj) = e−tcatδ(yj, xj) + 1 −e−tcat

qt(y | x) =

N

�
yk

��xk, t2
num

,
(5)

Cj

k=1

j=1

This is Schröder et al. [2024]’s uniform heat-equation kernel (TabED-Uni), with the time rescaled so that the keep
probability does not depend on Cj, as in their implementation. Both factors are symmetric, so one draws a perturbed
point yi ∼qt(· | xi) per data point and M recovery candidates xi,j

−∼qt(· | yi), and estimates ED with



�


N
�

M
�

LED(θ) = 1

w + 1

�
Eθ(xi) −Eθ(xi,j

log

exp

−)

.
(6)

N

M

i=1

j=1

3
```

[EXTRACTION_LIMITATION: physical PDF page 003: 17 replacement/control and 8 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
Joint Classification and Generation on Tabular Data

We place the offset w next to the particle mean, so that the stabilisation does not change with M; our w corresponds to
Mw in the notation of Schröder et al. [2023a, 2024], and with all features numerical equation 6 reduces to equation 4
up to w �→w/M.

Joint energy-based models
A standard classifier fθ : X →RK maps an input to logits and defines pθ(y | x) =
softmax(fθ(x))[y]. Grathwohl et al. [2019] observed that the same logits can be read as the negative energy of a joint
EBM;

pθ(x, y) = exp(fθ(x)[y])

,
Eθ(x) = −log

�

exp(fθ(x)[y′]),
(7)

Zθ

y′

so that marginalising over y gives a density pθ(x) ∝exp(−Eθ(x)), while pθ(y | x) remains the usual softmax
classifier, unaffected by Zθ. Training maximises the factorised joint likelihood

log pθ(x, y) = log pθ(y | x) + log pθ(x),
(8)

where the first term is the cross-entropy objective and the second is an EBM maximum likelihood problem for the
marginal energy Eθ(x). The original Joint Energy-based Model (JEM) estimates its gradient with equation 2 and
persistent short-run SGLD (K ≈20 steps per update) with a replay buffer [Grathwohl et al., 2019]. Later work
improves its stability and cost but keeps the sampling loop [Yang and Ji, 2021, Yang et al., 2023] or replaces it with
an adversarially trained generator [Grathwohl et al., 2021a]. Besides generation, joint training has been reported to
improve calibration, out-of-distribution detection and adversarial robustness of the classifier [Grathwohl et al., 2019,
Yang et al., 2023]. JEMs have so far been developed and evaluated almost exclusively on images, so their capabilities as

joint models of tabular data are still unknown.

2.2
Tabular diffusion models

Diffusion models [Sohl-Dickstein et al., 2015, Ho et al., 2020, Song et al., 2021] define a generative model by reversing
a fixed noising process. In the continuous case, a data point x0 is gradually corrupted into xτ = ατx0 + στϵ,
ϵ ∼N(0, I), over a time τ ∈[0, 1], until x1 is close to pure noise. A neural network ϵθ(xτ, τ) is trained to predict the
added noise with the denoising objective

Ldiff(θ) = Ex0,τ,ϵ

�
λ(τ) ∥ϵθ(xτ, τ) −ϵ∥2�

,
(9)

which, for suitable weights λ(τ), is a variational upper bound on −log pθ(x0) [Ho et al., 2020, Song et al., 2021].
Samples are generated by integrating the learned reverse process from noise, typically with tens to hundreds of network
evaluations. To be applicable to mixed-type tables, categorical variables need a discrete corruption process, such as
multinomial diffusion [Hoogeboom et al., 2021] or masking. In that case ϵ and ϵθ in equation 9 cover only the numerical
features: a categorical feature is resampled or masked instead of shifted by noise, and the network outputs a distribution
over its categories, whose cross-entropy at the original category replaces the squared error for that feature. TabDDPM
[Kotelnikov et al., 2023] combines Gaussian diffusion on numerical features with multinomial diffusion on categorical
ones. TabSyn [Zhang et al., 2024] first maps each row to a continuous latent vector with a variational autoencoder over
the numerical and categorical features and trains a score-based diffusion model [Karras et al., 2022] in that latent space.
TabDiff [Shi et al., 2025] defines one continuous-time diffusion over the numerical and categorical features, Gaussian
for numerical and masking for categorical ones, with learnable, feature-specific noise schedules. Both TabSyn and
TabDiff are trained for thousands of epochs and are, at the time of writing, among the strongest generators of tabular
data [Shi et al., 2025, Scassola et al., 2026].

Diffusion models as classifiers
A diffusion model can also be used as a classifier [Li et al., 2023]. By Bayes’ rule,
p(y | s) ∝p(x | y) p(y) and thus the most probable class for an input x is the one that maximises p(x | y) p(y). A
diffusion model does not give this likelihood exactly, but its denoising loss equation 9 is an upper bound on the negative
log-likelihood [Kingma et al., 2021] and can be used in its place. Li et al. [2023] condition an image diffusion model
pθ(x | y) on each class in turn, compute the denoising loss of the image for every class with the same noise draws, and
predict the class with the lowest loss. Because their image datasets have balanced classes, they take p(y) to be uniform.

2.3
Tabular foundation models

Tabular foundation models classify a new dataset without being trained on it. Prior-data fitted networks (PFNs) [Müller
et al., 2022] are transformers that are pre-trained once on millions of synthetic datasets drawn from a prior over
data-generating processes. When faced with a new prediction task the training dataset D = {(xi, yi)}n

i=1 is passed
to the network as context together with the test rows, and a single forward pass approximates the posterior predictive
distribution p(y | x, D). This is also called in-context learning [Brown et al., 2020]: there is no training on D and

4
```

[EXTRACTION_LIMITATION: physical PDF page 004: 4 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 004. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 005

```text
Joint Classification and Generation on Tabular Data

the cost moves to inference, where every prediction is a forward pass over the whole context, with attention costs
that grow quadratically in the number of context rows. TabPFN [Hollmann et al., 2023] alternates attention over the
rows and over the columns of a table and, in its second version, matches or outperforms tuned gradient-boosted trees
on small and medium-sized tables [Hollmann et al., 2025]. TabICL [Qu et al., 2025] first embeds each row into a
single vector, using attention within each column and then within each row, and only then lets the test rows attend
to the labelled training rows. Because this in-context stage operates on one token per row rather than one per cell,
TabICL scales to larger tables than TabPFN. TabFM [Kong et al., 2026] is a recent model of the same kind that embeds
after a number of TabPFN-style alternating attention layers first, making it more expensive but more performant. All
these foundation models are trained as either classifiers and regressors, depending on the type of y in the predictive
distribution p(y | x, D).

Tabular foundation models as generators
Because a numerical or categorical feature x can itself be treated as the
prediction target conditioned on the other features, a regression and a classification model together can define every
conditional of the table. Hollmann et al. [2025] show that this can be used to turn TabPFN into a generative model of
whole rows by the chain rule,

d
�

p(x, y | D) =

q

�
xj | x<j, D:,<j

�
q

�
y | x, D

�
,
(10)

j=1

where each factor q

�
is one in-context prediction with the already generated columns as context, and
the label is drawn last from the classifier.

�
xj | x<j, D:,<j

2.4
Probabilistic circuits

A probabilistic circuit (PC) [Choi et al., 2020] represents a distribution as a computational graph of sum units (weighted
mixtures with non-negative weights), product units (factorisations) and input units (simple univariate distributions
such as Gaussians or categoricals); sum-product networks are a well-known instance [Poon and Domingos, 2011]. If
every sum unit mixes inputs with the same scope (smoothness) and every product unit multiplies inputs with disjoint
scopes (decomposability), the circuit is normalised by construction, and any marginal can be computed exactly in a
single forward pass by setting the input units of the marginalised variables to one. Exact sampling is ancestral, without
MCMC. PCs are trained by maximum likelihood, with expectation-maximisation or gradient descent. Their structure
can be learned from data, for instance from a Chow–Liu tree [Chow and Liu, 1968] over the variables, which gives the
hidden Chow–Liu tree (HCLT) [Liu and Van den Broeck, 2021], and tensorised implementations scale them to many
units per variable [Peharz et al., 2020, Liu et al., 2023, Loconte et al., 2025]. Scassola et al. [2026] recently showed that
such a tree-structured PC (TabPC), trained by maximum likelihood, matches or outperforms the diffusion models of
Section 2.2 on standard tabular generation benchmarks at a fraction of their cost.

3
Included Methods

This section lists every joint tabular modeling method considered in our study, how each one defines its classifier and
generator, and how they were made applicable to mixed-type tables. We also list a number of reference baselines for
both generation and classification. Table 1 at the end of the section summarises all candidates and serves as a reference
for the rest of the paper.

3.1
Joint models and choice of candidates

Joint models
We call a method joint if one fit to the training table yields both a classifier p(y | x) and a generator of
rows (x, y). A pair fits a classifier and a generator separately (Section 3.2).

Four model families
We take our candidates from the four families of Section 2. These families differ in how they
provide both the classifier and generator. Probabilistic circuits and joint energy-based models model p(x, y) itself.
Tabular foundation models are classifiers and regressors, and become generators through the chain rule in equation 10.
Tabular diffusion models are generators, and become classifiers through Bayes’ rule. For each family, Sections 3.1.1
to 3.1.4 describe the candidate methods for this study and what adaptations we apply to yield a joint model of mixed-type
tables.

Choice of candidates
We do not attempt to cover every tabular classifier and generator. The study is centred on the
recent deep-learning families of Section 2, and per family we chose candidate methods that are: (i) at the time of writing

5
```

[EXTRACTION_LIMITATION: physical PDF page 005: 7 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 005. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 006

```text
Joint Classification and Generation on Tabular Data

among the strongest published representatives of their family on tabular data, (ii) have public code, and (iii) have a single
hyperparameter that controls the bulk of their compute budget, such that we can evaluate compute-performance trade
off of each method at different settings. The energy-based family has three candidates because they share one backbone
and differ only in their training objective, which allows for a controlled comparison of EBM training objectives as a
nice side result of this study (Section F). We exclude GAN- and VAE-based generators such as CTGAN [Xu et al.,
2019], because these are consistently outperformed by the diffusion models we include [Zhang et al., 2024, Shi et al.,
2025]. We also exclude generators based on large language models [Borisov et al., 2023], whose compute lies far
outside the budgets that we deem the ’resource constrained setting’.

3.1.1
Energy-based models

We include three EBM-based methods that use a similar architecture: a feed-forward network fθ with a learned
embedding per categorical column, so that it is defined on mixed-type inputs x = (xnum, xcat). Samples are drawn from
these EBMs during training and for downstream generation using the same Langevin-within-Gibbs scheme: SGLD
updates for the numerical features and exact Gibbs resampling of each categorical feature from its conditional at the cost
of one forward pass per category. This combines the Langevin-within-Gibbs sampler of Kelly et al. [2021], where the
discrete variable is the label, with the Langevin and Gibbs updates of the contrastive-divergence baseline of Schröder
et al. [2024]. All MCMC chains are initialized from the same prior: independent standard normal numerical features
and uniformly drawn category levels. Below we describe the three EBM candidates, which differ in their training
objective.

JEM-SGLD [Grathwohl et al., 2019]
The original JEM, which estimates the gradient of log pθ(x) in equation 8
with persistent SGLD and a replay buffer. To make it applicable to mixed-type data, we used the Langevin-Gibbs
sampler described above during training and downstream inference. The main budget hyperparameter is the number of
MCMC steps per parameter update K where each step costs one forward pass and one input gradient for the numerical
features plus one forward pass per category level (�

j Cj in total) for the Gibbs sweep, so with categorical features the
cost per step grows with the total number of levels.

JEM-ED
A JEM in which the maximum-likelihood term for the marginal energy Eθ(x) in equation 8 is replaced by
energy discrepancy, with the mixed perturbation kernel of Schröder et al. [2024] (equation 5). The classifier is trained
with cross-entropy, so the objective is

L(θ) = LED(θ) + α Lclf(θ),
(11)

with LED being the estimator from equation 6, Lclf the cross-entropy of pθ(y | x), and α the weight of the discriminative
term. As the budget hyperparameter, we use the number of negative particles M. One update evaluates the energy
on the clean batch and on M perturbed model copies in parallel, followed by one backward pass so it needs no input
gradients, no replay buffer and no sampler hyperparameters. MCMC is only required during downstream generation
tasks, and thus its cost is decoupled from training.

TabED-joint [Schröder et al., 2024]
The purely generative parameterisation of Schröder et al. [2024] that uses
one energy Eθ(x, y) over the joint table, with the label embedded as just another categorical column, trained with
equation 6 on the whole table (the label included) and without a cross-entropy term. Its architecture thus has only a
single output unit. Classification is the softmax of −Eθ(x, c) over the classes c, and generation runs MCMC on the
marginal energy −log �

c exp(−Eθ(x, c)) and labels the samples with this classifier. Its main budget hyperparameter
is the number of particles M, as for JEM-ED.

3.1.2
Tabular diffusion models

Tabular diffusion models are developed as generators of entire table rows (x, y) and require a classifier p(y | x) to be
considered a joint model. We obtain one by transferring the diffusion classifier ([Li et al., 2023], see Section 2.2) to
tabular diffusion models of mixed-type data. For a test row x and every candidate class c, we form the row (x, y=c)
and estimate its per-row denoising loss

S
�

Lc(x) = 1

��ϵθ(zτs, τs) −ϵs
��2,
z0 = (x, y=c),
(12)

S

s=1

over S = 250 noise draws (τs, ϵs) shared by all classes, so that the comparison between classes is not dominated by
Monte Carlo noise. For Lc we use a uniform weighting, instead of the weighting λ(τ) used during training. The class
probabilities are p(y=c | x) ∝exp(−Lc(x)/T), with the temperature T fitted on the validation split. When Lc bounds

6
```

[EXTRACTION_LIMITATION: physical PDF page 006: 7 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 006. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 007

```text
Joint Classification and Generation on Tabular Data

−log p(x | c) rather than −log p(x, c), we multiply by the class prior, because tabular labels are often imbalanced.
Every classification thus costs a set of denoising passes per class, whereas generating a row requires just one.

To our knowledge, tabular diffusion models have not been evaluated as classifiers before. We apply this construction to
the two strongest published tabular diffusion models at the time of writing. For both, the main budget hyperparameter is
the number of training epochs.

TabDiff [Shi et al., 2025]
TabDiff adds Gaussian noise to the numerical columns and noises the categorical columns,
y included, by masking. Masked categorical columns have no noise-prediction error; in Lc they contribute the cross-
entropy of recovering their masked values, weighted as in the likelihood bound of masked diffusion [Sahoo et al., 2024,
Shi et al., 2024]. During training the label is masked like any other categorical column, but in the classifier we keep it
unmasked, so that it acts as the condition, as in Li et al. [2023]. Its Lc then bounds −log p(x | c), and we add the class
prior.

TabSyn [Zhang et al., 2024]
TabSyn encodes each row, the label included, into a continuous latent vector with a
variational autoencoder and trains the diffusion model in that latent space. In equation 12, z0 is therefore the VAE
encoding of (x, y=c). Because the label is part of the encoded row, its Lc bounds the joint −log p(x, c) and already
contains the prior, as opposed to TabDiff.

3.1.3
Tabular foundation models

Tabular foundation models are in-context classifiers and regressors (Section 2.3), which we turn into generators using the
chain rule from equation 10. For every column xj in turn, the rows being generated are passed as queries to the classifier
(categorical columns) or the regressor (numerical columns), with the context restricted to the columns generated so far,
and the column’s value is sampled from the predictive distribution q

�
. The label y is generated last by
the same classifier that is used for prediction, so generated labels follow the model’s own p(y | x, D). We construct
the classifier and the regressor as two separately pre-trained networks instead of two output heads of one backbone,
following Hollmann et al. [2025]. Note that we still count them as one joint model, since conditioning both networks
on the same context table is a single fit that produces both a generator and a classifier. In terms of computational
cost, fitting is free since the foundation model is pre-trained and assumed to be publicly available. Classification costs
one in-context forward pass, and generation one forward pass per column, each batched over query rows (Section A).
Categorical features are ordinal-encoded as inputs and drawn from the classifier’s distribution over their categories
during generation in the chain rule setup from equation 10.

�
xj | x<j, D:,<j

TabPFN [Hollmann et al., 2025] The appendix of Hollmann et al. [2025] proposes the generative construction in
equation 10 but provides no evaluation beyond an illustration. We implement it ourselves, with three adaptations: we use
one column order instead of an average over orders, we implement the first column x1 in generation as a draw from its
empirical distribution in the context instead of predicted from a dummy noise column, and we use quantile-normalised
numerical features. In preliminary experiments our implementation was at least as good as the official implementation1,
which we observed to mishandle low-cardinality numerical columns. To our knowledge, this is the first quantitative
evaluation of TabPFN as a generator. The budget hyperparameter is the size of the context.

TabICL [Qu et al., 2025] We implement the chain-rule based generator for TabICL using the official code2, which we
use as is, with the label appended as the last column and the context capped at 2,000 rows. The classifier uses the full
training split as context. The budget hyperparameter is the number of ensemble members, for both the generator and the
classifier.

Energy-based alternative (ablation)
A classifier with logits f(x) also defines a class-conditional energy E(x |
y) = −f(x)[y], as in a JEM, and TabPFGen [Ma et al., 2024] samples TabPFN this way with SGLD, without explicitly
maximizing likelihood of x. We evaluate TabPFGen and the same construction on a differentiable re-implementation of
TabICL as an ablation study in Section C. We observed that when initialized from a prior, the sampling chains did not
converge to high quality x, and thus the chain rule based generators are better on every generative metric at a fraction
of the cost.

1https://github.com/PriorLabs/tabpfn-extensions
2https://github.com/soda-inria/tabicl/blob/main/src/tabicl/_unsupervised/
unsupervised.py

7
```

[EXTRACTION_LIMITATION: physical PDF page 007: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 007. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 008

```text
Joint Classification and Generation on Tabular Data

3.1.4
Probabilistic circuits

A PC is a tractable model of p(x, y) (see Section 2.4), so it is a joint model without any adaptation: the label is just
another categorical variable of the circuit and the circuit is fitted by maximum likelihood on the joint table. Numerical
features enter through Gaussian input units, and categorical features through categorical input units. Classification
computes the exact conditional p(y=c | x) = p(x, c)/ �

c′ p(x, c′), at the cost of one forward pass per class.
Generation draws (x, y) by exact ancestral sampling, which costs one categorical draw per variable and row and needs
neither MCMC nor a diffusion process.

We follow TabPC [Scassola et al., 2026]: a Chow-Liu tree is learned over all variables of the joint table, rooted at its
centre and compiled into a smooth and decomposable circuit in our own JAX implementation, which is trained with
TabPC’s optimisation recipe. We depart from TabPC in two implementation choices: (i) the we use the hidden Chow-Liu
tree layout of Liu and Van den Broeck [2021] instead of TabPC’s CP layers, and (ii) we use the preprocessing that is
shared by all candidates in this study (Section 4.1) instead of that in the original paper. The budget hyperparameter is
the number of units per variable, KPC.

3.2
Single-task references and the two-model baseline

Single-task references
We add a number of sole classification and generation baselines to the study to add context
to the computation-performance trade-offs of the joint models. We include a simple Multilayer Perceptron (MLP) as
reference classifier, which is the JEM backbone trained with the cross-entropy term alone. We also include XGBoost
[Chen and Guestrin, 2016] with native categorical splits and early stopping. Finally, we add TabFM [Kong et al., 2026]:
an in-context classifier with ordinal-encoded categorical features as the state-of-the-art for tabular classification at the
time of this project. For generation, we add two references that bound the generation score rather than compete for it,
following the guidelines in Scassola et al. [2026]: a fully factorised sampler (FF), which draws every column, the
label included, independently from its training marginal, and real data, a sample of training rows of the size of the test
split. FF reproduces every marginal but no dependency between columns, and real data is the best any generator can
score on our metrics; together they provide the reasonable lower and upper bound for generative metrics.

The two-model baseline.
A joint model is only worth it if it is at least as good as the obvious alternative: a classifier
and a generator fitted separately. We build this baseline by pairing every classifier with every generator in our study
(except a method with itself, also at another budget). The computational cost of a pair is defined as the training and
prediction cost of its classifier plus the training and sampling cost of its generator. So for example, we evaluate the
combined cost and performance of an MLP for classification and TabDiff at a certain hyperparameter setting for
generation. For more details see Section 4.1.

3.3
Summary

Table 1 summarises all candidates. Keep in mind that results that rely on one of our adaptations of a published method
are technically novel methods, so weak results may reflect the adaptation rather than the original published method. We
included a summary of these adaptations for each method in the table. We also added a summarized explanation of
how categorical features are handled in the method. ’Native purpose’ states the functionality the method provides in its
original publication. Configurations and budget grids can be found in Section E.

4
Experiments

Our goal is to determine which of the joint modeling methods described in the previous section gives the best classifier
and generator in one model, at what cost, and whether a single model is ever preferable over two separate ones at a
certain computational budget. The experiments are organised around four questions:

• Efficiency (Section 4.2) Which joint model provides the best prediction, generation and overall performance
at different computational budgets?

• Strengths per metric (Section 4.3) On which predictive and generative metrics is each joint model strong or
weak, at its best budget?

• One model or two (Section 4.4) At a certain compute budget, is a single joint model ever better than a
classifier and a generator trained separately?

• Numerical vs mixed type data (Section 4.5) How does the performance of each joint model change when the
data is purely numerical versus mixed-type?

8
```

[EXTRACTION_LIMITATION: physical PDF page 008: 1 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 008. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 009

```text
Joint Classification and Generation on Tabular Data

Table 1: All candidates of the study, grouped by model family.

Method
Native
purpose

Classifier
Generator
Categorical features
What is new or adapted
Budget hyper-
parameter

Energy-based models
JEM-ED
joint
softmax of logits
MCMC on Eθ(x),
y ∼pθ(y|x)

embeddings; uniform ED
kernel

ED for the JEM marginal
objective

particles M

JEM-SGLD
joint
softmax of logits
as JEM-ED
embeddings; Gibbs in every
SGLD step

Gibbs sampling in training
SGLD steps
K
TabED-joint
joint
softmax of −Eθ(x, c) over
classes c (one pass per class)

as JEM-ED
embeddings; uniform ED
kernel (label too)

-
particles M

Tabular diffusion models
TabDiff
generator
diffusion classifier
reverse diffusion
masking
diffusion classifier for tables
epochs
TabSyn
generator
diffusion classifier (latent)
latent reverse diffusion +
decoder

VAE encoding
as TabDiff
epochs

Tabular foundation models
TabPFN
classifier
in context
chain rule
ordinal encoding
ordinal encoding; own
implementation of the
published generator

context size

TabICL
classifier
in context
chain rule
as TabPFN
ordinal encoding
ensemble size

Probabilistic circuits
PC (HCLT)
joint
exact conditional
exact ancestral sampling
categorical input units
HCLT layout; shared
preprocessing

units KPC

Single-task references
MLP
classifier
softmax of logits
–
embeddings
–
–
XGBoost
classifier
boosted trees
–
native splits
–
rounds
TabFM
classifier
in context
–
ordinal
ordinal encoding
ensemble size
FF
generator
–
from training marginal
–
–
–
Real data
generator
–
sample of training rows
–
–
–

4.1
Experimental setup

Benchmarks
We use two benchmark suites (details in Section D). UCI-mixed contains five UCI classification datasets:
Adult, Default, Diabetes and Online Shoppers have numerical and categorical features, and MAGIC is purely numerical.
The OpenML-CC18 benchmark [Bischl et al., 2021] is used through 24 classification datasets with at most 2,000 rows,
which is 6× less than the smallest dataset in UCI-mixed. We additionally split the suite into an 18-dataset purely
numerical subset and a 6-dataset mixed-type subset (Section D).

Note that UCI-mixed can be seen as the larger table benchmark, while CC18 is the small table benchmark in this study.
Every method is run with five seeds; each seed re-draws a stratified 64/16/20 train/validation/test split.

Preprocessing
All methods share the same preprocessing of the data. Numerical features are mapped to an approxi-
mately standard normal scale through a Gaussian quantile transformation fitted on the training split and categorical
features are represented by integer codes. How each method then treats the categorical codes is described per candidate
in Section 3.

Hyperparameters
Each candidate is swept over a grid of its ’budget hyperparameter’ (see Table 1). All other
hyperparameters are fixed across datasets at the authors’ published or package defaults for the published methods and at
one shared setting for the energy-based models. Table 2 reports each method at its best budget (Section 4.3). The budget
grids, the default budgets, all other hyperparameter settings and implementation details can be found in Section E.

Metrics
Predictive performance is measured on the held-out test split with accuracy, one-vs-rest AUROC, the
multiclass Brier score [Brier, 1950], the conditional negative log-likelihood (NLL) and the expected calibration error
(ECE Guo et al., 2017). For generative performance metrics we follow Scassola et al. [2026]. They show that the
metrics most commonly used to rank tabular generators, TREND (pairwise correlation similarity) and C2ST with a
logistic-regression classifier, are near-saturated for state-of-the-art diffusion models and equally close to perfect for
the FF baseline that samples every column independently from the marginal. SHAPE, the third common metric, only
compares univariate marginals. As replacements they propose a weighted normalised mutual-information similarity
(wNMIS), which measures pairwise dependence between generated variables of any type, and C2ST with an XGBoost
classifier, which detects discrepancies in the full joint distribution. Therefore, we let each method generate a synthetic
table of both x and y of the size of the test split and report wNMIS, C2ST-XGB and also the machine-learning efficacy

9
```

### Detected grid for Table 1

| Method | Native | Classifier | Generator | Categorical features | What is new or adapted | Budget hyper- |
| --- | --- | --- | --- | --- | --- | --- |
|  | purpose |  |  |  |  | parameter |
| Energy-based models |  |  |  |  |  |  |
| JEM-ED | joint | softmax of logits | MCMC on Eθ(x),<br>y ∼pθ(y\|x) | embeddings; uniform ED<br>kernel | ED for the JEM marginal<br>objective | particles M |
| JEM-SGLD | joint | softmax of logits | as JEM-ED | embeddings; Gibbs in every<br>SGLD step | Gibbs sampling in training | SGLD steps<br>K |
| TabED-joint | joint | softmax of −Eθ(x, c) over<br>classes c (one pass per class) | as JEM-ED | embeddings; uniform ED<br>kernel (label too) | - | particles M |
| Tabular diffusion models |  |  |  |  |  |  |
| TabDiff | generator | diffusion classifier | reverse diffusion | masking | diffusion classifier for tables | epochs |
| TabSyn | generator | diffusion classifier (latent) | latent reverse diffusion +<br>decoder | VAE encoding | as TabDiff | epochs |
| Tabular foundation models |  |  |  |  |  |  |
| TabPFN | classifier | in context | chain rule | ordinal encoding | ordinal encoding; own<br>implementation of the<br>published generator | context size |
| TabICL | classifier | in context | chain rule | as TabPFN | ordinal encoding | ensemble size |
| Probabilistic circuits |  |  |  |  |  |  |
| PC (HCLT) | joint | exact conditional | exact ancestral sampling | categorical input units | HCLT layout; shared<br>preprocessing | units KPC |
| Single-task references |  |  |  |  |  |  |
| MLP | classifier | softmax of logits | – | embeddings | – | – |
| XGBoost | classifier | boosted trees | – | native splits | – | rounds |
| TabFM | classifier | in context | – | ordinal | ordinal encoding | ensemble size |
| FF | generator | – | from training marginal | – | – | – |
| Real data | generator | – | sample of training rows | – | – | – |

## PDF Page 010

```text
Joint Classification and Generation on Tabular Data

(MLE), which is the test AUROC of an XGBoost classifier trained on the synthetic table and evaluated on real data [Xu
et al., 2019]. For a joint model MLE is interesting because it is the only one of the three metrics that measures whether
the generated labels actually depend on the generated features. A sampler that produced perfect rows with random
labels would score close to the ceiling on wNMIS and C2ST-XGB but at chance on MLE. We do not use SHAPE,
TREND or C2ST-LR because of the objections raised by [Scassola et al., 2026].

Aggregate scores
In order to decide whether one joint method is better than another on either prediction or generation,
a single score per task is needed. We therefore formulate a single aggregate prediction and aggregate generation score.
The metrics that evaluate either prediction or generation listed above cannot simply be averaged, since they differ in
domain, scale and trivial upper and lower bounds. For example, a naive majority-class classifier reaches an accuracy
of 0.73 on UCI-mixed and a generator with independent columns obtains a wNMIS of 0.80 but a C2ST-XGB of 0.02
(Table 5), so that C2ST-XGB would decide an unnormalised average. Therefore, we rescale every metric between
a trivial floor (score 0) and an ideal ceiling (score 1). For prediction, the floor is the class prior and the ceiling a
perfect classifier; for generation, the floor is a fully factorised sampler and the ceiling a sample of real training rows (as
suggested by Scassola et al. [2026]). This gives two aggregate scores:

• Prediction score (Pred.): the mean of (acc −acc0)/(1 −acc0), (AUROC −0.5)/0.5 and 1 −Brier/Brier0,
where subscript 0 denotes the class prior, which predicts the empirical class frequencies for every row; a
perfect classifier (accuracy and AUROC 1, Brier score 0) scores 1 on each term. The Brier score covers
calibration because unlike the NLL, it is bounded so no single over-confident dataset dominates and unlike
ECE, it is a proper scoring rule.

• Generation score (Gen.): the mean of (m −mFF)/(mreal −mFF) over m ∈{wNMIS, C2ST-XGB, MLE},
where the floor ’FF’ is a fully factorised sampler that draws every column independently from its empirical
marginal distribution [Scassola et al., 2026], and the ceiling is a sample of real training rows of the size of the
test split.

We compute both scores separately for every dataset and seed, using the floor and ceiling of that same split. We then
average them over the five seeds and take the interquartile mean (IQM; Agarwal et al., 2021) of the resulting per-dataset
scores over the datasets of a suite. Additionally we obtain 95% intervals using a bootstrap over datasets (Table 6)
and, for every single model against a pair, the probability P that the pair has the higher overall score, defined below
(Section 4.4). Note that the metrics for the references (class prior, FF sampler, real data) are given in Section B Our
conclusions about which joint modeling method is perceived to perform better on either generation or prediction than
another method is based on these two scores. We also add an overall score, the geometric mean of the prediction and
generation scores, to rank joint modeling methods overall.

Cost accounting
We define computational cost of a method as the total compute needed to fit it on a new dataset,
predict the test split labels and generate a synthetic table the size of the test split. We report this cost in FLOPs, which
are independent of hardware, and in wall-clock time such that we also capture memory-bound and sequential work
(e.g the difference between JEM-SGLD and JEM-ED). We count all floating-point arithmetic of fitting, prediction
and sampling: matrix products are two FLOPs per multiply-accumulate and all other operations are one FLOP per
element. We count them for every run with our own counter, which records every operation executed in JAX and
PyTorch. XGBoost runs on CPU, so its cost comes from a model fitted to the floating-point instructions it executes.
Section A gives the details. Wall-clock times are measured on one NVIDIA GH200 per run. Because we recognize the
errors that come with counting flops, our claims rest only on cost differences of at least about 2×.

4.2
Efficiency: performance against computational cost

Figures 1 to 3 show the aggregated scores that we defined in the previous section for each method, on each benchmark
suite, against its cost in FLOPs and wall-clock time, at different settings of its budget hyperparameter given in table 2.

Prediction
Looking at the results in Figure 1, we see a similar picture on both the CC18 and UCI-mixed benchmark
suites. The Pareto front is formed by XGBoost at the lowest budgets, which reaches its best prediction score of 0.60
on CC18 at 3.1 · 107 FLOPs (0.49 on UCI-mixed at 1.2 · 108), followed by the tabular foundation models at higher
computational budgets. On CC18 these are TabPFN (0.64 at 1.3 · 1011 FLOPs), TabICL with one ensemble member
(0.67 at 2.7 · 1011) and TabFM (0.68 from 1.0 · 1013 FLOPs on). On UCI-mixed these are TabICL (0.50 at 3.6 · 1013)
and TabFM (0.51 from 5.3 · 1014). As for wall-clock time, XGBoost is the fastest strong classifier, below 0.3 seconds
on both suites. On CC18, TabICL and TabFM offer a little more performance than XGBoost from respectively 0.4 and
0.7 seconds on, and on UCI-mixed these are preferable at 0.6 and 21 seconds onwards, respectively.

10
```

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 010: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 011

```text
Joint Classification and Generation on Tabular Data

OpenML-CC18

OpenML-CC18

Best prediction score within budget

0.7

TabFM

TabICL

TabFM

TabICL

TabPFN

TabPFN

0.6

XGBoost

XGBoost

JEM-SGLD

TabSyn

JEM-SGLD

TabSyn

TabED-joint

JEM-ED

TabED-joint

0.5

MLP

JEM-ED

MLP

TabDiff

TabDiff

PC

PC

0.4

0.3

0.2

107
108
109
1010
1011
1012
1013
1014
1015

10−1
100
101
102
103

UCI-mixed

UCI-mixed

Best prediction score within budget

TabFM

TabFM

0.50

TabICL

TabICL

XGBoost

XGBoost

JEM-ED

JEM-ED

TabPFN

TabPFN

PC
MLP

PC
MLP

0.45

TabED-joint

TabED-joint

TabSyn

TabSyn

0.40

JEM-SGLD

JEM-SGLD

0.35

TabDiff

TabDiff

0.30

0.25

108
1010
1012
1014
1016

100
101
102
103
104

FLOPs (fit + predict)

Wall-clock (s, fit + predict)

Energy-based models
Tabular diffusion models
Tabular foundation models
Probabilistic circuit
Single-task references

Figure 1: Prediction score (y-axis) against cost of fitting and predicting (x-axis) for every method on OpenML-CC18
(top) and UCI-mixed (bottom). Left: cost as FLOPs of fitting and prediction; right: cost measured as wall-clock time.
Each curve represents the scores a method achieves at different settings of its budget hyperparameter. The upper
envelope of all curves is the Pareto front.

Generation
From Figure 2 we can conclude that on CC18, the generation Pareto front consists of only two methods:
the PC at 4.0 · 1010 FLOPs (score 0.68), and TabICL from a computational budget of 1.3 · 1012 FLOPs on (score 0.92–
0.93), which no other method reaches at any budget. Notably, tabular diffusion methods cannot touch the generation
performance of tabular foundation models on the relatively small datasets of CC18. On UCI-mixed the Pareto front
is the PC up to 9.2 · 1014 FLOPs (0.85 at 64 units, 0.87 from 256 units on), after which TabDiff catches up: at 2,000
epochs (2.4 · 1015 FLOPs) it reaches 0.86, and at 4,000 epochs (4.8 · 1015 FLOPs, about 5× the largest PC) it overtakes
the PC with a score of 0.90. In terms of wall-clock time, TabICL is the clear winner on CC18, at 2 to 5 seconds. On
UCI-mixed the generation Pareto front in seconds is TabICL (0.84 at 3.1 seconds), the PC (0.87 at 20 seconds) and
TabDiff (0.90 at 650 seconds). In general it is noticeworthy that tabular foundation models are better at generation than
tabular diffusion models after being fit on small tables.

Overall
The overall score (Figure 3) combines both generation and prediction and is the main ’joint modeling’
performance indicator. On CC18 its Pareto front consists of the smallest PC (0.53 at 4.0 · 1010 FLOPs) and from
1.5 · 1012 FLOPs on TabICL leads with a score of 0.78. The next best are TabPFN (0.76) and TabSyn (0.67). On
UCI-mixed the front is the PC at 64 and 256 units (0.62 and 0.63 at 0.9 · 1012 and 4.9 · 1012 FLOPs), followed by
TabICL with one ensemble member (0.64 at 5.9 · 1013 FLOPs). TabPFN reaches 0.62 at its largest context of 4,096
rows, TabSyn reaches 0.60, and the energy-based models stay below 0.48 at any budget. In terms of wall-clock time,
TabICL is the sole winner on CC18, being both the most performant and the fastest joint model: with one ensemble
member it reaches 0.78 in 2.2 seconds, against for example 12.7 seconds for TabPFN’s 0.76 and 10.7 seconds for the
smallest PC. On UCI-mixed TabICL is again the sole winner, with 0.64 in 3.4 seconds. The PC, which precedes it on
the FLOPs front, needs 21 seconds for 0.63, because its fit takes many small sequential updates that FLOPs do not
reflect, and TabPFN needs 43 seconds for a similar score of 0.62.

11
```

[EXTRACTION_LIMITATION: physical PDF page 011: ROTATED_TEXT]

## PDF Page 012

```text
Joint Classification and Generation on Tabular Data

OpenML-CC18

OpenML-CC18

Best generation score within budget

TabICL

TabPFN
TabICL

TabSyn
TabPFN

TabSyn

0.8

PC

TabDiff

PC

TabDiff

JEM-ED
JEM-SGLD

JEM-ED

0.6

JEM-SGLD

TabED-joint

TabED-joint

0.4

0.2

1011
1012
1013
1014
1015

101
102
103

UCI-mixed

UCI-mixed

Best generation score within budget

0.9

TabDiff
TabSyn

TabDiff
TabSyn

PC

PC

TabPFN
TabICL

TabPFN
TabICL

0.8

0.7

0.6

JEM-ED

0.5

JEM-ED

JEM-SGLD
TabED-joint

JEM-SGLD
TabED-joint

0.4

0.3

1012
1013
1014
1015
1016
1017

101
102
103
104

FLOPs (fit + sample)

Wall-clock (s, fit + sample)

Energy-based models
Tabular diffusion models
Tabular foundation models
Probabilistic circuit

Figure 2: Generation score (y-axis) against the cost of fitting and sampling (x-axis) with left cost as FLOPs and right
with cost as wall-clock).

Looking at overall competence as a joint model, we conclude that in this study, the PC is the best choice on smaller
compute budgets and TabICL at larger budgets, with the gap between the two shrinking for larger training datasets.
TabICL is the best choice overall when wall-clock time is most important.

4.3
Strengths per metric

The previous section compares the methods on the aggregate scores, but in this section we will zoom in a bit more on
the individual metrics to evaluate on which aspects of prediction and generation each joint model is strong or weak.
Table 2 shows these results. We will ignore computational budget in this section. Each method is shown at its best
budget: the budget with the highest overall score among the budget hyperparameter values we swept (prediction score
for the prediction-only methods; ties go to the cheaper budget), regardless of cost.

Energy-based models
On the larger UCI-mixed tables, JEM-ED is the best EBM method on every prediction metric.
All three are especially weak generators in terms of C2ST-XGB: their samples are easy to tell apart from real data
(C2ST-XGB at most 0.16, against 0.996 for real data) when compared to the diffusion models and foundation models.
Hence their generation scores of 0.43-0.48 come mostly from a good wNMIS and MLE score, with again JEM-ED
outperforming the others. On the smaller CC18 tables the picture changes in two ways. First, all three generate more
realistic rows with C2ST-XGB between 0.48 and 0.59, with JEM-ED again having the most realistic (0.587) though
still far off of foundation and diffusion models. Second, the ranking on prediction reverses: JEM-SGLD is the best
calibrated of the three (Brier score 0.245 and NLL 0.49, against 0.277 and 0.86 for JEM-ED) and therefore has the
highest prediction score (0.54 against 0.50 for JEM-ED and 0.52 for TabED-joint). Noticeworthy is that TabED-joint
has the weakest label dependence on CC18 (MLE 0.740, 64% of the way from chance to real data, against 81–87%

12
```

[EXTRACTION_LIMITATION: physical PDF page 012: ROTATED_TEXT]

## PDF Page 013

```text
Joint Classification and Generation on Tabular Data

OpenML-CC18

OpenML-CC18

0.8

TabICL

TabPFN
TabICL

Best overall score within budget

TabPFN

0.7

TabSyn

TabSyn

JEM-ED
JEM-SGLD

0.6

TabDiff

JEM-SGLD

TabED-joint
TabDiff

JEM-ED

PC

TabED-joint

0.5

PC

0.4

0.3

0.2

0.1

1011
1012
1013
1014
1015

101
102
103

UCI-mixed

UCI-mixed

TabICL

0.65

Best overall score within budget

TabSyn
TabPFN
TabICL
PC

PC

TabSyn
TabPFN

0.60

0.55

0.50

TabDiff

TabDiff

JEM-ED

JEM-ED

0.45

TabED-joint

TabED-joint

JEM-SGLD

JEM-SGLD

0.40

0.35

1012
1013
1014
1015
1016
1017

101
102
103
104

FLOPs (fit + predict + sample)

Wall-clock (s, fit + predict + sample)

Energy-based models
Tabular diffusion models
Tabular foundation models
Probabilistic circuit

Figure 3: Overall score (geometric mean of the prediction and generation scores) on the y-axis against the total cost of
fitting, prediction and sampling (x-axis).

for the JEMs), because its labels are sampled from the same joint energy as the features rather than from a separate
classifier trained with cross-entropy.

Against the reference classifiers, the energy-based models fare well on the large tables and less so on the small ones. On
UCI-mixed, JEM-ED obtains almost identical metrics as XGBoost and overall on prediction it performs slightly better
than the MLP (0.476 vs. 0.461). On the smaller tables of CC18 all three are clearly behind XGBoost, mostly because
of calibration (NLL 0.49–0.86 against 0.39; ECE 0.07–0.12 against 0.06).

The MLP baseline has the same backbone and number of updates as the EBMs but is trained with cross-entropy only, so
comparing it with them gives an indication on what modeling x jointly does to the classifier. On UCI-mixed the effect
is small (JEM-ED: accuracy +0.1 points, NLL 0.342 against MLP’s 0.350). On CC18 the generative term improves
calibration of the EBMs significantly compared to the MLP. The generative term therefore seems acts as a regulariser of
the classifier rather than as a tax on it on smaller datasets, consistent with Schröder et al. [2024], Grathwohl et al. [2019].
Note that little to no preventative measures were implemented for overfitting (e.g early stopping, dropout, weight decay)
which may influence the results.

Probabilistic circuit
What the PC is good at depends strongly on the size of the tables. On UCI-mixed it is the best
overall generator of all joint models at their best budgets and a competent classifier: its accuracy (0.847) is close to the
MLP’s (0.853) and XGBoost’s (0.854), and its calibration is among the best (ECE 0.013, against 0.010 for XGBoost
and 0.012 for TabPFN). On the small CC18 tables the PC is the weakest classifier among the joint models with an
aggregate prediction score of 0.42, against at least 0.45 for every other joint model and only a mediocre generator with
a generation score of 0.68, against at least 0.84 for TabSyn, TabPFN and TabICL. We observed that the budget behaves
differently too: on CC18 the smallest circuit (64 units) is the best, and larger ones generate worse (generation score 0.63

13
```

[EXTRACTION_LIMITATION: physical PDF page 013: ROTATED_TEXT]

## PDF Page 014

```text
Joint Classification and Generation on Tabular Data

Table 2: Quality at each method’s best budget (highest overall score, or prediction score for prediction-only methods,
among the swept budgets), grouped by model family. Every entry is the interquartile mean over the suite’s datasets of
the per-dataset mean over 5 seeds. Pred. and Gen.: prediction and generation scores, normalised per dataset so that the
reference models (grey rows) score 0 (class prior; fully factorised sampler) and 1 (real data). Overall: their geometric
mean; 95% intervals in Table 6. TFLOP: total FLOPs (fit + predict + sample, 1012) at that budget. Best per suite and
column in bold.

Prediction
Generation
Method
Budget Acc ↑AUROC ↑Brier ↓NLL ↓ECE ↓Pred. ↑
wNMIS ↑C2ST-XGB ↑MLE ↑Gen. ↑
Overall ↑
TFLOP

UCI-mixed (5 classification datasets)

Reference rows (define 0 and 1 of the scores)
Class prior (floor)
–
0.729
0.500
0.388
0.576
–
0.000
–
–
–
–
–
–
Fully factorised (floor) –
–
–
–
–
–
–
0.804
0.019
0.505
0.000
–
–
Real data (ceiling)
–
–
–
–
–
–
–
0.994
0.996
0.865
1.000
–
–
Energy-based models
JEM-ED
2
0.854
0.872
0.213
0.342
0.015
0.476
0.918
0.160
0.811
0.481
0.478
57.4
JEM-SGLD
10
0.827
0.836
0.254
0.481
0.042
0.372
0.914
0.104
0.811
0.434
0.402
290
TabED-joint
2
0.833
0.851
0.240
0.380
0.024
0.419
0.921
0.156
0.797
0.459
0.438
113
Tabular diffusion models
TabDiff
2000
0.813
0.788
0.264
0.410
0.023
0.277
0.975
0.734
0.855
0.858
0.488
2,502
TabSyn
1250
0.844
0.842
0.230
0.381
0.021
0.415
0.983
0.725
0.852
0.861
0.598
1,657
Tabular foundation models
TabPFN
4096
0.853
0.869
0.215
0.344
0.012
0.476
0.983
0.591
0.847
0.813
0.622
822
TabICL
1
0.862
0.880
0.202
0.325
0.013
0.497
0.982
0.652
0.844
0.836
0.644
59.2
Probabilistic circuits
PC (HCLT)
4096
0.847
0.854
0.225
0.360
0.013
0.458
0.981
0.793
0.838
0.870
0.631
930
Single-task references
MLP (CE only)
–
0.853
0.868
0.215
0.350
0.019
0.461
–
–
–
–
–
0.887
XGBoost
25
0.854
0.875
0.213
0.341
0.010
0.487
–
–
–
–
–
1.2×10−4

TabFM
32
0.867
0.886
0.192
0.307
0.014
0.511
–
–
–
–
–
1.7×104

OpenML-CC18 (24 datasets)

Reference rows (define 0 and 1 of the scores)
Class prior (floor)
–
0.572
0.500
0.522
0.828
–
0.000
–
–
–
–
–
–
Fully factorised (floor) –
–
–
–
–
–
–
0.891
0.226
0.520
0.000
–
–
Real data (ceiling)
–
–
–
–
–
–
–
0.976
0.971
0.865
1.000
–
–
Energy-based models
JEM-ED
64
0.829
0.894
0.277
0.858
0.121
0.495
0.925
0.587
0.821
0.610
0.550
56
JEM-SGLD
10
0.832
0.893
0.245
0.493
0.077
0.544
0.939
0.483
0.801
0.603
0.573
7.64
TabED-joint
128
0.820
0.891
0.257
0.504
0.068
0.522
0.924
0.573
0.740
0.522
0.522
112
Tabular diffusion models
TabDiff
8000
0.797
0.855
0.286
0.479
0.060
0.447
0.946
0.690
0.810
0.690
0.555
396
TabSyn
1250
0.836
0.894
0.246
0.437
0.058
0.533
0.965
0.774
0.840
0.843
0.670
61.6
Tabular foundation models
TabPFN
4096
0.854
0.926
0.196
0.325
0.047
0.636
0.970
0.868
0.839
0.920
0.765
17.3
TabICL
16
0.874
0.937
0.174
0.290
0.044
0.668
0.968
0.883
0.833
0.934
0.790
19.1
Probabilistic circuits
PC (HCLT)
64
0.784
0.839
0.294
0.489
0.078
0.416
0.949
0.743
0.753
0.676
0.531
0.0397
Single-task references
MLP (CE only)
–
0.822
0.894
0.308
1.523
0.146
0.483
–
–
–
–
–
0.865
XGBoost
500
0.840
0.911
0.225
0.389
0.056
0.597
–
–
–
–
–
3.1×10−5

TabFM
4
0.881
0.941
0.164
0.275
0.042
0.684
–
–
–
–
–
41.7

at 256 units), whereas on UCI-mixed the largest circuit (4,096 units) is the best. So its performance is very dependent
on having the right capacity for the dataset, which should be evaluated with BIC for example.

Tabular foundation models
On the small CC18 tables, whose training splits fit entirely in context of both TabPFN
and TabICL, both models are strong at both prediction and generation. TabICL is ahead if TabPFN on every prediction
metric and on the aggregate generation score and both tabular foundation models notably have a C2ST-XGB of 0.883
and 0.868 against 0.774 for TabSyn, the best generator outside this family, so the generated data that is significantly
harder to distinguish from real data. The generated labels are highly correlated with the generated features (MLE
91–92% of the way from chance to real data), because the label is drawn last from the model’s own classifier; only
TabSyn’s are slightly better (93%).

On the larger UCI-mixed tables, TabICL remains the strongest classifier among the joint models (accuracy 0.862,
aggregate prediction score 0.50), while TabPFN is on par with JEM-ED (prediction score 0.48 for both). As generators,
the tabular foundation models start to fall behind: showing a C2ST-XGB 0.652 for TabICL and 0.591 for TabPFN,
against 0.725–0.793 for the PC and the diffusion models, and generation scores 0.84 and 0.81 against 0.86 to 0.87.
Their label dependence stays high, so foundation models seem to mostly lose the edge in realism of generated features

14
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 014: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 015

```text
Joint Classification and Generation on Tabular Data

OpenML-CC18

UCI-mixed

0.725

0.80

TabICL

0.700

Overall score

0.75

0.675

0.70

TabICL

0.65

0.650

0.60

PC

0.625

0.55

PC

0.600

1011
1012
1013
1014
1015

1012
1013
1014
1015
1016

FLOP budget (fit + predict + sample)

FLOP budget (fit + predict + sample)

best single joint model
best pair of separate models

Figure 4: The best single joint model (solid line) and the best pair of a separately trained classifier and generator (dashed
line) that fit within a given FLOP budget (x-axis), both chosen by their overall score (y-axis).

on large tables, not the link between features and label. An obvious cause may be context: the UCI training sets have
8,000 to 65,000 rows, far more than the context size of the foundation models. However we observe that TabPFN
improves with every doubling of its context up to 2,048 rows, but then levels off: its overall score is 0.596, 0.618 and
0.622 at 1,024, 2,048 and 4,096 rows, still below the 0.644 that TabICL reaches with one ensemble member at about a
fourteenth of the FLOPs.

Tabular diffusion models
On UCI-mixed the diffusion models are, together with the PC, the best generators, and
notably their generated labels are more correlated with the generated features than those of any other joint model
(MLE 96–97% of the way from chance to real data). As classifiers, however, they are the weakest joint models on
these larger tables: TabSyn is on par with TabED-joint, and TabDiff has the lowest aggregate prediction score of all
(0.28). On CC18, TabSyn remains a strong generator, second only to the foundation models (generation score 0.84),
and its generated labels are again the most feature-dependent of all joint models. TabDiff falls back to the level of the
PC as a generator (0.69). As classifiers both stay behind: TabSyn is close to the energy-based models, and TabDiff
is ahead of only the PC. Their classifiers do have a distinctive profile. On CC18 they are better calibrated than the
energy-based models, the PC and the MLP, with an ECE of about 0.06 that is close to XGBoost’s: they make more
errors than the strongest classifiers, but are rarely confidently wrong, as one may expect from class probabilities derived
from a likelihood bound rather than from a loss driven to zero on the training data. Ranking is their weak point: on
UCI-mixed TabDiff has the lowest AUROC of all joint models (0.788), below even its accuracy (0.813), and TabSyn’s
AUROC is also slightly below its accuracy, whereas for every other model the AUROC is above the accuracy.

How performance reacts to longer training depends on the size of the tables. On CC18, training TabDiff longer improves
both generation and prediction: from 500 to 8,000 epochs its prediction score rises from 0.15 to 0.45 and its generation
score from 0.10 to 0.69. On UCI-mixed however the performance on the tasks diverges: the generation score keeps
rising up to 8,000 epochs (from 0.32 to 0.90), while the prediction score falls from the start (from 0.34 to 0.25).
TabDiff’s best overall budget (2,000 epochs) is therefore neither its best classifier nor its best generator. TabSyn shows
neither effect, because its early stopping ends the training of its latent diffusion model before about 2,500 epochs, so
beyond its best budget of 1,250 epochs its scores change little and without a trend. So once the tables are large enough,
a diffusion model is a joint model whose two halves want different amounts of training: the longer it fits the data
distribution, the less its ELBO separates the classes, and a single budget cannot serve both tasks. Classification is also
the expensive half of these models: reading out a class takes an ELBO per class, estimated from 250 diffusion-time
draws per row, which costs six to fourteen times the FLOPs of generating the synthetic table.

4.4
One model or two?

In this section we ask whether, at a given computational budget, one joint model is worth using instead of a separate
classifier and generator. A pair has to share the computational budget between two models, whereas a joint model can
spend all of it on one more powerful model. For each FLOP budget, Table 3 lists the best single joint model and the best
pair of separate models that fit within it, both chosen by their overall score, and Figure 4 shows the same comparison
over all budgets. A pair may combine any classifier with any generator of another method. It may therefore also reuse

15
```

[EXTRACTION_LIMITATION: physical PDF page 015: ROTATED_TEXT]

## PDF Page 016

```text
Joint Classification and Generation on Tabular Data

Table 3: Per FLOP budget, the best single joint model and the best pair of separate models within the budget, both
chosen by overall score. P: bootstrap probability over datasets that the pair has the higher overall score. A pair may
reuse one half of a joint model. Models are stated in ’method @ budget’ format (Section E).

Best single joint model
Best pair of separate models
Suite
FLOPs
model
Pred.
Gen.
Overall
models
Pred.
Gen.
Overall
P

OpenML-CC18
≤1011
PC @64
0.416
0.676
0.531
XGBoost @500 + PC @64
0.597
0.676
0.635
1.00
≤1012
PC @64
0.416
0.676
0.531
TabICL @2 + PC @64
0.669
0.676
0.673
1.00
≤1013
TabICL @2
0.669
0.924
0.786
TabPFN @2048 + TabICL @8
0.636
0.932
0.770
0.01
≤1014
TabICL @16
0.668
0.934
0.790
TabFM @4 + TabICL @16
0.684
0.934
0.799
1.00
any
TabICL @16
0.668
0.934
0.790
TabFM @4 + TabICL @16
0.684
0.934
0.799
1.00

UCI-mixed
≤1012
PC @64
0.447
0.854
0.618
XGBoost @25 + PC @64
0.487
0.854
0.645
1.00
≤1013
PC @256
0.457
0.870
0.630
XGBoost @25 + PC @256
0.487
0.870
0.651
1.00
≤1014
TabICL @1
0.497
0.836
0.644
TabICL @1 + PC @256
0.497
0.870
0.657
0.77
any
TabICL @1
0.497
0.836
0.644
TabFM @32 + TabDiff @8000
0.511
0.903
0.679
1.00

one half of a joint model, for example TabICL’s generator next to a separate classifier, as a practitioner would. We
compare the two on the overall score, which weighs prediction and generation score equally. Because the differences
are often small, we use the bootstrap probability P over datasets that the pair has the higher overall score: the pair is
better if P ≥0.95, the joint model if P ≤0.05, and the two are tied in between.

Results
On CC18 (upper half of Table 3, left panel of Figure 4), a joint model is better than the best pair only at
medium budgets. Below 1.5 · 1012 FLOPs the smallest PC is the best joint model, but XGBoost next to the same
PC is better (0.64 against 0.53; P = 1.00). From 1.5 · 1012 FLOPs on, TabICL is the best joint model (overall score
0.78–0.79). Up to 1.2 · 1013 FLOPs it is better than or tied with every pair (P ≤0.07), because no classifier stronger
than its own fits within the budget. With more compute, a TabFM classifier next to TabICL’s generator first ties with
TabICL and is better from 2.8 · 1013 FLOPs on (0.80 against 0.79; P = 1.00). The gain is small but consistent across
datasets, because both use the same generator.

On UCI-mixed a pair is at least as good as the best joint model at every budget. Below 5.9 · 1013 FLOPs, XGBoost next
to the PC is better than the PC alone (0.65 against 0.62–0.63; P = 1.00). From 5.9 · 1013 FLOPs on, TabICL with
one ensemble member is the best joint model (0.64). It is tied (statistically) with the pair of its own classifier and the
PC (0.66; P = 0.77). From 4.9 · 1015 FLOPs on, a pair with TabDiff as the generator is better (0.67–0.68; P = 1.00),
mostly through generation (0.90 against 0.84).

The best pairs explain the result. Each joint model is weak on one half, and the cheapest way to strengthen that half is
to ’buy’ it from a dedicated model. A classifier like XGBoost costs far less than a generator, so the best pair often keeps
the generator of a joint model and adds a separate classifier. On large tables the PC is a cheap, strong generator, but a
poorer classifier than the in-context models. On small tables TabICL is strong on both halves, so at medium budgets it
is the best option on both as a joint model. We note that a single joint model has further benefits that our scores do not
capture, such as one set of weights to maintain and a classifier that is consistent with the generator by construction, as it
is for the column-by-column generators and the JEMs.

4.5
Numerical versus mixed-type data

In this section we compare performance of all methods on numerical and mixed-type datasets separately, to see whether
the inclusion of categorical type features matters for the relative performance of the methods.

Table 4 splits CC18 into its 18 purely numerical and 6 mixed-type datasets. Note that for each method we chose the
budget that produced the best performance. One thing that stands out generally is that prediction scores are higher on
numerical data than on mixed-type data, while for generation the opposite holds. It is also interesting that EBMs are
the weakest generators on numerical data but competitive on mixed-type data, where TabED-joint (0.87) and JEM-ED
(0.85) even obtain higher generation scores than TabSyn (0.83). TabDiff and TabSyn swap places: TabSyn is the better
generator on numerical data (0.85 against 0.61 for generative score) while TabDiff, which diffuses categorical columns
directly, is better on mixed-type data (0.93 against 0.83). As classifiers, all methods are much closer on mixed-type
data, where almost all reach an accuracy of 0.72–0.75. TabPFN, second only to TabICL on numerical data, falls back to
the level of the EBMs and diffusion models there, possibly because it receives categorical features as integer codes.
Energy discrepancy brings no classification advantage over JEM-SGLD on mixed-type data, since our JEM-SGLD
adaptation now also handles categorical features natively through Gibbs updates. However one must keep in mind that
computational efficiency is a significant advantage of JEM-ED (5–32× fewer training FLOPs, see Table 11), because

16
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 016: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 016. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 3

| Suite | FLOPs | Best single joint model<br>model Pred. Gen. | Overall | Best pair of separate models<br>models Pred. Gen. |  |  | Overall | P |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OpenML-CC18 | ≤1011 | PC @64 0.416 0.676 | 0.531 | XGBoost @500 + PC @64 | 0.597 | 0.676 | 0.635 | 1.00 |
|  | ≤1012 | PC @64 0.416 0.676 | 0.531 | TabICL @2 + PC @64 | 0.669 | 0.676 | 0.673 | 1.00 |
|  | ≤1013 | TabICL @2 0.669 0.924 | 0.786 | TabPFN @2048 + TabICL @8 | 0.636 | 0.932 | 0.770 | 0.01 |
|  | ≤1014 | TabICL @16 0.668 0.934 | 0.790 | TabFM @4 + TabICL @16 | 0.684 | 0.934 | 0.799 | 1.00 |
|  | any | TabICL @16 0.668 0.934 | 0.790 | TabFM @4 + TabICL @16 | 0.684 | 0.934 | 0.799 | 1.00 |
| UCI-mixed | ≤1012 | PC @64 0.447 0.854 | 0.618 | XGBoost @25 + PC @64 | 0.487 | 0.854 | 0.645 | 1.00 |
|  | ≤1013 | PC @256 0.457 0.870 | 0.630 | XGBoost @25 + PC @256 | 0.487 | 0.870 | 0.651 | 1.00 |
|  | ≤1014 | TabICL @1 0.497 0.836 | 0.644 | TabICL @1 + PC @256 | 0.497 | 0.870 | 0.657 | 0.77 |
|  | any | TabICL @1 0.497 0.836 | 0.644 | TabFM @32 + TabDiff @8000 | 0.511 | 0.903 | 0.679 | 1.00 |

## PDF Page 017

```text
Joint Classification and Generation on Tabular Data

Table 4: Performance at best budget hyperparameter on the CC18 numerical (18 datasets) and mixed-type (6 datasets)
subsets, given as in Table 2. Best per subset and column in bold.

CC18 numerical (18)
CC18 mixed (6)
Method
Budget
Acc
Brier
Pred.
C2ST
MLE
Gen.
Overall
Budget
Acc
Brier
Pred.
C2ST
MLE
Gen.
Overall

JEM-ED
2
0.848
0.263
0.567
0.394
0.848
0.484
0.524
4
0.726
0.416
0.321
0.848
0.732
0.853
0.523
JEM-SGLD
10
0.846
0.229
0.590
0.326
0.837
0.554
0.572
10
0.724
0.355
0.379
0.820
0.680
0.746
0.532
TabED-joint
128
0.838
0.238
0.572
0.419
0.769
0.433
0.498
8
0.731
0.356
0.385
0.871
0.689
0.874
0.580
TabDiff
8000
0.815
0.263
0.494
0.534
0.839
0.608
0.548
8000
0.716
0.361
0.326
0.902
0.713
0.932
0.551
TabSyn
1250
0.855
0.221
0.594
0.731
0.870
0.853
0.712
10000
0.720
0.365
0.350
0.899
0.702
0.827
0.538
TabPFN
4096
0.878
0.164
0.707
0.849
0.879
0.926
0.809
2048
0.719
0.356
0.373
0.934
0.682
0.917
0.585
TabICL
8
0.892
0.152
0.722
0.863
0.884
0.927
0.818
16
0.752
0.312
0.448
0.919
0.699
0.957
0.655
PC (HCLT)
64
0.821
0.253
0.509
0.680
0.807
0.698
0.596
64
0.657
0.434
0.192
0.846
0.604
0.599
0.339
MLP (CE only)
–
0.844
0.284
0.562
–
–
–
–
–
0.707
0.528
0.222
–
–
–
–
XGBoost
500
0.858
0.205
0.650
–
–
–
–
500
0.737
0.329
0.404
–
–
–
–
TabFM
4
0.896
0.142
0.738
–
–
–
–
8
0.752
0.311
0.450
–
–
–
–

of the cost of Gibbs sampling when categorical data becomes involved. With only six mixed-type datasets, these
differences are only indicative.

4.6
Limitations of the evaluation

We point out the current limitations of the empirical study. Scope: The empirical study is not complete in terms of
methods that are compared. Many more methods from literature or different architectures for the methods present (e.g
the specific type of PC used) could be added. However, we believe we chose a representative subset of methods from 4
different families of joint modeling methods that are close to state-of-the-art on generation or prediction. Moreover,
some of the joint modeling methods we present here have not been proposed or studied before, which is why we regard
this study a first step towards a more complete empirical evaluation of joint modeling methods instead of a complete
benchmark. Aggregation: Scores are interquartile means over datasets with bootstrap intervals over datasets. With
five datasets in UCI-mixed and six in CC18-mixed these intervals are wide, and several ’joint-vs-pair’ verdicts have
bootstrap probabilities between 0.4 and 0.7, so differences of a few hundredths of a score should not be over-interpreted.
Normalising per dataset is also unstable when the real data barely beats the floor on a metric (for instance wNMIS
on tic-tac-toe, where real data and the fully factorised sampler differ by 0.006), which can push a dataset’s score far
outside [0, 1]. Scores: label dependence is measured only through MLE, which reflects whether a classifier trained on
the synthetic data transfers to real data, not directly whether the generated labels follow the real conditional distribution.
A class-conditional two-sample test would measure that more directly. Hyperparameters: no method was tuned
per dataset (Section 4.1) but mostly uses default hyperparameters. This favours methods whose defaults were tuned
on similar data. Tasks not covered: out-of-distribution detection and adversarial robustness, which motivate JEMs
(see [Grathwohl et al., 2019]), are not part of this study and the joint models were only evaluated on classification
datasets, not regression. Cost: The way we measure FLOPs is not exact due to computational constraints and because it
is nontrivial to validate the FLOP counters in general and relatively between methods. FLOPs are only a proxy for
compute (Section A). They miss memory-bound work, and they do not show the effect of parallelization. For example,
every SGLD step in JEM-SGLD is counted, but these steps run sequentially. JEM-ED may use the same amount of
counted flops on its negative particles, but run this compute in parallel, which can speed up execution.

5
Conclusion

We asked what the best and most efficient way is to obtain one model that both classifies and generates tabular data,
and whether one model is ever worth it compared with two specialists. We compared joint models from four families:
energy-based models, probabilistic circuits, tabular foundation models and tabular diffusion models. Some of these
joint modeling methods were based on existing adjustments and techniques, though have never been introduced or
evaluated before this work. We evaluated all joint modeling methods’ performance on 29 classification datasets along a
budget hyperparameter that we chose, scoring prediction and generation per dataset between a trivial floor and real data.

Which joint model at which budget
On smaller training datasets from CC18, the smallest probabilistic circuit is
the best joint model on lower FLOP budgets and from there on TabICL, a tabular foundation model that generates
column by column with its own predictive distributions, is the best based on overall score. On the larger UCI-mixed
tables, we see the same pattern. Looking at prediction and generation separately, TabICL is the best classifier among
the joint models on both small and large tables, while XGBoost is the cheapest strong classifier overall. For generation

17
```

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 017: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 018

```text
Joint Classification and Generation on Tabular Data

the answer depends on the size of the training dataset: the foundation models are the best generators on small tables,
whereas on large tables the probabilistic circuit is the most efficient generator and a diffusion model the best one when
compute is plentiful.

Joint models versus pairs
A joint model is rarely preferable to two separate models. It beats every pair only on small
tables at medium budgets, where TabICL is both the best generator and classifier. In all other cases a pair showed itself
to be at least as good. The best pair often keeps the generator of a joint model and adds a cheap separate classifier such
as XGBoost, which improves prediction at little extra cost. A single model remains preferable mainly where its other
benefits matter: one set of weights and a classifier that is consistent with its generator.

How the families differ
The tabular foundation models are the strongest joint classifiers and the strongest generators
on small training tables. On large tables their limited context holds them back as generators. The diffusion models are
among the best generators on large tables but weak classifiers, and there their classifier and generator need different
amounts of training. The probabilistic circuit is a cheap and strong generator, provided its capacity matches the size of
the data. The energy-based models are competitive classifiers whose generative term seems to act as a regulariser, but
are weak generators of numerical features in terms of especially C2ST-XGB. Within this family, energy discrepancy
reaches the quality of SGLD training at up to two orders of magnitude fewer training FLOPs.

Author contributions

Tim d’Hondt designed the study, implemented experiments and wrote the paper. Oleksii Furman designed the study,
implemented experiments. Jan Por˛eba and Damian Kwolek implemented experiments. Mykola Pechenizkiy and Maciej
Zieba supervised the project.

Acknowledgments

Oleksii Furman and Maciej Zi˛eba’s work was supported by the National Science Centre (Poland) Grant No.
2024/55/B/ST6/02100.

This work was partly supported by H2020 SmartChange project, funded within EU’s Horizon Europe research program
(GA No. 101080965) and EMDAIR exploratory project VACE.

We gratefully acknowledge Polish high-performance computing infrastructure PLGrid (HPC Center: ACK Cyfronet
AGH) for providing computer facilities and support within computational grant no. PLG/2026/019381

References

Kjersti Aas, Martin Jullum, and Anders Løland. Explaining individual predictions when features are dependent: More

accurate approximations to Shapley values. Artificial Intelligence, 298:103502, 2021.

Rishabh Agarwal, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, and Marc G. Bellemare. Deep reinforcement

learning at the edge of the statistical precipice. In Advances in Neural Information Processing Systems, volume 34,
2021.

Bernd Bischl, Giuseppe Casalicchio, Matthias Feurer, Pieter Gijsbers, Frank Hutter, Michel Lang, Rafael G. Mantovani,

Jan N. van Rijn, and Joaquin Vanschoren. OpenML benchmarking suites. In Proceedings of the Neural Information
Processing Systems Track on Datasets and Benchmarks, 2021.

Vadim Borisov, Kathrin Seßler, Tobias Leemann, Martin Pawelczyk, and Gjergji Kasneci. Language models are realistic

tabular data generators. In International Conference on Learning Representations, 2023.

Glenn W. Brier. Verification of forecasts expressed in terms of probability. Monthly Weather Review, 78(1):1–3, 1950.

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D. Kaplan, Prafulla Dhariwal, Arvind Neelakantan,

Pranav Shyam, Girish Sastry, Amanda Askell, et al. Language models are few-shot learners. In Advances in Neural
Information Processing Systems, volume 33, pages 1877–1901, 2020.

Tianqi Chen and Carlos Guestrin. XGBoost: A scalable tree boosting system. In Proceedings of the 22nd ACM SIGKDD

International Conference on Knowledge Discovery and Data Mining, 2016.

YooJung Choi, Antonio Vergari, and Guy Van den Broeck. Probabilistic circuits: A unifying framework for tractable

probabilistic models. Technical report, University of California, Los Angeles, 2020.

18
```

## PDF Page 019

```text
Joint Classification and Generation on Tabular Data

C. K. Chow and C. N. Liu. Approximating discrete probability distributions with dependence trees. IEEE Transactions

on Information Theory, 14(3):462–467, 1968.

Lingxi Cui, Huan Li, Ke Chen, Lidan Shou, and Gang Chen. Tabular data augmentation for machine learning: Progress

and prospects of embracing generative AI. arXiv preprint arXiv:2407.21523, 2024.

Yilun Du and Igor Mordatch. Implicit generation and modeling with energy based models. In Advances in Neural

Information Processing Systems, volume 32, 2019.

Yonatan Geifman and Ran El-Yaniv. Selective classification for deep neural networks. In Advances in Neural

Information Processing Systems, 2017.

Will Grathwohl, Kuan-Chieh Wang, Jörn-Henrik Jacobsen, David Duvenaud, Mohammad Norouzi, and Kevin Swersky.

Your classifier is secretly an energy based model and you should treat it like one. arXiv preprint arXiv:1912.03263,

2019.

Will Grathwohl, Jacob Jin Kelly, Milad Hashemi, Mohammad Norouzi, Kevin Swersky, and David Duvenaud. No

MCMC for me: Amortized sampling for fast and stable training of energy-based models. In International Conference
on Learning Representations, 2021a.

Will Grathwohl, Kevin Swersky, Milad Hashemi, David Duvenaud, and Chris Maddison. Oops I took a gradient:

Scalable sampling for discrete distributions. In International Conference on Machine Learning, pages 3831–3841,
2021b.

Chuan Guo, Geoff Pleiss, Yu Sun, and Kilian Q. Weinberger. On calibration of modern neural networks. In International

Conference on Machine Learning, 2017.

Geoffrey E Hinton. Training products of experts by minimizing contrastive divergence. Neural Computation, 14(8):

1771–1800, 2002.

Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. In Advances in Neural Information

Processing Systems, volume 33, pages 6840–6851, 2020.

Noah Hollmann, Samuel Müller, Katharina Eggensperger, and Frank Hutter. TabPFN: A transformer that solves small

tabular classification problems in a second. In International Conference on Learning Representations, 2023.

Noah Hollmann, Samuel Müller, Lennart Purucker, Arjun Krishnakumar, Max Körfer, Shi Bin Hoo, Robin Tibor

Schirrmeister, and Frank Hutter. Accurate predictions on small data with a tabular foundation model. Nature, 637
(8045):319–326, 2025. doi:10.1038/s41586-024-08328-6.

Emiel Hoogeboom, Didrik Nielsen, Priyank Jaini, Patrick Forré, and Max Welling. Argmax flows and multinomial

diffusion: Learning categorical distributions. In Advances in Neural Information Processing Systems, volume 34,
2021.

Sebastian Jäger, Arndt Allhorn, and Felix Bießmann. A benchmark for data imputation methods. Frontiers in Big Data,

4:693674, 2021. doi:10.3389/fdata.2021.693674.

Tero Karras, Miika Aittala, Timo Aila, and Samuli Laine. Elucidating the design space of diffusion-based generative

models. In Advances in Neural Information Processing Systems, volume 35, 2022.

Jacob Kelly, Richard Zemel, and Will Grathwohl. Directly training joint energy-based models for conditional synthesis

and calibrated prediction of multi-attribute data. arXiv preprint arXiv:2108.04227, 2021.

Diederik Kingma, Tim Salimans, Ben Poole, and Jonathan Ho. Variational diffusion models. Advances in neural

information processing systems, 34:21696–21707, 2021.

Weihao Kong, Erez Louidor Ilan, Shuxin Nie, Taman Narayan, Rajat Sen, Yichen Zhou, Deqing Fu, Samet Oymak, and

Abhimanyu Das. TabFM: A zero-shot foundation model for tabular data. arXiv preprint arXiv:2609.37959, 2026.

Akim Kotelnikov, Dmitry Baranchuk, Ivan Rubachev, and Artem Babenko. TabDDPM: Modelling tabular data with

diffusion models. In International Conference on Machine Learning, pages 17564–17579, 2023.

Yann LeCun, Sumit Chopra, Raia Hadsell, Marc’Aurelio Ranzato, and Fu Jie Huang. A tutorial on energy-based

learning. Predicting Structured Data, 1, 2006.

Alexander C. Li, Mihir Prabhudesai, Shivam Duggal, Ellis Brown, and Deepak Pathak. Your diffusion model is secretly

a zero-shot classifier. In Proceedings of the IEEE/CVF International Conference on Computer Vision, 2023.

Anji Liu and Guy Van den Broeck. Tractable regularization of probabilistic circuits. In Advances in Neural Information

Processing Systems, 2021.

Anji Liu, Honghua Zhang, and Guy Van den Broeck. Scaling up probabilistic circuits by latent variable distillation. In

International Conference on Learning Representations, 2023.

19
```

## PDF Page 020

```text
Joint Classification and Generation on Tabular Data

Weitang Liu, Xiaoyun Wang, John Owens, and Yixuan Li. Energy-based out-of-distribution detection. In Advances in

Neural Information Processing Systems, 2020.
Lorenzo Loconte, Antonio Mari, Gennaro Gala, Robert Peharz, Cassio de Campos, Erik Quaeghebeur, Gennaro Vessio,

and Antonio Vergari. What is the relationship between tensor factorizations and circuits (and how can we exploit it)?,
2025. URL https://arxiv.org/abs/2409.07953.
Junwei Ma, Apoorv Dankar, George Stein, Guangwei Yu, and Anthony Caterini. TabPFGen – tabular data generation

with tabPFN. arXiv preprint arXiv:2406.05216, 2024.
Samuel Müller, Noah Hollmann, Sebastian Pineda Arango, Josif Grabocka, and Frank Hutter. Transformers can do

Bayesian inference. In International Conference on Learning Representations, 2022.
Erik Nijkamp, Mitch Hill, Song-Chun Zhu, and Ying Nian Wu. Learning non-convergent non-persistent short-run

MCMC toward energy-based model. In Advances in Neural Information Processing Systems, volume 32, 2019.
Erik Nijkamp, Mitch Hill, Tian Han, Song-Chun Zhu, and Ying Nian Wu. On the anatomy of MCMC-based maximum

likelihood learning of energy-based models. In Proceedings of the AAAI Conference on Artificial Intelligence,
volume 34, pages 5272–5280, 2020.
Robert Peharz, Steven Lang, Antonio Vergari, Karl Stelzner, Alejandro Molina, Martin Trapp, Guy Van den Broeck,

Kristian Kersting, and Zoubin Ghahramani. Einsum networks: Fast and scalable learning of tractable probabilistic
circuits. In International Conference on Machine Learning, pages 7563–7574, 2020.
Hoifung Poon and Pedro Domingos. Sum-product networks: A new deep architecture. In Conference on Uncertainty in

Artificial Intelligence, pages 337–346, 2011.
Jingang Qu, David Holzmüller, Gaël Varoquaux, and Marine Le Morvan. TabICL: A tabular foundation model for

in-context learning on large data. arXiv preprint arXiv:2502.05564, 2025.
Annabelle Redelmeier, Martin Jullum, Kjersti Aas, and Anders Løland. MCCE: Monte Carlo sampling of valid and

realistic counterfactual explanations for tabular data. Data Mining and Knowledge Discovery, 2024.
Subham Sekhar Sahoo, Marianne Arriola, Yair Schiff, Aaron Gokaslan, Edgar Marroquin, Justin T. Chiu, Alexander

Rush, and Volodymyr Kuleshov. Simple and effective masked diffusion language models. In Advances in Neural
Information Processing Systems, 2024.
Davide Scassola, Dylan Ponsford, Adrián Javaloy, Sebastiano Saccani, Luca Bortolussi, Henry Gouk, and Antonio

Vergari. A sobering look at tabular data generation via probabilistic circuits. arXiv preprint arXiv:2603.23016, 2026.
Tobias Schröder, Zijing Ou, Yingzhen Li, and Andrew B Duncan. Training discrete energy-based models with energy

discrepancy. arXiv preprint arXiv:2307.07595, 2023a.
Tobias Schröder, Zijing Ou, Jen Lim, Yingzhen Li, Sebastian Vollmer, and Andrew Duncan. Energy discrepancies: a

score-independent loss for energy-based models. Advances in Neural Information Processing Systems, 36:45300–
45338, 2023b.
Tobias Schröder, Zijing Ou, Yingzhen Li, and Andrew B. Duncan. Energy-based modelling for discrete and mixed data

via heat equations on structured spaces. In Advances in Neural Information Processing Systems, volume 37, 2024.
arXiv:2412.01019.
Jiaxin Shi, Kehang Han, Zhe Wang, Arnaud Doucet, and Michalis K. Titsias. Simplified and generalized masked

diffusion for discrete data. In Advances in Neural Information Processing Systems, 2024.
Juntong Shi, Minkai Xu, Harper Hua, Hengrui Zhang, Stefano Ermon, and Jure Leskovec. TabDiff: a mixed-type

diffusion model for tabular data generation. In International Conference on Learning Representations, 2025.
Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan, and Surya Ganguli. Deep unsupervised learning using

nonequilibrium thermodynamics. In International Conference on Machine Learning, pages 2256–2265, 2015.
Yang Song and Diederik P Kingma. How to train your energy-based models. arXiv preprint arXiv:2101.03288, 2021.
Yang Song, Jascha Sohl-Dickstein, Diederik P. Kingma, Abhishek Kumar, Stefano Ermon, and Ben Poole. Score-

based generative modeling through stochastic differential equations. In International Conference on Learning
Representations, 2021.
Tijmen Tieleman. Training restricted Boltzmann machines using approximations to the likelihood gradient. In

Proceedings of the 25th International Conference on Machine Learning, pages 1064–1071, 2008.
Boris van Breugel and Mihaela van der Schaar. Position: Why tabular foundation models should be a research priority.

In International Conference on Machine Learning, 2024.
Max Welling and Yee Whye Teh. Bayesian learning via stochastic gradient Langevin dynamics. In Proceedings of the

28th International Conference on Machine Learning, pages 681–688, 2011.

20
```

## PDF Page 021

```text
Joint Classification and Generation on Tabular Data

Lei Xu, Maria Skoularidou, Alfredo Cuesta-Infante, and Kalyan Veeramachaneni. Modeling tabular data using

conditional GAN. In Advances in Neural Information Processing Systems, 2019.

Xiulong Yang and Shihao Ji. JEM++: Improved techniques for training JEM. In Proceedings of the IEEE/CVF

International Conference on Computer Vision, pages 6494–6503, 2021.

Xiulong Yang, Qing Su, and Shihao Ji. Towards bridging the performance gaps of joint energy-based models. In

Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 15732–15741, 2023.

Hengrui Zhang, Jiani Zhang, Balasubramaniam Srinivasan, Zhengyuan Shen, Xiao Qin, Christos Faloutsos, Huzefa

Rangwala, and George Karypis. Mixed-type tabular data synthesis with score-based diffusion in latent space. In
International Conference on Learning Representations, 2024.

A
Cost accounting details

We report the cost of every method in FLOPs and in wall-clock time.

We count the FLOPs of every run with our own counter which we will describe below.

A.1
Counting FLOPs

We count all floating-point arithmetic that a run executes, in the forward and in the backward pass. Matrix products and
attention count two FLOPs per multiply-accumulate. Every other floating-point operation counts one FLOP per output
element: additions, multiplications, activations, exponentials and logarithms, normalisations and optimiser updates.
Reductions, such as a sum over a dimension, count one FLOP per input element. We do not count data movement
(copies, gathers, reshapes, concatenations and type casts), random-number generation, comparisons, integer arithmetic,
or preprocessing outside the framework, such as the quantile transformation in scikit-learn. Every run has three phases,
fitting, prediction and sampling, which we count separately. We note that elementwise operations make up less than 2%
of the FLOPs of every method, except the small PCs, whose sum layers are surrounded by exponentials and logarithms
(about 9% at 64 units).

JAX
The energy-based models, the MLP and the PC are written in JAX, and all their computation runs inside
compiled (jit) functions. During a run, our counter wraps every compiled function. The first time a function is called
with given input shapes, the counter traces it to JAX’s intermediate representation (the jaxpr). The jaxpr contains the
forward and the backward pass exactly as they are handed to the compiler, and the counter counts every operation in it
at its full shape. It then adds this count each time the function is called. Loops are handled at two levels. A Python loop
that calls a compiled function, such as the training loop over updates or the sampling loop over steps, is counted through
the number of calls. A loop inside a compiled function (scan) is counted as its body times its number of iterations, and
a conditional as its more expensive branch. Vectorised code, such as an operation mapped over a batch with vmap,
appears in the jaxpr as one operation on the batched arrays, so it is counted at its full batched shape. Matrix products
are the dot_general and convolution operations of the jaxpr, at two FLOPs per multiply-accumulate. Elementwise
operations are counted from the jaxpr’s arithmetic primitives on floating-point arrays, at one FLOP per output element:
addition, subtraction, multiplication, division, negation, absolute value, maximum, minimum, squares, reciprocals,
powers, rounding, and the transcendental functions (exponential, logarithm, log1p, tanh, the logistic function, square
roots, the error function and others). Reductions (sums, maxima, minima, products, cumulative sums and argmax)
count one FLOP per input element, and scatter-adds one per added element. Comparisons, selections, sign functions,
sorting and indexing are not counted.

PyTorch
The foundation models and the diffusion models run in PyTorch. Here the counter is a dispatch mode
that sees every elementary (ATen) operation that actually executes, forward and backward, at its real shape. Because
it records operations as they run, Python loops (over epochs, sampling steps or generated columns) are counted
automatically, and a batched operation is counted with all of its elements: a batched matrix product counts the multiply-
accumulates of every matrix in the batch. Fused kernels are split into their parts. Fused attention counts as its two matrix
products, and a fused elementwise kernel, such as softmax or layer normalisation, counts as the elementary operations
it consists of, so that both frameworks count the same arithmetic. Elementwise operations are recognised by PyTorch’s
own tags. Every operation tagged as pointwise (additions, multiplications, activations such as ReLU, GELU and SiLU,
exponentials, logarithms, square roots and the like) counts one FLOP per floating-point output element. Every operation
tagged as a reduction (sums, means, maxima and the like) counts one FLOP per input element. Fused kernels count a
fixed number of FLOPs per input element, equal to the number of elementary operations they consist of: for example 5
for softmax, 4 for logsumexp, 8 for layer normalisation (14 in its backward pass) and 12 per parameter for the fused

21
```

## PDF Page 022

```text
Joint Classification and Generation on Tabular Data

Adam update. Operations on integer tensors are not counted. Every operation of the reported runs falls into one of these
groups. None of the models uses custom GPU kernels or torch.compile, which the counter would not see.

CPU
XGBoost runs as compiled C++ code on the CPU, outside both frameworks. We counted the floating-point
instructions it executes with the opcode-mix tool of DynamoRIO, which counts every instruction as it is executed, so
loops are included. Additions, subtractions, multiplications, divisions, minima, maxima and square roots count once per
element. A vectorised (SIMD) instruction counts once per lane, and a fused multiply-add counts twice. Comparisons
are not counted. On a CPU there is no separate class of elementwise operations: every arithmetic instruction counts,
whether it is part of a gradient computation, a histogram sum or a split gain. Functions such as the exponential and
the logarithm in XGBoost’s loss are computed in software from these instructions, and are counted through them.
We counted XGBoost 3.2.0 in this way on 37 synthetic tables (500–8,000 rows, 1–40 features, 2–8 classes, 0–50%
categorical features) with the benchmark’s settings. From these counts we fitted a cost model, which gives the cost of
every XGBoost run. One fit costs

17.6 S Bnum + 69 S Bcat + 1.0 T n d log2(1 + S/T) + 22 R o (n + nval)

FLOPs, with S split nodes and T trees read off the fitted model, R boosting rounds, o outputs per round (c classes, or 1
for binary tasks), Bnum histogram bins summed over the numerical features and Bcat levels summed over the categorical
features. Prediction costs ntest(1.6 T + 4.2 o). The model reproduces the counted FLOPs within ±13% on the synthetic
tables, and within 0.75–1.01× on three held-out real tables.

B
Reference rows

Table 5: Reference values that define 0 and 1 of the prediction and generation scores (interquartile mean over the suite’s
datasets of the per-dataset mean over 5 seeds). Class prior: predicts the training-split class frequencies p(y) for every
row (AUROC = 0.5 by construction). Fully factorised: every column, the label included, sampled independently from
its training-split marginal. Real data: a sample of training rows of the size of the test split.

Class prior
Fully factorised
Real data
Suite
Acc
Brier
NLL
wNMIS
C2ST-XGB
MLE
wNMIS
C2ST-XGB
MLE

UCI-mixed
0.729
0.388
0.576
0.804
0.019
0.505
0.994
0.996
0.865
OpenML-CC18
0.572
0.522
0.828
0.891
0.226
0.520
0.976
0.971
0.865
CC18 numerical
0.549
0.534
0.891
0.844
0.111
0.523
0.974
0.973
0.891
CC18 mixed
0.619
0.495
0.791
0.941
0.604
0.511
0.980
0.965
0.741

Notably, the fully factorised sampler is not a weak floor on every metric: on the small, mostly categorical CC18-
mixed tables it already reaches a C2ST-XGB of 0.60 and a wNMIS of 0.94, because these tables have few and weak
dependencies, so the room between floor and ceiling is small there and the normalised scores of that subset are noisier.
Its MLE is close to chance on every suite, as expected from labels that are independent of the features. The real-data
MLE (0.74–0.89) is the AUROC that an XGBoost classifier reaches when trained on a real sample of the same size as
the synthetic tables.

C
Energy-based samplers for the foundation models

This section shows an ablation study where we compare the chain rule based sampler for foundation models with energy
based sampling as proposed in [Ma et al., 2024]. Table Table 7 compares generative performance of these 2 sampling
strategies for TabPFN and TabICL.

TabPFGen [Ma et al., 2024] reads TabPFN’s logits as a class-conditional energy E(x | y) = −f(x)[y] and samples it
with SGLD (step size 0.01, noise 0.1, with its best-batch selection), using a prompt of 500 training rows. We start its
chains from the same prior as the JEM samplers (standard normal numerical features, uniformly drawn category levels)
instead of from noised training rows, so that no sample is seeded with real records, and resample every categorical
feature exactly from its enumerated conditional every 10 steps (Metropolis-within-Gibbs for features with at least 50
levels). TabICL-Gen applies the same sampler and settings to a differentiable re-implementation of TabICL’s forward
pass (verified against the package’s predictions to 2 · 10−6), with 2 ensemble members, a prompt of at most 2,048 rows
and 200 steps.

We find that neither of the two energy-based samplers seems to pull a chain from the prior towards the data manifold
within the sampling budget: C2ST-XGB is 0.001 on UCI-mixed and 0.10–0.18 on CC18, and the generation score

22
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 022. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 5

| Suite | Class prior<br>Acc Brier NLL | Fully factorised<br>wNMIS C2ST-XGB | MLE | wNMIS | Real data<br>C2ST-XGB | MLE |
| --- | --- | --- | --- | --- | --- | --- |
| UCI-mixed<br>OpenML-CC18<br>CC18 numerical<br>CC18 mixed | 0.729 0.388 0.576<br>0.572 0.522 0.828<br>0.549 0.534 0.891<br>0.619 0.495 0.791 | 0.804 0.019<br>0.891 0.226<br>0.844 0.111<br>0.941 0.604 | 0.505<br>0.520<br>0.523<br>0.511 | 0.994<br>0.976<br>0.974<br>0.980 | 0.996<br>0.971<br>0.973<br>0.965 | 0.865<br>0.865<br>0.891<br>0.741 |

## PDF Page 023

```text
Joint Classification and Generation on Tabular Data

Table 6: Headline scores with 95% bootstrap intervals over datasets (2,000 resamples; interquartile mean of the
per-dataset scores, at the best budgets of Table 2). With five datasets, the UCI-mixed intervals are wide.

UCI-mixed (5 datasets)
OpenML-CC18 (24 datasets)
Method
Budget
Pred.
Gen.
Overall
Budget
Pred.
Gen.
Overall

Energy-based models
JEM-ED
2
0.476 [0.26, 0.67]
0.481 [0.33, 0.66]
0.478 [0.32, 0.64]
64
0.495 [0.25, 0.75]
0.610 [0.45, 0.74]
0.550 [0.39, 0.69]
JEM-SGLD
10
0.372 [0.19, 0.55]
0.434 [0.32, 0.57]
0.402 [0.25, 0.56]
10
0.544 [0.34, 0.74]
0.603 [0.49, 0.71]
0.573 [0.44, 0.69]
TabED-joint
2
0.419 [0.17, 0.63]
0.459 [0.26, 0.64]
0.438 [0.22, 0.61]
128
0.522 [0.32, 0.71]
0.522 [0.33, 0.73]
0.522 [0.38, 0.67]
Tabular diffusion models
TabDiff
2000
0.277 [0.11, 0.58]
0.858 [0.83, 0.88]
0.488 [0.30, 0.71]
8000
0.447 [0.28, 0.64]
0.690 [0.53, 0.85]
0.555 [0.44, 0.69]
TabSyn
1250
0.415 [0.18, 0.65]
0.861 [0.76, 0.92]
0.598 [0.37, 0.77]
1250
0.533 [0.31, 0.76]
0.843 [0.78, 0.90]
0.670 [0.51, 0.79]
Tabular foundation models
TabPFN
4096
0.476 [0.25, 0.67]
0.813 [0.75, 0.90]
0.622 [0.43, 0.77]
4096
0.636 [0.46, 0.79]
0.920 [0.88, 0.95]
0.765 [0.65, 0.86]
TabICL
1
0.497 [0.29, 0.70]
0.836 [0.77, 0.89]
0.644 [0.47, 0.79]
16
0.668 [0.48, 0.83]
0.934 [0.88, 0.96]
0.790 [0.66, 0.89]
Probabilistic circuits
PC (HCLT)
4096
0.458 [0.25, 0.62]
0.870 [0.79, 0.90]
0.631 [0.46, 0.74]
64
0.416 [0.26, 0.62]
0.676 [0.61, 0.76]
0.531 [0.41, 0.67]
Single-task references
MLP (CE only)
–
0.461 [0.27, 0.64]
–
–
–
0.483 [0.22, 0.74]
–
–
XGBoost
25
0.487 [0.27, 0.65]
–
–
500
0.597 [0.41, 0.77]
–
–
TabFM
32
0.511 [0.30, 0.72]
–
–
4
0.684 [0.49, 0.85]
–
–

Table 7: Generation from TabPFN and TabICL with their own column-by-column generators (used in the main text)
and with energy-based samplers that read the classifier’s logits as a class-conditional energy, at the best budget.

Suite
Model
Sampler
wNMIS
C2ST-XGB
MLE
Gen.
sample TFLOP
sample s

UCI-mixed
TabPFN@1024
column-by-column
0.979
0.547
0.837
0.783
297
34.9
TabPFN@1024
TabPFGen (energy, prior start)
0.814
0.001
0.753
0.241
4,080
268
TabICL@16
column-by-column
0.981
0.645
0.840
0.825
305
17.8
TabICL@16
TabICL-Gen (energy, prior start)
0.811
0.001
0.707
0.230
3.3×104
4,293

OpenML-CC18
TabPFN@1024
column-by-column
0.970
0.881
0.846
0.911
17.1
12.5
TabPFN@1024
TabPFGen (energy, prior start)
0.904
0.104
0.799
0.279
58.3
28.3
TabICL@16
column-by-column
0.968
0.883
0.833
0.934
15
4.15
TabICL@16
TabICL-Gen (energy, prior start)
0.906
0.181
0.815
0.352
895
75.2

is 0.23–0.35, against 0.78–0.93 for the column-by-column generators of the same models, which also cost 3–108×
fewer sampling FLOPs. We note that when the chains are started from noised training rows, as published in [Ma et al.,
2024], TabPFGen reached a C2ST-XGB of 0.63 on CC18 in an earlier run of our benchmark, but its samples are then
very close to real records from the training data, which is not what we desire from a generator and would be an unfair
comparison to other methods in this study.

D
Datasets

UCI-mixed
Table 8 lists the five UCI classification datasets with their feature types, as used by our loader. Four of
them contain numerical and categorical features. MAGIC is purely numerical. For Diabetes, the target is binarised
(readmitted or not) and the 26 categorical features with the most levels are kept. The training splits (64% of the rows)
range from 7,891 rows (Online Shoppers) to 65,130 rows (Diabetes).

Table 8: UCI datasets used in this work. #num / #cat: numerical / categorical input features (target excluded). Type:
which feature types the dataset contains.

Dataset
UCI ID
Rows
#num
#cat
Classes
Type

Adult
2
48,842
6
8
2
both
Default of credit card clients
350
30,000
14
9
2
both
Diabetes 130-US hospitals
296
101,766
9
26
2
both
MAGIC gamma telescope
159
19,020
10
0
2
numerical
Online Shoppers purchasing intention
468
12,330
10
7
2
both

OpenML-CC18
Table 9 lists the 24 CC18 datasets with their feature types, as recorded in OpenML’s feature metadata
and used by our loader. The 18 numerical datasets are the purely numerical selection of Ma et al. [2024]. The remaining
6 datasets are all CC18 datasets with categorical features that satisfy the same constraints (≤2,000 rows, ≤100

23
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 023. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 6

| UCI-mixed (5 datasets)<br>Method Budget Pred. Gen. |  | Overall | Budget | OpenML-CC18 (24 datasets)<br>Pred. Gen. Overall |  |
| --- | --- | --- | --- | --- | --- |
| Energy-based models |  |  |  |  |  |
| JEM-ED 2 0.476 [0.26, 0.67]<br>JEM-SGLD 10 0.372 [0.19, 0.55]<br>TabED-joint 2 0.419 [0.17, 0.63] | 0.481 [0.33, 0.66]<br>0.434 [0.32, 0.57]<br>0.459 [0.26, 0.64] | 0.478 [0.32, 0.64]<br>0.402 [0.25, 0.56]<br>0.438 [0.22, 0.61] | 64<br>10<br>128 | 0.495 [0.25, 0.75]<br>0.544 [0.34, 0.74]<br>0.522 [0.32, 0.71] | 0.610 [0.45, 0.74] 0.550 [0.39, 0.69]<br>0.603 [0.49, 0.71] 0.573 [0.44, 0.69]<br>0.522 [0.33, 0.73] 0.522 [0.38, 0.67] |
| Tabular diffusion models |  |  |  |  |  |
| TabDiff 2000 0.277 [0.11, 0.58]<br>TabSyn 1250 0.415 [0.18, 0.65] | 0.858 [0.83, 0.88]<br>0.861 [0.76, 0.92] | 0.488 [0.30, 0.71]<br>0.598 [0.37, 0.77] | 8000<br>1250 | 0.447 [0.28, 0.64]<br>0.533 [0.31, 0.76] | 0.690 [0.53, 0.85] 0.555 [0.44, 0.69]<br>0.843 [0.78, 0.90] 0.670 [0.51, 0.79] |
| Tabular foundation models |  |  |  |  |  |
| TabPFN 4096 0.476 [0.25, 0.67]<br>TabICL 1 0.497 [0.29, 0.70] | 0.813 [0.75, 0.90]<br>0.836 [0.77, 0.89] | 0.622 [0.43, 0.77]<br>0.644 [0.47, 0.79] | 4096<br>16 | 0.636 [0.46, 0.79]<br>0.668 [0.48, 0.83] | 0.920 [0.88, 0.95] 0.765 [0.65, 0.86]<br>0.934 [0.88, 0.96] 0.790 [0.66, 0.89] |
| Probabilistic circuits |  |  |  |  |  |
| PC (HCLT) 4096 0.458 [0.25, 0.62] | 0.870 [0.79, 0.90] | 0.631 [0.46, 0.74] | 64 | 0.416 [0.26, 0.62] | 0.676 [0.61, 0.76] 0.531 [0.41, 0.67] |
| Single-task references |  |  |  |  |  |
| MLP (CE only) – 0.461 [0.27, 0.64] | – | – | – | 0.483 [0.22, 0.74] | – – |
| XGBoost 25 0.487 [0.27, 0.65] | – | – | 500 | 0.597 [0.41, 0.77] | – – |
| TabFM 32 0.511 [0.30, 0.72] | – | – | 4 | 0.684 [0.49, 0.85] | – – |

### Detected grid for Table 7

| Suite | Model | Sampler | wNMIS | C2ST-XGB | MLE | Gen. | sample TFLOP | sample s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UCI-mixed | TabPFN@1024<br>TabPFN@1024<br>TabICL@16 | column-by-column<br>TabPFGen (energy, prior start)<br>column-by-column | 0.979<br>0.814<br>0.981 | 0.547<br>0.001<br>0.645 | 0.837<br>0.753<br>0.840 | 0.783<br>0.241<br>0.825 | 297<br>4,080<br>305 | 34.9<br>268<br>17.8 |
|  | TabICL@16 | TabICL-Gen (energy, prior start) | 0.811 | 0.001 | 0.707 | 0.230 | 3.3×104 | 4,293 |
| OpenML-CC18 | TabPFN@1024<br>TabPFN@1024<br>TabICL@16<br>TabICL@16 | column-by-column<br>TabPFGen (energy, prior start)<br>column-by-column<br>TabICL-Gen (energy, prior start) | 0.970<br>0.904<br>0.968<br>0.906 | 0.881<br>0.104<br>0.883<br>0.181 | 0.846<br>0.799<br>0.833<br>0.815 | 0.911<br>0.279<br>0.934<br>0.352 | 17.1<br>58.3<br>15<br>895 | 12.5<br>28.3<br>4.15<br>75.2 |

### Detected grid for Table 8

| Dataset | UCI ID | Rows | #num | #cat | Classes | Type |
| --- | --- | --- | --- | --- | --- | --- |
| Adult<br>Default of credit card clients<br>Diabetes 130-US hospitals<br>MAGIC gamma telescope<br>Online Shoppers purchasing intention | 2<br>350<br>296<br>159<br>468 | 48,842<br>30,000<br>101,766<br>19,020<br>12,330 | 6<br>14<br>9<br>10<br>10 | 8<br>9<br>26<br>0<br>7 | 2<br>2<br>2<br>2<br>2 | both<br>both<br>both<br>numerical<br>both |

## PDF Page 024

```text
Joint Classification and Generation on Tabular Data

features, ≤10 classes, no missing values). Three of them (cmc, credit-g, ilpd) contain both numerical and categorical
features, and three (analcatdata_dmft, car, tic-tac-toe) are purely categorical. Following Section 2, we call this subset
mixed-type. Integer-valued columns that OpenML types as numeric (e.g. the 1–5 attributes of balance-scale and the
word counts of analcatdata_authorship) are treated as numerical.

Table 9: OpenML-CC18 datasets used in this work. #num / #cat: numerical / categorical input features (target excluded).
Type: which feature types the dataset contains.

Dataset
OpenML ID
Rows
#num
#cat
Classes
Type

Numerical subset (18)
analcatdata_authorship
458
841
70
0
4
numerical
balance-scale
11
625
4
0
3
numerical
banknote-authentication
1462
1372
4
0
2
numerical
blood-transfusion-service-center
1464
748
4
0
2
numerical
climate-model-simulation-crashes
40994
540
20
0
2
numerical
diabetes (Pima)
37
768
8
0
2
numerical
kc2
1063
522
21
0
2
numerical
mfeat-fourier
14
2000
76
0
10
numerical
mfeat-karhunen
16
2000
64
0
10
numerical
mfeat-morphological
18
2000
6
0
10
numerical
mfeat-zernike
22
2000
47
0
10
numerical
pc1
1068
1109
21
0
2
numerical
pc3
1050
1563
37
0
2
numerical
pc4
1049
1458
37
0
2
numerical
qsar-biodeg
1494
1055
41
0
2
numerical
steel-plates-fault
40982
1941
27
0
7
numerical
vehicle
54
846
18
0
4
numerical
wdbc
1510
569
30
0
2
numerical

Mixed-type subset (6): numerical and categorical features
cmc
23
1473
2
7
3
both
credit-g
31
1000
7
13
2
both
ilpd
1480
583
9
1
2
both
purely categorical features
analcatdata_dmft
469
797
0
4
6
categorical
car
40975
1728
0
6
4
categorical
tic-tac-toe
50
958
0
9
2
categorical

E
Hyperparameters and implementation details

No method is tuned per dataset or per suite. Every method is swept along one hyperparameter that controls its
computational budget (its budget hyperparameter, Table 10). All of its other hyperparameters are held fixed across
suites, datasets, seeds and budgets, at the values listed below. For published methods these are the authors’ published
settings or the package defaults, unless stated otherwise. The hyperparameters of the energy-based models were set
once and are shared by all suites.

E.1
Budget grids

The headline budget is the published or default value where it lies on the grid and is underlined in table 10; it is used in
the sampler ablation (Section C), whereas table 2 reports each method at its best budget.

E.2
Software

The energy-based models, the MLP and the PC are our own implementations in JAX 0.6.2 with Equinox 0.13.6
and Optax 0.2.8. The foundation models use their official packages: tabpfn 2.0.3 with the TabPFN v2 classifier
and regressor weights, tabicl 2.2.0 with its default checkpoint, and tabfm 1.0.1 with its PyTorch backend and
v1.0.0 weights. XGBoost is xgboost 3.2.0, and preprocessing uses scikit-learn 1.6.1. For TabDiff and TabSyn we
vendor the model code from the authors’ repositories (TabDiff: commit 5ecdb33, MIT licence; TabSyn: commit
cb5ac0f, Apache-2.0) and drive it with our own training loop, which reproduces the upstream training scripts
(optimiser, schedules, EMA and checkpoint selection) on our preprocessed data. All runs use Python 3.11.

24
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 024. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 9

| Dataset OpenML ID Rows | #num | #cat | Classes | Type |
| --- | --- | --- | --- | --- |
| Numerical subset (18)<br>analcatdata_authorship 458 841<br>balance-scale 11 625<br>banknote-authentication 1462 1372<br>blood-transfusion-service-center 1464 748<br>climate-model-simulation-crashes 40994 540<br>diabetes (Pima) 37 768<br>kc2 1063 522<br>mfeat-fourier 14 2000<br>mfeat-karhunen 16 2000<br>mfeat-morphological 18 2000<br>mfeat-zernike 22 2000<br>pc1 1068 1109<br>pc3 1050 1563<br>pc4 1049 1458<br>qsar-biodeg 1494 1055<br>steel-plates-fault 40982 1941<br>vehicle 54 846<br>wdbc 1510 569 | 70<br>4<br>4<br>4<br>20<br>8<br>21<br>76<br>64<br>6<br>47<br>21<br>37<br>37<br>41<br>27<br>18<br>30 | 0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0<br>0 | 4<br>3<br>2<br>2<br>2<br>2<br>2<br>10<br>10<br>10<br>10<br>2<br>2<br>2<br>2<br>7<br>4<br>2 | numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical<br>numerical |
| Mixed-type subset (6): numerical and categorical features<br>cmc 23 1473<br>credit-g 31 1000<br>ilpd 1480 583 | 2<br>7<br>9 | 7<br>13<br>1 | 3<br>2<br>2 | both<br>both<br>both |
| purely categorical features<br>analcatdata_dmft 469 797<br>car 40975 1728<br>tic-tac-toe 50 958 | 0<br>0<br>0 | 4<br>6<br>9 | 6<br>4<br>2 | categorical<br>categorical<br>categorical |

## PDF Page 025

```text
Joint Classification and Generation on Tabular Data

Table 10: Budget hyperparameter and grid per method; the grids are the same on every suite. The headline (default)
budget is underlined; Table 2 instead reports each method at its best budget.

Method
Budget hyperparameter
Grid

JEM-ED
ED particles M
1, 2, 4, 8, 16, 32, 64, 128
JEM-SGLD
SGLD steps per update K
2, 5, 10, 20, 40
TabED-joint
ED particles M
1, 2, 4, 8, 16, 32, 64, 128
TabPFN
context rows (classifier and generator)
64, 128, 256, 512, 1024, 2048, 4096
TabICL
ensemble members (classifier and generator)
1, 2, 4, 8, 16
TabDiff
training epochs
500, 1000, 2000, 4000, 8000
TabSyn
latent-diffusion epochs (VAE fixed at 4000)
625, 1250, 2500, 5000, 10000
PC (HCLT)
units per variable KPC
64, 256, 1024, 2048, 4096

MLP
–
–
XGBoost
maximum boosting rounds
5, 10, 25, 100, 500
TabFM
ensemble members
1, 2, 4, 8, 32

E.3
Energy-based models and MLP

Network architecture and training
JEM-ED, JEM-SGLD, TabED-joint and the MLP share one network, which
follows the tabular EBM of Schröder et al. [2023a]. Each categorical column is one-hot encoded and mapped by
its own learned linear embedding to 4 dimensions. The embeddings are concatenated with the quantile-normalised
numerical features and fed to a fully connected network with two hidden layers of 512 units, Swish activations and no
normalisation layers. For JEM-ED, JEM-SGLD and the MLP, the output layer gives one logit per class, fθ(x), with
energy Eθ(x) = −log �

y exp fθ(x)[y]. TabED-joint receives the label as an additional categorical input column,
with its own embedding, and has a single output, the joint energy Eθ(x, y). All four methods train for 2,000 updates on
minibatches of 256 rows, drawn uniformly with replacement from the training split. None of them uses early stopping
or the validation split.

JEM-ED
We optimise with Adam with learning rate 5 · 10−4. The objective is equation 11 with α = 0.6 on the
cross-entropy term and weight 1 on the ED term. The perturbation kernel equation 5 uses tnum = 0.2, the standard
deviation of the Gaussian noise on numerical features, and tcat = 0.1, which keeps a categorical value with probability
e−0.1 ≈0.90. The offset is w = 0.5. It is added to the mean over the M particles (equation 6), so it is the same
stabilisation at every M; in the convention of Schröder et al. [2024], who add it to the sum, it corresponds to wM. The
budget hyperparameter is the number of particles M.

JEM-SGLD
Training follows Grathwohl et al. [2019], using Adam and their learning rate of 10−4. It uses persistent
contrastive divergence with a replay buffer of 1,000 particles. Every update draws one chain per example of the
minibatch from the buffer and restarts 5% of the drawn chains from the common prior (Section 3.1.1). Each chain then
runs K steps of the Langevin-within-Gibbs sampler and is written back to the buffer. Each step is an SGLD step on the
numerical features, x ←x −ϵ

2∇xEθ + √ϵ ξ with ϵ = 0.01 (noise standard deviation 0.1), followed by an exact Gibbs
sweep over the categorical columns. We depart from Grathwohl et al. [2019] in three ways: a buffer of 1,000 instead
of 10,000 particles; a Langevin step whose noise matches its step size instead of their step size 1 with noise standard
deviation 0.01 (following [Nijkamp et al., 2020]); and the Gibbs sweep. The budget hyperparameter is the number of
steps per update K.

TabED-joint
TabED-joint adopts the hyperparameters from JEM-ED: Adam with learning rate 5 · 10−4, tnum = 0.2,
tcat = 0.1, w = 0.5 and M particles as budget hyperparameter. The objective is ED on the joint energy Eθ(x, y)
alone, without a cross-entropy term. The label column is perturbed by the same uniform kernel as the other categorical
columns. The classifier is pθ(y | x) ∝exp(−Eθ(x, y)).

MLP
The MLP is trained with the cross-entropy loss only, using Adam with learning rate 10−3. It has no budget
hyperparameter.

Generation
All three energy-based models generate with the same sampler (Section 3.1.1): 200 Langevin-within-
Gibbs steps with SGLD step size 0.01 and an exact Gibbs sweep over all levels of every categorical column per step,
from the common prior. Each row’s label is then drawn from the model’s classifier pθ(y | x). For TabED-joint, the
sampler runs on the marginal energy −log �

c exp(−Eθ(x, c)), so every energy evaluation costs one forward pass per
class.

25
```

[EXTRACTION_LIMITATION: physical PDF page 025: 2 replacement/control and 0 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 025. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 10

| Method | Budget hyperparameter | Grid |
| --- | --- | --- |
| JEM-ED | ED particles M | 1, 2, 4, 8, 16, 32, 64, 128 |
| JEM-SGLD<br>TabED-joint | SGLD steps per update K<br>ED particles M | 2, 5, 10, 20, 40<br>1, 2, 4, 8, 16, 32, 64, 128 |
| TabPFN | context rows (classifier and generator) | 64, 128, 256, 512, 1024, 2048, 4096 |
| TabICL | ensemble members (classifier and generator) | 1, 2, 4, 8, 16 |
| TabDiff | training epochs | 500, 1000, 2000, 4000, 8000 |
| TabSyn | latent-diffusion epochs (VAE fixed at 4000) | 625, 1250, 2500, 5000, 10000 |
| PC (HCLT) | units per variable K<br>PC | 64, 256, 1024, 2048, 4096 |
| MLP<br>XGBoost | –<br>maximum boosting rounds | –<br>5, 10, 25, 100, 500 |
| TabFM | ensemble members | 1, 2, 4, 8, 32 |

## PDF Page 026

```text
Joint Classification and Generation on Tabular Data

E.4
Tabular foundation models

All foundation models are used with their publicly available pretrained weights.

TabPFN
We use the official implementation of TabPFN, the tabpfn package (version 2.0.3)3, with its
pretrained TabPFN v2 weights.
The package provides a classifier (TabPFNClassifier) and a regressor
(TabPFNRegressor). These are two separate models, each pretrained for its own task with its own weights.
The classifier half of the joint model uses only the classifier; the generator uses both.

Both halves are conditioned on a context of training rows, drawn uniformly at random without replacement from the
training split, separately for each seed. The context size is the budget hyperparameter (64 to 4,096 rows, Table 10). If
the training split is smaller, the whole split is used, which is the case for all 24 CC18 datasets at 2,048 and 4,096 rows,
for 18 of them at 1,024 rows and for 8 at 512 rows; the UCI training splits are larger than every budget. The points at
2,048 and 4,096 rows were run later, on one A100 (Section A). The classifier and the generator use the same context
size, but draw their rows independently. The generator’s context contains the label as an additional column.

The classifier is a single forward pass of the pretrained classifier with one ensemble member, on inputs standardised
with the mean and standard deviation of the context. It bypasses the package’s own preprocessing and ensembling, and
its class probabilities are the softmax of the logits. This differentiable forward pass is the one on which TabPFGen
builds [Ma et al., 2024], and its logits also define the energy in the sampler ablation (Section C). It is cheaper than the
package’s default prediction, which averages several ensemble members over its own preprocessing, and may be less
accurate.

The generator is TabPFN’s chain-rule construction (equation 10; Hollmann et al., 2025), in our implementation
(Section 3.1.3). Unlike the classifier, it calls TabPFNClassifier and TabPFNRegressor through the package’s
standard interface, with their own preprocessing and 8 ensemble members each. It generates as many rows as the test
split has, one column at a time, in schema order with the label last:

• The first column is drawn from its empirical distribution in the context. A column that is constant in the
context is copied.

• For every later column j, a model is fitted on the context, with columns 1, . . . , j −1 as inputs and column j
as target: the regressor for numerical columns and the classifier for categorical columns, including the label.
It then predicts column j for the rows generated so far, and one value per row is drawn from its predictive
distribution at temperature 1. For the regressor, this is TabPFN’s discretised distribution over target values.

• TabPFN v2 accepts at most 10 classes. Categorical columns with more levels are sampled hierarchically: first
one of at most 10 balanced groups of levels, then a level within that group.

TabICL
The classifier is TabICLClassifier with the whole training split as its context and the number of ensem-
ble members given by the budget hyperparameter. Categorical columns are passed as categorical columns of a data frame,
so that TabICL applies its own categorical preprocessing. The generator is the package’s TabICLUnsupervised
with the same number of ensemble members, fitted on a random subsample of at most 2,000 rows of the joint table
(features and label). It generates the columns in schema order with the label last, at temperature 1.

TabFM
TabFM is a single-task classifier in this study [Kong et al., 2026]. It runs with the PyTorch backend in single
precision (float32 instead of the package’s bfloat16 default), with the training split as its context and the number of
ensemble members given by the budget hyperparameter. Its default of 32 members is the headline budget.

E.5
Tabular diffusion models

TabDiff
TabDiff runs with the upstream architecture and training configuration [Shi et al., 2025]: AdamW with
learning rate 10−3 and no weight decay, batch size 4,096, a reduce-on-plateau schedule (patience 50 epochs, factor 0.9)
and an EMA of the weights with rate 0.997, applied once per epoch. The weight of the categorical loss is annealed
as upstream, and sampling uses 50 diffusion steps. Upstream keeps the best EMA checkpoint, but only considers
checkpoints after epoch 4,000. We keep this rule, so the budgets of 500 to 2,000 epochs use the final EMA weights and
the 4,000- and 8,000-epoch budgets the best EMA checkpoint.

TabSyn
TabSyn also runs with the upstream configuration [Zhang et al., 2024]. The VAE has 2 transformer layers,
token dimension 4, one attention head and factor 32, and is trained for 4,000 epochs with the β schedule from 10−2 to

3https://github.com/PriorLabs/TabPFN

26
```

## PDF Page 027

```text
Joint Classification and Generation on Tabular Data

Table 11: JEM-ED and JEM-SGLD along their budget hyperparameters (number of ED particles M, number of SGLD
steps per update K). Both share the backbone and the number of parameter updates. TFLOP: training FLOPs (1012); s:
measured training wall-clock in seconds (median, GH200). Accuracy and C2ST-XGB are interquartile means over
datasets of the per-dataset mean over 5 seeds.

UCI-mixed
CC18 numerical
CC18 mixed
Method
Budget
Acc
C2ST-XGB
TFLOP
s
Acc
C2ST-XGB
TFLOP
s
Acc
C2ST-XGB
TFLOP
s

JEM-ED
M = 1
0.854
0.132
1.7
19
0.844
0.367
1.7
7
0.723
0.736
1.7
17
M = 2
0.854
0.160
2.6
22
0.848
0.394
2.6
7
0.726
0.829
2.6
17
M = 4
0.854
0.139
4.4
25
0.848
0.406
4.3
6
0.726
0.848
4.3
20
M = 8
0.854
0.118
7.8
36
0.847
0.412
7.7
7
0.729
0.843
7.7
29
M = 16
0.854
0.098
14.8
70
0.849
0.424
14.5
7
0.728
0.835
14.6
54
M = 32
0.854
0.088
28.7
170
0.848
0.412
28.0
7
0.724
0.847
28.3
131
M = 64
0.854
0.083
56.5
550
0.847
0.424
55.2
7
0.723
0.854
55.8
424
M = 128
0.854
0.078
112.1
1928
0.847
0.434
109.6
8
0.721
0.851
110.8
1516

JEM-SGLD
K = 2
0.826
0.037
48.6
32
0.834
0.080
2.8
13
0.732
0.729
15.2
26
K = 5
0.828
0.100
118.7
35
0.841
0.236
4.6
13
0.719
0.804
35.3
27
K = 10
0.827
0.104
235.6
39
0.846
0.326
7.4
13
0.724
0.820
69.0
29
K = 20
0.829
0.106
469.9
47
0.847
0.430
13.1
13
0.720
0.879
136.2
33
K = 40
0.829
0.107
938.0
62
0.846
0.451
24.5
15
0.724
0.860
270.7
40

10−5 (factor 0.7); its final-epoch weights are used. The latent-diffusion MLP has hidden width 1,024 and stops early
after 500 epochs without improvement of its training loss. Both stages use Adam with learning rate 10−3, no weight
decay and batch size 4,096. Sampling uses the 50-step EDM sampler.

Diffusion classifiers
Both models classify a row by Bayes’ rule over their ELBOs (Section 3.1.2), estimated from
250 diffusion-time draws per row. The draws lie on a shared grid with a half-step offset and are the same for every class.
For TabDiff, which keeps the label column clean and therefore scores log p(x | y), the training class prior is added. For
TabSyn the label is inside the VAE latent, so the bound is joint and no prior is added.

E.6
Probabilistic circuit

The PC follows TabPC’s HCLT recipe [Scassola et al., 2026]. Its Chow–Liu tree is learned on the training split
from pairwise mutual information, with numerical columns discretised into 16 quantile bins for this estimate only,
and is rooted at its centre. Numerical columns have Gaussian leaves, with the standard deviation floored at 0.05,
and categorical columns, label included, have categorical leaves. Training uses RAdam with learning rate 0.1 and
batch size 512 for at most 200 epochs, with early stopping on the validation log-likelihood (patience 10) and the
learning rate multiplied by 0.85 when the validation log-likelihood plateaus. The classifier is the exact conditional
p(y | x) = p(x, y)/p(x), and samples are drawn by ancestral sampling.

E.7
XGBoost

XGBoost uses its native categorical splits and the package defaults otherwise (histogram trees, maximum depth 6,
learning rate 0.3). The budget hyperparameter is the maximum number of boosting rounds, and training stops early
when the validation log-loss has not improved for 20 rounds.

E.8
Reference rows

FF, the real-data row and the class prior (Section B) have no hyperparameters.

F
Training energy-based joint models: energy discrepancy versus SGLD

This appendix compares the two ways of training the energy-based joint models of Section 3.1.1 within one family:
JEM-ED and JEM-SGLD share the backbone and the number of parameter updates, and TabED-joint applies ED to the
full joint instead of the marginal.

Scaling with the budget hyperparameter
Table 11 and Figure 5 trace both JEMs along their budget hyperparameters.
Training FLOPs of JEM-ED grow linearly with M and are nearly identical across UCI-mixed and CC18 (1.7 TFLOP at

27
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 027. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

### Detected grid for Table 11

| Method | Budget | Acc | UCI-mixed<br>C2ST-XGB TFLOP |  | s | Acc | CC18 numerical<br>C2ST-XGB TFLOP |  | s | Acc | CC18 mixed<br>C2ST-XGB TFLOP |  | s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| JEM-ED | M = 1<br>M = 2<br>M = 4<br>M = 8<br>M = 16<br>M = 32<br>M = 64<br>M = 128 | 0.854<br>0.854<br>0.854<br>0.854<br>0.854<br>0.854<br>0.854<br>0.854 | 0.132<br>0.160<br>0.139<br>0.118<br>0.098<br>0.088<br>0.083<br>0.078 | 1.7<br>2.6<br>4.4<br>7.8<br>14.8<br>28.7<br>56.5<br>112.1 | 19<br>22<br>25<br>36<br>70<br>170<br>550<br>1928 | 0.844<br>0.848<br>0.848<br>0.847<br>0.849<br>0.848<br>0.847<br>0.847 | 0.367<br>0.394<br>0.406<br>0.412<br>0.424<br>0.412<br>0.424<br>0.434 | 1.7<br>2.6<br>4.3<br>7.7<br>14.5<br>28.0<br>55.2<br>109.6 | 7<br>7<br>6<br>7<br>7<br>7<br>7<br>8 | 0.723<br>0.726<br>0.726<br>0.729<br>0.728<br>0.724<br>0.723<br>0.721 | 0.736<br>0.829<br>0.848<br>0.843<br>0.835<br>0.847<br>0.854<br>0.851 | 1.7<br>2.6<br>4.3<br>7.7<br>14.6<br>28.3<br>55.8<br>110.8 | 17<br>17<br>20<br>29<br>54<br>131<br>424<br>1516 |
| JEM-SGLD | K = 2<br>K = 5<br>K = 10<br>K = 20<br>K = 40 | 0.826<br>0.828<br>0.827<br>0.829<br>0.829 | 0.037<br>0.100<br>0.104<br>0.106<br>0.107 | 48.6<br>118.7<br>235.6<br>469.9<br>938.0 | 32<br>35<br>39<br>47<br>62 | 0.834<br>0.841<br>0.846<br>0.847<br>0.846 | 0.080<br>0.236<br>0.326<br>0.430<br>0.451 | 2.8<br>4.6<br>7.4<br>13.1<br>24.5 | 13<br>13<br>13<br>13<br>15 | 0.732<br>0.719<br>0.724<br>0.720<br>0.724 | 0.729<br>0.804<br>0.820<br>0.879<br>0.860 | 15.2<br>35.3<br>69.0<br>136.2<br>270.7 | 26<br>27<br>29<br>33<br>40 |

## PDF Page 028

```text
Joint Classification and Generation on Tabular Data

UCI-mixed

20
40
CC18 numerical

CC18 mixed

2

20

0.16

JEM-ED
JEM-SGLD

0.4
1
2
4
8
16
32
64
128

0.875

40

4

4
8
16
32
64
128

0.14

1

0.850

0.12

8

10

2

C2ST-XGB

0.825

10

5
10
20
40

0.3

0.10

16
32
64
128

5

5

0.800

0.08

0.2

0.775

0.06

0.750

1

0.04

2

0.1

2

2

0.725

1013
1014
1015

1013
1014

1013
1014

Training FLOPs

Training FLOPs

Training FLOPs

Figure 5: Joint fidelity (C2ST-XGB) against training FLOPs for JEM-ED (varying M) and JEM-SGLD (varying K) on
the same backbone. Point labels give M or K.

M = 1 to 110–112 TFLOP at M = 128), because each update evaluates M+1 copies of the batch. Training FLOPs of
JEM-SGLD grow linearly with K but depend strongly on the data: on CC18-numerical they range from 2.8 to 24.5
TFLOP, whereas on the high-cardinality categorical features of UCI-mixed every Gibbs sweep costs one forward pass
per category level, and the same range of K spans 49 to 938 TFLOP.

The quality of JEM-ED is insensitive to M
The most consequential observation in Table 11 is that JEM-ED’s
accuracy is almost flat in M and its fidelity saturates early: C2ST-XGB on CC18-numerical rises from 0.37 at M = 1
to 0.41 at M = 8 and stays between 0.41 and 0.43, and on CC18-mixed it stays between 0.84 and 0.85 from M = 4.
On UCI-mixed, fidelity is even highest at M = 2 (0.160) and decreases for M ≥4; we do not yet have an explanation
for this and treat it as an open issue. JEM-SGLD, in contrast, needs K ≥10–20 steps before its fidelity is competitive:
at K = 2 its C2ST-XGB is 0.04 on UCI-mixed and 0.08 on CC18-numerical. Consequently, at matched training FLOPs
JEM-ED dominates JEM-SGLD over the whole budget range on UCI-mixed, where every JEM-ED point has a higher
C2ST-XGB than every JEM-SGLD point, and over the lower half of the range on the two CC18 suites (Figure 5). At
the top of the range on CC18, JEM-SGLD catches up (CC18-numerical, K = 20) or overtakes (CC18-numerical at
K = 40, CC18-mixed at K = 20).

Training cost at comparable quality
Since M barely matters for quality, the relevant comparison is JEM-ED at
a small M against JEM-SGLD at its default K = 20. At M = 4, JEM-ED uses 108× fewer training FLOPs than
JEM-SGLD on UCI-mixed (4.4 vs. 470 TFLOP), 3.1× fewer on CC18-numerical (4.3 vs. 13.1) and 32× fewer on
CC18-mixed (4.3 vs. 136), with higher accuracy on UCI-mixed (0.854 vs. 0.829) but lower fidelity on CC18-numerical
(C2ST-XGB 0.406 vs. 0.430) and CC18-mixed (0.848 vs. 0.879). At the default M = 32 the advantage shrinks to 16×
and 4.8× on UCI-mixed and CC18-mixed, and reverses on CC18-numerical, where JEM-ED (28.0 TFLOP) costs 2.1×
more than JEM-SGLD (13.1 TFLOP) because an input-gradient step costs two forward passes and a parameter update
three, so M+1 parallel training passes are not cheaper than K sequential input-gradient steps once M exceeds roughly
two thirds of K.

Wall-clock time
FLOPs and wall-clock tell different stories. On CC18-numerical JEM-ED trains in 6–8 s for every
M, about half the time of JEM-SGLD (13–15 s), because its M negatives are evaluated in parallel while SGLD’s K
steps are sequential. On the two suites with categorical features, however, the parallelism is lost: JEM-ED’s training
time grows from 19 s at M = 1 to 170 s at M = 32 and 1,928 s at M = 128 on UCI-mixed (JEM-SGLD: 32–62 s),
and between M = 32 and M = 128 it grows 11× for a 3.9× increase in FLOPs. Since the same objective is flat in
wall-clock on numerical data, this points to the current implementation of the categorical perturbation rather than to the
objective itself; for M ≤4 JEM-ED is faster than JEM-SGLD on every suite.

Quality of JEM-ED and JEM-SGLD
Table 2 compares the two JEMs at their best budgets (M = 2 and K = 10
on UCI-mixed, M = 64 and K = 10 on CC18). On UCI-mixed, JEM-ED is the better classifier on every predictive
metric: accuracy increases from 0.827 to 0.854, AUROC from 0.836 to 0.872, and the conditional NLL and ECE drop
from 0.481 to 0.342 and from 0.042 to 0.015. On CC18 the two are tied in accuracy (0.829 vs. 0.832) and AUROC
(0.894 vs. 0.893), but JEM-SGLD is markedly better calibrated (ECE 0.077 vs. 0.121, NLL 0.493 vs. 0.858). On the
generative side JEM-ED has the higher C2ST-XGB on both suites (0.160 vs. 0.104 on UCI-mixed and 0.587 vs. 0.483

28
```

[EXTRACTION_LIMITATION: physical PDF page 028: ROTATED_TEXT]

[EXTRACTION_LIMITATION: complex math on physical PDF page 028. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 029

```text
Joint Classification and Generation on Tabular Data

on CC18). In terms of the two scores, JEM-ED is ahead on both halves on UCI-mixed (prediction score 0.48 vs. 0.37,
generation score 0.48 vs. 0.43); on CC18 JEM-SGLD is the better classifier (0.54 vs. 0.50) and the two are equal as
generators (0.61 vs. 0.60). Since JEM-ED’s quality barely depends on M, these comparisons hold at small M, at a
fraction of JEM-SGLD’s training cost.

ED on the marginal or on the full joint
JEM-ED applies ED only to the marginal energy and trains the conditional
pθ(y | x) exactly with cross-entropy, whereas TabED-joint applies ED to the full joint, with the label as one more
perturbed column, as in Schröder et al. [2024]. Since both share every other setting, the difference between them
isolates the effect of the JEM factorisation equation 8. At their best budgets (Table 2), the JEM factorisation gives the
more accurate classifier (on UCI-mixed 0.854 vs. 0.833 and on CC18 0.829 vs. 0.820), the better generator (generation
score 0.48 vs. 0.46 and 0.61 vs. 0.52) and, most clearly, generated labels that depend more strongly on the features:
MLE is 0.811 vs. 0.797 on UCI-mixed and 0.821 vs. 0.740 on CC18. Training the full joint with ED, on the other hand,
gives the better-calibrated classifier on the small CC18 tables (Brier 0.257 vs. 0.277, ECE 0.068 vs. 0.121), so that its
prediction score is slightly higher there. Note that the same pattern of weaker label dependence appears for the PC, the
other joint model that treats the label as one more column (MLE 0.753 on CC18).

29
```
