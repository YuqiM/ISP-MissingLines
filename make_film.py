"""Render from this directory with Pillow and ffmpeg. Pass a text file listing
two 56 s narration WAVs, one per line. Omit it for a silent captioned cut."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from functools import lru_cache
import subprocess as sp,sys,os,math
rows=Path('narration.txt').read_text().splitlines()
assert len(rows)==16
path=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
@lru_cache(None)
def face(k,n):
    return ImageFont.truetype(str({'b':path/'dm-sans/DMSans_700Bold.ttf','t':path/'fraunces/Fraunces_400Regular.ttf','m':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','r':path/'dm-sans/DMSans_400Regular.ttf'}[k]),n)
bg='#101a33';ice='#e9f3ff'; mint='#77e3c6'; gold='#ffd271'; coral='#ff9584'; mist='#aac0dc'; rail='#344468'
def txt(x,y,s,n=32,c=ice,k='m',a='mm'):
    f=face(k,n);box=D.textbbox((x,y),s,font=f,anchor=a)
    assert min(box[0],box[1])>=0 and box[2]<1280 and box[3]<720,(s,box)
    D.text((x,y),s,font=f,anchor=a,fill=c)
def line(x,y,u,v,col=rail,w=2):D.line((x,y,u,v),fill=col,width=w)
def smooth(x):
    x=min(1,max(0,x));return x*x*(3-2*x)
title="The lines every rational test misses"
code="JSP-000024"
credits="Proposed counterexample by Claude, Anthropic (2026)"
screen=[["Every rational input","(a, b) with a or b nonzero","x  →  T x","Can the pair reach any target?"],["Two lines in plain sight","Test directions","All rational slopes","Do they tell the whole story?"],["A swap and a gain","Start with two coordinates","(a, b)  ↦  (b, 2a)","The same input can be used again"],["Try the first arrow","x = (1, 1)","T x = (1, 2)","A genuinely new direction"],["The signed area","x = (1, r)","D = 2 − r²","Independent if D ≠ 0"],["Try the next slope","r = 3/2","D = −1/4","The orientation flips"],["Where does the area vanish?","The two columns align","r² = 2","Then T x = r x"],["Could a fraction work?","A fraction p/q in lowest terms would give","p² = 2q²","First p must be even. Then q must be even too."],["Two invariant lines","T maps each line to itself","r = ±√2","Every iterate stays there"],["Rational probes","1,   3/2,   7/5,   17/12","D = ±1/q²","Watch the angle shrink"],["A vertical target","A x + B T x = (0, 1)","B = 1 / D","At 17/12 the magnitude is 144"],["What did the tests miss?","Every single rational probe succeeds","sup abs(B) = ∞","No common bound for the vertical target"],["On a Hilbert space","Use arbitrary finite mixtures","x,   T x,   T² x,   …","Allow limits in norm"],["An unreachable target","Take the closure of the span of the iterates","T M ⊆ M","Boundedness carries invariance through the limit"],["The proposed construction","Claude / Anthropic, 2026   •   unconfirmed claim","Every nonzero x must be cyclic","A positive overlap would rule out a silent pair"],["Test the cost yourself","Change the denominator in the lab","q → p + q","How fast does the required gain grow?"]]
def frame(t):
    global D
    im=Image.new('RGB',(1280,720),bg);D=ImageDraw.Draw(im)
    i=int(t//7);s=t%7;v=smooth(s/6)
    if i>=16:
        txt(640,185,title,50,ice,'t')
        txt(640,286,'Yuqi Meng    /    '+code+'    /    Exposition v1.0.0',30,mint,'b')
        txt(640,389,credits,25)
        txt(640,440,'ChatGPT generated the lesson and code. Synthetic narration.',26,mist)
        txt(640,527,'Essay.pdf     •     Lab.html     •     Lesson.lean',28,gold)
        return im
    txt(63,46,code+'    /    '+title.upper(),20,mint,'b','lm')
    txt(1215,46,f'{i+1:02}  /  16',20,mist,'b','rm')
    txt(63,109,screen[i][0],47,ice,'t','lm')
    line(63,156,1217,156)
    def dot(x,y,c,r=7):D.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def card():
        a,b,c=screen[i][1:]
        txt(640,238,a,32,mist);txt(640,353,b,43,gold);txt(640,475,c,28,mint,'b')
    def side():
        a,b,c=screen[i][1:]
        txt(910,254,a,29,mist);txt(910,358,b,35,gold);txt(910,467,c,25,mint,'b')
    if i in (1,3,4,5,6,8,9,10):
        line(78,365,586,365);line(330,173,330,561)
        def arrow(a,b,col,width):
            x,y=330+78*a,365-78*b
            line(330,365,x,y,col,width);dot(x,y,col)
        if i==1:
            for j in range(-10,11):
                a=math.atan(j/4)
                if j+10<=22*v:arrow(2*math.cos(a),2*math.sin(a),mint,2)
        elif i==8:
            for m,col in [(1,mint),(-1,gold)]:
                line(209,365+171*m,451,365-171*m,col,4)
                arrow(v,v*m*math.sqrt(2),ice,4)
        else:
            r={3:1,4:1,5:1.5,6:1.5+(math.sqrt(2)-1.5)*v,9:[1,1.5,1.4,17/12][min(3,int(s/1.75))],10:17/12}[i]
            D.polygon([(330,365),(408,365-78*r),(330+78*r,209)],fill='#3c526e')
            arrow(1,r,mint,6);arrow(r,2,gold,4)
            if i==10:arrow(0,1,ice,4)
        side()
    else:card()
    line(63,595,1217,595);line(63,595,63+1154*t/112,595,mint,3)
    lines=['']
    for word in rows[i].split():
        if face('r',28).getlength(lines[-1]+' '+word)>1146: lines.append('')
        lines[-1]=(lines[-1]+' '+word).strip()
    assert len(lines)<=2,lines
    for j,z in enumerate(lines):txt(640,654-(len(lines)-1)*18+j*37,z,28,ice,'r')
    return im
def stamp(n):return '00:%02d:%02d.000'%(n//60,n%60)
Path('Film.en.vtt').write_text('WEBVTT\n\n'+''.join(stamp(7*i)+' --> '+stamp(7*i+7)+'\n'+s+'\n\n' for i,s in enumerate(rows)))
for i in range(17):frame(i*7+4)
args=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-']
if len(sys.argv)>1:
    for f in Path(sys.argv[1]).read_text().splitlines():args+=['-i',f]
    args+=['-filter_complex','[1:a][2:a]concat=n=2:v=0:a=1,apad=whole_dur=119[a]','-map','0:v','-map','[a]','-c:a','aac','-b:a','96k','-ac','1']
p=sp.Popen(args+['-threads','4','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart','-t','119','Film.mp4'],stdin=sp.PIPE)
for i in range(119*12):p.stdin.write(frame(i/12).tobytes())
p.stdin.close()
if p.wait():raise SystemExit(1)
