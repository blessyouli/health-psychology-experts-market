# 健康教练团队 · 公开市场

一套可公开分享的 WorkBuddy 专家（Expert），以 **519 部专业著作**提炼的**自包含循证知识库**为事实来源。

任何人都可以一键添加为市场源，在自己的 WorkBuddy 中看到并安装。

> 这些专家出现在你**本机** WorkBuddy 的「专家 → 我的专家」中，并非内置到全网市场——需要每位用户按下方方式添加一次。

---

## 专家清单

### 健康教练团队

| 专家 | 标识 | 一句话介绍 |
|------|------|-----------|
| 健康教练团队（专家团） | `health-coaching-team` | 六名领域专家（情绪科学、行为改变与生活方式医学、运动处方、营养代谢、心理测量、城市公共健康）协同作答，答案附书名页码出处，可转为科普脚本与双语学习材料 |

---

## 核心特色

### 装上就能用，不依赖任何外部文件

专家包内自带 7 份**自包含知识参考**（共 2926 行，含 **1232 处可回溯的原始出处标注**）：

| 参考文件 | 覆盖内容 |
|---|---|
| `exercise-prescription.md` | ACSM 运动前筛查、FITT-VP 六要素、强度处方（%HRmax/HRR/RPE/MET）、体适能测试公式与常模、老年与慢病人群调整、终止指征 |
| `emotion-science.md` | 情绪理论模型（James-Lange/Schachter-Singer/Lazarus/Barrett/Panksepp）、Gross 五策略调节模型、认知重评 vs 表达抑制、情绪粒度、心理神经免疫、正念、评估工具 |
| `health-behavior-change.md` | HBM/TPB/SCT/TTM/COM-B、动机访谈 OARS 与 change talk、GROW 教练模型、自我效能四来源、习惯形成时间数据、生物节律与睡眠、依从性策略 |
| `nutrition-metabolism.md` | 能量与宏量营养素、ADA 糖尿病营养治疗、GI/GL 计算式、代谢综合征、全生命周期营养、进食障碍与再喂养综合征、营养评估方法 |
| `psychometrics-assessment.md` | 信效度与常模、MMPI/MBTI/16PF/NEO、投射技术、临床量表（PHQ-9/GAD-7/PSS/PSQI）、施测与解释规范、量表选择决策树 |
| `urban-public-health.md` | 建成环境维度、城市热环境与人体热平衡、绿地健康效应与测量方式、住房健康、健康城市与 HIA、研究方法与健康公平 |
| `library-catalog.md` | 知识边界、核心权威教材定位、**不得作证据引用的非循证著作清单** |

每份参考都逐条标注原始出处（如 `（ACSM Guidelines 8th, p.167）`），检索不到确切原文的地方一律标注「需查证」而非编造。

### 可选增强：接入你自己的书库

若你本机有心理学/健康类书库，可启用**页码级原文取证**：

```bash
# 在专家包目录下
python3 skills/health-library/scripts/build_index.py --root "D:\我的心理学书库"
```

或设置环境变量 `HEALTH_BOOK_LIBRARY`。未配置时专家**自动降级**为使用自包含参考，不影响任何功能。

---

## 使用方式一：作为市场源添加（推荐，自动可见可装）

把本仓库配置为 WorkBuddy 的额外市场源，该专家会直接出现在你的「专家」市场列表中，可一键安装、随仓库更新同步。

在工作区项目的 `.codebuddy/settings.json`（或 WorkBuddy 对应配置）中添加：

```json
{
  "extraKnownMarketplaces": {
    "health-coaching-experts": {
      "source": {
        "source": "github",
        "repo": "blessyouli/health-psychology-experts-market"
      }
    }
  }
}
```

> 仓库地址：`blessyouli/health-psychology-experts-market`
> 配置后重启 WorkBuddy，即可在「专家」市场看到并安装。

## 使用方式二：手动下载专家包安装

适合不想配置市场源、只想装这一个专家的用户。

1. 从本仓库 `dist/` 目录（或 GitHub Releases）下载 `health-coaching-team.zip`
2. 解压得到同名文件夹，确认内含 `.codebuddy-plugin/plugin.json` 与 `agents/*.md`
3. 复制到 WorkBuddy 的专家目录：
   - **Windows**：`C:\Users\<用户名>\.workbuddy\plugins\marketplaces\my-experts\plugins\`
   - **macOS / Linux**：`~/.workbuddy/plugins/marketplaces/my-experts/plugins/`
4. 重启 WorkBuddy，在「专家 → 我的专家」中即可看到

---

## 仓库结构

```
.
├── .codebuddy-plugin/
│   └── marketplace.json        # 市场清单：声明专家及其源码路径
├── plugins/
│   └── health-coaching-team/ # 专家完整源码（市场机制直接读取）
│       ├── .codebuddy-plugin/plugin.json
│       ├── agents/             # 主理人 + 6 名成员
│       ├── avatars/            # 8 张头像
│       └── skills/health-library/
│           ├── SKILL.md
│           ├── references/     # 7 份自包含知识参考
│           └── scripts/        # 书库索引与检索工具
├── dist/                       # 打包好的 .zip 专家包 + 安装说明
├── README.md
└── .gitignore
```

---

## 更新与版本

本市场随作者迭代更新。若以「市场源」方式添加，仓库推送新版本后，用户在 WorkBuddy 中即可看到更新；若手动安装，重新下载对应 `.zip` 覆盖原文件夹即可。

---

## 许可证与免责

- 专家包代码与知识参考文件以 MIT 许可证发布。
- **知识参考为提炼件**，不含任何书籍原文段落；其中标注的原始出处指向各书籍，书籍版权归原作者与出版方所有。
- 专家输出内容由其自身的知识边界与设定决定，**仅供参考**，关键决策请自行判断。
- 本仓库仅作分享分发用途，与 WorkBuddy / CodeBuddy 官方无隶属关系。
