t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


JS = r'''/* ----- 조문 OX 퀴즈 ----- */
let OXSUB = 'survey', OXN = 10;
const OXNUM = { '일': [3, 5, 7, 10, 14, 15, 20, 30, 60, 90], '개월': [1, 2, 3, 6, 9, 12], '년': [1, 2, 3, 5, 7, 10], '명': [3, 5, 7, 9, 10, 15, 20, 25], '센티미터': [5, 10, 15, 20, 25, 30, 50], '㎝': [5, 10, 15, 20, 25, 30, 50], '미터': [3, 5, 10, 20, 30, 50, 100], '밀리미터': [1, 2, 3, 5, 10], '㎜': [1, 2, 3, 5, 10], '제곱미터': [60, 100, 200, 330, 500, 600, 1000], '점': [2, 3, 4, 5, 6], '회': [1, 2, 3, 4, 5], '퍼센트': [5, 10, 20, 30, 50], '초': [5, 10, 20, 30, 40, 50], '분': [1, 3, 5, 10, 20, 30] };
const OXORG = [['지적소관청', '시ㆍ도지사', '국토교통부장관'], ['중앙지적위원회', '지방지적위원회', '축척변경위원회']];
const oxPick = a => a[Math.floor(Math.random() * a.length)];
const oxMix = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
/* 문장에서 틀리게 바꿀 수 있는 자리: { at, r(맞는 말), w(틀린 말) } */
function oxSpots(s, whole) {
  const out = []; let m;
  const num = /([0-9][0-9,]*)(제곱미터|센티미터|밀리미터|개월|퍼센트|미터|일|년|명|점|회|초|분|㎝|㎜)(?![의가-힣]*분의)/g;
  while ((m = num.exec(s))) {
    const v = +m[1].replace(/,/g, ''), u = m[2], pre = s.slice(Math.max(0, m.index - 4), m.index), post = s.slice(m.index + m[0].length, m.index + m[0].length + 2);
    if (/[0-9.천만억백]$|월 ?$|년 ?$|제$/.test(pre) || (u === '년' && v > 100) || (u === '일' && /^(부|자)/.test(post) && /월/.test(pre)) || (u === '분' && /^의/.test(post))) continue;
    const c = OXNUM[u].filter(x => x !== v && s.indexOf(x + u) < 0 && x <= v * 4 && x >= v / 4);
    if (c.length) out.push({ at: m.index, r: m[0], w: oxPick(c).toLocaleString('en-US') + u });
  }
  if (!whole) return out;
  if ((s.match(/지적소관청|도지사|장관|시장|군수|구청장|위원회/g) || []).length === 1) OXORG.forEach(g => g.forEach(o => {
    const i = s.indexOf(o); if (i < 0) return;
    const w = oxPick(g.filter(x => x !== o)), josa = s.charAt(i + o.length), bat = x => (x.charCodeAt(x.length - 1) - 44032) % 28 > 0;
    if (bat(o) !== bat(w) && /[은는이가을를과와]/.test(josa)) { const P2 = { '은': '는', '는': '은', '이': '가', '가': '이', '을': '를', '를': '을', '과': '와', '와': '과' }; out.push({ at: i, r: o + josa, w: w + P2[josa] }); }
    else out.push({ at: i, r: o, w });
  }));
  [[/수 있다\.$/, '있다.', '없다.', 2], [/수 없다\.$/, '없다.', '있다.', 2], [/하여야 한다\.$/, '하여야 한다.', '하지 않아도 된다.', 0], [/되어야 한다\.$/, '되어야 한다.', '되지 않아도 된다.', 0]].forEach(x => { if (x[0].test(s)) out.push({ at: s.length - x[1].length, r: x[1], w: x[2] }); });
  [['이상', '미만'], ['이하', '초과']].forEach(p => { const i = s.indexOf(p[0]); if (i > 0 && s.indexOf(p[0], i + 1) < 0 && /(미터|일|년|명|점|원|개월|㎝|㎜|퍼센트) ?$/.test(s.slice(0, i))) out.push({ at: i, r: p[0], w: p[1] }); });
  return out;
}
function oxSentences(aid) {
  const A = ARTS[aid], res = []; let lead = '';
  (A.a.lines || []).forEach(l => {
    const txt = String(l.text || '').trim();
    if (!txt || (l.imgs && l.imgs.length) || /삭제|<|별표|별지/.test(txt)) return;
    if (!l.lvl) {
      lead = txt;
      txt.split('다. ').map((x, i, a) => (i < a.length - 1 ? x + '다.' : x)).forEach(s => {
        if (s.length < 20 || s.length > 170 || !/다\.$/.test(s) || /다음|이 경우|다만|같다\.$/.test(s) || /^(그|이때|또한|이하)/.test(s) || s.split('(').length !== s.split(')').length) return;
        const sp = oxSpots(s, true); if (sp.length) res.push({ aid, s, sp, lead: '' });
      });
    } else if (txt.length >= 8 && txt.length <= 120 && !/다음|다만/.test(txt)) {
      const sp = oxSpots(txt, false); if (sp.length) res.push({ aid, s: txt, sp, lead: lead.length > 90 ? lead.slice(0, 90) + '…' : lead });
    }
  });
  return res;
}
function oxMake(sid, n) {
  const all = oxMix(subjArtIds(sid)), star = all.filter(id => examCount(id) > 0), rest = all.filter(id => !examCount(id)), out = [];
  const take = (ids, k) => { while (k > 0 && ids.length) { const c = oxSentences(ids.pop()); if (!c.length) continue; const q = oxPick(c), p = oxPick(q.sp); out.push({ aid: q.aid, lead: q.lead, pre: q.s.slice(0, p.at), r: p.r, w: p.w, post: q.s.slice(p.at + p.r.length), x: Math.random() < .5 }); k--; } };
  take(star, Math.round(n * .7)); take(rest, n - out.length); take(star, n - out.length);
  return oxMix(out);
}
const oxStore = () => S.ox || (S.ox = { wrong: {}, run: null });
const oxKey = q => q.aid + '|' + q.pre + q.r + q.post;
const oxWrong = sid => { const ids = new Set(subjArtIds(sid)); return Object.values(oxStore().wrong).filter(q => ids.has(q.aid) && ARTS[q.aid]); };
function oxStart(items) { if (!items.length) { toast('낼 수 있는 문제가 없어요'); return; } oxStore().run = { sid: OXSUB, items, i: 0, ans: [], done: false }; save(); if (location.hash === '#/ox/run') render(); else location.hash = '#/ox/run'; window.scrollTo(0, 0); }
function oxAnswer(v) {
  const o = oxStore(), run = o.run; if (!run || run.done || run.ans[run.i] != null) return;
  const q = run.items[run.i], ok = (v === 'x') === q.x; run.ans[run.i] = ok ? 1 : 0;
  if (ok) delete o.wrong[oxKey(q)]; else o.wrong[oxKey(q)] = q;
  save(); render();
}
function oxNext() { const run = oxStore().run; if (!run || run.ans[run.i] == null) return; if (run.i + 1 < run.items.length) run.i++; else run.done = true; save(); render(); window.scrollTo(0, 0); }
const oxText = (q, answered) => esc(q.pre) + (q.x ? (answered ? `<s class="oxw">${esc(q.w)}</s> <span class="oxar">→</span> <b class="oxr">${esc(q.r)}</b>` : esc(q.w)) : esc(q.r)) + esc(q.post);
function vOx(sub) {
  const o = oxStore(), run = o.run;
  if (sub === 'run' && run) {
    setTop({ back: '#/ox', title: '조문 OX 퀴즈', sub: (CB_SUBJ.find(x => x[0] === run.sid) || ['', ''])[1], noProg: true });
    if (run.done) {
      const bad = run.items.filter((q, i) => !run.ans[i]);
      return `<div class="wrap ox"><div class="card oxsum"><b>${run.items.length - bad.length}</b> / ${run.items.length} 맞음</div>
      ${bad.map(q => `<div class="card oxitem"><div class="small dim">${esc(lawShort(ARTS[q.aid].lid))} · ${esc(ARTS[q.aid].a.no)}</div>${q.lead ? `<div class="oxlead">${esc(q.lead)}</div>` : ''}<div class="oxs">${oxText(q, true)}</div></div>`).join('')}
      <div class="oxacts">${bad.length ? '<button class="btn" data-act="oxagain">틀린 것만 다시</button>' : ''}<button class="btn pri" data-act="go" data-to="#/ox">새로 풀기</button></div></div>`;
    }
    const q = run.items[run.i], A = ARTS[q.aid], done = run.ans[run.i] != null;
    return `<div class="wrap ox"><div class="small dim oxno">${run.i + 1} / ${run.items.length}</div>
    <div class="card oxq">${done ? `<div class="oxmark ${run.ans[run.i] ? 'ok' : 'no'}" aria-label="${run.ans[run.i] ? '맞음' : '틀림'}">${run.ans[run.i] ? '○' : '✕'}</div>` : ''}<div class="small dim">${esc(lawShort(A.lid))} · ${esc(A.a.title)}</div>${q.lead ? `<div class="oxlead">${esc(q.lead)}</div>` : ''}<div class="oxs">${oxText(q, done)}</div>${done ? `<button class="oxlink" data-act="go" data-to="${readHref(q.aid)}">${esc(A.a.no)} 보기 ›</button>` : ''}</div>
    <div class="oxbot">${done ? `<button class="btn pri oxnext" data-act="oxnext">${run.i + 1 < run.items.length ? '다음' : '결과 보기'}</button>` : '<div class="oxbtns"><button data-act="oxans" data-v="o" aria-label="맞다">O</button><button data-act="oxans" data-v="x" aria-label="틀리다">X</button></div>'}</div></div>`;
  }
  setTop({ back: '#/', title: '조문 OX 퀴즈', noProg: true });
  const nw = oxWrong(OXSUB).length;
  return `<div class="wrap ox"><div class="card"><div class="f"><label>과목</label><div class="seg">${CB_SUBJ.map(x => `<button class="${OXSUB === x[0] ? 'on' : ''}" data-act="oxsub" data-s="${x[0]}">${x[1]}</button>`).join('')}</div></div>
  <div class="f"><label>문제 수</label><div class="chips">${[10, 20].map(n => `<button class="chip ${OXN === n ? 'on' : ''}" data-act="oxn" data-n="${n}">${n}문제</button>`).join('')}</div></div>
  <button class="btn pri oxnext" data-act="oxstart">시작</button>
  <button class="btn oxnext" data-act="oxwrong" ${nw ? '' : 'disabled'}>틀린 문제 모음 · ${nw}</button></div>
  <div class="hint">조문 전체에서 랜덤으로 내고, ★ 기출 조문이 더 자주 나와요. 틀린 문제는 모아 뒀다가 맞히면 빠져요.</div></div>`;
}
'''

CSS = '''
.ox{max-width:640px;margin-left:auto;margin-right:auto}
.ox .card{padding:18px 16px;margin-top:12px}
.ox .f{margin-bottom:16px}
.ox .f label{display:block;margin-bottom:8px}
.oxno{text-align:right;margin-top:8px}
.oxq{min-height:220px}
.oxs{font-size:var(--fs);line-height:2;margin-top:12px;word-break:keep-all;overflow-wrap:anywhere}
.oxlead{font-size:13px;line-height:1.6;color:var(--tx3);margin-top:8px}
.oxmark{text-align:center;font-size:64px;font-weight:800;line-height:1.1;margin-bottom:8px}
.oxmark.ok{color:var(--good)}
.oxmark.no,.oxw{color:var(--bad)}
.oxar{color:var(--tx3);margin:0 2px}
.oxr{color:var(--good)}
.oxw{text-decoration:line-through;text-decoration-thickness:2px}
.oxlink{margin-top:14px;color:var(--ac);font-weight:600;font-size:14px}
.oxbot{margin-top:14px}
.oxbtns{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.oxbtns button{height:96px;border-radius:18px;border:1px solid var(--bd);background:var(--s1);color:var(--tx);font-size:40px;font-weight:700}
.oxnext{width:100%;justify-content:center;height:54px;margin-top:8px}
.oxnext:disabled{opacity:.4}
.oxsum{text-align:center;font-size:18px}
.oxsum b{font-size:40px}
.oxacts{display:flex;gap:10px;margin-top:16px}
.oxacts .btn{flex:1;justify-content:center;height:50px}
'''

rep('function vHome() {', JS + 'function vHome() {')
rep('<h3>기출 문제 CBT</h3></div>${ic(\'right\')}</button>',
    '<h3>기출 문제 CBT</h3></div>${ic(\'right\')}</button>\n  <button class="card tap cmpcard" style="margin-top:10px" data-act="go" data-to="#/ox"><i class="cmpic">${ic(\'repeat\')}</i><div><h3>조문 OX 퀴즈</h3></div>${ic(\'right\')}</button>')
rep("    default: html = vHome();", "    case 'ox': nav = 'home'; html = vOx(r[1]); break;\n    default: html = vHome();")
rep("    case 'setzoom':", """    case 'oxsub': OXSUB = d.s; render(); break;
    case 'oxn': OXN = +d.n; render(); break;
    case 'oxstart': oxStart(oxMake(OXSUB, OXN)); break;
    case 'oxwrong': oxStart(oxMix(oxWrong(OXSUB)).slice(0, OXN)); break;
    case 'oxagain': { const run = oxStore().run; OXSUB = run.sid; oxStart(run.items.filter((q, i) => !run.ans[i])); break; }
    case 'oxans': oxAnswer(d.v); break;
    case 'oxnext': oxNext(); break;
    case 'setzoom':""")
rep("  if (r[0] === 'subject') {\n    const tab", "  if (r[0] === 'ox' && r[1] === 'run') { if (dir > 0) oxNext(); return; }\n  if (r[0] === 'subject') {\n    const tab")
rep('</style>', CSS + '</style>')
rep('<b>앱 버전 v16</b>', '<b>앱 버전 v17</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v16' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v16', 'jeokjeuk-v17'))
