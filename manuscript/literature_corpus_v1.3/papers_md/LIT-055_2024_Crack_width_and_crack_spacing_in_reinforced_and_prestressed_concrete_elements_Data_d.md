---
paper_id: "LIT-055"
original_filename: "2024 Crack Width and Crack Spacing in Reinforced and Prestressed Concrete Elements Data Description and Acquisition.pdf"
original_relative_path: "papers/2024 Crack Width and Crack Spacing in Reinforced and Prestressed Concrete Elements Data Description and Acquisition.pdf"
original_pdf_sha256: "9078ba7103edc7eed2aeb270f928d13fd87d8e7e7c4bfb21ecaa9bd52bced431"
title: "Crack width and crack spacing in reinforced and prestressed concrete elements: Data description and acquisition"
authors: "Anton van der Esch"
year: 2024
journal_or_conference: "Data in Brief"
doi: "10.1016/j.dib.2024.110305"
pdf_page_count: 17
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "LOCAL_METADATA_CANDIDATE"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
Data in Brief 54 (2024) 110305 

Contents lists available at ScienceDirect 

Data in Brief 

journal homepage: www.elsevier.com/locate/dib 

Data Article 

Crack width and crack spacing in reinforced 
and prestressed concrete elements: Data 
description and acquisition 

Anton van der Esch ∗, Rob Wolfs, Simon Wijte 

Department of the Built Environment, Eindhoven University of Technology, P.O. box 513, Eindhoven 5600 MB, 
the Netherlands 

a r t i c l e 
i n f o 

a b s t r a c t 

Existing databases containing measurements of crack width and 
spacing are usually limited in size and based on isolated experi- 
mental studies. These databases are used to develop new formulas 
to describe crack patterns in concrete structures. A database ob- 
tained from multiple sources of experimental programmes is re- 
quired to quantify the accuracy of those formulas. To this end, a 
database containing crack width and crack spacing measurements 
was created, based on 30 different experimental programs de- 
scribed in literature. The results of each program were described 
in .xlsx format and queried to a database (.csv) using Structured 
Query Language (SQL). The structural elements considered in the 
database are reinforced and prestressed ties, beams, and reinforced 
slabs with varying geometry, concrete and reinforcement properties. 
From the considered experimental programs, over twenty thousand 
data points were extracted using a systematic approach. The data 
points consist of the metadata, materials, structural element prepa- 
rations, test setups and measured crack widths and spacings. The 
database’s applied structure is robust and valuable: it can be imple- 
mented in subsequent research focussing on cracking in concrete, 
such as assessing existing formulas to describe the crack widths 
and spacings in concrete structures, or deriving new formulas, po- 
tentially improving the prediction of the remaining service life of 
concrete structures. 

Article history: 
Received 19 December 2023 
Revised 15 February 2024 
Accepted 4 March 2024 
Available online 14 March 2024 

Dataset link: Crack width and crack 
spacing in reinforced and prestressed 
concrete elements: database (Original data) 

Keywords: 
Crack pattern 
Database 
Experiments 
Reinforcing steel 
Prestressing steel 

© 2024 The Author(s). Published by Elsevier Inc. 
This is an open access article under the CC BY license 

( http://creativecommons.org/licenses/by/4.0/ ) 

∗Corresponding author. 

E-mail address: i.a.v.d.esch@tue.nl (A. van der Esch). 

https://doi.org/10.1016/j.dib.2024.110305 
2352-3409/© 2024 The Author(s). Published by Elsevier Inc. This is an open access article under the CC BY license 
( http://creativecommons.org/licenses/by/4.0/ ) 
```

## PDF Page 002

```text
2 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Speciﬁcations Table 

Subject 
Civil and Structural Engineering 
Speciﬁc subject area 
Crack width and crack spacing in reinforced and prestressed concrete 
structures, subjected to axial and bending loads. 
Data format 
Raw 
Type of data 
30 Tables saved as .xlsx, each representing an experimental program (EP). Each 
table is indicated as EPID_xx, where xx indicates the number of the 
experimental program. The database (.csv), indicated as 
00_Master_database.csv, was queried from the 30 tables using Structured 
Query Language (SQL). 
Data collection 
Numerical data presented in 30 publications could be straightforwardly 
implemented in the database. However, if data was presented in a graphical 
format, it was transformed into numerical data, ﬁltered and then implemented 
in the database. A detailed description of the procedure is included in the 
methods section of this paper. The resulting database contains 24297 data 
points from 494 tested structural elements, described in the publications. 
Data source location 
The database contains secondary data from 30 experimental programs 
performed in Australia, Canada, New Zealand, the United States and various 
European countries. A detailed overview of the locations and used sources is 
presented below: 

• EPID_01: Structural Laboratory, Portland Cement Association, United States 
[1] 
• EPID_02: Munich, Germany [2] 
• EPID_03: Munich, Germany [3] 
• EPID_04: Munich, Germany [4] 
• EPID_05: Cornell University, New York, United States [5] 
• EPID_06: Instituut TNO voor Bouwmaterialen en Bouwconstructies, the 
Netherlands [6] 
• EPID_07: Building Research Station [7] 
• EPID_08: National Swedish Building Research, Sweden [8] 
• EPID_09: University of Leeds, Leeds, United Kingdom [9] 
• EPID_10: Imperial College of Science and Technology, London, United 
Kingdom [10] 
• EPID_11: Universität Stuttgart, Stuttgart, Germany [11] 
• EPID_12: Universität Innsbruck, Innsbruck, Austria [12] 
• EPID_13: University of Manitoba, Winnipeg, Canada [13] 
• EPID_14: University of Canterbury, Christchurch, New Zealand [14] 
• EPID_15: University of Manitoba, Winnipeg, Canada [15] 
• EPID_16: University of Manitoba, Winnipeg, Canada [16] 
• EPID_17: University of Michigan, Department of Civil Engineering, Ann 
Arbor, United States [17] 
• EPID_18: École Polytechnique Fédérale de Lausanne, Lausanne, Switzerland 
[18–22] 
• EPID_19: Construction Materials Laboratory, École Polytechnique Fédérale 
de Lausanne, Lausanne, Switzerland [23] 
• EPID_20: Indian Institute of Science, India [24] 
• EPID_21: University of New South Wales, Australia [25 , 26] 
• EPID_22: Structural Laboratory, Memorial University of Newfoundland, 
Canada [27] 
• EPID_23: Heavy Structure Laboratory, University of New South Wales, 
Sydney, Australia [28] 
• EPID_24: Structures Laboratory, Polytechnic University of Madrid, Madrid, 
Spain [29–31] 
• EPID_25: Research Laboratory of Innovative Building Structures, Vilnius 
Gediminas Technical University, Vilnius, Lithuania [32 , 33] 
• EPID_26: Structures Laboratory, Eindhoven University of Technology, 
Eindhoven, the Netherlands [34] 
• EPID_27: Structures Laboratory, Polytechnic University of Madrid, Madrid, 
Spain [ 31,35,36 ] 

( continued on next page ) 
```

## PDF Page 003

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
3 

• EPID_28: Norwegian University of Science and Technology, Trondheim, 
Norway [37] 
• EPID_29: Structures Laboratory, Eindhoven University of Technology, 
Eindhoven, the Netherlands [38 , 39] 
• EPID_30: Structures Laboratory, Eindhoven University of Technology, 
Eindhoven, the Netherlands [40] 

Data accessibility 
Repository name: Zenodo ( https://zenodo.org/ ) 
Data identiﬁcation number: 10.5281/zenodo.10649207 
Direct URL to data: https://zenodo.org/records/10649207 [41] 

1. Value of the Data 

• Researchers beneﬁt from this database by implementing it in research to improve exist- 
ing formulas or develop new formulas to describe crack patterns, consisting of the crack 
width and spacing. With these formulas, concrete structures’ remaining service or design 
service life can be better predicted, potentially leading to better maintenance or replace- 
ment scheduling and fewer disturbances for users of those concrete structures. 
• Data from the experimental programs was not further processed. This raw data can be 
used in other research projects related to crack width and spacing, and processed were 
needed. 
• The number of variables in the database was kept as small as possible. Hence, each vari- 
able describes a unique aspect of the experiments. This makes the database easier to read 
and interpret. 
• This paper presents a systematic approach dealing with data in graphical format encoun- 
tered in publications and transforming it into numerical data, including quantiﬁcation of 
the accuracy of this transformation process. 

2. Background 

Cracks can impair the durability performance of reinforced concrete structures and inﬂuence 
their esthetical appearance [42–46] . This makes an accurate description of crack patterns essen- 
tial. Formulas are available to describe these patterns, for instance, by EN 1992-1-1 [47] . 

Around the 1950s and 60s, numerous experiments on crack patterns in reinforced and pre- 
stressed concrete structures were performed [1–6 , 48–50] . These experiments focussed on cracks 
caused by bending moments and axial forces. An extensive database with measured crack widths 
and spacings from experiments is needed to assess the accuracy of the formulas. 

Databases typically contain less than one thousand data points, since it was outside the scope 
of those studies [51–53] to create extensive databases or compare numerous formulas. Recently, 
a categorisation of formulas and a clear database structure has been suggested [54 , 55] . Consider- 
ing this categorisation, a new database with various geometric, material and loading properties 
and detailed data on the crack patterns observed in the experiments was created to assess the 
accuracy of crack width and spacing formulas. 

This paper describes the database containing data from experiments on crack patterns in 
reinforced and prestressed concrete structural elements subjected to axial and bending loads. 

3. Data Description 

The database contains data obtained from 30 publications and is in the repository uploaded 
as 00_Master_database.csv. Each program, indicated as EPID_xx and uploaded as a .xlsx ﬁle, 
describes experimental programs where crack widths, w , and crack spacings, sr , were measured. 
The database can be considered as a three-level structure, since each level describes the 
previous level in more detail. Each level of an experimental program is included in a separate 
```

## PDF Page 004

```text
4 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Fig. 1. Main structure of the database, consisting of three levels, level 1: metadata describing the experimental programs, 
level 2: properties of structural elements and material specimen, level 3: data points, the crack width w and spacing sr , 
as a function of input variables X reported in the database. 

tab in a .xlsx ﬁle. Further explanation can be found in the Readme and the Example ﬁle in the 
repository [41] . 

Level 1 introduces the metadata and information about the publications reporting the exper- 
imental programs used in the database. Level 2 represents the different structural elements like 
beams or slabs used in each experiment. Data about the geometry, the test setup, preparations 
of the structural elements, and the reinforcement and the concrete properties, determined with 
material specimens like cubes, cylinders or prisms, is also included. Finally, level 3 quantiﬁes 
the load on each tested structural element and presents data on the measured crack width and 
spacing. 

The database structure is visualised in Fig. 1 and described in detail in the following para- 
graphs. The most important variables described in this paper are written in bold. These variables 
are necessary for describing crack widths or spacings. Furthermore, the variables described at 
levels 2 or 3 are partially based on the author’s previous publication [54] and considered in the 
region of constant force. 

3.1. Level 1 – Experimental program 

The following variables characterise the information and metadata of an experimental pro- 
gram: 
```

## PDF Page 005

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
5 

• epid : the unique identiﬁer of the experimental program. 
• DOI : digital object identiﬁer of the aﬃliated publication. 
• title : title of the publication. 
• year : year of publication the publication. 
• journal : name of the journal in which the experimental program has been published. The 
variable journal is not applicable if the experimental program has been published as a 
technical report or thesis. 
• country : country of research location. 
• institution : name of the institution where the experimental program was carried out. 
• laboratory : name of the laboratory. 
• authors : authors of the publication. 

3.2. Level 2 – Properties of structural elements and material specimens 

In the selected experimental programs, structural elements identiﬁed with elid have been 
loaded in multiple ways: by an axial load N ( Fig. 2 a), a force F in a 4-point bending test ( Fig. 2 b), 
or by a combination of axial loads and bending moments ( Fig. 2 c). The bending moments were 
introduced by F , or by a prestressing force N ( Fig. 2 c). The loads N and F result from force- 
controlled or displacement-controlled tests, or represent a prestressing load N acting on the 
elements. 

3.2.1. Geometry 
The geometry of each tested structural element is described by the longitudinal and cross- 
sectional dimensions: 

• Ltot : total length [mm]. 
• Lspan : length [mm] of span. 
• Lcons : length [mm] of the zone represented by constant axial loads or bending moments 
for a given load. 
• Lmeas : length [mm] of the zone where the measurements were performed in the experi- 
ments. 
• h : total height [mm] of the cross-section. 
• b(z) : width [mm] of the cross-section as a function of the vertical position z. 

The use of b(z) allows for incorporating arbitrary cross-sections with symmetry along the 
vertical ( z) axis. Examples of cross-sections and the corresponding description of b(z) are pre- 
sented in Fig. 3 . 

3.2.2. Concrete properties 
The mixture is described in accordance with EN 197-1 [56] and EN 206 [57] , which helps 
to assess the concrete strength development during the test and can be used to estimate the 
shrinkage. The mixture is represented by the following variables: 

• CEM : cement type, represented as 1 = CEMI, 2 = CEMII, 3 = CEMIII, 4 = CEMIV, 
5 = CEMV. 
• classcem : cement class of early strength, denoted with 1 = S (low), 2 = N (ordinary), 3 = R 
(high). 
• cons : main constituents, given by 1 = blast-furnace slag, 2 = silicafume, 3 = natural poz- 
zolana, 4 = natural calcine, 5 = siliceous, 6 = calcareous, 7 = burnt shale, 8 = limestone. 
• clinker: clinker content, indicated as 1 = A, 2 = B, 3 = C. The clinker content A, B or C is 
speciﬁed in EN 197-1 [56] . 
• water/cement ratio (w/c). 
• dmax : maximum aggregate size [mm]. 
```

## PDF Page 006

```text
6 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Fig. 2. Conﬁguration of test setups in the reported experimental programs. (a) Tie. (b) Beam in a 4-point bending test. 
(c) Beam loaded by bending moments and axial loads, such as a prestressed element loaded in a 4-point bending test. 
A constant bending moment acts in the region between the two point loads F in b) and c), designated as Lcons . 

• typeagg : aggregate type, given by 1 = natural normal-weight aggregates, 2 = heavy- 
weight aggregates, 3 = air-cooled blast furnace slag, 4 = course recycled aggregates, 
5 = lightweight aggregates. 
• additives : applied additives in the concrete mixture, for instance, superplasticisers. 
• ρ: volumetric mass density [kg/m3 ] of the mixture. 

The modulus of elasticity and compressive and tensile strength properties of the concrete are 
not based on the structural elements but were determined using material specimens. Due to 
the varying origins of the experiments, different procedures, dimensions and shapes of material 
specimens were used, like cubic or cylindrical-shaped, according to EN 12390 [58] or ACI 318-19 
[59] . The characteristics of the material specimen are deﬁned by: 
```

## PDF Page 007

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
7 

(a)
(b)

(c)

Fig. 3. Examples of formulas for various cross-sections. The origin of the coordinate system, indicated by the red dot, is 
located at the most compressed ﬁbre of the cross-section, on the vertical axis of symmetry. 

• fcm : mean value of the measured concrete compression strength [MPa]. 
• tfcm : age [days] of the material specimen at testing. 
• catfcm : method of measuring fcm , speciﬁed by the shape, dimensions and treatment : 
◦shape : 1 = cylinder, 2 = cube. 
◦dimensions : diameter d [mm] and height h [mm] for a cylinder, length L [mm], 
width d [mm] and height h [mm] for a cube. 
◦treatment : 1 = capped, 2 = uncapped. 
• fctm : measured mean value of the concrete tensile strength fctm [MPa]. 
• tfctm : age [days] of the material specimen at testing. 
• catfctm : measurement method of fctm , speciﬁed by the shape, dimensions and test method : 
◦shape : 1 = cylinder, 2 = cube, 3 = prism. 
◦dimensions : diameter d [mm] and height h [mm] for a cylinder, length L [mm], 
width d [mm] and height h [mm] for a cube or prism. 
◦test method : 1 = direct tensile test, 2 = tensile splitting test, 3 = ﬂexural tensile 
test. 
• Ecm : measured mean value of modulus of elasticity of concrete [MPa]. 
• tEcm : age [days] of the material specimen at testing. 
• catEcm : measurement method of Ecm , speciﬁed by the shape, dimensions and test method : 
◦shape : 1 = cylinder, 2 = cube, 3 = prism. 
◦dimensions : diameter d [mm] and height h [mm] for a cylinder, length L [mm], 
width d [mm] and height h [mm] for a cube or prism. 
◦test method : 1 = compression test, 2 = tension test. 
```

## PDF Page 008

```text
8 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Fig. 4. An example of a cross-section of a T-beam with reinforcing steel. 

Since concrete properties can be determined at different ages, the variables fcm (t) , tfcm , 
fctm (t) , tfctm , Ecm (t) and tEcm can consist of multiple values. 

3.2.3. Structural element preparations 
Preparations of the structural element, represented by curing and bond conditions, inﬂuence 
the cracking behaviour of the concrete. Structural elements and material specimens were sub- 
jected to the same curing conditions in the selected experimental programs. The following prop- 
erties relate to a speciﬁc curing condition and are partially based on EN 13670 [60] : 

• hc : identiﬁes the curing conditions with an integer: 1 = keeping the formwork in place, 
2 = covering the concrete surface with vapour-proof sheets, 3 = placing wet coverings on 
the surface, 4 = keeping the concrete surface visibly wet with suitable water, 5 = appli- 
cation of a curing compound, 6 = stored inside test hall, 7 = stored inside climate room 
or subjected to climate controlled conditions, 8 = stored outside. 
• thc : duration [days] of a speciﬁc curing condition. 
• RH : ambient relative humidity [%]. 
• T : temperature [ °C]. 

The variable pd is used to determine the bond properties between reinforcing or prestressing 
steel and the concrete using the orientation of the reinforcing steel while pouring the concrete: 
1 = reinforcing steel is parallel to the pouring direction, 2 = reinforcing steel is perpendicular 
to the pouring direction. 

The bond also depends on the position of the different reinforcing layers. The position is 
indicated by the variables zs and zp in the sections reinforcing steel and prestressing steel, re- 
spectively. 

3.2.4. Reinforcing steel – longitudinal direction 
The following variables characterise the material properties of the longitudinal reinforcement 
( Fig. 4 ) in a structural element and apply to all the reinforcement layers: 

• Es : measured mean value of Young’s modulus [MPa] of a tested reinforcing steel bar. 
• fs , r : identiﬁes the surface characteristics of the reinforcing steel: 1 = plain, 2 = deformed. 
• fy : mean value of the yield strength [MPa]. 
```

## PDF Page 009

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
9 

Fig. 5. An example of a longitudinal section containing transverse reinforcement. 

The geometrical properties of the longitudinal reinforcing steel can be speciﬁed for each layer. 
Consequently, multiple layers of reinforcement can be implemented. The geometrical properties 
are represented by: 

• ∅ : nominal diameter [mm] of the applied reinforcing steel in the layer. 
• zs : the vertical distance [mm] from the origin to the layer’s centre. 
• nbl : number of bars in a layer. 
• clat : lateral cover [mm] concerning the primary reinforcement’s reinforcing bar, located 
closest to the side face of the structural element. 

3.2.5. Reinforcing steel – transverse direction 
Reinforcing steel in the transverse direction, shown in Fig. 5 , might inﬂuence the behaviour 
of tension and ﬂexural cracking [60] and is therefore considered in the database. Variables de- 
termining the geometrical properties of each layer of transverse reinforcement are: 

• ∅t : nominal diameter [mm]. 
• st : c.t.c. (centre-to-centre) distance [mm]. 

It is assumed that the material properties of the reinforcing steel in the transverse direction 
are identical to those in the longitudinal direction. 

3.2.6. Reinforcing steel - stirrups 
Besides reinforcing steel in transverse direction, steel stirrups might inﬂuence the crack pat- 
tern and are thus implemented in the database [29] . Stirrups, visualised in Fig. 6 , are only in- 
cluded in the database if they are present in Lcons . In the database, properties of a single stirrup 
are included, were applicable. Considered geometrical properties are: 

• ∅w : nominal diameter [mm]. 
• sw : c.t.c. distance [mm]. 

3.2.7. Prestressing steel 
The properties of prestressing steel, visualised in Fig. 7 , are described similarly to reinforcing 
bars in the longitudinal direction. This database considers only prestressing steel in longitudinal 
direction. Thus, the complete tendon proﬁle is determined with these variables. The following 
variables characterise the material properties and the conﬁguration of the tendons in an ele- 
ment: 
```

## PDF Page 010

```text
10 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Fig. 6. An example of a longitudinal section containing stirrups. 

Fig. 7. An example of a rectangular cross-section with prestressing tendons. This example contains tendons with 4 
strands ( y = 4) and 7 wires per strand ( x = 7), hence, y S x = 4S7. 

• type : H = a tendon is a bar, C = a tendon is a single wire, y S x = a tendon consisting of 
y strands, where each strand consists of x wires. The notation of the type is in accordance 
with prEN 10138, parts 2, 3 and 4 [61–63] . 
• method : 1 = bonded tendons with pre-tensioned steel, 2 = bonded tendons with post- 
tensioned steel, 3 = unbonded tendons with post-tensioned steel. 
• fpk : characteristic tensile strength [MPa]. 
• fp 0 . 1 k : characteristic 0.1% proof strength [MPa]. 
• Ep : modulus of elasticity [MPa]. 
```

## PDF Page 011

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
11 

• rel : relaxation class: 1 = class 1, 2 = class 2, 3 = class 3. 
• fp , r : identiﬁes the surface characteristics of the prestressing steel: 1 = plain bar or smooth 
wire, 2 = ribbed bar, crimped or indented wire. 

Similar to reinforcing steel, the geometric properties refer to a speciﬁc layer consisting of one 
or more tendons: 

• npl : number of tendons. 
• ∅p : nominal diameter [mm] for each tendon. 
• Ap : gives the area [mm2 ] of an individual prestressing tendon. 
• zp : the vertical distance [mm] from the origin to the layer’s centre. 
• cp ,lat : lateral cover [mm] of a tendon, located closest to the side face of the structural 
element. In case method = 2 or 3, the lateral cover is measured from the outer side of the 
duct. 

3.2.8. Test setup 
The test setup is described by the load conﬁguration and measurement methods. 
The load conﬁguration describes how a load is applied to the tested structural element. The 
database considers only experimental programs where the applied loads are known. These loads, 
further discussed at level 3, can be represented as an axial load, a bending moment or a combi- 
nation of axial and bending loads. In some experiments, the load is represented as a steel stress. 
This approximates the actual steel stress [64] , although the approximation can be accurate if 
catcal is provided in the publication. The latter allows the calculation of the actual internal load 
corresponding to a particular steel stress. Publications without a known catcal were excluded to 
reduce potential erroneous stresses or loads. Structural elements loaded in pure tension are an 
exception, where the distribution of stresses, and thus the applied loads, is known accurately. 
The load conﬁguration consists of the following variables: 

• catf : determines how the load in the structural element is applied, indicated by 1 = force 
controlled, 2 = displacement controlled. 
• εin : determines the assumed internal strain distribution over the height of the cross- 
section, depending on the load: 1a = constant (loaded in tension, uniaxial), 1b = constant 
(loaded in tension, biaxial), 2 = linear (bending), 3 = constant + linear (axial load + bend- 
ing). 
• catcal : determines how the internal forces or stresses at a speciﬁc load level are assumed 
and calculated in the case of εin = 2 or 3: 1 = linear elastic behaviour of concrete in com- 
pression, neglecting concrete in tension, 2 = nonlinear behaviour of concrete in compres- 
sion, neglecting concrete in tension, 3 = nonlinear behaviour of concrete in compression, 
considering the contribution of concrete in tension, 4 = actual steel stresses or forces are 
interpolated based on the internal bending moment at failure. 
• self : indicates if self-weight is included in the loads as indicated in the experimental pro- 
grams: 1 = yes, 2 = no. 

The measurement methods describe how and where the crack widths are measured: 

• typew : indicates how the crack width is determined: 1 = optical strain gage, 2 = dis- 
placement transducer or extensometer, 3 = microscope, 4 = magnifying glass, 5 = digital 
image correlation (DIC), 6 = analysis based on resin injection in the cracks. 
• locw : indicates where the crack widths have been measured: 1 = at the level of reinforce- 
ment, on the side face, 2 = at the most tensioned face, 3 = at the steel-concrete interface. 

3.3. Level 3 – Loads and data points 

Each load level is indicated with a loadid , identifying the applied load on a structural element, 
the load duration and the number of load repetitions. The possible load cases are visualised in 
Fig. 2 . 
```

## PDF Page 012

```text
12 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

3.3.1. Loads 
The following variables quantify the load, except prestressing, for each load level: 

• εc (t0 ) : average value of the initial shrinkage strain [ μs ] in a tested element over the re- 
gion Lmeas . 
• Nrep : number of repetitions of the applied load for a speciﬁc load level. 
• N: applied axial load [kN]. 
• M: applied bending moment [kNm]. 
• σs : steel stress [MPa] from which the actual applied external loads F and N can be calcu- 
lated using catcal . 
• t0 : age [days] of structural element at ﬁrst loading. 
• t: duration [days] of application of the loads for N, M , and σs . 

The prestressing loads are described with the following variables: 

• PL : the total applied prestressing load [kN], for each prestressing stage. 
• catp : indicates which prestressing load PL is applied: 1 = total initial prestressing force 
before anchoring (no initial losses considered), 2 = total initial prestressing force just after 
anchoring (immediately occurring losses considered), 3 = total prestressing force (consid- 
ering immediate and time-dependent losses). 
• t0 , p : age [days] of structural element at ﬁrst loading, introduced by prestressing tendons. 
• tp : duration [days] of a speciﬁc prestressing stage. 

3.3.2. Data points 
The data points represent the results of the experiments applied for each structural element 
subjected to different load levels. The following variables describe the data points for a speciﬁc 
applied load: 

• val : indicates the number of cracks Ncr within Lmeas , the value of the crack width [mm] 
or the crack spacing [mm]. 
• valcat : indicates what type of val, which can be a crack width [mm] or spacing [mm], is 
quantiﬁed: 1 = the number of cracks determined, 2 = mean crack width wm , 3 = char- 
acteristic crack width wk , 4 = maximum crack width wmax , 5 = mean crack spacing sr , m , 
6 = maximum crack spacing sr ,max . 

4. Experimental Design, Materials and Methods 

4.1. Procedure of data extraction 

The procedure to extract data from publications in the database started with selecting exper- 
iments with structural elements loaded by axial or bending loads. 

For each experiment, it was checked whether the structural elements fulﬁlled the scope of 
the database, and all essential variables were reported. Essential variables are written in bold in 
this paper. This led to the exclusion of some described experiments, for instance, experiments 
where the steel stress was presented instead of the load; however, without mentioning catcal 
and a speciﬁc formula for the calculation of the steel stress [ 48–50 ], or the exact location of 
individual prestressing elements was not indicated [65 , 66] . For a complete overview of the ex- 
cluded elements reference is made to the Readme of the database [41] . 

Experimental data is presented in literature in tables or as graphs. In case data was pre- 
sented in graphs, ﬁrst, a request was made to the authors of the speciﬁc publication to obtain 
the data in a numerical format. If numerical data was still unavailable, the graphs were im- 
ported into a web-based application to transform the graphs into numerical data [67] . In this 
application, a screenshot from the graph was imported. The screenshot was scaled, and an im- 
age rotation correction in the program was applied where necessary when the graph was ob- 
tained from a scanned publication. Then, the desired data was selected with a crosshair in the 
```

## PDF Page 013

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
13 

Fig. 8. Example of the procedure to transform graphic data obtained from Wu et al. [28] , into numerical data. The x-axis 
presents wmax , the y-axis indicates σs . Step 1) import and scale the ﬁgure in the application WebPlotDigitizer [67] . Step 
2) Select a data point using the crosshair and extract the numerical data from the selected point. 

graph, and the application automatically transformed the selected point into numerical data. The 
transformed data mainly concerned crack widths, steel stresses or the level of externally applied 
loads [ 1,7,9,10,18–21,24,27,28,32,34 ], and incidentally, crack spacings [10] . 

An example of transforming graphic data of crack width and steel stresses into numerical 
data is visualised in Fig. 8 . After transforming the data into numerical data, the data was then 
stored in 30 tables in .xlsx format [41] , where each table contains numerical data of a single 
experimental program. Finally, the tables were queried using SQL to obtain the database in .csv 
format. The complete procedure for data extraction and creation of the database is summarised 
in Fig. 9 . 

4.2. Determining the accuracy of data transformation 

The database does not necessarily represent the variables measured during the experiments 
without loss of accuracy. Besides measurement errors in experiments, errors occur in transform- 
ing graphic data into numerical data. Using a systematic approach, this loss was quantiﬁed by 
selecting 24 graphs from three experimental programs, presenting data on crack widths and 
steel stresses both in graphs and a numerical format with tables [ 25,28,49 ]. From the graphs, 
numerical data was obtained using WebPlotDigitizer [67] , see Fig. 8 . Depending on availability, 
two to ten points per graph were selected, and the loss of accuracy due to accidental rotation 
of scanned graphs, limited application accuracy, and the user’s accuracy was quantiﬁed with 
the mean ratio of the obtained numerical values. This led to an overall mean ¯μ of 0.994 and 
1.001 and a mean Coeﬃcient of Variance COV of 0.026 and 0.007 for the crack widths and steel 
stresses, respectively. Finally, besides the mean ratios, a maximum absolute error of the individ- 
ual transformed graphical and numerical values was obtained: for the crack width 0.01 mm and 
the steel stress 1.7 MPa. These values were considered acceptable since they are order 10 and 
```

## PDF Page 014

```text
14 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

Fig. 9. Implemented systematic approach to extract essential info from publications describing experimental programs 
used to create the database. 

100 magnitudes smaller (related to the measured crack width of 0.14 mm and steel stress of 156 
MPa) than the measured crack widths and calculated steel stresses, respectively. 

4.3. Implementation of the database 

The described database can be implemented in subsequent research to quantify the accuracy 
of existing formulas that describe the crack width and spacing in concrete structures. Further- 
more, it can be used to develop formulas in new standards like FprEN 1992-1-1 [68] . Moreover, 
it can also be implemented in parametric studies, to study the inﬂuence of speciﬁc variables 
on the corresponding crack width or spacing. Depending on the scope of subsequent research, 
each of the described variables in this paper can be ﬁltered to obtain the data points of interest. 
In particular, speciﬁc types of crack widths or spacings, quantiﬁed by the variable val , can be 
obtained by ﬁltering the variable valcat . 

Limitations 

While the database contains an extensive amount of data points from experimental programs, 
it has been limited in terms of scope. For instance, the database contains measurements from 
programs on reinforced concrete elements or prestressed elements with straight tendon pro- 
ﬁles, which constitute the majority of available studies. Other test or element conﬁgurations, 
like curved tendon proﬁles, are available in the literature but outside the scope of this database 
and, therefore, not included. In addition, some programs that are in the scope of this database 
could not be included due to missing data, even after contacting the author of the publication, 
where possible. Furthermore, elements containing reinforcing steel are represented more in the 
```

## PDF Page 015

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
15 

database, compared to elements with prestressing steel. Experiments with reinforcing steel are 
described in more detail in the literature. For some included programs, limited data was avail- 
able compared to other programs. For instance, only nine tested elements were selected for the 
case of bi-axial tensional loading. Finally, the database contains experiments performed from the 
1950s until present day. New experiments become available but are not added automatically. To 
prevent the database from being outdated, it can be extended with these new experiments and 
published as a new version. 

Ethics Statement 

The authors have read and followed the ethical requirements for publication in Data in Brief 
and conﬁrm that the current work does not involve human subjects, animal experiments, or any 
data collected from social media platforms. 

Data Availability 

Crack width and crack spacing in reinforced and prestressed concrete elements: database 
(Original data) (Zenodo). 

CRediT Author Statement 

Anton van der Esch: Conceptualization, Data curation, Investigation, Methodology, Resources, 
Validation, Writing – original draft; Rob Wolfs: Supervision, Validation, Writing – review & edit- 
ing; Simon Wijte: Project administration, Supervision, Validation, Writing – review & editing. 

Acknowledgments 

The help of Jenny Govers for digitalising literature is appreciated. 
This research did not receive any speciﬁc grant from funding agencies in the public, commer- 
cial, or not-for-proﬁt sectors. 

Declaration of Competing Interest 

The authors declare that they have no known competing ﬁnancial interests or personal rela- 
tionships that could have appeared to inﬂuence the work reported in this paper. 

References 

[1] P.H. Kaar , A.H. Mattock , High strength bars as concrete reinforcement, part 4: control of cracking, J. PCA Res. Dev. 

Lab. (1963) 15–38 . 
[2] H. Rüsch , G. Rehm , Versuche mit Betonformstählen, Wilhelm Ernst & Sohn, Berlin, 1963 . 
[3] H. Rüsch , G. Rehm , Versuche mit Betonformstählen (Teil II), Wilhelm Ernst & Sohn, Berlin, 1963 . 
[4] H. Rüsch , G. Rehm , Versuche mit Betonformstählen (Teil III), Beuth, Berlin, 1965 . 
[5] B.B. Broms , Crack width and crack spacing in reinforced concrete members, J. Am. Concr. Inst. 62 (1) (1965) 

1237–1256 . 
[6] CURCUR Report 37 - Scheurvorming en Doorbuiging in Gewapend Beton Bij Toepassing van geribd staal, CUR, 1968 

[In Dutch] . 
[7] R. Stevens , Tests on prestressed reinforced concrete beams, Concrete 3 (11) (1969) 457–462 . 
[8] ˚A. Holmberg , S. Lindgren , Crack Spacing and Crack Widths Due to Normal Force or Bending Moment, National 

Swedish Council for Building Research, Stockholm, 1970 . 
[9] E.W. Bennet , N. Veerasubramanian , Behavior of nonrectangular beams with limited prestress after ﬂexural cracking, 

Am. Concr. Inst. 69 (9) (1972) 533–542 . 
```

## PDF Page 016

```text
16 
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305 

[10] P.J. Yannopoulos , Fatigue, Bond and Cracking Characteristics of Reinforced Concrete Tension Members, Imperial Col- 

lege of Science and Technology, London, 1976 . 
[11] G. Rehm , R. Eligehausen , R. Mallée , Rißverhalten von Stahlbetonkörpern bei Zugbeanspruchung, IRB Verlag, 

Stuttgart, 1976 . 
[12] G. Hartl , Die Arbeitslinie eingebetteter Stähle bei Erst- und Kurzzeitbelastung, Bundesanstalt für Straßenwesen, 

Innsbruck, 1977 . 
[13] M.E. Shahawi, “Cracking behavior of reinforced concrete members subjected to tensile membrane forces,” University 

of Manitoba, Manitoba, 1981. 
[14] J.A. Dean , R. Park , L.C. Tian , The observed and predicted cracking behaviour of four partially prestressed concrete 

beam sections, Trans. N. Z. Inst. Eng. 8 (3) (1981) 65–76 . 
[15] S. Rizkalla , L. Hwang , M.E. Shahawi , Transverse reinforcement effect on cracking behaviour of RC members, Can. J. 

Civ. Eng. 10 (4) (1983) 566–581 . 
[16] L.S. Hwang, “Behaviour of reinforced concrete in tension at post-cracking range,” University of Manitoba, Winnipeg, 

1983. 
[17] M.H. Harajli and A.E. Naaman, “Deformation and Cracking of Partially Prestressed Concrete Beams Under Static and 

Cyclic Fatigue Loading,” University of Michigan, Ann Arbor, 1984. 
[18] J.P. Jaccoud , Armature Minimale Pour le Controle de la Fissuration Des Structures en Beton, EPFL, Lausanne, 1987 . 
[19] J.P. Jaccoud , Rapport sur Une Première Série D’essais de Courte Durée, EPFL-IBAP, Lausanne, 1984 . 
[20] J.P. Jaccoud , Rapport Intermédiare Des Essais série C - Publication IBAP no. 109, EPFL-IBAP, Lausanne, 1985 . 
[21] J.P. Jaccoud , Rapport Final Des Essais Série C - Publication IBAP no. 114, EPFL-IBAP, Lausanne, 1986 . 
[22] J. Jaccoud, Personal Communication, 2023. 
[23] B. Farra and J.P. Jaccoud, “Rapport des sessais: de tirants sous déformation imposée de courte durée,” École Poly- 

technique Fédérale de Lausanne, Lausanne, 1993. 
[24] S.K. Padmarajaiah , A. Ramaswamy , Crack width prediction for high strength concrete fully and partially prestressed 

beam specimens containing steel ﬁbers, ACI Struct. J. 98 (6) (2001) 852–861 . 
[25] R.I. Gilbert , S. Nejadi , An Experimental Study of Flexural Cracking in Reinforced Concrete Members Under Short 

Term Loads, University of New South Wales, Sydney, 2004 . 
[26] R. Gilbert, Personal Communication. 
[27] N. Dawood , H. Marzouk , An analytical model for crack spacing of thick reinforced concrete plates, Eng. Struct. 32 

(2) (2010) 472–482 . 
[28] M.H.Q. Wu, “Tension stiffening in reinforced concrete-instantaneous and time-dependent behaviour,” University of 

New South Wales, Sydney, 2010. 
[29] A.P. Caldentey , H.C. Peiretti , J.P. Iribarren , A.G. Soto , Cracking of RC members revisited: inﬂuence of cover, Ø/ ρ and 

stirrup spacing - an experimental and theoretical study, Struct. Concrete 14 (1) (2013) 69–78 . 
[30] A.P. Caldentey, H.C. Peiretti, J.P. Iribarren and A.G. Soto, Analysis Datos [unpublished], Madrid, 2009. 
[31] A.P Caldentey, Personal Communication, 2023. 
[32] V. Gribniak , A.P. Caldentey , G. Kaklauskas , A. Rimkus , A. Sokolov , Effect of arrangement of tensile reinforcement on 

ﬂexural stiffness and cracking, Eng. Struct. 124 (2016) 418–428 . 
[33] V. Gribniak, Personal Communication, 2023. 
[34] E. van Heuveln, “Material and Structural Design Aspects of a Prefabricated Balcony Of Lightweight Concrete,” Eind- 

hoven University of Technology, Eindhoven, 2017. 
[35] R. García and A.P. Caldentey, “Cracking of RC: Tension vs. Flexure,” Hormigón Structural, Madrid, 2018. 
[36] A.P. Caldentey , R. García , V. Gribniak , A. Rimkus , Tension versus ﬂexure: reasons to modify the formulation of MC 

2010 for cracking, Struct. Concrete 21 (5) (2020) 2101–2123 . 
[37] R. Tan , K. Eileraas , O. Opkvitne , G. Žirgulis , M.A.N. Hendriks , M. Geiker , D.-E. Brekke , T. Kanstad , Experimental and 

theoretical investigation of crack width calculation methods for RC ties, Struct. Concrete 19 (5) (2018) 1436–1447 . 
[38] I. Cornelissen , Experimental and Numerical Research into Cracking Behavior in a Reinforced Concrete Beam sub- 

jected to a Restrained Imposed Curvature, Eindhoven University of Technology, Eindhoven, 2022 . 
[39] I. Cornelissen, Experimental results of tested elements [unpublished], Eindhoven, 2022. 
[40] F. Thijssen , The Effect of Chloride Induced Corrosion on Parking Garage Structures [Draft], Eindhoven University of 

Technology, Eindhoven, 2023 . 
[41] I. van der Esch, “Crack width and crack spacing in reinforced and prestressed concrete elements: database,” 12 

February 2024. [Online]. Available: https://zenodo.org/records/10649207 . 
[42] M. Otieno , M. Beushausen , M.G. Alexander , Resistivity-based chloride-induced corrosion rate prediction models and 

hypothetical framework for interpretation of resistivity measurements in cracked RC structures, Mater. Struct. 49 
(6) (2016) 2349–2366 . 
[43] M. Otieno , M.G. Alexander , H. Beushausen , Corrosion in cracked and uncracked concrete - inﬂuence of crack width, 

concrete quality and crack reopening, Mag. Concrete Res. 62 (6) (2010) 393–404 . 
[44] A. Scott , M.G. Alexander , The inﬂuence of binder type, cracking and cover on corrosion rates of steel in chloride–

contaminated concrete, Mag. Concrete Res. 59 (7) (2007) 494–505 . 
[45] Comite Euro-International du Beton, “Bulletin d’information No. 158-E,” Comite Euro-International du Beton, Lau- 

sanne, 1985. 
[46] International Federation for Structural Concrete, Textbook on Behaviour, Design and Performance - Volume 2, 2, 

International Federation for Structural Concrete, Lausanne, 2010 . 
[47] European Committee for Standardization, “Eurocode 2: Design of concrete structures - part 1-1: general rules and 

rules for buildings,” 2011. 
[48] A.P. Clark , Cracking in reinforced concrete ﬂexural members, J. Am. Concr. Inst. 52 (4) (1956) 851–862 . 
[49] E. Hognestad , High strength bars as concrete reinforcement part 2: control of ﬂexural cracking, J. PCA Res. Dev. Lab. 

(1962) 46–63 . 
[50] M. Chi , A.F. Kirstein , Flexural cracks in reinforced concrete beams, J. Am. Concr. Inst. 54 (4) (1958) 865–878 . 
```

## PDF Page 017

```text
A. van der Esch, R. Wolfs and S. Wijte / Data in Brief 54 (2024) 110305
17 

[51] M. Lapi , M. Orlando , P. Spinelli , A review of literature and code formulations for cracking in R/C members, Struct. 

Concrete 19 (5) (2018) 1481–1503 . 
[52] D. Schlicke , E.M. Dorfmann , E. Fehling , N.V. Tue , Calculation of maximum crack width for practical design of rein- 

forced concrete, Civil Eng. Des. 3 (3) (2021) 45–61 . 
[53] P. Gregely , L.A. Lutz , Maximum crack width in reinforced concrete ﬂexural members, Spec. Publ. 20 (6) (1968) 

87–117 . 
[54] I.A. van der Esch , R.J.M. Wolfs , S.A .A .M. Fennis , M.A . Roosen , S.N.M. Wijte , Categorisation of formulas for calculation 

of crack width and spacing in reinforced concrete elements, Struct. Concrete (2023) . 
[55] D. Fernández-Ordóñez , M.F. Ruiz , N. Toši´c , R. Wan-Wendner , A. de la Fuente , Rethinking databases: the ﬁb project 

for a connected data repository, Struct. Concrete 24 (4) (2023) 4 480–4 491 . 
[56] European Committee for StandardizationEN 197: Cement - Part 1: Composition, Speciﬁcations and Conformity Cri- 

teria for Common Cements, European Committee for Standardization, Brussels, 20 0 0 . 
[57] European Committee for StandardizationEN 206: Concrete - Speciﬁcation, Performance, Production and Conformity, 

European Committee for Standardization, Brussels, 2013 . 
[58] European Committee for StandardizationEN 12390: Testing Hardened Concrete - Part 3: Compressive Strength of 

Test Specimens, European Committee for Standardization, Brussels, 2019 . 
[59] American Concrete InstituteACI 318-19: Building Code Requirements for Structural Concrete, American Concrete 

Institute, Farmington Hills, 2019 . 
[60] European Committee for StandardizationEN 13670: Execution of Concrete Structures, European Committee for Stan- 

dardization, Brussels, 2009 . 
[61] European Committe for StandardizationprEN 10138-2 Prestressing Steels - Part 2: Wire, European Committe for 

Standardization, Brussels, 20 0 0 . 
[62] European Committee for StandardizationprEN 10138-3 Prestressing Steels - Part 3: Strand, European Committee for 

Standardization, Brussels, 20 0 0 . 
[63] European Committee for Standardization, “prEN 10138-4 Prestressing Steels - Part 4: Bar,” European Committee for 

Standardization, Brussels, 20 0 0. 
[64] I.A. van der Esch , R.J.M. Wolfs , S.N.M. Wijte , Calculation of steel stresses in cracked reinforced rectangular con- 

crete elements loaded in bending, in: Proceedings of the International RILEM Conference on Synergising Expertise 
Towards Sustainability and Robustness of CBMs and Concrete Structures, Milos, 2023 . 
[65] E.G. Nawy , P.T. Huang , Crack and deﬂection control of pretensioned prestressed beams, Precast Prestress. Concr. Inst. 

22 (3) (1977) 30–47 . 
[66] E.G. Nawy , J.Y. Chiang , Serviceability behavior of post-tensioned beams, Precast Prestress. Concr. Inst. 25 (1) (1980) 

74–95 . 
[67] A. Rohatgi, “WebPlotDigitizer,” 2022. [Online]. Available: https://automeris.io/WebPlotDigitizer/index.html . [Ac- 

cessed 1 August 2021]. 
[68] European Committee for standardizationFprEN1992-1-1-D7 Working File [Stable_version_51_e_stf], European Com- 

mittee for Standardization, Brussels, 2023 . 
```
