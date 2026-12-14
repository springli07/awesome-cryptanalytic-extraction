# Awesome Cryptanalytic Extraction

**神经网络密码分析提取**专题目录：结构与参数恢复、源码、可行性边界及防御。

[English](README.md)

## 全领域研究时间线

```mermaid
---
config:
  block:
    padding: 12
---
block-beta
  columns 4
  track("研究方向") old("2016–2023") mid("2024–2025") latest("2026")

  base("前史") base1("2016 · 预测 API 提取<br/>2019 · 保真与 ReLU 反演") space space
  mlp("MLP／FCNN") mlp1("2020 · 数值输出<br/>2023 · 条件多项式时间") mlp2("2024 · 硬标签<br/>2025 · 部分层与可辨识性") mlp3("端到端与未知结构<br/>仍受结构假设、精度限制")
  cnn("CNN") space space cnn3("最大池化：数值输出／签名证据<br/>平均池化：特定 CNN 硬标签端到端")
  rnn("RNN") space space rnn3("循环权重共享<br/>tanh 条件恢复与小网验证")
  gnn("GNN") space space gnn3("消息传递 GNN<br/>已知模型条件下的硬标签结果")
  trans("Transformer／LLM") space trans2("2024 · 部分输出投影") trans3("注意力、FFN、合成整块<br/>GPT-2 等价参数；Pythia 近似主干")
  act("激活函数与 MoE") space act2("2025 · PReLU") act3("分段线性、GeLU<br/>浅层 MoE 实验")
  num("数值与隐私") space num2("2024 · 侧信道辅助") num3("量化 ReLU、定点推理<br/>MPC 算术模拟，非实机")
  def("防御") space def2("2025 · Train to Defend") def3("无需重训掩码<br/>适应性评估与效用")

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

横读年代，竖读不同研究分支。连线指示阅读顺序，不代表后续工作继承同样的访问条件；空白表示未选节点。详见[逐节点论文来源](docs/research-timeline.md)。

## 最新研究进展｜2026-12-14

**现在的进展不只是能不能恢复，而是在什么访问条件下，能恢复哪一部分，以及误差有多大。** 这次最新结果集中在三条线上：

| 方向 | 现在做到哪一步 | 还不能据此说什么 |
|---|---|---|
| [tanh 循环网络](https://eprint.iacr.org/2026/3340) | 仅观察固定长度序列的最终标量输出。给定架构和部分精确参数时有条件恢复结论；全部参数未知时，在 40 个小型合成双层网络上报告近似拟合 | 不能把条件定理当成未知架构、未知参数下的精确恢复 |
| [混合专家网络（MoE）](https://eprint.iacr.org/2026/3260) | MNIST 实验中，硬标签最多做到两层，完整 logits 最多三层，参数误差非零 | 不是部署中的 MoE 大语言模型，也不是参数逐项精确复原 |
| [定点隐私推理](https://eprint.iacr.org/2026/3275) | 明文模拟带概率截断的定点推理。MNIST 60 次试验中有 58 次各层整数权重精确恢复，偏置仍有误差 | 不等于在真实 MPC 部署或仅返回标签的接口上完成恢复 |

三项均为论文作者报告的结果，不是本仓库独立复现。[本轮核验与版本证据](docs/search-audit-2026-12-14.md)

**更新于 2026-12-14 · 73 篇独立文献 · 13 类。** 包含预印本、明确单列的相关理论、两篇综述及一篇课程报告。已广泛检索并核对来源，但不宣称覆盖所有模型窃取论文。

[九月进展](docs/progress-2026-09.md) · [十月进展](docs/progress-2026-10.md) · [十一月进展](docs/progress-2026-11.md) · [最新来源核验](docs/search-audit-2026-12-14.md) · [BibTeX](bib/cryptanalytic_extraction.bib) · [结构化目录](data/papers.json) · [阶段对比](docs/comparison_zh.md) · [原代码统一入口](code/README_zh-CN.md)

## 研究时间线｜由新到旧

日期为本目录记录该进展的时间，不一定是论文首发日。归档别名、撤回和全文补核在来源记录中区分，不当作新研究结果。

| 日期 | 实质进展与适用边界 |
|---|---|
| **2026-12-14** | [tanh RNN](https://eprint.iacr.org/2026/3340)把有先验的条件恢复与全未知时的数值近似分开。同期核对的 MoE 与定点推理研究分别把证据推进到浅层多专家模型、模拟的低精度隐私推理。 |
| **2026-12-11** | [Pythia-14M](https://arxiv.org/abs/2612.13092v1)在原生 FP32 下报告六层预训练主干近似恢复；依赖连续向量接口，语言评测保留原词嵌入、末端归一化和输出头。24 层是合成实验，并非同一个预训练结果。 |
| **2026-12-10** | [GPT-2 small](https://arxiv.org/abs/2612.10948v1)报告强访问条件下的规范等价参数恢复，而非普通文本 API 的完整权重复原；[分段线性网络](https://eprint.iacr.org/2026/3206)把硬标签实验证据扩展到多段激活及部分池化 CNN，但主要误差统计不含输出层参数。 |
| **2026-12-08** | [GeLU](https://eprint.iacr.org/2026/3167)报告四隐层模型的硬标签实验，采样标签一致不等于参数精确；[深层 ReLU 签名](https://eprint.iacr.org/2026/3171)研究的是数值输出下的一个阶段，假设前面各层已正确恢复。 |
| **2026-12-07** | [量化 ReLU](https://arxiv.org/abs/2612.07540v1)把有限精度纳入实验；[Gemma 读出研究](https://arxiv.org/abs/2612.04026v1)面向部分读出子空间；[SPEAR](https://eprint.iacr.org/2026/3110)报告数值输出下 CNN 查询量改进。三者的接口和恢复对象不能混用。 |
| **2026-12-02** | [合成多层 Transformer](https://eprint.iacr.org/2026/3082)和[单个完整 Transformer 块](https://eprint.iacr.org/2026/3107)分别研究跨层等价恢复和单块在不同精度下的可恢复性；并非对普通 token API 的整模型结果。 |
| **2026-11-11** | [Normal-Jet Masking](https://eprint.iacr.org/2026/2722)研究无需重训的防御，[Distill and Conquer](https://eprint.iacr.org/2026/2723)的结果是局部规则而非原模型参数，[SimBreak](https://eprint.iacr.org/2026/2778)的证据是受保护网络的第一层签名。 |
| **2026-10-28** | [光滑 FFN](https://arxiv.org/abs/2608.28843)研究隔离模块的近似恢复；[向量输出签名](https://arxiv.org/abs/2609.35487)和[提取结合蒸馏](https://arxiv.org/abs/2610.33671)分别推进签名估计与辅助重构。[早期硬标签多项式工作](https://doi.org/10.1007/s00145-026-09586-5)进入期刊，不另算一篇。 |
| **2026-09-30** | [未知结构 CNN](https://arxiv.org/abs/2609.27427)把结构恢复扩展到特定卷积/池化网络；[端到端硬标签工作](https://arxiv.org/abs/2609.21941)讨论与结构恢复不同的目标。[有限架构知识方案](https://eprint.iacr.org/2026/2127)随后撤回，保留历史记录。 |
| **2026-09-18** | [Normal Alignment](https://arxiv.org/abs/2609.18751)推进硬标签下的符号恢复；[隐私机器学习方向](https://eprint.iacr.org/2026/848)更新同一篇预印本。符号恢复只是阶段结果。 |
| **2025–2026 年上半年** | [跨层研究](https://eprint.iacr.org/2025/1868)讨论死神经元、持久神经元及多项式保证的条件；[代数签名研究](https://eprint.iacr.org/2026/1164)把硬标签签名实验扩展到 max-pooling CNN，仍不等于完整权重恢复。 |
| **2024** | [硬标签密码分析提取](https://eprint.iacr.org/2024/1403)把研究接口从数值输出拓展到只返回预测类别；[多项式时间工作](https://eprint.iacr.org/2024/1580)在限定的网络和假设下给出结果。 |
| **2020** | [CRYPTO 2020](https://arxiv.org/abs/2003.04884)建立了从数值输出评估 ReLU 网络参数泄露的密码分析视角，是后续硬标签工作的对照。 |

**归档说明：** [ePrint 2026/3243](https://eprint.iacr.org/2026/3243) 是上述 GPT-2 small 论文的另一个归档入口（12 月 12 日核对），不是第二篇成果。ePrint 2026/1025 与 2026/2127 分别于 9 月 19 日及 10 月 1 日撤回。详见[来源审计](docs/search-audit-2026-12-14.md)及各月记录。

## 更新后的开放问题

- **一般未知结构：** 已研究的 ReLU 全连接与卷积/池化模型已有架构恢复结果；混合算子、残差路径、弱规模先验及模块组合仍需独立证据。
- **仅标签 max-pooling：** 已有相关实验，不能笼统称尚无结果；需要超越小规模签名演示，评估全层、符号、偏置、池化赢家切换与事件可观测性。
- **实际精度与代价：** 同时评估条件数、查询预算、限流、拒答和概率截断，不把实数运算模型中的多项式性等同于低成本提取。
- **可辨识性：** 明确死亡/持久神经元、等价参数化及规范化。某一参数表示恢复失败不自动构成安全性。
- **适应性防御：** 固定效用与攻击预算评价训练正则化、输出修改和适应性攻击，小模型实验不能建立普遍安全结论。
- **模块组合：** 注意力、输出投影或孤立 GLU 的恢复，不代表经普通 token API 可以恢复它们组成的整个网络。

## 范围与阅读路径

<img src="assets/taxonomy.png" alt="神经网络与分组密码的结构类比" width="100%">

密码分析类比将权重视为隐藏参数、输入视为选择查询，通过差分、几何或代数泄漏获取结构信息，而不只是模仿自然测试集上的行为。这是研究类比，并不意味着神经网络就是安全密码。

1. 先读**基础工作**，再读 CRYPTO 2020、EUROCRYPT 2024 及原始输出提取改进。
2. **仅标签提取**应与部分层恢复、多项式性限制一起阅读。
3. 比较 **CNN/池化、激活、RNN/GNN、注意力**时，先核对预言机与结构假设。
4. 将理想化定理用于实际系统前，阅读**有限精度与防御**。
5. **相关理论、LLM 部分提取及侧信道**单列为背景，不能互换威胁模型。

| 维度 | 必须保留的区别 |
|---|---|
| 预言机 | 原始实数输出、概率/top-k 分数、仅 top-1 标签、解释/梯度、物理泄漏 |
| 恢复对象 | 结构、带比例/符号歧义的签名、定向参数、规范等价函数、局部模块、完整可执行模型 |
| 假设 | 已知结构、一般位置、可辨识神经元、连续选择输入、有限精度、可直接访问中间模块 |
| 证据 | 条件化定理、查询量、实际时间、采样保真度、参数误差、经认证的函数等价 |

## 目录约定

PDF 指纹仅指明实际核验的副本，包括保留的历史 PDF；核验别名及修订日期不代表已核验另一归档的 PDF 字节。单行中的别名链接不增加论文计数。

**¹ 年份**采用归档/报告年份，发表年份另列。改题及 ePrint/arXiv 交叉版本只算一篇。链接 PDF 为归档版本，不保证采用出版社终稿排版。已核对副本的版本信息、页数及 SHA-256 在 JSON 中。

**² 代码**默认指作者或论文明确链接的仓库。`404` 仅表示核查时不可访问，不等于确认删除；匿名附件的 `410` 表示服务明确报告过期。补充代码、作者扩展分支和阅读清单均单独标注，不冒充完整攻击实现。“未检索到”不等于代码不存在。可访问性核查**不等于执行代码或复现结果**。

## 论文分类

### 基础与早期工作 (3)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2019 | [Reverse-Engineering Deep ReLU Networks](https://arxiv.org/abs/1910.00744) · [PDF](https://arxiv.org/pdf/1910.00744) | ICML 2020 | Real-valued queries<br>Deep ReLU | 在假设下利用边界几何恢复结构及参数，允许网络对称性。 | 未检索到 |
| 2019 | [High Accuracy and High Fidelity Extraction of Neural Networks](https://arxiv.org/abs/1909.01838) · [PDF](https://arxiv.org/pdf/1909.01838) | USENIX Security 2020 | Raw outputs / prediction queries<br>Shallow and deep NN | 区分准确率与保真度，包含浅层等价恢复和混合攻击。 | 未检索到 |
| 2016 | [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943) · [PDF](https://arxiv.org/pdf/1609.02943) | USENIX Security 2016 | Prediction scores / labels<br>Classical ML / shallow NN | 方程求解及早期 API 提取，不是任意深网的精确恢复。 | [官方](https://github.com/ftramer/Steal-ML) |

### 原始输出 ReLU 提取 (9)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Separating Target from Deeper Critical Points in Signature Recovery of ReLU Networks](https://eprint.iacr.org/2026/3171) · [PDF](https://opencryptology.org/2026/3171.pdf) | Preprint | Complete raw numerical outputs<br>Six MNIST ReLU FCNs | 在目标层之前各层均已精确恢复的前提下，作者报告六个 MNIST 网络上的逐层签名恢复改进；不是端到端恢复。 | 匿名附件 |
| 2026 | [Navigating the Deep: End-to-End Extraction on Deep Neural Networks](https://eprint.iacr.org/2026/296) · [PDF](https://eprint.iacr.org/2026/296.pdf) | EUROCRYPT 2026 | Raw outputs<br>Deep ReLU MLP | 针对深层恢复瓶颈的端到端提取。 | [官方](https://github.com/PsyduckLiu/End-to-End-Deep-Neural-Network-Extraction) |
| 2026 | [Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Limited Architecture Knowledge Setting](https://eprint.iacr.org/2026/2127) · [PDF](https://eprint.iacr.org/2026/2127.pdf) | Withdrawn preprint; 2026-10-01 | Raw logits; limited architecture knowledge<br>ReLU MLP; approximate total neuron count assumed | 2026 年 10 月 1 日已撤回，保留历史记录。原方法以原始 logits 检测遗漏并回溯，仍需大致神经元规模；未报告总体时间与查询成本。 | [论文链接占位仓库](https://github.com/CryptoAiLi/DNNExtractionLAK) |
| 2026 | [Geometric Critical Point Screening: Clustering-Free Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2026/1025) · [PDF](https://eprint.iacr.org/2026/1025.pdf) | Withdrawn preprint; 2026-09-19 | Raw outputs<br>ReLU networks | 历史方法：几何筛选早期层签名；2026年9月19日已撤回，保留历史记录，不作为现行未撤回结果。 | [官方](https://github.com/1983321048/Geometric-Critical-Point-Screening) |
| 2026 | [Beyond Scalar Probes: Exploiting Vector-Valued Outputs in ReLU Networks For Signature Extraction](https://arxiv.org/abs/2609.35487) · [PDF](https://arxiv.org/pdf/2609.35487v1) | Preprint | Raw vector-valued outputs; signature-estimation stage<br>ReLU networks; experiments on one hidden layer, input 784, widths 8/32 | 秩一 Jacobian 差揭示行列签名，SVD 汇聚改善 float32 估计。实验隔离临界点获取之后的签名及归一化偏置估计；未完成符号定向、反向提取或完整模型攻击。 | [匿名附件](https://anonymous.4open.science/r/relu-signature-leakage-BE51/README.md) |
| 2026 | [Cryptanalytic Extraction of Neural Networks Without Known Architecture Assumption](https://arxiv.org/abs/2609.14379) · [PDF](https://arxiv.org/pdf/2609.14379v2) · [别名 1](https://eprint.iacr.org/2026/2095) | Preprint | Raw outputs; architecture unknown<br>ReLU fully connected networks | v2：签名零后缀与符号等值模式推断隐藏宽度；固定输出系数及全局线性关系处理倒数第二层。原始输出 ReLU MLP 实验中 † 行使用真实符号辅助，非一般 CNN/Transformer 恢复。 | 未检索到 |
| 2024 | [Beyond Slow Signs in High-fidelity Model Extraction](https://arxiv.org/abs/2406.10011) · [PDF](https://arxiv.org/pdf/2406.10011) | NeurIPS 2024 | Raw outputs<br>ReLU MLP | 加速实际符号恢复，运行时间与查询量需分别评价。 | [官方](https://github.com/hannafoe/cryptanalytical-extraction) |
| 2023 | [Polynomial Time Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2023/1526) · [PDF](https://eprint.iacr.org/2023/1526.pdf) · [别名 1](https://arxiv.org/abs/2310.08708) | EUROCRYPT 2024 | Raw outputs<br>ReLU MLP | 多项式时间符号恢复，改进原始密码分析提取流程。 | [官方](https://github.com/Crypto-TII/deti) |
| 2020 | [Cryptanalytic Extraction of Neural Network Models](https://arxiv.org/abs/2003.04884) · [PDF](https://arxiv.org/pdf/2003.04884) · [别名 1](https://eprint.iacr.org/2020/107) | CRYPTO 2020 | Raw outputs<br>ReLU MLP | 差分临界点提取，依次恢复签名、符号与参数。 | [官方](https://github.com/google-research/cryptanalytic-model-extraction) |

### 仅标签提取 (8)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Distill and Conquer: Cryptanalytic Extraction of Local Rules in the Hard-Label Setting](https://eprint.iacr.org/2026/2723) · [PDF](https://eprint.iacr.org/2026/2723.pdf) | Preprint | Top-1 label only; student-assisted local-rule extraction<br>Victim architecture need not be identified; evaluated on a digits MLP and pooling CNNs | Distill–Probe–Extract 用已验证边界事件训练学生模型，并以学生梯度提出、受害模型硬标签查询验证局部类别对规则。学生准备完成后，digits MLP 单次尝试的在线查询中位数由 246 降至 118；计入准备与失败的 Fashion-MNIST 完整会话在 320,000 次调用上限下得到 Direct 的 2.03–2.23 倍已接受规则。恢复对象是经验证的局部决策规则，不是受害模型权重、结构或全局等价网络。 | 未检索到 |
| 2026 | [Algebraic Cryptanalytic Extraction on Hard-Label Neural Networks](https://eprint.iacr.org/2026/1164) · [PDF](https://eprint.iacr.org/2026/1164.pdf) · [别名 1](https://arxiv.org/abs/2608.05736) | Preprint | Top-1 label only<br>FCNN / max-pooling CNN | NRC/ASV加速离线聚类，平均与最坏复杂度条件分别记录；实验含CNN核签名，非全部符号、偏置和输出层恢复。 | 已宣告；URL 为占位符 |
| 2026 | [End-to-End Hard-Label Cryptanalytic Model Extraction Using Efficient Sign Recovery](https://arxiv.org/abs/2609.21941) · [PDF](https://arxiv.org/pdf/2609.21941v1) · [别名 1](https://eprint.iacr.org/2026/2097) | Preprint | Top-1 label only; known architecture<br>Trained ReLU MLP; width 16, four/six hidden layers | 余弦/投影符号恢复复用交空间；无需专门查询仅指该阶段。端到端采样标签一致率不涵盖死亡/近死亡神经元，也不认证严格等价。 | 未检索到 |
| 2026 | [Normal Alignment: Improved Cryptanalytic Sign Recovery on Hard-Label Networks](https://arxiv.org/abs/2609.18751) · [PDF](https://arxiv.org/pdf/2609.18751v1) · [别名 1](https://eprint.iacr.org/2026/2061) | Preprint | Top-1 label only; sign-recovery stage<br>Deep ReLU MLP | 法向量与签名对齐结合 eSOE，在报告模型中恢复 512/512、320/320 个符号；属于符号恢复，非已展示的完整端到端攻击。 | 已宣告；URL 为占位符 |
| 2025 | [Is the Hard-Label Cryptanalytic Model Extraction Really Polynomial?](https://eprint.iacr.org/2025/1868) · [PDF](https://eprint.iacr.org/2025/1868.pdf) · [别名 1](https://arxiv.org/abs/2510.06692) | CRYPTO 2026 | Top-1 label only<br>ReLU MLP | 持久及死亡神经元限制多项式性论断，并提出跨层提取。 | [论文所链；404](https://github.com/ECSIS-lab/hard-label-cross-layer-extraction) |
| 2025 | [Extracting Some Layers of Deep Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2025/1118) · [PDF](https://eprint.iacr.org/2025/1118.pdf) | LATINCRYPT 2025 | Top-1 label only<br>ReLU MLP | 结构条件下的部分层及输出层恢复，并非无条件端到端提取。 | [官方](https://github.com/deividafonso281/hard-label-contract-output) |
| 2024 | [Polynomial Time Cryptanalytic Extraction of Deep Neural Networks in the Hard-Label Setting (Extended Version)](https://eprint.iacr.org/2024/1580) · [PDF](https://eprint.iacr.org/2024/1580.pdf) · [别名 1](https://arxiv.org/abs/2410.05750) · [别名 2](https://doi.org/10.1007/s00145-026-09586-5) | Journal of Cryptology 39, article 32 (2026); EUROCRYPT 2025 extended version | Top-1 label only<br>Deep ReLU MLP | 双点签名及符号恢复；扩展版含小型随机模型全黑盒端到端演示，与白盒辅助的CIFAR实验分别记述。 | [官方](https://github.com/Jchavezsaab/hard-label-dnn-extraction) |
| 2024 | [Hard-Label Cryptanalytic Extraction of Neural Network Models](https://eprint.iacr.org/2024/1403) · [PDF](https://eprint.iacr.org/2024/1403.pdf) · [别名 1](https://arxiv.org/abs/2409.11646) | ASIACRYPT 2024 | Top-1 label only<br>ReLU MLP | 从决策边界几何开展仅标签密码分析提取。 | [官方](https://github.com/AI-Lab-Y/NN_cryptanalytic_extraction) |

### CNN 与池化 (6)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [End-to-End Polynomial-Time Cryptanalytic Extraction of Convolutional Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/902) · [PDF](https://eprint.iacr.org/2026/902.pdf) · [别名 1](https://doi.org/10.1007/s11704-026-61331-0) | Frontiers of Computer Science (accepted manuscript online, 2026-11-20) | Top-1 label only<br>Average-pooling CNN; known architecture | 端到端流程仍依赖保留正确候选等结构性假设。 | [匿名附件](https://anonymous.4open.science/r/cnn_hard_label_extraction-83F4) |
| 2026 | [Model Extraction of Convolutional Neural Networks with Max-Pooling](https://eprint.iacr.org/2026/464) · [PDF](https://eprint.iacr.org/2026/464.pdf) | ToSC 2026 | Raw outputs<br>Max-pooling CNN | 利用池化信息与感受野结构开展提取。 | [官方](https://github.com/PsyduckLiu/Model-Extraction-of-CNNs-with-Max-Pooling) |
| 2026 | [SPEAR: End-to-End Exact Extraction of Deep Convolutional Neural Networks Assisted by Distillation](https://eprint.iacr.org/2026/3110) · [PDF](https://eprint.iacr.org/2026/3110.pdf) | Preprint | Raw target logits, not hard labels<br>ReLU CNNs with up to eight convolutional layers | 用蒸馏辅助原始 logits 下的 CNN 端到端提取，报告高精度参数匹配；6 层模型计入蒸馏后仍为 7.99 倍提速。不是硬标签结果或逐位相等证明。 | 未检索到 |
| 2026 | [Algebraic Attack on Convolutional Neural Networks with Max Pooling](https://eprint.iacr.org/2026/241) · [PDF](https://eprint.iacr.org/2026/241.pdf) · [别名 1](https://arxiv.org/abs/2608.08030) | CRYPTO 2026 | Raw outputs<br>Max-pooling CNN | 代数方法处理池化切换；原始输出结果不能直接迁移至仅标签场景。 | [论文所链；404](https://github.com/czr-eric/Algebraic-Attack-on-CNN) |
| 2026 | [Cryptanalytic Extraction of Convolutional Neural Networks](https://eprint.iacr.org/2026/139) · [PDF](https://eprint.iacr.org/2026/139.pdf) | ACISP 2026 | Top-1 label only<br>Average-pooling CNN | 利用卷积结构恢复卷积核。 | [已过期；410](https://anonymous.4open.science/r/cnn-extraction-93C4) |
| 2026 | [Extracting CNNs in the Unknown-Architecture and Feedback-Agnostic Setting](https://arxiv.org/abs/2609.27427) · [PDF](https://arxiv.org/pdf/2609.27427v1) · [别名 1](https://eprint.iacr.org/2026/2161) | Preprint | Raw outputs / top-1 labels; architecture unknown<br>Max-/average-pooling CNN | 由已恢复向量的空间几何推断卷积/池化结构，继承上游参数恢复假设。两卷积端到端及三卷积逐层结果不等于任意 CNN 的硬标签全网恢复。 | 未检索到 |

### 激活函数扩展 (7)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Cryptanalytic Extraction of Mixture-of-Experts Neural Networks](https://eprint.iacr.org/2026/3260) · [PDF](https://opencryptology.org/2026/3260/versions/20261212T160909Z.pdf) | Preprint | Full logits or hard labels in separate experimental configurations<br>One to three MoE layers trained on MNIST | 表 1 报告了 MNIST 混合专家网络的数值参数恢复：硬标签实验至多两层，logits 实验至多三层。误差非零，部分参数未恢复；不能据此推断可提取已部署的 MoE 大语言模型。 | 已宣告；URL 为占位符 |
| 2026 | [A Unified Framework for Hard-Label Cryptanalytic Extraction of Piecewise-Linear Neural Networks](https://eprint.iacr.org/2026/3206) · [PDF](https://opencryptology.org/2026/3206.pdf) | Preprint | Hard labels only in black-box runs; separate white-box control<br>Known-architecture PWL fully connected networks and two max-pooling CNNs | 作者报告 22 组硬标签实验均恢复隐层权重与偏置，且每组 10 万个测试标签一致；输出层参数不纳入这些误差统计。另有一组 50 段激活实验使用白盒辅助。 | 匿名附件 |
| 2026 | [End-to-End Hard-Label Cryptanalytic Extraction of GeLU Networks and Others](https://eprint.iacr.org/2026/3167) · [PDF](https://opencryptology.org/2026/3167.pdf) | Preprint | Hard labels only<br>MNIST GELU FCN with four hidden layers | 作者在一个小型四隐层 GELU 分类器上报告端到端恢复，5,000 个测试标签一致；输出层存在等价自由度，参数仍有数值误差。 | 未检索到 |
| 2026 | [Cryptanalytic Extraction of Deep Neural Networks with Non-Linear Activations](https://eprint.iacr.org/2026/253) · [PDF](https://eprint.iacr.org/2026/253.pdf) | CRYPTO 2026 | Raw outputs<br>Smooth/non-linear activations | 高阶及近线性几何支持所研究非线性激活的恢复，不代表任意光滑函数。 | [官方](https://github.com/mstealercryptocrypto-ops/mod_stealer26) |
| 2026 | [Cryptanalytic Extraction of Neural Networks with Various Activation Functions](https://eprint.iacr.org/2026/178) · [PDF](https://eprint.iacr.org/2026/178.pdf) | ToSC 2026 | Raw outputs / hard labels (variant-dependent)<br>PReLU / LeakyReLU / HardTanh / Step | 扩展到多种激活函数，各变体的预言机假设不同。 | [官方](https://github.com/qixiaokang1-stack/cryptanalytic-model-various-functions) |
| 2026 | [Breaking Slope and Structure Restrictions: Broadening Hard-Label Cryptanalytic Extraction of PReLU Neural Networks](https://eprint.iacr.org/2026/1066) · [PDF](https://eprint.iacr.org/2026/1066.pdf) | Preprint | Top-1 label only<br>PReLU | 放宽仅标签提取中的斜率及结构限制。 | 未检索到 |
| 2025 | [Delving into Cryptanalytic Extraction of PReLU Neural Networks](https://eprint.iacr.org/2025/1970) · [PDF](https://eprint.iacr.org/2025/1970.pdf) · [别名 1](https://arxiv.org/abs/2509.16620) | ASIACRYPT 2025 | Raw outputs / top-m probabilities<br>PReLU | 在给定条件下恢复 PReLU 参数，不是仅标签结果。 | [官方](https://github.com/AI-Lab-Y/Extracting_PReLU_NN) |

### RNN 与 GNN (3)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Polynomial-Time Cryptanalytic Extraction of Graph Neural Networks in the Hard-Label Setting](https://eprint.iacr.org/2026/719) · [PDF](https://eprint.iacr.org/2026/719.pdf) | Preprint | Top-1 label only<br>Message-passing GNN | 在文中模型下利用图与消息传递结构开展提取。 | [官方](https://github.com/springli07/GNN_MP_CEA) |
| 2026 | [Conditional Parameter Recovery of tanh Recurrent Networks from Fixed-Length Scalar Queries](https://eprint.iacr.org/2026/3340) · [PDF](https://opencryptology.org/2026/3340/versions/20261213T170536Z.pdf) | Preprint | Final scalar output of freely chosen fixed-length sequences<br>Known tanh RNN architectures; exact-arithmetic theory and separate numerical experiments | 精确算术结论假定架构已知，且部分参数预先精确给定。40 个小型合成双层网络另做了八个参数均未知的数值拟合，参数和留出输出误差均非零，不是无条件精确恢复。 | 未检索到 |
| 2026 | [Beyond Feedforward Networks: Cryptanalytic Extraction of RNNs](https://eprint.iacr.org/2026/168) · [PDF](https://eprint.iacr.org/2026/168.pdf) | Preprint | Raw outputs / top-1 labels<br>RNN | 利用循环结构；长展开序列共享权重，不能等同于独立深层。 | 未检索到 |

### 注意力与 GLU 模块 (8)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Cryptanalytic Extraction of a Single Full Transformer Block under Finite Precision](https://eprint.iacr.org/2026/3107) · [PDF](https://arxiv.org/pdf/2611.39341v2) · [别名 1](https://arxiv.org/abs/2611.39341) | Preprint | Chosen continuous token sequences; last-token complete-block output vector<br>Known single dual pre-RMSNorm residual block with multi-head attention and either biased ReLU or bias-free SwiGLU FFN | 在一个完整的合成 Transformer 块内恢复有效注意力参数和 FFN 参数。实验使用直接块接口，模型不含位置编码，涵盖 FP64、FP32、FP16 与 BF16。 | 未检索到 |
| 2026 | [Cryptanalytic Extraction of Multilayer Transformers](https://eprint.iacr.org/2026/3082) · [PDF](https://opencryptology.org/2026/3082.pdf) | Preprint | Chosen continuous post-embedding inputs; high-precision final residual vectors at all positions<br>Known bias-free multilayer pre-RMSNorm decoder, causal multi-head attention with known RoPE, and SwiGLU | 在维度和秩条件下，由精确响应系数重建等价网络。作者在二至六层的小型随机权重合成解码器上报告了对齐后的投影权重恢复。 | 未检索到 |
| 2026 | [Cryptanalytic Extraction of Multi-Head Softmax Attention Models](https://eprint.iacr.org/2026/1678) · [PDF](https://eprint.iacr.org/2026/1678.pdf) | Preprint | Raw outputs / chosen continuous inputs<br>Multi-head softmax attention | 恢复规范等价表示；Q/K/V 分解存在规范自由度。 | 未检索到 |
| 2026 | [Extracting Parameters from Deep Transformers](https://arxiv.org/abs/2612.10685v1) · [PDF](https://arxiv.org/pdf/2612.10685v1) | Preprint (arXiv v1) | Chosen post-embedding inputs; final residual vectors<br>Randomly initialized causal Transformer stacks | 受控 binary64 实验恢复注意力和前馈投影的等价表示：24 层宽度 32，或 12 层宽度 128。并非普通 token 接口或部署大模型。 | 未检索到 |
| 2026 | [Curvature Cryptanalysis of Smooth Transformer Feed-Forward Networks](https://arxiv.org/abs/2608.28843) · [PDF](https://arxiv.org/pdf/2608.28843v2) | Preprint | Chosen representation-space inputs; raw vector outputs of a post-LayerNorm FFN branch<br>Known two-layer GELU/SiLU FFN; evaluated in CIFAR-10 vision transformers | 复用有限差分Hessian估计首层方向，保留符号及排列歧义；后续拟合近似FFN。分类器实验保留其余原模型参数，不是完整Transformer或精确参数提取。 | [官方](https://github.com/mhasan08/curvature-cryptanalysis) |
| 2026 | [Cryptanalytic Extraction of Isolated Bias-Free GLU Feed-Forward Blocks by Antipodal Separation](https://arxiv.org/abs/2608.06631) · [PDF](https://arxiv.org/pdf/2608.06631) | Preprint | Direct queries to an isolated block<br>Bias-free GLU FFN | 对孤立无偏置模块做对踵分离，不是经 token API 提取完整 LLM。 | 未检索到 |
| 2026 | [Provably Learning Multi-Head Attention with Queries](https://arxiv.org/abs/2608.03294) · [PDF](https://arxiv.org/pdf/2608.03294) | Preprint | Chosen real-valued queries<br>Multi-head attention / restricted one-layer Transformer | 恢复规范化注意力头；单层 Transformer 扩展有额外假设。 | 未检索到 |
| 2026 | [Provably Learning Attention with Queries](https://arxiv.org/abs/2601.16873) · [PDF](https://arxiv.org/pdf/2601.16873) | ICML 2026 | Chosen real-valued queries<br>Attention | 注意力模型假设下的查询学习保证。 | 未检索到 |

### LLM 部分结构与输出空间提取 (6)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Parameter Recovery of Parallel-Residual Transformers under Finite Precision: Attack on Pythia-14M](https://arxiv.org/abs/2612.13092v1) · [PDF](https://arxiv.org/pdf/2612.13092v1) | Preprint | Continuous post-embedding inputs and backbone outputs in native FP32 (main pretrained result)<br>Pretrained Pythia-14M (6 blocks); separate synthetic depth tests | 作者报告在原生 FP32 下近似恢复 Pythia-14M 的六层 Transformer 主干，既非逐参数精确复原，也非普通文本 API 提取。自然语言评测沿用原模型词嵌入、末端归一化和输出头；24 层为合成实验。 | 未检索到 |
| 2026 | [Full-parameter Extraction of GPT-2](https://arxiv.org/abs/2612.10948v1) · [PDF](https://arxiv.org/pdf/2612.10948v1) · [别名 1](https://eprint.iacr.org/2026/3243) | Preprint | Chosen post-embedding vectors and final-position float64 logits<br>GPT-2 small, 124M checkpoint, 12 blocks | 作者报告恢复 GPT-2 small 的 Transformer 和读出层的规范等价参数；生成文本仍使用原始词嵌入查找表。评测的 204,800 个位置预测一致；并非普通文本 API 的结果。 | 未检索到 |
| 2026 | [Partial Parameter Recovery from Gemma-Style Architectures via Black-Box Queries: Identifiability and Limits](https://arxiv.org/abs/2612.04026v1) · [PDF](https://arxiv.org/pdf/2612.04026v1) | Preprint | Discrete text tokens and full-vocabulary scores for the real checkpoint<br>Nine Gemma-style prototypes and one open-weight pretrained Gemma 3 270M checkpoint | 实测 Gemma 3 270M 的词表读出子空间；更深层结果来自缩小原型或更强的受控接口。不是整网参数恢复，BF16 下盲宽度推断并不稳定。 | 未检索到 |
| 2026 | [Recovering LoRA Adapter Weights from Log-Probabilities](https://arxiv.org/abs/2612.00549v1) · [PDF](https://arxiv.org/pdf/2612.00549v1) | Preprint (arXiv v1) | Discrete token inputs and numerical next-token log-probabilities<br>Public base plus LoRA adapters; GPT-2 small and Llama-3.2-1B evaluated | 已知公开基座时恢复有效 LoRA 增量，不唯一确定分解因子，也不恢复整网；BF16 下参数误差明显增大。 | 未检索到 |
| 2024 | [Logits of API-Protected LLMs Leak Proprietary Information](https://arxiv.org/abs/2403.09539) · [PDF](https://arxiv.org/pdf/2403.09539) | COLM 2024 | Logprobs / restricted API<br>LLM output subspace | softmax 瓶颈泄露隐藏维度及输出子空间信息，不是全网恢复。 | 未检索到 |
| 2024 | [Stealing Part of a Production Language Model](https://arxiv.org/abs/2403.06634) · [PDF](https://arxiv.org/pdf/2403.06634) | ICML 2024 | Restricted logprobs / logit-bias API<br>LLM output projection | 恢复带对称性的部分输出投影，不是全部权重；公开代码为补充材料。 | [官方补充代码](https://github.com/dpaleka/stealing-part-lm-supplementary) |

### PPML 与更强侧信道预言机 (7)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Cryptanalytic Extraction of Neural Networks for Privacy-Preserving Machine Learning](https://eprint.iacr.org/2026/848) · [PDF](https://eprint.iacr.org/2026/848.pdf) | Preprint | Finite-ring/fixed-point inference; variants include top-1 + probability<br>PPML neural inference | 9 月 17 日修订：多点投影聚合支持扩张网络，并优化符号探测方向；文中基准的符号恢复查询较 Neuron Wiggle 减少 30%-74%，不是通用降幅或加密破解。 | [匿名附件](https://anonymous.4open.science/r/PPML_Model_Extraction_Attack) |
| 2026 | [End-to-End Cryptanalytic Extraction of Privacy-Preserving Neural Networks](https://eprint.iacr.org/2026/3275) · [PDF](https://opencryptology.org/2026/3275/versions/20261212T155259Z.pdf) | Preprint | Full logits from a signed-integer plaintext emulation of fixed-point inference<br>Two-hidden-layer fully connected ReLU models on Digits and MNIST | 作者报告 Digits 47/50 次、MNIST 58/60 次试验实现各层整数权重精确恢复，偏置仍有误差。表 1 的准确率是量化目标模型的准确率。实验在明文中模拟定点运算，并非实际多方计算部署或硬标签接口。 | 未检索到 |
| 2026 | [Extraction meets Distillation - cryptanalytic techniques to recover parameters from a Deep Neural Network](https://arxiv.org/abs/2610.33671) · [PDF](https://arxiv.org/pdf/2610.33671v1) · [别名 1](https://eprint.iacr.org/2026/2628) | Preprint | Labels plus privileged logits/gradients, hidden activations and victim parameters in evaluated pipeline<br>Known-architecture fully connected ReLU / Leaky ReLU networks | 将有内部信息辅助的部分方向恢复与标签学习重建组合；仍使用真实前缀、缩放/验收及符号游走信息。得到完整分类器和较高采样一致率不证明仅标签端到端或精确参数提取。 | [官方](https://github.com/biprakode/Hard_Label_Work) |
| 2025 | [Activation Functions Considered Harmful: Recovering Neural Network Weights through Controlled Channels](https://arxiv.org/abs/2503.19142) · [PDF](https://arxiv.org/pdf/2503.19142) | Preprint | SGX controlled channels<br>DNN activation implementation | 激活访存泄漏支持权重恢复，第一层及后续层恢复程度不同。 | [官方](https://github.com/heavyimage/afch_paper) |
| 2024 | [A Divide-and-Conquer Strategy for Hard-Label Extraction of Deep Neural Networks via Side-Channel Attacks](https://eprint.iacr.org/2024/1870) · [PDF](https://eprint.iacr.org/2024/1870.pdf) · [别名 1](https://arxiv.org/abs/2411.10174) | TCHES 2026; revised title | Top-1 labels + side channel<br>Deep NN / non-FC components | 利用物理泄漏分治，能力强于纯黑盒仅标签访问。 | [官方](https://github.com/bcoqueret/Side_channel_cryptanalytic_extraction_of_DNN) |
| 2020 | [SNIFF: Reverse Engineering of Neural Networks with Fault Attacks](https://arxiv.org/abs/2002.11021) · [PDF](https://arxiv.org/pdf/2002.11021) | Preprint / IEEE Transactions on Reliability | Fault injection + outputs<br>Neural networks | 符号位故障攻击的攻击者能力强于普通 API 查询。 | 未检索到 |
| 2018 | [CSI Neural Network: Using Side-channels to Recover Your Artificial Neural Network Information](https://arxiv.org/abs/1810.09076) · [PDF](https://arxiv.org/pdf/1810.09076) | USENIX Security 2019; published title differs | Power / EM side channels<br>Embedded neural networks | 物理观测泄露结构及参数，作为历史背景收录。 | 未检索到 |

### 有限精度与可行性 (2)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Finite-Precision Error Analysis of Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/1943) · [PDF](https://eprint.iacr.org/2026/1943.pdf) | Preprint; ASIACRYPT 2026 acceptance author-listed | Finite-precision raw outputs<br>Cryptanalytic signature recovery | 量化提取原语的数值误差，不是普遍不可能性或通用防御证明。 | [论文所链；404](https://github.com/CryptAnalystDesigner/Finite-Precision-Feasibility-of-Cryptanalytic-Model-Extraction) |
| 2026 | [Cryptanalytic Extraction of Deeper Quantized Neural Networks Beyond float64](https://arxiv.org/abs/2612.07540v1) · [PDF](https://arxiv.org/pdf/2612.07540v1) | Preprint | Scalar numerical outputs (not top-1 labels)<br>Small fully connected ReLU networks | 在小型全连接 ReLU 上验证低精度端到端提取：float32 激活配 4/8 位权重，int16 激活配 4 位权重；八隐层结果限定输入覆盖范围，不是全域精确恢复。 | 未检索到 |

### 防御与适应性评价 (4)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2026 | [Output Rounding Is Not a Free Defense Against Cryptanalytic Neural Network Extraction](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf) · [PDF](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf) | MIT 6.5610 Spring 2026 course report | Rounded raw outputs<br>Small ReLU MLP | 步间距攻击适应输出舍入；是小模型实验证据，不是通用安全阈值。 | 提及补充代码；未找到 URL |
| 2026 | [Breaking TraintoDefend via Adaptive Neuron Clustering in Cryptanalytic Model Extraction](https://eprint.iacr.org/2026/2778) · [PDF](https://arxiv.org/pdf/2611.07370v1) · [别名 1](https://arxiv.org/abs/2611.07370) | Preprint | Raw numerical outputs; known architecture; adaptive attack on TraintoDefend<br>Fully connected ReLU networks; protected first-layer signature recovery | SimBreak 用统一相对尺度下的方向与偏置一致性检验替换原有签名聚类规则。六个受 TraintoDefend 保护的 MNIST 全连接网络上，第一层签名恢复率由 0% 提升至 100%，相对误差为 2^-24.04 至 2^-22.27。该结果绕过的是受保护层的签名恢复障碍，本身并未展示对所有防御网络的完整端到端提取。 | 未检索到 |
| 2026 | [Normal-Jet Masking: A Retraining-Free Defense Against Cryptanalytic Extraction of Neural Networks](https://eprint.iacr.org/2026/2722) · [PDF](https://eprint.iacr.org/2026/2722.pdf) | Preprint | Defense against raw-output and hard-label cryptanalytic extraction<br>Piecewise-linear MLP/CNN; post-training wrapper | 无需重训练的法向掩码针对原始输出与硬标签攻击共享的证据获取阶段。七个 MLP 上 raw-logit 证据 F1 降低 53.8–93.1%，查询成本提高 1.4–9.3×，纯 hard-label dual 被消除；CNN 一致率至少 0.9993。上述是给定预算下的证据阶段结果，不等于证明所有完整参数恢复流程均失败。 | 未检索到 |
| 2025 | [Train to Defend: First Defense Against Cryptanalytic Neural Network Parameter Extraction Attacks](https://arxiv.org/abs/2509.16546) · [PDF](https://arxiv.org/pdf/2509.16546) | NeurIPS 2025 | Defense against parameter extraction<br>ReLU MLP | 训练时神经元相似性正则化，需针对适应性攻击评价。 | [官方](https://github.com/anonymous-123-code/anonymouscode) |

### 相关可辨识性与学习理论 (8)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2025 | [Data Augmentation Techniques to Reverse-Engineer Neural Network Weights from Input-Output Queries](https://arxiv.org/abs/2511.20312) · [PDF](https://arxiv.org/pdf/2511.20312) | UniReps 2025 workshop | Input-output queries<br>Teacher-student parameter recovery | 数据增强改进 Expand-and-Cluster，代码为作者扩展分支。 | [作者扩展分支](https://github.com/alexl4123/expand-and-cluster) |
| 2024 | [Model Stealing for Any Low-Rank Language Model](https://arxiv.org/abs/2411.07536) · [PDF](https://arxiv.org/pdf/2411.07536) | Preprint | Conditional queries<br>Low-rank sequence distributions / HMM | 学习低秩输出分布，不是任意 Transformer 权重恢复。 | 未检索到 |
| 2024 | [Provably learning a multi-head attention layer](https://arxiv.org/abs/2402.04084) · [PDF](https://arxiv.org/pdf/2402.04084) | STOC 2025 | Random examples (not chosen queries)<br>Multi-head attention | 非退化假设下的学习理论，不是实用全模型 API 提取演示。 | 未检索到 |
| 2023 | [Reverse Engineering Deep ReLU Networks An Optimization-based Algorithm](https://arxiv.org/abs/2312.04675) · [PDF](https://arxiv.org/pdf/2312.04675) | Preprint | Input-output queries<br>Deep ReLU | 基于优化的逆向工程，区分所提保证与已展示的可扩展性。 | 未检索到 |
| 2023 | [Expand-and-Cluster: Parameter Recovery of Neural Networks](https://arxiv.org/abs/2304.12794) · [PDF](https://arxiv.org/pdf/2304.12794) | ICML 2024 | Input-output samples<br>Neural networks | 过参数化学生网络及聚类恢复参数，与差分提取相关但并不相同。 | [官方](https://github.com/flavio-martinelli/expand-and-cluster) |
| 2022 | [Finite Sample Identification of Wide Shallow Neural Networks with Biases](https://arxiv.org/abs/2211.04589) · [PDF](https://arxiv.org/pdf/2211.04589) | Preprint | Finite input-output samples / queries<br>Wide shallow networks with biases | 模型及采样条件下的方向、偏置辨识。 | 未检索到 |
| 2021 | [An Exact Poly-Time Membership-Queries Algorithm for Extraction a three-Layer ReLU Network](https://arxiv.org/abs/2105.09673) · [PDF](https://arxiv.org/pdf/2105.09673) | ICLR 2023 | Membership / real-valued queries<br>Three-layer ReLU | 深度及一般位置假设下的精确多项式查询恢复。 | 未检索到 |
| 2018 | [Model Reconstruction from Model Explanations](https://arxiv.org/abs/1807.05185) · [PDF](https://arxiv.org/pdf/1807.05185) | FAT* 2019 | Gradient/explanation oracle<br>Neural networks | 解释及梯度预言机提供强于普通预测的恢复能力。 | 未检索到 |

### 综述与阅读资源 (2)

| 年份¹ | 论文与 PDF | 发表状态 | 预言机 / 架构 | 恢复目标与边界 | 代码² |
|---|---|---|---|---|---|
| 2025 | [A Systematic Survey of Model Extraction Attacks and Defenses: State-of-the-Art and Perspectives](https://arxiv.org/abs/2508.15031) · [PDF](https://arxiv.org/pdf/2508.15031) | Preprint survey | Multiple<br>Multiple | 广义模型提取综述，也涵盖本仓库核心范围之外的替代模型窃取。 | [阅读清单，非攻击代码](https://github.com/kzhao5/ModelExtractionPapers) |
| 2025 | [A Survey on Model Extraction Attacks and Defenses for Large Language Models](https://arxiv.org/abs/2506.22521) · [PDF](https://arxiv.org/pdf/2506.22521) | Preprint survey | Multiple LLM APIs<br>LLM | LLM 提取及防御背景综述，不是精确恢复攻击。 | [阅读清单，非攻击代码](https://github.com/kzhao5/ModelExtractionPapers) |


## 研究项目追踪

- [CryptExtractNN](https://ai-lab-y.github.io/CryptExtractNN/)：AI-Lab-Y 的神经网络模型机密性研究项目，覆盖 Transformer、全连接网络（FCN）与卷积网络（CNN）。作为研究动态来源跟踪，不计入论文总数；单篇成果核验来源并去重后另行收录。

## 维护与贡献

图中只标有代表性的研究里程碑；若有改变某条分支边界的新证据，同步更新中英文模板内的 Mermaid 图和逐节点来源，不为常规收录或链接修订重画。每次有实质研究进展，先同步更新中英文顶部摘要，在倒序时间线首行写明新证据、访问条件、恢复对象及边界。若只是新增归档链接、核验全文或修正引用，在相应历史条目或来源审计中注明，不写成新的研究突破。提交标题说明具体进展；需要时在提交正文补充证据与限制。

在 [data/papers.json](data/papers.json) 中维护官方题名、作者、来源、发表状态、预言机、能力边界、代码来源及 PDF 指纹。正文修改[中文模板](docs/readme_zh.template.md)或[英文模板](docs/readme_en.template.md)，然后运行：

```console
python scripts/render_catalog.py
python scripts/render_catalog.py --check
python scripts/validate_catalog.py
python scripts/render_comparisons.py
python scripts/validate_comparisons.py --strict
python scripts/test_collection.py
```

明确标注预印本及课程报告，优先使用一手来源和作者代码。不将第三方实现或受版权保护的 PDF 直接打包到本仓库。本地 `ref` 可使用结构化目录中的文件名、官方 PDF 地址和哈希。论文宣称将开源，不代表已经公开可用。

## 声明

仅用于授权模型及系统上的学术研究与防御分析。收录不代表独立验证论文全部结论，也不构成对第三方服务开展攻击的授权。
