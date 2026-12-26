# Draws five of the line icons: python3 make.py. One train for all, centred. Ipoh is icons/ipoh.svg, drawn by hand
import os
W='#fff';Y='#ffc928';H0=os.path.dirname(os.path.abspath(__file__))
def svg(bg,b): return f'<svg width="100" height="100" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><clipPath id="c"><rect width="100" height="100" rx="18"/></clipPath><g clip-path="url(#c)"><rect width="100" height="100" fill="{bg}"/>{b}</g></svg>'
def train(dk,lamp=Y,y=44,k=1.04): return f'<g transform="translate(50 {y}) scale({k})"><path d="M-12 -4H12Q21 -3 23 9L25 32Q25 43 14 43H-14Q-25 43 -25 32L-23 9Q-21 -3 -12 -4Z" fill="{W}"/><path d="M-10 3H10Q15 3 16.500 11L18.500 23Q0 28 -18.500 23L-16.500 11Q-15 3 -10 3Z" fill="{dk}"/><circle cx="-15" cy="33" r="3.300" fill="{lamp}"/><circle cx="15" cy="33" r="3.300" fill="{lamp}"/><path d="M-7 34H7" stroke="{dk}" stroke-width="2.800" stroke-linecap="round"/></g>'
halo=lambda c,y=43,k=1.04:f'<g transform="translate(50 {y}) scale({k})"><path d="M-12 -9H12Q25 -8 28 9L30 32V50H-30V32L-28 9Q-25 -8 -12 -9Z" fill="{c}"/></g>'
base=f'<path d="M8 92H92" stroke="{W}" stroke-width="4.200" stroke-linecap="round"/>'
wave=lambda y:f'<path d="M-4 {y}q9 -8 18 0t18 0t18 0t18 0t18 0t18 0" fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round"/>'
v={}
B='#0a6c93';D='#07415b'
v['selat']=svg(B,f'<circle cx="50" cy="34" r="23" fill="{Y}"/><rect y="40" width="100" height="60" fill="{B}"/>'+wave(48)+wave(60)+wave(72)+halo(B)+train(D)+base)
G='#0d6b46';K='#07402a'
def kbk(right): return svg(G,f'<path d="M0 84V58L9 46L15 49L22 31L27 37L32 20L38 29L43 13L49 25L54 19L60 36V84Z" fill="{W}"/><path d="M0 84V72Q12 60 24 68V84Z" fill="{K}"/>'+right+halo(G)+train(K)+base)
# Mount Kinabalu for Sabah, a longhouse on stilts for Sarawak
v['kbk']=kbk(f'<path d="M58 45L67 28H91L99 45Z" fill="{Y}"/><path d="M71 34V45M79 34V45M87 34V45" stroke="{K}" stroke-width="1.800"/><rect x="62" y="47" width="33" height="14" fill="{W}"/><path d="M83 50.500V61M90 50.500V61" stroke="{K}" stroke-width="3.600"/><path d="M83 61V84M92 61V84" stroke="{W}" stroke-width="3.600"/>')
R='#b5433a';DR='#7f2720'
house=lambda x:f'<path d="M{x} 41L{x+4} 31H{x+20}L{x+24} 41Z" fill="{W}"/><rect x="{x+1}" y="43" width="22" height="41" fill="{W}"/>'+''.join(f'<rect x="{x+a}" y="48" width="5" height="11" fill="{DR}"/>' for a in(4.5,14))
v['melaka']=svg(R,house(5)+house(71)+f'<rect x="35" y="8" width="30" height="50" fill="{R}"/><path d="M36 17L50 6L64 17Z" fill="{W}"/><rect x="39" y="19" width="22" height="30" fill="{W}"/><circle cx="50" cy="27.500" r="6" fill="{DR}"/><path d="M50 24V28H53" stroke="{W}" stroke-width="1.700" fill="none"/>'+halo(R)+train(DR)+base)
P='#5b2482';L='#a8d03f'
v['elmina']=svg(P,f'<g fill="{L}"><circle cx="17" cy="42" r="14"/><circle cx="32" cy="25" r="16"/><circle cx="52" cy="20" r="16"/><circle cx="71" cy="27" r="15"/><circle cx="84" cy="43" r="13"/><rect x="17" y="30" width="66" height="26"/></g><path d="M14.500 50V84M85.500 50V84" stroke="{L}" stroke-width="6.500"/><path d="M50 34V19M39 34L30 24M61 34L70 24" stroke="{P}" stroke-width="3" stroke-linecap="round"/>'+halo(P)+train(P)+base)
M='#d42b67';T='#10434c'
v['putrajaya']=svg(M,f'<g stroke="#ffd3e2" fill="none"><path d="M15 12V88M85 12V88" stroke-width="7" stroke-linecap="round"/><path d="M15 15Q50 46 85 15M15 15L-4 40M85 15L104 40" stroke-width="3.600"/></g>'+halo(M,37)+train(T,'#8dc63f',37)+f'<path d="M42 75Q42 70 50 70T58 75V95H42Z" fill="{T}"/><path d="M8 92H38M62 92H92" stroke="{W}" stroke-width="4.200" stroke-linecap="round"/>')
for k,x in v.items(): open(f'{H0}/{k}.svg','w').write(x)
