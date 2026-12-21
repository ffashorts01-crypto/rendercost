/* RenderCost embed. Usage:
   <script async src="https://rendercost.com/embed/widget.js" data-tool="runway"></script>   (or data-category="video|voice|image|music|stt|coding|3d|llm"; optional data-theme="light|dark")
   Inserts a sandboxed iframe with verified prices and a backlink. No cookies, no tracking. */
(function () {
  var s = document.currentScript; if (!s) return;
  var base = s.src.replace(/\/embed\/widget\.js.*$/, "");
  var tool = s.getAttribute("data-tool"), cat = s.getAttribute("data-category");
  if (!tool && !cat) return;
  var path = tool ? "/embed/w/tool/" + encodeURIComponent(tool) + "/" : "/embed/w/category/" + encodeURIComponent(cat) + "/";
  var th = s.getAttribute("data-theme"); if (th === "light" || th === "dark") path += "?theme=" + th;
  var f = document.createElement("iframe");
  f.src = base + path; f.loading = "lazy"; f.width = "100%"; f.height = "260"; f.style.cssText = "border:0;max-width:520px;width:100%;color-scheme:normal";
  f.title = "AI price data from RenderCost"; f.setAttribute("sandbox", "allow-scripts allow-popups allow-popups-to-escape-sandbox");
  f.referrerPolicy = "strict-origin-when-cross-origin";
  s.parentNode.insertBefore(f, s);
  window.addEventListener("message", function (e) {
    if (e.source !== f.contentWindow || !e.data || e.data.rendercost !== "height") return;
    var h = parseInt(e.data.h, 10); if (h > 60 && h < 1200) f.height = String(h);
  });
})();
