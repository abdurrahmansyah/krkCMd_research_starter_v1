"""
manuscript/scripts/manuscript_content_id_v03.py

Structured Indonesian companion content for krkCMd Living Manuscript v0.3 (MAN-03).
Mode: INTRODUCTION_FOCUSED_NO_RESULTS.
"""

META = {
    "title": "Akurasi dan Robustness Estimasi Lebar Retak Beton Berbasis AI dari Profil Kecerahan: Benchmark Multi-Paradigma",
    "authors": "Nur Ridho Abdurrahmansyah*",
    "affiliation": "Program Magister Teknik Informatika, Institut Teknologi Sepuluh Nopember (ITS), Surabaya, Indonesia",
    "corresponding": "* Penulis korespondensi. E-mail: TBD; ORCID: TBD.",
    "highlights_heading": "SOROTAN PENELITIAN (Provisional — Draf MAN-03)",
    "highlights": [
        "Membandingkan 22 pipeline dari enam paradigma AI pada 19.098 profil retak beton.",
        "Mengevaluasi akurasi bersih vs. robustness pada 16 degradasi profil terkendali.",
        "Mengisolasi efek representasi, augmentasi, dan CNN hibrida melalui kontrol sepadan.",
        "Menerapkan validasi berbasis grup tanpa tumpang tindih untuk mencegah kebocoran lokasi.",
    ],
    "keywords": "Lebar retak beton; Profil kecerahan; Pembelajaran mesin; Robustness; Degradasi input; Benchmark multi-paradigma; Validasi berbasis grup",
    "article_history": "Versi manuskrip: v0.3 (MAN-03)\nStatus: Draf Hidup (Tanpa Hasil)\nJurnal tujuan: TBD",
    "abstract": (
        "Pengukuran lebar retak secara kuantitatif penting untuk penilaian kondisi struktur beton, pemantauan "
        "durabilitas, dan evaluasi proses penyembuhan mandiri (self-healing). Meskipun pendekatan berbasis citra "
        "mengurangi ketergantungan pada inspeksi manual, estimasi lebar retak otomatis dapat dipengaruhi oleh variasi "
        "pencahayaan, kontras, derau, dan kualitas sinyal spasial. Penelitian ini menyelidiki keandalan estimasi "
        "lebar retak beton berbasis kecerdasan buatan (AI) dari profil kecerahan satu dimensi pada kondisi input "
        "bersih maupun terdegradasi, dengan dataset publik krkCMd (19.098 profil pada 3.183 grup lokasi fisik) "
        "sebagai wahana empiris. Kerangka evaluasi berbasis grup yang mencegah kebocoran data (Protokol A dan "
        "Protokol B tiga lipatan) dibangun untuk membandingkan 22 pipeline unik yang disetujui dari paradigma "
        "ensemble pohon klasik, gradient boosting, deep learning tabular, foundation model tabular, regresi sinyal "
        "spasial, baseline referensi, serta arsitektur jaringan konvolusional satu dimensi multiskala (HY03). "
        "Sensitivitas model dievaluasi pada satu kondisi bersih dan 16 perturbasi profil terkendali yang mencakup "
        "pergeseran fotometrik, derau, penghalusan, downsampling, dan degradasi gabungan. Selain itu, representasi "
        "input terkendali, augmentasi fotometrik khusus data latih, serta kontrol duplikasi dan anggaran pembaruan "
        "sepadan dirancang untuk mengisolasi mekanisme peningkatan robustness dan trade-off terhadap akurasi bersih. "
        "Karena manuskrip ini merupakan titik pemeriksaan yang berfokus pada pendahuluan dan metodologi sebelum "
        "penutupan benchmark final dan uji statistik inferensial, hasil kinerja numerik model dan simpulan akhir "
        "belum disertakan."
    ),
}

INTRO_PARAGRAPHS = [
    # P1 (L1)
    "Infrastruktur beton—termasuk jembatan, gedung, terowongan, dan dinding penahan tanah—mengalami deteriorasi fisik "
    "dan lingkungan secara bertahap sepanjang umur layannya [1,2]. Retak permukaan merupakan salah satu indikator "
    "visual paling awal dari deteriorasi tersebut karena membuka jalur masuk bagi kelembapan dan agen agresif yang "
    "mempercepat korosi tulangan serta penurunan mutu material [1,2]. Meskipun keberadaan retak permukaan tidak secara "
    "otomatis menandakan kegagalan struktur yang segera terjadi, inspeksi retak yang sistematis sangat penting untuk "
    "penilaian kondisi, penentuan prioritas pemeliharaan, dan pengelolaan durabilitas jangka panjang [1–3].",

    # P2 (L2)
    "Dalam alur inspeksi struktur, pengukuran lebar retak secara kuantitatif berbeda secara mendasar dari sekadar "
    "mendeteksi keberadaan retak [2,3]. Lebar retak kuantitatif mendasari klasifikasi tingkat kondisi—seperti kategori "
    "halus (<=0,1 mm), kecil (sekitar 0,2–0,3 mm), dan sedang (>=1 mm) dalam standar inspeksi jembatan [3]—serta "
    "memengaruhi penilaian durabilitas probabilistik hilir [4]. Selain itu, pengukuran lebar berulang pada lokasi fisik "
    "yang tetap sangat penting untuk mengevaluasi penyembuhan mandiri autogen dan evolusi retak pada material berbasis "
    "semen [5,6]. Oleh karena itu, kesalahan estimasi lebar retak dapat merambat ke keputusan pemeliharaan dan model "
    "durabilitas meskipun lokalisasi retaknya sendiri sudah akurat [3,4].",

    # P3 (L3)
    "Pengukuran lebar retak manual konvensional menggunakan penggaris retak optik, lup, atau kaliper memerlukan banyak "
    "tenaga kerja, memakan waktu, dan rentan terhadap variabilitas antarinspektur, terutama pada bagian struktur yang "
    "sulit dijangkau [1,3,7]. Untuk mengatasi keterbatasan tersebut, berbagai pipeline visi komputer dan deep learning "
    "dikembangkan untuk mengotomatisasi deteksi retak, segmentasi semantik, dan kuantifikasi geometris dari citra "
    "digital [7–13]. Namun, kajian terbaru menunjukkan bahwa skor tumpang tindih piksel yang tinggi (seperti Intersection "
    "over Union atau Dice) pada segmentasi dua dimensi tidak menjamin ketepatan pengukuran lebar retak: pelebaran batas "
    "segmentasi secara seragam sebesar satu hingga dua piksel saja dapat menyebabkan bias kelebihan estimasi lebar yang "
    "substansial [3]. Memisahkan tahap deteksi dan segmentasi hulu dari tahap estimasi lebar kuantitatif menjadi sangat "
    "krusial (Gambar 1).",

    # P4 (L4)
    "Pendekatan alternatif merepresentasikan informasi visual retak sebagai profil kecerahan spasial satu dimensi (1D) "
    "yang diekstrak secara melintang sepanjang garis kisi yang memotong retak [5,6,14]. Secara formal, profil kecerahan "
    "merupakan urutan nilai intensitas skala keabuan di sepanjang lintasan sampling spasial, bukan deret waktu temporal, "
    "bukan citra dua dimensi penuh, dan bukan sekumpulan fitur tabular tanpa urutan spasial [5,6]. Pola intensitas "
    "spasial ini merekam transisi antara permukaan beton utuh, tepi retak, dan bagian dalam retak yang lebih gelap, "
    "meskipun profil nyata sering kali menampilkan bentuk multi-lembah, tekstur permukaan, dan heterogenitas latar "
    "belakang alih-alih satu lembah ideal [6,14]. Pada dataset krkCMd, sebanyak 19.098 profil kecerahan 501 titik yang "
    "diakuisisi pada resolusi 3,96875 um/px dipasangkan dengan pengukuran referensi operator manual (MANwidth) pada "
    "empat seri beton dan enam tahap pengamatan [6].",

    # P5 (L5a)
    "Estimasi lebar retak berbasis profil kecerahan pada awalnya mengandalkan aturan deteksi tepi analitik (AED) "
    "berbasis ambang intensitas dan turunan spasial [14], yang kemudian diikuti oleh jaringan saraf konvolusional 1D "
    "15-lapis (deep learning metasensor, DLM) [5]. Di luar CNN 1D khusus, profil kecerahan 501 titik dapat dirumuskan "
    "baik sebagai vektor tabular berdimensi tinggi maupun sebagai sinyal spasial berurutan. Dalam pembelajaran mesin "
    "umum, ensemble berbasis pohon—seperti Random Forests [15], Extremely Randomized Trees (Extra Trees) [16], XGBoost "
    "[17], LightGBM [18], dan CatBoost [19]—telah lama unggul pada benchmark tabular berskala menengah [20]. Belakangan "
    "ini, arsitektur deep learning tabular seperti FT-Transformer [21], RealMLP [22], dan TabM [23], serta foundation "
    "model tabular berbasis pembelajaran dalam-konteks seperti TabPFN [24] dan TabICLv2 [25], mulai menyaingi dominasi "
    "model pohon pada benchmark umum [26]. Meski demikian, keunggulan pada benchmark tabular heterogen umum tidak "
    "otomatis membuktikan keunggulan pada profil kecerahan beton yang memiliki keterurutan spasial.",

    # P6 (L5b)
    "Sebaliknya, memperlakukan profil kecerahan sebagai sinyal spasial 1D terurut selaras dengan formulasi time series "
    "extrinsic regression (TSER) [27], yang memetakan suatu urutan 1D ke target skalar kontinu. Transformasi kernel "
    "konvolusional acak seperti ROCKET [28] dan MultiRocket [29], bersama jaringan konvolusional 1D multiskala seperti "
    "InceptionTime [30], secara eksplisit memanfaatkan ketetanggaan spasial lokal dan medan reseptif multiskala. "
    "Jaringan CNN 1D multiskala khusus juga dapat memadukan kernel sempit dan lebar untuk menangkap transisi dinding "
    "retak yang tajam sekaligus gradien pencahayaan yang lebih luas [5]. Oleh sebab itu, pembandingan paradigma tabular "
    "dan paradigma sinyal spasial pada kondisi eksperimen yang identik diperlukan untuk menguji apakah pelestarian "
    "urutan spasial memberikan manfaat nyata bagi regresi lebar retak.",

    # P7 (L6)
    "Di luar akurasi pada input bersih, keandalan praktis menuntut pemahaman mengenai bagaimana model estimasi merespons "
    "degradasi input [2,31]. Perubahan pencahayaan permukaan, pelemahan kontras, derau sensor, penghalusan, dan "
    "penurunan sampling spasial dapat mengubah profil intensitas serta mendistorsi pemetaan yang dipelajari [2,32,33]. "
    "Dalam literatur klasifikasi citra [31] dan spektroskopi kuantitatif [32,33], akurasi tinggi pada data bersih "
    "tidak selalu berbanding lurus dengan ketahanan terhadap korupsi umum atau pergeseran kalibrasi. Meskipun perturbasi "
    "sintetis yang diterapkan pada profil kecerahan 1D tidak mereplikasi seluruh efek fisik optik kamera lapangan, "
    "perspektif, maupun variasi jarak, perturbasi tersebut menyediakan wahana uji terkendali dan dapat direproduksi "
    "untuk mengukur sensitivitas spesifik tiap paradigma.",

    # P8 (L7 / G1)
    "Penelaahan terarah terhadap literatur pengukuran lebar retak mengungkap tiga celah yang saling berkaitan. Pertama, "
    "benchmarking lintas-paradigma untuk estimasi lebar retak berbasis profil kecerahan masih terbatas. Studi krkCMd "
    "terdahulu mengevaluasi aturan analitik AED dan satu arsitektur CNN 1D [5,6], sedangkan validasi eksternal terbaru "
    "pada krkCMd berfokus pada segmentasi citra 2D dan pasca-pemrosesan [3]. Perbandingan terpadu yang mencakup ensemble "
    "pohon klasik, gradient boosting, deep learning tabular, foundation model tabular, dan model sinyal spasial 1D di "
    "bawah partisi grup dan kontrak prapemrosesan yang identik masih jarang dijumpai [5,20,26].",

    # P9 (L8 / G2 & G3)
    "Kedua, hubungan antara akurasi pada input bersih dan robustness di bawah degradasi input terkendali belum "
    "dikarakterisasi secara sistematis lintas paradigma AI untuk regresi lebar retak [31,32]. Ketiga, meskipun kajian "
    "prapemrosesan spektral dan sinyal menyoroti trade-off antara pemusatan, normalisasi, penghalusan, dan turunan "
    "spasial [32,33], atribusi terkendali atas strategi peningkatan robustness—khususnya pemisahan efek representasi "
    "input, augmentasi fotometrik khusus data latih, dan fusi multiskala dari duplikasi sampel latih serta anggaran "
    "pembaruan optimizer—masih kurang dieksplorasi pada estimasi lebar retak berbasis profil.",

    # P10 (L9 / G4)
    "Keandalan evaluasi juga menuntut penanganan cermat terhadap ketergantungan data hierarkis. Pada krkCMd, setiap "
    "lokasi retak fisik (didefinisikan oleh Series, Image, dan Gridline) dipindai berulang kali pada enam tahap "
    "penyembuhan mandiri [6]. Pembagian baris secara acak akan menempatkan tahap-tahap yang saling berkorelasi dari "
    "lokasi fisik yang sama ke dalam himpunan latih dan evaluasi sekaligus, sehingga menimbulkan kebocoran data yang "
    "optimistis [34,35]. Validasi berbasis grup yang bebas kebocoran karenanya wajib diterapkan; pada saat yang sama, "
    "generalisasi ke grup fisik baru dalam seri beton yang sama harus dibedakan secara tegas dari generalisasi lintas "
    "seri atau transfer dataset eksternal, yang memerlukan protokol leave-one-series-out (LOSO) tersendiri [34].",

    # P11 (L10a)
    "Untuk menjawab celah tersebut, penelitian ini menyelidiki keandalan estimasi lebar retak beton berbasis AI dari "
    "profil kecerahan pada kondisi bersih maupun terdegradasi menggunakan dataset krkCMd sebagai wahana empiris "
    "(Gambar 3). Secara khusus, penelitian ini mengejar empat tujuan yang selaras: (O1) membangun benchmark "
    "multi-paradigma yang konsisten untuk regresi lebar retak berbasis profil kecerahan; (O2) mengarakterisasi "
    "sensitivitas komparatif model terhadap degradasi input terkendali serta hubungannya dengan akurasi bersih; "
    "(O3) menyelidiki strategi representasi, augmentasi, dan arsitektur hibrida terkendali beserta trade-off "
    "akurasi–robustness; serta (O4) menilai stabilitas temuan komparatif melalui validasi berbasis grup dan analisis "
    "sensitivitas terencana. Tujuan ini berkorespondensi dengan empat pertanyaan penelitian: (RQ1) Bagaimana kinerja "
    "berbagai paradigma AI di bawah evaluasi berbasis grup yang konsisten? (RQ2) Bagaimana degradasi input terkendali "
    "memengaruhi tiap paradigma, dan sejauh mana akurasi bersih berasosiasi dengan robustness? (RQ3) Sejauh mana "
    "representasi, augmentasi, dan strategi arsitektur terpilih meningkatkan robustness, dan trade-off apa yang muncul? "
    "(RQ4, validasi terencana) Seberapa stabil pola yang diamati pada protokol validasi berbasis grup alternatif dan "
    "evaluasi lintas-seri?",

    # P12 (L10b)
    "Kontribusi yang dituju dalam penelitian ini dirumuskan secara netral agar simpulan ilmiah tetap sahih terlepas "
    "dari paradigma atau strategi peningkatan mana yang paling efektif: (1) kerangka benchmarking multi-paradigma "
    "bebas kebocoran pada enam keluarga AI di atas 19.098 profil kecerahan; (2) evaluasi sistematis degradasi bersih "
    "ke terkorupsi serta trade-off Pareto akurasi–robustness pada 16 perturbasi terkendali; dan (3) desain atribusi "
    "terkendali yang memisahkan keragaman augmentasi dari duplikasi sampel dan anggaran optimasi. Sejalan dengan "
    "alur konseptual pada Gambar 1, penelitian ini membatasi ruang lingkup eksperimennya secara ketat pada estimasi "
    "lebar retak berbasis AI dari profil kecerahan yang telah diekstrak, dan tidak mencakup inspeksi robotik atau "
    "drone, deteksi atau segmentasi retak 2D, kalibrasi pose atau jarak kamera, rekonstruksi 3D, maupun prediksi "
    "kegagalan struktur secara langsung.",
]

METHODS_SECTIONS = [
    ("2.1. Desain penelitian dan kerangka eksperimen", [
        "Kerangka eksperimen menghubungkan tiga jalur investigasi yang saling melengkapi (Gambar 3): Jalur I (Ide 1) "
        "membandingkan model baseline yang dilatih pada data bersih dari enam paradigma AI; Ide 2A mengevaluasi "
        "sensitivitas komparatif pada satu kondisi bersih dan 16 kondisi degradasi terkendali; dan Jalur II (Ide 2B) "
        "mengevaluasi representasi input terkendali, augmentasi fotometrik khusus data latih, serta arsitektur CNN 1D "
        "multiskala (HY03), dilengkapi kontrol duplikasi dan anggaran pembaruan yang sepadan.",
        "Seluruh prosedur yang telah selesai dalam manuskrip ini mengikuti kontrak tata kelola beku, isolasi ketat "
        "antara pelatihan dan evaluasi, serta inferensi tanpa label pada data tertahan. Prosedur stabilitas dan validasi "
        "statistik terencana—meliputi analisis sensitivitas lima lipatan, evaluasi leave-one-series-out (LOSO), reproduksi "
        "Reference Track, serta uji statistik inferensial berbasis klaster—dibedakan secara eksplisit sebagai langkah "
        "prospektif yang menunggu otorisasi peneliti.",
    ]),
    ("2.2. Dataset dan formulasi masalah", [
        "Wahana empiris penelitian ini adalah dataset publik krkCMd [6] yang memuat 19.098 observasi dari empat seri "
        "beton mutu tinggi (CMd_0.28 dan CMd_0.23 pada dua umur benda uji), 3.183 grup lokasi fisik unik, dan enam tahap "
        "pengamatan penyembuhan mandiri (t1 = 0 hingga t6 = 28 hari). Pemindaian permukaan beresolusi tinggi dilakukan "
        "menggunakan pemindai flatbed Epson Perfection V600 Photo pada resolusi 6.400 dpi (3,96875 um/px) [6]. Tabel 1 "
        "merangkum karakteristik terverifikasi dataset.",
        "Setiap observasi direpresentasikan oleh vektor intensitas spasial terurut 501 titik x_i = [x_i1, x_i2, ..., "
        "x_i501] dengan nilai skala keabuan pada [0, 255], yang dipasangkan dengan pengukuran referensi operator manual "
        "y_i = MANwidth_i dalam mikrometer (um) (Gambar 2). Tugas regresi mempelajari y_hat_i = f_theta(x_i) untuk "
        "mengaproksimasi MANwidth_i. Kolom benchmark bawaan (AEDwidth dan DLMwidth) dikeluarkan dari fitur prediktor "
        "untuk mencegah kebocoran proksi target, dan MANwidth diperlakukan sebagai pengukuran referensi operator, bukan "
        "kebenaran dasar fisik yang bebas galat.",
    ]),
    ("2.3. Integritas data dan protokol evaluasi berbasis grup", [
        "Karena enam tahap pengamatan berulang berbagi lokasi retak fisik yang sama (Series + Image + Gridline), Stage "
        "tidak dapat diperlakukan sebagai unit pengelompokan yang independen [6,34]. Dua partisi bebas kebocoran "
        "diterapkan (Gambar 4, Tabel 3). Protokol A menetapkan partisi tetap berbasis grup sebanyak 12.216 observasi "
        "latih, 3.060 validasi, dan 3.822 uji dengan tumpang tindih grup fisik nol. Protokol B menetapkan validasi silang "
        "out-of-fold (OOF) tiga lipatan yang dikelompokkan berdasarkan Series + Image pada seluruh 19.098 observasi, "
        "sehingga menjamin nol kebocoran grup fisik antarlipatan.",
    ]),
    ("2.4. Registri model multi-paradigma dan seleksi kandidat", [
        "Sebanyak 32 kandidat model dari enam keluarga paradigma didaftarkan dan disaring kompatibilitas teknisnya "
        "(Tabel 2): ML Klasik dan gradient boosting (ML01–ML07), Deep learning tabular (DL01–DL05), Foundation model "
        "tabular (FM01–FM04), Regresi sinyal spasial (SG01–SG06), Pendekatan khusus dan hibrida (HY01–HY05), serta "
        "Benchmark referensi (RF01–RF05). Penyaringan kompatibilitas mengidentifikasi kendala perangkat keras dan "
        "arsitektur—misalnya batas 500 fitur pada TabPFN terhadap profil 501 titik serta ketergantungan MATLAB Deep "
        "Learning Toolbox pada artefak DLM terlatih—yang menghasilkan daftar Protokol B terdeduplikasi sebanyak 22 "
        "pipeline unik yang disetujui (13 baseline Jalur I dan 11 pipeline peningkatan Jalur II, dengan dua pipeline "
        "bersama).",
    ]),
    ("2.5. Penyaringan model dan optimasi hiperparameter", [
        "Kandidat representatif dari setiap paradigma yang kompatibel menjalani validasi silang berbasis grup internal "
        "terbatas dan optimasi hiperparameter (HPO) pada partisi latih/validasi Protokol A sebelum evaluasi Protokol B. "
        "Seluruh hiperparameter, kontrak prapemrosesan, dan seed acak dibekukan sebelum eksekusi Protokol B untuk "
        "mencegah penyetelan ulang pasca-hoc.",
    ]),
    ("2.6. Degradasi input terkendali dan evaluasi robustness", [
        "Untuk mengevaluasi robustness komparatif (Ide 2A), profil bersih tertahan pada setiap lipatan Protokol B "
        "dievaluasi pada satu kondisi bersih dan 16 kondisi terkorupsi deterministik (P01–P16) yang dibangkitkan "
        "menggunakan seed tetap dan dipotong ke [0,0; 255,0] (Tabel 4). Keenam belas kondisi tersebut mencakup sembilan "
        "mekanisme perturbasi: pergeseran kecerahan (+/-20, +/-40), penskalaan kontras (0,6; 0,8; 1,2), derau Gaussian "
        "aditif (sigma = 5, 10), penghalusan Gaussian (sigma = 1,0), non-linearitas gamma (0,7; 1,5), gradien "
        "pencahayaan linear (+/-20), derau impuls garam-dan-merica (p = 0,02), downsampling spasial dengan interpolasi "
        "linear (faktor 4), serta korupsi gabungan pergeseran-kontras-derau.",
    ]),
    ("2.7. Strategi representasi input dan augmentasi", [
        "Untuk menyelidiki peningkatan terkendali (Ide 2B, Gambar 5), enam representasi per-profil deterministik "
        "diimplementasikan tanpa akses label: intensitas mentah (RP00, dim 501), pemusatan rata-rata per-profil (RP01, "
        "dim 501), normalisasi Standard Normal Variate (RP02, dim 501), turunan spasial pertama (RP03, dim 501), turunan "
        "pertama terhalus Gaussian (RP04, dim 501), serta penggabungan mentah+SNV (RP05, dim 1.002). Jalur II Protokol B "
        "mengevaluasi RP00, RP02, dan RP05.",
        "Kebijakan augmentasi fotometrik khusus data latih (AU00–AU04) dibangkitkan secara ketat di dalam partisi latih "
        "masing-masing lipatan menggunakan PCG64 dan isolasi SeedSequence: tanpa augmentasi (AU00), pergeseran kecerahan "
        "seragam pada [-40, 40] (AU01), penskalaan kontras seragam pada [0,6; 1,4] (AU02), derau Gaussian dengan sigma "
        "seragam pada [0, 10] (AU03), serta campuran kontras-kecerahan-derau dengan satu kali pemotongan akhir (AU04). "
        "Himpunan evaluasi tertahan tidak pernah diaugmentasi.",
    ]),
    ("2.8. Arsitektur hibrida dan atribusi terkendali", [
        "Arsitektur khusus HY03 v1.1 (Gambar 6) memproses profil 501 titik melalui cabang CNN 1D multiskala (61.056 "
        "parameter terlatih per cabang) yang terdiri atas batang Conv1d paralel (ukuran kernel 3, 7, 15; masing-masing "
        "16 kanal) dengan aktivasi GELU, digabungkan (48 kanal) lalu dilewatkan melalui Conv1d (k=5, 64 kanal), "
        "MaxPool1d (k=2), Conv1d (k=3, 64 kanal), AdaptiveAvgPool1d deterministik ekuivalen (250->8), dan proyeksi "
        "Linear (512->64). Varian aliran tunggal (HY03_SINGLE_RAW, HY03_SINGLE_SNV; 63.169 parameter) diteruskan ke "
        "kepala regresi 64->32->1; penggabungan aliran ganda (126.273 parameter) menggabungkan embedding cabang mentah "
        "dan SNV (128->32->1); sedangkan fusi gerbang aliran ganda (132.481 parameter) menghitung gerbang sigmoid "
        "g = Sigmoid(Linear(128->64)) untuk memadukan h_fused = g * h_raw + (1 - g) * h_snv.",
        "Untuk mengisolasi keragaman augmentasi dari penambahan jumlah sampel latih dan eksposur pembaruan optimizer, "
        "kontrol duplikasi bersih sepadan (CD01, menggabungkan satu salinan bersih persis) dan kontrol pembaruan "
        "optimizer sepadan (AU04_UM01, menyamakan total pembaruan gradien melalui pengurangan anggaran epoch) dirancang "
        "dan dievaluasi pada validasi silang internal M07D.",
    ]),
    ("2.9. Metrik evaluasi dan perbandingan model multi-objektif", [
        "Akurasi prediktif diukur menggunakan Mean Absolute Error (MAE, metrik utama dalam um), Root Mean Squared Error "
        "(RMSE), koefisien determinasi (R-squared), dan Concordance Correlation Coefficient (CCC) Lin [36], bersama "
        "galat subgrup lebar-nol dan lebar-positif serta tingkat cakupan toleransi galat absolut (+/-5, +/-10, +/-20, "
        "+/-50 um). MAPE tidak digunakan karena target lebar-nol (MANwidth = 0 um) terdapat dalam dataset. Prediksi "
        "mentah (raw) maupun terpotong non-negatif dicatat, dengan metrik OOF mentah sebagai dasar perbandingan utama. "
        "Robustness diringkas melalui rata-rata MAE terkorupsi pada P01–P16, MAE kondisi terburuk, degradasi "
        "bersih-ke-terkorupsi, serta analisis batas Pareto antara MAE bersih dan rata-rata MAE terkorupsi.",
    ]),
    ("2.10. Rencana generalisasi dan validasi statistik", [
        "Seluruh prosedur pada Bagian 2.1–2.9 berkorespondensi dengan pipeline benchmark Protokol A dan Protokol B yang "
        "telah dijalankan (dengan penerimaan resmi peneliti atas pemulihan Run 27 masih menunggu). Untuk menilai "
        "stabilitas melampaui validasi silang tiga lipatan, empat perluasan prospektif direncanakan dan belum "
        "diotorisasi untuk eksekusi: (i) analisis sensitivitas lima lipatan Series+Image, (ii) generalisasi lintas-seri "
        "leave-one-series-out (LOSO) pada keempat seri beton, (iii) perbandingan Reference Track terhadap reproduksi "
        "DLM dan AED, serta (iv) uji statistik inferensial berbasis klaster yang memperhitungkan ketergantungan "
        "grup fisik berulang [34,35].",
    ]),
]

TABLES = [
    ("Tabel 1. Karakteristik terverifikasi dataset krkCMd [6].", [
        ["Atribut", "Nilai Terverifikasi"],
        ["Total observasi", "19.098 profil"],
        ["Dimensi input", "501 titik terurut (skala keabuan 0–255)"],
        ["Ukuran piksel fisik", "3,96875 µm/px (pemindai 6.400 dpi)"],
        ["Grup lokasi fisik", "3.183 (Series + Image + Gridline)"],
        ["Tahap pengamatan", "6 tahap (t1 = 0 s.d. t6 = 28 hari)"],
        ["Seri beton", "4 seri (CMd_0.28, CMd_0.23; 2 & 20 bln)"],
        ["Target (MANwidth)", "0,0–813,59 µm (rerata 148,88; median 119,06 µm)"],
    ]),
    ("Tabel 2. Paradigma model AI representatif dalam registri 32 kandidat.", [
        ["Keluarga Paradigma", "Kode", "Representatif Protokol B"],
        ["ML Klasik & Boosting", "ML01–ML07", "Extra Trees, RF, HistGB, XGB, LGBM, CatBoost"],
        ["Deep Learning Tabular", "DL01–DL05", "RealMLP (DL03), TabM (DL05)"],
        ["Foundation Model Tabular", "FM01–FM04", "TabICLv2 (FM03)"],
        ["Regresi Sinyal Spasial", "SG01–SG06", "InceptionTime (SG03), MultiROCKET-HYDRA (SG06)"],
        ["Khusus & Hibrida", "HY01–HY05", "HY03 v1.1 CNN 1D Multiskala"],
        ["Benchmark Referensi", "RF01–RF05", "Dummy Mean (RF01), Linear Reg (RF02)"],
    ]),
    ("Tabel 3. Ringkasan protokol evaluasi bebas kebocoran.", [
        ["Protokol", "Kunci Grup", "Partisi / Status"],
        ["Protokol A", "Series+Image+Gridline", "12.216 latih / 3.060 val / 3.822 uji (Selesai)"],
        ["Protokol B", "Series + Image", "3-fold OOF 19.098 baris (20/22 diterima; 22/22 Run 27 menunggu)"],
        ["Sens. 5-Fold", "Series + Image", "5-fold CV berbasis grup (Terencana, belum diotorisasi)"],
        ["Protokol C", "Series (LOSO)", "Leave-one-series-out 4 seri (Terencana, belum diotorisasi)"],
    ]),
    ("Tabel 4. Ringkasan degradasi terkendali (P01–P16) dan strategi peningkatan.", [
        ["Kategori", "Pengenal", "Spesifikasi"],
        ["Degradasi", "P01–P04, P08–P10", "Kecerahan (+/-20, +/-40), Kontras (0,6; 0,8; 1,2)"],
        ["Degradasi", "P05–P07, P14", "Derau Gaussian (5, 10), Halus (1,0), Impuls (0,02)"],
        ["Degradasi", "P11–P13, P15–P16", "Gamma (0,7; 1,5), Gradien (20), Downsample (4x), Gabungan"],
        ["Representasi", "RP00, RP02, RP05", "Raw (501), SNV (501), Gabungan Raw+SNV (1.002)"],
        ["Augmentasi", "AU00–AU04", "Tanpa, Cerah, Kontras, Derau, Campuran (khusus latih)"],
        ["Atribusi", "CD01, AU04_UM01", "Duplikasi bersih 1x; Anggaran update sepadan (M07D)"],
    ]),
]

CAPTIONS = {
    1: "Gambar 1. Alur konseptual inspeksi retak beton yang menyoroti estimasi lebar retak berbasis AI dari profil kecerahan sebagai ruang lingkup eksperimen utama.",
    2: "Gambar 2. Formulasi regresi profil kecerahan yang menampilkan profil intensitas spasial aktual krkCMd (kiri) serta perbandingan input profil bersih dan terganggu (kanan).",
    3: "Gambar 3. Kerangka penelitian terpadu yang menghubungkan benchmark multi-paradigma (Ide 1), evaluasi robustness komparatif (Ide 2A), dan peningkatan terkendali (Ide 2B).",
    4: "Gambar 4. Alur kerja partisi berbasis grup bebas kebocoran (Protokol A dan Protokol B) serta evaluasi robustness tertahan pada 17 kondisi.",
    5: "Gambar 5. Desain peningkatan dan atribusi terkendali yang mengisolasi representasi input, keragaman augmentasi khusus data latih, duplikasi sampel, dan eksposur pembaruan optimizer.",
    6: "Gambar 6. Arsitektur konseptual varian CNN 1D multiskala HY03 v1.1 yang diverifikasi terhadap implementasi sumber.",
}

OTHER_SECTIONS = [
    ("3. Hasil", [
        "[PENANDA DRAF — INTRODUCTION_FOCUSED_NO_RESULTS: Sesuai kebijakan titik pemeriksaan MAN-03, hasil kinerja numerik model sengaja belum disertakan dalam manuskrip utama sembari menunggu penutupan resmi benchmark dan validasi statistik inferensial. Hasil deskriptif awal terverifikasi dari Run 25 dan Run 27 disimpan secara terpisah pada dokumen pendamping tinjauan peneliti.]",
    ]),
    ("4. Pembahasan", [
        "[KERANGKA EDITORIAL DRAF — Menunggu Hasil Final]",
        "4.1. Interpretasi kinerja komparatif multi-paradigma: Membahas mengapa model pohon, deep learning tabular, foundation model, atau sinyal spasial menunjukkan perilaku berbeda pada profil spasial 501 titik.",
        "4.2. Trade-off akurasi bersih versus robustness: Mengkaji apakah akurasi pada input bersih memprediksi ketahanan terhadap degradasi fotometrik, derau, dan spasial, serta menafsirkan batas Pareto.",
        "4.3. Perbandingan dengan studi terdahulu: Mengontraskan temuan dengan AED analitik [14], DLM [5], pasca-pemrosesan segmentasi 2D [3], dan benchmark tabular umum [20,26].",
        "4.4. Efek representasi, augmentasi, dan atribusi terkendali: Menafsirkan perilaku SNV/penggabungan, augmentasi fotometrik khusus data latih, dan fusi HY03 setelah duplikasi sampel serta anggaran pembaruan dikendalikan.",
        "4.5. Keterbatasan, generalisasi, dan penelitian lanjutan: Membahas akuisisi pemindai laboratorium, batas perturbasi sintetis 1D, ketidakpastian referensi operator, serta rencana uji 5-fold, LOSO, dan statistik klaster.",
    ]),
    ("5. Kesimpulan", [
        "[PENANDA DRAF: Bagian kesimpulan akan disusun setelah penerimaan benchmark final, analisis sensitivitas terencana (5-fold dan LOSO), serta validasi statistik berbasis klaster diselesaikan. Tidak ada klaim keunggulan kinerja maupun signifikansi statistik yang dibuat pada tahap ini.]",
    ]),
]

DECLARATIONS = [
    ("Pernyataan kontribusi penulis (CRediT)", "Nur Ridho Abdurrahmansyah: Konseptualisasi, Metodologi, Investigasi, Kurasi data, Penulisan draf awal, Visualisasi. (Bersifat sementara; menunggu konfirmasi peneliti.)"),
    ("Pernyataan konflik kepentingan", "TBD — Pernyataan sementara menunggu konfirmasi peneliti mengenai ada atau tidaknya potensi konflik kepentingan."),
    ("Pernyataan penggunaan AI generatif", "Selama penyusunan draf manuskrip ini, bantuan AI generatif digunakan untuk pengorganisasian literatur, penyusunan draf struktural, penyempurnaan bahasa akademik, dan pemformatan dokumen otomatis. Seluruh klaim ilmiah, sitasi, dan deskripsi metodologi telah diverifikasi terhadap sumber repositori, dan penulis memegang tanggung jawab penuh atas isi manuskrip."),
    ("Ketersediaan data", "Dataset krkCMd yang digunakan sebagai wahana empiris dalam penelitian ini tersedia secara publik melalui Zenodo (https://zenodo.org/records/14568863) dan dijelaskan dalam [6]. Ketersediaan skrip penelitian dan artefak pelengkap akan ditentukan saat finalisasi manuskrip."),
    ("Pendanaan", "TBD."),
    ("Ucapan terima kasih", "TBD."),
]

from manuscript_content_en_v03 import REFERENCES
