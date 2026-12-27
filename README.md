# AI 能力成长材料库

> 面向 AI 产品经理的系统化学习材料，覆盖从基础入门到独立主导 AI 产品所需的学习、练习、评估与项目证据。

---

## 目录结构

```
qiqi-career/
├── 01-textbook/           #  主教材（7章，系统理论）
├── 02-workbooks/          #   练习册（3个层次）
│   ├── L1-foundation/     #   入门：1-2个月
│   ├── L2-application/    #   应用：2-4个月
│   └── L3-mastery/        #   进阶：4-12个月
├── 03-notebooks/          # 💻 互动 Jupyter Notebooks（技术模块）
├── 04-reference-cards/    #  速查卡片（日常工作参考）
├── 05-templates/          # 📄 工作模板（直接复用）
├── 06-learning-plan/      #  12周路线、阶段测评、综合项目
├── CURRICULUM_STATUS.md   # 完整性标准与进度基线
├── scripts/               # 自动质量检查
├── templates/             # LaTeX 模板（PDF 生成用）
└── Makefile               # 一键生成所有 PDF
```

---

## 推荐学习顺序

###  快速入门路径（2-4 周）

```
第 1 周：建立框架
  ├── 主教材 第1章（能力地图）
  ├── 主教材 第2章（工程思维 + 7问题框架）
  └── 练习册 L1 Unit 1-2（7问题 + Prompt 改写练习）

第 2 周：AI 工具会用
  ├── 主教材 第3章（AI 工具高质量使用）
  ├── 练习册 L1 Unit 3-4（任务拆解 + 需求结构化）
  └── Notebook 01（JSON 基础，90分钟）

第 3 周：产品核心知识
  ├── 主教材 第4章（AI PM 核心知识：LLM/RAG/Agent...）
  ├── Notebook 02（Python 入门，120分钟）
  └── 速查卡 3（AI 产品概念速查）

第 4 周：技术基础
  ├── 主教材 第5章（技术基础：API/状态机/日志）
  ├── Notebook 03（API 概念与调用，90分钟）
  └── 速查卡 5（技术术语速查）
```

###  进阶成长路径（1-3 个月）

```
完成快速入门后：
  ├── 主教材 第6章（AI 产品增长与迭代）
  ├── 练习册 L2（应用层练习：AI 工作流/PRD/评估）
  ├── 速查卡 1-4（日常工作速查）
  └── 工作模板：开始用 PRD 模板写真实需求文档

主导项目阶段：
  ├── 主教材 第7章（个人升级体系）
  ├── 练习册 L3（进阶综合案例）
  └── 评估记录表模板（用于真实功能评估）
```

###  完整路径总览

```
主教材 Ch1-3 → L1 练习册
    ↓
主教材 Ch4-5 → Notebooks 1-3 → L2 练习册
    ↓
主教材 Ch6-7 → L3 练习册 → 速查卡（日常工具）
    ↓
工作模板（在真实工作中持续使用）
```

需要逐周执行时，直接使用 `06-learning-plan/12-week-roadmap.md`。它把以上内容拆成 12 周，并为每周定义工作产出与通过标准。

这里有两种不同口径：L1/L2/L3 的“1-12 个月”是能力在工作中巩固和迁移的建议跨度；12 周路线是第一次系统学习与 Capstone 的加速闭环。完成第 12 周不等于已经拥有 12 个月的实践证据，进阶仍以阶段测评和真实产出为准。

---

## 各模块说明

###  主教材（`01-textbook/`）

| 章节 | 内容 | 预计时间 |
|------|------|---------|
| Ch1 能力地图 | 5层同心圆：工具→思维→知识→技术→职业 | 30分钟 |
| Ch2 工程思维 | 7问题框架，结构化表达的基础 | 45分钟 |
| Ch3 AI工具使用 | 4步法，5类场景，自检技巧 | 60分钟 |
| Ch4 AI 产品知识 | LLM/幻觉/Fine-tuning/RAG/Agent/ACFS | 90分钟 |
| Ch5 技术基础 | JSON/API/前后端/状态机/日志 | 90分钟 |
| Ch6 增长迭代 | RICE/AI适用性判断/指标/跨团队 | 60分钟 |
| Ch7 个人升级 | 工作驱动学习/知识资产/复盘 | 45分钟 |
| 附录A 术语表 | 核心术语中英对照 | 参考用 |
| 附录B 推荐阅读 | 延伸学习书单和资源 | 参考用 |

###  练习册（`02-workbooks/`）

| 练习册 | 阶段 | 核心技能 |
|--------|------|---------|
| L1 基础 | 入门（1-2个月）| 7问题表达 · Prompt 改写 · 任务拆解 |
| L2 应用 | 应用（2-4个月）| 工作流设计 · AI PRD · 评估标准 · 技术选型 |
| L3 进阶 | 高阶（4-12个月）| RICE 优先级 · 数据反馈 · 跨职能翻译 · 综合案例 |

每本练习册包含：

- 独立的 `answer-key.md`（31 道题全部覆盖，先做再对照）
- 自我评估清单
- L3 每道题的 "Joe 追问"（工程/业务决策视角）

### 💻 Jupyter Notebooks（`03-notebooks/`）

| 文件 | 内容 | 前置知识 | 时间 |
|------|------|---------|------|
| `01-json-basics.ipynb` | JSON 6种类型 · 读API响应 · 文件读写 · 输出结构设计 | 无 | 90分钟 |
| `02-python-starter.ipynb` | Python 核心语法 · AI辅助写代码 · 3个实用脚本 | 无 | 120分钟 |
| `03-api-concepts.ipynb` | HTTP API概念 · 读API文档 · 调用LLM · 成本估算 | Notebook 01 | 90分钟 |

**运行 Notebooks：**
```bash
cd /path/to/qiqi-career  # 替换为本项目根目录
# 如果本机已安装 Jupyter：
jupyter lab
# 在浏览器中打开 03-notebooks/ 目录下的文件
```

如未安装，可在独立虚拟环境中安装界面依赖，避免污染系统 Python：

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install jupyterlab
jupyter lab
```

三本 Notebook 的核心路径可离线运行；API 真实调用是可选项。完整练习解答与代码评审要点见 `03-notebooks/reference-solutions.md`。API 示例从环境变量读取 `OPENAI_API_KEY` 和 `OPENAI_MODEL`，不把密钥或易变化的模型名写死在文件中。Notebook 03 的第三方公开 HTTP 演示同样默认关闭；只有确认组织网络政策允许后，才显式设置 `RUN_PUBLIC_HTTP_DEMO=1`。

发行版刻意保留为“未执行”状态，便于学习者按顺序逐格运行并观察自己的结果；`make check` 会在隔离的临时目录中离线执行全部 37 个代码单元格，验证可运行性且不保存或伪造输出。

###  速查卡（`04-reference-cards/`）

> 学完主教材后，把这些卡片贴在工作场所随时查阅。

| 卡片 | 用途 |
|------|------|
| `card-7questions.md` | 写需求/提交任务时的结构化框架 |
| `card-prompt-checklist.md` | 使用 AI 前的 4步核查清单 |
| `card-ai-product-concepts.md` | LLM/RAG/Agent 等核心概念速查 |
| `card-evaluation-matrix.md` | ACFS 评估维度 + 场景对照表 |
| `card-tech-glossary.md` | 和工程师沟通需要的技术术语 |

### 📄 工作模板（`05-templates/`）

> 直接复制到工作中使用，填写 `[方括号]` 内容即可。

| 模板 | 适用场景 |
|------|---------|
| `prd-template.md` | AI 功能 PRD：数据契约、版本、权限、安全、评估和发布 |
| `prompt-templates.md` | 6 类工作场景模板，含数据最小化、注入隔离和事实边界 |
| `evaluation-rubric.md` | 人工评估记录：抽样、盲评、一致性、分群和发布决定 |
| `learning-log.md` | 每周学习、工作迁移、证据和复盘记录 |

###  学习路线与测评（`06-learning-plan/`）

| 文件 | 用途 |
|------|------|
| `12-week-roadmap.md` | 每周学习内容、工作产出与通过信号 |
| `stage-assessments.md` | L1/L2/L3 迁移测评、评分与答辩题 |
| `capstone-project.md` | 从问题证据到灰度复盘的综合项目包 |

---

## 生成 PDF

下列已纳入构建清单的 Markdown 文档可以生成可打印 PDF；Notebooks 与其代码参考解答保留为可运行/可复制的源文件：

```bash
# 安装依赖（一次性）
# 需要：pandoc, texlive-xetex, fonts-noto-core, fonts-noto-cjk

# 在项目根目录生成所有 PDF（确保 pandoc/xelatex 已在 PATH 中）
make all

# 只生成主教材
make textbook

# 只生成练习册
make workbooks

# 只生成速查卡
make cards

# 只生成工作模板 / 学习路线
make templates
make learning

# 验证题目答案覆盖、Notebook 离线执行和 PDF 新鲜度（不会调用真实模型 API）
make check

# 清理所有生成的 PDF
make clean
```

生成的 PDF 位置：

- `01-textbook/output/textbook.pdf`
- `02-workbooks/L*/output/L*-workbook.pdf`
- `02-workbooks/L*/output/L*-answer-key.pdf`
- `04-reference-cards/output/*.pdf`
- `05-templates/output/*.pdf`
- `06-learning-plan/output/*.pdf`

---

## 给 Joe 的使用说明

### 如何批注和追加练习

1. 在 Markdown 文件中，用 `> **Joe 追问：**` 格式添加工程师视角的追问
2. 参考解答集中写入同级 `answer-key.md`，开放题给假设、框架和评分锚点
3. 添加新练习时，保持单元内编号连续，同步补答案，并运行 `make check`

### 如何更新内容

```bash
# 修改对应的 .md 文件后，重新生成 PDF
make textbook    # 如果修改了教材
make workbooks   # 如果修改了练习册
make check       # 确认生成物与源文件一致
```

### 推荐工作方式

- **主教材**：Qiqi 先读，Joe 做书签追问（用 `> **Joe 追问：**` 标注）
- **练习册**：Qiqi 先做，Joe 对答案并追加"你有没有考虑到…？"
- **Notebooks**：Qiqi 独立运行，遇到报错可以截图问 Joe
- **工作模板**：Qiqi 在真实工作中使用，用完后复盘（哪里卡住了？模板哪里不够用？）

---

## 材料更新记录

| 日期 | 更新内容 |
|------|---------|
| 2026-04 | v1.0 初版，包含教材/练习册/Notebooks/速查卡/工作模板 |
| 2026-08-20 | v2.0：补齐 31 题答案、12 周路线、阶段测评、综合项目、学习记录、离线 Notebook、AI 安全/评估门禁与统一构建/检查 |

---

*基于 `ai_ability_growth_plan.md` 生成，为 Qiqi 的 AI 产品能力成长定制*
