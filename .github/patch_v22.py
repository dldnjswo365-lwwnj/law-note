t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


# 아이폰에서 설정 창이 안 내려가던 문제: 창 안쪽이 아니라 덮개 화면 전체를 스크롤하고, 뒤 화면은 잠근다
rep('.sheet{max-height:calc(88vh / var(--zf,1))}\n', '')
rep('</style>', '''
html:has(#sheet-root>.ov),html:has(#sheet-root>.ov) body{overflow:hidden}
.ov{flex-direction:column;align-items:center;justify-content:flex-start;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch;padding-top:calc(48px + env(safe-area-inset-top))}
.sheet{flex:none;max-height:none;overflow:visible;margin-top:auto}
.ov{overflow-x:hidden}
.sheet .seg{flex-wrap:wrap;max-width:100%}
@media(min-width:700px){.ov{padding:24px 12px}.sheet{margin-bottom:auto}}
</style>''')
rep('<b>앱 버전 v21</b>', '<b>앱 버전 v22</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v21' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v21', 'jeokjeuk-v22'))
