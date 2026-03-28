# PDF Generator API 参考

## 命令行参数

### 基础参数

| 参数 | 简写 | 说明 | 默认值 |
|------|------|------|--------|
| `--content` | `-c` | 直接提供内容 | - |
| `--file` | `-f` | 从文件读取内容 | - |
| `--output` | `-o` | 输出文件路径 | `output.pdf` |
| `--type` | `-t` | 文档类型 | `document` |

### 文档信息

| 参数 | 说明 |
|------|------|
| `--title` | 文档标题 |
| `--author` | 作者 |
| `--template` | 自定义模板路径 |
| `--font` | 自定义字体路径 |

### 特殊参数

| 参数 | 说明 | 适用类型 |
|------|------|---------|
| `--data` | 表格数据(JSON) | table |

## 文档类型

### WeasyPrint 引擎

#### report - 报告
专业报告格式，包含封面、页眉页脚、目录。

```bash
python3 generate_pdf.py -c "## 概述\n内容..." -t report --title "报告标题" -o report.pdf
```

#### document - 文档
简洁文档格式，适合长文。

```bash
python3 generate_pdf.py -f article.md -t document --title "文章标题" -o article.pdf
```

#### ebook - 电子书
书籍格式，A5尺寸，适合阅读。

```bash
python3 generate_pdf.py -f book.md -t ebook --title "书名" --author "作者" -o book.pdf
```

#### resume - 简历
专业简历模板。

```bash
python3 generate_pdf.py -f resume.md -t resume --title "姓名" -o resume.pdf
```

### ReportLab 引擎

#### table - 表格报告
数据表格，支持JSON输入。

```bash
python3 generate_pdf.py -t table \
  --data '{"headers":["姓名","年龄"],"rows":[["张三",25],["李四",30]]}' \
  --title "数据表格" -o table.pdf
```

#### certificate - 证书
精美证书格式。

```bash
python3 generate_pdf.py -t certificate --title "获得者姓名" --author "颁发机构" -o cert.pdf
```

#### invoice - 发票
商业发票模板。

```bash
python3 generate_pdf.py -t invoice --title "项目名称" -o invoice.pdf
```

## Python API

### WeasyPrint 直接调用

```python
from weasyprint import HTML, CSS

# 从HTML字符串生成
HTML(string="<h1>Hello</h1>").write_pdf("output.pdf")

# 从HTML文件生成
HTML("input.html").write_pdf("output.pdf")

# 使用自定义CSS
css = CSS(string="@page { size: A4; margin: 2cm; }")
HTML("input.html").write_pdf("output.pdf", stylesheets=[css])
```

### ReportLab 直接调用

```python
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph

# 使用Canvas
c = canvas.Canvas("output.pdf", pagesize=A4)
c.drawString(100, 750, "Hello World")
c.save()

# 使用Platypus（推荐）
doc = SimpleDocTemplate("output.pdf", pagesize=A4)
styles = getSampleStyleSheet()
elements = [Paragraph("Hello World", styles['Heading1'])]
doc.build(elements)
```

## 模板变量

在自定义模板中可使用以下变量：

| 变量 | 说明 |
|------|------|
| `{{title}}` | 文档标题 |
| `{{author}}` | 作者 |
| `{{date}}` | 当前日期 |
| `{{content}}` | 文档内容 |

## 中文支持

### 系统字体检测顺序

1. Noto Sans CJK
2. 文泉驿正黑
3. 文泉驿微米黑
4. Droid Sans Fallback
5. NAS自定义字体 (`/vol1/1001/Fonts/`)

### 使用自定义字体

```bash
python3 generate_pdf.py -c "中文内容" --font /path/to/font.ttf -o chinese.pdf
```

### CSS中指定字体

```css
body {
    font-family: 'Noto Sans SC', 'WenQuanYi Zen Hei', sans-serif;
}
```

## 常见问题

### 中文显示为方框

**原因**: 系统缺少中文字体

**解决**: 
1. 安装字体: `sudo apt install fonts-noto-cjk`
2. 或使用 `--font` 参数指定字体文件

### 表格数据格式错误

**正确格式**:
```json
{
  "headers": ["列1", "列2", "列3"],
  "rows": [
    ["值1", "值2", "值3"],
    ["值4", "值5", "值6"]
  ]
}
```

### 模板文件找不到

**检查路径**:
- 默认模板: `~/.openclaw/skills/pdf-generator/assets/templates/`
- 自定义模板: 使用 `--template` 指定绝对路径
