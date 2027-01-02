'use strict';
/* 데이터는 모두 data/, schools/<id>/, common/ 의 파일에서 읽는다. 이 파일은 고칠 필요 없음. */
const REPO_URL='https://github.com/ezerahn/home/tree/main/transfer-2027';
const YEARS_COMP=[2025,2026,2027];
const GRAMMAR_PARTS=['수일치','시제','태','가정법','조동사','부정사','동명사','분사','관계사','접속사','형용사·부사','비교','도치·강조','대명사','명사·관사','전치사','병치·특수구문'];
const S={schools:[],app:{},comp:[],common:{},cache:{}};
const $=s=>document.querySelector(s);
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const num=v=>{const n=Number(String(v??'').replace(/[,\s]/g,''));return v===''||v==null||isNaN(n)?null:n};
const won=n=>n==null?'-':n.toLocaleString('ko-KR')+'원';

async function txt(p){const r=await fetch(p,{cache:'no-cache'});if(!r.ok)throw new Error(p+' '+r.status);return r.text()}
async function tryTxt(p){try{return await txt(p)}catch(e){return ''}}
function parseCSV(t){
  t=(t||'').replace(/^﻿/,'');const rows=[];let row=[],cur='',q=false;
  for(let i=0;i<t.length;i++){const c=t[i];
    if(q){if(c==='"'){if(t[i+1]==='"'){cur+='"';i++}else q=false}else cur+=c}
    else if(c==='"')q=true;
    else if(c===','){row.push(cur);cur=''}
    else if(c==='\n'||c==='\r'){if(c==='\r'&&t[i+1]==='\n')i++;row.push(cur);cur='';rows.push(row);row=[]}
    else cur+=c}
  if(cur!==''||row.length){row.push(cur);rows.push(row)}
  const clean=rows.filter(r=>r.some(x=>x.trim()!==''));
  if(!clean.length)return[];
  const h=clean[0].map(x=>x.trim());
  return clean.slice(1).map(r=>Object.fromEntries(h.map((k,i)=>[k,(r[i]??'').trim()])));
}
function md(t){
  if(!t)return '<p class="muted">내용이 없습니다.</p>';
  const inl=s=>esc(s).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/\+\+(.+?)\+\+/g,'<u>$1</u>').replace(/`(.+?)`/g,'<code>$1</code>');
  let out='',list=false,tb=null;
  const flush=()=>{if(tb){out+='<div class="tbl mdt"><table><thead><tr>'+tb[0].map(c=>'<th>'+inl(c)+'</th>').join('')+'</tr></thead><tbody>'+tb.slice(1).map(r=>'<tr>'+r.map(c=>'<td>'+inl(c)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';tb=null}};
  for(const raw of t.split('\n')){const l=raw.trimEnd();
    if(l.trim().startsWith('|')){if(list){out+='</ul>';list=false}const cells=l.trim().replace(/^\||\|$/g,'').split('|').map(c=>c.trim());if(cells.every(c=>/^:?-+:?$/.test(c)))continue;(tb=tb||[]).push(cells);continue}
    flush();
    const li=l.match(/^\s*[-*]\s+(.*)/);
    if(li){if(!list){out+='<ul>';list=true}out+='<li>'+inl(li[1])+'</li>';continue}
    if(list){out+='</ul>';list=false}
    const h=l.match(/^(#{1,3})\s+(.*)/);
    if(h)out+=`<h${h[1].length}>${inl(h[2])}</h${h[1].length}>`;
    else if(l.trim())out+='<p>'+inl(l)+'</p>'}
  if(list)out+='</ul>';flush();return out;
}
function dday(iso){
  if(!iso)return null;const [y,m,dd]=iso.slice(0,10).split('-').map(Number);const n=new Date();return Math.round((new Date(y,m-1,dd)-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/86400000);
}
function ddayTxt(iso){const d=dday(iso);if(d==null)return '-';return d<0?'종료':(d===0?'D-day':'D-'+d)}
function ddayPill(iso){const d=dday(iso);if(d==null)return '';const c=d<0?'':(d<=3?'hot':(d<=14?'warn':''));return `<span class="pill ${c}">${ddayTxt(iso)}</span>`}
const cell=v=>{const [a,...r]=String(v??'').replace(/20(26|27)\./g,"'$1.").split('\n');return esc(a)+(r.length?`<span class="sub">${esc(r.join(' · '))}</span>`:'')};
const sch=id=>S.schools.find(s=>s.id===id);
const appOf=id=>S.app[id]||{};
const applied=id=>appOf(id)['지원여부']==='Y';
const skipped=id=>appOf(id)['지원여부']==='X';
/* 필기고사 날짜가 지난 학교: 회색 처리 */
const past=id=>{const x=sch(id);if(!x)return false;const d=dday(x.exam_date);return d!=null&&(d<0||(d===0&&new Date().getHours()>=18))};
/* 필기고사 날짜가 같은 학교 (지원 안 함 학교는 제외) */
const clash=id=>{const me=sch(id);if(!me||skipped(id))return[];return S.schools.filter(x=>x.id!==id&&x.exam_date===me.exam_date&&!skipped(x.id)).map(x=>x.name)};
const clashPill=id=>{const c=clash(id);return c.length?` <span class="pill clash">⚠ ${esc(c.join('·'))}와 같은 날</span>`:''};
const paid=id=>appOf(id)['결제']==='완료';

/* ---------- 홈 ---------- */
function card(href,ico,title,sub,hot,go='열기',sid=''){
  return `<a class="card${hot===true?' hot':hot==='off'?' off':''}" href="#${href}"><span class="ico">${ico}</span><span class="body"><b>${esc(title)}</b><span class="sub">${sub}</span>${sid?`<span class="badges" data-sid="${sid}"></span>`:''}</span><span class="go">${go}</span></a>`;
}
function viewHome(){
  const now=new Date(),w=['일','월','화','수','목','금','토'][now.getDay()];
  const nApplied=S.schools.filter(s=>applied(s.id)).length;
  return `<div class="top"><div class="tag">편입 워크스페이스</div><div class="date">${now.getFullYear()}. ${String(now.getMonth()+1).padStart(2,'0')}. ${String(now.getDate()).padStart(2,'0')} (${w})</div></div>
  <h1>2027 편입 영어</h1>
  <p class="muted">학교별로 일정·인원·경쟁률·기출 분석을 모읍니다. 카드를 누르면 각 영역으로 이동합니다.</p>
  <div class="sec">지원 · 일정<small>매일 보는 곳</small></div>
  <div class="grid">
   ${card('schools','📋','학교 리스트 · 신청현황',`지원 ${nApplied}곳 · 결제 상태`,true)}
   ${card('schedule','🗓️','시험·발표 일정','필기고사 순서 · 서류 마감')}
  </div>
  <div class="sec">인원 · 경쟁률</div>
  <div class="grid">
   ${card('headcount','👥','학교별 모집인원','경영 · 경제 · 종교 일반편입')}
   ${card('competition','📈','경쟁률 3개년 비교','2025 · 2026 · 2027학년도')}
  </div>
  <div class="sec">학교별 분석<small>어휘·동의어 · 문법 · 독해 · 팁 · 연습문제</small></div>
  <div class="grid">${S.schools.slice().sort((a,b)=>a.exam_date.localeCompare(b.exam_date)).map(s=>card('school-'+s.id,applied(s.id)?'✅':skipped(s.id)?'➖':'🏫',s.name,`필기 ${esc(s.exam_date.slice(5).replace('-','.'))} · ${ddayTxt(s.exam_date)}${applied(s.id)?' · 지원':skipped(s.id)?' · 지원 안 함':''}${clash(s.id).length?`<br><span class="clashtxt">⚠ ${esc(clash(s.id).join('·'))}와 시험일 겹침</span>`:''}`,(skipped(s.id)||past(s.id))?'off':applied(s.id)?true:false,'열기',s.id)).join('')}</div>
  <p class="muted legend"><span class="bdg b1">기출 분석</span> 어휘·문법·독해 분석이 들어 있음 <span class="bdg b2">예상문제</span> 풀 수 있는 세트 문항 수 <span class="bdg b4">예상단어</span> 2027 예상 단어 시험지 문항 수 · 표시가 없는 학교는 일정·인원 정보만 있습니다.</p>
  <div class="sec">공통 학습</div>
  <div class="grid">
   ${card('vocab','🔤','필수 어휘 · 동의어','학교 구분 없이 외울 것')}
   ${card('grammar','✏️','문법 체크리스트','파트별 필수 암기')}
   ${card('genres','📰','독해 지문 장르 가이드','기사문 · 철학 · 과학 …')}
   ${card('quiz','🧩','연습문제','공통 + 학교별 문제 풀기',true)}
   ${card('wordtest','📝','2027 예상 단어 시험지','경기 · 가천 · 단국 · 세종 · 인쇄용',true)}
  </div>
  <p class="muted" style="margin-top:40px">자료 추가·수정 방법은 <a href="${REPO_URL}" target="_blank" rel="noopener">저장소의 README</a>를 보세요.</p>`;
}

S.meta={};
async function schoolMeta(id){
  if(S.meta[id])return S.meta[id];
  const [vm,pr,pd]=await Promise.all([tryTxt(`schools/${id}/vocab.md`),tryTxt(`schools/${id}/practice.json`),tryTxt(`schools/${id}/predicted.csv`)]);
  let q=[];try{q=JSON.parse(pr||'[]')}catch(e){}
  const sets=q.filter(x=>x.set);
  return S.meta[id]={analysis:!!vm.trim(),nq:sets.length,nsets:new Set(sets.map(x=>x.set)).size,detail:sets.some(x=>x.detail),nw:parseCSV(pd).filter(r=>r['단어']&&r['뜻']).length};
}
function fillBadges(){
  document.querySelectorAll('.badges[data-sid]').forEach(async el=>{
    const m=await schoolMeta(el.dataset.sid);
    const ks=sch(el.dataset.sid)?.key_src;const kc=ks&&{'학교 정답':'k1','학교 정답 + AI 풀이':'k2','AI 풀이':'k3'}[ks.label];
    el.innerHTML=(m.analysis?'<span class="bdg b1">기출 분석</span>':'')+(m.nq?`<span class="bdg b2">예상문제 ${m.nsets}세트 · ${m.nq}문항</span>`:'')+(m.nw?`<span class="bdg b4">예상단어 1세트 · ${m.nw}문항</span>`:'');
  });
}
/* ---------- 목록류 ---------- */
function viewSchools(){
  const list=S.schools.slice().sort((a,b)=>(a.deadline||'9').localeCompare(b.deadline||'9'));
  const ap=list.filter(s=>applied(s.id));
  const paidSum=ap.filter(s=>paid(s.id)).reduce((t,s)=>t+(num(appOf(s.id)['전형료'])||0),0);
  const allSum=list.filter(s=>!skipped(s.id)).reduce((t,s)=>t+(num(appOf(s.id)['전형료'])||0),0);
  const remain=list.filter(s=>!paid(s.id)&&!skipped(s.id)).reduce((t,s)=>t+(num(appOf(s.id)['전형료'])||0),0);
  return `<a class="back" href="#home">← 홈</a><h2>학교 리스트 · 신청현황</h2>
  <div class="tiles"><div class="tile"><b>${ap.length}</b><span>지원한 학교</span></div><div class="tile"><b>${won(paidSum)}</b><span>결제 완료</span></div><div class="tile"><b>${won(remain)}</b><span>미결제 (금액 확인된 학교)</span></div><div class="tile"><b>${won(allSum)}</b><span>전체 전형료</span></div></div>
  <div class="row" style="margin-bottom:10px"><button class="chip bigchip" id="onlyApplied" aria-pressed="false">✅ 지원한 학교만 보기 <b>${ap.length}</b></button><span class="muted schhelp">지원 여부(Y 지원 · N 미정 · X 지원 안 함)·지원학과·결제는 <code>data/application.csv</code>에서 수정</span></div>
  <div class="row" id="schSort" style="margin-bottom:10px;gap:6px;flex-wrap:wrap;align-items:center" role="group" aria-label="정렬"><span class="muted">정렬</span><button class="chip" data-k="d" aria-pressed="true">원서 마감순</button><button class="chip" data-k="e" aria-pressed="false">필기고사 일자순</button><button class="chip" data-k="f" aria-pressed="false">합격자 발표 일자순</button></div>
  <div class="tbl"><table id="schTbl" class="nw"><thead><tr><th>학교</th><th>지원</th><th>지원학과</th><th>결제</th><th class="n">전형료</th><th>원서 마감</th><th>필기고사</th><th>합격자 발표</th></tr></thead><tbody>
  ${list.map(s=>{const a=appOf(s.id);return `<tr data-ap="${applied(s.id)?1:skipped(s.id)?'x':0}" data-d="${s.deadline||'9'}" data-e="${s.exam_date||'9'}" data-f="${finalKey(s.final)}"${past(s.id)?' data-past="1"':''}><td><a href="#school-${s.id}"><b>${esc(s.name)}</b></a></td><td>${applied(s.id)?'<span class="pill ok">지원</span>':skipped(s.id)?'<span class="pill">지원 안 함</span>':'<span class="pill">미지원</span>'}</td><td data-l="지원학과">${esc(a['지원학과']||'')}</td><td>${paid(s.id)?'<span class="pill ok">결제 완료</span>':skipped(s.id)?'':'<span class="pill warn">미결제</span>'}</td><td class="n" data-l="전형료">${won(num(a['전형료']))}</td><td data-l="원서 마감">${(()=>{const [a,...r]=(s.open||'').split('~').pop().trim().split('\n');return esc(a)+' '+ddayPill(s.deadline)+(r.length?`<span class="sub">${esc(r.join(' '))}</span>`:'')})()}</td><td data-l="필기고사">${esc((s.exam||'').split('\n')[0])} ${ddayPill(s.exam_date)}${clashPill(s.id)}</td><td data-l="합격자 발표">${esc((s.final||'').split('\n')[0])}</td></tr>`}).join('')}
  </tbody></table></div>`;
}
function finalKey(t){const m=/(\d{4})\.(\d{1,2})\.(\d{1,2})/.exec(t||'');if(!m)return '9';const h=/(\d{1,2}):(\d{2})/.exec(t)||[0,'23','59'];return m[1]+'-'+m[2].padStart(2,'0')+'-'+m[3].padStart(2,'0')+' '+h[1].padStart(2,'0')+':'+h[2]}
function bindSchools(){
  const b=$('#onlyApplied');if(!b)return;
  const sb=$('#schSort'),tb=document.querySelector('#schTbl tbody');
  const sortBy=k=>{sb.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c.dataset.k===k));
    [...tb.rows].sort((x,y)=>x.dataset[k].localeCompare(y.dataset[k])||x.dataset.e.localeCompare(y.dataset.e)).forEach(r=>tb.appendChild(r));
    try{localStorage.setItem('schSort',k)}catch(e){}};
  sb.onclick=e=>{const c=e.target.closest('.chip');if(c)sortBy(c.dataset.k)};
  let k0='d';try{k0=localStorage.getItem('schSort')||'d'}catch(e){}
  if(k0!=='d'&&'ef'.includes(k0))sortBy(k0);
  b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);b.firstChild.textContent=on?'↩ 전체 학교 보기 ':'✅ 지원한 학교만 보기 ';
    document.querySelectorAll('#schTbl tbody tr').forEach(r=>r.style.display=on&&r.dataset.ap!=='1'?'none':'')};
}
function viewSchedule(){
  const list=S.schools.slice().sort((a,b)=>a.exam_date.localeCompare(b.exam_date));
  return `<a class="back" href="#home">← 홈</a><h2>시험·발표 일정</h2><p class="muted">필기고사 날짜순. 학교 사정에 따라 바뀔 수 있으니 입학처 공지를 확인하세요. 초록 배경은 원서를 접수한 학교, 회색은 지원하지 않는 학교입니다. <span class="pill clash">⚠ 같은 날</span> 표시는 필기고사 날짜가 겹치는 학교입니다.</p>
  <div class="tbl"><table class="nw" id="schdTbl"><thead><tr><th>필기고사</th><th>학교</th><th>D-day</th><th>원서 접수마감</th><th>고사장 확인</th><th>서류제출</th><th>1단계 발표</th><th>합격자 발표</th><th>추가합격 통보</th></tr></thead><tbody>
  ${list.map(s=>`<tr data-ap="${applied(s.id)?1:skipped(s.id)?'x':0}" data-d="${s.deadline||'9'}" data-e="${s.exam_date||'9'}" data-f="${finalKey(s.final)}"${past(s.id)?' data-past="1"':''}><td>${cell(s.exam)}${clash(s.id).length?`<span class="sub">${clashPill(s.id)}</span>`:''}</td><td><a href="#school-${s.id}"><b>${esc(s.name)}</b></a>${applied(s.id)?' <span class="pill ok">접수</span>':''}</td><td>${ddayPill(s.exam_date)}</td><td>${(()=>{const [x,...r]=(s.open||'').split('~').pop().trim().split('\n');const d=dday(s.deadline);return (x?esc(x):'(안내문에 없음)')+(s.deadline?' '+(d<0?'<span class="pill">마감</span>':ddayPill(s.deadline)):'')+(r.length?`<span class="sub">${esc(r.join(' '))}</span>`:'')})()}</td><td>${cell(s.venue)}</td><td>${cell(s.docs)}</td><td>${cell(s.stage1)}</td><td>${cell(s.final)}</td><td>${cell(s.add||'-')}</td></tr>`).join('')}
  </tbody></table></div>`;
}
function viewHeadcount(){
  return `<a class="back" href="#home">← 홈</a><h2>학교별 모집인원 (일반편입)</h2><p class="muted">숫자는 일반편입 정원 내 인원. 원본은 <code>data/schools.json</code>의 hc 항목.</p>
  <div class="tbl"><table id="hcTbl"><thead><tr><th>학교</th><th class="n">경영</th><th class="n">경제</th><th>종교</th><th>경영 유사학과</th><th>비고</th></tr></thead><tbody>
  ${S.schools.map(s=>`<tr><td><a href="#school-${s.id}"><b>${esc(s.name)}</b></a></td><td class="n">${esc(s.hc.biz)}</td><td class="n">${esc(s.hc.econ)}</td><td>${esc(s.hc.rel)}</td><td>${esc(s.hc.similar)}</td><td>${esc(s.hc.note)}</td></tr>`).join('')}
  </tbody></table></div>`;
}
function rateCell(rows,dept,y){
  const r=rows.find(x=>x['학과']===dept&&String(x['학년도'])===String(y));
  if(!r)return {t:'-',v:null};
  const q=num(r['모집인원']),a=num(r['지원자']);
  if(q&&a!=null)return {t:`<b>${(a/q).toFixed(1)} : 1</b><br><span class="muted">${a}명/${q}명</span>`,v:a/q};
  return {t:q?`<span class="muted">모집 ${q}명<br>지원자 미입력</span>`:'-',v:null};
}
function compTable(rows,withSchool){
  const keys=[...new Set(rows.map(r=>r['학교ID']+'|'+r['학과']))];
  if(!keys.length)return '<div class="empty">경쟁률 자료가 없습니다. <code>data/competition.csv</code>에 행을 추가하세요.</div>';
  return `<div class="tbl"><table><thead><tr>${withSchool?'<th>학교</th>':''}<th>학과</th>${YEARS_COMP.map(y=>`<th>${y}학년도</th>`).join('')}<th>추세</th></tr></thead><tbody>
  ${keys.map(k=>{const [id,dept]=k.split('|');const rs=rows.filter(r=>r['학교ID']===id);const cells=YEARS_COMP.map(y=>rateCell(rs,dept,y));
    const vals=cells.map(c=>c.v).filter(v=>v!=null);let tr='-';
    if(vals.length>=2){const d=vals[vals.length-1]-vals[0];tr=d>0.05?'<span class="pill hot">▲ 상승</span>':(d<-0.05?'<span class="pill ok">▼ 하락</span>':'<span class="pill">보합</span>')}
    return `<tr>${withSchool?`<td><a href="#school-${id}"><b>${esc(sch(id)?.name||id)}</b></a></td>`:''}<td>${esc(dept)}</td>${cells.map(c=>`<td>${c.t}</td>`).join('')}<td>${tr}</td></tr>`}).join('')}
  </tbody></table></div>`;
}
function viewCompetition(){
  return `<a class="back" href="#home">← 홈</a><h2>경쟁률 3개년 비교</h2>
  <p class="muted">학교 입학처의 경쟁률 공고 또는 대학어디가·입시 사이트에서 확인한 값을 <code>data/competition.csv</code>에 넣으면 자동 계산됩니다 (경쟁률 = 지원자 ÷ 모집인원). 2027학년도 지원자 수는 원서접수 마감 후 공개됩니다.</p>
  ${compTable(S.comp,true)}`;
}

/* ---------- 공통 ---------- */
function viewVocab(){
  const rows=S.common.vocab||[];
  return `<a class="back" href="#home">← 홈</a><h2>필수 어휘 · 동의어 (공통)</h2><p class="muted">편입 영어에서 널리 쓰이는 어휘의 일반 목록입니다. 학교별 출제 기록으로 검증한 것이 아니므로, 학교별 기출 분석은 각 학교 페이지에서 확인하세요. 파일: <code>common/vocab-core.csv</code></p>
  <div class="tbl"><table><thead><tr><th>어휘</th><th>동의어</th><th>비고</th></tr></thead><tbody>${rows.map(r=>`<tr><td><b>${esc(r['어휘'])}</b></td><td>${esc(r['동의어'])}</td><td>${esc(r['비고'])}</td></tr>`).join('')}</tbody></table></div>`;
}
const viewMd=(title,key)=>`<a class="back" href="#home">← 홈</a><h2>${title}</h2><div class="md">${md(S.common[key])}</div>`;

/* ---------- 학교 상세 ---------- */
async function loadSchool(id){
  if(S.cache[id])return S.cache[id];
  const b=`schools/${id}/`;
  const [v,g,r,p,o,t,q,vm,gm,rm,gl,qa,nm,ip,bl,bx,dt,wk,dg,pj]=await Promise.all(['vocab.csv','grammar.csv','reading.csv','predicted.csv','overview.md','tips.md','practice.json','vocab.md','grammar.md','reading.md','glossary.csv','qna.md','numbers.md','interp.md','blank.md','blankex.md','detail.md','walk.md','dlg.md','papers.json'].map(f=>tryTxt(b+f)));
  let prac=[];try{prac=JSON.parse(q||'[]')}catch(e){console.warn('practice.json 오류',e)}
  return S.cache[id]={vocab:parseCSV(v),grammar:parseCSV(g),reading:parseCSV(r),pred:parseCSV(p),overview:o,tips:t,practice:prac,vocabMd:vm,grammarMd:gm,readingMd:rm,gloss:parseCSV(gl),qna:qa,numbers:nm||'',interp:ip||'',blank:bl||'',blankex:bx||'',rdetail:dt||'',rwalk:wk||'',dlg:dg||'',paper:pj||''};
}
function tabVocab(id,d){
  const words=new Map(),groups=new Map();
  const add=(w,y,role)=>{w=w.trim().toLowerCase();if(!w)return;if(!words.has(w))words.set(w,{years:new Set(),n:0,roles:new Set()});const e=words.get(w);e.years.add(y);e.n++;e.roles.add(role)};
  for(const r of d.vocab){const y=r['학년도'];
    add(r['출제단어']||'',y,'밑줄');add(r['정답']||'',y,'정답');(r['선지단어들']||'').split(/[\/,]/).forEach(w=>add(w,y,'선지'));
    const g=(r['동의어그룹']||'').trim();if(g){if(!groups.has(g))groups.set(g,{years:new Set(),n:0,w:new Set()});const e=groups.get(g);e.years.add(y);e.n++;[r['출제단어'],r['정답']].forEach(w=>w&&e.w.add(w.trim()))}}
  const rep=[...words].filter(([,e])=>e.years.size>=2).sort((a,b)=>b[1].years.size-a[1].years.size||b[1].n-a[1].n);
  const order={'상':0,'중':1,'하':2};
  const pred=d.pred.slice().sort((a,b)=>(order[a['우선순위']]??9)-(order[b['우선순위']]??9));
  let h=d.vocabMd?`<div class="md wide">${md(d.vocabMd)}</div>`:'';
  if(d.vocab.length||!d.vocabMd){h+=`<h3>다른 연도에 다시 나온 단어 (직접 입력한 기출 집계)</h3>`;
  h+=!d.vocab.length?`<div class="empty">기출 어휘 기록이 없습니다. <code>schools/${id}/vocab.csv</code>에 문제별로 한 줄씩 추가하면 재출연 단어와 동의어 그룹이 자동으로 집계됩니다.</div>`
   :(rep.length?`<div class="tbl"><table><thead><tr><th>단어</th><th>출제 연도</th><th class="n">횟수</th><th>역할</th></tr></thead><tbody>${rep.map(([w,e])=>`<tr><td><b>${esc(w)}</b></td><td>${esc([...e.years].sort().join(', '))}</td><td class="n">${e.n}</td><td>${esc([...e.roles].join('·'))}</td></tr>`).join('')}</tbody></table></div>`:'<div class="empty">2개 연도 이상에 나온 단어가 아직 없습니다.</div>');
  h+=`<h3>동의어 그룹별 출제</h3>`;
  h+=groups.size?`<div class="tbl"><table><thead><tr><th>그룹</th><th>단어</th><th>출제 연도</th><th class="n">횟수</th></tr></thead><tbody>${[...groups].sort((a,b)=>b[1].years.size-a[1].years.size).map(([g,e])=>`<tr><td><b>${esc(g)}</b> ${e.years.size>=2?'<span class="pill hot">재출연</span>':''}</td><td>${esc([...e.w].join(', '))}</td><td>${esc([...e.years].sort().join(', '))}</td><td class="n">${e.n}</td></tr>`).join('')}</tbody></table></div>`:'<div class="empty">동의어그룹 칸을 채우면 여기 집계됩니다 (예: 같은 뜻의 단어에 같은 그룹명 입력).</div>';
  }
  h+=`<h3>2027 예상 단어</h3>`;
  h+=pred.length?`<div class="tbl"><table><thead><tr><th>단어</th><th>뜻·동의어</th><th>예상 근거</th><th>우선순위</th></tr></thead><tbody>${pred.map(r=>`<tr><td><b>${esc(r['단어'])}</b></td><td>${esc(r['뜻']||r['동의어'])}</td><td>${esc(r['예상근거'])}</td><td>${esc(r['우선순위'])}</td></tr>`).join('')}</tbody></table></div>`:`<div class="empty"><code>schools/${id}/predicted.csv</code>에 예상 단어를 추가하세요 (재출연 단어, 동의어 그룹을 근거로).</div>`;
  if(d.gloss.length)h+=`<h3>단어 뜻풀이 (${d.gloss.length}개)</h3><div class="tbl"><table class="nw"><thead><tr><th>단어</th><th>뜻</th></tr></thead><tbody>${d.gloss.map(r=>`<tr><td><b>${esc(r['단어'])}</b></td><td>${esc(r['뜻'])}</td></tr>`).join('')}</tbody></table></div><p class="muted">이 단어들은 '연습문제' 탭에서 뜻 고르기 문제로 풀 수 있습니다.</p>`;
  return h;
}
function tabGrammar(id,d){
  if(d.grammarMd&&!d.grammar.length)return `<div class="md wide">${md(d.grammarMd)}</div>`;
  if(!d.grammar.length)return `<div class="empty">문법 기출 기록이 없습니다. <code>schools/${id}/grammar.csv</code>에 문항별로 학년도·파트·문항수를 추가하면 5개년 분포표가 만들어집니다.</div>`;
  const ys=[...new Set(d.grammar.map(r=>r['학년도']))].sort();
  const parts=[...new Set([...GRAMMAR_PARTS,...d.grammar.map(r=>r['파트'])])];
  const body=parts.map(p=>{const rs=d.grammar.filter(r=>r['파트']===p);const cnt=ys.map(y=>rs.filter(r=>r['학년도']===y).reduce((t,r)=>t+(num(r['문항수'])||0),0));
    const yrs=cnt.filter(c=>c>0).length;const tot=cnt.reduce((a,b)=>a+b,0);
    const memo=[...new Set(rs.map(r=>r['필수암기']).filter(Boolean))].join(' / ');
    return {p,cnt,yrs,tot,memo}}).filter(x=>x.tot>0).sort((a,b)=>b.yrs-a.yrs||b.tot-a.tot);
  return (d.grammarMd?`<div class="md wide">${md(d.grammarMd)}</div><h3>직접 입력한 기출 집계</h3>`:'')+`<div class="tbl"><table><thead><tr><th>파트</th>${ys.map(y=>`<th class="n">${esc(y)}</th>`).join('')}<th class="n">합계</th><th class="n">출제 연도 수</th><th>필수 암기</th></tr></thead><tbody>
  ${body.map(x=>`<tr><td><b>${esc(x.p)}</b> ${x.yrs>=3?'<span class="pill hot">반복</span>':''}</td>${x.cnt.map(c=>`<td class="heat${c?' on':''}">${c||''}</td>`).join('')}<td class="n">${x.tot}</td><td class="n">${x.yrs}/${ys.length}</td><td>${esc(x.memo)}</td></tr>`).join('')}</tbody></table></div><p class="muted">3개 연도 이상 출제된 파트에 '반복' 표시가 붙습니다.</p>`;
}
function tally(rows,key,filter){
  const m=new Map();rows.filter(filter||(()=>true)).forEach(r=>{const k=r[key]||'(미입력)';m.set(k,(m.get(k)||0)+1)});
  return [...m].sort((a,b)=>b[1]-a[1]);
}
function tallyTbl(title,t){
  if(!t.length)return `<h3>${title}</h3><div class="empty">해당 기록이 없습니다.</div>`;
  const tot=t.reduce((a,b)=>a+b[1],0);
  return `<h3>${title}</h3><div class="tbl"><table><tbody>${t.map(([k,n])=>`<tr><td style="width:34%">${esc(k)}</td><td style="width:14%" class="n">${n}건 (${Math.round(n/tot*100)}%)</td><td><div class="bar"><i style="width:${n/tot*100}%"></i></div></td></tr>`).join('')}</tbody></table></div>`;
}
function tabReading(id,d){
  if(d.readingMd&&!d.reading.length)return `<div class="md wide">${md(d.readingMd)}</div>`;
  if(!d.reading.length)return `<div class="empty">독해 기출 기록이 없습니다. <code>schools/${id}/reading.csv</code>에 문제별로 한 줄씩 추가하면 유형 비율, 근거 위치, 선지 순서가 집계됩니다.</div>`;
  const isMain=r=>/제목|요지|주제|목적/.test(r['문제유형']||'');const isTF=r=>/일치|불일치|True|NOT/i.test(r['문제유형']||'');
  return (d.readingMd?`<div class="md wide">${md(d.readingMd)}</div><h3>직접 입력한 기출 집계</h3>`:'')+tallyTbl('문제 유형 비율',tally(d.reading,'문제유형'))+tallyTbl('지문 장르',tally(d.reading,'장르'))
   +tallyTbl('제목·요지·목적 근거 위치',tally(d.reading,'근거위치',isMain))
   +tallyTbl('일치·불일치 선지 순서 (선지 1→4가 지문 순서와 같은지)',tally(d.reading,'선지순서',isTF));
}
function tabOverview(s,d){
  const kv=[['원서접수',s.open],['서류제출',s.docs],['고사장 확인',s.venue],['필기고사',s.exam],['1단계 발표',s.stage1],['합격자 발표',s.final],['추가합격 통보',s.add||'-'],...(s.last?[['전년도 입시결과',s.last]]:[]),['전형료',won(s.fee)+(s.fee_note?'\n'+s.fee_note:'')],['모집(경영)',s.hc.biz],['모집(경제)',s.hc.econ],['모집(종교)',s.hc.rel],['유사학과',s.hc.similar],['인원 비고',s.hc.note]];
  const a=appOf(s.id);
  return `<dl class="kv">${kv.map(([k,v])=>`<dt>${k}</dt><dd>${esc(v)}</dd>`).join('')}<dt>내 지원</dt><dd>${applied(s.id)?'지원 · '+esc(a['지원학과']||'')+' · 결제 '+esc(a['결제']):skipped(s.id)?'지원 안 함':'미지원'}</dd></dl>
  <h3>경쟁률</h3>${compTable(S.comp.filter(r=>r['학교ID']===s.id),false)}
  <h3>시험 개요</h3><div class="md wide">${md(d.overview)}</div>`;
}
function tabTips(d){return `<div class="md wide">${md(d.tips)}</div>`}
const TABS=[['overview','개요'],['paper','기출 시험지'],['vocab','① 어휘·동의어'],['dlg','1~20번 풀이 (해석)'],['blank','문장 빈칸'],['blankex','문장 빈칸 예시'],['grammar','② 문법'],['reading','③ 독해'],['rdetail','독해 세부 문제'],['rwalk','독해 문항별 풀이'],['tips','풀이 팁 (전체)'],['interp','해석 연습'],['numbers','정답 번호 정리'],['qna','Q&A'],['quiz','연습문제 (예상문제)'],['wordtest','연습문제 (2027 예상 단어시험)']];
async function viewSchool(id){
  const s=sch(id);if(!s)return '<p>없는 학교입니다.</p>';
  const d=await loadSchool(id);
  return `<a class="back" href="#home">← 홈</a><div class="row"><h2 style="margin:0">${esc(s.name)}</h2>${applied(id)?'<span class="pill ok">지원</span>':skipped(id)?'<span class="pill">지원 안 함</span>':''}${ddayPill(s.exam_date)}${clashPill(id)}</div>
  <div class="tabs" role="tablist">${TABS.filter(([k])=>!['numbers','interp','blank','blankex','rdetail','rwalk','dlg','paper'].includes(k)||d[k].trim()).map(([k,l],i)=>`<button class="tab${['vocab','grammar','reading'].includes(k)?' part':''}" role="tab" data-t="${k}" aria-selected="${i===0}">${l}</button>`).join('')}</div><div id="tabBody"></div>`;
}
function srcBox(s,d){
  const k=s.key_src;if(!k)return '';
  const cls={'학교 정답':'ok','학교 정답 + AI 풀이':'mix','AI 풀이':'ai'}[k.label]||'unk';
  return `<div class="srcbox noprint"><div><b>기출 정답</b><span class="srcp ${cls}">${esc(k.label)}</span>${esc(k.note)}</div></div>`;
}
function bindSchool(id){
  const s=sch(id),d=S.cache[id];const body=$('#tabBody');if(!body)return;
  const show=k=>{document.querySelectorAll('.tab').forEach(t=>t.setAttribute('aria-selected',t.dataset.t===k));
    body.innerHTML={paper:()=>'<div id="paperBox"></div>',overview:()=>srcBox(s,d)+tabOverview(s,d),vocab:()=>tabVocab(id,d),grammar:()=>tabGrammar(id,d),reading:()=>tabReading(id,d),tips:()=>tabTips(d),numbers:()=>`<div class="md wide">${md(d.numbers)}</div>`,interp:()=>`<div class="md wide interp">${md(d.interp)}</div>`,blank:()=>`<div class="md wide">${md(d.blank)}</div>`,blankex:()=>`<div class="md wide">${md(d.blankex)}</div>`,rdetail:()=>`<div class="md wide">${md(d.rdetail)}</div>`,rwalk:()=>`<div class="md wide">${md(d.rwalk)}</div>`,dlg:()=>`<div class="md wide interp">${md(d.dlg)}</div>`,qna:()=>d.qna.trim()?`<div class="md wide">${md(d.qna)}</div>`:`<div class="empty">아직 Q&A가 없습니다. <code>schools/${id}/qna.md</code> 파일을 만들고 <code>## Q. 질문</code> 제목 아래에 답을 적으면 여기에 나옵니다.</div>`,quiz:()=>'<div id="quizBox"></div>',wordtest:()=>'<div id="wtBox"></div>'}[k]();
    if(k==='paper')paperMount($('#paperBox'),id,d.paper);
    if(k==='wordtest')loadWT().then(()=>wtMount($('#wtBox'),id));
    if(k==='quiz')runQuiz($('#quizBox'),[...d.practice,...glossQuiz(id,d.gloss),...(S.common.practice||[])]);};
  document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>show(t.dataset.t));show('overview');
}

/* ---------- 기출 시험지 ---------- */
function paperMount(box,id,raw){
  let list=[];try{list=JSON.parse(raw)}catch(e){}
  if(!box||!list.length){if(box)box.innerHTML='<p class="muted">시험지가 없습니다.</p>';return}
  const LS='tp_v1';const load=()=>{try{return JSON.parse(localStorage.getItem(LS)||'{}')}catch(e){return {}}};
  const save=o=>{try{localStorage.setItem(LS,JSON.stringify(o))}catch(e){}};
  let cur=0,graded=false,t0=null,timer=null,elapsed=0;const C='①②③④⑤';const anno={};
  const pageHtml=(p,base,pg,an,ans)=>{
    const src=base+'p'+String(pg).padStart(2,'0')+'.jpg',alt=esc(p.label)+' '+pg+'쪽';
    const qs=an?Object.entries(an.q).filter(([n,q])=>q.p===pg).sort((a,b)=>a[1].y-b[1].y):[];
    if(!an||(!qs.length&&!an.m.some(m=>m.p===pg)))return `<img loading="lazy" src="${src}" alt="${alt}">`;
    const cols=an.cols||1;let h='<div class="ppage"><div class="pcols">';
    for(let c=0;c<cols;c++){const x0=c/cols,x1=(c+1)/cols,qc=qs.filter(x=>(x[1].c||0)===c),cuts=[0,...qc.map(x=>x[1].y),1];h+='<div class="pcol">';
      for(let j=0;j<cuts.length-1;j++){const y0=cuts[j],y1=cuts[j+1],d=y1-y0;
        if(j>0){const [n,q]=qc[j-1],mine=String(ans[n]||''),ok=mine===String(q.a);
          h+=`<div class="pnote ${ok?'ok':'no'}"><div class="pnh"><b>${n}번</b> ${esc(q.t)} · 정답 ${C[q.a-1]} · ${mine?('내 답 '+C[mine-1]+(ok?' (맞음)':' (틀림)')):'안 풂'}</div>${q.ask?`<div class="pna">문제가 묻는 것: ${esc(q.ask)}</div>`:''}<div class="pnl">근거 위치: ${esc(q.loc)}</div><div class="pnt">${esc(q.note)}</div>${(q.more||[]).map(l=>{const i=l.indexOf(': ');return `<div class="pnm">${i>0&&i<12?`<b>${esc(l.slice(0,i))}</b> ${esc(l.slice(i+2))}`:esc(l)}</div>`}).join('')}</div>`}
        h+=`<div class="pslice" style="aspect-ratio:1/${(d*an.ar*cols).toFixed(4)}"><img loading="lazy" src="${src}" alt="${alt}" style="width:${cols*100}%;transform:translate(-${(x0*100).toFixed(3)}%,-${(y0*100).toFixed(3)}%)">${an.m.filter(m=>m.p===pg&&m.y+m.h/2>=y0&&m.y+m.h/2<y1&&m.x+m.w/2>=x0&&m.x+m.w/2<x1).map(m=>`<span class="pmk ${m.k}" style="left:${((m.x-x0)*cols*100).toFixed(2)}%;top:${((m.y-y0)/d*100).toFixed(2)}%;width:${(m.w*cols*100).toFixed(2)}%;height:${(m.h/d*100).toFixed(2)}%"></span>`).join('')}</div>`}
      h+='</div>'}
    return h+'</div></div>'};
  const fmt=x=>Math.floor(x/60)+'분 '+String(x%60).padStart(2,'0')+'초';
  const draw=()=>{
    const p=list[cur],key=id+'/'+p.id,st=load(),ans=st[key]||{};const n=p.key.length;
    const base='schools/'+id+'/papers/'+p.id+'/';
    if(!(key in anno)){anno[key]=null;fetch(base+'anno.json').then(r=>r.ok?r.json():null).then(j=>{anno[key]=j;if(j&&graded&&list[cur]===p)draw()}).catch(()=>{})}
    const an=anno[key];
    let score=0,right=0,wrong=[],miss=0;
    if(graded)for(let i=0;i<n;i++){if(String(ans[i+1]||'')===p.key[i]){right++;score+=(p.pts?p.pts[i]:0)}else{wrong.push(i+1);if(ans[i+1]&&p.neg&&p.pts){score-=p.pts[i]*p.neg;miss++}}}
    box.innerHTML=`<div class="row noprint">${list.map((x,i)=>`<button class="chip" aria-pressed="${i===cur}" data-p="${i}">${esc(x.label)}</button>`).join('')}</div>
    <p class="muted noprint">${p.note?esc(p.note):'학교가 공개한 시험지를 쪽 그대로 넣었습니다. 오른쪽(휴대폰은 아래) 답안지에 답을 누르고 채점하면 학교 정답표로 채점합니다. 고른 답은 이 기기에 저장됩니다.'}</p>
    ${graded&&an?'<p class="plegend noprint"><span class="pk s">파란 밑줄</span> 읽다가 표시할 신호 · <span class="pk e">주황 표시</span> 정답 근거 · 독해 문제 위의 상자에 근거 위치와 이유가 나옵니다</p>':(graded&&an===null&&anno[key]!==undefined?'':'')}
    <div class="paper"><div class="ppages">${Array.from({length:p.pages},(_,i)=>pageHtml(p,base,i+1,graded?an:null,ans)).join('')}</div>
    <div class="psheet noprint"><div class="psh"><b>${esc(p.label)} 답안지</b><span class="qtimer" id="ptm">${t0?'⏱ '+fmt(elapsed):''}</span></div>
      <div class="row"><button class="chip" id="pstart">${t0?'시간 다시 재기':'시간 재기 시작'}</button><button class="chip" id="pgrade">${graded?'채점 닫기':'채점하기'}</button><button class="chip" id="pclear">답 지우기</button></div>
      ${graded?`<div class="qsum fin"><b>${right} / ${n}문제</b>${p.pts?' · '+(Math.round(score*100)/100)+'점':''}${p.neg?'<br><span class="muted">오답 '+miss+'개 감점 반영 · 안 푼 문제는 0점</span>':''}${wrong.length?'<br>틀리거나 안 푼 번호: '+wrong.join(', '):''}</div>`:''}
      <div class="pgrid">${Array.from({length:n},(_,i)=>{const q=i+1,a=String(ans[q]||''),k=p.key[i];
        return `<div class="prow${graded?(a===k?' ok':' no'):''}"><span class="pn">${q}</span>${Array.from({length:p.nc||4},(_,i)=>i+1).map(c=>`<button data-q="${q}" data-c="${c}" class="pb${a===String(c)?' on':''}${graded&&k===String(c)?' key':''}">${C[c-1]}</button>`).join('')}</div>`}).join('')}</div></div></div>`;
    box.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>{cur=+b.dataset.p;graded=false;stop();t0=null;elapsed=0;draw()});
    box.querySelectorAll('.pb').forEach(b=>b.onclick=()=>{const st=load();const o=st[key]||{};const q=b.dataset.q;if(String(o[q])===b.dataset.c)delete o[q];else o[q]=+b.dataset.c;st[key]=o;save(st);
      if(graded){draw();return}
      b.parentElement.querySelectorAll('.pb').forEach(x=>x.classList.toggle('on',String(o[q]||'')===x.dataset.c))});
    $('#pgrade').onclick=()=>{graded=!graded;if(graded)stop();draw()};
    $('#pclear').onclick=()=>{const st=load();delete st[key];save(st);graded=false;draw()};
    $('#pstart').onclick=()=>{stop();t0=Date.now();elapsed=0;timer=setInterval(()=>{const e=$('#ptm');if(!e){stop();return}elapsed=Math.floor((Date.now()-t0)/1000);e.textContent='⏱ '+fmt(elapsed)},1000);draw()};
  };
  const stop=()=>{if(timer){clearInterval(timer);timer=null}};
  draw();
}

/* ---------- 연습문제 ---------- */
function mark(h,q){
  if(/\(D\)/.test(h)&&!/밑줄|어법|문맥/.test(q.type+q.question))return h;
  return h.replace(/\(([A-E])\) ?([A-Za-z][\w\-']*)/g,'($1) <u>$2</u>');
}
const QS={get(){try{return JSON.parse(localStorage.getItem('tq_v1')||'{}')}catch(e){return {}}},set(o){try{localStorage.setItem('tq_v1',JSON.stringify(o))}catch(e){}},
  has(k,id){return !!((this.get()[k]||{})[id])},put(k,id,on){const o=this.get();o[k]=o[k]||{};if(on)o[k][id]=1;else delete o[k][id];this.set(o)}};
const fmtT=x=>{x=Math.round(x);return x<60?x+'초':Math.floor(x/60)+'분 '+String(x%60).padStart(2,'0')+'초'};
function runQuiz(box,all){
  if(!all.length){box.innerHTML='<div class="empty">문제가 없습니다. <code>practice.json</code>에 문제를 추가하세요.</div>';return}
  const types=['전체',...new Set(all.map(q=>q.type))];const sets=[...new Set(all.map(q=>q.set).filter(Boolean))];
  let type='전체',set='전체',coll='all',collIds=null,i=0,items=all,t0=0,tick=0;const rec=new Map();
  const ids=new Set(all.map(q=>q.id));const cnt=k=>Object.keys(QS.get()[k]||{}).filter(x=>ids.has(x)).length;
  const label=q=>q.set?`${q.set} ${q.no}번`:q.question.slice(0,18);
  const summary=()=>{
    const got=items.filter(q=>rec.has(q.id)).map(q=>[q,rec.get(q.id)]);if(!got.length)return '';
    const tot=got.reduce((x,[,r])=>x+r.t,0),ok=got.filter(([,r])=>r.ok).length,fin=got.length===items.length;
    return `<div class="qsum${fin?' fin':''}"><div><b>${fin?`${items.length}문제 완료`:`${got.length} / ${items.length}문제 풂`}</b> · 맞힘 ${ok}개 · 걸린 시간 <b>${fmtT(tot)}</b> · 문제당 평균 <b>${fmtT(tot/got.length)}</b></div>
    <details${fin?' open':''}><summary>문제별 시간 보기</summary><div class="tbl"><table class="nw"><thead><tr><th>문제</th><th>유형</th><th>걸린 시간</th><th>결과</th></tr></thead><tbody>${got.map(([q,r])=>`<tr><td>${esc(label(q))}</td><td>${esc(q.type)}</td><td class="n">${fmtT(r.t)}</td><td>${r.ok?'맞음':'<b style="color:var(--accent)">틀림</b>'}</td></tr>`).join('')}</tbody></table></div>
    <button class="btn" id="qreset">시간 기록 지우고 처음부터</button></details></div>`};
  const draw=()=>{
    clearInterval(tick);
    items=all.filter(q=>(type==='전체'||q.type===type)&&(set==='전체'||q.set===set)&&(coll==='all'||collIds.has(q.id)));
    if(!items.length&&coll==='all'){set='전체';items=all.filter(q=>type==='전체'||q.type===type)}
    const filters=`<div class="filters"><div class="row"><span class="flabel">유형</span>${types.map(t=>`<button class="chip" aria-pressed="${t===type}" data-ty="${esc(t)}">${esc(t)}</button>`).join('')}</div>${sets.length?`<div class="row"><span class="flabel">예상문제</span>${['전체',...sets].map(t=>`<button class="chip set" aria-pressed="${t===set}" data-st="${esc(t)}">${esc(t)}</button>`).join('')}</div>`:''}
    <div class="row"><span class="flabel">모아 보기</span><button class="chip" aria-pressed="${coll==='all'}" data-cl="all">전체</button><button class="chip" aria-pressed="${coll==='wrong'}" data-cl="wrong">틀린 문제 ${cnt('wrong')}</button><button class="chip" aria-pressed="${coll==='star'}" data-cl="star">★ 별표 ${cnt('star')}</button></div></div>`;
    const bindF=()=>{box.querySelectorAll('[data-ty]').forEach(b=>b.onclick=()=>{type=b.dataset.ty;i=0;draw()});box.querySelectorAll('[data-st]').forEach(b=>b.onclick=()=>{set=b.dataset.st;i=0;draw()});
      box.querySelectorAll('[data-cl]').forEach(b=>b.onclick=()=>{coll=b.dataset.cl;collIds=coll==='all'?null:new Set(Object.keys(QS.get()[coll]||{}));i=0;draw()})};
    if(!items.length){box.innerHTML=filters+`<div class="empty">${coll==='wrong'?'이 조건에 틀린 문제가 없습니다. 문제를 풀다 틀리면 여기에 자동으로 모입니다.':'이 조건에 별표한 문제가 없습니다. 문제 위의 ☆ 별표를 누르면 여기에 모입니다.'}</div>`;bindF();return}
    if(i>=items.length)i=0;const q=items[i];const st=QS.has('star',q.id);
    box.innerHTML=filters+`
    <div class="q"><div class="row"><span class="pill">${esc(q.type)}</span>${q.set?`<span class="pill warn">${esc(q.set)} · ${q.no}번</span>`:''}<span class="muted">${i+1} / ${items.length}</span><span class="qtimer" id="qtm" title="이 문제에 쓴 시간">⏱ 0초</span><button class="chip qstar" id="qstar" aria-pressed="${st}">${st?'★ 별표됨':'☆ 별표'}</button></div>
    ${q.passage?`<div class="passage">${mark(esc(q.passage),q)}</div>`:''}<p class="qtext">${mark(esc(q.question),q).replace(/\*\*(.+?)\*\*/g,'<u>$1</u>')}</p>
    ${q.choices.map((c,k)=>`<button class="opt" data-k="${k}">${/^[①②③④⑤]/.test(c)?'':'①②③④⑤'[k]+' '}${esc(c)}</button>`).join('')}
    <div id="fb"></div><div class="row" style="margin-top:10px"><button class="btn" id="prev">이전</button><button class="btn primary" id="next">다음</button></div></div><div id="qsumBox">${summary()}</div>`;
    bindF();t0=Date.now();const tm=$('#qtm');
    tick=setInterval(()=>{if(!document.body.contains(tm)){clearInterval(tick);return}tm.textContent='⏱ '+fmtT((Date.now()-t0)/1000)},500);
    $('#qstar').onclick=e=>{const on=!QS.has('star',q.id);QS.put('star',q.id,on);e.currentTarget.setAttribute('aria-pressed',on);e.currentTarget.textContent=on?'★ 별표됨':'☆ 별표';const c=box.querySelector('[data-cl="star"]');if(c)c.textContent='★ 별표 '+cnt('star')};
    const bindSum=()=>{const r=$('#qreset');if(r)r.onclick=()=>{rec.clear();i=0;draw()}};bindSum();
    box.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{
      if(box.querySelector('.opt.right,.opt.wrong'))return;const k=+b.dataset.k,ok=k===q.answer;const sec=(Date.now()-t0)/1000;clearInterval(tick);tm.textContent='⏱ '+fmtT(sec);tm.classList.add('stop');
      b.classList.add(ok?'right':'wrong');if(!ok)box.querySelectorAll('.opt')[q.answer].classList.add('right');
      const was=QS.has('wrong',q.id);rec.set(q.id,{t:sec,ok});QS.put('wrong',q.id,!ok);const c=box.querySelector('[data-cl="wrong"]');if(c)c.textContent='틀린 문제 '+cnt('wrong');
      const note=ok?(was?' 틀린 문제 모음에서 뺐습니다.':''):' 틀린 문제 모음에 넣었습니다.';
      const d=q.detail||{};const rows=[['해석',d['해석']],['완성 문장',d['완성 문장']],['관계',d['관계']],['선지 뜻',d['선지']],['선지 대입',d['선지 대입']],['근거',d['근거']],['단서',d['단서 위치']],['규칙',d['규칙']],['왜 정답',d['왜 정답인가']],['왜 틀렸나',d['왜 틀렸나']],['나머지',d['나머지']],['함정',d['함정']],['기억할 것',d['기억할 것']]].filter(r=>r[1]);
      $('#fb').innerHTML=`<p><b>${ok?'정답입니다.':'오답입니다.'}</b> <span class="muted">걸린 시간 ${fmtT(sec)}.${note}</span> ${esc(q.explanation||'')}</p>`+(rows.length?`<dl class="expl">${rows.map(r=>`<dt class="k-${r[0]==='함정'?'함':r[0]==='기억할 것'?'기':r[0][0]}">${r[0]}</dt><dd>${esc(r[1])}</dd>`).join('')}</dl>`:'')+(q.passage_ko?`<details class="pko"><summary>지문 해석 보기 (번호는 문장 순서)</summary><div>${esc(q.passage_ko)}</div></details>`:'');
      $('#qsumBox').innerHTML=summary();bindSum()});
    $('#next').onclick=()=>{i=(i+1)%items.length;draw()};$('#prev').onclick=()=>{i=(i-1+items.length)%items.length;draw()};
  };draw();
}
function glossQuiz(id,gl){
  const sh=a=>a.map(x=>[Math.random(),x]).sort((p,q)=>p[0]-q[0]).map(x=>x[1]);
  if(gl.length<4)return[];
  return sh(gl).map((r,i)=>{const wrong=sh(gl.filter(x=>x['뜻']!==r['뜻'])).slice(0,3).map(x=>x['뜻']);const ch=sh([r['뜻'],...wrong]);
    return {id:id+'-g-'+r['단어'],type:'단어 뜻',question:r['단어']+' 의 뜻은?',choices:ch,answer:ch.indexOf(r['뜻']),explanation:r['단어']+' = '+r['뜻']}});
}
function viewQuiz(){return `<a class="back" href="#home">← 홈</a><h2>연습문제</h2><p class="muted">공통 문제입니다. 학교별 문제는 각 학교 페이지의 '연습문제' 탭에서 풀 수 있고, <code>schools/학교ID/practice.json</code>에 추가합니다.</p><div id="quizBox"></div>`}

/* ---------- 라우터 ---------- */

/* 단어 시험지 */
const WT={on:new Set(['kyonggi','gachon','dankook']),dir:'en',seed:0,pri:'all',data:null};
async function loadWT(){
  if(WT.data)return;WT.data={};
  await Promise.all(S.schools.map(async s=>{const rows=parseCSV(await tryTxt(`schools/${s.id}/predicted.csv`)).filter(r=>r['단어']&&r['뜻']);if(rows.length)WT.data[s.id]=rows}));
}
function wtList(only){
  const seen=new Map();
  S.schools.forEach(s=>{if(!(only?s.id===only:WT.on.has(s.id))||!WT.data[s.id])return;WT.data[s.id].forEach(r=>{if(WT.pri!=='all'&&r['우선순위']!==WT.pri)return;const k=r['단어'].toLowerCase();if(seen.has(k))seen.get(k).sch.push(s.name);else seen.set(k,{w:r['단어'],m:r['뜻'],sch:[s.name]})})});
  let a=[...seen.values()];
  if(WT.seed){let x=WT.seed;const rnd=()=>(x=(x*1103515245+12345)%2147483648)/2147483648;for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}}
  return a;
}
function viewWordtest(only){
  const ids=S.schools.filter(s=>WT.data[s.id]);const a=wtList(only);const en=WT.dir==='en';
  const names=ids.filter(s=>only?s.id===only:WT.on.has(s.id)).map(s=>s.name).join(' · ');
  const basis=wtBasis(only);
  const sheet=(ans)=>`<div class="wt-sheet${ans?' wt-ans':''}"><div class="wt-head"><h3>2027 예상 단어 시험${ans?' · 정답':''}</h3><div class="wt-meta">${esc(names)} · ${a.length}문항 · ${en?'영어 → 뜻':'뜻 → 영어'}</div>${ans?'':'<div class="wt-name">이름 ____________　날짜 ____________　점수 ______ / '+a.length+'</div>'}</div><ol class="wt-list">${a.map(x=>`<li><span class="n">${a.indexOf(x)+1}.</span><span class="wq">${esc(en?x.w:x.m)}</span><span class="wa">${ans?esc(en?x.m:x.w):''}</span></li>`).join('')}</ol></div>`;
  if(only&&!WT.data[only])return `<div class="empty">아직 2027 예상 단어가 없습니다. <code>schools/${only}/predicted.csv</code>에 단어를 넣으면 시험지가 만들어집니다.</div>`;
  return `<div class="noprint">${only?`<p class="muted">이 학교 기출 분석의 "2027 예상 단어"로 만든 시험지입니다. 인쇄하면 시험지 뒤에 정답지가 따로 나옵니다. 여러 학교를 합친 시험지는 <a href="#wordtest">홈 › 2027 예상 단어 시험지</a>에서 만들 수 있습니다.</p>`:`<a class="back" href="#home">← 홈</a><h2>2027 예상 단어 시험지</h2><p class="muted">학교별 기출 분석의 "2027 예상 단어"로 만든 시험지입니다. 학교를 고르고 인쇄하면 시험지 뒤에 정답지가 따로 나옵니다. 여러 학교에 겹치는 단어는 한 번만 나옵니다.</p>`}
  <div class="filters"><div class="row"${only?' hidden':''}><span class="flabel">학교</span>${ids.map(s=>`<button class="chip" aria-pressed="${!!(WT.on.has(s.id))}" data-wt="s:${s.id}">${esc(s.name)} ${WT.data[s.id].length}</button>`).join('')}</div>
  <div class="row"><span class="flabel">방향</span><button class="chip" aria-pressed="${!!(en)}" data-wt="d:en">영어 → 뜻 쓰기</button><button class="chip" aria-pressed="${!en}" data-wt="d:ko">뜻 → 영어 쓰기</button></div>
  <div class="row"><span class="flabel">우선순위</span>${[['all','전체'],['상','상'],['중','중'],['하','하']].map(([k,t])=>`<button class="chip" aria-pressed="${!!(WT.pri===k)}" data-wt="p:${k}">${t} ${basis.cnt[k]}</button>`).join('')}</div>
  <div class="row"><span class="flabel">순서</span><button class="chip" aria-pressed="${!WT.seed}" data-wt="o:0">목록 순서</button><button class="chip" aria-pressed="${!!(WT.seed)}" data-wt="o:1">섞기 (누를 때마다 새로)</button><button class="chip bigchip" data-wt="print">🖨 인쇄 · PDF 저장</button><button class="chip" data-wt="ans">정답 보기·숨기기</button></div></div>${basis.html}</div>
  ${a.length?sheet(false)+sheet(true):'<div class="empty">'+(only?'이 조건에 맞는 단어가 없습니다.':'학교를 하나 이상 고르세요.')+'</div>'}`;
}
function wtBasis(only){
  const rows=[];const cnt={all:0,'상':0,'중':0,'하':0};
  S.schools.forEach(sc=>{if(!(only?sc.id===only:WT.on.has(sc.id))||!WT.data[sc.id])return;const g=new Map();
    WT.data[sc.id].forEach(r=>{const k=(r['우선순위']||'')+'|'+(r['예상근거']||'').replace(/\s*\(.*\)\s*$/,'');g.set(k,(g.get(k)||0)+1);cnt.all++;if(r['우선순위'] in cnt)cnt[r['우선순위']]++});
    [...g].sort((a,b)=>'상중하'.indexOf(a[0][0])-'상중하'.indexOf(b[0][0])).forEach(([k,n])=>{const [pr,why]=k.split('|');rows.push(`<tr><td>${esc(sc.name)}</td><td><b>${esc(pr)}</b></td><td>${esc(why)}</td><td class="n">${n}</td></tr>`)})});
  return {cnt,html:rows.length?`<details class="wt-basis" open><summary>단어를 고른 기준</summary><p>기출에 <b>선지로는 나왔지만 아직 정답이 된 적 없는 단어</b>가 중심입니다. 우선순위 '상'일수록 여러 해에 반복된 단어입니다. 단어별 출제 연도는 "① 어휘·동의어" 탭의 예상 단어 표에 있습니다.</p><div class="tbl"><table class="nw"><thead><tr><th>학교</th><th>우선순위</th><th>기준</th><th>단어 수</th></tr></thead><tbody>${rows.join('')}</tbody></table></div></details>`:''};
}
function wtMount(box,only){if(!box)return;box.innerHTML=viewWordtest(only);bindWordtest(box,only)}
function bindWordtest(box,only){
  box.querySelectorAll('[data-wt]').forEach(b=>b.onclick=()=>{
    const v=b.dataset.wt;
    if(v==='print'){window.print();return}
    if(v==='ans'){box.querySelector('.wt-ans')?.classList.toggle('show');return}
    const [k,x]=v.split(':');
    if(k==='s'){WT.on.has(x)?WT.on.delete(x):WT.on.add(x)}
    if(k==='d')WT.dir=x;if(k==='p')WT.pri=x;
    if(k==='o')WT.seed=x==='1'?Math.floor(Math.random()*1e9)+1:0;
    wtMount(box,only);
  });
}
async function route(){
  const h=(location.hash||'#home').slice(1);const app=$('#app');
  try{
    let html;
    if(h.startsWith('school-')){const id=h.slice(7);html=await viewSchool(id);app.innerHTML=html;bindSchool(id);window.scrollTo(0,0);return}
    if(h==='wordtest'){await loadWT();wtMount(app);window.scrollTo(0,0);return}
    html={home:viewHome,schools:viewSchools,schedule:viewSchedule,headcount:viewHeadcount,competition:viewCompetition,vocab:viewVocab,grammar:()=>viewMd('문법 체크리스트','grammar'),genres:()=>viewMd('독해 지문 장르 가이드','genres'),quiz:viewQuiz}[h];
    app.innerHTML=(html||viewHome)();
    if(!html||h==='home')fillBadges();
    if(h==='schools')bindSchools();
    if(h==='quiz')runQuiz($('#quizBox'),S.common.practice||[]);
    window.scrollTo(0,0);
  }catch(e){app.innerHTML=`<div class="empty">화면을 그리지 못했습니다: ${esc(e.message)}</div>`;console.error(e)}
}
async function init(){
  try{
    const [sj,ap,cp,v,pr,g,ge]=await Promise.all([txt('data/schools.json'),tryTxt('data/application.csv'),tryTxt('data/competition.csv'),tryTxt('common/vocab-core.csv'),tryTxt('common/practice.json'),tryTxt('common/grammar-checklist.md'),tryTxt('common/reading-genres.md')]);
    S.schools=JSON.parse(sj);parseCSV(ap).forEach(r=>S.app[r['학교ID']]=r);S.comp=parseCSV(cp);
    S.common={vocab:parseCSV(v),practice:JSON.parse(pr||'[]'),grammar:g,genres:ge};
  }catch(e){
    $('#app').innerHTML=`<div class="empty">자료를 읽지 못했습니다 (${esc(e.message)}). 파일을 직접 열지 말고 웹 주소(GitHub Pages)나 <code>python3 -m http.server</code>로 여세요.</div>`;return}
  window.addEventListener('hashchange',route);route();
}
init();
