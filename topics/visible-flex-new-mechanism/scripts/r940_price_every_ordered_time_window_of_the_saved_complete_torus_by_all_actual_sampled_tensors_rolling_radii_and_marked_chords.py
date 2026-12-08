"""Price all ordered time windows of a single saved physical/material torus."""
import json,pathlib,os
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
import r940_eliminate_the_complete_free_common_torus_tensor_in_the_hyperbolic_plane_and_differentiate_the_actual_metric_radius as center

def mark_registration(nx,ny):
    # Use actual stored node IDs. The 16 by 4 subset of the 96 by 32
    # product layout is included in the larger set.
    x=np.arange(nx*ny).reshape(nx,ny)
    return np.unique(np.r_[x[::3,::4].ravel(),x[::6,::8].ravel(),x[1::6,2::8].ravel()])

def features(w):
    X=w[:,0];T=w[:,1:3];G=T@T.swapaxes(1,2)
    N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    H=np.einsum('pij,pj->pi',w[:,3:6],N)[:,[0,1,1,2]].reshape(-1,2,2)
    a=np.linalg.inv(np.linalg.cholesky(G))
    k=np.linalg.eigvalsh(a@H@a.swapaxes(1,2))
    costs=np.full(4,np.inf);ids=[None]*4
    fc=np.unravel_index(abs(k).argmax(),k.shape)
    costs[0]=1/float(abs(k[fc]));ids[0]=[int(fc[0]),int(fc[1])]
    nn=np.arange(len(X));size=192
    for start in range(0,len(X),size):
        jj=np.arange(start,min(len(X),start+size));D=X[jj,None,:]-X[None,:,:]
        ds=np.einsum('bpd,bpd->bp',D,D)
        p=np.einsum('bpd,bd->bp',D,N[jj]);q=np.einsum('bpd,pd->bp',D,N)
        good=jj[:,None]!=nn[None,:]
        nor=np.clip(2-2*N[jj]@N.T,0.,4.)
        for j,den in [(1,2*abs(p)),(2,np.sqrt((p+q)**2+ds*nor)+(p+q)),(3,np.sqrt((p+q)**2+ds*nor)-(p+q))]:
            r=np.full_like(ds,np.inf)
            np.divide(ds,den,out=r,where=good&(den>0))
            pos=np.unravel_index(r.argmin(),r.shape)
            if r[pos]<costs[j]:
                costs[j]=float(r[pos]);ids[j]=[int(jj[pos[0]]),int(pos[1])]
    hull=ConvexHull(X).vertices
    return G,costs,ids,float(pdist(X[hull]).max())

def log_pair(G):
    n,p=G.shape[:2];data=np.zeros((n,n));site=np.zeros((n,n),int)
    a=np.linalg.slogdet(G)[1]/2
    ng=G*np.exp(-a)[:,:,None,None]
    inv=np.linalg.inv(ng)
    for i in range(n-1):
        x=np.einsum('pij,tpji->tp',inv[i],ng[i+1:])/2
        v=abs(a[i+1:]-a[i])+np.arccosh(np.maximum(x,1.))
        pos=v.argmax(axis=1);r=v[np.arange(len(pos)),pos]
        data[i,i+1:]=data[i+1:,i]=r;site[i,i+1:]=site[i+1:,i]=pos
    return data,site

def main():
    path=os.environ.get('SOURCE_FILE','returned-torus-with-common-spd-and-active-harmonic-origin-controls.npz')
    d=np.load(next(pathlib.Path('.').rglob(path)));W=d['six'];hs=d['phase'];nt,nx,ny=W.shape[:3]
    ids=mark_registration(nx,ny)
    marks=[];foot=[];where=[];dia=[];gr=[]
    for j,w in enumerate(W.reshape(nt,nx*ny,6,3)):
        grad,rad,f,D=features(w)
        foot.append(rad);where.append(f);dia.append(D);gr.append(grad)
        marks.append(pdist(w[ids,0]))
    G=np.stack(gr);dia=np.asarray(dia);foot=np.asarray(foot);marks=np.stack(marks)
    lp,loc=log_pair(G);half=np.zeros_like(lp);sign=np.zeros_like(lp);pair=np.zeros((nt,nt,2),int)
    ij=np.triu_indices(len(ids),1)
    for i in range(nt-1):
        ch=marks[i+1:]-marks[i];j=np.argmax(abs(ch),axis=1);m=ch[np.arange(len(j)),j]
        half[i,i+1:]=half[i+1:,i]=abs(m)/2
        sign[i,i+1:]=np.sign(m);sign[i+1:,i]=-np.sign(m)
        pair[i,i+1:]=pair[i+1:,i]=ids[np.column_stack((ij[0][j],ij[1][j]))]
    rows=[];witness=[]
    for i in range(nt):
        for j in range(nt):
            if i==j:continue
            l,r=sorted((i,j));sl=slice(l,r+1)
            ix=np.unravel_index(lp[sl,sl].argmax(),(r-l+1,r-l+1))
            t1=l+ix[0];t2=l+ix[1];logr=lp[t1,t2]/2
            co=np.unravel_index(foot[sl].argmin(),foot[sl].shape)
            radius=foot[l+co[0],co[1]]
            rows.append((i,j,hs[i],hs[j],dia[i],dia[j],half[i,j],half[i,j]-.3*dia[i],
                abs(dia[j]-dia[i])/2,radius,radius-.1*dia[i],logr,np.tanh(logr)))
            witness.append((t1,t2,loc[t1,t2],pair[i,j,0],pair[i,j,1],l+co[0],co[1],*where[l+co[0]][co[1]]))
    tab=np.asarray(rows);wi=np.asarray(witness,int)
    def rec(k):return dict(zip(('start','end','start_time','end_time','initial_grid_diameter','terminal_grid_diameter','half_chord_change',
        'marked_surplus','half_diameter_difference','sampled_interval_radius','working_surplus','arbitrary_log_lower','arbitrary_relative_lower'),tab[k].tolist()),
        largest_tensor_pair=wi[k,:3].tolist(),marked_pair=wi[k,3:5].tolist(),smallest_radius_source=wi[k,5:].tolist())
    selected=[];comparison=[]
    for reserve,image_ratio in ((0.,0.),(.03,0.),(.10,0.),(.20,0.),(.03,.05),(.03,.10),(.10,.10)):
        ok=(tab[:,7]>reserve)&(tab[:,10]>0)&(tab[:,8]>np.maximum(.025,image_ratio*tab[:,4]))
        if np.any(ok):
            choices=np.flatnonzero(ok);k=int(choices[np.argmin(tab[choices,11])])
            comparison.append(dict(mark_reserve=reserve,minimum_image_diameter_half_difference_ratio=image_ratio,eligible=len(choices),best=rec(k)))
            if k not in selected:selected.append(k)
        else:comparison.append(dict(mark_reserve=reserve,minimum_image_diameter_half_difference_ratio=image_ratio,eligible=0))
    all_k=int(np.flatnonzero((tab[:,0]==0)&(tab[:,1]==nt-1))[0])
    if all_k not in selected:selected.append(all_k)
    target=[];defs=[]
    for k in selected:
        a,b=map(int,tab[k,:2]);l,r=sorted((a,b))
        dg=G[l:r+1].swapaxes(0,1)
        saved=[];low=[];peak=[];eps=[];grad=[]
        for p in range(0,len(dg),96):
            H,info=center.solve(dg[p:p+96])
            saved.append(H);low.append(info['unrestricted_log_lower']);peak.append(info['log_upper']);grad.append(info['grad_norm'])
            L=np.linalg.inv(np.linalg.cholesky(H))
            lam=np.linalg.eigvalsh(L[:,None]@dg[p:p+96]@L[:,None].swapaxes(-1,-2))
            eps.append(np.max(abs(lam/np.cosh(info['soft_value'])[:,None,None]-1.),axis=(1,2)))
        target.append(np.concatenate(saved))
        defs.append(dict(row=rec(k),fitted_any_target_log_lower=float(np.max(np.concatenate(low))),
            fitted_log_upper=float(np.max(np.concatenate(peak))),full_relative_balanced=float(np.max(np.concatenate(eps))),
            center_gradient_max=float(np.max(np.concatenate(grad)))))
    summary=dict(source=path,time_values=nt,spatial_labels=nx*ny,marked_stations=len(ids),ordered_windows=len(tab),
        full_interval=rec(all_k),best_per_mark_reserve=comparison,individual_common_targets=defs,
        finite_geometry_comparisons=int(nt*nx*ny*(nx*ny-1)//2))
    np.savez_compressed('all-ordered-physical-torus-windows-and-complete-fixed-label-tensor-prices.npz',
        table=tab,witness=wi,dense_time_pair_log=lp,time_pair_mark=loc,material_marks=ids,
        finite_source_radius=foot,fixed_label_common_targets=np.asarray(target),selected_ordered_rows=selected,phase=hs)
    with open('actual-all-time-window-comparison.json','w') as f:json.dump(summary,f)
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)
if __name__=='__main__':main()
