"""Move the Möbius parameter, signed parallel and final world affinity together.

The nine columns apply to actual positions and tangents. The physical marked
periods and the magnitude of a harmonic area character use their full
differential on the changed surface. Both endpoints stay exactly fixed.
"""
from pathlib import Path
import json,ctypes,subprocess
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.linalg import expm
from scipy.optimize import linprog
from harm_world import Periods
from exact_periods import gradient
from shoot_actual_periods_and_project_contact import Base,Bank,E,sync
from anchored_anisotropic_radius import old
from compact_world_parallel_repair import reps
from constant_area_parallel_repair import report
from special_conformal_after_periods_and_area import R

class Model:
    def __init__(self,st,y,c,axes,span,base,nm,fun):
        self.s=s=old(st,y,c,axes);self.n=n=s.n
        self.x=s.x-s.x[-nm];self.N=s.N;self.xx=(self.x*self.x).sum(1)
        self.nx=(self.x*s.N).sum(1);self.fun=fun
        u,_=sync(st.t)
        self.bound=2*s.s*np.exp(np.linalg.norm(y[:5]))*(base.f.scales[u]*span+abs(y[5]))+.26
        self.area=np.linalg.norm(np.cross(s.T[:n,0],s.T[:n,1]),axis=1).mean()
        self.shape=st.sh;self.Q=st.Q;self.q=st.q
    def world(self,p):
        b=p[:3]/self.bound;d=p[3];C=expm(np.tensordot(p[4:],E,axes=1))
        w=1-2*self.x@b+(b@b)*self.xx
        grad=-2*b+2*(b@b)*self.x;gn=-2*self.N@b+2*(b@b)*self.nx
        X=(self.x-self.xx[:,None]*b)/w[:,None]
        O=np.eye(3)-2*np.einsum('i,nj->nij',b,self.x)-np.einsum('ni,nj->nij',X,grad)
        N=(O@self.N[...,None])[...,0]
        T=self.s.T@O.swapaxes(1,2)/w[:,None,None]
        D=(self.s.D-self.s.T*(gn/w)[:,None,None])@O.swapaxes(1,2)
        n=self.n;gamma=np.sqrt(self.area/np.linalg.norm(np.cross(T[:n,0],T[:n,1]),axis=1).mean())
        Y=(gamma*X+d*N)@C.T
        B=(gamma*T+d*D)@C.T
        raw=N@np.linalg.inv(C);length=np.linalg.norm(raw,axis=1)
        M=raw/length[:,None]
        nd=D@np.linalg.inv(C);nd-=(nd@M[...,None])*M[:,None,:];nd/=length[:,None,None]
        scale=np.sqrt(self.area/np.linalg.norm(np.cross(B[:n,0],B[:n,1]),axis=1).mean())
        return scale*Y,scale*B,M,nd
    def features(self,p):
        X,T,N,D=self.world(p);G=T@T.swapaxes(1,2);II=-T@D.swapaxes(1,2)
        return X,T,N,G,(II+II.swapaxes(1,2))*.5
    def measure(self,p,der=False):
        X,T,N,G,II=self.features(p);W=self.Q
        Q=np.linalg.inv(np.linalg.cholesky(G))
        cur,pr=np.linalg.eigh(Q@II@Q.swapaxes(1,2));pr=Q.swapaxes(1,2)@pr
        ev,pv=np.linalg.eigh(W@G@W.swapaxes(1,2));pv=W.swapaxes(1,2)@pv
        ed=np.empty((len(X),2));ids=np.empty(ed.shape,dtype=np.int32)
        self.fun(len(X),np.ascontiguousarray(X),np.ascontiguousarray(N),ed,ids)
        n=self.n;hm=Periods(T[:n].reshape(*self.shape,2,3))
        det=np.sqrt(np.linalg.det(hm.H));coords=np.array([np.log(hm.H[0,0]/det),hm.H[0,1]/det])
        k=2*np.pi*np.array([1.,-1.]);z=np.exp(1j*(hm.U@k))
        den=hm.density;area=den.mean();moment=(z*den).mean()/area;mag=abs(moment)
        if der:
            dx=[]
            for v in np.eye(9):
                up=self.features(p+1e-5*v);dn=self.features(p-1e-5*v)
                dx.append([(up[j]-dn[j])/(2e-5) for j in (0,2,3,4)])
            dX,dN,dG,dII=[np.stack([a[j] for a in dx]) for j in range(4)]
            inv=hm.inverse.reshape(n,2,2);r=den.reshape(n)
            dr=r[None]*.5*np.einsum('nij,pnij->pn',inv,dG[:,:n])
            dC=dr[:,:,None,None]*inv[None]-r[None,:,None,None]*(inv[None]@dG[:,:n]@inv[None])
            dU=hm.D.reshape(n,2,2)
            dH=np.einsum('nai,pnab,nbj->pij',dU,dC,dU,optimize=True)/n
            lg=.5*np.einsum('ij,pji->p',np.linalg.inv(hm.H),dH)
            jac=[dH[:,0,0]/hm.H[0,0]-lg,(dH[:,0,1]-hm.H[0,1]*lg)/det]
            lam=np.conj(moment)/max(mag,1e-15);phase=lam*z
            val=(phase.real.ravel()-mag)/area
            adj=gradient(hm.solve(-den*phase.imag/area),hm.k,hm.l).reshape(n,2)
            Dq=adj[:,:,None]*k
            jac.append((dr@val-np.einsum('nai,pnab,nbi->p',Dq,dC,dU,optimize=True))/n)
        else:jac=[]
        rows=[];tag=[];vv=[];feet=[]
        def append(t,val,gr,ii):
            vv.append(val);tag.append(t);feet.append(self.q[ii])
            if der:rows.append(gr)
        for a,sg in ((0,-1.),(1,1.)):
            for tag0,vs in ((0,sg*(ev[:,a]-1)),(1,R*sg*cur[:,a]),(2,R*sg*ed[:,a])):
                for i in reps(vs,self.q,4 if der else 1):
                    row=None
                    if der:
                        if tag0==0:
                            v=pv[i,:,a];row=sg*np.einsum('i,pij,j->p',v,dG[:,i],v)
                        elif tag0==1:
                            v=pr[i,:,a];row=sg*R*np.einsum('i,pij,j->p',v,dII[:,i]-cur[i,a]*dG[:,i],v)
                        else:
                            j=ids[i,a];ch=X[j]-X[i];dv=dX[:,j]-dX[:,i];squared=ch@ch
                            row=2*sg*R*(dv@N[i]+dN[:,i]@ch-ed[i,a]*(dv@ch))/squared
                    append(tag0,vs[i],row,i)
        vv=np.array(vv);tag=np.array(tag)
        return np.r_[coords,mag],np.array(jac),np.array([vv[tag==i].max() for i in range(3)]),vv,np.array(rows),tag,np.array(feet)

def compiled():
    cpp=r'''
#include <cmath>
extern "C" void pairs(int n,const double*x,const double*p,double*e,int*id) {
for(int i=0;i<n;i++) {
 double lo=1e100,hi=-1e100;int a=-1,b=-1;
 for(int j=0;j<n;j++){double u=x[3*j]-x[3*i],v=x[3*j+1]-x[3*i+1],w=x[3*j+2]-x[3*i+2],d=u*u+v*v+w*w;
 if(d<1e-13)continue;
 double c=2*(p[3*i]*u+p[3*i+1]*v+p[3*i+2]*w)/d;
 if(c<lo){lo=c;a=j;} if(c>hi){hi=c;b=j;}}
 e[2*i]=lo;e[2*i+1]=hi;id[2*i]=a;id[2*i+1]=b;
}}
'''
    Path('ordered_foot.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-ffp-contract=off','-shared','-fPIC','ordered_foot.cpp','-o','ordered_foot.so'],check=True)
    f=ctypes.CDLL(str(Path('ordered_foot.so').resolve())).pairs
    pt=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
    ix=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
    f.argtypes=[ctypes.c_int,pt,pt,pt,ix];f.restype=None
    return f
def optimize(model,p,tar):
    def loss(x,geo):
        return 18*max(0.,geo[1:].max()-.9945)+4*np.linalg.norm(x[:2]-tar[:2])+6*abs(x[2]-tar[2])+.028*geo[0]
    best=0
    for _ in range(8):
        m,J,h,v,L,t,_=model.measure(p,True)
        parts=[]
        for i in range(2):
            mask=(t==0) if i==0 else (t>0)
            parts.append(-mask.astype(float))
        A=np.c_[L,*parts,np.zeros((len(L),3))]
        ee=m-tar;rhs=-v
        A=np.vstack((A,np.c_[J,np.zeros((3,2)),-np.eye(3)],np.c_[-J,np.zeros((3,2)),-np.eye(3)]))
        rhs=np.r_[rhs,-ee,ee]
        delta=np.array([.034]*3+[.0025]+[.008]*5)
        cap=np.array([.23]*3+[.009]+[.038]*5)
        bounds=list(zip(np.maximum(-delta,-cap-p),np.minimum(delta,cap-p)))+[(0,None),(.9945,None)]+[(0,None)]*3
        sol=linprog(np.r_[np.zeros(9),.028,18.,4.,4.,6.],A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:break
        value=loss(m,h);ok=False
        for a in (1.,.5,.25,.125,.0625):
            q=p+a*sol.x[:9];actual=model.measure(q)
            if loss(actual[0],actual[2])<value-3e-6:
                p=q;best+=1;ok=True;break
        if not ok:break
    return p,best
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    base=Base(p);fun=compiled()
    args=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    ys=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    sup=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    mob=np.load(p/'complete_special_conformal_torus_with_fixed_area_and_both_marked_periods.npz')
    pp=np.load(p/'balanced_signed_parallel_after_the_conformal_marked_period_return.npz')
    ts=pp['times'];Y=PchipInterpolator(ys['times'],ys['controls'],axis=0)
    C=PchipInterpolator(sup['time'],sup['control'],axis=0)
    seed=PchipInterpolator(ts,pp['beta_and_d'],axis=0);span=float(mob['global_control_span'])
    marks=np.array(json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['exact_material_labels'])
    feet=np.unique(pp['feet'][::3].reshape(-1,2),axis=0)
    def bank(sh,offset):return Bank(base,sh,offset,np.vstack((feet,marks)),float(args['common_scalar']),args['tensor'])
    def model(b,t):return Model(b.at(t),Y(t),C(t),sup['axes'],span,base,len(marks),fun)
    work=bank((27,33),.429);fixed=np.zeros(9)
    target=model(work,0.).measure(fixed)[0]
    test=model(work,.573);p0=np.r_[seed(.573),np.zeros(5)]
    j=test.measure(p0,True)[1];v=np.arange(1,10)/20
    fd=(test.measure(p0+2e-5*v)[0]-test.measure(p0-2e-5*v)[0])/(4e-5)
    error=abs(fd-j@v)
    if error.max()>3e-6:raise ArithmeticError('complete physical period/character gradient '+str([error,fd,j@v]))
    params=[];counts=[]
    for t in ts:
        guess=np.r_[seed(t),np.zeros(5)];st=model(work,t)
        if t<=1/16 or t==1.:pars,n=fixed.copy(),0
        else:pars,n=optimize(st,guess.copy(),target)
        params.append(pars);counts.append(n)
    P=np.rint(np.array(params)*2**38)/2**38
    spline=PchipInterpolator(ts,P,axis=0)
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(93)+.604)/93])
    fine=bank((43,51),.699);ref=model(fine,0.).measure(fixed)[0]
    rows=[];ff=[]
    for t in ht:
        st=model(fine,t);cur=st.measure(spline(t))
        rows.append(np.r_[cur[0]-ref,cur[2]]);ff.append(cur[6])
    a=np.array(rows)
    summary=dict(nodes=len(ts),held=len(ht),sites=len(fine.q),steps=sum(counts),
                 physical_hodge_and_character_derivative_error=error.tolist(),
                 largest_independent_abs=abs(a).max(axis=0).tolist(),
                 endpoints_fixed=bool(not np.any(P[[0,-1]])),max_affine=np.linalg.norm(P[:,4:],axis=1).max())
    print('nine physical columns, signed cuts, marked periods and harmonic character',summary,flush=True)
    np.savez_compressed(out/'joint_post_parallel_conformal_repair_with_actual_modulus_character_and_both_rolling_sides.npz',
                        times=ts,control=P,held=ht,prices=a,feet=ff,counts=counts)
    report(out,'nine_real_world_columns_after_the_balanced_cut_under_the_three_harmonic_constraints.json',summary)
if __name__=='__main__':main()
