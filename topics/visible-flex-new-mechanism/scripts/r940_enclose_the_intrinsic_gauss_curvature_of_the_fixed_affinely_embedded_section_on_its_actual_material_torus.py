"""Check intrinsic curvature of the actual fixed affine target against the initial diameter of the different, moving, 429-control world."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from forward_bounds import I,Spline,isum,stack,linear,normlast,up,down
from endpoint_conformal_proof import endpoint_area,fr
from interval_material_anchors import exact_parameter
from selected_embedded_reference import load_world
from registered_torus_changed_physical_proof import accepted
from affine_conformal_rows import Basis,SH,DEN,points,rational_jets
from constant_area_parallel_repair import report

def dot(a,b):return isum(a[...,j]*b[...,j] for j in range(3))
def norm2(a):return isum(a[...,j].sq() for j in range(3))
def cross(a,b):return stack([a[...,i]*b[...,j]-a[...,j]*b[...,i] for i,j in ((1,2),(2,0),(0,1))])
def exact3(P):
    a,b,c=P[0];_,d,e=P[1];_,_,f=P[2]
    C=np.array([[d*f-e*e,c*e-b*f,b*e-c*d],[c*e-b*f,a*f-c*c,b*c-a*e],[b*e-c*d,b*c-a*e,a*d-b*b]],dtype=object)
    return C,a*C[0,0]+b*C[0,1]+c*C[0,2]

def positive(M):return M[0,0]>0 and M[0,0]*M[1,1]-M[0,1]**2>0 and exact3(M)[1]>0

def fbox(v):
    q=np.asarray(v,dtype=float)
    return I(np.nextafter(q,-np.inf),np.nextafter(q,np.inf))

def clamp_bound(x,lo,hi):
    low=np.maximum(x.l,lo);high=np.minimum(x.h,hi)
    if np.any(low>high):raise ArithmeticError('independent positive area factors disagree')
    return I(low,high)

class Patch:
    def __init__(self,P):
        z=Spline(I(P/DEN));self.B=[z]
        for a,b in ((1,0),(0,1),(2,0),(1,1),(0,2)):
            C=z.C
            for axis in [0]*a+[1]*b:C=(C-C.roll(1,axis))*SH[axis]
            self.B.append(Spline(C,(5-a,5-b)))
        self.lip=[]
        for B in self.B:
            axes=[]
            for axis in range(2):
                d=list(B.degree);d[axis]-=1;C=B.first[axis].mag()
                pieces=[np.roll(C,(-(3-d[0]+i),-(3-d[1]+j)),axis=(0,1)) for i in range(d[0]+1) for j in range(d[1]+1)]
                axes.append(np.maximum.reduce(pieces))
            self.lip.append(axes)
    def jets(self,boxes,level):
        den=np.array(SH)*2**level
        q=(I(boxes)+.5)/I(den);tile=boxes//2**level
        return [B.at(q).expand(I(e[0][tile[:,0],tile[:,1]])/(2*den[0])+I(e[1][tile[:,0],tile[:,1]])/(2*den[1])) for B,e in zip(self.B,self.lip)]

def bounds(J,b,det,cof,alo,ahi):
    x,U,V,A,B,C=J;c=cross(U,V);G=norm2(c);bad=G.l<=0
    safe=I(np.where(bad,1,G.l),np.where(bad,1,G.h))
    length=I(down(np.sqrt(safe.l)),up(np.sqrt(safe.h)));N=c/length[:,None]
    bb=norm2(b);xx=norm2(x);w=1-2*dot(b,x)+bb*xx
    if w.l.min()<=0:raise ArithmeticError('target conformal pole')
    Y=(x-xx[:,None]*b)/w[:,None]
    # Q=w DY is orthogonal for the true special conformal map. The prescribed
    # signed curvature convention is <X_ij,N>.
    sh=2*(bb*dot(x,N)-dot(b,N))
    Ny=N-2*dot(x,N)[:,None]*b-sh[:,None]*Y
    wuu=w*dot(A,N)+sh*norm2(U);wuv=w*dot(B,N)+sh*dot(U,V);wvv=w*dot(C,N)+sh*norm2(V)
    area2=dot(Ny,linear(Ny,cof));area2=I(np.where(bad,alo,area2.l),np.where(bad,ahi,area2.h))
    area2=clamp_bound(area2,alo,ahi)
    K=det*(wuu*wvv-wuv.sq())/(safe*area2.sq())
    return K,bad

def main():
    ctx.prec=186;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    S,ts,g,_=load_world();_,_,_,proof,name=accepted()
    if name!='integrable_periodic_spatial_controls':raise ArithmeticError('wrong diameter source')
    d=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    j=int(d['section']);t=float(d['time'])
    if j!=144 or ts[j]!=t:raise ArithmeticError('wrong static section')
    par=exact_parameter(g['maps'],t);b=fbox(par)
    P=np.array([[F(int(x),int(d['denominator'])) for x in r] for r in d['physical_tensor']],object)
    adj,det=exact3(P);e=np.linalg.eigvalsh(np.asarray(adj,float))
    q=2**34;lo=F(int(np.floor(e[0]*q))-3,q);hi=F(int(np.ceil(e[-1]*q))+3,q)
    if not positive(adj-lo*np.eye(3,dtype=int)) or not positive(hi*np.eye(3,dtype=int)-adj):raise ArithmeticError('cofactor eigenvalue enclosure')
    detbox=fbox(det);adjbox=fbox(adj);lg=float(lo);hg=float(hi)
    al,ah=endpoint_area(S[j],b,sub=2);at=fr(lo).sqrt()*al;bt=fr(hi).sqrt()*ah
    tree=proof['diameter_tree'];rawlo=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    rawhi=arb(proof['raw_diameter']).upper();a0low,a0hi=map(arb,proof['raw_area'][0])
    mult=(rawlo**2*at/(100*a0hi)).lower().union((rawhi**2*bt/(100*a0low)).upper())
    cut=I(down(float(mult.lower())),up(float(mult.upper())))
    # Independent direct two-jet evaluation at binary64 material points.
    zz=points((113,127),.637);jets=Basis(zz,*SH,2).jets(S[j]/DEN)
    Z=rational_jets(jets,np.asarray(par,float))@np.linalg.cholesky(np.asarray(P,float))
    n=np.cross(Z[:,1],Z[:,2]);gg=np.sum(n*n,axis=1);II=np.einsum('nij,nj->ni',Z[:,3:],n)
    direct=(II[:,0]*II[:,2]-II[:,1]**2)/gg**2
    spl=Patch(S[j]);jv=[B.at(I(zz)) for B in spl.B]
    real,invalid=bounds(jv,b,detbox,adjbox,lg,hg)
    if np.any(invalid):raise ArithmeticError('point area')
    residual=float(np.max(np.maximum(real.l-direct,direct-real.h)))
    if residual>1e-7:raise ArithmeticError(('independent true Gaussian curvature mismatch',residual))
    rated=real*cut;idx=int(np.argmax(np.maximum(rated.l,-rated.h)))
    point=float(max(rated.l[idx],-rated.h[idx]))
    print('actual static target Gaussian test',j,zz[idx].tolist(),point,cut.l,cut.h,residual,flush=True)
    base=np.stack(np.indices(SH),axis=-1).reshape(-1,2);left=base.copy();tot=0;maximum=0.;counts=[];level=0
    # All leaves descend inside one original knot rectangle. Keep an exact
    # address bank if a global intrinsic-curvature comparison remains open.
    while len(left) and tot<1350000 and level<=11:
        wait=[];passed=0
        for k in range(0,len(left),3500):
            cells=left[k:k+3500];K,bad=bounds(spl.jets(cells,level),b,detbox,adjbox,lg,hg)
            values=(K*cut).mag();ok=(~bad)&(values<1.)
            if np.any(ok):maximum=max(maximum,float(values[ok].max()))
            passed+=int(ok.sum());wait.append(cells[~ok])
        tot+=len(left);left=np.vstack(wait);counts.append([level,passed,len(left)])
        print('static Gaussian material cells',counts[-1],flush=True)
        if not len(left) or point>1 or tot+4*len(left)>1350000 or level>=11:break
        left=np.vstack([2*left+[i,j] for i in range(2) for j in range(2)]);level+=1
    np.savez_compressed(o/'remaining_static_affine_reference_gaussian_cells.npz',depth=level,cells=left)
    report(o,'intrinsic_curvature_of_the_single_equal_area_affine_comparison_metric_at_the_actual_429_world_diameter.json',
      dict(target_section=j,time=t,diameter_source=name,source_area=[str(a0low),str(a0hi)],target_raw_area=[str(at),str(bt)],
           factor=str(mult),cofactor_extremes=[str(lo),str(hi)],point=point,material=zz[idx].tolist(),point_raw_interval=[float(real.l[idx]),float(real.h[idx])],
           point_check=residual,accepted_maximum=maximum,counts=counts,remaining=len(left),all_pass=not len(left)))
    print('complete target Gaussian curvature status',tot,maximum,len(left),point,flush=True)
if __name__=='__main__':main()
