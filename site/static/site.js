// Voice Agent Skills website. Everything here is an extra: the pages read fine without it.
(() => {
  'use strict';

  // Copy buttons on code blocks.
  for (const pre of document.querySelectorAll('article pre')) {
    const code = pre.querySelector('code');
    if (!code || !navigator.clipboard) continue;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy';
    button.textContent = 'Copy';
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(code.innerText.replace(/\n$/, ''));
        button.textContent = 'Copied';
      } catch {
        window.getSelection()?.selectAllChildren(code);
        button.textContent = 'Copy manually';
      }
      setTimeout(() => { button.textContent = 'Copy'; }, 1600);
    });
    const holder = document.createElement('div');
    holder.className = 'code';
    pre.replaceWith(holder);
    holder.append(pre, button);
  }

  // One filter for the whole page, on the pages that are mostly tables. It hides the rows that do
  // not match, then every table, provider and section left with nothing to show, and the prose that
  // introduces a section, so that the matches stand together.
  const article = document.querySelector('article');
  const prompt = document.body.dataset.filter;
  if (prompt && article) {
    const entries = [];
    const groups = [];
    const prose = [];
    const tables = [...article.querySelectorAll('.table-wrap')].map((wrap) => {
      // "The nine categories:" goes when the table it introduces goes.
      const before = wrap.previousElementSibling;
      const intro = before?.tagName === 'P' && before.textContent.trim().endsWith(':') ? before : null;
      return { wrap, intro, rows: [] };
    });
    const folds = [...article.querySelectorAll('details')].map((fold) => ({ fold, rows: [], open: fold.open }));
    for (const section of article.querySelectorAll(':scope > section')) {
      const title = section.querySelector(':scope > h2')?.textContent ?? '';
      const whole = { elements: [section], rows: [] };
      let group = null;
      groups.push(whole);
      for (const child of section.children) {
        if (child.tagName === 'H3') {
          group = { elements: [], rows: [], name: child.textContent };
          groups.push(group);
        }
        if (group) group.elements.push(child);
        else if (child.tagName !== 'H2' && !child.querySelector('table')) prose.push(child);
        for (const table of tables) {
          if (!child.contains(table.wrap)) continue;
          // A table whose links all jump within the page is a way around it, not a list to filter.
          const links = [...table.wrap.querySelectorAll('tbody a')];
          if (links.length && links.every((link) => link.getAttribute('href').startsWith('#'))) continue;
          for (const row of table.wrap.querySelectorAll('tbody tr')) {
            const names = [...row.querySelectorAll('[data-skill]')].map((a) => a.dataset.skill);
            const text = [title, group?.name, row.textContent, ...names].join(' ').toLowerCase();
            const entry = { row, text };
            entries.push(entry);
            for (const holder of [whole, group, table, ...folds.filter(({ fold }) => fold.contains(row))]) {
              if (holder) holder.rows.push(entry);
            }
          }
        }
      }
    }
    const first = article.querySelector(':scope > section');
    if (entries.length >= 12 && first) {
      const label = document.createElement('label');
      label.className = 'filter page';
      const input = document.createElement('input');
      input.type = 'search';
      input.placeholder = prompt;
      input.setAttribute('aria-label', `${prompt}. This hides the rows that do not match.`);
      const count = document.createElement('output');
      label.append(input, count);
      first.before(label);
      const apply = () => {
        const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
        const active = words.length > 0;
        let shown = 0;
        for (const entry of entries) {
          entry.match = words.every((word) => entry.text.includes(word));
          entry.row.hidden = active && !entry.match;
          if (entry.match) shown += 1;
        }
        const empty = (holder) => active && !holder.rows.some((entry) => entry.match);
        for (const group of groups) {
          for (const element of group.elements) element.hidden = empty(group);
        }
        for (const element of prose) element.hidden = active;
        for (const table of tables) {
          table.wrap.hidden = empty(table);
          if (table.intro) table.intro.hidden = empty(table);
        }
        for (const fold of folds.filter(({ rows }) => rows.length)) {
          fold.fold.hidden = empty(fold);
          fold.fold.open = active ? !empty(fold) : fold.open;
        }
        count.textContent = !active ? '' : shown ? `${shown} of ${entries.length} rows` : 'Nothing matches. Try fewer or shorter words.';
        const address = new URL(location.href);
        if (active) address.searchParams.set('filter', input.value); else address.searchParams.delete('filter');
        history.replaceState(null, '', address);
      };
      input.addEventListener('input', () => {
        if (location.hash) history.replaceState(null, '', location.pathname + location.search);
        apply();
      });
      // A link can carry the filter, as in more-skills/?filter=telnyx.
      const asked = new URLSearchParams(location.search).get('filter');
      if (asked) { input.value = asked; apply(); }
    }
  }

  // Elsewhere, a filter box above every long table.
  for (const wrap of prompt ? [] : document.querySelectorAll('.table-wrap')) {
    const rows = [...wrap.querySelectorAll('tbody tr')];
    if (rows.length < 12) continue;
    const texts = rows.map((row) => row.textContent.toLowerCase());
    const label = document.createElement('label');
    label.className = 'filter';
    const input = document.createElement('input');
    input.type = 'search';
    input.placeholder = `Filter these ${rows.length} rows`;
    input.setAttribute('aria-label', `Filter the ${rows.length} rows of the table below`);
    const count = document.createElement('output');
    label.append(input, count);
    wrap.before(label);
    input.addEventListener('input', () => {
      const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
      let shown = 0;
      rows.forEach((row, index) => {
        const match = words.every((word) => texts[index].includes(word));
        row.hidden = !match;
        if (match) shown += 1;
      });
      count.textContent = words.length ? `${shown} of ${rows.length} rows` : '';
    });
  }

  // "On this page": mark the section being read, and close the small-screen list after a choice.
  const links = new Map();
  for (const link of document.querySelectorAll('.contents a')) {
    links.set(decodeURIComponent(link.hash.slice(1)), link);
  }
  if (links.size && 'IntersectionObserver' in window) {
    const visible = new Set();
    const sections = [...document.querySelectorAll('article > section')];
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) visible.add(entry.target); else visible.delete(entry.target);
      }
      const current = sections.find((section) => visible.has(section));
      for (const link of links.values()) link.removeAttribute('aria-current');
      const heading = current && current.querySelector('h2');
      if (heading && links.has(heading.id)) links.get(heading.id).setAttribute('aria-current', 'true');
    }, { rootMargin: '-10% 0px -60% 0px' });
    sections.forEach((section) => observer.observe(section));
  }
  const bar = document.querySelector('.contents-bar');
  if (bar) bar.addEventListener('click', (event) => { if (event.target.closest('a')) bar.open = false; });

  // An optional skill can be inside a closed disclosure or off-screen in a wide table.
  const revealSkill = () => {
    const target = document.querySelector('a[data-skill]:target');
    if (!target) return;
    const fold = target.closest('details');
    if (fold) fold.open = true;
    target.scrollIntoView({ block: 'center', inline: 'nearest' });
  };
  window.addEventListener('hashchange', revealSkill);
  window.addEventListener('load', revealSkill);

  // Search guides, headings and individual skills. Load the index on demand.
  const form = document.querySelector('.search');
  if (!form) return;
  const input = form.querySelector('input');
  const list = form.querySelector('.results');
  const status = form.querySelector('[role="status"]');
  let index = null;
  let revision = 0;
  const load = () => {
    if (!index) index = fetch(form.dataset.index).then((response) => {
      if (!response.ok) throw new Error('Search index unavailable');
      return response.json();
    }).catch(() => { index = null; return null; });
    return index;
  };
  const close = () => {
    revision++;
    list.hidden = true;
    list.replaceChildren();
    status.textContent = '';
  };
  const search = async () => {
    const request = ++revision;
    const query = input.value.trim().toLowerCase();
    const words = query.split(/\s+/).filter(Boolean);
    if (!words.length) { close(); return; }
    list.replaceChildren();
    list.hidden = true;
    const entries = await load();
    if (request !== revision) return;
    const scored = [];
    for (const [title, heading, url, extra] of entries || []) {
      const name = (heading || title).toLowerCase();
      const all = `${name} ${title.toLowerCase()} ${(extra || '').toLowerCase()}`;
      if (!words.every((word) => all.includes(word))) continue;
      // A match in the name itself comes first, then pages before headings, then shorter names.
      const score = name === query ? -1 :
        (words.every((word) => name.includes(word)) ? 0 : 4) + (heading ? 2 : 0) + name.length / 1000;
      scored.push([score, title, heading, url]);
    }
    scored.sort((a, b) => a[0] - b[0]);
    list.replaceChildren(...scored.slice(0, 10).map(([, title, heading, url]) => {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = form.dataset.root + url;
      const name = document.createElement('strong');
      name.textContent = heading || title;
      link.append(name);
      if (heading) {
        const page = document.createElement('span');
        page.textContent = title;
        link.append(page);
      }
      item.append(link);
      return item;
    }));
    if (scored.length) {
      status.textContent = `Showing ${list.children.length} of ${scored.length} results.`;
    } else {
      const item = document.createElement('li');
      item.className = 'none';
      item.textContent = entries ? 'No matches. Try fewer words.' : 'Search could not load. Try again.';
      status.textContent = item.textContent;
      list.append(item);
    }
    list.hidden = false;
  };
  input.addEventListener('focus', load, { once: true });
  input.addEventListener('click', () => { if (list.hidden && input.value) search(); });
  input.addEventListener('input', search);
  form.addEventListener('focusout', (event) => {
    if (event.relatedTarget && !form.contains(event.relatedTarget)) close();
  });
  list.addEventListener('click', (event) => {
    if (event.target.closest('a')) list.hidden = true;
  });
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (list.hidden && input.value.trim()) {
      // Enter can arrive before the first download. A new edit or Escape cancels it.
      const pending = search();
      const submitted = revision;
      await pending;
      if (submitted !== revision) return;
    }
    const first = list.querySelector('a');
    if (first) first.click();
  });
  form.addEventListener('keydown', (event) => {
    const items = [...list.querySelectorAll('a')];
    const at = items.indexOf(document.activeElement);
    if (event.key === 'ArrowDown' && items.length) {
      event.preventDefault();
      items[Math.min(at + 1, items.length - 1)].focus();
    } else if (event.key === 'ArrowUp' && items.length) {
      event.preventDefault();
      if (at <= 0) input.focus(); else items[at - 1].focus();
    } else if (event.key === 'Escape') {
      event.preventDefault();
      close();
      input.focus();
    }
  });
  document.addEventListener('click', (event) => { if (!form.contains(event.target)) close(); });
  document.addEventListener('keydown', (event) => {
    const typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
    if (event.key === '/' && !typing && !event.ctrlKey && !event.metaKey) {
      event.preventDefault();
      input.focus();
    }
  });
})();
