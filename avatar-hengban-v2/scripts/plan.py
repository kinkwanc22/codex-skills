import sys,json,random
import numpy as np
from pathlib import Path
if len(sys.argv)!=3:raise SystemExit("plan.py events.json timing.json")
data,timing=[json.loads(Path(f).read_text()) for f in sys.argv[1:]]
H=timing['H']
n=int(np.ceil((timing['end']-H)*60-1e-7))
dur=n/60
assert n>0 and len(data)>=3 and abs(data[0][0]-H)<.02
assert all(len(r)==4 and r[2] and r[3] for r in data)
if any(Path(f).exists() for f in ['分镜.json','图案.json','edit.json']):raise FileExistsError('请使用新分镜目录')
R=random.Random(925)
raw=np.array([row[0]-H for row in data]+[dur])
times=np.convolve(np.pad(raw,(2,2),mode='linear_ramp',end_values=(-6.7,dur+6.7)),[.07,.2,.46,.2,.07],mode='valid')
times[0]=0;times[-1]=dur
assert min(np.diff(raw))>0 and min(np.diff(times))>1.4, '请先合并过密节点'
# Uneven two to four word branches, spaced in one global coordinate system.
pts=[];side=-1;j=0
while j<len(data):
 count=R.choice([2,3,3,3,4])
 middle=1040+R.uniform(-150,150)
 dx=R.uniform(480,536)
 for k in range(count):
  if j==len(data):break
  t=float(times[j]);x=round(middle+side*((count-1)*.5-k)*dx+R.uniform(-39,39))
  y=round(t*52+R.uniform(-36,36))
  if pts and k==0:
   previous=pts[-1][0]
   if abs(x-previous)<345:
    x=previous+side*350
   x=1040+side*min(1010,max(280,side*(x-1040)))
   if abs(x-previous)<270:
    x=previous-side*320
   # Keep the next node on this branch clear of the turning point.
   middle=x-side*((count-1)*.5)*dx
   middle=1040+side*max(-120,side*(middle-1040))
   x=round(middle+side*((count-1)*.5)*dx)
   y=max(y,pts[-1][1]+152)
  if pts and k:
   x=pts[-1][0]-side*min(625,max(424,side*(pts[-1][0]-x)))
  if pts:y=max(y,pts[-1][1]+68)
  pts.append((x,y,k,count,side));j+=1
 side=-side
ops=[];art=[];words=[];notes=[];annotations=[];velocity=52.
cams=[];colors=['FFFCFA','FFFCFA','FFF8EE']
for j,(x,y,k,count,side) in enumerate(pts):
 t=float(times[j]);end=float(times[j+1]);w=data[j][2];ic=data[j][3]
 z=R.choice([86,90,94,98]);a=R.choice([-6,-4,-3,3,4])
 cut=t+(end-t)*(.63 if len(w)<6 else .72) if j<len(data)-1 else end
 ops.append(['write',t,cut,x,y,w,z,a,R.choice(colors)]);words.append(w)
 # The camera descends even during a horizontal stroke.
 cams.append([t,1040+.52*(x-1040),velocity*t-90,.88])
 if j<len(data)-1:
  ct=t+(cut-t)*.73
  cams.append([ct,1040+.52*(x-1040),velocity*ct-90,.88])
 ox=x+R.randint(-38,38);oy=y-R.randint(145,165)
 if j and abs(x-pts[j-1][0])<425:ox=x+(-1 if x<pts[j-1][0] else 1)*max(60,290-abs(x-pts[j-1][0]))
 art.append([ic,t+.16,ox,oy,round(R.uniform(1.21,1.44),3),R.randint(-7,7)])
 if j%7==2:art.append(['signal',t+.6,ox+89,oy-41])
 if j<len(data)-1:
  u,v,kk,_,_=pts[j+1]
  direction=1 if u>x else -1
  h=110 if len(w)<=5 else 142
  l0=x+direction*h
  l1=u-direction*(108 if len(data[j+1][2])<=5 else 142)
  if kk==0:
   sign=1 if x>1040 else -1
   # turn underneath this word and join the following branch
   line=[[x+sign*105,y+6],[x+sign*178,y+40],[x+sign*126,y+86],[u-sign*153,v-30],[u-sign*99,v]]
  else:
   line=[[l0,y+3],[l0+direction*63,y+15],[round((l0+l1)/2),round((v+y)/2)+R.randint(-48,43)],[l1-direction*68,v+R.randint(-19,20)],[l1,v]]
  ops.append(['link',cut,end,line,'EB1713'])
cams.append([dur,cams[-1][1],velocity*dur-90,.88])
plan=dict(style='顺笔版',title='Flow',art_rect=[0,0,1280,720],camera=cams,main=ops,annotations=annotations,icons={},pullback=dur+100,continuous=True)
def save(f,d):Path(f).write_text(json.dumps(d,ensure_ascii=False))
save('分镜.json',plan);save('图案.json',art);save('edit.json',dict(words=words,notes=notes,total_frames=n))
print(n,len(data),len(art),min(np.diff(times)),max(abs(times-raw)))

import json
p=json.load(open('分镜.json'))
for r in p['camera']:r[1]=1040+(r[1]-1040)*1.14;r[2]-=52
for j,op in enumerate(p['main']):
 if op[0]=='link':
  for k,h in [(0,-1),(-1,1)]:
   w=p['main'][j+h];l=op[3];x=w[3];dx=(1 if l[k][0]>x else -1)*len(w[5])*w[6]*.49+x-l[k][0];l[k][0]+=dx;l[1 if not k else -2][0]+=dx*.88
json.dump(p,open('分镜.json','w'),ensure_ascii=False)
