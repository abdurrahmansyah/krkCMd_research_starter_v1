---
paper_id: "LIT-100"
original_filename: "2026 A Review of Self-healing Concrete Mechanism, Performance, Techniques and Machine Learning Approaches.pdf"
original_relative_path: "papers/2026 A Review of Self-healing Concrete Mechanism, Performance, Techniques and Machine Learning Approaches.pdf"
original_pdf_sha256: "073274c538da52430808b3f69d94b56ae07b6e12c5b4bae1f4cac782d9048e66"
title: "A Review of Self-healing Concrete: Mechanism, Performance, Techniques and Machine Learning Approaches"
authors: "Ali, Tariq and Mahmood, Muhammad Sarmad and Ahmed, Hawreen and Qureshi, Muhammad Zeeshan and El Ouni, Mohamed Hechmi and Alaneme, George Uwadiegwu and Kırgız, Mehmet Serkan and Ajwad, Ali"
year: 2026
journal_or_conference: "International Journal of Concrete Structures and Materials"
doi: "10.1186/s40069-026-00932-2"
pdf_page_count: 35
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_DOI_METADATA_VERIFICATION"
inherited_review_status: "ABSTRACT_SCREENED"
---

## PDF Page 001

```text
International Journal of Concrete

Ali et al. Int J Concr Struct Mater           (2026) 20:60  
https://doi.org/10.1186/s40069-026-00932-2

Structures and Materials

REVIEW
Open Access

A Review of Self‑healing Concrete: 
Mechanism, Performance, Techniques 
and Machine Learning Approaches

Tariq Ali1, Muhammad Sarmad Mahmood1, Hawreen Ahmed2, Muhammad Zeeshan Qureshi3, 
Mohamed Hechmi El Ouni4,5, George Uwadiegwu Alaneme6,7*   , Mehmet Serkan Kırgız8 and Ali Ajwad9 

Abstract 
Self-healing concrete (SHC) is a novel concept that aims to increase the durability of concrete structures and their 
sustainability through self-repair cracking. This review comprehensively explores the major underlying mechanisms 
involved in self-healing processes, such as autogenous healing and chemical healing, which include the micro-
bial-induced calcium carbonate precipitation (MICP) method and capsule-based chemical healing. This study 
also explores recent developments in the areas of microbial self-healing, chemical admixtures, and nanomaterials 
that have improved the performance of the self-healing process. Furthermore, it also assesses the possibility of imple-
menting advanced approaches, such as machine learning (ML). This paper offers a rich understanding of the present 
scenario, issues, and prospects for self-healing concrete as a resilient, sustainable, and economically viable material 
for constructing the future world.
Keywords  Self-healing concrete, Bacterial usage, Material and mechanism, Mechanochemical features, Machine 
learning, Cracks

Journal information: ISSN 1976-0485 / eISSN 2234-1315

*Correspondence:
George Uwadiegwu Alaneme
alanemeg@kiu.ac.ug
1 Department of Civil Engineering, Swedish College of Engineering 
and Technology, Wah 47080, Pakistan
2 Department of Highway and Bridge Engineering, Technical Engineering 
College, Erbil Polytechnic University, Erbil 44001, Iraq
3 Department of Civil Engineering, University of Engineering 
and Technology, Taxila, Pakistan
4 Department of Civil Engineering, College of Engineering, King Khalid 
University, PO Box 394, 61411 Abha, Kingdom of Saudi Arabia
5 Center for Engineering and Technology Innovations, King Khalid 
University, 61421 Abha, Kingdom of Saudi Arabia
6 Civil Engineering Department, Kampala International University, 
Kampala, Uganda
7 Centre for Artificial Intelligence and Multidisciplinary Innovations 
Studies, Department of Auditing College of Accounting Science, 
University of Pretoria, Pretoria, South Africa
8 Department of Civil, Architectural and Construction Engineering 
and Management, Academia of ACMCEN, 4017, Beaverton, OR 97075, 
USA
9 Department of Civil Engineering, University of Management 
and Technology, Lahore, Pakistan

© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 
International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long 
as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if 
you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or 
parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not 
permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To 
view a copy of this licence, visit http://​creat​iveco​mmons.​org/​licen​ses/​by-​nc-​nd/4.​0/.
```

## PDF Page 002

```text
Page 2 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

1  Introduction
Concrete has contributed to modern building materials 
globally. Compared with other materials, it is not only 
cost-effective but also highly versatile in design, noncom-
bustible, and inexpensive (Mohamed et  al., 2024). The 
primary problem with concrete is that its tensile strength 
is rather low, and thus it may lead to the formation of 
microcracks (Alaneme George & Mbadike Elvis, 2019). 
Cracks are predetermined due to the nature of the con-
crete structure, as shown in previous research (Dai et al., 
2022). However, several factors, including exposure to 
adverse forces, negative loads and the external environ-
ment, influence the ability of concrete structures to crack. 
This phenomenon results in the infiltration of moisture 
along with other detrimental elements, increasing struc-
tural deterioration, e.g., cracks (Alaneme et  al., 2020). 
Cracks that develop after hardening concrete  are fre-
quently associated with plastic cracking or displacement 
resulting from construction activities, such as accidental 
impact. Common reasons for concrete cracking include 
freeze‒thaw cycles, plastic shrinkage, and stresses (com-
pressive and tensile), among others. Small microcracks 
less than 0.30 mm are considered to introduce little risk 
to structural integrity but large microcracks are capable 
of greatly influencing the structural durability, as they 
may provide access to harmful substances and may result 
in the oxidation of the steel reinforcement and the degen-
eration of the concrete matrix. Repair options for micro-
cracks include (i) injectable grouting (De Nardi et  al., 

2023; Mohamed et  al., 2024), (ii) epoxy-based grouting 
(Mohamed et al., 2024), and (iii) smart concrete. Fig. 1 
illustrates that cracking is a primary cause of structural 
deterioration according to the participants.

In addition, smart concrete consists of "smart materi-
als" that allow it to absorb outside influences accurately 
and respond appropriately, facilitating self-adjustment, 
self-diagnosing, self-healing, and providing more func-
tionalities. Various concrete components of a build-
ing may experience distinct forms of deterioration. The 
external environmental factors causing surface erosion 
may cause a combination of challenges that include 
abrasion, spalling, and carbonation, and internal dete-
rioration, including cracking and alkali-aggregate reac-
tions, and may compromise the structural integrity and 
strength of concrete. The self-healing technology of con-
crete includes processes and procedures that facilitate the 
automated repair and restoration of the mechanical char-
acteristics of concrete after damage (Danish et al., 2020). 
Self-healing was first recognized by the French Academy 
of Sciences in 1836. Self-healing concrete can identify 
and fix cracks on its own. These methods can be divided 
into two categories: autogenous and autonomous. Autog-
enous healing, or natural healing, occurs when the native 
components of concrete aid in fracture healing (Rooij 
et  al., 2013). Autonomous healing involves injecting 
foreign elements into concrete to engineer the healing 
process (Rooij et  al., 2013). Scientists have investigated 
concrete self-healing strategies, have found an efficient 

Fig. 1  Major factors contributing to the degradation of concrete constructions
```

## PDF Page 003

```text
Page 3 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

agent and mechanism, and have examined their feasi-
bility (Jiang et  al., 2021; Sinha et  al., 2021). Commonly 
used self-healing techniques encompass electrochemi-
cal deposition, permeable crystal, microcapsule, shape 
memory alloy, microbiological and fiber reinforcement 
techniques. Chen et al. (2021) aimed at determining the 
efficiency of a composite material in crack-healing that 
consists of engineered cementitious composite (ECC) 
and shape memory alloy (SMA). The experimental find-
ings demonstrated that SMA–ECC samples significantly 
diminished both the quantity and width of cracks, exhib-
iting commendable crack healing properties. Mousavi 
et  al. (2021) suggested that superabsorbent polymers 
(SAPs) might improve the healing capacity of con-
crete. The self-consolidating concrete mixture contain-
ing SAPs with a fracture diameter of 0.10 mm achieved 
complete strength recovery after  28  days. Wang et  al. 
(2022a) generated self-healing microcapsules, including a 
urea–formaldehyde resin shell and an epoxy resin core, 
which were labeled with fluorescein. Specific position of 

Fig. 2  System of self-healing in concrete

microcracks is identified by fluorescently labeled self-
healing microcapsules, which repair the microcracks and 
narrow them. The highest level of strength recovery was 
35.8% measured at a 3% dose. Some researchers (Zheng 
et al., 2021) have employed Bacillus alkalophilic to cre-
ate a microbiological self-healing agent, obtaining an 
average maximum healing width of 4.0 mm after 28 days. 
Concrete self-healing technology offers valuable research 
opportunities for maintaining and repairing broken con-
crete structures. The system of self-healing in concrete is 
presented in Fig. 2.

Furthermore, researchers  have reported several main 
problems associated with the effects of bacteria on con-
crete. Bacteria require conducive conditions for growth 
and survival; however, the mixing process of  concrete, 
characterized by high alkaline values inside the concrete 
pores and a very dry environment, significantly threatens 
their ability to survive (Jonkers et  al., 2010; Rauf et  al., 
2020; Zhang et al., 2017). Jonkers et al. (2010) noted that 
prolonged exposure of micro-organisms to cementitious 
```

## PDF Page 004

```text
Page 4 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

material correlates with diminished viability. Research 
has shown that sustainability can decrease by as little as 
99.97% between days 9 and 135 of the experiment. Sev-
eral studies (Jonkers et al., 2010; Khaliq & Ehsan, 2016; 
Khushnood et  al., 2022; Yang et  al., 2022; Zhang et  al., 
2017) have shown that bacteria can be killed by directly 
adding them to cementitious materials. Since the initial 
observation of self-healing systems in concrete (Hearn, 
1998), this type of technology has undergone significant 
advancements. Major milestones include the experimen-
tal research by Wagner (Wagner, 1974), who noted a self-
healing effect of 0.05–0.10 mm in pipes after 50 days of 
healing, as well as the identification of four mechanisms, 
which include hydration, blockage of impurities, forma-
tion of  ­CaCO3, and swelling (Edvardsen 1999). Jonkers 
and others (Jonkers, 2007) investigated the feasibility 
of immobilizing micro-organisms within cementitious 
materials to increase their healing qualities. The self-
healing process in cementitious materials is shown in 
Fig. 3.

Unlike earlier review studies that primarily focus on 
individual self-healing mechanisms or specific mate-
rial systems, this paper presents a holistic and multi-
scale synthesis of self-healing concrete by integrating 
material design, healing mechanisms, immobilization 
strategies, performance evaluation methods, field-scale 
applications, and data-driven approaches within a sin-
gle framework. The novelty of this review lies in five 
key aspects: (i) a technological maturity-based clas-
sification of self-healing techniques that distinguishes 
between established and emerging solutions for prac-
tical implementation; (ii) a comprehensive and up-
to-date comparison of organic, inorganic, nano, and 

recycled carrier materials for microbial immobilization 
with emphasis on their interaction with the cementi-
tious matrix; (iii) the incorporation of recent advances 
in machine learning, including interpretable, physics-
informed, and hybrid models for performance predic-
tion and sustainable mix optimization; (iv) the explicit 
linkage between laboratory-scale findings and real 
field applications to assess the readiness level of dif-
ferent self-healing systems; and (v) the identification 
of current research gaps and future pathways toward 
intelligent, sustainable, and cost-effective self-heal-
ing concrete. By combining these aspects, this review 
moves beyond conventional descriptive summaries and 
provides a structured roadmap for the development 
and large-scale implementation of next-generation self-
healing cementitious materials.

2  Self‑healing Techniques
A summary of the different self-healing mechanisms 
discovered and explored in various studies is shown in 
Fig. 4.

According to previous research, cementitious materials 
can achieve self-healing properties through either syn-
thetic or natural processes. Research on biomimetic self-
healing cementitious materials is now attracting global 
interest because of their promising impact on concrete 
construction. These materials are developed on the basis 
of natural healing, where cracks self-repair, which leads 
to durability and lower maintenance expenses. The ben-
efits of this innovation include revolutionizing the design 
and durability of concrete structures, thereby increasing 
sustainability and cost efficiency (Fig. 4).

Fig. 3  a Crack in the control sample, b self-healing after 56 days, c SEM analysis
```

## PDF Page 005

```text
Page 5 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 4  Techniques and procedures of self-healing concrete

2.1  Autogenous/Natural Self‑Healing
In conventional concrete, approximately 20–30% of the 
cement remains unhydrated, and in the case of crack for-
mation, these unhydrated particles interact with water 
leakage and reactivate the cement. This results in the cre-
ation of new hydrated products that start to occupy the 
crack, a process known as autogenous healing (Byoung-
sun & Young, 2019). The autogenous healing can be 
classified into a number of mechanisms: the identified 
reaction products were the formation of calcium carbon-
ate or calcium hydroxide to fill the cracks, the further 
hydration of the unhydrated cement grains, the block-
ing of cracks due to the presence of the impurities in the 
water used, and the swelling of calcium–silicate hydrate 
(CSH) gel to close the possible cracks (Byoungsun & 
Young, 2019; Talaiekhozani & Abd Majid, 2014). Fig.  5 
demonstrates the process of healing itself. Table 1 shows 
the elements that were used in the autogenous self-heal-
ing concrete.

Several investigations have also been carried out to 
define improvements in the efficiency of autogenous 

healing and the parameters that affect it (Rooij et  al., 
2013; Tittelboom & Belie, 2013; Wu et  al., 2012). The 
autogenous healing mechanism is found to operate most 
effectively in small cracks; larger cracks up to 200 μm in 
width have been found to heal in the presence of water, 
and cracks more than 300 μm in width remain unhealed. 
Several parameters affect the efficiency of autogenous 
healing: age, the composition of the concrete, the avail-
ability of water, and the geometry of the cracks.

2.2  Autonomous Self‑healing
The autonomous self-healing abilities of different shapes 
of capsules, vascular channel systems and vessels con-
taining glue are presented in Fig. 6. Table 2 shows the ele-
ments used in autonomous self-healing concrete.

Concrete can also self-heal in the form of fracture heal-
ing when self-healing mechanisms are manipulated arti-
ficially with chemicals or live organisms. This might be 
accomplished via the use of single- or multibore tubes or 
spherical/cylindrical capsules that allow for healing when 
there is harm, such as crack formation (Zhu et al., 2012). 
```

## PDF Page 006

```text
Page 6 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 5  Process of autogenous self-healing in concrete (Lahmann et al., 2023)

Table 1  Elements used in the autogenous self-healing concrete

Self-healing components
Use of additives
References

SAP (Superabsorbent Polymer)
Steel fiber, SP(Superplasticizer), Silica fume, 
Defoamer

Justs et al., (2015)

SAP (Hybrid), Polyvinyl alcohol Fiber
SP, FA (Fly ash)
Snoeck et al., (2014)

Polythene fiber
SP, Sf
Homma et al., (2009)

PEG (Polyethylene Glycol)
–
Ryu, (2003); Jiang et al., (2008)

Aggregate (Lightweight)
Water reducing agents
Bentz, (2007)

Fly Ash
SP/Water Reducing Admixture, Polyvinyl alcohol 
Fiber

Wu et al., (2012); Yıldırım et al., (2018); Hung and Su, 
(2016); Sahmaran et al., (2013)

Fly ash
Mineral admixture and SP
Wu et al., (2012); Hung and Su, (2016); Sahmaran 
et al., (2013)

Hydrated lime with FA
HRWRA and PVA fiber
Yıldırım et al., (2018)

BFS (Blast Furnace Slag), Limestone Powder SP, Polyvinyl alcohol Fiber
Qian et al., (2009)

BFS
–
Sahmaran et al., (2013); Tittelboom et al., (2012); 
Sahmaran et al., (2015)

Chemical additive, Geomaterial
SP
Ahn and Kishi (2010)

Steel Fiber
FA, SP, Sf (Silica fume)
Chen et al., (2022)

PVA fiber
SP and Sf
Yang et al., 2022; Kan and Shi (2012; Yang et al., (2009; 
Zhu et al., (2012; Sahmaran 2011

Nano filler (Nano-SiO2)
FA and SP
Wang et al., (2018)

Carbon Fiber
PVA fiber, Fly Ash, Extreme Range Water reducing 
agents

Siad et al., (2018)

PP(Polypropylene) fiber
SP
Choi et al., (2016)

Calcium Carbonate ­(CaCO3), Steel fibers
Polycarboxylate SP
Kim et al., 2019)

CaCO3 and Un hydrated Cement
Sf
Granger et al., (2005)

Curing agent (LWA)
HRWRA​
Henkensiefken et al., (2009)

Fly Ash
SP, Sf
Jiang et al., (2019)

Silica Microcapsules
High effectiveness of polycarboxylate SP
Calvo et al., (2017)
```

### Detected grid for Table 1

| Self-healing components | Use of additives | References |
| --- | --- | --- |
| SAP (Superabsorbent Polymer) | Steel fiber, SP(Superplasticizer), Silica fume,<br>Defoamer | Justs et al., (2015) |
| SAP (Hybrid), Polyvinyl alcohol Fiber | SP, FA (Fly ash) | Snoeck et al., (2014) |
| Polythene fiber | SP, Sf | Homma et al., (2009) |
| PEG (Polyethylene Glycol) | – | Ryu, (2003); Jiang et al., (2008) |
| Aggregate (Lightweight) | Water reducing agents | Bentz, (2007) |
| Fly Ash | SP/Water Reducing Admixture, Polyvinyl alcohol<br>Fiber | Wu et al., (2012); Yıldırım et al., (2018); Hung and Su,<br>(2016); Sahmaran et al., (2013) |
| Fly ash | Mineral admixture and SP | Wu et al., (2012); Hung and Su, (2016); Sahmaran<br>et al., (2013) |
| Hydrated lime with FA | HRWRA and PVA fiber | Yıldırım et al., (2018) |
| BFS (Blast Furnace Slag), Limestone Powder | SP, Polyvinyl alcohol Fiber | Qian et al., (2009) |
| BFS | – | Sahmaran et al., (2013); Tittelboom et al., (2012);<br>Sahmaran et al., (2015) |
| Chemical additive, Geomaterial | SP | Ahn and Kishi (2010) |
| Steel Fiber | FA, SP, Sf (Silica fume) | Chen et al., (2022) |
| PVA fiber | SP and Sf | Yang et al., 2022; Kan and Shi (2012; Yang et al., (2009;<br>Zhu et al., (2012; Sahmaran 2011 |
| Nano filler (Nano-SiO)<br>2 | FA and SP | Wang et al., (2018) |
| Carbon Fiber | PVA fiber, Fly Ash, Extreme Range Water reducing | Siad et al., (2018) |
|  | agents |  |
| PP(Polypropylene) fiber | SP | Choi et al., (2016) |
| Calcium Carbonate ­(CaCO), Steel fibers<br>3 | Polycarboxylate SP | Kim et al., 2019) |
| CaCO and Un hydrated Cement<br>3 | Sf | Granger et al., (2005) |
| Curing agent (LWA) | HRWRA​ | Henkensiefken et al., (2009) |
| Fly Ash | SP, Sf | Jiang et al., (2019) |
| Silica Microcapsules | High efef ctiveness of polycarboxylate SP | Calvo et al., (2017) |

## PDF Page 007

```text
Page 7 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 6  Autonomous self-healing A using spherical capsules, B using cylindrical capsules, C using a vascular channel system, D propagating cracks 
(Talaiekhozani & Abd Majid, 2014), E rupturing cracks and filling cracks with glue

The healing process is initiated once the healing sub-
stances are discharged from containers and can respond 
to stimuli, such as exposure to air (Kim et  al., 2016b), 
moisture (Kim et al., 2016a; Lee et al., 2018), heat (Choi 
et  al., 2015), or contact with the cementitious matrix 
(Dry, 1994, 2000; Mihashi et  al., 2000; Nishiwaki et  al., 
2011; Wiktor & Jonkers, 2011).

2.2.1  Microencapsulated Self‑healing Materials
Microencapsulation technology is a pre-existing concept 
that incorporates a healing agent encapsulated within a 
shell material, which is integrated into the concrete mix-
ture. Cracks that develop in concrete throughout its ser-
vice life result in stress accumulation at the fracture tip, 
which facilitates crack propagation and causes the micro-
capsules to rupture, releasing the encapsulated heal-
ing agent. When the healing agent is released, it fills the 
cracks and reacts with the curing agents in the concrete 
matrix. This interaction generates a chemical reaction, 
where the formation of a self-healing product occurs 
to enable the repair of cracks (Alaneme et al., 2020; Du 
et al., 2021; Tittelboom & Belie, 2013). Fig. 7 shows the 
microencapsulation technology.

Several external stimuli, such as pH (Dong et  al., 
2015), mechanical stress (Xu et al., 2021), ions (He et al., 
2015), light (Kim et  al., 2013) and temperature (Wang 
et al., 2021), have been employed to initiate the release 
of microcapsules in self-healing systems and can be 

categorized into physical and chemical stimuli. Chemi-
cal activation is mainly the breakage of the microcapsule 
shell through reactions of chemicals or by regulating the 
release rate of the healing agent (He et al., 2015) (Dong 
et  al., 2015). On the other hand, physical activation is 
mostly due to mechanical mechanisms such as stress or 
crack growth that led to the bursting of microcapsules. 
Lv et  al. (2016) fabricated microcapsules with phenol‒
formaldehyde resin shells that were very sensitive to the 
applied mechanical force and could be broken to release 
the healing agent. Chemical and physical initiating modes 
are employed to control the release of healing agents and 
enable self-healing of materials under various environ-
mental or mechanical stimuli.

2.2.1.1  Preparation Methods  Currently, there are more 
than 200 methods for preparing microcapsules (Liu et al., 
2023), which have various advantages concerning size, 
form, shell thickness, mechanical characteristics and the 
interaction between the shell material and the healing 
system. Shell construction is a significant deciding fac-
tor in whether healing agents can effectively be delivered 
to cracks when both organic and inorganic materials are 
used. Organic materials include but are not limited to 
urea‒formaldehyde resins (Dong et  al., 2017; Xu et  al., 
2021), poly(methyl methacrylate)(Araújo et  al., 2018), 
poly(lactic acid) (Sinha et al., 2021), gum (Al-Tabbaa et al., 
2019), and paraffin wax (Du et al., 2019; Xu et al., 2021), 
```

## PDF Page 008

```text
Page 8 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Table 2  Elements used in autonomous self-healing concrete

Healing components
Healing techniques
Healing agents
Size
References

Length
Dia(mm)

–
50 mm
0.67,0.93,0.96,1
Kim et al., (2014); Kim 
et al., (2016a)

NiTi (Nitinol) SMA fibers 
with thermal processing

SMA (Shape memory 
alloy embedded) 
technique

–
44–49 mm
1 mm
Kim et al., (2016b); Lee 
et al., (2018)

–
–
50 mm, 29–35 mm
0.67,1.08,1 mm
Kim et al., (2016a); Kim 
et al., (2016b); Lee et al., 
(2018)

SMA fiber NiTiNb 
with thermal processing

–
–
30 mm
2, 0.965 mm
Choi et al., (2015); Ali 
et al., (2026)

NiTi SMA wires 
with electrical actuating

Glass tubes
Vascular
Saturated Ca (OH)2
–
Outer = 5 mm, 
inner = 4 mm

Electrolyte solutions 
with
Direct current

Electrodeposition
ZnSO4, ­AgNO3, ­CuCl2, 
Mg ­(NO3)2

Taqa et al., (2022)

–
–
Ryu (2003); Jiang et al., 
(2008); Otsuki and Ryu 
(2001)

Heat shrinkable tube
Vascular
Cyanoacrylate, Na₂SiO3
–
3.2 mm
Wang et al., (2022b)

Polypropylene tubes
Vascular
Na₂SiO3
–
4 mm
Davies et al. (2016)

Porous concrete core
Vascular
Epoxy
35 mm
Sangadji and Schlangen 
(2012)

Glass fibers
Vascular
C5H8O2
–
–
Dry (1994)

Capsule
Na₂SiO3
–
40–800 µm
Pelletier et al., (2011)

Polyurethane micro-
capsules

Phenol–formaldehyde
Capsule
Na₂SiO3 solution
290, 98–632 µm
Kanellopoulos et al., 
(2016)

Melamine microcapsule
Capsule
Bacillus sphaericus
LMG 22,557

–
5 µm
Wang et al., (2014)

Clay capsules
Capsule
Nutrients, ­C6H10CaO6
–
2–4 mm
Zemskov et al., (2011)

Soda glass tubes
Capsule
Minerals
50 mm
Inner = 6.15 mm
Kanellopoulos et al., 
(2015)

Polymeric tubes
Capsule
Epoxy resins
50 mm,100 mm
Inner = 3 mm, 
Outer = 5 mm

whereas glass (Araújo et al., 2018) and silica (Tan et al., 
2016) materials are also employed. The healing agents by 
which these shells are formed are polyurethanes (Beglari-
gale et al., 2018), isocyanates (Tan et al., 2016), toluene 
diisocyanate (Du et  al., 2019), dicyclopentadiene (Gil-
ford et al., 2014), epoxy resins (Dong et al., 2017), highly 
absorbed polymers (Feng et  al., 2020), and other inor-
ganic sodium silicates (Al-Tabbaa et al., 2019). Further-
more, the use of ultraviolet-curing adhesives in a concrete 
self-healing system has recently been considered. Lv et al. 
(Alaneme et al., 2020) reported that UV-curing adhesives 
achieve the same mechanical properties, water absorption 
and water permeability as the initial concrete after cracks 
have been repaired. The preparation techniques of micro-
capsules can be categorized into physical, chemical, and 
physicochemical techniques, depending on the develop-
ment of capsule shell creation (Kanellopoulos et al., 2017; 
Liu et al., 2023). Some of the traditional techniques that 
are commonly used are spray drying (Jiang et al., 2021; 
Muhoza et  al., 2023) and melt polycondensations (Du 

Zhu et al., (2015)

et al., 2019, 2020). Spray drying means that the core mate-
rial is dispersed in a polymer solution and emulsified, 
which is then transformed into a similar spherical drop-
let. When hot air is blown over water, the droplets dry 
and encapsulate the core material in the microcapsules. 
This method is quick and easy to implement, although it 
yields rather weak shells that are easily prone to crack-
ing and eventual leakage (Muhoza et  al., 2023). Melt 
polycondensations, on the other hand, require melting of 
the shell material, incorporation of the core material and 
solidification in an inert liquid medium. This method is 
simple, effective and does not involve any reactions dur-
ing the process, although the selection of the shell and 
core material is critical (Liu et al., 2023). Li et al. (2021) 
synthesized microcapsules through melt polycondensa-
tions, where TDI was used as the core material, which 
reacts with water and thus promotes crack healing. The 
formed capsules are spherical and have equal diameters. 
The preparation and mechanism of the microcapsules are 
shown in Fig. 8.
```

[EXTRACTION_LIMITATION: physical PDF page 008: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

### Detected grid for Table 2

| Healing components | Healing techniques | Healing agents | Size |  | References |
| --- | --- | --- | --- | --- | --- |
|  |  |  | Length | Dia(mm) |  |
| NiTi (Nitinol) SMA fibers<br>with thermal processing | SMA (Shape memory<br>alloy embedded) | – | 50 mm | 0.67,0.93,0.96,1 | Kim et al., (2014); Kim<br>et al., (2016a) |
|  | technique | – | 44–49 mm | 1 mm | Kim et al., (2016b); Lee<br>et al., (2018) |
| SMA fiber NiTiNb<br>with thermal processing | – | – | 50 mm, 29–35 mm | 0.67,1.08,1 mm | Kim et al., (2016a); Kim<br>et al., (2016b); Lee et al.,<br>(2018) |
| NiTi SMA wires<br>with electrical actuating | – | – | 30 mm | 2, 0.965 mm | Choi et al., (2015); Ali<br>et al., (2026) |
| Glass tubes | Vascular | Saturated Ca (OH)<br>2 | – | Outer = 5 mm,<br>inner = 4 mm | Taqa et al., (2022) |
| Electrolyte solutions<br>with<br>Direct current | Electrodeposition | ZnSO ­AgNO, ­CuCl,<br>4, 3 2<br>Mg ­(NO)<br>32 | – | – | Ryu (2003); Jiang et al.,<br>(2008); Otsuki and Ryu<br>(2001) |
| Heat shrinkable tube | Vascular | Cyanoacrylate, Na₂SiO<br>3 | – | 3.2 mm | Wang et al., (2022b) |
| Polypropylene tubes | Vascular | Na₂SiO<br>3 | – | 4 mm | Davies et al. (2016) |
| Porous concrete core | Vascular | Epoxy |  | 35 mm | Sangadji and Schlangen<br>(2012) |
| Glass fibers | Vascular | CHO<br>5 8 2 | – | – | Dry (1994) |
| Polyurethane micro-<br>capsules | Capsule | Na₂SiO<br>3 | – | 40–800 µm | Pelletier et al., (2011) |
| Phenol–formaldehyde | Capsule | Na₂SiO solution<br>3 |  | 290, 98–632 µm | Kanellopoulos et al.,<br>(2016) |
| Melamine microcapsule | Capsule | Bacillus sphaericus<br>LMG 22,557 | – | 5 µm | Wang et al., (2014) |
| Clay capsules | Capsule | Nutrients, ­CH CaO<br>6 10 6 | – | 2–4 mm | Zemskov et al., (2011) |
| Soda glass tubes | Capsule | Minerals | 50 mm | Inner = 6.15 mm | Kanellopoulos et al.,<br>(2015) |
| Polymeric tubes | Capsule | Epoxy resins | 50 mm,100 mm | Inner = 3 mm,<br>Outer = 5 mm | Zhu et al., (2015) |

## PDF Page 009

```text
Page 9 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 7  Microencapsulation technology: A, B microscopic view of microcracks, microcapsules and self-healing zones; C SEM analysis of DCPD–CNT–
UF (dicyclopentadiene–multiwalled carbon nanotubes–urea–formaldehyde) with no cracks; D self-healing effect of DCPD–CNT–UF capsules

Techniques that make use of chemical means to pro-
duce microcapsules comprise interfacial polymerization 
and in situ polymerization (Dong et al., 2013, 2017; Tan 
et al., 2016; Xu et al., 2021). In the interfacial polymeri-
zation technique, the monomers are dissolved in two 
phases and as the reaction proceeds the monomers are 
diffused to the interface and polymerized around the 
guiding agent to create microcapsules. Tan et al. (2016) 
utilized this technique by employing a polyurethane core 
material and fine-tuning the emulsification and polym-
erization process to obtain uniformly smooth spherical 
microcapsules with dimensions of 60–120  µm. In  situ 
polymerization is a technique that involves the polymeri-
zation of monomers within a continuous phase; the mon-
omers are then cross-linked to create macromolecules 
that are embedded in the core material (Liu et al., 2023). 
This is a popular method for the preparation of self-heal-
ing microcapsules because of its efficiency. Dong et  al. 

(2013) synthesized microcapsules through in situ polym-
erization employing urea–formaldehyde, which is mainly 
used for shells, and epoxy, which is mainly used as a core 
material for self-healing cementitious composites.

2.2.2  Microbial Self‑healing
2.2.2.1  Immobilization of Materials  The ability to pro-
tect concrete can be considered an essential advantage of 
microbial self-healing technology, as it can heal all surface 
or internal microcracks, which appear due to mechanical 
loads or various chemical effects from the environment. 
In this approach, micro-organisms are introduced into 
the mixture to succeed in the concrete matrix, where they 
metabolize the minerals and produce calcium carbon-
ate (calcite). These metabolic activities create carbonate 
ions, and in the presence of calcium ions, microbes con-
tribute to biomineralization to form calcium carbonate 
crystals. These crystals are capable of precipitating within 
```

## PDF Page 010

```text
Page 10 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 8  Preparation and mechanism of microcapsules (isocyanate prepolymers)

cracks and enable the healing process of the affected con-
crete. Notably, immobilization has become an important 
approach for achieving self-healing materials, especially 
for protecting MICP-contaminated micro-organisms 
(Balam et  al., 2017; Biswas et  al., 2010; Intarasoontron 
et al., 2021; Wiktor & Jonkers, 2011; Xu et al., 2020). In 
the case of bacteria-based self-healing concrete, immobi-
lization is understood as the ability to restrict the motion 
of bacterial cells, whether they are active or in the form 
of spores. Importantly, the process of immobilization can 
be carried out in different ways. The applied techniques 
focus on immobilizing bacteria by placing the bacteria in 

a shell-like structure or adsorbing bacterial cells on a solid 
support. Some of these techniques include adhesion bind-
ing, covalent bonding and ionic bonding (Martins et al., 
2013). It is necessary to stabilize these bacteria, so that 
they efficiently contribute to the self-healing process; oth-
erwise, increased mobility renders the bacteria inactive. 
The use of bacteria in cement-based materials over the 
last decade is presented in Fig. 9.

Overall, to create an efficient self-healing product, 
the loading capacity of the techniques must be com-
bined with the effectiveness of the immobilization pro-
cess in preventing bacterial activation. For this purpose, 
```

## PDF Page 011

```text
Page 11 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 9  Incorporation of bacteria in cement-based materials

different carrier materials have been explored, such 
as glass (Kanellopoulos et  al., 2015), expanded per-
lite (Zhang et al., 2017), hydrogels (Delesky et al., 2023; 
Intarasoontron et al., 2021; Wang et al., 2014a), sodium 
alginate (Intarasoontron et  al., 2021), natural fibers 
(Chandra et al., 2026; Rauf et al., 2020), alkali-activated 
lightweight aggregates (LWAs) (Balam et al., 2017; Khaliq 
& Ehsan, 2016), and recycled aggregates (Khushnood 
et  al., 2020; Liu et  al., 2020). These materials provide 
various ways of encapsulating and protecting bacteria 
to increase the stability and efficiency of the self-healing 
mechanism. Fig. 10 shows the impact of using different 
immobilizers.

The crack healing technology is shown in Fig. 11, and 
the final crack widths resulting from the use of different 
bacteria are displayed in Fig. 12.

MICP promotes the formation of calcium carbon-
ate precipitates, which are compatible with the con-
crete matrix, have minimal environmental effects 
and are uniformly distributed in the mixture as the 
micro-organisms applied are small (Li et  al., 2024; 
Shadhar et al., 2023; Xu et al., 2021). Therefore, MICP 
technology focuses on a startling interest in realiz-
ing self-healing concrete. This process starts with the 
strengthening of cementitious materials with micro-
organisms, which remain inactive in structures until 
cracks occur in the concrete. When water and oxygen 

enter cracks, micro-organisms are awakened from 
their dormant state, and their metabolic activities are 
initiated. This activity results in the formation of CO₂, 
which then acts as a nucleus to chelate ­Ca2⁺ ions from 
the surrounding environment (Li et  al., 2024; Warren 
et al., 2001). This constant microbial action over time 
causes the deposition of calcium carbonate, thereby 
gradually filling and cementing the crack, resulting 
in total crack closure (Feng et  al., 2022). MICP can, 
therefore, constitute a viable sustainable method of fix-
ing microcracks in concrete to increase its life span in 
construction. The self-healing process involves micro-
organisms, which produce extracellular carbonate by 
different metabolic activities, such as urinalysis, nitrate 
reduction, sulfate reduction, organic acid oxidation, 
and reduction of carbon dioxide (Chu et al., 2012; Erşan 
et  al., 2016; Nodehi et  al., 2022). Recent research has 
focused mainly on urea hydrolysis, nitrate reduction, 
and organic acid oxidation (Feng et  al., 2022; Tabal-
vandani et al., 2023); however, the mechanism of urea 
hydrolysis is more common in concrete self-healing 
systems. In this pathway, urea is hydrolyzed to carbon-
ate and ammonium ions, and the latter combines with 
calcium ions to form calcium carbonate precipitates. 
These precipitates contribute to sealing those defects 
by hindering the penetration of water and detrimental 
ions, as well as enhancing the general characteristics 
```

## PDF Page 012

```text
Page 12 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 10  Final crack width using different immobilizers

Fig. 11  Healing of cracks with MICP technology; A precipitation of cement-based material, B injection and direct addition of bacteria, C calcite 
morphology because of microbe induction, D bacterial effect on cracks after 28 days

of the cementitious system. Varenyam et  al. (2010) 
reported that the concrete strength of the concrete 
with the presence of bacteria such as Lactococcus and 
Bacillus sphericus was up by about 32 MPa in 28 days 
and the water absorption reduced by nearly six times 
in 168  h. Overall, the microbial self-healing of con-
crete goes through five major stages, which are crack 

development, bacterial activation, chemical reactions, 
crack sealing and calcium carbonate precipitation 
(Nodehi et al., 2022; Tang & Xu, 2021).

From a technological maturity perspective, the self-
healing approaches discussed in this review can be 
broadly classified into established and emerging tech-
niques. Autogenous healing is the most well-understood 
```

## PDF Page 013

```text
Page 13 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 12  Final crack width in response to different bacteria

and widely implemented mechanism due to its intrinsic 
nature, low cost, and compatibility with conventional 
concrete, although its effectiveness is limited to very 
small crack widths. Capsule-based and vascular self-
healing systems have reached an advanced experimental 
stage and are considered semi-mature technologies, with 
several successful large-scale laboratory and pilot appli-
cations demonstrating their potential for practical use. In 
contrast, microbial-based healing, nanomaterial-assisted 
systems, and shape memory material-based approaches 
remain largely in the developmental stage, as chal-
lenges related to long-term durability, survival of healing 
agents, cost, and large-scale implementation still need to 
be addressed. More recently, data-driven and machine 
learning-assisted self-healing frameworks have emerged 
as next-generation techniques that enable performance 
prediction, mix optimization, and intelligent monitoring, 
but their application is currently limited by data availabil-
ity and standardization issues. This classification high-
lights the transition of self-healing concrete from passive 
natural healing toward autonomous, intelligent, and 
sustainable systems and provides a clearer roadmap for 
future research and field implementation.

2.3  Autonomic Healing
The autonomic self-healing system is shown in Fig.  13. 
Self-healing through autonomic concrete healing is an 
artificial self-healing process in which a healing agent is 
infused into the concrete to allow crack healing or block-
age without the involvement of any external mechanism, 

which is usually performed at ambient temperature 
(Sidiq et al., 2019).

Indeed, this healing process can occur through chemi-
cal or biological means. Chemical self-healing involves 
the incorporation of chemical compounds into the 
concrete, often via methods such as hollow pipettes 
or encapsulation, with two distinct modes: active and 
passive. The active mode requires the use of chemi-
cal reagents provided from outside, whereas in the pas-
sive mode, the healing agents are released whenever 
crack formation occurs, and no external energy input 
is required (Dudek & Stryszewska, 2024). Self-healing, 
on the other hand, involves the use of biological agents, 
such as bacteria, which are capable of precipitating other 
chemicals necessary for the healing process. Differ-
ent forms of micro-organisms that may be used include 
spores, microbial broth, or encapsulated forms, and they 
are selected on the basis of their capacity to endure dif-
ficult situations, such as those in the soil, acid springs, 
and water bodies. First, spores are used instead of bacte-
ria, because they can be activated only by the conditions 
existing in the concrete, such as pH, temperature, and 
moisture. However, methods such as encapsulation and 
vascular networks, which can shield micro-organisms 
from the concrete environment, are usually elaborate 
and expensive. Nevertheless, biological self-healing is 
an environmentally friendly method, although its practi-
cal application faces technical difficulties. The quantita-
tive performance of the major self-healing techniques 
reported in the literature is comparatively summarized in 
```

## PDF Page 014

```text
Page 14 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 13  System of autonomic self-healing using cementitious material

Table 3, including their crack-healing capacity, strength 
recovery, durability enhancement, relative cost, and level 
of technological maturity.

3  Organic Materials
The organic material is shown in Fig. 14, and its perfor-
mance is discussed in Table 4. The immobilization of bac-
teria in self-healing concrete is greatly facilitated by the 
incorporation of organic materials into the cementitious 
matrix, where they play a critical role in protection and 
structural reinforcement.

For this purpose, several categories of organic immo-
bilization materials have been studied, such as hydro-
gels (Wang et  al., 2014a), chitosan (Wang et  al., 2018), 
melamine (Ghaffar et al., 2020), natural fibers (Chandra 
et al., 2026; Rauf et al., 2020) and sodium alginate (Intara-
soontron et  al., 2021). These materials include carbon 
atoms bonded to elements, such as nitrogen, oxygen and 
hydrogen, which provide certain benefits. Organic mate-
rials include natural fibers and hydrogels, which are less 
expensive, environmentally friendly, and nonhazardous 
and can support bacteria. They also have a high water-
absorbing capacity, which is ideal for the germination 
of spores. These materials may also offer fiber bridging, 
which works to inhibit crack extension and ensure that 
the crack surfaces remain engaged for more effective 
healing. Nonetheless, the use of natural fibers can be a 
disadvantage, since they tend to degrade under highly 
alkaline conditions (Tittelboom & Belie, 2013), which can 
reduce the efficiency of self-healing composites. In addi-
tion, questions have been raised about the performance 
of cementitious materials in terms of their mechanical 
properties (Choi et al., 2015). There could be a solution to 

this by applying a coat to the fibers, leading to increased 
interfacial adhesion and the ability to withstand condi-
tions in cementitious matrices. The techniques of micro-
encapsulation, including sodium alginate and melamine, 
offer further protection to the bacterial healing agent 
from the harsh environment of concrete. These micro-
capsules can be produced with large loading capacities; 
however, they are relatively expensive, and their prepa-
ration process is somewhat cumbersome, which reduces 
their versatility.

4  Inorganic Materials
Inorganic materials are characterized by a lack of carbon‒
hydrogen bonds and have been shown to have potential 
for use in self-healing concrete as carrier materials. As 
indicated in Fig. 15 and Table 5, several inorganic mate-
rials have been examined in technical literature with 
respect to their self-healing ability and performance. 
However, the application of porous inorganic carriers has 
several disadvantages, especially in terms of stability and 
performance. This variability has often been attributed 
to higher interfacial areas that can result from the use of 
recycled materials, such as recycled concrete aggregates, 
thus reducing the consistency of the material’s efficiency 
(Han et  al., 2022; Mejdoub et  al., 2017; Mihashi et  al., 
2000; Risdanareni et al., 2020; Shaheen et al., 2019; Wang 
et al., 2022; Zhang & Lu, 2021). Furthermore, larger pore 
sizes may not adequately shield the immobilized bacteria 
from the effects of the highly alkaline pore solution, thus 
washing out the bacteria. This problem originates from 
the poor physical contact between the porous inorganic 
material and the bacterial cell wall, including hydrogen 
bonding. One of the possible ways of addressing these 
```

## PDF Page 015

```text
Page 15 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Very low
Field applicable
Hearn, (1998); Edvardsen(1999)

and reduced permeability
High
Research stage
Wang et al., (2018); Dry (2000)

Moderate
Commercially available
Mousavi et al., (2021); Xi et al., 

ity under loading
Very high
Experimental
Chen et al., (2021); Kim et al., 

reduction and crack filling
High
Pilot scale
Pelletier et al., (2011); Kanel-

cycles
Long-term sealing efficiency
Very high
Experimental pilot
Wang et al., (2022b); Davies 

and reduced water ingress
Moderate
Pilot scale
Justs et al., (2015); Snoeck 

and chloride resistance
Moderate–high Field trials emerging
Jonkers et al., (2010); Rauf 

et al., (2020); Zhang et al., 

lopoulos et al., (2016)

strength recovery
Durability improvement
Relative cost
Technological maturity Key references

et al., (2014)

et al. (xxxx)

(2017)

(2014)

(2023)

and mechanical recovery
Improved structural durabil-

Improved internal curing 

Excellent water tightness 

tinued hydration
Crack sealing under wet 

conditions; permeability 

35.8%
Significant permeability 

Table 3  Quantitative comparison of major self-healing concrete techniques based on reported studies

tures
 ≤ 0.40 mm
Moderate strength recovery
Enhanced self-sealing 

and durability in wet 

increases up to ≈ 50%
Matrix densification 

reduction

exposure

healing)
High due to multiple healing 

32 MPa; major water absorp-
tion reduction

Autogenous healing
 ≤ 0.20–0.30 mm
Limited; dependent on con-

SAP-based systems
≈ 0.10–0.30 mm
Up to full strength recovery 

Capsule-based systems
0.30–0.80 mm
Strength recovery up to ≈ 

Microbial (MICP-based)
0.30–1.00 mm (depending 
on carrier)
Strength increases up to ≈ 

after 28 days (for small 

systems (SMA/ECC)
≈ 0.20–0.50 mm
Effective crack closure 

healing
 ≤ 0.30–0.50 mm
Compressive strength 

Self-healing technique
Typical crack width healed
Healing efficiency/

cracks)

Vascular systems
up to ≈ 1.0 mm (repeatable 

Crystalline/chemical admix-

Shape memory material 

Nanomaterial-assisted 
```

[EXTRACTION_LIMITATION: physical PDF page 015: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 015: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 016

```text
Page 16 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 14  Organic materials: a Coir(Rauf et al., 2020), b micro cellulose fiber, c chitosan, d flax, e microcapsules (melamine–formaldehyde), f jute

Table 4  Organic materials used in previous studies

Materials
Performance
References

Cellulose fibers
Repair of cracks up to 0.07 mm 28 days later
Improve split tensile strength (7.80%)
Cracks self-healing after pre cracked 12.04% (14 days), 10% (28 days)

Chandra et al., (2026)

Chitosan
Repair of cracks up to 0.25 mm after 28 days
Ability to reduce 80% water flow using plain chitosan
Ability to reduce 87% water flow using chitosan having spores

Melamine
Repair cracks up to 0.97 mm after 56 days
Water permeability improved by 10 times

Wang et al., (2018)

Wang et al., (2014)

Hydrogel
Repair cracks up to 0.50 mm after 28 days
Produce ­CaCO3 precipitate more than autogenous healing by 10 times

Jute
Repair cracks up to 0.40 mm after 28 days
Improve 14.1% UPV after 56 days
Improve strength by 98.40%

Flax
Repair cracks up to 0.40 mm after 28 days
Improve strength by 95.10%
Improve 26.1% UPV after 56 days

Coir
Repair cracks up to 0.40 mm after 28 days
Improve 4.1% UPV after 56 days

Wang et al., (2014)

Rauf et al., (2020)

Rauf et al., (2020)

Rauf et al., (2020)

Sodium Alginate
Reduce ultimate load by 70% compared to control mix
Achieved 97.60% ratio of healing after 7 days of healing

issues is to use a coating material to cover the bacterial 
body in the pores for extra protection and improving the 
system’s stability, which is further explained in this paper.

Intarasoontron et al., (2021)

In addition, Erşan et al. (2015) reported that the use of 
diatomaceous earth (DE), expanded clay (EC), and zeo-
lite as additives in mortar samples led to compressive 
strengths of 2%, 1%, and 20.82%, respectively. When a 
```

### Detected grid for Table 4

| Materials | Performance | References |
| --- | --- | --- |
| Cellulose fibers | Repair of cracks up to 0.07 mm 28 days later<br>Improve split tensile strength (7.80%)<br>Cracks self-healing after pre cracked 12.04% (14 days), 10% (28 days) | Chandra et al., (2026) |
| Chitosan | Repair of cracks up to 0.25 mm after 28 days<br>Ability to reduce 80% water flow using plain chitosan<br>Ability to reduce 87% water flow using chitosan having spores | Wang et al., (2018) |
| Melamine | Repair cracks up to 0.97 mm after 56 days<br>Water permeability improved by 10 times | Wang et al., (2014) |
| Hydrogel | Repair cracks up to 0.50 mm after 28 days<br>Produce ­CaCO precipitate more than autogenous healing by 10 times<br>3 | Wang et al., (2014) |
| Jute | Repair cracks up to 0.40 mm after 28 days<br>Improve 14.1% UPV after 56 days<br>Improve strength by 98.40% | Rauf et al., (2020) |
| Flax | Repair cracks up to 0.40 mm after 28 days<br>Improve strength by 95.10%<br>Improve 26.1% UPV after 56 days | Rauf et al., (2020) |
| Coir | Repair cracks up to 0.40 mm after 28 days<br>Improve 4.1% UPV after 56 days | Rauf et al., (2020) |
| Sodium Alginate | Reduce ultimate load by 70% compared to control mix<br>Achieved 97.60% ratio of healing after 7 days of healing | Intarasoontron et al., (2021) |

## PDF Page 017

```text
Page 17 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 15  Inorganic materials: a clay aggregate, b iron oxide, c diatomaceous earth, d graphite nanoparticles, e ceramsite particles, and f bentonite 
powder

Table 5  Various inorganic materials immobilized in previous studies

Materials
Properties
References

Expanded clay
Reduce strength slightly (1–3%)
Erşan et al., (2015)

Zeolite
Reduce compressive strength by 20.82%
Erşan et al., (2015)

Metakaolin
Improve compressive strength 5%
Erşan et al., (2015)

Expanded Perlite
Ability to repair 0.27 mm cracks after 56 days
Wang et al., (2014)

Expanded clay
Healed crack after 100 days of 0.46 mm
Wiktor and Jonkers (2011)

Expanded Perlite
Water surface absorption drops 68.18% in 120 min
Alazhari et al., (2018)

Diatomaceous Earth
Reduce strength slightly (1–3%)
Erşan et al., (2015)

Lightweight aggregate
Heal cracks up to 0.52 mm in width
Improve compressive strength 12%

Khaliq and Ehsan (2016)

Diatomaceous Earth
Repair cracks up to 0.17 mm in width
Wang et al.,(2012)

Recycled aggregate
Repair cracks up to 0.70 mm in width
Reduce compressive strength 3%
Improve tensile strength 33.3%

Khushnood et al., (2020)

Ceramsite
Repair crack up to 0.45 mm in width
Improve flexure strength 19%

Xu et al., (2020)

Construction and demolition waste
Repair crack up to 0.28 mm in width
Capability of water absorption is 3.83%

Liu et al., (2020)

Nano particles (iron oxide)
Improve compressive strength 15%
Seifan et al., (2018)

carrier material is chosen for self-healing applications, 
its compatibility with the cementitious matrix is one of 
the key factors. For example, the incorporation of zeolite 
leads to a reduction in the compressive strength of con-
crete by as much as 50%. A similar study by Baradaran 
and Sadeghpour (2023) on the treatment of cementitious 

materials with zeolite showed that the use of this mate-
rial led to a 3.90% reduction in compressive strength; 
however, the same material, when used to immobilize 
bacteria, increased the compressive strength by 13.77%. 
EC has also been used as a medium to carry bacteria, and 
(Wiktor & Jonkers, 2011) used it to repair cracks of up 
```

### Detected grid for Table 5

| Materials | Properties | References |
| --- | --- | --- |
| Expanded clay | Reduce strength slightly (1–3%) | Erşan et al., (2015) |
| Zeolite | Reduce compressive strength by 20.82% | Erşan et al., (2015) |
| Metakaolin | Improve compressive strength 5% | Erşan et al., (2015) |
| Expanded Perlite | Ability to repair 0.27 mm cracks after 56 days | Wang et al., (2014) |
| Expanded clay | Healed crack after 100 days of 0.46 mm | Wiktor and Jonkers (2011) |
| Expanded Perlite | Water surface absorption drops 68.18% in 120 min | Alazhari et al., (2018) |
| Diatomaceous Earth | Reduce strength slightly (1–3%) | Erşan et al., (2015) |
| Lightweight aggregate | Heal cracks up to 0.52 mm in width<br>Improve compressive strength 12% | Khaliq and Ehsan (2016) |
| Diatomaceous Earth | Repair cracks up to 0.17 mm in width | Wang et al.,(2012) |
| Recycled aggregate | Repair cracks up to 0.70 mm in width<br>Reduce compressive strength 3%<br>Improve tensile strength 33.3% | Khushnood et al., (2020) |
| Ceramsite | Repair crack up to 0.45 mm in width<br>Improve flexure strength 19% | Xu et al., (2020) |
| Construction and demolition waste | Repair crack up to 0.28 mm in width<br>Capability of water absorption is 3.83% | Liu et al., (2020) |
| Nano particles (iron oxide) | Improve compressive strength 15% | Seifan et al., (2018) |

## PDF Page 018

```text
Page 18 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

to 0.46 mm after 100 days, which was attributed to the 
porosity of the EC particles. Nevertheless, S. (Han et al., 
2019) noted that the pores of expanded clay particles 
were between 10 and 100 µm in size, which could affect 
the healing efficiency on its own. While the pore sizes of 
EC particles are much larger, ranging from 20 to 140 µm, 
than those of bacterial cells, which range from 1 to 3 µm 
in size (Wang et al., 2014a), these pores provide limited 
space for the adsorption and growth of bacteria when the 
healing process is initiated. It may also control bacterial 
movement and possibly reduce bacterial proliferation, 
thus maintaining bacterial injury and enhancing suc-
cessful healing. Another inorganic material employed for 
bacterial immobilization is expanded perlite (EP), which 
is also popular because of the porous and easily accessible 
surface of EP, which makes it ideal for use as a bacterial 
support matrix. A study by Ke et al. (2020) investigated 
the use of EP as a carrier and reported that the mate-
rial was capable of absorbing large amounts of water, 
where under vacuum, the EP could absorb 275%, and 
under normal conditions, it could absorb 366% within 
24 h. Another study Alazhari et al., (2018) reported that 
the water absorption capacity of EP was 146%, which 
proves that EP has a large capacity to carry and absorb 
water. However, Jiang et al., (2020) noted that cracks up 
to 0.27  mm in size could be healed by EP loaded with 
bacteria, and the permeability reduction was found to 
be 46.15% with the use of EP. In contrast, the utiliza-
tion of EP as a carrier for self-healing concrete reduced 
the surface water absorption by 68.18%, where samples 
containing EP with nutrients and spores reached water 
absorption, such as uncracked samples, in 120  min. In 
addition, the study conducted by Yan et al. (2023) exam-
ined the behavior of S. pasteurii immobilized in EP and 
established that there was a drastic improvement in the 
maximum crack width healed (up to 0.71 mm), whereas 
the amount of flexural strength that was recovered after 
treatment by water immersion was considered impressive 
at 102.4% healing, and the material was even stronger 
than before the formation of the crack.

A similar idea has also been applied to Diatomaceous 
Earth (DE), which has a low density, an open framework, 
and a high surface area of 300 ­m2/g. According to a study 
conducted by Wang et al. (2012), DE particles have pores 
ranging from 0.1 µm to 0.5 µm. The problem with bac-
terial loading in DE is its smaller pore size; the bacterial 
cells are 6–10 times larger than the DE pore spaces and, 
therefore, limit the loading capacity of the material. This 
limitation, however, is similar to what Han et al. (2019) 
encountered with expanded clay (EC). Thus, Wang et al. 
(2012) noted that only cracks up to 0.17  mm could be 
healed via DE, because the width of the cracks may have 
been too narrow to provide adequate space for bacterial 

growth under ideal conditions. On the other hand, 
Orozco and Urbino (2022) examined the effects of DE 
and lightweight aggregate (LWA) on the immobilization 
of Bacillus cibi and reported that DE resulted in a slight 
increase of only 0.22% in compressive strength, implying 
a negligible influence on the initial strength of the mor-
tar samples. Erşan et al., (2015) reported that the com-
pressive strengths of DE-treated samples are similar to 
those of reference samples and thus concluded that the 
mechanical properties of concrete are not compromised 
by DE treatment.

Construction and demolition waste (CDW) constitutes 
30–35% of the global solid waste (Ghaffar et  al., 2020), 
which makes CDW a potential source of recycling for 
sustainable construction. This approach of using materi-
als such as CDW as bacterial carriers presents a chance to 
reduce impacts on the environment and the exploitation 
of natural resources. Khushnood et al. (2020) examined 
RCAs as carriers for nonureolytic bacteria and dem-
onstrated that with the help of these bacteria, 0.70 mm 
crack widths were fully healed, and 73% of the concrete 
compressive strength was recovered after 28  days of 
healing. Likewise, Han et  al. (2022) reported a similar 
decrease of 3.3% in water absorption rates after bacteria 
were immobilized in recycled concrete aggregates. Wang 
et al. (2022) also demonstrated the feasibility of immo-
bilizing bacterial spores in recycled concrete aggregates, 
and the concrete regained 99.2% water tightness. Despite 
the emphasis placed on the studies of recycled aggre-
gates and the work done in strength recovery, perme-
ability reduction and crack healing, there is a deficiency 
of information concerning the nanostructural bonding 
of CDW materials with ­CaCO3 and the cementitious 
matrix. Thus, knowledge of these bonding mechanisms 
can be beneficial for enhancing the global mechanical 
behavior of self-healing concrete. Furthermore, Wang 
et  al. (2022) reported poor bacterial containment by 
observing that 12.3% of bacterial spores were released 
from recycled aggregates. This issue has been highlighted 
by earlier researchers (Chandra et al., 2026; Risdanareni 
et  al., 2020; Zhang et  al., 2017), who noted that leak-
age could be prevented via the use of coating materials. 
Further studies can focus on the further development of 
compatible coating materials at the macro, micro, and 
nanolevels to enhance the understanding of the posi-
tive and negative aspects of CDW-based carriers in self-
healing concrete systems presented in this research. The 
application of nanoparticles in construction materials has 
numerous benefits, including improved concrete hard-
ness by increasing the packing fraction. Shaheen et  al. 
(2016a) also focused on self-healing of concrete using 
nano/microparticles as bacterial carriers. They reported 
that, for samples containing iron nano/microparticles, 
```

## PDF Page 019

```text
Page 19 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

the compressive strength was 46% after 28 days of cur-
ing, whereas for samples containing bentonite nano/
microparticles, the compressive strength was only 31%. 
On the other hand, Khaliq and Ehsan (2016) studied the 
utilization of graphite nanoparticles and reported that 
cracks as large as 0.38  mm healed effectively. In addi-
tion, Shaheen et al. (2019) reported greater healing with 
iron oxide nano/microparticles (INMPs) up to 1.20 mm 
in size during crack healing. As mentioned before, the 
use of INMP to improve crack healing was greatest, and 
the small particle size facilitated good dispersion of bac-
teria and improved self-healing. However, nanoparticles 
are also highly important for increasing the mechanical 
strength of cementitious materials. These smaller parti-
cles can penetrate the gaps and thus enhance the parti-
cle packing within the matrix and, therefore, enhance 
the strength of the matrix. The incorporation of nano-
particles enhances the compressive strength by 9–50%, 
and some work has revealed a 50% increase in compres-
sive strength at 0.3% cement weight (Mejdoub et  al., 
2017). Since nanomaterials, including GNP, INMP, and 
BNMP, have demonstrated potential for self-healing 
and mechanical performance, research on cheaper and 
renewable resources such as nanocellulose could reveal 
effective bacterial carrier materials at a lower cost.

5  Machine Learning Approaches for Self‑Healing 
Concrete
This indicates that the development of artificial intelli-
gence (AI) has spectacularly impacted different industries 
(Abioye et al., 2021; Zhang & Lu, 2021). Many aspects of 
ML have received much attention because of their abil-
ity to forecast and enhance the properties of concrete 
(Cai et al., 2020; Chaabene et al., 2020; Kang et al., 2021). 
AI and ML methods are gradually being introduced to 
investigate and improve the self-healing performance of 
materials in terms of cracks and other damage within 
the framework of self-healing concrete. Using big data 
from experimental research, AI algorithms can simulate 
and estimate the actions of self-healing systems, such 
as the release of healing compounds in concrete struc-
tures. Machine learning models, such as neural networks 
or decision trees, can enhance the dispersion of heal-
ing agents within the concrete matrix in an efficient and 
long-lasting manner. Moreover, AI can help measure per-
formance during operation by incorporating monitoring 
sensors into concrete structures, which can alert them 
when damage occurs and prevent structures from deteri-
orating or collapsing, making infrastructures sustainable 
and more reliable. Huang et al. (2022) investigated bac-
terial-based self-healing concrete (BSHC) via three types 
of healing systems: urolytic bacterial healing concrete 
(UBHC), aerobic bacterial healing concrete (ABHC), 

and nitrifying bacterial healing concrete (NBHC). These 
systems use bacteria to precipitate calcium carbonate 
­(CaCO3), which forms a layer over cracks. The study 
used 22 influencing factors, such as bacterial type, nutri-
ent type, crack width, healing time and curing environ-
ment. It was noted from the experimental data that the 
crack width and healing time affect the HP, where the 
UBHC healed the fastest but was less durable because 
of its ammonia byproduct. The popular machine learn-
ing algorithm known as gradient boosting regression 
(GBR) yields high prediction accuracy (0.956) and an 
RMSE of 6.76% and can serve as a realistic solution for 
BSHC material design. This work shows that there is a 
possibility of utilizing biological systems together with 
AI technology for the sustainable construction of mate-
rials (Huang et al., 2022). Chen et al. (2022) proposed a 
comparative model to predict the self-healing behavior of 
ECCs via single and multiple ML methods. Integral con-
crete mixtures with different ratios of fly ash, silica fume 
and hydrated lime were used, with the effective crack 
width of the samples being primarily cast after 10 cycles 
of wet and dry conditions. The study employed experi-
mental data on the initial crack width and binder com-
positions for ML model training: linear regression (LR), 
support vector regression (SVR), back-propagation neu-
ral network (BPNN), classification and regression tree 
(CART), and ensemble models/stacking. The stacking 
model (Stack_LR) had the highest prediction accuracy, 
with an ­R2 of 0.89 and an RMSE of 6.23 µm, indicating 
that ensemble solutions are among the most efficient in 
the self-healing performance prediction field (Chen et al., 
2022). The performance of the different models is shown 
in Fig. 16.

Tian et al. (2024) examined the potential of AI-based 
genetic algorithms, GEP, and MEP in determining crack 
areas (CrAs) in self-healing concrete (SHC). In this study, 
the dependent variable of CrA was assessed on the basis 
of 684 experimental datasets to determine the effects 
of cement, sand, water, bacteria, and fibers. The predic-
tive efficacy of the MEP model was significantly greater 
than that of GEP, with a coefficient of determination of 
0.93 and an MAE as small as 0.033 mm. SHAP analysis 
revealed that bacteria have a detrimental effect on CrA 
when CrA exceeds a specific level, whereas fibers have 
a positive effect on CrA. Thus, the integration of ML 
models with a GA can enhance SHC design, minimize 
the costs of experimentation, and provide more accu-
rate assessments of durability (Tian et al., 2024). Gupta 
et al. (2021) provided a comprehensive systematic meta-
analysis and incorporated ANNs to improve the self-
healing performance of cementitious materials. The 
study revealed that crack width, the presence of crystal-
line admixtures (CAs) and the healing environment were 
```

## PDF Page 020

```text
Page 20 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 16  Experimental and predicted values of gradient boosting regression; a training, b testing, comparison of crack width using engineered 
cementitious composite, c SEM (stacking ensemble model)

significant parameters influencing the self-healing index 
(SHI). The meta-analysis results indicated that smaller 
cracks with widths less than 75 µm healed much faster 
than wider cracks did, and CAs had a greater influence 
on the SHI (Cohen’s d = 0.2275) than SCMs did. The 
ANN model with six input parameters, i.e., the cement 
dosage, SCM dosage, fiber content, W/C ratio, crack 
width and treatment age, enables precise prediction and 
provides a good framework for developing mix propor-
tions (Gupta et al., 2021). The MEP and GDR models are 
shown in Fig. 17.

Althoey et al. (2022) proposed one of the gene expres-
sion programming (GEP)-based machine learning mod-
els to forecast the crack width after self-healing (CWA) 
within concrete. The analysis involved experimental 

data from 619 studies and evaluated the effect of fly ash 
(FA), silica fume (SF), limestone powder (LP), and crack 
width at first healing (CWF) on CWA. Among the mod-
els, the first-order model SHC–GEP 1 presented the 
highest accuracy in terms of the residuals ­(R2 = 0.938; 
RMSE = 2.799  µm) compared with the conventional 
regression models. The results also reflected an under-
standing of the sensitivity analysis, indicating that CWB 
most strongly affected CWA, which was complemented 
by the proportions of FA, SF and LP (Althoey et  al., 
2022). The predictive analysis is displayed in Fig. 18, and 
the comparison is shown in Fig. 19.

The study conducted by Amjad et al. (2023) employed 
multivariate linear regression (MVLR) in the develop-
ment of an interpretable empirical model for predicting 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 020. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 021

```text
Page 21 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 17  Multiexpression programming of CrA; a correlation between the Exp and Predicted values, b errors and dispersion, c, d gradient descent 
regression model

crack healing in bioinspired self-healing concrete. 
Parameters such as the bacterial strain, immobilizers 
and fractions of the aggregate were incorporated into 
the study, and an empirical equation was tested experi-
mentally (MSE = 0.0057, RMSE = 0.0588). Even though 
the XGBoost model offered the best performance in 
terms of predictive accuracy ­(R2 = 0.95), MVLR offered 
the ability to explain the different parameter effects. The 
correlations revealed that the immobilizers and bacterial 
strains affected the final crack width (FCW) to the great-
est extent and that the other factors were the initial crack 
width and healing period (Amjad et al., 2023). A compar-
ison between the actual and predicted values is shown in 
Fig. 20. A comparison of the indices of crack sealing (ICS) 
and the Taylor diagram is shown in Fig. 21.

Furthermore, ultrahigh-performance concrete is fur-
ther enhanced with the use of Penetron Admix, which, as 
mentioned, promotes self-healing mechanisms through 
crack sealing, as studied by Xi et al. (2023). The concrete 
mix also incorporated 1.5% of the mechanical volume 
of steel fibers to achieve tensile hardening. Performance 
tests, which were conducted in a controlled laboratory 
environment for 6  months and involved three different 
exposure conditions (freshwater, saltwater, and geother-
mal water), established that crack widths of less than 
0.15  mm healed much better and that time was also a 
crucial parameter in crack performance. In this research, 
three new hybrid ML models are proposed (XGBoost–
WOA, XGBoost–GWO, and XGBoost–FPA), and the 
results demonstrate good prediction performance 
```

[EXTRACTION_LIMITATION: complex math on physical PDF page 021. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 022

```text
Page 22 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 18  Predictive analysis of the self-healing concrete (SHC–GEP-1) model

­(R2 > 0.88), so the crack width and exposure time have the 
most significant impacts. As highlighted by this research, 
there is a complementary relationship between the use of 
advanced materials and data-based strategies in improv-
ing the durability and sustainability of UHPC (Xi et al., 
2023).
Machine learning has been increasingly applied to 
predict the mechanical, durability, and healing perfor-
mance of self-healing concrete using structured data-
driven frameworks. Common input parameters include 
binder composition, water-to-binder ratio, bacterial 
type and content, carrier material, curing conditions, 
initial crack width, and healing time, while the outputs 
typically involve strength recovery, crack closure, perme-
ability reduction, and self-healing index. Models such as 
gradient boosting and artificial neural networks trained 
on experimental datasets have achieved high predictive 
accuracy ­(R2 > 0.90), whereas deep learning combined 
with image-based data from microscopy and digital 
image correlation enables automated crack detection and 

healing assessment. A typical ML workflow involves 
database development, data preprocessing, feature selec-
tion (e.g., SHAP or sensitivity analysis), cross-validated 
model training, and performance evaluation using ­R2, 
RMSE, and MAE. These frameworks enable mix design 
optimization and identification of key variables, high-
lighting the role of ML as both a predictive and decision-
support tool for sustainable SHC.

Recent studies have identified data scarcity as one of 
the primary limitations in the application of machine 
learning to self-healing concrete, as most available mod-
els rely on relatively small experimental datasets. To 
address this challenge, synthetic data generation has 
emerged as a promising solution for developing reliable 
and generalized predictive models. Synthetic datasets 
generated through statistical simulation, physics-based 
modeling, or data augmentation techniques can sig-
nificantly expand the training domain without the need 
for extensive laboratory testing. de Oliveira and Ste-
fani (2025) demonstrated that machine learning models 
```

## PDF Page 023

```text
Page 23 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Fig. 19  Comparison between the LRM and GEP models

Fig. 20  Comparison between actual and predicted values. a, b MVLR training and testing
```

## PDF Page 024

```text
Page 24 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 21  Comparison of ICS; a width of crack < 0.15 mm, b width of crack 0.15–0.3 mm, Taylor diagram, c training data, d testing data

trained with synthetic data achieved comparable accu-
racy in predicting the self-healing capacity of concrete to 
those trained on experimental datasets, highlighting the 
potential of this approach for overcoming data limita-
tions. Similarly, Silva et al. (2025) and Deif et al. (2025) 
reported that synthetic data can be effectively used to 
optimize concrete mix design and predict the perfor-
mance of fiber-reinforced and conventional concrete 
systems, reducing experimental cost and time. The avail-
ability of structured datasets for crack width and healing 
progression, such as the deep-learning-ready dataset pro-
posed by Jakubowski and Tomczak (2025), Click or tap 
here to enter text. further supports the development of 
robust computer vision-based SHC monitoring systems. 
In addition, recent ML-based studies on bio-concrete 
incorporating bacterial concentration as an input param-
eter have shown that hybrid datasets combining experi-
mental and generated data improve model generalization 
and predictive performance (Onyelowe et al., 2024).Click 
or tap here to enter text. Therefore, the integration of 

synthetic data generation with ML provides a new path-
way for accelerating SHC design, enabling parametric 
studies, improving model transferability, and reducing 
dependence on large-scale experimental programs. This 
approach represents a significant step toward the practi-
cal and real-time implementation of AI-driven self-heal-
ing concrete systems.

5.1  Limitations and Pitfalls of ML in SHC Research
Recent advances in artificial intelligence have high-
lighted several emerging directions for machine 
learning (ML) in self-healing concrete (SHC) beyond 
conventional predictive modeling. A key limitation in 
current ML applications is the scarcity of large and 
standardized experimental datasets, which often leads 
to overfitting and limited model generalization; recent 
studies have shown that this challenge can be miti-
gated through the use of synthetic and hybrid data-
sets that combine experimental and generated data for 
reliable prediction of healing capacity and mechanical 
```

## PDF Page 025

```text
Page 25 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

performance (Deif et  al., 2025; Oliveira & Stefani, 
2025; Silva et al., 2025). In parallel, deep learning tech-
niques—particularly convolutional neural networks—
are increasingly being employed for automated crack 
detection, crack width quantification, and healing 
assessment from image-based data, enabling continu-
ous and objective monitoring of SHC performance (Fu 
et  al., 2025; Jakubowski & Tomczak, 2025). However, 
the black-box nature of many ML models limits their 
practical applicability in civil engineering; therefore, 
explainable and interpretable ML approaches are gain-
ing importance for quantifying the influence of key 
parameters and improving model transparency (Nan-
durkar et al., 2025; Rajczakowska et al., 2023). In this 
context, physics-informed ML and hybrid ML-mecha-
nistic frameworks that incorporate material laws and 
transport mechanisms have demonstrated improved 
robustness and predictive capability, particularly for 
geopolymer and metakaolin-based self-healing sys-
tems (Ulloa et  al., 2025). Moreover, ML-based multi-
objective optimization is emerging as a powerful tool 
for the design of sustainable SHC mixtures by simulta-
neously optimizing strength, healing efficiency, dura-
bility, cost, and environmental impact (Nandurkar 
et  al., 2025; Onyelowe et  al., 2024). Despite these 
advances, challenges remain in terms of data qual-
ity, model transferability, uncertainty quantification, 
and the lack of benchmark datasets, indicating that 
future research should focus on interpretable, physics-
guided, and sustainability-oriented ML frameworks for 
real-world SHC applications.

Compressive strength
• Split tensile strength
• Modulus of elasticity
• Bending test
• Structural element deformation
• Resonance frequancy analysis

Mechanical 

properties

6  Assessment of Self‑healing Mechanisms
Numerous studies have presented comprehensive litera-
ture on approaches for evaluating self-healing concrete 
performance and efficiency (Baradaran & Sadeghpour, 
2023; Rooij et  al., 2013; Sahmaran et  al., 2013; Seifan 
et al., 2018). These evaluation techniques can be classi-
fied into four main categories. These tests include exam-
ining the sample at a microscopic level, determining the 
chemical makeup of the material, assessing the resist-
ance and durability of the mechanical properties of the 
material. The most popular methods for characterizing 
the self-healing ability of concrete include scanning elec-
tron microscopy and X-ray microtomy, water perme-
ability tests, and chloride diffusion evaluations (Ghaffar 
et al., 2020; Han et al., 2019; He et al., 2015; Jiang et al., 
2020; Justs et al., 2015; Khushnood et al., 2022; Orozco 
& Urbino, 2022). Other commonly used techniques are 
EDS, FTIR, WA tests, USM, MIP, bending tests, and ST 
tests (Abioye et  al., 2021; Chen et  al., 2022; Dry, 1994; 
Dudek & Stryszewska, 2024; Kim et al., 2014; Liu et al., 
2023; Onyelowe et al., 2024; Risdanareni et al., 2020; Tian 
et al., 2024; Wang et al., 2012; Xu et al., 2020). Notably, 
ultrasonic measurement is a method that is traditionally 
assigned to a group of nondestructive testing techniques 
and that evaluates the degree of crack repair by noting 
the changes in the characteristics of the ultrasonic signal 
that flows through the concrete. The performance and 
method analysis results are shown in Fig. 22.

This shows the effectiveness of combining visual and 
numerical approaches to quantify the effectiveness of 
self-healing concrete systems in practical applications. 
The preparation of cracks and the effects of self-healing 
agents are shown in Fig. 23.

• Water absorption
• Water permeability
• Air permeability
• Ultrsonic maeasurement
• Acid Attack resistance
• Freez thaw action
• Sorptivity

Durability
properties

Visual 
observation
Microstructural 

Properties

• SEM(scaning electronic microscope)
• EDX (energy dispersive x-ray)
• ESEM( enviromental scaning electronic 
microscopy)
• X-Ray diffraction analysis
• X-Ray tomography

Fig. 22  Performance and methods of analysis of self-healing concrete

Digital image correlation

• optical microscophy
```

[EXTRACTION_LIMITATION: physical PDF page 025: GUTTER_CROSSING_BLOCK_WITH_VERTICAL_OVERLAP]

## PDF Page 026

```text
Page 26 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 23  Preparation of cracks for self-healing concrete testing; a cracking with various closed loops for the prism sample, b crack opening 
displacement control, c healing of the Ref sample without the addition of minerals, d with the addition of minerals

In addition, further research concerning critical assess-
ments of the performance of concrete under the effects of 
carbonation, sulfate attacks, frost salt scaling, and simi-
lar adversities is lacking. Therefore, the extent to which 
self-healing concrete takes up complex conditions such 
as sulfate ion penetration or freeze‒thaw cycles remains 
relatively restricted (Han et  al., 2022). This tensile test 
includes bending and split tensile tests, and these tests 
are less frequently used than compressive strength tests. 
This is probably because it is almost impossible to evalu-
ate the acceptable mechanical strength of the healed con-
crete on the basis of the loading directions, which include 
compression, tension and bending simultaneously. In 
addition, assessment criteria for self-healing concrete 
are still underdeveloped, with most research centered on 
the external layers of the material rather than attempt-
ing to close the cracks from the inside (Kim et al., 2013). 
Despite this, there are many different approaches to eval-
uation that are designed for laboratory use only, but some 
onsite testing procedures are also employed to evaluate 
self-healing performance. Measuring crack data obtained 

from large-scale crack scanning is accomplished mainly 
via image-based measurement methods that utilize opti-
cal microscopes, digital microscopes and cameras (Wang 
et al., 2022). When the width of a crack exceeds 5 mm, 
linear variable displacement transducers (LVDTs) are 
preferred because of their distance measurement capa-
bility and ability to evaluate multiple microcracks (Ris-
danareni et  al., 2020). LVDTs are primarily displaced 
and, therefore, can be easily used for field measurements; 
however, owing to their fixed position, they cannot effec-
tively measure the nonuniform distribution of strain. For 
that reason, LVDTs are combined with digital image cor-
relation (DIC), a technology that measures displacement 
and strain on the basis of high-quality picture sequences 
obtained in a cyclic manner. As nondestructive opti-
cal instruments, DIC cameras can reveal surface cracks 
and repair activities and further explore the self-healing 
functions of concrete buildings under crack conditions 
and dynamic loads. For example, in tunnel construc-
tion, where microcapsule-based self-healing systems are 
used, strain measurements and surface examinations are 
```

## PDF Page 027

```text
Page 27 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

performed on precast concrete panels to assess crack 
healing (Choi et al., 2016). Both water leakage measure-
ments and visual observations have also proven useful in 
assessing crack repair; the bacterial-based repair systems 
resulted in less leakage than did the control group, which 
had maximum leakage at the full length of the test sec-
tion [151, 152, 176].

7  Application and Uses of Self‑healing Concrete
Self-healing concrete has great potential especially in the 
various sectors, where it is used most especially in infra-
structure and construction. Applications of self-healing 
technology can also make the concrete structure dura-
ble and, thus, save money on maintenance and recon-
struction, use less energy, and have fewer emissions, 
and spread the ideas of environmental protection and 
sustainable development. Using a number of case stud-
ies, it is possible to note that self-healing mechanisms 
used can contribute to closing microcracks, enhancing 
compressive strength and durability of concrete, and 
enhancing the safety and stability of the structures. Sec-
ond, the technology of self-healing can be even more 
applicable when underground and marine engineering 
has issues and damaged structures of concrete can be 
restored. However, in order to thrive, self-healing con-
crete requires some questions to be answered. Some of 
the questions here are: the question of taking self-healing 
concrete production to the industrial level, the incorpo-
ration of self-healing concrete with the already available 
construction materials and technology and the monitor-
ing of such structures in the long term. In addition, there 
are various challenges in the implementation of self-
healing concrete such as cost reduction, maximization 
of economic benefits of the material, and raising stand-
ards and policies on self-healing concrete, among others. 
From a sustainability perspective, the implementation of 
self-healing concrete should be evaluated through a life-
cycle assessment framework that considers not only the 
initial material composition but also the extension of ser-
vice life, reduction in maintenance frequency, and asso-
ciated decreases in raw material consumption, energy 
use, and CO₂ emissions. Although the incorporation 
of healing agents such as microcapsules, bacteria, and 
nanomaterials may increase the initial environmental and 
economic cost, these impacts are often offset by the sig-
nificant reduction in repair interventions and improved 
structural durability over the long term. The environ-
mental benefits are particularly evident in infrastructure 
exposed to aggressive environments, where self-healing 
can reduce traffic disruption, material waste, and the 
carbon footprint associated with repeated rehabilita-
tion. However, several challenges remain for large-scale 
implementation, including the cost of specialized healing 

agents, the need for standardized mixing and curing pro-
cedures, long-term performance validation under field 
conditions, and compatibility with existing construction 
practices. In addition, the scalability of bacterial healing 
systems requires reliable protection techniques to ensure 
cell viability during mixing and throughout the service 
life of the structure. Therefore, future research should 
focus on integrating life-cycle assessment, techno-eco-
nomic analysis, and field monitoring to develop perfor-
mance-based and environmentally optimized self-healing 
concrete systems.

A study was conducted to design and implement a bio-
logical self-healing cementitious system (BSHC) in an 
as-built sample of a prototype footbridge and compare 
its performance with that of natural environmental con-
ditions typical of a humid continental climate (Jakubovs-
kis & Boris, 2022). Experimental tests on two bacterial 
strains (B. pseudofirmus and B. cohnii) revealed healing 
ratios of 14% and 17%, respectively, within 98 days under 
wet‒dry cycles, and the samples in the control group 
exhibited significantly less healing (2–3%). As shown in 
Fig. 4, BSHC beams were produced and pretested in the 
laboratory in the four-point bending test. Cracks are also 
observed, as are their locations, and wide cracks greater 
than 50 µm are saved for long-term study to monitor the 
performance of the healing process efficiently. Biological 
and control beams are installed in the footbridge, mark-
ing the next level of experimentation from laboratory 
simulation to actual field evaluation. Consequently, the 
healing ratios that were lower than the water immer-
sion results were linked to environmental impacts, such 
as water washout and natural wet–dry cycles, confirm-
ing the value of field studies in ascertaining the stability 
of BSHCs (Jakubovskis & Boris, 2022). The self-healing 
technology using pedestrian bridges is shown in Fig. 24. 
The process is shown in Fig. 25.

In addition, Qian et al. (2021) used MSHC in field-scale 
projects, such as the Maqun Station and the Qilinmen 
Station, where the issue of groundwater erosion caused 
severe durability impacts. Two systems were tested: a 
powder-based system that relies on water for the activa-
tion of bacteria and a capsule-based system with special 
and more protection for bacteria to ensure permanent 
crack repair. The results of laboratory tests on the MSHC 
effect revealed the following advantages: a reduction in 
crack width, an increase in water impermeability, and an 
increase in structural stability, as proven by ultrasound 
and permeability measurements. Field assessments indi-
cated that rain simulation conditions effectively sealed 
cracks greater than 50 µm, resulting in enhanced crack 
closure and protection against environmental degra-
dation. Although some challenges, including moisture 
dependency for the powder system and comparatively 
```

## PDF Page 028

```text
Page 28 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Fig. 24  a Framework and section of beam, b testing, c comparison of experimental and predicted cracks, d inspection of crack healing in control 
and biological beams in bridges over the long term

Fig. 25  Process of a sustainable, durable, and cost-effective crack repair solution: a Maqun station, b, c production process, d microcapsule, e 
pouring process, f, g self-healing effect

higher costs, accompany capsule approaches, this study 
substantiates a successful MSHC for large-structure 
infrastructure, especially in conditions exposed to envi-
ronmental aggressiveness. These findings provide a foun-
dation for MSHC to assimilate into today’s construction 
practices as a sustainable, durable, and cost-effective 
crack repair solution (Qian et al., 2021).

8  Future Recommendations
Despite the immense advancements in the construction 
of self-healing concrete (SHC) and the implementation of 
related techniques, there is still scope for more innova-
tions that will reduce the gaps in the current challenges 
and fully exploit its utilization. Further research should 
investigate ways to improve healing efficiency under 
```

## PDF Page 029

```text
Page 29 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

different conditions, including high or low temperatures, 
humidity and chemical attacks, to increase the practical 
application of healing materials in various climate con-
ditions and constructions. In addition, the synthesis of 
integrated remediation strategies, including microbial, 
chemical, and encapsulation approaches, may increase 
the effectiveness of crack sealing and increase system 
longevity. Future research should also be directed toward 
achieving the lowest possible cost of the healing agents, 
better compatibility with the existing concrete mix, and 
minimal effects on the environment. There are significant 
opportunities within AI and ML that have the potential 
to influence the overall healing efficiency of structures, 
mix proportions, and the possibility of determining and 
controlling self-healing processes during construction 
projects. In addition, large field investigations are needed 
to compare the results with laboratory results, confirm 
the long-term effectiveness of SHC, and develop guide-
lines on the basis of real-world applications of SHC in 
infrastructural structures. Further studies should also 
consider the use of sustainable materials such as indus-
trial waste byproducts and biobased healants to provide 
eco-friendly yet cost-effective self-healing systems. To 
move from the current state of experimental self-healing 
concrete materials, strong multidisciplinary collabora-
tion among researchers, engineers and industry will be 
critical.

9  Conclusion
This review provides a critical and integrated assess-
ment of SHC by examining healing mechanisms, carrier 
materials, performance indicators, field applications, and 
emerging data-driven tools within one framework. The 
reviewed literature confirms that SHC has moved beyond 
a purely conceptual material innovation and now repre-
sents a credible durability strategy for extending service 
life, reducing maintenance demand, and improving the 
sustainability of concrete infrastructure. At the same 
time, the evidence also shows that the different healing 
approaches are not equally mature, and their practical 
value depends strongly on crack width, environmental 
exposure, healing-agent stability, and compatibility with 
the cementitious matrix.

•	 A principal conclusion of this review is that no sin-
gle SHC approach is universally optimal; instead, 
each technique occupies a different performance, 
cost and maturity niche. Autogenous healing 
remains the most practical and economical option 
for very small cracks, but its effectiveness is inher-
ently limited. In contrast, capsule-based, vascular, 
and microbial systems offer wider healing ranges 
and greater durability enhancements, yet they 

introduce added material complexity, higher costs, 
and implementation challenges.
•	 The main barrier to large-scale adoption is reliable 
long-term field performance. Capsule-based sys-
tems are limited by cost, compatibility, and often 
one-time healing, while microbial systems are 
mainly constrained by bacterial survival and reten-
tion in the concrete environment.
•	 Microbial and encapsulation-based systems offer 
the strongest route to autonomous healing, pro-
vided that carrier design is effective. Healing effi-
ciency depends not only on the agent itself but also 
on how well the carrier protects, delivers, and acti-
vates it within the cementitious matrix.
•	 SHC should be judged as a durability system, not 
only as a crack-closing material. Its most important 
benefits are reduced permeability, improved water 
tightness, and delayed ingress of harmful agents, all 
of which contribute to longer service life.
•	 Field studies confirm the promise of SHC but also 
expose the gap between laboratory success and site 
performance. Healing under real environmental 
conditions is less predictable, highlighting the need 
for long-term monitoring and performance-based 
evaluation.
•	 Machine learning can help bridge the gap between 
laboratory findings and practical implementation. 
Interpretable, physics-informed, and hybrid ML 
models can support mix optimization, identify 
governing variables, reduce experimental effort, 
and, when combined with probabilistic methods, 
improve reliability assessment under field uncer-
tainties.
•	 The value of this review lies in moving beyond 
descriptive reporting. By classifying SHC tech-
niques by technological maturity, comparing 
immobilization materials, linking laboratory results 
with field applications, and incorporating ML-
based perspectives, this review provides a clearer 
roadmap for practical development and adoption.

Overall, the current state of the art suggests that the 
future of SHC will be shaped by the integration of dura-
ble healing mechanisms, compatible carrier systems, 
standardized performance assessment, and intelligent 
predictive tools. The most viable route forward is not 
the isolated development of new healing agents, but 
the convergence of materials engineering, durability 
science, field validation, and data-driven decision sup-
port. If these components are advanced together, SHC 
can progress from an emerging smart material to a reli-
able and sustainable technology for next-generation 
infrastructure.
```

## PDF Page 030

```text
Page 30 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Acknowledgements
The authors extend their appreciation to the Deanship of Research and Gradu-
ate Studies at King Khalid University for funding this work through Large 
Research Project   under grant number  RGP.2/91/47.

Author contribution
All authors contributed equally to the conceptualization, literature review, 
manuscript drafting, and final approval ofthe submitted version.

Availability of data and materials
The data are available from the corresponding author upon request.

Declarations

Ethics approval and consent to participate
All the authors approve that the research was performed under all ethical 
norms.

Consent for publication
All the authors consent to publishing this paper.

Competing interests
All the authors confirm that they have no conflicts of interest.

Received: 5 November 2025   Accepted: 10 May 2026

References
Abioye, S. O., Oyedele, L. O., Akanbi, L., Ajayi, A., Delgado, J. M., Bilal, M., Aki-

nade, O. O., & Ahmed, A. (2021). Artificial intelligence in the construc-
tion industry: A review of present status, opportunities and future 
challenges. Journal of Building Engineering., 1(44), Article 103299.
Achal, V., Mukherjee, A., Reddy, M. S.. (2010). Microbial concrete: A way to 

enhance durability of building structures, In 2nd International Confer-
ence on Sustainable Construction Materials and Technologies, pp. 23–28. 
https://​doi.​org/​10.​1061/​(ASCE)​MT.​1943-​5533.​00001​59.
Ahn, T. H., & Kishi, T. (2010). Crack self-healing behavior of cementitious com-

posites incorporating various mineral admixtures. Journal of Advanced 
Concrete Technology, 8(2), 171–186. https://​doi.​org/​10.​3151/​jact.8.​171
Alaneme, G. U., Ezeokpube, G. C., & Mbadike, E. M. (2020). Failure analysis of 

a partially collapsed building using Analytical Hierarchical Process. 
Journal of Failure Analysis and Prevention. https://​doi.​org/​10.​1007/​
s11668-​020-​01040-3
Alaneme George, U., & Mbadike Elvis, M. (2019). Optimization of flexural 

strength of palm nut fibre concrete using Scheffe’s theory. Materials 
Science for Energy Technologies, 2(2), 272–287. https://​doi.​org/​10.​1016/j.​
mset.​2019.​01.​006
Alazhari, M., Sharma, T., Heath, A., Cooper, R., & Paine, K. (2018). Application of 

expanded perlite encapsulated bacteria and growth media for self-
healing concrete. Construction and Building Materials, 30(160), 610–619.
Ali, T., Qureshi, M. Z., Al-Naghi, A. A. A., Arbili, M. M., Ahmed, M., Ghazouani, 

N., Alaneme, G. U., & Ajwad, A. (2026). Evaluating the performance of 
sustainable concrete made with different lengths of tyre waste steel 
fibers, silica fume, and rice husk ash. Journal of Natural Fibers. https://​doi.​
org/​10.​1080/​15440​478.​2026.​26492​50
Al-Tabbaa, A., Litina, C., Giannaros, P., Kanellopoulos, A., & Souza, L. (2019). 

First UK field application and performance of microcapsule-based 
self-healing concrete. Construction and Building Materials, 208, 669–685. 
https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2019.​02.​178
Althoey, F., Amin, M. N., Khan, K., Usman, M. M., Khan, M. A., Javed, M. F., Sabri, 

M. M., Alrowais, R., & Maglad, A. M. (2022). Machine learning based com-
putational approach for crack width detection of self-healing concrete. 
Case Studies in Construction Materials, 17, Article e01610. https://​doi.​org/​
10.​1016/j.​cscm.​2022.​e01610
Amjad, H., Khattak, M. M., & Khushnood, R. A. (2023). A simplified machine 

learning empirical model for biomimetic crack healing of bio-inspired 

concrete. Materials Today Communications, 37, Article 107063. https://​
doi.​org/​10.​1016/j.​mtcomm.​2023.​107063
Araújo, M., Chatrabhuti, S., Gurdebeke, S., Alderete, N., Van Tittelboom, K., 

Raquez, J. M., Cnudde, V., Van Vlierberghe, S., De Belie, N., & Gruyaert, 
E. (2018). Poly (methyl methacrylate) capsules as an alternative to the 
proof-of-concept’’glass capsules used in self-healing concrete. Cement 
and Concrete Composites, 89, 260–271. https://​doi.​org/​10.​1016/j.​cemco​
ncomp.​2018.​02.​015
Araújo, M., Chatrabhuti, S., Gurdebeke, S., Alderete, N., Van Tittelboom, K., 

Raquez, J. M., Cnudde, V., Van Vlierberghe, S., De Belie, N., & Gruyaert, 
E. (2018). Poly (methyl methacrylate) capsules as an alternative to the 
proof-of-concept’’glass capsules used in self-healing concrete. Cement 
and Concrete Composites, 1(89), 260–271. https://​doi.​org/​10.​1016/j.​
cemco​ncomp.​2018.​02.​015
Balam, N. H., Mostofinejad, D., & Eftekhar, M. (2017). Effects of bacterial 

remediation on compressive strength, water absorption, and chloride 
permeability of lightweight aggregate concrete. Construction and Build-
ing Materials, 1(145), 107–116.
Baradaran, M., & Sadeghpour, M. (2023). Effect of bacteria on the self-healing 

ability of concrete containing zeolite. Innovative Infrastructure Solutions. 
https://​doi.​org/​10.​1007/​S41062-​023-​01222-6
Beglarigale, A., Seki, Y., Demir, N. Y., & Yazıcı, H. (2018). Sodium silicate/polyu-

rethane microcapsules used for self-healing in cementitious materials: 
Monomer optimization, characterization, and fracture behavior. Con-
struction and Building Materials, 162, 57–64. https://​doi.​org/​10.​1016/j.​
conbu​ildmat.​2017.​11.​164
Bentz, D. P. (2007). Internal curing of high-performance blended cement mor-

tars. Materials Journal, 104(4), 408–414. https://​doi.​org/​10.​14359/​18831
Biswas, M., Majumdar, S., Chowdhury, T., Chattopadhyay, B., Mandal, S., Halder, 

U., & Yamasaki, S. (2010). Bioremediase a unique protein from a novel 
bacterium BKH1, ushering a new hope in concrete technology. Enzyme 
and Microbial Technology, 46(7), 581–587.
Byoungsun, P., & Young, C. C. (2019). Investigating a new method to assess the 

self-healing performance of hardened cement pastes containing sup-
plementary cementitious materials and crystalline admixtures. Journal 
of Materials Research and Technology, 8(6), 6058–6073. https://​doi.​org/​
10.​1016/j.​jmrt.​2019.​09.​080
Cai, R., Han, T., Liao, W., Huang, J., Li, D., Kumar, A., & Ma, H. (2020). Prediction 

of surface chloride concentration of marine concrete using ensem-
ble machine learning. Cement and Concrete Research., 1(136), Article 
106164.
Calvo, J. G., Pérez, G., Carballosa, P., Erkizia, E., Gaitero, J. J., & Guerrero, A. (2017). 

Development of ultra-high performance concretes with self-healing 
micro/nano-additions. Construction and Building Materials, 138, 
306–315. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2017.​02.​015
Chaabene, W. B., Flah, M., & Nehdi, M. L. (2020). Machine learning prediction 

of mechanical properties of concrete: Critical review. Construction and 
Building Materials, 10(260), Article 119889.
Chandra, S. S., Kumar, B. N., Shakor, P., Hosamath, S. V., VishnuPriyan, M., & 

Alaneme, G. U. (2026). Machine learning-based prediction of compres-
sive strength and sustainability performance of cactus fiber-reinforced 
concrete. Journal of Natural Fibers. https://​doi.​org/​10.​1080/​15440​478.​
2026.​26554​16
Chen, G., Tang, W., Chen, S., Wang, S., & Cui, H. (2022). Prediction of self-healing 

of engineered cementitious composite using machine learning 
approaches. Applied Sciences, 12(7), 3605.
Chen, G., Tang, W., Chen, S., Wang, S., & Cui, H. (2022). Prediction of self-healing 

of engineered cementitious composite using machine learning 
approaches. Applied Sciences, 12(7), Article 3605. https://​doi.​org/​10.​
3390/​app12​073605
Chen, W., Feng, K., Wang, Y., Lin, Y., & Qian, H. (2021). Evaluation of self-healing 

performance of a smart composite material (SMA-ECC). Construction 
and Building Materials, 290, Article 123216. https://​doi.​org/​10.​1016/j.​
conbu​ildmat.​2021.​123216
Choi, E., Joo Kim, D., Chung, Y. S., Sun Kim, H., & Jung, C. (2015). Crack-closing of 

cement mortar beams using NiTi cold-drawn SMA short fibers. Smart 
Materials and Structures, 24(1), Article 015018. https://​doi.​org/​10.​1088/​
0964-​1726/​24/1/​015018
Choi, H., Inoue, M., Kwon, S., Choi, H., & Lim, M. (2016). Effective crack control 

of concrete by self-healing of cementitious composites using synthetic 
fiber. Materials, 9(4), Article 248. https://​doi.​org/​10.​3390/​ma904​0248
```

## PDF Page 031

```text
Page 31 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Chu, J., Stabnikov, V., & Ivanov, V. (2012). Microbially induced calcium carbonate 

precipitation on surface or in the bulk of soil. Geomicrobiology Journal, 
29, 544–549. https://​doi.​org/​10.​1080/​01490​451.​2011.​592929
Dai, Z., Tsangouri, E., Van Tittelboom, K., Zhu, X., & Gilabert, F. A. (2022). Under-

standing fracture mechanisms via validated virtual tests of encapsula-
tion-based self-healing concrete beams. Materials & Design, 213, Article 
110299. https://​doi.​org/​10.​1016/j.​matdes.​2021.​110299
Danish, A., Mosaberpanah, M. A., & Salim, M. U. (2020). Past and present tech-

niques of self-healing in cementitious materials: A critical review on 
efficiency of implemented treatments. Journal of Materials Research and 
Technology, 9(3), 6883–6899. https://​doi.​org/​10.​1016/j.​jmrt.​2020.​04.​053
Davies, R., Pilegis, M., Kanellopoulos, A., Sharma, T., Teall, O., Gardner, D., Jef-

ferson, A., Lark, R. (2016). Multi-scale cementitious self-healing systems 
and their application in concrete structures, Technical Report, Cardiff 
University, University of Cambridge and University of Bath.
De Nardi, C., Gardner, D., Cristofori, D., Ronchin, L., Vavasori, A., & Jefferson, T. 

(2023). Advanced 3D printed mini-vascular network for self-healing 
concrete. Materials & Design, 230, Article 111939. https://​doi.​org/​10.​
1016/j.​matdes.​2023.​111939
de Oliveira, F. S., & Stefani, R. (2025). Evaluating the use of synthetic data 

for machine learning prediction of self-healing capacity of con-
crete. AI in Civil Engineering, 4(1), Article 25. https://​doi.​org/​10.​1007/​
s43503-​025-​00074-6
De Rooij, M., Van Tittelboom, K., De Belie, N., & Schlangen, E. (2013). Self-heal-

ing phenomena in cement-based materials. State-of-the-Art Report of 
RILEM Technical Committee. https://​doi.​org/​10.​1007/​978-​94-​007-​6624-2
Deif, M. A., Attar, H., Alomoush, W., & Hafez, M. A. (2025). Optimizing concrete 

mix designs with synthetic data generation and machine learning pre-
diction models. Applied Computational Intelligence and Soft Computing, 
2025(1), Article 9961816. https://​doi.​org/​10.​1155/​acis/​99618​16
Delesky, E. A., Jones, R. J., Cook, S. M., Cameron, J. C., Hubler, M. H., & Srubar, 

W. V., III. (2023). Hydrogel-assisted self-healing of biomineralized living 
building materials. Journal of Cleaner Production, 15(418), Article 138178.
Dong, B., Fang, G., Wang, Y., Liu, Y., Hong, S., Zhang, J., Lin, S., & Xing, F. (2017). 

Performance recovery concerning the permeability of concrete by 
means of a microcapsule based self-healing system. Cement and Con-
crete Composites, 1(78), 84–96. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​
2016.​12.​005
Dong, B., Han, N., Zhang, M., Wang, X., Cui, H., & Xing, F. (2013). A microcapsule 

technology based self-healing system for concrete structures. Journal of 
Earthquake and Tsunami. https://​doi.​org/​10.​1142/​S1793​43111​35001​40
Dong, B., Wang, Y., Fang, G., Han, N., Xing, F., & Lu, Y. (2015). Smart releasing 

behavior of a chemical self-healing microcapsule in the stimulated 
concrete pore solution. Cement and Concrete Composites, 1(56), 46–50. 
https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2014.​10.​006
Dong, B., Wang, Y., Fang, G., Han, N., Xing, F., & Lu, Y. (2015). Smart releasing 

behavior of a chemical self-healing microcapsule in the stimulated con-
crete pore solution. Cement and Concrete Composites, 56, 46–50. https://​
doi.​org/​10.​1016/j.​cemco​ncomp.​2014.​10.​006
Dry, C. (1994). Matrix cracking repair and filling using active and passive modes 

for smart timed release of chemicals from fibers into cement matrices. 
Smart Materials and Structures, 3(2), 118–123. https://​doi.​org/​10.​1088/​
0964-​1726/3/​2/​006
Dry, C. M. (2000). Three designs for the internal release of sealants, adhesives, 

and waterproofing chemicals into concrete to reduce permeability. 
Cement and Concrete Research, 30(12), 1969–1977. https://​doi.​org/​10.​
1016/​S0008-​8846(00)​00415-4
Du, W., Lin, R., & Liu, Q. (2021). Investigation of isophorone diisocyanate 

microcapsules to improve self-healing properties and sulfate resistance 
of concrete. Construction and Building Materials, 300, Article 124438. 
https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2021.​124438
Du, W., Yu, J., Gu, Y., Li, Y., Han, X., & Liu, Q. (2019). Preparation and application 

of microcapsules containing toluene-di-isocyanate for self-healing of 
concrete. Construction and Building Materials, 202, 762–769. https://​doi.​
org/​10.​1016/j.​conbu​ildmat.​2019.​01.​007
Du, W., Yu, J., He, B., He, Y., He, P., Li, Y., & Liu, Q. (2020). Preparation and charac-

terization of nano-SiO2/paraffin/PE wax composite shell microcapsules 
containing TDI for self-healing of cementitious materials. Construction 
and Building Materials, 20(231), Article 117060.

Dudek, M., & Stryszewska, T. (2024). Self-healing of cracks in cementitious 

materials as a method of improving the durability of pre-stressed 
concrete railway sleepers. Materials, 17(3), 760.
Edvardsen, C. (1999). Water permeability and autogenous healing of cracks in 

concrete, https://​doi.​org/​10.​1680/​iicsd​ac.​28241.​0047.
Erşan, Y. Ç., Da Silva, F. B., Boon, N., Verstraete, W., & De Belie, N. (2015). Screen-

ing of bacteria and concrete compatible protection materials. Construc-
tion and Building Materials, 30(88), 196–203.
Erşan, Y. Ç., Hernandez-Sanabria, E., Boon, N., & De Belie, N. (2016). Enhanced 

crack closure performance of microbial mortar through nitrate reduc-
tion. Cement and Concrete Composites, 1(70), 159–170.
Feng, C., Zong, X., Cui, B., Guo, H., Zhang, W., & Zhu, J. (2022). Application of 

carrier materials in self-healing cement-based materials based on 
microbial-induced mineralization. Crystals, 12(6), 797.
Feng, J., Dong, H., Wang, R., & Su, Y. (2020). A novel capsule by poly (ethylene 

glycol) granulation for self-healing concrete. Cement and Concrete 
Research, 133, Article 10605. https://​doi.​org/​10.​1016/j.​cemco​nres.​2020.​
106053
Fu, C., Xu, W., Ge, Y., Zhan, Q., Zhang, X., Guo, T., & Pang, B. (2025). Evaluation of 

crack self-healing performance in cement-based materials using deep 
learning and multidimensional characterization. Cement and Concrete 
Composites, 163, Article 106184. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​
2025.​106184
Ghaffar, S. H., Burman, M., & Braimah, N. (2020). Pathways to circular construc-

tion: An integrated management of construction and demolition waste 
for resource recovery. Journal of Cleaner Production, 20(244), Article 
118710.
Gilford, J., Hassan, M. M., Rupnow, T., Barbato, M., Okeil, A., & Asadi, S. (2014). 

Dicyclopentadiene and Sodium Silicate microencapsulation for self-
healing of concrete. Journal of Materials in Civil Engineering, 26, 886–896. 
https://​doi.​org/​10.​1061/​(ASCE)​MT.​1943-​5533.​00008​92
Granger, S., Loukili, A., Pijaudier-Cabot, G., Chanvillard, G. (2005). Mechanical 

characterization of the self-healing effect of cracks in ultra high perfor-
mance concrete. In Proc. Con Mat (p. 1).
Gupta, S., Al-Obaidi, S., & Ferrara, L. (2021). Meta-analysis and machine learning 

models to optimize the efficiency of self-healing capacity of cementi-
tious material. Materials, 14(16), Article 4437. https://​doi.​org/​10.​3390/​
ma141​64437
Han, R., Xu, S., Zhang, J., Liu, Y., & Zhou, A. (2022). Insights into the effects of 

microbial consortia-enhanced recycled concrete aggregates on crack 
self-healing in concrete. Construction and Building Materials, 8(343), 
Article 128138.
Han, S., Choi, E. K., Park, W., Yi, C., & Chung, N. (2019). Effectiveness of expanded 

clay as a bacteria carrier for self-healing concrete. Applied Biological 
Chemistry. https://​doi.​org/​10.​1186/​S13765-​019-​0426-4
He, Y., Zhu, G. M., Wu, Z. P., & Zhou, Y. (2015). Preparation of microcapsule with 

chlorine ion triggered by solvent evaporation technique. Journal of 
Functional Materials, 46, 2144–2147.
Hearn, N. (1998). Self-sealing, autogenous healing and continued hydration: 

What is the difference? Materials and Structures/materiaux Et Construc-
tions, 31, 563–567. https://​doi.​org/​10.​1007/​BF024​81539
Henkensiefken, R., Castro, J., Bentz, D., Nantung, T., & Weiss, J. (2009). Water 

absorption in internally cured mortar made with water-filled light-
weight aggregate. Cement and Concrete Research, 39(10), 883–892. 
https://​doi.​org/​10.​1016/j.​cemco​nres.​2009.​06.​009
Homma, D., Mihashi, H., & Nishiwaki, T. (2009). Self-healing capability of fibre 

reinforced cementitious composites. Journal of Advanced Concrete 
Technology, 7(2), 217–228.
Huang, X., Sresakoolchai, J., Qin, X., Ho, Y. F., & Kaewunruen, S. (2022). Self-

healing performance assessment of bacterial-based concrete using 
machine learning approaches. Materials, 15(13), 4436.
Hung, C. C., & Su, Y. F. (2016). Medium-term self-healing evaluation of engi-

neered cementitious composites with varying amounts of fly ash and 
exposure durations. Construction and Building Materials, 118, 194–203. 
https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2016.​05.​021
Intarasoontron, J., Pungrasmi, W., Nuaklong, P., Jongvivatsakul, P., & Likitlersu-

ang, S. (2021). Comparing performances of MICP bacterial vegetative 
cell and microencapsulated bacterial spore methods on concrete crack 
healing. Construction and Building Materials, 4(302), Article 124227.
Jakubovskis, R., & Boris, R. (2022). The construction of a footbridge proto-

type with biological self-healing concrete: A field study in a humid 
```

## PDF Page 032

```text
Page 32 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

continental climate region. Materials, 15(23), Article 8585. https://​doi.​
org/​10.​3390/​ma152​38585
Jakubowski, J., & Tomczak, K. (2025). Dataset for developing deep learn-

ing models to assess crack width and self-healing progress in 
concrete. Scientific Data, 12(1), Article 165. https://​doi.​org/​10.​1038/​
s41597-​025-​04485-z
Jiang, J., Zheng, X., Wu, S., Liu, Z., & Zheng, Q. (2019). Nondestructive experi-

mental characterization and numerical simulation on self-healing and 
chloride ion transport in cracked ultra-high performance concrete. Con-
struction and Building Materials, 198, 696–709. https://​doi.​org/​10.​1016/j.​
conbu​ildmat.​2018.​11.​054
Jiang, L., Jia, G., Jiang, C., & Li, Z. (2020). Sugar-coated expanded perlite as a 

bacterial carrier for crack-healing concrete applications. Construction 
and Building Materials, 30(232), Article 117222.
Jiang, S., Lin, Z., Tang, C., & Hao, W. (2021). Preparation and mechanical proper-

ties of microcapsule-based self-healing cementitious composites. 
Materials, 14(17), Article 4866. https://​doi.​org/​10.​3390/​ma141​74866
Jiang, Z., Xing, F., Sun, Z., & Wang, P. (2008). Healing effectiveness of cracks 

rehabilitation in reinforced concrete using electrodeposition method. 
Journal Wuhan University of Technology, Materials Science Edition, 23, 
917–922. https://​doi.​org/​10.​1007/​S11595-​007-​6917-X
Jonkers, H. M. (2007). Self healing concrete: A biological approach. Springer 

Series in Materials Science, 100, 195–204. https://​doi.​org/​10.​1007/​
978-1-​4020-​6250-6_9
Jonkers, H. M., Thijssen, A., Muyzer, G., Copuroglu, O., & Schlangen, E. (2010). 

Application of bacteria as self-healing agent for the development of 
sustainable concrete. Ecological Engineering, 36(2), 230–235. https://​doi.​
org/​10.​1016/j.​ecole​ng.​2008.​12.​036
Justs, J., Wyrzykowski, M., Bajare, D., & Lura, P. (2015). Internal curing by supera-

bsorbent polymers in ultra-high performance concrete. Cement and 
Concrete Research, 76, 82–90. https://​doi.​org/​10.​1016/j.​cemco​nres.​2015.​
05.​005
Kan, L. L., & Shi, H. S. (2012). Investigation of self-healing behavior of engi-

neered cementitious composites (ECC) materials. Construction and 
Building Materials, 29, 348–356. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​
2011.​10.​051
Kanellopoulos, A., Giannaros, P., & Al-Tabbaa, A. (2016). The effect of varying 

volume fraction of microcapsules on fresh, mechanical and self-healing 
properties of mortars. Construction and Building Materials, 122, 577–593. 
https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2016.​06.​119
Kanellopoulos, A., Giannaros, P., Palmer, D., Kerr, A., & Al-Tabbaa, A. J. (2017). 

Polymeric microcapsules with switchable mechanical properties for 
self-healing concrete: Synthesis, characterisation and proof of concept. 
Smart Materials and Structures, 26(4), Article 045025. https://​doi.​org/​10.​
1088/​1361-​665X/​aa516c
Kanellopoulos, A., Qureshi, T. S., & Al-Tabbaa, A. (2015). Glass encapsulated 

minerals for self-healing in cement based composites. Construction and 
Building Materials, 98, 780–791. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​
2015.​08.​127
Kang, M. C., Yoo, D. Y., & Gupta, R. (2021). Machine learning-based prediction 

for compressive and flexural strengths of steel fiber-reinforced con-
crete. Construction and Building Materials, 10(266), Article 121117.
Khaliq, W., & Ehsan, M. B. (2016). Crack healing in concrete using various bio 

influenced self-healing techniques. Construction and Building Materials, 
102, 349–357. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2015.​11.​006
Khushnood, R. A., Arif, A., Shaheen, N., Zafar, A. G., Hassan, T., & Akif, M. (2022). 

Bio-inspired self-healing and self-sensing cementitious mortar using 
Bacillus subtilis immobilized on graphitic platelets. Construction and 
Building Materials, 316, Article 125818. https://​doi.​org/​10.​1016/j.​conbu​
ildmat.​2021.​125818
Khushnood, R. A., Qureshi, Z. A., Shaheen, N., & Ali, S. (2020). Bio-mineralized 

self-healing recycled aggregate concrete for sustainable infrastructure. 
Science of the Total Environment, 10(703), Article 135007.
Kim, B., Lee, H. S., Kim, J., & Kim, S. H. (2013). Microfluidic fabrication of photo-

responsive hydrogel capsules. Chemical Communications, 49(18), 
1865–1867.
Kim, D. J., Kim, H. A., Chung, Y. S., & Choi, E. (2014). Pullout resistance of straight 

NiTi shape memory alloy fibers in cement mortar after cold drawing 
and heat treatment. Composites Part B: Engineering, 67, 588–594. https://​
doi.​org/​10.​1016/j.​compo​sitesb.​2014.​08.​018

Kim, D. J., Kim, H. A., Chung, Y. S., & Choi, E. (2016a). Pullout resistance of 

deformed shape memory alloy fibers embedded in cement mortar. 
Journal of Intelligent Material Systems and Structures, 27, 249–260. 
https://​doi.​org/​10.​1177/​10453​89X14​566524
Kim, M. K., Kim, D. J., Chung, Y. S., & Choi, E. (2016b). Direct tensile behavior of 

shape-memory-alloy fiber-reinforced cement composites. Construction 
and Building Materials, 102, 462–470. https://​doi.​org/​10.​1016/j.​conbu​
ildmat.​2015.​11.​015
Kim, S., Yoo, D. Y., Kim, M. J., & Banthia, N. (2019). Self-healing capability of 

ultra-high-performance fiber-reinforced concrete after exposure to 
cryogenic temperature. Cement and Concrete Composites, 104, Article 
103335. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2019.​103335
Lahmann, D., Edvardsen, C., & Kessler, S. (2023). Autogenous self-healing of 

concrete: Experimental design and test methods-a review. Engineering 
Reports. https://​doi.​org/​10.​1002/​ENG2.​12565
Lee, K. J., Lee, J. H., Jung, C. Y., & Choi, E. (2018). Crack-closing performance of 

NiTi and NiTiNb fibers in cement mortar beams using shape memory 
effects. Composite Structures, 202, 710–718. https://​doi.​org/​10.​1016/j.​
comps​truct.​2018.​03.​080
Li, Y., Yu, J., Cao, Z., He, P., Liu, Q., Han, X., & Wan, Y. (2021). Preparation and appli-

cation of novel microcapsules ruptured by microwave for self-healing 
concrete. Construction and Building Materials, 18(304), Article 124616.
Li, Z., Liu, A., Sun, C., Li, H., Kong, Z., & Zhai, H. (2024). Biomineralization process 

of CaCO3 precipitation induced by Bacillus mucilaginous and its 
potential application in microbial self-healing concrete. Applied Bio-
chemistry and Biotechnology, 196, 1896–1920. https://​doi.​org/​10.​1007/​
S12010-​023-​04634-3
Liu, B., Wu, M., Du, W., Jiang, L., Li, H., Wang, L., Li, J., Zuo, D., & Ding, Q. (2023). 

The application of self-healing microcapsule technology in the field of 
cement-based materials: A review and prospect. Polymers, 15(12), 2718. 
https://​doi.​org/​10.​3390/​polym​15122​718
Liu, C., Xu, X., Lv, Z., & Xing, L. (2020). Self-healing of concrete cracks by immo-

bilizing microorganisms in recycled aggregate. Journal of Advanced 
Concrete Technology, 18(4), 168–178.
Lv, L., Yang, Z., Chen, G., Zhu, G., Han, N., Schlangen, E., & Xing, F. (2016). Synthe-

sis and characterization of a new polymeric microcapsule and feasibility 
investigation in self-healing cementitious materials. Construction and 
Building Materials, 15(105), 487–495. https://​doi.​org/​10.​1016/j.​conbu​
ildmat.​2015.​12.​185
Martins, S. C., Martins, C. M., Fiúza, L. M., & Santaella, S. T. (2013). Immobilization 

of microbial cells: A promising tool for treatment of toxic pollutants in 
industrial wastewater. African Journal of Biotechnology. https://​doi.​org/​
10.​5897/​AJB12.​2677
Mejdoub, R., Hammi, H., Suñol, J. J., Khitouni, M., M’nif, A., & Boufi, S. (2017). 

Nanofibrillated cellulose as nanoreinforcement in Portland cement: 
Thermal, mechanical and microstructural properties. Journal of Com-
posite Materials, 51, 2491–2503. https://​doi.​org/​10.​1177/​00219​98316​
672090
Mihashi, H., Kaneko, Y., Nishiwaki, T., & Otsuka, K. (2000). Fundamental study 

on development of intelligent concrete characterized by self-healing 
capability for strength. Transactions of the Japan Concrete Institute, 22, 
441–450.
Mohamed, A., Fan, M., Bertolesi, E., Chen, H., Fu, Z., & Roberts, T. (2024). Micro-

bial loading and self-healing in cementitious materials: A review of 
immobilisation techniques and materials. Materials & Design, 245, Article 
113249. https://​doi.​org/​10.​1016/j.​matdes.​2024.​113249
Mousavi, S. S., Guizani, L., Bhojaraju, C., & Ouellet-Plamondon, C. M. (2021). 

Application of superabsorbent polymer as self-healing agent in self-
consolidating concrete for mitigating pre cracking phenomenon at the 
rebar–concrete interface. Journal of Materials in Civil Engineering, 33(10), 
Article 04021269. https://​doi.​org/​10.​1061/​(ASCE)​MT.​1943-​5533.​00038​81
Muhoza, B., Yuyang, H., Uriho, A., Harindintwali, J. D., Liu, Q., & Li, Y. (2023). 

Spray-and freeze-drying of microcapsules prepared by complex coac-
ervation method: A review. Food Hydrocolloids, 1(140), Article 108650.
Nandurkar, B. P., Raut, J. M., Hinge, P. K., Bahoria, B. V., Patil, T. R., Upadhye, S., 

Vairagade, V. S., & Shelare, S. D. (2025). Optimization and predictive 
performance of fly ash-based sustainable concrete using integrated 
multitask deep learning framework with interpretable machine learn-
ing techniques. Scientific Reports, 15(1), Article 30820. https://​doi.​org/​10.​
1038/​s41598-​025-​16678-y
```

## PDF Page 033

```text
Page 33 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

Nishiwaki, T., Oohira, A., Pareek, S. (2011). An experimental study on the appli-

cation of self-repairing system to RC structures using selective heating. 
In Third international conference self-healing materials, Bath, United 
Kingdom (pp. 320–321).
Nodehi, M., Ozbakkaloglu, T., & Gholampour, A. (2022). A systematic review of 

bacteria-based self-healing concrete: Biomineralization, mechanical, 
and durability properties. Journal of Building Engineering, 15(49), Article 
104038.
Onyelowe, K. C., Adam, A. F., Ulloa, N., Garcia, C., Andrade Valle, A. I., Zúñiga 

Rodríguez, M. G., Zarate Villacres, A. N., Shakeri, J., Anyaogu, L., Alimo-
radijazi, M., & Ganasen, N. (2024). Modeling the influence of bacteria 
concentration on the mechanical properties of self-healing concrete 
(SHC) for sustainable bio-concrete structures. Scientific Reports, 14(1), 
Article 8414. https://​doi.​org/​10.​1038/​s41598-​024-​58666-8
Orozco CR, Urbino IJ. Self-Healing of Cracks in Concrete using Bacillus cibi with 

Different Encapsulation Techniques. Journal of Engineering & Technologi-
cal Sciences. 2022;54(3).
Otsuki, N., & Ryu, J.-S. (2001). Use of electrodeposition for repair of concrete 

with shrinkage cracks. Journal of Materials in Civil Engineering, 13, 
136–142. https://​doi.​org/​10.​1061/​(ASCE)​0899-​1561(2001)​13:​2(136)
Pelletier, M. M., Brown, R., Shukla, A., & Bose, A. (2011). Self-healing concrete 

with a microencapsulated healing agent. Cement and Concrete Research, 
8, 1055.
Qian, C., Zheng, T., Zhang, X., & Su, Y. (2021). Application of microbial self-

healing concrete: Case study. Construction and Building Materials, 290, 
Article 123226. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2021.​123226
Qian, S., Zhou, J., De Rooij, M. R., Schlangen, E., Ye, G., & Van Breugel, K. (2009). 

Self-healing behavior of strain hardening cementitious composites 
incorporating local waste materials. Cement and Concrete Composites, 
31(9), 613–621. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2009.​03.​003
Rajczakowska, M., Szeląg, M., Habermehl-Cwirzen, K., Hedlund, H., & Cwirzen, 

A. (2023). Interpretable machine learning for prediction of post-fire 
self-healing of concrete. Materials, 16(3), Article 1273. https://​doi.​org/​10.​
3390/​ma160​31273
Rauf, M., Khaliq, W., Khushnood, R. A., & Ahmed, I. (2020). Comparative 

performance of different bacteria immobilized in natural fibers for 
self-healing in concrete. Construction and Building Materials, 258, Article 
119578. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2020.​119578
Risdanareni P, Wang J, Boon N, De Belie N. Screening a suitable coating for 

expanded clay aggregate as bacteria carrier for manufacturing self-
healing concrete. In Resilient Materials for Life 2020 (RM4L2020) 2021 (pp. 
153–157). Cardiff University.
Ryu, J. S. (2003). Influence of crack width, cover depth, water-cement ratio 

and temperature on the formation of electrodeposits on the concrete 
surface. Magazine of Concrete Research, 55, 35–40. https://​doi.​org/​10.​
1680/​MACR.​2003.​55.1.​35
Sahmaran, M., Yildirim, G., & Erdem, T. K. (2013). Self-healing capability of 

cementitious composites incorporating different supplementary 
cementitious materials. Cement and Concrete Composites, 35(1), 89–101. 
https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2012.​08.​013
Sahmaran, M., Yildirim, G., Noori, R., Özbay, E., & Lachemi, M. (2015). Repeat-

ability and pervasiveness of self-healing in engineered cementitious 
composites. ACI Materials Journal. https://​doi.​org/​10.​14359/​51687​308
Sangadji, S., & Schlangen, E. (2012). Self healing of concrete structures-novel 

approach using porous network concrete. Journal of Advanced Concrete 
Technology, 10(5), 185–194. https://​doi.​org/​10.​3151/​jact.​10.​185
Seifan, M., Sarmah, A. K., Samani, A. K., Ebrahiminezhad, A., Ghasemi, Y., & 

Berenjian, A. (2018). Mechanical properties of bio self-healing concrete 
containing immobilized bacteria with iron oxide nanoparticles. Applied 
Microbiology and Biotechnology, 102, 4489–4498. https://​doi.​org/​10.​
1007/​S00253-​018-​8913-9
Shadhar, M. H., Mohammed, M. M., Abdullah, M. H., Shather, A. H., & Alalwan, 

H. A. (2023). Self-healing of concrete using bacteria: investigation of the 
impact of the process’s conditions. Innovative Infrastructure Solutions. 
https://​doi.​org/​10.​1007/​S41062-​023-​01079-9
Shaheen, N., Khushnood, R. A., Khaliq, W., Murtaza, H., Iqbal, R., & Khan, M. H. 

(2019). Synthesis and characterization of bio-immobilized nano/micro 
inert and reactive additives for feasibility investigation in self-healing 
concrete. Construction and Building Materials, 30(226), 492–506.
Siad, H., Lachemi, M., Sahmaran, M., Mesbah, H. A., & Hossain, K. A. (2018). 

Advanced engineered cementitious composites with combined 

self-sensing and self-healing functionalities. Construction and Building 
Materials, 176, 313–322. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2018.​
05.​026
Sidiq, A., Gravina, R., & Giustozzi, F. (2019). Is concrete healing really efficient? A 

Review. Construction and Building Materials, 30(205), 257–273.
Silva, V. H., Pessoa, C. L., Sousa, D. D., & Stefani, R. (2025). Using synthetic data to 

develop machine learning models to predict the performance of fiber-
reinforced concrete. Asian Journal of Civil Engineering, 26(5), 2209–2221. 
https://​doi.​org/​10.​1007/​s42107-​025-​01308-9
Sinha, A., Wang, Q., & Wei, J. (2021). Feasibility and compatibility of a biomass 

capsule system in self-healing concrete. Materials, 14(4), Article 958. 
https://​doi.​org/​10.​3390/​ma140​40958
Snoeck, D., Van Tittelboom, K., Steuperaert, S., Dubruel, P., & De Belie, N. (2014). 

Self-healing cementitious materials by the combination of microfibres 
and superabsorbent polymers. Journal of Intelligent Material Systems and 
Structures, 25, 13–24. https://​doi.​org/​10.​1177/​10453​89X12​438623
Tabalvandani, M. N., Tajabadi-Ebrahimi, M., Sarafraz, M. E., & Sepahi, A. A. (2023). 

Investigation of self-healing properties in concrete with Bacillus licheni-
formis isolated from agricultural soil. Journal of Building Engineering, 
15(67), Article 106057.
Talaiekhozani, A., & Abd Majid, M. Z. (2014). A review of self-healing concrete 

research development. Journal of Environmental Treatment Techniques, 
2(1), 1–1.
Tan, N. P. B., Keung, L. H., Choi, W. H., Lam, W. C., & Leung, H. N. (2016). Silica-

based self-healing microcapsules for self-repair in concrete. Journal of 
Applied Polymer Science. https://​doi.​org/​10.​1002/​APP.​43090
Tang, Y., & Xu, J. (2021). Application of microbial precipitation in self-healing 

concrete: A review on the protection strategies for bacteria. Construc-
tion and Building Materials, 1(306), Article 124950.
Taqa, A. A., Suleiman, G., Senouci, A., & Mohsen, M. O. (2022). Using Aerosol OT 

in hexane solution to synthesize calcium nitrate self-healing refined 
microcapsules for construction applications. Buildings, 12(6), Article 751. 
https://​doi.​org/​10.​3390/​build​ings1​20607​51
Tian, Q., Lu, Y., Zhou, J., Song, S., Yang, L., Cheng, T., & Huang, J. (2024). Exploring 

the viability of AI-aided genetic algorithms in estimating the crack 
repair rate of self-healing concrete. Reviews on Advanced Materials Sci-
ence. https://​doi.​org/​10.​1515/​RAMS-​2023-​0179/​HTML
Ulloa, N., Novay, E. G., Albuja, M., & Mayorga, D. (2025). Modeling the compres-

sive strength of metakaolin-based self-healing geopolymer concrete 
using machine learning models. Civil Engineering Journal., 11(4), 
1596–1623.
Van Tittelboom, K., & De Belie, N. (2013). Self-healing in cementitious 

materials—A review. Materials, 6(6), 2182–2217. https://​doi.​org/​10.​
3390/​ma606​2182
Van Tittelboom, K., Gruyaert, E., Rahier, H., & De Belie, N. (2012). Influence 

of mix composition on the extent of autogenous crack healing by 
continued hydration or calcium carbonate formation. Construction and 
Building Materials, 37, 349–359. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​
2012.​07.​026
Wagner, E. F. (1974). Autogenous healing of cracks in cement-mortar linings 

for gray-iron and ductile-iron water pipe. Journal (American Water Works 
Association), 1, 358–360.
Wang, H., Habibi, M., Marzouki, R., Majdi, A., Shariati, M., Denic, N., Zakić, A., 

Khorami, M., Khadimallah, M. A., & Ebid, A. A. (2022b). Improving the 
self-healing of cementitious materials with a hydrogel system. Gels, 8(5), 
Article 278. https://​doi.​org/​10.​3390/​gels8​05078
Wang, J. Y., De Belie, N., & Verstraete, W. (2012). Diatomaceous earth as a pro-

tective vehicle for bacteria applied for self-healing concrete. Journal of 
Industrial Microbiology and Biotechnology, 39(4), 567–577.
Wang, J., Dewanckele, J., Cnudde, V., Van Vlierberghe, S., Verstraete, W., & De 

Belie, N. (2014a). X-ray computed tomography proof of bacterial-
based self-healing in concrete. Cement and Concrete Composites., 1(53), 
289–304.
Wang, J., Ding, S., Han, B., Ni, Y. Q., & Ou, J. (2018). Self-healing properties of 

reactive powder concrete with nanofillers. Smart Materials and Struc-
tures, 27(11), Article 115033. https://​doi.​org/​10.​1088/​1361-​665X/​aae59f
Wang, J., Mignon, A., Trenson, G., Van Vlierberghe, S., Boon, N., & De Belie, N. 

(2018). A chitosan based pH-responsive hydrogel for encapsulation 
of bacteria for self-sealing concrete. Cement and Concrete Composites., 
1(93), 309–322.
```

## PDF Page 034

```text
Page 34 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 

Wang, J. Y., Snoeck, D., Van Vlierberghe, S., Verstraete, W., & De Belie, N. (2014b). 

Application of hydrogel encapsulated carbonate precipitating bacteria 
for approaching a realistic self-healing in concrete. Construction and 
Building Materials, 15(68), 110–119.
Wang, J. Y., Soens, H., Verstraete, W., & De Belie, N. (2014). Self-healing 

concrete by use of microencapsulated bacterial spores. Cement and 
Concrete Research, 56, 139–152. https://​doi.​org/​10.​1016/j.​cemco​nres.​
2013.​11.​009
Wang, S., Liu, H., Wu, D., & Wang, X. (2021). Temperature and pH dual-stimuli-

responsive phase-change microcapsules for multipurpose applica-
tions in smart drug delivery. Journal of Colloid and Interface Science, 
1(583), 470–486. https://​doi.​org/​10.​1016/j.​jcis.​2020.​09.​073
Wang, X., Li, Y., Zhang, C., & Zhang, X. (2022a). Visualization and quantifica-

tion of self-healing behaviors of microcracks in cement-based mate-
rials incorporating fluorescence-labeled self-healing microcapsules. 
Construction and Building Materials, 315, Article 125668. https://​doi.​
org/​10.​1016/j.​conbu​ildmat.​2021.​125668
Wang, X., Xu, J., Wang, Z., & Yao, W. (2022). Use of recycled concrete aggre-

gates as carriers for self-healing of concrete cracks by bacteria with 
high urease activity. Construction and Building Materials, 27(337), 
Article 127581.
Warren, L. A., Maurice, P. A., Parmar, N., & Ferris, F. G. (2001). Microbially 

mediated calcium carbonate precipitation: Implications for interpret-
ing calcite precipitation and for solid-phase capture of inorganic 
contaminants. Geomicrobiology Journal, 18, 93–115. https://​doi.​org/​
10.​1080/​01490​45015​10798​33
Wiktor, V., & Jonkers, H. M. (2011). Quantification of crack-healing in novel 

bacteria-based self-healing concrete. Cement and Concrete Compos-
ites, 33(7), 763–770. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2011.​03.​
012
Wiktor, V., & Jonkers, H. M. (2011). Quantification of crack-healing in novel 

bacteria-based self-healing concrete. Cement and Concrete Compos-
ites, 33(7), 763–770.
Wu, M., Johannesson, B., & Geiker, M. (2012). A review: Self-healing in 

cementitious materials and engineered cementitious composite 
as a self-healing material. Construction and Building Materials, 28(1), 
571–583. https://​doi.​org/​10.​1016/j.​conbu​ildmat.​2011.​08.​086
Xi, B., Huang, Z., Al-Obaidi, S., & Ferrara, L. (2023). Predicting ultra high-

performance concrete self-healing performance using hybrid models 
based on metaheuristic optimization techniques. Construction and 
Building Materials, 6(381), Article 131261.
Xu, J., Pan, J., Cheng, F., Wang, Y., Jia, D., & Liu, Z. (2021). Research progress 

of concrete microbial self-healing material. Kuei Suan Jen Hsueh Pao 
Journal of the Chinese Ceramic Society., 49, 429–440.
Xu, J., Tang, Y., Wang, X., Wang, Z., & Yao, W. (2020). Application of ureolysis-

based microbial CaCO3 precipitation in self-healing of concrete 
and inhibition of reinforcement corrosion. Construction and Building 
Materials, 30(265), Article 120364.
Xu, N., Song, Z., Guo, M. Z., Jiang, L., Chu, H., Pei, C., Yu, P., Liu, Q., & Li, Z. 

(2021). Employing ultrasonic wave as a novel trigger of microcapsule 
self-healing cementitious materials. Cement and Concrete Composites, 
118, Article 103951. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​2021.​
103951
Yang, D., Xu, G., Duan, Y., & Dong, S. (2022). Self-healing cement composites 

based on bleaching earth immobilized bacteria. Journal of Cleaner 
Production, 358, Article 132045. https://​doi.​org/​10.​1016/j.​jclep​ro.​2022.​
132045
Yang, Y., Lepech, M. D., Yang, E. H., & Li, V. C. (2009). Autogenous healing of 

engineered cementitious composites under wet–dry cycles. Cement 
and Concrete Research, 39(5), 382–390. https://​doi.​org/​10.​1016/j.​
cemco​nres.​2009.​01.​013
Yang, Y., Yang, E. H., & Li, V. C. (2011). Autogenous healing of engineered 

cementitious composites at early age. Cement and Concrete Research, 
41(2), 176–183. https://​doi.​org/​10.​1016/j.​cemco​nres.​2010.​11.​002
Yıldırım, G., Khiavi, A. H., Yeşilmen, S., & Şahmaran, M. (2018). Self-healing 

performance of aged cementitious composites. Cement and Concrete 
Composites, 87, 172–186. https://​doi.​org/​10.​1016/j.​cemco​ncomp.​
2018.​01.​004
Zemskov, S. V., Jonkers, H. M., & Vermolen, F. J. (2011). Two analytical models 

for the probability characteristics of a crack hitting encapsulated par-
ticles: Application to self-healing materials. Computational Materials 

Science, 50(12), 3323–3333. https://​doi.​org/​10.​1016/j.​comma​tsci.​
2011.​06.​024
Zhang, C., & Lu, Y. (2021). Study on artificial intelligence: The state of the 

art and future prospects. Journal of Industrial Information Integration, 
1(23), Article 100224.
Zhang, J., Liu, Y., Feng, T., Zhou, M., Zhao, L., Zhou, A., & Li, Z. (2017). Immo-

bilizing bacteria in expanded perlite for the crack self-healing in 
concrete. Construction and Building Materials, 148, 610–617. https://​
doi.​org/​10.​1016/j.​conbu​ildmat.​2017.​05.​021
Zheng, T., Qian, C., & Su, Y. (2021). Influences of different calcium sources on 

the early age cracks of self-healing cementitious mortar. Biochemical 
Engineering Journal, 166, Article 107849. https://​doi.​org/​10.​1016/j.​bej.​
2020.​107849
Zhu, D. Y., Rong, M. Z., & Zhang, M. Q. (2015). Self-healing polymeric materi-

als based on microencapsulated healing agents: From design to 
preparation. Progress in Polymer Science, 49, 175–220. https://​doi.​org/​
10.​1016/j.​progp​olyms​ci.​2015.​07.​002
Zhu, Y., Yang, Y., & Yao, Y. (2012). Autogenous self-healing of engineered 

cementitious composites under freeze–thaw cycles. Construction 
and Building Materials, 34, 522–530. https://​doi.​org/​10.​1016/j.​conbu​
ildmat.​2012.​03.​001

Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.

Tariq Ali  Associate Professor, Swedish College of Engineering and 
Technology, Wah 47080, Pakistan.Research Areas: Concrete Technol-
ogy, Building Materials, Sustainable Construction Materials, Cementi-
tiousComposites, and Structural Performance of Concrete.

Muhammad Sarmad Mahmood  Lecturer at the Swedish Col-
lege of Engineering & Technology, Wah Cantt. His academic work 
focuses on civilengineering research, particularly the use of innova-
tive and data-driven approaches to improve concreteperformance 
and sustainability.Research AreasResearch interests include Artifi cial 
Intelligence, particularly Machine Learning and Deep Learning, in 
civilengineering, as well as supplementary cementitious materials for 
sustainable concrete, self-compacting concrete,and recycled aggre-
gate concrete.

Hawreen Ahmed  The Coauthor of paper, holds a MS degree of 
Civil Engineering, working as Lecturer in Erbil polyethnic universi-
tyIraq.Research area:My research fi eld is Structures; Concrete Flow 
Tech., Const/Numer Modeling & AI/ML in Geoeng., NetZero Constr.
Materials and the Environment.

Muhammad Zeeshan Qureshi  Researcher, University of Engineer-
ing and Technology Taxila, Pakistan.Research Areas: Concrete Tech-
nology, Building Materials, Geotechnical Engineering, Soil Mechan-
ics, SustainableConstruction Materials, and Ground Improvement 
Techniques.

Mohamed Hechmi El Ouni  Assistant Professor, King Khalid Uni-
versity, Saudi Arabia.Research Areas: Concrete Technology, Building 
Materials, Cementitious Composites, Sustainable ConstructionMateri-
als, and Durability of Concrete Structures.

George Uwadiegwu Alaneme  Lecturer in the Department of Civil 
Engineering at Kampala International University, Kampala, Uganda, 
withextensive expertise in structural and construction materials 
engineering, numerical analysis, and sustainableconcrete research. 
He conducts research on advanced modelling and optimization 
techniques, including applicationsof fi nite element methods, soft 
```

## PDF Page 035

```text
Page 35 of 35
Ali et al. Int J Concr Struct Mater           (2026) 20:60 
	

computing, and experimental investigations for civil engineering 
materials andstructural systems

Dr. M. Serkan Kirgiz  Full Professor,Professor at Istanbul University-
Cerrahpaşa Istanbul, Turkey Research area: Compressive Strength, 
Concrete, Cement, Civil Engineering Materials, Construction Materi-
als, Concrete Durability, Building Materials, Silicate Cement, Sustain-
able  Construction, Construction Technology, Nondestructive Testing, 
Structural Analysis

Ali Ajwad  Ali AjwadAssistant Professor, Department of Civil Engi-
neering, University of Management and Technology, Lahore, Pakistan.
Research Areas: Concrete Technology, Fiber Reinforced Polymer (FRP) 
Composites, Building Materials, StructuralStrengthening, and Durabil-
ity of Concrete Structures.
```
