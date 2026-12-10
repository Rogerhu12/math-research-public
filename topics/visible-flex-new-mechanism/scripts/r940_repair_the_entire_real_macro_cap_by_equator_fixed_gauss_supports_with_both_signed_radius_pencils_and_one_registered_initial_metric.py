"""Equator-fixed Gauss support corrections of the recorded, actually attained macro cap."""
from pathlib import Path
import sys
import json
from functools import lru_cache
import numpy as np
from scipy import sparse
import clarabel
from r940_evaluate_equator_fixing_gauss_supports_with_a_concave_sphere_area_and_a_linear_total_mean_curvature import EquatorFields
from r940_apply_a_true_parallel_cap_with_the_waist_perimeter_restored_and_reconstruct_its_cartesian_material_two_jets_on_star_rays import Acquired,oriented,ray_world,raw,normalized,report,inverse_frame,price,R
from r940_advance_the_actual_macro_clock_from_a_saved_partial_waist_preparation_with_every_rejected_curvature_foot_in_the_next_cone import Bank,distinct
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import pk

class Parent(Acquired):
    def __init__(self,root,aux):
        super().__init__(root,aux);s=report(aux,'signed-parallel-waist-and-actual-ray-registered-full-cap.json')
        if abs(s['parent']-self.newq)>1e-13:raise ValueError('wrong parallel cap parent')
        profile=s['piecewise_linear_signed_offset']
        if not profile:raise ValueError('the newly tested stationary parent failed its independent signed surface audit')
        self.start,self.offset=map(float,profile[-1]);self.shift=self.start-self.q
        self.fields=EquatorFields();self.independent=s
        prior=report(aux,'continued-macro-with-the-actual-partial-shape-and-every-new-focal-foot.json')
        self.clock=np.asarray(prior['macro_times']);self.saved_coeff=np.asarray(prior['coefficients'])
        if len(self.saved_coeff)!=len(self.clock) or abs(self.clock[-1]-self.start)>1e-12:raise ValueError('different acquired stationary history')
    def field(self,y,u,t):
        if t<0 and self.offset==0:
            q=self.start+t;k=int(np.clip(np.searchsorted(self.clock,q,side='right')-1,0,len(self.clock)-2))
            f=np.clip((q-self.clock[k])/(self.clock[k+1]-self.clock[k]),0.,1.);c=(1-f)*self.saved_coeff[k]+f*self.saved_coeff[k+1]
            vals=[];left=[];ww=[]
            for j in range(0,len(y),120):
                b=self.pack(y[j:j+120],u[j:j+120]);left.append(b.left);vals.append(self.P.at(self.from_pack(b,self.shift+t),1.,c));ww.append(b.wfull)
            return np.concatenate(left),np.concatenate(vals),[np.concatenate([z[j] for z in ww]) for j in range(4)]
        A,X,w=self.batch(y,u,self.shift+t)
        if self.offset==0:return A,X,w
        ids=np.flatnonzero(y<.94)
        if not len(ids):return A,X,w
        ww=[z[ids] for z in w];k=ray_world(self,y[ids],u[ids],self.shift+t,self.offset,A[ids],X[ids],ww)
        if not k or 'world' not in k:raise ArithmeticError(('saved signed-parallel chart inversion',k))
        D=raw(ww,k['world']-X[ids]);z=np.clip((y[ids]-.78)/.16,0.,1.)
        b=1-10*z**3+15*z**4-6*z**5;by=-30*z*z*(1-z)**2/.16;byy=-60*z*(1-z)*(1-2*z)/.16**2
        Q=b[:,None,None]*D;Q[:,1]+=by[:,None]*D[:,0];Q[:,3]+=2*by[:,None]*D[:,1]+byy[:,None]*D[:,0];Q[:,4]+=by[:,None]*D[:,2]
        X=X.copy();X[ids]+=normalized(ww,Q)
        return A,X,w
    def embedded(self,y,u,t,c,base=None):
        A,H,w=self.field(y,u,t) if base is None else base
        if not np.any(c):return A,H,0.
        n,U,S=oriented(H);ids=np.flatnonzero(abs(n[:,2])<float(self.fields.limit))
        # On the complement the support and its first two derivatives vanish. The same true surface is returned there.
        if not len(ids):return A,H,0.
        h=H[ids];g=h[:,0];a=y[ids].copy();b=u[ids].copy();lam=np.ones(len(ids))
        for it in range(13):
            if it==0:V=h;hw=[z[ids] for z in w]
            else:_,V,hw=self.field(a,b,t)
            n,U,S=oriented(V)
            Y,n,W,U,K,_=self.fields.change(V,n,U,S,c)
            err=Y-lam[:,None]*g;mass=float(np.max(np.linalg.norm(err,axis=1)))
            if mass<4e-11:break
            d=np.linalg.solve(np.stack((W[:,0],W[:,1],-g),axis=2),-err[:,:,None])[:,:,0]
            rho=np.sqrt(np.maximum(1-a,2e-16));step=(-d[:,0]/(2*rho*hw[0])+1j*rho*d[:,1]/hw[1])*np.exp(1j*b)
            gain=np.minimum(1.,.07/np.maximum(abs(step),1e-30));v=rho*np.exp(1j*b)+gain*step
            a=np.clip(1-abs(v)**2,0.,1-3e-14);b=np.angle(v)%(2*np.pi);lam+=gain*d[:,2]
        if mass>4e-8 or np.min(lam)<=0:raise ArithmeticError(('support ray branch',mass,np.min(lam)))
        den=(n*g).sum(axis=1)
        if min(den)<=0:raise ArithmeticError('nonpositive normal at ray')
        l1=-(h[:,1:3]*n[:,None]).sum(axis=2)*lam[:,None]/den[:,None]
        T=lam[:,None,None]*h[:,1:3]+l1[:,:,None]*g[:,None];F=H.copy();F[ids,0]=lam[:,None]*g;F[ids,1:3]=T
        Tc=T@U.transpose(0,2,1);II=Tc@K@Tc.transpose(0,2,1)
        for j,(i,k) in enumerate(((0,0),(0,1),(1,1))):
            v=lam[:,None]*h[:,j+3]+l1[:,i,None]*h[:,k+1]+l1[:,k,None]*h[:,i+1]
            F[ids,j+3]=v+g*((II[:,i,k]-(v*n).sum(axis=1))/den)[:,None]
        return A,F,mass

def quadrature(M,t,n=36,k=73):
    # The cylinder is identical, hence cancels in both signed differences.
    l,w=np.polynomial.legendre.leggauss(n);v=(l+1)/2
    y,u=np.meshgrid(1-v**2,2*np.pi*(np.arange(k)+.31)/k,indexing='ij')
    A,X,weights=M.field(y.ravel(),u.ravel(),t);factor=np.repeat(2*v*w*2*np.pi/k,k)*weights[0]*weights[1]
    row=[]
    for F in (A,X):
        normal,U,S=oriented(F);jac=np.linalg.norm(np.cross(F[:,1],F[:,2]),axis=1)
        area=factor*jac;H=np.trace(S,axis1=1,axis2=2)/2;K=np.linalg.det(S)
        h=M.fields.field(normal,U)[0]
        row.append((float(area.sum()),float(area@H),float(area@np.maximum(0,K)),-2*(area*H)@h))
    return row

class Oracle:
    def __init__(self,M,n,m,shift,seeds):
        B=Bank(M,n,m,shift,seeds);self.M=M;self.y=B.y;self.u=B.u;self.pole=B.pole;self.cache={}
        G=M.pack(np.array([.51]),np.array([.0]))
        ax=np.array([[1,1,1],[1,1,-1],[1,-1,0],[0,0,1],[1,1,0],[1,-1,0]])
        p=G.pole*(1+M.c@ax);pn=np.cross(p[0],p[1]);pn/=np.linalg.norm(pn)
        if abs(pn[2])<=float(M.fields.limit):raise ValueError(('pole outside unchanged normal belt',pn))
    def underlying(self,t):
        if t not in self.cache:
            if len(self.cache)>9:self.cache.clear()
            self.cache[t]=self.M.field(self.y,self.u,t)
        return self.cache[t]
    def exact(self,t,c,balls):
        A,F,err=self.M.embedded(self.y,self.u,t,c,self.underlying(t))
        row,g,kk=price(np.stack((A,F)),R,balls);n=np.cross(F[:,1],F[:,2]);nz=abs(n[:,2])/np.linalg.norm(n,axis=1)
        out=dict(q=float(self.M.start+t),peak=float(max(row['peak'],self.pole)),focus=float(max(row['focal'])),
                 mirror=float(np.min(F[:,0,2]-R*nz)),support=float(min(row['support'])),ray=err)
        if balls:
            out.update(ordinary=float(max(v[0] for v in row['held_ordinary_and_opposite'])),opposite=float(min(v[1] for v in row['held_ordinary_and_opposite'])))
        T=inverse_frame(A[:,1:3])@F[:,1:3];debt=np.abs(np.linalg.eigvalsh(T@T.transpose(0,2,1))-1).max(axis=1)
        ids=np.unique(np.r_[np.argsort(debt)[-16:],np.argsort(kk[-1])[-30:],np.argmin(F[:,0,2]-R*nz)])
        out['max_foot']=[float(self.y[kk[-1].argmax()]),float(self.u[kk[-1].argmax()])]
        return out,set(map(int,ids))
    def physical(self,t):
        A,F,w=self.underlying(t);N,U,S=oriented(F);h,g,C=self.M.fields.field(N,U)
        L=inverse_frame(A[:,1:3]);T=L@F[:,1:3];V=self.M.fields.ray_velocity(F,N,U,S)
        V=np.einsum('nij,njak->niak',L,V);D=np.einsum('nia,njak->nijk',T,V);D+=D.transpose(0,2,1,3).copy()
        G=T@T.transpose(0,2,1);G1,G2=list(self.M.fields.pencils(F,N,U,S,R))
        return G,D,G1,G2,(F[:,0]*N).sum(axis=1),h

class Cone:
    def __init__(self,n):
        self.n=n;self.rows=[];self.val=[];self.cones=[]
    def add(self,a,b,C):
        self.rows.append(sparse.csc_matrix(-a));self.val.extend(np.ravel(b));self.cones.append(C)
    def num(self,a,b):self.add(a.reshape(1,-1),[b],clarabel.NonnegativeConeT(1))
    def metric(self,A,W,ep):
        b=pk(A);z=np.c_[pk(W.transpose(2,0,1)).T,[ep,0.,0.]];self.add(z,b,clarabel.SecondOrderConeT(3))
    def solve(self,M,t,data,sets,areas,radius,penalty):
        n=self.n
        for (G,D,p,m,support,h),sites in zip(data,sets):
            for i in sorted(sites):
                for sg in (1.,-1.):self.metric(sg*(G[i]-np.eye(2)),sg*D[i],1.)
                for f,J in (p,m):self.metric(f[i]-radius*np.eye(2),J[i],0.)
                self.num(np.r_[h[i],0.],support[i]-R-.001)
        q0,q1=areas;a0,m0,k0,unused=q0;a1,m1,k1,g=q1;Q=M.fields.area_q
        # The true sphere quadratic is independent of this world. Input source area/mean use the logged physical quadrature.
        U=np.linalg.cholesky(Q).T;row=np.r_[g,a0];b=a1-a0+1e-5
        self.add(np.vstack([row,row,np.c_[2*U,np.zeros(n)]]),np.r_[b+1,b-1,np.zeros(n)],clarabel.SecondOrderConeT(n+2))
        self.num(np.r_[-g,a0],a0-a1+1e-5)
        if penalty:
            e=M.fields.mean
            for sign in (-1.,1.):self.num(np.r_[sign*e,penalty],sign*(m0-m1)+.00008)
        for sign in (-1.,1.):self.add(np.c_[sign*np.eye(n),np.zeros(n)],np.full(n,.070),clarabel.NonnegativeConeT(n))
        self.num(np.r_[np.zeros(n),1.],0.)
        SS=clarabel.DefaultSettings();SS.verbose=False;SS.max_iter=140
        opt=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.24),0.],format='csc'),np.r_[np.zeros(n),1.],sparse.vstack(self.rows,format='csc'),np.asarray(self.val),self.cones,SS)
        r=opt.solve();return np.array(r.x[:n]) if str(r.status) in ('Solved','AlmostSolved') else None

def good(v,balls=True):
    return (v['focus']<1 and v['support']>R and v['mirror']>=0 and
            (not balls or (v['ordinary']<1.000003 and v['opposite']>.999997)))

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Parent(root,aux);F=M.fields;seeds=distinct(M.contacts,24)
    W=Oracle(M,22,35,.347,seeds);H=Oracle(M,34,51,.601,seeds);B=Oracle(M,54,79,.848,seeds)
    C=np.zeros(F.n);A=B.exact(0.,C,True);budget=max(M.reference,A[0]['peak']);path=[];trials=[];at=0.;gap=.003
    audit=dict(input_q=M.start,signed_parent=M.offset,initial=A[0],peaks=budget,exponents=F.exponents,steps=path,trials=trials)
    file=out/'equator-fixed-supports-on-the-complete-macro-sphere-and-signed-ray-metric.json';file.write_text(json.dumps(audit))
    print('TRUE FIXED CYLINDER, POLE AND GAUSS SUPPORT SOURCE',M.start,M.offset,A[0],F.n,flush=True)
    if not good(A[0]):
        recovery=[]
        for q in reversed(M.clock[:-1]):
            at=float(q-M.start);rr=B.exact(at,C,True)[0];recovery.append(rr)
            if good(rr):break
        audit['actual_old_knots_rechecked']=recovery;file.write_text(json.dumps(audit))
        if not recovery or not good(recovery[-1]):return
        path.append(dict(q=M.start+at,coeff=C.tolist(),rechecked=True));print('RETAINED ACTUAL EARLIER PREFIX',recovery[-1],flush=True)
    for it in range(13):
        to=min(at+gap,1-M.start)
        if to<at+2e-6:break
        data=[V.physical(to) for V in (W,H)];areas=quadrature(M,to);sets=[V.exact(to,C,False)[1] for V in (W,H)]
        record=dict(at=M.start+at,to=M.start+to,area=[v[:3] for v in areas],choices=[]);trials.append(record)
        candidate=[C.copy()]
        for j,(margin,Mweight) in enumerate(((.002,0.),(.00045,3.),(.00009,0.))):
            v=Cone(F.n).solve(M,to,data,sets,areas,margin,Mweight)
            if v is None:continue
            candidate.extend(C+s*(v-C) for s in (1.,.6,.3,.12))
            try:
                for V,ids in zip((W,H),sets):ids.update(V.exact(to,v,False)[1])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
        # The exact two-integral return is tested as an extra physical proposal, never as a substitute for the three Gram entries.
        exact=[]
        for c in candidate:
            cc,details=F.common_integrals(areas,c)
            if cc is not None and np.max(abs(cc))<.16:exact.append(cc)
        record['two_integral_section']=details;candidate.extend(exact)
        ranks=[]
        for c in candidate:
            try:a,ids=H.exact(to,c,False)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
            ranks.append((max(0,a['focus']-.99968)*12+a['peak']+max(0.,R-a['support']),c))
        chosen=None
        for _,c in sorted(ranks,key=lambda v:v[0])[:3]:
            rows=[];nextat=at;newPeak=budget
            for f in np.linspace(0.,1.,9):
                t=at+(to-at)*f;z=C+f*(c-C)
                try:rr,ids=B.exact(t,z,True)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:rows.append(dict(failed=str(e)));break
                rows.append(rr)
                if not good(rr) or rr['peak']>budget+.0035:break
                nextat=t;newPeak=max(newPeak,rr['peak'])
            record['choices'].append(dict(trial=c.tolist(),rows=rows))
            if nextat>at:
                z=C+(nextat-at)/(to-at)*(c-C)
                if chosen is None or (nextat,-newPeak)>(chosen[0],-chosen[1]):chosen=nextat,newPeak,z
        if chosen:
            at,budget,C=chosen;path.append(dict(q=M.start+at,coeff=C.tolist(),peak=budget));gap=min(.04,gap*(1.35 if at==to else .55))
            np.savez_compressed(out/'last-real-complete-equator-fixed-support.npz',q=M.start+at,c=C)
        else:gap*=.48
        file.write_text(json.dumps(audit));print('ACTUAL SIGNED-RADIUS SUPPORT STEP AND MATERIAL CURVE',it,M.start+at,budget,gap,record['area'],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
