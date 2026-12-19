"""G1: trilha Provenance ~72 s. xote 80 BPM (compasso=3 s). Arco: abertura solo -> ritmo -> vale -> modulacao Re->Mi -> climax -> espelho."""
import mido
TPB=480; BPM=80
mid=mido.MidiFile(ticks_per_beat=TPB)
t0=mido.MidiTrack(); t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM))); t0.append(mido.MetaMessage('time_signature',numerator=4,denominator=4)); mid.tracks.append(t0)
N={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def P(n):
    a=0;i=1
    while n[i] in '#b': a+=1 if n[i]=='#' else -1; i+=1
    return 12*(int(n[i:])+1)+N[n[0]]+a
def bar(n): return (n-1)*4
def mk(name,ch,prog):
    return dict(name=name,ch=ch,prog=prog,ev=[])
def add(t,b,d,p,v): t['ev'].append((b,d,p,max(1,min(127,int(v)))))
def save(t):
    tr=mido.MidiTrack(); tr.append(mido.MetaMessage('track_name',name=t['name']))
    if t['prog'] is not None: tr.append(mido.Message('program_change',channel=t['ch'],program=t['prog'],time=0))
    ev=[]
    for b,d,p,v in t['ev']:
        ev.append((round(b*TPB),1,mido.Message('note_on',channel=t['ch'],note=p,velocity=v)));ev.append((round((b+d)*TPB),0,mido.Message('note_off',channel=t['ch'],note=p,velocity=0)))
    last=0
    for tk,_,m in sorted(ev,key=lambda e:(e[0],e[1])): tr.append(m.copy(time=tk-last)); last=tk
    mid.tracks.append(tr)
SC=[0,2,4,5,7,9,10]  # Re mixolidio pcs (D=2): usa 2,4,6,7,9,11,0
DM={2,4,6,7,9,11,0}
def third_below(p,scale):
    q=p;c=0
    while c<2:
        q-=1
        if q%12 in scale: c+=1
    return q
CH={'D':('d2','a2','d3','f#3','a3'),'C':('c2','g2','c3','e3','g3'),'G':('g1','d2','g2','b2','d3'),'Bb':('bb1','f2','bb2','d3','f3'),
    'A':('a1','e2','a2','c#3','e3'),'B':('b1','f#2','b2','d#3','f#3'),'E':('e2','b2','e3','g#3','b3')}
SM=mk('Sanfona melodia',0,21); SL=mk('Sanfona mao esquerda',1,21); STR=mk('Cordas',2,48); VC=mk('Violoncelo',3,42); HN=mk('Trompas',4,60); TP=mk('Tímpanos',5,47); PC=mk('Zabumba e Triangulo',9,None)
def mel(b0,notes,vel,third=False,scale=DM):
    for s,d,n in notes:
        add(SM,b0+s,d*0.93,P(n),vel)
        if third: add(SM,b0+s,d*0.93,third_below(P(n),scale),vel-14)
def lh(b,chord,mode,vel):
    r,f,*_=[P(x) for x in CH[chord]]; ch=[P(x) for x in CH[chord][2:]]
    if mode=='solo': add(SL,b,2.0,r,vel)
    elif mode=='hold':
        for n in ch[:2]: add(SL,b,3.8,n,vel)
    else:
        add(SL,b,0.8,r,vel); add(SL,b+2,0.8,f,vel)
        for beat in (1,3):
            for n in ch[:3]: add(SL,b+beat,0.5,n,vel-16)
def pad(b,chord,d,vel,tr=STR,up=12):
    for n in CH[chord][2:]: add(tr,b,d,P(n)+up,vel)
def perc(b,vel,tri=True):
    for cell in (0,2):
        t=b+cell
        for slot,(note,v) in {0:(35,vel),4:(35,vel-16),3:(37,vel-24),7:(37,vel-30)}.items(): add(PC,t+slot*0.25,0.1,note,v)
        for slot in range(8):
            if tri:
                if slot in (3,7): add(PC,t+slot*0.25,0.4,81,vel-30)
                elif slot%2==0: add(PC,t+slot*0.25,0.1,80,vel-45)
A=[ [(0,1.5,'a4'),(1.5,.5,'b4'),(2,2,'d5')],[(0,1.5,'c5'),(1.5,.5,'b4'),(2,2,'g4')],
    [(0,1,'a4'),(1,1,'d5'),(2,1.5,'e5'),(3.5,.5,'d5')],[(0,1.5,'c5'),(1.5,.5,'a4'),(2,2,'d5')],
    [(0,1.5,'e5'),(1.5,.5,'d5'),(2,2,'b4')],[(0,4,'a4')] ]
ACH=['D','C','G','D','G','D']
for i,(m,c) in enumerate(zip(A,ACH)):
    b=bar(1+i); mel(b,m,62+i*2); lh(b,c,'solo',44+i*2)
pad(bar(5),'G',8,34)  # cordas entram suaves no fim da abertura
B=[ [(0,1,'d5'),(1,1,'f#5'),(2,2,'a5')],[(0,1.5,'g5'),(1.5,.5,'f#5'),(2,2,'d5')],
    [(0,1.5,'b5'),(1.5,.5,'a5'),(2,2,'g5')],[(0,1,'f#5'),(1,1,'e5'),(2,2,'d5')],
    [(0,1.5,'d5'),(1.5,.5,'c5'),(2,2,'a4')],[(0,2,'bb4'),(2,2,'a4')] ]
BCH=['D','C','G','D','C','Bb']
for i,(m,c) in enumerate(zip(B,BCH)):
    b=bar(7+i); mel(b,m,80+i*2,third=True); lh(b,c,'full',70); perc(b,76+i*2)
    pad(b,c,4,48+i*2); add(VC,b,2,P(CH[c][1])+12,60); add(VC,b+2,2,P(CH[c][2]),58)
# vale (13-14)
mel(bar(13),[(0,4,'d5')],50); lh(bar(13),'D','hold',38); pad(bar(13),'D',12,30)
mel(bar(14),[(0,3,'a4')],46); lh(bar(14),'D','hold',34)
# subida (15)
for k in range(8): add(SM,bar(15)+k*0.5,0.45,P('a4'),50+k*6)
lh(bar(15),'A','hold',44); pad(bar(15),'A',4,45)
for k in range(8): add(TP,bar(15)+2+k*0.25,0.24,P('e2'),40+k*8)
add(TP,bar(16),2,P('e2'),115)
# climax em Mi (16-20)
C=[ [(0,1,'e5'),(1,1,'g#5'),(2,2,'b5')],[(0,1.5,'a5'),(1.5,.5,'g#5'),(2,2,'e5')],
    [(0,1.5,'c#6'),(1.5,.5,'b5'),(2,2,'a5')],[(0,1,'g#5'),(1,1,'f#5'),(2,2,'e5')],
    [(0,1,'b5'),(1,1,'a5'),(2,1,'g#5'),(3,1,'f#5')] ]
EM={4,6,8,9,11,1,3}  # Mi mixolidio ~ usa Mi maior/mixolidio
CCH=['E','D','A','E','B']
for i,(m,c) in enumerate(zip(C,CCH)):
    b=bar(16+i); mel(b,m,100+i,third=True,scale={4,6,8,9,11,1,3,2,7})
    lh(b,c,'full',90); perc(b,104); pad(b,c,4,92); pad(b,c,4,80,HN,0)
    add(VC,b,2,P(CH[c][0])+12,95); add(VC,b+2,2,P(CH[c][1])+12,92)
add(TP,bar(16),0.5,P('e2'),120); add(TP,bar(20),0.5,P('b1'),110)
# espelho (21-24)
for i,(m,c) in enumerate(zip([A[0],A[1],[(0,4,'a4')],[(0,4,'d5')]],['D','C','G','D'])):
    b=bar(21+i); mel(b,m,58-i*4); lh(b,c,'solo' if i<3 else 'hold',40-i*3)
pad(bar(21),'D',6,36); pad(bar(23),'G',12,30)
for n in CH['D'][2:]: add(STR,bar(24),5.0,P(n)+12,28)
for t in (SM,SL,STR,VC,HN,TP): save(t)
save(PC)
mid.save('G1_provenance.mid'); print('ok',round(mid.length,1),'s')
