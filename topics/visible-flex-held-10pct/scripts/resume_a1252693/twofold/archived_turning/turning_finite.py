"""Read the R139 turning identity, complete physical-angle harmonics and Darboux errors at a signed q151 rim."""
import argparse
import json
from pathlib import Path
import numpy as np

from shoulder_dirichlet import R,W,digest,read_tail
from shoulder_rim import read_rim,measure


def maximum(a):
    return float(np.max(abs(a)))


def turning(tangent,second):
    a=tangent[:,:2];b=second[:,:2];n=np.sum(a*a,axis=1)
    if not np.min(n)>0:
        raise ValueError('The sampled horizontal tangent vanishes')
    def cross(x,y):
        return x[:,0]*y[:,1]-x[:,1]*y[:,0]
    near=np.roll(a,-1,axis=0)
    angle=np.arctan2(cross(a,near),np.sum(a*near,axis=1))
    return dict(sampled_min_speed=float(np.sqrt(n.min())),sampled_max_step_angle=maximum(angle),
                sampled_polygon_winding=float(np.sum(angle)/(2*np.pi)),
                sampled_mean_turning=float(np.mean(cross(a,b)/n)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('source','packet','out'):
        p.add_argument('--'+key,type=Path,required=True)
    choice=p.add_mutually_exclusive_group(required=True)
    choice.add_argument('--tail',type=Path)
    choice.add_argument('--ring-final',type=Path,help='Signed finite annular root with an affine native anchor')
    p.add_argument('--angles',default='4096,8192')
    p.add_argument('--allow-linear-end',action='store_true')
    p.add_argument('--tail-rim',type=Path)
    p.add_argument('--tail-cartesian-return',type=Path)
    p.add_argument('--tail-rim-sha256')
    a=p.parse_args()
    if a.tail:
        tail=read_tail(a.tail,allow_linear=a.allow_linear_end)
    else:
        final=json.loads(a.ring_final.read_text())
        folder=a.ring_final.parent
        field=folder/final['field'];geometry=folder/final['geometry']
        history=json.loads((folder/'history.json').read_text())
        if not (final['accepted'] and final==history[-1] and digest(field)==final['field_sha256']
                and digest(geometry)==final['geometry_file_sha256'] and final['fixed_full_geometry']==final['metric']):
            raise ValueError('Incomplete signed annular root')
        with np.load(field) as z:
            m=final['modes'];H=np.array([float.fromhex(h) for h in final['target_height_hex']])
            if not (z['geometry'].item()==final['metric'] and np.array_equal(z['Hphysical'],H)
                    and H.shape==(m,) and z['slope'].shape==z['second'].shape==(m+1,) and float(z['R'])==R and float(z['W'])==W):
                raise ValueError('Annular physical endpoint or geometry differs')
            tail=dict(angles=2*np.arange(1,m+1),physical_H=H,slope=z['slope'],second=z['second'],
                      field=np.array(final['field_sha256']),metric=z['geometry'],verified_deep=False)
    Nlist=[int(n) for n in a.angles.split(',')]
    if not Nlist or any(n<256 or n%2 for n in Nlist):raise ValueError('Each full material-angle grid must be even and >=256')
    optional=[a.tail_rim,a.tail_cartesian_return,a.tail_rim_sha256]
    cap=None;capN=None
    if any(optional):
        if not all(optional) or digest(a.tail_rim)!=a.tail_rim_sha256:raise ValueError('Signed Cartesian rim and its source return required')
        cap=np.load(a.tail_rim);rc=json.loads(a.tail_cartesian_return.read_text());capN=len(cap['theta'])
        if not(rc['field_sha256']==tail['field'].item() and rc['geometry']==tail['metric'].item()
               and rc['angles']==capN and capN in Nlist and np.array_equal(cap['theta'],2*np.pi*np.arange(capN)/capN)):
            raise ValueError('The horizontal development is not on the supplied same material rim')
    rootE=np.hypot(1,W);e=1/rootE
    m=tail['angles'];H=tail['physical_H'];s=tail['slope']
    levels=[]
    for N in Nlist:
        meta,rim=read_rim(a.source.resolve(),a.packet,tail,N)
        if not(meta['raw_sha256']==digest(a.packet/'state.npz') and meta['quintic_sha256']==digest(a.packet/'physical.npz')):
            raise ValueError('Shoulder field identity changed')
        theta=2*np.pi*np.arange(N)/N;co=np.cos(m[:,None]*theta);si=np.sin(m[:,None]*theta)
        av=-(m*H)@si/R;h=-(m*m*H)@co/R;A=1-av*av
        bs=-rim['Xr'][:,2]/rootE;bt=(W+s[0]+s[1:]@co)/rootE
        us=np.sqrt(A-bs*bs);ut=np.sqrt(A-bt*bt)
        floor=np.min(np.minimum(h+e*bs,h+e*bt))
        if not (floor>0 and np.min(us)>0 and np.min(ut)>0):raise ArithmeticError('The sampled positive turning branch is lost')
        ws=(e*(bs+bt)+h*(1+(us*ut+bs*bt)/A))/(us*ut*(us+ut))
        Ls=(e+bs*h/A)/us;Lt=(e+bt*h/A)/ut
        averaged=float(ws.mean());omega=(co@ws)/(N*averaged)
        coeff=np.asarray(meta['physical_slope'])-s;d=(bs-bt)*rootE
        r=d-coeff[0]-coeff[1:]@co
        eta=-rim['Xrt'][:,2]+(m*s[1:])@si+(m*coeff[1:])@si
        turn=float(np.mean(Ls-Lt));weighted=float(omega@coeff[1:])
        balance=coeff[0]+weighted-rootE*turn/averaged+float(np.mean(ws*r))/averaged
        pred=-weighted
        q=measure(tail,rim)
        extra=dict(N=N,material_nonconstant_recorded=coeff[1:].tolist(),stored_mean=float(coeff[0]),
                   actual_sample_mean=float(d.mean()),weighted_low_mode_prediction=pred,weighted_low_gains=omega.tolist(),
                   stable_balance_error=float(balance),turning_mean_difference=turn,sampled_W_mean=averaged,
                   sampled_W_min=float(ws.min()),sampled_monotonicity_floor=float(floor),
                   unrepresented_slope_sup_sample=maximum(r),unrepresented_mixed_derivative_sup_sample=maximum(eta),
                   sampled_mean_compatibility_budget=maximum(r)+rootE*abs(turn)/averaged,
                   all_nonconstant_slope_sup_sample=maximum(d-d.mean()),shoulder_cartesian=turning(rim['Xt'],rim['Xtt']),
                   cap_model_mean_turning=float(Lt.mean()),common_height_shoulder_mean_turning=float(Ls.mean()),
                   whole_rim=q)
        if cap is not None and N==capN:extra['cap_cartesian']=turning(cap['Xt'],cap['Xtt'])
        levels.append(extra)
    rec=dict(shoulder=meta['raw_sha256'],physical=meta['quintic_sha256'],annular_field=tail['field'].item(),
             metric=tail['metric'].item(),outer_dn=digest(a.tail) if a.tail else None, signed_annular_return=digest(a.ring_final) if a.ring_final else None,
             nonlinear_deep=tail['verified_deep'],
             cap_rim=a.tail_rim_sha256,levels=levels,
             scope='Actual full material-angle samples. Continuous angular tails, metric/frame defects and winding are separate proof obligations.')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n')
    print(json.dumps([{k:v for k,v in level.items() if k in ('N','actual_sample_mean','weighted_low_mode_prediction','stable_balance_error',
                     'turning_mean_difference','unrepresented_slope_sup_sample','unrepresented_mixed_derivative_sup_sample','sampled_mean_compatibility_budget')}
                      for level in levels]))

if __name__=='__main__':
    main()
