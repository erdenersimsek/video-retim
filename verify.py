"""Decode both streams, check frame content, caption safety and timing."""
import json
from array import array
from fractions import Fraction
from pathlib import Path
from subprocess import check_output
from sys import argv
from PIL import Image
from drawing import Pen
from render import subtitles
from scene import caption, speaking
from sound import ffmpeg, RATE

def verify(number='01', mode='final'):
    preview=mode=='preview'
    ep=json.loads(Path(f'episodes/{number}.json').read_text(encoding='utf8'))
    path=Path(f'dist/paydos-{number}'+('-preview' if preview else '')+'.mp4')
    fps=ep['fps']
    count=round(ep['duration']*fps)
    info=json.loads(check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))
    v,a=info['streams']
    assert (v['width'],v['height'])==((540,960) if preview else (1080,1920))
    assert Fraction(v['avg_frame_rate'])==fps and int(v['nb_frames'])==count
    assert (v['codec_name'],v['pix_fmt'])==('h264','yuv420p')
    assert (a['codec_name'],a['channels'],int(a['sample_rate']))==('aac',2,RATE)
    assert all(abs(float(s['duration'])-ep['duration'])<1/fps for s in [v,a])
    data=path.read_bytes()
    assert 0<data.index(b'moov')<data.index(b'mdat')
    print(path,v['width'],v['height'],fps,'fps',v['duration'],'s',a['channels'],'kanal',a['sample_rate'],'Hz')
    cmd=[ffmpeg(),'-v','error','-xerror','-i',str(path)]
    gray=check_output(cmd+['-an','-vf','scale=54:96:flags=area','-pix_fmt','gray','-vsync','0','-f','rawvideo','-'])
    step=54*96
    assert len(gray)==step*count
    contrast=[]
    for n in range(count):
        frame=gray[n*step:(n+1)*step]
        contrast.append(max(frame)-min(frame))
    assert min(contrast)>40
    print(count,'kare, en düşük parlaklık aralığı',min(contrast))
    audio=array('f',check_output(cmd+['-vn','-f','f32le','-']))
    peak=max(map(abs,audio))
    assert .05<peak<1 and abs(len(audio)/2/RATE-ep['duration'])<.025
    print('Ses tepe değeri',round(peak,3))
    lines=ep['lines']
    srt=Path(f'dist/paydos-{number}.srt').read_text(encoding='utf8')
    assert srt=='\n'.join(subtitles(ep))
    # Confirm every highlighted word against pixels sampled from the MP4.
    samples={}
    for line in lines:
        for j,(a,b) in enumerate(zip(line['times'],line['times'][1:])):
            samples[round((a+b)*fps/2)]=(line,j)
    select='+'.join(f'eq(n\\,{n})' for n in sorted(samples))
    rgb=check_output(cmd+['-an','-vf',f'select={select},scale=540:960:flags=area',
                         '-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'])
    length=540*960*3
    assert len(rgb)==len(samples)*length
    z=2 if preview else 3
    for k,n in enumerate(sorted(samples)):
        line,j=samples[n]
        frame=Image.frombytes('RGB',(540,960),rgb[k*length:(k+1)*length])
        mask=Image.new('RGB',(540*z,960*z))
        caption(Pen(mask,z),line,j)
        l,t,r,b=mask.getbbox()
        expected=mask.resize((540,960),Image.Resampling.BILINEAR)
        # Interior yellow pixels remain yellow despite chroma subsampling.
        points=[(x,y) for x in range(l//z,r//z) for y in range(t//z,b//z)
                if expected.getpixel((x,y))==(255,218,54)]
        colors=[frame.getpixel(pos) for pos in points]
        ok=sum(red>185 and green>150 and blue<150 for red,green,blue in colors)
        assert points and ok/len(points)>.8,(n,line['words'].split()[j],ok,len(points))
    print(len(samples),'kelimenin sarı vurgusu MP4 üzerinde doğrulandı')
    last=0
    for i,line in enumerate(lines):
        times=line['times']
        assert last<=times[0]
        last=times[-1]
        active=[n for n in range(count) if speaking(n/fps,ep,{'recordings':[]})[2]==i]
        assert abs(active[0]/fps-times[0])<1/fps and abs((active[-1]+1)/fps-last)<1/fps
        z=2 if preview else 3
        mask=Image.new('RGB',(540*z,960*z))
        caption(Pen(mask,z),line,0)
        l,t,r,b=mask.getbbox()
        assert l>0 and t>0 and r<=mask.width*.88 and b<=mask.height*.8
        print(line['speaker'],times[0],last,'kare',active[0],active[-1],'sınır',round(r/mask.width,3),round(b/mask.height,3))
    with Image.open('dist/kareler'+('-preview' if preview else '')+'.jpg') as sheet:
        assert sheet.size==(1080,1280)
        sheet.verify()

if __name__=='__main__':
    verify(*argv[1:])
