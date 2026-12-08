"""Move actual surfaces and material origins from the curvature-restored torus with three intrinsic mode constraints."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack
from signed_repair import (Family, normal, interp, grid, coeff, embed, dimensions,
                           contact_rows, RealWorldSamples, fd, Samples, wt, shear, pair_peaks)
from spectral_exchange import spectral_rows, metrics, unpack, PhysicalState, contacts
from amplitude_rows import amplitude_rows

WAVES = np.array([[1,-1],[2,0],[3,1]])


def physical_modes(sample, derivative):
    val, stress = amplitude_rows(sample.o, WAVES, derivative)
    if not derivative:
        return val
    tangent = sample.o.T
    ph = sample.phase
    rows = [ph.deriv(2*S@tangent, sample.L, sample.dL, sample.T) for S in stress]
    return val, np.c_[rows, np.zeros((len(WAVES),2))]


def frozen_motion(phases, labels, rec, C, T, cap, derivative):
    sides=[]; X=[]
    for ph in phases:
        v=coeff(T,C,ph.t)
        s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],labels)
        s.isfirst=(ph.t==0)
        s.positions=s.Wraw[:,0]@s.L.T*s.scale
        sides.append(s); X.append(s.positions)
    val=[]; rows=[]
    for r in rec:
        ids=np.array(r['labels']); w=np.array(r['weights'],float); w/=w.sum()
        a,b=X[0][ids],X[1][ids]; ma=w@a; mb=w@b
        U,_,V=np.linalg.svd(((a-ma).T*w)@(b-mb))
        R=(U*np.array([1,1,r['sign']*np.linalg.det(U@V)]))@V
        tr=mb-ma@R; d=a@R+tr-b; low=float(np.sqrt(w@np.sum(d*d,axis=1)))
        val.append(low/cap)
        if derivative:
            rr=dict(r,T=R,translation=tr,lower=low)
            rows.append(sum(embed(fd.endpoints(*X,rr,cap,s)[None],s.phase.t,T) for s in sides))
    return np.array(val),rows


def sample(phases,C,T,z):
    values=[]; S=[]
    for ph in phases:
        v=coeff(T,C,ph.t)
        s=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
        S.append(s)
    ell=np.array([s.ell for s in S]); ab=np.array([shear(s) for s in S])
    peak,hi,lo=pair_peaks(ell,ab)
    return S,ell,ab,peak,hi,lo


def physical_geometry(model,T,C,lam,derivative):
    rows=[]; excess=[]
    for ph,data in model:
        v=coeff(T,C,ph.t)[:-2]
        rr=contact_rows(ph,v,data,derivative)
        q,J=rr if derivative else (rr,None)
        nf,nb,nd=dimensions(data); count=nf+nb
        excess.extend(q[:count]-.9985)
        if derivative:rows.append(embed(J[:count],ph.t,T))
        if nd and ph.t==0:
            excess.extend(q[count:]-.99986*lam)
            if derivative:rows.append(embed(J[count:],0.,T))
        if nd and ph.t==1:
            i=count+np.argmax(q[count:]);excess.append(1.015*lam-q[i])
            if derivative:rows.append(-embed(J[i:i+1],1.,T))
    return np.array(excess),rows


def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    inp=np.load(prev/'signed-measure-curvature-restored-physical-controls.npz')
    T,C,lam,cap=inp['times'],inp['coefficients'].copy(),float(inp['diameter_scale']),float(inp['reference_cap'])
    C0=C.copy(); held=np.load(prev/'held-signed-measure-repaired-curvature-and-full-registered-tensors.npz')
    base=np.load(prev/'geometry-reserved-canonical-conformal-controls.npz');fam=Family(prev)
    bank=np.load(prev/'actual-physical-contact-bank-3.npz')
    labels=np.load(prev/'actual-endpoint-labels-for-the-two-rotation-components.npz')['canonical']
    rec=json.loads((prev/'frozen-two-signed-dense-endpoint-measures.json').read_text())
    groups={}
    for i,t in enumerate(bank['times']):
        d=unpack(bank,i); groups.setdefault(float(t),[]).append(d)
    ref=None
    def phase(t,sh,z,ge=(9,11)):
        nonlocal ref
        p,ref=normal.inputs(fam,interp(t,base['times'],base['coeff']),t,sh,ge,z,cap,ref)
        p.r=lam*cap/10
        return p
    fit_times=np.unique(np.r_[T,np.arange(1,20,2)/20])
    z=grid(35,39,.377).reshape(-1,2)
    states=[phase(t,(61,69),z) for t in fit_times]
    model=[]
    for t,g in groups.items():
        d={k:np.unique(np.concatenate([a[k] for a in g]),axis=0) for k in g[0]}
        model.append((phase(t,(83,95),labels),d))
    ep=[phase(t,(95,107),labels) for t in (0.,1.)]
    first,_=frozen_motion(ep,labels,rec,C,T,lam*cap,False)
    if abs(first[0]-.3052804434)>2e-5:raise ArithmeticError(('actual retained witness labels',first))
    print('restored physical world, independent signed measures, contact times',first,len(model),flush=True)
    hist=[];n=C.size;check=[]
    for iteration in range(4):
        S,ell,ab,peak,hi,lo=sample(states,C,T,z)
        vals=[]; J=[]
        for i,s in enumerate(S):
            m,jac=physical_modes(s,True); vals.append(m);J.append(embed(jac,states[i].t,T))
            if iteration==0 and i in (0,len(S)-1):
                rng=np.random.default_rng(412+i);direction=rng.normal(size=len(s.h));direction/=np.linalg.norm(direction)
                ds=6.e-6
                def pert(sign):return amplitude_rows(s.phase.linear(s.h+sign*ds*direction)[0],WAVES,False)[0]
                err=float(np.max(abs((pert(1)-pert(-1))/(2*ds)-jac[:,:-2]@direction)))
                check.append(err)
                if err>2e-6:raise ArithmeticError(('physical H-corrected mode differential',err))
        vals=np.array(vals);span=np.maximum(np.ptp(vals,axis=0),1e-8)
        gap=vals[-1]-vals[0];end=np.maximum(abs(gap),1e-8)
        metrics.saved=ell,ab,peak,hi,lo
        spec,v=spectral_rows(states,C,T,z)
        excess,geometry_rows=physical_geometry(model,T,C,lam,True)
        signed,mrows=frozen_motion(ep,labels,rec,C,T,cap*lam,True)
        A=[]; rhs=[]
        def constraint(M,extra,target):
            A.append(hstack([M,csr_matrix(extra)],format='csr'));rhs.extend(target)
        gg=vstack(geometry_rows,format='csr')
        constraint(gg,np.zeros((len(excess),4)),np.maximum(-excess,1.e-7))
        constraint(-vstack(mrows),np.zeros((len(mrows),4)),signed-.3020)
        constraint(spec,np.c_[np.zeros((len(v),3)),-.22*v.max()*np.ones(len(v))],v.max()-v)
        for j,t in enumerate(fit_times):
            for sg in (-1.,1.):
                constraint(sg*J[j],np.c_[-sg*np.eye(3),-.5*span],.5*span-sg*vals[j])
        for sg in (-1.,1.):
            constraint(sg*(J[-1]-J[0]),np.c_[np.zeros((3,3)),-end],end-sg*gap)
        trust=.0015
        ans=linprog(np.r_[np.zeros(n+3),1.],A_ub=vstack(A,format='csr'),b_ub=rhs,
             bounds=[(-trust,trust)]*n+[(0,1)]*3+[(-.5,.02)],method='highs')
        if not ans.success:raise ArithmeticError(ans.message)
        dc=ans.x[:n].reshape(C.shape)
        np.savez_compressed(out/f'physical-mode-and-tensor-direction-{iteration}.npz',before=C,direction=dc,times=T,work_modes=vals)
        trials=[];success=False
        for a in (1.,.5,.25,.125,.0625,.03125):
            cand=C+a*dc; nc,_=physical_geometry(model,T,cand,lam,False)
            motion,_=frozen_motion(ep,labels,rec,cand,T,cap*lam,False)
            ss,_,_,pp,_,_=sample(states,cand,T,z);vv=np.array([physical_modes(s,False) for s in ss])
            ve=abs(vv[-1]-vv[0]);vs=np.ptp(vv,axis=0)
            row=dict(a=a,pair=float(pp.max()),end=ve.tolist(),span=vs.tolist(),motion=motion.tolist(),geometry=float(nc.max()))
            trials.append(row)
            if (nc.max()<=max(2e-7,excess.max()+1e-7) and motion.min()>.302 and pp.max()<peak.max()-1e-8
                 and np.max(ve/end)<1-1e-7 and np.max(vs/span)<1-1e-7):
                C=cand;success=True;break
        report=dict(iteration=iteration,initial_pair=float(peak.max()),initial_end=end.tolist(),
                    initial_span=span.tolist(),eta=float(ans.fun),accepted=success,trials=trials)
        hist.append(report);print('actual physical step with all three intrinsic endpoint amplitudes and full tensor peak',report,flush=True)
        np.savez_compressed(out/'joint-intrinsic-mode-and-tensor-physical-controls.npz',times=T,coefficients=C,
              diameter_scale=lam,reference_cap=cap,initial=C0)
        if not success:break
    del states,model,S
    htime=np.unique(np.r_[held['times'],(np.arange(39)+.137)/39])
    z=grid(61,67,.513).reshape(-1,2);ref=None; G=[];E=[];B=[];geo=[];amps=[];diam=[]
    for t in htime:
        ph=phase(t,(95,107),z,(151,163));v=coeff(T,C,t);ss=RealWorldSamples(ph,v[:-2],ph.shift+v[-2:],z)
        amps.append(physical_modes(ss,False));G.append(ss.worldG);E.append(ss.ell);B.append(shear(ss))
        q,_=ph.state(v[:-2],ph.shift+v[-2:],False)
        f,b=q['focal'],q['ball']
        if float(t) in groups or t in (0.,1.):
            d=contacts(PhysicalState.make(ph,v[:-2],ph.r),(141,153),t in (0.,1.))
            f=max(f,float(d['focal'].max()));b=max(b,float(d['ball'].max()))
            if t in (0.,1.):diam.append(float(d['diameter'].max()/cap))
        geo.append([f,b,q['chartdet'],q['Hres']])
    G,E,B,geo,amps=map(np.asarray,(G,E,B,geo,amps))
    res,H=wt.full_price(G,E,B,ref.H,ref.A)
    motion,_=frozen_motion(ep,labels,rec,C,T,cap*lam,False)
    outcome=dict(steps=sum(int(x['accepted']) for x in hist),times=len(htime),points=len(z),full=res,
        actual_end=(amps[-1]-amps[0]).tolist(),actual_span=np.ptp(amps,axis=0).tolist(),focal=float(geo[:,0].max()),
        ball=float(geo[:,1].max()),det=float(geo[:,2].min()),H=float(geo[:,3].max()),signed=motion.tolist(),
        diameter_scales=diam,reference_scale=lam,fd=check)
    print('independent changed physical field, intrinsic amplitudes, complete common tensor and geometry',outcome,flush=True)
    (out/'actual-physical-mode-and-tensor-joint-steps.json').write_text(json.dumps(dict(history=hist,held=outcome)))
    np.savez_compressed(out/'independent-physical-modes-metric-and-tube.npz',times=htime,z=z,amplitudes=amps,geometry=geo,common=H,actual_G=G)
if __name__=='__main__':main()
