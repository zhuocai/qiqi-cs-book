## ============================================================
## Qiqi Career — AI 能力学习体系 构建脚本
## 用法：
##   make all          生成所有 PDF
##   make textbook     生成主教材
##   make workbooks    生成三本练习册和三本答案册
##   make cards        生成五张参考卡片
##   make templates    生成工作模板
##   make learning     生成12周路线、测评与综合项目包
##   make check        检查源文件、Notebook 和陈旧产物
##   make clean        清理生成的 PDF
## ============================================================

PANDOC   ?= pandoc
PYTHON   ?= python3
TEMPLATE := templates/eisvogel.latex
MAINFONT := Noto Serif CJK SC
SANSFONT := Noto Sans CJK SC
MONOFONT := Noto Sans Mono
CJKMONOFONT := Noto Sans CJK SC

TEXTBOOK_PDF := 01-textbook/output/textbook.pdf
WORKBOOK_PDFS := \
	02-workbooks/L1-foundation/output/L1-workbook.pdf \
	02-workbooks/L2-application/output/L2-workbook.pdf \
	02-workbooks/L3-mastery/output/L3-workbook.pdf
ANSWER_KEY_PDFS := \
	02-workbooks/L1-foundation/output/L1-answer-key.pdf \
	02-workbooks/L2-application/output/L2-answer-key.pdf \
	02-workbooks/L3-mastery/output/L3-answer-key.pdf
CARD_PDFS := \
	04-reference-cards/output/card-7questions.pdf \
	04-reference-cards/output/card-prompt-checklist.pdf \
	04-reference-cards/output/card-ai-product-concepts.pdf \
	04-reference-cards/output/card-evaluation-matrix.pdf \
	04-reference-cards/output/card-tech-glossary.pdf
TEMPLATE_PDFS := \
	05-templates/output/prd-template.pdf \
	05-templates/output/prompt-templates.pdf \
	05-templates/output/evaluation-rubric.pdf \
	05-templates/output/learning-log.pdf
LEARNING_PDFS := \
	06-learning-plan/output/12-week-roadmap.pdf \
	06-learning-plan/output/stage-assessments.pdf \
	06-learning-plan/output/capstone-project.pdf
ALL_PDFS := $(TEXTBOOK_PDF) $(WORKBOOK_PDFS) $(ANSWER_KEY_PDFS) $(CARD_PDFS) $(TEMPLATE_PDFS) $(LEARNING_PDFS)

## 公共 pandoc 选项（教材式，中文，A4）
COMMON_FLAGS := \
	--template=$(TEMPLATE) \
	--pdf-engine=xelatex \
	-V lang=zh-CN \
	-V mainfont="$(MAINFONT)" \
	-V sansfont="$(SANSFONT)" \
	-V monofont="$(MONOFONT)" \
	-V CJKmainfont="$(MAINFONT)" \
	-V CJKsansfont="$(SANSFONT)" \
	-V CJKmonofont="$(CJKMONOFONT)" \
	-V geometry:a4paper \
	-V geometry:margin=2.5cm \
	-V colorlinks=true \
	-V linkcolor=NavyBlue \
	-V urlcolor=NavyBlue \
	-V toc-own-page=true \
	--toc \
	--syntax-highlighting=tango

## 教材式（有页眉页脚，章节分页）
TEXTBOOK_FLAGS := $(COMMON_FLAGS) \
	-V titlepage=true \
	-V titlepage-color="1E5799" \
	-V titlepage-text-color="FFFFFF" \
	-V titlepage-rule-color="FFFFFF" \
	-V titlepage-rule-height=4 \
	-V page-background-opacity=0.2

## 练习册式（浅色封面）
WORKBOOK_FLAGS := $(COMMON_FLAGS) \
	-V titlepage=true \
	-V titlepage-color="2E7D32" \
	-V titlepage-text-color="FFFFFF" \
	-V titlepage-rule-color="FFFFFF" \
	-V titlepage-rule-height=4

## 通用文档（颜色等封面参数优先使用各文件 YAML）
DOCUMENT_FLAGS := $(COMMON_FLAGS) \
	-V titlepage=true

## 工作模板使用统一深灰蓝封面（模板源文件本身不重复声明配色）
TEMPLATE_FLAGS := $(COMMON_FLAGS) \
	-V titlepage=true \
	-V titlepage-color="455A64" \
	-V titlepage-text-color="FFFFFF" \
	-V titlepage-rule-color="FFFFFF" \
	-V titlepage-rule-height=4

## 参考卡片式（紧凑，无 TOC，单列）
CARD_FLAGS := \
	--template=$(TEMPLATE) \
	--pdf-engine=xelatex \
	-V lang=zh-CN \
	-V mainfont="$(MAINFONT)" \
	-V sansfont="$(SANSFONT)" \
	-V monofont="$(MONOFONT)" \
	-V CJKmainfont="$(MAINFONT)" \
	-V CJKsansfont="$(SANSFONT)" \
	-V CJKmonofont="$(CJKMONOFONT)" \
	-V geometry:a4paper \
	-V geometry:margin=1.5cm \
	-V colorlinks=true \
	-V linkcolor=NavyBlue \
	--syntax-highlighting=tango

## ─── 目标 ────────────────────────────────────────────────────

.PHONY: all textbook workbooks answer-keys cards templates learning check clean

all: $(ALL_PDFS)
	@echo ""
	@echo "✓ 已生成 $(words $(ALL_PDFS)) 份计划内材料："
	@printf '%s\n' $(ALL_PDFS)

textbook: $(TEXTBOOK_PDF)

workbooks: $(WORKBOOK_PDFS) $(ANSWER_KEY_PDFS)

answer-keys: $(ANSWER_KEY_PDFS)

cards: $(CARD_PDFS)

templates: $(TEMPLATE_PDFS)

learning: $(LEARNING_PDFS)

## ─── 主教材 ──────────────────────────────────────────────────

01-textbook/output/textbook.pdf: 01-textbook/main.md $(TEMPLATE) Makefile
	@echo "Building textbook..."
	@mkdir -p 01-textbook/output
	$(PANDOC) $(TEXTBOOK_FLAGS) $< -o $@
	@echo "  → $@"

## ─── 练习册 ──────────────────────────────────────────────────

02-workbooks/L1-foundation/output/L1-workbook.pdf: \
		02-workbooks/L1-foundation/workbook.md $(TEMPLATE) Makefile
	@echo "Building L1 workbook..."
	@mkdir -p 02-workbooks/L1-foundation/output
	$(PANDOC) $(WORKBOOK_FLAGS) $< -o $@
	@echo "  → $@"

02-workbooks/L2-application/output/L2-workbook.pdf: \
		02-workbooks/L2-application/workbook.md $(TEMPLATE) Makefile
	@echo "Building L2 workbook..."
	@mkdir -p 02-workbooks/L2-application/output
	$(PANDOC) $(WORKBOOK_FLAGS) $< -o $@
	@echo "  → $@"

02-workbooks/L3-mastery/output/L3-workbook.pdf: \
		02-workbooks/L3-mastery/workbook.md $(TEMPLATE) Makefile
	@echo "Building L3 workbook..."
	@mkdir -p 02-workbooks/L3-mastery/output
	$(PANDOC) $(WORKBOOK_FLAGS) $< -o $@
	@echo "  → $@"

02-workbooks/L1-foundation/output/L1-answer-key.pdf: \
		02-workbooks/L1-foundation/answer-key.md $(TEMPLATE) Makefile
	@mkdir -p $(dir $@)
	$(PANDOC) $(DOCUMENT_FLAGS) $< -o $@
	@echo "  → $@"

02-workbooks/L2-application/output/L2-answer-key.pdf: \
		02-workbooks/L2-application/answer-key.md $(TEMPLATE) Makefile
	@mkdir -p $(dir $@)
	$(PANDOC) $(DOCUMENT_FLAGS) $< -o $@
	@echo "  → $@"

02-workbooks/L3-mastery/output/L3-answer-key.pdf: \
		02-workbooks/L3-mastery/answer-key.md $(TEMPLATE) Makefile
	@mkdir -p $(dir $@)
	$(PANDOC) $(DOCUMENT_FLAGS) $< -o $@
	@echo "  → $@"

## ─── 参考卡片 ────────────────────────────────────────────────

04-reference-cards/output/card-7questions.pdf: \
		04-reference-cards/card-7questions.md $(TEMPLATE) Makefile
	@mkdir -p 04-reference-cards/output
	$(PANDOC) $(CARD_FLAGS) $< -o $@
	@echo "  → $@"

04-reference-cards/output/card-prompt-checklist.pdf: \
		04-reference-cards/card-prompt-checklist.md $(TEMPLATE) Makefile
	@mkdir -p 04-reference-cards/output
	$(PANDOC) $(CARD_FLAGS) $< -o $@
	@echo "  → $@"

04-reference-cards/output/card-ai-product-concepts.pdf: \
		04-reference-cards/card-ai-product-concepts.md $(TEMPLATE) Makefile
	@mkdir -p 04-reference-cards/output
	$(PANDOC) $(CARD_FLAGS) $< -o $@
	@echo "  → $@"

04-reference-cards/output/card-evaluation-matrix.pdf: \
		04-reference-cards/card-evaluation-matrix.md $(TEMPLATE) Makefile
	@mkdir -p 04-reference-cards/output
	$(PANDOC) $(CARD_FLAGS) $< -o $@
	@echo "  → $@"

04-reference-cards/output/card-tech-glossary.pdf: \
		04-reference-cards/card-tech-glossary.md $(TEMPLATE) Makefile
	@mkdir -p 04-reference-cards/output
	$(PANDOC) $(CARD_FLAGS) $< -o $@
	@echo "  → $@"

## ─── 工作模板 ──────────────────────────────────────────────

05-templates/output/%.pdf: 05-templates/%.md $(TEMPLATE) Makefile
	@mkdir -p $(dir $@)
	$(PANDOC) $(TEMPLATE_FLAGS) $< -o $@
	@echo "  → $@"

## ─── 学习路线与测评 ────────────────────────────────────────

06-learning-plan/output/%.pdf: 06-learning-plan/%.md $(TEMPLATE) Makefile
	@mkdir -p $(dir $@)
	$(PANDOC) $(DOCUMENT_FLAGS) $< -o $@
	@echo "  → $@"

## ─── 质量检查 ──────────────────────────────────────────────

check:
	@$(PYTHON) scripts/check_curriculum.py

## ─── 清理 ────────────────────────────────────────────────────

clean:
	@rm -f $(ALL_PDFS)
	@echo "Cleaned $(words $(ALL_PDFS)) generated PDFs"
