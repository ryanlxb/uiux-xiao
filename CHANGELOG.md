# Changelog

## v1.7 (2026-12-26)
抽屉详情规范按真实项目（JFrog 扫描 Portal）样本定版，用户确认形态后沉淀：
- 判定线：看完就关用抽屉，要在里面干活跳详情页双栏；保留「在新页面打开」出口
- 悬浮抽屉：四边留白 12、全圆角、宽 600；遮罩淡入、260ms 缓出滑入、内容分段上浮淡入（50ms 间隔）
- 结构：头部标题+徽标 → 操作行（高频主色、其余描边）→ 策略提示（中性底，琥珀只给真警告）→ 概要卡 → 分段内容 → 固定操作脚
- 优化修正：kv 长值字段跨整行（标识符不再单词中间断行）、选中行青染+左青线、行点击/切换/Esc/焦点归还/URL detail 参数同步
- markup 附抽屉标记契约与行点击参照 JS；MQ 条款 38 → 39（MQ-DRAWER-1）

## v1.6 (2026-12-24)
4 个独立试用者实测（库存/财务/设置/工单四页）后修 16 项，不加新组件、专修组合决策与守卫：
- 守卫 bug：CSS 注释污染列宽分组误报 FAIL → 解析前剥注释；主按钮计数排除抽屉/弹窗浮层
- 判定线：筛选 ≤5 chips / >5 下拉 / >8 可搜索；≥6 列或长文本列用 fixed 百分比列宽
- 组合规则：hero 与 KPI 取舍、开关与保存语义二选一、Tabs 保存作用域、详情页主按钮归属
- 契约补齐：大金额缩写与涨跌色（MQ-NUM-1）、图表标记/单位/负值（MQ-CHART-1）、详情双栏 8/4+评论/附件组件（MQ-DETAIL-1）、业务状态徽标词表、表单宽度预算（.form-card 720）
- markup 附菜单/抽屉/combo 最小 JS 参照实现，防行为契约偷工
- MQ 条款 34 → 38

## v1.5 (2026-12-24)
补 P1 六项，组件覆盖从产品级到完整级（MQ 条款 28 → 34）：
- Tooltip/Popover（MQ-TIP-1）：一句话补充 vs 点击面板分工，键盘可达
- 面包屑（MQ-CRUMB-1）、步骤条（MQ-STEP-1）、时间线（MQ-TL-1）
- 可搜索下拉 combo（MQ-COMBO-1）：过滤高亮、键盘全通、无结果空状态
- 表单验证契约（MQ-VALID-1）：失焦+提交校验、错误说明改法、汇总锚点、防重复提交
- README 风格预览三图（列表浅色/深色/表单设置）随 v1.4 后补入

## v1.4 (2026-12-24)
覆盖审计 + 全要素压力测试后补 P0 五项（此前菜单/Tabs/表单控件族全文零覆盖，生成必现编）：
- 菜单 menu（MQ-MENU-1）：宽 192–280/项高 32/危险项分隔 + Esc/方向键/焦点归还契约
- Tabs（MQ-TAB-1）：下划线+主色定死，与 chips 墨色选中分工写明
- 表单控件族（MQ-FORM-1）：checkbox/radio/开关（移动旋钮同步放大）/滑杆/日期/上传（键盘可达）
- 表格选择列 48px 例外、排序 aria-sort、批量条（MQ-SEL-1）
- 头像三档/叠放、进度条高 8+语义色（MQ-AVA-1）；MQ 条款 23 → 28 条
- 守卫：同文件 primary 主按钮 >1 警告；修 :focus-visible 只改背景时的焦点环误报
- demo.html 增加 Tabs/用户菜单/头像组/进度条参照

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
