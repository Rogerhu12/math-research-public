"""Change the completely repaired ninth torus using joint cofactor length cones, intrinsic curvature, and a certified affine reach window."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
import certified_interval_scales as repair

parent=repair.parent
RUN=48938288785
HASH='103d26c184ea66ff23dde10d69793811affae7c1d6f2785f3dd93619811b938e'
UNIT=1<<25
OUT='actual_ninth_torus_world_and_one_static_reference_from_curvature_and_cofactor_length_windows.json'
PAR='certified_cofactor_world_controls_and_full_static_reference_on_the_repaired_ninth_torus.npz'
I=np.eye(3)


def vec(P):
    return np.array([P[0,0],P[1,1],P[2,2],P[0,1],P[0,2],P[1,2]])


def cv(v):
    v=np.asarray(v);x,y,z=np.moveaxis(v,-1,0)
    return np.stack([x*x,y*y,z*z,2*x*y,2*x*z,2*y*z],axis=-1)


def adj(P):
    # Formula works with dyadic object-integers as well as floating matrices.
    a,b,c=P[0,0],P[1,1],P[2,2];d,e,f=P[0,1],P[0,2],P[1,2]
    return np.array([[b*c-f*f,e*f-c*d,d*f-b*e],[e*f-c*d,a*c-e*e,d*e-a*f],[d*f-b*e,d*e-a*f,a*b-d*d]],dtype=object if P.dtype==object else float)


def determinant(P):
    return sum(v*w for v,w in zip(P[0],adj(P)[:,0]))


def upper_at_scalar(z,P):
    l=np.linalg.norm(z,axis=-1)
    return .5*(l*np.trace(P)-np.sum((z@P)*z,axis=-1)/l)


def lengths(z,P):
    return np.sqrt(np.sum((z@adj(P))*z,axis=-1))


def derivative(z,P):
    R=np.linalg.inv(P);v=z@R;d=np.sum(v*z,axis=-1);ell=np.sqrt(np.linalg.det(P)*d)
    first=np.array([R[0,0],R[1,1],R[2,2],2*R[0,1],2*R[0,2],2*R[1,2]])
    return .5*ell[:,None]*(first-cv(v)/d[:,None])


def cone(P):
    val,V=np.linalg.eigh(P);h=(np.prod(val)*val[0])**.25
    n=V[:,0];R=np.linalg.inv(P);R=R+np.outer(n,n)/val[0]
    d=.25*h*np.array([R[0,0],R[1,1],R[2,2],2*R[0,1],2*R[0,2],2*R[1,2]])
    return float(val[-1]-2*h+1),cv(V[:,-1])-2*d


def read(folder):
    d=json.loads((folder/repair.OUT).read_text())
    if not d['finished'] or not d['continuous'] or d['source']!=repair.RUN or d['source_sha']!=repair.HASH or not d['endpoint']['valid']:
        raise ValueError('incomplete rolling certificate for the changed ninth world')
    K,tk,den,ep,_,cap,_,clock,cn,guards=repair.load(folder)
    with np.load(folder/repair.PAR,allow_pickle=False) as z:
        law=z['pieces'].copy()
        if int(z['source'])!=repair.RUN or int(z['chart'])!=repair.CHART or int(z['scale_unit'])!=repair.UNIT or law.tolist()!=d['law']:raise ValueError('scale definition changed')
    pieces={j:[] for j in range(len(tk)-1)}
    for j,n,b,m,c,a,h in law.tolist():pieces[j].append([n/b,m/c,a,h])
    for j,line in pieces.items():
        if not line or line[0][0]!=0 or line[-1][1]!=1 or any(a[1]!=b[0] or a[3]!=b[2] for a,b in zip(line,line[1:])):raise ValueError('gap in corrected physical clock')
    if pieces[0][0][2]!=repair.UNIT or not all(pieces[j][-1][3]==pieces[j+1][0][2] for j in range(len(tk)-2)):raise ValueError('discontinuous corrected physical world')
    return K,tk,den,ep,cap,clock,cn,guards,pieces


def true_initial(K,den,q):
    J=parent.core.parent.geom.Basis(q,*K.shape[1:3],2).jets(K[0].astype(float)/den)
    N=np.cross(J[:,1],J[:,2]);size=np.linalg.norm(N,axis=1)
    n=N/size[:,None];b=(J[:,3:]@n[:,:,None])[...,0];K0=(b[:,0]*b[:,2]-b[:,1]**2)/(size*size)
    return n,K0


def directions(A,T,v):
    return np.einsum('...i,...ij->...j',v,A),np.einsum('...i,...ij->...j',v,T)


def fit(frames,Z0,angles,times,knots,normal,curvature,r,scalar,eps,trust):
    count=len(knots);ref=6*count;slack=ref+6;rows=parent.Rows(slack+1)
    sminus,splus=np.sqrt(1-eps),np.sqrt(1+eps)
    x=np.r_[np.tile(vec(I),count),vec(scalar*I),.1];bounds=[(a-trust,a+trust) for a in x[:ref]]
    bounds.extend([(a-.38,a+.38) for a in x[ref:slack]]+[(-.45,2.)])
    for j,z in enumerate(vec(I)):bounds[j]=(z,z)
    for k in range(1,count):
        width=max(.035,3.4*(knots[k]-knots[k-1]))
        for j in range(6):
            for sign in (-1,1):rows.add([6*k+j,6*(k-1)+j],[sign,-sign],width)
    for n,kk in zip(normal,curvature):rows.add(range(ref,slack),-cv(n),-r*np.sqrt(abs(kk)))
    hist=[];obj=np.zeros(slack+1);obj[-1]=1.
    fixed=np.einsum('di,pij->pdj',angles,Z0).reshape(-1,3)
    for it in range(19):
        A=parent.matrix(x[ref:slack]);P=np.stack([parent.matrix(x[6*k:6*k+6]) for k in range(count)])
        ev,E=np.linalg.eigh(A)
        rows.add(range(ref,slack),-cv(E[:,0]),-.52);rows.add(range(ref,slack),cv(E[:,-1]),2.1)
        geometric=max(0.,.52-ev[0],ev[-1]-2.1)
        for k,M in enumerate(P):
            breach,ww=cone(M);geometric=max(geometric,breach)
            rows.add(range(6*k,6*k+6),ww,-1)
            ev,U=np.linalg.eigh(M)
            rows.add(range(6*k,6*k+6),-cv(U[:,0]),-.50)
        excess=-np.inf
        def cuts(z0,zt,M,k,h):
            nonlocal excess
            for side in (0,1):
                if side==0:v=sminus*upper_at_scalar(z0,A)-lengths(zt,M)
                else:v=upper_at_scalar(zt,M)-splus*lengths(z0,A)
                ix=np.argpartition(v,-4)[-4:];excess=max(excess,float(v[ix].max()))
                a=(-derivative(zt[ix],M) if side==0 else derivative(zt[ix],I))
                b=(sminus*derivative(z0[ix],I) if side==0 else -splus*derivative(z0[ix],A))
                for j in range(len(ix)):
                    rows.add([*range(6*k,6*k+12),*range(ref,slack),slack],
                             [*((1-h)*a[j]),*(h*a[j]),*b[j],-1],0.)
        for t,T in zip(times,frames):
            k,h=parent.at(t,knots);M=(1-h)*P[k]+h*P[k+1]
            zt=np.einsum('di,pij->pdj',angles,T).reshape(-1,3);cuts(fixed,zt,M,k,h)
            G=(T@adj(M))@T.swapaxes(1,2);Q=(Z0@adj(A))@Z0.swapaxes(1,2)
            W=np.linalg.inv(np.linalg.cholesky(Q));_,V=np.linalg.eigh((W@G)@W.swapaxes(1,2))
            for direction in (V[:,:,0],V[:,:,1]):
                v=np.einsum('ni,nij->nj',direction,W);v/=np.linalg.norm(v,axis=1)[:,None]
                z0,zt=directions(Z0,T,v);cuts(z0,zt,M,k,h)
        hist.append([it,float(x[-1]),float(excess),float(geometric),len(rows.rhs)])
        if it and excess<x[-1]+3e-5 and geometric<3e-6:break
        result=linprog(obj,A_ub=rows.sparse(),b_ub=rows.rhs,bounds=bounds,method='highs')
        if not result.success:
            if it:return P,A,hist
            raise ArithmeticError(result.message)
        delta=result.x-x;amount=1.
        while amount>2**-16:
            cand=x+amount*delta
            if np.linalg.eigvalsh(parent.matrix(cand[ref:slack]))[0]>.4 and all(np.linalg.eigvalsh(parent.matrix(cand[6*k:6*k+6]))[0]>.35 for k in range(count)):break
            amount*=.5
        x=x+amount*delta
    return np.stack([parent.matrix(x[6*k:6*k+6]) for k in range(count)]),parent.matrix(x[ref:slack]),hist


def quantize(M):
    if np.max(abs(M-I))<1.e-9:return (UNIT*I).astype(np.int64),[UNIT,UNIT,UNIT]
    for _ in range(6):
        B=np.rint(M*UNIT).astype(np.int64);b=B.astype(object);eye=np.eye(3,dtype=int).astype(object)
        ev=np.linalg.eigvalsh(B.astype(float));low=int(np.floor(ev[0]))-2;high=int(np.ceil(ev[-1]))+2
        if low<=0 or not parent.psd(b-low*eye) or not parent.psd(high*eye-b):raise ArithmeticError('unverified cofactor eigenvalue bounds')
        h=isqrt(isqrt(int(determinant(b))*low));beta=2*h-high
        if beta>=UNIT:return B,[low,high,h]
        if beta<=0:raise ArithmeticError('spatial matrix outside the full reach cone')
        M=B.astype(float)/UNIT*((UNIT+12)/beta)
    raise ArithmeticError('failed finite cofactor cone after dyadic realization')


def endpoint(K,den,ep,c,guards,B,terminal):
    P=adj(B.astype(object));A=[[arb(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(i+1):
            x=arb(int(P[i,j]))/(UNIT*UNIT)-sum((A[i][k]*A[j][k] for k in range(j)),arb(0))
            A[i][j]=x.sqrt() if i==j else x/A[j][j]
    scale=arb(terminal.numerator)/terminal.denominator
    R=np.array([[round(float((scale*y*parent.DEN).mid())) for y in row] for row in A],dtype=np.int64)
    o=parent.registered_ends(K,den,ep,c,guards,R)
    op=sum((abs(scale*A[i][j]-arb(int(R[i,j]))/parent.DEN) for i in range(3) for j in range(3)),arb(0))
    bound=max(sum(abs(int(v)) for v in row) for row in K[-1].reshape(-1,3))
    err=F(float(np.nextafter(float(op.upper()),np.inf)))*bound/den
    cap=F(*ep['D_rational'])
    for row in o['signed']:
        f=F(row[1],row[2])-err/cap;row[1:]=[f.numerator,f.denominator]
    o['valid']=all(10*n>3*d for _,n,d in o['signed']);o['cholesky_position_error_upper']=[err.numerator,err.denominator]
    return o


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=180
    K,tk,den,ep,cap,c,cn,guards,clock=read(p);r=cap/10
    def world(q,t):
        j,h=parent.at(t,tk);scale=repair.gain_on(clock[j],h)
        return scale*parent.physics(K,tk,den,c,cn,q,t)
    knots=np.unique(np.r_[np.linspace(0,1,25),tk[::35],cn[::5]])
    times=np.unique(np.r_[knots,(knots[:-1]+knots[1:])/2,tk[::8],(np.arange(37)+.741)/37])
    q=np.unique(np.vstack([parent.core.parent.points((31,37),.241),parent.core.parent.points((21,25),.553),
                 *(np.asarray(a['q']) for a in guards),np.array([a['q'] for a in c.patches])]),axis=0)
    n,kappa=true_initial(K,den,q);Z=world(q,0.);white=np.linalg.inv(np.linalg.cholesky(Z@Z.swapaxes(1,2)))
    frames=[white@world(q,t) for t in times];Z0=white@Z
    lam=np.array([np.linalg.eigvalsh(T@T.swapaxes(1,2)) for T in frames]);scalar=np.sqrt((lam.min()+lam.max())/2)
    base=np.tile((UNIT*I).astype(np.int64),(len(knots),1,1));laws=[base];refs=[np.rint(scalar*UNIT*I).astype(np.int64)]
    evidence=[np.tile([UNIT,UNIT,UNIT],(len(knots),1))];desc=['unmodified repaired ninth world'];history=[]
    theta=np.pi*(np.arange(8)+.319)/8;angles=np.c_[np.cos(theta),np.sin(theta)]
    for eps,trust in ((.54,.16),(.48,.24),(.43,.29)):
        M,A,h=fit(frames,Z0,angles,times,knots,n,kappa,float(r),scalar,eps,trust);history.append(h)
        for amp in (.5,1.):
            case=[quantize((1-amp)*I+amp*x) for x in M];B=np.stack([x[0] for x in case]);proof=[x[1] for x in case]
            Q=np.rint(UNIT*((1-amp)*scalar*I+amp*A)).astype(np.int64)
            if not parent.psd(Q.astype(object)-np.eye(3,dtype=int)):raise ArithmeticError('invalid positive comparison cofactor')
            laws.append(B);refs.append(Q);evidence.append(proof);desc.append([eps,trust,amp])
    del frames,lam
    terminal=F(clock[len(tk)-2][-1][3],repair.UNIT)
    ends=[endpoint(K,den,ep,c,guards,B[-1],terminal) for B in laws]
    np.savez_compressed(o/PAR,source=RUN,knots=knots,denominator=UNIT,cofactors=np.stack(laws),reference_cofactors=np.stack(refs),tube_certificates=np.stack(evidence))
    Q=np.unique(np.vstack([q,parent.core.parent.points((61,67),.613),parent.core.parent.points((59,63),.247)]),axis=0)
    ts=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,knots,times,(np.arange(109)+.341)/109,(np.arange(97)+.707)/97])
    Z=world(Q,0.);n,K0=true_initial(K,den,Q);W=[]
    for A in refs:
        S=adj(A.astype(float)/UNIT);W.append(np.linalg.inv(np.linalg.cholesky((Z@S)@Z.swapaxes(1,2))))
    lower=np.full((len(laws),2),np.inf);upper=np.zeros_like(lower)
    curvature=[]
    for A in refs:
        deno=np.sum((n@(A.astype(float)/UNIT))*n,axis=1);v=float(r)**2*K0/deno**2
        curvature.append([float(v.min()),float(v.max())])
    D=dict(finished=False,source=RUN,source_zip=HASH,source_world=repair.RUN,cases=desc,training=[len(times),len(q)],
           independent=[len(ts),len(Q)],radius=[r.numerator,r.denominator],endpoints=ends,programs=history,static_normalized_gaussian_curvature=curvature)
    def save():(o/OUT).write_text(json.dumps(D))
    for h,t in enumerate(ts):
        z=world(Q,t);i,w=parent.at(t,knots)
        for j,B in enumerate(laws):
            M=((1-w)*B[i]+w*B[i+1])/UNIT;P=adj(M);v=W[j]@z
            for k,R in enumerate((I,P)):
                vals=np.linalg.eigvalsh((v@R)@v.swapaxes(1,2));lower[j,k]=min(lower[j,k],vals[:,0].min());upper[j,k]=max(upper[j,k],vals[:,1].max())
        if (h+1)%160==0:D.update(priced=h+1,lower=lower.tolist(),upper=upper.tolist());save()
    peak=np.maximum(1-lower,upper-1)
    valid=[j for j in range(1,len(laws)) if ends[j]['valid'] and peak[j,1]+1.e-7<min(peak[j,0],peak[0,0])]
    best=min(valid,key=lambda j:peak[j,1],default=None)
    shape=(37,41);sites=parent.core.parent.points(shape,.49);initial=world(sites,0.)
    audit={}
    for j in sorted({0,*([best] if best is not None else [])}):
        A=refs[j].astype(float)/UNIT
        H=parent.PeriodicForms((initial@np.linalg.cholesky(adj(A))).reshape(*shape,2,3))
        rows=[]
        for t in np.unique(np.r_[knots,tk[::12],1.]):
            i,w=parent.at(t,knots)
            B=((1-w)*laws[j][i]+w*laws[j][i+1])/UNIT
            G=parent.PeriodicForms((world(sites,t)@np.linalg.cholesky(adj(B))).reshape(*shape,2,3))
            rows.append([float(t),float(G.area),*G.H.ravel().tolist()])
        audit[j]=dict(target=[float(H.area),*H.H.ravel().tolist()],world=rows)
    D['marked_periods_and_areas']=audit
    D.update(finished=True,selected=best,lower=lower.tolist(),upper=upper.tolist());save()
    for j in sorted({0,*([best] if best is not None else [])}):
        print('cofactor curvature and reach preserving physical fields',j,D['independent'],lower[j],upper[j],curvature[j],[(s,n/d) for s,n,d in ends[j]['signed']],ends[j]['image'],flush=True)


if __name__=='__main__':main()
