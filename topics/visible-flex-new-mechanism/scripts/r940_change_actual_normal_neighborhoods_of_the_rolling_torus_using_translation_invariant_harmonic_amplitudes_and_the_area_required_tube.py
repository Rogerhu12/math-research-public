"""Move true normal neighborhoods of the endpoint-moving torus.
The normalized harmonic amplitudes and periods are invariant under
dilation. Both curvature and chord tests include the scaling forced
by exact equality of the physical areas.
"""
from pathlib import Path
import gc
import numpy as np
from scipy.optimize import linprog
from finite_contact_gauged_movie import nets,phase_att
from endpoint_hodge_geometry_world import Station,getq,KNOTS,time_weights
from five_time_anchored_product_charts import Surface
from compact_world_parallel_repair import R,reps
from constant_area_parallel_repair import frame,material,report
from harm_world import Periods
from exact_periods import gradient

MODES=np.array([(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2),(1,2),
                (2,1),(2,-1),(1,-2),(3,0),(0,3)],int)

def parent(s,t,p,a,layers,cap):
    W,D=nets(s,t,p,layers,a['spec'],a['control'])
    return W+phase_att(t,a['held_times'],cap)*D

def waves(W,shape,modes,tangent=False):
    n=int(np.prod(shape))
    h=Periods(W[:n,1:3].reshape(*shape,2,3))
    k=2*np.pi*modes
    z=np.exp(1j*np.einsum('...i,ji->...j',h.U,k))
    A=h.density.mean()
    f=(z*h.density[:,:,None]).mean((0,1))/A
    amps=abs(f)
    if not tangent:
        return amps,None,None
    loads=[];stresses=[]
    for j in range(len(k)):
        # This real functional is differentiable whenever the moment is nonzero.
        if amps[j]<1e-11:
            raise ArithmeticError('zero normalized harmonic amplitude')
        phi=z[:,:,j]*f[j].conjugate()/amps[j]
        v=(phi.real-amps[j])/A
        rhs=-phi.imag*h.density/A
        # The two right hand sides are proportional for one Fourier mode.
        w=gradient(h.solve(rhs),h.k,h.l)
        dk=h.D@k[j]
        M=-(w[...,None]*dk[...,None,:]+dk[...,None]*w[...,None,:])/2
        a=h.density*v+np.einsum('...ij,...ij->...',M,h.C)
        S=.5*a[...,None,None]*h.inverse-h.density[...,None,None]*(h.inverse@M@h.inverse)
        loads.append((2*S@h.T/n).reshape(n,2,3))
        stresses.append(S.reshape(n,2,2))
    return amps,np.asarray(loads),np.asarray(stresses)

def scalar_patch(W,c,width):
    Y=W[:,0]-c
    z=np.maximum(0.,1.-np.einsum('ni,ni->n',Y,Y)/width**2)
    g=-8*z[:,None]**3*Y/width
    T=W[:,1:3]
    dT=np.einsum('nc,nic->ni',Y,T)
    hh=48*z[:,None,None]**2*dT[:,:,None]*dT[:,None,:]/width**3
    hh-=8*z[:,None,None]**3*(T@T.transpose(0,2,1))/width
    q=np.column_stack([hh[:,0,0],hh[:,0,1],hh[:,1,1]])
    return np.column_stack([width*z**4,np.einsum('nc,nic->ni',g,T),
                            q+np.einsum('nc,nic->ni',g,W[:,3:])])

def basis(W,q,t,shape,Q,fs):
    b=object.__new__(Station)
    b.t=t;b.q=q;b.n=int(np.prod(shape));b.shape=shape;b.Q=Q;b.W=W;b.count=len(fs)
    h=time_weights(t);ids=[];V=[];L=[]
    for j,(stage,center,direction,width) in enumerate(fs):
        if h[stage]==0:continue
        loc=np.flatnonzero(np.sum((W[:,0]-center)**2,axis=1)<width**2)
        if not len(loc):continue
        value=np.zeros((len(q),6));value[loc]=h[stage]*scalar_patch(W[loc],center,width)
        ids.append(j);V.append(direction);L.append(value)
    b.ids=np.array(ids,int);b.dirs=np.asarray(V).reshape(-1,3)
    b.b=np.stack(L,axis=1) if L else np.empty((len(q),0,6))
    return b

def actual(b,c):
    if len(b.ids):
        return b.W+np.einsum('nis,ic->nsc',b.b,c[b.ids,None]*b.dirs,optimize=True)
    return b.W

def select_fields(s,a,layers,cap,shape,off):
    p=material(shape,off);Q=getq(s,p)
    WW=[parent(s,t,p,a,layers,cap) for t in KNOTS]
    aa=np.array([waves(W,shape,MODES)[0] for W in WW])
    idx=np.argsort(np.ptp(aa,axis=0))[-4:]
    modes=MODES[idx];fs=[]
    for h,t in enumerate(KNOTS[1:],1):
        W=WW[h];N,rho,G,k,_=frame(W);II=np.einsum('nsc,nc->ns',W[:,3:],N)
        I=np.stack((II[:,0],II[:,1],II[:,1],II[:,2]),axis=-1).reshape(-1,2,2)
        _,_,S=waves(W,shape,modes,True)
        pressure=-2*np.einsum('hnij,nij->hn',S,I)
        def put(i,w):
            if any(h==a0 and abs(w-w0)<.001 and np.linalg.norm(W[i,0]-x)<.18 for a0,x,_,w0 in fs):
                return
            fs.append((h,W[i,0].copy(),N[i].copy(),w))
        for v in pressure:
            put(int(np.argmax(v)),.65);put(int(np.argmin(v)),.65)
        eig=np.linalg.eigvalsh(Q@G@Q.transpose(0,2,1))
        for z in (1-eig[:,0],eig[:,1]-1):
            for i in reps(z,p,2):put(i,.48)
        for z in (-k[:,0],k[:,1]):
            for i in reps(z,p,3):put(i,.30)
    return modes,fs,aa

def dataset(s,ts,q,shape,Q,a,layers,cap,fs):
    return [basis(parent(s,t,q,a,layers,cap),q,t,shape,Q,fs) for t in ts]

def value(b,c,ref,modes,refam,rows=False):
    met,foot,rr,H=b.evaluate(c,ref,rows)
    W=actual(b,c);N,rho,_,_,_=frame(W)
    lr=np.log(rho[:b.n].mean()/ref[1]);factor=np.exp(.5*lr)
    # The only dilation compatible with the initial area is exp(-lr/2).
    met[3:5]*=factor
    amps,L,_=waves(W,b.shape,modes,rows and len(b.ids)>0)
    delta=amps-refam
    if rows and len(b.ids):
        area_rows=[z for z in rr if z[2]==2]
        area_grad=area_rows[0][0]
        rr=[((g+.5*v*area_grad)*factor,v*factor,j) if j in (3,4) else (g,v,j) for g,v,j in rr]
        for j,force in enumerate(L):
            row=np.zeros(b.count)
            row[b.ids]=np.einsum('nic,nji,jc->j',force,b.b[:b.n,:,1:3],b.dirs,optimize=True)
            rr.extend([(row,delta[j],5),(-row,-delta[j],5)])
    return np.r_[met,abs(delta).max()],foot,rr,amps

def bankval(B,c,ref,modes,refam,jac=False):
    out=[value(b,c,ref,modes,refam,jac) for b in B]
    return (np.max([v[0] for v in out],axis=0),np.vstack([v[1] for v in out]),
            [r for v in out for r in v[2]],np.array([v[3] for v in out]))

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);s=Surface(p)
    a=np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz')
    layers=list(zip(a['prior_axes'],a['prior_layers']));held=a['held'];ht=a['held_times']
    g0=held[:,0,3:].max(axis=1);g1=held[:,1,3:].max(axis=1);cap=np.ones(len(ht))
    ix=g1>.99895;cap[ix]=np.clip((.99890-g0[ix])/np.maximum(g1[ix]-g0[ix],1e-8),0,1)
    modes,fs,seed=select_fields(s,a,layers,cap,(29,35),.578)
    n=len(fs);c=np.zeros(n);width=np.array([v[3] for v in fs]);stage=np.array([v[0] for v in fs])
    oldfeet=a['feet'].reshape(len(ht),5,2)
    important=np.unique(np.r_[g1.argsort()[-18:],held[:,1,0].argsort()[-14:],
                              held[:,1,1].argsort()[-10:]])
    extra=np.unique(oldfeet[important].reshape(-1,2),axis=0)
    ts=np.unique(np.r_[KNOTS,np.arange(17)/16,ht[important],(np.arange(8)+.43)/8])
    def prepare(ts,shape,off,extra):
        q=np.vstack([material(shape,off),extra]);Q=getq(s,q)
        B=dataset(s,ts,q,shape,Q,a,layers,cap,fs)
        H,A=B[0].evaluate(c*0,None)
        return B,(np.linalg.inv(np.linalg.cholesky(H)),A),waves(B[0].W,shape,modes)[0]
    B,ref,refam=prepare(ts,(23,29),.294,extra)
    weights=np.array([1.,4.,1.,0.,0.,12.]);history=[]
    fd=0.;x,_,rr,_=bankval(B,c,ref,modes,refam,True);start=x.copy()
    b=B[len(B)//2];amps,L,_=waves(b.W,b.shape,modes,True)
    rng=np.random.default_rng(72919);u=rng.normal(size=n)*.001;d=actual(b,u)-b.W
    lpgrad=np.einsum('knic,nic->k',L,d[:b.n,1:3])
    fd=np.max(abs((waves(b.W+d*1e-4,b.shape,modes)[0]-waves(b.W-d*1e-4,b.shape,modes)[0])/2e-4-lpgrad))
    if fd>5e-8:raise ArithmeticError(('normalized harmonic shape adjoint',fd))
    # Each compact normal map satisfies ||D displacement||<=2 sum|c|
    # and ||D^2 displacement||<=8 sum |c|/w on one knot, hence also
    # throughout the convex two-knot time interpolation.
    budget=[(2.*(stage==k),.15) for k in range(1,len(KNOTS))]
    budget += [(8./width*(stage==k),4.) for k in range(1,len(KNOTS))]
    budget += [(width*(stage==len(KNOTS)-1),.00135)]
    for step in range(7):
        x,_,rows,_=bankval(B,c,ref,modes,refam,True) if step else (x,None,rr,None)
        G=np.array([r[0] for r in rows]);v=np.array([r[1] for r in rows]);j=np.array([r[2] for r in rows])
        objective=[0,1,2,5];S=np.zeros((len(v),4));rhs=-v.copy()
        for k,idx in enumerate(objective):
            S[j==idx,k]=-1
        for idx in (3,4):
            rhs[j==idx]+=max(.9997,x[idx]+1e-6)
        M=np.column_stack([G,-G,S])
        for g,limit in budget:
            M=np.vstack([M,np.r_[g,g,np.zeros(4)]])
            rhs=np.r_[rhs,limit-g@abs(c)]
        limits=[x[0]+5e-6,x[1]+8e-5,max(.0008,x[2]+4e-5),x[5]+2e-5]
        result=linprog(np.r_[np.full(2*n,.00001),weights[objective]],
            A_ub=M,b_ub=rhs,bounds=[(0,.006)]*(2*n)+[(0,z) for z in limits],method='highs')
        if not result.success:
            history.append([step,result.message]);break
        direction=result.x[:n]-result.x[n:2*n];trials=[];ok=False
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((c+h*direction)*2**37)/2**37
            z,_,_,_=bankval(B,y,ref,modes,refam)
            trials.append([h,*z])
            if (weights@z<weights@x-5e-7 and z[0]<=x[0]+8e-6 and
                np.all(z[3:5]<=np.maximum(.99985,x[3:5]+2e-6)) and
                all(g@abs(y)<=lim+1e-10 for g,lim in budget)):
                c=y;ok=True;break
        history.append([step,ok,x.tolist(),trials])
        print('area-required-contact-and-amplitude-step',history[-1],flush=True)
        if not ok:break
    bank_end,workfeet,_,_=bankval(B,c,ref,modes,refam);del B;gc.collect()
    ts2=np.unique(np.r_[KNOTS,ht[::2],ht[important],(np.arange(73)+.281)/73])
    extra=np.unique(np.vstack([workfeet,oldfeet[::4].reshape(-1,2)]),axis=0)
    sh=(37,47);q=np.vstack([material(sh,.715),extra]);Q=getq(s,q)
    base=basis(parent(s,0.,q,a,layers,cap),q,0.,sh,Q,fs)
    H,A=base.evaluate(c*0,None);ref=(np.linalg.inv(np.linalg.cholesky(H)),A)
    f0=waves(base.W,sh,MODES)[0]
    check=[];amps=[];feet=[];scaled_gram=[];physical_area=[]
    for t in ts2:
        b=basis(parent(s,t,q,a,layers,cap),q,t,sh,Q,fs)
        pair=[value(b,cc,ref,MODES,f0) for cc in (c*0,c)]
        check.append([v[0] for v in pair]);feet.append(pair[1][1]);amps.append([v[3] for v in pair])
        gvals=[];avals=[]
        for cc in (c*0,c):
            W=actual(b,cc);N,rho,G,k,V=frame(W);ar=rho[:b.n].mean()/ref[1]
            eig=np.linalg.eigvalsh((Q@G@Q.transpose(0,2,1))/ar)
            gvals.append(max(1-eig[:,0].min(),eig[:,1].max()-1));avals.append(ar)
        scaled_gram.append(gvals);physical_area.append(avals)
    raw=np.array(check);mass=np.array(amps)
    spec=np.array([[j,*o,*d,w] for j,o,d,w in fs])
    out=dict(fields=n,nonzero=int(np.count_nonzero(c)),work=len(ts),independent=len(ts2),
             independent_sites=len(q),selected_modes=modes.tolist(),fourier_adjoint_error=fd,
             area_normalized_gram=np.max(scaled_gram,axis=0).tolist(),work_start=start.tolist(),work_end=bank_end.tolist(),
             independent_maxima=raw.max(axis=0).tolist(),twelve_amplitude_ranges=np.ptp(mass,axis=0).tolist(),
             endpoint_displacement=float(budget[-1][0]@abs(c)),
             first_derivative=max(g@abs(c) for g,_ in budget[:7]),
             second_derivative=max(g@abs(c) for g,_ in budget[7:14]),history=history)
    np.savez_compressed(o/'registered_normal_neighbors_and_true_harmonic_amplitudes_on_the_rolling_torus.npz',
          spec=spec,controls=c,work_times=ts,held_times=ts2,metrics=raw,moments=mass,feet=feet,area_ratio=physical_area,area_normalized_gram=scaled_gram,
          attenuation_times=ht,attenuation_caps=cap,selected_modes=modes,all_modes=MODES)
    report(o,'rolling-surface-normal-harmonic-amplitudes-and-area-required-contacts.json',out)
    print('intrinsic-amplitudes-and-real-area-tube',{k:v for k,v in out.items() if k!='history'},flush=True)
if __name__=='__main__':main()
