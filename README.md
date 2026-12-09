<p align="center">
  <img src="assets/taxonomy.png" alt="Neural-network and block-cipher structural analogy" width="100%">
</p>

# Awesome Cryptanalytic Extraction

A curated bibliography of **cryptanalytic neural-network extraction**, structural and parameter recovery, reproducibility code, limitations, and defenses.

[中文版](README_zh-CN.md) · [September progress](docs/progress-2026-09.md) · [October progress](docs/progress-2026-10.md) · [November progress](docs/progress-2026-11.md) · [Search audit](docs/search-audit-2026-11-11.md) · [BibTeX](bib/cryptanalytic_extraction.bib) · [Machine-readable catalog](data/papers.json) · [Stage comparisons](docs/comparison_en.md) · [Original code collection](code/README.md)

**Updated 2026-12-09 · 67 unique works · 13 categories.** Includes preprints, selected adjacent theory, two surveys, and one explicitly labeled course report. This is a broad, source-checked collection, not a claim of exhaustive coverage of all model stealing.

## Recent Developments

**Source status:** ePrint 2026/1025 was withdrawn on September 19 and ePrint 2026/2127 on October 1. Both are retained as historical records. The comparison covers all 67 records and separates stage costs, oracle assumptions and experimental scope.

- **December 8 monitoring:** moved two previously linked preprints into the reviewed catalog: [GELU hard-label end-to-end extraction](https://eprint.iacr.org/2026/3167) and [conditional ReLU signature recovery](https://eprint.iacr.org/2026/3171). The latter uses raw outputs and assumes exact prefixes. [Source audit](docs/search-audit-2026-12-08.md).

- **December 7 monitoring:** added work on [quantized FC ReLU](https://arxiv.org/abs/2612.07540v1), [Gemma-style partial readout recovery](https://arxiv.org/abs/2612.04026v1) and [SPEAR](https://eprint.iacr.org/2026/3110); reconciled a revised title without counting the same Transformer-block paper twice. [Coverage and evidence](docs/search-audit-2026-12-07.md).

- **December 2 update:** added two Transformer preprints. [Multilayer Transformers](https://eprint.iacr.org/2026/3082) studies equivalent recovery of small synthetic decoders from high-precision final residual vectors. [Single Full Transformer Block](https://eprint.iacr.org/2026/3107) studies one complete synthetic block across four native precisions. [arXiv:2611.39341](https://arxiv.org/abs/2611.39341) is an alias of the single-block paper. [Results, assumptions and PDF snapshots](docs/comparisons/architecture.zh.md#14-eprint-2026-3082).

- **November 11 monitoring:** added [Normal-Jet Masking](https://eprint.iacr.org/2026/2722), a retraining-free defense targeting shared evidence acquisition; [Distill and Conquer](https://eprint.iacr.org/2026/2723), which extracts validated local hard-label rules rather than victim parameters; and [SimBreak](https://eprint.iacr.org/2026/2778), an adaptive TraintoDefend evaluation that restores first-layer signature recovery on six protected MNIST FCNs. None is an unrestricted full-network extraction result. Raw PDF fingerprints for the three records remain explicitly pending because the binary files were not obtainable in this run. [Search audit](docs/search-audit-2026-11-11.md).

- **October 28 monitoring follow-up:** added the missed August/September [Curvature Cryptanalysis](https://arxiv.org/abs/2608.28843) preprint: approximate GELU/SiLU FFN directions from a direct branch oracle, followed by fitted replacement with the rest of the victim classifier retained. This is not full Transformer extraction. Existing [ePrint 2024/1580](https://eprint.iacr.org/2024/1580) gained its [Journal of Cryptology publication](https://doi.org/10.1007/s00145-026-09586-5), not another paper. Corrected the existing RNN title to *Beyond Feedforward Networks: Cryptanalytic Extraction of RNNs*. [Search coverage, identity decisions and limitations](docs/search-audit-2026-10-28-followup.md).

- **October 28 reconciliation:** added [Beyond Scalar Probes](https://arxiv.org/abs/2609.35487) for vector-output signature estimation and [Extraction meets Distillation](https://arxiv.org/abs/2610.33671) for assisted partial recovery plus reconstruction. The latter uses privileged internal information; neither establishes a new complete black-box parameter attack. Added ePrint aliases [2097](https://eprint.iacr.org/2026/2097), [2095](https://eprint.iacr.org/2026/2095), and [2061](https://eprint.iacr.org/2026/2061) to existing records, and clarified the unknown-architecture MLP v2. [Primary-source audit](docs/search-audit-2026-10-28.md).

- **September 30 update:** added three preprints on [limited architecture knowledge (withdrawn October 1)](https://eprint.iacr.org/2026/2127), [end-to-end hard-label extraction](https://arxiv.org/abs/2609.21941), and [unknown-architecture CNNs](https://arxiv.org/abs/2609.27427). Existing arXiv:2609.14379 is retained once; ePrint 2026/2161 is an alias, not another work. [Source audit and limitations](docs/update-2026-09-30.md).

- **September 18 update:** added [Normal Alignment](https://arxiv.org/abs/2609.18751) for hard-label sign recovery and refreshed [ePrint 2026/848](https://eprint.iacr.org/2026/848), now titled *Cryptanalytic Extraction of Neural Networks for Privacy-Preserving Machine Learning*. This is one new work plus one major revision. [Results, code status and limits](docs/update-2026-09-18.md).

- **Unknown architecture:** [guess-and-determine extraction](https://arxiv.org/abs/2609.14379) and the historical [limited-knowledge proposal (withdrawn)](https://eprint.iacr.org/2026/2127) address ReLU fully connected networks under different priors. [CNN spatial geometry](https://arxiv.org/abs/2609.27427) extends architecture recovery to studied convolution/pooling networks, inheriting the parameter attack’s assumptions. These results do not establish arbitrary mixed-network or Transformer recovery.
- **Numerical feasibility:** [Finite-Precision Error Analysis](https://eprint.iacr.org/2026/1943) studies numerical error in cryptanalytic primitives. [Output Rounding](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf) evaluates an adapted attack on rounded outputs. Neither supports a universal precision threshold for all networks.
- **Beyond ReLU MLPs:** the catalog now covers [softmax attention](https://eprint.iacr.org/2026/1678), [multi-head query learning](https://arxiv.org/abs/2608.03294), [isolated GLU blocks](https://arxiv.org/abs/2608.06631), RNNs, GNNs, CNN pooling and smooth activations. Block-level recovery is not full-LLM extraction.
- **Hard-label progress and limits:** [algebraic signatures](https://eprint.iacr.org/2026/1164) include max-pooling CNN experiments, while [cross-layer extraction and polynomiality analysis](https://eprint.iacr.org/2025/1868) expose important persistent/dead-neuron caveats. Signature recovery, sign recovery and end-to-end executable recovery remain different outcomes.

## Official record and abstract verified; full text not reviewed

- [A Unified Framework for Hard-Label Cryptanalytic Extraction of Piecewise-Linear Neural Networks](https://eprint.iacr.org/2026/3206), Xiaokang Qi, Longxiang Wei, Qun Liu, Sunan Wang, Chengzhi Jia, and Meiqin Wang. IACR ePrint 2026/3206. The abstract reports end-to-end hard-label results on networks with several piecewise-linear activations. The canonical PDF was unavailable at this check; the entry is outside the reviewed paper count.

## Scope and Reading Guide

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

## Paper Catalog

### Foundations (3)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2019 | [Reverse-Engineering Deep ReLU Networks](https://arxiv.org/abs/1910.00744) · [PDF](https://arxiv.org/pdf/1910.00744) | ICML 2020 | Real-valued queries<br>Deep ReLU | Boundary geometry recovers structure and parameters up to network symmetries under assumptions. | Not located |
| 2019 | [High Accuracy and High Fidelity Extraction of Neural Networks](https://arxiv.org/abs/1909.01838) · [PDF](https://arxiv.org/pdf/1909.01838) | USENIX Security 2020 | Raw outputs / prediction queries<br>Shallow and deep NN | Separates accuracy from fidelity; functional-equivalent shallow recovery and hybrid attacks. | Not located |
| 2016 | [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943) · [PDF](https://arxiv.org/pdf/1609.02943) | USENIX Security 2016 | Prediction scores / labels<br>Classical ML / shallow NN | Equation-solving and early API extraction; not general deep exact recovery. | [Official](https://github.com/ftramer/Steal-ML) |

### Raw-Output ReLU Extraction (9)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Separating Target from Deeper Critical Points in Signature Recovery of ReLU Networks](https://eprint.iacr.org/2026/3171) · [PDF](https://opencryptology.org/2026/3171.pdf) | Preprint | Complete raw numerical outputs<br>Six MNIST ReLU FCNs | Reports improved layer-wise signature recovery assuming all earlier layers were already recovered exactly. It does not establish full-network extraction. | Anonymous attachment |
| 2026 | [Navigating the Deep: End-to-End Extraction on Deep Neural Networks](https://eprint.iacr.org/2026/296) · [PDF](https://eprint.iacr.org/2026/296.pdf) | EUROCRYPT 2026 | Raw outputs<br>Deep ReLU MLP | End-to-end extraction with techniques for deeper-layer recovery. | [Official](https://github.com/PsyduckLiu/End-to-End-Deep-Neural-Network-Extraction) |
| 2026 | [Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Limited Architecture Knowledge Setting](https://eprint.iacr.org/2026/2127) · [PDF](https://eprint.iacr.org/2026/2127.pdf) | Withdrawn preprint; 2026-10-01 | Raw logits; limited architecture knowledge<br>ReLU MLP; approximate total neuron count assumed | Withdrawn October 1, 2026; retained historically. Omission detection/backtracking used raw logits and approximate total neuron scale; overall runtime/query costs were not reported. | [Paper-linked placeholder repository](https://github.com/CryptoAiLi/DNNExtractionLAK) |
| 2026 | [Geometric Critical Point Screening: Clustering-Free Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2026/1025) · [PDF](https://eprint.iacr.org/2026/1025.pdf) | Withdrawn preprint; 2026-09-19 | Raw outputs<br>ReLU networks | Historical geometric screening of early-layer signatures; withdrawn September 19, 2026. Retained for the historical record, not a current unretracted result. | [Official](https://github.com/1983321048/Geometric-Critical-Point-Screening) |
| 2026 | [Beyond Scalar Probes: Exploiting Vector-Valued Outputs in ReLU Networks For Signature Extraction](https://arxiv.org/abs/2609.35487) · [PDF](https://arxiv.org/pdf/2609.35487v1) | Preprint | Raw vector-valued outputs; signature-estimation stage<br>ReLU networks; experiments on one hidden layer, input 784, widths 8/32 | Rank-one Jacobian differences expose row and column signatures; SVD pooling improves float32 estimates. Experiments isolate signature/normalized-bias estimation after critical-point acquisition; no sign resolution, backward extraction or complete model attack. | [Anonymous attachment](https://anonymous.4open.science/r/relu-signature-leakage-BE51/README.md) |
| 2026 | [Cryptanalytic Extraction of Neural Networks Without Known Architecture Assumption](https://arxiv.org/abs/2609.14379) · [PDF](https://arxiv.org/pdf/2609.14379v2) · [Alias 1](https://eprint.iacr.org/2026/2095) | Preprint | Raw outputs; architecture unknown<br>ReLU fully connected networks | v2: zero-suffix signature and equality-pattern sign routes infer hidden widths; fixed output coefficients and a global linear relation handle the second-to-last layer. Raw-output ReLU MLP experiments include dagger-marked true-sign-assisted rows; not general CNN/Transformer recovery. | Not located |
| 2024 | [Beyond Slow Signs in High-fidelity Model Extraction](https://arxiv.org/abs/2406.10011) · [PDF](https://arxiv.org/pdf/2406.10011) | NeurIPS 2024 | Raw outputs<br>ReLU MLP | Practical sign-recovery improvements; distinguish runtime from query count. | [Official](https://github.com/hannafoe/cryptanalytical-extraction) |
| 2023 | [Polynomial Time Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2023/1526) · [PDF](https://eprint.iacr.org/2023/1526.pdf) · [Alias 1](https://arxiv.org/abs/2310.08708) | EUROCRYPT 2024 | Raw outputs<br>ReLU MLP | Polynomial-time sign recovery improves the original cryptanalytic pipeline. | [Official](https://github.com/Crypto-TII/deti) |
| 2020 | [Cryptanalytic Extraction of Neural Network Models](https://arxiv.org/abs/2003.04884) · [PDF](https://arxiv.org/pdf/2003.04884) · [Alias 1](https://eprint.iacr.org/2020/107) | CRYPTO 2020 | Raw outputs<br>ReLU MLP | Differential critical-point extraction; signatures, signs and final parameter recovery. | [Official](https://github.com/google-research/cryptanalytic-model-extraction) |

### Hard-Label Extraction (8)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Distill and Conquer: Cryptanalytic Extraction of Local Rules in the Hard-Label Setting](https://eprint.iacr.org/2026/2723) · [PDF](https://eprint.iacr.org/2026/2723.pdf) | Preprint | Top-1 label only; student-assisted local-rule extraction<br>Victim architecture need not be identified; evaluated on a digits MLP and pooling CNNs | Distill–Probe–Extract uses verified boundary events and student gradients to propose and validate local class-pair rules. After student preparation, the digits-MLP median online cost drops from 246 to 118 victim queries per attempt; full Fashion-MNIST sessions yield 2.03–2.23× Direct's accepted-rule count at 320,000-call caps. The recovered object is a validated local decision rule, not the victim weights, architecture or a globally equivalent network. | Not located |
| 2026 | [Algebraic Cryptanalytic Extraction on Hard-Label Neural Networks](https://eprint.iacr.org/2026/1164) · [PDF](https://eprint.iacr.org/2026/1164.pdf) · [Alias 1](https://arxiv.org/abs/2608.05736) | Preprint | Top-1 label only<br>FCNN / max-pooling CNN | NRC/ASV accelerates offline clustering with conditional average and worst-case bounds; experiments recover signatures including CNN kernels, not all signs/biases/output layers. | Announced; placeholder URL |
| 2026 | [End-to-End Hard-Label Cryptanalytic Model Extraction Using Efficient Sign Recovery](https://arxiv.org/abs/2609.21941) · [PDF](https://arxiv.org/pdf/2609.21941v1) · [Alias 1](https://eprint.iacr.org/2026/2097) | Preprint | Top-1 label only; known architecture<br>Trained ReLU MLP; width 16, four/six hidden layers | Cosine/projection sign recovery reuses intersection spaces; no dedicated queries applies to that stage. End-to-end sampled label agreement excludes dead/almost-dead neurons and does not certify exact equivalence. | Not located |
| 2026 | [Normal Alignment: Improved Cryptanalytic Sign Recovery on Hard-Label Networks](https://arxiv.org/abs/2609.18751) · [PDF](https://arxiv.org/pdf/2609.18751v1) · [Alias 1](https://eprint.iacr.org/2026/2061) | Preprint | Top-1 label only; sign-recovery stage<br>Deep ReLU MLP | Normal-signature alignment plus eSOE recovers 512/512 and 320/320 signs in the reported models; sign recovery, not a demonstrated complete end-to-end attack. | Announced; placeholder URL |
| 2025 | [Is the Hard-Label Cryptanalytic Model Extraction Really Polynomial?](https://eprint.iacr.org/2025/1868) · [PDF](https://eprint.iacr.org/2025/1868.pdf) · [Alias 1](https://arxiv.org/abs/2510.06692) | CRYPTO 2026 | Top-1 label only<br>ReLU MLP | Persistent/dead neurons challenge polynomiality claims; cross-layer extraction addresses limitations. | [Paper-linked; 404](https://github.com/ECSIS-lab/hard-label-cross-layer-extraction) |
| 2025 | [Extracting Some Layers of Deep Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2025/1118) · [PDF](https://eprint.iacr.org/2025/1118.pdf) | LATINCRYPT 2025 | Top-1 label only<br>ReLU MLP | Partial/output-layer recovery under structural conditions, not unrestricted end-to-end extraction. | [Official](https://github.com/deividafonso281/hard-label-contract-output) |
| 2024 | [Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Hard-Label Setting (Extended Version)](https://eprint.iacr.org/2024/1580) · [PDF](https://eprint.iacr.org/2024/1580.pdf) · [Alias 1](https://arxiv.org/abs/2410.05750) · [Alias 2](https://doi.org/10.1007/s00145-026-09586-5) | Journal of Cryptology 39, article 32 (2026); EUROCRYPT 2025 extended version | Top-1 label only<br>Deep ReLU MLP | Dual-point signatures/signs; extended version includes a small random-model black-box end-to-end demonstration, distinct from white-box-assisted CIFAR experiments. | [Official](https://github.com/Jchavezsaab/hard-label-dnn-extraction) |
| 2024 | [Hard-Label Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2024/1403) · [PDF](https://eprint.iacr.org/2024/1403.pdf) · [Alias 1](https://arxiv.org/abs/2409.11646) | ASIACRYPT 2024 | Top-1 label only<br>ReLU MLP | Label-only cryptanalytic extraction from decision-boundary geometry. | [Official](https://github.com/AI-Lab-Y/NN_cryptanalytic_extraction) |

### CNN and Pooling (6)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [End-to-End Polynomial-Time Cryptanalytic Extraction of Convolutional Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/902) · [PDF](https://eprint.iacr.org/2026/902.pdf) · [Alias 1](https://doi.org/10.1007/s11704-026-61331-0) | Frontiers of Computer Science (accepted manuscript online, 2026-11-20) | Top-1 label only<br>Average-pooling CNN; known architecture | End-to-end pipeline; retained-candidate and structural assumptions remain material. | [Anonymous attachment](https://anonymous.4open.science/r/cnn_hard_label_extraction-83F4) |
| 2026 | [Model Extraction of Convolutional Neural Networks with Max-Pooling](https://eprint.iacr.org/2026/464) · [PDF](https://eprint.iacr.org/2026/464.pdf) | ToSC 2026 | Raw outputs<br>Max-pooling CNN | Pooling-aware extraction and receptive-field structure. | [Official](https://github.com/PsyduckLiu/Model-Extraction-of-CNNs-with-Max-Pooling) |
| 2026 | [SPEAR: End-to-End Exact Extraction of Deep Convolutional Neural Networks Assisted by Distillation](https://eprint.iacr.org/2026/3110) · [PDF](https://eprint.iacr.org/2026/3110.pdf) | Preprint | Raw target logits, not hard labels<br>ReLU CNNs with up to eight convolutional layers | Distillation-assisted end-to-end CNN extraction reports high numerical parameter agreement; six-layer speedup shrinks when distillation queries are counted. | Not located |
| 2026 | [Algebraic Attack on Convolutional Neural Networks with Max Pooling](https://eprint.iacr.org/2026/241) · [PDF](https://eprint.iacr.org/2026/241.pdf) · [Alias 1](https://arxiv.org/abs/2608.08030) | CRYPTO 2026 | Raw outputs<br>Max-pooling CNN | Algebraic extraction handles pooling switches; raw-output results do not automatically transfer to label-only access. | [Paper-linked; 404](https://github.com/czr-eric/Algebraic-Attack-on-CNN) |
| 2026 | [Cryptanalytic Extraction of Convolutional Neural Networks](https://eprint.iacr.org/2026/139) · [PDF](https://eprint.iacr.org/2026/139.pdf) | ACISP 2026 | Top-1 label only<br>Average-pooling CNN | Uses convolutional structure for kernel recovery. | [Expired; 410](https://anonymous.4open.science/r/cnn-extraction-93C4) |
| 2026 | [Extracting CNNs in the Unknown-Architecture and Feedback-Agnostic Setting](https://arxiv.org/abs/2609.27427) · [PDF](https://arxiv.org/pdf/2609.27427v1) · [Alias 1](https://eprint.iacr.org/2026/2161) | Preprint | Raw outputs / top-1 labels; architecture unknown<br>Max-/average-pooling CNN | Spatial geometry of recovered vectors reveals convolution/pooling structure; inherits upstream parameter-recovery assumptions. Two-convolution end-to-end and three-convolution layer-wise results do not establish arbitrary CNN hard-label recovery. | Not located |

### Activation Extensions (5)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [End-to-End Hard-Label Cryptanalytic Extraction of GeLU Networks and Others](https://eprint.iacr.org/2026/3167) · [PDF](https://opencryptology.org/2026/3167.pdf) | Preprint | Hard labels only<br>MNIST GELU FCN with four hidden layers | Authors report end-to-end recovery on one small GELU classifier; 5,000/5,000 sampled labels agree. Output-layer equivalence and numerical error remain. | Not located |
| 2026 | [Cryptanalytic Extraction of Deep Neural Networks with Non-Linear Activations](https://eprint.iacr.org/2026/253) · [PDF](https://eprint.iacr.org/2026/253.pdf) | CRYPTO 2026 | Raw outputs<br>Smooth/non-linear activations | Higher-order/near-linear geometry enables recovery for studied non-linear activations; not every smooth function. | [Official](https://github.com/mstealercryptocrypto-ops/mod_stealer26) |
| 2026 | [Cryptanalytic Extraction of Neural Networks with Various Activation Functions](https://eprint.iacr.org/2026/178) · [PDF](https://eprint.iacr.org/2026/178.pdf) | ToSC 2026 | Raw outputs / hard labels (variant-dependent)<br>PReLU / LeakyReLU / HardTanh / Step | Extends extraction to several activation families; oracle assumptions differ by variant. | [Official](https://github.com/qixiaokang1-stack/cryptanalytic-model-various-functions) |
| 2026 | [Breaking Slope and Structure Restrictions: Broadening Hard-Label Cryptanalytic Extraction of PReLU Neural Networks](https://eprint.iacr.org/2026/1066) · [PDF](https://eprint.iacr.org/2026/1066.pdf) | Preprint | Top-1 label only<br>PReLU | Broadens allowable slopes and architectures for hard-label extraction. | Not located |
| 2025 | [Delving into Cryptanalytic Extraction of PReLU Neural Networks](https://eprint.iacr.org/2025/1970) · [PDF](https://eprint.iacr.org/2025/1970.pdf) · [Alias 1](https://arxiv.org/abs/2509.16620) | ASIACRYPT 2025 | Raw outputs / top-m probabilities<br>PReLU | Recovers PReLU parameters under stated conditions; not a label-only result. | [Official](https://github.com/AI-Lab-Y/Extracting_PReLU_NN) |

### RNN and GNN (2)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Polynomial-Time Cryptanalytic Extraction of Graph Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/719) · [PDF](https://eprint.iacr.org/2026/719.pdf) | Preprint | Top-1 label only<br>Message-passing GNN | Graph/message-passing structure supports extraction under the stated model. | [Official](https://github.com/springli07/GNN_MP_CEA) |
| 2026 | [Beyond Feedforward Networks: Cryptanalytic Extraction of RNNs](https://eprint.iacr.org/2026/168) · [PDF](https://eprint.iacr.org/2026/168.pdf) | Preprint | Raw outputs / top-1 labels<br>RNN | Exploits recurrence; long unrollings share weights and are not independent deep layers. | Not located |

### Attention and GLU Blocks (8)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Cryptanalytic Extraction of a Single Full Transformer Block under Finite Precision](https://eprint.iacr.org/2026/3107) · [PDF](https://arxiv.org/pdf/2611.39341v2) · [Alias 1](https://arxiv.org/abs/2611.39341) | Preprint | Chosen continuous token sequences; last-token complete-block output vector<br>Known single dual pre-RMSNorm residual block with multi-head attention and either biased ReLU or bias-free SwiGLU FFN | Numerical recovery of effective attention and FFN parameters in one complete synthetic block. Evaluated in FP64, FP32, FP16 and BF16 using a direct block interface and a model without positional encoding. | Not located |
| 2026 | [Cryptanalytic Extraction of Multilayer Transformers](https://eprint.iacr.org/2026/3082) · [PDF](https://opencryptology.org/2026/3082.pdf) | Preprint | Chosen continuous post-embedding inputs; high-precision final residual vectors at all positions<br>Known bias-free multilayer pre-RMSNorm decoder, causal multi-head attention with known RoPE, and SwiGLU | Reconstructs an equivalent network from exact response coefficients under dimension and rank conditions. Reports aligned projection-weight recovery for small random-weight synthetic decoders with two to six layers. | Not located |
| 2026 | [Cryptanalytic Extraction of Multi-Head Softmax Attention Models](https://eprint.iacr.org/2026/1678) · [PDF](https://eprint.iacr.org/2026/1678.pdf) | Preprint | Raw outputs / chosen continuous inputs<br>Multi-head softmax attention | Recovers a canonical equivalent representation; Q/K/V factors have gauge ambiguity. | Not located |
| 2026 | [Extracting Parameters from Deep Transformers](https://arxiv.org/abs/2612.10685v1) · [PDF](https://arxiv.org/pdf/2612.10685v1) | Preprint (arXiv v1) | Chosen post-embedding inputs; final residual vectors<br>Randomly initialized causal Transformer stacks | Attention and feed-forward projections up to equivalence; binary64 experiments reach 24 layers at width 32 or 12 at width 128. Not an ordinary token-only interface. | Not located |
| 2026 | [Curvature Cryptanalysis of Smooth Transformer Feed-Forward Networks](https://arxiv.org/abs/2608.28843) · [PDF](https://arxiv.org/pdf/2608.28843v2) | Preprint | Chosen representation-space inputs; raw vector outputs of a post-LayerNorm FFN branch<br>Known two-layer GELU/SiLU FFN; evaluated in CIFAR-10 vision transformers | Shared finite-difference Hessians estimate first-layer directions up to sign/permutation. Subsequent fitting gives an approximate FFN replacement; classifier tests retain all other victim parameters. Not complete Transformer or exact-parameter extraction. | [Official](https://github.com/mhasan08/curvature-cryptanalysis) |
| 2026 | [Cryptanalytic Extraction of Isolated Bias-Free GLU Feed-Forward Blocks by Antipodal Separation](https://arxiv.org/abs/2608.06631) · [PDF](https://arxiv.org/pdf/2608.06631) | Preprint | Direct queries to an isolated block<br>Bias-free GLU FFN | Antipodal separation for isolated blocks; not extraction of a complete LLM through its token API. | Not located |
| 2026 | [Provably Learning Multi-Head Attention with Queries](https://arxiv.org/abs/2608.03294) · [PDF](https://arxiv.org/pdf/2608.03294) | Preprint | Chosen real-valued queries<br>Multi-head attention / restricted one-layer Transformer | Canonical head recovery; additional assumptions for the Transformer extension. | Not located |
| 2026 | [Provably Learning Attention with Queries](https://arxiv.org/abs/2601.16873) · [PDF](https://arxiv.org/pdf/2601.16873) | ICML 2026 | Chosen real-valued queries<br>Attention | Query-learning guarantees under attention-model assumptions. | Not located |

### Partial LLM and Output-Space Extraction (4)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Partial Parameter Recovery from Gemma-Style Architectures via Black-Box Queries: Identifiability and Limits](https://arxiv.org/abs/2612.04026v1) · [PDF](https://arxiv.org/pdf/2612.04026v1) | Preprint | Discrete text tokens and full-vocabulary scores for the real checkpoint<br>Nine Gemma-style prototypes and one open-weight pretrained Gemma 3 270M checkpoint | Recovers a vocabulary-readout subspace on one real checkpoint; deeper findings use prototypes or stronger controlled interfaces. BF16 can defeat blind width estimation despite substantial held-out subspace coverage. | Not located |
| 2026 | [Recovering LoRA Adapter Weights from Log-Probabilities](https://arxiv.org/abs/2612.00549v1) · [PDF](https://arxiv.org/pdf/2612.00549v1) | Preprint (arXiv v1) | Discrete token inputs and numerical next-token log-probabilities<br>Public base plus LoRA adapters; GPT-2 small and Llama-3.2-1B evaluated | Effective adapter updates for a known public base, not unique adapter factors or the whole network. BF16 experiments show markedly larger parameter errors. | Not located |
| 2024 | [Logits of API-Protected LLMs Leak Proprietary Information](https://arxiv.org/abs/2403.09539) · [PDF](https://arxiv.org/pdf/2403.09539) | COLM 2024 | Logprobs / restricted API<br>LLM output subspace | Softmax bottleneck reveals hidden dimension and output-space information, not full-network recovery. | Not located |
| 2024 | [Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) · [PDF](https://arxiv.org/pdf/2403.06634) | ICML 2024 | Restricted logprobs / logit-bias API<br>LLM output projection | Partial projection recovery up to symmetries, not all model weights; released code is supplementary. | [Official supplementary](https://github.com/dpaleka/stealing-part-lm-supplementary) |

### PPML and Stronger Side-Channel Oracles (6)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Cryptanalytic Extraction of Neural Networks for Privacy-Preserving Machine Learning](https://eprint.iacr.org/2026/848) · [PDF](https://eprint.iacr.org/2026/848.pdf) | Preprint | Finite-ring/fixed-point inference; variants include top-1 + probability<br>PPML neural inference | Revised Sep 17: multi-point projection aggregation for expansive networks and optimal sign probes; reports 30%-74% fewer sign-recovery queries than Neuron Wiggle on its benchmark, not a universal reduction or encryption break. | [Anonymous attachment](https://anonymous.4open.science/r/PPML_Model_Extraction_Attack) |
| 2026 | [Extraction meets Distillation - cryptanalytic techniques to recover parameters from a Deep Neural Network](https://arxiv.org/abs/2610.33671) · [PDF](https://arxiv.org/pdf/2610.33671v1) · [Alias 1](https://eprint.iacr.org/2026/2628) | Preprint | Labels plus privileged logits/gradients, hidden activations and victim parameters in evaluated pipeline<br>Known-architecture fully connected ReLU / Leaky ReLU networks | Combines assisted partial direction recovery with label-based reconstruction. Privileged prefixes, scaling/acceptance and sign walks remain; a complete reconstructed classifier and high sampled agreement do not establish label-only end-to-end or exact parameter extraction. | [Official](https://github.com/biprakode/Hard_Label_Work) |
| 2025 | [Activation Functions Considered Harmful: Recovering Neural Network Weights through Controlled Channels](https://arxiv.org/abs/2503.19142) · [PDF](https://arxiv.org/pdf/2503.19142) | Preprint | SGX controlled channels<br>DNN activation implementation | Activation-access leakage supports weight recovery; first-layer and deeper-layer outcomes differ. | [Official](https://github.com/heavyimage/afch_paper) |
| 2024 | [A Divide-and-Conquer Strategy for Hard-Label Extraction of Deep Neural Networks via Side-Channel Attacks](https://eprint.iacr.org/2024/1870) · [PDF](https://eprint.iacr.org/2024/1870.pdf) · [Alias 1](https://arxiv.org/abs/2411.10174) | TCHES 2026; revised title | Top-1 labels + side channel<br>Deep NN / non-FC components | Divide-and-conquer with physical leakage; stronger than black-box label access. | [Official](https://github.com/bcoqueret/Side_channel_cryptanalytic_extraction_of_DNN) |
| 2020 | [SNIFF: Reverse Engineering of Neural Networks with Fault Attacks](https://arxiv.org/abs/2002.11021) · [PDF](https://arxiv.org/pdf/2002.11021) | Preprint / IEEE Transactions on Reliability | Fault injection + outputs<br>Neural networks | Sign-bit fault attacks use a stronger attacker than ordinary API queries. | Not located |
| 2018 | [CSI Neural Network: Using Side-channels to Recover Your Artificial Neural Network Information](https://arxiv.org/abs/1810.09076) · [PDF](https://arxiv.org/pdf/1810.09076) | USENIX Security 2019; published title differs | Power / EM side channels<br>Embedded neural networks | Architecture/parameter leakage via physical observations; selected historical context. | Not located |

### Finite Precision and Feasibility (2)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Finite-Precision Error Analysis of Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/1943) · [PDF](https://eprint.iacr.org/2026/1943.pdf) | Preprint; ASIACRYPT 2026 acceptance author-listed | Finite-precision raw outputs<br>Cryptanalytic signature recovery | Quantifies numerical error in extraction primitives; neither universal impossibility nor a proven generic defense. | [Paper-linked; 404](https://github.com/CryptAnalystDesigner/Finite-Precision-Feasibility-of-Cryptanalytic-Model-Extraction) |
| 2026 | [Cryptanalytic Extraction of Deeper Quantized Neural Networks Beyond float64](https://arxiv.org/abs/2612.07540v1) · [PDF](https://arxiv.org/pdf/2612.07540v1) | Preprint | Scalar numerical outputs (not top-1 labels)<br>Small fully connected ReLU networks | End-to-end low-precision experiments use 4/8-bit weights with float32 activations and 4-bit weights with int16 activations. Deeper results explicitly restrict coverage; the eight-hidden-layer result is not full-domain recovery. | Not located |

### Defenses and Adaptive Evaluations (4)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2026 | [Output Rounding Is Not a Free Defense Against Cryptanalytic Neural Network Extraction](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf) · [PDF](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf) | MIT 6.5610 Spring 2026 course report | Rounded raw outputs<br>Small ReLU MLP | Step-spacing adapts to rounding; empirical small-model evidence, not a universal security threshold. | Supplement mentioned; URL not located |
| 2026 | [Breaking TraintoDefend via Adaptive Neuron Clustering in Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/2778) · [PDF](https://arxiv.org/pdf/2611.07370v1) · [Alias 1](https://arxiv.org/abs/2611.07370) | Preprint | Raw numerical outputs; known architecture; adaptive attack on TraintoDefend<br>Fully connected ReLU networks; protected first-layer signature recovery | SimBreak replaces the original signature-clustering rule with a common-scale direction-and-bias consistency test. Across six TraintoDefend-protected MNIST FCNs it raises first-layer signature recovery from 0% to 100%, with relative errors from 2^-24.04 to 2^-22.27. This bypasses the protected-layer signature-recovery barrier; it does not itself demonstrate complete end-to-end extraction of every defended network. | Not located |
| 2026 | [Normal-Jet Masking: A Retraining-Free Defense Against Cryptanalytic Extraction of Neural Networks](https://eprint.iacr.org/2026/2722) · [PDF](https://eprint.iacr.org/2026/2722.pdf) | Preprint | Defense against raw-output and hard-label cryptanalytic extraction<br>Piecewise-linear MLP/CNN; post-training wrapper | Retraining-free normal-direction masking targets the shared evidence-acquisition stage. Across seven MLPs it reduces raw-logit evidence F1 by 53.8–93.1%, raises query cost 1.4–9.3× and removes pure hard-label duals; CNN agreement stays at least 0.9993. These are attack-evidence results under the evaluated budgets, not a proof that every full parameter-recovery pipeline fails. | Not located |
| 2025 | [Train to Defend: First Defense Against Cryptanalytic Neural Network Parameter Extraction Attacks](https://arxiv.org/abs/2509.16546) · [PDF](https://arxiv.org/pdf/2509.16546) | NeurIPS 2025 | Defense against parameter extraction<br>ReLU MLP | Training-time neuron-similarity regularization; evaluate against adapted attacks. | [Official](https://github.com/anonymous-123-code/anonymouscode) |

### Related Identifiability and Learning Theory (8)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2025 | [Data Augmentation Techniques to Reverse-Engineer Neural Network Weights from Input-Output Queries](https://arxiv.org/abs/2511.20312) · [PDF](https://arxiv.org/pdf/2511.20312) | UniReps 2025 workshop | Input-output queries<br>Teacher-student parameter recovery | Data augmentation improves Expand-and-Cluster; linked code is the authors' extension fork. | [Author extension fork](https://github.com/alexl4123/expand-and-cluster) |
| 2024 | [Model Stealing for Any Low-Rank Language Model](https://arxiv.org/abs/2411.07536) · [PDF](https://arxiv.org/pdf/2411.07536) | Preprint | Conditional queries<br>Low-rank sequence distributions / HMM | Learns low-rank output distributions, not arbitrary Transformer weights. | Not located |
| 2024 | [Provably learning a multi-head attention layer](https://arxiv.org/abs/2402.04084) · [PDF](https://arxiv.org/pdf/2402.04084) | STOC 2025 | Random examples (not chosen queries)<br>Multi-head attention | Learning theory under nondegeneracy; not a practical full-model API extraction demonstration. | Not located |
| 2023 | [Reverse Engineering Deep ReLU Networks An Optimization-based Algorithm](https://arxiv.org/abs/2312.04675) · [PDF](https://arxiv.org/pdf/2312.04675) | Preprint | Input-output queries<br>Deep ReLU | Optimization-based reverse engineering; distinguish proposed guarantees from demonstrated scalability. | Not located |
| 2023 | [Expand-and-Cluster: Parameter Recovery of Neural Networks](https://arxiv.org/abs/2304.12794) · [PDF](https://arxiv.org/pdf/2304.12794) | ICML 2024 | Input-output samples<br>Neural networks | Overparameterized students plus clustering recover parameters; related to, but not the same as, differential extraction. | [Official](https://github.com/flavio-martinelli/expand-and-cluster) |
| 2022 | [Finite Sample Identification of Wide Shallow Neural Networks with Biases](https://arxiv.org/abs/2211.04589) · [PDF](https://arxiv.org/pdf/2211.04589) | Preprint | Finite input-output samples / queries<br>Wide shallow networks with biases | Identification of directions and biases under model and sampling conditions. | Not located |
| 2021 | [An Exact Poly-Time Membership-Queries Algorithm for Extraction a three-Layer ReLU Network](https://arxiv.org/abs/2105.09673) · [PDF](https://arxiv.org/pdf/2105.09673) | ICLR 2023 | Membership / real-valued queries<br>Three-layer ReLU | Exact polynomial-query recovery under depth/generic-position assumptions. | Not located |
| 2018 | [Model Reconstruction from Model Explanations](https://arxiv.org/abs/1807.05185) · [PDF](https://arxiv.org/pdf/1807.05185) | FAT* 2019 | Gradient/explanation oracle<br>Neural networks | Reconstruction with explanations uses a stronger oracle than ordinary predictions. | Not located |

### Surveys and Reading Resources (2)

| Year¹ | Paper and PDF | Venue / status | Oracle / architecture | Recovery target and limits | Code² |
|---|---|---|---|---|---|
| 2025 | [A Systematic Survey of Model Extraction Attacks and Defenses: State-of-the-Art and Perspectives](https://arxiv.org/abs/2508.15031) · [PDF](https://arxiv.org/pdf/2508.15031) | Preprint survey | Multiple<br>Multiple | Broad model-extraction survey; includes surrogate stealing outside this repository's core scope. | [Reading list, not attack code](https://github.com/kzhao5/ModelExtractionPapers) |
| 2025 | [A Survey on Model Extraction Attacks and Defenses for Large Language Models](https://arxiv.org/abs/2506.22521) · [PDF](https://arxiv.org/pdf/2506.22521) | Preprint survey | Multiple LLM APIs<br>LLM | Contextual survey of LLM extraction and defenses; not an exact-recovery attack. | [Reading list, not attack code](https://github.com/kzhao5/ModelExtractionPapers) |


## Open Questions After These Results

- **Unknown general architectures:** studied ReLU fully connected and convolution/pooling models now have architecture-recovery results. Mixed operators, residual paths, weak size priors and composition still require separate evidence.
- **Hard-label max-pooling:** no longer an empty category. Robust full-layer/sign/bias recovery, winner switches and event observability should be evaluated beyond small signature-recovery demonstrations.
- **Practical precision and cost:** relate numerical stability to query budgets, conditioning, rate limits, abstentions and probability truncation; do not equate real-arithmetic polynomiality with cheap extraction.
- **Identifiability:** report dead/persistent neurons, equivalent parameterizations and canonicalization explicitly. A failure to recover one parameterization is not automatically security.
- **Adaptive defenses:** evaluate training regularization and output modifications against adapted attacks, with utility loss and attack budget fixed. Small-model experiments do not establish universal security.
- **Composition:** recovering attention, output projections or isolated GLU blocks does not establish recovery of their composition through an ordinary token API.

## Research Project Watch

- [CryptExtractNN](https://ai-lab-y.github.io/CryptExtractNN/): AI-Lab-Y’s research project on neural-network model confidentiality across Transformer, FCN and CNN architectures. Tracked as a source of research announcements, not counted as a paper. Individual works are listed separately after source verification and deduplication.

## Contributing and Maintenance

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
