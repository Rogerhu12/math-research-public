"""Prove strict exposure on a full circle using the shared position and normal derivatives."""
from pathlib import Path
import hashlib,json,sys,math
import numpy as np
from flint import arb,ctx
from r940_enclose_a_single_periodic_five_jet_rim_and_the_entire_binormal_caustic_of_its_rolling_centers import ex,hu,hull,unit,mul,sub,der,summul,split,local
ctx.prec=180
def bounds(x):
    return np.array([[np.nextafter(float(a.lower()),-np.inf),np.nextafter(float(a.upper()),np.inf)] for a in x])
def fields(ff,r):
    X=ff[:3];D=[der(a) for a in X];T=unit(D);nn=ff[3:];sp=summul(T,nn)
    N=unit([sub(a,mul(sp,b)) for a,b in zip(nn,T)])
    Y=[sub(a,[r*c for c in b]) for a,b in zip(X,N)]
    return [bounds([t[j] for t in source]) for source,j in ((Y,0),(N,0),(Y,1),(N,1))]
def midjet(a,h):
    vec=[]
    for j in range(3):
        m=len(a)-1
        vec.append([sum(math.comb(m,k)*a[k][i] for k in range(m+1))/(2**m*math.factorial(j)) for i in range(6)])
        a=[[m*(x-y)/h for x,y in zip(v,u)] for u,v in zip(a[:-1],a[1:])]
    return [list(x) for x in zip(*vec)]
def enc(a,b,r):
    h=b[None,:]-a[:,None]
    return np.array([h.min(),h.max()])
def diff(a,b):
    return np.stack([np.nextafter(a[...,0]-b[...,1],-np.inf),np.nextafter(a[...,1]-b[...,0],np.inf)],axis=-1)
def dotbox(a,b):
    p=np.stack([a[...,i]*b[...,j] for i,j in ((0,0),(0,1),(1,0),(1,1))],-1)
    # Each product and sum has at most four rounded operations, with a positive absolute safety allowance.
    e=64*np.finfo(float).eps*(1+np.max(abs(p),-1).sum(-1))
    return np.stack([p.min(-1).sum(-1)-e,p.max(-1).sum(-1)+e],-1)
def group(v,step):
    q=v.reshape(-1,step,3,2);return np.stack([q[:,:,:,0].min(1),q[:,:,:,1].max(1)],-1)
def neighborhood(q):
    z=np.stack([np.roll(q,j,0) for j in [-1,0,1]],1)
    return np.stack([z[:,:,:,0].min(1),z[:,:,:,1].max(1)],-1)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    src=np.load(f);jets=src['shared'];n=len(jets);h=ex(src['period'])/n;r=ex(cfg['radius']);degree=11
    S=[[h**k*math.comb(i,k)/math.prod(range(degree-k+1,degree+1)) for k in range(i+1)] for i in range(6)]
    def coefficients(a,sg):
        return [[sum(S[i][k]*sg**k*ex(a[k,j]) for k in range(i+1)) for j in range(6)] for i in range(6)]
    boxes=[];mid=[]
    for i in range(n):
        C=coefficients(jets[i],1)+coefficients(jets[(i+1)%n],-1)[::-1];pieces=[C]
        for j in range(cfg['subdivisions']):pieces=[y for a in pieces for y in split(a)]
        for a in pieces:
            ww=h/len(pieces);boxes.append(fields(local(a,ww,3),r));mid.append(fields(midjet(a,ww),r)[:2])
    certify(boxes,mid,float(src['period']),cfg,out)

def certify(boxes,mid,period,cfg,out):
    Y,N,Yt,Nt=np.moveaxis(np.array(boxes),1,0);ym,nm=np.moveaxis(np.array(mid),1,0);n=len(Y);cell=period/n
    assert np.isfinite(Y).all() and np.isfinite(Nt).all() and n&(n-1)==0
    # f=(Y_s-Y_t)·N_s. The identities Y'·N=0 give
    # f_s=(Y_s-Y_t)·N'_s and f_t=Y'_t·(N_t-N_s).
    pairs=np.array([[0,0]],int);step=n;levels=[];strict_far=np.inf;local_c=np.inf
    while len(pairs):
        Yg,Ng,Vg,Wg=(group(xx,step) for xx in [Y,N,Yt,Nt])
        I,J=pairs.T;ng=len(Yg);sep=np.minimum((I-J)%ng,(J-I)%ng)
        near_slope=dotbox(neighborhood(Vg),neighborhood(Wg))[:,0]
        near=(sep<=1)&(near_slope[I]>0)
        if near.any():local_c=min(local_c,float(near_slope[I[near]].min()))
        far=dotbox(diff(Yg[I],Yg[J]),Ng[I])[:,0]
        good=(~near)&(far>0)
        if good.any():strict_far=min(strict_far,float(far[good].min()))
        rem=pairs[~(near|good)]
        levels.append([int(step),len(pairs),int(near.sum()),int(good.sum()),len(rem)])
        if step==1:break
        if not len(rem):break
        pairs=(rem[:,None,:]*2+np.array([[[0,0],[0,1],[1,0],[1,1]]])).reshape(-1,2)
        step//=2
    if len(rem):
        I,J=rem.T;fm=dotbox(diff(ym[I],ym[J]),nm[I])[:,0]
        fs=np.max(abs(dotbox(diff(Y[I],Y[J]),Nt[I])),-1)
        ft=np.max(abs(dotbox(Yt[J],diff(N[J],N[I]))),-1)
        lb=fm-(fs+ft)*cell*.500000000001-1e-13
        if (lb>0).any():strict_far=min(strict_far,float(lb[lb>0].min()))
        rem=rem[lb<=0]
    answer=dict(cells=n,levels=levels,unresolved=len(rem),first=rem[:10].tolist(),separated_strict_margin=strict_far,near_integrated_slope=local_c)
    f=out/'whole-periodic-rim-intervals-and-exact-exposure-remainders.npz'
    np.savez_compressed(f,Y=Y,N=N,Yt=Yt,Nt=Nt,ym=ym,nm=nm,remainder=rem,source=cfg['sha'])
    answer['member']=hashlib.sha256(f.read_bytes()).hexdigest();(out/'swept-periodic-rim-two-foot-exposure.json').write_text(json.dumps(answer))
    print(json.dumps(answer),flush=True)
if __name__=='__main__':main()
