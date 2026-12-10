"""Bound the actual 6047883f hard shoulder by its complete position Bernstein jets.

This does not substitute the ideal Gauss--Codazzi solution for the literal
shared Hermite position. It pays new geometric inequalities on this position,
its reflected copy and their cylinder only. The external cap remains separate.
"""
import hashlib,json,math,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
import r940_bound_the_full_gram_of_every_shared_jet_rectangle_on_the_new_chiral_angular_position as prior
ctx.prec=192
Q=prior.Q
upper=prior.upper
EPS=np.finfo(float).eps
# All subsequent positive floating operation chains have fewer than 256
# elementary operations. These inflations exceed gamma_256 by over 17000.
SAFETY=1.000000001
FLOOR=1e-11

def up(x):
    return np.nextafter(np.asarray(x,float)*SAFETY+FLOOR,np.inf)

def hermite_bernstein(h,derivative):
    polys=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
           [0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)],
           [0,0,0,10,-15,6],[0,0,0,-4,7,-3],
           [0,0,0,Q(1,2),-1,Q(1,2)]]
    degree=5-derivative
    A=np.zeros((degree+1,6));bound=np.zeros(6);error=np.zeros(6)
    for k,P in enumerate(polys):
        for _ in range(derivative):P=[j*c for j,c in enumerate(P)][1:]
        for i in range(degree+1):
            v=sum(P[j]*Q(math.comb(i,j),math.comb(degree,j)) for j in range(i+1))
            v*=h**(k%3-derivative)
            A[i,k]=float(v.mid())
            bound[k]=max(bound[k],upper(abs(v)))
            error[k]=max(error[k],upper(abs(v-arb(A[i,k]))))
    return A,bound,error

def waist_curvature(phase):
    pi=arb.pi();low=Q(1,4);high=Q(14,5);width=Q(1,25)
    x=phase.min(pi-phase);length=(1-low)*pi/(2*(high-low))
    t=prior.clamp((x-length+width/2)/width)
    k=high-(high-low)*t**3*(10-15*t+6*t*t)
    e=prior.clamp((phase-Q(1,20))/Q(3,10))
    k+=Q(128,5)/Q(3,10)*(e*(1-e))**3*(1-2*e)
    u1=pi-1+Q(1,100);gap=pi/2-Q(1,50);w=phase-u1
    if float(w.mid())<0:w+=pi
    q=prior.clamp(w/gap)
    k+=Q(5,16)/gap*(q*(1-q))**4*(1-2*q)
    return k

def waist_table(n):
    # The old continuous metric proof established |T'''|<25000,
    # |kappa|<3.15 and |kappa'|<141 for this exact nominal waist.
    h=2*arb.pi()/n;nodes=[]
    for k in range(2*n):
        nodes.append(prior.tangent(k//n,arb.pi()*(k%n)/n))
    nodes.append(nodes[0])
    prefix=[[arb(0),arb(0)]]
    for i in range(n):
        prefix.append([prefix[-1][a]+h*(nodes[2*i][a]+4*nodes[2*i+1][a]+nodes[2*i+2][a])/6 for a in range(2)])
    center=[v/2 for v in prefix[n//2]]
    gamma=np.zeros((n,3));tangent=np.zeros((n,3));acceleration=np.zeros((n,3))
    rounding=np.zeros(3)
    for i in range(n):
        phase=arb.pi()*((2*i+1)%n)/n
        k=waist_curvature(phase);T=nodes[2*i+1]
        values=[
          [prefix[i][a]+h*(5*nodes[2*i][a]+8*nodes[2*i+1][a]-nodes[2*i+2][a])/24-center[a] for a in range(2)],
          T,[-k*T[1],k*T[0]]]
        for j,(dest,row) in enumerate(zip((gamma,tangent,acceleration),values)):
            for a,v in enumerate(row):
                dest[i,a]=float(v.mid())
                rounding[j]=max(rounding[j],upper(abs(v-arb(dest[i,a]))))
    tail=upper(arb(25000)*h**3/96)
    # Integrate the very same quadratic approximation. The full prefix, the
    # half-cell primitive and the centering term together have length <=5pi/2.
    integral_error=upper(Q(5,2)*arb.pi()*arb(tail))
    rad=np.array([
        upper(h/2)+integral_error+rounding[0],
        upper(Q(315,100)*h/2)+rounding[1],
        upper((141+Q(315,100)**2)*h/2)+rounding[2]])
    return gamma,tangent,acceleration,up(rad),dict(
        tangent_interpolation_error=tail,primitive_error=integral_error,
        midpoint_rounding=rounding.tolist(),whole_cell_background_radii=rad.tolist())

def jet_bounds(coeff,H,K,error):
    tmp=np.einsum("ai,nijc->najc",H[0],coeff,optimize=False)
    values=np.einsum("bj,najc->nabc",K[0],tmp,optimize=False)
    lo=values.min(axis=(1,2))-error;hi=values.max(axis=(1,2))+error
    mid=(lo+hi)/2
    rad=up((hi-lo)/2+32*EPS*(1+abs(lo)+abs(hi)))
    return mid,rad

def norm(x):
    return up(np.sqrt(np.sum(x*x,axis=-1)))

def prices(mid,rad,rho):
    X,U,V,H0,H1,H2=mid
    eX,eU,eV,eH0,eH1,eH2=[norm(a) for a in rad]
    n=-np.cross(U,V);nn=np.linalg.norm(n,axis=1)
    if np.any(nn<=FLOOR):raise ArithmeticError("unresolved midpoint frame")
    N=n/nn[:,None]
    # Exact centers may be taken to be the stored binary midpoints. Explicit
    # floors cover the rounded cross products and normalized center direction.
    en=up(norm(U)*eV+norm(V)*eU+eU*eV)
    nlow=nn-1e-10*(1+nn)
    if np.any(nlow<=en):raise ArithmeticError("normal perturbation ball contains zero")
    eN=up(2*en/nlow+1e-10)
    a=np.sum(U*U,axis=1);b=np.sum(U*V,axis=1);c=np.sum(V*V,axis=1)
    lam=((a+c)-np.sqrt((a-c)**2+4*b*b))/2
    lam-=1e-10*(1+a+c+2*abs(b))
    eT=up(np.sqrt(eU*eU+eV*eV))
    sigma=np.sqrt(np.maximum(lam,0))-eT
    lower_metric=(sigma*sigma)*(1-1e-9)-FLOOR
    lower_metric=np.where(sigma>0,lower_metric,-1.)
    if np.any(lower_metric<=0):raise ArithmeticError("unresolved tangent rank")
    bb=np.stack([np.sum(N*h,axis=1) for h in (H0,H1,H2)])
    berr=np.stack([up(eh+eN*norm(h)+1e-10*(1+norm(h))) for eh,h in zip((eH0,eH1,eH2),(H0,H1,H2))])
    op=(abs(bb[0]+bb[2])+np.sqrt((bb[0]-bb[2])**2+4*bb[1]**2))/2
    op=up(op+1e-10*(1+np.sum(abs(bb),axis=0)))
    err=up(np.sqrt(berr[0]**2+2*berr[1]**2+berr[2]**2))
    focal=up(rho*up(op+err)/lower_metric)
    A=np.array([1.,1.,.01])
    raw=np.sum(N*A*(X-rho*N),axis=1)
    target=norm(A*(X-2*rho*N))
    loss=up(target*eN+eX+eN*eX+rho*eN*eN+1e-10*(1+norm(X)))
    support=raw-loss-1e-10*(1+abs(raw))
    diameter=up(2*up(norm(X)+eX))
    return focal,support,diameter,lower_metric

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(parents=True,exist_ok=True);started=time.monotonic()
    f=next(root.rglob("angular-primitive-single-position-chiral-shoulder.npz"))
    sha=hashlib.sha256(f.read_bytes()).hexdigest()
    if sha!=cfg["actual_member_sha"]:raise ArithmeticError("wrong literal shared position")
    a=np.load(f,allow_pickle=False);rows=a["shared_deviation_jet"];nz=len(rows)-1;n=rows.shape[1]
    if (n,nz)!=(12288,96) or np.any(a["control_coefficients"]) or np.any(rows[0]):
        raise ArithmeticError("not the proved nominal zero-cylinder-two-jet position")
    hz=Q(141,500)/nz;hu=2*arb.pi()/n
    Z=[hermite_bernstein(hz,j) for j in range(3)]
    U=[hermite_bernstein(hu,j) for j in range(3)]
    M=np.zeros((3,3))
    for iz in range(nz+1):M=np.maximum(M,np.max(abs(rows[iz]),axis=(0,3)))
    def contraction_error(H,K):
        b,e=H[1:];c,f=K[1:];m=M[np.ix_(np.arange(6)%3,np.arange(6)%3)]
        return upper(arb(1.000001)*arb(float(e@m@c+b@m@f+e@m@f+64*EPS*((b+e)@m@(c+f)))))
    orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    errors=[contraction_error(Z[i],U[j]) for i,j in orders]
    gamma,tangent,accel,bgrad,bginfo=waist_table(n)
    rho=upper(Q(143,500));D=float(cfg["diameter_ceiling"])
    best=np.array([0.,np.inf,0.,np.inf]);where=[None]*4;pending=[];unresolved=0;count=0
    def record(value,iz,ids,label):
        nonlocal best,where,unresolved,count
        f,s,d,g=value
        vals=[f.max(),s.min(),d.max(),g.min()]
        for k,v in enumerate(vals):
            if (k in (0,2) and v>best[k]) or (k in (1,3) and v<best[k]):
                index=[f.argmax(),s.argmin(),d.argmax(),g.argmin()][k]
                best[k]=v;where[k]={"part":label,"radial_cell":iz,"angular_cell":int(ids[index])}
        bad=(f>=1)|(s<0)|(d>D)|(g<=0)
        unresolved+=int(bad.sum());count+=len(ids)
        for j in np.flatnonzero(bad):
            if len(pending)<512:pending.append({"part":label,"radial_cell":iz,"angular_cell":int(ids[j]),"bounds":[float(v[j]) for v in value]})
    # The same table proves all angular cells on the complete middle cylinder.
    cm=np.zeros((6,n,3));cr=np.zeros_like(cm)
    cm[0]=gamma;cm[1,:,2]=1;cm[2]=tangent;cm[5]=accel
    cr[0,:,:2]=bgrad[0];cr[0,:,2]=.025
    cr[2,:,:2]=bgrad[1];cr[5,:,:2]=bgrad[2]
    record(prices(cm,cr,rho),-1,np.arange(n),"whole-cylinder")
    for iz in range(nz):
        for start in range(0,n,cfg["angular_batch"]):
            ids=np.arange(start,min(start+cfg["angular_batch"],n));right=(ids+1)%n
            coeff=np.empty((len(ids),6,6,3))
            for aa in (0,1):
                for bb,index in enumerate((ids,right)):
                    coeff[:,3*aa:3*aa+3,3*bb:3*bb+3]=rows[iz+aa,index]
            pairs=[jet_bounds(coeff,Z[i],U[j],err) for (i,j),err in zip(orders,errors)]
            mid=np.stack([p[0] for p in pairs]);rad=np.stack([p[1] for p in pairs])
            mid[0]+=gamma[ids];mid[0,:,2]+=.025+float(hz)*(iz+.5)
            rad[0,:,:2]+=bgrad[0];rad[0,:,2]+=upper(hz/2)+1e-10
            mid[1,:,2]+=1;mid[2]+=tangent[ids];rad[2,:,:2]+=bgrad[1]
            mid[5]+=accel[ids];rad[5,:,:2]+=bgrad[2]
            record(prices(mid,up(rad),rho),iz,ids,"actual-upper-hard-shoulder")
        if iz%8==7:
            print("ACTUAL_HARD_GEOMETRY_PROGRESS "+json.dumps(dict(radial_rows=iz+1,cells=count,unresolved=unresolved,bounds=best.tolist())),flush=True)
    result=dict(actual_member=sha,source_member_name=f.name,precision_bits=ctx.prec,
        exact_spacings=["(141/500)/96","2*pi/12288"],upper_hard_rectangles=n*nz,
        cylinder_rectangles=n,total_checked=count,unresolved=unresolved,
        radius="143/500",diameter_ceiling=D,
        bounds=dict(radius_times_absolute_curvature=float(best[0]),positive_linear_flow_support=float(best[1]),
                    centered_diameter=float(best[2]),minimum_metric_eigenvalue=float(best[3])),
        worst_cells=where,contraction_errors=errors,background_enclosure=bginfo,
        unresolved_examples=pending,elapsed_seconds=time.monotonic()-started,
        scope="Continuous Bernstein boxes for the literal 6047883f hard position, the reflected hard position and cylinder. Same diagonal flow A=(1,1,.01). No external cap, all-time tube or frozen common-g convergence is inferred.")
    if count!=n*(nz+1):raise ArithmeticError("incomplete coverage")
    path=out/"actual-shared-position-hard-geometry.json";path.write_text(json.dumps(result,indent=2)+"\n")
    print("ACTUAL_HARD_GEOMETRY_FINAL "+json.dumps(result),flush=True)
if __name__=="__main__":main()
