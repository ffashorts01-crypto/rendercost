(function () {
  var root = document.getElementById("bp");
  if (!root) return;
  var $ = function (id) { return document.getElementById(id); };
  var catEl = $("bp-cat"), budEl = $("bp-budget"), needEl = $("bp-need"), outEl = $("bp-out"), outF = $("bp-out-f");
  var sumEl = $("bp-sum"), resEl = $("bp-res"), fxEl = $("bp-fx");
  var data = null, G = {}, limit = { fit: 20, no: 15 };
  var sel = document.querySelector("[data-cur-select]");
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function num(v) { return v >= 1 ? v.toFixed(2) : v >= 0.1 ? v.toFixed(3) : v.toFixed(4); }
  function usd(v, pre) { var s = num(v).replace(/(\.\d*?[1-9])0+$/, "$1").replace(/\.0+$/, ""); return '<span data-usd="' + v + '">' + (pre || "") + "$" + s + "</span>"; }
  function n(v) { return v >= 100 ? Math.round(v).toLocaleString("en-US") : v >= 10 ? (Math.round(v * 10) / 10).toLocaleString("en-US") : (Math.round(v * 100) / 100).toLocaleString("en-US"); }
  function link(u, t) { return '<a href="' + esc(u) + '" rel="nofollow noopener" target="_blank">' + esc(t) + "</a>"; }
  function cur() { return sel ? sel.value : "USD"; }
  function rate() { if (!sel || cur() === "USD") return 1; var r = parseFloat(sel.getAttribute(cur() === "EUR" ? "data-eur" : "data-gbp")); return r > 0 ? r : 1; }
  var SYM = { USD: "$", EUR: "€", GBP: "£" };

  function params() { return new URLSearchParams(location.search); }
  function writeUrl() {
    var p = new URLSearchParams();
    p.set("cat", catEl.value); p.set("b", budEl.value); p.set("n", needEl.value);
    if (catEl.value === "llm") p.set("o", outEl.value);
    if (cur() !== "USD") p.set("c", cur());
    history.replaceState(null, "", location.pathname + "?" + p.toString());
  }

  function render() {
    if (!data) return;
    var g = G[catEl.value], r = rate(), c = cur();
    var budget = parseFloat(budEl.value) || 0, need = parseFloat(needEl.value) || 0, out = parseFloat(outEl.value) || 0;
    var bUsd = budget / r;
    $("bp-budget-l").textContent = "Monthly budget (" + c + ")";
    $("bp-need-l").textContent = g.needLabel;
    outF.hidden = g.id !== "llm";
    fxEl.textContent = c === "USD" ? "" : "≈ $" + num(bUsd) + " at the ECB reference rate of " + sel.getAttribute("data-date") + " (1 USD = " + r.toFixed(4) + " " + c + "). Vendors bill in USD; results below are approximate conversions.";
    var fit = [], no = [];
    if (g.id === "llm") {
      data.llm.forEach(function (m) {
        var cost = need * m.input + out * m.output;
        var o = { m: m, cost: cost };
        (cost <= bUsd ? fit : no).push(o);
      });
      fit.sort(function (a, b) { return a.cost - b.cost; }); no.sort(function (a, b) { return a.cost - b.cost; });
      sumEl.innerHTML = need + out > 0 ? "<strong>" + fit.length + " of " + data.llm.length + " models</strong> handle " + n(need) + "M input and " + n(out) + "M output tokens per month within your budget." + (fit.length ? " Cheapest: <strong>" + esc(fit[0].m.n) + "</strong> at " + usd(fit[0].cost) + " per month." : "") : "Enter your monthly token volume.";
      var th = "<tr><th>Model</th><th class=\"num\">Cost / month</th><th class=\"num\">Input / 1M</th><th class=\"num\">Output / 1M</th><th>Context</th><th>Checked</th><th>Source</th></tr>";
      var rowH = function (o, why) { var m = o.m; return "<tr><td><a href=\"" + esc(m.page) + "\">" + esc(m.n) + '</a><div class="mut cmp-sub">' + esc(m.prov) + "</div></td><td class=\"num\"><strong>" + usd(o.cost) + "</strong>" + (why ? '<div class="mut cmp-sub">' + why + "</div>" : "") + "</td><td class=\"num\">" + usd(m.input) + "</td><td class=\"num\">" + usd(m.output) + "</td><td>" + (m.ctx ? (m.ctx >= 1e6 ? +(m.ctx / 1e6).toFixed(2) + "M" : Math.round(m.ctx / 1000) + "K") : "—") + "</td><td>" + esc(m.chk) + "</td><td>" + link(m.src, "Vendor page ↗") + "</td></tr>"; };
      resEl.innerHTML = section("Fits your budget", fit.length, th, fit.slice(0, limit.fit).map(function (o) { return rowH(o); }), fit.length > limit.fit ? "fit" : null) +
        section("Over budget at this volume", no.length, th, no.slice(0, limit.no).map(function (o) { return rowH(o, "over by " + usd(o.cost - bUsd)); }), no.length > limit.no ? "no" : null) +
        '<p class="mut">Cost = input tokens × input price + output tokens × output price, with no caching or batch discount. Prices per 1M tokens from official pages (checked ' + esc(data.llm_checked) + ").</p>";
      return;
    }
    var rows = data.rows.filter(function (x) { return x.g === g.id; });
    rows.forEach(function (x) {
      if (x.api) { var cost = x.value * need; (cost <= bUsd ? fit : no).push({ x: x, cost: cost, why: "API: " + usd(cost) + " at your volume, over budget" }); }
      else {
        var p = x.plan.price, cov = x.inc >= need - 1e-9, ok = p <= bUsd;
        if (cov && ok) fit.push({ x: x, cost: p });
        else no.push({ x: x, cost: p, why: !ok ? "Plan costs " + usd(p) + "/mo, above your budget" : "Includes about " + n(x.inc) + " " + g.unitPlural + "/mo, you need " + n(need) });
      }
    });
    fit.sort(function (a, b) { return a.cost - b.cost || a.x.value - b.x.value; });
    no.sort(function (a, b) { return a.cost - b.cost; });
    var cheapest = fit[0];
    sumEl.innerHTML = need > 0 ? "<strong>" + fit.length + " of " + rows.length + " priced options</strong> cover " + n(need) + " " + esc(need === 1 ? g.unitName : g.unitPlural) + " per month within your budget." + (cheapest ? " Cheapest: <strong>" + esc(cheapest.x.n) + "</strong> (" + esc(cheapest.x.label) + ") at " + usd(cheapest.cost) + " per month." : " Nothing in our data covers this volume at this budget: try a lower volume or a higher budget.") : "Enter the volume you need.";
    var head = "<tr><th>Tool</th><th>Model / plan</th><th class=\"num\">Cost to cover</th><th class=\"num\">Cost per " + esc(g.unitName) + "</th><th class=\"num\">Included / month</th><th>Checked</th><th>Source</th></tr>";
    var rowX = function (o, why) {
      var x = o.x;
      return "<tr><td><a href=\"" + esc(x.page) + "\">" + esc(x.n) + "</a></td><td>" + esc(x.label) + '<br><span class="badge ' + (x.api ? "b-api\">API" : "b-plan\">Plan") + "</span>" + (x.plan && x.plan.billing === "annual" ? ' <span class="mut cmp-sub">billed annually, monthly equivalent</span>' : "") + "</td>" +
        "<td class=\"num\"><strong>" + usd(o.cost) + "</strong><div class=\"mut cmp-sub\">" + (x.api ? "API rate × your volume" : "plan price / month") + (why ? "<br>" + why : "") + "</div></td>" +
        "<td class=\"num\">" + usd(x.value, x.approx ? "~" : "") + (x.pm ? '<div class="mut cmp-sub">≈ ' + usd(x.pm) + "/min</div>" : "") + "</td>" +
        "<td class=\"num\">" + (x.api ? '<span class="mut">pay as you go</span>' : esc(n(x.inc))) + "</td><td>" + esc(x.chk) + "</td><td>" + link(x.src, "Vendor page ↗") + "</td></tr>";
    };
    var html = section("Covers your volume within budget", fit.length, head, fit.slice(0, limit.fit).map(function (o) { return rowX(o); }), fit.length > limit.fit ? "fit" : null);
    html += section("Cannot cover your volume or budget", no.length, head, no.slice(0, limit.no).map(function (o) { return rowX(o, o.why); }), no.length > limit.no ? "no" : null);
    /* free plans and tools without a published unit cost */
    var tl = data.tools.filter(function (t) { return t.g === g.id; });
    var free = tl.filter(function (t) { return t.free; });
    if (free.length) html += "<h2>Free plans in this category</h2><ul>" + free.map(function (t) { return "<li><a href=\"" + esc(t.page) + "\">" + esc(t.n) + "</a>: " + esc(t.free) + ' <span class="mut">(checked ' + esc(t.chk) + ", " + link(t.src, "source") + ")</span></li>"; }).join("") + '</ul><p class="mut">Free plans come with small allowances and limits; compare them with your volume on the vendor page.</p>';
    var nou = tl.filter(function (t) { return !t.hasUnit && t.minPaid && t.minPaid <= bUsd; });
    if (nou.length) html += "<h2>Plans in budget with no published cost per unit</h2><p class=\"mut\">These plans fit your budget, but the vendor does not state a cost per " + esc(g.unitName) + ", so we cannot tell whether they cover your volume and we do not rank them.</p><ul>" + nou.map(function (t) { return "<li><a href=\"" + esc(t.page) + "\">" + esc(t.n) + "</a>: from " + usd(t.minPaid) + '/mo <span class="mut">(checked ' + esc(t.chk) + ", " + link(t.src, "source") + ")</span></li>"; }).join("") + "</ul>";
    resEl.innerHTML = html;
  }
  function section(title, count, head, rows, moreKey) {
    if (!count) return "<h2>" + esc(title) + '</h2><p class="mut">None.</p>';
    return "<h2>" + esc(title) + " (" + count + ")</h2>" + '<div class="scroll"><table><thead>' + head + "</thead><tbody>" + rows.join("") + "</tbody></table></div>" + (moreKey ? '<p><button class="btn btn-ghost" type="button" data-more="' + moreKey + '">Show all ' + count + "</button></p>" : "");
  }
  function update() { render(); writeUrl(); }

  resEl.addEventListener("click", function (e) { var b = e.target.closest("button[data-more]"); if (b) { limit[b.getAttribute("data-more")] = 9999; render(); } });
  [catEl, budEl, needEl, outEl].forEach(function (el) { el.addEventListener(el === catEl ? "change" : "input", function () { if (el === catEl) { var g = G[catEl.value]; needEl.value = g.need; needEl.step = g.step; limit = { fit: 20, no: 15 }; } update(); }); });
  if (sel) sel.addEventListener("change", function () { setTimeout(update, 0); });
  $("bp-copy").addEventListener("click", function () {
    var u = location.href, done = function () { $("bp-copied").textContent = "Link copied"; setTimeout(function () { $("bp-copied").textContent = ""; }, 1800); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(done, function () { window.prompt("Copy this link", u); }); else window.prompt("Copy this link", u);
  });

  fetch("/calculators/budget/data.json").then(function (r) { return r.json(); }).then(function (d) {
    data = d; d.groups.forEach(function (g) { G[g.id] = g; });
    catEl.innerHTML = d.groups.map(function (g) { return '<option value="' + esc(g.id) + '">' + esc(g.name) + "</option>"; }).join("");
    var p = params();
    if (p.get("c") && sel && (p.get("c") === "EUR" || p.get("c") === "GBP" || p.get("c") === "USD") && sel.value !== p.get("c")) { sel.value = p.get("c"); sel.dispatchEvent(new Event("change")); }
    if (p.get("cat") && G[p.get("cat")]) catEl.value = p.get("cat");
    var g = G[catEl.value];
    needEl.value = p.get("n") || g.need; needEl.step = g.step;
    if (p.get("b")) budEl.value = p.get("b");
    if (p.get("o")) outEl.value = p.get("o");
    render();
    if (p.toString()) writeUrl();
  }).catch(function () { resEl.innerHTML = '<p class="mut">Could not load the price data. Please reload the page.</p>'; });
})();
