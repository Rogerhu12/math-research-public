"""Move the actual polar patch, including its coframe and Hessian, while retaining the prescribed waist."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import (
    Grid,InitialMetric,TIMES,at,shear,TAU,ETA,read_state)
from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import (
    NM,NK,normalized,price,R)
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import Points
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import basis,cardinal
from r940_install_a_single_congruent_pole_patch_and_price_every_transition_jet_on_the_two_attained_macro_waist_cap_worlds import mul
from r940_release_the_initial_and_terminal_caps_with_a_common_rotated_finite_material_displacement_on_the_actual_86_step_world import tensor
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import time_row
M=4
CENTERS=np.array([(i,j) for i in range(-M-1,M+2) for j in range(-M-1,M+2) if max(abs(i)-2,0)**2+max(abs(j)-2,0)**2<M*M])
NC=len(CENTERS)
MIR=np.array([1.,1.,-1.])
def norms(v):return np.linalg.norm(v,axis=-1)
def dot(a,b):return np.einsum('ni,ni->n',a,b)
def screen(z):
    y=z.y;w=z.w;a,r,ry,ap=w
    t=np.clip((y-.006)/.048,0.,1.);h=t**3*(10+t*(-15+6*t));hy=30*(t*(1-t))**2/.048;hyy=60*t*(1-t)*(1-2*t)/.048**2
    return np.stack([h,hy/a,y*0.,hyy/a**2-hy*ap/a**3,y*0.,hy*ry/(a*a*r)],axis=1)
def pole_basis():
    x,dx,dxx=cardinal(-CENTERS[:,0]);y,dy,dyy=cardinal(-CENTERS[:,1])
    return np.stack((x*y,M*dx*y,M*x*dy,M*M*dxx*y,M*M*dx*dy,M*M*x*dyy))
POLE=pole_basis()
def initial_pole(W):
    pair=W.pair;p=W.p;w=p.w
    if np.any(w.Z[-1,0,2:]!=0) or np.any(w.H[-1,0,abs(w.k)!=1]!=0):raise ValueError('uncancelled non-C2 Fourier term at the pole')
    a=-2*w.mass(np.array([1.]))[0]-7*w.Z[-1,0,0]-w.Z[-1,1,0];b=4*w.Z[-1,0,1]
    H=np.zeros((3,3));H[0,2]=2*(a+b)*p.scale[2];H[2,2]=2*(a-b)*p.scale[2]
    for j,(center,width) in enumerate(zip(pair.loc,pair.width)):
        q=-center/width;t=max(0.,1-q@q);gr=-8*t**3*q/width
        he=(48*t*t*np.outer(q,q)-8*t**3*np.eye(2))/width**2
        for k in range(3):
            P=he if k==0 else q[k-1]*he+(np.outer(gr,np.eye(2)[k-1])+np.outer(np.eye(2)[k-1],gr))/width
            H+=4*P[[0,0,1],[0,1,1],None]*pair.dc[0,3*j+k]
    C=pair.centers;m=pair.m;a,ax,axx=cardinal(-C[:,0]);b,by,byy=cardinal(-C[:,1])
    H+=m*m*np.stack((axx*b,ax*by,a*byy))@pair.c[0]
    six=np.concatenate((np.zeros((1,3)),pair.corner()[0],H))
    return six

class Physical:
    def __init__(self,W,rim,table,phi,ac,rule,target,mc,y,nu):
        self.G=Grid(W,rim,table,phi,ac,rule,target,y,nu);self.y=self.G.y;self.v=self.G.v
        self.p=Points(W.p,self.y,self.v*TAU);self.Z={};self.T={};self.mc=mc
        self.pole0=initial_pole(W);self.poleT=self.pole0[1:3];self.poleI=np.linalg.inv(np.linalg.cholesky(self.poleT@self.poleT.T))
        self.initial=self.G.W.initial;bs=[]
        for i in range(0,len(self.y),450):
            ids=np.arange(i,min(i+450,len(self.y)));b=basis(self.p,W.pair.d,ids,M,CENTERS)
            gate=screen(self.p)[ids];bs.append(mul(gate,b))
        self.B=np.concatenate(bs);self.rows=self.G.W.P.Y.shape
    def load(self,t):
        if t in self.T:return
        y,v,J,_,_=shear(self.y,self.v,at(t,self.mc));g=self.G.H.copy();on=self.G.active
        if t and on.any() and np.any(at(t,self.mc)):g[on]=self.G.ref.actual(y[on],v[on])[0]
        g=J.swapaxes(-1,-2)@g@J
        a,r,_,_=self.p.w;div=np.stack((a,TAU*r),axis=1)
        metric=g/(div[:,None,:]*div[:,:,None])
        self.T[t]=np.linalg.inv(np.linalg.cholesky(metric))
        self.Z[t]=normalized(self.p.w,self.G.W.physical(t))
    def field(self,t,c):
        self.load(t);z=self.Z[t]+self.B@c;G,I,n,k,vec=tensor(z)
        inv=self.T[t];A=inv@z[:,1:3];e,Q=np.linalg.eigh(A@A.swapaxes(-1,-2))
        E=inv.swapaxes(-1,-2)@Q
        return z,n,k,vec,e,E
    def pole(self,c):
        A=self.poleI@(self.poleT+POLE[1:3]@c)
        return np.linalg.eigvalsh(A@A.T)
    def price(self,t,c,feet):
        z,n,k,V,e,E=self.field(t,c);de=np.max(abs(e-1),axis=1);fc=R*np.max(abs(k),axis=1)
        p0=self.pole(c);a=de.argmax();b=fc.argmax();f=float(max(de[a],np.max(abs(p0-1))))
        pcur=R*np.max(abs(tensor((self.pole0+POLE@c)[None])[3]));row=dict(t=float(t),gram=f,focus=float(max(fc[b],pcur)),pole=p0.tolist(),pole_focus=float(pcur),low=float((z[:,0,2]-R*abs(n[:,2])).min()),
                 gram_site=[self.y[a],self.v[a]],focal_site=[self.y[b],self.v[b]])
        if feet:
            item=price(np.stack((self.initial,z)),R,True)[0]['held_ordinary_and_opposite']
            row.update(ordinary=float(max(v[0] for v in item)),opposite=float(min(v[1] for v in item)))
        return row
def assess(B,times,c,feet):
    rr=[B.price(float(t),at(float(t),c),feet) for t in times]
    e=max(x['gram'] for x in rr);k=max(x['focus'] for x in rr);o=max((x.get('ordinary',1.) for x in rr));b=min(x.get('opposite',1.) for x in rr)
    return e+4*max(0.,k-.993)+2*max(0.,-min(q['low'] for q in rr))+2*max(0.,o-1.,1-b),e,k,rr

def direction(B,t,c,trust,extra=None,focal=None):
    z,n,k,V,e,E=B.field(t,c);T=z[:,1:3];G=T@T.swapaxes(-1,-2);inv=np.linalg.inv(G);h=z[:,3:];s=B.B
    pk=np.max(abs(e-1),axis=1);fc=R*np.max(abs(k),axis=1);ny,na=B.rows
    def perrow(a):return np.arange(ny)*na+a.reshape(ny,na).argmax(axis=1)
    ids=np.unique(np.r_[np.argsort(pk)[-65:],np.argsort(fc)[-65:],perrow(pk),perrow(fc),np.arange(0,len(z),max(1,len(z)//75))])
    mats=[];rhs=[]
    def rows(J,b,j):
        nz=len(b);d=np.zeros((nz,3));d[:,j]=-1.
        mats.append(np.c_[J.reshape(nz,-1),d]);rhs.extend(b)
    for j in range(4):
        v=E[ids,:,j] if j<2 else (E[ids,:,0]+(1 if j==2 else -1)*E[ids,:,1])/np.sqrt(2)
        w=np.einsum('ni,nik->nk',v,T[ids]);d=np.einsum('ni,nim->nm',v,s[ids,1:3]);J=2*d[:,:,None]*w[:,None,:]
        base=dot(w,w)-1
        for sg in (-1.,1.):rows(sg*J,-sg*base,0)
    P=B.poleT+POLE[1:3]@c;E0,Q=np.linalg.eigh(B.poleI@P@P.T@B.poleI.T)
    for j in (0,1):
        v=B.poleI.T@Q[:,j];base=E0[j]-1;J=(2*(v@POLE[1:3])[:,None]*(v@P))[None,:,:]
        for sg in (-1.,1.):rows(sg*J,np.array([-sg*base]),0)
    pole=(B.pole0+POLE@c)[None];pg,_,pn,pk,pv=tensor(pole);pT=pole[0,1:3]
    for j in (0,1):
        v=pv[0,:,j];sq=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);ww=v@pT
        hv=sq@pole[0,3:];beta=np.linalg.solve(pg[0],pT@hv)
        d=R*((sq@POLE[3:]-beta@POLE[1:3])[:,None]*pn[0]-2*pk[0,j]*(v@POLE[1:3])[:,None]*ww)
        for sg in (-1.,1.):rows(sg*d[None],np.array([-sg*R*pk[0,j]]),1)
    for j in (0,1):
        v=V[ids,:,j];sq=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        w=np.einsum('ni,nik->nk',v,T[ids]);hv=np.einsum('ni,nik->nk',sq,h[ids])
        bv=(inv[ids]@T[ids]@hv[:,:,None])[:,:,0]
        dv=np.einsum('ni,nim->nm',v,s[ids,1:3]);hh=np.einsum('ni,nim->nm',sq,s[ids,3:])-np.einsum('ni,nim->nm',bv,s[ids,1:3])
        d=R*(hh[:,:,None]*n[ids,None,:]-2*k[ids,j,None,None]*dv[:,:,None]*w[:,None,:])
        for sg in (-1.,1.):rows(sg*d,-sg*R*k[ids,j],1)
    eu=np.array([0.,0.,1.]);bv=(inv[ids]@T[ids]@eu[:,None])[:,:,0];J=s[ids,0,:,None]*eu+R*np.sign(n[ids,2,None,None])*np.einsum('ni,nim->nm',bv,s[ids,1:3])[:,:,None]*n[ids,None,:]
    rows(-J,z[ids,0,2]-R*abs(n[ids,2]),2)
    for o1,o2,rr in ((1.,0.,R),(-1.,0.,R),(1.,-1.,2*R),(-1.,1.,2*R)):
        a=z[:,0]+o1*R*n;b=z[:,0]+o2*R*n;cloud=np.vstack((b,b*MIR));di,isec=cKDTree(cloud).query(a,k=5)
        d0=di.ravel();good=np.flatnonzero((d0>1e-9)&(d0<rr*1.0001))
        if not len(good):continue
        good=good[np.argsort(d0[good])[:20]];i=good//5;jraw=isec.ravel()[good];j=jraw%len(n)
        vec=(a[i]-cloud[jraw])/d0[good,None];w=np.where((jraw>=len(n))[:,None],vec*MIR,vec)
        def dis(k,src,o):
            beta=(inv[k]@T[k]@src[:,:,None])[:,:,0];pn=np.einsum('ni,nim->nm',beta,s[k,1:3])
            return s[k,0,:,None]*src[:,None,:]-o*R*pn[:,:,None]*n[k,None,:]
        J=(dis(i,vec,o1)-dis(j,w,o2))/rr
        rows(-J,d0[good]/rr-2.,1)
    if focal is not None:
        fj,fb=focal
        if len(fb):rows(fj,fb,1)
    A=np.vstack(mats);rhs=np.array(rhs)
    obj=np.r_[np.zeros(3*NC),1.,3.,2.];bounds=[(-trust,trust)]*(3*NC)+[(0,None),(.989,None),(0,None)]
    if extra is not None:
        weight,extra_rows=extra;A=np.pad(A,((0,0),(0,1)));obj=np.r_[obj,weight];bounds.append((0.,None))
        for g0,val in extra_rows:
            A=np.vstack((A,np.r_[g0.ravel(),0.,0.,0.,-1.]));rhs=np.r_[rhs,-val]
    fit=linprog(obj,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    return fit.x[:3*NC].reshape(-1,3) if fit.success else np.zeros_like(c)

def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    maps=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    ac=np.asarray(old['coeff']);rule=old['rule'];mc=np.asarray(maps['coeff'])
    if maps['chosen']=='original':ac=ac*0.;rule=([0.,0.,1.],0.)
    target=InitialMetric(W,ac);p0=initial_pole(W);pa=[]
    for rad in (.004,.002,.001,.0005,.00025):
        u=np.arange(8)*TAU/8;y=(1-rad**2)+0*u;T,H=W.pair.jets(y,u)
        H=H[0][:,[0,0,1],[0,1,1],:];dh=np.max(abs(H.mean(axis=0)-p0[3:]))/(1+np.max(abs(p0[3:])))
        dt=np.max(abs(T[0].mean(axis=0)-p0[1:3]))/(1+np.max(abs(p0[1:3])))
        pa.append([rad,float(dt),float(dh)])
    if min(a[2] for a in pa)>.004 or min(a[1] for a in pa)>1e-4:raise ValueError(('uncorroborated analytic polar two-jet',pa))
    print('ANALYTIC CARTESIAN POLE TWO-JET AND SHRINKING EIGHT-RAY CHECKS',p0.tolist(),pa,flush=True)
    def bank(n,m,s,extra=()):
        y=np.unique(np.r_[0.,.006,.032,.134,.244,.41,.527,.72,.874,.94,.973,.982,.99,.998,.9999996,(np.arange(n)+s)/n,extra])
        return Physical(W,rim,table,phi,ac,rule,target,mc,y,m)
    B=bank(31,97,.437);H=bank(54,173,.491)
    ts=np.unique(np.r_[np.linspace(0.,1.,19),TIMES,table['time']]);c=np.zeros((len(TIMES),NC,3))
    score,er,k,rr=assess(H,ts,c,True);e0=er
    rec=dict(selected=maps['chosen'],map_steps=len(maps['steps']),m=M,centers=CENTERS.tolist(),time=TIMES.tolist(),
        input_polar_patch=maps['polar'],pole_twojet=p0.tolist(),pole_check=pa,initial=rr,steps=[],proposals=[],coeff=c.tolist())
    out.mkdir(exist_ok=True);dst=out/'actual-regular-polar-position-coframe-and-curvature-world-control-on-the-registered-macro-cap.json'
    def save():dst.write_text(json.dumps(rec))
    save();print('COMPLETE REGISTERED SOURCE BEFORE RELEASING ANY POLAR COFRAME OR HESSIAN',score,er,k,rr[-1],flush=True)
    trust=.03
    for it in range(16):
        search=H if it%3==2 else B
        d=np.zeros_like(c)
        for j,t in enumerate(TIMES[1:],start=1):d[j]=direction(search,float(t),c[j],trust)
        candidate=[]
        for a in (1.,.5,.25,.125,.0625):
            v,_,_,_=assess(B,TIMES,c+a*d,False);candidate.append((v,a))
        ok=False
        for _,a in sorted(candidate)[:4]:
            cand=c+a*d;s,g,k0,rows=assess(H,ts,cand,True);rec['proposals'].append([it,a,s,g,k0])
            if s>=score-3e-6 or g>max(e0+.004,er+.001):continue
            c=cand;er=g;k=k0;score=s;ok=True;rr=rows
            rec['coeff']=c.tolist();rec['steps'].append(dict(it=it,alpha=a,error=g,focus=k0,rows=rows,coeff=c.tolist()));save()
            print('ACCEPTED A REAL CARTESIAN POLAR PATCH AND A COMPLETE NEW PHYSICAL CAP',it,a,score,g,k0,
                  'POLE',rr[-1]['pole'],rr[-1]['pole_focus'],flush=True);break
        if ok:trust=min(.055,trust*1.2)
        else:trust*=.41;save()
        if trust<.0004:break
        if ok and it%3==1:
            hot=np.unique([q[key][0] for q in rr for key in ('focal_site','gram_site')])
            del B;phi.cache.clear();B=bank(35,131,.419,hot)
    del B,H;phi.cache.clear();F=bank(65,199,.381)
    score,g,k,rr=assess(F,np.unique(np.r_[np.linspace(0.,1.,29),TIMES,table['time']]),c,True)
    rec.update(independent=rr,independent_score=score);save()
    print('INDEPENDENT WHOLE-MOVIE PHYSICAL SPECTRUM FOCAL AND BOTH CONTACTS WITH A GENUINELY FREE POLAR PATCH',
          score,g,k,rr[-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
