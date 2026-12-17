from pathlib import Path
import argparse,json,uuid,copy,subprocess,shutil,time,math

parser=argparse.ArgumentParser(description='Build a 099-style short vertical Jianying draft')
parser.add_argument('work_dir',type=Path)
parser.add_argument('--draft-root',type=Path,default=Path('/Users/kin/Movies/JianyingPro/User Data/Projects/com.lveditor.draft'))
args=parser.parse_args()
r=args.work_dir.resolve()
dr=args.draft_root.resolve()
m=json.loads((r/'material_selection.json').read_text())
src=dr/m['source_name'];target=dr/m['target_name']
assert not target.exists(), 'Refusing to overwrite target'
source=json.loads((src/'draft_content.json').read_text())
ref=json.loads((Path(__file__).resolve().parents[1]/'references/style-reference.json').read_text())
base=Path(ref['asset_reference_root'])
ffmpeg='/Users/kin/.local/bin/ffmpeg'
ffprobe='/Users/kin/.local/bin/ffprobe'
templates=ref['prototypes'];uid=lambda:str(uuid.uuid4()).upper()
def clone(v):return copy.deepcopy(v)
def remap(v):
 ids={}
 def collect(v):
  if isinstance(v,list):
   for c in v:collect(c)
  elif isinstance(v,dict):
   if isinstance(v.get('id'),str) and v['id']:ids[v['id']]=uid()
   for c in v.values():collect(c)
 collect(v)
 def walk(v):
  if isinstance(v,str):return ids.get(v,v)
  if isinstance(v,list):return [walk(c) for c in v]
  if isinstance(v,dict):return {k:walk(c) for k,c in v.items()}
  return v
 return walk(v)

draft=clone(ref['draft_shell'])
draft['tracks']=[]
draft['keyframes']={k:[] for k in draft.get('keyframes',{})}
draft['keyframe_graph_list']=[]
draft['id']=uid();draft['name']=m['target_name']
draft['create_time']=draft['update_time']=int(time.time())
T=math.ceil(source['duration']*30/1e6)*1000000//30
snap=lambda t:round(t*30/1e6)*1000000//30
rawtrack=next(t for t in source['tracks'] if t['name']=='字幕')
texts={x['id']:x for x in source['materials']['texts']}
items=[]
for seg in rawtrack['segments']:
 items.append({'text':json.loads(texts[seg['material_id']]['content'])['text'],'start':snap(seg['target_timerange']['start'])})
items[0]['start']=0
boundary=items[next(i for i,v in enumerate(items) if v['text']==m['opening_marker'])+1]['start']
draft['duration']=T
m['opening_boundary_us']=boundary;m['duration_us']=T
(r/'material_selection.json').write_text(json.dumps(m,ensure_ascii=False,indent=2))
translations=json.loads((r/'translation.json').read_text())['items']
translation={v['zh']:v['en'] for v in translations}

def instantiate(key):
 p=remap(clone(templates[key]))
 for mat in [p['primary']]+p['dependencies']:
  draft['materials'].setdefault(mat['category'],[]).append(mat['material'])
 return p['segment'],p['primary']['material']
def interval(s,start,end,source_start=None,source_duration=None):
 s['target_timerange']={'start':start,'duration':end-start}
 if source_start is not None:s['source_timerange']={'start':source_start,'duration':source_duration if source_duration is not None else end-start}
def track(kind,name,segments,flag=0):
 draft['tracks'].append({'attribute':0,'flag':flag,'id':uid(),'is_default_name':False,'name':name,'type':kind,'segments':segments})
def textset(mat,text,original=None):
 rich=json.loads(mat['content']);rich['text']=text
 for style in rich['styles']:style['range']=[0,len(text.encode('utf-16-le'))//2]
 mat['content']=json.dumps(rich,ensure_ascii=False,separators=(',',':'))
 mat['translate_original_text']=text if original is None else original

track('video','主视频轨道｜保持空置',[])
zh=[];en=[]
for i,item in enumerate(items):
 start=item['start'];end=items[i+1]['start'] if i+1<len(items) else T
 assert end>start
 s,mat=instantiate('opening_zh' if start<boundary else 'body_zh');interval(s,start,end);textset(mat,item['text']);zh.append(s)
 if start>=boundary:
  es,em=instantiate('body_en');interval(es,start,end);textset(em,translation[item['text']],item['text']);en.append(es)
track('text','中文字幕｜研宋11号开场＋系统8号正文',zh)
track('text','正文英文字幕｜逐条对齐',en)
voice=Path(json.loads((r/'manifest.json').read_text())[0]['audio_path'])
audio=[]
for start,end in [(0,boundary),(boundary,T)]:
 s,mat=instantiate('narration');interval(s,start,end,start,min(end,source['duration'])-start)
 mat['path']=str(voice);mat['duration']=source['duration'];mat['name']=voice.name
 s['volume']=10**.5;s['last_nonzero_volume']=1;audio.append(s)
track('audio','配音｜开场直接衔接正文',audio)

visual=[]
cursor=0
# Separate the playback ending from the spoken hook ending, as in the saved 099 timeline.
freeze_start=snap(boundary-ref['layout_099']['freeze_lead_frames']*1e6/30)
assert freeze_start>0, 'Opening must have room for moving footage'
for index,v in enumerate(m['videos']):
 source_start=round(v['source_start']*1e6)
 last=index==len(m['videos'])-1
 end=freeze_start if last else snap(cursor+v['target_duration']*1e6)
 assert cursor<end<=freeze_start and (last or end<freeze_start), (v,cursor,end)
 speed=float(v.get('speed',1))
 source_duration=round((end-cursor)*speed)
 source_path=Path(m['folder'])/v['file']
 assert source_start>=0 and 0<speed and source_start+source_duration<=round(v['duration']*1e6),(v,end-cursor)
 segment,material=instantiate('opening_video')
 interval(segment,cursor,end,source_start,source_duration)
 segment.update(speed=speed,volume=0,last_nonzero_volume=0)
 material.update(path=str(source_path),duration=round(v['duration']*1e6),material_name=v['file'],local_material_id=uid())
 for dependency in draft['materials']['speeds']:
  if dependency['id'] in segment['extra_material_refs']:
   dependency['speed']=speed
 visual.append(segment)
 cursor=end
assert cursor==freeze_start
# Use the actual last displayed frame; the source immediately after the chosen range may be obscured.
freeze_timestamp=source_start+max(0,source_duration-round(speed*1e6/30))
freeze_file=r/'body_freeze.jpg'
subprocess.run([ffmpeg,'-v','error','-y','-ss',f'{freeze_timestamp/1e6:.6f}','-i',str(source_path),'-frames:v','1','-vf','scale=1080:1920',str(freeze_file)],check=True)
assert freeze_file.is_file() and freeze_file.stat().st_size>0
still,still_material=instantiate('body_still')
interval(still,freeze_start,T,0)
still.update(enable_hsl=False,volume=0,last_nonzero_volume=0)
hsl_ids={v['id'] for v in draft['materials'].get('hsl',[])}
still['extra_material_refs']=[v for v in still['extra_material_refs'] if v not in hsl_ids]
draft['materials']['hsl']=[v for v in draft['materials'].get('hsl',[]) if any(v['id'] in s['extra_material_refs'] for s in visual)]
still_material.update(path=str(freeze_file),material_name='定格',duration=T,width=1080,height=1920,
                      freeze={'source_material_path':str(source_path),'timestamp':freeze_timestamp,
                              'source_material_id':material['id'],'reverse_material_path':''})
still['clip']['scale']={'x':1,'y':1}
still['clip']['transform']={'x':0,'y':0}
visual.append(still)
track('video','短竖屏自然流｜人物开场接末镜定格',visual,2)
for key,kind,name,start in [('filter','filter','黑曜｜全程',0),('vignette','effect','暗角｜全程',0),('secret_sticker','sticker','秘标｜正文',boundary),('complete_label','text','完整未删减版｜正文',boundary),('body_title','text','两行标题｜正文',boundary),('top_declaration','text','顶部声明｜正文',boundary),('bgm','audio','背景音乐｜我的预设7｜0dB',0)]:
 s,mat=instantiate(key);interval(s,start,T)
 if key=='body_title':
  assert len(m['body_title'].splitlines())==ref['layout_099']['title_lines']
  textset(mat,m['body_title'])
 if key=='bgm':
  music_path=base/mat['path']
  music_duration=float(subprocess.check_output([ffprobe,'-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(music_path)]))
  if music_duration<T/1e6:
   extended=r/'我的预设7_延长.m4a'
   subprocess.run([ffmpeg,'-v','error','-y','-stream_loop','-1','-i',str(music_path),'-t',f'{T/1e6:.6f}','-c:a','aac','-b:a','192k',str(extended)],check=True)
   music_path=extended
  interval(s,0,T,0)
  mat['path']=str(music_path)
  mat['duration']=max(T,round(music_duration*1e6))
  s['volume']=s['last_nonzero_volume']=1
 track(kind,name,[s])

# Localize all media and fonts, including font references inside rich text.
shutil.copytree(src,target)
support=target/'Resources/short_vertical';support.mkdir(parents=True)
copied={}
def localize(v):
 if isinstance(v,list):return [localize(c) for c in v]
 if not isinstance(v,dict):return v
 out={}
 for k,c in v.items():
  if k=='content' and isinstance(c,str) and c.startswith('{'):
   try:c=json.dumps(localize(json.loads(c)),ensure_ascii=False,separators=(',',':'))
   except json.JSONDecodeError:pass
  elif k in ('path','font_path','source_material_path') and isinstance(c,str) and c:
   path=Path(c)
   if not path.is_absolute():path=base/path
   assert path.exists(),str(path)
   if path.is_file():
    if str(path) not in copied:
     dest=support/(str(len(copied)).zfill(3)+'_'+path.name);shutil.copy2(path,dest);copied[str(path)]=str(dest)
    c=copied[str(path)]
   else:c=str(path)
  else:c=localize(c)
  out[k]=c
 return out
draft=localize(draft)
for name in ['draft_content.json','draft_info.json']:(target/name).write_text(json.dumps(draft,ensure_ascii=False,separators=(',',':')))
meta=json.loads((target/'draft_meta_info.json').read_text());meta.update(draft_id=uid(),draft_name=m['target_name'],draft_fold_path=str(target),draft_root_path=str(dr),tm_draft_create=int(time.time()*1e6),tm_draft_modified=int(time.time()*1e6),tm_duration=T)
(target/'draft_meta_info.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':')))
subprocess.run(['/Users/kin/.local/bin/ffmpeg','-v','error','-y','-ss','1','-i',str(Path(m['folder'])/m['videos'][0]['file']),'-frames:v','1','-vf','scale=360:640',str(target/'draft_cover.jpg')],check=True)
(r/'build_result.json').write_text(json.dumps({'target':str(target),'duration':T,'boundary':boundary,'freeze_start':freeze_start,'freeze_source_timestamp':freeze_timestamp,'copied_resources':len(copied),'opening_lines':sum(v['start']<boundary for v in items),'body_lines':len(en)},ensure_ascii=False,indent=2))
print((r/'build_result.json').read_text())
