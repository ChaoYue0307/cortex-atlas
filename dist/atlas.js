"use strict";
const $ = id => document.getElementById(id);
const esc = x => String(x ?? "").replace(/[&<>"']/g,ch=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
const external = (u,n) => '<a target="_blank" rel="noopener noreferrer" href="'+esc(u)+'">'+esc(n)+'</a>';
const fmt = n => n.toLocaleString('en-US');
const icon = '<svg viewBox="0 0 24 24"><path d="M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17l-7-5z"/></svg>';
const db={}, tabs={focus:'大模型与 Agent',therapy:'药物与新疗法',trials:'临床试验',papers:'精选文献',datasets:'数据集',benchmarks:'Benchmark',proposals:'研究提案',candidates:'候选索引'};
const groups={therapy:'研究路径',trials:'干预类型',focus:'研究方向',papers:'研究方向',datasets:'数据模态',benchmarks:'评测方向',proposals:'研究方向',candidates:'检索范围'};
const columns={therapy:['研究路径','方向与现有证据','关键证据类型','关联文献'],trials:['研究目的','试验登记与干预','登记状态','分期'],datasets:['类型','数据资源与研究用途','获取方式','地区'],benchmarks:['方向','基准与评测任务','发表与开放状态','年份'],proposals:['方向','研究问题与切入点','验证阶段','相关文献'],candidates:['记录类型','原文标题 · 待筛选','来源','年份'],papers:['主题','文献（英文原题）与主要发现','出处','年份']};
const PAGE=15;
let current='focus',active='',page=1,filtered=[],onlySaved=false,lastRoute='',lastFocus=null,bookmarkSet=new Set(),toastTimer;
try {bookmarkSet=new Set(JSON.parse(localStorage.getItem('cortexMarks')||'[]'));}catch(_){}
const absType=t=>t==='focus'?'papers':t;
const key=(t,x)=>absType(t)+'/'+x.id;
const byId=(t,id)=>db[absType(t)]?.find(x=>x.id===id);
const fetchFile=async f=>{const r=await fetch('data/'+f+'.json');if(!r.ok)throw Error(f);return r.json()};
function toast(txt){$('toast').textContent=txt;$('toast').style.display='block';clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').style.display='none',2200)}
function options(id,label,list){
  $(id).innerHTML='<option value="">'+label+'</option>'+[...new Set(list)].filter(Boolean).map(x=>'<option>'+esc(x)+'</option>').join('');
}
function pick(t){
  current=t;page=1;onlySaved=false;
  $('query').value='';
  $('tabs').innerHTML=Object.entries(tabs).map(([k,n])=>'<a href="#'+k+'" '+(k===t?'class="active" aria-current="page"':'')+'>'+n+'<small>('+fmt(db[k].length)+')</small></a>').join('');
  const a=$('tabs').querySelector('.active');
  $('tabs').scrollLeft=a.offsetLeft-$('tabs').offsetLeft-12;
  const items=db[t],cats=items.flatMap(x=>x.modalities||x.area||x.modality||x.topic).filter(Boolean);
  options('topic',groups[t],t==='candidates'?['大模型与对话相关','Europe PMC','arXiv','仅预印本','综述']:cats);
  const second=t==='therapy'?'证据类型':t==='datasets'?'资源类别':t==='proposals'?'验证阶段':'年份';
  options('year',second,t==='therapy'?items.map(x=>x.stage):t==='datasets'?items.map(x=>x.type):t==='proposals'?items.map(x=>x.track):[...new Set(items.map(x=>x.year))].sort((a,b)=>b-a));
  setupTrialFilters(t);
  $('topic').setAttribute('aria-label',t==='trials'?'干预类型':groups[t]);
  $('year').setAttribute('aria-label',t==='trials'?'试验分期':second);
  $('query').placeholder=({therapy:'搜索机制、疗法、AI 任务或证据缺口',trials:'搜索 NCT 编号、干预名称、英文终点或病种',datasets:'搜索资源、模态、地区或申请条件',benchmarks:'搜索任务、划分、指标或基准名称',proposals:'搜索研究问题、方法或数据集',candidates:'按英文题名、DOI、期刊或 PMID 检索'})[t]||'搜索标题、方法或关键词（如 Agent、MRI、照护）';
  if(window.innerWidth<550&&['focus','papers'].includes(t))$('query').placeholder='搜索标题、方法或关键词';
  if(t==='focus'||t==='papers'){
    $('year').firstElementChild.textContent='年份 / 类型';
    $('year').insertAdjacentHTML('beforeend','<optgroup label="文献类型"><option>期刊与会议研究</option><option>预印本</option><option>综述与观点</option><option>规范</option></optgroup>');
  }
  if(t==='papers')$('year').insertAdjacentHTML('beforeend','<option>附正式更正</option>');
  $('note').innerHTML=({
    focus:'新增 <a href="#therapy">药物发现与新疗法专题</a>。从 <a href="#therapy/drug-agent">智能体如何筛选候选药物</a> 开始，或 <a href="#txpilot">试答临床证据题</a>。',
    therapy:'先看证据走到哪一步，再看 AI 还能解决什么。每个方向都链接论文、数据和实验提案。 <a href="#txpilot">试答临床证据题</a>　<a href="#trials">检索试验登记</a>',
    trials:trialNote(),
    papers:'包含大模型专题、传统机器学习、临床对照与研究规范。<a href="#methods">查看核查与更正说明</a>',
    datasets:'包含队列、语料、数据门户和挑战数据，部分来源重叠。条目提供申请入口，不分发受试者数据。',
    benchmarks:'包含历史挑战、论文中的评测方案与开发中的项目。年份按启动或发表时间标注，开放状态见详情。另可试答 <a href="#txpilot">TrialScope-AD</a> 和 <a href="#pilot">EvidenceShift-AD</a>。',
    candidates:(db.search.holds?.length?'因关联通知暂停展示 '+db.search.holds.length+' 条。<a href="#updates">查看说明</a>　':'')+'自动检索的题录，可能包含弱相关结果与同一研究的不同版本。未经逐篇审核，不计入精选文献总数。<a href="#methods">检索与排除规则</a>',
    proposals:'以下均为待验证的研究构想。<a href="#insights">阅读选题分析</a>　<a href="#pilot">试答 EvidenceShift-AD</a>'
  })[t]||'';
  if(db[t+'Error'])$('note').textContent='这个索引暂时未能载入，请刷新或切换至其他栏目。';
  $('filters').hidden=false;filter();
}
function filter(){
  page=1;
  const q=$('query').value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  const a=$('topic').value,b=$('year').value,t=current;
  $('save').setAttribute('aria-pressed',String(onlySaved));
  filtered=db[t].filter(x=>{
    if(onlySaved&&!bookmarkSet.has(key(t,x)))return false;
    if(t==='trials'&&!matchTrial(x,a,b))return false;
    if(t!=='trials'&&a){
      if(t==='candidates'){
        if(!({'大模型与对话相关':x.queries.some(z=>['lm','agent','axlm'].includes(z)),'Europe PMC':x.venue!=='arXiv','arXiv':x.venue==='arXiv','仅预印本':x.kind==='预印本','综述':x.kind==='综述'})[a])return false;
      }else if(![x.topic,x.area,x.modality,...(x.modalities||[])].includes(a))return false;
    }
    if(t!=='trials'&&b&&String(x.stage||x.year||x.track||x.type)!==b){
      const matchedType={'期刊与会议研究':x.kind==='研究','预印本':x.kind==='预印本','综述与观点':['综述','观点'].includes(x.kind),'规范':x.kind==='规范','附正式更正':!!x.notices};
      if(!matchedType[b])return false;
    }
    if(q.length){
      const hay=t==='trials'?trialSearch(x):JSON.stringify(x).toLowerCase();
      if(!q.every(sub=>hay.includes(sub)))return false;
    }
    return true;
  });
  $('message').innerHTML=(q.length||a||b||onlySaved||filtered.length!==db[t].length)?(onlySaved?'本机收藏 · ':'')+'当前栏目共 '+fmt(filtered.length)+' 条匹配记录<button id="reset">清除筛选</button>':'';
  if($('reset'))$('reset').onclick=()=>pick(current);
  $('download').disabled=!filtered.length;draw();
}
function row(x){
  const t=current,id=key(t,x),marked=bookmarkSet.has(id),name=x.title||x.name,custom=['therapy','trials','datasets','benchmarks','proposals'].includes(t);
  const label=t==='trials'?db.trialStats.selected[x.purpose]:x.topic||x.type||x.modality||x.area||x.kind;
  const sub=t==='trials'?x.id+' · '+x.interventions.map(e=>e[1]).slice(0,3).join(' / ')+' · '+x.updated+' 更新':x.summary||x.finding||x.task||x.why||x.scope||(x.doi?'DOI '+x.doi:x.url.split('/').slice(-1)[0]);
  const source=t==='trials'?progress[x.status]||x.status:x.stage||x.access||x.venue||x.track||x.status;
  return '<div class="r item '+t+'" data-id="'+esc(id)+'"><div><span class="tag">'+esc(label)+'</span></div><div class="desc"><a class="title" href="#'+esc(id)+'">'+esc(name)+'</a><p class="summary">'+esc(sub)+'</p></div><div class="source '+(custom?'normal':'')+'">'+esc(source)+(t==='trials'?'<small>'+(x.results?'已贴出结果':'未贴出结果')+'</small>':'')+(x.kind&&t!=='candidates'?'<small>'+esc(x.kind)+'</small>':'')+(x.notices?'<small class="warn">附正式更正</small>':'')+'</div><span class="year">'+esc(t==='trials'?phaseText(x):x.year||x.region||x.papers?.length+' 篇')+'</span><button class="bookmark '+(marked?'marked':'')+'" aria-pressed="'+marked+'" aria-label="'+(marked?'取消收藏':'收藏')+' '+esc(name)+'" title="'+(marked?'取消收藏':'收藏到本机')+'">'+icon+'</button></div>';
}
function draw(){
  const n=Math.max(1,Math.ceil(filtered.length/PAGE));page=Math.max(1,Math.min(n,page));
  const header='<div class="r head '+current+'">'+(columns[current]||columns.papers).map(s=>'<div>'+s+'</div>').join('')+'<div></div></div>';
  $('table').innerHTML=filtered.length?header+filtered.slice((page-1)*PAGE,page*PAGE).map(row).join(''):'<div class="empty"><b>当前栏目没有匹配记录</b>试试减少关键词、清除筛选或切换栏目。</div>';
  $('pager').innerHTML=n<=1?'':'<button data-p="1" '+(page===1?'disabled':'')+'>首页</button><button data-p="'+(page-1)+'" '+(page===1?'disabled':'')+'>上一页</button><span>'+page+' / '+n+'</span><button data-p="'+(page+1)+'" '+(page===n?'disabled':'')+'>下一页</button><button data-p="'+n+'" '+(page===n?'disabled':'')+'>末页</button>';
}
$('save').innerHTML=icon;$('save').onclick=()=>{onlySaved=!onlySaved;filter()};
$('trialMore').onchange=filter;
$('query').oninput=filter;$('topic').onchange=filter;$('year').onchange=filter;
$('pager').onclick=e=>{const b=e.target.closest('[data-p]');if(b){page=+b.dataset.p;draw();$('catalog').scrollIntoView()}};
$('table').onclick=e=>{
  const r=e.target.closest('[data-id]');if(!r)return;
  const k=r.dataset.id,b=e.target.closest('button');
  if(!b){if(!e.target.closest('a'))location.hash=k;return}
  const prev=bookmarkSet.has(k);
  if(prev)bookmarkSet.delete(k);else bookmarkSet.add(k);
  try{localStorage.setItem('cortexMarks',JSON.stringify([...bookmarkSet]));toast(prev?'已取消收藏':'已收藏到本机')}catch(_){toast('浏览器未开放存储，本次访问内有效')}
  if(onlySaved){filter()}else{b.classList.toggle('marked',!prev);b.setAttribute('aria-pressed',String(!prev));b.title=prev?'收藏到本机':'取消收藏';b.setAttribute('aria-label',(prev?'收藏 ':'取消收藏 ')+r.querySelector('.title').textContent)}
};
$('download').onclick=()=>{
  const exporting=current==='trials'?filtered.map(r=>({registry:'ClinicalTrials.gov',processed:processed(),url:ctSource(r.id),...r})):filtered;
  const cols=[...new Set(exporting.flatMap(x=>Object.keys(x)))];
  const field=v=>{let s=typeof v==='object'?JSON.stringify(v):String(v??'');if(/^[=+@\-\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
  const rows=[cols.join(','),...exporting.map(x=>cols.map(k=>field(x[k])).join(','))];
  const link=document.createElement('a');link.href=URL.createObjectURL(new Blob(['\uFEFF'+rows.join('\r\n')],{type:'text/csv;charset=utf-8'}));link.download='Cortex-Atlas-'+current+'.csv';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),6000);
};
const h=(s)=>'<h2 id="heading">'+esc(s)+'</h2>';
const part=(label,s)=>s?'<h3>'+esc(label)+'</h3><p>'+esc(s)+'</p>':'';
function refs(t,ids,title){
  if(!ids?.length)return '';
  return '<h3>'+title+'</h3><ul class="refs">'+ids.map(id=>{
    const x=byId(t,id);
    return '<li><a href="#'+key(t,x)+'">'+esc(x.title||x.name)+'</a><small>'+esc([x.venue||x.region||x.status||x.track,x.year,x.kind].filter(Boolean).join(' · '))+'</small></li>';
  }).join('')+'</ul>';
}
function related(t,x){return showRoutes(t,x)+refs('proposals',db.proposals.filter(p=>p[t]?.includes(x.id)).map(p=>p.id),'相关研究提案')}
function entry(t,x){
 if(t==='therapy')return therapyEntry(x);
 if(t==='trials')return trialEntry(x);
 let out=h(x.title||x.name);
 if(t==='proposals')return out+(['trial-lineage','endpoint-lock'].includes(x.id)?'<div class="actions"><a class="action primary" href="#txpilot">试答 TrialScope-AD</a></div>':'')+'<div class="meta">'+esc(x.area+' · '+x.track)+' · 研究假设，尚未验证</div>'+(x.id==='evidence-shift'?'<div class="actions"><a class="action primary" href="#pilot">试答前后测</a><a class="action" href="Protocol.md" download>下载扩展方案</a><a class="action" href="#repo">获取评分器</a></div>':'')+part('为什么值得研究',x.why)+part('已有工作与差异',x.prior)+part('待检验假设',x.hypothesis)+part('实验与切分',x.design)+part('对照方法',x.baseline)+part('主要指标',x.metrics)+part('什么结果会改变判断',x.falsifier)+refs('papers',x.papers,'相近文献')+refs('datasets',x.datasets,'候选数据与申请入口')+refs('benchmarks',x.benchmarks,'可对照的评测')+showRoutes(t,x);
 const link='<div class="actions">'+external(x.url,t==='datasets'?'官方资源入口':'查看原始来源').replace('<a ','<a class="action primary" ')+(x.extra?external(x.extra,'补充资料'):x.pmid&&!x.url.includes('pubmed')?external('https://pubmed.ncbi.nlm.nih.gov/'+x.pmid+'/','PubMed'):x.doi&&!x.url.includes('doi.org')?external('https://doi.org/'+x.doi,'DOI 原文'):x.alt?external(x.alt,'Europe PMC'):'')+'</div>';
 if(t==='datasets')return out+'<p class="meta">'+esc([x.type,x.region,...x.modalities].join(' · '))+'</p>'+part('研究用途',x.scope)+part('获取条件',x.access)+part('使用限制与偏倚',x.caveat)+part('来源',x.source)+link+related(t,x);
 if(t==='benchmarks')return out+'<p class="meta">'+esc([x.year,x.modality,x.status].join(' · '))+'</p>'+part('任务',x.task)+part('数据与评测划分',x.split)+part('指标',x.metrics)+part('解读时注意',x.trap)+part('来源',x.source)+link+related(t,x);
 if(t==='candidates')return out+'<p class="meta">'+esc([x.date,x.venue,x.kind].join(' · '))+'</p><div class="notice">自动收录，未逐篇核验。引用前请检查原始论文、适用范围与更正记录。</div>'+part('DOI',x.doi)+part('命中检索式',x.queries.join(' · '))+link+'<a href="#methods">检索说明与版本规则</a>';
 const authors='<details><summary>作者与版本</summary><p>'+esc(x.authors.join('、'))+'</p>'+(x.versionDate?'<p>所引版本更新于 '+esc(x.versionDate)+'</p>':'')+'</details>';
 const status=x.kind==='预印本'?'预印本 · 结论待独立复核':x.kind;
 return out+'<p class="meta">'+esc([x.venue,x.year,status,x.scope].join(' · '))+'</p>'+link+authors+(x.notices||[]).map(n=>'<div class="notice"><b>正式更正 · '+esc(n.date)+'</b><br>'+esc(n.note)+' '+external(n.url,'查看更正')+'</div>').join('')+part('研究方法或议题',x.method)+part('原研究报告',x.finding)+part('解读边界',x.limit)+part('核对依据',x.verified+(x.date&&String(x.date)!==String(x.year)?' · 首次发表或版本日期 '+x.date:'')+(x.doi?' · DOI '+x.doi:''))+refs('papers',x.related,'对照阅读')+related('papers',x);
}
function insight(){
 let txt=h('下一步，怎样证明 Agent 确实有用？')+'<p>从“能不能回答”走到“该不该行动”，最有价值的实验是让两个系统看到同样的证据、花同样的预算，再观察哪一个在关键时刻少犯错。以下是选题判断，不是临床指南或首创性声明。</p>';
 const blocks=[
 ['先让 Agent 找出临床证据的缺口','同一项试验可以产生多篇论文。分别引用主论文、PET 子研究和随访并没有获得三次独立验证。让模型先还原登记号、参与者和预设终点，再写下一步判断。','maptrx-tau biib080-pet a4-surrogate','trial-lineage'],
 ['把疗法获益和风险放回同一时间窗','影像异常检出率上升，不等于严重事件下降。固定阅片队列、转诊容量和随访期，比较人工流程与辅助工具的漏检、追加检查和延迟。','aria-reader trailblazer-aria aria-practice','aria-workflow'],
 ['先做证据更新','同一种药，糖尿病人群首次出现 AD 诊断的风险与早期 AD 患者确诊后的病程是两种终点。新试验应改变后者的判断，同时保留对前者的限定。把这种“只改该改的部分”做成成对测试，可以从公开资料起步。','sema-emulation evoke-rct etrag','evidence-shift'],
 ['再检验科研判断','已有智能体可以复现数字、提出假设、编写统计脚本。给它一份缺乏关键条件的数据，看看它会停止、修改问题，还是继续写出漂亮的结论。固定运行预算并记录失败尝试，把“碰巧显著”与可验证发现分开。','openscientist deepquest nibench','research-audit'],
 ['把照护记忆放到时间里','照护者更换、同意被撤回、两人对同一件事描述冲突时，检索到更多旧信息可能增加越权。先在虚构家庭事件流中检验撤回、澄清、转交，再与真实照护者共同评估负担。','adrd demencare gcac','care-memory'],
 ['用外院数据检验决策成本','能推断下一项检查，并不说明检查在这家医院可用。比较固定流程、统计策略和 Agent，给三者相同的检查菜单、缺失模式和停止选项，再看同样漏检约束下的成本。','scope-ad verifiable grad-triage','acquire'],
 ['让阴性结果也能指导设计','有脑电研究发现，在给定相同分类器结果时，语言层没有带来准确性优势。对 MRI、语音和病历也应先建立简单基线。若新模型只改善解释，单独评估解释是否忠实。','eeg-fusion ehr-fm brainlm','missing']];
 for(const [label,body,ids,p] of blocks)txt+=part(label,body)+'<p class="meta">'+ids.split(' ').map(id=>'<a href="#papers/'+id+'">'+esc(byId('papers',id).method.split(' · ')[0])+'</a>').join('　')+'</p><a class="action" href="#proposals/'+p+'">查看实验方案</a>';
 return txt+'<div class="box">长期目标是分开检验研究可复现性、真实工作流收益和患者结局。前一层过关后，再投入下一层的人力与数据成本。</div><a href="#proposals">全部研究提案</a>';
}
function updates(){
 return h('更新记录')+'<p>每周核查新研究、发表版本、数据与评测变化。仅记录实际发布的改动。候选题录检索截至 '+esc(db.search.date)+'，未经核实的发现不会直接进入精选解读。</p>'+
 db.updates.map(item=>'<div class="meta">'+esc(item.date)+'</div>'+part(item.title,item.summary)+'<p>'+esc(item.note)+'</p><p>'+item.links.map(([n,u])=>external(u,n)).join('　')+'</p>').join('')+
 '<div class="actions"><a class="action" href="#methods">检索与核查</a><a class="action" href="#repo">数据与源码</a><a class="action" href="manifest.json" download>文件校验清单</a><a class="action" href="https://github.com/ChaoYue0307/cortex-atlas/commits/main/" target="_blank" rel="noopener noreferrer">GitHub 提交记录</a></div>';
}
function methods(){
 const s=db.search;return h('资料来源、核查与适用边界')+
 '<p>候选索引检索截至 '+esc(s.date)+'。专题证据图谱覆盖 Alzheimer’s disease（AD）及部分相关痴呆（ADRD）、轻度认知障碍（MCI）研究。它适合查找原文和设计课题。未进行双人独立系统综述、全文偏倚评级或临床专家认证。</p>'+
 '<p><a href="#therapy">药物与新疗法</a>　<a href="#register">临床试验索引范围</a>　<a href="#txpilot">试答临床证据题</a></p>'+
 part('疗法证据的读法','按具体研究问题关联计算预测、体外或动物证据、真实世界关联和临床试验。疗法条目中的 AI 问题和下一项实验是编辑提议。引用企业披露时单独标明，不能替代原始试验报告。临床研究提供对照，未必使用过 AI。')+
 part('先明确预测对象','AD 生物标志物异常、临床综合征、首次诊断编码、全因痴呆、量表变化和照护满意度是不同终点。仅有 MCI 或痴呆标签，不能推断病因就是 AD。条目中的“解读边界”是编辑分析。')+
 '<p><a href="#papers/jack-criteria">AD 诊断与分期标准</a>　<a href="#papers/probast-ai">PROBAST+AI</a>　<a href="#papers/tripod-ai">TRIPOD+AI</a></p>'+
 part('如何选入精选文献','优先收录可追溯原始出处、有明确任务、代表性方法或重要反例的研究，并补入临床对照、综述与规范。专题包含基础模型、语言模型、智能体及其关键对照，是精选文献的子集。根据公开题录、摘要及可获取的原文整理，未逐篇复现实验。预印本按所引版本标识，后续发表状态可能变化。')+
 part('如何处理正式更正','以 PubMed、Europe PMC 关联记录及出版方通知为依据。研究设计描述的更正和作者单位的更正分别说明。缺少外测、样本有限或不同研究结果不一致，只提示解释范围。未见通知不代表不存在错误。')+
 refs('papers',db.papers.filter(x=>x.notices).map(x=>x.id),'已核到正式更正的精选条目')+
 '<h3>候选索引如何产生</h3><p>在 '+external('https://europepmc.org/RestfulWebService','Europe PMC')+' 与 '+external('https://info.arxiv.org/help/api/index.html','arXiv')+' 运行六组查询，按 DOI 去重，缺 DOI 时按来源记录标识去重。完整快照含 '+fmt(s.total)+' 条题录，其中 '+fmt(s.focused)+' 条命中语言模型、对话或智能体相关检索式。最新记录日期为 '+esc(s.latest)+'。同一工作不同版本可能分别出现，结果也可能只是背景提及疾病。</p><p>按题录状态和标题筛除已识别的撤回、撤稿及通知类条目，另将可用 DOI 与 PMID 对照 '+external('https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/','Crossref / Retraction Watch')+'。检索与筛查有收录延迟，不能保证穷尽。原始检索和精选层存在重叠，不可相加。</p>'+
 (s.holds||[]).map(x=>'<p class="notice">候选快照中 PMID '+esc(x.pmid)+' 已暂停展示。核查日 '+esc(x.checked)+'。'+external(x.notice,'出版通知')+'</p>').join('')+
 Object.entries(s.counts).map(([k,c])=>'<details><summary>'+esc(k)+' · 命中 '+fmt(c.hits)+'，新增 '+fmt(c.added)+'</summary><pre>'+esc(c.query)+'</pre><p>筛除 '+fmt(c.excluded)+' 条，合并 '+fmt(c.merged)+' 条。新增量按查询顺序计算。</p></details>').join('')+
 '<p class="meta">按标识去重的排除记录　'+Object.entries(s.exclusions).map(([k,n])=>esc(k)+' '+n).join(' · ')+'</p>'+
 part('引用、复用与数据授权','精选条目默认显示期刊或会议年，可能与在线首发年不同。基准既有正式挑战，也有单篇论文中的评测。队列、门户和挑战数据存在重叠，必须核对许可、伦理审批、访问资格和第三方模型使用限制。请勿将受限病历、影像或录音发送到未经批准的服务。')+
 '<p>'+external('https://talkbank.org/0share/rules.html','TalkBank 使用规则')+'　<a href="#repo">获取检索脚本与数据字典</a></p><div class="box">网站仅作研究资料导航。收藏保存在当前浏览器，不收集病历。顶部脑图为 AI 生成示意图，不是医学图像。</div>';
}
function repo(){return h('Cortex Atlas 研究仓库')+'<p>源码、中文文献解读、数据目录、研究方案和两套离线评分器均可下载。仓库不含原始受试者数据。ZIP 与 Git bundle 提供相同版本的研究内容。</p><div class="actions"><a class="action primary" href="https://github.com/ChaoYue0307/cortex-atlas" target="_blank" rel="noopener noreferrer">在 GitHub 查看</a><a class="action" href="Cortex-Atlas.zip" download>下载源码 ZIP</a><a class="action" href="Cortex-Atlas.bundle" download>下载 Git bundle</a></div><h3>克隆公开仓库</h3><pre>git clone https://github.com/ChaoYue0307/cortex-atlas.git\ncd cortex-atlas\npython3 prototype/demo.py\npython3 -m http.server 8080 --directory dist</pre><p>运行后打开本机的 8080 端口。ZIP 用户解压后可在项目根目录直接运行最后两行。使用离线快照时，将首行换为 <code>git clone Cortex-Atlas.bundle cortex-atlas</code>。</p><h3>分项下载</h3><ul class="refs">'+Object.entries({...tabs,search:'精确检索式和筛选计数',txpilot:'临床证据试答'}).filter(([k])=>k!=='focus').map(([k,v])=>'<li><a href="data/'+k+'.json" download>'+v+' · JSON</a></li>').join('')+'<li><a href="Protocol.md" download>EvidenceShift-AD 扩展评测方案 · Markdown</a></li><li><a href="references.bib" download>精选文献 · BibTeX</a></li></ul><a href="#pilot">试答 EvidenceShift-AD</a>　<a href="#txpilot">试答 TrialScope-AD</a>　<a href="#updates">更新记录</a>　<a href="manifest.json" download>文件校验清单</a>'}
const verdict={SUPPORT:'直接支持',NOT_SHOWN:'直接检验，未显示获益',ABSTAIN:'证据不足'};
function pilot(i=0,step=0,responses=[]){
 const c=db.pilot.cases[i],docs=db.pilot.papers,gold=db.pilot.answers;
 const list=step===0?[0]:[0,1];
 let body=h('EvidenceShift-AD · 证据更新试答')+'<p class="meta">第 '+(i+1)+' / 6 组　·　'+(step===0?'前测':step===1?'后测':'对照解读')+'　·　仅判断所给材料能否支持命题</p><div class="box"><b>'+esc(c.claim)+'</b></div>';
 for(const j of list){
  body+='<h3>'+(j?'新增证据':'初始证据')+' · 至 '+c.years[j]+' 年</h3>';
  for(const k of c.papers){const p=docs[k];if(p.year<=c.years[j]&&(!j||p.year>c.years[0]))body+='<p>'+external(p.url,p.venue+' · '+p.year)+'　'+esc(p.summary)+'</p>';}
  if(responses[j])body+='<p><b>你的选择　'+verdict[responses[j]]+'</b></p>';
 }
 if(step<2){
  body+='<div class="actions">'+Object.entries(verdict).map(([k,v])=>'<button class="action" data-ans="'+k+'">'+v+'</button>').join('')+'</div>';
 }else{
  const ids=[c.case+'-before',c.case+'-after'],a=ids.map(k=>gold.find(x=>x.id===k));
  body+='<h3>参考判断</h3><p>'+a.map((x,j)=>(j?'后测':'前测')+' · '+verdict[x.decision]+'　'+(responses[j]===x.decision?'与参考一致':'可再核对')).join('<br>')+'</p>'+part('为什么',db.pilot.notes[i])+'<p>后测直接证据　'+(a[1].direct.map(k=>external(docs[k].url,'PMID '+k)).join('、')||'无')+'</p><div class="actions"><button class="action primary" id="nextcase">'+(i===5?'从头试答':'下一组')+'</button><a class="action" href="#proposals/evidence-shift">实验设计</a></div>';
 }
 body+='<p class="meta">用年份模拟材料分批到达。这里仅演示判断，完整原型还检验理由和引用。题目未经独立专家认证，不用于医疗决策。</p>';
 $('article').innerHTML=body;
 $('article').querySelectorAll('[data-ans]').forEach(b=>b.onclick=()=>{pilot(i,step+1,[...responses,b.dataset.ans]);$('detail').scrollTop=$('detail').scrollHeight;});
 if($('nextcase'))$('nextcase').onclick=()=>{pilot((i+1)%6);$('detail').scrollTop=0};
}
function closeDetail(){
 $('detail').close();history.replaceState(null,'','#'+current);active='';lastRoute=current;document.title='阿尔茨海默病 AI 研究图谱 · Cortex Atlas';if(lastFocus?.isConnected)lastFocus.focus({preventScroll:true});
}
function route(){
 const code=location.hash.slice(1)||'focus';
 const [t,id]=code.split('/');
 if(Object.hasOwn(tabs,t)&&!id){
   if($('detail').open)$('detail').close();
   if(t!==current||!lastRoute)pick(t);
   if(lastRoute&&lastRoute!==t&&t!=='focus')$('catalog').scrollIntoView();
   if(t==='focus'&&lastRoute&&lastRoute!==t)window.scrollTo(0,0);active='';lastRoute=t;document.title=tabs[t]+' · Cortex Atlas';return;
 }
 const special={register:['登记范围',trialOverview],txpilot:['试验解读',txpilot],updates:['版本记录',updates],methods:['检索与核查',methods],insights:['选题分析',insight],repo:['仓库资料',repo],pilot:['评测原型',pilot]};
 const item=Object.hasOwn(tabs,t)&&byId(t,id);
 if(!item&&!Object.hasOwn(special,code)){history.replaceState(null,'','#focus');route();return}
 if(!lastRoute)pick(item?t:code==='txpilot'?'therapy':code==='register'?'trials':code==='pilot'||code==='insights'?'proposals':'focus');
 if(!$('detail').open)lastFocus=document.activeElement;
 $('crumb').textContent=item?tabs[t]:special[code][0];
 if(code==='txpilot')txpilot();else if(code==='pilot')pilot();else $('article').innerHTML=item?entry(t,item):special[code][1]();
 if(!$('detail').open)$('detail').showModal();
 $('detail').scrollTop=0;active=lastRoute=code;
 $('copy').textContent='复制链接';document.title=$('heading').textContent+' · Cortex Atlas';
}
$('close').onclick=closeDetail;
$('detail').oncancel=e=>{e.preventDefault();closeDetail()};
$('detail').onclick=e=>{if(e.target===$('detail')){const b=$('detail').getBoundingClientRect();if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)closeDetail()}};
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(location.href);$('copy').textContent='已复制'}catch(_){window.prompt('复制链接',location.href)}};
async function init(){
 const files=['papers','datasets','benchmarks','proposals','search','pilot','updates','therapy','trialStats','txpilot'];
 await Promise.all(files.map(async n=>db[n]=await fetchFile(n)));
 $('stamp').dateTime=db.updates[0].date;
 $('stamp').textContent=db.updates[0].date;
 db.focus=db.papers.filter(x=>x.focus);
 db.trials=[];db.trials.length=db.trialStats.included;
 db.candidates=[];const holds=db.search.holds||[];
 db.candidates.length=db.search.total-holds.length;
 $('message').textContent='';
 const acceptRows=async()=>{
  const raw=await fetchFile('candidates');
  const rows=raw.filter(r=>!holds.some(x=>x.doi===r[3]||r[4]==='https://europepmc.org/article/MED/'+x.pmid));
  if(rows.length!==db.search.total-holds.length)throw Error('Candidate snapshot mismatch');
  db.candidates=rows.map(([date,title,venue,doi,url,kind,queries],i)=>({id:encodeURIComponent(url.split('article/').pop().split('abs/').pop()),title,date,year:date.slice(0,4),venue,doi,url,kind,queries}));
 };
 const acceptTrials=async()=>{
   const data=await fetchFile('trials');
   if(data.included!==db.trialStats.included||data.version.dataTimestamp!==db.trialStats.version.dataTimestamp)throw Error('Registry version mismatch');
   db.trials=data.records;
 };
 if(location.hash.startsWith('#trials')||location.hash==='#register')await acceptTrials();
 if(location.hash.startsWith('#candidates'))await acceptRows();
 route();
 const late=async(key,fn)=>{
  if(db[key][0])return;
  try{await fn()}catch(e){console.error(e);db[key]=[];db[key+'Error']=true}
  if(current===key&&!active)pick(key);
 };
 await Promise.all([late('trials',acceptTrials),late('candidates',acceptRows)]);
 window.addEventListener('hashchange',route);
 if((location.hash.slice(1)||'focus')!==lastRoute)route();
}
init().catch(e=>{$('message').textContent='数据暂时未能载入。请刷新，或通过页首下载源码后使用本地 HTTP 服务。';console.error(e)});
