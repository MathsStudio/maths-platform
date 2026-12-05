/* gplayer_img.js: Watch lessons made of slide pictures (P5 topic 501 onwards).
   An episode is { title, goal, imgs: [ { say, img, wait } ] }: each picture is shown while "say" is read aloud
   by the device voice. "wait" is a silent pause in ms (the think time before an answer). Nothing is written on the slide. */
(function () {
  'use strict';
  var S = Studio, H = S.h, BT = window.BT;
  if (!BT) return;
  var cur = null, oldStop = H.storyStop;
  H.storyStop = function () { if (oldStop) oldStop(); if (cur) cur.stop(); };
  var css = document.createElement('style');
  css.textContent = [
    '.gpi{position:absolute;inset:0;background:#f4f4f4;display:flex;align-items:center;justify-content:center}',
    '.gpi video{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:contain;display:block;background:#f4f4f4;z-index:1}.gpi video.gp-top{z-index:2}',
    '.gp.full .gpi,.gp.full .gpi video{background:#000}',
    '.gp-rot{display:none;position:absolute;left:max(12px,env(safe-area-inset-left));top:max(12px,env(safe-area-inset-top));z-index:2;width:44px;height:44px;padding:0;border-radius:50%;border:0;background:#fff;color:#221a3a;font:700 26px system-ui,sans-serif;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(0,0,0,.3);cursor:pointer}.gp.full .gp-rot{display:flex}',
    '.gp.full.rot .gp-frame{inset:auto;top:0;left:0;width:100vh;height:100vw;transform-origin:top left;transform:translateX(100vw) rotate(90deg)}',
    '@supports(height:100dvh){.gp.full.rot .gp-frame{width:100dvh;height:100dvw;transform:translateX(100dvw) rotate(90deg)}}',
    '.gp-fbar{display:none}.gp.full .gp-fbar{display:flex;position:absolute;left:0;right:0;bottom:0;z-index:6;align-items:center;gap:12px;padding:30px max(16px,env(safe-area-inset-right)) max(12px,env(safe-area-inset-bottom)) max(16px,env(safe-area-inset-left));background:linear-gradient(transparent,rgba(0,0,0,.8));color:#fff;opacity:0;transition:opacity .25s;pointer-events:none}.gp.full .gp-fbar.on{opacity:1;pointer-events:auto}.gp-fseek{flex:1 1 auto;min-width:0;height:24px;margin:0;accent-color:#881cd6;cursor:pointer}.gp-fcnt{font:600 14px system-ui,sans-serif;white-space:nowrap}.gp.full .gp-sub{transition:bottom .25s}.gp.full.bar .gp-sub{bottom:76px}',
    '.gp-sub{position:absolute;left:50%;bottom:4%;transform:translateX(-50%);z-index:5;width:max-content;max-width:92%;padding:.35em .7em;border-radius:8px;background:rgba(0,0,0,.78);color:#fff;font:600 clamp(14px,2.6vw,26px)/1.35 system-ui,sans-serif;text-align:center;pointer-events:none}.gp-sub[hidden]{display:none}.gp.full{--sw:min(100vw,177.78vh)}.gp.full{--sw:min(100dvw,177.78dvh)}.gp.full.rot{--sw:min(100vh,177.78vw)}.gp.full.rot{--sw:min(100dvh,177.78dvw)}.gp.full .gp-sub{font-size:clamp(16px,calc(var(--sw)*.03),32px);max-width:calc(var(--sw)*.94)}',
    '.gp-ctl [data-cc][aria-pressed="true"]{background:#881cd6!important;color:#fff!important;border-color:#881cd6!important}',
    '.gp-br{flex:0 0 100%;height:0;margin:0;padding:0}.gp-seek{flex:1 1 160px;min-width:0;height:28px;margin:0;accent-color:#881cd6;cursor:pointer;touch-action:none}',
    '.gp-ctl .gp-seek{order:-3}.gp-ctl .gp-cnt{order:-2}.gp-ctl .gp-br{order:-1}.gp:not(.full) .gp-sub{position:static;transform:none;left:auto;bottom:auto;width:auto;max-width:none;margin:8px 0 0;min-height:2.9em;display:flex;align-items:center;justify-content:center;box-sizing:border-box;font-size:clamp(15px,1.7vw,20px)}.gp:not(.full) .gp-sub[hidden]{display:none}.gp.cc-on:not(.full) .gp-sub[hidden]{display:flex;visibility:hidden}',
    '.gp-ctl .gp-cnt{white-space:nowrap}.gp-ctl [data-l] .gp-ic{display:inline!important}',
    '@media (max-width:600px){.gp-br{display:none}.gp-ctl .gp-seek{grid-column:1/-1;width:100%;height:34px}.gp-ctl .gp-cnt{grid-column:1/-1;text-align:right;font-size:15px}.gp-ctl{grid-template-columns:2fr repeat(5,1fr)!important}}',
    ''
  ].join('\n');
  document.head.appendChild(css);

  H.imgPlayer = function (host, ep, meta) {
    meta = meta || { q: 0, of: 1 };
    var TT = (BT.QT && BT.QT[ep.title]) || ep.title, chunks = ep.imgs.map(function (c) { return { say: c.say, a: 0, b: Math.max(0.3, c.end - c.start), think: !!c.think, sl: c.sl }; });
    function seen(j) { return meta.n && H.isDone ? H.isDone(meta.n, 'w' + j) : false; }
    function markSeen() {
      if (!meta.n || !H.markDone || seen(meta.q)) return;
      H.markDone(meta.n, 'w' + meta.q);
      var b = host.querySelector('.gp-q[data-q="' + meta.q + '"]'); if (b) { b.classList.add('seen'); var d = b.querySelector('.gp-dot'); if (d) d.textContent = '✓'; }
    }
    var list = (meta.titles && meta.titles.length > 1) ? '<details class="gp-list"' + (window.innerWidth > 700 ? ' open' : '') + '><summary class="gp-list-h">Questions in this Watch lesson</summary><ul>' +
      meta.titles.map(function (tt, j) { return '<li><button type="button" class="gp-q' + (j === meta.q ? ' on' : '') + (seen(j) ? ' seen' : '') + '" data-q="' + j + '"' + (j === meta.q ? ' aria-current="true"' : '') + '><span class="gp-dot" aria-hidden="true">' + (seen(j) ? '✓' : j === meta.q ? '▶' : '') + '</span>' + (seen(j) ? '<span class="sr-only">Watched: </span>' : '') + tt + '</button></li>'; }).join('') + '</ul></details>' : '';
    host.innerHTML = list + '<div class="gp"><div class="gp-frame"><div class="gpi" role="img" aria-label="Lesson slide"></div><div class="gp-sub" aria-live="off" hidden></div><button class="gp-fpp" type="button" aria-label="Pause"></button><button class="gp-rot" type="button" aria-label="Rotate to landscape"></button><button class="gp-close" type="button" aria-label="Close full screen">✕</button><div class="gp-fbar"><input class="gp-fseek" type="range" min="0" max="1000" value="0" step="1" aria-label="Video position"><span class="gp-fcnt">0:00 / 0:00</span></div></div>' +
      '<div class="gp-ctl"><button class="btn" type="button" data-p></button>' +
      '<button class="btn ghost" type="button" data-r aria-label="Start again"><span class="gp-ic" aria-hidden="true">↺</span><span class="gp-tx">Start again</span></button>' +
      '<button class="btn ghost" type="button" data-pl aria-label="Previous lesson"><span class="gp-ic" aria-hidden="true">⏮</span><span class="gp-tx">⏮ Previous lesson</span></button>' +
      '<button class="btn ghost" type="button" data-nl aria-label="Next lesson"><span class="gp-ic" aria-hidden="true">⏭</span><span class="gp-tx">Next lesson ⏭</span></button>' +
      '<button class="btn ghost" type="button" data-cc aria-label="Subtitles" aria-pressed="false"><span class="gp-ic" aria-hidden="true">CC</span><span class="gp-tx">Subtitles</span></button>' +
      '<button class="btn ghost" type="button" data-l aria-label="Landscape video"><span class="gp-ic" aria-hidden="true" style="font-size:22px">⟳</span></button>' +
      '<button class="btn ghost" type="button" data-f aria-label="Full screen"><span class="gp-ic" aria-hidden="true">⛶</span><span class="gp-tx">Full screen</span></button>' +
      '<span class="gp-br"></span><input class="gp-seek" type="range" min="0" max="1000" value="0" step="1" aria-label="Video position"><span class="gp-cnt">0:00 / 0:00</span></div>' +
      '<div class="gp-vs"><label>Voice <select data-vv></select></label><label>Reading speed <select data-vr><option value="0.8">Slower</option><option value="1">Normal</option><option value="1.2">Faster</option></select></label></div>' +
      '<p class="note" style="margin:0" data-note></p></div>';
    var root = host.querySelector('.gp'), frame = root.querySelector('.gp-frame'), stage = root.querySelector('.gpi');
    var pb = root.querySelector('[data-p]'), seekBar = root.querySelector('.gp-seek'), cnt = root.querySelector('.gp-cnt'), note = root.querySelector('[data-note]');
    var cum = [0], dragging = false;
    /* Subtitles (CC): the written narration of the part being read; on by default, the choice is remembered. */
    var capEl = frame.querySelector('.gp-sub'), ccBtn = root.querySelector('[data-cc]'), ccOn = false;
    try { ccOn = localStorage.getItem('ms_cc2') !== '0'; } catch (e) { /* ignore */ }
    function capShow(i) { root.classList.toggle('cc-on', ccOn); if (ccOn && i >= 0 && chunks[i]) { capEl.textContent = chunks[i].say; capEl.hidden = false; } else { capEl.hidden = true; } }
    function ccSet(on) { ccOn = on; ccBtn.setAttribute('aria-pressed', on ? 'true' : 'false'); try { localStorage.setItem('ms_cc2', on ? '1' : '0'); } catch (e) { /* ignore */ } capShow(shown); }
    ccBtn.addEventListener('click', function () { ccSet(!ccOn); });
    ccBtn.setAttribute('aria-pressed', ccOn ? 'true' : 'false'); frame.after(capEl); root.classList.toggle('cc-on', ccOn);
    /* Natural pacing: a short rest after every sentence, and a longer one when the slide changes
       (the new slide appears first, then a moment later the voice starts). */
    function slideChg(j) { return j + 1 < chunks.length && chunks[j + 1].sl !== chunks[j].sl; }
    function restAfter(j) { return j + 1 >= chunks.length ? 0 : (slideChg(j) ? 1.8 : 0.8); }
    chunks.forEach(function (c, j) { cum.push(cum[j] + Math.max(0.3, c.b - c.a) + restAfter(j)); });
    var total = cum[chunks.length] || 1;
    function fmt(x) { x = Math.max(0, Math.round(x)); return Math.floor(x / 60) + ':' + ('0' + (x % 60)).slice(-2); }
    var fseek = frame.querySelector('.gp-fseek'), fcnt = frame.querySelector('.gp-fcnt'), fbar = frame.querySelector('.gp-fbar'), fTimer = null;
    function showTime(x) { var tt = fmt(x) + ' / ' + fmt(total); cnt.textContent = tt; fcnt.textContent = tt; if (!dragging) { seekBar.value = Math.round(Math.min(1, x / total) * 1000); fseek.value = seekBar.value; } }
    /* Full screen: the position bar and time left appear when the cursor moves (or the screen is touched), then fade away. */
    function flashBar(hold) {
      if (!root.classList.contains('full')) return;
      fbar.classList.add('on'); root.classList.add('bar'); clearTimeout(fTimer);
      fTimer = setTimeout(function () { if (dragging || fbar.matches(':hover')) return flashBar(); fbar.classList.remove('on'); root.classList.remove('bar'); }, hold || 2800);
    }
    function partAt(x) { for (var j = chunks.length - 1; j >= 0; j--) if (x >= cum[j] - 0.001) return j; return 0; }
    var tick = null, idx = 0, playing = false, token = 0, timer = null, shown = -1, vid = null, pool = [];
    /* Each part is its own short clip (no jumping about inside one long file, which some servers cannot do), and the next clip is loaded in advance. */
    var base = ep.video.replace(/\.mp4$/, '');
    for (var pi = 0; pi < 2; pi++) { var el = document.createElement('video'); el.muted = true; el.setAttribute('playsinline', ''); el.preload = 'auto'; el.setAttribute('aria-label', 'Lesson animation'); el.__i = -1; stage.appendChild(el); pool.push(el); }
    var warmed = {};
    function warm(j) { if (j >= chunks.length || warmed[j] || !window.fetch) return; warmed[j] = 1; try { fetch(base + '/' + j + '.mp4').catch(function () {}); } catch (e) { /* ignore */ } }
    function useClip(i) {
      var el = pool[i % 2], o = pool[(i + 1) % 2], prevEl = vid;
      if (el.__i !== i) { el.__i = i; el.src = base + '/' + i + '.mp4'; }
      o.pause();
      /* Show the new clip only once its first picture is ready, so there is never a blank flash between parts. */
      function front() { if (vid === el) { o.classList.remove('gp-top'); el.classList.add('gp-top'); } if (i + 1 < chunks.length && o.__i !== i + 1 && vid === el) { o.__i = i + 1; o.src = base + '/' + (i + 1) + '.mp4'; } }
      if (el.readyState >= 2 || !prevEl || prevEl === el) { vid = el; front(); }
      else { var done = false, h = function () { if (done) return; done = true; el.removeEventListener('loadeddata', h); el.removeEventListener('playing', h); front(); }; el.addEventListener('loadeddata', h); el.addEventListener('playing', h); setTimeout(h, 400); }
      vid = el;
      for (var w = i + 2; w <= i + 5; w++) warm(w);
      return el;
    }
    useClip(0);
    function setPb(t) {
      var fp = root.querySelector('.gp-fpp'), on = t === 'Pause';
      if (fp) { fp.setAttribute('aria-label', on ? 'Pause' : 'Play'); fp.innerHTML = '<span aria-hidden="true">' + (on ? '❚❚' : '▶') + '</span> ' + (on ? 'Pause' : 'Play'); }
      pb.setAttribute('aria-label', t); pb.innerHTML = '<span class="gp-ic" aria-hidden="true">' + (on ? '❚❚' : '▶') + '</span><span class="gp-tx">' + (on ? '❚❚ Pause' : '▶ ' + t) + '</span>';
    }
    setPb('Play the lesson');
    root.querySelector('.gp-fpp').addEventListener('click', function () { pb.click(); });
    var okVoice = H.voiceOk && H.voiceOk();
    note.textContent = okVoice ? 'Your device reads this aloud. Choose the voice and reading speed above.' : 'The voice is not available here, so the slides play without sound.';
    {
      var vv = root.querySelector('[data-vv]'), vr = root.querySelector('[data-vr]');
      var fillV = function () { var src = document.getElementById('setVoice'); if (src) { vv.innerHTML = src.innerHTML; vv.value = src.value; } };
      fillV(); setTimeout(fillV, 900); try { speechSynthesis.addEventListener('voiceschanged', fillV); } catch (e) { /* ignore */ }
      var r0 = H.rateCur ? H.rateCur() : 1; vr.value = r0 <= 0.85 ? '0.8' : r0 >= 1.15 ? '1.2' : '1';
      var again = function () { if (playing) { stop(); playing = true; setPb('Pause'); cur = { stop: stop }; say(idx); } };
      vv.addEventListener('change', function () { if (H.setVoice) H.setVoice(vv.value); var src = document.getElementById('setVoice'); if (src) src.value = vv.value; again(); });
      vr.addEventListener('change', function () { if (H.setRate) H.setRate(Number(vr.value)); var src = document.getElementById('setRate'); if (src) src.value = vr.value; again(); });
    }
    var land = false;
    function setRot() { var fp = root.querySelector('.gp-rot'); if (fp) fp.textContent = land ? '⟲' : '⟳'; fp.setAttribute('aria-label', land ? 'Rotate to portrait' : 'Rotate to landscape'); }
    function unlockLand() { land = false; root.classList.remove('rot'); try { if (screen.orientation && screen.orientation.unlock) screen.orientation.unlock(); } catch (e) { /* ignore */ } setRot(); }
    function lockLand() {
      land = true; setRot();
      var fallback = function () { if (land && window.innerHeight > window.innerWidth) root.classList.add('rot'); };
      try {
        if (screen.orientation && screen.orientation.lock) screen.orientation.lock('landscape').then(function () { setTimeout(fallback, 500); }).catch(fallback);
        else fallback();
      } catch (e) { fallback(); }
    }
    function setFull(on, wantLand) {
      root.classList.toggle('full', on); if (on) frame.appendChild(capEl); else frame.after(capEl);
      if (on) setTimeout(function () { flashBar(2500); }, 150); else { fbar.classList.remove('on'); root.classList.remove('bar'); }
      if (!on) { unlockLand(); }
      try {
        if (on && document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().then(function () { if (wantLand) lockLand(); }).catch(function () { if (wantLand) lockLand(); });
        else if (on && wantLand) lockLand();
        if (!on && document.fullscreenElement) document.exitFullscreen().catch(function () {});
      } catch (e) { if (on && wantLand) lockLand(); }
    }
    root.querySelector('[data-f]').addEventListener('click', function () { setFull(true); });
    root.querySelector('[data-l]').addEventListener('click', function () { setFull(true, true); });
    root.querySelector('.gp-rot').addEventListener('click', function () { if (land) unlockLand(); else lockLand(); });
    setRot();
    root.querySelector('.gp-close').addEventListener('click', function () { setFull(false); });
    document.addEventListener('fullscreenchange', function () { if (!document.fullscreenElement && root.classList.contains('full')) { root.classList.remove('full'); unlockLand(); } });

    function seek(t) { try { vid.currentTime = Math.max(0, t); } catch (e) { /* not ready yet */ } }
    function show(i) {
      shown = i; var el = useClip(i), t = Math.max(0, chunks[i].b - 0.05);
      if (el.readyState >= 1) seek(t); else el.addEventListener('loadedmetadata', function h() { el.removeEventListener('loadedmetadata', h); if (shown === i && !playing) { vid = el; seek(t); } });
      showTime(cum[i]); capShow(i);
    }
    function nextLesson() {
      stop(); var ts = meta.titles || [];
      if (meta.q + 1 < ts.length) { H.__gpAutoplay = true; if (H.slideJump) H.slideJump(meta.q + 1); }
      else { var sn = document.getElementById('sNext'); if (sn) sn.click(); }
    }
    function prevLesson() {
      stop(); if (meta.q > 0) { H.__gpAutoplay = true; if (H.slideJump) H.slideJump(meta.q - 1); }
    }
    function endCard() {
      if (!root.isConnected) return; capEl.hidden = true; var old = frame.querySelector('.gp-end'); if (old) old.remove();
      var b = document.createElement('button'); b.type = 'button'; b.className = 'gp-end'; b.textContent = 'Next lesson →';
      b.addEventListener('click', nextLesson); frame.appendChild(b);
    }
    /* The animation follows the voice: its speed is matched to how fast the voice is speaking, word by word,
       so the highlights come when they are spoken. The 5 second think countdown always runs in real time. */
    function say(i) {
      shown = i; var my = ++token; useClip(i); clearTimeout(timer); var c = chunks[i], speechDone = false, atSb = false, vDone = false, fin = false, started = false, noVoice = !okVoice, poll = null, t0 = 0;
      var sb = c.think ? c.b - 5 : c.b, span = Math.max(0.3, sb - c.a), text = (S.speakable ? S.speakable(c.say) : c.say);
      showTime(cum[i]); capShow(i);
      var old = frame.querySelector('.gp-end'); if (old) old.remove();
      function rate(r) { try { vid.playbackRate = Math.max(0.25, Math.min(4, r)); } catch (e) { /* ignore */ } }
      function play() { var pr = vid.play(); if (pr && pr.catch) pr.catch(function () {}); }
      function next() {
        if (my !== token || !playing || !root.isConnected || fin) return; fin = true;
        root.classList.remove('gp-talk'); clearInterval(poll);
        if (i + 1 < chunks.length) {
          idx = i + 1; var chg = slideChg(i), tp = Date.now(), dd = Math.max(0.3, c.b - c.a);
          clearInterval(tick);
          tick = setInterval(function () { if (!dragging) showTime(Math.min(cum[i + 1], cum[i] + dd + (Date.now() - tp) / 1000)); }, 200);
          var alive = function () { return my === token && playing && root.isConnected; };
          timer = setTimeout(function () {
            if (!alive()) { clearInterval(tick); return; }
            if (chg) {
              useClip(i + 1);
              timer = setTimeout(function () { clearInterval(tick); if (alive()) say(idx); }, 1400);
            } else { clearInterval(tick); say(idx); }
          }, chg ? 400 : 800);
        }
        else { markSeen(); playing = false; idx = 0; setPb('Watch again'); endCard(); }
      }
      function onEnd() {
        if (speechDone) return; speechDone = true;
        if (atSb) { rate(1); if (c.think && vid.paused) play(); } else rate(4);
      }
      function begin() {
        if (started || my !== token) return; started = true; t0 = Date.now(); play();
      }
      function go1() {
        if (my !== token) return;
        if (vid.currentTime > 0.25) seek(0); started = true; t0 = Date.now(); var tStart = Date.now(); play();
        var words = text.split(/\s+/).length, ur = Math.min(1.1, (H.rateCur ? H.rateCur() : 1) * 0.82), d0 = words / (2.6 * ur);
        rate(noVoice ? 1 : span / d0);
        poll = setInterval(function () {
          if (my !== token) { clearInterval(poll); return; }
          var cur = vid.currentTime;
          if (!dragging) showTime(cum[i] + Math.max(0, Math.min(c.b - c.a, (Date.now() - tStart) / 1000)));
          var ended = vid.ended;
          if (!atSb && !ended && vid.paused) play();   /* never let the animation sit still while the lesson is playing */
          if (!atSb && started && (ended || cur >= sb - 0.02)) { atSb = true; if (!speechDone && !noVoice) vid.pause(); else { rate(1); if (vid.paused) play(); } }
          if (atSb && speechDone) {
            if (!c.think) { vDone = true; vid.pause(); clearInterval(poll); next(); }
            else if (ended || cur >= c.b - 0.02) { vDone = true; vid.pause(); clearInterval(poll); next(); }
          }
        }, 40);
        root.classList.add('gp-talk');
        if (noVoice) { speechDone = true; begin(); return; }
        try {
          speechSynthesis.cancel();
          var ut = new SpeechSynthesisUtterance(text); ut.lang = 'en-GB'; ut.rate = ur; ut.pitch = 1.02;
          var v = H.pickVoice ? H.pickVoice() : null; if (v) { ut.voice = v; ut.lang = v.lang; }
          ut.onstart = function () { t0 = Date.now(); };
          ut.onboundary = function (ev) {
            if (my !== token || speechDone || !started) return;
            var f = (ev.charIndex || 0) / Math.max(1, text.length), e = (Date.now() - t0) / 1000;
            if (f > 0.1 && e > 0.5 && !atSb) { var rem = e / f - e; rate((sb - vid.currentTime) / Math.max(0.3, rem)); if (vid.paused) play(); }
          };
          ut.onend = onEnd; ut.onerror = onEnd;
          speechSynthesis.speak(ut);
        } catch (e) { speechDone = true; begin(); }
      }
      if (vid.readyState >= 1) go1(); else vid.addEventListener('loadedmetadata', function h() { vid.removeEventListener('loadedmetadata', h); go1(); });
    }
    function stop() { token++; clearTimeout(timer); clearInterval(tick); playing = false; try { vid.pause(); vid.playbackRate = 1; } catch (e) { /* ignore */ } root.classList.remove('gp-talk'); try { if (okVoice) speechSynthesis.cancel(); } catch (e) { /* ignore */ } setPb(idx > 0 ? 'Keep watching' : 'Play the lesson'); }
    function go(i) { var was = playing; stop(); idx = Math.max(0, Math.min(chunks.length - 1, i)); if (was) { playing = true; setPb('Pause'); cur = { stop: stop }; say(idx); } else show(idx); }
    /* The space bar pauses and resumes the lesson, also in full screen. */
    {
      var spaceKey = function (ev) {
        if (!root.isConnected) { document.removeEventListener('keydown', spaceKey, true); document.removeEventListener('keyup', spaceUp, true); return; }
        if (ev.code !== 'Space' && ev.key !== ' ') return;
        var t = ev.target, tn = t && t.tagName;
        if (tn === 'INPUT' || tn === 'TEXTAREA' || tn === 'SELECT' || (t && t.isContentEditable)) return;
        var r = root.getBoundingClientRect(); if (!playing && !root.classList.contains('full') && (r.bottom < 0 || r.top > window.innerHeight)) return;
        ev.preventDefault(); ev.stopPropagation(); if (!ev.repeat) pb.click();
      };
      var spaceUp = function (ev) { if ((ev.code === 'Space' || ev.key === ' ') && root.isConnected) { var tn = ev.target && ev.target.tagName; if (tn !== 'INPUT' && tn !== 'TEXTAREA' && tn !== 'SELECT') ev.preventDefault(); } };
      document.addEventListener('keydown', spaceKey, true); document.addEventListener('keyup', spaceUp, true);
    }
    pb.addEventListener('click', function () { if (playing) { stop(); return; } cur = { stop: stop }; playing = true; setPb('Pause'); say(idx); });
    fseek.addEventListener('input', function () { dragging = true; var tt = fmt(fseek.value / 1000 * total) + ' / ' + fmt(total); cnt.textContent = tt; fcnt.textContent = tt; flashBar(); });
    fseek.addEventListener('change', function () { var x = fseek.value / 1000 * total; dragging = false; go(partAt(x)); flashBar(); });
    /* Mouse: the bar shows only while the cursor is in the bottom part of the screen, and goes away when the cursor moves up. Touch: a tap shows it for a few seconds. */
    function barHide() { clearTimeout(fTimer); fbar.classList.remove('on'); root.classList.remove('bar'); }
    function barShow() { fbar.classList.add('on'); root.classList.add('bar'); }
    frame.addEventListener('mousemove', function (e) {
      if (!root.classList.contains('full')) return;
      var r = frame.getBoundingClientRect(), y = root.classList.contains('rot') ? (e.clientX - r.left) / r.width : (e.clientY - r.top) / r.height;
      if (y > 0.82 || dragging) { clearTimeout(fTimer); barShow(); } else barHide();
    }, { passive: true });
    frame.addEventListener('mouseleave', function () { if (!dragging) barHide(); });
    frame.addEventListener('touchstart', function () { flashBar(); }, { passive: true });
    seekBar.addEventListener('input', function () { dragging = true; cnt.textContent = fmt(seekBar.value / 1000 * total) + ' / ' + fmt(total); });
    seekBar.addEventListener('change', function () { var x = seekBar.value / 1000 * total; dragging = false; go(partAt(x)); });
    root.querySelector('[data-nl]').addEventListener('click', nextLesson);
    var plb = root.querySelector('[data-pl]'); plb.addEventListener('click', prevLesson); if (!(meta.q > 0)) plb.disabled = true;
    root.querySelector('[data-r]').addEventListener('click', function () { stop(); idx = 0; shown = -1; cur = { stop: stop }; playing = true; setPb('Pause'); say(0); });
    host.querySelectorAll('[data-q]').forEach(function (bt) { bt.addEventListener('click', function () {
      var j = Number(bt.getAttribute('data-q')); if (j === meta.q) { if (!playing) pb.click(); return; }
      stop(); H.__gpAutoplay = true; if (H.slideJump) H.slideJump(j);
    }); });
    cur = { stop: stop }; show(0); host.__storyShow = show; host.__storyN = chunks.length;
    if (H.__gpAutoplay) { H.__gpAutoplay = false; setTimeout(function () { if (root.isConnected && !playing) pb.click(); }, 350); }
  };
})();
