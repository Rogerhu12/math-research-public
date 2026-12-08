"""Apply the certified endpoint Wiener and finite meridional observation bounds."""
import argparse
import gzip
import json
from pathlib import Path
import numpy as np
from material_terminal_calibrated_trial_observations import one

STRIPS=(0.,.0009,.00225,.005)
EPS=1.00000002
GAMMA=2.27989e-13
SCALAR=2.241009e-20


def cap_prices(direct,known,side):
    # Each row bounds the norm of a separate angular derivative, but the
    # underlying real cosine coefficients belong to the same unknown trace.
    # Every positive convex combination of these twelve squared inequalities
    # remains true. Optimize only over the tested dyadic convex combinations.
    n=3*np.arange(1,355);j=n//3
    M=np.array([.5*n**(2*d)*np.cosh(2*n*b)
                for b in STRIPS for d in range(3)])
    r=np.asarray(direct,dtype=float).ravel()
    if r.shape!=(12,) or np.min(r)<=0 or not np.isfinite(r).all():
        raise ValueError('invalid mean-square meridional observation')
    D=(.000698,.0001255)[side]
    target=1.01**j*n*(n+1.003)
    weights=M/(r[:,None]**2)
    best=np.inf;winner=None
    for l in range(12):
        for k in range(l+1):
            for a in range(33):
                w=((32-a)*weights[l]+a*weights[k])/32.
                bound=np.sqrt(np.sum(target**2/w))*EPS
                if bound<best:best=bound;winner=[l,k,a]
    U=(known['angular']+best/D)*EPS
    m=(known['mean']+direct[0,0]/2.09**2)*EPS
    scale=(1.236*1.85154e-12*side)*EPS
    derivative=(.529*U+1.002*m+4.53*scale)*EPS
    c=dict(angular=U,mean=m,slope=derivative,scale=scale,
           angularSlope=(1.549*U+.0163*m+.0700*scale)*EPS,
           derivativeCost=best,normalizedResidual=best/D,
           combination=winner,meanL2=direct.tolist())
    c['realPhysicalJets']=true_cut_jets(c,side)
    return c


def sample_residual(roots,ordinary,s,rho):
    r=np.asarray(roots,float);sig=np.asarray(s,float);reserve=np.asarray(rho,float)
    if np.min(sig)<=0 or np.min(reserve)<=0:raise ArithmeticError('lost a signed reserve')
    return (GAMMA*np.sqrt(4.79154174e-10/reserve)*r+
            SCALAR*np.minimum(2.533*4094536292*ordinary,r/np.sqrt(sig)))*EPS


def true_cut_jets(c,side):
    # The regular cap and the explicit physical field meet in C2. Thus the
    # unaugmented determinant is zero on the cut itself. F is still charged
    # on every open annular cell adjoining it.
    U,m,g=c['angular'],c['mean'],c['scale'];p,t=c['slope'],c['angularSlope']
    q=(.99801,.63471)[side];ql=(.99798,.63428)[side]
    wl=(.0183156,.0097332)[side];du=2.12
    D=(.000712,.000128)[side];C=q*du;K=(.999001,2.511)[side]
    v=du**2*m+D*U/6.;ht=C*.5*U;hp=C*p
    st=C*(t+.5*U);tt=C*(1.5*U+p)
    de=.0000012;ea=.003039;bb=.0030945
    j0=1/(ql*2.09*(1-de)**3)
    jx=(bb**2+K/ql**2)/((1-ea)*(1-de)**2)
    jm=bb/(1-de)**2
    # JX/M0, JM/M0 and J/M0 retain the complete original polar geometry.
    # The R497 frozen datum has real L2 <=2*w_b^2*J_b, w_b/w<1.00001,
    # J_b<2 on each outer cut. Only its finite angular projection is used.
    frozen=np.sqrt(709.)*4.0001*du**2/ql*1.826561e-12
    first=C*D*(1.7571*p+.00296745*U/4.)
    fixed=2*g*(jx+1.003042+2*K*j0*(du**2*.502+D*.00296745/6.))
    ss=(2*jm*st+jx*tt+2*K*j0*(first+v)+fixed+frozen)/(1-.003041408)
    return (EPS*np.array([v,D*p/wl,D*U/(2*wl),ss,st,tt,hp,ht])).tolist()


def endpoint(root,out):
    from material_terminal_complete_angular_sweep import combine_port
    from material_terminal_complete_element_observations import SAMPLES
    from material_terminal_centered_scalar import w,nn
    cuts=json.loads(one(root,'trial-endpoint-prices.json').read_text())
    ord_m=np.sqrt(np.max(np.array([[nn**(2*d)*np.cosh(2*nn*b)
                  for d in range(3)] for b in STRIPS])/np.sqrt(1+nn**2),axis=2))*1.00001
    summary=[]
    nodes=np.load(one(root,'calibrated-normal-nodal-majorants.npz'),allow_pickle=False)['nodes']
    for side,(i,x) in enumerate(((0,0),(4118,1))):
        a=list(SAMPLES).index(x)
        keys=('P0','P1','Y0','Y1','fourier','ferr','rowRadius','errors','field','negative')
        def endpoint_graph(s):
            with np.load(one(root,f'graph-{s}-{i}.npz'),allow_pickle=False) as f:
                if not np.array_equal(f['nodes'],nodes[i:i+2]):raise ValueError('wrong physical cut')
                return {**{k:f[k+str(a)] for k in keys},'gram':f['gram']}
        L=endpoint_graph(-1);H=endpoint_graph(1)
        qa,qb=(combine_port(L,H,s)[1] for s in (-1,1))
        mr=np.sqrt(qa+qb)*EPS
        margin=.49*(min(1.3e-9-3e-10-float(L['field']),
                        1.003e-7-9e-8-float(H['field']))-3e-11)
        rho=4.79154174e-10;sig=margin-.49*rho-2.253431e-10-4e-15
        if sig<=0:
            rho=2.43e-10;sig=margin-.49*rho-2.253431e-10-4e-15
        direct=sample_residual(mr,ord_m,sig*(1-1e-10),rho)
        summary.append(cap_prices(direct,cuts[side],side))
        summary[-1].update(sigma=sig*(1-1e-10),rho=rho,gram=mr.tolist())
    (out/'natural-cut-radii.json').write_text(json.dumps(summary)+'\n')
    print('TWO_PROJECTED_NATURAL_CAP_RADII',json.dumps(summary),flush=True)



def reprice(root,out):
    import gzip
    from material_terminal_all_radial_recovery import unconditioned_traces,evaluate
    from material_terminal_complete_angular_sweep import radial_weights
    from material_terminal_centered_scalar import nn,w
    data=json.loads(gzip.decompress(one(root,'full-material-coefficient-budgets.json.gz').read_bytes()))
    nodes=np.array(data['nodes']);items=data['rows']
    trial=np.load(one(root,'actual-seven-shape-trial.npz'),allow_pickle=False)
    if not np.array_equal(trial['nodes'],nodes):raise ValueError('different physical trace input')
    ts=trial['sup'];tm=trial['l2']
    if ts.shape!=(4119,7,4,3) or tm.shape!=ts.shape:raise ValueError('incomplete normal trial')
    qc=json.loads(one(root,'trial-endpoint-prices.json').read_text())
    alpha=np.asarray([0.,.0009,.00225,.005])
    height=np.array([[(nn**k*np.cosh(nn*b))**2/w for k in range(3)] for b in alpha])
    mean=np.array([[nn**(2*k)*np.cosh(2*nn*b) for k in range(3)] for b in alpha])
    ord_sup=np.sqrt(np.sum(height/np.sqrt(1+nn**2),axis=2))*1.00001
    ord_m=np.sqrt(np.max(mean/np.sqrt(1+nn**2),axis=2))*1.00001
    coeff,radius=radial_weights()
    sup,sm,edges=unconditioned_traces(nodes)
    old=np.load(one(root,'continuous-prices.npy'),allow_pickle=False)
    old_l2=np.load(one(root,'continuous-angular-l2.npy'),allow_pickle=False)
    old_e=np.load(one(root,'certified-node-prices.npy'),allow_pickle=False)
    if not np.array_equal(np.load(one(root,'material-nodes.npy')),nodes):raise ValueError('incorrect observation time mesh')
    sup=np.minimum(sup,old);sm=np.minimum(sm,old_l2);edges=np.minimum(edges,old_e)
    seen=set();caps={}
    for file in (root/'parts').rglob('continuous-angular-observations.json'):
        for q in json.loads(file.read_text()):
            i=q['element']
            if i in seen:raise ValueError('duplicated physical cell')
            seen.add(i)
            a,b=nodes[i:i+2]
            if q['nodes']!=[a,b]:raise ValueError('wrong observation faces')
            s=np.asarray(q['shift'])[:,None,None];rho=np.asarray(q['reserve'])[:,None,None]
            if np.min(s)<=0:raise ValueError('lost source reserve')
            for l2,(axis,ord_n,trial_n,cost) in enumerate((('trace',ord_sup,ts,height),('meanTrace',ord_m,tm,mean))):
                roots=np.asarray(q[axis])
                residual=sample_residual(roots,ord_n,s,rho)
                sample=(trial_n[i]+residual)*(1+2e-8)
                comp=(coeff@sample.reshape(7,12)).reshape(256,4,3)*(1+2e-8)
                weight=cost.max(axis=2) if l2 else cost.sum(axis=2)
                z=np.sqrt((b-a)*radius[:,None,None]*weight[None,:,:])*1.00001
                polar=(3.91701e-17 if i in (0,4118) else 0.)
                comp+=z*(polar+np.sqrt(306/.0998)*(2.27989e-13+2.241009e-20/np.sqrt(9.4384e-12)))*(1+2e-8)
                if l2:
                    sm[i]=np.minimum(sm[i],comp.max(axis=0)*(1+2e-8))
                    if i in (0,4118):
                        side=int(i>0);endpoint=-1 if side else 0
                        direct=residual[endpoint]
                        caps[side]=cap_prices(direct,qc[side],side)
                else:
                    sup[i]=np.minimum(sup[i],comp.max(axis=0)*(1+2e-8))
                    edges[i:i+2]=np.minimum(edges[i:i+2],sample[[0,-1]])
    if seen!=set(range(4119))-{2032} or set(caps)!={0,1}:raise ValueError('incomplete pair of full envelopes')
    evaluate(nodes,items,sup,np.minimum(sup,sm),edges,out,cap_data=caps)
    np.savez_compressed(out/'calibrated-angular-prices.npz',sup=sup,l2=np.minimum(sup,sm),nodes=nodes,edges=edges)
    (out/'natural-cut-radii.json').write_text(json.dumps(caps)+'\n')
    print('ORIGINAL_TWO_CAP_NATURAL_RADII',json.dumps(caps),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['endpoint','complete'])
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    (endpoint if a.mode=='endpoint' else reprice)(a.root,a.out)
