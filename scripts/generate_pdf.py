#!/usr/bin/env python3
"""
PDF Generator - 精美PDF生成器
支持报告、文档、电子书、简历等多种场景
使用ReportLab和WeasyPrint双引擎
"""

import argparse
import json
import os
import sys
from pathlib import Path
from datetime import datetime

# 获取skill目录
SKILL_DIR = Path(__file__).parent.parent
TEMPLATES_DIR = SKILL_DIR / "assets" / "templates"


def check_chinese_font():
    """检查系统中文字体"""
    font_paths = [
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
        "/vol1/1001/Fonts/NotoSansSC-Regular.ttf",  # NAS字体
    ]
    for path in font_paths:
        if os.path.exists(path):
            return path
    return None


def weasyprint_generate(content, output, template=None, title=None, author=None, doc_type="document"):
    """使用WeasyPrint生成PDF"""
    from weasyprint import HTML, CSS
    
    # 确定模板
    if template and os.path.exists(template):
        with open(template, 'r', encoding='utf-8') as f:
            html_template = f.read()
    else:
        # 使用默认模板
        template_file = TEMPLATES_DIR / f"{doc_type}.html"
        if template_file.exists():
            with open(template_file, 'r', encoding='utf-8') as f:
                html_template = f.read()
        else:
            html_template = DEFAULT_TEMPLATE
    
    # 替换模板变量
    html_content = html_template.replace("{{content}}", content)
    html_content = html_content.replace("{{title}}", title or "文档")
    html_content = html_content.replace("{{author}}", author or "")
    html_content = html_content.replace("{{date}}", datetime.now().strftime("%Y-%m-%d"))
    
    # 生成PDF
    HTML(string=html_content, base_url=str(SKILL_DIR)).write_pdf(output)
    print(f"✅ PDF已生成: {output}")


def reportlab_generate(output, doc_type="document", title=None, author=None, data=None):
    """使用ReportLab生成PDF"""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib import colors
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    
    # 注册中文字体
    font_path = check_chinese_font()
    if font_path:
        try:
            pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
            chinese_font = 'ChineseFont'
        except:
            chinese_font = 'Helvetica'
    else:
        chinese_font = 'Helvetica'
    
    # 创建文档
    doc = SimpleDocTemplate(output, pagesize=A4,
                           rightMargin=2*cm, leftMargin=2*cm,
                           topMargin=2*cm, bottomMargin=2*cm)
    
    # 样式
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontName=chinese_font,
        fontSize=24,
        spaceAfter=30
    )
    body_style = ParagraphStyle(
        'ChineseBody',
        parent=styles['Normal'],
        fontName=chinese_font,
        fontSize=12,
        leading=20
    )
    
    elements = []
    
    if doc_type == "table" and data:
        # 表格类型
        data_dict = json.loads(data) if isinstance(data, str) else data
        headers = data_dict.get("headers", [])
        rows = data_dict.get("rows", [])
        
        # 标题
        if title:
            elements.append(Paragraph(title, title_style))
            elements.append(Spacer(1, 20))
        
        # 创建表格
        table_data = [headers] + rows
        table = Table(table_data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), chinese_font),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
            ('FONTNAME', (0, 1), (-1, -1), chinese_font),
            ('FONTSIZE', (0, 1), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')])
        ]))
        elements.append(table)
    
    elif doc_type == "certificate":
        # 证书类型
        elements.append(Spacer(1, 100))
        elements.append(Paragraph("证书", title_style))
        elements.append(Spacer(1, 50))
        elements.append(Paragraph(f"兹证明 {title or '获得者'}", body_style))
        elements.append(Spacer(1, 20))
        elements.append(Paragraph(author or "颁发机构", body_style))
        elements.append(Spacer(1, 20))
        elements.append(Paragraph(datetime.now().strftime("%Y年%m月%d日"), body_style))
    
    elif doc_type == "invoice":
        # 发票类型
        elements.append(Paragraph("发票 / Invoice", title_style))
        elements.append(Spacer(1, 30))
        elements.append(Paragraph(f"日期: {datetime.now().strftime('%Y-%m-%d')}", body_style))
        elements.append(Spacer(1, 20))
        if title:
            elements.append(Paragraph(f"项目: {title}", body_style))
            elements.append(Spacer(1, 20))
    
    else:
        # 默认文档
        if title:
            elements.append(Paragraph(title, title_style))
            elements.append(Spacer(1, 20))
        if author:
            elements.append(Paragraph(f"作者: {author}", body_style))
            elements.append(Spacer(1, 30))
    
    doc.build(elements)
    print(f"✅ PDF已生成: {output}")


def main():
    parser = argparse.ArgumentParser(description="精美PDF生成器")
    parser.add_argument("--content", "-c", help="直接提供内容")
    parser.add_argument("--file", "-f", help="从文件读取内容")
    parser.add_argument("--output", "-o", default="output.pdf", help="输出文件路径")
    parser.add_argument("--type", "-t", default="document", 
                       choices=["report", "document", "ebook", "resume", "table", "certificate", "invoice"],
                       help="文档类型")
    parser.add_argument("--template", help="自定义模板文件路径")
    parser.add_argument("--title", help="文档标题")
    parser.add_argument("--author", help="作者")
    parser.add_argument("--data", help="表格数据(JSON格式)")
    parser.add_argument("--font", help="自定义字体文件路径")
    
    args = parser.parse_args()
    
    # 获取内容
    content = ""
    if args.content:
        content = args.content
    elif args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            content = f.read()
    elif args.type not in ["table", "certificate", "invoice"]:
        print("❌ 错误: 请提供内容 (--content 或 --file)")
        sys.exit(1)
    
    # 选择引擎
    if args.type in ["table", "certificate", "invoice"]:
        # ReportLab引擎
        reportlab_generate(
            output=args.output,
            doc_type=args.type,
            title=args.title,
            author=args.author,
            data=args.data
        )
    else:
        # WeasyPrint引擎
        weasyprint_generate(
            content=content,
            output=args.output,
            template=args.template,
            title=args.title,
            author=args.author,
            doc_type=args.type
        )


# 默认HTML模板
DEFAULT_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        @page {
            size: A4;
            margin: 2cm;
        }
        body {
            font-family: 'Noto Sans SC', 'WenQuanYi Zen Hei', 'WenQuanYi Micro Hei', sans-serif;
            line-height: 1.8;
            color: #333;
        }
        h1 {
            color: #2c3e50;
            text-align: center;
            border-bottom: 3px solid #3498db;
            padding-bottom: 15px;
        }
        h2 {
            color: #34495e;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }
        .meta {
            text-align: center;
            color: #7f8c8d;
            margin-bottom: 30px;
        }
        .content {
            text-align: justify;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #bdc3c7;
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: #2c3e50;
            color: white;
        }
        tr:nth-child(even) {
            background-color: #ecf0f1;
        }
        code {
            background-color: #f8f9fa;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: monospace;
        }
        blockquote {
            border-left: 4px solid #3498db;
            margin: 20px 0;
            padding: 10px 20px;
            background-color: #f8f9fa;
        }
    </style>
</head>
<body>
    <h1>{{title}}</h1>
    <div class="meta">
        {{author}} | {{date}}
    </div>
    <div class="content">
        {{content}}
    </div>
</body>
</html>
"""


if __name__ == "__main__":
    main()
