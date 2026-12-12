import os,sys,glob,json,numpy as np
from PIL import Image, ImageFilter
S=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,S)
from imgcore import stats,block,components,upsample
src,out=sys.argv[1],sys.argv[2]
n=int(sys.argv[3]) if len(sys.argv)>3 else 60
size=int(sys.argv[4]) if len(sys.argv)>4 else 800
os.makedirs(out,exist_ok=True)
fs=sorted(glob.glob(os.path.join(src,"f_*.jpg")))
T=len(fs)
def small(f,s=96): return np.asarray(Image.open(f).convert("L").resize((s,s),Image.BILINEAR)).astype(np.float32)
ref=small(fs[0])
best=(1e9,T-1)
for i in range(int(T*0.72),T):
    d=float(np.abs(small(fs[i])-ref).mean())
    if d<best[0]: best=(d,i)
loop=best[1]
idx=[int(round(k*loop/n))%T for k in range(n)]

def band_profile(band):
    med=np.median(band,axis=1)
    sd=band.mean(2).std(axis=1)
    ch=med.max(1)-med.min(1)
    lum=med.mean(1)
    ok=(sd<5.0)&(ch<14)&(lum>150)
    return med,ok

def fill(med,ok,other=None,other_ok=None):
    H=med.shape[0]; y=np.arange(H)
    out=med.copy()
    if ok.sum()>=8:
        for c in range(3): out[:,c]=np.interp(y,y[ok],med[ok,c])
    elif other is not None:
        out=other.copy()
    return out

def norm(a):
    H,W=a.shape[:2]
    b=max(4,int(W*0.05))
    ml,okl=band_profile(a[:,:b]); mr,okr=band_profile(a[:,W-b:])
    bl=fill(ml,okl); br=fill(mr,okr)
    if okl.sum()<8: bl=br.copy()
    if okr.sum()<8: br=bl.copy()
    both_bad=(~okl)&(~okr)
    k=4
    def sm(v):
        p=np.pad(v,((k,k),(0,0)),mode="edge")
        return np.stack([np.median(p[i:i+2*k+1],axis=0) for i in range(v.shape[0])])
    bl=sm(bl); br=sm(br)
    t=(np.arange(W,dtype=np.float32)/(W-1))[None,:,None]
    B=bl[:,None,:]*(1-t)+br[:,None,:]*t
    return np.clip(a/np.maximum(B,1)*255.0*1.02,0,255)

def objmask(N):
    Nb=np.asarray(Image.fromarray(N.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)
    mn,ch,L=stats(Nb)
    sat=ch/np.maximum(Nb.max(2),1.0)
    seeds=(ch>=30)|(L<=110)
    loose=((sat>=0.07)&(ch>=8))|(L<=140)
    s=4
    ll=block(loose.astype(np.uint8),s,"max")>0
    sl=block(seeds.astype(np.float32),s)>0.5
    lab,sizes=components(ll)
    if not sizes: return np.zeros(N.shape[:2],bool)
    ls=lab[sl]; ids,cnt=np.unique(ls[ls>0],return_counts=True)
    if len(ids)==0: return np.zeros(N.shape[:2],bool)
    big=cnt.max(); keep=[int(i) for i,c in zip(ids,cnt) if c>=0.05*big]
    return loose&upsample(np.isin(lab,keep),N.shape[:2],s)

def load(i,maxw=None):
    im=Image.open(fs[i]).convert("RGB")
    if maxw and im.size[0]>maxw:
        im=im.resize((maxw,int(round(im.size[1]*maxw/im.size[0]))),Image.BILINEAR)
    return np.asarray(im).astype(np.float32)

PW=576
ub=None; smalls=[]
for i in idx:
    a=load(i,PW)
    N=norm(a); M=objmask(N)
    ys=np.where(M.any(1))[0]; xs=np.where(M.any(0))[0]
    if len(ys) and len(xs):
        bb=[xs[0],ys[0],xs[-1]+1,ys[-1]+1]
        ub=bb if ub is None else [min(ub[0],bb[0]),min(ub[1],bb[1]),max(ub[2],bb[2]),max(ub[3],bb[3])]
    smalls.append(N)
W,H=Image.open(fs[idx[0]]).size
k=W/float(smalls[0].shape[1])
ub=[v*k for v in ub]
cx=(ub[0]+ub[2])/2; cy=(ub[1]+ub[3])/2
side=max(ub[2]-ub[0],ub[3]-ub[1])*1.14
side=min(side,max(W,H)*1.08)
x0=int(round(cx-side/2)); y0=int(round(cy-side/2)); sd=int(round(side))
def crop(N):
    c=np.full((sd,sd,3),255,np.float32)
    sx0=max(0,x0); sy0=max(0,y0); sx1=min(W,x0+sd); sy1=min(H,y0+sd)
    c[sy0-y0:sy1-y0,sx0-x0:sx1-x0]=N[sy0:sy1,sx0:sx1]
    return Image.fromarray(c.astype(np.uint8)).resize((size,size),Image.LANCZOS)
def final(i):
    a=load(i)
    N=norm(a); M=objmask(N)
    r=max(6,int(W*0.045))
    near=np.asarray(Image.fromarray((M*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255.0
    wk=np.clip(near*12.0,0,1)[...,None]
    return crop(255.0-(255.0-N)*wk)

def shift(a,b):
    h,w=a.shape
    ya,yb,xa,xb=int(h*.25),int(h*.8),int(w*.34),int(w*.66)
    A=a[ya:yb,xa:xb]; A=A-A.mean()
    bestd=(-1e18,0)
    for dx in range(-40,41):
        Bc=b[ya:yb,xa+dx:xb+dx]; Bc=Bc-Bc.mean()
        d=float((A*Bc).sum())
        if d>bestd[0]: bestd=(d,dx)
    return bestd[1]
g=lambda N:np.asarray(Image.fromarray(N.astype(np.uint8)).convert("L").resize((480,480),Image.BILINEAR)).astype(np.float32)
sh=[shift(g(smalls[k_]),g(smalls[k_+1])) for k_ in (0,1,2,3)]
direction=float(np.mean(sh))
order=list(range(n))
flipped=False
force=os.environ.get("SPIN_FLIP")
if (force=="1") or (force is None and direction<0):
    order=[0]+list(range(n-1,0,-1)); flipped=True
q=int(os.environ.get("SPIN_Q","84"))
for j,k_ in enumerate(order):
    final(idx[k_]).save(os.path.join(out,"%02d.webp"%j),"WEBP",quality=q,method=6)
json.dump({"ub":[int(v) for v in ub],"n":n,"size":size,"loop":loop,"total":T,"loopdiff":round(best[0],2),"shift":sh,"flipped":flipped,"src":[W,H]},open(os.path.join(out,"meta.json"),"w"))
print(os.path.basename(out),"loop",loop,"/",T,"diff %.2f"%best[0],"shift",sh,"flipped",flipped,"crop side",sd,"of",W)
