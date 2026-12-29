# Tu tong hop beat goc bang numpy (khong dung sample cua ai -> khong dinh ban quyen).
# python lam_nhac_goc.py <phonk|house> <dai moi doan s> <so doan> <file.wav>
import sys, numpy as np, wave
kind, SEG, NSEG, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
SR = 44100; rng = np.random.default_rng(7); BARS = 6 if kind == "phonk" else 5
beat = SEG / (BARS * 4); s16 = beat / 4; N = int(SEG * NSEG * SR)
tail = 3 * SR
def buf(): return np.zeros((N + tail, 2))
drum, bass, mel, pad, fx = buf(), buf(), buf(), buf(), buf()
def put(b, t, x, g=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N: return
    x = x[:N + tail - i]; b[i:i+len(x), 0] += x * g * np.sqrt((1 - pan) / 2) * 1.414; b[i:i+len(x), 1] += x * g * np.sqrt((1 + pan) / 2) * 1.414
T = lambda d: np.arange(int(d * SR)) / SR
def filt(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); H = np.ones_like(f)
    if lo: H *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** 6)
    if hi: H *= 1 / np.sqrt(1 + (f / hi) ** 6)
    return np.fft.irfft(X * H, len(x))
def kick(d=.38):
    t = T(d); return np.tanh(2.2 * np.sin(2*np.pi*(48*t + 130/28*(1-np.exp(-28*t)))) * np.exp(-7*t)) * np.minimum(1, (d-t)/.03) + filt(rng.normal(size=len(t)), 2500)*np.exp(-300*t)*.35
def clap():
    t = T(.32); e = sum(np.where(t >= o, np.exp(-(t-o)*k), 0) for o, k in ((0,150),(.011,150),(.023,17)))
    return filt(rng.normal(size=len(t)), 900, 7500) * e * .55 + np.sin(2*np.pi*190*t)*np.exp(-30*t)*.35
def hat(op=False):
    t = T(.26 if op else .07); return filt(rng.normal(size=len(t)), 7500) * np.exp(-t*(14 if op else 65)) * .5
def cow(f, d=.34):
    t = T(d); x = np.sign(np.sin(2*np.pi*f*t)) + np.sign(np.sin(2*np.pi*f*1.482*t)); return np.tanh(filt(x, 350, 4200)*1.4) * np.exp(-9*t) * np.minimum(1, t/.002) * .5
def pluck(f, d=.3):
    t = T(d); x = sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*(6+4*k)) for k in range(1, 9)); return x*np.minimum(1, t/.003)*np.minimum(1,(d-t)/.02)
def sub(f0, f1, d, drive=2.5):
    t = T(d); f = f1 + (f0 - f1)*np.exp(-t*22); ph = 2*np.pi*np.cumsum(f)/SR; x = np.tanh(drive*(np.sin(ph) + .18*np.sin(2*ph)))
    return x * np.minimum(1, t/.004) * np.minimum(1, (d-t)/.03) * np.exp(-1.1*t)
def chord(fs, d):
    t = T(d); x = sum(2*((f*dt*t + p) % 1) - 1 for f in fs for dt, p in ((.996, .1), (1.004, .6), (1, .3)))
    return filt(x, 180, 1300) * np.minimum(1, t/.08) * np.minimum(1, (d-t)/.15) * .1
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
kicks = []
K, CL, H, HO = kick(), clap(), hat(), hat(True)
for s in range(NSEG):
    for b in range(BARS):
        t0 = s*SEG + b*4*beat; last = b == BARS-1; at = lambda i: t0 + i*s16
        drop = last and s < NSEG-1
        if kind == "phonk":
            root = [30, 30, 33, 28, 30, 25][b]                      # Fa# thu
            ks = [0, 6, 10] if b % 2 == 0 else [0, 3, 10, 14]
            if drop: ks = [0, 6]
            for i in ks: put(drum, at(i), K, 1.0); kicks.append(at(i)); put(bass, at(i), sub(hz(root+12)*1.5, hz(root+12), s16*(3.6 if i else 5.6)), .42)
            put(drum, at(8), CL, .85)
            if s == NSEG-1 and b % 2: put(drum, at(15), CL, .4)
            for i in range(0, 16, 2): put(drum, at(i), H, .5 if i % 4 else .75, .25)
            if s >= 1:
                for i in (1, 7, 13): put(drum, at(i), H, .3, -.3)
            if b % 2 or drop:
                for j in range(6): put(drum, at(12) + j*s16*4/6, H, .25 + .07*j, -.2)
            riff = [(0,66),(3,66),(4,69),(6,68),(8,66),(11,64),(12,61),(14,64)] if b % 2 == 0 else [(0,66),(3,66),(4,73),(6,71),(8,69),(10,68),(12,66),(14,61)]
            for i, m in riff:
                put(mel, at(i), cow(hz(m)), .5 if s != 1 else .34, .1)
                if s == NSEG-1: put(mel, at(i), cow(hz(m+12), .2), .16, -.4)
            put(pad, t0, chord([hz(root+24), hz(root+31), hz(root+36+(3 if root in (30,28+5,25) else 4))], 4*beat), .55)
        else:
            root = [33, 33, 29, 31, 28][b]                          # La thu
            for i in range(0, 16, 4):
                if not (drop and i >= 12): put(drum, at(i), K, 1.0); kicks.append(at(i))
            for i in (4, 12): put(drum, at(i), CL, .7)
            for i in range(2, 16, 4): put(drum, at(i), HO, .6, .2)
            for i in range(16): put(drum, at(i), H, .22 + .13*(i % 2), -.25)
            for i, o in ((2,0),(3,0),(6,12),(7,0),(10,0),(11,7),(14,12),(15,10)): put(bass, at(i), sub(hz(root+12+o), hz(root+12+o), s16*.95, 3.2), .40)
            third = 3 if root in (33, 28) else 4
            ch = [root+24, root+24+third, root+31, root+34+(0 if third == 3 else 1)]
            for i in ((0,3,6,10,13) if s != 0 else (0,3,6)): 
                for m in ch: put(mel, at(i), pluck(hz(m+12)), .15, (m % 5 - 2)/5)
            if s >= 2:
                for i, m in ((0,81),(3,79),(6,76),(8,79),(11,81),(14,84)): put(mel, at(i), pluck(hz(m), .22), .2, -.3 if i % 2 else .3)
            put(pad, t0, chord([hz(m) for m in ch], 4*beat), .5)
    if s:                                                           # hit dau doan
        t = T(1.6); put(fx, s*SEG, filt(rng.normal(size=len(t)), 3500)*np.exp(-3.2*t), .3)
    if s < NSEG-1:                                                  # riser vao doan moi
        d = 4*beat; t = T(d); put(fx, (s+1)*SEG - d, filt(rng.normal(size=len(t)), 1800, 9000)*(t/d)**2.5, .28)
env = np.ones(N + tail)
for k in kicks:
    i = int(k*SR); t = T(.2); seg = 1 - .65*np.exp(-t*16); env[i:i+len(seg)] = np.minimum(env[i:i+len(seg)], seg[:len(env)-i])
def rev(b, d=1.3, g=.2):
    t = T(d); L = len(b) + len(t); r = np.zeros_like(b)
    for c in (0, 1):
        ir = filt(rng.normal(size=len(t)), 300, 6000)*np.exp(-5*t); ir /= np.sqrt((ir**2).sum())
        r[:, c] = np.fft.irfft(np.fft.rfft(b[:, c], L)*np.fft.rfft(ir, L), L)[:len(b)]
    return b + r*g
e = env[:, None]
mix = rev(drum, .5, .06) + bass*(e if kind == "house" else 1) + rev(mel)*(.35+.65*e) + rev(pad)*e + rev(fx)*e
mix = np.tanh(mix[:N]*.9); mix /= np.abs(mix).max()/.92
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype("<i2").tobytes())
print(out, "BPM %.1f" % (60/beat), "%.2fs" % (N/SR))
