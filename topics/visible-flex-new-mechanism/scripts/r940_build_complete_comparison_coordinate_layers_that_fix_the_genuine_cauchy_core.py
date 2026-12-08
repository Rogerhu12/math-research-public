"""Full comparison-coordinate layers that fix the actual genuine Cauchy core.

The physical construction chart is not modified. Each new comparison map
is q -> q + (1-|q|^2/sc)_+^3 C(q), sc=97/100, and has a separately checked
global exact-dyadic Lipschitz bound. All target and chain-rule derivatives
are the derivatives of the one saved complete comparison tensor.
"""
import json,math,time
from fractions import Fraction
import clarabel
import numpy as np
from scipy import sparse
from regular_disk_caps import CardinalDiskField
from complete_material_layers import invsqrt,triplet
from free_complete_radial_comparison import polar_frame

def cutoff_six(q,cutoff_s=.97):
    s=np.sum(q*q,axis=1);inside=s<cutoff_s;out=np.zeros((len(q),6))
    p=q[inside];ss=s[inside];v=1-ss/cutoff_s
    hs=-3*v*v/cutoff_s;hss=6*v/cutoff_s**2
    out[inside,0]=v**3;out[inside,1:3]=2*p*hs[:,None]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        out[inside,3+k]=4*p[:,a]*p[:,b]*hss+2*(a==b)*hs
    return out

class CompleteTargetWithGradient:
    def __init__(self,model):self.model=model
    def at(self,q,gradient=False):
        value=self.model.at(q)
        if not gradient:return value
        s=np.minimum(np.sum(q*q,axis=1),1.);E=polar_frame(q)
        radial_jets=self.model.radial_jets(s)
        radial=E@radial_jets[1]@E.swapaxes(1,2)
        omega=np.array([[0.,-1.],[1.,0.]])
        angular=omega@value-value@omega
        angle=np.zeros_like(q);nz=s>1e-24
        angle[nz,0]=-q[nz,1]/s[nz];angle[nz,1]=q[nz,0]/s[nz]
        grad=np.empty((len(q),2,2,2))
        for axis in range(2):
            grad[:,axis]=2*q[:,axis,None,None]*radial+angle[:,axis,None,None]*angular
        grad[~nz]=0.
        tail=s>=self.model.cutoff
        if np.any(tail):grad[tail]=self.model.base.at(q[tail],True)[1]
        return value,grad
    def pullback(self,Q):
        return Q[:,1:3]@self.at(Q[:,0])@Q[:,1:3].swapaxes(1,2)
    def gradient_audit(self,q):
        inside=np.sum(q*q,axis=1)<.999;points=q[inside]
        if len(points)>257:points=points[np.linspace(0,len(points)-1,257,dtype=int)]
        _,derivative=self.at(points,True);h=2e-7;error=0.
        for axis in range(2):
            step=np.zeros(2);step[axis]=h
            fd=(self.at(points+step)-self.at(points-step))/(2*h)
            error=max(error,float(np.max(abs(fd-derivative[:,axis])/(1+abs(derivative[:,axis])))))
        if error>3e-5:raise ArithmeticError(("The full saved comparison-target derivative failed",error))
        return error

def coarse_rational_layer_certificate(coeff,cells,cutoff_s=.97):
    sc=Fraction.from_float(float(cutoff_s))
    if not (Fraction(9216,12500)<sc<1):
        raise ArithmeticError("The exact global cutoff-gradient bound is inapplicable")
    n=cells+3;a=np.asarray(coeff).reshape(n,n,2)
    f=[[[Fraction.from_float(float(a[i,j,k])) for k in range(2)] for j in range(n)] for i in range(n)]
    M=max(sum(abs(x) for x in f[i][j]) for i in range(n) for j in range(n))
    dx=max(sum(abs(f[i+1][j][k]-f[i][j][k]) for k in range(2)) for i in range(n-1) for j in range(n))*Fraction(cells,2)
    dy=max(sum(abs(f[i][j+1][k]-f[i][j][k]) for k in range(2)) for i in range(n) for j in range(n-1))*Fraction(cells,2)
    L=dx+dy+2*M
    return dict(exact_Lipschitz_upper_numerator=str(L.numerator),exact_Lipschitz_upper_denominator=str(L.denominator),
                Lipschitz_upper=float(np.nextafter(float(L),np.inf)),
                whole_C2_diffeomorphism=bool(L<1),literal_identity_for_q_squared_at_least=cutoff_s,
                actual_coefficient_l1_upper=float(M),cutoff_gradient_norm_strictly_below_two=True),L

def rational_layer_certificate(coeff,cells,cutoff_s=.97):
    """Bound the true cutoff on each actual cardinal knot rectangle."""
    certificate,coarse=coarse_rational_layer_certificate(coeff,cells,cutoff_s)
    sc=Fraction.from_float(float(cutoff_s));side=cells+3
    a=np.asarray(coeff).reshape(side,side,2)
    f=[[[Fraction.from_float(float(a[i,j,k])) for k in range(2)] for j in range(side)] for i in range(side)]
    local=Fraction(0);used=0;scale=Fraction(cells,2)
    def minimum_absolute(x0,x1):
        return Fraction(0) if x0<=0<=x1 else min(abs(x0),abs(x1))
    for i in range(cells):
        x0=Fraction(2*i-cells,cells);x1=Fraction(2*i+2-cells,cells)
        for j in range(cells):
            y0=Fraction(2*j-cells,cells);y1=Fraction(2*j+2-cells,cells)
            smin=minimum_absolute(x0,x1)**2+minimum_absolute(y0,y1)**2
            if smin>=sc:continue
            used+=1;v=1-smin/sc
            M=max(sum(abs(w) for w in f[i+ii][j+jj]) for ii in range(4) for jj in range(4))
            dx=scale*max(sum(abs(f[i+ii+1][j+jj][k]-f[i+ii][j+jj][k]) for k in range(2))
                         for ii in range(3) for jj in range(4))
            dy=scale*max(sum(abs(f[i+ii][j+jj+1][k]-f[i+ii][j+jj][k]) for k in range(2))
                         for ii in range(4) for jj in range(3))
            radial_l1=max(abs(x0),abs(x1))+max(abs(y0),abs(y1))
            bound=v**3*(dx+dy)+6*v**2*radial_l1*M/sc
            local=max(local,bound)
    L=min(coarse,local)
    certificate.update(exact_Lipschitz_upper_numerator=str(L.numerator),
        exact_Lipschitz_upper_denominator=str(L.denominator),
        Lipschitz_upper=float(np.nextafter(float(L),np.inf)),
        whole_C2_diffeomorphism=bool(L<1),
        exact_coarse_Lipschitz_upper_numerator=str(coarse.numerator),
        exact_coarse_Lipschitz_upper_denominator=str(coarse.denominator),
        exact_cellwise_Lipschitz_upper_numerator=str(local.numerator),
        exact_cellwise_Lipschitz_upper_denominator=str(local.denominator),
        actual_supported_cardinal_rectangles=used,
        actual_cardinal_control_support='4x4; derivative differences 3x4 and 4x3',
        exact_cutoff_numerator=str(sc.numerator),exact_cutoff_denominator=str(sc.denominator))
    return certificate,L

def variables(cells,cutoff_s=.97):
    n=cells+3;ids=np.full((n,n,2),-1,int);count=0
    def distance(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    for i in range(n):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(n):
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            if distance(x0,x1)**2+distance(y0,y1)**2>=cutoff_s:continue
            ids[i,j]=np.arange(count,count+2);count+=2
    return ids.reshape(-1,2),count

def layer_rows(field,q,cutoff_s):
    cols,raw=field.rows(q[:,0]+1j*q[:,1]);raw=np.stack(raw,axis=1)
    H=cutoff_six(q,cutoff_s);v=H[:,:1,None]*raw
    for a in range(2):v[:,1+a]+=H[:,1+a,None]*raw[:,0]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        v[:,3+k]+=H[:,3+k,None]*raw[:,0]+H[:,1+a,None]*raw[:,1+b]+H[:,1+b,None]*raw[:,1+a]
    return cols,v
def compose_layer(Q,coeff,cells,cutoff_s,chunk=18000):
    field=CardinalDiskField(cells,coeff);out=np.empty_like(Q)
    for start in range(0,len(Q),chunk):
        parent=Q[start:start+chunk];cols,rows=layer_rows(field,parent[:,0],cutoff_s)
        V=np.einsum("nks,nsc->nkc",rows,coeff[cols])
        T=V[:,1:3].copy();T[:,0,0]+=1;T[:,1,1]+=1
        part=out[start:start+len(parent)]
        part[:,0]=parent[:,0]+V[:,0];part[:,1:3]=parent[:,1:3]@T
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            part[:,3+k]=np.einsum("ni,nij->nj",parent[:,3+k],T)
            part[:,3+k]+=parent[:,1+a,0,None]*parent[:,1+b,0,None]*V[:,3]
            part[:,3+k]+=(parent[:,1+a,0]*parent[:,1+b,1]+parent[:,1+a,1]*parent[:,1+b,0])[:,None]*V[:,4]
            part[:,3+k]+=parent[:,1+a,1,None]*parent[:,1+b,1,None]*V[:,5]
    if np.max(np.linalg.norm(out[:,0],axis=1))>1+3e-12:raise ArithmeticError("The true new material map left the disk")
    return out

def coefficient_trust_vector(ids,cells,cutoff_s,cfg):
    nv=int(np.max(ids))+1
    bounds=np.full(nv,cfg["coefficient_trust"])
    if not cfg.get("cutoff_scaled_coefficient_trust",False):return bounds
    n=cells+3
    def dist(a,b):return 0. if a<=0<=b else min(abs(a),abs(b))
    for i in range(n):
        x0=-1+2*max(0,i-3)/cells;x1=-1+2*(min(cells-1,i)+1)/cells
        for j in range(n):
            columns=ids[i*n+j];live=columns[columns>=0]
            if not len(live):continue
            y0=-1+2*max(0,j-3)/cells;y1=-1+2*(min(cells-1,j)+1)/cells
            v=max(0.,1-(dist(x0,x1)**2+dist(y0,y1)**2)/cutoff_s)
            grad=6*v*v*(max(abs(x0),abs(x1))+max(abs(y0),abs(y1)))/cutoff_s
            weight=v**3+(2/cells)*grad
            bounds[live]=min(cfg["maximum_scaled_coefficient_trust"],cfg["coefficient_trust"]/max(weight,1e-10))
    return bounds

def propose(target,Q,G,ids,nv,cells,cutoff_s,old_error,cfg):
    began=time.perf_counter();n=len(Q);white=invsqrt(G);M=white@Q[:,1:3]
    H,gradient=target.at(Q[:,0],True);C=M@H@M.swapaxes(1,2)
    cols,rows=layer_rows(CardinalDiskField(cells),Q[:,0],cutoff_s)
    rr=[];cc=[];vv=[]
    for axis in range(2):
        for slot in range(16):
            column=ids[cols[:,slot],axis]
            DV=np.zeros((n,2,2));DV[:,:,axis]=rows[:,1:3,slot]
            delta=DV@H+H@DV.swapaxes(1,2)+gradient[:,axis]*rows[:,0,slot,None,None]
            dC=M@delta@M.swapaxes(1,2);values=triplet(dC)
            rrr=3*np.arange(n)[:,None]+np.arange(3)[None,:];ccc=np.broadcast_to(column[:,None],rrr.shape)
            take=(ccc>=0)&(values!=0);rr.append(rrr[take]);cc.append(ccc[take]);vv.append(values[take])
    jac=sparse.csc_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(3*n,nv))
    # A genuine central difference changes the full metric and Q's derivatives.
    probe=1e-5*np.sin(np.arange(nv)+.273);coeff=np.where(ids>=0,probe[np.maximum(ids,0)],0.)
    dt=1e-3
    plus=compose_layer(Q,dt*coeff,cells,cutoff_s);minus=compose_layer(Q,-dt*coeff,cells,cutoff_s)
    diff=white@(target.pullback(plus)-target.pullback(minus))@white/(2*dt)
    audit=float(np.max(abs(triplet(diff).ravel()-jac@probe)))
    if audit>cfg["maximum_true_column_audit"]:raise ArithmeticError(("True material columns disagree",audit))
    base=triplet(C);eye=np.array([1.,0.,0.]);epi=sparse.csc_matrix(-base.ravel()[:,None])
    # Linearize the true two-sided inequalities at the current epsilon.
    # Nonlinear products and target derivatives are then actually repriced.
    A=sparse.vstack((sparse.hstack((-(1+old_error)*jac,epi)),
        sparse.hstack(((1-old_error)*jac,epi))),format="csc")
    b=np.r_[(base-eye).ravel(),(eye-base).ravel()]
    cones=[clarabel.SecondOrderConeT(3) for _ in range(2*n)]
    box=sparse.hstack((sparse.eye(nv,format="csc"),sparse.csc_matrix((nv,1))),format="csc")
    erow=sparse.csc_matrix(([-1.],([0],[nv])),shape=(1,nv+1))
    A=sparse.vstack((A,box,-box,erow),format="csc")
    trust=coefficient_trust_vector(ids,cells,cutoff_s,cfg)
    b=np.r_[b,trust,trust,0.]
    cones.append(clarabel.NonnegativeConeT(2*nv+1))
    objective=np.zeros(nv+1);objective[-1]=1.
    P=sparse.diags(np.r_[np.full(nv,1e-5),0.],format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=150
    settings.tol_feas=settings.tol_gap_abs=settings.tol_gap_rel=cfg["cone_tolerance"]
    answer=clarabel.DefaultSolver(P,objective,A,b,cones,settings).solve()
    report=dict(status=str(answer.status),working_material_points=n,material_variables=nv,
        actual_full_tensor_column_audit=audit,proposal_seconds=time.perf_counter()-began,
        actual_minimum_coefficient_trust=float(np.min(trust)),actual_maximum_coefficient_trust=float(np.max(trust)),
        coefficient_trust_scaled_by_actual_cutoff_support=bool(cfg.get("cutoff_scaled_coefficient_trust",False)))
    if answer.x is None or str(answer.status) not in ("Solved","AlmostSolved"):return None,report
    x=np.asarray(answer.x);slack=b-A@x;v=slack[:6*n].reshape(-1,3)
    violation=max(float(np.max(np.linalg.norm(v[:,1:],axis=1)-v[:,0])),
        float(np.max(-slack[6*n:])),0.)
    report.update(raw_cone_violation=violation,linearized_complete_Gram_epigraph=float(x[-1]),
        solver_iterations=int(answer.iterations))
    if violation>cfg["maximum_raw_cone_violation"]:return None,report
    return np.where(ids>=0,x[np.maximum(ids,0)],0.),report
