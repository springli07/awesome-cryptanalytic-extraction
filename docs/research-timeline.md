# Research timeline sources / 研究时间线来源

[中文版 README](../README_zh-CN.md) · [English README](../README.md)

图为截至 2026-12-14 的代表性研究节点，不是逐篇文献列表，也不作优先权认定。横轴按研究年代分段，非等比例；日期主要采用首次公开归档年份，不是本仓库更新时间。空白区段表示未选节点，不代表无相关研究。侧信道是独立的访问条件。

Selected milestones as of 2026-12-14. Year bands are not to scale. Dates generally use first public archive years, not catalog check dates; the diagram does not claim priority or exhaustive coverage. Side-channel access is a separate setting.

## 前史与基础 / Foundations

- **2016–2019 · 2016 · 预测 API 模型窃取**。2019 · 高保真模仿、ReLU 反演。[Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943) · [High Accuracy and High Fidelity Extraction of Neural Networks](https://arxiv.org/abs/1909.01838) · [Reverse-Engineering Deep ReLU Networks](https://arxiv.org/abs/1910.00744)
- **2020–2023 · 2020 · 密码分析视角确立**。从数值输出评估参数泄露。[Cryptanalytic Extraction of Neural Network Models](https://arxiv.org/abs/2003.04884)

## MLP / FCNN / MLP / FCNN

- **2020–2023 · 2020 · ReLU：数值输出恢复**。2023 · 条件多项式时间结果。[Cryptanalytic Extraction of Neural Network Models](https://arxiv.org/abs/2003.04884) · [Polynomial Time Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2023/1526)
- **2024–2025 · 2024 · 仅标签结果**。2025 · 部分层与跨层可辨识性。[Hard-Label Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2024/1403) · [Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Hard-Label Setting (Extended Version)](https://eprint.iacr.org/2024/1580) · [Extracting Some Layers of Deep Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2025/1118) · [Is the Hard-Label Cryptanalytic Model Extraction Really Polynomial?](https://eprint.iacr.org/2025/1868)
- **2026 · 深层端到端、未知结构研究**。结构先验与精度仍限制结论。[Navigating the Deep: End-to-End Extraction on Deep Neural Networks](https://eprint.iacr.org/2026/296) · [Cryptanalytic Extraction of Neural Networks Without Known Architecture Assumption](https://arxiv.org/abs/2609.14379) · [End-to-End Hard-Label Cryptanalytic Model Extraction Using Efficient Sign Recovery](https://arxiv.org/abs/2609.21941)

## CNN / CNN

- **2026 · 卷积与池化**。区分数值输出下的最大池化、硬标签最大池化的签名阶段，以及已知 ReLU CNN 平均池化上的端到端硬标签结果；另有未知结构研究。[Cryptanalytic Extraction of Convolutional Neural Networks](https://eprint.iacr.org/2026/139) · [Algebraic Attack on Convolutional Neural Networks with Max Pooling](https://eprint.iacr.org/2026/241) · [Algebraic Cryptanalytic Extraction on Hard-Label Neural Networks](https://eprint.iacr.org/2026/1164) · [End-to-End Polynomial-Time Cryptanalytic Extraction of Convolutional Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/902) · [Extracting CNNs in the Unknown-Architecture and Feedback-Agnostic Setting](https://arxiv.org/abs/2609.27427)

## RNN / RNN

- **2026 · 共享权重的循环结构**。tanh：条件精确结果；小网数值验证。[Beyond Feedforward Networks: Cryptanalytic Extraction of RNNs](https://eprint.iacr.org/2026/168) · [Conditional Parameter Recovery of tanh Recurrent Networks from Fixed-Length Scalar Queries](https://eprint.iacr.org/2026/3340)

## GNN / GNN

- **2026 · 消息传递 GNN 的硬标签研究**。结果限于论文规定的模型和条件。[Polynomial-Time Cryptanalytic Extraction of Graph Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/719)

## Transformer / LLM / Transformer / LLM

- **2024–2025 · 2024 · 输出投影部分恢复**。不是整个语言模型。[Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) · [Logits of API-Protected LLMs Leak Proprietary Information](https://arxiv.org/abs/2403.09539)
- **2026 · 注意力 / FFN → 完整合成块**。→ GPT-2 等价表示、Pythia 近似主干。[Cryptanalytic Extraction of Multi-Head Softmax Attention Models](https://eprint.iacr.org/2026/1678) · [Cryptanalytic Extraction of Isolated Bias-Free GLU Feed-Forward Blocks by Antipodal Separation](https://arxiv.org/abs/2608.06631) · [Cryptanalytic Extraction of a Single Full Transformer Block under Finite Precision](https://eprint.iacr.org/2026/3107) · [Cryptanalytic Extraction of Multilayer Transformers](https://eprint.iacr.org/2026/3082) · [Full-parameter Extraction of GPT-2](https://arxiv.org/abs/2612.10948v1) · [Parameter Recovery of Parallel-Residual Transformers under Finite Precision: Attack on Pythia-14M](https://arxiv.org/abs/2612.13092v1)

## 激活与 MoE / Activations and MoE

- **2024–2025 · 2025 · PReLU**。把问题扩展到非标准 ReLU。[Delving into Cryptanalytic Extraction of PReLU Neural Networks](https://eprint.iacr.org/2025/1970)
- **2026 · 多段线性、GeLU；浅层 MoE**。局部 / 近似 / 条件结果分别看。[A Unified Framework for Hard-Label Cryptanalytic Extraction of Piecewise-Linear Neural Networks](https://eprint.iacr.org/2026/3206) · [End-to-End Hard-Label Cryptanalytic Extraction of GeLU Networks and Others](https://eprint.iacr.org/2026/3167) · [Cryptanalytic Extraction of Mixture-of-Experts Neural Networks](https://eprint.iacr.org/2026/3260)

## 数值与系统 / Precision and systems

- **2024–2025 · 2024 · 侧信道辅助研究（旁支）**。物理泄漏 ≠ 纯黑盒硬标签。[A Divide-and-Conquer Strategy for Hard-Label Extraction of Deep Neural Networks via Side-Channel Attacks](https://eprint.iacr.org/2024/1870)
- **2026 · 有限精度误差、量化 ReLU**。定点隐私推理：明文模拟，不是实机。[Finite-Precision Error Analysis of Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/1943) · [Cryptanalytic Extraction of Deeper Quantized Neural Networks Beyond float64](https://arxiv.org/abs/2612.07540v1) · [End-to-End Cryptanalytic Extraction of Privacy-Preserving Neural Networks](https://eprint.iacr.org/2026/3275)

## 防御与评估 / Defense and evaluation

- **2024–2025 · 2025 · Train to Defend**。训练阶段防护的早期研究。[Train to Defend: First Defense Against Cryptanalytic Neural Network Parameter Extraction Attacks](https://arxiv.org/abs/2509.16546)
- **2026 · 无需重训的掩码防御**。适应性评估；仍需同时测任务效用。[Normal-Jet Masking: A Retraining-Free Defense Against Cryptanalytic Extraction of Neural Networks](https://eprint.iacr.org/2026/2722) · [Breaking TraintoDefend via Adaptive Neuron Clustering in Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/2778) · [Output Rounding Is Not a Free Defense Against Cryptanalytic Neural Network Extraction](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf)

## 阅读边界 / How to read the results

- Transformer 行把输出投影、隔离模块、合成整块、预训练主干分别列出。GPT-2 的等价表示和 Pythia 的近似主干结果依赖普通文本 API 不提供的访问条件。
- [FCS 正式期刊页面](https://journal.hep.com.cn/fcs/EN/10.1007/s11704-026-61331-0)的硬标签端到端结果限定在已知结构的 ReLU CNN 与平均池化；不能用这一结果为最大池化端到端作证。
- CNN 与 GNN 的硬标签结论适用于论文给定的模型和假设；不能把签名恢复与全参数恢复混为一谈。RNN 的时间展开也不是独立增加网络深度。
- 图中的论文结果均为作者报告；本仓库不声称独立复现。日常收录和版本核验请看 README 的倒序文字记录。
