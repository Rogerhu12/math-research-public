"""Change an entire aligned-area sphere movie through ambient maps, Hamiltonian labels and one reference."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r938_transport_every_signed_spine_sphere_to_the_same_pointwise_material_area_form_and_recover_all_six_jets as chart
from r938_deform_bent_spheres_with_a_fixed_polar_metric_area_and_distance_and_a_balanced_positive_gauss_measure import eigen

C=chart.C
HB=np.array([(j,k,sw) for j in (0,1,2) for k,sw in ((0,0),(1,0),(1,1),(2,0),(2,1))])
GF=np.array([(0,0,0),(1,0,0),(2,0,0),(3,0,0),(0,1,0),(1,1,0),(1,1,1),(2,1,0),(2,2,0),(1,2,1),(3,2,1)])

def time_basis(t):
    return np.array([1-t,t,4*t*(1-t)])

def window4(w,j,d):
    # sin^4 times a single cosine, including its exact derivatives at either compact support boundary.
    l=.012*C; span=C-2*l;theta=(w-l)*2*np.pi/span
    out=np.zeros((len(w),len(j)))
    for off,mass in [(0,3/8.),(-1,-1/4.),(1,-1/4.),(-2,1/16.),(2,1/16.)]:
        fr=j+off
        out+=mass*np.cos(theta[:,None]*fr+d*np.pi/2)*(fr*2*np.pi/span)**d
    out[(w<=l)|(w>=C-l)]=0.
    return out

def hb(w,u,i,j):
    m,k,sw=HB.T
    return window4(w,m,i)*np.cos(u[:,None]*k-sw*np.pi/2+j*np.pi/2)*k**j

def angular(v,w):
    return np.clip(2*np.arcsin(np.sqrt(np.clip(w/C,0,1))),0,np.pi)

def hmap(y,u,c):
    if not np.any(c):
        z=np.zeros_like(y);o=1+z
        return y,u,[(o,z),(z,o),(z,z),(z,z),(z,z)],1.
    w=C*np.sin(y/2)**2
    wy=C*np.sin(y)/2;wyy=C*np.cos(y)/2
    W=w.copy()
    for _ in range(8):
        f=W+hb(W,u,0,1)@c-w;J=1+hb(W,u,1,1)@c
        if np.min(J)<.12:
            raise ValueError('material orientation')
        jump=f/J; W-=jump
        if np.max(np.abs(jump))<2e-13:
            break
    if np.max(np.abs(W+hb(W,u,0,1)@c-w))>1e-10 or np.min(W)<=0 or np.max(W)>=C:
        raise ValueError('material inversion')
    J=1+hb(W,u,1,1)@c
    U=u+hb(W,u,1,0)@c
    Y=angular(u,W)
    F1=C*np.sin(Y)/2;F2=C*np.cos(Y)/2
    cuu=hb(W,u,0,2)@c; cww=hb(W,u,2,0)@c
    cwuu=hb(W,u,1,2)@c; cwwu=hb(W,u,2,1)@c; cuuu=hb(W,u,0,3)@c;cwww=hb(W,u,3,0)@c
    z=np.zeros_like(y); o=1+z
    Wy=wy/J;Wu=-cuu/J;Uy=cww*Wy;Uu=J+cww*Wu
    def second(v1,v2,q1,q2,f2):
        r=(f2-cwwu*v1*v2-cwuu*(v1*q2+v2*q1)-cuuu*q1*q2)/J
        s=cwww*v1*v2+cwwu*(v1*q2+v2*q1)+cwuu*q1*q2+cww*r
        return (r-F2*v1*v2/F1**2)/F1,s
    j=[(Wy/F1,Uy),(Wu/F1,Uu),second(Wy,Wy,z,z,wyy),second(Wy,Wu,z,o,z),second(Wu,Wu,o,o,z)]
    return Y,U,j,float(np.min(J))

def gauss(x,centers,poles,width):
    d=x[:,None,:]-centers[None,:,:]
    b=np.exp(-np.sum(d*d,axis=-1)/(2*width**2))
    g=-b[:,:,None]*d/width**2
    h=b[:,:,None,None]*(d[:,:,:,None]*d[:,:,None,:]/width**4-np.eye(3)[None,None,:,:]/width**2)
    # Identity in Euclidean open neighborhoods of both physical material poles.
    for P in poles:
        D=x-P
        e=np.sum(D**2,axis=1)
        lo,hi=.115**2,.59**2
        t=np.clip((e-lo)/(hi-lo),0,1)
        gate=t**3*(10-15*t+6*t*t)
        fp=30*t*t*(1-t)**2/(hi-lo)
        fpp=60*t*(1-t)*(1-2*t)/(hi-lo)**2
        gg=2*fp[:,None]*D
        hh=2*fp[:,None,None]*np.eye(3)+4*fpp[:,None,None]*D[:,:,None]*D[:,None,:]
        h=h*gate[:,None,None,None]+b[:,:,None,None]*hh[:,None,:,:]+g[:,:,:,None]*gg[:,None,None,:]+gg[:,None,:,None]*g[:,:,None,:]
        g=g*gate[:,None,None]+b[:,:,None]*gg[:,None,:]
        b=b*gate[:,None]
    return b,g,h

def ambient(jets,c,profile):
    x,a,b,aa,ab,bb=jets
    coeff=c.reshape(-1,3)
    f,g,h=gauss(x,profile.centers,profile.poles,profile.kernel_width)
    mat=np.eye(3)+np.einsum('nij,ih->nhj',g,coeff)
    H=np.einsum('nijk,ih->nhjk',h,coeff)
    mul=lambda a:np.einsum('nij,nj->ni',mat,a)
    quad=lambda a,b:np.einsum('nijk,nj,nk->ni',H,a,b)
    return [x+f@coeff,mul(a),mul(b),mul(aa)+quad(a,a),mul(ab)+quad(a,b),mul(bb)+quad(b,b)],float(np.min(np.linalg.det(mat)))

def setup_profile(t):
    p=chart.p0.Profile(t)
    s,u=np.meshgrid(np.array([.20,.41,.63,.81])*chart.S,np.pi*np.array([0,.5,1.,1.5]),indexing='ij')
    p.centers=chart.p0.base(p,s.ravel(),u.ravel())[0]
    p.kernel_width=.95
    p.poles=chart.p0.base(p,np.array([0.,chart.S]),np.zeros(2))[0]
    return p

NH=len(HB)*3
NW=16*3*3
NG=len(GF)*3
N=NH+NW+NG

def actual(p,y,u,history):
    y=y.copy();u=u.copy();inv=[]
    tj=time_basis(p.t);minimum=1.
    for hc,wc in reversed(history):
        y,u,j,det=hmap(y,u,tj@hc)
        inv.append(j);minimum=min(minimum,det)
    jets,rest=chart.material(p,y,u)
    for j in reversed(inv):
        jets=chart.compose(jets,*j)
    for hc,wc in history:
        jets,d=ambient(jets,tj@wc,p);minimum=min(minimum,d)
    return jets,minimum

class Frame:
    def __init__(self,p,y,u,endpoints):
        self.p=p;self.y=y;self.u=u;self.t=p.t
        self.orig,_=actual(p,y,u,[])
        orig=[chart.material(j,y,u)[0] for j in endpoints]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        raw=lambda a:np.column_stack([dot(a[1],a[1]),dot(a[1],a[2]),dot(a[2],a[2])])
        self.ref=(raw(orig[0])+raw(orig[1]))/2
        self.ds,self.dq=np.sqrt(self.ref[:,0]),np.sqrt(self.ref[:,2])
        self.d=np.column_stack([self.ds**2,self.ds*self.dq,self.dq**2])
        self.w=C*np.sin(y/2)**2;self.wy=C*np.sin(y)/2
        a,b,sw=GF.T
        self.metric=np.sin(y[:,None])**4*np.cos(y[:,None]*a+u[:,None]*b-sw*np.pi/2)
        self.area_error=float(np.max(abs(np.linalg.norm(np.cross(self.orig[1],self.orig[2]),axis=1)/self.wy-1)))
    def state(self,h,g):
        jets,det=actual(self.p,self.y,self.u,h) if h else (self.orig,1.)
        x,a,b,aa,ab,bb=jets
        cross=np.cross(a,b)
        n=cross/np.maximum(np.linalg.norm(cross,axis=1)[:,None],1e-15)
        dot=lambda v,u:np.sum(v*u,axis=-1)
        I=np.column_stack([dot(a,a),dot(a,b),dot(b,b)])/self.d
        II=np.column_stack([dot(n,aa),dot(n,ab),dot(n,bb)])/self.d
        G=self.ref/self.d+self.metric@g.reshape(-1,3)
        if np.any(G[:,0]*G[:,2]<=G[:,1]**2) or np.min(G[:,0])<.05:
            raise ValueError('material reference SPD')
        return jets,n,I,II,G,det
    def stats(self,st,r):
        jets,n,I,Q,G,det=st
        x=jets[0]
        low,high=eigen(I,G);kl,kh=eigen(Q,I)
        tree=cKDTree(x)
        b=[]
        for sig in (-1,1):
            d,idx=tree.query(x+sig*r*n,k=2)
            rid=np.arange(len(x))
            near=np.where(idx[:,0]==rid,d[:,1],d[:,0])
            b.append(float(r-near.min()))
        return dict(t=self.t,err=float(np.maximum(high-1,1-low).max()),minimum=float(low.min()),
            curvature=float(np.maximum(abs(kl),abs(kh)).max()),balls=b,min_det=det,
            area_error=float(np.max(abs(np.linalg.norm(np.cross(jets[1],jets[2]),axis=1)/self.wy-1))))

    def changes(self,st,ids):
        x,a,b,aa,ab,bb=[q[ids] for q in st[0]]
        y=self.y[ids];u=self.u[ids];w=self.w[ids];dw=self.wy[ids]
        dd=C*np.cos(y)/2
        h01=hb(w,u,0,1)
        sy=-h01/dw[:,None];su=hb(w,u,1,0)
        sy_y=-hb(w,u,1,1)+h01*(dd/dw**2)[:,None]
        sy_u=-hb(w,u,0,2)/dw[:,None]
        su_y=hb(w,u,2,0)*dw[:,None];su_u=hb(w,u,1,1)
        da=aa[:,None,:]*sy[:,:,None]+ab[:,None,:]*su[:,:,None]+a[:,None,:]*sy_y[:,:,None]+b[:,None,:]*su_y[:,:,None]
        db=ab[:,None,:]*sy[:,:,None]+bb[:,None,:]*su[:,:,None]+a[:,None,:]*sy_u[:,:,None]+b[:,None,:]*su_u[:,:,None]
        A=np.stack((2*np.einsum('ni,nji->nj',a,da),np.einsum('ni,nji->nj',a,db)+np.einsum('ni,nji->nj',b,da),
            2*np.einsum('ni,nji->nj',b,db)),axis=1)
        _,grad,_=gauss(x,self.p.centers,self.p.poles,self.p.kernel_width)
        sa=np.einsum('nji,ni->nj',grad,a); sb=np.einsum('nji,ni->nj',grad,b)
        v=lambda q,sg:q[:,None,:]*sg[:,:,None]
        W=np.stack([2*v(a,sa),v(a,sb)+v(b,sa),2*v(b,sb)],axis=1).reshape(len(x),3,-1)
        t=time_basis(self.t)
        repeat=lambda q:(q[:,:,None,:]*t[None,None,:,None]).reshape(len(x),3,-1)
        D=np.concatenate([repeat(A),repeat(W)],axis=2)/self.d[ids,:,None]
        H=np.einsum('nj,ik->nijk',self.metric[ids],np.eye(3)).reshape(len(x),3,-1)
        return D,H

def sample(p,layout,ends,fine=False):
    ny,nu,phase=layout
    y=(np.arange(ny)+phase)*np.pi/ny
    # Protect all hard cap joins, central turn transitions and representative high-gradient rates.
    sides=np.r_[.02,p.c,p.c+p.width,p.c+p.width+p.L*chart.EPS*np.array([.18,.53,.92])]
    phases=np.array([.05,.51,.92]) if fine else np.array([.51])
    sides=np.unique(np.r_[sides,p.c+p.width*((np.arange(4*chart.N)[:,None]+phases[None,:])/(4*chart.N)).ravel()])
    u=(np.arange(nu)+phase*.61)*2*np.pi/nu
    Y,U=np.meshgrid(y,u,indexing='ij')
    # Forward map each specified physical s,v exactly to its new material (y,u).
    S,V=np.meshgrid(np.r_[sides,chart.S-sides],u[::max(1,nu//6)],indexing='ij')
    ss=S.ravel();v=V.ravel();rows=chart.physical_rows(p,ss)
    m=-p.A**2*p.th;z,b=rows[-2:];target=z+b*np.cos(v)
    w=z.copy()
    for _ in range(9):
        P,ps,_,_=chart.bulk(w)
        w-=(w+m*P*np.cos(v)-target)/(1+m*ps*np.cos(v))
    P,ps,_,_=chart.bulk(w)
    spec=chart.p0.np.clip(w/C,0,1)
    return Frame(p,np.r_[Y.ravel(),2*np.arcsin(np.sqrt(spec))],np.r_[U.ravel(),v+m*ps*np.sin(v)],ends)

def totals(frames,h,g,r):
    allst=[f.state(h,g) for f in frames]
    s=[f.stats(a,r) for f,a in zip(frames,allst)]
    return dict(error=max(a['err'] for a in s),minimum=min(a['minimum'] for a in s),
        curvature=max(a['curvature'] for a in s),ball=max(max(a['balls']) for a in s),
        area=max(a['area_error'] for a in s),mindet=min(a['min_det'] for a in s),frames=s),allst

def direction(frames,st,tr):
    AB=[];rhs=[]
    angles=np.arange(9)*np.pi/9
    phase=np.column_stack([np.cos(angles)**2,2*np.cos(angles)*np.sin(angles),np.sin(angles)**2])
    for f,S in zip(frames,st):
        I,G=S[2],S[4]
        lo,hi=eigen(I,G)
        err=np.maximum(hi-1,1-lo)
        ids=np.unique(np.r_[np.argsort(err)[-65:],np.linspace(0,len(I)-1,70,dtype=int),
            np.argsort(hi)[-16:],np.argsort(lo)[:16]])
        D,H=f.changes(S,ids)
        # Include the currently extremal directions of the generalized Gram problem.
        for vv in (lo[ids],hi[ids],None):
            if vv is None:
                U=np.repeat(phase[None,:,:],len(ids),axis=0)
            else:
                row=I[ids]-vv[:,None]*G[ids]
                v=np.column_stack([-row[:,1],row[:,0]])
                v2=np.column_stack([-row[:,2],row[:,1]])
                sel=np.linalg.norm(v,axis=1)<np.linalg.norm(v2,axis=1)
                v[sel]=v2[sel]
                length=np.linalg.norm(v,axis=1)
                v[length<1e-12]=[1.,0.]
                v/=np.linalg.norm(v,axis=1)[:,None]
                U=np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],1)[:,None,:]
            den=np.einsum('nij,nj->ni',U,G[ids])
            ev=np.einsum('nij,nj->ni',U,I[ids])/den
            d=np.einsum('nij,njk->nik',U,D)/den[:,:,None]
            dg=-np.einsum('nij,njk->nik',U,H)*ev[:,:,None]/den[:,:,None]
            mat=np.concatenate((d,dg),axis=2).reshape(-1,N)
            AB.extend((mat,-mat));rhs.extend((1-ev.ravel(),ev.ravel()-1))
    mat=np.column_stack((np.concatenate(AB),-np.ones(sum(len(a) for a in AB))))
    # Global derivative bound for positive generating-map orientation checked separately on every trial.
    hlimit=tr*.20
    ranges=[(-hlimit,hlimit)]*NH+[(-tr*.50,tr*.50)]*NW+[(-tr,tr)]*NG+[(0,None)]
    sol=linprog(np.r_[np.zeros(N),1],A_ub=mat,b_ub=np.concatenate(rhs),bounds=ranges,method="highs")
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.x[:-1],float(sol.x[-1])

def shape_norm(q):
    h=q[:NH].reshape(3,-1)
    l=.012*C;width=C-2*l
    # Fourier triangle bound of B'_j; d/du on the angular basis contributes k.
    j,k,_=HB.T
    hj=sum(abs(m)*abs(j+i)*2*np.pi/width for i,m in ((0,3/8),(-1,-1/4),(1,-1/4),(-2,1/16),(2,1/16)))
    vec=np.max(np.abs(h[:2]),axis=0)+np.abs(h[2])
    return float(np.dot(vec,hj*k))

def score(q):
    # Use the same metric and both signed balls for each candidate's whole working family.
    return q['error']+3*max(0.,q['curvature']*.68-.965)+18*max(0.,q['ball']-.00005)+.10*q['area']

def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    prof={t:setup_profile(t) for t in cfg['times']}
    ends=[prof[0],prof[1]]
    train=[sample(prof[t],cfg['work'],ends) for t in cfg['train']]
    h=[];g=np.zeros(NG);r=cfg['radius']
    init,sts=totals(train,h,g,r)
    area=max(f.area_error for f in train)
    print('ALIGNED', {k:v for k,v in init.items() if k!='frames'},'area_check',area,flush=True)
    assert area<3e-7,area
    records=[]
    for tr in cfg['steps']:
        dr,law=direction(train,sts,tr)
        hc=dr[:NH].reshape(3,-1);wc=dr[NH:NH+NW].reshape(3,-1);gc=dr[-NG:]
        a0,_=totals(train,h,g,r);tries=[];ok=[]
        for amp in (1.,.62,.36,.18,.085,.038):
            if amp*shape_norm(dr)>=.88:
                tries.append(dict(amp=amp,orientation_bound=1-amp*shape_norm(dr)))
                continue
            try:
                cand,states=totals(train,h+[(amp*hc,amp*wc)],g+amp*gc,r)
            except ValueError as exc:
                tries.append(dict(amp=amp,guard=str(exc)))
                continue
            sm={k:v for k,v in cand.items() if k!='frames'};tries.append(dict(amp=amp,**sm))
            if cand['minimum']>.1 and cand['mindet']>.35 and score(cand)<score(a0)-1.e-5:
                ok.append((score(cand),amp,states))
        if ok:
            _,take,sts=min(ok,key=lambda item:item[0]);h.append((hc*take,wc*take));g+=gc*take
        else:
            take=0.
        records.append(dict(amp=take,linear=law,bound=shape_norm(dr),trials=tries))
        print('AREA_WORLD_STEP',len(records),take,json.dumps(tries),flush=True)
        if not ok:
            break
    held=[]
    for ds in cfg['held']:
        ff=[sample(pr,ds,ends,True) for pr in prof.values()]
        res,_=totals(ff,h,g,r)
        print('AREA_WORLD_HELD',ds,{k:v for k,v in res.items() if k!='frames'},flush=True)
        held.append(res)
    np.savez_compressed(out/'area_registered_full_spheres.npz',hamiltonians=np.array([a for a,b in h]),
        worlds=np.array([b for a,b in h]),common_metric=g,angular=HB,metric_basis=GF,times=cfg['times'])
    (out/'summary.json').write_text(json.dumps(dict(initial=init,steps=records,held=held,
        source_area_error=area,variables=N,statement='input pointwise material area equals C sin(y)/2; finite new spatial changes move the true images'),indent=2)+'\n')
    print('SCIENCE COMPLETE',flush=True)
if __name__=='__main__':
    main()
