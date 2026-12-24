# 框架适配（Tailwind / React / Vue / shadcn / 已有设计系统）

原则：tokens 是唯一数值来源，框架只是引用方式。守卫会拦截 Tailwind 调色板类（`bg-red-500` 等）和任意值字号，映射做对了就不会误报。

## Tailwind v4（CSS-first）

把 tokens.css 的变量映射进 `@theme`，之后只用语义类名：

```css
@import "tailwindcss";
@import "./tokens.css";
@theme inline {
  --color-page: var(--page);
  --color-surface: var(--surface);
  --color-text-1: var(--text-1);
  --color-text-2: var(--text-2);
  --color-text-3: var(--text-3);
  --color-primary: var(--primary);
  --color-primary-hover: var(--primary-hover);
  --radius-sm: var(--radius-sm);
  --radius-md: var(--radius);
}
```

用法：`bg-surface text-text-1 border`（边框色在基础层设为 `var(--border)`）。字号用阶梯类对应 `--fs-*`，不要 `text-[13px]` 任意值；间距用 4 倍数刻度（Tailwind 默认 1 单位=4px，`p-4`=16px 合格，`p-[13px]` 违规 MQ-SPC-1）。

## Tailwind v3（tailwind.config）

```js
theme: { extend: {
  colors: { page:"var(--page)", surface:"var(--surface)", primary:"var(--primary)",
            "text-1":"var(--text-1)", "text-2":"var(--text-2)", "text-3":"var(--text-3)" },
  borderRadius: { sm:"var(--radius-sm)", md:"var(--radius)", lg:"var(--radius-lg)" },
} }
```

tokens.css 在全局样式最前面引入。深色模式用 `data-theme` 属性切换，不用 Tailwind 的 class 策略时二选一、不要两套并存。

## React / Vue

- components.css 的类名直接用，或改名映射到组件库类名；数值不改。
- 状态只切换 class / hidden / aria-expanded，不写内联样式（骨架屏高度等一次性尺寸除外）。
- 抽屉/弹窗焦点管理：打开聚焦、Esc 关闭、焦点归还（见 markup.md）。
- 分页每页行数持久化到 URL search params 或 localStorage（MQ-PAGE-1）。

## shadcn/ui 等组件库

不推翻组件库，把它的 CSS 变量对齐到墨青 tokens（一处映射，全库生效）：

```css
:root{
  --background: var(--page);      --foreground: var(--text-1);
  --card: var(--surface);         --card-foreground: var(--text-1);
  --primary: var(--primary);      --primary-foreground: var(--on-primary);
  --muted: var(--surface-2);      --muted-foreground: var(--text-2);
  --border: var(--border);        --ring: var(--primary);
  --radius: var(--radius);
}
```

注意同名变量冲突：shadcn 的 `--primary` 与墨青同名同义可直接共用；`--radius` 墨青是 16px，shadcn 默认 0.5rem，按墨青覆盖。组件库自带的字号/间距若偏离阶梯，以本 Skill 阶梯为准调整组件类。

## 项目已有设计系统时（合并规则）

1. 先盘点已有变量与组件，不另起炉灶、不双轨并行。
2. 已有系统成熟（有变量、有组件、有规范）：只带走规矩层（预算/地板/注释分级/控件去重/禁忌/MQ 条款），风格与组件用项目自己的；把规矩层冲突项列出来给用户选，不擅自覆盖品牌色。
3. 已有系统只是零散写死数值：用 tokens.css 收编——先建变量映射表，逐文件把裸值换成变量，守卫跑到 FAIL 为零为止。
4. 无论哪种，同一产品只许一套变量来源；发现第二套按事故处理（全产品清扫）。
