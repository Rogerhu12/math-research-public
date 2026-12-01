"""Compute two analytic second-order annular responses and compare with already solved physical fields."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np
from e459_high_feedback import GEO,TAIL,sha,bits,read,write,require,ring_paths

sys.path[:0]=[str(GEO),str(TAIL)]
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl,R,W,assemble,interpolated
from annulus_node_nullspace import correction
from annulus_steer import curv


def high(v):
    return float(np.max(abs(v)))


def quadratic(model,t,du,dv):
    """Homogeneous quadratic part of (F_kinematic,F_Darboux) in one real state increment."""
    m=model.M;T=model.co
    p=du[:,m:]@T;ut=du[:,:m]@model.dt[1:];utt=du[:,:m]@model.dtt[1:]
    b=du[:,m:]@model.dt-ut;vp=dv[:,m:]@T
    _,w,aa=model.background(t);A=aa[:,None];w2=w[:,None]**2;E=1+w2
    det=(p+E*utt)*vp+A*(p*p+p*utt+w2*ut*ut)-E*b*b
    return np.c_[np.zeros((len(t),m)),det@model.project.T]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('base','guard','recovered','native','out'):
        p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    row,seed,geo=ring_paths(a.base);g=read(geo);cut=a.native/'jets/boundary.npz';deep=read(cut.with_name('return.json'))
    require(sha(seed)=='c7df7481f883057121bf8d25b1c221a987a66aee4cd46aba7c715cb1b855a825'
            and sha(cut)==deep['boundary_sha256']=='52e5cac0f2e9e605403382d5faa72716bb5c789f1200ebc7cbc6834835c0b964'
            and deep['verified'] and deep['field']==sha(seed) and max(deep['root_blocks'].values())<1e-9,'Different original true center')
    with np.load(seed) as z,np.load(cut) as bc:
        t=z['x'];H=z['Hphysical'];m=len(H);k=2*m+1;x=np.c_[z['y'].T,z['dy'].T];c=z['coefficients'];U0,P0,J0=(bc[v] for v in ('U','P','J'))
        require(bits(U0)==bits(z['y'][:m,0]) and g==specification(g['log_bernstein'],c) and metric_key(g)==row['metric'],'Changed fixed metric')
    require(m==40 and row['angles']==400,'Expected actual forty-mode physical ring')
    fl.RO=Q('.00001');grid=fl.numerical([(Q(lo),Q(hi),list(map(Q,cc))) for lo,hi,cc in g['log_bernstein']])
    md=Annulus(grid,H.copy(),np.zeros(m),row['angles']);install_background(md,c);md.U0,md.P0,md.J0=U0,P0,J0
    F0,D0=assemble(md,t,x,1.);require(high(F0)<3e-9 and D0>0,'Original baseline failed')
    sources=[];heights=[];truth=[]
    for fdir,expected in [(a.guard,'8d14bf8d5b1ebd0b2ba278a951eed7e04cecb78270c7de57f03098d97527e4af'),
                          (a.recovered,'6d856b60736df7002a4ad97647ed7ee004e54aa9b44596743d885700a617eb74')]:
        rr,ff,gg=ring_paths(fdir)
        require(sha(ff)==expected and sha(gg)==sha(geo) and rr['source_field_sha256']==sha(seed)
                and rr['native_boundary_sha256']==sha(cut) and rr['angles']==row['angles'],'Different genuine target')
        with np.load(ff) as z:
            require(bits(z['x'])==bits(t) and bits(z['coefficients'])==bits(c),'Changed fixed radial grid or macro controls')
            heights.append(z['Hphysical']);truth.append(np.c_[z['y'].T,z['dy'].T])
        sources.append(expected)
    delta=np.column_stack([v-H for v in heights]);diag1={}
    first=correction(md,t,x,1.,outer_directions=delta,diagnostics=diag1)[:,:,1:]
    mid=(t[:-1]+t[1:])/2;h=np.diff(t);N=len(t)
    def both_Q(d):
        y,v=np.split(d,2,axis=1);ym,vm=interpolated(y,v,h,.5)
        return quadratic(md,t,y,v),quadratic(md,mid,ym,vm)
    parts=[both_Q(first[:,:,j]) for j in range(len(sources))]
    stacked=np.stack([np.vstack(pr) for pr in parts],axis=2)
    locations={v:i for i,v in enumerate(np.r_[t,mid])};require(len(locations)==2*N-1,'Nonunique physical collocation location')
    def negative_Q(at,yy,vv):
        return -stacked[[locations[v] for v in at]]
    diag2={};Z=correction(md,t,x,1.,outer_directions=np.zeros_like(delta),interior_directions=negative_Q,diagnostics=diag2)[:,:,1:]
    require(max(diag1['original_blockwise_backward'].values())<1e-11 and max(diag2['original_blockwise_backward'].values())<1e-11,
            'Original tangential equations failed')
    def assembled_Q(pr):
        nodes,middle=pr
        return np.c_[nodes,np.vstack((middle,np.zeros(k)))].ravel()
    def read_state(state,H1,exact):
        md.H=H1.copy();F,D=assemble(md,t,state,1.);K,S=curv(t,state,m,md.background(t),257);difference=state-exact
        A=md.background(t[-1:])[2][0]
        return dict(original_rows=high(F),min_domain=float(D),sampled_minS=float(S.min()),sampled_maxK=float(K.max()),
                    U_error=high(difference[:,:m]),P_error=high(difference[:,m:k]),Uprime_error=high(difference[:,k:k+m]),
                    Pprime_error=high(difference[:,k+m:]),inner_U_error=high(difference[0,:m]),rim_slope_error=high(W*difference[-1,m:k]),
                    rim_second_error=high((W/R)*(difference[-1,k+m:]+A*difference[-1,m:k])))
    results=[]
    for j,(H1,true) in enumerate(zip(heights,truth)):
        d=first[:,:,j];z=Z[:,:,j];e=assembled_Q(parts[j]);md.H=H1.copy();Fp,_=assemble(md,t,x+d,1.)
        md.H=H-(H1-H);Fm,_=assemble(md,t,x-d,1.)
        qerror=high((Fp+Fm)/2-F0-e)
        md.H=H1.copy();F2,_=assemble(md,t,x+d+z,1.)
        third=assembled_Q(both_Q(d+z))-e
        third_error=high(F2-F0-third)
        vals=dict(actual_field=sources[j],absolute_height_change=high(H1-H),polarized_quadratic_roundoff=qerror,
                  quadratic_predictor_identity_roundoff=third_error,degree_two_residual=high(e),predicted_remaining_residual=high(third),
                  zeroth=read_state(x,H1,true),first=read_state(x+d,H1,true),second=read_state(x+d+z,H1,true),actual=read_state(true,H1,true))
        require(qerror<1e-8*max(1.,high(Fp),high(Fm)) and third_error<1e-8*max(1.,high(F2),high(third)),'Exact quadratic identity did not replay')
        results.append(vals)
    arr=a.out/'directional-states.npz';np.savez_compressed(arr,x=t,base=sha(seed),cut=sha(cut),target_fields=np.array(sources),delta_H=delta,
                                                    first_state_increment=first,second_state_increment=Z)
    result=dict(metric=row['metric'],base_field=sha(seed),native_boundary=sha(cut),original_base_rows=high(F0),nodes=N,angles=row['angles'],
                original_first_rows=diag1,original_second_rows=diag2,directional_arrays=sha(arr),targets=results)
    write(a.out/'original-response.json',result);print('ACTUAL_QUADRATIC_RIM',json.dumps(result),flush=True)


if __name__=='__main__':main()
