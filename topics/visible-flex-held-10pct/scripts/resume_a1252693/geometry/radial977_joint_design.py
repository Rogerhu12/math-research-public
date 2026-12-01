"""Select a joint 13-metric/32-height proposal from the actual 977-knot response and all sampled shape matrices."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

from affine_macro_model import BASE
from run_angular_refinement import read,write,digest
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'twofold'))
from e459_macro_coupling import collar

PACK='25c2cb78d56c0e8c69fdab06c1ac82ae7fabc7905144eaf5fd3310128da76636'
ALL='d57af735b546e526bced59f1d1485f605bc2599228e7c20257ba22bd961fc550'
FIELD='bce4e536628f2ff41c58597ec440ff1f3730e57ab071a7ae18ff3cb602604f1a'
REF='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
CUT='f235087748ca70d54c1d297664b9ba5b581af57446a13c3d283291de134866c9'
OUTER='123df0c1d4b36a09d8bdd5cd91dccbe3df02729e07dc44d78b31eb816c1be56f'
SH='a17cef96631f95b67a8820847f0e5a667522838d0f5f339a5832d459184da20c'
PHYS='d63dbc011d4b601009eb6177a62ab2cd3ae2d09068bac721212abed61eebf38f'
SHJ='de3c6437d87e1dc6abd8ee40df53905c3a90a196f70a80ee2816314c80e4b5bd'


def magnitudes(v,L,m):
    def one(c,dc):
        at=dc+L@c
        return dict(mean=float(dc),maximum_nonconstant_coefficient=float(np.max(abs(c))),
                    sampled_all_angle_max=float(np.max(abs(at))),continuous_upper=float(np.max(abs(at))+(np.pi/(2*(len(L)-1)))**2/8*(4*np.arange(1,m+1)**2@abs(c))))
    return dict(slope=one(v[:m],v[2*m]),second=one(v[m:2*m],v[2*m+1]))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--columns',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);packet=a.columns/'macro-columns.npz'
    assert digest(packet)==PACK and digest(a.columns/'all-sampled-shape.npz')==ALL
    rep=read(a.columns/'receipt.json');assert rep['true_cut']==CUT and rep['actual_outer']==OUTER and rep['shoulder_jacobian']==SHJ
    z=np.load(packet);gall=np.load(a.columns/'all-sampled-shape.npz')
    dc=z['coefficient_origin'];H=z['physical_H'];n=len(H);nw=len(dc);q=n+nw
    assert n==32 and nw==13 and z['field'].item()==FIELD and z['metric'].item()==METRIC
    assert z['native_root'].item()==rep['native_root'] and gAll_bound(gall)
    b=z['actual_shoulder_values']-z['value'];M=np.c_[-z['columns'],z['actual_shoulder_jacobian']-z['Jphysical']]
    assert np.max(abs(b[-n:]))<1e-13 and np.max(abs(M[-n:]))<1e-7
    f=2*np.arange(1,n+1);theta=np.linspace(0,np.pi/2,513);L=np.cos(theta[:,None]*f)
    pn=np.linalg.lstsq(M[:n,nw:],-b[:n],rcond=1e-13)[0]
    hscale=np.maximum.reduce((abs(pn),.35*abs(H),max(abs(H[0]),1e-8)*2e-7/(f/2)**2))
    windows=json.loads(z['windows'].item())
    ascale=np.array([.22 if k=='relative' else .015 for k,_,_ in windows]);scale=np.r_[ascale,hscale]
    full=gall['base_S_K_X_Y_Z_D'];shape=gall['dshape_X_Y_Z'];DSl=gall['dS']
    assert full.shape==(1953,67,6) and shape.shape==(*full.shape[:2],3,q) and DSl.shape==(*full.shape[:2],q)
    xx,xy,yy=[full[:,:,i] for i in (2,3,4)];Kmax=3.335;Smin=.75*float(full[:,:,0].min());G0=float(rep['actual_G'])
    dG=np.r_[np.zeros(nw),z['support_gap_height_jacobian']];Gmin=G0-.0001
    # x=delta/scale; u>=|x|; t bounds both complete slope/second and the
    # nonconstant coefficient defects. minimax .0 is exact linear prediction.
    size=2*q+1;tcol=size-1;rows=[];bounds=[]
    def add(mat,bb,abscoef=None,tc=None):
        m=np.atleast_2d(mat);k=len(m);row=np.zeros((k,size));row[:,:q]=m*scale
        if abscoef is not None:row[:,q:2*q]=np.atleast_2d(abscoef)*scale
        if tc is not None:row[:,tcol]=tc
        rhs=np.broadcast_to(bb,(k,)).copy();den=np.maximum.reduce((np.max(abs(row),axis=1),abs(rhs),np.full(k,1e-13)))
        rows.append(row/den[:,None]);bounds.append(rhs/den)
    def residual_group(v,J):
        norm=max(np.max(abs(v)),1e-12)
        add(J,-v,tc=-norm);add(-J,v,tc=-norm)
    residual_group(b[:n],M[:n]);residual_group(b[2*n]+L@b[:n],M[2*n]+L@M[:n])
    residual_group(b[n:2*n],M[n:2*n]);residual_group(b[2*n+1]+L@b[n:2*n],M[2*n+1]+L@M[n:2*n])
    add(-dG,G0-Gmin)
    for lo,hi,wb,U in collar(windows):
        A=np.array(U,dtype=float);w=np.array(wb,dtype=float);current=w+A@dc
        assert np.min(current)>0
        add(np.c_[-A,np.zeros((len(A),n))],current-.2*w)
    gs=z['guard_samples'];aS=np.c_[z['guard_dS'],z['guard_dSH']];aK=np.c_[z['guard_dK'],z['guard_dKH']]
    add(-aS,gs[:,2]-Smin)
    valid=np.isfinite(aK).all(axis=1);add(aK[valid],Kmax-gs[valid,3])
    ids=z['nonsmooth_indices'];assert np.array_equal(np.flatnonzero(~valid),ids)
    if len(ids):add(np.zeros((len(ids),q)),Kmax-gs[ids,3],abscoef=z['nonsmooth_Weyl'])
    eye=np.eye(q)/scale;add(eye,0,abscoef=-eye);add(-eye,0,abscoef=-eye)
    optlog=[];worst=None
    def solve(goal,secondary):
        nonlocal worst
        for it in range(30):
            obj=np.zeros(size);obj[-1]=0. if secondary else 1.
            if secondary:obj[q:2*q]=1/q
            lim=[(-1.,1.)]*q+[(0.,1.)]*q+[(0.,goal)]
            ans=linprog(obj,A_ub=np.vstack(rows),b_ub=np.concatenate(bounds),bounds=lim,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
            if not ans.success:return None
            step=scale*ans.x[:q]
            predS=full[:,:,0]+DSl@step
            B=shape@step;X=xx+B[:,:,0];Y=xy+B[:,:,1];Z=yy+B[:,:,2];tr=X+Z;gap=np.hypot(X-Z,2*Y)
            K=(abs(tr)+gap)/2;idxS=np.argwhere(predS<Smin-2e-7);idxK=np.argwhere(K>Kmax+2e-7)
            optlog.append(dict(secondary=secondary,iteration=it,ratio=float(ans.x[-1]),minS=float(predS.min()),maxK=float(K.max()),S_violations=len(idxS),K_violations=len(idxK)))
            if len(idxS)+len(idxK)==0:
                worst=dict(S=float(predS.min()),K=float(K.max()),G=float(G0+dG@step))
                return ans
            if len(idxS):
                ii,jj=idxS[np.argsort(predS[tuple(idxS.T)])[:40]].T
                add(-DSl[ii,jj],full[ii,jj,0]-Smin)
            if len(idxK):
                ii,jj=idxK[np.argsort(-K[tuple(idxK.T)])[:40]].T
                for t,a0 in zip(ii,jj):
                    T=np.array([[X[t,a0],Y[t,a0]],[Y[t,a0],Z[t,a0]]])
                    eigen,vectors=np.linalg.eigh(T);j=np.argmax(abs(eigen));v=vectors[:,j];sgn=np.sign(eigen[j])
                    v2=sgn*np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    add(v2@shape[t,a0],Kmax-v2@np.array([xx[t,a0],xy[t,a0],yy[t,a0]]))
        return None
    first=solve(1.,False);base=dict(field=FIELD,metric=METRIC,true_cut=CUT,true_outer=OUTER,columns=PACK,original_shoulder_raw=SH,
            original_shoulder_physical=PHYS,shoulder_jacobian=SHJ,original=magnitudes(b,L,n),Smin=Smin,Kmax=Kmax,Gmin=Gmin,original_G=G0,guard_radial=1953,guard_quadrant=67)
    if first is None or first.x[-1]>=1-2e-4:
        write(a.out/'design.json',dict(**base,linear_decrease=False,optimization=optlog));return
    ratio=float(first.x[-1]);target=max(.70,ratio+(1-ratio)*.30)
    ans=solve(target,True)
    if ans is None:
        ans=solve(1.,False)
        if ans is None:raise ArithmeticError('Could not recover a verified first-stage solution')
    step=scale*ans.x[:q];delta_c=step[:nw];delta_H=step[nw:];C=dc+delta_c;Hnew=H+delta_H;dactual=np.r_[C-dc,Hnew-H]
    delta=M@dactual;pred=magnitudes(b+delta,L,n)
    masks=collar(windows);positive=min(float(np.min((np.asarray(wb,float)+np.asarray(U,float)@C)/np.asarray(wb,float))) for _,_,wb,U in masks)
    assert positive>=.2-2e-7 and worst['G']>=Gmin-1e-8
    target_obj=dict(base_field_sha256=REF,base_metric=BASE,target_height_hex=[float(v).hex() for v in Hnew],coefficients_hex=[float(v).hex() for v in C],
        current_field=FIELD,current_metric=METRIC,source_shoulder=SH,source_tangent=SHJ,source_tail=OUTER,source_macro_columns=PACK,
        fixed_peak_hex=float.fromhex('0x1.1d3c562975534p-1').hex(),fixed_turn_caps_hex=[float(1.95).hex(),float(1.8).hex()])
    write(a.out/'target.json',target_obj)
    item=dict(**base,linear_decrease=True,minimum_linear_ratio=ratio,selected_linear_ratio=float(ans.x[-1]),predicted=pred,full_sampled_affine_guards=worst,
        signed_macro_delta=delta_c.tolist(),signed_height_delta=delta_H.tolist(),source_coefficients_hex=[float(v).hex() for v in dc],original_H_hex=[float(v).hex() for v in H],
        linear_minimum_macro_slope_ratio=positive,optimization=optlog,target_sha256=digest(a.out/'target.json'),
        scope='Linear design at a true original 977-cut point; even all the sampled shape inequalities are predictions until the nonlinear field is recomputed.')
    write(a.out/'design.json',item)
    print('PREDICTED_JOINT_977',json.dumps({k:item[k] for k in ('minimum_linear_ratio','selected_linear_ratio','predicted','full_sampled_affine_guards','target_sha256')}),flush=True)


def gAll_bound(packet):
    return packet['field'].item()==FIELD and packet['metric'].item()==METRIC


if __name__=='__main__':main()
