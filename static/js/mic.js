/* FamilyEnglish: make the browser's speech recognition more reliable on every page.
 * Loaded before the page scripts, so every `new SpeechRecognition()` gets these fixes:
 *  - asks for the microphone once first (some phones never show the permission box otherwise);
 *  - listens with an accent setting that suits South Asian English (en-IN), falling back to en-US;
 *  - keeps partial results, so a short answer still counts when the phone never sends a "final" one;
 *  - keeps listening through pauses until the learner taps ⏹ Done (or the page stops it);
 *  - shows a clear message when something goes wrong (blocked mic, no sound, no internet, wrong browser).
 */
(function () {
  var Native = window.SpeechRecognition || window.webkitSpeechRecognition;
  var bn = (document.documentElement.dataset.lang || document.documentElement.lang) === "bn";
  var t = function (en, b) { return bn ? b : en; };

  function toast(msg) {
    var box = document.getElementById("fe-mic-toast");
    if (!box) {
      box = document.createElement("div");
      box.id = "fe-mic-toast";
      box.setAttribute("role", "status");
      box.style.cssText = "position:fixed;left:50%;bottom:88px;transform:translateX(-50%);z-index:9999;max-width:92vw;" +
        "background:#1f2937;color:#fff;padding:10px 14px;border-radius:14px;font:600 14px/1.4 system-ui,sans-serif;" +
        "box-shadow:0 8px 24px rgba(0,0,0,.25);text-align:center";
      document.body.appendChild(box);
    }
    box.textContent = msg;
    box.style.display = "block";
    clearTimeout(box._h);
    box._h = setTimeout(function () { box.style.display = "none"; }, 6000);
  }
  window.feMicToast = toast;

  var ua = navigator.userAgent || "";
  var inApp = /FBAN|FBAV|FB_IAB|Instagram|Messenger|Line\/|; wv\)/i.test(ua);
  window.feMicHelp = function () {
    if (!window.isSecureContext) return t("Speaking needs a secure (https) page.", "কথা বলার জন্য https পেজ লাগবে।");
    if (inApp) return t("Speaking doesn't work inside Facebook/Messenger. Open familyenglish.global in Chrome.",
                        "ফেসবুক/মেসেঞ্জারের ভেতরে কথা বলা কাজ করে না। Chrome-এ familyenglish.global খুলুন।");
    return t("This browser can't listen. Please use Google Chrome.", "এই ব্রাউজার শুনতে পারে না। Google Chrome ব্যবহার করুন।");
  };
  if (!Native) return;

  var LANGS = ["en-IN", "en-US", "en-GB"];
  function langNow() {
    try { var s = localStorage.getItem("fe_rec_lang"); if (s) return s; } catch (e) {}
    return LANGS[0];
  }
  function nextLang(cur) {
    var i = LANGS.indexOf(cur), n = LANGS[Math.min(i + 1, LANGS.length - 1)];
    try { localStorage.setItem("fe_rec_lang", n); } catch (e) {}
    return n;
  }

  var micReady = false;
  function primeMic() {
    if (micReady || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return Promise.resolve();
    return navigator.mediaDevices.getUserMedia({ audio: true }).then(function (s) {
      s.getTracks().forEach(function (tr) { tr.stop(); });
      micReady = true;
    });
  }

  var MESSAGES = {
    "not-allowed": t("The microphone is blocked. Tap the 🔒 next to the web address → Permissions → Microphone → Allow, then try again.",
                     "মাইক্রোফোন বন্ধ আছে। ওয়েব ঠিকানার পাশের 🔒 চাপুন → Permissions → Microphone → Allow, তারপর আবার চেষ্টা করুন।"),
    "service-not-allowed": t("Speech recognition is turned off on this device. Try Google Chrome.",
                             "এই ডিভাইসে স্পিচ রিকগনিশন বন্ধ। Google Chrome ব্যবহার করে দেখুন।"),
    "no-speech": t("I didn't hear anything. Tap 🎤, wait a moment, then speak clearly, close to the phone.",
                   "কিছু শুনতে পাইনি। 🎤 চাপুন, এক মুহূর্ত অপেক্ষা করুন, তারপর ফোনের কাছে স্পষ্ট করে বলুন।"),
    "audio-capture": t("No microphone found. Check that no other app is using it.",
                       "মাইক্রোফোন পাওয়া যায়নি। অন্য কোনো অ্যাপ মাইক ব্যবহার করছে কি না দেখুন।"),
    "network": t("Listening needs internet. Check your connection and try again.",
                 "শোনার জন্য ইন্টারনেট লাগে। সংযোগ দেখে আবার চেষ্টা করুন।"),
    "language-not-supported": t("Switching the listening accent — please try again.", "শোনার উচ্চারণ বদলানো হলো — আবার চেষ্টা করুন।")
  };

  // ---- the "Done" bar shown while listening: tap to start, speak with pauses, tap Done to finish
  var bar = null, barText = null, current = null;
  function showBar(rec) {
    current = rec;
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "fe-mic-bar";
      bar.setAttribute("role", "status");
      bar.style.cssText = "position:fixed;left:50%;bottom:84px;transform:translateX(-50%);z-index:9998;width:min(92vw,460px);" +
        "background:#1f2937;color:#fff;border-radius:18px;padding:10px 12px;box-shadow:0 10px 30px rgba(0,0,0,.35);" +
        "display:flex;align-items:center;gap:10px;font:600 14px/1.35 system-ui,sans-serif";
      bar.innerHTML = '<span style="width:12px;height:12px;border-radius:50%;background:#ef4444;flex:none;animation:feMicPulse 1s infinite"></span>' +
        '<span style="flex:1;min-width:0"><span style="display:block">' + t("Listening… take your time", "শুনছি… সময় নিয়ে বলুন") + '</span>' +
        '<span class="fe-mic-heard" style="display:block;font-weight:400;opacity:.8;white-space:nowrap;overflow:hidden;text-overflow:ellipsis"></span></span>' +
        '<button type="button" style="flex:none;border:0;border-radius:12px;background:#22c55e;color:#062;padding:10px 14px;font:800 15px system-ui,sans-serif;cursor:pointer">⏹ ' +
        t("Done", "শেষ") + '</button>';
      var st = document.createElement("style");
      st.textContent = "@keyframes feMicPulse{0%,100%{opacity:1}50%{opacity:.3}}";
      document.head.appendChild(st);
      document.body.appendChild(bar);
      barText = bar.querySelector(".fe-mic-heard");
      bar.querySelector("button").addEventListener("click", function () { if (current) current.stop(); });
    }
    barText.textContent = "";
    bar.style.display = "flex";
  }
  function hideBar(rec) { if (bar && current === rec) { bar.style.display = "none"; current = null; } }

  var MAX_MS = 90000;   // a safety limit; normally the learner taps Done

  function finalEvent(text) {
    var alt = { transcript: text, confidence: 0.9 };
    var res = [alt]; res.isFinal = true; res.item = function (i) { return res[i]; };
    var list = [res]; list.item = function (i) { return list[i]; };
    return { resultIndex: 0, results: list };
  }

  class FERecognition extends Native {
    constructor() {
      super();
      this._wantsInterim = false;
      this._userCont = false;
      this._h = {};
      super.lang = langNow();
      super.interimResults = true;
      super.continuous = true;
      var self = this;
      super.onresult = function (e) {
        if (self._userCont) {      // the page runs its own continuous listening: pass results through
          var fin = false;
          for (var i = e.resultIndex || 0; i < e.results.length; i++) if (e.results[i].isFinal) fin = true;
          if ((self._wantsInterim || fin) && self._h.result) self._h.result.call(self, e);
          return;
        }
        var parts = [];
        for (var j = 0; j < e.results.length; j++) parts.push(e.results[j][0].transcript);
        self._session = parts.join(" ").replace(/\s+/g, " ").trim();
        if (barText && current === self) barText.textContent = self._committed.concat([self._session]).join(" ");
        if (self._wantsInterim && self._h.result) self._h.result.call(self, e);
      };
      super.onerror = function (e) {
        var code = e && e.error;
        if (!self._userCont && !self._stopping && (code === "no-speech" || code === "aborted")) return;   // a pause: keep listening
        if (code === "language-not-supported") nextLang(self.lang);
        if (code === "not-allowed") micReady = false;
        if (code && code !== "aborted" && code !== "no-speech") toast(MESSAGES[code] || t("Couldn't listen (" + code + "). Please try again.", "শুনতে পারিনি (" + code + ")। আবার চেষ্টা করুন।"));
        if (!self._userCont) { self._failed = code; self._stopping = true; }
        if (self._h.error && (self._userCont || code !== "no-speech")) self._h.error.call(self, e);
      };
      super.onend = function (e) {
        if (self._userCont) { if (self._h.end) self._h.end.call(self, e); return; }
        if (self._session) { self._committed.push(self._session); self._session = ""; }
        var long = Date.now() - self._t0 > MAX_MS;
        if (!self._stopping && !long) {   // the browser stopped at a pause: carry on listening
          setTimeout(function () { try { Native.prototype.start.call(self); } catch (x) { self._finish(e); } }, 60);
          return;
        }
        self._finish(e);
      };
    }
    _finish(e) {
      hideBar(this);
      var text = this._committed.join(" ").replace(/\s+/g, " ").trim();
      if (text && !this._aborted && !this._failed && this._h.result) {
        try { this._h.result.call(this, finalEvent(text)); } catch (x) { console.error(x); }
      } else if (!text && !this._aborted && !this._failed) {
        toast(MESSAGES["no-speech"]);
      }
      if (this._h.end) this._h.end.call(this, e || {});
    }
    set lang(v) { super.lang = (!v || /^en/i.test(v)) ? langNow() : v; }
    get lang() { return super.lang; }
    set interimResults(v) { this._wantsInterim = !!v; super.interimResults = true; }
    get interimResults() { return this._wantsInterim; }
    set continuous(v) { this._userCont = !!v; super.continuous = true; }
    get continuous() { return this._userCont; }
    set onresult(f) { this._h.result = f; } get onresult() { return this._h.result; }
    set onerror(f) { this._h.error = f; } get onerror() { return this._h.error; }
    set onend(f) { this._h.end = f; } get onend() { return this._h.end; }
    stop() { this._stopping = true; try { Native.prototype.stop.call(this); } catch (x) {} }
    abort() { this._stopping = true; this._aborted = true; try { Native.prototype.abort.call(this); } catch (x) {} }
    start() {
      var self = this;
      this._committed = []; this._session = ""; this._stopping = false; this._aborted = false; this._failed = "";
      this._t0 = Date.now();
      try { window.speechSynthesis && speechSynthesis.cancel(); } catch (x) {}
      if (current && current !== this) { try { current.stop(); } catch (x) {} }
      var go = function () {
        try { Native.prototype.start.call(self); }
        catch (x) { try { Native.prototype.abort.call(self); } catch (y) {} setTimeout(function () { try { Native.prototype.start.call(self); } catch (z) {} }, 250); }
        if (!self._userCont) showBar(self);
      };
      if (micReady) return go();
      primeMic().then(go, function (err) {
        var name = err && err.name;
        var code = name === "NotFoundError" ? "audio-capture" : "not-allowed";
        toast(MESSAGES[code]);
        var ev = { error: code, message: String(name || "") };
        if (self._h.error) self._h.error.call(self, ev);
        if (self._h.end) self._h.end.call(self, ev);
      });
    }
  }
  window.SpeechRecognition = FERecognition;
  window.webkitSpeechRecognition = FERecognition;
})();
