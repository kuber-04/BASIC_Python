import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(
    page_title="3D Heart · Python Visualizer",
    page_icon="❤️",
    layout="centered",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@300;400;500;600&family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap');
:root {
    --bg:#0a0b10;--surface:#11131b;--surface2:#181b26;--border:#222636;
    --accent:#ff2255;--accent2:#ff7096;--green:#3dffa0;--blue:#5bc8fa;
    --yellow:#ffd166;--purple:#c77dff;--text:#c9d1e0;--muted:#4a5368;
    --line-hl:rgba(255,34,85,0.06);
}
html,body,[class*="css"]{font-family:'Fira Code',monospace!important;background-color:var(--bg)!important;color:var(--text)!important;}
#MainMenu,footer,header{visibility:hidden;}
.block-container{padding:1.5rem 1.5rem 4rem!important;max-width:860px!important;}
.topbar{display:flex;align-items:center;gap:8px;padding:10px 16px;background:var(--surface);border:1px solid var(--border);border-radius:10px 10px 0 0;font-size:.7rem;color:var(--muted);letter-spacing:.05em;}
.dot{width:12px;height:12px;border-radius:50%;}
.dot-r{background:#ff5f57;}.dot-y{background:#febc2e;}.dot-g{background:#28c840;}
.tab-name{margin-left:12px;background:var(--surface2);border:1px solid var(--border);border-radius:4px;padding:3px 14px;color:var(--text);font-size:.72rem;}
.editor-wrap{background:var(--surface);border:1px solid var(--border);border-top:none;border-radius:0 0 10px 10px;overflow:hidden;margin-bottom:24px;box-shadow:0 20px 60px rgba(0,0,0,.6);}
.editor-inner{display:flex;font-size:.82rem;line-height:1.75;}
.line-nums{background:var(--surface);border-right:1px solid var(--border);padding:20px 14px 20px 18px;color:var(--muted);text-align:right;user-select:none;min-width:48px;font-size:.76rem;}
.code-area{padding:20px;overflow-x:auto;flex:1;white-space:pre;}
.kw{color:var(--purple);font-weight:500;}.fn{color:var(--blue);}.num{color:var(--yellow);}
.str{color:var(--green);}.op{color:var(--accent2);}.cm{color:var(--muted);font-style:italic;}
.hl{background:var(--line-hl);display:block;margin:0 -20px;padding:0 20px;}.cond{color:var(--accent);}
.output-header{display:flex;align-items:center;gap:10px;font-size:.72rem;color:var(--muted);letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px;padding-left:4px;}
.output-header::before{content:'';display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--green);box-shadow:0 0 8px var(--green);animation:blink 1.4s infinite;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.2}}
.terminal{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:24px 28px;box-shadow:0 20px 60px rgba(0,0,0,.5);font-size:1.1rem;line-height:1.9;letter-spacing:.06em;overflow-x:auto;}
.terminal-prompt{color:var(--muted);font-size:.72rem;margin-bottom:14px;display:flex;align-items:center;gap:8px;}
.terminal-prompt .ps{color:var(--green);}
.stats-strip{display:flex;gap:16px;margin-top:20px;flex-wrap:wrap;}
.stat-card{flex:1;min-width:140px;background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:14px 18px;box-shadow:0 4px 20px rgba(0,0,0,.3);}
.stat-label{font-size:.64rem;color:var(--muted);text-transform:uppercase;letter-spacing:.1em;margin-bottom:6px;}
.stat-value{font-size:1.35rem;font-weight:700;color:var(--text);font-family:'Space Mono',monospace;}
.stat-accent-r{color:var(--accent)!important;}.stat-accent-g{color:var(--green)!important;}
.stat-accent-b{color:var(--blue)!important;}.stat-accent-y{color:var(--yellow)!important;}
.stSlider>div>div>div{background:var(--accent)!important;}
.stButton>button{background:var(--accent)!important;color:white!important;border:none!important;border-radius:6px!important;font-family:'Fira Code',monospace!important;font-size:.8rem!important;padding:.5rem 1.4rem!important;letter-spacing:.05em!important;cursor:pointer!important;transition:opacity .2s!important;}
.stButton>button:hover{opacity:.82!important;}
label,.stSlider label,.stCheckbox label{font-family:'Fira Code',monospace!important;font-size:.78rem!important;color:var(--muted)!important;letter-spacing:.04em!important;}
.statusbar{display:flex;justify-content:space-between;align-items:center;padding:7px 16px;background:var(--accent);border-radius:0 0 6px 6px;font-size:.65rem;color:white;letter-spacing:.07em;margin-top:-1px;}
</style>
""", unsafe_allow_html=True)

# ── Logic ──
ROWS, COLS = 6, 7

def is_heart(i, j):
    return (
        (i == 0 and j in (1,2,4,5)) or
        (i == 1 and j in (0,3,6))   or
        (i == 2 and j in (0,6))     or
        (i == 3 and j in (1,5))     or
        (i == 4 and j in (2,4))     or
        (i == 5 and j == 3)
    )

def build_grid(emoji, filler, spacing):
    sep = " " * spacing
    return [sep.join(emoji if is_heart(i,j) else filler for j in range(COLS)) for i in range(ROWS)]

heart_cells = sum(1 for i in range(ROWS) for j in range(COLS) if is_heart(i,j))
total_cells = ROWS * COLS
empty_cells = total_cells - heart_cells
density     = f"{heart_cells/total_cells*100:.1f}%"

# ── Sidebar ──
with st.sidebar:
    st.markdown("""
    <div style='font-size:1.1rem;font-weight:700;color:#ff2255;font-family:"Space Mono",monospace;margin-bottom:4px;'>❤ Controls</div>
    <div style='font-size:.68rem;color:#4a5368;margin-bottom:20px;font-family:"Fira Code",monospace;'>Modify the pattern output</div>
    """, unsafe_allow_html=True)
    emoji   = st.text_input("Heart symbol", value="❤️", max_chars=4)
    filler  = st.text_input("Empty symbol", value="·",  max_chars=4)
    spacing = st.slider("Cell spacing", 0, 4, 1)
    animate = st.checkbox("Animate reveal", value=False)
    st.markdown("---")
    run = st.button("▶  Run Code")

# ── 3D Heart via components.html ──
THREE_HTML = """
<!DOCTYPE html>
<html>
<head>
<style>
*{margin:0;padding:0;box-sizing:border-box;}
body{background:radial-gradient(ellipse at 50% 40%,#1a0812 0%,#080a10 100%);overflow:hidden;}
canvas{display:block;width:100%!important;height:100%!important;}
#label{position:fixed;bottom:12px;right:16px;font-family:'Fira Code',monospace;font-size:11px;color:#4a5368;letter-spacing:.1em;}
</style>
</head>
<body>
<canvas id="c"></canvas>
<div id="label">drag to rotate · 3D</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
const canvas = document.getElementById('c');
const W = window.innerWidth, H = window.innerHeight;
canvas.width = W; canvas.height = H;

const renderer = new THREE.WebGLRenderer({canvas, antialias:true, alpha:true});
renderer.setPixelRatio(devicePixelRatio);
renderer.setSize(W, H);
renderer.setClearColor(0x000000, 0);

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(42, W/H, 0.1, 100);
camera.position.set(0, 0, 6.5);

// Lighting
scene.add(new THREE.AmbientLight(0xffffff, 0.3));
const pl1 = new THREE.PointLight(0xff1144, 4, 30);
pl1.position.set(4, 4, 5); scene.add(pl1);
const pl2 = new THREE.PointLight(0xff88cc, 2.5, 22);
pl2.position.set(-4, -2, 4); scene.add(pl2);
const dl = new THREE.DirectionalLight(0xffeeff, 1.2);
dl.position.set(1, 6, 4); scene.add(dl);
const rim = new THREE.PointLight(0x4466ff, 1.5, 20);
rim.position.set(-5, 0, -3); scene.add(rim);

// Heart shape
const shape = new THREE.Shape();
shape.moveTo(0, 0);
shape.bezierCurveTo( 0,   -0.3,  -0.5, -1.4, -1.1, -1.4);
shape.bezierCurveTo(-1.9, -1.4,  -1.9, -0.1, -1.9, -0.1);
shape.bezierCurveTo(-1.9,  0.65, -1.3,  1.3,  0,    1.85);
shape.bezierCurveTo( 1.3,  1.3,   1.9,  0.65,  1.9, -0.1);
shape.bezierCurveTo( 1.9, -0.1,   1.9, -1.4,   1.1, -1.4);
shape.bezierCurveTo( 0.5, -1.4,   0,   -0.3,   0,    0);

const geo = new THREE.ExtrudeGeometry(shape, {
  depth:0.7, bevelEnabled:true,
  bevelSegments:12, steps:4,
  bevelSize:0.22, bevelThickness:0.22
});
geo.center();

const mat = new THREE.MeshPhongMaterial({
  color:0xff1144, specular:0xff99cc,
  shininess:160, emissive:0x660011, emissiveIntensity:0.3
});
const heart = new THREE.Mesh(geo, mat);
scene.add(heart);

// Particles
const pGeo = new THREE.BufferGeometry();
const N = 280, pos = new Float32Array(N*3);
for(let i=0;i<N;i++){
  pos[i*3]   = (Math.random()-.5)*14;
  pos[i*3+1] = (Math.random()-.5)*14;
  pos[i*3+2] = (Math.random()-.5)*8;
}
pGeo.setAttribute('position', new THREE.BufferAttribute(pos,3));
const pts = new THREE.Points(pGeo, new THREE.PointsMaterial({
  color:0xff3366, size:0.05, transparent:true, opacity:0.55
}));
scene.add(pts);

// Interaction
let rotY=0, rotX=0.15, velY=0.007, velX=0, drag=false, px=0, py=0, t=0;
document.addEventListener('mousedown', e=>{drag=true;px=e.clientX;py=e.clientY;});
document.addEventListener('touchstart', e=>{drag=true;px=e.touches[0].clientX;py=e.touches[0].clientY;},{passive:true});
document.addEventListener('mouseup', ()=>drag=false);
document.addEventListener('touchend', ()=>drag=false);
document.addEventListener('mousemove', e=>{
  if(!drag)return;
  velY=(e.clientX-px)*0.014; velX=(e.clientY-py)*0.014;
  rotY+=velY; rotX+=velX; px=e.clientX; py=e.clientY;
});
document.addEventListener('touchmove', e=>{
  if(!drag)return;
  velY=(e.touches[0].clientX-px)*0.014; velX=(e.touches[0].clientY-py)*0.014;
  rotY+=velY; rotX+=velX; px=e.touches[0].clientX; py=e.touches[0].clientY;
},{passive:true});

(function loop(){
  requestAnimationFrame(loop);
  t += 0.016;
  if(!drag){ velY*=0.96; velX*=0.96; rotY+=velY; rotX+=velX; rotY+=0.007; }
  const pulse = 1 + 0.042*Math.sin(t*2.8);
  heart.scale.setScalar(pulse);
  heart.rotation.y = rotY;
  heart.rotation.x = Math.max(-0.72, Math.min(0.72, rotX));
  pl1.position.x = Math.sin(t*0.55)*4;
  pl1.position.y = Math.cos(t*0.4)*2.5 + 1;
  pts.rotation.y += 0.0008;
  renderer.render(scene, camera);
})();
</script>
</body>
</html>
"""

components.html(THREE_HTML, height=480)

# ── Code Editor Panel ──
st.markdown("""
<div class="topbar">
  <span class="dot dot-r"></span><span class="dot dot-y"></span><span class="dot dot-g"></span>
  <span class="tab-name">heart_pattern.py</span>
  <span style="margin-left:auto;">Python 3.12</span>
</div>
<div class="editor-wrap">
  <div class="editor-inner">
    <div class="line-nums">1<br>2<br>3<br>4<br>5<br>6<br>7<br>8<br>9<br>10<br>11</div>
    <div class="code-area"><span class="cm"># ── Heart Pattern · Python ────────────────────</span>

<span class="kw">for</span> i <span class="kw">in</span> <span class="fn">range</span>(<span class="num">6</span>):
    <span class="kw">for</span> j <span class="kw">in</span> <span class="fn">range</span>(<span class="num">7</span>):
        <span class="kw">if</span> <span class="op">(</span><span class="hl"><span class="cond">(i==0 and (j==1 or j==2 or j==4 or j==5))</span> <span class="kw">or</span>
            <span class="cond">(i==1 and (j==0 or j==3 or j==6))</span> <span class="kw">or</span>
            <span class="cond">(i==2 and (j==0 or j==6))</span>         <span class="kw">or</span>
            <span class="cond">(i==3 and (j==1 or j==5))</span>         <span class="kw">or</span>
            <span class="cond">(i==4 and (j==2 or j==4))</span>         <span class="kw">or</span>
            <span class="cond">(i==5 and j==3)</span></span><span class="op">)</span>:
            <span class="fn">print</span>(<span class="str">"❤️"</span>, end=<span class="str">" "</span>)
        <span class="kw">else</span>:
            <span class="fn">print</span>(<span class="str">"  "</span>, end=<span class="str">" "</span>)
    <span class="fn">print</span>()</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Stats ──
st.markdown(f"""
<div class="stats-strip">
  <div class="stat-card"><div class="stat-label">Heart cells</div><div class="stat-value stat-accent-r">{heart_cells}</div></div>
  <div class="stat-card"><div class="stat-label">Empty cells</div><div class="stat-value stat-accent-b">{empty_cells}</div></div>
  <div class="stat-card"><div class="stat-label">Grid size</div><div class="stat-value stat-accent-y">{ROWS}×{COLS}</div></div>
  <div class="stat-card"><div class="stat-label">Fill density</div><div class="stat-value stat-accent-g">{density}</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Terminal Output ──
st.markdown("""
<div class="output-header">Terminal Output</div>
<div class="terminal">
  <div class="terminal-prompt"><span class="ps">❯</span><span style="color:#c9d1e0;">python heart_pattern.py</span></div>
""", unsafe_allow_html=True)

lines = build_grid(emoji or "❤️", filler or " ", spacing)
output_placeholder = st.empty()

if animate and run:
    revealed = []
    for line in lines:
        revealed.append(line)
        output_placeholder.markdown("\n".join(revealed))
        time.sleep(0.18)
else:
    output_placeholder.markdown("\n".join(lines))

st.markdown("</div>", unsafe_allow_html=True)

# ── Status Bar ──
st.markdown("""
<div class="statusbar">
  <span>● Python · UTF-8 · LF</span>
  <span>Ln 11, Col 14</span>
  <span>heart_pattern.py — no issues ❤️</span>
</div>
""", unsafe_allow_html=True)