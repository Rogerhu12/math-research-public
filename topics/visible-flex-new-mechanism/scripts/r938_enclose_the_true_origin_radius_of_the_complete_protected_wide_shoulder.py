"""Directed bound on the true origin radius of both protected 6fd6 shoulders.

Use only T_t=R(omega x E2), the true waist, and a linear interval bound for
the specified F_t. No frame integration, Gram history or four-gate repeat.
"""
import argparse,hashlib,json,math,time,traceback
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from flint import arb,ctx
import r938_enclose_the_actual_wide_waist_normal_strip_in_six_material_body_fields as core
mod=core.mod

def metadata(p):
    return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def extract_meta(obj,name):
    if isinstance(obj,dict):
        if obj.get('name')==name and {'sha256','bytes'}<=set(obj):return [dict(name=name,sha256=obj['sha256'],bytes=obj['bytes'])]
        return sum((extract_meta(v,name) for v in obj.values()),[])
    if isinstance(obj,list):return sum((extract_meta(v,name) for v in obj),[])
    return []
def vecup(x):return core.arbI(arb(x))
def ft_abs(c,d,left,right,N,freq,tab):
    # c are the native power coefficients of F in z=(t-t_j)/d.
    # Resolve F_t about the midpoint in a variable y of absolute value <=1.
    k=len(c)-1;center=mod.ap((left+right)/2);half=mod.ap((right-left)/2);step=mod.ap(d)
    co=[]
    for j in range(k):
        co.append([sum((math.comb(i,j)*(i+1)*center**(i-j)*half**j*c[i+1][l] for i in range(j,k)),arb(0))/step
                   for l in range(len(freq))])
    rows=core.angular_series(co,freq,N,tab,maxder=0,ordang=4)
    b=core.I(np.zeros(N))
    for row in rows:b=b+core.I(row[0].absup())
    return core.I(b.h)
def extras(parent,summary):
    name='moment-common-labels-1-physical_shape_moment.npz';p=parent/name;met=metadata(p)
    allm=extract_meta(summary,name)
    if not allm or any(z!=met for z in allm):raise ValueError('Unidentified old physical samples')
    with np.load(p,allow_pickle=False) as f:t=f['t'];u=f['u'];j=f['jets'][:69]
    if j.shape!=(69,6,len(u),3):raise ValueError('Wrong common label layout')
    x,T,U,TT,TU,UU=np.moveaxis(j,1,0);normal=np.cross(U,T)
    normal/=np.linalg.norm(normal,axis=-1)[...,None]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    g=np.empty(T.shape[:-1]+(2,2));b=np.empty_like(g)
    g[...,0,0]=dot(T,T);g[...,1,1]=dot(U,U);g[...,0,1]=g[...,1,0]=dot(T,U)
    b[...,0,0]=dot(TT,normal);b[...,1,1]=dot(UU,normal);b[...,0,1]=b[...,1,0]=dot(TU,normal)
    l=np.linalg.inv(np.linalg.cholesky(g));k=np.max(abs(np.linalg.eigvalsh(l@b@np.swapaxes(l,-1,-2))),axis=-1)
    it,iu=np.unravel_index(k.argmax(),k.shape);km=float(k[it,iu])
    return dict(source=met,ring=int(it),t=float(t[it]),u=float(u[iu]),maximum_sampled_true_position_curvature=km,
                sample_focal_radius=1./km,radius_times_curvature=[r*km for r in (.3005,.305,.308,.31)],
                native_sample_radius=float(np.max(np.linalg.norm(x,axis=-1))),directed_point_geometry=False)
def main():
    p=argparse.ArgumentParser()
    for k in ('config','moment','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    tick=time.monotonic_ns();doc=dict(status='entered',new_PDE=0,frame_integrations=0,old_four_gate_cells=0,old_Gram_repeats=0,rings=[])
    def save():
        doc['contained_ns']=time.monotonic_ns()-tick;temp=out/'summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        h=a.moment/'summary.json';parent=cfg['moment_parent']
        if metadata(h)['sha256']!=parent['summary_sha256']:raise ValueError('Different moment parent')
        old=json.loads(h.read_bytes());defmeta=old['levels'][1]['candidates']['physical_shape_moment']['definition']
        if defmeta!=metadata(a.moment/defmeta['name']) or defmeta['sha256']!=parent['definition_sha256']:raise ValueError('Different actual physical F')
        with np.load(a.moment/defmeta['name'],allow_pickle=False) as f:d={k:f[k] for k in f.files}
        t=[Q.from_float(float(s)) for s in d['t']];m=d['mode'].astype(int)
        if t[0]!=0 or float(t[68])!=.30131541102249393 or not np.array_equal(d['waist_parameters'],[.31,.21,.15,.01]):raise ValueError('Different true shoulder')
        settings=cfg['settings'];ctx.prec=settings['precision'];N=settings['quadrant'];sub=settings['radial_subcells']
        seed=core.initial(N,settings['density_panels'],settings['waist_subcells'])
        gamma=(seed[0,:,0].sq()+seed[0,:,2].sq()).sqrt();iv=core.I(np.zeros(N));move=core.I(np.zeros(N))
        tab=core.trig_grid(N,m);rim=None
        for j in range(68):
            c=mod.time_coefficients(d,j);duration=t[j+1]-t[j];dt=vecup(mod.ap(duration/sub))
            for i in range(sub):
                rate=ft_abs(c,duration,Q(i,sub),Q(i+1,sub),N,m,tab)
                dm=dt*iv+dt*dt*rate/2
                move=move+core.I(np.minimum(dt.h,dm.h));iv=iv+dt*rate
            hz=vecup(mod.ap(Q(1,100)+t[j+1]))
            rim=((gamma+move).sq()+hz.sq()).sqrt().h
            ii=int(rim.argmax());doc['rings'].append(dict(index=j+1,t=float(t[j+1]),radius_upper=float(rim[ii]),angular_bin=ii))
            if j%12==11:save()
        lo=t[67];dur=t[68]-lo;tt=ft_abs(c,dur,Q(1),Q(1),N,m,tab)
        dest=out/'true-protected-rim-origin-radius-and-acceleration.npz'
        np.savez_compressed(dest,upper_origin_radius=rim,upper_true_rim_acceleration=tt.h,true_waist_horizontal=gamma.h,
                            upper_horizontal_displacement=move.h,quadrant=N,t=float(t[68]))
        doc.update(definition=defmeta,whole_true_protected_radius_upper=float(rim.max()),both_reflected_and_cylinder=True,
           whole_true_rim_acceleration_upper=float(tt.h.max()),diameter_upper=2*float(rim.max()),certificate=metadata(dest),
           chosen_origin_ball_pass=bool(rim.max()<1.5025),settings=settings)
        save()
        doc['read_existing_focal_samples']=extras(a.moment,old);doc['status']='completed';save()
    except Exception as ex:
        doc.update(status='partial',error=repr(ex),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
