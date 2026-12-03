"""
manuscript/scripts/figures/generate_figures_v03.py

Generates 6 publication-quality figures (PNG 300 dpi + SVG) in English and Indonesian
for krkCMd Living Manuscript v0.3 (MAN-03).
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT_DIR = Path("manuscript/figures/v03")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.dpi": 300,
})

NAVY = "#1B365D"
BLUE = "#2B6CB0"
TEAL = "#0D9488"
AMBER = "#D97706"
CORAL = "#C2410C"
SLATE = "#475569"
LIGHT_BG = "#F1F5F9"
HIGHLIGHT_BG = "#E0F2FE"
BORDER_GRAY = "#94A3B8"


def _box(ax, x, y, w, h, text, fc=LIGHT_BG, ec=BORDER_GRAY, lw=1.1, tc="#0F172A", fontsize=8.0, bold=False, subtext=None):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=2
    )
    ax.add_patch(patch)
    weight = "bold" if bold else "normal"
    if subtext:
        ax.text(x + w / 2, y + h * 0.68, text, ha="center", va="center", color=tc, fontsize=fontsize, fontweight=weight, zorder=3)
        ax.text(x + w / 2, y + h * 0.30, subtext, ha="center", va="center", color=SLATE, fontsize=fontsize - 1.2, zorder=3, linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=tc, fontsize=fontsize, fontweight=weight, zorder=3)


def _arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.3, style="-|>"):
    arr = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=11, color=color, linewidth=lw, zorder=1)
    ax.add_patch(arr)


def _save(fig, stem: str):
    fig.savefig(OUT_DIR / f"{stem}.png", dpi=300, bbox_inches="tight", pad_inches=0.08)
    fig.savefig(OUT_DIR / f"{stem}.svg", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Figure 1: Broader inspection context and investigated measurement scope
# ---------------------------------------------------------------------------
def make_fig1(lang: str):
    fig, ax = plt.subplots(figsize=(9.2, 2.7))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    if lang == "en":
        title = "Conceptual Concrete Crack Inspection Pipeline and Investigated Experimental Scope"
        stages = [
            ("1. Structural\nInspection", "Bridges, walls,\nelements", False),
            ("2. Image\nAcquisition", "Camera / scanner\nlighting & optics", False),
            ("3. Detection &\nLocalization", "Gridlines / ROI\nextraction", False),
            ("4. Brightness\nProfile", "501-pt ordered\nintensity vector", False),
            ("5. AI Width\nEstimation", "Primary Scope\n(krkCMd)", True),
            ("6. Condition\nAssessment", "Monitoring &\ndurability", False),
        ]
        note = "Note: Upstream acquisition, 2D segmentation, camera calibration, and downstream structural safety diagnosis lie outside the primary experimental scope."
    else:
        title = "Alur Konseptual Inspeksi Retak Beton dan Ruang Lingkup Eksperimen yang Diteliti"
        stages = [
            ("1. Inspeksi\nStruktur", "Jembatan, dinding,\nelemen beton", False),
            ("2. Akuisisi\nCitra", "Kamera / pemindai\ncahaya & optik", False),
            ("3. Deteksi &\nLokalisasi", "Garis kisi / ROI\npermukaan", False),
            ("4. Profil\nKecerahan", "Vektor intensitas\n501 titik terurut", False),
            ("5. Estimasi\nLebar AI", "Ruang Lingkup\nUtama (krkCMd)", True),
            ("6. Penilaian\nKondisi", "Pemantauan &\ndurabilitas", False),
        ]
        note = "Catatan: Akuisisi hulu, segmentasi 2D, kalibrasi kamera, dan diagnosis keselamatan struktur hilir berada di luar ruang lingkup eksperimen utama."

    ax.text(0.5, 0.93, title, ha="center", va="center", fontsize=10.0, fontweight="bold", color=NAVY)
    xs = [0.015, 0.180, 0.345, 0.510, 0.675, 0.840]
    w, h = 0.135, 0.45
    y = 0.30
    for i, (x, (lbl, sub, active)) in enumerate(zip(xs, stages)):
        fc = HIGHLIGHT_BG if active else LIGHT_BG
        ec = BLUE if active else BORDER_GRAY
        lw = 2.0 if active else 1.0
        tc = NAVY if active else "#1E293B"
        _box(ax, x, y, w, h, lbl, fc=fc, ec=ec, lw=lw, tc=tc, fontsize=7.8, bold=active, subtext=sub)
        if i < 5:
            _arrow(ax, x + w + 0.008, y + h / 2, xs[i + 1] - 0.008, y + h / 2, color=NAVY if active or i == 3 else SLATE)

    ax.text(0.5, 0.10, note, ha="center", va="center", fontsize=7.5, style="italic", color=SLATE)
    _save(fig, f"fig1_scope_pipeline_{lang}")


# ---------------------------------------------------------------------------
# Figure 2: Brightness-profile-based crack width regression formulation
# ---------------------------------------------------------------------------
def make_fig2(lang: str):
    df = pd.read_csv("data/raw/krkCMd_table.csv", nrows=500)
    r_narrow = df[(df["MANwidth"] >= 50) & (df["MANwidth"] <= 90)].iloc[0]
    r_wide = df[(df["MANwidth"] >= 300) & (df["MANwidth"] <= 450)].iloc[0]
    cols = [f"x{i}" for i in range(1, 502)]
    p_narrow = r_narrow[cols].to_numpy(dtype=np.float32)
    p_wide = r_wide[cols].to_numpy(dtype=np.float32)
    idx = np.arange(1, 502)

    rng = np.random.default_rng(42)
    mu = p_wide.mean()
    p_deg = np.clip(mu + 0.6 * (p_wide - mu) - 20.0 + rng.normal(0, 5.0, size=501), 0, 255)

    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.7), sharey=True)
    if lang == "en":
        axes[0].set_title("Actual krkCMd Spatial Intensity Profiles", fontweight="bold", color=NAVY)
        axes[1].set_title("Clean vs. Degraded Profile Formulation", fontweight="bold", color=NAVY)
        lbl_n = f"Narrow crack (MANwidth = {r_narrow['MANwidth']:.1f} µm)"
        lbl_w = f"Wide crack (MANwidth = {r_wide['MANwidth']:.1f} µm)"
        lbl_c = "Clean profile $x_i \\in [0, 255]^{501}$"
        lbl_d = "Perturbed profile (contrast 0.6, shift -20, noise $\\sigma$=5)"
        xlab = "Spatial sampling index (1 to 501; 3.96875 µm/px)"
        ylab = "Grayscale intensity (0–255)"
        eq_txt = "Regression target:\n$\\hat{y}_i = f_\\theta(x_i) \\approx \\mathrm{MANwidth}_i$ (µm)"
    else:
        axes[0].set_title("Profil Intensitas Spasial Aktual krkCMd", fontweight="bold", color=NAVY)
        axes[1].set_title("Formulasi Profil Bersih vs. Terdegradasi", fontweight="bold", color=NAVY)
        lbl_n = f"Retak sempit (MANwidth = {r_narrow['MANwidth']:.1f} µm)"
        lbl_w = f"Retak lebar (MANwidth = {r_wide['MANwidth']:.1f} µm)"
        lbl_c = "Profil bersih $x_i \\in [0, 255]^{501}$"
        lbl_d = "Profil terganggu (kontras 0,6, geser -20, derau $\\sigma$=5)"
        xlab = "Indeks sampling spasial (1 s.d. 501; 3,96875 µm/px)"
        ylab = "Intensitas skala keabuan (0–255)"
        eq_txt = "Target regresi:\n$\\hat{y}_i = f_\\theta(x_i) \\approx \\mathrm{MANwidth}_i$ (µm)"

    axes[0].plot(idx, p_narrow, color=TEAL, lw=1.2, label=lbl_n)
    axes[0].plot(idx, p_wide, color=NAVY, lw=1.2, label=lbl_w)
    axes[0].set_xlabel(xlab)
    axes[0].set_ylabel(ylab)
    axes[0].set_ylim(0, 265)
    axes[0].grid(True, alpha=0.25, ls="--")
    axes[0].legend(loc="lower right", frameon=True, framealpha=0.9)

    axes[1].plot(idx, p_wide, color=NAVY, lw=1.2, label=lbl_c)
    axes[1].plot(idx, p_deg, color=CORAL, lw=0.95, alpha=0.85, label=lbl_d)
    axes[1].set_xlabel(xlab)
    axes[1].grid(True, alpha=0.25, ls="--")
    axes[1].legend(loc="lower right", frameon=True, framealpha=0.9)
    axes[1].text(0.04, 0.94, eq_txt, transform=axes[1].transAxes, va="top", ha="left",
                 fontsize=7.3, bbox=dict(boxstyle="round,pad=0.3", fc=HIGHLIGHT_BG, ec=BLUE, lw=0.8))

    plt.tight_layout()
    _save(fig, f"fig2_profile_formulation_{lang}")


# ---------------------------------------------------------------------------
# Figure 3: Overall research framework linking Idea 1, Idea 2A, and Idea 2B
# ---------------------------------------------------------------------------
def make_fig3(lang: str):
    fig, ax = plt.subplots(figsize=(9.2, 3.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    if lang == "en":
        title = "Overall Research Framework Linking Benchmark, Robustness, and Enhancement"
        b_data = ("krkCMd Dataset (19,098 profiles)", "3,183 physical groups (Series + Image + Gridline)")
        b_i1 = ("Idea 1: Multi-Paradigm Benchmark", "Classical ML/GBDT, Tabular DL,\nFoundation Models, Signal, Reference")
        b_i2a = ("Idea 2A: Comparative Robustness", "Clean vs. 16 controlled perturbations\nAccuracy–robustness association")
        b_i2b = ("Idea 2B: Controlled Enhancement", "Representations (RP00–RP05), Aug.\n(AU00–AU04), HY03 CNN, Attribution")
        b_eval = ("Multi-Objective & Grouped Validation", "Protocol A + Protocol B (3-fold CV); Planned: 5-fold, LOSO, Cluster Stats")
    else:
        title = "Kerangka Penelitian Terpadu: Benchmark, Robustness, dan Peningkatan Terkendali"
        b_data = ("Dataset krkCMd (19.098 profil)", "3.183 grup fisik (Series + Image + Gridline)")
        b_i1 = ("Ide 1: Benchmark Multi-Paradigma", "ML Klasik/GBDT, Tabular DL,\nFoundation Models, Sinyal, Referensi")
        b_i2a = ("Ide 2A: Evaluasi Robustness", "Bersih vs. 16 perturbasi terkendali\nHubungan akurasi–robustness")
        b_i2b = ("Ide 2B: Peningkatan Terkendali", "Representasi (RP00–RP05), Aug.\n(AU00–AU04), CNN HY03, Atribusi")
        b_eval = ("Validasi Berbasis Grup & Multi-Objektif", "Protokol A + Protokol B (3-fold CV); Rencana: 5-fold, LOSO, Uji Klaster")

    ax.text(0.5, 0.94, title, ha="center", va="center", fontsize=10.0, fontweight="bold", color=NAVY)
    _box(ax, 0.22, 0.72, 0.56, 0.15, b_data[0], fc=LIGHT_BG, ec=NAVY, lw=1.3, tc=NAVY, fontsize=8.2, bold=True, subtext=b_data[1])

    _box(ax, 0.02, 0.35, 0.30, 0.26, b_i1[0], fc=HIGHLIGHT_BG, ec=BLUE, lw=1.3, tc=NAVY, fontsize=8.0, bold=True, subtext=b_i1[1])
    _box(ax, 0.35, 0.35, 0.30, 0.26, b_i2a[0], fc="#FEF3C7", ec=AMBER, lw=1.3, tc="#78350F", fontsize=8.0, bold=True, subtext=b_i2a[1])
    _box(ax, 0.68, 0.35, 0.30, 0.26, b_i2b[0], fc="#CCFBF1", ec=TEAL, lw=1.3, tc="#134E4A", fontsize=8.0, bold=True, subtext=b_i2b[1])

    _box(ax, 0.12, 0.06, 0.76, 0.16, b_eval[0], fc=LIGHT_BG, ec=SLATE, lw=1.3, tc=NAVY, fontsize=8.2, bold=True, subtext=b_eval[1])

    _arrow(ax, 0.35, 0.72, 0.17, 0.62, color=NAVY)
    _arrow(ax, 0.50, 0.72, 0.50, 0.62, color=NAVY)
    _arrow(ax, 0.65, 0.72, 0.83, 0.62, color=NAVY)
    _arrow(ax, 0.17, 0.35, 0.32, 0.23, color=SLATE)
    _arrow(ax, 0.50, 0.35, 0.50, 0.23, color=SLATE)
    _arrow(ax, 0.83, 0.35, 0.68, 0.23, color=SLATE)

    _save(fig, f"fig3_research_framework_{lang}")


# ---------------------------------------------------------------------------
# Figure 4: Grouped evaluation and robustness assessment framework
# ---------------------------------------------------------------------------
def make_fig4(lang: str):
    fig, ax = plt.subplots(figsize=(8.0, 2.9))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    if lang == "en":
        title = "Grouped Data Partitioning and 17-Condition Robustness Evaluation"
        pa = ("Protocol A (Fixed Split)", "Train: 12,216 | Val: 3,060 | Test: 3,822\n0 physical group overlap")
        pb = ("Protocol B (3-Fold Grouped CV)", "19,098 OOF predictions across 3 folds\nGrouped by Series + Image (0 leakage)")
        tr = ("Fold Training Data Only", "Clean or augmented (AU01–AU04)\nNever touches held-out fold")
        ev = ("Held-Out Fold Evaluation (17 Conditions)", "1 Clean + 16 Perturbations (P01–P16)\nPhotometric, noise, blur, sampling, combined")
        mt = ("Primary Metrics & Pareto Analysis", "RAW & Nonneg MAE, RMSE, CCC, Tol (±5..±50 µm)")
    else:
        title = "Partisi Data Berbasis Grup dan Evaluasi Robustness 17 Kondisi"
        pa = ("Protokol A (Partisi Tetap)", "Latih: 12.216 | Val: 3.060 | Uji: 3.822\n0 tumpang tindih grup fisik")
        pb = ("Protokol B (3-Fold CV Berbasis Grup)", "19.098 prediksi OOF pada 3 fold\nGrup Series + Image (0 kebocoran)")
        tr = ("Khusus Data Latih Fold", "Bersih atau teraugmentasi (AU01–AU04)\nTerisolasi dari fold evaluasi")
        ev = ("Evaluasi Fold Tertahan (17 Kondisi)", "1 Bersih + 16 Perturbasi (P01–P16)\nFotometrik, derau, blur, sampling, gabungan")
        mt = ("Metrik Utama & Analisis Pareto", "MAE RAW/Nonneg, RMSE, CCC, Tol (±5..±50 µm)")

    ax.text(0.5, 0.94, title, ha="center", va="center", fontsize=9.8, fontweight="bold", color=NAVY)
    _box(ax, 0.04, 0.62, 0.42, 0.22, pa[0], fc=LIGHT_BG, ec=BORDER_GRAY, tc=NAVY, fontsize=8.0, bold=True, subtext=pa[1])
    _box(ax, 0.54, 0.62, 0.42, 0.22, pb[0], fc=HIGHLIGHT_BG, ec=BLUE, lw=1.5, tc=NAVY, fontsize=8.0, bold=True, subtext=pb[1])

    _box(ax, 0.04, 0.30, 0.42, 0.22, tr[0], fc="#CCFBF1", ec=TEAL, tc="#134E4A", fontsize=8.0, bold=True, subtext=tr[1])
    _box(ax, 0.54, 0.30, 0.42, 0.22, ev[0], fc="#FEF3C7", ec=AMBER, tc="#78350F", fontsize=8.0, bold=True, subtext=ev[1])

    _box(ax, 0.16, 0.05, 0.68, 0.16, mt[0], fc=LIGHT_BG, ec=NAVY, tc=NAVY, fontsize=8.0, bold=True, subtext=mt[1])

    _arrow(ax, 0.65, 0.62, 0.25, 0.53, color=NAVY)
    _arrow(ax, 0.75, 0.62, 0.75, 0.53, color=NAVY)
    _arrow(ax, 0.46, 0.41, 0.53, 0.41, color=TEAL)
    _arrow(ax, 0.75, 0.30, 0.60, 0.22, color=AMBER)

    _save(fig, f"fig4_grouped_robustness_{lang}")


# ---------------------------------------------------------------------------
# Figure 5: Representation, augmentation, and controlled attribution framework
# ---------------------------------------------------------------------------
def make_fig5(lang: str):
    fig, ax = plt.subplots(figsize=(9.2, 2.9))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    if lang == "en":
        title = "Representation, Augmentation, and Controlled Attribution Design"
        r1 = ("Input Representations", "RP00 Raw (501) | RP01 Center\nRP02 SNV | RP03/04 Deriv\nRP05 Raw+SNV (1002)")
        r2 = ("Training-Only Augmentation", "AU00 None | AU01 Brightness\nAU02 Contrast | AU03 Noise\nAU04 Mixed Photometric")
        r3 = ("Controlled Attribution", "CD01 Clean Duplication\n(1x sample-size control)\nAU04_UM01 Update-Matched")
        r4 = ("Scientific Isolation", "Distinguish augmentation diversity from sample count and optimizer updates")
    else:
        title = "Desain Representasi, Augmentasi, dan Atribusi Terkendali"
        r1 = ("Representasi Input", "RP00 Raw (501) | RP01 Center\nRP02 SNV | RP03/04 Deriv\nRP05 Raw+SNV (1002)")
        r2 = ("Augmentasi Data Latih", "AU00 Tanpa Aug | AU01 Cerah\nAU02 Kontras | AU03 Derau\nAU04 Fotometrik Campuran")
        r3 = ("Atribusi Terkendali", "CD01 Duplikasi Bersih\n(kontrol 1x jumlah sampel)\nAU04_UM01 Kontrol Update")
        r4 = ("Isolasi Ilmiah", "Memisahkan efek keragaman augmentasi dari jumlah sampel dan update optimizer")

    ax.text(0.5, 0.93, title, ha="center", va="center", fontsize=10.0, fontweight="bold", color=NAVY)
    _box(ax, 0.02, 0.42, 0.30, 0.40, r1[0], fc=HIGHLIGHT_BG, ec=BLUE, tc=NAVY, fontsize=8.0, bold=True, subtext=r1[1])
    _box(ax, 0.35, 0.42, 0.30, 0.40, r2[0], fc="#CCFBF1", ec=TEAL, tc="#134E4A", fontsize=8.0, bold=True, subtext=r2[1])
    _box(ax, 0.68, 0.42, 0.30, 0.40, r3[0], fc="#FEF3C7", ec=AMBER, tc="#78350F", fontsize=8.0, bold=True, subtext=r3[1])
    _box(ax, 0.14, 0.07, 0.72, 0.22, r4[0], fc=LIGHT_BG, ec=NAVY, tc=NAVY, fontsize=8.0, bold=True, subtext=r4[1])

    _arrow(ax, 0.17, 0.42, 0.35, 0.30, color=BLUE)
    _arrow(ax, 0.50, 0.42, 0.50, 0.30, color=TEAL)
    _arrow(ax, 0.83, 0.42, 0.65, 0.30, color=AMBER)

    _save(fig, f"fig5_enhancement_attribution_{lang}")


# ---------------------------------------------------------------------------
# Figure 6: HY03 conceptual architecture (verified from hy03_multiscale_cnn_v1_1.py)
# ---------------------------------------------------------------------------
def make_fig6(lang: str):
    fig, ax = plt.subplots(figsize=(9.6, 3.4))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    if lang == "en":
        title = "Conceptual Architecture of HY03 v1.1 Multiscale 1D-CNN Variants"
        s_raw = ("Raw Stream (501-pt)", "x_raw [B, 1, 501]")
        s_snv = ("SNV Stream (501-pt)", "x_snv [B, 1, 501]")
        br_txt = ("Multiscale Spatial Branch\n(61,056 params each)", "Conv1d(k=3,7,15; 16ch) + GELU\n-> Cat(48) -> Conv1d(k=5, 64)\n-> MaxPool(2) -> Conv1d(k=3, 64)\n-> AvgPool(250->8) -> Linear(64)")
        fu_txt = ("Fusion Mode (Variant-Specific)", "Single: h (64)\nDual Concat: [h_raw, h_snv] (128)\nDual Gated: g=Sigmoid(Linear(128,64))")
        hd_txt = ("Regression Head", "Linear(64/128 -> 32) -> GELU -> Linear(32 -> 1)")
        note = "Conceptual diagram verified against hy03_multiscale_cnn_v1_1.py: Single (63,169), Dual Concat (126,273), Dual Gated (132,481) params."
    else:
        title = "Arsitektur Konseptual Varian CNN 1D Multiskala HY03 v1.1"
        s_raw = ("Aliran Raw (501 titik)", "x_raw [B, 1, 501]")
        s_snv = ("Aliran SNV (501 titik)", "x_snv [B, 1, 501]")
        br_txt = ("Cabang Spasial Multiskala\n(61.056 param/cabang)", "Conv1d(k=3,7,15; 16ch) + GELU\n-> Cat(48) -> Conv1d(k=5, 64)\n-> MaxPool(2) -> Conv1d(k=3, 64)\n-> AvgPool(250->8) -> Linear(64)")
        fu_txt = ("Mode Fusi (Sesuai Varian)", "Single: h (64)\nDual Concat: [h_raw, h_snv] (128)\nDual Gated: g=Sigmoid(Linear(128,64))")
        hd_txt = ("Kepala Regresi", "Linear(64/128 -> 32) -> GELU -> Linear(32 -> 1)")
        note = "Diagram konseptual terverifikasi pada hy03_multiscale_cnn_v1_1.py: Single (63.169), Dual Concat (126.273), Dual Gated (132.481) parameter."

    ax.text(0.5, 0.94, title, ha="center", va="center", fontsize=10.0, fontweight="bold", color=NAVY)
    _box(ax, 0.02, 0.64, 0.19, 0.20, s_raw[0], fc=HIGHLIGHT_BG, ec=BLUE, tc=NAVY, fontsize=7.6, bold=True, subtext=s_raw[1])
    _box(ax, 0.02, 0.30, 0.19, 0.20, s_snv[0], fc="#CCFBF1", ec=TEAL, tc="#134E4A", fontsize=7.6, bold=True, subtext=s_snv[1])

    _box(ax, 0.25, 0.26, 0.33, 0.60, br_txt[0], fc=LIGHT_BG, ec=NAVY, lw=1.3, tc=NAVY, fontsize=7.8, bold=True, subtext=br_txt[1])
    _box(ax, 0.62, 0.50, 0.36, 0.36, fu_txt[0], fc="#FEF3C7", ec=AMBER, lw=1.3, tc="#78350F", fontsize=7.6, bold=True, subtext=fu_txt[1])
    _box(ax, 0.62, 0.20, 0.36, 0.22, hd_txt[0], fc=HIGHLIGHT_BG, ec=BLUE, lw=1.3, tc=NAVY, fontsize=7.6, bold=True, subtext=hd_txt[1])

    _arrow(ax, 0.21, 0.74, 0.25, 0.70, color=BLUE)
    _arrow(ax, 0.21, 0.40, 0.25, 0.44, color=TEAL)
    _arrow(ax, 0.58, 0.68, 0.62, 0.68, color=NAVY)
    _arrow(ax, 0.80, 0.50, 0.80, 0.43, color=AMBER)

    ax.text(0.5, 0.08, note, ha="center", va="center", fontsize=7.3, style="italic", color=SLATE)
    _save(fig, f"fig6_hy03_architecture_{lang}")


if __name__ == "__main__":
    for lang in ("en", "id"):
        make_fig1(lang)
        make_fig2(lang)
        make_fig3(lang)
        make_fig4(lang)
        make_fig5(lang)
        make_fig6(lang)
    print("Generated 12 figures (6 EN + 6 ID) in", OUT_DIR)
