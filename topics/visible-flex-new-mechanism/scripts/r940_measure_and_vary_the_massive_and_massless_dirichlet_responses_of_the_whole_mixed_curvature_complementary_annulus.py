"""Boundary energy, annulus modulus and near-isometry tests on both known patches' complete complement."""
from pathlib import Path
import json,sys,ast
import numpy as np
from scipy.ndimage import map_coordinates
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import base
# Reuse precisely the three primary finite-element operations, without the
# previous scientific input-loading code (which belongs to another annulus).
tree=ast.parse(Path('original_dn.py').read_text())
defs=[z for z in tree.body if isinstance(z,ast.FunctionDef) and z.name in ('assemble','harmonic_energy','shape_gradient')]
assert len(defs)==3
exec(compile(ast.Module(body=defs,type_ignores=[]),'pinned_fem','exec'))
OUT=Path('response');OUT.mkdir(exist_ok=True)
def dot(a,b):return np.sum(a*b,axis=-1)
def unit(x):return x/np.maximum(1e-20,np.linalg.norm(x,axis=-1))[...,None]
def circle_data(t,u):
    l=6-17*t/3;m=10-9.9*t;h=3.23-1.85*t;ang=np.pi/8+2.25*t
    R=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]])
    P,PN=base.cap_np(np.full(len(u),.054),u,l)
    s=(u/(2*np.pi)+3/8)%1*4;side=np.floor(s).astype(int);v=2*(s-side)-1
    x=np.choose(side,[.72*v,np.full(len(v),.72),-.72*v,np.full(len(v),-.72)])
    y=np.choose(side,[np.full(len(v),-.75),.75*v,np.full(len(v),.75),-.75*v])
    Q,QN=base.snp(np.c_[x,y],m,h,R)
    return P,Q,PN,QN
def polar(X,c):
    a=X-c;u=np.unwrap(np.arctan2(a[:,1],a[:,0]));v=np.arctan2(np.linalg.norm(a[:,:2],axis=1),a[:,2])
    return u,v,np.linalg.norm(a,axis=1)
def mesh(archive,t,n,m):
    Z=np.load(archive);X=Z['world'];c=np.array([0.,0.,-1.12+.60*t])
    rg=np.linalg.norm(X-c,axis=1)
    grid=np.vstack((np.full(144,rg[0]),rg[1:-1].reshape(71,144),np.full(144,rg[-1])))
    ext=np.pad(grid,((0,0),(8,8)),mode='wrap')
    def radius(ph,th):
        coord=np.vstack((th.ravel()*72/np.pi,(ph.ravel()%(2*np.pi))*144/(2*np.pi)+8))
        return map_coordinates(ext,coord,order=3,mode='nearest').reshape(th.shape)
    du=np.arange(4096)*2*np.pi/4096;P,Q,_,_=circle_data(t,du)
    pa,ta,ra=polar(P,c);pb,tb,rb=polar(Q,c)
    assert np.min(np.diff(pa))>0 and np.min(np.diff(pb))>0
    mat=np.arange(m)*2*np.pi/m;row=np.linspace(0,1,n+1)[:,None];P,Q,PN,QN=circle_data(t,mat)
    p0,v0,r0=polar(P,c);p1,v1,r1=polar(Q,c)
    ph=(1-row)*p0+row*p1
    vu=np.interp(ph.ravel(),pa,ta,period=2*np.pi).reshape(ph.shape)
    vl=np.interp(ph.ravel(),pb,tb,period=2*np.pi).reshape(ph.shape)
    th=(1-row)*vu+row*vl
    # Keep exact material colatitudes even when the FEM angular grid does not divide 4096.
    th=th+(v0-th[0])*(1-row)**12+(v1-th[-1])*row**12
    assert np.min(vl-vu)>.3
    di=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],axis=-1)
    raw=radius(ph,th);e0=r0-raw[0];e1=r1-raw[-1]
    # Register both exact boundary locations. Keep the interpolation adjustment local.
    rad=raw+e0*(1-row)**16+e1*row**16;Y=c+rad[...,None]*di
    assert max(np.max(np.abs(Y[0]-P)),np.max(np.abs(Y[-1]-Q)))<1e-11
    ids=np.arange((n+1)*m).reshape(n+1,m);nr=np.roll(ids,-1,axis=1)
    a,b,d,e=ids[:-1].ravel(),ids[1:].ravel(),nr[:-1].ravel(),nr[1:].ravel()
    faces=np.vstack((np.column_stack((a,b,d)),np.column_stack((d,b,e))))
    # The control basis has support strictly inside a complete material annulus.
    # It uses spherical directions, so corners of the lower rectangle do not
    # propagate to the prescribed physical perturbation.
    ta0=ta.max()+.025;ta1=tb.min()-.025
    assert ta1-ta0>.45
    v=np.clip((th-ta0)/(ta1-ta0),0,1);env=64*(v*(1-v))**3
    axis=np.polynomial.chebyshev.chebvander(2*v-1,5)
    harmonic=np.stack([np.ones_like(ph)]+[z(k*ph) for k in range(1,6) for z in (np.cos,np.sin)],axis=-1)
    B=(env[...,None,None]*axis[...,None]*harmonic[...,None,:]).reshape(len(rad.ravel()),-1)
    harmonic=np.column_stack([np.ones(m)]+[z(k*mat) for k in range(1,5) for z in (np.cos,np.sin)])
    values=np.zeros((2*m,18));values[:m,:9]=harmonic;values[m:,9:]=harmonic
    return dict(t=t,n=n,m=m,center=c,xyz=Y.reshape(-1,3),di=di.reshape(-1,3),basis=B,face=faces,
                boundary=np.r_[ids[0],ids[-1]],bc=values,angles=ph,colat=th,rad=rad,
                endpoint_error=float(max(np.max(np.abs(e0)),np.max(np.abs(e1)))),upper_normal=PN,lower_normal=QN)
def energies(mesh,coeff=None,levels=(0.,.5,3.,12.)):
    Y=mesh['xyz'];B=mesh['basis'];di=mesh['di']
    if coeff is not None:Y=Y+(B@coeff)[:,None]*di
    tri=mesh['face'];bc=mesh['bc'];bd=mesh['boundary'];K,grad,area=assemble(Y,tri)
    nr=len(Y);free=np.setdiff1d(np.arange(nr),bd)
    I=np.broadcast_to(tri[:,:,None],(len(tri),3,3));J=I.swapaxes(1,2)
    MT=(np.ones((3,3))+np.eye(3))/12
    M=coo_matrix(((area[:,None,None]*MT).ravel(),(I.ravel(),J.ravel())),shape=K.shape).tocsr()
    out=[]
    for lam in levels:
        mat=K+lam*M;U=np.zeros((nr,bc.shape[1]));U[bd]=bc
        U[free]=splu(mat[free][:,free].tocsc()).solve(-mat[free][:,bd]@bc)
        ul=U[tri];gu=(grad[:,1,None,:]*(ul[:,1]-ul[:,0])[:,:,None]+grad[:,2,None,:]*(ul[:,2]-ul[:,0])[:,:,None])
        action=mat@U;L=bc.T@action[bd];L=(L+L.T)/2
        out.append((lam,L,U,gu,action[bd],float(np.max(np.abs(action[free])))))
    return Y,grad,area,out
def white(L):
    v,E=eigh(L);active=v>max(v)*1e-9
    return E[:,active]/np.sqrt(v[active])
def calc(mesh,ref,coeff,need_grad=True):
    Y,grad,area,U=energies(mesh,coeff);G=np.zeros_like(Y);cost=0.;stats={}
    for (lam,L,sol,gu,bd,res),W in zip(U,ref):
        B=W.T@L@W;B=(B+B.T)/2;A=B-np.eye(len(B));ev=np.linalg.eigvalsh(B)
        cost+=np.sum(A*A)/(2*len(B)*len(U))
        stats[str(lam)]=dict(min_eig=float(ev.min()),max_eig=float(ev.max()),rms=float(np.linalg.norm(A)/np.sqrt(len(B))),
                             capacity=float(L[0,0]),capacity_log_radius_ratio=float(2*np.pi/L[0,0]) if lam==0 else None,residual=res)
        if not need_grad:continue
        H=(W@A@W.T)/(len(B)*len(U))
        # Spatial stress for Dirichlet plus the consistent linear-FE mass.
        local=sol[mesh['face']]
        z=np.einsum('tka,tkb->tab',np.einsum('ij,tja->tia',H,gu,optimize=True),gu,optimize=True)
        mass=(np.einsum('tai,ij,taj->t',local,H,local,optimize=True)+np.einsum('ti,ij,tj->t',local.sum(axis=1),H,local.sum(axis=1),optimize=True))/12
        tr=np.trace(z,axis1=1,axis2=2)+lam*mass
        for j in range(3):
            b=grad[:,j];force=area[:,None]*(tr[:,None]*b-2*np.einsum('tij,tj->ti',z,b))
            np.add.at(G,mesh['face'][:,j],force)
    load=mesh['basis'].T@dot(G,mesh['di'])
    stats['area']=float(area.sum())
    return float(cost),load,stats
def shape_numbers(mesh,c):
    Y=mesh['xyz']+(mesh['basis']@c)[:,None]*mesh['di'];tri=mesh['face']
    A=Y[tri];N=unit(np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]));r=mesh['rad'].ravel()+mesh['basis']@c
    support=dot(A.mean(axis=1)-mesh['center'],N)
    # Connectivity has one fixed orientation. An angular Jacobian never changes
    # sign while all perturbed radial coordinates remain positive.
    return dict(amplitude=float(np.max(np.abs(mesh['basis']@c))),rho_min=float(r.min()),rho_max=float(r.max()),
                min_signed_support=float(np.min(support)),endpoint_radial_correction=mesh['endpoint_error'])
def main():
    archives={float(np.load(p)['t']):p for p in Path('input').rglob('fixed-radius-deep-initial-whole-sphere.npz')}
    assert set(archives)=={0.,.5,1.}
    mode=sys.argv[1]
    report={}
    if mode=='baseline':
        for n,m in ((24,64),(48,128),(96,256)):
            ref=None;rows={}
            for t in (0.,.5,1.):
                mesh_=mesh(archives[t],t,n,m);Y,g,area,states=energies(mesh_)
                if ref is None:ref=[white(L) for l,L,*tail in states]
                rows[str(t)]={'boundary_snap':mesh_['endpoint_error'],'area':float(area.sum())}
                sav={}
                for (l,L,U,gu,rx,res),w in zip(states,ref):
                    ev=eigh(w.T@L@w,eigvals_only=True)
                    rows[str(t)][str(l)]=dict(lo=float(ev.min()),hi=float(ev.max()),E=float(L[0,0]),interior_residual=res)
                    sav['L_'+str(l)]=L;sav['flux_'+str(l)]=rx;sav['solution_'+str(l)]=U
                np.savez_compressed(OUT/('registered-response-%03d-%s.npz'%(m,t)),xyz=Y,faces=mesh_['face'],boundary=mesh_['boundary'],**sav)
            report[str(m)]=rows
    else:
        t=float(mode);n,m=22,56;work=mesh(archives[t],t,n,m);ref0=mesh(archives[0.],0.,n,m)
        ref=[white(s[1]) for s in energies(ref0)[3]]
        zero=np.zeros(work['basis'].shape[1]);v=np.random.default_rng(1804).normal(size=len(zero));v/=np.linalg.norm(v)
        initial,g,s0=calc(work,ref,zero);ad=float(g@v);fd=[]
        for step in (1e-4,2e-5):
            actual=(calc(work,ref,step*v,False)[0]-calc(work,ref,-step*v,False)[0])/(2*step);fd.append(actual)
        if abs(fd[-1]-ad)>1e-5*(1+abs(ad)):raise ValueError(('shape derivative',ad,fd))
        idx=np.indices((6,11));reg=(1+idx[0]**2+((idx[1]+1)//2)**2).ravel()*.001
        hist=[]
        def objective(c):
            val,grad,stats=calc(work,ref,c);hist.append((val,float(np.linalg.norm(c)),stats['area']))
            return val+.5*np.sum((reg*c)**2),grad+reg*reg*c
        sol=minimize(objective,zero,method='L-BFGS-B',jac=True,bounds=[(-.075,.075)]*len(zero),options=dict(maxiter=20,maxls=18,ftol=1e-13))
        c=sol.x;v,g,s1=calc(work,ref,c);held=mesh(archives[t],t,64,160);hb=mesh(archives[0.],0.,64,160)
        hr=[white(s[1]) for s in energies(hb)[3]]
        before=calc(held,hr,zero,False);after=calc(held,hr,c,False)
        report.update(phase=t,initial_work=initial,final_work=v,work_initial=s0,work_final=s1,ad=ad,fd=fd,
                      accepted_iterations=int(sol.nit),evaluations=int(sol.nfev),held_before=before[2],held_after=after[2],
                      held_costs=[before[0],after[0]],shape=shape_numbers(held,c))
        Y=held['xyz']+(held['basis']@c)[:,None]*held['di']
        np.savez_compressed(OUT/'actual-corrected-complete-annulus.npz',world=Y,faces=held['face'],coeff=c,history=hist,boundary=held['boundary'],phase=t)
    (OUT/'full-response.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
if __name__=='__main__':main()
