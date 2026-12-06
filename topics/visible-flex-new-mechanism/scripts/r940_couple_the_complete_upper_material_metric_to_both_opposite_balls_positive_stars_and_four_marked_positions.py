"""Continue a fixed upper material metric with one director at each actual vertex.

One linear minimax subproblem prices the opposite balls on both sides, the
actual four marked positions, and the chosen sign of each positive material
star. All proposed steps return to the original subedge lengths. The directors
are unknowns on unit spheres; we measure their difference from incident
physical face normals and do not assume they are smooth surface normals.
"""
import argparse,json
from pathlib import Path
import numpy as np
import scipy.linalg as la
from scipy.optimize import linprog
from r940_continue_four_complete_registered_cap_meshes_in_their_edge_length_kernel_and_restore_every_material_subface import Cap,lengths
R=.94634

def unit(a):return a/np.maximum(lengths(a)[...,None],1e-30)
def bases(n):
    a=np.eye(3)[np.argmin(abs(n),axis=1)]
    e=unit(np.cross(n,a));return np.stack((e,np.cross(n,e)),axis=2)
def average_normal(x,f):
    cr=np.cross(x[f[:,1]]-x[f[:,0]],x[f[:,2]]-x[f[:,0]])
    y=np.zeros_like(x)
    for j in range(3):np.add.at(y,f[:,j],cr)
    return unit(y)
def read(path,physical):
    z=np.load(path);v=Cap.__new__(Cap)
    v.x0=z['x0'];v.nv=len(v.x0);v.edges=z['edges'];v.ll=z['lengths'];v.faces=z['faces'];v.wh=z['whitener']
    v.raw=z['ids'];v.tags=z['tags'];v.letters=z['marks']
    b=np.load(physical)
    if np.max(abs(b['x']-z['x']))>1e-13:raise ValueError('inconsistent marked cloud')
    return v,z['x'],b['positive_material_vertices']

def rows(cap,x,n,pos,weights):
    npts=len(x);i,j=np.triu_indices(npts,1);d=x[j]-x[i];sq=np.sum(d*d,axis=1);dN=n[j]-n[i]
    xmat=[];nmat=[];values=[];groups={}
    def append(r,ii,jj,gx,gi,gj,w,name):
        groups[name]=float(np.max(r,initial=-20))
        if not len(r):return
        # Keep the worst current constraint for every affected vertex and the
        # globally active rows, then audit every row again after the step.
        hot=set(np.argsort(r)[-min(80,len(r)):])
        for k in range(npts):
            a=np.flatnonzero((ii==k)|(jj==k))
            if len(a):hot.add(a[np.argmax(r[a])])
        h=np.array(sorted(hot));h=h[r[h]>-.12]
        if not len(h):return
        a=np.zeros((len(h),npts,3));b=np.zeros_like(a);ix=np.arange(len(h))
        a[ix,ii[h]]=-gx[h];a[ix,jj[h]]=gx[h];b[ix,ii[h]]=gi[h];b[ix,jj[h]]=gj[h]
        xmat.append(w*a.reshape(len(h),-1));nmat.append(w*b);values.append(w*r[h])
    for sign in (-1,1):
        # Exactly the polynomial excess divided by 4R, in length units.
        sN=n[i]+n[j];v=(R*R*np.sum(dN*dN,axis=1)+2*sign*R*np.sum(d*sN,axis=1)-sq)/(4*R)
        gx=sign*sN/2-d/(2*R);gi=-R*dN/2+sign*d/2;gj=R*dN/2+sign*d/2
        append(v,i,j,gx,gi,gj,weights[0],f'ball_{sign}')
    ci=[];cj=[]
    for a,b in cap.edges:
        if a in pos:ci.append(a);cj.append(b)
        if b in pos:ci.append(b);cj.append(a)
    a=np.array(ci,dtype=int);b=np.array(cj,dtype=int);d=x[b]-x[a]
    v=np.sum(n[a]*d,axis=1)
    append(v,a,b,n[a],d,np.zeros_like(d),weights[1],'positive_star')
    v,B=cap.control(x);xmat.append(B);nmat.append(np.zeros((3,npts,3)))
    values.append(v);groups['four_marks']=float(max(v))
    merit=max(weights[0]*max(groups['ball_-1'],groups['ball_1']),weights[1]*groups['positive_star'],groups['four_marks'])
    return np.vstack(xmat),np.concatenate(nmat),np.concatenate(values),groups,merit

def direction(cap,x,n,pos,weights,move):
    G,V,g,summary,merit=rows(cap,x,n,pos,weights);T=bases(n)
    if move:
        M,_=cap.matrix(x);u,s,vt=la.svd(M,full_matrices=True)
        rk=int(np.sum(s>2.e-9*s[0]));Z=vt[rk:].T
    else:Z=np.zeros((3*len(x),0))
    if not move:
        G,V,g=G[:-3],V[:-3],g[:-3]
    B=np.einsum('kij,ijl->kil',V,T).reshape(len(g),-1);a=np.column_stack((G@Z,B))
    m=a.shape[1];h=np.column_stack((a,-np.ones(len(g))))
    o=linprog(np.r_[np.zeros(m),1],A_ub=h,b_ub=-g,
        bounds=[(-.085,.085)]*Z.shape[1]+[(-.08,.08)]*(2*len(x))+[(None,None)],method='highs')
    if not o.success:raise ValueError(o.message)
    v=o.x[:-1];dx=(Z@v[:Z.shape[1]]).reshape(-1,3);dn=np.einsum('ijk,ik->ij',T,v[Z.shape[1]:].reshape(-1,2))
    return dx,dn,summary,merit,o.fun

def solve(path,physical,out,mode,weight):
    cap,post,pos=read(path,physical);pos=set(pos)
    x=post.copy() if mode=='post' else cap.x0.copy();n=average_normal(x,cap.faces);weights=(weight,weight*.7)
    label=path.name.split('-material-continued')[0]+'-'+mode+'-w'+str(weight)
    hist=[];best=(np.inf,x.copy(),n.copy())
    for k in range(34):
        move=k>=4
        dx,dn,stats,now,predict=direction(cap,x,n,pos,weights,move);got=False
        if move and now<best[0]:best=(now,x.copy(),n.copy())
        base_physics=max(stats['ball_-1'],stats['ball_1'],.7*stats['positive_star'])
        trials=[]
        for t in (1.,.45,.18,.06,.02,.006):
            y=cap.correct(x+t*dx) if move else x
            m=unit(n+t*dn);metric=cap.report(y)
            if metric['max_gram']>8e-7:
                trials.append([t,'metric',metric['max_gram']]);continue
            _,_,_,end,score=rows(cap,y,m,pos,weights)
            phys=max(end['ball_-1'],end['ball_1'],.7*end['positive_star'])
            actual=score if move else phys;start=now if move else base_physics
            trials.append([t,actual,phys,metric['max_gram']])
            if actual<start-1e-8:
                x,n=y,m;got=True;break
        hist.append(dict(step=k,moving=move,summary=stats,merit=now,prediction=predict,accepted=got,trials=trials))
        if not got and move:break
    _,_,_,stats,now=rows(cap,x,n,pos,weights)
    if now<best[0]:best=(now,x.copy(),n.copy())
    _,x,n=best;_,_,_,stats,now=rows(cap,x,n,pos,weights)
    metric=cap.report(x);face=unit(np.cross(x[cap.faces[:,1]]-x[cap.faces[:,0]],x[cap.faces[:,2]]-x[cap.faces[:,0]]))
    dots=np.clip(np.einsum('fij,fj->fi',n[cap.faces],face),-1,1)
    ans=dict(label=label,steps=len(hist),accepted=sum(h['accepted'] and h['moving'] for h in hist),initial=hist[0]['summary'],
        terminal=stats,merit=float(now),max_director_to_incident_face=float(np.max(np.arccos(dots))),
        rms_director_to_incident_face=float(np.sqrt(np.mean(np.arccos(dots)**2))),metric=metric)
    np.savez_compressed(out/(label+'-world-material-and-directors.npz'),x=x,n=n,faces=cap.faces,edges=cap.edges,
        lengths=cap.ll,marks=cap.letters,whitener=cap.wh,rawids=cap.raw,positive=np.array(sorted(pos)),source_x=cap.x0)
    (out/(label+'-minimax-and-step-history.json')).write_text(json.dumps(dict(result=ans,history=hist),indent=2))
    return ans

def main(args):
    args.out.mkdir(parents=True,exist_ok=True);rows=[]
    paths=sorted(args.input.rglob('*n16*-material-continued.npz'))
    if len(paths)!=3:raise ValueError(('actual three upper inputs',len(paths)))
    for p in paths:
        stem=p.name.split('-material-continued')[0];geom=next(args.input.rglob(stem+'-all-ordered-geometry.npz'))
        for mode,weight in [('original',3),('original',8),('post',3)]:
            try:a=solve(p,geom,args.out,mode,weight)
            except Exception as e:a=dict(label=stem+'-'+mode+'-'+str(weight),failure=repr(e))
            rows.append(a);print('COUPLED_REAL_CAP',json.dumps(a),flush=True)
            (args.out/'every-coupled-material-cap.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True);main(p.parse_args())
