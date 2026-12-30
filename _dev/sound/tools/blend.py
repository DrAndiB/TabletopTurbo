"""Lay recordings over each other before a loop is cut: python -E tools/blend.py OUT.wav SECONDS IN.mp3@START[,db=-3][,drive=4][,hp=150][,lp=2500][,rate=1.1] ...
drive bends a hum so that it buzzes (a mains hum is nearly all bass, which a phone does not play); each layer is levelled before `db`."""
import os, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
SR = 44100; out, sec = sys.argv[1], float(sys.argv[2]); y = np.zeros(int(sec * SR))
for a in sys.argv[3:]:
    p, *o = a.split(','); p, at = p.rsplit('@', 1); o = {k: float(v) for k, v in (q.split('=') for q in o)}; r = o.get('rate', 1)
    x = np.frombuffer(subprocess.run([os.environ.get('FFMPEG', 'ffmpeg'), '-v', 'error', '-ss', at, '-t', str(sec * r + .2), '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
    x = np.interp(np.arange(len(y)) * r, np.arange(len(x)), x); x /= np.sqrt(np.mean(x ** 2)) + 1e-9
    if 'drive' in o: x = np.tanh(x * o['drive'])
    for k, kind in (('hp', 'highpass'), ('lp', 'lowpass')):
        if k in o: x = sosfiltfilt(butter(2, o[k], kind, fs=SR, output='sos'), x)
    y += x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 10 ** (o.get('db', 0) / 20)
sf.write(out, (y / np.abs(y).max() * .9).astype(np.float32), SR, subtype='FLOAT')
