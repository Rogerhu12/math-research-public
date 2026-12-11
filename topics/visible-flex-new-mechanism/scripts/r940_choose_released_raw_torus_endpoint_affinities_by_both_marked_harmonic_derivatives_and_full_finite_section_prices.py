"""Five physical endpoint affinities with actual marked harmonic derivatives and dyadic raw world updates."""
import numpy as np
from scipy.linalg import expm
from affine_conformal_rows import Periods


def coordinates(H):
    ld=np.linalg.slogdet(H)[1]
    return np.array([np.log(H[0,0])-.5*ld,H[0,1]*np.exp(-.5*ld)])


def columns(H):
    TI=H.T;inv=H.inverse;D=H.D;rho=H.density
    E=[]
    for i,j in ((0,0),(1,1),(0,1),(0,2),(1,2)):
        e=np.zeros((3,3));e[i,j]=e[j,i]=1.
        if i==j:e[2,2]=-1.
        E.append(e)
    J=[];det=np.sqrt(np.linalg.det(H.H));h00=H.H[0,0];h01=H.H[0,1]
    for e in E:
        dg=2*TI@e@TI.swapaxes(-1,-2)
        tr=np.einsum('...ij,...ji->...',inv,dg)
        dc=.5*tr[...,None,None]*H.C-rho[...,None,None]*(inv@dg@inv)
        dh=(D.swapaxes(-1,-2)@dc@D).mean((0,1));halftrace=.5*np.trace(np.linalg.solve(H.H,dh))
        J.append([dh[0,0]/h00-halftrace,(dh[0,1]-h01*halftrace)/det])
    return np.asarray(E),np.asarray(J).T


def dyadic(P,increment,den):
    C=np.asarray(increment,dtype=np.int64)
    if max(abs(int(x)) for x in (P.min(),P.max()))*int(np.max(np.sum(abs(C),axis=0)))>=2**62:
        raise ArithmeticError('raw affine endpoint product exceeds exact integer range')
    return P+(P@C+den//2)//den


def candidates(end,fit,ref):
    sh=(39,45);q=fit.points(sh);B=fit.Basis(q,*fit.SH,1)
    wanted=coordinates(ref.period(sh))
    den=2**22
    from affine_conformal_rows import DEN
    def period(P):
        return Periods(B.jets(P/DEN)[:,1:3].reshape(*sh,2,3))
    out=[];info=[]
    for P in end:
        ph=period(P);start=coordinates(ph.H)
        E,J=columns(ph)
        sv=np.linalg.svd(J,compute_uv=False)
        u=np.linalg.lstsq(J,wanted-start,rcond=1e-6)[0]
        e=np.einsum('k,kij->ij',u,E)
        length=np.linalg.norm(e,ord=2)
        if length>.16:e*=.16/length
        probes=[];used=set()
        for gain in (.125,.25,.5,.75,1.,1.5):
            inc=np.rint(den*(expm(gain*e)-np.eye(3))).astype(np.int64)
            if inc.tobytes() in used:continue
            used.add(inc.tobytes());Q=dyadic(P,inc,den)
            coords=coordinates(period(Q).H)
            score=float(np.linalg.norm(coords-wanted))
            probes.append((score,gain,inc,coords,Q))
        baseline=float(np.linalg.norm(start-wanted))
        pool=sorted([v for v in probes if v[0]<baseline-1e-8],key=lambda v:v[0])
        zero=(baseline,0.,np.zeros((3,3),np.int64),start,P)
        first=pool[0] if pool else zero
        alternatives=[v for v in pool if v[1]<=first[1]*.51]
        second=alternatives[0] if alternatives else zero
        out.append([first[4],second[4]])
        info.append(dict(initial=start.tolist(),target=wanted.tolist(),singular=sv.tolist(),
            initial_error=baseline,gains=[v[1] for v in probes],actual_errors=[v[0] for v in probes],
            choices=[dict(gain=z[1],increment=z[2].tolist(),coordinates=z[3].tolist()) for z in (first,second)]))
    return np.asarray(out).swapaxes(0,1),dict(denominator=den,endpoints=info)
