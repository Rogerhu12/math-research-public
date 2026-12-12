"""Change both physical spherical sections after matching all three intrinsic sides of their triangles."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import bmat, csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r940_remove_the_independent_focal_contacts_of_the_changed_three_mark_sphere_with_time_localized_world_fields as peakfit

fit=peakfit.fit;bank=fit.bank;mover=fit.mover
pairs=((0,1),(0,2),(1,2))


class Actual:
    def __init__(self,root,cfg):
        def get(name):return np.load(next(root.rglob(name)))
        self.first=get('physical-shortcut-and-chord-correction.npz')
        self.two=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
        self.peak=get('time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz')
        model=bank.old.Actual(root,cfg)
        self.parent=peakfit.Parent(model,self.first,self.two,self.peak['field_scales'])
        self.center=self.peak['centers'];self.width=float(self.peak['width'])
        self.norms={}

    def c(self,t):
        z=self.peak
        return z['directions']*(z['scalars']*np.exp(-.5*((t-z['time_centers'])/float(z['time_width']))**2))[:,None]

    def sec(self,t,order):
        key=(float(t),order)
        if key not in self.norms:
            ns=self.parent.normalizations(t,order);d,w=bank.old.lat.loop.joint.quad(order)
            S=self.parent.sample(t,d,w,ns);F=mover.WorldFields(S[0],self.center,self.width)
            target=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
            self.norms[key]=ns,mover.normalize_steiner(F.geometry(self.c(t),S),target)[:2]
        return self.norms[key]

    def points(self,t,d,sec):
        ns,sq=sec;x,n=self.parent.points(t,d,ns)
        F=mover.WorldFields(x,self.center,self.width);y,_,N,_=F.raw(self.c(t),n)
        return sq[0]*(y+sq[1]*N),N

    def sample(self,t,d,w,sec):
        ns,sq=sec;S=self.parent.sample(t,d,w,ns)
        return peakfit.parallel_layer(S,mover.WorldFields(S[0],self.center,self.width),self.c(t),sq)


def graph(x,r,cut):
    q=cKDTree(x).query_pairs(cut*r,output_type='ndarray');a,b=q.T
    cost=2*r*np.arcsin(np.linalg.norm(x[a]-x[b],axis=1)/(2*r))
    return csr_matrix((np.r_[cost,cost],(np.r_[a,b],np.r_[b,a])),shape=(len(x),len(x)))


def sides(x):
    return np.linalg.norm(x[:,None,:]-x[None,:,:],axis=2)


def centered_score(A,B,w):
    # Each row has the squared lengths for sides 01,02,12 in both physical worlds.
    # Symmetric Gram matrices are expressed in the anchored basis of the first two sides.
    a,b,z=A.T;c,d,y=B.T;m=(a+b-z)/2;n=(c+d-y)/2
    V=w[1]*(1-w[1]);W=w[2]*(1-w[2]);T=-w[1]*w[2]
    u=V*V*a+2*V*T*m+T*T*b
    v=T*T*a+2*T*W*m+W*W*b
    cross=V*T*a+(V*W+T*T)*m+T*W*b
    norm=u*c+2*cross*n+v*d
    prod=np.prod(w)*np.sqrt(np.maximum(0,(a*b-m*m)*(c*d-n*n)))
    E=V*(a+c)+2*T*(m+n)+W*(b+d)
    return np.sqrt(np.maximum(0,E-2*np.sqrt(np.maximum(0,norm+2*prod))))


def find_triangles(x0,x1,L0,L1,cfg):
    D0=sides(x0);D1=sides(x1);left,right=np.triu_indices(len(x0),1)
    len0=L0[left,right];len1=L1[left,right];c0=D0[left,right];c1=D1[left,right];anchors=[]
    for level in np.arange(cfg['min_length'],max(len0.max(),len1.max()),cfg['bin']):
        ti=np.flatnonzero(abs(len0-level)<cfg['bin']);tj=np.flatnonzero(abs(len1-level)<cfg['bin'])
        if not len(ti) or not len(tj):continue
        na=cfg['bin_extremes'];ki=ti[np.argsort(c0[ti])];kj=tj[np.argsort(c1[tj])]
        for ai,bj in [(ki[-na:],kj[:na]),(ki[:na],kj[-na:])]:
            ii,jj=np.meshgrid(ai,bj,indexing='ij')
            score=abs(c0[ii]-c1[jj])/2-cfg['penalty']*abs(len0[ii]-len1[jj])
            for k in np.argsort(-score.ravel())[:cfg['per_bin']]:
                I=int(ii.ravel()[k]);J=int(jj.ravel()[k])
                anchors.append((float(score.ravel()[k]),left[I],right[I],left[J],right[J]))
    anchors=sorted(set(anchors),reverse=True)
    triples=[];cache={}
    weights=[np.asarray(w) for w in cfg['weights']]
    for _,i,j,k,l0 in anchors[:cfg['anchors']]:
        for k,l in ((k,l0),(l0,k)):
            key=(k,l)
            if key not in cache:cache[key]=cKDTree(np.column_stack([L1[k],L1[l]]))
            target=np.column_stack([L0[i],L0[j]])
            _,matched=cache[key].query(target,k=cfg['third_neighbors'])
            h=np.repeat(np.arange(len(x0)),matched.shape[1]);m=matched.ravel()
            valid=(h!=i)&(h!=j)&(m!=k)&(m!=l)
            h=h[valid];m=m[valid]
            A=np.column_stack([np.full(len(h),D0[i,j]**2),D0[i,h]**2,D0[j,h]**2])
            B=np.column_stack([np.full(len(h),D1[k,l]**2),D1[k,m]**2,D1[l,m]**2])
            metric=np.maximum(abs(L0[i,j]-L1[k,l]),np.maximum(abs(L0[i,h]-L1[k,m]),abs(L0[j,h]-L1[l,m])))
            for w in weights:
                amp=centered_score(A,B,w)
                for penalty in cfg['search_penalties']:
                    v=amp-penalty*metric;z=int(np.argmax(v))
                    triples.append((float(v[z]),float(amp[z]),float(metric[z]),i,j,h[z],k,l,m[z],*w))
    triples=np.asarray(triples)
    # Independent scores preserve high amplitude and close joint metric matches.
    shortlist=[]
    for weight in cfg['search_penalties']:
        count=0
        for i in np.argsort(-(triples[:,1]-weight*triples[:,2])):
            a=triples[i]
            key=tuple(a[3:9].astype(int))
            if any(tuple(v[3:9].astype(int))==key for v in shortlist):continue
            shortlist.append(a);count+=1
            if count==cfg['short_per_penalty']:break
    return np.asarray(shortlist)


def path_values(x,chain,r):
    c=np.linalg.norm(np.diff(x[chain],axis=0),axis=1)/(2*r)
    if max(c)>=1:raise ArithmeticError('new true path has a long edge')
    return np.sum(2*r*np.arcsin(c))


def complete_routes(x,indices,r):
    return shortest_chains(graph(x,r,1.88),indices)


def shortest_chains(g,indices):
    D,P=dijkstra(g,indices=indices,return_predecessors=True)
    chains=[]
    for a,b in pairs:
        j=int(indices[b]);row=[j]
        while j!=indices[a]:
            j=int(P[a,j])
            if j<0:raise ArithmeticError('disconnected marked mesh')
            row.append(j)
        chains.append(np.asarray(row[::-1]))
    return np.asarray([D[i,indices[j]] for i,j in pairs]),chains


def move_the_three_labels(world,base_dirs,end,sec,sites,w,r,diam,cfg):
    # Separate each accepted angular choice from the old graph before measuring its
    # true physical shortest chains. This also handles initially coincident vertices.
    trees=[cKDTree(row[0]) for row in end]
    base_graphs=[graph(row[0],r,1.88) for row in end]
    def price(s):
        records=[]
        for i in range(2):
            x,n=world.points(float(i),s[i],sec[i])
            keep=cKDTree(s[i]).query(base_dirs)[0]>1e-8
            cloud=np.vstack([x,end[i][0][keep]])
            rr=[];cc=[];vv=[]
            for j,c in enumerate(x):
                ids=np.asarray(trees[i].query_ball_point(c,1.88*r),dtype=int)
                rr.extend([j]*len(ids));cc.extend(ids)
                vv.extend(2*r*np.arcsin(np.linalg.norm(end[i][0][ids]-c,axis=1)/(2*r)))
            links=csr_matrix((vv,(rr,cc)),shape=(3,len(keep)))
            base=base_graphs[i]
            if not keep.all():
                base=base[keep][:,keep];links=links[:,keep]
            g=bmat([[graph(x,r,1.88),links],[links.T,base]],format='csr')
            lengths,pp=shortest_chains(g,[0,1,2])
            records.append((lengths,x,[cloud[q][1:-1] for q in pp]))
        return records
    def score(ev):
        L=np.asarray([q[0] for q in ev]);amp=fit.procrustes(ev[0][1],ev[1][1],w).min()
        return max(max(abs(L[0]-L[1])),.3*diam+cfg['macro_reserve']-amp)
    cur=price(sites);history=[]
    for it in range(cfg['label_steps']):
        frames=[]
        for si in sites:
            e=np.eye(3)[np.argmin(abs(si),axis=1)]
            e=e-si*np.sum(e*si,axis=1)[:,None]
            e/=np.linalg.norm(e,axis=1)[:,None]
            frames.append(np.stack([e,np.cross(si,e)],axis=2))
        directions=[]
        for i in range(2):
            T=[]
            for j in range(2):
                tang=frames[i][:,:,j];eta=2e-5
                xp=world.points(float(i),np.cos(eta)*sites[i]+np.sin(eta)*tang,sec[i])[0]
                xm=world.points(float(i),np.cos(eta)*sites[i]-np.sin(eta)*tang,sec[i])[0]
                T.append((xp-xm)/(2*eta))
            directions.append(np.stack(T,axis=2))
        def held(z):
            xx=[cur[i][1]+np.einsum('nij,nj->ni',directions[i],z[i]) for i in range(2)]
            lengths=[]
            for i in range(2):
                c=[]
                for e,(a,b) in enumerate(pairs):
                    line=np.vstack([xx[i][a],cur[i][2][e],xx[i][b]])
                    edges=np.linalg.norm(np.diff(line,axis=0),axis=1)/(2*r)
                    if max(edges)>=1:raise ArithmeticError('held label differential')
                    c.append(np.sum(2*r*np.arcsin(edges)))
                lengths.append(np.array(c))
            amp=fit.procrustes(*xx,w).min()
            return np.r_[lengths[1]-lengths[0],lengths[0]-lengths[1],.3*diam+cfg['macro_reserve']-amp]
        z0=np.zeros((2,3,2));v=held(z0);jac=[]
        for j in range(z0.size):
            q=z0.copy();q.ravel()[j]=1e-6
            jac.append((held(q)-held(-q))/2e-6)
        lp=linprog(np.r_[np.zeros(z0.size),1],A_ub=np.column_stack([np.array(jac).T,-np.ones(7)]),
                   b_ub=-v,bounds=[(-cfg['label_trust'],cfg['label_trust'])]*z0.size+[(None,None)],method='highs')
        if not lp.success:break
        best=None
        for ratio in (1.,.5,.25,.125):
            d=lp.x[:-1].reshape(2,3,2)*ratio
            s=np.asarray([sites[i]+np.einsum('nij,nj->ni',frames[i],d[i]) for i in range(2)])
            s/=np.linalg.norm(s,axis=2)[:,:,None]
            ev=price(s)
            if score(ev)<score(cur)-2e-6 and (best is None or score(ev)<best[0]):best=score(ev),s,ev,ratio
        if best is None:break
        val,sites,cur,ratio=best;history.append([it,val,ratio])
        print('CHANGED ALL SIX TRUE MATERIAL DIRECTIONS',it,val,ratio,[q[0].tolist() for q in cur],
              fit.procrustes(cur[0][1],cur[1][1],w),flush=True)
    return sites,history


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    world=Actual(root,cfg);coarse=bank.old.lat.loop.joint.sphere(cfg['coarse'])[0]
    dense=bank.old.lat.loop.joint.sphere(cfg['fine'])[0]
    dirs=np.vstack([coarse,dense[cKDTree(coarse).query(dense)[0]>1e-7]])
    sec=[world.sec(float(i),cfg['norm_order']) for i in (0,1)]
    end=[world.points(float(i),dirs,sec[i]) for i in (0,1)]
    a,b=fit.farthest(end[0][0]);D=np.linalg.norm(end[0][0][a]-end[0][0][b]);r=D/10
    n=len(coarse);tables=[]
    for x,N in end:
        g=graph(x,r,cfg['graph_cut'])
        L=dijkstra(g,indices=np.arange(n))[:,:n]
        if not np.all(np.isfinite(L)):raise ArithmeticError('unconnected dense distance graph')
        tables.append(L)
    rows=find_triangles(end[0][0][:n],end[1][0][:n],*tables,cfg)
    print('COMPLETE INTRINSIC TRIANGLE SCREEN',len(rows),n,len(dirs),'best per penalty',
          [rows[np.argmax(rows[:,1]-w*rows[:,2])].tolist() for w in cfg['search_penalties']],flush=True)
    priority=[]
    for rr in rows:
        tags=rr[3:9].astype(int).reshape(2,3);w=rr[9:12]
        amp=fit.procrustes(end[0][0][tags[0]],end[1][0][tags[1]],w).min()
        if abs(amp-rr[1])>2e-7:raise ValueError(('triangle invariant',amp,rr))
        G=[]
        for i in range(2):G.append(np.array([tables[i][tags[i][a],tags[i][b]] for a,b in pairs]))
        cost=max(abs(G[1]-G[0]))
        priority.append(min(amp-.3*D,cfg['max_mismatch']-cost))
    use=rows[np.argmax(priority)];tags=use[3:9].astype(int).reshape(2,3);ww=use[9:12];sites=coarse[tags]
    old_coarse_labels=tags.copy()
    sites,label_history=move_the_three_labels(world,dirs,end,sec,sites,ww,r,D,cfg)
    selected,inv=np.unique(sites.reshape(-1,3),axis=0,return_inverse=True)
    keep=cKDTree(selected).query(dirs)[0]>1e-8
    dirs=np.vstack([selected,dirs[keep]])
    end=[(np.vstack([sx,x[keep]]),np.vstack([sn,n0[keep]])) for i,(x,n0) in enumerate(end)
         for sx,sn in [world.points(float(i),selected,sec[i])]]
    tags=inv.reshape(2,3)
    coll=[];pre=[];nodes=[]
    for i in range(2):
        lengths,chains=complete_routes(end[i][0],tags[i],r)
        nc=np.concatenate((tags[i],*chains));x=end[i][0][nc];N=end[i][1][nc]
        idx=np.cumsum([3]+[len(s) for s in chains]);pp=[np.arange(idx[z],idx[z+1]) for z in range(3)]
        coll.append((x,N,pp));pre.append(lengths);nodes.append(dirs[nc])
    print('ACTUAL SELECTED THREE SIDES AND MATERIALS',tags.tolist(),ww,pre,flush=True)
    # A separate Gaussian world response is centered on each actual middle part of
    # each competing material route. All direction coefficients are allowed at both endpoints.
    ctr=[];vec=[]
    for i in range(2):
        x,N,pp=coll[i];cent=[];nv=[]
        for path in pp:
            for t in cfg['route_fractions']:
                j=path[int(round(t*(len(path)-1)))];cent.append(x[j]);nv.append(N[j])
        ctr.append(np.asarray(cent));vec.append(np.asarray(nv))
    centers=np.concatenate(ctr);vdir=np.concatenate(vec);half=len(ctr[0]);size=len(centers)
    times=np.linspace(0,1,cfg['work_times']);d,weights0=bank.old.lat.loop.joint.quad(cfg['work_order'])
    states=[]
    for t in times:
        S=world.sample(t,d,weights0,world.sec(t,cfg['norm_order']))
        M=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
        states.append((S,mover.WorldFields(S[0],centers,cfg['width']),M))
    endworld=[mover.WorldFields(x,centers,cfg['width']) for x,N in end]
    cloud=[mover.WorldFields(row[0],centers,cfg['width']) for row in coll]
    def coeff(h,t):
        return vdir*(h*np.r_[(1-t)*np.ones(half),t*np.ones(half)])[:,None]
    def measure(h,new=False):
        focus=[];flow=[];norm=[]
        for t,(S,F,M) in zip(times,states):
            K,Q,sq=peakfit.shape_response(S,F,coeff(h,t),M)
            focus.extend(abs(K).max(axis=1));flow.extend(Q);norm.append(sq)
        X=[peakfit.material_price(end[i],endworld[i],coeff(h,float(i)),norm[-1 if i else 0]) for i in range(2)]
        j,k=fit.farthest(X[0][0]);D=np.linalg.norm(X[0][0][j]-X[0][0][k]);r=D/10
        amp=fit.procrustes(X[0][0][tags[0]],X[1][0][tags[1]],ww).min()
        L=[];used=[]
        for i in range(2):
            if new:
                l,routes=complete_routes(X[i][0],tags[i],r);L.append(l);used.append(routes)
            else:
                x,N,pp=coll[i];Y,_=peakfit.material_price((x,N),cloud[i],coeff(h,float(i)),norm[-1 if i else 0])
                L.append(np.array([path_values(Y,p,r) for p in pp]))
        return np.asarray(L),np.asarray(focus)*r,np.asarray(flow)-r,amp-.3*D,D,amp,norm,used
    h=np.zeros(size);cur=measure(h);history=[]
    for it in range(cfg['steps']):
        hi=np.argsort(-cur[1])[:cfg['num_focal']];lo=np.argsort(cur[2])[:10]
        def observ(q):return np.r_[q[0][1]-q[0][0],-(q[0][1]-q[0][0]),-q[3],q[1][hi],-q[2][lo]]
        raw=observ(cur);J=[]
        for j in range(size):
            delta=np.zeros(size);delta[j]=1e-5
            J.append((observ(measure(h+delta))-raw)/1e-5)
        J=np.asarray(J).T
        M=np.column_stack([J,np.r_[-np.ones(7),np.zeros(len(hi)+len(lo))]])
        B=np.r_[np.zeros(6),-cfg['macro_reserve'],cfg['focal_ceiling']*np.ones(len(hi)),-.06*np.ones(len(lo))]-raw
        lp=linprog(np.r_[np.zeros(size),1],A_ub=M,b_ub=B,
                   bounds=[(max(-cfg['trust'],-cfg['total']-z),min(cfg['trust'],cfg['total']-z)) for z in h]+[(None,None)],method='highs')
        if not lp.success:break
        def score(q):return max(max(abs(q[0][1]-q[0][0])),cfg['macro_reserve']-q[3])
        best=None
        for a in (1.,.5,.25,.125):
            z=h+a*lp.x[:-1];v=measure(z,True)
            if v[1].max()>cfg['focal_ceiling'] or v[2].min()<.06:continue
            if score(v)<score(cur)-1e-6 and (best is None or score(v)<best[0]):best=(score(v),z,v,a)
        if best is None:break
        _,h,v,a=best
        for i,pp in enumerate(v[-1]):
            idx=np.concatenate((tags[i],*pp));oldx,N=end[i]
            lengths=np.cumsum([3]+[len(e) for e in pp]);indices=[np.arange(lengths[j],lengths[j+1]) for j in range(3)]
            coll[i]=(oldx[idx],N[idx],indices);cloud[i]=mover.WorldFields(oldx[idx],centers,cfg['width']);nodes[i]=dirs[idx]
        cur=measure(h);history.append([it,a,cur[3],max(abs(cur[0][1]-cur[0][0])),cur[1].max(),cur[2].min()])
        print('ACCEPTED FULL THREE-DISTANCE PHYSICAL SHAPE',history[-1],cur[0],flush=True)
    def full_signature(clouds,radius):
        values=[]
        for i,x in enumerate(clouds):
            distances=dijkstra(graph(x,radius,1.88),indices=tags[i])
            values.append(distances.T)
        errors=[]
        for i in (0,1):
            error,_=cKDTree(values[1-i]).query(values[i])
            errors.append([float(error.max()),float(np.quantile(error,.95)),float(np.mean(error**2)**.5)])
        return np.asarray(values),np.asarray(errors)
    baseline_graph_values,baseline_signature=full_signature([q[0] for q in end],r)
    audit=[];newside=[];final_world=[];df,wf=bank.old.lat.loop.joint.quad(cfg['audit_order'])
    for t in np.linspace(0,1,cfg['audit_times']):
        ns=world.sec(t,cfg['audit_order']);S=world.sample(t,df,wf,ns)
        M=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
        K,Q,sq=peakfit.shape_response(S,mover.WorldFields(S[0],centers,cfg['width']),coeff(h,t),M)
        if t in (0,1):
            i=int(t);old,N=world.points(t,dirs,ns);X,NewN=peakfit.material_price((old,N),mover.WorldFields(old,centers,cfg['width']),coeff(h,t),sq)
            j,k=fit.farthest(X)
            if i==0:D=np.linalg.norm(X[j]-X[k]);r=D/10
            lengths,used=complete_routes(X,tags[i],r);newside.append((lengths,X[tags[i]],used));final_world.append(X)
        audit.append([t,r*K.min(),r*K.max(),Q.min()-r,*sq,*ns[0][0],*ns[0][1],*ns[1]])
    amp=fit.procrustes(newside[0][1],newside[1][1],ww)
    print('INDEPENDENT ALL THREE RESELECTED SIDE LENGTHS',D,amp,amp-.3*D,newside[0][0],newside[1][0],
          'differences',newside[1][0]-newside[0][0],'true whole extrema',np.asarray(audit)[:,1:4].min(axis=0),np.asarray(audit)[:,1:4].max(axis=0),flush=True)
    final_values,final_signature=full_signature(final_world,r)
    print('FULL SAMPLED LANDMARK DISTANCE IMAGES: maximum, percentile 95, root mean square in both directions',
          baseline_signature.tolist(),final_signature.tolist(),flush=True)
    routes={'path_'+str(i)+'_'+str(e):dirs[z] for i,(_,_,pp) in enumerate(newside) for e,z in enumerate(pp)}
    np.savez_compressed(out/'actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz',
                     scalars=h,directions=vdir,centers=centers,width=cfg['width'],split=half,marks=sites,weights=ww,
                     initial_diameter=D,amplitudes=amp,side_lengths=[row[0] for row in newside],profiles=audit,
                     graph_directions=dirs,distance_signature=final_values,baseline_distance_signature=baseline_graph_values,
                     last_signature_price=final_signature,baseline_signature_price=baseline_signature,
                     old_labels=old_coarse_labels,old_scans=rows,old_side_lengths=pre,steps=history,label_steps=label_history,**routes)
if __name__=='__main__':main()
