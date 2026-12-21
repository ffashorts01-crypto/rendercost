(function () {
  var root = document.getElementById("cmp");
  if (!root) return;
  var MAX = 4;
  var q = document.getElementById("cmp-q"), listEl = document.getElementById("cmp-list"), chipsEl = document.getElementById("cmp-chips");
  var noteEl = document.getElementById("cmp-note"), outEl = document.getElementById("cmp-out");
  var copyBtn = document.getElementById("cmp-copy"), clearBtn = document.getElementById("cmp-clear");
  var data = null, byId = {}, sel = [];

  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function num(v) { return v >= 10 ? v.toFixed(2) : v >= 1 ? v.toFixed(2) : v >= 0.1 ? v.toFixed(3) : v.toFixed(4); }
  function usd(v, pre) { var s = num(v).replace(/(\.\d*?[1-9])0+$/, "$1").replace(/\.0+$/, ""); return '<span data-usd="' + v + '">' + (pre || "") + "$" + s + "</span>"; }
  function money(v, cur) { return cur === "USD" ? usd(v) : esc(cur) + " " + esc(num(v)); }
  function link(url, text) { return '<a href="' + esc(url) + '" rel="nofollow noopener" target="_blank">' + esc(text) + "</a>"; }
  var NP = '<span class="mut">Not published by vendor</span>', NA = '<span class="mut">—</span>';
  function miss(it) { return '<span class="mut">' + esc(it.miss) + "</span>"; }
  var BILL = { monthly: "/mo", annual: "/mo billed annually", yearly: "/mo billed annually", one_time: " one-time", trial: " trial", usage: "" };

  /* ---------- selection <-> URL ---------- */
  function readUrl() {
    var p = new URLSearchParams(location.search).get("tools");
    if (!p) return [];
    return p.split(",").map(function (s) { return s.trim(); }).filter(function (s, i, a) { return byId[s] && a.indexOf(s) === i; }).slice(0, MAX);
  }
  function writeUrl() {
    var u = location.pathname + (sel.length ? "?tools=" + sel.join(",") : "");
    history.replaceState(null, "", u);
    var robots = document.querySelectorAll('meta[name="robots"],meta[name="googlebot"]');
    robots.forEach(function (m) { m.setAttribute("content", sel.length ? "noindex, follow" : m.getAttribute("data-orig") || m.getAttribute("content")); });
  }
  document.querySelectorAll('meta[name="robots"],meta[name="googlebot"]').forEach(function (m) { m.setAttribute("data-orig", m.getAttribute("content")); });

  /* ---------- picker ---------- */
  function renderList() {
    var term = q.value.trim().toLowerCase();
    var cats = {}, order = [];
    data.items.forEach(function (it) {
      var hay = (it.name + " " + it.catName + " " + it.sub).toLowerCase();
      if (term && hay.indexOf(term) < 0) return;
      if (!cats[it.catName]) { cats[it.catName] = []; order.push(it.catName); }
      cats[it.catName].push(it);
    });
    var firstCat = sel.length ? byId[sel[0]].catName : null;
    var html = "";
    order.forEach(function (c) {
      html += '<div class="cmp-grp"><h3>' + esc(c) + "</h3><div class=\"cmp-opts\">";
      cats[c].forEach(function (it) {
        var on = sel.indexOf(it.id) > -1, full = sel.length >= MAX && !on;
        var other = firstCat && it.catName !== firstCat && !on;
        html += '<button type="button" class="cmp-opt' + (on ? " on" : "") + (other ? " other" : "") + '" data-id="' + esc(it.id) + '" aria-pressed="' + (on ? "true" : "false") + '"' + (full ? " disabled" : "") + ">" + esc(it.name) + (on ? " ✓" : "") + "</button>";
      });
      html += "</div></div>";
    });
    listEl.innerHTML = html || '<p class="mut">No tool matches “' + esc(q.value) + "”.</p>";
  }
  function renderChips() {
    chipsEl.innerHTML = sel.map(function (id) { var it = byId[id]; return '<span class="cmp-chip">' + esc(it.name) + ' <button type="button" data-rm="' + esc(id) + '" aria-label="Remove ' + esc(it.name) + '">×</button></span>'; }).join("");
    copyBtn.hidden = clearBtn.hidden = sel.length === 0;
  }

  /* ---------- table ---------- */
  function planLine(p) {
    var price = p.price === 0 ? "Free" : money(p.price, p.currency) + (BILL[p.billing] != null ? BILL[p.billing] : " / " + esc(p.billing));
    var extra = p.credits ? ' <span class="mut">· ' + esc(p.credits.toLocaleString("en-US")) + " " + esc(p.credit_unit || "credits") + "/mo</span>" : "";
    var promo = p.promo_price != null ? ' <span class="mut">· promo ' + money(p.promo_price, p.currency) + (p.promo_ends ? " until " + esc(p.promo_ends) : "") + "</span>" : "";
    return "<div>" + esc(p.name) + ": " + price + extra + promo + "</div>";
  }
  function row(label, cells, cls) { return '<tr' + (cls ? ' class="' + cls + '"' : "") + '><th scope="row">' + label + "</th>" + cells.map(function (c) { return "<td>" + c + "</td>"; }).join("") + "</tr>"; }
  function bestIdx(vals) {
    var v = vals.filter(function (x) { return x != null; });
    if (v.length < 2) return -1;
    var m = Math.min.apply(null, v);
    return vals.indexOf(m);
  }
  function bestRow(label, vals, cells) {
    var b = bestIdx(vals);
    return '<tr><th scope="row">' + label + "</th>" + cells.map(function (c, i) { return "<td" + (i === b ? ' class="best"' : "") + ">" + c + (i === b ? ' <span class="badge b-best">Lowest</span>' : "") + "</td>"; }).join("") + "</tr>";
  }
  function build() {
    var items = sel.map(function (id) { return byId[id]; });
    if (items.length < 2) {
      outEl.innerHTML = '<p class="mut cmp-empty">' + (items.length ? "Add at least one more tool to compare." : "Choose two to four tools above. Your selection is saved in the page link, so you can share it.") + "</p>";
      noteEl.hidden = true; return;
    }
    var cats = {}; items.forEach(function (i) { cats[i.catName] = 1; });
    var catNames = Object.keys(cats);
    if (catNames.length > 1) {
      noteEl.hidden = false;
      noteEl.textContent = "You mixed categories (" + catNames.join(", ") + "). Unit costs measure different things (for example per second of video versus per image or per 1M tokens), so each unit has its own row and the figures are not directly comparable. Comparing tools from one category is recommended.";
    } else noteEl.hidden = true;

    var head = "<tr><th scope=\"col\"><span class=\"sr-only\">Attribute</span></th>" + items.map(function (it) { return '<th scope="col"><a href="' + esc(it.page) + '">' + esc(it.name) + '</a><div class="mut cmp-sub">' + esc(it.catName) + " · " + esc(it.sub) + "</div></th>"; }).join("") + "</tr>";
    var rows = [];
    rows.push(row("Data status", items.map(function (it) { return it.kind === "llm" ? "Official API pricing page" : esc(it.statusLabel) + (it.underReview ? ' <span class="mut">(some figures under review, not shown)</span>' : ""); })));
    rows.push(row("Free plan", items.map(function (it) { return it.kind === "llm" ? NA : it.free === true ? "Yes" : it.free === false ? "No free plan seen" : miss(it); })));
    rows.push(row("Plans", items.map(function (it) {
      if (it.kind === "llm") return '<span class="mut">Pay per token (see rows below)</span>';
      return it.plans.length ? it.plans.map(planLine).join("") : miss(it);
    })));
    rows.push(bestRow("Cheapest paid plan / month", items.map(function (it) { return it.kind === "tool" && it.minPaid ? it.minPaid : null; }), items.map(function (it) { return it.kind === "llm" ? NA : it.minPaid ? "from " + usd(it.minPaid) + "/mo" : (it.plans.length ? '<span class="mut">No paid plan listed</span>' : miss(it)); })));
    /* unit rows: every unit that at least one selected tool publishes */
    data.units.forEach(function (u) {
      var any = items.some(function (it) { return it.kind === "tool" && it.units[u]; });
      if (!any) return;
      var vals = items.map(function (it) { return it.kind === "tool" && it.units[u] ? it.units[u].value : null; });
      var lab = (data.unitLabels[u] || u).replace(/^\//, "").trim();
      rows.push(bestRow("Lowest verified cost per " + esc(lab.replace(/^of /, "")), vals, items.map(function (it) {
        if (it.kind === "llm") return NA;
        var x = it.units[u];
        if (!x) return it.unitCats.indexOf(u) > -1 ? NP : NA;
        return usd(x.value, x.approx ? "~" : "") + '<div class="mut cmp-sub">' + esc(x.label) + (x.api ? " (API)" : " (plan)") + (x.per_minute && u === "video_second" ? " · " + usd(x.per_minute, "~") + "/min" : "") + "</div>";
      })));
    });
    if (items.some(function (it) { return it.kind === "llm"; })) {
      [["input", "Input price per 1M tokens"], ["output", "Output price per 1M tokens"], ["cached", "Cached input per 1M tokens"]].forEach(function (d) {
        var vals = items.map(function (it) { return it.kind === "llm" && it[d[0]] != null ? it[d[0]] : null; });
        rows.push(bestRow(d[1], vals, items.map(function (it) { return it.kind !== "llm" ? NA : it[d[0]] != null ? usd(it[d[0]]) : NP; })));
      });
      rows.push(row("Context window", items.map(function (it) { return it.kind !== "llm" ? NA : it.context ? esc(it.context >= 1e6 ? +(it.context / 1e6).toFixed(2) + "M tokens" : Math.round(it.context / 1000) + "K tokens") : NP; })));
    }
    rows.push(row("Key limits", items.map(function (it) {
      if (it.kind === "llm") return it.tier ? "<div>" + esc(it.tier) + "</div>" : NA;
      return it.limits.length ? it.limits.map(function (l) { return "<div class=\"cmp-lim\">" + esc(l.text) + "</div>"; }).join("") : '<span class="mut">None confirmed on the vendor page</span>';
    })));
    rows.push(row("Last verified", items.map(function (it) { return "<strong>" + esc(it.checked) + "</strong>"; })));
    rows.push(row("Sources", items.map(function (it) { return link(it.source, "Vendor page ↗") + '<br><a href="' + esc(it.page) + '">Full pricing on RenderCost →</a>'; })));
    outEl.innerHTML = '<div class="scroll cmp-scroll"><table class="cmp-table"><thead>' + head + "</thead><tbody>" + rows.join("") + "</tbody></table></div>" +
      '<p class="mut cmp-foot">Prices in USD from each vendor’s page on the date shown. Switch the header currency for approximate EUR or GBP conversions. Always confirm at checkout.</p>';
  }

  function refresh() { renderChips(); renderList(); build(); writeUrl(); }
  function toggle(id) {
    var i = sel.indexOf(id);
    if (i > -1) sel.splice(i, 1); else if (sel.length < MAX) sel.push(id);
    refresh();
  }
  listEl.addEventListener("click", function (e) { var b = e.target.closest("button[data-id]"); if (b && !b.disabled) toggle(b.getAttribute("data-id")); });
  chipsEl.addEventListener("click", function (e) { var b = e.target.closest("button[data-rm]"); if (b) toggle(b.getAttribute("data-rm")); });
  q.addEventListener("input", renderList);
  clearBtn.addEventListener("click", function () { sel = []; refresh(); });
  copyBtn.addEventListener("click", function () {
    var url = location.href, done = function () { var t = copyBtn.textContent; copyBtn.textContent = "Link copied"; setTimeout(function () { copyBtn.textContent = "Copy link"; }, 1800); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { window.prompt("Copy this link", url); });
    else { var ta = document.createElement("textarea"); ta.value = url; document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); done(); } catch (e) { window.prompt("Copy this link", url); } document.body.removeChild(ta); }
  });
  window.addEventListener("popstate", function () { sel = readUrl(); refresh(); });

  fetch("/compare/tools.json").then(function (r) { return r.json(); }).then(function (d) {
    data = d; d.items.forEach(function (it) { byId[it.id] = it; });
    sel = readUrl(); refresh();
  }).catch(function () { listEl.innerHTML = '<p class="mut">Could not load the tool list. Please reload the page.</p>'; });
})();
