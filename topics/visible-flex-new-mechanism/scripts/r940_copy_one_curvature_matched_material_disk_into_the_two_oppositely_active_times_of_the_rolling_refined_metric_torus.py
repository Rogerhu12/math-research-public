"""Match a physical material disk across the two opposite spectral extrema on the refined torus."""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import hashlib,json,os,time
import numpy as np
from flint import ctx
import actual_refined_rolling_input as source
import actual_three_world_matrix_projection as world
import physical_cubic_metric_jets as cubic
from local_two_slab_geometry import target,law

OUT='material_disk_copies_at_the_opposite_true_metric_extrema_of_the_refined_rolling_torus.json'
PAR='accepted_refined_rolling_torus_with_shared_material_disk_at_opposite_spectral_extrema.npz'

def basis_frame(tangent):
    a=tangent[0]/np.linalg.norm(tangent[0])
    n=np.cross(tangent[0],tangent[1]);n/=np.linalg.norm(n)
    return np.column_stack((a,np.cross(n,a),n))

def closest_common_frames(early,late):
    first=basis_frame(early);last=basis_frame(late)
    poses=[]
    for perm in permutations(range(3)):
        for signs in product((-1,1),repeat=3):
            Q=(np.eye(3,dtype=np.int64)[list(perm)]*np.array(signs)[:,None])
            if round(np.linalg.det(Q))==1:poses.append(Q)
    Q=min(poses,key=lambda o: np.linalg.norm(last-o@first))
    u,_,v=np.linalg.svd(first+Q.T@last)
    fix=np.eye(3);fix[2,2]=np.linalg.det(u@v)
    return (u@fix@v)@first.T,Q

def quadratic_values(x,y,D):
    return x[...,None]**2*D[0]/2+(x*y)[...,None]*D[1]+y[...,None]**2*D[2]/2

def cubic_values(x,y,D):
    return (x**3)[...,None]*D[0]/6+(x*x*y)[...,None]*D[1]/2+(x*y*y)[...,None]*D[2]/2+(y**3)[...,None]*D[3]/6

def reference_jet(q,meta):
    ref=meta['reference_controls'];rd=int(meta['reference_spatial_denominator'])
    prod=meta['initial_product'];w=float(F(int(prod[0]),8));c=float(F(int(prod[1]),int(prod[2])))
    physical=np.concatenate([np.sqrt(c*weight)*cubic.ten_jets(law.Basis,q,net/rd,law.SH)
                             for net,weight in zip(ref,(1-w,w))],axis=2)[0]
    log=meta['log_metric'];fd=int(meta['log_metric_denominator'])
    scalar=law.Basis(q,*log.shape,2).jets((log/fd)[...,None])[0,:,0]
    T=physical[1:3];H=physical[3:6];Z=physical[6:]
    g=T@T.T;dg=np.zeros((2,2,2));dd=np.zeros((2,2,2,2))
    for a,i,j in product(range(2),repeat=3):
        dg[a,i,j]=H[a+i]@T[j]+T[i]@H[a+j]
    for a,b,i,j in product(range(2),repeat=4):
        dd[a,b,i,j]=(Z[a+b+i]@T[j]+T[i]@Z[a+b+j]
                    +H[a+i]@H[b+j]+H[b+i]@H[a+j])
    for a,b in product(range(2),repeat=2):
        dd[a,b]+=(scalar[1+a]*dg[b]+scalar[1+b]*dg[a]
                 +(scalar[3+a+b]+scalar[1+a]*scalar[1+b])*g)
    factor=np.exp(scalar[0])
    return factor*g,factor*(dg+scalar[1:3,None,None]*g),factor*dd

def common_template(K,d,q,metric,cap,meta):
    site=q[None,:];base=cubic.ten_jets(law.Basis,site,K[1]/d,law.SH)[0]
    terminal=law.Basis(site,*law.SH,1).jets(K[-1]/d)[0,1:3]
    g,dg,ddg=reference_jet(site,meta)
    if not np.allclose(g,metric(site)[0],rtol=2.e-12,atol=2.e-12):
        raise ValueError('inconsistent frozen material tensor')
    increment=cubic.metric_jet_increment(base,g,dg,ddg,float(cap)/10)
    jet=base+increment;jet[0]=0
    rotation,Q=closest_common_frames(base[1:3],terminal)
    jet=jet@rotation.T
    controls=law.grid(law.SH,0.).reshape(*law.SH,2)
    x,y=np.moveaxis((controls-q+.5)%1-.5,-1,0)
    derivative=jet[1:3];H=jet[3:6];third=jet[6:10]
    values=x[...,None]*derivative[0]+y[...,None]*derivative[1]+quadratic_values(x,y,H)+cubic_values(x,y,third)
    dxx=H[0]+x[...,None]*third[0]+y[...,None]*third[1]
    dyy=H[2]+x[...,None]*third[2]+y[...,None]*third[3]
    centered_controls=values-.25*(dxx/law.SH[0]**2+dyy/law.SH[1]**2)
    # This test uses the actual target cubic and the actual parent's order of Cartesian jets.
    obtained=cubic.ten_jets(law.Basis,site,centered_controls,law.SH)[0]
    if not np.allclose(obtained,jet,rtol=3e-7,atol=3.e-6):
        raise ArithmeticError('the material cubic is not reproduced by the actual knot convention')
    return np.rint(centered_controls*d).astype(np.int64),Q,jet

def spatial_weights(q,inside,outside):
    pts=law.grid(law.SH,0.).reshape(*law.SH,2)
    dist=np.linalg.norm((pts-q+.5)%1-.5,axis=-1)
    u=np.clip((dist-inside)/(outside-inside),0.,1.)
    return 1-u**3*(10-15*u+6*u*u)

def changed(K,d,q,template,Q,window,amplitude,scheme):
    B=law.Basis(q[None,:],*law.SH,0)
    Y=K.copy()
    schedule=({1:1,2:1,3:1,4:.5,433:.5,434:1,435:1} if scheme==0
              else {1:1,2:1,3:1,4:1,5:.75,6:.50,7:.25,432:.25,433:.75,434:1,435:1})
    for k,rate in schedule.items():
        center=np.rint(d*B.jets(K[k]/d)[0,0]).astype(np.int64)
        copy=(template if k<400 else template@Q.T)+center
        mixed=(amplitude*rate*window)[...,None]
        step=np.rint(mixed*(copy-K[k])).astype(np.int64)
        Y[k]=K[k]+step
        if amplitude*rate==1 and not np.array_equal(Y[k][window==1],copy[window==1]):
            raise ArithmeticError('whole unit-weight control patch failed literal pose equality')
    if int(np.abs(Y).max())>=2**52 or d&(d-1):
        raise ArithmeticError('physical control cannot be represented exactly by the rolling evaluator')
    return Y

def exact_core(K,Y,d,q,Q,inside):
    # Entire active support of each tensor-product quintic spline is within three grid units per axis.
    outer=F(str(inside))-F(1,10**6);bound=F(43,1000)
    if sum(F(9,n*n) for n in law.SH)>=bound**2:
        raise ValueError('different support radius of the material quintic')
    halfwidth=outer-bound
    if halfwidth<=0:raise ValueError('empty inner material disk')
    def wrapped_distance(i,n,p):
        value=F(i,n)-F(float(p))
        return value-(value+F(1,2))//1
    x=[wrapped_distance(i,law.SH[0],q[0])**2 for i in range(law.SH[0])]
    y=[wrapped_distance(i,law.SH[1],q[1])**2 for i in range(law.SH[1])]
    mask=np.array([[a+b<=outer**2 for b in y] for a in x],dtype=bool)
    if not mask.any():raise ValueError('no full copy coefficients')
    base=Y[1][mask]
    for k in (2,3,434,435):
        expected=base if k<400 else base@Q.T
        offset=Y[k][mask]-expected
        if np.any(offset!=offset[0]):
            raise ArithmeticError('common disk has unmatched integer control differences')
    return dict(radius_lower=str(halfwidth),exact_intervals=[1,2,434],
                proper_integral_pose=Q.tolist(),inner_control_count=int(mask.sum()))

def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rec=json.loads((p/source.REPORT).read_text())
    if (not rec['finished'] or not rec['all_435_intervals_closed'] or rec['selected']!=2
        or rec['selected_core_gain']!=[16448,16384] or rec['old_focal_by_interval']!={'430':1516,'431':1372}
        or rec['unchanged_rolling_intervals']!=433):
        raise ValueError('different refined physical movie')
    with np.load(p/source.PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];sha=hashlib.sha256(K.tobytes()).hexdigest()
        if (sha!=str(z['world_sha256'].item()) or sha!=rec['raw_control_sha256']
            or not np.array_equal(z['scale_ramp'],[429,430,432,433]) or int(z['source_row'])!=2):
            raise ValueError('unbound actual raw coordinates')
        rho=F(int(z['gain_numerator']),int(z['gain_denominator']))
        keys=('reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock')
        meta={k:z[k] for k in keys};d=int(z['spatial_denominator'])
    ep=rec['endpoints'];cap=F(*ep['D_rational'])
    if (not ep['valid'] or rho!=F(257,256) or cap!=F(129292423,50000000)
            or hashlib.sha256(meta['log_metric'].tobytes()).hexdigest()!=rec['log_control_sha256']):
        raise ValueError('refined metric, endpoint scale or material log factors changed')
    law.DEN=d;law.parent.certified.DEN=d;law.parent.cover.DEN=d
    arg=rec['spectral']['arg']
    if arg[0][0]!=435 or arg[1][0]!=1 or arg[0][1]!=arg[1][1]:
        raise ValueError('true spectral branches do not share the stored tested site')
    site=np.asarray(arg[0][1]);pr=meta['initial_product']
    def white(q):
        return target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    def metric(q):
        inv=np.linalg.inv(white(q));return inv@inv.swapaxes(1,2)
    candidate,Q,material_jet=common_template(K,d,site,metric,cap,meta)
    h=law.grid((71,73),.219)
    local=(site+np.array([(x,y) for x in np.linspace(-.18,.18,27) for y in np.linspace(-.18,.18,27)]))%1
    probe=np.unique(np.vstack([h,law.grid((53,59),.719),law.grid((67,71),.421),
                    law.grid((37,41),.433),world.shifts.EARLY,local,site[None,:]]),axis=0)
    times=np.unique(np.r_[np.arange(0,435.01,.5),np.arange(429,433.01,.125),.9998779296875])
    W=white(probe);original=world.sample(K,d,probe,W,times,rho)
    raw=json.loads((p/law.parent.OUT).read_text())
    report=dict(finished=False,source=source.RUN,archive=source.ZIP,control_sha=sha,
                metric_sha=rec['log_control_sha256'],site=site.tolist(),material_jet=material_jet.tolist(),
                initial_endpoint=ep,independent_baseline=original,candidates=[],selected=None,selected_complete_disk=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();qualified=[]
    for inside,outside in ((.05,.12),(.06,.17),(.075,.21)):
        window=spatial_weights(site,inside,outside)
        for scale in (1.,.5,.2,.08):
            for scheme in ((0,1) if scale==1 else (0,)):
                Y=changed(K,d,site,candidate,Q,window,scale,scheme)
                if not np.array_equal(Y[0],K[0]):raise ValueError('new initial body')
                endpoint=law.endpoints(Y,raw,cap)
                if not endpoint['valid']:continue
                check=exact_core(K,Y,d,site,Q,inside) if scale==1 else None
                score=world.sample(Y,d,probe,W,times,rho)
                idx=len(report['candidates'])
                row=dict(index=idx,inside=inside,outside=outside,scale=scale,scheme=scheme,
                         endpoint=endpoint,world_sha=hashlib.sha256(Y.tobytes()).hexdigest(),
                         literal_core=check,spectrum=score)
                report['candidates'].append(row);save()
                print('changed refined torus with common cubic disk',idx,scale,scheme,check,score,flush=True)
                qualified.append(idx)
    full=sorted((i for i in qualified if report['candidates'][i]['literal_core']),key=lambda i:report['candidates'][i]['spectrum']['peak'])
    improve=sorted((i for i in qualified if report['candidates'][i]['spectrum']['peak']<original['peak']),key=lambda i:report['candidates'][i]['spectrum']['peak'])
    # Give the best literal disk and best sampled improvement their own true rolling tests.
    order=list(dict.fromkeys(full[:1]+improve+full[1:]))
    law.parent.certified.prepare()
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    for i in order:
        row=report['candidates'][i]
        w=spatial_weights(site,row['inside'],row['outside'])
        Y=changed(K,d,site,candidate,Q,w,row['scale'],row['scheme'])
        if hashlib.sha256(Y.tobytes()).hexdigest()!=row['world_sha']:raise ValueError('moved control identity')
        nodes=[k for k in range(436) if not np.array_equal(Y[k],K[k])]
        local_stop=min(stop,int(time.time())+900)
        if not world.complete_groups(Y,d,cap,nodes,rho,row,save,local_stop):
            if time.time()>stop-100:break
            continue
        label=None
        if row['literal_core'] and report['selected_complete_disk'] is None:
            report['selected_complete_disk']=i;label='disk-'
        if report['selected'] is None and row['spectrum']['peak']<original['peak']:
            report['selected']=i;label=''
        if label is not None:
            np.savez_compressed(o/(label+PAR),controls=Y,spatial_denominator=d,world_sha256=row['world_sha'],
                 gain_numerator=rho.numerator,gain_denominator=rho.denominator,scale_ramp=[429,430,432,433],
                 choice=i,source=source.RUN,**meta)
            save()
        if report['selected_complete_disk'] is not None and report['selected'] is not None:break
    report['finished']=True;save()
    print('complete physical improvements and full disk on the refined fixed tensor',
          report['selected'],report['selected_complete_disk'],flush=True)
if __name__=='__main__':main()
