"""One changed metric on a complete sphere with an exact crossed polar disk and finite turning-angle waist."""
import argparse
import json
from pathlib import Path
import numpy as np
from bbc97128_crossed_polar_cap import CrossCap,CrossProfile
from bbc97128_radius_waist_choices import recipe
from bbc97128_cap_order_three import LayerRaw,quint
from bbc97128_cap_layer_audit import layer_audit,boundary_angles
from bbc97128_regular_matched_body import Model as OldModel,new_raw as prior_raw,full_audit,model_check
from bbc97128_regular_material_seed import whole_start
from bbc97128_matched_waist import MatchedRaw,REF,sha,six
from bbc97128_matched_waist_core import Waist
from bbc97128_weak_cylindrical import CurvedRaw,SLOTS
from bbc97128_sparse_free import optimize

GAIN=.8;END=.45;PREVIOUS='1b5a10db00f383284a1caa4a78f91d37b064e442b007ee718d4fb671f00cb2ca'
class Target(CrossProfile):
    belt_t_end=.205
    def warped(self,t):
        x=t/END;g,g1,g2=quint(x);f=GAIN+(1-GAIN)*g
        return t*f,f+(1-GAIN)*t*g1/END,(1-GAIN)*(2*g1/END+t*g2/END**2)
    def radial(self,t):
        if t>=END:return super().radial(t)
        tau,t1,t2=self.warped(t);r,rl,rll,_=super().radial(tau);a=super().radial(t)[3]
        return r,rl*t1,rll*t1*t1+rl*t2/self.l,a
    def at(self,t):
        if t>=END:return super().at(t)
        r,_,_,a=self.radial(t);return a*a,r

class Model(OldModel):
    def __init__(self,ref,data,k,j):
        super().__init__(ref,data,k,j);self.reference=Target(ref,512);self.endcap=CrossCap(ref.endcap)
        self.waist.K*=GAIN**2
        self.g0=np.linalg.norm(self.waist.trig(self.waist.curve,self.u,1),axis=0)/self.waist.r
    def ring(self,t,opts):
        f,ids=super().ring(t,opts);q=quint(np.clip((t-.23)/.54,0,1))[0]
        f.angle_speed_guide=np.minimum(1.,(1-q)*self.g0+q);return f,ids
    def write(self,z,path):
        super().write(z,path);p=Path(path);d=json.loads(p.read_text())
        d['waist_band_radius']=dict(gain='4/5',end='9/20',longitudinal_speed='original',profile='quintic-smoothstep')
        d['transverse_polar_cap']=self.endcap.second_description()
        p.write_text(json.dumps(d,separators=(',',':'))+'\n')
def current(path,ref):
    r=MatchedRaw(path,ref)
    if r.d.get('waist_band_radius',{}).get('gain')!='4/5' or r.recipe.get('turning_angle_radius') is None:
        raise ValueError('incompatible whole-surface recipe')
    r.endcap=CrossCap(r.endcap);r.waist.K*=GAIN**2
    return LayerRaw(r,Target(ref,1024))
def cross_geometry(raw,ref,per,nu,directed=False):
    ans=full_audit(raw,ref,per,nu,Target);g=ans['world_geometry'];w=Waist(ref,raw.recipe,4096);w.K*=GAIN**2
    u=np.arange(4096)*2*np.pi/4096;ww,A,k=w.world(u);true=[np.vstack((0*u,ww[0])),np.vstack((0*u+w.v,0*u,0*u)),np.vstack((0*u,A[0]))]
    g.update(reference_Gauss=w.K,required_meridional_peak=float(max(abs(w.K/k))),
             independent_initial_jets=[float(np.max(abs(raw.at([0.],u,j,0)[:,0]/raw.l**j-v))) for j,v in enumerate(true)])
    if directed:
        ans['directed_cap']=layer_audit(raw,ref);prof=raw.profile;cap=raw.endcap
        u=np.unique(np.r_[np.linspace(0,np.pi/2,257),np.arccos(cap.eta/cap.rho),np.arcsin(cap.transverse.eta/cap.rho)])
        Y=prof.world_radius(raw.rho,-1.,0.,u,raw.p)
        g['actual_crossed_cap_seam_six']=[float(np.max(abs(raw.at([1.],u,a,b)[:,0]/raw.l**a-Y[j]))) for j,(a,b) in enumerate(SLOTS)]
        vals=[]
        for d in np.r_[0.,cap.rho*np.array([.001,.01,.1,.25,.55,.8,1.])]:
            R=cap.rho+d;lo=np.arcsin(cap.transverse.eta/R);hi=np.arccos(cap.eta/R);a=np.linspace(min(lo,hi),max(lo,hi),257)
            az=cap.values(R*np.cos(a))[3];ay=cap.transverse.values(-R*np.sin(a))[3];p=np.sin(az)*np.sin(ay)
            vals.append([float(d),float(max(abs(p))),float(hi-lo)])
        g['outside_carrier_dot_and_overlap_angle_by_d']=vals
    return ans
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['seed','solve','audit']);p.add_argument('ref');p.add_argument('src')
    p.add_argument('out',nargs='?');p.add_argument('--previous');p.add_argument('--choice',default='M12',choices=['M9','M12','M9-low-shear'])
    p.add_argument('--k',type=int,default=26);p.add_argument('--j',type=int,default=30);p.add_argument('--steps',type=int,default=75)
    p.add_argument('--per',type=int,default=8);p.add_argument('--nu',type=int,default=208);d=p.parse_args()
    if sha(d.ref)!=REF:raise ValueError('wrong original fixed reference')
    ref=CurvedRaw(d.ref)
    if d.mode=='audit':print(json.dumps(cross_geometry(current(d.src,ref),ref,d.per,d.nu,True)),flush=True);return
    if d.mode=='seed':
        if not d.previous or sha(d.previous)!=PREVIOUS:raise ValueError('expected the unmodified previous complete checkpoint')
        model=Model(ref,recipe(ref,REF,d.choice,GAIN**2),d.k,d.j);body=prior_raw(d.previous,ref)
        z,ck=whole_start(model,ref,body);model.write(z,d.src);r=current(d.src,ref)
        base_waist=[list(map(float,[a[0] for a in ref.rats[c]])) for c in (1,2)]
        print(json.dumps(dict(belt=ck,original_finite_waist_yz=base_waist,model_world_six=model_check(model,z,r),result=cross_geometry(r,ref,d.per,d.nu,True))),flush=True);return
    if not d.out:raise ValueError('missing output')
    r=current(d.src,ref);model=Model(ref,r.recipe,d.k,d.j);z=model.start(r.raw);model.write(z,d.out);src=current(d.out,ref)
    p0=six(src,r)
    if max(p0['whole'])>1e-7:raise ArithmeticError('restart changed the frozen world')
    print(json.dumps(dict(restart_six=p0['whole'],model_world_six=model_check(model,z,src))),flush=True)
    out=Path(d.out);keep=out.with_name(out.stem+'-best.json');best=np.inf;old=model.write
    def save(x,path):
        nonlocal best
        old(x,path);r=current(path,ref);ans=cross_geometry(r,ref,6,192);g=ans['world_geometry']
        score=ans['cubic_fixed_spectral']+.012*max(0,g['kappa_times_sample_D']-10)+max(0,.25-ans['minimum_area_over_target'])
        if score<best:best=score;keep.write_bytes(Path(path).read_bytes())
        print(json.dumps(dict(score=float(score),spectrum=ans['cubic_fixed_spectral'],kappaD=g['kappa_times_sample_D'],
                              material_ratio=g['waist_ratio_sample'],raw_area_ratio=ans['minimum_area_over_target'])),flush=True)
    save(z,out);model.write=save;optimize(model,z,d.steps,out)
    for q in [out,keep]:print(json.dumps(dict(checkpoint=q.name,result=cross_geometry(current(q,ref),ref,d.per,d.nu))),flush=True)
if __name__=='__main__':main()
