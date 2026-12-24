# 墨青 UIUX Skill（给 vibe coding agent 用）

## 安装（Claude Code）
把整个 `xiaobing-uiux/` 目录拷到：
- 全局：`~/.claude/skills/xiaobing-uiux/`
- 或单项目：`<项目>/.claude/skills/xiaobing-uiux/`

装好后，做页面类任务会自动触发；也可显式说「用墨青 UIUX skill 做这个页面」。

## 结构
- `SKILL.md` — agent 执行入口：触发描述、流程、红线
- `references/rules.md` — 完整规矩（v1.1）
- `references/tokens.css` — 设计变量，复制进项目后引用
- `references/starter.css` — 组件样式参考（适配类名，不照搬排版）
- `scripts/check_ui.py` — 机械守卫：`python3 scripts/check_ui.py <文件或目录>`

## 验收
agent 交付页面时应同时给出：守卫全过输出 + 全页审计清单 + 未做项说明。缺任何一项，让它补。
