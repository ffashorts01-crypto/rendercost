(function () {
  var root = document.documentElement;

  /* theme toggle: explicit choice is stored; otherwise follow the OS */
  var tb = document.querySelector("[data-theme-toggle]");
  if (tb) tb.addEventListener("click", function () {
    var cur = root.getAttribute("data-theme");
    if (!cur) cur = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    var next = cur === "dark" ? "light" : "dark";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem("rc-theme", next); } catch (e) {}
  });

  /* sortable tables */
  function val(cell) {
    if (!cell) return "";
    var v = cell.getAttribute("data-v");
    if (v === null) return cell.textContent.trim().toLowerCase();
    if (v === "") return Infinity;
    var n = parseFloat(v);
    return /^-?\d+(\.\d+)?$/.test(v) ? n : v.toLowerCase();
  }
  document.querySelectorAll("table.sortable").forEach(function (tbl) {
    tbl.querySelectorAll("th[data-sort]").forEach(function (th) {
      th.setAttribute("tabindex", "0");
      th.setAttribute("role", "columnheader");
      function sort() {
        var col = Array.prototype.indexOf.call(th.parentElement.children, th);
        var body = tbl.tBodies[0];
        var rows = Array.prototype.slice.call(body.rows);
        var asc = th.getAttribute("aria-sort") !== "ascending";
        tbl.querySelectorAll("th[aria-sort]").forEach(function (o) { o.removeAttribute("aria-sort"); });
        th.setAttribute("aria-sort", asc ? "ascending" : "descending");
        rows.sort(function (a, b) {
          var x = val(a.cells[col]), y = val(b.cells[col]);
          if (x === Infinity && y !== Infinity) return 1;
          if (y === Infinity && x !== Infinity) return -1;
          if (x > y) return asc ? 1 : -1;
          if (x < y) return asc ? -1 : 1;
          return 0;
        });
        rows.forEach(function (r) { body.appendChild(r); });
      }
      th.addEventListener("click", sort);
      th.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); sort(); } });
    });
  });

  /* horizontal scroll cues on wide tables (wrapper keeps layout size, so no layout shift) */
  document.querySelectorAll(".scroll").forEach(function (sc) {
    var tw = document.createElement("div");
    tw.className = "tw";
    sc.parentNode.insertBefore(tw, sc);
    tw.appendChild(sc);
    function upd() {
      var l = sc.scrollLeft > 4, r = sc.scrollLeft + sc.clientWidth < sc.scrollWidth - 4;
      if (l) tw.setAttribute("data-l", ""); else tw.removeAttribute("data-l");
      if (r) tw.setAttribute("data-r", ""); else tw.removeAttribute("data-r");
    }
    sc.addEventListener("scroll", upd, { passive: true });
    window.addEventListener("resize", upd);
    upd();
  });

  /* calculator sliders stay in sync with their number inputs */
  function fill(r) {
    var min = +r.min || 0, max = +r.max || 100;
    r.style.setProperty("--p", Math.max(0, Math.min(100, ((+r.value - min) / (max - min)) * 100)) + "%");
  }
  document.querySelectorAll('input[type="range"][data-for]').forEach(function (r) {
    var n = document.getElementById(r.getAttribute("data-for"));
    if (!n) return;
    fill(r);
    r.addEventListener("input", function () { n.value = r.value; fill(r); n.dispatchEvent(new Event("input", { bubbles: true })); });
    n.addEventListener("input", function () { if (+n.value >= +r.min && +n.value <= +r.max) r.value = n.value; fill(r); });
  });

  /* news hub: filter by category (all posts stay visible without JavaScript) */
  document.querySelectorAll('[data-news-filter]').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-news-filter');
      document.querySelectorAll('[data-news-filter]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      document.querySelectorAll('[data-news-cat]').forEach(function (li) { li.hidden = f !== 'all' && li.getAttribute('data-news-cat') !== f; });
    });
  });

  /* price-alert signup: POST /api/subscribe (Cloudflare D1), result shown in place, no reload */
  document.querySelectorAll("form[data-signup]").forEach(function (form) {
    var msg = (form.parentNode && form.parentNode.querySelector(".msg")) || null;
    var btn = form.querySelector('button[type="submit"]');
    function say(text, ok, link) {
      if (!msg) return;
      msg.textContent = text;
      msg.setAttribute("data-state", ok ? "ok" : "err");
      if (link) { msg.appendChild(document.createTextNode(" ")); var a = document.createElement("a"); a.href = link; a.textContent = "Unsubscribe link (save it)"; msg.appendChild(a); }
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = form.elements;
      var email = (f.email.value || "").trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { say("Please enter a valid email address.", false); f.email.focus(); return; }
      if (!f.consent.checked) { say("Please tick the box to agree that we store your email for price alerts.", false); f.consent.focus(); return; }
      var body = { email: email, consent: true, source: location.pathname, company_website: f.company_website ? f.company_website.value : "" };
      if (f.tool) body.tools = [f.tool.value];
      if (f.topic) body.topic = f.topic.value;
      if (btn) { btn.disabled = true; btn.setAttribute("aria-busy", "true"); }
      say("Saving…", true);
      fetch("/api/subscribe", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }).then(function (d) { return { s: r.status, d: d }; }); })
        .then(function (x) {
          if (x.d && x.d.ok) {
            form.reset();
            say("You’re on the list. We’ll email you when tracked prices change.", true, x.d.unsubscribe);
          } else say((x.d && x.d.message) || "Could not save your email. Please try again later.", false);
        })
        .catch(function () { say("Could not reach the server. Please check your connection and try again.", false); })
        .then(function () { if (btn) { btn.disabled = false; btn.removeAttribute("aria-busy"); } });
    });
  });
})();

  /* header dropdowns: click, hover (desktop), keyboard, Escape; links are in the HTML and open via :hover/:focus-within without JS */
  (function () {
    var dds = Array.prototype.slice.call(document.querySelectorAll("[data-dd]"));
    if (!dds.length) return;
    var hoverable = window.matchMedia("(hover: hover)");
    function setOpen(dd, open) {
      var btn = dd.querySelector("[data-dd-btn]");
      if (open) { dd.setAttribute("data-open", ""); dd.removeAttribute("data-dismissed"); }
      else dd.removeAttribute("data-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    }
    function closeAll(except) { dds.forEach(function (d) { if (d !== except) setOpen(d, false); }); }
    function visible(dd) {
      var p = dd.querySelector(".dd-panel");
      return p && getComputedStyle(p).display !== "none";
    }
    dds.forEach(function (dd) {
      var btn = dd.querySelector("[data-dd-btn]");
      var timer;
      btn.addEventListener("click", function () {
        /* a panel shown only by hover counts as closed, so a click pins it open instead of closing it */
        var isOpen = dd.hasAttribute("data-open") || (visible(dd) && !dd.hasAttribute("data-dismissed") && !dd.matches(":hover"));
        closeAll(dd);
        if (isOpen) { setOpen(dd, false); dd.setAttribute("data-dismissed", ""); if (dd.contains(document.activeElement) && document.activeElement !== btn) btn.focus(); }
        else { dd.removeAttribute("data-dismissed"); setOpen(dd, true); }
      });
      dd.addEventListener("mouseenter", function () {
        if (!hoverable.matches) return;
        clearTimeout(timer);
        closeAll(dd);
        dd.removeAttribute("data-dismissed");
        btn.setAttribute("aria-expanded", "true");
      });
      dd.addEventListener("mouseleave", function () {
        if (!hoverable.matches) return;
        timer = setTimeout(function () {
          if (!dd.contains(document.activeElement)) setOpen(dd, false);
          else btn.setAttribute("aria-expanded", dd.hasAttribute("data-open") ? "true" : "false");
          if (!dd.contains(document.activeElement)) btn.setAttribute("aria-expanded", "false");
        }, 120);
      });
      dd.addEventListener("focusin", function (e) { if (e.target !== btn) dd.removeAttribute("data-dismissed"); if (!dd.hasAttribute("data-dismissed")) btn.setAttribute("aria-expanded", "true"); });
      dd.addEventListener("focusout", function (e) {
        if (!dd.contains(e.relatedTarget)) { setOpen(dd, false); dd.removeAttribute("data-dismissed"); }
      });
      dd.addEventListener("keydown", function (e) {
        if (e.key === "Escape") {
          if (!visible(dd)) return;
          e.preventDefault();
          setOpen(dd, false);
          dd.setAttribute("data-dismissed", "");
          btn.focus();
        } else if (e.key === "ArrowDown" && e.target === btn) {
          e.preventDefault();
          dd.removeAttribute("data-dismissed");
          setOpen(dd, true);
          var first = dd.querySelector(".dd-panel a");
          if (first) first.focus();
        }
      });
    });
    document.addEventListener("click", function (e) {
      dds.forEach(function (dd) { if (!dd.contains(e.target)) { setOpen(dd, false); dd.removeAttribute("data-dismissed"); } });
    });
    /* mobile menu: close on Escape */
    var menu = document.querySelector("details.menu");
    if (menu) document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
    });
  })();
