"""Read only saved tensors and true jets. Certify one exact interior curvature cell and test support centers."""
import itertools,json,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import r939_move_both_material_coordinates_and_the_actual_spindle_sphere_after_selecting_one_tensor_from_all_registered_times as previous
import r939_fit_one_positive_full_material_tensor_to_every_time_of_an_already_registered_moving_sphere_by_finite_loewner_inequalities as tensor


def to_arb(x):
    n,d=float(x).as_integer_ratio()
    return arb(n)/d


class Jet:
    """Six ordinary derivatives, in the order value, s,u,ss,su,uu."""
    def __init__(self,value,s=0,u=0,ss=0,su=0,uu=0):
        self.j=(value if isinstance(value,arb) else arb(value),s,u,ss,su,uu)

    @staticmethod
    def wrap(x):
        return x if isinstance(x,Jet) else Jet(x)

    def __add__(self,x):
        return Jet(*(a+b for a,b in zip(self.j,self.wrap(x).j)))

    __radd__=__add__

    def __neg__(self):
        return Jet(*(-v for v in self.j))

    def __sub__(self,x):
        return self+(-self.wrap(x))

    def __rsub__(self,x):
        return self.wrap(x)-self

    def __mul__(self,x):
        a,p,q,P,R,Q=self.j
        b,r,s,S,T,U=self.wrap(x).j
        return Jet(a*b,p*b+a*r,q*b+a*s,P*b+2*p*r+a*S,R*b+p*s+q*r+a*T,Q*b+2*q*s+a*U)

    __rmul__=__mul__

    def compose(self,val,grad,hess):
        _,a,b,aa,ab,bb=self.j
        return Jet(val,grad*a,grad*b,grad*aa+hess*a*a,grad*ab+hess*a*b,grad*bb+hess*b*b)

    def inv(self):
        x=self.j[0]
        return self.compose(1/x,-1/(x*x),2/(x*x*x))

    def __truediv__(self,x):
        return self*self.wrap(x).inv()

    def root(self):
        x=self.j[0].sqrt()
        return self.compose(x,1/(2*x),-1/(4*x*x*x))

    def exp(self):
        x=self.j[0].exp()
        return self.compose(x,x,x)


def directed_curve(C,row,k,u):
    # The true angular cubic uses the saved node values and exact equal knots 2pi/n.
    # The archived second derivatives are a nearby approximate solution. Strict diagonal
    # dominance of the cyclic tridiagonal system gives an error bound on every true node.
    n=C.shape[2]
    h=2*arb.pi()/n
    x=Jet(u-k*h,0,1,0,0,0)
    t=x/h;z=1-t
    out=[]
    for c in range(3):
        f=[to_arb(C[row,3,i,c]) for i in range(n)]
        m=[2*to_arb(C[row,1,i,c]) for i in range(n)]
        radius=max(abs(6*(f[i-1]-2*f[i]+f[(i+1)%n])/(h*h)-m[i-1]-4*m[i]-m[(i+1)%n]).upper()
                   for i in range(n))/2
        i=k%n;j=(k+1)%n
        mi=m[i]+arb(0,radius)
        mj=m[j]+arb(0,radius)
        out.append(z*f[i]+t*f[j]+((z*z*z-z)*mi+(t*t*t-t)*mj)*(h*h/6))
    return out


def curvature(a,b,c):
    av,as_,au,ass,asu,auu=a.j
    bv,bs,bu,bss,bsu,buu=b.j
    cv,cs,cu,css,csu,cuu=c.j
    # Orthogonal coframe a ds+b du, c du. Its connection is U ds+V du.
    U=(au-bs)/cv
    Us=(asu-bss-U*cs)/cv
    Uu=(auu-bsu-U*cu)/cv
    V=(U*bv-cs)/av
    Vs=(Us*bv+U*bs-css-V*as_)/av
    return (Vs-Uu)/(av*cv)


def exact_cell(ref,rad_index,ar,iang):
    base=ref.base
    lo,hi=map(to_arb,base.rad[rad_index:rad_index+2])
    s=lo+(hi-lo)*ar
    # Use a strict interior angular point also in the physical trial correction spline.
    u=2*arb.pi()*(arb(iang)+arb(37)/100)/len(base.ang)
    q=Jet(s,1)
    t=(q-lo)/(hi-lo)
    w=t*t*t*(10+t*(-15+6*t))
    phase=(to_arb(base.pole)-abs(s))/to_arb(base.S)
    if not phase>arb('1.4'):
        raise ValueError('outside constant normalized-radius core')
    z0=directed_curve(base.C,rad_index,iang,u)
    z1=directed_curve(base.C,rad_index+1,iang,u)
    z=[p+w*(v-p) for p,v in zip(z0,z1)]
    S=arb('1.005',arb('.000002'))
    a=z[0].exp();b=z[1]*S;c=z[2].exp()*S
    k0=curvature(a,b,c)
    knots=list(map(to_arb,ref.rad.t))
    rr=[Jet(arb(1) if knots[i]<s and s<knots[i+1] else arb(0)) for i in range(len(knots)-1)]
    if sum(v.j[0] for v in rr)!=1:raise ValueError('radial knot lies inside the audit point')
    for degree in range(1,4):
        vv=[]
        for i in range(len(rr)-1):
            A=Jet(arb(0)) if knots[i+degree]==knots[i] else (q-knots[i])/(knots[i+degree]-knots[i])*rr[i]
            B=Jet(arb(0)) if knots[i+degree+1]==knots[i+1] else (Jet(knots[i+degree+1])-q)/(knots[i+degree+1]-knots[i+1])*rr[i+1]
            vv.append(A+B)
        rr=vv
    v=Jet(u,0,1)*ref.na/(2*arb.pi())
    j=int(np.floor(float(v.j[0])))
    x=v-j
    dx=1-x
    ang=[dx*dx*dx/6,(3*x*x*x-6*x*x+4)/6,(-3*x*x*x+3*x*x+3*x+1)/6,x*x*x/6]
    D=[]
    for k in range(3):
        total=Jet(arb(0))
        for i,h in enumerate(rr):
            if all(v==0 for v in h.j):continue
            for m in range(4):
                total+=h*ang[m]*to_arb(ref.coef[i*ref.na+(j+m-1)%ref.na,k])
        D.append(total)
    r=(1+D[0]).root();v=D[1]/r;d=(1+D[2]-v*v).root()
    return dict(s=str(s),u=str(u),old=str(k0),fitted=str(curvature(a*r,b*r+c*v,c*d)),
                knot_indices=[rad_index,iang],radial_fraction=str(ar))


def connection(ref,s,u):
    G,ds,du=ref.jets(s,u)
    L=np.linalg.cholesky(G);inv=np.linalg.inv(L)
    def deriv(D):
        d=np.tril(inv@D@tensor.transpose(inv));d[:,0,0]*=.5;d[:,1,1]*=.5
        return L@d
    S=deriv(ds);U=deriv(du)
    a=L[:,0,0];b=L[:,1,0];c=L[:,1,1]
    x=(U[:,0,0]-S[:,1,0])/c
    return x,(x*b-S[:,1,1])/a,a*c


def curvature_audit(ref):
    rr=ref.base.rad
    ids=np.where((abs(rr[:-1])<4.2)&(abs(rr[1:])<4.2)&(np.diff(rr)>.00008))[0]
    pool=[]
    ia=np.arange(0,len(ref.base.ang),3)
    for frac in [.23,.42,.69,.80]:
        i=np.repeat(ids,len(ia));j=np.tile(ia,len(ids))
        delta=np.diff(rr)[i];s=rr[i]+frac*delta
        u=(j+.37)*2*np.pi/len(ref.base.ang)
        h=delta*1e-4;dh=1e-5
        Vp=connection(ref,s+h,u)[1];Vm=connection(ref,s-h,u)[1]
        Up=connection(ref,s,u+dh)[0];Um=connection(ref,s,u-dh)[0]
        K=((Vp-Vm)/(2*h)-(Up-Um)/(2*dh))/connection(ref,s,u)[2]
        for k in np.argsort(abs(K))[-6:]:
            pool.append((float(abs(K[k])),int(i[k]),str(frac),int(j[k])))
    out=[];seen=set()
    for _,i,f,j in sorted(pool,reverse=True):
        if i in seen:continue
        seen.add(i)
        out.append(exact_cell(ref,i,arb(f),j))
        if len(out)==3:break
    return out


def fv(x):
    return F.from_float(float(x))


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def rational_upper(points,sg,owner,z):
    N=[];X=[]
    for i in points:
        t,n=map(int,owner[i])
        if n<z['s_count']:
            pos=z['world'][t,0,n];w=cross(list(map(fv,z['world'][t,2,n])),list(map(fv,z['world'][t,1,n])))
        else:
            pos=z['poles'][t,n-z['s_count']];w=list(map(fv,z['normals'][t,n-z['s_count']]))
        N.append([sg*v for v in w]);X.append(list(map(fv,pos)))
    for sel in itertools.combinations(range(len(points)),4):
        W=[N[k] for k in sel];P=[X[k] for k in sel]
        weights=[]
        for i in range(4):
            A,B,C=W[:i]+W[i+1:]
            weights.append((-1)**i*dot(A,cross(B,C)))
        if all(v<=0 for v in weights):weights=[-x for x in weights]
        if not all(v>=0 for v in weights) or max(weights)==0:continue
        def rat(x):return arb(x.numerator)/x.denominator
        top=sum(b*dot(n,p) for b,n,p in zip(weights,W,P))
        bot=sum(rat(b)*rat(dot(n,n)).sqrt() for b,n in zip(weights,W))
        return dict(upper=str(rat(top)/bot),ids=[owner[points[k]].tolist() for k in sel])
    return None


def support(x,N,owner,z):
    result=[]
    for sg in [1,-1]:
        n=sg*N
        b=np.einsum('ij,ij->i',x,n)
        res=linprog([0.,0.,0.,-1.],A_ub=np.column_stack([n,np.ones(len(n))]),b_ub=b,
                    bounds=[(None,None)]*4,method='highs')
        if not res.success:raise RuntimeError(res.message)
        c=res.x[:3]
        resids=b-n@c-res.x[3]
        pts=np.flatnonzero(res.ineqlin.marginals<-.00000001)
        extra=np.argsort(resids)[:9]
        pts=list(dict.fromkeys([int(i) for i in np.r_[pts,extra]]))[:10]
        upper=rational_upper(pts,sg,owner,z)
        result.append(dict(orientation=sg,value=float(res.x[3]),center=c.tolist(),dual=upper))
    return result


def main():
    ctx.prec=140
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    parent=Path('newtensor')
    dat=np.load(parent/'fitted_reference.npz')
    p=previous.previous.audit.Pooled.__new__(previous.previous.audit.Pooled)
    p.rad=dat['original_radial'];p.ang=dat['original_angular'];p.C=dat['original_cholesky'];p.S=float(dat['S'])
    p.pole=float(dat['POLE']);p.u0=0.;p.h=2*np.pi/len(p.ang)
    ref=tensor.Correction(p,cfg['reference_radial'],cfg['reference_angular'])
    ref.coef=dat['coef']
    report=dict(curvatures=curvature_audit(ref),per_frame=[],joint=None)
    def save(): (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();print('DIRECTED_FROZEN_CURVATURE',json.dumps(report['curvatures']),flush=True)
    dd=np.load(parent/'final-six-2.npz');j=dd['world'];poles=dd['poles'];pn=dd['pole_normals'];s=dd['s']
    src=dict(world=j,poles=poles,normals=pn,s_count=len(s))
    xs=[];ns=[];owners=[]
    for t,tm in enumerate(dd['times']):
        x=np.vstack([j[t,0],poles[t]])
        n=np.vstack([np.cross(j[t,2],j[t,1]),pn[t]])
        n=n/np.linalg.norm(n,axis=-1)[:,None]
        owner=np.column_stack([np.full(len(x),t,dtype=int),np.arange(len(x))])
        rs=support(x,n,owner,src)
        report['per_frame'].append(dict(time=float(tm),orientations=rs));save()
        xs.append(x);ns.append(n);owners.append(owner)
    # A rigorous four-row upper witness from any single frame also applies to the joint question.
    # The full-cloud LP gives the joint optimum itself.
    jr=support(np.concatenate(xs),np.concatenate(ns),np.concatenate(owners),src)
    report['joint']=jr;save()
    print('SUPPORT_CENTERS',json.dumps([[[q['value'] for q in z['orientations']] for z in report['per_frame']],jr]),flush=True)


if __name__=='__main__':main()
