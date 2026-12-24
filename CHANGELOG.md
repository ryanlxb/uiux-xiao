# Changelog

## v1.3 (2026-12-24)
按 v1.2 重新审查的 17 项问题完整升级：
- P0 修 tokens.css 深色块缺 `@media (prefers-color-scheme:dark)` 包裹（复制即默认深色）
- P0 对比度实算修正：text-2 #424B54 / text-3 #59626B，达自己定的 ≥7/≥4.5 分级；语义色补 -text 版、深色徽标底色补齐
- tokens 补齐字号（--fs-*）、间距（--sp-*）、控件高（--control-*）变量，规矩数值全部可引用
- components.css 重写：757 行样本沉积 → 干净通用组件层，去样本专属类（findings/inventory/activity 表等）、去重复定义、数值守阶梯与 4 倍数、按钮高统一 32/40/48
- check_ui.py 重写：逐文件检查带行号，支持 jsx/tsx/svelte/astro，查 rgb/hsl/Tailwind 调色板类/rem 字号，实算 tokens 对比度、列宽百分比合计，FAIL/WARN 分级，--strict 模式
- MQ 编号落地：rules 新增条款表，23 条编号逐条对应守卫检查或人工验收方法
- 触发范围收窄：品牌站/落地页/移动 App 不套墨青风格、只守规矩层，SKILL/README/rules 三处一致
- 新增 references/markup.md 标记契约（DOM/ARIA/状态行为）与 references/frameworks.md（Tailwind/React/Vue/shadcn 映射、已有设计系统合并规则）
- 新增 examples/demo.html 成品参照页与 examples/preview.svg 预览图；tests/ 守卫自测夹具
- README 安装改 git archive 导出（不带 .git）、补更新方式与非 Claude Code agent 接入

## v1.2 (2026-12-24)
- starter.css 拆层：references/components.css 通用组件（变量单一来源），样本专属移 examples/sample-page.css
- 守卫扩布局静态检查：高危 grid 变体、写死大宽度、表格地板、body overflow 掩盖
- 新增 examples/good-vs-bad.md 好坏对照
- rules 补适用范围与表单/落地页/图表模式细则
- README 修正安装路径，新增 LICENSE

## v1.1 (2026-12-24)
- 参照外部 DESIGN_SPEC 对照补入 A 组 9 条：条款+守卫配对、零硬编码颜色、动效章、骨架零偏移、来源披露、反套路纪律、语义地标、对比度分级、焦点环规格

## v1.0 (2026-12-24)
- 墨青设计系统定稿：总纲（规矩不是模板、全局一致）、合理展示约束、信息架构、注释分级、分页、交付门槛
