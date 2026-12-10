"""Define and certify a new fixed C2 rotational initial sphere from one saved profile.

The canonical data are the saved binary64 nodes below. Radius is its quintic
two-jet Hermite interpolant. Height and material twist are exact integrals of
their cubic Hermite first derivatives. This is a new fixed geometry, not a
claim that trapezoidal samples equal an exact angular mean. Arb encloses every
whole meridian cell, including a factored Cartesian pole. A separate finite
comparison reprices the unchanged actual 2e7/82e97 physical world against this g0.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from flint import arb,ctx
import r940_price_the_actual_complete_angular_mean_as_a_new_rotational_initial_reference as prior
ctx.prec=192

def emit(tag,value):print(tag+" "+json.dumps(value,allow_nan=False),flush=True)
def lo(x):return math.nextafter(float(arb(x).lower()),-math.inf)
def hi(x):return math.nextafter(float(arb(x).upper()),math.inf)
def hull(a):
    low=min(lo(v) for v in a);high=max(hi(v) for v in a)
    c=(arb(low)+arb(high))/2;r=(arb(high)-arb(low))/2
    return arb(c,r.upper())
def deriv(b,h):
    n=len(b)-1
    return [n*(b[i+1]-b[i])/h for i in range(n)]
def split(b):
    rows=[list(b)]
    while len(rows[-1])>1:rows.append([(a+c)/2 for a,c in zip(rows[-1][:-1],rows[-1][1:])])
    return [r[0] for r in rows],[r[-1] for r in rows[::-1]]
def quintic(v,w,h):
    f,d,dd=v;g,e,ee=w
    return [f,f+h*d/5,f+2*h*d/5+h*h*dd/20,
            g-2*h*e/5+h*h*ee/20,g-h*e/5,g]
def cubic(v,w,h):
    f,d=v;g,e=w
    return [f,f+h*d/3,g-h*e/3,g]
def integrate(b,h,initial):
    a=[initial];n=len(b)
    for c in b:a.append(a[-1]+h*c/n)
    return a

def define(profile,cfg,out):
    t=np.asarray(profile["t"],np.longdouble)
    H=np.asarray(profile["original_mean_and_derivatives"],np.longdouble)
    E,F,G,Ep,Fp,Gp,Gpp=H.T
    R=np.sqrt(G);Rt=Gp/(2*R);Rtt=Gpp/(2*R)-Gp*Gp/(4*R**3)
    Q=E-F*F/G-Rt*Rt
    Qt=Ep-2*F*Fp/G+F*F*Gp/G**2-Gp*Gpp/(2*G)+Gp**3/(4*G**2)
    if np.any(Q<=0):raise ArithmeticError("the saved defining samples lost their positive height root")
    b=np.longdouble(str(cfg["reference_seam_b"]));a=np.longdouble(str(float(profile["compression"])))
    x=np.clip((np.cos(t)-b)/(1-b),0,1)
    chi=x**3*(10-15*x+6*x*x);chit=-30*x*x*(1-x)**2*np.sin(t)/(1-b)
    c=1-a*chi;ct=-a*chit
    Zs=c*np.sqrt(Q);Zss=-ct*np.sqrt(Q)-c*Qt/(2*np.sqrt(Q))
    As=-F/G;Ass=Fp/G-F*Gp/G**2
    L=float(np.pi/2);s=np.asarray(np.longdouble(L)-t,float)
    r=np.asarray(np.column_stack((R,-Rt,Rtt)),float)
    z=np.asarray(np.column_stack((Zs,Zss)),float)
    twist=np.asarray(np.column_stack((As,Ass)),float)
    # These are defining endpoint replacements, not an inherited exact-mean claim.
    s[0]=0.;r[0]=[1.,0.,0.];z[0]=[1.,0.];twist[0]=[0.,0.]
    h=L-s[-1]
    if h<=0:raise ArithmeticError("no nonzero polar patch")
    r=np.vstack((r,[0.,-r[-1,0]/h,0.]))
    z=np.vstack((z,[0.,-z[-1,0]/h]))
    twist=np.vstack((twist,[0.,-twist[-1,0]/h]))
    s=np.r_[s,L]
    if not np.isfinite(np.c_[r,z,twist]).all() or np.any(np.diff(s)<=0):
        raise ArithmeticError("invalid canonical binary64 profile nodes")
    path=out/"actual-fixed-C2-rotational-initial-data.npz"
    np.savez_compressed(path,meridian_s=s,radius_two_jets=r,height_first_two_jets=z,
        twist_first_two_jets=twist,waist_height_rational=np.array([1,40],dtype=np.int64),
        source_profile_sha=cfg["profile_member_sha"],
        definition="Exact binary64 nodes; quintic radius Hermite; exact integral of cubic height/twist derivative Hermite; exact reflected caps and cylinder")
    return s,r,z,twist,dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def pieces(s,r,z,twist):
    Z=arb(1)/40;A=arb(0);result=[];numeric=[[],[],[]]
    for i in range(len(s)-1):
        h=arb(float(s[i+1]))-arb(float(s[i]))
        R=quintic([arb(float(v)) for v in r[i]],[arb(float(v)) for v in r[i+1]],h)
        Rp=deriv(R,h);Rpp=deriv(Rp,h)
        Zp=cubic([arb(float(v)) for v in z[i]],[arb(float(v)) for v in z[i+1]],h)
        Zpp=deriv(Zp,h);zz=integrate(Zp,h,Z);Z=zz[-1]
        Ap=cubic([arb(float(v)) for v in twist[i]],[arb(float(v)) for v in twist[i+1]],h)
        aa=integrate(Ap,h,A);A=aa[-1]
        b=[R,Rp,Rpp,zz,Zp,Zpp]
        if i==len(s)-2:
            # R=(1-x)Rbar and Zs=(1-x)Zbar on the last original cell.
            # Their quotient is regular at the pole and on all of its subcells.
            b.extend([[5*R[k]/(5-k) for k in range(5)],
                      [3*Zp[k]/(3-k) for k in range(3)]])
        result.append(b)
        for bank,co in zip(numeric,(R,zz,aa)):bank.append([float(v.mid()) for v in co])
    polynomials=[BPoly(np.asarray(co).T,s,extrapolate=False) for co in numeric]
    return result,polynomials,dict(height=[lo(Z),hi(Z)],twist=[lo(A),hi(A)])

def cell_price(b,rho,az):
    R,Rp,Rpp,Z,Zp,Zpp=map(hull,b[:6])
    V=Rp**2+Zp**2
    if lo(V)<=0:return None
    speed=V.sqrt()
    if len(b)==8:
        rb,zb=map(hull,b[6:])
        if lo(rb)<=0 or lo(zb)<=0:return None
        kp=abs(zb/(rb*speed))
        radial_positive=lo(rb);height_positive=lo(zb)
    else:
        if lo(R)<=0 or lo(Zp)<=0:return None
        kp=abs(Zp/(R*speed))
        radial_positive=lo(R);height_positive=lo(Zp)
    km=abs((Rp*Zpp-Zp*Rpp)/(V*speed))
    support=(R*Zp-az*Z*Rp)/speed-rho*(Zp**2+az*Rp**2)/V
    diameter=2*(R**2+Z**2).sqrt()
    return dict(focal=hi(rho*km.max(kp)),support=lo(support),D=hi(diameter),
                speed_squared=lo(V),radial_factor=radial_positive,height_factor=height_positive)

def certify(all_pieces,cfg,out):
    rho=arb(cfg["radius_numerator"])/cfg["radius_denominator"]
    az=arb(1)/100;diameter=cfg["initial_diameter_ceiling"]
    bound=dict(focal=0.,support=math.inf,D=0.,speed_squared=math.inf,
               radial_factor=math.inf,height_factor=math.inf)
    counts=dict(visited=0,accepted=0,split=0);unresolved=[];worst={}
    stack=[(i,0,0,b) for i,b in enumerate(all_pieces)]
    while stack:
        index,depth,address,b=stack.pop();counts["visited"]+=1
        price=cell_price(b,rho,az)
        ok=price is not None and price["focal"]<1 and price["support"]>0 and price["D"]<diameter
        if ok:
            counts["accepted"]+=1
            for k,v in price.items():
                greater=k in ("focal","D")
                if (v>bound[k]) if greater else (v<bound[k]):
                    bound[k]=v;worst[k]=[index,depth,address]
        elif depth<int(cfg["maximum_interval_depth"]) and counts["visited"]<int(cfg["maximum_interval_visits"]):
            children=[split(co) for co in b]
            stack.append((index,depth+1,2*address+1,[q[1] for q in children]))
            stack.append((index,depth+1,2*address,[q[0] for q in children]))
            counts["split"]+=1
        else:
            unresolved.append(dict(original_cell=index,depth=depth,address=address,price=price))
        if len(unresolved)>=100:
            unresolved.append(dict(unvisited_cells=len(stack)));break
    # The cylinder has exact outward unit normal (cos u,sin u,0).
    cyl=dict(focal=float(cfg["radius_numerator"]/cfg["radius_denominator"]),
             support=lo(1-rho),D=hi(2*(1+(arb(1)/40)**2).sqrt()))
    bound["focal"]=max(bound["focal"],cyl["focal"])
    bound["support"]=min(bound["support"],cyl["support"])
    bound["D"]=max(bound["D"],cyl["D"])
    result=dict(precision_bits=ctx.prec,counts=counts,whole_meridian_bounds=bound,worst_cells=worst,
        cylinder=cyl,unresolved=unresolved,
        continuous_geometry_pass=not unresolved and not stack and bound["focal"]<1 and bound["support"]>0 and bound["D"]<diameter,
        definition="Exact rational Hermite operations on literal binary64 nodes; integrated heights enclosed at 192 bits",
        scope="Complete new fixed initial sphere only. Positive-linear-flow theorem gives the full normal tube if every cell passes. No terminal curve or time family is transferred.")
    (out/"actual-fixed-initial-continuous-geometry.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_FIXED_INITIAL_GEOMETRY",result);return result

class FixedReference:
    def __init__(self,s,polynomials):
        self.s=s;self.R,self.Z,self.A=polynomials;self.L=float(s[-1])
    def meridian(self,s):
        return self.R(s),self.Z(s),self.A(s)
    def metric_t(self,t):
        s=self.L-np.asarray(t,float)
        R=self.R(s);rp=self.R(s,1);zp=self.Z(s,1);ap=self.A(s,1)
        return rp*rp+zp*zp+R*R*ap*ap,-R*R*ap,R*R
    def metric_x(self,x,b):
        y=b+(1-b)*np.asarray(x,float);t=np.arccos(y);sn=np.sin(t)
        E,F,G=self.metric_t(t);tx=-(1-b)/sn
        return E*tx*tx,F*tx,G

def finite_actual_prices(world,ref,cfg):
    rows=[]
    for i,(nr,nu) in enumerate(cfg["fixed_metric_checks"]):
        t=(np.arange(nr)+.371+.1*i)*ref.L/nr
        t=np.unique(np.r_[t,[2.**-j for j in range(5,14)],np.arccos(world.b),np.arccos(.985)])
        u=2*np.pi*(np.arange(nu)+.237+.137*i)/nu
        peak=0.;low=math.inf;high=-math.inf;where=None;sum2=0.;count=0
        for start in range(0,len(t),8):
            tt=t[start:start+8];F=world.jets(np.repeat(tt,nu),np.tile(u,len(tt)))
            U,V=F[1:3];Q=np.stack((U,V),axis=-1);G=Q.swapaxes(1,2)@Q
            a,b,c=ref.metric_t(tt)
            H=np.zeros((len(tt),2,2));H[:,0,0]=a;H[:,0,1]=H[:,1,0]=b;H[:,1,1]=c
            W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),nu,axis=0)
            lam=np.linalg.eigvalsh(W@G@W.swapaxes(1,2));err=np.max(abs(lam-1),axis=1)
            j=int(err.argmax())
            if err[j]>peak:
                peak=float(err[j]);where=[float(tt[j//nu]),float(u[j%nu])]
            low=min(low,float(lam.min()));high=max(high,float(lam.max()))
            sum2+=float(np.sum((lam-1)**2));count+=lam.size
        row=dict(grid=[len(t),nu],peak=peak,spectrum=[low,high],rms=math.sqrt(sum2/count),
                 worst_t_u=where,scope="Actual unchanged 2e7/82e97 field against this new fixed g0; finite check only")
        rows.append(row);emit("ACTUAL_NEW_FIXED_G0_PRICE",row)
    return rows

def save_mesh(ref,out,cfg):
    nr,nu=cfg["mesh_shape"];s=np.linspace(0,ref.L,nr+1)
    R,Z,A=ref.meridian(s);rings=[]
    for i in range(nr-1,-1,-1):rings.append([R[i],-Z[i],A[i]])
    for z in (-.0125,0.,.0125):rings.append([1.,z,0.])
    for i in range(nr):rings.append([R[i],Z[i],A[i]])
    rings=np.asarray(rings);u=2*np.pi*np.arange(nu)/nu
    angle=u[None,:]+rings[:,2,None]
    X=np.stack((rings[:,0,None]*np.cos(angle),rings[:,0,None]*np.sin(angle),
                np.broadcast_to(rings[:,1,None],angle.shape)),axis=-1).reshape(-1,3)
    bottom=len(X);top=bottom+1;X=np.vstack((X,[0,0,-Z[-1]],[0,0,Z[-1]]))
    faces=[]
    for i in range(len(rings)-1):
        for j in range(nu):
            k=(j+1)%nu;a=i*nu+j;b=i*nu+k;c=(i+1)*nu+j;d=(i+1)*nu+k
            faces.extend(([a,b,c],[b,d,c]))
    for j in range(nu):
        k=(j+1)%nu;faces.append([bottom,k,j])
        faces.append([(len(rings)-1)*nu+j,(len(rings)-1)*nu+k,top])
    p=out/"actual-fixed-C2-initial-closed-sphere-mesh.npz"
    np.savez_compressed(p,xyz=X,faces=np.asarray(faces,np.int32))
    if p.stat().st_size>=5000000:raise ArithmeticError("the actual initial mesh exceeds five megabytes")
    return dict(name=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                bytes=p.stat().st_size,vertices=len(X),faces=len(faces))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);started=time.monotonic()
    p=next(root.rglob(cfg["profile_member_name"]))
    if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg["profile_member_sha"]:
        raise ArithmeticError("wrong actual compressed-profile input")
    data=np.load(p,allow_pickle=False)
    if float(data["compression"])!=.05:raise ArithmeticError("the chosen initial amplitude changed")
    s,r,z,a,member=define(data,cfg,out)
    cells,polynomials,pole=pieces(s,r,z,a)
    ref=FixedReference(s,polynomials);geometry=certify(cells,cfg,out)
    seed,world,m,layers,identity=prior.restore(cfg,root)
    for row in layers:world=prior.material.RegisteredWorld(world,m,row)
    world=prior.FullPosition(seed,world)
    prices=finite_actual_prices(world,ref,cfg);mesh=save_mesh(ref,out,cfg)
    result=dict(source_profile=cfg["profile_member_sha"],actual_input=identity,canonical_member=member,
        original_cells=len(cells),pole=pole,geometry=geometry,actual_fixed_g0_prices=prices,mesh=mesh,
        elapsed_seconds=time.monotonic()-started,
        scope="An explicit new fixed C2 initial geometry and its own full-domain certificate if successful. The unchanged terminal field is repriced against its induced g0. No common-g full-time construction is claimed.")
    (out/"actual-fixed-C2-initial-reference-result.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_FIXED_C2_INITIAL_FINAL",result)

if __name__=="__main__":main()
