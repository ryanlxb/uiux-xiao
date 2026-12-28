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

## 菜单（MQ-MENU-1）

```html
<div class="menu-wrap">
  <button class="btn" aria-haspopup="menu" aria-expanded="false" id="menuBtn">更多 ▾</button>
  <div class="menu" role="menu" hidden>
    <div class="menu-label">操作</div>
    <button class="menu-item" role="menuitem">编辑<span class="menu-key">E</span></button>
    <button class="menu-item" role="menuitem">复制</button>
    <hr class="menu-sep">
    <button class="menu-item danger" role="menuitem">删除</button>
  </div>
</div>
```

行为约定：点击切换 `hidden` 并同步 `aria-expanded`；打开后焦点进第一项，↑↓ 移动、Esc 关闭、点外部关闭，关闭后焦点还给触发按钮。靠右边缘时默认右对齐，靠左加 `.align-left`。表格行内操作菜单同规格，不许另 invent 尺寸。

## Tabs（MQ-TAB-1）

```html
<div class="tabs" role="tablist" aria-label="视图">
  <button class="tab" role="tab" aria-selected="true">全部<span class="nav-count">128</span></button>
  <button class="tab" role="tab" aria-selected="false" tabindex="-1">我负责的</button>
</div>
```

←→ 切换并移动焦点；Tabs 切视图，筛选仍用 chips/下拉，不许混用选中态。

## 表单控件族（MQ-FORM-1）

```html
<fieldset class="check-group"><legend>可见范围</legend>
  <label class="check-row"><input type="radio" name="vis" checked>全员可见</label>
  <label class="check-row"><input type="radio" name="vis">仅成员</label>
</fieldset>
<label class="check-row"><input type="checkbox" checked>允许邀请外部协作者</label>
<div class="switch-row"><span>异常时自动通知</span>
  <button class="switch" role="switch" aria-checked="true" aria-label="异常通知"></button></div>
<div class="field"><label class="field-label" for="warn">预警阈值 <span class="num">80%</span></label>
  <input class="slider" id="warn" type="range" min="0" max="100" value="80"></div>
<div class="field"><label class="field-label" for="due">截止日期</label>
  <input class="input" id="due" type="date"></div>
<label class="upload">拖拽文件到这里，或点击上传
  <input type="file"><span class="field-hint">单个文件 ≤ 20MB</span></label>
```

开关只用于即时生效；需保存的设置用 checkbox。滑杆数值随拖动实时更新。上传区拖拽悬停加 `.dragover`。

## 表格选择 / 排序 / 批量（MQ-SEL-1）

```html
<div class="batch-bar" hidden><span>已选 2 项</span>
  <button class="btn small">批量导出</button>
  <button class="btn small batch-clear">清除选择</button></div>
<table class="data"><thead><tr>
  <th class="col-select"><input type="checkbox" aria-label="全选"></th>
  <th aria-sort="ascending"><button class="sort-btn">名称<span class="sort-arrow">↑</span></button></th>
</tr></thead><tbody>
  <tr aria-selected="true"><td class="col-select">
    <input type="checkbox" checked aria-label="选择该行"></td><td>…</td></tr>
</tbody></table>
```

批量条出现时隐藏计数条（二选一不叠放）；全选半选态设 `indeterminate`；排序切换同步 `aria-sort` 与箭头方向，未排序列不显示箭头或显示中性 ↕ 且不高亮。

## 头像与进度条（MQ-AVA-1）

```html
<div class="avatar-stack" aria-label="在线成员：小明、小红等 12 人">
  <span class="avatar" title="小明">明</span><span class="avatar" title="小红">红</span>
  <span class="avatar more">+10</span>
</div>
<div class="progress" role="progressbar" aria-valuenow="72" aria-valuemin="0" aria-valuemax="100">
  <span class="progress-fill" style="width:72%"></span></div>
<span class="cell-sub">72%</span>
```

## Tooltip / Popover（MQ-TIP-1）

```html
<span class="tip-wrap">
  <button class="icon-btn" aria-label="口径说明" aria-describedby="tip1"><!-- svg ? --></button>
  <span class="tooltip" role="tooltip" id="tip1">匹配数为当前筛选口径</span>
</span>
<div class="menu-wrap">
  <button class="btn" aria-haspopup="dialog" aria-expanded="false">详情</button>
  <div class="popover" role="dialog" hidden><h3>标题</h3><p>多行说明或小表单。</p></div>
</div>
```

tooltip 悬停与键盘聚焦都出现；popover 点击开关、Esc 关闭、焦点归还。

## 面包屑（MQ-CRUMB-1）

```html
<nav aria-label="面包屑"><ol class="breadcrumb">
  <li><a href="#">项目</a></li>
  <li><a href="#">季度报告整理</a></li>
  <li aria-current="page">口径核对详情</li>
</ol></nav>
```

## 步骤条与时间线（MQ-STEP-1 / MQ-TL-1）

```html
<ol class="steps">
  <li class="done"><span class="step-dot">✓</span>基本信息</li>
  <li aria-current="step"><span class="step-dot">2</span>成员与权限</li>
  <li><span class="step-dot">3</span>确认创建</li>
</ol>
<div class="timeline">
  <div class="tl-item important"><time class="tl-time" datetime="2026-12-24T12:04">12:04</time>
    <div class="tl-body">小明 修改了预警阈值</div></div>
  <div class="tl-item"><time class="tl-time" datetime="2026-12-23">昨天</time>
    <div class="tl-body">小红 完成了数据口径核对</div></div>
</div>
```

## 可搜索下拉（MQ-COMBO-1）

```html
<div class="field"><label class="field-label" for="owner">负责人</label>
  <div class="combo">
    <input class="input" id="owner" role="combobox" aria-expanded="false"
      aria-controls="ownerList" aria-autocomplete="list" autocomplete="off">
    <ul class="combo-list" id="ownerList" role="listbox" hidden>
      <li class="combo-option active" role="option" aria-selected="true">小<mark>明</mark></li>
      <li class="combo-option" role="option" aria-selected="false">小红</li>
      <!-- 无结果：<li class="combo-empty">没有匹配的成员</li> -->
    </ul>
  </div>
</div>
```

输入即过滤并高亮匹配段；↑↓ 移动 `.active`、Enter 选中、Esc 关闭；选中后同步 `aria-expanded=false`。

## 表单验证（MQ-VALID-1）

```html
<div class="form-summary" role="alert" tabindex="-1" hidden>
  <strong>有 2 处需要修改：</strong>
  <ul><li><a href="#name">名称不能为空</a></li>
      <li><a href="#due">截止日期不能早于今天</a></li></ul>
</div>
<div class="field">
  <label class="field-label" for="name">名称 *</label>
  <input class="input" id="name" aria-invalid="true" aria-describedby="name-err">
  <span class="field-error" id="name-err" role="alert">名称不能为空，请填写后重试</span>
</div>
```

失焦校验单字段、提交校验全部并聚焦汇总框；修正后即时清错误；提交中按钮 loading + disabled 防重复。

## 图表（MQ-CHART-1）

```html
<section class="card">
  <div class="card-head"><div><h2>按部门支出</h2>
    <p class="card-sub">单位：万元 · 2026 年 11 月</p></div></div>
  <div class="bar-row"><span class="bar-label">研发部</span>
    <span class="bar-track"><span class="bar-fill" style="width:82%"></span></span>
    <span class="bar-value">1,284</span></div>
  <div class="legend"><span class="legend-item">支出</span></div>
</section>
```

单系列全用 series-1；金额单位写副题、值列只放数字；负值条向左+红字；bar-row 无下钻动作时去掉 pointer（页面样式覆盖 cursor:default）。

## 详情页双栏与评论/附件（MQ-DETAIL-1）

```html
<div class="grid-12">
  <section class="card col-8"><!-- kv / 正文 / 评论 -->
    <div class="comment"><span class="avatar">明</span>
      <div class="comment-main">
        <div class="comment-head"><span class="comment-name">小明</span>
          <time class="comment-time" datetime="2026-12-24T12:04">12:04</time></div>
        <p class="comment-body">已定位到回调重试逻辑。</p>
      </div></div>
  </section>
  <aside class="card col-4"><!-- 附件 / 时间线 -->
    <div class="attachment"><div class="attachment-main">
      <div class="attachment-name">callback-log.txt</div>
      <div class="attachment-meta">128 KB · 小明上传</div></div>
      <button class="btn small">下载</button></div>
  </aside>
</div>
```

## 行为参照实现（菜单 / 抽屉 / combo，照抄改名）

契约不许只写要求不给实现——以下最小 JS 直接抄进页面，类名按项目适配：

```html
<script>
// 菜单：切换/Esc/方向键/焦点归还/点外部关闭
document.querySelectorAll(".menu-wrap").forEach(function(wrap){
  var btn=wrap.querySelector("[aria-haspopup='menu']"),menu=wrap.querySelector(".menu");
  if(!btn||!menu)return;
  function close(){menu.hidden=true;btn.setAttribute("aria-expanded","false");}
  btn.addEventListener("click",function(){var o=menu.hidden;menu.hidden=!o;
    btn.setAttribute("aria-expanded",String(o));
    if(o){var f=menu.querySelector(".menu-item");if(f)f.focus();}});
  document.addEventListener("click",function(e){if(!wrap.contains(e.target))close();});
  wrap.addEventListener("keydown",function(e){if(menu.hidden)return;
    if(e.key==="Escape"){close();btn.focus();}
    if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();
      var items=[].slice.call(menu.querySelectorAll(".menu-item:not(:disabled)")),
          i=items.indexOf(document.activeElement),
          n=e.key==="ArrowDown"?(i+1)%items.length:(i-1+items.length)%items.length;
      items[n].focus();}});
});
// 抽屉：hidden 与 transform 过渡配合（打开先去 hidden 再加 .open，关闭等过渡完再 hidden）
function openDrawer(d){d.hidden=false;requestAnimationFrame(function(){d.classList.add("open");});}
function closeDrawer(d,trigger){d.classList.remove("open");
  setTimeout(function(){d.hidden=true;if(trigger)trigger.focus();},260);}
// combo：输入过滤+高亮+↑↓Enter+Esc（选项数据按项目替换）
document.querySelectorAll(".combo").forEach(function(combo){
  var input=combo.querySelector("input"),list=combo.querySelector(".combo-list");
  if(!input||!list)return;
  var options=[].slice.call(list.querySelectorAll(".combo-option")),active=-1;
  function show(){list.hidden=false;input.setAttribute("aria-expanded","true");}
  function hide(){list.hidden=true;input.setAttribute("aria-expanded","false");active=-1;}
  input.addEventListener("input",function(){var q=input.value.trim();var any=false;
    options.forEach(function(o){var hit=o.textContent.indexOf(q)>-1;
      o.hidden=!hit;if(hit)any=true;});
    var empty=list.querySelector(".combo-empty");if(empty)empty.hidden=any;
    show();});
  input.addEventListener("keydown",function(e){
    var vis=options.filter(function(o){return !o.hidden;});
    if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();show();
      active=e.key==="ArrowDown"?Math.min(active+1,vis.length-1):Math.max(active-1,0);
      vis.forEach(function(o,i){o.classList.toggle("active",i===active);});}
    if(e.key==="Enter"&&active>-1&&vis[active]){e.preventDefault();
      input.value=vis[active].textContent.trim();hide();}
    if(e.key==="Escape")hide();});
  options.forEach(function(o){o.addEventListener("click",function(){
    input.value=o.textContent.trim();hide();});});
  document.addEventListener("click",function(e){if(!combo.contains(e.target))hide();});
});
</script>
```

## 抽屉详情（MQ-DRAWER-1）

```html
<div class="overlay" id="overlay" hidden></div>
<aside class="drawer" role="dialog" aria-modal="true" aria-labelledby="dTitle" hidden>
  <div class="drawer-head"><div>
    <h2 id="dTitle">敏感文件线索</h2>
    <p class="card-sub">规则名 · 指纹</p></div>
    <button class="btn ghost" id="dClose" aria-label="关闭详情">…SVG…</button></div>
  <div class="drawer-actions">
    <button class="btn primary">复制指纹</button>
    <button class="btn">查看任务</button>
    <button class="btn">在新页面打开</button></div>
  <div class="drawer-body">
    <section><div class="policy-note">常驻策略/口径说明（中性底，不是警告）</div></section>
    <section><div class="kv-grid">
      <div class="kv span-2"><span class="k">规则</span><span class="v mono">sensitive_filename_candidate</span></div>
      <div class="kv"><span class="k">严重级别</span><span class="v">信息/线索</span></div>
      <div class="kv"><span class="k">置信度</span><span class="v">待复核候选</span></div>
    </div></section>
  </div>
  <div class="drawer-foot"><button class="btn">导出</button><button class="btn primary">标记已复核</button></div>
</aside>
```

行点击参照实现（整行可点、选中标记、切换不关、Esc/遮罩关闭、焦点归还、URL 同步）：

```html
<script>
var drawer=document.querySelector(".drawer"),overlay=document.querySelector(".overlay"),lastRow=null;
function openDrawer(row){lastRow=row;
  document.querySelectorAll("tr.row-clickable").forEach(function(r){
    r.classList.toggle("selected",r===row);});
  history.replaceState(null,"","?detail="+encodeURIComponent(row.dataset.id));
  if(drawer.hidden){drawer.hidden=false;overlay.hidden=false;
    requestAnimationFrame(function(){drawer.classList.add("open");overlay.classList.add("show");});
    drawer.querySelector("#dClose").focus();}}
function closeDrawer(){drawer.classList.remove("open");overlay.classList.remove("show");
  document.querySelectorAll("tr.selected").forEach(function(r){r.classList.remove("selected");});
  history.replaceState(null,"",location.pathname);
  setTimeout(function(){drawer.hidden=true;overlay.hidden=true;
    if(lastRow)lastRow.focus();},260);}
document.querySelector("tbody").addEventListener("click",function(e){
  if(e.target.closest("a,button,input,select,label"))return;
  var tr=e.target.closest("tr.row-clickable");if(tr)openDrawer(tr);});
overlay.addEventListener("click",closeDrawer);
document.addEventListener("keydown",function(e){
  if(e.key==="Escape"&&!drawer.hidden)closeDrawer();});
</script>
```

## 原生 dialog 确认弹窗（v1.8，优先于自写 modal）

确认类弹窗用原生 `<dialog>`：Esc、遮罩、焦点圈定浏览器免费给，不自写 JS 模拟。

```html
<dialog class="modal" id="confirmDlg" aria-labelledby="confirmTitle">
  <h3 id="confirmTitle">删除这条记录？</h3>
  <p>删除后不可恢复。</p>
  <div class="modal-actions">
    <button class="btn" data-close>取消</button>
    <button class="btn danger" id="confirmYes">删除</button>
  </div>
</dialog>
<script>
var dlg=document.getElementById("confirmDlg"),trigger=null;
function openConfirm(btn){trigger=btn;dlg.showModal();}
dlg.addEventListener("close",function(){if(trigger)trigger.focus();});
dlg.querySelector("[data-close]").addEventListener("click",function(){dlg.close();});
dlg.addEventListener("click",function(e){if(e.target===dlg)dlg.close();});/* 点遮罩关闭 */
</script>
```

取消无副作用；危险按钮与取消分开、文案写结果（「删除」不是「确定」）。

## 数量步进器（MQ-CART-1）

```html
<div class="qty" role="group" aria-label="数量">
  <button aria-label="减少数量" disabled>−</button>
  <output aria-live="polite">1</output>
  <button aria-label="增加数量">+</button>
</div>
<!-- 单价 ¥129 · 数量 1 · 合计 ¥129 三数同屏，改数量即时重算 -->
```

## 长文（MQ-READ-1）

```html
<article class="prose"><h2>标题</h2><p>正文……</p></article>
```

## 侧栏导航（MQ-NAV-1）

```html
<aside class="sidebar">
  <div class="brand"><span class="brand-mark">…SVG…</span>
    <div><div class="brand-title">M365 Bridge</div><div class="brand-sub">本机纯文本代理</div></div></div>
  <nav class="nav" aria-label="主导航">
    <button class="nav-btn"><svg class="icon">…</svg>服务状态</button>
    <button class="nav-btn active" aria-current="page"><svg class="icon">…</svg>调用方 Token</button>
    <button class="nav-btn"><svg class="icon">…</svg>模型<span class="nav-count">7</span></button>
  </nav>
  <div class="side-foot">版本 / 运行状态 / 用户</div>
</aside>
```

图标必带；选中项 `aria-current="page"`；计数徽标无数据不渲染。
