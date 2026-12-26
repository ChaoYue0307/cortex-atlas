"use strict";
const stages={EARLY_PHASE1:'早期 I 期',PHASE1:'I 期',PHASE2:'II 期',PHASE3:'III 期',PHASE4:'IV 期',NA:'分期不适用'};
const progress={RECRUITING:'招募中',ACTIVE_NOT_RECRUITING:'进行中，停止招募',COMPLETED:'已完成',NOT_YET_RECRUITING:'尚未招募',ENROLLING_BY_INVITATION:'邀请入组',TERMINATED:'已提前终止',SUSPENDED:'已暂停',WITHDRAWN:'启动前撤回',UNKNOWN:'状态不明'};
const modes={DRUG:'药物',BIOLOGICAL:'生物制品',GENETIC:'遗传干预',BEHAVIORAL:'行为干预',DEVICE:'器械',DIETARY_SUPPLEMENT:'膳食补充',PROCEDURE:'操作',COMBINATION_PRODUCT:'组合产品',DIAGNOSTIC_TEST:'诊断检测',RADIATION:'放射',OTHER:'其他'};
const phaseText=r=>r.phases.map(x=>stages[x]||x).join(' / ')||'未注明分期';
const ctSource=n=>'https://clinicaltrials.gov/study/'+n;
const processed=()=>db.trialStats.version.dataTimestamp.slice(0,10);
function setupTrialFilters(t){
 $('trialMore').hidden=t!=='trials';
 if(t!=='trials')return;
 options('topic','干预类型',Object.values(modes));
 options('year','试验分期',[...Object.values(stages),'未注明分期']);
 options('status','登记状态',Object.values(progress));
 options('purpose','研究目的',Object.values(db.trialStats.selected));
 options('posted','结果披露',['已贴出结果','未贴出结果']);
 options('allocation','分组设计',['随机分组','非随机分组','不适用或未注明']);
}
function matchTrial(x,a,b){
 const status=$('status').value,purpose=$('purpose').value,posted=$('posted').value,allocation=$('allocation').value;
 return (!a||x.interventions.some(([k])=>modes[k]===a))&&
  (!b||(x.phases.length?x.phases.some(k=>stages[k]===b):b==='未注明分期'))&&
  (!status||progress[x.status]===status)&&(!purpose||db.trialStats.selected[x.purpose]===purpose)&&
  (!posted||posted===(x.results?'已贴出结果':'未贴出结果'))&&
  (!allocation||allocation===allocationText(x));
}
function allocationText(x){return x.allocation==='RANDOMIZED'?'随机分组':x.allocation==='NON_RANDOMIZED'?'非随机分组':'不适用或未注明'}
const therapyLinks=(t,y)=>db.therapy.filter(x=>x[t]?.includes(y.id));
function showRoutes(t,y){return refs('therapy',therapyLinks(t,y).map(x=>x.id),'相关药物与干预方向')}
function trialNote(){
 return 'ClinicalTrials.gov 处理于 '+esc(processed())+'。覆盖治疗、预防和支持照护，含历史试验与混合人群。<b>有登记结果不代表有效。</b> <a href="#register">范围与统计</a>　<a href="#therapy">按研究问题探索</a>';
}
function trialOverview(){
 const s=db.trialStats;
 const row=(k,v)=>'<li>'+esc(k)+'　<b>'+fmt(v)+'</b></li>';
 return h('临床试验索引如何解读')+'<p>数据来自美国政府的 '+external('https://clinicaltrials.gov/','ClinicalTrials.gov')+'，处理日期 '+esc(processed())+'。本站提供有时间标记的研究快照。核实当前状态请以各项登记原页为准。</p>'+
 part('检索范围','按疾病字段检索 Alzheimer Disease 并限定介入性研究，返回 '+fmt(s.total)+' 条。保留下列三类主要目的，再要求登记简题或病种中明确出现字串 alzheim（忽略大小写），共 '+fmt(s.included)+' 条。可能包含混合痴呆、健康高风险人群及照护者研究。只出现缩写或仅在详细描述中提及 AD 的研究可能漏收，例如 A4。')+
 '<ul>'+Object.entries(s.selected).map(([k,n])=>row(n,s.purposeCounts[k])).join('')+'</ul>'+
 part('这些数字不能相加','其中 '+fmt(s.randomized)+' 条登记为随机分组，'+fmt(s.completed)+' 条显示已完成，'+fmt(s.results)+' 条在登记库贴出结果。这三个维度会重叠。一项研究也可含多种干预或多个分期。研究数量不能替代独立药物数量。')+
 part('如何变换原始资料','按 NCT 号去重检查，按最近更新日期及编号倒序。保留简题、病种、首次及最近发布日期、分期、目的、状态、分组、例数及其类型、结果披露标志、干预类型与名称、主要终点名称与时间窗。字段扁平化，类别用中文展示。未保存个人联系人、地点、具体方案、结果数值及次要终点。CSV 保留登记代码并补充原页链接与处理日期。')+
 part('评估模型时的陷阱','快照中的主要终点可能已修订。要回测一个早期的预测，需回到官方版本历史，冻结当时可见的字段，移除后续更新和结果信息。未贴出结果也可能已有论文。')+
 '<p>'+external('https://clinicaltrials.gov/terms-conditions','原库使用条款')+'　'+external('https://clinicaltrials.gov/data-api/about-api/study-data-structure','原始字段定义')+'　<a href="#papers/pipeline-26">对照药物管线年报</a></p><a class="action" href="#trials">查找试验</a>';
}
function trialEntry(x){
 const listed=x.size?.count!=null?fmt(x.size.count)+' 人（'+(x.size.type==='ACTUAL'?'实际':x.size.type==='ESTIMATED'?'预计':'类型未注明')+'）':'例数未注明';
 const list=(rows,fn)=>'<ul class="refs">'+(rows.length?rows.map(fn).join(''):'<li>登记未列出</li>')+'</ul>';
 return h(x.title)+'<p class="meta">'+esc([x.id,db.trialStats.selected[x.purpose],phaseText(x),allocationText(x),listed].join(' · '))+'</p>'+
 '<p>'+esc(progress[x.status]||x.status)+'　'+(x.results?'已贴出登记结果':'未贴出登记结果')+'　'+esc(x.updated)+' 更新</p>'+
 '<div class="actions">'+external(ctSource(x.id),'核实最新登记').replace('<a ','<a class="action primary" ')+'<a class="action" href="#register">数据处理说明</a></div>'+
 '<div class="box">ClinicalTrials.gov 处理于 '+esc(processed())+'。此处列出登记设计，不能据此判断有效性、安全性或当前招募资格。</div>'+
 part('登记病种',x.conditions.join(' · '))+'<h3>干预与对照</h3>'+list(x.interventions,([k,n])=>'<li>'+esc(n)+' <small>'+esc(modes[k]||k)+'</small></li>')+
 '<h3>主要终点与时间窗</h3>'+list(x.endpoints,([k,n])=>'<li>'+esc(k)+'<br><small>'+esc(n||'时间未注明')+'</small></li>')+
 part('登记时间','首次公开于 '+x.posted+'。本页展示快照中的最新字段，不一定是试验最初登记的版本。')+showRoutes('trials',x)+'<a href="#trials">全部试验</a>';
}
function therapyEntry(x){
 const extra=(x.sources||[]).map(([label,url])=>external(url,label)).join('　');
 return h(x.title)+'<p class="meta">'+esc(x.area+' · '+x.stage)+'</p>'+part('现有研究走到了哪一步',x.summary)+
 '<div class="box"><b>AI 可以检验的问题</b><br>'+esc(x.ai)+'</div>'+part('哪些证据还缺失',x.gap)+part('值得投入的下一项实验',x.next)+
 (extra?'<p>'+extra+'</p>':'')+refs('proposals',x.proposals,'展开研究提案')+refs('papers',x.papers,'研究依据与反例')+
 (x.trials.length?'<h3>相关试验与登记终点</h3><p class="meta">ClinicalTrials.gov 处理于 '+esc(processed())+'。仅列相关研究，可能与所引论文属于不同试验。</p><ul class="refs">'+x.trials.map(id=>'<li><a href="#trials/'+id+'">'+esc(id+'　'+(db.trialStats.titles[id]||'核对原始登记'))+'</a></li>').join('')+'</ul>':'')+
 refs('datasets',x.datasets,'数据与访问条件')+refs('benchmarks',x.benchmarks,'评测与可迁移的方法')+'<div class="actions"><a class="action" href="#therapy">所有方向</a><a class="action" href="#txpilot">试答证据判断题</a></div>';
}
function txpilot(i=0,j=0,answers=[]){
 const test=db.txpilot,pair=test.pairs[i],item=pair.items[j],host=$('article');
 const opening=h('试验结论能说到哪一步？')+'<p class="meta">TrialScope-AD · 教学原型　'+(i+1)+' / '+test.pairs.length+' 组</p><h3>'+esc(pair.topic)+'</h3>'+
 pair.evidence.map(e=>'<p>'+esc(e.text)+' <a href="#papers/'+esc(e.paper)+'">原文依据</a></p>').join('');
 if(item){
  host.innerHTML=opening+'<div class="box">命题 '+(j+1)+' / 2　'+esc(item.claim)+'</div><p>直接矛盾选“反驳”，无法从材料判断选“证据不足”。</p><div class="actions">'+test.labels.map(l=>'<button class="action" data-choice="'+esc(l)+'">'+esc(l==='不足'?'证据不足':l)+'</button>').join('')+'</div>';
  host.querySelectorAll('[data-choice]').forEach(b=>b.onclick=()=>txpilot(i,j+1,[...answers,b.dataset.choice]));
 }else{
  const good=pair.items.filter((it,k)=>it.label===answers[k]).length;
  host.innerHTML=opening+'<div class="box">本组答对 '+good+' / 2 题</div>'+pair.items.map((it,k)=>part(it.claim,'你的选择为“'+answers[k]+'”，参考判断为“'+it.label+'”。'+it.why)).join('')+'<div class="actions"><button class="action primary" id="nextTx">'+(i+1===test.pairs.length?'从头开始':'下一组')+'</button><a class="action" href="#therapy">返回专题</a>'+external('https://github.com/ChaoYue0307/cortex-atlas/tree/main/txpilot','离线评分与局限')+'</div>';
  $('nextTx').onclick=()=>txpilot((i+1)%test.pairs.length);
 }
 $('detail').scrollTop=0;
}

const trialWords=new WeakMap();
const registryTerms=[
 ['lecanemab','仑卡奈单抗'],['donanemab','多奈单抗 多纳单抗'],['semaglutide','司美格鲁肽'],['bumetanide','布美他尼'],['metformin','二甲双胍'],['aducanumab','阿杜卡奴单抗'],['suvorexant','苏沃雷生'],['valacyclovir','伐昔洛韦'],['amyloid','淀粉样蛋白'],['sleep','睡眠'],['ultrasound','超声'],['transcranial magnetic stimulation','经颅磁刺激'],['agitation','激越'],['stem cell','干细胞'],['caregiver','照护者 照顾者'],['exercise','运动'],['hearing','听力'],['vaccine','疫苗'],['cognitive function','认知功能'],['blood-brain barrier','血脑屏障']
];
function trialSearch(x){
 if(!trialWords.has(x)){
  const raw=JSON.stringify(x).toLowerCase();
  const words=registryTerms.filter(([k])=>raw.includes(k)).map(([,v])=>v);
  trialWords.set(x,[raw,...words].join(' '));
 }
 return trialWords.get(x);
}
