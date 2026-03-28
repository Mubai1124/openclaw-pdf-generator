---
name: pdf-generator
description: 生成精美PDF文档，支持报告、文档、电子书、简历等多种场景。使用ReportLab和WeasyPrint双引擎，简单模式一键生成。当用户需要生成PDF、创建报告、制作简历、生成电子书、或提到"PDF"、"报告"时触发。
---

# PDF Generator - 精美PDF生成器

简单模式生成精美PDF，支持报告、文档、电子书、简历等多种场景。

## Quick Start

```bash
# 基础用法
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py --content "你的内容" --output output.pdf

# 指定类型
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py --content "报告内容" --type report --output report.pdf

# 从文件读取
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py --file input.md --type ebook --output book.pdf
```

## 支持的文档类型

| 类型 | --type值 | 引擎 | 特点 |
|------|---------|------|------|
| **报告** | `report` | WeasyPrint | 专业布局、封面、目录 |
| **文档** | `document` | WeasyPrint | 简洁清晰、适合长文 |
| **电子书** | `ebook` | WeasyPrint | 书籍排版、章节导航 |
| **简历** | `resume` | WeasyPrint | 专业简历模板 |
| **表格报告** | `table` | ReportLab | 数据表格、图表 |
| **证书** | `certificate` | ReportLab | 精美证书、奖状 |
| **发票** | `invoice` | ReportLab | 商业发票模板 |

## 使用示例

### 生成报告

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --content "# 季度销售报告\n\n## 概述\n本季度销售额达到..." \
  --type report \
  --title "2026年Q1销售报告" \
  --author "张三" \
  --output report.pdf
```

### 生成简历

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --file resume.md \
  --type resume \
  --output my_resume.pdf
```

### 生成电子书

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --file book.md \
  --type ebook \
  --title "我的小说" \
  --author "作者名" \
  --output novel.pdf
```

### 生成表格报告

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --type table \
  --data '{"headers":["姓名","年龄","城市"],"rows":[["张三",25,"北京"],["李四",30,"上海"]]}' \
  --output table.pdf
```

## 引擎选择

### WeasyPrint (默认)
- **优势**: HTML/CSS驱动、设计感强、中文支持好
- **适用**: 报告、文档、电子书、简历
- **模板**: 使用assets/templates/中的HTML模板

### ReportLab
- **优势**: 精确控制、表格强大、图表支持
- **适用**: 数据报告、发票、证书、表格密集文档

## 模板自定义

模板位于 `assets/templates/` 目录：

```
assets/templates/
├── report.html      # 报告模板
├── document.html    # 文档模板
├── ebook.html       # 电子书模板
├── resume.html      # 简历模板
├── certificate.html # 证书模板
└── invoice.html     # 发票模板
```

自定义模板：复制模板文件，修改HTML/CSS，指定使用：

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --content "内容" \
  --template /path/to/custom.html \
  --output custom.pdf
```

## 中文支持

默认使用思源字体，如需自定义：

```bash
python3 ~/.openclaw/skills/pdf-generator/scripts/generate_pdf.py \
  --content "中文内容" \
  --font /path/to/font.ttf \
  --output chinese.pdf
```

## API参考

详细API文档见 [references/api-reference.md](references/api-reference.md)

## 常见问题

### 中文显示乱码？
确保系统安装了中文字体，或使用 `--font` 参数指定字体文件。

### 想要更精细控制？
对于复杂需求，可以直接使用ReportLab或WeasyPrint编写代码：

**ReportLab示例**：
```python
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
c = canvas.Canvas("output.pdf", pagesize=A4)
c.drawString(100, 750, "Hello World")
c.save()
```

**WeasyPrint示例**：
```python
from weasyprint import HTML
HTML(string="<h1>Hello</h1>").write_pdf("output.pdf")
```
