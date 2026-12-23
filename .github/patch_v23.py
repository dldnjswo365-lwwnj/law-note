t = open('index.html', encoding='utf-8').read()


def rep(old, new):
    global t
    assert t.count(old) == 1, (old[:70], t.count(old))
    t = t.replace(old, new)


# 창을 아래로 끌어내려 닫기
rep('function closeSheet() {', '''/* 창이 맨 위에 있을 때 아래로 끌면 따라 내려오고, 충분히 내리면 닫는다 */
let PULL = null;
document.addEventListener('touchstart', e => {
  PULL = null;
  const ov = e.target.closest && e.target.closest('.ov');
  if (!ov || e.touches.length > 1 || ov.scrollTop > 0 || e.target.closest('.zoom, .chklist, textarea, input[type=range]')) return;
  PULL = { x: e.touches[0].clientX, y: e.touches[0].clientY, sh: ov.querySelector('.sheet'), on: false, d: 0 };
}, { passive: true });
document.addEventListener('touchmove', e => {
  if (!PULL) return;
  const dx = e.touches[0].clientX - PULL.x, dy = e.touches[0].clientY - PULL.y;
  if (!PULL.on) {
    if (Math.abs(dx) < 8 && Math.abs(dy) < 8) return;
    if (dy <= Math.abs(dx)) { PULL = null; return; }
    PULL.on = true;
  }
  e.preventDefault();
  PULL.d = Math.max(0, dy);
  PULL.sh.style.transition = 'none';
  PULL.sh.style.transform = `translateY(${PULL.d / (S.settings.zoom || 1)}px)`;
}, { passive: false });
const pullEnd = cancel => {
  const p = PULL; PULL = null;
  if (!p || !p.on) return;
  if (!cancel && p.d > 110) { closeSheet(); return; }
  p.sh.style.transition = 'transform .2s';
  p.sh.style.transform = '';
};
document.addEventListener('touchend', () => pullEnd(false), { passive: true });
document.addEventListener('touchcancel', () => pullEnd(true), { passive: true });
function closeSheet() {''')
rep('<b>앱 버전 v22</b>', '<b>앱 버전 v23</b>')
open('index.html', 'w', encoding='utf-8').write(t)

s = open('sw.js', encoding='utf-8').read()
assert 'jeokjeuk-v22' in s
open('sw.js', 'w', encoding='utf-8').write(s.replace('jeokjeuk-v22', 'jeokjeuk-v23'))
