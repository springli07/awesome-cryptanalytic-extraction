# November 11 monitoring audit / 11 月 11 日文献监测审计

Checked **2026-11-11** against `main` at baseline commit `622d58321b22e86b83efdbeefc25a13ca367c0a2` (**55 works, 13 categories**). Repository catalog, bilingual templates, prior progress/search/update documents, BibTeX, comparison/source data, source audit, manifests and validation scripts were read before edits.

Outcome: **three genuinely new works**, no duplicate aliases created. Updated catalog target: **58 works**.

## Searches actually performed / 实际检索

| Source | Exact coverage |
|---|---|
| Google Scholar | `"cryptanalytic extraction"`, year >= 2026, date order. Three pages were read: **21 displayed results total**, no CAPTCHA/rate-limit block. Pages 1–2 contained 20 rows; page 3 contained the existing CNN paper. |
| IACR ePrint | Search `cryptanalytic extraction`: **39 results**; first page read. Search `cryptanalytic model extraction`: **30 results**; result set screened for neural-network extraction. Current top three were **2026/2778**, **2026/2723**, **2026/2722**. |
| Primary verification | Official ePrint records for 2722/2723/2778; arXiv:2611.07370v1 full text for SimBreak. |

Broader web queries were also used for near-synonyms and affiliations. This is targeted monitoring rather than a systematic-review proof of absence.

## Identity decisions / 去重

- **2026/2722**: new defense paper; no DOI/ePrint/arXiv/title/alias collision in the 55-work baseline.
- **2026/2723**: new hard-label local-rule paper; distinct target from the earlier assisted *Extraction meets Distillation* record.
- **2026/2778** / **arXiv:2611.07370**: one work. The ePrint record is primary in the catalog; arXiv is an alias, not another counted paper.
- Existing 2026/2628, 2161, 2127, 2097, 2095, 2061, 1943 and older results were already represented and were not duplicated.

## Verified recovery scope / 核验的恢复范围

### ePrint 2026/2722 — Normal-Jet Masking
Official abstract: seven MLPs, raw-logit evidence F1 reduced **53.8–93.1%**, query cost increased **1.4–9.3×**, pure hard-label duals eliminated; CNN agreement at least **0.9993**. NJM targets evidence acquisition before signature/parameter recovery. The abstract does not establish universal failure of every end-to-end attack.

### ePrint 2026/2723 — Distill and Conquer
Official abstract: victim hard labels only; student gradients propose directions around verified boundary anchors. Digits MLP median recorded online cost decreases **246 → 118** queries/attempt after student preparation. Full Fashion-MNIST sessions include preparation/failures and yield **2.03–2.23×** Direct's accepted-rule count under **320,000-call** caps. The extracted object is a validated **local class-pair rule**, not hidden weights or a global equivalent model. A separate student-level Blended-watermark test reports 99.99% trigger / 91.79% clean agreement and is not relabeled as parameter extraction.

### ePrint 2026/2778 / arXiv:2611.07370 — SimBreak
The full arXiv manuscript states a **raw numerical output** oracle, known architecture/activations and adaptive knowledge of TraintoDefend. Evaluation uses six MNIST FCNs with structures 784-8x2-1, 784-16x2-1, 784-16x3-1, 784-16x8-1, 784-32x2-1 and 784-64x2-1. Table 3 reports **100% first-layer signature recovery** for all six after SimBreak, versus 0% with the original clustering rule, with relative errors **2^-24.04 to 2^-22.27**. This verifies a bypass of the protected-layer signature-clustering barrier, not a demonstrated full-network end-to-end extraction result.

Affiliations verified from the manuscript: Haojie Wu, Tianshuo Cong and Guoyan Zhang — School of Cryptologic Science and Engineering, Shandong University; Haolin Liu — School of Computer Science, Shanghai Jiao Tong University.

## PDF provenance and schema change / PDF 来源与 schema 变更

Raw PDF bytes for these three new records could not be obtained by the execution environment. No page count, byte count or SHA-256 was fabricated. The catalog renderer/validator is adjusted backwards-compatibly: existing verified records retain the old required fingerprint fields; a record with `pdf.verification="pending"` must keep filename/pages/bytes/SHA-256 null and carry an explanatory note. The later verification follow-up makes optional full-corpus hash validation fail explicitly while any PDF is pending; it no longer silently skips these records or implies complete byte verification.

The SimBreak PDF parser exposed a 17-page rendering for manuscript review, but because the raw bytes were not independently obtained, that observed page count is deliberately **not** promoted into the catalog fingerprint.

## Execution limits / 执行边界

At initial publication, the execution container could not resolve `github.com`, so that environment did not run the local Python render/validation commands. GitHub's connected Git Data API is used instead for non-destructive blob/tree/commit/ref updates. Generated catalog/comparison/code-index files are produced from the repository's current renderer logic, and structural checks are performed before publishing. The initial publication did **not** run those local Python commands; the independently materialized follow-up below did.

No upstream research code was executed.

## Post-publication validation follow-up / 发布后验证跟进

The exact published snapshot at `8f50cb5c4739a0d30ebe96508eac36b22c373e14` was materialized and its Git tree verified as `4067a48e195e1636fdea6ec050dc5da0cbc4aaf9`. Actual Python checks found stale generated BibTeX and comparison documents. Both repository renderers were run; the correction changes generated output only, without changing paper data, identities, comparison evidence, or pinned sources.

The PDF corpus validator was also made fail-closed: normal catalog checks explicitly report the three pending IDs, while `--ref` rejects an incomplete corpus instead of silently skipping pending records. Three offline regression tests cover pending rejection, successful byte/hash verification and rejection of an incorrect hash.

Follow-up checks passed: catalog render/check and validation; comparison render/check and strict validation; six offline tests; an existing-source collector dry run; and whitespace diff checks. All 58 catalog/comparison/manifest records, 27 source repositories and 22 pinned gitlinks remain covered. The real-catalog `--ref` invocation was tested to fail with all three pending IDs, as required. These results do not claim that the missing archive PDFs were verified or that upstream experiments were reproduced.
