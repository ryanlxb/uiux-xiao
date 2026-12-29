#!/usr/bin/env python3
"""墨青 UI 机械守卫 v1.6：逐文件检查可自动验的门槛，输出 文件:行号。

用法: python3 check_ui.py <文件或目录> [...] [--strict]
退出码: 0=无 FAIL（WARN 不拦截，--strict 时 WARN 也拦截）, 1=有 FAIL, 2=用法错误。
支持: html/htm/css/scss/less/vue/jsx/tsx/js/ts/svelte/astro。
人工门槛（首屏预算/空白占比/注释位置/控件去重/构图）不在此脚本内，
按 SKILL.md 审计流程逐页过；守卫全过不等于页面合格。
"""
import os
import re
import sys
from collections import Counter, defaultdict

EXTS = {"html", "htm", "css", "scss", "less", "vue", "jsx", "tsx", "js", "ts", "svelte", "astro"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git", ".next", "coverage", "fixtures-bad"}
# 目录扫描时跳过的历史冻结样本（显式传文件路径时照常检查）
SKIP_FILES = {"sample-page.css"}
FONT_SCALE = {12, 13, 14, 15, 16, 18, 20, 24, 28, 32}
CONTROL_HEIGHTS = {32, 40, 44, 48}
TAILWIND_PALETTE = (
    "slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|"
    "cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose"
)

fails = []
warns = []


def fail(path, line, rule, msg):
    fails.append(f"FAIL {path}:{line} [{rule}] {msg}")


def warn(path, line, rule, msg):
    warns.append(f"WARN {path}:{line} [{rule}] {msg}")


def strip_comments(text):
    """剥 CSS /* */ 与 HTML <!-- --> 注释，保留换行以维持行号。
    试用实测事故：列宽规则前的注释被拼进选择器分组导致误报 FAIL。"""
    def blank(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", blank, text, flags=re.S)
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    return text


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def collect(paths):
    files = []
    for p in paths:
        if os.path.isdir(p):
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for n in names:
                    if n in SKIP_FILES:
                        continue
                    if "." in n and n.rsplit(".", 1)[-1].lower() in EXTS:
                        files.append(os.path.join(root, n))
        elif os.path.isfile(p):
            files.append(p)
        else:
            print(f"FAIL 路径不存在: {p}")
            return None
    return sorted(set(files))


def strip_var_defs(text):
    """去掉变量定义（--x: 值;），剩下的裸色值才算违规。保留换行以对齐行号。"""
    def blank(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    return re.sub(r"--[\w-]+\s*:[^;{}]+[;}]", blank, text)


def luminance(hexcolor):
    h = hexcolor.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast(a, b):
    x, y = sorted([luminance(a), luminance(b)], reverse=True)
    return (x + 0.05) / (y + 0.05)


def check_colors(path, text):
    body = strip_var_defs(text)
    # 去掉注释，避免注释里的色值误报（保留行号）
    body = re.sub(r"/\*.*?\*/", lambda m: "".join("\n" if c == "\n" else " " for c in m.group(0)),
                  body, flags=re.S)
    for m in re.finditer(r"#[0-9a-fA-F]{3,8}\b", body):
        fail(path, line_of(body, m.start()), "MQ-COL-1", f"裸色值 {m.group(0)}，改用 tokens 变量")
    for m in re.finditer(r"\b(?:rgb|rgba|hsl|hsla|oklch|oklab)\s*\(", body):
        fail(path, line_of(body, m.start()), "MQ-COL-1", f"裸颜色函数 {m.group(0)}…，改用 tokens 变量")
    for m in re.finditer(rf"\b(?:bg|text|border|ring|fill|stroke|from|via|to)-(?:{TAILWIND_PALETTE})-\d{{2,3}}\b", text):
        fail(path, line_of(text, m.start()), "MQ-COL-1",
             f"Tailwind 调色板类 {m.group(0)}，映射到 tokens 变量（见 references/frameworks.md）")
    for m in re.finditer(r"linear-gradient\([^)]*(?:purple|violet|indigo)[^)]*(?:blue|cyan)|"
                          r"linear-gradient\([^)]*(?:blue|cyan)[^)]*(?:purple|violet|indigo)", text, re.I):
        fail(path, line_of(text, m.start()), "MQ-TABOO-1", "紫蓝渐变（AI 味禁忌）")
    for m in re.finditer(r"linear-gradient\(([^)]*)\)", text):
        hues = re.findall(r"#([0-9a-fA-F]{6})", m.group(1))
        def is_purple_blue(h):
            r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
            return b > 140 and b > r and g < b - 30
        if len(hues) >= 2 and all(is_purple_blue(h) for h in hues):
            fail(path, line_of(text, m.start()), "MQ-TABOO-1", "紫蓝系渐变（AI 味禁忌）")


def check_typography_spacing(path, text):
    for m in re.finditer(r"font-size\s*:\s*([\d.]+)(px|rem|em)", text):
        px = float(m.group(1)) * (16 if m.group(2) in ("rem", "em") else 1)
        if px < 12:
            fail(path, line_of(text, m.start()), "MQ-TYP-1", f"字号 {px:g}px 小于 12px 下限")
        elif px not in FONT_SCALE:
            warn(path, line_of(text, m.start()), "MQ-TYP-1",
                 f"字号 {px:g}px 不在阶梯 {sorted(FONT_SCALE)} 内，改用 var(--fs-*)")
    for m in re.finditer(r"text-\[([\d.]+)px\]", text):
        if float(m.group(1)) < 12:
            fail(path, line_of(text, m.start()), "MQ-TYP-1", f"Tailwind 任意字号 {m.group(1)}px 小于 12px")
    for m in re.finditer(r"(?:padding|margin|gap|row-gap|column-gap)(?:-(?:top|right|bottom|left))?\s*:\s*([^;{}]+)", text):
        for v in re.findall(r"(?<![\w.-])(\d+)px", m.group(1)):
            n = int(v)
            if n > 2 and n % 4 != 0:
                warn(path, line_of(text, m.start()), "MQ-SPC-1",
                     f"间距 {n}px 不是 4 的倍数，改用 var(--sp-*)")
                break


def check_layout(path, text, ctx=None):
    for m in re.finditer(r"grid-template-columns\s*:\s*auto\s+(?:1fr|minmax\(0,\s*1fr\))\s+auto", text):
        fail(path, line_of(text, m.start()), "MQ-LAY-2", "auto/1fr/auto 高危列（事故 A：一大坨）")
    for m in re.finditer(r"(?<!max-)(?<!min-)width\s*:\s*(\d{4,})px", text):
        if int(m.group(1)) > 1600:
            fail(path, line_of(text, m.start()), "MQ-LAY-3", f"写死宽度 {m.group(1)}px > 1600")
    for m in re.finditer(r"body\s*\{[^}]*overflow-x\s*:\s*hidden", text):
        fail(path, line_of(text, m.start()), "MQ-LAY-3", "body overflow-x:hidden 掩盖横向溢出")
    if re.search(r"<table|table\.data|\.table-wrap", text):
        # 列宽地板/数字等宽通常在外部 CSS：看本次扫描的全部文件（逐文件查色值字号，项目级查这两项）
        pool = text + (ctx or "")
        if "min-width" not in pool and "table-layout" not in pool:
            if re.search(r'<link[^>]+rel="stylesheet"', text) and not ctx:
                warn(path, 1, "MQ-LAY-1", "有表格且引用外部样式但未纳入扫描，无法验列宽地板，请把 CSS 一起传入")
            else:
                fail(path, 1, "MQ-LAY-1", "有表格但扫描范围内无 min-width/table-layout 列宽地板")
        if "tabular-nums" not in pool:
            warn(path, 1, "MQ-TYP-2", "数据表未声明 tabular-nums 数字等宽")
    # nth-child 列宽百分比合计（按选择器前缀分组）
    groups = defaultdict(float)
    group_line = {}
    for m in re.finditer(r"([^{}]+?)th:nth-child\(\d+\)\s*\{[^}]*?width\s*:\s*([\d.]+)%", text):
        # 分组键只取选择器本身：去掉 <style> 标签与前置空白/注释残留
        key = re.sub(r"<[^>]+>", " ", m.group(1)).strip().split(",")[-1].strip()
        key = " ".join(key.split())
        groups[key] += float(m.group(2))
        group_line[key] = line_of(text, m.start())
    for key, total in groups.items():
        if not 98 <= total <= 102:
            fail(path, group_line[key], "MQ-LAY-1", f"列宽合计 {total:g}%（{key}），应为 100%")
    # 按钮高度三档
    for m in re.finditer(r"\.btn[^{]*\{[^}]*?(?:height|min-height)\s*:\s*(\d+)px", text):
        if int(m.group(1)) not in CONTROL_HEIGHTS:
            warn(path, line_of(text, m.start()), "MQ-BTN-1",
                 f"按钮高 {m.group(1)}px 不在三档 {sorted(CONTROL_HEIGHTS)} 内")


def check_a11y_motion(path, text):
    has_transition = re.search(r"transition\s*:|animation\s*:|@keyframes", text)
    if has_transition and "prefers-reduced-motion" not in text:
        warn(path, line_of(text, has_transition.start()), "MQ-MOT-1",
             "有过渡/动画但本文件无 prefers-reduced-motion（若全局样式已覆盖可忽略）")
    for m in re.finditer(r":focus-visible\s*\{([^}]*)\}", text):
        body = m.group(1).replace(" ", "")
        # 只查改了 outline 的规则；只改背景的 :focus-visible 不覆盖全局焦点环，不误报
        if "outline" in body and ("outline:2px" not in body or "outline-offset:2px" not in body):
            warn(path, line_of(text, m.start()), "MQ-A11Y-1",
                 "焦点环偏离写死规格 outline:2px + outline-offset:2px")
    for m in re.finditer(r"<button[^>]*>\s*([\U0001F300-\U0001FAFF☀-➿])", text):
        fail(path, line_of(text, m.start()), "MQ-TABOO-2", "emoji 当功能图标，改线性 SVG")
    # 主按钮计数：抽屉/弹窗是独立层，其内主按钮不计入一屏（试用实测误报）
    layered = re.sub(r"<aside\b[^>]*\bdrawer\b.*?</aside>", "", text, flags=re.S | re.I)
    layered = re.sub(r"<div\b[^>]*\bmodal\b[^>]*>(?:[^<]|<(?!/div>))*?</div>", "", layered, flags=re.S | re.I)
    primaries = re.findall(r'class(?:Name)?=["\'][^"\']*\bprimary\b', layered)
    if len(primaries) > 1:
        warn(path, 1, "MQ-BTN-1",
             f"同文件 {len(primaries)} 个 primary 主按钮（浮层内不计），一屏只许一个（长页按区块人工判断）")
    for m in re.finditer(r"<img\b(?![^>]*\b(?:width|height)\s*=)[^>]*>", text):
        warn(path, line_of(text, m.start()), "MQ-LAY-4", "img 无 width/height，布局偏移风险")
    for m in re.finditer(r"<input\b[^>]*placeholder\s*=[^>]*>", text):
        tag = m.group(0)
        if "aria-label" not in tag and "id=" not in tag:
            warn(path, line_of(text, m.start()), "MQ-A11Y-2",
                 "input 只有 placeholder 无 label/aria-label（placeholder 不冒充标签）")


def check_breakpoints(path, text):
    if not re.search(r"@media|@container", text):
        return
    bps = {int(x) for x in re.findall(r"@media[^{]*max-width\s*:\s*(\d+)px", text)}
    if bps and min(bps) > 760:
        warn(path, 1, "MQ-RES-1", f"最小断点 {min(bps)}px，未覆盖 760/640 移动档")
    if 0 < len(bps) < 3:
        warn(path, 1, "MQ-RES-1", f"只有 {len(bps)} 档断点 {sorted(bps)}，规矩要求多档真变化")


def check_contrast_tokens(path, text):
    """解析 :root 与深色块里的 --text-*/--page/--surface，实算对比度分级。"""
    blocks = []
    for m in re.finditer(r"(:root[^{]*)\{([^}]*)\}", text):
        blocks.append((m.group(1), m.group(2), line_of(text, m.start())))
    for selector, body, line in blocks:
        vars_ = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,6})\b", body))
        if "--text-1" not in vars_ or "--page" not in vars_:
            continue
        mode = "深色" if "dark" in selector or "not(" in selector else "浅色"
        tiers = [("--text-1", 10), ("--text-2", 7), ("--text-3", 4.5)]
        for var, target in tiers:
            if var not in vars_:
                continue
            for bg in ("--page", "--surface"):
                if bg not in vars_:
                    continue
                ratio = contrast(vars_[var], vars_[bg])
                if ratio < target:
                    fail(path, line, "MQ-COL-2",
                         f"{mode} {var} 对 {bg} 对比度 {ratio:.2f} < {target}")


def check_duplicate_selectors(path, text):
    if not path.endswith((".css", ".scss", ".less")):
        return
    # 只看顶层（去掉 @media 块内部，媒体内重复是正常响应式）
    top = re.sub(r"@media[^{]*\{(?:[^{}]|\{[^{}]*\})*\}", "", text, flags=re.S)
    selectors = []
    for m in re.finditer(r"(^|\})\s*([^{}@]+?)\s*\{", top):
        sel = " ".join(m.group(2).split())
        if sel and not sel.startswith(("from", "to")) and "%" not in sel:
            selectors.append(sel)
    for sel, count in Counter(selectors).items():
        if count > 1:
            warn(path, 1, "MQ-CSS-1", f"选择器 {sel!r} 顶层重复定义 {count} 次（补丁叠层）")


def check_nav(path, text):
    """MQ-NAV-1 可自动验部分：侧栏导航项图标必带、选中项 aria-current。
    只查 class 含 nav-btn/nav-item 的 button/a；JSX 动态渲染（{...}）跳过不误报。"""
    for m in re.finditer(r"<(button|a)\b[^>]*class(?:Name)?=[\"'][^\"']*\bnav-(?:btn|item)\b[^\"']*[\"'][^>]*>(.*?)</\1>",
                         text, flags=re.S | re.I):
        tag, inner = m.group(0), m.group(2)
        if "{" in inner:  # 动态内容，图标可能由变量注入，人工审计
            continue
        label = re.sub(r"<[^>]+>", "", inner).strip()[:20] or "(无文字)"
        if "<svg" not in inner and "<img" not in inner:
            fail(path, line_of(text, m.start()), "MQ-NAV-1",
                 f"侧栏导航「{label}」无图标（纯文字导航不合格，图标 18 必带）")
        if re.search(r"\bactive\b", tag.split(">",1)[0]) and "aria-current" not in tag.split(">",1)[0]:
            warn(path, line_of(text, m.start()), "MQ-NAV-1",
                 f"侧栏导航「{label}」选中态缺 aria-current=\"page\"")


def main(argv):
    strict = "--strict" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 2
    files = collect(paths)
    if files is None:
        return 1
    if not files:
        print("FAIL 没有可检查的文件（支持 html/css/vue/jsx/tsx 等，见 --help 说明）")
        return 1
    contents = {}
    for path in files:
        try:
            with open(path, encoding="utf-8", errors="ignore") as f:
                contents[path] = strip_comments(f.read())
        except OSError as e:
            fail(path, 1, "IO", f"读取失败: {e}")
    css_ctx = "\n".join(t for pth, t in contents.items()
                         if pth.rsplit(".", 1)[-1].lower() in ("css", "scss", "less", "vue", "svelte"))
    for path, text in contents.items():
        check_colors(path, text)
        check_typography_spacing(path, text)
        check_layout(path, text, css_ctx)
        check_a11y_motion(path, text)
        check_breakpoints(path, text)
        check_contrast_tokens(path, text)
        check_duplicate_selectors(path, text)
        check_nav(path, text)
    for line in fails + warns:
        print(line)
    print(f"\n守卫结果：检查 {len(files)} 个文件，FAIL {len(fails)}，WARN {len(warns)}")
    print("注意：首屏预算/空白占比/注释位置/控件去重等人工门槛需按 SKILL.md 审计流程逐页过，"
          "守卫全过不等于页面合格。")
    if fails or (strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
