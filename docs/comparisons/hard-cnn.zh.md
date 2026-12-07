# 仅标签提取与 CNN/池化：逐阶段复杂度和实验边界

审阅日期：2026-09-30。覆盖目录 `data/papers.json` 中 Hard-Label Extraction 7 篇、CNN and Pooling 5 篇，共 12 篇。以下结论来自论文全文的方法、复杂度与实验章节；没有运行上游攻击代码。

## 阅读约定与版本

- **Q**：目标模型的 oracle 调用次数；**T**：离线算术/线性代数操作或论文报告的运行时间。双点数、临界点数、方程条数均不是 Q。使用已缓存法向量的“零额外查询”也不等于端到端零查询。
- **NR**：检查相关方法/复杂度/实验章节后，未找到该项独立、可引用的渐近式或数值；不是零，也不是证明不存在该成本。表中的“沿用”意味着必须计入上游成本，而非本阶段免费。
- 表达式保留每篇论文自己的作用域；`N`、`n` 在不同论文中可能分别是双点数、神经元数或查询数，不能跨行直接代入。
- 页码按所链接 PDF 的页序/论文印刷页；以章节、算法、公式和表号作为稳定定位。11 篇当前下载 PDF 的 SHA-256 与目录一致。**eprint-2026-1164 当前 PDF 已变为 50 页 NRC+ASV 版本，SHA-256 为 `a80f14261bed87930036dedfb95d89a2410db995d0becb930f6a256ba52bc7fe`，不同于目录原指纹**；以下明确使用本次取得的版本。
- **eprint-2024-1580 的目录匹配扩展版为 48 页**，已包含 §8 小型全黑盒端到端实验和 §9 架构推断。不能把较早版本“端到端留待未来”的描述直接套到该扩展版。

## 一、共享流程与真正发生变化的阶段

| 阶段 | 仅标签 MLP 的共同任务 | CNN 增加的任务 | 不能混同的结论 |
|---|---|---|---|
| A. 边界与双点/临界点获取 | 标签跳变定位决策边界，再寻找边界折点；重建两侧法向量/交空间 | 原始输出可直接差分找临界点；max pooling 还产生赢家切换点 | 一个点通常需要多次二分和法向量查询，点数不等于 Q |
| B. 层归属、筛选和聚类 | 排除已恢复层，判断多个交空间是否属于同一神经元 | 感受野定位、稀疏支撑筛选、平移关系和共享卷积核聚类 | 聚类提速是离线 T 的改进，未必降低采点 Q |
| C. 无符号签名/子空间 | 联立约束恢复权重与偏置的比例类 | 由稀疏向量还原核，或通过 PSP 内部差分直接解核 | 无符号签名、持久神经元 span、完整可执行网络不同 |
| D. 符号 | Future Toggle、freeze、SOE、normal alignment、cosine/projection | 共享通道符号同时影响全部空间位置；某些 max-pool 点给定向信息 | 局部投票偏好不保证所有符号均正确；剩余枚举仍可能指数级 |
| E. 偏置、输出层及合成 | 隐层偏置随签名；无 ReLU 输出层需另外解边界方程 | PSP 消去共享偏置，因此通常还需 RPCP；尺度吸收与层剥离 | 最后线性系统能快速求解，不代表收集满秩方程便宜 |
| F. 架构 | 仅部分工作解除已知结构假设 | 核大小、步长、padding、通道数、池化类型/窗口/步长 | 几何架构恢复继承上游参数可恢复性与点可观察性假设 |

**可直接比较的两条主线**：
1. 2024/1580 的几何双点流水线 → 2026/1164 的 NRC/ASV 聚类加速，改变 B/C，不能宣称同等比例降低总 Q。
2. 2025/1118、2609.18751、2609.21941 主要改变 D/E；其中 2609.21941 明确复用交空间，使符号阶段零额外 Q，但总体查询仍由 A 主导。

## 二、仅标签提取（7 篇）

### 1. eprint-2024-1403 — Hard-Label Cryptanalytic Extraction of Neural Network Models

[全文](https://eprint.iacr.org/2024/1403.pdf)，§2.2、§4–6、§7 Tables 1–2、Appendix B（PDF pp.27–28）。

- **适用性**：已知 ReLU 全连接结构、任意实数输入、标量 logit 的二分类标签。目标是正尺度意义下的输出函数恢复，不是从标签唯一确定绝对 logit 尺度。
- **A/B**：采集决策边界点，再每点补充 `d₀−1` 个边界点以恢复其局部仿射变换。Appendix B 令隐藏神经元总数 `n=Σᵢdᵢ`、隐藏层数 `k`、二分精度 `ϵ`，采样预算 `c_n 2^n`；作者给出 **Q=O(d₀ 2^n log(1/ϵ))**。这里 n 是神经元数，不是参数数。
- **C/D/E**：从 `N≤c_n2^n` 个不同局部仿射变换中分配 `n+1` 个，候选数约 `N^(n+1)`；每候选还猜 `k` 个符号，解 `n+2−d₁` 个线性系统。作者的简化计算计数为 **O(n·2^(n²+n+k))**，忽略各线性系统大小差异，不能标成完整 bit complexity。
- **实验边界**：Table 1 的 100,489 参数模型是 `25120-4-1`，不是十万隐藏神经元网络；精度 `10^-16` 时 Q=`2^26.67`、PMR=100%。两隐层示例每层仅 2 个神经元。论文称单核数小时；具体 CPU 和逐阶段实测时间 NR。
- **结论**：本篇自己的 Appendix B 对一般 n 给出指数采样/计算预算。后来论文将它概括为“多项式查询、指数时间”时，不能代替本篇明确的复杂度式及其作用域。

### 2. eprint-2024-1580 — Polynomial Time Cryptanalytic Extraction…（扩展版）

[全文](https://eprint.iacr.org/2024/1580.pdf)，§4–6（双点/签名/符号）、§7（CIFAR 概念验证）、§8 Tables 4–5（小型端到端）、§9.1–9.2（复杂度与持久神经元）。

- **A**：沿决策边界找 dual point，建立两侧决策超平面及交空间；总 oracle 复杂度没有统一具体指数式，作者称含输入维度与精度相关多项式因子。不能把下面的双点样本量当 Q。
- **B/C**：Q_dp 个双点的朴素聚类需 **O(Q_dp²) 次 consistency test**，每次包含相关层维度上的多项式线性代数；统一交空间恢复签名。该数量是测试次数，不是完整运行时间公式。
- **D/E**：Future Toggle 边界游走投票；输出层单独利用决策边界方程。各阶段统一 oracle Big-O NR。
- **F**：§9 均匀双点假设下，已知宽度 d 的收集量 **O(d log d)**；未知宽度保守自适应停止为 **O(d²(log d+log(1/δ)))** 双点，失败概率控制 δ。这不是无条件 oracle Q 上界。
- **大模型证据**：§7 的 `3072-256×3-64-10`、832 隐藏神经元 CIFAR-10 实验省略大规模聚类计时并用符号梯度辅助；签名约16小时、符号约8.5小时（256核/GPU支持），不能当全黑盒端到端结果。
- **扩展版新增实证**：§8 随机未训练 `32-32-32-32-10`，6,880 双点采集 Q=`2.02×10^7`，总 Q=`3.97×10^7`，32核机74秒；96/96签名和符号，含已恢复前缀及额外精化，最大层相对误差 `4×10^-14`。100,000随机输入及边界两侧测试标签一致。这是小型端到端结果，不是上述 CIFAR 实验升级成全黑盒。
- **限制**：§9.2 明确承认近死/持久神经元破坏均匀假设，可能使采点随深度指数增长；跨层等价表示也不保证唯一原参数。

### 3. eprint-2025-1118 — Extracting Some Layers…

[全文](https://eprint.iacr.org/2025/1118.pdf)，§3.2–3.3（输出层），§4.2–4.3（freeze/SOE），§5/Table 1。

- **新阶段**：D 的 contractive-enough sign recovery 和 E 的输出层，不重做 A/B/C 全流程。前面层及目标无符号签名已恢复是前提。
- 令 dᵢ 为目标层宽，`q_T,t_T` 为一个 transition point 的查询/时间成本，`t₁` 为相应线性代数成本。**整层 freeze：Q=dᵢ(q_T+2)，T=dᵢ(t_T+t₁)**。要求第一层满行秩；深层前缀局部映射秩至少 dᵢ 且扰动不切换已恢复神经元，不能只检查名义层宽是否递减。
- **整层 SOE：Q=(dᵢ+1)q_T，T=(dᵢ+1)t_T+t₁**；若上游已给边界法向量 m，新增 Q=0，只需伪逆与矩阵向量乘。不是全过程零查询。
- **输出层**：采集 transition point 建齐次方程，固定不可辨识规范后解线性系统；具体总 Q Big-O NR（作者给 polynomial）。`d_r` 输入、K输出时实验采用的最大秩 `K(d_r+1)−(d_r+2)`，体现共同平移/尺度自由度。
- **实验**：CIFAR `3072-256×3-64-10`，假设隐层已恢复，输出层建方程6.5小时、求解不足1秒；5,000个 `U(-1,1)` 输入标签全一致。第一层 freeze 33.41秒，SOE重建法向量358.27秒，复用 m 不足1秒。更收缩模型 `3072-1000-350-100-30-10` 的四层 SOE（已有m）0.50/0.30/0.23/0.22秒，但输出层建方程约13小时。不是完整攻击13小时；硬件型号 NR。

### 4. eprint-2025-1868 — Is the Hard-Label…Really Polynomial?

[全文](https://eprint.iacr.org/2025/1868.pdf)，Definition 5、§4.2–4.4/Theorem 1、§5.1–5.3、§6。

- **作用**：修正可观察性/可辨识性假设，并给跨层 signature/span recovery；不是简单替换一个符号算法。
- **A 的障碍**：定义相对输入分布的 ε-dead/ε-persistent；查询预算 N 下 ε<1/N 的切换通常不可见。§4.2 是训练网络上切换概率随深度下降的实证及其对现有采样算法的后果，不应升格为所有自适应算法的通用指数下界。
- **B/C 新方法**：联合一致性用广义特征值问题；先找高置信二元/三元组再逐一扩张。§5.1 报告初始三元搜索 **O(n³)**（n为候选交空间数量）；每次广义特征值计算与同规模普通特征值问题理论阶相同，完整矩阵维度展开式及全流程 Q/T NR。
- **D/E**：一个持久神经元可恢复方向；多个通常只恢复 span，不能辨识原基。等价模型移除这些 ReLU，把线性贡献和偏置吸入下一层，因此不是“成功恢复每个原始 sign/bias”。
- **实验**：20层、每层256宽的 MNIST/FMNIST 模型用于切换稀少现象；跨层验证在宽64/128/256模型第4层分别1/2/13个持久神经元，以第5层交空间恢复，最大主夹角约 `10^-8`。这属于局部 span 验证，不是20层完整端到端提取的查询/运行时间。
- **正确性边界**：n个 ε-persistent 与m个 ε-dead 同时保持分类时，作者用 union bound 给概率至少 `1−(n+m)ε`；遇到相反激活状态可能不等价。§6还明确指出交点无噪声是假设，现实数值误差和深度累积未解决。

### 5. eprint-2026-1164 — Algebraic Cryptanalytic Extraction…（当前 NRC+ASV 版）

[全文](https://eprint.iacr.org/2026/1164.pdf)，§3.2 Eq.(18)，§4.4–4.5（pp.18–20），§5，§6，Tables 1–3。本篇 PDF 发生版本漂移，见首节。

- 令 n=已采集双点数，d=`d^(k)`=本篇目标维度。原 rank-check 聚类为 **T=O(n²d³)**。
- **B 预处理**：每点局部线性求解 O(d³)，总 O(nd³)。NRC对四个法向量做小秩检查；ASV做内积，每次匹配 O(d)。匹配最坏 O(n²d)；在点均匀分布于 d 个簇的分析下平均 O(nd²)。因此**含预处理平均 O(nd³+nd²)，最坏 O(nd³+n²d)**。只写 O(nd³) 而省平均假设不严谨。
- **Q**：复用 A 中记录的法向量，B 新增 Q=0；false-negative 时可能补采更多双点。§4.5的深层实例需约1.2倍点以保持覆盖，因此不能说总查询不增。
- **CNN**：max-pool kernel-centric ASV 结合共享核做 C；论文主要实验仍是签名，不是已证明所有sign/bias/输出层均恢复。
- **实证**：64-64×4-10 的 F1 0.05小时/Q=`2^24.30`（原法0.92小时），F2 4.22小时/Q=`2^30.76`，F3只恢复26/64签名。原法 F2≈1478.55小时是以小子集耗时外推，不能写成完整实测。max-pool LeNet-5 卷积块12.65小时/Q=`2^30.96`；大 `3072-256×3-64-10` 表为 partial-black-box，F2仅238/256。硬件 RTX5080 16GB。
- **公平性**：同表借用的 average-pool LeNet和raw-output max-pool LeNet结果具有不同池化/预言机，不能据该表直接得统一倍率。

### 6. arxiv-2609.18751 — Normal Alignment

[全文](https://arxiv.org/pdf/2609.18751)，§2.2、§4 Propositions 1–5、§5 Proposition 6、§6/Table 1及Appendix A。

- **专攻D**：双点、法向量、目标无符号权重/偏置和正确前缀已给定。将两侧投影法向量与目标签名对齐，并以 eSOE 联合恢复；A/B/C不是本篇的新端到端成本。
- **理论**：单点成功偏好依赖 §4 的后缀系数分布/投影假设；eSOE Proposition 6 要求删除集合确实不活跃、活跃后缀系数非零、拼接矩阵秩 `|U|−1`，才得到相应多项式符号恢复。正文没有可直接引用的整网 oracle 指数公式，记 NR。
- **复用与回退**：普通alignment可复用已有法向量；eSOE扩展还需兼容 transition points（同类别对、相同目标层及以后激活状态），不能一概写零额外 Q。低置信符号或错误列删除可触发 exhaustive fallback，不能凭 Table 1 的“poly”宣称无条件最坏多项式。
- **实验**：CIFAR `192-64×8-10` 512/512 signs，MNIST `64-96×3-32-10` 320/320；每神经元200尝试双点。CIFAR法向量由真参数得到，Q=`2^31.13`是估算；MNIST Q=`2^28.71`为实际仅标签调用，运行时间分别约 `2^10.73`、`2^11.20` 秒。另一个 `3072-256×3-64-10` 恢复832/832符号约1h43m、8核CPU且无神经元级并行，仍使用精确法向量的概念验证。
- **结论**：完整符号恢复不等于完整可执行模型提取；也不能把不同硬件/白盒辅助的8.5h基线当严格同机端到端speedup。

### 7. arxiv-2609.21941 — End-to-End Hard-Label…Efficient Sign Recovery

[全文](https://arxiv.org/pdf/2609.21941v1)，§3（cosine/projection），§4.1–4.3/Table 3，Appendix H。

- **A/B/C**：先收集交空间；签名流程增加伪一致性组筛除、unreachable weights处理。D 使用这些交空间的法向量、竞争签名及前缀投影，不游走寻找future toggle。
- **D 的可比优势**：直接/加权 cosine 与投影法，**符号阶段新增Q=0**（已有交空间及签名）。Proposition 1 的确定性判别要求候选包含所有活跃竞争神经元、竞争span秩小于前缀映射秩、目标不完全落入竞争span；其他情况用统计判别及span-violation纠错。整网T或Q的统一渐近展开 NR，不能由“高效”自动推得某固定多项式阶。
- **端到端实验**：MNIST/FMNIST `784-16×4-10` 和 `784-16×6-10`；分别先采20,000和400,000交空间。总Q：MNIST四层 `2^32.31`、六层`2^36.62`；FMNIST四层`2^32.30`、六层`2^36.62`。大头是预收集；不是表中单层约 `2^17` 查询的总和就算整网预算。
- **计时口径**：Table 3 单列signature/sign阶段；MNIST六层分别1h05m36s/26m34s，FMNIST六层47m04s/30m16s。交空间收集wall time和硬件型号 NR，故不要把二者相加标“端到端总耗时”。
- **保真/边界**：100,000个标准高斯输入标签一致率依次98.477%、99.948%、100.000%、99.744%，不是MNIST测试集准确率。实验排除死/几乎死（高斯下激活≤1%）神经元，未识别到持久神经元、没有测试其恢复；已恢复签名最大L2误差 `9.34×10^-6`。

## 三、CNN 与池化（5 篇）

### 8. eprint-2026-139 — Cryptanalytic Extraction of Convolutional Neural Networks

[全文](https://eprint.iacr.org/2026/139.pdf)，§3.3 Algorithm 1/Eq.(10)、§3.4/Eq.(11)、§4.2 Tables 1–2。

- **模型/改变点**：已知结构、top-1、平均池化；BTTB表示把卷积映为稀疏FC层。新工作集中 B/C：kernel-centric clustering、共享核覆盖、SVD/协方差加速。
- **B**：n个候选点，目标m簇、每簇够N点就停；每个种子至多扫描当前点集，避开全神经元全对比。论文称单次搜索线性，但完整流程还乘簇数、rank test成本及refinement；完整统一T式 NR，不能将整网写 O(n)。
- **覆盖条件**：Eq.(10)给均匀核采样下 `m≥C_out[ln C_out+(r−1)ln ln C_out+ln(1/δ)]` 的作者coupon-collector设计式。实践用r=3、δ=.02；作者明确非均匀采样下98%只是名义指导，非保证。
- **C**：n×p数据矩阵高样本情形改为 `DᵀD` 的p×p特征分解，并分块累积；这是内存/离线计算优化，不改变获取点的黑盒成本。D/E完整符号、输出层独立公式/端到端证据 NR。
- **实验口径**：Table 1 标题为Single-Layer Signature Recovery，Table 2注释说明粗体目标单层；LeNet-5平均池化目标层Q=`2^32.34`，误差`2^-17.75`，时间 `2^19.39` 秒（约190.84小时）来自单层签名结果。最多 `2^9.26` speedup含外推基线；不能写成整网端到端LeNet全部恢复。硬件Intel i7、16GB、RTX3060。

### 9. eprint-2026-241 — Algebraic Attack…Max Pooling

[全文](https://eprint.iacr.org/2026/241.pdf)，§4（RPCP）、§5（PSP内部差分）、§6/Table 2、§7、Supplement C.1/Table 3（PDF p.49）。

- **预言机**：原始实值输出，不能迁移为top-1。采点区分 ReLU-pooling critical point（RPCP）与 pooling selection point（PSP）。
- **B/C**：RPCP依靠模式匹配恢复局部签名；PSP通过同池化窗两位置之差构造核线性系统。RPCP直接方程有 `d^(k)` 变量；PSP核系统仅 `l_c` 个变量，`d^(k)≫l_c`。论文给polynomial声称，但检查§4–7后，阶段完整Q/T的Big-O展开 NR；不得自行补写“采点O(n)、求解O(n³)”当作者定理。
- **D/E**：PSP对共享bias不泄漏，至少再需每核一个RPCP恢复bias并定向。RPCP稀少仍是潜在瓶颈；不能把PSP签名成功等同全参数成功。§6.1第二层10,000点中RPCP仅15个、PSP1548个，显示观测分布差异。
- **实验区分**：LeNet卷积块2572参数：Q=`2^27.29`、时间`2^17.21`秒、最大参数误差`2^-27.31`；这是卷积块。Reduced LeNet `400-20-10` 全网络10,772参数：Q=`2^27.65`、`2^17.38`秒、误差`2^-27.14`。Full LeNet 61,706参数行：Q=`2^27.31`、`2^18.46`秒，脚注限定“完整卷积块+FC第一层93.33%权重”，受dead/persistent影响，不能称Full LeNet全部恢复。多数实验RTX5080 16GB。

### 10. eprint-2026-464 — Model Extraction…Max-Pooling

[全文](https://eprint.iacr.org/2026/464.pdf)，§3–5、§6 Tables 2–8（PDF pp.29–34）。

- **A/B/C**：原始输出/soft-label差分观测；将max pooling作为ReLU推广，临界点揭示两个卷积神经元之差，通过局部结构识别位移并还原核。有效感受野ERF与卷积感受野CRF用于定位层/空间位置、排除不安全CP，减少方程未知量及存储。
- **D/E**：池化结构可提供部分定向信息；未紧接pool的Conv.2沿用Neuron Wiggle；bias仍需ReLU临界点。相关阶段完整Q/T Big-O NR；实验的CP计数和float64查询结果存储量不能误标实际oracle调用总数。
- **实证**：Intel i7-14700F；CIFAR10小VGG式4卷积层，通道4/8/8/16。Table 4是逐层提取且假设前层已恢复。Conv.1用44 CP恢复4/4核全部权重和sign；Conv.2有1个always-off，恢复7/8核、7/7sign。10,000 CP时Conv.3平均权重恢复99.49%、8/8sign，Conv.4平均98.52%、11/12已发现核sign；总16核中4个always-off。不是全网100%恢复。
- **定位收益**：Table 6每个已定位CP的内存减少75.40%–93.80%、运行时间减少73.73%–93.36%，只比较同求解器的局部系统，不是全攻击Q下降该百分比。最深层更多点新发现几乎死核会降低平均恢复率，所以不同预算不可只看平均值排名。

### 11. eprint-2026-902 — End-to-End Polynomial-Time…Hard-Label CNN

[全文](https://eprint.iacr.org/2026/902.pdf)，§IV-C–G/Eqs.(36)–(41)、§V Tables III–VIII、§VI与Appendix B。

- **边界**：已知架构、确定性ReLU CNN、平均池化；max pooling、未知结构、residual等不在范围。通道符号保留正确候选且候选数量受控是关键条件，不是标题的自动结论。
- **A**：L层、最大每层路径预算m_max（已含channel×spatial multiplicity）、κ维子空间、精度ε：**Q_dual=O(L m_max κ log(1/ε))**，Eq.(36)。`T_dual`在原文虽用T命名，实际是query count；m_max是算法分配的预算，不是无条件保证所有神经元被发现的上界。
- **C**：每通道m×p约束矩阵，`p=C_in k²`，SVD **T=O(min(m,p)²max(m,p))**；仅当m≈p且条件良好时简化为每通道O(p³)、总 **O(L_conv C_max p³)**。
- **D**：Eq.(38)为 `O(Σ C_out^(i) n_patches^(i) m_vote + Σ B_i V_i)`；B_i为保留sign候选数，V_i为一次下层SVGR/最终FC残差验证成本。两个和分别包含投票探测与候选验证，不应当成纯查询式。未筛选的sign空间仍 `2^|C_low|`；仅B_i被多项式控制才有相应poly结论。
- **E**：每输出N_FC×d最小二乘 O(N_FC d²)，若N_FC≈d则总K类 **O(Kd³)**。注意原文Eq.(40)把查询驱动与计算驱动成本相加是流水线成本描述；跨论文应分别列(Q,T)，不可把一次远程调用视作一次FLOP。
- **实证**：RTX4090；1D MNIST Conv(8-8-4)-FC10，总Q=2,371,020，其中采双点2,363,020（99.6%），sign 8,000；保留组合8/2/4，最终21/21sign。2D variants Q=.39M/.76M/1.54M，RGB LeNet(6-16-120)≈4.03M；**RGB查询是按测得单位查询率×8,662可恢复单元缩放估算**，不能记为完整实际计数。各行报告100%测试prediction fidelity而非全输入等价；目标为受控研究CNN。独立阶段wall time NR。

### 12. arxiv-2609.27427 — Unknown-Architecture and Feedback-Agnostic CNN

[全文](https://arxiv.org/pdf/2609.27427v1)，§4（架构恢复成本）、§5–8（几何判别）、§9（实验）。

- **专攻F并复用A–E**：已恢复稀疏向量的几何给layer type/kernel size/stride；数值一致性给padding/channel；重复块/差分结构给pool type/window/stride。raw-output与hard-label只是上游获得向量的方法不同，非绕过hard-label可观察性困难。
- **复杂度**：§4称少量RPCP/PSP的定性几何足以架构识别，额外query成本相对核参数数 `(k^(L))²` 为常数；§9说明所用查询属于参数恢复已用查询的子集。它不是整网O(1) Q，也没证明对所有稀有点分布统一常数。全部几何处理的统一算术Big-O NR；继承上游满秩、采点与签名恢复假设。
- **实证**：双Xeon Gold5318Y@2.10GHz、503GB。两卷积 `(2+1)/(2+2)`（后者LeNet变体）搭配已有raw/hard攻击；raw `(2+1)`总参数恢复 Q=`2^20.48`、27.31秒，架构阶段涉及其子集Q=`2^17.71`、24.08秒，不能相加重复计费。
- **较复杂展示**：三卷积混合NoPool/AvgPool/MaxPool、核3/5/3、stride1/1/2，逐层raw-output，每层固定700 CP。是未知结构几何可行性展示，不是三卷积全黑盒hard-label端到端。全部其他组合的数值结果论文称在仓库，正文未逐一给，记NR而不估填。

## 四、总括：如何公平地引用这些结果

1. **“多项式”必须连同条件引用**：双点分布、最低切换概率、满秩/非退化、正确前缀、可控空间、正确sign候选保留以及实数精度。其中任意一项缺失，都可能改变成功率、Q或T。
2. **死神经元不等于持久神经元**：真always-off可从函数等价模型去掉；always-on仍传线性信息，遗漏会污染后续层。近死/近持久是输入分布和查询预算相关陈述，不是对全域不可辨识的证明。
3. **总 Q 与阶段 T 分开呈现**：尤其ASV/NRC的聚类时间、normal/cosine sign的零额外查询、architecture的共享查询，以及902的混合成本式。建议报告三元组 `(oracle Q, offline operations, wall time+hardware)`。
4. **模型名称不是等价实验设置**：LeNet可能是average/max pooling、两卷积块/完整CNN、训练/受控目标、raw/top1。必须同时保留网络尺寸、恢复层范围、point budget、oracle和dead/persistent处理。
5. **Fidelity不同口径分别保存**：测试集标签一致、标准高斯标签一致、逐层参数误差、最大输出误差界、signature L2误差和span主夹角不能互相替代。采样100%不等于全输入认证等价。
6. **当前证据的实质进步**：已有小型MLP全黑盒端到端（1580扩展版、21941）、受控平均池化CNN端到端（902），以及raw-output max-pool reduced CNN端到端（241）；不能再笼统说“都只有局部实验”。也不能把这些结果扩大到任意深层CNN或任意hard-label max-pooling全网。


## eprint-2026-2723 — Distill and Conquer: Cryptanalytic Extraction of Local Rules in the Hard-Label Setting

- **oracle/目标：** 受害模型只返回 top-1 标签；学生模型通过受害标签训练，随后使用**学生模型自身梯度**提出局部方向。最终恢复对象是经过受害标签验证的局部 class-pair rule，不是受害权重、完整架构或全局等价网络。
- **在线预算：** 学生准备完成后，digits MLP 的单次尝试中位数为 **118 victim-label queries**，Direct 基线为 **246**；该数字不包含此前学生训练成本。
- **完整会话：** Fashion-MNIST 在 **320,000 victim calls** 上限下，计入准备与失败后，已接受局部规则数量为 Direct 的 **2.03–2.23×**。这是规则产出率，不是参数恢复率。
- **边界：** 论文还报告学生模型上的水印/触发实验；这些属于学生行为验证，不能改写成受害模型参数恢复。
- **PDF：** 本轮核对官方 ePrint 元数据/摘要，但执行环境未取得原始 PDF 字节；目录显式记录 verification=pending，不补造页数、bytes 或 SHA-256。

## eprint-2026-3110

- **书目信息**：SPEAR: End-to-End Exact Extraction of Deep Convolutional Neural Networks Assisted by Distillation。Yijie Liu and Fengwei Wang and Hui Zhu and Liu Zhang and Duo Xu and Yi Deng and Hui Li；IACR lists Xidian University for five authors and leaves Liu Zhang and Yi Deng affiliations blank。IACR: 2026-11-29 received; 2026-12-01 approved。
- **核对结论**：用蒸馏辅助原始 logits 下的 CNN 端到端提取，报告高精度参数匹配；6 层模型计入蒸馏后仍为 7.99 倍提速。不是硬标签结果或逐位相等证明。
- **范围与条件**：Raw logit access and disclosed experimental architectures. Distilled proxy is an aid rather than the object reported as recovered. Compare budgets with and without target calls for distillation.
- **全文证据**：[15 页 PDF](https://opencryptology.org/2026/3110.pdf)；SHA-256 `524da59aeb97fa3d2de95699b81584fd9a0ea6be350c85bf4b7db80b6b2a63bf`。未独立复现。
