"""Whole directed hard-component prices and an exhaustive first-contact test for one disk."""
import json,sys,math
from pathlib import Path
import numpy as np
from flint import arb,ctx
from numba import njit
ctx.prec=125
S=10**6
R=430000
CP=2.2501
Pterminal=2230000

def sqnorm(x):return np.sum(x*x,axis=-1)
def sqroot_upper(x):return np.sqrt(x.astype(float))+1.
def rounded_div(x,b):return (x+b//2)//b
def ceildiv(x,b):return (x+b-1)//b
def euclidean_upper(x):
    y=np.ceil(np.sqrt(np.maximum(0,sqnorm(x)).astype(float))).astype(np.int64)+1
    assert np.all(y*y>=sqnorm(x))
    return y

def recover(inp,pend=35680,B100=22501):
    a=[]
    for name in sorted(Path(inp).glob("**/enclosed-disk-*.npz")):
        f=np.load(name)
        for i,b in zip(f["theta_index"],f["int_X_N_T_error"]):a.append((int(i),b))
    a.sort(key=lambda x:x[0])
    if [i for i,_ in a]!=list(range(257)):raise ArithmeticError("incomplete angular source cover")
    z=np.stack([b for _,b in a])
    p=z[0,:,0]*625//10
    # Use outward rational bounds rather than rounding centroids for the near-pair chart.
    pp=z[0,:,0];assert np.all(z[:,:,0]==pp) and pp[0]==0 and pp[-1]==pend
    pe=pp*(S//16000) if S%16000==0 else (pp*S+8000)//16000
    dc=np.maximum(np.r_[np.diff(pp),0],np.r_[0,np.diff(pp)])
    dr=ceildiv(dc*S,32000)+1
    phi=ceildiv(22*S,7*1024)+1
    # delta angle pi/1024 is half the angular node separation 2pi/1024.
    hi=pe+dr+1
    ell=ceildiv(1001*dr,1000)+ceildiv(hi*phi,S)+2
    X=rounded_div(z[:,:,1:4],100);N=rounded_div(z[:,:,4:7],100);T=rounded_div(z[:,:,7:10],100)
    sx=ceildiv(z[:,:,10],100)+2;sn=ceildiv(z[:,:,11],100)+2
    E=rounded_div(np.cross(N,T),S)
    # The previously enclosed Ps<3 assertion is checked below directly from the certified source.
    v=np.load(next(Path(inp).rglob("directed-radial-cells.npz")))["V_J_A_K"]
    if np.min(v[:,0])<=1/3 or np.max(v[:,1])>=1.001:raise ArithmeticError("physical angular velocity bounds")
    ex=sx+ell
    en=sn+ceildiv(B100*ell,10000)+1
    et=sn+ceildiv(B100*ell,10000)+3*phi+3
    ee=2*sn+ceildiv(B100*ell,10000)+3*phi+10
    # E_u=-P' T+Pk N, E_s=m N: use the same local derivative bound as for T.
    I=np.arange(1024)
    seg=I//256;theta=np.where(seg%2==0,I%256,256-I%256)
    sign=np.stack((np.where((seg==1)|(seg==2),-1,1),np.where(seg>=2,-1,1),np.ones(len(I),np.int64)),axis=-1)
    # A reflection reverses the material circumferential derivative and hence E alone gets parity.
    normed=[arr[theta]*sign[:,None,:] for arr in (X,N,T)]
    te=E[theta]*sign[:,None,:]*np.where(seg%2!=0,-1,1)[:,None,None]
    er=[a[theta] for a in (ex,en,et,ee)]
    g=[np.broadcast_to(zz,(1024,len(pp))) for zz in (pe,dr)]
    g+=[np.broadcast_to(I[:,None],(1024,len(pp)))]
    arr=np.concatenate((*normed,te,*(a[:,:,None] for a in er+g)),axis=-1).reshape(-1,19)
    return arr,len(pp),z

def price(a,npers,raw):
    x,n=a[:,:3],a[:,3:6];ex,en=a[:,12],a[:,13]
    centres=[x+rounded_div(i*R*n,S) for i in (-1,0,1)]
    ers=[ex+ceildiv(R*en,S)+2,ex,ex+ceildiv(R*en,S)+2]
    h=np.array([0,0,200000],dtype=np.int64)
    top=2*max(euclidean_upper(centres[0]-h)+ers[0])+2*R
    # Integer upper/lower horizontal distance and square roots are verified after rounding.
    vals={}
    for i in (-1,0,1):
        pos=centres[i+1];sq=sqnorm(pos[:,:2]);hi=euclidean_upper(pos[:,:2]);lo=np.maximum(hi-3,0)
        if not np.all(lo*lo<=sq):raise ArithmeticError("horizontal lower")
        for j in (-1,0,1):
            if i==j and i:continue
            d=euclidean_upper(np.stack((np.maximum(0,lo-350000),pos[:,2]+2000000+j*R),axis=-1))-3
            vals[str((i,j))]=int(np.min(d-ers[i+1])-R*(abs(i)+abs(j)))/S
        if i==-1:far=int(np.max(euclidean_upper(np.stack((hi+350000,pos[:,2]+2000000-R),axis=-1))+ers[0]))+2*R
    # Exact horizontal/radial symmetry implies a 2x2 horizontal covariance and one scalar z covariance.
    # Eight equally spaced actual rim markers are closed under the phase shift pi/4.
    ids=(np.arange(8)*128)*npers+npers-1
    v=a[ids,:3]
    w=np.roll(v,-1,axis=0)
    center=v.sum(axis=0);t=8*v-center;m=8*w-center
    G=t.T@m
    D=int(G[0,0])*int(G[1,1])-int(G[0,1])*int(G[1,0])
    if max(abs(int(x)) for x in np.r_[G[:2,2],G[2,:2]])>0:raise ArithmeticError("D2 cancellation")
    nuc=(arb(sum(int(x)**2 for x in G[:2,:2].flat)+2*abs(D))).sqrt()+abs(int(G[2,2]))
    avg=(arb(sum(int(x)**2 for x in t.flat)+sum(int(x)**2 for x in m.flat))-2*nuc)/(8*64*S*S)
    # Use point enclosures for the eight exact nodes. Full cell angular widths are unnecessary here.
    error=(int(raw[:,-1,10].max())/10**8)+3/S
    lower=avg.sqrt()-2*arb(error+1e-12)
    if not lower>arb(129)/100:raise ArithmeticError(("movement bound",str(lower)))
    return dict(inward_donor_diameter_upper=int(top)/S,cross_diameter_upper=far/S,
                complete_receiver_gaps=vals,common_witness_RMS_lower=mathfloor(lower))
def mathfloor(x):
    n=math.floor(math.nextafter(float(x.lower())*1e9,-math.inf))-1
    if not arb(n)/1000000000<x:raise ArithmeticError("output rounding")
    return n/1.e9

def tree(y,err):
    rows=[];ids=[]
    def rec(idx):
        q=len(rows);rows.append(None)
        lo=np.min(y[idx]-err[idx,None],axis=0);hi=np.max(y[idx]+err[idx,None],axis=0)
        if len(idx)<=14:
            l=len(ids);ids.extend(idx);r=len(ids);kind=0
        else:
            axis=np.argmax(hi-lo);mid=len(idx)//2
            z=idx[np.argpartition(y[idx,axis],mid)]
            l=rec(z[:mid]);r=rec(z[mid:]);kind=1
        rows[q]=[*lo,*hi,kind,l,r]
        return q
    rec(np.arange(len(y),dtype=np.int64))
    proof=np.array(ids,dtype=np.int64)
    if not np.array_equal(np.sort(proof),np.arange(len(y))):raise ArithmeticError("non-partition")
    return np.array(rows,np.int64),proof

@njit
def d2(v):return v[0]*v[0]+v[1]*v[1]+v[2]*v[2]
@njit
def rootup(v):
    zz=int(np.sqrt(d2(v)))+2
    assert zz*zz>=d2(v)
    return zz
@njit
def near(a,b):
    dp=abs(a[16]-b[16])+a[17]+b[17]+2
    dphi=abs(a[18]-b[18]);dphi=min(dphi,1024-dphi)+1
    dist=1001*dp//1000+2+((min(a[16]+a[17],b[16]+b[17])+2)*44*dphi)//(7*1024)+2
    pole=(1001*(a[16]+a[17]+b[16]+b[17]+4))//1000+2
    return min(dist,pole)<=205000
@njit
def cannot(a,b,tag):
    if near(a,b):return 1
    d=b[:3]-a[:3];de=a[12]+b[12]
    if tag==0:
        return 2 if d2(d)>de*de else 0
    pa=a[16]+a[17]<Pterminal-1
    pb=b[16]+b[17]<Pterminal-1
    if pa and pb:
        ep=a[13]+b[13]
        if d2(a[3:6]-b[3:6])>ep*ep and d2(a[3:6]+b[3:6])>ep*ep:return 3
    dmag=rootup(d)+de
    for bside in range(2):
        v=a if bside==0 else b
        other=b if bside==0 else a
        for j in range(2):
            if not (pa if bside==0 else pb):continue
            t=v[6+3*j:9+3*j];te=v[14+j]
            dt=np.dot(d.astype(np.float64),t.astype(np.float64))
            # components below 5e6; every integer product and sum lies below 2^53.
            n=float(other[3])*t[0]+float(other[4])*t[1]+float(other[5])*t[2]
            ed=de*S+dmag*te
            en=(other[13]+te)*S+other[13]*te
            low=R*min(0.,n-en)/S;hi=R*max(0.,n+en)/S
            if dt-ed>hi+3 or dt+ed<low-3:return 4
    return 0

@njit
def query(a,src,tar,err,trees,ids,tag,nrad):
    counts=np.zeros(6,np.int64);bad=np.zeros((48,2),np.int64);nbad=0
    for i in range(257*nrad):
        stack=np.empty(96,np.int64);stack[0]=0;sp=1
        rr=err[i]+(2*R if tag else 0)
        while sp:
            sp-=1;k=stack[sp];node=trees[k];dd=0
            for j in range(3):
                t=max(0,node[j]-src[i,j],src[i,j]-node[j+3]);dd+=t*t
            if dd>rr*rr:counts[5]+=1;continue
            if node[6]!=0:
                stack[sp]=node[7];stack[sp+1]=node[8];sp+=2;continue
            for m in range(node[7],node[8]):
                j=ids[m]
                if d2(src[i]-tar[j])>(rr+err[j])**2:
                    counts[5]+=1
                    continue
                c=cannot(a[i],a[j],tag);counts[c]+=1
                if c==0:
                    if nbad<48:bad[nbad,0]=i;bad[nbad,1]=j
                    nbad+=1
    return counts,bad[:min(48,nbad)]

def main(inp,out):
    p=Path(out);p.mkdir(exist_ok=True,parents=True)
    a,nrad,raw=recover(inp)
    if np.max(np.abs(a[:,:12]))>=5000000:raise ArithmeticError("integer dot envelope")
    metrics=price(a,nrad,raw)
    if metrics["inward_donor_diameter_upper"]>=4.3 or metrics["cross_diameter_upper"]>=4.3 or min(metrics["complete_receiver_gaps"].values())<=0:raise ArithmeticError(metrics)
    print("ALL_HARD_AND_MACRO",json.dumps(metrics),flush=True)
    (p/"full-directed-hard-receiver.json").write_text(json.dumps(metrics,indent=2)+"\n")
    out={}
    for tag in (0,1):
        x,n=a[:,:3],a[:,3:6]
        src=x+rounded_div(tag*R*n,S);tar=x-rounded_div(tag*R*n,S)
        err=a[:,12]+ceildiv(tag*R*a[:,13],S)+2
        tr,idx=tree(tar,err);c,bad=query(a,src,tar,err,tr,idx,tag,nrad)
        out[str(tag)]={"counts":c.tolist(),"open_examples":[[a[i,16:].tolist(),a[j,16:].tolist()] for i,j in bad]}
        print("DIRECTED_CONTACT_TEST",tag,json.dumps(out[str(tag)])[:2400],flush=True)
    (p/"first-contact-proof-or-open-cells.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__":main(*sys.argv[1:])
