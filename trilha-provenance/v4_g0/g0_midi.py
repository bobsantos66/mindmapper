"""G0: sonda de timbre. 5 compassos de xote a 80 BPM (15 s), Re mixolidio. Sanfona (mao direita + esquerda), zabumba, triangulo."""
import mido
TPB=480; BPM=80
mid=mido.MidiFile(ticks_per_beat=TPB)
t0=mido.MidiTrack(); t0.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(BPM))); t0.append(mido.MetaMessage('time_signature',numerator=4,denominator=4)); t0.append(mido.MetaMessage('track_name',name='Provenance G0')); mid.tracks.append(t0)
N={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def P(n):
    a=0;i=1
    while n[i] in '#b': a+=1 if n[i]=='#' else -1; i+=1
    return 12*(int(n[i:])+1)+N[n[0]]+a
def track(name,ch,prog,events):
    tr=mido.MidiTrack(); tr.append(mido.MetaMessage('track_name',name=name))
    if prog is not None: tr.append(mido.Message('program_change',channel=ch,program=prog,time=0))
    ev=[]
    for b,d,p,v in events:
        ev.append((round(b*TPB),1,mido.Message('note_on',channel=ch,note=p,velocity=v))); ev.append((round((b+d)*TPB),0,mido.Message('note_off',channel=ch,note=p,velocity=0)))
    last=0
    for tk,_,m in sorted(ev,key=lambda e:(e[0],e[1])): tr.append(m.copy(time=tk-last)); last=tk
    mid.tracks.append(tr)
# mao direita: tema em colcheias (1 colcheia = 0.5 tempo). compasso = 4 tempos
def line(bar,seq,vel=84):
    b=(bar-1)*4; out=[]
    for n,e in seq:
        out.append((b,e*0.5*0.92,P(n),vel)); b+=e*0.5
    return out
RH=[]
RH+=line(1,[('a4',3),('b4',1),('d5',4)])
RH+=line(2,[('c5',3),('b4',1),('g4',4)])
RH+=line(3,[('d5',3),('e5',1),('g5',4)])
RH+=line(4,[('e5',2),('d5',2),('a4',2),('b4',1),('c#5',1)])
RH+=line(5,[('d5',8)],90)
RH+=[(16-0.25,0.0,0,0)][:0]
track('Sanfona MD',0,21,RH)
LHB={'D':('d2','a2'),'C':('c2','g2'),'G':('g1','d2')}; LHC={'D':['a2','d3','f#3'],'C':['g2','c3','e3'],'G':['g2','b2','d3']}
ch={1:'D',2:'C',3:'G',4:'D',5:'D'}
LH=[]
for bar,c in ch.items():
    for beat in range(4):
        t=(bar-1)*4+beat
        if bar==5 and beat>0: continue
        if beat in (0,2): LH.append((t,0.8,P(LHB[c][0 if beat==0 else 1]),70))
        else:
            for n in LHC[c]: LH.append((t,0.5,P(n),54))
for n in ['d2','a2','d3','f#3','a3']: pass
track('Sanfona ME',1,21,LH)
# percussao (canal 10): zabumba = bumbo (35) "dum" + baqueta (37) "ta"; triangulo = 80 (mudo) / 81 (aberto)
S16=0.25
perc=[]
for bar in range(1,6):
    for cell in (0,2):
        t0b=(bar-1)*4+cell
        if bar==5 and cell==2: continue
        for slot,(note,vel) in {0:(35,100),4:(35,84),3:(37,76),7:(37,70)}.items():
            if slot==7 and cell==2 and bar==5: continue
            tt=t0b+slot*S16*0.5*2/2
            perc.append((t0b+slot*0.25,0.1,note,vel))
        for slot in range(8):
            if slot in (3,7): perc.append((t0b+slot*0.25,0.4,81,70))
            elif slot%2==0: perc.append((t0b+slot*0.25,0.1,80,52))
perc.append((16,0.1,35,100)); perc.append((16,0.5,81,80))
track('Zabumba e Triangulo',9,None,perc)
mid.save('G0_provenance.mid'); print('ok',mid.length,'s')
