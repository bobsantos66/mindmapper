// URL que recebe os cadastros (POST JSON). Vazio = demonstração: nada é enviado.
const ENDPOINT = '';

// Celular (toque e tela estreita) usa o layout vertical; o resto vê o quadro 16:9.
const phone = matchMedia('(pointer: coarse) and (max-width: 600px)');
function fit() {
  const root = document.documentElement;
  root.classList.toggle('palco', !phone.matches);
  const k = Math.min(innerWidth / 1920, innerHeight / 1080);
  root.style.setProperty('--k', k);
  root.style.setProperty('--dx', (innerWidth - 1920 * k) / 2 + 'px');
  root.style.setProperty('--dy', (innerHeight - 1080 * k) / 2 + 'px');
}
addEventListener('resize', fit);
fit();

const main = document.querySelector('main');
const pages = [...document.querySelectorAll('.page')];
const btn = document.querySelector('.menu-btn');
const menu = document.getElementById('menu');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const staged = () => document.documentElement.classList.contains('palco');
let current = 0;

// Elementos que entram em sequência em cada tela.
pages.forEach(page => {
  page.querySelectorAll('.home-panel p, .home-logo, .espacos h2, .espacos-text p, .espacos li, .amenities header > *, .trio figcaption, .brand > *, form > label, fieldset, .actions > *')
    .forEach((el, i) => { el.dataset.a = ''; el.style.setProperty('--i', i); });
});
document.querySelectorAll('.trio img').forEach((img, n) => img.style.setProperty('--n', n));

function update() {
  const h = innerHeight;
  const pos = main.scrollTop / (main.clientHeight || 1);
  current = 0;
  pages.forEach((page, i) => {
    const top = staged() ? (i - pos) : page.getBoundingClientRect().top / h;
    page.style.setProperty('--c', staged() ? Math.min(Math.max(pos - i, 0), 1) : 0);
    if (top < .6) page.classList.add('in');
    else if (top >= .98) page.classList.remove('in');
    if (top < .5) current = i;
  });
  menu.querySelectorAll('a').forEach((a, i) => {
    if (i === current) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
}

function go(i, smooth = true) {
  const behavior = smooth && !calm.matches ? 'smooth' : 'instant';
  if (staged()) main.scrollTo({ top: i * main.clientHeight, behavior });
  else pages[i].scrollIntoView({ behavior });
}
const fromHash = () => Math.max(pages.findIndex(p => '#' + p.id === location.hash), 0);

function setMenu(open) {
  menu.hidden = !open;
  btn.setAttribute('aria-expanded', open);
  btn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  if (open) menu.querySelector('[aria-current]')?.focus();
}

btn.hidden = false;
btn.addEventListener('click', () => setMenu(menu.hidden));
menu.addEventListener('click', e => {
  const link = e.target.closest('a');
  if (!link) return;
  e.preventDefault();
  setMenu(false);
  try { history.replaceState(null, '', link.hash); } catch {}
  go([...menu.children].indexOf(link));
});
document.querySelector('.next').addEventListener('click', () => go(1));
addEventListener('pointerdown', e => {
  if (!menu.hidden && !menu.contains(e.target) && !btn.contains(e.target)) setMenu(false);
});
addEventListener('keydown', e => {
  if (e.key === 'Escape' && !menu.hidden) { setMenu(false); btn.focus(); }
});
// Foco por teclado em uma tela encoberta traz essa tela para a frente.
main.addEventListener('focusin', e => {
  const i = pages.indexOf(e.target.closest('.page'));
  if (staged() && i !== Math.round(main.scrollTop / main.clientHeight)) go(i);
});
// Movimento leve da foto da Home com o mouse.
pages[0].addEventListener('pointermove', e => {
  if (calm.matches || e.pointerType !== 'mouse') return;
  const scene = pages[0].querySelector('.home-scene');
  scene.style.setProperty('--mx', (0.5 - e.clientX / innerWidth) * 24 + 'px');
  scene.style.setProperty('--my', (0.5 - e.clientY / innerHeight) * 14 + 'px');
});
document.addEventListener('scroll', update, { capture: true, passive: true });
addEventListener('resize', update);
addEventListener('hashchange', () => go(fromHash()));
addEventListener('load', () => { if (location.hash) go(fromHash(), false); update(); });
requestAnimationFrame(() => requestAnimationFrame(update));

const form = document.getElementById('lead');
const status = form.querySelector('.status');
const submit = document.querySelector('.cta');

form.addEventListener('submit', async e => {
  e.preventDefault();
  if (!ENDPOINT) {
    status.textContent = 'Demonstração: seus dados não foram enviados. O destino do cadastro ainda não foi configurado.';
    return;
  }
  submit.disabled = true;
  status.textContent = 'Enviando…';
  try {
    const res = await fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(Object.fromEntries(new FormData(form))),
    });
    if (!res.ok) throw new Error(res.status);
    form.reset();
    status.textContent = 'Interesse cadastrado. Entraremos em contato.';
  } catch {
    status.textContent = 'Não foi possível enviar. Verifique sua conexão e tente novamente.';
  } finally {
    submit.disabled = false;
  }
});
