import re
t = open('index.html', encoding='utf-8').read()

def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)

rep('padding:calc(10px + env(safe-area-inset-top)) 14px 8px;position:sticky', 'padding:calc(10px + env(safe-area-inset-top) + var(--tg)) 14px 8px;position:sticky')
for n in (58, 56, 52):
    t = t.replace('top:calc(%dpx + env(safe-area-inset-top));' % n, 'top:calc(%dpx + env(safe-area-inset-top) + var(--tg));' % n)
rep('</style>', ':root{--tg:clamp(0px, calc(env(safe-area-inset-top) * 10), 22px)}\n</style>')
rep('<b>앱 버전 v14</b>', '<b>앱 버전 v15</b>')
open('index.html', 'w', encoding='utf-8').write(t)
s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v14' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v14', 'jeokjeuk-v15'))
