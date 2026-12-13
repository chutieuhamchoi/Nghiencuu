# T20 mix v3 = v2 (pre-encode float, mix_v2.wav) + câm 14 tiếng tích lẻ + M2 (T02 −2 dB, fade vào 30 ms).
# Mỗi tiếng tích: tìm vùng mẫu khác 0 trong ±0,12/0,15 s quanh mốc, chỉ câm khi có ≥100 ms im lặng tuyệt đối hai bên.
import numpy as np, soundfile as sf
x,sr=sf.read('mix_v2.wav',dtype='float64'); m=np.abs(x).max(1)
ticks=[24.560,127.935,142.570,164.550,187.575,219.565,327.565,349.930,366.580,385.575,417.565,438.565,619.635,643.575]
for t in ticks:
    a=int((t-0.12)*sr); b=int((t+0.15)*sr); nz=np.where(m[a:b]>1e-6)[0]; s=a+nz[0]; e=a+nz[-1]+1
    if m[s-int(0.1*sr):s].max()<1e-6 and m[e:e+int(0.1*sr)].max()<1e-6: x[s:e]=0
on=next(i for i in range(int(619.85*sr),int(620.0*sr)) if m[i]>1e-4); end=int(620.95*sr)
n=np.arange(end-on)/sr; fade=np.where(n<0.03,0.5*(1-np.cos(np.pi*n/0.03)),1.0)
x[on:end]*=(10**(-2/20)*fade)[:,None]
sf.write('mix_v3.wav',x.astype('float32'),sr,subtype='FLOAT')
# encode: ffmpeg -i mix_v3.wav -c:a libmp3lame -b:a 320k -ar 48000 T20-pilot-mix-v3.mp3
