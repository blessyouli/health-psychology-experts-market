---
name: 健康心理学书库总览
description: 1086 条书库记录、七大学科域的代表性书目、核心权威教材定位、检索关键词建议与已知局限说明
---

# 健康心理学书库总览（Library Catalog）

> 用途：让专家清楚自己的**知识边界**，也让使用者了解本库的覆盖范围与不可用之处。
> 索引文件：`references/library_index.json`（由 `scripts/book_search.py` 生成，`root` 指向 `D:\百度同步20261018\20260831书籍`）。
> **本文件只列书目信息，不摘录任何书籍内容**；内容性结论请查阅 `references/urban-public-health.md` 等主题参考文件。
> 格式约定：`书名 — 作者 · 出版信息（页数）`；一行多本时以 `｜` 分隔。

---

## 一、总体统计

### 1.1 文件与条目

| 指标 | 数值 | 说明 |
|---|---|---|
| 磁盘文件总数 | **1105** | 1035 PDF + 70 EPUB（`find` 实测） |
| 索引条目总数 | **1086** | `library_index.json` 的 `books[]` 长度 |
| 分章碎片条目 | **567** | 全部在 `psychometrics` 域，文件名形如 `2004-16280-001[1].pdf`，属 32 部书的逐章拆分 |
| 重复副本 | 27 组 / 44 份 | 同一（书名, 页数）重复出现，多为「制作电子书 / 教材参考资料2 / 电子书」三处备份 |
| **去重后独立著作** | **约 480 部** | 剔除碎片与重复副本后按（书名, 页数）去重 |
| 索引覆盖缺口 | 1105 → 1086 | 差额 19 个文件未被索引（多为无文本层扫描件或零字节文件） |

> **口径说明**：任务书中的「1086 本独立书籍」与索引实测有出入——**1086 是索引条目数，其中含 567 条分章碎片**。实际可独立引用的著作约 **480 部**。对外表述建议用「约 480 部独立著作、1086 条索引记录」，避免虚报。

### 1.2 七大学科域分布

| 域 ID | 中文名 | 索引条目 | 独立著作 | 磁盘主目录 |
|---|---|---|---|---|
| `psychometrics` | 心理测量与人格评估 | **683** | **116** | `personality/`（含 567 条分章碎片） |
| `health_behavior` | 健康行为与生活方式医学 | **104** | **103** | `生活方式医学/`、`生物节律/`、`气功/` |
| `emotion` | 情绪科学与心理健康 | **83** | **83** | `情绪/`、`心理神经免疫学/` |
| `nutrition` | 营养与代谢管理 | **70** | **68** | `营养学/`、`life cycle nutrition/`、`糖尿病/` |
| `exercise` | 运动科学与运动处方 | **59** | **24** | `ACSM专著/` |
| `urban_public_health` | 城市环境与公共健康 | **46** | **45** | `城市环境分析与公共健康/` |
| `psychology_core` | 心理学基础与方法 | **41** | **41** | `20251007心理学手册/`、`健康心理学/`、`心理测量手册/`、`心象启悟系统参考书/` |
| **合计** | | **1086** | **约 480** | |

**域内结构特征**：`psychometrics` 条目数虚高——32 个子目录下的经典人格学著作（Allport、Erikson、Cattell、Guilford 等）被逐章切分为 567 个 PDF，单文件仅数页至十余页，按书名检索会命中大量碎片。`exercise` 域 59 条中仅 24 部独立著作，**ACSM 系列占 20 部**，重复度最高。`urban_public_health` 域含 9 个 `source.pdf`/`source_fixed.pdf` 制作副本及跨目录重复。

---

## 二、各学科域代表性书目

> **仅列书目信息，不摘录内容。** 页数为 PDF 物理页数，供快速定位。

### 2.1 城市环境与公共健康（`urban_public_health`，45 部）

- **Handbook of Global Urban Health** — Igor Vojnovic, Amber Pearson, Gershim Asiki 等 · Wiley-Blackwell（841）｜**Urban Health** — Sandro Galea, Catherine K. Ettman, David Vlahov 等 · OUP（457）
- **Urban Public Health A Research Toolkit for Practice and Impact** — Gina S. Lovasi, Ana V. Diez Roux 等 · OUP（385）｜**Urban Health and Society** — Nicholas Freudenberg, Susan Klitzman 等（354）
- **Urbanization and Public Health in China** — Mu Li, Yang Feng Wu · Imperial College Press（401）｜**Building American Public Health: Urban Planning, Architecture, and the Quest for Better Health in the United States**（267）
- **Creating Great Places: Evidence-Based Urban Design for Health and Wellbeing** — Debra Flanders Cushing, Evonne Miller 等（213）｜**Restorative Cities: Urban Design for Mental Health and Wellbeing** — Jenny Roe, Layla McCay 等（273）
- **Restorative Commons: Creating Health and Well-being through Urban Landscape** — Lindsay Campbell, Anne Wiesen 等（291）｜**Small-scale Urban Greening: Creating Places of Health, Creativity, and Ecological Sustainability** — Angela Loder（271，两份重复）
- **Urban Health Issues: Exploring the Impacts of Big-City Living** — Richard V. Crume（321）｜**Walkable Neighborhoods: The Link between Public Health, Urban Design, and Transportation** — Koichiro Oka, Mohammad Javad Koohsari（236）
- **Street Science: Community Knowledge and Environmental Health Justice** — Jasmin N. Streeby 等（282）｜**Urban Design Health and the Therapeutic Environment** — J. C. Moughtin 等（281）
- **Smart City and High-Tech Urban Interventions: Targeting Human Health — An Equity-Focused Systematic Review** — Adrian Buttazzoni, Marta Veenhof, Leia Minaker 等 · IJERPH 2020, 17, 2325（23）｜**Smart Methods for Environmental Externalities** — Gert de Roo, Jelger Visser, Christian Zuidema 等（232）
- **Urbanization, Housing Quality and Health: Towards a Redirection for Housing Provision in Nigeria** — Dr. Oluwafemi 等（12）｜**How AI Impacts Urban Living and Public Health**（ICOST 2019 论文集）— José Pagán, Mounir Mokhtari, Hamdi Aloulou 等 · Springer（228）
- **服务健康和福祉的城市景观设计** —（英）盖尔·苏特-布朗 著；蔡永茂、赵广亮、陈峻崎、魏巍 等译（328）｜**城市规划原理 第4版【国家级规划教材】** — 吴志强、李德华 · 中国建筑工业出版社（731）
- **促进城镇健康发展的规划研究** — 李铁、邱爱军 等（307）｜**健康城市** — 高峰、王俊华 著；苏州大学中国农村城镇化研究中心 编 · 中国计划出版社（2005）（351）
- **城乡规划与公共健康** — 田莉、欧阳伟、苏世亮 等（282）｜**规划让城市更健康：健康城市国际研讨会论文选** — 陈启宁 主编（298）
- **城市的界限：创新是如何被扼杀的？** —（美）Edward L. Glaeser 等 · 上海译文出版社（282）｜**智能、绿色、健康：上海"十四五"规划的三大发展主题及相关产业研究** — 乔军华 · EPUB（14）
- **`hai yan/` 热环境实证论文 8 篇** — Fengtao Qian、Yan Yan、Hai Yan 等（每篇 8–19）

### 2.2 心理学基础与方法（`psychology_core`，41 部）

- **Handbook of Psychology Vol. 1–12**（全 12 卷，Wiley；609–750 页）：Vol. 1 History of Psychology（609）、Vol. 2 Research Methods（738）、Vol. 3 Biological Psychology（750）、Vol. 4 Experimental Psychology（735）、Vol. 5 Personality and Social Psychology（691）、Vol. 6 Developmental Psychology（691）、Vol. 7 Educational Psychology（688）、Vol. 8 Clinical Psychology（640）、Vol. 9 Health Psychology（691）、Vol. 10 Assessment Psychology（653）、Vol. 11 Forensic Psychology（627）、Vol. 12 Industrial and Organizational Psychology（664）
- **Handbook of Adolescent Psychology (2004)** — Wiley（867）｜**The Wiley Encyclopedia of Health Psychology** — Wiley（2163）｜**Introducing Evolutionary Psychology**（89）
- **Health Behavior and Health Education Theory, Research, and Practice** — Karen Glanz, Barbara K. Rimer, K. Viswanath · Jossey-Bass（590）｜**Health and Behavior: The Interplay of Biological, Behavioral, and Societal Influences**（396）
- **Health Behavior Change: Theories, Methods and Interventions** — Andrew Prestwich, Jared Kenworthy, Mark Conner 等 · Guilford（284）｜**Introduction to Health Behavior Theory** — Joanna Aboyoun Hayden（747）｜**From Health Behaviours to Health Practices: Critical Perspectives** — Simon Cohn（169）
- **Health Psychology**（多本教材）— Taylor / Shelley Taylor 等（267–601）｜**Introduction to Health Psychology**（721）｜**The Psychology of Quality of Life（中英双语本）**（804）
- **01Biological Bases of Health Behavior**（460）｜**02The Social Bases of Health Behavior**（858）｜**03clinical health psychology**（842）
- **常用心理评估量表手册** — 戴晓阳｜**常用心理评估量表手册** — 王孟成、刘拓｜**行为医学量表手册** — 张作记 主编

### 2.3 情绪科学与心理健康（`emotion`，83 部）

- **Handbook-of-Emotions** — Guilford / Wiley（864）｜**Handbook Of Emotion Regulation** — James J. Gross 编 · Guilford（2007）（673）｜**How Emotions Are Made** — Lisa Feldman Barrett · Houghton Mifflin Harcourt（447）
- **Oxford Companion to Emotion and the Affective Sciences** — David Sander, Klaus Scherer 编 · OUP（786）｜**The Cambridge Handbook of Human Affective Neuroscience** — Jorge Armony, Patrik Vuilleumier 编 · CUP（698）
- **Affective Neuroscience: The Foundations of Human and Animal Emotions** — Jaak Panksepp · MIT Press（240）｜**The Nature of Emotion: Fundamental Questions** — Andrew S. Fox, Regina C. Lapate 等（633）
- **Emotion（情绪科学导论）** — Charlie Kurth · MIT Press（279）｜**Psychology of Emotion** — Paula M. Niedenthal, François Ric（319）｜**The Psychology of Emotion: From Everyday Life to Theory** — Kenneth T. Strongman · Routledge（340）
- **The Wiley-Blackwell Handbook of Psychoneuroimmunology** — Alexander W. Kusnecov, Hymie Anisman（554）｜**Psychoneuroimmunology** — Robert Ader · Academic Press（1991 / 2007 两版，1215 / 1291）
- **Psychoneuroimmunology: Stress, Mental Disorders and Health** — Karl Goodkin, Adriaan Philip Visser · Springer（470）｜**The Link between Religion and Health: Psychoneuroimmunology and the Faith Factor** — Harold G. Koenig, Harvey J. Cohen · OUP（437）
- **Handbook of the Sociology of Emotions** — Jan E. Stets, Jonathan H. Turner（664）｜**Handbook of Music and Emotion** — Patrik N. Juslin, John Sloboda 编 · OUP（990）
- **Handbook of Cognition and Emotion** — Michael D. Robinson, Edward R. Watkins 编 · Guilford（610）｜**Handbook of Communication and Emotion**（592）｜**Handbook of emotion, adult development, and aging** — Carol M. Magai, Susan H. McFadden · Guilford（493）
- **Emotional Intelligence: Science and Myth** — Gerald Matthews, Moshe Zeidner, Richard D. Roberts · Wiley（719）｜**Emotion in the Human Face** — Paul Ekman, Wallace V. Friesen 等 · CUP（179）
- **The Measurement of Affect, Mood, and Emotion** — Panteleimon Ekkekakis · Guilford（230）｜**Promoting Emotional Resilience: Cognitive-Affective Stress Management Training** — Ronald E. Smith, James C. Ascough · Springer（354）
- **International Handbook of Emotions in Education** — Reinhard Pekrun 编 · Springer（709）｜**The Oxford Handbook of Evolution and the Emotions** — Laith Al-Shawaf, Todd K. Shackelford · OUP（1425）
- **The History of Emotions: An Introduction** — Jan Plamper, Keith Tribe（369）｜**Philosophy of Emotion: A Contemporary Introduction** — Christine Tappolet · OUP（273）｜**Explaining Emotions** — Amélie O. Rorty · OUP（553）
- **Emotion and Value** — Sabine Roeser, Cain Todd · OUP（273）｜**The Sociology of Emotions** — Ann Brooks · Routledge（128）｜**Emotional Geographies** — Liz Bondi, Joyce Davidson 等（273）

### 2.4 健康行为与生活方式医学（`health_behavior`，103 部）

- **(NEW)Encyclopedia of Lifestyle Medicine and Health** — James M. Rippe, MD · Wiley（2509）｜**Lifestyle Medicine, Fourth Edition** — James M. Rippe 编 · Elsevier（1495）
- **Textbook of Lifestyle Medicine** — Labros S. Sidospis, Stefanos N. Kales · Springer（281）｜**Manual of Lifestyle Medicine** — James M. Rippe（317）｜**Lifestyle Medicine: Lifestyle, the Environment and Preventive Medicine in Health and Disease**（482）
- **The Lifestyle Medicine Toolbox** — Z. Altug（370）｜**Integrating Lifestyle Medicine in Cardiovascular Health and Disease Prevention** — James M. Rippe（297）
- **Nutrition for Sport & Exercise, Fifth Edition** — Marie Dunford, J. Andrew Doyle · Human Kinetics（626）｜**Lifestyle Nutrition** — James M. Rippe（519）
- **Nutritional Counseling for Lifestyle Change** — Linda Snetselaar（170）｜**Nutritional Psychology: Understanding the Relationship Between Food and Mental Health** — Andrea Cook, Jennifer Champion（283）｜**The Psychology of Food Choice** — R. Shepherd, M. Raats 编 · Woodhead（410）
- **Motivational Interviewing in Life and Health Coaching**（52）｜**Masterful Health and Wellness Coaching** — Michael Arloski（415）｜**The Professional's Guide to Health and Wellness Coaching**（586）｜**Wellness Coaching for Lasting Lifestyle Change** — Michael Arloski（326）
- **健康教练 Lifestyle Wellness Coaching** — James Gavin, Madeleine Mcbrearty（275）｜**ACE Health Coach Manual**（750）
- **Personalised Health Care: Fostering Precision Medicine Advancements for Gaining Population Health Impact** — Stefania Boccia, Róza Ádány, Paolo Villari 等（135）｜**精准医学出版工程·精准医学基础系列（共 9 册）** — 科学出版社（238）｜**精准医疗** —（美）格伦·德弗里斯、杰瑞米·布莱克曼（32）
- **An Introduction to Biological Rhythms** — John Palmer（383）｜**Biological Clocks, Rhythms, and Oscillations** — Daniel B. Forger · Princeton University Press（369）｜**Molecular Biology of Circadian Rhythms** — Amita Sehgal · Academic Press（286）
- **Circadian Rhythms and Biological Clocks Part A / Part B** — Amita Sehgal · Academic Press（460 / 389）｜**An Introduction to the History of Chronobiology, Vol. 1 / Vol. 2** — Jole Shackelford 编（329 / 388）
- **Biological Rhythms and Mental Disorders** — David J. Kupfer, Thomas A. Wehr 等（390）｜**Biological Rhythms and Exercise** — Thomas Reilly, Atkinson 等（180）｜**Rhythms of Life** — Russell G. Foster, Leon Kreitzman（296）｜**Cooking the RealAge Way** — Michael F. Roizen, John La Puma（377）

### 2.5 营养与代谢管理（`nutrition`，68 部）

- **Nutrition Assessment: Clinical and Research Applications** — Nancy Muñoz, Melissa Bernstein（542）｜**American Diabetes Association Guide to Nutrition Therapy for Diabetes** — ADA（576）｜**Nutrition Therapy in Diabetes Mellitus**（25）
- **Frost — Nutritional Management of Diabetes Mellitus, 1st Ed. (2003)**（271）｜**Nutritional and Metabolic Bases of Cardiovascular Disease**｜**Nutrition and Diabetes（Pathophysiology 卷）**（497）
- **Life Cycle Nutrition 2011**（367）｜**Metabolic & Therapeutic Aspects of Amino Acids in Clinical Nutrition**｜**The Management of Eating Disorders and Obesity** — David J. Goldstein · Humana Press（449）
- **Encyclopedia of Diets: A Guide to Health and Nutrition** — Academic Press（1115）｜**Encyclopedia of Foods: A Guide to Healthy Nutrition** — Academic Press（529）
- **The Diabetes Handbook** — Rosemary Walker, Graham Toms（208）｜**Life without Diabetes**（71）｜**The Diabetes Code Cookbook**（211）｜**Stop Prediabetes Now** — Jack Challem, Ron Hunninghake（306）
- **The Everything Guide to the Insulin Resistance Diet** — Marie Feldman, Jodi Dalyai（188）｜**The Low-Starch Diabetes Solution** — Rob Thompson, Dana Carpender（257）｜**The Inflammation Syndrome**（274）
- **50 Diabetes Myths That Can Ruin Your Life — And the 50 Diabetes Truths That Can Save It** — Riva Greenberg（337）｜**Indian Foods: AAPI's Guide to Health, Nutrition, Diabetes**｜**Humana Press Alcohol, Nutrition and Health Consequences (2013)**
- **Sports Nutrition for Health Professionals (2015)**｜**Staying Healthy with Nutrition**｜**101 Tips on Nutrition for People with Diabetes** — EPUB（3）

### 2.6 运动科学与运动处方（`exercise`，24 部独立著作）

- **ACSM Guidelines for Exercise Testing and Prescription, 8th ed.** — ACSM · Wolters Kluwer（456）｜**ACSM's Advanced Exercise Physiology** — Lippincott Williams & Wilkins（737）｜**ACSM's Exercise Testing and Prescription**（41）
- **ACSM's Health-Related Fitness Assessment Manual** — Human Kinetics（198）｜**ACSMs Exercise Management for Persons With Chronic Diseases and Disabilities**（418）｜**ACSM's Foundation of Strength Training and Conditioning** — Human Kinetics（514）
- **ACSM's Health & Fitness Facility Standards and Guidelines**（234）｜**ACSM's Resources for the Health Fitness Specialist**（435）｜**Exercise is Medicine: A Clinician's Guide to Exercise Prescription**（274）｜**Resources for the Group Exercise Instructor** — ACSM · LWW（2011）（274）
- **ACSM Complete Guide to Fitness and Health**（408）｜**Physiology of Sport and Exercise, 7th ed.**（1379）｜**Exercise Physiology: For Health and Sports Performance, 2nd ed.**（623）
- **Skeletal Muscle from Molecules to Movement** — David Jones 等（196）｜**Sport and Exercise Physiology Testing Guidelines Vol. I / Vol. II** — BASES（385 / 284）
- **The Science and Physiology of Flexibility and Stretching** — David Behm · Human Kinetics（281）｜**Exercise and Wellness for Older Adults, 2nd ed.** — Kay A. Van Norman · Human Kinetics（178）
- **Exercise Management for Person with Disease & Disability**（97）｜**Sports Training Principles: An Introduction** — Frank W. Dick（76）

### 2.7 心理测量与人格评估（`psychometrics`，116 部独立著作）

> 32 个子目录下的经典著作被逐章切分，**下表按「母书」归并**，实际 PDF 为该书的分章文件。

- **分章母书（19 部，各 11–68 章）**：The mask of sanity（Hervey Cleckley，68）｜Personality and social systems（61）｜Values and personality: An existential psychology of crisis（42）｜Society as the patient: Essays on culture and personality（30）｜Personality disorders and the five-factor model of personality（25）｜Personality: A systematic theoretical and factual study（Gordon Allport，21）｜Insight and personality adjustment: A study of the psychological effects of war（20）｜Circumplex models of personality and emotions（18）｜Concepts of personality（17）｜Personality: A biosocial approach to origins and structure（17）｜Studying lives through time: Personality and development（17）｜The abnormal personality: A textbook（16）｜Adjustment and personality（15）｜Personality-guided cognitive-behavioral therapy（15）｜Projective psychology: Clinical approaches to the total personality（14）｜Theories of personality（13）｜A philosophy of science for personality theory（13）｜Personality adjustment and domestic discord（13）｜Objective approaches to personality assessment（12）
- **完整本**：Handbook of Research Methods in Personality Psychology｜Comprehensive Handbook of Personality and Psychopathology Vol. 1–3（Wiley）｜Handbook of Personality, Third Edition: Theory and Research｜The Cambridge Handbook of Personality Psychology, 2nd ed.（Philip J. Corr, Gerald Matthews 编）｜The SAGE Handbook of Personality: Theory and Assessment, Vol. 2 Personality Measurement & Testing｜The Psychology of Personal Constructs, Vol. 1（George A. Kelly）｜The Development of Personality（CG Jung, Vol. 17）｜The Person: An Introduction to the Science of Personality Psychology（Dan P. McAdams）｜Theories of Personality（Richard M. Ryckman）｜Theories of Personality: Understanding Persons, 4th ed.（Susan C. Cloninger）｜Personality Psychology: Temperament（Jan Strelau, Kluwer 2002）｜Major Theories of Personality Disorder（M. F. Lenzenweger, J. F. Clarkin 编, Guilford 2005）｜Handbook of Personality Disorders: Theory and Practice｜Severe Personality Disorders (2007)｜Personality Disorders in Modern Life｜Personality and its Transformations（Jordan B. Peterson）｜Me, Myself, and Us（Brian R. Little）
- **中文量表手册**：常用心理评估量表（戴晓阳）｜常用心理评估量表手册（王孟成、刘拓）｜行为医学量表手册（张作记 主编）

---

## 三、核心权威教材定位

| 教材 | 所在域 | 适合的查证场景 |
|---|---|---|
| **ACSM Guidelines for Exercise Testing and Prescription, 8th ed.** | `exercise` | 运动前评估流程、测试 battery、ACSM 强度区间、特殊人群运动禁忌；**处方类内容的首选依据** |
| **Handbook of Psychology 全 12 卷** | `psychology_core` | 卷 2 研究方法、卷 3 生物心理学、卷 4 实验心理学、卷 5 人格与社会心理学、卷 9 健康心理学；方法学与概念定义查证 |
| **Handbook of Emotion Regulation（Gross 主编）** | `emotion` | 情绪调节过程模型（情境选择/情境修正/注意分配/认知改变/反应调整）、Gross 五家族模型、ERQ 工具说明 |
| **Handbook-of-Emotions** | `emotion` | 情绪理论三分假设（基本情绪论/多成分论/层级论）、情绪成分四特征、情绪测量工具结构 |
| **How Emotions Are Made（Barrett）** | `emotion` | 心理建构论对 James–Lange 与基本情绪论的反驳；无单一脑区「情绪指纹」的元分析证据 |
| **Encyclopedia of Lifestyle Medicine and Health（Rippe, 2509 页）** | `health_behavior` | 生活方式医学各条目的权威定义与操作标准；**生活方式干预类回答的主查证源** |
| **Lifestyle Medicine, 4th ed.（Rippe）** | `health_behavior` | 生活方式医学的分科框架与循证建议，与上条互为详略 |
| **Health Behavior and Health Education Theory（Glanz）** | `psychology_core` | 健康行为理论（HBM、Transtheoretical Model、Social Cognitive Theory）的原始表述与实证基础 |
| **Health and Behavior: The Interplay of Biological, Behavioral, and Societal Influences** | `psychology_core` | 健康行为模式的生物—行为—社会三层交互框架 |
| **Nutrition Assessment（Muñoz & Bernstein）** | `nutrition` | 营养评估流程、膳食调查方法、营养诊断（Nutrition Diagnosis）与干预术语 |
| **American Diabetes Association Guide to Nutrition Therapy for Diabetes** | `nutrition` | 糖尿病医学营养治疗（MNT）的标准流程与宏量营养素分配目标；**糖尿病处方类内容的首选依据** |
| **Frost — Nutritional Management of Diabetes Mellitus (2003)** | `nutrition` | 糖尿病营养管理的专业版本（年代较早，须与 ADA 版互校） |
| **Encyclopedia of Diets / Encyclopedia of Foods** | `nutrition` | 各类饮食模式与食物成分的横向比较（不作处方依据） |
| **Physiology of Sport and Exercise, 7th ed.** | `exercise` | 运动生理学机制（能量系统、肌肉收缩、体能适应） |
| **Sport and Exercise Physiology Testing Guidelines Vol. I / II** | `exercise` | 运动测试的标准规程与测试工具 |
| **Wiley Handbook of Psychoneuroimmunology；Ader《Psychoneuroimmunology》1991/2007** | `emotion` | 心理神经免疫学的 PNI 双向通路模型；Ader 1991 为奠基版 |
| **Handbook of Global Urban Health** | `urban_public_health` | 城市健康的**全景权威**：建成环境、热环境、住房、健康城市、环境正义、全球背景数字 |
| **Urban Public Health A Research Toolkit（Lovasi 等）** | `urban_public_health` | 城市健康**研究方法**权威：空间自相关、MLM/GEE、SPCA、邻界定义、测量尺度分类 |
| **Urban Health（Galea 等）** | `urban_public_health` | WHO 健康城市标准（Box 30.1 十一条品质）、HIA 方法步骤（Box 23.1）、健康城市案例 |
| **Creating Great Places** | `urban_public_health` | 基于证据的通用设计原则（biophilic design、ART 路径）；**面向公众解读的通俗权威** |
| **Restorative Cities（Roe & McCay）** | `urban_public_health` | 绿色城市与心理健康/身体健康效应的**效应量汇编**，含 28% 绿地阈值等关键数字 |
| **Urbanization and Public Health in China（Mu Li & Yang Feng Wu）** | `urban_public_health` | **中国情境**的城镇化、空气污染、热浪、主动交通与体力活动证据 |
| **常用心理评估量表手册（戴晓阳）；行为医学量表手册（张作记）** | `psychology_core` | 中文版心理与行为医学量表的施测说明、计分与常模 |

---

## 四、七大域编号体系与检索建议

### D1 城市环境与公共健康 `urban_public_health`
- 典型检索词：`urban heat island`、`walkability`、`built environment`、`tree canopy`、`green space`、`housing quality`、`Health Impact Assessment`、`environmental justice`
- 最佳入口：`grep "urban heat island" --domain urban_public_health`、`read --book "Handbook of Global Urban Health" --start 20 --end 30`
- 注意：`hai yan/` 8 篇为短篇论文，`read` 须按具体页码取；`Urban Health` 一词用 `--book "Urban Health (Sandro Galea"` 才不会误匹配 Handbook。

### D2 心理学基础与方法 `psychology_core`
- 典型检索词：`research methods`、`experimental design`、`health psychology`、`validity`、`reliability`、`behavior change theory`
- 最佳入口：`grep "randomized" --domain psychology_core`、`read --book "Handbook of Psychology Vol 2"`
- 注意：Handbook 分 12 卷，`--book` 需带卷号或年份以命中具体卷。

### D3 情绪科学与心理健康 `emotion`
- 典型检索词：`emotion regulation`、`affective neuroscience`、`psychoneuroimmunology`、`social construction of emotion`、`facial expression`
- 最佳入口：`grep "reappraisal" --domain emotion`、`read --book "Gross J (Ed)"`
- 注意：域内混入心理神经免疫学（27 本）与「身体的智慧」类身心著作（8 本），须按书名区分。

### D4 健康行为与生活方式医学 `health_behavior`
- 典型检索词：`lifestyle medicine`、`motivational interviewing`、`health coaching`、`behavior change`、`biological rhythm`、`circadian`
- 最佳入口：`grep "lifestyle medicine" --domain health_behavior`、`read --book "Encyclopedia of Lifestyle Medicine"`
- 注意：域内混有约 40 本**教练类畅销书**（Coach U、The Coaching Habit 等），仅可作实务参考，不作证据引用；另含 6 本气功著作。

### D5 营养与代谢管理 `nutrition`
- 典型检索词：`nutrition assessment`、`medical nutrition therapy`、`diabetes diet`、`amino acids`、`dietary pattern`
- 最佳入口：`grep "nutrition therapy" --domain nutrition`、`read --book "Nutrition Assessment"`
- 注意：`糖尿病/` 目录 21 本中**过半为非循证著作**；全域含 21 糖尿病 + 31 营养学 + 18 生命周期营养条目。

### D6 运动科学与运动处方 `exercise`
- 典型检索词：`ACSM guidelines`、`exercise testing`、`prescription`、`fitness assessment`、`flexibility`、`older adults`
- 最佳入口：`grep "ACSM" --domain exercise`、`read --book "ACSM Guidelines Exercise testing and prescription 8th"`
- 注意：59 条索引中仅 24 部独立著作，**同一本书常有 2–3 份副本**，`grep` 结果须按书名去重。

### D7 心理测量与人格评估 `psychometrics`
- 典型检索词：`personality assessment`、`psychometric`、`five-factor model`、`projective technique`、`reliability`、`MBTI`
- 最佳入口：`grep "objective approaches to personality" --domain psychometrics`
- **重要警告**：该域 683 条索引中 **567 条为分章碎片**（32 个母书被逐章切分，单文件仅数页）。按书名检索会返回大量同书碎片，`read` 必须指定具体分章。完整本仅约 116 条。

---

## 五、书库的已知局限

### 5.1 扫描版无文本层（技术上不可检索）

以下**中文核心教材为扫描版 PDF，无文字层**，`grep` 检索「健康」等关键词命中为 0，`read` 输出空页，**无法作为引用来源**：《促进城镇健康发展的规划研究》（307 页）、《健康城市（高峰、王俊华）》（351 页）、《城乡规划与公共健康》（282 页）、《城市规划原理 第4版》（731 页）、《规划让城市更健康：健康城市国际研讨会论文选》（298 页）、《城市的界限：创新是如何被扼杀的？》（282 页）。

**替代策略**：中国情境改用可检索的 *Urbanization and Public Health in China*（Mu Li & Yang Feng Wu, Imperial College Press, 401 页）与上海「十四五」EPUB；热环境与绿地证据改用 `hai yan/` 实测论文。

### 5.2 非循证著作（**明令不得作为证据引用**）

以下书籍**不含循证医学内容**，其「治愈」「逆转」「排毒」等主张**与主流医学共识冲突**，引用即构成误导。检索到时应主动识别并回避：

**糖尿病类（`nutrition` 域「糖尿病/」目录）**：《How To Cure Diabetes Type I & II Within 72 Hrs》（Biswaroop Roy Chowdhury）｜《How-to-Completely-Reverse-Diabetes-in-as-Little-as-14-Days + 7 Bonuses》（DiabetesFree.org）｜《The pH Miracle for Diabetes》（Robert O. Young, Shelley Redford Young）｜《There Is a Cure for Diabetes: The Tree of Life 21-Day+ Program》（Gabriel Cousens）｜《Dr. Sebi: The Complete Guide to Naturally Detox the Liver, Reverse Diabetes and High Blood Pressure…》｜《Reverse Diabetes How to Lower Your Blood Sugar and Reverse Diabetes Naturally》（Katherine Brewer）｜《Life without Diabetes》｜《Busting the Diabetes Myth》（David Cavan）｜《Diabetes Management How to Stop Your Diabetes Naturally…》（Katie Lenhart）｜《How to Completely Reverse Diabetes in 14 Days》（上第 2 条的变体）。

**注意**：以上须与同域的权威教材《American Diabetes Association Guide to Nutrition Therapy for Diabetes》《Nutrition Assessment（Muñoz & Bernstein）》《Frost — Nutritional Management of Diabetes Mellitus》**严格区分**。

### 5.3 非心理学 / 非循证内容

**塔罗与占卜（7 本，`psychology_core` 域「心象启悟系统参考书/」）**：《塔罗占卜系统课之三【塔罗入门】（下）》《塔罗占卜系统课之二【塔罗入门】（中）》《塔罗葵花宝典 12 周年纪念版》《塔罗读牌21式》（Mary K. Greer）《塔羅全書（修订版）》（Rachel Pollack）《跟着大师学塔罗宫廷牌》《跟着大师学塔罗逆位牌》——**均非心理学著作，不得用于人格评估或心理测量引用**。其中 Mary K. Greer 是该领域少见的具实证背景的心理学家，但《塔罗读牌21式》仍属占卜实务读物，与本专家包的评估用途无关。

**气功与松果体（6 本，`health_behavior` 域「气功/」）**：《(NEW)Chinese Medical Qigong Ther_ -1/-2/-3/-4》《(NEW)Opening Up Your Third Eye》《The Pineal Gland and its En》——**松果体/第三眼的健康主张未经证实，不得引用**。

**「身体的智慧」类（8 本，`emotion` 域）**：《Body Wisdom》《Healing Trauma》（Peter A. Levine）《Wisdom in the Body》（craniosacral）《Wisdom of the Body Moving》（Body-Mind Centering）《The wisdom of the body》（Cannon，1915 原著——**可作生理学史文献讲史，不可用于临床建议**）《Kemetic diet》《Womens Bodies, Womens Wisdom》——多为通识/灵性读物，非循证。

**教练与商业畅销书（`health_behavior` 域约 40 本）**：《The Coaching Habit》《Coaching (James Flaherty)》《The Coaching Manual (Julie Starr)》《Ace health coach manual》《The Life Coaching Connection》等——**实务读物，可用于流程参考，不得作为干预效果的证据来源**。

**商业减重/健康散篇（`nutrition` 域「营养学/」目录）**：`main-47`、`titles50447`、`CONFQJE2`、`00016`、`38107_FMxx_00i_xxvi`、`hp_jun06_obesity`、`s17-nutrition-through-the-life-cyc` 等——**文件名无法辨认的散篇，多为商业健康内容或讲义片段，不可引用**。

### 5.4 语言与体裁偏向

- **英文为主**：1086 条索引中约 **95% 为英文书籍**。中文书籍集中在城市公共健康（8 本）、气功（6 本）、塔罗（7 本）、心理测量手册（4 本）与精准医学系列（2 本）——**且这些中文书籍几乎全是上述不可引用的类型**。回答中文用户问题时，引用来源仍须以英文原书为准。
- **教材与工具书占比高**：ACSM 系列、Handbook 系列、Encyclopedia 系列、量表手册构成书库主体，适合**方法学查证与操作规范**，而非叙事性通读。
- **单篇论文级资料**：除 `urban_public_health` 域的 8 篇 `hai yan/` 热环境论文外，其余为书籍；`health_behavior` 域另有约 6 篇手握力与久坐行为相关研究 PDF（8–14 页）。
- **存在版本重复与制作副本**：`urban_public_health` 域的 `source.pdf`/`source_fixed.pdf`、`电子书/` 与 `教材参考资料2/` 两处备份；`exercise` 域 ACSM 系列最多 3 份副本。检索结果按书名去重后使用。

### 5.5 引用纪律（本专家包统一约定）

1. **查不到就说查不到**：凡标注「需查证」处，不得凭记忆补写数值、条目、页码或效应量。
2. **页码为 PDF 物理页码**，非印刷页码；跨书偏移量不同（Handbook of Global Urban Health ≈ 印刷页 + 15，Lovasi Toolkit ≈ + 23）。引用前用 `book_search.py read --book "..." --start N --end N` 复核。
3. **文件名不可辨认的散篇**（`main-47`、`00016`、`CONFQJE2` 等）不作为引用来源。
4. **处方类内容**（运动处方、营养处方、心理干预方案）必须给出 ACSM / ADA / Glanz / Rippe 级别的出处；本库未覆盖的标准（如 Housing Health Rating System、Lead-safe 条款）须明确说明「本地书库不覆盖」。
5. **非循证著作**仅可用于说明公众认知或商业话术，**不得作为健康结论的出处**。
