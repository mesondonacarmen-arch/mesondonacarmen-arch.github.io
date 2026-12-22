# uso: python3 menu.py  (lee menu.json) -> menu_out.png/jpg/pdf
import json, asyncio, sys, os
from playwright.async_api import async_playwright
D=json.load(open('menu.json',encoding='utf-8'))
def ps(t): return 37 if len(t)<=14 else (31 if len(t)<=26 else 27)
AL=D.get('alergenos',{}); ORD=['GL','CR','HU','PE','FC','LA','MO','SU','AP','MU']
def bd(t): return ''.join(f'<b>{c}</b>' for c in sorted(AL.get(t,[]),key=ORD.index))
def li(items,cls): return ''.join(f'<li class="{cls}"><i></i><span>{t}</span>'+(f'<div class="al">{bd(t)}</div>' if AL else '')+'</li>' for t in items)
USED=[c for c in ORD if any(c in v for v in AL.values())]
LEG=D.get('leyenda',{})
def leg():
    if not AL: return ''
    items=[f'<span class="lg"><b>{c}</b>{LEG[c]}</span>' for c in USED]
    k=(len(items)+1)//2
    return '<div class="leg"><div>'+''.join(items[:k])+'</div><div>'+''.join(items[k:])+'</div></div>'
html=f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>
@font-face{{font-family:LB;font-weight:400;font-style:normal;src:url(assets/libre-baskerville-latin-400-normal.woff2)}}
@font-face{{font-family:LB;font-weight:400;font-style:italic;src:url(assets/libre-baskerville-latin-400-italic.woff2)}}
@font-face{{font-family:LB;font-weight:700;font-style:normal;src:url(assets/libre-baskerville-latin-700-normal.woff2)}}
@font-face{{font-family:LB;font-weight:700;font-style:italic;src:url(assets/libre-baskerville-latin-700-italic.woff2)}}
@page{{size:1024px 1536px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1024px;height:1536px;background:#FBFAF8}}
body{{position:relative;overflow:hidden;font-family:LB,Georgia,serif;color:#19344F;background:radial-gradient(ellipse at 50% 40%,#FDFCFB 0%,#FBFAF8 60%,#F8F6F5 100%)}}
svg.frame{{position:absolute;left:0;top:0}}
.logo{{position:absolute;left:232px;top:36px;width:560px;height:auto}}
h1{{position:absolute;left:0;width:1024px;top:262px;text-align:center;font-weight:700;font-size:74px;line-height:1;letter-spacing:.035em;white-space:nowrap}}
.sep{{position:absolute;left:180px;width:666px;top:355px;height:10px}}
.main{{position:absolute;left:0;top:388px;width:1024px;height:846px;display:flex;flex-direction:column;justify-content:space-between}}
.sec{{width:1024px}}
.pill{{margin:0 auto;display:block;width:max-content;padding:0 40px;height:56px;line-height:58px;border-radius:16px;font-weight:700;font-size:37px;letter-spacing:.06em;text-align:center;position:relative}}
.pill.p{{background:#FAE0DF}} .pill.t{{background:#D0E6E3}}
.pill::before,.pill::after{{content:"";position:absolute;top:28px;height:2px;width:var(--lw,0px)}}
.pill.fl::before{{left:calc(-1*var(--lw) - 4px);background:var(--lc)}} .pill.fl::after{{right:calc(-1*var(--lw) - 4px);background:var(--lc)}}
ul{{list-style:none;margin:0 0 0 250px;width:690px}}
li{{display:flex;align-items:flex-start;font-family:'Crimson Text','Libre Baskerville',serif;font-size:32px;line-height:1.2;min-height:var(--ih);padding:5px 0 0;color:#19344F}}
li i{{flex:none;width:12px;height:12px;border-radius:50%;margin:.5em 26px 0 0}}
li.p i{{background:#F6A1AB}} li.t i{{background:#70C5C0}}
li span{{text-wrap:pretty}}
.price{{position:absolute;left:255px;top:1252px;width:507px;height:122px;text-align:center}}
.price svg{{position:absolute;left:0;top:0}}
.price b{{position:absolute;left:0;width:100%;top:2px;font-size:78px;line-height:1.2;font-weight:700;letter-spacing:.03em}}
.price em{{position:absolute;left:0;width:100%;top:85px;font-size:25px;line-height:1.3}}
.dot{{position:absolute;width:12px;height:12px;border-radius:50%}}
.sep2{{position:absolute;left:185px;width:640px;top:1383px;height:12px}}
.aviso{{position:absolute;left:0;width:1024px;top:1395px;text-align:center;color:#1E9B8E;font-weight:700;font-size:28px;letter-spacing:.04em}}
ul.av{{position:absolute;left:190px;top:1429px;width:700px;margin:0}}
ul.av li{{font-size:24px;min-height:25px;padding:0;line-height:25px;align-items:center}} ul.av li i{{width:9px;height:9px;background:#70C5C0;margin:0 18px 0 0}} ul.av li span{{white-space:nowrap}}

.al{{display:flex;gap:3px;flex:none;margin-left:10px;align-self:center}}
.al b,.lg b{{display:inline-block;width:24px;height:24px;border-radius:50%;border:1.6px solid #19344F;background:#fff;color:#19344F;font:700 11px/21px 'Liberation Sans',Arial,sans-serif;text-align:center}}
li span{{flex:1}}
.leg{{position:absolute;left:0;width:1024px;top:1176px}}
.leg div{{display:flex;justify-content:center;gap:20px;height:31px;align-items:center;font-family:'Crimson Text','Libre Baskerville',serif;font-size:22px;color:#19344F}}
.lg{{display:inline-flex;align-items:center;gap:7px;white-space:nowrap}}
.lg b{{width:26px;height:26px;line-height:23px}}
{'.main{height:780px} .main ul{margin-left:222px;width:742px} .main li{font-size:31px;line-height:'+('1.12' if len(D['primeros'])+len(D['segundos'])+len(D['postres'])>=15 else '1.15')+';padding-top:'+('0' if len(D['primeros'])+len(D['segundos'])+len(D['postres'])>=15 else '2px')+';min-height:'+('35' if len(D['primeros'])+len(D['segundos'])+len(D['postres'])>=15 else '37')+'px!important}' if AL else ''}
.wm{{z-index:90;pointer-events:none;position:absolute;left:512px;top:830px;width:{D.get('wm_w',760)}px;transform:translate(-50%,-50%);opacity:{D.get('wm_op',0.11)};mix-blend-mode:multiply}}
{'.nopr .price,.nopr .dot{display:none} .nopr .leg{top:1196px} .nopr .sep2{top:1322px} .nopr .aviso{top:1334px} .nopr ul.av{top:1368px}' if D.get('sin_precio') else ''}
</style></head><body{' class="nopr"' if D.get('sin_precio') else ''}>
<svg class="frame" width="1024" height="1536" viewBox="0 0 1024 1536"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="18" y1="18" x2="1006" y2="1518"><stop offset="0" stop-color="#F6B3BA"/><stop offset=".38" stop-color="#F3BDC2"/><stop offset=".7" stop-color="#C2D7D6"/><stop offset="1" stop-color="#8CCBC8"/></linearGradient></defs>
<path d="M46 18 H978 A28 28 0 0 0 1006 46 V1490 A28 28 0 0 0 978 1518 H46 A28 28 0 0 0 18 1490 V46 A28 28 0 0 0 46 18 Z" fill="none" stroke="url(#g)" stroke-width="4"/></svg>
{('<img class="wm" src="'+D['marca_agua']+'">') if D.get('marca_agua') else ''}<img class="logo" src="assets/logo.png">
<h1>{D.get('titulo','MENÚ DEL DÍA')}</h1>
<svg class="sep" viewBox="0 0 666 10"><line x1="0" y1="5" x2="308" y2="5" stroke="#F2A9B2" stroke-width="2"/><line x1="350" y1="5" x2="666" y2="5" stroke="#8CCBC6" stroke-width="2"/><circle cx="329" cy="5" r="6" fill="#F6A1AB"/></svg>
<div class="main">
<div class="sec"><div class="pill p" style="font-size:{ps(D.get('s1','PRIMEROS'))}px">{D.get('s1','PRIMEROS')}</div><ul style="--ih:{D['ih']}px;margin-top:{D['m']}px">{li(D['primeros'],'p')}</ul></div>
<div class="sec"><div class="pill t fl" style="--lw:172px;--lc:#8CCBC6;font-size:{ps(D.get('s2','SEGUNDOS'))}px">{D.get('s2','SEGUNDOS')}</div><ul style="--ih:{D['ih']}px;margin-top:{D['m']}px">{li(D['segundos'],'t')}</ul></div>
<div class="sec"><div class="pill p fl" style="--lw:170px;--lc:#F2A9B2;font-size:{ps(D.get('s3','POSTRES'))}px">{D.get('s3','POSTRES')}</div><ul style="--ih:{D['ih']}px;margin-top:{D['m']}px">{li(D['postres'],'p')}</ul></div>
</div>
{leg()}
<div class="dot" style="left:236px;top:1294px;background:#F6A1AB"></div><div class="dot" style="left:768px;top:1294px;background:#F6A1AB"></div>
<div class="price"><svg width="507" height="122" viewBox="0 0 507 122"><path d="M16 2 H491 A14 14 0 0 0 505 16 V106 A14 14 0 0 0 491 120 H16 A14 14 0 0 0 2 106 V16 A14 14 0 0 0 16 2 Z" fill="none" stroke="#3E9C95" stroke-width="2"/><path d="M24 9 H483 A11 11 0 0 0 494 20 V102 A11 11 0 0 0 483 113 H24 A11 11 0 0 0 13 102 V20 A11 11 0 0 0 24 9 Z" fill="none" stroke="#8CCBC6" stroke-width="1.5"/></svg><b>{D['precio']}</b><em>{D['incluye']}</em></div>
<svg class="sep2" viewBox="0 0 640 12"><line x1="0" y1="6" x2="312" y2="6" stroke="#8CCBC6" stroke-width="2"/><line x1="328" y1="6" x2="640" y2="6" stroke="#8CCBC6" stroke-width="2"/><circle cx="320" cy="6" r="6" fill="#8CCBC6"/></svg>
<div class="aviso">AVISO IMPORTANTE</div>
<ul class="av">{li(D['aviso'],'t')}</ul>
</body></html>"""
open('menu_render.html','w',encoding='utf-8').write(html)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(); ctx=await b.new_context(viewport={'width':1024,'height':1536},device_scale_factor=2)
        p=await ctx.new_page(); await p.goto('file://'+os.path.abspath('menu_render.html')); await p.wait_for_timeout(500)
        await p.evaluate('document.fonts.ready')
        await p.evaluate("document.querySelectorAll('.pill.fl').forEach(e=>{const w=e.offsetWidth;e.style.setProperty('--lw',Math.max(40,Math.min(172,(1024-w)/2-70))+'px')})")
        await p.screenshot(path='menu_out.png')
        await p.pdf(path='menu_out.pdf',width='1024px',height='1536px',print_background=True,page_ranges='1')
        await b.close()
asyncio.run(main())
from PIL import Image
im=Image.open('menu_out.png').convert('RGB'); im.save('menu_out.jpg',quality=93,dpi=(192,192)); print(im.size)
