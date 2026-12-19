// Checklist state lives in localStorage: { "<card uid>": true }. Uids never change, even if a card file is renamed.
// Sharing encodes the state into the URL (one bit per card uid), so no server is involved.
// The last HISTORY_MAX states are kept as snapshots that can be restored or shared.
(function () {
  var KEY = "pinnace-checklist-v2";
  var HISTORY_KEY = KEY + ":history";
  var HISTORY_MAX = 10;

  function read(key, fallback) {
    try { return JSON.parse(localStorage.getItem(key)) || fallback; } catch (e) { return fallback; }
  }
  function write(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* storage unavailable */ }
  }
  function ids(s) { return Object.keys(s).filter(function (k) { return s[k]; }).sort(); }
  function same(a, b) { return ids(a).join() === ids(b).join(); }

  // A ticked card that was later folded into another card stays ticked (see content/merged-cards.csv).
  function migrate(s) {
    var merged = window.MERGED_UIDS || {};
    Object.keys(merged).forEach(function (old) {
      if (s[old]) { s[merged[old]] = true; delete s[old]; }
    });
    return s;
  }

  var state = migrate(read(KEY, {}));
  var viewing = null; // a shared list being viewed read-only: { state, label }

  // ---------------------------------------------------------------- history

  function history() {
    var h = read(HISTORY_KEY, []);
    h.forEach(function (e) { migrate(e.state); });
    return h;
  }

  function snapshot(reason) {
    var h = history();
    if (h.length && same(h[0].state, state)) return;
    h.unshift({ t: new Date().toISOString(), reason: reason, state: Object.assign({}, state) });
    write(HISTORY_KEY, h.slice(0, HISTORY_MAX));
  }

  // Snapshot the previous state the first time it changes in each visit.
  function snapshotOncePerVisit() {
    try {
      if (sessionStorage.getItem(KEY + ":snap")) return;
      sessionStorage.setItem(KEY + ":snap", "1");
    } catch (e) { /* no session storage: snapshot every change instead */ }
    snapshot("Before changes on " + new Date().toLocaleDateString());
  }

  function replaceState(next, reason) {
    snapshot(reason);
    state = next;
    write(KEY, state);
  }

  // ---------------------------------------------------------------- share links

  function b64url(bytes) {
    var s = "";
    bytes.forEach(function (b) { s += String.fromCharCode(b); });
    return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function unb64url(str) {
    var s = atob(str.replace(/-/g, "+").replace(/_/g, "/"));
    var out = new Uint8Array(s.length);
    for (var i = 0; i < s.length; i++) out[i] = s.charCodeAt(i);
    return out;
  }
  function encode(s) {
    var max = 0;
    window.CARDS.forEach(function (c) { if (s[c.uid] && c.uid > max) max = c.uid; });
    var bytes = new Uint8Array(Math.ceil((max + 1) / 8));
    window.CARDS.forEach(function (c) { if (s[c.uid]) bytes[c.uid >> 3] |= 1 << (c.uid & 7); });
    return "v1." + b64url(bytes);
  }
  function decode(code) {
    var m = /^v1\.([A-Za-z0-9_-]*)$/.exec(code || "");
    if (!m) return null;
    var bytes = unb64url(m[1]), s = {};
    window.CARDS.forEach(function (c) {
      if ((bytes[c.uid >> 3] || 0) & (1 << (c.uid & 7))) s[c.uid] = true;
    });
    Object.keys(window.MERGED_UIDS || {}).forEach(function (old) {
      if ((bytes[old >> 3] || 0) & (1 << (old & 7))) s[window.MERGED_UIDS[old]] = true;
    });
    return s;
  }
  function shareUrl(s, label) {
    var url = location.href.split("#")[0] + "#list=" + encode(s);
    return label ? url + "&from=" + encodeURIComponent(label) : url;
  }
  function parseHash() {
    var p = {};
    location.hash.replace(/^#/, "").split("&").forEach(function (kv) {
      var i = kv.indexOf("=");
      if (i > 0) p[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1));
    });
    return p;
  }

  // ---------------------------------------------------------------- shared UI

  function current() { return viewing ? viewing.state : state; }

  function refresh() {
    var s = current();
    document.querySelectorAll("[data-have]").forEach(function (box) {
      box.checked = !!s[box.dataset.have];
      box.disabled = !!viewing;
      var tile = box.closest(".tile");
      if (tile) tile.classList.toggle("is-have", box.checked);
    });
    document.querySelectorAll("[data-count-have]").forEach(function (el) {
      var list = el.dataset.countHave.split(" ").filter(Boolean);
      el.textContent = list.filter(function (id) { return s[id]; }).length;
    });
    var hc = document.getElementById("have-count");
    if (hc) hc.textContent = ids(s).length;
  }

  document.addEventListener("change", function (ev) {
    var id = ev.target.dataset && ev.target.dataset.have;
    if (!id || viewing) return;
    snapshotOncePerVisit();
    if (ev.target.checked) state[id] = true; else delete state[id];
    write(KEY, state);
    sync.soon();
    refresh();
    if (window.CARDS && document.getElementById("show").value !== "all") renderChecklist();
  });

  // Simple table filter for the players list.
  document.querySelectorAll("[data-filter]").forEach(function (input) {
    var rows = document.querySelectorAll(input.dataset.filter + " tbody tr");
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      rows.forEach(function (r) { r.hidden = q && r.dataset.search.indexOf(q) < 0; });
    });
  });

  // ---------------------------------------------------------------- checklist page

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function $(id) { return document.getElementById(id); }

  function renderChecklist() {
    var s = current();
    var order = $("order").value, show = $("show").value;
    var cards = window.CARDS.filter(function (c) { return show === "all" || (show === "have") === !!s[c.uid]; });
    var groups = {}, keys = [];
    function add(k, c) { if (!groups[k]) { groups[k] = []; keys.push(k); } groups[k].push(c); }
    if (order === "team") {
      cards.slice().sort(function (a, b) { return a.team.localeCompare(b.team) || a.n - b.n; })
        .forEach(function (c) { add(c.team, c); });
    } else if (order === "surname") {
      cards.slice().sort(function (a, b) { return a.sur.localeCompare(b.sur) || a.first.localeCompare(b.first); })
        .forEach(function (c) { add(c.sur.charAt(0).toUpperCase(), c); });
    } else {
      cards.slice().sort(function (a, b) { return a.n - b.n; }).forEach(function (c) { add("All cards by number", c); });
    }
    $("checklist").innerHTML = keys.map(function (k) {
      return '<section class="cl-group"><h2>' + esc(k) + ' <small>(' + groups[k].length + ')</small></h2><ul class="cl">' +
        groups[k].map(function (c) {
          return '<li><input type="checkbox" data-have="' + c.uid + '" aria-label="Have ' + esc(c.name) + '">' +
            '<span class="cn">' + c.n + '</span><a href="players/' + c.id + '.html">' + esc(c.name) + '</a>' +
            (order === "team" ? "" : ' <span class="ct">' + esc(c.team) + '</span>') + '</li>';
        }).join("") + "</ul></section>";
    }).join("") || "<p>No cards to show.</p>";
    refresh();
  }

  function renderBanner() {
    var b = $("viewing");
    b.hidden = !viewing;
    document.body.classList.toggle("is-viewing", !!viewing);
    if (!viewing) return;
    $("viewing-label").textContent = viewing.label ? "“" + viewing.label + "”" : "a shared list";
    $("viewing-count").textContent = ids(viewing.state).length;
  }

  function renderHistory() {
    var h = history();
    $("history-list").innerHTML = h.length ? h.map(function (e, i) {
      return '<li><span>' + esc(new Date(e.t).toLocaleString()) + ' · ' + ids(e.state).length + ' cards' +
        '<small> ' + esc(e.reason || "") + '</small></span>' +
        '<button type="button" data-restore="' + i + '">Restore</button>' +
        '<button type="button" data-share-snap="' + i + '">Copy link</button></li>';
    }).join("") : "<li>No earlier versions yet.</li>";
  }

  function copy(text, button) {
    function done() { var t = button.textContent; button.textContent = "Copied"; setTimeout(function () { button.textContent = t; }, 1500); }
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () { prompt("Copy this link", text); });
    else prompt("Copy this link", text);
  }

  function loadFromHash() {
    var p = parseHash(), s = p.list && decode(p.list);
    viewing = s ? { state: s, label: p.from || "" } : null;
    renderBanner();
    renderHistory();
    renderChecklist();
  }

  // ---------------------------------------------------------------- discussion (giscus)

  // Giscus is only contacted once the reader opens the discussion. It also opens by itself when
  // GitHub sends someone back after signing in (?giscus=...), or the sign-in would seem to do nothing.
  (function () {
    var box = $("discussion"), btn = $("discussion-open");
    if (!box || !btn) return;
    var root = document.documentElement, dark = matchMedia("(prefers-color-scheme: dark)");
    // The stylesheet for the site's current style and light or dark mode, as a full address.
    function theme() {
      var mode = (root.dataset.theme ? root.dataset.theme === "dark" : dark.matches) ? "dark" : "light";
      // Giscus runs on https and can't load a stylesheet from a local preview: without this the
      // comments would show white text on the paper background. Previews get its plain theme.
      if (location.protocol !== "https:") return mode;
      var palette = /programme/.test(root.dataset.style || "") ? "programme-" : "";
      return new URL(box.dataset.up + "giscus-" + palette + mode + ".css?v=" + box.dataset.version, location.href).href;
    }
    function open() {
      btn.hidden = true;
      var s = document.createElement("script"), d = box.dataset;
      s.src = "https://giscus.app/client.js";
      s.crossOrigin = "anonymous";
      s.async = true;
      var opts = { repo: d.repo, repoId: d.repoId, category: d.category, categoryId: d.categoryId,
                   mapping: "specific", term: d.term, strict: "1", reactionsEnabled: "0", emitMetadata: "0",
                   inputPosition: "top", theme: theme(), lang: "en" };
      Object.keys(opts).forEach(function (k) { s.dataset[k] = opts[k]; });
      box.appendChild(s);
    }
    function sendTheme() {
      var f = box.querySelector("iframe.giscus-frame");
      if (f) f.contentWindow.postMessage({ giscus: { setConfig: { theme: theme() } } }, "https://giscus.app");
    }
    btn.addEventListener("click", open);
    var toggle = $("theme-toggle");
    if (toggle) toggle.addEventListener("click", function () { setTimeout(sendTheme); });
    var picker = $("style-picker");
    if (picker) picker.addEventListener("change", function () { setTimeout(sendTheme); });
    if (dark.addEventListener) dark.addEventListener("change", sendTheme);
    if (/[?&]giscus=/.test(location.search)) open();
  })();

  // ---------------------------------------------------------------- light / dark

  // With no saved choice the page follows the system setting; the button saves an explicit one.
  (function () {
    var btn = $("theme-toggle"), root = document.documentElement, dark = matchMedia("(prefers-color-scheme: dark)");
    if (!btn) return;
    function isDark() { return root.dataset.theme ? root.dataset.theme === "dark" : dark.matches; }
    function label() {
      btn.textContent = isDark() ? "☀" : "☾";
      btn.setAttribute("aria-label", isDark() ? "Switch to light mode" : "Switch to dark mode");
      btn.title = btn.getAttribute("aria-label");
    }
    btn.addEventListener("click", function () {
      root.dataset.theme = isDark() ? "light" : "dark";
      try { localStorage.setItem("pinnace-theme", root.dataset.theme); } catch (e) {}
      label();
    });
    if (dark.addEventListener) dark.addEventListener("change", label);
    label();
  })();

  // ---------------------------------------------------------------- style picker (see content/site.md)

  (function () {
    var pick = $("style-picker");
    if (!pick || !window.pinnaceStyle) return;
    pick.value = document.documentElement.dataset.preset;
    pick.addEventListener("change", function () {
      pinnaceStyle(pick.value);
      try { localStorage.setItem("pinnace-style", pick.value); } catch (e) {}
    });
  })();

  // ---------------------------------------------------------------- previous / next

  // Left and right arrow keys follow the floating previous/next links.
  document.addEventListener("keydown", function (ev) {
    if (ev.altKey || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    if (/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) return;
    var rel = { ArrowLeft: "prev", ArrowRight: "next" }[ev.key];
    var a = rel && document.querySelector('[data-pager="' + rel + '"]');
    if (a) location.href = a.href;
  });

  // ---------------------------------------------------------------- header search

  function fold(t) { return String(t).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }

  // Every query word must appear in the entry; entries whose name starts with the query rank first.
  function searchScore(e, words, q) {
    var name = fold(e[1]), hay = name + " " + fold(e[2]) + " " + fold(e[4]), score = 0;
    for (var i = 0; i < words.length; i++) {
      var at = hay.indexOf(words[i]);
      if (at < 0) return -1;
      if (at === 0 || hay.charAt(at - 1) === " ") score += 1;
    }
    if (name.indexOf(q) === 0) score += 3;
    if (at < name.length) score += 1;
    return score + { Team: .3, Feature: .2, Player: 0 }[e[0]];
  }

  (function () {
    var box = $("site-search"), list = $("site-search-results");
    if (!box || !window.SEARCH) return;
    var up = box.parentNode.dataset.up || "", results = [], active = -1;

    function render() {
      var q = fold(box.value.trim()), words = q.split(/\s+/).filter(Boolean);
      results = !words.length ? [] : window.SEARCH
        .map(function (e) { return { e: e, s: searchScore(e, words, q) }; })
        .filter(function (r) { return r.s >= 0; })
        .sort(function (a, b) { return b.s - a.s || a.e[1].localeCompare(b.e[1]); })
        .slice(0, 12).map(function (r) { return r.e; });
      active = results.length ? 0 : -1;
      list.innerHTML = results.map(function (e, i) {
        return '<li role="option" id="ss-' + i + '"><a href="' + up + e[3] + '"><span class="ss-kind">' + e[0] + '</span>' +
          '<span class="ss-name">' + esc(e[1]) + '</span>' + (e[2] ? '<small>' + esc(e[2]) + '</small>' : "") + '</a></li>';
      }).join("") || (words.length ? '<li class="ss-none">No matches</li>' : "");
      list.hidden = !list.innerHTML;
      box.setAttribute("aria-expanded", String(!list.hidden));
      highlight();
    }
    function highlight() {
      Array.prototype.forEach.call(list.children, function (li, i) { li.classList.toggle("is-active", i === active); });
      if (active >= 0) box.setAttribute("aria-activedescendant", "ss-" + active); else box.removeAttribute("aria-activedescendant");
    }
    box.addEventListener("input", render);
    box.addEventListener("focus", function () { if (box.value.trim()) render(); });
    box.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
        if (!results.length) return;
        ev.preventDefault();
        active = (active + (ev.key === "ArrowDown" ? 1 : -1) + results.length) % results.length;
        highlight();
      } else if (ev.key === "Enter" && active >= 0) {
        location.href = up + results[active][3];
      } else if (ev.key === "Escape") {
        list.hidden = true; box.setAttribute("aria-expanded", "false"); box.blur();
      }
    });
    document.addEventListener("click", function (ev) {
      if (!box.parentNode.contains(ev.target)) { list.hidden = true; box.setAttribute("aria-expanded", "false"); }
    });
    // "/" jumps to the search box, as on many sites.
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "/" && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { ev.preventDefault(); box.focus(); }
    });
  })();

  // ---------------------------------------------------------------- GitHub sync (optional)

  // localStorage stays the real checklist. A reader who pastes a GitHub token (gist scope only) also
  // gets a copy in a secret gist of their own, so the list follows them to other devices. GitHub's API
  // accepts calls straight from the browser, so no server of ours is involved.
  // Both sides are merged against the list they last agreed on ("base"): a card ticked on one device
  // and a different card unticked on another both survive. Unsynced ticks are caught up on the next visit.
  var sync = (function () {
    var SYNC_KEY = KEY + ":github", FILE = "pinnace-checklist.json", API = "https://api.github.com";
    var STALE_MS = 60 * 1000;
    var cfg = read(SYNC_KEY, null); // { token, login, gist, base: [uids], at, error }
    var timer = null, running = null, again = false;

    function uids(s) { return ids(s).map(Number).sort(function (a, b) { return a - b; }); }
    function asState(list) { var s = {}; (list || []).forEach(function (u) { s[u] = true; }); return s; }

    function api(method, path, body) {
      var headers = { Accept: "application/vnd.github+json", Authorization: "Bearer " + cfg.token };
      if (body) headers["Content-Type"] = "application/json";
      return fetch(API + path, { method: method, headers: headers, cache: "no-store",
                                 body: body ? JSON.stringify(body) : undefined })
        .then(function (r) {
          if (!r.ok) { var e = new Error("GitHub answered " + r.status); e.status = r.status; throw e; }
          return r.json();
        });
    }

    function toFile(s) {
      return JSON.stringify({ about: "Pinnace card checklist from " + location.host + ". Card uids you have.",
                              version: 1, updated: new Date().toISOString(), cards: uids(s) }, null, 1);
    }
    function files(s) { var f = {}; f[FILE] = { content: toFile(s) }; return f; }

    // The reader's gist holding FILE, or a new secret one.
    function findGist(page) {
      return api("GET", "/gists?per_page=100&page=" + page).then(function (list) {
        var g = list.filter(function (g) { return g.files && g.files[FILE]; })[0];
        if (g) return g.id;
        if (list.length === 100 && page < 10) return findGist(page + 1);
        return api("POST", "/gists", { description: "My Pinnace card checklist", public: false, files: files(state) })
          .then(function (g) { return g.id; });
      });
    }

    function remote() {
      return api("GET", "/gists/" + cfg.gist).then(function (g) {
        var f = g.files[FILE];
        if (!f) return "{}";
        return f.truncated ? fetch(f.raw_url).then(function (r) { return r.text(); }) : f.content;
      }).then(function (text) { return migrate(asState(JSON.parse(text || "{}").cards)); });
    }

    // Keep a card if both sides have it, or if it is new on either side since the last sync.
    function merge(local, other, base) {
      var out = {};
      Object.keys(local).concat(Object.keys(other)).forEach(function (k) {
        var l = !!local[k], r = !!other[k];
        if ((l && r) || (!base[k] && (l || r))) out[k] = true;
      });
      return out;
    }

    function redraw() {
      if (window.CARDS) { renderHistory(); renderChecklist(); } else refresh();
    }

    function run() {
      if (!cfg || !cfg.gist) return Promise.resolve();
      if (running) { again = true; return running; }
      clearTimeout(timer);
      render("Syncing…");
      running = remote().then(function (theirs) {
        state = migrate(read(KEY, {})); // another tab may have changed it
        var next = merge(state, theirs, asState(cfg.base));
        if (!same(next, state)) { replaceState(next, "Before changes synced from GitHub"); redraw(); }
        return (same(next, theirs) ? Promise.resolve() : api("PATCH", "/gists/" + cfg.gist, { files: files(next) }))
          .then(function () { cfg.base = uids(next); cfg.at = new Date().toISOString(); cfg.error = ""; });
      }).catch(function (e) {
        console.error(e);
        if (e.status === 404) {
          // The gist was deleted on GitHub: start a new one from this browser's list.
          cfg.gist = null; cfg.base = [];
          return findGist(1).then(function (id) { cfg.gist = id; again = true; });
        }
        cfg.error = e.status === 401 ? "GitHub no longer accepts this device's token. It may have expired. Disconnect, then connect again with a new token."
          : "Could not sync with GitHub just now. Your checklist is safe in this browser and will sync later.";
      }).catch(function (e) {
        console.error(e);
        cfg.error = "Could not sync with GitHub just now. Your checklist is safe in this browser and will sync later.";
      }).then(function () {
        if (cfg) write(SYNC_KEY, cfg);
        running = null;
        render();
        if (again) { again = false; run(); }
      });
      return running;
    }

    function soon() { if (cfg && cfg.gist) { clearTimeout(timer); timer = setTimeout(run, 2000); } }

    function stale() {
      return !cfg.at || Date.now() - new Date(cfg.at) > STALE_MS || !same(asState(cfg.base), read(KEY, {}));
    }
    function maybe() { if (cfg && cfg.gist && stale()) run(); }

    function connect(token) {
      cfg = { token: token, base: [] };
      render("Checking the token…");
      return api("GET", "/user")
        .then(function (u) { cfg.login = u.login; return findGist(1); })
        .then(function (id) { cfg.gist = id; write(SYNC_KEY, cfg); return run(); })
        .catch(function (e) {
          console.error(e);
          cfg = null;
          render(e.status === 401 ? "GitHub did not accept that token. Check it was copied in full."
            : "That token could not reach your gists. Make sure it has the Gists permission set to read and write.", true);
        });
    }

    function disconnect() {
      clearTimeout(timer);
      cfg = null;
      try { localStorage.removeItem(SYNC_KEY); } catch (e) {}
      render();
    }

    // The panel on the checklist page; other pages just sync quietly.
    function render(message, isError) {
      var box = $("sync");
      if (!box) return;
      var on = !!(cfg && cfg.gist);
      $("sync-off").hidden = on;
      $("sync-on").hidden = !on;
      $("sync-summary").textContent = !on ? "Keep a copy on GitHub"
        : cfg.error ? "GitHub copy: needs attention" : "GitHub copy: on";
      if (on) {
        $("sync-login").textContent = cfg.login || "you";
        $("sync-gist").href = "https://gist.github.com/" + cfg.gist;
      }
      $("sync-status").textContent = message
        || (on && cfg.error) || (on && cfg.at ? "Last synced " + new Date(cfg.at).toLocaleString() + "." : "");
      $("sync-status").classList.toggle("is-error", message ? !!isError : !!(on && cfg.error));
    }

    // A name for this device, for the token's name on GitHub ("Pinnace collection (Safari on iPhone)").
    // GitHub allows 40 characters, which leaves 19 for the device.
    function guessDevice() {
      var ua = navigator.userAgent;
      var os = /iPhone/.test(ua) ? "iPhone"
        : /iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? "iPad"
        : /Android/.test(ua) ? "Android" : /CrOS/.test(ua) ? "Chromebook"
        : /Mac/.test(ua) ? "Mac" : /Windows/.test(ua) ? "Windows" : /Linux/.test(ua) ? "Linux" : "";
      var browser = /Edg/.test(ua) ? "Edge" : /Firefox|FxiOS/.test(ua) ? "Firefox"
        : /Chrome|CriOS/.test(ua) ? "Chrome" : /Safari/.test(ua) ? "Safari" : "";
      if (os === "Chromebook") browser = "";
      return ([browser, os].filter(Boolean).join(" on ") || "My device").slice(0, 19);
    }
    function tokenLink() {
      var device = $("sync-device").value.trim().slice(0, 19);
      var name = "Pinnace collection" + (device ? " (" + device + ")" : "");
      $("sync-token-link").href = "https://github.com/settings/personal-access-tokens/new?name=" +
        encodeURIComponent(name) + "&description=" + encodeURIComponent("Keeps your checklist from " + location.host +
        " in a secret gist.") + "&expires_in=365&gists=write";
    }

    (function () {
      if (!$("sync")) return;
      var device = $("sync-device");
      try { device.value = localStorage.getItem(SYNC_KEY + ":device") || guessDevice(); } catch (e) { device.value = guessDevice(); }
      device.addEventListener("input", function () {
        try { localStorage.setItem(SYNC_KEY + ":device", device.value.trim()); } catch (e) {}
        tokenLink();
      });
      tokenLink();
      $("sync-connect").addEventListener("click", function () {
        var t = $("sync-token").value.trim();
        if (!t) { render("Paste a token first.", true); return; }
        $("sync-token").value = "";
        connect(t);
      });
      $("sync-now").addEventListener("click", function () { run(); });
      $("sync-disconnect").addEventListener("click", disconnect);
      render();
    })();

    // Check GitHub when a page opens or a tab comes back into view, at most once a minute
    // unless this browser has changes GitHub hasn't seen yet.
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") maybe(); });
    setTimeout(maybe);

    return { soon: soon };
  })();

  // Another tab changed the checklist: pick that up so this tab doesn't write over it.
  window.addEventListener("storage", function (ev) {
    if (ev.key !== KEY) return;
    state = migrate(read(KEY, {}));
    if (window.CARDS) renderChecklist(); else refresh();
  });

  if (window.CARDS) {
    ["order", "show"].forEach(function (id) {
      var el = $(id);
      try { el.value = localStorage.getItem(KEY + ":" + id) || el.value; } catch (e) {}
      el.addEventListener("change", function () {
        try { localStorage.setItem(KEY + ":" + id, el.value); } catch (e) {}
        renderChecklist();
      });
    });
    $("share").addEventListener("click", function () {
      snapshot("Shared");
      renderHistory();
      copy(shareUrl(state, $("share-name").value.trim()), $("share"));
    });
    $("export").addEventListener("click", function () {
      var blob = new Blob([JSON.stringify(state, null, 1)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "pinnace-checklist.json";
      a.click();
    });
    $("import").addEventListener("change", function (ev) {
      var f = ev.target.files[0];
      if (!f) return;
      f.text().then(function (t) {
        try { replaceState(migrate(JSON.parse(t) || {}), "Before loading a backup"); sync.soon(); renderHistory(); renderChecklist(); }
        catch (e) { console.error(e); }
      });
    });
    $("adopt").addEventListener("click", function () {
      replaceState(Object.assign({}, viewing.state), "Before copying a shared list");
      sync.soon();
      location.hash = "";
    });
    $("leave").addEventListener("click", function () { location.hash = ""; });
    $("history-list").addEventListener("click", function (ev) {
      var h = history(), r = ev.target.dataset.restore, sh = ev.target.dataset.shareSnap;
      if (r !== undefined) { replaceState(Object.assign({}, h[+r].state), "Before restoring an earlier version"); sync.soon(); renderHistory(); renderChecklist(); }
      if (sh !== undefined) copy(shareUrl(h[+sh].state, $("share-name").value.trim()), ev.target);
    });
    window.addEventListener("hashchange", loadFromHash);
    loadFromHash();
  }
  refresh();
})();

// The review page (review.html): each player's answers become a GitHub issue. The issue text has a
// readable list for people and, at the end, a review-answers block that tools/review.py applies.
// Players already sent are remembered here (by the cards' fingerprint), so a changed player shows again.
(function () {
  var root = document.getElementById("review");
  if (!root) return;
  var SENT = "pinnace-review-sent";
  var sent = {};
  try { sent = JSON.parse(localStorage.getItem(SENT) || "{}"); } catch (e) { sent = {}; }

  function markSent(item) {
    var on = sent[item.dataset.player] === item.dataset.fingerprint;
    item.querySelectorAll(".r-sent").forEach(function (s) { s.hidden = !on; });
  }
  root.querySelectorAll(".review-item").forEach(markSent);

  // Typing in "Something else" picks that choice.
  root.addEventListener("input", function (ev) {
    if (!ev.target.classList.contains("q-other")) return;
    var radio = ev.target.closest("label").querySelector("input[type=radio]");
    if (radio) radio.checked = true;
  });

  root.addEventListener("click", function (ev) {
    if (!ev.target.classList.contains("r-send")) return;
    var item = ev.target.closest(".review-item");
    var status = item.querySelector(".r-status");
    var answers = {}, lines = [], missing = 0;
    item.querySelectorAll(".q").forEach(function (q) {
      var picked = q.querySelector("input[type=radio]:checked");
      if (!picked) { missing++; return; }
      var shown;
      if (picked.value === "other") {
        var typed = q.querySelector(".q-other").value.trim();
        answers[q.dataset.key] = { other: typed };
        shown = (typed || "(blank)") + " (typed in)";
      } else {
        answers[q.dataset.key] = picked.value;
        shown = picked.dataset.show;
      }
      lines.push("- **" + q.dataset.label + "**: " + shown);
    });
    var note = item.querySelector("textarea").value.trim();
    if (missing && !note) {
      status.textContent = missing + " question" + (missing > 1 ? "s" : "") +
        " not answered yet. Answer them, or write a note saying what you're unsure about.";
      return;
    }
    var data = { player: item.dataset.player, fingerprint: item.dataset.fingerprint, answers: answers, note: note };
    var body = "Answers from the review page for " + item.dataset.title + ".\n\n" + lines.join("\n") +
      (missing ? "\n\n(" + missing + " not answered)" : "") +
      (note ? "\n\nNote: " + note : "") +
      "\n\n<!-- review-answers\n" + JSON.stringify(data) + "\n-->\n";
    var url = "https://github.com/" + root.dataset.repo + "/issues/new?title=" +
      encodeURIComponent("Review: " + item.dataset.title) + "&body=" + encodeURIComponent(body);
    window.open(url, "_blank", "noopener");
    sent[item.dataset.player] = item.dataset.fingerprint;
    try { localStorage.setItem(SENT, JSON.stringify(sent)); } catch (e) { /* private browsing */ }
    markSent(item);
    status.textContent = "GitHub has opened in a new tab: press Submit new issue there to send.";
  });
})();
