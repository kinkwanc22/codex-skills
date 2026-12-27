import argparse, json, re, subprocess as sp, tempfile, sys
from pathlib import Path

OUTPUT='爆单蛙预补偿_V2.2'
EXT={'.mov','.mp4','.m4v','.mkv','.avi','.webm','.ts','.mts','.m2ts','.flv'}

def target(p,folder):
    return folder/(p.stem+'_V2.2预补偿.mp4')

def probe(p):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']

def video_hash(p):
    return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v:0','-c','copy','-f','md5','-'])

def process(p,folder):

    streams=probe(p)
    if sum(t['codec_type']=='audio' for t in streams)!=1:
        raise ValueError('无音轨或多音轨，请核对')
    if sum(t['codec_type']=='video' for t in streams)!=1:
        raise ValueError('需单一视频流')
    v=next(t for t in streams if t['codec_type']=='video')
    a=next(t for t in streams if t['codec_type']=='audio')
    if a['channels'] not in (1,2):
        raise ValueError('仅适用单声道或双声道人声')
    filters=[]
    if a['channels']==2:
        # 左右差值的峰值超过 -40 dBFS 时避免直接舍弃右声道
        log=sp.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-i',str(p),'-map','0:a:0','-af',
                    'pan=mono|c0=c0-c1,volumedetect','-f','null','-'],stderr=sp.PIPE,check=True).stderr
        peak=re.search(rb'max_volume:\s*([-0-9.]+) dB',log)
        if not peak or float(peak[1])>-40:
            raise ValueError('左右声道差异需复核，未取左声道')
        filters.append('pan=mono|c0=c0')
    if a['sample_rate']!='48000':
        filters.append('aresample=48000:filter_size=64:phase_shift=10')
    filters.extend(['volume=1dB',f'alimiter=limit={10**(-5.5/20):.9f}:attack=5:release=50:level=false:latency=1','pan=stereo|c0=c0|c1=c0'])
    folder=folder or p.parent
    folder.mkdir(exist_ok=True,parents=True)
    dst=target(p,folder)
    if dst.exists(): raise FileExistsError(dst)
    with tempfile.TemporaryDirectory(dir=folder) as d:
        tmp=Path(d)/'check.mp4'
        sp.run(['ffmpeg','-nostdin','-v','error','-i',str(p),'-map','0:v:0','-map','0:a:0','-c:v','copy','-af',','.join(filters),'-c:a','aac','-ar','48000','-b:a','320k',str(tmp)],check=True)
        w,b=probe(tmp)
        if video_hash(p)!=video_hash(tmp) or any(k in v and w.get(k)!=v[k] for k in ('nb_frames','avg_frame_rate')) or (b['codec_name'],b['sample_rate'],b['channels'])!=('aac','48000',2):
            raise RuntimeError('音视频校验未通过')
        if 'duration' in v and abs(float(v['duration'])-float(w['duration']))>0.001:
            raise ValueError('视频时长变化')
        if 'duration' in a and abs(float(a['duration'])-float(b['duration']))>0.05:
            raise ValueError('音轨时长变化')
        tmp.rename(dst)


def main():
    parser=argparse.ArgumentParser(description='爆单蛙预补偿 V2.2')
    parser.add_argument('sources',type=Path,nargs='+')
    parser.add_argument('-o','--folder',type=Path)
    args=parser.parse_args()
    seen=set()
    ok=skip=fail=0
    for raw in args.sources:
        root=raw.expanduser().resolve()
        if not root.exists():
            print('失败，路径不存在',root)
            fail+=1
            continue
        batch=root.is_dir()
        base=root if batch else root.parent
        dest=args.folder.expanduser().resolve() if args.folder else base/OUTPUT
        files=sorted(root.rglob('*')) if batch else [root]
        for p in files:
            if p.is_symlink() or not p.is_file() or (batch and p.suffix.lower() not in EXT):
                continue
            rel=p.relative_to(base)
            if any(x.startswith('.') for x in rel.parts) or p in seen:
                continue
            seen.add(p)
            if ('预补偿' in p.stem or '爆单蛙' in p.stem or OUTPUT in p.parts
                    or any(x.endswith('_批量生成') for x in p.parts)
                    or (batch and dest!=base and dest.is_relative_to(base) and dest in p.parents)):
                skip+=1
                print('跳过，已处理或输出目录',p)
                continue
            folder=dest/rel.parent
            dst=target(p,folder)
            if dst.exists():
                print('跳过，目标已存在',p,'→',dst)
                skip+=1
                continue
            try:
                process(p,folder)
                ok+=1
                print('通过',dst,flush=True)
            except Exception as exc:
                fail+=1
                print('失败',p,str(exc),flush=True)
    print(f'通过 {ok}，跳过 {skip}，失败 {fail}')
    return int(bool(fail))

if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
