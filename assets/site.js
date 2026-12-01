'use strict';
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const nav = document.querySelector('#navigation');
if (menu && nav) {
  menu.hidden = false;
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
    menu.textContent = open ? 'Close' : 'Menu';
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      menu.click(); menu.focus();
    }
  });
}
const catalog = document.querySelector('[data-catalog]');
if (catalog) {
  const buttons = [...catalog.querySelectorAll('[data-filter]')];
  const rows = [...catalog.querySelectorAll('[data-project]')];
  const search = catalog.querySelector('#project-search');
  const counter = catalog.querySelector('[data-count]');
  const empty = catalog.querySelector('[data-empty]');
  let active = 'All';
  const params = new URLSearchParams(location.search);
  if (search) search.value = params.get('q') || '';
  if (buttons.some(button => button.dataset.filter === params.get('category'))) active = params.get('category');
  function filterProjects(updateUrl = true) {
    const query = (search?.value || '').trim().toLowerCase();
    let visible = 0;
    for (const row of rows) {
      const categories = row.dataset.categories.split('|');
      const matches = (active === 'All' || categories.includes(active)) && row.dataset.search.includes(query);
      row.hidden = !matches;
      if (matches) visible++;
    }
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.filter === active));
    if (counter) counter.textContent = `${visible} ${visible === 1 ? 'project' : 'projects'}`;
    if (empty) empty.hidden = visible !== 0;
    if (search && updateUrl) {
      const url = new URL(location.href);
      if (active === 'All') url.searchParams.delete('category'); else url.searchParams.set('category', active);
      if (search.value.trim()) url.searchParams.set('q', search.value.trim()); else url.searchParams.delete('q');
      history.replaceState(null, '', url);
    }
  }
  buttons.forEach(button => button.addEventListener('click', () => {active = button.dataset.filter; filterProjects();}));
  search?.addEventListener('input', () => filterProjects());
  catalog.querySelector('[data-reset]')?.addEventListener('click', () => {active='All'; if(search) search.value=''; filterProjects(); search?.focus();});
  catalog.querySelectorAll('[data-filter-controls]').forEach(element => element.hidden = false);
  filterProjects(false);
}
const dialog = document.querySelector('#image-viewer');
if (dialog && typeof dialog.showModal === 'function') {
  let lastImageLink;
  document.querySelectorAll('[data-lightbox]').forEach(link => link.addEventListener('click', event => {
    event.preventDefault(); lastImageLink=link;
    const image=dialog.querySelector('img');
    image.src=link.href; image.alt=link.dataset.caption || link.querySelector('img')?.alt || '';
    dialog.querySelector('p').textContent=image.alt; dialog.showModal();
  }));
  dialog.querySelector('button').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('click',event=>{if(event.target===dialog)dialog.close();});
  dialog.addEventListener('close',()=>lastImageLink?.focus());
}
