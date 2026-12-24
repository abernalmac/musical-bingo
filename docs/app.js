(() => {
  'use strict';

  const PLAY_MS = 16000;
  const CARD_COLS = 5;
  const SUSPENSE_MS = 3000;
  const REVEAL_MS = 7000;
  const REVEAL_FADE_IN_MS = 400;
  const REVEAL_FADE_OUT_MS = 1000;
  const LOAD_TIMEOUT_MS = 10000;
  const STORAGE_KEY = 'bingo-musical-state-v1';
  const LANG = {
    en: { label: 'English', cls: 'en' },
    es: { label: 'Español', cls: 'es' },
    ca: { label: 'Català', cls: 'ca' },
  };

  const $ = (id) => document.getElementById(id);
  const audio = $('audio');

  let songs = [];
  let byId = new Map();
  let cards = [];
  let state = null; // { queue: [ids], played: [ids], skipped: [ids], prize: 'line'|'bingo' }
  let phase = 'idle';
  let paused = false;
  let timer = null; // { end, remaining, duration, onTick, onEnd }
  let wakeLock = null;
  let roundToken = 0;
  let pausedByDialog = false;
  let needsRestart = false; // autoplay was blocked; resume must retry the round

  // ---------- helpers ----------
  function shuffle(arr) {
    const a = arr.slice();
    const rnd = new Uint32Array(a.length);
    crypto.getRandomValues(rnd);
    for (let i = a.length - 1; i > 0; i--) {
      const j = rnd[i] % (i + 1);
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function save() {
    if (state) localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }

  function loadSaved() {
    try {
      const s = JSON.parse(localStorage.getItem(STORAGE_KEY));
      if (s && Array.isArray(s.played) && s.played.length && Array.isArray(s.queue) && s.queue.length) return s;
    } catch (_) { /* ignore corrupt state */ }
    return null;
  }

  function toast(msg, ms = 3500) {
    const t = $('toast');
    t.textContent = msg;
    t.classList.remove('hidden');
    clearTimeout(toast._t);
    toast._t = setTimeout(() => t.classList.add('hidden'), ms);
  }

  function showScreen(id) {
    document.querySelectorAll('.screen').forEach((s) => s.classList.toggle('active', s.id === id));
  }

  function showPhase(name) {
    phase = name;
    document.querySelectorAll('.phase').forEach((p) => p.classList.toggle('active', p.id === `phase-${name}`));
  }

  function confetti(n = 80) {
    const box = $('confetti');
    const colors = ['#fa2d55', '#ff7a45', '#ffffff', '#b07cff', '#ffc24a'];
    for (let i = 0; i < n; i++) {
      const c = document.createElement('i');
      c.style.left = `${Math.random() * 100}vw`;
      c.style.background = colors[i % colors.length];
      c.style.animationDuration = `${2 + Math.random() * 2}s`;
      c.style.animationDelay = `${Math.random() * 0.5}s`;
      c.style.transform = `rotate(${Math.random() * 360}deg)`;
      box.appendChild(c);
      setTimeout(() => c.remove(), 5000);
    }
  }

  // ---------- pausable timer ----------
  function startTimer(duration, onTick, onEnd) {
    timer = { duration, end: performance.now() + duration, remaining: duration, onTick, onEnd };
    if (onTick) onTick(duration);
  }

  function cancelTimer() { timer = null; }

  setInterval(() => {
    if (!timer || paused) return;
    const rem = timer.end - performance.now();
    timer.remaining = rem;
    if (timer.onTick) timer.onTick(Math.max(0, rem));
    if (rem <= 0) {
      const t = timer;
      timer = null;
      t.onEnd();
    }
  }, 50);

  // ---------- audio ----------
  async function freshPreview(song) {
    try {
      const r = await fetch(`https://itunes.apple.com/lookup?id=${song.trackId}&country=ES`);
      const j = await r.json();
      const url = j.results && j.results[0] && j.results[0].previewUrl;
      if (url) song.preview = url;
      return url || null;
    } catch (_) {
      return null;
    }
  }

  function tryPlay(url) {
    return new Promise((resolve, reject) => {
      let done = false;
      const finish = (ok, err) => {
        if (done) return;
        done = true;
        clearTimeout(to);
        audio.removeEventListener('playing', onPlaying);
        audio.removeEventListener('error', onError);
        ok ? resolve() : reject(err);
      };
      const onPlaying = () => finish(true);
      const onError = () => finish(false, new Error('audio error'));
      const to = setTimeout(() => finish(false, new Error('timeout')), LOAD_TIMEOUT_MS);
      audio.addEventListener('playing', onPlaying);
      audio.addEventListener('error', onError);
      audio.volume = 1;
      audio.src = url;
      audio.currentTime = 0;
      const p = audio.play();
      if (p && p.catch) p.catch((e) => finish(false, e));
    });
  }

  async function playSong(song) {
    try {
      await tryPlay(song.preview);
      return true;
    } catch (e) {
      if (e && e.name === 'NotAllowedError') throw e;
      const url = await freshPreview(song);
      if (!url) return false;
      try {
        await tryPlay(url);
        return true;
      } catch (_) {
        return false;
      }
    }
  }

  function preload(song) {
    if (!song) return;
    const a = new Audio();
    a.preload = 'auto';
    a.src = song.preview;
  }

  // ---------- game flow ----------
  function newGame() {
    state = { queue: shuffle(songs.map((s) => s.id)), played: [], skipped: [], prize: 'line' };
    save();
    enterGame();
  }

  function enterGame() {
    showScreen('game');
    paused = false;
    $('pause-overlay').classList.add('hidden');
    setPauseButton(false);
    updateTopbar();
    requestWakeLock();
    nextRound();
  }

  function updateTopbar() {
    $('round-num').textContent = state.played.length;
    $('round-total').textContent = songs.length - state.skipped.length;
    const badge = $('prize-badge');
    badge.textContent = state.prize === 'line' ? 'Línia' : 'Bingo';
    badge.classList.toggle('bingo', state.prize === 'bingo');
  }

  async function nextRound() {
    const token = ++roundToken;
    cancelTimer();
    if (!state.queue.length) return finishGame();

    const song = byId.get(state.queue[state.queue.length - 1]);
    setBackdrop(null);
    showPhase('loading');

    let ok;
    try {
      ok = await playSong(song);
    } catch (e) {
      // Browser blocked autoplay: ask the host to press play.
      showPhase('loading');
      toast('El navegador ha bloquejat l\'àudio. Prem el botó de reproduir.');
      needsRestart = true;
      setPaused(true);
      return;
    }
    if (token !== roundToken) return;

    state.queue.pop();
    if (!ok) {
      state.skipped.push(song.id);
      save();
      updateTopbar();
      toast(`No s'ha pogut reproduir una cançó; la saltem (no compta).`);
      return nextRound();
    }

    state.played.push(song.id);
    state.current = song.id;
    save();
    updateTopbar();
    preload(byId.get(state.queue[state.queue.length - 1]));
    if (paused) audio.pause();
    startPlaying(song, token);
  }

  function startPlaying(song, token) {
    showPhase('playing');
    const cd = $('countdown');
    const cur = $('time-cur');
    const bar = $('progress-bar');
    startTimer(PLAY_MS, (rem) => {
      cd.textContent = Math.ceil(rem / 1000);
      cur.textContent = fmt(PLAY_MS - rem);
      bar.style.width = `${100 - (rem / PLAY_MS) * 100}%`;
      if (rem < 800) audio.volume = Math.max(0, rem / 800);
    }, () => {
      audio.pause();
      audio.volume = 1;
      if (token !== roundToken) return;
      startSuspense(song, token);
    });
    if (paused) timer.remaining = PLAY_MS;
  }

  function startSuspense(song, token) {
    showPhase('suspense');
    startTimer(SUSPENSE_MS, null, () => {
      if (token !== roundToken) return;
      startReveal(song, token);
    });
  }

  function startReveal(song, token) {
    $('reveal-title').textContent = song.title;
    $('reveal-artist').textContent = song.artist;
    const lang = $('reveal-lang');
    lang.textContent = LANG[song.lang].label;
    lang.className = `lang ${LANG[song.lang].cls}`;
    const art = $('reveal-art');
    art.src = song.art || '';
    art.style.visibility = song.art ? 'visible' : 'hidden';
    art.parentElement.style.setProperty('--art', song.art ? `url("${song.art}")` : 'none');
    showPhase('reveal');
    setBackdrop(song.art);
    // Resume the song from where it stopped, fading in briefly and out at the end.
    audio.volume = 0;
    if (!paused) audio.play().catch(() => {});
    const bar = $('next-bar');
    const left = $('next-time');
    startTimer(REVEAL_MS, (rem) => {
      bar.style.width = `${100 - (rem / REVEAL_MS) * 100}%`;
      left.textContent = fmt(rem);
      audio.volume = Math.max(0, Math.min(1, (REVEAL_MS - rem) / REVEAL_FADE_IN_MS, rem / REVEAL_FADE_OUT_MS));
    }, () => {
      audio.pause();
      audio.volume = 1;
      if (token !== roundToken) return;
      nextRound();
    });
  }

  function setPauseButton(p) {
    const b = $('btn-pause');
    b.classList.toggle('is-paused', p);
    b.setAttribute('aria-label', p ? 'Continuar' : 'Pausa');
    b.title = p ? 'Continuar (espai)' : 'Pausa (espai)';
  }

  function fmt(ms) {
    const s = Math.max(0, Math.round(ms / 1000));
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
  }

  function setBackdrop(url) {
    const bg = $('bg-art');
    if (url) bg.style.backgroundImage = `url("${url}")`;
    bg.classList.toggle('on', !!url);
  }

  function setPaused(p) {
    if (p === paused) return;
    paused = p;
    $('pause-overlay').classList.toggle('hidden', !p);
    setPauseButton(p);
    if (p) {
      if (timer) timer.remaining = Math.max(0, timer.end - performance.now());
      audio.pause();
    } else {
      if (timer) {
        timer.end = performance.now() + timer.remaining;
        if (phase === 'playing' || phase === 'reveal') audio.play().catch(() => {});
      } else if (needsRestart) {
        needsRestart = false;
        nextRound();
      }
    }
  }

  function finishGame() {
    roundToken++;
    cancelTimer();
    audio.pause();
    audio.removeAttribute('src');
    paused = false;
    needsRestart = false;
    $('pause-overlay').classList.add('hidden');
    phase = 'idle';
    releaseWakeLock();
    setBackdrop(null);
    const list = $('end-list');
    list.innerHTML = '';
    state.played.forEach((id, i) => list.appendChild(songLi(byId.get(id), i + 1)));
    $('end-count').textContent = state.played.length;
    localStorage.removeItem(STORAGE_KEY);
    showScreen('end');
    confetti(150);
  }

  function songLi(song, n) {
    const li = document.createElement('li');
    li.dataset.n = n;
    li.innerHTML = `<img alt="" loading="lazy"><div class="t"><b></b><span></span></div><span class="lang ${song.lang}">${song.lang.toUpperCase()}</span>`;
    li.querySelector('img').src = song.art;
    li.querySelector('b').textContent = song.title;
    li.querySelector('.t span').textContent = song.artist;
    return li;
  }

  // Songs whose title is already known by players (revealed) or currently sounding count as played.
  function playedSet() {
    return new Set(state.played);
  }

  // ---------- dialogs ----------
  function openDialog(dlg) {
    pausedByDialog = !paused;
    if (!paused) setPaused(true);
    dlg.showModal();
  }

  function onDialogClose() {
    if (pausedByDialog) setPaused(false);
    pausedByDialog = false;
  }

  function openHistory() {
    const list = $('history-list');
    list.innerHTML = '';
    // most recent first; hide the current song while it's still a mystery
    const hideCurrent = phase === 'playing' || phase === 'suspense';
    const total = state.played.length;
    state.played.slice().reverse().forEach((id, i) => {
      if (i === 0 && hideCurrent) {
        const li = document.createElement('li');
        li.dataset.n = total;
        li.innerHTML = '<div class="thumb"><svg class="ico"><use href="#i-note"/></svg></div><div class="t"><b>Sonant ara</b><span>Es revelarà en acabar</span></div><span></span>';
        list.appendChild(li);
      } else {
        list.appendChild(songLi(byId.get(id), total - i));
      }
    });
    if (!total) list.innerHTML = '<li class="muted" data-n="">Encara no ha sonat cap cançó.</li>';
    openDialog($('dlg-history'));
  }

  function openCheck() {
    const picker = $('card-picker');
    picker.innerHTML = '';
    cards.forEach((c) => {
      const b = document.createElement('button');
      b.className = 'btn btn-num';
      b.textContent = c.card;
      b.onclick = () => renderCard(c);
      picker.appendChild(b);
    });
    $('card-grid').innerHTML = '';
    $('card-result').textContent = 'Tria el número de cartró.';
    $('card-result').className = 'card-result';
    $('btn-line-won').classList.add('hidden');
    openDialog($('dlg-check'));
  }

  function renderCard(card) {
    document.querySelectorAll('.btn-num').forEach((b) => b.classList.toggle('sel', +b.textContent === card.card));
    const played = playedSet();
    const grid = $('card-grid');
    grid.innerHTML = '';
    card.songs.forEach((id) => {
      const s = byId.get(id);
      const d = document.createElement('div');
      d.className = `cell${played.has(id) ? ' hit' : ''}`;
      d.innerHTML = '<b></b><small></small>';
      d.querySelector('b').textContent = s.title;
      d.querySelector('small').textContent = s.artist;
      grid.appendChild(d);
    });
    const total = card.songs.length;
    const rows = [...Array(total / CARD_COLS).keys()]
      .filter((r) => card.songs.slice(r * CARD_COLS, (r + 1) * CARD_COLS).every((id) => played.has(id)));
    rows.forEach((r) => {
      for (let k = 0; k < CARD_COLS; k++) grid.children[r * CARD_COLS + k].classList.add('line');
    });
    const hits = card.songs.filter((id) => played.has(id)).length;
    const res = $('card-result');
    const lineBtn = $('btn-line-won');
    lineBtn.classList.add('hidden');
    if (hits === total) {
      res.textContent = `BINGO! El cartró ${card.card} és complet.`;
      res.className = 'card-result win';
      confetti(200);
    } else if (rows.length) {
      res.textContent = `LÍNIA correcta · fila ${rows.map((r) => r + 1).join(', ')} · ${hits}/${total} cançons`;
      res.className = 'card-result ok';
      if (state.prize === 'line') {
        lineBtn.classList.remove('hidden');
        confetti(80);
      }
    } else {
      res.textContent = `Encara no · ${hits}/${total} cançons han sonat`;
      res.className = 'card-result no';
    }
  }

  // ---------- wake lock ----------
  async function requestWakeLock() {
    try {
      if ('wakeLock' in navigator) wakeLock = await navigator.wakeLock.request('screen');
    } catch (_) { /* not critical */ }
  }

  function releaseWakeLock() {
    if (wakeLock) wakeLock.release().catch(() => {});
    wakeLock = null;
  }

  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible' && phase !== 'idle') requestWakeLock();
  });

  // ---------- wiring ----------
  async function init() {
    [songs, cards] = await Promise.all([
      fetch('songs.json').then((r) => r.json()),
      fetch('cards.json').then((r) => r.json()),
    ]);
    byId = new Map(songs.map((s) => [s.id, s]));
    $('btn-resume-game').classList.toggle('hidden', !loadSaved());

    $('btn-start').onclick = newGame;
    $('btn-start').disabled = false;
    $('btn-resume-game').onclick = () => {
      state = loadSaved();
      if (!state.prize) state.prize = 'line';
      if (!state.skipped) state.skipped = [];
      enterGame();
    };
    $('btn-pause').onclick = () => setPaused(!paused);
    $('btn-history').onclick = openHistory;
    $('btn-check').onclick = openCheck;
    $('btn-finish').onclick = () => openDialog($('dlg-finish'));
    $('btn-finish-yes').onclick = () => {
      pausedByDialog = false;
      $('dlg-finish').close();
      finishGame();
    };
    $('btn-line-won').onclick = () => {
      state.prize = 'bingo';
      save();
      updateTopbar();
      $('btn-line-won').classList.add('hidden');
      toast('Línia cantada! Ara juguem a BINGO');
    };
    $('btn-home').onclick = () => {
      $('btn-resume-game').classList.add('hidden');
      showScreen('home');
    };
    document.querySelectorAll('dialog').forEach((d) => d.addEventListener('close', onDialogClose));
    document.addEventListener('keydown', (e) => {
      if (e.code === 'Space' && $('game').classList.contains('active') && !document.querySelector('dialog[open]')) {
        e.preventDefault();
        setPaused(!paused);
      }
    });
  }

  init().catch((e) => {
    console.error(e);
    toast('Error carregant les cançons. Recarrega la pàgina.', 10000);
  });
})();
