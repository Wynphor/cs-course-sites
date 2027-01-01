'use strict';
const $=s=>document.querySelector(s),C=window.COURSE;
const flat=C.chapters.flatMap(c=>c.sections.map(s=>({...s,chapterTitle:c.title,chapterCode:c.code})));
const palette=['#315e9f','#8a5b28','#167b75','#69518c','#315e9f','#9b5d42','#28737f','#805c8c','#b84b42'];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const plain=s=>{const t=document.createElement('template');t.innerHTML=s;return t.content.textContent;};
const searchText=new Map(flat.map(s=>[s.id,(s.title+' '+s.lead+' '+plain(s.html)+' '+s.terms.join(' ')+' '+s.figures.map(k=>C.figures[k].title).join(' ')).toLowerCase()]));
const stateKey='software-engineering.study.v2';
let studied=new Set(),storageOK=true,homeFilter='all';
try{const raw=JSON.parse(localStorage.getItem(stateKey)||'[]');if(Array.isArray(raw))studied=new Set(raw.filter(x=>flat.some(s=>s.id===x)));localStorage.setItem(stateKey,JSON.stringify([...studied]));}catch{storageOK=false;}

function notice(t){$('#notice').textContent=t;$('#notice').hidden=false;}
function progress(){$('#progress').textContent=`已读 ${studied.size} / ${flat.length} 节`;}
function badge(priority,level){
  const cls=priority==='core'?'badge-core':(priority==='key'?'badge-key':'badge-base');
  return `<span class="badge ${cls}">${esc(level)}</span>`;
}
function chapterHead(c){
  return `<div class="chapter-banner" style="--accent:${palette[c.n-1]}"><span class="eyebrow">第 ${esc(c.code)} 章 / COURSEWARE</span><h1>${esc(c.title)}</h1><p>${esc(c.question)}</p>${c.scope_note?`<aside class="note"><strong>本章定位与复习说明</strong><p>${esc(c.scope_note)}</p></aside>`:''}</div>`;
}
function figure(k){
  const f=C.figures[k];if(!f)return '';
  const w=+(f.svg.match(/viewBox="0 0 (\d+)/)||[])[1];
  return `<figure class="figure ${w>1250?'wide':''}" data-figure="${k}"><div class="figure-head"><div><strong>${esc(f.title)}</strong><span class="figure-kind">${esc(f.kind)} · 课件对齐原生矢量图</span></div><button data-zoom="${k}">放大查看</button></div><div class="figure-scroll">${f.svg}</div><figcaption>${esc(f.caption)}</figcaption></figure>`;
}
function sourceLinks(ids){return ids.map(id=>{const x=C.sources[id];return `<a href="${esc(encodeURI(x.url))}" target="_blank" rel="noopener noreferrer">${esc(x.title)}</a>`;}).join('');}
function archify(name,title){return `<details class="archify"><summary>Archify 交互图解：${esc(title)}</summary><iframe data-src="maps/${name}.html" title="${esc(title)}" loading="lazy"></iframe><a href="maps/${name}.html" target="_blank" rel="noopener">独立打开此交互图解</a></details>`;}
function tableHTML(head,rows){return `<div class="table-wrap"><table><thead><tr>${head.map(t=>`<th>${esc(t)}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(t=>`<td>${t}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;}
function numVal(id){const el=document.getElementById(id);if(!el||el.value.trim()==='')throw Error('请填写全部数值。');const n=Number(el.value);if(!Number.isFinite(n))throw Error('请输入有限数值。');return n;}

// ---- 7 个紧扣最新课件的交互组件 ----
function interactive(kind){
  if(kind==='dfd'){
    return `<div class="interactive"><h3>交互演练：装配厂定货系统 3 层 DFD 切换与父子平衡核对</h3>
      <div class="tabs" role="tablist" aria-label="定货系统 DFD 层次">
        <button role="tab" data-dfd="0" aria-selected="true">0 层（顶层环境图）</button>
        <button role="tab" data-dfd="1" aria-selected="false">1 层（功能级 DFD）</button>
        <button role="tab" data-dfd="2" aria-selected="false">子图分解（1.1~1.3）</button>
      </div>
      ${['dfd-order-top','dfd-order-l1','dfd-order-l2'].map((f,i)=>`<div class="dfd-pane" data-pane="${i}" role="tabpanel" ${i?'hidden':''}>${figure(f)}</div>`).join('')}
      <div class="live-output">${tableHTML(['平衡核对项','父图边界','子图边界','结论'],[
        ['整个系统边界','顶层输入：事务；输出：定货报表','1 层外部输入：事务；外部输出：定货报表','<span class="pill-ok">✓ 平衡</span>'],
        ['加工 1（处理事务）','输入：事务、D1 库存清单；输出：D1 更新、定货信息','1.1~1.3 外部输入：事务、D1 库存清单；外部输出：D1 更新、定货信息','<span class="pill-ok">✓ 平衡</span>']
      ])}</div></div>`;
  }
  if(kind==='econ'){
    return `<div class="interactive"><h3>交互复算：货币时间价值、纯收入与投资回收期</h3>
      <div class="btn-row">
        <button data-preset-econ="slide21">载入课件 Slide 21（3000元 / 12%）</button>
        <button data-preset-econ="slide14">载入课件 Slide 14（库房 50000元 / 5%）</button>
      </div>
      <div class="inputs">
        <label>初始投资（元）<input id="econ-inv" type="number" step="any" value="3000"></label>
        <label>每年节省（元）<input id="econ-save" type="number" step="any" value="1000"></label>
        <label>年利率（%）<input id="econ-rate" type="number" step="any" value="12"></label>
        <label>年限<input id="econ-years" type="number" min="1" max="30" step="1" value="5"></label>
        <button data-run="econ">立即复算</button>
      </div>
      <div class="live-output" id="econ-output" aria-live="polite"></div></div>`;
  }
  if(kind==='trigraph'){
    return `<div class="interactive"><h3>交互演练：三图转换对照与三数排序步进</h3>
      <div class="tabs" role="tablist" aria-label="三图转换视角">
        <button role="tab" data-tri="0" aria-selected="true">程序流程图</button>
        <button role="tab" data-tri="1" aria-selected="false">N-S 盒图</button>
        <button role="tab" data-tri="2" aria-selected="false">PAD 图</button>
      </div>
      ${['trigraph-x1456-flow','trigraph-x1456-ns','trigraph-x1456-pad'].map((f,i)=>`<div class="tri-pane" data-tripane="${i}" role="tabpanel" ${i?'hidden':''}>${figure(f)}</div>`).join('')}
      <h3 style="margin-top:20px">附：三数降序排序执行追踪（a, b, c）</h3>
      <div class="inputs">
        ${['a','b','c'].map((v,i)=>`<label>${v}<input type="number" step="any" id="sort-${v}" value="${[1,3,2][i]}"></label>`).join('')}
        <button data-run="sort">逐步执行</button>
      </div>
      <div class="live-output" id="sort-output" aria-live="polite"></div></div>`;
  }
  if(kind==='eq'){
    return `<div class="interactive"><h3>交互自测：6 位报表日期等价类划分判别器</h3>
      <p>输入任意测试字符串，实时判别它命中了课件 Slide 38 的哪几个等价类（①–③ 有效，④–⑩ 无效）。</p>
      <div class="inputs">
        <label>报表日期输入<input id="eq-input" type="text" value="200105" style="width:180px"></label>
        <button data-run="eq">判定等价类</button>
        <button data-run="eq-all">核验课件 8 条标准用例</button>
      </div>
      <div class="live-output" id="eq-output" aria-live="polite"></div></div>`;
  }
  if(kind==='coverage'){
    return `<div class="interactive"><h3>交互判别：Slide 67 双判定 6 级逻辑覆盖实时核验</h3>
      <p>程序：<code>if (A&gt;1 &amp;&amp; B==0) X=X/A; if (A==2 || X&gt;1) X=X+1;</code></p>
      <div class="btn-row">
        <button data-cov-preset="stmt">语句覆盖 (1条)</button>
        <button data-cov-preset="dec">判定覆盖 (2条)</button>
        <button data-cov-preset="cond">条件覆盖 (2条)</button>
        <button data-cov-preset="counter">Slide 72 反例</button>
        <button data-cov-preset="comb">条件组合 (4条)</button>
        <button data-cov-preset="path">路径覆盖 (4条全路径)</button>
      </div>
      <div class="inputs">
        <label>用例集（每行 A,B,X）<textarea id="cov-cases" rows="4" style="width:220px;font-family:Consolas,monospace;padding:6px;border:1px solid #b8c8d5;border-radius:5px">2,0,4</textarea></label>
        <button data-run="cov">运行覆盖分析</button>
      </div>
      <div class="live-output" id="cov-output" aria-live="polite"></div></div>`;
  }
  if(kind==='cyclomatic'){
    return `<div class="interactive"><h3>交互演练：各图映射切换与 McCabe V(G) 核验器</h3>
      <div class="tabs" role="tablist" aria-label="控制流图映射例题">
        <button role="tab" data-cfg="0" aria-selected="true">Slide 85 流程图→流图</button>
        <button role="tab" data-cfg="1" aria-selected="false">Slide 86 PDL→流图</button>
        <button role="tab" data-cfg="2" aria-selected="false">Slide 88 复合条件拆分</button>
      </div>
      ${['cfg-from-flowchart','cfg-from-pdl','cfg-compound-split'].map((f,i)=>`<div class="cfg-pane" data-cfgpane="${i}" role="tabpanel" ${i?'hidden':''}>${figure(f)}</div>`).join('')}
      <h3 style="margin-top:20px">McCabe 环形复杂度三公式核验</h3>
      <div class="inputs">
        <label>边数 E<input id="cfg-e" type="number" min="0" step="1" value="11"></label>
        <label>结点数 N<input id="cfg-n" type="number" min="1" step="1" value="9"></label>
        <label>判定结点数 P<input id="cfg-p" type="number" min="0" step="1" value="3"></label>
        <label>区域数 R<input id="cfg-r" type="number" min="1" step="1" value="4"></label>
        <button data-run="cfg">核验公式</button>
      </div>
      <div class="live-output" id="cfg-output" aria-live="polite"></div></div>`;
  }
  if(kind==='cicd'){
    return `<div class="interactive"><h3>交互浏览：DevOps 生命周期（6 主工作流 + 3 连续工作流）</h3>
      <div class="tabs" role="tablist" aria-label="DevOps 工作流">
        ${['策划','开发','集成/构建','部署','运维','学习'].map((s,i)=>`<button data-devops="${i}" aria-selected="${i===0}">${s}</button>`).join('')}
      </div>
      <div id="devops-output" class="live-output" aria-live="polite"></div>
      <p style="font-size:.86rem;color:#506b77;margin-top:10px"><strong>贯穿全程的 3 个连续工作流：</strong>持续测试 · 安全 · 合规</p></div>`;
  }
  return '';
}

function section(s){
  const maps={
    'sd-sa-relation':archify('sa-sd','结构化分析到结构化设计的模型映射'),
    'sd-three-convert':archify('three-diagrams','过程设计三图转换与结构化映射'),
    'test-blackbox-eq':archify('testing-map','软件测试黑盒与白盒核心解题路线')
  };
  const ch=C.chapters[s.chapter-1];
  const idx=ch.sections.findIndex(x=>x.id===s.id)+1;
  const skipFigs=new Set(s.interactive==='dfd'?['dfd-order-top','dfd-order-l1','dfd-order-l2']:s.interactive==='trigraph'?['trigraph-x1456-flow','trigraph-x1456-ns','trigraph-x1456-pad']:s.interactive==='cyclomatic'?['cfg-from-flowchart','cfg-from-pdl','cfg-compound-split']:[]);
  return `<article class="section" id="${s.id}" data-section="${s.id}" style="--accent:${palette[s.chapter-1]}">
    <div class="section-head">
      <div><div class="level-row">${badge(s.priority,s.level)}<span>第 ${esc(s.chapterCode)} 章 · ${s.chapterCode}.${idx}</span></div><h2>${esc(s.title)}</h2></div>
      <button class="mark" data-mark="${s.id}" data-done="${studied.has(s.id)}">${studied.has(s.id)?'已读 · 再次复习':'标记已读'}</button>
    </div>
    <p class="lead">${s.lead}</p>${s.html}${s.figures.filter(k=>!skipFigs.has(k)).map(figure).join('')}${interactive(s.interactive)}${maps[s.id]||''}
    <details class="exercise"><summary>回忆与自测：${esc(s.question)}</summary><div class="answer">${esc(s.answer)}</div></details>
    <div class="section-sources">依据课件：${sourceLinks(s.sources)}</div>
  </article>`;
}

function home(){
  const coreCount=flat.filter(s=>s.priority==='core').length;
  const tableCount=flat.reduce((n,s)=>n+(s.html.match(/<table>/g)||[]).length,0);
  const filteredChapters=C.chapters.map(c=>({
    ...c,
    visible:c.sections.filter(s=>homeFilter==='all'||(homeFilter==='focus'?s.priority!=='base':s.priority==='core'))
  })).filter(c=>c.visible.length>0);
  return `<div class="hero">
    <span class="eyebrow">SOFTWARE ENGINEERING / LATEST COURSEWARE & EXAM FOCUS</span>
    <h1>课件全覆盖，重难点直达。</h1>
    <p class="intro">本站点严格依据最新 9 份 PPTX 课件（第 1–7、10、11 章，共 644 页）与《软件工程复习重点.md》全面重构：彻底移除超纲与陈旧表述，对重点文档中带 <b>#</b> 标记和转换类大题配备完整原例、避坑红线、交互演练与 Archify 交互图解。</p>
    <div class="stats">
      <span><b>${C.chapters.length}</b>课件章节</span>
      <span><b>${flat.length}</b>完整小节</span>
      <span><b>${coreCount}</b>核心必考 #</span>
      <span><b>${Object.keys(C.figures).length}</b>原生图解</span>
      <span><b>${tableCount}</b>正文表格</span>
    </div>
  </div>
  <h2>冲刺主线：先啃 # 核心大题，再扫重点概念</h2>
  <div class="route">
    <a href="#test-blackbox-eq"><b>黑盒 #</b>等价类划分与边界值<small>6 位报表日期 8 用例 + 自测器</small></a>
    <a href="#test-whitebox-coverage"><b>白盒 #</b>逻辑覆盖法 6 级详解<small>Slide 67 双判定 + 反例判别器</small></a>
    <a href="#test-whitebox-path"><b>白盒 #</b>基本路径与各图映射<small>流程图/PDL/复合条件 → 流图</small></a>
    <a href="#sa-dfd"><b>建模 #</b>DFD 数据流图与 E-R 图<small>定货系统 3 层 + 商店职工关系</small></a>
    <a href="#sd-sa-relation"><b>设计 #</b>SA → SD 关系映射图<small>还原 Slide 69 + 耦合内聚</small></a>
    <a href="#sd-three-convert"><b>设计 #</b>过程设计三图转换<small>流程图 ↔ N-S ↔ PAD（Slide 126）</small></a>
  </div>
  <div class="note"><strong>重要说明（与旧版差异）</strong><p>已彻底删除原站点中未出现在最新课件内的全部超纲内容与虚构案例；第 7 章《面向对象方法与 UML》整体非特别重点，但重点文档刻意点名的<b>用例图、类图（类之间的关系）、对象图</b>已标为「考试重点」。课件原稿中的 5 处笔误已通过黄色「课件原稿勘误提示」单列标明。</p></div>
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-top:26px">
    <h2 style="margin:0">课程知识总览（原始课件章号）</h2>
    <div class="priority-filter" style="margin:0" role="group" aria-label="按重点级别筛选">
      <button data-hfilter="all" aria-pressed="${homeFilter==='all'}">全部 (${flat.length})</button>
      <button data-hfilter="focus" aria-pressed="${homeFilter==='focus'}">仅看重点 (${flat.filter(s=>s.priority!=='base').length})</button>
      <button data-hfilter="core" aria-pressed="${homeFilter==='core'}">仅看 # 核心 (${coreCount})</button>
    </div>
  </div>
  ${filteredChapters.map(c=>`<section class="chapter-overview" style="--accent:${palette[c.n-1]}">
    <div class="chapter-number">${esc(c.code)}</div>
    <div>
      <h2><a href="#chapter-${c.n}">${esc(c.title)}</a>${badge(c.priority,c.priority==='core'?'含核心必考 #':(c.priority==='key'?'考试重点':'常规/速览'))}</h2>
      <p>${esc(c.question)}</p>
      <div class="chapter-topics">${c.visible.map(s=>`<a href="#${s.id}">${esc(s.nav||s.title)}${s.priority==='core'?'<span class="badge badge-core">#</span>':''}</a>`).join('')}</div>
    </div>
  </section>`).join('')}
  <div class="section-links"><a href="#focus">打开《复习重点文档》逐条看板 →</a><a href="#print">展开整份讲义供打印</a></div>`;
}

function focusView(){
  const groups=[
    {title:'软件测试（第 11 章）',p:'core',items:[
      ['黑盒 · 等价类划分法 #','core','核心必考 #','test-blackbox-eq'],
      ['黑盒 · 边界值分析法','key','考试重点','test-blackbox-bv-other'],
      ['白盒 · 逻辑覆盖法 #','core','核心必考 #','test-whitebox-coverage'],
      ['白盒 · 基本路径法 → 各图之间的映射转换','core','核心必考 #','test-whitebox-path'],
    ]},
    {title:'结构优化设计（第 6 章）',p:'core',items:[
      ['与结构化分析的关系图（Slide 69）','core','核心必考 #','sd-sa-relation'],
      ['过程设计（三图转换）· 程序流程图 #','core','核心必考 #','sd-flowchart'],
      ['过程设计（三图转换）· 盒图（N-S图）#','core','核心必考 #','sd-ns-diagram'],
      ['过程设计（三图转换）· PAD图 #','core','核心必考 #','sd-pad-pdl'],
      ['过程设计（三图转换）专题：Slide 126 互转演练','core','核心必考 #','sd-three-convert'],
      ['软件设计原理，原则（含 7 耦合 / 7 内聚）','key','考试重点','sd-principles'],
    ]},
    {title:'结构化分析（第 5 章）',p:'core',items:[
      ['需求分析概述与 4 步骤','key','考试重点','sa-req-overview'],
      ['结构化分析建模 #（数据字典 + 3 大模型）','core','核心必考 #','sa-modeling-core'],
      ['E-R 图与转关系模型','core','核心必考 #','sa-er'],
      ['DFD 数据流图与功能建模','core','核心必考 #','sa-dfd'],
    ]},
    {title:'软件过程、敏捷与可行性研究（第 2–4 章）',p:'key',items:[
      ['软件生命周期（6 阶段）','key','考试重点','proc-lifecycle'],
      ['开发模型（8 种模型、关系与选型）','key','考试重点','proc-classic-models'],
      ['敏捷开发（宣言、XP、Scrum、看板、CI/CD、DevOps）','key','考试重点','agile-manifesto'],
      ['可行性研究与项目开发计划（含现值/回收期/纯收入计算）','key','考试重点','feas-economics'],
    ]},
    {title:'面向对象方法与 UML（第 7 章 · 3 项点名考试重点）',p:'key',note:'文档说明：之前讲的重要为面向过程设计方法，面向对象课时不多、整体不作特别重点；但刻意点名的用例图、类图（类间关系）和对象图仍为考试重点。',items:[
      ['用例图','key','考试重点','uml-usecase'],
      ['类图（类之间的关系）与对象图','key','考试重点','uml-class-object'],
    ]},
  ];
  return `<div class="hero"><span class="eyebrow">EXAM FOCUS / CHECKLIST</span><h1>复习重点与核心例题看板</h1><p class="intro">逐条对应《软件工程复习重点.md》，点击即可直达对应精讲小节、课件原图与交互演练。</p></div>
  ${groups.map(g=>`<div class="focus-group"><h3>${esc(g.title)} ${badge(g.p,g.p==='core'?'核心重点章节':(g.p==='key'?'考试重点章节':'非特别重点'))}</h3>${g.note?`<p style="color:#617486;font-size:.9rem;margin:0 0 10px">${esc(g.note)}</p>`:''}<div class="focus-items">${g.items.map(([label,pr,lv,id])=>`<div class="focus-item"><span>${badge(pr,lv)} <strong style="margin-left:8px">${esc(label)}</strong></span><a href="#${id}">进入精讲与演练 →</a></div>`).join('')}</div></div>`).join('')}`;
}

function figuresView(){
  return `<div class="hero"><span class="eyebrow">DIAGRAMS / NATIVE SVG</span><h1>图表与完整样例</h1><p class="intro">全部 ${Object.keys(C.figures).length} 幅原生矢量图均直接对应最新 9 份课件知识点，0 孤立图、0 超纲图，点击可放大查看。</p></div>
  <div class="filters"><input id="figure-search" type="search" placeholder="搜索图名、DFD、N-S、UML、流图…" aria-label="搜索图表"><select id="figure-kind" aria-label="按表示法筛选"><option value="">所有表示法</option>${[...new Set(Object.values(C.figures).map(f=>f.kind))].map(k=>`<option>${esc(k)}</option>`).join('')}</select></div>
  <div id="figure-results"></div>`;
}
function fillFigures(){
  const q=($('#figure-search')?.value||'').toLowerCase(),kind=$('#figure-kind')?.value||'';
  const found=Object.entries(C.figures).filter(([k,f])=>(!kind||kind===f.kind)&&(!q||(f.title+' '+f.kind).toLowerCase().includes(q)));
  $('#figure-results').innerHTML=`<p class="status-line">${found.length} 幅图</p><div class="results">${found.map(([k,f])=>{const s=flat.find(x=>x.figures.includes(k));return `<div class="result"><strong>${esc(f.title)}</strong><small>${esc(f.kind)} · 第 ${esc(s?.chapterCode||'')} 章 ${esc(s?.chapterTitle||'')}</small><p>${esc(f.caption)}</p><div class="section-links"><a href="#${s?.id||'home'}">阅读对应正文</a><button data-zoom="${k}">放大查看完整图表</button></div></div>`;}).join('')}</div>`;
}

function glossary(){
  const terms=new Map();
  for(const s of flat)for(const t of s.terms){if(!terms.has(t))terms.set(t,[]);terms.get(t).push(s);}
  return `<div class="hero"><span class="eyebrow">TERMS / INDEX</span><h1>术语索引</h1><p class="intro">共收录 ${terms.size} 个课件核心术语，按拼音排序并链接至对应正文小节。</p></div><div class="term-list">${[...terms].sort((a,b)=>a[0].localeCompare(b[0],'zh-CN')).map(([t,ss])=>`<div class="term-item"><strong>${esc(t)}</strong>${ss.map(s=>`<small><a href="#${s.id}">第 ${esc(s.chapterCode)} 章 · ${esc(s.title)}</a></small>`).join('')}</div>`).join('')}</div>`;
}

function sourcesView(){
  return `<div class="hero"><span class="eyebrow">SOURCES / VERIFICATION</span><h1>课件原件与校核记录</h1><p class="intro">本站点已清理旧版扫描教材与旧 PPT，仅保留并引用最新 9 份 PPTX 课件与《软件工程复习重点.md》。全部文件均在本地，无需联网。</p></div>
  <h2>已同步的最新原始资料</h2>
  <div class="results">${(window.AUDIT?.files||[]).map(x=>`<a class="result" href="${esc(encodeURI(x.file))}" target="_blank" rel="noopener"><strong>${esc(x.file.replace('sources/',''))}</strong><small>${x.slides?`${x.slides} 页幻灯片 · `:''}${x.bytes?(x.bytes/1024/1024).toFixed(2)+' MB':' '} · ${esc(x.handling)}</small></a>`).join('')}</div>
  <h2>核验与审计记录</h2>
  <div class="results">${[
    ['audit/课件知识点核对表.csv','重点文档逐条核对表（课件知识点核对表.csv）'],
    ['audit/知识覆盖清单.csv','全站知识覆盖清单（知识覆盖清单.csv）'],
    ['audit/图表清单.csv','97 幅原生 SVG 图表清单（图表清单.csv）'],
    ['audit/逐项复算.json','课件算例/判定规则/逻辑覆盖/流图复算记录（逐项复算.json）'],
    ['audit/模型一致性.json','DFD 父子平衡与勘误记录（模型一致性.json）'],
    ['audit/浏览器验证.json','Playwright 离线浏览器验证记录（浏览器验证.json）'],
    ['使用说明.md','站点使用与本地构建说明'],
    ['ARCHIFY_VERSION.txt','本地固定版 Archify 来源与许可']
  ].map(([u,t])=>`<a class="result" href="${u}" target="_blank" rel="noopener"><strong>${t}</strong><small>${u}</small></a>`).join('')}</div>`;
}

// ---- 交互逻辑实现 ----
function runEcon(){
  try{
    const inv=numVal('econ-inv'),save=numVal('econ-save'),ratePct=numVal('econ-rate'),years=Math.round(numVal('econ-years'));
    if(inv<=0||save<=0||ratePct<0||years<1||years>30)throw Error('请输入合理范围（投资与节省>0，利率≥0，年限 1~30）。');
    const r=ratePct/100;let cum=0,prev=0,pb=null;const rows=[];
    for(let t=1;t<=years;t++){
      const factor=(1+r)**t,pv=save/factor;prev=cum;cum+=pv;
      if(pb===null&&cum>=inv){pb=t-1+(inv-prev)/pv;}
      rows.push([`第 ${t} 年`,factor.toFixed(4),pv.toFixed(2),cum.toFixed(2)]);
    }
    const net=cum-inv;
    $('#econ-output').innerHTML=`<p><strong>累计现值：${cum.toFixed(2)} 元</strong>　｜　<strong>纯收入：${net.toFixed(2)} 元</strong>（${net>0?'大于 0，具备经济可行性':(net===0?'等于 0，仅等价存银行且有风险':'小于 0，不值得投资')}）　｜　<strong>投资回收期：${pb!==null?pb.toFixed(2)+' 年':'在 '+years+' 年内未收回'}</strong></p>${tableHTML(['年份','(1+i)^n','当年现值（元）','累计现值（元）'],rows)}`;
  }catch(e){$('#econ-output').innerHTML=`<span class="error">${esc(e.message)}</span>`;}
}
function runSort(){
  try{
    let a=numVal('sort-a'),b=numVal('sort-b'),c=numVal('sort-c'),rows=[];
    const step=(cond,act)=>rows.push([cond,act,a,b,c]);
    if(a<b){[a,b]=[b,a];step('a < b','真：交换 a,b');}else step('a < b','假：不交换');
    if(a<c){[a,c]=[c,a];step('a < c','真：交换 a,c');}else step('a < c','假：不交换');
    if(b<c){[b,c]=[c,b];step('b < c','真：交换 b,c');}else step('b < c','假：不交换');
    $('#sort-output').innerHTML=`<strong>输出（从大到小）：${a}，${b}，${c}</strong>${tableHTML(['判断','动作','a','b','c'],rows)}`;
  }catch(e){$('#sort-output').innerHTML=`<span class="error">${esc(e.message)}</span>`;}
}
function classifyEq(s){
  const labels={1:'① 有效：6位数字',2:'② 有效：年份 2001~2005',3:'③ 有效：月份 1~12',4:'④ 无效：含非数字字符',5:'⑤ 无效：少于 6 位',6:'⑥ 无效：多于 6 位',7:'⑦ 无效：年份 < 2001',8:'⑧ 无效：年份 > 2005',9:'⑨ 无效：月份 < 1',10:'⑩ 无效：月份 > 12'};
  if(!/^\d+$/.test(s))return{ids:[4],valid:false,labels};
  if(s.length<6)return{ids:[5],valid:false,labels};
  if(s.length>6)return{ids:[6],valid:false,labels};
  const y=+s.slice(0,4),m=+s.slice(4,6),ids=[1];
  ids.push(y>=2001&&y<=2005?2:(y<2001?7:8));
  ids.push(m>=1&&m<=12?3:(m<1?9:10));
  return{ids,valid:ids.every(x=>x<=3),labels};
}
function runEq(){
  const s=($('#eq-input')?.value||'').trim();
  if(!s){$('#eq-output').innerHTML='<span class="error">请输入测试字符串。</span>';return;}
  const r=classifyEq(s);
  const bad=r.ids.filter(x=>x>=4);
  $('#eq-output').innerHTML=`<strong>输入：<code>${esc(s)}</code> → ${r.valid?'<span class="pill-ok">有效输入</span>':'<span class="pill-no">无效输入</span>'}</strong><div style="margin-top:6px">${r.ids.map(id=>`<span class="${id<=3?'pill-ok':'pill-no'}">${esc(r.labels[id])}</span>`).join('')}</div>${bad.length>1?'<p class="error" style="margin-top:6px">提示：此用例同时触发了多个无效等价类，违反“每个无效类单独设计用例”的考场原则！</p>':''}`;
}
function runEqAll(){
  const cases=['200105','001MAY','20015','2001001','200001','200802','200100','200113'];
  const cov=new Set();
  const rows=cases.map((s,i)=>{const r=classifyEq(s);r.ids.forEach(x=>cov.add(x));return[i+1,`<code>${esc(s)}</code>`,r.valid?'有效':'无效',r.ids.join('、')];});
  $('#eq-output').innerHTML=`<strong>共覆盖 ${cov.size} / 10 个等价类（${[...cov].sort((a,b)=>a-b).join(', ')}）</strong>${tableHTML(['序号','输入','预期','命中编号'],rows)}`;
}
function runCov(){
  try{
    const lines=($('#cov-cases')?.value||'').split(/\n/).map(l=>l.trim()).filter(Boolean);
    if(!lines.length)throw Error('请至少输入一条用例（格式：A,B,X）。');
    const stmt=new Set(),d1Set=new Set(),d2Set=new Set(),c1s=new Set(),c2s=new Set(),c3s=new Set(),c4s=new Set(),comb1=new Set(),comb2=new Set(),paths=new Set();
    const rows=[];
    for(const ln of lines){
      const parts=ln.split(/[,\s，]+/).map(Number);
      if(parts.length!==3||parts.some(x=>!Number.isFinite(x)))throw Error(`无法解析用例：${ln}（请按 A,B,X 输入三个数值）`);
      let [A,B,X]=parts;const x0=X;
      const c1=A>1,c2=B===0,d1=c1&&c2;
      if(d1){X=X/A;stmt.add('c');}
      const c3=A===2,c4=X>1,d2=c3||c4;
      if(d2){X=X+1;stmt.add('e');}
      const pth=(d1?'sacb':'sab')+(d2?'ed':'d');
      d1Set.add(d1);d2Set.add(d2);c1s.add(c1);c2s.add(c2);c3s.add(c3);c4s.add(c4);
      comb1.add(`${c1?'T':'F'}${c2?'T':'F'}`);comb2.add(`${c3?'T':'F'}${c4?'T':'F'}`);paths.add(pth);
      rows.push([`(${A}, ${B}, ${x0})`,`<code>${pth}</code>`,d1?'T':'F',d2?'T':'F',`${c1?'T':'F'}/${c2?'T':'F'} ｜ ${c3?'T':'F'}/${c4?'T':'F'}`,Number(X.toFixed(4))]);
    }
    const okStmt=stmt.has('c')&&stmt.has('e');
    const okDec=d1Set.size===2&&d2Set.size===2;
    const okCond=okStmt&&c1s.size===2&&c2s.size===2&&c3s.size===2&&c4s.size===2;
    const okDC=okDec&&okCond;
    const okComb=comb1.size===4&&comb2.size===4;
    const okPath=paths.size===4;
    const tag=(ok,lbl)=>`<span class="${ok?'pill-ok':'pill-no'}">${ok?'✓':'✗'} ${lbl}</span>`;
    $('#cov-output').innerHTML=`<div style="margin-bottom:8px">${tag(okStmt,'语句覆盖')}${tag(okDec,'判定覆盖')}${tag(okCond,'条件覆盖')}${tag(okDC,'判定/条件覆盖')}${tag(okComb,`条件组合(${comb1.size+comb2.size}/8)`)}${tag(okPath,`路径覆盖(${paths.size}/4)`)}</div>${tableHTML(['输入(A,B,X)','路径','判定1','判定2','c1/c2 ｜ c3/c4','输出 X'],rows)}`;
  }catch(e){$('#cov-output').innerHTML=`<span class="error">${esc(e.message)}</span>`;}
}
function runCfg(){
  try{
    const E=numVal('cfg-e'),N=numVal('cfg-n'),P=numVal('cfg-p'),R=numVal('cfg-r');
    if(N<1||E<0||P<0||R<1)throw Error('请输入非负整数（N≥1，R≥1）。');
    const v1=E-N+2,v2=P+1,v3=R;
    const match=(v1===v2&&v2===v3);
    $('#cfg-output').innerHTML=`<p>① E − N + 2 = <strong>${v1}</strong>　｜　② P + 1 = <strong>${v2}</strong>　｜　③ 区域数 R = <strong>${v3}</strong></p>
      <p>${match?`<span class="pill-ok">✓ 三公式完全一致：V(G) = ${v1}</span>`:'<span class="pill-no">✗ 三公式不一致，请检查边、结点、判定结点或图外区域是否漏计！</span>'}
      ${match?(v1<=10?'<span class="pill-ok">V(G) ≤ 10，模块复杂度适中</span>':'<span class="pill-no">V(G) > 10，建议拆分模块</span>'):''}</p>`;
  }catch(e){$('#cfg-output').innerHTML=`<span class="error">${esc(e.message)}</span>`;}
}
const devopsSteps=[
  '策划：明确产品目标、优先级与迭代计划。',
  '开发：编码、单元测试与代码评审，频繁提交变更。',
  '集成或构建：CI 自动构建、运行快速测试与静态分析。',
  '部署：CD 将验证通过的变更自动安全推送至目标环境。',
  '运维：监控运行状态、维护基础设施与处理故障。',
  '学习：收集反馈与指标，驱动下一轮策划与改进。'
];

function bindCurrent(){
  if($('#figure-results')){fillFigures();$('#figure-search').addEventListener('input',fillFigures);$('#figure-kind').addEventListener('change',fillFigures);}
  if($('#econ-output'))runEcon();
  if($('#sort-output'))runSort();
  if($('#eq-output'))runEq();
  if($('#cov-output'))runCov();
  if($('#cfg-output'))runCfg();
  if($('#devops-output'))$('#devops-output').textContent=devopsSteps[0];
  document.querySelectorAll('.archify').forEach(d=>d.addEventListener('toggle',()=>{if(d.open){const f=d.querySelector('iframe');if(!f.src)f.src=f.dataset.src;}}));
}

function render(){
  const id=decodeURIComponent(location.hash.slice(1)||'home');
  const s=flat.find(x=>x.id===id);
  const c=C.chapters.find(x=>id==='chapter-'+x.n);
  $('#search').value='';
  let html,crumb='课程 / ';
  if(s){
    html=chapterHead(C.chapters[s.chapter-1])+section(s);
    const i=flat.indexOf(s);
    html+=`<div class="section-links">${i?`<a href="#${flat[i-1].id}">← 上一节：${esc(flat[i-1].title)}</a>`:'<span></span>'}${i<flat.length-1?`<a href="#${flat[i+1].id}">下一节：${esc(flat[i+1].title)} →</a>`:''}</div>`;
    crumb+=`第 ${s.chapterCode} 章 · ${s.chapterTitle}`;
    document.title=s.title+' · 软件工程';
  }else if(c){
    html=chapterHead(c)+`<ol class="toc-list">${c.sections.map(x=>`<li><a href="#${x.id}">${esc(x.title)}</a> ${x.priority==='core'?'<span class="badge badge-core">#</span>':''}</li>`).join('')}</ol>`+c.sections.map(section).join('');
    crumb+=`第 ${c.code} 章 · ${c.title}`;
    document.title=`第${c.code}章 ${c.title} · 软件工程`;
  }else{
    const views={
      home,figures:figuresView,glossary,focus:focusView,sources:sourcesView,
      print:()=>`<h1>软件工程 · 完整讲义（对齐最新 9 份课件）</h1><p class="print-note">严格包含最新课件全部知识点；重点分级按《软件工程复习重点.md》标注。</p>${C.chapters.map(ch=>chapterHead(ch)+ch.sections.map(section).join('')).join('')}`
    };
    html=(views[id]||home)();
    crumb+=({home:'知识总览',figures:'图表与完整样例',glossary:'术语索引',focus:'复习重点与核心例题',sources:'课件与校核',print:'整份讲义'}[id]||'知识总览');
    document.title='软件工程 · 课件全覆盖与重点精讲';
  }
  $('#view').innerHTML=html;$('#breadcrumb').textContent=crumb;$('#sidebar').classList.remove('open');$('#menu').setAttribute('aria-expanded','false');
  document.querySelectorAll('#sidebar a').forEach(a=>a.classList.toggle('active',a.hash==='#'+id));
  if(s){const d=document.querySelector(`[data-chapter="${s.chapter}"]`);if(d)d.open=true;}
  bindCurrent();window.scrollTo(0,0);progress();
}

let zoomWidth=1000;
function setZoom(w){zoomWidth=Math.max(400,Math.min(3500,w));const svg=$('#zoom-content svg');if(svg)svg.style.width=zoomWidth+'px';}
function openZoom(k){const f=C.figures[k];if(!f)return;$('#zoom-title').textContent=f.title;$('#zoom-content').innerHTML=f.svg.replaceAll(k+'-',k+'-zoom-');$('#zoom-caption').textContent=f.caption;$('#zoom').showModal();setZoom(Math.max(900,$('#zoom').clientWidth-40));$('#zoom-content').scrollTo(0,0);}

document.addEventListener('click',e=>{
  const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash){e.preventDefault();render();return;}
  const z=e.target.closest('[data-zoom]');if(z){openZoom(z.dataset.zoom);return;}
  const m=e.target.closest('[data-mark]');if(m){const id=m.dataset.mark;if(studied.has(id))studied.delete(id);else studied.add(id);m.dataset.done=studied.has(id);m.textContent=studied.has(id)?'已读 · 再次复习':'标记已读';try{localStorage.setItem(stateKey,JSON.stringify([...studied]));}catch{storageOK=false;notice('进度无法持久保存；仍可阅读与自测。');}progress();return;}
  const hf=e.target.closest('[data-hfilter]');if(hf){homeFilter=hf.dataset.hfilter;render();return;}
  const pe=e.target.closest('[data-preset-econ]');if(pe){if(pe.dataset.presetEcon==='slide14'){$('#econ-inv').value=50000;$('#econ-save').value=25000;$('#econ-rate').value=5;$('#econ-years').value=5;}else{$('#econ-inv').value=3000;$('#econ-save').value=1000;$('#econ-rate').value=12;$('#econ-years').value=5;}runEcon();return;}
  const cp=e.target.closest('[data-cov-preset]');if(cp){const map={stmt:'2,0,4',dec:'3,0,3\n2,1,1',cond:'2,0,4\n1,1,1',counter:'2,0,1\n1,1,2',comb:'2,0,4\n2,1,1\n1,0,2\n1,1,1',path:'2,0,4\n3,0,3\n2,1,1\n1,1,1'};$('#cov-cases').value=map[cp.dataset.covPreset];runCov();return;}
  const run=e.target.closest('[data-run]');if(run){({econ:runEcon,sort:runSort,eq:runEq,'eq-all':runEqAll,cov:runCov,cfg:runCfg}[run.dataset.run])();return;}
  const dfd=e.target.closest('[data-dfd]');if(dfd){const root=dfd.closest('.interactive');root.querySelectorAll('[data-dfd]').forEach(t=>t.setAttribute('aria-selected',t===dfd));root.querySelectorAll('[data-pane]').forEach(p=>p.hidden=p.dataset.pane!==dfd.dataset.dfd);return;}
  const tri=e.target.closest('[data-tri]');if(tri){const root=tri.closest('.interactive');root.querySelectorAll('[data-tri]').forEach(t=>t.setAttribute('aria-selected',t===tri));root.querySelectorAll('[data-tripane]').forEach(p=>p.hidden=p.dataset.tripane!==tri.dataset.tri);return;}
  const cfg=e.target.closest('[data-cfg]');if(cfg){const root=cfg.closest('.interactive');root.querySelectorAll('[data-cfg]').forEach(t=>t.setAttribute('aria-selected',t===cfg));root.querySelectorAll('[data-cfgpane]').forEach(p=>p.hidden=p.dataset.cfgpane!==cfg.dataset.cfg);return;}
  const dv=e.target.closest('[data-devops]');if(dv){dv.closest('.tabs').querySelectorAll('button').forEach(t=>t.setAttribute('aria-selected',t===dv));$('#devops-output').textContent=devopsSteps[+dv.dataset.devops];}
});

$('#chapters').innerHTML=C.chapters.map(c=>`<details class="nav-chapter" data-chapter="${c.n}"><summary><span class="num">${esc(c.code)}</span>${esc(c.title)}</summary><a href="#chapter-${c.n}">整章阅读</a>${c.sections.map(s=>`<a href="#${s.id}"><span>${esc(s.nav||s.title)}</span>${s.priority==='core'?'<span class="tag-core">#</span>':''}</a>`).join('')}</details>`).join('');
$('#menu').addEventListener('click',()=>{$('#sidebar').classList.toggle('open');$('#menu').setAttribute('aria-expanded',$('#sidebar').classList.contains('open'));});
$('#zoom-close').addEventListener('click',()=>$('#zoom').close());$('#zoom-in').addEventListener('click',()=>setZoom(zoomWidth*1.2));$('#zoom-out').addEventListener('click',()=>setZoom(zoomWidth/1.2));$('#zoom-fit').addEventListener('click',()=>setZoom(Math.max(400,$('#zoom').clientWidth-40)));$('#zoom').addEventListener('click',e=>{if(e.target===$('#zoom'))$('#zoom').close();});
$('#print').addEventListener('click',()=>window.print());
let printDetails=[];addEventListener('beforeprint',()=>{printDetails=[...document.querySelectorAll('.exercise')].filter(x=>!x.open);printDetails.forEach(x=>x.open=true);});addEventListener('afterprint',()=>printDetails.forEach(x=>x.open=false));
$('#search').addEventListener('input',()=>{const q=$('#search').value.trim();if(!q){render();return;}const words=q.toLowerCase().split(/\s+/),found=flat.filter(s=>words.every(w=>searchText.get(s.id).includes(w)));$('#view').innerHTML=`<div class="hero"><span class="eyebrow">SEARCH / FULL TEXT</span><h1>搜索：${esc(q)}</h1><p>找到 ${found.length} 节（涵盖正文、术语与图名）。</p></div><div class="results">${found.map(s=>`<a class="result" href="#${s.id}"><strong>${esc(s.title)} ${badge(s.priority,s.level)}</strong><small>第 ${esc(s.chapterCode)} 章 · ${esc(s.chapterTitle)}</small><p>${esc(s.lead)}</p></a>`).join('')||'<p>没有匹配结果，可尝试更短的术语。</p>'}</div>`;$('#breadcrumb').textContent='课程 / 全文搜索';});
addEventListener('hashchange',render);render();if(!storageOK)notice('浏览器存储不可用，进度不会持久保存；阅读与自测仍可使用。');
