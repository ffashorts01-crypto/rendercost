(function () {
  /* Currency display: prices are rendered in USD (source of truth). This script only shows approximate
     EUR / GBP conversions at the ECB reference rate; the page HTML stays USD. */
  var sel = document.querySelector("[data-cur-select]");
  if (!sel) return;
  var DATE = sel.getAttribute("data-date");
  var CUR = {
    EUR: { sym: "\u20ac", rate: parseFloat(sel.getAttribute("data-eur")) },
    GBP: { sym: "\u00a3", rate: parseFloat(sel.getAttribute("data-gbp")) }
  };
  if (!(CUR.EUR.rate > 0) || !(CUR.GBP.rate > 0)) return;
  var KEY = "rc-cur", HINT = "rc-cur-hint";
  var root = document.documentElement;
  var main = document.getElementById("content");
  var bar = document.getElementById("cur-bar");
  var cur = "USD";
  var RE = /((?:~|\u2248)\s?)?(?<![A-Za-z0-9$])\$\s?(\d{1,3}(?:,\d{3})+|\d+)((?:\.\d+)?)(?![kKmMbB]\b)/g;
  var SKIP = "script,style,textarea,option,select,code,pre,.nocur,.cx,[data-usd]";

  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  function fmt(v, sym) {
    var s;
    if (v >= 1) s = v.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    else if (v >= 0.01) s = v.toFixed(v >= 0.1 ? 3 : 4).replace(/(\.\d\d\d*?)0+$/, "$1");
    else if (v > 0) s = v.toPrecision(2).indexOf("e") > -1 ? v.toFixed(8).replace(/0+$/, "") : v.toPrecision(2);
    else s = "0.00";
    return "\u2248\u00a0" + sym + s;
  }
  function title(usd, c) {
    var shown = "$" + String(usd);
    return "Approximate conversion from " + shown + " at the ECB reference rate of " + DATE + " (1 USD = " + CUR[c].rate.toFixed(4) + " " + c + "). The vendor bills in USD; this is not the vendor\u2019s own " + c + " price.";
  }
  function paint(el) {
    var usd = parseFloat(el.getAttribute("data-usd"));
    if (!isFinite(usd)) return;
    if (cur === "USD") { el.textContent = el.getAttribute("data-o"); el.removeAttribute("title"); return; }
    el.textContent = fmt(usd * CUR[cur].rate, CUR[cur].sym);
    el.setAttribute("title", title(usd, cur));
  }
  function wrapText(node) {
    var t = node.nodeValue;
    if (!t || t.indexOf("$") < 0) return;
    RE.lastIndex = 0;
    var m, last = 0, frag = null;
    while ((m = RE.exec(t))) {
      if (!frag) frag = document.createDocumentFragment();
      if (m.index > last) frag.appendChild(document.createTextNode(t.slice(last, m.index)));
      var sp = document.createElement("span");
      sp.className = "cx";
      sp.setAttribute("data-usd", m[2].replace(/,/g, "") + m[3]);
      sp.setAttribute("data-o", m[0]);
      sp.textContent = m[0];
      frag.appendChild(sp);
      last = m.index + m[0].length;
    }
    if (!frag) return;
    if (last < t.length) frag.appendChild(document.createTextNode(t.slice(last)));
    node.parentNode.replaceChild(frag, node);
  }
  function scan(rootEl) {
    if (rootEl.nodeType === 3) {
      if (!rootEl.parentElement || rootEl.parentElement.closest(SKIP)) return;
      wrapText(rootEl);
      return;
    }
    if (rootEl.nodeType !== 1 || rootEl.closest(SKIP)) {
      if (rootEl.nodeType === 1 && rootEl.matches("[data-usd]:not(.cx)")) mark(rootEl);
      return;
    }
    rootEl.querySelectorAll("[data-usd]:not(.cx)").forEach(mark);
    var w = document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        if (n.nodeValue.indexOf("$") < 0) return NodeFilter.FILTER_REJECT;
        return n.parentElement && n.parentElement.closest(SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [], n;
    while ((n = w.nextNode())) nodes.push(n);
    nodes.forEach(wrapText);
  }
  function mark(el) { /* element rendered server-side with a data-usd value */
    el.classList.add("cx");
    if (!el.hasAttribute("data-o")) el.setAttribute("data-o", el.textContent);
  }
  function paintAll() { document.querySelectorAll(".cx").forEach(paint); }

  var obs = main ? new MutationObserver(function (muts) {
    if (cur === "USD") return;
    obs.disconnect();
    muts.forEach(function (m) {
      m.addedNodes.forEach(function (n) { if (n.parentNode) { scan(n); } });
    });
    paintAll();
    observe();
  }) : null;
  function observe() { if (obs && main) obs.observe(main, { childList: true, subtree: true }); }

  function banner(mode) {
    if (!bar) return;
    if (mode === "converted") {
      bar.hidden = false;
      bar.innerHTML = "";
      var p = document.createElement("span");
      p.textContent = "Showing approximate " + cur + " amounts, converted from vendors\u2019 USD prices at the ECB reference rate of " + DATE + " (1 USD = " + CUR[cur].rate.toFixed(4) + " " + cur + (cur === "GBP" ? ", via the EUR cross rate" : "") + "). These are not the vendor\u2019s own " + cur + " prices; vendors bill in USD. ";
      var a = document.createElement("a"); a.href = "/methodology/#currency"; a.textContent = "How conversion works";
      var b = document.createElement("button"); b.type = "button"; b.textContent = "Show USD"; b.addEventListener("click", function () { apply("USD", true); });
      bar.appendChild(p); bar.appendChild(a); bar.appendChild(b);
    } else if (mode && mode.indexOf("suggest:") === 0) {
      var s = mode.slice(8);
      bar.hidden = false;
      bar.innerHTML = "";
      var t = document.createElement("span");
      t.textContent = "Prices are shown in USD, the currency vendors bill in. Show approximate " + s + " amounts instead?";
      var y = document.createElement("button"); y.type = "button"; y.textContent = "Show in " + s; y.addEventListener("click", function () { apply(s, true); });
      var no = document.createElement("button"); no.type = "button"; no.className = "ghost"; no.textContent = "No thanks"; no.addEventListener("click", function () { set(HINT, "no"); bar.hidden = true; });
      bar.appendChild(t); bar.appendChild(y); bar.appendChild(no);
    } else { bar.hidden = true; bar.innerHTML = ""; }
  }

  function apply(c, save) {
    if (c !== "EUR" && c !== "GBP") c = "USD";
    cur = c;
    sel.value = c;
    root.setAttribute("data-cur", c);
    if (save) set(KEY, c);
    if (c !== "USD" && main) { if (obs) obs.disconnect(); scan(main); }
    paintAll();
    banner(c === "USD" ? null : "converted");
    if (c !== "USD") observe();
  }

  sel.addEventListener("change", function () { apply(sel.value, true); });

  var stored = get(KEY);
  if (stored === "EUR" || stored === "GBP") apply(stored, false);
  else if (stored === "USD") sel.value = "USD";
  else if (get(HINT) !== "no") {
    /* suggest, never force */
    var langs = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    var EZ = "AT BE CY DE EE ES FI FR GR HR IE IT LT LU LV MT NL PT SI SK".split(" ");
    var EZL = { de: 1, fr: 1, it: 1, nl: 1, es: 1, fi: 1, el: 1, et: 1, lv: 1, lt: 1, sl: 1, sk: 1, mt: 1 };
    var sug = null, loc = String(langs[0] || ""), parts = loc.split("-"), reg = (parts[parts.length - 1] || "").toUpperCase();
    if (reg === "GB") sug = "GBP";
    else if (parts.length > 1 && EZ.indexOf(reg) > -1) sug = "EUR";
    else if (parts.length === 1 && EZL[parts[0].toLowerCase()]) sug = "EUR";
    if (sug) banner("suggest:" + sug);
  }
})();
