"""Move both complete cap interiors against the same marked annulus on one material triangulation."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr,spsolve
from scipy.spatial import cKDTree
import r940_build_an_entire_nonuniform_initial_cap_on_the_certified_annulus_and_price_its_fixed_metric_against_the_terminal_marked_distances as prior
g=prior.g
p=g.parent
H=1.22
R=1.0
def edges(tri):
    return np.unique(np.sort(np.vstack((tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]])),axis=1),axis=0)
def raw(l,y,b):
    X=b.eval(l,y)[0]
    mask=l>g.LH
    if np.any(mask):
        by,f,q=p.new_transverse(y[mask],b.lam);s=l[mask]-g.LH
        phi=2*np.arcsin(b.h);V=np.array([b.h/b.lam-p.P*np.cos(phi),0.,b.c/b.lam+p.P*np.sin(phi)])
        coeff=(1-prior.smooth(s/1.5))[:,None]*(V*g.M)+(1-prior.smooth((2*g.H-s)/1.5))[:,None]*V
        X[mask]=b.eval(l[mask],s*0)[0]+by[:,None]*np.array([0.,1.,0.])+f[:,None]*coeff
    return X
def base_top_graph(poly,tri,newpoly):
    k=len(newpoly);n=len(poly)
    edge=edges(tri);wt=1/np.maximum(1e-8,np.linalg.norm(poly[edge[:,0]]-poly[edge[:,1]],axis=1))
    a,b=edge.T
    L=sparse.coo_matrix((np.r_[wt,wt,-wt,-wt],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(n,n)).tocsr()
    diff=newpoly-poly[:k]
    return poly+np.vstack((diff,spsolve(L[k:,k:],-L[k:,:k]@diff)))
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def orient(a,b,c):return det(sub(b,a),sub(c,a))
def ear(P):
    # Every triangle is built in this state's actual planar cap polygon.
    k=len(P);loop=list(range(k));out=[];area=sum(det(x,y) for x,y in zip(P,np.roll(P,-1,axis=0)))/2
    if area<0:loop=loop[::-1]
    while len(loop)>3:
        best=None
        for i,b in enumerate(loop):
            a=loop[i-1];c=loop[(i+1)%len(loop)];z=orient(P[a],P[b],P[c])
            if z<1e-12:continue
            rest=np.array([u for u in loop if u not in (a,b,c)],int)
            X=P[rest];ok=np.ones(len(X),bool)
            for x,y in [(a,b),(b,c),(c,a)]:
                D=P[y]-P[x];Q=X-P[x];ok&=D[0]*Q[:,1]-D[1]*Q[:,0]>=-1e-11
            if np.any(ok):continue
            # Avoid long skinny ears whenever another admissible triangle exists.
            score=z/sum(np.sum((P[x]-P[y])**2) for x,y in [(a,b),(b,c),(c,a)])
            if best is None or score>best[0]:best=(score,i,a,b,c)
        if best is None:raise ValueError(('actual simple polygon ear clipping stuck',len(loop),area))
        _,i,a,b,c=best;out.append((a,b,c));loop.pop(i)
    out.append(tuple(loop));T=np.array(out,int)
    aa=np.array([orient(*P[t])/2 for t in T])
    assert aa.min()>5e-13 and abs(aa.sum()-abs(area))<1e-8,(aa.min(),area)
    return T
def overlay(polys):
    from fractions import Fraction as Q
    from functools import cmp_to_key
    t0,t1=[ear(P) for P in polys];n=len(polys[0]);ang=2*np.pi*np.arange(n)/n
    # Strictly convex integer polygon with the identical cyclic material labels at both times.
    pos=[(int(round(10**7*np.cos(h))),int(round(10**7*np.sin(h)))) for h in ang]
    assert all(orient(pos[i-1],pos[i],pos[(i+1)%n])>0 for i in range(n))
    def segments(T):return {tuple(sorted((int(a),int(b)))) for tri in T for a,b in zip(tri,np.roll(tri,-1))}
    es=[segments(T) for T in (t0,t1)];on={e:{*e} for e in es[0]|es[1]}
    keys={p:i for i,p in enumerate(pos)}
    def vertex(q):
        if q not in keys:keys[q]=len(pos);pos.append(q)
        return keys[q]
    for a,b in es[0]:
        for c,d in es[1]:
            if len({a,b,c,d})!=4 or (a<c<b)==(a<d<b):continue
            v=sub(pos[b],pos[a]);w=sub(pos[d],pos[c]);u=Q(det(sub(pos[c],pos[a]),w),det(v,w))
            assert 0<u<1
            q=vertex((pos[a][0]+u*v[0],pos[a][1]+u*v[1]));on[(a,b)].add(q);on[(c,d)].add(q)
    adj=[set() for _ in pos]
    for (a,b),vs in on.items():
        d=sub(pos[b],pos[a]);lst=sorted(vs,key=lambda i:pos[i][0]*d[0]+pos[i][1]*d[1])
        for x,y in zip(lst,lst[1:]):adj[x].add(y);adj[y].add(x)
    for i,ns in enumerate(adj):
        def cmp(u,v):
            a=sub(pos[u],pos[i]);b=sub(pos[v],pos[i]);hu=a[1]<0 or (a[1]==0 and a[0]<0);hv=b[1]<0 or (b[1]==0 and b[0]<0)
            if hu!=hv:return 1 if hu else -1
            d=det(a,b);return -1 if d>0 else int(d<0)
        adj[i]=sorted(ns,key=cmp_to_key(cmp))
    used=set();out=[]
    for i,ns in enumerate(adj):
        for j in ns:
            if (i,j) in used:continue
            a,b=i,j;face=[]
            while (a,b) not in used:
                used.add((a,b));face.append(a);q=adj[b];a,b=b,q[(q.index(a)-1)%len(q)]
            assert (a,b)==(i,j)
            ar=sum(det(pos[u],pos[v]) for u,v in zip(face,face[1:]+face[:1]))
            if ar<0:continue
            assert ar>0
            if len(face)==3:out.append(face);continue
            cent=tuple(sum((Q(pos[x][dim]) for x in face),Q(0))/len(face) for dim in (0,1))
            o=vertex(cent)
            for u,v in zip(face,face[1:]+face[:1]):assert orient(pos[o],pos[u],pos[v])>0;out.append((o,u,v))
    out=np.array(out,int);UV=np.array(pos,float)/1e7
    def recover(P,T):
        Y=np.empty((len(pos),2));Y[:n]=P
        for i in range(n,len(pos)):
            q=pos[i]
            for a,b,c in T:
                den=orient(pos[a],pos[b],pos[c])
                l0=Q(orient(pos[b],pos[c],q),den);l1=Q(orient(pos[c],pos[a],q),den);l2=1-l0-l1
                if min(l0,l1,l2)>=0:
                    Y[i]=float(l0)*P[a]+float(l1)*P[b]+float(l2)*P[c];break
            else:raise ValueError(('uncovered actual-map parameter vertex',i))
        return Y
    mapped=[recover(P,T) for P,T in zip(polys,[t0,t1])]
    # Every face of the exact combinatorial overlay lies in one physical triangle of each disk.
    for Y in mapped:
        signed=np.array([orient(*Y[t]) for t in out]);assert np.all(signed>0) or np.all(signed<0),(signed.min(),signed.max())
    assert len(pos)-len(edges(out))+len(out)==1
    return mapped,UV,out
def build(n,grid):
    # Include the two actual marked coordinates by replacing their closest equispaced samples.
    l=np.linspace(0,g.PERIOD,n,endpoint=False)
    for s in (p.END-p.E,g.LH-p.END+p.E,g.LH):
        i=np.argmin(abs(l-s));l[i]=s
    l=np.sort(l);k=len(l);w=g.rim_width(l)[0]
    def rows(lam):
        b=g.Body(lam);W=b.eval(l,0*l);N=np.cross(W[1],W[2]);C=W[0];rings=[]
        for d in [0,.02]:rings.append(raw(l,w+d,b))
        for h in [.22,.53,1.]:
            y=w+.02+h*(H-w-.02);X=raw(l,y,b);rings.append(X+prior.smooth(h)*(C+y[:,None]*np.array([0.,1.,0.])-X))
        for v in np.linspace(0,1,7)[1:]:
            aa,hh,_,_=prior.profile(np.array([v]));rings.append(C+aa[0]*N+np.array([0.,H+hh[0],0.]))
        return rings
    rs=[rows(t) for t in [1.,.02]]
    mp,UV,tt=overlay([prior.coord(r[-1]) for r in rs]);X=[]
    for Y,rr in zip(mp,rs):
        top=Y[k:];cap=np.column_stack((top[:,0],np.full(len(top),rr[-1][0,1]),top[:,1]));X.append(np.vstack(rr+[cap]))
    topstart=10*k;tri=np.vstack([prior.strips(i*k,(i+1)*k,k) for i in range(10)]+[tt+topstart])
    # Every disk triangulation must give opposite orientations to the two incidences of its first boundary edge.
    orient_top=any(any(v==0 and t[(j+1)%3]==1 for j,v in enumerate(t)) for t in tt)
    # The last strip contains top edge 1 -> 0, so disk boundary uses 0 -> 1.
    if not orient_top:tri[20*k:]=tri[20*k:,::-1]
    return np.stack(X),tri,np.r_[np.arange(k),k+np.arange(k)],l,UV,tt
def geom(X,tri):
    E=X[tri[:,1]]-X[tri[:,0]];F=X[tri[:,2]]-X[tri[:,0]]
    A=np.cross(E,F);n=np.linalg.norm(A,axis=1);N=A/np.maximum(n,1e-15)[:,None]
    return E,F,n,N,X[tri].mean(axis=1)
def gradient(X,tri):
    E,F,n,N,cc=geom(X,tri);e=E/np.maximum(1e-15,np.linalg.norm(E,axis=1))[:,None];h=np.cross(N,e)
    J=np.stack((np.stack((np.sum(E*e,axis=1),np.sum(E*h,axis=1)),axis=1),
                np.stack((np.sum(F*e,axis=1),np.sum(F*h,axis=1)),axis=1)),axis=1)
    inv=np.linalg.inv(J);grad=np.zeros((len(tri),3,2));grad[:,1:,:]=inv.transpose((0,2,1))
    grad[:,0]=-grad[:,1]-grad[:,2];return grad
def frames(X,tri,grad):return np.einsum('fvi,fvk->fik',grad,X[tri])
def normals_pull(E,F,area,N,row):
    y=(row-N*np.sum(row*N,axis=1)[:,None])/np.maximum(area,1e-14)[:,None]
    g1=np.cross(F,y);g2=np.cross(y,E)
    return np.stack((-g1-g2,g1,g2),axis=1)
def eig2(G):return np.linalg.eigvalsh(G)
def fundamental(V):return V@V.transpose(0,2,1)
class Rows:
    def __init__(self,sz):self.val=[];self.row=[];self.col=[];self.data=[];self.n=0;self.sz=sz
    def begin(self,v):
        r=np.arange(self.n,self.n+len(v));self.n+=len(v);self.val.append(np.asarray(v));return r
    def add(self,r,node,v,phase):
        node=np.asarray(node);v=np.asarray(v)
        col=3*(phase*self.sz+node)[...,None]+np.arange(3)
        self.col.append(col.ravel());self.row.append(np.broadcast_to(r[:,None,None],col.shape).ravel())
        self.data.append(v.ravel())
    def finish(self,keep):
        A=sparse.coo_matrix((np.concatenate(self.data),(np.concatenate(self.row),np.concatenate(self.col))),
                            shape=(self.n,6*self.sz)).tocsr()
        return np.concatenate(self.val),A[:,keep]
class Trial:
    def __init__(self,n,scale):
        self.base,self.tri,self.fix,self.l,self.pol,self.toptri=build(n,scale);self.n=len(self.base[0])
        tri=self.tri;self.grad=gradient(self.base[0],tri);self.nei=[]
        d={}
        for f,(a,b,c) in enumerate(tri):
            for edge in [(a,b),(b,c),(c,a)]:
                ky=tuple(sorted(edge))
                if ky in d:self.nei.append([d[ky],f,*ky])
                else:d[ky]=f
        self.nei=np.array(self.nei,int)
        self.free=np.tile(~np.isin(np.arange(self.n),self.fix),2).repeat(3)
        body=g.Body(1.);z=np.linspace(0,g.PERIOD,128,endpoint=False);w=g.rim_width(z)[0]
        self.hard=[]
        for lam in [1,.02]:
            body=g.Body(lam);self.hard.append(np.concatenate([body.eval(z,y*w)[0] for y in [0,.5,1]]))
    def evaluate(self,X,weights,linear):
        tr=self.tri;gr=self.grad;rows=Rows(self.n);k=len(tr);inds=np.arange(k)
        F=[frames(Y,tr,gr) for Y in X];G=[fundamental(x) for x in F];val=[];geo=[]
        C=(G[0]+G[1])/2
        L=np.linalg.cholesky(C)
        # Dynamic normalization gives the exact optimal two-state common Gram ratio.
        YF=[np.linalg.solve(L,x) for x in F];Q=np.linalg.solve(L,gr.transpose(0,2,1)).transpose(0,2,1)
        S=(fundamental(YF[1])-fundamental(YF[0]))/2
        evs,Vv=np.linalg.eigh(S)
        for i in [0,1]:
            value=evs[:,i];v=Vv[:,:,i];weight=weights[0]*(1+.8*np.maximum(abs(value)-.5,0.))
            r=rows.begin(weight*value)
            if linear:
                vg=np.einsum('fvi,fi->fv',Q,v)
                for j in [0,1]:
                    vt=np.einsum('fi,fik->fk',v,YF[j]);jac=vg[:,:,None]*vt[:,None,:]
                    rows.add(r,tr,(2*j-1-value)[:,None,None]*weight[:,None,None]*jac,j)
        # Prevent collapse of either complete material disk while metric variables are being changed.
        for j, Y in enumerate(X):
            ew,ev=np.linalg.eigh(G[j]);bad=np.flatnonzero(ew[:,0]<.20)
            if len(bad):
                r=rows.begin(weights[1]*(ew[bad,0]-.20))
                if linear:
                    vv=ev[bad,:,0];der=2*np.einsum('fvi,fi->fv',gr[bad],vv)[:,:,None]*np.einsum('fi,fik->fk',vv,F[j][bad])[:,None,:]
                    rows.add(r,tr[bad],weights[1]*der,j)
            E,H,area,N,C=geom(Y,tr);fa,fb,ia,ib=self.nei.T
            ed=Y[ib]-Y[ia];lens=np.maximum(1e-10,np.linalg.norm(ed,axis=1));dual=(area[fa]+area[fb])/(3*lens)
            delta=N[fa]-N[fb];dis=np.linalg.norm(delta,axis=1)
            maxhinge=float(np.max(dis/np.maximum(dual,1e-12)))
            # Freeze dual distance only in this proposal. Every line search recomputes it.
            active=np.flatnonzero(dis>dual*.985)
            if len(active):
                aa=fa[active];bb=fb[active];dir=delta[active]/np.maximum(1e-14,dis[active])[:,None]
                r=rows.begin(weights[2]*(dis[active]-.985*dual[active]))
                if linear:
                    rows.add(r,tr[aa],weights[2]*normals_pull(E[aa],H[aa],area[aa],N[aa],dir),j)
                    rows.add(r,tr[bb],-weights[2]*normals_pull(E[bb],H[bb],area[bb],N[bb],dir),j)
            # Check both sides of actual facet normals against nonlocal vertices and their y mirrors.
            signs=np.array([1,-1,1]);allY=np.vstack((Y,Y*signs,self.hard[j],self.hard[j]*signs))
            tree=cKDTree(allY);ball=0.
            for sig in [-1,1]:
                rad=R;centers=C-sig*rad*N
                # Query the entire physical radius, so nearby material vertices cannot hide another sheet.
                pairs=tree.query_ball_point(centers,rad)
                count=np.fromiter((len(a) for a in pairs),dtype=int,count=k)
                if not np.any(count):continue
                fi=np.repeat(inds,count);ti=np.concatenate([np.asarray(a,int) for a in pairs if a])
                delta=allY[ti]-C[fi];valid=np.sum(delta*delta,axis=1)>.8**2
                fi=fi[valid];ti=ti[valid]
                if not len(fi):continue
                ds=np.linalg.norm(allY[ti]-centers[fi],axis=1)
                order=np.lexsort((ds,fi));fi=fi[order];ti=ti[order];ds=ds[order]
                first=np.r_[True,np.diff(fi)!=0];f=fi[first];t=ti[first];d=ds[first]
                if len(f):
                    nrm=(allY[t]-C[f]+sig*rad*N[f])/np.maximum(d,1e-13)[:,None]
                    ball=max(ball,float(rad-d.min()));r=rows.begin(weights[3]*(rad-d))
                    if linear:
                        df=np.broadcast_to(nrm[:,None,:]/3,(len(f),3,3)).copy()
                        df-=sig*rad*normals_pull(E[f],H[f],area[f],N[f],nrm)
                        rows.add(r,tr[f],weights[3]*df,j)
                        free=t<2*self.n
                        if np.any(free):
                            side=np.where((t[free]>=self.n)[:,None],signs,1)
                            rows.add(r[free],(t[free]%self.n)[:,None],-weights[3]*(nrm[free]*side)[:,None,:],j)
            dlo=0.
            if j==0:
                allv=np.vstack((Y,Y*signs,self.hard[0],self.hard[0]*signs));ii,jj=farthest(allv)
                dx=allv[ii]-allv[jj];dlo=np.linalg.norm(dx)
                if dlo>10.:
                    r=rows.begin(np.array([weights[4]*(dlo-10.)]))
                    if linear:
                        for t,sg in [(ii,1),(jj,-1)]:
                            if t<2*self.n:
                                v=dx/dlo*(signs if t>=self.n else 1.)
                                rows.add(r,np.array([[t%self.n]]),weights[4]*sg*v[None,None,:],j)
            geo.append([float(ew[:,0].min()),maxhinge,ball,float(dlo)])
        # Separate model weights from the preserved actual two-state relative spectrum.
        vals=[]
        for j in range(k):
            if np.linalg.det(G[0][j])<1e-14:vals.append([0.,1e9]);continue
            L=np.linalg.cholesky(G[0][j]);v=np.linalg.solve(L,F[1][j]);vals.append(eig2(v@v.T))
        vals=np.array(vals);ee=np.maximum(abs(vals[:,0]-1),abs(vals[:,1]-1))
        ratio=np.maximum(np.maximum(vals[:,1],1/np.maximum(vals[:,0],1e-14)),1)
        stats=dict(metric_peak=float(np.max(ee)),metric_p95=float(np.quantile(ee,.95)),
                   optimal_two_state_error=float(np.max((ratio-1)/(ratio+1))),metrics=geo,metric_worst=int(np.argmax(ee)))
        if linear:
            res,J=rows.finish(self.free)
        else:res=np.concatenate(rows.val);J=None
        return float(res@res),stats,res,J
def farthest(V):
    from scipy.spatial import ConvexHull,distance
    h=ConvexHull(V).vertices;d=distance.pdist(V[h]);q=int(d.argmax());n=len(h)
    a=int(np.floor(((2*n-1)-np.sqrt((2*n-1)**2-8*q))/2))
    start=a*(2*n-a-1)//2;b=q-start+a+1
    return h[a],h[b]
def solve(out):
    t=time.perf_counter();m=Trial(48,.56);X=m.base.copy();states=[]
    coef=np.array([1.36,.047,.386,-.489,.075,-.628,.923])
    # Place the initial free interior near the prior best graph, keeping the true outer collar unchanged.
    k=len(m.l);idx=np.arange(m.n);gate=prior.smooth((idx//k-1)/4.)
    X[0,:,1]+=gate*(prior.modes(prior.coord(X[0]))[0]@coef)
    weights=np.array([1.,1.4,.8,2.6,12.])
    seed=X.copy();initial=m.evaluate(X,weights,False)[1];nf=int(m.free.sum())
    for it in range(36):
        cost,obs,res,J=m.evaluate(X,weights,True)
        colnorm=np.sqrt(np.asarray(J.power(2).sum(axis=0))[0]);scale=1/np.maximum(colnorm,.18)
        sol=lsmr(J@sparse.diags(scale),-res,damp=.07,atol=1e-8,btol=1e-8,maxiter=160)
        v=np.zeros(6*m.n);v[m.free]=scale*sol[0];v=v.reshape(X.shape)
        amp=np.linalg.norm(v,axis=2).max();v*=min(1,.28/max(amp,1e-12))
        accepted=None
        for alpha in [1,.5,.25,.125,.0625]:
            Z=X+alpha*v;ct,check,_,_=m.evaluate(Z,weights,False)
            if ct<cost*(1-1e-8) and check['metrics'][0][3] <= max(10.,obs['metrics'][0][3])+1e-8 and min(v[0] for v in check['metrics'])>0:
                accepted=alpha;X=Z;break
        states.append(dict(step=it,cost=cost,current=obs,alpha=accepted,linear_iterations=int(sol[2])))
        if accepted is None:break
    final=m.evaluate(X,weights,False)[1]
    np.savez_compressed(out/'coupled-initial-and-terminal-complete-cap-disks.npz',X=X,initial_shapes=m.base,seed=seed,triangles=m.tri,
                         fixed_collar=m.fix,material_l=m.l,top_parameter=m.pol,top_tri=m.toptri,paired_material_grad=m.grad)
    record=dict(vertices=m.n,triangles=len(m.tri),fixed_collar=len(m.fix),free_cartesian=nf,
                exact_overlay_vertex_count=len(m.pol),exact_overlay_faces=len(m.toptri),initial=initial,final=final,steps=states,seconds=time.perf_counter()-t,
                reach_scope='sampled facet-to-facet normal jump and two signed nonlocal facet centers; no continuous cap certificate')
    (out/'summary.json').write_text(json.dumps(record,indent=2)+'\n')
    print('ACTUAL_COUPLED_DISKS',json.dumps({k:v for k,v in record.items() if k!='steps'}),'STEPS',len(states),flush=True)
if __name__=='__main__':solve(Path(sys.argv[3]))
