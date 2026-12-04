"""Change the actual closed world sphere by a smooth scalar radial graph in its native chart."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import osqp
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu

from bbc97128_original_angle_waist import LocalRaw
from bbc97128_polar_conformal import Polar
from bbc97128_weak_cylindrical import CurvedRaw,SLOTS

dot=lambda a,b:np.sum(a*b,axis=0)


class Graph:
    def __init__(self,raw,modes,z=None,inner=None,free_cardinal=False):
        self.base=raw;self.modes=modes;self.free_cardinal=free_cardinal
        for key in ('k','j','l','p','rho','endcap','lift'):
            if hasattr(raw,key):setattr(self,key,getattr(raw,key))
        ds=np.array([.018,.035,.055,.083,.12,.17,.24,.33,.44,.57,.72,.86])
        if inner is not None:ds=np.unique(np.asarray(inner,dtype=float))
        if min(ds)<=0 or max(ds)>=1:raise ValueError("invalid internal radial knots")
        knots=np.r_[np.zeros(4),ds,np.ones(4)];nr=len(knots)-4
        self.sp=BSpline(knots,np.eye(nr),3);self.kk=2*np.arange(modes+1)
        self.conformal_breaks=ds
        # Free meridian functions vanish with one derivative at the waist and two at the cap.
        self.na=nr-5
        self.dim=self.na*(modes+1)+max(0,modes-1)+2*int(free_cardinal)
        self.z=np.zeros(self.dim) if z is None else np.array(z)
        if self.z.shape!=(self.dim,):raise ValueError("radial graph coefficient shape mismatch")
    def design(self,t,u,a,b):
        rad=self.sp(t,a);k=self.kk
        ang=k**b*np.cos(u[:,None]*k+b*np.pi/2)
        mat=(rad[:,None,2:-3,None]*ang[None,:,None,:]).reshape(len(t),len(u),-1)
        # A second waist row permits deformation away from the four cardinal witnesses.
        if self.modes>=2:
            edge=(rad[:,0]+rad[:,1])[:,None,None]*(ang[:,:-2]-ang[:,2:])[None,:,:]
            mat=np.concatenate((mat,edge),axis=2)
        if self.free_cardinal:
            extra=(rad[:,0]+rad[:,1])[:,None,None]*ang[None,:,:2]
            mat=np.concatenate((mat,extra),axis=2)
        return mat
    def material_pair(self):
        u=np.array([0.,np.pi/2]);t=np.array([0.])
        raw=np.linalg.norm(self.base.at(t,u)[:,0],axis=0);basis=self.design(t,u,0,0)[0]
        val=raw*(1+basis@self.z);grad=raw[:,None]*basis
        return float(abs(val[0]-val[1])),np.sign(val[0]-val[1])*(grad[0]-grad[1])
    def world_jets(self,t,u):
        base=[self.base.at(t,u,*s) for s in SLOTS]
        if not np.any(self.z):return base
        f,ft,fu,ftt,ftu,fuu=[self.design(t,u,*s)@self.z for s in SLOTS]
        X,S,V,SS,SV,VV=base;m=1+f
        return X*m,S*m+ft*X,V*m+fu*X,SS*m+2*ft*S+ftt*X,SV*m+ft*V+fu*S+ftu*X,VV*m+2*fu*V+fuu*X
    def at(self,t,u,a=0,b=0):
        t=np.atleast_1d(t);u=np.atleast_1d(u);base=self.base
        ans=base.at(t,u,a,b)
        if not np.any(self.z):return ans
        # Leibniz rule differentiates the complete nonaxisymmetric world input.
        from math import comb
        for j in range(a+1):
            for k in range(b+1):
                f=self.design(t,u,j,k)@self.z
                ans+=comb(a,j)*comb(b,k)*f[None,:,:]*base.at(t,u,a-j,b-k)
        return ans


def inner_fields(p,t,u):
    k=p.modes;co=np.cos(u[:,None]*k);si=-k*np.sin(u[:,None]*k)
    y=p.B(t)@p.coeff;dy=p.B(t,1)@p.coeff
    return y@co.T,dy@co.T,y@si.T


def metric_variation(g,t,u):
    base=g.base
    X,st,vt=[base.at(t,u,*slot) for slot in ((0,0),(1,0),(0,1))]
    S=g.at(t,u,1,0);V=g.at(t,u,0,1)
    f,ft,fu=[g.design(t,u,*slot) for slot in ((0,0),(1,0),(0,1))]
    E=dot(S,S);F=dot(S,V);G=dot(V,V);det=E*G-F*F;area=np.sqrt(det)
    coef=lambda v:v[:,:,None]
    dE=2*(coef(dot(S,st))*f+coef(dot(S,X))*ft)
    dF=coef(dot(st,V)+dot(S,vt))*f+coef(dot(V,X))*ft+coef(dot(S,X))*fu
    dG=2*(coef(dot(V,vt))*f+coef(dot(V,X))*fu)
    da0=(coef(G)*dE+coef(E)*dG-2*coef(F)*dF)/(2*coef(det))
    a,b,c=G/area,-F/area,E/area
    return a,b,c,area,da0,dG/coef(area)-coef(a)*da0,-dF/coef(area)-coef(b)*da0,dE/coef(area)-coef(c)*da0


def harmonic_variation(p,g):
    t,u,wt,B,D,co,si=p.rule
    nr,nm,nd=p.nr,len(p.modes),g.dim
    rhs=np.zeros((nr,nm,nd))
    for start in range(0,len(t),12):
        sl=slice(start,start+12);ts=t[sl];_,xt,xu=inner_fields(p,ts,u)
        _,_,_,_,_,da,db,dc=metric_variation(g,ts,u)
        ft=da*xt[:,:,None]+db*xu[:,:,None];fu=db*xt[:,:,None]+dc*xu[:,:,None]
        rowt=np.einsum('ku,tud->tkd',co,ft,optimize=True)
        rowu=np.einsum('ku,tud->tkd',si,fu,optimize=True)
        rhs-=np.einsum('ti,tkd->ikd',wt[sl,None]*D[sl],rowt,optimize=True)
        rhs-=np.einsum('ti,tkd->ikd',wt[sl,None]*B[sl],rowu,optimize=True)
    vec=np.zeros((nr*nm,nd))
    vec[nm:]=splu(p.operator).solve(rhs.reshape(nr*nm,nd)[nm:])
    return vec.reshape(nr,nm,nd)


def collar_fields(p,g,t,u,dx=None):
    xi,xt,xu=inner_fields(p,t,u)
    a,b,c,area,darea,da,db,dc=metric_variation(g,t,u)
    jt=a*xt+b*xu;ju=b*xt+c*xu;den=xt*jt+xu*ju
    old=np.log(area/den)
    if dx is None:return xi,old
    k=p.modes;co=np.cos(u[:,None]*k);si=-k*np.sin(u[:,None]*k)
    val=lambda H,T:np.einsum('ti,ikd,uk->tud',H,dx,T,optimize=True)
    dv=val(p.B(t),co);dvt=val(p.B(t,1),co);dvu=val(p.B(t),si)
    dden=da*xt[:,:,None]**2+2*db*(xt*xu)[:,:,None]+dc*xu[:,:,None]**2+2*jt[:,:,None]*dvt+2*ju[:,:,None]*dvu
    return xi,old,dv,darea-dden/den[:,:,None]


def closed_samples(p,g,dx=None):
    # Include the true rolled pole by its exact harmonic extension, not a forced constant rim.
    t=np.unique(np.r_[np.linspace(0,1,211),np.linspace(0,.22,121)])
    t=t[np.r_[True,np.diff(t)>1e-12]];u=np.linspace(0,np.pi/2,49);us=len(u)
    pack=[[] for _ in range(2 if dx is None else 4)]
    for i in range(0,len(t),15):
        fields=collar_fields(p,g,t[i:i+15],u,dx)
        for row,v in zip(pack,fields):row.append(v)
    k=p.modes;co=np.cos(u[:,None]*k);si=np.sin(u[:,None]*k)
    L=np.linspace(.008,4.,150);exp=np.exp(-L[:,None]*k)
    q=p.coeff[-1];cxi=L[:,None]+(exp*q)@co.T;cL=1.-(exp*(q*k))@co.T;cu=-(exp*(q*k))@si.T
    den=cL*cL+cu*cu
    cap=[cxi,2*np.log(g.rho)-2*L[:,None]-np.log(den)]
    if dx is not None:
        ev=lambda mult,tr:np.einsum('lk,kd,uk->lud',mult,dx[-1],tr,optimize=True)
        cap.extend([ev(exp,co),2.*(cL[:,:,None]*ev(exp*k,co)+cu[:,:,None]*ev(exp*k,si))/den[:,:,None]])
    arrays=[np.concatenate(row+[ca]) for row,ca in zip(pack,cap)]
    xi,log=arrays[:2]
    if np.min(np.diff(xi,axis=0))<=0:raise ValueError("nonmonotone potential")
    levels=np.r_[np.linspace(0,.48,107,endpoint=False),np.linspace(.48,3.5,127)]
    n=len(levels);r=np.empty((n,us))
    jac=np.empty((n,us,g.dim)) if dx is not None else None
    for j in range(us):
        x=xi[:,j];i=np.clip(np.searchsorted(x,levels)-1,0,len(x)-2)
        step=x[i+1]-x[i];h=(levels-x[i])/step;slope=(log[i+1,j]-log[i,j])/step
        r[:,j]=(1-h)*log[i,j]+h*log[i+1,j]
        if dx is not None:
            dv,dlog=arrays[2:]
            low=dlog[i,j]-slope[:,None]*dv[i,j];high=dlog[i+1,j]-slope[:,None]*dv[i+1,j]
            jac[:,j]=(1-h[:,None])*low+h[:,None]*high
    r-=r.mean(axis=1,keepdims=True)
    if jac is not None:jac-=jac.mean(axis=1,keepdims=True)
    return levels,r,jac

def geom_rows(g,dense=False,grid=None):
    nt,nu=(318,131) if dense else (97,49)
    t=np.unique(np.r_[np.linspace(0,1,nt),np.linspace(0,.22,nt//2)]);u=np.linspace(0,np.pi/2,nu)
    if grid is not None:t,u=grid
    pairs=[];cur=[];caps=[]
    for start in range(0,len(t),7):
        tt=t[start:start+7];X,S,V,SS,SV,VV=g.world_jets(tt,u)
        E=dot(S,S);F=dot(S,V);G=dot(V,V)
        N=np.cross(V,S,axis=0);area=np.sqrt(dot(N,N));N/=area[None,:,:]
        rad=np.sqrt(dot(X,X));support=dot(X,N)
        l,m,n=[dot(N,q) for q in (SS,SV,VV)]
        a=1/np.sqrt(E);b=-F*a/area;c=np.sqrt(E)/area
        form=np.stack((a*a*l,a*b*l+a*c*m,a*b*l+a*c*m,b*b*l+2*b*c*m+c*c*n),axis=-1).reshape(*l.shape,2,2)
        eig,ev=np.linalg.eigh(form)
        if dense:
            cur.append([rad.max(),support.min(),abs(eig).max()]);continue
        X0,S0,V0,SS0,SV0,VV0=[g.base.at(tt,u,*s) for s in SLOTS]
        f,ft,fu,ftt,ftu,fuu=[g.design(tt,u,*s) for s in SLOTS]
        ext=lambda x:x[:,:,None]
        de=2*(ext(dot(S,S0))*f+ext(dot(S,X0))*ft)
        dg=2*(ext(dot(V,V0))*f+ext(dot(V,X0))*fu)
        df=ext(dot(S,V0)+dot(V,S0))*f+ext(dot(S,X0))*fu+ext(dot(V,X0))*ft
        ns=ext(dot(N,S0))*f+ext(dot(N,X0))*ft;nv=ext(dot(N,V0))*f+ext(dot(N,X0))*fu
        na=(ext(F)*nv-ext(G)*ns)/ext(area**2);nb=(ext(F)*ns-ext(E)*nv)/ext(area**2)
        ndot=lambda v:ext(dot(S,v))*na+ext(dot(V,v))*nb
        dl=ndot(SS)+ext(dot(N,SS0))*f+2*ext(dot(N,S0))*ft+ext(dot(N,X0))*ftt
        dm=ndot(SV)+ext(dot(N,SV0))*f+ext(dot(N,V0))*ft+ext(dot(N,S0))*fu+ext(dot(N,X0))*ftu
        dn=ndot(VV)+ext(dot(N,VV0))*f+2*ext(dot(N,V0))*fu+ext(dot(N,X0))*fuu
        entries=[(rad,ext(dot(X,X0)/rad)*f),(support,ndot(X)+ext(dot(N,X0))*f)]
        for j in range(2):
            h=a*ev[:,:,0,j]+b*ev[:,:,1,j];v=c*ev[:,:,1,j];kap=ext(eig[:,:,j])
            dkap=ext(h*h)*(dl-kap*de)+2*ext(h*v)*(dm-kap*df)+ext(v*v)*(dn-kap*dg)
            entries.append((eig[:,:,j],dkap))
        pairs.append(entries)
    cc,nn,kk=g.endcap.polar(g.p,np.linspace(0,g.rho,14),u)
    cap=np.array([np.linalg.norm(cc,axis=0).max(),dot(cc,nn).min(),abs(kk).max()])
    waist=g.at([0.],np.array([0.,np.pi/2]))[:,0]
    gap=abs(np.linalg.norm(waist[:,0])-np.linalg.norm(waist[:,1]))
    if dense:
        arr=np.array(cur);R=max(cap[0],arr[:,0].max());W=min(cap[1],arr[:,1].min());kmax=max(cap[2],arr[:,2].max())
        return dict(D_sample=2*R,material_lower=gap,delta_over_D=gap/(2*R),support_over_D=W/(2*R),kD=kmax*2*R)
    out=[]
    for j in range(4):
        vals=np.concatenate([x[j][0].ravel() for x in pairs])
        jac=np.concatenate([x[j][1].reshape(-1,g.dim) for x in pairs])
        out.append((vals,jac))
    return out,cap,gap


def world_step(g,r,J,trust,geo):
    vals,cap,gap=geom_rows(g)
    wg=np.sqrt(1+(r/.003)**2)
    v=(wg*r).ravel()/np.sqrt(r.size)
    M=(wg[:,:,None]*J).reshape(-1,g.dim)/np.sqrt(r.size)
    H=sparse.triu(sparse.csc_matrix(M.T@M+.002**2*np.eye(g.dim)),format='csc')
    (rad,dr),(support,dw),*curve=vals
    D=min(geo['D_sample']*(1.+.0003),gap/.200001)
    # Keep each geometric excess no worse to first order on this trial grid.
    Wlim=min(support.min(),.10002*D)
    ulim=max(9.99,max(abs(q[0]).max() for q in curve)*D-.002)/D
    blocks=[np.eye(g.dim),-np.eye(g.dim)];rhs=[np.full(g.dim,trust),np.full(g.dim,trust)]
    tests=[(dr,np.maximum(D/2-rad,0.)),(-dw,np.maximum(support-Wlim,0.))]
    for k,dk in curve:tests.extend([(dk,np.maximum(ulim-k,0.)),(-dk,np.maximum(ulim+k,0.))])
    ids=set();x=np.zeros(g.dim);s='';bad={}
    for it in range(16):
        prob=osqp.OSQP();prob.setup(P=H,q=M.T@v,A=sparse.csc_matrix(np.vstack(blocks)),l=None,u=np.concatenate(rhs),
           eps_abs=3e-8,eps_rel=3e-7,max_iter=15000,polishing=False,verbose=False)
        prob.warm_start(x=x);ans=prob.solve();s=ans.info.status
        if ans.x is None or ans.info.status_val not in (1,2,7):return None,dict(status=s)
        x=ans.x;new=0
        for j,(B,b) in enumerate(tests):
            excess=B@x-b;bad[j]=float(excess.max())
            ix=[int(i) for i in np.argsort(excess)[::-1][:50] if excess[i]>1e-7 and (j,int(i)) not in ids]
            if ix:blocks.append(B[ix]);rhs.append(b[ix]);ids.update((j,i) for i in ix);new+=len(ix)
        if new==0:break
    return x,dict(status=s,rows=sum(map(len,rhs)),maximum_linear_excess=bad,
                  linear_RMS=float(np.mean((r+np.einsum('ijv,v->ij',J,x))**2)**.5))


def residual(g,M,h,derivative):
    p=Polar(g,M,h);p.retain_operator=derivative;p.solve()
    dx=harmonic_variation(p,g) if derivative else None
    levels,r,J=closed_samples(p,g,dx)
    return p,levels,r,J


def summary(r):
    spread=np.tanh(.5*np.ptp(r,axis=1))
    return dict(conformal_peak=float(spread.max()),angular_RMS=float(np.mean(r*r)**.5),peak_level_index=int(spread.argmax()))


def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('source');a.add_argument('out')
    a.add_argument('--source-sha',required=True);a.add_argument('--modes',type=int,default=6)
    a.add_argument('--harmonics',type=int,default=20);a.add_argument('--factor',type=int,default=2)
    a.add_argument('--free-cardinal',action='store_true',help='free actual waist radii with an explicit material and diameter inequality')
    a.add_argument('--refine-shape-knots',action='store_true',help='insert physical meridian cells and constrain continuous curvature maxima')
    a.add_argument('--federer',action='store_true',help='use actual signed close chords and the peak oscillation')
    a.add_argument('--resume',help="previous radial-graph coefficient file for this same frozen source")
    a.add_argument('--steps',type=int,default=3);a.add_argument('--trust',type=float,default=.002)
    args=a.parse_args();file=Path(args.source);data=file.read_bytes()
    if hashlib.sha256(data).hexdigest()!=args.source_sha:raise ValueError("wrong original complete input")
    original=(LocalRaw if 'original_angle_waist' in json.loads(data) else CurvedRaw)(file)
    prior=None
    if args.resume:prior=json.loads(Path(args.resume).read_text())
    inner=Graph(original,args.modes).conformal_breaks if prior is None else np.asarray(prior['meridian_internal_knots'])
    if args.refine_shape_knots:
        edges=np.r_[0.,inner[inner<=.33]]
        inner=np.unique(np.r_[inner,.5*(edges[:-1]+edges[1:])])
    loose=args.free_cardinal or bool(prior and prior.get('free_cardinal',False))
    make=lambda z:Graph(original,args.modes,z,inner,loose)
    warm=None
    if args.resume:
        stored=prior
        if stored['source_sha256']!=args.source_sha or stored['modes']>args.modes:
            raise ValueError("wrong resumed radial graph")
        old=Graph(original,stored['modes'],stored['coefficients'],stored['meridian_internal_knots'],stored.get('free_cardinal',False))
        new=make(None);warm=new.z.copy()
        i=old.na*(old.modes+1);j=new.na*(new.modes+1)
        c=np.zeros((len(old.sp.t)-4,new.modes+1));c[2:-3,:old.modes+1]=old.z[:i].reshape(old.na,old.modes+1)
        edgecount=max(0,old.modes-1);edge=old.z[i:i+edgecount]
        c[:2,:len(edge)]+=edge;c[:2,2:2+len(edge)]-=edge
        if old.free_cardinal:c[:2,:2]+=old.z[-2:]
        spl=BSpline(old.sp.t,c,3)
        for knot in np.setdiff1d(new.conformal_breaks,old.conformal_breaks):spl=spl.insert_knot(knot)
        warm[:j]=spl.c[2:-3].ravel()
        warm[j:j+len(edge)]=edge
        if old.free_cardinal:warm[-2:]=old.z[-2:]
        check=make(warm);tt=np.linspace(0,1,21);uu=np.linspace(.016,1.55,23)
        delta=[float(abs(old.at(tt,uu,*sl)-check.at(tt,uu,*sl)).max()) for sl in SLOTS]
        if max(delta)>1e-10:raise ArithmeticError("refined angular graph changed the saved state")
        print(json.dumps(dict(stage='true_graph_warm_refinement',old_modes=old.modes,new_modes=args.modes,six_jet_max=delta)),flush=True)
    def true_geometry(obj):
        geo=geom_rows(obj,True)
        if args.refine_shape_knots or obj.free_cardinal:
            from bbc97128_radial_extrema import refine_extrema
            geo.update(refine_extrema(obj,geo))
        return geo
    g=make(warm);z=g.z.copy();geo=true_geometry(g)
    if args.federer:
        from bbc97128_federer_radial import screen,initial_pair_jac,constrained
        geo.update(screen(g,geo['D_sample'],True))
        for M,h in ((30,3),(36,4)):
            basechart=Polar(g,M,h);basechart.solve()
            print(json.dumps(dict(stage='warm_spline_knot_chart',M=M,factor=h,**basechart.audit())),flush=True)
        print(json.dumps(dict(stage='signed_federer_derivative',**initial_pair_jac(g,make,.1*geo['D_sample'],geo['D_sample']))),flush=True)
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    for it in range(args.steps):
        p,lev,r,J=residual(g,args.harmonics,args.factor,True)
        met=summary(r);score=lambda m,h:m["conformal_peak"]+.35*m["angular_RMS"]+.025*max(0,h["kD"]-10)+1.2*max(0,.1-h["support_over_D"])
        if args.federer:
            curve_weight=.15 if args.refine_shape_knots or g.free_cardinal else .025
            score=lambda m,h:m['conformal_peak']+.25*m['angular_RMS']+curve_weight*max(0.,h['kD']-10.)+.02*max(0.,-h['phi_normalized_min'])
        print(json.dumps(dict(stage="actual_source",iteration=it,**met,**geo)),flush=True)
        if it==0:
            rng=np.random.default_rng(70312);d=rng.normal(size=g.dim);d/=abs(d).max()
            dv=J@d;checks=[]
            for eps in (1.e-7,3.e-8):
                f=residual(make(z+eps*d),args.harmonics,args.factor,False)[2]
                m=residual(make(z-eps*d),args.harmonics,args.factor,False)[2]
                fd=(f-m)/(2*eps);checks.append(float(np.linalg.norm(fd-dv)/max(1.,np.linalg.norm(fd))))
            phys=geom_rows(g)[0];ep=5.e-7
            plus=geom_rows(make(z+ep*d))[0];minus=geom_rows(make(z-ep*d))[0]
            physical=[]
            for j in range(4):
                dfd=(plus[j][0]-minus[j][0])/(2*ep);analytic=phys[j][1]@d
                mask=abs(phys[2][0]-phys[3][0])>1e-4 if j>=2 else np.ones(len(dfd),dtype=bool)
                physical.append(float(np.linalg.norm((dfd-analytic)[mask])/max(1.,np.linalg.norm(dfd[mask]))))
            if g.free_cardinal:
                gap,dgap=g.material_pair();gp=make(z+ep*d).material_pair()[0];gm=make(z-ep*d).material_pair()[0]
                pair_error=abs((gp-gm)/(2*ep)-dgap@d)
                print(json.dumps(dict(stage="true_material_cardinal_variation",gap=gap,derivative_error=pair_error)),flush=True)
                if pair_error>1.e-7:raise ArithmeticError("true waist chord derivative mismatch")
            print(json.dumps(dict(stage="whole_shape_and_harmonic_direction",relative=checks,
                                  radius_support_principal_relative=physical)),flush=True)
            if max(physical)>1.e-4:raise ArithmeticError("radial graph geometry derivative mismatch")
            if min(checks)>1.e-4:raise ArithmeticError("whole moving-level derivative mismatch")
        if (args.refine_shape_knots or g.free_cardinal) and args.federer:
            from bbc97128_radial_extrema import active_rows
            direction,pred=constrained(g,r,J,args.trust,geo,lambda obj:active_rows(obj,geo,geom_rows),restore=True,variable_d=g.free_cardinal)
        else:direction,pred=constrained(g,r,J,args.trust,geo,geom_rows) if args.federer else world_step(g,r,J,args.trust,geo)
        print(json.dumps(dict(stage="qp",**pred)),flush=True)
        if direction is None or np.max(abs(direction))>1.002*args.trust:break
        best=score(met,geo);choice=None;trials=[]
        for alpha in (.125,.35,.65,1.):
            zz=z+alpha*direction;obj=make(zz);res=residual(obj,args.harmonics,args.factor,False)[2]
            m=summary(res);h=true_geometry(obj)
            if args.federer:h.update(screen(obj,h["D_sample"],True))
            trials.append(dict(alpha=alpha,**m,**h))
            v=score(m,h)
            required=m['conformal_peak']<met['conformal_peak']
            if args.refine_shape_knots or g.free_cardinal:
                if geo['kD']>10.:required=h['kD']<geo['kD']-1e-4 and m['conformal_peak']<met['conformal_peak']*1.06
                else:required=required and h['kD']<=10.
            if h['delta_over_D']>=.2 and required and v<best-1.e-7:
                best=v;choice=(alpha,zz,obj,h)
        print(json.dumps(dict(stage="true_world_trials",rows=trials,accepted=choice[0] if choice else None)),flush=True)
        if choice is None:break
        _,z,g,geo=choice
        payload=dict(reader='Graph',source_sha256=args.source_sha,modes=args.modes,
                     coefficients=z.tolist(),meridian_internal_knots=g.sp.t[4:-4].tolist(),free_cardinal=g.free_cardinal)
        (out/('shape%d.json'%(it+1))).write_text(json.dumps(payload,sort_keys=True)+'\n')
    for M,h in ((args.harmonics,args.factor),(max(36 if args.federer else 30,args.harmonics+6),max(5 if g.free_cardinal else (4 if args.federer else 3),args.factor))):
        p=Polar(g,M,h);p.solve()
        last=true_geometry(g)
        if args.federer:last.update(screen(g,last["D_sample"],True))
        print(json.dumps(dict(stage="independent_whole",M=M,factor=h,**p.audit(),**last)),flush=True)


if __name__=='__main__':main()
