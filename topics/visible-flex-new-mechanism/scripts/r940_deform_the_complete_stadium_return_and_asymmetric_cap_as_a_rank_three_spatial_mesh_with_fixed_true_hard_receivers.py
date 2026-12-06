"""Directly deform the entire released stadium return and cap in three space dimensions."""
from pathlib import Path
from math import comb
import json
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree,Delaunay
from scipy.optimize import minimize

R=.94634
R0=.955
SCALE=np.sqrt(1000001/999999)
def dot(A,B):return np.sum(A*B,axis=-1)
def norm(A):return np.linalg.norm(A,axis=-1)
def unit(A):return A/np.maximum(norm(A)[...,None],1.e-12)
def flat(X):return X[:,[0,2]]/(norm(X)+X[:,1])[:,None]
def add(v,k,g):
    for i in range(3):v[:,i]+=np.bincount(k,weights=g[:,i],minlength=len(v))
def inside(X,P):
    yes=np.zeros(len(X),bool)
    for A,B in zip(P,np.roll(P,-1,axis=0)):
        v=(A[1]>X[:,1])!=(B[1]>X[:,1])
        yes[v]^=X[v,0]<(A[0]+(B[0]-A[0])*(X[v,1]-A[1])/(B[1]-A[1]))
    return yes

def signed_rolling(d,n,m):
    D=dot(d,d);a=dot(d,n);b=dot(d,m)
    return np.maximum.reduce((2*R*np.abs(a)-D,2*R*np.abs(b)-D,R*R*dot(n-m,n-m)+2*R*np.abs(a+b)-D))

def hard_data():
    a=np.load('reference/d180-phase0-whole-upper.npz')
    iy=np.where(np.abs(a['y']-.30)<1.e-7)[0][-1];h0=a['jets'][iy,::len(a['s'])//128]
    dat=np.load('actual-hard.npz');j=dat['jets'][-1];n=len(j)
    L=2*np.pi*(1+22*comb(64,32)/2**64)
    om=np.fft.fftfreq(n,d=L/n)*2j*np.pi
    j=np.fft.ifft(np.fft.fft(j,axis=0)*np.exp(.32*om)[:,None,None],axis=0).real
    return h0,j[::n//128]

class MaterialMesh:
    def __init__(self,data,world,spacing):
        self.R=R;self.h=spacing;J0,J=hard_data()
        self.b=len(J);self.H=J[:,0];self.H0=J0[:,0]
        self.HN=unit(np.cross(J[:,1],J[:,2]));self.HN*=np.sign(dot(self.H,self.HN))[:,None]
        self.E0=unit(np.cross(J0[:,1],J0[:,2]));self.E0*=np.sign(dot(self.H0,self.E0))[:,None]
        ids=data['reference_labels'];pts=data['graph_points'][:len(ids)]
        uv=flat(pts);edge=flat(self.H0)
        if norm(self.H[::2]-data['terminal_hard'][:64]).max()>1.e-8:raise ValueError('actual negative hard material disagreement')
        if norm(self.H0[::2]-data['initial_hard'][:64]).max()>1.e-8:raise ValueError('initial hard material disagreement')
        # Keep the entire 128-point rim and the actual regular pole.
        legal=np.flatnonzero((ids>=384)&inside(uv,edge)&(cKDTree(edge).query(uv)[0]>.60*spacing))
        bins=np.rint(uv[legal]/spacing).astype(int)
        _,cell=np.unique(bins,axis=0,return_inverse=True)
        p=np.lexsort((norm(uv[legal]-spacing*bins),cell))
        selected=legal[p[np.r_[True,np.diff(cell[p])!=0]]]
        pole=np.argmin(norm(uv))
        selected=selected[norm(uv[selected]-uv[pole])>.45*spacing]
        selected=np.r_[selected,pole]
        material=np.r_[np.arange(128)*3,ids[selected]];self.mat=material
        self.u=np.vstack((edge,uv[selected]));self.X0=np.vstack((self.H0,pts[selected]))
        self.index=np.r_[np.full(128,-1),selected]
        # Straighten the star-shaped material polygon to a convex unit disk.
        # Its boundary chords are then constrained convex-hull edges in SciPy.
        theta=np.arctan2(edge[:,1],edge[:,0])%(2*np.pi)
        order=np.argsort(theta);angles=theta[order]
        if not (np.all(np.diff(np.r_[order,order[0]])%128==1) or np.all(np.diff(np.r_[order,order[0]])%128==127)):
            raise ValueError('initial material boundary not star-shaped')
        ang=np.arctan2(self.u[:,1],self.u[:,0])%(2*np.pi)
        slot=np.searchsorted(angles,ang,side='right')%128
        L=edge[order[(slot-1)%128]];D=edge[order[slot]]-L
        ray=np.column_stack((np.cos(ang),np.sin(ang)))
        radius=(L[:,0]*D[:,1]-L[:,1]*D[:,0])/(ray[:,0]*D[:,1]-ray[:,1]*D[:,0])
        desk=self.u/radius[:,None];desk[:128]=ray[:128]
        raw=Delaunay(desk);F=raw.simplices.copy()
        border={tuple(sorted(v)) for v in raw.convex_hull}
        if border!={tuple(sorted((k,(k+1)%128))) for k in range(128)}:raise ValueError('lost a true rim edge')
        u0,u1,u2=self.u[F].transpose(1,0,2)
        if np.min((u1-u0)[:,0]*(u2-u0)[:,1]-(u1-u0)[:,1]*(u2-u0)[:,0])<=0:
            raise ValueError('recovered material triangles folded')
        A,B,C=self.X0[F].transpose(1,0,2)
        bad=dot(np.cross(B-A,C-A),A)<0
        F[bad]=F[bad][:,[0,2,1]]
        self.fac=F;self.nn=len(self.X0)
        f0,n0,_,_=self.frames(self.X0)
        if np.min(dot(self.X0,n0))<=0:raise ValueError('invalid polar orientation')
        self.initial_vertex_n=n0
        A,B,C=self.X0[F].transpose(1,0,2);U=B-A;V=C-A
        self.area=norm(f0)/2
        L=norm(U);p=dot(U,V)/L;h=norm(f0)/L
        self.W=np.stack([1/L,-p/(L*h),np.zeros(len(h)),1/h],axis=1).reshape(-1,2,2)
        self.shape_tolerance=np.minimum(.15,np.max(np.stack((norm(U),norm(V),norm(U-V))),axis=0)**2/(5*R**2))
        pair=np.sort(np.vstack((F[:,[0,1]],F[:,[1,2]],F[:,[2,0]])),axis=1)
        self.edges=np.unique(pair,axis=0)
        self.oldfield=world['six'][material,0].copy()
        self.oldfield[:128]=self.H
        # Additional fixed sites on the actual waist and on the opposite hard rim.
        self.fixed=np.vstack((data['terminal_waist'],-self.H))
        self.fixed0=np.vstack((data['initial_hard'][64:],-self.H0))
        self.fixedN=np.vstack((data['terminal_N'][64:],-self.HN))
        self.fixedN0=np.vstack((data['initial_N'][64:],-self.E0))
        self.basepts=np.vstack((self.X0,self.fixed0))
        graph=sparse.csr_matrix((data['costs'],data['indices'],data['indptr']),shape=(len(data['graph_points']),)*2)
        hids=data['hard_indices'];wi=data['waist_indices']
        gdist=dijkstra(graph,directed=False,indices=np.r_[hids,wi])
        n=len(hids);opp=np.r_[np.arange(n//2,n),np.arange(n//2)]
        dd=gdist[:,selected]
        rr=np.min(gdist[:n,wi[opp]][:,:,None]+dd[None,n:,:],axis=1)
        hardnodes=np.r_[np.arange(0,128,2),np.arange(self.nn,self.nn+64),np.arange(self.nn+64,self.nn+192,2)]
        src=np.arange(128,self.nn)
        self.anchor_pairs=np.stack((np.repeat(src,len(hardnodes)),np.tile(hardnodes,len(src))),axis=1)
        self.anchor_upper=np.vstack((dd,rr)).T.ravel()*SCALE
        # Material positions are fixed throughout every optimization.
        self.harmonic=self.harmonic_extension()
        self.hist=[]

    def harmonic_extension(self):
        F=self.fac;A,B,C=self.X0[F].transpose(1,0,2)
        L=sparse.lil_matrix((self.nn,self.nn))
        for iv,p,q,T,U in [(0,1,2,B-A,C-A),(1,2,0,C-B,A-B),(2,0,1,A-C,B-C)]:
            w=np.maximum(.003,dot(T,U)/(2*norm(np.cross(T,U))))
            for i,j,z in zip(F[:,p],F[:,q],w):
                L[i,i]+=z;L[j,j]+=z;L[i,j]-=z;L[j,i]-=z
        L=L.tocsr();disp=self.H-self.H0
        ans=self.X0.copy();ans[:128]=self.H
        ans[128:]+=sparse.linalg.spsolve(L[128:,128:],-L[128:,:128]@disp)
        return ans

    def frames(self,X):
        i,j,k=self.fac.T
        A=X[j]-X[i];B=X[k]-X[i];C=np.cross(A,B)
        M=np.zeros_like(X)
        for d in (i,j,k):add(M,d,C)
        return C,unit(M),norm(M),[A,B]

    def positions(self,par):
        return np.vstack((self.H,par.reshape(-1,3)))
    def full(self,X,initial=False):
        C,N,cm,AB=self.frames(X)
        N1=N.copy();N1[:128]=self.E0 if initial else self.HN
        return (C,N,cm,AB,np.vstack((X,self.fixed0 if initial else self.fixed)),
                np.vstack((N1,self.fixedN0 if initial else self.fixedN)))
    def edge_intervals(self,pair):
        i,j=pair.T;length=norm(self.basepts[i]-self.basepts[j]);pad=.0002
        lo=2*R*np.sin(np.minimum(np.pi/2,np.maximum(0,length-pad)/(2*R*SCALE)))
        short=length+pad<2*R0
        hi=np.full(len(length),1.e4);hi[short]=2*R0*np.arcsin((length[short]+pad)/(2*R0))*SCALE
        return lo,hi

    def active(self,X):
        _,_,_,_,Y,N=self.full(X)
        rank=[];mirror=[]
        rr=np.arange(self.nn)
        for sign in (1.,-1.):
            tail=Y if sign>0 else Y[:self.nn]
            nt=N if sign>0 else N[:self.nn]
            for iy in np.array_split(rr,max(1,len(rr)//32)):
                d=sign*tail[None]-Y[iy,None]
                ng=np.broadcast_to(N[iy,None],d.shape);mh=np.broadcast_to(sign*nt[None],d.shape)
                diff=signed_rolling(d,ng,mh)/np.maximum(dot(d,d),.02)
                if sign>0:diff[np.arange(len(iy)),iy]=-np.inf
                kk=min(9,len(tail)-1)
                js=np.argpartition(diff,-kk,axis=1)[:,-kk:]
                pairs=np.stack((np.repeat(iy,kk),js.ravel()),axis=1)
                (rank if sign>0 else mirror).extend(pairs)
        self.roll=np.unique(np.sort(np.vstack((self.edges,rank)),axis=1),axis=0)
        self.mirror=np.unique(np.sort(np.asarray(mirror),axis=1),axis=0)
        ae=self.anchor_pairs;Ar=norm(Y[ae[:,0]]-Y[ae[:,1]])
        lo,hi=self.edge_intervals(ae);hi=np.minimum(hi,self.anchor_upper)
        price=np.maximum(Ar-hi,lo-Ar).reshape(self.nn-128,-1)
        k=8;ix=np.argpartition(price,-k,axis=1)[:,-k:]
        pick=(np.arange(len(ix))[:,None]*price.shape[1]+ix).ravel()
        self.metric=np.vstack((self.edges,ae[pick]));self.lo,self.hi=self.edge_intervals(self.metric)
        self.hi[len(self.edges):]=hi[pick]
        self.wmet=np.r_[np.full(len(self.edges),1/len(self.edges)),np.full(len(pick),.8/len(pick))]

    def evaluate(self,par,metrics=False,initial=False):
        X=self.X0 if initial else self.positions(par)
        C,Nv,cm,AB,Y,N=self.full(X,initial)
        gy=np.zeros_like(Y);gn=np.zeros_like(Y);val=0.;diag={}
        def pos(c,w):
            h=np.maximum(c,0.);return .5*np.sum(w*h*h),w*h
        i,j=self.metric.T;de=Y[j]-Y[i];L=norm(de)
        base=np.maximum(norm(self.basepts[i]-self.basepts[j]),.05)
        du=(L-self.hi)/base;dl=(self.lo-L)/base
        v1,c1=pos(du,7*self.wmet);v2,c2=pos(dl,7*self.wmet);val+=v1+v2
        g=(c1-c2)[:,None]*unit(de)/base[:,None];add(gy,i,-g);add(gy,j,g)
        diag['material_upper']=float(du.max());diag['material_lower']=float(dl.max())
        for sign,pairs in [(1.,self.roll),(-1.,self.mirror)]:
            i,j=pairs.T;d=sign*Y[j]-Y[i];t=N[i];n=sign*N[j]
            D=dot(d,d);a=dot(d,t);b=dot(d,n);dn=t-n
            # Weights use the original true locations, keeping the gradient exact.
            den=np.maximum(dot(sign*self.basepts[j]-self.basepts[i],sign*self.basepts[j]-self.basepts[i]),.025)
            gd=np.zeros_like(d);gt=np.zeros_like(t);gv=np.zeros_like(n)
            mx=0.
            for mode,h,dd,dt,dv in [
                ('a',2*R*np.abs(a)-D,2*R*np.sign(a)[:,None]*t-2*d,2*R*np.sign(a)[:,None]*d,0.),
                ('b',2*R*np.abs(b)-D,2*R*np.sign(b)[:,None]*n-2*d,0.,2*R*np.sign(b)[:,None]*d),
                ('cross',R*R*dot(dn,dn)+2*R*np.abs(a+b)-D,2*R*np.sign(a+b)[:,None]*(t+n)-2*d,
                    2*R*R*dn+2*R*np.sign(a+b)[:,None]*d,-2*R*R*dn+2*R*np.sign(a+b)[:,None]*d)]:
                vv,dc=pos(h/den,1.6/len(d));val+=vv;cc=(dc/den)[:,None]
                gd+=cc*dd;gt+=cc*dt;gv+=cc*dv;mx=max(mx,float(h.max()))
            add(gy,i,-gd);add(gy,j,sign*gd);add(gn,i,gt);add(gn,j,sign*gv)
            diag['rolling_'+str(sign)]=mx
        sup=dot(X,N[:self.nn]);v,c=pos(.955-sup,1.5/self.nn);val+=v
        gy[:self.nn]-=c[:,None]*N[:self.nn];gn[:self.nn]-=c[:,None]*X
        i,j,k=self.fac.T;E=np.stack(AB,axis=2);T=E@self.W
        strain=T.swapaxes(1,2)@T-np.eye(2)
        size=np.sqrt(np.sum(strain**2,axis=(1,2))+1.e-22)
        # A soft affine-triangle consistency penalty permits curvature-dependent O(h^2) changes.
        # Complete-surface chord inequalities above retain their separate meaning.
        v,c=pos(size-self.shape_tolerance,.6*self.area/self.area.sum());val+=v
        gt=2*(T@strain)*(c/size)[:,None,None]@self.W.transpose(0,2,1)
        add(gy,i,-gt.sum(axis=2));add(gy,j,gt[:,:,0]);add(gy,k,gt[:,:,1])
        bc=Nv[:128]-(self.E0 if initial else self.HN);val+=.15*np.mean(dot(bc,bc))
        # Hard normals used in the inequalities are exact supplied data.
        nc=gn[:self.nn].copy();nc[:128]=.30*bc/128
        nc=(nc-Nv*dot(nc,Nv)[:,None])/np.maximum(cm[:,None],1.e-12)
        w=nc[i]+nc[j]+nc[k]
        va=np.cross(AB[1],w);vb=np.cross(w,AB[0])
        add(gy,i,-va-vb);add(gy,j,va);add(gy,k,vb)
        diag.update(objective=float(val),max_affine_gram=float(np.max(np.abs(np.linalg.eigvalsh(strain)))),
            support_min=float(np.min(sup)),rim_normal_error=float(norm(bc).max()),
            minimum_triangle_area=float(norm(C).min()/2),surface_nodes=len(X),triangles=len(C))
        return diag if metrics else (val,gy[128:self.nn].ravel())

    def solve(self,start,out):
        X=start.copy();X[:self.b]=self.H
        for stage in range(4):
            self.active(X);v=X[self.b:].ravel()
            ans=minimize(self.evaluate,v,jac=True,method='L-BFGS-B',options=dict(maxiter=90,maxls=28,ftol=1.e-13,gtol=1.e-8,maxcor=18))
            X=self.positions(ans.x);self.active(X);rec=self.evaluate(ans.x,True)
            rec.update(stage=stage,iterations=int(ans.nit));self.hist.append(rec)
            C,N,_,_,_,_=self.full(X)
            np.savez_compressed(out/('rank-three-whole-return-and-cap-'+str(self.h)+'.npz'),XYZ=X,normal_mesh=N,
                material_id=self.mat,xi=self.u,source_xyz=self.X0,faces=self.fac,source_triangle_area=self.area,
                supplied_hard_normal=self.HN,all_physical_edge_pairs=self.metric,lower=self.lo,upper=self.hi,
                active_rolling_pairs=self.roll,active_mirrored_pairs=self.mirror)
            print('ACTUAL_THREE_DIMENSIONAL_SURFACE_STAGE',self.h,json.dumps(rec),flush=True)
        return X

def independent_geometry(mesh,X):
    C,Nv,_,_,pts,normal=mesh.full(X);worst=[0.,0.]
    for block in np.array_split(np.arange(mesh.nn),max(1,mesh.nn//64)):
        for k,sign in enumerate((1.,-1.)):
            y=pts if k==0 else pts[:mesh.nn];m=normal if k==0 else normal[:mesh.nn]
            d=sign*y[None]-pts[block,None]
            e=signed_rolling(d,normal[block,None],sign*m[None])
            if k==0:e[np.arange(len(block)),block]=-np.inf
            worst[k]=max(worst[k],float(np.max(e)))
    face_support=dot(unit(C),X[mesh.fac[:,0]])
    return dict(complete_positive_ball_excess=worst[0],complete_opposite_half_ball_excess=worst[1],
        minimum_face_support=float(face_support.min()),nonpositive_faces=int(sum(face_support<=0.)))

def held_source():
    a=np.load('reference/d180-phase0-whole-upper.npz')
    sel=np.r_[True,np.diff(a['y'])>1.e-7]&(a['y']>=.30-1.e-9)&(a['y']<=1.34+1.e-9)
    J=a['jets'][sel][:,::len(a['s'])//384].reshape(-1,6,3)
    nn=unit(np.cross(J[:,1],J[:,2]));nn*=np.sign(dot(nn,J[:,0]))[:,None]
    pts=[J[:,0]];normals=[nn];groups=[np.zeros(len(J),int)]
    for k,tag in enumerate(('rectangular','actual-transitions','pole'),1):
        z=np.load('cap/cut-cap-0-'+tag+'.npz')
        pts.append(z['jets'].reshape(-1,6,3)[:,0]);normals.append(z['N'].reshape(-1,3))
        groups.append(np.full(len(pts[-1]),k,int))
    return np.vstack(pts),np.vstack(normals),np.concatenate(groups)

def held_affine(mesh,X,src):
    import matplotlib.tri as tri
    xyz,n,group=src;uv=flat(xyz);f=mesh.fac.copy()
    e=mesh.u[f[:,1]]-mesh.u[f[:,0]];g=mesh.u[f[:,2]]-mesh.u[f[:,0]]
    neg=e[:,0]*g[:,1]-e[:,1]*g[:,0]<0
    f[neg]=f[neg][:,[0,2,1]]
    domain=tri.Triangulation(mesh.u[:,0],mesh.u[:,1],f)
    cell=domain.get_trifinder()(uv[:,0],uv[:,1]);ok=cell>=0
    v=uv[ok];r=norm(xyz[ok]);nu=n[ok];sg=xyz[ok]/r[:,None]
    base=1+dot(v,v);Y=sg+np.array([0.,1.,0.]);ds=np.stack([2*(np.array([1.,0.,0.])-v[:,0,None]*Y)/base[:,None],
        2*(np.array([0.,0.,1.])-v[:,1,None]*Y)/base[:,None]],axis=1)
    dr=-r[:,None]*np.einsum('nai,ni->na',ds,nu)/dot(nu,sg)[:,None]
    target=(2*r/base)[:,None,None]**2*np.eye(2)+dr[:,:,None]*dr[:,None,:]
    i,j,k=mesh.fac.T;DU=np.stack([mesh.u[j]-mesh.u[i],mesh.u[k]-mesh.u[i]],axis=2)
    DX=np.stack([X[j]-X[i],X[k]-X[i]],axis=2)
    DT=(DX@np.linalg.inv(DU))[cell[ok]]
    de=DT.transpose(0,2,1)@DT-target;wh=np.linalg.inv(np.linalg.cholesky(target))
    er=np.max(np.abs(np.linalg.eigvalsh(wh@de@wh.transpose(0,2,1))),axis=1)
    res={str(k):[int(sum(group[ok]==k)),*np.quantile(er[group[ok]==k],[.5,.95,.99,1]).tolist()] for k in np.unique(group[ok])}
    return dict(covered=int(np.sum(ok)),outside_polygon=int(np.sum(~ok)),all_original_sites=len(ok),error_by_chart=res)

def main():
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--seed',choices=['harmonic','physical'],required=True);cfg=p.parse_args()
    out=Path('out');out.mkdir(exist_ok=True)
    data=np.load('graphs/true-blw-upper-paths-0.055.npz');world=np.load('scalars/original.npz')
    history={};old=None;src=held_source()
    for width in (.083,.055):
        m=MaterialMesh(data,world,width)
        X=m.harmonic.copy() if cfg.seed=='harmonic' else m.oldfield.copy()
        if old is not None:
            from scipy.interpolate import LinearNDInterpolator
            shift=LinearNDInterpolator(old[0],old[1]-old[2],fill_value=0.)(m.u)
            X=m.X0+shift;X[:m.b]=m.H
        m.active(X);v=X[m.b:].ravel()
        control=m.evaluate(v,True,True);before=m.evaluate(v,True)
        rng=np.random.default_rng(731)
        u=rng.standard_normal(v.shape);u/=np.linalg.norm(u)
        eps=1.e-6;der=m.evaluate(v)[1]@u
        fd=(m.evaluate(v+eps*u)[0]-m.evaluate(v-eps*u)[0])/(2*eps)
        print('WHOLE_HARD_MESH_CONTROL',cfg.seed,width,json.dumps(control),json.dumps(before),der,fd,flush=True)
        if abs(fd-der)>3.e-6*(1+abs(fd)):raise ValueError('three-dimensional gradient mismatch')
        end=m.solve(X,out)
        history[str(width)]=dict(initial_geometry=control,starting=before,gradient_error=float(abs(fd-der)),accepted=m.hist,all_pairs=independent_geometry(m,end),held=held_affine(m,end,src),held_initial=held_affine(m,m.X0,src))
        print("INDEPENDENT_WHOLE_SPACE_GATE",width,json.dumps({k:history[str(width)][k] for k in ("all_pairs","held","held_initial")}),flush=True)
        (out/'direct-xyz-results.json').write_text(json.dumps(history,indent=2))
        old=(m.u,end,m.X0)
if __name__=='__main__':main()
