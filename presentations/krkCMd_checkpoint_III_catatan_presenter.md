# Catatan presenter privat

## 1. Akurasi bukan satu-satunya ukuran keberhasilan.

Pembukaan: penelitian ini bukan mendeteksi retak dari foto utuh. Kita sudah memiliki garis pengukuran yang melintasi retak. Komputer membaca pola terang gelap untuk menebak lebarnya. Dulu fokusnya mencari model paling akurat. Sekarang kita juga ingin mengetahui apakah model tetap dapat dipercaya ketika kualitas input berubah. Sampaikan bahwa hasil masih sementara, bukan kesimpulan tesis.

Sumber: Snapshot penelitian hingga Run 26 · ilustrasi konseptual

## 2. Dari lomba akurasi menjadi evaluasi keandalan.

Bayangkan tiga siswa membaca penggaris. Pertama kita lihat siapa paling tepat. Kedua, lampu diredupkan dan kita lihat siapa masih tepat. Ketiga, kita coba melatih mereka dengan berbagai kondisi lampu. Itulah tiga bagian penelitian. Tidak harus membuat model baru yang menang; hasil perbandingan yang adil dan penjelasan trade-off juga bernilai ilmiah.

Sumber: DECISIONS.md · M06–M08

## 3. Apakah model akurat juga tahan gangguan?

Bedakan masalah dan gap. Masalah adalah model dapat salah membaca lebar saat profil berubah. Gap adalah bagian pengetahuan yang belum cukup dijawab oleh penelitian terdahulu. Kita sudah punya indikasi eksperimen, tetapi perlu membaca paper untuk membuktikan bahwa pertanyaan ini memang belum terjawab dengan protokol yang sebanding.

Sumber: Research positioning sementara · literature workspace LRI-01 belum dijalankan

## 4. 501 intensitas masuk, satu lebar keluar.

Bayangkan satu garis ditarik melintasi retak. Setiap titik menyimpan angka terang gelap. Bagian gelap dapat menjadi petunjuk retak, tetapi bentuknya tidak selalu sederhana. Model belajar dari 501 angka dan label manual. Satu baris bukan satu foto. Enam stage pada lokasi yang sama harus diperlakukan sebagai grup.

Sumber: Audit dataset · presentasi checkpoint awal

## 5. Satu lokasi, enam pengamatan.

Klik stage satu per satu. Grafik menunjukkan angka intensitas yang benar-benar dipakai sebagai input, bukan foto. MANwidth adalah label manual. Tekankan bahwa stage merupakan pengamatan berulang, sehingga bila satu stage masuk train dan stage lain masuk test, model bisa mendapat keuntungan karena pernah melihat lokasi serupa.

Sumber: Profil asli tertanam pada krkCMd_checkpoint_interaktif.html

## 6. Pisahkan lokasi sebelum melatih model.

Analogi: jangan belajar dari soal yang sama dengan ujian. Grup adalah Series + Image + Gridline, tanpa Stage. Protocol A digunakan untuk pengembangan, Protocol B menghasilkan prediksi out-of-fold untuk seluruh data, tetapi tetap internal karena dataset sama. Protocol C menahan satu series utuh. Group overlap nol bukan berarti ketergantungan antar lokasi dalam satu citra hilang.

Sumber: split_verification.json · M08 protocol

## 7. Bukan hanya machine learning klasik.

Jelaskan bahwa data bisa dipandang sebagai tabel 501 kolom atau sinyal spasial berurutan. Pohon keputusan membagi berdasarkan fitur, deep learning belajar representasi, model foundation memakai pengetahuan pralatih, dan signal model memperhatikan bentuk profil. Tidak semua kandidat berhasil atau layak dieksekusi; registry adalah peta pilihan, bukan daftar hasil final.

Sumber: MODEL_REGISTRY.md · model_registry.yaml

## 8. Eksperimen bertahap, bukan langsung memilih pemenang.

Setiap tahap menyaring pilihan sebelum tahap yang lebih mahal. HPO berarti mencari pengaturan model yang lebih baik, bukan mengubah data test. Setelah model dasar dipilih, kita menguji gangguan, lalu mencoba cara mengurangi dampaknya. Angka 54 adalah varian pipeline tahap pengembangan, bukan 54 arsitektur berbeda.

Sumber: Run 14 M05C · Run 22 M07D

## 9. Gangguan input, label tetap.

Geser slider. Saat profil lebih terang, angka berubah tetapi label lebar tidak diubah. Ini simulasi edukatif, bukan inferensi model dan bukan reproduksi semua matriks eksperimen. Gangguan sintetis membantu membandingkan model dalam kondisi terkontrol, tetapi belum membuktikan ketahanan terhadap semua kondisi kamera di lapangan.

Sumber: Run 15 M06 · profil asli deck awal

## 10. Dua cara membantu model membaca profil.

SNV mengurangi rata-rata lalu membagi dengan simpangan baku profil. Analogi: dua gambar dengan pencahayaan berbeda dapat memiliki bentuk lembah yang mirip. Raw mempertahankan informasi terang gelap absolut. RP05 memberi keduanya. Augmentasi hanya pada data fitting; evaluasi tetap memakai matriks yang sama. CD01 menguji apakah manfaat hanya karena data lebih banyak.

Sumber: M07A–M07D · Run 18 dan 22

## 11. HY03: belajar intensitas dan bentuk secara paralel.

Bayangkan dua pembaca: satu melihat terang gelap asli, satu melihat bentuk relatif. Keduanya memberi ringkasan ke bagian akhir model. CNN multiscale melihat pola dengan jangkauan berbeda. Kita bandingkan dengan satu pembaca saja. Ini diagram konseptual, bukan spesifikasi layer lengkap. Hasil menunjukkan arsitektur lebih kompleks belum tentu memberi manfaat.

Sumber: M07C_HY03_DESIGN_SPECIFICATION_v1.md · Run 21–22

## 12. Apakah manfaat berasal dari variasi atau jumlah data?

Jika menggandakan buku latihan yang sama tidak membantu, tetapi menambah soal dengan variasi membantu, kemungkinan variasi penting. CD01 dan AU04 sama-sama berukuran 2N. Pada HY03 single kita juga menyamakan 6.400 update optimizer. Ini memperkuat interpretasi, tetapi bukan bukti kausal universal. RealMLP update-matched diblokir karena jumlah update tidak sama.

Sumber: result_run_22_M07D.md · development OOF, bukan Protocol B

## 13. 20 dari 22 pipeline unik lengkap.

Track I bertanya model dasar mana yang baik. Track II bertanya bagaimana enhancement mengubah hasil. Ada dua pipeline yang muncul pada kedua track sehingga jumlah unik 22, bukan 24. Prediksi yang tidak sesuai otorisasi dipisahkan. Angka jutaan adalah jumlah prediksi berulang lintas kondisi, bukan jumlah sampel independen.

Sumber: M08AC_INDEPENDENT_METRIC_RECOMPUTATION.json · Run 25

## 14. Pemenang berubah sesuai tujuan evaluasi.

Pilih metrik dari dropdown. Clean MAE adalah rata-rata kesalahan absolut pada profil asli. Mean corrupted adalah rata-rata MAE dari 16 kondisi gangguan, bukan termasuk clean. Worst adalah kondisi dengan MAE terbesar. Zero-width hanya untuk label nol. Jangan mengatakan pemenang signifikan secara statistik karena pengujian inferensial belum dilakukan. Kode pipeline dapat dilihat pada appendix.

Sumber: M08AC_INTEGRATED_TRACK_I/II_LEADERBOARD.csv · raw, n=19.098

## 15. Tidak ada satu pipeline terbaik untuk semua tujuan.

Tunjukkan bahwa Extra Trees raw sekitar 14,80 µm pada clean, tetapi pipeline yang lebih tahan gangguan bukan pipeline yang sama. Jika aplikasi lebih mementingkan kondisi terburuk, pilihan bisa berbeda. Zero-width penting karena model seharusnya tidak mengarang lebar besar ketika label manual nol. Semua ini adalah nilai teramati, bukan superioritas statistik.

Sumber: M08AC integrated leaderboards · pipeline lengkap saja

## 16. Pilih kompromi, bukan sekadar ranking tunggal.

Pareto berarti tidak ada pipeline lain yang lebih baik atau sama pada kedua tujuan sekaligus dengan setidaknya satu lebih baik. Titik kiri bagus pada clean, titik bawah bagus pada gangguan. Klik titik untuk membaca nilai. Frontier ini hanya dua tujuan dan hanya pipeline lengkap yang tersedia, bukan jaminan terbaik pada worst atau zero-width.

Sumber: M08AC_INDEPENDENT_METRIC_RECOMPUTATION.json · Pareto C

## 17. Dua pipeline belum dapat ditutup.

Jelaskan singkat: model yang disimpan atau direkonstruksi harus menghasilkan prediksi yang cukup konsisten sebelum dipakai. Dua model belum memenuhi aturan lama. Run 26 hanya memakai data sintetis untuk menyelidiki, bukan mengulang benchmark. Kegagalan historis tetap dicatat. Run 27 telah direncanakan dengan kontrak prospektif, tetapi belum ada hasil yang dapat dipresentasikan.

Sumber: result_run_26_M08A_F.md · D-025A–L (persetujuan percakapan)

## 18. Bukti eksperimen perlu bertemu bukti literatur.

Kita tidak ingin mengklaim novelty hanya karena belum pernah melihat paper lain. Workspace terpisah membantu agent mencari judul, memverifikasi metadata, dan membuat antrean download. Saya mengunduh PDF melalui akses kampus, kemudian agent membaca dan mencatat bukti per halaman. Jumlah di slide adalah target, bukan paper yang sudah terkumpul.

Sumber: krkCMd_literature_workspace v0.1 · LRI-01

## 19. Apa yang masih harus dibuktikan?

Urutan ini bukan izin untuk langsung menjalankan semuanya. Setiap tahap perlu persetujuan dan hasil sebelumnya. Five-fold menguji sensitivitas pembagian data. LOSO menahan satu series utuh. Statistik perlu memperhatikan lokasi dan citra yang saling terkait. Reference Track memisahkan prediksi lama dari model yang benar-benar direproduksi.

Sumber: M08B/M08C proposed plans · Reference Track plan

## 20. Temuan sementara: akurasi tinggi tidak menjamin robustness.

Tutup dengan tiga angka yang berasal dari pipeline berbeda. Jangan membandingkan 14,80 dan 24,08 sebagai peningkatan langsung karena kondisi berbeda. Pesan utamanya adalah kita harus memilih model sesuai kebutuhan, bukan hanya satu ranking. Minta masukan dosen tentang gap, generalisasi, dan evaluasi statistik.

Sumber: Run 25 integrated Protocol B · hasil provisional

## 21. Cara membaca angka hasil penelitian.

Jika prediksi 110 dan manual 100, error absolut 10 µm. MAE merata-ratakan semua error. RMSE memberi penalti lebih besar pada kesalahan ekstrem. CCC melihat kesepakatan dengan garis identitas. Prediksi negatif secara fisik tidak masuk akal, tetapi memotongnya menjadi nol dapat mengubah metrik sehingga hasil raw dan nonnegative dipisah.

Sumber: M08AC integrated leaderboard columns

## 22. Kode pipeline dan batas interpretasi.

Gunakan appendix jika dosen menanyakan kode. AU01–AU03 merupakan kebijakan augmentasi berbeda, lihat kontrak eksperimen untuk definisi lengkap. Jangan menyebut hasil ini validasi eksternal atau hasil final. Tidak ada eksperimen baru saat membuat presentasi.

Sumber: MODEL_REGISTRY.md · M07D · M08AC · M08AF