"""Finite Cayley-closure readings on one explicitly preserved thick octic.

A four-jet determines the candidate cubic rational denominator on its
rank-three patches. Its predicted fifth and sixth rotation coefficients are
tested against the original rotation equation. The prescribed metric, ray,
and finite-dimensional gauge on refinement are all recorded. A finite set
of probes is a numerical diagnostic; it does not certify an identity.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from scipy.fft import dct, rfft
from scipy.optimize import least_squares

from r935_longdouble_refined_meridian_and_rotation_fields import LD, _fraction, _json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid, PoleGreenAction


def dot(a,b):
    return np.sum(a*b,axis=-1,dtype=LD)


def norm(a):
    return np.sqrt(dot(a,a))


def _weights(nodes,x):
    """Value and derivative of the local Lagrange cardinal polynomial."""
    w=np.empty(len(nodes),dtype=LD)
    dw=np.empty_like(w)
    for k,xi in enumerate(nodes):
        z=np.delete(nodes,k)
        denom=np.prod(xi-z)
        v=x-z
        w[k]=np.prod(v)/denom
        dw[k]=sum(np.prod(np.delete(v,j)) for j in range(len(v)))/denom
    return w,dw


def sample_rotations(work,rotations,P,latitudes,phases):
    # Interpolate the same physical materials at each refinement. Angular
    # interpolation differentiates the complete discrete Fourier interpolant;
    # xi derivatives use local degree-eight polynomials on the compact band.
    g=work.g
    phases=np.asarray(phases,dtype=LD)*np.arccos(LD(-1))
    freq=np.arange(len(work.p)//2+1,dtype=LD)
    exp=np.exp(1j*freq[:,None]*phases[None,:])
    factor=np.full(len(freq),LD(2)/len(work.p))
    factor[0]/=2
    if len(work.p)%2==0:
        factor[-1]/=2
    ef=factor[:,None]*exp
    ed=1j*freq[:,None]*ef
    blocks,refs,labels=[],[],[]
    for zi in latitudes:
        xi=np.arctanh(LD(str(zi)))
        center=int(np.searchsorted(g.x,xi))
        start=min(max(0,center-4),g.n-9)
        sl=slice(start,start+9)
        b,db=_weights((g.x[sl]-xi)/g.dx,LD(0))
        db/=g.dx
        jet=np.zeros((5,3,len(phases),3),dtype=LD)
        for j in range(1,5):
            f=rfft(rotations[j][sl],axis=1)
            ang=np.einsum("nkd,ka->nad",f,ef,optimize=False).real
            pa=np.einsum("nkd,ka->nad",f,ed,optimize=False).real
            jet[j,0]=np.tensordot(b,ang,axes=(0,0))
            jet[j,1]=np.tensordot(db,ang,axes=(0,0))
            jet[j,2]=np.tensordot(b,pa,axes=(0,0))
        blocks.append(jet)
        s=g.shape_at(xi)
        cp,sp=np.cos(phases),np.sin(phases)
        Xx=np.stack((s.rhox*cp,s.rhox*sp,np.full(len(cp),s.u**2)),axis=-1)/np.sqrt(P)
        Xp=np.stack((-s.rho*sp,s.rho*cp,np.zeros_like(cp)),axis=-1)/np.sqrt(P)
        refs.append(np.stack((Xx,Xp)))
        labels.extend([[float(zi),float(phi)] for phi in phases])
    return np.concatenate(blocks,axis=2),np.concatenate(refs,axis=1),labels


def gauge_four_jet(jets,load,ambient):
    """Precompose t+alpha*t^3+beta*t^4 and multiply a single spatially constant rotation on the left."""
    w=jets.copy()
    alpha,beta=load
    w[4]+=2*alpha*jets[2]+beta*jets[1]
    w[3]+=alpha*jets[1]
    v=np.asarray(ambient,dtype=LD)
    out=np.zeros_like(w)
    scalar=np.zeros(w.shape[:3],dtype=LD)
    for n in range(1,5):
        out[n]=w[n]
        out[n,0]+=v[n-1]
        for i in range(1,n):
            m=n-i
            for deriv in range(3):
                out[n,deriv]+=np.cross(v[i-1],w[m,deriv])
                scalar[n,deriv]+=dot(v[i-1],w[m,deriv])
        # (1 - v.w) * out = v + w + v x w, coefficientwise for
        # value and each of its two spatial derivatives.
        for i in range(2,n):
            m=n-i
            out[n]+=scalar[i,0,:,None]*out[m]
            for deriv in (1,2):
                out[n,deriv]+=scalar[i,deriv,:,None]*out[m,0]
    return out


def rational_residuals(jets,reference,known_high=None):
    """Optional known_high={5:values5,6:values6} compares a real six-jet."""
    # Index 0,1,2 of each spatial jet denotes value, xi, material angle.
    w=np.zeros((7,*jets.shape[1:]),dtype=LD)
    w[:5]=jets
    columns=[w[i,0] for i in (3,2,1)]
    dual=[np.cross(columns[1],columns[2]),np.cross(columns[2],columns[0]),
          np.cross(columns[0],columns[1])]
    determinant=dot(columns[0],dual[0])
    lengths=norm(columns[0])*norm(columns[1])*norm(columns[2])
    rank=abs(determinant)/np.maximum(lengths,LD("1e-80"))
    good=rank>LD("1e-8")
    safe=np.where(good,determinant,LD(1))
    coeff=np.zeros((4,3,w.shape[2]),dtype=LD)
    for j in range(1,4):
        coeff[j,0]=-dot(dual[j-1],w[4,0])/safe
    for index in (1,2):
        rhs=w[4,index]+sum(coeff[i,0,:,None]*w[4-i,index] for i in range(1,4))
        for j in range(1,4):
            coeff[j,index]=-dot(dual[j-1],rhs)/safe
    for n in (5,6):
        for j in range(1,4):
            w[n]-=coeff[j,0,:,None]*w[n-j]
            for index in (1,2):
                w[n,index]-=coeff[j,index,:,None]*w[n-j,0]
    Xx,Xp=reference
    area=norm(np.cross(Xx,Xp))
    residual=[]
    scales=[]
    for n in range(1,7):
        K=np.cross(w[n,1],Xp)-np.cross(w[n,2],Xx)
        r=K.copy()
        scale=norm(K)
        for i in range(1,n):
            j=n-i
            term=(np.cross(np.cross(w[i,0],w[j,1]),Xp)-
                  np.cross(np.cross(w[i,0],w[j,2]),Xx))
            r-=term
            scale+=norm(term)
        residual.append(r/area[:,None])
        scales.append(np.maximum(LD(1),scale/area))
    extra={}
    if known_high is not None:
        for n,actual in known_high.items():
            extra[n]=norm(np.asarray(actual,dtype=LD)-w[n,0])
    return np.array(residual),np.array(scales),rank,good,coeff,extra


def probe_summary(r,s,rank,good,coeff,labels,train):
    rows=[]
    for j,point in enumerate(labels):
        row=dict(material_z_theta=point,train=bool(train[j]),
                 normalized_rank=float(rank[j]),rank_three=bool(good[j]),
                 lower_rotation_residuals=[float(v) for v in norm(r[:4,j])])
        if good[j]:
            row.update(denominator=[float(v) for v in coeff[1:,0,j]],
                       predicted_rotation_residuals=[float(v) for v in norm(r[4:,j])],
                       relative_predicted_residuals=[float(v) for v in norm(r[4:,j])/s[4:,j]])
        rows.append(row)
    out=dict(probes=rows,rank_three_count=int(np.sum(good)),probe_count=len(labels))
    for name,mask in (("train",train),("holdout",~train),("all",np.ones_like(train))):
        ok=good&mask
        out[name]=dict(count=int(np.sum(ok)))
        if np.any(ok):
            out[name]["rms_relative_5_6"]=[float(np.sqrt(np.mean(v*v))) for v in
                                           (norm(r[4:,ok])/s[4:,ok])]
            out[name]["max_absolute_5_6"]=[float(np.max(v)) for v in norm(r[4:,ok])]
    return out


class ThickPade(PoleGreenAction):
    def four(self,canonical_ratio,q):
        g=self.g
        P=np.array([LD(self.sigma)+q,LD(self.sigma)-q,LD(1)])
        eq={j:np.sqrt(LD(2)/g.n)*np.sum(dct(self.y[j],type=4,norm="ortho"),dtype=LD)
            for j in (3,13)}
        V=self.first[3]/eq[3]+canonical_ratio*self.first[13]/eq[13]
        Y13=self.first[13]/eq[13]
        W=self.second(self.strain(V,V,P,True))
        self._capture_source=True
        try:
            U0,_,projections=self.response(self.strain(V,W,P))
        finally:
            self._capture_source=False
        P0=self._regular_position
        Z0,Zp0=self._fourth_complete(V,W,U0,P)
        Z1,Zp1=self._fourth_complete(V,W,U0+Y13[:2],P)
        C=4*np.arccos(LD(-1))*np.sqrt(P[0]*P[1])
        def works(U,Z):
            E5=self._sum_strains(self._bilinear(V,Z,P),self._bilinear(W,U,P))
            return {j:g.dx*np.sum(self._primary_density(E5,j,C),dtype=LD)/eq[j] for j in (3,13)}
        h0,h1=works(U0,Z0),works(U0+Y13[:2],Z1)
        den=h1[13]-h0[13]
        if den==0:
            raise ArithmeticError("the fixed primary ratio has zero transverse fifth derivative")
        eta=-h0[13]/den
        U=U0+eta*Y13[:2]
        Upos=P0+eta*Y13[5]
        Z=Z0+eta*(Z1-Z0)
        Zpos=Zp0+eta*(Zp1-Zp0)
        fifth=works(U,Z)
        reference=np.asarray(self.reference_fields(P)[:2],dtype=LD)
        phys={i:t[:2]*np.sqrt(P) for i,t in enumerate((V,W,U,Z),start=1)}
        E,G=(self._dot(a,a) for a in reference)
        denominator=E,np.sqrt(E*G),G
        gram=self._gram_reading(reference,phys,denominator)
        independent={i:self._position_derivatives(pos)*np.sqrt(P)
                     for i,pos in enumerate((V[5],W[5],Upos,Zpos),start=1)}
        gram_pos=self._gram_reading(reference,independent,denominator)
        del independent
        rotations,columns=self._rotations(reference,phys)
        info=dict(equatorial_eigenfunctions={str(j):float(y) for j,y in eq.items()},
            canonical_ratio=float(canonical_ratio),q=float(q),primary_projections=projections,
            cubic_primary13=float(eta),transverse_derivative=float(den),
            fifth_components={str(j):float(h) for j,h in fifth.items()},
            radial_fifth=float(fifth[3]+canonical_ratio*fifth[13]),
            gram_from_ode=gram,gram_from_positions=gram_pos,cayley_columns=columns,
            sampled_axis=self.radius_check(float(q)))
        return rotations,P,info


def gauge_search(jet,reference,labels,opts,frozen):
    train=np.array([(i+i//len(opts["phases"]))%2==0 for i in range(len(labels))])
    base=rational_residuals(jet,reference)
    report=dict(base=probe_summary(*base[:5],labels,train))
    if frozen is None:
        sizes=np.array([max(float(np.median(norm(jet[i,0]))),1.e-8) for i in range(1,5)])
        scales=np.r_[sizes[2:]/sizes[0],np.repeat(sizes,3)]
        def unpack(v):
            real=np.asarray(v*scales,dtype=LD)
            return real[:2],real[2:].reshape((4,3))
        def objective(v):
            ls,ambient=unpack(v)
            r,s,rank,good,_,_=rational_residuals(gauge_four_jet(jet,ls,ambient),reference)
            rr=np.asarray(r[4:,train]/s[4:,train,None],dtype=float)
            rr[:,~good[train],:]=10.
            return rr.ravel()
        nfev=int(opts.get("max_gauge_evaluations",30))
        if nfev:
            opt=least_squares(objective,np.zeros(14),bounds=(-2.,2.),max_nfev=nfev,
                              ftol=1.e-8,xtol=1.e-8,gtol=1.e-8)
            ls,ambient=unpack(opt.x)
            report["fit"]=dict(evaluations=int(opt.nfev),status=int(opt.status),
                cost=float(opt.cost),message=opt.message,scales=scales.tolist(),
                scaled_parameters=opt.x.tolist(),scaled_bounds=[-2.,2.])
        else:
            ls,ambient=unpack(np.zeros(14))
        frozen=dict(load=[float(v) for v in ls],ambient=np.asarray(ambient,dtype=float).tolist())
    fitted=rational_residuals(gauge_four_jet(jet,np.array(frozen["load"],dtype=LD),
                               np.array(frozen["ambient"],dtype=LD)),reference)
    report["fixed_gauge"]=frozen
    report["after"]=probe_summary(*fitted[:5],labels,train)
    return report,frozen


def run(old,cfg,out,group):
    begin,excluded=monotonic_ns(),0
    opts=dict(cfg["search"].get("pade",{}))
    opts.setdefault("latitudes",[.19,.32,.49,.65,.79,.87])
    opts.setdefault("phases",[.071,.137,.203,.281,.347,.421])
    row=old["mixed_roots"][group]
    mid=lambda bounds:sum(map(Fraction,bounds))/2
    x=mid(row["mixed_ratio"])
    q2=mid(row["q_squared"])
    q=np.sqrt(_fraction(q2))
    rect=[str(mid(r)) for r in old["static_proof"]["rectangle"]]
    doc=dict(identity=cfg["identity"],group=group,static=cfg["static"],
        fixed_geometry=dict(profile_a=old["profile_a"],meridian_b_d=rect,
            horizontal_mean=old["sigma"],q_squared=str(q2),canonical_ratio=str(x),
            source="rational rectangle and ray midpoints of the archived thick H106 octic"),
        readings=[],status="continuing")
    def io(fn):
        nonlocal excluded
        now=monotonic_ns()
        try:
            return fn()
        finally:
            excluded+=monotonic_ns()-now
    def emit(label,v):
        io(lambda:print("R935_THICK_PADE",group,label,json.dumps(_json_numbers(v),separators=(",",":"),
                      allow_nan=False),flush=True))
    def save():
        doc["exclusive_science_ns"]=monotonic_ns()-begin-excluded
        def write():
            out.mkdir(parents=True,exist_ok=True)
            raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
            (out/"summary.tmp").write_bytes(raw)
            (out/"summary.tmp").replace(out/"summary.json")
        io(write)
    fixed=None
    indices=None
    try:
        for n,L,ang in opts.get("grids",[[256,7,192],[384,8,256],[576,9,384]]):
            g=PoleGreenGrid(old,cfg,n,L)
            if indices is None:
                indices=[g.closest(j) for j in (3,13)]
                doc["indices"]=indices
            work=ThickPade(g,ang,[3,13],indices,Fraction(old["sigma"]))
            rot,P,lower=work.four(_fraction(x),q)
            jet,ref,labels=sample_rotations(work,rot,P,opts["latitudes"],opts["phases"])
            read,fixed=gauge_search(jet,ref,labels,opts,fixed)
            rec=dict(grid=[n,L,ang],linear_energy={str(j):g.energy_records[j,i]
                for j,i in zip((3,13),indices,strict=True)},lower_jet=lower,pade=read)
            doc["readings"].append(rec)
            emit("frozen",dict(grid=rec["grid"],radial_fifth=lower["radial_fifth"],
                 gram4=lower["gram_from_positions"]["4"],rank=read["after"]["rank_three_count"],
                 holdout=read["after"]["holdout"],gauge=read["fixed_gauge"]))
            save()
        doc["status"]="four physical fields and two rational closure predictions evaluated on a fixed thick input"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as err:
        doc["error"]=repr(err)
        doc["status"]="fixed-input rational reading incomplete"
        emit("failure",doc["error"])
    finally:
        save()
        raw=(out/"summary.json").read_bytes()
        emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],
             summary_sha256=hashlib.sha256(raw).hexdigest(),summary_bytes=len(raw)))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("static","config","out"):
        p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--group",type=int,choices=(0,1,2),required=True)
    args=p.parse_args()
    run(json.loads(args.static.read_text()),json.loads(args.config.read_text()),args.out,args.group)
