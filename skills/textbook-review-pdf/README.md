# textbook-review-pdf (Antigravity Skill)

将教材 PDF（支持**文本型**与**扫描图片型**）自动整理为学术出版级 LaTeX 风格复习讲义 PDF 的 Antigravity 技能包。

## 包含内容

```text
textbook-review-pdf/
├── SKILL.md                  # 技能主说明与 6 步工作流规范
├── README.md                 # 安装与使用说明（本文件）
├── examples/
│   └── Ch5RealQuadraticFormsReview.pdf  # 排版与内容效果参考样例
├── resources/
│   └── template.html         # A4 学术讲义 HTML/CSS/KaTeX 样板
└── scripts/
    ├── slice_pdf.py          # 教材 PDF 检测与按书页偏移量切片工具
    └── render_pdf.ps1        # Chrome / Edge 无头渲染脚本（Windows）
```

## 效果参考

- 样例 PDF：[`examples/Ch5RealQuadraticFormsReview.pdf`](./examples/Ch5RealQuadraticFormsReview.pdf)（《线性代数讲义》第 5 章实二次型复习讲义参考样例，展示页眉页脚、知识脉络总览、目录、定义/定理/易错警示/点评卡片、三线表及习题解析的最终呈现效果）。

## 环境依赖

- **Python 3.9+**，并安装 `pypdf`：`pip install pypdf`
- **Google Chrome** 或 **Microsoft Edge**（用于无头 HTML 转 PDF 及加载 KaTeX 数学字体）

## 安装方法

将压缩包内的 `textbook-review-pdf/` 文件夹解压到以下任一目录即可自动生效：

1. **全局生效（推荐，对所有工作区可用）**：
   - Windows: `%USERPROFILE%\.gemini\config\skills\textbook-review-pdf\`
   - macOS / Linux: `~/.gemini/config/skills/textbook-review-pdf/`
2. **仅当前项目生效**：
   - `<你的项目根目录>\.agents\skills\textbook-review-pdf\`

## 使用示例

安装后，在新会话中直接引用教材 PDF 并说明章节范围即可自动触发，例如：

- `阅读第 4 章内容及习题四，为我生成第 4 章完整复习讲义 PDF，附加几道经典习题解析。`
- `帮我整理这本教材第 1–3 章的综合复习讲义 PDF，包含跨章串联和每章精选习题。`
