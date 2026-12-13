<p align="center">
  <img src="assets/taxonomy.png" alt="神经网络与分组密码的结构类比" width="100%">
</p>

# Awesome Cryptanalytic Extraction

**神经网络密码分析提取**专题目录：结构与参数恢复、源码、可行性边界及防御。

[English](README.md) · [九月进展](docs/progress-2026-09.md) · [十月进展](docs/progress-2026-10.md) · [十一月进展](docs/progress-2026-11.md) · [检索审计](docs/search-audit-2026-11-11.md) · [BibTeX](bib/cryptanalytic_extraction.bib) · [结构化目录](data/papers.json) · [阶段对比](docs/comparison_zh.md) · [原代码统一入口](code/README_zh-CN.md)

**更新于 {{DATE}} · {{COUNT}} 篇独立文献 · 13 类。** 包含预印本、明确单列的相关理论、两篇综述及一篇课程报告。已广泛检索并核对来源，但不宣称覆盖所有模型窃取论文。

## 近期进展

**来源状态：** ePrint 2026/1025 已于 9 月 19 日撤回，2026/2127 已于 10 月 1 日撤回；均作为历史记录保留。对比覆盖 {{COUNT}} 条记录，分别记录阶段成本、预言机假设及实验范围。

- **12 月 12 日检索：** 已收录的 [GPT-2 small 研究](https://arxiv.org/abs/2612.10948v1)补记 [IACR ePrint 2026/3243](https://eprint.iacr.org/2026/3243) 官方归档链接。同一篇，不增加计数，也不据此认定正文有修订。[来源核验](docs/search-audit-2026-12-12.md)。

- **12 月 11 日检索：** 新增 [Pythia-14M 主干的原生 FP32 参数恢复](https://arxiv.org/abs/2612.13092v1)。六层预训练主干是近似恢复，依赖普通文本 API 不提供的连续向量接口；24 层结果来自合成模型。[范围与来源核验](docs/search-audit-2026-12-11.md)。

- **12 月 10 日检索：** 新增强访问条件下的 [GPT-2 small 规范等价参数恢复](https://arxiv.org/abs/2612.10948v1)，并将此前已列链接的[分段线性网络硬标签研究](https://eprint.iacr.org/2026/3206)核验全文后纳入正式目录。[范围与来源核验](docs/search-audit-2026-12-10.md)。

- **12 月 8 日监测：** 两篇此前只列链接的预印本已核对全文并纳入正式目录：[GELU 硬标签端到端提取](https://eprint.iacr.org/2026/3167)与[有前缀条件的 ReLU 签名恢复](https://eprint.iacr.org/2026/3171)。后者使用原始数值输出，假定此前各层已精确恢复。[来源核验](docs/search-audit-2026-12-08.md)。

- **12 月 7 日检索**：新增[低精度全连接 ReLU](https://arxiv.org/abs/2612.07540v1)、[Gemma 读出子空间](https://arxiv.org/abs/2612.04026v1)及 [SPEAR](https://eprint.iacr.org/2026/3110)；单个完整 Transformer 块论文改题，在原条目更新。见[检索范围与证据](docs/search-audit-2026-12-07.md)。

- **12 月 2 日更新**新增两篇 Transformer 预印本。[多层 Transformer 提取](https://eprint.iacr.org/2026/3082)通过高精度最终残差向量研究小型合成解码器的等价恢复。[完整单个 Transformer 块提取](https://eprint.iacr.org/2026/3107)覆盖四种原生浮点精度。[arXiv:2611.39341](https://arxiv.org/abs/2611.39341)是单块论文的另一发布入口。[实验结果、假设和 PDF 版本](docs/comparisons/architecture.zh.md#14-eprint-2026-3082)。

- **11 月 11 日监测：** 新增 [Normal-Jet Masking](https://eprint.iacr.org/2026/2722)（无需重训练、针对共享证据获取阶段的防御）、[Distill and Conquer](https://eprint.iacr.org/2026/2723)（恢复经验证的硬标签局部规则，而非受害模型参数）以及 [SimBreak](https://eprint.iacr.org/2026/2778)（对 TraintoDefend 的适应性评估，在六个受保护 MNIST FCN 上恢复第一层签名）。三者都不是新的无条件完整网络提取结果。由于本轮无法取得三篇论文的原始 PDF 字节，其二进制指纹均明确标为 pending。[检索审计](docs/search-audit-2026-11-11.md)。

- **10 月 28 日监测补查：** 补入八月提交、九月修订的 [Curvature Cryptanalysis](https://arxiv.org/abs/2608.28843) 预印本：直接查询 GELU/SiLU FFN 模块，估计首层方向，再拟合替换该模块；分类器实验保留其余原模型参数，不是完整 Transformer 提取。已有 [ePrint 2024/1580](https://eprint.iacr.org/2024/1580) 补记 [Journal of Cryptology 正式发表](https://doi.org/10.1007/s00145-026-09586-5)，不新增计数。已有 RNN 条目更正为官方现题 *Beyond Feedforward Networks: Cryptanalytic Extraction of RNNs*。[检索覆盖、去重与限制](docs/search-audit-2026-10-28-followup.md)。

- **10 月 28 日核对：** 新增 [Beyond Scalar Probes](https://arxiv.org/abs/2609.35487) 的向量输出签名估计及 [Extraction meets Distillation](https://arxiv.org/abs/2610.33671) 的内部信息辅助部分恢复与重建。后者使用额外内部信息，两者均不确立新的完整黑盒参数攻击。已有记录补入 ePrint [2097](https://eprint.iacr.org/2026/2097)、[2095](https://eprint.iacr.org/2026/2095)、[2061](https://eprint.iacr.org/2026/2061) 别名，并明确未知架构 MLP 的 v2 内容。[一手来源审计](docs/search-audit-2026-10-28.md)。

- **9 月 30 日更新：** 新增[有限架构知识（10 月 1 日撤回）](https://eprint.iacr.org/2026/2127)、[端到端硬标签提取](https://arxiv.org/abs/2609.21941)和[未知架构 CNN](https://arxiv.org/abs/2609.27427)三篇预印本。已有 arXiv:2609.14379 仅计一次；ePrint 2026/2161 作为别名，不新增计数。[来源审计与边界](docs/update-2026-09-30.md)。

- **9 月 18 日更新：** 新增仅标签符号恢复论文 [Normal Alignment](https://arxiv.org/abs/2609.18751)，更新 [ePrint 2026/848](https://eprint.iacr.org/2026/848)，后者现题为 *Cryptanalytic Extraction of Neural Networks for Privacy-Preserving Machine Learning*。这是 1 篇新增和 1 篇重大修订，不重复计数。[结果、代码状态及边界](docs/update-2026-09-18.md)。

- **未知结构：** [猜测确定法](https://arxiv.org/abs/2609.14379)与[有限知识历史方案（已撤回）](https://eprint.iacr.org/2026/2127)在不同先验下处理 ReLU 全连接网络；[CNN 空间几何](https://arxiv.org/abs/2609.27427)将架构恢复扩展到研究的卷积/池化网络，并继承参数攻击的假设。尚不代表任意混合网络或 Transformer 恢复。
- **数值可行性：** [有限精度误差分析](https://eprint.iacr.org/2026/1943)研究提取原语的数值误差；[输出舍入报告](https://65610.csail.mit.edu/2026/reports/cryptanalytic_nn_extract.pdf)评价适应舍入后的攻击。二者均不能给出所有网络通用的安全精度阈值。
- **超越 ReLU MLP：** 已纳入 [softmax 注意力](https://eprint.iacr.org/2026/1678)、[多头注意力查询学习](https://arxiv.org/abs/2608.03294)、[孤立 GLU 模块](https://arxiv.org/abs/2608.06631)、RNN、GNN、CNN 池化及光滑激活。模块级恢复不是完整 LLM 提取。
- **仅标签的进展与限制：** [代数签名](https://eprint.iacr.org/2026/1164)已包含 max-pooling CNN 实验；[跨层提取与多项式性分析](https://eprint.iacr.org/2025/1868)指出持久及死亡神经元问题。签名、符号及端到端可执行模型恢复必须分别陈述。

## 已核验 IACR 记录及摘要，尚未核对全文

以下两篇预印本均于 2026 年 12 月 12 日在 ePrint 获准公开，暂不计入结构化目录和对比表。[来源核验](docs/search-audit-2026-12-13.md)。

- [End-to-End Cryptanalytic Extraction of Privacy-Preserving Neural Networks](https://eprint.iacr.org/2026/3275)｜Jaeseung Baek（韩国科学技术院），Dongwon Lee、Yongsoo Song（首尔大学）。摘要报告了带概率截断的定点全连接 ReLU 网络在 MPC 设置下的恢复实验，接口返回完整 logits。成功试验中的权重精确恢复不等于偏置也精确；这不是硬标签结果。
- [Cryptanalytic Extraction of Mixture-of-Experts Neural Networks](https://eprint.iacr.org/2026/3260)｜Wen Zhang、Bingsheng Zhang、Kui Ren（浙江大学）。摘要报告了 MNIST 上单层和多层混合专家网络的参数恢复实验，涉及原始 logits 与硬标签设置；这不等于已提取部署中的 MoE 大语言模型。

## 范围与阅读路径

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

## 更新后的开放问题

- **一般未知结构：** 已研究的 ReLU 全连接与卷积/池化模型已有架构恢复结果；混合算子、残差路径、弱规模先验及模块组合仍需独立证据。
- **仅标签 max-pooling：** 已有相关实验，不能笼统称尚无结果；需要超越小规模签名演示，评估全层、符号、偏置、池化赢家切换与事件可观测性。
- **实际精度与代价：** 同时评估条件数、查询预算、限流、拒答和概率截断，不把实数运算模型中的多项式性等同于低成本提取。
- **可辨识性：** 明确死亡/持久神经元、等价参数化及规范化。某一参数表示恢复失败不自动构成安全性。
- **适应性防御：** 固定效用与攻击预算评价训练正则化、输出修改和适应性攻击，小模型实验不能建立普遍安全结论。
- **模块组合：** 注意力、输出投影或孤立 GLU 的恢复，不代表经普通 token API 可以恢复它们组成的整个网络。

## 研究项目追踪

- [CryptExtractNN](https://ai-lab-y.github.io/CryptExtractNN/)：AI-Lab-Y 的神经网络模型机密性研究项目，覆盖 Transformer、全连接网络（FCN）与卷积网络（CNN）。作为研究动态来源跟踪，不计入论文总数；单篇成果核验来源并去重后另行收录。

## 维护与贡献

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
