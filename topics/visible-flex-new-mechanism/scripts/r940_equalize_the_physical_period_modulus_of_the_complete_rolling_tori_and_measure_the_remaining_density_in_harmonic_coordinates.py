"""Period-normalized harmonic coordinates on the actual two-period rolling torus."""
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

import area as D


def periodic_nodes(n, m):
    V=D.V
    fixed=(V/2+D.f.SIDE)/2
    cuts=[0., V/2, D.f.SIDE, D.f.SIDE+V/2]
    for start in (0., V/2):
        for edge in (D.f.SIDE,V/2):
            cuts.extend(start+edge+j*D.f.SMOOTH/4 for j in (-4,-2,0,2,4))
    extra=np.mod(np.r_[cuts,fixed,fixed+V/2],V)
    # Reflection y->-y is v->(V/2+SIDE-v) mod V.
    vset=np.r_[fixed+np.arange(n)*V/n,extra,2*fixed-extra]
    vs=np.unique(np.round(np.mod(vset,V)/V,13))
    vs=vs[(vs<1-1e-11)]
    vs=vs[np.r_[True,np.diff(vs)>2e-11]]
    th=np.arange(m)/m
    offsets=np.linspace(-.19,.19,max(15,m//5))/(2*np.pi)
    u=np.unique(np.round(np.mod(np.r_[th,offsets,.5+offsets],1),13))
    u=u[u<1-1e-11]
    u=u[np.r_[True,np.diff(u)>2e-11]]
    return np.r_[vs,1.],np.r_[u,1.]


class Mesh:
    def __init__(self,n,m,order):
        self.x,self.y=periodic_nodes(n,m)
        x,y=self.x,self.y
        self.n,self.m=len(x)-1,len(y)-1
        n,m=self.n,self.m
        j,k=np.indices((n,m))
        self.ids=np.stack([((j+dj)%n)*m+(k+dk)%m for dj,dk in [(0,0),(1,0),(0,1),(1,1)]],axis=-1).reshape(-1,4)
        self.dx,self.dy=[a.flatten() for a in np.broadcast_arrays(np.diff(x)[:,None],np.diff(y)[None,:])]
        self.lo=np.stack(np.meshgrid(x[:-1],y[:-1],indexing='ij'),axis=-1).reshape(-1,2)
        self.scale=np.stack([self.dx,self.dy],axis=-1)
        nodes,weights=np.polynomial.legendre.leggauss(order)
        self.points=[];self.grad=[];self.weight=[]
        for un,wu in zip(nodes,weights):
            for vn,wv in zip(nodes,weights):
                a,b=(1+un)/2,(1+vn)/2
                self.points.append(self.lo+self.scale*[a,b])
                gx=np.array([b-1,1-b,-b,b])[None,:]/self.dx[:,None]
                gy=np.array([a-1,-a,1-a,a])[None,:]/self.dy[:,None]
                self.grad.append(np.stack([gx,gy],axis=-1))
                self.weight.append(self.dx*self.dy*wu*wv/4)
        self.ij=(np.broadcast_to(self.ids[:,:,None],(n*m,4,4)).ravel(),np.broadcast_to(self.ids[:,None,:],(n*m,4,4)).ravel())


class Field:
    def __init__(self,mesh,t):
        self.mesh=mesh
        self.beta=.075*t
        self.raw=[]
        for p in mesh.points:
            self.raw.append(self.raw_at(p,derivative=True))

    def raw_at(self,uv,derivative=False):
        v,u=D.V*uv[:,0],2*np.pi*uv[:,1]
        _,T,A,Z,sig,_,j,_=D.M.spine(v)
        def shear(P):
            P=P.copy()
            P[:,0]+=np.sin(self.beta)*P[:,2];P[:,2]*=np.cos(self.beta)
            return P
        def dual(P):
            P=P.copy()
            P[:,2]=(P[:,2]-np.sin(self.beta)*P[:,0])/np.cos(self.beta)
            return P
        direction=shear(A);LT=shear(T)
        da=LT*(D.V*j)[:,None]
        if derivative:
            co=np.cos(u);si=np.sin(u);k=D.RHO-D.R+D.AMP*co**768
            xc=(D.RHO-D.R)*co+D.AMP*co**769/769
            normal=dual(co[:,None]*A+si[:,None]*Z)
            length=np.linalg.norm(normal,axis=1);normal/=length[:,None]
            circum=-si[:,None]*A+co[:,None]*Z
            def transformed_normal_derivative(vector):
                d=dual(vector)
                return (d-normal*np.sum(normal*d,axis=1)[:,None])/length[:,None]
            dv=(sig+j*xc)[:,None]*LT+D.R*transformed_normal_derivative((co*j)[:,None]*T)
            du=k[:,None]*shear(circum)+D.R*transformed_normal_derivative(circum)
            return np.stack([dv*D.V,du*(2*np.pi)],axis=1),da
        W,N=D.raw(v,u,0.,self.beta)
        G=W[:,1:3,:]*np.array([D.V,2*np.pi])[None,:,None]
        return W[:,0],direction,G,da,N

    def solve(self,a,full=False):
        M=self.mesh;nn=M.n*M.m;ne=len(M.ids)
        ks=np.zeros((ne,4,4));rhs=np.zeros((ne,4,2));area=0.;blocks=[]
        for (tang,da),B,w in zip(self.raw,M.grad,M.weight):
            T=tang.copy();T[:,0]+=a*da
            gram=T@T.swapaxes(-1,-2)
            den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=-1)
            C=np.linalg.inv(gram)*den[:,None,None]
            wC=w[:,None,None]*C
            block=B@wC
            ks+=block@B.swapaxes(-1,-2);rhs-=block
            blocks.append(wC);area+=w@den
        stiff=coo_matrix((ks.ravel(),M.ij),shape=(nn,nn)).tocsc()
        b=np.zeros((nn,2))
        np.add.at(b,M.ids.ravel(),rhs.reshape(-1,2))
        pot=np.zeros((nn,2))
        pot[1:]=splu(stiff[1:,1:]).solve(b[1:])
        energy=np.zeros((2,2))
        for B,wC in zip(M.grad,blocks):
            J=pot[M.ids].swapaxes(-1,-2)@B+np.eye(2)
            energy+=np.sum(J@wC@J.swapaxes(-1,-2),axis=0)
        row=dict(a=float(a),area=float(area),H=energy.tolist(),det=float(np.linalg.det(energy)),residual=float(np.max(abs((stiff@pot-b)[1:]))))
        if full:return row,Chart(M,pot,self,a)
        return row


class Chart:
    def __init__(self,M,pot,field,a):
        self.M=M;self.field=field;self.a=a;self.pot=pot
        self.size=M.scale
        self.val=pot[M.ids]+M.lo[:,None,:]+M.scale[:,None,:]*np.array([[0,0],[1,0],[0,1],[1,1]])[None,:,:]
        self.base=self.val[:,0]
        self.e=self.val[:,1]-self.base;self.f=self.val[:,2]-self.base
        self.h=self.val[:,3]-self.val[:,1]-self.val[:,2]+self.base
        self.cent=np.mean(self.val,axis=1)
        self.tree=cKDTree(np.mod(self.cent,1.),boxsize=1.)
        corners=[np.stack([self.e+t*self.h,self.f+s*self.h],axis=-1)/M.scale[:,None,:] for s in (0,1) for t in (0,1)]
        self.det_min=min(float(np.min(np.linalg.det(x))) for x in corners)

    def inverse(self,targets):
        # Nearest cell centers initialize a periodic cell walk. Fall back to additional centers if needed.
        tg=np.mod(targets,1.);N=len(tg)
        answer=np.zeros((N,2));jac=np.zeros((N,2,2));pending=np.arange(N)
        candidates=self.tree.query(tg,k=18)[1]
        for guess in range(18):
            if not len(pending):break
            active=pending.copy();idx=candidates[active,guess].copy()
            for _ in range(38):
                g=tg[active]+np.rint(self.cent[idx]-tg[active]);u=np.full(len(active),.5);v=u.copy()
                for j in range(7):
                    d=self.base[idx]+self.e[idx]*u[:,None]+self.f[idx]*v[:,None]+self.h[idx]*(u*v)[:,None]-g
                    J=np.stack([self.e[idx]+self.h[idx]*v[:,None],self.f[idx]+self.h[idx]*u[:,None]],axis=-1)
                    step=np.linalg.solve(J,d[...,None])[...,0]
                    u-=step[:,0];v-=step[:,1]
                err=np.linalg.norm(self.base[idx]+self.e[idx]*u[:,None]+self.f[idx]*v[:,None]+self.h[idx]*(u*v)[:,None]-g,axis=-1)
                ok=(u>=-1e-8)&(u<=1+1e-8)&(v>=-1e-8)&(v<=1+1e-8)&(err<3e-10)
                if np.any(ok):
                    jdx=idx[ok];st=np.stack([u[ok],v[ok]],axis=-1)
                    answer[active[ok]]=self.M.lo[jdx]+self.M.scale[jdx]*st
                    jac[active[ok]]=J[ok]/self.M.scale[jdx,None,:]
                if np.all(ok):active=np.empty(0,dtype=int);break
                idx,u,v,active=idx[~ok],u[~ok],v[~ok],active[~ok]
                p,q=np.divmod(idx,self.M.m)
                idx=((p+np.sign(u-np.clip(u,0,1)).astype(int))%self.M.n)*self.M.m+(q+np.sign(v-np.clip(v,0,1)).astype(int))%self.M.m
            pending=active
        if len(pending):raise ValueError(f'could not invert {len(pending)} canonical points')
        X,A,T,da,N=self.field.raw_at(np.mod(answer,1.))
        T[:,0]+=self.a*da
        mat=np.linalg.solve(jac.swapaxes(-1,-2),T)
        gram=mat@mat.swapaxes(-1,-2)
        params=np.mod(answer,1.)
        W,NN=D.raw(params[:,0]*D.V,params[:,1]*2*np.pi,self.a,self.field.beta)
        check=float(np.max(np.abs(W[:,0]-(X+self.a*A))))
        if check>2e-9:raise ValueError(f'physical offset position {check}')
        second=-np.einsum('nj,nij->ni',NN,W[:,3:6])
        ii=second[:,[0,1,1,2]].reshape(-1,2,2)
        ii=ii*np.array([D.V,2*np.pi])[None,:,None]*np.array([D.V,2*np.pi])[None,None,:]
        invj=np.linalg.inv(jac)
        ii=invj.swapaxes(-1,-2)@ii@invj
        return params,X+self.a*A,NN,gram,ii,mat


def phase_table(firstX,lastX,firstd,lastd):
    shape=(32,96)
    F=firstX.reshape(shape+(3,));Y=lastX.reshape(shape+(3,))
    d=firstd.reshape(shape);e=lastd.reshape(shape)
    jump=[43,48,53]
    start=np.stack([np.linalg.norm(F-np.roll(F,-k,axis=1),axis=-1) for k in jump])
    end=np.stack([np.linalg.norm(Y-np.roll(Y,-k,axis=1),axis=-1) for k in jump])
    data=[]
    for i in range(shape[0]):
        for j in range(shape[1]):
            shifted=np.roll(e,(-i,-j),(0,1))
            rho_err=np.max(abs(shifted-d)/(shifted+d))
            changes=np.abs(np.roll(end,(-i,-j),(1,2))-start)/2
            mark=float(np.max(changes))
            data.append((float(rho_err),mark,i,j,int(np.argmax(changes))))
    eligible=[v for v in data if v[1]>=.3*9.903370]
    return dict(all_best=min(data),macro_best=min(eligible) if eligible else None,largest_mark=max(data,key=lambda v:v[1]),number_macro=len(eligible),sampled_phases=len(data),marks='same first coordinate and circumferential offsets 43,48,53 /96',idx='rho_error,finite_pair_lower,extra i/32, extra j/96, flattened pair index; extra offset added to the base t/4')

def work(n,m,order,full_times):
    mesh=Mesh(n,m,order);rows=[];save={};target=None
    canonical=np.stack(np.meshgrid(np.arange(32)/32+.0031,np.arange(96)/96+.0017,indexing='ij'),axis=-1).reshape(-1,2)
    previous=0.;firstX=None
    out=Path("result")
    for t in full_times:
        F=Field(mesh,float(t));oldmass=D.Mass(float(t),512)
        check=np.random.default_rng(101).uniform(0,1,(151,2))
        Gcheck,acheck=F.raw_at(check,True)
        _,_,Goracle,aoracle,_=F.raw_at(check,False)
        native_check=float(max(np.max(abs(Gcheck-Goracle)),np.max(abs(acheck-aoracle))))
        if native_check>2e-9:raise ValueError(f"closed-form tangent comparison {native_check}")
        old=F.solve(oldmass.a)
        if target is None:
            target=old['H'][0][0];A0=old['area'];root=0.;slope=0.
        else:
            # Conformal modulus is insensitive to a uniform final area scaling.
            def residual(a):return F.solve(a)['H'][0][0]-target
            d=.002
            slope=(residual(previous+d)-residual(previous-d))/(2*d)
            root=previous-residual(previous)/slope
            for _ in range(2):
                delta=residual(root)/slope;root-=delta
                if abs(delta)<5e-10:break
            if abs(residual(root))>3e-8:
                root=brentq(residual,previous-.07,previous+.07,xtol=1e-12)
        previous=root
        row,chart=F.solve(root,True)
        factor=np.sqrt(A0/row['area'])
        # Uniform translation on the flat torus is the only continuous conformal registration freedom.
        hxy=canonical.copy();hxy[:,1]+=t*.25
        print("ACTUAL_MODULUS_ROOT",n,m,float(t),root,row,chart.det_min,flush=True)
        base_record=dict(t=float(t),old_area_correcting_a=float(oldmass.a),old_modulus=old["H"][0][0],root_a=root,native_tangent_check=native_check,area_scale=float(factor),dEda=slope,true_sampled_curved_area=row["area"],H=row["H"],det=row["det"],linear_res=row["residual"],min_chart_J=chart.det_min)
        key=f"t{round(1000*t):04d}"
        save[key+"_periodic_potential"]=chart.pot.reshape(mesh.n,mesh.m,2)
        try:
            if chart.det_min<=0:raise ValueError("bilinear chart has a reversed cell corner")
            uv,X,N,G,II,tangents=chart.inverse(hxy)
        except (ValueError,np.linalg.LinAlgError) as exc:
            base_record["chart_failure"]=str(exc)
            rows.append(base_record)
            print("HARMONIC_CHART_FAILURE",base_record,flush=True)
            (out/f"partial-period-solves-{n}.json").write_text(json.dumps(rows,indent=2))
            continue
        X*=factor;G*=factor**2;II*=factor;tangents*=factor
        dens=np.sqrt(np.linalg.det(G))
        if t==0.:
            firstX=X.copy();firstG=G.copy();firstdens=dens.copy()
        if firstX is None:
            base_record['chart_failure']='initial layout has no positive chart for comparison'
            rows.append(base_record)
            continue
        inv=np.linalg.inv(np.linalg.cholesky(firstG))
        eig=np.linalg.eigvalsh(inv@G@inv.swapaxes(-1,-2))
        flatShape=G/dens[:,None,None];H=np.array(row['H'])
        iso=np.linalg.eigvalsh(np.linalg.cholesky(H).T@flatShape@np.linalg.cholesky(H))
        # Every tested pair is a genuine same-material witness at both ends.
        from scipy.spatial.distance import pdist
        chord=abs(pdist(X)-pdist(firstX));ij=int(np.argmax(chord))
        record=dict(t=float(t),old_area_correcting_a=float(oldmass.a),old_modulus=old['H'][0][0],root_a=root,area_scale=float(factor),dEda=slope,true_sampled_curved_area=row['area'],H=row['H'],det=row['det'],linear_res=row['residual'],min_chart_J=chart.det_min,dual_lower_numerical=row['H'][0][0]/row['det'],old_det=old['det'],old_dual_lower_numerical=old['H'][0][0]/old['det'],mean_density=float(np.mean(dens)),density_minmax=[float(np.min(dens/firstdens)),float(np.max(dens/firstdens))],flat_shape_minmax=[float(iso.min()),float(iso.max())],same_material_gram=[float(eig.min()),float(eig.max())],pair_lower=float(chord[ij]/2),pair_condensed_index=ij)
        if t==1.:record["translation_scan"]=phase_table(firstX,X,firstdens,dens)
        rows.append(record)
        (out/f'partial-period-solves-{n}.json').write_text(json.dumps(rows,indent=2))
        print('HARMONIC_TRUE_ROLLING_TORUS',n,m,json.dumps(record),flush=True)
        key=f't{round(1000*t):04d}'
        save[key+'_canonical_preimage']=uv
        save[key+'_X']=X;save[key+'_N']=N;save[key+'_native_G_in_canonical']=G
        save[key+'_native_II_in_canonical']=II;save[key+'_tangents_in_canonical']=tangents
        save[key+'_periodic_potential']=chart.pot.reshape(mesh.n,mesh.m,2)
    save['v_fraction_grid']=mesh.x;save['angle_fraction_grid']=mesh.y;save['canonical_base']=canonical
    return rows,save


def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    allrows=[]
    for i,(n,m,order,times) in enumerate([(40,80,2,[0.,.5,1.]),(76,160,2,np.linspace(0,1,9)),(128,256,3,[0.,.5,1.])]):
        rows,saved=work(n,m,order,times)
        np.savez_compressed(out/f'physical-torus-harmonic-period-map-{i}.npz',**saved)
        allrows.append(rows)
        (out/'whole-period-measurements.json').write_text(json.dumps(dict(seconds=time.monotonic()-tic,layouts=allrows),indent=2)+'\n')
    print('PERIOD_NORMALIZED_TORUS_DONE',time.monotonic()-tic,flush=True)

if __name__=='__main__':main()
