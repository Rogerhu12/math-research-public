"""Transport the actually accepted three-eighths return into its own certified, time-independent common comparison atlas."""
from pathlib import Path
import json
import numpy as np
from explicit_forward_torus import ForwardTorus
from harmonic_world import pull
from canonical_joint_normal import material,report
from true_common_harmonic_jets import contact
from shared_covector import signed


def identity(z):
    return np.broadcast_to(np.eye(2),(len(z),2,2)).copy()


def compose(J,H,A,B):
    return J@A,np.einsum('pijk,pja,pkb->piab',H,A,A,optimize=True)+np.einsum('pij,pjab->piab',J,B)


def trigjet(q,k,c):
    ph=2*np.pi*q@k.T;co=np.cos(ph);sn=np.sin(ph);v,w=np.split(c[1:],2)
    val=c[0]+co@v+sn@w
    J=np.stack([2*np.pi*((-sn*k[:,j])@v+(co*k[:,j])@w) for j in (0,1)],axis=2)
    H=np.stack([-(2*np.pi)**2*((co*(k[:,i]*k[:,j]))@v+(sn*(k[:,i]*k[:,j]))@w)
                for i,j in ((0,0),(0,1),(1,0),(1,1))],axis=-1).reshape(-1,2,2,2)
    return q+val,identity(q)+J,H


def fullchart(y,layers):
    q=y.copy();J=identity(y);H=np.zeros((len(y),2,2,2))
    for k,c in layers:
        q,a,b=trigjet(q,k,c);J,H=compose(a,b,J,H)
    return q,J,H


def inverse_map(z,fun):
    q=z.copy()
    for it in range(35):
        p,J,H=fun(q);res=p-z
        if np.max(abs(res))<8e-13:return q
        step=np.linalg.solve(J,res[...,None])[...,0]
        if np.max(abs(step))>.45:step*=.45/np.max(abs(step))
        q-=step
    raise ArithmeticError(('unresolved chart inverse',float(np.max(abs(fun(q)[0]-z)))))


def shear(y,c):
    k=np.array([(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)])
    q=y.copy();J=identity(y);H=np.zeros((len(q),2,2,2))
    for j in (0,1):
        v=np.zeros((13,2));v[0,j]=c[j,0];ss=c[j,1::2];cc=c[j,2::2];w=2*np.pi*np.linalg.norm(k,axis=1)
        v[1:7,j]=cc/w;v[7:,j]=ss/w
        q,a,b=trigjet(q,k,v);J,H=compose(a,b,J,H)
    return q,J,H


def worldjet(F,t,y,Ay,By):
    coeff=F.coefficients(float(t));s,As,Bs=shear(y,coeff['material_shear'].reshape(2,13))
    A,B=compose(As,Bs,Ay,By)
    x,_=pull(coeff['chart'],s-coeff['shift']);W,Q=F.forward(float(t),x)
    Jq=Q[:,1:3].transpose(0,2,1);Hq=Q[:,[3,4,4,5]].reshape(-1,2,2,2).transpose(0,3,1,2)
    X=np.linalg.solve(Jq,A)
    b=B-np.einsum('pcij,pia,pjb->pcab',Hq,X,X,optimize=True)
    Y=np.linalg.solve(Jq,b.reshape(-1,2,4)).reshape(-1,2,2,2)
    T=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    first=np.einsum('pid,pia->pad',T,X)
    second=np.einsum('pijd,pia,pjb->pabd',H,X,X,optimize=True)+np.einsum('pid,piab->pabd',T,Y)
    return np.concatenate([W[:,:1],first,second[:,(0,0,1),(0,1,1)]],axis=1),float(np.max(abs(s-Q[:,0])))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    geo=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())
    ep=next(x for x in geo['endpoint_tests'] if x['index']==geo['index']);F=ForwardTorus(p,geo['index'])
    if F.h!=.375 or not ep['inside_selected_cap'] or min(v[2] for v in ep['signed'])<=.3:
        raise ArithmeticError('different physical parent')
    th=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
    d=F.direction;h=F.h
    layers=[(th['chart_frequencies'],c) for c in th['chart_layers']]+[(d['extra_chart_frequency'],h*d['extra_chart_coefficients'])]
    cc=th['density_coefficients']+h*d['density_increment'];k=th['density_frequencies']
    inc=d['shared_period_area_increment'];a,b=th['H'][0]+h*inc[:2];H=np.array([[a,b],[b,(1+b*b)/a]]);area=float(th['area']*np.exp(h*inc[2]))
    desc=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    marked=np.asarray(desc['material_sites'])
    active=geo['rows']+geo['refined'];worst=sorted(active,key=lambda x:-x['curvature'])[:30]+sorted(active,key=lambda x:-x['ball_test_witness'])[:30]
    spikes=[];tm=[]
    for q in worst:
        t=q['time'];tm.append(t);coef=F.coefficients(t)
        raw=np.array([q['focal_station'],q['ball_base'],q['ball_other']]);_,Q=F.forward(t,raw)
        y=inverse_map(Q[:,0],lambda zz:shear(zz,coef['material_shear'].reshape(2,13)))
        spikes.extend(fullchart(y,layers)[0])
    spike=np.unique(np.round(spikes,13),axis=0)
    shape=(47,61);zg=material(shape,.343)
    z=np.vstack([zg,fullchart(marked,layers)[0],spike]);nmark=len(marked)
    # Invert individual positive layers before composing their true Hessians.
    y=z.copy()
    for k0,d0 in reversed(layers):y=inverse_map(y,lambda zz:trigjet(zz,k0,d0))
    check,J,second=fullchart(y,layers);Ay=np.linalg.inv(J)
    By=-np.einsum('pai,pijk,pjb,pkc->pabc',Ay,second,Ay,Ay,optimize=True)
    phi=np.column_stack((np.cos(2*np.pi*z@k.T),np.sin(2*np.pi*z@k.T)))
    cert=json.loads((p/'whole-joint-nonlinear-physical-and-intrinsic-torus-results.json').read_text())['rows'][geo['index']]
    Z=cert['positive_controls']['curvature_and_positive_mass']['normalized_density_integral']
    rho=area*np.exp(phi@cc)/(.5*sum(Z));L=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(H)))
    ts=np.unique(np.r_[F.t,tm]);W=[];er=0.;focal=[];paired=[];bval=[];spec=[]
    for t in ts:
        w,res=worldjet(F,t,y,Ay,By);W.append(w);er=max(er,res)
        f,ij,v=contact(w,geo['r']);focal.append(f);paired.append(ij);bval.append(v)
        T=L@w[:,1:3];spec.append(float(np.max(abs(np.linalg.eigvalsh(T@T.transpose(0,2,1))/rho[:,None]-1.))))
    W=np.array(W);measures=desc['measures'];N=len(zg);sl=slice(N,N+nmark)
    marked_ratio=np.asarray(signed(W[0,sl,0],W[-1,sl,0],measures))/ep['diameter'][1]
    if np.max(abs(marked_ratio-np.array(ep['signed'])[:,2]))>5e-8:raise AssertionError(('material marks differ',marked_ratio,ep['signed']))
    np.savez_compressed(out/'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz',
        times=ts,site=z,grid_shape=shape,shift=np.zeros((len(ts),2)),jets=W,H=H,area=area,radius=geo['r'],
        signed=marked_ratio,material_mark_count=nmark,focal=focal,contact_pairs=paired,contact_values=bval,
        original_common_labels=y,original_curve_history=np.array(F.t),geometry_spikes=spike)
    np.savez_compressed(out/'three-eighths-analytic-comparison-density-for-the-actual-world-coordinates.npz',H=H,
        area=area,coefficients=cc,frequencies=k,interval_normalizer=Z)
    ans=dict(times=len(ts),sites=len(z),spikes=len(spike),marks=nmark,signed=marked_ratio.tolist(),
        chart_inverse=float(np.max(abs(check-z))),raw_inverse=er,spectral_peak=max(spec),
        measured_focal=float(np.max(focal)),measured_balls=float(np.max(bval)),initial_diameter=ep['diameter'])
    report(out,'actual-returned-physical-torus-six-jets-at-all-common-comparison-target-labels.json',ans)
    print('accepted three-eighths world in the same whole intrinsic target coordinates',ans,flush=True)


if __name__=='__main__':main()
