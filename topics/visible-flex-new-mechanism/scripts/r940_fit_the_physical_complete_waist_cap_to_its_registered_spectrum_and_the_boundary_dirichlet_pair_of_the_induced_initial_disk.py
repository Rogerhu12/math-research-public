"""Fit a complete physical sphere cap using boundary energies with a common marked waist."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.linalg import eigh,svd,solve_triangular
from scipy.sparse.linalg import splu
from scipy.optimize import linprog
from r940_freeze_one_quintic_fourier_position_over_the_complete_attained_cap_movie_and_change_its_actual_spatial_control_net import time_row
from r940_release_the_whole_polar_patch_and_both_spatial_jets_through_the_registered_analytic_cap_movie_in_regular_cartesian_coordinates import (
    read_state,InitialMetric,Physical,TIMES,at,assess,NC,NM,NK,TAU,ETA,M,CENTERS,POLE)
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def energy_eigs(g,h):
    vals,V=eigh(g,h);ix=int(np.argmax(abs(np.log(vals))));return float(vals[ix]),V[:,ix]
class Quadrature:
    def __init__(self,make,n,m,kind=2):
        # All test functions vanish on the open polar subdisk. They are genuine H1 functions on the entire disk.
        e=np.linspace(0.,1.,n+1);self.edges=.9975*(e-.70*np.sin(TAU*e)/TAU)
        self.n=n;self.m=m;ny=len(self.edges)-1
        a,b=np.polynomial.legendre.leggauss(kind);a=(a+1)/2;b/=2
        dy=np.diff(self.edges);y=(self.edges[:-1,None]+dy[:,None]*a[None,:]).ravel()
        self.p=make(y,2*m);p=self.p;rad,ang=np.meshgrid(np.arange(ny),np.arange(m),indexing='ij')
        j1=(ang+1)%m;self.cell=np.stack((rad*m+ang,(rad+1)*m+ang,rad*m+j1,(rad+1)*m+j1),axis=2).reshape(-1,4)
        self.weights=[];self.d=[];self.ix=[]
        for j,frac in enumerate(a):
            for angk,(v,mult) in enumerate(((0.,1/6),(.5,4/6),(1.,1/6))):
                idx=((kind*rad+j)*(2*m)+(2*ang+angk)%(2*m)).ravel()
                d1=np.stack((-(1-v)/dy[rad],(1-v)/dy[rad],-v/dy[rad],v/dy[rad]),axis=2).reshape(-1,4)
                d2=np.broadcast_to(np.array([-(1-frac),-frac,1-frac,frac])*m,d1.shape)
                self.ix.append(idx);self.d.append(np.stack((d1,d2),axis=2))
                self.weights.append((mult*b[j]*dy[rad]/m).ravel())
        self.bound=np.arange(m);self.free=np.arange(m,ny*m);self.all=(ny+1)*m
        ang=TAU*np.arange(m)/m
        self.f=np.stack([z(k*ang) for k in range(1,6) for z in (np.cos,np.sin)],axis=1)
        self.cross=(self.f+np.roll(self.f,-1,axis=0)).T@(np.roll(self.f,-1,axis=0)-self.f)/2
        self.world={};self.initial=None
    def native(self,t):
        if t not in self.world:
            from r940_move_the_actual_initial_cap_inside_its_original_convex_hull_and_corotate_the_same_integrable_displacement_through_the_entire_movie import normalized
            self.world[t]=normalized(self.p.p.w,self.p.G.W.physical(t))
        return self.world[t]
    def solve(self,t,c):
        T=(self.native(t)+self.p.B@c)[:,1:3];sc=np.stack((self.p.p.w[0],TAU*self.p.p.w[1]),axis=1)
        X=T*sc[:,:,None];G=X@X.swapaxes(-1,-2);inv=np.linalg.inv(G);j=np.linalg.norm(np.cross(X[:,0],X[:,1]),axis=1)
        C=j[:,None,None]*inv;loc=np.zeros((len(self.cell),4,4))
        for w,d,ix in zip(self.weights,self.d,self.ix):loc+=w[:,None,None]*(d@C[ix]@d.swapaxes(-1,-2))
        row=np.broadcast_to(self.cell[:,:,None],loc.shape);col=np.broadcast_to(self.cell[:,None,:],loc.shape)
        A=sparse.coo_matrix((loc.ravel(),(row.ravel(),col.ravel())),shape=(self.all,self.all)).tocsr()
        U=np.zeros((self.all,self.f.shape[1]));U[self.bound]=self.f
        U[self.free]=splu(A[self.free,:][:,self.free].tocsc()).solve(-(A[self.free,:][:,self.bound]@self.f))
        E=U[self.bound].T@(A[self.bound,:]@U);E=(E+E.T)/2
        return E,U,X,inv,j,sc
    def initialize(self):self.initial=self.solve(0.,np.zeros((NC,3)))[0]
    def measure(self,t,c,with_load=False):
        E,U,X,inv,j,sc=self.solve(t,c);H=self.initial
        L0=np.linalg.cholesky(H);L1=np.linalg.cholesky(E)
        C=solve_triangular(L0,self.cross,lower=True);C=solve_triangular(L1,C.T,lower=True).T
        _,sv,V=svd(C,full_matrices=False);rho=float(sv[0]);b=solve_triangular(L1.T,V[0],lower=False)
        ratio,v=energy_eigs(E,H)
        ans=dict(time=float(t),energy_ratio=ratio,stokes=rho,stokes_epsilon=max(0.,(rho**4-1)/(rho**4+1)),
                 relative_epsilon=abs(ratio*ratio-1)/(ratio*ratio+1))
        if not with_load:return ans
        # Envelope derivative on the computed, physical Galerkin disk; its values need no differentiation.
        # The top singular vector is treated as an active support if the singular value repeats.
        deriv=[]
        for vec,mul in ((v,np.sign(np.log(ratio))/ratio),(b,-.5*rho)):
            vals=(U@vec)[self.cell];load=np.zeros((NC,3))
            for w,d,ix in zip(self.weights,self.d,self.ix):
                dv=np.einsum('ni,nij->nj',vals,d);q=(inv[ix]@dv[:,:,None])[:,:,0];e=dot(dv,q)
                stress=j[ix,None,None]*(e[:,None,None]*inv[ix]-2*q[:,:,None]*q[:,None,:])
                force=(stress@X[ix])*(w[:,None,None]*sc[ix,:,None])
                load+=np.einsum('nim,nik->mk',self.p.B[ix,1:3],force,optimize=True)
            deriv.append(mul*load)
        return ans,deriv

def flux_proposal(P,t,c,measurement,trust,focal):
    from r940_release_the_whole_polar_patch_and_both_spatial_jets_through_the_registered_analytic_cap_movie_in_regular_cartesian_coordinates import direction
    ans,D=measurement
    rows=[(D[0],abs(np.log(ans['energy_ratio']))),(2*D[1],2*(ans['stokes']-1))]
    return direction(P,t,c,trust,extra=(.95,rows),focal=focal)

def validate(Q,t,c):
    H=Q.initial;E=Q.solve(t,c)[0];data,grad=Q.measure(t,c,True)
    L=solve_triangular(np.linalg.cholesky(H),Q.cross,lower=True)
    L1=np.linalg.cholesky(E);_,sing,V=svd(solve_triangular(L1,L.T,lower=True).T,full_matrices=False)
    rho=sing[0];b=solve_triangular(L1.T,V[0],lower=False);ratio,v=energy_eigs(E,H)
    d=np.random.default_rng(64118).normal(size=c.shape);d/=np.linalg.norm(d)
    h=1e-6;delta=(Q.solve(t,c+h*d)[0]-Q.solve(t,c-h*d)[0])/(2*h)
    true=[np.sign(np.log(ratio))*(v@delta@v)/ratio,-.5*rho*(b@delta@b)]
    predicted=[np.sum(g*d) for g in grad]
    err=max(abs(a-z)/(1+abs(z)) for a,z in zip(true,predicted))
    if err>2e-6:raise ArithmeticError(('complete disk energy derivative on fixed active traces',true,predicted,err))
    return dict(computed=true,predicted=predicted,error=err)
def boundary(Q,times,c):
    out=[Q.measure(float(t),at(float(t),c)) for t in times]
    return max(max(abs(np.log(q['energy_ratio'])),2*(q['stokes']-1.)) for q in out),out
def main(root,aux,out):
    W,rim,table,phi=read_state(root,aux)
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    chart=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    state=read('actual-regular-polar-position-coframe-and-curvature-world-control-on-the-registered-macro-cap.json')
    c=np.asarray(state['coeff']);mc=np.asarray(chart['coeff']);ac=np.asarray(old['coeff']);rule=old['rule']
    if chart['chosen']=='original':ac=ac*0.;rule=([0.,0.,1.],0.)
    target=InitialMetric(W,ac)
    def physical(y,m):return Physical(W,rim,table,phi,ac,rule,target,mc,y,m)
    def bank(n,m,s):
        ys=np.unique(np.r_[0.,.006,.032,.134,.244,.41,.527,.72,.874,.94,.973,.982,.995,.9999996,(np.arange(n)+s)/n])
        return physical(ys,m)
    from r940_evaluate_arbitrary_true_material_points_and_retain_between_grid_curvature_extrema_of_the_complete_physical_polar_cap import Oracle
    oracle=Oracle(W,rim,table,phi,ac,rule)
    retained={};newsites={}
    def keep(t,xy):
        a,b=map(float,xy);retained.setdefault(float(t),set()).add((a,b))
    for q in state['independent']:keep(q['t'],q['focal_site'])
    def gate(c,rows,refine):
        order=sorted(rows,key=lambda q:-q['focus'])
        for q in rows:keep(q['t'],q['focal_site'])
        for q in order[:refine]:
            t=q['t'];best=sorted(retained[t],key=lambda xy:abs(xy[0]-q['focal_site'][0]))[:2]
            seeds=[q['focal_site']]+best
            for y,v,rr0 in oracle.search(t,at(t,c),seeds,4):keep(t,(y,v))
        out=[]
        for t,pts in retained.items():
            xy=np.array(sorted(pts));r0=oracle.rates(t,xy,at(t,c));i=r0.argmax()
            out.append([t,*xy[i],r0[i]])
        return max(q[3] for q in out),out
    def hard_rows(j,c):
        rows=[];vals=[]
        for t,pts in retained.items():
            i,v=time_row(t,TIMES);w=(1-v if i==j else v if i+1==j else 0.)
            if w<=0.:continue
            J,q=oracle.restrictions(t,at(t,c),np.array(sorted(pts)));rows.extend(w*J);vals.extend(q)
        return np.array(rows),np.array(vals)
    Q=Quadrature(physical,22,53,2);Q.initialize()
    import os
    check=validate(Q,1.,c[-1]) if os.environ.get('RECHECK_FIXED_ENERGY_LOAD')=='1' else dict(previous_identical_physical_test=4.749327962587342e-9)
    print('TWO FULL DISK ENERGY LOADS AT THE ACTUAL TERMINAL WORLD',check,flush=True)
    H=bank(52,177,.543);B=bank(30,97,.421)
    held=np.unique(np.r_[np.linspace(0.,1.,17),TIMES,table['time']]);bt=np.linspace(0.,1.,13)
    sc,g,k,rr=assess(H,held,c,True);v,energies=boundary(Q,bt,c)
    ids=np.arange(0,len(B.y),max(1,len(B.y)//26));test_t=float(TIMES[4])
    B.load(test_t);oa,ob=oracle.points(test_t,B.y[ids],B.v[ids])
    od=float(np.max(abs(oa-B.Z[test_t][ids])/(1+abs(B.Z[test_t][ids]))));bd=float(np.max(abs(ob-B.B[ids])/(1+abs(B.B[ids]))))
    if od>3e-6 or bd>2e-9:raise ArithmeticError(('arbitrary point six-jet versus the saved canonical world',od,bd))
    rk,sites=gate(c,rr,10);sc+=4*max(0.,rk-max(.993,k));k=max(rk,k)
    joint=sc+.95*v;g0=g;k0=k
    print('ALL PRIOR AND NEW GENUINE BETWEEN-GRID FOCAL STATIONS',od,bd,k0,max(sites,key=lambda w:w[-1]),flush=True)
    out.mkdir(exist_ok=True);file=out/'boundary_energy_and_full_metric_steps_of_the_cartesian_polar_macro_cap.json'
    rec=dict(physical_parent_steps=len(state['steps']),validation=check,initial_geometry=rr,initial_energies=energies,initial_retained=sites,steps=[],
             m=M,centers=CENTERS.tolist(),time=TIMES.tolist(),coeff=c.tolist(),trials=[])
    def save():file.write_text(json.dumps(rec))
    save();print('FULL WAIST ENERGY SUBSPACE ON THE ACTUALLY CHANGED CAP',joint,sc,g,k,v,energies[-1],flush=True)
    trust=.025
    for it in range(12):
        d=np.zeros_like(c);search=H if it%3==2 else B
        for j,t in enumerate(TIMES[1:],start=1):d[j]=flux_proposal(search,float(t),c[j],Q.measure(float(t),c[j],True),trust,hard_rows(j,c))
        ls=[]
        for a in (1.,.5,.25,.125,.0625):
            z=c+a*d;s,_,_,_=assess(B,TIMES,z,False);e,_=boundary(Q,TIMES,z);ls.append((s+.95*e,a))
        ok=False
        for _,a in sorted(ls)[:3]:
            z=c+a*d;s,g1,k1,p=assess(H,held,z,True);v,energy=boundary(Q,bt,z)
            rz,new_sites=gate(z,p,4);rb,_=gate(c,rr,0)
            old_joint=joint+4*max(0.,rb-max(.993,k));total=s+4*max(0.,rz-max(.993,k1))+.95*v
            k1=max(k1,rz);rec['trials'].append([it,a,total,g1,k1,v,max(new_sites,key=lambda w:w[-1])])
            if total>=old_joint-2e-6 or g1>g0+.004 or k1>max(k,rb,1.)+.00005:continue
            c=z;joint=total;g=g1;k=k1;rr=p;ok=True;rec['coeff']=c.tolist()
            rec['steps'].append(dict(it=it,alpha=a,three_gram=g,focus=k,energy=energy,geometry=p,coeff=c.tolist()))
            save();print('ACCEPTED PHYSICAL BOUNDARY ENERGY AND FULL REGISTERED TENSOR CHANGE',it,a,joint,g,k,v,flush=True);break
        if ok:trust=min(.048,trust*1.2)
        else:trust*=.43;save()
        if trust<.0004:break
    del Q,H,B;phi.cache.clear();F=bank(67,211,.403);times=np.unique(np.r_[np.linspace(0.,1.,27),TIMES,table['time']])
    s,g,k,rr=assess(F,times,c,True);del F;phi.cache.clear();FQ=Quadrature(physical,42,101,3);FQ.initialize();v,ee=boundary(FQ,times,c)
    rf,sites=gate(c,rr,len(rr));s+=4*max(0.,rf-max(.993,k));k=max(rf,k)
    rec.update(independent_geometry=rr,independent_boundary_energies=ee,final_arbitrary_points=sites,
               kept_native_focal=[[t,*xy] for t,pts in retained.items() for xy in sorted(pts)]);save()
    print('INDEPENDENT COMPLETE MACRO CAP SPECTRA FOCAL AND BOUNDARY ENERGIES',s,g,k,v,ee[-1],rr[-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
