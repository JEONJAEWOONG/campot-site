{
  // 모바일 메뉴
  const b = document.getElementById('mbtn'), nav = document.querySelector('.hd nav');
  if (b) b.addEventListener('click', () => nav.classList.toggle('open'));

  // 홈: 스크롤하면 머리말 흰색으로
  const hd = document.getElementById('hd');
  const onScroll = () => hd.classList.toggle('on', scrollY > 60);
  if (document.body.classList.contains('is-home')) { addEventListener('scroll', onScroll, { passive: true }); onScroll(); }

  // 나타나는 효과
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .12 }) : null;
  document.querySelectorAll('.fade').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  // 객실 상단 슬라이드
  const s = document.getElementById('slider');
  if (s) {
    const ds = [...s.children]; let i = 0; ds[0].classList.add('on');
    setInterval(() => { ds[i].classList.remove('on'); i = (i + 1) % ds.length; ds[i].classList.add('on'); }, 4000);
  }

  // 팝업 (1일 동안 보지 않음)
  const p = document.getElementById('pop');
  if (p) {
    let hide = 0; try { hide = +localStorage.getItem('popHide') || 0; } catch (e) {}
    if (Date.now() > hide) p.hidden = false;
    document.getElementById('popx').onclick = () => p.hidden = true;
    document.getElementById('popday').onclick = () => { try { localStorage.setItem('popHide', Date.now() + 864e5); } catch (e) {} p.hidden = true; };
  }
}
