"""Signed R607 optical first-insertion design on a prescribed mask.

The integrator keeps both signed time phases and the zero Fourier mode.
The transform at each end is the exact Frobenius change of basis of the
cosecant equation.  Dyadic clock cuts define the piecewise Filon design.
Numerical quadrature errors and current-field comparison bounds are separate.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.special import gammaln, roots_genlaguerre

NU = 1.0 / 6.0
BITS = 128
mp.mp.dps = 85
ALPHA = (-1114 + 3 * mp.sqrt(3)) / 1693


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def phase_grid(frequencies, ticks, denominator, three_s_over_pi):
    """exp(i*3*d*S*tick/denominator), including frequencies near 2^48."""
    scale = 1 << BITS
    step = int(mp.nint(three_s_over_pi * scale))
    modulus = 2 * denominator * scale
    result = np.empty((len(ticks), len(frequencies)), dtype=np.complex128)
    for i, tick in enumerate(ticks):
        residue = np.fromiter(
            (((int(d) * int(tick) * step + modulus//2) % modulus - modulus//2)
             / (denominator * scale) for d in frequencies), dtype=float)
        result[i] = np.exp(1j*np.pi*residue)
    return result


def gamma_ratio(k, a, b):
    """Gamma(k+a)/Gamma(k+b).  The large-k branch avoids log-Gamma subtraction."""
    if k < 4096:
        return math.exp(gammaln(k+a)-gammaln(k+b))
    def bernoulli(x):
        return (x*x-x+1/6, x**3-1.5*x*x+.5*x,
                x**4-2*x**3+x*x-1/30)
    ba, bb = bernoulli(a), bernoulli(b)
    z = ((ba[0]-bb[0])/(2*k) - (ba[1]-bb[1])/(6*k*k)
         + (ba[2]-bb[2])/(12*k**3))
    return k**(a-b)*math.exp(z)


def endpoint_columns(modes, omega, three_s_over_pi):
    """[slow,fast] x [Y+,Y-] at S,N for powers of inward optical distance."""
    k = 3*np.abs(modes)/omega
    slow = np.array([gamma_ratio(h,1.,1.-NU) for h in k])
    slow *= math.gamma(1-2*NU)/math.gamma(1-NU)*(2*omega)**NU
    fast = np.array([gamma_ratio(h,1.,NU) for h in k])
    fast *= math.gamma(2*NU-1)/math.gamma(NU)*(2*omega)**(1-NU)
    ang = np.array([NU,1-NU])*np.pi/2
    south = np.stack((slow,fast), axis=1)[:,:,None] * np.exp(-1j*ang[:,None]*np.array([1,-1]))
    terminal = phase_grid(np.abs(modes), [1], 1, three_s_over_pi)[0]
    north = south.conj()*np.stack((terminal, terminal.conj()),axis=1)[:,None,:]
    return south,north


def shape_amplitude(k, clock, quadrature_order):
    """Euler beta amplitude without its plane phase on 0<s/S<1."""
    nodes, weights = roots_genlaguerre(quadrature_order,-NU)
    answer = np.empty((len(clock),len(k)),np.complex128)
    for first in range(0,len(k),256):
        ids = slice(first,first+256)
        c = k[ids,None]+NU
        y = nodes[None,:]/c
        v_gap = -np.expm1(-y)
        wt = weights*(v_gap/y)**(-NU)
        wt /= wt.sum(axis=1)[:,None]
        for i,r in enumerate(clock):
            if r<=0 or r>=1:
                answer[i,ids] = 0.
                continue
            w = np.exp(2j*np.pi*r)
            one_minus = -np.expm1(2j*np.pi*r)
            den = one_minus+w*v_gap
            answer[i,ids] = np.sum(wt*np.exp(NU*(np.log(one_minus)-np.log(den))),axis=1)
    return answer


def filon_weights(phase0, phase1, omega_h):
    """Integrate the two linear shape functions against the exact plane wave."""
    z = 1j*omega_h
    small = np.abs(z)<.025
    zlarge = np.where(small,1.+0j,z)
    i0 = (phase1-phase0)/zlarge
    i1 = (phase1-i0)/zlarge
    if np.any(small):
        zs = z[small]
        c0, c1 = np.zeros_like(zs), np.zeros_like(zs)
        p = np.ones_like(zs)
        for l in range(12):
            c0 += p/(l+1)
            c1 += p/(l+2)
            p *= zs/(l+1)
        i0[small] = phase0[small]*c0
        i1[small] = phase0[small]*c1
    return i0-i1,i1


def signed_pairs(modes,shift):
    """Clip only endpoints. Both angular signs are represented, including zero."""
    j = modes+shift
    index = np.searchsorted(modes,j)
    ok = index<len(modes)
    ok[ok] &= modes[index[ok]]==j[ok]
    return index[ok],np.flatnonzero(ok)


def exact_mask(root):
    # All decimal integer magnitudes come from the unaltered Q160 congruence sieve.
    a=[np.arange(80000,dtype=np.int64)]
    for i,n in enumerate((12169,1118,1259)):
        v=np.loadtxt(root/f"mask-{i}.txt",dtype=np.int64,ndmin=1)
        if len(v)!=n:raise ValueError("incomplete exact dyadic mask")
        a.append(v)
    v=np.concatenate(a)
    if len(v)!=94546 or not np.all(np.diff(v)>0):
        raise ValueError("finite index list")
    return v


def normalized_columns(raw):
    # Entry magnitudes are the actual Gamma factors in the slow and fast rows.
    # Their ratio is R_* (n), including n=0; normalized slow/fast have
    # inward powers sqrt(3/2)/sqrt(R_*), sqrt(3/2)*sqrt(R_*).
    amp=np.abs(raw[:,:,0])
    R=amp[:,1]/amp[:,0]
    eq=raw/amp[:,:,None]
    rhs=np.zeros_like(eq)
    rhs[:,0,0]=np.sqrt(1.5/R)/amp[:,0]
    rhs[:,1,1]=np.sqrt(1.5*R)/amp[:,1]
    z=np.linalg.solve(eq,rhs)
    check=np.max(np.abs(eq@z-rhs)/np.max(np.abs(rhs),axis=(1,2))[:,None,None])
    if check>2e-13:raise ArithmeticError("Frobenius transform residual")
    return z


def prepare(root,out):
    out.mkdir(exist_ok=True)
    v=exact_mask(root)
    with np.load(root/"signed-optical-measure.npz") as f:
        r=f["clock"];coeff=f["real"]+1j*f["imag"];S=float(f["s"])
    den=len(r)-1
    if not np.array_equal(r,np.arange(den+1)/den):
        raise ValueError("Filon mesh must be exactly dyadic")
    omega=np.pi/S
    k=v*3/omega
    amps=shape_amplitude(k,r,24)
    ix=np.unique(np.r_[np.arange(32),np.searchsorted(v,[354,355,512,2048,80000,2**30,2**42]),len(v)-1])
    a48=shape_amplitude(k[ix],r,48)
    diag=float(np.max(np.abs(amps[:,ix]-a48)))
    individual=[]
    for m in (0,1,7,23):
        k0=mp.mpf(int(3*v[m]))/(-3/ALPHA)
        for pos in (13,33,79,101):
            w=mp.exp(2j*mp.pi*pos/den)
            val=complex((1-w)**(mp.mpf(1)/6)*mp.hyp2f1(mp.mpf(1)/6,k0+mp.mpf(1)/6,k0+1,w))
            individual.append(float(abs(val-amps[pos,m])))
    if max(individual)>.015: raise ValueError(("Euler normalization or quadrature",max(individual)))
    # At k=0 the oppositely directed derivatives still span at the midpoint.
    # The n=0 ODE is nonsingular there. Both formulas extend by continuity.
    ss,nn=endpoint_columns(v,omega,-ALPHA)
    cs,cn=normalized_columns(ss),normalized_columns(nn)
    p=phase_grid(v,[1],den,-ALPHA)[0]
    phases=np.empty_like(amps)
    phases[0]=1.
    for i in range(1,den+1):
        phases[i]=phase_grid(v,[i],den,-ALPHA)[0] if i%16==0 else phases[i-1]*p
    np.save(out/"amplitudes.npy",amps)
    np.save(out/"phases.npy",phases)
    np.savez(out/"indices-and-ends.npz",magnitudes=v,south=cs,north=cn,coeff=coeff,S=S)
    d=dict(magnitudes=len(v),signedModes=2*len(v)-1,clockBins=den,sidebands=coeff.shape[1],
           sampledEuler24vs48=diag,sampledHypergeometric=max(individual),comparisonSHA=sha(root/"signed-optical-measure.npz"),
           centerConvention="south and north Frobenius slow,fast basis; time integral before symplectic sign")
    (out/"basis.json").write_text(json.dumps(d,indent=2)+"\n")
    print("JOST_BASIS",json.dumps(d),flush=True)


def tests(mag,index,role):
    # Real even amplitudes in the complex two-sided basis, with both trace slots.
    v=1./(1.+(index%113))
    t=1.+(index%13)
    f=np.stack((np.cos(t+role)*v,np.sin(2*t-role)*v),axis=1)
    return f*np.where(mag>0,1/np.sqrt(2.),1.)[:,None]


def act(root,out,shift):
    out.mkdir(exist_ok=True)
    with np.load(root/"indices-and-ends.npz") as f:
        mag,cs,cn,uu,S=[f[k] for k in ("magnitudes","south","north","coeff","S")]
    modes=np.r_[-mag[:0:-1],mag]
    ix=np.searchsorted(mag,abs(modes))
    f=tests(abs(modes),ix,.25)
    g=tests(abs(modes),ix,.75)
    cs,cn=cs[ix],cn[ix]
    svec=np.einsum("mab,mb->ma",cs,f)
    nvec=np.einsum("mab,mb->ma",cn,g)
    rows,cols=signed_pairs(modes,shift)
    A=np.load(root/"amplitudes.npy",mmap_mode="r")
    P=np.load(root/"phases.npy",mmap_mode="r")
    den=len(uu)-1;h=float(S)/den
    blocks=np.zeros((len(rows),2,2),complex)
    for start in range(0,len(rows),1024):
        end=min(start+1024,len(rows))
        rr,cc=rows[start:end],cols[start:end]
        ja,ka=ix[rr],ix[cc]
        ja_amp,ka_amp=A[:,ja],A[:,ka]
        ja_phase,ka_phase=P[:,ja],P[:,ka]
        for i,rho in enumerate((1,-1)):
            for j,sig in enumerate((1,-1)):
                # Exactly remove the plane before linearly interpolating its envelope.
                vj=ja_amp if rho==-1 else ja_amp.conj()
                vk=ka_amp if sig==1 else ka_amp.conj()
                e=uu[:,shift,None]*vj*vk
                pj=ja_phase if rho==-1 else ja_phase.conj()
                pk=ka_phase if sig==1 else ka_phase.conj()
                ph=pj*pk
                dw=(sig*mag[ka]-rho*mag[ja])*(3*h)
                left,right=filon_weights(ph[:-1],ph[1:],np.broadcast_to(dw,ph[:-1].shape))
                blocks[start:end,i,j]=h*np.sum(left*e[:-1]+right*e[1:],axis=0)
    fwd=np.zeros(svec.shape,complex);adj=np.zeros(nvec.shape,complex)
    def pair(r,c,b):
        fwd[r]+=np.einsum("mab,mb->ma",b,svec[c])
        adj[c]+=np.einsum("mba,mb->ma",b.conj(),nvec[r])
    pair(rows,cols,blocks)
    if shift:pair(cols,rows,blocks.conj().transpose(0,2,1))
    fwd=np.einsum("mba,mb->ma",cn.conj(),fwd)
    adj=np.einsum("mba,mb->ma",cs.conj(),adj)
    x=np.vdot(g,fwd);y=np.vdot(adj,f)
    err=abs(x-y)/(1+abs(x)+abs(y))
    if err>2e-12:raise ValueError("adjoint application")
    np.savez_compressed(out/f"jost-difference-{shift}.npz",row=rows.astype("i4"),col=cols.astype("i4"),jost=blocks)
    np.savez_compressed(out/f"jost-image-{shift}.npz",forward=fwd,reverseAdjoint=adj)
    d=dict(angularDifference=shift,pairs=len(rows),sourceModes=len(mag),maxStoredJostEntry=float(np.max(np.abs(blocks))),hermitianInput=not np.any(uu.imag),
           forwardEnergy=float(np.linalg.norm(fwd)),adjointEnergy=float(np.linalg.norm(adj)),
           transposeCheck=float(err),referenceToTarget="separate measured difference bound in comparison.json")
    (out/f"readout-{shift}.json").write_text(json.dumps(d)+"\n")
    print("FINITE_DIRECTED_JOST",json.dumps(d),flush=True)



def merge(root,out):
    out.mkdir(exist_ok=True)
    reports=[];forward=None;adjoint=None;sup=0.
    for shift in range(17):
        p=list(root.rglob(f"readout-{shift}.json"))
        z=list(root.rglob(f"jost-image-{shift}.npz"))
        if len(p)!=1 or len(z)!=1:raise ValueError("partial matrix-vector product")
        d=json.loads(p[0].read_text());reports.append(d)
        with np.load(z[0]) as a:
            if forward is None:
                forward=np.zeros_like(a["forward"]);adjoint=np.zeros_like(forward)
            forward+=a["forward"];adjoint+=a["reverseAdjoint"]
        sup=max(sup,d["maxStoredJostEntry"])
    with np.load(next(root.rglob("indices-and-ends.npz"))) as f:
        mag=f["magnitudes"]
    modes=np.r_[-mag[:0:-1],mag];ix=np.searchsorted(mag,abs(modes))
    src=tests(abs(modes),ix,.25);obs=tests(abs(modes),ix,.75)
    x=np.vdot(obs,forward);y=np.vdot(adjoint,src)
    err=abs(x-y)/(1+abs(x)+abs(y))
    parity=max(np.max(abs(forward-forward[::-1])),np.max(abs(adjoint-adjoint[::-1])))
    if err>5e-12 or parity>3e-9*(1+np.max(abs(forward))+np.max(abs(adjoint))):
        raise ValueError(("full mask reciprocity or reflection",err,parity))
    # This bound is valid for the actual measured R607 rotated chart, including
    # the finite quadrature error of every stored entry. Use the Schur test on
    # the two signed angular indices and both time branches. It is a fallback.
    # Each raw Jost has real-axis modulus at most 2, even for j=0.
    q=json.loads(next(root.rglob("comparison.json")).read_text())
    from decimal import Decimal, localcontext, ROUND_CEILING
    with localcontext() as ctx:
        ctx.prec=60;ctx.rounding=ROUND_CEILING
        delta=Decimal(q["trueMinusInterpolatedMeasureL1"])
        model=Decimal.from_float(q["modelMassUpper"])
        h=Decimal.from_float(sup)
        n=2*len(modes)
        # Every reported G entry is binary64 complex; 2*sup+1e-12
        # encloses each stored modulus including the rounding of abs.
        stored=66*(2*h+Decimal("1e-12"))
        rowBound=min(4*Decimal("2149.367930")*n+stored,4*delta*n+8*model+stored)
    d=dict(magnitudes=len(mag),signedModeCount=len(modes),forwardNorm=float(np.linalg.norm(forward)),
           adjointNorm=float(np.linalg.norm(adjoint)),realPairing=[float(x.real),float(x.imag)],
           transposeCheck=float(err),evenLeakage=float(parity),actualMinusStoredRawJostSchur=float(np.nextafter(float(rowBound),np.inf)),
           missing=["tight localized true signed-kernel defect","at least two insertions, ordinary and endpoint graph feedback","continuous material, 710 history and phase"])
    np.savez_compressed(out/"applied-first-insertion.npz",signed=modes,forward=forward,adjoint=adjoint)
    (out/"finite-bulk-first-action.json").write_text(json.dumps(d,indent=2)+"\n")
    print("COMPLETE_FINITE_BULK_FIRST_INSERTION",json.dumps(d),flush=True)


def apply_stored(root,out,data):
    """Apply all saved branches to an arbitrary canonical two-trace vector, in both directions."""
    with np.load(next(root.rglob("indices-and-ends.npz"))) as f:
        mag,cs,cn=[f[k] for k in ("magnitudes","south","north")]
    modes=np.r_[-mag[:0:-1],mag];ix=np.searchsorted(mag,abs(modes))
    with np.load(data) as f:
        if not np.array_equal(f["signed"],modes):raise ValueError("input modes")
        u,v=f["source"],f["test"]
    if u.shape!=v.shape or u.shape!=(len(modes),2):raise ValueError("two trace slots required")
    cs,cn=cs[ix],cn[ix]
    u=np.einsum("mab,mb->ma",cs,u);v=np.einsum("mab,mb->ma",cn,v)
    fw=np.zeros_like(u);ad=np.zeros_like(v)
    for k in range(17):
        with np.load(next(root.rglob(f"jost-difference-{k}.npz"))) as b:
            r,c,G=b["row"],b["col"],b["jost"]
        fw[r]+=np.einsum("mab,mb->ma",G,u[c])
        ad[c]+=np.einsum("mba,mb->ma",G.conj(),v[r])
        if k:
            fw[c]+=np.einsum("mba,mb->ma",G.conj(),u[r])
            ad[r]+=np.einsum("mab,mb->ma",G,v[c])
    fw=np.einsum("mba,mb->ma",cn.conj(),fw)
    ad=np.einsum("mba,mb->ma",cs.conj(),ad)
    out.mkdir(exist_ok=True)
    np.savez(out/"matvec.npz",signed=modes,forward=fw,reverseAdjoint=ad)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("mode",choices=["prepare","act","merge","apply"])
    p.add_argument("root",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--shift",type=int,default=0)
    p.add_argument("--vectors",type=Path)
    a=p.parse_args()
    if a.mode=="prepare":prepare(a.root,a.out)
    elif a.mode=="act":act(a.root,a.out,a.shift)
    elif a.mode=="merge":merge(a.root,a.out)
    else:apply_stored(a.root,a.out,a.vectors)
