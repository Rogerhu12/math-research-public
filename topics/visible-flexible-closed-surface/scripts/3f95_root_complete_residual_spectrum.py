"""Finite angular diagnostics of literal complete Cartesian material fields.

Every ordinate comes from the same saved physical field and the same fixed
target metric.  Parseval identities concern these finite uniform arrays only:
neither an FFT tail nor a finer sample is a continuous-domain certificate.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

JET = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
CUTS = (0,6,13,17,21,27,35,49,65,83,111,165,255,511)


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def emit(stage, **kw):
    print(json.dumps(dict(stage=stage, **kw), ensure_ascii=False), flush=True)


def normalized_residual(space, coefficients, chart, x, u, phase, angular):
    y = np.asarray(space.parent.six(chart, x, u, phase)).copy()
    if np.any(coefficients):
        radial = space.factors(chart, x)
        temporal = space.time(np.array([phase]))[0]
        for k,(a,b) in enumerate(JET):
            y[k] += np.einsum('t,xr,ua,trad->xud', temporal, radial[a],
                              angular[b], coefficients, optimize=True)
    metric,_,_ = space.reference.geometry(chart, x, u)
    E,F,G = metric[...,0,0],metric[...,0,1],metric[...,1,1]
    ll = 1/np.sqrt(E)
    mm = 1/np.sqrt(G-F*F/E)
    bb = -mm*F/E
    v = ll[...,None]*y[1]
    w = bb[...,None]*y[1]+mm[...,None]*y[2]
    e = (np.sum(v*v,axis=-1)-1)/2
    f = np.sum(v*w,axis=-1)/np.sqrt(2.)
    d = (np.sum(w*w,axis=-1)-1)/2
    residual = np.stack((e,f,d),axis=-1)
    peak = abs(e+d)+np.hypot(e-d,np.sqrt(2.)*f)
    if not np.isfinite(residual).all():
        raise ArithmeticError('nonfinite actual complete Gram residual')
    return residual,peak


def spectrum(R, space, coefficients, radial, angles, phases, offset):
    if angles < 2*space.modes+3 or angles < 64 or phases < 3:
        raise ValueError('insufficient independent angular/time samples')
    u = 2*np.pi*(np.arange(angles)+offset)/angles
    hs = np.unique(np.r_[0.,R.END,R.END*(np.arange(phases-1)+offset)/(phases-1)])
    angular = [R.B.angular(u,space.modes,d) for d in range(3)]
    multiplicity = np.full(angles//2+1,2.)
    multiplicity[0] = 1.
    if angles % 2 == 0:
        multiplicity[-1] = 1.
    total = np.zeros_like(multiplicity)
    count = 0
    maximum = (-1.,None)
    parseval = 0.
    chart_rows = []
    for chart in range(6):
        x = R.B.radial_points(space.m,chart,radial,offset)
        energy = np.zeros_like(total)
        profiles = 0
        local_peak = (-1.,None)
        for phase in hs:
            for start in range(0,len(x),8):
                xx = x[start:start+8]
                residual,peak = normalized_residual(space,coefficients,chart,xx,u,float(phase),angular)
                fft = np.fft.rfft(residual,axis=1)/angles
                frequency = np.sum(abs(fft)**2,axis=(0,2))*multiplicity
                direct = float(np.sum(residual*residual)/angles)
                actual = float(frequency.sum())
                parseval = max(parseval,abs(direct-actual)/max(direct,1e-300))
                if parseval > 3e-12:
                    raise ArithmeticError(('actual physical Parseval identity',parseval))
                energy += frequency
                profiles += len(xx)
                index = np.unravel_index(int(np.argmax(peak)),peak.shape)
                value = float(peak[index])
                where = [chart,float(xx[index[0]]),float(u[index[1]]),float(phase)]
                if value > local_peak[0]:
                    local_peak = value,where
        count += profiles
        total += energy
        if local_peak[0] > maximum[0]:
            maximum = local_peak
        row = dict(chart=chart,profiles=profiles,actual_points=profiles*angles,
                   gram_peak=local_peak[0],at=local_peak[1],
                   residual_rms=float(np.sqrt(energy.sum()/profiles)),
                   high_frequency_energy_fraction={
                       str(k):float(energy[k+1:].sum()/max(energy.sum(),1e-300))
                       for k in CUTS if k < len(energy)-1})
        chart_rows.append(row)
        emit('actual-complete-residual-spectrum-chart',**row)
    energy = float(total.sum())
    top = np.argsort(total)[::-1][:20]
    cumulative = np.cumsum(total)/max(energy,1e-300)
    return dict(angles=angles,radial_parameter=radial,phases=len(hs),offset=offset,
        profiles=count,actual_points=count*angles,gram_peak=maximum[0],at=maximum[1],
        residual_rms=float(np.sqrt(energy/count)),
        parseval_relative_error=parseval,
        ordinary_fourier_frequency=True,
        high_frequency_energy_fraction={
            str(k):float(total[k+1:].sum()/max(energy,1e-300))
            for k in CUTS if k < len(total)-1},
        energy_quantile_frequency={str(q):int(np.searchsorted(cumulative,q))
                                  for q in (.5,.9,.99,.999)},
        largest_frequency_energies=[
            dict(frequency=int(k),fraction=float(total[k]/max(energy,1e-300)),
                 rms=float(np.sqrt(total[k]/count))) for k in top],
        charts=chart_rows,finite_uniform_sample_only=True,whole_continuous_proof=False)


def main():
    parser = argparse.ArgumentParser()
    for name in ('reference','parent'):
        parser.add_argument('--'+name,required=True,type=Path)
    parser.add_argument('--overlay',type=Path)
    parser.add_argument('--family-factory',type=Path)
    parser.add_argument('--family-inputs',nargs='+',type=Path)
    parser.add_argument('--fields',nargs='+',type=Path)
    parser.add_argument('--radial',type=int,default=48)
    parser.add_argument('--angles',type=int,nargs='+',default=[1024,2048])
    parser.add_argument('--phases',type=int,default=13)
    parser.add_argument('--out',type=Path)
    args = parser.parse_args()
    R = module('3f95_root_rolled_complete_spacetime')
    if args.family_factory is not None:
        if args.overlay is not None or not args.family_inputs:
            raise ValueError('choose one physical family and supply all its true inputs')
        G = module('3f95_root_registered_family_spacetime')
        physical = G.load(args.family_factory).load_family(*args.family_inputs)
        G.install(R,args.reference,args.parent,args.family_factory,args.family_inputs,physical)
    else:
        if args.overlay is None or args.family_inputs:
            raise ValueError('the compatible family requires its actual overlay')
        D = module('3f95_root_compatible_rich_spacetime')
        physical,_ = D.install(R,args.reference,args.parent,args.overlay)
    reports = []
    for path in args.fields or [None]:
        if path is None:
            shape = 24,13,3
        else:
            with np.load(path,allow_pickle=False) as saved:
                shape = tuple(int(saved[k]) for k in ('spans','modes','time_degree'))
        space = R.Space(args.reference,args.parent,*shape)
        c = np.zeros(space.shape) if path is None else R.load_field(path,space,observe=True)
        identity = dict(space.identity(),correction=R.sha(c),
                        field_archive=None if path is None else digest(path),
                        field_shape=list(c.shape),observer_source=digest(__file__))
        emit('actual-complete-spectrum-physical-identity',**identity)
        for index,angles in enumerate(args.angles):
            result = spectrum(R,space,c,args.radial,angles,args.phases,
                              0. if index == 0 else .317)
            report = dict(identity=identity,observation=result)
            emit('actual-complete-residual-spectrum',**report)
            reports.append(report)
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(json.dumps(reports,indent=2,ensure_ascii=False)+'\n')


if __name__ == '__main__':
    main()
