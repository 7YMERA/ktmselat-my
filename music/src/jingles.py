# One arrival jingle per line, each in an instrument from that place. Our own tunes, not any operator's. Needs fluidsynth and the FluidR3 GM set (MIT).
# KTM Selat's caklempong and gong is synthesised in chime.py. The sape and angklung below are the nearest sampled sounds, not recordings of the real ones.
# python3 jingles.py writes ../jingle/<line>.mp3
import os,subprocess,sys
from compose import Song,note
import compose
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','jingle');os.makedirs(OUT,exist_ok=True)
def play(s,i,t,notes,v=92,d=1.2):
    for b,n in notes: s.n(i,t+b,note(n),d,v)
def kbk():      # plucked like a sape: a drone under a quick five-note climb, with a low drum
    s=Song(132,seed=3);s.inst('a',105,112,52,70);s.inst('b',107,70,80,70);s.inst('g',116,74,64,60)
    play(s,'a',0,[(0,'G4'),(.5,'A4'),(1,'C5'),(1.5,'D5'),(2,'G5'),(2.5,'E5'),(3,'D5'),(3.5,'C5'),(4,'D5'),(4.75,'G5')],104,1.4);play(s,'b',0,[(0,'G3'),(1,'G3'),(2,'G3'),(3,'G3'),(4,'G3')],70,1.6);play(s,'g',0,[(0,'C3'),(2,'C3'),(3.5,'C3'),(4.75,'G2')],88,1);return s
def melaka():   # kroncong: ukulele chops, an accordion answer, a trishaw bell
    s=Song(120,seed=4);s.inst('u',24,96,44,50);s.inst('c',21,80,78,60);s.inst('t',14,46,64,80)
    for b,c in((0,('F4','A4','C5')),(.5,('A4',)),(1,('F4','A4','C5')),(1.5,('C5',)),(2,('E4','G4','C5')),(2.5,('G4',)),(3,('E4','G4','Bb4')),(4,('F4','A4','C5','F5'))): play(s,'u',b,[(0,n) for n in c],88,.7)
    play(s,'c',0,[(.5,'C5'),(1,'F5'),(1.5,'A5'),(2,'G5'),(3,'E5'),(3.5,'G5'),(4,'F5')],78,.95);play(s,'t',0,[(4,'F6'),(4.25,'F6')],60,.6);return s
def ipoh():     # kopitiam: vibraphone and upright bass swing, and a spoon on the cup
    s=Song(138,seed=5);s.inst('v',11,110,72,60);s.inst('b',32,96,60,30);s.inst('c',9,54,40,60)
    play(s,'v',0,[(0,'D5'),(.67,'F5'),(1,'A5'),(1.67,'G5'),(2,'E5'),(2.67,'C5'),(3,'D5'),(4,'A5')],92,1.3);play(s,'v',4,[(0,'F5'),(0,'C5')],72,2.4);play(s,'b',0,[(0,'D2'),(1,'A2'),(2,'G2'),(3,'C2'),(4,'F2')],94,.95);play(s,'c',0,[(1.67,'E7'),(3.67,'E7'),(4,'A7')],70,.4);return s
def elmina():   # a skipping-rope tune on kalimba and whistle
    s=Song(144,seed=6);s.inst('k',108,118,56,60);s.inst('w',78,56,76,60)
    play(s,'k',0,[(0,'G5'),(.5,'E5'),(1,'G5'),(1.5,'E5'),(2,'A5'),(2.5,'G5'),(3,'E5'),(3.5,'D5'),(4,'C5'),(4.5,'E5'),(5,'G5')],100,.9);play(s,'k',0,[(0,'C4'),(2,'F4'),(3,'G4'),(4,'C4')],84,1.4);play(s,'w',0,[(4,'C6'),(4.5,'E6'),(5,'G6')],66,.8);return s
def putrajaya():# shaken bamboo, close to an angklung, over water-like bells
    s=Song(126,seed=7);s.inst('m',12,104,50,80);s.inst('x',10,80,82,90);s.inst('p',88,44,64,80)
    for b,n in((0,'E5'),(1,'G5'),(2,'B5'),(3,'A5'),(4,'E6')):
        for k in range(4): s.n('m',b+k*.125,note(n),.2,96-k*9)
    play(s,'x',0,[(.5,'B5'),(1.5,'E6'),(2.5,'F#6'),(3.5,'E6'),(4,'B6')],72,1.6);play(s,'p',0,[(0,'E3'),(0,'B3'),(0,'G4'),(4,'E4')],70,4);return s
def klang():    # the ride home: three soft electric piano chords
    s=Song(112,seed=8);s.inst('e',4,108,58,60);s.inst('b',33,84,64,30)
    for b,c in((0,('F4','A4','C5','E5')),(1.5,('G4','B4','D5')),(3,('A4','C5','E5','G5','B5'))): play(s,'e',b,[(i*.06,n) for i,n in enumerate(c)],88,1.8)
    play(s,'b',0,[(0,'F2'),(1.5,'G2'),(3,'A2')],88,1.4);return s
if __name__=='__main__':
    for n in sys.argv[1:] or ['kbk','melaka','ipoh','elmina','putrajaya','klang']:
        w=f"{compose.TMP}/j-{n}.wav";m=f"{compose.TMP}/j-{n}.mid";globals()[n]().midi(m)
        subprocess.run(['fluidsynth','-ni','-q','-g','.7','-F',w,'-r','44100',compose.SF,m],check=True)
        subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-t','4.6','-af','afade=t=out:st=3.4:d=1.2,loudnorm=I=-17:TP=-1.5','-ar','44100','-b:a','112k',f'{OUT}/{n}.mp3'],check=True)
