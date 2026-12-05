"""Close a measured area discrepancy on the four middle spindle shapes with real curvature exchange rows."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_correct_the_measured_closed_spindle_area_with_two_independent_spatial_widths_and_a_positive_vertical_coordinate_inside_both_hard_collars as shape
first=shape.first
original_optimize=shape.optimize


def signed_rows(layout,C,ids,axis,F,rays):
    W=layout.W[:,ids];b=[v[ids] for v in layout.b]
    N=F['N'][ids];T=F['T'][ids];A=F['acc'][ids];inv=np.linalg.inv(F['G'][ids])
    v=rays[ids,:,axis];k=F['K'][ids,axis];Tv=np.einsum('ni,nid->nd',v,T)
    Avv=np.einsum('ni,nijd,nj->nd',v,A,v)
    rows=[]
    for direction in np.eye(len(C)):
        dw=shape.increment(W,b,direction)-W
        dT=dw[1:3].transpose(1,0,2);dAvv=dw[3]*v[:,0,None]**2+2*dw[4]*(v[:,0]*v[:,1])[:,None]+dw[5]*v[:,1,None]**2
        dN=-np.einsum('nid,nij,nj->nd',T,inv,np.einsum('nid,nd->ni',dT,N))
        dTv=np.einsum('ni,nid->nd',v,dT)
        rows.append(-np.sum(dN*Avv+N*dAvv,axis=1)-2*k*np.sum(Tv*dTv,axis=1))
    return np.sign(k)[:,None]*np.array(rows).T


def exchange(layouts,old,cols,ball,scale,op):
    sol,A,b,ar,error=original_optimize(layouts,old,cols,ball,scale,op)
    n=len(ar);m=n//3;box=[(-op['bound'],op['bound'])]*(2*m)+[(-op['height_bound'],op['height_bound'])]*m+[(0,1)]
    for iteration in range(5):
        if not sol.success:break
        C=sol.x[:-1]
        fac=shape.align(layouts,C,error,(1-scale)*error,op['bound']*1.2)
        if fac is None:break
        phase=C*fac;blocks=[];bounds=[]
        for lay in layouts:
            W=shape.increment(lay.W,lay.b,phase);N=shape.normals(lay.W[0],lay.f['N'],lay.b,phase)
            F,R,_=first.forms(W,N)
            cap=max(1/op['r'],abs(lay.f['K']).max())+op['curvature_room']
            for a in (0,1):
                gap=abs(F['K'][:,a])-cap
                ids=np.flatnonzero(gap>2e-5)
                if not len(ids):continue
                # Keep the most active point at each physical-height bin.
                bins=np.floor(F['X'][ids,2]/.006).astype(int)
                chosen=[ids[g][np.argmax(gap[ids[g]])] for g in (np.flatnonzero(bins==h) for h in np.unique(bins))]
                ids=np.asarray(sorted(chosen,key=lambda i:-gap[i])[:40])
                grad=signed_rows(lay,phase,ids,a,F,R)
                blocks.append(np.column_stack((fac*grad,np.zeros(len(ids)))))
                bounds.append(grad@phase-gap[ids]-.00015)
        if not blocks:break
        if iteration==4:break
        old_rows=len(A);A=np.vstack([A]+blocks);b=np.concatenate([b]+bounds)
        previous=sol
        updated=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,A_eq=np.r_[ar,0.][None],
                        b_eq=[-scale*error],bounds=box,method='highs-ds')
        print('REGISTERED_MIDDLE_AREA_EXCHANGE',scale,iteration,len(b)-old_rows,updated.message,flush=True)
        if not updated.success:
            sol=updated
            break
        sol=updated
    return sol,A,b,ar,error


def normalized_inputs(cfg,src,out):
    op=cfg['physical_area']
    for j in op['times']:
        hard=first.read(src,f'closed-shape-hard-{j}.npz')
        for k in (0,1):
            native=first.read(src,f'closed-shape-world-{j}-{k}.npz')
            d=first.read(src,f'actual-material-pullback-{j}-0-{k}.npz')
            if not all(np.array_equal(native[z],d[z]) for z in ('x','u','reference_G')):
                raise ArithmeticError('Different actual-metric material nodes')
            f,_,_=first.forms(d['W'],d['N']);a,_,_=first.forms(native['W'],native['N'])
            if max(np.max(abs(f[name]-d[name])) for name in ('G','II','K'))>2e-7:
                raise ArithmeticError('Inconsistent full material pullback on the saved mesh')
            sign=first.earlier.orientation(a)*first.earlier.orientation(f)
            d['N']=sign*d['N'];d['II']=sign*d['II'];d['K']=np.sort(sign*d['K'],axis=1)
            ref=first.read(src,f'facewise-new-reference-closed-0-{k}.npz')
            base=first.read(src,f'closed-shape-mesh-{j}-{k}.npz')
            waist=int(np.sum(abs(base['X'][:,2])<1e-13))
            if 192%waist:raise ValueError('Incompatible waist sampling')
            X,N,F,meta=first.earlier.middle.spectra.surface.build(d,hard,192,29,192//waist)
            M=first.earlier.middle.shape_mesh(X,N,F,dict(lower=ref['CR'],upper=ref['P1']),op['load_count'])
            name=f'middle-registered-source-{j}-{k}.npz';mesh=f'middle-registered-closed-{j}-{k}.npz'
            np.savez_compressed(out/name,**d);np.savez_compressed(out/mesh,**M)
            (src/name).symlink_to((out/name).resolve());(src/mesh).symlink_to((out/mesh).resolve())
            print('REGISTERED_MIDDLE_AREA_SOURCE',j,k,len(X),np.max(M['ratios']),sign,flush=True)


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4])
    normalized_inputs(cfg,src,out)
    shape.optimize=exchange
    shape.main(cfg,src,out)
