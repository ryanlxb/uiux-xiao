# 标记契约（与 components.css 配套）

组件不只有样式：DOM 结构、ARIA、状态切换照本文件。类名可按项目改名，结构与数值不改。JS 只做状态切换（hidden / .open / aria-expanded），不写内联样式。

## 页面骨架

```html
<div class="shell">
  <aside class="sidebar">
    <div class="brand"><span class="brand-mark"><!-- svg --></span>
      <span><span class="brand-title">产品名</span><br><span class="brand-sub">副标题</span></span></div>
    <nav class="nav" aria-label="主导航">
      <button class="nav-btn active" aria-current="page">总览<span class="nav-count">12</span></button>
      <button class="nav-btn">列表</button>
    </nav>
    <div class="side-foot">本地运行 · 数据不出本机</div>
  </aside>
  <main class="main"><div class="content">
    <header class="topbar">
      <div><h1>页面标题</h1><p class="topbar-sub">一句话说明口径</p></div>
      <div class="topbar-actions">
        <span class="meta-chip">更新于 12:00</span>
        <button class="btn">导出</button>
        <button class="btn primary">新建</button><!-- 一屏一个主按钮 -->
      </div>
    </header>
    <!-- 各区块 -->
  </div></main>
</div>
```

## 列表页：筛选 → 计数条（注释入口）→ 表格 → 分页

操作流与说明流分开（MQ-NOTE-1）：注释入口只进计数条右侧，不夹在筛选与结果之间。

```html
<section class="card">
  <div class="toolbar">
    <div class="field grow">
      <label class="field-label" for="q">搜索</label>
      <input class="input" id="q" type="search" placeholder="名称 / 编号">
    </div>
    <div class="field">
      <label class="field-label" for="st">状态</label>
      <select class="select" id="st"><option>全部</option></select>
    </div>
    <button class="btn" id="advBtn" aria-expanded="false" aria-controls="adv">高级筛选</button>
    <button class="btn ghost">重置</button>
  </div>
  <div class="advanced-filters" id="adv" hidden><!-- 次要筛选，生效数回显到按钮徽标 --></div>

  <div class="count-line">
    <span>匹配 128 条 / 共 4,124 条</span>
    <button class="notes-toggle" aria-expanded="false" aria-controls="notes">覆盖与口径说明（2）</button>
  </div>
  <div class="notes-panel" id="notes" hidden>
    <div class="callout"><span class="icon"><!-- svg --></span><p><strong>结论先行。</strong>细节在展开里。</p></div>
    <p class="note-para">数据来源：XX 系统，覆盖范围……（MQ-DATA-1）</p>
  </div>

  <div class="table-wrap">
    <table class="data data-fixed">
      <thead><tr><th>编号</th><th>名称</th><th>状态</th><th class="num">数量</th><th>操作</th></tr></thead>
      <tbody>
        <tr class="row-click" tabindex="0">
          <td><span class="mono">ID-2026-0001</span><div class="cell-sub">次要说明最多两行</div></td>
          <td><span class="cell-main">名称</span></td>
          <td><span class="badge good"><span class="dot"></span>正常</span></td>
          <td class="num">1,024</td>
          <td><button class="btn small">查看</button></td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="pager">
    <span>第 1/7 页 · 共 128 条</span>
    <label class="page-size">每页
      <select class="select" aria-label="每页行数">
        <option>10</option><option selected>20</option><option>50</option><option>100</option>
      </select> 条</label>
    <div class="pager-actions">
      <button class="btn small" disabled>上一页</button>
      <button class="btn small">下一页</button>
    </div>
  </div>
</section>
```

行为约定：改每页行数或筛选条件回到第 1 页；每页选择持久保存（localStorage 或 URL）；高级筛选有生效项时按钮显示数量且默认展开；空结果用 `.empty` 给「清除全部筛选」出路。

## KPI 与卡片

```html
<div class="kpis">
  <div class="card kpi"><div class="kpi-label">总量</div>
    <div class="kpi-value">4,124</div><div class="kpi-sub">较昨日 +32</div></div>
</div>
<section class="card">
  <div class="card-head"><div><h2>区块标题</h2><p class="card-sub">副标题最多两行</p></div>
    <button class="btn small">查看全部</button></div>
  <!-- 内容 -->
</section>
```

## 表单字段

标签常驻在上（MQ-A11Y-2），错误就地说明改法并聚焦首个错误：

```html
<div class="field">
  <label class="field-label" for="name">名称 *</label>
  <input class="input" id="name" aria-describedby="name-hint" aria-invalid="false">
  <span class="field-hint" id="name-hint">必填，最多 40 字</span>
  <!-- 出错时：<span class="field-error" role="alert">名称不能为空，请填写后重试</span> -->
</div>
```

## 抽屉（详情）与弹窗

```html
<div class="overlay" hidden></div>
<aside class="drawer" role="dialog" aria-modal="true" aria-labelledby="drawerTitle" hidden>
  <div class="drawer-head"><div><h2 id="drawerTitle">详情标题</h2></div>
    <button class="icon-btn" aria-label="关闭"><!-- svg × --></button></div>
  <div class="drawer-body">
    <div class="kv-grid">
      <div class="kv"><span class="k">状态</span><span class="v">正常</span></div>
      <div class="kv"><span class="k">更新时间</span><span class="v">2026-12-24 12:00</span></div>
    </div>
  </div>
</aside>
```

行为约定：打开时焦点进抽屉、Esc 关闭并把焦点还给触发按钮；移动端自动变底部弹层（components.css 已处理）；禁止弹窗套弹窗。

## 空 / 加载 / 反馈

```html
<div class="empty">没有匹配的结果。<div class="empty-actions">
  <button class="btn">清除全部筛选</button></div></div>
<div class="skeleton" style="height:120px" aria-hidden="true"></div><!-- 与真实布局同尺寸 -->
<div class="toast" role="status">已保存</div><!-- .show 显示，操作后就地更新优先于 Toast -->
```
