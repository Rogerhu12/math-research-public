"""Fit an anchored positive material re-registration from the complete harmonic chart of the actual physical field."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_rebuild_every_intervening_time_and_an_independent_spatial_grid_on_the_true_inverse_shear_torus_world as fine
import r940_continue_the_selected_inverse_shear_torus_on_all_intervening_times_with_the_exact_old_metric_and_actual_harmonic_landmark_forces as physical

s=fine.s;one=physical.one;OUT="anchored-harmonic-transport-on-the-entire-registered-selected-expanded-torus";NT=13;NX=15;NY=9
def text(name):return json.loads(one(name+".json").read_text())
def tr(a):return np.swapaxes(a,-1,-2)
class HarmonicChart:
    def __init__(self,grid,T):
        G=T@tr(T);C=np.sqrt(np.linalg.det(G))[:,None,None]*np.linalg.inv(G)
        Cf=C[grid.face].mean(axis=1);B=grid.grad
        A=sparse.coo_matrix(((grid.a*B@Cf@tr(B)).ravel(),(grid.ii,grid.jj)),shape=(len(T),len(T))).tocsc()
        rhs=np.zeros((len(T),2));np.add.at(rhs,grid.face,-grid.a*B@Cf)
        lift=np.zeros_like(rhs);lift[1:]=splu(A[1:,1:]).solve(rhs[1:])
        self.res=float(abs(A@lift-rhs).max())
        x,y=[np.unique(grid.z[:,k]) for k in (0,1)];self.n,self.m=len(x),len(y);self.shift=np.array([x[0],y[0]])
        ii=np.searchsorted(x,grid.z[:,0]);jj=np.searchsorted(y,grid.z[:,1]);arr=np.zeros((self.n,self.m,2));arr[ii,jj]=lift
        self.co=np.fft.fft2(arr,axes=(0,1))/(self.n*self.m)
        self.kx=np.fft.fftfreq(self.n)*self.n;self.ky=np.fft.fftfreq(self.m)*self.m
        ell=tr(B)@lift[grid.face]+np.eye(2);self.H=grid.a*(tr(ell)@Cf@ell).sum(axis=0)
    def at(self,z,derivatives=True):
        pieces=[]
        for start in range(0,len(z),256):
            a=z[start:start+256];q=a-self.shift
            x=np.exp(2j*np.pi*q[:,0,None]*self.kx);y=np.exp(2j*np.pi*q[:,1,None]*self.ky)
            def ev(b,c):return np.einsum("pi,ijc,pj->pc",b,self.co,c,optimize=True).real
            v=a+ev(x,y)
            if derivatives:
                J=np.stack([ev(x*(2j*np.pi*self.kx),y),ev(x,y*(2j*np.pi*self.ky))],axis=1)+np.eye(2)
                pieces.append((v,J))
            else:pieces.append(v)
        if not derivatives:return np.concatenate(pieces)
        return np.concatenate([p[0] for p in pieces]),np.concatenate([p[1] for p in pieces])
def transport(target,current,z,marks):
    a,b=target.at(marks,False);u,v=current.at(marks,False)
    delta=(v-u)-(b-a);beta=u-a
    ks=[np.array([i,j]) for i in range(3) for j in range(-2,3) if (i>0 or j>0)]
    k=max(ks,key=lambda h:(1-np.cos(2*np.pi*h@(b-a)))/np.linalg.norm(h))
    den=1-np.cos(2*np.pi*k@(b-a))
    if den<.05:raise ArithmeticError("poor separation of the two harmonic landmarks")
    xi=target.at(z,False);chi=(1-np.cos(2*np.pi*((xi-a)@k)))/den
    dest=xi+beta+chi[:,None]*delta
    y=z.copy()
    for count in range(18):
        f,J=current.at(y);e=f-dest
        if abs(e).max()<2e-10:break
        if (np.linalg.det(J)<.03).any():raise ArithmeticError("Fourier harmonic chart changed orientation within the inverse solve")
        step=np.linalg.solve(tr(J),e[:,:,None])[:,:,0]
        fac=np.minimum(1,.07/np.maximum(np.linalg.norm(step,axis=1),1e-15))
        y-=fac[:,None]*step
    error=float(abs(current.at(y,False)-dest).max())
    if error>1e-8:raise ArithmeticError(("harmonic-chart Newton residual",error))
    return y,dict(marked_displacement=delta.tolist(),harmonic_translation=beta.tolist(),cardinal_frequency=k.tolist(),
                analytic_harmonic_adjustment_Jacobian_lower=float(1-2*np.pi*abs(delta@k)/den),
                inverse_residual=error,peak_material_shift=float(np.linalg.norm(y-z,axis=1).max()),iterations=count+1)
def anchored_basis(marks):
    scope=dict(s.__dict__,NX=NX,NY=NY,NT=NT)
    exec(getsource(s.TwoAnchors),scope)
    return scope['TwoAnchors'](marks)
def prepare(z,T,H,t,marks):
    raw=fine.raw
    original=raw.surface.family.chart.grid(49,31,(.2717,.8179))
    lookup={tuple(x):i for i,x in enumerate(z)};ids=[lookup[tuple(x)] for x in original]
    registry=fine.marked.PeriodicMarkedGrid(original,marks);basis=anchored_basis(marks)
    HH=H[ids,0];target=HarmonicChart(registry,np.concatenate([np.linalg.cholesky(HH),np.zeros((len(ids),2,1))],axis=2))
    # The material controls use the same exact rational two-point kernel for both factors.
    F=basis.basis(original)[0];coeff=[];record=[]
    for k in range(NT):
        h=k/(NT-1);id=int(np.argmin(abs(t-h)))
        if abs(t[id]-h)>1e-14:raise ValueError("missing a genuine material time knot")
        chart=HarmonicChart(registry,T[id,ids]);y,data=transport(target,chart,original,marks);delta=y-original
        c=np.zeros((len(basis.free),2));res=[]
        for axis in (0,1):
            design=F if axis==0 else basis.basis(np.c_[(original[:,0]+F@c[:,0])%1,original[:,1]])[0]
            bb=design.T@design
            ridge=3e-6*np.trace(bb)/len(bb)
            c[:,axis]=np.linalg.solve(bb+ridge*np.eye(len(bb)),design.T@delta[:,axis])
            res.append(float(np.sqrt(np.mean((design@c[:,axis]-delta[:,axis])**2))))
        coeff.append(c);J=basis.map(original,c)[1]
        data.update(phase=h,chart_Poisson_residual=chart.res,fit_component_rms=res,
                    fitted_Jacobian_sample_minimum=float(np.linalg.det(J).min()),period_energy=chart.H.tolist())
        record.append(data)
    return basis,np.asarray(coeff),record
class Chosen:
    def __init__(self,z):
        j=np.load(one(physical.join.OUT+".npz"));c=np.load(one(physical.pre.OUT+".npz"))
        self.base=fine.SelectedWorld(j["physical_layers"],j["material_shear_coefficients"],z[:2],c["physical_material_coefficients"])
        x=text(physical.OUT)
        if not x["complete"] or x["physical_parent"]!=48234142864:raise ArithmeticError("complete expanded physical successor not found")
        self.updated=x["best"] is not None
        self.co=np.load(one(physical.OUT+".npz"))["physical_material_coefficients"] if self.updated else None
    def at(self,t,z):
        w=self.base(t,z)
        if self.co is None:return w
        a=fine.levels(t,self.co);bb=s.tensor.fit.spline_all(z,15,9)[:6]
        return w@(np.eye(3)+a[135:])+fine.additive(bb,a[:135])
def main():
    d=np.load(one(fine.OUT+".npz"));z=d["material"];t=d["phase_numerator_384"]/384;current=Chosen(z)
    if current.updated:
        actual=np.load(one(physical.OUT+".npz"));w=actual['final_six'];h=actual['final_common_two']
    else:
        w=d["registered_six"];h=physical.full_target(z)
    if w.shape!=(241,2125,6,3):raise ValueError("incorrect tangent registry")
    marks=z[:2];basis,co,records=prepare(z,w[:,:,1:3],h,t,marks)
    # Price all amplitudes against one consistent first Lie approximation; two best
    # over the thirteen real time knots receive a fresh nonlinear world evaluation.
    natural=s.tensor.JetTensor(w,h[:,0],z,t);allfields=basis.basis(z);knots=s.tensor.times(t,NT)
    tube=natural.logs;weight=np.ones(tube.shape[:2])/tube.shape[0]/tube.shape[1]
    def proxy(alpha):
        cs=alpha*np.einsum("tk,kfc->tfc",knots,co,optimize=True)
        dv=np.stack([np.einsum("pf,tfc->tpc",a,cs,optimize=True) for a in allfields[:3]],axis=2)
        dT=s.tangent(w,dv[:,:,0],dv[:,:,1:3]);T=natural.L@w[:,:,1:3];v=natural.L@dT
        G=(T+v)@tr(T+v);rr=np.log(np.linalg.eigvalsh(G))
        return float(abs(rr).max()),float(np.sqrt(np.mean(rr*rr))),float(np.linalg.norm(dv[:,:,0],axis=-1).max())
    scales=[]
    for alpha in (1.,.75,.5,.375,.25,.125,.0625,.03125):
        low=basis.positive(alpha*co)
        if min(low)<=Q(2,5):continue
        mx,rm,shift=proxy(alpha);scales.append((mx+.7*rm,alpha,mx,rm,shift,list(map(str,low))))
    scales.sort()
    basepeak=float(abs(tube).max());baserms=float(np.sqrt(np.mean(tube*tube)))
    tests=[];chosen=None
    order=np.unique(np.array([np.argmin(abs(t-i/12)) for i in range(13)],int));full_ids=np.arange(len(z))
    ids=np.unique(np.r_[np.arange(0,len(z),3),0,1,538,1724,1829])
    def actual_slice(k,idx,c):
        phase=Q(int(d["phase_numerator_384"][k]),384);cnow=fine.levels(phase,c)
        zz,J,D=basis.map(z[idx],cnow);zz[:2]=marks
        y=s.pullback(current.at(phase,zz),J,D)
        rr=physical.join.logs(physical.join.gram(y[None]),h[idx,0])[0]
        return y,rr
    for _,alpha,*_ in scales[:2]:
        rr=[]
        for k in order:rr.append(actual_slice(k,ids,alpha*co)[1])
        rr=np.array(rr);origin=natural.logs[order][:,ids]
        old=float(abs(origin).max()+.7*np.sqrt(np.mean(origin**2)));score=float(abs(rr).max()+.7*np.sqrt(np.mean(rr**2)))
        tests.append(dict(alpha=alpha,new_proxy_holdout=score,parent_on_same_rows=old))
        if score<old and (chosen is None or score<chosen[0]):chosen=(score,alpha)
    out=dict(expanded_source=physical.OUT,source_selected_new_world=current.updated,source_full_peak=basepeak,
        source_equal_grid_rms=baserms,knot_chart_records=records,positive_proposals=scales,actual_knot_trials=tests,accepted=False)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    if chosen is None:
        print("HARMONIC MATERIAL INPUT",json.dumps(dict(scales=scales,actual=tests,accepted=False)),flush=True);return
    c=chosen[1]*co;world=[];peak=0.;ss=0.;maxf=0.;maxr=0.;markerr=0.
    for k in range(len(t)):
        y,rr=actual_slice(k,full_ids,c);world.append(y);ss+=np.sum(rr**2);peak=max(peak,float(abs(rr).max()))
        markerr=max(markerr,float(abs(y[:2,0]-w[k,:2,0]).max()))
        geo=fine.raw.metrics(y,h[:,0]);maxf=max(maxf,geo["focal"]);maxr=max(maxr,geo["rolling"])
        if k%32==0:print("GENUINE HARMONIC MATERIAL TRIAL",k,peak,maxf,maxr,flush=True)
    if markerr>1e-7:raise ArithmeticError(("genuine material anchor positions",markerr))
    rm=float(np.sqrt(ss/(len(t)*len(z)*2)));good=peak+.7*rm<basepeak+.7*baserms and peak<basepeak
    out.update(accepted=bool(good),selected_scale=chosen[1],actual_full_peak=peak,actual_equal_grid_rms=rm,
        same_mark_position_error=markerr,global_shear_derivative_lower=list(map(str,basis.positive(c))),
        sampled_focal=maxf,sampled_rolling=maxr,geometry_images_identical=True,material_chart_degree=[NX,NY],time_knots=NT)
    if good:
        np.savez_compressed(OUT+".npz",material=z,phases=t,final_six=np.array(world),final_common_two=h,coefficients=c)
    Path(OUT+".json").write_text(json.dumps(out,separators=(",",":")))
    print("HARMONIC MATERIAL INPUT",json.dumps({k:v for k,v in out.items() if k!="knot_chart_records"}),flush=True)
if __name__=="__main__":main()
