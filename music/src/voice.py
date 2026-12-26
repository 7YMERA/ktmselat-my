# The Malay announcements: python3 voice.py <key> "<spoken spelling>" <seed> out.wav
# Voice: Meta's MMS text to speech, Malay (facebook/mms-tts-zlm, CC BY-NC 4.0: non-commercial use, with credit).
# Letters are spelled as they sound, e.g. "selamat datang ke kei ti em selat". voices.json lists what was used for each clip.
# Then: ffmpeg -i out.wav -af "<FX below>" -ar 32000 -ac 1 -b:a 64k ../voice/<key>.mp3
FX="highpass=f=190,equalizer=f=2600:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3,aecho=0.9:0.6:55|120|210:0.16|0.11|0.07,loudnorm=I=-17:TP=-1.5:LRA=7"
if __name__=='__main__':
    import sys,torch,soundfile as sf
    from transformers import VitsModel,AutoTokenizer
    _,k,x,seed,out=sys.argv;N='facebook/mms-tts-zlm';m=VitsModel.from_pretrained(N);t=AutoTokenizer.from_pretrained(N)
    m.speaking_rate=.88;m.noise_scale=.55;m.noise_scale_duration=.5;torch.manual_seed(int(seed))
    with torch.no_grad(): sf.write(out,m(**t(x,return_tensors='pt')).waveform[0].numpy(),m.config.sampling_rate)
