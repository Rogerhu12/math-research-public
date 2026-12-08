"""Restore both stationwise regular functions, integrate canonical Möbius charts and allocate real geometry budgets by disjoint reflection orbit."""
import gc
import json
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from moving_whole_parent import geometry,faces_check,unit
from refined_whole_parent import Fine,bad_world,deformation
from static_two_poles import symmetric_columns
from composed_static import ComposedStatic,restore_regular_part


def printrow(tag,data):
    print(tag,json.dumps(data),flush=True)
def local_guard(W,refraw,nref,r,d):
    a,b=W[:,1],W[:,2];raw=np.cross(a,b);norm=np.linalg.norm(raw,axis=1);n=raw/norm[:,None]
    n*=np.where(np.einsum('ij,ij->i',n,nref)>0,1.,-1.)[:,None]
    G00=np.sum(a*a,axis=1);G01=np.sum(a*b,axis=1);G11=np.sum(b*b,axis=1)
    B=np.einsum('ij,ikj->ik',n,W[:,3:]);det=norm**2
    h=(B[:,0]*G11+B[:,2]*G00-2*B[:,1]*G01)/det
    k=(B[:,0]*B[:,2]-B[:,1]*B[:,1])/det
    cur=.5*(abs(h)+np.sqrt(np.maximum(0,h*h-4*k)))
    x=W[:,0];ctr=x-r*n;dx=ctr.copy();dx[:,1]-=np.clip(ctr[:,1],-3.16,3.16)
    return np.array([min(np.sum(raw*refraw,axis=1)/np.linalg.norm(refraw,axis=1)**2),
        1-r*float(max(cur)),d-2*float(max(np.linalg.norm(x,axis=1))),
        d-2*r-2*float(max(np.linalg.norm(ctr,axis=1))),float(min(np.einsum('ij,ij->i',n,dx)))])
def build_groups(V,n0,blocks,r,d,maximum):
    tree=cKDTree(V[:,0]);seen=np.zeros(len(V),bool);total=np.zeros_like(V);records=[]
    for start in range(0,len(blocks),8):
        group=blocks[start:start+8]
        ids=np.unique(np.concatenate([np.asarray(tree.query_ball_point(c,R),int) for c,R,_,_ in group]))
        if np.any(seen[ids]):raise RuntimeError('Distinct reflection orbits overlap')
        seen[ids]=True
        orig=V[ids];direction=deformation(orig,group);r0=np.cross(orig[:,1],orig[:,2]);n=n0[ids]
        assert min(local_guard(orig,r0,n,r,d))>=-1e-10
        def valid(t):
            a=local_guard(orig+t*direction,r0,n,r,d)
            return bool(a[0]>0 and a[1]>=0 and np.all(a[2:4]>=-1e-11) and a[4]>0)
        low=0.;high=maximum
        if valid(high):low=high
        else:
            for _ in range(18):
                mid=(low+high)/2
                if valid(mid):low=mid
                else:high=mid
        use=.96*low;total[ids]+=use*direction
        records.append(dict(index=start//8,stations=len(ids),amplitude=use,source_work=-group[0][1]**2*group[0][3],guard=local_guard(orig+use*direction,r0,n,r,d).tolist()))
    return total,records

def make(world,base_shape,s,P,rr,aa,reg):
    S=Fine(world[:-2].reshape(base_shape),world[-2:],s,P,2,rr,aa)
    if reg is None:S.solve()
    else:restore_regular_part(S,reg,True)
    return S
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:
        base=z['world_six_global_rows'];pole=z['pole_six'];normal=z['world_normal'];s=z['material_s'].ravel();P=float(z['period']);face=z['F']
    shape=base.shape;V=np.concatenate([base.reshape(-1,6,3),pole]);nr,na=shape[:2]
    d=cfg['diameter'];r=.1*d+.001;bad=bad_world(base,pole,normal,d,r)
    pn=unit(np.cross(pole[:,1],pole[:,2]));pn*=np.where(pn[:,1]*pole[:,0,1]>0,1.,-1.)[:,None]
    N=np.vstack([normal.reshape(-1,3),pn]);L=cfg['order'];refs=[];baseJ=[];raw_positive=True
    for level,key in enumerate(cfg['registered_static_members']):
        with np.load(next(root.rglob(key))) as z:
            rr=z['material_rows'];aa=z['material_angle_ids'];reg=z['regular_complex_part'];old=z['raw_moments']
        S=make(V,shape,s,P,rr,aa,reg);m=ComposedStatic(S,L)
        baseJ.append(m.value);refs.append((rr,aa))
        printrow('RESTORED_EXACT_BASE_LOWER_AND_UPPER_REGULAR_FUNCTION',dict(grid=level,J=m.value,base_flips=m.base_flips,minimum_determinant=m.base_min,
            interior_round_scale=[m.minimum_scale,m.maximum_scale],changed_mode_norm=float(np.linalg.norm(m.moments-old))))
        raw_positive&=m.base_flips==0 and m.minimum_scale>0
        if level==0:
            grad=m.physical_gradient();cols,_=symmetric_columns(S.v,grad,bad,cfg['radii'])
            D,groups=build_groups(V,N,cols,r,d,cfg['maximum_orbit_step']);work=sum(g['amplitude']*g['source_work'] for g in groups)
            _,idx=cKDTree(V[:,0]).query(S.v);jvp=m.jvp(D[idx,0])
            if abs(jvp-work)>1e-9*max(1,abs(work)):raise ArithmeticError(('world gradient orbit work',work,jvp))
            printrow('WHOLE_MIRROR_ORBIT_PHYSICAL_BUDGETS',dict(groups=groups,work=work,jvp=jvp))
            ids=np.flatnonzero(np.any(D!=0,axis=(1,2)))
            np.savez_compressed(out/'all-disjoint-world-budget-directions-and-registered-gradient.npz',ids=ids,direction=D[ids],
                centers=np.stack([c for c,R,v,b in cols]),radii=np.array([R for c,R,v,b in cols]),vectors=np.stack([v for c,R,v,b in cols]),
                amplitudes=np.array([g['amplitude'] for g in groups]),world_gradient=grad,world_map=S.qraw,material_rows=rr,material_angles=aa)
        np.savez_compressed(out/f'composed-two-pole-static-base-{level}.npz',modes=m.moments,weighted_defect=m.value,regular_field=reg,base_chart=S.qraw,physical_vertices=S.v,faces=S.f,area=S.area,poles=[m.n,m.s],k=m.k,vp=S.vp,vt=S.vt,wn=m.wn,ws=m.ws)
        del m,S;gc.collect()
    history=[];eps=cfg['central_step'];fd=[]
    def evaluate(alpha,level):
        rr,aa=refs[level];W=V+alpha*D;S=make(W,shape,s,P,rr,aa,None);m=ComposedStatic(S,L)
        report=dict(alpha=alpha,grid=level,J=m.value,change=m.value-baseJ[level],raw_flips=m.base_flips,
                    min_mobius_scale=m.minimum_scale,max_mobius_scale=m.maximum_scale)
        return W,S,m,report
    for sign in [-1,1]:
        W,S,m,a=evaluate(sign*eps,0);fd.append(m.value);del W,S,m;gc.collect()
    diff=(fd[1]-fd[0])/(2*eps);relative=abs(diff-work)/max(abs(work),1e-13)
    printrow('COMPOSED_STATIC_PHYSICAL_ADJOINT_FD',dict(step=eps,predicted=work,measured=diff,relative=relative,actual_pair=fd))
    best=baseJ[1]
    for alpha in cfg['trusted_scales']:
        ok=raw_positive and relative<.003;res=[]
        for level in (0,1):
            W,S,m,a=evaluate(alpha,level)
            ok&=a['raw_flips']==0 and a['change']<0 and a['min_mobius_scale']>0
            if level==0:
                g=geometry(W[:-2].reshape(shape),W[-2:],normal,d,r);fc=faces_check(W[:-2].reshape(shape),W[-2:],normal,face)
                a.update(geometry=g,faces=fc)
                ok&=g['minimum_relative_focal']>=0 and g['max_point_diameter_bound']<=d+1e-9 and g['max_inner_diameter_bound']<=d+1e-9 and g['minimum_support_on_bare_part']>0 and fc['nonpositive']==0
            res.append(a)
            if level==1 and ok and m.value<best:
                best=m.value
                np.savez_compressed(out/'retained-new-static-physical-sphere-and-positive-composed-registration.npz',alpha=alpha,material_rows=refs[level][0],
                    material_angle_ids=refs[level][1],base_Q=S.qraw,moments=m.moments,poles=[m.n,m.s],k=m.k,wn=m.wn,ws=m.ws,
                    vt=S.vt,vp=S.vp,regular_field=S.reg,physical_vertices=S.v,faces=S.f)
            del W,S,m;gc.collect()
        row=dict(alpha=alpha,accepted=bool(ok),prices=res);history.append(row);printrow('TRUE_SEPARATE_ORBIT_COMPOSED_STEP',row)
        (out/'real-disjoint-geometry-and-composed-two-grid-static-shape-tests.json').write_text(json.dumps(dict(base=baseJ,work=work,FD=diff,trials=history),indent=2)+'\n')
if __name__=='__main__':main()
