/* FamilyEnglish: a 👁 button inside every password box, to show or hide what you typed. */
(function () {
  var bn = (document.documentElement.dataset.lang || document.documentElement.lang) === "bn";
  var SHOW = bn ? "পাসওয়ার্ড দেখুন" : "Show password", HIDE = bn ? "পাসওয়ার্ড লুকান" : "Hide password";
  var EYE = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
  var EYE_OFF = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3l18 18"/><path d="M10.6 5.1A10.6 10.6 0 0 1 12 5c6.4 0 10 7 10 7a17 17 0 0 1-3.2 4.1M6.6 6.6C3.9 8.4 2 12 2 12s3.6 7 10 7c1.6 0 3-.4 4.3-1"/><path d="M9.9 9.9a3 3 0 0 0 4.2 4.2"/></svg>';
  function add(input) {
    if (input.dataset.eye) return;
    input.dataset.eye = "1";
    var wrap = document.createElement("span");
    wrap.style.cssText = "position:relative;display:block";
    input.parentNode.insertBefore(wrap, input);
    wrap.appendChild(input);
    input.style.paddingRight = "3rem";
    var b = document.createElement("button");
    b.type = "button";
    b.setAttribute("aria-label", SHOW);
    b.title = SHOW;
    b.innerHTML = EYE;
    b.style.cssText = "position:absolute;right:.5rem;top:50%;transform:translateY(-50%);padding:.35rem;border:0;" +
      "background:transparent;color:inherit;opacity:.7;cursor:pointer;line-height:0";
    b.addEventListener("click", function () {
      var show = input.type === "password";
      input.type = show ? "text" : "password";
      b.innerHTML = show ? EYE_OFF : EYE;
      b.title = show ? HIDE : SHOW;
      b.setAttribute("aria-label", b.title);
      input.focus();
      try { var n = input.value.length; input.setSelectionRange(n, n); } catch (e) {}
    });
    wrap.appendChild(b);
    // Hide it again before the form is sent, so the browser treats it as a password.
    if (input.form) input.form.addEventListener("submit", function () { input.type = "password"; });
  }
  function run() { document.querySelectorAll('input[type="password"]').forEach(add); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
