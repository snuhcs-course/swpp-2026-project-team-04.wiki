"""Column-layout UML class diagrams rendered as HTML + SVG connectors, then PNG.

Each figure is a row of layers (view, view model, service, model, ...);
each layer holds columns of class boxes. Connectors are drawn after layout
from the real box positions, so the figure stays readable at any size.
"""

import html
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

LAYER_FILL = {
    "view": "#F1F3F7",
    "viewmodel": "#F4FBE6",
    "service": "#EDF2FB",
    "model": "#FDF5EA",
}
HEAD = {"interface": "#DCE6FB", "enum": "#FFE6BF", "sealed": "#FFE6BF", "abstract": "#E7EAF0"}


def esc(t):
    return html.escape(t)


class Box:
    def __init__(self, bid, name, stereo=None, attrs=(), methods=(), note=None, tag=None, width=None):
        self.id, self.name, self.stereo = bid, name, stereo
        self.attrs, self.methods, self.note, self.tag, self.width = attrs, methods, note, tag, width

    def html(self):
        head_bg = HEAD.get(self.stereo, "#FFFFFF")
        top = ""
        if self.tag:
            top += f'<div class="tag">{esc(self.tag)}</div>'
        if self.stereo:
            top += f'<div class="st">«{esc(self.stereo)}»</div>'
        top += f'<div class="nm">{esc(self.name)}</div>'
        parts = [f'<div class="hd" style="background:{head_bg}">{top}</div>']
        if self.attrs:
            parts.append('<div class="sec">' + "<br>".join(esc(a) for a in self.attrs) + "</div>")
        if self.methods:
            parts.append('<div class="sec">' + "<br>".join(esc(m) for m in self.methods) + "</div>")
        style = f' style="width:{self.width}px"' if self.width else ""
        box = f'<div class="box" id="{self.id}"{style}>{"".join(parts)}</div>'
        if self.note:
            box = f'<div class="wrap">{box}<div class="note">{esc(self.note)}</div></div>'
        else:
            box = f'<div class="wrap">{box}</div>'
        return box


class Column:
    def __init__(self, gap=18):
        self.items, self.gap = [], gap

    def box(self, bid, name, **kw):
        b = Box(bid, name, **kw)
        self.items.append(b)
        return bid

    def html(self):
        return f'<div class="col" style="gap:{self.gap}px">' + "".join(i.html() for i in self.items) + "</div>"


class Layer:
    def __init__(self, label, fill):
        self.label, self.fill, self.cols = label, fill, []

    def column(self, gap=18):
        c = Column(gap)
        self.cols.append(c)
        return c

    def html(self):
        return (
            f'<div class="layer" style="background:{self.fill}"><div class="lh">{esc(self.label)}</div>'
            f'<div class="cols">' + "".join(c.html() for c in self.cols) + "</div></div>"
        )


class Figure:
    def __init__(self, name, title, subtitle):
        self.name, self.title, self.subtitle = name, title, subtitle
        self.layers, self.edges, self.footer = [], [], None
        self.show_legend = True
        self.css = ''

    def layer(self, label, kind="view"):
        l = Layer(label, LAYER_FILL.get(kind, kind))
        self.layers.append(l)
        return l

    def edge(self, a, b, kind="uses", label=None):
        self.edges.append({"a": a, "b": b, "kind": kind, "label": label})

    def page(self):
        legend = (
            '<div class="legend"><b>Legend</b>'
            '<div><svg width="70" height="12"><path d="M8 6 H64" stroke="#141A26"/><path d="M1 6 L7 2 L13 6 L7 10 Z" fill="#141A26"/><path d="M58 2 L66 6 L58 10" fill="none" stroke="#141A26"/></svg> owns / creates (lifetime)</div>'
            '<div><svg width="70" height="12"><path d="M2 6 H64" stroke="#141A26"/><path d="M58 2 L66 6 L58 10" fill="none" stroke="#141A26"/></svg> uses (holds a reference)</div>'
            '<div><svg width="70" height="12"><path d="M2 6 H58" stroke="#141A26" stroke-dasharray="5 4"/><path d="M58 1 L67 6 L58 11 Z" fill="#fff" stroke="#141A26"/></svg> implements / extends</div>'
            '<div><svg width="70" height="12"><path d="M2 6 H64" stroke="#141A26" stroke-dasharray="5 4"/><path d="M58 2 L66 6 L58 10" fill="none" stroke="#141A26"/></svg> produces / sends / opens</div>'
            "</div>"
        )
        if not self.show_legend:
            legend = ''
        footer = f'<div class="footer">{esc(self.footer)}</div>' if self.footer else ""
        return PAGE.replace("%TITLE%", esc(self.title)).replace("%SUB%", esc(self.subtitle)).replace(
            "%LAYERS%", "".join(l.html() for l in self.layers)
        ).replace("%LEGEND%", legend).replace("%FOOTER%", footer).replace("%EDGES%", json.dumps(self.edges)).replace("</style>", self.css + "</style>")

    def render(self, out_dir):
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        html_path = out / f"{self.name}.html"
        html_path.write_text(self.page(), encoding="utf-8")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1200, "height": 800}, device_scale_factor=2)
            page.goto(html_path.resolve().as_uri())
            page.wait_for_function("window.__done === true")
            missing = page.evaluate("window.__missing")
            if missing:
                raise SystemExit(f"{self.name}: unknown edge ends {missing}")
            page.locator("#fig").screenshot(path=str(out / f"{self.name}.png"))
            browser.close()
        return out / f"{self.name}.png"


PAGE = r"""<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}
body{margin:0;background:#fff;font-family:"Liberation Sans","Noto Sans CJK KR",Arial,sans-serif;color:#141A26}
#fig{position:relative;display:inline-block;padding:28px 32px 28px 32px;background:#fff}
h1{font-size:26px;margin:0 0 4px 0}
.sub{font-size:13px;color:#4A5366}
.row{display:flex;gap:22px;align-items:stretch}
.layer{border-radius:14px;padding:10px 14px 16px 14px}
.lh{font-size:12px;font-weight:700;color:#4A5366;letter-spacing:.3px;margin-bottom:10px}
.cols{display:flex;gap:30px;align-items:flex-start}
.col{display:flex;flex-direction:column}
.wrap{position:relative;z-index:2}
.box{background:rgba(255,255,255,0.84);border:1.4px solid #141A26;font-size:11.5px;line-height:1.38;min-width:190px;max-width:360px}
.hd{text-align:center;opacity:.97;padding:5px 8px;border-bottom:1.4px solid #141A26}
.tag{font-size:9.5px;font-style:italic;color:#586073}
.st{font-size:9.5px;font-style:italic;color:#4A5366}
.nm{font-weight:700;font-size:13px}
.sec{padding:5px 8px;border-bottom:1px solid #8A93A5;white-space:nowrap}
.sec:last-child{border-bottom:none}
.note{font-size:10px;font-style:italic;color:#586073;margin-top:4px;max-width:330px}
svg#edges{position:absolute;left:0;top:0;z-index:1;pointer-events:none}
svg#labels{position:absolute;left:0;top:0;z-index:3;pointer-events:none}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:40px;margin-bottom:16px}
.legend{flex:none;border:1px solid #D5DAE3;border-radius:8px;padding:8px 12px;font-size:11px;background:#fff;z-index:4}
.legend div{display:flex;align-items:center;gap:8px;margin-top:3px}
.footer{font-size:11px;color:#586073;margin-top:14px;max-width:1500px}
</style></head><body>
<div id="fig"><div class="top"><div><h1>%TITLE%</h1><div class="sub">%SUB%</div></div>%LEGEND%</div>
<div class="row">%LAYERS%</div>%FOOTER%
<svg id="edges"></svg><svg id="labels"></svg></div>
<script>
const EDGES = %EDGES%;
const fig = document.getElementById('fig');
const svg = document.getElementById('edges');
const lsvg = document.getElementById('labels');
const NS = 'http://www.w3.org/2000/svg';
function rect(id){const e=document.getElementById(id); if(!e) return null; const r=e.getBoundingClientRect(), f=fig.getBoundingClientRect();
  return {l:r.left-f.left,t:r.top-f.top,r:r.right-f.left,b:r.bottom-f.top,cx:(r.left+r.right)/2-f.left,cy:(r.top+r.bottom)/2-f.top};}
const fr = fig.getBoundingClientRect();
for (const s of [svg,lsvg]) {s.setAttribute('width',fr.width); s.setAttribute('height',fr.height);}
window.__missing = [];
const ends = {};  // key node|side -> list of {edge, which, other}
const plans = [];
for (const e of EDGES) {
  const A=rect(e.a), B=rect(e.b);
  if(!A||!B){window.__missing.push(e.a+'->'+e.b); continue;}
  let sa, sb;
  if (B.l >= A.r - 4) {sa='R'; sb='L';}
  else if (B.r <= A.l + 4) {sa='L'; sb='R';}
  else if (B.t >= A.b - 2) {sa='B'; sb='T';}
  else {sa='T'; sb='B';}
  const p={e,A,B,sa,sb};
  plans.push(p);
  (ends[e.a+'|'+sa] ||= []).push({p,which:'a',other:B});
  (ends[e.b+'|'+sb] ||= []).push({p,which:'b',other:A});
}
for (const key in ends) {
  const list = ends[key]; const [id, side] = key.split('|'); const R = rect(id);
  const horiz = side==='L'||side==='R';
  list.sort((u,v)=> horiz ? (u.other.cy - v.other.cy) : (u.other.cx - v.other.cx));
  const n = list.length;
  list.forEach((it,i)=>{
    let x,y;
    if (horiz) {const lo=R.t+14, hi=Math.max(lo,R.b-14); y = n===1 ? Math.min(R.cy, R.t+ Math.min(60,(R.b-R.t)/2)) : lo + (hi-lo)*(i+0.5)/n; x = side==='L'?R.l:R.r;}
    else {const lo=R.l+20, hi=Math.max(lo,R.r-20); x = n===1 ? R.cx : lo+(hi-lo)*(i+0.5)/n; y = side==='T'?R.t:R.b;}
    it.p[it.which==='a'?'pa':'pb']={x,y};
  });
}
function mk(tag, attrs, parent){const el=document.createElementNS(NS,tag); for(const k in attrs) el.setAttribute(k,attrs[k]); (parent||svg).appendChild(el); return el;}
function head(x,y,ang,kind){
  const c=Math.cos(ang), s=Math.sin(ang);
  const P=(dx,dy)=>[x+dx*c-dy*s, y+dx*s+dy*c];
  if(kind==='implements'){const a=P(-11,-6),b=P(-11,6); mk('path',{d:`M${x} ${y} L${a} L${b} Z`,fill:'#fff',stroke:'#141A26','stroke-width':1.3});}
  else {const a=P(-9,-5),b=P(-9,5); mk('path',{d:`M${a} L${x} ${y} L${b}`,fill:'none',stroke:'#141A26','stroke-width':1.3});}
}
function diamond(x,y,ang){const c=Math.cos(ang), s=Math.sin(ang); const P=(dx,dy)=>[x+dx*c-dy*s, y+dx*s+dy*c];
  mk('path',{d:`M${x} ${y} L${P(6,-4.5)} L${P(12,0)} L${P(6,4.5)} Z`,fill:'#141A26'});}
for (const p of plans) {
  const {pa,pb,sa,sb,e} = p;
  const dir = {R:[1,0],L:[-1,0],B:[0,1],T:[0,-1]};
  const dist = Math.hypot(pb.x-pa.x,pb.y-pa.y);
  const k = Math.max(30, Math.min(160, dist*0.42));
  const c1=[pa.x+dir[sa][0]*k, pa.y+dir[sa][1]*k], c2=[pb.x+dir[sb][0]*k, pb.y+dir[sb][1]*k];
  const dashed = e.kind==='implements'||e.kind==='creates'||e.kind==='plain';
  mk('path',{d:`M${pa.x} ${pa.y} C${c1} ${c2} ${pb.x} ${pb.y}`,fill:'none',stroke:'#141A26','stroke-width':1.2,'stroke-dasharray':dashed?'5 4':'none',opacity:0.9});
  if(e.kind!=='plain') head(pb.x,pb.y,Math.atan2(pb.y-c2[1],pb.x-c2[0]),e.kind);
  if(e.kind==='owns') diamond(pa.x,pa.y,Math.atan2(c1[1]-pa.y,c1[0]-pa.x));
  if(e.label){
    const t=0.5, mt=1-t;
    const x=mt*mt*mt*pa.x+3*mt*mt*t*c1[0]+3*mt*t*t*c2[0]+t*t*t*pb.x;
    const y=mt*mt*mt*pa.y+3*mt*mt*t*c1[1]+3*mt*t*t*c2[1]+t*t*t*pb.y;
    const tx=mk('text',{x,y:y+3.5,'text-anchor':'middle','font-size':10,'font-family':'Liberation Sans, Noto Sans CJK KR, sans-serif',fill:'#141A26'},lsvg);
    tx.textContent=e.label;
    const bb=tx.getBBox();
    const bg=mk('rect',{x:bb.x-3,y:bb.y-1,width:bb.width+6,height:bb.height+2,fill:'#fff',opacity:0.92,rx:3},lsvg);
    lsvg.insertBefore(bg,tx);
  }
}
window.__done = true;
</script></body></html>"""
