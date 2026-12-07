"""Move the actual joined sphere against its complete physical two-boundary harmonic response.

The unknowns change the soft physical surface. The harmonic test labels on both
interfaces remain fixed. The metric, full curvature pencils, diameter and capsule
support are reevaluated on the accepted physical fields.
"""
import ast,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);bank=Path(sys.argv[3])
src=Path(cfg["dtn_source"]).read_text()
# Restore the exact same mesh and registered harmonic traces.
exec(compile(src[:src.index("reports=[evaluate")],cfg["dtn_source"],"exec"))
for node in ast.parse(Path(cfg["chart_source"]).read_text()).body:
    if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in {"J","jj","smooth"}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg["chart_source"],"exec"))
from scipy.spatial import cKDTree
cfg=config
out=output
QW=world[:,:nfull//4+1].copy();WW=QW.reshape(-1,6,3);nc=QW.shape[1]
actualN=normals[:,:nc].reshape(-1,3);rw=cfg["radius"];diam=cfg["diameter"]
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def nrm(a):return np.linalg.norm(a,axis=-1)
def gate(W):
    x,y,z=[J.arr(W[...,k]) for k in range(3)]
    return smooth((y-1.187)/.32)*smooth((x*x+z*z-.651**2)/(.99**2-.651**2))
def choose():
    X=WW[:,0];ok=gate(WW).v[:,0]>.15
    ids=np.flatnonzero(ok)[::3]
    pts=X[ids];ix=[int(np.argmax(pts[:,1]))];d=nrm(pts-pts[ix[0]])**2
    for i in range(cfg["locations"]-1):
        k=int(np.argmax(d));ix.append(k);d=np.minimum(d,nrm(pts-pts[k])**2)
    ii=ids[ix];return X[ii],actualN[ii]
sites,directions=choose()
def basis(W,centers,dirs):
    X=W[:,0];tree=cKDTree(X);gateW=gate(W);rids=[];cids=[];vals=[]
    spacings=cfg["supports"];K=len(centers)
    for k,(center,n) in enumerate(zip(centers,dirs)):
        for js,r in enumerate(spacings):
            for sx,sz in [(1,1),(-1,1),(1,-1),(-1,-1)]:
                signs=np.array([sx,1,sz]);cc=center*signs;nn=n*signs
                ix=np.asarray(tree.query_ball_point(cc,r),int);active=gateW.v[ix,0]>0;ix=ix[active]
                if not len(ix):continue
                x=[J.arr(W[ix,...,j])-cc[j] for j in range(3)]
                t=1-sum(xx*xx for xx in x)/(r*r);w=(t*t)*(t*t)*J.arr(gateW.v[ix])
                a=w.v[:,:,None]*nn[None,None,:]
                rid=ix[:,None]*18+np.arange(18)[None,:]
                rids.append(rid.ravel());cids.append(np.full(rid.size,js*K+k));vals.append(a.ravel())
    dims=(18*len(W),K*len(spacings))
    if not vals:return coo_matrix(dims).tocsr()
    return coo_matrix((np.concatenate(vals),(np.concatenate(rids),np.concatenate(cids))),shape=dims).tocsr()
B=basis(WW,sites,directions);dim=B.shape[1]
def geom(W,reference_normal=actualN):
    a,b=W[:,1],W[:,2];N=np.cross(b,a);area=nrm(N);N/=area[:,None]
    if np.min(dot(N,reference_normal))<0:raise ValueError("physical normal inverted")
    T=W[:,1:3];G=T@T.swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G))
    II=np.einsum("nij,nj->ni",W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    k,v=np.linalg.eigh(L@II@L.swapaxes(1,2));v=L.swapaxes(1,2)@v
    x=W[:,0];c=x-rw*N;p=np.zeros_like(c);p[:,1]=np.clip(c[:,1],-3.16,3.16)
    support=dot(c-p,N)
    inequalities=np.stack([-rw*k[:,0]-1,rw*k[:,1]-1,2*nrm(x)-diam,2*nrm(c)+2*rw-diam,-support],axis=1)
    return N,area,k,v,c,p,inequalities
def geometry_jac(W,gg,ii,sel):
    N,area,k,v,c,p,ineq=gg
    BW=B[(18*ii[:,None]+np.arange(18)).ravel()].toarray().reshape(-1,6,3,dim)
    a,b=W[ii,1],W[ii,2]
    cross=np.cross(BW[:,2].transpose(0,2,1),a[:,None,:])+np.cross(b[:,None,:],BW[:,1].transpose(0,2,1))
    dN=(cross-np.einsum("nki,ni->nk",cross,N[ii])[:,:,None]*N[ii,None,:])/area[ii,None,None]
    dN=dN.transpose(0,2,1)
    dG=np.einsum("niak,nja->nijk",BW[:,1:3],W[ii,1:3]);dG+=dG.swapaxes(1,2).copy()
    dB=(np.einsum("niak,na->nik",BW[:,3:],N[ii])+np.einsum("nia,nak->nik",W[ii,3:],dN))[:,[0,1,1,2]].reshape(-1,2,2,dim)
    dk=[]
    for j in (0,1):
        vv=v[ii,:,j];dk.append(np.einsum("ni,nj,nijk->nk",vv,vv,dB-k[ii,j,None,None,None]*dG))
    dx=BW[:,0];dc=dx-rw*dN;dip=dc.copy()
    dip[np.abs(c[ii,1])<3.16,1]=0
    cx=c[ii];x=W[ii,0]
    dgs=np.stack([-rw*dk[0],rw*dk[1],2*np.einsum("ni,nik->nk",x/nrm(x)[:,None],dx),
                  2*np.einsum("ni,nik->nk",cx/nrm(cx)[:,None],dc),
                  -np.einsum("ni,nik->nk",N[ii],dip)-np.einsum("ni,nik->nk",cx-p[ii],dN)],axis=1)
    return dgs[np.arange(len(ii)),sel]
def geometry_report(g):
    N,area,k,v,c,p,C=g
    return dict(kappa=float(abs(k).max()),point_diameter=float(C[:,2].max()+diam),inner_ball_diameter=float(C[:,3].max()+diam),
                minimum_capsule_support=float(-C[:,4].max()),constraint_maxima=C.max(axis=0).tolist(),all_ok=bool(C.max()<=1.e-9))
def physical(c):return WW+(B@c).reshape(WW.shape)
# True fixed frequencies on two labels, with one common constant removed.
rows,columns,_,_,faces,bnd,values=make_mesh(cfg["stride"])
ids=(rows[:,None]*nc+columns).ravel();keys=np.array([0,1,2,3,4,5,7,8,9,10,11]);freq=angular_frequency[keys]
side=boundary_side[keys];values=values[:,keys]
uu,vv=np.triu_indices(len(keys))
BX=B[(18*ids[:,None]+np.arange(3)).ravel()]
def measure(W,deriv=True):
    x=W[ids,0];u,en,gr,area,grad,react,res=harmonic_energy(x,faces,bnd,values)
    E=4*en
    if deriv:
        J=[]
        for i,j in zip(uu,vv):
            f=4*shape_gradient(faces,area,grad,gr[:,i],gr[:,j],len(x))
            J.append(BX.T@f.ravel())
        return E,np.asarray(J)
    return E,None
def restore_reference():
    d=np.load(next(bank.rglob(f"whole-harmonic-soft-annulus-dtn-and-shape-action-{cfg['stride']}.npz")))
    x=WW[ids,0];u=d["harmonic_potentials"][:,keys]
    assert np.array_equal(rows,d["source_rows"]) and np.array_equal(columns,d["source_angular_ids"])
    _,grad,area=assemble(x,faces)
    a=u[faces]
    gs=grad[:,1,None,:]*(a[:,1]-a[:,0])[:,:,None]+grad[:,2,None,:]*(a[:,2]-a[:,0])[:,:,None]
    J=[]
    for i,j in zip(uu,vv):
        field=4*shape_gradient(faces,area,grad,gs[:,i],gs[:,j],len(x))
        J.append(BX.T@field.ravel())
    return d["full_energy"][np.ix_(keys,keys)],np.asarray(J)
raw,rawjac=restore_reference()
ell=2*np.pi/raw[0,0];M=np.zeros_like(raw);M[0,0]=2*np.pi/ell
for i in range(1,len(keys)):
    for j in range(1,len(keys)):
        if freq[i]==freq[j]:
            m=freq[i];M[i,j]=np.pi*m*(1/np.tanh(m*ell) if side[i]==side[j] else -1/np.sinh(m*ell))
scale=np.sqrt(M[uu,uu]*M[vv,vv])
def pair_report(E):
    err=(E[uu,vv]-M[uu,vv])/scale
    c=(E[0,1:]/np.sqrt(E[0,0]*np.diag(E)[1:]))
    return dict(maximum_normalized_block=float(abs(err).max()),block_l2=float(nrm(err)),uniform_cross_peak=float(abs(c).max()),
                uniform_cross_vector=c.tolist(),conductance=float(E[0,0]),max_pair=[int(keys[uu[abs(err).argmax()]]),int(keys[vv[abs(err).argmax()]])])
def active_sites(C,extra):
    ans=set(extra);allid=np.arange(len(WW)).reshape(QW.shape[:2])
    for row in np.array_split(np.arange(len(QW)),16):
        for col in np.array_split(np.arange(nc),7):
            i=allid[np.ix_(row,col)].ravel()
            for j in range(5):ans.add((int(i[C[i,j].argmax()]),j))
    return np.array(sorted(ans),dtype=int)
def try_steps():
    coeff=np.zeros(dim);E,J=raw,rawjac
    res=[];extra=set();g0=geom(WW);print("initial true complete shape and response",json.dumps([geometry_report(g0),pair_report(E)]),flush=True)
    weight=np.ones(len(uu));weight[uu==0]=2
    weight[(uu==0)&(vv==0)]=.7
    fixedscale=weight/scale
    for it in range(cfg["max_steps"]):
        W=physical(coeff);gg=geom(W);A=J*fixedscale[:,None];err=(E[uu,vv]-M[uu,vv])*fixedscale
        use=active_sites(gg[-1],extra);g=geometry_jac(W,gg,use[:,0],use[:,1]);gval=gg[-1][use[:,0],use[:,1]]
        nz=nrm(g)>1.e-11;g=g[nz];gval=gval[nz]
        gnorm=nrm(g);g/=gnorm[:,None];bound=np.maximum(0.,-.72*gval/gnorm)
        sv=np.linalg.svd(A[uu==0],compute_uv=False)
        H=A.T@A+cfg["ridge"]*np.eye(dim);h=A.T@err
        widths=np.full(dim,cfg["coefficient_step"]);delta=None
        for rep in range(3):
            qq=minimize(lambda q:.5*q@H@q+h@q,np.zeros(dim),jac=lambda q:H@q+h,method="SLSQP",
                        bounds=list(zip(-widths,widths)),constraints=[dict(type="ineq",fun=lambda q:bound-g@q,jac=lambda q:-g)],
                        options=dict(ftol=2e-12,maxiter=260,disp=False))
            d=qq.x
            if np.dot(h,d)>=-1.e-15:widths*=.33;continue
            for fac in [1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625]:
                new=coeff+fac*d;newW=physical(new);ng=geom(newW);mx=ng[-1].max()
                if mx>5.e-9:
                    for j in range(5):
                        v=ng[-1][:,j];iii=np.flatnonzero(v>2.e-9)
                        for ix in iii[np.argsort(v[iii])[-6:]]:extra.add((int(ix),j))
                    continue
                candidate,_=measure(newW,False);newerr=(candidate[uu,vv]-M[uu,vv])*fixedscale
                if newerr@newerr < err@err-1.e-7*abs(fac*np.dot(h,d)):
                    delta=(new,newW,ng,candidate,fac);break
            if delta is not None:break
            # Add the physical violators as cuts before the next solve at this same state.
            use=active_sites(gg[-1],extra);g=geometry_jac(W,gg,use[:,0],use[:,1]);gval=gg[-1][use[:,0],use[:,1]]
            nz=nrm(g)>1.e-11;g=g[nz];gval=gval[nz];gnorm=nrm(g);g/=gnorm[:,None]
            bound=np.maximum(0.,-.72*gval/gnorm);widths*=.65
        rec=dict(iteration=it,harmonic_uniform_singular_values=sv.tolist(),fresh_physical_geometry_constraints=len(g),
                 direction_infinity=float(abs(d).max()),qp_success=bool(qq.success))
        if delta is None:
            rec["accepted"]=False;res.append(rec);print("physical harmonic control",json.dumps(rec),flush=True);break
        coeff,newW,ng,E,fac=delta;rec.update(accepted=True,accepted_fraction=fac,shape=geometry_report(ng),harmonics=pair_report(E))
        res.append(rec);np.savez(out/"accepted-rim-shape-checkpoint.npz",coefficients=coeff,source_centers=sites,source_normal=directions,history=json.dumps(res));print("physical harmonic control",json.dumps(rec),flush=True)
        if it+1<cfg["max_steps"]:E,J=measure(newW,True)
    return coeff,res
def fine_test(Wquarter):
    r,c,x0,_,f,b,v=make_mesh(1);ind=(r[:,None]*nc+c).ravel()
    x=Wquarter[ind,0];u,en,gr,area,grad,_,res=harmonic_energy(x,f,b,v[:,keys]);E=4*en
    # Use the independently recomputed physical modulus and field of isopotentials.
    ell2=2*np.pi/E[0,0]
    levels=level_density(x,f,1-u[:,0],-gr[:,0],ell2)
    return E,levels,dict(ell=ell2,max_log_density_range=float((levels[:,3]-levels[:,2]).max()),max_angular_rms=float(levels[:,5].max()),residual=float(res))
co,history=try_steps()
if "previous_measured_uniform_peaks" in cfg:
    check=np.array([h["harmonics"]["uniform_cross_peak"] for h in history if h["accepted"]])
    expected=np.asarray(cfg["previous_measured_uniform_peaks"])
    if len(check)!=len(expected) or np.max(np.abs(check-expected))>5e-10:raise ValueError("original six physical steps did not replay")
    print("retained six physical coefficients recovered with response difference",float(np.max(abs(check-expected))),flush=True)
np.savez(out/"accepted-rim-shape-checkpoint.npz",coefficients=co,source_centers=sites,source_normal=directions,history=json.dumps(history))
best=physical(co);Efin,lev,lf=fine_test(best)
upper=world.copy()
for start in range(0,len(upper),24):
    Wpart=upper[start:start+24].reshape(-1,6,3)
    C=basis(Wpart,sites,directions)
    Wpart+=(C@co).reshape(Wpart.shape)
full=np.r_[upper[:0:-1]*[1,-1,1],upper];full[:middle,:,[2,4]]*=-1
# Report every station again in its actual material chart, without manufacturing the two angular mirrors from the quarter.
allg=geom(upper.reshape(-1,6,3),normals.reshape(-1,3))
summary=dict(accepted_steps=sum(s["accepted"] for s in history),initial_block=pair_report(raw),final_fine_block=pair_report(Efin),
             final_fine_density=lf,all_original_material_ring_stations=int(np.prod(full.shape[:2])),full_geometry=geometry_report(allg),
             unchanged_hard_six=float(abs(upper[mask!=0]-world[mask!=0]).max()),maximum_coefficient=float(abs(co).max()),
             maximum_world_motion=float(nrm(upper[:,:,0]-world[:,:,0]).max()))
print("whole measured smooth shape",json.dumps(summary),flush=True)
np.savez_compressed(out/"new-physical-soft-shape-and-two-hard-rim-responses.npz",world_six_global_rows=full,pole_six=archive["pole_six"],
    source_centers=sites,source_normal=directions,coefficients=co,physical_support_radii=cfg["supports"],original_rim_energies=raw,
    fine_rim_energies=Efin,cylinder_target=M,quarter_constant_response_original_jacobian=rawjac,selected_original_boundary_modes=keys,
    true_equipotential_density=lev,hard_region=archive["hard_region"],summary=json.dumps(summary),actual_steps=json.dumps(history))
(out/"complete-new-smooth-shape.json").write_text(json.dumps(dict(summary=summary,history=history),indent=2)+"\n")
