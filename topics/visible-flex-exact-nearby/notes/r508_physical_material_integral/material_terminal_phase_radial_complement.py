"""Test two complete P6 material fields on the unrestricted radial complement."""
import argparse, bisect, json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, ballstack
from material_terminal_directed import roots
from material_terminal_directed_rayleigh import wave
from material_terminal_moments import Bank
from material_terminal_phase_row import only, digest
from r596_selected_meridian_adjoint import dot, gauss10
from r596_full_wave_low_adjoints import legendre_transform
from r596_p6_low_adjoint_primitives import flat, connection, response

N=2048
REV=np.array([int(format(i,'011b')[::-1],2) for i in range(N)])
TW=roots(N)
J=np.arange(355)
MASS=np.where(J,.5,1.)
ISHAS=["749ffed55bbed9a74da17842302473f8ce9581bafdac6067acc0643051b196c0","18db9a084fa492196784a5b480639151816ce43e5d79dbee43a81a92a0fa6866","ee298ebb87b16f3ad47eba8c27cb9a1b0bc6e5276a5930bcab5e6e6c7dd1e8d1","aaba0c7317b3509b6c25e760116fd92df17ceb2b16a2aa3dd4406da1d0504960","624d48aae461be53f5d680f6e4a408933a25e33cf83235ee9a77541928a038ef","a172d0918b85eaf6c6845f8897115a65191370e0831649c80bf65acfe1deb81c","c59b7390f3afb11cb15cfb27f8c19150f28a99567447c925ccf062658efa1573","c470728b973576cb5cdb14b74398d0634ec4b20a79f3bfcdbd8d6f8fc214dfca"]

def fft(x, forward):
    y=np.array(x[...,REV],dtype=np.complex128,order="C",copy=True)
    for i in range(1,12):
        n=2**i; w=TW[::N//n][:n//2]
        v=y.reshape((*y.shape[:-1],-1,n))
        left=v[...,:n//2].copy()
        right=v[...,n//2:]*(w.conj() if forward else w)
        v[...,:n//2]=left+right;v[...,n//2:]=left-right
    return y/N if forward else y

def grid(x,odd,one_sided):
    """Inputs are Hermitian half-coefficients or ordinary real sine/cosine amplitudes."""
    c=np.moveaxis(x.c,1,-1); r=np.moveaxis(np.broadcast_to(x.r,x.c.shape),1,-1)
    k=c.shape[-1]; z=np.zeros((*c.shape[:-1],N),complex)
    z[...,:k]=c*(-1j if odd else 1.)
    if odd:z[...,0]=0
    if not one_sided:z[...,1:k]*=.5
    z[...,1-k:]=z[...,1:k][...,::-1].conj()
    # The certified roots have radius <3e-16. Eleven unit-modulus butterfly
    # stages cost less than 3e-12 times the absolute coefficient sum.
    rad=2*np.sum(r+3e-12*np.abs(c),axis=-1,keepdims=True)*(1+1e-10)+1e-190
    return Ball(fft(z,False).real,rad)

def moment(f,odd):
    y=fft(f.c,True)[...,:355]
    val=-y.imag if odd else y.real
    rad=np.mean(np.broadcast_to(f.r,f.c.shape),axis=-1,keepdims=True)
    rad=(rad+3e-12*np.max(abs(f.c),axis=-1,keepdims=True))*(1+1e-10)+1e-188
    return Ball(np.moveaxis(val,-1,1),np.moveaxis(np.broadcast_to(rad,val.shape),-1,1))

def fit(z,x):
    v=Ball(z[-1])
    for a in z[-2::-1]:v=x*v+a
    return v

def core(bank,ib,coeff,local,l,r):
    h=Ball(r)-l; c,p,a=wave(Ball(coeff),-Ball(coeff)*3*J[:,None],local(l,r),h)
    x=local(*bank.rows[ib][0][:2]).at((slice(None),0,0)).at((slice(None),None))
    raw=bank.data(ib)
    syms=[fit(raw[:,k],x).at((slice(None),slice(None),None)) for k in range(4)]
    D,S,G,V=[grid(u,i==1,True) for i,u in enumerate(syms)]
    c,p,a=grid(c,False,False),grid(p,False,False),grid(a,True,False)
    # Real product degree <=708+354. Frequencies >354 cannot alias into the
    # retained rows on this grid, since 2048-(708+354)>354.
    P=-moment(D*p+S*a,False)
    Q=-moment(V*c,False)+moment(S*p+G*a,True)*(3*J[:,None])
    return P,Q

def poly(rule,z):
    return flat(dot(rule,flat(z,(10,710))),(10,355,2))

def primitive(C,V,ds,prev):
    a=V.at(0)*ds/2
    prim=[a+prev,a]+[Ball(np.zeros((355,2))) for _ in range(9)]
    for k in range(1,10):
        w=V.at(k)*ds/(2*(2*k+1))
        prim[k+1]=prim[k+1]+w;prim[k-1]=prim[k-1]-w
    return ballstack([(C.at(k) if k<10 else Ball(0.))-v for k,v in enumerate(prim)]),prev+2*a

def price(root,part,out):
    base=root/'banks'; low=sorted(root.rglob('spline-low-border-*/border.bin'))
    high=sorted(root.rglob('spline-high-border-0-*/border.bin'))+sorted(p for p in root.rglob('spline-border-*/border.bin') if not p.parent.name.startswith('spline-border-0-'))
    paths=list(base.rglob('rows.bin'))
    if (len(paths),len(low),len(high))!=(24,24,24):raise ValueError('incomplete signed bank')
    B=Bank(paths,base/'ritz-clock.json',base/'directional-head.json',None,low,high)
    mf=only(root,'two-sided.json');manifest=json.loads(mf.read_text());sd=mf.parent
    for name,sha in manifest['files'].items():
        if digest(sd/name)!=sha:raise ValueError('different preconditioner response')
    nodes=np.load(sd/'nodes.npy');trace=np.load(sd/'trace-pair.npy',mmap_mode='r')
    inf=only(root,'interiors.npy');raw=json.loads(inf.with_name('part.json').read_text())
    if digest(inf)!=ISHAS[part] or raw['interiorSHA']!=ISHAS[part]:raise ValueError('different two trial fields')
    inner=np.load(inf,mmap_mode='r')
    start,end=raw['first'],raw['end']; ageom=manifest['directPhysicalCoordinates']
    alpha=np.array([[0.,ageom[0]]])
    kappa=np.array([[0.,ageom[1]]])
    x,w=gauss10();T=legendre_transform(x,w);results=np.zeros((end-start,355,2))
    signed=np.zeros((end-start,2,355,2));num=0
    clock=B.clock;cl=clock[:,0]
    for i in range(start,end):
        l,r=nodes[i:i+2]; H=Ball(r)-l
        z=np.concatenate((trace[i:i+2],inner[i-start]),axis=0)
        pos=l;prefix=Ball(np.zeros((355,2)));mm=Ball(np.zeros((6,355,2)));pcs=[]
        while pos<r:
            ib=bisect.bisect_right(B.starts,pos)-1; ic=bisect.bisect_right(cl,pos)-1
            br=[bisect.bisect_right(v.starts,pos)-1 for v in B.borders]
            a,b=B.rows[ib][0][:2]; cr=clock[ic]
            ends=[v.rows[j][1] for v,j in zip(B.borders,br)]
            right=min(r,b,cr[1],*ends);ds=Ball(right)-pos
            if not (a<=pos<right and cr[0]<=pos and all(v.rows[j][0]<=pos for v,j in zip(B.borders,br))):
                raise ValueError('incomplete material source interval')
            def loc(a,b):return ((Ball(pos)-a)+(Ball(right)-b)+ds*x)/(Ball(b)-a)
            P,Q=core(B,ib,z,loc,l,r)
            if not num:
                ii=np.array([0,37,354])
                A,V=response(B,ib,z,loc,x,J,ii,ii[:,None]+J,abs(ii[:,None]-J),np.sign(J-ii[:,None]),l,r)
                for p,q in ((P,A),(Q,V)):
                    c=p.at((slice(None),ii))
                    if np.any(abs(c.c-q.c)>np.broadcast_to(c.r,c.c.shape)+np.broadcast_to(q.r,q.c.shape)):
                        raise ValueError('signed angular convolution')
            xx=loc(a,b).at((slice(None),0,0)).at((slice(None),None))
            yy=loc(cr[0],cr[1]).at((slice(None),0,0)).at((slice(None),None))
            c=fit(cr[3:6],yy);g=fit(cr[7:10],yy);d=B.data(ib)
            ep=c*fit(d[:,4,:355],xx)/16
            ev=(g*fit(d[:,5,:355],xx)+c*fit(d[:,6,:355],xx))/16
            ks=[]
            for bor,j in zip(B.borders,br):
                vv=loc(*bor.rows[j][:2]).at((slice(None),0,0)).at((slice(None),None))
                ks.append(fit(bor.data(j),vv))
            kw=Ball(np.concatenate([y.c for y in ks],axis=1),
                    np.concatenate([np.broadcast_to(y.r,y.c.shape) for y in ks],axis=1))
            def both(y):return y.at((slice(None),slice(None),None))
            P=P+both(ep)*alpha;Q=Q+both(ev)*alpha+both(kw)*kappa
            F,prefix=primitive(poly(T,P),poly(T,Q),ds,prefix)
            M=connection(T,loc(l,r));Mt=Ball(M.c.T,M.r.T)
            v=flat(F.at(slice(0,6))/(2*np.arange(6)[:,None,None]+1),(6,710))
            mm=mm+flat(dot(Mt,v),(6,355,2))*(ds/H);pcs.append((ds,M,F))
            if len(pcs)>4096:raise ValueError('subdivision budget')
            pos=right;num+=1
        target=flat(Ball(mm.c*(2*np.arange(6)[:,None,None]+1)),(6,710))
        for ds,M,F in pcs:
            interp=flat(dot(M,target),(6,355,2))
            d=np.concatenate(((F.at(slice(0,6))-interp).mag(),F.at(slice(6,None)).mag()))
            results[i-start]+=ds.mag()*np.sum(d*d/(2*np.arange(11)[:,None,None]+1),axis=0)/MASS[:,None]*(1+1e-10)
        full=ballstack([-mm.at(0),mm.at(0)+prefix])
        signed[i-start]=full.c
        if (i-start)%100==0:print('physical radial primitive',i,num,flush=True)
    if not np.isfinite(results).all() or np.any(results<0):raise ValueError('invalid continuous radial comparison')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'phase-radial-complement.npz',first=start,end=end,unrestricted2=results,endpointCenter=signed)
    print('REFERENCE_PHASE_RADIAL',json.dumps(dict(first=start,end=end,children=num,sha=digest(out/'phase-radial-complement.npz'),
          derivativeDual=(np.sqrt(np.sum(results,axis=(0,1)))*(1+1e-9)).tolist(),
          scope='signed reference differential on both trials including both actual parameter model coordinates; true parameters, measurement, and exact two source rows separate')),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--inputs',type=Path,required=True);p.add_argument('--part',type=int,required=True);p.add_argument('--out',type=Path,required=True)
    o=p.parse_args();price(o.inputs,o.part,o.out)
