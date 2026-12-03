# Bedah Introduction krkCMd (v0.3) — Panduan Pemahaman Peneliti

> Dokumen ini **bukan** bagian dari manuskrip ilmiah yang disubmit. Dokumen ini disusun dengan bahasa Indonesia yang sederhana untuk membantu peneliti memahami, mempertahankan, dan menjelaskan logika ilmiah Bab 1 (Introduction) kepada dosen pembimbing, penguji, maupun rekan diskusi akademik.

---

## Bagian A: Penjelasan Konsep Inti (Analogi Sederhana)

1. **Mengapa masalah umum penelitian berkaitan dengan inspeksi beton?**
   Beton pada jembatan, gedung, dan dinding penahan tanah mengalami penuaan dan retak. Retak bukan berarti bangunan langsung runtuh, tetapi menjadi sinyal awal masuknya air dan zat korosif. Karena itu, inspektur perlu memantau kondisi retak secara berkala.
2. **Mengapa penelitian hanya menggunakan *brightness profile* (profil kecerahan)?**
   Bayangkan Anda memotret permukaan beton lalu menarik satu garis lurus memotong retak. Nilai gelap-terang sepanjang garis itu (501 titik dari 0 sampai 255) adalah *brightness profile*. Data 1D ini jauh lebih ringan daripada memproses seluruh foto 2D beresolusi tinggi, dan merupakan representasi inti yang disediakan dataset **krkCMd**.
3. **Mengapa bukan *full-image crack detection* (deteksi/segmentasi retak pada foto penuh)?**
   Deteksi dan segmentasi 2D menjawab "di mana letak retaknya?". Penelitian kita fokus pada langkah sesudahnya: "jika profil kecerahannya sudah diekstrak, seberapa akurat dan seberapa tangguh AI menebak lebar retaknya dalam mikrometer ($\mu$m)?". Segmentasi piksel dengan skor IoU tinggi sekalipun bisa meleset saat dikonversi menjadi lebar retak.
4. **Mengapa perlu banyak paradigma AI?**
   Data 501 titik kecerahan bisa dilihat dari dua sudut pandang: sebagai 501 kolom tabel (cocok untuk model pohon seperti Extra Trees/LightGBM, Deep Learning tabular, atau *Foundation Model* seperti TabICLv2), atau sebagai sinyal spasial berurutan (cocok untuk CNN 1D atau MultiROCKET). Karena pemenang di benchmark umum belum tentu menang pada profil retak beton, perbandingan lintas paradigma diperlukan.
5. **Mengapa MAE rendah (akurasi bersih tinggi) belum cukup?**
   Analogi: mobil yang melaju kencang di jalan tol mulus belum tentu aman di jalan berlubang dan berkabut. Model yang MAE-nya sangat rendah pada profil bersih bisa tiba-tiba hancur prediksinya jika kecerahan berubah, kontras turun, atau ada derau (*noise*).
6. **Mengapa *robustness* penting?**
   Dalam kondisi nyata, pencahayaan, kontras, dan kualitas akuisisi visual bervariasi. *Robustness* mengukur seberapa stabil prediksi model ketika input mengalami degradasi terkendali.
7. **Mengapa perlu augmentasi?**
   Melatih model dengan versi profil yang sudah divariasikan kecerahan, kontras, dan deraunya (khusus pada data latih) membantu model belajar pola lebar retak yang tidak mudah terkecoh oleh perubahan pencahayaan.
8. **Mengapa perlu *controlled attribution* (atribusi terkendali)?**
   Jika kita menambah data augmentasi 2 kali lipat lalu model menjadi lebih tangguh, apakah itu karena *keragaman* augmentasinya, atau sekadar karena jumlah sampel latihnya bertambah / *optimizer* melakukan lebih banyak langkah pembaruan? Kontrol duplikasi bersih (`CD01`) dan kontrol anggaran update (`AU04_UM01`) menjawab pertanyaan itu secara adil.
9. **Mengapa perlu *grouped evaluation* (validasi berbasis grup)?**
   Pada `krkCMd`, lokasi fisik retak yang sama difoto berulang kali pada 6 tahap waktu (`t1`–`t6`). Jika baris dari lokasi yang sama masuk ke data latih dan data uji sekaligus, model hanya "menghafal" tekstur lokasi tersebut (*data leakage*). Mengelompokkan berdasarkan `Series + Image + Gridline` mencegah kebocoran ini.
10. **Mengapa *research gap* masih harus diverifikasi?**
    Klaim celah penelitian (*gap*) tidak boleh dikarang. Misalnya, studi Pradhan & Sarlo (2026) ternyata sudah memakai `krkCMd` untuk menguji 10 model segmentasi 2D. Jadi kita tidak boleh mengklaim "belum ada yang memakai krkCMd untuk perbandingan model"; klaim yang jujur adalah "belum ada benchmark lintas-paradigma regresi profil kecerahan 1D beserta evaluasi *robustness* dan atribusi terkendali".
11. **Mengapa *novelty* tidak selalu berupa arsitektur baru?**
    Kontribusi ilmiah bisa berupa temuan empiris yang kuat, kerangka evaluasi *accuracy–robustness* yang ketat, dan pembuktian atribusi terkendali—bukan harus menciptakan jaringan saraf baru yang lebih rumit.
12. **Bagaimana jika model klasik (seperti Extra Trees) tetap unggul?**
    Itu tetap temuan ilmiah yang sangat berharga! Artinya, untuk profil kecerahan 501 titik, bias induktif pohon keputusan acak masih sangat kompetitif dibanding arsitektur modern yang jauh lebih berat.
13. **Bagaimana jika *hybrid model* (`HY03`) tidak unggul di semua metrik?**
    Penelitian tetap valid dan jujur. Misalnya, model hibrida bisa berada pada *Pareto frontier* (menukar sedikit akurasi bersih demi *robustness* jauh lebih baik) atau menunjukkan batas efektivitas fusi multiskala.
14. **Apa yang terjadi jika hasil akhir tidak sesuai hipotesis?**
    Dalam sains, hasil negatif atau nol (*null result*) yang diuji dengan protokol ketat tetap merupakan kontribusi penting karena meluruskan asumsi yang keliru di literatur.

---

## Bagian B: Bedah Paragraf demi Paragraf (P1–P12)

### Paragraf 1 — Konteks Luas Inspeksi Infrastruktur Beton (L1)
1. **Maksud:** Memperkenalkan pentingnya pemantauan kondisi struktur beton (jembatan, gedung, terowongan) dan peran retak sebagai indikator kerusakan awal.
2. **Mengapa diperlukan:** Pembaca internasional perlu tahu *mengapa* topik ini penting secara teknik sipil sebelum masuk ke detail AI.
3. **Hubungan dengan penelitian:** Menjadi payung motivasi bagi seluruh studi `krkCMd`.
4. **Paper pendukung:** Deng et al. [1], Mohammad et al. [2].
5. **Boleh diklaim:** Retak merupakan indikator awal penting dalam inspeksi dan pemantauan struktur beton.
6. **Belum boleh diklaim:** Bahwa semua retak pasti menyebabkan keruntuhan struktur.
7. **Cara menjelaskan:** *"Struktur beton itu seperti tubuh manusia; retak di permukaan adalah gejala awal yang perlu diukur sejak dini agar kerusakan tidak makin parah."*

### Paragraf 2 — Pentingnya Pengukuran Lebar Retak Kuantitatif (L2)
1. **Maksud:** Membedakan antara sekadar *mendeteksi* adanya retak dengan *mengukur lebarnya* secara kuantitatif ($\mu$m / mm).
2. **Mengapa diperlukan:** Menjelaskan mengapa tugas kita adalah **regresi** (menebak angka lebar retak), bukan klasifikasi biner (ada/tidak ada retak).
3. **Hubungan dengan penelitian:** Target prediksi kita adalah `MANwidth` ($\mu$m) yang relevan untuk penilaian durabilitas dan studi *self-healing*.
4. **Paper pendukung:** Pradhan & Sarlo [3], Guo et al. [4], Jakubowski & Tomczak [5, 6].
5. **Boleh diklaim:** Lebar retak kuantitatif memengaruhi kategorisasi kondisi (misal rentang AASHTO pada [3]) dan pemodelan durabilitas hilir [4].
6. **Belum boleh diklaim:** Ambang batas keselamatan universal tunggal untuk semua jenis struktur tanpa standar spesifik.
7. **Cara menjelaskan:** *"Tahu ada retak saja tidak cukup; dokter butuh tahu ukuran lukanya dalam milimeter untuk menentukan tindakan."*

### Paragraf 3 — Keterbatasan Inspeksi Manual vs. Pengukuran Berbasis Citra 2D (L3)
1. **Maksud:** Menjelaskan kelemahan alat manual (waktu, akses sulit, variabilitas operator) dan keterbatasan metrik segmentasi 2D (IoU/Dice tinggi belum tentu lebar retaknya akurat).
2. **Mengapa diperlukan:** Membuka jalan mengapa kita butuh pendekatan estimasi lebar retak langsung, bukan sekadar segmentasi piksel.
3. **Hubungan dengan penelitian:** Memperjelas batas antara deteksi/segmentasi 2D dan estimasi lebar retak.
4. **Paper pendukung:** Deng et al. [1], Pradhan & Sarlo [3], Bae & An [7], Nyathi et al. [8], Carrasco et al. [9], Su et al. [10], Xu et al. [11], Duan et al. [12], Xiao et al. [13].
5. **Boleh diklaim:** Skor overlap piksel (IoU/Dice) dapat menutupi bias pelebaran batas (*over-segmentation*) terhadap lebar retak [3].
6. **Belum boleh diklaim:** Bahwa metode 1D kita menggantikan deteksi retak 2D atau kalibrasi kamera lapangan.
7. **Cara menjelaskan:** *"Model segmentasi 2D bisa mendapat skor IoU 90%, tapi kalau batas retaknya melebar 1–2 piksel di tiap sisi, estimasi lebar retaknya tetap meleset."*

### Paragraf 4 — Pengukuran Berbasis Profil Kecerahan (L4)
1. **Maksud:** Mendefinisikan *brightness profile* secara tepat: vektor intensitas spasial 1D terurut (501 titik), bukan deret waktu (*time series*) dan bukan citra penuh.
2. **Mengapa diperlukan:** Agar pembaca dan penguji paham bentuk data `krkCMd` (19.098 profil, resolusi 3,96875 $\mu$m/px, 4 seri, 6 tahap).
3. **Hubungan dengan penelitian:** Menjelaskan representasi input utama yang dipakai seluruh eksperimen kita.
4. **Paper pendukung:** Jakubowski & Tomczak [5, 6], Tomczak et al. [14].
5. **Boleh diklaim:** Profil kecerahan merekam pola transisi intensitas melintang retak dan latar belakang permukaan beton.
6. **Belum boleh diklaim:** Bahwa semua profil retak selalu berbentuk satu lembah simetris ideal.
7. **Cara menjelaskan:** *"Setiap baris data kami adalah potongan melintang 501 piksel yang memotong retak—seperti grafik ketinggian lembah, bukan video atau foto utuh."*

### Paragraf 5 — Perkembangan Metode: Analitik, ML Klasik, Tabular DL, & Foundation Models (L5a)
1. **Maksud:** Mengulas spektrum metode dari aturan analitik (AED) hingga ensemble pohon (RF, Extra Trees, XGBoost, LightGBM, CatBoost), Tabular DL (FT-Transformer, RealMLP, TabM), dan Tabular Foundation Models (TabPFN, TabICLv2).
2. **Mengapa diperlukan:** Menunjukkan alasan ilmiah mengapa kita membandingkan banyak paradigma tabular/ML, serta menegaskan bahwa juara di benchmark tabular umum belum tentu unggul di profil kecerahan beton.
3. **Hubungan dengan penelitian:** Menjadi dasar pemilihan kandidat pada Track I.
4. **Paper pendukung:** Tomczak et al. [14], Breiman [15], Geurts et al. [16], Chen & Guestrin [17], Ke et al. [18], Prokhorenkova et al. [19], Grinsztajn et al. [20], Gorishniy et al. [21, 23], Holzmüller et al. [22], Hollmann et al. [24], Qu et al. [25], Erickson et al. [26].
5. **Boleh diklaim:** Paradigma tabular memiliki bias induktif yang berbeda sehingga perlu diuji secara empiris pada profil kecerahan.
6. **Belum boleh diklaim:** Bahwa model tertentu pasti unggul di `krkCMd` sebelum hasil lengkap dibahas.
7. **Cara menjelaskan:** *"Di dunia data tabel umum, GBDT dan Foundation Model bersaing ketat, tapi belum tentu polanya sama saat 501 fiturnya punya urutan spasial."*

### Paragraf 6 — Pendekatan Sinyal Spasial 1D & Hibrida Multiskala (L5b)
1. **Maksud:** Memperkenalkan sudut pandang kedua: memperlakukan 501 titik sebagai sinyal 1D berurutan menggunakan *Time Series Extrinsic Regression* (ROCKET, MultiRocket, InceptionTime) dan CNN 1D multiskala.
2. **Mengapa diperlukan:** Menjelaskan mengapa model sinyal spasial dan arsitektur hibrida (`HY03`) masuk dalam benchmark kita.
3. **Hubungan dengan penelitian:** Melengkapi peta paradigma (tabular vs. sinyal spasial).
4. **Paper pendukung:** Jakubowski & Tomczak [5], Tan et al. [27, 29], Dempster et al. [28], Ismail Fawaz et al. [30].
5. **Boleh diklaim:** Model konvolusional 1D dan kernel acak multiskala dirancang untuk menangkap pola lokal-global pada urutan 1D.
6. **Belum boleh diklaim:** Bahwa model sinyal otomatis mengalahkan model tabular.
7. **Cara menjelaskan:** *"Model pohon melihat 501 titik sebagai kolom terpisah, sedangkan CNN 1D dan MultiROCKET membaca pola ketetanggaan antar titiknya."*

### Paragraf 7 — Degradasi Input dan Keandalan Pengukuran (L6)
1. **Maksud:** Membahas bagaimana pergeseran kecerahan, pelemahan kontras, derau, dan penghalusan memengaruhi keandalan estimasi, serta mengapa akurasi pada data bersih saja tidak cukup.
2. **Mengapa diperlukan:** Menghubungkan Ide 1 (akurasi bersih) dengan Ide 2A (robustness).
3. **Hubungan dengan penelitian:** Memotivasi 16 kondisi perturbasi terkendali (`P01`–`P16`), sambil jujur membedakan perturbasi sintetis 1D dari seluruh variasi kamera lapangan.
4. **Paper pendukung:** Mohammad et al. [2], Hendrycks & Dietterich [31], Chatzidakis & Botton [32], Yan [33].
5. **Boleh diklaim:** Literatur klasifikasi citra [31] dan spektroskopi [32, 33] menunjukkan akurasi bersih tidak selalu menjamin ketahanan terhadap pergeseran/korupsi input.
6. **Belum boleh diklaim:** Bahwa perturbasi sintetis 1D mereplikasi 100% kondisi kamera di lapangan.
7. **Cara menjelaskan:** *"Kita menguji model dengan 'ujian stres' terkendali (gelap, pudar, berbintik, buram) untuk melihat apakah model yang pintar di kondisi bersih tetap stabil."*

### Paragraf 8 — Celah Benchmark Lintas-Paradigma (L7 / G1)
1. **Maksud:** Merumuskan celah penelitian pertama: studi terdahulu pada profil kecerahan berfokus pada aturan analitik atau satu CNN (DLM), belum membandingkan 6 paradigma secara seragam.
2. **Mengapa diperlukan:** Menjelaskan posisi unik Ide 1 secara jujur tanpa melebih-lebihkan ("pertama di dunia").
3. **Hubungan dengan penelitian:** Menjawab langsung **RQ1**.
4. **Paper pendukung:** Pradhan & Sarlo [3], Jakubowski & Tomczak [5, 6], Tomczak et al. [14], Grinsztajn et al. [20], Erickson et al. [26].
5. **Boleh diklaim:** Perbandingan lintas 6 paradigma pada regresi profil kecerahan 1D dengan partisi grup identik masih terbatas.
6. **Belum boleh diklaim:** Bahwa belum ada studi lain yang pernah memakai dataset `krkCMd` (karena [3] sudah memakainya untuk segmentasi 2D).
7. **Cara menjelaskan:** *"Penelitian sebelumnya membandingkan DLM dengan AED, atau segmentasi 2D; kita mengisi celah dengan membandingkan 6 keluarga AI pada data profil 1D yang sama."*

### Paragraf 9 — Celah Robustness dan Atribusi Peningkatan Terkendali (L8 / G2 & G3)
1. **Maksud:** Merumuskan inti ilmiah utama: kurangnya karakterisasi hubungan akurasi-bersih vs. *robustness* serta atribusi terkendali antara representasi, augmentasi, duplikasi sampel, dan anggaran *update*.
2. **Mengapa diperlukan:** Menjadi jantung kontribusi Ide 2A dan Ide 2B.
3. **Hubungan dengan penelitian:** Menjawab **RQ2** dan **RQ3**.
4. **Paper pendukung:** Hendrycks & Dietterich [31], Chatzidakis & Botton [32], Yan [33].
5. **Boleh diklaim:** Memisahkan efek keragaman augmentasi dari penambahan jumlah sampel dan jumlah *update* diperlukan agar interpretasi tidak bias.
6. **Belum boleh diklaim:** Bahwa salah satu strategi peningkatan pasti terbaik tanpa trade-off.
7. **Cara menjelaskan:** *"Kalau model teraugmentasi menang, kita ingin tahu alasannya secara adil: apakah karena variasi cahayanya, atau cuma karena datanya digandakan?"*

### Paragraf 10 — Keandalan Evaluasi dan Struktur Data Berkelompok (L9 / G4)
1. **Maksud:** Menjelaskan mengapa pengacakan baris biasa tidak sah pada `krkCMd` (ada 6 tahap waktu per garis kisi fisik) dan mengapa validasi ke grup baru berbeda dengan validasi ke seri baru (LOSO).
2. **Mengapa diperlukan:** Menunjukkan kematangan metodologi dan kejujuran batas generalisasi.
3. **Hubungan dengan penelitian:** Menjelaskan Protokol A, Protokol B (3-fold), serta rencana 5-fold dan LOSO (**RQ4**).
4. **Paper pendukung:** Jakubowski & Tomczak [6], Roberts et al. [34], Bland & Altman [35].
5. **Boleh diklaim:** Pemisahan berbasis grup mencegah kebocoran lokasi fisik; generalisasi lintas-seri tetap memerlukan protokol LOSO terpisah.
6. **Belum boleh diklaim:** Bahwa hasil LOSO sudah terbukti (karena masih tahap rencana).
7. **Cara menjelaskan:** *"Foto retak yang sama di hari ke-0 dan hari ke-14 tidak boleh dipisah ke latih dan uji—itu sama saja bocoran soal."*

### Paragraf 11 — Tujuan dan Pertanyaan Penelitian (L10a)
1. **Maksud:** Menyatakan secara ringkas masalah penelitian, 4 tujuan (O1–O4), dan 4 pertanyaan penelitian (RQ1–RQ4) dengan bahasa netral.
2. **Mengapa diperlukan:** Menjadi kontrak ilmiah yang jelas antara Pendahuluan dan Metode.
3. **Hubungan dengan penelitian:** Menghubungkan seluruh eksperimen Track I, Track II, M07D, dan rencana M08B/M08C.
4. **Paper pendukung:** (Sintesis kerangka studi ini).
5. **Boleh diklaim:** Apa yang *diselidiki* dan *dievaluasi* penelitian ini, dengan O4/RQ4 ditandai sebagai validasi terencana.
6. **Belum boleh diklaim:** Bahwa O4 sudah tercapai atau model tertentu menang.
7. **Cara menjelaskan:** *"Di akhir pendahuluan, kami merangkum tepat empat pertanyaan yang akan dijawab oleh eksperimen kami."*

### Paragraf 12 — Kontribusi yang Dituju dan Batasan Ruang Lingkup (L10b)
1. **Maksud:** Menegaskan kontribusi yang dituju secara prospektif dan menutup pintu bagi klaim di luar lingkup (bukan navigasi drone, bukan segmentasi 2D, bukan prediksi keruntuhan struktur).
2. **Mengapa diperlukan:** Melindungi manuskrip dari kritik penguji mengenai hal-hal yang memang tidak diteliti.
3. **Hubungan dengan penelitian:** Menjaga agar argumen tetap sah apa pun hasil eksperimen akhirnya nanti.
4. **Paper pendukung:** (Sintesis kerangka studi ini).
5. **Boleh diklaim:** Kontribusi kerangka benchmark, evaluasi *robustness*, dan desain atribusi terkendali.
6. **Belum boleh diklaim:** Keunggulan statistik atau kesiapan penerapan langsung di lapangan.
7. **Cara menjelaskan:** *"Kami menegaskan batas penelitian dengan jujur: fokus kami adalah estimasi lebar retak dari profil kecerahan, bukan keseluruhan sistem kamera lapangan."*
