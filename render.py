"""Render the selected episode, then extract actual frames from the MP4."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
from PIL import Image
from scene import render
from sound import produce, ffmpeg

def stamp(t):
    s,ms=divmod(round(t*1000),1000)
    m,s=divmod(s,60)
    return f'{m//60:02}:{m%60:02}:{s:02},{ms:03}'

def subtitles(ep):
    for i,line in enumerate(ep['lines'],1):
        times=line['times']
        words=line['words'].split()
        assert len(times)==len(words)+1 and all(a<b for a,b in zip(times,times[1:]))
        assert 0<=times[0]<times[-1]<=ep['duration']
        rows=[' '.join(words[:line['break']]),' '.join(words[line['break']:])]
        yield f'{i}\n{stamp(times[0])} --> {stamp(times[-1])}\n'+'\n'.join(filter(bool,rows))+'\n'

def sheet(movie,ep,target):
    indices=[round(t*ep['fps']) for t in ep['frames']]
    assert len(set(indices))==6 and indices==sorted(indices)
    select='+'.join(f'eq(n\\,{i})' for i in indices)
    buf=subprocess.check_output([ffmpeg(),'-v','error','-i',str(movie),
        '-vf',f'select={select},scale=360:640:flags=lanczos','-vsync','0',
        '-f','rawvideo','-pix_fmt','rgb24','-'])
    length=360*640*3
    assert len(buf)==6*length
    out=Image.new('RGB',(1080,1280))
    for j in range(6):
        frame=Image.frombytes('RGB',(360,640),buf[j*length:(j+1)*length])
        out.paste(frame,(360*(j%3),640*(j//3)))
    out.save(target,quality=94,subsampling=0)

def run(mode,number):
    ep=json.loads(Path(f'episodes/{number}.json').read_text(encoding='utf-8'))
    preview=mode=='preview'
    fps=ep['fps']
    w,h=(540,960) if preview else (1080,1920)
    dist=Path('dist')
    dist.mkdir(exist_ok=True)
    stem=dist/f'paydos-{number}'
    movie=dist/(stem.name+('-preview' if preview else '')+'.mp4')
    srt='\n'.join(subtitles(ep))
    with TemporaryDirectory(dir=dist) as folder:
        tmp=Path(folder)
        levels=produce(ep,tmp)
        output=tmp/movie.name
        cmd=[ffmpeg(),'-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}',
             '-r',str(fps),'-i','pipe:0','-i',str(tmp/'mix.wav'),
             '-c:v','libx264','-preset','veryfast' if preview else 'fast',
             '-crf','18' if preview else '16','-pix_fmt','yuv420p','-threads','3',
             '-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart',
             '-metadata',f"title={ep['series']} {number} — {ep['title']}",str(output)]
        cache={}
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            for i in range(round(ep['duration']*fps)):
                im=render(ep,levels,i,2 if preview else 3,cache)
                proc.stdin.write(im.resize((w,h),Image.Resampling.BILINEAR).tobytes())
                if (i+1)%90==0:
                    print(f'{i+1} kare',flush=True)
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError('FFmpeg kodlama hatası')
        sheet(output,ep,dist/('kareler-preview.jpg' if preview else 'kareler.jpg'))
        stem.with_suffix('.srt').write_text(srt,encoding='utf-8')
        output.replace(movie)
    print(movie)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('mode',choices=['preview','final'])
    ap.add_argument('number',nargs='?',default='01')
    args=ap.parse_args()
    run(args.mode,args.number)
