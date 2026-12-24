# 墨青 UIUX Skill（给 vibe coding agent 用）

不懂设计也能让 agent 做出不丑、不乱、不 AI 味的界面：风格/字号/间距/按钮/列宽/过滤/注释/分页全部有写死规矩，交付前有机械守卫可跑。

适用：后台、数据报告、工具页、工作台、列表/详情页。不适用：品牌官网、营销落地页、移动 App（只兜底规矩层）。

## 安装（Claude Code）
本仓库根目录就是 Skill 本体。克隆后把整个目录拷到目标位置并改名为 `xiaobing-uiux`：
- 全局：`~/.claude/skills/xiaobing-uiux/`
- 或单项目（推荐）：`<项目>/.claude/skills/xiaobing-uiux/`

```bash
git clone https://github.com/ryanlxb/uiux-xiao.git
cp -r uiux-xiao <项目>/.claude/skills/xiaobing-uiux
```

装好后做页面类任务自动触发；也可显式说「用墨青 UIUX skill 做这个页面」。

## 结构
- `SKILL.md` — agent 执行入口：触发描述、七步流程、硬红线
- `references/rules.md` — 完整规矩（v1.2）
- `references/tokens.css` — 设计变量唯一来源，复制进项目后引用
- `references/components.css` — 通用组件层（适配类名）
- `examples/good-vs-bad.md` — 好坏对照自查锚点
- `examples/sample-page.css` — 样本页专属样式，只看数值不照搬
- `scripts/check_ui.py` — 机械守卫：`python3 scripts/check_ui.py <文件或目录>`

## 验收
agent 交付页面时应同时给出：守卫全过输出 + 全页审计清单 + 未做项说明。缺任何一项，让它补。

MIT License，见 LICENSE。版本记录见 CHANGELOG.md。
