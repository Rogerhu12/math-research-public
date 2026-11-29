"""Find the old native operands by exact keys and project measured physical support to a new input."""
import io,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha,unpack
from r888_actual_displaced_whole_closed_cap_search import grids
from r890_complete_support_world_and_target import Shape,SUPPORT,derivative_family,base_clock
from r888_displaced_oval_and_true_offset_cap import OFFSET,RISE,HALF
from numpy.polynomial.chebyshev import chebval


def read_parent(root):
    tag="r888";p=Path(root)/'originals';receipt=json.loads((p/(tag+'-receipt.json')).read_bytes())
    with zipfile.ZipFile(p/(tag+'.zip')) as z:
        full=json.loads(z.read(receipt['final_member']));st=json.loads(z.read(receipt['checkpoint_member']))
        keyset={n.split('/')[-1]:n for n in z.namelist() if n.endswith('.npz')}
        opt=json.loads(Path('topics/visible-flex-new-mechanism/computations/r888-displaced-asymmetric-oval-and-whole-shell-path-search-20261129.json').read_bytes())
        grid=grids(*opt["independent"][-1],True)
        q=np.asarray(st['q']);names=st['labs'];qkey=aid(q);rows=[];ids=[]
        for u in grid[0]:
            key=[names,qkey,float(u),aid(grid[1]),False]
            kind='entire_registered_world_and_three_Gram'
            tok=sha(raw([full['identity'],kind,key]))
            with np.load(io.BytesIO(z.read(keyset[tok+'.npz'])),allow_pickle=False) as npz:
                meta=json.loads(npz['meta'].tobytes());item=unpack(meta['value'],npz)
                if meta['id']!=tok or meta['key']!=key:raise ValueError("different measured old field")
            rows.append(item);ids.append(tok)
    return dict(six=np.stack([r['six'] for r in rows]),m_D=np.stack([r['m_D'] for r in rows]),
                rho_rows=grid[0],angles=grid[1],identity=full['identity'],paid_operand_ids=ids,
                old_full_parameters=q,old_frozen=st['frozen'],old_accepted=st['accepted'])


def project(old,labs):
    six=old['six'];X=six[:,0];N=np.cross(six[:,2],six[:,1])
    area=np.linalg.norm(N,axis=-1);N=N/area[...,None]
    b=X-OFFSET*N;dist=np.linalg.norm(N[...,:2],axis=-1)
    t=b[...,2]-HALF;keep=(dist>1.e-6)&(t>0)&(t<RISE)&(area>1e-10)
    t=t[keep];theta=np.arctan2(N[...,1][keep],N[...,0][keep]);measured=np.sum(
        b[...,:2][keep]*N[...,:2][keep],axis=-1)/dist[keep]
    lo=np.zeros_like(t);hi=np.ones_like(t)
    for j in range(55):
        mid=(lo+hi)/2
        a=RISE*(1-(1-mid)**3*(1+2*mid+3*mid**2))<t
        lo=np.where(a,mid,lo);hi=np.where(a,hi,mid)
    u=(lo+hi)/2;start=Shape([],[]).sampled(u,theta)['H']
    q=np.zeros(len(labs));idx=[i for i,lab in enumerate(labs) if lab[0] in SUPPORT]
    if not len(t):raise ValueError('old world supplied no usable physical normal angles')
    mat=[]
    for i in idx:
        family,k,j,par=labs[i];s=SUPPORT[family]
        z=np.maximum(0.,(u-s)/(1.-s))
        mode=chebval(2*z-1,[0.]*k+[1.])
        b0=.10*(3**12/2**8)*z**4*(1-z)**8*mode
        mat.append(b0*(np.sin(j*theta) if par else np.cos(j*theta)))
    mat=np.stack(mat,axis=-1);rhs=measured-start
    ridge=.025*np.sqrt(len(t))
    q[idx]=np.linalg.lstsq(np.vstack((mat,ridge*np.eye(len(idx)))),
                  np.r_[rhs,np.zeros(len(idx))],rcond=None)[0]
    absc=old['rho_rows'];m,D=old['m_D'].T
    S=np.r_[0.,np.cumsum(np.diff(absc)*(m[1:]+m[:-1])/2)]
    q[-1]=np.clip(5*np.log(S[-1]/.86),-1.,1.)
    idxD=[i for i,lab in enumerate(labs) if lab[0]=='log_radius']
    target=derivative_family(labs,q);coord=S/S[-1]
    base=np.log(target.values(coord*target.length)[0])
    shape=np.stack([.12*64*(coord*(1-coord))**3*chebval(2*coord-1,[0.]*labs[i][1]+[1.])
                    for i in idxD],axis=-1)
    q[idxD]=np.linalg.lstsq(np.vstack((shape,.05*np.eye(len(idxD)))),
                    np.r_[np.log(D)-base,np.zeros(len(idxD))],rcond=None)[0]
    q[idxD]=np.clip(q[idxD],-1.,1.)
    return dict(q=q,selected_indices=np.nonzero(keep),rejected_indices=np.nonzero(~keep),
                read_parameter_u=u,read_angle=theta,old_base_support=measured,residual_before=rhs,
                residual_after=rhs-mat@q[idx],old_sampled_length=S[-1],old_sampled_radii=D,old_ids=old['paid_operand_ids'],
                identified_with_old_frozen_metric=False)
