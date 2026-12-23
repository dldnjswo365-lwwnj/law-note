t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


rep('.oxbtns.done button{height:64px;font-size:30px;', '.oxbtns.done button{height:46px;border-radius:14px;font-size:19px;')
rep('.oxbtns button i{font-style:normal;font-size:22px;margin-left:10px}', '.oxbtns button i{font-style:normal;font-size:15px;margin-left:8px}')
rep('.oxkey{text-align:center;padding:4px 0 16px;margin-bottom:14px;', '.oxkey{text-align:center;padding:0 0 12px;margin-bottom:12px;')
rep('.oxkey>b{display:block;font-size:22px}', '.oxkey>b{display:block;font-size:15px}')
rep('.oxkey small{display:block;font-size:14px;color:var(--tx3);margin-top:6px}', '.oxkey small{display:block;font-size:13px;color:var(--tx3);margin-top:4px}')
rep('gap:6px 14px;margin-top:12px;font-size:28px;font-weight:800;line-height:1.35}', 'gap:4px 8px;margin-top:6px;font-size:calc(var(--fs) + 1px);font-weight:700;line-height:1.5}')
rep('.oxfix s{color:#d23c3c;text-decoration-thickness:3px}', '.oxfix s{color:#d23c3c;text-decoration-thickness:2px}')
rep('text-decoration-color:#d23c3c;text-decoration-thickness:3px;text-underline-offset:5px}', 'text-decoration-color:#d23c3c;text-decoration-thickness:2px;text-underline-offset:4px}')
rep('.oxsum b{font-size:40px}', '.oxsum b{font-size:28px}')
rep('<b>앱 버전 v18</b>', '<b>앱 버전 v19</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v18' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v18', 'jeokjeuk-v19'))
