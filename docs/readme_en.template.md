# Awesome Cryptanalytic Extraction

A curated bibliography of **cryptanalytic neural-network extraction**, structural and parameter recovery, reproducibility code, limitations, and defenses.

[中文版](README_zh-CN.md)

## Field-wide research timeline

```mermaid
---
config:
  block:
    padding: 12
---
block-beta
  columns 4
  track("Research track") old("2016–2023") mid("2024–2025") latest("2026")

  base("Foundations") base1("2016 · Prediction APIs<br/>2019 · Fidelity and ReLU inversion") space space
  mlp("MLP / FCNN") mlp1("2020 · Numerical outputs<br/>2023 · Conditional polynomial time") mlp2("2024 · Hard labels<br/>2025 · Partial layers, identifiability") mlp3("End-to-end and unknown structure<br/>Assumptions and precision matter")
  cnn("CNN") space space cnn3("Max pool: numerical / signature evidence<br/>Avg pool: scoped end-to-end hard labels")
  rnn("RNN") space space rnn3("Shared recurrent weights<br/>Conditional tanh recovery; small tests")
  gnn("GNN") space space gnn3("Message-passing GNNs<br/>Hard labels under stated assumptions")
  trans("Transformer / LLM") space trans2("2024 · Partial output projection") trans3("Attention, FFNs, synthetic blocks<br/>Equivalent GPT-2; approx. Pythia backbone")
  act("Activations &amp; MoE") space act2("2025 · PReLU") act3("Piecewise-linear and GeLU<br/>Shallow MoE experiments")
  num("Precision &amp; privacy") space num2("2024 · Side-channel assistance") num3("Quantized ReLU and fixed-point inference<br/>MPC arithmetic emulation, not deployment")
  def("Defense") space def2("2025 · Train to Defend") def3("Retraining-free masking<br/>Adaptive and utility evaluations")

  base --> base1
  mlp --> mlp1
  cnn --> cnn3
  rnn --> rnn3
  gnn --> gnn3
  trans --> trans2
  act --> act2
  num --> num2
  def --> def2
  old --> mid
  mid --> latest
  mlp1 --> mlp2
  mlp2 --> mlp3
  trans2 --> trans3
  act2 --> act3
  num2 --> num3
  def2 --> def3

  classDef axis fill:#173451,stroke:#173451,color:#ffffff;
  classDef frontier fill:#176aa5,stroke:#176aa5,color:#ffffff;
  class track,old,mid axis
  class latest frontier
  classDef baseStyle fill:#eef2f6,stroke:#60758b,stroke-width:1.2px,color:#152941;
  class base,base1 baseStyle
  classDef mlpStyle fill:#e7f4ff,stroke:#2276ad,stroke-width:1.2px,color:#152941;
  class mlp,mlp1,mlp2,mlp3 mlpStyle
  classDef cnnStyle fill:#e5f6ef,stroke:#238669,stroke-width:1.2px,color:#152941;
  class cnn,cnn3 cnnStyle
  classDef rnnStyle fill:#f1eafd,stroke:#7952b3,stroke-width:1.2px,color:#152941;
  class rnn,rnn3 rnnStyle
  classDef gnnStyle fill:#fff0e4,stroke:#a86435,stroke-width:1.2px,color:#152941;
  class gnn,gnn3 gnnStyle
  classDef transStyle fill:#e9efff,stroke:#4966b6,stroke-width:1.2px,color:#152941;
  class trans,trans2,trans3 transStyle
  classDef actStyle fill:#faeaf1,stroke:#9e5578,stroke-width:1.2px,color:#152941;
  class act,act2,act3 actStyle
  classDef numStyle fill:#fff6d7,stroke:#8c741b,stroke-width:1.2px,color:#152941;
  class num,num2,num3 numStyle
  classDef defStyle fill:#ffebe8,stroke:#ad5948,stroke-width:1.2px,color:#152941;
  class def,def2,def3 defStyle
```

Read across eras and down by research track. Arrows guide the reading order, not shared access assumptions. Blank space means no selected milestone. See the [milestone source index](docs/research-timeline.md).

## Where the research stands | 2026-12-14

**The question is no longer just whether recovery is possible. It is what can be recovered, with which interface, and to what accuracy.** Three recent results mark different boundaries:

| Direction | What the paper establishes | What it does not establish |
|---|---|---|
| [tanh recurrent networks](https://eprint.iacr.org/2026/3340) | With final scalar sequence outputs, the exact result requires a known architecture and some exact parameters in advance. The separate all-unknown experiment reports approximate fitting on 40 small synthetic two-layer networks. | Exact recovery with both architecture and parameters unknown. |
| [Mixture-of-experts networks](https://eprint.iacr.org/2026/3260) | The MNIST experiments reach two layers with hard labels and three with full logits, with nonzero parameter errors. | Exact parameter-by-parameter recovery or extraction of deployed MoE language models. |
| [Fixed-point private inference](https://eprint.iacr.org/2026/3275) | In a plaintext emulation with probabilistic truncation, all-layer integer weights were recovered exactly in 58 of 60 MNIST trials; bias errors remained. | Recovery from a live MPC deployment or a hard-label interface. |

These are author-reported results, not independent reproductions. [Source and version evidence](docs/search-audit-2026-12-14.md)

**Updated {{DATE}} · {{COUNT}} unique works · 13 categories.** Includes preprints, selected adjacent theory, two surveys, and one explicitly labeled course report. This is a broad, source-checked collection, not a claim of exhaustive coverage of all model stealing.

[September progress](docs/progress-2026-09.md) · [October progress](docs/progress-2026-10.md) · [November progress](docs/progress-2026-11.md) · [Latest source audit](docs/search-audit-2026-12-14.md) · [BibTeX](bib/cryptanalytic_extraction.bib) · [Machine-readable catalog](data/papers.json) · [Stage comparisons](docs/comparison_en.md) · [Original code collection](code/README.md)

## Research timeline | Newest first

Dates indicate when the catalog recorded a development, not necessarily when the paper first appeared. Archive aliases, withdrawals and evidence upgrades are tracked separately from new research findings.

| Date | What changed and where the result stops |
|---|---|
| **2026-12-14** | [tanh RNN recovery](https://eprint.iacr.org/2026/3340) separates exact results with prior knowledge from all-unknown numerical fitting. The MoE and fixed-point studies reviewed alongside it add evidence for shallow expert networks and emulated private inference, respectively. |
| **2026-12-11** | [Pythia-14M](https://arxiv.org/abs/2612.13092v1) reports approximate recovery of a six-block pretrained backbone in native FP32. It uses a continuous-vector interface and retains the original embeddings, final normalization and head for language evaluation. The 24-layer case is synthetic. |
| **2026-12-10** | [GPT-2 small](https://arxiv.org/abs/2612.10948v1) reports canonical equivalent parameters under a privileged interface, not full weight recovery from a text API. The [piecewise-linear study](https://eprint.iacr.org/2026/3206) extends hard-label evidence to multi-piece activations and selected pooling CNNs; the main parameter error counts exclude the output layer. |
| **2026-12-08** | [GeLU](https://eprint.iacr.org/2026/3167) reports hard-label experiments on a four-hidden-layer model; sampled label agreement does not imply exact parameters. [Deeper ReLU signatures](https://eprint.iacr.org/2026/3171) are a stage result under numerical outputs and an exact-prefix assumption. |
| **2026-12-07** | [Quantized ReLU](https://arxiv.org/abs/2612.07540v1) adds finite-precision evidence; [Gemma readout](https://arxiv.org/abs/2612.04026v1) concerns a partial readout subspace; [SPEAR](https://eprint.iacr.org/2026/3110) reports lower CNN query counts under numerical outputs. The interfaces and recovery targets are not interchangeable. |
| **2026-12-02** | [Synthetic multilayer Transformers](https://eprint.iacr.org/2026/3082) and a [single full Transformer block](https://eprint.iacr.org/2026/3107) provide distinct evidence for equivalent multilayer recovery and block-level recovery at different precisions, not whole-model extraction through an ordinary token API. |
| **2026-11-11** | [Normal-Jet Masking](https://eprint.iacr.org/2026/2722) studies a defense without retraining. [Distill and Conquer](https://eprint.iacr.org/2026/2723) recovers local rules rather than original parameters, while [SimBreak](https://eprint.iacr.org/2026/2778) concerns first-layer signatures in protected networks. |
| **2026-10-28** | [Smooth FFN work](https://arxiv.org/abs/2608.28843) studies approximate recovery of isolated modules. [Vector-output signatures](https://arxiv.org/abs/2609.35487) and [extraction with distillation](https://arxiv.org/abs/2610.33671) concern signature estimation and assisted reconstruction, respectively. The [earlier polynomial-time hard-label work](https://doi.org/10.1007/s00145-026-09586-5) gained a journal publication, not another entry. |
| **2026-09-30** | [Unknown-architecture CNN work](https://arxiv.org/abs/2609.27427) extends architecture recovery to specified convolution/pooling networks. [End-to-end hard-label work](https://arxiv.org/abs/2609.21941) addresses a distinct recovery target. The [limited-architecture-knowledge preprint](https://eprint.iacr.org/2026/2127) was later withdrawn and is retained for the record. |
| **2026-09-18** | [Normal Alignment](https://arxiv.org/abs/2609.18751) advances hard-label sign recovery, a stage result. The [privacy-preserving ML preprint](https://eprint.iacr.org/2026/848) was updated under the same identity. |
| **2025–early 2026** | [Cross-layer work](https://eprint.iacr.org/2025/1868) examines dead and persistent neurons and conditions behind polynomial guarantees. [Algebraic signatures](https://eprint.iacr.org/2026/1164) add hard-label signature experiments on max-pooling CNNs, not whole-model weight recovery. |
| **2024** | [Hard-label cryptanalytic extraction](https://eprint.iacr.org/2024/1403) studies class-only outputs rather than numerical scores; the [polynomial-time work](https://eprint.iacr.org/2024/1580) gives results for specified network classes and assumptions. |
| **2020** | [CRYPTO 2020](https://arxiv.org/abs/2003.04884) established a cryptanalytic view of parameter leakage from numerical ReLU outputs, a comparison point for later hard-label results. |

**Archive notes:** [ePrint 2026/3243](https://eprint.iacr.org/2026/3243), checked December 12, is the GPT-2 small paper above, not a separate result. ePrint 2026/1025 and 2026/2127 were withdrawn on September 19 and October 1, respectively. See the [source audit](docs/search-audit-2026-12-14.md) and monthly records.

## Open Questions After These Results

- **Unknown general architectures:** studied ReLU fully connected and convolution/pooling models now have architecture-recovery results. Mixed operators, residual paths, weak size priors and composition still require separate evidence.
- **Hard-label max-pooling:** no longer an empty category. Robust full-layer/sign/bias recovery, winner switches and event observability should be evaluated beyond small signature-recovery demonstrations.
- **Practical precision and cost:** relate numerical stability to query budgets, conditioning, rate limits, abstentions and probability truncation; do not equate real-arithmetic polynomiality with cheap extraction.
- **Identifiability:** report dead/persistent neurons, equivalent parameterizations and canonicalization explicitly. A failure to recover one parameterization is not automatically security.
- **Adaptive defenses:** evaluate training regularization and output modifications against adapted attacks, with utility loss and attack budget fixed. Small-model experiments do not establish universal security.
- **Composition:** recovering attention, output projections or isolated GLU blocks does not establish recovery of their composition through an ordinary token API.

## Scope and Reading Guide

<img src="assets/taxonomy.png" alt="Neural-network and block-cipher structural analogy" width="100%">

The cryptanalytic analogy treats weights as hidden parameters and inputs as chosen queries. Differential, geometric or algebraic leakage can expose more than ordinary test-set imitation. It is an analogy, not an assertion that a network is a secure cipher.

1. Start with **foundations**, then CRYPTO 2020, EUROCRYPT 2024 and the raw-output improvements.
2. Read **hard-label extraction** together with its partial-layer and polynomiality limitations.
3. Compare **CNN/pooling, activation, RNN/GNN and attention** results under their exact oracle assumptions.
4. Read **finite precision and defenses** before treating an idealized recovery theorem as a deployable attack.
5. Use **related theory, partial LLM extraction and side-channel work** as explicitly separated context, not interchangeable threat models.

| Axis | Distinctions to retain |
|---|---|
| Oracle | Raw real-valued outputs; probabilities/top-k scores; top-1 label only; explanations; physical leakage |
| Recovery | Architecture; signature up to scale/sign; oriented parameters; canonical equivalent function; partial block; whole executable model |
| Assumptions | Known structure; generic position; identifiable neurons; chosen continuous inputs; finite precision; access to intermediate blocks |
| Evidence | Theorem under stated assumptions; query count; wall-clock time; sampled fidelity; parameter error; certified equivalence |

## Catalog Conventions

**¹ Year** is the archive/report year; venue year is shown separately. Revised titles and cross-listed ePrint/arXiv versions count once. Linked PDFs are archive copies, not necessarily publisher-final layouts. Versions, page counts, byte sizes and SHA-256 hashes of the reviewed PDFs are in the JSON catalog. Fingerprints identify those exact copies, including retained historical PDFs; verifying an alias or its revision date does not verify that archive’s PDF bytes. Alias links in a row do not add works.

**² Code** means an author/paper-linked repository unless labeled otherwise. `404` means unavailable at checking time, not proof of deletion; anonymous `410` means the service reports expiration. Supplementary code, author forks and reading resources are distinguished from complete attack implementations. `Not located` means no usable author-linked URL was found, not that no code exists. Accessibility checks are **not** execution or reproduction of results.

{{CATALOG}}

## Research Project Watch

- [CryptExtractNN](https://ai-lab-y.github.io/CryptExtractNN/): AI-Lab-Y’s research project on neural-network model confidentiality across Transformer, FCN and CNN architectures. Tracked as a source of research announcements, not counted as a paper. Individual works are listed separately after source verification and deduplication.

## Contributing and Maintenance

Reserve the inline bilingual Mermaid diagrams for representative milestones that change the evidence in a research track; update their source index together, not for routine catalog or link edits. For substantive research changes, refresh the top summary in both languages and prepend a timeline entry stating what the evidence adds, the interface, the recovery target, and the limits. Log archive aliases, evidence upgrades, and citation corrections with their original entry or source audit, not as new research breakthroughs. Name the specific advance in the commit subject; add evidence and limits in the body when useful.

Edit [data/papers.json](data/papers.json), including official title/authors, source, venue/status, oracle, scope limits, code provenance and PDF version fingerprint. Edit the [English template](docs/readme_en.template.md) or [Chinese template](docs/readme_zh.template.md) for prose, then run:

```console
python scripts/render_catalog.py
python scripts/render_catalog.py --check
python scripts/validate_catalog.py
python scripts/render_comparisons.py
python scripts/validate_comparisons.py --strict
python scripts/test_collection.py
```

Keep preprints and course reports visibly labeled. Prefer primary sources and author-linked code; do not vendor third-party implementations or copyrighted PDFs into this repository. A local `ref` corpus can use the filenames, official PDF URLs and hashes in the catalog. No code release is implied by a paper's promise to publish it.

## Disclaimer

For academic research and defensive analysis on authorized models and systems. Listing a paper does not independently validate its claims or endorse an attack against a third-party service.
