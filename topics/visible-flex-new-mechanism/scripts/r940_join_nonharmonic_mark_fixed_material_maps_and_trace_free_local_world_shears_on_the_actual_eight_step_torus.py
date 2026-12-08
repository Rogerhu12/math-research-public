"""A complete new registered world surface on every phase of the eight-step torus.

The saved degree-five atlas stays fixed. Independent smooth maps of the
material torus preserve both anchors and can move away from harmonic gauge.
"""
from pathlib import Path
from types import SimpleNamespace
import json
import math
import time
import numpy as np
from scipy import sparse
import clarabel
import r940_reduce_the_whole_harmonic_density_defect_by_actual_nonaffine_world_motion_on_the_equal_area_rational_torus as parent
phys,atlas=parent.phys,parent.atlas
B2=atlas.B.derivative(2)
NW=32
CLOCK=np.linspace(0,1,9)


def tbase(t):
    t=np.clip(t,0.,1.)*8;j=min(7,int(t));a=t-j
    row=np.zeros(9);row[j]=1-a;row[j+1]=a
    return row


def frame_second(chart,p):
    n,m=chart.shape;c=chart.real_chart_c
    x=(p[:,0]-1/8)*n;y=p[:,1]*m;a=np.floor(x).astype(int);b=np.floor(y).astype(int)
    u=x[:,None]-a[:,None]+3-atlas.OFF;v=y[:,None]-b[:,None]+3-atlas.OFF
    z=c[((a[:,None]+atlas.OFF)%n)[:,:,None],((b[:,None]+atlas.OFF)%m)[:,None,:]].astype(float)/atlas.UNIT
    jet=[]
    for B,C,w in ((B2,atlas.B,n*n),(atlas.DB,atlas.DB,n*m),(atlas.B,B2,m*m)):
        jet.append(w*np.einsum('pi,pijc,pj->pc',B(u),z,C(v),optimize=True))
    return np.stack(jet,axis=1)[:,[0,1,1,2]].reshape(-1,2,2,2)


class Material:
    def __init__(self,marks):
        self.marks=marks
        k=[(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(2,1),(1,2),(2,-1),(1,-2),(3,1),(3,-1),(1,3),(1,-3)]
        self.freq=2*np.pi*np.array(k)
        z,_=self.raw(marks)
        self.d=z[0]-z[1];self.j=int(np.argmax(abs(self.d)))
        self.f0=z[0];self.f1=z[1];self.nd=2*len(self.d)
        w=np.tile(np.linalg.norm(self.freq,axis=1),2)
        self.weights=w+abs(self.d/self.d[self.j])*w[self.j]

    def raw(self,p):
        ph=p@self.freq.T
        f=np.column_stack([np.cos(ph),np.sin(ph)])
        g=np.concatenate([-np.sin(ph)[:,:,None]*self.freq,np.cos(ph)[:,:,None]*self.freq],axis=1)
        return f,g

    def values(self,p):
        f,g=self.raw(p)
        selector=(f[:,self.j]-self.f1[self.j])/self.d[self.j]
        return f-self.f1-selector[:,None]*self.d,g-g[:,self.j,None,:]*(self.d/self.d[self.j])[None,:,None]

    def bound(self,z):
        return float(np.max(np.einsum('k,tk->t',self.weights,np.linalg.norm(z.reshape(9,-1,2),axis=-1))))


def shear_jets(W,centers,matrices):
    p=len(W);nd=len(matrices);out=np.empty((p,6,3,nd));width=1.42
    for i,(x,A) in enumerate(zip(centers,matrices)):
        y=W[:,0]-x;h=np.exp(-np.einsum('pi,pi->p',y,y)/(2*width**2))
        b=y@A.T;tt=W[:,1:3]@A.T
        dh=-h[:,None]*np.einsum('pi,pji->pj',y,W[:,1:3])/width**2
        out[:,0,:,i]=h[:,None]*b
        out[:,1:3,:,i]=dh[:,:,None]*b[:,None,:]+h[:,None,None]*tt
        for j,(a,c) in enumerate(((0,0),(0,1),(1,1))):
            wa=W[:,1+a];wc=W[:,1+c];wac=W[:,3+j]
            dd=h*(np.einsum('pi,pi->p',y,wa)*np.einsum('pi,pi->p',y,wc)/width**4
                  -(np.einsum('pi,pi->p',wa,wc)+np.einsum('pi,pi->p',y,wac))/width**2)
            out[:,3+j,:,i]=dd[:,None]*b+dh[:,a,None]*tt[:,c]+dh[:,c,None]*tt[:,a]+h[:,None]*(wac@A.T)
    return out


class Film:
    def __init__(self):
        self.body=phys.Body();root=Path('eight-step')
        xf=np.load(next(root.rglob('actual-fixed-dyadic-harmonic-material-charts-on-all-33-stations.npz')))
        self.charts=xf['coefficients'];self.shifts=xf['shifts'];self.old=np.load(next(root.rglob('complete-harmonic-density-driven-world-and-area-correction.npz')))['controls']
        self.check=atlas.certify(self.charts)
        if not self.check['positive_everywhere']:raise ArithmeticError('parent atlas')
        self.mk=atlas.lift(self.chart(0.),phys.ANCHORS);self.material=Material(self.mk)
        self.nd=NW+self.material.nd

    def chart(self,h):
        s=np.clip(h,0,1)*32;j=min(31,int(s));a=s-j
        # The evaluating array may have noninteger entries in between the exact dyadic stations.
        # Its defining formula is the linear continuous path between the certified integer nets.
        c=(1-a)*self.charts[j]+a*self.charts[j+1]
        return SimpleNamespace(shape=c.shape[:2],real_chart_c=c)

    def phase(self,t):
        phase=self.body.phase(t);old=tbase(t)@self.old
        def base(p):
            w,v=self.body.jets(phase,p)
            return w+np.einsum('pijk,k->pij',v,old,optimize=True)
        anchors=phys.grid(8,2).reshape(-1,2)+[.021,.117]
        center=base(anchors);e=phys.unit(center[:,1]);n=phys.spin(center);f=np.cross(n,e)
        A=np.stack([e[:,:,None]*e[:,None,:]-f[:,:,None]*f[:,None,:],
                    e[:,:,None]*f[:,None,:]+f[:,:,None]*e[:,None,:]],axis=1).reshape(NW,3,3)
        C=np.repeat(center[:,0],2,axis=0)
        def jets(p):
            W=base(p);return W,shear_jets(W,C,A)
        return jets


class State:
    def __init__(self,film,h):
        self.film=film;self.h=h;self.chart=film.chart(h);self.b=tbase(h);self.raw=film.phase(h)
        self.shift=np.array([np.interp(h,np.linspace(0,1,33),y) for y in film.shifts.T])
        self.density=None
    def normalization(self,c):
        # This fixed positive quadrature is part of the new world definition. It is used
        # at every training and independent point, so there is just one actual surface.
        if self.density is None:
            W,V=self.raw(phys.grid(79,43).reshape(-1,2))
            self.density=(W[:,1:3].copy(),V[:,1:3].copy())
        T,D=self.density
        T=T+np.einsum('pijk,k->pij',D,c[:NW],optimize=True)
        g=T@T.swapaxes(-2,-1);rho=np.sqrt(np.linalg.det(g))
        dl=-.5*np.einsum('p,pij,pia,pjak->k',rho,np.linalg.inv(g),T,D,optimize=True)/np.sum(rho)
        return np.sqrt(phys.TARGET_AREA/rho.mean()),dl
    def world(self,c,p,deriv=False):
        W,V=self.raw(p);s,dl=self.normalization(c)
        W=W+np.einsum('pijk,k->pij',V,c[:NW],optimize=True)
        return s*W,(s*(V+W[:,:,:,None]*dl) if deriv else None)
    def registered(self,c,p,deriv=False):
        f,b=self.film.material.values(p);m=c[NW:].reshape(-1,2)
        goal=p+f@m+self.shift;J=np.eye(2)+np.einsum('pkj,ka->pja',b,m)
        x,Du,err=atlas.inverse(self.chart,goal)
        W,V=self.world(c,x,deriv)
        B=np.linalg.inv(Du);T=B@W[:,1:3];base=J@T
        if not deriv:return W[:,0],base,None
        M=self.film.material.nd;dv=np.empty((len(p),2,3,NW+M))
        dv[:,:,:,:NW]=np.einsum('pij,pjak->piak',J@B,V[:,1:3],optimize=True)
        H=frame_second(self.chart,x);D=W[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pijk,pka->pija',H,T,optimize=True)
        Hess=np.einsum('pir,pjs,prsa->pija',B,B,D,optimize=True)
        for j in range(2):
            # Exact change of the tangent under Q(q)=q+sum f(q) c.
            v=b.swapaxes(1,2)[:, :, None, :]*T[:,j,None,:,None]
            v+=np.einsum('pib,pba->pia',J,Hess[:,:,j],optimize=True)[:,:,:,None]*f[:,None,None,:]
            dv[:,:,:,NW+j::2]=v
        return W[:,0],base,dv


def shot(states,coeff,p,deriv=False):
    ts=[];gs=[];ds=[];marks=[]
    for state in states:
        c=state.b@coeff
        x,T,V=state.registered(c,p,deriv)
        g=T@T.swapaxes(-1,-2);gs.append(g);ts.append(T)
        if deriv:
            d=np.einsum('pia,pjak->pijk',T,V,optimize=True);ds.append(d+d.swapaxes(1,2))
        if state.h in (0.,1.):marks.append(state.registered(c,state.film.mk)[0])
    G=np.asarray(gs)
    # Exactly nine fixed material fields define H throughout all held time refinements.
    nine=np.rint(np.linspace(0,len(states)-1,9)).astype(int)
    if max(abs(states[j].h-i/8) for i,j in enumerate(nine))>1e-12:raise ValueError('fixed center clock missing')
    H=G[nine].mean(axis=0);L=np.linalg.cholesky(H);B=np.linalg.inv(L)
    S=B[None]@G@B.swapaxes(1,2)[None];eig,R=np.linalg.eigh(S)
    logs=np.log(eig);k=np.unravel_index(np.abs(logs).argmax(),logs.shape)
    a,b=marks;d0=np.linalg.norm(a[1]-a[0]);d1=np.linalg.norm(b[1]-b[0])
    diag=dict(log=float(abs(logs).max()),relative=float(abs(eig-1).max()),rms=float(np.sqrt(np.mean(logs**2))),
              worst=[states[k[0]].h,*p[k[1]].tolist(),int(k[2])],registered=float((d1-d0)/2))
    if not deriv:return diag
    return diag,G,np.array(ds),H,eig,R,B


def geo(states,c,n,m):
    pv=phys.grid(n,m).reshape(-1,2);r=[];D=[]
    for j,st in enumerate(states):
        w,_=st.world(st.b@c,pv)
        diag,unused=phys.geometry(w);r.append([diag['focal'],diag['ordinary'],diag['opposite']])
        if st.h in (0.,1.):D.append(phys.diameter(w)[0])
    return dict(minimum=np.min(r,axis=0).tolist(),diameters=list(map(float,D)),image_lower=float((D[1]-D[0])/2))


def contact_jac(states,coeff):
    nt=len(states);D=coeff.shape[1];p=phys.grid(57,31).reshape(-1,2);J=[];b=[]
    for j,st in enumerate(states):
        w,v=st.world(st.b@coeff,p,True);_,groups=phys.geometry(w)
        pair=phys.diameter(w)[1] if j==0 else None;r=parent.active(w,groups,pair)
        sel=np.flatnonzero(r<.045);dv=np.zeros((len(sel),NW))
        for d in range(NW):
            ep=2e-6
            dv[:,d]=(parent.active(w+ep*v[:,:,:,d],groups,pair)[sel]-parent.active(w-ep*v[:,:,:,d],groups,pair)[sel])/(2*ep)
        cols=np.zeros((len(sel),nt,D));cols[:,j,:NW]=-dv
        J.append(cols.reshape(len(sel),-1));b.append(np.maximum(r[sel]-.000009,0.))
    return np.vstack(J),np.concatenate(b)


def direction(states,coeff,p,pack):
    diag,G,ds,H,eig,R,B=pack
    nt,n,_,_,nd=ds.shape
    invmax=float(diag['log']);r=[];v=[]
    # For a simple eigenvalue, normalization y.H.y=1 gives dlog lambda =
    # y.(dG-lambda dH).y/lambda. Each nonextremal sign and both eigenvalues are priced.
    for j in range(nt):
        for k in range(2):
            f=np.log(eig[j,:,k]);order=np.argsort(abs(f))[-min(85,n):]
            for i in order:
                sg=1. if f[i]>0 else -1.
                y=B[i].T@R[j,i,:,k];q=np.einsum('a,tabk,b->tk',y,ds[:,i],y,optimize=True)
                row=-q/nt;row[j]+=q[j]/eig[j,i,k]
                r.append(sg*row.ravel());v.append(-abs(f[i]))
    r=np.asarray(r);v=np.asarray(v);d=nt*nd
    j,b=contact_jac(states,coeff)
    K=sparse.vstack([sparse.hstack([sparse.csr_matrix(r),-np.ones((len(r),1))]),
        sparse.hstack([sparse.csr_matrix(j),np.zeros((len(j),1))])],format='csc')
    q=np.r_[np.zeros(d),1.];R0=np.tile(np.r_[np.full(NW,5.),np.full(nd-NW,90.)],nt)
    kp=sparse.eye(d+1,format='csc')
    trust=np.tile(np.r_[np.full(NW,.009),np.full(nd-NW,.00032)],nt)
    K=sparse.vstack([K,kp,-kp],format='csc');rhs=np.r_[v,b,trust,1.,trust,0.]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=75;opts.tol_gap_abs=3e-8
    sol=clarabel.DefaultSolver(sparse.diags(np.r_[R0,1.e-6],format='csc'),q,K,rhs,[clarabel.NonnegativeConeT(len(rhs))],opts).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(sol.status))
    return np.asarray(sol.x[:-1]).reshape(nt,nd),dict(status=str(sol.status),predicted=float(sol.x[-1]),geometric=len(j),spectral=len(r))


def main():
    tic=time.monotonic();film=Film();coeff=np.zeros((9,film.nd));history=[]
    ts=[State(film,x) for x in np.linspace(0,1,9)]
    # Reuse the same nine stationary objects. Every evaluation has the same normalization rule.
    vs=[ts[j//2] if j%2==0 else State(film,j/16) for j in range(17)]
    p=phys.grid(51,29).reshape(-1,2);heldp=(phys.grid(73,39).reshape(-1,2)+[.312/73,.411/39])%1
    before=shot(vs,coeff,heldp);hist=before;initial_geo=geo(vs,coeff,65,35);best_geo=initial_geo
    for it in range(7):
        # Reinsert actual held material sites into the nine true tangent systems.
        p=np.unique(np.vstack([p,hist['worst'][1:3]]),axis=0)
        pack=shot(ts,coeff,p,True);delta,inf=direction(ts,coeff,p,pack)
        row=dict(iteration=it,old=pack[0],cone=inf,trial=[])
        if delta is None:history.append(row);break
        accepted=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            z=coeff+alpha*delta;norm=film.material.bound(z[:,NW:])
            if norm>.49:row['trial'].append([alpha,'map norm',norm]);continue
            train=shot(ts,z,p)
            if train['log']>=pack[0]['log']-1.e-6:row['trial'].append([alpha,'train',train]);continue
            hold=shot(vs,z,heldp)
            if hold['log']>=hist['log']-2.e-6 or hold['registered']<.3*phys.D_MAX+.004:
                row['trial'].append([alpha,'held',hold]);continue
            g=geo(vs,z,65,35)
            if min(g['minimum'])<max(phys.R+2e-5,min(initial_geo['minimum'])-.00038) or g['diameters'][0]>phys.D_MAX+.00001:
                row['trial'].append([alpha,'world',g]);continue
            coeff=z;hist=hold;best_geo=g;accepted=True
            row['trial'].append([alpha,'accepted',hold,g])
            break
        history.append(row);print('PHYSICAL AND MATERIAL',it,accepted,hist,flush=True)
        np.savez_compressed('actual-anchored-material-and-anisotropic-world-coefficients.npz',controls=coeff,phase=CLOCK,anchors=film.mk)
        Path('complete-nonharmonic-physical-history.json').write_text(json.dumps(history))
        if not accepted:break
    full=[vs[j//2] if j%2==0 else State(film,j/32) for j in range(33)]
    ans=shot(full,coeff,(phys.grid(99,51).reshape(-1,2)+[.319/99,.27/51])%1);g=geo(full,coeff,91,47)
    final=dict(old=before,held=hist,held_geometry=best_geo,independent=ans,independent_geometry=g,
        density_grid=[79,43],fixed_metric_times=CLOCK.tolist(),anchor_error=float(abs(film.material.values(film.mk)[0]).max()),
        material_identity_perturbation_upper=film.material.bound(coeff[:,NW:]),previous_certified_determinant=film.check,
        new_world_change=float(abs(coeff[:,:NW]).max()),new_material_change=float(abs(coeff[:,NW:]).max()),elapsed=time.monotonic()-tic)
    Path('complete-moving-world-and-anchored-material-result.json').write_text(json.dumps(final))
    print('RESULT '+json.dumps(final,separators=(',',':')),flush=True)
if __name__=='__main__':main()
