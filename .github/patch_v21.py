t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


# 맞는 문장도 채점 뒤에는 핵심 부분을 볼드 + 초록으로
rep("""return esc(q.pre) + (mark && q.x ? `<u class="oxu">${v}</u>` : v) + esc(q.post); };""",
    """return esc(q.pre) + (!mark ? v : q.x ? `<u class="oxu">${v}</u>` : `<b class="oxp">${v}</b>`) + esc(q.post); };""")
rep('.oxu{', '.oxp{font-weight:800;color:#1f8a4c}\n.oxu{')
rep('<b>앱 버전 v20</b>', '<b>앱 버전 v21</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v20' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v20', 'jeokjeuk-v21'))
