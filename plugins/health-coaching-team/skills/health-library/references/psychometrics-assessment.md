---
name: 心理测量与评估参考
description: 面向临床与研究场景的心理测量与评估知识速查：信效度与常模标准分、MMPI/MBTI/16PF/NEO-PI 等客观人格测验、罗夏与TAT 投射技术、PHQ-9/GAD-7/PSQI 等临床量表、行为医学量表、施测与解释规范及量表选择决策树。
---

# 心理测量与评估参考（Psychometrics & Assessment Reference）

> **使用说明**
> - 本文件为**自包含参考文档**，提炼自本地书库的测量学标准、判读规则与量表条目，**不含书籍原文**。
> - 数值后标注来源：`（书名, p.页码）`。页码为书库 PDF 物理页码。
> - 检索不到可靠来源的条目一律标注 **「需查证」**（完整清单见 §8），绝不臆造页码。
> - 术语中英对照；面向具备心理学/医学基础的专业读者。
> - ⚠️ 书库心理测量域中 4 本中文手册（王孟成/刘拓、戴晓阳、张作记）**无 PDF 文本层**，本文件出处改用 `personality/` 目录下有文本层的权威英文著作；无页码信息者仅标书名。

---

## 1. 测量学基本概念

### 1.1 经典测验理论（Classical Test Theory, CTT）与项目反应理论（IRT）

**CTT 核心方程**：`观测分 = 真分数 + 误差`（Observed Score = True Score + Error）。真分数指被试在「全部相关内容均被测到、无限次施测、无练习与疲劳影响」条件下应得的分数；误差与真分数及其他变量不相关，正态分布于真分数两侧，多次施测的平均误差期望为 0（Handbook of Psychology Vol 10, p.67）。

| 概念 | 定义与要点 | 来源 |
|---|---|---|
| 内部一致性信度 | 等于**真分数方差 / 观测分方差**，为随机误差的函数 | (Handbook of Psychology Vol 10, p.67) |
| 效度 | 取决于**非随机误差**；系统性误差损害效度 | (Handbook of Psychology Vol 10, p.67) |
| 概化理论（GT） | 把反应分定义为「在特定条件下产生」；可估计并划分多来源误差（评分者、方法、场合、时间） | (Handbook of Psychology Vol 10, p.67) |
| CTT 四项局限 | 样本依赖、测验依赖、假定所有人误差相等、不能由其他条目预测个体对某条目的反应 | (Handbook of Psychology Vol 10, p.67) |
| IRT 三参数、模型、假设与尺度 | 三参数为难度（潜特质上随机作答位置）、区分度（概率随特质水平变化的速率）、猜测概率；模型为 Rasch 单参数 1PL、二参数 2PL、三参数 3PL；假设为①潜特质单维且稳定 ②条目局部独立 ③项目参数不变（条目属性是条目本身的函数而非样本的函数）；总分/因子分/特质估计在**均值 0、标准差 1** 的标准化尺度上 | (Handbook of Psychology Vol 10, p.68) |

### 1.2 信度类型与接受标准

| 信度类型 / 判读标准 | 方法与要点 | 来源 |
|---|---|---|
| 分半信度 | 奇偶题半分后求相关；因条目减半会降低信度，需用 **Spearman-Brown 预公式**外推回原长度 | (Handbook of Psychology Vol 10, p.78) |
| Cronbach's α | 最常用的内部一致性指标，等于「所有可能二分方式所得分半信度的平均」，是信度的**下界估计** | (Handbook of Psychology Vol 10, p.78) |
| 重测信度（stability） | 两次施测分数相关；**两周为首选间隔**（更长间隔因成熟与学习效应降低估计值） | (Handbook of Psychology Vol 10, p.79) |
| 评分者间信度 | 相关性指标；**组内相关系数 ICC** 取值 0–1.00，可估计单个评分者或多人平均分的期望信度 | (Handbook of Psychology Vol 10, p.79) |
| 评分者间一致性 | 一致性比例指标；**Cohen's κ** 取值 −1.00 至 +1.00 | (Handbook of Psychology Vol 10, p.79) |
| 局部信度 / 条件标准误 | 特定特质水平处的测量精度；CTT 假定 SEM 对全体恒定，IRT 假定 SEM 随分数变化但可跨人群推广 | (Handbook of Psychology Vol 10, p.78–79) |
| **可接受中位系数（Table 3.1）** | 团体施测/常规性与程序性决策 **≥ .60**；个体施测/筛查 **≥ .80**；个体施测/诊断、干预、安置或选拔 **≥ .90** | (Handbook of Psychology Vol 10, p.78) |
| **重测稳定性参考值** | 高利害测验在较短重测间隔下总体稳定性系数应 **≥ .90**；低利害测验 **.80** 可接受 | (Handbook of Psychology Vol 10, p.79) |
| **Cohen's κ 判读（Fleiss, 1981）** | **≥ .75** 优秀（超出偶然的一致）；**.60–.74** 良好；**.40–.59** 中等；**< .40** 差 | (Handbook of Psychology Vol 10, p.79) |

### 1.3 效度类型与证据链

| 效度类型 | 定义 | 来源 |
|---|---|---|
| 内容效度 | 测验元素（条目至指导语）与目标构念各侧面的**相关性与代表性**，通常由专家评定建立 | (Handbook of Psychology Vol 10, p.73) |
| 构念欠代表性 / 构念无关性 | 前者=分数未涵盖构念的重要侧面（underrepresentation）；后者=分数受非预期因素（含无关构念与程序偏差）影响（irrelevance） | (Handbook of Psychology Vol 10, p.73) |
| 实质效度 / 结构效度 | 前者=分数与理论假定的领域过程有实质关联；后者=测验内部结构反映构念域的内部结构（用 EFA/CFA 检验） | (Handbook of Psychology Vol 10, p.493) |
| 聚合效度 / 区分效度 | 多特质—多方法矩阵：同一构念不同方法测量相关 > 不同构念 | (Handbook of Psychology Vol 10, p.493) |
| 效标关联效度 | 与外部效标相关，分同时（并发效度）与未来（预测效度） | (Handbook of Psychology Vol 10, p.76) |
| 生态效度 | 与日常真实生活中的功能与适应相关 | (Handbook of Psychology Vol 10, p.76) |
| 诊断效度 | 在目标组与对照组的区分上具有实用效用 | (Handbook of Psychology Vol 10, p.76) |
| 治疗效度 | 评估数据能促进治疗有序进行或改善治疗结果 | (Handbook of Psychology Vol 10, p.76) |
| 后果效度 | 测验使用带来的价值、社会影响与实际后果 | (Handbook of Psychology Vol 10, p.77) |

**构念效度验证的五类常用证据（Table 27.5）**：①泛化性（可靠性与重复验证）②内容效度（专家判断与评定）③结构效度（EFA/CFA）④外部效度（效标相关、多特质—多方法矩阵）⑤实质效度（中介分析）（Handbook of Research Methods in Personality Psychology, p.493）。

**Smith 四步构念效度验证流程**（+ 第五步修订）：①界定构念并纳入理论 ②提出假设 ③设计合适的研究 ④收集数据并与预测比较；⑤修订理论、构念或测量并重做 1–4 步。核心命题：**「验证一个构念的测量即验证一个理论」**（Smith, 2005a, p.413）（Handbook of Research Methods in Personality Psychology, p.493）。

**诊断分类效率四指标**（Handbook of Psychology Vol 10, p.76）：灵敏度（Sensitivity，实际有病者被检出的比例/真阳性）、特异度（Specificity，实际无病者被正确排除的比例/真阴性）、阳性预测值（PPP，分数超过切点者实际患病的概率）、阴性预测值（NPP，分数未超切点者实际无病的概率）。

> ⚠️ **基率效应**：灵敏度与特异度不受患病率影响，但 **PPP 与 NPP 会随患病率（基率）变化**；基率降低则 PPP 降低、NPP 升高，反之亦然。临床测验常在患病率 .50 的样本上验证，故实际应用（基率更低）中 PPP 往往显著下降（Handbook of Psychology Vol 10, p.145）。

### 1.4 常模与标准分

| 概念 | 数值 / 规则 | 来源 |
|---|---|---|
| T 分 | SRI 最常用的标准分；**均值 50、标准差 10**（均值与 SD 的选择本身是任意的，但已成惯例） | (Handbook of Psychology Vol 10, p.585–586) |
| 原始分→标准分公式 | `SS = (RS − MRS) / SDRS × NewSD + NewMean`；RS=个体原始分，MRS=常模样本均值，SDRS=样本标准差，NewSD/NewMean=目标标准分均值与 SD（SRI 惯例取 10 与 50） | (Handbook of Psychology Vol 10, p.586) |
| 常模偏差示例 | 若常模样本均值 12 高于真实人群均值 8（SD 均为 5），个体 RS=10 的 T 分由 54 被压低为 **46** | (Handbook of Psychology Vol 10, p.586) |
| z 分（IRT 尺度）与百分位 | z 分均值 0、SD 1；正态化对应均值为**第 50 百分位**，−1 SD = 第 16 百分位，+1 SD = 第 84 百分位 | (Handbook of Psychology Vol 10, p.68, p.73) |
| IQ 常模 | 平均 IQ = **100**（norm），由数万名被试的施测建立 | (IQ and Psychometric Tests, p.6) |
| 测验发展四步 | 建题池 → 剔除质量可疑条目 → 试测（tryout）识别多特质条目 → 在标准化样本（常模样本）施测并建立常模分布 | (Handbook of Psychology Vol 10, p.92) |
| 标准分的相对性 | 标准分本身无意义，其含义来自常模分布的均值与标准差 | (Handbook of Psychology Vol 10, p.92–93) |

**常模抽样、时效与样本量**：

| 项目 | 数值 | 来源 |
|---|---|---|
| 团体/个体施测与 IRT 最小样本 | 团体施测每年龄或年级层 **> 10 000** 人；个体施测每层 **100–200** 人；IRT：Rasch 1PL **≥ 200**、2PL **≥ 500**、3PL **≥ 1 000** | (Handbook of Psychology Vol 10, p.70) |
| DIF 与抽样精度 | 差分验证（DIF）团体施测两比较组各 **≥ 500**；可容忍的最大抽样误差 **不超过测量标准误（SEM）的 14%**（Angoff, 1984） | (Handbook of Psychology Vol 10, p.70) |
| 常模更新周期 | 建议在「产生一个 SEM 变化量」所需时间内更新；WISC-III FSIQ 的 SEM 为 **3.20**，按 Flynn 效应约 **10–11 年**常模即「软化」 | (Handbook of Psychology Vol 10, p.71) |
| Flynn 效应 / WISC 版本差 | 智力测验分数平均每 10 年上升约 **3 个 IQ 点**（约 1/3 点/年），各年龄段大致一致；WISC-R 比 WISC-III 高约 **7 个 IQ 点**（旧常模致分数虚高） | (Handbook of Psychology Vol 10, p.71) |
| 条目梯度 / 密度 | 约 **每 Rasch logit 3 个条目**，或单条目通过导致标准分变化 **< 1/3 SD（0.33 SD）** | (Handbook of Psychology Vol 10, p.72) |
| 地板与天花板 / 特殊人群常模 | 临床决策用测验应能区分总体中**最低与最高的 2%** 与中间 96%；特殊人群常模可能需用**基率分**而非传统标准分 | (Handbook of Psychology Vol 10, p.72, p.69) |

### 1.5 标准误、衰减校正与置信区间

**衰减校正公式（corrected for attenuation）**：`rXY = ρXY / √(rXX · rYY)`，其中 rXX、rYY 为两测验的信度，ρXY 为两构念的真实相关（Handbook of Research Methods in Personality Psychology, p.481）。

**Table 27.1 低信度的代价（观测相关 = 真相关 × 损失）**：真实相关 .70 时，平均信度 .50/.70/.90 对应观测相关 .35/.49/.63；真实相关 .60 对应 .30/.42/.54；真实相关 .30 对应 .15/.21/.27；真实相关 .20 对应 .10/.14/.18。结论：平均信度 .70 时观测相关仅为真相关的 **70%（损失 30%）**；信度 .90 时损失约 10%；信度 .50 时损失 50%，代价严重（Handbook of Research Methods in Personality Psychology, p.481–482）。

**其他统计规范**：

| 概念 | 内容 | 来源 |
|---|---|---|
| 均数差的标准误与 t 统计量 | `SE_DIFF = √(σ₁²/N₁ + σ₂²/N₂)`；`t = (M₂ − M₁ − (μ₂ − μ₁)) / SE_DIFF`，自由度增大时逼近正态；显著性水平惯例 **α = .05** | (Handbook of Research Methods…, p.168) |
| 报告规范 | 应报告参数估计与效应量、**误差带（标准误或置信区间）**、并详述抽样过程（便利抽样、流失、测量信度对估计的影响） | (Handbook of Research Methods…, p.180) |
| 置信区间的正确用法 | 95% CI 覆盖 0 时可认为 0.00 是数据的合理解释；但**不可把 CI 当作显著性检验的替代品**（用 Bayesian 可信区间须另行说明） | (Handbook of Research Methods…, p.184) |
| 变化显著性 | 变化量是否显著应基于**误差方差**（由重测信度与分数变异决定）与预测区间，而非「半个标准差」的经验规则 | (Handbook of Psychology Vol 10, p.476) |
| 重测系数外推示例 | 若某特质 1 周重测系数为 .90，自回归模型预测 **5 周为 .59、10 周为 .35** | (Handbook of Research Methods…, p.184) |

**α 的解读要点**：α 必须结合其两个参数——**条目间相关**与**量表长度**——并结合目标构念定义来解释；α 过高（尤其短量表达 .80–.90）可能提示条目冗余（bloated specifics）而非高信度；存在**衰减悖论**：过度提升内部一致性不再增加效度，反而可能损害效度（Handbook of Research Methods…, p.488）。带宽—保真度权衡（bandwidth–fidelity tradeoff）：宽窄带测量与预测效度的关系（Cronbach & Gleser, 1957，同书 p.488）。实证示例：10 题 Rosenberg 自尊量表 α 接近 **.90**、部分条目间相关接近 **.70**（近乎同义）；6 题神经过敏症量表平均条目间相关 **.28**、α = **.70**；18 题神经质总量表 α = **.87**、平均条目间相关 .26；同域 facet 间平均相关 **.40**；facet 内 vs facet 间条目相关均价 **.38** vs **.28**（NEO-PI-R N 与 D 的 12 题，N=649）（Handbook of Research Methods…, p.488, p.490–491）。

---

## 2. 客观人格测验（Objective Personality Assessment）

### 2.1 MMPI / MMPI-2

**结构**（Social deviancy and adolescent personality: An analytical study with the MMPI, p.9–12）：

| 项目 | 内容 | 来源 |
|---|---|---|
| 原始版条目 | **550** 条关于个人经历、感受与态度的简短陈述；另有 16 项重复条目供机器计分 | (Social deviancy…, p.9) |
| 效度量表 | **4 个**：?（Cannot Say，空白题数）、L（Lie，掩饰好）、F（诈病/装坏）、K（校正） | (Social deviancy…, p.10–11) |
| 临床量表 | **10 个**：1 Hs 疑病、2 D 抑郁、3 Hy 癔症、4 Pd 精神病态、5 Mf 男-女、6 Pa 偏执、7 Pt 精神衰弱、8 Sc 精神分裂、9 Ma 轻躁狂、0 Si 社会内向 | (Social deviancy…, p.11–12) |
| 计分方式与 K 校正 | 真/假二元作答；量表为**经验衍生**，条目不按表面效度选择；K 校正用于 **5 个**临床量表；临床量表报 **T 分**，效度量表可报原始分（可转换为 T 分） | (Social deviancy…, p.9–10) |

**效度判废标准**（Social deviancy…, p.9）：`L ≥ 10` 或 `F ≥ 16` 或 `? ≥ 100` → 无效；另加 **F−K ≥ 9** 作为无效指标（Gough 提出，认为比单用 F 量表更具区分力）。**? 量表须最先检查**，因其反映作答态度且过多空白会使整个问卷无法解释。

**T 分判读规则**（Social deviancy…, p.12）：**45–54** = 正常/未升高；**55–70** = 中度升高（suggestive of moderate elevation）；**≥ 70** = **病理性（indicative of pathology）**，70 分即高于成人常模 2 个标准差。

**解释注意事项**：①非临床人群中，中度升高（T 60–70）**不一定**指向该量表命名的经典精神障碍（p.11）；②青少年在 **Pd 与 Ma** 上分数通常高于成人但低于临床组，这**不是**精神病态或轻躁狂的证据，而可能仅反映轻度违反常规、反叛及精力旺盛（p.11）；③判读重点是**量表间关系与剖面构型**，而非单一分数（如违法者通常在 4-Pd 峰）（p.12）；④Welsh 扩展编码系统用于剖面构型分析（p.9, p.12）。

**MMPI-2 典型编码型与临床关联**（Handbook of Psychology Vol 10, p.146）：编码型 **8-9 / 9-8** 高点码型（Sc 与 Ma 最高）与**精神分裂症**相关；编码型 **4-9 / 9-4** 与**反社会型人格障碍**相关。

**MMPI-2 内容量表与治疗规划**（Handbook of Psychology Vol 10, p.148）：内容量表 T 分 **> 64** 具治疗规划意义——例如 **Anger（愤怒）量表**显著升高应考虑纳入**表达性/愤怒控制训练**；**Low Self-Esteem（低自尊）**或 **Social Discomfort（社交不适）**升高则提示干预初期宜采用**支持性策略**。完整内容量表与成分量表清单（15 个内容量表 ANX/FRS/OBS/DEP/HEA/BIZ/ANG/CYN/ASP/TPA/LSE/SOD/FAM/WRK/TRT，及 Harris-Lingoes 抑郁/癔症/精神病态/偏执/精神分裂/轻躁狂/社会内向分量表、Ben-Porath 内容成分量表）见 (Handbook of Psychology Vol 10, p.182–183)。

**跨文化应用（MMPI-2 国际研究）**（10.12 Objective Personality Assessment, p.3–7）：

| 国家样本 | 有效可解释剖面 | 报告信息充分性 | 来源 |
|---|---|---|---|
| 澳大利亚 / 挪威 | **95%** / **100%** 有效可解释剖面 | 澳大利亚 > 90% 计算机报告被评为信息充分；挪威 **82.8%** 评为充分至非常充分、**4%** 信息不足 | (10.12, p.6–7) |
| 法国 / 美国 | 法国 83 份报告由 22 名精神科医师评定 | 法国 **13.3%** 信息不足、**61.3%** 充分及以上；美国 **< 1%** 信息不足、**92%** 充分（50.2% 充分 / 27.2% 较充分 / 14.8% 非常充分） | (10.12, p.7) |

其他要点：MMPI 已被译介并应用于 **46 个以上国家**、产生 **150 余种译本**（10.12, p.3）；但研究使用**美国常模**比较各国病例（10.12, p.5）——**跨文化使用需重新建立本土常模**。

**常模的相对性警示**（3.07 Personality Assessment, p.6–7）：MMPI-2 社会内向量表并不表示「该亚裔美国男性有多内向」，而是表示**相对于 1138 名美国男性常模样本**有多内向；用中位数分割法把人分成「高/低自尊」两组的方法本身具有误导性。

### 2.2 MBTI（Myers-Briggs Type Indicator）

| 项目 | 内容 | 来源 |
|---|---|---|
| 性质 | 源自荣格类型理论的**自评强迫选择**问卷 | (Eyscnck Personality Questionnaire and Jungian, p.1) |
| 四个量表（连续双极计分） | ①Extraversion–Introversion（外向–内向）②Thinking–Feeling（思维–情感）③Sensation–Intuition（感觉–直觉）④Judgment–Perception（判断–知觉） | (Eyscnck…, p.1) |
| 构造来源 | 条目多直接取自荣格 1923 年著述，后由 Myers 操作化 | (Handbook of Research Methods…, p.230) |
| 聚合效度证据 | MBTI E-I 与 EPQ 外向–内向相关 **r = .74**（n = 93，p < .001），且显著高于与 EPQ 神经质的相关（−.21 / −.27），构成聚合与区分效度 | (Eyscnck…, p.1–2) |
| 主要批评 | Eysenck (1973)、Strieker & Ross (1964)、Mendelsohn (1965) 均质疑**荣格类型学难以客观测量**，并质疑 MBTI 是否为荣格类型学的真实测量；Mendelsohn 指出 MBTI E-I 量表测的是「通俗意义上的而非荣格意义上的」外向–内向 | (Eyscnck…, p.2) |

> **MBTI 信度数值（Form G，Myers & McCaulley 1985）**（*The prevalence of MBTI*, p.34–35）：**内部一致性（internal consistency）** EI = .82、SN = .84、TF = .83、JP = .87；**偏好分保持率**——得分落在 1–15 者中 70% 落在同型、17–29 者 85%、31+ 者 95%（即偏好强度越高，重测越稳定）。另见 Eysenck 专书缓存 p.1 矩阵：EPQ E = .88、MBTI T/F = .86、S/N = .88（JP 未报告）。
> ⚠️ 即便如此，**"重测信度偏低故不可用于选拔"的权威论断在书库中未检索到直接表述**；现有依据为 `Me, Myself, and Us`（Chapter02）关于"内部一致性高但**区分效度不足**"的批评——高一致性只说明同一量表测量稳定，不保证能区分不同能力，故不宜用于选拔与招聘筛选。

### 2.3 16PF（Sixteen Personality Factor Questionnaire）

| 项目 | 内容 | 来源 |
|---|---|---|
| 理论渊源 | Cattell 以聚类分析把 Allport & Odbert 的 35 个「表面特质」缩减，最终确认 **16 个「源特质」（source traits）** 可解释这 35 个表面聚类间的相互关系 | (4.12 Principles of Personality Assessment, p.7–8) |
| 结构层级与现版解释框架 | Cattell 主张 **16 个一级源特质**，并含更高阶的一般因素；16PF 新版（Cattell, Cattell & Cattell, 1993）提供**五个「全局因素量表」**（global factor scales）的解释原则 | (4.12 Principles of Personality Assessment, p.8–9) |
| 版本 | Cattell & Schuerger (2003) *Essentials of 16PF Assessment* | (Handbook of Research Methods…, p.251, p.253) |
| 报告形态 | 16PF 属**描述性摘要（descriptive summary）**型计算机化报告，按量表逐项呈现而不整合为叙事 | (Handbook of Psychology Vol 10, p.171) |
| 效度证据 | 16PF 叙事报告曾被用于研究「计算机报告 vs 专家盲评」的准确性比较 | (Handbook of Psychology Vol 10, p.171–173) |

> **16PF 的 16 个一级因子（完整清单）**（*The SAGE Handbook of Personality Theory and Assessment* Vol 2, Table 7.1, 缓存 p.160）：A 乐群性、W 聪慧性、E 稳定性、**N 放松性（Emotional Stability）**、O 恃强性、F 活泼性、G 规范性、C 胜任性、**H 敢为性**、I 敏感性、L 警觉性、F+ 抽象性、K+ 审慎性、M+ 独立性、B+ 支配性、G+ 自律性、Q4 紧张性。
> ⚠️ **计分口径更正**：16PF 采用 **sten 分（1–10，均值 5.5，标准差 2.0）**，**不是 T 分**；此前"T 分高低界值"的表述不准确，使用时须按 sten 口径说明。

### 2.4 五因素模型与 NEO-PI-R

| 项目 | 内容 | 来源 |
|---|---|---|
| NEO-PI-R 结构 | **每个 Big Five 域下设 6 个 facet**，每个 facet 量表 **8 题**；facet 内条目平均相关 **.38**、facet 间 **.28**；同域 facet 间平均相关 **.40** | (Handbook of Research Methods…, p.490) |
| 域的层级关系 | 上位域（N/E/O/C/A）由 6 个相对异质的 facet 作「积木」构成；测量更宽泛构念（如神经质）时需**更多条目**以补偿内容异质性（6 题 α=.70 vs 18 题 α=.87） | (Handbook of Research Methods…, p.490–491) |
| 条目筛选方法 | 以**因子分析**为条目选择基础，以识别条目群聚并检验聚合/区分效度 | (3.07 Personality Assessment, p.4) |
| 解释框架 | NEO-PI-R 提供从现代特质理论解释正常与异常行为的明确原则；HPI 提供社会分析理论框架，16PF 提供主流人格理论框架 | (4.12 Principles…, p.9) |
| 五因素模型的临床地位 | FFM 被认为是对 DSM 轴 II 范畴系统的**最佳替代方案**之一；NEO-PI-R 覆盖情绪（N）、人际（E 与 A）、动机（C）、认知（O）风格，为传统临床量表所不能覆盖 | (Handbook of Psychology Vol 10, p.248；4.12 Principles…, p.9) |
| 相关工具 | IPIP（免费公开）、HEXACO（含 Honesty-Humility 第六因素）、HPI（7 因素并首次将主要维度细分为 facet）、BFI / NEO-FFI / TDA 标记词（短版）、CPI、Q-Set、PRF、MPQ、EPQ（仅 E/N/P 三变量）、TCI、EAS | (Handbook of Research Methods…, p.251) |
| 无效协议判定（NEO-PI-R Form S/R） | ①缺失 **> 40 题**；②对效度核查题「我已尽力诚实准确地回答所有问题」答「不同意/强烈不同意」；③对「你是否把答案填在了正确的区域？」未作答；④随机作答（**连续 > 6 个**相同反应，如连续「强烈不同意」） | (Handbook of Research Methods…, p.285) |
| 无效后的处理 | 即使无效，临床仍被建议**保留作答**，与受测者讨论潜在问题，并对剖面**谨慎解释**；研究用途应评分全部协议（缺失替换为中性或均值），并**同时报告纳入与排除无效协议的分析** | (Handbook of Research Methods…, p.285) |

**五因素模型的争议**：对 FFM 的因素数量与意义存在多位学者（Block 1995；Eysenck 1992；Hough 1992；Waller & Ben-Porath 1987）的争论；NEO-PI-R 因子分析建构虽被批评（Block, 1995；Millon et al., 1996），但仍与被测人格特质的理论模型一致（3.07 Personality Assessment, p.4；4.12 Principles…, p.8）。

---

## 3. 投射技术（Projective Techniques）

### 3.1 罗夏墨迹测验（Rorschach Inkblot Method, RIM）

| 项目 | 内容 | 来源 |
|---|---|---|
| 材料与施测 | **10 张**模棱两可的墨迹卡（含不同程度彩色与阴影）；让受测者说出每张墨迹「可能是什么」，随后以**追问（inquiry）**澄清其反应依据 | (3.07 Personality Assessment, p.18) |
| 评分系统 | Exner 综合系统（Comprehensive System）共 **168 个变量**；学习可靠评分所需训练「勉为其难」 | (3.07 Personality Assessment, p.18) |
| 标签争议与科学性争议 | Exner (1989) 指出罗夏「长期被错误地贴上投射测验标签」（p.527）；Exner 综合系统的评分**与 MMPI-2 同样客观**（尽管信度较低）；更恰当的区分是「刺激的结构性 vs 模糊性」连续体，而非「投射 vs 客观」；但部分核心 Exner 变量的支持证据质量受到质疑（如 experience ratio） | (3.07 Personality Assessment, p.18) |
| 效度界限 | Exner (1997, p.41)：**「罗夏对任何单一人格特质都不提供精确测量」**；内容解释更贴近传统「投射」理解但缺乏认知—知觉评分系统的实证支持，且易退回较不可靠的主观解释 | (3.07 Personality Assessment, p.19) |
| 临床地位 | 临床使用最多的投射测验；「关于该技术消亡的预言既无根据也不现实」；在临床常用评估程序前 10 名中**有 4 项属投射技术**（另 1 项 Bender-Gestalt 偶尔用于投射目的） | (3.07 Personality Assessment, p.16) |
| 临床整合实例 | 罗夏用 Exner 综合系统评分（含经验证的**自杀征象 constellation**）并加用 P. Lerner & H. Lerner 防御量表（1980）；TAT 用 **SCORS**（Social Cognition and Object Relations Scale）系统，测量对象关系的 **8 个方面**（Westen, 1991a, 1991b） | (Handbook of Psychology Vol 10, p.225) |

### 3.2 主题统觉测验（Thematic Apperception Test, TAT）

| 项目 | 内容 | 来源 |
|---|---|---|
| 卡片构成 | 共 **31 张**：1 张空白、7 张男性、7 张女性、1 张男孩或女孩、1 张男人或女人，以及男孩、女孩、男人、女人各 1 张；其余 **10 张**为通用卡 | (3.07 Personality Assessment, p.19) |
| 常用施测 | 完整的一套为 20 张图，但**每人通常只用 10 张** | (3.07 Personality Assessment, p.19) |
| 施测指导 | 为每张卡编一个**戏剧性故事**，描述：正在发生什么、导致此事的原因、结局，以及人物在想什么、感受什么 | (3.07 Personality Assessment, p.19) |
| 任务性质与研究用途 | 常被描述为**想象智力测验**，鼓励生动、投入、低防御的故事；在人际/对象关系取向的人格研究中日益常用，所测变量（如**恶性 vs 良性情感**、对关系的情感投入能力）具理论与临床意义 | (3.07 Personality Assessment, p.19) |
| 评分训练 | 可靠评分所需训练**低于罗夏**，但施测仍耗时 | (3.07 Personality Assessment, p.19) |

### 3.3 其他投射/人格评定技术

| 技术 | 要点 | 来源 |
|---|---|---|
| 投射技术谱系 | 1910 荣格词联想法 → 1922 罗夏墨迹 → 1935 Morgan & Murray TAT | (Handbook of Research Methods…, p.230) |
| 句子完成法 | Loevinger (1979) 提出 SCT 六阶段发展模型：冲动型–保护型–顺从型–尽责型–自主型–整合型 | (Handbook of Research Methods…, p.230) |
| 自传叙事 | McAdams (1996) 自传叙事模型；叙事分析用于「向数据提问」式的内容分析，保留「投射」优势而规避「英雄」识别难题 | (4.12 Principles…, p.7) |
| 半结构化访谈（SSI） | PDQ-4+、SCID-II-PQ、Wisconsin Personality Disorders Inventory；SSI 不含正式的诈病/防御效度量表 | (Handbook of Psychology Vol 10, p.247) |
| SSI 的信度问题 | 多数 SSI 研究在**至少一个**人格维度上报告信度不足或差；SSI 只提供获得可靠性的手段而不保证可靠性，须在每项研究中评估并记录评分者间信度 | (3.07 Personality Assessment, p.13) |
| 投射 vs 自陈的整合 | 多方法评估的三种功能：**additive（叠加）、confirmatory（确证）、complementary（互补）**；分歧时不应判定某工具「错」，而应追问「**为何分歧**」（如 MMPI-2 与 RIM 分歧的三种可能解释） | (Handbook of Psychology Vol 10, p.29–30) |

---

## 4. 临床量表（Clinical Scales）

### 4.1 抑郁（Depression）

| 量表 | 条目与计分 | 判读要点 | 来源 |
|---|---|---|---|
| **PHQ-9** | **9 题**，每题 0–3 分：0=完全不会，1=好几天，2=超过一半天数，3=几乎每天；题干统一为「过去两周内，以下问题困扰你的频率」；第 10 题为**功能影响题**（4 级：完全不难/有些难/非常难/极度难） | **总分 ≥ 5 提示可能存在抑郁，应转介**给医生或心理健康专业人员讨论；由 Spitzer、Williams、Kroenke 开发；免费、易评分、多文化验证、有西语版、已纵向验证 | (The professionals guide to health and wellness coaching, p.420–421) |
| **BDI-II** | 自评抑郁量表；**21 项**版本已被证实可有效区分糖尿病患者中抑郁与非抑郁者（认知条目与躯体条目单独使用亦可） | 属「经过充分效度验证的**单量表**症状测量」范例 | (Handbook of Psychology Vol 9, p.221；Vol 10, p.147) |
| **Hamilton 抑郁量表（HRSD）** | 临床评定用；存在「提取版」（extracted version）形式 | 属可对综合测验（omnibus test）提供**增量效度/共识效度**的特异症状测验 | (Handbook of Psychology Vol 10, p.247, p.426) |
| **CES-D** | 流行病学调查用抑郁量表（Center for Epidemiologic Studies Depression Scale） | 用于大规模人群抑郁筛查 | (Handbook of Psychology Vol 10, p.326) |

> **BDI / BDI-II（可引用）**（《常用心理评估量表手册》〔戴晓阳〕, p.145–146）：BDI 早期版本为 **21 项**（项目内容取自临床），Beck 等修订形成 **BDI-II**；各条目按 **0–3** 四级评分锚定，量表总分 0–63，**≥21（即条目均分 ≥1）提示中度以上抑郁**，需注意其内容效度与诊断效度的局限。
> **PCL-5**：**全库 0 页命中**，其条目清单与切点仍需另查原始手册（DSM-5 PTSD 章节）。
> **HRSD / HAMA / BAI**：书库仅出现量表名与出处引用，未检索到可逐条引用的条目或评分表，须查原始手册。
> **PCL(DSM-IV)** 部分成立：书库可查到该版本的出处引用，但精确条目清单仍需另查。

**PHQ-9 的 9 个条目**（The professionals guide…, p.421）：①情绪低落、沮丧或绝望 ②对做事提不起兴趣或乐趣 ③入睡困难、难以维持睡眠或睡得过多 ④感到疲倦或精力不足 ⑤食欲不振或吃得过多 ⑥觉得自己很糟糕，或觉得自己是失败者、让家人失望 ⑦难以集中注意力（如读报纸或看电视）⑧动作或说话缓慢到别人可以察觉，或相反——坐立不安、动来动去 ⑨有不如死掉或伤害自己的念头。
**功能影响题**：如果以上问题困扰你，使你在工作、家务或与人相处上变得困难，程度如何（完全不难 / 有些难 / 非常难 / 极度难）。

**糖尿病患者抑郁识别的特殊陷阱**：抑郁评估量表中的**躯体症状常与糖尿病躯体症状重叠**，可能损害精神科诊断的灵敏度与特异度，导致抑郁**过度诊断**；DSM-IV 通过排除由躯体疾病引起的抑郁症状来应对这一重叠（Handbook of Psychology Vol 9, p.221）。

### 4.2 焦虑（Anxiety）

| 量表 | 条目与计分 | 判读要点 | 来源 |
|---|---|---|---|
| **GAD-7** | **7 题**，每题 0–3 分 | **总分 10 分为合理的转介切点**；用于判断是否需要由心理健康专业人员进行完整评估；在基层医疗与心理健康机构均已使用 | (The professionals guide…, p.426) |
| **PSS（知觉压力量表）** | **10 题**，每题 0–4 分（0=从不，1=几乎从不，2=有时，3=相当经常，4=非常经常）；题干指向「过去一个月」 | **0–13 = 低压力；14–26 = 中等压力；≥ 27 = 高压力**；高分者可能处于抑郁和/或焦虑障碍风险，应转介进一步评估；**该量表不用于诊断**，只衡量过去一个月的压力水平 | (The professionals guide…, p.425–426) |
| **BAI** | 属「经过充分效度验证的单量表症状测量」 | 与 STAI、BDI 等同为对综合测验提供增量效度的特异症状测验 | (Handbook of Psychology Vol 10, p.147, p.247, p.326) |
| **STAI** | 状态—特质焦虑量表（Spielberger, 1983） | 同上；亦用于失眠筛查 | (Handbook of Psychology Vol 10, p.147, p.247, p.326, p.351) |
| **HAM-A** | Hamilton 焦虑量表（Hamilton, 1959） | 属特异症状测验，可为综合测验提供增量/共识效度 | (Handbook of Psychology Vol 10, p.247) |

**PSS 的 10 个条目**（The professionals guide…, p.426）：①因意外发生的事而心烦意乱 ②感到无法控制生活中重要的事 ③感到紧张、有压力 ④对自己处理个人问题的能力有信心 ⑤感到事情正在按自己的方向发展 ⑥发现自己无法应付所有必须做的事 ⑦能够控制自己生活中的恼怒 ⑧感到自己处于有利地位 ⑨因超出自己控制的事情而生气 ⑩感到困难堆积到无法克服的程度。

### 4.3 睡眠（Sleep）

| 量表/方法 | 结构与判读 | 来源 |
|---|---|---|
| **PSQI（匹兹堡睡眠质量指数）** | **19 个自评条目**，评估**过去 1 个月**；涵盖 7 个成分：主观睡眠质量、睡眠潜伏期、睡眠时长、睡眠效率、睡眠干扰、安眠药使用、日间功能；7 个成分分求和得**全局分 0–21**；**前 4 题为开放题**，其余按 **Likert 0–3** 评分 | (Handbook of Psychology Vol 9, p.350) |
| **SII（睡眠损害指数）** | **7 题**、**5 点**评分，评估入睡困难、睡眠维持困难、早醒的严重程度、对当前睡眠模式的满意度、对日常功能的干扰程度、损害的显著性与对睡眠问题的担忧程度；总分 **0–28**，分数越高失眠越重；**完成与评分 < 5 分钟**；有**临床版与重要他人版**两个平行版本，可提供旁证 | (Handbook of Psychology Vol 9, p.350) |
| **DBAS（睡眠 dysfunctional 信念与态度量表）** | **30 题**自评，**视觉模拟评分 0（强烈不同意）–100（强烈同意）**；总分越高提示信念与态度越 dysfunctional；内容涵盖错误因果归因、后果放大、不现实睡眠期待、感知控制与可预测性下降 | (Handbook of Psychology Vol 9, p.350) |
| **Epworth 嗜睡量表** | **8 题**全局回溯量表，评估在多种情境（看电视、驾驶等）下**入睡可能性** | (Handbook of Psychology Vol 9, p.351) |
| **Stanford 嗜睡量表** | **7 点 Likert**：1 =「感觉警觉、非常清醒」…… 7 =「即将入睡、已无法保持清醒」 | (Handbook of Psychology Vol 9, p.351) |
| **MSLT（多次睡眠潜伏期测验）** | 评估日间嗜睡的**金标准**；白天 **5 次 20 分钟**小睡机会，间隔 **2 小时**；**平均入睡潜伏期 < 5 分钟为病理性**；休息良好的无睡眠障碍者通常需 **≥ 10 分钟**或根本不入睡 | (Handbook of Psychology Vol 9, p.351) |
| **腕式体动记录与失眠评估原则** | 体动记录是目前最广泛使用的动态数据采集装置，依据活动推断睡眠/觉醒，**不测睡眠分期**；心理评估应作为失眠评估的**组成部分**，以判断失眠是原发还是继发于心理障碍，自评筛查工具（如 BSI、BDI、STAI）**不得单独用于诊断**，必须辅以临床访谈 | (Handbook of Psychology Vol 9, p.351) |

### 4.4 症状清单与广泛性量表

| 量表 | 定位 | 来源 |
|---|---|---|
| **SCL-90-R** | 多量表症状清单，提供症状域（如焦虑、抑郁、躯体化）识别，为诊断提供线索与进一步探索方向；被纳入「广泛使用的临床电池」；本临床场景中患者在**入组访谈前**先做 SCL-90-R，有助于访谈者聚焦受测者最困扰的症状 | (Handbook of Psychology Vol 10, p.146–147, p.213, p.216) |
| **BSI（简症状清单）/ SA-45 / IBQ** | BSI 为筛查工具范例，与 BDI-II 并列为最常用筛查器；SA-45 为多量表症状问卷；IBQ 为简明精神病性症状测量；某研究以 SCL-90-R 提供「高困扰—高利用者」的操作定义，观察到 **Somatization、Depression、Anxiety** 维度分随困扰程度**线性上升** | (Handbook of Psychology Vol 10, p.145, p.147, p.326, p.331) |

> **SCL-90 / SCL-90-R 的 90 个条目与症状维度完整清单（可引用）**（《常用心理评估量表手册》〔戴晓阳〕, p.17–21）：含 90 个条目逐条原文、9 个症状维度（**躯体化、强迫、人际敏感、抑郁、焦虑、敌对、恐怖、偏执、精神病性**）的因子—条目编号对应表，以及 5 级严重度锚点与中国协作组常模界值。
> ⚠️ **版本注意**：该手册收录的是 **SCL-90 原版**；SCL-90-R 在原版基础上把条目改为 0–4 五级评分（0=无，4=严重），两版计分方式不同，引用时须注明版本。

### 4.5 人格障碍筛查（Personality Disorder Screening）

| 工具 | 类型 | 要点 | 来源 |
|---|---|---|---|
| **PDQ-4+ / SCID-II-PQ / Wisconsin PD Inventory** | 自评 | 人格障碍「通常不是 DSM 精神障碍的常见共病」；但**人格病理的维度模型**（如 PSY-5 用 MMPI-2 量表构建）提供了替代方案 | (Handbook of Psychology Vol 10, p.247–248) |
| **MMPI-2 / PAI / MCMI-III** | 综合人格测验 | 其量表/剖面构型与特定诊断相关 | (Handbook of Psychology Vol 10, p.146–147, p.248, p.327) |
| **NEO-PI-R / FFM / DAPP / SNAP / PSY-5 / TCI** | 维度模型 | FFM 被认为是 DSM 轴 II 范畴系统的最佳替代，极端分数在伴心理痛苦时具临床意义；DAPP/SNAP/PSY-5/TCI 则是针对 DSM 轴 II 分类系统已知局限而发展的替代方案 | (Handbook of Psychology Vol 10, p.248) |
| **SCID-IV / DIPD-IV / PDI-IV / SIDP-IV** | 半结构化访谈 | 临床访谈有助厘清症状时序、人际影响与当前功能；PDI-IV 手册最系统详尽 | (Handbook of Psychology Vol 10, p.247；3.07 Personality Assessment, p.16) |

## 5. 行为医学量表（Behavioral Medicine Measures）

### 5.1 工具清单（按功能域）

| 功能域 | 常用工具 | 来源 |
|---|---|---|
| 情感 / 人格 | **BDI-II、BAI、STAI、STAXI-2、CES-D** / **MMPI-2、PAI、MCMI-III、罗夏墨迹、TAT** | (Handbook of Psychology Vol 10, p.326) |
| 简明精神病性症状 / 结构化访谈 | **SCL-90-R、BSI、IBQ、SA-45** / **SCID-III-R、SADS** | (Handbook of Psychology Vol 10, p.326) |
| 疾病心理适应 | **MHLC（多维健康内控）、WOC（应对方式问卷）、SIP（疾病影响问卷）、PAIS-SR（疾病心理适应自评）、MBMD（行为医学诊断）** | (Handbook of Psychology Vol 10, p.326) |
| **生活质量** | **SF-36 健康问卷**；短版 **SF-12** 已被纳入行为健康照护产出系统 | (Handbook of Psychology Vol 10, p.326, p.158) |
| 产出评估趋势 | 治疗效果评估正从「症状水平变化」转向「功能水平变化」（SF-36/SF-12 的纳入是最明显迹象）；预计更多强调社会与职业角色功能的公共领域工具将被使用 | (Handbook of Psychology Vol 10, p.158) |

### 5.2 疼痛（Pain）

| 项目 | 内容 | 来源 |
|---|---|---|
| 简单评分法 | 「你的平常疼痛是轻微/中度/剧烈吗」或「0–10 评分：0 = 无痛，10 = 你能想象的最痛」；更有效的信息来自**当前疼痛或过去一周的疼痛**，以及患者每日多次（如餐时与睡前）记录疼痛强度的**疼痛日记**；强度评估工具包括数字评分法、描述性评定量表、**视觉模拟量表（visual analog scale）**、盒式量表 | (Handbook of Psychology Vol 9, p.329) |
| **McGill 疼痛问卷（MPQ）** | 三部分：①**现时疼痛强度（PPI）**描述量表，5 个形容词赋分：**1=轻微、2=不适、3=令人苦恼、4=可怕、5=极其难受**；②人体图形正反面标示**疼痛部位**；③由 20 个类别（感觉/情感/认知成分）中的形容词选择导出的**疼痛评定指数**；信息量大但耗时，不适合术后每小时等频繁评分 | (Handbook of Psychology Vol 9, p.329) |
| MPQ 简式 | **15 个**形容词（感觉与情感维度各半），每项 **4 点**评分：**0=无、1=轻微、2=中度、3=严重** | (Handbook of Psychology Vol 9, p.329) |
| 功能评估量表 | **Roland-Morris 残疾量表（1983）、SIP（疾病影响问卷，1981）、Oswestry 残疾量表（1980）**；条目具体，如 Oswestry 某题问疼痛是否妨碍「完全不能坐／坐不超过 10 分钟／不超过 1.5 小时／不超过 1 小时／或想坐多久都行」 | (Handbook of Psychology Vol 9, p.329) |
| **SIP** | 覆盖身体活动、心理功能两大总分，涵盖行走、移动、身体自理、社会交往、沟通、警觉、睡眠休息、进食、工作、家务、娱乐、情绪行为；**含 150 题以上**，需访谈式施测 | (Handbook of Psychology Vol 9, p.329) |
| **MPI（西哈芬-耶鲁多维疼痛问卷）** | **60 题**，分三部分：①疼痛严重度、疼痛对生活的影响、情感困扰、控制感、生活中重要他人的支持 ②重要他人对其抱怨的反应的知觉 ③日常活动（家务、社交）表现的变化 | (Handbook of Psychology Vol 9, p.330) |
| 疼痛行为与核心原则 | 疼痛行为清单（PBC, Turk/Wack/Kerns 1985）可量化观察，疼痛行为与自评**仅中等相关**；核心原则是**「被评估的是患者的报告，而非疼痛本身」**——疼痛体验受文化条件化、期待、当前社会环境、情绪状态与控制感影响，躯体病理虽是重要但**并非唯一**决定因素 | (Handbook of Psychology Vol 9, p.330) |
| 传统量表的失真风险 | 传统精神病理学倾向量表（如抑郁量表中的食欲、睡眠、疲劳条目；MMPI 中的躯体症状条目）可能因**疾病状态与用药**而被扭曲，使分数升高而意义失真；因此已发展出针对疼痛患者的专用工具 | (Handbook of Psychology Vol 9, p.330) |
### 5.3 疲乏（Fatigue）

慢性疲劳的四个成分（源自 CFS 筛查问卷的因子分析）：①**精力缺乏（疲乏强度）**②**体力活动（活动后加重的疲乏）**③**认知问题（短时记忆、专注力、信息加工困难）**④**疲乏与休息（休息或睡眠未能恢复）**（Handbook of Psychology Vol 9, p.391）。

> ⚠️ **需查证**：**疲乏的标准化测量工具（FSS、MFI、Chalder Fatigue Questionnaire 等）的条目数、评分锚点与分级界值**，书库**全域检索无有效命中**（仅命中慢性疲劳综合征的疾病机制与流行病学）；本节仅列出可引用的疲乏**成分结构**。日间嗜睡的客观测量请用 MSLT（见 4.3）（详见 §8-9）。

### 5.4 社会支持（Social Support）

| 项目 | 内容 | 来源 |
|---|---|---|
| 核心维度 | 多数理论纳入**情感支持、工具性支持、信息性支持、陪伴支持、确认（认可）支持**五类 | (Handbook of Psychology Vol 9, p.83) |
| 测量视角与方法 | 区分**知觉到的支持**与**实际获得的支持**，另有**社会整合/角色数量**视角（角色越多身份越分化，压力越不易波及）；测量方法分纸笔、访谈、观察三类，由所采支持机制视角决定 | (Handbook of Psychology Vol 9, p.82–83) |
| 临床工具 | **MHLC**、**WOC**、**PAIS-SR**、PAI 的 **Nonsupport 量表**（识别患者是否感到拥有足够的社会支持网络，为治疗改变的预测因子）；**Student Social Support Scale**（Malecki & Elliott, 1999） | (Handbook of Psychology Vol 10, p.148, p.311, p.326) |
| 与健康的关系 | 多数研究报告社会支持与**较低血压、较低收缩压与舒张压**相关；Uchino 等 (1996) 元分析发现效应量小但可靠；**性别差异**：男性血压的更强预测因子是社会资源，女性是工具性支持 | (Handbook of Psychology Vol 9, p.83) |

### 5.5 应对方式（Coping）

| 项目 | 内容 | 来源 |
|---|---|---|
| 分类 | **问题聚焦型（problem-focused）**、**情绪聚焦型（emotion-focused）**、**回避型（avoidance）**三类；临床记录常追踪「回避性应对」与「适应性应对（放松、认知重构、问题聚焦）」的使用变化 | (Promoting Emotional Resilience…, p.71) |
| 适应性策略证据 | **认知重评**对降低负性情感与皮质醇有效；**接纳（acceptance）**被确立为适应性应对；寻求社会支持是应对的第三大类 | (Promoting Emotional Resilience…, p.38, p.41, p.44, p.46) |
| 方法学要求 | 应对研究须使用**日记法**、聚焦具体应激源、纳入**应对评价与应对效能感**、并细致区分疾病相关、情境相关与人格特质相关的调节变量；**纵向研究**可厘清应对是困扰的原因还是症状 | (Handbook of Psychology Vol 9, p.82) |
| 标准化工具 | **WOC（Ways of Coping Inventory）**、**MHLC（多维健康内控）**；针对疼痛患者发展了评估心理困扰、疼痛对生活的影响、控制感、应对行为、对疾病/疼痛/医疗系统的态度等专门工具 | (Handbook of Psychology Vol 10, p.326；Vol 9, p.330) |

> **WOC（Ways of Coping）的结构（可部分引用）**（*Handbook of Psychology Vol 9*, p.78）：上位二分为**问题聚焦（problem-focused）**与**情绪聚焦（emotion-focused）**两类应对；《常用心理评估量表手册》缓存 p.89–91 另收录 **CSQ（应对方式问卷）62 项 6 分量表**的结构。
> ⚠️ **仍需查证**：WOC 本身各分量表（问题聚焦／回避／寻求支持）的**条目数与条目归属**，书库未检索到可逐条引用的原始清单，须查 Lazarus & Folkman 原始量表。

---

## 6. 施测与解释规范（Administration & Interpretation）

### 6.1 转介问题与流程

| 规范 | 内容 | 来源 |
|---|---|---|
| 转介问题与法律术语转译 | 转介问题须清晰且具心理学相关性，否则「无转介问题的评估会变成一场乏味的练习」，数据收集与推论均无从聚焦；司法鉴定中「是否精神病」是法律术语而非心理学术语，须转译为心理学表述（如将「精神病」定义为「无法区分现实与幻想」） | (Handbook of Psychology Vol 10, p.27) |
| 施测前流程与组织 | 先访谈 + 查阅既往记录，以判断正式施测是否可能对转介问题有**增量效度**；通常由 **1–2 次施测构成一个测验电池（battery）**，而非一次一个测验地逐次追加 | (Handbook of Psychology Vol 10, p.29) |
| 电池的三种功能 | **叠加（additive）**：提供相对独立且不同的信息；**确证（confirmatory）**：多个测验测量同一功能以增强结论信心；**互补（complementary）**：测量同一特征的不同方法 | (Handbook of Psychology Vol 10, p.29) |
| 电池构成建议 | ①**智力测验**（即使智力水平显而易见也应纳入，用于估计情绪干扰对认知功能的影响；推荐 WAIS-III / WISC-III，语言问题者可替换非言语智力测验）②**一份或两份自陈问卷**（MMPI-2 为研究最充分的工具）③按转介问题加配专项工具 | (Handbook of Psychology Vol 10, p.216) |
| 状态 vs 特质与施测速度 | 需判定哪些测验结果反映**特质**、哪些反映**状态**；测验情境若类似患者真实生活环境，其反应可外推。收到转介后力争 **2 天内**联系受测者/照护者开始测验；测试后通常 **2–4 个工作日**内完成并向转介医师呈交报告 | (Handbook of Psychology Vol 10, p.216, p.248) |

### 6.2 施测者资质、语言与伦理

| 规范 | 内容 | 来源 |
|---|---|---|
| 资质原则与 Test User Qualifications | 施测者应具备**教育与训练**资质；APA 伦理原则与行为守则 1.04[a]：「心理学家仅在其能力范围内，依据其教育、训练、受监督经验或适当的专业经验提供服务、进行教学与研究」；APA (2001)《测验使用者资格》进一步规定施测所需特定知识与技能 | (Handbook of Psychology Vol 10, p.30) |
| **最终责任归属** | AERA 等 (1999)《教育与心理测验标准》：**「对测验的适当使用与解释负最终责任」** | (Handbook of Psychology Vol 10, p.30) |
| 非心理学专业人员施测的风险 | 非心理学专业人员可自由使用心理测验并「随心所欲」地施测；面对看似可直接解读的分数（如 MCMI-III 的 Borderline 量表升高、Holland VPI 的 Acquiescence 量表升高），**不合格施测者会得出肤浅结论**，未能考虑量表间交互与适用边界；心理学评估者有义务在适当场合指出此类不达标实践 | (Handbook of Psychology Vol 10, p.31) |
| 语言能力不可替代 | 施测者与受测者应以**母语**或**极为熟练的第二语言**沟通；用翻译绕开语言障碍**很少能提供满意的解决方案**——除非口译员熟悉两种语言的惯用语与文化指涉、熟悉标准化施测程序，且与受测者**无亲属/朋友关系** | (Handbook of Psychology Vol 10, p.31) |
| 翻译要求与文化非等值假设 | 纸笔测验的指导语与条目必须用受测者能完全理解的语言书写；翻译需密切关注新语言的惯用差异与**文化特异的内容**以保证跨文化应用的等值性；Malgady (1996) 主张**假定文化非等值而非文化等值**，跨文化研究应特别审慎 | (Handbook of Psychology Vol 10, p.31, p.127) |
| 常模过时即伦理问题 | APA (1992) 伦理原则要求避免依据**过时测验**结果作出决策；使用旧常模会引入系统性误差，可能使大量本应获得服务的儿童青少年被拒于服务之外 | (Handbook of Psychology Vol 10, p.71) |

### 6.3 解释规范

| 规范 | 内容 | 来源 |
|---|---|---|
| **不得对未施测者作推论** | 诊断不得仅凭测验结果作出；诊断须结合测验结果与其他来源（其他测验、受测者与旁证访谈、病历与相关文件） | (Handbook of Psychology Vol 10, p.147) |
| 效度前提 | 效度关乎**测验分数的含义**；效度涉及从分数所作的推论，**并非测验的内在属性** | (Handbook of Psychology Vol 10, p.73) |
| 统计规则 vs 临床判断 | 统计规则保证「正确套用同一公式者对同一数据必得同一结论」，但结论的广度与对转介问题的针对性**受制于建库人群**；Garb (2000)：**统计预测规则价值有限**，因其基于未被证明最优的有限信息、几乎从未被充分验证 | (Handbook of Psychology Vol 10, p.36–37) |
| 发散思维 / 聚合思维 | 对同一观察应生成**多个**解释，避免确认偏误（忽略不符合假设的数据、只挑支持性证据）；聚合思维则将看似互不相关的材料整合成既独特又与各部分相关的解释 | (Handbook of Psychology Vol 10, p.213–214) |
| 「自我隐喻」表述法 | 用一句陈述句总结受测者的核心需要、愿望、期待、主要信念与未决议题，通常以「**我 wish / 我 feel / 我 think / 我 want / 我 am**」开头 | (Handbook of Psychology Vol 10, p.214) |
| 解释训练的评价与施测偏离的处理 | 每个假设归类为 correct / incorrect / cannot say（信息不足）；典型情况下 **90–95% 为正确**，仅 1–2 个「错误」与 1–2 个「无法判断」；在某些情形下调整标准化指导可得到更贴近个体的真实数据（如 WAIS-R 中高度疑心者答「不像」时给予安慰后近于全对），但**必须在报告中写明这一偏离及其理由** | (Handbook of Psychology Vol 10, p.215) |
| 施测过程记录与 Testing of Limits | 应逐字记录受测者的回答、**额外反应（extratest responses，如旁白、情绪表达）**与完成每项任务的方式细节；基于 Klopfer 等 (1954) 的 Testing of Limits 程序在施测结束后追问以放大反应含义、获得受测者对测验的期待与态度，从而把反应与分数置于背景中 | (Handbook of Psychology Vol 10, p.215–216) |
| 跨文化解释 | 跨文化研究宜用 **Quality Index**（含随机作答、默认同意、缺失数据、问卷语言流利度、翻译质量、施测者报告的其他问题）来**解释**而非剔除样本 | (Handbook of Research Methods…, p.285) |
| 观察者评定的偏差 | 熟悉度影响**单次**评分信度（黑猩猩研究：动物园 Mdn = .46 vs 保护区 Mdn = .26），但**平均**评分信度相当（.87 vs .77）——增加评分者数量几乎可消除熟悉度带来的信度差异 | (Handbook of Research Methods…, p.285) |

### 6.4 施测环境与时序

- **自陈量表宜在入组访谈前施测**（如 SCL-90-R），以便访谈者据以标记受测者最困扰的症状并结构化访谈（Handbook of Psychology Vol 10, p.216）。
- **先开放式访谈、再结构化访谈**：从一般开放式问题进入，使受测者得以扩展并聚焦其当下最关心的问题（Handbook of Psychology Vol 10, p.248）。
- **施测前须解释流程**：谁提出评估、期望受测者做什么、受测者可获得什么；确认理解转介原因并取得口头知情同意（Handbook of Psychology Vol 10, p.248）。
- **施测前先做阅读能力测验**（当存在阅读能力疑问时）（10.12 Objective Personality Assessment, p.5）。
- **施测环境**：MMPI-2 通常在心理师办公室私人桌位、监护下以纸质册子完成；一般一次完成，必要时可分 **2–3 次**短时段施测（10.12, p.5）。
- **施测条件须一致**：标准化施测要求同一指导语、同一时限、同一环境；计算机版与纸笔版的等效性须有实证支持（Handbook of Psychology Vol 10, p.167–169）。

---

## 7. 量表选择决策树（Tool Selection）

### 7.1 第一步：按目的定位

| 目的 | 定义 | 工具取向 | 来源 |
|---|---|---|---|
| **筛查（Screening）** | 「相对粗糙的筛子」，把受评估队列分成「阳性（可能有该障碍）」与「阴性（假定无该障碍）」；**筛查本身不是诊断程序**，阴性者不再进一步评估 | 短、成本低、可快速施测；须先明确筛查目标、可接受的概率水平与可容忍的错误率；查看工具的灵敏度/特异度/PPP/NPP/ROC | (Handbook of Psychology Vol 10, p.145) |
| **诊断（Diagnosis）** | 匹配 DSM-IV / ICD-10 诊断标准 | 诊断特异性工具：MCMI-III、PRIME-MD、PHQ（PRIME-MD 自评版）、MINI | (Handbook of Psychology Vol 10, p.146) |
| **治疗规划（Treatment Planning）** | 为治疗决策提供信息 | 四类贡献：①问题识别 ②问题澄清 ③重要患者特征识别 ④治疗结局预测 | (Handbook of Psychology Vol 10, p.147–148) |
| **科研/参数估计** | 描述世界、估计参数 | 优先选用**已有充分构念效度验证的成熟工具**；单变量研究**不建议孤立进行**，须配平行测量（聚合效度）与竞争测量（区分效度），并纳入全部 Big Five 以显示增量效度 | (Handbook of Research Methods…, p.251–252) |
| **人才测评** | 人员选拔与安置 | ⚠️ MBTI 用于选拔缺乏实证支持（见 2.2）；16PF 与 HPI 提供人员选拔解释框架 | (4.12 Principles…, p.9) |

### 7.2 第二步：按场景查表

| 场景 | 建议组合 | 来源 |
|---|---|---|
| 医疗/内科环境 | 智力测验（WAIS-III/WISC-III）+ 1–2 份自陈（MMPI-2）+ 专项工具；躯体检查与实验室检查仅**间接**反映症状与功能 | (Handbook of Psychology Vol 10, p.216, p.326) |
| 精神科环境 | MMPI-2、PAI、MCMI-III、NEO-PI-R；PTSD 用 CAPS-1&2、UPIDS、IES-R；解离 DES、强迫 Y-BOCS、进食障碍 EDI-2 | (Handbook of Psychology Vol 10, p.327) |
| 神经心理转介 | WAIS-III、WMS-III、CVLT-II、Ruff 图形流畅性；筛查电池（数字广度、划痕、Stroop、色词）；鉴别诊断量表（DMM、MMSE、BDRS、DelRS） | (Handbook of Psychology Vol 10, p.326) |
| 术前评估 | 关注预期与手术部位相关的心理内容；须区分回避行为（恐惧症）、闪回（创伤后应激）、紧张与恐惧持续 **6 个月以上**（广泛性焦虑）、无明显诱因的攻击恐惧与惊恐（惊恐障碍）、以及适应障碍中的适应不良反应 | (Handbook of Psychology Vol 10, p.327) |
| 慢性疼痛 | MPQ/简式、0–10 数字评分、疼痛日记、Oswestry/Roland-Morris、MPI、SIP；避免直接套用含躯体条目的传统抑郁/MMPI 量表 | (Handbook of Psychology Vol 9, p.329–330) |
| 失眠 / 慢性疲劳 | 失眠用 PSQI、SII、DBAS，日间嗜睡用 MSLT 或 Epworth，PSG 用于怀疑睡眠呼吸障碍时；慢性疲劳用 CFS 筛查问卷的四成分结构（精力、体力活动、认知、休息）评估 | (Handbook of Psychology Vol 9, p.350–351, p.391) |

### 7.3 第三步：施测前的核对清单

1. 转介问题是否**清晰且心理学化**？（Handbook of Psychology Vol 10, p.27）
2. 该工具的**常模是否适用于目标人群**（年龄、性别、种族/族裔、地理区域、社区环境、教育安置）？（Handbook of Psychology Vol 10, p.68）
3. 工具的**内部一致性信度**是否达到该用途所需（筛查 ≥ .80 / 诊断干预安置选拔 ≥ .90）？（Handbook of Psychology Vol 10, p.78）
4. 工具的**效度证据**属于哪几类？是否含**诊断效度**与**生态效度**？（Handbook of Psychology Vol 10, p.76, p.493）
5. 该工具是**状态**还是**特质**测量？与转介问题的时序是否匹配？（Handbook of Psychology Vol 10, p.216）
6. 是否需要**多方法**（自陈 + 他评 + 投射/访谈）以避免单一方法误差？（Handbook of Psychology Vol 10, p.29–30；Handbook of Research Methods…, p.285）
7. 施测者**资质**是否满足 Test User Qualifications？（Handbook of Psychology Vol 10, p.30–31）
8. 语言与翻译的**跨文化等值性**是否成立？（Handbook of Psychology Vol 10, p.31, p.127）
9. 常模**是否过时**（Flynn 效应、疾病流行率变化）？（Handbook of Psychology Vol 10, p.71）

### 7.4 关键数字速览

| 主题 | 数值 | 来源 |
|---|---|---|
| T 分 / IQ 常模 / 信度门槛 | T 分均值 50、SD 10；平均 IQ = 100；内部一致性门槛 .60 / .80 / .90 | (Handbook of Psychology Vol 10, p.585, p.78；IQ and Psychometric Tests, p.6) |
| 重测稳定性 / Cohen's κ | 稳定性 .90（高利害）/ .80（低利害）、间隔 2 周；κ .75 优秀 / .60–.74 良好 / .40–.59 中等 / <.40 差 | (Handbook of Psychology Vol 10, p.79) |
| 衰减校正 | rXY = ρXY / √(rXX·rYY)；信度 .70 时损失 30% | (Handbook of Research Methods…, p.481) |
| MMPI 结构与判废 | 550 条；4 效度 + 10 临床；F≥16、L≥10、?≥100、F−K≥9；T 分 45–54 正常、55–70 中度升高、**≥70 病理性**；内容量表阈值 T > 64 | (Social deviancy…, p.9–12；Handbook of Psychology Vol 10, p.148) |
| MBTI / NEO-PI-R | MBTI 聚合效度 r = .74（n=93，p<.001）；NEO-PI-R 5 域 × 6 facet × 8 题，域内 facet 平均 r = .40 | (Eyscnck…, p.1；Handbook of Research Methods…, p.490) |
| 罗夏 / TAT | 罗夏 10 张墨迹、Exner 系统 168 变量；TAT 31 张卡、通常用 10 张 | (3.07 Personality Assessment, p.18–19) |
| PHQ-9 / GAD-7 / PSS | PHQ-9 9 题 0–3、**≥5 需转介**、另第 10 题功能影响；GAD-7 7 题 0–3、**10 为转介切点**；PSS 10 题 0–4、0–13 / 14–26 / ≥27 | (The professionals guide…, p.420–421, p.425–426) |
| PSQI / SII / MSLT / Epworth | PSQI 19 题 7 成分 0–21；SII 7 题 0–28、< 5 分钟；MSLT 5×20 分钟、间隔 2 小时、**< 5 分钟为病理**（健康者 ≥10 分钟）；Epworth 8 题全局回溯 | (Handbook of Psychology Vol 9, p.350–351) |
| 疼痛工具 | MPQ 现时疼痛强度 5 形容词（1 轻微…5 极其难受）；简式 15 形容词 4 点（0–3）；MPI 60 题三部分 | (Handbook of Psychology Vol 9, p.329–330) |
| PPP 范围与 NPP | PRIME-MD 19%（轻微抑郁障碍）–80%（重度抑郁障碍）；MINI 自评版 11%（心境恶劣）–75%（重度抑郁障碍）；NPP 通常相对更高、跨诊断组变异更小 | (Handbook of Psychology Vol 10, p.146) |

---

## 8. 待查证清单

以下条目在书库中**未检索到可引用的原文或可靠数值**，使用时须查原始手册或另行核实，**不得臆造**：
>
> ✅ **2026-12-23 全量复核已修正 5 条误标**（此前因检索式过窄或文件解析问题而误列）：
> - **BDI / BDI-II**：版本史、21 项、0–3 锚点、分级界值已可引（常用心理评估量表手册〔戴晓阳〕p.145–146）
> - **SCL-90 / SCL-90-R**：90 条目逐条原文、9 症状维度因子—条目对应表、5 级锚点与中国协作组常模界值已可引（同上 p.17–21）
> - **16PF 的 16 个一级因子**：完整清单已可引（SAGE Handbook Vol 2, Table 7.1, p.160）；**计分口径更正为 sten 分（1–10，均值 5.5，SD 2.0），非 T 分**（p.168）
> - **MBTI 重测信度数值**：Form G 内部一致性 EI=.82 / SN=.84 / TF=.83 / JP=.87，偏好分保持率 70%/85%/95%（The prevalence of MBTI p.34–35）；「不宜用于选拔」的依据改为「内部一致性 ≠ 区分效度」（Me, Myself, and Us, Ch.02）
> - **WOC 上位结构**：问题聚焦/情绪聚焦二分已可引（Handbook of Psychology Vol 9, p.78）

1. **Hamilton 抑郁量表（HRSD）** 的条目数、评分锚点与分级界值（书库仅出现量表名与 Hamilton, 1960 的引用）。
2. **Hamilton 焦虑量表（HAMA）** 的条目数、评分锚点与分级界值（书库仅出现量表名与 Hamilton, 1959 的引用）。
3. **BAI（贝克焦虑量表）** 的 21 个条目原文与四级评分锚点。
4. **PCL-5（DSM-5 PTSD 核查表）** 的全部条目、0–3 评分锚点与临床评分切点——**书库全域检索 0 命中**。
5. **疲乏标准化工具**（FSS、MFI、Chalder Fatigue Questionnaire 等）的条目数、评分与界值。
6. **WOC（Ways of Coping Inventory）各分量表的条目数与条目归属**——上位二分（问题聚焦/情绪聚焦）已可引（Handbook of Psychology Vol 9, p.78），CSQ 62 项 6 分量表结构已可引（戴晓阳手册 p.89–91），但 WOC 本身的原始清单仍需查 Lazarus & Folkman。
7. **Hamilton/BAI 等专科量表在中国人群的常模与文化等值性**——书库无中文本土化常模资料。
8. **罗夏 Exner 综合系统 168 个变量的逐项名称与解释**，以及罗夏各变量在中国人群的常模。
9. **TAT 31 张卡各卡的具体图像内容与常模**（书库仅给出卡片构成类别）。
10. **SF-36/SF-12 的 8 个分量表/2 个分量表的具体条目与常模**——书库仅指出其作为行为健康照护产出系统工具的地位。
