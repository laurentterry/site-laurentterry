/* Google Analytics chargé uniquement après consentement (recommandations CNIL). */
(function () {
  var GA_ID = "G-WE1VGN0V7R", KEY = "lt-consent", MAX = 1000 * 60 * 60 * 24 * 395; // 13 mois
  function get() {
    try { var v = JSON.parse(localStorage.getItem(KEY)); if (v && Date.now() - v.t < MAX) return v.c; } catch (e) {}
    return null;
  }
  function set(c) { try { localStorage.setItem(KEY, JSON.stringify({ c: c, t: Date.now() })); } catch (e) {} }
  function loadGA() {
    if (window.__ltga) return; window.__ltga = true;
    var s = document.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID; document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date()); gtag("config", GA_ID, { anonymize_ip: true });
  }
  function clearGA() {
    document.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (/^_ga/.test(n)) ["", "." + location.hostname.replace(/^www\./, "")].forEach(function (d) {
        document.cookie = n + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : "");
      });
    });
  }
  function banner() {
    var b = document.getElementById("consent"); if (!b) return;
    b.hidden = false;
    b.querySelector("[data-c=yes]").onclick = function () { set("yes"); b.hidden = true; loadGA(); };
    b.querySelector("[data-c=no]").onclick = function () { set("no"); b.hidden = true; clearGA(); };
  }
  document.addEventListener("DOMContentLoaded", function () {
    var c = get();
    if (c === "yes") loadGA(); else if (c === null) banner();
    var m = document.getElementById("cookies"); if (m) m.onclick = function (e) { e.preventDefault(); banner(); };
  });
})();
