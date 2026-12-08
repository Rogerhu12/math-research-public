"""Evaluate one common tensor on every registered fiber; recover true physical harmonic coordinates from the changed torus."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.special import logsumexp

import anchored
import center
import mass
import periods
from sections import signed_witness

TAU=2*np.pi


def common(metric):
    data=metric[...,[0,1,1,2]].reshape(metric.shape[:-1]+(2,2))
    data=np.moveaxis(data.reshape(len(data),-1,2,2),0,1)
    lowers=[];uppers=[];relative=[];fitted=[];worst=[]
    for start in range(0,len(data),96):
        g=data[start:start+96];h,info=center.solve(g)
        # For the chosen shape h, balance the two ordinary relative eigenvalue errors directly.
        L=np.linalg.cholesky(h);V=np.linalg.inv(L)
        e=np.linalg.eigvalsh(V[:,None]@g@V[:,None].swapaxes(-1,-2))
        lo=e.min((1,2));hi=e.max((1,2));scale=(lo+hi)/2
        fit=h*scale[:,None,None];rel=(hi-lo)/(hi+lo)
        lowers.extend(info['unrestricted_log_lower']);uppers.extend(info['log_upper'])
        relative.extend(rel);fitted.extend(fit);worst.append(float(np.max(abs(e/scale[:,None,None]-1))))
    lower=max(lowers)
    return dict(phase_count=len(metric),point_count=len(data),unrestricted_lower_log=float(lower),
                unrestricted_lower_relative=float(np.tanh(lower)),chosen_upper_log=float(max(uppers)),
                chosen_relative_max=float(max(worst)),maximum_fiber=int(np.argmax(relative)),
                lower_fiber=int(np.argmax(lowers))),np.array(fitted).reshape(*metric.shape[1:-1],2,2)


class Inverse:
    def __init__(self,station):
        p=station.chart;a=anchored.HarmonicChart.__new__(anchored.HarmonicChart);a.P=p;a.n,a.m=p.shape
        x=np.stack(np.meshgrid(np.arange(a.n)/a.n+1/8,np.arange(a.m)/a.m,indexing='ij'),-1)
        a.potential=p.U-x;a.anchor=a.potential[0,0];self.chart=a;self.sec=station.at.s

    def real(self,y):
        x,res=self.chart.invert(y)
        _,jac,_,_=self.chart.values(x);inv=np.linalg.inv(jac)
        X,Tu,Tv,N,_=self.sec.raw(*(TAU*x).T)
        T=TAU*np.stack([Tu,Tv],-2);G=inv.swapaxes(-1,-2)@(T@T.swapaxes(-1,-2))@inv
        return X,mass.pack(G),res,np.linalg.det(jac).min()


def choose_shift(stations,material,D):
    x,g,_,_=stations[0].real(material)
    best=None
    for sx in (-.075,-.04,0.,.04,.075):
        for sy in (-.075,-.04,0.,.04,.075):
            s=np.array([sx,sy]);y,h,_,_=stations[-1].real(material+s)
            brackets=[signed_witness(x,y,k)['lower']/D for k in (1,-1)]
            ell=float(mass.alt([g,h]));key=(max(0.,.309-min(brackets)),ell,np.linalg.norm(s))
            if best is None or key<best[0]:best=(key,s,brackets)
    return best[1],best[2]


def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True);report={}
    for fname in ['all-49-isoarea-material-metrics.npz','all-retained-two-period-world-metrics.npz']:
        d=np.load(src/fname);stats,h=common(d['metric']);report[fname]=stats
        np.savez_compressed(out/('common-'+fname),H=h,material_grid=d['material_grid'])
        print('best common metric in the actual retained area-registered material',fname,stats,flush=True)
    audit=json.loads((src/'physical-two-period-corrections-on-the-complete-nonround-torus.json').read_text())
    old=json.loads((src/'released-spatial-axes-and-both-true-periods.json').read_text())
    axis=json.loads((src/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').read_text())
    model=mass.Complete(old,next(x for x in axis['branches'] if x['target']==1.))
    C=np.array(audit['controls']);path=PchipInterpolator(np.linspace(0,1,len(C)),C,axis=0)
    # The unscaled 49-time endpoint already failed its sampled focal guard. Restore
    # a new, explicitly changed physical path using the true initial diameter.
    probe=np.linspace(0,1,49);chosen=None;trials=[]
    for scale in (.80,.65,.50,.35,.20,0.):
        ww=[periods.world(model,t,scale*path(t),True) for t in probe]
        D0=ww[0].geo['D'];r=D0/10
        focal=max(w.k.max() for w in ww)*r
        if focal>.983:trials.append([scale,focal,None]);continue
        terminal=ww[-1].geo['D']
        dense=mass.grid(91,101,.19)
        hd=np.linspace(0.,1.,97);gates=[]
        zero=periods.world(model,0.,scale*path(0.),True);first,_=zero.at.geometry(dense,None);rho=first['D']/10
        for t in hd:
            state=periods.world(model,t,scale*path(t),True);gate,cur=state.at.geometry(dense,rho);gates.append(gate)
        nf=max(v['focal'] for v in gates);ball=min(v['ball'] for v in gates)
        trials.append([scale,nf,ball])
        if nf<.997 and ball>=-1e-7:
            chosen=scale;oo=ww[::2];break
    report['restoration']=dict(trials=trials,chosen=chosen)
    if chosen is None:
        (out/'intrinsic-tensor-center-audit-and-registered-world-marks.json').write_text(json.dumps(report,indent=1))
        print('no new geometrically retained scaled physical path',trials,flush=True);return
    report['restoration'].update(upper_period_ranges=np.ptp([w.period for w in ww],axis=0).tolist(),
                                 D0=rho*10,D1=gates[-1]['D'],focal=nf,ball=ball)
    np.savez_compressed(out/'restored-entire-physical-period-path.npz',controls=chosen*C,
                        control_time=np.linspace(0,1,len(C)),shape=periods.BASE,scales=periods.SCALE)
    ts=probe[::2];inv=[Inverse(o) for o in oo];small=mass.grid(17,19,.37).reshape(-1,2)/TAU
    delta,rough=choose_shift(inv,small,oo[0].geo['D'])
    mat=mass.grid(33,41,.39)/TAU;y=mat.reshape(-1,2);gs=[];ends=[];jac=[];res=[]
    for i,(t,c) in enumerate(zip(ts,inv)):
        pos,g,e,j=c.real(y+t*delta)
        gs.append(g.reshape(*mat.shape[:2],3));res.append(e);jac.append(j)
        if i in (0,len(ts)-1):ends.append(pos)
    stats,h=common(np.array(gs));D=rho*10;brackets=[signed_witness(*ends,k)['lower']/D for k in (1,-1)]
    report['harmonic']=dict(physical_scale=chosen,shift=delta.tolist(),rough_macro=rough,verified_sample_macro=brackets,
                            pair_log=mass.alt(gs),minimum_inverse_jac=min(jac),inverse_residual=max(res),**stats)
    np.savez_compressed(out/'registered-complete-harmonic-tensor-and-common-field.npz',metric=np.array(gs),H=h,
                        material_grid=mat,time=ts,shift=delta)
    (out/'intrinsic-tensor-center-audit-and-registered-world-marks.json').write_text(json.dumps(report,indent=1))
    print('complete geometry restoration',report['restoration'],flush=True)
    print('actual harmonic registration including the same signed motion marks',report['harmonic'],flush=True)


if __name__=='__main__':
    main()
