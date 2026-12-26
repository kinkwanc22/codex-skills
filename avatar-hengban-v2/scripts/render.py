"""Render a single full-length transparent layer without resetting the camera."""
from pathlib import Path
import json, math, subprocess as sp, sys, os
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
n=json.loads(Path('edit.json').read_text())['total_frames']
count=math.ceil(n/1600)
cuts=[round(j*n/count) for j in range(count+1)]
out=Path('handdrawn.mov')
if out.exists():raise FileExistsError(out)
def run(pair):
    a,b=pair
    with open(f'job{a}.log','w') as log:
        sp.run([sys.executable,'-B',root/'parts.py',str(a),str(b)],stdout=log,stderr=log,check=True)
    print(a,b,flush=True)
with ThreadPoolExecutor(int(os.getenv('WORKERS','6'))) as pool:
    list(pool.map(run,zip(cuts,cuts[1:])))
Path('parts.txt').write_text(''.join(f'file part{a}.mov\n' for a in cuts[:-1]))
sp.run('ffmpeg -n -v error -f concat -safe 0 -i parts.txt -c copy -tag:v hvc1 verified.partial.mov'.split(),check=True)
sp.run(['swift',root/'verify_alpha.swift','verified.partial.mov',str(n)],check=True)
Path('verified.partial.mov').rename(out)
