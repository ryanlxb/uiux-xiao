# 墨青 UIUX Skill（给 vibe coding agent 用）

不懂设计也能让 agent 做出不丑、不乱、不 AI 味的界面：风格/字号/间距/按钮/列宽/过滤/注释/分页全部有写死规矩，交付前有机械守卫可跑。

![墨青预览](examples/preview.svg)

适用：后台、数据报告、工具页、工作台、列表/详情页、表单/设置页。不套风格：品牌官网、营销落地页、移动 App（只守规矩层：布局预算/对比度/禁忌）。

先看成品：克隆后用浏览器打开 `examples/demo.html`，是 tokens + components 拼出的完整列表页（浅/深色跟随系统）。

## 安装

### Claude Code（推荐单项目安装）
```bash
git clone https://github.com/ryanlxb/uiux-xiao.git
mkdir -p <项目>/.claude/skills/xiaobing-uiux
# 用 git archive 导出，不把 .git 带进 skill 目录
git -C uiux-xiao archive HEAD | tar -x -C <项目>/.claude/skills/xiaobing-uiux
```
全局安装把目标换成 `~/.claude/skills/xiaobing-uiux`（已有大量全局 Skill 时不推荐，描述预算会被稀释）。装好后做页面类任务自动触发；也可显式说「用墨青 UIUX skill 做这个页面」。

更新：`git -C uiux-xiao pull` 后重复上面的导出覆盖；版本号见 CHANGELOG，仓库 tag 与版本对应（v1.3 起）。

### 其他 agent（Codex / Cursor 等）
把本仓库放进项目（如 `docs/uiux-skill/`），在 `AGENTS.md` / 规则文件里加一行：
`做任何后台/报告/列表/表单页面前，先读 docs/uiux-skill/SKILL.md 并按其流程执行，交付前跑 python3 docs/uiux-skill/scripts/check_ui.py <改动文件>`。

## 结构
- `SKILL.md` — agent 执行入口：触发描述、适用范围、七步流程、硬红线
- `references/rules.md` — 完整规矩 + MQ 条款表（每条编号对应守卫或人工验收）
- `references/tokens.css` — 设计变量唯一来源（颜色/字号/间距/控件高），复制进项目后引用
- `references/components.css` — 通用组件层（无样本专属类，适配类名不改数值）
- `references/markup.md` — 标记契约：DOM 结构、ARIA、状态行为
- `references/frameworks.md` — Tailwind/React/Vue/shadcn 映射与已有设计系统合并规则
- `examples/demo.html` — 可打开的成品参照页
- `examples/preview.svg` — 风格预览图
- `examples/good-vs-bad.md` — 好坏对照自查锚点
- `examples/sample-page.css` — 历史样本冻结样式，只看数值不照搬
- `scripts/check_ui.py` — 机械守卫：`python3 scripts/check_ui.py <文件或目录>`（逐文件、支持 jsx/tsx，FAIL/WARN 分级）
- `tests/` — 守卫自测夹具（好页应全过、坏页应被拦）

## 验收
agent 交付页面时应同时给出：守卫输出（FAIL 为零，WARN 逐条说明）+ 全页审计清单（引 MQ 编号）+ 未做项说明。缺任何一项，让它补。注意守卫是粗筛：首屏预算、注释位置、控件去重靠人工审计，守卫全过不等于页面合格。

MIT License，见 LICENSE。版本记录见 CHANGELOG.md。
