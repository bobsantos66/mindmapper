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

const pages = [...document.querySelectorAll('.page')];
const btn = document.querySelector('.menu-btn');
const menu = document.getElementById('menu');

function setMenu(open) {
  menu.hidden = !open;
  btn.setAttribute('aria-expanded', open);
  btn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  document.querySelector('main').inert = open;
  if (open) menu.querySelector('[aria-current]').focus();
}

function show(focus) {
  const page = pages.find(p => '#' + p.id === location.hash) || pages[0];
  pages.forEach(p => { p.hidden = p !== page; });
  menu.querySelectorAll('a').forEach(a => {
    if (a.hash === '#' + page.id) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  });
  document.body.dataset.page = page.id;
  scrollTo(0, 0);
  document.body.scrollTop = 0;
  if (focus) page.querySelector('[tabindex="-1"]').focus({ preventScroll: true });
}

btn.hidden = false;
btn.addEventListener('click', () => setMenu(menu.hidden));
menu.addEventListener('click', e => {
  if (!e.target.closest('a')) return;
  setMenu(false);
  if (e.target.hash === location.hash) show(true);
});
addEventListener('keydown', e => {
  if (e.key === 'Escape' && !menu.hidden) { setMenu(false); btn.focus(); }
});
addEventListener('hashchange', () => { setMenu(false); show(true); });
show(false);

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
