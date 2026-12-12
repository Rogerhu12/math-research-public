"""Jointly move true normal positions and vertices using both Gram extremes and signed Gauss primitives."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack

import r940_rebuild_the_entire_changed_spherical_registration_from_actual_geodesic_edges_and_jacobi_fans as fan
geo=fan.geo


class Frame:
    def __init__(self,world,t,n):
        self.axis=np.linspace(-1.14,1.14,n);u,v=np.meshgrid(self.axis,self.axis,indexing='ij')
        self.rays=[];self.position=[];self.normal=[]
        for f in range(6):
            k=f//2;P=np.zeros((u.size,3));P[:,k]=1 if f%2 else -1;P[:,(k+1)%3]=u.ravel();P[:,(k+2)%3]=v.ravel();P=geo.unit(P)
            blocks=[world.geometry(t,q) for q in np.array_split(P,max(1,int(np.ceil(len(P)/900))))]
            self.rays.append(P);self.position.append(np.vstack([s[0] for s in blocks]));self.normal.append(np.vstack([s[1] for s in blocks]))
        self.centers=[];self.basis=[]

    def set_fields(self,centers,rate):
        self.centers=centers;self.basis=[np.exp(rate*(np.minimum(v@centers.T,1.)-1)) for v in self.rays]

    def surface(self,z):
        ans=object.__new__(geo.PhysicalSphere);ans.charts=[];ans.axis=self.axis;n=len(self.axis)
        for j in range(6):
            x=self.position[j]
            if len(z):x=x+(self.basis[j]@z)[:,None]*self.normal[j]
            ans.charts.append([RectBivariateSpline(self.axis,self.axis,a.reshape(n,n),kx=5,ky=5,s=0) for a in x.T])
        return ans


def edge_ids(faces):
    e=np.array(sorted({tuple(sorted((int(i),int(j)))) for a,b,c in faces for i,j in ((a,b),(b,c),(c,a))}))
    E={tuple(row):k for k,row in enumerate(e)}
    idx=np.array([[E[tuple(sorted((i,j)))] for i,j in ((a,b),(b,c),(c,a))] for a,b,c in faces])
    return e,idx


def state(sph,points,faces,steps,sub):
    e,inv=edge_ids(faces);path,L,err=fan.get_edges(sph,points,e,steps)
    G,k,meta,C,P=fan.price_fans(sph,points,faces,e,path,L,steps,sub,True)
    if max(err)>2e-6 or meta['endpoint']>2e-6 or meta['orientation']<=0 or meta['determinant']<=0 or meta['jacobi']<=0:
        raise ArithmeticError(('invalid finite geodesic fan',float(max(err)),meta))
    return np.moveaxis(G,1,0),C,np.moveaxis(P,1,0),L[inv],meta


def residual(current,ref,ids):
    G,C,P,L,_=current;RG,RC,RP,RL,_=ref
    I=np.linalg.inv(np.linalg.cholesky(RG[ids]));S=I@G@np.swapaxes(I,-1,-2);ev=np.log(np.linalg.eigvalsh(S))
    f=len(ids);dc=(C-RC[ids]).reshape(f,-1);dp=(P-RP[ids]).reshape(f,-1);dL=np.log(L/RL[ids])
    return [(-ev[...,0]).reshape(f,-1),ev[...,1].reshape(f,-1),
            np.hstack([dc,-dc]),np.hstack([dp,-dp]),np.hstack([dL,-dL])]


def guard(sphere,count,r):
    q=np.linspace(-1,1,count);u,v=np.meshgrid(q,q,indexing='ij');u=u.ravel();v=v.ravel()
    result=[]
    for f,B in enumerate(sphere.charts):
        def dd(a,b):return np.column_stack([z.ev(u,v,dx=a,dy=b) for z in B])
        X=dd(0,0);a=dd(1,0);b=dd(0,1);n=geo.unit(np.cross(a,b))*(1 if f%2 else -1)
        aa=np.sum(a*a,axis=1);ab=np.sum(a*b,axis=1);bb=np.sum(b*b,axis=1);D=aa*bb-ab*ab
        l=-np.sum(n*dd(2,0),axis=1);m=-np.sum(n*dd(1,1),axis=1);h=-np.sum(n*dd(0,2),axis=1)
        H=(bb*l-2*ab*m+aa*h)/(2*D);K=(l*h-m*m)/D;rad=np.sqrt(np.maximum(H*H-K,0.))
        result.append(np.column_stack([r*(-H+rad),r*(H+rad),r-np.sum(X*n,axis=1)]))
    return np.vstack(result).ravel()


def color(faces,n):
    adjacency=[set() for _ in range(n)]
    for a,b,c in faces:
        for u,v in ((a,b),(b,c),(c,a)):adjacency[u].add(v);adjacency[v].add(u)
    c=np.full(n,-1)
    for v in sorted(range(n),key=lambda j:(-len(adjacency[j]),j)):
        used=set(c[list(adjacency[v])]);choice=0
        while choice in used:choice+=1
        c[v]=choice
    if any(len(set(c[f]))!=3 for f in faces):raise ArithmeticError('invalid graph coloring')
    return c


def pick_centers(res,pts,faces,count):
    scores=np.column_stack([x.max(axis=1)/max(x.max(),1e-6) for x in res]);v=geo.unit(pts[faces].sum(axis=1))
    centers=[]
    order=np.argsort(-scores,axis=0)
    for pos in range(len(faces)):
        for j in range(len(res)):
            q=v[order[pos,j]]
            if all(np.linalg.norm(q-y)>.32 for y in centers):centers.append(q)
            if len(centers)==count:return np.array(centers)
    raise ArithmeticError('insufficient distinct field centers')


def endpoint_clock(world,old,t):
    times=np.array([0.,.5,1.]);j=min(1,max(0,int(np.searchsorted(times,t,side='right')-1)));w=(t-times[j])/(times[j+1]-times[j])
    q=world.rays(t,old['material']);v=(1-w)*old['displacements'][j]+w*old['displacements'][j+1]
    v=v-q*np.sum(q*v,axis=1)[:,None];s=geo.unit(q+v);s[old['pinned']]=q[old['pinned']]
    return s


def fit_pose(frame,points,faces,pinned,ref,cfg):
    allids=np.arange(len(faces));col=color(faces,len(points));m=len(points);k=cfg['fields'];z=np.zeros(k)
    base=frame.surface([]);R=residual(state(base,points,faces,cfg['steps'],cfg['sub']),ref,allids)
    centers=pick_centers(R,points,faces,k);frame.set_fields(centers,cfg['rate'])
    def values(z,q,ids,with_guard=False):
        W=frame.surface(z);Y=state(W,q,faces[ids],cfg['steps'],cfg['sub'])
        return residual(Y,ref,ids),(guard(W,cfg['guard_grid'],cfg['radius']) if with_guard else None)
    q=points.copy();history=[]
    for it in range(cfg['iterations']):
        R,H=values(z,q,allids,True);scale=np.maximum([a.max() for a in R],1e-5)
        selected=[];where=[]
        for j,val in enumerate(R):
            hits=np.argsort(-val.ravel())[:cfg['contacts']];rows,cols=np.unravel_index(hits,val.shape)
            selected.extend(zip([j]*len(hits),rows,cols));where.extend(rows)
        ids=np.unique(where);index=np.searchsorted(ids,where)
        groups=np.array([t[0] for t in selected]);inner=np.array([t[2] for t in selected])
        def take(A):
            return np.array([A[j][a,c]/scale[j] for j,a,c in zip(groups,index,inner)])
        original=take([v[ids] for v in R]);J=np.zeros((len(selected),2*m+k))
        E=geo.tangent(q);eps=cfg['difference'];used=np.zeros(m,dtype=bool);used[np.unique(faces[ids])]=True;used[pinned]=False
        for c in np.unique(col[used]):
            active=used&(col==c)
            # Every selected triangle sees at most one of the simultaneously displaced vertices.
            tri=faces[np.array(where)];match=active[tri];present=match.any(axis=1);which=tri[np.arange(len(tri)),np.argmax(match,axis=1)]
            for d in (0,1):
                qq=q.copy();qq[active]=geo.unit(qq[active]+eps*E[active,:,d]);trial,_=values(z,qq,ids)
                delta=(take(trial)-original)/eps
                J[np.flatnonzero(present),2*which[present]+d]=delta[present]
        # Only physical columns can change focal or support constraints.
        curvature=H.reshape(-1,3);hi=[];ceiling=[]
        for j in range(3):
            jj=np.argsort(-curvature[:,j])[:cfg['guard_contacts']];hi.extend((3*jj+j).tolist())
            target=max(1.0,curvature[:,j].max()+2e-5) if j<2 else -cfg['support_floor']
            ceiling.extend([target]*len(jj))
        hi=np.array(hi);ceiling=np.array(ceiling);JH=np.zeros((len(hi),2*m+k))
        for d in range(k):
            zz=z.copy();zz[d]+=eps;trial,g=values(zz,q,ids,True)
            J[:,2*m+d]=(take(trial)-original)/eps;JH[:,2*m+d]=(g[hi]-H[hi])/eps
        mat=vstack([hstack([csr_matrix(J),-np.ones((len(J),1))]),hstack([csr_matrix(JH),np.zeros((len(hi),1))])]).tocsr()
        limits=[(-cfg['node_trust'],cfg['node_trust']) if used[v] else (0,0) for v in range(m) for _ in range(2)]
        limits.extend((max(-cfg['shape_trust'],-cfg['coefficient_cap']-x),min(cfg['shape_trust'],cfg['coefficient_cap']-x)) for x in z)
        sol=linprog(np.r_[np.zeros(2*m+k),1.],A_ub=mat,b_ub=np.r_[-original,ceiling-H[hi]],bounds=limits+[(None,None)],method='highs')
        if not sol.success:break
        T=np.einsum('nij,nj->ni',E,sol.x[:2*m].reshape(-1,2));dz=sol.x[2*m:2*m+k]
        if np.linalg.norm(dz)<1e-8:break
        accepted=False
        for f in (1.,.5,.25,.125,.0625):
            z2=z+f*dz;q2=geo.unit(q+f*T);q2[pinned]=q[pinned]
            try:rv,hv=values(z2,q2,allids,True)
            except ArithmeticError:continue
            v=np.array([a.max() for a in rv]);g=hv.reshape(-1,3).max(axis=0)
            if max(g[:2]-np.maximum(1.,curvature[:,:2].max(axis=0)))>6e-5 or g[2]>-cfg['support_floor']:continue
            score=max(v/scale)
            if score<1-1e-5:
                history.append([it,f,score,scale.tolist(),v.tolist(),g.tolist(),float(abs(z2).sum())])
                z=z2;q=q2;accepted=True;break
        if not accepted:break
    return q,z,centers,history


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    old=np.load(next(root.rglob('true-registered-physical-geodesic-triangles-and-fitted-material-vertices.npz')))
    audit=np.load(next(root.rglob('independent-finer-physical-geodesic-fans-through-the-continuous-vertex-clock.npz')))
    old=dict(material=old['material'],faces=old['triangles'],pinned=old['pinned'],displacements=audit['displacements'])
    model=fan.Fifth(root,cfg);faces=old['faces'];pinned=old['pinned'];results=[];qshift=[];zc=[];cc=[];ref=None
    for i,t in enumerate(cfg['times']):
        frm=Frame(model,t,cfg['grid']);points=endpoint_clock(model,old,t)
        if i==0:
            ref=state(frm.surface([]),points,faces,cfg['steps'],cfg['sub']);q=points;z=np.zeros(cfg['fields'])
            centers=points[:cfg['fields']];history=[]
        else:q,z,centers,history=fit_pose(frm,points,faces,pinned,ref,cfg)
        print('JOINT PHYSICAL AND GEODESIC-FAN ACCEPTED',t,json.dumps(history),flush=True)
        v=q/np.sum(q*points,axis=1)[:,None]-points;v[pinned]=0.;qshift.append(v);zc.append(z);cc.append(centers);results.append(history)
        np.savez_compressed(out/'genuine-whole-spherical-normal-fields-and-marked-fan-vertex-corrections.npz',centers=cc,coeff=zc,
                            node_displacements=qshift,times=cfg['times'][:i+1],rate=cfg['rate'],history=np.array(json.dumps(results)))
    audit_rows=[];refA=None;allids=np.arange(len(faces));qshift=np.array(qshift);zc=np.array(zc);cc=np.array(cc)
    for t in cfg['audit_times']:
        frm=Frame(model,t,cfg['audit_grid']);points=endpoint_clock(model,old,t);tt=cfg['times'];j=min(len(tt)-2,max(0,int(np.searchsorted(tt,t,side='right')-1)))
        a=(t-tt[j])/(tt[j+1]-tt[j]);v=(1-a)*qshift[j]+a*qshift[j+1];v-=points*np.sum(points*v,axis=1)[:,None]
        q=geo.unit(points+v);q[pinned]=points[pinned]
        frm.set_fields(np.vstack([cc[j],cc[j+1]]),cfg['rate']);z=np.r_[(1-a)*zc[j],a*zc[j+1]]
        S=frm.surface(z);raw=state(frm.surface([]),points,faces,cfg['audit_steps'],cfg['sub'])
        changed=state(S,q,faces,cfg['audit_steps'],cfg['sub'])
        if refA is None:refA=raw
        price=lambda X:[float(u.max()) for u in residual(X,refA,allids)]
        g=guard(S,cfg['audit_guard_grid'],cfg['radius']).reshape(-1,3).max(axis=0)
        rec=[t,price(raw),price(changed),g.tolist(),float(abs(z).sum()),changed[-1]]
        audit_rows.append(rec);print('INDEPENDENT WHOLE FAN AND TRUE WORLD',json.dumps(rec),flush=True)
        (out/'physical-geodesic-and-signed-Gauss-primitives-audit.json').write_text(json.dumps(audit_rows,indent=2)+'\n')
if __name__=='__main__':main()
