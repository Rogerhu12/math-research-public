"""Change the actual equal-area initial-release movie inside a trace-free
affine neighborhood whose entire radius costs less than the proved
rolling reserve. Fit its physical periods, three complex magnitudes and
one globally positive spatial tensor on the same fields.
"""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import expm,expm_frechet
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from flint import arb,ctx
from anchored_positive_physical_pairs import Physical, map_at
from constant_area_parallel_repair import frame,material,report
from harm_world import Periods
from exact_periods import gradient
from anchor_product_target import Tensor
from true_changed_terminal_and_parallel_motion import qa
from compact_world_parallel_repair import reps

radius=.00155
stations=np.r_[0.,1/32,1/16,np.linspace(.094,1.,15)]
modes=np.array([(1,0),(1,-1),(2,0)],int)
def weights(t):
    j=min(len(stations)-2,max(0,np.searchsorted(stations,t,side='right')-1))
    u=(t-stations[j])/(stations[j+1]-stations[j]);u=u*u*(3-2*u)
    w=np.zeros(len(stations));w[j]=1-u;w[j+1]=u
    return w[1:]
def sync(t):
    f=min(1.,16*t)
    return max(0.,(16*t-1)/15),.0006+.0108*(1-3*f*f+2*f**3)
def orth():
    out=[np.diag([1.,-1.,0])/np.sqrt(2),np.diag([1.,1.,-2.])/np.sqrt(6)]
    for i,j in ((0,1),(0,2),(1,2)):
        a=np.zeros((3,3));a[i,j]=a[j,i]=1/np.sqrt(2);out.append(a)
    return np.array(out)
E=orth()
class Base:
    def __init__(self,p):
        self.f=Physical(p)
        a=np.load(p/'exactly_anchored_material_shears_and_one_endpoint_midpoint_tensor_on_the_positive_physical_pairs.npz')
        self.layers=list(zip(a['axes'],a['decimal_controls']))
    def fields(self,t,q):
        u,d=sync(t);z,J=map_at(u,q,self.layers);W=self.f.at(u,z)
        T=W[:,1:3];N,rho,G,k,_=frame(W)
        B=np.einsum('nsc,nc->ns',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        # X-dN uses the true inward normal. The chart terms need only one
        # derivative for the three Grams, marked periods, and area density.
        T=T+d*(B@np.linalg.solve(G,T))
        T=J.transpose(0,2,1)@T
        return T
class Mesh:
    def __init__(self,base,ts,sh,off):
        self.sh=sh;self.ts=np.unique(np.r_[0.,ts,1.]);self.q=material(sh,off)
        self.T=[base.fields(t,self.q) for t in self.ts]
        b=(self.T[0]@self.T[0].transpose(0,2,1))
        self.area=np.sqrt(np.linalg.det(b)).mean()
        last=self.T[-1]@self.T[-1].transpose(0,2,1)
        last*=1.017**2  # a single defining scalar of the comparison tensor on every mesh
        reference=(b+last)/2
        self.Q=np.linalg.inv(np.linalg.cholesky(reference));self.basis=Tensor(self.q)
        self.ref=None
    def evaluate(self,p,theta,load):
        n=len(self.q);nt=(len(stations)-1)*5;rows=[];which=[];stats=[];waves=[]
        scale,ds=self.basis.area(theta,self.Q,self.area);J=self.basis.point(theta,scale)
        for ktime,(t,T) in enumerate(zip(self.ts,self.T)):
            w=weights(t);P=np.einsum('i,ijk->jk',w@p,E);L=expm(P);A=T@L.T
            G=A@A.transpose(0,2,1);inv=np.linalg.inv(G);rho=np.sqrt(np.linalg.det(G))
            norm=self.area/rho.mean()
            W=J@self.Q;lam,v=np.linalg.eigh(W@G@W.transpose(0,2,1)*norm)
            Y=W.transpose(0,2,1)@v
            hm=Periods(A.reshape(*self.sh,2,3))
            freq=2*np.pi*modes
            z=np.exp(1j*(hm.U@freq.T)).reshape(n,-1)
            coeff=(rho@z)/rho.sum();mag=abs(coeff)
            if ktime==0:self.ref=(np.linalg.inv(np.linalg.cholesky(hm.H)),mag)
            H0,am0=self.ref;ee,U=np.linalg.eigh(H0@hm.H@H0.T);U=H0.T@U
            stats.append([max(1-lam[:,0].min(),lam[:,1].max()-1),max(abs(ee-1)),max(abs(mag-am0))])
            waves.append(mag)
            if not load:continue
            dL=[expm_frechet(P,h,compute_expm=False) for h in E];dA=np.array([T@h.T for h in dL])
            half=dA@A.transpose(0,2,1)[None];dG=half+half.transpose(0,1,3,2)
            dt=.5*np.einsum('nij,bnji->bn',inv,dG)
            ar=dt@rho/rho.sum()
            def put(row,tar,val,kind):
                rows.append(np.r_[(w[:,None]*row[None,:]).ravel(),tar])
                which.append((val,kind))
            for col,sg in ((0,-1),(1,1)):
                for i in reps(sg*(lam[:,col]-1),self.q,5):
                    u=Y[i,:,col]
                    dg=norm*np.einsum('i,bij,j->b',u,dG[:,i],u)-lam[i,col]*ar
                    tv=(J[i].T@v[i,:,col])
                    jt=self.basis.row(i,tv,lam[i,col],scale,ds)
                    put(sg*dg,sg*jt,sg*(lam[i,col]-1),0)
            zero=np.zeros(len(theta));D=hm.D.reshape(n,2,2);C=rho[:,None,None]*inv
            dC=dt[:,:,None,None]*C[None]-C[None]@dG@inv[None]
            dH=np.einsum('nki,bnkl,nlj->bij',D,dC,D,optimize=True)/n
            for col,sg in ((0,-1),(1,1)):
                u=U[:,col];put(sg*np.einsum('i,bij,j->b',u,dH,u),zero,sg*(ee[col]-1),1)
            for j,target in enumerate(mag-am0):
                ph=(z[:,j]*np.conj(coeff[j])/max(1e-16,mag[j])).reshape(self.sh)
                rhs=-ph.imag*hm.density/hm.density.mean()
                dg=gradient(hm.solve(rhs),hm.k,hm.l).reshape(n,2)
                dk=D@freq[j]
                adj=(dt@(rho*(ph.real.ravel()-mag[j]))/rho.sum()
                       -np.einsum('ni,bnij,nj->b',dg,dC,dk,optimize=True)/n)
                for sg in (-1,1):put(sg*adj,zero,sg*target,2)
        return np.array(stats).max(axis=0),np.asarray(rows),np.asarray(which),np.ptp(waves,axis=0),np.array(stats)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    work=Mesh(base,np.unique(np.r_[stations,np.linspace(0,1,43),1/16+15/16*base.f.time[::2]]),(25,31),.377)
    P=np.zeros((len(stations)-1,5));theta=np.zeros(297)
    z0,G,meta,_,_=work.evaluate(P,theta,True)
    nP=P.size;n=G.shape[1];signs=np.array(list(product((-1.,1.),repeat=5)))
    box=np.tile([.24,.14,.24],99);history=[];rng=np.random.default_rng(19)
    dp=rng.normal(size=P.shape)*.00013;dv=rng.normal(size=297)*.0002
    h=2e-4;lm=work.evaluate(P-h*dp,theta-h*dv,True)[2];lp=work.evaluate(P+h*dp,theta+h*dv,True)[2]
    # On the first frozen phase both spectral extremes of the reference
    # may exchange. Use solo physical/target rows with unique active feet.
    fd=np.abs((lp[:,0]-lm[:,0])/(2*h)-G@np.r_[dp.ravel(),dv])
    pos=np.flatnonzero(meta[:,1]==1);pos=pos[(abs(meta[pos,0])>1e-5)]
    if max(fd[pos],default=0)>8e-6:raise ArithmeticError(('physical H period derivative',np.max(fd[pos])))
    for step in range(6):
        z,G,meta,_,_=work.evaluate(P,theta,True);val=meta[:,0];tag=meta[:,1].astype(int)
        mat=np.column_stack((G,-np.eye(3)[tag]));rhs=-val
        more=[];bb=[]
        for j,w in enumerate(P):
            a=np.zeros((32,n+3));a[:,5*j:5*j+5]=signs
            more.extend(a);bb.extend(radius-3e-8-signs@w)
        b=[(-.00095,.00095)]*nP+[(max(-.035,-y-x),min(.035,y-x)) for y,x in zip(box,theta)]
        b +=[(0,z[0]+.00005),(0,z[1]+.00005),(0,z[2]+.00005)]
        obj=np.r_[np.zeros(n),1.,4.5,2.5]
        fit=linprog(obj,A_ub=np.vstack((mat,more)),b_ub=np.r_[rhs,bb],bounds=b,method='highs')
        if not fit.success:history.append([step,fit.message]);break
        accepted=False;tests=[]
        for alpha in (1.,.5,.25,.125,.0625):
            np1=np.rint((P+alpha*fit.x[:nP].reshape(P.shape))*2**35)/2**35
            nt1=np.rint((theta+alpha*fit.x[nP:n])*2**35)/2**35
            y=work.evaluate(np1,nt1,False)[0];tests.append([alpha,*y])
            if np.dot(y,[1,4.5,2.5])<np.dot(z,[1,4.5,2.5])-1e-8 and np.max(abs(np1).sum(1))<=radius:
                P,theta=np1,nt1;accepted=True;break
        history.append([step,accepted,tests])
        if not accepted:break
    held=Mesh(base,np.unique(np.r_[stations,(np.arange(127)+.619)/127,
        1/16+15/16*np.unique(np.r_[base.f.time,(base.f.time[1:]+base.f.time[:-1])/2]),np.linspace(0,1/16,9)]),(39,47),.836)
    first=held.evaluate(P*0,theta*0,False);end=held.evaluate(P,theta,False)
    fixedscale=work.basis.area(theta,work.Q,work.area)[0]
    heldscale=held.basis.area(theta,held.Q,held.area)[0]
    # Reuse exactly the working normalization of the common tensor on the
    # independent grid. A quotient common scale sends both eigenvalue ends
    # by the same positive multiplier; the next line reports its discrepancy.
    ratio=heldscale/fixedscale
    eg_upper=max(1-ratio*(1-end[0][0]),ratio*(1+end[0][0])-1)
    ctx.prec=160;rr=arb('0.00155');reach=arb('0.2670418922')*(-7*rr/2).exp()
    a=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    span=arb(int(np.max(np.sum(a['controls'][-1].astype(object)**2,axis=2)))).sqrt()/int(a['denominator'])
    # Endpoint size of the old area-normalized and outward-offset body.
    size=arb('1.01705')*(arb('1.01')*span+arb('.0006'))
    loss=((3*rr/2).exp()-1)*size
    lower=arb('0.3065979790')-loss/arb('2.65521980616203')
    other=arb('0.4717844755')-loss/arb('2.65521980616203')
    image=arb('.0835356647')-loss
    if not reach>arb('0.265521983') or not lower>arb('.3') or not image>0:raise ArithmeticError('true inherited geometry')
    # All five basis matrices are Frobenius orthonormal as exact real
    # matrices. The represented coefficients are dyadic. Bound the actual
    # row l1 norm with Arb, not the rounded working-grid maximum.
    budget=max(sum(abs(qa(float(z))) for z in row).upper() for row in P)
    if not budget<rr:raise ArithmeticError('actual all-time affine norm')
    z=dict(held_times=len(held.ts),work_times=len(work.ts),work_initial=z0.tolist(),
        independent_initial=first[0].tolist(),independent_final=end[0].tolist(),
        common_normalization_ratio=ratio,held_fixed_scalar_spectrum_upper=eg_upper,mode_ranges_before=first[3].tolist(),
        mode_ranges_after=end[3].tolist(),period_derivative_error=max(fd[pos],default=0),history=history,
        actual_norm=str(budget),fully_continuous_reach_lower=str(reach.lower()),
        strict_material_over_D=[str(lower.lower()),str(other.lower())],strict_absolute_image=str(image.lower()))
    np.savez_compressed(o/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz',
        affine=P,tensor=theta,time=stations,common_scalar=fixedscale,held_times=held.ts,metrics=end[4])
    report(o,'joint-affine-common-tensor-and-physical-periods-on-the-released-initial-torus.json',z)
    print('released-body-physical-and-metric-response',z,flush=True)
if __name__=='__main__':main()
