(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---- Animated name: split into words and letters ---- */
  var nameEl = $("#heroName");
  if (nameEl) {
    var text = nameEl.dataset.text || nameEl.textContent.trim();
    nameEl.setAttribute("aria-label", text);
    nameEl.textContent = "";
    var letters = text.replace(/\s/g, "").length, idx = 0;
    text.split(" ").forEach(function (w, wi, arr) {
      var word = document.createElement("span");
      word.className = "word";
      word.setAttribute("aria-hidden", "true");
      w.split("").forEach(function (ch) {
        var s = document.createElement("span");
        s.className = "char";
        s.textContent = ch;
        s.style.setProperty("--i", idx);
        s.style.setProperty("--p", (letters > 1 ? (idx / (letters - 1)) * 100 : 0) + "%");
        word.appendChild(s);
        idx++;
      });
      nameEl.appendChild(word);
      if (wi < arr.length - 1) nameEl.appendChild(document.createTextNode(" "));
    });
  }

  /* ---- Typed roles ---- */
  var typed = $("#typed");
  if (typed) {
    var roles = (typed.dataset.roles || "").split("|").filter(Boolean);
    if (roles.length && !reduce) {
      var r = 0, c = roles[0].length, deleting = true;
      var tick = function () {
        var word = roles[r];
        typed.textContent = word.slice(0, c);
        var delay = deleting ? 45 : 85;
        if (!deleting && c === word.length) { deleting = true; delay = 1600; }
        else if (deleting && c === 0) { deleting = false; r = (r + 1) % roles.length; delay = 350; }
        else { c += deleting ? -1 : 1; }
        setTimeout(tick, delay);
      };
      setTimeout(tick, 3200);
    }
  }

  /* ---- Navbar: solid on scroll, progress bar, scroll spy, mobile menu ---- */
  var nav = $("#nav"), bar = $("#progress");
  var onScroll = function () {
    nav.classList.toggle("is-scrolled", window.scrollY > 20);
    var h = document.documentElement;
    var pct = (window.scrollY / (h.scrollHeight - h.clientHeight)) * 100;
    bar.style.width = Math.min(100, Math.max(0, pct)) + "%";
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var links = $$(".nav__links a");
  var sections = links.map(function (a) { return $(a.getAttribute("href")); }).filter(Boolean);
  if ("IntersectionObserver" in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          links.forEach(function (a) { a.classList.toggle("is-active", a.getAttribute("href") === "#" + e.target.id); });
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { spy.observe(s); });
  }

  var burger = $("#burger"), menu = $("#navLinks");
  var closeMenu = function () { menu.classList.remove("is-open"); burger.setAttribute("aria-expanded", "false"); };
  burger.addEventListener("click", function () {
    var open = menu.classList.toggle("is-open");
    burger.setAttribute("aria-expanded", String(open));
  });
  links.forEach(function (a) { a.addEventListener("click", closeMenu); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });

  /* ---- Theme toggle ---- */
  $("#themeToggle").addEventListener("click", function () {
    var next = document.documentElement.dataset.theme === "light" ? "dark" : "light";
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
  });

  /* ---- Reveal on scroll + counters ---- */
  var countUp = function (el) {
    var to = parseInt(el.dataset.to, 10) || 0, start = performance.now(), dur = 1200;
    var step = function (t) {
      var p = Math.min(1, (t - start) / dur);
      el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("is-visible");
        $$(".count", e.target).forEach(countUp);
        io.unobserve(e.target);
      });
    }, { threshold: 0.15 });
    $$(".reveal").forEach(function (el, i) { el.style.transitionDelay = (i % 3) * 80 + "ms"; io.observe(el); });
  } else {
    $$(".reveal").forEach(function (el) { el.classList.add("is-visible"); });
    $$(".count").forEach(function (el) { el.textContent = el.dataset.to; });
  }

  /* ---- Cursor glow + project tilt (pointer devices only) ---- */
  if (window.matchMedia("(hover: hover)").matches && !reduce) {
    var glow = $(".cursor-glow");
    window.addEventListener("pointermove", function (e) {
      glow.style.setProperty("--mx", e.clientX + "px");
      glow.style.setProperty("--my", e.clientY + "px");
    }, { passive: true });

    $$(".tilt").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var b = card.getBoundingClientRect();
        var x = (e.clientX - b.left) / b.width - 0.5, y = (e.clientY - b.top) / b.height - 0.5;
        card.style.transform = "perspective(900px) rotateY(" + x * 6 + "deg) rotateX(" + -y * 6 + "deg) translateY(-4px)";
      });
      card.addEventListener("pointerleave", function () { card.style.transform = ""; });
    });
  }

  /* ---- Contact form (AJAX to Django) ---- */
  var form = $("#contactForm");
  if (form) {
    var status = $("#formStatus"), btn = $("button[type=submit]", form);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      $$(".is-invalid", form).forEach(function (el) { el.classList.remove("is-invalid"); });
      status.className = "form__status"; status.textContent = "";
      btn.disabled = true; btn.textContent = "Sending...";
      fetch(form.action, {
        method: "POST",
        body: new FormData(form),
        headers: { "X-Requested-With": "XMLHttpRequest" }
      }).then(function (res) { return res.json().then(function (d) { return { ok: res.ok, d: d }; }); })
        .then(function (r) {
          if (r.ok && r.d.ok) {
            status.classList.add("ok"); status.textContent = r.d.message; form.reset();
          } else {
            var errs = r.d.errors || {};
            Object.keys(errs).forEach(function (k) { var f = form.elements[k]; if (f) f.classList.add("is-invalid"); });
            status.classList.add("err");
            status.textContent = Object.keys(errs).map(function (k) { return k + ": " + errs[k]; }).join(". ") || "Something went wrong. Try again.";
          }
        })
        .catch(function () { status.classList.add("err"); status.textContent = "Could not send. Check your connection and try again."; })
        .finally(function () { btn.disabled = false; btn.textContent = "Send message"; });
    });
  }
})();
