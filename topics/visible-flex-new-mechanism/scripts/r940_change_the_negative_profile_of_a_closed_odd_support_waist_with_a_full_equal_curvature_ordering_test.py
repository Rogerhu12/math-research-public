"""Develop actual asymmetric circular-seat plane waists and evaluate all equal-curvature branches before fitting the cap."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from r940_design_the_antisymmetric_shape_quotient_on_two_types_of_closed_swept_beta_waist import planecurve
from r940_develop_nonplanar_beta_waists_with_exact_protected_circular_arcs_and_central_gluing import exposure,seven
from r940_change_the_spatial_beta_torsion_with_a_full_shifted_curvature_winding_atlas import winding_atlas
from r940_seek_a_nonconstant_negative_profile_on_the_unchanged_swept_beta_waist_with_the_polar_height_constraint import solve

def levels(z,count=129):
    k=z['k'];m=z['m'];n=len(k);kp=np.fft.ifft(1j*np.fft.fftfreq(n)*n*np.fft.fft(k)).real
    nxt=np.roll(k,-1);worst=0.;total=0.;num=0;pairs=0
    for v in np.linspace(k.min(),k.max(),count+2)[1:-1]:
        ix=np.flatnonzero((k-v)*(nxt-v)<0)
        if len(ix)<2:continue
        u=(v-k[ix])/(nxt[ix]-k[ix]);j=(ix+1)%n
        vel=(1-u)*kp[ix]+u*kp[j];shear=(1-u)*m[ix]+u*m[j]
        o=np.argsort(vel);vd=np.diff(vel[o]);md=np.diff(shear[o])
        mask=vd>.001
        if not mask.any():continue
        neg=np.maximum(0,-md[mask]);num+=int(np.sum(neg>.00002));pairs+=int(mask.sum())
        worst=max(worst,float(neg.max()));total+=float(neg.sum())
    return dict(sign_fail=num,compared=pairs,max_reverse=worst,average_reverse=total/max(1,pairs),
                first_k_harmonic=float(2*abs(np.fft.rfft(k)[1])/n))

def actual(base,scale,law,n):
    seed=dict(base,radial=law,scale=scale);f,meta=planecurve(seed);r,z=solve(n,law,{},initializer=f)
    if z is None:return None,None
    a=winding_atlas(z['k']+1j*z['m'])
    r.update(meta);r['atlas']={k:v for k,v in a.items() if k!='intervals'}
    r.update(weight=scale,seed=seed,exposure=exposure(z,.296),level=levels(z))
    return r,z

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    source=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(source.read_bytes()).hexdigest()==cfg['sha']
    parent=np.load(source);seed=json.loads(str(parent['fixed_seed']))
    prior,pm=planecurve(seed)
    _,meta=planecurve(dict(seed,scale=0))
    T=.012/max(1e-6,.315-pm['waist_radius_min'])
    scales=sorted(set(float(min(v,T*.98)) for v in cfg['scale']))
    rows=[]
    for scale in scales:
        for law in cfg['profiles']:
            r,z=actual(seed,scale,law,cfg['coarse'])
            if r:rows.append(r)
    def score(r):
        a=r['atlas'];p=r['level'];return (20*max(0,r['focal']-.986)+10*max(0,r['actual_rim_focal']-.99)+5*max(0,.015-r['exposure'])
               +8*max(0,r['observed_diameter']-r['material_witness']/.3)+1.5*max(0,.02+r['minimum_y'])
               +4*a['largest_bad_gap']+.15*a['bad_width']+ .05*p['max_reverse'])
    choose=[]
    for key in (score,lambda r:score(r)+.10*r['level']['max_reverse'],lambda r:score(r)+.012/(.002+max(0,-r['minimum_y']))):
        for r in sorted(rows,key=key)[:3]:
            if r not in choose:choose.append(r)
    mid=[]
    for r in choose:
        new,z=actual(seed,r['weight'],r['seed']['radial'],cfg['middle'])
        if new:mid.append(new)
    selected=min(mid,key=score)
    b,z=actual(seed,selected['weight'],selected['seed']['radial'],cfg['fine']);b['pole']=seven(z,b['radius'])
    f=out/'actual-shorter-curvature-profile-and-closed-planar-odd-support-beta-mouth.npz'
    np.savez_compressed(f,**z,fixed_seed=json.dumps(b['seed']),material_witness=b['material_witness'])
    b['member']=hashlib.sha256(f.read_bytes()).hexdigest()
    (out/'all-actual-planar-mouth-and-level-prices.json').write_text(json.dumps(dict(parent=levels(parent),max_scale=T,coarse=rows,middle=mid,final=b)))
    print(json.dumps(dict(parent=levels(parent),max_scale=T,scales=scales,coarse=len(rows),middle=[[r['weight'],r['seed']['radial'],r['focal'],r['atlas']['largest_bad_gap'],r['minimum_y']] for r in mid],final={k:v for k,v in b.items() if k not in ('seed','pole')},poles=len(b['pole']))),flush=True)
if __name__=='__main__':main()
