"""Keep the 27 measured phase/rigid fields literal while adding the 576 Cartesian M21–M24 directions."""
from copy import copy
import json
from pathlib import Path
from types import MethodType
import numpy as np
from scipy.linalg import cho_factor,cho_solve,eigh,lstsq
from scipy.special import sph_harm_y
from contact_F15_30deg_fine_4f20805d import check,digest,raw,save
from contact_F15_native_frame_replay_4f20805d import preserve_arrays


def angular_basis(g,b):
    check(b.shape==(41,24,3) and len(b.extra)==27,'Different signed phase basis')
    v=copy(b)
    modes=np.repeat(np.arange(21,25),2)
    v.m=np.r_[b.m,modes]
    sine=np.tile([False,True],4)
    v.H=[np.column_stack((left,np.where(sine[None,:],np.sin(g.u[:,None]*modes+der*np.pi/2),
            np.cos(g.u[:,None]*modes+der*np.pi/2))*modes**der)) for der,left in enumerate(b.H)]
    out=np.empty((3,len(g.q),4,24))
    for m in range(21,25):
        for j in range(24):
            value,first,second=sph_harm_y(m+j,m,g.polar,0.,diff_n=2)
            out[0,:,m-21,j]=value.real
            out[1,:,m-21,j]=first.real[:,0]*g.polq
            out[2,:,m-21,j]=second.real[:,0,0]*g.polq**2+first.real[:,0]*g.polqq
    v.B=[np.concatenate((left,extra[:,np.repeat(np.arange(4),2),:]),axis=1) for left,extra in zip(b.B,out)]
    v.shape=(49,24,3);v.size=int(np.prod(v.shape))
    v.extra=list(b.extra)
    return v


def expanded_shell(old):
    from q151_ritz import Basis,forms
    check((old.size,old.K,old.M,old.h)==(2979,24,20,.8) and len(old.enrichment)==27
          and np.all(old.s.mask[0]==1) and not np.any(old.s.mask[1]) and not np.any(old.s.mask[2]),'Wrong original shell')
    fine=copy(old);fine.M=24;fine.basis=angular_basis(old.grid,old.basis);fine.s=copy(old.s)
    fine.size=fine.basis.size+27;fine.s.basis=fine.basis;fine.s.size=fine.size+2;fine._reference=None
    def arbitrary(this,chart,q,u,side):
        f=old.sample(chart,q,u,side);f.basis=angular_basis(f.grid,f.basis);f.size=this.size
        return f
    fine.sample=MethodType(arbitrary,fine)
    kept=np.r_[np.arange(old.basis.size),np.arange(fine.basis.size,fine.size)]
    added=np.arange(old.basis.size,fine.basis.size)
    check(len(kept)==2979 and len(added)==576 and fine.size==3555 and np.array_equal(np.sort(np.r_[kept,added]),np.arange(3555)),
          'Physical modal map is not an inclusion')
    # Compare newly constructed harmonics with independent library Basis, including radial and angular jets.
    g=fine.grid
    full=Basis(g,old.s.mask,24,24)
    check(all(np.array_equal(x,y) for x,y in zip(fine.basis.H,full.H)) and
          all(np.allclose(x,y,rtol=2e-14,atol=1e-14) for x,y in zip(fine.basis.B,full.B)),'Different M21-M24 Cartesian mode functions')
    weights=forms(g.yr)[3]*g.w[:,None]*(2*np.pi/g.nt)
    fine.gauge=fine.pose_rows(weights,g.yr[0])
    er=np.stack((np.cos(g.u),np.sin(g.u),np.zeros_like(g.u)),axis=-1);rows=[]
    for trig in (np.cos,np.sin):
        f=np.zeros_like(g.y0[0]);f[fine.rings]=er*(2*trig(2*g.u)/(len(fine.rings)*len(g.u)))[:,None]
        rows.append(fine.position_adjoint(f))
    fine.observables=np.asarray(rows)
    check(np.allclose(old.gauge,fine.gauge[:,kept],rtol=2e-13,atol=2e-11) and
          np.allclose(old.observables,fine.observables[:,kept],rtol=2e-13,atol=2e-11),'Different old pose or material amplitude')
    return fine,kept,added


def archive_matrix(folder,name,arr):
    rows=[]
    for start in range(0,len(arr),64):
        part=arr[start:start+64]
        name_i=name+'_'+str(start)
        rows.append(dict(start=start,stop=start+len(part),ref=preserve_arrays(folder,{name_i:part})[name_i]))
    return dict(shape=list(arr.shape),raw_sha256=raw(arr),parts=rows)


def restore_matrix(folder,record):
    a=np.empty(record['shape']);next_row=0
    for part in record['parts']:
        ref=part['ref'];file=folder/ref['path']
        check(part['start']==next_row and digest(file)==ref['npz_sha256'],'Different checkpoint block')
        with np.load(file,allow_pickle=False) as z:v=z['values'].copy()
        check(list(v.shape)==ref['shape'] and raw(v)==ref['raw_sha256'] and
              part['stop']-part['start']==len(v),'Changed checkpoint matrix rows')
        a[part['start']:part['stop']]=v;next_row=part['stop']
    check(next_row==len(a) and raw(a)==record['raw_sha256'],'Incomplete matrix checkpoint')
    return a


def natural_frame(old,fine,H0,A0,W0,kept,added,owner,folder,guard):
    from q151_ritz import D
    folder.mkdir(exist_ok=True,parents=True);progress=folder/'frame.json'
    top,bottom=(fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side==side))[:,None]) for side in (1,-1))
    measured=np.vstack((top,bottom[-1]));norm=np.linalg.norm(A0,axis=1)
    check(np.max(np.linalg.norm(measured[:,kept]-A0,axis=1)/norm)<2e-10,'Changed measured upper pose or lower yaw')
    A=measured.copy();A[:,kept]=A0
    w=np.zeros((fine.size,W0.shape[1]));w[kept]=W0
    rec=json.loads(progress.read_bytes()) if progress.exists() else dict(owner=owner,A=raw(A),chunks=[])
    check(rec['owner']==owner and rec['A']==raw(A),'This partial natural frame belongs to a different source')
    H=np.empty((fine.size,fine.size));H[np.ix_(kept,kept)]=H0
    column=0
    for block in rec['chunks']:
        begin,end=block['begin'],block['end']
        check(begin==column and end==min(begin+32,len(added)),'Incomplete natural-border chunk')
        arr=restore_matrix(folder,block['values']);check(arr.shape==(end-begin,fine.size),'Different natural actions')
        H[:,added[begin:end]]=arr.T;column=end
    action=fine.hessian_action(np.zeros(fine.size))
    while column<len(added):
        guard();end=min(column+32,len(added));block=np.empty((end-column,fine.size))
        for i in range(column,end):
            guard();v=np.zeros(fine.size);v[added[i]]=1.;block[i-column]=action(v)
        H[:,added[column:end]]=block.T
        rec['chunks'].append(dict(begin=column,end=end,values=archive_matrix(folder,'natural_'+str(column),block)))
        save(progress,rec);column=end
    B=H[np.ix_(added,added)];H[np.ix_(added,added)]=(B+B.T)*.5
    H[np.ix_(added,kept)]=H[np.ix_(kept,added)].T
    verification=[]
    for alpha in (.619,1.117):
        v=np.cos(alpha*(1+np.arange(fine.size)));v/=np.linalg.norm(v)
        actual=action(v);rel=float(np.linalg.norm(actual-H@v)/np.linalg.norm(actual))
        check(rel<2e-8,'Native natural action differs from the restored retained block and new columns');verification.append(rel)
    if 'added_allowed' in rec:new=restore_matrix(folder,rec['added_allowed'])
    else:
        lift,_,rank,_=lstsq(A0/norm[:,None],A[:,added]/norm[:,None],lapack_driver='gelsy')
        check(rank==7,'Lost a synchronous control');columns=np.zeros((fine.size,len(added)))
        columns[kept]=-lift;columns[added]=np.eye(len(added));metric=W0.T@(H0@W0)
        metric=(metric+metric.T)/2;cross=w.T@(H@columns)
        try:c=cho_solve(cho_factor(metric,check_finite=False),cross,check_finite=False);solver='Cholesky'
        except np.linalg.LinAlgError:
            ev,U=eigh(metric);floor=max(1e-10,1e-13*float(ev[-1]))
            check(ev[0]>=-1e-9*max(1.,ev[-1]),'Indefinite retained natural frame')
            c=U@((U.T@cross)/np.maximum(ev,floor)[:,None]);solver='symmetric solve with denominator floors'
        columns-=w@c
        metric=columns.T@(H@columns);ev,U=eigh((metric+metric.T)/2);floor=max(1e-10,1e-13*float(ev[-1]))
        check(np.isfinite(ev).all() and ev[0]>=-1e-9*max(1.,ev[-1]),'Indefinite new natural directions')
        new=(columns@U)/np.sqrt(np.maximum(ev,floor));rec['added_allowed']=archive_matrix(folder,'allowed',new)
        rec.update(retained_solve=solver,new_natural_eigenvalues=ev.tolist(),denominator_floor=floor)
    W=np.column_stack((w,new));res=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W)))
    check(W.shape==(3555,3548) and res<1e-7 and np.array_equal(W[kept,:2972],W0) and not np.any(W[added,:2972])
          and np.linalg.matrix_rank(new[added])==len(added),'Missing allowed directions or changed old tangent')
    fine._reference=H;rec.update(H0=raw(H),W=raw(W),constraint_inf=res,independent_actions=verification,
        old_coordinates=2979,new_coordinates=3555,old_allowed=2972,new_allowed=3548,literal_old_columns=True)
    save(progress,rec);return A,W,rec
