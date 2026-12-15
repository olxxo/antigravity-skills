# Antigravity Skills

个人 Antigravity Agent 技能合集仓库，按 Antigravity 标准 `skills/<skill-name>/` 结构组织，便于跨设备同步或分享给他人使用。

## 技能列表

| Skill | 路径 | 简介 |
| :--- | :--- | :--- |
| `textbook-review-pdf` | [`skills/textbook-review-pdf/`](./skills/textbook-review-pdf/) | 从教材 PDF（支持文本型与扫描版）生成学术出版级 LaTeX 风格复习讲义 PDF，内置 KaTeX 数学排版、三线表、多色知识卡片、习题精选解析与视觉核验闭环。效果参考：[`Ch5RealQuadraticFormsReview.pdf`](./skills/textbook-review-pdf/examples/Ch5RealQuadraticFormsReview.pdf) |

## 安装方式

将 `skills/` 下的任意技能文件夹复制到以下任一目录即可自动生效：

1. **全局生效（推荐，对所有工作区可用）**：
   - Windows: `%USERPROFILE%\.gemini\config\skills\<skill-name>\`
   - macOS / Linux: `~/.gemini/config/skills/<skill-name>/`
2. **仅当前项目生效**：
   - `<项目根目录>\.agents\skills\<skill-name>\`

各技能的具体依赖与使用示例请查看对应目录下的 `README.md` 与 `SKILL.md`。
