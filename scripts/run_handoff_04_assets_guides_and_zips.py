"""Handoff Steps 4 & 5: Publication Asset Index, 10-20 Page Editorial Guides & 5 Verified ZIPs.

Creates in for_review/PAPER_WRITING_HANDOFF/:
  - PUBLICATION_ASSET_INDEX.csv
  - FIGURE_SOURCE_DATA/*.csv
  - FIGURE_REDESIGN_RECOMMENDATIONS.md
  - PAPER_OUTLINE_10_20_PAGES.md
  - ABSTRACT_WRITING_GUIDE.md
  - INTRODUCTION_ARGUMENT_MAP.md
  - RESULTS_DISCUSSION_ARGUMENT_MAP.md
  - MAIN_VS_SUPPLEMENTARY_ASSET_PLAN.csv
  - PAPER_HANDOFF_01_CORE.zip .. PAPER_HANDOFF_05_REPRODUCIBILITY.zip
  - PAPER_HANDOFF_SHA256SUMS.txt
  - result_paper_writing_handoff.md
"""
from __future__ import annotations

import hashlib
import io
import json
import shutil
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[1]
HANDOFF_DIR = REPO_ROOT / "for_review" / "PAPER_WRITING_HANDOFF"
FIG_DATA_OUT = HANDOFF_DIR / "FIGURE_SOURCE_DATA"
V11_DIR = REPO_ROOT / "manuscript" / "final" / "v1.1"
RUN34_DIR = REPO_ROOT / "reports" / "runs" / "M09_20261204_135127_DESKTOP-CQB09OU"
RUN35_DIR = REPO_ROOT / "reports" / "runs" / "M09R_20261204_190524_DESKTOP-CQB09OU"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_asset_inventory_and_guides() -> None:
    FIG_DATA_OUT.mkdir(parents=True, exist_ok=True)
    for csv_p in sorted((V11_DIR / "figures").glob("*_data.csv")):
        shutil.copy2(csv_p, FIG_DATA_OUT / csv_p.name)

    asset_rows = []
    for p in sorted((V11_DIR / "figures").glob("*.png")):
        asset_rows.append({
            "asset_id": p.stem.split("_")[0],
            "version": "v1.1",
            "path": p.relative_to(REPO_ROOT).as_posix(),
            "svg_available": (p.with_suffix(".svg")).exists(),
            "data_csv_available": (V11_DIR / "figures" / f"{p.stem}_data.csv").exists(),
            "status": "CORRECT_V1_1_REDESIGNED",
        })
    for p in sorted((REPO_ROOT / "manuscript" / "final" / "figures").glob("*.png")):
        asset_rows.append({
            "asset_id": p.stem.split("_")[0],
            "version": "v1.0",
            "path": p.relative_to(REPO_ROOT).as_posix(),
            "svg_available": (p.with_suffix(".svg")).exists(),
            "data_csv_available": (REPO_ROOT / "manuscript" / "final" / "figures" / f"{p.stem}_data.csv").exists(),
            "status": "LEGACY_V1_0_NEEDS_RELABEL_OR_REDESIGN",
        })
    pd.DataFrame(asset_rows).to_csv(HANDOFF_DIR / "PUBLICATION_ASSET_INDEX.csv", index=False)

    (HANDOFF_DIR / "FIGURE_REDESIGN_RECOMMENDATIONS.md").write_text(
        "# FIGURE REDESIGN RECOMMENDATIONS (10–20 Page Q1/Q2 Journal)\n\n"
        "1. **Use `v1.1` Redesigned Assets as Baseline:** `v1.1` (`manuscript/final/v1.1/figures/`) corrects `FM03 = TabICLv2`, `SG06 = MultiROCKET-HYDRA`, `RP02 = SNV`, `RP05 = Raw+SNV`, `HY03 d=1` (`63,169` & `132,481` params), 2D Pareto, and `C1a–C6` forest plot without significance stars.\n"
        "2. **Palette & Typography:** Adopt a muted, colorblind-safe palette (e.g., Okabe-Ito or muted slate/navy/ochre/teal) and keep titles concise while placing extended explanation in body paragraphs.\n"
        "3. **Main vs Supplement Split:** Keep `F1–F8` (`8` figures) in the main article and `SF1–SF3` + detailed P01–P16 heatmaps in the online supplement.\n",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "PAPER_OUTLINE_10_20_PAGES.md").write_text(
        "# PAPER OUTLINE (10–20 Page International Q1/Q2 Journal Article)\n\n"
        "**Candidate Title:** *Beyond Clean Accuracy: A Multi-Paradigm Benchmark for Robust Concrete Crack-Width Estimation* (pending researcher confirmation)\n\n"
        "1. **Abstract (~250 words):** Problem-first opening, grouped benchmark on 19,098 krkCMd profiles, clean vs synthetic corruption collapse, E05/E06 robustness gains, TabICLv2 competitiveness, conditional bootstrap bounds, and key limitations.\n"
        "2. **1. Introduction (~2.0 pages):** Lead with reliability of automated quantitative measurement under degraded visual conditions; avoid dataset-first opening or 'we' overuse; define 6 bounded research questions.\n"
        "3. **2. Materials and Methods (~3.5 pages):** Dataset (`x1–x501`, `6,400 dpi`, `3.96875 µm/px`, `MANwidth`, 4 Series / 36 Images / 3,183 Gridlines), 32-ID registry vs 22 unique pipelines (`FM03=TabICLv2`, `SG06=MultiROCKET-HYDRA`), Protocol A vs 3-fold / 5-fold / LOSO, `RP00–RP05`, `AU00–AU04`, `P01–P16`, `HY03 v1.1` (`E06` 63,169 vs `E11` V06 132,481), raw vs `max(0, y_raw)`, historical `RF03–RF05`, and `M08C` 7-endpoint cluster bootstrap.\n"
        "4. **3. Results (~4.5 pages):** Clean accuracy (`E01`, `B02`, `TabICLv2 B09`), P01–P16 collapse (`>127 µm` on `P10`), enhancement & 2D Pareto frontier (`E05` `-38.32%`, `E06` `-37.38%`, `E10` worst-case `29.770 µm`), ZW/PW & nonnegative clipping (`E06` `9.195%` neg, `B11` `11.111%` neg), 5-fold (`FM03` `G08` & `15,264` common support) & LOSO (`C2` reversal), historical `AED/DLM`, and `C1a–C6` conditional intervals.\n"
        "5. **4. Discussion (~2.5 pages):** Why clean accuracy misleads, tree/TabICLv2 vs HY03 trade-offs, diversity vs 2x exposure confounding, context-dependent LOSO ordering, and provenance of stored DLM/AED.\n"
        "6. **5. Limitations & 6. Conclusion (~1.5 pages):** All 27 documented limitations + bounded conclusions without safety certification or formal significance claims.\n",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "ABSTRACT_WRITING_GUIDE.md").write_text(
        "# ABSTRACT WRITING GUIDE\n\n"
        "- **Style:** Impersonal academic prose (avoid 'we' / 'our'); lead with the measurement reliability problem under visual degradation.\n"
        "- **Must Include:** `19,098` profiles (`x1–x501`, `36` images, `4` Series), `22` unique pipelines, `E01` (`14.799 µm` clean -> `39.046 µm` mean corr / `132.782 µm` `P10`), `TabICLv2 B09` (`14.959 µm`), `E05` (`24.084 µm`, `-38.32%`), `E06` (`24.451 µm`, `-37.38%`), `E10` (`29.770 µm` worst), `M08C` Bonferroni `99.29%` CIs (`C1b`, `C3`, `C5` below zero; `C2` reverses in LOSO), and qualified stored `DLMwidth`/`AEDwidth`.\n",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "INTRODUCTION_ARGUMENT_MAP.md").write_text(
        "# INTRODUCTION ARGUMENT MAP\n\n"
        "1. **Hook (Problem First):** Quantitative vision-based structural crack measurement fails when imaging conditions shift from clean laboratory baselines.\n"
        "2. **Methodological Gaps:** Random row-wise splitting leaks image clusters; aggregate clean MAE hides tail contrast collapse (`P10`) and zero-width vs positive-width regimes; single-paradigm studies omit modern tabular foundation models (`TabICLv2`) alongside tree ensembles and 1D CNNs.\n"
        "3. **Controlled Investigation:** Evaluate `22` grouped pipelines across clean, `16` synthetic perturbations, `RP00–RP05`, `AU00–AU04`, `HY03`, 5-fold/LOSO sensitivity, and paired image-cluster bootstrap uncertainty.\n",
        encoding="utf-8",
    )

    (HANDOFF_DIR / "RESULTS_DISCUSSION_ARGUMENT_MAP.md").write_text(
        "# RESULTS & DISCUSSION ARGUMENT MAP\n\n"
        "- **Result Pillar 1:** Conventional trees (`E01`) and `TabICLv2` (`B09`) lead clean MAE but collapse under `P10` (`0.6x` contrast).\n"
        "- **Result Pillar 2:** `E05` (`Raw+SNV + AU02`) and `E06` (`HY03 Single Raw + AU04_UM01`) define the robust end of the 2D Pareto frontier (`C3 = -14.962 µm`, `C1b = -14.595 µm`), while `E10` (`SNV + AU04`) caps worst-case MAE (`29.770 µm`).\n"
        "- **Result Pillar 3:** Nonnegative clipping is reported separately (`E06` `9.195%` neg, `B11` `11.111%` neg); `5`-fold (`FM03` `G08` & `15,264` common support) and `LOSO` (`C2` reversal) expose split and Series heterogeneity.\n"
        "- **Discussion Guardrails:** Frame `HY03` as competitive rather than universally superior; note `2x` exposure vs diversity confounding; preserve descriptive-only `DLM/AED` boundaries.\n",
        encoding="utf-8",
    )

    plan = [
        ("T1", "Table", "Main", "Dataset hierarchy (4 Series, 36 Images, ZW/PW)"),
        ("T2", "Table", "Main", "32-model registry participation"),
        ("T3", "Table", "Main", "Complete 22-pipeline primary Protocol B metrics (raw MAE/RMSE/CCC/Worst)"),
        ("T4", "Table", "Main", "Canonical RP00-05, AU00-04 & HY03 E06/E11 specs"),
        ("T5", "Table", "Main", "5-fold (incl. FM03 common support) & LOSO sensitivity"),
        ("T6", "Table", "Main", "Qualified historical Reference Track (RF03/RF04)"),
        ("T7", "Table", "Main", "Exact 7 statistical endpoints (M08C 95% & 99.29% CIs)"),
        ("T8", "Table", "Main/Supp", "Raw vs nonnegative clipping & ZW/PW decomposition"),
        ("F1-F8", "Figures", "Main", "8 redesigned v1.1 main figures (profiles, framework, schema, HY03, benchmark, Pareto, cross-protocol, forest plot)"),
        ("SF1-SF3", "Figures", "Supplement", "Supplementary raw/nn, ZW/PW, and LOSO per-Series C4/C5 plots"),
    ]
    pd.DataFrame(plan, columns=["asset_id", "type", "placement", "description"]).to_csv(
        HANDOFF_DIR / "MAIN_VS_SUPPLEMENTARY_ASSET_PLAN.csv", index=False
    )


def _collect_files(paths: list[Path]) -> list[Path]:
    out: list[Path] = []
    seen: set[Path] = set()
    for p in paths:
        if not p.exists():
            continue
        if p.is_file():
            rp = p.resolve()
            if rp not in seen:
                seen.add(rp)
                out.append(p)
        elif p.is_dir():
            for fp in sorted(p.rglob("*")):
                if fp.is_file():
                    rp = fp.resolve()
                    if rp not in seen:
                        seen.add(rp)
                        out.append(fp)
    return out


def build_verified_zip(zip_path: Path, srcs: list[Path]) -> dict[str, Any]:
    files = _collect_files(srcs)
    manifest = []
    seen_arc: set[str] = set()
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp in files:
            arc = fp.relative_to(REPO_ROOT).as_posix()
            assert arc not in seen_arc, f"Duplicate archive path: {arc}"
            seen_arc.add(arc)
            data = fp.read_bytes()
            zf.writestr(arc, data)
            manifest.append({"archive_path": arc, "size_bytes": len(data), "sha256": sha256_bytes(data)})
        zf.writestr("INTERNAL_SHA256_MANIFEST.csv", pd.DataFrame(manifest).to_csv(index=False).encode("utf-8"))

    with zipfile.ZipFile(zip_path, "r") as zf:
        assert zf.testzip() is None
        man = pd.read_csv(io.BytesIO(zf.read("INTERNAL_SHA256_MANIFEST.csv")))
        for _, r in man.iterrows():
            raw = zf.read(r["archive_path"])
            assert len(raw) == int(r["size_bytes"]) and sha256_bytes(raw) == r["sha256"]

    return {
        "zip_name": zip_path.name,
        "zip_size_bytes": zip_path.stat().st_size,
        "zip_sha256": sha256_file(zip_path),
        "n_members": len(manifest),
        "crc_ok": True,
        "manifest_verified": True,
    }


def package_handoff() -> list[dict[str, Any]]:
    pkgs = {
        "PAPER_HANDOFF_01_CORE.zip": [
            HANDOFF_DIR / "CURRENT_RESEARCH_STATE.md",
            HANDOFF_DIR / "CANONICAL_METHODS_FOR_PAPER.md",
            HANDOFF_DIR / "CANONICAL_PIPELINE_REGISTER.csv",
            HANDOFF_DIR / "CANONICAL_REPRESENTATION_AUGMENTATION_CORRUPTION_REGISTER.csv",
            HANDOFF_DIR / "STRONGEST_SCIENTIFIC_FINDINGS.csv",
            HANDOFF_DIR / "RESEARCH_GAP_EVIDENCE_MATRIX.csv",
            HANDOFF_DIR / "RESEARCH_POSITIONING_REPORT.md",
            HANDOFF_DIR / "NOVELTY_AND_CLAIM_LIMITATIONS.md",
            HANDOFF_DIR / "EXTERNAL_DATASET_FEASIBILITY_REGISTER.csv",
            HANDOFF_DIR / "PAPER_OUTLINE_10_20_PAGES.md",
            HANDOFF_DIR / "ABSTRACT_WRITING_GUIDE.md",
            HANDOFF_DIR / "INTRODUCTION_ARGUMENT_MAP.md",
            HANDOFF_DIR / "RESULTS_DISCUSSION_ARGUMENT_MAP.md",
            HANDOFF_DIR / "MAIN_VS_SUPPLEMENTARY_ASSET_PLAN.csv",
        ],
        "PAPER_HANDOFF_02_RESULTS.zip": [
            HANDOFF_DIR / "MASTER_RESULT_TABLE_INDEX.csv",
            HANDOFF_DIR / "PAPER_RESULTS_SUMMARY.md",
            HANDOFF_DIR / "METHODS_SOURCE_LINKAGE.csv",
            HANDOFF_DIR / "CANONICAL_RESULT_TABLES",
            RUN35_DIR / "statistical_reconciliation",
            RUN35_DIR / "numerical_reconciliation",
        ],
        "PAPER_HANDOFF_03_LITERATURE.zip": [
            HANDOFF_DIR / "LITERATURE_MASTER_INVENTORY.csv",
            HANDOFF_DIR / "LITERATURE_DUPLICATE_REGISTER.csv",
            HANDOFF_DIR / "LITERATURE_ACCESS_LIMITATIONS.csv",
            HANDOFF_DIR / "LITERATURE_EVIDENCE_MATRIX.csv",
            HANDOFF_DIR / "PRIORITY_PAPER_READING_NOTES.md",
            HANDOFF_DIR / "LITERATURE_TO_MANUSCRIPT_SECTION_MAP.csv",
            V11_DIR / "references",
            RUN35_DIR / "literature",
        ],
        "PAPER_HANDOFF_04_VISUALS.zip": [
            HANDOFF_DIR / "PUBLICATION_ASSET_INDEX.csv",
            HANDOFF_DIR / "FIGURE_SOURCE_DATA",
            HANDOFF_DIR / "FIGURE_REDESIGN_RECOMMENDATIONS.md",
            V11_DIR / "figures",
            REPO_ROOT / "scripts" / "run_m09r_stage_gh_assets.py",
        ],
        "PAPER_HANDOFF_05_REPRODUCIBILITY.zip": [
            HANDOFF_DIR / "MASTER_FILE_INVENTORY.csv",
            HANDOFF_DIR / "MASTER_ACCEPTED_EVIDENCE_REGISTER.csv",
            HANDOFF_DIR / "MASTER_SOURCE_LOCATION_REGISTER.csv",
            HANDOFF_DIR / "MISSING_OR_UNAVAILABLE_EVIDENCE.csv",
            RUN35_DIR / "reproducibility",
            RUN35_DIR / "governance" / "M09R_OPERATION_AND_SCOPE_REGISTER.json",
        ],
    }

    res_list = []
    sha_lines = []
    for zn, srcs in pkgs.items():
        r = build_verified_zip(HANDOFF_DIR / zn, srcs)
        res_list.append(r)
        sha_lines.append(f"{r['zip_sha256']}  for_review/PAPER_WRITING_HANDOFF/{zn}")

    (HANDOFF_DIR / "PAPER_HANDOFF_SHA256SUMS.txt").write_text("\n".join(sha_lines) + "\n", encoding="utf-8")
    return res_list


def write_main_handoff_report(zip_results: list[dict[str, Any]]) -> None:
    z_rows = "\n".join(
        f"| `{z['zip_name']}` | {z['zip_size_bytes']:,} | {z['n_members']} | `{z['zip_sha256'][:16]}...` | VERIFIED |"
        for z in zip_results
    )
    md = f"""# Post-Research Paper Writing Handoff (`krkCMd_research_starter_v1`)

**Researcher:** Nur Ridho Abdurrahmansyah (Magister Teknik Informatika, ITS)  
**Target:** 10–20-Page International Journal Manuscript (Q1 / Q2)  
**Mode:** Read-Only Evidence Inventory, Literature Assessment & Editorial Handoff

---

## 1. Latest Research State
- **Closed Scientific Execution (M00–M08C):** `13,246,128` accepted outer prediction records across `152` logical slots (`66` 3-fold, `54` 5-fold, `32` LOSO) over `N = 19,098` profiles (`36` images, `4` concrete Series), plus `20,000` saved `M08C` cluster-bootstrap draws across `7` endpoints (`C1a–C6`).
- **Run 34 (`M09`):** Agent-reported `COMPLETE_WITH_DOCUMENTED_LIMITATIONS`; Researcher reviewer disposition `PARTIAL_WITH_DOCUMENTED_LIMITATIONS` (`D-033B`); `v1.0` manuscripts classified `MAJOR_REVISION_REQUIRED`.
- **Run 35 (`M09-R`):** Agent-completed `COMPLETE_WITH_DOCUMENTED_LIMITATIONS` (`v1.1` bilingual DOCX, canonical fact gate `PASS`, `7`-endpoint editorial gate `PASS`, `8` tables, `11` redesigned figures, `5` verified ZIPs), **pending final researcher review & visual Word/LibreOffice inspection** (`Visual PDF rendering: UNAVAILABLE`).

## 2. Inventory & Literature Coverage
- **Workspace Inventory:** `4,447` files indexed in `MASTER_FILE_INVENTORY.csv` (large prediction `.csv.gz` & checkpoints referenced by location in `MASTER_SOURCE_LOCATION_REGISTER.csv`).
- **Literature Directory (`papers/`):** `146` total files (`145` PDFs + `1` non-PDF), `0` exact SHA-256 duplicates, `142` PDFs with extracted text via `pypdf`, `4` access/extraction limitations, `16` priority papers deeply inspected (`pp. 1–2` excerpts in `PRIORITY_PAPER_READING_NOTES.md`), and `38` verified bibliography entries (`[1]–[38]`; `33` with local PDF SHA-256s).

## 3. Strongest Supported Scientific Claims (`STRONGEST_SCIENTIFIC_FINDINGS.csv`)
1. **Clean vs Corrupted Trade-off:** `E01` Extra Trees (`14.799 µm` CLEAN) and `B09` TabICLv2 (`14.959 µm` CLEAN) lead unperturbed accuracy but collapse under `P10` `0.6x` contrast (`132.782 µm` / `127.979 µm`).
2. **Enhancement & 2D Pareto Frontier:** `E05` (`Raw+SNV + AU02` contrast) cuts mean corrupted MAE by `38.32%` (`24.084 µm`, `C3 = -14.962 µm` `[-20.568, -9.772]`), `E06` (`HY03 Single Raw AU04_UM01`, `63,169` params, `50` ep) reaches `24.451 µm` (`-37.38%`, `C1b = -14.595 µm`), and `E10` (`SNV + AU04`) bounds worst-condition MAE at `29.770 µm`.
3. **Zero-Width & Nonnegative Clipping:** `E09` (`RealMLP Raw+SNV Noise`) achieves `C5 = -2.911 µm` (`[-4.413, -1.763]`); `E06` has `9.195%` clean negative predictions (`18.941 -> 18.531 µm`) and `B11` (`SG06 MultiROCKET-HYDRA`) has `11.111%` (`50.594 -> 48.667 µm` mean corr).
4. **Cross-Protocol & Historical Boundaries:** `FM03` failed 5-fold Fold 0 (`G08 0.1241 > 0.10 µm`; matched `N=15,264` diff `+0.4396` vs 3-fold `+0.3560 µm`); `C2` (`E06−E07` MeanCorr) reverses direction in LOSO (`+0.2946 -> -0.6388 µm`); stored `DLMwidth` (`13.855 µm`) and `AEDwidth` (`34.054 µm`) are descriptive only.

## 4. Research Positioning, External Datasets & 10–20 Page Structure
- **Positioning:** Reliable AI-based quantitative measurement under degraded observations, investigated through accuracy–robustness trade-offs in concrete crack-width regression (`PAPER_OUTLINE_10_20_PAGES.md`).
- **External Datasets:** `krkCMd` raw images (`Zenodo 14568863`) support future re-extraction; `Carrasco (2021)` / segmentation datasets (`Crack500`/`DeepCrack`) / `TSER` / `NIR` are conceptual or incompatible without re-extraction (`EXTERNAL_DATASET_FEASIBILITY_REGISTER.csv`).
- **Recommended Assets:** `8` main tables (`T1–T8`) and `8` main figures (`F1–F8`), with `SF1–SF3` and full `P01–P16` condition matrices in supplementary materials (`MAIN_VS_SUPPLEMENTARY_ASSET_PLAN.csv`).

## 5. Verified Handoff Archives (`for_review/PAPER_WRITING_HANDOFF/`)
| Archive | Size (Bytes) | Members | SHA-256 (Prefix) | Verification |
|---|---:|---:|---|---|
{z_rows}

## 6. Remaining Researcher Decisions
- Confirm final title, author list, affiliation wording, corresponding email, ORCID, CRediT roles, competing interests, funding, AI disclosure, public data/code scope, target Q1/Q2 journal, and perform visual DOCX inspection in Word/LibreOffice.
"""
    (HANDOFF_DIR / "result_paper_writing_handoff.md").write_text(md, encoding="utf-8")


def main() -> None:
    build_asset_inventory_and_guides()
    z_res = package_handoff()
    write_main_handoff_report(z_res)
    print(json.dumps({"zips": z_res}, indent=2))


if __name__ == "__main__":
    main()
