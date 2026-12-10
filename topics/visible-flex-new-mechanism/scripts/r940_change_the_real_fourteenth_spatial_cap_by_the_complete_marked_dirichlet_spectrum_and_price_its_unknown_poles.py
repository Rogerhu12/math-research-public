"""Differentiate the whole Dirichlet boundary energy of a marked triangulated world and change the chiral physical cap."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
from scipy.optimize import linprog
from r940_recover_a_smooth_positive_material_chart_from_two_full_disk_elliptic_maps_of_the_attained_fourteenth_polar_cap import (
    mesh,Bank,IntegralClock,ContactSupport,sphere_fields,TAU,Isothermal,LocalMap,audit)

class DiskEnergy:
    """faces uses a,b,c local coordinates, boundary lists the prescribed nodes. Each column of traces is one boundary function."""
    def __init__(self,faces,boundary,traces):
        self.f=np.asarray(faces,int);self.b=np.asarray(boundary,int);self.traces=np.asarray(traces)
    def solve(self,X):
        f=self.f;nv=len(X);P=X[f[:,1:]]-X[f[:,:1]]
        g=P@P.transpose(0,2,1);gi=np.linalg.inv(g);a=.5*np.sqrt(np.linalg.det(g))
        D=np.array([[-1.,1.,0.],[-1.,0.,1.]])
        Ke=(a[:,None,None]*D.T)@gi@D
        rows=np.broadcast_to(f[:,:,None],Ke.shape);cols=np.broadcast_to(f[:,None,:],Ke.shape)
        K=coo_matrix((Ke.ravel(),(rows.ravel(),cols.ravel())),shape=(nv,nv)).tocsc()
        i=np.setdiff1d(np.arange(nv),self.b)
        W=np.empty((nv,self.traces.shape[1]));W[self.b]=self.traces
        W[i]=splu(K[i][:,i]).solve(-K[i][:,self.b]@self.traces)
        E=self.traces.T@(K[self.b]@W)
        return (E+E.T)/2,(W,gi,a,P)
    def bilinear_vertex_load(self,state,u,v):
        """Return the exact derivative of u.T E v with respect to all vertex positions."""
        W,gi,a,P=state;f=self.f
        f0=W@u;f1=W@v;d0=f0[f[:,1:]]-f0[f[:,:1]];d1=f1[f[:,1:]]-f1[f[:,:1]]
        b0=np.einsum('nij,nj->ni',gi,d0);b1=np.einsum('nij,nj->ni',gi,d1)
        c=np.sum(b0*d1,axis=1);stress=c[:,None,None]*gi-b0[:,:,None]*b1[:,None,:]-b1[:,:,None]*b0[:,None,:]
        m=a[:,None,None]*(stress@P)
        out=np.zeros((len(W),P.shape[-1]))
        np.add.at(out,f[:,0],-m.sum(axis=1));np.add.at(out,f[:,1],m[:,0]);np.add.at(out,f[:,2],m[:,1])
        return out

def frames(ang,nm):
    return np.stack([f(j*ang)/np.sqrt(np.pi*j) for j in range(1,nm+1) for f in (np.cos,np.sin)],axis=1)

class PhysicalDisk:
    def __init__(self,S,C,x,nr,n,off):
        vs,f,_,_,bd=mesh(S,C,x,n,nr,off)
        self.O=C.O;dif=vs-C.O;self.orig=1/np.linalg.norm(dif,axis=1);self.om=dif*self.orig[:,None]
        az=np.arctan2(self.om[:,1],self.om[:,0]);el=np.arcsin(np.clip(self.om[:,2],-1,1))
        self.B=sphere_fields(az,el,C)[:,0,:];self.base=self.orig-self.B@x[:63]
        self.D=DiskEnergy(f,np.arange(n),frames(np.arctan2(bd[:,1],bd[:,0]),6))
        flat=np.vstack([(1-i/nr)*bd for i in range(nr)]+[np.zeros((1,2))])
        self.flat,_=self.D.solve(flat)
    def eval(self,x,grad=False):
        U=self.base+self.B@x[:63];E,state=self.D.solve(self.O+self.om/U[:,None]);v,V=eigh(E,self.flat)
        ans=dict(log=float(abs(np.log(v)).max()),spectrum=[float(v[0]),float(v[-1])],
            first_pair=(np.pi*E[:2,:2]).tolist(),nominal_distortion=float((abs(v*v-1)/(v*v+1)).max()))
        if not grad:return ans
        cols=[]
        for i in range(len(v)):
            load=self.D.bilinear_vertex_load(state,V[:,i],V[:,i]);du=-(load*self.om).sum(axis=1)/U**2
            cols.append(du@self.B/v[i])
        return ans,v,np.stack(cols)

def geometry_rows(bank,x):
    res,data=bank.evaluate(x,True)
    U,g,W,N,X,G,B,k,eig,cov,kc,jq,H,hc,sn,rn,V,support,pos=data
    Z=[];R=[]
    for side,sign,budget in [(0,-1.,0.),(1,1.,.996/.282701)]:
        ids=np.argpartition(sign*k[:,side],-160)[-160:];i=ids;t=bank.B[i];v=kc[i,:,side];vs,vp=v.T;q=(v*g[i]).sum(axis=1);kk=k[i,side]
        dg=(-2*np.sum(v*v,axis=1)/U[i]**3-4*q*q/U[i]**5)[:,None]*t[:,0]+2*(q/U[i]**4)[:,None]*(v[:,None,:]@t[:,1:3])[:,0]
        da=vs[:,None]**2*t[:,3]+(2*vs*vp)[:,None]*t[:,4]+vp[:,None]**2*t[:,5]
        dw=t[:,0]/U[i,None]+(U[i,None]*t[:,0]+(g[i,None,:]@t[:,1:3])[:,0])/W[i,None]**2
        grad=da/(U[i]*W[i])[:,None]-kk[:,None]*(dw+dg)
        Z.append(sign*grad);R.append(np.maximum(budget-sign*kk,0.))
    i=np.argpartition(pos,-100)[-100:]
    Z.append((-2*(X[i]*bank.omega[i]).sum(axis=1)/np.linalg.norm(X[i],axis=1)/U[i]**2)[:,None]*bank.B[i,0])
    R.append(np.maximum(2.8268-pos[i],0.))
    # Positive inward support normal derivative at the smallest stations.
    i=np.argpartition(support,100)[:100];t=bank.B[i];ni=N[i];om=bank.omega[i]
    dZ=om[:,:,None]*t[:,0,None,:]+bank.E[i].transpose(0,2,1)@t[:,1:3]
    dN=(dZ-ni[:,:,None]*(ni[:,None,:]@dZ))/W[i,None,None]
    AY=(X[i]-2*.282701*ni)*[1.,1.,.01]
    ds=(AY[:,None,:]@dN)[:,0]-(np.sum(ni*[1.,1.,.01]*om,axis=1)/U[i]**2)[:,None]*t[:,0]
    Z.append(-ds);R.append(np.maximum(support[i]-.002,0.))
    return np.vstack(Z),np.concatenate(R)

def path_prices(S,C,x,nr,n,order,off):
    from scipy.sparse.csgraph import dijkstra
    from scipy.spatial.distance import cdist
    X,f,_,_,bd=mesh(S,C,x,n,nr,off);nv=len(X);az=(np.arange(n)+off)*TAU/n
    w=np.sqrt(np.arange(nr+1)/nr)
    by=[];cols=[];A0=[];A1=[];W0=[];W1=[];part=[]
    for m in range(nr):
        for j in range(n):
            i=m*n+j;j2=m*n+(j+1)%n;ii=(m+1)*n+j if m+1<nr else nr*n
            by.extend((i,i));cols.extend((j2,ii))
            A0.extend((az[j],az[j]));A1.extend((az[j]+TAU/n,az[j]));W0.extend((w[m],w[m]));W1.extend((w[m],w[m+1]))
    ar=np.array;by,cols,A0,A1,W0,W1=map(ar,(by,cols,A0,A1,W0,W1));leng=np.zeros(len(by))
    tt,ww=np.polynomial.legendre.leggauss(order)
    for kind in (0,1,2):
        ix=np.flatnonzero((W0>0) if kind==2 else ((W0==0)&((W1==0) if kind==0 else (W1>0))))
        # At the transverse parabolic edge the physical normal derivative has a square-root singularity.
        # w=sqrt(y) removes it, and these subdivisions resolve the genuine delta=1e-16 saturation.
        splits=[0.,1e-8,1e-7,1e-6,1e-5,.0001,.001,.01,.1,1.] if kind==1 else [0.,1.]
        for lo,hi in zip(splits,splits[1:]):
            for ti,wi in zip(tt,ww):
                t=(lo+hi)/2+(hi-lo)*ti/2;av=A0[ix]+t*(A1[ix]-A0[ix]);zz=W0[ix]+t*(W1[ix]-W0[ix]);bd0=S.boundary(av)
                if kind==0:
                    length=np.linalg.norm(bd0['Xphi'][1],axis=1)*abs(A1[ix]-A0[ix])
                else:
                    yy=zz*zz*(np.pi/2-bd0['b']);v=bd0['b']+yy
                    P,N,R,e,g=S.world(av,yy,bd0);daz=A1[ix]-A0[ix]
                    dlat=(1-zz*zz)*bd0['bp']*daz+2*zz*(W1[ix]-W0[ix])*(np.pi/2-bd0['b'])
                    vp=np.cos(v)*daz
                    V=(R[:,0]*dlat+R[:,1]*vp)[:,None]*e+(R[:,1]*dlat+R[:,2]*vp)[:,None]*g
                    Y=P-C.O;rad=np.linalg.norm(Y,axis=1);om=Y/rad[:,None]
                    aa=np.arctan2(om[:,1],om[:,0]);el=np.arcsin(np.clip(om[:,2],-1,1))
                    from r940_change_the_actual_chiral_spatial_reciprocal_radius_and_positive_material_clock_with_the_complete_metric import sphere
                    _,ev,ep=sphere(aa,el);D=sphere_fields(aa,el,C)[:,:3]@x[:63]
                    psi=D[:,0];G=D[:,1,None]*ev+D[:,2,None]*ep
                    den=1+psi*rad;dDen=psi*np.sum(V*om,axis=1)+np.sum(G*V,axis=1)
                    length=np.linalg.norm(V/den[:,None]-Y*(dDen/den**2)[:,None],axis=1)
                leng[ix]+=wi*(hi-lo)/2*length
    weight=coo_matrix((np.r_[leng,leng],(np.r_[by,cols],np.r_[cols,by])),shape=(nv,nv)).tocsr()
    dist=dijkstra(weight,directed=False,indices=np.arange(n),min_only=True)
    chord=cdist(X,X[:n]).max(axis=1)
    eps=np.maximum(0.,(chord*chord-dist*dist)/(chord*chord+dist*dist))
    nearest=int(np.argmin(eps))
    disk=DiskEnergy(f,np.arange(n),bd);_,(U,_,_,_)=disk.solve(X);harm=int(np.linalg.norm(U,axis=1).argmin())
    def rec(i):return [int(i),float(chord[i]),float(dist[i]),float(eps[i]),X[i].tolist()]
    return dict(mesh=[nr,n,order],gauss_apex=rec(nv-1),near_harmonic_center=rec(harm),best_unknown=rec(nearest),
        passing_zero=int(np.sum(eps==0)),candidate_count=len(eps),min_edge_minus_chord=float((leng-np.linalg.norm(X[by]-X[cols],axis=1)).min()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());p=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    def find(name):return next(p.rglob(name))
    src=find('attained-physical-reciprocal-radius-material-clock-and-comparison-spd.npz')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['physical_sha']
    x=np.load(src)['coefficients'].copy()
    combined=np.load(find('physical-fourteenth-cap-and-smooth-disk-registrations.npz'))
    assert np.array_equal(combined['x'],x)
    S=ContactSupport(np.load(find('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(find('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    C=IntegralClock(S,{**cfg,'velocity_width':.08});iso=Isothermal(C.L,x[147:].reshape(-1,3))
    shape=[PhysicalDisk(S,C,x,*g) for g in cfg['energy_grids']]
    banks=[Bank(S,C,cfg,g) for g in (cfg['guard'],cfg['independent_grid'])]
    targets=[]
    for bk in banks:
        q,j=iso.data(bk.s,bk.u,x,C)
        for c in combined['layers']:q,j=LocalMap(float(combined['spacing'])).apply(q,j,c)
        targets.append((q,j))
    def costs(z):
        out=[]
        for bk,(q,j) in zip(banks,targets):
            ans,data=bk.evaluate(z,True);G=bk.J@data[5]@bk.J.transpose(0,2,1)
            out.append(dict(geometry=ans,registered=audit(q,j,G,iso)))
        return out
    def summary(z):return [k.eval(z) for k in shape]
    for k in cfg['pole_integrals']:
        report=path_prices(S,C,x,*k,.317)
        print(json.dumps(dict(attained_fourteenth_pole_paths=report)),flush=True)
    records=[];current=summary(x);geometry=costs(x)
    print(json.dumps(dict(initial_energy=current,initial_geometry=geometry)),flush=True)
    for it in range(cfg['physical_steps']):
        _,ev,load=shape[0].eval(x,True)
        if it==0:
            t=np.sin(np.arange(63)+.3);t/=np.linalg.norm(t);xp=x.copy();xm=x.copy();h=2e-6
            xp[:63]+=h*t;xm[:63]-=h*t
            value=(shape[0].eval(xp)['log']-shape[0].eval(xm)['log'])/(2*h)
            idx=np.argmax(abs(np.log(ev)));expect=np.sign(np.log(ev[idx]))*(load[idx]@t)
            print(json.dumps(dict(centered_derivative=value,envelope_derivative=expect)),flush=True)
            assert abs(value-expect)<1e-5*max(1,abs(expect))
        Z,R=zip(*[geometry_rows(b,x) for b in banks]);z=np.vstack(Z);r=np.concatenate(R)
        A=np.vstack((np.c_[load,-np.ones(len(ev))],np.c_[-load,-np.ones(len(ev))],np.c_[z,np.zeros(len(z))]))
        ans=linprog(np.r_[np.zeros(63),1],A_ub=A,b_ub=np.r_[-np.log(ev),np.log(ev),r],bounds=[(-.007,.007)]*63+[(0,None)],method='highs')
        if not ans.success:break
        trials=[];accepted=False
        for al in (1,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            z=x.copy();z[:63]+=al*ans.x[:-1];g=costs(z)
            good=all(o['geometry']['focal']<=max(.9998,b['geometry']['focal']+1e-6) and
                o['geometry']['min_k']>=min(-.0002,b['geometry']['min_k']-2e-5) and
                o['geometry']['support']>.001 and o['geometry']['D']<=2.827005 and
                o['registered'][0]<=b['registered'][0]+.00015 for o,b in zip(g,geometry))
            pr=summary(z) if good else None;trials.append([al,pr,g])
            if good and max(o['log'] for o in pr)<max(o['log'] for o in current)-5e-8:
                x=z;current=pr;geometry=g;accepted=True;break
        records.append(dict(accepted=accepted,trials=trials));print(json.dumps(dict(it=it+1,accepted=accepted,scale=al,price=current,geo=geometry)),flush=True)
        if not accepted:break
    np.savez_compressed(out/'complete-physical-dirichlet-cap-and-invertible-material-chart.npz',x=x,layers=combined['layers'],spacing=combined['spacing'])
    (out/'complete-physical-boundary-flux-spectrum-and-loads.json').write_text(json.dumps(dict(angular_orders=list(range(1,7)),energy=current,geometry=geometry,history=records)))
if __name__=='__main__':main()
