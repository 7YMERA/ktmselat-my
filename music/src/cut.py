"""Cut one long ElevenLabs take into the clips in music/voice/.
python3 cut.py take.mp3 name@start-end [name@start-end ...]   (seconds, trimmed to the sound by itself)"""
import os, subprocess, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'voice')
for q in sys.argv[2:]:
    n, t = q.split('@'); a, b = t.split('-'); f = os.path.join(OUT, n + '.mp3'); L = float(b) - float(a)
    trim = 'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.04'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', a, '-t', str(L), '-i', sys.argv[1], '-af', f'{trim},areverse,{trim},areverse,apad=pad_dur=0.15,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.02', '-ar', '32000', '-ac', '1', '-b:a', '64k', f], check=True)
