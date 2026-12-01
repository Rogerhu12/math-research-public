"""Apply R139's whole-angle cut checks to a Dirichlet shoulder and an annular outer response."""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from physical_port import audit, install, install_recorded
from shoulder_dirichlet import read_tail, digest, write, R, W
from short_ruled_disk import physical_angle_values


def read_rim(source, packet, tail, angular):
    meta = json.loads((packet/'summary.json').read_text())
    if len(tail['physical_H']) > 24:
        path=packet.parent/'regular-port-48.json'
        if not path.is_file():
            install(path)
        install_recorded(path,meta['port_file_sha256'])
    if not (meta['solver_success'] and meta['fixed'] and meta['terminal_kind']=='prescribed-physical-Dirichlet-height'
            and meta['annular_metric']==tail['metric'].item() and np.array_equal(meta['imposed_height'],tail['physical_H'])):
        raise ValueError('The fields must use precisely the same annular metric and Dirichlet height')
    _, obj, flow, field = audit.read_field(source,packet)
    L = flow.end
    Y, Ys, Yt, Yss, Yst, Ytt = audit.jets(obj,flow,field,np.array([L]),np.zeros(1),angular,flow.basis(angular))
    r, rs, rss = [float(q[0]) for q in flow.profile(np.array([L]))]
    if abs(r-R)>1e-13 or abs(rs+1/math.hypot(1,W))>1e-13 or abs(rss)>1e-13:
        raise ArithmeticError('The shoulder has the wrong rim radius or meridian jet')
    rim = physical_angle_values(flow,L,dict(X=Y[0], Xt=Yt[0], Xtt=Ytt[0], Xr=Ys[0]/rs,
                                              Xrr=Yss[0]/rs**2, Xrt=Yst[0]/rs))
    return meta, rim


def measure(tail, rim):
    E = 1+W**2
    rootE = math.sqrt(E)
    N = len(rim['X'])
    modes = np.asarray(tail['angles'])
    theta = 2*np.pi*np.arange(N)/N
    cos, sin = np.cos(modes[:,None]*theta), np.sin(modes[:,None]*theta)
    H = tail['physical_H']
    slope, second = tail['slope'], tail['second']
    a, h = -(modes*H)@sin/R, -(modes**2*H)@cos/R
    a_sh, h_sh = -rim['Xt'][:,2]/R, -rim['Xtt'][:,2]/R
    bs, bt = -rim['Xr'][:,2]/rootE, (W+slope[0]+slope[1:]@cos)/rootE
    def turning(a,h,b):
        D = 1-a*a-b*b
        if min(D)<=0:
            raise ArithmeticError('Degenerate projected material ring')
        return (1/rootE+b*h/(1-a*a))/np.sqrt(D), D
    Ls, Ds = turning(a,h,bs)
    Lt, Dt = turning(a,h,bt)
    L0, _ = turning(a_sh,h_sh,bs)
    weights = np.minimum(h+bs/rootE,h+bt/rootE)
    if min(weights)<=0:
        raise ArithmeticError('The sampled seam is characteristic')
    xt, xtt = rim['Xt'][:,:2],rim['Xtt'][:,:2]
    actual = (xt[:,0]*xtt[:,1]-xt[:,1]*xtt[:,0])/np.sum(xt**2,axis=1)
    d = bs-bt
    Ms, Mt = -rim['Xrt'][:,2]-a_sh, -(modes*slope[1:])@sin-a
    Ns, Nt = R*(h_sh+bs/rootE), R*(h+bt/rootE)
    rrs, rrt = -rim['Xrr'][:,2], second[0]+second[1:]@cos
    pred_s, pred_t = Ms**2/Ns, Mt**2/Nt
    result = dict(angular=N, sampled_D_min=float(min(Ds.min(),Dt.min())),
                  sampled_S_min=float(min(weights)*E/W),sampled_turning_derivative_floor=float(min(weights)),
                  sheet_horizontal_turning=float(actual.mean()),sheet_model_turning=float(L0.mean()),
                  tail_model_turning=float(Lt.mean()),common_height_turning_difference=float((Ls-Lt).mean()),
                  angular_height_first_gap=float(max(abs(a_sh-a))),angular_height_second_gap=float(max(abs(h_sh-h))),
                  slope_gap=float(rootE*max(abs(d))),mean_slope_gap=float(rootE*d.mean()),
                  oscillatory_slope_gap=float(rootE*max(abs(d-d.mean()))),
                  sampled_R139_mean_bound=float(rootE*(max(abs(d-d.mean()))+abs((Ls-Lt).mean())/min(weights))),
                  second_gap=float(max(abs(rrs-rrt))),mixed_height_gap=float(max(abs(Ms-Mt))),
                  shoulder_second_darboux_defect=float(max(abs(rrs-pred_s))),
                  tail_second_darboux_defect=float(max(abs(rrt-pred_t))),darboux_prediction_gap=float(max(abs(pred_s-pred_t))))
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source','packet','tail','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--angles',type=int,default=4096)
    p.add_argument('--allow-linear-end',action='store_true')
    a=p.parse_args()
    tail=read_tail(a.tail,allow_linear=a.allow_linear_end)
    meta,rim=read_rim(a.source.resolve(),a.packet,tail,a.angles)
    result=measure(tail,rim)
    result.update(shoulder=meta['raw_sha256'],physical=meta['quintic_sha256'],metric=meta['annular_metric'],
                  tail=digest(a.tail),verified_nonlinear_deep=tail['verified_deep'],
                  scope='R139 floating full-angle trace samples on the stated two fields, prior to Schur matching.')
    write(a.out,result)
    print(json.dumps(result))
