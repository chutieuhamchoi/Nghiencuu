import numpy as np, soundfile as sf, json
mix,sr=sf.read('mix48.wav',dtype='float64')
SRC={k:sf.read(f'src/{k}.wav',dtype='float64')[0] for k in ['BGM-WON-002_tat-hypothetical_loop','BGM-RES-002_tat-verdict','BGM-THM-001_the-alien-trail-signature_12s']}
B05,B04,M01='BGM-WON-002_tat-hypothetical_loop','BGM-RES-002_tat-verdict','BGM-THM-001_the-alien-trail-signature_12s'
jobs=[('M1a',B05,103.0,107.0,-3,lambda t:t-30.2),('M1b',B05,230.0,234.0,-3,lambda t:t-129.2),('M1c',B05,275.0,282.0,-3,lambda t:t-248.34),
      ('M3',B04,600.0,604.0,-3,lambda t:t-573.1),('M4',M01,736.8,744.2,-2,lambda t:t-736.8)]
out=mix.copy(); report=[]
def refseg(src,f0,n):
    i=int(round(f0*sr)); r=np.zeros((n,2))
    if i<0: return r
    seg=src[i:i+n]; r[:len(seg)]=seg; return r
for name,k,a,b,dB,f in jobs:
    src=SRC[k]
    # refine lag over long region
    A=max(a-6,0); Bn=min(b+6,len(mix)/sr)
    if name=='M4': A=a; Bn=min(b+3,748.0)
    seg=mix[int(A*sr):int(Bn*sr)]; best=(-1,0)
    for lag in range(-60,61):
        r=refseg(src,f(A)+lag/sr,len(seg))
        c=np.sum(seg*r)/(np.linalg.norm(seg)*np.linalg.norm(r)+1e-12)
        if c>best[0]: best=(c,lag)
    corr,lag=best
    # gain per channel, 3 s windows, hop 0.5 s
    lo=a-0.5; hi=b+0.5; ts=np.arange(lo,hi,0.5); G=[]
    for t in ts:
        w0=max(t-1.5,A if name=='M4' else 0); w1=t+1.5
        s=mix[int(w0*sr):int(w1*sr)]; r=refseg(src,f(w0)+lag/sr,len(s))
        g=[np.dot(s[:,c],r[:,c])/(np.dot(r[:,c],r[:,c])+1e-12) for c in range(2)]
        G.append(g)
    G=np.clip(np.array(G),0,None)
    # envelope of correction scale
    n0=int((a-0.3)*sr); n1=int((b+0.3)*sr) if name!='M4' else int((b+0.3)*sr)
    if name=='M4': n0=int(a*sr)  # M01 starts here; apply from start
    t=np.arange(n0,n1)/sr
    target=10**(dB/20)
    env=np.ones_like(t)
    ramp=0.3
    up=(t<a); dn=(t>b)
    env_s=np.where(up,1-(1-target)*0.5*(1-np.cos(np.pi*np.clip((t-(a-ramp))/ramp,0,1))),target)
    env_s=np.where(dn,target+(1-target)*0.5*(1-np.cos(np.pi*np.clip((t-b)/ramp,0,1))),env_s)
    if name=='M4': env_s=np.where(t<a,1,env_s); env_s=np.where((t>=a)&(t<=b),target,env_s)
    gi=np.stack([np.interp(t,ts,G[:,c]) for c in range(2)],1)
    r=refseg(src,f(n0/sr)+lag/sr,len(t))
    corrsig=((env_s-1)[:,None])*gi*r
    out[n0:n1]+=corrsig
    report.append(dict(job=name,track=k.split('_')[0],start=a,end=b,dB=dB,lag_samples=lag,corr=round(corr,4),gain_dB=[round(20*np.log10(x+1e-9),1) for x in G.mean(0)]))
sf.write('mix_v2.wav',out.astype('float32'),sr,subtype='FLOAT')
json.dump(report,open('report.json','w'),indent=1); print(json.dumps(report,indent=1))
print('max abs',np.abs(out).max())
