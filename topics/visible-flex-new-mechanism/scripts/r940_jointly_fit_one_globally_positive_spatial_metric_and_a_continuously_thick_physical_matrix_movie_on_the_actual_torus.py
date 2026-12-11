"""Jointly fit a smooth common tensor on the whole material torus and a second continuously thick physical matrix movie."""
import json
from pathlib import Path
import numpy as np
from flint import ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from scipy.sparse.linalg import lsqr

import genuine_all_knot_world_after_a_continuously_certified_affine_change as parent
from selected_covered_positive_post_affine_torus_for_integrable_spatial_fields import ID,ZIP

fit=parent.fit;DEN=2**25
OUT='new_positive_static_material_tensors_and_true_affine_worlds_on_the_continuously_covered_torus.json'
PAR='fixed_whole_torus_metric_and_the_second_exact_physical_matrix_field.npz'


def cubic(u):
    k=np.floor(u).astype(int);x=u-k
    w=np.stack(((1-x)**3,4-6*x*x+3*x**3,1+3*x+3*x*x-3*x**3,x**3),axis=-1)/6
    return k[:,None]+np.arange(-1,3),w


def material_basis(q,shape):
    nx,ny=shape;ix,a=cubic(q[:,0]*nx);iy,b=cubic(q[:,1]*ny)
    cols=((ix[:,:,None]%nx)*ny+iy[:,None,:]%ny).reshape(len(q),16)
    vals=(a[:,:,None]*b[:,None,:]).reshape(len(q),16)
    return csr_matrix((vals.ravel(),cols.ravel(),16*np.arange(len(q)+1)),shape=(len(q),nx*ny)),cols,vals


def pack(a):return np.stack((a[...,0,0],a[...,0,1],a[...,1,1]),axis=-1)


def unpack(v):return v[...,[[0,1],[1,2]]]


def directed_positive(ticks):
    for a,b,c in ticks:
        if int(a)<=0 or int(a)*int(c)<=int(b)**2:return False
    return True


def positive_seed(M,H):
    x=np.stack([lsqr(M,v,atol=1.e-11,btol=1.e-11,iter_lim=400)[0] for v in pack(H).T],axis=1)
    E,U=np.linalg.eigh(unpack(x));E=np.maximum(E,np.maximum(.01,.04*E[:,-1:]))
    y=(U*E[:,None,:])@U.swapaxes(1,2)
    return np.rint(DEN*pack(y)).astype(np.int64)


def main():
    ctx.prec=180;prev=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((prev/name).read_text())
    binding=read('bound_complete_physical_parent.json');pr=read(parent.OUT);covered=read(parent.cover.OUT)
    original=read(parent.parent.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or pr['selected'] is None or not covered['all_332_proved']:
        raise ArithmeticError('a genuinely accepted full-tube parent is required')
    rec=pr['iterations'][pr['selected']];ep=original['endpoint']
    model,view=parent.portable.load(prev/parent.cover.PAR);ts=model.ts
    with np.load(prev/parent.PAR) as z:
        if str(z['parent'])!=fit.digest(model.K) or str(z['tensor'])!=view['reference_sha']:
            raise ArithmeticError('different initial world or fixed metric')
        oldt=z['clock'].copy();atoms=z['atom'].copy();oldC=z['nonnegative_weights'].copy()
        cden=int(z['denominator']);beta=int(z['square_scale'])
    if beta/cden!=rec['initial_square'] or np.any(oldC[0]) or oldC.min()<0:raise ArithmeticError('invalid reopened affine path')
    mat=lambda t:np.eye(3)*beta/cden+sum(w*np.einsum('a,aij->ij',oldC[k]/cden,atoms) for k,w in parent.interpolate(t,oldt))
    oref=view['held_reference_tensor'];ow=np.linalg.inv(np.linalg.cholesky(oref))
    q=view['price_material'];knots=oldt
    tset=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,view['price_times'],view['geometry_times'],
                         (np.arange(172)+.483)/172,view['actual_hotspots'][:,0],knots])
    T=np.memmap('affine-registered-two-jets.bin',mode='w+',dtype='f8',shape=(len(tset),len(q),2,3))
    for i,t in enumerate(tset):T[i]=model.jets(float(t),q,model.state(float(t)),1)@np.linalg.cholesky(mat(float(t)))
    times=[parent.interpolate(float(t),knots) for t in tset];na=len(atoms);nc=len(knots)*na
    zero=np.zeros((len(knots),na),np.int64)
    allq=np.arange(len(q));alld=np.arange(len(tset));base_grid=np.zeros(2)
    S=dict(world=pr['world'],old_reference=view['reference_sha'],original_physical_step=pr['selected'],
           sites=len(q),times=len(tset),bounds=rec['bounds'],trials=[],selected=None,finished=False)
    def save():fit.report(o,OUT,S)
    def spectral(ww,G):
        Z=ww@G@ww.swapaxes(1,2);m=(Z[:,0,0]+Z[:,1,1])/2
        d=np.hypot((Z[:,0,0]-Z[:,1,1])/2,(Z[:,0,1]+Z[:,1,0])/2)
        return np.stack((1-m+d,m+d-1),axis=1),Z
    # One baseline on the identical 1416-station clock, including all original hot times.
    for i in alld:
        T0=T[i];v,_=spectral(ow,T0@T0.swapaxes(1,2));base_grid=np.maximum(base_grid,v.max(axis=0))
    S['old_world_on_old_fixed_g']=base_grid.tolist();save()
    best=max(base_grid)
    for shape in ((17,19),(29,31)):
        M,col,val=material_basis(q,shape);ns=M.shape[1];nt=nc+ns*3+1
        initial=positive_seed(M,oref);U=np.linalg.cholesky(unpack(initial/DEN))
        test_dates=np.unique(np.r_[alld[::5],[np.argmin(abs(tset-t)) for t in knots],alld[-1]])
        # Each true cut travels to its own connected material block and its time interval.
        sx=6;sy=7;bins=(q[:,0]*sx).astype(int)*sy+(q[:,1]*sy).astype(int)
        qr=np.unique(np.r_[allq[::5],[np.argmin(np.abs(q[:,0]-.75)+np.abs(q[:,1]-.15))]])
        def scan(C,B,dates,ids,mode):
            field=unpack(M@(B/DEN));W=np.linalg.inv(np.linalg.cholesky(field))
            P=np.eye(3)[None]+np.einsum('ka,aij->kij',C/DEN,atoms)
            peak=np.zeros((3,2));tags=np.zeros((3,2,3));active={}
            for j in dates:
                t=tset[j];j0=times[j][0][0];J=np.asarray(T[j])[ids];Wj=W[ids]
                A=sum(w*P[k] for k,w in times[j]);G=J@A@J.swapaxes(1,2)
                cost,Z=spectral(Wj,G)
                values=[cost]
                if mode=='whole':
                    values+=[spectral(Wj,J@J.swapaxes(1,2))[0],spectral(ow[ids],G)[0]]
                for vno,h in enumerate(values):
                    for side in (0,1):
                        i=int(np.argmax(h[:,side]));vv=float(h[i,side])
                        if vv>peak[vno,side]:peak[vno,side]=vv;tags[vno,side]=[t,*q[ids[i]]]
                for side in (0,1):
                    while_full=mode=='whole'
                    # In the full replay the global and material-block maxima both enter the next step.
                    scores=cost[:,side]
                    idx=np.argmax(scores)
                    probes=[(-1,idx)]
                    if not while_full or j%9==0:
                        for b0 in range(sx*sy):
                            ar=np.flatnonzero(bins[ids]==b0)
                            if len(ar):probes.append((b0,ar[np.argmax(scores[ar])]))
                    for b0,i in probes:
                        tag=(j0,b0,side);v=scores[i]
                        if tag not in active or v>active[tag][0]:
                            u=np.linalg.eigh(Z[i])[1][:,side]@Wj[i]
                            active[tag]=(float(v),int(j),int(ids[i]),side,u)
            return peak,tags,list(active.values())
        p0,loc,seedcuts=scan(zero,initial,alld,allq,'whole')
        S.setdefault('seeds',[]).append(dict(shape=shape,old_on_spline=p0[0].tolist()));save()
        start=min(float(max(p0[0])),float(max(base_grid)))
        base_ticks=initial.copy()
        for roundid in range(5):
            desired=max(.005,start-[.055,.035,.02,.012,.008][roundid])
            rows=[];rhs=[];wbase=unpack(base_ticks/DEN);U=np.linalg.cholesky(wbase)
            def add(cols,vals,b):
                rows.append(csr_matrix((vals,([0]*len(cols),cols)),shape=(1,nt)));rhs.append(float(b))
            for k in range(len(knots)):
                ix=np.arange(k*na,(k+1)*na)
                add(ix,np.ones(na),0 if k in (0,len(knots)-1) else .14)
            def cut(z):
                _,j,i,side,v=z;sg=1 if side==1 else -1
                fact=1+sg*desired;dv=v@T[j,i]
                d=np.einsum('i,aij,j->a',dv,atoms,dv)
                cs=[];vs=[]
                for k,w in times[j]:cs.extend((k*na+np.arange(na)).tolist());vs.extend((sg*w*d).tolist())
                # E contributes U E U^T to each physical-coordinate control matrix.
                zloc=np.einsum('i,nij->nj',v,U[col[i]])
                dw=np.stack((zloc[:,0]**2,2*zloc[:,0]*zloc[:,1],zloc[:,1]**2),axis=1)
                cs.extend((nc+3*col[i][:,None]+np.arange(3)).ravel().tolist())
                vs.extend((-sg*fact*val[i,:,None]*dw).ravel().tolist())
                b=float(v@np.einsum('n,nij->ij',val[i],wbase[col[i]])@v)
                scale=max(1.e-12,b)
                cs.append(nt-1);vs.append(-scale);add(cs,vs,sg*(fact*b-dv@dv))
            active=seedcuts;best_round=None
            for stage in range(3):
                for z in active:cut(z)
                bounds=[(0.,.14)]*nc+[(-.40,.40),(-.32,.32),(-.40,.40)]*ns+[(-.9,3.)]
                obj=np.zeros(nt);obj[-1]=1.;obj[:nc]=.000002
                sol=linprog(obj,A_ub=vstack(rows),b_ub=rhs,bounds=bounds,method='highs')
                if not sol.success:S['trials'].append(dict(shape=shape,round=roundid,stage=stage,solver=sol.message));save();break
                C=np.maximum(0,np.floor(DEN*sol.x[:nc].reshape(-1,na))).astype(np.int64)
                if C[0].any() or C[-1].any():raise ArithmeticError('changed either protected endpoint')
                Et=unpack(sol.x[nc:-1].reshape(ns,3))
                B=np.rint(DEN*pack(U@(np.eye(2)+Et)@U.swapaxes(1,2))).astype(np.int64)
                if not directed_positive(B):raise ArithmeticError('nonpositive material control after rounding')
                pp,l2,active=scan(C,B,test_dates,qr,'rough')
                S['trials'].append(dict(shape=shape,round=roundid,stage=stage,desired=desired,slack=float(sol.x[-1]),
                                        rough=pp[0].tolist(),positive_world_ticks=int(C.sum()),positive_tensor=True))
                i=len(S['trials'])-1;save()
                if best_round is None or max(pp[0])<best_round[0]:best_round=(float(max(pp[0])),i,C,B)
            if best_round is None:break
            _,i,C,B=best_round;pp,loc,active=scan(C,B,alld,allq,'whole')
            S['trials'][i].update(new_world_new_tensor=pp[0].tolist(),old_world_same_new_tensor=pp[1].tolist(),
                                           new_world_old_tensor=pp[2].tolist(),sites=loc.tolist())
            # Retain the exact two alternatives separately, including all original matrix coordinates.
            candidate=max(pp[0]);fixed_world=max(pp[1]);moving=candidate<fixed_world
            chosen=float(min(candidate,fixed_world))
            if chosen<best:
                best=chosen;S['selected']=i;S['selected_uses_second_world']=bool(moving)
                np.savez_compressed(o/PAR,shape=np.array(shape),metric_controls=B,second_world_coefficients=C if moving else zero,
                         knots=knots,denominator=DEN,atoms=atoms,first_world_coefficients=oldC,
                         first_world_knots=oldt,first_world_scale=beta,first_world_denominator=cden,
                         parent=pr['world'],old_tensor=view['reference_sha'])
            if max(pp[0])<start:
                start=float(max(pp[0]));base_ticks=B;seedcuts=active
            else:seedcuts=seedcuts+active
            save()
    S['finished']=True;save();print('one globally positive common tensor and a twice-affinely changed continuously covered torus',S,flush=True)


if __name__=='__main__':main()
