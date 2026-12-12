"""Replace a common material cell using two stored physical patches in their best local rational rigid poses."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import os
import time
import numpy as np
from scipy.spatial.transform import Rotation
from flint import ctx
import failed_cubic_disk_trial as old

law,world,source=old.law,old.world,old.source
OUT='a_true_shared_cell_fitted_from_the_two_physical_end_patches_of_the_refined_rolling_torus.json'
PAR='the_actual_refined_torus_after_a_common_physical_cell_replacement.npz'
SCHEDULE={1:1.,2:1.,3:1.,4:.65,5:.35,6:.15,432:.2,433:.6,434:1.,435:1.}


def core_and_distance(site,shape):
    i,j=np.floor(site*np.asarray(shape)).astype(int)
    nx,ny=shape
    x=(np.arange(nx)-i+nx//2)%nx-nx//2
    y=(np.arange(ny)-j+ny//2)%ny-ny//2
    dx=np.maximum(0,np.maximum(-2-x,x-3))/nx
    dy=np.maximum(0,np.maximum(-2-y,y-3))/ny
    out=np.hypot(dx[:,None],dy[None,:])
    return (int(i),int(j)),out==0,out


def rational_rotation(ideal,den):
    quat=Rotation.from_matrix(ideal).as_quat()
    best=None
    for size in range(2,130):
        a=np.rint(size*quat).astype(np.int64)
        if not a.any():continue
        a//=math.gcd(*map(int,a));x,y,z,w=map(int,a)
        h=int(a@a)
        P=np.array([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
                    [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
                    [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]],dtype=np.int64)
        common=math.gcd(h,*map(int,P.ravel()))
        h//=common;P//=common
        if not np.array_equal(P.T@P,h*h*np.eye(3,dtype=np.int64)) or int(P[0]@np.cross(P[1],P[2]))!=h**3:
            raise ArithmeticError('the rational pose is not an exact proper rotation')
        error=float(np.linalg.norm(P/h-ideal,ord=2))
        score=error+.5*h*max(law.SH)/den
        if best is None or score<best[0]:
            best=(score,P,h,error)
    return best[1:]


def template_bank(K,den,site,g,blend,metric_gain,dist,B):
    # A single optimal translation is allowable independently at each time knot.
    weight=np.exp(-dist**2/(2*.050**2));weight/=weight.sum()
    centers={k:np.rint(np.einsum('ij,ijc->c',weight,K[k])).astype(np.int64) for k in SCHEDULE}
    early=sum((K[k]-centers[k]).astype(float) for k in [1,2,3])/3
    late=sum((K[k]-centers[k]).astype(float) for k in [434,435])/2
    C=late.reshape(-1,3).T@(weight.ravel()[:,None]*early.reshape(-1,3))
    u,_,vt=np.linalg.svd(C);orient=np.eye(3);orient[-1,-1]=np.linalg.det(u@vt)
    pose,unit,error=rational_rotation(u@orient@vt,den)
    base=((1-blend)*early+blend*(late@(pose/unit)))/den
    tangent=B.jets(base)[0,1:3]
    current=tangent@tangent.T
    target=np.linalg.cholesky(g)@np.linalg.solve(np.linalg.cholesky(current),tangent)
    ambient=np.eye(3)+metric_gain*(tangent.T@np.linalg.solve(current,target-tangent))
    exact=unit*np.rint(den*(base@ambient)/unit).astype(np.int64)
    if np.max(np.abs(exact))>=2**52 or int(np.max(np.abs(exact//unit)))*int(np.abs(pose).max())*3>=2**62:
        raise OverflowError('increase exact spatial rotation precision')
    late_copy=(exact//unit)@pose.T
    return exact,late_copy,centers,pose,unit,error


def change(K,T,dist,width,gain):
    early,late,centers,*_=T
    u=np.clip(dist/width,0.,1.)
    weight=1-u**3*(10-15*u+6*u*u)
    Y=K.copy()
    for k,rate in SCHEDULE.items():
        actual=(early if k<400 else late)+centers[k]
        Y[k]+=np.rint((gain*rate*weight)[...,None]*(actual-K[k])).astype(np.int64)
    return Y


def disk(Y,T,mask,cell,shape):
    _,_,centers,P,H,error=T
    base=Y[1][mask]-centers[1]
    if len(base)!=36:raise ValueError('one full periodic cell must have 36 active controls')
    for k in (2,3,434,435):
        current=Y[k][mask]-centers[k]
        expected=base*H if k<400 else base@P.T
        if not np.array_equal(H*current,expected):
            raise ArithmeticError('the rational pose failed the exact common-patch identity')
    return dict(cell=cell,material_area=str(F(1,shape[0]*shape[1])),indices=[1,2,434],matrix=P.tolist(),denominator=H,fit_norm=error)


def combine(a,b):
    choose=[a if a['lower']<=b['lower'] else b,a if a['upper']>=b['upper'] else b]
    lo,hi=choose[0]['lower'],choose[1]['upper']
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=[choose[i]['arg'][i] for i in [0,1]])


def main():
    ctx.prec=196
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    prior=json.loads((p/old.OUT).read_text())
    rec=json.loads((p/source.REPORT).read_text())
    if not (prior['finished'] and prior['selected'] is None and prior['selected_complete_disk'] is None
            and rec['finished'] and rec['all_435_intervals_closed'] and rec['selected']==2 and rec['selected_core_gain']==[16448,16384]):
        raise ValueError('wrong previous disk or refined world')
    with np.load(p/source.PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];den=int(z['spatial_denominator']);sha=hashlib.sha256(K.tobytes()).hexdigest()
        if sha!=prior['control_sha'] or sha!=rec['raw_control_sha256'] or sha!=str(z['world_sha256'].item()) or not np.array_equal(z['scale_ramp'],[429,430,432,433]):
            raise ValueError('different refined physical arrays or time')
        rho=F(int(z['gain_numerator']),int(z['gain_denominator']))
        meta={k:z[k] for k in ['reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock']}
    cap=F(*rec['endpoints']['D_rational'])
    if cap!=F(129292423,50000000) or rho!=F(257,256):raise ValueError('wrong physical tube scale')
    law.DEN=den;law.parent.certified.DEN=den;law.parent.cover.DEN=den
    raw=json.loads((p/law.parent.OUT).read_text())
    site=np.asarray(prior['site']);cell,mask,dist=core_and_distance(site,law.SH)
    pr=meta['initial_product']
    def white(q):
        return old.target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    inv=np.linalg.inv(white(site[None,:])[0]);g=inv@inv.T
    B=law.Basis(site[None,:],*law.SH,1)
    local=(site+np.array([(x,y) for x in np.linspace(-.18,.18,27) for y in np.linspace(-.18,.18,27)]))%1
    q=np.unique(np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((67,71),.421),
                            law.grid((37,41),.433),world.shifts.EARLY,local,site[None,:]]),axis=0)
    times=np.unique(np.r_[np.arange(0,435.01,.5),np.arange(429,433.01,.125),.9998779296875])
    active=np.array([min(int(t),434) in SCHEDULE or min(int(t),434)+1 in SCHEDULE for t in times])
    W=white(q)
    fixed=world.sample(K,den,q,W,times[~active],rho)
    parent=combine(fixed,world.sample(K,den,q,W,times[active],rho))
    report=dict(source=source.RUN,archive=source.ZIP,world=sha,site=site.tolist(),cell=cell,parent=parent,
                candidates=[],selected=None,selected_shared_cell=None,finished=False)
    def save():(o/OUT).write_text(json.dumps(report))
    save();prepared={};pending=[]
    for blend in (0.,.5,1.):
        for mg in (0.,1.):
            key=(blend,mg);T=template_bank(K,den,site,g,blend,mg,dist,B);prepared[key]=T
            for width in (.055,.115,.235):
                for strength in (1.,.25):
                    Y=change(K,T,dist,width,strength)
                    full=disk(Y,T,mask,cell,law.SH) if strength==1 else None
                    ep=law.endpoints(Y,raw,cap)
                    if not ep['valid']:continue
                    spectrum=combine(fixed,world.sample(Y,den,q,W,times[active],rho))
                    j=len(report['candidates'])
                    r=dict(index=j,blend=blend,metric_gain=mg,width=width,strength=strength,shared=full,spectrum=spectrum,endpoint=ep,
                           world_sha=hashlib.sha256(Y.tobytes()).hexdigest())
                    report['candidates'].append(r);pending.append(j);save()
    full=sorted((i for i in pending if report['candidates'][i]['shared']),key=lambda i:report['candidates'][i]['spectrum']['peak'])
    gains=sorted((i for i in pending if report['candidates'][i]['spectrum']['peak']<parent['peak']),key=lambda i:report['candidates'][i]['spectrum']['peak'])
    print('replaced actual patch under a proper rational pose; best whole-cell/parent/attenuated',
          report['candidates'][full[0]]['spectrum'] if full else None,parent,report['candidates'][gains[0]]['spectrum'] if gains else None,flush=True)
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    law.parent.certified.prepare()
    for i in dict.fromkeys(full[:1]+gains+full[1:]):
        row=report['candidates'][i]
        Y=change(K,prepared[(row['blend'],row['metric_gain'])],dist,row['width'],row['strength'])
        if hashlib.sha256(Y.tobytes()).hexdigest()!=row['world_sha']:raise ArithmeticError('changed physical patch coefficients')
        nodes=[k for k in SCHEDULE if not np.array_equal(Y[k],K[k])]
        if not world.complete_groups(Y,den,cap,nodes,rho,row,save,min(stop,int(time.time())+420)):
            if time.time()>stop-100:break
            continue
        label=None
        if row['shared'] and report['selected_shared_cell'] is None:
            report['selected_shared_cell']=i;label='shared-'
        if row['spectrum']['peak']<parent['peak'] and report['selected'] is None:
            report['selected']=i;label=''
        if label is not None:
            np.savez_compressed(o/(label+PAR),controls=Y,spatial_denominator=den,world_sha256=row['world_sha'],choice=i,
                                scale_ramp=[429,430,432,433],gain_numerator=rho.numerator,gain_denominator=rho.denominator,**meta)
        save()
        if report['selected_shared_cell'] is not None and report['selected'] is not None:break
    report['finished']=True;save()
    print('accepted precise shared cell and physical metric improvement',report['selected_shared_cell'],report['selected'],flush=True)

if __name__=='__main__':main()
