/* FamilyEnglish: make the browser's speech recognition more reliable on every page.
 * Loaded before the page scripts, so every `new SpeechRecognition()` gets these fixes:
 *  - asks for the microphone once first (some phones never show the permission box otherwise);
 *  - listens with an accent setting that suits South Asian English (en-IN), falling back to en-US;
 *  - keeps partial results, so a short answer still counts when the phone never sends a "final" one;
 *  - stops by itself after a few seconds of silence or 12 seconds in all;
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

  class FERecognition extends Native {
    constructor() {
      super();
      this._wantsInterim = false;
      this._last = null;
      this._delivered = false;
      this._h = {};
      super.lang = langNow();
      super.interimResults = true;
      var self = this;
      super.onresult = function (e) {
        self._last = e;
        clearTimeout(self._quiet);
        if (!self.continuous) self._quiet = setTimeout(function () { try { Native.prototype.stop.call(self); } catch (x) {} }, 1800);
        var fin = false;
        for (var i = e.resultIndex || 0; i < e.results.length; i++) if (e.results[i].isFinal) fin = true;
        if (self._wantsInterim) { if (self._h.result) self._h.result.call(self, e); if (fin) self._delivered = true; return; }
        if (fin && !self._delivered && !self.continuous) { self._delivered = true; if (self._h.result) self._h.result.call(self, e); }
        else if (fin && self.continuous && self._h.result) self._h.result.call(self, e);
      };
      super.onerror = function (e) {
        var code = e && e.error;
        if (code === "language-not-supported") nextLang(self.lang);
        if (code === "not-allowed") micReady = false;
        if (code && code !== "aborted" && !(code === "no-speech" && self._last)) toast(MESSAGES[code] || t("Couldn't listen (" + code + "). Please try again.", "শুনতে পারিনি (" + code + ")। আবার চেষ্টা করুন।"));
        if (code === "no-speech" && self._last) return;      // we have something; deliver it on end
        if (self._h.error) self._h.error.call(self, e);
      };
      super.onend = function (e) {
        clearTimeout(self._quiet); clearTimeout(self._cap);
        if (!self._delivered && self._last && !self._wantsInterim && self._h.result) {
          self._delivered = true;
          try { self._h.result.call(self, self._last); } catch (x) { console.error(x); }
        }
        if (self._h.end) self._h.end.call(self, e);
      };
    }
    set lang(v) { super.lang = (!v || /^en/i.test(v)) ? langNow() : v; }
    get lang() { return super.lang; }
    set interimResults(v) { this._wantsInterim = !!v; super.interimResults = true; }
    get interimResults() { return this._wantsInterim; }
    set onresult(f) { this._h.result = f; } get onresult() { return this._h.result; }
    set onerror(f) { this._h.error = f; } get onerror() { return this._h.error; }
    set onend(f) { this._h.end = f; } get onend() { return this._h.end; }
    start() {
      var self = this;
      this._last = null; this._delivered = false;
      try { window.speechSynthesis && speechSynthesis.cancel(); } catch (x) {}
      var go = function () {
        try { Native.prototype.start.call(self); }
        catch (x) { try { Native.prototype.abort.call(self); } catch (y) {} setTimeout(function () { try { Native.prototype.start.call(self); } catch (z) {} }, 250); }
        if (!self.continuous) self._cap = setTimeout(function () { try { Native.prototype.stop.call(self); } catch (x) {} }, 12000);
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
