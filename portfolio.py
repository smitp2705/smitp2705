#!/usr/bin/env python3
"""
Portfolio website generator for Smit Patel.

Usage:
    python portfolio.py

This writes a ready-to-publish `index.html` next to this file.
To publish: upload index.html to a repo named <username>.github.io
and turn on GitHub Pages (Settings > Pages > Deploy from a branch > main).

Edit the PROFILE section below, run the script again, and the site is rebuilt.
"""

import json
from pathlib import Path

# ======================= EDIT YOUR DETAILS HERE =======================
PROFILE = {
    "name": "Smit Patel",
    "githubUser": "smitp2705",
    "email": "smitp2705@gmail.com",
    "linkedin": "https://www.linkedin.com/in/patel-smit-457504373",
    # Your top 3 GitHub repositories (exact repo names).
    "featured": ["sql_smartmeter", "sales_powerbi", "sales_data_analysis"],
}

# Shown on a project card if the repo has no description on GitHub yet.
FALLBACK_DESCRIPTIONS = {
    "sql_smartmeter": "SQL project analysing smart meter data.",
    "sales_powerbi": "Sales dashboard built in Power BI.",
    "sales_data_analysis": "Exploratory analysis of sales data.",
}

OUTPUT_FILE = "index.html"
# ======================================================================

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__NAME__ – AI/ML and data analyst</title>
<meta name="description" content="Portfolio of Smit Patel, B.Tech student at Vishwakarma Government Engineering College (2025–2029) working in AI, machine learning and data analysis.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root{
    --paper:#EDF1F6;
    --surface:#F9FBFD;
    --ink:#142036;
    --muted:#55627A;
    --line:#CBD4E1;
    --c1:#2D5BE3;
    --c2:#E0503A;
    --c3:#13897A;
    --display:"Bricolage Grotesque", "Segoe UI", system-ui, sans-serif;
    --body:"Instrument Sans", "Segoe UI", system-ui, sans-serif;
  }
  @media (prefers-color-scheme: dark){
    :root{
      --paper:#0F1626;
      --surface:#162038;
      --ink:#E8EEF8;
      --muted:#9AA8C2;
      --line:#2A3752;
      --c1:#6F93FF;
      --c2:#FF8A73;
      --c3:#3FC9B5;
    }
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{
    margin:0;background:var(--paper);color:var(--ink);
    font-family:var(--body);font-size:1.0625rem;line-height:1.65;
    background-image:radial-gradient(var(--line) 1px, transparent 1px);
    background-size:28px 28px;
  }
  a{color:inherit}
  :focus-visible{outline:3px solid var(--c1);outline-offset:3px;border-radius:4px}
  .wrap{max-width:1120px;margin:0 auto;padding:0 24px}

  header.top{display:flex;justify-content:space-between;align-items:center;padding:22px 0}
  .brand{font-family:var(--display);font-weight:800;font-size:1.15rem;text-decoration:none;letter-spacing:-.01em}
  nav a{margin-left:22px;text-decoration:none;color:var(--muted);font-weight:500;font-size:.98rem}
  nav a:hover{color:var(--ink)}

  /* Hero */
  .hero{display:grid;grid-template-columns:1.05fr 1fr;gap:48px;align-items:center;padding:56px 0 88px}
  h1{
    font-family:var(--display);font-weight:800;line-height:.96;letter-spacing:-.035em;
    font-size:clamp(3rem,7.4vw,5.9rem);margin:0 0 26px;
  }
  .lede{font-size:1.2rem;max-width:34ch;color:var(--muted);margin:0 0 30px}
  .lede b{color:var(--ink);font-weight:600}
  .actions{display:flex;flex-wrap:wrap;gap:12px}
  .btn{
    display:inline-block;padding:12px 22px;border-radius:999px;font-weight:600;text-decoration:none;
    border:2px solid var(--ink);transition:background .15s,color .15s;
  }
  .btn.solid{background:var(--ink);color:var(--paper)}
  .btn.solid:hover{background:var(--c1);border-color:var(--c1);color:#fff}
  .btn.line:hover{background:var(--ink);color:var(--paper)}

  .plot-card{
    background:var(--surface);border:2px solid var(--ink);border-radius:18px;padding:14px 14px 12px;
    box-shadow:8px 8px 0 var(--ink);
  }
  #plot{display:block;width:100%;aspect-ratio:1/1;border-radius:10px;cursor:crosshair;touch-action:manipulation}
  .plot-bar{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 4px 2px;font-size:.92rem;color:var(--muted)}
  .plot-bar button{
    font:inherit;font-weight:600;color:var(--ink);background:transparent;border:2px solid var(--line);
    border-radius:999px;padding:5px 14px;cursor:pointer;
  }
  .plot-bar button:hover{border-color:var(--ink)}
  #status{font-variant-numeric:tabular-nums}

  /* Sections */
  section{padding:72px 0;border-top:2px solid var(--ink)}
  h2{font-family:var(--display);font-weight:700;font-size:clamp(1.9rem,4vw,2.7rem);letter-spacing:-.025em;line-height:1.1;margin:0 0 34px}
  .two{display:grid;grid-template-columns:1fr 1.4fr;gap:48px}
  .about p{margin:0 0 1.1em;max-width:62ch}

  .skills{margin:0}
  .skill-row{display:grid;grid-template-columns:200px 1fr;gap:20px;padding:18px 0;border-bottom:1px solid var(--line)}
  .skill-row:first-child{padding-top:0}
  .skill-row dt{font-family:var(--display);font-weight:700;font-size:1.1rem}
  .skill-row dd{margin:0;color:var(--muted)}

  .repos{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:22px}
  .repo{
    display:flex;flex-direction:column;background:var(--surface);border:2px solid var(--ink);
    border-radius:14px;padding:22px;text-decoration:none;min-height:190px;
  }
  .repo:nth-child(3n+1){border-top:8px solid var(--c1)}
  .repo:nth-child(3n+2){border-top:8px solid var(--c2)}
  .repo:nth-child(3n+3){border-top:8px solid var(--c3)}
  .repo h3{font-family:var(--display);font-size:1.3rem;margin:0 0 8px;letter-spacing:-.01em;word-break:break-word}
  .repo p{margin:0 0 auto;color:var(--muted);font-size:.98rem}
  .repo .meta{display:flex;gap:16px;margin-top:18px;font-size:.88rem;font-weight:500}
  .repo:hover{background:var(--paper)}
  .note{color:var(--muted);max-width:60ch}

  .edu{display:grid;grid-template-columns:150px 1fr;gap:20px;padding:6px 0}
  .edu .yrs{font-family:var(--display);font-weight:700;font-size:1.25rem}
  .edu h3{font-family:var(--display);font-size:1.35rem;margin:0 0 4px}
  .edu p{margin:0;color:var(--muted)}

  .contact-list{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:12px}
  footer{padding:36px 0 48px;color:var(--muted);font-size:.92rem;border-top:2px solid var(--ink)}

  @media (max-width:860px){
    .hero{grid-template-columns:1fr;gap:40px;padding-top:24px}
    .two{grid-template-columns:1fr;gap:20px}
    .skill-row,.edu{grid-template-columns:1fr;gap:4px}
    nav a{margin-left:14px}
  }
  @media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <a class="brand" href="#top">Smit Patel</a>
    <nav aria-label="Main">
      <a href="#about">About</a>
      <a href="#skills">Skills</a>
      <a href="#projects">Projects</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>

  <main id="top">
    <div class="hero">
      <div>
        <h1>Smit<br>Patel</h1>
        <p class="lede"><b>AI/ML and data analyst</b> in training. I turn messy data into models and answers people can use.</p>
        <div class="actions">
          <a class="btn solid" href="#projects">See my projects</a>
          <a class="btn line" id="gh-link" href="https://github.com/" target="_blank" rel="noopener">GitHub profile</a>
        </div>
      </div>

      <div class="plot-card">
        <canvas id="plot" role="img" aria-label="Animated k-means clustering: coloured points are grouped around three moving centres. Click to add points."></canvas>
        <div class="plot-bar">
          <span id="status">Clustering…</span>
          <button id="reset" type="button">Run again</button>
        </div>
      </div>
    </div>

    <section id="about" class="about">
      <div class="two">
        <h2>About me</h2>
        <div>
          <p>I’m Smit, a B.Tech student at Vishwakarma Government Engineering College, Gujarat, in the 2025–2029 batch. I work in artificial intelligence, machine learning and data analysis.</p>
          <p>I like the full path from raw data to a decision: cleaning it, finding the pattern, building a model, and explaining the result clearly. The animation above is k-means clustering, one of the first algorithms I learned. Click it to add your own points.</p>
          <p>I’m looking for projects, hackathons and internships where I can learn by building real things.</p>
        </div>
      </div>
    </section>

    <section id="skills">
      <div class="two">
        <h2>Skills</h2>
        <dl class="skills">
          <div class="skill-row"><dt>Languages</dt><dd>Python, SQL, C++</dd></div>
          <div class="skill-row"><dt>Data analysis</dt><dd>SQL, Advanced Excel, Pandas, NumPy, exploratory analysis, statistics</dd></div>
          <div class="skill-row"><dt>Visualisation</dt><dd>Power BI, Excel dashboards, Matplotlib, Seaborn</dd></div>
          <div class="skill-row"><dt>Machine learning</dt><dd>scikit-learn, TensorFlow, PyTorch, model evaluation</dd></div>
          <div class="skill-row"><dt>Tools</dt><dd>Git and GitHub, Jupyter, Google Colab, VS Code</dd></div>
        </dl>
      </div>
    </section>

    <section id="projects">
      <h2>Projects</h2>
      <div id="repos" class="repos" aria-live="polite"></div>
      <p id="repo-note" class="note"></p>
    </section>

    <section id="education">
      <div class="two">
        <h2>Education</h2>
        <div class="edu">
          <div class="yrs">2025 – 2029</div>
          <div>
            <h3>Bachelor of Technology</h3>
            <p>Vishwakarma Government Engineering College, Gujarat</p>
          </div>
        </div>
      </div>
    </section>

    <section id="contact">
      <h2>Let’s work together</h2>
      <p class="note" style="margin-bottom:26px">Have a project, a dataset or an opportunity? Send me a message.</p>
      <ul class="contact-list">
        <li><a class="btn solid" id="mail-link" href="mailto:">Email me</a></li>
        <li><a class="btn line" id="gh-link2" href="https://github.com/" target="_blank" rel="noopener">GitHub</a></li>
        <li><a class="btn line" id="li-link" href="https://www.linkedin.com/" target="_blank" rel="noopener">LinkedIn</a></li>
      </ul>
    </section>
  </main>

  <footer>© <span id="yr"></span> Smit Patel. Built with plain HTML, CSS and JavaScript.</footer>
</div>

<script>
/* ============ EDIT THESE THREE LINES ============ */
const CONFIG = __CONFIG_JSON__;
/* ================================================== */

document.getElementById('yr').textContent = new Date().getFullYear();
const ghUrl = "https://github.com/" + CONFIG.githubUser;
document.getElementById('gh-link').href = ghUrl;
document.getElementById('gh-link2').href = ghUrl;
document.getElementById('mail-link').href = "mailto:" + CONFIG.email;
document.getElementById('li-link').href = CONFIG.linkedin;

/* ---------- Projects: your 3 featured repos, details pulled live from GitHub ---------- */
(async function loadRepos(){
  const box = document.getElementById('repos');
  const note = document.getElementById('repo-note');
  const fallback = __FALLBACK_JSON__;
  const load = async name => {
    try {
      const r = await fetch("https://api.github.com/repos/" + CONFIG.githubUser + "/" + name);
      if (!r.ok) throw new Error(r.status);
      return await r.json();
    } catch (e) { return null; }
  };
  const data = await Promise.all(CONFIG.featured.map(load));
  CONFIG.featured.forEach((name, i) => {
    const r = data[i];
    const a = document.createElement('a');
    a.className = 'repo'; a.href = (r && r.html_url) || (ghUrl + "/" + name);
    a.target = '_blank'; a.rel = 'noopener';
    const h = document.createElement('h3'); h.textContent = name;
    const p = document.createElement('p');
    p.textContent = (r && r.description) || fallback[name] || "View this project on GitHub.";
    const m = document.createElement('div'); m.className = 'meta';
    m.textContent = r ? [r.language, r.stargazers_count ? "★ " + r.stargazers_count : ""].filter(Boolean).join("   ") : "";
    a.append(h, p, m); box.appendChild(a);
  });
  note.innerHTML = 'More work is on <a href="' + ghUrl + '?tab=repositories">my GitHub profile</a>.';
})();

/* ---------- Hero: live k-means clustering ---------- */
(function(){
  const cv = document.getElementById('plot'), ctx = cv.getContext('2d');
  const status = document.getElementById('status');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const K = 3;
  let W = 0, H = 0, pts = [], cents = [], targets = [], iter = 0, converged = false, lastStep = 0;

  const gauss = () => Math.sqrt(-2*Math.log(1-Math.random())) * Math.cos(2*Math.PI*Math.random());
  const col = i => getComputedStyle(document.documentElement).getPropertyValue('--c' + (i+1)).trim();

  function resize(){
    const r = cv.getBoundingClientRect(), d = window.devicePixelRatio || 1;
    W = r.width; H = r.height;
    cv.width = W*d; cv.height = H*d; ctx.setTransform(d,0,0,d,0,0);
  }
  function makePoints(){
    const centres = [[.24,.30],[.72,.27],[.50,.76]];
    pts = [];
    centres.forEach(c => { for(let i=0;i<34;i++) pts.push({x:c[0]+gauss()*.075, y:c[1]+gauss()*.075}); });
  }
  function seed(){
    targets = []; cents = [];
    for(let k=0;k<K;k++){
      const p = {x:.3+Math.random()*.4, y:.3+Math.random()*.4};
      targets.push({...p}); cents.push({...p});
    }
    iter = 0; converged = false; lastStep = performance.now();
  }
  function nearest(p, set){
    let b = 0, bd = Infinity;
    set.forEach((c,i) => { const d = (c.x-p.x)**2 + (c.y-p.y)**2; if(d<bd){bd=d;b=i;} });
    return b;
  }
  function step(){
    const sum = targets.map(() => ({x:0,y:0,n:0}));
    pts.forEach(p => { const k = nearest(p, targets); sum[k].x+=p.x; sum[k].y+=p.y; sum[k].n++; });
    let move = 0;
    sum.forEach((s,k) => {
      if(!s.n) return;
      const nx = s.x/s.n, ny = s.y/s.n;
      move += Math.hypot(nx-targets[k].x, ny-targets[k].y);
      targets[k] = {x:nx, y:ny};
    });
    iter++;
    if(move < .002) converged = true;
  }
  function draw(){
    ctx.clearRect(0,0,W,H);
    const ink = getComputedStyle(document.documentElement).getPropertyValue('--ink').trim();
    const line = getComputedStyle(document.documentElement).getPropertyValue('--line').trim();
    ctx.strokeStyle = line; ctx.lineWidth = 1;
    for(let i=1;i<5;i++){
      ctx.beginPath(); ctx.moveTo(W*i/5,0); ctx.lineTo(W*i/5,H); ctx.moveTo(0,H*i/5); ctx.lineTo(W,H*i/5); ctx.stroke();
    }
    pts.forEach(p => {
      ctx.fillStyle = col(nearest(p, cents));
      ctx.beginPath(); ctx.arc(p.x*W, p.y*H, 5, 0, 7); ctx.fill();
    });
    cents.forEach((c,k) => {
      ctx.lineWidth = 3; ctx.strokeStyle = ink; ctx.fillStyle = col(k);
      ctx.beginPath(); ctx.arc(c.x*W, c.y*H, 11, 0, 7); ctx.fill(); ctx.stroke();
    });
    status.textContent = converged ? "Converged after " + iter + " iterations" : "Iteration " + iter + "…";
  }
  function frame(t){
    cents.forEach((c,k) => { c.x += (targets[k].x-c.x)*.1; c.y += (targets[k].y-c.y)*.1; });
    if(!converged && t - lastStep > 900){ step(); lastStep = t; }
    draw(); requestAnimationFrame(frame);
  }
  function restart(){
    seed();
    if(reduce){ while(!converged && iter<30) step(); cents = targets.map(t => ({...t})); }
  }
  cv.addEventListener('click', e => {
    const r = cv.getBoundingClientRect();
    pts.push({x:(e.clientX-r.left)/r.width, y:(e.clientY-r.top)/r.height});
    converged = false; lastStep = performance.now();
    if(reduce){ while(!converged && iter<60) step(); cents = targets.map(t => ({...t})); }
  });
  document.getElementById('reset').addEventListener('click', restart);
  addEventListener('resize', resize);

  resize(); makePoints(); restart();
  if(reduce) draw(); 
  requestAnimationFrame(frame);
})();
</script>
</body>
</html>
"""


def build() -> Path:
    config = {k: v for k, v in PROFILE.items() if k != "name"}
    page = (
        TEMPLATE
        .replace("__CONFIG_JSON__", json.dumps(config, indent=2))
        .replace("__FALLBACK_JSON__", json.dumps(FALLBACK_DESCRIPTIONS, indent=2))
        .replace("__NAME__", PROFILE["name"])
    )
    out = Path(__file__).resolve().parent / OUTPUT_FILE
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    path = build()
    print(f"Portfolio generated: {path}")
    print("Open it in your browser, then upload it to GitHub Pages.")
