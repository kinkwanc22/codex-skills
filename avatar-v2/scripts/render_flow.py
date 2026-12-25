import sys,os,json,subprocess as sp
from pathlib import Path
sys.path.insert(0,'/Users/kin/Documents/Codex/2026-09-11/new-chat/packaging_modes/motion1/flow2')
import engine
d=Path('.').resolve()
src=d
os.chdir(engine.CORE);sys.path[:0]=[str(engine.CORE),str(engine.CORE/'lib')]
import brush as b,no_popup_icons as i,numpy as np
s=b.s
p=src/'分镜.json'
edit=json.loads((d/'edit.json').read_text())
N=edit['total_frames']
assert isinstance(N,int) and N>0
plan=json.load(open(p))
continuous=plan.get('continuous',True)
if continuous:
 # A render interval is only an encoding window. All motion uses global time.
 assert plan['camera'][0][0]==0 and plan['camera'][-1][0]>=N/60
 assert plan['pullback']>N/60 and not plan['icons']
 assert all(a[2]<b[2] for a,b in zip(plan['camera'],plan['camera'][1:]))
 assert all(op[0] in ('write','link') for op in plan['main'])
 assert abs(plan['main'][0][1])<1e-6 and abs(plan['main'][-1][2]-N/60)<1e-6
 left,right=(0,N) if sys.argv[1]=='test' else map(int,sys.argv[1:])
 start_track=max(0,left-32);end_track=min(N,right+32)
plan['art_rect']=[0,0,900,580]
words=edit['words']
notes=edit['notes']
import functools
q=b.q;m=b.m;st=q.st
sizes={}
for batch,labels in [([x for x in plan['main'] if x[0]=='write'],words),([x[2] for x in plan['annotations']],notes)]:
 assert len(batch)==len(labels)
 for op,label in zip(batch,labels):
  sizes[label,op[6]]=len(op[5])*.91*op[6];op[5]=label
plan['title']=edit.get('title','Flow')
if sys.argv[1]=='test':json.dump(plan,open(d/'plan.json','w'))
font=s.Font(st.xing,100)
assert all(font.textToGlyphs(''.join(words+notes)))
@functools.lru_cache(None)
def letters(txt,z):
 w=np.array(font.getWidths(font.textToGlyphs(txt)))+3
 scale=min(z*.013,sizes[txt,z]/sum(w))
 h=min(z*.013,scale*1.65)
 scale*=min(1.16,1.08*sizes[txt,z]/(sum(w)*scale))
 h*=1.17
 l=-sum(w)*scale*.5
 result=[]
 for ch,a in zip(txt,w):
  _,bb=st.glyph(ch)
  result.append((ch,l+bb.left()*scale,(bb.top()+33)*h,bb.width()*scale,bb.height()*h))
  l+=a*scale
 return result
m.layout=lambda x,y,txt,z:letters(txt,z)
def tone(t,end):
 return 1-.25*q.sm((t-end-.65)/3.8)*(1-q.sm((t-plan['pullback'])/2.2))
basepen=m.pen
def thick(col,a=1,l=0):
 return basepen(col,a,l*1.58 if l else l)
script=m.script
def bold(*args):
 m.pen=thick
 try:script(*args)
 finally:m.pen=basepen
m.script=bold
for mod in (b,i):
 code=Path(mod.__file__).read_text().replace('Surface(1280,720)','Surface(900,580)').replace('translate(640,355)','translate(450,324)').replace('640+(tx-x)*z,355+(ty-y)*z','450+(tx-x)*z,342+(ty-y)*z').replace('z=.592+.74*(z-.592)','z=(.592+.74*(z-.592))*(.593-.065*qscale(t))')
 mod.tone=tone
 code=code.replace('t+np.linspace(-.95,.95,71)','t+np.linspace(-1.18,1.06,71)*(1-.16*qscale(t))')
 code=code.replace('for i,(a,b,k,data) in enumerate(ev):','for i,(a,b,k,data) in enumerate(ev):\n  m.fade=1')
 code=code.replace('Alphaf=h))','Alphaf=h*tone(t,end)))').replace('Alphaf=.93*sm(u/.66)','Alphaf=.93*sm(u/.66)*tone(t,a+.66)')
 code=code.replace('h*(.57+.3*q.sm((t-pullback)/1.4))','h*(.73+.26*q.sm((t-pullback)/1.4))*tone(t,b)')
 code=code.replace('  old=q.tip','  m.fade=tone(t,b)\n  old=q.tip').replace(' for effect in effects:', ' m.fade=1\n for effect in effects:').replace('m.fade=h;m.fxs','m.fade=h*tone(t,end);m.fxs')
 mod.qscale=lambda t:q.sm((t-plan['pullback'])/2.65)
 code=code.replace("  old=q.tip","  old=q.tip")
 if continuous:
  if mod is b:
   mod.track0=start_track;mod.track1=end_track
   code=code.replace('range(round(end*60))','range(track0,track1)').replace('track[round(t*60)]','track[round(t*60)-track0]')
   code=code.replace(' for i,(a,b,k,d) in enumerate(ev[:limit]):', ' for i in [max(0,min(limit-1,int(np.searchsorted(clock,t,side="right"))-1))]:\n  a,b,k,d=ev[i]')
   code=code.replace('  raw=np.array([positions','  global clock\n  clock=np.array([row[0] for row in ev[:limit]])\n  raw=np.array([positions')
   code=code.replace(' for i,(a,b,k,data) in enumerate(ev):',' for i in visible(t):\n  a,b,k,data=ev[i]')
   code=code.replace('450+(tx-x)*z,342+(ty-y)*z','450+(tx-x)*z,324+(ty-y)*z')
  else:
   code=code.replace(' for kind,*args in events:', ' for kind,*args in active_art(t):')
   code=code.replace('return np.asarray(aux.makeImageSnapshot()).tobytes()','return None')
 exec(compile(code,mod.__file__,'exec'),mod.__dict__)
scene=b.Scene(plan,900,580,0,N/60)
def calendar(u):
 i.stroke([(-46,-37),(46,-37),(46,38),(-46,38),(-46,-37),(-46,-17),(46,-17)])
 for x in (-25,25):i.stroke([(x,-47),(x,-28)])
 for x in (-23,0,23):
  for y in (0,20):i.dot(x,y,4,i.R if y==20 and x==0 else i.W)
def gift(u):
 i.stroke([(-40,-10),(-40,36),(40,36),(40,-10),(-40,-10),(-46,-10),(-46,-23),(46,-23),(46,-10),(40,-10)])
 i.stroke([(0,36),(0,-23),(-44,-28,-24,-64,0,-23),(30,-62,43,-27,0,-23)],i.R,5)
def sweat(u):
 i.ring(0,0,42);i.dot(-15,-8,3);i.dot(15,-8,3);i.stroke([(-14,17),(0,8,14,17)])
 i.stroke([(35,-48),(14,-19,48,-14,35,-48)],i.R,4)
i.icons.update(calendar=calendar,gift=gift,sweat=sweat)
from scene_icons import install
install(i)
i.setup(p,src/'图案.json')
if continuous:
 from itertools import chain
 # Restrict drawing to objects whose world-space bounds can reach this view.
 # The row index is shared across chunks, including pre-existing annotations.
 def buckets(rows):
  out={}
  for idx,op in enumerate(rows):
   if op[0]=='link':
    ys=[point[1] for point in op[3]]
   else:ys=[op[4]]
   for k in range(int(min(ys)//512),int(max(ys)//512)+1):
    out.setdefault(k,[]).append(idx)
  return out
 objects=buckets(b.ops)
 art_rows={}
 for item in i.events:art_rows.setdefault(int(item[3]//512),[]).append(item)
 @functools.lru_cache(64)
 def region(k):
  ids=range(k-2,k+3)
  return sorted(set(chain.from_iterable(objects.get(j,[]) for j in ids))),sorted(chain.from_iterable(art_rows.get(j,[]) for j in ids),key=lambda x:x[1])
 @functools.lru_cache(4)
 def view(t):
  x,y,z=b.cam(t)
  return region(int(y//512))
 b.visible=lambda t:view(t)[0]
 i.active_art=lambda t:(event for event in view(t)[1] if event[1]<=t)
masks=[s.Paint(Shader=s.GradientShader.MakeLinear([(0,0),dest],[0x00ffffff,0xffffffff,0xffffffff,0x00ffffff],[0,.035,.965,1]),BlendMode=s.BlendMode.kDstIn) for dest in [(900,0),(0,580)]]
def render(n):
 c=scene.canvas.getCanvas();c.clear(0)
 c.drawImage(b.draw(n/60),0,0,s.SamplingOptions(),s.Paint(ImageFilter=b.edge))
 i.draw(n);c.drawImage(i.aux.makeImageSnapshot(),0,0)
 for mask in masks:c.drawPaint(mask)
 return scene.canvas.makeImageSnapshot()

if sys.argv[1]=='test':
 sheet=s.Surface(1200,580);canvas=sheet.getCanvas();canvas.clear(0xff222222);canvas.scale(1/3,1/3)
 for j,n in enumerate(np.linspace(0,N-1,12,dtype=int)):canvas.drawImage(render(n),900*(j%4),580*(j//4))
 sheet.makeImageSnapshot().save(str(d/'proof.jpg'),s.kJPEG,94)
else:
 start,end=map(int,sys.argv[1:])
 assert 0<=start<end<=N
 # Keep the tested premultiplied alpha, publish only a completed file.
 target=d/(str(start)+'.mov')
 tmp=d/(str(start)+'.partial.mov')
 if target.exists():raise FileExistsError(target)
 with sp.Popen(['ffmpeg','-v','error','-nostdin','-n','-f','rawvideo','-pix_fmt','rgba','-s','900x580','-framerate','60','-i','-','-an','-vf','format=bgra','-c:v','hevc_videotoolbox','-q:v','50','-alpha_quality','0.55','-tag:v','hvc1','-pix_fmt','bgra',str(tmp)],stdin=sp.PIPE) as proc:
  for n in range(start,end):proc.stdin.write(render(n).toarray(colorType=s.kRGBA_8888_ColorType,alphaType=s.kPremul_AlphaType).tobytes())
 if proc.returncode:raise RuntimeError('HEVC alpha encode failed')
 sp.run(['swift',str(Path(__file__).resolve().with_name('verify_alpha.swift')),str(tmp),str(end-start)],check=True)
 os.link(tmp,target)
 tmp.unlink()
