"""Use the ascending physical meridian to correct pointwise E and F at the actual early bridge peaks."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np
from scipy.linalg import solve


HERE=Path(__file__).resolve().parent


def module(name):
    path=HERE/(name+".py")
    spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


R=module("3f95_strong_terminal_revolution")
B=R.B
C=module("3f95_strong_round_cuff_actual")
S=module("3f95_strong_99958_sobolev_continuation")
MARK=module("3f95_strong_99958_marked_coupled_strain")
SHA=lambda:hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
HOT=(.005016632016632016,.005741772151898734,.006519587628865979,.025806652806652806,
     .026041666666666664,.02683298969072165,.07486979166666666,.08817671517671517,.11728274428274428)
PHASES=(197*np.pi/6144,1119*np.pi/6144)


def inward(V,U,E,F,kind):
    """Native-frame vector with the prescribed E,F and the old signed horizontal normal speed."""
    ah=U[...,:2];h=np.linalg.norm(ah,axis=-1)
    if np.min(h)<.05:raise ArithmeticError("The true latitude horizontal tangent is too small")
    t=ah/h[...,None];n=np.stack((-t[...,1],t[...,0]),axis=-1)
    p=B.dot(V[...,:2],n);b=U[...,2];uu=h*h+b*b;z=V[...,2]
    if kind=="vertical-E":
        d=E-B.dot(V[...,:2],V[...,:2]);sign_test=z>0
        dv=np.zeros_like(V);dv[...,2]=np.sqrt(np.maximum(d,0))-z
    else:
        d=E-p*p-F*F/uu;sign_test=(h*z-b*B.dot(V[...,:2],t))>0
        q=np.sqrt(np.maximum(d,0)/uu)
        vt=F*h/uu-b*q;vz=F*b/uu+h*q
        goal=np.concatenate((p[...,None]*n+vt[...,None]*t,vz[...,None]),axis=-1)
        dv=goal-V
    return dv,(d>0)&sign_test


def covariant(g,J):
    p,q,r,z=np.moveaxis(J,-1,0)
    det=p*z-q*r
    if det.min()<=0:raise ArithmeticError("The fixed material mark reverses orientation")
    e,v=g[...,0],g[...,1];det2=det**2
    return (e*z*z+v*q*q)/det2,-(e*z*r+v*p*q)/det2,(e*r*r+v*p*p)/det2


def initial(o):
    F=R.collect(o)
    F.records=[((0.,1.),m,mat) for n,m,mat in F.active];F.clock=None;F.mark_identical=True
    if o.manifest:
        meta=json.loads(o.manifest.read_text())
        paths={k:Path(v) for k,v in S.module("3f95_strong_99958_whole_manifest").checked(meta).items()}
        clock=S.actual_field(NS(**paths));F.clock=clock;F.mark_identical=not np.any(clock.C)
        F.records[:0]=[clock.background_group,clock.core]
    F.source_schema=SHA()
    return F


class Tensor:
    def __init__(self,F,t,u):
        self.F,self.t,self.u=F,np.asarray(t),np.asarray(u)
        self.g=np.ones((len(t),2))
        ii,jj=np.broadcast_arrays(self.t[:,None],self.u[None,:])
        if F.mark_identical:
            targets=np.concatenate([F.fixed(F.reference,F.ref,self.t[k:k+8]) for k in range(0,len(t),8)])
            self.actual_target=np.broadcast_to(targets[:,None,:],(*ii.shape,2))
            J=np.zeros((*ii.shape,4));J[:,:,0]=J[:,:,3]=1.
        else:
            av=[];jac=[];back=NS(F=F.clock)
            for k in range(0,len(t),3):
                a,b,m,_=MARK.Physical.inverse(back,ii[k:k+3].ravel(),jj[k:k+3].ravel())
                target=F.clock.target(a)
                av.append(target.reshape(-1,len(u),2));jac.append(m.reshape(-1,len(u),4))
            self.actual_target=np.concatenate(av);J=np.concatenate(jac)
        self.E,self.cross,self.G=covariant(self.actual_target,J)
        self.J=J.copy();self.J[:,:,:2]/=np.sqrt(self.actual_target[:,:,0,None]);self.J[:,:,2:]/=np.sqrt(self.actual_target[:,:,1,None])
        engine=F.rp.Replay(F.br,F.real_ends,u)
        vals=[[],[]]
        self.rad={k:F.br.radial(t,F.n,k)/F.L**k for k in (0,1)}
        self.angle={k:F.br.angular(R.desc(F.mo),u,k) for k in (0,1)}
        for start in range(0,len(t),7):
            tt=self.t[start:start+7];jets=engine.jets(F.seed,tt,((1,0),(0,1)))
            for (left,right),m,C0 in F.records:
                rg=(tt>=left)&(tt<=right)
                if not np.any(rg):continue
                pp=(tt[rg]-left)/(right-left);n=len(C0)+1
                for j,(a,b) in enumerate(((1,0),(0,1))):
                    dc=F.br.radial(pp,n,a)@C0/(F.L*(right-left))**a
                    jets[j][rg]+=np.einsum("tk,uck->tuc",dc,F.br.angular(R.desc(m),u,b),optimize=True)
            for dst,src in zip(vals,jets,strict=True):dst.append(src)
        self.V,self.U=[np.concatenate(v) for v in vals]
        self.X=dict(zip(((1,0),(0,1)),self.white(self.V,self.U),strict=True))
    def white(self,v,u):
        p,q,r,z=np.moveaxis(self.J,-1,0)
        return p[...,None]*v+q[...,None]*u,r[...,None]*v+z[...,None]*u
    def delta(self,C0):
        return tuple(np.einsum("tk,uck->tuc",self.rad[a]@C0,self.angle[b],optimize=True) for a,b in ((1,0),(0,1)))
    def add(self,C0,a,b):
        return self.white(*self.delta(C0))[0 if a else 1]


def fit(F,edges,u,vel,right,ramp,order):
    gl,w=np.polynomial.legendre.leggauss(order)
    amount=np.einsum("nj,njuk->nuk",F.L*np.diff(edges)[:,None]*w/2,vel.reshape(-1,order,len(u),3))
    integrated=np.concatenate((np.zeros((1,len(u),3)),np.cumsum(amount,axis=0)))
    x,left=B.greville(F,F.n)
    knots=np.r_[np.zeros(5),np.linspace(0,1,F.n+1),np.ones(5)];right_edges=knots[np.arange(F.n-1)+9]
    use=np.flatnonzero((right_edges<=right)&(x<=edges[-1]))
    xx=x[use];idx=np.searchsorted(edges,xx)
    if not np.array_equal(xx,edges[idx]):raise ArithmeticError("Missing actual early physical Greville nodes")
    p=integrated[idx].copy()
    # Two genuine variations: unwind the accumulated shift continuously, or
    # leave it nearly unchanged until the far end of this physical window.
    if ramp=="endpoint":
        p-=R.smooth(xx/right)[:,None,None]*np.stack([np.interp(right,edges,integrated[:,j,k])
                                                       for j in range(len(u)) for k in range(3)]).reshape(len(u),3)
    else:p*=R.smooth((right-xx)/(.36*right))[:,None,None]
    p*=R.smooth(xx/.004)[:,None,None]
    modes=R.desc(F.mo);y=np.zeros((len(xx),len(modes)))
    for j,(a,k) in enumerate(modes):
        trig=np.sin(k*u) if a==1 else np.cos(k*u)
        y[:,j]=(2 if k else 1)*(p[:,:,a]@trig)/len(u)
    W=np.zeros((F.n-1,len(modes)));mat=F.br.radial(xx,F.n,0)[:,use]
    W[use]=solve(mat,y,assume_a="gen")
    if np.max(abs(mat@W[use]-y))>2e-12 or np.any(W[right_edges>right]):raise ArithmeticError("Bad physical support or fit")
    return W


def directions(F):
    x,left=B.greville(F,F.n);ends=(.105,.16,.24,.36,.5)
    e=np.unique(np.r_[0.,ends,HOT,x[x<=.5],np.linspace(0,.5,201),np.linspace(0,.14,86),.0001*np.linspace(0,1,15)])
    gl,w=np.polynomial.legendre.leggauss(4);t=((e[:-1,None]+e[1:,None])/2+np.diff(e)[:,None]*gl/2).ravel()
    u=(np.arange(157)+.5)*np.pi/(3*157)
    P=Tensor(F,t,u);V,U=P.V,P.U
    for right in ends:
        for ramp in ("endpoint","taper"):
            for kind in ("vertical-E","ascending-EF"):
                new=U
                for iteration in (1,2):
                    d,ok=inward(V,new,P.E,P.cross,kind)
                    if not np.all(ok[t<=right]):break
                    d[t>right]=0
                    W=fit(F,e,u,d,right,ramp,4)
                    yield (right,ramp,kind,iteration),W
                    if kind=="vertical-E":break
                    new=U+P.delta(W)[1]


def phase_score(F,C0):
    us=np.asarray(PHASES);t=np.full(len(us),HOT[6])
    if F.clock is None:
        y,theta=t,us
        J=np.tile([1.,0.,0.,1.],(len(t),1));g=F.fixed(F.reference,F.ref,t)
    else:y,theta,J=F.clock.coords(t,us);g=F.clock.target(t)
    warp=S.module("3f95_strong_material_warp")
    V,U=warp.pair_jets(F.br,F.real_ends,F.seed,y,theta)
    for rec in [*F.records,((0.,1.),F.mo,C0)]:
        v,u=S.full.paired(F.br,rec,y,theta,((1,0),(0,1)),F.L);V+=v;U+=u
    p,q,r,z=J.T;v=p[:,None]*V+q[:,None]*U;u=r[:,None]*V+z[:,None]*U
    d=-1*v+.14897632598876953*u
    energies=B.dot(d,d);den=g[:,0]+.14897632598876953**2*g[:,1]
    return dict(material_sites=list(us),true_ray_values=list(energies/den-1),
                two_phase_ray_separation=abs(energies[1]-energies[0])/energies.sum())


def geom_tensor(F):
    ticks=np.unique(np.r_[HOT,B.SITES,np.linspace(0,1,401),np.linspace(0,.15,91),np.linspace(.94,1.,55)])
    u=np.r_[0.,np.pi/3,(np.arange(151)+.319)*np.pi/(3*151)]
    base=NS(**vars(F));base.active=[]
    T=R.Tensor(base,ticks,u,R.ALL,False)
    for (a,b),m,coef in F.records:
        inside=(ticks>=a)&(ticks<=b)
        if not np.any(inside):continue
        for d,j in R.ALL:
            rad=F.br.radial((ticks[inside]-a)/(b-a),len(coef)+1,d)@coef/(F.L*(b-a))**d
            T.X[d,j][inside]+=np.einsum("tk,uck->tuc",rad,F.br.angular(R.desc(m),u,j),optimize=True)
    return T


def observe(F,work):
    t=np.unique(np.r_[HOT,np.linspace(0,.5,169),np.linspace(0,.16,97),np.linspace(.16,.5,39)])
    u=np.unique(np.r_[0.,PHASES,np.pi/3,(np.arange(115)+.5)*np.pi/(3*115)])
    raw=list(directions(F))
    if not raw:raise ArithmeticError("No upward E,F physical direction on any tested actual interval")
    freq=np.array([b for a,b in R.desc(F.mo)])
    extra=[]
    for rec,dc in raw:
        if rec[1]!="endpoint" or rec[3]!=1 or rec[0] not in (.16,.36):continue
        for lo,hi in ((0,0),(3,9),(12,30),(33,3*F.mo)):
            co=dc*((freq>=lo)&(freq<=hi))[None,:]
            if abs(co).max()>1e-13:extra.append(((*rec,lo,hi),co))
    raw+=extra;recipes=[r for r,co in raw]
    stack=np.stack([co for r,co in raw]);hist=[]
    for lim in (.16,.5):
        train=Tensor(F,t[t<=lim],u)
        _,_,h=C.nonlinear_fit(F,train,raw)
        hist.extend((lim,j,cf) for j,(m,cf) in enumerate(h,1))
    val_t=np.unique(np.r_[HOT,B.SITES,.5*(np.arange(329)+.217)/329,(np.arange(377)+.519)/377,
                     np.linspace(0,.14,101),0.,1.])
    val_u=np.unique(np.r_[0.,np.pi/3,PHASES,2*np.pi*(np.arange(337)+.391)/337])
    val=Tensor(F,val_t,val_u);geom=geom_tensor(F)
    rows=[(0.,0,np.zeros(len(raw))),*hist]
    B.emit("ascending-physical-position-direction-set",actual_input=F.parent,frozen=F.ids[2],
           material_chart=F.positive_chart,original_four=F.ids,all_shapes=recipes,real_full_grid=[len(val_t),len(val_u)])
    dest=work/"native-ascending-physical-fields";dest.mkdir(exist_ok=False)
    for lim,j,cf in rows:
        D=np.einsum("k,kql->ql",cf,stack)
        dv,du=val.delta(D);vv,uu=val.white(val.V+dv,val.U+du)
        q=B.spectral(B.normalized(vv,uu,np.ones(len(val_t)),np.ones(len(val_t))))
        out=[]
        for a,b in ((0.,1.),(0.,.5),(0.,.15),(.5,1.)):
            sel=(val_t>=a)&(val_t<=b);ix,k=np.unravel_index(np.argmax(q[sel]),q[sel].shape)
            out.append([a,b,float(q[sel][ix,k]),float(val_t[sel][ix]),float(val_u[k])])
        path=dest/f"ascending-{lim}-{j}.npz"
        np.savez_compressed(path,C=D,n=F.n,modes=F.mo,parent=F.parent,frozen=F.ids[2],chart=F.positive_chart,source=SHA())
        B.emit("actual-complete-bridge-after-ascending-physical-projection",training_limit=lim,step=j,verified=out,
               phase=phase_score(F,D),physical=B.digest(path),compact_controls=[float(v).hex() for v in cf],
               physical_direction=hashlib.sha256(D.astype("<f8").tobytes()).hexdigest(),sampled_geometry=R.geometry(geom,D),
               definition="same original true mouths and fixed metric; reported integral corrections have actual support through .5",
               continuous_gram_and_geometry="remain to be checked for any new position")


def fixture():
    J=np.array([1.07,.091,-.064,.978]);g=np.array([.91,1.17])
    e,f,gg=covariant(g,J)
    U=np.array([[.19,np.sqrt(gg-.19**2-.21**2),.21]]);V=np.array([[.13,-.03,1.02]])
    change,tests=inward(V,U,np.array([e]),np.array([f]),"ascending-EF")
    if not np.all(tests):raise ArithmeticError("No regular synthetic upper branch")
    w=V+change
    err=max(abs(float(B.dot(w,w)[0]-e)),abs(float(B.dot(w,U)[0]-f)))
    A=np.array([[J[0],J[2]],[J[1],J[3]]])
    target=A.T@np.array([[e,f],[f,gg]])@A
    if err>2e-14 or np.max(abs(target-np.diag(g)))>2e-14:raise ArithmeticError("The ascending full-Gram native target disagrees")
    B.emit("native-ascending-meridian-with-real-mixed-target-fixture",speed_and_cross_error=err,
           marked_target_error=np.max(abs(target-np.diag(g))))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("work",nargs="?",type=Path);p.add_argument("--legacy-source",type=Path)
    p.add_argument("--manifest",type=Path);p.add_argument("--fixture",action="store_true");o=p.parse_args();fixture()
    if not o.fixture:
        if not o.work or not(o.manifest or o.legacy_source):p.error("Supply an actual existing manifest or the pre-d1 prefix")
        observe(initial(o),o.work)
