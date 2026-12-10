"""Keep the exact protected hard metric while constructing one fixed C2 initial sphere.

This continues the saved outer profile, but replaces the incompatible first
waist clock by the original analytic hard revolution. Its terminal two-jets,
not rounded substitutes, are the first outer Hermite data. All height offsets
are exact integrals; interval enclosures and numerical evaluators are distinct.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly
from flint import arb,ctx
import r940_define_a_fixed_C2_rotational_initial_sphere_and_certify_its_entire_normal_tube as previous
prior=previous.prior
emit=previous.emit;lo=previous.lo;hi=previous.hi;hull=previous.hull
deriv=previous.deriv;split=previous.split;quintic=previous.quintic
cubic=previous.cubic;integrate=previous.integrate;cell_price=previous.cell_price
ctx.prec=192

def hard_endpoint():
    L=arb(141)/500;k=arb(7)/10;span=L/192
    Jmax=(k*L).cosh();Pmax=k*(k*L).sinh()
    # The complex disk estimate gives a genuine all-orders Taylor tail.
    radius=arb(1)/64;M=(arb(49)/100)*(1+(125*radius).exp())**2
    root=M.sqrt();bound=Jmax*(root*radius).cosh()+Pmax/root*(root*radius).sinh()
    ratio=span/radius;order=24
    tail=bound*ratio**(order+1)/(1-ratio)
    dtail=bound/radius*ratio**order*((order+1)/(1-ratio)+ratio/(1-ratio)**2)
    J=arb(1);P=arb(0);lower_sum=arb(0);upper_sum=arb(0)
    for i in range(192):
        x=i*span;e=(-125*x).exp()
        potential=[(arb(49)/100)*(int(n==0)-2*e*(-125)**n+e*e*(-250)**n)/math.factorial(n)
                   for n in range(order-1)]
        co=[J,P]
        for n in range(order-1):
            co.append(sum(potential[j]*co[n-j] for j in range(n+1))/((n+1)*(n+2)))
        j1=sum(co[n]*span**n for n in range(order+1))
        p1=sum(n*co[n]*span**(n-1) for n in range(1,order+1))
        j1=arb(j1,tail.upper());p1=arb(p1,dtail.upper())
        # The true J' is nonnegative and increasing. Both endpoint balls are
        # enclosures; the left/right sums enclose the exact height integral.
        lower_sum+=span*(1-p1**2).sqrt()
        upper_sum+=span*(1-P**2).sqrt()
        J,P=j1,p1
    low=lo(lower_sum);high=hi(upper_sum)
    height=arb(1)/40+arb((arb(low)+arb(high))/2,((arb(high)-arb(low))/2).upper())
    Jpp=(arb(49)/100)*(1-(-125*L).exp())**2*J
    b=arb(11)/20;c=1-b;lv=2*c*L/b;lvv=-lv
    speed=(1-P**2).sqrt()
    radius_jet=[J,P*lv,Jpp*lv**2+P*lvv]
    height_jet=[speed*lv,-P*Jpp/speed*lv**2+speed*lvv]
    rho=arb(143)/500;zmax=arb(1)/40+L
    lower_speed=(1-Pmax**2).sqrt()
    hard=dict(focal=hi(rho*(arb(1)).max((arb(49)/100)*Jmax/lower_speed)),
        support=lo(lower_speed-(arb(1)/100)*zmax*Pmax-rho),
        D=hi(2*(Jmax**2+zmax**2).sqrt()),
        J_upper=hi(Jmax),Jprime_upper=hi(Pmax),
        metric="dell^2+J(ell)^2 du^2 exactly; ell=(141/500)y/(11/20)",
        proof="0<=q<=.49 gives 1<=J<=cosh(.7ell), 0<=Jprime<=.7sinh(.7ell); exact revolution height derivative sqrt(1-Jprime^2)",
        interval_height_at_seam=[lo(height),hi(height)],
        terminal_J=[lo(J),hi(J)],terminal_Jprime=[lo(P),hi(P)],
        tail_per_cell=[hi(tail),hi(dtail)],analytic_cells=192,order=order)
    return radius_jet,height_jet,height,hard

def define(saved,cfg,out):
    L=float(saved["meridian_s"][-1]);s=saved["meridian_s"];t=L-s
    b=.55;c=1-b;y=np.cos(t);index=int(np.argmin(abs(y-b)))
    if abs(y[index]-b)>1e-13:raise ArithmeticError("the actual saved seam is missing")
    t=t[index:];r=np.asarray(saved["radius_two_jets"][index:],float).copy()
    z=np.asarray(saved["height_first_two_jets"][index:],float).copy()
    a=np.asarray(saved["twist_first_two_jets"][index:],float).copy()
    polar=np.sqrt(2/c)*np.sin(t/2);v=1-polar
    v[0]=0.;v[-1]=1.;polar[0]=1.;polar[-1]=0.
    sv=2*np.sqrt(c)/np.sqrt(2-c*polar**2)
    svv=-2*c*np.sqrt(c)*polar/(2-c*polar**2)**1.5
    rr=r.copy();rr[:,1]=r[:,1]*sv;rr[:,2]=r[:,2]*sv**2+r[:,1]*svv
    zz=z.copy();zz[:,0]=z[:,0]*sv;zz[:,1]=z[:,1]*sv**2+z[:,0]*svv
    aa=a.copy();aa[:,0]=a[:,0]*sv;aa[:,1]=a[:,1]*sv**2+a[:,0]*svv
    # The first row is deliberately not a rounded analytic endpoint: it is an
    # explicit placeholder, replaced by the exact hard-ODE expressions below.
    rr[0]=0.;zz[0]=0.;aa[0]=0.
    rr[-1,0]=0.;rr[-1,2]=0.;zz[-1,0]=0.;aa[-1,0]=0.
    if np.any(np.diff(v)<=0) or rr[-1,1]>=0 or not np.isfinite(np.c_[rr,zz,aa]).all():
        raise ArithmeticError("invalid new outer polar-coordinate nodes")
    p=out/"actual-protected-fixed-C2-initial-data.npz"
    np.savez_compressed(p,outer_v=v,radius_two_jets=rr,height_first_two_jets=zz,
        twist_first_two_jets=aa,waist_height_rational=np.array([1,40]),
        hard_length_rational=np.array([141,500]),hard_seam_rational=np.array([11,20]),
        first_node_from_exact_analytic_hard_end=np.array(True),
        source_initial_member=cfg["source_initial_member_sha"],
        definition="Exact original analytic hard metric and height; exact hard terminal two-jets replace first outer row; outer quintic R and exact integrals of cubic Z_v/alpha_v; Cartesian pole")
    return dict(np.load(p,allow_pickle=False)),dict(name=p.name,bytes=p.stat().st_size,
        sha256=hashlib.sha256(p.read_bytes()).hexdigest())

class ProtectedReference:
    def __init__(self,v,R,Zp,Ap,z0):
        self.v=v;self.R=R;self.Zp=Zp;self.Ap=Ap
        self.Z=Zp.antiderivative();self.Z.c+=z0
        self.A=Ap.antiderivative()
        self.b=.55;self.c=1-self.b;self.hard_length=.282
        self.L=self.hard_length+1.
        self.hard=solve_ivp(lambda l,w:[w[1],.49*(-np.expm1(-125*l))**2*w[0],np.sqrt(1-w[1]**2)],
            (0,self.hard_length),(1.,0.,.025),method="DOP853",rtol=3e-14,atol=2e-15,dense_output=True).sol
        # All positions share one numerical approximation of the exact seam
        # integral; g0 uses Zp directly and has no height-offset cancellation.
        self.Z.c+=float(self.hard(self.hard_length)[2])-z0

    def outer_metric(self,v):
        R=self.R(v);rp=self.R(v,1);zp=self.Zp(v);ap=self.Ap(v)
        return rp*rp+zp*zp+R*R*ap*ap,R*R*ap,R*R

    def metric_x(self,x,b):
        if abs(float(b)-self.b)>1e-15:raise ArithmeticError("the material seam changed")
        r=np.sqrt(1-np.asarray(x,float));v=np.asarray(x,float)/(1+r)
        E,F,G=self.outer_metric(v);vx=1/(2*r)
        return E*vx*vx,F*vx,G

    def metric_t(self,t):
        t=np.asarray(t,float);y=np.cos(t);hard=y<=self.b
        E=np.empty_like(t);F=np.zeros_like(t);G=np.empty_like(t)
        if np.any(hard):
            l=self.hard_length*y[hard]/self.b
            E[hard]=(self.hard_length/self.b*np.sin(t[hard]))**2
            G[hard]=self.hard(l)[0]**2
        if np.any(~hard):
            tt=t[~hard];v=1-np.sqrt(2/self.c)*np.sin(tt/2)
            a,b,c=self.outer_metric(v);vt=-np.cos(tt/2)/np.sqrt(2*self.c)
            E[~hard]=a*vt*vt;F[~hard]=b*vt;G[~hard]=c
        return E,F,G

    def meridian(self,q):
        q=np.asarray(q,float);hard=q<=self.hard_length
        R=np.empty_like(q);Z=np.empty_like(q);A=np.zeros_like(q)
        if np.any(hard):
            f=self.hard(q[hard]);R[hard]=f[0];Z[hard]=f[2]
        if np.any(~hard):
            v=q[~hard]-self.hard_length
            R[~hard]=self.R(v);Z[~hard]=self.Z(v);A[~hard]=self.A(v)
        return R,Z,A

def build_reference(data):
    if not bool(data["first_node_from_exact_analytic_hard_end"]):
        raise ArithmeticError("the hard seam was replaced by rounded nodes")
    if not np.array_equal(data["waist_height_rational"],[1,40]) or not np.array_equal(data["hard_length_rational"],[141,500]) or not np.array_equal(data["hard_seam_rational"],[11,20]):
        raise ArithmeticError("the protected hard metric changed")
    r0,z0,Z,hard=hard_endpoint();startZ=Z
    v=data["outer_v"];r=data["radius_two_jets"];z=data["height_first_two_jets"];a=data["twist_first_two_jets"]
    A=arb(0);cells=[];numerical=[[],[],[]]
    for i in range(len(v)-1):
        h=arb(float(v[i+1]))-arb(float(v[i]))
        left_r=r0 if i==0 else [arb(float(q)) for q in r[i]]
        left_z=z0 if i==0 else [arb(float(q)) for q in z[i]]
        R=quintic(left_r,[arb(float(q)) for q in r[i+1]],h)
        Rp=deriv(R,h);Rpp=deriv(Rp,h)
        Zp=cubic(left_z,[arb(float(q)) for q in z[i+1]],h)
        Zpp=deriv(Zp,h);zz=integrate(Zp,h,Z);Z=zz[-1]
        Ap=cubic([arb(float(q)) for q in a[i]],[arb(float(q)) for q in a[i+1]],h)
        aa=integrate(Ap,h,A);A=aa[-1]
        b=[R,Rp,Rpp,zz,Zp,Zpp]
        if i==len(v)-2:b.extend([[5*R[k]/(5-k) for k in range(5)],[3*Zp[k]/(3-k) for k in range(3)]])
        cells.append(b)
        for bank,co in zip(numerical,(R,Zp,Ap)):bank.append([float(q.mid()) for q in co])
    polynomials=[BPoly(np.asarray(co).T,v,extrapolate=False) for co in numerical]
    ref=ProtectedReference(v,*polynomials,float(startZ.mid()))
    return ref,cells,hard,dict(height=[lo(Z),hi(Z)],twist=[lo(A),hi(A)],
        first_radius_two_jets=[[lo(q),hi(q)] for q in r0],first_height_two_jets=[[lo(q),hi(q)] for q in z0])

def certify(all_pieces,cfg,out,hard):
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
    bound["focal"]=max(bound["focal"],hard["focal"])
    bound["support"]=min(bound["support"],hard["support"])
    bound["D"]=max(bound["D"],hard["D"])
    result=dict(precision_bits=ctx.prec,counts=counts,whole_meridian_bounds=bound,worst_cells=worst,hard_sector=hard,
        cylinder=cyl,unresolved=unresolved,
        continuous_geometry_pass=not unresolved and not stack and bound["focal"]<1 and bound["support"]>0 and bound["D"]<diameter,
        definition="Exact protected hard ODE and its height integral; true seam two-jets; outer rational Hermite operations on canonical binary64 nodes",
        scope="Complete new fixed initial sphere only. Positive-linear-flow theorem gives the full normal tube if every cell passes. No terminal curve or time family is transferred.")
    (out/"actual-protected-fixed-initial-continuous-geometry.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_PROTECTED_FIXED_INITIAL_GEOMETRY",result);return result


def fixed_prices(world,ref,cfg):
    rows=[]
    for i,(nr,nu) in enumerate(cfg["fixed_metric_checks"]):
        # Include the previously omitted waist and points inside its first cell.
        t=(np.arange(nr)+.371+.1*i)*np.pi/(2*nr)
        t=np.unique(np.r_[t,np.pi/2,np.pi/2-np.array([1e-7,1e-5,1e-4,4e-4,8e-4]),
             [2.**-j for j in range(5,14)],np.arccos(world.b),np.arccos(.985)])
        u=2*np.pi*(np.arange(nu)+.237+.137*i)/nu
        peak=0.;low=math.inf;high=-math.inf;where=None;hardpeak=0.;sum2=0.;count=0
        for start in range(0,len(t),8):
            tt=t[start:start+8];F=world.jets(np.repeat(tt,nu),np.tile(u,len(tt)))
            U,V=F[1:3];Q=np.stack((U,V),axis=-1);G=Q.swapaxes(1,2)@Q
            a,b,c=ref.metric_t(tt)
            H=np.zeros((len(tt),2,2));H[:,0,0]=a;H[:,0,1]=H[:,1,0]=b;H[:,1,1]=c
            W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),nu,axis=0)
            lam=np.linalg.eigvalsh(W@G@W.swapaxes(1,2));err=np.max(abs(lam-1),axis=1)
            j=int(err.argmax())
            if err[j]>peak:peak=float(err[j]);where=[float(tt[j//nu]),float(u[j%nu])]
            hard=np.repeat(np.cos(tt)<=world.b,nu)
            if np.any(hard):hardpeak=max(hardpeak,float(err[hard].max()))
            low=min(low,float(lam.min()));high=max(high,float(lam.max()))
            sum2+=float(np.sum((lam-1)**2));count+=lam.size
        row=dict(grid=[len(t),nu],peak=peak,spectrum=[low,high],rms=math.sqrt(sum2/count),
            hard_region_finite_peak=hardpeak,worst_t_u=where,waist_included=True,
            scope="Actual unchanged 2e7/82e97 field against one protected fixed g0; finite outer check; original analytic hard metric retains its separate whole-cell certificate")
        rows.append(row);emit("ACTUAL_PROTECTED_FIXED_G0_PRICE",row)
    return rows

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);began=time.monotonic()
    p=next(root.rglob(cfg["source_initial_member_name"]))
    if hashlib.sha256(p.read_bytes()).hexdigest()!=cfg["source_initial_member_sha"]:
        raise ArithmeticError("wrong actual outer reference parent")
    data,member=define(np.load(p,allow_pickle=False),cfg,out)
    ref,cells,hard,pole=build_reference(data)
    geometry=certify(cells,cfg,out,hard)
    seed,world,m,layers,identity=prior.restore(cfg,root)
    for row in layers:world=prior.material.RegisteredWorld(world,m,row)
    world=prior.FullPosition(seed,world)
    prices=fixed_prices(world,ref,cfg)
    mesh=previous.save_mesh(ref,out,cfg)
    result=dict(source_initial=cfg["source_initial_member_sha"],actual_input=identity,canonical_member=member,
        outer_original_cells=len(cells),pole=pole,geometry=geometry,actual_fixed_g0_prices=prices,mesh=mesh,
        elapsed_seconds=time.monotonic()-began,
        defining_hard_metric="dell^2+J(ell)^2 du^2, J''=.49(1-exp(-125ell))^2 J, J(0)=1,Jprime(0)=0",
        scope="New fixed C2 initial geometry with the protected hard metric unchanged. Complete initial geometry is certified only if all outer cells and analytic hard sector pass. No full-time isometric family is asserted.")
    report=out/"actual-protected-fixed-C2-initial-result.json"
    report.write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_PROTECTED_FIXED_C2_INITIAL_FINAL",result)
    emit("ACTUAL_PROTECTED_FIXED_INITIAL_REPORT_MEMBER",dict(name=report.name,bytes=report.stat().st_size,sha256=hashlib.sha256(report.read_bytes()).hexdigest()))
if __name__=="__main__":main()
