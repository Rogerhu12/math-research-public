"""Release the actual complete positive cap through its exact same-metric spindle family.

The old hard metric and both polar coordinate jets are retained at every aspect.
The soft ring carries the resulting physical differences and a compensating
height change. Whole-rim flux is recomputed on the modified physical fields.
"""
import ast,json,sys
from pathlib import Path
import numpy as np
from scipy.special import ellipeinc
from scipy.optimize import brentq,minimize_scalar
from scipy.interpolate import CubicHermiteSpline
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);bank=Path(sys.argv[3])
line=Path(cfg["dtn_source"]).read_text()
exec(compile(line[:line.index("reports=[evaluate")],cfg["dtn_source"],"exec"))
for node in ast.parse(Path(cfg["chart_source"]).read_text()).body:
    if isinstance(node,(ast.FunctionDef,ast.ClassDef)) and node.name in {"J","jj","smooth","pack"}:
        exec(compile(ast.Module([node],type_ignores=[]),cfg["chart_source"],"exec"))
cfg=config
smooth_w=np.load(next(bank.rglob("smooth-ambient-physical-harmonic-sphere-map-with-hard-two-jets.npz")))
import importlib.util
spec=importlib.util.spec_from_file_location("radial",cfg["radial_source"]);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
density=mod.HardLockedRadialDensity(period,smooth_w);Z=smooth_w["Q_six_global_rows"][middle:]
R=float(archive["spindle_R"]);h0=float(archive["spindle_a"])/R;tm=archive["top_inward_radius_coordinate"]
walls=archive["upper_wall_y"];side=archive["upper_core_height"];nh=len(walls);ns=len(side)
nc=nfull//4+1
# Select the original undeformed joined reference. The independently reconstructed flux-driven alternative is not mixed into these cap metrics.
fullW=world;WW=world[:,:nc].copy();zQ=Z[:,:nc];hardtop=mask[:,:nc]==3
hardY=float(WW[:,:,0,1][hardtop].min())
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def nrm(a):return np.linalg.norm(a,axis=-1)
def cap_change(W,h,support):
    xx,yy,zz=[J.arr(W[...,i]) for i in range(3)]
    active=(xx.v[...,0]**2+zz.v[...,0]**2<support**2)&(yy.v[...,0]>hardY-cfg["vertical_span"])
    idx=np.flatnonzero(active.ravel());flat=W.reshape(-1,6,3)
    carry=np.zeros_like(flat);lift=np.zeros((len(flat),6))
    x,y,z=[J.arr(flat[idx,:,i]) for i in range(3)]
    latv=z.v[:,0]/R
    for it in range(4):
        speed=np.sqrt(1-(h0*np.sin(latv))**2)
        latv-=(R*ellipeinc(latv,h0**2)-z.v[:,0])/(R*speed)
    sn,cs=np.sin(latv),np.cos(latv);speed=np.sqrt(1-(h0*sn)**2)
    lat=z.chain(latv,1/(R*speed),h0**2*sn*cs/(R**2*speed**4))
    cp=lat.cos();theta=h0*(x/(h0*R*cp)).asin()
    def spindle(a):
        sp=np.sqrt(1-(a*sn)**2)
        zval=R*ellipeinc(latv,a*a) if a<=1 else elliptic_on_branch(latv,a)
        height=lat.chain(zval,R*sp,-R*a*a*sn*cs/sp)
        return [a*R*cp*(theta/a).sin(),a*R*(cp*(theta/a).cos()-1),height]
    A=spindle(h);A0=spindle(h0);ri=.65
    w=(1-smooth((x*x+z*z-ri**2)/(support**2-ri**2)))*smooth((y-hardY+cfg["vertical_span"])/(cfg["vertical_span"]-.07))
    carry[idx]=pack([w*(a-a0) for a,a0 in zip(A,A0)])
    lift[idx]=w.v
    return carry.reshape(W.shape),lift.reshape(W.shape[:-1])
def elliptic_on_branch(lat,a):
    nodes,w=np.polynomial.legendre.leggauss(18);z=lat[:,None]*(nodes+1)/2
    if np.max(abs(a*np.sin(z)))>=1:raise ValueError("outside regular spindle")
    return R*lat/2*np.sum(w*np.sqrt(1-(a*np.sin(z))**2),axis=1)
def surface(base,carry,lift,dh):
    arr=base+carry;arr[...,1]+=dh*lift;return arr
def lengths(W):
    d=W[:,:,2];acc=W[:,:,5];f=nrm(d);dv=dot(d,acc)/f
    total=np.zeros(2)
    for start,coords in [(0,walls),(nh,side),(nh+ns,tm)]:
        a=CubicHermiteSpline(coords,f[start:start+len(coords)],dv[start:start+len(coords)],axis=0)
        # Only differences of lengths are used. The unmodified baseline cancels at the earlier charts.
        total+=a.integrate(coords[0],coords[-1])
    return total
base_axes=WW[:,[0,-1]];base_lengths=lengths(base_axes)
def balance(carry,lift):
    cc=carry[:,[0,-1]];ll=lift[:,[0,-1]]
    def f(q):
        dd=lengths(surface(base_axes,cc,ll,q))-base_lengths
        return float(dd[0]-dd[1])
    xx=np.linspace(-cfg["height_budget"],cfg["height_budget"],33);a=[f(q) for q in xx]
    roots=[]
    for i in range(len(xx)-1):
        if abs(a[i])<2.e-12:roots.append(xx[i])
        if a[i]*a[i+1]<0:roots.append(brentq(f,xx[i],xx[i+1],xtol=1.e-13))
    if roots:return min(roots,key=abs),True
    return xx[np.argmin(abs(np.array(a)))],False
def geom(W,Q,hard,dvalue):
    a,b=W[:,:,1],W[:,:,2];n=np.cross(b,a);n/=nrm(n)[:,:,None]
    G=W[:,:,1:3]@W[:,:,1:3].swapaxes(-1,-2);L=np.linalg.inv(np.linalg.cholesky(G))
    II=np.einsum("...ia,...a->...i",W[:,:,3:],n)[:,:,[0,1,1,2]].reshape(G.shape)
    k=np.linalg.eigvalsh(L@II@L.swapaxes(-1,-2))
    xx=W[:,:,0];ci=xx-cfg["radius"]*n;pv=ci.copy();pv[:,:,1]-=np.clip(ci[:,:,1],-3.16,3.16)
    T=L@Q[:,:,1:3];e=np.linalg.eigvalsh(T@T.swapaxes(-1,-2));er=np.max(abs(np.log(e)+dvalue[:,:,None]),axis=2)
    return dict(kappa=float(abs(k).max()),point_D=float(2*nrm(xx).max()),inner_D=float(2*(nrm(ci).max()+cfg["radius"])),
                support=float(dot(n,pv).min()),fixed_full_chart_log=float(er.max()),hard_positive_log=float(er[hard==3].max()))
def hval(Q):
    z=Q[:,:,0,1].ravel();a=np.empty_like(z)
    for i in range(0,len(z),6000):a[i:i+6000]=density.evaluate(z[i:i+6000])[0]
    return a.reshape(Q.shape[:2])
ell0=hval(zQ)
rows,cols,xx,n,faces,bnd,vals=make_mesh(cfg["stride"])
def harm(W):
    X=W[rows][:,cols,0].reshape(-1,3)
    u,E,gr,area,grad,_,res=harmonic_energy(X,faces,bnd,vals)
    L=4*E;ed=np.sqrt(np.diag(L));corr=L/(ed[None,:]*ed[:,None])
    return dict(peak_uniform_correlation=float(abs(corr[0,np.r_[1:6,7:12]]).max()),lower_cos2=float(corr[0,1]),conductance=float(L[0,0]),
                physical_residual=float(res)),L
results=[];storage=[];bestscore=np.inf
for w in cfg["horizontal_supports"]:
    for h in cfg["aspects"]:
        carry,lift=cap_change(WW,h,w);t,has_root=balance(carry,lift);W=surface(WW,carry,lift,t)
        G=geom(W,zQ,mask[:,:nc],ell0);dl=lengths(W[:,[0,-1]])-base_lengths
        feasible=has_root and G["kappa"]<=1/cfg["radius"] and max(G["point_D"],G["inner_D"])<=cfg["diameter"] and G["support"]>0
        rec=dict(aspect=h,world_support=w,height=t,equal_mirror_root=has_root,differential_length=dl.tolist(),
                 differential_mirror_residual=float(dl[0]-dl[1]),whole_geometry=G,finite_measured_feasible=bool(feasible))
        if feasible:
            H,E=harm(W);rec["harmonic"]=H
            if abs(h-h0)>1.e-10 and H["peak_uniform_correlation"]<bestscore:
                bestscore=H["peak_uniform_correlation"];choice=(h,w,t);Ebest=E.copy()
        results.append(rec);print("released same metric spindle cap",json.dumps(rec),flush=True)
if np.isfinite(bestscore):
    h,w,t=choice
    c,l=cap_change(fullW,h,w);U=surface(fullW,c,l,t);full=np.r_[U[:0:-1]*[1,-1,1],U];full[:middle,:,[2,4]]*=-1
    poles=archive["pole_six"].copy();poles[1,0,1]+=t;poles[0,0,1]-=t
    poles[1,3,1]=-h/R;poles[1,5,1]=-1/(h*R);poles[0,3,1]=1/(h*R);poles[0,5,1]=h/R
    G=geom(U,Z,mask,hval(Z))
    np.savez_compressed(out/"true-released-positive-cap-and-registered-physical-soft-sphere.npz",world_six_global_rows=full,
        pole_six=poles,hard_region=archive["hard_region"],source_spindle_aspect=h0,new_spindle_aspect=h,new_hard_cap_height=t,
        support_radius=w,full_harmonic_response=Ebest,registered_original_Q_artifact=16085160428,
        full_geometry=json.dumps(G),phase_candidates=json.dumps(results))
    print("released cap selected for physical comparison",json.dumps(dict(aspect=h,support_radius=w,height=t,geometry=G)),flush=True)
(out/"all-real-released-cap-and-height-candidates.json").write_text(json.dumps(results,indent=2)+"\n")
