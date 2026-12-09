"""Polar-source and actual-coefficient prices for high-frequency cut adjoints."""
import json
from pathlib import Path

import numpy as np
from material_terminal_physical_cut_adjoints import M,NTHETA,N,FIRST,EXP,digest,shape_coefficients
from material_terminal_complete_angular_sweep import price_local,radial_weights
from material_terminal_calibrated_cut_and_volume import sample_residual
from material_terminal_load_budget import subset
from material_two_turn_meridian_center import inputs
from r607_eight_force_tests import BANDS,profiles

UP=1.000001
YH=1.07890e-8
YETA=16*1.85154e-12+1.66907e-13
YKAP=1.826562e-12+1.66907e-13
GAMMA=2.27989e-13
SIG=9.4384e-12
YZ=np.sqrt(306/.0998)*(GAMMA+2.241009e-20/np.sqrt(SIG))*UP


def first(folder,name):
    hits=list(folder.rglob(name))
    if len(hits)!=1:raise ValueError(('expected one input',name,len(hits)))
    return hits[0]


def directed_force(source,e,z):
    # Every saved positive diagonal multiplier is valid for a new trial.
    # Its old fitted column is only the choice of weights, not the new test.
    z=z[:,2]
    pf=first(source,'eight-packed.npz');phash=digest(pf)
    pack=np.load(pf,allow_pickle=False)
    q=pack['q2'];mass=pack['mass'];principal=pack['principal']
    price=np.zeros((len(e),5,8,4));span=np.zeros(len(e));leaves=0;seen=set()
    for f in source.rglob('pair-cost-*.npz'):
        with np.load(f,allow_pickle=False) as p:
            part=int(p['part'])
            if part in seen:raise ValueError('overlapping physical pieces')
            seen.add(part);leaves+=int(p['leaves']);span+=p['length'][e];price+=p['price'][e]
            if str(p['packSHA'])!=phash:raise ValueError('mixed measurement')
    nodes=pack['nodes']
    if seen!=set(range(16)) or leaves!=33043 or not np.allclose(span,np.diff(nodes)[e],atol=1e-17,rtol=2e-10):
        raise ValueError('incomplete time support')
    estimates=[]
    for t,i in enumerate(e):
        independent=np.sqrt(q[i]/M*z[t])
        w=profiles(mass[i,47:],q[i,47:],principal[i])
        modal=z[t,47:][None,None,:]/w
        primal=np.stack([modal[:,:,sl].sum(axis=2) for sl in BANDS],axis=2)
        b=np.sqrt(price[t]*primal).min(axis=(0,1))
        estimates.append([sum(independent[:47]),min(sum(independent[47:]),b[0],sum(b[1:]))])
    return np.array(estimates)*UP,principal[e]/34+4.79154174e-10


def load_tube(root,nodes):
    fp=first(root,'candidate-slot-comparison.npz');jp=first(root,'jet-allowance.json')
    if digest(fp)!='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6' or digest(jp)!='753a7cefa312b5a658b050c5b5f5a9b31d29e5200eee9b96499c19e598f647fd':
        raise ValueError('different R607/R497 physical difference')
    tape=np.load(fp);rows=np.array(json.loads(jp.read_text()))
    if not np.array_equal(nodes,tape['nodes']):raise ValueError('wrong allowance mesh')
    return {k:tape[k] for k in ('ratio','smoothHssRatio','integratedCollarHss','integratedCapHss')},rows


def tube(hull,nodes,i,south):
    tape,rows=hull
    l,r=nodes[i:i+2]
    ref=tape['ratio'][i].copy()
    sub=rows[(rows[:,0]<r)&(rows[:,1]>l)]
    edges=np.unique(np.r_[l,r,sub[:,0],sub[:,1]])
    edges=edges[(l<=edges)&(edges<=r)];maxima=np.zeros(6);regular=0.
    for a,b in zip(edges,edges[1:]):
        use=sub[(sub[:,0]<=a)&(sub[:,1]>=b)]
        if not len(use):raise ValueError('uncovered original collar')
        jets=np.min(use[:,2:8],axis=0)
        maxima=np.maximum(maxima,jets*ref)
        regular=max(regular,jets[3]*tape['smoothHssRatio'][i])
    hv,pp,aa,xx,xy,yy=maxima*UP+1e-141
    reg=regular*UP+1e-141
    extra=(tape['integratedCollarHss'][i]+tape['integratedCapHss'][i])*UP+1e-140
    iz=0 if south else 1;dist=r if south else nodes[-1]-l
    if dist>.51:raise ValueError('collar exceeds original polar estimates')
    # The global positive physical frame has P=1.512 and A=.513.
    w=(.01831563,.00973327)[iz]*1.000005*np.exp(1.002*dist)*UP
    cf=(2.88,1.398)[iz];W=(.6444,1.1246)[iz];K=(.999,2.51)[iz]
    metric=0 if south else 2.00001*1.236*8.450e-13
    # |X|<8.206, |M|<1.475 are R539/R608 real bounds.
    X=8.206;mm=1.475
    dw=(2*hv+(1+metric)*(2*1.512*pp+2*.513*aa+pp*pp+aa*aa)+2.55*metric)*UP
    dC=(metric*(1+cf)+(1+metric)*yy)*UP
    dM=(metric*mm+(1+metric)*xy)*UP
    dX=(metric*(1+X)+(1+metric)*xx)*UP
    dXs=(metric*(1+X)+(1+metric)*reg)*UP
    jl=(W-dw)**-1.5*UP
    dj=1.501*(W-dw)**-2.5*dw*UP
    A=(jl*dC+cf*dj)*UP;E=(jl*dM+mm*dj)*UP
    D=(jl*dX+X*dj)*UP
    Ds=(jl*dXs+X*dj)*UP
    # chi=0, g'=0 here. Product w^2 K is invariant under the local constant scaling.
    F=(.000120355,.000159047)[iz]
    V=w*w*(2*K*dj+3*jl*F/(W-dw)+1e-13)*UP
    eta=(0. if south else 1.236/16*w*w*jl*
        (2*(X+dX+cf+dC+2*2.511*2.23)+F*(1+6*2.23/(W-dw)))*UP)
    kap=2*w*w*(1.00001**2)*W**-1.5*UP
    return np.array([A,E,D,Ds,jl*(1+metric)*extra,V,eta,kap])


def residual_slots(graph,i):
    if not all((graph/f'graph-{k}-{i}.npz').is_file() for k in (-1,1)):
        if i in (0,4118):
            raise ValueError('the true cut requires both computed exterior graphs')
        # Free H1 point trace for every Fourier coefficient, all physical
        # points in [0,T] with T>11.9. Its diagonal trace norm is bounded
        # by coth(T*omega)/omega, including both natural boundaries.
        freq=np.sqrt(1+NTHETA**2)
        slots=YH*np.sqrt(np.max((NTHETA[None,:]**(2*np.arange(3)[:,None]))/
                                (freq*np.tanh(11.9*freq)),axis=1))*UP
        return slots,np.stack((slots,slots))
    q=price_local(graph,int(i))
    r=np.array(q['meanTrace'])[:,0,:]
    marg=np.array(q['shift'])[:,None]
    res=np.array(q['reserve'])[:,None]
    omega=np.sqrt(1+NTHETA**2)
    pure=np.sqrt(np.max(NTHETA[None,:]**(2*np.arange(3)[:,None])/omega,axis=1))*UP
    samples=sample_residual(r,pure[None,:],marg,res)
    coeff,rr=radial_weights()
    width=q['nodes'][1]-q['nodes'][0]
    mx=np.max(NTHETA[None,:]**(2*np.arange(3)[:,None]),axis=1)
    full=coeff@samples+np.sqrt(width*rr[:,None]*mx)*YZ
    return np.max(full,axis=0)*UP,samples[[0,-1]]*UP


def merge(root,data,graph,name,out):
    south=name=='south'
    summary=json.loads((data/'summary.json').read_text())
    if summary['side']!=name:raise ValueError('wrong side')
    p=data/'signed-collar-test-prices.npz'
    if digest(p)!=summary['pricesSha']:raise ValueError('different recovered field')
    ref=np.load(p,allow_pickle=False)
    e=ref['cells'];nodes,bank=inputs(root)
    if not np.array_equal(nodes,ref['nodes']):raise ValueError('cut clock')
    mass=ref['fieldMass2'];H=summary['h1'];mcut=ref['cutCoefficients']
    force,W=directed_force(root,e,mass)
    wnorm=float(np.sqrt(np.sum(mass.sum(axis=2)*W))*UP)
    # The last ordinary alternative already includes the complete installed force.
    source_options=[(np.sum(force)+2.206065e-18*H+(7.129289e-15+3.104920e-14)*wnorm
             +1.349704e-8*3.99031e-10*H)*UP,H*1.644e-17*UP]
    actual=np.zeros((len(e),8));test=np.sqrt(mass.sum(axis=2))*UP
    deriv2=0.
    hull=load_tube(root,nodes)
    for k,i in enumerate(e):
        h=nodes[i+1]-nodes[i];zN,zA,zV=test[k]
        a,bc,d,ds,sx,v,eta,kap=tube(hull,nodes,i,south)
        # Original signed finite Fourier bank vs exact R497, including all
        # signed modes up to 708. Fixed finite compression only.
        bad=np.max([np.array(bank.rows[g][0][2:6]) for g in subset(bank.starts,*nodes[i:i+2])],axis=0)
        a,bc,d,v=np.array([a,bc,d,v])+8.63*bad+2e-13
        ds+=8.63*bad[2]+2e-13
        sv,se=residual_slots(graph,i);v0,v1=sv[:2]
        if k==0:cut_01=se[0 if south else 1,:2]
        shp=np.load(data/f'physical-collar-{i}.npy',mmap_mode='r')
        cc,cr=shape_coefficients(shp)
        # |P_k(x)|<=1 on [-1,1].
        capmode=np.ldexp((abs(cc)+cr).sum(axis=(0,2))*UP,EXP)
        amax=np.linalg.norm(np.sqrt(M)*NTHETA*capmode)*UP
        dcost=min(d*zA*np.sqrt(h),ds*zA*np.sqrt(h)+sx*amax)
        deriv2+=(a*zN+bc*zA)**2
        actual[k]=[a*zN+bc*zA,v1*(bc*zN*np.sqrt(h)+dcost),
                   v0*v*zV*np.sqrt(h),eta*zV*np.sqrt(h),kap*zV*np.sqrt(h),v0,v1,amax]
    body=[np.sqrt(deriv2)*YH,actual[:,1].sum(),actual[:,2].sum()]
    # H^1/2 trace by real interpolation between the certified L2 and H1 boundaries.
    cutH=np.sqrt(cut_01[0]*np.hypot(*cut_01))*UP
    td=(.000088310+6.85e-8 if south else .000016162+8.88e-8)
    traceL2=np.linalg.norm(np.sqrt(M)*np.sum(abs(mcut),axis=1))*UP
    cap=td*cutH*summary['hHalfCut']
    # The reference constant column has the explicitly nonzero mean.
    mu=.000035918233789 if south else .000004099098897
    terr=8.147e-8 if south else 1.235e-9
    mean_z=np.sum(abs(mcut[0]))*UP
    cap+=(mu+terr)*cut_01[0]*mean_z+terr*(cut_01[0]*summary['hHalfCut']+mean_z*cutH)+1e-120
    etaN=.000034432437*traceL2*(not south)
    ports=[YETA*(sum(actual[:,3])+etaN),YKAP*sum(actual[:,4])]
    # Each group gives a simultaneous envelope for its disjoint signs. Sum
    # the envelopes in each original test coordinate and radial cell first.
    groups=sorted(root.rglob('primitives-'+name+'-*.npz'))
    q=list(map(lambda f:np.load(f,allow_pickle=False),groups))
    if len(q)!=3 or not np.array_equal(np.sort(np.concatenate([v['order'] for v in q])),np.arange(FIRST,N)):
        raise ValueError('incomplete continuous observation family')
    if any(str(v['trialSummarySha'])!=digest(data/'summary.json') or
            not np.array_equal(v['cells'],np.sort(e)) for v in q):raise ValueError('changed test cover')
    tr=sum(v['trace'] for v in q);bb=sum(v['bubbles'] for v in q)
    zero=sum(np.sqrt(v['complementMass2'])*UP for v in q)
    hh=np.diff(nodes)[np.sort(e)]
    traceL=np.sqrt(1/(M*np.sqrt(1+NTHETA**2)*np.tanh(np.sqrt(1+NTHETA**2)*nodes[-1])))
    retained=np.linalg.norm(tr.sum(axis=0)*traceL)+np.sqrt(np.sum(bb**2*hh[:,None,None]*
                (2*np.arange(2,7)-1)[None,:,None]/(4*M[None,None,:])))
    ret_fee=2.533*YH*retained
    zfee=YZ*np.linalg.norm(zero)
    den=.000698 if south else .0001255
    known=1.945e-17 if south else 2.333e-18
    low=2.184e-5 if south else .000106
    high=(known+1.00691*(min(source_options)+ret_fee+zfee+sum(body)+cap+sum(ports))/den)*UP
    result=dict(side=name,retainedSource=source_options,measured16Force=np.sum(force,axis=0).tolist(),
        referenceFieldRetained=[retained,ret_fee],referenceFieldComplement=[np.linalg.norm(zero),zfee],
        fieldDifference=body,parameterDifference=ports,cap=cap,low=low,high=high,
        total=(high+low)*UP,goal=.0002)
    if not all(np.isfinite([high,retained,cap,*body,*ports])):raise ValueError('nonfinite endpoint price')
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'actual-error-by-cell.npz',cells=e,model=actual,force=force,
                        directedZ=zero,nominal=tr,bubbles=bb)
    (out/'price.json').write_text(json.dumps(result,indent=2)+'\n')
    print('TRUE_NATURAL_CUT_OBSERVATION',json.dumps(result),flush=True)


if __name__=='__main__':
    import sys
    root,trial,graph,name,out=sys.argv[1:]
    merge(Path(root),Path(trial),Path(graph),name,Path(out))
