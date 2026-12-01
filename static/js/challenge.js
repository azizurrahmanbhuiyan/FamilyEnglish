// 30-day challenges: play audio with a British voice, run the day's exercises and save the score.
(function () {
  const root = document.getElementById("ch-ex");
  if (!root) return;
  const items = JSON.parse(document.getElementById("ch-items").textContent);
  const postUrl = root.dataset.post;
  const csrf = document.cookie.match(/csrftoken=([^;]+)/)?.[1] || "";
  const bn = (document.documentElement.dataset.lang || document.documentElement.lang) === "bn";
  let i = 0, right = 0;

  function voice() {
    const vs = speechSynthesis.getVoices();
    return vs.find(v => /en[-_]GB/i.test(v.lang)) || vs.find(v => /^en/i.test(v.lang));
  }
  function say(text, rate) {
    if (!("speechSynthesis" in window)) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    const v = voice(); if (v) u.voice = v;
    u.lang = v ? v.lang : "en-GB"; u.rate = rate || 0.95;
    speechSynthesis.speak(u);
  }
  window.chSay = say;
  document.querySelectorAll("[data-say]").forEach(b => b.addEventListener("click", () => say(b.dataset.say, +(b.dataset.rate || 0.95))));

  const SHORT = { "i'm": "i am", "you're": "you are", "we're": "we are", "they're": "they are", "it's": "it is", "he's": "he is",
    "she's": "she is", "that's": "that is", "i've": "i have", "we've": "we have", "i'll": "i will", "we'll": "we will",
    "don't": "do not", "doesn't": "does not", "didn't": "did not", "can't": "cannot", "won't": "will not", "isn't": "is not",
    "aren't": "are not", "wasn't": "was not", "haven't": "have not", "i'd": "i would", "let's": "let us", "couldn't": "could not" };
  const norm = s => (s || "").toLowerCase().replace(/[’']/g, "'").replace(/[^a-z0-9' ]/g, " ").replace(/\s+/g, " ").trim()
    .split(" ").map(w => SHORT[w] || w).join(" ").replace(/'/g, "");
  function overlap(target, heard) {
    const t = norm(target).split(" "), h = new Set(norm(heard).split(" "));
    return t.filter(w => h.has(w)).length / Math.max(1, t.length);
  }
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  function finish() {
    const score = Math.round(right * 100 / items.length);
    root.innerHTML = "";
    const box = el("div", "text-center py-6");
    box.append(el("p", "text-6xl", score >= 60 ? "🎉" : "💪"));
    box.append(el("p", "mt-2 text-4xl font-extrabold", score + "%"));
    box.append(el("p", "mt-1 text-stone-500", `${right}/${items.length} ${bn ? "সঠিক" : "correct"}`));
    root.append(box);
    fetch(postUrl, { method: "POST", headers: { "Content-Type": "application/json", "X-CSRFToken": csrf }, body: JSON.stringify({ score }) })
      .then(r => r.json()).then(d => {
        if (d.xp) box.append(el("p", "mt-2 font-bold text-emerald-600", `+${d.xp} XP`));
        if (d.passed === true) box.append(el("p", "mt-2 font-bold text-emerald-600", bn ? "পাস! সার্টিফিকেট তৈরি।" : "Passed! Your certificate is ready."));
        document.getElementById("ch-after")?.classList.remove("hidden");
      }).catch(() => box.append(el("p", "mt-2 text-red-600", bn ? "সেভ হয়নি — ইন্টারনেট দেখুন।" : "Couldn't save — check your internet.")));
  }

  function show() {
    if (i >= items.length) return finish();
    const it = items[i];
    root.innerHTML = "";
    root.append(el("p", "text-xs font-bold uppercase tracking-wide text-stone-400", `${i + 1} / ${items.length}`));
    const bar = el("div", "mt-1 h-2 rounded-full bg-stone-200"); const fill = el("div", "h-2 rounded-full bg-brand-500"); fill.style.width = (i * 100 / items.length) + "%"; bar.append(fill); root.append(bar);
    root.append(el("p", "mt-4 text-lg font-bold", esc(it.q)));
    if (it.say) { const b = el("button", "btn-ghost mt-2 !py-1.5 text-sm", "🔊 " + (bn ? "শুনুন" : "Listen")); b.type = "button"; b.onclick = () => say(it.say); root.append(b); if (i === 0 || it.t === "type") say(it.say); }
    const fb = el("p", "mt-3 font-semibold min-h-[1.5rem]");
    const next = el("button", "btn-primary mt-4 hidden", bn ? "পরেরটি →" : "Next →"); next.type = "button"; next.onclick = () => { i++; show(); };
    const done = (ok, msg) => { if (ok) right++; fb.className = "mt-3 font-semibold " + (ok ? "text-emerald-600" : "text-red-600"); fb.innerHTML = (ok ? "✓ " : "✗ ") + esc(msg || ""); next.classList.remove("hidden"); };

    if (it.t === "choose") {
      const wrap = el("div", "mt-3 grid gap-2");
      it.opts.forEach(o => { const b = el("button", "btn-ghost !justify-start text-left", esc(o)); b.type = "button";
        b.onclick = () => { wrap.querySelectorAll("button").forEach(x => x.disabled = true); const ok = o === it.a; b.classList.add(ok ? "!border-emerald-500" : "!border-red-500"); done(ok, ok ? (it.why || "") : `${it.a}${it.why ? " — " + it.why : ""}`); };
        wrap.append(b); });
      root.append(wrap);
    } else if (it.t === "type") {
      if (it.hint) root.append(el("p", "text-sm text-stone-500 font-bn", "💡 " + esc(it.hint)));
      const inp = el("input", "mt-2 w-full rounded-xl border border-stone-300 px-3 py-2 text-lg"); inp.autocomplete = "off"; inp.autocapitalize = "off";
      const chk = el("button", "btn-primary mt-3", bn ? "যাচাই" : "Check"); chk.type = "button";
      const check = () => { if (!inp.value.trim()) return; inp.disabled = chk.disabled = true; chk.classList.add("hidden");
        const ok = [it.a, ...(it.accept || [])].some(a => norm(a) === norm(inp.value)); done(ok, ok ? "" : (bn ? "সঠিক: " : "Answer: ") + it.a); };
      chk.onclick = check; inp.addEventListener("keydown", e => { if (e.key === "Enter") check(); });
      root.append(inp, chk); setTimeout(() => inp.focus(), 50);
    } else {
      root.append(el("p", "mt-2 text-2xl font-extrabold", esc(it.a)));
      const row = el("div", "mt-3 flex flex-wrap gap-2");
      const play = el("button", "btn-ghost", "🔊 " + (bn ? "শুনুন" : "Listen")); play.type = "button"; play.onclick = () => say(it.a);
      const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
      const mic = el("button", "btn-primary", "🎤 " + (bn ? "বলুন" : "Speak")); mic.type = "button";
      let tries = 0;
      const skip = el("button", "btn-ghost hidden", bn ? "মাইক কাজ করছে না — জোরে বলেছি ✓" : "Mic not working — I said it aloud ✓"); skip.type = "button";
      skip.onclick = () => { mic.remove(); skip.remove(); done(true, bn ? "ভালো! জোরে বলা চালিয়ে যান।" : "Good — keep practising aloud."); };
      mic.onclick = () => {
        if (!SR) { done(true, (window.feMicHelp ? window.feMicHelp() + " " : "") + (bn ? "এবার জোরে বলে অনুশীলন করুন।" : "For now, practise it aloud.")); mic.disabled = true; skip.remove(); return; }
        speechSynthesis.cancel();
        const rec = new SR(); rec.lang = "en-GB"; rec.interimResults = false; rec.maxAlternatives = 3;
        mic.disabled = true; mic.textContent = bn ? "শুনছি…" : "Listening…";
        let got = false;
        rec.onresult = e => { got = true; if (!e.results.length) return; const heard = Array.from(e.results[0]).map(a => a.transcript);
          const best = Math.max(...heard.map(h => overlap(it.a, h))); const ok = best >= 0.6;
          if (!ok && tries < 2) { tries++; fb.className = "mt-3 font-semibold text-amber-600"; fb.textContent = (bn ? "আমি শুনেছি: " : "I heard: ") + "“" + heard[0] + "” — " + (bn ? "আরেকবার বলুন।" : "say it once more."); mic.disabled = false; mic.textContent = "🎤 " + (bn ? "আবার বলুন" : "Try again"); return; }
          mic.remove(); skip.remove();
          done(ok, (bn ? "আমি শুনেছি: " : "I heard: ") + "“" + heard[0] + "”" + (ok ? "" : (bn ? " — আবার চেষ্টা করতে পারেন।" : " — try again next time."))); };
        rec.onerror = () => { mic.disabled = false; mic.textContent = "🎤 " + (bn ? "আবার বলুন" : "Try again"); skip.classList.remove("hidden"); };
        rec.onend = () => { if (!got) { mic.disabled = false; mic.textContent = "🎤 " + (bn ? "আবার বলুন" : "Try again"); skip.classList.remove("hidden"); } };
        try { rec.start(); } catch (x) { mic.disabled = false; skip.classList.remove("hidden"); }
      };
      row.append(play, mic, skip); root.append(row);
    }
    root.append(fb, next);
  }
  document.getElementById("ch-start")?.addEventListener("click", e => { e.target.closest("section")?.classList.add("hidden"); root.classList.remove("hidden"); show(); });
  if (!document.getElementById("ch-start")) show();
})();
