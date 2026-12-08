import json, sys, re, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import v3
exec(open('tts2.py').read().split("M=os.path")[0].split("import month")[1])
M=os.path.expanduser('~/.cache/kokoro/'); k=Kokoro(M+'kokoro-v1.0.onnx', M+'voices-v1.0.bin')
want=sys.argv[1].split(',')
for s in v3.S:
    if s['slug'] not in want: continue
    sr=24000; chunks=[np.zeros(int(sr*0.25),np.float32)]; timing=[]; t=0.25
    for text,q in s['lines']:
        a,sr=k.create(speak(text), voice='am_michael', speed=1.0, lang='en-us')
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-200):idx[-1]+800]; d=len(a)/sr
        timing.append({"text":text,"q":q,"start":t,"end":t+d})
        chunks += [a.astype(np.float32), np.zeros(int(sr*0.5),np.float32)]; t += d+0.5
    chunks.append(np.zeros(int(sr*0.6),np.float32)); audio=np.concatenate(chunks)
    os.makedirs('v3out',exist_ok=True)
    sf.write(f"v3out/{s['slug']}_voice.wav", audio, sr)
    json.dump({"timing":timing,"total":len(audio)/sr}, open(f"v3out/{s['slug']}_timing.json",'w'), indent=1)
    print(s['slug'], round(len(audio)/sr,1), flush=True)
