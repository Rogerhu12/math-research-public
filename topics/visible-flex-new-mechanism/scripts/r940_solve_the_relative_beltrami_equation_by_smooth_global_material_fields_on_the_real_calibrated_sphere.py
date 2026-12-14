"""Relative conformality in the true metric with smooth mirror-preserving sphere maps."""
from r940_export_the_three_full_open_endpoint_spheres_with_their_registered_cartesian_two_jets import *
from scipy.sparse.linalg import lsmr
import numpy as np
from scipy import sparse

class Jet:
    def __init__(self,x):
        self.j=np.asarray(x)
    def __add__(self,o):
        if not isinstance(o,Jet):
            k=self.j.copy();k[0]+=o;return Jet(k)
        return Jet(self.j+o.j)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.j)
    def __sub__(self,o):
        return self+(-o)
    def __rsub__(self,o):
        return (-self)+o
    def __mul__(self,o):
        if not isinstance(o,Jet):
            return Jet(self.j*o)
        a,b=self.j,o.j
        z=a[0]*b+b[0]*a
        z[0]=a[0]*b[0]
        z[3]+=2*a[1]*b[1];z[4]+=a[1]*b[2]+a[2]*b[1];z[5]+=2*a[2]*b[2]
        return Jet(z)
    __rmul__=__mul__

def unary(x,f,g,h):
    t=x.j[0];z=g(t)*x.j;z[0]=f(t);d=h(t)
    z[3]+=d*x.j[1]**2;z[4]+=d*x.j[1]*x.j[2];z[5]+=d*x.j[2]**2
    return Jet(z)

def variables(v,p):
    j=np.zeros((6,len(v)));j[0]=v;j[1]=1
    k=np.zeros_like(j);k[0]=p;k[2]=1
    return Jet(j),Jet(k)

def atan_yx(y,x):
    a,b=y.j,x.j;n=a[0]**2+b[0]**2
    u=b[0]/n;v=-a[0]/n
    aa=-2*a[0]*b[0]/n**2;bb=-aa;ab=(a[0]**2-b[0]**2)/n**2
    r=u*a+v*b;r[0]=np.arctan2(a[0],b[0])
    for q,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        r[q]+=aa*a[i]*a[j]+bb*b[i]*b[j]+ab*(a[i]*b[j]+a[j]*b[i])
    return Jet(r)

def trig(v,p):
    l=(1-v)*(np.pi/2)
    sn=lambda a:unary(a,np.sin,np.cos,lambda t:-np.sin(t))
    cs=lambda a:unary(a,np.cos,lambda t:-np.sin(t),lambda t:-np.cos(t))
    return sn(l),cs(l),sn(p),cs(p)

def grid_basis(v,p,step,active=None):
    tv,tp=variables(v,p);s,c,a,b=trig(tv,tp)
    M=np.stack([(s*b).j,(s*a).j,c.j],axis=1)
    n=int(np.ceil(1/step))+4
    dirs=[]
    for row in M[0]:
        t=row/step
        k=np.floor(t).astype(int)[:,None]+np.arange(-1,3)
        d=t[:,None]-k;r=abs(d);z=np.maximum(2-r,0.)
        val=np.where(r<=1,2/3-r*r+.5*r**3,z**3/6)
        first=np.where(r<=1,-2*d+1.5*d*r,-.5*np.sign(d)*z**2)/step
        second=np.where(r<=1,-2+3*r,z)/step**2
        dirs.append((abs(k),val,first,second))
    cols=[];entries=[]
    for i,j,k in np.ndindex(4,4,4):
        inds=[i,j,k]
        cols.append(sum(dirs[q][0][:,inds[q]]*n**(2-q) for q in range(3)))
        rows=[]
        for axis in range(3):
            _,val,d1,d2=dirs[axis];idx=inds[axis]
            z=d1[:,idx]*M[:,axis,:];z[0]=val[:,idx]
            z[3]+=d2[:,idx]*M[1,axis]**2
            z[4]+=d2[:,idx]*M[1,axis]*M[2,axis]
            z[5]+=d2[:,idx]*M[2,axis]**2
            rows.append(Jet(z))
        entries.append((rows[0]*rows[1]*rows[2]).j)
    indices=np.stack(cols,axis=1).ravel()
    mats=[]
    for vals in np.stack(entries,axis=2):
        mat=sparse.csr_matrix((vals.ravel(),indices,np.arange(len(v)+1,dtype=np.int32)*64),
                              shape=(len(v),n**3))
        mat.sum_duplicates();mat.eliminate_zeros();mats.append(mat)
    if active is None:
        active=np.unique(mats[0].indices)
    return [T[:,active].tocsr() for T in mats],active


def small_map(v,p,step,ids,co):
    x,y=variables(v,p);s,c,a,b=trig(x,y)
    mats,_=grid_basis(v,p,step,ids)
    A,B=[Jet(np.array([m@v1 for m in mats])) for v1 in co]
    ea=unary(A,np.exp,np.exp,np.exp);eb=unary(B,np.exp,np.exp,np.exp)
    X=ea*b;Y=eb*a
    length=unary(X*X+Y*Y,np.sqrt,lambda t:.5/np.sqrt(t),lambda t:-.25/t**1.5)
    q=1-atan_yx(s*length,c)*(2/np.pi);phi=atan_yx(Y,X)
    return np.array([q.j,phi.j])

def composition(outer,inner):
    # Component jets use (value,v,phi,vv,vphi,phiphi).
    v,p=inner;ans=np.zeros_like(outer)
    ans[:,0]=outer[:,0]
    for i in (1,2):
        ans[:,i]=outer[:,1]*v[i]+outer[:,2]*p[i]
    for k,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        ans[:,k]=(outer[:,1]*v[k]+outer[:,2]*p[k]+outer[:,3]*v[i]*v[j]+
                  outer[:,4]*(v[i]*p[j]+v[j]*p[i])+outer[:,5]*p[i]*p[j])
    return ans

def full_map(v,p,updates):
    q=np.array([j.j for j in variables(v,p)])
    for step,ids,co in reversed(updates):
        Q=small_map(q[0,0],q[1,0],step,ids,co)
        q=composition(Q,q)
    return q

def actual_at(data,v,p,t,updates):
    setup,old,plan,table,records,flat,field,axis,chart=data
    scale=axis.actual(t,1.);out=[];min_j=1.
    for i in range(0,len(v),220):
        a,b=v[i:i+220],p[i:i+220]
        hu=full_map(a,b,updates)
        min_j=min(min_j,float((hu[0,1]*hu[1,2]-hu[0,2]*hu[1,1]).min()))
        x=np.clip(hu[0,0],0.,.999999999);y=np.clip(hu[1,0],0.,np.pi/2)
        dst,J,H=chart_with_two_jets(chart,x,y,t)
        R=np.maximum(0.,dst[0]);A=np.clip(dst[1],0.,np.pi/2)
        phy=real_pose(setup,old,plan,table,records,R,A,t)
        shaped=field.map(flat.map(phy,R,A,t),R,A,t,1.)*scale[None,:,None]
        mid=compose_physical_jets(shaped,J,H).transpose(1,0,2)
        out.append(composition(mid,hu).transpose(1,0,2))
    return np.concatenate(out,axis=2),min_j

def normalize(M):
    e=np.linalg.norm(M[1],axis=0);b=(M[1]*M[2]).sum(axis=0)/e
    return e,b,np.sqrt((M[2]**2).sum(axis=0)-b*b)

def form(ref,Y):
    e,b,d=ref;u=Y[1]/e;w=(Y[2]-u*b)/d
    E=(u*u).sum(axis=0);F=(u*w).sum(axis=0);G=(w*w).sum(axis=0)
    return u,w,.5*(E-G),F,.5*(E+G)-1

def stats(ref,Y):
    _,_,x,y,z=form(ref,Y);sh=np.hypot(x,y)
    return dict(peak=1.e6*float(np.max(abs(z)+sh)),traceless=1.e6*float(sh.max()),
                trace_min=1.e6*float(z.min()),trace_max=1.e6*float(z.max()),
                trace_rms=1.e6*float(np.sqrt(np.mean(z*z))),
                traceless_rms=1.e6*float(np.sqrt(np.mean(sh*sh))))

def direction(v,p,M,Y,step):
    mats,active=grid_basis(v,p,step)
    Z,Zv,Zp=mats[:3];u0,u1=variables(v,p);s,c,a,b=trig(u0,u1)
    K=-(2/np.pi)*s*c;vdir=[K*b*b,K*a*a];pdir=[-a*b,a*b]
    ref=normalize(M);e,h,d=ref;u,w,x,y,z=form(ref,Y)
    B=[];row=lambda A,f:A.multiply(f[:,None]).tocsr()
    for q in range(2):
        V,P=vdir[q].j,pdir[q].j
        Dv=row(Z,V[0]);Dp=row(Z,P[0])
        dvv=row(Zv,V[0])+row(Z,V[1]);dvp=row(Zp,V[0])+row(Z,V[2])
        dpv=row(Zv,P[0])+row(Z,P[1]);dpp=row(Zp,P[0])+row(Z,P[2])
        first=sparse.csr_matrix(Dv.shape);cross=sparse.csr_matrix(Dv.shape)
        for comp in range(3):
            X=Y[:,comp,:]
            T=row(Dv,X[3])+row(Dp,X[4])+row(dvv,X[1])+row(dpv,X[2])
            S=row(Dv,X[4])+row(Dp,X[5])+row(dvp,X[1])+row(dpp,X[2])
            T=row(T,1/e);S=row(S-row(T,h),1/d)
            first+=row(T,u[comp])-row(S,w[comp])
            cross+=row(T,w[comp])+row(S,u[comp])
        B.append(sparse.vstack([first,cross],format="csr"))
    H=sparse.hstack(B,format="csr")
    # A relative target keeps the unperturbed identity exact on identical jets.
    # Equalize latitude blocks to keep the thin axial surgery represented.
    W=np.tile(np.sqrt(np.clip(e*d,np.quantile(e*d,.07),np.quantile(e*d,.93))),2)
    H=row(H,W)
    out=lsmr(H,-W*np.r_[x,y],damp=.002,atol=3.e-9,btol=3.e-9,maxiter=450)
    co=out[0].reshape(2,-1)
    co*=min(1.,.00024/max(1.e-20,float(abs(co).max())))
    return active,co,int(out[1]),int(out[2])

def flatten_grid(r,p):
    a,b=np.meshgrid(r,p,indexing="ij")
    return a.ravel(),b.ravel()

def experiment(setup,old,plan,table,records,flat,field,axis,chart):
    data=setup,old,plan,table,records,flat,field,axis,chart
    archive=np.load("actual-calibrated-time-slices.npz",allow_pickle=False)
    r,p,t=archive["radius"],archive["angle"],archive["time"]
    raw=archive["registered"]
    v,ang=flatten_grid(r,p);M=raw[-1].reshape(6,3,-1)
    ref=normalize(M)
    # Change every interior angle and most radial stations for the true remap.
    rr=np.unique(np.r_[0.,flat.eps/3,2*flat.eps/3,.00047,.0033,.0095,.036,.119,
                       (r[2:-1:2]+r[1:-2:2])/2,.989,.998,.9995])
    pp=np.r_[0.,(np.arange(44)+.5)*np.pi/88,np.pi/2]
    uv,ua=flatten_grid(rr,pp)
    H,_=actual_at(data,uv,ua,71.,[])
    testref=normalize(H)
    lane=int(sys.argv[-1])
    clocks=[0,3,7,11,13,15][lane::2]
    logs=[];save={}
    for i in clocks:
        Y=raw[i].reshape(6,3,-1)
        updates=[];st=stats(ref,Y);first=st.copy();best=st["traceless_rms"]
        for step in (.20,.135,.095):
            if t[i]==71.:
                break
            ids,co,status,count=direction(v,ang,M,Y,step)
            accepted=False
            for a in (1.,.35):
                candidate=updates+[(step,ids,a*co)]
                V,j=actual_at(data,v,ang,t[i],candidate);z=stats(ref,V)
                if z["traceless_rms"]<best-.00005:
                    updates=candidate;Y=V;st=z;best=z["traceless_rms"]
                    accepted=True
                    print("TRUE_RELATIVE_BELTRAMI",float(t[i]),step,a,j,status,count,z,flush=True)
                    break
            if not accepted:
                print("REJECTED_RELATIVE_BELTRAMI",float(t[i]),step,z,flush=True)
        B,j0=actual_at(data,uv,ua,t[i],[])
        V,j=actual_at(data,uv,ua,t[i],updates) if updates else (B,j0)
        E=V[0]-B[0];mark=np.max(abs(E[:,[0,len(pp)-1]]))
        N=np.cross(V[2].T,V[1].T).T;N/=np.linalg.norm(N,axis=0)
        L=np.array([1.,1.,.0491648])[:,None]
        result=dict(t=float(t[i]),train_before=first,train_after=st,
                    separate_before=stats(testref,B),separate_after=stats(testref,V),
                    grid_jac=float(j),axis_error=float(mark),true_flow=float(np.min(np.sum(N*L*(V[0]-.298648*N),axis=0))),
                    position_shift=float(np.linalg.norm(E,axis=0).max()),updates=len(updates))
        assert mark<3.e-9
        logs.append(result);print("ACTUAL_MARKED_CONFORMAL_TEST",json.dumps(result),flush=True)
        for k,(step,idx,c) in enumerate(updates):
            save["step_"+str(i)+"_"+str(k)]=step
            save["ids_"+str(i)+"_"+str(k)]=idx
            save["co_"+str(i)+"_"+str(k)]=c
    np.savez_compressed("beltrami-sphere-coefficients-"+str(lane)+".npz",**save)
    Path("beltrami-sphere-"+str(lane)+".json").write_text(json.dumps(logs,indent=2))

def main():
    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    flat=AxialChange(setup,old,plan,x,records)
    field=FreeField()
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    saved=np.load('real-cap-exchange.npz',allow_pickle=False)
    field.co=saved['world']
    chart=SmoothChart(np.array(setup.sites))
    chart.coefficients=[saved['radial'],saved['angular']]
    assert np.array_equal(chart.knots,saved['knots']) and np.array_equal(field.knots,saved['world_knots'])
    experiment(setup,old,plan,x,records,flat,field,axis,chart)

if __name__=="__main__":
    main()
