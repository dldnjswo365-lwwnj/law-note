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


# 채점하면 문장 전체를 바로 보여준다
cut('/* 바뀐 부분 앞뒤만 */', '/* 정답과 고친 말: 어느 문제든 같은 자리에 */', '')
cut('function oxSent(q) {', 'function vOx(sub) {', '''const oxSent = q => `${q.lead ? `<div class="oxlead">${esc(q.lead)}</div>` : ''}<div class="oxs">${oxText(q, true)}</div>`;
''')
rep("\n    case 'oxmore': a.classList.toggle('open'); break;", '')
cut('.oxfold{display:block', '.oxlink{', '')

# 버튼: 색을 채우지 않고, 내가 고른 쪽에만 색 테두리
rep("""class="${!done ? '' : v === right ? 'ok' : v === mine ? 'no' : 'off'}\"""",
    """class="${done ? (v === right ? 'ok' : v === mine ? 'no' : '') + (v === mine ? ' mine' : '') : ''}\"""")
cut('.oxbtns.done button{', '.oxbtns button i{', '.oxbtns.done button{height:46px;border-radius:14px;font-size:19px;color:var(--tx3)}\n')
cut('.oxbtns button.ok{', '.oxkey{', '''.oxbtns button.ok{color:#1f8a4c}
.oxbtns button.no{color:#d23c3c}
.oxbtns button.ok.mine{border:3px solid #1f8a4c}
.oxbtns button.no.mine{border:3px solid #d23c3c}
.oxscore{display:flex;align-items:center;gap:14px;margin-top:8px;font-size:15px;font-weight:700}
.oxscore .g{color:#1f8a4c}
.oxscore .b{color:#d23c3c}
.oxscore .oxno{margin:0 0 0 auto;font-weight:400}
''')

# 위에 맞은 수·틀린 수
rep("""    const no = `<div class="wrap ox"><div class="small dim oxno">${run.i + 1} / ${run.items.length}</div>`;""",
    """    const good = run.ans.filter(x => x === 1).length, miss = run.ans.filter(x => x === 0).length;
    const no = `<div class="wrap ox"><div class="oxscore"><span class="g">맞음 ${good}</span><span class="b">틀림 ${miss}</span><span class="small dim oxno">${run.i + 1} / ${run.items.length}</span></div>`;""")
rep('<b>앱 버전 v19</b>', '<b>앱 버전 v20</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v19' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v19', 'jeokjeuk-v20'))
