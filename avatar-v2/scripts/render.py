from pathlib import Path
import json,math,bisect,subprocess,sys
import skia as s,numpy as np
from PIL import Image
WHITE=0xfffffaf1; RED=0xffef302f
# These drawings are connected to a single stroke. There is no pen lift,
# caption reset, symbol carousel, or progress rail.
D={
'phone':'M -48 25 C -40 26 -28 24 -27 14 L -27 -48 Q -27 -58 -17 -58 L 17 -58 Q 27 -58 27 -48 L 27 35 Q 27 45 17 45 L -17 45 Q -27 45 -27 35 L -27 14 L -16 14 L -8 0 L 0 27 L 9 6 L 20 14 L 27 14 Q 39 16 50 25',
'heart':'M -50 25 C -32 25 -8 42 0 42 C -13 28 -58 -5 -35 -29 C -17 -47 -1 -29 0 -18 C 22 -56 64 -19 36 10 Q 17 29 0 42 C 18 40 38 25 50 25',
'gift':'M -50 25 L -34 25 L -34 -16 L 34 -16 L 34 34 L -34 34 L 0 34 L 0 -16 C -32 -50 -30 -49 0 -16 C 30 -49 32 -50 0 -16 L 34 -16 L 34 25 L 50 25',
'cash':'M -50 25 L -52 -24 Q 0 -29 52 -24 L 52 31 Q 0 25 -50 25 L -39 25 L -39 -12 Q 0 -7 39 -12 L 39 14 L 18 14 C -18 42 -35 -20 0 -22 C 36 -23 33 27 0 26 C -18 25 -18 -3 0 -5 C 24 -6 18 15 2 14 L 52 25',
'book':'M -52 25 L -52 -38 Q -25 -48 0 -25 L 0 38 Q -26 20 -52 25 L 0 38 Q 26 20 52 25 L 52 -38 Q 25 -48 0 -25 L 0 38 L 52 25',
'eye':'M -55 25 Q -22 18 0 -25 Q 25 -29 55 0 Q 0 55 -55 0 Q 0 -52 55 0 Q 27 13 18 0 C 18 -24 -18 -24 -18 0 C -18 24 18 24 18 0 Q 30 23 55 25',
'no':'M -50 25 C -36 25 -37 24 -38 0 C -38 -51 38 -51 38 0 C 38 51 -38 51 -38 0 L -27 27 L 27 -27 L 0 0 L 38 25 L 50 25',
'clock':'M -50 25 C -37 25 -43 17 -43 0 C -43 -57 43 -57 43 0 C 43 57 -43 57 -43 0 L 0 0 L 0 -28 L 0 0 L 24 16 Q 35 27 50 25',
'rose':'M -50 25 Q -20 24 0 45 Q 12 15 0 0 C -55 -10 -33 -65 0 -32 C 29 -70 60 -8 0 0 Q -24 -18 8 -27 L 0 -12 L 0 0 Q 13 25 34 11 Q 32 35 5 31 Q 17 27 50 25',
'face':'M -55 25 Q -40 20 -38 0 C -61 -68 29 -75 28 -27 L 42 -10 L 30 -6 Q 35 18 10 12 L -7 4 Q -4 35 50 25',
'cup':'M -50 25 L -32 25 L -32 -43 L 32 -43 L 32 27 Q 0 54 -32 27 L -32 -30 L -52 -30 Q -57 6 -32 6 L -32 27 Q 0 54 32 27 Q 42 24 50 25',
'shield':'M -50 25 Q -10 55 0 60 Q 38 39 42 -8 L 44 -39 L 0 -55 L -44 -39 L -42 -8 Q -38 39 0 60 L 0 15 L -18 -5 L -3 10 L 22 -20 L -3 10 Q 22 26 50 25',
'gear':'M -50 25 L -41 13 L -51 2 L -40 -13 L -40 -29 L -23 -31 L -13 -47 L 3 -39 L 19 -46 L 29 -31 L 44 -27 L 43 -9 L 54 3 L 42 18 L 41 35 L 24 36 L 14 51 L -2 43 L -19 49 L -28 34 L -41 30 L -50 25 L 0 0 C 0 -25 35 -25 35 0 C 35 25 0 25 0 0 Q 25 25 50 25',
'fish':'M -55 25 L -60 -18 L -38 0 Q 0 -50 43 0 Q 0 50 -38 0 L -60 23 L -55 25 Q 0 55 50 25',
'think':'M -50 25 L -35 25 L -35 8 L -48 7 L -37 -9 C -51 -61 49 -68 44 -15 Q 42 6 26 19 L 31 42 L -15 42 L -15 25 L -15 -5 L -3 7 L 21 -20 L -3 7 Q 15 29 50 25',
'stairs':'M -55 25 L -34 25 L -34 4 L -12 4 L -12 -17 L 10 -17 L 10 -38 L 34 -38 L 34 -58 L 51 -58 L 51 -42 Q 28 11 50 25',
'chain':'M -55 25 L -35 10 C -64 -17 -31 -50 -9 -28 L 9 -11 C 31 11 1 43 -20 23 L -35 10 L -20 23 Q -4 36 9 21 L 30 0 C 58 -25 25 -57 6 -36 L -10 -20 C -32 3 1 36 19 13 L 30 0 Q 38 25 55 25',
'key':'M -55 25 Q -65 -12 -37 -23 C -3 -38 18 13 -16 22 C -48 37 -67 -10 -37 -23 C -10 -35 9 -5 -5 11 L 50 11 L 50 27 L 38 27 L 38 16 L 50 25',
'compare':'M -55 25 L -48 25 L -48 -12 L -28 -12 L -28 25 L -12 25 L -12 -31 L 8 -31 L 8 25 L 25 25 L 25 -55 L 45 -55 L 45 25 L 55 25',
'arrow':'M -55 25 Q -24 24 -6 3 L 42 -41 L 16 -41 L 42 -41 L 42 -16 L 42 -41 Q 35 3 55 25',
'balance':'M -55 25 L -44 -18 L -22 25 Q -44 44 -66 25 L -44 -18 L 0 -18 L 0 -45 L 0 43 L -27 43 L 27 43 L 0 43 L 0 -18 L 44 -18 L 66 25 Q 44 44 22 25 L 44 -18 L 55 25',
'bulb':'M -55 25 Q -22 26 -15 25 L -15 14 C -63 -53 61 -59 30 2 L 15 19 L 15 35 L -15 35 L -15 44 L 15 44 L 0 54 L 0 7 L -12 -8 L 0 7 L 12 -8 L 0 7 Q 21 27 55 25',
'signal':'M -55 25 L -36 25 L -19 -12 L -4 50 L 11 -25 L 25 25 L 55 25',
'wave':'M -55 25 C -37 -47 -20 70 0 0 C 15 -58 32 70 55 25',
}

def parse(d):
 p=s.Path();it=iter(d.split())
 for op in it:
  fn,n={'M':(p.moveTo,2),'L':(p.lineTo,2),'C':(p.cubicTo,6),'Q':(p.quadTo,4)}[op]
  fn(*[float(next(it)) for _ in range(n)])
 return p
import argparse,shutil
cli=argparse.ArgumentParser()
cli.add_argument('groups',type=Path)
cli.add_argument('output',type=Path)
cli.add_argument('--check',action='store_true')
args=cli.parse_args()
P=args.output
P.mkdir(parents=True,exist_ok=True)
cues=json.loads(args.groups.read_text())
if not cues or cues[0]['start']!=0:raise ValueError('Start at body time 0')
for i,q in enumerate(cues):
 if q['symbol'] not in D or q['end']-q['start']<=.3 or (i and abs(cues[i-1]['end']-q['start'])>1e-6):raise ValueError(f'Regroup cue {i}')
duration=cues[-1]['end']
FPS=30;N=math.ceil(duration*FPS);W=860;H=430;SPEED=260.
# Additional subjects and diagram forms are authored as lines, not imported stickers.
EX={
'conversation':'M -75 35 Q -72 5 -55 5 C -78 -34 -21 -38 -35 4 Q -16 8 -13 35 L -5 35 L -5 -47 L 66 -47 L 66 -10 L 23 -10 L 10 4 L 10 -10 L -5 -10 L -5 -33 L 49 -33 L 7 -33 L 7 -23 L 39 -23 L 66 -10 L 75 35',
'messages':'M -70 35 L -70 -45 L 18 -45 L 18 -6 L -40 -6 L -52 8 L -52 -6 L -70 -6 L -70 -28 L 3 -28 L -22 -28 L -22 3 L 70 3 L 70 43 L 44 43 L 54 55 L 28 43 L -22 43 L -22 22 L 54 22 L 70 35',
'calendar':'M -65 35 L -65 -40 L 62 -40 L 62 48 L -65 48 L -65 -18 L 62 -18 L 35 -18 L 35 -52 L 35 -18 L -35 -18 L -35 -52 L -35 -18 L -50 -18 L -50 0 L -28 0 L -28 15 L -50 15 L -50 30 L -28 30 L -28 0 L -6 0 L -6 30 L 16 30 L 16 0 L 38 0 L 38 30 L 62 35',
'wallet':'M -65 35 L -65 -37 L 53 -37 L 53 -14 L 70 -14 L 70 23 L 26 23 L 26 -14 L 53 -14 L 53 42 L -65 42 L -65 -23 L 53 -23 L 53 5 L 41 5 L 41 9 L 70 35',
'person':'M -70 40 Q -55 8 -20 8 C -63 -53 31 -66 16 -7 Q 12 4 -20 8 Q 13 12 30 40 L 55 40 L 55 -10 L 69 -10 L 69 40 L 78 40',
'couple':'M -78 35 Q -68 3 -50 5 C -85 -39 -22 -50 -24 -14 Q -25 3 -50 5 Q -22 10 -17 35 L -3 35 L -3 14 Q 8 5 22 14 L 22 35 Q 31 7 53 5 C 15 -42 86 -49 79 -12 Q 77 8 53 5 Q 81 12 88 35',
'checklist':'M -65 35 L -65 -51 L 59 -51 L 59 46 L -65 46 L -65 -27 L -46 -10 L -27 -32 L -46 -10 L -12 -10 L 38 -10 L -12 -10 L -46 15 L -31 28 L -9 1 L -31 28 L 38 28 L 65 35',
'boundary':'M -75 35 L -75 -35 L -42 -35 L -42 35 L -10 35 L -10 -35 L 23 -35 L 23 35 L 55 35 L 55 -35 L 88 -35 L 88 35 L 23 35 L 23 0 L 0 0 L 10 -10 L 0 0 L 10 10 L 75 35',
'route':'M -75 35 C -35 45 -58 -42 -14 -40 C 38 -39 1 40 37 40 Q 64 41 69 12 L 69 -50 L 98 -39 L 69 -28 L 69 12 L 59 4 L 69 12 L 78 5',
'robot':'M -65 35 L -65 -29 L -42 -29 L -42 -50 L -15 -50 L -15 -60 L -15 -50 L 40 -50 L 40 -29 L 61 -29 L 61 35 L -65 35 L -65 -8 L -42 -8 L -42 9 L -20 9 L -20 -8 L -42 -8 L -20 -8 L 20 -8 L 20 9 L 42 9 L 42 -8 L 20 -8 L 20 9 L 20 24 L -20 24 L -20 9 L 65 35',
'meter':'M -75 35 L -65 35 C -67 -65 67 -65 65 35 L 75 35 L 50 35 C 48 -30 -48 -30 -50 35 L 0 35 L 34 -16 L 0 35 L -18 35 L -18 47 L 18 47 L 18 35 L 75 35',
'bridge':'M -75 35 L -60 35 L -60 -30 L -51 -30 L -51 35 L -5 35 L -5 -30 L 4 -30 L 4 35 L 50 35 L 50 -30 L 59 -30 L 59 35 L 75 35 L -75 35 L -60 21 Q -27 -35 -5 21 Q 25 -35 50 21 L 75 35',
'bubbles':'M -70 35 L -70 -45 L 61 -45 L 61 17 L 0 17 L -20 39 L -20 17 L -70 17 L -70 -28 L -20 -28 L -20 -10 L -4 -10 L -4 -28 L 14 -28 L 14 -10 L 34 -10 L 34 -28 L 61 -28 L 75 35',
'heartchart':'M -75 35 L -75 -47 L -75 20 L -50 20 L -35 -15 L -15 45 L 4 -30 L 21 20 L 75 20 L 45 20 C 23 5 38 -26 55 -13 C 72 -39 98 -7 66 12 L 55 22 L 75 35',
'pondscene':'M -75 35 Q -65 -22 -30 -22 Q 15 -23 24 11 Q -12 45 -48 10 L -66 -6 L -66 27 L -48 10 Q -13 -23 24 11 L 34 11 L 34 46 L -75 46 Q -40 73 70 46 L 70 4 L 75 35',
'lightpath':'M -75 35 L -45 35 L -45 11 C -80 -55 29 -57 -4 8 L -12 22 L -12 36 L -45 36 L -45 44 L -12 44 L -28 52 L -28 4 L -39 -9 L -28 4 L -16 -9 L -28 4 L -28 35 L 18 35 L 18 10 L 42 10 L 42 -15 L 69 -15 L 69 -40 L 85 -40 L 75 35'
}
EX.update({
'giftopen':'M -75 35 L -45 35 L -45 -7 L 45 -7 L 45 44 L -45 44 L 0 44 L 0 -7 L -50 -30 L -40 -51 L 53 -18 L 45 -7 L 0 -7 C -39 -58 -24 -66 0 -25 C 43 -66 60 -45 0 -25 L 0 -7 L 45 -7 L 75 35',
'gifthand':'M -75 35 L -45 13 L -10 13 L 8 26 L 42 13 Q 76 9 48 30 L 12 48 L -20 48 L -55 63 L -75 35 L -45 13 L -45 -37 L 22 -37 L 22 13 L -45 13 L -12 13 L -12 -37 C -42 -71 -21 -74 -12 -37 C 20 -73 42 -57 -12 -37 L 22 -37 L 75 35',
'glasses':'M -75 35 L -60 0 L -58 -20 L -13 -20 L -13 12 L -58 12 L -58 -20 L -13 -20 Q 0 -32 13 -20 L 58 -20 L 58 12 L 13 12 L 13 -20 L 58 -20 L 75 35',
'cupsteam':'M -75 35 L -39 35 L -39 -25 L 32 -25 L 32 35 L -39 35 L 32 35 L 32 -16 L 53 -16 Q 68 18 32 18 L 32 35 L -39 35 L -39 44 L 47 44 L 47 35 L 0 35 L 0 -25 C -22 -43 21 -44 0 -65 L 0 -25 L 75 35',
'fishschool':'M -75 35 L -65 3 L -45 15 Q -15 -17 20 15 Q -15 47 -45 15 L -65 33 L -65 3 L -45 15 L 0 15 L 20 -18 Q 48 -46 78 -18 Q 48 10 20 -18 L 3 -32 L 3 -3 L 20 -18 L 75 35'
})
newmap={'face':['person','couple','conversation'],'phone':['messages','conversation','bubbles'],
'heart':['heartchart','couple','meter'],'gift':['giftopen','gifthand','heartchart'],
'cash':['wallet','meter','checklist'],'book':['checklist','calendar','robot'],
'eye':['glasses','conversation','bubbles'],'no':['boundary','checklist','route'],
'clock':['calendar','messages','route'],'think':['lightpath','bubbles','robot'],
'shield':['boundary','checklist','bridge'],'gear':['robot','route','bridge'],
'fish':['pondscene','fishschool'],'stairs':['route','bridge','lightpath'],
'chain':['boundary','bridge','couple'],'key':['route','checklist','boundary'],
'compare':['meter','checklist','route'],'arrow':['route','lightpath'],'balance':['meter','bridge'],
'bulb':['lightpath','bubbles'],'signal':['heartchart','messages'],'wave':['heartchart','messages'],
'cup':['cupsteam','conversation'],'rose':['couple','person','heartchart']}

def joined(paths):
 p=s.Path()
 for path in paths:
  if p.isEmpty():p=s.Path(path)
  else:p.addPath(path,s.Path.kExtend_AddPathMode)
 return p
def level(path):
 p=s.Path(path);m=s.PathMeasure(p,False);a=m.getPosTan(0)[0];b=m.getPosTan(m.getLength())[0]
 if abs(a.y()-b.y())>.05:
  tail=s.Path();tail.moveTo(b.x(),b.y());tail.cubicTo(b.x()+8,b.y(),b.x()+10,a.y(),b.x()+18,a.y());p.addPath(tail,s.Path.kExtend_AddPathMode)
 return p
occ={};parts=[];last=(0.,195.);forms=[];used_names=[]
for i,q in enumerate(cues):
 kind=q['symbol'];seen=occ.get(kind,0);occ[kind]=seen+1
 names=[kind]+newmap.get(kind,['route'])
 # Alternate semantic forms, and use a compact pair diagram for longer phrases.
 name=names[seen%len(names)]
 candidate=parse(EX.get(name,D.get(name)))
 label=name
 budget=(q['end']-q['start'])*SPEED;target=budget-54
 options=[(candidate,label)]
 extras=newmap.get(kind,['route'])
 for mode in range(2):
  a=s.Path(candidate);a.transform(s.Matrix.Scale(.70,.70));a.transform(s.Matrix.Translate(-52,-12))
  b=parse(EX[extras[mode%len(extras)]]);b.transform(s.Matrix.Scale(.56,.56));b.transform(s.Matrix.Translate(58,18))
  options.append((joined([a,b]),label+'+diagram'+str(mode)))
 if seen%3==2:options.append((parse(D[kind]),kind+'-outline'))
 options=[(level(path),name) for path,name in options]
 chosen=min(options,key=lambda pair:abs((budget-22)/s.PathMeasure(pair[0],False).getLength()-1.05))
 motif,label=chosen;scale=target/s.PathMeasure(motif,False).getLength();motif.transform(s.Matrix.Scale(scale,scale))
 # Transform flattening changes measured length slightly; correct with measured feedback.
 for z in range(3):
  m=s.PathMeasure(motif,False);motif.transform(s.Matrix.Scale(target/m.getLength(),target/m.getLength()))
 m=s.PathMeasure(motif,False);a=m.getPosTan(0)[0];tx=last[0]-a.x();ty=last[1]-a.y();motif.transform(s.Matrix.Translate(tx,ty));m=s.PathMeasure(motif,False);end=m.getPosTan(m.getLength())[0]
 lo=0.;hi=58.
 for _ in range(28):
  dx=(lo+hi)/2;tail=s.Path();tail.moveTo(end.x(),end.y());tail.cubicTo(end.x()+dx*.33,end.y()-3,end.x()+dx*.67,end.y()+3,end.x()+dx,end.y())
  if s.PathMeasure(tail,False).getLength()<54:lo=dx
  else:hi=dx
 path=joined([motif,tail]);m=s.PathMeasure(path,False)
 parts.append(dict(path=path,m=m,L=m.getLength(),start=q['start'],end=q['end'],symbol=kind,form=label,x=tx,y=ty,scale=scale,done=q['start']+target/SPEED))
 e=m.getPosTan(m.getLength())[0];last=(e.x(),e.y());used_names.append(label)
starts=[p['start'] for p in parts];ENDS=np.r_[0,np.cumsum([p['L'] for p in parts])]
# Exactly one linear arc-length clock across the entire film: no subtitle-driven speed changes.
ARC=np.arange(N+1)/FPS*SPEED
# Correct sub-pixel path tessellation length so the final point lands at the body end.
actual_speed=ENDS[-1]/duration;ARC=np.arange(N+1)/FPS*actual_speed

def state(n):
 d=min(ENDS[-1]-.001,ARC[n]);i=min(len(parts)-1,max(0,bisect.bisect_right(ENDS,d)-1));p=parts[i];dist=d-ENDS[i];point=p['m'].getPosTan(max(.001,dist))[0];return i,p,dist,point
xs=np.array([state(n)[3].x() for n in range(N+1)])
r=75;xx=np.arange(-r,r+1);weights=np.exp(-.5*(xx/25)**2);weights/=weights.sum();CAM=np.maximum.accumulate(np.convolve(np.pad(xs,r,mode='edge'),weights,'valid')-505)

def ink(color=WHITE,w=3.4):return s.Paint(AntiAlias=True,Color=color,Style=s.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=s.Paint.kRound_Cap,StrokeJoin=s.Paint.kRound_Join)
def details(c,p,t):
 age=t-p['done']
 if not .05<age<2.4:return
 opacity=min(1,age/.20,(2.4-age)/.3);c.saveLayer(None,s.Paint(Alphaf=opacity));c.translate(p['x'],p['y']);c.scale(p['scale'],p['scale'])
 symbol=p['symbol'];path=s.Path()
 if symbol in ('phone','signal','wave'):
  for j in range(3):c.drawCircle(-12+j*12,4*math.sin(age*5-j),2.7,s.Paint(AntiAlias=True,Color=RED))
 elif symbol=='clock':path.moveTo(0,0);path.lineTo(24*math.sin(age),-24*math.cos(age))
 elif symbol in ('heart','gift','rose'):
  path=parse(D['heart']);z=.21+.04*math.sin(age*7);path.transform(s.Matrix.Scale(z,z));path.transform(s.Matrix.Translate(0,-6))
 elif symbol in ('face','eye','think'):
  c.drawCircle(4*math.sin(age*3),-14,3,s.Paint(AntiAlias=True,Color=RED))
 else:
  for j in range(3):path.moveTo(-18+18*j,-50);path.lineTo(-18+18*j,-56-4*math.sin(age*4+j))
 c.drawPath(path,ink(RED,3));c.restore()

def outline(c,p,t):
 age=t-p['done']
 if not 0<age<2.5 or p['symbol'] not in ('heart','face','think','rose','gift'):
  c.drawPath(p['path'],ink());return
 m=p['m'];count=max(50,int(p['L']/3));points=[]
 for z in range(count+1):
  u=z/count;pt=m.getPosTan(min(p['L']-.0001,max(0,u*p['L'])))[0]
  weight=math.sin(math.pi*u)**2
  breath=.022*math.sin(age*5)*math.sin(math.pi*age/2.5)
  points.append((pt.x()+(pt.x()-p['x'])*breath*weight,pt.y()+(pt.y()-p['y'])*breath*weight))
 path=s.Path();path.moveTo(*points[0])
 for pt in points[1:]:path.lineTo(*pt)
 c.drawPath(path,ink())
def paint(n):
 i,p,dist,pt=state(n);t=n/FPS;cam=float(CAM[n]);surf=s.Surface(W,H);c=surf.getCanvas();c.clear(0);c.save();c.translate(-cam,0)
 for k in range(max(0,i-5),i):outline(c,parts[k],t);details(c,parts[k],t)
 partial=s.Path();p['m'].getSegment(0,dist,partial,True);c.drawPath(partial,ink())
 tip=s.Path();p['m'].getSegment(max(0,dist-15),dist,tip,True);c.drawPath(tip,ink(RED,3.6));c.restore()
 c.save();c.translate(pt.x()-cam,pt.y());c.rotate(35+math.sin(t*1.6))
 pen=s.Path();pen.moveTo(0,0);pen.lineTo(-7,-19);pen.lineTo(-7,-80);pen.quadTo(0,-92,7,-80);pen.lineTo(7,-19);pen.close();c.drawPath(pen,s.Paint(AntiAlias=True,Color=0xffd2c6ad));c.drawPath(pen,ink(0xff322b24,1.2));c.drawLine(-6,-66,6,-66,ink(RED,4.5));c.drawLine(0,-1,0,-17,ink(WHITE,2));c.restore()
 shader=s.GradientShader.MakeLinear([(0,0),(W,0)],[0x00ffffff,0xffffffff,0xffffffff,0x00ffffff],[0,.14,.86,1]);c.drawRect(s.Rect.MakeWH(W,H),s.Paint(Shader=shader,BlendMode=s.BlendMode.kDstIn))
 shader=s.GradientShader.MakeLinear([(0,0),(0,H)],[0x00ffffff,0xffffffff,0xffffffff,0x00ffffff],[0,.055,.945,1]);c.drawRect(s.Rect.MakeWH(W,H),s.Paint(Shader=shader,BlendMode=s.BlendMode.kDstIn))
 return surf.makeImageSnapshot()
(P/'steady_spaced_plan.json').write_text(json.dumps(dict(drawings=len(parts),unique_forms=len(set(used_names)),forms=used_names,arc_speed=actual_speed,clock='global linear arc-length clock, independent of subtitles',connector_ratio=54*len(parts)/ENDS[-1],cue_groups=cues),ensure_ascii=False,indent=2))
if args.check:
 assert np.all(np.diff(CAM)>=0)
 err=max(abs(ENDS[i]/actual_speed-q['start']) for i,q in enumerate(cues))
 print(len(parts),actual_speed,err)
 assert err<1/FPS and abs(actual_speed-SPEED)<.1
 for i,t in enumerate([3,15,25,45,67,96,130,170,duration*.5,duration-.1]):
  if 0<=t<duration:Image.fromarray(paint(min(N-1,round(t*FPS))).toarray(colorType=s.kRGBA_8888_ColorType)).save(P/f'frame_{i}.png')
 sys.exit()
out=P/'steady_spaced_alpha.mov';proc=subprocess.Popen([shutil.which('ffmpeg') or str(Path.home()/'.local/bin/ffmpeg'),'-nostdin','-v','error','-n','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','prores_ks','-profile:v','4','-pix_fmt','yuva444p10le','-threads','4',str(out)],stdin=subprocess.PIPE)
for n in range(N):
 proc.stdin.write(paint(n).toarray(colorType=s.kRGBA_8888_ColorType).tobytes())
 if n%900==0:print(n,N,flush=True)
proc.stdin.close();assert proc.wait()==0
print(out,flush=True)
