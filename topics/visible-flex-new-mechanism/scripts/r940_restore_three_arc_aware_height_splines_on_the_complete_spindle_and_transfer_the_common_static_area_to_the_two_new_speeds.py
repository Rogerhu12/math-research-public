"""Recover and test the current continuous spindle using its three active height splines."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import brentq
import r940_recover_the_whole_positive_speed_spindle_with_two_area_constrained_spline_speeds_at_the_corrected_middle_material_times as prior
import r940_recover_the_original_source_jets_of_a_spindle_focal_patch_by_inverting_its_retained_spatial_differentials as pull
from r940_refit_the_inherited_compact_focal_groups_at_their_true_source_on_two_full_material_neighborhoods_of_the_spindle import geometry,height
old=prior.initial.axial


class Movie(prior.Movie):
    def __init__(self,cfg,src,parent=None):
        super().__init__(cfg,src,parent)
        for name in cfg['arc_aware_height_controls']:
            with np.load(Path(src)/name) as field:
                j=list(self.ts).index(float(field['time']))
                self.replaced[j]=prior.StoredSpeed(field['knots'],field['coeff'],field['root_band'])
        if set(self.replaced)!={3,5,8}:raise ValueError("All three registered physical splines must be present")


def preimage(z,law):
    q=z.copy()
    for _ in range(14):
        v,_,d=law(q);res=q+d-z
        if np.max(abs(res))<4.e-15:break
        if np.any(v<=0):raise ArithmeticError("The physical speed changed sign")
        q-=res/v
    v,_,d=law(q)
    if np.max(abs(q+d-z))>1.4e-14:raise ArithmeticError("Physical inverse height residual")
    return q,v


def transferred(record,before,after):
    z=record['height'];mu=record['normal_vertical'];w=record['quadrature_mass'].astype(np.longdouble)
    q,v0=preimage(z,before);v,_,s=after(q);ratio=v/v0
    y=(ratio-1)*(ratio+1)*(1-mu)*(1+mu);a=np.sqrt(1+y)
    delta=record['weighted_difference'].astype(np.longdouble)+w*y/(1+a)
    return dict(height=q+s,normal_vertical=mu/a,quadrature_mass=w*a,reference_mass=record['reference_mass'],weighted_difference=delta)


def amplitude(tab,c):
    z=tab['height'];mu=tab['normal_vertical'];b=old.profile(z,.25,.67)[0]
    v=c*b*(2+c*b)*(1-mu)*(1+mu)
    return float(np.sum(tab['weighted_difference']+tab['quadrature_mass']*v/(1+np.sqrt(1+v)),dtype=np.longdouble))


def main(cfg,src,out):
    tic=time.perf_counter();a=json.loads((Path(__file__).resolve().parents[1]/cfg['full_config']).read_text())
    before=prior.Movie(a,src)
    after=Movie(a,src,before.parent)
    result=[]
    for j in (5,8):
        t=after.ts[j];oldlaw=lambda z:before.law(t,z);newlaw=lambda z:after.law(t,z)
        if not(len(after.coefficients(t))==1 and after.coefficients(t)[0][0]==1.):raise ArithmeticError("The active speed clipped the complete cap")
        hard=before.parent.hard(t);hi=after.hard(t)
        shift=float(after.replaced[j].translation);dh=hi[0][:,2]-hard[0][:,2];cut=192*29
        if np.max(abs(dh[:cut]))>3e-13 or np.max(abs(dh[cut:]-shift))>3e-13:raise ArithmeticError("The polar disk did not move rigidly")
        with np.load(src/cfg['arcs'][str(j)]) as r:
            W,N=pull.inverse_height(r['W'],r['N'],oldlaw)
            yy=height(W,after,t);k,n=geometry(yy,N);peak=float(np.max(abs(k)))
            if abs(peak-cfg['expected_peaks'][str(j)])>9e-9:raise ArithmeticError(("The area spline disagrees with the retained actual arc",j,peak))
            np.savez_compressed(out/f'true-area-updated-material-arc-{j}.npz',coordinate=r['coordinate'],W=yy,K=k,N=n)
        rules=[];tabs=[]
        for label in ('coarse','fine'):
            with np.load(src/f'common-static-weights-{label}-{j}.npz') as r:
                tab=transferred(r,oldlaw,newlaw);tabs.append(tab)
                root=brentq(lambda c:amplitude(tab,c),-.05,.05,xtol=1e-15,rtol=1e-15)
                np.savez_compressed(out/f'common-static-current-{label}-{j}.npz',x=r['x'],u=r['u'],**tab)
            rules.append(dict(label=label,difference=amplitude(tab,0),reference=float(np.sum(tab['reference_mass'],dtype=np.longdouble)),zero=root))
        center=brentq(lambda c:sum(amplitude(T,c) for T in tabs),-.05,.05,xtol=1e-15,rtol=1e-15)
        row=dict(index=j,arc_peak=peak,speed_lower=str(after.replaced[j].floor),hard_cap_translation=shift,rules=rules,
                 balanced_extra_coefficient=center,after_balanced=[amplitude(T,center) for T in tabs])
        result.append(row);print('REGISTERED_COMMON_STATIC_AREA_TRANSFER',json.dumps(row,allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(cases=result,seconds=time.perf_counter()-tic,new_annular_points=0,new_source_speed_solves=0),allow_nan=False))

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
