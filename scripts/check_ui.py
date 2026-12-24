#!/usr/bin/env python3
"""墨青 UI 机械守卫：对任意 HTML/CSS/Vue 文件跑可自动验的门槛。
用法: python3 check_ui.py <文件或目录> [...]
退出码 0=全过, 1=有 FAIL。人工门槛（首屏/空白/构图）不在此脚本内，按 SKILL.md 审计流程执行。
"""
import re, sys, os

def read(p):
    try: return open(p, encoding="utf-8", errors="ignore").read()
    except Exception: return ""

def collect(paths):
    files=[]
    for p in paths:
        if os.path.isdir(p):
            for root,_,names in os.walk(p):
                if "node_modules" in root: continue
                files += [os.path.join(root,n) for n in names if n.rsplit(".",1)[-1] in ("html","css","vue","scss")]
        elif os.path.isfile(p): files.append(p)
    return files

def main():
    files=collect(sys.argv[1:] or ["."])
    if not files:
        print("FAIL 没有可检查的文件"); return 1
    blob="\n".join(read(f) for f in files)
    results=[]
    def gate(name, ok, detail=""):
        results.append((name,bool(ok),detail))
    # MQ-COL-1 零硬编码颜色（变量定义区之外）
    stripped=re.sub(r':root[^{]*\{[^}]*\}','',blob)
    stripped=re.sub(r'--[\w-]+\s*:[^;]+;','',stripped)
    hexes=sorted(set(re.findall(r'#[0-9a-fA-F]{3,8}\b',stripped)))
    gate("MQ-COL-1 零硬编码颜色", not hexes, f"裸色值: {hexes[:8]}" if hexes else "")
    # 字号下限
    sizes=[float(x) for x in re.findall(r'font-size\s*:\s*([\d.]+)px',blob)]
    gate("字号下限≥12px", not sizes or min(sizes)>=12, f"min={min(sizes)}" if sizes else "未声明")
    # 焦点环规格
    gate("焦点环规格 outline 2px+offset 2px", "outline-offset" in blob and ":focus-visible" in blob or "outline-offset:2px" in blob.replace(" ",""))
    # 减动效
    gate("prefers-reduced-motion", "prefers-reduced-motion" in blob)
    # 数字等宽
    gate("tabular-nums 数字等宽", "tabular-nums" in blob)
    # 禁忌：紫蓝渐变/酸性绿/纯黑底
    low=blob.lower()
    gate("无紫蓝渐变/酸性绿", "#7c3aed" not in low and "#00ff00" not in low and "#39ff14" not in low)
    # 事故A模式：auto 1fr auto 承接长文本的高危 grid
    gate("无 auto/1fr/auto 高危列", not re.search(r'grid-template-columns\s*:\s*auto\s+(1fr|minmax\(0,1fr\))\s+auto',blob))
    # 布局静态检查：固定宽度溢出 / 表格无地板 / chips 竖堆风险
    wide=[int(x) for x in re.findall(r'(?<!max-)(?<!min-)width\s*:\s*(\d{4,})px',blob)]
    gate("无>1600px写死宽度", not [w for w in wide if w>1600], f"widths={wide[:5]}")
    if re.search(r'<table|\.table-wrap',blob):
        gate("表格有 min-width 地板", "min-width" in blob)
    gate("无 body overflow-x 掩盖溢出", not re.search(r'body\s*\{[^}]*overflow-x\s*:\s*hidden',blob))
    # 响应式断点至少两档
    bps=set(re.findall(r'@media[^{]*max-width\s*:\s*(\d+)px',blob))
    gate("响应式断点≥2档", len(bps)>=2, f"断点: {sorted(bps)}")
    # 表格定宽（有大表时）
    if "<table" in blob or "table" in blob:
        gate("表格 table-layout/min-width 约束", "table-layout" in blob or "min-width" in blob)
    # emoji 功能图标粗检（按钮内 emoji）
    gate("无 emoji 按钮图标", not re.search(r'<button[^>]*>\s*[\U0001F300-\U0001FAFF]',blob))
    fails=0
    for name,ok,detail in results:
        print(("PASS " if ok else "FAIL ")+name+(f"  [{detail}]" if detail and not ok else ""))
        fails += 0 if ok else 1
    print(f"\n守卫结果：{len(results)-fails}/{len(results)} 通过（检查 {len(files)} 个文件）")
    print("注意：首屏预算/空白占比/注释位置/控件去重等人工门槛需按 SKILL.md 审计流程逐页过。")
    return 1 if fails else 0

if __name__=="__main__":
    sys.exit(main())
