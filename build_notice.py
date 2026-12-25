#!/usr/bin/env python3
"""生成旧网址 /cuoti/ 的迁移通知页与各旧子路径入口。

所有页面都是自包含静态 HTML（内联 CSS / JS / SVG），不依赖外部资源。
"""
import os

BASE_URL = "https://phil0215.github.io/3brash/"
OLD_URL = "https://phil0215.github.io/cuoti/"

TEMPLATE = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>三把刷 · 网址已迁移</title>
<meta name="description" content="三把刷已启用新网址 phil0215.github.io/3brash/，旧网址将自动跳转。">
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#F4F6F9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0D0F14" media="(prefers-color-scheme: dark)">
<meta http-equiv="refresh" content="6;url=__BASE__">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='11' fill='%234F46E5'/%3E%3Cpath d='M11.5 14.5h17M13.5 20h13M16 25.5h8' fill='none' stroke='white' stroke-width='2.8' stroke-linecap='round'/%3E%3C/svg%3E">
<style>
:root{
  --bg:#F4F6F9;
  --surface:#FFFFFF;
  --surface-2:#F8F9FC;
  --ink:#141824;
  --ink-2:#465064;
  --ink-3:#788295;
  --line:#E2E6EF;
  --accent:#4F46E5;
  --accent-strong:#4338CA;
  --accent-soft:#EEF0FF;
  --on-accent:#FFFFFF;
  --shadow:0 24px 70px rgba(24,32,64,.10), 0 2px 8px rgba(24,32,64,.04);
  --btn-shadow:0 8px 22px rgba(79,70,229,.24);
  --ok:#0E9F6E;
}
@media (prefers-color-scheme: dark){
  :root{
    --bg:#0D0F14;
    --surface:#151923;
    --surface-2:#1B202D;
    --ink:#F3F5FA;
    --ink-2:#B7C0D2;
    --ink-3:#8A95AB;
    --line:#272F42;
    --accent:#818CF8;
    --accent-strong:#A5B4FC;
    --accent-soft:#22264A;
    --on-accent:#0D0F14;
    --shadow:0 24px 70px rgba(0,0,0,.48), 0 2px 8px rgba(0,0,0,.25);
    --btn-shadow:0 8px 22px rgba(129,140,248,.16);
    --ok:#34D399;
  }
}
*,*::before,*::after{box-sizing:border-box}
html{background:var(--bg);-webkit-text-size-adjust:100%}
body{
  margin:0;
  min-height:100vh;
  min-height:100dvh;
  display:flex;
  align-items:center;
  justify-content:center;
  padding:clamp(22px,5vw,52px) clamp(16px,4vw,32px);
  color:var(--ink);
  font-family:"HarmonyOS Sans SC","HarmonyOS Sans","PingFang SC","Microsoft YaHei UI","Noto Sans SC",system-ui,-apple-system,"Segoe UI",sans-serif;
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
  text-rendering:optimizeLegibility;
  background-color:var(--bg);
  background-image:
    radial-gradient(900px 520px at 10% -10%, rgba(79,70,229,.13), transparent 62%),
    radial-gradient(760px 460px at 96% 112%, rgba(124,108,246,.11), transparent 62%);
}
@media (prefers-color-scheme: dark){
  body{background-image:
    radial-gradient(900px 520px at 10% -10%, rgba(129,140,248,.13), transparent 62%),
    radial-gradient(760px 460px at 96% 112%, rgba(99,102,241,.09), transparent 62%);}
}
::selection{background:var(--accent-soft);color:var(--ink)}
.stage{width:min(100%,600px);display:flex;flex-direction:column;gap:16px}
.brand{display:flex;align-items:center;gap:10px;padding:0 4px}
.brand-mark{width:34px;height:34px;flex:none;border-radius:10px;box-shadow:0 6px 16px rgba(79,70,229,.22);display:block}
.brand-name{font-size:19px;font-weight:800;letter-spacing:-.02em;line-height:1}
.brand-sub{font-size:12px;font-weight:600;color:var(--ink-3);letter-spacing:.02em;margin-top:3px}
.card{
  position:relative;
  overflow:hidden;
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:24px;
  padding:clamp(24px,4.6vw,40px);
  box-shadow:var(--shadow);
  animation:card-in .32s ease both;
}
@keyframes card-in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.badge{
  display:inline-flex;align-items:center;gap:8px;
  padding:6px 11px;border-radius:999px;
  background:var(--accent-soft);color:var(--accent-strong);
  font-size:12.5px;font-weight:700;letter-spacing:.01em;line-height:1.2;
}
.badge-dot{width:6px;height:6px;border-radius:50%;background:currentColor;flex:none}
.badge-en{display:inline-flex;align-items:center;gap:8px;font-size:10.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.78}
.badge-en::before{content:"";width:1px;height:10px;background:currentColor;opacity:.32}
h1{
  margin:16px 0 10px;
  font-size:clamp(27px,5.2vw,36px);
  line-height:1.17;
  letter-spacing:-.035em;
  font-weight:800;
  text-wrap:balance;
}
h1 .hl{color:var(--accent)}
.lead{
  margin:0 0 24px;
  max-width:48ch;
  font-size:15px;
  line-height:1.72;
  color:var(--ink-2);
  text-wrap:pretty;
}
.nw{white-space:nowrap}
.addr-box{
  background:var(--surface-2);
  border:1px solid var(--line);
  border-radius:16px;
  padding:14px 16px;
  display:flex;
  flex-direction:column;
  gap:2px;
}
.addr-row{display:flex;align-items:center;gap:10px;min-height:34px}
.addr-tag{
  flex:0 0 42px;
  font-size:11.5px;
  font-weight:700;
  color:var(--ink-3);
  letter-spacing:.02em;
  white-space:nowrap;
}
.addr-row.new .addr-tag{color:var(--accent-strong)}
.addr-url{
  flex:1 1 auto;
  min-width:0;
  font-size:clamp(12.5px,3.5vw,14.5px);
  font-weight:680;
  letter-spacing:-.01em;
  line-height:1.4;
  color:var(--ink-2);
  text-decoration:none;
  overflow-wrap:anywhere;
  font-variant-numeric:tabular-nums;
}
.addr-row.old .addr-url{
  color:var(--ink-3);
  font-weight:560;
  text-decoration:line-through;
  text-decoration-thickness:1px;
}
.addr-row.new .addr-url{color:var(--ink);font-weight:760}
a.addr-url:hover{color:var(--accent-strong);text-decoration:underline;text-underline-offset:3px}
a.addr-url:focus-visible,.btn:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.addr-arrow{display:flex;align-items:center;height:18px;padding-left:15px;color:var(--ink-3)}
.addr-arrow svg{width:14px;height:14px;display:block}
.actions{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:22px}
.btn{
  appearance:none;
  height:46px;
  border-radius:12px;
  border:1px solid transparent;
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:8px;
  padding:0 18px;
  font-family:inherit;
  font-size:14.5px;
  font-weight:700;
  line-height:1;
  text-decoration:none;
  white-space:nowrap;
  cursor:pointer;
  transition:background-color .16s ease,border-color .16s ease,color .16s ease,transform .16s ease;
}
.btn svg{flex:none;display:block}
.btn.primary{
  flex:1 1 190px;
  background:var(--accent);
  color:var(--on-accent);
  box-shadow:var(--btn-shadow);
}
.btn.primary:hover{background:var(--accent-strong)}
.btn.primary:active{transform:translateY(1px)}
.btn.ghost{
  background:var(--surface);
  border-color:var(--line);
  color:var(--ink-2);
  padding:0 15px;
}
.btn.ghost:hover{border-color:var(--accent);color:var(--accent-strong)}
.btn.ghost.is-done{border-color:var(--ok);color:var(--ok)}
.status{margin-top:14px;display:flex;align-items:center;gap:8px;min-height:20px}
.countdown{margin:0;font-size:13.5px;font-weight:560;color:var(--ink-2);display:flex;align-items:baseline;gap:4px;font-variant-numeric:tabular-nums}
.countdown .num{font-size:15px;font-weight:800;color:var(--accent);min-width:1ch;text-align:right}
.progress{margin-top:10px;height:5px;border-radius:999px;background:var(--line);overflow:hidden}
.progress span{
  display:block;height:100%;width:100%;border-radius:inherit;
  background:linear-gradient(90deg,var(--accent),#7C6CF6);
  transform-origin:left center;
  animation:shrink 5s linear forwards;
}
@keyframes shrink{from{transform:scaleX(1)}to{transform:scaleX(0)}}
.foot{margin-top:22px;padding-top:16px;border-top:1px solid var(--line);display:flex;flex-direction:column;gap:6px}
.foot p{margin:0;font-size:12.5px;line-height:1.62;color:var(--ink-3)}
.foot strong{color:var(--ink-2);font-weight:650;overflow-wrap:anywhere}
.foot .en{font-size:11.5px;opacity:.86}
.toast{
  position:fixed;left:50%;bottom:22px;z-index:10;
  transform:translate(-50%,8px);
  max-width:calc(100vw - 32px);
  padding:9px 14px;border-radius:999px;
  background:var(--ink);color:var(--surface);
  font-size:12.5px;font-weight:650;line-height:1.4;
  box-shadow:0 10px 30px rgba(0,0,0,.18);
  opacity:0;pointer-events:none;
  transition:opacity .18s ease,transform .18s ease;
}
.toast.show{opacity:1;transform:translate(-50%,0)}
.sr-only{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
@media (max-width:420px){
  .stage{gap:14px}
  .card{padding:24px 20px;border-radius:22px}
  .lead{font-size:14.5px;margin-bottom:20px}
  .nw{white-space:nowrap}
.addr-box{padding:12px 13px}
  .addr-row{gap:8px}
  .addr-tag{flex-basis:40px}
  .addr-arrow{padding-left:13px}
  .actions{gap:8px}
  .btn{height:44px;font-size:14px}
  .btn.primary{padding:0 14px}
}
@media (max-width:380px){
  .btn.ghost.copy{padding:0;width:44px;flex:0 0 44px}
  .btn.ghost.copy span{display:none}
  .badge{font-size:12px;padding:5px 10px}
  .badge-en{font-size:9.5px}
}
@media (max-width:340px){
  .brand-sub{display:none}
  .card{padding:22px 16px}
  .addr-tag{flex-basis:36px;font-size:11px}
  .addr-row{gap:6px}
  .addr-arrow{padding-left:10px}
}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .progress span{width:100%;opacity:.4}
}
</style>
</head>
<body>
<main class="stage">
  <header class="brand">
    <svg class="brand-mark" viewBox="0 0 40 40" aria-hidden="true">
      <defs>
        <linearGradient id="bm" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#6D5DF6"/>
          <stop offset="1" stop-color="#4338CA"/>
        </linearGradient>
      </defs>
      <rect width="40" height="40" rx="11" fill="url(#bm)"/>
      <path d="M11.5 14.5h17M13.5 20h13M16 25.5h8" fill="none" stroke="#fff" stroke-width="2.7" stroke-linecap="round"/>
    </svg>
    <span class="brand-name">三把刷</span>
    <span class="brand-sub">Sanbashua</span>
  </header>

  <section class="card" aria-labelledby="title">
    <div class="badge"><span class="badge-dot"></span>网址迁移通知<span class="badge-en">Site moved</span></div>
    <h1 id="title">三把刷已启用<span class="hl">新网址</span></h1>
    <p class="lead">三把刷已启用新网址，旧地址即将停用。<span class="nw">你的错题</span>、学习进度和设置不会受到影响，请更新<span class="nw">书签</span>后继续使用。</p>

    <div class="addr-box" aria-label="网址对照">
      <div class="addr-row old">
        <span class="addr-tag">旧网址</span>
        <span class="addr-url">phil0215.github.io/cuoti/</span>
      </div>
      <div class="addr-arrow" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15"/><path d="m6.5 13.5 5.5 5.5 5.5-5.5"/></svg>
      </div>
      <div class="addr-row new">
        <span class="addr-tag">新网址</span>
        <a class="addr-url" id="newUrlLink" href="__BASE__">phil0215.github.io/3brash/</a>
      </div>
    </div>

    <div class="actions">
      <a class="btn primary" id="goBtn" href="__BASE__">立即前往新网址
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>
      </a>
      <button type="button" class="btn ghost copy" id="copyBtn" aria-label="复制新网址" title="复制新网址">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6.5A2.5 2.5 0 0 1 7.5 4H15"/></svg>
        <span>复制网址</span>
      </button>
    </div>

    <div class="status">
      <p class="countdown" aria-hidden="true"><span class="num" id="sec">5</span><span>秒后自动跳转</span></p>
      <span class="sr-only" role="status">页面将在 5 秒后自动跳转到新网址</span>
    </div>
    <div class="progress" aria-hidden="true"><span id="bar"></span></div>

    <div class="foot">
      <p>旧网址即将停用，请将新网址加入书签：<strong>__BASE__</strong></p>
      <p class="en">Sanbashua has moved to a new address. Redirecting automatically&hellip;</p>
    </div>
  </section>
</main>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function () {
  var BASE = '__BASE__';
  var COUNTDOWN_SECONDS = 5;
  var toast = document.getElementById('toast');
  var toastTimer = 0;

  function showToast(text) {
    if (!toast) return;
    toast.textContent = text;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toast.classList.remove('show'); }, 1800);
  }

  function resolveTarget() {
    var path = location.pathname || '/';
    var hash = location.hash || '';
    var search = location.search || '';
    var isOld = /^\/cuoti(\/|$)/.test(path);

    if (isOld) {
      if (hash.indexOf('#/') === 0) return BASE + hash;
      var rel = path.replace(/^\/cuoti\/?/, '').replace(/\/+$/, '');
      var seg = (rel.split('/')[0] || '').toLowerCase();
      if (!seg || seg === 'index.html') return BASE + search + hash;
      if (seg === 'home') return BASE + '#/home';
      if (seg === 'math') {
        var mm = search.match(/[?&]id=([^&]+)/);
        return BASE + '#/notebook?mode=math' + (mm ? '&id=' + mm[1] : '');
      }
      if (seg === 'reading') {
        var mr = search.match(/[?&]id=([^&]+)/);
        return mr ? BASE + '#/notebook?mode=read&id=' + mr[1] : BASE + '#/reading';
      }
      if (['notebook', 'library', 'sat', 'settings', 'drill', 'analytics', 'plan'].indexOf(seg) >= 0) {
        return BASE + '#/' + seg + search;
      }
      return BASE;
    }

    if (hash.indexOf('#/') === 0) return BASE + hash;
    return BASE + search + hash;
  }

  var target = resolveTarget();
  var goBtn = document.getElementById('goBtn');
  var newUrlLink = document.getElementById('newUrlLink');
  function refreshTarget() {
    target = resolveTarget();
    if (goBtn) goBtn.setAttribute('href', target);
    if (newUrlLink) newUrlLink.setAttribute('href', target);
  }
  refreshTarget();
  window.addEventListener('hashchange', refreshTarget);

  var navigated = false;
  function go() {
    if (navigated) return;
    navigated = true;
    location.replace(resolveTarget());
  }
  if (goBtn) {
    goBtn.addEventListener('click', function (ev) {
      ev.preventDefault();
      go();
    });
  }

  var deadline = Date.now() + COUNTDOWN_SECONDS * 1000;
  var secEl = document.getElementById('sec');
  function tick() {
    var left = deadline - Date.now();
    if (left <= 0) {
      clearInterval(timer);
      if (secEl) secEl.textContent = '0';
      go();
      return;
    }
    var n = Math.ceil(left / 1000);
    if (secEl && secEl.textContent !== String(n)) secEl.textContent = String(n);
  }
  var timer = setInterval(tick, 100);

  var copyBtn = document.getElementById('copyBtn');
  function copyDone() {
    if (!copyBtn) return;
    copyBtn.classList.add('is-done');
    showToast('新网址已复制');
    setTimeout(function () { copyBtn.classList.remove('is-done'); }, 1600);
  }
  function legacyCopy() {
    try {
      var ta = document.createElement('textarea');
      ta.value = BASE;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand('copy');
      document.body.removeChild(ta);
      if (ok) copyDone();
      else showToast('复制失败，请手动复制新网址');
    } catch (e) {
      showToast('复制失败，请手动复制新网址');
    }
  }
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(BASE).then(copyDone, legacyCopy);
      } else {
        legacyCopy();
      }
    });
  }
})();
</script>
</body>
</html>
'''

# 旧版静态入口：全部给出同样清晰的通知页，并按旧路径映射到新站对应路由
OLD_ROUTES = ["home", "math", "reading", "notebook", "library", "sat", "settings", "drill", "analytics", "plan"]


def write(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def main() -> None:
    html = TEMPLATE.replace("__BASE__", BASE_URL)
    write("index.html", html)
    write("404.html", html)
    write("cuoti/index.html", html)
    for route in OLD_ROUTES:
        write(f"cuoti/{route}/index.html", html)
    write(".nojekyll", "")
    print("generated", 3 + len(OLD_ROUTES), "html files")


if __name__ == "__main__":
    main()