"""Append preset56 native text tracks to an explicit draft JSON copy."""
import argparse,copy,hashlib,json,math,shutil,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NAME='横屏固定水印56'
def apply(d,resource_dir):
    c=d['canvas_config'];w,h=c.get('width',0),c.get('height',0)
    if not w>h>0:raise ValueError('Resolve landscape canvas before adding watermark56')
    if not math.isclose(w/h,16/9,rel_tol=.01):raise ValueError('Non-16:9 landscape needs composition review')
    donor=json.loads((ROOT/'assets/preset56-inner.json').read_text(encoding="utf-8"));info=json.loads((ROOT/'assets/source.json').read_text(encoding="utf-8"));words={'探花社交·社引系统','探花社交'}
    present=set()
    def textscan(x):
        if isinstance(x,dict):
            if isinstance(x.get('content'),str):
                try:present.add(json.loads(x['content']).get('text',''))
                except(ValueError,AttributeError):pass
            for v in x.values():textscan(v)
        elif isinstance(x,list):
            for v in x:textscan(v)
    # Require exact alpha too; unrelated same-word headings are not preset56.
    matched=set()
    for m in d['materials'].get('texts',[]):
        try:t=json.loads(m.get('content','{}')).get('text')
        except ValueError:continue
        for dm in donor['materials']['texts']:
            if t==json.loads(dm['content'])['text'] and math.isclose(m.get('global_alpha',1),dm['global_alpha'],abs_tol=1e-6):matched.add(t)
    if any(t.get('name','').startswith(NAME)for t in d['tracks'])or matched==words:return d,False
    total=d['duration'];assert total>0;period=donor['duration'];materials={};tracks=[]
    maxidx=max((s.get('render_index',0)for t in d['tracks']for s in t.get('segments',[])),default=0)
    for k,a in donor['materials'].items():
        if a:materials[k]=copy.deepcopy(a)
    ids={}
    def gather(x):
        if isinstance(x,dict):
            if isinstance(x.get('id'),str):ids[x['id']]=str(uuid.uuid4()).upper()
            for v in x.values():gather(v)
        elif isinstance(x,list):
            for v in x:gather(v)
    for ti,t in enumerate(t for t in donor['tracks']if t['segments']):
        nt=copy.deepcopy(t);nt['id']=str(uuid.uuid4()).upper();nt['name']=NAME+'｜'+str(ti+1);nt['segments']=[]
        for offset in range(0,total,period):
            dur=min(period,total-offset)
            for old in t['segments']:
                s=copy.deepcopy(old);s['id']=str(uuid.uuid4()).upper();s['target_timerange']={'start':offset,'duration':dur}
                if s.get('source_timerange')is not None:s['source_timerange']={'start':0,'duration':dur}
                s['render_index']=maxidx+ti+1
                # Linear native keyframes: retain original speed and exact boundary value.
                for channel in s.get('common_keyframes',[]):
                    channel['id']=str(uuid.uuid4()).upper();ks=channel['keyframe_list'];keep=[k for k in ks if k['time_offset']<=dur]
                    future=next((k for k in ks if k['time_offset']>dur),None)
                    if future and keep and keep[-1]['time_offset']<dur:
                        a=keep[-1];f=(dur-a['time_offset'])/(future['time_offset']-a['time_offset']);last=copy.deepcopy(a);last['time_offset']=dur;last['values']=[v+(z-v)*f for v,z in zip(a['values'],future['values'])];keep.append(last)
                    for k in keep:k['id']=str(uuid.uuid4()).upper()
                    channel['keyframe_list']=keep
                nt['segments'].append(s)
        tracks.append(nt)
    gather(materials);gather(tracks)
    fonts={}
    for f in info['fonts']:
        candidates=[Path(f['original']),Path(f['backup']),Path.home()/'Documents/Codex/shared_state/horizontal_watermark56/fonts'/f['name']]
        src=next((p for p in candidates if p.is_file()and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']),None)
        if src is None:raise FileNotFoundError(f['name'])
        resource_dir.mkdir(parents=True,exist_ok=True);dst=resource_dir/f['name']
        if src.resolve()!=dst.resolve():shutil.copy2(src,dst)
        fonts[f['original']]=str(dst.resolve())
    def remap(x):
        if isinstance(x,dict):return{k:remap(v)for k,v in x.items()}
        if isinstance(x,list):return[remap(v)for v in x]
        if isinstance(x,str):
            if x in ids:return ids[x]
            if x in fonts:return fonts[x]
            if x.startswith(('{','[')):
                try:return json.dumps(remap(json.loads(x)),ensure_ascii=False)
                except ValueError:pass
        return x
    materials=remap(materials);tracks=remap(tracks)
    for k,a in materials.items():d['materials'].setdefault(k,[]).extend(a)
    d['tracks'].extend(tracks)
    return d,True
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    if a.input.resolve()==a.output.resolve():raise ValueError('Use independent output, not in-place draft edits')
    a.output.parent.mkdir(parents=True,exist_ok=True);d,added=apply(json.loads(a.input.read_text(encoding="utf-8")),a.output.parent/'Resources/watermark56');a.output.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'added':added,'output':str(a.output),'duration_us':d['duration']},ensure_ascii=False))
