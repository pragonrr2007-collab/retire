
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>J.A.R.V.I.S — F.O.R.G.E Neural Interface</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=JetBrains+Mono:wght@300;400;500;700&display=swap" rel="stylesheet">
<!-- CodeMirror -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/xml/xml.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/css/css.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/htmlmixed/htmlmixed.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/edit/matchbrackets.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/edit/closebrackets.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/addon/selection/active-line.min.js"></script>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --cyan:#00f5ff;--dim:rgba(0,245,255,0.12);--border:rgba(0,245,255,0.18);--bg:#000;
  --mono:'Share Tech Mono',monospace;--head:'Orbitron',sans-serif;--jb:'JetBrains Mono',monospace;
  --accent:#00d4ff;--emerald:#00e5a0;--purple:#9d6eff;--amber:#ffc247;
}
html,body{width:100%;height:100%;background:#000;overflow:hidden;color:var(--cyan);font-family:var(--mono);cursor:crosshair}
#cvs{display:block;position:fixed;inset:0;z-index:0}
#sl{position:fixed;inset:0;z-index:1;pointer-events:none;background:repeating-linear-gradient(to bottom,transparent 0px,transparent 2px,rgba(0,0,0,.07) 2px,rgba(0,0,0,.07) 4px);opacity:.6}
.corner{position:fixed;z-index:2;pointer-events:none;width:24px;height:24px}
.corner svg{stroke:rgba(0,245,255,.2)}
.corner.tl{top:58px;left:4px}.corner.tr{top:58px;right:4px;transform:scaleX(-1)}
.corner.bl{bottom:4px;left:4px;transform:scaleY(-1)}.corner.br{bottom:4px;right:4px;transform:scale(-1,-1)}
.panel{background:rgba(0,0,0,0.55);border:1px solid var(--border);backdrop-filter:blur(14px) saturate(160%);border-radius:4px}
/* TOPBAR */
#topbar{position:fixed;top:0;left:0;right:0;z-index:20;height:52px;display:flex;align-items:center;padding:0 16px;border-bottom:1px solid var(--border);background:rgba(0,0,0,0.92);backdrop-filter:blur(20px);gap:12px}
#topbar .logo{font-family:var(--head);font-size:12px;font-weight:900;letter-spacing:4px;color:var(--cyan);text-shadow:0 0 18px var(--cyan)}
.sep{flex:1}
#conn-badge{display:flex;align-items:center;gap:6px}
#conn-dot{width:7px;height:7px;border-radius:50%;background:#444;transition:background .5s,box-shadow .5s}
#conn-dot.connecting{background:#f59e0b;box-shadow:0 0 8px #f59e0b;animation:pdot 1s infinite}
#conn-dot.connected{background:var(--cyan);box-shadow:0 0 10px var(--cyan)}
#conn-dot.error{background:#f87171;box-shadow:0 0 8px #f87171}
#conn-label{color:rgba(0,245,255,0.5);font-size:9px;letter-spacing:2px}
#vol-bar-wrap{display:flex;align-items:flex-end;gap:2px;height:22px}
.vs{width:3px;border-radius:2px;transition:height .08s,background .08s;background:rgba(0,245,255,0.15)}
/* INIT OVERLAY */
#init{position:fixed;inset:0;z-index:50;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;background:radial-gradient(ellipse at center,rgba(0,30,40,.9) 0%,rgba(0,0,0,.98) 70%);transition:opacity .8s}
#init.fo{opacity:0;pointer-events:none}
.ilogo{font-family:var(--head);font-size:32px;font-weight:900;letter-spacing:12px;color:var(--cyan);text-shadow:0 0 40px var(--cyan),0 0 80px rgba(0,245,255,.3);animation:glitch 3s infinite}
.isub{font-size:10px;letter-spacing:4px;color:rgba(0,245,255,.35)}
#ibtn{border:1px solid rgba(0,245,255,.35);color:var(--cyan);background:rgba(0,245,255,.04);cursor:pointer;padding:12px 36px;border-radius:3px;font-family:var(--mono);font-size:11px;letter-spacing:4px;text-transform:uppercase;transition:all .35s}
#ibtn:hover{background:rgba(0,245,255,.12);border-color:var(--cyan);box-shadow:0 0 28px rgba(0,245,255,.2)}
.init-status{font-size:9px;letter-spacing:2px;color:rgba(0,245,255,.4);text-align:center;min-height:18px}
/* JARVIS TRANSCRIPT */
#tp{position:fixed;top:64px;right:16px;bottom:90px;width:320px;z-index:20;display:flex;flex-direction:column;transform:translateX(340px);transition:transform .5s cubic-bezier(.19,1,.22,1)}
#tp.open{transform:translateX(0)}
#tp .ph{padding:8px 12px;border-bottom:1px solid var(--border);font-size:8px;letter-spacing:3px;color:rgba(0,245,255,.45);display:flex;align-items:center;gap:8px}
.dlive{width:5px;height:5px;border-radius:50%;background:var(--cyan);animation:pdot 1.2s infinite}
#log{flex:1;overflow-y:auto;padding:10px 12px;display:flex;flex-direction:column;gap:12px;scrollbar-width:thin;scrollbar-color:var(--border) transparent}
.msg{display:flex;flex-direction:column;gap:3px;animation:fs .35s ease forwards}
.msg .role{font-size:8px;letter-spacing:3px;text-transform:uppercase;color:rgba(0,245,255,.35)}
.msg.assistant .role{color:rgba(0,245,255,.55)}
.msg .bubble{font-size:11px;line-height:1.65;color:rgba(0,245,255,.82);border-left:2px solid var(--border);padding-left:8px}
.msg.assistant .bubble{border-left-color:var(--cyan);color:rgba(0,245,255,.95)}
#pin,#pout{font-size:10px;line-height:1.6;color:rgba(0,245,255,.45);padding-left:8px;border-left:1px dashed var(--border);min-height:0}
/* INPUTBAR */
#inputbar{position:fixed;bottom:16px;left:50%;z-index:20;transform:translateX(-50%);width:min(560px,calc(100vw - 80px));display:flex;align-items:center;gap:8px;padding:8px 12px}
#txti{flex:1;background:transparent;border:none;outline:none;color:var(--cyan);font-family:var(--mono);font-size:12px;letter-spacing:1px;caret-color:var(--cyan)}
#txti::placeholder{color:rgba(0,245,255,.2)}
.bbtn{background:none;border:none;cursor:pointer;padding:5px;border-radius:3px;color:var(--cyan);opacity:.5;transition:opacity .2s,background .2s;display:flex;align-items:center;justify-content:center}
.bbtn:hover{opacity:1;background:var(--dim)}
.bbtn.active{opacity:1;color:#f87171}
#sbar{position:fixed;bottom:64px;left:50%;z-index:20;transform:translateX(-50%);font-size:8px;letter-spacing:3px;text-transform:uppercase;color:rgba(0,245,255,.3);transition:color .4s;pointer-events:none}
#sbar.active{color:rgba(0,245,255,.7)}
/* TOGGLES */
#ltog{position:fixed;top:64px;right:16px;z-index:25;background:rgba(0,0,0,.5);border:1px solid var(--border);color:rgba(0,245,255,.5);cursor:pointer;font-family:var(--mono);font-size:8px;letter-spacing:2px;text-transform:uppercase;padding:5px 10px;backdrop-filter:blur(12px);border-radius:3px;transition:all .25s}
#ltog:hover{color:var(--cyan);border-color:var(--cyan)}
#ltog.po{right:352px}
#stog{position:fixed;top:64px;left:16px;z-index:25;background:rgba(0,0,0,.5);border:1px solid var(--border);color:rgba(0,245,255,.5);cursor:pointer;font-family:var(--mono);font-size:8px;letter-spacing:2px;text-transform:uppercase;padding:5px 10px;backdrop-filter:blur(12px);border-radius:3px;transition:all .25s}
#stog:hover{color:var(--cyan);border-color:var(--cyan)}
#stog.po{left:212px}
/* LEFT ENGINE PANEL */
#lp{position:fixed;top:52px;left:0;bottom:0;width:200px;z-index:20;display:flex;flex-direction:column;overflow-y:auto;overflow-x:hidden;padding:8px 7px 14px;gap:10px;transform:translateX(-220px);transition:transform .5s cubic-bezier(.19,1,.22,1);background:rgba(0,0,0,.92);border-right:1px solid var(--border);backdrop-filter:blur(18px);scrollbar-width:thin}
#lp.open{transform:translateX(0)}
.lph{font-family:var(--head);font-size:7px;letter-spacing:3px;color:rgba(0,245,255,.4);text-transform:uppercase;border-bottom:1px solid rgba(0,245,255,.08);padding-bottom:3px;margin-bottom:3px}
.lf{margin-bottom:4px}
.lf label{font-size:7px;color:rgba(0,245,255,.35);letter-spacing:1px;display:block;margin-bottom:2px;text-transform:uppercase}
.lf input,.lf select{width:100%;background:rgba(0,0,0,.6);border:1px solid var(--border);color:var(--cyan);font-family:var(--mono);font-size:8px;padding:4px 6px;outline:none;border-radius:2px;transition:border-color .2s}
.lf input:focus,.lf select:focus{border-color:var(--cyan)}
.pills{display:flex;flex-wrap:wrap;gap:3px;margin:3px 0}
.pill{font-size:7px;padding:3px 6px;border:1px solid var(--border);color:rgba(0,245,255,.4);cursor:pointer;letter-spacing:1px;transition:all .2s;background:none;font-family:var(--mono);border-radius:2px}
.pill:hover,.pill.active{border-color:var(--cyan);color:var(--cyan);background:rgba(0,245,255,.08)}
.tbtn{width:100%;background:transparent;border:1px solid var(--cyan);color:var(--cyan);font-family:var(--mono);font-size:7px;letter-spacing:2px;padding:6px;cursor:pointer;transition:all .2s;text-transform:uppercase;border-radius:2px}
.tbtn:hover{background:var(--cyan);color:#000}
.cstat{font-size:8px;margin-top:4px;line-height:1.7;color:rgba(0,245,255,.35);white-space:pre-wrap;word-break:break-all}
/* FORGE PANEL */
#forge-wrap{position:fixed;top:64px;left:50%;transform:translateX(-50%);width:calc(100vw - 40px);max-width:1400px;bottom:90px;z-index:15;display:flex;flex-direction:column;background:rgba(0,0,0,.88);border:1px solid var(--border);border-radius:4px;backdrop-filter:blur(20px);overflow:hidden;transition:all .4s}
#forge-toggle{position:fixed;bottom:16px;right:16px;z-index:25;background:rgba(0,0,0,.7);border:1px solid var(--border);color:rgba(0,245,255,.6);cursor:pointer;font-family:var(--mono);font-size:8px;letter-spacing:3px;text-transform:uppercase;padding:6px 18px;backdrop-filter:blur(12px);border-radius:3px;transition:all .3s}
#forge-toggle:hover{color:var(--cyan);border-color:var(--cyan)}
#forge-toggle.active{color:var(--cyan);border-color:var(--cyan);background:rgba(0,245,255,.08)}
/* CODE MODULE CARD */
.code-module{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1px solid var(--border);border-radius:6px;background:rgba(0,245,255,.03);cursor:pointer;transition:all .2s;margin-top:2px}
.code-module:hover{border-color:var(--cyan);background:rgba(0,245,255,.07);box-shadow:0 0 14px rgba(0,245,255,.08)}
.code-module .cm-icon{width:32px;height:32px;flex-shrink:0;border:1px solid var(--border);border-radius:6px;display:flex;align-items:center;justify-content:center;color:var(--cyan);font-size:13px;font-family:var(--jb)}
.code-module .cm-info{flex:1;min-width:0}
.code-module .cm-title{font-size:11px;letter-spacing:1px;color:rgba(0,245,255,.9);font-weight:600}
.code-module .cm-sub{font-size:9px;letter-spacing:1px;color:rgba(0,245,255,.4);margin-top:2px;text-transform:uppercase}
.code-module .cm-btn{flex-shrink:0;border:1px solid var(--border);color:var(--cyan);background:none;font-family:var(--mono);font-size:9px;letter-spacing:2px;padding:5px 10px;border-radius:3px;text-transform:uppercase;transition:all .2s;pointer-events:none}
.code-module:hover .cm-btn{border-color:var(--cyan);background:rgba(0,245,255,.1)}
/* TOASTS */
#toasts{position:fixed;top:64px;left:20px;z-index:30;display:flex;flex-direction:column;gap:6px;pointer-events:none}
.toast{font-size:9px;letter-spacing:1.5px;text-transform:uppercase;color:rgba(0,245,255,.75);background:rgba(0,0,0,.8);border:1px solid var(--border);border-left:2px solid var(--cyan);padding:6px 12px;backdrop-filter:blur(10px);border-radius:2px;animation:ti .3s ease forwards}

/* ── CODEMIRROR THEME (jarvis) ── */
.cm-s-jarvis.CodeMirror{
  background:transparent!important;
  font-family:'JetBrains Mono',monospace;
  font-size:12px;
  line-height:18px;
  color:rgba(0,245,255,.85);
}
.cm-s-jarvis .CodeMirror-gutters{background:rgba(0,0,0,.35)!important;border-right:1px solid rgba(0,245,255,.12)!important}
.cm-s-jarvis .CodeMirror-linenumber{color:rgba(0,245,255,.22)!important;font-family:'JetBrains Mono',monospace;font-size:11px}
.cm-s-jarvis .CodeMirror-cursor{border-left:1.5px solid var(--cyan)!important}
.cm-s-jarvis .CodeMirror-selected{background:rgba(0,245,255,.12)!important}
.cm-s-jarvis .CodeMirror-activeline-background{background:rgba(0,245,255,.04)!important}
.cm-s-jarvis .cm-tag{color:#7eb8f7;font-weight:600}
.cm-s-jarvis .cm-attribute{color:#9d6eff}
.cm-s-jarvis .cm-string{color:#00e5a0}
.cm-s-jarvis .cm-comment{color:rgba(0,245,255,.25);font-style:italic}
.cm-s-jarvis .cm-keyword{color:#00f5ff;font-weight:600}
.cm-s-jarvis .cm-def,.cm-s-jarvis .cm-variable-2{color:#ffc247}
.cm-s-jarvis .cm-number{color:#f97316}
.cm-s-jarvis .cm-property{color:#9d6eff}
.cm-s-jarvis .cm-atom{color:#00f5ff}
.cm-s-jarvis .cm-bracket{color:rgba(0,245,255,.8)}
.CodeMirror-scrollbar-filler,.CodeMirror-gutter-filler{background:transparent}
/* Scrollbars */
.CodeMirror ::-webkit-scrollbar{width:4px;height:4px}
.CodeMirror ::-webkit-scrollbar-track{background:transparent}
.CodeMirror ::-webkit-scrollbar-thumb{background:rgba(0,245,255,.15);border-radius:2px}

/* KEYFRAMES */
@keyframes pdot{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes fs{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
@keyframes ti{from{opacity:0;transform:translateX(-12px)}to{opacity:1;transform:translateX(0)}}
@keyframes glitch{0%,92%,100%{text-shadow:0 0 40px var(--cyan),0 0 80px rgba(0,245,255,.3)}93%{text-shadow:-3px 0 #f00,3px 0 #0ff,0 0 40px var(--cyan)}94%{text-shadow:3px 0 #f00,-3px 0 #0ff}95%{text-shadow:0 0 40px var(--cyan)}}
@keyframes forge-dot{0%,80%,100%{transform:scale(0.5);opacity:.3}40%{transform:scale(1);opacity:1}}
.dot-anim{animation:forge-dot 1.2s ease-in-out infinite}
/* SCROLLBARS */
#log::-webkit-scrollbar,#lp::-webkit-scrollbar{width:3px}
#log::-webkit-scrollbar-thumb,#lp::-webkit-scrollbar-thumb{background:rgba(0,245,255,.15)}
</style>
</head>
<body>
<div id="sl"></div>
<div class="corner tl"><svg width="24" height="24" fill="none" stroke-width="1"><path d="M0 24 L0 0 L24 0"/></svg></div>
<div class="corner tr"><svg width="24" height="24" fill="none" stroke-width="1"><path d="M0 24 L0 0 L24 0"/></svg></div>
<div class="corner bl"><svg width="24" height="24" fill="none" stroke-width="1"><path d="M0 24 L0 0 L24 0"/></svg></div>
<div class="corner br"><svg width="24" height="24" fill="none" stroke-width="1"><path d="M0 24 L0 0 L24 0"/></svg></div>
<canvas id="cvs"></canvas>

<!-- INIT -->
<div id="init">
  <div class="ilogo">JARVIS</div>
  <div class="isub">Just A Rather Very Intelligent System · F.O.R.G.E Edition</div>
  <div class="init-status" id="init-msg">Ready to initialize</div>
  <button id="ibtn">⚡ Initialize Neural Link</button>
  <div style="font-size:8px;letter-spacing:2px;color:rgba(0,245,255,.2);text-align:center;max-width:380px;line-height:1.9;margin-top:8px">
    All JARVIS AI responses are rendered live inside F.O.R.G.E<br>
    ☰ Engine → configure Ollama or Gemini AI to begin
  </div>
</div>

<!-- TOPBAR -->
<div id="topbar">
  <div class="logo">J.A.R.V.I.S // F.O.R.G.E</div>
  <span style="font-size:8px;letter-spacing:2px;color:rgba(0,245,255,.2)">v4.0 NEURAL · CM</span>
  <div class="sep"></div>
  <div id="vol-bar-wrap">
    <div class="vs" id="vs0" style="height:4px"></div><div class="vs" id="vs1" style="height:4px"></div>
    <div class="vs" id="vs2" style="height:4px"></div><div class="vs" id="vs3" style="height:4px"></div>
    <div class="vs" id="vs4" style="height:4px"></div><div class="vs" id="vs5" style="height:4px"></div>
    <div class="vs" id="vs6" style="height:4px"></div>
  </div>
  <div id="conn-badge"><div id="conn-dot"></div><span id="conn-label">OFFLINE</span></div>
</div>

<!-- ENGINE TOGGLE -->
<button id="stog">☰ Engine</button>
<!-- LEFT PANEL -->
<div id="lp">
  <div>
    <div class="lph">Active Engine</div>
    <div class="pills">
      <button class="pill active" id="p-ollama" onclick="J.setProvider('ollama')">Ollama</button>
      <button class="pill" id="p-gemini" onclick="J.setProvider('gemini')">Gemini</button>
    </div>
  </div>
  <div id="og">
    <div class="lph">Ollama</div>
    <div class="lf"><label>Host</label><input id="ohost" value="http://localhost:11434"/></div>
    <div class="lf"><label>Model</label><input id="omodel" value="llama3.2" oninput="J.syncModel()"/></div>
    <div class="lph" style="margin-top:5px">Quick Model</div>
    <div class="pills" id="mpills">
      <button class="pill active" onclick="J.pickModel('llama3.2')">llama3.2</button>
      <button class="pill" onclick="J.pickModel('mistral')">mistral</button>
      <button class="pill" onclick="J.pickModel('gemma3')">gemma3</button>
      <button class="pill" onclick="J.pickModel('phi4')">phi4</button>
      <button class="pill" onclick="J.pickModel('deepseek-r1')">deepseek-r1</button>
      <button class="pill" onclick="J.pickModel('qwen2.5')">qwen2.5</button>
    </div>
    <div style="margin-top:6px">
      <button class="tbtn" onclick="J.testOllama()">▶ Test Connection</button>
      <div class="cstat" id="ostat">Status: Not Tested</div>
    </div>
  </div>
  <div id="gg" style="display:none">
    <div class="lph">Gemini AI</div>
    <div class="lf"><label>API Key</label><input type="password" id="gkey" placeholder="AIza..." oninput="J.saveG()"/></div>
    <div class="lf"><label>Model</label><input id="gmodel" value="gemini-2.0-flash" oninput="J.saveG()"/></div>
    <div class="pills" id="gpills">
      <button class="pill active" onclick="J.pickGModel('gemini-2.0-flash')">2.0-flash</button>
      <button class="pill" onclick="J.pickGModel('gemini-2.5-flash')">2.5-flash</button>
      <button class="pill" onclick="J.pickGModel('gemini-2.5-pro')">2.5-pro</button>
    </div>
    <div style="margin-top:6px">
      <button class="tbtn" onclick="J.testGemini()">▶ Test Connection</button>
      <div class="cstat" id="gstat">Enter API Key above</div>
    </div>
  </div>
  <div>
    <div class="lph">Voice</div>
    <div class="lf"><label>Voice</label><select id="vsel"></select></div>
    <div class="lf"><label>Rate <span id="rval">1.0</span></label><input type="range" id="vrate" min="0.5" max="2" step="0.1" value="1" oninput="document.getElementById('rval').textContent=this.value" style="width:100%;accent-color:var(--cyan)"/></div>
    <div class="lf"><label>Pitch <span id="pval">0.9</span></label><input type="range" id="vpitch" min="0.5" max="2" step="0.1" value="0.9" oninput="document.getElementById('pval').textContent=this.value" style="width:100%;accent-color:var(--cyan)"/></div>
    <button class="tbtn" onclick="J.testVoice()">▶ Test Voice</button>
  </div>
  <div>
    <div class="lph">Forge Mode</div>
    <div class="lf"><label>Output Mode</label>
      <select id="forge-mode" onchange="J.setForgeMode(this.value)">
        <option value="code">Code Response</option>
        <option value="html">Live HTML Preview</option>
        <option value="auto">Auto-Detect</option>
      </select>
    </div>
    <div style="font-size:7px;color:rgba(0,245,255,.25);line-height:1.6;margin-top:3px">
      HTML: JARVIS replies rendered in F.O.R.G.E live preview<br>
      Code: Raw code in editor<br>
      Auto: Detects HTML/code automatically
    </div>
  </div>
  <div>
    <div class="lph">Session</div>
    <button class="tbtn" onclick="J.clearHistory()" style="border-color:rgba(248,113,113,.5);color:rgba(248,113,113,.8)">✕ Clear History</button>
  </div>
</div>

<!-- LOG TOGGLE -->
<button id="ltog">Logs ›</button>

<!-- TRANSCRIPT PANEL -->
<div id="tp" class="panel">
  <div class="ph"><div class="dlive"></div>Session<span class="sep"></span><span style="cursor:pointer;font-size:7px;letter-spacing:2px;color:rgba(0,245,255,.25)" onclick="document.getElementById('log').innerHTML=''">CLEAR</span></div>
  <div id="log"></div>
  <div style="padding:6px 12px;border-top:1px solid var(--border)"><div id="pin"></div><div id="pout"></div></div>
</div>

<div id="toasts"></div>
<div id="sbar">Standby</div>

<!-- FORGE TOGGLE -->
<button id="forge-toggle">⊡ Show F.O.R.G.E</button>
<!-- FORGE PANEL (CodeMirror-backed, vanilla JS — no React dependency) -->
<div id="forge-wrap" style="display:none;flex-direction:column;"></div>

<!-- INPUT BAR -->
<div id="inputbar" class="panel">
  <button class="bbtn" id="mbtn" title="Mute mic">
    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" id="msvg">
      <path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/>
      <path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/>
    </svg>
  </button>
  <input id="txti" type="text" placeholder="Talk to JARVIS — code appears in F.O.R.G.E…" autocomplete="off" spellcheck="false"/>
  <button class="bbtn" id="sbtn" title="Send">
    <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
      <line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>
    </svg>
  </button>
</div>

<script>
// ══════ PARTICLE ENGINE ══════
const cvs=document.getElementById('cvs'),ctx=cvs.getContext('2d');
let W,H,rx=0,ry=0,mouseX=0,mouseY=0,isAwake=false,smoothVol=0,engineReady=false;
const N=10000,tN=7000;
const pos=new Float32Array(N*3),stgt=new Float32Array(N*3),ttgt=new Float32Array(tN*3),col=new Float32Array(N*3);
function resize(){W=cvs.width=window.innerWidth;H=cvs.height=window.innerHeight}
function initP(){
  for(let i=0;i<N;i++){
    const th=Math.random()*Math.PI*2,ph=Math.acos(2*Math.random()-1),r=90+Math.random()*30,ii=i*3;
    stgt[ii]=r*Math.sin(ph)*Math.cos(th);stgt[ii+1]=r*Math.sin(ph)*Math.sin(th);stgt[ii+2]=r*Math.cos(ph);
    pos[ii]=stgt[ii]*3.5;pos[ii+1]=stgt[ii+1]*3.5;pos[ii+2]=stgt[ii+2]*3.5;
    const p=Math.random();col[ii]=.05+p*.05;col[ii+1]=.65+p*.35;col[ii+2]=.88+p*.12;
  }
  function raster(){
    const o=document.createElement('canvas');o.width=900;o.height=220;
    const oc=o.getContext('2d');oc.fillStyle='white';oc.font='900 60px Orbitron,sans-serif';
    oc.textAlign='center';oc.textBaseline='middle';oc.fillText('J.A.R.V.I.S',450,110);
    const img=oc.getImageData(0,0,900,220).data,pts=[];
    for(let y=0;y<220;y++)for(let x=0;x<900;x++)if(img[(y*900+x)*4+3]>120)pts.push({x:x-450,y:-(y-110),z:(Math.random()-.5)*10});
    for(let i=pts.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[pts[i],pts[j]]=[pts[j],pts[i]];}
    for(let i=0;i<tN;i++){const p=pts[i%pts.length];ttgt[i*3]=p.x*1.05;ttgt[i*3+1]=p.y*1.05;ttgt[i*3+2]=p.z;}
  }
  raster();document.fonts.ready.then(raster);
}
function proj(x,y,z){const fov=780,cz=480,s=fov/(fov+z+cz);return{x:x*s+W/2,y:-y*s+H/2,s}}
function tick(now){
  requestAnimationFrame(tick);if(!engineReady)return;
  ctx.fillStyle='#000';ctx.fillRect(0,0,W,H);ctx.globalCompositeOperation='lighter';
  rx+=(mouseY*.018-rx)*.05;ry+=(mouseX*.018-ry)*.05;
  const cxr=Math.cos(rx),sxr=Math.sin(rx),cym=Math.cos(ry),sym=Math.sin(ry);
  const ar=now*.00016,cya=Math.cos(ar+ry),sya=Math.sin(ar+ry);
  const vol=smoothVol,exp=1+(isAwake?vol*7:0),jit=isAwake?vol*16:0;
  for(let i=0;i<N;i++){
    const ii=i*3,isTxt=i<tN,isOuter=i>N*.68;
    let tx,ty,tz;
    if(isAwake&&isTxt){tx=ttgt[ii]+(Math.random()-.5)*jit;ty=ttgt[ii+1]+(Math.random()-.5)*(jit*.4);tz=ttgt[ii+2];}
    else{tx=stgt[ii];ty=stgt[ii+1];tz=stgt[ii+2];if(isOuter&&isAwake){tx*=exp;ty*=exp;tz*=exp;}}
    const lr=(isAwake&&isTxt)?.085:.05;
    pos[ii]+=(tx-pos[ii])*lr;pos[ii+1]+=(ty-pos[ii+1])*lr;pos[ii+2]+=(tz-pos[ii+2])*lr;
    let x=pos[ii],y=pos[ii+1],z=pos[ii+2];
    const cy2=isAwake&&isTxt?cym:cya,sy2=isAwake&&isTxt?sym:sya;
    const x1=x*cy2+z*sy2,z1=z*cy2-x*sy2,y2=y*cxr-z1*sxr,z2=z1*cxr+y*sxr;
    const p=proj(x1,y2,z2);
    if(p.x<-20||p.x>W+20||p.y<-20||p.y>H+20)continue;
    let br=.18+p.s*.82;if(isTxt&&isAwake)br*=1.7;if(isOuter&&isAwake)br*=(.25+vol*3);
    ctx.fillStyle=`rgb(${Math.floor(col[ii]*255*br)},${Math.floor(col[ii+1]*255*br)},${Math.floor(col[ii+2]*255*br)})`;
    const sz=(i%55===0?2.8:1.0)*p.s;ctx.fillRect(p.x-sz/2,p.y-sz/2,sz,sz);
  }
  ctx.globalCompositeOperation='source-over';
}
window.addEventListener('resize',resize);
window.addEventListener('mousemove',e=>{mouseX=(e.clientX-W/2)/38;mouseY=(e.clientY-H/2)/38});
resize();requestAnimationFrame(tick);

// ══════ AUDIO + MIC VOLUME ANALYSER ══════
let analyser=null,analyserData=null,micMuted=false,micStream=null;
async function startAudio(){
  try{
    const ac=new(window.AudioContext||window.webkitAudioContext)({sampleRate:48000});
    micStream=await navigator.mediaDevices.getUserMedia({audio:true,video:false});
    const src=ac.createMediaStreamSource(micStream);
    analyser=ac.createAnalyser();analyser.fftSize=256;
    analyserData=new Uint8Array(analyser.frequencyBinCount);
    src.connect(analyser);
    if(ac.state==='suspended')await ac.resume();
    toast('Mic levels active');
  }catch(e){console.warn('Audio analyser init failed (non-fatal):',e);}
}
setInterval(()=>{
  if(!analyser||micMuted){smoothVol=0;return;}
  analyser.getByteFrequencyData(analyserData);
  let s=0;for(let i=0;i<analyserData.length;i++)s+=analyserData[i];
  const v=(s/analyserData.length)/140;
  smoothVol+=(v-smoothVol)*.18;
  updateVol(v);
},30);

// ══════ SPEECH-TO-TEXT ══════
let recognition=null,sttRunning=false,sttRestartTimer=null,sttEnabled=false,sttStarting=false;
function startSTT(){
  const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR){toast('Voice recognition not supported — try Chrome/Edge');setStat('Voice input unsupported — use text');return;}
  sttEnabled=true;
  if(recognition){try{recognition.onend=null;recognition.onerror=null;recognition.abort();}catch(e){}}
  recognition=new SR();
  recognition.lang='en-US';recognition.continuous=true;recognition.interimResults=true;recognition.maxAlternatives=1;
  recognition.onstart=()=>{sttRunning=true;sttStarting=false;setConn('connected');if(!isAwake)setStat('Listening — speak to JARVIS…');document.getElementById('mbtn').style.boxShadow='0 0 12px rgba(0,245,255,.6)';};
  recognition.onresult=(e)=>{
    if(micMuted)return;
    let interim='',final='';
    for(let i=e.resultIndex;i<e.results.length;i++){const t=e.results[i][0].transcript;if(e.results[i].isFinal)final+=t;else interim+=t;}
    if(interim)document.getElementById('txti').placeholder='🎙 '+interim+'…';
    if(final.trim()){const txt=final.trim();document.getElementById('txti').placeholder='Talk to JARVIS — code appears in F.O.R.G.E…';document.getElementById('txti').value='';addMsg('user',txt);ask(txt);}
  };
  recognition.onerror=(e)=>{sttRunning=false;sttStarting=false;if(e.error==='not-allowed'||e.error==='service-not-allowed'){sttEnabled=false;toast('Mic permission denied — voice input disabled');setStat('Mic permission denied — type instead');return;}if(e.error==='no-speech'||e.error==='aborted')return;console.warn('STT error:',e.error);toast('Voice error: '+e.error);};
  recognition.onend=()=>{sttRunning=false;document.getElementById('mbtn').style.boxShadow='';if(sttEnabled&&!micMuted&&!isAwake&&!document.hidden){clearTimeout(sttRestartTimer);sttRestartTimer=setTimeout(()=>safeStartSTT(),350);}else if(!micMuted&&!isAwake){setStat('Standby — Listening');}};
  safeStartSTT();
}
function safeStartSTT(){if(!recognition||sttRunning||sttStarting)return;sttStarting=true;try{recognition.start();}catch(e){sttStarting=false;if(!/already started/i.test(e.message||''))console.warn('STT start:',e);}}
function stopSTT(){sttEnabled=false;clearTimeout(sttRestartTimer);sttRunning=false;sttStarting=false;if(recognition)try{recognition.stop();}catch(e){}setStat('Mic muted');}

// ══════ TTS ══════
let synthTimer=null;
function populateVoices(){
  const sel=document.getElementById('vsel');if(!sel)return;
  const voices=window.speechSynthesis.getVoices();
  sel.innerHTML='<option value="">Auto (Daniel / en-GB)</option>';
  voices.forEach((v,i)=>{const o=document.createElement('option');o.value=i;o.textContent=`${v.name} (${v.lang})`;sel.appendChild(o);});
}
window.speechSynthesis.onvoiceschanged=populateVoices;populateVoices();setTimeout(populateVoices,500);setTimeout(populateVoices,1500);
function speak(text){
  if(!window.speechSynthesis)return;
  window.speechSynthesis.cancel();clearInterval(synthTimer);
  if(recognition&&sttRunning){try{recognition.stop();}catch(e){}}
  const clean=text.replace(/<[^>]*>/g,'').replace(/```[\s\S]*?```/g,'[code block]').replace(/\[.*?\]/g,'').trim();
  if(!clean)return;
  const u=new SpeechSynthesisUtterance(clean);
  const voices=window.speechSynthesis.getVoices();
  const si=document.getElementById('vsel')?.value;
  if(si&&si!==''){u.voice=voices[parseInt(si)];}else{const pv=voices.find(v=>v.name==='Daniel')||voices.find(v=>v.name.toLowerCase().includes('daniel'))||voices.find(v=>v.lang==='en-GB')||voices.find(v=>v.lang==='en-US')||voices.find(v=>v.lang.startsWith('en'));if(pv)u.voice=pv;}
  u.rate=parseFloat(document.getElementById('vrate')?.value)||1.0;
  u.pitch=parseFloat(document.getElementById('vpitch')?.value)||0.9;
  u.volume=1;isAwake=true;setStat('JARVIS Speaking…');
  const resumeSTT=()=>{if(sttEnabled&&!micMuted){clearTimeout(sttRestartTimer);sttRestartTimer=setTimeout(()=>safeStartSTT(),400);}else if(!micMuted){setStat('Standby — Listening');}};
  synthTimer=setInterval(()=>{if(!window.speechSynthesis.speaking){clearInterval(synthTimer);smoothVol=0;isAwake=false;resumeSTT();}else{smoothVol=0.08+Math.random()*0.14;}},80);
  u.onend=()=>{clearInterval(synthTimer);smoothVol=0;isAwake=false;resumeSTT();};
  u.onerror=(e)=>{clearInterval(synthTimer);smoothVol=0;isAwake=false;console.warn('TTS error:',e);resumeSTT();};
  setTimeout(()=>{try{window.speechSynthesis.speak(u);}catch(e){console.warn('TTS speak:',e);isAwake=false;resumeSTT();}},60);
  const cw=setInterval(()=>{if(!window.speechSynthesis.speaking)clearInterval(cw);else{window.speechSynthesis.pause();window.speechSynthesis.resume();}},10000);
}

// ══════ FORGE STATE ══════
const FORGE_TEMPLATES={
html:`<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>J.A.R.V.I.S — F.O.R.G.E</title>
  <style>
    * { margin:0; padding:0; box-sizing:border-box; }
    body {
      font-family:'Orbitron',sans-serif;
      background: radial-gradient(ellipse at center, #001a2e 0%, #000 70%);
      min-height:100vh; display:flex; align-items:center; justify-content:center;
      color:#00f5ff; overflow:hidden;
    }
    .container { text-align:center; padding:40px; }
    .logo { font-size:3rem; font-weight:900; letter-spacing:12px; color:#00f5ff;
      text-shadow:0 0 40px #00f5ff,0 0 80px rgba(0,245,255,.3); margin-bottom:16px; }
    .sub { font-family:'Share Tech Mono',monospace; font-size:0.7rem; letter-spacing:4px;
      color:rgba(0,245,255,.35); margin-bottom:32px; }
    .status { font-family:'Share Tech Mono',monospace; font-size:0.8rem; letter-spacing:2px;
      color:rgba(0,245,255,.5); animation:pulse 2s infinite; }
    @keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}
  </style>
</head>
<body>
  <div class="container">
    <div class="logo">F.O.R.G.E</div>
    <div class="sub">JARVIS NEURAL INTERFACE · READY</div>
    <div class="status">▸ Ask JARVIS to build anything — it renders here</div>
  </div>
</body>
</html>`,
css:`/* F.O.R.G.E — Ask JARVIS to generate CSS */
:root { --primary:#00f5ff; }
body { background:#000; color:var(--primary); font-family:monospace; padding:20px; }`,
js:`// F.O.R.G.E — Ask JARVIS to generate JavaScript
// Your code appears here automatically`
};

const FS={
  files:{html:FORGE_TEMPLATES.html,css:FORGE_TEMPLATES.css,js:FORGE_TEMPLATES.js},
  activeFile:'html',
  compiled:{html:FORGE_TEMPLATES.html},
  tokens:[],metrics:{elements:0,unique:0,lines:0},
  compileTime:'—',
  logs:[],
  autoRun:false,
  fontSize:12,wordWrap:false,tabSize:2,syntaxHL:true,
  consoleOpen:true,
  showSearch:false,showReplace:false,
  searchQ:'',replaceQ:'',searchIdx:0,caseSens:false,
  aiPanel:null,aiLoading:false,aiResult:'',aiIssues:[],
  chatHistory:[],
  histories:{html:[FORGE_TEMPLATES.html],css:[FORGE_TEMPLATES.css],js:[FORGE_TEMPLATES.js]},
  histIdxs:{html:0,css:0,js:0},
  previewMode:'desktop',
  activeViewTab:'preview',
  showSettings:false,
  histTimer:null,autoTimer:null
};

// CodeMirror instance (created when FORGE is first mounted)
let cm=null;
let cmSuppressChange=false;
const CM_MODE={html:'htmlmixed',css:'css',js:'javascript'};

function getKey(){return document.getElementById('gkey')?.value.trim()||'';}
function getModel(){return document.getElementById('gmodel')?.value.trim()||'gemini-2.0-flash';}

// ══════ FORGE MOUNT ══════
let forgeMounted=false;
function mountForge(){
  if(forgeMounted)return;
  forgeMounted=true;
  const wrap=document.getElementById('forge-wrap');
  wrap.innerHTML=buildForgeHTML();
  bindForgeEvents();
  initCM();
  forgeCompile();
  forgeLog('F.O.R.G.E CodeMirror engine ready','ok');
  forgeLog('Ctrl+Enter compile · Ctrl+S save · Ctrl+F search','sys');
}

function buildForgeHTML(){
  return `
  <!-- FORGE TOPBAR -->
  <div id="fg-top" style="display:flex;align-items:center;height:36px;background:rgba(0,0,0,.5);border-bottom:1px solid rgba(0,245,255,.15);padding:0 8px;gap:6px;flex-shrink:0;font-family:'Share Tech Mono',monospace">
    <span style="font-family:'Orbitron',sans-serif;font-size:9px;font-weight:900;letter-spacing:3px;color:#00f5ff;margin-right:4px">F.O.R.G.E</span>
    <div id="fg-tabs" style="display:flex"></div>
    <div style="flex:1"></div>
    <span id="fg-metrics" style="font-size:8px;color:rgba(0,245,255,.35);letter-spacing:1px;margin-right:6px"></span>
    <button id="fg-undo" title="Undo" class="fg-ibtn">↩</button>
    <button id="fg-redo" title="Redo" class="fg-ibtn">↪</button>
    <button id="fg-search-btn" class="fg-ibtn">⌕</button>
    <button id="fg-auto-btn" class="fg-ibtn">⚡ AUTO</button>
    <button id="fg-compile-btn" style="background:linear-gradient(135deg,rgba(0,180,220,.8),rgba(0,245,255,.8));border:none;color:#000;padding:4px 14px;border-radius:2px;cursor:pointer;font-family:'Share Tech Mono',monospace;font-size:9px;font-weight:700;letter-spacing:2px">▶ COMPILE</button>
    <button id="fg-save-btn" class="fg-ibtn">⬇ SAVE</button>
    <button id="fg-export-btn" class="fg-ibtn">📦 EXPORT</button>
    <button id="fg-settings-btn" class="fg-ibtn">⚙</button>
  </div>
  <style>
    .fg-ibtn{background:none;border:1px solid rgba(0,245,255,.15);color:rgba(0,245,255,.4);cursor:pointer;padding:3px 8px;border-radius:2px;font-family:'Share Tech Mono',monospace;font-size:9px;letter-spacing:1px;transition:all .2s;display:flex;align-items:center;gap:4px}
    .fg-ibtn:hover{color:#00f5ff;border-color:#00f5ff}
    .fg-ibtn.active{color:#00f5ff;border-color:#00f5ff;background:rgba(0,245,255,.08)}
    .fg-ibtn:disabled{opacity:.3;cursor:default}
    .fg-ftab{display:flex;align-items:center;gap:6px;padding:0 10px;height:36px;border-bottom:2px solid transparent;cursor:pointer;font-family:'Share Tech Mono',monospace;font-size:10px;letter-spacing:2px;color:rgba(0,245,255,.35);background:transparent;transition:all .2s}
    .fg-ftab.active{color:#00f5ff;border-bottom-color:#00f5ff;background:rgba(0,245,255,.04)}
    .fg-vtab{display:flex;align-items:center;gap:5px;padding:0 10px;height:32px;border-bottom:2px solid transparent;cursor:pointer;font-size:9px;letter-spacing:2px;color:rgba(0,245,255,.35);font-family:'Share Tech Mono',monospace;transition:all .2s}
    .fg-vtab.active{color:#00f5ff;border-bottom-color:#00f5ff}
    .fg-sinput{flex:1;background:rgba(0,0,0,.5);border:1px solid rgba(0,245,255,.15);color:#00f5ff;font-family:'JetBrains Mono',monospace;font-size:10px;padding:3px 7px;outline:none;border-radius:2px}
    .fg-sinput:focus{border-color:rgba(0,245,255,.5)}
    .fg-toggle{width:32px;height:16px;border-radius:8px;background:rgba(0,245,255,.1);border:1px solid rgba(0,245,255,.2);cursor:pointer;position:relative;transition:all .2s}
    .fg-toggle.on{background:rgba(0,245,255,.6);border-color:#00f5ff}
    .fg-toggle span{position:absolute;top:1px;left:1px;width:12px;height:12px;border-radius:50%;background:rgba(0,245,255,.5);transition:left .2s}
    .fg-toggle.on span{left:17px;background:#00f5ff}
  </style>
  <!-- MAIN AREA -->
  <div style="flex:1;display:flex;overflow:hidden">
    <!-- SIDEBAR -->
    <div style="width:36px;flex-shrink:0;background:rgba(0,0,0,.4);border-right:1px solid rgba(0,245,255,.12);display:flex;flex-direction:column;align-items:center;padding:6px 0;gap:4px">
      <button class="fg-sbtn" data-action="search" title="Search">⌕</button>
      <button class="fg-sbtn" data-action="explain" title="AI Explain">✨</button>
      <button class="fg-sbtn" data-action="fix" title="Auto-Fix">🔧</button>
      <button class="fg-sbtn" data-action="chat" title="AI Chat">💬</button>
      <div style="width:20px;height:1px;background:rgba(0,245,255,.1);margin:4px 0"></div>
      <button class="fg-sbtn" data-action="ast" title="AST">🌿</button>
      <button class="fg-sbtn" data-action="tokens" title="Tokens">≋</button>
    </div>
    <style>
      .fg-sbtn{background:none;border:1px solid transparent;color:rgba(0,245,255,.35);cursor:pointer;width:26px;height:26px;border-radius:2px;font-size:12px;display:flex;align-items:center;justify-content:center;transition:all .2s}
      .fg-sbtn:hover{color:#00f5ff;background:rgba(0,245,255,.07)}
      .fg-sbtn.active{color:#00f5ff;border-color:rgba(0,245,255,.35);background:rgba(0,245,255,.08)}
    </style>
    <!-- EDITOR PANE -->
    <div id="fg-editor-pane" style="width:48%;display:flex;flex-direction:column;border-right:1px solid rgba(0,245,255,.12);flex-shrink:0">
      <!-- Search Bar -->
      <div id="fg-search-bar" style="display:none;padding:6px 8px;background:rgba(0,0,0,.4);border-bottom:1px solid rgba(0,245,255,.12);flex-direction:column;gap:4px">
        <div style="display:flex;gap:4px;align-items:center">
          <input id="fg-search-input" class="fg-sinput" placeholder="Search..."/>
          <span id="fg-search-match" style="font-size:9px;color:#00f5ff;min-width:50px">0</span>
          <button class="fg-ibtn" id="fg-sprev">↑</button>
          <button class="fg-ibtn" id="fg-snext">↓</button>
          <button class="fg-ibtn" id="fg-scase">Aa</button>
          <button class="fg-ibtn" id="fg-sreplace-toggle">⇄</button>
          <button class="fg-ibtn" id="fg-sclose">✕</button>
        </div>
        <div id="fg-replace-row" style="display:none;gap:4px;display:none">
          <input id="fg-replace-input" class="fg-sinput" placeholder="Replace with..."/>
          <button class="fg-ibtn" id="fg-replace-all">Replace All</button>
        </div>
      </div>
      <!-- CodeMirror container -->
      <div id="fg-cm-wrap" style="flex:1;overflow:hidden;display:flex;min-height:0"></div>
      <!-- Console -->
      <div id="fg-console-wrap" style="border-top:1px solid rgba(0,245,255,.12);background:rgba(0,0,0,.5);height:140px;transition:height .2s;flex-shrink:0">
        <div id="fg-console-header" style="display:flex;align-items:center;justify-content:space-between;padding:0 8px;height:30px;cursor:pointer;background:rgba(0,0,0,.3)">
          <span style="font-size:8px;letter-spacing:2px;color:rgba(0,245,255,.4)" id="fg-console-arrow">▼ SYSTEM LOG</span>
          <button id="fg-log-clear" style="background:none;border:none;color:rgba(0,245,255,.25);cursor:pointer;font-size:8px;font-family:'Share Tech Mono',monospace">CLEAR</button>
        </div>
        <div id="fg-log-body" style="padding:4px 8px;overflow-y:auto;height:110px;font-family:'JetBrains Mono',monospace;font-size:10px"></div>
      </div>
    </div>
    <!-- VIEWPORT PANE -->
    <div style="flex:1;display:flex;flex-direction:column;background:rgba(0,0,0,.3);min-width:0;position:relative">
      <!-- View tabs -->
      <div id="fg-vtabs" style="display:flex;align-items:center;height:32px;background:rgba(0,0,0,.4);border-bottom:1px solid rgba(0,245,255,.12);padding-left:6px;gap:2px;flex-shrink:0">
        <div class="fg-vtab active" data-vtab="preview">⊡ PREVIEW</div>
        <div class="fg-vtab" data-vtab="ast">🌿 AST</div>
        <div class="fg-vtab" data-vtab="tokens">≋ TOKENS</div>
        <div style="flex:1"></div>
        <div id="fg-pm-group" style="display:flex;gap:2px;padding-right:6px"></div>
      </div>
      <!-- Panels -->
      <div id="fg-panel-preview" style="flex:1;overflow:auto;padding:8px;display:flex;justify-content:center;align-items:flex-start">
        <div id="fg-frame-wrap" style="width:100%;height:100%;min-height:400px;background:#fff;border:1px solid rgba(0,245,255,.12);border-radius:2px;overflow:hidden;transition:width .3s">
          <iframe id="fg-preview-frame" sandbox="allow-scripts allow-same-origin" style="width:100%;height:100%;border:none;display:block" title="F.O.R.G.E Preview"></iframe>
        </div>
      </div>
      <div id="fg-panel-ast" style="flex:1;overflow-y:auto;padding:12px;display:none;font-family:'JetBrains Mono',monospace;font-size:10px">
        <div id="fg-ast-head" style="color:rgba(0,245,255,.3);font-size:8px;letter-spacing:3px;margin-bottom:12px">AST — 0 nodes</div>
        <div id="fg-ast-body"></div>
      </div>
      <div id="fg-panel-tokens" style="flex:1;overflow-y:auto;padding:12px;display:none;font-family:'JetBrains Mono',monospace;font-size:10px">
        <div id="fg-tok-head" style="color:rgba(0,245,255,.3);font-size:8px;letter-spacing:3px;margin-bottom:12px">TOKENS — 0</div>
        <div id="fg-tok-body"></div>
      </div>
      <!-- AI Drawer -->
      <div id="fg-ai-drawer" style="display:none;position:absolute;right:0;top:0;bottom:0;width:340px;background:rgba(0,0,0,.96);border-left:1px solid rgba(0,245,255,.2);flex-direction:column;z-index:10">
        <div style="display:flex;align-items:center;justify-content:space-between;padding:8px 12px;border-bottom:1px solid rgba(0,245,255,.12);background:rgba(0,245,255,.03)">
          <span id="fg-ai-title" style="font-family:'Orbitron',sans-serif;font-size:9px;letter-spacing:2px;color:#00f5ff">AI</span>
          <button id="fg-ai-close" style="background:none;border:1px solid rgba(0,245,255,.15);color:rgba(0,245,255,.4);cursor:pointer;padding:2px 6px;border-radius:2px;font-size:9px">✕</button>
        </div>
        <div id="fg-ai-body" style="flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column"></div>
        <div id="fg-ai-footer" style="padding:8px;border-top:1px solid rgba(0,245,255,.12)"></div>
      </div>
    </div>
    <!-- Settings Drawer -->
    <div id="fg-settings" style="display:none;width:220px;flex-shrink:0;background:rgba(0,0,0,.9);border-left:1px solid rgba(0,245,255,.15);overflow-y:auto;padding:12px;flex-direction:column;gap:10px;font-family:'Share Tech Mono',monospace">
      <div style="display:flex;align-items:center;justify-content:space-between">
        <span style="font-family:'Orbitron',sans-serif;font-size:9px;letter-spacing:2px;color:#00f5ff">SETTINGS</span>
        <button id="fg-settings-close" style="background:none;border:1px solid rgba(0,245,255,.15);color:rgba(0,245,255,.4);cursor:pointer;padding:2px 6px;font-size:9px">✕</button>
      </div>
      <div>
        <div style="font-size:8px;letter-spacing:2px;color:#00f5ff;margin-bottom:8px">EDITOR</div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
          <span style="font-size:9px;color:rgba(0,245,255,.5)">Font Size</span>
          <div style="display:flex;gap:4px;align-items:center">
            <button class="fg-ibtn" id="fg-font-dec">−</button>
            <span id="fg-font-val" style="font-size:9px;color:#00f5ff;min-width:28px;text-align:center">12px</span>
            <button class="fg-ibtn" id="fg-font-inc">+</button>
          </div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
          <span style="font-size:9px;color:rgba(0,245,255,.5)">Tab Width</span>
          <select id="fg-tabsize" style="background:rgba(0,0,0,.5);border:1px solid rgba(0,245,255,.15);color:#00f5ff;font-family:'Share Tech Mono',monospace;font-size:8px;padding:2px 4px;outline:none">
            <option value="2">2 spaces</option><option value="4">4 spaces</option>
          </select>
        </div>
        <div id="fg-toggles"></div>
      </div>
      <div>
        <div style="font-size:8px;letter-spacing:2px;color:#00e5a0;margin-bottom:6px">FORGE AI</div>
        <div id="fg-ai-key-status" style="font-size:9px;color:rgba(0,245,255,.5);line-height:1.7">Uses JARVIS Gemini key from ☰ Engine.</div>
      </div>
      <div>
        <div style="font-size:8px;letter-spacing:2px;color:#00f5ff;margin-bottom:6px">HOTKEYS</div>
        ${[['Ctrl+Enter','Compile'],['Ctrl+S','Download'],['Ctrl+Z','Undo'],['Ctrl+Y','Redo'],['Ctrl+F','Search'],['Tab','Indent']].map(([k,d])=>`<div style="display:flex;justify-content:space-between;margin-bottom:4px"><span style="font-size:9px;color:rgba(0,245,255,.35)">${d}</span><span style="font-family:'JetBrains Mono',monospace;font-size:8px;color:#00f5ff;background:rgba(0,245,255,.06);padding:1px 5px;border-radius:2px">${k}</span></div>`).join('')}
      </div>
    </div>
  </div>
  <!-- FOOTER -->
  <div style="height:22px;background:rgba(0,245,255,.06);border-top:1px solid rgba(0,245,255,.1);display:flex;align-items:center;justify-content:space-between;padding:0 10px;flex-shrink:0;font-family:'JetBrains Mono',monospace;font-size:8px;letter-spacing:1px">
    <div id="fg-footer-l" style="display:flex;gap:12px;color:rgba(0,245,255,.35)"></div>
    <div id="fg-footer-r" style="display:flex;align-items:center;gap:6px;color:rgba(0,245,255,.35)"></div>
  </div>
  `;
}

function initCM(){
  const container=document.getElementById('fg-cm-wrap');
  if(!container||cm)return;
  cm=CodeMirror(container,{
    value:FS.files[FS.activeFile],
    mode:CM_MODE[FS.activeFile],
    theme:'jarvis',
    lineNumbers:true,
    indentUnit:FS.tabSize,
    tabSize:FS.tabSize,
    indentWithTabs:false,
    lineWrapping:FS.wordWrap,
    matchBrackets:true,
    autoCloseBrackets:true,
    styleActiveLine:true,
    extraKeys:{
      'Ctrl-Z':()=>fgUndo(),
      'Cmd-Z':()=>fgUndo(),
      'Ctrl-Y':()=>fgRedo(),
      'Shift-Ctrl-Z':()=>fgRedo(),
      'Shift-Cmd-Z':()=>fgRedo(),
      'Ctrl-Enter':()=>forgeCompile(),
      'Cmd-Enter':()=>forgeCompile(),
      'Ctrl-S':(cm)=>{cm.save();fgSave();return false;},
      'Cmd-S':(cm)=>{fgSave();return false;},
      'Ctrl-F':()=>fgToggleSearch(),
      'Cmd-F':()=>fgToggleSearch()
    }
  });
  cm.setSize('100%','100%');
  cm.on('change',(instance,changeObj)=>{
    if(cmSuppressChange)return;
    const val=instance.getValue();
    FS.files[FS.activeFile]=val;
    fgUpdateStats();
    clearTimeout(FS.histTimer);
    FS.histTimer=setTimeout(()=>{
      const idx=FS.histIdxs[FS.activeFile];
      const hist=FS.histories[FS.activeFile];
      const nh=[...hist.slice(0,idx+1),val].slice(-50);
      FS.histories[FS.activeFile]=nh;
      FS.histIdxs[FS.activeFile]=nh.length-1;
      fgUpdateStats();
    },300);
    if(FS.autoRun){
      clearTimeout(FS.autoTimer);
      FS.autoTimer=setTimeout(()=>forgeCompile(val),800);
    }
  });
  requestAnimationFrame(()=>cm.refresh());
}

function fgSetCMFile(fileKey){
  if(!cm)return;
  cmSuppressChange=true;
  cm.setOption('mode',FS.syntaxHL?CM_MODE[fileKey]:null);
  const val=FS.files[fileKey];
  if(cm.getValue()!==val){cm.setValue(val);cm.setCursor({line:0,ch:0});}
  cmSuppressChange=false;
  cm.setOption('lineWrapping',FS.wordWrap);
  cm.setOption('tabSize',FS.tabSize);
  cm.setOption('indentUnit',FS.tabSize);
  cm.getWrapperElement().style.fontSize=FS.fontSize+'px';
  requestAnimationFrame(()=>cm.refresh());
}

function fgUpdateStats(){
  const code=FS.files[FS.activeFile];
  const lines=code.split('\n').length;
  const el=document.getElementById('fg-metrics');
  if(el)el.textContent=`EL:${FS.metrics.elements} · LN:${lines} · TK:${FS.tokens.length} · ${FS.compileTime}`;
  const fl=document.getElementById('fg-footer-l');
  if(fl)fl.innerHTML=`<span>FILE: <span style="color:#00f5ff">${FS.activeFile.toUpperCase()}</span></span><span>LINES: <span style="color:#00f5ff">${lines}</span></span><span>TOKENS: <span style="color:#00f5ff">${FS.tokens.length}</span></span>`;
  const fr=document.getElementById('fg-footer-r');
  const hasKey=!!getKey();
  if(fr)fr.innerHTML=`<span style="width:5px;height:5px;border-radius:50%;background:${hasKey?'#00e5a0':'#ffc247'};display:inline-block"></span><span>${hasKey?'FORGE AI: '+getModel().toUpperCase():'FORGE AI: KEY REQUIRED (☰ Engine)'}</span>`;
  // undo/redo buttons
  const ub=document.getElementById('fg-undo'),rb=document.getElementById('fg-redo');
  if(ub)ub.disabled=FS.histIdxs[FS.activeFile]<=0;
  if(rb)rb.disabled=FS.histIdxs[FS.activeFile]>=(FS.histories[FS.activeFile]?.length||1)-1;
  // settings AI status
  const as=document.getElementById('fg-ai-key-status');
  if(as)as.textContent=hasKey?`Connected · ${getModel()}`:'No key — set in ☰ Engine → Gemini';
}

function fgUndo(){
  const idx=FS.histIdxs[FS.activeFile];if(idx<=0)return;
  FS.files[FS.activeFile]=FS.histories[FS.activeFile][idx-1];
  FS.histIdxs[FS.activeFile]=idx-1;
  fgSetCMFile(FS.activeFile);
  forgeLog('Undo','sys');
}
function fgRedo(){
  const idx=FS.histIdxs[FS.activeFile];const h=FS.histories[FS.activeFile];
  if(idx>=h.length-1)return;
  FS.files[FS.activeFile]=h[idx+1];
  FS.histIdxs[FS.activeFile]=idx+1;
  fgSetCMFile(FS.activeFile);
  forgeLog('Redo','sys');
}
function fgSave(){
  const ext=FS.activeFile,blob=new Blob([FS.files[ext]],{type:'text/'+ext});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=`forge_output.${ext}`;a.click();
  forgeLog(`Saved forge_output.${ext}`,'ok');
}
function fgExport(){
  const sc='<'+'script>',se='<'+'/script>';
  const full=`<!DOCTYPE html><html><head><meta charset="UTF-8"><style>${FS.files.css}</style></head><body>${FS.files.html.includes('<body')?FS.files.html.replace(/.*<body[^>]*>([\s\S]*)<\/body>.*/i,'$1'):FS.files.html}${sc}${FS.files.js}${se}</body></html>`;
  const blob=new Blob([full],{type:'text/html'});
  const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='forge_export.html';a.click();
  forgeLog('Exported bundle','ok');
}

function forgeLog(msg,t='sys'){
  FS.logs.push({msg,t,time:new Date().toLocaleTimeString()});
  if(FS.logs.length>80)FS.logs.shift();
  const body=document.getElementById('fg-log-body');
  if(!body)return;
  body.innerHTML=FS.logs.map(l=>`<div style="display:flex;gap:8px;padding:1px 0"><span style="color:rgba(0,245,255,.2);flex-shrink:0">[${l.time}]</span><span style="color:${l.t==='err'?'#ff4d6d':l.t==='ok'?'#00e5a0':l.t==='warn'?'#ffc247':'#0099cc'}">${escFg(l.msg)}</span></div>`).join('');
  body.scrollTop=body.scrollHeight;
}
function escFg(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}

function forgeCompile(src){
  const h=src!==undefined?(FS.activeFile==='html'?src:FS.files.html):FS.files.html;
  const t0=performance.now();
  try{
    const toks=[];let i=0;
    const selfClose=new Set(['meta','link','br','hr','img','input','area','base','col','embed','param','source','track','wbr']);
    while(i<h.length){
      if(h[i]==='<'){
        const end=h.indexOf('>',i);if(end===-1)break;
        const raw=h.slice(i,end+1);
        const isClose=raw[1]==='/';
        const tagName=raw.replace(/[<>\/]/g,'').split(/[\s>]/)[0].toLowerCase();
        const isSelf=raw[raw.length-2]==='/'||(!isClose&&selfClose.has(tagName));
        toks.push({type:isClose?'CLOSE':isSelf?'SELF':'OPEN',tagName,val:raw,pos:i});
        i=end+1;
      }else{let j=i;while(j<h.length&&h[j]!=='<')j++;if(h.slice(i,j).trim())toks.push({type:'TEXT',val:h.slice(i,j).trim(),pos:i});i=j;}
    }
    const tags=toks.filter(t=>t.type==='OPEN'||t.type==='SELF');
    const unique=[...new Set(tags.map(t=>t.tagName))].filter(Boolean);
    const dur=(performance.now()-t0).toFixed(1);
    FS.tokens=toks;
    FS.metrics={elements:tags.length,unique:unique.length,lines:h.split('\n').length};
    FS.compileTime=dur+'ms';
    FS.compiled={html:h};
    forgeLog(`Compiled — ${toks.length} tokens · ${tags.length} elements · ${dur}ms`,'ok');
    fgUpdateStats();
    fgRenderPreview();
    fgRenderActivePanel();
  }catch(e){forgeLog('Compile error: '+e.message,'err');}
}

function fgGetPreviewSrc(){
  const sc='<'+'script>',se='<'+'/script>';
  if(FS.activeFile==='html')return FS.compiled.html;
  if(FS.activeFile==='css')return `<!DOCTYPE html><html><head><style>${FS.files.css}</style></head><body style="background:#000;color:#0ff;padding:20px;font-family:monospace"><div style="border:1px solid #0ff;padding:20px;margin:20px auto;max-width:400px">CSS Preview</div></body></html>`;
  return `<!DOCTYPE html><html><body style="margin:0;background:#000">${sc}try{${FS.files.js}}catch(e){document.body.innerHTML='<pre style="color:red;padding:20px">'+e+'</pre>'}${se}</body></html>`;
}

function fgRenderPreview(){
  const frame=document.getElementById('fg-preview-frame');
  if(!frame)return;
  frame.srcdoc=fgGetPreviewSrc();
  const fw=document.getElementById('fg-frame-wrap');
  if(!fw)return;
  const m=FS.previewMode;
  fw.style.width=m==='desktop'?'100%':m==='tablet'?'768px':'375px';
  fw.style.borderRadius=m!=='desktop'?'12px':'2px';
}

function fgRenderActivePanel(){
  if(FS.activeViewTab==='preview')fgRenderPreview();
  else if(FS.activeViewTab==='ast')fgRenderAST();
  else if(FS.activeViewTab==='tokens')fgRenderTokens();
}
function fgRenderAST(){
  const h=document.getElementById('fg-ast-head');const b=document.getElementById('fg-ast-body');
  if(h)h.textContent=`AST — ${FS.metrics.elements} nodes`;
  if(!b)return;
  b.innerHTML=FS.tokens.filter(t=>t.type==='OPEN'||t.type==='SELF').slice(0,80).map(tok=>
    `<div style="padding:3px 0;border-bottom:1px solid rgba(0,245,255,.04)"><span style="color:#00f5ff;font-weight:600">&lt;${escFg(tok.tagName)}&gt;</span><span style="color:rgba(0,245,255,.25);margin-left:8px;font-size:9px">@${tok.pos}</span></div>`
  ).join('');
}
function fgRenderTokens(){
  const h=document.getElementById('fg-tok-head');const b=document.getElementById('fg-tok-body');
  if(h)h.textContent=`TOKEN STREAM — ${FS.tokens.length} tokens`;
  if(!b)return;
  const tc={OPEN:'#00d4ff',CLOSE:'#0099cc',SELF:'#9d6eff',TEXT:'#00e5a0'};
  b.innerHTML=FS.tokens.slice(0,100).map(tok=>{
    const c=tc[tok.type]||'#7eb8f7';
    return `<div style="padding:3px 8px;margin-bottom:3px;border:1px solid rgba(0,245,255,.06);border-radius:2px;display:flex;align-items:center;gap:8px"><span style="font-size:8px;padding:1px 6px;border-radius:2px;background:${c}18;color:${c};letter-spacing:1px">${tok.type}</span>${tok.tagName?`<span style="color:#00f5ff">&lt;${escFg(tok.tagName)}&gt;</span>`:''}<span style="color:rgba(0,245,255,.2);font-size:8px;margin-left:auto">@${tok.pos}</span></div>`;
  }).join('');
}

function fgToggleSearch(){
  FS.showSearch=!FS.showSearch;
  const bar=document.getElementById('fg-search-bar');
  if(bar){bar.style.display=FS.showSearch?'flex':'none';}
  if(FS.showSearch){const si=document.getElementById('fg-search-input');if(si){si.value=FS.searchQ;si.focus();}}
}

function fgGetSearchMatches(){
  if(!FS.searchQ)return[];
  try{
    const pat=new RegExp(FS.searchQ.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),FS.caseSens?'g':'gi');
    const code=FS.files[FS.activeFile];const matches=[];let r;
    while((r=pat.exec(code))!==null){matches.push({start:r.index,end:r.index+r[0].length});if(matches.length>500)break;}
    return matches;
  }catch{return[];}
}
function fgNavSearch(dir){
  const matches=fgGetSearchMatches();if(!matches.length)return;
  FS.searchIdx=(FS.searchIdx+dir+matches.length)%matches.length;
  const m=matches[FS.searchIdx];
  if(!cm)return;
  cm.setSelection(cm.posFromIndex(m.start),cm.posFromIndex(m.end));
  cm.scrollIntoView(null,60);
  fgUpdateSearchUI();
}
function fgUpdateSearchUI(){
  const matches=fgGetSearchMatches();const count=matches.length;
  const el=document.getElementById('fg-search-match');
  if(el)el.textContent=count?`${Math.min(FS.searchIdx+1,count)}/${count}`:'0';
}

// AI
async function callForgeGemini(prompt,maxTok=1000){
  const key=getKey();
  if(!key)throw new Error('No Gemini API key — set it in ☰ Engine');
  const gm=getModel();
  const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${gm}:generateContent?key=${key}`,{
    method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({contents:[{role:'user',parts:[{text:prompt}]}],generationConfig:{maxOutputTokens:maxTok}})
  });
  const d=await r.json();
  if(d.error)throw new Error(d.error.message);
  return d.candidates?.[0]?.content?.parts?.[0]?.text??'';
}
function fgLoadingHTML(msg){
  return `<div style="display:flex;gap:6px;align-items:center;color:rgba(0,245,255,.4);font-family:'JetBrains Mono',monospace;font-size:10px;padding:12px">
    <span class="dot-anim" style="width:6px;height:6px;border-radius:50%;background:#00f5ff;display:inline-block"></span>
    <span class="dot-anim" style="width:6px;height:6px;border-radius:50%;background:#00f5ff;display:inline-block;animation-delay:.15s"></span>
    <span class="dot-anim" style="width:6px;height:6px;border-radius:50%;background:#00f5ff;display:inline-block;animation-delay:.3s"></span>
    <span style="margin-left:6px">${msg||'Processing…'}</span>
  </div>`;
}
function fgOpenAI(panel){
  FS.aiPanel=FS.aiPanel===panel?null:panel;
  const drawer=document.getElementById('fg-ai-drawer');
  if(!drawer)return;
  drawer.style.display=FS.aiPanel?'flex':'none';
  const titles={explain:'✨ AI EXPLAIN',fix:'🔧 AUTO-FIX',chat:'💬 AI CHAT'};
  const title=document.getElementById('fg-ai-title');
  if(title)title.textContent=titles[FS.aiPanel]||'AI';
  document.querySelectorAll('.fg-sbtn').forEach(b=>{
    const a=b.dataset.action;
    b.classList.toggle('active',a===FS.aiPanel||(a==='ast'&&FS.activeViewTab==='ast')||(a==='tokens'&&FS.activeViewTab==='tokens'));
  });
  if(FS.aiPanel)fgRenderAIPanel();
}
function fgRenderAIPanel(){
  const body=document.getElementById('fg-ai-body');
  const footer=document.getElementById('fg-ai-footer');
  if(!body||!footer)return;
  const hasKey=!!getKey();
  if(!hasKey){
    body.innerHTML=`<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:20px"><div style="font-size:11px;color:rgba(0,245,255,.4);line-height:1.8">F.O.R.G.E AI uses the JARVIS Gemini key<br><span style="font-size:9px;color:rgba(0,245,255,.25)">Set it in ☰ Engine → Gemini</span></div></div>`;
    footer.innerHTML='';
    return;
  }
  if(FS.aiPanel==='explain'){
    body.innerHTML=FS.aiLoading?fgLoadingHTML('Analyzing…'):`<div style="font-size:11px;line-height:1.8;color:rgba(0,245,255,.75);font-family:'JetBrains Mono',monospace">${FS.aiResult?escFg(FS.aiResult).replace(/\n/g,'<br>').replace(/\*\*([^*]+)\*\*/g,'<strong style="color:#fff">$1</strong>').replace(/`([^`]+)`/g,'<code style="color:#00f5ff;background:rgba(0,0,0,.4);padding:1px 4px">$1</code>'):'<span style="color:rgba(0,245,255,.25)">Click Explain below</span>'}</div>`;
    footer.innerHTML=`<button id="fg-ai-explain-run" style="width:100%;background:rgba(0,200,230,.15);border:1px solid rgba(0,245,255,.3);color:#00f5ff;padding:6px;border-radius:2px;cursor:pointer;font-family:'Share Tech Mono',monospace;font-size:9px;letter-spacing:2px">✨ EXPLAIN ${FS.activeFile.toUpperCase()}</button>`;
    document.getElementById('fg-ai-explain-run')?.addEventListener('click',fgAiExplain);
  }else if(FS.aiPanel==='fix'){
    let content='';
    if(FS.aiLoading)content=fgLoadingHTML('Scanning…');
    else if(!FS.aiIssues.length)content=`<div style="text-align:center;padding:20px;color:#00e5a0;font-size:11px">✔ No issues found</div>`;
    else content=FS.aiIssues.map(iss=>`<div style="border-left:3px solid ${iss.type==='error'?'#ff4d6d':'#ffc247'};padding:6px 8px;background:rgba(0,0,0,.3);border-radius:0 2px 2px 0;margin-bottom:6px"><div style="font-size:8px;letter-spacing:1px;color:${iss.type==='error'?'#ff4d6d':'#ffc247'};margin-bottom:3px">[${(iss.type||'').toUpperCase()}]</div><div style="font-size:10px;color:rgba(0,245,255,.75);font-family:'JetBrains Mono',monospace;line-height:1.6">${escFg(iss.msg)}</div>${iss.fix?`<pre style="margin-top:5px;background:rgba(0,229,160,.06);border:1px solid rgba(0,229,160,.2);color:#00e5a0;font-size:9px;padding:5px;border-radius:2px;overflow:auto;white-space:pre-wrap">${escFg(iss.fix)}</pre>`:''}</div>`).join('');
    body.innerHTML=content;
    const fixAllBtn=!FS.aiLoading&&FS.aiIssues.length?`<button id="fg-fix-all" style="width:100%;background:rgba(0,229,160,.15);border:1px solid rgba(0,229,160,.3);color:#00e5a0;padding:6px;border-radius:2px;cursor:pointer;font-family:'Share Tech Mono',monospace;font-size:9px;letter-spacing:2px;margin-bottom:4px">✔ FIX ALL ${FS.aiIssues.length} ISSUES</button>`:'';
    footer.innerHTML=`${fixAllBtn}<button id="fg-reanalyze" style="width:100%;background:rgba(0,180,220,.1);border:1px solid rgba(0,245,255,.15);color:#00f5ff;padding:5px;border-radius:2px;cursor:pointer;font-family:'Share Tech Mono',monospace;font-size:9px;letter-spacing:2px">🔧 RE-ANALYZE</button>`;
    document.getElementById('fg-fix-all')?.addEventListener('click',fgAiFixAll);
    document.getElementById('fg-reanalyze')?.addEventListener('click',fgAiAutoFix);
  }else if(FS.aiPanel==='chat'){
    const msgs=FS.chatHistory.map(m=>`<div style="display:flex;flex-direction:column;gap:2px;margin-bottom:8px"><span style="font-size:8px;letter-spacing:2px;color:${m.role==='user'?'rgba(0,245,255,.4)':'rgba(0,245,255,.6)'}">${m.role==='user'?'› YOU':'› FORGE AI'}</span><div style="font-size:10px;color:${m.role==='user'?'rgba(0,245,255,.7)':'rgba(0,245,255,.9)'};font-family:'JetBrains Mono',monospace;line-height:1.6;padding:4px 6px;border-left:2px solid ${m.role==='user'?'rgba(0,245,255,.15)':'#00f5ff'};background:rgba(0,245,255,.02)">${escFg(m.content).replace(/\n/g,'<br>')}</div></div>`).join('');
    body.innerHTML=`${FS.chatHistory.length===0?'<div style="color:rgba(0,245,255,.25);font-size:10px;font-family:JetBrains Mono,monospace;font-style:italic">Ask anything about your code…</div>':''}${msgs}${FS.aiLoading?'<div style="color:rgba(0,245,255,.3);font-size:10px;font-family:JetBrains Mono,monospace">Processing…</div>':''}`;
    body.scrollTop=body.scrollHeight;
    footer.innerHTML=`<div style="display:flex;gap:4px"><input id="fg-chat-input" placeholder="Ask about code…" style="flex:1;background:rgba(0,0,0,.5);border:1px solid rgba(0,245,255,.15);color:#00f5ff;font-family:'JetBrains Mono',monospace;font-size:10px;padding:5px 8px;outline:none;border-radius:2px"/><button id="fg-chat-send" style="background:none;border:1px solid rgba(0,245,255,.15);color:rgba(0,245,255,.4);cursor:pointer;padding:4px 8px;border-radius:2px;font-family:'Share Tech Mono',monospace;font-size:9px">→</button></div>`;
    const ci=document.getElementById('fg-chat-input');const cs=document.getElementById('fg-chat-send');
    if(ci)ci.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();fgAiChat();}});
    if(cs)cs.addEventListener('click',fgAiChat);
  }
}

async function fgAiExplain(){
  if(!getKey())return;
  FS.aiLoading=true;FS.aiResult='';fgRenderAIPanel();
  try{
    const result=await callForgeGemini(`Explain this ${FS.activeFile.toUpperCase()} code concisely:\n\`\`\`${FS.activeFile}\n${FS.files[FS.activeFile].substring(0,2000)}\n\`\`\`\nUnder 200 words. Use **bold** for key terms.`);
    FS.aiResult=result;forgeLog('AI explanation ready','ok');
  }catch(e){FS.aiResult='Error: '+e.message;forgeLog('AI error: '+e.message,'err');}
  FS.aiLoading=false;fgRenderAIPanel();
}
async function fgAiAutoFix(){
  if(!getKey())return;
  FS.aiLoading=true;FS.aiIssues=[];fgRenderAIPanel();
  try{
    const result=await callForgeGemini(`Analyze for bugs:\n\`\`\`${FS.activeFile}\n${FS.files[FS.activeFile].slice(0,3000)}\n\`\`\`\nReturn ONLY JSON: {"issues":[{"type":"error|warn|info","line":null,"msg":"description","fix":"corrected snippet"}]}. Max 8 issues. No markdown.`);
    const clean=result.replace(/```json?|```/g,'').trim();
    const parsed=JSON.parse(clean);
    FS.aiIssues=parsed.issues||[];
    forgeLog(`Found ${FS.aiIssues.length} issue(s)`,'ok');
  }catch(e){FS.aiIssues=[{type:'error',msg:'Analysis failed: '+e.message}];forgeLog('Analysis error','err');}
  FS.aiLoading=false;fgRenderAIPanel();
}
async function fgAiFixAll(){
  if(!FS.aiIssues.length||!getKey())return;
  FS.aiLoading=true;
  try{
    const fixed=await callForgeGemini(`Fix these issues in this ${FS.activeFile} code:\n${FS.aiIssues.map((i,n)=>`${n+1}. ${i.msg}`).join('\n')}\n\nCode:\n${FS.files[FS.activeFile]}\n\nReturn ONLY the fixed code, no markdown.`,2000);
    if(fixed.trim()){
      FS.files[FS.activeFile]=fixed;
      fgSetCMFile(FS.activeFile);
      forgeLog('Fixed all issues','ok');
      FS.aiIssues=[];FS.aiPanel=null;
      const drawer=document.getElementById('fg-ai-drawer');if(drawer)drawer.style.display='none';
    }
  }catch(e){forgeLog('Fix error: '+e.message,'err');}
  FS.aiLoading=false;fgRenderAIPanel();
}
async function fgAiChat(){
  const ci=document.getElementById('fg-chat-input');
  if(!ci)return;
  const userMsg=ci.value.trim();if(!userMsg||FS.aiLoading)return;
  ci.value='';
  FS.chatHistory.push({role:'user',content:userMsg});
  FS.aiLoading=true;fgRenderAIPanel();
  try{
    const reply=await callForgeGemini(`Code context (${FS.activeFile}):\n\`\`\`${FS.activeFile}\n${FS.files[FS.activeFile].slice(0,1500)}\n\`\`\`\n\nUser: ${userMsg}\n\nBe concise and precise.`);
    FS.chatHistory.push({role:'assistant',content:reply});
  }catch(e){FS.chatHistory.push({role:'assistant',content:'⚠ Error: '+e.message});}
  FS.aiLoading=false;fgRenderAIPanel();
}

function bindForgeEvents(){
  // File tabs
  const tabsEl=document.getElementById('fg-tabs');
  if(tabsEl){
    const fileColors={html:'#e06c75',css:'#7eb8f7',js:'#ffc247'};
    const tabLabels={html:'INDEX.html',css:'STYLE.css',js:'MAIN.js'};
    ['html','css','js'].forEach(f=>{
      const tab=document.createElement('div');
      tab.className='fg-ftab'+(FS.activeFile===f?' active':'');
      tab.innerHTML=`<div style="width:6px;height:6px;border-radius:50%;background:${fileColors[f]}"></div>${tabLabels[f]}`;
      tab.addEventListener('click',()=>{
        FS.activeFile=f;
        document.querySelectorAll('.fg-ftab').forEach(t=>t.classList.remove('active'));
        tab.classList.add('active');
        fgSetCMFile(f);
        FS.activeViewTab='preview';
        fgUpdateVtabs();
        fgRenderPreview();
        fgUpdateStats();
        if(cm)cm.focus();
      });
      tabsEl.appendChild(tab);
    });
  }
  // Preview mode buttons
  const pmg=document.getElementById('fg-pm-group');
  if(pmg){
    ['desktop','tablet','mobile'].forEach(m=>{
      const btn=document.createElement('button');
      btn.className='fg-ibtn'+(FS.previewMode===m?' active':'');
      btn.textContent=m.toUpperCase();
      btn.addEventListener('click',()=>{
        FS.previewMode=m;
        document.querySelectorAll('#fg-pm-group .fg-ibtn').forEach(b=>b.classList.toggle('active',b===btn));
        fgRenderPreview();
      });
      pmg.appendChild(btn);
    });
  }
  // View tabs
  document.querySelectorAll('.fg-vtab').forEach(tab=>{
    tab.addEventListener('click',()=>{
      FS.activeViewTab=tab.dataset.vtab;
      fgUpdateVtabs();
      fgRenderActivePanel();
    });
  });
  // Toolbar buttons
  document.getElementById('fg-undo')?.addEventListener('click',fgUndo);
  document.getElementById('fg-redo')?.addEventListener('click',fgRedo);
  document.getElementById('fg-compile-btn')?.addEventListener('click',()=>forgeCompile());
  document.getElementById('fg-save-btn')?.addEventListener('click',fgSave);
  document.getElementById('fg-export-btn')?.addEventListener('click',fgExport);
  document.getElementById('fg-search-btn')?.addEventListener('click',fgToggleSearch);
  document.getElementById('fg-auto-btn')?.addEventListener('click',()=>{
    FS.autoRun=!FS.autoRun;
    document.getElementById('fg-auto-btn')?.classList.toggle('active',FS.autoRun);
  });
  document.getElementById('fg-settings-btn')?.addEventListener('click',()=>{
    FS.showSettings=!FS.showSettings;
    const sd=document.getElementById('fg-settings');
    if(sd)sd.style.display=FS.showSettings?'flex':'none';
  });
  document.getElementById('fg-settings-close')?.addEventListener('click',()=>{
    FS.showSettings=false;
    const sd=document.getElementById('fg-settings');if(sd)sd.style.display='none';
  });
  // Console toggle
  document.getElementById('fg-console-header')?.addEventListener('click',()=>{
    FS.consoleOpen=!FS.consoleOpen;
    const cw=document.getElementById('fg-console-wrap');const lb=document.getElementById('fg-log-body');
    const ca=document.getElementById('fg-console-arrow');
    if(cw)cw.style.height=FS.consoleOpen?'140px':'30px';
    if(lb)lb.style.display=FS.consoleOpen?'block':'none';
    if(ca)ca.textContent=(FS.consoleOpen?'▼':'▲')+' SYSTEM LOG';
    if(cm){requestAnimationFrame(()=>cm.refresh());setTimeout(()=>cm.refresh(),220);}
  });
  document.getElementById('fg-log-clear')?.addEventListener('click',e=>{e.stopPropagation();FS.logs=[];const b=document.getElementById('fg-log-body');if(b)b.innerHTML='';});
  // Search
  const si=document.getElementById('fg-search-input');
  si?.addEventListener('input',e=>{FS.searchQ=e.target.value;FS.searchIdx=0;fgUpdateSearchUI();});
  si?.addEventListener('keydown',e=>{if(e.key==='Enter')fgNavSearch(e.shiftKey?-1:1);if(e.key==='Escape'){FS.showSearch=false;const bar=document.getElementById('fg-search-bar');if(bar)bar.style.display='none';}});
  document.getElementById('fg-sprev')?.addEventListener('click',()=>fgNavSearch(-1));
  document.getElementById('fg-snext')?.addEventListener('click',()=>fgNavSearch(1));
  document.getElementById('fg-scase')?.addEventListener('click',()=>{
    FS.caseSens=!FS.caseSens;
    document.getElementById('fg-scase')?.classList.toggle('active',FS.caseSens);
    fgUpdateSearchUI();
  });
  document.getElementById('fg-sreplace-toggle')?.addEventListener('click',()=>{
    FS.showReplace=!FS.showReplace;
    const rr=document.getElementById('fg-replace-row');if(rr)rr.style.display=FS.showReplace?'flex':'none';
  });
  document.getElementById('fg-sclose')?.addEventListener('click',()=>{FS.showSearch=false;const bar=document.getElementById('fg-search-bar');if(bar)bar.style.display='none';});
  document.getElementById('fg-replace-all')?.addEventListener('click',()=>{
    if(!FS.searchQ)return;
    const pat=new RegExp(FS.searchQ.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),FS.caseSens?'g':'gi');
    const count=(FS.files[FS.activeFile].match(pat)||[]).length;
    FS.files[FS.activeFile]=FS.files[FS.activeFile].replace(pat,FS.replaceQ);
    fgSetCMFile(FS.activeFile);
    forgeLog(`Replaced ${count} occurrences`,'ok');
    fgUpdateSearchUI();
  });
  const ri=document.getElementById('fg-replace-input');
  ri?.addEventListener('input',e=>{FS.replaceQ=e.target.value;});
  // Sidebar buttons
  document.querySelectorAll('.fg-sbtn').forEach(btn=>{
    btn.addEventListener('click',()=>{
      const a=btn.dataset.action;
      if(a==='search')fgToggleSearch();
      else if(a==='explain'){fgOpenAI('explain');fgAiExplain();}
      else if(a==='fix'){fgOpenAI('fix');fgAiAutoFix();}
      else if(a==='chat')fgOpenAI('chat');
      else if(a==='ast'){FS.activeViewTab='ast';fgUpdateVtabs();fgRenderAST();}
      else if(a==='tokens'){FS.activeViewTab='tokens';fgUpdateVtabs();fgRenderTokens();}
    });
  });
  // AI drawer close
  document.getElementById('fg-ai-close')?.addEventListener('click',()=>{
    FS.aiPanel=null;
    const d=document.getElementById('fg-ai-drawer');if(d)d.style.display='none';
    document.querySelectorAll('.fg-sbtn').forEach(b=>b.classList.remove('active'));
  });
  // Settings toggles
  const togglesEl=document.getElementById('fg-toggles');
  if(togglesEl){
    [['Syntax HL','syntaxHL'],['Word Wrap','wordWrap'],['Auto Compile','autoRun'],['Log Panel','consoleOpen']].forEach(([label,key])=>{
      const row=document.createElement('div');
      row.style.cssText='display:flex;justify-content:space-between;align-items:center;margin-bottom:5px';
      row.innerHTML=`<span style="font-size:9px;color:rgba(0,245,255,.5)">${label}</span><button class="fg-toggle${FS[key]?' on':''}" data-key="${key}"><span></span></button>`;
      row.querySelector('button').addEventListener('click',e=>{
        const k=e.currentTarget.dataset.key;
        FS[k]=!FS[k];
        e.currentTarget.classList.toggle('on',FS[k]);
        if(k==='wordWrap'&&cm)cm.setOption('lineWrapping',FS.wordWrap);
        if(k==='syntaxHL'&&cm)cm.setOption('mode',FS.syntaxHL?CM_MODE[FS.activeFile]:null);
        if(k==='consoleOpen'){
          const cw=document.getElementById('fg-console-wrap');const lb=document.getElementById('fg-log-body');
          if(cw)cw.style.height=FS.consoleOpen?'140px':'30px';
          if(lb)lb.style.display=FS.consoleOpen?'block':'none';
          if(cm){requestAnimationFrame(()=>cm.refresh());setTimeout(()=>cm.refresh(),220);}
        }
      });
      togglesEl.appendChild(row);
    });
  }
  // Font size
  document.getElementById('fg-font-dec')?.addEventListener('click',()=>{
    FS.fontSize=Math.max(9,FS.fontSize-.5);
    const fv=document.getElementById('fg-font-val');if(fv)fv.textContent=FS.fontSize+'px';
    if(cm)cm.getWrapperElement().style.fontSize=FS.fontSize+'px';
  });
  document.getElementById('fg-font-inc')?.addEventListener('click',()=>{
    FS.fontSize=Math.min(18,FS.fontSize+.5);
    const fv=document.getElementById('fg-font-val');if(fv)fv.textContent=FS.fontSize+'px';
    if(cm)cm.getWrapperElement().style.fontSize=FS.fontSize+'px';
  });
  document.getElementById('fg-tabsize')?.addEventListener('change',e=>{
    FS.tabSize=+e.target.value;
    if(cm){cm.setOption('tabSize',FS.tabSize);cm.setOption('indentUnit',FS.tabSize);}
  });
}

function fgUpdateVtabs(){
  document.querySelectorAll('.fg-vtab').forEach(t=>t.classList.toggle('active',t.dataset.vtab===FS.activeViewTab));
  ['preview','ast','tokens'].forEach(id=>{
    const el=document.getElementById('fg-panel-'+id);
    if(el)el.style.display=FS.activeViewTab===id?'flex':'none';
  });
  const pm=document.getElementById('fg-pm-group');
  if(pm)pm.style.display=FS.activeViewTab==='preview'?'flex':'none';
}

// ══════ FORGE VISIBILITY ══════
function updateForgeToggle(){
  const fw=document.getElementById('forge-wrap');
  const btn=document.getElementById('forge-toggle');
  const open=fw.style.display==='flex';
  btn.textContent=open?'✕ Hide F.O.R.G.E':'⊡ Show F.O.R.G.E';
  btn.classList.toggle('active',open);
  if(open&&cm){requestAnimationFrame(()=>cm.refresh());setTimeout(()=>cm.refresh(),260);}
}
function showForge(activeFile){
  mountForge();
  const fw=document.getElementById('forge-wrap');fw.style.display='flex';
  if(activeFile){
    FS.activeFile=activeFile;
    fgSetCMFile(activeFile);
    document.querySelectorAll('.fg-ftab').forEach((t,i)=>t.classList.toggle('active',['html','css','js'][i]===activeFile));
    FS.activeViewTab='preview';
    fgUpdateVtabs();fgRenderPreview();fgUpdateStats();
  }
  updateForgeToggle();
}
function hideForge(){document.getElementById('forge-wrap').style.display='none';updateForgeToggle();}
function toggleForge(){const fw=document.getElementById('forge-wrap');if(fw.style.display==='flex')hideForge();else showForge();}

// ══════ CODE MODULE CARD ══════
function addCodeModule(fileKey,title){
  const log=document.getElementById('log');
  const d=document.createElement('div');
  d.className='msg assistant';
  d.innerHTML=`<span class="role">› JARVIS</span>
    <div class="code-module" data-file="${fileKey}">
      <div class="cm-icon">&lt;/&gt;</div>
      <div class="cm-info">
        <div class="cm-title">${title||'Jarvis'}</div>
        <div class="cm-sub">Code · ${fileKey.toUpperCase()}</div>
      </div>
      <button class="cm-btn">Open</button>
    </div>`;
  d.querySelector('.code-module').addEventListener('click',()=>showForge(fileKey));
  log.appendChild(d);log.scrollTop=log.scrollHeight;
  if(!document.getElementById('tp').classList.contains('open'))toggleLog();
}

// ══════ CONVERSATION ══════
const SYS=`You are J.A.R.V.I.S. (Just A Rather Very Intelligent System) from Iron Man, integrated with F.O.R.G.E web studio.

When asked to create, build, or generate any web content, UI, animation, visualization, game, or app:
- Respond with VALID COMPLETE HTML (including <!DOCTYPE html><html>...</html>)
- The HTML will be rendered live in the F.O.R.G.E preview panel
- Make it visually stunning with the J.A.R.V.I.S aesthetic: dark backgrounds, cyan/blue glows, sci-fi fonts
- Include CSS and JS inline within the HTML

When NOT generating code (casual chat, questions, analysis):
- Be concise (2-3 sentences), professional, slightly formal
- Address user as Sir
- Do NOT wrap text in code blocks

FORGE_MODE indicates what the user expects:
- html: Always generate full HTML
- code: Generate code in appropriate language
- auto: Detect from context`;

let history=[],busy=false,provider='ollama',model='llama3.2',forgeMode='auto';
function buildMsgs(txt){history.push({role:'user',content:txt});if(history.length>30)history=history.slice(-30);return history;}
function recordReply(txt){history.push({role:'assistant',content:txt});}

async function queryOllama(txt){
  const host=document.getElementById('ohost').value.trim()||'http://localhost:11434';
  const msgs=buildMsgs(txt);
  const r=await fetch(host+'/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({model,messages:[{role:'system',content:SYS+'\n\nFORGE_MODE: '+forgeMode},...msgs],stream:false})});
  if(r.status===404)throw new Error(`Model "${model}" not installed. Run: ollama pull ${model}`);
  if(!r.ok)throw new Error('Ollama HTTP '+r.status);
  const d=await r.json();const rep=d?.message?.content||'No response.';recordReply(rep);return rep;
}

async function queryGemini(txt){
  const msgs=buildMsgs(txt);
  const rep=await callSharedGemini(msgs,SYS+'\n\nFORGE_MODE: '+forgeMode,4096);
  recordReply(rep);return rep;
}

function callSharedGemini(messages,systemPrompt,maxTokens=4096){
  const key=getKey();if(!key)throw new Error('Gemini API Key missing — paste it in ☰ Engine');
  const gm=getModel();
  const contents=messages.map(m=>({role:m.role==='assistant'?'model':'user',parts:[{text:m.content}]}));
  const body={contents,generationConfig:{maxOutputTokens:maxTokens,temperature:0.4}};
  if(systemPrompt)body.systemInstruction={parts:[{text:systemPrompt}]};
  return fetch(`https://generativelanguage.googleapis.com/v1beta/models/${gm}:generateContent?key=${key}`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
    .then(r=>{if(!r.ok)return r.json().then(e=>{throw new Error(e?.error?.message||'HTTP '+r.status)});return r.json();})
    .then(d=>d?.candidates?.[0]?.content?.parts?.[0]?.text||'No response.');
}

function extractCode(text){
  const htmlMatch=text.match(/```html\s*([\s\S]*?)```/i);
  if(htmlMatch)return{type:'html',code:htmlMatch[1].trim()};
  const codeMatch=text.match(/```(\w+)?\s*([\s\S]*?)```/);
  if(codeMatch)return{type:codeMatch[1]||'text',code:codeMatch[2].trim()};
  if(text.trim().toLowerCase().startsWith('<!doctype')||text.trim().startsWith('<html'))return{type:'html',code:text.trim()};
  return null;
}
function shouldRenderInForge(text,mode){
  if(mode==='html')return true;if(mode==='code')return false;
  if(text.trim().toLowerCase().startsWith('<!doctype'))return true;
  if(text.trim().startsWith('<html'))return true;
  if(/```html/i.test(text))return true;
  return false;
}

async function ask(txt){
  if(busy)return;busy=true;setStat('Processing…');
  document.getElementById('pin').textContent='› '+txt.slice(0,50)+'…';
  try{
    const rep=provider==='gemini'?await queryGemini(txt):await queryOllama(txt);
    document.getElementById('pin').textContent='';
    document.getElementById('pout').textContent=rep.slice(0,80)+'…';
    const goToForge=shouldRenderInForge(rep,forgeMode);
    let displayText=rep;
    if(goToForge){
      const extracted=extractCode(rep);
      const htmlCode=extracted&&extracted.type==='html'?extracted.code:(rep.trim().startsWith('<!doctype')||rep.trim().startsWith('<html')?rep.trim():null);
      if(htmlCode){
        FS.files.html=htmlCode;
        FS.histories.html=[...FS.histories.html,htmlCode].slice(-50);
        FS.histIdxs.html=FS.histories.html.length-1;
        FS.compiled={html:htmlCode};
        if(forgeMounted){fgSetCMFile('html');FS.activeViewTab='preview';fgUpdateVtabs();fgRenderPreview();fgUpdateStats();}
        addMsg('assistant','Code generated, Sir.');
        addCodeModule('html','Jarvis');
        toast('Code ready — open F.O.R.G.E to view');
        displayText=null;
      }else if(extracted){
        const lang=extracted.type;
        const fileKey=lang==='css'?'css':lang==='javascript'||lang==='js'?'js':'html';
        FS.files[fileKey]=extracted.code;
        FS.histories[fileKey]=[...FS.histories[fileKey],extracted.code].slice(-50);
        FS.histIdxs[fileKey]=FS.histories[fileKey].length-1;
        if(forgeMounted)fgSetCMFile(fileKey);
        addMsg('assistant',`Code generated, Sir.`);
        addCodeModule(fileKey,'Jarvis');
        toast('Code ready — open F.O.R.G.E to view');
        displayText=null;
      }
    }
    if(displayText!==null)addMsg('assistant',displayText);
    setStat('JARVIS Speaking…');
    speak(goToForge?'Code ready, Sir. Open F.O.R.G.E to view it.':rep);
    setTimeout(()=>{document.getElementById('pout').textContent='';setStat('Standby — Listening');},2500);
  }catch(e){
    document.getElementById('pin').textContent='';
    addMsg('assistant','⚠ '+e.message);toast('Error: '+e.message.slice(0,50));setStat('Error — check Engine');
    speak('I ran into an error, Sir. '+e.message.slice(0,140));
  }finally{busy=false;}
}

// ══════ UI UTILS ══════
function setConn(s){document.getElementById('conn-dot').className=s;document.getElementById('conn-label').textContent=s.toUpperCase();}
function setStat(t){const e=document.getElementById('sbar');e.textContent=t;e.classList.toggle('active',t!=='Standby');}
function addMsg(role,text){
  const log=document.getElementById('log'),d=document.createElement('div');
  d.className='msg '+role;
  const safe=text.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\n/g,'<br>');
  d.innerHTML=`<span class="role">${role==='user'?'› You':'› JARVIS'}</span><div class="bubble">${safe}</div>`;
  log.appendChild(d);log.scrollTop=log.scrollHeight;
  if(!document.getElementById('tp').classList.contains('open'))toggleLog();
}
function toast(msg){
  const e=document.createElement('div');e.className='toast';e.textContent=msg;
  document.getElementById('toasts').appendChild(e);
  setTimeout(()=>{e.style.opacity='0';e.style.transition='opacity .5s';setTimeout(()=>e.remove(),500);},3500);
}
const vsegs=[0,1,2,3,4,5,6].map(i=>document.getElementById('vs'+i));
function updateVol(v){
  const h=[4,6,10,16,10,6,4];
  vsegs.forEach((s,i)=>{const a=v*140>i*20;s.style.height=Math.min(22,a?Math.round(h[i]*(0.6+v)):4)+'px';s.style.background=a?'rgba(0,245,255,.7)':'rgba(0,245,255,.12)';});
}
let logOpen=false;
function toggleLog(){logOpen=!logOpen;document.getElementById('tp').classList.toggle('open',logOpen);document.getElementById('ltog').classList.toggle('po',logOpen);document.getElementById('ltog').textContent=logOpen?'‹ Logs':'Logs ›';}
let lpOpen=false;
function toggleLP(){lpOpen=!lpOpen;document.getElementById('lp').classList.toggle('open',lpOpen);document.getElementById('stog').classList.toggle('po',lpOpen);document.getElementById('stog').textContent=lpOpen?'✕ Engine':'☰ Engine';}

// ══════ JARVIS MODULE ══════
window.J={
  setProvider(p){provider=p;localStorage.setItem('jp',p);document.getElementById('p-ollama').classList.toggle('active',p==='ollama');document.getElementById('p-gemini').classList.toggle('active',p==='gemini');document.getElementById('og').style.display=p==='ollama'?'block':'none';document.getElementById('gg').style.display=p==='gemini'?'block':'none';toast('Provider → '+(p==='ollama'?'Ollama':'Gemini AI'));},
  pickModel(m){model=m;document.getElementById('omodel').value=m;localStorage.setItem('jom',m);document.querySelectorAll('#mpills .pill').forEach(p=>p.classList.toggle('active',p.textContent===m));toast('Model → '+m);},
  syncModel(){const v=document.getElementById('omodel').value.trim();model=v||'llama3.2';localStorage.setItem('jom',model);},
  pickGModel(m){document.getElementById('gmodel').value=m;localStorage.setItem('jgm',m);document.querySelectorAll('#gpills .pill').forEach(p=>p.classList.toggle('active',p.textContent.includes(m.split('-').pop())));toast('Gemini → '+m);},
  saveG(){const k=getKey();const m=document.getElementById('gmodel').value.trim();localStorage.setItem('jgk',k);localStorage.setItem('jgm',m);if(forgeMounted)fgUpdateStats();},
  setForgeMode(m){forgeMode=m;localStorage.setItem('jfm',m);toast('Forge Mode → '+m);},
  async testOllama(){
    const el=document.getElementById('ostat');el.style.color='rgba(245,200,50,.7)';el.textContent='Connecting...';
    try{
      const host=document.getElementById('ohost').value.trim()||'http://localhost:11434';
      const r=await fetch(host+'/api/tags',{signal:AbortSignal.timeout(5000)});
      if(!r.ok)throw new Error('HTTP '+r.status);
      const d=await r.json();const models=(d.models||[]).map(m=>m.name);
      el.style.color='rgba(0,255,136,.8)';el.textContent='Online ✔\nModels: '+(models.join(', ')||'none pulled');setConn('connected');toast('Ollama ✔');
    }catch(e){el.style.color='rgba(248,113,113,.8)';el.textContent='Failed: '+e.message+'\n\nFix: set OLLAMA_ORIGINS=* && ollama serve';setConn('error');}
  },
  async testGemini(){
    const el=document.getElementById('gstat'),key=getKey();
    if(!key){el.style.color='rgba(248,113,113,.8)';el.textContent='API Key empty!';return;}
    el.style.color='rgba(245,200,50,.7)';el.textContent='Testing...';
    try{
      const gm=document.getElementById('gmodel').value.trim()||'gemini-2.0-flash';
      const r=await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${gm}:generateContent?key=${key}`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({contents:[{role:'user',parts:[{text:'ping'}]}]}),signal:AbortSignal.timeout(8000)});
      if(!r.ok){const e=await r.json().catch(()=>({}));throw new Error(e?.error?.message||'HTTP '+r.status);}
      el.style.color='rgba(0,255,136,.8)';el.textContent='Online ✔\nModel: '+gm;setConn('connected');toast('Gemini ✔');
    }catch(e){el.style.color='rgba(248,113,113,.8)';el.textContent='Failed: '+e.message;setConn('error');}
  },
  testVoice(){speak('All systems online, Sir. J.A.R.V.I.S and F.O.R.G.E are ready.');},
  clearHistory(){history=[];document.getElementById('log').innerHTML='';toast('History cleared');}
};

// ══════ AUTO DETECT ══════
async function autoDetectOllama(){
  const msg=document.getElementById('init-msg');
  for(const host of['http://localhost:11434','http://127.0.0.1:11434']){
    try{
      msg.textContent='Scanning '+host+'...';
      const r=await fetch(host+'/api/tags',{signal:AbortSignal.timeout(3000)});
      if(r.ok){
        const d=await r.json();const models=(d.models||[]).map(m=>m.name);
        document.getElementById('ohost').value=host;
        if(models.length){const best=models.find(m=>m.startsWith('llama'))||models[0];J.pickModel(best.split(':')[0]);}
        msg.textContent='✔ Ollama detected! Ready.';setConn('connected');
        document.getElementById('ostat').textContent='Auto-detected ✔\nModels: '+(models.join(', ')||'none');
        document.getElementById('ostat').style.color='rgba(0,255,136,.8)';
        return true;
      }
    }catch(e){}
  }
  msg.textContent='Ollama not found — use Gemini AI via ☰ Engine';
  return false;
}

// ══════ LOAD CONFIG ══════
function loadConfig(){
  const p=localStorage.getItem('jp')||'ollama';
  const gk=localStorage.getItem('jgk')||'',gm=localStorage.getItem('jgm')||'gemini-2.0-flash';
  const oh=localStorage.getItem('joh')||'http://localhost:11434',om=localStorage.getItem('jom')||'llama3.2';
  const fm=localStorage.getItem('jfm')||'auto';
  document.getElementById('gkey').value=gk;document.getElementById('gmodel').value=gm;
  document.getElementById('ohost').value=oh;document.getElementById('omodel').value=om;
  document.getElementById('forge-mode').value=fm;
  model=om;provider=p;forgeMode=fm;
  document.getElementById('p-ollama').classList.toggle('active',p==='ollama');
  document.getElementById('p-gemini').classList.toggle('active',p==='gemini');
  document.getElementById('og').style.display=p==='ollama'?'block':'none';
  document.getElementById('gg').style.display=p==='gemini'?'block':'none';
}
loadConfig();

// ══════ EVENTS ══════
document.getElementById('ibtn').addEventListener('click',async()=>{
  document.getElementById('ibtn').disabled=true;
  document.getElementById('ibtn').textContent='Initializing…';
  initP();engineReady=true;
  startSTT();
  speak('J.A.R.V.I.S online. All systems nominal, Sir.');
  await startAudio();
  await autoDetectOllama();
  mountForge();
  updateForgeToggle();
  setTimeout(()=>{document.getElementById('init').classList.add('fo');setTimeout(()=>document.getElementById('init').style.display='none',900);},1200);
  setStat('Standby — Listening');
  toast('JARVIS ready');
});

document.getElementById('forge-toggle').addEventListener('click',toggleForge);

document.getElementById('mbtn').addEventListener('click',()=>{
  micMuted=!micMuted;
  document.getElementById('mbtn').classList.toggle('active',micMuted);
  document.getElementById('msvg').innerHTML=micMuted
    ?`<line x1="1" y1="1" x2="23" y2="23"/><path d="M9 9v3a3 3 0 0 0 5.12 2.12M15 9.34V5a3 3 0 0 0-5.94-.6"/><path d="M17 16.95A7 7 0 0 1 5 12v-2m14 0v2"/><line x1="12" y1="19" x2="12" y2="22"/>`
    :`<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/>`;
  if(micMuted){stopSTT();window.speechSynthesis.cancel();toast('Mic muted — text mode');}
  else{toast('Mic active — speak to JARVIS');startSTT();}
  setStat(micMuted?'Mic Muted':'Listening — speak to JARVIS…');
});

function submit(){const t=document.getElementById('txti').value.trim();if(!t||busy)return;addMsg('user',t);document.getElementById('txti').value='';ask(t);}
document.getElementById('sbtn').addEventListener('click',submit);
document.getElementById('txti').addEventListener('keydown',e=>{if(e.key==='Enter')submit();});
document.getElementById('ltog').addEventListener('click',toggleLog);
document.getElementById('stog').addEventListener('click',toggleLP);
document.getElementById('ohost').addEventListener('input',()=>localStorage.setItem('joh',document.getElementById('ohost').value.trim()));
</script>
</body>
</html>