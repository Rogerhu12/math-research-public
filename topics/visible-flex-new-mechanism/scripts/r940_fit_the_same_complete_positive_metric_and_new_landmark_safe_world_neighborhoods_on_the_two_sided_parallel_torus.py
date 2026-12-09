"""Simultaneous real world and smooth fixed-target steps. At all phases the
actual physical normalization is prescribed by area. The initial image and
the pre-dilation terminal witnesses are protected independently of the fit.
"""
from pathlib import Path
import gc
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from anchor_product_target import Tensor,witness_balls,anchors_clear
from two_sided_cut_midpoint import geom
from wave_area_tube import parent,basis,actual,waves,MODES
from endpoint_hodge_geometry_world import getq,KNOTS
from five_time_anchored_product_charts import Surface
from compact_world_parallel_repair import reps
from constant_area_parallel_repair import frame,material,report

class Movie:
    def __init__(self,p):
        self.p=p;self.s=Surface(p)
        self.a=dict(np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz'))
        self.v=dict(np.load(p/'registered_normal_neighbors_and_true_harmonic_amplitudes_on_the_rolling_torus.npz'))
        self.m=dict(np.load(p/'real_second_parallel_midpoint_on_the_four_normal_steps.npz'))
        self.layers=list(zip(self.a['prior_axes'],self.a['prior_layers']))
        self.f4=[(int(z[0]),z[1:4],z[4:7],z[7]) for z in self.v['spec']]
        self.off=PchipInterpolator(self.m['offset_times'],self.m['offset'])
    def field(self,t,q):
        W=parent(self.s,t,q,self.a,self.layers,self.v['attenuation_caps'])
        g=geom(actual(basis(W,q,t,(1,1),None,self.f4),self.v['controls']))
        X,T,N,dN,rho,k=g;d=float(self.off(t));T=T+d*dN
        # The omitted material connection term in the second jet is tangent.
        # Every later ambient differential sends it to the new tangent plane;
        # it cannot contribute to the actual second fundamental form.
        B=-(T@dN.transpose(0,2,1))
        out=np.empty_like(W);out[:,0]=X+d*N;out[:,1:3]=T
        out[:,3:]=B[:,[0,0,1],[0,1,1],None]*N[:,None,:]
        return out

def fields(movie,balls):
    p=material((31,37),.241);Q=getq(movie.s,p);fs=[]
    for j,t in enumerate(KNOTS[1:],1):
        W=movie.field(t,p);N,rho,G,k,ve=frame(W)
        ev=np.linalg.eigvalsh(Q@G@Q.transpose(0,2,1))
        _,loads,S=waves(W,(31,37),MODES[[0,3,4]],True)
        II=np.einsum('nic,nc->ni',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        pressure=-2*np.einsum('hnij,nij->hn',S,II)
        def add(i,w):
            c=W[i,0]
            if j==len(KNOTS)-1:
                # Only candidates outside the previously enclosed true
                # witness balls can enter the terminal physical basis.
                while w>.095 and not anchors_clear(c,w,*balls):w*=.74
                if w<=.095:return
            if any(a==j and np.linalg.norm(o-c)<.18 and abs(w-v)<.11 for a,o,_,v in fs):return
            fs.append((j,c.copy(),N[i].copy(),w))
        for a,w,n in [(1-ev[:,0],.83,4),(ev[:,1]-1,.83,4),(-k[:,0],.34,4),(k[:,1],.34,4)]:
            for i in reps(a,p,n):add(i,w)
        for a in pressure:
            for z in (a,-a):
                for i in reps(z,p,2):add(i,.75)
    return fs

def prepare(movie,ts,sh,shift,extra,fs):
    q=np.vstack([material(sh,shift),extra]);Q=getq(movie.s,q);target=Tensor(q)
    B=[basis(movie.field(t,q),q,t,sh,Q,fs) for t in ts]
    H,A=B[0].evaluate(np.zeros(len(fs)),None);ref=np.linalg.inv(np.linalg.cholesky(H)),A
    modes=MODES[[0,3,4]];refam=waves(B[0].W,sh,modes)[0]
    return B,ref,modes,refam,Q,target

def local(b,c,v,Q,target,normalization,ref,modes,refam,jac):
    # Qbase whitens the old product metric; target.point whitens the new
    # positive tensor in that frame. Their product is the physical reference.
    norm,dnorm=normalization;J=target.point(v,norm);b.Q=J@Q
    met,feet,rr,H=b.evaluate(c,ref,jac)
    W=actual(b,c);N,rho,G,k,vec=frame(W);T=W[:,1:3];n=b.n
    area=rho[:n].mean();ratio=area/ref[1];sigma=ratio**(-.5)
    A0=Q@G@Q.transpose(0,2,1);ev,Z=np.linalg.eigh(J@A0@J.transpose(0,2,1)/ratio)
    U=J.transpose(0,2,1)@Z;V=Q.transpose(0,2,1)@U
    met[0]=max(1-ev[:,0].min(),ev[:,1].max()-1);met[3:5]/=sigma
    amp,l,_=waves(W,b.shape,modes,jac and bool(len(b.ids)))
    diff=amp-refam;out=[]
    if jac:
        area_grad=next((r[0] for r in rr if r[2]==2),np.zeros(len(c)))
        for g,y,tag in rr:
            if tag==0:continue
            if tag in (3,4):g,y=(g+.5*y*area_grad)/sigma,y/sigma
            out.append((np.r_[g,np.zeros(len(v))],y,tag))
        for col,sg in ((0,-1),(1,1)):
            for i in reps(sg*(ev[:,col]-1),b.q,6):
                lam=ev[i,col];u=V[i,:,col];gw=-lam*area_grad
                if len(b.ids):gw[b.ids]+=2*(b.b[i,:,1:3]@u)*(b.dirs@(u@T[i]))/ratio
                gt=target.row(i,U[i,:,col],lam,norm,dnorm)
                out.append((sg*np.r_[gw,gt],sg*(lam-1),0))
        if len(b.ids):
            for h,z in enumerate(l):
                g=np.zeros(len(c));g[b.ids]=np.einsum('nic,nji,jc->j',z,b.b[:n,:,1:3],b.dirs,optimize=True)
                vrow=np.r_[g,np.zeros(len(v))]
                out.extend([(vrow,diff[h],5),(-vrow,-diff[h],5)])
    return np.r_[met,abs(diff).max()],feet,out,amp

def allsites(dat,c,v,refnorm,jac=False):
    B,ref,modes,refam,Q,t=dat;ta,qa,aa=refnorm
    norm=ta.area(v,qa,aa)
    z=[local(b,c,v,Q,t,norm,ref,modes,refam,jac) for b in B]
    return np.max([w[0] for w in z],axis=0),np.vstack([w[1] for w in z]),[r for w in z for r in w[2]]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    movie=Movie(p);centers,radii=witness_balls(p);fs=fields(movie,(centers,radii))
    raw=movie.m['metrics'][:,1];ht=movie.m['held_times'];of=movie.m['feet']
    ix=np.unique(np.r_[raw[:,0].argsort()[-17:],raw[:,1].argsort()[-9:],
                       raw[:,3:].max(axis=1).argsort()[-24:]])
    extra=np.unique(of[ix].reshape(-1,2),axis=0)
    times=np.unique(np.r_[KNOTS,np.arange(17)/16,ht[ix],movie.m['offset_times'][::11]])
    dat=prepare(movie,times,(23,29),.347,extra,fs)
    ni=len(fs);nv=3*dat[-1].n;c=np.zeros(ni);v=np.zeros(nv)
    typecount=ni+nv
    # A fixed normalization mesh independent of the exchange rows.
    aq=material((49,61),.218);qa=getq(movie.s,aq);ta=Tensor(aq)
    w0=movie.field(0.,aq);aa=np.linalg.norm(np.cross(w0[:,1],w0[:,2]),axis=1).mean()
    refnorm=ta,qa,aa
    stage=np.array([z[0] for z in fs]);width=np.array([z[-1] for z in fs])
    budget=[(2.*(stage==j),.23) for j in range(1,len(KNOTS))]
    budget +=[(8./width*(stage==j),5.) for j in range(1,len(KNOTS))]
    weigh=np.array([1.,2.,.6,0.,0.,2.]);history=[];zero=c.copy();zero_v=v.copy();start=None
    # The target varies in every symmetric component. This Gershgorin box
    # gives a positive lower eigenvalue even outside every numerical grid.
    box=np.tile([.29,.16,.29],nv//3)
    x,_,rr=allsites(dat,c,v,refnorm,True);start=x.copy();rng=np.random.default_rng(69)
    b=dat[0][len(dat[0])//2];u=rng.normal(size=ni)*.001;dv=rng.normal(size=nv)*.001
    def test(at,bt):
        z=local(b,at,bt,dat[4],dat[5],ta.area(bt,qa,aa),dat[1],dat[2],dat[3],True)
        return [w for w in z[2] if w[2]==0]
    r0=test(c,v);rp=test(c+1e-4*u,v+1e-4*dv);rm=test(c-1e-4*u,v-1e-4*dv)
    fd=max(abs((r[1]-s[1])/2e-4-b0[0]@np.r_[u,dv]) for r,s,b0 in zip(rp,rm,r0))
    if fd>2e-6:raise ArithmeticError(('joint world common tensor derivative',fd))
    for step in range(10):
        if step:x,_,rr=allsites(dat,c,v,refnorm,True)
        G=np.array([z[0] for z in rr]);y=np.array([z[1] for z in rr]);tag=np.array([z[2] for z in rr]);ids=[0,1,2,5]
        S=np.zeros((len(y),4));rhs=-y.copy()
        for j,k in enumerate(ids):S[tag==k,j]=-1
        for k in (3,4):rhs[tag==k]+=max(.9997,x[k]+1e-6)
        M=np.column_stack([G[:,:ni],-G[:,:ni],G[:,ni:],S])
        for row,limit in budget:
            M=np.vstack([M,np.r_[row,row,np.zeros(nv+4)]])
            rhs=np.r_[rhs,limit-row@abs(c)]
        bounds=[(0,.012)]*(2*ni)+[(max(-.045,-h-z),min(.045,h-z)) for h,z in zip(box,v)]
        bounds +=[(0,max(.001,x[k]+(.0002 if k!=0 else .00005))) for k in ids]
        obj=np.r_[np.full(2*ni,1e-4),np.zeros(nv),weigh[ids]]
        res=linprog(obj,A_ub=M,b_ub=rhs,bounds=bounds,method='highs')
        if not res.success:history.append([step,res.message]);break
        du=res.x[:ni]-res.x[ni:2*ni];dc=res.x[2*ni:2*ni+nv];tests=[];ok=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            cy=np.rint((c+h*du)*2**34)/2**34;vy=np.rint((v+h*dc)*2**34)/2**34
            z,_,_=allsites(dat,cy,vy,refnorm);tests.append([h,*z])
            if (z[0]<x[0]-1e-6 and weigh@z<weigh@x-1e-6 and
                np.all(z[3:5]<=np.maximum(.99985,x[3:5]+2e-6)) and
                all(g@abs(cy)<=lim+2e-9 for g,lim in budget)):
                c,v=cy,vy;ok=True;break
        history.append([step,ok,x.tolist(),tests])
        print('physical-and-full-positive-target-step',history[-1],flush=True)
        if not ok:break
    end,foot,_=allsites(dat,c,v,refnorm);del dat;gc.collect()
    sh=(37,47);extra=np.unique(np.vstack([foot,of[::5].reshape(-1,2)]),axis=0)
    q=np.vstack((material(sh,.721),extra));Q=getq(movie.s,q);target=Tensor(q)
    W0=movie.field(0.,q);sb=basis(W0,q,0.,sh,Q,fs);hm,ar=sb.evaluate(c*0,None)
    ref=(np.linalg.inv(np.linalg.cholesky(hm)),ar);modes=MODES[[0,3,4]]
    refam=waves(W0,sh,modes)[0]
    held=np.unique(np.r_[KNOTS,ht[::2],ht[ix],(np.arange(57)+.614)/57])
    price=[];amp=[];newfeet=[]
    for t in held:
        W=movie.field(t,q);b=basis(W,q,t,sh,Q,fs)
        zz=[local(b,cc,vv,Q,target,ta.area(vv,qa,aa),ref,modes,refam,False)
            for cc,vv in ((zero,zero_v),(c,v))]
        price.append([z[0] for z in zz]);amp.append([z[3] for z in zz]);newfeet.append(zz[1][1])
    cc=v.reshape(-1,3);floor=1+min(np.min(cc[:,0]-abs(cc[:,1])),np.min(cc[:,2]-abs(cc[:,1])))
    spec=np.array([[i,*o,*d,w] for i,o,d,w in fs]);raw=np.array(price)
    summary=dict(physical_fields=ni,terminal_safe_fields=int((stage==7).sum()),nonzero_world=int(np.count_nonzero(c)),
        tensor_entries=nv,tensor_certificate_floor=float(floor),derivative_error=fd,work=len(times),held=len(held),
        material_sites=len(q),terminal_mark_balls=len(radii),mark_radius_upper=float(radii.max()),work_start=start.tolist(),
        work_end=end.tolist(),independent=raw.max(axis=0).tolist(),harmonic_wave_ranges=np.ptp(amp,axis=0).tolist(),history=history)
    np.savez_compressed(o/'endpoint_safe_actual_world_and_area_normalized_positive_common_tensor.npz',
        world_spec=spec,world_control=c,target_control=v,target_shape=[9,11],reference_area=aa,
        target_norm=ta.area(v,qa,aa)[0],anchor_centers=centers,anchor_radii=radii,work_times=times,
        held_times=held,metrics=raw,amplitudes=amp,feet=newfeet)
    report(o,'physical-changes-and-all-three-registered-common-tensor-controls-on-the-new-regular-parallel.json',summary)
    print('full-positive-reference-and-actual-world',{k:v for k,v in summary.items() if k!='history'},flush=True)
if __name__=='__main__':main()
