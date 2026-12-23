"""Offline PCM synthesis. All sources mix in floating point, in seconds."""
from array import array
from math import pi,sin,exp,sqrt
from pathlib import Path
import random
import shutil
import subprocess
import wave

RATE=48000
TAU=2*pi

def ffmpeg():
    if shutil.which('ffmpeg'):
        return 'ffmpeg'
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def pcm(path,filters='anull'):
    return array('f',subprocess.check_output([ffmpeg(),'-v','error','-i',str(path),
        '-af',filters,'-ac','1','-ar',str(RATE),'-f','f32le','-']))

def dialogue(line,i,tmp):
    path=Path(f'audio/{i+1:02d}.wav')
    kind='WAV'
    if not path.exists():
        kind=shutil.which('espeak-ng') or shutil.which('espeak')
        if not kind:
            return None,'sessiz / altyazı'
        pitch,speed=(34,146) if line['speaker']=='usta' else (64,166)
        path=tmp/f'speech{i}.wav'
        try:
            subprocess.run([kind,'-v','tr','-p',str(pitch),'-s',str(speed),'-w',
                            str(path),line['words']],check=True)
        except subprocess.CalledProcessError:
            return None,'Türkçe ses yok'
    duration=line['times'][-1]-line['times'][0]
    data=pcm(path)
    peak=max(map(abs,data),default=0)
    if peak<.001:
        raise ValueError(f'Sessiz kayıt: {path}')
    speed=len(data)/(RATE*duration)
    if speed>1:
        # Chain filters to avoid skipping samples for high ratios.
        filters=[]
        while speed>2:
            filters.append('atempo=2')
            speed/=2
        data=pcm(path,','.join(filters+[f'atempo={speed:.6f}']))
    return data[:round(duration*RATE)],kind

def produce(ep,tmp):
    rng=random.Random(ep['seed'])
    size=round(ep['duration']*RATE)
    left=array('f',[0])*size
    right=array('f',[0])*size
    fps=ep['fps']
    levels={'recordings':[]}
    def mix(start,samples,gain,pan=0):
        offset=round(start*RATE)
        gl=gain*sqrt(1-pan)
        gr=gain*sqrt(1+pan)
        for n,s in enumerate(samples,offset):
            if n>=size:
                break
            left[n]+=s*gl
            right[n]+=s*gr

    def tone(at,hz,dur,gain,pan=0,slide=0,over=.13,decay=4):
        def synth():
            for i in range(round(RATE*dur)):
                t=i/RATE
                u=t/dur
                phase=TAU*t*(hz+.5*slide*u)
                env=min(1,i/80,(1-u)*14)*exp(-decay*u)
                yield env*(sin(phase)+over*sin(phase*2.005)+.08*sin(phase*3.01))
        mix(at,synth(),gain,pan)

    # Swing in D minor, a pizzicato bass under the wooden mallets.
    beat=ep['score']['beat']
    start,end=ep['action']['flight']
    for bar,base in enumerate((38,43,38,45,43,45)):
        at=bar*8*beat
        for tick,semitone in [(0,0),(3.18,7),(5.12,12)]:
            tone(at+tick*beat,440*2**((base+semitone-69)/12),.47,.084,-.13,-2,.44)
        for tick in (1.18,3.18,5.18,7.18):
            mix(at+tick*beat,(rng.uniform(-1,1)*exp(-i/475) for i in range(3200)),.023,.3)
        for tick,n in enumerate(([74,None,77,81,None,77,76,None],
                                 [None,70,None,None,74,None,67,None],
                                 [69,None,None,72,74,None,None,None],
                                 [None,None,76,None,None,73,None,69],
                                 [70,None,74,None,79,None,None,77],
                                 [76,None,73,None,69,None,81,None])[bar]):
            if n:
                when=at+(tick+.17*(tick%2))*beat
                tone(when,440*2**((n-69)/12),.32,.075 if bar==0 else .042,.21,0,.22)
    for at,r in ep['rock']:
        if at==0 or at>=ep['duration'] or (start+.3<at<ep['score']['fade']):
            continue
        # Only strike on a change, not on a hold.
        if dict(ep['rock']).get(max(s for s,v in ep['rock'] if s<at))==r:
            continue
        gain=.32 if at==start else .16
        pan=.26 if r else -.12
        tone(at,580+120*r,.078,gain,pan,-150,.42)
        for f in (1740,2670,3820):
            tone(at,f+150*r,.137,gain*.34,pan)
        mix(at,(rng.uniform(-1,1)*exp(-i/295) for i in range(2600)),gain*.89,pan)
    a,b,c=ep['action']['hide']
    mix(b,(rng.uniform(-1,1)*sin(pi*i/14500)**2 for i in range(14500)),.025,.32)
    tone(b,1900,.132,.077,.23,-730)
    at=ep['action']['grip'][6]
    for f in (1210,2150,3521):
        tone(at,f,.34,.116,.13,-13,.025)
    duration=end-start
    tone(start,473,duration*.52,.111,.2,778,.045,.55)
    tone(start+duration*.52,1251,duration*.48,.098,-.1,-860,.045,.44)
    tone(end,710,.087,.32,-.29,-528,.28)
    tone(end+.037,386,.09,.24,-.29,632,.16)
    # Low pizzicato under the rising whistle. Hard rest after impact.
    tone(start,147,duration,.073,0,12,.46,1.2)
    tone(start,220,duration,.049,0,18,.33,1.2)
    cross=ep['action']['cross'][0]
    for k in range(2):
        tone(cross+.096*k,1180+180*k,.104,.058,-.11,263,.18)
    # A soft mallet answer in the silent-dialogue version.
    if not Path('audio/04.wav').exists() and not (shutil.which('espeak-ng') or shutil.which('espeak')):
        for when,n in zip(ep['lines'][-1]['times'],(69,72,74,65)):
            tone(when,440*2**((n-69)/12),.226,.069,.24,0,.17)
    for j,n in enumerate((62,69,74)):
        tone(ep['score']['resume']+j*.148,440*2**((n-69)/12),.45,.101,.17,0,.26)
    for i,line in enumerate(ep['lines']):
        voice,method=dialogue(line,i,tmp)
        print(f"{i+1:02} {line['times'][0]:.2f}–{line['times'][-1]:.2f} {method}",flush=True)
        if voice is None:
            continue
        levels['recordings'].append(i)
        peak=max(map(abs,voice))
        start=line['times'][0]
        mix(start,voice,.76/peak)
        for f in range(round(start*fps),round(line['times'][-1]*fps)+1):
            m=round((f/fps-start)*RATE)
            chunk=voice[max(0,m-800):m+800]
            rms=sqrt(sum(x*x for x in chunk)/max(1,len(chunk)))
            levels[f]=min(1,rms*4/peak)
    out=array('h')
    peak=max(max(map(abs,left)),max(map(abs,right)),.001)
    scale=29200/peak
    for l,r in zip(left,right):
        out.append(round(l*scale))
        out.append(round(r*scale))
    with wave.open(str(tmp/'mix.wav'),'wb') as w:
        w.setparams((2,2,RATE,0,'NONE','not compressed'))
        w.writeframes(out.tobytes())
    return levels
