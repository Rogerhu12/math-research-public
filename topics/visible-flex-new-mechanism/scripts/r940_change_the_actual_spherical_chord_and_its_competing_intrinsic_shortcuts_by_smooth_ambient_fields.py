"""Alter the terminal world near an exhaustive chord witness and re-route its entire shortcut graph."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

import r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally as bank

old = bank.old
RADIUS = .70997645
CHAIN_RADIUS = .70537


def normalize(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def tangent_sample(model, t, directions, weights):
    x, jac, n, area = bank.frame(model, t, directions)
    raw = old.lat.loop.core.frames(directions)
    step = 3e-5
    cols = []
    for j in range(2):
        v = raw[:, :, j]
        plus = bank.frame(model, t, np.cos(step)*directions + np.sin(step)*v)[2]
        minus = bank.frame(model, t, np.cos(step)*directions - np.sin(step)*v)[2]
        cols.append((plus-minus)/(2*step))
    metric = jac.transpose(0,2,1) @ jac
    white = np.linalg.inv(np.linalg.cholesky(metric))
    form = jac.transpose(0,2,1) @ np.stack(cols,axis=2)
    shape = white @ ((form+form.transpose(0,2,1))/2) @ white.transpose(0,2,1)
    return x, n, weights*area, jac @ white.transpose(0,2,1), shape


def shortest(z, start, stop):
    edges = cKDTree(z).query_pairs(1.89*CHAIN_RADIUS, output_type='ndarray')
    i,j = edges.T
    l = np.linalg.norm(z[i]-z[j],axis=1)/(2*CHAIN_RADIUS)
    weight = 2*CHAIN_RADIUS*np.arcsin(l)
    graph = csr_matrix((np.r_[weight,weight],(np.r_[i,j],np.r_[j,i])), shape=(len(z),len(z)))
    dist, pred = dijkstra(graph,indices=int(start),return_predecessors=True)
    if not np.isfinite(dist[stop]):
        raise ValueError('disconnected terminal shortcut graph')
    path=[int(stop)]
    while path[-1] != start:
        path.append(int(pred[path[-1]]))
    return float(dist[stop]),np.asarray(path[::-1])


class WorldFields:
    def __init__(self, x, centers, width):
        delta=x[:,None,:]-centers[None,:,:]
        self.x=x
        self.delta=delta
        self.sigma=width
        self.value=np.exp(-np.sum(delta**2,axis=2)/(2*width**2))
        self.gradient=-self.value[:,:,None]*delta/width**2

    def raw(self, coeff, n):
        y=self.x+self.value@coeff
        J=np.eye(3)[None,:,:]+np.einsum('nki,kj->nji',self.gradient,coeff,optimize=True)
        invN=np.linalg.solve(J.transpose(0,2,1),n[:,:,None])[:,:,0]
        norm=np.linalg.norm(invN,axis=1)
        return y,J,invN/norm[:,None],norm

    def geometry(self, coeff, sample):
        _,n,A,T,S=sample
        y,J,N,norm=self.raw(coeff,n)
        area=A*np.linalg.det(J)*norm
        if np.min(area)<=0:
            raise ValueError('world map reversed')
        JT=J@T
        gram=JT.transpose(0,2,1)@JT
        weight=(N@coeff.T)*self.value
        xi=self.delta@T
        hess=np.einsum('nk,nki,nkj->nij',weight,xi,xi,optimize=True)/self.sigma**4
        hess-=np.sum(weight,axis=1)[:,None,None]*np.eye(2)/self.sigma**2
        new=S/norm[:,None,None]-hess
        wh=np.linalg.inv(np.linalg.cholesky(gram))
        k=np.linalg.eigvalsh(wh@new@wh.transpose(0,2,1))
        return y,N,area,k


def normalize_steiner(geometry, target):
    y,n,dA,k=geometry
    A=dA.sum()
    M=dA@k.mean(axis=1)
    DA=M*M-4*np.pi*A
    targetA,targetM=target
    if DA<=0:
        raise ValueError('invalid Steiner discriminant')
    scale=np.sqrt((targetM**2-4*np.pi*targetA)/DA)
    offset=(targetM/scale-M)/(4*np.pi)
    if np.min(1+offset*k)<.1:
        raise ValueError('singular parallel')
    curv=k/(scale*(1+offset*k))
    z=scale*(y+offset*n)
    focal=RADIUS*np.max(abs(curv),axis=1)
    support=np.sum(z*n,axis=1)-RADIUS
    return scale,offset,focal,support


def report(rows):
    c,dist,focal,support,scale,q,path,_,_=rows
    return dict(chord=c,shortcut_upper=dist,focal=float(focal.max()),support=float(support.min()),
                scale=scale,offset=q,links=len(path)-1)



def actual_cone_test(model, cfg, out):
    """Pointwise necessity and available gain for two true asymptotic covector squares."""
    directions,weight=old.lat.loop.joint.quad(cfg['cone_order'])
    clocks=np.linspace(0,1,cfg['cone_times'])
    G=[]; forms=[]
    for t in clocks:
        sample=tangent_sample(model,float(t),directions,weight)
        jac=bank.frame(model,float(t),directions)[1]
        g=jac.transpose(0,2,1)@jac
        L=np.linalg.cholesky(g)
        G.append(g); forms.append(L@sample[4]@L.transpose(0,2,1))
    base=np.linalg.inv(np.linalg.cholesky(G[0]))
    grams=base[None]@np.asarray(G)@base.transpose(0,2,1)[None]
    form=base[None]@np.asarray(forms)@base.transpose(0,2,1)[None]
    ang=np.arange(20)*np.pi/20
    rays=np.array([np.cos(ang),np.sin(ang)]).T
    Hr=np.column_stack([rays[:,0]**2,2*rays[:,0]*rays[:,1],rays[:,1]**2])
    samples=[]; coefficients=[]
    for p in range(len(directions)):
        tensors=grams[:,p,:,:]
        basis=np.zeros((len(clocks),2,2,2))
        hyper=np.zeros(len(clocks),bool)
        for i,B in enumerate(form[:,p]):
            val,e=np.linalg.eigh(B)
            if min(-val[0],val[1])<.01:
                continue
            hyper[i]=True
            for sign,j in [(-1,0),(1,1)]:
                v=e[:,1]*np.sqrt(val[1])+sign*e[:,0]*np.sqrt(-val[0])
                v=v/np.linalg.norm(v)
                basis[i,j]=np.outer(v,v)
        M=np.zeros((len(clocks)*len(rays),4+2*len(clocks)))
        rhs=[]
        for i,g in enumerate(tensors):
            sl=slice(i*len(rays),(i+1)*len(rays))
            M[sl,:3]=-Hr
            M[sl,4+2*i:6+2*i]=np.einsum('ri,jik,rk->rj',rays,basis[i],rays)
            rhs.extend(np.einsum('ri,ij,rj->r',rays,g,rays))
        M=np.vstack([M,-M]);M[:,3]=-1
        b=np.r_[-np.asarray(rhs),rhs]
        costs=[]; fits=[]
        for cap in cfg['cone_caps']:
            bounds=[(None,None)]*3+[(0,None)]+[(0,cap if hyper[i] else 0.) for i in range(len(clocks)) for j in range(2)]
            lp=linprog(np.eye(1,len(bounds),3)[0],A_ub=M,b_ub=b,bounds=bounds,method='highs')
            if not lp.success:raise RuntimeError(('pointwise true cone',p,lp.message))
            h=np.array([[lp.x[0],lp.x[1]],[lp.x[1],lp.x[2]]])
            if np.linalg.eigvalsh(h)[0]<=0:raise RuntimeError(('indefinite static center',p))
            c=lp.x[4:].reshape(len(clocks),2)
            diff=tensors+np.einsum('tj,tjab->tab',c,basis)-h[None]
            costs.append([lp.x[3],np.max(abs(np.linalg.eigvalsh(diff)))])
            fits.append(lp.x)
        samples.append([int(hyper.sum()),*np.ravel(costs)])
        coefficients.append(fits)
    samples=np.asarray(samples)
    w=weight/np.sum(weight)
    for j,cap in enumerate(cfg['cone_caps']):
        basecost=samples[:,2]
        this=samples[:,2+2*j]
        print('TRUE MULTI-POSE ASYMPTOTIC-SQUARE CONES',cap,'sites',len(w),'hyper sites',np.sum(samples[:,0]>0),
              'whole maximum',np.max(this),'weighted mean',w@this,'max gain',np.max(basecost-this),
              'material solid angle fraction above 1 percent gain',w@(this<.99*basecost),flush=True)
    np.savez_compressed(out/'simultaneous-actual-asymptotic-cones.npz',marks=directions,weights=weight,
                        times=clocks,grams=grams,secondforms=form,pointwise=samples,solutions=coefficients)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    model=old.Actual(root,cfg)
    actual_cone_test(model,cfg,out)
    saved=np.load(next(root.rglob('exhaustive-newly-matched-physical-sphere-chords.npz')))
    fine=saved['fine']
    # The no-allowance initial/terminal contraction rows in the actual saved fine audit.
    row=saved['audit'][0]
    if np.max(abs(row[:4]))>1e-10:
        raise ValueError('expected baseline exhaustive row')
    _,a,b,i,j,c0,lower0,_,_,_,_=row[4:15]
    a,b,i,j=map(int,(a,b,i,j))
    x0=bank.frame(model,0.,fine[[a,b]])[0]
    assert abs(np.linalg.norm(x0[1]-x0[0])-c0)<1e-9
    d,w=old.lat.loop.joint.quad(cfg['work_order'])
    work=tangent_sample(model,1.,d,w)
    x,n=bank.frame(model,1.,fine)[0:3:2]
    _,orig=shortest(x,i,j)
    centers=np.concatenate([x[[i,j]], x[orig[np.unique(np.linspace(1,len(orig)-2,5).round().astype(int))]]])
    centers=np.asarray([c for k,c in enumerate(centers) if k==0 or np.min(np.linalg.norm(c-centers[:k],axis=1))>.15])
    width=cfg['width']
    wf=WorldFields(work[0],centers,width); full=WorldFields(x,centers,width)
    target=(work[2].sum(),work[2]@np.trace(work[4],axis1=1,axis2=2)/2)
    def evaluate(coeff, path=None):
        scale,q,focal,support=normalize_steiner(wf.geometry(coeff,work),target)
        y,_,N,_=full.raw(coeff,n)
        z=scale*(y+q*N)
        c=np.linalg.norm(z[i]-z[j])
        if path is None:
            dist,path=shortest(z,i,j)
        else:
            h=np.linalg.norm(np.diff(z[path],axis=0),axis=1)/(2*CHAIN_RADIUS)
            dist=2*CHAIN_RADIUS*np.arcsin(np.clip(h,0,.999999)).sum()
        return c,dist,focal,support,scale,q,path,z,N
    def score(row):
        return min((c0-row[0])/2-.3*7.09976457,(row[1]-lower0-cfg['distance_reserve'])/2)
    C=np.zeros((len(centers),3)); rows=evaluate(C); accepted=[]
    print('RELEASED TRUE PAIR',a,b,i,j,c0,lower0,report(rows),score(rows),flush=True)
    trust=cfg['trust']
    for it in range(cfg['steps']):
        c,dist,fc,su,_,_,path,_,_=rows
        hi=np.argsort(-fc)[:cfg['contact_rows']];lo=np.argsort(su)[:16]
        def obs(v):
            return np.r_[(c0-v[0])/2-.3*7.09976457,(v[1]-lower0-cfg['distance_reserve'])/2,
                         1-v[2][hi],v[3][lo]]
        base=obs(rows)
        deriv=[]
        for index in range(C.size):
            inc=np.zeros_like(C);inc.ravel()[index]=2e-5
            deriv.append((obs(evaluate(C+inc,path))-obs(evaluate(C-inc,path)))/(4e-5))
        deriv=np.array(deriv).T
        Aub=np.column_stack([-deriv,np.r_[1.,1.,np.zeros(len(base)-2)]])
        targetvec=base.copy();targetvec[2:2+len(hi)]-=cfg['focus_reserve'];targetvec[2+len(hi):]-=.025
        result=linprog(np.r_[np.zeros(C.size),-1.],A_ub=Aub,b_ub=targetvec,
                       bounds=[(-trust,trust)]*C.size+[(None,None)],method='highs')
        if not result.success:
            print('TRUE CONTACT PROGRAM',it,result.message,flush=True)
            break
        step=result.x[:-1].reshape(C.shape)
        keep=None
        for ratio in [1,.5,.25,.125,.0625,.03125]:
            trial=C+ratio*step
            # Global, all-world invertibility margin for every intermediate ambient deformation.
            if np.linalg.norm(trial,axis=1).sum()*np.exp(-.5)/width>.84:
                continue
            try:
                new=evaluate(trial)
            except (ValueError,np.linalg.LinAlgError):
                continue
            if new[2].max()<1 and new[3].min()>.02 and score(new)>score(rows)+1e-7:
                if keep is None or score(new)>keep[0]:
                    keep=(score(new),trial,new,ratio)
        if keep is None:
            trust*=.5
            print('CONTRACTING TRUE WORLD TRUST',it,trust,flush=True)
            if trust<.0003:break
            continue
        _,C,rows,ratio=keep;accepted.append([it,ratio,score(rows),rows[0],rows[1],rows[2].max(),rows[3].min()])
        print('ACCEPTED TRUE RE-ROUTED WORLD',accepted[-1],flush=True)
        np.savez_compressed(out/'physical-shortcut-and-chord-correction.npz',coeff=C,centers=centers,
                            width=width,marks=fine[[a,b,i,j]],accepted=accepted,latest_path=rows[6])
    independent,ww=old.lat.loop.joint.quad(cfg['verify_order'])
    for t in np.linspace(0,1,cfg['audit_times']):
        sample=tangent_sample(model,float(t),independent,ww)
        fields=WorldFields(sample[0],centers,width)
        raw=fields.geometry(t*C,sample)
        goal=sample[2].sum(),sample[2]@np.trace(sample[4],axis1=1,axis2=2)/2
        s,q,focus,support=normalize_steiner(raw,goal)
        print('INDEPENDENT TRUE CHANGED PHYSICAL TIME',t,s,q,focus.max(),support.min(),flush=True)
        if t==1:
            # Add actual fresh sample directions while retaining all accepted endpoint marks.
            pathdirections=old.lat.loop.joint.sphere(cfg['audit_level'])[0]
            sites=np.vstack([fine[[a,b,i,j]],pathdirections[cKDTree(fine[[a,b,i,j]]).query(pathdirections)[0]>1e-7]])
            zz,_,nn,_=bank.frame(model,1.,sites)
            yy,_,NN,_=WorldFields(zz,centers,width).raw(C,nn)
            zz=s*(yy+q*NN)
            upper,ip=shortest(zz,2,3)
            orig_upper,_=shortest(bank.frame(model,1.,sites)[0],2,3)
            c=np.linalg.norm(zz[2]-zz[3]);amplitude=(c0-c)/2
            print('INDEPENDENT ENDPOINT AND ALL NEW SHORTCUTS',len(zz),c,amplitude,lower0,orig_upper,upper,
                  'margin',amplitude-.3*7.09976457,'window',upper-lower0,len(ip)-1,flush=True)
            np.savez_compressed(out/'physical-shortcut-and-chord-correction.npz',coeff=C,centers=centers,width=width,
                                marks=fine[[a,b,i,j]],accepted=accepted,audit=[s,q,focus.max(),support.min(),c,amplitude,lower0,orig_upper,upper],
                                path_directions=sites[ip])
if __name__=='__main__':
    main()
