"""Finite full-plane physical corrections on a marked cap at one fixed initial metric."""
from r940_recover_the_radius_forced_by_a_fixed_marked_ray_and_the_complete_metric_of_a_fifth_sphere import radius_trial
from pathlib import Path
from fractions import Fraction
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from r940_choose_the_real_world_height_direction_by_its_exact_gram_floor_and_guard_the_finite_surface_with_its_affine_raw_normals import Parent,Heights,Cones,contacts
from r940_change_the_entire_attained_fixed_metric_cap_by_a_two_dimensional_height_with_its_true_darboux_and_focal_response import Vertical
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import Table,report,audit,pk

class Acquired(Parent):
    def __init__(self,root,aux):
        super().__init__(root,aux);q=report(aux,'whole_real_rank_one_window_and_tilted_world_audit.json');self.tilt=None
        files=list(aux.rglob('attained-one-direction-entire-height-with-finite-focal-and-chord-pencils.npz'))
        if bool(files)!=bool(q['chosen']) or len(files)>1:raise ValueError('acquired rank-one selection')
        if files:
            a=np.load(files[0]);P=Heights(a['time'],a['knots'][-1],a['e'])
            if not np.array_equal(a['knots'],P.knots):raise ValueError('acquired height knots')
            self.tilt=P,a['coeff']
        self.hot+=sum((v['extrema'] for j,v in q['records']),[])
    def evaluate(self,t,y,u):
        X=super().evaluate(t,y,u)
        return self.tilt[0].at(X,t,self.tilt[1]) if self.tilt else X

class Plane(Vertical):
    def __init__(self,t,hi,k):
        super().__init__(t,hi)
        take=[0,1,2,3,4,7];self.wave=self.wave[take];self.phase=self.phase[take]
        self.k=int(k);self.axes=np.eye(3)[[(k+1)%3,(k+2)%3]]
        self.shape=(len(t)-1,self.shape[1],len(take),2);self.size=int(np.prod(self.shape))
    def local(self,X,c,jet=None):
        return np.einsum('nsij,ijk,ka->nsa',self.pieces(X),c,self.axes)
    def lower(self,C):
        # Uniform infinity-norm derivative of each scalar in Cartesian coordinates.
        R=Fraction.from_float;by=[]
        for a in range(2):
            cc=C[:,:,:,a]
            hz=R(1.)-R(super().monotonic(cc,True))
            hh=sum(sum(abs(R(float(x))) for x in w)*R(float(abs(cc[:,:,j]).max())) for j,w in enumerate(self.wave))
            by.append(hz+hh)
        return float(np.nextafter(float(1-max(by)),-np.inf))

def scalar_form(X,axes):
    """Constant, derivative and exact quadratic remainder of the world determinant."""
    n=np.cross(axes[0],axes[1]);base=float(X[2]@np.cross(X[0],X[1]))
    cof=np.array([np.cross(X[1],X[2]),np.cross(X[2],X[0]),np.cross(X[0],X[1])])
    lin=(cof@axes.T).ravel();Q=np.zeros((6,6))
    for a,b,c in ((0,1,2),(1,2,0),(2,0,1)):
        w=(n@X[a])*.5
        for i,j,s in ((2*b,2*c+1,1),(2*b+1,2*c,-1)):
            Q[i,j]+=w*s;Q[j,i]+=w*s
    return base,lin,Q

def square(x,basis,axes):
    t=basis.reshape(2,6);h=axes@x
    return float(x@x),2*h@t,t.T@t

def add_forms(x,y,s):
    return tuple(a+s*b for a,b in zip(x,y))

class Solver(Cones):
    def inner(self,form,W,eps=0.):
        k,a,Q=form;vals,U=np.linalg.eigh((Q+Q.T)/2)
        # Keep the negative part. Tiny omitted signed eigenvalues are measured in the independent physical audit.
        ix=vals<0.;ell=np.r_[a@W,eps]
        if not np.any(ix):self.scalar(k,ell);return
        L=np.sqrt(-vals[ix])[:,None]*U[:,ix].T@W
        Z=np.vstack([ell,ell,np.c_[2*L,np.zeros(len(L))]])
        self.put(Z,np.r_[k+1,k-1,np.zeros(len(L))],clarabel.SecondOrderConeT(2+len(L)))
    def add(self,B,j,ids,pairs):
        t=B.ts[j]
        if t==0:return
        P=self.P;R=B.M.r;w=P.time(t);e=P.axes
        base=B.base[j];org=base[ids];X=P.at(org,t,self.C)
        J=P.pieces(org).reshape(len(ids),6,-1)
        for i,site in enumerate(ids):
            fv=X[i];T=B.L[site]@fv[1:3];dT=B.L[site]@J[i,1:3];sig=B.orientation[j]
            normal=sig*np.cross(T[0],T[1]);mag=np.linalg.norm(normal);ell=.99955*mag
            tangent=T@T.T
            def two(x):
                b=(w[:,None]*x[None,:]).ravel()
                V=np.zeros((2,2*len(b)));V[0,::2]=b;V[1,1::2]=b;return V
            W0=np.vstack([two(dT[0]),two(dT[1])])
            X3=np.empty((3,3));X3[:2]=T
            def det(h):
                X3[2]=h
                return tuple(sig*a for a in scalar_form(X3,e))
            def W(x):return np.vstack([W0,two(x)])
            zero=np.zeros_like(J[i,0]);d0=det(normal/mag)
            self.inner((d0[0]-ell,d0[1],d0[2]),W(zero))
            # Both complete metric matrices, the lower tangent and exact upper Schur with two finite coordinates.
            dG=np.empty((2,2,self.n))
            for a in (0,1):
                for b in (0,1):dG[a,b]=(e@T[a])@W0[2*b:2*b+2]+(e@T[b])@W0[2*a:2*a+2]
            v=pk(tangent-np.eye(2));z=np.c_[pk(dG.transpose(2,0,1)).T,np.array([1.,0.,0.])]
            self.put(z,v,clarabel.SecondOrderConeT(3))
            A=np.eye(2)-tangent;F=np.eye(4);F[:2,:2]=A
            vals=[];dz=[]
            for col in range(4):
                for row in range(col+1):
                    sf=1. if row==col else np.sqrt(2.)
                    vals.append(sf*F[row,col]);q=np.zeros(self.dim)
                    if col<2:q[:-1]=-sf*dG[row,col];q[-1]=float(row==col)
                    elif row<2:q[:-1]=sf*W0[2*row+col-2]
                    dz.append(q)
            self.put(np.array(dz),vals,clarabel.PSDTriangleConeT(4))
            # Each quadratic pencil is paid for all tangent directions at this material, with one block PSD.
            material=B.L[site];world_h=[];jet_load=[]
            for ia,ib in ((0,0),(0,1),(1,1)):
                x,y=material[ia],material[ib];z=np.array((x[0]*y[0],x[0]*y[1]+x[1]*y[0],x[1]*y[1]))
                world_h.append(z@fv[3:]);jet_load.append(two(z@J[i,3:]))
            W10=np.vstack([W0]+jet_load);P0=np.eye(10)[:2];P1=np.eye(10)[2:4];extract=[P0,P1]
            base_h=np.zeros((2,2));dh=np.zeros((2,2,10));qh=np.zeros((2,2,10,10))
            for isec,(ia,ib) in enumerate(((0,0),(0,1),(1,1))):
                v,l,Q=det(world_h[isec])
                take=np.r_[np.arange(4),4+2*isec,5+2*isec]
                base_h[ia,ib]=base_h[ib,ia]=v;dh[ia,ib,take]=l;dh[ib,ia,take]=l
                qh[ia,ib][np.ix_(take,take)]=Q;qh[ib,ia][np.ix_(take,take)]=Q
            for sg in (-1.,1.):
                Q=np.block([[ell*extract[j].T@extract[k]+sg*R*qh[j,k] for k in (0,1)] for j in (0,1)])
                lam,O=np.linalg.eigh(Q);select=lam<0.;Fneg=np.sqrt(-lam[select])[:,None]*O[:,select].T
                # The minus-part of the common 20D matrix gives a single simultaneous Loewner lower pencil.
                # Bound the numerical splitting discrepancy on the current coefficient trust box.
                rho=np.linalg.norm(Q-(O*lam)@O.T,np.inf)+128*np.finfo(float).eps*(1+np.linalg.norm(Q,np.inf))
                debt=rho*(self.trust*np.linalg.norm(abs(W10).sum(axis=1)))**2
                basep=ell*tangent+sg*R*base_h-debt*np.eye(2)
                linp=ell*dG+sg*R*dh@W10;U0=Fneg[:,:10]@W10;U1=Fneg[:,10:]@W10
                nb=2+len(Fneg);nrow=nb*(nb+1)//2;Fmat=np.eye(nb);Fmat[:2,:2]=basep
                vals=[];dz=sparse.lil_matrix((nrow,self.dim));rr=0
                for cb in range(nb):
                    for rb in range(cb+1):
                        sf=1. if rb==cb else np.sqrt(2.);vals.append(sf*Fmat[rb,cb])
                        if cb<2:dz[rr,:self.n]=sf*linp[rb,cb]
                        elif rb<2:dz[rr,:self.n]=sf*(U0 if rb==0 else U1)[cb-2]
                        rr+=1
                self.put(dz.tocsc(),vals,clarabel.PSDTriangleConeT(nb))
            # Actual mirror guard and positive support on the two reflected caps.
            dz=det(np.array([0.,0.,1.]));p=J[i,0]
            for sg in (-1.,1.):
                d=tuple(sg*R*a for a in dz);a=d[1].copy();a[4:]=ell*e[:,2]
                Q=d[2].copy();Q[4:,:]=0.;Q[:,4:]=0.
                self.inner((d[0]+ell*fv[0,2],a,Q),W(p))
            self.inner(det(fv[0]),W(p))
            for nn in pairs.get(int(site),[]):
                y=P.at(base[nn:nn+1],t,self.C)[0,0];d=y-fv[0]
                if d@d<1e-10:continue
                dq=P.pieces(base[nn:nn+1])[0,0].ravel()-p
                D=det(d);E=np.zeros((2,6));E[:,4:]=np.eye(2)
                G=tuple(ell*a for a in square(d,E,e))
                for sg in (-1.,1.):self.inner(add_forms(G,D,sg*2*R),W(dq))

def audit_formula():
    rng=np.random.default_rng(571);peak=0.
    for k in range(3):
        e=np.eye(3)[[(k+1)%3,(k+2)%3]]
        for i in range(73):
            X=rng.normal(size=(3,3));v=rng.normal(size=(3,2))
            b,l,Q=scalar_form(X,e);z=v.ravel()
            peak=max(peak,abs(np.linalg.det(X+v@e)-(b+l@z+z@Q@z)))
    if peak>2e-12:raise ArithmeticError(('rank-two world determinant',peak))
    return peak

def physical_check(B,P):
    rng=np.random.default_rng(419);c=rng.normal(size=P.shape[1:])*.0022
    X=B.base[-1];A=P.local(X,c);n=len(X);ids=np.flatnonzero((abs(X[:,0,2])>P.lo+.006)&(abs(X[:,0,2])<P.hi-.006))
    if len(ids)<7:raise ValueError('empty moving physical audit region')
    peak=0.
    for i in ids[::max(1,len(ids)//61)]:
        j=(i+137)%n
        for h,v in [(X[i,k],A[i,k]) for k in (3,4,5)]+[(X[j,0]-X[i,0],A[j,0]-A[i,0])]:
            raw=np.stack((X[i,1],X[i,2],h));dv=np.stack((A[i,1],A[i,2],v));z=(dv@P.axes.T).ravel()
            b,l,Q=scalar_form(raw,P.axes);lhs=np.linalg.det(raw+dv)
            peak=max(peak,abs(lhs-(b+l@z+z@Q@z))/(1+np.linalg.norm(raw+dv,axis=1).prod()))
    if peak>3e-12:raise ArithmeticError(('actual six-jet physical determinant audit',peak))
    return float(peak)

def reflected_clearance(B,P,C):
    minimum=np.inf
    for j,t in enumerate(B.ts):
        X=P.at(B.base[j],t,C);N=np.cross(X[:,1],X[:,2])
        minimum=min(minimum,float(np.min(X[:,0,2]-B.M.r*abs(N[:,2])/np.linalg.norm(N,axis=1))))
    return minimum

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Acquired(root,aux);kt=M.oldmap.t;ts=np.unique(np.r_[kt,(kt[:-1]+kt[1:])/2,.160194809375,.16125,.16248,.1631])
    P=Plane(kt,M.oldmap.hi,0);H=Table(M,P,22,35,ts,.618)
    limits=np.zeros(3)
    for X in H.base:
        T=H.L@X[:,1:3];limits=np.maximum(limits,(T*T).sum(axis=1).max(axis=0)-1)
    P=Plane(kt,M.oldmap.hi,int(limits.argmin()));H.P=P;W=Table(M,P,16,24,kt,.236)
    C=np.zeros(P.shape);sets=[W.extrema(C,3),H.extrema(C,2)];series=[C.copy()];trace=[];trust=.004
    def score(A,B):
        a=W.peak(A);b=H.peak(B);return max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2])
    base=score(W.price(C),H.price(C));cur=base
    print('TWO INTEGRABLE COORDINATES, WHOLE STATION FLOORS, EXACT DETERMINANT CHECK',M.tilt is not None,P.k,limits,base,audit_formula(),physical_check(H,P),flush=True)
    for it in range(8):
        cone=Solver(P,C,trust)
        for B,rows in zip((W,H),sets):
            for j,(t,ss) in enumerate(zip(B.ts,rows)):
                if t==0:continue
                ids=np.array(sorted(ss),int);X=P.at(B.base[j],t,C);cone.add(B,j,ids,contacts(B,j,ids,X,M.r))
        d=cone.solve()
        if d is None:
            trust*=.52
            if trust<.00007:break
            continue
        best=None
        for k in range(8):
            c=C+d*2.**-k
            if P.lower(c)<.07:continue
            A=W.price(c);B=H.price(c);res=score(A,B)
            for bank,price in zip(sets,(A,B)):
                for s,g,f,p in zip(bank,*price):s.update([int(g.argmax()),int(f.argmax()),int(p.argmin())])
            if res[0]<cur[0]-2e-8 and res[1]<max(base[1],.99996)+1e-9 and res[2]>0:
                if best is None or res[0]<best[0][0]:best=res,c,k
        if not best:
            trust*=.53
            if trust<.00007:break
            continue
        cur,C,k=best;series.append(C.copy());trace.append([it,k,*cur,P.lower(C)]);trust=min(.013,trust*1.24)
        np.savez_compressed(out/('two-plane-true-physical-move-%02d.npz'%(len(series)-1)),coeff=C,flat=P.k,time=kt,knots=P.knots,wave=P.wave,phases=P.phase)
        print('FINITE TWO-COMPONENT PHYSICAL MOVE',trace[-1],flush=True)
    F=Table(M,P,49,71,np.unique(np.r_[ts,np.linspace(0,M.end,39),.15831,.16008,.16168,.16248,.1631]),.493)
    order=sorted(range(1,len(series)),key=lambda i:F.peak(F.price(series[i]))[0]);records=[];chosen=None;gg=None;hot=list(M.hot)
    for i in [0]+order[:4]:
        zz=audit(M,P,series[i],F,hot);zz['mirror']=reflected_clearance(F,P,series[i]);hot+=zz['extrema'];records.append([i,zz])
        if i==0:gg=zz['peak']
        if i and zz['accepted'] and zz['mirror']>=0 and zz['support']>M.r and zz['peak']<gg-2e-8 and (not chosen or zz['peak']<chosen[1]):
            chosen=[i,zz['peak']];np.savez_compressed(out/'attained-finite-two-world-coordinate-correction.npz',coeff=series[i],flat=P.k,time=kt,knots=P.knots,wave=P.wave,phases=P.phase)
        print('ACTUAL TWO-COORDINATE WORLD AT INDEPENDENT MATERIALS AND TIMES',i,zz,P.lower(series[i]),flush=True)
    (out/'two-coordinate-physical-cone-and-independent-whole-time-prices.json').write_text(json.dumps(dict(saved_tilt=M.tilt is not None,coordinate=P.k,floors=limits.tolist(),work=trace,independent=records,chosen=chosen,space=len(F.y),times=len(F.ts))))
    radius_trial(M,H,F,out,reflected_clearance)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
