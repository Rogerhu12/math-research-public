"""Change the full Hu caps after the measured opposite labels forced a finite move."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_install_nonzero_common_gaussian_curvature_disks_with_moving_real_principal_frames_on_both_hu_caps as core

shared=core.avg.shared
tau=2*np.pi


def cutoff(r,a,b):
    u=np.clip((r-a)/(b-a),0.,1.)
    return (1-u)**3*(1+3*u+6*u*u),-30*u*u*(1-u)**2/(b-a),-60*u*(1-u)*(1-2*u)/(b-a)**2


def transport(z,initial,r,m,t,choice):
    a,b=choice['radii'];w,dw,ddw=(np.repeat(q,m) for q in cutoff(r,a,b))
    s=t*t*(3-2*t);Q=Rotation.from_rotvec(s*np.array(choice['rotation'])).as_matrix()
    D=choice['fraction']*(initial@Q.T-z)
    D[0]+=s*(choice['fraction']*np.array(choice['fit_shift'])+choice['gain']*np.array(choice['direction']))
    out=z+w[None,:,None]*D
    out[1]+=dw[:,None]*D[0]
    out[3]+=ddw[:,None]*D[0]+2*dw[:,None]*D[1]
    out[4]+=dw[:,None]*D[2]
    return out


def admissible(d,k,v,R,limit):
    # All ordinary lower distances in this fixed finite bank are solved
    # simultaneously along the complete ray, keeping disconnected windows.
    c=np.einsum('ij,ij->i',d,d)-R*R
    locked=k<1.e-12
    if np.any(c[locked]<0):return []
    k=k[~locked];d=d[~locked];c=c[~locked]
    u=d@v;disc=u*u-c;keep=disc>0
    s=np.sqrt(disc[keep]);left=(-u[keep]-s)/k[keep];right=(-u[keep]+s)/k[keep]
    ok=(right>0)&(left<limit);left=left[ok];right=right[ok]
    windows=[];head=0.
    for j in np.argsort(left):
        l=float(left[j]);h=float(right[j])
        if h<=head:continue
        if l>=head:windows.append((head,min(l,limit)))
        head=max(head,h)
        if head>=limit:break
    if head<=limit:windows.append((head,limit))
    return windows


def proposals(folder):
    arch=next(folder.rglob('antipodal-dyadic-initial-mesh-and-terminal-labels-97x192.npz'))
    with np.load(arch) as data:
        X=data['initial'].reshape(-1,3)/int(data['denominator'])
        Y=data['terminal'].reshape(-1,3)/int(data['denominator'])
        rr=data['material_radii'];m=int(data['angular_count'])
    ids=(np.arange(0,len(rr),3)[:,None]*m+np.arange(0,m,8)[None,:]).ravel()
    witness=(5930,6646);ids=np.unique(np.r_[ids,witness])
    I,J=np.searchsorted(ids,witness)
    A=X[ids];B=Y[ids];radius=rr[ids//m];pairs=cKDTree(B).query(-B,k=18)[1]
    source=np.repeat(np.arange(len(ids)),pairs.shape[1]);target=pairs.ravel()
    match=np.linalg.norm(A[source]+A[target],axis=1)>.27*np.pi*1.000002+1.e-6
    pairs=np.unique(np.sort(np.vstack((np.c_[source[match],target[match]],[I,J])),axis=1),axis=0)
    i,j=pairs.T;fixed_i=np.array([I]);fixed_j=np.array([J])
    anchored,ends=shared.marks(A,B)
    weights=[shared.make_weights(anchored,ends,sg,32) for sg in (1,-1)]
    active=[np.flatnonzero(w>1e-12) for w in weights]
    reach=.27000001;required=2*reach;limit=.84
    vectors=list(np.eye(3))+list(-np.eye(3))
    for k in range(38):
        zz=2*(k+.5)/38-1;ang=k*np.pi*(3-np.sqrt(5))
        vectors.append(np.array([np.sqrt(1-zz*zz)*np.cos(ang),np.sqrt(1-zz*zz)*np.sin(ang),zz]))
    vd=B[I]+B[J];vectors.append(vd/np.linalg.norm(vd))
    candidates=[]
    for a,b in ((max(radius[I],radius[J])+.014,.97),(.52,1.048),(.65,1.052)):
        w=cutoff(radius,a,b)[0];inner=radius<a
        x=A[inner];y=B[inner];xm=x.mean(0);ym=y.mean(0);U,ss,Vh=np.linalg.svd((y-ym).T@(x-xm))
        R=(U*np.array([1.,1.,np.linalg.det(U@Vh)]))@Vh;shift=ym-R@xm;rot=Rotation.from_matrix(R).as_rotvec()
        for fraction in (0.,.45,1.):
            base=B+(fraction*w[:,None])*(A@R.T+shift-B);d=base[i]+base[j];kw=w[i]+w[j]
            for vi,v in enumerate(vectors):
                wins=admissible(d,kw,v,required,limit)
                ws=wins or admissible(base[fixed_i]+base[fixed_j],w[fixed_i]+w[fixed_j],v,required,limit)
                probes=[]
                for l,h in ws:
                    probes.extend([l,min(h,l+.025),.5*(l+h),h])
                    probes.extend(u for u in (.10,.21,.34,.49,.63,.75) if l<u<h)
                for gain in np.unique(np.clip(probes,0,limit)):
                    end=base+(gain*w[:,None])*v;newchord=np.linalg.norm(end[I]+end[J])
                    if newchord<required-1.e-8:continue
                    minimum=np.linalg.norm(d+(gain*kw[:,None])*v,axis=1).min()
                    envelope=[]
                    for sg,weight,ii in zip((1,-1),weights,active):
                        yend=ends[ii].copy();soft=ii<len(ids);yend[soft]=end[ii[soft]]
                        ww=weight[ii];envelope.append(shared.signed_rms(anchored[ii],yend,sg,ww/ww.sum()))
                    physical=max(.0,required-minimum);macro=max(0.,.811-min(envelope))
                    size=gain+fraction*np.linalg.norm(shift)
                    score=12*physical+6*macro+.13*size/(b-a)
                    opt=dict(radii=[float(a),float(b)],fraction=fraction,rotation=rot.tolist(),fit_shift=shift.tolist(),
                             gain=float(gain),direction=v.tolist(),first_chord=float(newchord),bank_minimum=float(minimum),
                             initial_signed_load=envelope,all_bank_windows=bool(wins),score=float(score),direction_id=vi)
                    candidates.append(opt)
    if not candidates:raise ArithmeticError('no finite core motion repaired the actual short opposite pair')
    roots=sorted(candidates,key=lambda q:q['score']);selected=[]
    for frac in (1.,.45,0.):
        group=[q for q in roots if q['fraction']==frac]
        if group:selected.append(group[0])
    for q in roots:
        if all(np.linalg.norm(q['gain']*np.array(q['direction'])-v['gain']*np.array(v['direction']))>.11
               or abs(q['fraction']-v['fraction'])>.55 for v in selected):
            selected.append(q)
        if len(selected)>=12:break
    baseline=dict(selected[0]);baseline.update(fraction=0.,gain=0.,direction=[0.,0.,0.],first_chord=float(np.linalg.norm(B[I]+B[J])))
    return [baseline,*selected],dict(indices=ids[[I,J]].tolist(),radii=radius[[I,J]].tolist(),
                fractions=(ids[[I,J]]%m/m).tolist(),initial_chord=float(np.linalg.norm(A[I]+A[J])),
                previous_terminal_chord=baseline['first_chord'],number_of_bank_pairs=len(pairs),ray_cases=len(roots))


def run(c,parent,make,geometry,saved):
    actual,orbit,disks,last=core.restore(c,parent,make)
    refdoc=json.loads(next(parent.rglob('complete-nonzero-K-hu-cores-with-actual-moving-principal-axes-and-shared-metric.json')).read_text())
    if not np.array_equal(refdoc['actual_transition_parent'],last['controls']) or np.any(refdoc['independent'][0]['controls']):
        raise ArithmeticError('the true zero-additional-gain signed-curvature parent changed')
    choices,witness=proposals(parent);S=int(abs(orbit[0]));tube=c['tube']
    path=c['out']/'changed-hu-caps-from-the-opposite-label-chord-and-moving-entire-core.json'
    document=dict(witness=witness,choices=choices,work=[[] for q in choices],independent=[])
    core.reg.save(path,document)
    def grid(n):return np.unique(np.r_[saved,np.linspace(.0015,1.059,n),core.reg.rad,witness['radii'],[s['radius'] for s in disks],
                          np.array(c['Plate'].SPANS).ravel(),[u for q in choices for u in q['radii']]])
    def price(z,ref,r,m,t,q,direct):
        y=transport(z,ref,r,m,t,q)
        row=core.plane.parent_law.ang.aligned.inspect(y,ref,r,m,c['flag'],tube,direct and t==1)
        row['t']=float(t)
        if q['fraction']==1.:
            coreids=np.repeat(r<=q['radii'][0],m)
            u=y[1:3,coreids].transpose(1,0,2);v=ref[1:3,coreids].transpose(1,0,2)
            defect=float(np.max(abs(u@u.swapaxes(1,2)-v@v.swapaxes(1,2))))
            if defect>2.e-9:raise ArithmeticError(('the full rigid core lost its three Gram entries',defect))
            row['open_core_absolute_gram_defect']=defect
        row['registered_pair_is_exactly_on_this_angular_grid']=all(abs(f*m-round(f*m))<1.e-12 for f in witness['fractions'])
        ii=[int(core.avg.true_indices(r,np.array([v]))[0])*m+int(round(f*m))%m for v,f in zip(witness['radii'],witness['fractions'])]
        row['true_opposite_chord']=float(np.linalg.norm(y[0,ii].sum(axis=0)))
        row['maximum_movement_of_the_two_actual_marks']=float(np.linalg.norm(y[0,ii]-z[0,ii],axis=1).max())
        if direct:
            ids=np.arange(0,len(ref[0]),max(1,len(ref[0])//1100))
            for mirror in (1.,-1.):
                dif=y[0]-ref[0]*np.array([1.,1.,mirror])
                ids=np.union1d(ids,np.argpartition(np.sum(dif*dif,axis=1),-24)[-24:])
            xa,ya=shared.marks(ref[0,ids],y[0,ids])
            row['signed_material_lower_at_this_time']=[shared.signed_rms(xa,ya,sg,shared.make_weights(xa,ya,sg,26)) for sg in (1,-1)]
        return row
    r=grid(47);r=r[(r>.001)&(r<1.0599)];m=64;ref=actual(r,m,139,0.)
    for t in np.unique(np.rint(S*np.linspace(0.,1.,7)).astype(int))/S:
        z=ref if not t else actual(r,m,139,float(t))
        for j,q in enumerate(choices):document['work'][j].append(price(z,ref,r,m,t,q,False))
        core.reg.save(path,document)
    def merit(j):
        rows=document['work'][j];g,f,o,h=(max(v[k] for v in rows) for k in ('gram','focal','ordinary','rim'))
        return max(g/2.5,f/4.2,o/4.,h/1.3)+.055*(g+f+o+h)+.9*max(0,.54-rows[-1]['true_opposite_chord'])
    ranked=sorted(range(1,len(choices)),key=merit);keep=[0,ranked[0]]
    for frac in (0.,.45,1.):
        grp=[j for j in ranked if choices[j]['fraction']==frac]
        if grp and grp[0] not in keep:keep.append(grp[0])
    for j in ranked:
        if j not in keep:keep.append(j)
        if len(keep)>=6:break
    document['independent']=[dict(choice=j,sections=[]) for j in keep]
    r=grid(103);r=r[(r>.001)&(r<1.0599)];m=192;ref=actual(r,m,179,0.)
    for t in np.unique(np.rint(3*S*np.linspace(0.,1.,19)).astype(int))/(3*S):
        z=ref if not t else actual(r,m,179,float(t))
        for v in document['independent']:v['sections'].append(price(z,ref,r,m,t,choices[v['choice']],True))
        core.reg.save(path,document)
    for v in document['independent']:
        a=v['sections'];print('ACTUAL BROAD HU WORLD AFTER THE FULL OPPOSITE-PAIR MOVEMENT',
                              v['choice'],choices[v['choice']]['fraction'],choices[v['choice']]['gain'],
                              core.plane.parent_law.peaks(a),a[-1]['true_opposite_chord'],
                              a[-1]['maximum_movement_of_the_two_actual_marks'],
                              max(min(row['signed_material_lower_at_this_time']) for row in a),flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return core.plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    core.plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
