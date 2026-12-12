"""Release the actual initial scale and terminal ellipsoid while retaining the two signed motions."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from scipy import sparse
from scipy.optimize import linprog
import independent_pinned_disk_fields as disks
import terminal_signed_procrustes as signed
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP

OUT='joint_initial_scaling_terminal_ellipsoid_and_adverse_disk_worlds_of_the_verified_harmonic_torus.json'
PAR='retained_rolling_torus_with_an_independent_initial_scale_and_positive_endpoint_material_disks.npz'
UNIT=disks.UNIT
law=disks.law
def bounded_direction(A,rhs,bounds,target):
    dim=A.shape[1]-1
    # Minimize the largest increment after obtaining a feasible decrease of the full training envelope.
    score=linprog(np.r_[np.zeros(dim),1.],A_ub=A,b_ub=rhs,bounds=bounds+[(0.,2.)],method='highs')
    if not score.success:return None
    rho=score.x[-1]+.06*max(0.,target-score.x[-1])+1.e-9
    zero=sparse.csr_matrix((A.shape[0],1));rates=np.maximum(np.max(np.abs(bounds),axis=1),1.e-9)
    I=sparse.eye(dim,format='csr')
    C=sparse.vstack([sparse.hstack([I,sparse.csr_matrix((dim,1)),sparse.csr_matrix(-rates[:,None])]),sparse.hstack([-I,sparse.csr_matrix((dim,1)),sparse.csr_matrix(-rates[:,None])])])
    mat=sparse.vstack([sparse.hstack([A,zero]),C],format='csr')
    opt=linprog(np.r_[np.zeros(dim+1),1.],A_ub=mat,b_ub=np.r_[rhs,np.zeros(2*dim)],bounds=bounds+[(0.,min(2.,rho)),(0.,1.)],method='highs')
    return (opt.x[:dim] if opt.success else score.x[:dim]),float(score.x[-1])
def main():
    ctx.prec=196;signed.check_algebra();p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    his=json.loads((p/'sixteen_actual_adverse_material_disk_worlds.json').read_text());src=json.loads((p/disks.parent.OUT).read_text())
    if not his['finished'] or his['selected'] is not None or len(his['candidates'])!=16 or any('spectrum' not in r for r in his['candidates']):raise ValueError('expected sixteen true adverse physical candidates')
    if not src['finished'] or src['selected']!=1 or (his['parent'],his['archive'])!=(HARM_RUN,HARM_ZIP):raise ValueError('wrong rolling source')
    row=src['trials'][1];tube=row['tube']
    if not row['endpoint']['valid'] or tube['remaining_box_counts']!=[0,0] or set(tube['certified_slabs'])!=set(range(435)):raise ValueError('incomplete original geometry')
    with np.load(p/disks.parent.PAR,allow_pickle=False) as z:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];tau=z['clock']
        sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if int(z['choice'])!=1 or sha!=str(z['world_sha256'].item()) or sha!=his['source_control'] or K.shape!=(436,97,101,3):raise ValueError('different physical world')
    cert=law.parent.certified;cert.DEN=d;law.DEN=d;cap=F(*row['endpoint']['D_rational'])
    centers=np.array(his['centers']);radii=np.array(his['radii']);wit=his['witness'];marks=np.unique(np.asarray(wit['points']),axis=0)
    if len(centers)!=42 or len(marks)!=12 or any(not np.array_equal(c,m) and disks.separation(c,m)<=F(float(r))**2 for c,r in zip(centers,radii) for m in marks):raise ValueError('different protected material disks')
    for i,(c,r) in enumerate(zip(centers,radii)):
        if any(disks.separation(c,p0)<=(F(float(r))+F(float(r0)))**2 for p0,r0 in zip(centers[:i],radii[:i])):raise ValueError('overlapping supports')
    disks.CENTERS,disks.RADII=centers,radii;disks.SHAPE=(len(centers),2);disks.NX=4*len(centers);disks.WIDTH=disks.NX+len(disks.AXES)
    data=signed.marked_endpoint_data(cert,K[0],K[-1],wit)
    def ep(x,s):return signed.endpoint_window(data,signed.exact_world_form(x[-1,disks.NX:],disks.AXES,int(s)),cap)
    def near(rs,as_):return np.vstack([(centers+r*radii[:,None]*np.array([np.cos(a),np.sin(a)]))%1 for r in rs for a in as_])
    def W(q):return disks.target(q,ref,rd,pr[0]/8,pr[1]/pr[2],f,fd)
    hostile=[v for r in his['candidates'] for v in r['spectrum']['arg']]
    points=np.array([a[2] for a in hostile+his['baseline']['arg']])
    train=np.unique(np.vstack([points,centers,marks,disks.BAD,near([.31,.61,.83],np.arange(7)*2*np.pi/7),law.grid((43,47),.281)]),axis=0)
    check=np.vstack([points,marks,centers,disks.BAD,near([.19,.42,.71,.92],np.arange(9)*2*np.pi/9),law.grid((53,59),.81),law.grid((43,47),.641)])
    times=np.unique(np.r_[disks.NODES,np.arange(0,436,9),np.arange(.5,435,13),.9998779296875,[v[0] for v in hostile]])
    ct=np.unique(np.r_[times,np.arange(0,436,4),np.arange(.5,435,7)]);CW=W(check)
    shape=(len(disks.NODES),disks.WIDTH);x=np.zeros(shape,np.int64);base=disks.prices(K,d,x,check,CW,ct)
    sc=int(np.rint(2*UNIT/(base['lower']+base['upper'])));initial_sc=sc
    current=disks.prices(K,d,x,check,CW,ct,sc/UNIT)
    info=dict(finished=False,parent=HARM_RUN,parent_archive=HARM_ZIP,world=sha,previous_failures=16,baseline=base,best_uniform_scale=initial_sc,uniform_baseline=current,unit=UNIT,marks=wit,history=[],accepted=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(info))
    save();accepted=[];print('true harmonic parent and its optimized single scale',base,current,sc,flush=True)
    for it,(dm,da,dg) in enumerate(((.035,.010,.025),(.055,.016,.042),(.025,.014,.022),(.075,.025,.045))):
        A,rhs=disks.equations(K,d,train,W(train),x,times,sc/UNIT,True);bounds=[]
        for j,z in enumerate(x):
            bounds.extend([(max(-dm,-.32-v/UNIT),min(dm,.32-v/UNIT)) for v in z[:disks.NX]])
            bounds.extend([(0.,0.)]*len(disks.AXES) if j==0 else [(max(-da,-v/UNIT),da) for v in z[disks.NX:]])
        bounds.append((max(-dg,.88-sc/UNIT),min(dg,1.08-sc/UNIT)));fit=bounded_direction(A,rhs,bounds,current['peak'])
        if fit is None:continue
        coeff,model=fit;dx=coeff[:-1].reshape(x.shape);ds=coeff[-1];win=None
        trials=[];active=[]
        for gain in (1.,.5,.25,.125,.0625,.03125,.015625):
            y=x+np.rint(UNIT*gain*dx).astype(np.int64);s=sc+int(np.rint(UNIT*gain*ds))
            if np.array_equal(y,x) and s==sc:continue
            if y[0,disks.NX:].any() or np.min(y[:,disks.NX:])<0 or 2*abs(y[:,:disks.NX]).max()>=UNIT or s<=0:raise ValueError('invalid positive chart or rolling matrix')
            signs=ep(y,s);val=disks.prices(K,d,y,check,CW,ct,s/UNIT)
            active.extend(val['arg']);trials.append(dict(gain=gain,scale2=s,peak=val,endpoint=signs))
            if signs['valid'] and val['peak']<current['peak']-1.e-9 and (win is None or val['peak']<win[0]['peak']):win=(val,y,s,signs)
        info['history'].append(dict(step=it,model=model,trials=trials));save()
        np.savez_compressed(o/('retained_physical_disk_search_direction_'+str(it)+'.npz'),origin=x,scale_origin=sc,direction=dx,scale_direction=ds,world=sha)
        if active:train=np.unique(np.vstack((train,[v[2] for v in active])),axis=0);times=np.unique(np.r_[times,[v[0] for v in active]])
        if win is not None:
            current,x,sc,signs=win;accepted.append((x.copy(),sc));info['accepted'].append(dict(peak=current,scale2=sc,endpoint=signs));save()
            print('accepted true scaled harmonic torus and terminal ellipsoid',it,sc,current,signs,flush=True)
    if accepted:
        q=np.vstack([check,near([.13,.38,.58,.81],np.arange(12)*np.pi/6+.09),law.grid((71,73),.219),law.grid((49,51),.561)])
        tt=np.unique(np.r_[np.arange(0,435.01,.5),.9998779296875]);zero=np.zeros(shape,np.int64);WW=W(q)
        donor=disks.prices(K,d,zero,q,WW,tt);best=(donor['upper']-donor['lower'])/(donor['upper']+donor['lower'])
        info.update(fine_parent=donor,fine_optimal_uniform=best);save()
        for j in reversed(range(len(accepted))):
            z,s=accepted[j];v=disks.prices(K,d,z,q,WW,tt,s/UNIT);proof=ep(z,s)
            info['accepted'][j]['fine']=v;save()
            if not proof['valid'] or v['peak']>=best-1.e-9:continue
            info['selected']=j;np.savez_compressed(o/PAR,coefficients=z,scale2_units=s,unit=UNIT,nodes=disks.NODES,centers=centers,radii=radii,axes=disks.AXES,world_sha256=sha,choice=j,clock=tau);save();break
    info['finished']=True;save();print('completed released scale and physically unpinned terminal ellipsoid',info['selected'],flush=True)
if __name__=='__main__':main()
