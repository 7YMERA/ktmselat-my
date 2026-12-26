# The arrival chime: our own tune, in the sound of a caklempong (small brass kettle gongs) with a deep gong and rebana taps.
# It isn't copied from any operator's jingle. Run: python3 chime.py out.wav
import numpy as np,sys,wave
R=44100;L=int(R*4.6);out=np.zeros((L,2));rng=np.random.default_rng(7);hz=lambda n:440*2**((n-69)/12)
def put(t,x,g,p=0):
    i=int(t*R);x=x[:L-i];out[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);out[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
def pot(n,d=1.5):  # struck brass: a clear note, a slightly sharp octave, and short clangy overtones
    t=np.arange(int(d*R))/R;f=hz(n);x=sum(a*np.exp(-t*k)*np.sin(2*np.pi*f*m*t+ph) for m,a,k,ph in((1,1,3.1,0),(1.004,.45,3.6,1),(2.02,.5,5.5,.4),(2.93,.24,10,.9),(4.18,.16,17,.2),(5.9,.08,30,.7)))
    return x*np.minimum(1,t/.002)+rng.normal(0,.12,len(t))*np.exp(-t*240)
def gong(f=73.4,d=4.2):
    t=np.arange(int(d*R))/R;w=1+.006*np.exp(-t*2);return sum(a*np.exp(-t*k)*np.sin(2*np.pi*f*m*t*w) for m,a,k in((1,1,1.1),(1.007,.6,1.2),(2.01,.45,1.7),(2.76,.2,2.6),(3.9,.1,4)))*np.minimum(1,t/.012)
def tap(f=190):
    t=np.arange(int(.22*R))/R;return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*50))/50))*np.exp(-t*26)+rng.normal(0,.25,len(t))*np.exp(-t*70)
q=.17
# the tune, with the little run-up that caklempong players use, then a held answer
for s,n,g in((0,74,.8),(1,76,.8),(2,78,1),(4,81,1),(5,78,.8),(6,76,.9),(7,78,.85),(8,81,1),(10,86,1.1)): put(.04+s*q,pot(n,2.2 if s==10 else 1.4),.2*g,-.2)
# a second player fills the gaps
for s,n in((1.5,69),(3,74),(3.5,71),(5.5,69),(7.5,71),(9,74),(10,78)): put(.04+s*q,pot(n,1.8),.1,.45)
put(.04,gong(),.11);put(.04+10*q,gong(),.2)
for s,g in((0,1),(3,.5),(4,.8),(6,.5),(7,.5),(8,.9),(10,1)): put(.04+s*q,tap(),.13*g,.1)
n=int(1.1*R);ir=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/R*5.5)[:,None];N=2**int(np.ceil(np.log2(L+n)))
wet=np.fft.irfft(np.fft.rfft(out,N,axis=0)*np.fft.rfft(ir,N,axis=0),N,axis=0)[:L];out+=wet*.012
out*=np.minimum(1,(L-np.arange(L))/R/1.2)[:,None];out*=.82/np.abs(out).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((out*32767).astype('<i2').tobytes())
