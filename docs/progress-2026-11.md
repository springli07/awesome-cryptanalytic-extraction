# November progress / 十一月进展

Reviewed **2026-11-11**. Catalog: **58 unique works, 13 categories**. This pass adds three November works after deduplication against the 55-work October 28 baseline. See the [search audit](search-audit-2026-11-11.md).

## New works / 新增工作

- [ePrint 2026/2722](https://eprint.iacr.org/2026/2722), *Normal-Jet Masking: A Retraining-Free Defense Against Cryptanalytic Extraction of Neural Networks*. NJM is a post-training wrapper targeting the shared evidence-acquisition stage. The official abstract reports raw-logit evidence F1 reductions of **53.8–93.1%**, **1.4–9.3×** higher query cost, elimination of pure hard-label duals, and CNN source-model agreement of at least **0.9993**. These are defense results for the evaluated acquisition pipeline/budgets, not a theorem that every complete extraction route fails.
- [ePrint 2026/2723](https://eprint.iacr.org/2026/2723), *Distill and Conquer: Cryptanalytic Extraction of Local Rules in the Hard-Label Setting*. Distill–Probe–Extract recovers **validated local class-pair rules**, not victim parameters or a globally equivalent network. After student preparation the digits-MLP median online cost is **118** victim queries per attempt versus **246** for Direct; full Fashion-MNIST sessions at **320,000-call** caps yield **2.03–2.23×** Direct's accepted-rule count.
- [ePrint 2026/2778](https://eprint.iacr.org/2026/2778), also [arXiv:2611.07370](https://arxiv.org/abs/2611.07370), *Breaking TraintoDefend via Adaptive Neuron Clustering in Cryptanalytic Model Extraction*. SimBreak changes the signature-clustering rule under the same raw-output interface. On six protected MNIST FCNs it raises **first-layer signature recovery** from 0% to 100%, with relative errors **2^-24.04 to 2^-22.27**. This bypasses the protected-layer signature barrier; the paper does not itself demonstrate full end-to-end recovery of every defended network.

## Source and PDF status / 来源与 PDF 状态

Google Scholar exact-phrase monitoring returned **21** results across three pages for `"cryptanalytic extraction"`, year >= 2026, date order. The first two entries were 2026/2722 and 2026/2723; SimBreak was verified through IACR and arXiv even though it was not among those 21 displayed exact-phrase results. IACR search returned **39** results for `cryptanalytic extraction` and **30** for `cryptanalytic model extraction`; its top three current neural-extraction results were 2778, 2723 and 2722.

The official ePrint metadata/abstracts for all three were verified. The full arXiv manuscript for SimBreak was text-reviewed, including its threat model and Tables 1–3. This execution environment could not obtain the raw PDF bytes for any of the three records. The catalog therefore uses an explicit **metadata-only / PDF-verification-pending** state instead of inventing page-byte/hash values. / 三篇均不补造 PDF 页数、字节数或 SHA-256。

## Scope discipline / 范围纪律

NJM is a defense evaluation, Distill and Conquer extracts local rules, and SimBreak restores protected-layer signatures. Signature recovery, local-rule recovery and evidence suppression are kept distinct from exact full-network extraction. Sampled agreement and relative recovery error are not promoted to certified global equivalence.

No upstream research code, models, datasets or dependencies were executed.
