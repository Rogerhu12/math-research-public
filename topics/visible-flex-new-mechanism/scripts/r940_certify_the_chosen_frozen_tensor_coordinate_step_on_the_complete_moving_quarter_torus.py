"""Certify all material and time slabs of the selected genuine coordinate-profile world at its own initial diameter."""
from fractions import Fraction
from pathlib import Path
import json, subprocess
import numpy as np
from flint import arb,ctx

import three_positive_physical_coordinate_profiles as axes
import reopen_the_true_two_world_quarter_and_certify_its_five_periods_and_tube as init
import directed_coordinate_profile_focal_and_chord_kernel as kernel
from selected_actual_axis_profiles_for_whole_torus_geometry import ID, ZIP, CHOICE, COEFFICIENTS

OUT='complete_signed_curvature_and_remote_geometry_of_the_changed_three_coordinate_torus.json'


def outward(x,positive):
    y=np.nextafter(float(x.upper() if positive else x.lower()),np.inf if positive else -np.inf)
    if not (arb(float(y))>x if positive else arb(float(y))<x):raise ArithmeticError('outward decimal')
    return float(y)


def exact_value(world,times,C,t):
    index=min(len(times)-2,max(0,np.searchsorted(times,t,side='right')-1))
    ratio=(Fraction(float(t))-Fraction(float(times[index])))/(Fraction(float(times[index+1]))-Fraction(float(times[index])))
    return ((1-ratio)*C[index].astype(object)+ratio*C[index+1].astype(object))/world


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((p/name).read_text())
    bind=read('bound_complete_physical_parent.json');s=read(axes.OUT);parent=read(init.OUT);ep=read(init.REPORT)['endpoint']
    if bind['run']!=ID or bind['sha256']!=ZIP or not s['finished'] or not parent['finished'] or s['world']!=parent['world']:
        raise ArithmeticError('different coordinate-profile parent')
    model,view=init.portable.load(p/init.PAR);K=model.K;ts=model.ts
    if init.prior.step.fit.digest(K)!=s['world'] or s['world']!=init.CHANGED:raise ArithmeticError('original raw torus')
    which=s[CHOICE];row=s['rows'][which]
    with np.load(p/COEFFICIENTS) as z:
        times=z['knots'].copy();C=z['coefficients'].copy();den=int(z['denominator'])
        if (den!=axes.DEN or float(z['width'])!=.25 or not np.array_equal(z['centers'],axes.CENTERS)
            or str(z['source'])!=s['world'] or str(z['comparison'])!=view['reference_sha']
            or not np.array_equal(z['registered_sides'],row['sides'])):raise ArithmeticError('selected exact coefficients')
    if times[0]!=ts[0] or times[-1]!=ts[-1] or C.shape!=(len(times),3,17) or np.max(abs(C))>=den:
        raise ArithmeticError('positive coordinate slopes')
    expansion=(1+arb(max(0,int(C[0].max())))/den).sqrt()
    raw=arb(ep['raw_diameter']);rawhi=raw*expansion;dd=2**38;dn=int(np.ceil(float(rawhi.upper())*dd))+1
    if not arb(dn)/dd>rawhi:raise ArithmeticError('raw diameter upper bound')
    tr=ep['diameter_tree'];rawlo=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    if not 0<rawlo<=raw:raise ArithmeticError('raw diameter lower bound')
    if not row['macro']['valid']:raise ArithmeticError('missing endpoint proof')
    result=dict(world=s['world'],which=which,choice=CHOICE,controls=init.prior.step.fit.digest(C),marks=row['macro'],
                metric=row['sides'],periods=row['periods'],groups=[],finished=False)
    save=lambda:axes.fit.report(o,OUT,result)
    Path('coordinate-profiles.cpp').write_text(kernel.source());save()
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','coordinate-profiles.cpp','-o','coordinate-profiles'],check=True)
    def ar(x):return arb(x.numerator)/x.denominator
    for group in parent['groups']:
        a,b=group['first'],group['stop'];prefix='all-knot-%03d-%03d-'%(a,b)
        with np.load(p/(prefix+'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')) as z:
            low,high,bs,wm=z['lower'],z['upper'],z['b_boxes'],z['wmin']
            if len(low)!=b-a:raise ArithmeticError('slab input lengths')
            lines=[]
            for l in range(b-a):
                j=a+l
                cuts=[ts[j],*times[(times>ts[j])&(times<ts[j+1])],ts[j+1]]
                exact=[exact_value(den,times,C,t) for t in cuts]
                lo=np.min(exact,axis=0);hi=np.max(exact,axis=0)
                lip=(1+ar(max(Fraction(0),max(hi.flat)))).sqrt()
                line=[str(l),str(int(low[l])),*map(str,bs[l]),format(float(wm[l]),'.17g')]
                for x,y in zip(lo.flat,hi.flat):line.extend((format(outward(ar(x),False),'.17g'),format(outward(ar(y),True),'.17g')))
                path=rawlo*2**32/(10*int(high[l]));line.extend((format(outward(path,False),'.17g'),format(outward(lip,True),'.17g')))
                lines.append(' '.join(line))
        Path('chosen-full-step-slabs.txt').write_text('\n'.join(lines)+'\n')
        world=o/'world-time-spline-sites.bin';(K[a:b+1].astype('<f8')/axes.reg.DEN).tofile(world)
        try:subprocess.run(['./coordinate-profiles',str(dn),str(dd)],check=True)
        finally:world.unlink(missing_ok=True)
        counts=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
        if not np.array_equal(counts[:,0],np.arange(b-a)):raise ArithmeticError('incomplete geometry cover')
        for f in ('continuous-new-full-step-slab-counts.txt','remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt'):
            (o/f).replace(o/(prefix+f))
        row=dict(first=a,stop=b,counts=counts.sum(axis=0).tolist(),focal=int(counts[:,5].sum()),remote=int(counts[:,-1].sum()))
        result['groups'].append(row);save();print('true coordinate-profile geometry group',row,flush=True)
    covered=[k for row in result['groups'] for k in range(row['first'],row['stop'])]
    result.update(finished=True,all_332_proved=covered==list(range(332)) and not any(x['focal'] or x['remote'] for x in result['groups']))
    save();print('complete changed coordinate-profile torus geometry',result,flush=True)


if __name__=='__main__':main()
