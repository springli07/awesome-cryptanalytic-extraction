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

**更新于 {{DATE}} · {{COUNT}} 篇独立文献 · 13 类。** 包含预印本、明确单列的相关理论、两篇综述及一篇课程报告。已广泛检索并核对来源，但不宣称覆盖所有模型窃取论文。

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

{{CATALOG}}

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
