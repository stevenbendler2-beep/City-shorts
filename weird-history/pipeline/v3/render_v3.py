"""Weird-history Short v3: book-cover opener, punch-in + boom, midway hook line, stronger pans,
key words highlighted in captions."""
import sys, json, os, subprocess, math, re
import numpy as np, soundfile as sf, cairo
from PIL import Image, ImageFilter, ImageEnhance
sys.path.insert(0, '/home/claude/wh/cover')
from draw import text, text_width, rrect, glow, clamp, ease_out_back
import cover as C, v3

W, H, FPS, XF = 1080, 1920, 30, 0.6
COVER_HOLD, COVER_FADE = 0.85, 0.45          # cover fully visible, then dissolve
slug = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else 'full'
S = {s['slug']: s for s in v3.S}[slug]
PH = f"/home/claude/city-shorts/photos/wh-{slug}"
tm = json.load(open(f'v3out/{slug}_timing.json')); timing = tm['timing']
END = 2.6; TOTAL = tm['total'] + END
ACCENT = (1, 0.82, 0.18)

cv = S['cover']; cpath = f'v3out/{slug}_cover.png'
C.make(cv['photo'], 'WEIRD HISTORY', cv['line1'], cv['big'], cv['tagline'], cpath, focus=cv.get('focus', 0.5))
COVER = np.asarray(Image.open(cpath).convert('RGB'))

cache = {}
def prep(fn):
    if fn in cache: return cache[fn]
    im = Image.open(os.path.join(PH, fn)).convert('RGB'); a = im.width/im.height
    s = max(W/im.width, H/im.height)
    bg = im.resize((int(im.width*s)+2, int(im.height*s)+2)).crop((0, 0, W, H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.45)
    if a < 0.85:
        md = 'cover'; th = int(H*1.18); tw = int(th*a)
        if tw < W*1.18: tw = int(W*1.18); th = int(tw/a)
    else:
        md = 'frame'; th = 1060; tw = int(th*a)
        if tw < 1240: tw = 1240; th = int(tw/a)
        if th > 1250: th = 1250; tw = int(th*a)
    big = im.resize((int(tw*1.15), int(th*1.15)), Image.LANCZOS)
    cache[fn] = (md, np.asarray(bg), big, tw, th); return cache[fn]

def photo_frame(fn, p, flip):
    md, bg, big, tw, th = prep(fn)
    z = 1.0 + 0.12*p                                   # stronger push-in
    out = Image.fromarray(bg.copy())
    vw, vh = (W, H) if md == 'cover' else (W, th)
    cw = min(vw/z*(big.width/(tw*1.15)), big.width); ch = min(vh/z*(big.height/(th*1.15)), big.height)
    maxx, maxy = big.width-cw, big.height-ch
    fx = p if flip else 1-p
    x0 = maxx*(0.05 + 0.9*fx) if maxx > 0 else 0       # wider pan across the photo
    y0 = maxy*(0.3 + 0.2*p)
    crop = big.crop((int(x0), int(y0), int(x0+cw), int(y0+ch))).resize((vw, vh), Image.BILINEAR)
    out.paste(crop, (0, 0) if md == 'cover' else (0, 860-vh//2))
    return np.asarray(out)

wins = []
for i, seg in enumerate(timing):
    st = 0 if i == 0 else seg['start']-0.35
    en = timing[i+1]['start']-0.35 if i+1 < len(timing) else TOTAL
    wins.append((st, en))

# key words: numbers, proper nouns, else the longest word
NUMW = set('one two three four five six seven eight nine ten eleven twelve twenty thirty forty fifty hundred thousand million billion first'.split())
def keywords(line):
    ws = re.findall(r"[A-Za-z0-9'\-]+", line); out = set()
    for i, w in enumerate(ws):
        lw = w.lower().strip("'")
        if re.search(r'\d', w) or lw in NUMW: out.add(w.upper())
        elif i > 0 and w[0].isupper() and lw not in ('i',): out.add(w.upper())
    if not out:
        stop = set('because through during another started people their about there which would could should'.split())
        cand = [w for w in ws if len(w) >= 6 and w.lower() not in stop]
        if cand: out.add(max(cand, key=len).upper())
    return out
chunks = []
for seg in timing:
    kw = keywords(seg['text']); words = seg['text'].split(); groups, cur = [], []
    for w_ in words:
        cur.append(w_)
        if len(' '.join(cur)) >= 11 or len(cur) == 3 or re.search(r'[.,!?]$', w_): groups.append(cur); cur = []
    if cur: groups.append(cur)
    tot = sum(len(' '.join(g))+1 for g in groups); t0 = seg['start']; dur = seg['end']-seg['start']
    for g in groups:
        d = dur*(len(' '.join(g))+1)/tot
        chunks.append((t0, t0+d, [w.upper().strip('.,!?') for w in g], kw)); t0 += d

LOGO = cairo.ImageSurface.create_from_png('logo.png')
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
buf = np.ndarray((H, W, 4), np.uint8, buffer=surf.get_data())

def base(t):
    i = max(k for k, w_ in enumerate(wins) if w_[0] <= t)
    st, en = wins[i]; p = clamp((t-st)/(en-st))
    img = photo_frame(timing[i]['q'], p, i % 2 == 0)
    if i > 0 and t-st < XF:
        a = (t-st)/XF; pst, pen = wins[i-1]
        prev = photo_frame(timing[i-1]['q'], clamp((t-pst)/(pen-pst)), (i-1) % 2 == 0)
        img = (img.astype(np.float32)*a + prev.astype(np.float32)*(1-a)).astype(np.uint8)
    return img

def cover_frame(t):
    k = 1 - (1-clamp(t/0.35))**3                        # punch-in: 1.14 -> 1.0
    z = 1.14 - 0.14*k
    if z > 1.001:
        im = Image.fromarray(COVER); cw, ch = int(W/z), int(H/z)
        im = im.crop(((W-cw)//2, (H-ch)//2, (W-cw)//2+cw, (H-ch)//2+ch)).resize((W, H), Image.BILINEAR)
        return np.asarray(im)
    return COVER

def put_caption(ctx, words, kw, t, a_):
    k = ease_out_back(clamp((t-a_)/0.12)); size = 92; s_ = ' '.join(words)
    while text_width(ctx, s_, size) > 940: size -= 4
    sp = text_width(ctx, ' ', size); total = text_width(ctx, s_, size)
    ctx.save(); ctx.translate(W/2, 1470); ctx.scale(0.8+0.2*k, 0.8+0.2*k)
    x = -total/2
    for w in words:
        ww = text_width(ctx, w, size)
        col = '#ffd22e' if w in kw else '#ffffff'
        text(ctx, w, x+ww/2, 0, size, col, '#000000', 16); x += ww+sp
    ctx.restore()

def frame(t):
    if t < COVER_HOLD + COVER_FADE:
        cimg = cover_frame(t)
        if t < COVER_HOLD: img = cimg
        else:
            a = (t-COVER_HOLD)/COVER_FADE
            img = (base(t).astype(np.float32)*a + cimg.astype(np.float32)*(1-a)).astype(np.uint8)
    else:
        img = base(min(t, tm['total']))
    buf[:, :, 0] = img[:, :, 2]; buf[:, :, 1] = img[:, :, 1]; buf[:, :, 2] = img[:, :, 0]; buf[:, :, 3] = 255
    surf.mark_dirty(); ctx = cairo.Context(surf)
    if t < 0.1:                                         # flash on the first frames
        ctx.set_source_rgba(1, 1, 1, 0.7*(1-t/0.1)); ctx.paint()
    if t >= COVER_HOLD:
        g = cairo.LinearGradient(0, 1250, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        ctx.set_source(g); ctx.rectangle(0, 1250, W, H-1250); ctx.fill()
    if COVER_HOLD + COVER_FADE <= t < tm['total']:
        for a_, b_, ws, kw in chunks:
            if a_ <= t < b_: put_caption(ctx, ws, kw, t, a_); break
    t0 = tm['total']
    if t >= t0-0.2:
        # end page: the story's cover, dimmed, with the subscribe badge on top
        a = clamp((t-t0+0.2)/0.4)
        cs = cairo.ImageSurface.create_from_png(cpath)
        ctx.save(); ctx.set_source_surface(cs, 0, 0); ctx.paint_with_alpha(a); ctx.restore()
        g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgba(0, 0, 0, 0, 0.6*a); g.add_color_stop_rgba(0.75, 0, 0, 0, 0.5*a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 900); ctx.fill()
        k = ease_out_back(clamp((t-t0)/0.45))
        if k > 0.03:
            ctx.save(); ctx.translate(W/2, 430); ctx.scale(k*0.75, k*0.75)
            glow(ctx, 0, 0, 380, '#ffffff', 0.15)
            ctx.set_source_rgba(1, 1, 1, 1); ctx.arc(0, 0, 242, 0, 2*math.pi); ctx.fill()
            sc = 470/600; ctx.scale(sc, sc); ctx.arc(0, 0, 300, 0, 2*math.pi); ctx.clip()
            ctx.set_source_surface(LOGO, -300, -300); ctx.paint(); ctx.restore()
        text(ctx, 'Subscribe for more', W/2, 680, 86, '#ffffff', '#000000', 8, alpha=a)
        text(ctx, '@Slideeevibessss', W/2, 780, 58, '#ffd22e', '#000000', 6, alpha=a)
    surf.flush(); return surf

if mode.startswith('frames'):
    for ts in mode.split(':')[1].split(','):
        frame(float(ts)).write_to_png(f'v3out/prev_{slug}_{ts}.png')
    sys.exit()

# ---- audio: music bed + voice + boom ----
src = open('render.py').read(); exec(src[src.index('def music'):src.index('m, sr = music')])
m, sr = music('ominous', TOTAL)
rng = np.random.default_rng(7)
def boom():
    n = int(1.2*sr); x = np.arange(n)/sr
    f = 70*np.exp(-x*2.5)+38
    s = np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*3.2)
    nz = rng.standard_normal(n)*np.exp(-x*18)*0.35
    return (s+nz)*0.55
mix = m.copy()
def add(sig, at):
    a = int(at*sr); b = min(len(mix), a+len(sig)); mix[a:b] += sig[:b-a]
add(boom(), 0.0)
v, vsr = sf.read(f'v3out/{slug}_voice.wav')
vi = np.interp(np.arange(int(len(v)*sr/vsr))/sr, np.arange(len(v))/vsr, v)
mix[:len(vi)] += vi*0.95; mix /= max(1, np.max(np.abs(mix))/0.98)
sf.write(f'v3out/{slug}_mix.wav', mix, sr)
tmp = f'v3out/{slug}.tmp.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', f'v3out/{slug}_mix.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                      '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', tmp],
                     stdin=subprocess.PIPE)
for i in range(int(TOTAL*FPS)): p.stdin.write(bytes(frame(i/FPS).get_data()))
p.stdin.close()
if p.wait() == 0: os.rename(tmp, f'v3out/{slug}.mp4'); print('done', slug, round(TOTAL, 1))
