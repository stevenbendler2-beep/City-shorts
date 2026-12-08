import json, sys, re, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
import month
ONES='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
def two(n): return ONES[n] if n<20 else TENS[n//10]+('-'+ONES[n%10] if n%10 else '')
def year(m):
    y=int(m.group()); a,b=divmod(y,100)
    return two(a)+' '+('hundred' if b==0 else ('oh-'+ONES[b] if b<10 else two(b)))
def speak(t): return re.sub(r'\b1[0-9]\d\d\b', year, t)
M=os.path.expanduser('~/.cache/kokoro/')
k=Kokoro(M+'kokoro-v1.0.onnx', M+'voices-v1.0.bin')
want=sys.argv[1].split(',')
for s in month.S:
    if s['slug'] not in want: continue
    sr=24000; chunks=[np.zeros(int(sr*0.35),np.float32)]; timing=[]; t=0.35
    for text,q in s['lines']:
        a,sr=k.create(speak(text), voice='am_michael', speed=1.0, lang='en-us')
        idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-200):idx[-1]+800]; d=len(a)/sr
        timing.append({"text":text,"q":q,"start":t,"end":t+d})
        chunks += [a.astype(np.float32), np.zeros(int(sr*0.5),np.float32)]; t += d+0.5
    chunks.append(np.zeros(int(sr*0.6),np.float32)); audio=np.concatenate(chunks)
    sf.write(f"month/{s['slug']}_voice.wav", audio, sr)
    json.dump({"timing":timing,"total":len(audio)/sr}, open(f"month/{s['slug']}_timing.json",'w'), indent=1)
    print(s['slug'], round(len(audio)/sr,1), flush=True)
