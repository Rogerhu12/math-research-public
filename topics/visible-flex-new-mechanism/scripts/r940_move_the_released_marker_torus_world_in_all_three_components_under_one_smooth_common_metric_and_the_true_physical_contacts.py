"""Take a finite world and smooth common-metric step on an entire registered torus movie."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_change_both_actual_torus_endpoint_shapes_at_their_parabolic_curves_and_price_the_entire_negative_curvature_mass as data
import r940_fit_a_single_smooth_periodic_common_metric_to_the_registered_torus_with_positive_coefficients_and_full_matrix_cuts as smooth
WIDTH=1.13
def basis(w,field):
    centers,axes,normal,quadratic=field
    x=w[:,0];T=w[:,1:3];H=w[:,3:];cols=[]
    for p,e,n,square in zip(centers,axes,normal,quadratic):
        d=x-p;v=d@e;dv=T@e;hv=H@e;q=np.maximum(0,1-np.einsum('pi,pi->p',d,d)/WIDTH**2)
        dq=-2*np.einsum('pi,pji->pj',d,T)/WIDTH**2
        hq=-2*(np.einsum('pi,pji->pj',d,H)+np.einsum('pji,pji->pj',T[:,[0,0,1]],T[:,[0,1,1]]))/WIDTH**2
        g=q**5;dg=5*q[:,None]**4*dq;hg=5*q[:,None]**4*hq+20*q[:,None]**3*dq[:,[0,0,1]]*dq[:,[0,1,1]]
        if square:
            norm=.5*v*v;dval=v[:,None]*dv;hval=v[:,None]*hv+dv[:,[0,0,1]]*dv[:,[0,1,1]]
        else:norm=v;dval=dv;hval=hv
        val=np.column_stack((norm*g,dval*g[:,None]+norm[:,None]*dg,
          hval*g[:,None]+norm[:,None]*hg+dval[:,[0,0,1]]*dg[:,[0,1,1]]+dval[:,[0,1,1]]*dg[:,[0,0,1]]))
        cols.append(val[:,:,None]*n)
    return np.stack(cols,axis=-1)
def anchors(w,D,L):
    T=L@D@w[:,1:3];val,V=np.linalg.eigh(T@T.swapaxes(1,2))
    rate=abs(np.log(val)).max(1);_,N,_,_,k,ev=data.geometry(w)
    fields=[]
    for score,quad,count in ((rate,False,8),(abs(k).max(1),True,5)):
        picked=[]
        for i in np.argsort(-score):
            if all(np.linalg.norm(w[i,0]-w[j,0])>.73 for j in picked):picked.append(i)
            if len(picked)==count:break
        for i in picked:
            if quad:
                a=abs(k[i]).argmax();e=ev[i,a]@w[i,1:3];e/=np.linalg.norm(e);n=N[i]
            else:
                a=abs(np.log(val[i])).argmax();e=V[i,:,a]@T[i];e/=np.linalg.norm(e);n=e
            fields.append((w[i,0],e,n,quad))
    return [np.array(a) for a in zip(*fields)]
def adjacent(j,M):
    idx=j//3;u=(j%3)/3
    return [(idx,1.)] if u==0 else [(idx,1.-u),(idx+1,u)]
def sample_geometry(w):
    area,N,_,mu,k,v=data.geometry(w)
    # Exact pair query on this held finite layout. The reach price also
    # needs continuous-space/continuous-time certification in later work.
    x=w[:,0];focal=1/abs(k).max();radius=np.inf
    for i in range(0,len(w),96):
        d=x[None,:]-x[i:i+96,None];dd=np.einsum('pji,pji->pj',d,d);h=abs(np.einsum('pji,pi->pj',d,N[i:i+96]))
        with np.errstate(divide='ignore',invalid='ignore'):
            v=np.where((dd>1e-8)&(h>1e-16),dd/(2*h),np.inf)
        radius=min(radius,float(v.min()))
    return [float(focal),radius,data.diameter(x),float(np.linalg.norm(x[0]-x[1]))]
def main():
    a=np.load(next(Path('full-release').rglob('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')))
    if 'common_positive_log_cholesky' not in a:raise ArithmeticError('checkpoint only')
    W=a['world_six'];D=a['material_first'];z=a['material'];G=a['G'];ts=a['phase'];nt=len(W)
    if nt!=25:raise ArithmeticError('exact phase grid missing')
    L=smooth.explicit_whitener(z,a['common_positive_log_cholesky'],a['common_origin'])
    fields=[anchors(W[j],D[j],L) for j in range(0,25,3)]
    K=len(fields[0][0]);nw=9*K;nn=6*4;nv=nw+3*nn+1
    b=smooth.design(z,6,4).toarray();work=[];rhs=[];columns=[]
    def matrow(timecols,target,eta=0):
        nr=target.shape[0];out=np.zeros((nr,nv))
        for ids,V in timecols:out[:,ids]=V
        out[:,nw:nw+3*nn]=target;out[:,-1]=eta;return out
    geom0=[];peak0=0.;gradmark=[]
    for j,w in enumerate(W):
        p=adjacent(j,K);cs=[];idx=[]
        for key,v in p:
            cs.append(v*basis(w,fields[key]));idx.extend(range(key*K,(key+1)*K))
        C=np.concatenate(cs,axis=-1);cols=np.array(idx);columns.append((cols,C))
        T=L@D[j]@w[:,1:3];G=T@T.swapaxes(1,2);e,V=np.linalg.eigh(G);ell=np.log(e);peak0=max(peak0,float(abs(ell).max()))
        dt=np.einsum('pij,pjkl->pikl',L@D[j],C[:,1:3],optimize=True)
        for k in (0,1):
            for sign in (1,-1):
                ii=np.unique(np.r_[np.argsort(-sign*ell[:,k])[:60],0,1])
                v=V[ii,:,k];axis=np.einsum('pi,pij->pj',v,T[ii])
                dw=2*np.einsum('pd,pi,pidk->pk',axis,v,dt[ii],optimize=True)/e[ii,k,None]
                hh=np.column_stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2))
                H=-(b[ii,:,None]*hh[:,None,:]).reshape(len(ii),-1)
                work.append(matrow([(cols,sign*dw)],sign*H,-1));rhs.extend(-sign*ell[ii,k])
        _,_,k,dk=data.linear(w,C)
        for sig in (1,-1):
            q=(sig*k).ravel();inds=np.argsort(-q)[:120]
            Gk=sig*dk.reshape(-1,len(cols))[inds]
            work.append(matrow([(cols,Gk)],np.zeros((len(inds),3*nn))));rhs.extend(np.maximum(1/.95379-q[inds],0.)+.00002)
        ge=sample_geometry(w);geom0.append(ge)
        if j in (0,nt-1):
            d=w[0,0]-w[1,0];g=np.zeros(nv);g[cols]=d@(C[0,0]-C[1,0])/np.linalg.norm(d);gradmark.append(g)
    chol=np.zeros(nv);chol[-1]=1.;radii=np.array(geom0)
    gap0=radii[-1,3]-radii[0,3]
    dg=gradmark[-1]-gradmark[0];s=np.sign(gap0)
    work.append((-s*dg)[None]);rhs.append(max(0.,abs(gap0)-.6*radii[0,2]))
    lp=linprog(chol,A_ub=sparse.csr_matrix(np.vstack(work)),b_ub=rhs,bounds=[(-.045,.045)]*nw+[(-.11,.11)]*(3*nn)+[(0,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    dc=lp.x[:nw];dh=lp.x[nw:-1].reshape(nn,3)
    h=smooth.unpacked(b@dh);result=[];saved={}
    for alpha in (0.,1.,.5,.25,.125,.0625,.03125):
        # For all p the convex basis interpolates matrices E satisfying
        # ||E|| <= .22. Therefore I+alpha E remains a global SPD field.
        white=np.linalg.inv(np.linalg.cholesky(np.eye(2)+alpha*h))@L
        peak=0;geo=[];ww=[]
        for j,w in enumerate(W):
            ids,C=columns[j];Y=w+alpha*(C@dc[ids]);ww.append(Y)
            T=white@D[j]@Y[:,1:3];v=np.linalg.eigvalsh(T@T.swapaxes(1,2))
            peak=max(peak,float(abs(np.log(v)).max()));geo.append(sample_geometry(Y))
        ar=np.asarray(geo);d=ar[0,2];r=min(ar[:,:2].ravel());macro=abs(ar[-1,3]-ar[0,3])/2
        result.append(dict(step=alpha,peak=peak,rad=r,D0=d,macro=macro,relative_sampling_geometry=r-.1*d))
        if alpha>0 and peak<peak0 and r-.1*d>=min(0.,min(radii[:,:2].ravel())-.1*radii[0,2])-.000001 and macro>.3*d:
            saved.setdefault('accepted_step',alpha)
            if 'accepted_world' not in saved:saved.update(accepted_world=np.asarray(ww),accepted_common_correction=alpha*dh)
    for k,field in enumerate(fields):
        for j,x in enumerate(field):saved[f'world_fields_{k}_{j}']=x
    out=dict(time_count=nt,material_count=len(z),world_controls=nw,common_components=3*nn,rows=len(rhs),linear_log=float(lp.fun),parent_log=peak0,
             sampled=result,chosen=saved.get('accepted_step'))
    np.savez_compressed('joint-released-marker-torus-world-and-positive-metric-step.npz',**saved,raw_world_delta=dc,raw_common_delta=dh)
    Path('true-released-marker-world-and-common-metric-step.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
