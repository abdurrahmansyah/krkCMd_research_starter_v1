---
paper_id: "LIT-031"
original_filename: "2022 CONSIDERATION OF CRACK WIDTH MEASUREMENT OF REINFORCED CONCRETE STRUCTURES BY USING PLURAL DEEP LEARNING MODELS.pdf"
original_relative_path: "papers/2022 CONSIDERATION OF CRACK WIDTH MEASUREMENT OF REINFORCED CONCRETE STRUCTURES BY USING PLURAL DEEP LEARNING MODELS.pdf"
original_pdf_sha256: "0ddc896f695d6639382d4d70f39088de5c5a04f439efe17de09e4a179d6480d5"
title: "Consideration of Crack Width Measurement of Reinforced Concrete Structures by Using Plural Deep Learning Models"
authors: "Murakami, Shota and Kamada, Seiya and Takase, Yuya and Mizoguchi, Mitsuo"
year: 2022
journal_or_conference: "AIJ Journal of Technology and Design"
doi: "10.3130/aijt.28.673"
pdf_page_count: 6
extraction_method: "PyMuPDF positioned text blocks with geometry-based column ordering"
extraction_version: "PyMuPDF 2.2; MuPDF 1.28.6"
extraction_status: "COMPLETE"
bibliographic_verification_status: "NEW_PUBLISHER_OR_PROCEEDINGS_VERIFICATION"
inherited_review_status: "METADATA_AND_FRONT_PAGE_SCREENED"
---

## PDF Page 001

```text
様々な学習モデルによる鉄筋コ
ンクリート部材のひび割れ幅計
測に関する考察

村上奨太ーーーーー＊1	
鎌田聖也ーーーーー＊1
高瀬裕也ーーーーー＊2	
溝口光男ーーーーー＊3

キーワード：
鉄筋コンクリート，画像解析，ひび割れ幅，深層学習

Keywords:
Reinforced concrete, Image analysis, Crack width, Deep learning

１．はじめに 

 我国の建物は，これまでに幾度となく規模の大きな地震により被

害を受け，耐震基準が発展してきた歴史を持つ。大きな転換期のひと

つとして，1981 年の建築基準法の大改正があり，これ以後の耐震基

準は新耐震基準と呼ばれる。2011 年の東北地方太平洋沖地震や2016

年の熊本地震のような近年の大規模地震において，新耐震基準で設

計された建物が倒壊した例は，ほとんど報告されていない。しかしな

がら，鉄筋コンクリート（以下，RC）造建物においては，倒壊に至

らなくとも，Photo. 1 に示すような大きなひび割れや，これに伴うコ

ンクリートの剥落などにより，建物の継続使用に支障を来たすだけ

でなく，補修が問題となり取り壊しになった事例が見受けられる。こ

のような背景から，近年では，耐力評価のみならず，損傷評価に関す

る研究が注目されている1)~5)。 

損傷と一口に言っても様々であるが，ここではひび割れ発生量，特

にひび割れ幅に着目する。元来，ひび割れ幅の計測は，主にクラック

スケールを用いて行われている。しかし，この方法では局所的な位置

でのひび割れ幅しか計測できないほか，目視判断のため個人差が生

じる可能性も否定できない。そのため，画像解析によるひび割れ検出

に関する研究3)~5)が盛んに行われている。画像解析によるひび割れ計

測手法では，一般に，ひび割れ画像を二値化することによってひび割

れを抽出し，ひび割れに識別されたピクセルの座標から，幅，長さな

どを分析することが多いようである。ここで，二値化の際に閾値を設

定する必要があるが，この設定する値によっては，ひび割れの識別に

差異が生じたり，あるいはコンクリートの気泡などのノイズを除去

しきれなかったりする場合がある。また個々の画像ごとに状態を見

＊1 室蘭工業大学大学院工学研究科環境創生工学系専攻　大学院生
 （〒050-8585　北海道室蘭市水元町27-1）
＊2 室蘭工業大学大学院工学研究科もの創造系領域　准教授・博士（工学）

＊3 室蘭工業大学大学院工学研究科もの創造系領域　教授・博士（工学）

日本建築学会技術報告集　第28 巻　第69 号，673-678，2022 年6 月

AIJ J. Technol. Des. Vol. 28, No.69, 673-678, Jun., 2022

DOI https://doi.org/10.3130/aijt.28.673

CONSIDERATION OF CRACK WIDTH 
MEASUREMENT OF REINFORCED 
CONCRETE STRUCTURES BY USING 
PLURAL DEEP LEARNING MODELS

Shota MURAKAMIーーーー＊1	
Seiya KAMADAーーーーー＊1
Yuya TAKASEーーーーーーー＊2	
Mitsuo MIZOGUCHIーー＊3

Recently, after a huge earthquake, reinforced concrete buildings were 
not available or demolished due to sever damages. Therefore, a damage 
assessment becomes important; hence, measuring damages from images 
is one of the most useful techniques. In this study, crack widths of the 
non-structural wall specimens were measured by using plural deep 
learning model. By the models which provide the extremely small 
values of Accuracy and Precision, cracks could not be predicted. While, 
the deep learning model, in which the values for Recall and F1Score 
were high, could properly identify the cracks; then, the crack width was 
reasonably measured.

て適切な閾値を設定する必要があるため，画像毎に個体差が生じる

上，多くの枚数の画像を扱う際には，多大な時間を要する。このよう

な画像解析の煩雑さは，王・高橋4)も指摘している。 

 そこで近年注目されているのが深層学習である。深層学習は，人の

脳神経構造を模擬しているため複雑な特徴を学ぶことができ，従来

の機械学習のように複雑なアルゴリズムを設計する必要はなく，デ

ータから直接学習できるため，様々な分野で応用されている。コンク

リート構造分野においても，深層学習を利用した研究が増えつつあ

り6)~9)，ひび割れを認識する試み7),8)も行われている。 

一方，深層学習には，複数の学習モデルがあり，また学習データセ

ットも様々である。しかし，これらの違いや組み合わせが，予測精度

に与える影響を論じた研究例は少ない。そこで本論文では，既往の非

構造壁のせん断加力実験で得られた画像2)を対象に，種々の条件でひ

び割れを学習して，その判別精度から損傷評価に最適な学習モデル

の設定について検証する。なお本論文は，文献10)と11)の内容を再

整理し，新たな知見を加えたものである。 

 

 
 
Photo. 1 Example of damage of non-structural wall 

＊1	 Grad. Student, Division of Sustainable and Environmental Engineering, Muroran 

Institute of Technology
＊2	 Assoc. Prof., College of Design and Manufacturing Technology, Muroran Institute 

of Technology, Dr.Eng.
＊3	 Prof., College of Design and Manufacturing Technology, Muroran  Institute of 

Technology, Dr.Eng.

673
```

## PDF Page 002

```text
Table 1 Condition for learning and number of images 

２．深層学習によるひび割れ認識のための学習モデルと実験概要 

Item 
Specification 
 
Item 
Specification 

2.1 深層学習の方法 

Software 
Python 
 
Classification 
Semantic 
segmentation 
OS 
Windows 10 
 
Learning method 
Deeplab v3+ 
GPU 
1815MHz, 8GB 
 
Num. 
of 
original 
images 

Table 1 に学習環境と使用画像数を示す。本研究では，深層学習に

必要なライブラリが豊富であるPython を使用する。ひび割れ抽出に

66 

は，深層学習の手法の一つであるセマンティックセグメンテーショ

ンを用いる。これは画像内の各画素がどのカテゴリーに属するかを，

RAM 
32GB 
 
Num. of processed 
images 

200 

人工知能（AI）が予測する手法であり，画像内の物体の外形を得るこ

 

とができる。また，深層学習手法は，著者らの先行研究6)において良

Table 2 Deep learning model 

好な結果が得られたDeepLab v3+を採用する。学習時間は，コンピュ

Model ID 
Base model 
Data 
augmentation 

Stoch. Gradi. 
Descent 

ータのグラフィックボード（GPU）の性能や，メモリ（RAM）の容量

m-aug-A 
mobilenet v2 
Yes 
Adam 
m-aug-S 
 
 
SGDM 
m-aug-R 
 
 
RMSprop 

に影響を受けると考えられる。本研究では，Table 1 に示してある通

り，ブーストクロック1815MHz，容量8GB のGPU，および容量32GB

のRAM を搭載したパソコンを用いた。 

m-non-A 
mobilenet v2 
No 
Adam 
m-non-S 
 
 
SGDM 
m-non-R 
 
 
RMSprop 

学習用データセットについては，過去に実施した非構造壁の試験

体
2)で撮影した画像使用する。実験時に撮影された画像は，6000×

X-aug-A 
Xception 
Yes 
Adam 
X-aug-S 
 
 
SGDM 
X-aug-R 
 
 
RMSprop 

4000 pixel で66 枚（実際は2 台のカメラで撮影しているため，2 枚の

写真を合成して6000×6000 pixel の画像となる）あるが，この写真を

X-non-A 
Xception 
No 
Adam 
X-non-S 
 
 
SGDM 
X-non-R 
 
 
RMSprop 

500×500 pixel に分割する。この中から，ひび割れを含む画像を200

枚選定（例えば，第3 章で示すFig.7 とFig.8 のような画像）し，188

枚を学習データ，12 枚をテストデータとする。セマンティックセグ

メンテーションでは，各ピクセルを分類するため，正解画像（ラベリ

ング画像）が必要となる。そこで，選定した各画像の全ピクセルを

Scanning point 

「Non-Crack」と「Crack」の2 種類にクラス分けした。 

2.2 学習モデル 

Table 2 に学習モデルの一覧を示す。本研究で扱う深層学習は，画

Minimum 

像認識を目的としていることから，畳み込みニューラルネットワー

Fig.1 Technique for calculating crack width 

ク（CNN）を採用する。この手法では，まず画像を読み込み，中間層

 

によって重みとバイアスを調整しながら，画像の特徴を抽出して学

ら，ひび割れ領域にあるすべての画素を走査対象画素とし，それぞれ

習し，その後，全結合層を繰り返し，最終的な結果を出力する。ここ

の画素から，8 方向のひび割れ幅を求め，その中の最小値をその画素

で，画像をゼロから学習するには大量のデータが必要であるため，一

のひび割れ幅と定義する。なお，ひび割れ輪郭の接線から垂直方向に

般的には，事前学習済みモデル（Base model）を使用し，少ないデー

ひび割れ幅を算出する方法もあるが，ひび割れ部分に気泡など特異

タ量で学習させることが多い。事前学習済みモデルにも様々なもの

なノイズがあると，過剰に大きな幅と算定されるケースがある。本提

があるが，Python に実装されている最も軽いモデルであるmobilenet 

案手法により，この問題をある程度回避することができる。ただし，

v2 と，標準モデルであるXception の2 つを採用する。 

この方法では，ひび割れが湾曲している箇所などで，計測すべきひび

また学習データ量が少ないときに，学習精度を高めるため，学習画

割れ幅ではなく，ひび割れ方向の長さをひび割れ幅として計測する

像に回転や水平移動を加え，画像データ拡張（Data augmentation）す

可能性がある。しかし，ひび割れ幅の算定結果の画像を確認したとこ

る手法がある。本検討では，この拡張の有無による判別精度について

ろ，このような箇所は僅かであり，全計測ひび割れ幅から，最大値や

も検証する。さらに，学習する際に，予測と正解の誤差から，随時，

平均値を算出する際に与える影響は十分に小さいと考えられる。 

重みが更新されるが，この更新手法として確率的勾配降下法

2.4 実験概要 

（Stochastic Gradient Descent）が用いられ，SGDM，RMSProp，Adam

本研究では，既往の実験で撮影した画像を使用する。実験の詳細は

の3 種類が主に利用6)されている。初期に提案された基本的なアルゴ

文献2),3)に譲るが，ここでは必要最小限の情報を記述する。 

リズムとしてStochastic Gradient Descent（SGD）がある。これに慣性

(1) 試験体 

項を付与したのがMomentum SGD（SGDM）である12)。また，2012

Fig. 2 に試験体の諸元寸法を，Table 3 に試験体パラメータの一覧

年にTielenman ら
13)によって提案されたのがRMSProp である。

を示す。本試験体は，Photo. 1 に示すように，RC 非構造方立壁を模

Adam14)はRMSProp などを改良したものであり，2015 年に提唱され

擬したものであり，壁板のサイズが750 mm×750 mm，壁厚さは100 

た手法である。以上，事前学習済みモデルを2 種類，画像データ拡張

mm である。対象とする試験体は3 体であり，いずれも壁筋比が同程

の有無，3 つの確率的勾配降下法を組合わせた，全12 モデルにより，

度となるようにしつつ，壁筋間隔のみを変えたものである。 

ひび割れの判別精度を検証する。 

(2) 加力方法 

2.3 ひび割れ幅の算出手法 

Fig. 3 に加力装置図を示す。本実験では，壁板に逆対称の曲げモー 

Fig. 1 にひび割れ幅の算出手法を示す。ひび割れを判別した画像か 

674
```

[EXTRACTION_LIMITATION: Table 2 on physical PDF page 002: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

### Detected grid for Table 1

| Item | Specification |  | Item | Specification |
| --- | --- | --- | --- | --- |
| Software | Python |  | Classification | Semantic<br>segmentation |
| OS | Windows 10 |  | Learning method | Deeplab v3+ |
| GPU | 1815MHz, 8GB |  | Num. of original<br>images | 66 |
| RAM | 32GB |  | Num. of processed | 200 |
|  |  |  | images |  |

## PDF Page 003

```text
Table 3 Specimen parameters 

Q(kN)

Q(kN)

Specimen ID 
S110 
S220 
S280 

300

300

●



6single

■

6double


fc [N/mm2] 
27.5 
27.0 
25.9 
Arrangement of wall rebar 
D6@110 
2-D6@220 
D10@280 
Ratio of wall rebar [%] 
0.29 
0.29 
0.26 
Ratio of axial load 
0.15 
0.15 
0.15 

150

150

-0.50.0
0.5
1.0
1.5

-0.50.0
0.5
1.0
1.5

fc：Compressive strength of concrete 

R(*10-2rad.)

R(*10-2rad.)

-150

-150

:Qmax=305.0(kN)

:Qmax=272.4(kN)

1550 

●

■

-300

-300

2-D10@150 

(a) S110

(b) S220

4-D19 

750 
470 
470 

2-D6@220 
2-D10@280 

Q(kN)

300

2-D6@110 

10single


◆

100 

150

-0.50.0
0.5
1.0
1.5

R(*10-2rad.)

-150

:Qmax=259.6(kN)

S280 
S220 

260 

◆

750 

-300

[mm] 

(c) S280

S110 

Fig. 2 Details of specimen 

Fig. 4 Load–deformation curves 

 

Table 4 Confusion matrix 

 
Prediction class 
Crack 
Non-crack 

True class 
Crack 
TP (True Positive) FN (False Negative) 
Non-crack FP (False Positive) TN (True Negative) 

TN が用いられる。これらから，さらに以下の情報を算出し，学習モ

デルの判別精度について考察する。 

もっとも基本的な評価指標であるAccuracy （正解率）は，判別結

𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴𝐴 = 
𝑇𝑇𝑇𝑇+ 𝑇𝑇𝑇𝑇
𝑇𝑇𝑇𝑇+ 𝑇𝑇𝑇𝑇+ 𝐹𝐹𝐹𝐹+ 𝐹𝐹𝐹𝐹 
(1)

果が正解となる割合である。 

 

Precision （適合率）は，Positive（本論文ではCrack）と判別したも

Fig. 3 Loading setup 

ののうち，実際にPositive である割合である。この値が高いほど，間

 

違ったPositive の分類が少ない，つまり誤認識が少ないことになる。 

𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃 = 
𝑇𝑇𝑇𝑇
𝑇𝑇𝑇𝑇+ 𝐹𝐹𝐹𝐹 
(2)

メントが作用するように，L 字型の加力梁が水平になるように保持

し，所定の一定軸力になるように，2 本の鉛直ジャッキを自動制御し

ている。また，加力サイクルは，変形角R = ±1/1000，±1/500，±1/333，

一方Recall（再現率）は，実際にPositive であるもののうち，

1/250，1/200 を基本とし，破壊状況に応じて終局変形角を決定した。 

Positive と予測された割合である。この値が高いほど，実際のCrack

Fig. 4 に荷重－変形角関係2)を示す。これらの試験体では，R = 

𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅 = 
𝑇𝑇𝑇𝑇
𝑇𝑇𝑇𝑇+ 𝐹𝐹𝐹𝐹 
(3)

の見落としが少ないことになる。 

+1/500 のサイクルで最大荷重となり，その後，徐々に荷重が低下

し，終局状態となった。 

(3) 写真撮影 

F1Score は，Precision とRecall の調和平均であり，両方の特徴を

本論文で用いる写真は，文献3)と同じであり，各サイクルのピーク

𝐹𝐹1𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆𝑆 = 2 × 𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃× 𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅

評価することができる。 

荷重時に撮影したものである。画像の撮影に使用したデジタルカメ

𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃𝑃+ 𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅𝑅
 
(4)

ラの有効画素数は2420 万画素（6000×4000 pixel）で，1 pixel 当たり

のサイズが0.15mm 程度になるよう，2 台のカメラにより撮影した。

3.2 判別精度の検証 

これにより，撮影画像から，幅0.2 mm 程度のひび割れを識別するこ

 Fig. 5 に各学習モデルの4 つのスコアを示す。まずFig. 5 より，X-

とができる。また，十分な撮影輝度を保つため，5000 lm の白色LED

aug-A とX-non-A に着目する。これら2 つのモデルのみ，Accuracy お

ライト4 台を照明として使用した。 

よびPrecision が極めて小さい。Fig. 6 にX-aug-A の判別結果の一例

 

を示す。同図(a)，(b)，(c)は，それぞれ元画像，ラベリング画像，判

３．各学習モデルによる判別精度 

別画像であり，(b)と(c)では黒がNon-crack，赤がCrack を意味する。

3.1 評価方法 

Fig. 6 (c)を見ると，X-aug-A では全ての画素をCrack と判別してい

Table 4 に混同行列を示す。画像の判別精度を評価する際に，実際

る。一般にひび割れ画像は，ひび割れ部分の画素数が少ない。このた 

の分類と学習モデルの判別結果の4 つの組み合わせ，TP，FN，FP，

675
```

[EXTRACTION_LIMITATION: physical PDF page 003: ROTATED_TEXT]

[EXTRACTION_LIMITATION: physical PDF page 003: 0 replacement/control and 3 private-use glyphs. Original glyph shapes require PDF inspection.]

[EXTRACTION_LIMITATION: Table 3 on physical PDF page 003: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: Table 4 on physical PDF page 003: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

[EXTRACTION_LIMITATION: complex math on physical PDF page 003. Extracted symbols are retained as text. Fraction bars, scripts, alignment and equation labels require original PDF inspection.]

## PDF Page 004

```text
m-aug-A
m-aug-S
m-aug-R
m-non-A
m-non-S
m-non-R
X-aug-A
X-aug-S
X-aug-R
X-non-A
X-non-S
X-non-R

m-aug-A
m-aug-S
m-aug-R
m-non-A
m-non-S
m-non-R
X-aug-A
X-aug-S
X-aug-R
X-non-A
X-non-S
X-non-R

1.0

1.0

0.8

0.8

0.6

0.6

0.4

0.4

(a) Original 
(b) m-aug-A 

(c) m-aug-R 

0.2

0.2

0.0

0.0

Accuracy

Precision

m-aug-A
m-aug-S
m-aug-R
m-non-A
m-non-S
m-non-R
X-aug-A
X-aug-S
X-aug-R
X-non-A
X-non-S
X-non-R

m-aug-A
m-aug-S
m-aug-R
m-non-A
m-non-S
m-non-R
X-aug-A
X-aug-S
X-aug-R
X-non-A
X-non-S
X-non-R

1.0

1.0

0.8

0.8

(d) m-non-A 

(f) X-aug-R 
(e) m-non-R 

0.6

0.6

Fig. 7 Prediction results of each model -1 (S280，R＝1/250) 

0.4

0.4

0.2

0.2

0.0

0.0

Recall

F1score

Fig. 5 Scores of all models 

 

(a) Original 

(c) m-aug-R 
(b) m-aug-A 

 
 
 
(a) Original 
(b) Label 
(c) Prediction 
Fig. 6 Prediction result of X-aug-A (S280, R ＝1/250) 

(d) m-non-A 

(f) X-aug-R 
(e) m-non-R 

め，全てひび割れと判別することで，TN の値が極めて低く，逆にFP

が大きくなることで，Accuracy とPrecision のスコアが小さくなって

Fig. 8 Prediction results of each model -2 (S280，R＝1/250) 

いる。したがって，これらのスコアが低い場合には，Non-crack を判

 Figs. 7 & 8 に示した学習モデルでひび割れを判別し，2.3 節で述べ

別できていないと捉えることができる。 

た方法でひび割れ幅を算出した結果を，Table 5 に一覧する。同表で

他のモデルに着目すると，m-aug-S とm-non-S（つまり，mobilenet 

は，各画像のひび割れ幅の最大値と平均値，さらに全モデルに対する

v2 とSGDM の組み合わせ）では，Precision が他のモデルよりやや低

変動係数，さらにクラックスケールによる計測値3)を示している。 

い程度であるが，Recall は他のモデルよりかなり低い。Recall が低い

これら5 つのモデルのうち，Fig. 8(e)の判別結果と同様に，Recall

と言うことは，前記の通り，Crack の見落としが多いことを意味して

が低いm-non-R，X-aug-R は，他3 つのモデルと比較して，最大値，

おり，ひび割れ認識としては不適切である。以上に述べた4 つのモ

平均値ともに，ひび割れ幅が小さめの値となっている。また，各学習

デルを除くと，多少の大小の差はあるが，どれも同程度のスコアとな

モデルの変動係数は20～28%程度であり，適用モデルによっては，

っている。そこで，Figs. 7 & 8 に，代表的なモデルの判別結果の例を

最大で32%のバラつきを生じている。安全側に評価することを考え

示す。これらの図では，Precision，Recall，F1Score がそれぞれ一番高

ると，ひび割れの見落としが無い方が良いため，Recall が高い学習モ

いm-non-R，m-aug-A，m-aug-R を選定する。また，Recall とPrecision

デルを使用する方が望ましい。しかし，Fig. 6 で見たように極端に

がバランス良く高いm-non-A を，さらにXception について評価する

Recall が高い場合には，そもそも適切に判別できていない可能性もあ

ため，m-aug-R の比較対象としてX-aug-R を選定した。 

り，Precision やAccuracy が著しく低くないか確認する必要がある。

Fig. 8(e)，(f)を見ると，他の画像に比べややCrack が細く見える。

つまり，Recall とF1Score が高いモデルを適用するのが望ましい。 

改めてFig. 5 を見ると，m-non-R，X-aug-R では共に，Precision は他

またTable 5 には，クラックスケールによる計測値（複数点計測し

のモデルよりも比較的高いがRecall が小さいため，スコアからも見

たうちの最大値）を示している。S220 とS280 のクラックスケールの

落としが多いことが理解できる。その他の画像については，どれも同

値は，学習モデルの最大値と平均値の間となる。クラックスケールを

程度にひび割れを判別できている。 

用いる場合，存在するひび割れの最大幅を計測するわけではなく，

 

徐々に発生していくひび割れから，拡幅しそうな箇所を推定し，定点

４．ひび割れ幅計測のための最適学習モデルに関する考察 

的に計測している。一方の画像解析は，全画像から最大の幅を計測で

4.1 各モデルによるひび割れ幅の計測値 

きるため，一般にクラックスケールの値の方が小さくなる。  

676
```

## PDF Page 005

```text
・学習モデルにより，適切かつ取りこぼしが少なくひび割れを判別

Table 5 Crack width [mm] at maximum load (R = 1/500) 

するためには，Recall やF1Score が高くなるモデルを使用するの

Model 
Preci. 
Reca. 
F1Sco. Value 
S110 
S220 
S280 

が望ましく，本論文で検討したモデルではm-aug-A，m-aug-R，

X-aug-R 
0.78 
0.62 
0.68 
Max. 
0.27 
0.67 
0.75 

m-non-A が良好であると判断される。 

Ave. 
0.12 
0.19 
0.25 

おわりに，深層学習を用いるメリットは，特別なプログラミングを

m-aug-A 
0.66 
0.89 
0.74 
Max. 
0.54 
1.05 
1.19 

行わなくても，様々な情報を自動で処理でき，一旦，精度の高い学習

Ave. 
0.15 
0.32 
0.36 

m-aug-R 
0.67 
0.88 
0.74 
Max. 
0.49 
1.00 
1.28 

モデルを構築すれば，個体差なくスピーディに処理できる点である。

Ave. 
0.14 
0.30 
0.36 

研究のあるべき姿としては，要因と結果の関係を明白にすることが

m-non-A 
0.72 
0.82 
0.74 
Max. 
0.47 
0.75 
0.93 

重要であるが，深層学習を用いた研究では，「ブラックボックス問題」

Ave. 
0.12 
0.22 
0.28 

としても知られているように，何が要因で深層学習がその結果を導

m-non-R 
0.79 
0.64 
0.70 
Max. 
0.27 
0.62 
0.70 

いたか説明するのは難しい。一方で，推定理由の根拠を明らかにでき

Ave. 
0.12 
0.18 
0.22 

るAI も開発が進んでいる（Transparent AI）。しかしながら，深層学

Coefficient of 

Max. 
28.18 
21.36 
23.84 

－ 
－ 
－ 

習，延いてはAI を建設分野でも有効活用することは重要な課題であ

variation (%) 

Ave. 
9.73 
23.72 
19.43 

り，適切な使用方法や有効な活用方法について，今後も検討を続ける

Crack scale 
 
 
 
 
0.15 
0.55 
0.70 

 

予定である。 

3.0

X-aug-R
m-aug-A
m-aug-R
m-non-A
m-non-R

1.5

X-aug-R
m-aug-A
m-aug-R
m-non-A
m-non-R

 

Crack width (mm)

2.5

Crack width (mm)

1.2

参考文献 

2.0

0.9

1) 耳塚友貴，高橋典之，櫻井真人：RC 造壁部材を対象とした簡易損傷量推定

1.5

手法に関する研究，構造工学論文集，Vol.67B, pp.31-38, 2021.3 

0.6

1.0

2) Matsubayashi, M., Takase, Y. and Mizoguchi, M.: Shear strength and cracking 

0.5

0.3

behavior of reinforced concrete nonstructural walls, Journal of Asian Architecture 

and Building Engineering, Nov. 2020 (published online) 

0.0

0.0

0.0
0.1
0.2
0.3
0.4
0.5

3) Takahashi, M., Matsubayashi, M., Kubota, R., Takase, Y. and Mizooguchi, M.: 

0.0
0.1
0.2
0.3
0.4
0.5

Drift angle (×10-2 rad.)

Drift angle (×10-2 rad.)

ASSESSMENT OF CRACK PROPERTY USING IMAGE ANALYSIS FOR 

 
 
(a) Maximum width 
(b) Average width 

DAMAGE ESTIMATION OF RC NONSTRUCTURAL WALL, AIJ Journal of 

Technology and Design, Vol.25, No.61, pp.1133-1138, 2019.10 

Fig. 9 Crack width behavior of S280 

高橋昌道，松林美樹，窪田凌平，高瀬裕也，溝口光男：鉄筋コンクリート

 

二次壁の損傷評価に寄与する画像解析を用いたひび割れ特性の評価，日本

建築学会技術報告集，第25 巻, 第61 号, pp.1133-1138, 2019.10 

4.2 ひび割れ幅推移 

4) Wang, Y. and Takahashi, N.: EVALUATION OF CRACK WIDTH DISTRIBUTION 

最後に，S280 を対象に，ひび割れ幅と層間変形角の関係について，

CHARACTERISTICS OF RC WALL USING IMAGE PROCESSING, Journal of 

考察する。Fig. 9 にひび割れ幅の推移を示す。同図より，クラックス

Structural Engineering, Vol.86, No.781, pp.481-489, 2021.3 

ケールや二値化によるひび割れ幅測定と同様2),3)に，本学習モデルに

王 一哲，高橋 典之：画像処理を用いたRC 壁部材のひび割れ幅分布特性

の評価，日本建築学会構造系論文集，第86 巻, 第781 号, pp.481-489, 2021.3 

おいても，変形角の進展とともにひび割れ幅の拡幅を捉えることが

5) 山本慎，向井智久，渡邊秀和，服部翼，石岡拓，松本大亮，小宮山征義，谷

できた。個々のモデルによる違いを見ると，m-non-R やX-aug-R は，

昌典，若松諒，保永将矢，三角和歩：新耐震基準で設計され補強されたピ

他のモデルと比べひび割れ幅を過小評価する傾向がある。また，画像

ロティ柱架構試験体の実験研究 その6 各種カメラにより撮影された画像

を用いたひび割れ幅算定, 日本建築学会大会学術講演梗概集, 構造IV，pp. 

拡張の有無に着目すると，拡張なしの方（Fig. 9 の鎖線）が，やや小

669-670, 2021.9 

さめのひび割れ幅となっている。前記の通り，損傷を危険側に評価す

6) Takahashi, M., Takase, Y., Natori, S. and ABE, T.: CHALLENGE TO 

ることを鑑みると，画像拡張するのが望ましいと言えよう。 

EVALUATION OF ROUGHENED CONCRETE AREA RATIO BY DEEP 

RC 構造物の損傷を評価するには，ひび割れ幅のみならず，長さ，

LEARNING, Journal of Structural Engineering, Vol.85, No.777, pp.1479-1489, 

2020 

間隔，本数なども重要な要因になる。今後，本学習モデルを応用し，

高橋昌道，高瀬裕也，名取祥一，阿部隆英：深層学習によるコンクリート

これらの計測技術について提案したいと考えている。 

目荒らし面積比評価への試み, 日本建築学会構造系論文集, 第85 巻, 第

 

777 号, pp.1479-1489, 2020 

7) 山根達郎，全邦釘：Deep learning によるSemantic Segmentation を用いたコ

５．まとめ 

ンクリート表面ひび割れの検出，構造工学論文集，Vol.65A, pp.130-138, 

本研究では，深層学習を用いて，RC 二次壁のせん断加力実験で得

2019.3 

られたひび割れ画像を対象に，妥当な学習モデルの選定について検

8) Chen, K., Reichard, C., Xu, X. and Akanmu, A.: Automated crack segmentation in 

討した。以下に，本論文で得られた知見を列記する。 

close-range building façade inspection images using deep learning techniques, J. of 

Build. Eng., Vol. 43, 102913, 2021 

・深層学習を用いてひび割れを判別することは可能である。しか

9) Park, S. E., Eem, S. and Jeon, H.: Concrete crack detection and quantification using 

し，X-aug-A のように，Accuracy やPrecision が著しく低い場合

deep learning and structured light, Construction and Building Material, Vol.252, 

には，全てひび割れと予測し判別不可能であった。 

119096, 2020 

・ある程度ひび割れを判別可能なモデルであっても，m-non-R や

10)村上奨太，高瀬裕也，溝口光男：深層学習を用いた鉄筋コンクリート部材の

ひび割れ幅計測，日本建築学会大会学術講演梗概集, 構造IV, pp. 355-356, 

X-aug-R のように，Recall やF1Score が低い場合には，他のモデ

2021.9 

ルよりも，ひび割れ幅が小さめに算出される。 

11)鎌田聖也，村上奨太，高瀬裕也，溝口光男：鉄筋コンクリート部材における

677
```

[EXTRACTION_LIMITATION: physical PDF page 005: ROTATED_TEXT]

[EXTRACTION_LIMITATION: Table 5 on physical PDF page 005: table cell structure could not be matched reliably. Text glyphs remain in the page extract.]

## PDF Page 006

```text
深層学習を用いたひび割れ幅と間隔の計測手法の提案，日本建築学会北海

道支部研究報告集，No.94, pp. 74-77, 2021.6 

12)岡谷貴之：機械学習プロフェッショナルシリーズ深層学習，講談社，2015

13)Tieleman, T. and Hinton, G.: Lecture 6.5-rmsprop: Divide the gradient by a running 

average of its recent magnitude, COURSERA: Neural networks for machine learning,

4(2):26–31, 2012 

14)Kingma, D. and Ba, J.: Adam: A method for stochastic optimization, 3rd

International conference for learning representations (ICLR2015), arXiv:1412.6980, 

2015 

付録 

 本論文でも触れているが，画像解析によるひび割れ幅計測のメリ

ットの一つとして，クラックスケールと異なり，ひび割れ全体を評価

できることが挙げられる。そのため4.2 節では，画像解析によってひ

び割れ幅の全計測値の最大値と平均値を算出して考察した。 

ここで，著者らが提案するひび割れ幅の計測手法の精度を検証す

るため，Fig. A1 に各試験体のクラックスケールによる最大ひび割れ

幅と，同位置における画像解析による計測結果を示す。Fig. 9 と同様

に，Recall の小さいm-non-R やX-aug-R はひび割れ幅を過小評価す

る結果となった。クラックスケールによる計測値は，計測者によって

結果が異なる可能性も否定できず，これらの値が正確なひび割れ幅

と断定することはできないが，どの学習モデルにおいても，クラック

スケールの計測値と概ね同程度であり，本手法による計測方法が妥

当であると判断している。 

2.0

X-aug-R
m-aug-A
m-aug-R
m-non-A
m-non-R
C-Scale

X-aug-R
m-aug-A
m-aug-R
m-non-A
m-non-R
C-Scale

2.0

Crack width (mm)

1.5

Crack width (mm)

1.5

1.0

1.0

0.5

0.5

0.0

0.0

0.0
0.1
0.2
0.3
0.4
0.5

0.0
0.1
0.2
0.3
0.4
0.5

Drift angle (×10-2 rad.)

Drift angle (×10-2 rad.)

S110 
S220 

X-aug-R
m-aug-A
m-aug-R
m-non-A
m-non-R
C-Scale

2.0

Crack width (mm)

1.5

1.0

0.5

0.0

0.0
0.1
0.2
0.3
0.4
0.5

Drift angle (×10-2 rad.)

S280 

Fig. A1 Comparison of maximum crack width by crack scale and 

measured values by image analysis at same coordinates 

［2021 年10 月6 日原稿受理　2022 年1 月5 日採用決定］

678
```

[EXTRACTION_LIMITATION: physical PDF page 006: ROTATED_TEXT]
