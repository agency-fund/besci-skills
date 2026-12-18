/* Google Analytics 4 for besci-skills.ai and docs.besci-skills.ai.

   One GA4 property covers both sites. The builders add this file only to production
   builds (scripts/build_site.py and docs-site/astro.config.mjs); scripts/check_sync.py
   keeps the docs site's copy (docs-site/public/analytics.js) identical to this one.

   - Consent. Visitors in the EEA, the UK, and Switzerland are not given analytics
     cookies until they agree: Google's consent mode sends only cookieless pings for
     them until then. Readers whose time zone is in Europe see a small banner to agree
     or decline. Everyone else is counted, and the privacy page says how to opt out.
     Ad storage and ad personalization are always denied; the site shows no ads.
   - Opting out. ?notrack=1 on any page stops this browser being counted on both sites,
     ?notrack=0 undoes it. Maintainers use it so they don't inflate the numbers.
   - Events. app.js and feedback.js call window.besciTrack(name, props); the adapter at
     the bottom sends those to GA4 as events.

   The choice and the opt-out are kept in first-party cookies on .besci-skills.ai, so
   they carry between the two sites. Neither identifies anyone. */
(function () {
  "use strict";

  var ID = "G-SRLC94VQXR";
  var host = location.hostname;
  var onSite = /(^|\.)besci-skills\.ai$/.test(host);
  var local = host === "localhost" || host === "127.0.0.1";
  // Production builds also answer on *.vercel.app addresses; count only the real domains.
  if (!onSite && !local) return;

  var YEAR = 60 * 60 * 24 * 365;
  function readCookie(name) {
    var m = document.cookie.match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
    return m ? decodeURIComponent(m[1]) : null;
  }
  function writeCookie(name, value, maxAge) {
    document.cookie = name + "=" + encodeURIComponent(value) + "; path=/; max-age=" + maxAge +
      "; SameSite=Lax" + (onSite ? "; domain=.besci-skills.ai; Secure" : "");
  }

  /* ---------- opt-out ---------- */
  var p = new URLSearchParams(location.search).get("notrack");
  if (p === "1") writeCookie("besci_notrack", "1", YEAR * 5);
  if (p === "0") writeCookie("besci_notrack", "", 0);
  var optedOut = readCookie("besci_notrack") === "1";
  try { if (localStorage.getItem("besci-notrack")) optedOut = true; } catch (e) { /* ignore */ }
  if (optedOut) { window["ga-disable-" + ID] = true; return; }

  /* ---------- consent defaults, then gtag ---------- */
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;

  var STRICT = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE",
    "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
    "IS", "LI", "NO", "GB", "CH"];
  var NO_ADS = { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" };
  function merge(a, b) { var o = {}, k; for (k in a) o[k] = a[k]; for (k in b) o[k] = b[k]; return o; }

  gtag("consent", "default", merge(NO_ADS, { analytics_storage: "denied", region: STRICT, wait_for_update: 500 }));
  gtag("consent", "default", merge(NO_ADS, { analytics_storage: "granted" }));
  var choice = readCookie("besci_consent");
  if (choice === "granted" || choice === "denied") gtag("consent", "update", { analytics_storage: choice });

  gtag("js", new Date());
  // Strip ?notrack= from the address GA records, like the Vercel script does.
  var loc;
  try { var u = new URL(location.href); u.searchParams.delete("notrack"); loc = u.toString(); } catch (e) { loc = location.href; }
  var config = { page_location: loc, allow_google_signals: false, allow_ad_personalization_signals: false };
  // Local test builds go to GA's DebugView. GA turns debug on whenever the key is present.
  if (local) config.debug_mode = true;
  gtag("config", ID, config);

  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
  document.head.appendChild(s);

  /* ---------- events from app.js and feedback.js ---------- */
  window.besciAnalytics = function (name, props) { gtag("event", name, props || {}); };

  /* ---------- consent banner for readers in Europe ---------- */
  var tz = "";
  try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) { /* ignore */ }
  var european = /^Europe\//.test(tz) || /^Atlantic\/(Reykjavik|Faroe|Canary|Madeira|Azores)$/.test(tz);
  if (choice || !european) return;

  var CSS =
    ".besci-consent{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;" +
    "padding:14px 16px;border-radius:12px;font:14px/1.45 system-ui,-apple-system,'Segoe UI',sans-serif;" +
    "background:#fff;color:#121212;border:1px solid #e2e2de;box-shadow:0 8px 28px rgb(0 0 0/.14);" +
    "display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center}" +
    "[data-theme=dark] .besci-consent{background:#1c1c1c;color:#ededed;border-color:#333}" +
    ".besci-consent p{margin:0;flex:1 1 260px}" +
    ".besci-consent a{color:inherit;text-decoration:underline}" +
    ".besci-consent .bc-actions{display:flex;gap:8px}" +
    ".besci-consent button{font:inherit;font-weight:600;padding:7px 14px;border-radius:999px;cursor:pointer;" +
    "border:1px solid currentColor;background:transparent;color:inherit}" +
    ".besci-consent button.bc-yes{background:#F1B505;border-color:#F1B505;color:#121212}" +
    ".besci-consent button:focus-visible{outline:2px solid #F1B505;outline-offset:2px}";

  function showBanner() {
    var style = document.createElement("style");
    style.textContent = CSS;
    document.head.appendChild(style);
    var box = document.createElement("div");
    box.className = "besci-consent";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Analytics cookies");
    box.innerHTML =
      '<p>May we count your visit with Google Analytics? It sets cookies so we can see which pages ' +
      'people read; we never use it for ads. <a href="https://docs.besci-skills.ai/use/privacy/">Privacy</a></p>' +
      '<div class="bc-actions"><button type="button" class="bc-no">No thanks</button>' +
      '<button type="button" class="bc-yes">Allow</button></div>';
    function decide(value) {
      writeCookie("besci_consent", value, YEAR);
      gtag("consent", "update", { analytics_storage: value });
      box.parentNode.removeChild(box);
    }
    box.querySelector(".bc-yes").addEventListener("click", function () { decide("granted"); });
    box.querySelector(".bc-no").addEventListener("click", function () { decide("denied"); });
    document.body.appendChild(box);
  }
  if (document.body) showBanner();
  else document.addEventListener("DOMContentLoaded", showBanner);
})();
