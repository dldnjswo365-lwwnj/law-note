t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


def cut(start, end, new):
    global t
    assert t.count(start) == 1 and t.count(end) == 1, (start[:40], end[:40])
    i, j = t.index(start), t.index(end)
    assert i < j
    t = t[:i] + new + t[j:]


# 채점 표시: 정답 글자 + 고친 말 한 줄 + 문장은 앞뒤만
cut('const oxText = (q, answered)', 'function vOx(sub) {', r'''/* 문제로 낸 문장. 채점 뒤에는 바꾼 곳을 밑줄로 표시 */
const oxText = (q, mark) => { const v = esc(q.x ? q.w : q.r); return esc(q.pre) + (mark && q.x ? `<u class="oxu">${v}</u>` : v) + esc(q.post); };
/* 바뀐 부분 앞뒤만 */
function oxShort(q) {
  let pre = q.pre, post = q.post;
  if (pre.length > 34) { pre = pre.slice(-28); pre = '…' + pre.slice(pre.indexOf(' ') + 1); }
  if (post.length > 34) { post = post.slice(0, 28); const k = post.lastIndexOf(' '); post = (k > 0 ? post.slice(0, k) : post) + '…'; }
  return { pre, post, x: q.x, r: q.r, w: q.w };
}
/* 정답과 고친 말: 어느 문제든 같은 자리에 */
const oxKeyHTML = q => `<div class="oxkey"><b>정답은 ${q.x ? 'X' : 'O'}</b>${q.x ? `<div class="oxfix"><s>${esc(q.w.replace(/\.$/, ''))}</s><span>→</span><em>${esc(q.r.replace(/\.$/, ''))}</em></div>` : '<small>맞는 문장이에요</small>'}</div>`;
function oxSent(q) {
  const s = oxShort(q), more = s.pre !== q.pre || s.post !== q.post || !!q.lead;
  if (!more) return `<div class="oxs">${oxText(q, true)}</div>`;
  return `<button class="oxs oxfold" data-act="oxmore"><span class="sh">${oxText(s, true)}</span><span class="fu">${q.lead ? `<span class="oxlead">${esc(q.lead)}</span>` : ''}${oxText(q, true)}</span><small class="oxtog"></small></button>`;
}
''')

rep("""      ${bad.map(q => `<div class="card oxitem"><div class="small dim">${esc(lawShort(ARTS[q.aid].lid))} · ${esc(ARTS[q.aid].a.no)}</div>${q.lead ? `<div class="oxlead">${esc(q.lead)}</div>` : ''}<div class="oxs">${oxText(q, true)}</div></div>`).join('')}""",
    """      ${bad.map(q => `<div class="card oxitem"><div class="small dim">${esc(lawShort(ARTS[q.aid].lid))} · ${esc(ARTS[q.aid].a.no)}</div>${oxKeyHTML(q)}${oxSent(q)}</div>`).join('')}""")

cut('    return `<div class="wrap ox"><div class="small dim oxno">', "  setTop({ back: '#/', title: '조문 OX 퀴즈'", r'''    const no = `<div class="wrap ox"><div class="small dim oxno">${run.i + 1} / ${run.items.length}</div>`;
    const src = `<div class="small dim">${esc(lawShort(A.lid))} · ${esc(A.a.title)}</div>`;
    const right = q.x ? 'x' : 'o', mine = run.ans[run.i] ? right : (q.x ? 'o' : 'x');
    const btns = `<div class="oxbtns${done ? ' done' : ''}">${['o', 'x'].map(v => `<button data-act="oxans" data-v="${v}" aria-label="${v === 'o' ? '맞다' : '틀리다'}" class="${!done ? '' : v === right ? 'ok' : v === mine ? 'no' : 'off'}" ${done ? 'disabled' : ''}>${v.toUpperCase()}${done && v === right ? '<i>✓</i>' : done && v === mine ? '<i>✕</i>' : ''}</button>`).join('')}</div>`;
    if (!done) return `${no}<div class="card oxq">${src}${q.lead ? `<div class="oxlead">${esc(q.lead)}</div>` : ''}<div class="oxs">${oxText(q)}</div></div><div class="oxbot">${btns}</div></div>`;
    return `${no}${btns}<div class="card oxq">${oxKeyHTML(q)}${src}${oxSent(q)}<button class="oxlink" data-act="go" data-to="${readHref(q.aid)}">${esc(A.a.no)} 보기 ›</button></div>
    <div class="oxbot"><button class="btn pri oxnext" data-act="oxnext">${run.i + 1 < run.items.length ? '다음' : '결과 보기'}</button></div></div>`;
  }
''')

rep("    case 'oxans': oxAnswer(d.v); break;", "    case 'oxans': oxAnswer(d.v); break;\n    case 'oxmore': a.classList.toggle('open'); break;")

cut('.oxmark{', '.oxlink{', '''.oxbtns.done{margin-top:10px}
.oxbtns.done button{height:64px;font-size:30px;color:var(--tx)}
.oxbtns button i{font-style:normal;font-size:22px;margin-left:10px}
.oxbtns button.ok{background:#1f8a4c;border-color:#1f8a4c;color:#fff}
.oxbtns button.no{background:#c93636;border-color:#c93636;color:#fff}
.oxbtns button.off{opacity:.35}
.oxkey{text-align:center;padding:4px 0 16px;margin-bottom:14px;border-bottom:1px solid var(--bd)}
.oxkey>b{display:block;font-size:22px}
.oxkey small{display:block;font-size:14px;color:var(--tx3);margin-top:6px}
.oxfix{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 14px;margin-top:12px;font-size:28px;font-weight:800;line-height:1.35}
.oxfix s{color:#d23c3c;text-decoration-thickness:3px}
.oxfix span{color:var(--tx3);font-weight:500}
.oxfix em{font-style:normal;color:#1f8a4c}
.oxu{text-decoration:underline;text-decoration-color:#d23c3c;text-decoration-thickness:3px;text-underline-offset:5px}
.oxfold{display:block;width:100%;text-align:left;color:var(--tx)}
.oxfold .fu,.oxfold.open .sh{display:none}
.oxfold.open .fu{display:inline}
.oxfold .fu .oxlead{display:block;margin:0 0 6px}
.oxtog{display:block;font-size:13px;color:var(--tx3)}
.oxtog::after{content:'눌러서 전체 보기'}
.oxfold.open .oxtog::after{content:'접기'}
''')
rep('.oxq{min-height:220px}', '.oxq{min-height:220px}\n.oxbtns.done+.oxq{min-height:0}')
rep('<b>앱 버전 v17</b>', '<b>앱 버전 v18</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v17' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v17', 'jeokjeuk-v18'))
