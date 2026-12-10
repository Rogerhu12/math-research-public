"""Move the actual retained cap position through the frame of its own changing convex waist."""
import json,sys
from pathlib import Path
import numpy as np
import r940_change_the_registered_spatial_chord_endpoints_on_the_actual_cap_with_full_spline_second_difference_bounds_and_curvature_exchange as bank
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import (
    geometry,ellipse,normal_jet,outer_derivatives,vector,raw,normalized)
from r940_change_the_registered_spatial_chord_endpoints_on_the_actual_cap_with_full_spline_second_difference_bounds_and_curvature_exchange import (
    N,K,M,TAU,TIMES,at,map2,tensor,Points,Field,InitialMetric,World,read_state,diameter_radius,price)
def rad(term,u):
    # Derivatives here are with respect to the outward normal angle, not the material label.
    if hasattr(term,'k'):
        ang=u[:,None]*term.k;co=np.cos(ang);si=np.sin(ang)
        q=term.mu*np.stack((1.+co@term.a,-si@(term.k*term.a),-co@(term.k**2*term.a)))
    elif hasattr(term,'kernel'):
        j=np.floor(u/(np.pi/2)).astype(int);v=u-j*np.pi/2;sg=np.where(j%2==0,1.,-1.)
        a=np.where(j%2==0,v,np.pi/2-v)
        def leaf(offset):
            x=(a-offset)/term.eta;ok=abs(x)<1
            val=term.cum(np.clip(x,-1,1))-term.cum(-1.)
            return np.stack((val,np.where(ok,term.kernel(np.clip(x,-1,1))*sg/term.eta,0.),
                             np.where(ok,term.kernel.deriv()(np.clip(x,-1,1))/term.eta**2,0.)))
        q=term.M*(leaf(term.b)-leaf(term.a));q[0]+=term.r+term.M;q*=term.mu
    else:
        v=u[:,None]-term.angles
        q=np.stack(ellipse(np.cos(v),np.sin(v),term.weights[None,:],term.delta)).sum(axis=-1)
        q[0]+=term.radius
        return q
    if term.alpha<1:q=(1-term.alpha)*rad(term.old,u)+term.alpha*q
    return q
def frames(rim,u,t):
    p=rim.p;w=p.w
    if rim.W.q!=0 or np.any(rim.x):raise ValueError('unexpected initial support transition')
    C0=rim.rim(u,0.);Ct=rim.rim(u,t)
    n,l,ld,b0,b0d,r0=geometry(w,u)
    nt=-1j*Ct[:,1]/abs(Ct[:,1]);ang=np.angle(nt)%TAU
    v=ang+p.waist.inv(ang)
    for _ in range(4):
        z,_,_,b,_,_=geometry(w,v);v-=np.angle(z/nt)/b
    z,_,_,_,_,q=geometry(w,v)
    if max(abs(z-nt))>5e-12:raise ArithmeticError('new normal-angle lift')
    rt,rt1,rt2=(1-t)*q+t*rad(rim.terminal,ang)
    bt=l/rt;btd=ld/rt-l*l*rt1/rt**3
    if np.max(abs(Ct[:,2]-p.scale[0]*nt*(1j*ld-l*bt)))>2e-8:raise ArithmeticError('true new two-jet of the waist curve')
    r,r1,r2=r0;r1u=r1*b0;r2u=r2*b0**2+r1*b0d
    s=rt/r;ds=(rt1*bt-s*r1u)/r;dds=(rt2*bt*bt+rt1*btd-s*r2u-2*ds*r1u)/r
    normal=outer_derivatives(normal_jet(nt,bt,btd),normal_jet(n,b0,b0d))
    tangent=outer_derivatives(normal_jet(1j*nt,bt,btd),normal_jet(1j*n,b0,b0d))
    S=s[:,None,None];Su=ds[:,None,None];Suu=dds[:,None,None]
    A=tangent[0]+S*normal[0];A[:,2,2]=1
    Au=tangent[1]+Su*normal[0]+S*normal[1]
    Auu=tangent[2]+Suu*normal[0]+2*Su*normal[1]+S*normal[2]
    return [np.stack([vector(c[:,i]) for i in range(3)],axis=1) for c in (C0,Ct)]+[A,Au,Auu,vector(n),vector(nt)]
def transport(W,rim,t,y,v,co):
    Y,V,J,H=map2(y,v,at(t,W.F.mc));ang,ii=np.unique(TAU*V,return_inverse=True)
    g0,gt,A,A1,A2,n0,nt=[w[ii] for w in frames(rim,ang,t)]
    fw=W.F.W.p;w=Points(fw,Y,TAU*V).w
    true0=W.any(0.,np.c_[Y,V]).eval(co[0])[0];src=raw(w,true0)
    # Both flat components in this graph have zero z. The initial vertical coordinate is copied verbatim.
    d=src[:,0]-g0[:,0];du=src[:,2]-g0[:,1]
    dot=lambda mat,q:np.einsum('nij,nj->ni',mat,q)
    target=np.stack((gt[:,0]+dot(A,d),dot(A,src[:,1]),gt[:,1]+dot(A1,d)+dot(A,du),
                     dot(A,src[:,3]),dot(A1,src[:,1])+dot(A,src[:,4]),
                     gt[:,2]+dot(A2,d)+2*dot(A1,du)+dot(A,src[:,5]-g0[:,2])),axis=1)
    def sq(z):return z[:,:,None]*z[:,None,:]
    n_src=np.einsum('nij,nj->ni',src[:,1:3],n0)
    n_new=np.einsum('nij,nj->ni',target[:,1:3],nt)
    defect=(target[:,1:3]@target[:,1:3].swapaxes(-1,-2)-src[:,1:3]@src[:,1:3].swapaxes(-1,-2)-sq(n_new)+sq(n_src))
    error=float(np.max(abs(defect)))
    if error>4e-10:raise ArithmeticError(('normal Gram factorization of the changed true registered initial surface',error))
    # J/H act on (y,v), but all true six jets above act on (y,u) where u=2*pi*v.
    dunit=np.array([1.,TAU]);L=J*dunit[None,:,None]/dunit[None,None,:]
    LH=H*dunit[None,:,None]/np.array([1.,TAU,TAU**2])[None,None,:]
    X=target.copy()
    X[:,1:3]=L.swapaxes(-1,-2)@target[:,1:3]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a,b=L[:,:,i].T;c,d=L[:,:,j].T
        X[:,3+k]=np.einsum('ni,nij->nj',np.stack((a*c,a*d+b*c,b*d),axis=1),target[:,3:])+np.einsum('ni,nij->nj',LH[:,:,k],target[:,1:3])
    return X,error
def blend(src,target,y,w,lo,hi):
    x=np.clip((y-lo)/(hi-lo),0.,1.);p=(1-x)**3*(1+3*x+6*x*x)
    dp=-30*x*x*(1-x)**2/(hi-lo);ddp=-60*x*(1-x)*(1-2*x)/(hi-lo)**2
    d=target-raw(w,src);q=p[:,None,None]*d
    q[:,1]+=dp[:,None]*d[:,0];q[:,3]+=2*dp[:,None]*d[:,1]+ddp[:,None]*d[:,0];q[:,4]+=dp[:,None]*d[:,2]
    return src+normalized(w,q)
def restore(root,aux):
    def read(n):return json.loads(next(aux.rglob(n)).read_text())
    ini,rim,tab,phi=read_state(root,aux)
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    maps=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    mm=read('compact_waist_cap_world_jets_with_material_path_radius_and_physical_contacts.json')
    a=read('actual_shared_bounded_initial_material_field_with_a_fixed_terminal_physical_cap.json')
    save=read('actual_global_time_dependent_spline_worlds_with_all_marked_chord_and_boundary_energy_rows.json')
    if 'independent' not in save:raise ValueError('a genuinely inspected complete source is required')
    ac=np.array(old['coeff']);rule=old['rule']
    if maps['chosen']=='original':ac*=0.;rule=([0.,0.,1.],0.)
    F=Field(ini,rim,tab,phi,ac,rule,np.array(maps['coeff']),InitialMetric(ini,ac),np.array(mm['parent_polar']),np.array(mm['centers']))
    W=World(F,np.array(a['selected_local_coefficients']),np.array(a['coeff']))
    r,meta=diameter_radius(W.s);bank.RNEW=np.nextafter(float(r),np.inf)
    co=np.array(save['coeff'])
    if np.any(co[0]) or not np.array_equal(save['time'],TIMES):raise ValueError('new actual shared initial field or time bank is incompatible')
    return W,rim,co,tab,save
class Spliced:
    def __init__(self,W,rim,coeff,lo,hi):
        self.base=W;self.F=W.F;self.s=W.s;self.c=W.c;self.rim=rim;self.coeff=coeff
        self.lo=lo;self.hi=hi;self.cache={};self.errors=[]
    def point(self,t,y,v,parent=None):
        from copy import copy
        q=copy(self.base.any(t,np.c_[y,v])) if parent is None else copy(parent)
        q.z=q.eval(at(t,self.coeff))[0]
        use=np.flatnonzero(y<self.hi)
        if t!=0. and len(use):
            w=Points(self.F.W.p,y[use],TAU*v[use]).w
            target,err=transport(self.base,self.rim,t,y[use],v[use],self.coeff)
            self.errors.append(err)
            q.z=q.z.copy();q.z[use]=blend(q.z[use],target,y[use],w,self.lo,self.hi)
        return q
    def any(self,t,xy):
        xy=np.asarray(xy);key=(float(t),xy.tobytes())
        if key not in self.cache:
            if len(self.cache)>100:self.cache.clear()
            self.cache[key]=self.point(t,xy[:,0],xy[:,1])
        return self.cache[key]
class FullAudit(bank.Audit):
    def __init__(self,W,n,m,offset):
        self.W=W;self.save={};self.parent=bank.Audit(W.base,n,m,offset);self.g=self.parent.g
    def model(self,t):
        t=float(t)
        if t not in self.save:self.save[t]=self.W.point(t,self.g.y,self.g.v,self.parent.model(t))
        return self.save[t]
def scorefield(z,inv,r):
    g,_,n,k,_=tensor(z);eig=np.linalg.eigvalsh(inv@g@inv.swapaxes(-1,-2))
    return abs(eig-1).max(axis=1),r*abs(k).max(axis=1),z[:,0,2]-r*abs(n[:,2])
class CommonLengths:
    def __init__(self,W):self.W=W.F.W;self.field=W
    def actual(self,y,v):
        F=self.field.F;pos,w0,w=self.W.world(y,TAU*v);X=raw(w,pos)
        base=X[:,1:3]*np.array([1.,TAU])[None,:,None];B=bank.basis(y,v)
        b=B[0]@F.O.rows
        T=(1-b[:,None,None])*base+np.stack([z@F.O.q for z in B[1:3]],axis=1)-np.stack([z@F.O.rows for z in B[1:3]],axis=1)[:,:,None]*X[:,0,None,:]
        J=np.broadcast_to(np.eye(2),(len(y),2,2));H=np.zeros((len(y),2,3))
        idx,val=bank.stencil(y,v,J,H,w)
        T+=np.einsum('nik,nkj->nij',val[:,1:3],self.field.s[idx])*np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
        return T@T.swapaxes(-1,-2),None
class Paths(bank.Graph):
    def __init__(self,W,data):
        self.W=W;p=data['coord'];edges=data['edges'];e=edges[np.all(edges>0,axis=1)]
        self.e=e-1;self.i,self.j=self.e.T;self.L=bank.lengths(CommonLengths(W.base),p,e,12)
        z=p[1:];self.y=np.maximum(0.,1.-np.sum(z*z,axis=1));self.y[self.y<1e-12]=0.
        self.v=np.arctan2(z[:,1],z[:,0])/TAU;self.pts={}
        zz,_=self.native(0.);self.lower=2*bank.RNEW*np.sin(np.minimum(np.pi/2,bank.mag(zz[self.i]-zz[self.j])/(2*bank.RNEW)))
def linecheck(W,rim,t,co):
    y=np.array([.01212,.02813,.05109,.08433]);v=np.array([.00934,.23411,.47487,.72124])
    def vals(y,v):
        X,_=transport(W,rim,t,y,v,co);return X
    h=1.5e-6;x=vals(y,v);yp,ym=vals(y+h,v),vals(y-h,v);up,um=vals(y,v+h/TAU),vals(y,v-h/TAU)
    one=np.max(abs(np.stack(((yp[:,0]-ym[:,0]),(up[:,0]-um[:,0])),axis=1)/(2*h)-x[:,1:3]))
    two=np.max(abs(np.stack(((yp[:,1]-ym[:,1]),(up[:,1]-um[:,1]),(up[:,2]-um[:,2])),axis=1)/(2*h)-x[:,3:]))
    if one>2e-5 or two>1.5e-3:raise ArithmeticError(('Cartesian six-jet of the transported new rim',one,two))
    return [float(one),float(two)]
def main(root,aux,out):
    W,rim,co,tab,save=restore(root,aux);r=bank.RNEW
    fd=linecheck(W,rim,.57,co)
    probe=np.array([.011,.051,.319,.657,.918]);uv=np.array([.13,.041,.35,.88,.592]);fast=CommonLengths(W).actual(probe,uv)[0]
    old=bank.InitialLength(W.F,W.s).actual(probe,uv)[0]
    if np.max(abs(fast-old))>8e-10:raise ArithmeticError("independent initial tangent and the true material path metric disagree")
    options=[(a,b) for a in (.003,.008,.017,.031,.049) for b in (.085,.13,.19,.27,.36) if b>2*a]
    nr=42;m=119;ys=np.unique(np.r_[0.,.0015,.003,.006,.009,.012,.02,.032,.045,.059,.085,.13,.19,.27,.36,(np.arange(nr)+.319)*.36/nr])
    yy,vv=np.meshgrid(ys,np.arange(m)/m,indexing='ij');vv[1::2]+=.39/m;y,v=yy.ravel(),vv.ravel()
    stats=np.zeros((1+len(options),4));stats[:,3]=np.inf;worst=np.zeros((len(stats),3));fac=0.;waist_jets=0.
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,15),tab['time']]):
        t=float(t);src=W.any(t,np.c_[y,v]);z=src.eval(at(t,co))[0]
        w=Points(W.F.W.p,y,TAU*v).w
        dest,err=transport(W,rim,t,y,v,co);fac=max(fac,err)
        line=y==0.;waist_jets=max(waist_jets,float(np.max(abs(raw(w,z)[line]-dest[line]))))
        for j,opt in enumerate([None]+options):
            cand=z if opt is None or t==0. else blend(z,dest,y,w,*opt)
            g,k,mir=scorefield(cand,src.inv,r);s=[np.max(g),np.max(k),np.max(g[y<=.003]),np.min(mir)]
            if s[1]>stats[j,1]:idx=np.argmax(k);worst[j]=[t,y[idx],v[idx]]
            stats[j,:3]=np.maximum(stats[j,:3],s[:3]);stats[j,3]=min(stats[j,3],s[3])
        W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    if waist_jets>8e-7:raise ArithmeticError(('the actual new free field would change the cylinder seam',waist_jets))
    # Select from the true competing global quantities. Every candidate has exactly the same outer world.
    adj=(np.maximum(stats[:,0],save['independent']['gram'])+3*np.maximum(0.,stats[:,1]-.993)
         +2*np.maximum(0.,-stats[:,3])+.2*stats[:,2])
    order=1+np.argsort(adj[1:]);best=int(order[0]);lo,hi=options[best-1]
    meta=dict(construction='transport the actual registered initial position and its changed equal-speed waist frame, followed by one fixed quintic transition',
              fd=fd,r=r,windows=[[0.,0.]]+[list(q) for q in options],screen=stats.tolist(),worst=worst.tolist(),baseline=save['independent'],
              selected=[lo,hi],angle_factorization_maximum=fac,boundary_two_jet_maximum=waist_jets)
    out.mkdir(exist_ok=True);dst=out/'waist_frame_of_the_changed_initial_metric_in_one_registered_global_cap_position.json'
    dst.write_text(json.dumps(meta));print('CHANGED TRUE WAIST DERIVATIVE, GRAM FACTORIZATION AND NEW FULL SIX-JET',fd,fac,waist_jets,flush=True)
    print('PHYSICAL WIDTH SELECTION ON THE ACTUAL COEFFICIENT WORLD',options[best-1],stats[0],stats[best],worst[0],worst[best],flush=True)
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    curved=Spliced(W,rim,co,lo,hi);G=Paths(curved,data);E=bank.MatrixEnergy(curved,26,69)
    A=FullAudit(curved,63,193,.387);kept={}
    for t,y,v in save['kept']:kept.setdefault(float(t),set()).add((y,v))
    zero=np.zeros_like(co);tt=np.unique(np.r_[TIMES,tab['time'],np.linspace(0.,1.,31)])
    res=A.aggregate(zero,tt,G,E,kept,True,20)
    meta.update(independent=res,kept=[[t,*p] for t,loc in kept.items() for p in sorted(loc)],
                all_factorization_maximum=max([fac]+curved.errors))
    dst.write_text(json.dumps(meta))
    print('COMPLETE NEW POSITION AND FIXED MATERIAL INITIAL METRIC INCLUDING ALL CURRENT NETWORK CHORDS AND BOUNDARY ENERGIES',
          res['gram'],res['focus'],res['contact'],res['network_peak'],res['energy_peak'],res['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(p) for p in sys.argv[1:4]))
