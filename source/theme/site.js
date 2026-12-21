'use strict';
const nav = document.querySelector('#primary');
const toggle = document.querySelector('#menu-toggle');
if (nav && toggle) {
 const narrow = matchMedia('(max-width:740px)');
 const close = () => { nav.hidden = narrow.matches; toggle.setAttribute('aria-expanded','false'); };
 toggle.hidden = false;
 narrow.addEventListener('change',close);
 close();
 toggle.addEventListener('click', () => {
  nav.hidden = !nav.hidden;
  toggle.setAttribute('aria-expanded',String(!nav.hidden));
 });
 document.addEventListener('keydown',e => {
  if (e.key === 'Escape' && narrow.matches && !nav.hidden) { close(); toggle.focus(); }
 });
}
for (const button of document.querySelectorAll('button[data-video]')) {
 button.hidden = false;
 button.addEventListener('click', () => {
  const id = button.dataset.video;
  if (!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
  const frame = document.createElement('iframe');
  frame.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1';
  frame.title = button.dataset.title || 'Video cờ tướng';
  frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  frame.allowFullscreen = true;
  frame.referrerPolicy = 'strict-origin-when-cross-origin';
  button.parentElement.replaceChildren(frame);
  frame.focus();
 });
}
