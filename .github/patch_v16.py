t = open('index.html', encoding='utf-8').read()

def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)

rep(", ['stats', '통계', '#/stats', 'chart']", "")
rep("'#/review', '#/stats'];", "'#/review'];")
rep("  if (r[0] === 'stats') return 5;\n", "")
rep("    case 'stats': nav = 'stats'; html = vStats(); break;\n", "")
rep('<b>앱 버전 v15</b>', '<b>앱 버전 v16</b>')
open('index.html', 'w', encoding='utf-8').write(t)
s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v15' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v15', 'jeokjeuk-v16'))
