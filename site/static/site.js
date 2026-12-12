// Maddie (E_DX): copy buttons, wiki search and the "On this page" highlight. Everything works without it.
document.documentElement.classList.add("js");

document.addEventListener("DOMContentLoaded", () => {
  const root = document.body.dataset.root || "";

  // ---- the wiki menu starts closed on small screens, so the page itself comes first
  const wikiNav = document.querySelector(".wiki-nav");
  if (wikiNav && matchMedia("(max-width: 900px)").matches) wikiNav.open = false;

  // ---- copy buttons
  for (const b of document.querySelectorAll("button[data-copy]")) {
    b.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(b.dataset.copy);
        b.textContent = "Copied";
        b.setAttribute("data-done", "");
      } catch {
        b.textContent = "Select and copy";
      }
      setTimeout(() => { b.textContent = "Copy"; b.removeAttribute("data-done"); }, 1800);
    });
  }

  // ---- wiki search
  const q = document.getElementById("q");
  const list = document.getElementById("results");
  if (q && list) {
    let index = null;
    let picked = -1;
    const load = () => index || (index = fetch(root + "search.json").then(r => r.json()).catch(() => []));
    const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

    const score = (page, words) => {
      let total = 0;
      for (const w of words) {
        const t = page.t.toLowerCase(), h = page.h.join(" ").toLowerCase(), d = page.d.toLowerCase(), x = page.x.toLowerCase();
        let s = 0;
        if (t.includes(w)) s += t.startsWith(w) ? 12 : 8;
        if (h.includes(w)) s += 4;
        if (d.includes(w)) s += 3;
        if (x.includes(w)) s += 1 + Math.min(3, x.split(w).length - 2);
        if (!s) return 0;   // every word has to match somewhere
        total += s;
      }
      return total;
    };

    const snippet = (page, words) => {
      const x = page.x, lower = x.toLowerCase();
      const at = words.map(w => lower.indexOf(w)).filter(i => i >= 0).sort((a, b) => a - b)[0];
      if (at === undefined || page.t.toLowerCase().includes(words[0])) return page.d;
      const start = Math.max(0, x.lastIndexOf(" ", Math.max(0, at - 40)));
      return (start > 0 ? "…" : "") + x.slice(start, start + 120).trim() + "…";
    };

    const show = async () => {
      const words = q.value.toLowerCase().split(/\s+/).filter(w => w.length > 1);
      picked = -1;
      if (!words.length) { list.hidden = true; list.innerHTML = ""; q.removeAttribute("aria-activedescendant"); return; }
      const pages = await load();
      const hits = pages.map(p => [score(p, words), p]).filter(([s]) => s > 0).sort((a, b) => b[0] - a[0]).slice(0, 7);
      list.innerHTML = hits.length
        ? hits.map(([, p], i) => `<li><a id="r${i}" href="${root}${p.u}">${esc(p.t)}<small>${esc(snippet(p, words))}</small></a></li>`).join("")
        : `<li class="none">Nothing found for “${esc(q.value.trim())}”.</li>`;
      list.hidden = false;
    };

    const links = () => [...list.querySelectorAll("a")];
    const mark = i => {
      const a = links();
      if (!a.length) return;
      picked = (i + a.length) % a.length;
      a.forEach((el, n) => el.setAttribute("aria-selected", n === picked ? "true" : "false"));
      q.setAttribute("aria-activedescendant", a[picked].id);
      a[picked].scrollIntoView({ block: "nearest" });
    };

    q.addEventListener("focus", load, { once: true });
    q.addEventListener("input", show);
    q.addEventListener("keydown", e => {
      if (e.key === "ArrowDown") { e.preventDefault(); mark(picked + 1); }
      else if (e.key === "ArrowUp") { e.preventDefault(); mark(picked - 1); }
      else if (e.key === "Enter") {
        const a = links()[picked < 0 ? 0 : picked];
        if (a) { e.preventDefault(); location.href = a.href; }
      } else if (e.key === "Escape") { q.value = ""; show(); }
    });
    document.addEventListener("click", e => { if (!e.target.closest(".search")) list.hidden = true; });
    document.addEventListener("keydown", e => {
      if (e.key === "/" && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
    });
  }

  // ---- "On this page": mark the section being read
  const toc = [...document.querySelectorAll(".toc a")];
  if (toc.length && "IntersectionObserver" in window) {
    const byId = new Map(toc.map(a => [decodeURIComponent(a.hash.slice(1)), a]));
    const heads = [...byId.keys()].map(id => document.getElementById(id)).filter(Boolean);
    const seen = new Set();
    const io = new IntersectionObserver(entries => {
      for (const e of entries) e.isIntersecting ? seen.add(e.target.id) : seen.delete(e.target.id);
      const first = heads.find(h => seen.has(h.id)) || heads.filter(h => h.getBoundingClientRect().top < 0).pop();
      toc.forEach(a => a.classList.toggle("on", first && a === byId.get(first.id)));
    }, { rootMargin: "-80px 0px -60% 0px" });
    heads.forEach(h => io.observe(h));
  }
});

// ---------------------------------------------------------------- the theme button: E_DX Rose (dark) or Rose Dawn (light)
// Follows the browser's light/dark setting until the visitor picks; picking the same as the browser goes back to following it.
(function () {
  var root = document.documentElement, KEY = 'edx-theme';
  var media = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;
  function system() { return media && media.matches ? 'light' : 'dark'; }
  function current() { return root.dataset.theme || system(); }
  function paint() {
    var light = current() === 'light';
    document.querySelectorAll('.theme-toggle').forEach(function (b) {
      b.classList.toggle('is-light', light);
      b.setAttribute('aria-label', light ? 'Switch to the dark theme' : 'Switch to the light theme');
      b.title = light ? 'Rose Dawn (light). Switch to dark' : 'E_DX Rose (dark). Switch to light';
    });
  }
  document.querySelectorAll('.theme-toggle').forEach(function (b) {
    b.addEventListener('click', function () {
      var next = current() === 'light' ? 'dark' : 'light';
      try {
        if (next === system()) { delete root.dataset.theme; localStorage.removeItem(KEY); }
        else { root.dataset.theme = next; localStorage.setItem(KEY, next); }
      } catch (e) { root.dataset.theme = next; }
      paint();
    });
  });
  if (media && media.addEventListener) media.addEventListener('change', paint);
  paint();
})();
