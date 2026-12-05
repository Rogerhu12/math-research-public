"""Save signed all-time physical bounds and reusable enclosures before testing spatial cells."""
import json,sys
from pathlib import Path
import numpy as np
from flint import ctx,arb
import r939_enclose_every_time_control_and_all_three_meridional_jets_of_the_complete_fourier_spindle_body as atlas


def correction_slopes(rows,c):
    values=[arb(0),arb(0),arb(0)]
    p=atlas.av
    for r,a in zip(rows,c):
        st,ut,t,ws,wu,wt,ls,lu,x,y,z,k=map(atlas.frac,r)
        n=p(x*x+y*y+z*z).sqrt()*p(abs(atlas.frac(a)))
        L=p((ls*ws)**2+(lu*wu)**2).sqrt()
        # The maxima of sqrt(v)*(1-v)^4 and v^(3/2)*(1-v)^3 are at 1/9 and 1/3.
        first=arb(1)/3*(arb(8)/9)**4
        second=(arb(1)/3).sqrt()/3*(arb(2)/3)**3
        values[0]+=n*(L*p(abs(ls))*first+4*L**2*second/p(ws))
        values[1]+=n*(L*p(abs(lu))*first+4*L**2*second/p(wu))
        values[2]+=n*L**2/10*(arb(4)/5)**4*8/p(wt)*(arb(1)/7).sqrt()*(arb(6)/7)**3
    return values


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);ctx.prec=136
    z=np.load('input/movie-0.npz')
    T=atlas.spline_controls(z['times'])
    caps=atlas.caps(z,T,atlas.frac(z['inner']))
    with np.load('repaired/normal-fields.npz') as v:
        dg=correction_slopes(v['rows'],v['coefficients'])
    report=dict(parent=cfg['source_run'],polar_caps=caps,compact_correction_speed_s_u_t=list(map(str,dg)),
                radial_times=0,fields={})
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();print('TRUE_CAPS',json.dumps(caps),flush=True)
    raw=[[],[],[]];t=list(map(atlas.frac,z['times']))
    for ti in range(len(t)):
        index,fields=atlas.radial(z,ti)
        if ti==0:common=index
        elif not np.array_equal(common,index):raise ArithmeticError('radial partition changed')
        for dest,value in zip(raw,fields):dest.append(value)
        report['radial_times']=ti+1;save()
    data={}
    for j in (0,1,2):
        q,e=atlas.temporal(np.stack(raw[j]),T);raw[j].clear()
        data[f'field_{j}']=q;data[f'error_{j}']=e
        b=atlas.derivative_bound(q,e);ang=atlas.derivative_bound(q,e,1)
        report['fields'][str(j)]=dict(shape=list(q.shape),component_numerator_error_max=int(e.max()),
                                       native_norm_upper=str(b),native_angular_derivative_upper=str(ang))
        if j==0:
            speeds=[]
            for i,(a,bb) in enumerate(zip(t,t[1:])):
                speeds.append(atlas.derivative_bound(3*np.diff(q[i],axis=0),6*e,den=bb-a))
            high=arb(0)
            for v in speeds:high=(high+v+abs(high-v))/2
            report['pure_core_time_speed_upper']=str(high+dg[2])
            report['pure_core_angular_speed_upper']=str(ang+dg[1])
        if j==1:report['pure_core_radial_speed_upper']=str(b+dg[0])
        save();print('FOURIER_BERNSTEIN_FIELD',j,json.dumps(report['fields'][str(j)]),flush=True)
    np.savez_compressed(out/'time-radial-fourier-enclosures.npz',**data,radial_indices=common,
                        source_radial=z['s'],source_times=z['times'],orders=z['modes'],
                        coefficient_denominator=atlas.Q,temporal_weight_denominator=atlas.W)
    report['cap_curvature_and_common_metric']='all times, both hard disks'
    save();print('PURE_CORE_SPEEDS',json.dumps([report[k] for k in
        ['pure_core_radial_speed_upper','pure_core_angular_speed_upper','pure_core_time_speed_upper']]),flush=True)


if __name__=='__main__':
    main()
