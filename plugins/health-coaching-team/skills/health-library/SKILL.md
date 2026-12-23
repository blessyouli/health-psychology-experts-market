---
name: health-library
display_name: 健康心理学知识库
display_name_en: Health Psychology Knowledge Base
description: "健康心理学知识库与本地书库检索。内置自包含的循证知识参考（ACSM运动处方、情绪理论、行为改变、营养代谢、心理测量、城市公共健康），人人可用；本机若有心理学书库，可进一步检索原文给出书名页码出处。触发词：健康心理学、情绪调节、运动处方、FITT-VP、行为改变、营养方案、量表、MMPI、MBTI、心理测量、城市热岛、绿地健康、循证、出处、依据哪本书、书库检索。"
description_zh: "内置自包含的循证健康心理学知识参考，本机若有书库可进一步检索原文给出书名页码出处。"
description_en: "Self-contained evidence-based health psychology references, with optional full-text search of a local book library for page-level citations."
version: 2.0.0
---

# 健康心理学知识库

本 Skill 提供两层知识：**自包含的循证参考**（任何人可用）+ **本地书库页码级取证**（本机有书库时启用）。

## 第一层：自包含知识参考（始终可用）

`references/` 下的 Markdown 参考文件已把核心框架、判读标准、关键数值提炼成可直接使用的知识，**不依赖任何外部文件**。处理任务时**优先读取这些文件**。

| 文件 | 内容 | 适用场景 |
|------|------|----------|
| `references/exercise-prescription.md` | ACSM 运动前筛查、FITT-VP 六要素、强度处方（%HRmax/HRR/RPE/MET）、体适能测试公式与常模、老年与慢病人群调整、终止指征 | 制定运动处方、解读体适能数据、评估运动风险 |
| `references/emotion-science.md` | 情绪理论模型（James-Lange/Schachter-Singer/Lazarus/Barrett/Panksepp）、情绪四成分、Gross 五策略调节模型、认知重评 vs 表达抑制、情绪粒度、心理神经免疫、正念、评估工具 | 解释情绪机制、设计情绪调节方案 |
| `references/health-behavior-change.md` | HBM/TPB/SCT/TTM/COM-B、动机访谈（MI）OARS 与 change talk、GROW 教练模型、自我效能四来源、习惯形成时间数据、生物节律与睡眠、依从性策略 | 设计行为改变方案、做健康教练实务 |
| `references/nutrition-metabolism.md` | 能量与宏量营养素、ADA 糖尿病营养治疗、GI/GL 与计算式、代谢综合征、全生命周期营养、素食与特殊饮食、进食障碍与再喂养综合征、营养评估方法 | 制定饮食方案、解读营养指标 |
| `references/psychometrics-assessment.md` | 信效度与常模、MMPI/MBTI/16PF/NEO、投射技术、临床量表（PHQ-9/GAD-7/PSS/PSQI）、行为医学量表、施测与解释规范、量表选择决策树 | 工具选型、结果解读、把关测量学质量 |
| `references/urban-public-health.md` | 建成环境维度、城市热环境与人体热平衡、绿地健康效应与测量方式、住房健康、健康城市与 HIA、研究方法与健康公平、中国情境 | 城市与公共健康分析、环境政策建议 |
| `references/library-catalog.md` | 书库总览、各域核心权威教材定位、检索关键词建议、书库已知局限（含不得作证据引用的非循证著作清单） | 了解知识边界、判断证据可靠性 |

**引用规范**：读取参考文件后，引用其标注的原始出处（如 `（ACSM Guidelines 8th, p.167）`），保持证据可回溯。

## 第二层：本地书库页码级取证（可选增强）

本机若放置了心理学书库，可检索原文给出**精确页码**。脚本：

```
{script_dir}/build_index.py     # 扫描书库生成索引
{script_dir}/book_search.py     # 检索
{script_dir}/build_textcache.py # 构建全文缓存（加速批量检索，本机专用）
{script_dir}/multi_search.py    # 全库多正则检索（读缓存）
{script_dir}/read_cache.py      # 读缓存指定页原文
{script_dir}/check_quotes.py    # 参考文件引文逐字校验（需缓存）
{script_dir}/../references/library_index.json
```

### 启用书库

```bash
# 方式一：指定路径重建索引
python3 scripts/build_index.py --root "D:\我的心理学书库"

# 方式二：环境变量（索引已 portable 时会自动绑定）
setx HEALTH_BOOK_LIBRARY "D:\我的心理学书库"

# 方式三：构建全文缓存（可选，约 10 分钟/500 本，缓存约 500MB）
python3 scripts/build_textcache.py
```

未检测到书库时，检索命令会打印降级指引并正常退出——**此时直接用第一层参考文件作答**，不要报错或放弃。

> **批量检索提示**：做多组关键词的批量核查时，先跑 `build_textcache.py`，再用 `multi_search.py` ——否则每组关键词都要重新解析 PDF（单组约 15 分钟，缓存后约 1 秒）。
> **注意**：缓存文件 `.textcache.json` 约 500MB，**仅存本机**，不随专家包分发。

### 引文逐字校验（维护参考文件时用）

参考文件里的每一条英文引文都应能在书库原文中逐字回溯。改动参考文件后跑一次：

```bash
python3 scripts/check_quotes.py
```

全书库单遍扫描（约 15 万页，40 余秒），输出三类结论：
- **完全通过** — 引文逐字命中原文，附书名与缓存页
- **断词差异通过** — 原文属实，仅 PDF 行尾断词（`incor-\nporates`）造成的切分差异
- **查无实据** — 书中查不到，**必须改写为转述并撤下引号，或删掉该引文**

> 校验器会还原 PDF 行尾断词与软连字符，并对大小写、标点、空格归一。若某条引文被判「查无实据」但你确信书中确有，请先用 `read_cache.py` 取出该页原文逐字比对，多半是引文被改写而非书中没有。

### 四个子命令

```bash
# 找书（元数据级，秒级；中文复合词自动拆词）
python3 scripts/book_search.py find "情绪调节" --domain emotion --limit 15
python3 scripts/book_search.py list --domain nutrition --limit 30

# 全文检索（页级，带书名/页码/路径）
python3 scripts/book_search.py grep "emotion regulation" --domain emotion --limit 15
python3 scripts/book_search.py grep "FITT" --book "ACSM Guidelines" --limit 20
python3 scripts/book_search.py grep "insulin resistance" --domain nutrition --json /tmp/hits.json

# 读原文
python3 scripts/book_search.py read --book "ACSM Guidelines" --start 30 --end 40 --chars 3000
```

**学科域 ID**：`emotion`、`health_behavior`、`exercise`、`nutrition`、`psychometrics`、`urban_public_health`、`psychology_core`

参数：`--domain` 限定学科域｜`--book` 限定单本｜`--regex` 按正则解释｜`--max-files` 控制扫描册数（默认 60）｜`--window` 上下文长度｜`--json` 导出结果。

## 取证纪律

1. **先读参考文件，再检索**：第一层已覆盖多数问题；书库检索用于需要精确页码或原文细节的场景。
2. **优先权威源**：同名多版取最新版或权威版（ACSM 取第 8 版、Handbook of Psychology 取最新版卷）。
3. **区分事实与推论**：参考文件中的结论 = 事实；你的归纳 = 推论，须标注。
4. **标注页码**：引用格式 `《书名》(作者), p.页码`。
5. **查不到就说查不到**：宁可回"未检索到直接依据"，也不得编造页码或文献。
6. **拒绝非循证来源**：书库含《How To Cure Diabetes Within 72 Hrs》一类著作，**不得作为证据引用**；详见 `library-catalog.md` 的警示清单。
7. **处方类内容**（运动处方、营养方案、临床建议）须给出指南级出处，并声明需专业医疗确认。
8. **引号内必是原文**：把书中内容改写后放进引号是**最严重的错误**——形式上像原文，实则查无实据。无法逐字回溯的表述，一律改为转述（不加引号）。

## 已知边界

- 部分扫描版 PDF 无文本层，`grep` 检不出 → 改用 `find` 定位后提示用户。
- 同一著作在多目录有副本，`grep` 已按书名+位置+片段去重。
- 索引已做作品级归并（扫描版逐页切分合并为一部著作）。
- 塔罗/气功等非心理学内容在库中，仅可作文化现象参考，不作证据引用。
